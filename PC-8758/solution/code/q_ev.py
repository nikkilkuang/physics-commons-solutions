#!/usr/bin/env python3
"""job lines for the models with weak evaporation (rsos_ev.c), d=5: response of the low modes to a change of the coupling. seeds spaced by 4099"""
sd=[995000000]
S={12:'2,2,2,2,2 -T 1 -M 12 -K 4 -n2 16',16:'4,4,2,2,2 -T 1 -M 16 -K 4 -n2 16',24:'2,4,4,4,4 -T 1 -M 24 -K 4 -n2 16',32:'4,8,8,2,1 -T 1 -M 32 -K 4 -n2 16',48:'8,8,8,1,1 -T 1 -M 24 -K 6 -n2 36'}
def job(m,e,L,n,sec):
    Lz=L**1.8; tb=' -tb 4 -tw 8' if L>=32 else ''
    for i in range(n): sd[0]+=4099; print(f'1 | d5m{m}e{e}_L{L}_b{i} | bin3/ev_d5m{m}e{e} -L {L} -s {S[L]} -burn {int(5*Lz)} -n 100000000 -every {max(1,int(Lz*(.76 if L>=24 else .5)))} -seed {sd[0]} -tmax {sec}{tb} -o data/d5/d5m{m}e{e}_L{L}_b{i}.bin')
if __name__=='__main__':
    for m in (0,1): job(m,6,16,2,300); job(m,6,24,4,600)
    job(0,6,32,16,600); job(1,6,32,16,720); job(0,7,24,4,600); job(1,7,24,4,600); job(0,7,32,8,600)
