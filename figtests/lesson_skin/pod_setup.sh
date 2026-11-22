#!/bin/bash
# lesson_skin pod setup on a fresh RunPod PyTorch pod (no volume): ComfyUI (no torch reinstall), SDXL base 1.0 (Open RAIL++-M),
# xinsir ControlNet Union SDXL promax (Apache-2.0), rapidocr (Apache-2.0), LaMa via simple-lama-inpainting (Apache-2.0), CLIP ViT-B/32 (MIT).
# usage: bash pod_setup.sh <raw base url of the branch folder>   then it runs pod_gen.py. Progress -> /workspace/skin/run.log
B=$1; W=/workspace/skin; mkdir -p $W/in; L=$W/run.log
log(){ echo "$(date -u +%H:%M:%S) $*" >> $L; }
log start
cd $W && curl -sf $B/jobs.json -o jobs.json && curl -sf $B/pod_gen.py -o pod_gen.py
for id in $(python -c "import json;print(' '.join(j['id'] for j in json.load(open('jobs.json'))['jobs'] if not j.get('skip')))"); do
  for f in init ctrl; do curl -sf $B/in/${id}_$f.png -o in/${id}_$f.png; done; done
log inputs $(ls in | wc -l)
pip install -q "huggingface_hub[hf_xet]" rapidocr_onnxruntime >> $W/pip.log 2>&1
pip install -q --no-deps simple-lama-inpainting >> $W/pip.log 2>&1
export HF_XET_HIGH_PERFORMANCE=1
( hf download stabilityai/stable-diffusion-xl-base-1.0 sd_xl_base_1.0.safetensors --local-dir /workspace/hfdl > $W/dl1.log 2>&1; log dl sdxl ) &
( hf download xinsir/controlnet-union-sdxl-1.0 diffusion_pytorch_model_promax.safetensors --local-dir /workspace/hfdl > $W/dl2.log 2>&1; log dl cn ) &
( hf download openai/clip-vit-base-patch32 --local-dir /workspace/hfdl/clip > $W/dl3.log 2>&1; log dl clip ) &
[ -d /workspace/runpod-slim/ComfyUI ] || { mkdir -p /workspace/runpod-slim && git clone -q --depth 1 https://github.com/comfyanonymous/ComfyUI.git /workspace/runpod-slim/ComfyUI; }
cd /workspace/runpod-slim/ComfyUI
grep -viE '^(torch|torchvision|torchaudio)([<>=!~ ]|$)' requirements.txt > /tmp/req_notorch.txt
pip install -q -r /tmp/req_notorch.txt >> $W/pip.log 2>&1
log comfy deps "$(git rev-parse --short HEAD)"
wait
mkdir -p models/checkpoints models/controlnet
ln -sf /workspace/hfdl/sd_xl_base_1.0.safetensors models/checkpoints/sd_xl_base_1.0.safetensors
ln -sf /workspace/hfdl/diffusion_pytorch_model_promax.safetensors models/controlnet/controlnet-union-sdxl-promax.safetensors
nohup python main.py --listen 127.0.0.1 --port 18188 > $W/comfy.log 2>&1 &
until curl -s 127.0.0.1:18188/system_stats > /dev/null; do sleep 2; done
log comfy up
cd $W && HF_HUB_OFFLINE=0 python -c "import os;os.environ['HF_HOME']='/workspace/hfcache'" && \
  sed -i "s#'openai/clip-vit-base-patch32'#'/workspace/hfdl/clip'#g" pod_gen.py && python -I pod_gen.py $W > $W/gen.out 2>&1
log gen end rc=$?
cd /workspace && python -c "
import zipfile,glob,os
z=zipfile.ZipFile('/workspace/skin_results.zip','w',zipfile.ZIP_DEFLATED)
for f in glob.glob('skin/out/*.png')+['skin/results.json','skin/workflow_api_skin.json','skin/gen.out','skin/run.log']:
    if os.path.exists(f): z.write(f)
z.close()"
log zipped
