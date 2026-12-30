#!/bin/bash
# after the final trainings of c6 (work/c6_final.sh) and after packaging: my own repetition, for c6, of the tests that the second code check made for c5. Log: runs/c6_audit.log
A=/workspace/work/c6/audit; say(){ echo "$(date -u +%H:%M:%S) $*"; }; cd /tmp; M=/workspace/runs/final_c6_seed1/training_manifest.json; T="--skim /data/public/skim_trainval.npz --task /task --manifest $M"
# 1. as an evaluator would do it: fresh clone, empty environment, 4 cores, 16 GB address space
rm -rf /tmp/clone_c6; git clone -q /workspace/work/c6_repo /tmp/clone_c6
( ulimit -v 16777216; exec env -i PATH=/opt/venv/bin:/usr/bin:/bin HOME=/nonexistent PYTHONDONTWRITEBYTECODE=1 taskset -c 0-3 /opt/venv/bin/python /tmp/clone_c6/train.py --skim /data/public/skim_trainval.npz --task /task --manifest /workspace/runs/final_c6_seed1/training_manifest.json --out $A/clean/out ) > $A/clean/log.txt 2>&1 &
# 2. rows of the skim in random order, with extra rows of an undeclared run;  3. numerical kernels of another CPU type
env PYTHONDONTWRITEBYTECODE=1 taskset -c 4-7 /opt/venv/bin/python $A/shuffled_train.py > $A/shuffled/log.txt 2>&1 &
env -i PATH=/usr/bin:/bin HOME=/nonexistent PYTHONDONTWRITEBYTECODE=1 OPENBLAS_CORETYPE=Haswell NPY_DISABLE_CPU_FEATURES="AVX512F AVX512CD AVX512_SKX AVX512_CLX" taskset -c 8-11 /opt/venv/bin/python /workspace/work/c6_repo/train.py $T --out $A/othercpu/out > $A/othercpu/log.txt 2>&1 &
wait; say "trainings done"; sha256sum /workspace/runs/final_c6_seed1/corrections.json $A/clean/out/corrections.json; tail -1 $A/clean/log.txt
cd $A; export PYTHONDONTWRITEBYTECODE=1
for t in t1_meanshift t2_even t7_misc t8b_scores1000 t9_othercpu t10_order; do /opt/venv/bin/python $t.py > $t.txt 2>&1 & done; wait; say "tests done"; tail -n 3 t*.txt | cut -c1-300
rm -rf /tmp/clone_c6
