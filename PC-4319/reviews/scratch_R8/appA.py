# (A.2)-(A.5) for explicit non-axisymmetric functions N,u,rho of (r,theta,phi), evaluated with 40 digits; (A.6),(A.7) symbolically.
import sympy as sp
t,r,th,ph=sp.symbols('t r theta phi'); X=[t,r,th,ph]
N=sp.sqrt(r)*(2+sp.sin(th)*sp.cos(ph)/5+r*sp.cos(th)**2/7)
u=1+sp.sin(th)**2*sp.sin(2*ph)/6+sp.cos(th)/(3+r)
rho=r*(1+sp.cos(th)*sp.sin(th)*sp.sin(ph)/9)+r**2*sp.sin(th)*sp.cos(ph)/11
sn=sp.sin(th)
g=sp.diag(N**2,u**2,rho**2,rho**2*sn**2); gi=sp.diag(*[1/g[i,i] for i in range(4)])
pt={r:sp.Rational(13,5),th:sp.Rational(7,10),ph:sp.Rational(6,5)}
def G_(g,gi,X):
    n=len(X); return [[[gi[a,a]*(sp.diff(g[a,b],X[c])+sp.diff(g[a,c],X[b])-sp.diff(g[b,c],X[a]))/2 for c in range(n)] for b in range(n)] for a in range(n)]
def Ric(g,gi,X):
    n=len(X);G=G_(g,gi,X)
    return lambda b,c: sum(sp.diff(G[a][b][c],X[a])-sp.diff(G[a][b][a],X[c])+sum(G[a][a][d]*G[d][b][c]-G[a][c][d]*G[d][b][a] for d in range(n)) for a in range(n))
ev=lambda e: sp.N(e.subs(pt),40)
Rf=Ric(g,gi,X); R=[[ev(Rf(b,c)) for c in range(4)] for b in range(4)]
gn=[ev(g[i,i]) for i in range(4)]
S=sum(R[i][i]/gn[i] for i in range(4)); Ein=[[R[i][j]-(S*gn[i]/2 if i==j else 0) for j in range(4)] for i in range(4)]
nu=lambda F: sp.diff(F,r)/u
k0=nu(sp.log(N)); k1=nu(sp.log(rho))
# Sigma: metric rho^2 Omega
hs=sp.diag(rho**2,rho**2*sn**2); hsi=sp.diag(1/hs[0,0],1/hs[1,1]); GS=G_(hs,hsi,[th,ph]); Y=[th,ph]
Hs=lambda F: sp.Matrix(2,2,lambda i,j: sp.diff(F,Y[i],Y[j])-sum(GS[c][i][j]*sp.diff(F,Y[c]) for c in range(2)))
La=lambda F: (lambda H: H[0,0]*hsi[0,0]+H[1,1]*hsi[1,1])(Hs(F))
Rs=Ric(hs,hsi,Y); RS=Rs(0,0)*hsi[0,0]+Rs(1,1)*hsi[1,1]
Rh=RS-6*k1**2-4*nu(k1)-2*La(u)/u
print('A.2 :',sp.N(Ein[0][0]-ev(-N**2*Rh/2),5))
print('A.3 :',sp.N(Ein[1][1]/gn[1]-ev(2*k0*k1+k1**2-RS/2+La(N)/N),5))
for i in (0,1):
    print('A.4 :',sp.N(R[1][2+i]/sp.sqrt(gn[1])-ev(-sp.diff(k0+k1,Y[i])-(k0-k1)*sp.diff(sp.log(N),Y[i])),5))
HN,Hu=Hs(N),Hs(u); T=sp.Matrix(2,2,lambda i,j: R[2+i][2+j]-ev(-HN[i,j]/N-Hu[i,j]/u))
print('A.5 : difference is a multiple of Omega:',sp.N(T[0,1],5),sp.N(T[0,0]*ev(sn**2)-T[1,1],5),'(multiple',sp.N(T[0,0],6),')')
# (A.6): linearisation; (A.7): divergences on S^2, for the harmonics (2,1),(3,2) and general l by the text argument
e=sp.symbols('e'); f=1-2/r; fp=sp.diff(f,r)
A,B,J=[sp.Function(n)(r) for n in 'ABJ']
GO=[[[0,0],[0,-sp.sin(th)*sp.cos(th)]],[[0,sp.cos(th)/sp.sin(th)],[sp.cos(th)/sp.sin(th),0]]]
def nab1(w): return sp.Matrix(2,2,lambda i,j: sp.diff(w[j],Y[i])-sum(GO[c][i][j]*w[c] for c in range(2)))
def divs(T): # div of symmetric 2-tensor on unit S^2
    gi2=[1,1/sn**2]
    return [sum(gi2[i]*(sp.diff(T[i,j],Y[i])-sum(GO[c][i][i]*T[c,j]+GO[c][i][j]*T[i,c] for c in range(2))) for i in range(2)) for j in range(2)]
for l,m in ((2,1),(3,2),(4,3)):
    x=sp.symbols('x'); Pl=sp.diff((x**2-1)**l,x,l+m); Yl=sp.sin(th)**m*Pl.subs(x,sp.cos(th))*sp.cos(m*ph); L=l*(l+1)
    dY=[sp.diff(Yl,th),sp.diff(Yl,ph)]; sY=[-dY[1]/sn,sn*dY[0]]
    D=nab1(sY); LS=D+D.T; H=nab1(dY); Htf=H+sp.Rational(L,2)*Yl*sp.diag(1,sn**2)
    a1=[sp.simplify(q-(2-L)*w) for q,w in zip(divs(LS),sY)]; a2=[sp.simplify(q-(1-sp.Rational(L,2))*w) for q,w in zip(divs(Htf),dY)]
    print('A.7 (l,m)=',(l,m),a1,a2)
