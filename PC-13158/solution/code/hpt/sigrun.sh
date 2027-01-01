#!/bin/bash
# tables of the fourth-order coefficients of x_sigma (twisted sector) -> data/hpt/kjs/SIG.jsonl;  usage: sigrun.sh nproc
cd "$(dirname "$0")"; P=${1:-3}
python3 ktw4.py OOOV .113,.12,.1275,.135,.1425,.15,.1575,.17,.1775,.185,.195,.205,.215,.225,.235,.245 $P
python3 ktw4.py OOOO .113,.12,.1275,.135,.1425,.15,.1575,.17 $P "dict(K=20,NG=7)"
python3 ktw4.py OOVV .113,.119,.131,.136,.14,.145,.15,.155,.16,.171,.182 $P
python3 ktw4.py OOOO .1775,.185,.195,.205,.215,.225,.235,.245 $P "dict(K=20,NG=7)"
