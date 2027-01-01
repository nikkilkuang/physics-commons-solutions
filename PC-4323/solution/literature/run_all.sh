#!/bin/bash
# runs the programs cited in Section 9 (about 25 s); recorded output: outputs.txt
cd "$(dirname "$0")" || exit 2; export OPENBLAS_NUM_THREADS=1
for f in kappa0_5d charges_D cclp_k cclp_static_num kk_extremal; do echo "== $f.py"; python3 $f.py || exit 1; done
