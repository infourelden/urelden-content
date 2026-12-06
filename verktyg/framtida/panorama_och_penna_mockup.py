import sys, json, math, random; sys.path.insert(0,'/home/claude/urelden-content/verktyg')
import notes_render as nr
from notes_render import *
from PIL import Image, ImageOps, ImageDraw, ImageFilter
RED=(214,48,39)

def pen_ellipse(d, box, color=RED, w=7, seed=1):
    rnd=random.Random(seed); x0,y0,x1,y1=box
    cx,cy=(x0+x1)/2,(y0+y1)/2; rx=(x1-x0)/2+30; ry=(y1-y0)/2+18
    rot=math.radians(rnd.uniform(-4,-1)); pts=[]
    start=rnd.uniform(3.6,4.2); n=90
    for i in range(n+1):
        t=start+i/n*2*math.pi*1.12
        k=1+0.04*math.sin(3*t+rnd.random())+0.03*(i/n)
        x=rx*k*math.cos(t); y=ry*k*math.sin(t)
        pts.append((cx+x*math.cos(rot)-y*math.sin(rot), cy+x*math.sin(rot)+y*math.cos(rot)))
    for j in range(len(pts)-1):
        ww=int(w*(0.6+0.4*math.sin(math.pi*j/len(pts))))+2
        d.line([pts[j],pts[j+1]],fill=color,width=ww)
        d.ellipse([pts[j][0]-ww/2,pts[j][1]-ww/2,pts[j][0]+ww/2,pts[j][1]+ww/2],fill=color)

def pen_underline(d, x0, x1, y, color=RED, w=7, seed=2):
    rnd=random.Random(seed)
    for k,(dy,sx,ex) in enumerate([(0,-6,10),(13,8,-14)]):
        pts=[]
        for i in range(41):
            t=i/40; x=x0+sx+(x1+ex-x0-sx)*t
            pts.append((x, y+dy+3*math.sin(t*math.pi*2+rnd.random())+ (k*-4*t)))
        for j in range(40):
            ww=int(w*(0.55+0.45*math.sin(math.pi*j/40)))+2
            d.line([pts[j],pts[j+1]],fill=color,width=ww)
            d.ellipse([pts[j][0]-ww/2,pts[j][1]-ww/2,pts[j][0]+ww/2,pts[j][1]+ww/2],fill=color)

def card_slide(bgimg, idx, total, rubrik=None, under=None, stampel=None, text=None, mark=None, blur=True):
    """mark: ('ring'|'linje', ord)."""
    img = (dark(bgimg.filter(ImageFilter.GaussianBlur(3)),0.25) if (blur and idx>1) else dark(bgimg,0.15)).convert("RGBA")
    x0,x1=90,W-90
    if idx==1:
        fh=vfont(TT,84,wght=800); fs=vfont(TT,50,wght=500)
        L=[(wrap(rubrik,fh,W-260),fh,int(84*1.18),(20,20,20)),(wrap(under,fs,W-260),fs,int(50*1.34),(85,80,72))]
        header=175+90; card_h=header+sum(len(l)*lh for l,_,lh,_ in L)+36+110
    else:
        f=vfont(TT,56,wght=600); ls=[]
        for pi,para in enumerate(text.split('\n')):
            if pi: ls.append(None)
            ls+=wrap(para,f,W-260)
        L=[(ls,f,int(56*1.32),(20,20,20))]
        header=175; card_h=header+sum(1 for l in ls if l)*L[0][2]+sum(1 for l in ls if l is None)*int(L[0][2]*0.45)+110
    y0=int(H/2-card_h/2)
    sh=Image.new("RGBA",(W,H),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle([x0,y0+18,x1,y0+card_h+18],46,fill=(0,0,0,130))
    img=Image.alpha_composite(img,sh.filter(ImageFilter.GaussianBlur(24)))
    if idx==1:
        cl=Image.new("RGBA",(W,H),(0,0,0,0)); ImageDraw.Draw(cl).rounded_rectangle([x0,y0,x1,y0+card_h],46,fill=(252,251,247,255)); img=Image.alpha_composite(img,cl)
    else: img=glass_card(img,(x0,y0,x1,y0+card_h))
    d=ImageDraw.Draw(img); small=vfont(TT,34,wght=500)
    d.text((x0+44,y0+40),"‹ Anteckningar",font=small,fill=(227,160,8))
    d.text((x1-44-small.getlength("Klar"),y0+40),"Klar",font=vfont(TT,34,wght=700),fill=(227,160,8))
    d.text((x0+44,y0+98),f"{idx}/{total}",font=vfont(TT,28,wght=500),fill=(130,130,130))
    logo(d,img,x1-40-logo_width(30),y0+card_h-70,30,DARK,FL_DARK)
    y=y0+175
    if idx==1 and stampel:
        cf=vfont(TT,40,wght=800); tw=cf.getlength(stampel)
        d.rounded_rectangle([x0+44,y-14,x0+44+tw+44,y+56],18,fill=RED); d.text((x0+66,y-4),stampel,font=cf,fill=(255,255,255)); y+=90
    marks=[]
    for gi,(lines,f,lh,col) in enumerate(L):
        sp=f.getlength(" ")
        for line in lines:
            if line is None: y+=int(lh*0.45); continue
            x=x0+44
            for w,hl in line:
                ww=f.getlength(w)
                if hl and mark is None: d.rectangle([x-4,y+f.size*0.45,x+ww+4,y+f.size*1.08],fill=(255,214,10))
                if hl and mark: marks.append((x,y,ww,f))
                d.text((x,y),w,font=f,fill=col); x+=ww+sp
            y+=lh
        y+=36
    for (x,yy,ww,f) in marks:
        bb=f.getbbox("Hg")
        if mark=='ring': pen_ellipse(d,(x,yy+bb[1]+4,x+ww,yy+bb[3]-6))
        else: pen_underline(d,x,x+ww,yy+bb[3]+6)
    return img.convert("RGB")

def strip(ims, gap, name, labels=None, scale=0.4):
    w=int(W*scale); h=int(H*scale)
    top=60 if labels else 0
    c=Image.new("RGB",(len(ims)*w+(len(ims)-1)*gap,h+top),(255,255,255)); d=ImageDraw.Draw(c)
    for i,im in enumerate(ims):
        c.paste(im.resize((w,h),Image.LANCZOS),(i*(w+gap),top))
        if labels: d.text((i*(w+gap)+8,12),labels[i],font=vfont(TT,32,wght=700),fill=(20,20,20))
    c.save(name,quality=88)

p=[x for x in json.load(open('/home/claude/urelden-content/slides/2026-12-05/posts.json')) if x['id']=='p5_fn1971'][0]
H_=p['hook']
# 1) PANORAMA: ett brett band ur ett foto delas på 4 slides
ph=Image.open('/home/claude/urelden-content/bakgrunder/ahmet-yuksek-izpRzDlxDv0-unsplash.jpg').convert('RGB')
pw,phh=ph.size; bh=int(pw/ (4*W/H)); cy=int(phh*0.47)
band=ph.crop((0,cy-bh//2,pw,cy+bh//2)).resize((4*W,H),Image.LANCZOS)
tiles=[band.crop((i*W,0,(i+1)*W,H)) for i in range(4)]
texts=[None,p['slides'][1],p['slides'][2],p['slides'][6]]
pano=[card_slide(tiles[0],1,4,H_['rubrik'],H_['under'],H_['stampel'],blur=False)]+[card_slide(tiles[i],i+1,4,text=texts[i],blur=False) for i in (1,2,3)]
strip(pano,0,'/tmp/mock/panorama_somlos.jpg')
strip(pano,24,'/tmp/mock/panorama_slides.jpg')
# 2) HANDRITAT: ring runt ordet på första, understrykning på slide 2
bg=ImageOps.fit(Image.open(f"/tmp/bg/{p['bakgrund']}").convert("RGB"),(W,H),Image.LANCZOS)
hand=[card_slide(bg,1,7,H_['rubrik'],H_['under'],H_['stampel'],mark='ring'),
      card_slide(bg,2,7,text=p['slides'][1],mark='linje'),
      card_slide(bg,1,7,H_['rubrik'],H_['under'],H_['stampel'])]
strip(hand,24,'/tmp/mock/handritat.jpg',["Ring runt ordet","Understrykning","Som nu (gul)"],scale=0.42)
