#!/bin/bash
cd /tmp/claude-0/-home-user-testhub/bb4ef4fc-c670-5f4a-bf57-6ec4d730ed34/scratchpad
while IFS='|' read K Q; do
  for t in 1 2; do
    timeout 150 python3 -I tools/cimg.py p06v28/src $K "$Q" < /dev/null >> p06v28/cimg.log 2>&1
    [ -f p06v28/src/${K}_still.mp4 ] && break; sleep 45
  done; sleep 12
done <<'Q'
S1|Spaghetti pomodoro
S2|Penne all'arrabbiata
S3|Fusilli pasta
S4|Farfalle pasta
S5|Orecchiette cime di rapa
S6|Tortellini in brodo
S7|Ravioli pasta
S8|Lasagne alla bolognese
S9|Gnocchi di patate
S10|Bucatini all'amatriciana
S11|Rigatoni pasta
S12|Pappardelle
S13|Linguine
S14|Conchiglie pasta
S15|Orzo pasta
S16|Fettuccine Alfredo
S17|Tagliatelle al ragù
S18|Macaroni and cheese
S19|Cannelloni
S20|Paccheri
S21|Trofie al pesto
S22|Pici cacio e pepe
S23|Spaghetti alla carbonara
S24|Pasta drying Gragnano
S25|Fideuà
S26|Capellini
S27|Dried pasta varieties
S28|Fresh pasta making
Q
echo STILLSDONE
