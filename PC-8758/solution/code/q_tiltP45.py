#!/usr/bin/env python3
"""command lines: powers of the low modes on tilted surfaces at d=4 (L=32) and d=5 (L=16), models m=0,1 (as q_tiltP3.py). usage: q_tiltP45.py D L seconds split | xargs -P 4 -I{} bash -c '{}'"""
import sys
D,L=int(sys.argv[1]),int(sys.argv[2]); sec=float(sys.argv[3]); sp=sys.argv[4]; sd=430000+1000*D; Lz=L**(2-.95/D)
for U in ((),(4,),(8,),(4,4),(8,8),(4,)*D):
    if L==32 and D==4 and U==(4,): U=(12,)
    for m in (1,0):
        sd+=1; V=list(U)+[0]*(D-len(U)); u=','.join(map(str,V))
        print(f'nice -n 10 bin4/tilt_d{D}m{m} -L {L} -s {sp} -T 1 -M {L} -K 3 -n2 9 -burn {int(5*Lz)} -every {int(Lz/4)} -n 100000000 -tmax {sec:.0f} -seed {sd*4099} -tilt {u} -o data/tilt/PP_d{D}m{m}_L{L}_{"_".join(map(str,V))}.bin 2>data/tilt/PP_d{D}m{m}_L{L}_{"_".join(map(str,V))}.err')
