#!/usr/bin/env python3
"""more plain-code statistics for one case. usage: check_plain2.py D m nseeds nmeas nproc [seed0]"""
import subprocess,sys,re,time,numpy as np
W='./'; D,m,ns,nm,npr=map(int,sys.argv[1:6]); s0=int(sys.argv[6]) if len(sys.argv)>6 else 90000; Lz=8**(2-1/D); P=list(range(ns)); run=[]
while P or run:
    run=[p for p in run if p.poll() is None]
    while P and len(run)<npr: s=P.pop(0); run.append(subprocess.Popen(f'{W}bin2/naive_p {D} {m} 8 0 {int(5*Lz)} {nm} {int(Lz)} {s0+100*D+10*m+1000*s} 4 > {W}data/check/plainB_d{D}m{m}_{s}.txt',shell=True))
    time.sleep(.05)
R=[]
for s in range(ns):
    t=open(f'{W}data/check/plainB_d{D}m{m}_{s}.txt').read(); g=lambda k:float(re.search(rf'\b{k}=(-?[\d.]+)',t).group(1)); R.append([g('w2'),g('w3'),g('w4'),g('P1'),g('v')])
R=np.array(R); a=R.mean(0); ea=R.std(0,ddof=1)/np.sqrt(ns)
z=np.load(f'{W}data/red/d{D}m{m}_L8.npz'); c=[str(x) for x in z['cols']]; B=z['B'];w=z['W']; mu=(B*w[:,None]).sum(0)/w.sum(); n=len(w); e=np.sqrt(((w[:,None]*(B-mu))**2).sum(0)*n/(n-1))/w.sum(); ix=[c.index(q) for q in ('w2','w3','w4','P'+'.'.join(['1']+['0']*(D-1)))]
print(f'd={D} m={m} L=8 ({ns} plain runs) '+' '.join(f'{q}: plain {a[i]:.5f}({ea[i]:.5f}) packed {mu[j]:.5f}({e[j]:.5f}) [{(a[i]-mu[j])/np.hypot(ea[i],e[j]):+.1f}]' for i,(q,j) in enumerate(zip(('w2','w3','w4','P1'),ix))))
