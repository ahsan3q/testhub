#!/bin/bash
cd /tmp/claude-0/-home-user-testhub/bb4ef4fc-c670-5f4a-bf57-6ec4d730ed34/scratchpad
while IFS='|' read K Q; do
  for t in 1 2; do
    timeout 200 python3 -I tools/cimg.py p06v34/src $K "$Q" < /dev/null >> p06v34/cimg.log 2>&1
    [ -f p06v34/src/${K}_still.mp4 ] && break; sleep 60
  done; sleep 15
done <<'Q'
S1|Black tea leaves cup
S2|Green tea cup Japanese
S3|Oolong tea leaves
S4|White tea silver needle
S5|Pu-erh tea cake
S6|Matcha tea bowl whisk
S7|Earl Grey tea cup
S8|Masala chai India cup
S9|Chamomile tea cup
S10|Yerba mate gourd bombilla
S11|Rooibos tea
S12|Bubble tea tapioca
S13|Iced tea glass
S14|Tea plantation Darjeeling
S15|Assam tea garden
S16|Moroccan mint tea glass
S17|Japanese tea ceremony
S18|Afternoon tea scones
S19|Tea bags
S20|Hibiscus tea
Q
echo STILLSDONE >> p06v34/cimg.log
