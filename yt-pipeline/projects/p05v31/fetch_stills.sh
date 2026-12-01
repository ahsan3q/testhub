#!/bin/bash
cd /tmp/claude-0/-home-user-testhub/bb4ef4fc-c670-5f4a-bf57-6ec4d730ed34/scratchpad
while IFS='|' read K Q; do
  for t in 1 2; do
    timeout 200 python3 -I tools/cimg.py p05v31/src $K "$Q" < /dev/null >> p05v31/cimg.log 2>&1
    [ -f p05v31/src/${K}_still.mp4 ] && break; sleep 60
  done; sleep 15
done <<'Q'
B1|Burma-Shave signs
H1|Holiday Inn Great Sign
M1|vintage road map gas station
O1|motel neon sign 1950s
T1|1959 Cadillac tail fin
P1|drive-in theater screen
U1|Route 66 sign
Q
echo STILLSDONE >> p05v31/cimg.log
