#!/bin/bash
# Fresh RunPod PyTorch pod: install ComfyUI (no torch reinstall), fetch Qwen-Image fp8 from Comfy-Org, set up rembg,
# then generate all v2 layers while the cut-out watcher runs beside it. Progress -> /workspace/v2/run.log
L=/workspace/v2/run.log
log(){ echo "$(date -u +%H:%M:%S) $*" >> $L; }
log start
cd /workspace
pip install -q "huggingface_hub[hf_xet]" >> /workspace/v2/pip.log 2>&1
# models (three files in parallel)
export HF_XET_HIGH_PERFORMANCE=1
R=Comfy-Org/Qwen-Image_ComfyUI
( hf download $R split_files/diffusion_models/qwen_image_fp8_e4m3fn.safetensors --local-dir /workspace/hfdl > /workspace/v2/dl1.log 2>&1; log dl unet done ) &
( hf download $R split_files/text_encoders/qwen_2.5_vl_7b_fp8_scaled.safetensors --local-dir /workspace/hfdl > /workspace/v2/dl2.log 2>&1; log dl te done ) &
( hf download $R split_files/vae/qwen_image_vae.safetensors --local-dir /workspace/hfdl > /workspace/v2/dl3.log 2>&1; log dl vae done ) &
# rembg in its own venv, model prefetched
( { python -m venv /workspace/rembgvenv || { pip install -q virtualenv && python -m virtualenv -q /workspace/rembgvenv; }; } && /workspace/rembgvenv/bin/pip install -q rembg onnxruntime pillow > /workspace/v2/rembg_pip.log 2>&1 \
  && cd /tmp && /workspace/rembgvenv/bin/python -I -c "from rembg import new_session; new_session('birefnet-general')" >> /workspace/v2/rembg_pip.log 2>&1; log rembg ready ) &
# ComfyUI
[ -d runpod-slim/ComfyUI ] || { mkdir -p runpod-slim && git clone -q --depth 1 https://github.com/comfyanonymous/ComfyUI.git runpod-slim/ComfyUI; }
cd runpod-slim/ComfyUI
grep -viE '^(torch|torchvision|torchaudio)([<>=!~ ]|$)' requirements.txt > /tmp/req_notorch.txt
pip install -q -r /tmp/req_notorch.txt >> /workspace/v2/pip.log 2>&1
log comfy deps done "$(git rev-parse --short HEAD)"
wait
for f in diffusion_models/qwen_image_fp8_e4m3fn.safetensors text_encoders/qwen_2.5_vl_7b_fp8_scaled.safetensors vae/qwen_image_vae.safetensors; do
  mkdir -p models/$(dirname $f); ln -sf /workspace/hfdl/split_files/$f models/$f; done
ls -la /workspace/hfdl/split_files/*/ >> $L
nohup python main.py --listen 127.0.0.1 --port 18188 > /workspace/v2/comfy.log 2>&1 &
until curl -s 127.0.0.1:18188/system_stats > /dev/null; do sleep 2; done
log comfy up
cd /tmp && nohup /workspace/rembgvenv/bin/python -I /workspace/v2/cutout_v2.py > /workspace/v2/cut.out 2>&1 &
cd /workspace/v2 && python -I run_anime_v2.py > /workspace/v2/gen.out 2>&1
log gen end rc=$?
