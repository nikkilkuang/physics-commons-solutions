#!/usr/bin/env python3
"""relative size of a spectral correction g f(n) k^q in the finite-size velocity shift, if the shift is (lambda/2)[<(grad h)^2>_L - <(grad h)^2>_inf] with the bulk spectrum S ~ k^-(d+2 alpha) (1 + g f k^q):
 ratio rho(q) = (2 pi)^q Z_f(s-q)/Z_1(s), s = d+2 alpha-2, Z_f(s) = analytic continuation of sum' f(n)|n|^-s, f = 1 or K4(n). Estimate only: the low modes deviate from the bulk spectrum. usage: epstein.py"""
import itertools,numpy as np
from mpmath import mp,mpf,gammainc,gamma,pi
mp.dps=20
def shells(d,N,k4):
    # sum over integer vectors by |n|^2 of 1 or of the harmonic polynomial P4 = sum n_i^4 - 3/(d+2)|n|^4, for |n|^2<=N
    r=int(N**.5); a=np.zeros((N+1,2)); a[0,0]=1 # a[m,0]=count, a[m,1]=sum of sum n_i^4
    for _ in range(d):
        b=np.zeros_like(a)
        for v in range(-r,r+1):
            q=v*v; b[q:,0]+=a[:N+1-q,0]; b[q:,1]+=a[:N+1-q,1]+v**4*a[:N+1-q,0]
        a=b
    m=np.arange(N+1); return a[:,1]-3/(d+2)*m**2*a[:,0] if k4 else a[:,0]
def Z(d,s,k4=False,N=14):
    c=shells(d,N,k4); s=mpf(s); 
    if not k4: t=-2/s-2/(d-s); s2=s; dd=mpf(d)
    else: t=mpf(0); s2=s+4; dd=mpf(d+8)
    for m in range(1,N+1):
        if c[m]!=0: x=pi*m; t+=mpf(float(c[m]))*(gammainc(s2/2,x)/x**(s2/2)+gammainc((dd-s2)/2,x)/x**((dd-s2)/2))
    return t*pi**(s2/2)/gamma(s2/2)
if __name__=='__main__':
    print('check d=3: Z(1)=',mp.nstr(Z(3,1.0),8),'(Madelung-type constant -2.8372975)'); 
    for d,a in ((2,.388),(3,.313),(4,.25),(5,.2),(6,1/6)):
        s=d+2*a-2; w=2-2*a; z0=Z(d,s); print(f'd={d}: s={s:.3f} Z(s)={mp.nstr(z0,6)}  '+' '.join(f'rho({q:.2f})={mp.nstr((2*pi)**q*Z(d,s-q)/z0,4)}' for q in (.5,1.0,w,2.0))+f'  cubic: rho4(w)={mp.nstr((2*pi)**w*Z(d,s-w,True)/z0,4)}')
