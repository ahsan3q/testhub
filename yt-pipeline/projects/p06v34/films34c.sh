S=/tmp/claude-0/-home-user-testhub/bb4ef4fc-c670-5f4a-bf57-6ec4d730ed34/scratchpad; P=$S/p06v34; T=$S/tools/iaslice.sh
$T $P SC Song_Of_Ceylon_1934 song-of-ceylon_512kb.mp4 0 900 &
$T $P S2C Song_Of_Ceylon_1934 song-of-ceylon_512kb.mp4 900 900 &
$T $P DJ upenn-f16-0416_1930_Darjeeling upenn-f16-0416_1930_Darjeeling.mpeg 0 630 &
wait
$T $P CE upenn-f16-0090_1955_10_Ceylon upenn-f16-0090_1955_10_Ceylon.mpeg 0 900 &
$T $P AT ArrangingThe ArrangingThe.mp4 0 463 &
$T $P LP 1964-commercial-for-lipton-instant-tea "1964 commercial for Lipton Instant Tea.mp4" 0 60 &
$T $P SL saladaicetea1960 "SALADA ICE TEA 1960.mp4" 0 63 &
wait; echo ALLDL
