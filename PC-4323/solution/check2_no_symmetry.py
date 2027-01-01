"""CHECK 2.  Identities used WITHOUT any symmetry assumption (exact rational jets).
(a) beta != 0: pointwise divergence identity
      Gam^2 |S|^2 + (3/2) Gam^2 (|beta|^2|b|^2-(b.beta)^2) = div V ,
      S_ab = nabla_a beta_b + phi_(a beta_b), phi=dln Gam, V=(1/2)Gam^2( d|beta|^2 + |beta|^2 phi + |beta|^2 beta ),
    given: beta=dz closed, div(Gam beta)=0, h=beta-phi, div h=|h|^2-|b|^2 (F=0), and the beta-beta component of
      Ric = h h/2 - nabla h + |b|^2 gam - (3/2) b b .
(b) the three first-order consequences used afterwards: nabla_b theta_K = -theta_K beta_b for K=Gam beta Killing, b=f beta (algebra of Ric(K,.)).
(c) Gamma constant, e != 0, A != 0: curvature of the unimodular Lie algebra that appears when the shear of A does not vanish.
(d) warped-product equations on the surface N for the AdS3 branch and the first integral;
(e) equation (2.5) for an arbitrary surface N."""
from jets import *
import sympy as sp, time
t0=time.time(); R3=range(3)
def coef(d,k): return tuple(k)
def mono(k): return tuple(k)
def solve_lin(M,b):
    n=len(M); A=[list(M[i])+[b[i]] for i in range(n)]
    for i in range(n):
        p=next(k for k in range(i,n) if A[k][i]!=0); A[i],A[p]=A[p],A[i]
        q=A[i][i]; A[i]=[a/q for a in A[i]]
        for k in range(n):
            if k!=i:
                f=A[k][i]; A[k]=[a-f*c for a,c in zip(A[k],A[i])]
    return [A[i][n] for i in range(n)]
def setc(j,k,val): 
    c=dict(j.c); c[k]=Fr(val); return J(j.n,j.d,{a:b for a,b in c.items() if b!=0})
def run(seed,mut=0):
    """random jets subject to the hypotheses at the point; unknown coefficients: f (order 2,3), Gam (order 2), gam_11 (order 2)."""
    rng=random.Random(seed)
    g=[[None]*3 for _ in R3]
    for i in R3:
        for j in range(i,3): g[i][j]=g[j][i]=rnd_jet(rng,3,3,c0=(rng.randint(3,5) if i==j else Fr(rng.randint(-2,2),3)))
    G=rnd_jet(rng,3,3,c0=2); z=rnd_jet(rng,3,3); b=[rnd_jet(rng,3,3) for _ in R3]
    kG=(0,0,2); kg=(0,2,0); kz2=(2,0,0); kz3=[(3,0,0),(2,1,0),(2,0,1)]
    def build(g11yy,Gzz,z2,z3):
        gg=[list(r) for r in g]; gg[0][0]=setc(g[0][0],kg,g11yy); GG=setc(G,kG,Gzz); zz=setc(z,kz2,z2)
        for k,v in zip(kz3,z3): zz=setc(zz,k,v)
        geo=Geo(gg); beta=[zz.D(i) for i in R3]; phi=[GG.D(i)/GG for i in R3]; h=[beta[i]-phi[i] for i in R3]
        return geo,GG,beta,phi,h
    def res(g11yy,Gzz,z2,z3):
        geo,GG,beta,phi,h=build(g11yy,Gzz,z2,z3)
        Ric=geo.ricci(); nh=geo.cov1(h); b2=geo.dot(b,b); bu=geo.up(beta)
        Ricrhs=[[h[i]*h[j]/2-nh[i][j]+b2*geo.g[i][j]-b[i]*b[j]*Fr(3,2) for j in R3] for i in R3]
        r1=sum((bu[i]*bu[j]*(Ric[i][j]-Ricrhs[i][j]) for i in R3 for j in R3),Ric[0][0]*0).v()
        r2=(geo.div(h)-geo.dot(h,h)+b2).v()
        d=geo.div([GG*q for q in beta])
        return [r1,r2],d
    # step 1: z2 from div(Gam beta)=0 at the point (does not involve the other unknowns)
    f=lambda z2: res(0,0,z2,[0,0,0])[1].v()
    a0,a1=f(0),f(1); z2=-a0/(a1-a0)
    # step 2: (gam_11,yy , Gam_zz) from the two scalar equations
    F=lambda u: res(u[0],u[1],z2,[0,0,0])[0]
    c0=F((0,0)); c1=F((1,0)); c2=F((0,1)); M=[[c1[i]-c0[i],c2[i]-c0[i]] for i in range(2)]
    u=solve_lin(M,[-q for q in c0])
    # step 3: third order of z from d(div(Gam beta))=0
    Dv=lambda z3: [res(u[0],u[1],z2,z3)[1].D(i).v() for i in R3]
    d0=Dv([0,0,0]); cols=[Dv([1 if i==j else 0 for i in R3]) for j in R3]
    z3=solve_lin([[cols[j][i]-d0[i] for j in R3] for i in R3],[-q for q in d0])
    rr,dd=res(u[0],u[1],z2,z3); assert rr==[0,0] and dd.v()==0 and all(dd.D(i).v()==0 for i in R3)
    geo,GG,beta,phi,h=build(u[0],u[1],z2,z3)
    nb=geo.cov1(beta); S=[[nb[i][j]+(phi[i]*beta[j]+phi[j]*beta[i])/2 for j in R3] for i in R3]
    S2=sum((geo.gi[a][c]*geo.gi[b_][d]*S[a][b_]*S[c][d] for a in R3 for b_ in R3 for c in R3 for d in R3),S[0][0]*0)
    q=geo.dot(beta,beta); bb=geo.dot(b,b); bbt=geo.dot(b,beta)
    lhs=(GG*GG*S2+GG*GG*(q*bb-bbt*bbt)*(Fr(3,2) if not mut else Fr(7,5))).v()
    V=[GG*GG*(q.D(i)+q*phi[i]+q*beta[i])/2 for i in R3]
    rhs=geo.div(V).v()
    return lhs-rhs, lhs
V_=[]
for s in range(1,5): d,l=run(s); V_.append(d==0 and l!=0); print('(a) seed',s,'identity difference =',d,' (value of lhs %.4g)'%float(l))
v=run(1,1)[0]; V_.append(v!=0); print('(a) negative control (coefficient 3/2 -> 7/5): difference =',v)
# (b) algebra: at a point use symbols. nabla_a K_b = (phi_a K_b - phi_b K_a)/2, Ric(K,.) computed two ways -> d theta_K = -theta_K beta
def part_b():
    # orthonormal frame, K=G*beta; symbols: beta_i, phi_i, G, f (b=f beta), dth_i = nabla_i theta_K, th=phi.K, lap=nabla^2 phi
    G,f,lap=sp.symbols('G f lap'); be=sp.Matrix(sp.symbols('b1:4')); ph=sp.Matrix(sp.symbols('p1:4')); dth=sp.Matrix(sp.symbols('t1:4'))
    K=G*be; th=(ph.T*K)[0]; q=(be.T*be)[0]; pp=(ph.T*ph)[0]
    nK=lambda a,b: (ph[a]*K[b]-ph[b]*K[a])/2
    # K^a nabla_a phi_b = nabla_b theta_K - phi^a nabla_b K_a
    Kdphi=lambda b: dth[b]-sum(ph[a]*nK(b,a) for a in range(3))
    # way 1: R_ab K^a = - nabla^a nabla_a K_b,  nabla_a K_b=(phi_a K_b-phi_b K_a)/2
    w1=[-(lap*K[b]+sum(ph[a]*nK(a,b) for a in range(3))-Kdphi(b))/2 for b in range(3)]
    # way 2: field equation; h=beta-phi; dGG_b = nabla_b(beta.K) = -theta_K beta_b  (from L_K(Gam beta)=0)
    h=be-ph; dGG=-th*be
    hK=lambda b: dGG[b]-dth[b]-sum(h[a]*nK(b,a) for a in range(3))      # K^a nabla_a h_b = K^a nabla_b h_a
    b2=f**2*q
    w2=[ (h.T*K)[0]*h[b]/2 - hK(b) + b2*K[b] - sp.Rational(3,2)*f**2*(be.T*K)[0]*be[b] for b in range(3)]
    lapv=(be.T*ph)[0]-q+b2-pp            # from F=0 and div(Gam beta)=0
    r=[sp.expand((w1[b]-w2[b]).subs(lap,lapv)) for b in range(3)]
    tgt=[sp.expand(-(dth[b]+th*be[b])/2) for b in range(3)]
    return [sp.expand(r[b]-tgt[b])==0 or sp.expand(r[b]+tgt[b])==0 for b in range(3)], [sp.factor(r[b]) for b in range(3)][0]
v=part_b(); V_+=list(v[0]); print('(b) Ric(K,.) two ways  <=>  d theta_K + theta_K beta = 0 :',v)
def part_c():
    lam,kap=sp.symbols('lambda kappa')
    # [e1,e2]=-kap e0, [e0,e1]=-lam e1-(kap/2) e2, [e0,e2]=lam e2+(kap/2) e1 (orthonormal)
    c={}
    def st(i,j,v):
        c[(i,j)]=sp.Matrix(v); c[(j,i)]=-sp.Matrix(v)
    st(1,2,[-kap,0,0]); st(0,1,[0,-lam,-kap/2]); st(0,2,[0,kap/2,lam])
    for i in range(3): c[(i,i)]=sp.zeros(3,1)
    jac=[sp.simplify(sum((c[(i,j)][m]*c[(m,k)]+c[(j,k)][m]*c[(m,i)]+c[(k,i)][m]*c[(m,j)] for m in range(3)),sp.zeros(3,1))) for (i,j,k) in ((0,1,2),)]
    n=lambda i,j: sp.Matrix([(c[(i,j)][k]-c[(j,k)][i]+c[(k,i)][j])/2 for k in range(3)])   # nabla_{e_i} e_j
    N={(i,j):n(i,j) for i in range(3) for j in range(3)}
    def nab(i,v): return sum((v[j]*N[(i,j)] for j in range(3)),sp.zeros(3,1))
    def Rm(i,j,k): return nab(i,N[(j,k)])-nab(j,N[(i,k)])-sum((c[(i,j)][m]*N[(m,k)] for m in range(3)),sp.zeros(3,1))
    Ric=sp.Matrix(3,3,lambda j,k: sp.simplify(sum(Rm(i,j,k)[i] for i in range(3))))
    curl=[N[(1,0)][2]-N[(2,0)][1], N[(1,0)].T, N[(2,0)].T]
    return jac[0].T,Ric,curl
v=part_c(); la,ka=sp.symbols('lambda kappa'); V_+=[v[0]==sp.zeros(1,3),sp.simplify(v[1]-sp.diag(ka**2/2-2*la**2,0,0))==sp.zeros(3,3),v[2]==[ka,sp.Matrix([[0,la,ka/2]]),sp.Matrix([[0,-ka/2,-la]])]]; print('(c) Jacobi, Ricci, curl(e0) and nabla_1 e0, nabla_2 e0:',v)
def part_d():
    # gam = (w^2/G0)dz^2 + g_N, g_N = ds^2+rho(s)^2 dth^2, w=w(s): Ricci minus field equation; b=(p/w^2)(dz) , h=dz-2dw/w, |beta|^2=G0/w^2
    s=sp.symbols('s'); G0,p=sp.symbols('G0 p',positive=True); w=sp.Function('w')(s); rho=sp.Function('rho')(s)
    wp,wpp=sp.diff(w,s),sp.diff(w,s,2); rp,rpp=sp.diff(rho,s),sp.diff(rho,s,2)
    # orthonormal: Ric_zz=-(lap_N w)/w, Ric_ss=-rho''/rho-w''/w, Ric_tt=-rho''/rho-rho'w'/(rho w)
    lap=wpp+rp*wp/rho; b2=p**2/w**4*G0/w**2; be2=G0/w**2
    # field eq rhs: hh/2 - nabla h + |b|^2 gam-(3/2)bb ; nabla_a h_b = nabla_a beta_b - nabla_a phi_b, nabla beta=-phi_(a beta_b), (zz): phi.dw/w
    phis=2*wp/w
    rzz=be2/2 + phis*wp/w + b2-sp.Rational(3,2)*b2            # nabla_z phi_z = Gamma^s.. = phi_s w'/w
    rss=phis**2/2+sp.diff(phis,s)+b2
    rtt=phis*rp/rho+b2
    e1=-lap/w-rzz; e2=-rpp/rho-wpp/w-rss; e3=-rpp/rho-rp*wp/(rho*w)-rtt
    # claim: e2-e3 = -3( w''-rho'w'/rho )/w  (traceless Hessian), and F=0 equation: div h=|h|^2-|b|^2
    c1=sp.simplify(e2-e3+3*(wpp-rp*wp/rho)/w)
    divh=-(sp.diff(phis,s)+phis*(rp/rho+wp/w)); f0=sp.simplify(divh-(be2+phis**2)+b2)
    Lw=(G0*(p**2/w**4-1)-4*wp**2)/(2*w); c2=sp.simplify(f0+2*(lap-Lw)/w); c3=sp.simplify(e1-(-(lap-Lw)/w))
    W=sp.Function('W'); x=sp.symbols('x',positive=True); c=sp.symbols('c')
    Wx=c/x**2-G0*(p**2/x**2+x**2)/(4*x**2)
    c4=sp.simplify(sp.diff(Wx,x)-((G0*(p**2/x**4-1)-4*Wx)/(2*x)))
    return c1,c2,c3,c4
v=part_d(); V_+=[t==0 for t in v]; print('(d) AdS3 branch, reduction to N (all should be 0):',v)
def part_e():
    # general surface: gam=(w^2/G0)dz^2+exp(2f)(dx^2+dy^2), w,f arbitrary functions of (x,y); beta=dz, phi=2dw/w, h=beta-phi, b=(p/w^2)beta
    x,y,z=X=sp.symbols('x y z'); G0,p=sp.symbols('G0 p',positive=True); w=sp.Function('w')(x,y); f=sp.Function('f')(x,y); E=sp.exp(2*f)
    g=sp.diag(E,E,w**2/G0); gi=g.inv(); d=sp.diff
    Gam=[[[sum(gi[i,l]*(d(g[l,j],X[k])+d(g[l,k],X[j])-d(g[j,k],X[l])) for l in range(3))/2 for k in range(3)] for j in range(3)] for i in range(3)]
    Ric=lambda j,k: sum(d(Gam[i][j][k],X[i])-d(Gam[i][j][i],X[k])+sum(Gam[i][i][l]*Gam[l][j][k]-Gam[i][k][l]*Gam[l][j][i] for l in range(3)) for i in range(3))
    h=[-2*d(w,x)/w,-2*d(w,y)/w,sp.Integer(1)]; b=[0,0,p/w**2]; b2=gi[2,2]*b[2]**2
    cov=lambda v,i,j: d(v[j],X[i])-sum(Gam[l][i][j]*v[l] for l in range(3))
    eq=lambda i,j: Ric(i,j)-(h[i]*h[j]/2-cov(h,i,j)+b2*g[i,j]-sp.Rational(3,2)*b[i]*b[j])
    KN=-(d(f,x,2)+d(f,y,2))/E; lap=(d(w,x,2)+d(w,y,2))/E; dw2=(d(w,x)**2+d(w,y)**2)/E
    # Hessian of w on N
    G2=lambda k,i,j: Gam[k][i][j]
    H=lambda i,j: d(w,X[i],X[j])-sum(G2(k,i,j)*d(w,X[k]) for k in range(2))
    r=[sp.simplify(eq(i,j)-(KN*g[i,j]-3*H(i,j)/w-G0*p**2/w**6*g[i,j])) for i,j in ((0,0),(0,1),(1,1))]      # equation on TN
    r+=[sp.simplify(eq(0,2)),sp.simplify(eq(1,2))]
    divh=sum(gi[i,i]*cov(h,i,i) for i in range(3)); h2=sum(gi[i,i]*h[i]**2 for i in range(3))
    Lw=(G0*(p**2/w**4-1)-4*dw2)/(2*w)
    r.append(sp.simplify((divh-h2+b2)+2*(lap-Lw)/w))                                                              # (2.2) <=> Laplace equation in (2.5)
    r.append(sp.simplify(eq(2,2)/g[2,2]+(lap-Lw)/w))                                                              # zz component gives the same
    tr=sp.simplify(sum((KN*g[i,i]-3*H(i,i)/w-G0*p**2/w**6*g[i,i])/E for i in range(2))-2*(KN-sp.Rational(3,2)*lap/w-G0*p**2/w**6)); r.append(tr)  # K_N formula
    return r
v=part_e(); V_+=[t==0 for t in v]; print('(e) same for an arbitrary surface N (isothermal coordinates), equation (2.5) with K_N (all should be 0):',v)
print('time %.1fs'%(time.time()-t0))
V_=[bool(v) for v in V_]; print('ALL OK (%d conditions)'%len(V_) if V_ and all(V_) else 'FAILED'); raise SystemExit(0 if V_ and all(V_) else 1)
