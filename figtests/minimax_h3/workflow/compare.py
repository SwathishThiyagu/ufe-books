import sys; sys.path.insert(0,'/home/claude/ft')
from PIL import Image, ImageDraw
from make_sheets import font
S=['01_heart','05_nephron','04_cranial_floor','07_ear','10_liver_lobule']
h3={'01_heart':'01_heart_a_00002_'}
cols=['Reference','OCR + LaMa','Qwen-Edit (a)','Qwen-Edit (b)','H3 (a) de-text','H3 (b) +recolour']
def paths(s):
    return ['/home/claude/ufe-books/figtests/minimax_h3/inputs/%s.png'%s,
     '/home/claude/ft/res/out/ocr_lama/%s_ocr_lama.png'%s,
     '/home/claude/ft/res/out/qwen_edit/%s_a_detext.png'%s,
     '/home/claude/ft/res/out/qwen_edit/%s_b_detext_recolour.png'%s,
     'res/'+h3.get(s,s+'_a_00001_')+'.png','res/%s_b_00001_.png'%s]
T=400; H=30; f=font(20); fb=font(24)
W=T*len(cols); img=Image.new('RGB',(W,H+len(S)*(T+H)),'white'); d=ImageDraw.Draw(img)
for i,c in enumerate(cols): d.text((i*T+8,4),c,fill='black',font=fb)
for r,s in enumerate(S):
    y=H+r*(T+H)
    d.text((8,y+4),s,fill=(90,90,90),font=f)
    for i,p in enumerate(paths(s)):
        im=Image.open(p).convert('RGB'); im.thumbnail((T-8,T-8))
        img.paste(im,(i*T+4+(T-8-im.width)//2,y+H))
img.save(sys.argv[1],quality=88)
