#!/bin/bash
# snapshot for the third review: document, tables, code, reduced data
cd .; S=reviews/s9_snapshot; mkdir -p $S/src $S/red $S/tables $S/dyn_reduced $S/v
cp -p solution/solution.md solution/fig_alpha.png $S/; cp -p solution/tables/* $S/tables/; cp -p src/*.py src/*.sh src/*.c $S/src/; cp -p data/red/*.npz $S/red/; cp -p data/v/*.txt $S/v/; cp -p solution/data/dyn_reduced/*.npz $S/dyn_reduced/
date -u > $S/date.txt; du -sh $S
