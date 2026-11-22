import sys; sys.path.insert(0,'/home/claude/ft')
from PIL import Image, ImageDraw
from make_sheets import font
L=sys.argv[1]; out=sys.argv[2]
W,H=480,270; HD=34; f=font(20)
def checker(w,h,s=16):
    c=Image.new('RGB',(w,h),(255,255,255)); d=ImageDraw.Draw(c)
    for y in range(0,h,s):
        for x in range(0,w,s):
            if (x//s+y//s)%2: d.rectangle([x,y,x+s-1,y+s-1],fill=(205,205,205))
    return c
scenes=['hook','garage','fuel','outro']
cols=['bg','mid (cut-out)','fg (cut-out)','composite']
sheet=Image.new('RGB',(4*W+10,HD+8*(H+HD)),'white'); d=ImageDraw.Draw(sheet)
for i,c in enumerate(cols): d.text((i*W+8,6),c,fill='black',font=font(24))
r=0
for s in scenes:
    for t in (1,2):
        y=HD+r*(H+HD); d.text((8,y+6),f'{s}  try {t}',fill=(60,60,60),font=f)
        bg=Image.open(f'{L}/{s}_bg_try{t}.png').convert('RGBA'); comp=bg.copy()
        tiles=[bg.convert('RGB')]
        for k in ('mid','fg'):
            im=Image.open(f'{L}/{s}_{k}_try{t}.png').convert('RGBA')
            ch=checker(1920,1080,48).convert('RGBA'); ch.alpha_composite(im); tiles.append(ch.convert('RGB'))
            comp.alpha_composite(im)
        tiles.append(comp.convert('RGB'))
        for i,tl in enumerate(tiles): sheet.paste(tl.resize((W-6,H-6)),(i*W+3,y+HD))
        r+=1
sheet.save(out,quality=88)
