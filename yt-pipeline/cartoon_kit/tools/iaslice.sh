#!/bin/bash
# usage: iaslice.sh <proj> <KEY> <identifier> <file-in-item> <start_s> <dur_s>  -> src/KEY_slice.mp4, appends dl_log + dl_extra
P=$1; K=$2; ID=$3; F=$4; SS=$5; D=$6
U="https://archive.org/download/$ID/$(python3 -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "$F")"
O=$P/src/${K}_slice.mp4
ffmpeg -nostdin -y -loglevel error ${HTTPS_PROXY:+-http_proxy "$HTTPS_PROXY"} -ss $SS -i "$U" -t $D -vf "scale=-2:'min(480,ih)'" -c:v libx264 -preset veryfast -crf 26 -an "$O" || exit 1
mb=$(( $(stat -c %s "$O") / 1048576 ))
grep -v "^$K|" $P/dl_log.txt > $P/dl_log.tmp 2>/dev/null; mv $P/dl_log.tmp $P/dl_log.txt
echo "$K|src/${K}_slice.mp4 $mb MB" >> $P/dl_log.txt
grep -q "^$K " $P/dl_extra.txt 2>/dev/null || echo "$K $ID/$F @$SS+$D" >> $P/dl_extra.txt
echo "$K ok $mb MB"
