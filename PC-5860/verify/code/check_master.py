"""Exact checks of the linearised conformal-gauge system about the near-horizon geometry (D=-E<0), solution.md Section 3.
 (i)  the curvature perturbation r^{2-n} dR(l,m,l,m) equals the closed form S1+iS2 used to define y;
 (ii) y solves  -(p0 y')' + V_z y = E n(n+1) y  modulo the linearised constraints (CI),(CR);
 (iii) (CI),(CR) are preserved by the linear system.
All tests: exact rational arithmetic at random rational (w=sqrt z, x, n)."""
import sympy as sp, random, sys, os
from sympy import Rational as Q, I
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from curvature_jets import point
x,w,n=sp.symbols('x w n')
z=w**2; lam=3*(1-z)/(3+z); d=z*(1-z)/(3+z); E=z-lam; mu=2*lam/E
B=1+z*x**2; p0=(1-x**2)*(1+d*x**2); q=p0/E
P1=sp.diff(p0,x)/(2*p0); be=sp.diff(B,x)/B; th2=2*w/B; ps=2*P1-be       # x-derivatives of P=log(p0)/2, log B, 2theta, psi0
V=4-4*d-2*lam+2*d*x**2+4*(1+d)**2*x**2/((1-x**2)*(1+d*x**2))
names=['b','bx','c','cx','h','hx','a','ax']; N=8
ev=lambda k: sp.Matrix(1,N,lambda i,j: 1 if j==k else 0)
b,bx,c,cx,h,hx,a,ax=[ev(k) for k in range(N)]
# products of two theta-derivatives: f'g' = q f_x g_x ;  f'' = q f_xx + q P1 f_x
Th2=q*th2**2; Vh=q*th2*(hx+ps*h)-Th2*(b+2*a)          # Theta(h'+psi0'h)-Theta^2 (b+2a)
psi0dd=q*sp.diff(ps,x)+q*P1*ps
def second(rhs,fx): return rhs/q-P1*fx                  # f_xx from f''=rhs
axx=second(-(n**2+2*n)*a-2*q*P1*ax-mu*B*(b+c),ax)
bxx=second(-(n**2+n)*b-q*P1*bx+2*n*a+q*be*ax-2*Vh+mu*B*(b+c),bx)
cxx=second(-n**2*c+2*n*b+q*be*bx+3*Vh-mu*B*(b+c),cx)
hxx=second(-(n**2+n)*h-q*P1*hx-(psi0dd-q*ps**2+q*P1*ps)*h+q*th2*(2*bx+3*ax),hx)
M=sp.Matrix.vstack(bx,bxx,cx,cxx,hx,hxx,ax,axx)
CI=bx+cx/2-n*(ax+P1*a-P1*c/2-be*(b+2*a)/2+th2*h/2)
CR=2*n*(n+1)*a-n*(2*b+c)+mu*B*(b+c)+q*P1*cx+q*be*(bx+2*ax)-Vh
# y = e^{-2i th}[a-c/2+i h] - e^{-2 i th}/(n(n-1)) [G''+(be-P)'G' - i Theta G'],  G=b+c/2
e2=(1-I*w*x)/(1+I*w*x)
Gx=bx+cx/2; Gxx=bxx+cxx/2; Gdd=q*Gxx+q*P1*Gx
S1=n*(n-1)*(a-c/2)-Gdd-q*(be-P1)*Gx; S2=n*(n-1)*h+q*th2*Gx
Y=e2*(S1+I*S2)/(n*(n-1))
def flow(F): return F.diff(x)+F*M
def cx_exact(e):
    """exact value of a rational expression over Q(i) as a+ib with a,b rational (no floating point, no nsimplify)"""
    e=sp.sympify(e)
    if e.is_Rational: return e
    num,den=sp.fraction(sp.together(e)); num=sp.expand(num); den=sp.expand(den); dc=sp.conjugate(den)
    return sp.expand(sp.expand(num*dc)/sp.expand(den*dc))
def at(F,pt): return F.subs(pt).applyfunc(cx_exact)
def rnd(): return {w:Q(random.randint(8,16),10),x:Q(random.randint(1,8),11),n:Q(random.randint(4,15),random.choice([2,3]))}
if __name__=='__main__':
    random.seed(5); ok1=ok2=ok3=True
    # (i): S1,S2 as functions of the free jets, second derivatives NOT reduced
    for _ in range(3):
        pt=rnd(); pt[n]=Q(random.randint(2,7)); s1,s2=point(pt[w],pt[x],pt[n])      # order a0..a3,b..,c..,h..
        val=lambda e: sp.Rational(sp.sympify(e).subs(pt))
        nn=pt[n]; qv=val(q); kap=(nn-1)/(nn+1)
        W=val(psi0dd-q*ps**2+q*P1*ps)
        T1=[nn*(nn-1),0,0,0, 0,-val(q*be),-qv,0, -nn*(nn-1)/2,-val(q*be)/2,-qv/2,0, 0,0,0,0]
        T2=[0,3*kap*val(q*th2),0,0, 0,(3*nn-1)/(nn+1)*val(q*th2),0,0, 0,val(q*th2)/2,0,0, -kap*W,-2*kap*val(q*P1),-kap*qv,0]
        # G''+(be-P)'G' = q G_xx + q be G_x
        ok1&=all(sp.simplify(u-v)==0 for u,v in zip(s1,T1)) and all(sp.simplify(u-v)==0 for u,v in zip(s2,T2))
    print('(i) dR(l,m,l,m) closed form exact at 3 random points:',ok1)
    dCI,dCR=flow(CI),flow(CR); Yx=flow(Y)
    pY=(p0*Yx); Ly=-(pY.diff(x)+pY*M)+(V-E*n*(n+1))*Y
    for _ in range(4):
        pt=rnd(); C=sp.Matrix.vstack(at(CI,pt),at(CR,pt)); r0=C.rank()
        L=at(Ly,pt); re=L.applyfunc(sp.re); im=L.applyfunc(sp.im)
        ok2&=(r0==2 and sp.Matrix.vstack(C,re,im).rank()==2)
        ok3&=(sp.Matrix.vstack(C,at(dCI,pt),at(dCR,pt)).rank()==2)
    print('(ii) (H_z - E n(n+1)) y = 0 modulo constraints, 4 random points:',ok2)
    print('(iii) constraints propagate, 4 random points:',ok3)
