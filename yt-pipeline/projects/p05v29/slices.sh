S=/tmp/claude-0/-home-user-testhub/bb4ef4fc-c670-5f4a-bf57-6ec4d730ed34/scratchpad; P=$S/p05v29; T=$S/tools/iaslice.sh
$T $P HM 6396_HM_Modesto_California_Family_and_Christmas_01_29_36_00 6396_HM_Modesto_California_Family_and_Christmas_01_29_36_00_3mb.mp4 0 1036 &
$T $P CH 67025-christmas-home-movie-1950s-vwr "67025+Christmas+Home+Movie+1950s_vwr.mp4" 0 864 &
$T $P SQ 2357_Santa_and_the_Fairy_Snow_Queen_07_25_41_00 2357_Santa_and_the_Fairy_Snow_Queen_07_25_41_00.mp4 0 1000 &
wait
$T $P GR 010068-001 010068_001.mp4 0 726 &
$T $P TG 010066-001 010066_001.mp4 0 964 &
$T $P RT caricmh_000746 caricmh_000746_access.mp4 0 627 &
wait
$T $P VP 60754VintageChristmasPartyMosVwr "60754 Vintage Christmas Party_mos_vwr.mp4" 0 687 &
$T $P LN videoplayback_20260112_1212 videoplayback.mp4 0 785 &
$T $P DL capsdf_000011 capsdf_000011_access.mp4 0 237 &
wait
for kv in "WH 1952-commercial-for-westinghouse-christmas-light-bulbs" "KD 1959CommercialForKodakchristmas" "GW vintage-tv-commercial-christmas-stencils-with-glass-wax-winter-wonderland" "TD tonidoll-tonette1954" "DP RjKLrPAJqRjPZeKeMWrdsf6U9k38M8"; do set -- $kv; p=$(cd $P && python3 -I $S/tools/iadl.py $2 src 1 </dev/null | tail -1); [ -n "$p" ] && echo "$1|$p" >> $P/dl_log.txt && echo "$1 $2" >> $P/dl.txt; done
echo ALLDL
