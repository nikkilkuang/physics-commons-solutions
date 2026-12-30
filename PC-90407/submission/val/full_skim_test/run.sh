#!/bin/bash
# retraining of the final table with the imitation of the full skim, from a fresh clone of the submitted code, with the submitted manifest, 4 threads
cd /workspace/work/fullskim; export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 MKL_NUM_THREADS=4
date -u > train.txt; /opt/venv/bin/python clone/train.py --skim imitation.npz --task /task --manifest /workspace/submission/training_manifest.json --out out --seed 1 >> train.txt 2>&1; echo "exit $?" >> train.txt; date -u >> train.txt
sha256sum out/corrections.json /workspace/submission/corrections.json > sha.txt; cmp out/corrections.json /workspace/submission/corrections.json && echo identical >> sha.txt || echo DIFFERENT >> sha.txt
