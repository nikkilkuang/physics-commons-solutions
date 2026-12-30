"""R5 script 3: Appendix B formulas by full 4D Ricci tensor of N^2 dtau^2 + u^4|dx|^2 with polynomial u,P (exact rational jets);
 F_ij, E_tautau, E_ij decomposition and one-centre identity."""
import sympy as sp, random, itertools
x=sp.symbols('x1:4',real=True); tau=sp.symbols('tau')
random.seed(11)
def christ(g,X):
    n=len(X); gi=g.inv()
    return [[[sum(gi[c,d]*(sp.diff(g[b,d],X[a])+sp.diff(g[a,d],X[b])-sp.diff(g[a,b],X[d])) for d in range(n))/2 for b in range(n)] for a in range(n)] for c in range(n)]
def ricci(g,X):
    n=len(X); G=christ(g,X); R=sp.zeros(n,n)
    for a in range(n):
        for b in range(a,n):
            R[a,b]=sum(sp.diff(G[c][a][b],X[c])-sp.diff(G[c][a][c],X[b]) for c in range(n))+sum(G[c][c][d]*G[d][a][b]-G[c][b][d]*G[d][a][c] for c in range(n) for d in range(n)); R[b,a]=R[a,b]
    return R
def rp():
    e=sp.Rational(random.randint(7,15),5)
    for d in (1,2):
        for c in itertools.combinations_with_replacement(range(3),d):
            t=sp.Rational(random.randint(-7,7),random.randint(3,9))
            for i in c: t*=x[i]
            e+=t
    return e
sub={x[0]:sp.Rational(1,7),x[1]:sp.Rational(-2,9),x[2]:sp.Rational(1,5)}
for trial in range(2):
    u,P=rp(),rp(); N=P/u
    g=sp.diag(N**2,u**4,u**4,u**4); X=[tau]+list(x)
    Ric=ricci(g,X).applyfunc(lambda e: sp.nsimplify(e.subs(sub))); gn=g.subs(sub)
    R=sum(Ric[i,i]/gn[i,i] for i in range(4)); EE=Ric-R*gn/2+3*gn
    a=[sp.diff(u,v)/u for v in x]; b=[sp.diff(P,v)/P for v in x]
    lapu=sum(sp.diff(u,v,2) for v in x); lapP=sum(sp.diff(P,v,2) for v in x)
    F=sp.Matrix(3,3,lambda i,j: -(sp.diff(u,x[i],x[j])/u+sp.diff(P,x[i],x[j])/P)+3*(a[i]*b[j]+a[j]*b[i])+(1 if i==j else 0)*(lapu/u+lapP/P-2*sum(a[k]*b[k] for k in range(3))+3*u**4))
    d1=sp.Matrix(3,3,lambda i,j: sp.nsimplify(EE[1+i,1+j]-F[i,j].subs(sub))); d2=sp.nsimplify(EE[0,0]-(N**2*(3+4*lapu/u**5)).subs(sub))
    print('trial',trial,'ij:',d1==sp.zeros(3,3),'tautau:',d2==0)
# F_ij for psi,phi harmonic
H=sp.Function('H')(*x); mp,mm,mu,c=sp.symbols('mu_p mu_m mu c',positive=True)
psi=1+mp*H; phi=1-mm*H
ok=[]
for i in range(3):
    for j in range(i,3):
        d=1 if i==j else 0
        expr=-(phi*sp.diff(psi,x[i],x[j])+psi*sp.diff(phi,x[i],x[j]))+3*(sp.diff(psi,x[i])*sp.diff(phi,x[j])+sp.diff(psi,x[j])*sp.diff(phi,x[i]))-2*d*sum(sp.diff(psi,v)*sp.diff(phi,v) for v in x)
        tgt=2*mp*mm*((H-c)*sp.diff(H,x[i],x[j])-3*sp.diff(H,x[i])*sp.diff(H,x[j])+d*sum(sp.diff(H,v)**2 for v in x))
        e=(expr-tgt).subs({mp:mu/(1-mu*c),mm:mu/(1+mu*c)}).doit()
        ok.append(sp.simplify(e)==0)
print('phi psi F_ij:',all(ok), ' mu_+-mu_-=2c mu_+mu_-:',sp.simplify(mu/(1-mu*c)-mu/(1+mu*c)-2*c*mu**2/(1-mu**2*c**2))==0)
r2=sum(v**2 for v in x); Phi=1+r2/4
print('3+4Phi^{5/2}Lap Phi^{-1/2}=0:',sp.simplify(3+4*Phi**sp.Rational(5,2)*sum(sp.diff(Phi**sp.Rational(-1,2),v,2) for v in x))==0)
q=sp.Function('q')(*x)  # psi, harmonic imposed
uu=q*Phi**sp.Rational(-1,2)
lapuu=sum(sp.diff(uu,v,2) for v in x)-Phi**sp.Rational(-1,2)*sum(sp.diff(q,v,2) for v in x)
lhs=3+4*lapuu/uu**5; rhs=3*(1-q**-4)-4*q**-5*Phi*sum(sp.diff(q,v)*sp.diff(Phi,v) for v in x)
print('E_tautau formula:',sp.simplify(lhs-rhs)==0)
h=1/(2*sp.sqrt(r2))
print('one centre:',all(sp.simplify(h*sp.diff(h,x[i],x[j])-3*sp.diff(h,x[i])*sp.diff(h,x[j])+(1 if i==j else 0)*sum(sp.diff(h,v)**2 for v in x))==0 for i in range(3) for j in range(3)))
# de Sitter: g0 solves Ein+3g=0 in the (u,P) form
u0=Phi**sp.Rational(-1,2); P0=(1-r2/4)/Phi*u0
a=[sp.diff(u0,v)/u0 for v in x]; b=[sp.diff(P0,v)/P0 for v in x]
print('g0 zero:',all(sp.simplify(-(sp.diff(u0,x[i],x[j])/u0+sp.diff(P0,x[i],x[j])/P0)+3*(a[i]*b[j]+a[j]*b[i])+(1 if i==j else 0)*(sum(sp.diff(u0,v,2) for v in x)/u0+sum(sp.diff(P0,v,2) for v in x)/P0-2*sum(a[k]*b[k] for k in range(3))+3*u0**4))==0 for i in range(3) for j in range(i,3)))
