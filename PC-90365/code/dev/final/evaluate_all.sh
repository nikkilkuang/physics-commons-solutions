#!/bin/bash
# background-only evaluation of the exported models of one seed: evaluate_all.sh <seed dir> <tag>
export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
cd /workspace/code
python -W ignore evaluate.py $1/model.onnx /workspace/scratch --members $1/members.pt --out /workspace/final/eval/$2_open.json --scores /workspace/final/eval/$2_open_ho_scores.npy > /workspace/final/eval/$2_open.log 2>&1
python -W ignore evaluate.py $1/budget10k/model.onnx /workspace/scratch --out /workspace/final/eval/$2_budget10k.json --scores /workspace/final/eval/$2_budget10k_ho_scores.npy > /workspace/final/eval/$2_budget10k.log 2>&1
