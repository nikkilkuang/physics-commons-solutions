../bin2/bash
# build all simulators with the clang shipped in the ziglang wheel; logs go to ./data/build.log
export ZIG_GLOBAL_CACHE_DIR=./.zigcache
cd ./src || exit 1
CC="python3 -m ziglang cc -O3 -march=cascadelake"
for d in 4 5 6; do
  $CC -DD=$d dp.c -o ../bin2/dp_d$d -lm -lpthread &
  for m in 0 1 2 3; do
    $CC -DD=$d -DMM=$m rsos.c -o ../bin2/rsos_d${d}m$m -lm -lpthread &
  done
done
wait
echo built
