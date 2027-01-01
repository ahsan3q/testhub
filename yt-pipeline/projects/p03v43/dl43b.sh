#!/bin/bash
cd /tmp/claude-0/s/699308201956/scratchpad/w
ID=meteoro-03-ladyarmaroid.org
tools/iaslice.sh p03v43 OP $ID "55 Mach GoGoGo opening original 1080p.mp4" 0 123
for kv in MA:01 MB:03 MC:05 MD:07 ME:09 MF:14 MG:20 MH:26 MI:34 MJ:45 MK:51; do
  k=${kv%%:*}; e=${kv#*:}
  tools/iaslice.sh p03v43 $k $ID "Meteoro ${e}_[Ladyarmaroid.org].mp4" 150 600 || echo "$k FAIL"
done
echo DLDONE
