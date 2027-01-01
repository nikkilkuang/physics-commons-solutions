#!/usr/bin/env python3
"""d=2 runs with weak evaporation (vecsim_ev.c), same settings as the pure d=2 runs in data/jobs.txt (found there by tag)."""
import re
J={}
for l in open('./data/jobs.txt'):
    if '|' in l and not l.startswith('#'): a=[x.strip() for x in l.split('|')]; J[a[1]]=a[2]
seed=700000
for e,Ls in ((5,(16,24,32,48,64,96,128,192,256)),(4,(16,32,64,128))):
    for m in (0,1):
        for L in Ls:
            for b in range(3 if L==256 else 2 if L==192 else 1):
                c=J[f'd2m{m}_L{L}_b{b}']; seed+=1; t=f'd2m{m}e{e}_L{L}_b{b}'; c=c.replace('bin4/vecsim_d2','bin4/vecev_d2').replace(f'-m {m} ',f'-m {m} -ev {e} '); c=re.sub(r'-seed \d+',f'-seed {seed}',c); c=c.replace(f'd2m{m}_L{L}_b{b}.bin',t+'.bin'); print(f'1 | {t} | {c}')
