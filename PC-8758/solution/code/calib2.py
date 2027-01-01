#!/usr/bin/env python3
"""Step K5, final combination: (1) pure models: ln P and ln tau fitted together, slow term k^q free per model in both (calib.py), posterior of (alpha, bP_m, bG_m);
 (2) ratio r = bG/bP of the slow operator from the response to evaporation (evresp2.py, bivariate posterior of bP, bG); (3) constraint bG_m = r bP_m: profile likelihood of alpha and of a common amplitude bP; test of the prediction of S1 (bP given).
 usage: calib2.py D pure-models Lmin kmax q x bPev,ebPev,bGev,ebGev,corr s1amp0,s1amp1 [ref] [options of calib.py]   (the evaporation numbers: from evresp2.py)"""
import sys,numpy as np
a=sys.argv[1:]; opts=[v for v in a if v[0]=='-' and v[1].isalpha()]; a=[v for v in a if v not in opts]; D,ms,Lm,km,q,x=a[:6]; ev=[float(v) for v in a[6].split(',')]; s1=[float(v) for v in a[7].split(',')]; ref=float(a[8]) if len(a)>8 else .3135
sys.argv=['calib.py',D,ms,Lm,km,q,x]+opts; sys.path.insert(0,'./src'); import calib as c
o=c.free(float(q)); nm=o['nm']; P=o['p']; C=o['C']; M=ms.split(','); n=len(M); J=np.zeros((1+2*n,len(P))); J[0,0]=1
for j,m in enumerate(M): J[1+j,nm.index(f'bsP[{m}]')]=1; J[1+n+j,nm.index(f'bsT[{m}]')]=1; J[1+n+j,nm.index(f'bsP[{m}]')]=.5
v=J@P; V=J@C@J.T; e=np.sqrt(np.diag(V)); o0=c.free(0); print(f"d={D} models {ms} L>={Lm} k<={km} slow exponent {q} C={x} {' '.join(opts)}: without slow term alpha = {o0['p'][0]:.4f}({np.sqrt(o0['C'][0,0]):.4f}), chi2 {o0['c2']:.1f}/{o0['nd']}; slow term free: alpha = {v[0]:.4f}({e[0]:.4f}), chi2 {o['c2']:.1f}/{o['nd']}; bP "+', '.join(f'{v[1+j]:+.3f}({e[1+j]:.3f})' for j in range(n))+'; bG '+', '.join(f'{v[1+n+j]:+.3f}({e[1+n+j]:.3f})' for j in range(n)))
E=np.array([[ev[1]**2,ev[4]*ev[1]*ev[3]],[ev[4]*ev[1]*ev[3],ev[3]**2]]); Ei=np.linalg.inv(E); r0=ev[2]/ev[0]; er=abs(r0)*np.sqrt((ev[1]/ev[0])**2+(ev[3]/ev[2])**2-2*ev[4]*ev[1]*ev[3]/ev[0]/ev[2]); print(f'  evaporation: bP {ev[0]:+.3f}({ev[1]:.3f}), bG {ev[2]:+.3f}({ev[3]:.3f}), r = {r0:+.2f}({er:.2f})')
Vi=np.linalg.inv(V); R=np.arange(-1.5,2.5001,.02)
def evc(r): # chi2 of the evaporation data for the ratio r (amplitude profiled)
    d=np.array([1,r]); y=np.array([ev[0],ev[2]]); F=d@Ei@d; b=d@Ei@y/F; u=y-b*d; return u@Ei@u
def c2(r,al=None,bp=None): # pure data with bG=r bP; alpha fixed or free, amplitudes fixed or free
    y=v.copy(); B=np.zeros((1+2*n,1+n)); B[0,0]=1
    for j in range(n): B[1+j,1+j]=1; B[1+n+j,1+j]=r
    if bp is not None: y=y-B[:,1:]@np.array(bp); B=B[:,:1]
    if al is not None: y=y-B[:,0]*al; B=B[:,1:]
    if B.shape[1]==0: return y@Vi@y,None,None
    F=B.T@Vi@B; z=np.linalg.solve(F,B.T@Vi@y); u=y-B@z; return u@Vi@u,z,np.linalg.inv(F)
t=np.array([evc(r)+c2(r)[0] for r in R]); i=t.argmin(); z=c2(R[i]); ok=R[t<t[i]+1]; A=np.arange(v[0]-.04,v[0]+.0401,.0005); w=np.array([min(evc(r)+c2(r,al=al)[0] for r in R[::2]) for al in A]); oa=A[w<w.min()+1]; o2=A[w<w.min()+3.84]
print(f'  one operator: r = {R[i]:+.2f} [{ok.min():+.2f}, {ok.max():+.2f}], chi2 of the constraint {t[i]:.1f} for {n} conditions; alpha = {A[w.argmin()]:.4f} [{oa.min():.4f}, {oa.max():.4f}], 95 % [{o2.min():.4f}, {o2.max():.4f}]; bP = '+', '.join(f'{z[1][1+j]:+.3f}({np.sqrt(z[2][1+j,1+j]):.3f})' for j in range(n)))
s=np.array([evc(r)+c2(r,bp=s1)[0] for r in R]); k=s.argmin(); u=np.array([evc(r)+c2(r,bp=[0]*n)[0] for r in R]); g=np.array([evc(r)+c2(r,al=ref)[0] for r in R]); h=np.array([evc(r)+c2(r,al=ref,bp=s1)[0] for r in R]); q0=min(evc(r)+c2(r,al=ref,bp=[0]*n)[0] for r in R)
print(f'  chi2 relative to the best fit with one operator: S1 amplitudes {s1} fixed {s.min()-t[i]:+.1f} (r = {R[k]:+.2f}); no slow term {u.min()-t[i]:+.1f}; alpha = {ref} {g.min()-t[i]:+.1f} (r = {R[g.argmin()]:+.2f}); alpha = {ref} and S1 amplitudes {h.min()-t[i]:+.1f}')
