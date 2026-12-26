#!/usr/bin/env python3
"""Theorem 1' (sharper form) on exact metrics.  delta = p' c' N,  N = sqrt(-g_tt) at the corner of a semi-infinite and a finite axis rod.
1. Chen-Teo black lens (arXiv:0808.0587), rods m_2|H|(n,1)|m_1:  N^2=(1-b)/(1+b) at the corner; Range I is 0<a<N; and
       (1-c)(N+a)(m-n-N) = c(2N^2-a^2(1+N^2)) + a^2(1-N^2) > 0,   so  m > n+N > n+a          (sympy, exact)
       (b') is an equality: R_-R_+ (m-N) = 8M/(3 pi), with 1/c_+=m                                 (sympy, exact)
2. balanced ring with two spins (hep-th/0612005):  N=(1+nu-lambda)/(1+nu+lambda) at the centre, R_-R_+(1-N)=8M/(3 pi)    (sympy, exact)
3. static example of Remark 6 (rods m_2|m_1|H|m_2|m_1):  (b') is an equality with delta_-=z_21/z_41, delta_+=z_43/z_41   (sympy, exact)
4. Chen-Teo metric numerically (60 digits): N, R_-, R_+, c_+ read off from the metric satisfy  c_+ 8M/(3 pi) = (1-c_+ N) R_-R_+ ."""
import sympy as sp, mpmath as mp
from check_exact_metrics import CT
bad=0
def ok(name,cond):
    global bad
    bad+=not cond; print('  ',name,':',bool(cond))
print('1. Chen-Teo')
a,b,c,x,y,N=sp.symbols('a b c x y N',positive=True)
H=lambda x,y:4*(1-b)*(1-c)*(1+b*x)*((1-b)*(1-c)-a*a*((1+b*x)*(1+c*y)+(b-c)*(1+y)))+a*a*(b-c)*(1+x)*(1+y)*((1+b)*(1+y)*((1-a*a)*(1-b)*c*(1+x)+2*a*a*b*(1-c))-2*b*(1-b)*(1-c)*(1-x))
N2=sp.factor(H(-1,1)/H(1,-1)); ok('-g_tt = H(y,x)/H(x,y) = (1-b)/(1+b) at x=1, y=-1',sp.simplify(N2-(1-b)/(1+b))==0)
bN=(1-N**2)/(1+N**2)                                        # b as a function of N
n=2*a*((1-b)*c+a*a*(b-c))/((1-b-a*a*(1+b))*(1-c)); m=(1-a*a)*(1-b)*N*(1+c)/((1-b-a*a*(1+b))*(1-c))          # m=(1-a^2)(1-b)^{3/2}(1+c)/([..](1+b)^{1/2}(1-c)), (1-b)^{1/2}/(1+b)^{1/2}=N
m2=(1-a*a)**2*(1-b)**3*(1+c)**2/((1-b-a*a*(1+b))**2*(1+b)*(1-c)**2); ok('m as in the paper',sp.simplify((m**2-m2).subs(b,bN))==0)
ok('Range I: 1-b-a^2(1+b) = (1+b)(N^2-a^2)',sp.simplify((1-b-a*a*(1+b)-(1+b)*(N**2-a*a)).subs(b,bN))==0)
ok('(1-c)(N+a)(m-n-N) = c(2N^2-a^2(1+N^2))+a^2(1-N^2)',sp.simplify(((1-c)*(N+a)*(m-n-N)).subs(b,bN)-(c*(2*N**2-a*a*(1+N**2))+a*a*(1-N**2)))==0)
print('   (positive for 0<a<N<1, 0<c: 2N^2-a^2(1+N^2) > 2N^2-2a^2 > 0)')
# exact pole radii: at x=-+1, y=-1/c both G(x) and G(y) vanish, so g_11=-(H(y,x)/H(x,y)) omega_1^2 there, omega_1 = 2k/H(y,x) sqrt(2b(1+b)(b-c)/((1-a^2)(1-b))) (1-c) W   (k=1)
W=lambda x,y:(1+y)*(2*(1-b-a*a*(1+b*x))**2*(1-c)-a*a*(1-a*a)*b*(1-b)*(1-x)*(1+c*x)*(1+y))
R2=lambda x:sp.factor(-4*2*b*(1+b)*(b-c)/((1-a*a)*(1-b))*(1-c)**2*W(x,-1/c)**2/(H(-1/c,x)*H(x,-1/c)))
mN=2*N*(c*(1-b)+a*a*(b-c))/((1-c)*(1-b-a*a*(1+b)))
ok('m-N = 2N[c(1-b)+a^2(b-c)]/((1-c)[1-b-a^2(1+b)])',sp.simplify((m-N-mN).subs(b,bN))==0)
ok("(b') is an equality: R_-^2R_+^2 (m-N)^2 = (8M/3pi)^2,  8M/3pi=4b(1-c)/(1-b)",sp.simplify(sp.factor(R2(-1)*R2(1)*(mN/N)**2*(1-b)/(1+b))-(4*b*(1-c)/(1-b))**2)==0)
print('2. Pomeransky-Senkov')
la,nu=sp.symbols('lambda nu',positive=True); H2=lambda x,y:1+la**2-nu**2+2*la*nu*(1-x*x)*y+2*x*la*(1-y*y*nu*nu)+x*x*y*y*nu*(1-la**2-nu**2)
Nr=(1+nu-la)/(1+nu+la); ok('-g_tt = H(y,x)/H(x,y) = N^2 at x=1, y=-1 (centre of the ring)',sp.simplify(H2(-1,1)/H2(1,-1)-Nr**2)==0)
ok('R_-R_+/(8M/3pi) (1-N) = 1',sp.simplify((1+la+nu)/(2*la)*(1-Nr)-1)==0)
print('3. static example')
z21,z32,z43=sp.symbols('z21 z32 z43',positive=True); z31,z42,z41=z21+z32,z32+z43,z21+z32+z43
cm,cp=sp.sqrt(z31*z21)/z41,sp.sqrt(z42*z43)/z41; RR=2*z32*sp.sqrt(z21*z43/(z42*z31)); N1,N4=sp.sqrt(z21/z31),sp.sqrt(z43/z42)      # -g_tt=mu_2/mu_3 at z_1 and z_4
ok('delta_- = z_21/z_41, delta_+ = z_43/z_41',sp.simplify(cm*N1-z21/z41)==0 and sp.simplify(cp*N4-z43/z41)==0)
ok('c_-c_+ 2mu^2 = (1-delta_-)(1-delta_+) R_-R_+',sp.simplify((cm*cp*2*z32)**2-((1-cm*N1)*(1-cp*N4)*RR)**2)==0)
print('4. Chen-Teo metric, numerically')
mp.mp.dps=60; e=mp.mpf(10)**(-20); worst=mp.mpf(0)
for pa in (('0.3','0.4','0.2'),('0.2','0.6','0.6'),('0.55','0.3','0.05'),('0.1','0.9','0.7'),('0','0.5','0.2'),('0.05','0.98','0.3')):
    q=CT(*pa); mu2=4*q.M/(3*mp.pi); N2=-q.gxy(1-e,-1-e)[0,0]; vp=[mp.mpf(0),q.n,mp.mpf(1)]; y0=-1-(1/q.c-1)*mp.mpf('0.37')
    g=q.gxy(1-e,y0); r=q.rz(1-e,y0)[0]; nn=sum(vp[i]*g[i,j]*vp[j] for i in range(3) for j in range(3)); cpl=mp.sqrt(q.e2nuxy(1-e,y0)*r**2/nn)
    gm=q.gxy(-1+e,-1/q.c+e*e); gp=q.gxy(1-e,-1/q.c+e*e); RRn=mp.sqrt(gm[1,1]*gp[1,1]); err=abs(cpl*2*mu2/((1-cpl*mp.sqrt(N2))*RRn)-1); worst=max(worst,err,abs(N2-(1-q.b)/(1+q.b)))
    print('   a,b,c=%s: n=%s  1/c_+=%s >= n+N=%s > n+a=%s | (b\') equality to %s'%(','.join(pa),mp.nstr(q.n,6),mp.nstr(1/cpl,8),mp.nstr(q.n+mp.sqrt(N2),8),mp.nstr(q.n+q.a,8),mp.nstr(err,2)))
    bad+=not(1/cpl>=q.n+mp.sqrt(N2)*(1-mp.mpf(10)**-15) and err<1e-15)
print('failures',bad,'worst numerical residual',mp.nstr(worst,3))
