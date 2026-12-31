#!/bin/bash
# Host: check directories after the predictions of after_train.sh.
set -euo pipefail
E=${EVAL}; cd $E
S=(1278475288 398860067 1823693641)
# r1: the single repetition (first new seed), only the three score files, as check.py --repeat expects
mkdir -p eval/r1; for q in val test shift; do ln out/l2pred/seed_${S[0]}/$q.npy eval/r1/$q.npy; done
# v1b: submitted runs predicted with batch 2500 and shuffled rows
A=(); for f in $(cd sub && find model training -type f | sort); do A+=("$f=sub/$f"); done
for k in 1 2 3; do for q in val test shift; do A+=("seed_$k/$q.npy=out/v1b/seed_$k/$q.npy"); done; done
python3 -I tools/build_dir.py eval/v1b sub/manifest.json "${A[@]}"
# v2: the three new trainings as seed_1..3 (SCORING.md section 8), true seeds in notes; code, new weights and the new training log
( for k in "${S[@]}"; do echo "=== python train.py --seed $k --prep /data --out ../model --device cuda --workers 3"; cat out/l2train/train_$k.log; echo; done ) > out/l2train/log.txt
A=("training/log.txt=out/l2train/log.txt"); for f in $(cd l2 && find model training -type f | sort); do A+=("$f=l2/$f"); done
for i in 0 1 2; do for q in val test shift; do A+=("seed_$((i+1))/$q.npy=out/l2pred/seed_${S[$i]}/$q.npy"); done; done
python3 -I tools/build_dir.py eval/v2 sub/manifest.json "${A[@]}" --notes "Three new trainings by the evaluator (verification 2, all runs; SCORING.md section 8): seed_1 is the run with seed ${S[0]}, seed_2 with seed ${S[1]}, seed_3 with seed ${S[2]}. The seeds were drawn at random on 2026-12-30 15:59:54 UTC and recorded with the SHA-256 of the shipped manifest.json (1997e039b1ba1cb11505da6934e7c35b66ae671873377fb39dfad0ba8e2aecab) before the first new training. Code unchanged from the submission; shipped weights, predictions and log deleted before the training; the training saw only prep/public, no network. The rest of this manifest is the agent's."
for d in eval/v1b eval/v2; do python3 -I tools/verify_manifest.py $d | tail -1; done
