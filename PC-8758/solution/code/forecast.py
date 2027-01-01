#!/usr/bin/env python3
"""Fisher forecast of sigma(alpha) for a set of runs. Error model (calibrated on d=5, L=32): relerr(P_n) = a/sqrt(N_units*mult/2*|n|^z), a=2.5.
Models: ln P = 2a lnL + s_n(+A_m) + c_m x^w0 + d_m x^2 + K4 (e_m x^w4) [+ f_m x^(2 w0)]; w0,w4 free (linearised around a truth)."""
import itertools,math,sys,numpy as np
def orbits(D,n2max):
    out=[]
    def rec(p,mx,left,k):
        if k==0: out.append(tuple(p)); return
        for v in range(min(mx,int(math.isqrt(left))),-1,-1): rec(p+[v],v,left-v*v,k-1)
    rec([],99,n2max,D); return [o for o in out if any(o)]
def mult(o):
    D=len(o); c={}; 
    for v in o: c[v]=c.get(v,0)+1
    m=math.factorial(D)
    for v in c.values(): m//=math.factorial(v)
    return m*2**sum(1 for v in o if v)
def forecast(D,runs,kmax,n2max,truth,extra=True,share=True,a=2.5,floor=2e-4):
    al,w0,w4,c,d,e=truth; z=2-al; orb=orbits(D,n2max); ms=sorted({r[0] for r in runs}); rows=[]
    for m,L,N in runs:
        for o in orb:
            n2=sum(v*v for v in o); x=2*math.pi*math.sqrt(n2)/L
            if x<=kmax: rows.append((m,L,o,x,sum(v**4 for v in o)/n2**2-3/(D+2),math.hypot(a/math.sqrt(N*mult(o)/2*n2**(z/2)),floor)))
    cnt={}
    for r in rows: cnt.setdefault((r[2] if share else (r[0],r[2])),set()).add((r[0],r[1]) if share else r[1])
    rows=[r for r in rows if len(cnt[r[2] if share else (r[0],r[2])])>=2]; ob=sorted({r[2] if share else (r[0],r[2]) for r in rows}); oi={o:i for i,o in enumerate(ob)}
    nm=len(ms); np_=3+len(ob)+(nm-1)*share+nm*(3+(1 if extra else 0)); J=np.zeros((len(rows),np_))
    for i,(m,L,o,x,k4,er) in enumerate(rows):
        q=ms.index(m); J[i,0]=2*math.log(L); J[i,1]=c[m]*x**w0*math.log(x); J[i,2]=e[m]*k4*x**w4*math.log(x); J[i,3+oi[o if share else (m,o)]]=1; p=3+len(ob)
        if share:
            if q: J[i,p+q-1]=1
            p+=nm-1
        J[i,p+q]=x**w0; p+=nm; J[i,p+q]=k4*x**w4; p+=nm; J[i,p+q]=x**2; p+=nm
        if extra: J[i,p+q]=x**(2*w0)
        J[i]/=er
    F=J.T@J; ev,U=np.linalg.eigh(F); ok=ev>ev.max()*1e-13; v=U[0]; return math.sqrt(((v[ok]**2)/ev[ok]).sum()),len(rows)
if __name__=='__main__':
    D=5; T=(0.215,1.45,1.8,{0:0.9,1:0.5},{0:0,1:0},{0:0.7,1:0.7})
    base=[(m,L,N) for m in (0,1) for L,N in ((8,6e4),(12,2e4),(16,1.6e4),(24,8e3),(32,3600))]
    cost={(1,48):1.4,(0,48):0.9,(1,64):13,(0,64):8,(1,96):327,(0,96):180,(1,128):2500,(0,128):1400,(1,32):0.15,(0,32):0.1,(1,24):0.03,(0,24):0.02}
    def h(m,L,hours): return (m,L,hours*3600/cost[(m,L)])
    S={'base':[], '+48 1h each':[h(0,48,1),h(1,48,1)], '+48,64 (1h,2h each)':[h(0,48,1),h(1,48,1),h(0,64,2),h(1,64,2)], '+64 (3h each)':[h(0,64,3),h(1,64,3)],
       '+48 1h,64 1h,96 1h each':[h(0,48,1),h(1,48,1),h(0,64,1),h(1,64,1),h(0,96,1),h(1,96,1)], '+48 .5,64 .5,96 2h each':[h(0,48,.5),h(1,48,.5),h(0,64,.5),h(1,64,.5),h(0,96,2),h(1,96,2)],
       '+48 1,64 1 each, 96 m0 2h':[h(0,48,1),h(1,48,1),h(0,64,1),h(1,64,1),h(0,96,2)], '+48 1,64 1 each, 96 m1 2h':[h(0,48,1),h(1,48,1),h(0,64,1),h(1,64,1),h(1,96,2)],'+24,32 .5h, 48 1h, 64 1.5h each':[h(m,L,t) for m in (0,1) for L,t in ((24,.25),(32,.25),(48,1),(64,1.5))]}
    print('sigma(alpha) forecast d=5; columns: kmax=0.6,0.8,1.0 without / with the extra x^(2w0) term')
    for k,r in S.items(): print(k.ljust(36),' '.join('%.4f/%.4f'%(forecast(D,base+r,km,16,T,False)[0],forecast(D,base+r,km,16,T,True)[0]) for km in (0.6,0.8,1.0)))
