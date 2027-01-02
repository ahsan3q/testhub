import subprocess,sys,os
from PIL import Image,ImageDraw
P='/tmp/claude-0/s/699308201956/scratchpad/w/p03v44'
k=sys.argv[1]; step=float(sys.argv[2]) if len(sys.argv)>2 else 10
f=f'{P}/src/{k}_slice.mp4'
d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
ts=[t for t in [i*step for i in range(int(d//step)+1)] if t<d-0.5]
os.makedirs(f'{P}/chk',exist_ok=True)
W,H=240,180; cols=10
im=Image.new('RGB',(cols*W,((len(ts)+cols-1)//cols)*H),'black'); dr=ImageDraw.Draw(im)
for i,t in enumerate(ts):
    o=f'/tmp/claude-0/s/699308201956/scratchpad/w/p03v44/chk/_f.jpg'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',f,'-frames:v','1','-vf',f'scale={W}:{H}',o])
    try: fr=Image.open(o)
    except: continue
    x,y=(i%cols)*W,(i//cols)*H; im.paste(fr,(x,y)); dr.rectangle([x,y,x+40,y+14],fill='black'); dr.text((x+2,y+1),f'{int(t)}',fill='yellow')
im.save(f'{P}/chk/{k}_sheet.jpg',quality=80); print(k,round(d,1),len(ts))
