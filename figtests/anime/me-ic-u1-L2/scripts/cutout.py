"""rembg + BiRefNet (birefnet-general) cut-outs for mid/fg layers; all layers scaled to 1937x1080 and centre-cropped to 1920x1080."""
import json, glob, os, time
from PIL import Image
from rembg import new_session, remove
P = json.load(open('/workspace/h3/anime_prompts.json'))
OUT = '/workspace/anime'; os.makedirs(OUT + '/layers', exist_ok=True)
kind = {L['name']: L['kind'] for L in P['layers']}
sess = new_session('birefnet-general')
log = []
def fit(im):
    im = im.resize((1937, 1080), Image.LANCZOS); x = (1937 - 1920) // 2
    return im.crop((x, 0, x + 1920, 1080))
for p in sorted(glob.glob(OUT + '/raw/*.png')):
    tag = os.path.basename(p)[:-4]; name, tr = tag.rsplit('_', 1)
    im = Image.open(p).convert('RGB')
    if kind[name] == 'obj':
        t = time.time(); im = remove(im, session=sess); dt = round(time.time() - t, 1)
    else:
        dt = 0.0
    fit(im).save(f'{OUT}/layers/{name}_{tr}.png')
    log.append({'tag': tag, 'rembg_secs': dt}); print(tag, dt, flush=True)
json.dump(log, open(OUT + '/rembg_log.json', 'w'), indent=1)
print('CUT DONE')
