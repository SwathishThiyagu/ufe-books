"""Download the reference set and make square white-padded inputs (1024 for Qwen img2img, 448-ready for OmniSVG)."""
import json, os, sys, urllib.request
from PIL import Image

root = sys.argv[1] if len(sys.argv) > 1 else "/workspace/figtest"
refs = json.load(open(os.path.join(root, "scripts/refs.json")))
odir = os.path.join(root, "out/reference"); os.makedirs(odir, exist_ok=True)
sq = os.path.join(root, "work/ref_square"); os.makedirs(sq, exist_ok=True)
for r in refs:
    p = os.path.join(odir, r["file"])
    if not os.path.exists(p):
        req = urllib.request.Request(r["url"], headers={"User-Agent": "ufe-figtest/1.0 (educational test; contact via github SwathishThiyagu)"})
        open(p, "wb").write(urllib.request.urlopen(req, timeout=60).read())
    im = Image.open(p)
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA"); bg = Image.new("RGBA", im.size, (255, 255, 255, 255)); im = Image.alpha_composite(bg, im)
    im = im.convert("RGB")
    if r.get("crop_top"):
        im = im.crop((0, 0, im.width, int(im.height * r["crop_top"])))
    s = max(im.size); canvas = Image.new("RGB", (s, s), "white")
    canvas.paste(im, ((s - im.width) // 2, (s - im.height) // 2))
    canvas.resize((1024, 1024), Image.LANCZOS).save(os.path.join(sq, r["id"] + ".png"))
    print("ok", r["id"], im.size)
