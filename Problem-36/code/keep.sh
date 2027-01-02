#!/bin/bash
# keeps a resumable search running: keep.sh GPU OUTDIR LOGFILE command...   restarts the command when it ends with an error (at most 20 times), unless OUTDIR/STOP exists
# CPUS=a-b: the command sees only these processors; its thread pools have this size (XLA starts about 500 threads on a 96-processor machine; the container allows 8,192 in total)
# If a CUDA multi-process service of mine runs for this GPU (code/mps.sh), the command becomes its client: several processes then use the GPU at the same time instead of in turns.
G=$1; O=$2; L=$3; shift 3
if [ -S /workspace/mps/pipe$G/control ] && [ -e /workspace/mps/pipe$G/nvidia-cuda-mps-control.pid ] && [ -z "$NOMPS" ]; then export CUDA_MPS_PIPE_DIRECTORY=/workspace/mps/pipe$G; G=0; fi
for k in $(seq 1 20); do
  CUDA_VISIBLE_DEVICES=$G ${CPUS:+taskset -c $CPUS} "$@" >> $L 2>&1; r=$?
  if [ $r -eq 0 ] || [ -e $O/STOP ]; then exit 0; fi
  echo "$(date -u +%FT%TZ) exit code $r, restart $k: $*" | tee -a $L >> logs/restarts.log; sleep 5
done
