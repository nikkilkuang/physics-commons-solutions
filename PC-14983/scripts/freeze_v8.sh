#!/bin/bash
# freeze version 8 (final text: v7 with the repairs asked for by R11 and item 5 of 6.4)
set -e
cd solution
mkdir -p ../reviews/v8
cat part0.md part1.md part2.md part3.md part3b.md part4.md part6.md > ../reviews/v8/solution_v8.md
python3 ../scripts/worddiff.py ../reviews/v7/solution_v7.md ../reviews/v8/solution_v8.md > ../reviews/v8/diff_v7_v8.txt
cp figures/geometry.png figures/lemma4.png figures/prop5.png ../reviews/v8/
cd ../reviews/v8; date -u; md5sum solution_v8.md; wc diff_v7_v8.txt; ls -la
