import json
exec(open("txt.py").read())
IM1,IM2,IM3="IM@6-48","IM@50-140","IM@142-178"
SG1="SG@25-120"
CH1,CH2="CH@6-45","CH@46-100"
SD="SD@2-145"
WS,WS2="WS@20-65","WS@74-86"
NB="NB@22-70"
OP1,OP2="OP@2-78","OP@84-106"
AT1,AT2,AT3="AT@6-36","AT@44-100","AT@106-115"
EG1,EG2="EG@2-120","EG@131-146"
LZ="LZ@6-112"
CB1,CB2,CB3="CB@32-122","CB@134-220","CB@230-415"
KB1,KB2,KB3,KB4="KB@18-38","KB@50-110","KB@120-175","KB@198-262"
DT="DT@30-120"
SRC=[[DT,IM2,OP1],[CB1,EG1],[LZ,WS],[LZ,NB],[WS,LZ],[WS,WS2],[LZ,CB2],[CH1,CB2],[CB1,CH2,CB3],[NB,SD],
[SD,NB],[LZ,NB],[SD,CH2],[KB1,KB2],[KB3,KB4],[KB2,SG1],[IM1,IM2],[IM2,IM3],[IM1,IM3],[IM2,AT1],
[AT2,SG1],[EG1,EG2],[OP1,OP2],[OP2,OP1],[DT,AT3],[DT,EG1],[CB3,IM2,DT]]
assert len(SRC)==len(T)
S=[dict(src=s,label=t[0],cap=t[1],txt=t[2]) for s,t in zip(SRC,T)]
json.dump(S,open("script.json","w"),ensure_ascii=False,indent=1)
print(len(S),sum(len(s["txt"].split()) for s in S))
