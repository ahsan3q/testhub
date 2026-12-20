import json, sys
sys.path.insert(0, "/tmp/claude-0/s/699308201956/scratchpad/w/wk35d")
from nielsen_txt import T
SRC = [['AP@80-170', 'NG@72-118'], ['N2@25-62', 'PS@60-400'], ['FP@40-190', 'PA@290-370'], ['PI@15-60', 'FP@40-190'], ['PA@100-290', 'PS@400-760'], ['FP@40-190', 'PI@570-584'], ['PI@15-60', 'PS@60-400'], ['FP@40-190', 'PA@290-370'], ['FP@40-120', 'FP@120-190'], ['FP@40-190', 'PA@100-290'], ['PI@15-60', 'PS@60-400'], ['PI@570-584', 'PS@400-760'], ['AP@80-170', 'PA@290-370'], ['AP@80-170', 'AP@25-48'], ['AP@80-170', 'NG@17-58'], ['AP@80-170', 'PS@60-400'], ['PS@400-760', 'AP@80-170'], ['PS@60-400', 'PS@400-760'], ['NG@17-58', 'NG@72-118'], ['NG@72-118', 'N2@72-108'], ['N3@20-62', 'N3@70-90'], ['N3@20-62', 'N2@25-62'], ['N2@72-108', 'N3@20-62'], ['PS@400-760', 'N2@25-62'], ['PS@60-400', 'NG@17-58'], ['N2@72-108', 'N3@70-90'], ['NG@72-118', 'PA@290-370'], ['AP@80-170', 'NG@17-58']]
assert len(SRC) == len(T), (len(SRC), len(T))
S = [dict(src=s, label=l, cap=c, txt=t) for s, (l, c, t) in zip(SRC, T)]
json.dump(S, open("script.json", "w"), ensure_ascii=False, indent=1)
print(len(S), sum(len(s["txt"].split()) for s in S))
