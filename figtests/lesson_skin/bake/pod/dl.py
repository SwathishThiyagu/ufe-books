"""download one file of a Hugging Face repo by pattern and link it into a ComfyUI models folder. usage: dl.py <repo> <regex> <models subdir> [link name]"""
import sys, re, os
from huggingface_hub import list_repo_files, hf_hub_download
repo, pat, sub = sys.argv[1:4]; fs = [f for f in list_repo_files(repo) if re.search(pat, f)]
if not fs: print('NOFILE', repo, pat); sys.exit(1)
f = sorted(fs, key=len)[0]; p = hf_hub_download(repo, f, local_dir='/workspace/hfdl/' + repo.replace('/', '__'))
d = f'/workspace/ComfyUI/models/{sub}'; os.makedirs(d, exist_ok=True); name = sys.argv[4] if len(sys.argv) > 4 else os.path.basename(f)
if os.path.lexists(f'{d}/{name}'): os.remove(f'{d}/{name}')
os.symlink(p, f'{d}/{name}'); print('OK', repo, f, '->', sub + '/' + name, os.path.getsize(p) >> 20, 'MB')
