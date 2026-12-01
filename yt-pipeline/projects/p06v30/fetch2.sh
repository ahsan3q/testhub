#!/bin/bash
cd /tmp/claude-0/-home-user-testhub/bb4ef4fc-c670-5f4a-bf57-6ec4d730ed34/scratchpad
until grep -q STILLSDONE p06v30/cimg.log; do sleep 30; done
while IFS='|' read K Q; do
  [ -f p06v30/src/${K}_still.mp4 ] && continue
  for t in 1 2; do timeout 200 python3 -I tools/cimg.py p06v30/src $K "$Q" < /dev/null >> p06v30/cimg.log 2>&1; [ -f p06v30/src/${K}_still.mp4 ] && break; sleep 60; done; sleep 15
done <<'Q'
S5|Carnaroli rice
S6|Nigirizushi
S12|Arroz con pollo dish
S16|Hyderabadi biryani
S17|Rice pudding cinnamon
S19|Gallo pinto Costa Rica
Q
echo STILLS2DONE >> p06v30/cimg.log
