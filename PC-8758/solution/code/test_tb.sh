#!/bin/bash
# bit-identity test of temporal blocking: every line of a model must show the same two checksums
export ZIG_GLOBAL_CACHE_DIR=./.zigcache
cd ./src
for x in "4 1" "5 1" "5 0" "6 1" "5 2"; do set -- $x
  python3 -m ziglang cc -O3 -march=cascadelake -DHASHRNG -DD=$1 -DMM=$2 rsos.c -o ../bin2/hash_d$1m$2 -lm -lpthread 2>&1 | grep error | head -3 &
done; wait
cd .
t() { c=$(timeout 20 bin2/hash_$1 -L $2 -s $3 -M $4 -K 2 -n2 4 -burn 12 -n 2 -every 7 -check ${@:5} 2>&1 | grep checksum); echo "$1 L=$2 $c  [${@:5}]"; }
for o in "-T 1" "-T 1 -tb 4" "-T 3 -tb 4" "-T 4 -tb 8" "-T 2 -tb 2"; do t d4m1 16 2,4,4,1 16 $o; done
for m in d5m1 d5m0 d5m2; do for o in "-T 1" "-T 2 -tb 6" "-T 4 -tb 4"; do t $m 16 2,4,4,2,1 16 $o; done; done
for o in "-T 1" "-T 2 -tb 6" "-T 4 -tb 4"; do t d6m1 16 2,4,4,2,2,1 8 $o; done
