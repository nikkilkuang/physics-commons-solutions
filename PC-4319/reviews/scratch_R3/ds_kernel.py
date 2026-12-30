# Prop 4.3 on the static patch f=1-r^2 : regular at r=0 (smooth on ball) and at the horizon r=1 ; all l ; rectangular collocation in r^2?  use Cartesian-type regularity: A..G ~ r^{l-2}*even etc.
import sympy as sp, numpy as np
from numpy.polynomial import chebyshev as Ch
from sds_linear import build, r, m
f=1-r**2
for l in range(0,7):
    co,un=build(l,f=f); nu_=len(un)
    # regular tensors at the origin: components in modes behave as r^{p}*(smooth in r^2), p=max(l-2,0)... use ansatz u=r^{p_i} w_i(x), x=r^2, with the lowest possible power
    pmin={0:0,1:1}.get(l,l-2)
    ps=[]
    for i in range(nu_):
        if nu_>=4 and i==2: ps.append(pmin+1)   # I ~ r * component
        else: ps.append(pmin)
    for N in (16,24,32,48):
     ne=4*(N+1); y=np.cos(np.pi*(np.arange(ne)+.5)/ne); x=(y+1)/2; R=np.sqrt(x); n=N+1
     T0=np.zeros((ne,n));T1=T0.copy();T2=T0.copy()
     for j in range(n):
         c=np.zeros(n);c[j]=1; T0[:,j]=Ch.chebval(y,c)
         if j>0:T1[:,j]=2*Ch.chebval(y,Ch.chebder(c))
         if j>1:T2[:,j]=4*Ch.chebval(y,Ch.chebder(c,2))
     big=[]
     for e in range(nu_):
         blk=[]
         for i in range(nu_):
             p=ps[i]; c2,c1,c0=[np.broadcast_to(np.asarray(g_(R,0.0),float),R.shape) for g_ in co[e][i]]
             # u=r^p w(x): u'=p r^(p-1) w+2 r^(p+1) w_x ; u''=p(p-1) r^(p-2) w+(4p+2) r^p w_x+4 r^(p+2) w_xx
             q=c0*R**p+c1*p*R**(p-1.)+c2*p*(p-1)*R**(p-2.); q1=c1*2*R**(p+1)+c2*(4*p+2)*R**p; q2=c2*4*R**(p+2)
             fac=R**(2.-pmin)*(1/R if (nu_>=4 and e==2) else 1)*(1-R**2)
             blk.append((fac*q)[:,None]*T0+(fac*q1)[:,None]*T1+(fac*q2)[:,None]*T2)
         big.append(np.concatenate(blk,1))
     M=np.concatenate(big,0)/np.sqrt(ne)
     S=np.tile(1/(1.+np.arange(n))**2,nu_)
     s=np.linalg.svd(M*S[None],compute_uv=False)
     print('de Sitter l=%d N=%d: smallest singular values %s'%(l,N,' '.join('%.2e'%v for v in s[-3:][::-1])))
