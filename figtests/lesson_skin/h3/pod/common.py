"""shared helpers for the bake-off pod scripts (ComfyUI on 127.0.0.1:18188, not exposed)"""
import json, os, time, uuid, urllib.request, subprocess, glob, shutil
H = 'http://127.0.0.1:18188'; CO = '/workspace/ComfyUI'; W = '/workspace/h3'
PLAN = json.load(open(f'{W}/pkg/h3plan.json')) if os.path.exists(f'{W}/pkg/h3plan.json') else None
def post(path, data=None):
    r = urllib.request.Request(H + path, data=json.dumps(data).encode() if data is not None else None, headers={'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(r))
def log(**kw):
    kw['at'] = time.strftime('%H:%M:%S'); open(f'{W}/log.jsonl', 'a').write(json.dumps(kw) + '\n'); print(json.dumps(kw)[:300], flush=True)
def run(graph, tag, kind, save=None):
    """queue one graph, wait, return (ok, gpu seconds from ComfyUI's own start/success stamps, [output files])"""
    if save and not os.path.exists(save): json.dump(graph, open(save, 'w'), indent=1)
    t = time.time()
    try: pid = post('/prompt', {'prompt': graph, 'client_id': str(uuid.uuid4())})['prompt_id']
    except urllib.error.HTTPError as e:
        log(tag=tag, kind=kind, ok=False, err=e.read().decode()[:1500]); return False, 0, []
    while True:
        time.sleep(1); h = post('/history/' + pid)
        if pid in h and h[pid].get('status', {}).get('status_str') in ('success', 'error'): break
    st = h[pid]['status']; ms = {m[0]: m[1].get('timestamp') for m in st.get('messages', [])}
    secs = round(((ms.get('execution_success') or ms.get('execution_error') or 0) - (ms.get('execution_start') or 0)) / 1000, 1) if ms.get('execution_start') else round(time.time() - t, 1)
    files = [f"{CO}/output/{i['subfolder']}/{i['filename']}" for o in h[pid]['outputs'].values() for i in o.get('images', []) if i.get('type', 'output') == 'output' and i['filename'].lower().endswith('.png')]
    ok = st['status_str'] == 'success'
    err = '' if ok else json.dumps([m[1] for m in st.get('messages', []) if m[0] == 'execution_error'])[:900]
    log(tag=tag, kind=kind, ok=ok, secs=secs, n=len(files), err=err); return ok, secs, sorted(files)
def ffmpeg():
    import imageio_ffmpeg; return imageio_ffmpeg.get_ffmpeg_exe()
def to_mp4(files, out, fps=16, crf=12, pix='yuv420p'):
    d = out + '_fr'; os.makedirs(d, exist_ok=True)
    for k, f in enumerate(files): shutil.copy(f, f'{d}/{k:04d}.png')
    subprocess.run([ffmpeg(), '-y', '-loglevel', 'error', '-framerate', str(fps), '-i', f'{d}/%04d.png', '-c:v', 'libx264', '-crf', str(crf), '-pix_fmt', pix, out], check=True)
    shutil.rmtree(d)
WAN_NEG = '色调艳丽，过曝，静态，细节模糊不清，字幕，风格，作品，画作，画面，静止，整体发灰，最差质量，低质量，JPEG压缩残留，丑陋的，残缺的，多余的手指，画得不好的手部，画得不好的脸部，畸形的，毁容的，形态畸形的肢体，手指融合，静止不动的画面，杂乱的背景，三条腿，背景人很多，倒着走, text, letters, numbers, camera motion, zoom, people'
