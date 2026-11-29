#!/bin/bash
cd /tmp/claude-0/-home-user-testhub/bb4ef4fc-c670-5f4a-bf57-6ec4d730ed34/scratchpad
until grep -q STILLSDONE p06v27/cimg.log; do sleep 20; done
while IFS='|' read K Q; do
  [ -f p06v27/src/${K}_still.mp4 ] && continue
  timeout 150 python3 -I tools/cimg.py p06v27/src $K "$Q" < /dev/null >> p06v27/cimg.log 2>&1; sleep 12
done <<'Q'
S1|Tamales
S4|Tamales oaxaqueños
S9|Pibipollo
S13|Humita
S14|Tamal tolimense
S15|Guanime Puerto Rico
S16|Delta hot tamales
S17|Tamal de dulce
S18|Tamalera
S19|Corn husks
S20|Champurrado atole
S22|Chuchito
S23|Tamales yucatecos
S24|Codex Florentine maize
Q
echo STILLS2DONE >> p06v27/cimg.log
