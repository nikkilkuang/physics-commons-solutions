#!/bin/bash
# chain.sh D MODELS LMIN KMAX TAG : reduces the data of dimension D and runs all fits; output in data/an/dD_TAG/. two processes at a time, one thread each
export OMP_NUM_THREADS=1; cd . || exit 1; D=$1; M=$2; LM=$3; K=$4; O=data/an/d${D}_$5; mkdir -p $O; python3 src/reduce.py $D > $O/reduce.txt 2>&1
cat <<X | xargs -P 2 -I{} bash -c '{}'
python3 src/protocol.py $D $M > $O/protocol.txt 2>&1
RHO=0.2 python3 src/protocol.py $D $M > $O/protocol_rho0.2.txt 2>&1
python3 src/omega_scan.py $D $M > $O/omega.txt 2>&1
python3 src/iso_scan.py $D $M $K $LM > $O/iso.txt 2>&1
python3 src/bulkfit.py $D $M $K $LM > $O/bulk.txt 2>&1
python3 src/permode_tab.py $D $M $LM > $O/permode.txt 2>&1
python3 src/aeff.py $D $M 12:24,16:32,24:48,32:64 > $O/aeff.txt 2>&1
X
date -u > $O/done.txt
