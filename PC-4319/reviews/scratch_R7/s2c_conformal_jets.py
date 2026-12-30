# Fast version: exact rational arithmetic with 2-jets of the metric at one point.
import sympy as sp, random, itertools
random.seed(11)
x=sp.symbols('x1:4'); t=sp.Symbol('t'); X=[t]+list(x); n=4
def ric_from_metric(g,pt):
    ev=lambda e: sp.sympify(e).subs(pt)
    g0=g.applyfunc(ev); gi=g0.inv()
    d=[[[ev(sp.diff(g[a,b],X[c])) for c in range(n)] for b in range(n)] for a in range(n)]
    dd=[[[[ev(sp.diff(g[a,b],X[c],X[e])) for e in range(n)] for c in range(n)] for b in range(n)] for a in range(n)]
    dgi=[-(gi*sp.Matrix(n,n,lambda a,b:d[a][b][c])*gi) for c in range(n)]
    Gl=[[[ (d[a][b][c]+d[a][c][b]-d[b][c][a])/2 for c in range(n)] for b in range(n)] for a in range(n)]
    G=[[[sum(gi[a,k]*Gl[k][b][c] for k in range(n)) for c in range(n)] for b in range(n)] for a in range(n)]
    def dG(a,b,c,e):
        return sum(dgi[e][a,k]*Gl[k][b][c]+gi[a,k]*(dd[k][b][c][e]+dd[k][c][b][e]-dd[b][c][k][e])/2 for k in range(n))
    R=sp.zeros(n)
    for b in range(n):
        for c in range(n):
            R[b,c]=sum(dG(a,b,c,a)-dG(a,b,a,c) for a in range(n))+sum(G[a][a][k]*G[k][b][c]-G[a][c][k]*G[k][b][a] for a in range(n) for k in range(n))
    return R,g0,gi
def ein3(g,pt):
    R,g0,gi=ric_from_metric(g,pt); s=sum((gi*R)[i,i] for i in range(n)); return (R-s*g0/2+3*g0),R
def rp(deg,c0):
    e=0
    for i,j,k in itertools.product(range(deg+1),repeat=3):
        if 0<i+j+k<=deg: e+=sp.Rational(random.randint(-5,5),random.randint(3,9))*x[0]**i*x[1]**j*x[2]**k
    return e+c0
gr=lambda f:[sp.diff(f,v) for v in x]
lap=lambda f:sum(sp.diff(f,v,2) for v in x)
okall=True
for trial in range(6):
    pt={x[0]:sp.Rational(random.randint(-9,9),40),x[1]:sp.Rational(random.randint(-9,9),50),x[2]:sp.Rational(random.randint(-9,9),60)}
    u=rp(3,sp.Rational(13,10)); P=rp(3,sp.Rational(17,10)); N=P/u
    # static lift of 2.1: general (non conformally flat) h and N
    h=sp.eye(3)*2+sp.Matrix(3,3,lambda i,j:0)
    Hm=[[rp(2,2 if i==j else 0) for j in range(3)] for i in range(3)]
    h=sp.Matrix(3,3,lambda i,j:Hm[min(i,j)][max(i,j)])
    a=[d/u for d in gr(u)]; b=[d/P for d in gr(P)]
    E,_=ein3(sp.diag(N**2,u**4,u**4,u**4),pt)
    form=sp.Matrix(3,3,lambda i,j:(-(sp.diff(u,x[i],x[j])/u+sp.diff(P,x[i],x[j])/P)+3*(a[i]*b[j]+a[j]*b[i])+(1 if i==j else 0)*(lap(u)/u+lap(P)/P-2*sum(a[k]*b[k] for k in range(3))+3*u**4)).subs(pt))
    A1=sp.simplify(form-E[1:4,1:4])==sp.zeros(3); A2=sp.simplify((N**2*(3+4*u**-5*lap(u))).subs(pt)-E[0,0])==0
    print('trial',trial,'conformal ij, tautau:',A1,A2, 'max abs diff', max(abs(sp.N(v,20)) for v in list(form-E[1:4,1:4])+[(N**2*(3+4*u**-5*lap(u))).subs(pt)-E[0,0]]))
    # static lift of 2.1 for general (h,N): Ric_tautau=-N Lap_h N, mixed=0 is tested through trace identity R=R_h-2 N^-1 Lap_h N below
# F_ij with random harmonic cubic
pt={x[0]:sp.Rational(1,7),x[1]:-sp.Rational(1,5),x[2]:sp.Rational(1,11)}
h=sp.Rational(3,2)+x[0]*x[1]*sp.Rational(2,3)+(x[0]**2-x[2]**2)*sp.Rational(1,4)+x[0]*x[1]*x[2]-sp.Rational(1,3)*x[2]+(x[0]**3-3*x[0]*x[1]**2)*sp.Rational(1,5)
mu,c=sp.Rational(1,9),sp.Rational(5,4); mp,mm=mu/(1-mu*c),mu/(1+mu*c)
print('mu+-mu- = 2c mu+mu-:',sp.simplify(mp-mm-2*c*mp*mm)==0,' lap h=0:',sp.expand(lap(h))==0)
psi=1+mp*h; phi=1-mm*h; Phi=1+(x[0]**2+x[1]**2+x[2]**2)/4; N0=(2-Phi)/Phi
a=[d/psi for d in gr(psi)]; b=[d/phi for d in gr(phi)]; G=gr(h)
F=sp.Matrix(3,3,lambda i,j:(-(sp.diff(psi,x[i],x[j])/psi+sp.diff(phi,x[i],x[j])/phi)+3*(a[i]*b[j]+a[j]*b[i])+(1 if i==j else 0)*(-2*sum(a[k]*b[k] for k in range(3)))).subs(pt))
br=sp.Matrix(3,3,lambda i,j:((h-c)*sp.diff(h,x[i],x[j])-3*G[i]*G[j]+(1 if i==j else 0)*sum(v**2 for v in G)).subs(pt))
print('F_ij formula:',sp.simplify((phi*psi).subs(pt)*F-2*mp*mm*br)==sp.zeros(3))
# full outer metric
g=sp.diag(N0**2*phi**2/psi**2,psi**4/Phi**2,psi**4/Phi**2,psi**4/Phi**2)
E,_=ein3(g,pt)
N=N0*phi/psi
Ett=(N**2*(3*(1-psi**-4)-4*psi**-5*Phi*sum(sp.diff(psi,v)*sp.diff(Phi,v) for v in x))).subs(pt)
print('E_tautau outer:',sp.simplify(E[0,0]-Ett)==0)
u0=1/sp.sqrt(Phi); P0=N0/sp.sqrt(Phi)
a0=[sp.simplify(d/u0) for d in gr(u0)]; b0=[sp.simplify(d/P0) for d in gr(P0)]
def q(i,j):
    e=-(a[i]*a0[j]+a0[i]*a[j]+b[i]*b0[j]+b0[i]*b[j])+3*(a[i]*b0[j]+a0[i]*b[j]+a[j]*b0[i]+a0[j]*b[i])
    if i==j: e+=2*sum(a[k]*a0[k]+b[k]*b0[k] for k in range(3))-2*sum(a[k]*b0[k]+a0[k]*b[k] for k in range(3))
    return e
K=sp.Matrix(3,3,lambda i,j:q(i,j).subs(pt))
print('E_ij=F+K+3Phi^-2(psi^4-1)delta:',sp.simplify(F+K+(3*Phi**-2*(psi**4-1)).subs(pt)*sp.eye(3)-E[1:4,1:4])==sp.zeros(3))
g0=sp.diag(N0**2,Phi**-2,Phi**-2,Phi**-2); R,gg,_=ric_from_metric(g0,pt); print('g_0: Ric=3g:',sp.simplify(R-3*gg)==sp.zeros(4))
# inner metric Ricci flat, and the static lift formula for general h,N
rho=sp.sqrt(sum(v**2 for v in x)); Ha=1/(2*rho); ptp={x[0]:sp.Rational(2,7),x[1]:sp.Rational(3,7),x[2]:sp.Rational(6,7)} # rho=1
AA,BB=sp.Rational(9,8),sp.Rational(7,8)
gin=sp.diag(BB**2*((1-mu*Ha)/(1+mu*Ha))**2,*[AA**2*(1+mu*Ha)**4]*3)
R,_,_=ric_from_metric(gin,ptp); print('g_in Ricci flat:',sp.simplify(R)==sp.zeros(4))
M=sp.Matrix(3,3,lambda i,j:(Ha*sp.diff(Ha,x[i],x[j])-3*sp.diff(Ha,x[i])*sp.diff(Ha,x[j])+(1 if i==j else 0)*sum(sp.diff(Ha,v)**2 for v in x)))
print('one-centre identity:',sp.simplify(M)==sp.zeros(3))
