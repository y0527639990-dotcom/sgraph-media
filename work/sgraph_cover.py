import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
OS="/usr/share/fonts/truetype/google-fonts/ofl/opensans/OpenSans[wdth,wght].ttf"
import os
LOGO=os.path.join(os.path.dirname(os.path.abspath(__file__)),"sgraph_logo.png")
def F(s,b=True):
    f=ImageFont.truetype(OS,s,layout_engine=ImageFont.Layout.RAQM)
    try: f.set_variation_by_name("ExtraBold" if b else "Regular")
    except:
        try: f.set_variation_by_name("Bold" if b else "Regular")
        except: pass
    return f
W,H=1080,1920
THEMES={"brand":((64,209,232),(4,10,28)),"cyan":((64,209,232),(6,20,48)),"purple":((168,120,255),(22,10,48)),"gold":((255,196,64),(36,24,6)),"green":((74,222,128),(6,32,22)),"pink":((255,92,160),(40,8,28)),"blue":((90,150,255),(8,16,52))}
def make(frame,out,line1,line2,theme,rtl=True,tag=None):
    theme="brand"  # יצחק ביקש עיצוב אחיד, בלי צבעים
    acc,deep=THEMES[theme]
    bg=Image.open(frame).convert("RGB").resize((W,H))
    bg=ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(40))).enhance(0.35)
    tint=Image.new("RGB",(W,H),deep); bg=Image.blend(bg,tint,0.75 if theme=="brand" else 0.45)
    glow=Image.new("RGB",(W,H),(0,0,0)); ImageDraw.Draw(glow).ellipse((W/2-600,H/2-700,W/2+600,H/2+300),fill=((14,40,95) if theme=="brand" else tuple(int(c*0.55) for c in acc)))
    from PIL import ImageChops
    bg=ImageChops.add(bg,glow.filter(ImageFilter.GaussianBlur(200)))
    d=ImageDraw.Draw(bg)
    # safe zone for grid crop (center 1080x1440): keep text within y 300..1620
    lg=Image.open(LOGO).convert("RGB").resize((170,140)); m=Image.new("L",lg.size,0); ImageDraw.Draw(m).ellipse((6,0,164,140),fill=255)
    bg.paste(lg,(W//2-85,330),m.filter(ImageFilter.GaussianBlur(12)))
    d.text((W/2,505),"S-GRAPH",font=F(54),fill="white",anchor="mm")
    d.rounded_rectangle((W/2-150,555,W/2+150,563),4,fill=acc)
    dir_="rtl" if rtl else None
    y=800
    for ln,col,sz in [(line1,"white",120),(line2,acc,120)]:
        if not ln: continue
        f=F(sz)
        while d.textlength(ln,font=f,direction=dir_)>W-120: sz-=6; f=F(sz)
        d.text((W/2,y),ln,font=f,fill=col,anchor="mm",direction=dir_); y+=sz+30
    if tag:
        f=F(40); tw=d.textlength(tag,font=f,direction=dir_)
        d.rounded_rectangle((W/2-tw/2-40,1380,W/2+tw/2+40,1460),40,fill=acc)
        d.text((W/2,1420),tag,font=f,fill=deep,anchor="mm",direction=dir_)
    bg.save(out,quality=92)
if __name__=="__main__":
    a=sys.argv; make(a[1],a[2],a[3],a[4],a[5],a[6]=="rtl",a[7] if len(a)>7 else None)
