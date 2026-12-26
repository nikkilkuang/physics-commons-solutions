"""Section 7: perturbative uniqueness of RNT_5 (all checks symbolic).  Usage: python3 16_perturbative_uniqueness_check.py [parts]   (parts = subset of ABCD ; default all)
 A  T-odd vector-type perturbations  h_{ti} = -r^2 Omega(r) V_i , a_i = a(r) V_i  (V = transverse vector harmonic on S^3, *dV = +-(l+1)V) in the full linearised 5D equations:
      (r^5 Omega')' = m r^3 Omega/f + 4 Qh a' ,   (r f a')' = (l+1)^2 a/r + Qh Omega' ,   m = l(l+2)-3 , Qh = r^3 A_t' = sqrt(3) q
    for l=1 (both chiralities), l=2, l=3, l=5;   all other components of the linearised equations vanish identically.
 B  T-odd scalar-type perturbations: the r-components of the linearised equations are algebraic and force  w_s'-w_r = 0 , a_s'-a_r-A_t' w_s = 0  (pure gauge).
 C  static fields: the 5D equations for  -N^2 dt^2 + g_ij dx^i dx^j , A = (sqrt3/2) u dt  are equivalent to the sigma model
      Ric(gt) = (3/2)(dN^2-du^2)/N^2 ,  gt = N g ,  target metric invariant under chi_+- = u +- N -> M(chi_+-), M Moebius.
 D  M(chi) = sqrt(x_+/x_-)(q chi + x_-)/(q chi + x_+) maps RNT_5 to the vacuum Schwarzschild-Tangherlini solution with radial variable x - x_- and the same gt;
    N_S/N and u_S are even in N, i.e. smooth functions of (N^2,u)."""
import sympy as sp, sys
t,r,z,p1,p2=sp.symbols('t r z phi1 phi2'); s,Qh=sp.symbols('s Qh',positive=True); q2=Qh**2/3; sq3=sp.sqrt(3)
rat=lambda e: sp.cancel(sp.together(e))
def linear_EM(X,g0,rootdet,A0,h,a1):
    """linearised  R_mn - 2(F_ma F_n^a - g F^2/6)  and  d_m( sqrt(-g) F^{mn} )/sqrt(-g)  for g0+eps h , A0+eps a1"""
    n=len(X); R=range(n); gi=g0.inv()
    G0=[[[rat(sum(gi[a,d]*(sp.diff(g0[d,b],X[c])+sp.diff(g0[d,c],X[b])-sp.diff(g0[b,c],X[d])) for d in R if gi[a,d]!=0)/2) for c in R] for b in R] for a in R]
    Dh=[[[sp.diff(h[a,b],X[c])-sum(G0[d][a][c]*h[d,b]+G0[d][b][c]*h[a,d] for d in R) for c in R] for b in R] for a in R]
    G1=[[[rat(sum(gi[a,d]*(Dh[d][b][c]+Dh[d][c][b]-Dh[b][c][d]) for d in R if gi[a,d]!=0)/2) for c in R] for b in R] for a in R]
    tr=[rat(sum(G1[a][a][b] for a in R)) for b in R]
    cov=lambda a,b,c,e: sp.diff(G1[a][b][c],X[e])+sum(G0[a][d][e]*G1[d][b][c]-G0[d][b][e]*G1[a][d][c]-G0[d][c][e]*G1[a][b][d] for d in R)
    F0=sp.Matrix(n,n,lambda i,j: sp.diff(A0[j],X[i])-sp.diff(A0[i],X[j])); F1=sp.Matrix(n,n,lambda i,j: sp.diff(a1[j],X[i])-sp.diff(a1[i],X[j])); hi=-gi*h*gi
    T0=F0*gi*F0.T; T1=F1*gi*F0.T+F0*gi*F1.T+F0*hi*F0.T; sq0=(gi*T0).trace(); sq1=(hi*T0).trace()+(gi*T1).trace()
    E=sp.zeros(n,n)
    for b in R:
        for c in range(b,n):
            E[b,c]=E[c,b]=rat(sum(cov(a,b,c,a) for a in R)-(sp.diff(tr[b],X[c])-sum(G0[d][b][c]*tr[d] for d in R))-2*(T1[b,c]-(h[b,c]*sq0+g0[b,c]*sq1)/6))
    Fu1=gi*F1*gi.T+hi*F0*gi.T+gi*F0*hi.T+(gi*F0*gi.T)*(gi*h).trace()/2
    return E,[rat(sum(sp.diff(rootdet*Fu1[m,k],X[m]) for m in R)/rootdet) for k in R]
X=[t,r,z,p1,p2]; f=1-s/r**2+q2/r**4; phi=-Qh/(2*r**2)                         # z = sin^2 theta, x1+i x3 ~ sqrt(z) e^{i phi1}, x2+i x4 ~ sqrt(1-z) e^{i phi2}
gam=[1/(4*z*(1-z)),z,1-z]; g0=sp.diag(-f,1/f,*[r**2*g for g in gam]); A0=[phi,0,0,0,0]; rootdet=r**3/2
def harmonics():
    out={'l=1,+':(1,[0,z,1-z]),'l=1,-':(1,[0,z,-(1-z)]),'l=2':(2,[0,sp.sqrt(1-z)*sp.cos(p2)*z,0])}
    for l in (3,5):                                                             # c v1 = -2z v2_z , c v2 = 2(1-z) v1_z , c = l+1 : polynomial solution
        c=l+1; n=c//2; co=sp.symbols('k2:%d'%(n+1)); v=z+sum(k*z**(j+2) for j,k in enumerate(co)); w=sp.expand(2*(1-z)*sp.diff(v,z)/c)
        so=sp.solve(sp.Poly(sp.expand(c*v+2*z*sp.diff(w,z)),z).coeffs(),co,dict=True)[0]; out['l=%d'%l]=(l,[0,sp.expand(v.subs(so)),sp.expand(w.subs(so))])
    return out
def partA():
    Om=sp.Function('Omega')(r); a=sp.Function('a')(r)
    for name,(l,W) in harmonics().items():
        h=sp.zeros(5,5); a1=[0]*5
        for i in range(3): h[0,2+i]=h[2+i,0]=-r**2*Om*W[i]; a1[2+i]=a*W[i]
        E,M=linear_EM(X,g0,rootdet,A0,h,a1); m=l*(l+2)-3
        e1=sp.diff(r**5*sp.diff(Om,r),r)-m*r**3*Om/f-4*Qh*sp.diff(a,r); e2=sp.diff(r*f*sp.diff(a,r),r)-(l+1)**2*a/r-Qh*sp.diff(Om,r)
        for i in range(3): E[0,2+i]=E[2+i,0]=rat(E[0,2+i]-f/(2*r**3)*e1*W[i]); M[2+i]=rat(M[2+i]-e2*W[i]/(r**3*gam[i]))
        print('  A %-6s E_ti = (f/2r^3)[Omega-eq] V_i , M^i = (1/r^3)[a-eq] V^i , all other components 0 :'%name, all(sp.simplify(e)==0 for e in E) and all(sp.simplify(e)==0 for e in M),flush=True)
def partB():
    wr,ws,ar,as_=[sp.Function(n)(r) for n in ('w_r','w_s','a_r','a_s')]; ang=[z,p1,p2]
    for name,l,Y in (('l=1',1,sp.sqrt(1-z)*sp.cos(p2)),('l=2',2,1-2*z)):
        h=sp.zeros(5,5); a1=[0]*5; h[0,1]=h[1,0]=-f*wr*Y; a1[1]=ar*Y
        for i in range(3): h[0,2+i]=h[2+i,0]=-f*ws*sp.diff(Y,ang[i]); a1[2+i]=as_*sp.diff(Y,ang[i])
        E,M=linear_EM(X,g0,rootdet,A0,h,a1); XX=sp.diff(ws,r)-wr; YY=sp.diff(as_,r)-ar-sp.diff(phi,r)*ws; k=l*(l+2)
        print('  B %s : M^r = (l(l+2) f/r^2) YY S :'%name,sp.simplify(M[1]-k*f/r**2*YY*Y)==0,'; E_tr = (l(l+2) f/2r^2) XX S :',sp.simplify(E[0,1]-k*f/(2*r**2)*XX*Y)==0,'  with XX=w_s\'-w_r , YY=a_s\'-a_r-A_t\' w_s',flush=True)
def partC():
    x,y,v,w=sp.symbols('x y v w'); Y=[x,y,v,w]; N,u,a,b,c,d=[sp.Function(n)(x,y) for n in ('N','u','a','b','c','d')]
    def ricci(X,g):
        n=len(X); gi=g.inv()
        G=[[[sum(gi[i,l]*(sp.diff(g[l,j],X[k])+sp.diff(g[l,k],X[j])-sp.diff(g[j,k],X[l])) for l in range(n))/2 for k in range(n)] for j in range(n)] for i in range(n)]
        R=sp.zeros(n,n)
        for j in range(n):
            for k in range(j,n):
                R[j,k]=R[k,j]=sum(sp.diff(G[i][j][k],X[i])-sp.diff(G[i][j][i],X[k])+sum(G[i][i][l]*G[l][j][k]-G[i][k][l]*G[l][j][i] for l in range(n)) for i in range(n))
        return R
    g4=sp.diag(a,b,c,d); G5=sp.diag(-N**2,a,b,c,d); X5=[t,x,y,v,w]; A=[sq3*u/2,0,0,0,0]
    F=sp.Matrix(5,5,lambda i,j: sp.diff(A[j],X5[i])-sp.diff(A[i],X5[j])); gi=G5.inv(); T=F*gi*F.T; sq=(gi*T).trace()
    E=ricci(X5,G5)-2*(T-G5*sq/6); du=[sp.diff(u,c_) for c_ in Y]; dN=[sp.diff(N,c_) for c_ in Y]
    det=N*sp.sqrt(a*b*c*d); Mx=sum(sp.diff(det*(gi*F*gi.T)[m,0],X5[m]) for m in range(5))
    gt=N*g4; Rt=ricci(Y,gt); gti=gt.inv(); dt=sp.sqrt(a*b*c*d)*N**2
    div=lambda vec: sum(sp.diff(dt*gti[i,i]*vec[i],Y[i]) for i in range(4))/dt
    s1=div([n/N for n in dN])-sum(gti[i,i]*du[i]**2 for i in range(4))/N**2; s2=div([k/N**2 for k in du])
    sig=sp.Matrix(4,4,lambda i,j: Rt[i,j]-sp.Rational(3,2)*(dN[i]*dN[j]-du[i]*du[j])/N**2)
    print('  C  R_tt-eq. = N^3 [box~ ln N - |du|~^2/N^2] :',sp.simplify(E[0,0]-N**3*s1)==0,'; Maxwell eq. = -(sqrt3/2) N div~(du/N^2) x sqrt(-g) :',sp.simplify(Mx/det/s2+sq3*N/2)==0,
          '; R_ij-eq. = [Ric~ - (3/2)(dN^2-du^2)/N^2]_ij + (N/2) g_ij [box~ ln N - ...] :',all(sp.simplify(E[1+i,1+j]-sig[i,j]-g4[i,j]*N*s1/2)==0 for i in range(4) for j in range(4)),flush=True)
    cp,cm,al,be,ga,de=sp.symbols('chi_p chi_m alpha beta gamma delta'); Mo=lambda c_:(al*c_+be)/(ga*c_+de)
    print('     Moebius invariance of d chi_+ d chi_-/(chi_+-chi_-)^2 :',sp.simplify(sp.diff(Mo(cp),cp)*sp.diff(Mo(cm),cm)/(Mo(cp)-Mo(cm))**2-1/(cp-cm)**2)==0)
def partD():
    x,xp,xm,N,u=sp.symbols('x x_+ x_- N u',positive=True); q=sp.sqrt(xp*xm); f=(1-xp/x)*(1-xm/x)
    M=lambda c_: sp.sqrt(xp/xm)*(q*c_+xm)/(q*c_+xp)
    NS=(M(u+N)-M(u-N))/2; uS=(M(u+N)+M(u-N))/2; r2=sp.simplify(NS/N)
    print('  D  N_S/N even in N:',sp.simplify(r2-r2.subs(N,-N))==0,'; u_S even in N:',sp.simplify(uS-uS.subs(N,-N))==0,'; M(1),M(-1) =',sp.simplify(M(1)),sp.simplify(M(-1)))
    fN=sp.Symbol('fN',positive=True); NS2=sp.simplify(sp.expand(sp.simplify((NS**2).subs(u,-q/x))).subs(N,sp.sqrt(fN)).subs(fN,f)); uu=sp.simplify(sp.simplify(uS.subs(u,-q/x)).subs(N,sp.sqrt(fN)).subs(fN,f))
    print('     on RNT (u=-q/x, N^2=f):  N_S^2 - (x-x_+)/(x-x_-) =',sp.simplify(NS2-(x-xp)/(x-xm)),';  u_S =',uu)
    n2=(x-xp)/(x-xm); print('     same gt = N g (angular part, radial part):',sp.simplify(f*x**2-n2*(x-xm)**2)==0, sp.simplify(f/(4*x*f)**2-n2/(4*(x-xm)*n2)**2)==0)
part=sys.argv[1] if len(sys.argv)>1 else 'ABCD'
for c in part: globals()['part'+c]()
