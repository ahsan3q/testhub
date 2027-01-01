#!/bin/bash
cd /tmp/claude-0/s/699308201956/scratchpad/w/p04v43; T=../tools
while read K ID PAT; do
  F=$(python3 $T/pick43a.py "$ID" "$PAT"); [ -z "$F" ] && { echo "$K NOFILE $ID"; continue; }
  bash $T/iaslice.sh . $K "$ID" "$F" 0 600 || echo "$K FAIL"
done <<'L'
BI BimbosInitiation_201802 .
MR BettyBoopMask-a-raid1931 .
DR BettyBoopDizzyRedRidingHood1931 .
MB BettyBoopMindingTheBaby1931 .
LP LadyPlayYourMandolin1931HughHarman-RudolfIsingSoundCartoon .
CA the-castaway .
BF walt-disneys-silly-symphonies-the-complete-collection-1929-1939 17 - birds
CS walt-disneys-silly-symphonies-the-complete-collection-1929-1939 22 - the clock
SF walt-disneys-silly-symphonies-the-complete-collection-1929-1939 23 - the spider
UD walt-disneys-silly-symphonies-the-complete-collection-1929-1939 25 - the ugly
MG walt-disneys-silly-symphonies-the-complete-collection-1929-1939 16 - mother
BB walt-disneys-silly-symphonies-the-complete-collection-1929-1939 19 - the busy
SP flip-the-frog-ub-iwerks-1930-33 spooks
LG flip-the-frog-ub-iwerks-1930-33 laughing gas
SC yelp-wanted-1931 .
KK weenie-roast-1931 .
OS 0801_20260801 .
L
echo DONE43a
