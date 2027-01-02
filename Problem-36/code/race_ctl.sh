#!/bin/bash
# start / stop a race7 run:  race_ctl.sh stop OUT | race_ctl.sh start OUT NPROC_PER_GPU "GPUS" HOURS POOL...     (unfinished claims are released at the start)
cd /workspace; A=$1; O=$2; N=$(basename $O)
if [ $A = stop ]; then touch $O/STOP; pkill -f "code/race7.py $O "; sleep 3; while pgrep -f "code/race7.py $O " > /dev/null; do sleep 1; done; rm -f $O/STOP; exit 0; fi
P=$3; G=$4; H=$5; shift 5
python - $O <<'P'
import json, sys, os
o = sys.argv[1]; c, r = o + '/claims.jsonl', o + '/rows.jsonl'
if os.path.exists(c):
    done = {(q['id'], q['rung']) for q in map(json.loads, open(r))} if os.path.exists(r) else set(); C = [l for l in open(c) if (json.loads(l)['id'], json.loads(l)['rung']) in done]; open(c, 'w').writelines(C)
P
n=0; for g in $G; do for k in $(seq $P); do export CPUS=$((n*6))-$((n*6+5)); n=$(((n+1)%16)); setsid nohup bash code/keep.sh $g $O logs/${N}_$g$k.log python code/race7.py $O $H "$@" > /dev/null 2>&1 & sleep 0.5; done; done
