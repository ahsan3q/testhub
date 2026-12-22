import json
exec(open("txt.py").read())
DH1,DH2,DH3="DH@2-60","DH@66-84","DH@95-145"
SS1,SS2,SS3="SS@7-30","SS@37-95","SS@100-130"
TM1,TM2="TM@32-95","TM@105-130"
FE1,FE2,FE3="FE@8-26","FE@30-45","FE@55-84"
AR1,AR2,AR3="AR@7-50","AR@66-125","AR@137-160"
UB1,UB2,UB3="UB@10-40","UB@50-70","UB@95-116"
LB,HH="LB@12-115","HH@10-60"
ET1,ET2="ET@10-40","ET@76-125"
MO="MO@405-598"
LP1,LP2="LP@3-85","LP@95-120"
SRC=[[DH3,LP1],[SS3,UB3,DH1],[ET1,LB],[ET2,MO],[LB,MO],[HH,ET1],[MO,ET2],[ET1,MO],[DH1,DH2],[DH3,ET2],
[DH1,DH3],[DH3,DH2],[DH1,LB],["DH@2-40",DH3],[HH,LB],[LB,ET2],[LB,DH3],[TM1,TM2],[FE1,FE3,FE2],[AR1,AR2,AR3],
[SS2,SS3,SS1],[UB1,UB2,UB3],[ET1,LP2],[LP1,LP2],[LP1,UB3],[SS3,UB2],[DH3,FE3]]
assert len(SRC)==len(T)
S=[dict(src=s,label=t[0],cap=t[1],txt=t[2]) for s,t in zip(SRC,T)]
json.dump(S,open("script.json","w"),ensure_ascii=False,indent=1)
print(len(S),sum(len(s["txt"].split()) for s in S))
