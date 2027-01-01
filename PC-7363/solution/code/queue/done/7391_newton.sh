# Newton steps with a line search (localmax.py, DAMP=1) for B_3 on all weights at the densities not covered by 7390_kscan.sh (31 Dec 2026, from about 16:30 UTC); R = ../runs, run inside code/
# usage: 7391_newton.sh "p alpha U steps" ... ; mean degree above 90: window BW=256
R=../runs; export OPENBLAS_NUM_THREADS=1 DAMP=1
for a in "$@"; do set -- $a; case $2 in 46|48) export BW=256;; *) unset BW;; esac
  sh job.sh python3 localmax.py $1 $2 3 best $3 4 $4 14 $R/rough/ub3loc.jsonl $R/rough/ub3.jsonl $R/rough/ub3loc.jsonl > $R/rough/localmax6_$1_$2.log 2>&1; done
