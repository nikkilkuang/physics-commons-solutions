# extension of the scan in the number k of empty pairs for B_3 (31 Dec 2026, 15:00-15:40 UTC); R = ../runs, run inside code/
#  annealed patterns:            xargs -P 14 -L 1 sh job.sh < $R/jobs/jopt3.txt
#  B_0 ... B_5 of these:         xargs -P 14 -L 1 sh job.sh < $R/jobs/joptscan3.txt
#  starts and job list:          python3 mkstart5.py (usage in its first lines), written to $R/jobs/jrough5.txt
#  ascents of B_3:               xargs -P 13 -L 1 sh job.sh < $R/jobs/jrough5.txt
#  family (F) at alpha = 42:     the famb.py lines below
#  Newton steps at alpha = 40, and at 37.6 for the best weight with 18 empty pairs at p = 800: the localmax.py lines below;  result: python3 kscan.py $R
R=../runs; export OPENBLAS_NUM_THREADS=1
if [ "$1" = famb ]; then for j in 800:42 1600:42 3200:42; do sh job.sh python3 famb.py ${j%:*} ${j#*:} 3 16384 128 64 1 14 $R/famb.jsonl >> $R/famb.log 2>&1; done; fi
if [ "$1" = newton ]; then
  sh job.sh python3 localmax.py 800 37.6 3 best 16384 4 2 14 $R/rough/ub3loc.jsonl $R/rough/k18_800.jsonl > $R/rough/localmax5_800_k18.log 2>&1
  for a in "400 16384" "800 16384" "1600 16384" "3200 8192"; do set -- $a; sh job.sh python3 localmax.py $1 40 3 best $2 4 2 14 $R/rough/ub3loc.jsonl $R/rough/ub3.jsonl > $R/rough/localmax5_$1.log 2>&1; done
fi
#  Newton steps with a line search (DAMP=1), because the full step overshoots on the finest grid:
if [ "$1" = damped ]; then export DAMP=1; for a in "3200 40 8192 3" "1600 40 16384 2" "800 40 16384 2" "3200 37.6 8192 2" "1600 37.6 16384 2" "800 37.6 16384 2" "3200 38 8192 2" "1600 38 16384 2" "800 38 16384 2" "3200 38.5 8192 2" "1600 38.5 16384 2" "800 38.5 16384 2"; do set -- $a
  sh job.sh python3 localmax.py $1 $2 3 best $3 4 $4 14 $R/rough/ub3loc.jsonl $R/rough/ub3.jsonl $R/rough/ub3loc.jsonl > $R/rough/localmax6_$1_$2.log 2>&1; done; fi
