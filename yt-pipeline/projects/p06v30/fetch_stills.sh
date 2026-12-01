#!/bin/bash
cd /tmp/claude-0/-home-user-testhub/bb4ef4fc-c670-5f4a-bf57-6ec4d730ed34/scratchpad
while IFS='|' read K Q; do
  for t in 1 2; do
    timeout 200 python3 -I tools/cimg.py p06v30/src $K "$Q" < /dev/null >> p06v30/cimg.log 2>&1
    [ -f p06v30/src/${K}_still.mp4 ] && break; sleep 60
  done; sleep 15
done <<'Q'
S1|Paella valenciana
S2|Risotto alla milanese
S3|Basmati rice grains
S4|Jasmine rice cooked
S5|Arborio rice grains
S6|Nigiri sushi
S7|Mango sticky rice
S8|Brown rice grains
S9|Black rice grains
S10|Red rice Camargue
S11|Wild rice Zizania grains
S12|Arroz con pollo
S13|Fried rice
S14|Rice terraces
S15|Bomba rice
S16|Biryani
S17|Arroz con leche
S18|Onigiri
S19|Gallo pinto
S20|Rice paddy harvest
Q
echo STILLSDONE >> p06v30/cimg.log
