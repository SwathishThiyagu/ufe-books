"""second, narrower ask to the local VLM (Qwen2.5-VL-7B-Instruct): only the semantic part of the recipe. For each cylinder it
names the piston's rectangle, the connecting-rod line and the crank circle, choosing among the shapes of that kind; walls,
valves and every number are left to the geometry code. usage: python vlm2.py -> out/vlm2/<sid>.json"""
import json, os, re, sys, time, torch
from common import W
from transformers import Qwen2_5_VLForConditionalGeneration, AutoProcessor
from qwen_vl_utils import process_vision_info
MID = 'Qwen/Qwen2.5-VL-7B-Instruct'; os.makedirs(f'{W}/out/vlm2', exist_ok=True)
model = Qwen2_5_VLForConditionalGeneration.from_pretrained(MID, torch_dtype=torch.bfloat16, device_map='cuda').eval()
proc = AutoProcessor.from_pretrained(MID, min_pixels=256 * 28 * 28, max_pixels=1500 * 28 * 28)
ASK = '''This is a textbook figure of a piston engine: "%s". Every drawn shape has a small yellow tag with its id number at the left end of the shape. Boxes are [x, y, width, height] in the figure's units, y grows downward.

Rectangles (the piston is one of these, a wide block that fits between the two cylinder walls):
%s
Lines (the connecting rod is one of these: a thick line that starts inside the piston and runs down out of it):
%s
Circles (the crank circle is one of these: a large, often dashed circle below the piston that the crankpin travels on):
%s
Text labels:
%s

How many cylinders does the figure show? For each one give the ids. Answer with JSON only:
{"cylinders":[{"piston": <rectangle id>, "rod": <line id or null>, "crank_circle": <circle id or null>, "stroke": <"intake"|"compression"|"power"|"exhaust" if a label names this cylinder's stroke, else null>}]}'''
for f in sorted(os.listdir(f'{W}/assets')):
    if not f.endswith('_table.json'): continue
    sid = f[:-11]; T = json.load(open(f'{W}/assets/{f}')); E = T['elements']
    row = lambda k: '\n'.join(f"{r['id']}: {r['box']}" + (' dashed' if r.get('dashed') else '') for r in E if r['shape'] == k) or '(none)'
    txt = '\n'.join(f"{r['id']}: \"{r.get('text')}\" at {r['box'][:2]}" for r in E if r['shape'] == 'text') or '(none)'
    msg = [{'role': 'user', 'content': [{'type': 'image', 'image': f'{W}/assets/{sid}_ids.jpg'}, {'type': 'text', 'text': ASK % (T['title'], row('rect'), row('line'), row('circle'), txt)}]}]
    text = proc.apply_chat_template(msg, tokenize=False, add_generation_prompt=True); im, vid = process_vision_info(msg)
    inp = proc(text=[text], images=im, videos=vid, padding=True, return_tensors='pt').to('cuda'); t = time.time()
    with torch.no_grad(): out = model.generate(**inp, max_new_tokens=500, do_sample=False)
    ans = proc.batch_decode(out[:, inp.input_ids.shape[1]:], skip_special_tokens=True)[0]
    m = re.search(r'\{.*\}', ans, re.S); prop = None
    try: prop = json.loads(m.group(0)) if m else None
    except Exception: prop = None
    json.dump({'source': 'Qwen2.5-VL-7B-Instruct (local), narrow ask', 'secs': round(time.time() - t, 1), 'raw': ans, **(prop or {'cylinders': []}), 'parsed': prop is not None}, open(f'{W}/out/vlm2/{sid}.json', 'w'), indent=1)
    print(sid, 'parsed' if prop else 'NOT PARSED', round(time.time() - t, 1), 's', json.dumps((prop or {}).get('cylinders'))[:200], flush=True)
print('VLM2 DONE', flush=True)
