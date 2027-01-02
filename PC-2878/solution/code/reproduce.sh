#!/bin/sh
# Repeats the first proof of Theorem 4 of ../solution.md and the tables.   usage: ./reproduce.sh quick|full|tables [processes]      (default 15 processes)
# (second proof: ../independent/run_all.sh; third proof: arb/theorem4.py; with numpy only: numpy_only/theorem4_numpy.py)
#   quick   1 to 2 min: exact algebra, inclusion test, 2 of the 40 outer and 3 of the 100 inner slabs
#   full    about 17 min on 15 cores: exact algebra, inclusion test, all slabs (this is the computer part of the proof)
#   tables  about 7 min on 15 cores: the tables in ../data that are not part of the proof, compared with the stored ones
# Status 0 only if every step succeeded (tables: every table was produced and agrees with the stored one).
set -e
mode=${1:-quick}; j=${2:-15}; out=repro_$mode
case "$mode" in quick|full|tables) ;; *) echo "usage: ./reproduce.sh quick|full|tables [processes]"; exit 2;; esac
mkdir -p $out
if [ "$mode" = tables ]; then
  [ -x ./torbit_mid ] || ./build.sh torbit_mid.cpp
  cd num; o=../$out; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1; pids=; bad=0; t="index_check link_check lemma5_check physical_check volume_check enclosures_B margins actionmap_all kepler_check"
  for s in $t; do rm -f $o/$s.txt; done
  for s in index_check link_check lemma5_check physical_check volume_check; do python3 $s.py > $o/$s.txt & pids="$pids $!"; done
  python3 enclose_table.py > $o/enclosures_B.txt & pids="$pids $!"
  for q in $pids; do wait $q || bad=1; done
  ./run_margins.sh $o/margins.txt $j || bad=1; ./run_actionmap.sh $o/actionmap_all.txt $j || bad=1
  python3 kepler_check.py $o/actionmap_all.txt > $o/kepler_check.txt || bad=1
  for s in $t; do python3 compare.py $o/$s.txt ../../data/$s.txt || bad=1; done
  [ $bad = 0 ] && echo "ALL TABLES REPRODUCED" || echo "FAILED: see the messages above"
  exit $bad
fi
[ -x ./outer ] && [ -x ./inner ] && [ -x ./probe ] || ./build.sh outer.cpp inner.cpp torbit.cpp probe.cpp
python3 algebra.py > $out/algebra.txt & a=$!
python3 inclusion.py 400 > $out/inclusion.txt & b=$!
wait $a; wait $b
tail -1 $out/algebra.txt; tail -1 $out/inclusion.txt
if [ "$mode" = full ]; then
  ./run_outer.sh $out/outer.log $j; ./run_inner.sh $out/inner.log $j; python3 summarize.py $out/outer.log $out/inner.log
else
  ./outer 4 16 $j 90 0.5 0.525 0 0.25; ./outer 4 16 $j 90 0.95 0.975 0 0.25
  ./inner 2 100 $j 0.05 0.06 0 0.25; ./inner 2 100 $j 0.5 0.51 0 0.25; ./inner 2 100 $j 0.99 1 0 0.25
fi
