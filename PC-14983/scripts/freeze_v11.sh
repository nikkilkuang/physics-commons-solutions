#!/bin/bash
# freeze version 11 (v10 with two changes of wording after R14; later also item 5 of 6.4 and the date of the last literature search)
set -e
cd solution
mkdir -p ../reviews/v11
cat part0.md part1.md part2.md part3.md part3b.md part4.md part6.md > ../reviews/v11/solution_v11.md
python3 ../scripts/worddiff.py ../reviews/v10/solution_v10.md ../reviews/v11/solution_v11.md > ../reviews/v11/diff_v10_v11.txt
cp figures/geometry.png figures/lemma4.png figures/prop5.png ../reviews/v11/
cd ../reviews/v11; date -u; md5sum solution_v11.md; wc diff_v10_v11.txt; ls -la
