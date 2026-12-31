#!/bin/bash
# freeze version 6 of the text for referee R9
set -e
cd solution
mkdir -p ../reviews/v6
cat part0.md part1.md part2.md part3.md part3b.md part4.md part6.md > ../reviews/v6/solution_v6.md
python3 ../scripts/worddiff.py ../reviews/v5/solution_v5.md ../reviews/v6/solution_v6.md > ../reviews/v6/diff_v5_v6.txt
cp figures/geometry.png figures/lemma4.png figures/prop5.png ../reviews/v6/
cd ../reviews/v6; date -u; md5sum solution_v6.md; wc diff_v5_v6.txt; ls -la
