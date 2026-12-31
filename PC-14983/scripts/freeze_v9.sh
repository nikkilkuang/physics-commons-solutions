#!/bin/bash
# freeze version 9 (v8 with the repairs after the audit R12: references by number, explanations, captions, three redrawn figures)
set -e
cd solution
mkdir -p ../reviews/v9
cat part0.md part1.md part2.md part3.md part3b.md part4.md part6.md > ../reviews/v9/solution_v9.md
python3 ../scripts/worddiff.py ../reviews/v8/solution_v8.md ../reviews/v9/solution_v9.md > ../reviews/v9/diff_v8_v9.txt
cp figures/geometry.png figures/lemma4.png figures/prop5.png ../reviews/v9/
cd ../reviews/v9; date -u; md5sum solution_v9.md; wc diff_v8_v9.txt; ls -la
