from PIL import Image, ImageOps, ImageDraw
import os
src=Image.open('logo.png').convert('L')
mask=ImageOps.invert(src).point(lambda v:0 if v<12 else v)
mask=mask.crop(mask.getbbox())
def render(size,w,h):
    img=Image.new('RGB',size,(0,0,0))
    r=min(w/mask.width,h/mask.height)
    m=mask.resize((int(mask.width*r),int(mask.height*r)),Image.LANCZOS)
    img.paste(Image.new('RGB',m.size,(255,255,255)),((size[0]-m.width)//2,(size[1]-m.height)//2),m)
    return img
def icon(s,sc,rnd=False):
    img=render((s,s),int(s*sc),int(s*sc*.6)).convert('RGBA')
    if rnd:
        mk=Image.new('L',(s,s),0);ImageDraw.Draw(mk).ellipse((0,0,s-1,s-1),fill=255)
        o=Image.new('RGBA',(s,s),(0,0,0,0));o.paste(img,(0,0),mk);return o
    return img
def fg(s,sc):
    img=Image.new('RGBA',(s,s),(0,0,0,0))
    r=min(s*sc/mask.width,s*sc*.6/mask.height)
    m=mask.resize((int(mask.width*r),int(mask.height*r)),Image.LANCZOS)
    img.paste(Image.new('RGBA',m.size,(255,255,255,255)),((s-m.width)//2,(s-m.height)//2),m)
    return img
for d,(l,a) in {'mdpi':(48,108),'hdpi':(72,162),'xhdpi':(96,216),'xxhdpi':(144,324),'xxxhdpi':(192,432)}.items():
    p=f'android-res/mipmap-{d}';os.makedirs(p,exist_ok=True)
    icon(l,.86).save(p+'/ic_launcher.png')
    icon(l,.78,True).save(p+'/ic_launcher_round.png')
    fg(a,.58).save(p+'/ic_launcher_foreground.png')
os.makedirs('android-res/values',exist_ok=True)
open('android-res/values/ic_launcher_background.xml','w').write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">#000000</color>\n</resources>\n')
render((2000,2000),900,500).save('splash.png')
