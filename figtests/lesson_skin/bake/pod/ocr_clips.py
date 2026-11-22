"""OCR three frames (first, middle, last) of every clip: any letters or numbers the video model drew on the parts. -> out/ocr_clips.json"""
import os, json, glob, subprocess, shutil, numpy as np, cv2
from common import W, ffmpeg
from rapidocr_onnxruntime import RapidOCR
ocr = RapidOCR(); res = {}
for f in sorted(glob.glob(f'{W}/out/clips/*.mp4')):
    if f.endswith('_mask.mp4'): continue
    c = cv2.VideoCapture(f); n = int(c.get(cv2.CAP_PROP_FRAME_COUNT)); hits = []
    for k in sorted(set([0, n // 2, max(0, n - 1)])):
        c.set(cv2.CAP_PROP_POS_FRAMES, k); ok, fr = c.read()
        if not ok: continue
        r, _ = ocr(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)); hits += [[k, t, round(float(s), 2)] for b, t, s in (r or []) if float(s) > .6 and len(t.strip()) >= 2]
    res[os.path.basename(f)[:-4]] = hits
json.dump(res, open(f'{W}/out/ocr_clips.json', 'w'), indent=1); print('OCR CLIPS DONE', sum(1 for v in res.values() if v), 'of', len(res), 'clips with text', flush=True)
