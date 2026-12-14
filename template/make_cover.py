"""Grafika do posta (szablon C, Make It Easy). Użycie:
python3 make_cover.py --title "Nagłówek" --subtitle "Liczba lub fakt" --photo 1 --out grafika.png
Rozmiar 1080x1350 (Facebook + Instagram). --photo: 1-5 z folderu assets.
"""
import argparse, os, glob, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE=os.path.dirname(os.path.abspath(__file__)); ASSETS=HERE
W,H=1080,1350; LIME=(198,241,61); INK=(17,17,17); WHITE=(255,255,255)
def font(names,size):
    for n in names:
        hits=glob.glob(f'/usr/share/fonts/**/{n}',recursive=True)
        if hits: return ImageFont.truetype(hits[0],size)
    return ImageFont.truetype(glob.glob('/usr/share/fonts/**/DejaVuSans-Bold.ttf',recursive=True)[0],size)
BOLD=['InterDisplay-Bold.otf','Inter-Bold.otf']; MED=['InterDisplay-Medium.otf','Inter-Medium.otf']
XB=['InterDisplay-ExtraBold.otf','InterDisplay-Bold.otf']
def wrap(d,text,f,maxw):
    out,line=[],''
    for w in text.split():
        t=(line+' '+w).strip()
        if d.textlength(t,font=f)<=maxw: line=t
        else: out.append(line); line=w
    out.append(line); return out
def main():
    a=argparse.ArgumentParser(); a.add_argument('--title',required=True); a.add_argument('--subtitle',default='')
    a.add_argument('--photo',type=int,default=1); a.add_argument('--out',required=True)
    a.add_argument('--footer',default='arturlaski.pl · IT · AI · Automatyzacja'); p=a.parse_args()
    im=cv2.resize(cv2.imread(os.path.join(ASSETS,f'zdjecie-{p.photo}.jpg')),(W,H),interpolation=cv2.INTER_LANCZOS4)
    b,g,r=cv2.split(im); im=cv2.merge([cv2.subtract(b,10),g,cv2.add(r,10)])
    im=Image.fromarray(cv2.cvtColor(im,cv2.COLOR_BGR2RGB)).convert('RGBA')
    ys=np.arange(H); gr=np.zeros((H,W,4),np.uint8); gr[...,:3]=(20,14,8)
    gr[...,3]=(np.clip((ys-430)/(H-430),0,1)**1.3*250)[:,None].astype(np.uint8)
    top=np.clip(1-ys/200,0,1)*110; gr[...,3]=np.maximum(gr[...,3],top[:,None].astype(np.uint8))
    im.alpha_composite(Image.fromarray(gr,'RGBA')); d=ImageDraw.Draw(im)
    x,y,rr=60,56,46; d.ellipse([x,y,x+2*rr,y+2*rr],fill=LIME); fi=font(XB,int(rr*1.15))
    bb=d.textbbox((0,0),'it',font=fi); d.text((x+rr-(bb[2]-bb[0])/2-bb[0],y+rr-(bb[3]-bb[1])/2-bb[1]),'it',font=fi,fill=INK)
    d.text((x+2*rr+18,y+rr-24),'Make It Easy',font=font(BOLD,34),fill=WHITE)
    size=62; ft=font(BOLD,size); lines=wrap(d,p.title,ft,900)
    while len(lines)>3 and size>44: size-=4; ft=font(BOLD,size); lines=wrap(d,p.title,ft,900)
    lh=int(size*1.19); block=len(lines)*lh+(20+44 if p.subtitle else 0)
    y0=1200-block; y=y0
    for ln in lines: d.text((100,y),ln,font=ft,fill=WHITE); y+=lh
    if p.subtitle: d.text((100,y+20),p.subtitle,font=font(MED,34),fill=LIME); y+=64
    d.rectangle([60,y0,72,y],fill=LIME)
    d.text((60,1268),p.footer,font=font(MED,28),fill=(225,220,210))
    im.convert('RGB').save(p.out); print(p.out)
if __name__=='__main__': main()
