#!/bin/bash
# after the GPU 1 loop: brute-force scan with the narrow two-loop generator, new seed
cd /workspace; while pgrep -f "hop_loop.sh 1 8-15" > /dev/null; do sleep 5; done; rm -f runs/HOP_LOOP_STOP_1
taskset -c 24-27 python3 code/semi_hop.py parents runs/semi_s/known_10.npz -21.0 low > /dev/null 2>&1
export KNOWN=runs/semi_s/known_10.npz NW=4; exec bash code/skel.sh 1 8-15 runs/ss_skel10 610 10 skel2
