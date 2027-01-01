#!/bin/sh
# item 12 (b): search over the whole parameter box of the four-parameter family at p = 200 (solution.md 5.3); starts after the direct runs of 12 (a)
cd <run>/code; B=../runs/box; export OPENBLAS_NUM_THREADS=1
until grep -q "^all done" $B/boxfold.log; do sleep 3; done
python3 surf.py $B/surf_box.jsonl 240 32768 24 2.25 5.4 -0.25 1.6 -0.6 0.3 -0.15 0.15 > $B/surf_box.log 2>&1 || exit 1
python3 boxtop.py $B/top200_a.jsonl alpha 38.5 60 32768 33 $B/surf_box.jsonl ../runs/surf3_a.jsonl ../runs/surf_s_all.jsonl p200 > $B/top200_a.log 2>&1 || exit 1
python3 boxtop.py $B/top200_s.jsonl sigma .44 60 32768 34 $B/surf_box.jsonl ../runs/surf3_a.jsonl ../runs/surf_s_all.jsonl p200 > $B/top200_s.log 2>&1 || exit 1
cat $B/surf_box.jsonl $B/top200_a.jsonl $B/top200_s.jsonl > $B/box200_all.jsonl
python3 boxfit.py $B/box200_all.jsonl ../runs/surf3_a.jsonl ../runs/surf_s_all.jsonl $B/boxfit200.json p200 > $B/boxfit200.log 2>&1 || exit 1
python3 boxjobs.py $B/boxfit200.json $B/boxfold200.jsonl 3 p200 $B | sort -s -n -k 9,9 > $B/boxfold200_jobs.txt
xargs -P 16 -L 1 python3 qrun.py < $B/boxfold200_jobs.txt > $B/boxfold200.log 2>&1; echo "all done rc=$?" >> $B/boxfold200.log
