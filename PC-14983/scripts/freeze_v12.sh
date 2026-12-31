#!/bin/bash
# freeze version 12 (v11 with four half-sentences suggested by R15)
set -e
cd solution
mkdir -p ../reviews/v12
cat part0.md part1.md part2.md part3.md part3b.md part4.md part6.md > ../reviews/v12/solution_v12.md
python3 ../scripts/worddiff.py ../reviews/v11/solution_v11.md ../reviews/v12/solution_v12.md > ../reviews/v12/diff_v11_v12.txt
cp figures/geometry.png figures/lemma4.png figures/prop5.png ../reviews/v12/
cd ../reviews/v12; date -u; md5sum solution_v12.md; wc diff_v11_v12.txt; ls -la
