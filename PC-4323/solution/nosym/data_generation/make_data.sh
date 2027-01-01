#!/bin/bash
# How the approximate solution nosym/proof/data.npz of Theorem 8 was computed.  Not part of the proof: the proof uses only the numbers in data.npz.
# usage: NT=8 ./make_data.sh NEW_DIR          (new or empty directory; 38 minutes with 8 threads in the test of 2026-12-31, 20 GB of memory)
#        NT=8 ./make_data.sh NEW_DIR r_L52.npz   starts at step 6 from the delivered intermediate file (12 minutes in the same test)
# At the end compare.py prints the difference between the new data and the delivered file.  All programs work in double precision without error bounds.
set -e; H=$(cd "$(dirname "$0")" && pwd); [ -n "$1" ] || { echo "usage: make_data.sh NEW_DIR [r_L52.npz]"; exit 2; }
S=""; [ -n "$2" ] && S=$(realpath "$2"); mkdir -p "$1"; [ -z "$(ls -A "$1")" ] || { echo "directory not empty"; exit 2; }
cd "$1"; export NT=${NT:-8} OPENBLAS_NUM_THREADS=${NT:-8} PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1; p(){ echo "$(date -u +%H:%M:%S) $*"; python3 "$H/$1" "${@:2}"; }
if [ -z "$S" ]; then
# 1. branch from AdS2 x S^3 at coupling xi = 3/4 (kernel vector: charge (2,-1), with symmetry group of order 16), pseudo-arclength continuation in xi, degree 20, reference metric: the round one; 11 steps, up to xi = 0.9075 (with this metric the degree 20 does not resolve the solutions for larger xi)
p cont16.py 20 0.5 11 1.0 a20 > a20.log
# 2. continued with the reference metric stretched by diag(0.55,0.55,1,0.42), 3 steps, up to xi = 0.9855
p cont_s.py 20 0.55,1,0.42 0.3 3 1.02 c20 b16_a20.npz > c20.log
# 3., 4. Newton's method at xi = 1, other stretching, degrees 20 and 28
p at1.py s_c20_2.npz 20 .48,1,.27 x1_L20.npz > x1_L20.log
p at1.py x1_L20.npz 28 .42,1,.22 x1_L28.npz > x1_L28.log
# 5. degrees 36, 44, 52 (dense linear algebra, up to 32308 unknowns)
p refine16.py x1_L28.npz 36,44,52 r > r.log; S=r_L52.npz
fi
# 6. change of variables: Y = g^(-1/2) with g = Gamma^2 gamma, z = 1/Gamma, A, as polynomials of degree 52
p conv.py "$S" 52 D52.npz > newton.log
# 7. Newton-Krylov method (preconditioner: dense LU of degree 24), degrees 60, 72, 88
p newton3.py D52.npz 60 24 N60.npz 1 >> newton.log
p newton3.py N60.npz 72 24 N72.npz 1 >> newton.log
p newton3.py N72.npz 88 24 N88.npz 1 >> newton.log
# 8. the file of the proof: Y, z, A and the weight s (degree 16)
p mkdata.py N88.npz data.npz >> newton.log; echo "$(date -u +%H:%M:%S) end"
grep -h "xi=1 res\|  res\|residual |F|" x1_L28.log r.log newton.log 2>/dev/null || true
python3 "$H/compare.py" data.npz "$H/../proof/data.npz"
