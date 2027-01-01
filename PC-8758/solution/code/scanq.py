#!/usr/bin/env python3
"""Scan of the quadratic-cost polymer (dpq): kap, noise type, scale. For each parameter set runs L=8,12?,16 and prints the anisotropy ratios and effective exponents.
usage: scanq.py D tag nproc secs8 secs16 'kap,nt,nn;kap,nt,nn;...'"""
import subprocess,sys,time,os,numpy as np
sys.path.insert(0,'./src'); from rd import read
W='./'; D=int(sys.argv[1]); np_=int(sys.argv[2]); n8,n16=int(sys.argv[3]),int(sys.argv[4]); S=[tuple(int(y) for y in x.split(',')) for x in sys.argv[5].split(';')]; Ls=[int(x) for x in (sys.argv[6].split(',') if len(sys.argv)>6 else ('8','16'))]
jobs=[]
for k,t,n,sm in S:
    for L in Ls:
        fn=f'{W}data/scan{D}/q{k}_{t}_{n}_{sm}_L{L}.bin'; b=int(3*L**1.78); nm={Ls[0]:n8}.get(L,n16); ev=max(1,int(0.5*L**1.78)); jobs.append((f'{W}bin3/dpq_d{D} {L} {k} {t} {n} {b} {nm} {ev} {k*1000+t*100+n+L} {fn} 2 8 {sm}',fn))
run=[]; q=jobs[:]
while q or run:
    run=[p for p in run if p.poll() is None]
    while q and len(run)<np_: run.append(subprocess.Popen(q.pop(0)[0].split(),stderr=subprocess.DEVNULL))
    time.sleep(0.05)
z=lambda *n:'P'+'.'.join(map(str,list(n)+[0]*(D-len(n))))
def me(a,c,k,n=12): x=a[:,0,c.index(k)]; m=len(x)//n*n; b=x[:m].reshape(n,-1).mean(1); return x.mean(),b.std(ddof=1)/np.sqrt(n)
for k,t,n,sm in S:
    R={}
    for L in Ls:
        d,c,a=read(f'{W}data/scan{D}/q{k}_{t}_{n}_{sm}_L{L}.bin'); R[L]=(c,a)
    s=f'kap={k:2d} noise={t} N={n:3d} sm={sm} '
    for L in Ls:
        c,a=R[L]; x=me(a,c,z(2)),me(a,c,z(1,1,1,1)); y=me(a,c,z(2,1)),me(a,c,z(1,1,1,1,1)) if D>=5 else (1,0); w=me(a,c,'w2'); s+=f'| L={L} w2={w[0]:.2f} P(2)/P(1111)={x[0][0]/x[1][0]:.3f}({x[0][0]/x[1][0]*np.hypot(x[0][1]/x[0][0],x[1][1]/x[1][0]):.3f}) P(21)/P(1^5)={y[0][0]/y[1][0]:.3f} '
    a_,b_=Ls[0],Ls[-1]; s+='| 2a_eff '
    for nm,o in (('111',z(1,1,1)),('1111',z(1,1,1,1)),('21',z(2,1)),('211',z(2,1,1)),('2111',z(2,1,1,1)),('22',z(2,2))):
        x,y=me(R[a_][1],R[a_][0],o),me(R[b_][1],R[b_][0],o); s+=f'{nm}:{np.log(y[0]/x[0])/np.log(b_/a_):.3f}({np.hypot(x[1]/x[0],y[1]/y[0])/np.log(b_/a_):.3f}) '
    print(s,flush=True)
