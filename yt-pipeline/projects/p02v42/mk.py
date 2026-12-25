import json
exec(open("txt.py").read())
TH1,TH2,TH3="TH@24-48","TH@96-112","TH@118-136"
TI1,TI2="TI@26-80","TI@80-136"
RG1,RG2,RG3="RG@14-70","RG@70-130","RG@140-200"
LT1,LT2="LT@2-62","LT@64-134"
DW1="DW@18-62"
RS1,RS2="RS@18-44","RS@58-140"
RL1,RL2,RL3="RL@2-30","RL@38-100","RL@120-200"
FU1,FU2,FU3="FU@8-24","FU@56-90","FU@96-136"
F21,F22="F2@32-80","F2@88-136"
AT1,AT2="AT@22-96","AT@110-122"
EG1,EG2="EG@46-80","EG@86-120"
SRC=[[FU3,RG1,LT1],[TH1,RL1],[TI1,RS1],[F21,LT2],[TH3,DW1],[RG2,TI2],[RG3,LT1],[TH2,AT1],[TI1,RS2],[LT2,RG1],
[TH1,TH3,TI2],[TI2,TH2],[AT1,AT2],[RL1,RL2],[DW1,RL3],[RS2,TI1],[AT1,F22],[RG2,RG3],[RG1,RG3],[EG1,EG2],
[RS1,RL3,AT2],[LT1,LT2],[F21,RL2],[FU2,FU3,F22],[TH2,LT2],[RG2,TI2],[AT1,EG2,FU2]]
assert len(SRC)==len(T)
S=[dict(src=s,label=t[0],cap=t[1],txt=t[2]) for s,t in zip(SRC,T)]
json.dump(S,open("script.json","w"),ensure_ascii=False,indent=1)
print(len(S),sum(len(s["txt"].split()) for s in S))
