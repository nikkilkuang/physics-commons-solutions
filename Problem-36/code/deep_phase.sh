#!/bin/bash
# deep descents of the designs that passed the scans since the last phase:  deep_phase.sh NUMBER GPU CPUS FMAX PMAX   -> runs/sm_kNUMBER/{pool,semi}.npz
# the streams of this GPU are paused meanwhile (SIGSTOP / SIGCONT), since two FP64 jobs on one A100 slow the deep engine down by a factor of 8 to 10
cd /workspace; n=$1; g=$2; c=$3; d=runs/${SM:-sm}_k$n          # known minima: both landscapes (since 21:15 UTC, 1 Jan; before: for sp only those of sp).  SM, SS: prefixes of the directories of the deep descents and of the streams (sm, ss; sp, sq for the landscape FREE=plasma)
python3 code/skel_deep.py $d $4 || exit 1
P=$(for p in $(pgrep -f "python3 code/(semi_stream|evo15).py"); do tr '\0' ' ' < /proc/$p/cmdline | grep -q "^python3" && tr '\0' '\n' < /proc/$p/environ | grep -q "CUDA_MPS_PIPE_DIRECTORY=/workspace/mps/pipe$g" && echo $p; done)
trap '[ -n "$P" ] && kill -CONT $P' EXIT; [ -n "$P" ] && kill -STOP $P
K=runs/th_calib/semi1.npz; L=$(ls -d runs/${SM:-sm}_*[0-9]); [ "$SM" = sp ] && L="$L $(ls -d runs/sm_*[0-9])"; for q in $L; do [ $q != $d ] && [ -e $q/semi.npz ] && K=$K,$q/semi.npz; done
export TOP=${TOP:--21.6,-21.9,-22.1,-22.2,-22.3,-22.35}
CUDA_VISIBLE_DEVICES=0 CUDA_MPS_PIPE_DIRECTORY=/workspace/mps/pipe$g OPENBLAS_NUM_THREADS=2 taskset -c $c python3 code/semi_deep.py $d/pool.npz $d/semi.npz $5 $K 2>&1 | grep -v W0101
