#!/usr/bin/env python3
"""like-for-like comparison of the plain integer code (naive_p) with the production data at L=8: w2, w3, w4, P(1,0,..), velocity. usage: check_plain.py run|show"""
import subprocess,sys,re,os,numpy as np
W='./'; J=[(4,0),(4,1),(5,0),(5,1)]; NM={4:6000,5:900}; NS=3
if sys.argv[1]=='run':
    P=[]
    for D,m in J:
        for s in range(NS): P.append((D,m,s))
    run=[]
    while P or run:
        run=[p for p in run if p.poll() is None]
        while P and len(run)<6: D,m,s=P.pop(0); Lz=8**(2-1/D); run.append(subprocess.Popen(f'{W}bin2/naive_p {D} {m} 8 0 {int(5*Lz)} {NM[D]} {int(Lz)} {4000+100*D+10*m+s} 4 > {W}data/check/plain_d{D}m{m}_{s}.txt',shell=True))
        import time; time.sleep(.05)
for D,m in J:
    R=[]
    for s in range(NS):
        t=open(f'{W}data/check/plain_d{D}m{m}_{s}.txt').read(); g=lambda k:float(re.search(rf'\b{k}=(-?[\d.]+)',t).group(1)); R.append([g('w2'),g('w3'),g('w4'),g('P1'),g('v')])
    R=np.array(R); a=R.mean(0); ea=R.std(0,ddof=1)/np.sqrt(NS)
    if os.path.exists(f'{W}data/red/d{D}m{m}_L8.npz'): z=np.load(f'{W}data/red/d{D}m{m}_L8.npz'); c=[str(x) for x in z['cols']]; B=z['B'];w=z['W']
    else: sys.path.insert(0,W+'src'); from ana import load; _,c,B,w,_i=load(f'{W}data/check/packed_d{D}m{m}_L8*.bin')
    mu=(B*w[:,None]).sum(0)/w.sum(); n=len(w); e=np.sqrt(((w[:,None]*(B-mu))**2).sum(0)*n/(n-1))/w.sum(); ix=[c.index(q) for q in ('w2','w3','w4','P'+'.'.join(['1']+['0']*(D-1)))]; v=np.loadtxt(f'{W}data/v/d{D}m{m}.txt') if os.path.exists(f'{W}data/v/d{D}m{m}.txt') else None
    s=' '.join(f'{q}: plain {a[i]:.5f}({ea[i]:.5f}) packed {mu[j]:.5f}({e[j]:.5f}) [{(a[i]-mu[j])/np.hypot(ea[i],e[j]):+.1f}]' for i,(q,j) in enumerate(zip(('w2','w3','w4','P1'),ix)))
    if v is not None and v[0][0]==8: s+=f' v: plain {a[4]:.6f}({ea[4]:.6f}) packed {v[0][1]:.6f}({v[0][2]:.6f})'
    print(f'd={D} m={m} L=8 '+s)
