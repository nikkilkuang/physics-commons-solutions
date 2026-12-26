"""CAS check of the quadratic form in the gradient estimate (Prop. 'gradient bound').
Frame e1=grad f/|grad f|, e2.  L=log S, p=log Vb, k=c/(c+S^2), Theta'=(kC^2-1)/(kC^2+1), w=p+Theta(L).
Identities used (derived in the text):
 (R1) k L11+L22+k p11-p22 = K_q+k1^2+k2^2 - k_1 (L1+p1) - e1(psi1) - e1(m K11)+e1(E C/S)
 (R2) for a qbar-harmonic function rho: rho11+C^2 rho22 = tau^2 L1 rho1 - k2 rho1 - C^2 tau^2 L2 rho2 + C^2 k1 rho2
 k1=L2-p2, k2=-k(L1+p1)-psi1-m K11+E C/S .
p=log F(rho) with (F^g)''=0 (borderline convex case): p''=-g p'^2.   Principal part: psi=K=E=K_q=0."""
import sympy as sp
x,c,g=sp.symbols('x c g',positive=True)       # x=S^2
L1,L2=sp.symbols('L1 L2',real=True)
C2=1+x; t2=x/(1+x); k=c/(c+x)
Th=sp.simplify((k*C2-1)/(k*C2+1)); dL=lambda F: 2*x*sp.diff(F,x)
p1=-Th*L1; p2=-Th*L2                            # critical point of w
k1=L2-p2; k2=-k*(L1+p1)
lap=-g*(p1**2+C2*p2**2)+t2*L1*p1-k2*p1-C2*t2*L2*p2+C2*k1*p2     # p11+C^2 p22
rhs=k1**2+k2**2-dL(k)*L1*(L1+p1)
D=(1-Th)*k*lap+Th*rhs+dL(Th)*(k*L1**2+L2**2)
D=sp.expand(sp.simplify(D))
c11=sp.factor(sp.simplify(D.coeff(L1,2).coeff(L2,0))); c22=sp.factor(sp.simplify(D.coeff(L2,2).coeff(L1,0))); c12=sp.simplify(sp.diff(D,L1,L2))
a=(c-1)/(c+1)
print('coef L1^2 =',c11); print('coef L2^2 =',c22); print('coef L1L2 =',c12)
print('limit x->oo of L2^2 coef minus a(1+a)(1-a g):',sp.simplify(sp.limit(c22,x,sp.oo)-a*(1+a)*(1-a*g)))
print('limit x->oo of x*(L1^2 coef) minus c*a(1-a)(1-a g):',sp.simplify(sp.limit(x*c11,x,sp.oo)-c*a*(1-a)*(1-a*g)))
print('Theta_L ->',sp.simplify(sp.limit(Th,x,sp.oo)-a))
