#!/bin/bash
# bake-off pod setup (fresh RunPod PyTorch pod, no volume): ComfyUI on 127.0.0.1 only, models by pattern from Hugging Face.
# usage: bash setup.sh <raw base url of this folder> <stage>    stage: base | wan | vace | 3d | vlm     progress -> /workspace/bake/setup.log
B=$1; ST=${2:-base}; W=/workspace/bake; mkdir -p $W/assets $W/out; L=$W/setup.log; cd $W
log(){ echo "$(date -u +%H:%M:%S) $*" >> $L; }
export HF_XET_HIGH_PERFORMANCE=1
D(){ python $W/dl.py "$@" >> $W/dl.log 2>&1; log "dl $1 $2 rc=$?"; }
if [ "$ST" = base ]; then
  log start
  for f in plan.json common.py dl.py stills.py wan.py vace.py vlm.py tri.py assets.txt; do curl -sfL $B/$f -o $f || log "MISSING $f"; done
  for f in $(cat assets.txt); do curl -sfL $B/assets/$f -o assets/$f || log "MISSING asset $f"; done
  log assets $(ls assets | wc -l)
  pip install -q "huggingface_hub[hf_xet]" rapidocr_onnxruntime imageio-ffmpeg opencv-python-headless scikit-image >> $W/pip.log 2>&1
  pip install -q --no-deps simple-lama-inpainting >> $W/pip.log 2>&1
  [ -d /workspace/ComfyUI ] || git clone -q --depth 1 https://github.com/comfyanonymous/ComfyUI.git /workspace/ComfyUI
  cd /workspace/ComfyUI; grep -viE '^(torch|torchvision|torchaudio)([<>=!~ ]|$)' requirements.txt > /tmp/req.txt; pip install -q -r /tmp/req.txt >> $W/pip.log 2>&1
  log comfy $(git rev-parse --short HEAD)
  D stabilityai/stable-diffusion-xl-base-1.0 '^sd_xl_base_1.0.safetensors$' checkpoints &
  D xinsir/controlnet-union-sdxl-1.0 'promax.safetensors$' controlnet controlnet-union-sdxl-promax.safetensors &
  wait
  nohup python main.py --listen 127.0.0.1 --port 18188 > $W/comfy.log 2>&1 &
  until curl -s 127.0.0.1:18188/system_stats > /dev/null; do sleep 2; done
  log comfy up; nvidia-smi --query-gpu=name,memory.total --format=csv,noheader >> $L
fi
if [ "$ST" = wan ]; then
  R=Comfy-Org/Wan_2.2_ComfyUI_Repackaged
  D $R 'diffusion_models/wan2.2_i2v_high_noise_14B_fp8_scaled.safetensors$' diffusion_models &
  D $R 'diffusion_models/wan2.2_i2v_low_noise_14B_fp8_scaled.safetensors$' diffusion_models &
  D $R 'vae/wan_2.1_vae.safetensors$' vae &
  D $R 'text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors$' text_encoders &
  D $R 'loras/wan2.2_i2v_lightx2v_4steps_lora_v1_high_noise.safetensors$' loras &
  D $R 'loras/wan2.2_i2v_lightx2v_4steps_lora_v1_low_noise.safetensors$' loras &
  wait; log wan done
fi
if [ "$ST" = vace ]; then
  R=Comfy-Org/Wan_2.1_ComfyUI_repackaged
  D $R 'diffusion_models/wan2.1_vace_14B_fp16.safetensors$' diffusion_models &
  D $R 'vae/wan_2.1_vae.safetensors$' vae &
  D $R 'text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors$' text_encoders &
  python - >> $W/dl.log 2>&1 <<'PY'
from huggingface_hub import list_repo_files
for r in ['Comfy-Org/Wan_2.1_ComfyUI_repackaged', 'Comfy-Org/Wan_2.2_ComfyUI_Repackaged']:
    print('LORAS', r, [f for f in list_repo_files(r) if 'lora' in f.lower()])
PY
  wait; log vace done
fi
log "stage $ST end"
