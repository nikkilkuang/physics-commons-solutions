"""CCLP with a=b (l=1): the torus metric g_ij=f^{-1}G_ij-f^2 omega_i omega_j is positive definite for all rho>=0 (off the axes) and so is the boundary value lim g_ij/rho.
 omega from solution.md (7.3) with Lambda=0, and the regularity conditions on the axes. Symbolic in a, s, rho, eta."""
import sympy as sp
r,e,a,s=sp.symbols('rho eta a s',positive=True); G=a*(1-e**2); F1=r*(1+s*r)
g=sp.Matrix([[F1,e*F1],[e*F1,e**2*F1+r*G]])
d=[lambda u: sp.diff(u,r)-e/r*sp.diff(u,e), lambda u: sp.diff(u,e)/r]
P=[sp.simplify(-sum(d[j](g[i,j]) for j in (0,1))/2) for i in (0,1)]; R=sp.factor(2*(d[0](P[0])+d[1](P[1]))); M=[[sp.simplify(d[i](P[j])) for j in (0,1)] for i in (0,1)]
lam=sp.simplify(sum(d[i](sum(g[i,j]*d[j](R) for j in (0,1))) for i in (0,1))/2-sp.Rational(8,3)*(M[0][0]*M[1][1]-M[0][1]*M[1][0])); tr=sp.simplify(R**2/4+lam)
finv=sp.factor(-R/24); print('f^{-1}=',finv)
A1=sp.simplify(d[1](R)*M[0][0]-d[0](R)*M[1][0]-d[1](tr)); A2=sp.simplify(d[1](R)*M[0][1]-d[0](R)*M[1][1]+d[0](tr)); assert A1==0 and A2==0   # Lambda=const=0
W=[[sp.simplify((R*M[j][i]-(tr if i==j else 0))/48) for i in (0,1)] for j in (0,1)]            # W[j][i]=d^j omega_i
u=sp.Function('u')(r); c=sp.symbols('c')
u1=sp.integrate(sp.apart(sp.simplify(W[0][0]+e*W[1][0]),r),r)+c; om=[u1,e*u1]                     # d_rho omega_i=W[0][i]+eta W[1][i]
sol=sp.solve(sp.simplify(d[1](om[1])-W[1][1]),c); assert len(sol)==1; om=[sp.factor(x.subs(c,sol[0])) for x in om]
assert all(sp.simplify(d[j](om[i])-W[j][i])==0 for i in (0,1) for j in (0,1)); print('omega_1=',om[0],' omega_2=eta*omega_1 (vanishes on m_1 at eta=1 and m_2 at eta=-1 because G and the axis condition hold)')
gt=[[sp.factor(finv*g[i,j]-om[i]*om[j]/finv**2) for j in (0,1)] for i in (0,1)]
gs=gt[0][0]; assert sp.simplify(gt[0][1]-e*gs)==0; gp=sp.factor(sp.simplify(gt[1][1]-e**2*gs)); print('g_sigma sigma=',gs); print('g_22-eta^2 g_11=',gp)
num,den=sp.fraction(sp.together(gs)); b=sp.symbols('b',positive=True)   # a=1/(1+b), b>0
pn=sp.Poly(sp.expand(sp.numer(sp.together(num.subs(a,1/(1+b))))),r,b,s); pd=sp.Poly(sp.expand(sp.numer(sp.together(den.subs(a,1/(1+b))))),r,b,s)
sg=lambda p: {int(sp.sign(c)) for c in p.coeffs()}
print('signs of the coefficients of numerator/denominator of g_sigma sigma for a=1/(1+b):',sg(pn),sg(pd)); assert sg(pn)==sg(pd) and len(sg(pn))==1
lim=sp.simplify(sp.limit(gs/r,r,sp.oo)); print('lim g_sigma sigma/rho =',lim,'; at rho=0:',sp.factor(gs.subs(r,0))); print('PASS')
