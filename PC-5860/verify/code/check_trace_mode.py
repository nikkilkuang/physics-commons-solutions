#!/usr/bin/env python3
"""Facts about the first transversal order used in Theorem D (section 11), symbolic in w,x:
 (a) for g_K in the form (1.2) and the cut v=const: B*tr_gamma(mu_1) integrates over [-1,1] to c* int B dx with c*=12/((1+z)(3+z)) > 0
     (side r>0 = rhat>1), mu_1 = L_N g restricted to the cut, N the null normal with g(K,N)=1;
 (b) changing the cut to v=f(x) changes mu_1 so that tr_gamma mu_1 -> tr_gamma mu_1 - (2/B)(p0 f')'   (exact, not only to first order in f);
 (c) for g_NH in GNC mu_1=0 for the cut v=const."""
import sympy as sp
from sympy.polys.fields import field
from sympy import QQ
F,w,x,f1,f2=field('w,x,f1,f2',QQ)                      # f1=f'(x), f2=f''(x)
one=F(1); z=w**2; lam=3*(1-z)/(3+z); q=lam*z/3; j=(3+z)/(3-z); k0=2*w/j; B=1+z*x**2; p0=(1-x**2)*(1+q*x**2); M=(1+z)**2/(3+z); E=z-lam
zero=F(0)
def metric_and_dr():                                   # g_ab and d_rhat g_ab at rhat=1, coordinates (v,rhat,x,phi); first-order Taylor in R=rhat-1
    # represent a+b R
    class T:
        def __init__(s,a,b=zero): s.a=F(a); s.b=F(b)
        def __add__(s,o): o=o if isinstance(o,T) else T(o); return T(s.a+o.a,s.b+o.b)
        __radd__=__add__
        def __neg__(s): return T(-s.a,-s.b)
        def __sub__(s,o): return s+(-(o if isinstance(o,T) else T(o)))
        def __mul__(s,o): o=o if isinstance(o,T) else T(o); return T(s.a*o.a,s.a*o.b+s.b*o.a)
        __rmul__=__mul__
        def inv(s): return T(1/s.a,-s.b/s.a**2)
    R=T(one,one); rho2=R*R+z*x**2; Dl=(R*R+z)*(T(one)-R*R*(lam/3))-R*(2*M); s=1-x**2
    pv,pf=B,w*j/(1+z)*s; av,af=(R*R-one)*(-w),(R*R+z)*(j/(1+z)); r2=rho2.inv()
    g=[[T(zero) for _ in range(4)] for _ in range(4)]
    g[0][0]=-(Dl*r2)*pv**2+r2*p0*av*av; g[0][3]=g[3][0]=-(Dl*r2)*(pv*pf)+r2*p0*av*af; g[3][3]=-(Dl*r2)*pf**2+r2*p0*af*af
    g[0][1]=g[1][0]=T(pv); g[1][3]=g[3][1]=T(pf); g[2][2]=rho2*(1/p0); return [[c.a for c in u] for u in g],[[c.b for c in u] for u in g]
def metric_NH():
    g=[[zero]*4 for _ in range(4)]; d=[[zero]*4 for _ in range(4)]
    g[0][1]=g[1][0]=B; g[2][2]=B/p0; g[3][3]=j**2*p0/B; d[0][3]=d[3][0]=-j**2*p0/B*k0; return g,d
def dX(e): return e.diff(x)+e.diff(f1)*f2               # total x-derivative on functions of (x,f')
def trace_mu1(g,d,cut):
    e=[[(f1 if cut else zero),zero,one,zero],[zero,zero,zero,one]]            # tangent vectors of the cut v=f(x): d_x+f' d_v, d_phi
    ip=lambda a,b: sum((g[m][n]*a[m]*b[n] for m in range(4) for n in range(4)),zero)
    # N = N^r d_r + b d_phi + c d_x + a d_v ; g(K,N)=1, g(N,e_i)=0, g(N,N)=0
    Nr=1/g[0][1]; c=-(f1 if cut else zero)*g[0][1]*Nr/g[2][2]; b=-g[1][3]*Nr/g[3][3]; N=[zero,Nr,c,b]; a=-ip(N,N)/2; N[0]=a
    K=[one,zero,zero,zero]; assert ip(N,N)==0 and ip(K,N)==1 and all(ip(N,v)==0 for v in e)
    # L_N g(e_i,e_k) for commuting coordinates adapted to the cut: N extended by v,phi-independence
    dN=[dX(c_) for c_ in N]                             # derivative along e_x (all fields are v,phi independent; at rhat=1 tangentially)
    def lie(i,k):
        t=N[1]*sum((d[m][n]*e[i][m]*e[k][n] for m in range(4) for n in range(4)),zero)
        # derivative of g along N in x-direction and of e's: use g(nabla_e N,e)+sym = N(g_ik)+g([e_i,N],e_k)+g(e_i,[e_k,N]) with e_i extended constantly in rhat,v,phi
        dg=lambda m,n: g[m][n].diff(x)
        t+=N[2]*sum((dg(m,n)*e[i][m]*e[k][n]+g[m][n]*(dX(e[i][m])*e[k][n]+e[i][m]*dX(e[k][n])) for m in range(4) for n in range(4)),zero)
        def br(i):                                      # [e_i,N]
            return [ (dN[m] if i==0 else zero)-N[2]*dX(e[i][m]) for m in range(4)]
        return t+ip(br(i),e[k])+ip(e[i],br(k))
    gxx,gff=ip(e[0],e[0]),ip(e[1],e[1]); return lie(0,0)/gxx+lie(1,1)/gff
gK,dK=metric_and_dr(); t0=trace_mu1(gK,dK,False); t1=trace_mu1(gK,dK,True)
ex=lambda e: sp.factor(e.as_expr())
X,W=sp.symbols('x w'); I=sp.integrate(sp.factor(ex(t0*B)),(X,-1,1)); IB=sp.integrate(1+W**2*X**2,(X,-1,1))
print('tr mu_1 (Kerr, v=const) =',ex(t0)); print('(a) c* =',sp.simplify(I/IB),' equals 12/((1+z)(3+z)):',sp.simplify(I/IB-12/((1+W**2)*(3+W**2)))==0)
shift=-2/B*(p0*f2+p0.diff(x)*f1); print('(b) trace shift under change of cut exact:',t1-t0==shift)
gN,dNH=metric_NH(); print('(c) NH: tr mu_1 =',trace_mu1(gN,dNH,False),'; shift:',trace_mu1(gN,dNH,True)==shift)
