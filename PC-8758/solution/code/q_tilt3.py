#!/usr/bin/env python3
"""command lines for the tilt velocity at d=3 (L=32), models m=0,1 (question of 2026-12-31 20:43: how large is the isotropic fourth-order coefficient at d=3, compared with the cubic one?). seeds spaced by 4099; winding numbers are multiples of 4, |u_i| = U_i/L.
 usage: q_tilt3.py seconds | xargs -P 4 -I{} bash -c '{}'"""
import sys
sec=float(sys.argv[1]); sd=410000; L=32; Lz=L**1.69
for rep in (0,1):
    for m in (1,0):
        for U in ((),(4,),(8,),(12,),(16,),(20,),(4,4),(8,4),(8,8),(12,12),(16,8),(16,16),(4,4,4),(8,8,8),(12,4,4),(12,12,12),(16,8,8),(16,16,16)):
            sd+=1; U=list(U)+[0]*(3-len(U)); u=','.join(map(str,U)); n=2 if sum(U)==0 else 1
            print(f'nice -n 10 bin4/tilt_d3m{m} -L {L} -s 4,4,4 -T 1 -M 8 -burn {int(10*Lz)} -every {int(20*Lz)} -n 100000000 -tmax {sec*n:.0f} -seed {sd*4099} -tilt {u} -vel -o data/tilt/D_d3m{m}_L{L}_{"_".join(map(str,U))}.{rep}.txt 2>/dev/null')
