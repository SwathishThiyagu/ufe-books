"""Builds anime_prompts_v2.json for the me-ic-u1-L2 anime test (v2) and checks every full prompt:
ends with the required tail, and never mentions faces, helmets or riders."""
import json, re
END = "no people, empty scene, no text, no logos."
P = {
 "style": "Modern anime background art, soft cel shading, painterly sky, warm cinematic light, clean lines, wide 16:9 composition.",
 "isolated": "A single isolated object centred on a plain flat uniform light grey background, nothing else in the frame, no ground, no sky, no shadow on the background.",
 "end": END,
 "negative": "people, person, human, figure, rider, driver, helmet, face, crowd, character, silhouette of a person, logo, brand, text, sign, lettering, numbers, watermark",
 "size": [1664, 928], "steps": 20, "cfg": 4.0, "shift": 3.1, "seeds": [101, 202],
 "layers": [
  {"name": "hook_bg", "kind": "bg", "text": "An Indian street at dusk in warm orange evening light: two- and three-storey shop buildings with small balconies and tangled overhead cables, street lights just switching on, a painterly orange and violet sky, an empty road, plain closed shop shutters, and a thin trail of pale blue two-stroke exhaust smoke drifting low along the roadside."},
  {"name": "hook_mid", "kind": "obj", "text": "A colourful hand-painted Indian diesel truck covered in bright floral patterns, parked beside a small roadside dhaba food stall with an awning, plastic chairs and strings of warm glowing bulbs, side view. Lit by warm orange dusk light from the left, with the warm glow of the stall's bulbs."},
  {"name": "hook_fg", "kind": "obj", "text": "An old two-stroke scooter with a rounded body in faded mint green and cream, parked alone and upright on its centre stand, rear three-quarter view. Lit by warm orange dusk light from the left."},
  {"name": "garage_bg", "kind": "bg", "text": "A quiet garage workshop at night: bare concrete floor, a pegboard of spanners and wrenches on the back wall, a wooden workbench, a closed metal roller door, deep blue shadows in the corners, and a warm yellow cone of lamp light falling from above onto the middle of the floor, making a soft bright pool."},
  {"name": "garage_mid", "kind": "obj", "text": "A car engine block mounted on a red engine stand, drawn as a simple dark silhouette shape with smooth plain sides and no internal detail, side view. Lit from above by warm yellow lamp light, with a cool blue rim light at the edges."},
  {"name": "garage_fg", "kind": "obj", "text": "A single industrial hanging lamp with a metal dome shade on a short cable, its bulb glowing warm yellow, seen slightly from below. Lit by its own warm yellow glow, with dark blue night tones on the metal."},
  {"name": "fuel_bg", "kind": "bg", "text": "A highway fuel station at night: a plain white canopy with a single orange stripe along its edge and nothing else on it, bright canopy lights, an empty concrete forecourt with two bare raised pump islands, a dark highway beyond, a deep blue night sky with a few stars, a soft orange glow on the left of the forecourt and a soft blue-green glow on the right."},
  {"name": "fuel_mid", "kind": "obj", "text": "A single petrol fuel dispenser with a smooth blank front panel glowing warm orange and a hose and nozzle hanging on its side, front three-quarter view. Lit by bright white canopy light from above and its own orange glow, night colours."},
  {"name": "fuel_fg", "kind": "obj", "text": "A single diesel fuel dispenser with a smooth blank front panel glowing blue-green and a hose and nozzle hanging on its side, front three-quarter view. Lit by bright white canopy light from above and its own blue-green glow, night colours."},
  {"name": "outro_bg", "kind": "bg", "text": "An empty two-lane road running straight through green fields towards the horizon at sunrise, light morning mist lying over the fields, the sun just above the horizon, a soft golden sky with painterly clouds, a few trees far away."},
  {"name": "outro_mid", "kind": "obj", "text": "A small compact hatchback car seen from directly behind as it drives away, red tail lights glowing, dark tinted rear window. Lit by golden sunrise light from ahead with a warm rim light on its edges."}
 ]}

def full(L):
    return ' '.join([P['style'], L['text']] + ([P['isolated']] if L['kind'] == 'obj' else []) + [END])

for L in P['layers']:
    L['prompt'] = full(L)
    t = L['prompt'].lower()
    assert t.endswith(END.lower()), L['name']
    for bad in ('face', 'faces', 'helmet', 'helmets', 'rider', 'riders'):
        assert not re.search(r'\b' + bad + r'\b', t), (L['name'], bad)
json.dump(P, open('anime_prompts_v2.json', 'w'), indent=1)
print(len(P['layers']), 'layers OK')
