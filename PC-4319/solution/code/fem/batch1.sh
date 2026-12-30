#!/bin/bash
# lambda(m,s) for a configuration: masses x values of s, cubic elements; four jobs at a time with 4 threads each
# usage: batch1.sh CONFIG "masses" "values of s" order hhole grading maxh
cd "$(dirname "$0")"; mkdir -p out; c=$1; export c o=$4 h=$5 g=$6 x=$7
for m in $2; do for s in $3; do echo "$m $s"; done; done | xargs -P 4 -L 1 bash -c 'NT=4 timeout 1500 venv/run.sh lambda_test.py $c $0 $1 $o $h $g $x > out/${c}_m$0_s$1_p${o}_h$h.txt 2>&1'
echo BATCH DONE
