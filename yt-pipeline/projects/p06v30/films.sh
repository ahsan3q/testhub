S=/tmp/claude-0/-home-user-testhub/bb4ef4fc-c670-5f4a-bf57-6ec4d730ed34/scratchpad; P=$S/p06v30; T=$S/tools/iaslice.sh
$T $P RJ xd-12624-reisbau-am-fujijama-mos-vwr "XD12624+Reisbau+AM+Fujijama_mos_vwr.mp4" 0 288 &
$T $P RP HMGvsUXkps2aPdRzgjutpSHNWLJyOY tmp6q9g7skr.mp4 0 839 &
$T $P HK xd-30562-discovery-1967-hong-kong-new-territories-vwr "XD30562+Discovery+1967+Hong+Kong+New+Territories_vwr.mp4" 0 900 &
wait
$T $P TH ricefarmersinthailand ricefarmersinthailand.mp4 0 900 &
$T $P UB xd-14554-uncle-bens-commercialsandothers-vwr "XD14554+Uncle+Bens+Commercials+and+others_vwr.mp4" 0 600 &
wait
for kv in "RK 1952-commercial-for-kelloggs-rice-krispies" "MR minute-rice-astronauts" "MS SOSMinuteRice1968"; do set -- $kv; p=$(cd $P && python3 -I $S/tools/iadl.py $2 src 1 </dev/null | tail -1); [ -n "$p" ] && echo "$1|$p" >> $P/dl_log.txt && echo "$1 $2" >> $P/dl.txt; done
echo ALLDL
