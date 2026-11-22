import glob,os
from PIL import Image
os.makedirs('/workspace/anime2/prev',exist_ok=True)
for p in glob.glob('/workspace/anime2/raw/*.png'):
    q='/workspace/anime2/prev/'+os.path.basename(p)[:-4]+'.jpg'
    if not os.path.exists(q) or os.path.getmtime(q)<os.path.getmtime(p): Image.open(p).convert('RGB').save(q,quality=88)
