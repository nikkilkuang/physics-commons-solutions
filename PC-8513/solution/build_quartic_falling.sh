#!/bin/sh
# Run from the workspace root. CC may be a GCC- or Clang-compatible driver.
set -eu
compiler=${CC:-cc}
"$compiler" -O3 -march=native -std=c11 -fPIC -Dchrom_batch=quartic_reference_batch \
    -c solution/chromatic.c -o work/quartic-fallback-signed-19.o
"$compiler" -O3 -march=native -std=c11 -fPIC \
    -c solution/disks.c -o work/quartic-disk-signed-19.o
"$compiler" -x c++ -O3 -march=native -std=c++17 -fno-exceptions -fno-rtti -fPIC \
    -DQUARTIC_ORDER=19 -DQUARTIC_FALLING \
    -c solution/quartic_frontier.c -o work/quartic-counts-signed-19.o
"$compiler" -shared work/quartic-counts-signed-19.o work/quartic-fallback-signed-19.o \
    work/quartic-disk-signed-19.o -o work/quartic-counts-signed-19.so
