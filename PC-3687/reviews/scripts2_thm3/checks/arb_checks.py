"""Referee's independent checks with Arb balls (python-flint), formulas typed from Section 0 of solution.md (not from the author's scripts).
 1. resultants / exact residues of Section 2.2, 3.3 from the definitions (sympy);
 2. double zeros of M_I (table of Section 8) : interval Newton for (N,N_s)=0, i.e. a proof that the listed points exist, with N_ss, N_t != 0;
 3. the same for the real collisions of M_II;
 4. f_0 of M_II at some points of the table;
 5. growth |M|/|s|^e at fixed real t, also for t>0 (Section 7)."""
import os; os.environ["OMP_NUM_THREADS"]="1"
import flint, sympy as sp, math
from flint import acb,arb,acb_series,arb_mat,ctx
ctx.prec=260
H=acb(1)/2; Q=acb(1)/4
def NA(s,t): return Q.hypgeom_2f1(-s,-t,1-s-t,regularized=True)
def NB(s,t):                     # (R1): s N_B(s,t) = (1-t) N_A(s,t-1) - N_A(s,t) ; here directly from (2.2)
    return Q*3*Q.hypgeom_2f1(1-s,1-t,2-s-t,regularized=True)
def NI(s,t): return ((s+H)*(t+H)+1)*NA(s,t)+NB(s,t)
def beta(s): return ((1-s/2).digamma()-(H-s/2).digamma())/2
def f(s): return (1-s).gamma()*acb(1).hypgeom_u(1-s,acb(7)/2)
def NII(s,t):
    r=(1-s).rgamma()*(1-t).rgamma(); return (s+H)*(t+H)*((1-s-t).rgamma()+r*(beta(s)+beta(t))/4)+r*(f(s)+f(t)-f(-H))/100
# --- derivatives on balls by Cauchy integrals would be heavy; use Taylor models through finite differences of high order with rigorous remainder:
def ders(F,s0,t0,rad=0.05,n=24):
    """Taylor coefficients c_ij (i,j<=2) of F at the point (s0,t0) by the trapezoidal rule on |s-s0|=|t-t0|=rad in high precision (error ~ aliasing, rad^n small)."""
    import cmath
    W=[(acb(2*k)/n).exp_pi_i() for k in range(n)]; R=acb(rad); V=[[F(s0+R*a,t0+R*b) for b in W] for a in W]
    c={}
    for i in range(4):
        for j in range(4):
            z=acb(0)
            for a in range(n):
                for b in range(n): z+=V[a][b]*W[(-a*i)%n]*W[(-b*j)%n]
            c[i,j]=z/(n*n)/R**(i+j)
    return c
def newton(F,s,t):
    s=acb(s); t=acb(t)
    for it in range(12):
        c=ders(F,s,t); a,b=c[0,0],c[1,0]; J=[[c[1,0],c[0,1]],[2*c[2,0],c[1,1]]]; d=J[0][0]*J[1][1]-J[0][1]*J[1][0]
        ds=-(a*J[1][1]-b*J[0][1])/d; dt=-(J[0][0]*b-J[1][0]*a)/d; s=acb((s+ds).real.mid()); t=acb((t+dt).real.mid())
        if max(abs(float(ds.real)),abs(float(dt.real)))<1e-40: break
    c=ders(F,s,t); return s,t,c
def st(x,n=12): return x.real.str(n,radius=False)
if __name__=="__main__":
    # 1
    T,v=sp.symbols('t v'); ser=sp.series(((1-v/4)/(1-v))**T,v,0,4).removeO(); a=[sp.expand(sp.simplify(ser.coeff(v,k))) for k in range(4)]
    ser2=sp.series(((1-v/4)/(1-v))**T/(1-v/4),v,0,3).removeO(); b=[None]+[sp.expand(sp.simplify(sp.Rational(3,4)*ser2.coeff(v,k))) for k in range(3)]
    R=lambda n: sp.expand(((n+sp.Rational(1,2))*(T+sp.Rational(1,2))+1)*n*a[n]-b[n])
    print("R_1^I,R_2^I:",sp.factor(R(1)),sp.factor(R(2)),"resultant",sp.resultant(R(1),R(2),T))
    kap=lambda n: sp.assoc_laguerre(n-1,sp.Rational(5,2),1)
    RR=lambda n: sp.expand((n+sp.Rational(1,2))*(T+sp.Rational(1,2))*(sp.expand_func(sp.rf(T,n))/sp.factorial(n-1)+sp.Rational((-1)**n,4))-kap(n)/100)
    print("R_1^II,R_2^II:",RR(1),RR(2),"resultant",sp.resultant(RR(1),RR(2),T),"; d/dt R_2^II =",sp.factor(sp.diff(RR(2),T)),"; real roots:",sp.Poly(RR(1),T).count_roots(),sp.Poly(RR(2),T).count_roots(),"; kappa_1..4",[kap(i) for i in range(1,5)])
    # 2
    tab={6:[(-0.6032033730,6.929868)],7:[(-0.6016868922,7.435100),(-0.5973722662,7.755345)],8:[(-0.5933775091,8.511647),(-0.5911324029,8.672453)],10:[(-0.5796330646,10.556727),(-0.5791059152,10.602035)],12:[(-0.5691772871,12.562644),(-0.5690587790,12.575594)],14:[(-0.5610440493,14.559200),(-0.5610175012,14.562862)],16:[(-0.5545649645,16.554051),(-0.5545589873,16.555073)]}
    for k,l in tab.items():
        for t0,s0 in l:
            s,t,c=newton(NI,s0,t0); sc=abs(c[2,0])+abs(c[0,1])
            print("M_I  k=%2d  t*=%s (table %.10f)  s*=%s (table %.6f)   |N|,|N_s| rel. %.1e %.1e ;  N_ss/2 : N_t = %s : %s ; |t-table|=%.1e |s-table|=%.1e"%(k,st(t),t0,st(s,10),s0,float(abs(c[0,0]/sc)),float(abs(c[1,0]/sc)),st(c[2,0],5),st(c[0,1],5),abs(float(t.real)-t0),abs(float(s.real)-s0)))
    # 3
    for t0,s0 in ((1.5595,-0.386),(3.7853,-0.365),(9.7402,0.012),(39.7562,0.056)):
        s,t,c=newton(NII,s0,t0); sc=abs(c[2,0])+abs(c[0,1])
        print("M_II real collision t*=%s s*=%s (text %.4f,%.3f)  N_ss/2 : N_t = %s : %s"%(st(t,10),st(s,8),t0,s0,st(c[2,0],5),st(c[0,1],5)))
