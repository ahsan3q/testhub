import re,json
used={x.split('@')[0] for seg in json.load(open('script.json')) for x in seg['src']}
seen=set(); out=[]
for ln in open('src/licenses.txt'):
    p=ln.rstrip('\n').split('\t')
    if len(p)<4 or p[0] not in used or p[0] in seen: continue
    seen.add(p[0]); a=re.sub(r'<[^>]*>','',p[4] if len(p)>4 else '').strip()
    a=re.sub(r'\s+',' ',a)
    if not a or len(a)>60 or '<' in (p[4] if len(p)>4 else ''): a=a if a and len(a)<=60 and '<' not in a else 'autor indicado en la página del archivo'
    out.append(f"• {p[1].replace('File:','')} — {a} — {p[2]} — {p[3]}")
open('credits.txt','w').write('\n'.join(out)+'\n'); print(len(out),'credits; used stills',sorted(k for k in used if k.startswith('S')))
