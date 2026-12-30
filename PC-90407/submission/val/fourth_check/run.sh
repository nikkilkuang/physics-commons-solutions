#!/bin/bash
# sensitivity of c6 to the fixed line-shape numbers and to the classes in which the mean of dxybs is taken out; held-out blocks of the 35 train runs (tools/modelcv3.py). For the audit only, nothing is chosen
cd /workspace; export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 MKL_NUM_THREADS=4 TRAIN_THREADS=4; O=/workspace/work/check4/sens
for n in base centre_r centre_r_dxe peak_9104 peak_9114 tail_short tail_long bkg_flat bkg_steep; do
  s=$(date +%s); /opt/venv/bin/python tools/modelcv3.py --code $O/code/$n --out $O/$n.npz --runs train --jobs 4 > $O/$n.txt 2>&1; echo "$n exit $? $(( $(date +%s) - s )) s p_eff $(grep -h effective $O/$n.txt | awk '{print $NF}' | tail -4 | tr '\n' ' ')"
done
echo ALL DONE
