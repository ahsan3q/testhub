#!/bin/bash
cd /tmp/claude-0/s/699308201956/scratchpad/w
ID=jonny-quest-e-07-calcutta-adventure
tools/iaslice.sh p03v44 OP $ID "Jonny Quest E01 - The Mystery of the Lizard Men.mp4" 0 75
for kv in "LA:01 - The Mystery of the Lizard Men" "AS:02 - Arctic Splashdown" "RS:08 - The Robot Spy" "SC:10 - Shadow of the Condor" "SK:11 - Skull and Double Crossbones" "FV:16 - The Fraudulent Volcano" "WT:17 - Werewolf of the Timberland" "PB:18 - Pirates from Below" "IM:20 - The Invisible Monster"; do
  k=${kv%%:*}; e=${kv#*:}
  tools/iaslice.sh p03v44 $k $ID "Jonny Quest E$e.mp4" 90 600 || echo "$k FAIL"
done
echo DLDONE
