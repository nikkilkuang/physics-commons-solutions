"""Exact test at lambda=1: the equal-rotation Chong-Cvetic-Lu-Pope solution (hep-th/0506029, g=0, a=b=j) in the
   variables of this paper.  CCLP action R*1 - 1/2 *F^F + F^F^A/(3 sqrt3); hence A_here = A_CCLP/2.
   With rho^2=r^2+j^2=:x (areal radius squared) and omega=nu=j(sin^2 dphi+cos^2 dpsi)=(j/2) s3 :
     ds^2=-dt^2 - (2 qc/x) nu dt + (2 qc/x) nu^2 + (f/x^2)(dt-nu)^2 + x dr^2/Dr + (x/4)(s1^2+s2^2+s3^2),  f=2m x-qc^2.
   Step 1: the exact functions solve the reduced field equations (lambda = +1 or -1 depending on orientation).
   Step 2: expansion in the rotation parameter reproduces h2, F2, P2 and L b3 = S3 at fixed x_+ and Q."""
import sympy as sp
x,m,qc,j,lam,J,sg=sp.symbols('x m q_c j lambda J sigma')
f=2*m*x-qc**2; r2=x-j**2; th=j/2                      # nu = th*s3
Bf=x/4+2*qc*th**2/x+f*th**2/x**2                      # g_33
gt3=-(qc/x)*th-(f/x**2)*th                            # g_t3 = -B w
w=-gt3/Bf; F=sp.cancel(1-f/x**2+Bf*w**2)              # g_tt = -F+B w^2
Dr=((r2+j**2)**2+qc**2+2*j**2*qc)/r2-2*m
G=sp.cancel(x/Dr/(4*r2))                              # dr^2 = dx^2/(4 r^2)
A=x/4; b=-(qc*th)/(2*x)                               # a=sqrt3 b, A_here = (sqrt3 qc/(2x))(dt-nu)
phi=sp.sqrt(3)*qc/(2*x); a=sp.sqrt(3)*b
D=lambda e: sp.diff(e,x)
P2=sp.cancel(A**2*F*Bf/G); Ec=sp.cancel(sp.simplify(D(phi)/sp.sqrt(3)+w*D(b)))*sp.sqrt(3)
print('P^2 is a perfect square:',sp.factor(P2))
P=sp.sqrt(sp.factor(P2)); P=sp.cancel(sp.powdenest(P,force=True)) if not P.has(sp.sqrt) else P
P=((x**2+qc**2+2*j**2*qc)-2*m*(x-j**2))/4             # expected polynomial
print('P check:',sp.simplify(P**2-P2))
# first integrals (P/F) E = Q - kappa a^2 , (P/F) B w' = J + 4 Q a - (4/3) kappa a^3
for lamv in (1,-1):
    kap=2*lamv/sp.sqrt(3)
    I1=sp.simplify(P/F*Ec+kap*a**2); 
    I2=sp.simplify(P/F*Bf*D(w)-4*I1*a+sp.Rational(4,3)*kap*a**3)
    print('lambda',lamv,' Q=',sp.factor(I1),' J=',sp.factor(I2))
# ---------- Step 2: expansion at fixed (x_+, Q) ----------
import pickle
import cas
from cas import u,v,lp
d=pickle.load(open('pert.pkl','rb'))
q=u*v; xp,xm=u**2,v**2; s=xp+xm
sb={qc:-q}
msol=sp.cancel((xp**2+q**2-2*j**2*q)/(2*(xp-j**2)))              # P(x_+)=0
print('horizon check P(x_+)=0:',sp.simplify(P.subs(sb).subs(m,msol).subs(x,xp)))
Jex=-j*(2*m-q)/4; e=sp.Symbol('e')
alj=sp.cancel(Jex.subs(m,msol)/(s-q))                             # alpha(j), exact
ser=lambda E,n: sp.series(E,j,0,n).removeO()
a1c=sp.cancel(sp.diff(alj,j).subs(j,0)); print('alpha = %s j + O(j^3)'%a1c)
get=lambda E,k: sp.cancel(sp.diff(E,j,k).subs(j,0)/sp.factorial(k))
hh=sp.cancel((Bf/A).subs(sb).subs(m,msol)); FF=sp.cancel(F.subs(sb).subs(m,msol)); PP=sp.cancel(P.subs(sb).subs(m,msol)); bb=sp.cancel(b.subs(sb))
D0=(x-xp)*(x-xm)
val=lambda L:[sp.simplify(c.subs(cas.lam,1)) for c in L]
h2_1,F2_1,P2_1,S3_1=[val(d[k]) for k in ('h2','F2','P2','S3')]
print('l-components at lambda=1 (must vanish):',[L[1] if len(L)>1 else 0 for L in (h2_1,F2_1,P2_1,S3_1)])
print('h2 :',sp.simplify(get(hh,2)/a1c**2-h2_1[0]))
print('F2 :',sp.simplify(get(FF,2)/a1c**2/(D0/x**2)-F2_1[0]))
print('P2 :',sp.simplify(get(PP,2)/a1c**2/(D0/4)-P2_1[0]))
# b(j)=alpha b1+alpha^3 b3
al3=get(alj,3); b3ex=sp.cancel((get(bb,3)-al3*(-q/x))/a1c**3); print('b1 :',sp.simplify(get(bb,1)/a1c+q/x),'  b3(CCLP)=',sp.factor(b3ex))
L1=lambda y: cas.L_op(y).subs(cas.lam,1)
print('L_1 b3 - S3 :',sp.simplify(L1(b3ex)-S3_1[0]))
