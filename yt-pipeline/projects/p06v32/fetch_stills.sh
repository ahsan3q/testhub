#!/bin/bash
cd /tmp/claude-0/-home-user-testhub/bb4ef4fc-c670-5f4a-bf57-6ec4d730ed34/scratchpad
while IFS='|' read K Q; do
  for t in 1 2; do
    timeout 200 python3 -I tools/cimg.py p06v32/src $K "$Q" < /dev/null >> p06v32/cimg.log 2>&1
    [ -f p06v32/src/${K}_still.mp4 ] && break; sleep 60
  done; sleep 15
done <<'Q'
S1|Béchamel sauce
S2|Hollandaise sauce eggs benedict
S3|Mayonnaise bowl
S4|Pesto alla genovese
S5|Chimichurri
S6|Mole poblano
S7|Salsa verde mexicana
S8|Pico de gallo
S9|Guacamole
S10|Soy sauce dish
S11|Worcestershire sauce bottle
S12|Tabasco sauce bottles
S13|Sriracha sauce bottle
S14|Barbecue sauce ribs
S15|Aioli
S16|Tzatziki
S17|Salsa brava patatas
S18|Ketchup bottle
S19|Espagnole sauce
S20|Sauce béarnaise
Q
echo STILLSDONE >> p06v32/cimg.log
