# (A.2)-(A.6) for arbitrary positive N,u,rho of (r,c,ph), c=cos(theta): exact rational 2-jets, brute-force Ricci.
import sympy as sp, random, itertools
random.seed(5)
t,r,c,p=sp.symbols('t r c p'); X=[t,r,c,p]
def ric(g,pt,X):
    n=len(X); ev=lambda e: sp.sympify(e).subs(pt)
    g0=g.applyfunc(ev); gi=g0.inv()
    d=[[[ev(sp.diff(g[a,b],X[k])) for k in range(n)] for b in range(n)] for a in range(n)]
    dd=[[[[ev(sp.diff(g[a,b],X[k],X[e])) for e in range(n)] for k in range(n)] for b in range(n)] for a in range(n)]
    dgi=[-(gi*sp.Matrix(n,n,lambda a,b:d[a][b][k])*gi) for k in range(n)]
    Gl=[[[ (d[a][b][k]+d[a][k][b]-d[b][k][a])/2 for k in range(n)] for b in range(n)] for a in range(n)]
    G=[[[sum(gi[a,m]*Gl[m][b][k] for m in range(n)) for k in range(n)] for b in range(n)] for a in range(n)]
    def dG(a,b,k,e): return sum(dgi[e][a,m]*Gl[m][b][k]+gi[a,m]*(dd[m][b][k][e]+dd[m][k][b][e]-dd[b][k][m][e])/2 for m in range(n))
    R=sp.zeros(n)
    for b in range(n):
        for k in range(n):
            R[b,k]=sum(dG(a,b,k,a)-dG(a,b,a,k) for a in range(n))+sum(G[a][a][m]*G[m][b][k]-G[a][k][m]*G[m][b][a] for a in range(n) for m in range(n))
    return R,g0,gi,G
def rp(c0,deg=3):
    e=0
    for i,j,k in itertools.product(range(deg+1),repeat=3):
        if 0<i+j+k<=deg: e+=sp.Rational(random.randint(-4,4),random.randint(4,12))*r**i*c**j*p**k
    return e+c0
Om=sp.diag(1/(1-c**2),1-c**2); Y2=[c,p]
def sph(rho2,pt):
    # metric rho2*Omega on Sigma: Ricci scalar etc
    R,g0,gi,G=ric(rho2*Om,pt,Y2); return sum((gi*R)[i,i] for i in range(2)),g0,gi,G
for trial in range(3):
    pt={r:sp.Rational(random.randint(1,9),20),c:sp.Rational(random.randint(-9,9),20),p:sp.Rational(random.randint(-9,9),20)}
    N,u,rho=rp(2),rp(3),rp(2)
    ev=lambda e:sp.sympify(e).subs(pt)
    g=sp.diag(N**2,u**2,rho**2*Om[0,0],rho**2*Om[1,1]); h=g[1:,1:]
    R4,g0,gi,_=ric(g,pt,X); s4=sum((gi*R4)[i,i] for i in range(4)); Ein=R4-s4*g0/2
    R3,h0,hi,_=ric(h,pt,X[1:]); Rh=sum((hi*R3)[i,i] for i in range(3))
    RS,s0,si,GS=sph(rho**2,pt)
    def HessS(F): return sp.Matrix(2,2,lambda i,j:ev(sp.diff(F,Y2[i],Y2[j]))-sum(GS[k][i][j]*ev(sp.diff(F,Y2[k])) for k in range(2)))
    def LapS(F): H=HessS(F); return sum((si*H)[i,i] for i in range(2))
    nu=lambda F: sp.diff(F,r)/u
    k0=nu(sp.log(N)); k1=nu(sp.log(rho))
    A2a=sp.simplify(Ein[0,0]+ev(N**2)*Rh/2)==0
    A2b=sp.simplify(Rh-(RS-6*ev(k1)**2-4*ev(nu(k1))-2*LapS(u)/ev(u)))==0
    A3=sp.simplify(Ein[1,1]/ev(u)**2-(2*ev(k0)*ev(k1)+ev(k1)**2-RS/2+LapS(N)/ev(N)))==0
    A4=[sp.simplify(R4[1,2+i]/ev(u)-(-ev(sp.diff(k0+k1,Y2[i]))-(ev(k0)-ev(k1))*ev(sp.diff(sp.log(N),Y2[i]))))==0 for i in range(2)]
    M=R4[2:,2:]+HessS(N)/ev(N)+HessS(u)/ev(u); O0=Om.applyfunc(ev)
    A5=sp.simplify(M[0,1])==0 and sp.simplify(M[0,0]/O0[0,0]-M[1,1]/O0[1,1])==0
    # Section 2.1: Ric_tautau=-N Lap_h N, Ric_ij=Ric_h-N^-1 Hess_h N, mixed 0
    _,_,_,G3=ric(h,pt,X[1:]); X3=X[1:]
    HN=sp.Matrix(3,3,lambda i,j:ev(sp.diff(N,X3[i],X3[j]))-sum(G3[k][i][j]*ev(sp.diff(N,X3[k])) for k in range(3)))
    s21=(sp.simplify(R4[1:,1:]-R3+HN/ev(N))==sp.zeros(3), sp.simplify(R4[0,0]+ev(N)*sum((hi*HN)[i,i] for i in range(3)))==0, all(sp.simplify(R4[0,i])==0 for i in (1,2,3)))
    print('trial',trial,'(A.2)',A2a,A2b,'(A.3)',A3,'(A.4)',A4,'(A.5)',A5,' Section 2.1:',s21,flush=True)
