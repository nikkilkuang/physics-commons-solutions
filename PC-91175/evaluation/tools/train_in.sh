#!/bin/bash
# Inside a train container (cwd /sub/training): train_in.sh "seed:gpu seed:gpu seed:gpu"
# Starts the runs at the same time, one per GPU, exactly as the agent's final runs (code/build_submission.sh train, code/final_start.sh):
#   CUDA_VISIBLE_DEVICES=g OMP_NUM_THREADS=4 python -u train.py --seed k --prep /data --out ../model --device cuda --workers 3
set -u
PAIRS=$1
python -I /tools/sampler.py /out/usage.txt "$PAIRS" &
SP=$!
for p in $PAIRS; do k=${p%%:*}; g=${p##*:}
  ( t0=$(date +%s); echo "seed $k gpu $g start $(date -u '+%F %T')" >> /out/times.txt
    CUDA_VISIBLE_DEVICES=$g OMP_NUM_THREADS=4 python -u train.py --seed $k --prep /data --out ../model --device cuda --workers 3 > /out/train_$k.log 2> /out/train_$k.err
    rc=$?; echo "seed $k gpu $g end $(date -u '+%F %T') rc=$rc wall $(( $(date +%s) - t0 )) s" >> /out/times.txt ) &
done
wait $(jobs -p | grep -v "^$SP$")
sleep 40; kill $SP 2>/dev/null; wait
for f in /sys/fs/cgroup/memory.peak; do [ -r $f ] && echo "container cgroup memory.peak $(cat $f) bytes" >> /out/times.txt; done
