"""H3 edit (a) with the Qwen3.5-9B prompt helper bypassed: the user instruction goes straight to
MiniMaxH3ImageConditioning. Same graph as workflow_api_base.json otherwise (6 steps, CFG 1, 4 MP)."""
import json, time, urllib.request, copy, uuid
H = 'http://127.0.0.1:18188'
base = json.load(open('/workspace/h3/workflow_api_base.json'))
base['61']['inputs']['value'] = False          # switch -> on_false = raw user prompt (node 43)
base['41']['inputs']['on_true'] = ['43', 0]    # no path left to the helper
for n in ('34', '35', '36', '39', '40', '44'):  # drop the helper nodes so they never load
    base.pop(n)
base['56']['inputs']['resize_type.megapixels'] = 4.0
EDA = 'Remove every text label, letter, number and leader line. Change nothing else.'
json.dump(base, open('/workspace/h3/workflow_api_bypass.json', 'w'), indent=1)
def post(path, data=None):
    r = urllib.request.Request(H + path, data=json.dumps(data).encode() if data is not None else None,
                               headers={'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(r))
log = {'graph': 'workflow_api_bypass.json', 'prompt': EDA, 'runs': []}
for s in ('05_nephron', '04_cranial_floor'):
    for n, seed in ((1, 7), (2, 8)):
        tag = f'{s}_a_bypass_try{n}'
        w = copy.deepcopy(base)
        w['45']['inputs']['image'] = s + '.png'
        w['43']['inputs']['value'] = EDA
        w['38']['inputs']['seed'] = seed
        w['9']['inputs']['filename_prefix'] = 'h3/' + tag
        json.dump(w, open(f'/workspace/h3/api_{tag}.json', 'w'), indent=1)
        t = time.time(); pid = post('/prompt', {'prompt': w, 'client_id': str(uuid.uuid4())})['prompt_id']
        while True:
            time.sleep(2); h = post('/history/' + pid)
            if pid in h and h[pid].get('status', {}).get('completed') is not None: break
        dt = round(time.time() - t, 1); st = h[pid]['status']
        imgs = [i['filename'] for o in h[pid]['outputs'].values() for i in o.get('images', []) if i.get('type') == 'output']
        log['runs'].append({'tag': tag, 'seed': seed, 'secs': dt, 'status': st.get('status_str'), 'images': imgs,
                            'messages': [m[0] for m in st.get('messages', [])]})
        print(tag, dt, st.get('status_str'), imgs, flush=True)
        json.dump(log, open('/workspace/h3/run_log_bypass.json', 'w'), indent=1)
print('BYPASS DONE', flush=True)
