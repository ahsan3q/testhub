import json,sys,urllib.request
ident=sys.argv[1]; pat=sys.argv[2].lower() if len(sys.argv)>2 else ''
m=json.load(urllib.request.urlopen(urllib.request.Request("https://archive.org/metadata/"+ident,headers={'User-Agent':'research-script/1.0'}),timeout=40))
fs=[f for f in m['files'] if f['name'].lower().endswith(('.mp4','.ogv','.avi','.mpeg')) and pat in f['name'].lower() and not f['name'].endswith('.ia.mp4')]
fs.sort(key=lambda f:(not f['name'].lower().endswith('.mp4'), int(f.get('size',0) or 0)))
print(fs[0]['name'] if fs else '')
