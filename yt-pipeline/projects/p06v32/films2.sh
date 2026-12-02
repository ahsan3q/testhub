S=/tmp/claude-0/-home-user-testhub/bb4ef4fc-c670-5f4a-bf57-6ec4d730ed34/scratchpad; P=$S/p06v32; T=$S/tools/iaslice.sh
while pgrep -f "p06v32/films.sh" >/dev/null; do sleep 10; done
$T $P CB 1955ForChefBoyardeeSpaghettiSauceWithMeat ChefBoyardee1955.mp4 0 63 &
$T $P C3 chef1953 chef1953.mp4 0 66 &
$T $P JF japanese-family-life-1950s Japanese-FamilyLife1950s.mp4 0 900 &
$T $P AW Aroundth1940 Aroundth1940.mp4 0 781 &
wait; echo ALLDL2
