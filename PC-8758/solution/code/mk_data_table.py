#!/usr/bin/env python3
"""markdown table of the production data of dimension D: size, model, runs x replicas, total length in units of L^z (z=2-1/d), measured powers with relative errors. usage: mk_data_table.py D [models]"""
import sys,re,os,glob,numpy as np
D=int(sys.argv[1]); ms=(sys.argv[2] if len(sys.argv)>2 else '1,0').split(','); jobs=open('./data/jobs.txt').read()
def orb(*a): return 'P'+'.'.join(map(str,list(a)+[0]*(D-len(a))))
print('| L | model | files | replicas | sites per block | total length / L^z | w^2 | P(1,0,..) rel. error | P(2,1,1,0..) | rel. error |'); print('|---|---|---|---|---|---|---|---|---|---|')
for L in (8,12,16,24,32,48,64,96,128,192):
    for m in ms:
        p=f'./data/red/d{D}m{m}_L{L}.npz'
        if not os.path.exists(p): continue
        z=np.load(p); c=[str(x) for x in z['cols']]; B=z['B']; W=z['W']; mu=(B*W[:,None]).sum(0)/W.sum(); n=len(W); e=np.sqrt(((W[:,None]*(B-mu))**2).sum(0)*n/(n-1))/W.sum(); f=str(z['files'][0]); q=re.search(rf'-M (\d+) .*-every (\d+) .*{re.escape(f)}',jobs); q2=re.search(rf'-every (\d+) .*{re.escape(f)}',jobs); M=int(q.group(1)) if q else None; ev=int((q or q2).group(2 if q else 1)) if (q or q2) else 0
        i=c.index(orb(1)); j=c.index(orb(2,1,1)) if orb(2,1,1) in c else None; tot=float((z['records']*z['replicas']).sum())*ev/L**(2-1/D)
        print(f"| {L} | m={m} | {len(z['files'])} | {int(z['replicas'].sum())} | {(L//M)**D if M else '?'} | {tot:.0f} | {mu[c.index('w2')]:.5f}({e[c.index('w2')]:.5f}) | {100*e[i]/mu[i]:.2f} % | "+(f"{mu[j]:.5e} | {100*e[j]/mu[j]:.2f} % |" if j is not None else '- | - |'))
