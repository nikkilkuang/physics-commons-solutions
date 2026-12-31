#!/bin/bash
# freeze version 10 (v9 with the repairs after the complete reading R13 and one more context reference)
set -e
cd solution
mkdir -p ../reviews/v10
cat part0.md part1.md part2.md part3.md part3b.md part4.md part6.md > ../reviews/v10/solution_v10.md
python3 ../scripts/worddiff.py ../reviews/v9/solution_v9.md ../reviews/v10/solution_v10.md > ../reviews/v10/diff_v9_v10.txt
cp figures/geometry.png figures/lemma4.png figures/prop5.png ../reviews/v10/
cd ../reviews/v10; date -u; md5sum solution_v10.md; wc diff_v9_v10.txt; ls -la
