#!/bin/bash
cd /tmp/claude-0/s/699308201956/scratchpad/w
ID=jonny-quest-e-07-calcutta-adventure
one(){ tools/iaslice.sh p03v44 $1 $ID "Jonny Quest E$2.mp4" 90 600 || echo "$1 FAIL"; }
one AS "02 - Arctic Splashdown" & one RS "08 - The Robot Spy" & one SC "10 - Shadow of the Condor" & wait
one SK "11 - Skull and Double Crossbones" & one FV "16 - The Fraudulent Volcano" & one WT "17 - Werewolf of the Timberland" & wait
one PB "18 - Pirates from Below" & one IM "20 - The Invisible Monster" & wait
echo DLDONE
