#!/bin/bash
# OmniSVG 1.1 8B: text-to-SVG (10 prompts) and image-to-SVG (reference set), 2 candidates each.
# Every stdout line is timestamped so model-load time and per-item time can be read from the log.
set -u
ROOT=/workspace/figtest
export HF_HOME=/workspace/hf
SIZE=${1:-8B}
cd /workspace/OmniSVG
PY=/root/venv_omni/bin/python
mkdir -p $ROOT/out/omnisvg/text $ROOT/out/omnisvg/text_v2 $ROOT/out/omnisvg/ref $ROOT/logs $ROOT/work/omni_ref_in
$PY - <<'EOF'
import json
P=json.load(open('/workspace/figtest/scripts/prompts.json'))
short={"anat":"clean medical atlas illustration, white background, soft shading, red arteries, blue veins, yellow nerves, ivory bone, no text","histo":"clean medical atlas histology illustration, white background, H&E pink and purple, no text"}
open('/workspace/figtest/work/omni_prompts.txt','w').write("\n".join(s["text"]+". "+short[s["style"]] for s in P["subjects"])+"\n")
open('/workspace/figtest/work/omni_prompts_v2.txt','w').write("\n".join(s["v2"] for s in P["subjects"])+"\n")
EOF
cp $ROOT/work/ref_square/*.png $ROOT/work/omni_ref_in/ 2>/dev/null
ts(){ while IFS= read -r l; do echo "$(date +%s.%N) $l"; done; }
echo "$(date +%s.%N) START text" > $ROOT/logs/omni_${SIZE}_text.log
$PY -u inference.py --task text-to-svg --input $ROOT/work/omni_prompts.txt --output $ROOT/out/omnisvg/text \
   --model-size $SIZE --num-candidates 2 --save-all-candidates --save-png --verbose 2>&1 | ts >> $ROOT/logs/omni_${SIZE}_text.log
echo "$(date +%s.%N) END text rc=${PIPESTATUS[0]}" >> $ROOT/logs/omni_${SIZE}_text.log
echo "$(date +%s.%N) START text_v2" > $ROOT/logs/omni_${SIZE}_text_v2.log
$PY -u inference.py --task text-to-svg --input $ROOT/work/omni_prompts_v2.txt --output $ROOT/out/omnisvg/text_v2 \
   --model-size $SIZE --num-candidates 2 --save-all-candidates --save-png --verbose 2>&1 | ts >> $ROOT/logs/omni_${SIZE}_text_v2.log
echo "$(date +%s.%N) END text_v2" >> $ROOT/logs/omni_${SIZE}_text_v2.log
echo "$(date +%s.%N) START ref" > $ROOT/logs/omni_${SIZE}_ref.log
$PY -u inference.py --task image-to-svg --input $ROOT/work/omni_ref_in --output $ROOT/out/omnisvg/ref \
   --model-size $SIZE --num-candidates 2 --save-all-candidates --save-png --verbose 2>&1 | ts >> $ROOT/logs/omni_${SIZE}_ref.log
echo "$(date +%s.%N) END ref" >> $ROOT/logs/omni_${SIZE}_ref.log
echo OMNI DONE
