#!/bin/bash
# Compile the C libraries (needs: pip install --user ziglang).  usage: bash build.sh [epm tens loc mf loct mfloc guide2 tens2 tens3]
# With AVX-512 the programs use its intrinsics; without it avx512_fallback.h replaces them by plain C (same algorithms, about 1.5 times slower).
# The event-chain and population programs are single-threaded; the Python drivers start several processes.
cd "$(dirname "$0")"
F="-O3 -march=native -ffast-math -fno-finite-math-only -shared -fPIC"; [ "$(uname -m)" = x86_64 ] && F="$F -mprefer-vector-width=512"
lib(){ python3 -m ziglang cc $F $3 -o "lib$1.so" "$2.c" -lm && echo "lib$1.so"; }
for f in ${@:-epm tens loc mf loct mfloc guide2 tens2 tens3}; do lib $f $f; done
# the same guide program with other rate laws (controls of solution.md 5.10; used by control_lattice.py): cusp rounded, barrier exponent 1/4, both yield directions
if [ $# -eq 0 ]; then lib guide2_rw guide2 -DRW=0.1f; lib guide2_p14 guide2 -DP14; lib guide2_two guide2 -DTWOSIDE; fi
# separately written program of the internal AI reviewer 15b for the tensorial model (solution.md 6.3; AVX-512 only)
if [ $# -eq 0 ] && grep -q avx512f /proc/cpuinfo; then (cd independent && python3 -m ziglang cc $F -o libpopf.so popf.c -lm && echo "independent/libpopf.so"); fi
