#!/bin/bash
# debug builds with the hashed random stream (bit-identity tests of update orders)
export ZIG_GLOBAL_CACHE_DIR=./.zigcache
cd ./src || exit 1
CC="python3 -m ziglang cc -O3 -march=cascadelake -DHASHRNG"
$CC -DD=4 -DMM=1 rsos.c -o ../bin3/hash_d4m1 -lm -lpthread &
$CC -DD=4 -DMM=0 rsos.c -o ../bin3/hash_d4m0 -lm -lpthread &
$CC -DD=5 -DMM=0 rsos.c -o ../bin3/hash_d5m0 -lm -lpthread &
$CC -DD=5 -DMM=2 rsos.c -o ../bin3/hash_d5m2 -lm -lpthread &
$CC -DD=6 -DMM=1 rsos.c -o ../bin3/hash_d6m1 -lm -lpthread &
$CC -DD=6 -DMM=0 rsos.c -o ../bin3/hash_d6m0 -lm -lpthread &
wait; echo built
