"""Theorem 3, Lemma 7.1 and the cone conditions used in Theorem 4.   c(n,k;a)=(1/2)[Y(Y-1)-(1+2a)aK]^2-(2/3)(1+2a)(Y-1)^2 M, Y=M-aK, M=n^2, K=k(k+1)."""
import numpy as np, sympy as sp
from flint import arb,ctx
n,k,a,M,K,m,Z=sp.symbols('n k a M K m Z'); Y=M-a*K; T=1+2*a
c=sp.Rational(1,2)*(Y*(Y-1)-T*a*K)**2-sp.Rational(2,3)*T*(Y-1)**2*M
# (a) agreement of (3.2) with the operator (1.1) on Legendre polynomials
e=sp.symbols('eta')
for kk,N in ((1,2),(2,3),(3,5),(4,4)):
    G=a*(1-e**2); A=lambda q: sp.expand(sp.diff(G*sp.diff(q,e),e)); nn=N-1; Yq=lambda q: sp.expand(nn**2*q+A(q)); X=lambda q: sp.expand(Yq(Yq(q))-sp.diff(G*sp.diff(G,e,2)*sp.diff(q,e),e)-nn**2*q)
    Y1=lambda q: sp.expand(Yq(q)-q); q=sp.legendre(kk,e); L=sp.expand(X(X(q))/2-sp.Rational(2,3)*nn**2*Y1((1-sp.diff(G,e,2))*Y1(q)))
    assert sp.expand(L-c.subs({M:nn**2,K:kk*(kk+1)})*q)==0
print('(a) eigenvalue formula (3.2) from (1.1): PASS')
# (b) k=0, a=0 values and the m=1 polynomial
assert sp.expand(c.subs(K,0)-M*(M-1)**2*(3*M-4*T)/6)==0 and sp.expand(c.subs(a,0)-M*(M-1)**2*(3*M-4)/6)==0
assert sp.expand(6*c.subs(M,1)-a**2*K**2*(3*K**2*a**2-12*K*a*(1+a)+12*a**2+16*a+8))==0; print('(b) special values: PASS')
# (c) a=1/6: factorised form and brute force
Y6=Z/6; q1=(24*m-2*Z-9)*(8*m+2*Z-5)-45
A=Y6*(Y6-1)-sp.Rational(4,3)*(m**2-Y6); assert sp.expand(q1+144*(A-sp.Rational(4,3)*m*(Y6-1)))==0      # product-45 = -144 [Y(Y-1)-(2/9)K -(4/3)m(Y-1)]
mm=np.arange(1,3001,dtype=np.int64)[:,None]; kk=np.arange(0,3001,dtype=np.int64)[None,:]; ZZ=6*mm**2-kk*(kk+1); lhs=ZZ*ZZ+2*ZZ-48*mm**2; rhs=8*mm*(ZZ-6)
hit=np.argwhere((lhs==rhs)|(lhs==-rhs)); hit=[(int(i)+1,int(j)) for i,j in hit]; print('(c) a=1/6: zeros (m,k) with m<=3000,k<=3000:',hit); assert hit==[(1,0),(1,2)]
r=np.abs(np.array([[float(((Zv*Zv+2*Zv-48*mv*mv)**2-64*mv*mv*(Zv-6)**2)/2592)/mv**8 for Zv in [6*mv*mv-kv*(kv+1) for kv in range(2*mv+1)]]+[9]*(2*(200-mv)) for mv in range(2,201)])); print('    min |c|/n^8 for 2<=n<=200, k<=2n: %.5f'%r.min())
# (d) smaller roots a_k of the m=1 polynomial, cone conditions, no further zeros
ctx.prec=300
def ca(M,K,a): Y=M-a*K; t=1+2*a; return (Y*(Y-1)-t*a*K)**2/2-2*t*(Y-1)**2*M/3
for k0 in range(2,25):
    K0=k0*(k0+1); ak=(6*K0-8-2*arb(3*K0*K0-8).sqrt())/(3*arb((K0-2)**2)); th=1-ak*k0*k0; assert th>0
    # for k<=k0 n: Y>=n^2 th-a k0 n =: n^2 y.  c>=(1/2)A^2-B^2/2 with A=Y^2-Y-t(M-Y), B^2=(4/3)t M (Y-1)^2 ; if y>0:  A/Y^2 >= 1-1/Y-t(M-Y)/Y^2 >= 1-(1+t)/(n^2 y^2) , B/Y^2<= sqrt(4t/3)/(n y)
    t=1+2*ak; n0=2
    while True:
        y=th-ak*k0/n0
        if y>0 and 1-(1+t)/(n0*n0*y*y)-(4*t/3).sqrt()/(n0*y)>0: break
        n0+=1
    z=[(mv,kv) for mv in range(1,n0+1) for kv in range(0,k0*mv+1) if ca(arb(mv*mv),kv*(kv+1),ak).contains(0)]
    assert z==[(1,0),(1,k0)],(k0,z)
    if k0<6 or k0==24: print('(d) k0=%2d a=%.10f sqrt(a)k0=%.4f: bound c>0 for n>=%d, zeros with k<=k0 n below:'%(k0,float(ak),float((ak).sqrt()*k0),n0),z)
print('PASS')
