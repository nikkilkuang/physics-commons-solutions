#!/usr/bin/env python3
"""isotropic effective exponent without a fit of the size dependence: for a pair of sizes L1->L2, alpha_eff(n) = ln[P_n(L2)/P_n(L1)]/(2 ln(L2/L1)) is averaged over the orbits of a shell k1 <= k < k2 (k at the smaller size)
 after removing the cubic part: generalised least squares a0 + a1 K4 (one line per shell, full covariance of the orbits of each run). a0 = value for K4 = 0.
 usage: aeff_iso.py D models L1:L2,... edge0,edge1,..."""
import sys,numpy as np
sys.path.insert(0,'./src'); from gls import Data
D=int(sys.argv[1]); ms=sys.argv[2].split(','); pr=[tuple(int(v) for v in p.split(':')) for p in sys.argv[3].split(',')]; ed=[float(x) for x in sys.argv[4].split(',')]
X=Data(D,ms,sorted({L for p in pr for L in p}))
def cell(m,a,b,lo,hi):
    if (m,a) not in X.sets or (m,b) not in X.sets: return None
    ia={i:j for j,i in enumerate(X.idx[(m,a)])}; ib={i:j for j,i in enumerate(X.idx[(m,b)])}; I=[i for i in ia if i in ib and lo<=2*np.pi*np.sqrt(X.n2[i])/a<hi and X.e[(m,a)][ia[i]]<.05 and X.e[(m,b)][ib[i]]<.05]
    if len(I)<2: return None
    y=np.array([X.y[(m,b)][ib[i]]-X.y[(m,a)][ia[i]] for i in I]); R=X.rho[np.ix_(I,I)]; ea=np.array([X.e[(m,a)][ia[i]] for i in I]); eb=np.array([X.e[(m,b)][ib[i]] for i in I]); C=R*(np.outer(ea,ea)+np.outer(eb,eb)); w,U=np.linalg.eigh(R); C=((U*np.maximum(w,.05))@U.T)*(np.outer(ea,ea)+np.outer(eb,eb))
    A=np.c_[np.ones(len(I)),X.K4[I]] if len(I)>2 and np.ptp(X.K4[I])>.05 else np.ones((len(I),1)); Ci=np.linalg.inv(C); V=np.linalg.inv(A.T@Ci@A); p=V@A.T@Ci@y; c=2*np.log(b/a); r=y-A@p; kk=2*np.pi*np.sqrt(X.n2[I])/a; W=Ci.sum(1); return p[0]/c,V[0,0]**.5/c,r@Ci@r,len(I)-A.shape[1],(kk*W).sum()/W.sum()
print('| model | shell k | '+' | '.join(f'{a}->{b}' for a,b in pr)+' |'); print('|---|---|'+'---|'*len(pr))
for m in ms:
    for lo,hi in zip(ed[:-1],ed[1:]):
        s=[cell(m,a,b,lo,hi) for a,b in pr]
        if any(s): print(f'| {m} | {lo:g}-{hi:g} | '+' | '.join('-' if c is None else f'{c[0]:.4f}({c[1]*1e4:.0f}) chi2 {c[2]:.0f}/{c[3]}' for c in s)+' |')
