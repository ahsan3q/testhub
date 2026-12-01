S=/tmp/claude-0/-home-user-testhub/bb4ef4fc-c670-5f4a-bf57-6ec4d730ed34/scratchpad; P=$S/p06v31; T=$S/tools/iaslice.sh
$T $P FB FreanAndCo.sBiscuitWorks1906 "Frean and Co.'s Biscuit Works (1906).mp4" 0 491 &
$T $P BR 95424-eb-films-bread-vwr "95424+EB+Films+Bread_vwr.mp4" 0 671 &
wait
for kv in "SK nabiscoskykingcookiecollection" "NG 1960CommercialForNabiscoSugarHoneyGrahams" "BC bettycrockergingerbreadmix1956" "HY hydrox-cookies-commercial-1966"; do set -- $kv; p=$(cd $P && python3 -I $S/tools/iadl.py $2 src 1 </dev/null | tail -1); [ -n "$p" ] && echo "$1|$p" >> $P/dl_log.txt && echo "$1 $2" >> $P/dl.txt; done
echo ALLDL
