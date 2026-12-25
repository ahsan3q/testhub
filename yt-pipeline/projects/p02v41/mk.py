import json
exec(open("txt.py").read())
SM1,SM2,SM3="SM@32-80","SM@102-152","SM@160-218"
SB1,SB2,SB3="SB@6-58","SB@62-130","SB@140-198"
BF1,BF2="BF@8-62","BF@70-142"
SR1,SR2="SR@2-100","SR@110-178"
BV1,BV2="BV@8-70","BV@72-150"
BW1,BW2="BW@34-100","BW@100-136"
AC1,AC2="AC@20-48","AC@104-178"
KF1,KF2="KF@2-38","KF@62-100"
FG1,FG2,FG3="FG@40-100","FG@110-140","FG@140-176"
FT1,FT2,FT3="FT@8-32","FT@38-82","FT@128-143"
RT1,RT2="RT@2-70","RT@96-148"
BC1,BC2="BC@100-150","BC@150-198"
NM1="NM@2-148"
BE1="BE@76-150"
SRC=[[SM3,FG1,BE1],[BC1,RT1],[BV1,SR1],[SR1,BW1],[FG2,SM2],[AC1,BV2],[BW1,AC2],[BV2,BW2],[BV1,BW1],[BW2,BV2],
[AC2,AC1],[BW1,NM1],[SM2,SM3],[SM1,SM3],[SR2,BF1],[BF1,BF2],[SB1,SR1],[SB2,SB3],[SB3,BC2],[BC1,BC2],
[KF1,NM1,KF2],[FG1,FG3],[FG2,RT2],[BE1,RT1],[RT2,BE1],[FT1,FT2,FT3],[SM1,FG3,BC2]]
assert len(SRC)==len(T)
S=[dict(src=s,label=t[0],cap=t[1],txt=t[2]) for s,t in zip(SRC,T)]
json.dump(S,open("script.json","w"),ensure_ascii=False,indent=1)
print(len(S),sum(len(s["txt"].split()) for s in S))
