#!/bin/bash
# fourth-order coefficients of the operator O (gam^4) -> OOOO.jsonl (parameters as stored in every line; 30-300 s per point)
cd "$(dirname "$0")"
for x in .12 .13 .145 .1607 .18 .20 .22; do for l in 0 p t pl; do python3 kjs.py $x $l OOOO 28 8 13 .24 .17; done; done
