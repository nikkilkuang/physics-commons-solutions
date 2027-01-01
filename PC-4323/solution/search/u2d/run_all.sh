#!/bin/bash
# Recomputes all branches, zero modes and turning points described in NOTES.md (numerical, not used in a proof).
# usage: run_all.sh   (4 jobs with NT threads each at a time, default NT=3; states in st/, output in log/; last line ALL DONE)
export NT=${NT:-3}; cd "$(dirname "$0")"; mkdir -p st log; rm -f log/FAILED
r(){ local n=$1; shift; "$@" > log/$n.log 2>&1 || { echo "FAILED: $n"; echo $n >> log/FAILED; }; }      # r name command
need(){ [ -f st/$1.npz ] || { echo "missing state $1"; echo $1 >> log/FAILED; exit 1; }; }
echo "== reduced equations (computer algebra), solver test, self-similar profile"; r sym python3 sym.py; r selfsim python3 selfsim.py; r test python3 u2d.py
echo "== branches from the constant solution"
# n = 1, 2: the first states come from random starts at a fixed exponent (one of the solutions found there lies on the branch)
( TLIM=600 r s1_5.45 python3 search.py 1 5.45 300 1 14 22; r pick1 python3 pick.py s1_5.45_1 1.3805 -1 start1; need start1; DSMAX=.03 r f1dn python3 br.py 1 22 34 1. .01 8 3.7,16 f1dn st/start1.npz,-1; DSMAX=.006 r f1up python3 br.py 1 22 34 1. .004 5 3.7,16 f1up st/start1.npz,1; KAP=.3 PK="0:.55:.8" DSMAX=.015 r g1 python3 br.py 1 34 44 1. .01 16 3.5,16 g1 st/f1dn_002.npz,-1 ) &
( TLIM=600 r s1_7 python3 search.py 1 7.0 150 21; r pick2 python3 pick.py s1_7_21 1.2580 1 start2; need start2; DSMAX=.03 r e1dn python3 br.py 1 22 36 1. .01 8 3.9,16 e1dn st/start2.npz,-1; DSMAX=.016 r e1up python3 br.py 1 22 36 1. .008 7 3.9,16 e1up st/start2.npz,1; KAP=.35 PK="128:.55:.75" DSMAX=.03 r e2 python3 br.py 1 32 48 1. .01 9 3.7,16 e2 st/e1dn_002.npz,-1; KAP=.2 PK="131:.6:.87" DSMAX=.01 r e3 python3 br.py 1 38 60 1. .008 12 3.7,16 e3 st/e2_004.npz,-1 ) &
( r d3a python3 br.py 3 28 28 .4 .02 20 3.9,16 d3a 3,.05,-1; DSMAX=.03 r d3b python3 br.py 3 48 44 .22 .01 16 3.9,16 d3b st/d3a_011.npz,-1 ) &
( r k4n4 python3 kern.py 4 4 .1 14; need k4n4m_000; r a44 python3 auto.py 4 a44 st/k4n4m_000.npz -1 3.8 20 ) &
wait
echo "== zero modes along the 2009 family"
( for n in 3 4; do r c$n python3 dcross.py $n 1 32 3 40; done; for n in 2 3 4; do KP=-.15 r cm$n python3 dcross.py $n -1 48 3 40; done ) &
( for n in 5 6; do r c$n python3 dcross.py $n 1 32 3 40; done ) &
( r c7 python3 dcross.py 7 1 32 3 12; r c8 python3 dcross.py 8 1 36 3 12; r c12 python3 dcross.py 12 1 40 3 12 ) &
( for n in 16 24; do KP=.3 r c$n python3 dcross.py $n 1 44 3 24; done ) &
wait
echo "== leading coefficients of the branches from there"; r smallamp python3 smallamp.py
echo "== branches from there"
( r z3 python3 dbr.py 3 c3_p_0.npz z3 .06 20; r z8 python3 dbr.py 8 c8_p_0.npz z8 .06 12 ) &
( r z4 python3 dbr.py 4 c4_p_0.npz z4 .06 16; r z12 python3 dbr.py 12 c12_p_0.npz z12 .06 12 ) &
( r z5 python3 dbr.py 5 c5_p_0.npz z5 .06 16; KB=.3 r z16 python3 dbr.py 16 c16_p_0.npz z16 .06 16 ) &
( r z6 python3 dbr.py 6 c6_p_0.npz z6 .06 18; KB=.3 r z24 python3 dbr.py 24 c24_p_0.npz z24 .06 18 ) &
wait
echo "== turning points on two grids"; ./run_turns.sh 2>&1 | tee log/turn.log
echo "== independent check of the states at the turning points"; OMP_NUM_THREADS=8 python3 check_u2d.py 2>&1 | tee log/check_u2d.log; [ "${PIPESTATUS[0]}" = 0 ] || echo check_u2d >> log/FAILED
[ "$(grep -c 'turning point beta' log/turn.log)" = 24 ] || echo turn >> log/FAILED
[ ! -f log/FAILED ] && echo "ALL DONE" || { echo "FAILED:" $(cat log/FAILED); exit 1; }
