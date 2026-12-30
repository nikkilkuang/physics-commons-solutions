# Lemma 5.2(c): conformal formulas for N^2 dtau^2 + u^4|dx|^2, F_ij, E_tautau, 1-centre identity
import sympy as sp
from lin import lin_einstein
x=sp.symbols('x1:4'); t=sp.Symbol('t')
X=[t]+list(x)
u=sp.Function('u')(*x); Pf=sp.Function('P')(*x)
# exact Einstein tensor computed directly (nonlinear): 
def einstein(g,X):
    n=len(X); gi=g.inv()
    G=[[[sum(gi[i,l]*(sp.diff(g[l,j],X[m])+sp.diff(g[l,m],X[j])-sp.diff(g[j,m],X[l])) for l in range(n))/2 for m in range(n)] for j in range(n)] for i in range(n)]
    R=sp.zeros(n,n)
    for j in range(n):
        for m in range(j,n):
            e=0
            for i in range(n):
                e+=sp.diff(G[i][j][m],X[i])-sp.diff(G[i][j][i],X[m])
                for l in range(n):
                    e+=G[i][i][l]*G[l][j][m]-G[i][m][l]*G[l][j][i]
            R[j,m]=R[m,j]=sp.simplify(e)
    S=sum(gi[i,i]*R[i,i] for i in range(n))
    return R-S*g/2, R
N=Pf/u
g=sp.diag(N**2,u**4,u**4,u**4)
E,R=einstein(g,X)
lap=lambda h: sum(sp.diff(h,y,2) for y in x)
a=[sp.diff(u,y)/u for y in x]; b=[sp.diff(Pf,y)/Pf for y in x]
ok=True
for i in range(3):
    for j in range(i,3):
        d=1 if i==j else 0
        rhs=-(sp.diff(u,x[i],x[j])/u+sp.diff(Pf,x[i],x[j])/Pf)+3*(a[i]*b[j]+a[j]*b[i])+d*(lap(u)/u+lap(Pf)/Pf-2*sum(a[q]*b[q] for q in range(3)))
        ok&=sp.simplify(E[i+1,j+1]-rhs)==0
ok&=sp.simplify(E[0,0]-N**2*4*u**-5*lap(u))==0
print('conformal formulas (without the +3g term, which is 3u^4 delta and 3N^2):',ok)
# F_ij with psi=1+mp H, phi=1-mm H, H harmonic, mp=mu/(1-mu c), mm=mu/(1+mu c)
mu,c=sp.symbols('mu c'); H=sp.Function('H')(*x)
mp=mu/(1-mu*c); mm=mu/(1+mu*c)
psi=1+mp*H; phi=1-mm*H
ok=True
H33=-sp.diff(H,x[0],2)-sp.diff(H,x[1],2)
for i in range(3):
    for j in range(i,3):
        d=1 if i==j else 0
        F=E[i+1,j+1].subs(Pf,phi).subs(u,psi).doit().subs(sp.diff(H,x[2],2),H33)
        rhs=2*mp*mm*((H-c)*sp.diff(H,x[i],x[j])-3*sp.diff(H,x[i])*sp.diff(H,x[j])+d*sum(sp.diff(H,y)**2 for y in x)).subs(sp.diff(H,x[2],2),H33)/(psi*phi)
        ok&=sp.simplify(F-rhs)==0
print('F_ij formula:',ok)
# E_tautau for u=psi Phi^{-1/2}, N=N0 phi/psi, psi harmonic
rho2=sum(y**2 for y in x); Phi=1+rho2/4; N0=(1-rho2/4)/(1+rho2/4)
ps=sp.Function('psi')(*x); 
U=ps/sp.sqrt(Phi)
val=3+4*U**-5*lap(U)
val=val.subs(sp.diff(ps,x[2],2),-sp.diff(ps,x[0],2)-sp.diff(ps,x[1],2))
rhs=3*(1-ps**-4)-4*ps**-5*Phi*sum(sp.diff(ps,y)*sp.diff(Phi,y) for y in x)
print('E_tautau formula:',sp.simplify(val-rhs)==0)
# one centre
h=1/(2*sp.sqrt(rho2))
print('one-centre identity:',all(sp.simplify(h*sp.diff(h,x[i],x[j])-3*sp.diff(h,x[i])*sp.diff(h,x[j])+(1 if i==j else 0)*sum(sp.diff(h,y)**2 for y in x))==0 for i in range(3) for j in range(3)))
# decomposition K : check that for a=a1+a0 the quadratic form cross terms are bilinear : trivial
