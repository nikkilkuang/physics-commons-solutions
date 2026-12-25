"""Exact check (rational arithmetic, random points and random polynomials) of
 (L)  rho^3 E'[g_s](rho W) = (1/2) X^2 W - (2/3)(Y-1) d_t( Ft T d_t (Y-1) W ),   t=log rho, Ft=1+s rho, T=1-G'',
      Y=d_t Ft d_t + d_eta G d_eta, X=Y^2 - d_eta G G'' d_eta - d_t Ft d_t ,
 and of E[g_s]=0. Left side: definition of E with dual numbers. Right side: polynomial calculus in (rho,eta)."""
import random, sys
from toric import *
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
rq=lambda lo,hi: Fr(random.randint(int(lo*97),int(hi*97)),97)
# polynomials in (rho,eta): dict (i,j)->coef
def pm(p,q):
    r={}
    for (i,j),x in p.items():
        for (k,l),y in q.items(): r[i+k,j+l]=r.get((i+k,j+l),0)+x*y
    return r
def pa(*t):
    r={}
    for c,p in t:
        for k,v in p.items(): r[k]=r.get(k,0)+c*v
    return r
de=lambda p:{(i,j-1):j*v for (i,j),v in p.items() if j}
dt=lambda p:{(i,j):i*v for (i,j),v in p.items() if i}
ev=lambda p,r,e: sum(v*r**i*e**j for (i,j),v in p.items())
def rhs(W,a,b,s):
    G=pm({(0,0):Fr(1),(0,2):Fr(-1)},{(0,0):(a+b)/2,(0,1):(a-b)/2}); G2=de(de(G)); T=pa((1,{(0,0):Fr(1)}),(-1,G2)); Ft={(0,0):Fr(1),(1,0):s}
    D=lambda p: dt(pm(Ft,dt(p))); A=lambda p: de(pm(G,de(p))); Y=lambda p: pa((1,D(p)),(1,A(p)))
    X=lambda p: pa((1,Y(Y(p))),(-1,de(pm(pm(G,G2),de(p)))),(-1,D(p)))
    Y1=lambda p: pa((1,Y(p)),(-1,p))
    return pa((Fr(1,2),X(X(W))),(-Fr(2,3),Y1(dt(pm(pm(Ft,T),dt(Y1(W)))))))
n=0
for trial in range(8):
    a,b,s=rq(.05,.95),rq(.05,.95),random.choice([Fr(0),rq(.1,3),-rq(.1,1)])
    W={(i,j):Fr(random.randint(-9,9)) for i in range(9) for j in range(9)}          # degree 8 in rho and in eta: every derivative of the 8th-order operator is tested
    rho,eta=rq(.2,.9),rq(-.8,.8)
    if 1+s*rho<=0: continue
    N=6; H,r,e=hess_s(N+2,a,b,s,rho,eta)
    wser=0*r; rp=[r]
    for i in range(9): rp.append(rp[-1]*r)
    ep=[S(N+2,{(0,0):Fr(1)})]
    for j in range(8): ep.append(ep[-1]*e)
    for (i,j),c in W.items(): wser=wser+rp[i]*ep[j]*c          # w=rho*W
    Hw=[[wser.d(0).d(0),wser.d(0).d(1)],[wser.d(0).d(1),wser.d(1).d(1)]]
    K=[[S(N,{k:E1(H[i][j].c.get(k,0),Hw[i][j].c.get(k,0)) for k in set(H[i][j].c)|set(Hw[i][j].c)}) for j in (0,1)] for i in (0,1)]
    Ev=curvature(K)['E'].v(); lhs=rho**3*Ev.y; right=ev(rhs(W,a,b,s),rho,eta)
    assert Ev.x==0, 'background'
    assert lhs==right,(lhs,right); n+=1
print('PASS: E[g_s]=0 and formula (L) hold exactly at',n,'random rational points/polynomials of degree 8 in rho and eta (a,b,s random)')
# (8.7): for every q(eta) and phi(rho)=log(1+s rho)/s-rho+const :  rho^3 E'[g_s](phi q) = rho^{-1} phi L_2 q ,  L_2 from (1.1) with n=1.
# The identity is linear in the value phi(rho0), whose derivatives are rational; it is tested for two rational values of phi(rho0), hence holds for the true one.
def L2(q,a,b):
    G=pm({(0,0):Fr(1),(0,2):Fr(-1)},{(0,0):(a+b)/2,(0,1):(a-b)/2}); G2=de(de(G)); T=pa((1,{(0,0):Fr(1)}),(-1,G2)); A=lambda p: de(pm(G,de(p))); Y=lambda p: pa((1,p),(1,A(p))); Y1=A
    X=lambda p: pa((1,Y(Y(p))),(-1,de(pm(pm(G,G2),de(p)))),(-1,p)); return pa((Fr(1,2),X(X(q))),(-Fr(2,3),Y1(pm(T,Y1(q)))))
for trial in range(4):
    a,b,s=rq(.05,.95),rq(.05,.95),rq(.2,3); q={(0,j):Fr(random.randint(-9,9)) for j in range(7)}; rho,eta=rq(.2,.9),rq(-.8,.8); N=6; H,r,e=hess_s(N+2,a,b,s,rho,eta)
    for val in (Fr(random.randint(-50,50),7),Fr(random.randint(-50,50),11)):
        # phi as a series in u=r-rho: phi=val+sum_k phi_k u^k, phi'=1/(1+s r)-1
        u=r-rho; d=(1+r*s).inv()-1; c0=1/(1+s*rho); ph=0*r+val; p=u; 
        for k in range(1,N+3): ph=ph+p*((c0*(-s*c0)**(k-1)-(1 if k==1 else 0))/k); p=p*u
        assert (ph.d(0)-d).v()==0 and all(x==0 for x in (ph.d(0)-d).c.values())
        qs=0*r; p=0*r+Fr(1)
        for j in range(7): qs=qs+p*q[0,j]; p=p*e
        wser=ph*qs; Hw=[[wser.d(0).d(0),wser.d(0).d(1)],[wser.d(0).d(1),wser.d(1).d(1)]]
        K=[[S(N,{k:E1(H[i][j].c.get(k,0),Hw[i][j].c.get(k,0)) for k in set(H[i][j].c)|set(Hw[i][j].c)}) for j in (0,1)] for i in (0,1)]
        assert rho**3*curvature(K)['E'].v().y==val/rho*ev(L2(q,a,b),rho,eta)
print('PASS: (8.7) rho^3 E\'[phi q]=phi L_2 q/rho holds exactly for arbitrary q, a!=b')
# (8.7) for all n: if D phi=n^2 phi, D=d_t(1+s rho)d_t, then rho^3 E'[g_s](rho phi q)=phi L_{n+1} q for every q(eta), L_N from (1.1), N=n+1.  (phi, phi') at rho0 are independent free values (random).
def LNq(q,a,b,n):
    G=pm({(0,0):Fr(1),(0,2):Fr(-1)},{(0,0):(a+b)/2,(0,1):(a-b)/2}); G2=de(de(G)); T=pa((1,{(0,0):Fr(1)}),(-1,G2)); A=lambda p: de(pm(G,de(p))); m=Fr(n*n); Y=lambda p: pa((m,p),(1,A(p))); Y1=lambda p: pa((1,Y(p)),(-1,p))
    X=lambda p: pa((1,Y(Y(p))),(-1,de(pm(pm(G,G2),de(p)))),(-m,p)); return pa((Fr(1,2),X(X(q))),(-Fr(2,3)*m,Y1(pm(T,Y1(q)))))
for n in (1,2,3,5):
    a,b,s=rq(.05,.95),rq(.05,.95),rq(.2,3); q={(0,j):Fr(random.randint(-9,9)) for j in range(7)}; rho,eta=rq(.2,.9),rq(-.8,.8); N=6; H,r,e=hess_s(N+2,a,b,s,rho,eta)
    p2=[rho**2*(1+s*rho),2*rho+3*s*rho**2,1+3*s*rho,s]; p1=[rho*(1+2*s*rho),1+4*s*rho,2*s]          # r^2(1+s r), r(1+2 s r) in powers of u=r-rho
    for _ in range(1):
        c=[Fr(random.randint(-50,50),7),Fr(random.randint(-50,50),11)]
        for k in range(N+2):          # coefficient of u^k in r^2(1+sr)phi''+r(1+2sr)phi'-n^2 phi=0
            t_=-n*n*c[k]+sum(p1[i]*(k-i+1)*c[k-i+1] for i in range(3) if k-i+1>=1)+sum(p2[i]*(k-i+2)*(k-i+1)*c[k-i+2] for i in range(1,4) if k-i+2>=2); c.append(-t_/(p2[0]*(k+2)*(k+1)))
        u=r-rho; ph=0*r+c[0]; p=u
        for k in range(1,len(c)): ph=ph+p*c[k]; p=p*u
        qs=0*r; p=0*r+Fr(1)
        for j in range(7): qs=qs+p*q[0,j]; p=p*e
        wser=r*ph*qs; Hw=[[wser.d(0).d(0),wser.d(0).d(1)],[wser.d(0).d(1),wser.d(1).d(1)]]
        K=[[S(N,{k:E1(H[i][j].c.get(k,0),Hw[i][j].c.get(k,0)) for k in set(H[i][j].c)|set(Hw[i][j].c)}) for j in (0,1)] for i in (0,1)]
        assert rho**3*curvature(K)['E'].v().y==c[0]*ev(LNq(q,a,b,n),rho,eta)
print('PASS: (8.7) rho^3 E\'[g_s](rho phi q)=phi L_{n+1} q if d_t(1+s rho)d_t phi=n^2 phi: exact for n=1,2,3,5, a!=b, random q')
import mpmath as mp
mp.mp.dps=40
for n in range(1,8):
    x=mp.mpf(10)**12; f=lambda x: x**n*mp.hyp2f1(n,n+1,2*n+1,-x); C=mp.binomial(2*n,n); y0=mp.mpf(3)/2
    assert abs(y0*mp.diff(lambda y:(1+y)*y*mp.diff(f,y),y0)/(n*n*f(y0))-1)<1e-12 and abs(f(x)/C-1)<1e-6
    lg=(f(2*x)*2-f(x))*x/C-x          # phi=C(1+A log x/x+B/x): 2x*phi(2x)-x*phi(x)=C(x+A log 2+...)
    assert abs(lg/mp.log(2)+n*n)<1e-6,(n,lg/mp.log(2))
print('PASS: phi_n=rho^n 2F1(n,n+1;2n+1;-s rho) -> binom(2n,n) s^-n [1-(n^2/s) log(rho)/rho+...], n=1..7')
# AdS5 input of Sec. 5(i): det G_ij for CCLP is F G; in the basis x_i it is 8 x1 x2 (x1+x2)(1+o(1)) for s=4 (l=1); with g -> g+rho A(eta): det G -> rho^3 s G_new, 1/G_new=1/G+A''
import sympy as sp
r_,e_,a_,b_,s_=sp.symbols('rho eta a b s',positive=True); G_=(1-e_**2)*((1+e_)*a_+(1-e_)*b_)/2; x1=r_*(1-e_)/a_; x2=r_*(1+e_)/b_
detx=(r_**2+s_*r_**3)*G_*(2/(a_*b_))**2; assert sp.simplify(sp.limit(detx/r_**3,r_,sp.oo).subs(s_,4)-8*x1*x2*(x1+x2)/r_**3)==0
A2=sp.symbols('A2'); hess_det=(1/(r_*(1+s_*r_)))*r_*(1/G_+A2)            # h_rr*h_ee for g=g_s+rho A(eta) (h_reta=0); frame dX2-eta dX1=rho deta: det G_ij=rho^2/(h_rr h_ee)
assert sp.simplify(sp.limit(r_**2/hess_det/r_**3,r_,sp.oo)-s_/(1/G_+A2))==0
print('PASS: det G_ij -> 8 x1 x2(x1+x2) for CCLP (s=4), and s rho^3 G_new with 1/G_new=1/G+A\'\' after g -> g+rho A(eta)')
