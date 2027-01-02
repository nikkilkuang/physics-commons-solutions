#!/bin/bash
# after the GPU 0 loop: brute-force scan with the narrow two-loop generator, new seed
cd /workspace; while pgrep -f "hop_loop.sh 0 0-7" > /dev/null; do sleep 5; done; rm -f runs/HOP_LOOP_STOP_0
taskset -c 20-23 python3 code/semi_hop.py parents runs/semi_s/known_9.npz -21.0 low > /dev/null 2>&1
export KNOWN=runs/semi_s/known_9.npz NW=4; exec bash code/skel.sh 0 0-7 runs/ss_skel9 609 10 skel2
