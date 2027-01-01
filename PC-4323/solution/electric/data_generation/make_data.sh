#!/bin/bash
# How the approximate solution electric/data.npz (numerical evidence [N], Section 14 of solution.md) was computed.
# usage: NT=8 ./make_data.sh NEW_DIR                (new or empty directory)
#        NT=8 ./make_data.sh NEW_DIR gc_b_N56.npz   starts at step 4 from the intermediate file delivered in this directory (output of a complete run: log/)
# At the end compare.py prints the difference between the new data and the delivered file.  All programs work in double precision without error bounds.
set -e; H=$(cd "$(dirname "$0")" && pwd); [ -n "$1" ] || { echo "usage: make_data.sh NEW_DIR [gc_b_N56.npz]"; exit 2; }
S=""; [ -n "$2" ] && S=$(realpath "$2"); mkdir -p "$1"; [ -z "$(ls -A "$1")" ] || { echo "directory not empty"; exit 2; }
cd "$1"; cp "$H/simplex_m.npy" .; export NT=${NT:-8} OPENBLAS_NUM_THREADS=${NT:-8} PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1; p(){ echo "$(date -u +%H:%M:%S) $*"; python3 "$H/$1" "${@:2}"; }
if [ -z "$S" ]; then
# 1. solutions invariant under the rotation group of the 4-simplex (order 60): branch of the equations with exponent beta (4 in the theory) that leaves the constant solution at beta = 7.5 (invariant harmonic of degree 3), arclength continuation to beta = 4, degree 16
p branch.py simplex 3 -1 16 900 0.1 60 4.0 sx16 > branch.log
# 2. beta = 4, reference metric of the DeTurck gauge 4 exp(2w) round, w = 0.7 sum_i exp(-4(1-x.v_i)), v_i the five minima of Gamma; degrees 20, 26, 32
p gc_conv.py br_sx16.npz m 4.0 4,-0.35/-0.7 20:1100,26:2000,32:3200 a > gc.log
# 3. degrees 40, 48, 56 (least squares with up to 7427 unknowns)
p gc_conv.py gc_a_N32.npz m 4.0 4,-0.7 40:1900,48:3000,56:4600 b >> gc.log; S=gc_b_N56.npz
fi
# 4. change of variables: Y = g^(-1/2), z = 1/Gamma as polynomials of degree 60 that are invariant under the group D of order 10, coordinates (z1,z2) with the minima at (w^-j,w^-2j)/sqrt2
p conv_e.py "$S" 60 E56.npz > newton.log
# 5. Newton-Krylov method (preconditioner: dense LU of degree 24), degree 60; reference metric = the metric itself
p newton3.py E56.npz 60 24 N60.npz 2 >> newton.log
# 6. pull-back by a diffeomorphism that widens the neighbourhoods of the five minima
p remap_e.py N60.npz 0.4,8 56 R56.npz >> newton.log
# 7. Newton-Krylov method, degrees 56 and 72
p newton3.py R56.npz 56 24 M56.npz 2 >> newton.log
p newton3.py M56.npz 72 24 M72.npz 2 >> newton.log
# 8. the data file: Y, z and the weight s (degree 16)
p mkdata.py M72.npz 16 data.npz >> newton.log; echo "$(date -u +%H:%M:%S) end"
grep -h "rms\|residual |F|\|  res" gc.log newton.log 2>/dev/null | cut -c1-220 || true
python3 "$H/compare.py" data.npz "$H/../data.npz"
