"""bake-off pod step: a local VLM (Qwen2.5-VL-7B-Instruct, Apache-2.0) proposes the motion recipe's roles for each figure:
which numbered shapes are the piston, its rings, the bore walls, the connecting rod, the crank circle, the valves.
It sees the ORIGINAL figure with a yellow number tag on every shape, plus the table of shapes and label texts.
It proposes only; the numbers are measured and checked by recipe.py afterwards. usage: python vlm.py   -> out/vlm/<sid>.json"""
import json, os, re, sys, time, torch
from common import W
from transformers import Qwen2_5_VLForConditionalGeneration, AutoProcessor
from qwen_vl_utils import process_vision_info
MID = 'Qwen/Qwen2.5-VL-7B-Instruct'; os.makedirs(f'{W}/out/vlm', exist_ok=True)
model = Qwen2_5_VLForConditionalGeneration.from_pretrained(MID, torch_dtype=torch.bfloat16, device_map='cuda').eval()
proc = AutoProcessor.from_pretrained(MID, min_pixels=256 * 28 * 28, max_pixels=1500 * 28 * 28)
ASK = '''This is a textbook figure of a piston engine. Every drawn shape has a small yellow tag with its id number at the left end of the shape. The table lists every shape: id, kind, box [x, y, width, height] in the figure's units (y grows downward), and the words of the text labels.

Table:
%s

Say which shapes play which part, so the figure can be animated. Answer with JSON only, in exactly this form (one entry per cylinder shown):
{"cylinders":[{"piston": <id of the piston's rectangle>, "piston_parts": [<ids of shapes drawn on the piston: ring lines, the word "piston">], "walls_left": [<ids of the vertical wall line pieces on the left of the piston, all pieces of that wall>], "walls_right": [<same for the right wall>], "rod": <id of the connecting rod line, or null>, "crank_circle": <id of the circle the crankpin travels on, or null>, "crankpin": <id of the small dot on that circle, or null>, "crank_centre": <id of the small dot at its centre, or null>, "valves": [{"head": <id>, "stem": <id>}], "chamber": [<ids of gas tints or flames drawn between the cylinder head and the piston>], "stroke": <"intake", "compression", "power", "exhaust" if the figure names this cylinder's stroke, else null>}]}
Use only ids from the table. Do not include text labels that are not on the piston. Valves go left to right.'''
for f in sorted(os.listdir(f'{W}/assets')):
    if not f.endswith('_table.json'): continue
    sid = f[:-11]; T = json.load(open(f'{W}/assets/{f}'))
    rows = '\n'.join(json.dumps(r, separators=(',', ':')) for r in T['elements'])
    msg = [{'role': 'user', 'content': [{'type': 'image', 'image': f'{W}/assets/{sid}_ids.jpg'}, {'type': 'text', 'text': f"Figure title: {T['title']}\n" + ASK % rows}]}]
    text = proc.apply_chat_template(msg, tokenize=False, add_generation_prompt=True); im, vid = process_vision_info(msg)
    inp = proc(text=[text], images=im, videos=vid, padding=True, return_tensors='pt').to('cuda'); t = time.time()
    with torch.no_grad(): out = model.generate(**inp, max_new_tokens=1400, do_sample=False)
    ans = proc.batch_decode(out[:, inp.input_ids.shape[1]:], skip_special_tokens=True)[0]
    m = re.search(r'\{.*\}', ans, re.S); prop = None
    try: prop = json.loads(m.group(0)) if m else None
    except Exception as e: prop = None
    json.dump({'source': 'Qwen2.5-VL-7B-Instruct (local)', 'secs': round(time.time() - t, 1), 'raw': ans, **(prop or {'cylinders': []}), 'parsed': prop is not None}, open(f'{W}/out/vlm/{sid}.json', 'w'), indent=1)
    print(sid, 'parsed' if prop else 'NOT PARSED', round(time.time() - t, 1), 's', len((prop or {}).get('cylinders', [])), 'cyl', flush=True)
print('VLM DONE', flush=True)
