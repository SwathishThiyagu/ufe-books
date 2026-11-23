#!/bin/bash
# Open-source agent run: vLLM (Qwen3.6-27B) + OpenHands Software Agent SDK, on one 80 GB GPU. Everything on 127.0.0.1.
# usage: bash setup_os.sh <raw base url of figtests/lesson_skin/os>      progress -> /workspace/os/setup.log
B=$1; W=/workspace/os; mkdir -p $W/job $W/out; L=$W/setup.log; cd $W
log(){ echo "$(date -u +%H:%M:%S) $*" >> $L; }
NAME=me-ic-u1-L2_four-stroke-two-stroke-si-and-ci
log start
curl -sfL $B/pod/agent.py -o agent.py; mkdir -p tools; curl -sfL $B/pod/shot.py -o tools/shot.py
curl -sfL "$B/input/$NAME.html" -o "job/${NAME}_os.html"; log "lesson copy $(md5sum job/${NAME}_os.html | cut -c1-32) $(stat -c %s job/${NAME}_os.html)"
pip install -q uv "huggingface_hub[hf_xet]" playwright pillow >> $W/pip.log 2>&1
( python3 -m playwright install --with-deps chromium >> $W/pip.log 2>&1; python3 tools/shot.py job/*_os.html 3 > $W/shot_test.txt 2>&1; log "shot test $(tail -c 300 $W/shot_test.txt)" ) &
# model: the official FP8 build if it exists (half the memory, more room for context), else BF16
python - > $W/model.txt 2>> $W/pip.log <<'PY'
from huggingface_hub import list_repo_files
for r in ('Qwen/Qwen3.6-27B-FP8', 'Qwen/Qwen3.6-27B'):
    try:
        if any(f.endswith('.safetensors') for f in list_repo_files(r)): print(r); break
    except Exception: pass
PY
M=$(head -1 $W/model.txt); log "model $M"
( HF_XET_HIGH_PERFORMANCE=1 python -c "from huggingface_hub import snapshot_download; snapshot_download('$M', local_dir='/workspace/model', allow_patterns=['*.json','*.safetensors','*.txt','*.model','*.jinja','*.py'])" > $W/dl.log 2>&1; log "model downloaded $(du -sh /workspace/model | cut -f1)" ) &
( uv venv -q /workspace/vv --python 3.12 && uv pip install -q --python /workspace/vv/bin/python vllm --torch-backend=auto >> $W/pip.log 2>&1; log "vllm $(/workspace/vv/bin/python -c 'import vllm; print(vllm.__version__)' 2>&1 | tail -1)" ) &
( uv venv -q /workspace/ohv --python 3.12 && uv pip install -q --python /workspace/ohv/bin/python openhands-sdk openhands-tools >> $W/pip.log 2>&1; log "openhands $(/workspace/ohv/bin/python -c 'import importlib.metadata as m; print(m.version(\"openhands-sdk\"))' 2>&1 | tail -1)" ) &
wait
serve(){ /workspace/vv/bin/vllm serve /workspace/model --served-model-name "$M" --host 127.0.0.1 --port 8000 --max-model-len $1 --gpu-memory-utilization 0.92 \
    --limit-mm-per-prompt '{"image":8,"video":0}' --reasoning-parser qwen3 --enable-auto-tool-choice --tool-call-parser qwen3_coder --enable-prefix-caching $2 > $W/vllm.log 2>&1 & echo $!; }
up(){ for i in $(seq 1 120); do curl -sf 127.0.0.1:8000/v1/models > /dev/null && return 0; kill -0 $1 2>/dev/null || return 1; sleep 5; done; return 1; }
P=$(serve 131072 "--speculative-config {\"method\":\"qwen3_next_mtp\",\"num_speculative_tokens\":2}")
if up $P; then log "vllm up: 128k context + MTP"; else
  kill $P 2>/dev/null; sleep 5; cp $W/vllm.log $W/vllm_try1.log; P=$(serve 65536 "")
  if up $P; then log "vllm up: 64k context, no MTP"; else log "VLLM FAILED"; exit 1; fi
fi
curl -s 127.0.0.1:8000/metrics | grep -E "^vllm:(prompt|generation)_tokens_total" > $W/out/metrics_before.txt
log READY_FOR_AGENT; while [ ! -f GO ]; do sleep 2; done; log AGENT_START
MODEL="$M" FORCE_VISION=$(cat GO) timeout 2400 /workspace/ohv/bin/python agent.py > $W/out/agent.log 2>&1; log "AGENT_EXIT rc=$?"
curl -s 127.0.0.1:8000/metrics | grep -E "^vllm:(prompt|generation)_tokens_total" > $W/out/metrics_after.txt
cp "job/${NAME}_os.html" out/ 2>/dev/null; ls -la job > out/job_ls.txt; log "out $(md5sum out/${NAME}_os.html | cut -c1-32) $(stat -c %s out/${NAME}_os.html)"
log ALL_DONE
