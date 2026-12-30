# Own brute-force check of: the static lift of Section 2.1, the two conformal formulas (Appendix B / Lemma 5.2(c)),
# the formula for F_ij, for E_tautau, the one-centre identity, and mu_+-mu_-=2c mu_+ mu_-.
# Method: random polynomial u,P (hence arbitrary jets) on R^3, full 4d Ricci from Christoffel symbols, evaluated at random rational points.
import sympy as sp, random, itertools
random.seed(7)
x=sp.symbols('x1:4'); t=sp.Symbol('t'); X=[t]+list(x)
def ricci4(g):
    n=4; gi=g.inv()
    dg=[[[sp.diff(g[a,b],X[c]) for c in range(n)] for b in range(n)] for a in range(n)]
    Gam=[[[sp.together(sum(gi[a,d]*(dg[d][b][c]+dg[d][c][b]-dg[b][c][d]) for d in range(n))/2) for c in range(n)] for b in range(n)] for a in range(n)]
    R=sp.zeros(n)
    for b in range(n):
        for c in range(b,n):
            e=0
            for a in range(n):
                e+=sp.diff(Gam[a][b][c],X[a])-sp.diff(Gam[a][b][a],X[c])
                for d in range(n):
                    e+=Gam[a][a][d]*Gam[d][b][c]-Gam[a][c][d]*Gam[d][b][a]
            R[b,c]=e; R[c,b]=e
    return R,gi
def rp(deg=3,c0=None):
    e=0
    for i,j,k in itertools.product(range(deg+1),repeat=3):
        if i+j+k<=deg: e+=sp.Rational(random.randint(-5,5),random.randint(3,9))*x[0]**i*x[1]**j*x[2]**k
    if c0 is not None: e=e-e.subs({v:0 for v in x})+c0
    return e
pt={x[0]:sp.Rational(1,7),x[1]:-sp.Rational(1,5),x[2]:sp.Rational(1,11)}
delta=sp.eye(3)
u=rp(3,sp.Rational(13,10)); P=rp(3,sp.Rational(17,10)); N=P/u
g=sp.diag(N**2,u**4,u**4,u**4)
R,gi=ricci4(g)
Rn=R.subs(pt); gn=g.subs(pt); gin=gi.subs(pt)
Rs=sum(gin[i,i]*Rn[i,i] for i in range(4))
E=(Rn-Rs*gn/2+3*gn)
gr=lambda f:[sp.diff(f,v) for v in x]
H=lambda f:sp.Matrix(3,3,lambda i,j:sp.diff(f,x[i],x[j]))
a=[(d/u) for d in gr(u)]; b=[(d/P) for d in gr(P)]
lapu=sum(sp.diff(u,v,2) for v in x); lapP=sum(sp.diff(P,v,2) for v in x)
form=sp.Matrix(3,3,lambda i,j: -(H(u)[i,j]/u+H(P)[i,j]/P)+3*(a[i]*b[j]+a[j]*b[i])+(1 if i==j else 0)*(lapu/u+lapP/P-2*sum(a[k]*b[k] for k in range(3))+3*u**4)).subs(pt)
print('conformal formula ij exact:',sp.simplify(form-E[1:4,1:4])==sp.zeros(3))
print('conformal formula tautau exact:',sp.simplify((N**2*(3+4*u**-5*lapu)).subs(pt)-E[0,0])==0)
# F_ij for harmonic H (random harmonic polynomial + exact pole)
h=sp.Rational(3,2)+x[0]*x[1]*sp.Rational(2,3)+(x[0]**2-x[2]**2)*sp.Rational(1,4)+x[0]*x[1]*x[2]-sp.Rational(1,3)*x[2]+ (x[0]**3-3*x[0]*x[1]**2)*sp.Rational(1,5)
assert sp.simplify(sum(sp.diff(h,v,2) for v in x))==0
mu,c=sp.Rational(1,9),sp.Rational(5,4)
mp,mm=mu/(1-mu*c),mu/(1+mu*c)
print('mu+-mu-=2c mu+ mu-:',mp-mm==2*c*mp*mm)
psi=1+mp*h; phi=1-mm*h
u=psi;P=phi
a=[(d/u) for d in gr(u)]; b=[(d/P) for d in gr(P)]
Fij=sp.Matrix(3,3,lambda i,j: -(H(u)[i,j]/u+H(P)[i,j]/P)+3*(a[i]*b[j]+a[j]*b[i])+(1 if i==j else 0)*(-2*sum(a[k]*b[k] for k in range(3))))
G=gr(h)
br=sp.Matrix(3,3,lambda i,j:(h-c)*sp.diff(h,x[i],x[j])-3*G[i]*G[j]+(1 if i==j else 0)*sum(v**2 for v in G))
print('F_ij exact:',sp.simplify(phi*psi*Fij-2*mp*mm*br)==sp.zeros(3))
# E_tautau and E_ij for the outer metric
Phi=1+(x[0]**2+x[1]**2+x[2]**2)/4; N0=(2-Phi)/Phi
u=psi/sp.sqrt(Phi); P=phi*N0/sp.sqrt(Phi); N=P/u
g=sp.diag(N**2,u**4,u**4,u**4)
R,gi=ricci4(g); Rn=R.subs(pt); gn=g.subs(pt); gin=gi.subs(pt)
Rs=sum(gin[i,i]*Rn[i,i] for i in range(4)); E=(Rn-Rs*gn/2+3*gn)
Ett=(N**2*(3*(1-psi**-4)-4*psi**-5*Phi*sum(sp.diff(psi,v)*sp.diff(Phi,v) for v in x))).subs(pt)
print('E_tautau for outer metric exact:',sp.simplify(E[0,0]-Ett)==0)
ap=[sp.diff(psi,v)/psi for v in x]; bp=[sp.diff(phi,v)/phi for v in x]
a0=[sp.diff(sp.log(Phi**sp.Rational(-1,2)),v) for v in x]; b0=[sp.diff(sp.log(N0*Phi**sp.Rational(-1,2)),v) for v in x]
K=sp.Matrix(3,3,lambda i,j: -(2*0) ) 
# K_ij: cross terms of the expression -(a_i a_j + b_i b_j) +3(a_i b_j+a_j b_i) + delta(|a|^2+|b|^2-2a.b)
def q(a,b,a2,b2,i,j):
    e=-(a[i]*a2[j]+a2[i]*a[j]+b[i]*b2[j]+b2[i]*b[j])+3*(a[i]*b2[j]+a2[i]*b[j]+a[j]*b2[i]+a2[j]*b[i])
    if i==j: e+=2*sum(a[k]*a2[k]+b[k]*b2[k] for k in range(3))-2*sum(a[k]*b2[k]+a2[k]*b[k] for k in range(3))
    return e
K=sp.Matrix(3,3,lambda i,j:q(ap,bp,a0,b0,i,j))
tot=(Fij+K+3*Phi**-2*(psi**4-1)*delta).subs(pt)
print('E_ij=F+K+3Phi^-2(psi^4-1)delta exact:',sp.simplify(tot-E[1:4,1:4])==sp.zeros(3))
# one centre
z=x; rr=sp.sqrt(sum(v**2 for v in z)); Ha=1/(2*rr)
M=sp.Matrix(3,3,lambda i,j:Ha*sp.diff(Ha,z[i],z[j])-3*sp.diff(Ha,z[i])*sp.diff(Ha,z[j])+(1 if i==j else 0)*sum(sp.diff(Ha,v)**2 for v in z))
print('one-centre identity:',sp.simplify(M)==sp.zeros(3))
# de Sitter: Ric=3g
u=1/sp.sqrt(Phi);N=N0
R,gi=ricci4(sp.diag(N**2,u**4,u**4,u**4)); print('g_0 Einstein:',sp.simplify(R-3*sp.diag(N**2,u**4,u**4,u**4))==sp.zeros(4))
