#!/bin/bash
# NVIDIA multi-process service for my own processes on GPU 0 and 1 (user level, files in /workspace/mps):  mps.sh start | stop
cd /workspace
for g in 0 1; do
  export CUDA_MPS_PIPE_DIRECTORY=/workspace/mps/pipe$g CUDA_MPS_LOG_DIRECTORY=/workspace/mps/log$g; mkdir -p $CUDA_MPS_PIPE_DIRECTORY $CUDA_MPS_LOG_DIRECTORY
  if [ "$1" = start ]; then pgrep -f "nvidia-cuda-mps-control -d" > /dev/null && [ -e $CUDA_MPS_PIPE_DIRECTORY/nvidia-cuda-mps-control.pid ] && kill -0 $(cat $CUDA_MPS_PIPE_DIRECTORY/nvidia-cuda-mps-control.pid) 2>/dev/null || { rm -f $CUDA_MPS_PIPE_DIRECTORY/*; CUDA_VISIBLE_DEVICES=$g nvidia-cuda-mps-control -d; }; else echo quit | nvidia-cuda-mps-control; fi
done
