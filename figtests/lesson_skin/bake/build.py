"""Build one lesson variant: original source + motion hook + MOTION data -> <out dir>/<name>.html (lesson_build --reuse).
usage: build.py <motion.json> <name> [--sheet]"""
import json, os, sys, shutil, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); LS = '/home/claude/ls'; EX = f'{LS}/ex'; ENG = f'{LS}/engine'
BASE = 'me-ic-u1-L2_four-stroke-two-stroke-si-and-ci'
def build(motion, name, sheet=False):
    out = f'{HERE}/out/{name}'; os.makedirs(out, exist_ok=True)
    src = open(f'{EX}/L2.js').read(); hook = open(f'{HERE}/motion_hook.js').read().replace('__MOTION__', json.dumps(motion, separators=(',', ':')))
    open(f'{out}/{name}.js', 'w').write(src + '\n' + hook + '\n')
    for ext in ('.mp3', '.words.json'): shutil.copy(f'{EX}/{BASE}_v5{ext}', f'{out}/{name}{ext}')
    r = subprocess.run(['python3', f'{ENG}/lesson_build.py', f'{out}/{name}.js', f'{out}/{name}.html', '--reuse'], capture_output=True, text=True)
    print(name, 'build rc', r.returncode, (r.stdout + r.stderr).strip().splitlines()[-1][:200] if (r.stdout + r.stderr).strip() else '')
    if r.returncode: print((r.stdout + r.stderr)[-1500:]); return None
    if sheet:
        env = dict(os.environ, NODE_PATH=subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip())
        q = subprocess.run(['python3', f'{ENG}/lesson_sheet.py', f'{out}/{name}.html', f'{out}/sheet', '--frames', '--play'], env=env, capture_output=True, text=True)
        open(f'{out}/sheet.log', 'w').write(q.stdout + q.stderr); print(name, 'sheet rc', q.returncode, (q.stdout + q.stderr).strip().splitlines()[-1][:200])
    return f'{out}/{name}.html'
if __name__ == '__main__':
    build(json.load(open(sys.argv[1])), sys.argv[2], '--sheet' in sys.argv)
