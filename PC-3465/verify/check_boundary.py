"""Lemma 8.3a / Sec. 12.4: null Killing fields and conformally flat boundary metrics.
 (1) Identity (8.5a): 3 d_a(P(V,V)) = 2 A_abc V^b V^c - C_bcad V^d nabla^b V^c  for a null Killing field V of a 4-dimensional metric (P=Schouten, C=Weyl, A_abc=nabla_a P_bc-nabla_b P_ac,
     R_abcd=g_ac g_bd-g_ad g_bc on the unit sphere).  Exact at a point for random metrics g=-2 dt(alpha_i dx^i)+h_ij dx^i dx^j, V=d_t, given by their Taylor polynomials of order 3.
 (2) The boundary metric (8.5) with arbitrary functions chi_0, G_inf, gamma_11, beta=gamma_12-eta gamma_11: P(V,V)=16/chi_0^2; for constant chi_0 the Weyl tensor vanishes if and only if (8.5b) holds;
     (8.5b) and smooth axes give G_inf=G and the gamma_ij of CCLP up to t->t+c_i phi^i.  Symbolic.
     Also the algebra of Lemma 8.4: (8.6a) and (8.6c) imply (8.6b), and with (8.5b) the A_i are constant.
 (3) The boundary metric (12.14) (no toric symmetry): independent test to first order around the round boundary (chi_0=s, Theta=-3as, beta=v=0):
 psi=P_k(X), X=cos(theta), and arbitrary first-order coefficients  chi_0=s+e*c*P_k, Theta=-3as+e*t*P_k, beta=e*b*P_k, v=e*v1*P_k, frak x=a*k(k+1)*v.
 Exact rational arithmetic (metric, two X-derivatives, dual numbers in e) at three points X; everything is linear in (c,t,b,v1).  Checked: the background is conformally flat; Schouten(V,V)=16/chi_0^2=lim f^2; the linearised Weyl tensor vanishes only if c=0.
 (k=1: the remaining direction c=t=b=0 is a conformal map of the round boundary.)"""
import sympy as sp, itertools, sys, random
from fractions import Fraction as Fr
from itertools import product
# truncated power series in 3 variables up to total degree K
class S:
    __slots__=('c','K')
    def __init__(s,c,K): s.c={k:v for k,v in c.items() if v!=0 and sum(k)<=K}; s.K=K
    def __add__(s,o):
        if not isinstance(o,S): o=S({(0,0,0):Fr(o)},s.K)
        c=dict(s.c)
        for k,v in o.c.items(): c[k]=c.get(k,0)+v
        return S(c,min(s.K,o.K))
    __radd__=__add__
    def __neg__(s): return S({k:-v for k,v in s.c.items()},s.K)
    def __sub__(s,o): return s+(-o)
    def __rsub__(s,o): return (-s)+o
    def __mul__(s,o):
        if not isinstance(o,S): return S({k:v*o for k,v in s.c.items()},s.K)
        K=min(s.K,o.K); c={}
        for a,x in s.c.items():
            for b,y in o.c.items():
                k=(a[0]+b[0],a[1]+b[1],a[2]+b[2])
                if sum(k)<=K: c[k]=c.get(k,0)+x*y
        return S(c,K)
    __rmul__=__mul__
    def inv(s):
        a0=s.c[0,0,0]; u=S({k:-v/a0 for k,v in s.c.items() if k!=(0,0,0)},s.K); r=S({(0,0,0):Fr(1)},s.K); t=r
        for _ in range(s.K): t=t*u; r=r+t
        return r*(1/a0)
    def d(s,i):
        if i==0: return S({},s.K-1)                      # d/dt
        c={}
        for k,v in s.c.items():
            if k[i-1]: q=list(k); q[i-1]-=1; c[tuple(q)]=v*k[i-1]
        return S(c,s.K-1)
def det_inv(g):
    """inverse of a 4x4 matrix of series by Gauss-Jordan"""
    n=4; K=g[0][0].K; A=[[g[i][j] for j in range(n)]+[S({(0,0,0):Fr(int(i==j))},K) for j in range(n)] for i in range(n)]
    for i in range(n):
        p=next(r for r in range(i,n) if A[r][i].c.get((0,0,0),0)!=0); A[i],A[p]=A[p],A[i]; q=A[i][i].inv(); A[i]=[x*q for x in A[i]]
        for r in range(n):
            if r!=i: f=A[r][i]; A[r]=[x-f*y for x,y in zip(A[r],A[i])]
    return [r[n:] for r in A]
def identity(seed):
    rnd=random.Random(seed); K=3; rs=lambda: S({k:Fr(rnd.randint(-9,9),rnd.randint(3,9)) for k in product(range(K+1),repeat=3) if sum(k)<=K},K)
    R4=range(4); zero=S({},K); g=[[zero]*4 for _ in R4]
    for i in (1,2,3):
        g[0][i]=g[i][0]=rs()
        for j in range(i,4): g[i][j]=g[j][i]=rs()+(4 if i==j else 0)
    gi=det_inv(g); Gam=[[[sum((gi[a][e]*(g[e][b].d(c)+g[e][c].d(b)-g[b][c].d(e)) for e in R4),S({},K-1))*Fr(1,2) for c in R4] for b in R4] for a in R4]
    # Riemann R^a_bcd = d_c Gam^a_bd - d_d Gam^a_bc + Gam^a_ce Gam^e_bd - Gam^a_de Gam^e_bc  -> on the unit sphere R_abcd=g_ac g_bd-g_ad g_bc
    Rup=[[[[Gam[a][b][d].d(c)-Gam[a][b][c].d(d)+sum((Gam[a][c][e]*Gam[e][b][d]-Gam[a][d][e]*Gam[e][b][c] for e in R4),S({},K-2)) for d in R4] for c in R4] for b in R4] for a in R4]
    Rd=[[[[sum((g[a][e]*Rup[e][b][c][d] for e in R4),S({},K-2)) for d in R4] for c in R4] for b in R4] for a in R4]
    Ric=[[sum((Rup[a][b][a][d] for a in R4),S({},K-2)) for d in R4] for b in R4]; Rs=sum((gi[b][d]*Ric[b][d] for b in R4 for d in R4),S({},K-2))
    P=[[(Ric[b][d]-Rs*g[b][d]*Fr(1,6))*Fr(1,2) for d in R4] for b in R4]
    C=[[[[Rd[a][b][c][d]-(g[a][c]*P[b][d]+g[b][d]*P[a][c]-g[a][d]*P[b][c]-g[b][c]*P[a][d]) for d in R4] for c in R4] for b in R4] for a in R4]
    assert all(sum((gi[a][c]*C[a][b][c][d] for a in R4 for c in R4),S({},1)).c=={} for b in R4 for d in R4),'Weyl trace'
    dP=[[[P[b][c].d(a)-sum((Gam[e][a][b]*P[e][c]+Gam[e][a][c]*P[b][e] for e in R4),S({},0)) for c in R4] for b in R4] for a in R4]     # nabla_a P_bc
    V=[1,0,0,0]; Vd=[g[0][i] for i in R4]; DV=[[Vd[b].d(a)-sum((Gam[e][a][b]*Vd[e] for e in R4),S({},K-1)) for b in R4] for a in R4]           # nabla_a V_b
    assert all((DV[a][b]+DV[b][a]).c=={} for a in R4 for b in R4),'Killing'
    v=lambda s:s.c.get((0,0,0),Fr(0)); G0=[[v(gi[a][b]) for b in R4] for a in R4]; DVu=[[sum(G0[b][x]*G0[c][y]*v(DV[x][y]) for x in R4 for y in R4) for c in R4] for b in R4]
    PVV=P[0][0]; nz=0
    # P(V,V)=(1/2)Ric(V,V)=(1/2)|nabla V|^2  (full contraction)
    assert v(PVV)==Fr(1,2)*sum(v(DV[b][c])*DVu[b][c] for b in R4 for c in R4),'P(V,V)=|nabla V|^2/2'
    for a in R4:
        lhs=3*v(PVV.d(a)); rhs=2*(v(dP[a][0][0])-v(dP[0][a][0]))-sum(v(C[b][c][a][0])*DVu[b][c] for b in R4 for c in R4); assert lhs==rhs,(a,lhs,rhs); nz+=lhs!=0
    return nz
def symbolic():
    """(2)"""
    h=sp.symbols('eta'); c,G,g1,be=[sp.Function(n)(h) for n in ('c','G','g1','be')]; R4=range(4); d=sp.diff; D=lambda f,i: d(f,h) if i==1 else 0      # coordinates t, eta, phi^1, phi^2
    g12=be+h*g1; g22=c*G/4+2*h*g12-h**2*g1; g=sp.zeros(4); g[1,1]=c/(4*G); g[0,2]=g[2,0]=-2; g[0,3]=g[3,0]=-2*h; g[2,2]=g1; g[2,3]=g[3,2]=g12; g[3,3]=g22; gi=sp.simplify(g.inv())
    Ga=[[[sp.simplify(sum(gi[a,e]*(D(g[e,b],k)+D(g[e,k],b)-D(g[b,k],e)) for e in R4)/2) for k in R4] for b in R4] for a in R4]
    Ru=[[[[sp.simplify(D(Ga[a][b][q],k)-D(Ga[a][b][k],q)+sum(Ga[a][k][e]*Ga[e][b][q]-Ga[a][q][e]*Ga[e][b][k] for e in R4)) for q in R4] for k in R4] for b in R4] for a in R4]
    Ric=sp.Matrix(4,4,lambda b,q: sp.simplify(sum(Ru[a][b][a][q] for a in R4))); Rs=sp.simplify(sum(gi[b,q]*Ric[b,q] for b in R4 for q in R4)); P=(Ric-Rs*g/6)/2
    ok=sp.simplify(P[0,0]-16/c**2)==0; print('(2) P(V,V)=16/chi_0^2 for arbitrary chi_0, G_inf, gamma_11, beta:',ok,flush=True)
    C0=sp.symbols('chi',positive=True); con=lambda x: sp.simplify(x.subs(c,C0).doit())
    W=lambda a,b,k,q: con(sum(g[a,e]*Ru[e][b][k][q] for e in R4)-(g[a,k]*P[b,q]+g[b,q]*P[a,k]-g[a,q]*P[b,k]-g[b,k]*P[a,q]))
    pr=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]; C={(x,y):W(*x,*y) for i,x in enumerate(pr) for y in pr[i:]}
    E1=C0*d(G,h,2)+8*g1+16*d(be,h); E2=d(be,h,2)+2*d(g1,h); E3=d(g1,h,2); z=lambda x: sp.simplify(x)==0
    o1=z(C[(0,2),(0,2)]-8*E1/(3*C0**2)); o2=z(C[(0,2),(2,3)]+2*G*E2/C0-4*be*E1/(3*C0**2)); o3=z(C[(1,2),(1,2)]+E3/4-g1*E1/(12*C0*G))
    print('    chi_0 constant: C(V,m1,V,m1)=8 E1/(3 chi^2), C(V,m1,m1,m2)=-2 G E2/chi+..E1, C(d_eta,m1,d_eta,m1)=-E3/4+..E1, with E1=chi G\'\'+8 g11+16 beta\', E2=beta\'\'+2 g11\', E3=g11\'\':',o1,o2,o3)
    p,q,r,t,k0,k1=sp.symbols('p q r t k0 k1'); s1={g1:p+q*h,be:r+t*h-q*h**2}; Gs=-(8*(p*h**2/2+q*h**3/6)+16*(t*h**2/2-q*h**3/3))/C0+k0+k1*h
    o4=all(z(x.subs(s1).subs(G,Gs).doit()) for x in (E1,E2,E3)) and all(z(x.subs(s1).subs(G,Gs).doit()) for x in C.values()); print('    (8.5b) => Weyl tensor = 0 (all components; general solution of (8.5b) inserted):',o4)
    a,b,c1,c2,A1,A2=sp.symbols('a b c1 c2 A1 A2'); G0=(1-h**2)*((1+h)*a+(1-h)*b)/2; eq=[(Gs-G0).subs(h,x) for x in (1,-1)]+[d(Gs-G0,h).subs(h,x) for x in (1,-1)]; so=sp.solve(eq,[q,t,k0,k1],dict=True); assert len(so)==1; so=so[0]
    o5=z(Gs.subs(so)-G0); g11=(p+q*h).subs(so); bb=(r+t*h-q*h**2).subs(so)
    gc=-C0*(a+b+3*(a-b)*h)/24; bc=-C0*d(G0,h)/12; fr=sp.solve([sp.expand(g11-(gc-4*c1)).subs(h,0),sp.expand(bb-(bc+2*c1*h-2*c2)).subs(h,0)],[c1,c2],dict=True)[0]
    o6=z((g11-(gc-4*c1)).subs(fr)) and z((bb-(bc+2*c1*h-2*c2)).subs(fr)); print('    (8.5b) and smooth axes => G_inf=G:',o5,'; gamma_ij = gamma0_ij up to t->t+c_i phi^i (gamma0_ij of (8.6c)):',o6,flush=True)
    # Lemma 8.4: (8.6a) and (8.6c) => (8.6b);  (8.5b) => A_i constant
    F1,F2=[sp.Function(n)(h) for n in ('A1f','A2f')]; Ps=3*(d(F2,h)-h*d(F1,h)); y11=-C0*(a+b+3*(a-b)*h)/24+C0*(Ps/12-F1); y12=C0*((a+b)*h-(a-b))/24+C0*(h*Ps/12-(F2+h*F1)/2); bt=y12-h*y11
    o7=z(F1+2*(2*y11+d(bt,h))/(3*C0)) and z(F2-h*F1+2*bt/C0+d(G0,h)/6); f1=-2*(2*g1+d(be,h))/(3*C0); f2=h*f1-2*be/C0-d(G0,h)/6
    o8=z(d(f1,h)+2*E2/(3*C0)) and z(d(f2,h)+h*2*E2/(3*C0)+E1.subs(G,G0).doit()/(6*C0)); print('    (8.6a) and (8.6c) => (8.6b):',o7,'; from (8.6b) A_1\'=-2 E2/(3 chi), A_2\'-eta A_1\'=-E1/(6 chi), so (8.5b) => A_i constant:',o8,flush=True)
    return all((ok,o1,o2,o3,o4,o5,o6,o7,o8))
X,e=sp.symbols('X e'); N=range(4)
def metric(k,a,s,vec):
    c,th1,b1,v1=vec; P=sp.legendre(k,X); K=k*(k+1); chi=s+e*c*P; xi=e*a*K*v1*P; Th=-3*a*s+e*th1*P
    # d theta_0=vol/a, vol=dphi^dX?  orientation: vol=-dX^dphi=sin dth^dphi; theta_0=-(X/a)dphi; *dth=sin dphi => *d_S f=-(1-X^2)f' dphi
    st=lambda f:-(1-X**2)*sp.diff(f,X); cp=-X/a-st(e*v1*P); bp=st(e*b1*P); B=chi*(1+xi)/(4*a); u=[1,0,0,bp]; w=[0,1,0,cp]
    g=sp.zeros(4)
    for i in N:
        for j in N: g[i,j]=-2*(u[i]*w[j]+u[j]*w[i])-(Th/12)*w[i]*w[j]
    g[2,2]+=B/(1-X**2); g[3,3]+=B*(1-X**2); return g
def weyl(g,x0):
    """Weyl tensor (all lower) at X=x0 to first order in e, from exact derivatives"""
    ev=lambda f:(lambda q:(sp.nsimplify(q.subs(e,0)),sp.nsimplify(sp.diff(q,e).subs(e,0))))(sp.together(f.subs(X,x0)))
    G0=[[ [ev(sp.diff(g[i,j],X,n)) for n in range(3)] for j in N] for i in N]
    class D:                                                # dual numbers in e
        __slots__='a','b'
        def __init__(s,a,b=0): s.a,s.b=sp.Rational(a),sp.Rational(b)
        def __add__(s,o): o=o if isinstance(o,D) else D(o); return D(s.a+o.a,s.b+o.b)
        __radd__=__add__
        def __mul__(s,o): o=o if isinstance(o,D) else D(o); return D(s.a*o.a,s.a*o.b+s.b*o.a)
        __rmul__=__mul__
        def __neg__(s): return D(-s.a,-s.b)
        def __sub__(s,o): return s+(-o if isinstance(o,D) else D(-o))
    M=lambda n:[[D(*G0[i][j][n]) for j in N] for i in N]; g0,g1,g2=M(0),M(1),M(2)
    A=sp.Matrix(4,4,lambda i,j:g0[i][j].a); B=sp.Matrix(4,4,lambda i,j:g0[i][j].b); Ai=A.inv(); Bi=-Ai*B*Ai; gi=[[D(Ai[i,j],Bi[i,j]) for j in N] for i in N]
    su=lambda it:sum(it,D(0)); d=lambda M_,i,j,k:M_[i][j] if k==2 else D(0); h=sp.Rational(1,2)
    dg=lambda i,j,k:d(g1,i,j,k); ddg=lambda i,j,k,l:g2[i][j] if k==2 and l==2 else D(0)
    low=[[[h*(dg(l,j,k)+dg(l,k,j)-dg(j,k,l)) for k in N] for j in N] for l in N]; Ga=[[[su(gi[i][l]*low[l][j][k] for l in N) for k in N] for j in N] for i in N]
    # R_ijkl=1/2(d_j d_k g_il+d_i d_l g_jk-d_i d_k g_jl-d_j d_l g_ik)+g_mn(G^m_jk G^n_il-G^m_jl G^n_ik)
    R=[[[[h*(ddg(i,l,j,k)+ddg(j,k,i,l)-ddg(j,l,i,k)-ddg(i,k,j,l))+su(low[m][j][k]*Ga[m][i][l]-low[m][j][l]*Ga[m][i][k] for m in N) for l in N] for k in N] for j in N] for i in N]
    Ric=[[su(gi[i][k]*R[i][j][k][l] for i in N for k in N) for l in N] for j in N]; S=su(gi[i][j]*Ric[i][j] for i in N for j in N); P=[[h*(Ric[i][j]-sp.Rational(1,6)*S*g0[i][j]) for j in N] for i in N]
    W=[R[i][j][k][l]-(g0[i][k]*P[j][l]-g0[i][l]*P[j][k]-g0[j][k]*P[i][l]+g0[j][l]*P[i][k]) for i,j in itertools.combinations(N,2) for k,l in itertools.combinations(N,2)]
    return W,P[0][0]
if __name__=='__main__':
    ok=True
    for sd in (1,2,3): print('(1) identity (8.5a) exact for the random metric',sd,'; nonzero components of d(P(V,V)):',identity(sd),flush=True)
    ok&=symbolic()
    for k,a,s in ((1,sp.Rational(1,3),sp.Rational(2)),(2,sp.Rational(1,6),sp.Rational(1)),(3,sp.Rational(2,5),sp.Rational(3,2))):
        cols=[]; sch=[]
        for v in range(4):
            vec=[int(i==v) for i in range(4)]; g=metric(k,a,s,vec); col=[]
            for x0 in (sp.Rational(1,3),sp.Rational(-3,7),sp.Rational(3,5)):
                W,p=weyl(g,x0); assert all(w.a==0 for w in W),'background not conformally flat'; col+=[w.b for w in W]
                q=16/(s+e*vec[0]*sp.legendre(k,x0))**2; assert (p.a,p.b)==(q.subs(e,0),sp.diff(q,e).subs(e,0)),(p.a,p.b)
            cols.append(col)
        M=sp.Matrix(cols).T; ns=M.nullspace(); r=M.rank(); noc=all(n[0]==0 for n in ns); ok&=noc
        print('(3) k=%d a=%s s=%s: background conformally flat, Schouten(V,V)=16/chi_0^2 to first order; rank of the linearised Weyl tensor on (c,theta1,b1,v1): %d; kernel: %s; kernel has c=0: %s'%(k,a,s,r,[list(n) for n in ns],noc))
    print('PASS' if ok else 'FAIL'); sys.exit(not ok)
