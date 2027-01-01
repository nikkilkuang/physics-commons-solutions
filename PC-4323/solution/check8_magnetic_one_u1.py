"""Section 8 (e=0, one U(1)): exact checks for Theorem 4.   usage: check8_magnetic_one_u1.py [r|a|b|c|d|e]   (default: all)
Equation numbers are those of solution.md, Section 8.
(r) the reduction of (8.1) to (8.3)-(8.8) on random rational 2-jets; (a) the same identities proved symbolically (indeterminate jet coefficients, FLINT polynomials; arithmetic of check7):
    gam=V^2 eta^2+h, h=E(dX^2+dY^2), eta=dtau+W dY, kap=W_X/E, b=(c/Gam) eta+(1/V) *_B a.  Every component of (1.4)-(1.6), e=0, is a combination of the printed scalar equations.
(b) divergence identities of Section 8.4 (c=0) and Section 8.5 (K has zeros); the function Xi of Section 8.6.
(c) V=R sin th, a=V dth, kap=c=0: equations (8.9) and (8.12) in the metric q=V h, formula (8.13), Lemma 8.1: the identity (8.11) for nu and the Hessian formula.  Coordinates (th,chi), h=X^-1(dth^2+Gam^-2 dchi^2).
(d) positive control: an explicit local (chi-independent) solution of (1.5), (1.6); value of nu and the identity (8.11) on it.
(e) equivalence of (8.16)-(8.18) with (8.6)-(8.8)."""
import sys,time,random
from fractions import Fraction as Fr
import sympy as sp
import check7_one_u1_reduction as c7
from flint import fmpq_mpoly_ctx,Ordering
t0=time.time()
NM=[a+str(i) for a in ('V','G','E') for i in range(6)]+[a+str(i) for a in ('p','q') for i in range(3)]+['W%d'%i for i in range(6)]+['c']
c7.CT=fmpq_mpoly_ctx.get(NM,Ordering.degrevlex); c7.GN=dict(zip(NM,c7.CT.gens())); c7.B3=[c7.GN['V0'],c7.GN['G0'],c7.GN['E0']]       # V0,G0,E0 at positions 0,6,12, as class L requires
J,L,rnd,IDX,GN=c7.J,c7.L,c7.rnd,c7.IDX,c7.GN
def reduction(seed,mut=Fr(3)):
    zero=lambda: J({i:Fr(0) for i in IDX})
    if seed is None:
        V,G,E,W=[c7.sym(a) for a in ('V','G','E','W')]; a1,a2=zero(),zero(); c=J.const(L(GN['c']))
        for n,i in enumerate(IDX[:3]): a1.c[i]=L(GN['p%d'%n]); a2.c[i]=L(GN['q%d'%n])
    else: random.seed(seed); V,G,E=rnd(True),rnd(True),rnd(True); W=rnd(); a1,a2=rnd(),rnd(); c=J.const(Fr(random.randint(1,9),random.randint(1,5)))
    one,z=J.const(1),J.const(0); d=lambda F,k:F.d(k) if k else J.const(0); R3=range(3)
    kap=W.d(1)/E; om=[one,z,W]; b=[c/G*om[0],-a2/V,c/G*W+a1/V]                                   # *_B a=(-a2,a1)
    g=[[V*V*om[i]*om[j]+(E if i==j and i>0 else z) for j in R3] for i in R3]; iV=1/(V*V); iE=1/E; gi=[[iV+W*W*iE,z,-(W*iE)],[z,iE,z],[-(W*iE),z,iE]]
    C=[[[sum((gi[i][l]*(d(g[l][j],k)+d(g[l][k],j)-d(g[j][k],l)) for l in R3),z)*Fr(1,2) for k in R3] for j in R3] for i in R3]
    Ric=[[sum((d(C[i][j][k],i)-d(C[i][j][i],k)+sum((C[i][i][l]*C[l][j][k]-C[i][k][l]*C[l][j][i] for l in R3),z) for i in R3),z) for k in R3] for j in R3]
    bb=sum((gi[i][j]*b[i]*b[j] for i in R3 for j in R3),z); hs=lambda i,j: d(d(G,j),i)-sum((C[l][i][j]*d(G,l) for l in R3),z)
    D=[[(Ric[i][j]-hs(i,j)/G+d(G,i)*d(G,j)/(2*G*G)-bb*g[i][j]+Fr(3,2)*b[i]*b[j]) for j in R3] for i in R3]       # (1.6), e=0
    det=V*E; up=lambda f:[sum((gi[i][j]*f[j] for j in R3),z) for i in R3]; div=lambda f: sum((d(det*v,i) for i,v in enumerate(up(f))),z)/det
    curl=lambda i,j: d(G*b[j],i)-d(G*b[i],j); lapG=div([d(G,i) for i in R3])
    # scalar equations printed in Section 8 (differences left-right)
    ip=lambda p,q:(p[0]*q[0]+p[1]*q[1])*iE; gr=lambda F:(d(F,1),d(F,2)); dl=lambda F:(d(F,1)/F,d(F,2)/F); Lap=lambda F:(d(d(F,1),1)+d(d(F,2),2))*iE; a=(a1,a2)
    divB=lambda f,v:(d(f*v[0],1)+d(f*v[1],2))*iE; p,v=dl(G),dl(V); ka2=kap*kap*V*V; aa=ip(a,a)*iV; cc=c*c/(G*G*V*V)
    eT=[d(G*V*V*V*kap,k)-mut*c*a[k-1] for k in (1,2)]; eZ=divB(G/V,a)+c*kap; eA=d(a2,1)-d(a1,2)
    eV=(Lap(V)/V-ip(v,v))+ip((p[0]+v[0],p[1]+v[1]),v)-(ka2*Fr(1,2)+cc*Fr(1,2)-aa); eG=(Lap(G)/G-ip(p,p))+ip((p[0]+v[0],p[1]+v[1]),p)-(-2/G+cc+aa)
    RB=-(Lap(E)/E-ip(dl(E),dl(E))); eR=RB-(-ip(p,p)*Fr(1,2)-2*ip(p,v)+aa*Fr(1,2)+Fr(3,2)*ka2-2/G+Fr(7,2)*cc)
    # trace-free part of  DDV/V+DDG/G-dlnG^2/2+(3/2)a a/V^2  on (B,h):  S1=(11)-(22), S2=2*(12), times 1/E
    e=dl(E); H=lambda F:((d(d(F,1),1)-d(d(F,2),2)-(e[0]*d(F,1)-e[1]*d(F,2)))/F, (2*d(d(F,2),1)-(e[1]*d(F,1)+e[0]*d(F,2)))/F)
    HV,HG=H(V),H(G); S1=(HV[0]+HG[0]-(p[0]*p[0]-p[1]*p[1])*Fr(1,2)+Fr(3,2)*(a1*a1-a2*a2)*iV)*iE; S2=(HV[1]+HG[1]-p[0]*p[1]+3*a1*a2*iV)*iE
    w=W; E00=D[0][0]*iV; E11=D[1][1]*iE; E22=(D[2][2]-2*w*D[0][2]+w*w*D[0][0])*iE; E12=(D[1][2]-w*D[0][1])*iE; E01=D[0][1]; E02=D[0][2]-w*D[0][0]; h=Fr(1,2)/(G*V)
    R={'d(Gam b)_XY - (8.4)':curl(1,2)-E*eZ, 'd(Gam b)_tX':curl(0,1),'d(Gam b)_tY':curl(0,2),'div b - (da=0)':div(b)+eA/det, '(1.5) - (8.6)':(lapG-(-2+G*bb))/G-eG,'Ric00 + (8.5)':E00+eV,
       'Ric0X - (8.3)':E01-h*eT[1],'Ric0Y + (8.3)':E02+h*eT[0],'trace - (8.7)':E11+E22-(eR-eV-eG),'RicXX-RicYY + S':E11-E22+S1,'2RicXY + S':2*E12+S2}
    return {k:r.v() for k,r in R.items()}
def part_b():
    out={}; S=lambda e: sp.simplify(sp.expand(e)); V,G,c,k,aa,al,vv,pp,pv,be,R=sp.symbols('V G c kappa aa alpha vv pp pv beta R')
    # Section 8.4: (1/V) div_B(al (Gam/V) a), al=Gam V^3 kap, d al=3c a, div_B((Gam/V)a)=-c kap;   aa=|a|^2
    A=(1/V)*(3*c*aa*G/V+(G*V**3*k)*(-c*k)); out['8.4: div(al Gam V^-2 a)-c[3Gam|a|^2/V^2-Gam V^2 kap^2]']=S(A-c*(3*G*aa/V**2-G*V**2*k**2))
    I=G*(k**2*V**2/2+c**2/(2*G**2*V**2)-aa/V**2); out['8.4: I=(1/6)Gam kap^2V^2+c^2/(2Gam V^2) - (1/3)(3Gam|a|^2/V^2-Gam V^2kap^2)']=S(I-(G*k**2*V**2/6+c**2/(2*G*V**2))+sp.Rational(1,3)*(3*G*aa/V**2-G*V**2*k**2))
    # Section 8.5: R_B with c=0;  Lv=Lap v, Lp=Lap phi from (8.5),(8.6)
    Lv=k**2*V**2/2-aa/V**2-pv-vv; Lp=-2/G+aa/V**2-pp-pv; RB=-pp/2-2*pv+aa/(2*V**2)+sp.Rational(3,2)*k**2*V**2-2/G; out['8.5: R_B-[Lap(phi+v)+|dphi|^2/2+|dv|^2+|a|^2/(2V^2)+kap^2V^2]']=S(RB-(Lp+Lv+pp/2+vv+aa/(2*V**2)+k**2*V**2))
    # Section 8.6: Xi.  L(F)=div(Gam grad F)/Gam for F(V,be): L(V)=(|dV|^2-|dbe|^2)/V, L(be)=2<dV,dbe>/V
    VV,VB,BB=sp.symbols('VV VB BB'); LF=lambda F: sp.diff(F,V)*(VV-BB)/V+sp.diff(F,be)*2*VB/V+sp.diff(F,V,2)*VV+2*sp.diff(F,V,be)*VB+sp.diff(F,be,2)*BB
    n2=lambda F,H: sp.diff(F,V)*sp.diff(H,V)*VV+(sp.diff(F,V)*sp.diff(H,be)+sp.diff(F,be)*sp.diff(H,V))*VB+sp.diff(F,be)*sp.diff(H,be)*BB
    for s in (1,-1):
        N=V**2+(be+s*R)**2; Vs,bs=V/N,-(be+s*R)/N; out['8.6: L(ln V_%+d)+|d be_%+d|^2/V_%+d^2'%(s,s,s)]=sp.factor(sp.together(LF(sp.log(Vs))+n2(bs,bs)/Vs**2))
    N1=V**2+(be+R)**2; out['8.6: 2R N1 (be_+ + 1/(2R)) - (V^2+be^2-R^2)']=S(sp.factor(sp.together(-(be+R)/N1+1/(2*R)))*2*R*N1-(V**2+be**2-R**2))
    return out
# ---------- (c) jets in (th,chi): Gam:G,G1,G2 ; X:X,X1,X2,X11,X12 ; second derivatives of Gam and X22 from the equations
s,cc,R,G,G1,G2,X,X1,X2,X11,X12=sp.symbols('s c R G G1 G2 X X1 X2 X11 X12'); g11,g12,g22,x22=sp.symbols('G11 G12 G22 X22')
red=lambda e: sp.rem(sp.expand(e),cc**2+s**2-1,cc)
def fields(sub):
    j={G:(G1,G2),X:(X1,X2),G1:(g11,g12),G2:(g12,g22),X1:(X11,X12),X2:(X12,x22),s:(cc,0),cc:(-s,0)}
    D=lambda F,k: sum((sp.diff(F,y)*w[k] for y,w in j.items() if w[k]!=0),sp.Integer(0)).subs(sub)
    # h=X^-1(dth^2+Gam^-2dchi^2): Hessian of F in the orthonormal frame e1=sqrt(X)d_th, e2=sqrt(X)Gam d_chi
    e=1/X; f=1/(X*G**2); d=lambda F,k: D(F,k)
    def hess(F):
        F1,F2=d(F,0),d(F,1); e1,e2,f1,f2=d(e,0),d(e,1),d(f,0),d(f,1)
        return (d(F1,0)-e1/(2*e)*F1+e2/(2*f)*F2)/e, (d(F2,1)+f1/(2*e)*F1-f2/(2*f)*F2)/f, X*G*(d(F1,1)-e2/(2*e)*F1-f1/(2*f)*F2)
    ip=lambda P,Q: X*(d(P,0)*d(Q,0)+G**2*d(P,1)*d(Q,1)); lap=lambda F: sum(hess(F)[:2]); return D,hess,ip,lap
def solve():
    D,hess,ip,lap=fields({}); V=R*s; hV,hG=hess(V),hess(G); pp,pv=ip(G,G)/G**2,ip(G,V)/(G*V)
    eG=lap(G)/G+pv-(-2/G+X)                                                                       # (8.6): |a|^2/V^2=|dth|^2=X
    S1=(hV[0]-hV[1])/V+(hG[0]-hG[1])/G-X*(G1**2-G**2*G2**2)/(2*G**2)+sp.Rational(3,2)*X            # (8.8), (11)-(22)
    S2=hV[2]/V+hG[2]/G-X*G*G1*G2/(2*G**2)                                                          # (8.8), (12)
    K=(-sp.Rational(1,2)*(lap(sp.log(1/X))))                                                       # Gauss curvature: h=X^-1 h0, h0=dth^2+Gam^-2dchi^2:  K=X K0-(1/2)Lap_h ln(1/X)
    K0=-G*(D(D(1/G,0),0)); eR=2*(K+X*K0)-(-pp/2-2*pv+X/2-2/G)                                      # (8.7)
    eV=lap(V)/V-0+ip(G,V)/(G*V)+X                                                                  # (8.5): (1/V)Lap V+<dphi,dv>=-|a|^2/V^2
    sol=sp.solve([sp.numer(sp.together(q)) for q in (eG,S1,S2)],[g11,g22,g12],dict=True)[0]; solX=sp.solve(sp.numer(sp.together(eR.subs(sol))),x22,dict=True)[0]
    sub={**{k:sp.together(v) for k,v in sol.items()},**{k:sp.together(v) for k,v in solX.items()}}; Z=lambda e: red(sp.numer(sp.together(sp.together(e).subs(sub))))
    out={'(8.5) follows from div(Gam grad th)=0':Z(eV),'residuals of the solved equations':[Z(q) for q in (eG,S1,S2,eR)]}; return sub,Z,out
def part_c(mut=3):
    sub,Z,out=solve(); D,hess,ip,lap=fields(sub); V=R*s; Om=G*V; r=sp.sqrt(Om)
    # metric q=V h: Lap_q=Lap_h/V, |.|_q^2=|.|_h^2/V, Hess_q F=Hess_h F-[dv(.)dF sym-(1/2)<dv,dF>h]
    dsig2=X/(s**2*V)                                                                               # |d sigma|_q^2, d sigma=d th/sin th
    n=lambda F: ip(F,F); hO=hess(Om); lapq=lambda F: lap(F)/V
    def hessq(F): h=hess(F); v1,v2,f1,f2=[sp.sqrt(X)*D(sp.log(V),0),sp.sqrt(X)*G*D(sp.log(V),1),sp.sqrt(X)*D(F,0),sp.sqrt(X)*G*D(F,1)]; m=(v1*f1+v2*f2)/2; return (h[0]-v1*f1+m)/V,(h[1]-v2*f2+m)/V,(h[2]-(v1*f2+v2*f1)/2)/V   # q-orthonormal frame
    out['(8.9)  div_q(r^2 grad sigma) ~ div_h(Gam V grad th/sin th)-..., i.e. Lap_h th+<dphi,dth>']=Z((X*G*(D(1/G,0)))+X*D(sp.log(G),0))
    out['(8.12) 2nd eq.: Lap_q r^2+2']=Z(lapq(Om)+2)
    # Hess r^2 = 2 r Hess r + 2 dr^2 ; (8.12), third equation: 2r Hess r = r Lap r q -(3/2) r^2 (dsigma^2-|dsigma|^2 q/2), r Lap r=-1-|dr|^2
    H=hessq(Om); o1,o2=sp.sqrt(X/V)*D(Om,0),sp.sqrt(X/V)*G*D(Om,1); f=(o1**2+o2**2)/(4*Om); N=Om*dsig2
    out['(8.12) 3rd eq., 11']=Z(H[0]-o1**2/(2*Om)-(-(1+f)-sp.Rational(3,4)*N)); out['(8.12) 3rd eq., 22']=Z(H[1]-o2**2/(2*Om)-(-(1+f)+sp.Rational(3,4)*N)); out['(8.12) 3rd eq., 12']=Z(H[2]-o1*o2/(2*Om))
    Kq=(( -lap(sp.log(1/X))/2+X*(-G*D(D(1/G,0),0)))-lap(sp.log(V))/2)/V; out['(8.12) 4th eq., K_q']=Z(Kq-(-(1+f)/Om+sp.Rational(3,4)*dsig2))
    nu=R**2*G**2*X/(4*G*V**2+ip(Om,Om)); out['(8.13) nu=N/(4(1+f))']=Z(nu-N/(4*(1+f))); U=sp.log(nu); L=sp.log(Om); lhs=lap(U)+X*(-D(L,0)*D(U,0)+G**2*D(L,1)*D(U,1)); ident=Z(lhs-3/G*(1-nu)*(mut*nu-1))
    out['(8.11) Lap_h ln nu+<drift,d ln nu>-(3/Gam)(1-nu)(3nu-1)']=ident if mut==3 else ('nonzero' if ident!=0 else 0)
    out['Hessian formula, Hess_h Om(e2,e2)-V(3nu-1) at dOm=0, as identity: Hess_q Om(e2,e2)-o2^2/(2Om)-(1+f)(3nu-1)']=Z(H[1]-o2**2/(2*Om)-(1+f)*(3*nu-1)); return out
def part_e():      # equations of Section 8.8: phi=ln Gam, P=ln X, R=1
    D,hess,ip,lap=fields({}); V=s; f=sp.log(G); P=sp.log(X); ct=cc/s; f1,f2,P1,P2=D(f,0),D(f,1),D(P,0),D(P,1); f11,f12,f22,P11,P22=D(f1,0),D(f1,1),D(f2,1),D(P1,0),D(P2,1); q=sp.Rational; Z=lambda e: red(sp.numer(sp.together(e)))
    e16=f11+ct*f1+G**2*(f22+2*f2**2)-1+2/(G*X); e17=P11-ct*P1+G**2*(P22+2*f2*P2)-3*f1**2-2*f1*P1
    C11=f11+P1*f1/2+q(3,4)*f1**2+ct*f1+ct*P1/2-q(1,4)+G**2*f2**2/4-G**2*f2*P2/2+1/(G*X); C12=f12+q(3,2)*f1*f2+(P1*f2+P2*f1)/2+ct*P2/2
    hV,hG=hess(V),hess(G); pp,pv=ip(G,G)/G**2,ip(G,V)/(G*V); eG=lap(G)/G+pv-(-2/G+X); S1=(hV[0]-hV[1])/V+(hG[0]-hG[1])/G-X*(G1**2-G**2*G2**2)/(2*G**2)+q(3,2)*X; S2=hV[2]/V+hG[2]/G-X*G*G1*G2/(2*G**2)
    eR=2*(-lap(sp.log(1/X))/2+X*(-G*D(D(1/G,0),0)))-(-pp/2-2*pv+X/2-2/G)
    return {'(8.6)=X*(8.16)':Z(eG-X*e16),'(8.8)_12=X Gam C12':Z(S2-X*G*C12),'(8.8)_11-22 = X(2 C11-(8.16))':Z(S1-X*(2*C11-e16)),'(8.7) = X((8.17)+2 C11)':Z(eR-X*(e17+2*C11))}
def part_d():
    u=sp.Symbol('u'); v,th,psi,ch=sp.symbols('v theta psi chi'); c0=sp.cos(th); Gm=sp.Rational(27,2)*(1+c0)/(2+c0)**2; Xm=sp.Rational(2,81)*(2+c0)**4/(1+c0); x=(th,psi,ch); V=sp.sin(th)
    g=sp.diag(1/Xm,V**2,1/(Xm*Gm**2)); gi=g.inv(); C=[[[sum(gi[i,l]*(sp.diff(g[l,j],x[k])+sp.diff(g[l,k],x[j])-sp.diff(g[j,k],x[l])) for l in range(3))/2 for k in range(3)] for j in range(3)] for i in range(3)]
    b=[0,0,1/Gm]; bb=gi[2,2]*b[2]**2; dG=[sp.diff(Gm,y) for y in x]; hs=lambda i,j: sp.diff(Gm,x[i],x[j])-sum(C[l][i][j]*dG[l] for l in range(3)); out={}
    Z=lambda e: sp.simplify(sp.together(sp.expand_trig(sp.together(e)).subs(sp.sin(th)**2,1-c0**2)))
    for i in range(3):
        for j in range(i,3):
            Ric=sum(sp.diff(C[l][i][j],x[l])-sp.diff(C[l][i][l],x[j])+sum(C[l][l][m]*C[m][i][j]-C[l][j][m]*C[m][i][l] for m in range(3)) for l in range(3)); out['(1.6)_%d%d'%(i,j)]=Z(Ric-hs(i,j)/Gm+dG[i]*dG[j]/(2*Gm**2)-bb*g[i,j]+sp.Rational(3,2)*b[i]*b[j])
    sq=1/(Xm*Gm)*V; out['(1.5)']=Z(sp.diff(sq*Xm*dG[0],th)/sq+2-Gm*bb); nu=Gm**2*Xm/(4*Gm*V**2+Xm*sp.diff(Gm*V,th)**2); nu=sp.factor(sp.simplify(nu.subs(sp.sin(th)**2,1-c0**2))); out['nu']=nu
    Om=Gm*V; L1=lambda F: sp.diff(sq/V*Xm*sp.diff(F,th),th)/(sq/V)                                      # Laplacian of h on functions of theta: density 1/(X Gam)
    out['(8.11) on this solution']=Z(L1(sp.log(nu))-Xm*sp.diff(sp.log(Om),th)*sp.diff(sp.log(nu),th)-3/Gm*(1-nu)*(3*nu-1)); return out
if __name__=='__main__':
    P=sys.argv[1:] or ['r','a','b','c','d','e']; bad=0
    for q in P:
        if q=='r':
            for seed in range(1,7): r=reduction(seed); print('(r) seed',seed,'nonzero residuals:',[k for k,v in r.items() if v!=0]); bad+=any(v!=0 for v in r.values())
            r=reduction(1,Fr(14,5)); print('(r) control 3 -> 14/5 in (8.3): nonzero:',[k for k,v in r.items() if v!=0])
        elif q=='a':
            r=reduction(None); [print('(a)',k,':','0' if v==0 else 'NOT 0') for k,v in r.items()]; bad+=any(not v==0 for v in r.values())
        else:
            r={'b':part_b,'c':part_c,'d':part_d,'e':part_e}[q](); [print('(%s)'%q,k,':',v) for k,v in r.items()]
            bad+=any(v not in (0,[0,0,0,0]) for k,v in r.items() if k!='nu')
            if q=='c': print('(c) control 3nu-1 -> 2nu-1:',part_c(2)['(8.11) Lap_h ln nu+<drift,d ln nu>-(3/Gam)(1-nu)(3nu-1)'])
        print('   [%.0fs]'%(time.time()-t0))
    print('ALL ZERO' if not bad else 'FAILED: %d'%bad); sys.exit(1 if bad else 0)
