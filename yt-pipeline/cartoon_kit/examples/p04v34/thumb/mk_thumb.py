from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageOps
W,H=1280,720; F='../../../tools/fonts/Anton-Regular.ttf'
def load(p,c):
    im=Image.open(p).convert('RGB'); b=im.convert('L').point(lambda v:255 if v>18 else 0).getbbox(); im=im.crop(b)
    im=ImageOps.fit(im,(W//2,H),Image.LANCZOS,centering=c); im=ImageEnhance.Contrast(im).enhance(1.2); return ImageEnhance.Sharpness(im).enhance(1.4)
img=Image.new('RGB',(W,H)); img.paste(load('f_BF_75.png',(0.75,0.5)),(0,0)); img.paste(load('f_HS_429.png',(0.4,0.4)),(W//2,0))
d=ImageDraw.Draw(img); d.rectangle((W//2-5,0,W//2+5,H),fill=(255,222,0))
f=ImageFont.truetype(F,56)
for x,t,c in ((30,'MOLLY MOO-COW',(255,255,255)),(W//2+30,'VAN BEUREN · 1935',(255,80,60))):
    d.text((x,24),t,font=f,fill=c,stroke_width=7,stroke_fill=(0,0,0))
f=ImageFont.truetype(F,84); t1,t2="¡LA VACA QUE RETÓ ","A DISNEY!"; w=d.textlength(t1+t2,font=f); x=(W-w)/2; y=520
for t,c in ((t1,(255,255,255)),(t2,(255,222,0))):
    d.text((x,y),t,font=f,fill=c,stroke_width=11,stroke_fill=(0,0,0)); x+=d.textlength(t,font=f)
img.save('v01_thumbnail.jpg',quality=93)
