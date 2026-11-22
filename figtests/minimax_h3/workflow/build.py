"""Convert the official ComfyUI template 'image_minimax_h3_image_edit' (UI format) to API format using /object_info,
then run it for each reference x edit. Only the input image, user prompt, seed, output prefix and canvas megapixels change."""
import json, sys, time, urllib.request, copy, os, uuid
H='http://127.0.0.1:18188'
oi=json.load(open('/workspace/h3/object_info.json'))
ui=json.load(open('/workspace/h3/image_minimax_h3_image_edit.json'))
links={l[0]:(str(l[1]),l[2]) for l in ui['links']}
SKIP={'MarkdownNote','Note','ImageCompare'}
WIDGET={'STRING','INT','FLOAT','BOOLEAN','COMBO'}
def convert():
    api={}
    for n in ui['nodes']:
        t=n['type']
        if t in SKIP: continue
        spec=oi[t]['input']; order=oi[t].get('input_order',{})
        names=order.get('required',[])+order.get('optional',[])
        allspec={**spec.get('required',{}),**spec.get('optional',{})}
        wv=list(n.get('widgets_values') or []); i=0; inp={}
        for name in names:
            s=allspec[name]; typ=s[0] if isinstance(s[0],str) else 'COMBO'; opt=s[1] if len(s)>1 else {}
            if typ=='COMFY_DYNAMICCOMBO_V3':
                key=wv[i]; i+=1; inp[name]=key
                sub=[o for o in opt['options'] if o['key']==key][0]['inputs']
                for sn in list(sub.get('required',{}))+list(sub.get('optional',{})):
                    inp[name+'.'+sn]=wv[i]; i+=1
            elif typ in WIDGET:
                if i<len(wv): inp[name]=wv[i]; i+=1
                if opt.get('control_after_generate'): i+=1
        for x in n.get('inputs',[]):
            if x.get('link') is not None: inp[x['name']]=list(links[x['link']])
        api[str(n['id'])]={'class_type':t,'inputs':inp}
    return api
base=convert()
json.dump(base,open('/workspace/h3/workflow_api_base.json','w'),indent=1)
def find(cls,title=None):
    for n in ui['nodes']:
        if n['type']==cls and (title is None or (n.get('title') or '')==title): return str(n['id'])
LOADIMG=find('LoadImage'); USER=find('PrimitiveStringMultiline','Text (user_prompt)'); KS=find('KSampler'); SAVE=find('SaveImage')
MP=None
for n in ui['nodes']:
    if n['type']=='ResizeImageMaskNode' and n['widgets_values'][0]=='scale total pixels': MP=str(n['id'])
print('nodes', LOADIMG, USER, KS, SAVE, MP, file=sys.stderr)
EDA='Remove every text label, letter, number and leader line. Change nothing else.'
EDB=EDA+' Recolour as a soft medical-atlas illustration: arteries red, veins blue, nerves yellow, muscle red-brown, bone ivory, white background. Keep every outline and structure exactly where it is.'
SUBJ=['01_heart','05_nephron','04_cranial_floor','07_ear','10_liver_lobule']
MPX=float(os.environ.get('MPX','4'))
def post(path,data=None):
    r=urllib.request.Request(H+path,data=json.dumps(data).encode() if data is not None else None,headers={'Content-Type':'application/json'})
    return json.load(urllib.request.urlopen(r))
log={'template':'image_minimax_h3_image_edit (comfyui-workflow-templates 0.11.114)','comfyui':'0.46.2','megapixels':MPX,'steps':6,'cfg':1,'sampler':'euler/simple','seed':7,'runs':[]}
only=sys.argv[1:]
for s in SUBJ:
    for k,p in (('a',EDA),('b',EDB)):
        tag=f'{s}_{k}'
        if only and tag not in only: continue
        w=copy.deepcopy(base)
        w[LOADIMG]['inputs']['image']=s+'.png'
        w[USER]['inputs']['value']=p
        w[KS]['inputs']['seed']=7
        w[SAVE]['inputs']['filename_prefix']='h3/'+tag
        if MP: w[MP]['inputs']['resize_type.megapixels']=MPX
        json.dump(w,open(f'/workspace/h3/api_{tag}.json','w'),indent=1)
        t=time.time(); pid=post('/prompt',{'prompt':w,'client_id':str(uuid.uuid4())})['prompt_id']
        while True:
            time.sleep(2); h=post('/history/'+pid)
            if pid in h and h[pid].get('status',{}).get('completed') is not None or (pid in h and h[pid].get('status',{}).get('status_str') in ('success','error')): break
        dt=round(time.time()-t,1); st=h[pid]['status']
        outs={nid:o for nid,o in h[pid]['outputs'].items()}
        txt=None
        for nid,o in outs.items():
            if 'text' in o: txt=o['text']
        imgs=[i['filename'] for o in outs.values() for i in o.get('images',[]) if i.get('type')=='output']
        log['runs'].append({'tag':tag,'secs':dt,'status':st.get('status_str'),'images':imgs,'pe_text':txt,'messages':[m[0] for m in st.get('messages',[])]})
        print(tag, dt, st.get('status_str'), imgs, flush=True)
        json.dump(log,open('/workspace/h3/run_log.json','w'),indent=1)
print('ALL DONE', flush=True)
