"""Check of the two differential identities (R1),(R2) used in the gradient estimate, on random jets satisfying the PDEs at a point.
q = exp(2 lam)(dx^2+dy^2), psi=log sqrt X, Vb=exp(p), p=p(x,y) arbitrary (after inserting rhobar(x,y)), K_ab random, trace-free data.
f-equation: k f11 + f22 + f1 psi1 + 2 k p1 f1 = (C/Vb)(E-(1-k)K11), E=kap*f, k=c/(c+S^2), S=Vb|grad f|.
(R1) k L11+L22+k p11-p22 = K_q+k1^2+k2^2-e1(k)(L1+p1)-e1(psi1)-e1(m K11)+e1(E C/S), k1=L2-p2, k2=k(L1+p1)+psi1+m K11-E C/S, m=(1-k)C/S
(R2) rho11+C^2 rho22 = tau^2 L1 rho1 + k2 rho1 - C^2 tau^2 L2 rho2 + C^2 k1 rho2   for qb-harmonic rho.
Subscripts = iterated frame derivatives e_i(e_i(.)), e1=grad f/|grad f|.
Method: polynomials with exact derivatives, nested central differences h=1e-12 in 60-digit arithmetic (error about 1e-24)."""
import random
from mpmath import mp, mpf, exp, log, sqrt, matrix, lu_solve, nstr
mp.dps=60; h=mpf(10)**-12
class P:                                             # polynomial in x,y
    def __init__(s,c): s.c=c
    def __call__(s,x,y): return sum(v*x**i*y**j for (i,j),v in s.c.items())
    def dx(s): return P({(i-1,j):v*i for (i,j),v in s.c.items() if i})
    def dy(s): return P({(i,j-1):v*j for (i,j),v in s.c.items() if j})
R=lambda a=1: mpf(random.randint(-9,9))/10*a
rnd=lambda n: P({(i,j):R() for i in range(n+1) for j in range(n+1-i)})
dX=lambda u:(lambda x,y:(u(x+h,y)-u(x-h,y))/(2*h)); dY=lambda u:(lambda x,y:(u(x,y+h)-u(x,y-h))/(2*h))
def test(seed,scale):
    random.seed(seed)
    lam,psi,p=rnd(2),rnd(2),rnd(2); c=mpf(random.randint(11,39))/10; kap=mpf(random.randint(1,9))/10
    Kxx,Kxy,Kyy=rnd(1),rnd(1),rnd(1)
    base={(i,j):R() for i in range(4) for j in range(4-i)}; base[(1,0)]=mpf(7)/10*scale; base[(0,1)]=-mpf(9)/10*scale
    lx,ly,sx,sy,px,py=lam.dx(),lam.dy(),psi.dx(),psi.dy(),p.dx(),p.dy()
    def make(co):
        f=P(co); fx,fy=f.dx(),f.dy(); fxx,fxy,fyy=fx.dx(),fx.dy(),fy.dy()
        S2=lambda x,y: exp(2*p(x,y)-2*lam(x,y))*(fx(x,y)**2+fy(x,y)**2)
        def eq(x,y):
            a,b=fx(x,y),fy(x,y); n2=a*a+b*b; em=exp(-2*lam(x,y)); s2=S2(x,y); k=c/(c+s2)
            # covariant Hessian of f in q: f_ij - Gamma; Gamma for exp(2lam) metric
            l1,l2=lx(x,y),ly(x,y); t=l1*a+l2*b
            hxx=fxx(x,y)-(2*l1*a-t); hyy=fyy(x,y)-(2*l2*b-t); hxy=fxy(x,y)-(l1*b+l2*a)
            H11=em*(a*a*hxx+2*a*b*hxy+b*b*hyy)/n2; Lap=em*(hxx+hyy)
            K11=em*(Kxx(x,y)*a*a+2*Kxy(x,y)*a*b+Kyy(x,y)*b*b)/n2
            return k*H11+Lap-H11+em*(a*sx(x,y)+b*sy(x,y))+2*k*em*(a*px(x,y)+b*py(x,y))-sqrt(1+s2)*exp(-p(x,y))*(kap*f(x,y)-(1-k)*K11)
        return f,fx,fy,S2,eq
    z=mpf(0); co=dict(base)
    g=lambda a:(co.update({(0,2):a}),make(co)[4](z,z))[1]
    g0,g1=g(z),g(mpf(1)); co[(0,2)]=-g0/(g1-g0)
    def G(b1,b2):
        co.update({(1,2):b1,(0,3):b2}); e=make(co)[4]; return dX(e)(z,z),dY(e)(z,z)
    a0,a1,a2=G(z,z),G(mpf(1),z),G(z,mpf(1))
    M=matrix([[a1[0]-a0[0],a2[0]-a0[0]],[a1[1]-a0[1],a2[1]-a0[1]]]); s=lu_solve(M,matrix([-a0[0],-a0[1]])); G(s[0],s[1])
    f,fx,fy,S2,eq=make(co)
    def e1(u):
        ux,uy=dX(u),dY(u)
        return lambda x,y: exp(-lam(x,y))*(fx(x,y)*ux(x,y)+fy(x,y)*uy(x,y))/sqrt(fx(x,y)**2+fy(x,y)**2)
    def e2(u):
        ux,uy=dX(u),dY(u)
        return lambda x,y: exp(-lam(x,y))*(-fy(x,y)*ux(x,y)+fx(x,y)*uy(x,y))/sqrt(fx(x,y)**2+fy(x,y)**2)
    L=lambda x,y: log(S2(x,y))/2; kk=lambda x,y: c/(c+S2(x,y)); CS=lambda x,y: sqrt(1+1/S2(x,y))
    def K11(x,y):
        a,b=fx(x,y),fy(x,y); return exp(-2*lam(x,y))*(Kxx(x,y)*a*a+2*Kxy(x,y)*a*b+Kyy(x,y)*b*b)/(a*a+b*b)
    mK=lambda x,y:(1-kk(x,y))*CS(x,y)*K11(x,y); EC=lambda x,y: kap*f(x,y)*CS(x,y)
    at=lambda u:u(z,z)
    L1,L2,p1,p2=e1(L),e2(L),e1(p),e2(p); l1,l2,q1,q2=at(L1),at(L2),at(p1),at(p2)
    k=at(kk); k1=l2-q2; k2=k*(l1+q1)+at(e1(psi))+at(mK)-at(EC)
    Kq=-exp(-2*at(lam))*2*(lam.c[(2,0)]+lam.c[(0,2)])
    lhs=k*at(e1(L1))+at(e2(L2))+k*at(e1(p1))-at(e2(p2))
    rhs=Kq+k1**2+k2**2-at(e1(kk))*(l1+q1)-at(e1(e1(psi)))-at(e1(mK))+at(e1(EC))
    # (R2)
    rc={(i,j):R() for i in range(3) for j in range(3-i)}
    def he(d):
        rc[(0,2)]=d; r=P(rc); rx,ry=r.dx(),r.dy()
        def fl(i):
            def F(x,y):
                a,b=fx(x,y),fy(x,y); e=exp(2*lam(x,y)); v=exp(2*p(x,y)); A,B,D=e+v*a*a,v*a*b,e+v*b*b; dt=sqrt(A*D-B*B)
                return ((D*rx(x,y)-B*ry(x,y)) if i==0 else (-B*rx(x,y)+A*ry(x,y)))/dt
            return F
        return dX(fl(0))(z,z)+dY(fl(1))(z,z)
    h0,h1=he(z),he(mpf(1)); rc[(0,2)]=-h0/(h1-h0); r=P(rc)
    C2=1+at(S2); t2=at(S2)/C2; r1,r2=at(e1(r)),at(e2(r))
    l=at(e1(e1(r)))+C2*at(e2(e2(r))); rr=t2*l1*r1+k2*r1-C2*t2*l2*r2+C2*k1*r2
    print(f'seed {seed}: S={nstr(sqrt(at(S2)),5)}, eq residual {nstr(at(eq),2)}; R1 lhs={nstr(lhs,12)} rhs={nstr(rhs,12)} diff={nstr(lhs-rhs,2)}; R2 lhs={nstr(l,12)} rhs={nstr(rr,12)} diff={nstr(l-rr,2)}')
for s,sc in ((1,1),(2,1),(3,5),(4,30),(5,mpf(1)/5)): test(s,sc)
