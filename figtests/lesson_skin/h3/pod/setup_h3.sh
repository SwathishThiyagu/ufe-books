#!/bin/bash
# H3 cinematic test: pod setup (fresh RunPod PyTorch pod, no volume). ComfyUI on 127.0.0.1 only.
# usage: bash setup_h3.sh <raw base url of figtests/lesson_skin/h3>     progress -> /workspace/h3/setup.log
B=$1; W=/workspace/h3; mkdir -p $W/pkg $W/out; L=$W/setup.log; cd $W
log(){ echo "$(date -u +%H:%M:%S) $*" >> $L; }
export HF_XET_HIGH_PERFORMANCE=1
D(){ python $W/dl.py "$@" >> $W/dl.log 2>&1; log "dl $1 $2 rc=$?"; }
log start
for f in common.py dl.py pkg.txt; do curl -sfL $B/pod/$f -o $f || log "MISSING $f"; done
for f in $(cat pkg.txt); do curl -sfL $B/pkg/$f -o pkg/$f || log "MISSING pkg $f"; done
log pkg $(ls pkg | wc -l)
pip install -q "huggingface_hub[hf_xet]" rapidocr_onnxruntime imageio-ffmpeg opencv-python-headless >> $W/pip.log 2>&1
[ -d /workspace/ComfyUI ] || git clone -q --depth 1 https://github.com/comfyanonymous/ComfyUI.git /workspace/ComfyUI
cd /workspace/ComfyUI; grep -viE '^(torch|torchvision|torchaudio)([<>=!~ ]|$)' requirements.txt > /tmp/req.txt; pip install -q -r /tmp/req.txt >> $W/pip.log 2>&1
log comfy $(git rev-parse --short HEAD)
V=Comfy-Org/MiniMax-H3; I=Comfy-Org/MiniMax-H3-Image
python - > $W/repo_files.txt 2>&1 <<'PY'
from huggingface_hub import list_repo_files
for r in ['Comfy-Org/MiniMax-H3', 'Comfy-Org/MiniMax-H3-Image', 'lightx2v/Minimax-h3-Turbo']:
    try: print(r, list_repo_files(r))
    except Exception as e: print(r, 'ERR', e)
PY
D $V 'diffusion_models/minimax_h3_fl2va_pruned_int8_convrot.safetensors$' diffusion_models &
D $V 'diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors$' diffusion_models &
D $V 'text_encoders/qwen3vl_32b_minimax_h3_int8_convrot.safetensors$' text_encoders &
D $V 'text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors$' text_encoders &
D $V 'vae/minimax_h3_video_vae_int8_convrot.safetensors$' vae &
D $V 'vae/minimax_h3_audio_vae_fp32.safetensors$' vae &
D $V 'loras/minimax_h3_ref2v_turbo_4step.*safetensors$' loras &
D lightx2v/Minimax-h3-Turbo 'minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16.safetensors$' loras &
D $I 'diffusion_models/minimax_h3_image_pruned_int8_convrot.safetensors$' diffusion_models &
D $I 'vae/minimax_h3_image_vae_fp16.safetensors$' vae &
wait
log downloads done
nohup python main.py --listen 127.0.0.1 --port 18188 > $W/comfy.log 2>&1 &
until curl -s 127.0.0.1:18188/system_stats > /dev/null; do sleep 2; done
log comfy up; nvidia-smi --query-gpu=name,memory.total --format=csv,noheader >> $L
cd $W
for t in video_minimax_h3_t2v video_minimax_h3_i2v video_minimax_h3_r2v image_minimax_h3_image_edit; do curl -sfL https://raw.githubusercontent.com/Comfy-Org/workflow_templates/main/templates/$t.json -o tpl_$t.json || log "no template $t"; done
python - > $W/nodes.txt 2>&1 <<'PY'
import json, urllib.request
d = json.load(urllib.request.urlopen('http://127.0.0.1:18188/object_info'))
ks = [k for k in d if 'minimax' in k.lower() or k in ('LoadVideo', 'GetVideoComponents', 'CreateVideo', 'SaveVideo', 'TrimVideoLatent', 'ModelSamplingSD3', 'KSampler', 'SamplerCustomAdvanced', 'CFGGuider', 'BasicScheduler', 'EmptyLatentAudio', 'VAEDecodeAudio', 'SetLatentNoiseMask')]
for k in ks:
    n = d[k]; print('NODE', k, '| in', json.dumps(n['input'])[:2600], '| out', n['output'], n.get('output_name'))
PY
python - > $W/tpl.txt 2>&1 <<'PY'
import json, glob
def show(nodes, links, tag):
    L = {}
    for l in links:
        if isinstance(l, list): L[l[0]] = (l[1], l[2])
        else: L[l['id']] = (l['origin_id'], l['origin_slot'])
    for n in nodes:
        if n['type'] in ('MarkdownNote', 'Note'): continue
        ins = {i['name']: L.get(i.get('link')) for i in n.get('inputs', []) if i.get('link') is not None}
        wv = n.get('widgets_values'); wv = json.dumps(wv)[:700] if wv else ''
        print(tag, n['id'], n['type'][:40], '|', ins, '|', wv, '| MUTED' if n.get('mode') in (2, 4) else '')
for f in sorted(glob.glob('/workspace/h3/tpl_*.json')):
    d = json.load(open(f)); print('==== TEMPLATE', f); show(d['nodes'], d['links'], 'TOP')
    for sg in d.get('definitions', {}).get('subgraphs', []):
        print('== SUBGRAPH', sg['id'][:8], sg.get('name'), 'in:', [(i['name'], i.get('linkIds')) for i in sg.get('inputs', [])], 'out:', [(o['name'], o.get('linkIds')) for o in sg.get('outputs', [])])
        show(sg['nodes'], sg['links'], '  SG')
PY
log "setup end"
