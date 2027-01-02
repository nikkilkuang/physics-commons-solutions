#!/bin/sh
set -eu
compiler=${CC:-cc}
n=19
precision=${1:-50}
case "$precision" in
    50) extra=-DPACKED_SPLIT_PRODUCT; name=factored50 ;;
    28) extra=; name=factored ;;
    *) echo 'choose 28 or 50 bits' >&2; exit 2 ;;
esac
"$compiler" -O3 -march=native -std=c11 -fPIC -Dchrom_batch=quartic_reference_batch -c solution/chromatic.c -o work/factored-fallback-19.o
"$compiler" -O3 -march=native -std=c11 -fPIC -DPACKED_QUARTIC_NINETEEN $extra -c solution/packed_disks.c -o "work/$name-disks-19.o"
"$compiler" -x c++ -O3 -march=native -std=c++17 -fno-exceptions -fno-rtti -fPIC -DQUARTIC_ORDER="$n" -DQUARTIC_BACKWARD -DQUARTIC_BACKWARD_MOD32 -DQUARTIC_BACKWARD_SIMD -DQUARTIC_FACTORED_MOVES -c solution/quartic_frontier.c -o work/factored-transfer-19.o
"$compiler" -shared work/factored-transfer-19.o work/factored-fallback-19.o "work/$name-disks-19.o" -o "work/quartic-$name-19.part"
mv "work/quartic-$name-19.part" "work/quartic-$name-19.so"
