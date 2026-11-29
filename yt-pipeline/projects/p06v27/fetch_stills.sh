#!/bin/bash
cd /tmp/claude-0/-home-user-testhub/bb4ef4fc-c670-5f4a-bf57-6ec4d730ed34/scratchpad
while IFS='|' read K Q; do
  for t in 1 2; do
    timeout 150 python3 -I tools/cimg.py p06v27/src $K "$Q" < /dev/null >> p06v27/cimg.log 2>&1
    [ -f p06v27/src/${K}_still.mp4 ] && break; sleep 45
  done; sleep 12
done <<'Q'
S1|Tamales mexicanos
S2|Tamales de rajas
S3|Tamales verdes
S4|Tamal oaxaqueño hoja de plátano
S5|Zacahuil
S6|Uchepos
S7|Corundas Michoacán
S8|Tamal de chipilín
S9|Muc bil pollo
S10|Guajolota torta de tamal
S11|Nacatamal
S12|Hallaca venezolana
S13|Humitas
S14|Tamal tolimense
S15|Pasteles Puerto Rico
S16|Hot tamales Mississippi
S17|Tamales dulces
S18|Tamalera vapor
S19|Hojas de maíz tamales
S20|Champurrado
S21|Nixtamal maíz
S22|Chuchitos Guatemala
S23|Tamal colado Yucatán
S24|Florentine Codex tamales
Q
echo STILLSDONE >> p06v27/cimg.log
