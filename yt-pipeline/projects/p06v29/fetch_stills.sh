#!/bin/bash
cd /tmp/claude-0/-home-user-testhub/bb4ef4fc-c670-5f4a-bf57-6ec4d730ed34/scratchpad
while IFS='|' read K Q; do
  for t in 1 2; do
    timeout 200 python3 -I tools/cimg.py p06v29/src $K "$Q" < /dev/null >> p06v29/cimg.log 2>&1
    [ -f p06v29/src/${K}_still.mp4 ] && break; sleep 60
  done; sleep 15
done <<'Q'
S1|Dark chocolate bar
S2|Milk chocolate bar
S3|White chocolate
S4|Ruby chocolate
S5|Chocolate de mesa Oaxaca
S6|Cocoa powder
S7|Gianduiotto
S8|Chocolate truffles
S9|Belgian pralines
S10|Cacao pod Theobroma cacao fruit
S11|Cocoa beans drying
S12|Cacao nibs
S13|Hot chocolate churros
S14|Champurrado
S15|Modica chocolate
S16|Brigadeiro
S17|Chocolate chips
S18|Cocoa butter
S19|Chocolate couverture callets
S20|Bean-to-bar chocolate tempering
Q
echo STILLSDONE >> p06v29/cimg.log
