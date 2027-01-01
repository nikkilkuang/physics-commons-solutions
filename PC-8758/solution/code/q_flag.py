#!/usr/bin/env python3
"""job lines for the two-state waiting-time models at d=5 (rsos.c -DFLG=f: after every growth event a site is slow with probability 2^-f; slow sites are attempted only every Q-th sweep). Zero-temperature models with much stronger disorder. seeds spaced by 4099"""
sd=[1075000000]; S={16:'4,4,2,2,2 -T 1 -M 16 -K 4 -n2 16',24:'2,4,4,4,4 -T 1 -M 24 -K 4 -n2 16',32:'4,8,8,2,1 -T 1 -M 32 -K 4 -n2 16'}
def job(m,f,Q,L,n,sec):
    r=2.0**-f; slow=((1-r)*2+r*1.75*Q)/2; u=L**1.8*slow; ev=max(1,round((.76 if L>=24 else .5)*u/Q))*Q; b=(int(5*u)//Q+1)*Q; tb=' -tb 4 -tw 8' if L>=32 else ''
    for i in range(n): sd[0]+=4099; print(f'1 | d5m{m}f{f}q{Q}_L{L}_b{i} | bin3/fl_d5m{m}f{f} -L {L} -s {S[L]} -burn {b} -n 100000000 -every {ev} -Q {Q} -seed {sd[0]} -tmax {sec}{tb} -o data/d5/d5m{m}f{f}q{Q}_L{L}_b{i}.bin')
if __name__=='__main__':
    for m,f,Q in ((0,2,8),(1,2,8),(1,3,16),(0,3,16)): job(m,f,Q,16,1,600); job(m,f,Q,24,8,600)
