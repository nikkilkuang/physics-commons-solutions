#!/bin/bash
# the tables behind proxy T and folds 0-3 of proxy W, trained again from a fresh clone of the final commit with their manifests and bin edges, 4 threads each (fold 4 has the 35 train runs, like V)
cd /workspace/work/retrain_TW; export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 MKL_NUM_THREADS=4 R=/workspace/runs
one() { # name, manifest directory, layout
  s=$(date +%s); mkdir -p $1; cp $R/$2/training_manifest.json $1/
  /opt/venv/bin/python clone/train.py --skim /data/public/skim_trainval.npz --task /task --manifest $1/training_manifest.json --layout $R/L6/$3 --out $1 --seed 1 > $1/train.log 2>&1
  echo "$1 exit $? $(( $(date +%s) - s )) s $(cmp $1/corrections.json $R/$2/corrections.json && echo identical || echo DIFFERENT) $(sha256sum < $1/corrections.json | cut -c1-16) $(sha256sum < $R/$2/corrections.json | cut -c1-16)" >> result.txt
}
export -f one; rm -f result.txt
printf '%s\n' "T c6_T layout_early29.json" "fold0 W_c6/fold0 layout_fold0.json" "fold1 W_c6/fold1 layout_fold1.json" "fold2 W_c6/fold2 layout_fold2.json" "fold3 W_c6/fold3 layout_fold3.json" | xargs -P 3 -L 1 bash -c 'one $0 $1 $2'
echo "ALL DONE $(date -u)" >> result.txt
