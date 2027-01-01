import json
exec(open("txt.py").read())
MF1,MF2,MF3="MF@30-60","MF@60-100","MF@100-133"
EA1,EA2="EA@36-53","EA@67-126"
FD1,FD2,FD3="FD@12-37","FD@42-110","FD@135-162"
FM1,FM2="FM@34-80","FM@100-166"
PR1="PR@21-92"
HH1,HH2,HH3="HH@15-26","HH@52-73","HH@84-103"
CM1,CM2="CM@42-82","CM@99-136"
RJ1,RJ2="RJ@30-57","RJ@85-112"
BN1,BN2="BN@0-75","BN@75-150"
BM1,BM2="BM@0-75","BM@75-150"
MB1,MB2="MB@16-41","MB@59-78"
BB1="BB@0-34"; RW1="RW@40-56"
SRC=[[FD2,MF2,HH1],[BB1,FM1],[PR1,BM1],[MF1,MF2],[EA1,MF3],[FD1,FM1],[MB1,RJ1],[FD3,FM2],[HH1,MF3],[MB2,MB1],
[CM1,MB2],[BN1,BM1],[RJ2,EA2],[FD2,BN2,MB1],[PR1,CM1],[MF2,EA1],[HH2,BM2],[EA2,RJ1],[RJ1,RJ2],[PR1,CM2],
[HH3,BN2],[RW1,BB1,HH1],[FD1,FM2,MF1],[EA2,MB2],[FD3,FM1],[CM2,BN1,MF3],[FM2,FD2,CM1]]
assert len(SRC)==len(T),(len(SRC),len(T))
S=[dict(src=s,label=t[0],cap=t[1],txt=t[2]) for s,t in zip(SRC,T)]
json.dump(S,open("script.json","w"),ensure_ascii=False,indent=1)
print(len(S),sum(len(s["txt"].split()) for s in S))
