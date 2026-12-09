#!/bin/bash
# usage: redl.sh <project_dir>  -- (re)download sources listed in dl.txt; retries missing ones
S=$(cd "$(dirname "$0")/.." && pwd)
cd "$1" || exit 1
touch dl_log.txt
for pass in 1 2 3; do
  while read k id; do
    grep -q "^$k|" dl_log.txt && continue
    if [[ "$id" == File:* ]]; then p=$(python3 -I $S/tools/cdl.py "${id//_/ }" src </dev/null 2>/dev/null | tail -1); else p=$(python3 -I $S/tools/iadl.py "$id" src 1 </dev/null 2>/dev/null | tail -1); fi; [ -n "$p" ] && echo "$k|$p" >> dl_log.txt
  done < dl.txt
  [ "$(wc -l < dl_log.txt)" -ge "$(wc -l < dl.txt)" ] && break
done
python3 -I $S/tools/sheet.py . 2 > sheet.log 2>&1
echo DONE
