#!/bin/bash
cd /tmp/claude-0/-home-user-testhub/bb4ef4fc-c670-5f4a-bf57-6ec4d730ed34/scratchpad
while IFS='|' read K Q; do
  for t in 1 2; do
    timeout 200 python3 -I tools/cimg.py p06v31/src $K "$Q" < /dev/null >> p06v31/cimg.log 2>&1
    [ -f p06v31/src/${K}_still.mp4 ] && break; sleep 60
  done; sleep 15
done <<'Q'
S1|Shortbread biscuits
S2|Gingerbread men cookies
S3|Lebkuchen Nürnberg
S4|Speculaas biscuits
S5|Macarons Ladurée
S6|Biscotti cantucci
S7|Alfajores de maicena
S8|Polvorones
S9|Galletas María
S10|Oreo cookies
S11|Fortune cookie
S12|Snickerdoodle cookies
S13|Graham crackers
S14|Digestive biscuits
S15|Pizzelle
S16|Madeleines
S17|Christmas cookies plate
S18|Amaretti cookies
S19|Decorated sugar cookies
S20|Chocolate chip cookies
Q
echo STILLSDONE >> p06v31/cimg.log
