#!/bin/bash
# random openings of the ghost minima of all families (thresholds from runs/th_calib/close.npz):  thd.sh start|stop OUT SEED RANKS
TH=20:-8,40:-12.5,60:-15,80:-17.5,100:-19.5,140:-21.2,180:-21.6,240:-22.1 KN=240:0.15 FW0=1.0 KNOWN=${KNOWN:-runs/th_seed,runs/th_b} TEMP=${TEMP:-1.0} POOLP=0 GS=0 LOGA=240 KINDSET=close:1 bash code/th.sh $1 $2 $3 runs/gr_a,runs/gh_a,runs/rc_a,runs/rc_b,runs/gh_test2,runs/gh_t3 "$4"
