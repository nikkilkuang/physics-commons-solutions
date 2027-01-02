#!/bin/bash
# waits for the end of the GPU 1 loop, then starts the wide scan
cd /workspace; while pgrep -f "hop_loop.sh 1 8-15" > /dev/null; do sleep 5; done
rm -f runs/HOP_LOOP_STOP_1; K=$(ls -t runs/semi_s/parents_g*.npz | head -1); taskset -c 24-27 python3 code/semi_hop.py parents runs/semi_s/known_6.npz -21.0 low > /dev/null 2>&1
export KNOWN=runs/semi_s/known_6.npz NW=4 TH=20:-4,40:-8.5,60:-12,80:-14,100:-15.3,140:-16.8,200:-18.2,300:-19.6,400:-20.5,500:-21.1,600:-21.5
exec bash code/skel.sh 1 8-15 runs/ss_skel7 608 10 skel6
