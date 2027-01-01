"""CHECK 1.  Near-horizon equations of 0907.0410 rederived from the 5D field equations; static reduction.
(a) for RANDOM near-horizon data (nothing assumed) the frame components E_ij and E_{+-} of the 5D Einstein equation and the
    spatial components of the 5D Maxwell equation equal the residuals of the three horizon equations (Riceq),(Feq),(maxeq);
(b) static => dDelta = h Delta: algebra of V^T(V); (b2) V^Ric(V)=0 for static data;
(b3) static => dDelta = h Delta from the three horizon equations alone: contracted Bianchi identity (exact evaluation at random jets);
(c) h=-dln Gam, e != 0: the right sides of (Riceq), (Feq) in the A-form (1.8), (1.9), for general xi;
(d) h=-dln Gam, arbitrary b and e (also e=0), xi=1: (Riceq), (Feq), (maxeq), dF-hat=0 are equivalent to (1.4)-(1.6)."""
from jets import *
import sympy as sp, time
t0=time.time(); rng=random.Random(11)
S3=None
def rand_metric(n,d,rng,off=0,N=None):
    N=N or n; vs=list(range(off,off+n)); g=[[None]*n for _ in range(n)]
    for i in range(n):
        for j in range(i,n):
            g[i][j]=g[j][i]=rnd_jet(rng,N,d,c0=(rng.randint(3,5) if i==j else Fr(rng.randint(-2,2),3)),vars_=vs)
    return g
# --- (a) 5D <-> 3D.  sqrt3 is avoided by writing F5 = (sqrt3/2) Phi5, F-hat=(sqrt3/2) Phi.
def part_a(seed):
    rng=random.Random(seed); d=3; N=5
    gam=rand_metric(3,d,rng,2,N); h=[rnd_jet(rng,N,d,vars_=[2,3,4]) for _ in range(3)]
    F=rnd_jet(rng,N,d,vars_=[2,3,4]); De=rnd_jet(rng,N,d,c0=Fr(5,4),vars_=[2,3,4]); a=[rnd_jet(rng,N,d,vars_=[2,3,4]) for _ in range(3)]
    xi=Fr(rng.randint(1,7),rng.randint(1,5)); r0=Fr(3,7); r=J.var(N,d,1,r0); Z=J.const(N,d,0)
    g=[[Z]*5 for _ in range(5)]; g=[list(q) for q in g]
    g[0][0]=r*r*F; g[0][1]=g[1][0]=J.const(N,d,1)
    for i in range(3):
        g[0][2+i]=g[2+i][0]=r*h[i]
        for j in range(3): g[2+i][2+j]=gam[i][j]
    geo=Geo(g); Ric=geo.ricci()
    A5=[r*De,Z,a[0],a[1],a[2]]                       # potential of Phi5: d(Delta r dv)+Phi
    P=[[A5[n].D(m)-A5[m].D(n) for n in range(5)] for m in range(5)]
    R5=range(5); gi=geo.gi
    Pu=[[sum((gi[m][p]*gi[n][q]*P[p][q] for p in R5 for q in R5),P[0][0]*0) for n in R5] for m in R5]
    P2=sum((P[m][n]*Pu[m][n] for m in R5 for n in R5),P[0][0]*0)
    PP=[[sum((gi[p][q]*P[m][p]*P[n][q] for p in R5 for q in R5),P[0][0]*0) for n in R5] for m in R5]
    # R_mn = 2(FF - g F^2/6), F=(sqrt3/2)Phi  => 2*3/4 = 3/2
    E=[[Ric[m][n]-(PP[m][n]-g[m][n]*P2/6)*Fr(3,2) for n in R5] for m in R5]
    # frame  e_i = d_i - r h_i d_r , e_+ = d_v - r^2 F/2 d_r , e_- = d_r
    ei=[[Z, -(r*h[i])]+[J.const(N,d,1 if j==i else 0) for j in range(3)] for i in range(3)]
    ep=[J.const(N,d,1), r*r*F*Fr(-1,2),Z,Z,Z]; em=[Z,J.const(N,d,1),Z,Z,Z]
    con=lambda u,w: sum((u[m]*w[n]*E[m][n] for m in R5 for n in R5),E[0][0]*0).v()
    # 3D side (same jets, geometry of gam in variables 2,3,4)
    sub=lambda f: J(3,f.d,{k[2:]:v for k,v in f.c.items()})
    g3=Geo([[sub(gam[i][j]) for j in range(3)] for i in range(3)]); h3=[sub(q) for q in h]; F3=sub(F); D3=sub(De); a3=[sub(q) for q in a]
    Ph=[[a3[n].D(m)-a3[m].D(n) for n in range(3)] for m in range(3)]
    Rg=g3.ricci(); nh=g3.cov1(h3); R3=range(3)
    PhPh=[[sum((g3.gi[p][q]*Ph[m][p]*Ph[n][q] for p in R3 for q in R3),Ph[0][0]*0) for n in R3] for m in R3]; Ph2=g3.tr(PhPh)
    resR=[[Rg[i][j]-(h3[i]*h3[j]/2-(nh[i][j]+nh[j][i])/2+PhPh[i][j]*Fr(3,2)+D3*D3*g3.g[i][j]/2-g3.g[i][j]*Ph2*Fr(1,4)) for j in R3] for i in R3]
    resF=F3-(g3.dot(h3,h3)/2-g3.div(h3)/2-D3*D3-Ph2*Fr(1,4))
    ok1=all(con(ei[i],ei[j])==resR[i][j].v() for i in R3 for j in R3)
    ok2=con(ep,em)==resF.v()
    # Maxwell: X^n = nabla_m Phi^{mn} + s * (2xi/sqrt3)(sqrt3/2) * (1/4) eps^{nabcd}Phi_ab Phi_cd /..., eps(v r x1 x2 x3)=+1/sqrt|g|
    # to stay rational multiply by sqrt|g|: d_m( W Phi^{mn} ) with W^2=|g|; use (1/2)|g|' /|g|.
    dg5=det(g)*(-1)                                   # = det gam > 0
    D3g=det(g3.g).v()
    nab=[sum((Pu[m][n].D(m)+Pu[m][n]*(dg5.D(m)/dg5)/2 for m in R5),Pu[0][0].D(0)*0).v() for n in R5]
    top=[sum(sgn((n,)+p)*P[p[0]][p[1]].v()*P[p[2]][p[3]].v() for p in permutations([q for q in R5 if q!=n])) for n in R5]  # needs /sqrt|g|
    # 3D: (maxeq) with F-hat=(sqrt3/2)Phi reads d*Phi = -*i_h Phi - *(dDelta-Delta h) + 2 xi Delta Phi.  Apply * and use
    # *(d*Phi)_c = - nabla^a Phi_ac :   nabla^a Phi_ac - h^a Phi_ac - (dDelta-Delta h)_c + xi Delta eps_c^{ab}Phi_ab = 0.
    Phu=[[sum((g3.gi[m][p]*g3.gi[n][q]*Ph[p][q] for p in R3 for q in R3),Ph[0][0]*0) for n in R3] for m in R3]; dd=det(g3.g)
    divP=[sum((Phu[m][n].D(m)+Phu[m][n]*(dd.D(m)/dd)/2 for m in R3),Phu[0][0].D(0)*0) for n in R3]
    hu=g3.up(h3); ihP=[sum((hu[m]*Ph[m][n] for m in R3),Ph[0][0]*0) for n in R3]
    v3=[divP[n]-g3.up([ihP[k]+(D3.D(k)-D3*h3[k]) for k in R3])[n] for n in R3]
    curl=[sum(sgn((n,)+p)*Ph[p[0]][p[1]].v() for p in permutations([q for q in R3 if q!=n])) for n in R3]   # needs /sqrt(det gam); = eps^{nab}Phi_ab
    # 5D component along e_i: raise index -> spatial upper components X^{2+n}
    res=[]
    for s in (1,-1):
        # rational part must match and irrational (1/sqrt det) part must match separately
        rat=all(nab[2+n]==v3[n].v() for n in R3)
        irr=all(s*xi*top[2+n]*Fr(1,4)== xi*D3.v()*curl[n] for n in R3)
        res.append((rat,irr))
    return ok1,ok2,res
def part_b():
    # orthonormal frame at a point: V_b = r^2F dv + dr + r h ; Phi5 = d(r Delta)^dv + Phi
    r,F,D=sp.symbols('r F Delta'); h=sp.symbols('h1:4'); dD=sp.symbols('d1:4'); p12,p13,p23=sp.symbols('p12 p13 p23')
    g=sp.zeros(5); g[0,0]=r**2*F; g[0,1]=g[1,0]=1
    for i in range(3): g[0,2+i]=g[2+i,0]=r*h[i]; g[2+i,2+i]=1
    P=sp.zeros(5); P[1,0]=D; P[0,1]=-D
    for i in range(3): P[2+i,0]=r*dD[i]; P[0,2+i]=-r*dD[i]
    for (i,j,q) in ((0,1,p12),(0,2,p13),(1,2,p23)): P[2+i,2+j]=q; P[2+j,2+i]=-q
    gi=g.inv(); W=(P*gi*P.T)[0,:]              # Phi_{v d} Phi_m^d
    V=g[0,:]                                    # V_flat
    wed=lambda m,n: sp.expand(sp.simplify(V[m]*W[n]-V[n]*W[m]))
    Ph=P[2:5,2:5]; y=sp.Matrix([dD[i]-h[i]*D for i in range(3)])
    target=(Ph+D*sp.eye(3))*y                  # (F-hat_ab + sqrt3/2 Delta gam_ab)(dDelta-h Delta)^b up to the factor sqrt3/2
    ra=[wed(1,2+i) for i in range(3)]
    c=sp.simplify(ra[0]/(r*target[0]))
    return c, all(sp.expand(ra[i]-c*r*target[i])==0 for i in range(3)), all(sp.simplify(V[2+i]*W[2+j]-V[2+j]*W[2+i]-c*r**2*(h[i]*target[j]-h[j]*target[i]))==0 for i in range(3) for j in range(3))
def part_b2(seed):
    """static data h=d f, F=F0 exp(f) (locally the general solution of dh=0,dF=hF): the 5D GEOMETRY satisfies V^Ric(V)=0 identically."""
    rng=random.Random(seed); d=3; N=5; gam=rand_metric(3,d,rng,2,N); f=rnd_jet(rng,N,4,c0=0,vars_=[2,3,4]); h=[f.D(2+i) for i in range(3)]
    ex=J.const(N,d,1); t=J.const(N,d,1); fd=J(N,d,{k:v for k,v in f.c.items() if sum(k)<=d})
    for n in range(1,d+1): t=t*fd*Fr(1,n); ex=ex+t
    F=ex*Fr(-7,3); r=J.var(N,d,1,Fr(3,7)); Z=J.const(N,d,0); g=[[Z]*5 for _ in range(5)]
    g[0][0]=r*r*F; g[0][1]=g[1][0]=J.const(N,d,1)
    for i in range(3):
        g[0][2+i]=g[2+i][0]=r*h[i]
        for j in range(3): g[2+i][2+j]=gam[i][j]
    Ric=Geo(g).ricci(); V=[g[0][m].v() for m in range(5)]; RV=[Ric[0][m].v() for m in range(5)]
    return all(V[m]*RV[n]==V[n]*RV[m] for m in range(5) for n in range(5)), any(q!=0 for q in RV)
def part_c(seed):
    rng=random.Random(seed); d=3; g=Geo(rand_metric(3,d,rng)); R3=range(3)
    G=rnd_jet(rng,3,d,c0=2); A=[rnd_jet(rng,3,d) for _ in range(3)]; e,xi,C2=Fr(5,3),Fr(rng.randint(1,5),2),Fr(7,4)
    h=[-(G.D(i)/G) for i in R3]; F=J.const(3,d,-C2)/G; De=J.const(3,d,e)/G
    # F-hat=(sqrt3/2)Phi with Phi_ab := (2 xi e/G) eps_abc A^c ; Phi_ac Phi_b^c = (2 xi e/G)^2 (|A|^2 gam - A A)
    u=g.dot(A,A); k=(J.const(3,d,2*xi*e)/G); PP=[[k*k*(u*g.g[i][j]-A[i]*A[j]) for j in R3] for i in R3]; P2=g.tr(PP)
    nh=g.cov1(h); Hs=g.hess(G)
    rhs=[[h[i]*h[j]/2-(nh[i][j]+nh[j][i])/2+PP[i][j]*Fr(3,2)+De*De*g.g[i][j]/2-g.g[i][j]*P2*Fr(1,4) for j in R3] for i in R3]
    mine=[[Hs[i][j]/G-G.D(i)*G.D(j)/(G*G*2)+(1+8*xi*xi*u)*e*e/(G*G*2)*g.g[i][j]-6*xi*xi*e*e*A[i]*A[j]/(G*G) for j in R3] for i in R3]
    ok1=all((rhs[i][j]-mine[i][j]).v()==0 for i in R3 for j in R3)
    resF=F-(g.dot(h,h)/2-g.div(h)/2-De*De-P2*Fr(1,4))
    mineF=(g.tr(Hs)+2*C2-(1+2*xi*xi*u)*2*e*e/G)*(Fr(-1,2))/G
    ok2=(resF-mineF).v()==0
    return ok1,ok2
def rand_coframe(rng,d):
    """metric g=E^T E with a random coframe E, so that sqrt(det g)=det E is rational"""
    R3=range(3); E=[[rnd_jet(rng,3,d,c0=(rng.randint(2,4) if i==j else Fr(rng.randint(-1,1),2))) for j in R3] for i in R3]
    return [[sum((E[k][i]*E[k][j] for k in R3),E[0][0]*0) for j in R3] for i in R3],det(E)
eps3=lambda i,j,k: (i-j)*(j-k)*(k-i)//2
def part_b3(seed):
    """T_ab=rhs(Riceq), F=rhs(Feq), dh=0, dPhi=0 (F-hat=(sqrt3/2)Phi), E_ab=R_ab-T_ab, w=dDelta-Delta h:
       nabla^a T_ab-(1/2)nabla_b T = d_bF-F h_b+(3/2)(nabla^a Phi_ac-h^a Phi_ac)Phi_b^c+(3/2)Delta w_b - E_ba h^a  identically."""
    rng=random.Random(seed); d=3; R3=range(3); g=Geo(rand_metric(3,d,rng)); f=rnd_jet(rng,3,4); h=[f.D(i) for i in R3]; h=[J(3,3,q.c) for q in h]
    De=rnd_jet(rng,3,d); a=[rnd_jet(rng,3,4) for _ in R3]; Ph=[[J(3,3,(a[n].D(m)-a[m].D(n)).c) for n in R3] for m in R3]
    Z=De*0; gi=g.gi; mix=[[sum((gi[c][e]*Ph[b][e] for e in R3),Z) for c in R3] for b in R3]      # Phi_b^c
    PP=[[sum((Ph[m][c]*mix[n][c] for c in R3),Z) for n in R3] for m in R3]; P2=g.tr(PP); nh=g.cov1(h); Ric=g.ricci()
    T=[[h[i]*h[j]/2-(nh[i][j]+nh[j][i])/2+PP[i][j]*Fr(3,2)+De*De*g.g[i][j]/2-g.g[i][j]*P2*Fr(1,4) for j in R3] for i in R3]
    F=g.dot(h,h)/2-g.div(h)/2-De*De-P2*Fr(1,4); tr=g.tr(T)
    def dv(T): # nabla^a T_ab
        return [sum((gi[a_][c]*(T[a_][b].D(c)-sum((g.G[e][c][a_]*T[e][b]+g.G[e][c][b]*T[a_][e] for e in R3),Z)) for a_ in R3 for c in R3),Z) for b in R3]
    dT=dv(T); dP=dv(Ph); hu=g.up(h)
    ok=[]
    for b in R3:
        lhs=(dT[b]-tr.D(b)/2).v()
        rhs=(F.D(b)-F*h[b]).v()+sum((dP[c]-sum((hu[a_]*Ph[a_][c] for a_ in R3),Z)).v()*mix[b][c].v() for c in R3)*Fr(3,2)+Fr(3,2)*(De*(De.D(b)-De*h[b])).v()-sum((Ric[b][a_]-T[b][a_]).v()*hu[a_].v() for a_ in R3)
        ok.append(lhs==rhs)
    return all(ok)
def part_d(seed,e):
    rng=random.Random(seed); d=3; R3=range(3); gm,sq=rand_coframe(rng,d); g=Geo(gm); G=rnd_jet(rng,3,d,c0=2); b=[rnd_jet(rng,3,d) for _ in R3]; Z=G*0; e=Fr(e)
    h=[-(G.D(i)/G) for i in R3]; F=J.const(3,d,-1)/G; De=J.const(3,d,e)/G; bu=g.up(b); b2=g.dot(b,b)
    Ph=[[sum((sq*bu[k]*eps3(i,j,k) for k in R3 if eps3(i,j,k)),Z) for j in R3] for i in R3]                  # Phi=*b, F-hat=(sqrt3/2)Phi
    PP=[[sum((g.gi[p][q]*Ph[i][p]*Ph[j][q] for p in R3 for q in R3),Z) for j in R3] for i in R3]; P2=g.tr(PP); nh=g.cov1(h); Hs=g.hess(G)
    T=[[h[i]*h[j]/2-(nh[i][j]+nh[j][i])/2+PP[i][j]*Fr(3,2)+De*De*g.g[i][j]/2-g.g[i][j]*P2*Fr(1,4) for j in R3] for i in R3]
    r6=[[Hs[i][j]/G-G.D(i)*G.D(j)/(G*G*2)+(J.const(3,d,e*e)/(G*G*2)+b2)*g.g[i][j]-b[i]*b[j]*Fr(3,2) for j in R3] for i in R3]
    k1=all((T[i][j]-r6[i][j]).v()==0 for i in R3 for j in R3)
    resF=F-(g.dot(h,h)/2-g.div(h)/2-De*De-P2*Fr(1,4)); k2=(resF+(g.tr(Hs)+2-J.const(3,d,2*e*e)/G-G*b2)/G/2).v()==0
    # (maxeq) as in part (a), upper index:  nabla_a Phi^{ac}-h_a Phi^{ac}-w^c+Delta eps^{cab}Phi_ab ; times sqrt(det g)
    Pu=[[sum((g.gi[i][p]*g.gi[j][q]*Ph[p][q] for p in R3 for q in R3),Z) for j in R3] for i in R3]
    mx=[sum(((sq*Pu[a_][c]).D(a_)-sq*h[a_]*Pu[a_][c] for a_ in R3),Z)+De*sum((Ph[i][j]*eps3(c,i,j) for i in R3 for j in R3),Z) for c in R3]        # w=0 since Delta=e/Gam
    Gb=[G*q for q in b]; cu=[[Gb[n].D(m)-Gb[m].D(n)-Ph[m][n]*2*e for n in R3] for m in R3]                     # d(Gam b)-2e*b
    k3=all((mx[c]*G+sum((cu[i][j]*eps3(c,i,j) for i in R3 for j in R3),Z)/2).v()==0 for c in R3)
    dPh=sum((Ph[(i+1)%3][(i+2)%3].D(i) for i in R3),Z); k4=(dPh-sq*g.div(b)).v()==0
    return k1,k2,k3,k4
V_=[]
for s in range(1,4):
    a=part_a(s); V_+=[a[0],a[1],[tuple(bool(t) for t in v) for v in a[2]]==[(True,False),(True,True)]]; print('(a) seed',s,': E_ij = residual(Riceq):',a[0],'| E_{+-} = residual(Feq):',a[1],'| Maxwell (rational part, eps part) for the two orientations:',a[2])
c,b1,b2=part_b(); V_+=[b1,b2]; print('(b) V^T(V) components = const*r*(F-hat+sqrt3/2 Delta)(dDelta-h Delta): const',c,b1,b2)
v=[part_b2(s) for s in (1,2,3)]; V_+=[t for w in v for t in w]; print('(b2) static => V^Ric(V)=0 (geometry only), Ric(V) nonzero:',v)
v=[part_b3(s) for s in range(1,5)]; V_+=v; print('(b3) contracted Bianchi identity:',v)
for s in range(1,4): v=part_c(s); V_+=list(v); print('(c) seed',s,'Ricci rhs identity, F0 identity:',v)
for s,e in ((1,0),(2,0),(3,Fr(5,3)),(4,-2)): v=part_d(s,e); V_+=list(v); print('(d) seed',s,'e =',e,': (1.6), (1.5), d(Gam b)=2e*b, div b=0:',v)
print('time %.1fs'%(time.time()-t0))
V_=[bool(v) for v in V_]; print('ALL OK (%d conditions)'%len(V_) if V_ and all(V_) else 'FAILED'); raise SystemExit(0 if V_ and all(V_) else 1)
