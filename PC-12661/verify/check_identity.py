"""Check of the pointwise identity (Lemma 1): for arbitrary Riemannian g, symmetric K, functions f, N>0 on a 3-manifold,
   gb = g + N^2 df^2,  xi = -N^2 grad f, V = sqrt(N^2+|xi|^2) = N sqrt(1+N^2|df|^2),  h_ij = -(D_i xi_j + D_j xi_i)/(2V):
   N Rb dVb = [ V(16 pi mu) + 16 pi J(xi) + V Q(h-K) + 2 div( P(xi) ) ] dV_g,
   16 pi mu = R - |K|^2 + (trK)^2,  8 pi J = div(K) - d trK,  Q(A)=|A|^2-(tr A)^2,  P=(h-K)-tr(h-K) g.
   Generic polynomial data, evaluated at several points in 40-digit arithmetic (derivatives are exact/symbolic)."""
import sympy as sp, random
X=sp.symbols('x y z'); x,y,z=X
random.seed(5)
def rp(scale=sp.Rational(1,7)):
    mons=[1,x,y,z,x*y,y*z,x*z,x**2,y**2,z**2,x*y*z,x**3,z**3]
    return scale*sum(sp.Rational(random.randint(-5,5),7)*m for m in mons)
g=sp.eye(3)*1
for i in range(3):
    for j in range(i,3):
        e=rp(); g[i,j]+=e
        if i!=j: g[j,i]=g[i,j]
K=sp.zeros(3,3)
for i in range(3):
    for j in range(i,3):
        K[i,j]=rp(sp.Rational(1,2)); K[j,i]=K[i,j]
f=rp(1); N=sp.Integer(1)+rp(sp.Rational(1,5))**2+rp(sp.Rational(1,5))
def chris(G,Gi):
    return [[[sum(Gi[a,d]*(sp.diff(G[d,b],X[c])+sp.diff(G[d,c],X[b])-sp.diff(G[b,c],X[d])) for d in range(3))/2 for c in range(3)] for b in range(3)] for a in range(3)]
# all first/second derivatives are needed only at points: use truncated Taylor expansion about the point
def at_point(pt,prec=40):
    t=sp.symbols('t')
    # replace every function by its 2nd (3rd for f) order Taylor polynomial at pt with high-precision floats
    def tay(F,n):
        res=0
        for a in range(n+1):
            for b in range(n+1-a):
                for c in range(n+1-a-b):
                    d=F
                    if a: d=sp.diff(d,x,a)
                    if b: d=sp.diff(d,y,b)
                    if c: d=sp.diff(d,z,c)
                    res+=sp.N(sp.sympify(d).subs(dict(zip(X,pt))),prec)*x**a*y**b*z**c/(sp.factorial(a)*sp.factorial(b)*sp.factorial(c))
        return res
    G=g.applyfunc(lambda e:tay(e,2)); KK=K.applyfunc(lambda e:tay(e,1)); ff=tay(f,3); NN=tay(N,2)
    zero=dict(zip(X,(0,0,0)))
    ev=lambda e: sp.N(e.subs(zero) if hasattr(e,'subs') else e,prec)
    df=[sp.diff(ff,v) for v in X]
    Gb=G+NN**2*sp.Matrix(3,3,lambda i,j:df[i]*df[j])
    def curvR(M):
        # scalar curvature at origin
        M0=M.applyfunc(ev); Mi=M0.inv()
        dM=[M.applyfunc(lambda e:ev(sp.diff(e,v))) for v in X]
        ddM=[[M.applyfunc(lambda e:ev(sp.diff(e,v,w))) for v in X] for w in X]
        Gam=[[[sum(Mi[a,d]*(dM[c][d,b]+dM[b][d,c]-dM[d][b,c]) for d in range(3))/2 for c in range(3)] for b in range(3)] for a in range(3)]
        R=0
        for i in range(3):
            for j in range(3):
                for k in range(3):
                    for l in range(3):
                        # R_ikjl contracted: g^{ij} g^{kl} R_{kilj}
                        Rm=(ddM[i][l][k,j]+ddM[k][j][i,l]-ddM[i][j][k,l]-ddM[k][l][i,j])/2  # R_{k i l j}
                        Rm+=sum(M0[a,b]*(Gam[a][i][l]*Gam[b][k][j]-Gam[a][i][j]*Gam[b][k][l]) for a in range(3) for b in range(3))
                        R+=Mi[i,j]*Mi[k,l]*Rm
        return R
    Gi=G.inv()
    Gi1=None
    # first-order expansions of inverse metric
    G0=G.applyfunc(ev); Gi0=G0.inv(); dG=[G.applyfunc(lambda e:ev(sp.diff(e,v))) for v in X]
    GiL=Gi0-sum((Gi0*dG[a]*Gi0*X[a] for a in range(3)),sp.zeros(3,3))   # inverse metric to first order
    # second order correction needed for div of P(xi)? xi needs Gi to 2nd order (dd xi in div(h xi)): include it
    H2=sp.zeros(3,3)
    for a in range(3):
        for b in range(3):
            ddG=G.applyfunc(lambda e:ev(sp.diff(e,X[a],X[b])))
            H2+=X[a]*X[b]*(-Gi0*ddG*Gi0/2+Gi0*dG[a]*Gi0*dG[b]*Gi0)
    Gi2=GiL+H2
    xiU=sp.Matrix([-NN**2*sum(Gi2[i,j]*df[j] for j in range(3)) for i in range(3)])
    xiD=[-NN**2*df[i] for i in range(3)]
    V=sp.sqrt(NN**2+sum(xiD[i]*xiU[i] for i in range(3)))
    Gam=[[[sum(Gi2[a,d]*(sp.diff(G[d,b],X[c])+sp.diff(G[d,c],X[b])-sp.diff(G[b,c],X[d])) for d in range(3))/2 for c in range(3)] for b in range(3)] for a in range(3)]
    D=lambda i,j: sp.diff(xiD[j],X[i])-sum(Gam[a][i][j]*xiD[a] for a in range(3))
    h=sp.Matrix(3,3,lambda i,j:-(D(i,j)+D(j,i))/(2*V))
    A=h-KK; up=lambda M:(Gi2*M)       # mixed M^i_j
    trA=(up(A)).trace(); Pmix=up(A)-trA*sp.eye(3)
    PxiU=Pmix*xiU
    sg=sp.sqrt(G.det())
    div=ev(sum(sp.diff(sg*PxiU[i],X[i]) for i in range(3)))/ev(sg)
    Kmix=up(KK); trK=Kmix.trace()
    Am=(up(A)).applyfunc(ev); Q=(Am*Am).trace()-Am.trace()**2
    K0=Kmix.applyfunc(ev); mu16=curvR(G)-(K0*K0).trace()+K0.trace()**2
    PK=Kmix-trK*sp.eye(3)
    def Jl(j): # 8 pi J_j = nabla_i (K^i_j - trK delta)
        return ev(sum(sp.diff(sg*PK[i,j],X[i]) for i in range(3)))/ev(sg)-ev(sum(Gam[a][i][j]*PK[i,a] for a in range(3) for i in range(3)))
    J8=[Jl(j) for j in range(3)]
    lhs=ev(NN)*curvR(Gb)*sp.sqrt(Gb.applyfunc(ev).det())/sp.sqrt(G0.det())
    rhs=ev(V)*mu16+2*sum(J8[j]*ev(xiU[j]) for j in range(3))+ev(V)*Q+2*div
    return lhs,rhs
for pt in [(sp.Rational(1,10),sp.Rational(-1,5),sp.Rational(3,10)),(sp.Rational(2,5),sp.Rational(1,3),sp.Rational(-1,4))]:
    a,b=at_point(pt); print('lhs=',sp.N(a,18),' rhs=',sp.N(b,18),' diff=',sp.N(a-b,5))
