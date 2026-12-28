"""Theorem A with a general complex amplitude eps: the resonant mode is a combination of its two parities, so the metric has no reflection symmetry.
Collocation on the whole interval -1<x<1 (a,b,c polynomials, h=(1-x^2)*polynomial), no parity and no condition at the equator or at the poles.
case N: near-horizon base, step n0;  case K: Kerr-(A)dS base, step 1.  The amplitude is fixed by b(x=1)=b1, b(x=-1)=b2 at order n0.
Printed: border residuals (Fredholm conditions, must vanish), conicity |c-2a| at both poles (not imposed), asymmetry under x->-x, and the
residual of the four-dimensional Einstein equation of the partial sums.   usage: nonsymmetric.py key case M K bits b1 b2"""
import sys, time
from conformal_series import *
from kerr_deformation import KSeries
from check_metric import residual
class Full(KSeries):
    te=staticmethod(lambda j:j); to=staticmethod(lambda j:j)
    def nodes(S): p=cheb_nodes(S.M//2); return p+[-x for x in p]
    def resonant2(S,k,b1,b2,src=True):
        """matrix(n) u + tau1 g1 + tau2 g2 = source, b(1)=b1, b(-1)=b2 (two-dimensional kernel at resonance)"""
        M=S.M; L=4*M; A=S.matrix(arb(S.n0*k)); G=arb_mat(L+2,L+2); r=arb_mat(L+2,1); N=S.source(k) if src else None
        for i in range(L):
            for j in range(L): G[i,j]=mid(A[i,j])
            G[i,L]=arb((i*7919+13)%101)/101; G[i,L+1]=arb((i*104729+57)%103)/103
            if src: r[i,0]=N[i,0]
        for j in range(M): G[L,M+j]=1; G[L+1,M+j]=(-1)**j
        r[L,0]=b1; r[L+1,0]=b2; s=G.solve(r); S.push(s); return max(float(abs(s[L,0])),float(abs(s[L+1,0])))
if __name__=='__main__':
    key,case=sys.argv[1:3]; M,K,bits=map(int,sys.argv[3:6]); b1,b2=arb(sys.argv[6]),arb(sys.argv[7]); z0,l,n0=RES[key]; ctx.prec=bits; t=time.time()
    z=find_resonance(arb(z0),l,n0,max(M,48),bits); S=Full(z,n0 if case=='N' else 1,M,K); taus=[]
    if case=='N': taus.append(S.resonant2(1,b1,b2,False))
    else: taus.append(S.seed())
    for k in range(2,K+1):
        if case=='K' and k==n0: taus.append(S.resonant2(k,b1,b2))
        else: S.step(k)
    f=lambda q: float(abs(q)); con=[max(f(S.value(k,x,'c')-2*S.value(k,x,'a')) for x in (1,-1)) for k in range(1,K+1)]
    size=[max(f(u) for q in 'abch' for u in S.v[q][k-1]) for k in range(1,K+1)]; asy=[f(S.value(k,'0.6','a')-S.value(k,'-0.6','a')) for k in range(1,K+1)]
    print('z_{%s} case %s, b(1)=%s, b(-1)=%s at order n0: border/seed residuals %s  (%.0fs)'%(key,case,sys.argv[6],sys.argv[7],' '.join('%.0e'%q for q in taus),time.time()-t),flush=True)
    print('   max over k of |c-2a|/size at the poles: %.1e'%max(c/m for c,m in zip(con,size))); print('   |a_k(0.6)-a_k(-0.6)|, k=1..6:',' '.join('%.1e'%q for q in asy[:6]))
    print('   size^(1/k):',' '.join('%.3f'%(q**(1/k)) for k,q in enumerate(size,1)))
    for tt in ('0.05','0.1')+(('-0.05','-0.1') if S.n0%2 else ()):          # r<0: the other side of the horizon (for n0 even, case N, the metric at -r is that at r)
        for x in ('-0.77','0.0','0.4'): print('   %s=%s x=%s 4D residual'%('t' if case=='N' else 'r',tt,x),' '.join('K=%d: %.1e'%(q,residual(S,q,arb(tt),x)) for q in (1,2,4,8,K)),flush=True)
