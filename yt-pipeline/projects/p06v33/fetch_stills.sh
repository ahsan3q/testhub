#!/bin/bash
cd /tmp/claude-0/-home-user-testhub/bb4ef4fc-c670-5f4a-bf57-6ec4d730ed34/scratchpad
while IFS='|' read K Q; do
  for t in 1 2; do
    timeout 200 python3 -I tools/cimg.py p06v33/src $K "$Q" < /dev/null >> p06v33/cimg.log 2>&1
    [ -f p06v33/src/${K}_still.mp4 ] && break; sleep 60
  done; sleep 15
done <<'Q'
S1|Gazpacho andaluz
S2|Minestrone soup
S3|French onion soup
S4|Pho bo Vietnamese
S5|Ramen tonkotsu bowl
S6|Miso soup
S7|Borscht beet soup
S8|Gumbo New Orleans
S9|New England clam chowder
S10|Pozole rojo
S11|Sopa de tortilla
S12|Ajiaco colombiano
S13|Sancocho
S14|Goulash soup
S15|Tom yum goong
S16|Bouillabaisse
S17|Lentil soup
S18|Chicken noodle soup
S19|Caldo de res
S20|Mulligatawny
Q
echo STILLSDONE >> p06v33/cimg.log
