"""vtracer every Qwen-Image PNG to SVG (on CPU), render each SVG back to PNG for judging, log size/paths/time."""
import glob, json, os, re, time
import vtracer, cairosvg

ROOT = "/workspace/figtest"
rows = []
for png in sorted(glob.glob(f"{ROOT}/out/qwen_image/*/*.png")):
    if png.endswith("_svgrender.png"): continue
    svg = png[:-4] + ".svg"
    t = time.time()
    vtracer.convert_image_to_svg_py(png, svg, colormode="color", hierarchical="stacked", mode="spline",
                                   filter_speckle=8, color_precision=6, layer_difference=16, corner_threshold=60,
                                   length_threshold=4.0, max_iterations=10, splice_threshold=45, path_precision=2)
    dt = round(time.time() - t, 2)
    txt = open(svg).read()
    cairosvg.svg2png(url=svg, write_to=png[:-4] + "_svgrender.png", output_width=1024, output_height=1024)
    rows.append({"png": png, "svg": svg, "secs": dt, "kb": round(len(txt) / 1024, 1), "paths": len(re.findall(r"<path", txt))})
    print(rows[-1], flush=True)
json.dump(rows, open(f"{ROOT}/logs/vtracer.json", "w"), indent=1)
print("VTRACER DONE")
