#!/bin/bash
# reproduction test of the package: copies solution/ to ./pkgtest, replaces the paths, runs some tables from the copy only and compares with solution/tables. usage: [NPAR=n] pkgtest.sh table [table ...] (n processes at the same time, default 3)
N=./pkgtest; mkdir -p $N/src $N/data $N/solution/tables
cp -r ./solution/code/. $N/src/; cp -r ./solution/data/. $N/data/; cp ./solution/tables/* $N/solution/tables/; cp ./solution/*.md ./solution/*.json $N/solution/; cp -r ./solution/main $N/solution/
# [line removed for the submission: it replaced the container path of the run in the copies; with the paths now relative,
# it would corrupt them. This script is kept as the run's record of its test of the reproduction folder and does not work
# as written (it also copies text sources that are not included); to reproduce the fits use repro_fits.sh]
cd $N
for t in "$@"; do c=$(grep "^$t |" solution/tables/spec.txt | sed 's/^[^|]*| //'); (export OMP_NUM_THREADS=1; bash -c "$c" > $N/out_$t.txt 2>&1; if cmp -s $N/out_$t.txt ./solution/tables/$t.txt; then echo "$t identical"; else echo "$t DIFFERENT: $(diff $N/out_$t.txt ./solution/tables/$t.txt | grep -c '^[<>]') lines"; diff $N/out_$t.txt ./solution/tables/$t.txt | head -4 | cut -c1-200; fi) & [ $(jobs -r | wc -l) -ge ${NPAR:-3} ] && wait -n; done; wait
