#!/usr/bin/env python3
"""lesson_skin: upgrade the figures of a built University-free-n-easy lesson with open-source image models, keeping voice,
timing, text and facts exactly. Never overwrites: writes <lesson>_v5.html beside the original (or --out).

  python3 lesson_skin.py <lesson.html> --style engine|bio|circuit|anatomy [--work DIR] [--engine DIR]          # 1. prepare
      -> extracts the lesson, sorts every picture's elements (structure vs text/leaders/arrows/callouts/tints/glows),
         renders plates, piece masks and silhouettes, writes the SDXL inputs + prompts to DIR/in and DIR/jobs.json
  (pod)  bash pod_setup.sh <raw URL of a folder holding jobs.json, pod_gen.py, in/>                           # 2. GPU
      -> ComfyUI SDXL + ControlNet Union (canny) img2img, rapidocr + LaMa, CLIP; zips skin_results.zip
  python3 lesson_skin.py <lesson.html> --style engine --results DIR_WITH_out_AND_results.json [--work DIR]     # 3. finish
      -> checks, per-piece WebP skins, hook into the lesson source, lesson_build.py --reuse, lesson_sheet.py --frames --play,
         before/after sheet and report.md
Needs: node + playwright (global), python3 with pillow, opencv, scipy; the engine folder (02_Data_Pack/lessons)."""
import json, os, re, subprocess, sys, shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def run(cmd, **kw):
    print('$', ' '.join(cmd)); r = subprocess.run(cmd, **kw)
    if r.returncode: sys.exit(f'failed: {cmd[1] if len(cmd) > 1 else cmd[0]}')


def main(a):
    if not a or a[0].startswith('-'): print(__doc__); sys.exit(2)
    lesson = os.path.abspath(a[0]); opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
    style = opt('--style', 'engine'); work = os.path.abspath(opt('--work', os.path.splitext(lesson)[0] + '_skinwork'))
    eng = os.path.abspath(opt('--engine', os.path.join(HERE, 'engine')))
    base = re.sub(r'(_v\d+)?$', '', os.path.splitext(os.path.basename(lesson))[0]); name = base + '_v5'
    out_html = os.path.abspath(opt('--out', os.path.join(os.path.dirname(lesson), name + '.html')))
    ex = os.path.join(work, 'ex'); env = dict(os.environ, NODE_PATH=subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip())
    res = opt('--results')
    if not res:
        run(['python3', os.path.join(eng, 'lesson_extract.py'), lesson, ex, '--as', name])
        run(['node', os.path.join(HERE, 'analyze.js'), lesson, os.path.join(work, 'an')], env=env)
        run(['python3', os.path.join(HERE, 'prep.py'), work, '--style', style])
        print(f'\nNext: put {work}/jobs.json, {work}/in/ and pod_gen.py in a folder the pod can fetch, run pod_setup.sh there, '
              f'then: python3 lesson_skin.py {a[0]} --style {style} --work {work} --results <unzipped skin folder>')
        return
    if os.path.exists(out_html): sys.exit(f'{out_html} exists: never overwritten')
    run(['python3', os.path.join(HERE, 'finish.py'), work, os.path.abspath(res), ex, name])
    fin = os.path.join(work, 'fin')
    for ext in ('.mp3', '.words.json'): shutil.copy(os.path.join(ex, name + ext), os.path.join(fin, name + ext))
    run(['python3', os.path.join(eng, 'lesson_build.py'), os.path.join(fin, name + '.js'), os.path.join(fin, name + '.html'), '--reuse'])
    r = subprocess.run(['python3', os.path.join(eng, 'lesson_sheet.py'), os.path.join(fin, name + '.html'), os.path.join(work, 'sheet'), '--frames', '--play'], env=env)
    print('lesson_sheet exit', r.returncode)
    shutil.copy(os.path.join(fin, name + '.html'), out_html); print('wrote', out_html)


if __name__ == '__main__':
    main(sys.argv[1:])
