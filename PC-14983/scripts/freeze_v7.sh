#!/bin/bash
# freeze version 7 of the text for referee R11
set -e
cd solution
mkdir -p ../reviews/v7
cat part0.md part1.md part2.md part3.md part3b.md part4.md part6.md > ../reviews/v7/solution_v7.md
python3 ../scripts/worddiff.py ../reviews/v6/solution_v6.md ../reviews/v7/solution_v7.md > ../reviews/v7/diff_v6_v7.txt
cp figures/geometry.png figures/lemma4.png figures/prop5.png ../reviews/v7/
cd ../reviews/v7; date -u; md5sum solution_v7.md; wc diff_v6_v7.txt; ls -la
