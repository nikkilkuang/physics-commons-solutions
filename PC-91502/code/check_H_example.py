# Example showing that hypothesis (H) of Section 7 is not automatic for d=3, lambda>1:
# common zero of G_2(s) and K_3^-(s).  Newton iteration with 40 digits, then values of b_n, mu_n (non-resonance) are printed.
import mpmath as mp
mp.mp.dps=40
d,p,N=3,1,2
b=lambda n,s: mp.sqrt(mp.pi/(2*s))*mp.besselj(n+mp.mpf(1)/2,s)
dn=lambda n,s: n-s*b(n+1,s)/b(n,s)
mu=lambda n,s,l: n+p+l*dn(n,s)
def f(s,l):
    eta=l-1
    G=l*s**2-eta*l*dn(0,s)*dn(N,s)                       # mu_N G_N / (s^(..) F)
    K=l*s**2-eta*(l*dn(1,s)*dn(N+1,s)+N+1+p)             # mu_{N+1} K_{N+1}^- / (s^(..) X)
    return G,K
s,l=mp.findroot(f,(mp.mpf('6.6267'),mp.mpf('1.5037')))
print('s =',mp.nstr(s,15),' lambda =',mp.nstr(l,15),' residual',[mp.nstr(x,3) for x in f(s,l)])
print('min |b_n|/scale, min |mu_n| for n<=40:',mp.nstr(min(abs(b(n,s))*mp.fac2(2*n+1)/s**n for n in range(41)),5),mp.nstr(min(abs(mu(n,s,l)) for n in range(41)),5))
print('mu_1(s) =',mp.nstr(mu(1,s,l),8),'(negative: an inner or outer radius with C=-M<-s^d)')
# Partners of this radius: every radius with the same (A,C) is a positive root of the polynomial (2.3); compare C(root) with C.
F=1/mu(0,s,l); X=3*s/mu(1,s,l); A=s*(F-1); C=s**2*(X-s)
roots=[r for r in mp.polyroots([l**2,l**2*A,0,l**2*C-(1+2*l)*A,l**2*A*C,0,2*(1-l)*A*C],maxsteps=500,extraprec=500) if abs(mp.im(r))<mp.mpf(10)**-25 and mp.re(r)>0]
for r in roots:
    r=mp.re(r); Xr=3*r/mu(1,r,l); print('positive root %s: C(root)-C = %s'%(mp.nstr(r,10),mp.nstr(r**2*(Xr-r)-C,6)))
print('A =',mp.nstr(A,10),' C =',mp.nstr(C,10),' s^3+C =',mp.nstr(s**3+C,8))
