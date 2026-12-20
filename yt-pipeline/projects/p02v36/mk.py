import json, sys
sys.path.insert(0, "/tmp/claude-0/s/699308201956/scratchpad/w/wk35d")
from wayne_txt import T
SRC = [
 ["SE@2-140", "BT@2-318"], ["SH@2-188", "ML@2-380"], ["SG@2-570", "LT@2-470"], ["BT@2-318", "SG@670-898"],
 ["BT@2-318", "LT@640-898"], ["BT@2-318", "AB@2-428"], ["SG@2-570", "LT@2-470"], ["SE@2-140", "AB@450-598"],
 ["SE@2-140", "ML@300-598"], ["BT@2-318", "SH@2-188"], ["AB@2-428", "SE@2-140"], ["ML@2-380", "AB@450-598"],
 ["ML@300-598", "LT@640-898"], ["SH@2-188", "AB@2-428"], ["SE@2-140", "SH@2-188"], ["ML@2-380", "AB@2-428"],
 ["TG@2-136", "SH@2-188"], ["SG@670-898", "BT@2-318"], ["AB@2-428", "ML@2-380"], ["SE@2-140", "SH@2-188"],
 ["BT@2-318", "SG@2-570"], ["SH@2-188", "TG@2-136"], ["ML@2-380", "SE@2-140"], ["AB@2-428", "BT@2-318"],
 ["LT@2-470", "ML@300-598"], ["SE@2-140", "TG@2-136"],
]
assert len(SRC) == len(T), (len(SRC), len(T))
S = [dict(src=s, label=l, cap=c, txt=t) for s, (l, c, t) in zip(SRC, T)]
json.dump(S, open("script.json", "w"), ensure_ascii=False, indent=1)
print(len(S), sum(len(s["txt"].split()) for s in S))
