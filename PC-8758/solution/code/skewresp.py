#!/usr/bin/env python3
"""do changes of the model that act on the isotropic k dependence of the low-mode powers also act on the skewness and kurtosis of block averages?
 For each model m and a reference model: D_P = isotropic part of ln[P_m/P_ref] at k0 minus its value at k -> 0 (fit A + c1 k^p + c2 k^2 + k^4 (prior .05) + cubic terms, all sizes, k <= kmax);
 D_S, D_K = S_q(m,L) - S_q(ref,L) at fixed q and block size. usage: skewresp.py D ref models L-list k0 kmax q:L,..."""
import sys,numpy as np
sys.path.insert(0,'./src'); from gls import read; from skewq import skq
D=int(sys.argv[1]); ref=sys.argv[2]; ms=sys.argv[3].split(','); Ls=[int(x) for x in sys.argv[4].split(',')]; k0=float(sys.argv[5]); km=float(sys.argv[6]); qL=[tuple(int(v) for v in a.split(':')) for a in sys.argv[7].split(',')]
def lnp(m,L):
    r=read(D,m,L)
    if r is None: return None
    o,B,W=r; mu=(B*W[:,None]).sum(0)/W.sum(); n=len(W); z=(W[:,None]*(B/mu-1)); C=(z.T@z)*n/(n-1)/W.sum()**2; return o,np.log(mu),C
def DP(m,p):
    ys=[];As=[];Cs=[]
    for L in Ls:
        a,b=lnp(m,L),lnp(ref,L)
        if a is None or b is None: continue
        I=[i for i,o in enumerate(a[0]) if o in b[0] and 2*np.pi*np.sqrt(sum(v*v for v in o))/L<=km]; J=[b[0].index(a[0][i]) for i in I]
        O=[a[0][i] for i in I]; n2=np.array([sum(v*v for v in o) for o in O],float); k=2*np.pi*np.sqrt(n2)/L; K4=np.array([sum(v**4 for v in o) for o in O])/n2**2-3/(D+2)
        C=a[2][np.ix_(I,I)]+b[2][np.ix_(J,J)]; s=np.sqrt(np.diag(C)); C=.9*C+.1*np.diag(s**2); ys.append(a[1][I]-b[1][J]); As.append(np.c_[np.ones(len(k)),k**p,k**2,k**4,K4*k**1.6,K4*k**4]); Cs.append(C)
    pr=np.diag([0,1/.5**2,0,1/.05**2,0,1/.3**2]); N=pr.astype(float); b=np.zeros(6); c2=0
    for y,A,C in zip(ys,As,Cs): Ci=np.linalg.inv(C); N=N+A.T@Ci@A; b+=A.T@Ci@y
    V=np.linalg.inv(N); q=V@b
    for y,A,C in zip(ys,As,Cs): c2+=(y-A@q)@np.linalg.solve(C,y-A@q)
    g=np.array([0,k0**p,k0**2,k0**4,0,0]); return g@q,np.sqrt(g@V@g),c2+q@pr@q,sum(len(y) for y in ys)-4,q,np.sqrt(np.diag(V))
print(f'd={D}, reference m={ref}, D_P at k={k0} (k<={km}), slow power k^1 next to k^2; D_S and D_K at q:L'); print('| model | A = ln amplitude ratio | D_P | chi2 | c(k^1) | '+' | '.join(f'D_S {q}:{L} | D_K {q}:{L}' for q,L in qL)+' |')
for m in ms:
    try: v,e,c2,nf,q,eq=DP(m,1.0)
    except Exception as ex: print(m,'-',ex); continue
    s=[]
    for a,L in qL:
        x,y=skq(D,m,L,a),skq(D,ref,L,a); s.append(f'{x[0]-y[0]:+.4f}({np.hypot(x[1],y[1]):.4f}) | {x[2]-y[2]:+.4f}({np.hypot(x[3],y[3]):.4f})' if x and y else '- | -')
    print(f'| {m} | {q[0]:+.3f}({eq[0]:.3f}) | {v:+.4f}({e:.4f}) | {c2:.0f}/{nf} | {q[1]:+.2f}({eq[1]:.2f}) | '+' | '.join(s)+' |')
