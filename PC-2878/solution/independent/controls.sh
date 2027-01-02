#!/bin/bash
# negative and robustness controls; output results/controls.txt.   usage: controls.sh [threads]
# exit status 1 if a comparison in part B fails; the results of the other parts are printed next to what is expected
T=${1:-4}; cd "$(dirname "$(readlink -f "$0")")"; exec > >(tee results/controls.txt) 2>&1; mkdir -p controls; C=controls; bad=0; date
echo "=== A. arithmetic test (400 instead of 3000 samples per operation) must fail if directed rounding is replaced by round-to-nearest"
sed 's/#define R_UP (_MM_FROUND_TO_POS_INF|_MM_FROUND_NO_EXC)/#define R_UP (_MM_FROUND_TO_NEAREST_INT|_MM_FROUND_NO_EXC)/; s/#define R_DN (_MM_FROUND_TO_NEG_INF|_MM_FROUND_NO_EXC)/#define R_DN (_MM_FROUND_TO_NEAREST_INT|_MM_FROUND_NO_EXC)/' rnd.hpp > $C/rnd.hpp; cp test_arith.cpp $C/; ./build.sh $C/test_arith.cpp; $C/test_arith 400 > $C/a.log; echo "$(wc -l < $C/a.log) results"; python3 test_arith.py < $C/a.log | grep -E "effective|violations"
echo "the same samples with directed rounding:"; ./test_arith 400 > $C/a.log; echo "$(wc -l < $C/a.log) results"; python3 test_arith.py < $C/a.log | grep -E "effective|violations"
echo "=== B. optimiser: builds without optimisation (-O0) must take the same decisions as the normal builds (ziglang 0.17.1 translates -O1, -O2, -O3 in the same way)"; cp rnd.hpp model.hpp orbit.hpp inner.hpp outer.hpp outer.cpp inner.cpp $C/; ./build.sh $C/outer.cpp -O0; ./build.sh $C/inner.cpp -O0
$C/outer 2 0 1 32 0.2 0.25 20 $T $C/o0.log 40 8 2; cmp <(grep ^T results/outer_p0.2-0.25.log | sed 's/ time.*//' | sort) <(grep ^T $C/o0.log | sed 's/ time.*//' | sort) && echo "outer, p in [0.2,0.25], -O0/normal: $(grep -c ^T $C/o0.log) task lines identical" || { echo "outer, -O0/normal: DIFFERENT"; bad=1; }
$C/inner 0 1 64 0 0.25 50 $T $C/i1.log 5; b(){ grep "^[PXSF] " $1 | sort; }; cmp <(b results/inner.log | sed 's/ mF.*//') <(b $C/i1.log | sed 's/ mF.*//') && echo "inner, -O0/normal: $(b $C/i1.log | wc -l) boxes with the same decision and number of leaves; $(comm -13 <(b results/inner.log) <(b $C/i1.log) | wc -l) of them with another margin (-O0 builds take sin, cos for the approximate orbit from another library); normal build, then indented -O0:" || { echo "inner, -O0/normal: DIFFERENT"; bad=1; }
comm -3 <(b results/inner.log) <(b $C/i1.log) | head -20
echo "=== C. sharpness at p->0: the infimum of F_W/(8p^2) is 3/8; 0.374 must be proved, 0.3751 must fail"
./outer 1 0 1 4 0 0.004 1 $T $C/c1.log 26 8 2 0.374 0.9 | head -1; ./outer 1 0 1 4 0 0.004 1 $T $C/c2.log 14 8 2 0.3751 0.9 | head -1
echo "=== D. neck: the bound of Lemma 5 is multiplied by FAC; FAC=0 switches the neck criterion off (then the proof must fail, because F_W and G_W tend to 0)"; python3 neck_factor.py
sed 's/o.neck=true; o.th=0.5\*sqrtd(mg);/o.neck=FAC>0; o.th=FAC*0.5*sqrtd(mg);/; s/^struct OutC{/static const double FAC=getenv("FAC")?atof(getenv("FAC")):1.0;\nstruct OutC{/' outer.hpp > $C/outer.hpp; rm -f $C/outer; ./build.sh $C/outer.cpp; grep -c FAC $C/outer.hpp
r(){ echo -n "FAC=$1: "; FAC=$1 $C/outer 2 $3 $T $C/o.log $2 8 2 | head -1; }
echo "--- all D, p in [0.2,0.25]: 1 and 0.7 proved, 0 must fail"; r 1 40 "0 1 32 0.2 0.25 20"; r 0.7 40 "0 1 32 0.2 0.25 20"; r 0 20 "0 1 32 0.2 0.25 20"
echo "--- the cell at D=0, k=4 (limit 0.6598): 0.68 proved, 0.65 and 0.6 must fail"; r 0.68 40 "0 0.03125 1 0.2475 0.25 1"; r 0.65 26 "0 0.03125 1 0.2475 0.25 1"; r 0.6 26 "0 0.03125 1 0.2475 0.25 1"
echo "--- D in [0.80,0.82], p in [0.2,0.25] (limit 0.5998): 0.61 proved, 0.59 must fail"; r 0.61 40 "0.80 0.82 2 0.2 0.25 20"; r 0.59 26 "0.80 0.82 2 0.2 0.25 20"
echo "=== E. p<=0.2 without the neck criterion: plain positivity, and the margins F/(8p^2)>=0.2, 4G/k>=0.5"; FAC=0 $C/outer 1 0 1 32 0 0.2 16 $T $C/e1.log 40 8 2; FAC=0 $C/outer 1 0 1 32 0 0.2 16 $T $C/e2.log 40 8 2 0.2 0.5
echo "=== F. inner: the margins 0.24, 0.65 are above raw values at admissible parameters (min_margin.py: F 0.2252, G 0.6262; results/min_margin.txt), so they must fail"; ./inner 0 1 64 0 0.25 50 $T $C/i2.log 1 0.24 0.65 | head -1
echo "=== G. (0.1) for the glued function, raw values at random points"; python3 end_to_end.py 5 150 40
date; echo END; rm -f $C/outer $C/inner $C/test_arith $C/*.log; exit $bad
