#!/bin/bash
# systematic scan of all combinations of coil types (knots.py) without the coil-coil limit:  fod.sh OUT SEED RANKS
TH=20:20,40:-3,60:-7,100:-11,140:-13.5,200:-16,300:-18.5,400:-19.8,500:-20.5,600:-21.0,800:-21.6 KN=800:0.25 LOGA=400 GCUT=-21.8,-22.2,-22.5,-22.7,-22.8,-22.86,-22.86 CLS=1 bash code/fo.sh start $1 $2 runs/gr_a,runs/gh_test2,runs/gh_t3,runs/gh_a,runs/rc_a,runs/rc_b "$3"
