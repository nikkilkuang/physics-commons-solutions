"""Q in (1.4) is a Lame potential of index 3/2, and the constants alpha, kappa_* of Section 7 in closed form (solution.md, (1.5), (7.1)-(7.3)).
(i)   symbolic: E*Q = 4-4q-3lam-E/4 + (15/4)(1+q)^2 x^2/p0, in Q(z,x);
(ii)  numerical, 30 digits: the mean of Q over its real period pi/alpha on the line Im(theta)=const (trapezoidal rule, x=sn(theta/sqrt(E)|m=-q))
      equals Rbar=[4-4q-3lam-E/4+(15/4)(1+q-2 E(m)/K(m))]/E ;
(iii) numerical, double precision: (gamma_l+1/2-alpha(l+1/2)-Rbar/(2 alpha (l+1/2)))*(l+1/2)^3 stays bounded;
(iv)  numerical, 40 digits: the Fourier form (7.1) of Q at four points d."""
from check_matching import gammas   # first: this import limits the number of BLAS threads to 1
import sympy as sp, mpmath as mp, numpy as np
x,z=sp.symbols('x z'); lam=3*(1-z)/(3+z); q=lam*z/3; E=z-lam; p0=(1-x**2)*(1+q*x**2); B=1+z*x**2
V=4-4*q-2*lam+2*q*x**2+4*(1+q)**2*x**2/p0; Pp2=sp.diff(p0,x)**2/(4*p0*E)          # P'^2, P=log(p0)/2, '=d/dtheta=sqrt(p0/E) d/dx
Q=V/E-Pp2/4-lam*B/E-sp.Rational(1,4)
print('(i) identity (1.5):',sp.simplify(E*Q-(4-4*q-3*lam-E/4+sp.Rational(15,4)*(1+q)**2*x**2/p0))==0)
mp.mp.dps=40; Qn=sp.lambdify((x,z),sp.together(Q),'mpmath')
for zz in ('0.5','0.6968275698883117628','1.3','1.6421035661491642872','2.6'):
    zz=mp.mpf(zz); l=3*(1-zz)/(3+zz); qq=l*zz/3; e=zz-l; K=mp.ellipk(-qq); al=mp.pi/(2*mp.sqrt(e)*K)
    R=(4-4*qq-3*l-e/4+mp.mpf(15)/4*(1+qq-2*mp.ellipe(-qq)/K))/e
    N=240; h=2*K/N; m=sum(Qn(mp.ellipfun('sn',k*h+mp.mpc(0,'0.6'),m=-qq),zz) for k in range(N))/N
    G=gammas(float(zz),140)[:44]; L=np.arange(2,2+len(G)); err=(G+.5-float(al)*(L+.5)-float(R/(2*al))/(L+.5))*(L+.5)**3
    nome=mp.exp(-mp.pi*mp.ellipk(1+qq)/K) if qq<0 else -mp.exp(-mp.pi*mp.ellipk(1/(1+qq))/mp.sqrt(1+qq)/K); ck=[k*nome**k/(1-nome**k) for k in range(1,70)]
    fo=lambda d: R+mp.mpf(15)/4*al**2/mp.sin(al*d)**2-30*al**2*sum(a*mp.cos(2*(k+1)*al*d) for k,a in enumerate(ck))
    ef=max(abs(Qn(mp.ellipfun('sn',K-d/mp.sqrt(e),m=-qq),zz)-fo(d)) for d in (mp.mpf(t)*mp.pi/al for t in ('0.03','0.21','0.5','0.77')))
    print('(ii) z=%s alpha=%s kappa_*=%s |mean-closed form|=%.1e   (iv) |Q-(7.1)|<=%.1e   (iii) l=5,15,30,45: %s'%(mp.nstr(zz,8),mp.nstr(al,20),mp.nstr(2*R/al,20),abs(m-R),ef,' '.join('%.4f'%err[i-2] for i in (5,15,30,45))))
