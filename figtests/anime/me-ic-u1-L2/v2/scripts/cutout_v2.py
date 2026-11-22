"""rembg + BiRefNet (birefnet-general, MIT) cut-outs, run alongside generation: watches /workspace/anime2/raw,
cuts every new or replaced obj layer, scales every layer to 1937x1080 and centre-crops to 1920x1080 (16:9).
Exits once GEN_DONE exists and nothing is left to do."""
import json, glob, os, time
from PIL import Image
from rembg import new_session, remove
P = json.load(open('/workspace/v2/anime_prompts_v2.json'))
OUT = '/workspace/anime2'; os.makedirs(OUT + '/layers', exist_ok=True)
kind = {L['name']: L['kind'] for L in P['layers']}
sess = new_session('birefnet-general')
LOG = OUT + '/rembg_log.json'
log = json.load(open(LOG)) if os.path.exists(LOG) else []
def fit(im):
    im = im.resize((1937, 1080), Image.LANCZOS); x = (1937 - 1920) // 2
    return im.crop((x, 0, x + 1920, 1080))
while True:
    todo = []
    for p in sorted(glob.glob(OUT + '/raw/*.png')):
        tag = os.path.basename(p)[:-4]; q = f'{OUT}/layers/{tag}.png'
        if not os.path.exists(q) or os.path.getmtime(q) < os.path.getmtime(p): todo.append((p, tag, q))
    if not todo:
        if os.path.exists(OUT + '/GEN_DONE'): break
        time.sleep(5); continue
    for p, tag, q in todo:
        time.sleep(1)  # let the writer finish
        name = tag.rsplit('_', 1)[0]
        im = Image.open(p).convert('RGB')
        t = time.time()
        if kind[name] == 'obj': im = remove(im, session=sess)
        fit(im).save(q)
        log.append({'tag': tag, 'kind': kind[name], 'secs': round(time.time() - t, 1)})
        json.dump(log, open(LOG, 'w'), indent=1); print(tag, log[-1]['secs'], flush=True)
print('CUT DONE', flush=True)
