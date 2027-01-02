# checks (1.2),(1.3),(1.5)-type identities on an axisymmetric surface in Schwarzschild (numerical quadrature, mpmath)
# surface: isotropic radius rho = f(theta); "A_F" is replaced by an arbitrary symmetric tensor A0 with tr A0 = H and
# |A0|^2 = H^2 - 2K, div A0 = dH only in the flat case; so the parts of the identities that contain only A_M, K are tested.
import sympy as sp
th,ph,r,m=sp.symbols('theta phi r m',positive=True)
x=[r,th,ph]
psi=1+m/(2*r); u=(1-m/(2*r))/psi
g=sp.diag(psi**4,psi**4*r**2,psi**4*r**2*sp.sin(th)**2); gi=g.inv()
def chris(g,gi,x):
    n=len(x)
    return [[[sp.simplify(sum(gi[i,l]*(sp.diff(g[l,j],x[k])+sp.diff(g[l,k],x[j])-sp.diff(g[j,k],x[l])) for l in range(n))/2) for k in range(n)] for j in range(n)] for i in range(n)]
G=chris(g,gi,x)
def hess(f):
    return sp.Matrix(3,3,lambda i,j: sp.diff(f,x[i],x[j])-sum(G[k][i][j]*sp.diff(f,x[k]) for k in range(3)))
def ricci(G,x):
    n=len(x)
    def R(j,k):
        return sum(sp.diff(G[i][j][k],x[i])-sp.diff(G[i][j][i],x[k])+sum(G[i][i][l]*G[l][j][k]-G[i][k][l]*G[l][j][i] for l in range(n)) for i in range(n))
    return sp.Matrix(n,n,lambda j,k: sp.simplify(R(j,k)))
Ric=ricci(G,x)
print('static vacuum:', sp.simplify(hess(u)-u*Ric)==sp.zeros(3,3), sp.simplify(sum(gi[i,i]*hess(u)[i,i] for i in range(3)))==0)
# surface r=f(theta)
f=2+sp.Rational(3,10)*sp.cos(th)+sp.Rational(1,5)*sp.cos(2*th)
mm=sp.Rational(1,2)
P=r-f
dP=sp.Matrix([sp.diff(P,xx) for xx in x])
nrm=sp.sqrt(sum(gi[i,i]*dP[i]**2 for i in range(3)))
nu_low=dP/nrm; nu=gi*nu_low
# tangent vectors
e=[sp.Matrix([sp.diff(f,th),1,0]),sp.Matrix([0,0,1])]
# A(X,Y)=Hess P(X,Y)/|dP| on tangent vectors
HP=hess(P)
sub={r:f,m:mm}
A=sp.Matrix(2,2,lambda a,b:(e[a].T*HP*e[b])[0]/nrm).subs(sub)
gam=sp.Matrix(2,2,lambda a,b:(e[a].T*g*e[b])[0]).subs(sub)
uS=u.subs(sub)
un=(sum(nu[i]*sp.diff(u,x[i]) for i in range(3))).subs(sub)
Rnn=((nu.T*Ric*nu)[0]).subs(sub)
Rnt=((nu.T*Ric*e[0])[0]).subs(sub)
import mpmath as mp
mp.mp.dps=30
L=lambda ex: sp.lambdify(th,ex,'mpmath')
g11,g22=L(gam[0,0]),L(gam[1,1]); a11,a22=L(A[0,0]),L(A[1,1]); Us,Un,Nn,Nt=L(uS),L(un),L(Rnn),L(Rnt)
d=lambda F,t: mp.diff(F,t)
def K(t):
    E=lambda s: mp.sqrt(g11(s)); Gm=lambda s: mp.sqrt(g22(s))
    return -d(lambda s: d(Gm,s)/E(s),t)/(E(t)*Gm(t))
def Hh(t): return a11(t)/g11(t)+a22(t)/g22(t)
def A2(t): return (a11(t)/g11(t))**2+(a22(t)/g22(t))**2
def lap(F,t):
    return d(lambda s: mp.sqrt(g22(s)/g11(s))*d(F,s),t)/mp.sqrt(g11(t)*g22(t))
mx=[0]*4
for t in [mp.mpf('0.4'),mp.mpf('0.9'),mp.mpf('1.5'),mp.mpf('2.2'),mp.mpf('2.8')]:
    e1=Nn(t)-((Hh(t)**2-A2(t))/2-K(t))                         # Gauss
    e2=lap(Us,t)+Hh(t)*Un(t)+Us(t)*Nn(t)                       # (1.2): Lap u + H u_n = -u Ric(n,n)
    e3=Us(t)*Nt(t)-(d(Un,t)-a11(t)/g11(t)*d(Us,t))             # (1.3)
    # Codazzi: div A (e_theta) - H' = Ric(n,e_theta);  div A_1 = (1/sqrt(g)) d(sqrt(g) A^1_1) - A^2_2 * (1/2) d log g22 - A^1_1 (1/2) dlog g11
    sg=lambda s: mp.sqrt(g11(s)*g22(s))
    k1=lambda s: a11(s)/g11(s); k2=lambda s: a22(s)/g22(s)
    dv=d(lambda s: sg(s)*k1(s),t)/sg(t)-k1(t)*d(g11,t)/(2*g11(t))-k2(t)*d(g22,t)/(2*g22(t))
    e4=dv-d(Hh,t)-Nt(t)
    for i,v in enumerate([e1,e2,e3,e4]): mx[i]=max(mx[i],abs(v))
print('max errors Gauss,(1.2),(1.3),Codazzi:',[mp.nstr(v,3) for v in mx])
# (1.5) with chi=1, V:=-Ric(n,n)
area=lambda t: 2*mp.pi*mp.sqrt(g11(t)*g22(t))
q=lambda F: mp.quad(F,[mp.mpf('1e-9'),0.5,1,1.5,2,2.5,mp.pi-mp.mpf('1e-9')])
mp.mp.dps=20
lhs2=q(lambda t: area(t)*Hh(t)*Un(t)**2/Us(t))
gr2=lambda t: d(Us,t)**2/g11(t)
rhs=q(lambda t: area(t)*(2*Un(t)*(-Nn(t))-Un(t)*gr2(t)/Us(t)**2+a11(t)/g11(t)*gr2(t)/Us(t)))
# bulk: u|Ric|^2 in Schwarzschild outside r=f
Ric2=sp.simplify(sum((gi[i,i]*Ric[i,i])**2 for i in range(3)))
dens=sp.simplify((u*Ric2*psi**6*r**2)).subs(m,mm)
I=sp.lambdify(r,dens,'mpmath')
ff=sp.lambdify(th,f,'mpmath')
bulk=q(lambda t: 2*mp.pi*mp.sin(t)*mp.quad(I,[ff(t),5,20,100,mp.inf]))
print('(1.5) chi=1: lhs',mp.nstr(bulk+lhs2,12),' rhs',mp.nstr(rhs,12))
