#!/bin/bash
cd /tmp/claude-0/s/699308201956/scratchpad/w/p04v44; T=../tools
bash $T/iaslice.sh . SA popeye-the-sailor-meets-sindbad-the-sailor-1936-1080p "Popeye The Sailor Meets Sindbad The Sailor (1936) [1080p].mp4" 0 943 || echo "SA FAIL"
bash $T/iaslice.sh . SB popeye-meets-sinbad-16mmscan "Popeye Meets Sinbad_MP4 (1440x1080).ia.mp4" 0 978 || echo "SB FAIL"
bash $T/iaslice.sh . SD FleischersColorClassics "9 - Somewhere in Dreamland (January 17, 1936).mp4" 0 700 || echo "SD FAIL"
bash $T/iaslice.sh . CC FleischersColorClassics "15 - Christmas Comes But Once a Year (December 4, 1936).mp4" 0 700 || echo "CC FAIL"
echo DONE44a
