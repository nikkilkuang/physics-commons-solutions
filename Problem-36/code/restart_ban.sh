#!/bin/bash
# stop and resume one evo6 run; usage: restart_ban.sh NAME GPU SEED HOURS
cd /workspace; O=runs/$1; touch $O/STOP; for i in $(seq 1 90); do sleep 1; pgrep -f "evo6.py $O " > /dev/null || break; done; pgrep -f "evo6.py $O " && { echo still running; exit 1; }; rm -f $O/STOP
CUDA_VISIBLE_DEVICES=$2 setsid nohup python code/evo6.py $O $3 $4 $O.json >> logs/$1.err 2>&1 &
