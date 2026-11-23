#!/bin/bash
# Restyle test: pod setup (fresh RunPod PyTorch pod, no volume). ComfyUI on 127.0.0.1 only. Qwen-Image-Edit (Apache-2.0).
# usage: bash setup_q.sh <raw base url of figtests/lesson_skin>     progress -> /workspace/h3/setup.log
B=$1; W=/workspace/h3; mkdir -p $W/pkg $W/qpkg $W/out/q; L=$W/setup.log; cd $W
log(){ echo "$(date -u +%H:%M:%S) $*" >> $L; }
export HF_XET_HIGH_PERFORMANCE=1
D(){ python $W/dl.py "$@" >> $W/dl.log 2>&1; log "dl $1 $2 rc=$?"; }
log start
for f in common.py dl.py pkg.txt; do curl -sfL $B/h3/pod/$f -o $f || log "MISSING $f"; done
curl -sfL $B/h3/pkg/h3plan.json -o pkg/h3plan.json
for f in q.py; do curl -sfL $B/q/pod/$f -o $f || log "MISSING $f"; done
for f in s03_fig.png s04_fig.png s05_vis.png; do curl -sfL $B/q/qpkg/$f -o qpkg/$f || log "MISSING $f"; done
pip install -q "huggingface_hub[hf_xet]" rapidocr_onnxruntime imageio-ffmpeg opencv-python-headless vtracer >> $W/pip.log 2>&1
[ -d /workspace/ComfyUI ] || git clone -q --depth 1 https://github.com/comfyanonymous/ComfyUI.git /workspace/ComfyUI
cd /workspace/ComfyUI; grep -viE '^(torch|torchvision|torchaudio)([<>=!~ ]|$)' requirements.txt > /tmp/req.txt; pip install -q -r /tmp/req.txt >> $W/pip.log 2>&1
log comfy $(git rev-parse --short HEAD)
python - > $W/repo_files.txt 2>&1 <<'PY'
from huggingface_hub import list_repo_files
for r in ['Comfy-Org/Qwen-Image-Edit_ComfyUI', 'Comfy-Org/Qwen-Image_ComfyUI']:
    try: print(r, [f for f in list_repo_files(r) if f.endswith('.safetensors')])
    except Exception as e: print(r, 'ERR', e)
PY
D Comfy-Org/Qwen-Image-Edit_ComfyUI 'diffusion_models/qwen_image_edit_2509_fp8_e4m3fn.safetensors$' diffusion_models &
D Comfy-Org/Qwen-Image_ComfyUI 'text_encoders/qwen_2.5_vl_7b_fp8_scaled.safetensors$' text_encoders &
D Comfy-Org/Qwen-Image_ComfyUI 'vae/qwen_image_vae.safetensors$' vae &
wait
log downloads done $(ls /workspace/ComfyUI/models/diffusion_models /workspace/ComfyUI/models/text_encoders /workspace/ComfyUI/models/vae | tr '\n' ' ')
nohup python main.py --listen 127.0.0.1 --port 18188 > $W/comfy.log 2>&1 &
until curl -s 127.0.0.1:18188/system_stats > /dev/null; do sleep 2; done
log comfy up; nvidia-smi --query-gpu=name,memory.total --format=csv,noheader >> $L
cd $W
python - > $W/nodes_q.txt 2>&1 <<'PY'
import json, urllib.request
d = json.load(urllib.request.urlopen('http://127.0.0.1:18188/object_info'))
for k in sorted(d):
    if any(s in k for s in ('Qwen', 'CFGNorm', 'AuraFlow', 'EmptySD3', 'FluxKontextImageScale')): print(k, json.dumps(d[k]['input'])[:420])
PY
log SETUP_DONE
