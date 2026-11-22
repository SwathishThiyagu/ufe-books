import json,urllib.request,sys
H='http://127.0.0.1:18188'
q=json.load(urllib.request.urlopen(H+'/queue'))
def pre(item):
    for n in item[2].values():
        if n['class_type']=='SaveImage': return n['inputs']['filename_prefix']
print('running',[pre(i) for i in q['queue_running']]); print('pending',[pre(i) for i in q['queue_pending']])
drop=[i[1] for i in q['queue_pending'] if pre(i) in sys.argv[1:]]
if drop:
    urllib.request.urlopen(urllib.request.Request(H+'/queue',data=json.dumps({'delete':drop}).encode(),headers={'Content-Type':'application/json'}))
    print('deleted',len(drop))
