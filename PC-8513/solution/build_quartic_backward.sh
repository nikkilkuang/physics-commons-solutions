#!/bin/sh
set -eu
compiler=${CC:-cc}
n=${1:-19}
mode=${2:-backward}
case "$mode" in
    backward) set -- -DQUARTIC_BACKWARD ;;
    modular) set -- -DQUARTIC_BACKWARD -DQUARTIC_BACKWARD_MOD32 ;;
    vector) set -- -DQUARTIC_BACKWARD -DQUARTIC_BACKWARD_MOD32 -DQUARTIC_BACKWARD_SIMD ;;
    ordered) set -- -DQUARTIC_BACKWARD -DQUARTIC_BACKWARD_MOD32 -DQUARTIC_BACKWARD_OPT ;;
    bags) set -- -DQUARTIC_BAGS ;;
    *) exit 2 ;;
esac
"$compiler" -O3 -march=native -std=c11 -fPIC -Dchrom_batch=quartic_reference_batch -c solution/chromatic.c -o "work/backward-fallback-$n.o"
"$compiler" -O3 -march=native -std=c11 -fPIC -c solution/disks.c -o "work/backward-disks-$n.o"
"$compiler" -x c++ -O3 -march=native -std=c++17 -fno-exceptions -fno-rtti -fPIC -DQUARTIC_ORDER="$n" "$@" -c solution/quartic_frontier.c -o "work/$mode-transfer-$n.o"
"$compiler" -shared "work/$mode-transfer-$n.o" "work/backward-fallback-$n.o" "work/backward-disks-$n.o" -o "work/quartic-$mode-$n.so"
