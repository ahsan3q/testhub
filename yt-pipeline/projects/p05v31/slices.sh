S=/tmp/claude-0/-home-user-testhub/bb4ef4fc-c670-5f4a-bf57-6ec4d730ed34/scratchpad; P=$S/p05v31; T=$S/tools/iaslice.sh
$T $P GL GiveYour1954 GiveYour1954_edit.mp4 0 1330 &
$T $P HG HowtoGoP1954 HowtoGoP1954_edit.mp4 0 640 &
$T $P R6 43264Route66HomeMoviesMos "43264 Route 66 Home Movies_mos.mp4" 0 884 &
wait
$T $P RV route-66-vacation-film "Route 66 Vacation Film.mp4" 0 609 &
$T $P TD Tomorrow1954 Tomorrow1954_edit.mp4 0 658 &
$T $P AS Automoti1940 Automoti1940_edit.mp4 0 600 &
wait
$T $P MH MidwestH1952 MidwestH1952_edit.mp4 0 823 &
$T $P TC Televisi1960 Televisi1960_edit.mp4 0 1515 &
wait
for kv in "DD Designfo1956" "DI DriveInIntermission7" "DJ Drive-inIntermission23" "SW 1959ChevroletStationWagon" "SX 1958chevroletWagon" "TX dmbb10108" "TY dmbb40002" "GS SHGreenStamps1962" "G3 1963SHGreenStampsAd7"; do set -- $kv; p=$(cd $P && python3 -I $S/tools/iadl.py $2 src 1 </dev/null | tail -1); [ -n "$p" ] && echo "$1|$p" >> $P/dl_log.txt && echo "$1 $2" >> $P/dl.txt; done
echo ALLDL
