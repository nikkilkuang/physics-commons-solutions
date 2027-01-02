#!/bin/bash
# runs one GPU job while the scans on the same GPU are paused (SIGSTOP / SIGCONT, as in deep_phase.sh):   paused.sh GPU CPUS COMMAND...
cd /workspace; g=$1; c=$2; shift 2
P=$(for p in $(pgrep -f "python3 code/(semi_stream|evo15).py"); do tr '\0' ' ' < /proc/$p/cmdline | grep -q "^python3" && tr '\0' '\n' < /proc/$p/environ | grep -q "CUDA_MPS_PIPE_DIRECTORY=/workspace/mps/pipe$g" && echo $p; done)
trap '[ -n "$P" ] && kill -CONT $P' EXIT; [ -n "$P" ] && kill -STOP $P
CUDA_VISIBLE_DEVICES=0 CUDA_MPS_PIPE_DIRECTORY=/workspace/mps/pipe$g OPENBLAS_NUM_THREADS=2 taskset -c $c "$@"
