#!/usr/bin/env python3
"""alpha from the finite-size growth velocity: v_m(L) = v_m + a_m L^-(2-2al) [1 + b_m k1^w + c_m k1^(2w) + s_m k1^q], k1 = 2 pi/L, w = 2-2 al, al common to the models; flat v, a, b; Gaussian priors on c (default .1) and s (optional).
 usage: vjoint.py D models Lmin,.. [Lmax]   prints pure power, +b, +b+c, +b+slow; also sets alpha=1/D and gives chi2"""
import sys,numpy as np
from scipy.optimize import least_squares
D=int(sys.argv[1]); ms=sys.argv[2].split(','); LM=[int(x) for x in sys.argv[3].split(',')]; Lx=int(sys.argv[4]) if len(sys.argv)>4 else 10**9
T={m:np.atleast_2d(np.loadtxt(f'./data/v/d{D}m{m}.txt'))[:,:3] for m in ms}
def lin(al,S,terms,pr):
    """for fixed al everything else is linear: returns chi2 (incl. priors), parameters"""
    c2=0; P=[]
    w=2-2*al
    for m in ms:
        L,y,e=S[m].T; k=2*np.pi/L; A=[np.ones_like(L),L**-w]; pp=[0,0]
        for t,s in zip(terms,pr): A.append(L**-w*k**({'b':w,'c':2*w}[t] if t in 'bc' else float(t[1:]))); pp.append(s)
        A=np.array(A).T; # amplitude products a*b are fitted; prior on b enters through the approximate a
        a0=np.linalg.lstsq(A[:,:2]/e[:,None],y/e,rcond=None)[0][1]; R=np.diag([1/(s*abs(a0)) if s>0 else 0. for s in pp]); X=np.vstack([A/e[:,None],R]); z=np.concatenate([y/e,np.zeros(len(pp))]); p,*_=np.linalg.lstsq(X,z,rcond=None); c2+=((X@p-z)**2).sum(); P.append((p[0],p[1],*(p[2:]/p[1])))
    return c2,P
def fit(S,terms,pr):
    g=np.linspace(-.1,.45,1101); c=np.array([lin(a,S,terms,pr)[0] for a in g]); i=int(c.argmin()); 
    if i in (0,len(g)-1): return None
    q=np.polyfit(g[i-3:i+4],c[i-3:i+4],2) if 3<=i<len(g)-3 else np.polyfit(g[i-1:i+2],c[i-1:i+2],2); a=-q[1]/2/q[0]; ok=g[c<c[i]+1]; return a,(ok.max()-ok.min())/2,c[i],lin(a,S,terms,pr)[1]
for Lm in LM:
    S={m:T[m][(T[m][:,0]>=Lm)&(T[m][:,0]<=Lx)] for m in ms}; n=sum(len(s) for s in S.values()); print(f'd={D} models {ms} L>={Lm}, {n} values')
    for lab,t,pr in (('pure power',[],[]),('b (flat)',['b'],[0]),('b flat, c prior .1',['b','c'],[0,.1]),('b, slow k^1 prior .3',['b','s1.0'],[0,.3]),('b, c .1, slow k^1 .3',['b','c','s1.0'],[0,.1,.3]),('slow k^1 only (flat)',['s1.0'],[0]),('slow k^.5 only (flat)',['s0.5'],[0])):
        nf=1+len(ms)*(2+sum(1 for x in pr if x==0)); 
        if n<nf: continue
        r=fit(S,t,pr); c0=lin(1/D,S,t,pr)[0]
        if r is None: print(f'   {lab:24s} no minimum'); continue
        a,e,c,P=r; print(f'   {lab:24s} alpha={a:.4f}({e:.4f}) chi2/ndf={c:.1f}/{n-nf}  chi2(alpha=1/d)={c0:.1f}  '+' '.join(f'[{m}] '+' '.join(f'{x}={v:+.3f}' for x,v in zip(t,p[2:])) for m,p in zip(ms,P)))
print('exponent scan of the leading correction (flat amplitude per model), alpha free; second column: with a second-order term k1^(2q) (prior .1)')
for Lm in LM[:2]:
    S={m:T[m][(T[m][:,0]>=Lm)&(T[m][:,0]<=Lx)] for m in ms}; n=sum(len(s) for s in S.values())
    for q in (.5,.75,1.0,1.25,1.5,1.75,2.0,2.5,3.0,3.5):
        r=fit(S,[f's{q}'],[0]); r2=fit(S,[f's{q}',f's{2*q}'],[0,.1]); f=lambda r:'no minimum' if r is None else f'alpha={r[0]:.4f}({r[1]:.4f}) chi2={r[2]:.1f} amplitudes '+' '.join(f'{p[2]:+.3f}' for p in r[3]); print(f'   L>={Lm} q={q:.2f}: {f(r):62s} | {f(r2)}   (ndf {n-1-3*len(ms)})')
