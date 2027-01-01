#!/usr/bin/env python3
"""command lines: powers of the low modes on tilted surfaces at d=3, models m=0,1 (question of 2026-12-31 21:28: does the fluctuation amplitude depend on the slope? the tilt velocity alone tests only one source of an isotropic k^(2-2 alpha) term, the slope dependence of the noise is a second one).
 modes with at least two non-zero components are not changed by the linear ramp. seeds spaced by 4099. usage: q_tiltP3.py L seconds [first seed number] | xargs -P 4 -I{} bash -c '{}'"""
import sys
L=int(sys.argv[1]); sec=float(sys.argv[2]); sd=int(sys.argv[3]) if len(sys.argv)>3 else 420000; Lz=L**1.69; f=L//32
for U in ((),(4,),(8,),(12,),(8,8),(8,8,8),(16,),(12,12)):
    for m in (1,0):
        sd+=1; U=[u*f for u in U]+[0]*(3-len(U)); u=','.join(map(str,U))
        print(f'nice -n 10 bin4/tilt_d3m{m} -L {L} -s 4,4,4 -T 1 -M {L} -K 3 -n2 12 -burn {int(5*Lz)} -every {int(Lz/4)} -n 100000000 -tmax {sec:.0f} -seed {sd*4099} -tilt {u} -o data/tilt/PP_d3m{m}_L{L}_{"_".join(map(str,U))}.bin 2>data/tilt/PP_d3m{m}_L{L}_{"_".join(map(str,U))}.err')
