import json
exec(open("txt.py").read())
GB1,GB2,GB3="GB@2-30","GB@35-110","GB@115-125"
SC1,SC2,SC3="SC@12-60","SC@62-135","SC@143-150"
GD1,GD2="GD@20-70","GD@72-145"
LT1,LT2,LT3="LT@10-20","LT@50-90","LT@97-118"
ST1="ST@2-108"
MB1,MB2,MB3,MB4,MB5,MB6="MB@2-25","MB@35-50","MB@65-85","MB@95-115","MB@127-145","MB@158-180"
G21,G22="G2@5-100","G2@105-140"
GA1,GA2="GA@2-90","GA@100-140"
SRC=[[SC2,GD2,GB2],[GB2,LT2],[MB1,MB3],[MB4,MB6],[MB2,ST1],[ST1,MB5],[MB6,ST1],[ST1,GB1],[GB1,GB2],[GB2,GB3],
[GB2,G21],[LT3,G22],[SC1,SC2],[SC2,SC1],[SC2,SC3],[G21,G22],[GD1,GD2],[GD1,GD2],[GD2,GB2],[LT2,LT3],
[LT2,LT1],[LT3,LT2],[GA1,LT2],[SC1,GD1],[G21,GD2],[GA1,GA2],[SC2,GD2,GB2]]
assert len(SRC)==len(T)
S=[dict(src=s,label=t[0],cap=t[1],txt=t[2]) for s,t in zip(SRC,T)]
json.dump(S,open("script.json","w"),ensure_ascii=False,indent=1)
print(len(S),sum(len(s["txt"].split()) for s in S))
