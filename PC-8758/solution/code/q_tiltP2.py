#!/usr/bin/env python3
"""command lines: powers of the low modes on surfaces with a mean slope at d=2 (src/naive_tilt.c), models m=0,1. seeds are independent splitmix streams. usage: q_tiltP2.py L blocks nmeas_per_block | xargs -P 4 -I{} bash -c '{}'"""
import sys
L=int(sys.argv[1]); nb=int(sys.argv[2]); nm=int(sys.argv[3]); f=L//32; Lz=L**1.613; sd=77000*L
for U in ((0,0),(8,0),(4,4),(8,8),(12,0),(12,12),(16,0)):
    for m in (1,0): sd+=7919; u=','.join(str(x*f) for x in U); print(f'nice -n 10 bin4/naive_tilt 2 {m} {L} {u} {int(10*Lz)} {int(Lz/6)} {nm} {nb} 10 {sd} > data/tilt/P2_d2m{m}_L{L}_{u.replace(",","_")}.txt')
