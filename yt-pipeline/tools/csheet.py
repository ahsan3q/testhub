import sys,glob
from PIL import Image,ImageDraw
out,w,h,cols=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); files=sys.argv[5:]
rows=(len(files)+cols-1)//cols; S=Image.new('RGB',(cols*(w+6),rows*(h+6)),(40,40,40))
for k,f in enumerate(files):
    im=Image.open(f).convert('RGB'); im=im.resize((w,int(im.height*w/im.width)))
    if im.height>h: t=(im.height-h)//2; im=im.crop((0,t,w,t+h))
    S.paste(im,((k%cols)*(w+6),(k//cols)*(h+6)))
S.save(out,quality=88)
