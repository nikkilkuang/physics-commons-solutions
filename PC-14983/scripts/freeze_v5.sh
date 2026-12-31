#!/bin/bash
# freeze version 5 of the text for referee R8
set -e
cd solution
mkdir -p ../reviews/v5
cat part0.md part1.md part2.md part3.md part3b.md part4.md part6.md > ../reviews/v5/solution_v5.md
python3 ../scripts/worddiff.py ../reviews/v4/solution_v4.md ../reviews/v5/solution_v5.md > ../reviews/v5/diff_v4_v5.txt
cp figures/lemma4.png figures/prop5.png ../reviews/v5/
cd ../reviews/v5; date -u; md5sum solution_v5.md; wc diff_v4_v5.txt; ls -la
