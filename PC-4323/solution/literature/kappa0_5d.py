"""Own check (independent of the check of a referee of the run) of the kappa=0 solution of arXiv:2606.26263, eq. (lsol), 0<lambda<1/2, in the FULL 5D equations
   R_mn = 2(F_ma F_n^a - g_mn F^2/6),  d*F + (2 xi/sqrt3) F^F = 0,  xi=lambda, with F=(sqrt3/2) Phi,
   ds^2 = Gam(-C2 r^2 dv^2 + 2 dv dr) + gamma,  Phi = e dr^dv + (2/sqrt3) B.
exact rational arithmetic with truncated Taylor series; rational parametrisation lambda=(1-m^2)/(2(1+m^2)), sqrt(1-4 lambda^2)=2m/(1+m^2), c2=q0^2(3-4 lambda^2)/(2 c1)."""
import sys; import os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from jets import *
def run(m,c1,q0,y0,r0,mut=0):
    m,c1,q0=Fr(m),Fr(c1),Fr(q0); lam=(1-m*m)/(2*(1+m*m)); t=2*m/(1+m*m); c2=q0*q0*(3-4*lam*lam)/(2*c1)
    F=4*lam*lam-3; H=-8*lam*lam; Gc=-3*(4*lam*lam-1); N,d=5,3; R5=range(5)
    r=J.var(N,d,1,Fr(r0)); y=J.var(N,d,2,Fr(y0)); w=1-y; Z=J.const(N,d,0)
    G=(c1*y+c2*w)*(c1*y+c2*w); iG=G.inv()
    g11=(c1**3)*(c1*F*y+c2*H*w)*w*iG*(1/F)*(1+mut); g22=(c2**3)*(c2*F*w+c1*H*y)*y*iG*(1/F); g12=-(c1*c2)**2*Gc*y*w*iG*(1/F)
    e=2*q0                                    # psi=(sqrt3/2)Delta = sqrt3 q0/Gam
    b=q0*t*iG                                 # (2/sqrt3)B = b dy^(c1^2 dphi1+c2^2 dphi2)
    det3=(G*(4*y*w).inv())*(g11*g22-g12*g12)
    # C2 from the Gamma equation: nabla^2 Gam = -2 C2 + 2 e^2/Gam (1/... ) ; determined here from the vr-Einstein equation at the point
    P=[[Z]*5 for _ in R5]; P=[list(q) for q in P]
    P[1][0]=J.const(N,d,e); P[0][1]=-P[1][0]
    P[2][3]=b*c1**2; P[3][2]=-P[2][3]; P[2][4]=b*c2**2; P[4][2]=-P[2][4]
    def res(C2):
        g=[[Z]*5 for _ in R5]; g=[list(q) for q in g]
        g[0][0]=-C2*r*r*G; g[0][1]=g[1][0]=G; g[2][2]=G*(4*y*w).inv(); g[3][3]=g11; g[4][4]=g22; g[3][4]=g[4][3]=g12
        geo=Geo(g); Ric=geo.ricci(); gi=geo.gi
        Pu=[[sum((gi[a][p]*gi[b_][q]*P[p][q] for p in R5 for q in R5),Z) for b_ in R5] for a in R5]
        P2=sum((P[a][b_]*Pu[a][b_] for a in R5 for b_ in R5),Z)
        PP=[[sum((gi[p][q]*P[a][p]*P[b_][q] for p in R5 for q in R5),Z) for b_ in R5] for a in R5]
        E=[[(Ric[a][b_]-(PP[a][b_]-g[a][b_]*P2/6)*Fr(3,2)).v() for b_ in R5] for a in R5]
        return E,Pu,geo
    E0=res(Fr(0))[0]; E1=res(Fr(1))[0]
    C2=-E0[0][1]/(E1[0][1]-E0[0][1])          # E_vr is affine in C2
    E,Pu,geo=res(C2)
    # Maxwell: nabla_m Phi^{mn} = s*xi*(1/4) eps^{nabcd}Phi_ab Phi_cd ; |g|=Gam^2 det3, det3 must be a rational square
    D=(G*G*det3)
    nab=[sum((Pu[a][n].D(a)+Pu[a][n]*(D.D(a)/D)/2 for a in R5),Z.D(0)*0).v() for n in R5]
    top=[sum(sgn((n,)+p)*P[p[0]][p[1]].v()*P[p[2]][p[3]].v() for p in permutations([q for q in R5 if q!=n])) for n in R5]
    from math import isqrt
    if mut: return lam,c2,C2,all(x==0 for r_ in E for x in r_),None,None,None
    q=D.v(); num,den=q.numerator,q.denominator; s1,s2=isqrt(num),isqrt(den); assert s1*s1==num and s2*s2==den; sq=Fr(s1,s2)
    ok=[all(nab[n]==s*lam*top[n]/4/sq for n in R5) for s in (1,-1)]
    return lam,c2,C2,all(x==0 for r_ in E for x in r_),ok,any(P[2][k].v()!=0 for k in (3,4)),G.D(2).v()!=0
if __name__=='__main__':
    for a in ((Fr(1,2),1,2,Fr(1,3),Fr(3,7)),(Fr(2,5),3,1,Fr(2,7),Fr(5,3)),(Fr(3,4),2,3,Fr(5,9),Fr(-1,2))):
        lam,c2,C2,ein,mx,mag,nc=run(*a); print('lambda=%s c1=%s c2=%s C^2=%s: 5D Einstein %s; Maxwell-CS (two orientations) %s; magnetic field nonzero %s; Gam non-constant %s'%(lam,a[1],c2,C2,ein,mx,mag,nc))
    print('negative control (g11 changed by 1%):',run(Fr(1,2),1,2,Fr(1,3),Fr(3,7),Fr(1,100))[3:5])
    # axis regularity: rho^2=Gam(1)(1-y): g11/(1-y) at y=1 must equal Gam(1)=c1^2 : c1^3*c1*F/(F c1^2)=c1^2  ok ; g22/y at y=0: c2^3*c2/(c2^2)=c2^2 ok; positivity: H/F>0 as H,F<0
