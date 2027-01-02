# N.(4.1): (i) bulk identity div X div Y - tr(DX DY) = Ric(X,Y) + div( Y div X - D_Y X ) for a general metric (exact),
# (ii) boundary expression on z=0 : <Y,nu> div X - <D_Y X,nu> = Y^nu div_S X^T + H X^nu Y^nu - Y^T(X^nu) + A(X^T,Y^T)
# for g = dz^2 + g_z ; (iii) sign of the S-term, by integration over R^3 (flat for z<0).
import sympy as sp, random, numpy as np
random.seed(5)
X=sp.symbols('x y z'); R=range(3)
def rp(deg=2):
    import itertools
    return sum(sp.Rational(random.randint(-4,4),random.randint(1,4))*X[0]**a[0]*X[1]**a[1]*X[2]**a[2] for a in itertools.product(range(deg+1),repeat=3) if sum(a)<=deg)
g=sp.eye(3)
for i in range(2):
    for j in range(i,2):
        g[i,j]=g[j,i]=(1 if i==j else 0)+rp()/30
gi=g.inv(); sq=sp.sqrt(g.det())
Gam=[[[sum(gi[k,l]*(g[l,i].diff(X[j])+g[l,j].diff(X[i])-g[i,j].diff(X[l])) for l in R)/2 for j in R] for i in R] for k in R]
def Ric(j,k):
    return sum(Gam[i][j][k].diff(X[i])-Gam[i][j][i].diff(X[k])+sum(Gam[i][i][p]*Gam[p][j][k]-Gam[i][k][p]*Gam[p][j][i] for p in R) for i in R)
U=[rp() for _ in R]; W=[rp() for _ in R]   # X=U, Y=W
D=lambda v:[[v[k].diff(X[i])+sum(Gam[k][i][j]*v[j] for j in R) for i in R] for k in R]  # D[k][i]=nabla_i v^k
DU=D(U); DW=D(W); dU=sum(DU[k][k] for k in R); dW=sum(DW[k][k] for k in R)
div=lambda v: sum((sq*v[i]).diff(X[i]) for i in R)/sq
pt={X[0]:sp.Rational(1,5),X[1]:sp.Rational(-1,6),X[2]:sp.Rational(2,7)}; p0={X[0]:sp.Rational(1,5),X[1]:sp.Rational(-1,6),X[2]:0}
fld=[W[i]*dU-sum(W[k]*DU[i][k] for k in R) for i in R]
lhs=dU*dW-sum(DU[k][i]*DW[i][k] for i in R for k in R)
ric=sum(Ric(j,k)*U[j]*W[k] for j in R for k in R)
print('(i) bulk diff',sp.N((lhs-ric-div(fld)).subs(pt),30))
A=sp.Matrix(2,2,lambda i,j: g[i,j].diff(X[2])/2); H=sum(gi[i,j]*A[i,j] for i in range(2) for j in range(2))
sq2=sq
divS=sum((sq*U[i]).diff(X[i]) for i in range(2))/sq
bd=W[2]*divS+H*U[2]*W[2]-sum(W[i]*U[2].diff(X[i]) for i in range(2))+sum(A[i,j]*U[i]*W[j] for i in range(2) for j in range(2))
print('(ii) boundary diff',sp.N((fld[2]-bd).subs(p0),30))
# (iii) metric: flat z<0; z>0: dz^2 + (delta + 2 z eta(z) S(x,y)) , S trace free, X,Y Gaussians*polynomials
def num():
    f=sp.exp(-(X[0]**2+X[1]**2+X[2]**2))
    s=sp.Rational(1,4)*sp.exp(-X[2]); S=sp.Matrix([[s*(1+X[0]/3),s*X[1]/2],[s*X[1]/2,-s*(1+X[0]/3)]])*sp.exp(-(X[0]**2+X[1]**2)/2)
    gp=sp.eye(3); 
    for i in range(2):
        for j in range(2): gp[i,j]+=2*X[2]*S[i,j]
    U=[f*(1+X[1]),f*(X[0]-X[2]/2+sp.Rational(1,2)),f*(X[0]/3+X[2]+1)]; W=[f*(X[2]+1),f*(1-X[0]),f*(X[1]-1)]
    res={}
    from numpy.polynomial.legendre import leggauss
    t,wt=leggauss(48); a=4.6; tx=a*t; wx=a*wt
    for side in (-1,1):
        gg=sp.eye(3) if side<0 else gp
        ggi=gg.inv(); sqg=sp.sqrt(gg.det())
        G=[[[sum(ggi[k,l]*(gg[l,i].diff(X[j])+gg[l,j].diff(X[i])-gg[i,j].diff(X[l])) for l in R)/2 for j in R] for i in R] for k in R]
        D=lambda v:[[v[k].diff(X[i])+sum(G[k][i][j]*v[j] for j in R) for i in R] for k in R]
        A_=D(U);B_=D(W); L=(sum(A_[k][k] for k in R)*sum(B_[k][k] for k in R)-sum(A_[k][i]*B_[i][k] for i in R for k in R))*sqg
        def Rc(j,k): return sum(G[i][j][k].diff(X[i])-G[i][j][i].diff(X[k])+sum(G[i][i][p]*G[p][j][k]-G[i][k][p]*G[p][j][i] for p in R) for i in R)
        Q=sum(Rc(j,k)*U[j]*W[k] for j in R for k in R)*sqg if side>0 else sp.Integer(0)
        fL=sp.lambdify(X,L,'numpy',cse=True); fQ=sp.lambdify(X,Q,'numpy',cse=True)
        tz=side*(a/2)*(t+1); wz=(a/2)*wt
        x_,y_,z_=np.meshgrid(tx,tx,tz,indexing='ij'); w3=wx[:,None,None]*wx[None,:,None]*wz[None,None,:]
        res[side]=(np.sum(fL(x_,y_,z_)*w3),np.sum(fQ(x_,y_,z_)*np.ones_like(x_)*w3))
    ST=sum(S[i,j].subs(X[2],0)*U[i].subs(X[2],0)*W[j].subs(X[2],0) for i in range(2) for j in range(2))
    fS=sp.lambdify(X[:2],ST,'numpy'); x_,y_=np.meshgrid(tx,tx,indexing='ij'); IS=np.sum(fS(x_,y_)*wx[:,None]*wx[None,:])
    L=res[-1][0]+res[1][0]; Q=res[1][1]
    print('(iii) LHS',L,' int Ric',Q,' int S',IS,' LHS-(Ric - S)=',L-(Q-IS),'  with wrong sign:',L-(Q+IS))
num()
