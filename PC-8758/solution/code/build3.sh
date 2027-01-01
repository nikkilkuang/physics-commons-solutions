#!/bin/bash
# production builds of rsos.c (with tile pass) into bin3
export ZIG_GLOBAL_CACHE_DIR=./.zigcache
cd ./src || exit 1
CC="python3 -m ziglang cc -O3 -march=cascadelake"
for d in 4 5 6; do for m in 0 1 2; do $CC -DD=$d -DMM=$m rsos.c -o ../bin3/rsos_d${d}m$m -lm -lpthread & done; done; wait
for x in "5 1 3" "5 1 7" "5 1 1" "5 2 3" "5 2 7" "5 0 3" "6 1 3" "4 1 3" "4 2 7"; do set -- $x; $CC -DD=$1 -DMM=$2 -DPM=$3 rsos.c -o ../bin3/rsos_d$1m$2p$3 -lm -lpthread & done; wait
echo built
