# ascents of B_3 with the full derivative over all occupied bins (ubfull.py, fullgrad.py) from the best stored weight, for every density of the table of M_3 (31 Dec 2026, from 17:50 UTC); R = ../runs, run inside code/; 15 processes
# usage: 7393_full.sh "p alpha U steps" ... ; mean degree above 90: window BW=256.  Rows go to ub3loc.jsonl (start = "fullgrad(...) step n"), one log per entry
R=../runs; export OPENBLAS_NUM_THREADS=1; I="$R/rough/ub3.jsonl $R/rough/ub3loc.jsonl"
for a in "$@"; do set -- $a; case $2 in 46|48) export BW=256;; *) unset BW;; esac; case $1 in 3200) export GM=3;; 1600) export GM=2;; *) export GM=1;; esac
  sh job.sh python3 ubfull.py $1 $2 3 $3 15 $4 15 .5 3 $R/rough/ub3loc.jsonl $I > $R/rough/full_$1_$2.log 2>&1; done
