#!/bin/bash
# chain_d.sh D "models of the primary fit" Lmin "extra models": from raw runs to tables, numbers, figure and text for one dimension. Steps that do not depend on each other run in parallel (at most four processes).
D=$1; M=$2; LM=$3; X=$4; cd .; export OMP_NUM_THREADS=1; date -u
for m in ${M//,/ }; do (python3 src/reduce.py $D $m; python3 src/reduce_w.py $D $m) 2>&1 | grep -v "^skip" & done; [ -n "$X" ] && python3 src/reduce.py $D $X & wait; echo "-- reduced"; date -u
python3 src/tables.py "^d${D}_(protocol|forms|qh|slowp|data|aeff|ratq|resp|respwin|isoamp|skew|pubtab|pubjoint|pred96|pred128)$|^skew_uni$|^slowdim$"
python3 src/tables.py '^ratq01$'; python3 src/headline.py $D $M $LM 0.8 > data/an/headline_d$D.txt 2>&1; tail -3 data/an/headline_d$D.txt | cut -c1-200; [ $D = 4 ] && python3 src/pubjson.py | cut -c1-300
date -u
