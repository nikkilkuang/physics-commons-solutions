#!/bin/bash
# scan of the window at d=3: is a slow term b k^q preferred by the powers? one line per variant (src/s1s2.py, brief=1), 4 processes; about 10 minutes on a busy machine. usage: slowscan.sh [processes]
cd .; export OMP_NUM_THREADS=1
echo '| L >= | k <= | q | amplitude of k^w | w = 2 - 2 alpha: alpha, no slow term | gain by b k^q | alpha, b | T | w free: alpha, no slow term | gain by b k^q | alpha, b | T |'; echo '|---|---|---|---|---|---|---|---|---|---|---|---|'
{ for iw in .1 free; do for L in 24 32 48; do for k in .5 .65 .8 1.0; do echo "$L $k 0.63 $iw"; done; done; done; for q in 0.5 0.8 1.0; do echo "24 .8 $q free"; done; } | xargs -P ${1:-4} -L 1 bash -c 'python3 src/s1s2.py 3 1,0 $0 $1 .3135 .0015 q=$2 iw=$3 brief=1 lo=.03 hi=.03 na=41' | sed 's/^| 3 | /| /; s/, w \([0-9.]*\) |/ (w = \1) |/g; s/ | \.1 | / | prior 0.1 | /' | sort -t'|' -k5,5r -k4,4n -k2,2n -k3,3n
