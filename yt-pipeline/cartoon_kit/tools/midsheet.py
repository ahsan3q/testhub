# usage: midsheet.py <proj> KEY [KEY..] -- writes chk/mid_KEY.jpg grid of frames every 30s
import sys,subprocess,os,re
from PIL import Image, ImageDraw
P=sys.argv[1]; os.makedirs(f"{P}/chk/m",exist_ok=True)
log={l.split('|')[0]:l.split('|')[1].rsplit(' ',2)[0] for l in open(f"{P}/dl_log.txt") if '|' in l}
for K in sys.argv[2:]:
    f=f"{P}/{log[K]}"; d=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
    ts=list(range(15,int(d)-5,max(15,int(d/20))))[:24]; ims=[]
    for t in ts:
        o=f"{P}/chk/m/{K}_{t}.jpg"; subprocess.run(["ffmpeg","-nostdin","-y","-loglevel","error","-ss",str(t),"-i",f,"-frames:v","1","-vf","scale=240:-2",o])
        if os.path.exists(o): ims.append((t,Image.open(o)))
    W=240;H=ims[0][1].height if ims else 180; g=Image.new("RGB",(W*6,(H+16)*((len(ims)+5)//6)),"black"); dr=ImageDraw.Draw(g)
    for i,(t,im) in enumerate(ims):
        x=(i%6)*W;y=(i//6)*(H+16); g.paste(im,(x,y)); dr.text((x+3,y+H+2),f"{K} {t}s",fill="yellow")
    g.save(f"{P}/chk/mid_{K}.jpg",quality=80); print(K,len(ims))
