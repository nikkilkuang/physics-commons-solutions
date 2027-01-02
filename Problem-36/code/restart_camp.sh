#!/bin/bash
# stop the campaign processes cleanly and resume them from their island checkpoints; usage: restart_camp.sh OUT SEED_GPU0 SEED_GPU1 HOURS
cd /workspace; O=$1; touch $O/STOP; for i in $(seq 1 60); do sleep 1; pgrep -f "evo5.py $O" > /dev/null || break; done; pgrep -f "evo5.py $O" && { echo still running; exit 1; }; rm -f $O/STOP
n=$(basename $O)
CUDA_VISIBLE_DEVICES=0 setsid nohup python code/evo5.py $O $2 2 $4 runs/$n.json >> logs/${n}0.err 2>&1 &
CUDA_VISIBLE_DEVICES=1 setsid nohup python code/evo5.py $O $3 2 $4 runs/$n.json >> logs/${n}1.err 2>&1 &
