S=/tmp/claude-0/-home-user-testhub/bb4ef4fc-c670-5f4a-bf57-6ec4d730ed34/scratchpad; P=$S/p06v29; T=$S/tools/iaslice.sh
$T $P BB xd-43404-chocolate-from-the-bean-to-the-bar-vwr "XD43404 Chocolate From The Bean To The Bar_vwr.mp4" 0 1660 &
$T $P GA GreatAmericanChocolateFactory GreatAmericanChocolateFactory.mp4 0 1700 &
$T $P MF 200358_Making_Of_The_Finest_Chocolates_In_America 200358_Making_Of_The_Finest_Chocolates_In_America_master.intros.mp4 0 559 &
wait
for kv in "BK 1955CommercialForBakersChocolate" "NT nestles-chocolate-triple-bar-1960-tv-commercial" "NL nestles-chocolate-land-commercial-1960s" "CK 0764_Chunky_Television_Commercials_with_Arnold_Stang_01_37_16_00"; do set -- $kv; p=$(cd $P && python3 -I $S/tools/iadl.py $2 src 1 </dev/null | tail -1); [ -n "$p" ] && echo "$1|$p" >> $P/dl_log.txt && echo "$1 $2" >> $P/dl.txt; done
echo ALLDL
