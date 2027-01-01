#!/usr/bin/env python3
"""Part H: zero dipole charge. Exact checks for Theorem H (odd modes near the extreme Kerr string, lambda=0).

  thmH_zero_dipole.py red     reduction of the linearised 5D field equations to the reduced systems, pairing, modes for eps=0 (H.4, H.5); about 1/2 minute
  thmH_zero_dipole.py cas     background (H5), (H6); fields (H10), (H22); coefficients (H26); signs; about 5 minutes
  thmH_zero_dipole.py sign    signs of the coefficients for all n (H.7); 5 seconds

Notation of the text -> here: J=n(n+1) -> N, G=1+x^2 -> g; w=1-x^2, P=P_n(x), R=w P_n'(x). Fields are elements A(x) P+B(x) R with A,B rational in x and polynomial in N;
bilinear expressions are A P^2+B P R+C R^2. I_k=int_{-1}^1 P_n^2/g^k dx. Coefficients w_AA, w_AK, w_KK, w_K, w_D of the text -> a, b, c, s, b_D."""
import sympy as sp, sys, time, itertools, random
from sympy.polys.matrices import DomainMatrix
x,N,n,m,e=sp.symbols('x N n m e'); w=1-x**2; g=1+x**2; R_=sp.Rational; H4,Z4=sp.symbols('H4 Z4'); t0=time.time(); ok=True
def rep(name,val):
    global ok; ok=ok and bool(val); print(('  ok    ' if val else '  FAIL  ')+name+'   [%.0fs]'%(time.time()-t0),flush=True)
cl=lambda f: sp.factor(sp.cancel(sp.together(f)))
class E:
    """A P + B R ;  P'=R/w, R'=-N P"""
    def __init__(s,A=0,B=0): s.A=sp.sympify(A); s.B=sp.sympify(B)
    def d(s): return E(sp.diff(s.A,x)-N*s.B,sp.diff(s.B,x)+s.A/w)
    def __add__(s,o): return E(s.A+o.A,s.B+o.B)
    def __mul__(s,c): return E(s.A*c,s.B*c)
    def zero(s,sub={}): return cl(s.A.subs(sub))==0 and cl(s.B.subs(sub))==0
    def __bool__(s): return s.A!=0 or s.B!=0
def ser(f,k=4):
    f=sp.expand(sp.series(f,e,0,k+1).removeO()); return [cl(f.coeff(e,j)) for j in range(k+1)]
# ---------------------------------------------------------------- background through order e^4
ph1=w/g; ph3=2*x**2*(9-x**2)/(9*g**2); et2=(1-3*x**2)/(6*g)+R_(1,3); ze2=R_(2,3)/g-R_(2,3); th4=-(7+x**2)/18; l4=R_(1,9)
BG=dict(Ga=g*sp.exp(e**2*et2+e**4*H4),F=sp.exp(e**2*ze2+e**4*Z4)/4,Q=w*(1+e**4*th4),Ph=e*(ph1+e**2*ph3),l=l4*e**4)
d=lambda f,k=1: sp.diff(f,x,k)
s4=cl(2*l4*g-R_(4,3)*(2*ph1*ph3/g-ph1**2*et2/g)+R_(1,3)*(2*g*d(ph1)*d(ph3)+g*(et2+ze2)*d(ph1)**2))
src0=cl(2*l4*g+4*w/g**2*(th4+(2*et2+ze2)**2/2)+R_(8,3)*(2*ph1*ph3/g-ph1**2*et2/g)+R_(1,3)*(2*g*d(ph1)*d(ph3)+g*(et2+ze2)*d(ph1)**2)-d(w*th4*d(sp.log(g))))
def background():
    print('1. background: (B1)-(B4) with lambda=0 through order e^4; eta4, zeta4 as functions'); H,Z=sp.Function('H')(x),sp.Function('Z')(x)
    b={k:v.subs({H4:H,Z4:Z}) for k,v in BG.items()}; Ga,F,Q,Ph,l=[b[k] for k in ('Ga','F','Q','Ph','l')]
    e1=d(Q,2)+2-6*l*Ga; e2=d(Q*d(sp.log(F)))-2*l*Ga+R_(4,3)*Ph**2/Ga-R_(4,3)*Ga*F*d(Ph)**2
    e3=d(Q*d(sp.log(Ga)))+2-2*l*Ga-Q/(Ga**2*F)-R_(8,3)*Ph**2/Ga-R_(4,3)*Ga*F*d(Ph)**2; e4=d(Ga*F*d(Ph))+Ph/Ga
    o=lambda f,k: sp.simplify(sp.expand(sp.series(f,e,0,k+1).removeO()).coeff(e,k))
    rep('(B1): orders 0,2,4',all(o(e1,k)==0 for k in (0,2,4))); rep('(B4): orders 1,3',all(o(e4,k)==0 for k in (1,3)))
    rep('(B2): orders 0,2; order 4: (w zeta4\')\'=s4',all(o(e2,k)==0 for k in (0,2)) and sp.simplify(o(e2,4)-(d(w*d(Z))-s4))==0)
    rep('(B3): orders 0,2; order 4: (w eta4\')\'+8w/g^2 eta4+4w/g^2 zeta4=s4t',all(o(e3,k)==0 for k in (0,2)) and sp.simplify(o(e3,4)-(d(w*d(H))+8*w/g**2*H+4*w/g**2*Z-src0))==0)
    print('      s4 =',s4,'\n      s4t=',src0); rep('int s4 dx=0',sp.simplify(sp.integrate(sp.apart(s4,x),(x,-1,1)))==0)
# ---------------------------------------------------------------- quadratic module
def mul(a,b): return (a.A*b.A,a.A*b.B+a.B*b.A,a.B*b.B)
def qadd(*q): return tuple(sum(z[i] for z in q) for i in range(3))
qsc=lambda q,c: tuple(z*c for z in q)
clq=lambda q: tuple(cl(z) for z in q)
def Dq(q): A,B,C=q; return (d(A)-N*B,d(B)+2*A/w-2*N*C,d(C)+B/w)          # derivative of A P^2+B P R+C R^2
LAP=lambda q: Dq(tuple(w*z for z in Dq(q)))
OPH=lambda q: qadd(LAP(q),qsc(q,8*w/g**2))
K_=sp.QQ.frac_field(N)
def linsolve(eqs,un):
    rows=[]
    for q in eqs:
        q=sp.expand(q)
        if q==0: continue
        c=[q.coeff(u) for u in un]; r=sp.expand(q-sum(a*b for a,b in zip(c,un))); rows.append([K_.from_sympy(sp.cancel(z)) for z in c]+[K_.from_sympy(sp.cancel(-r))])
    M=DomainMatrix(rows,(len(rows),len(un)+1),K_); rr,piv=M.rref()
    if len(un) in piv: return None
    rp=rr.to_list(); sol={u:sp.Integer(0) for u in un}
    for i,pv in enumerate(piv): sol[un[pv]]=sp.factor(K_.to_sympy(rp[i][len(un)]))
    return sol
def ncoef(f): num=sp.numer(sp.together(f)); return sp.Poly(sp.expand(num),x).coeffs() if num!=0 else []
def ansatz(den,pol,odd):
    un=[]; q=[]
    for i,p in enumerate((odd,1-odd,odd)):
        dg=pol+2*den+2*i; cs=[sp.Symbol('q%d_%d'%(i,j)) for j in range(p,dg+1,2)]; un+=cs; q.append(sum(c*x**j for c,j in zip(cs,range(p,dg+1,2)))/(g**den*w**i))
    return tuple(q),un
def solve_op(op,rhs,sizes=((1,2),(2,2),(3,2),(4,2))):
    """even solution y in the quadratic module of op(y)=rhs"""
    for den,pol in sizes:
        y,un=ansatz(den,pol,0); sol=linsolve(sum((ncoef(a-b) for a,b in zip(op(y),rhs)),[]),un)
        if sol is not None: y=tuple(sp.factor(z.subs(sol)) for z in y); assert all(cl(a-b)==0 for a,b in zip(op(y),rhs)); return y
    raise ValueError
def polevalue(q):
    """limit of A P^2+B P R+C R^2 for x->1; P=1-(N/2)dl+N(N-2)/16 dl^2-..., dl=1-x"""
    dl=sp.Symbol('dl'); P=1-N/2*dl+N*(N-2)/16*dl**2-N*(N-2)*(N-6)/288*dl**3; R=dl*(2-dl)*(N/2-N*(N-2)/8*dl+N*(N-2)*(N-6)/96*dl**2)
    v=sp.series(sp.together(sum(z.subs(x,1-dl)*f for z,f in zip(q,(P*P,P*R,R*R)))),dl,0,1).removeO(); v=sp.expand(v); assert all(sp.simplify(v.coeff(dl,-k))==0 for k in range(1,5)); return sp.factor(v.coeff(dl,0))
def canonical(q,sizes=((1,2),(2,2),(3,2),(3,6),(4,6),(5,6),(6,6))):
    """c0..c3 with int q dx = c0 I0+c1 I1+c2 I2+c3 I3; certificate q=(c0+c1/g+c2/g^2+c3/g^3)P^2+dY/dx, Y odd, Y(+-1)=0"""
    c=sp.symbols('c0:4'); can=sum(c[k]/g**k for k in range(4))
    for den,pol in sizes:
        Y,un=ansatz(den,pol,1); L=Dq(Y); sol=linsolve(ncoef(L[0]-q[0]+can)+ncoef(L[1]-q[1])+ncoef(L[2]-q[2]),un+list(c))
        if sol is not None:
            Y=tuple(sp.factor(z.subs(sol)) for z in Y); cc=[sol[k] for k in c]; assert all(cl(a-b)==0 for a,b in zip(qadd(Dq(Y),(can.subs(sol),0,0)),q)); assert polevalue(Y)==0; return cc
    raise ValueError
def total(q):
    """int q with eta4, zeta4 eliminated: q=q0+eta4 H+zeta4 Z;  y_H: (w y')'+8w/g^2 y=H,  y_Z: (w y')'=Z-4w/g^2 y_H;  int(eta4 H+zeta4 Z)=int(y_H s4t+y_Z s4)"""
    q=tuple(sp.expand(z) for z in q); H=clq(tuple(sp.diff(z,H4) for z in q)); Z=clq(tuple(sp.diff(z,Z4) for z in q)); q0=clq(tuple(z.subs({H4:0,Z4:0}) for z in q))
    if any(z!=0 for z in H+Z):
        yH=solve_op(OPH,H); yZ=solve_op(LAP,clq(qadd(Z,qsc(yH,-4*w/g**2)))); polevalue(yH); polevalue(yZ); q0=clq(qadd(q0,qsc(yH,src0),qsc(yZ,s4))); print('      y_H =',yH,'\n      y_Z =',yZ)
    return canonical(q0)
# ---------------------------------------------------------------- bilinear forms as lists (field i, deriv a, field j, deriv b, coefficient series)
def form(terms,X,Y,k):
    out=(sp.Integer(0),)*3
    for (i,a,j,b,c) in terms:
        for p in range(k+1):
            for q in range(k+1-p):
                cc=c[k-p-q]
                if cc==0 or p>=len(X[i]) or q>=len(Y[j]) or not X[i][p] or not Y[j][q]: continue
                u=X[i][p].d() if a else X[i][p]; v=Y[j][q].d() if b else Y[j][q]; out=qadd(out,qsc(mul(u,v),cc))
    return out
def apply(ops,Y,k):
    """order k of a list of linear operators; ops: list of (field j, number of derivatives, coefficient series)"""
    r=E()
    for (j,b,c) in ops:
        for q in range(k+1):
            if c[k-q]==0 or q>=len(Y[j]) or not Y[j][q]: continue
            v=Y[j][q]
            for _ in range(b): v=v.d()
            r=r+v*c[k-q]
    return r
bgsub=lambda f: f.subs({GaF:BG['Ga'],FF:BG['F'],QF:BG['Q'],PhF:BG['Ph'],lS:BG['l']}).doit()
GaF,FF,QF,PhF=[sp.Function(s)(x) for s in ('Ga','F','Q','Ph')]; lS=sp.Symbol('l')
# ---------------------------------------------------------------- even sector: second variation of the 2D action
NM=('p','y','al','be','sg','ch','et','t1','t2')
def even_L2():
    """X: weight n, all fields; Y: weight m=-1-n, ch=t1=t2=0. L2=d^2 L/dk1 dk2 of L=sqrt(h)[2 h^{AB} d_A rho d_B nu-(rho/2) h^{AB} G_{AB}]-sqrt(h) rho e^{2nu} V, powers of r removed"""
    k1,k2=sp.symbols('k1 k2'); f=lambda s: sp.Function(s)(x); X={z:f(z+'X') for z in NM}; Y={z:f(z+'Y') if z not in ('ch','t1','t2') else sp.Integer(0) for z in NM}; my=-1-n
    Ga,F,Q,Ph=GaF,FF,QF,PhF; Xb=Q/(Ga*sp.sqrt(F)); Sb=sp.sqrt(F); ap,bp=d(Ph),-Ph/Ga
    var=lambda U,mm: dict(lX=(mm*U['p'],d(U['p'])),Th=(mm*U['y'],d(U['y'])+4*(bp*U['al']-ap*U['be'])),a=(mm*U['al'],d(U['al'])),b=(mm*U['be'],d(U['be'])),sg=(mm*U['sg'],d(U['sg'])),nu=(mm*U['et'],d(U['et'])))
    A1,A2=var(X,n),var(Y,my); bg=dict(lX=(0,d(sp.log(Xb))),Th=(0,Xb**2/Q),a=(0,ap),b=(0,bp),sg=(0,d(F)/(2*F)),nu=(0,d(Q)/(2*Q)))
    Th12=(2*(X['al']*my*Y['be']-X['be']*my*Y['al']+Y['al']*n*X['be']-Y['be']*n*X['al']),2*(X['al']*d(Y['be'])-X['be']*d(Y['al'])+Y['al']*d(X['be'])-Y['be']*d(X['al'])))
    S=lambda key,i: bg[key][i]+k1*A1[key][i]+k2*A2[key][i]+(k1*k2*Th12[i] if key=='Th' else 0); lnX=k1*X['p']+k2*Y['p']; sig=k1*X['sg']+k2*Y['sg']; ch=k1*X['ch']
    G=lambda i,j: S('lX',i)*S('lX',j)+sp.exp(-2*lnX)/Xb**2*S('Th',i)*S('Th',j)+4*sp.exp(-lnX)/Xb*(Sb*sp.exp(sig)*S('a',i)*S('a',j)+sp.exp(-sig)/Sb*S('b',i)*S('b',j))+3*S('sg',i)*S('sg',j)
    rs,rx=1+(n+1)*ch,d(Q)/(2*Q)*(1+ch)+k1*d(X['ch']); hss,hxx,hsx=1-k1*X['t1'],Q*(1+k1*X['t1']),-k1*Q*X['t2']
    L=2*(hss*rs*S('nu',0)+hxx*rx*S('nu',1)+hsx*(rs*S('nu',1)+rx*S('nu',0)))-R_(1,2)*(1+ch)*(hss*G(0,0)+hxx*G(1,1)+2*hsx*G(0,1))+3*lS*(1+ch)*Ga*sp.exp(2*(k1*X['et']+k2*Y['et'])-lnX-sig)
    return sp.expand(sp.diff(L,k1,k2).subs({k1:0,k2:0})),X,Y
# ---------------------------------------------------------------- reduction: linearised 5D equations on the near-horizon geometry in the form (H4)
def reduction():
    print('2. reduction of the linearised 5D equations, background functions Gam,F,Q,Phi with (B1)-(B4), lambda=0; symbolic n'); r,k=sp.symbols('r kappa',positive=True); fn=lambda s: sp.Function(s)(x); Ga,F,Q,Ph=GaF,FF,QF,PhF; rn=r**n; rg=range(5)
    p0=Q/(Ga*F); co=[sp.Symbol('T'),sp.Symbol('PH'),r,x,sp.Symbol('Z')]                    # coordinates t,phi,r,x,phi2
    g0=sp.zeros(5); g0[0,0]=-Ga*r**2+p0*r**2; g0[0,1]=g0[1,0]=p0*r; g0[1,1]=p0; g0[2,2]=Ga/r**2; g0[3,3]=Ga/Q; g0[4,4]=F
    gi0=sp.zeros(5); gi0[0,0]=-1/(Ga*r**2); gi0[0,1]=gi0[1,0]=1/(Ga*r); gi0[1,1]=1/p0-1/Ga; gi0[2,2]=r**2/Ga; gi0[3,3]=Q/Ga; gi0[4,4]=1/F; assert sp.simplify(g0*gi0-sp.eye(5))==sp.zeros(5)
    dF=lambda A: sp.Matrix(5,5,lambda i,j: sp.diff(A[j],co[i])-sp.diff(A[i],co[j])); F0=dF([r*Ph,Ph]+[sp.Integer(0)]*3)
    G0=[[[sum(gi0[i,q]*(sp.diff(g0[q,j],co[s])+sp.diff(g0[q,s],co[j])-sp.diff(g0[j,s],co[q])) for q in rg)/2 for s in rg] for j in rg] for i in rg]
    F2=sum(gi0[a,b]*gi0[c,q]*F0[a,c]*F0[b,q] for a in rg for b in rg for c in rg for q in rg)
    def lin(h,a):
        """linearisation of E_ij=R_ij+l g_ij-2(F_ik F_j^k-g_ij F^2/6) and of M^i=d_m( sqrt(-g) F^{mi} ) for (h_ij,a_i)"""
        gi1=(-gi0*h*gi0).applyfunc(sp.expand); F1=dF([sp.sympify(z) for z in a]); tr=sum(gi0[i,j]*h[i,j] for i in rg for j in rg)/2
        G1=[[[sum(gi0[i,q]*(sp.diff(h[q,j],co[s])+sp.diff(h[q,s],co[j])-sp.diff(h[j,s],co[q]))+gi1[i,q]*(sp.diff(g0[q,j],co[s])+sp.diff(g0[q,s],co[j])-sp.diff(g0[j,s],co[q])) for q in rg)/2 for s in rg] for j in rg] for i in rg]
        F21=2*sum(gi0[a_,b]*gi0[c,q]*F0[a_,c]*F1[b,q]+gi1[a_,b]*gi0[c,q]*F0[a_,c]*F0[b,q] for a_ in rg for b in rg for c in rg for q in rg)
        def E_(i,j):
            ric=sum(sp.diff(G1[q][i][j],co[q])+sp.diff(sp.log(Ga),co[q])*G1[q][i][j]+sp.diff(tr,co[q])*G0[q][i][j] for q in rg)-sp.diff(tr,co[i],co[j])-sum(G1[q][i][s]*G0[s][j][q]+G0[q][i][s]*G1[s][j][q] for q in rg for s in rg)
            FF=sum(gi0[a_,b]*(F1[i,a_]*F0[j,b]+F0[i,a_]*F1[j,b])+gi1[a_,b]*F0[i,a_]*F0[j,b] for a_ in rg for b in rg); return ric+lS*h[i,j]-2*(FF-(h[i,j]*F2+g0[i,j]*F21)/6)
        def M_(i): Fu=gi0*F1*gi0.T+gi1*F0*gi0.T+gi0*F0*gi1.T+tr*(gi0*F0*gi0.T); return sum(sp.diff(Ga*Fu[s,i],co[s]) for s in (2,3))
        return E_,M_
    Nn=R_(4,3)*Ph**2/Ga-R_(4,3)*Ga*F*d(Ph)**2; Rr=-2+2*lS*Ga+Q/(Ga**2*F)+R_(8,3)*Ph**2/Ga+R_(4,3)*Ga*F*d(Ph)**2
    bgr={d(Q,2):-2+6*lS*Ga,d(F,2):(2*lS*Ga-Nn-d(Q)*d(F)/F)*F/Q+d(F)**2/F,d(Ga,2):(Rr-d(Q)*d(Ga)/Ga)*Ga/Q+d(Ga)**2/Ga,d(Ph,2):(-Ph/Ga-d(Ga*F)*d(Ph))/(Ga*F)}
    def z(e_):
        e_=sp.expand(e_)
        for q in (Q,F,Ga,Ph):
            if e_.has(d(q,3)): e_=sp.expand(e_.subs(d(q,3),d(bgr[d(q,2)])))
        return sp.simplify(sp.expand(sp.expand(e_.subs(bgr)).subs(bgr)))
    # (a) p2=-1, g_{2 phi}=F r^n u, g_{2t}=F r^(n+1) v, A_2=r^n a
    u,v,al,W=[fn(s) for s in ('u','v','a','W')]; h=sp.zeros(5); h[0,4]=h[4,0]=F*r*rn*v; h[1,4]=h[4,1]=F*rn*u; E_,M_=lin(h,[0,0,0,0,rn*al])
    Wd=-F*Q/(n*Ga)*(d(v)-d(u)); rep('p2=-1: with W:=-(F Q/(n Gam))(v\'-u\'):  E_t2-r E_phi2=-(n/2) r^(n+1) { (F/Gam)[(n+1)v-n u+4a Phi/F]-W\' }',z((E_(0,4)-r*E_(1,4))/(r*rn)+R_(1,2)*n*(F/Ga*((n+1)*v-n*u+4*al*Ph/F)-d(Wd)))==0)
    v1=d(u)-n*Ga*W/(F*Q); v0=(Ga*d(W)/F+n*u-4*al*Ph/F)/(n+1); dual=lambda e_: sp.expand(sp.expand(e_).subs(d(v,2),d(v1))).subs(d(v),v1).subs(v,v0); rd=lambda e_: z(dual(e_))
    K1=n*(n+1)*Ga*W/(F*Q)+d(Ga*d(W)/F)-4*d(al*Ph/F)-d(u); K2=n*(n+1)*Ga*F**2*u/Q+d(Ga*F**2*d(u))+4*d(Ga*F*al*d(Ph))+d(W); AA=d(Q*d(al)/F)+n*(n+1)*al/F+Ph*d(W)/F-4*al*Ph**2/(Ga*F)-Ga*F*d(Ph)*d(u)
    e1=rd(E_(1,4)/rn); rep('p2=-1: with (H7): E_phi2=-r^n Q/(2 Gam^2 F) x (2nd eq. of (H8)), E_t2=r E_phi2, Maxwell_2=r^n x (3rd eq. of (H8)), other components zero',z(e1+Q/(2*Ga**2*F)*K2)==0 and sp.simplify(rd(E_(0,4)/(r*rn))-e1)==0 and z(rd(M_(4)/rn)-AA)==0 and all(z(E_(i,j))==0 for i in rg for j in range(i,4)) and all(z(M_(i))==0 for i in range(4)))
    rep('p2=-1: compatibility of (H7) is the 1st eq. of (H8)',z((n+1)*(d(v0)-v1)-K1)==0)
    # (b) p2=-1, h_{2r}=r^(n-1) F Hr, h_{2x}=r^n F Hx
    Hr,Hx=fn('Hr'),fn('Hx'); h=sp.zeros(5); h[2,4]=h[4,2]=F*rn/r*Hr; h[3,4]=h[4,3]=F*rn*Hx; E_,M_=lin(h,[0]*5)
    rep('p2=-1: E_2x=-(n+1)/2 r^n (F/Gam)(n Hx-Hr\')',z(E_(3,4)/rn+R_(1,2)*(n+1)*F/Ga*(n*Hx-d(Hr)))==0)
    # (c) p2=+1, odd under (t,phi,A)->-(t,phi,A), Phi=0: h_{iA}=g_ij V^j_A
    Tr,Tx,Pr,Px,ar,ax=[fn(s) for s in ('Tr','Tx','Pr','Px','ar','ax')]; wt,wp=[rn/r**2*Tr,rn/r*Tx],[rn/r*Pr,rn*Px]; h=sp.zeros(5)
    for A,q in ((0,2),(1,3)):
        for i in (0,1): h[i,q]=h[q,i]=sp.expand(g0[i,0]*wt[A]+g0[i,1]*wp[A])
    E_,M_=lin(h,[0,0,rn/r*ar,rn*ax,0]); no=lambda e_: sp.expand(e_).subs(Ph,0).doit(); zz=lambda e_: sp.simplify(sp.expand(no(e_).subs({q:c.subs(Ph,0).doit() for q,c in bgr.items()}))); ft,fp=(n-1)*Tx-d(Tr),n*Px-d(Pr)
    rep('p2=+1, h_iA, A_A at Phi=0: E_phi x, E_t x, Maxwell_x are combinations of f^t+f^phi, f^t, n a_x-a_r\'',zz(E_(1,3)/rn+(n+1)*p0/(2*Ga)*(ft+fp))==0 and zz(E_(0,3)/(r*rn)+(n+2)/(2*Ga)*(p0*(ft+fp)-Ga*ft))==0 and zz(M_(3)/rn-(n+1)*Q/Ga*(n*ax-d(ar)))==0)
    # (d) p2=+1: all fields p,y,al,be,s,psi,eta,t1,t2
    U=[fn(s) for s in NM]; p,y,al,be,s_,ps,et,t1,t2=U; v,zt=fn('v'),fn('zt'); Xb,Sb=Q/(Ga*sp.sqrt(F)),sp.sqrt(F); XS=Q/Ga; h=sp.zeros(5); h[4,4]=2*F*rn*s_
    h[1,1]=p0*(p-s_)*rn; h[0,1]=h[1,0]=p0*rn*r*(p-s_+v); h[0,0]=p0*rn*r**2*(p-s_+2*v)-Ga*r**2*rn*(2*ps-p-s_); h[2,2]=rn*(2*et+t1-p-s_)*Q/r**2/XS; h[3,3]=rn*(2*et-t1-p-s_)/XS; h[2,3]=h[3,2]=rn*t2*Q/r/XS; av=[r*rn*zt,rn*al,0,0,0]
    E_,M_=lin(h,av); yd,bd=-Q**2/(n*Ga**2*F)*(d(v)-t2),Q/(n*Ga)*(d(zt)-d(al)-v*d(Ph)-Ph*t2); q1=(n+1)*v-(Ga*F*(Ga*d(yd)-4*Ga*d(Ph)*bd-4*Ph*al)+Q*(ps-2*p+t1))/Q; q2=(n+1)*zt-(n*al-Ga*d(bd)-Ph*(p+s_-ps-t1))
    rep('p2=+1: with y, be defined by (H14): E_tphi-r E_phiphi=-(n Q/(2F Gam^2)) r^(n+1) x (1st eq. of (H15)), Maxwell_t=-(n/Gam) r^(n-1) x (2nd eq. of (H15))',z((E_(0,1)-r*E_(1,1))/(r*rn)+n*Q/(2*F*Ga**2)*q1)==0 and z(M_(0)*r/rn+n/Ga*q2)==0)
    def star(vv,hh): dt=hh.det(); hi=sp.Matrix([[hh[1,1],-hh[0,1]],[-hh[0,1],hh[0,0]]])/dt; s=sp.sqrt(dt); w_=hi*sp.Matrix(vv); return [-s*w_[1],s*w_[0]]
    hh=sp.Matrix([[Q/r**2*(1+k*rn*(2*et+t1)),k*rn*t2*Q/r],[k*rn*t2*Q/r,1+k*rn*(2*et-t1)]]); S_,X_,rh=Sb*(1+k*rn*s_),Xb*(1+k*rn*p),sp.sqrt(Q)*r*(1+k*rn*ps); fo=lambda q: sp.simplify(sp.diff(q,k).subs(k,0)); zo=lambda q: sp.simplify(q.subs(k,0))
    r1=[rh/(S_*X_)*q for q in star([k*sp.diff(rn*be,r),-Ph/Ga+k*rn*d(be)],hh)]; r2=[-rh/X_**2*q for q in star([k*n*rn/r*y,Xb**2/Q+k*rn*(d(y)+4*(-Ph/Ga*al-d(Ph)*be))],hh)]; rep('p2=+1: dualities (definition of the potentials) on the background',[zo(q) for q in r1+r2]==[Ph,0,1,0])
    e1=[fo(q) for q in r1]; e2=[fo(q) for q in r2]; v0=sp.simplify(e2[0]/((n+1)*rn)); v1=sp.simplify(e2[1]/(r*rn)); z0=sp.simplify((e1[0]+n*rn*al)/((n+1)*rn)); z1=sp.expand(sp.simplify(e1[1]/(r*rn))+v*d(Ph)+d(al))
    def dual(e_): e_=sp.expand(sp.expand(e_).subs(d(zt,2),d(z1)).subs(d(v,2),d(v1))); return sp.expand(e_.subs(d(zt),z1).subs(d(v),v1)).subs(zt,z0).subs(v,v0)
    rep('p2=+1: linearised dualities = (H14), (H15)',sp.simplify(sp.expand(v0*(n+1)-(Ga*F*(Ga*d(y)-4*Ga*d(Ph)*be-4*Ph*al)+Q*(ps-2*p+t1))/Q))==0 and sp.simplify(sp.expand(z0*(n+1)-(n*al-Ga*d(be)-Ph*(p+s_-ps-t1))))==0 and sp.simplify(v1+n*Ga**2*F*y/Q**2-t2)==0 and sp.simplify(z1-(n*Ga*be/Q+d(al)+v*d(Ph)+Ph*t2))==0)
    rd=lambda e_: z(dual(e_)); L2,X,Y=even_L2(); EL=lambda q: sp.expand(sp.diff(L2,q)-d(sp.diff(L2,d(q)))); toX={X[a_]:b for a_,b in zip(NM,U)}; Eq={s:sp.expand(EL(Y[s]).subs(toX).doit()) for s in ('p','y','al','be','sg','et')}; c=XS/Q; E_,M_=lin(h,av)
    e11=rd(E_(1,1)/rn); e44=rd(E_(4,4)/rn); e01=rd(E_(0,1)/(r*rn)); e00=rd(E_(0,0)/(r**2*rn))
    rep('p2=+1, (H18): E_phiphi=g_phiphi/Gam (-E_p/2+E_s/6), E_22=-F/Gam E_s/3, E_tphi=r E_phiphi, E_tt-2r E_tphi+r^2 E_phiphi=-r^2(E_p/2+E_s/6+E_eta/2)',z(e11-p0*c*(-Eq['p']/2+Eq['sg']/6))==0 and z(e44+F*c*Eq['sg']/3)==0 and sp.simplify(e01-e11)==0 and z((e00-2*e01+e11)/(-Ga)-c*(Eq['p']/2+Eq['sg']/6+Eq['et']/2))==0)
    rep('p2=+1: Maxwell_t=0, Maxwell_phi=E_al/4; integrability of g_tphi: E_y=0, of A_t: E_be=0',sp.simplify(rd(M_(0)*r/rn))==0 and z(rd(M_(1)/rn)-Eq['al']/4)==0 and z((n+1)*(d(v0)-v1)-Eq['y'])==0 and z((n+1)*dual(d(z0)-z1)+Eq['be']/4)==0)
    no={ps:0,t1:0,t2:0}; ns=lambda q: sp.sympify(q).subs(no).doit(); z0,z1,v0,v1=[ns(q) for q in (z0,z1,v0,v1)]; E_,M_=lin(h.applyfunc(ns),[ns(q) for q in av]); toY={Y[s]:q for s,q in zip(NM,U) if s not in ('ch','t1','t2')}; Cq={s:sp.expand(EL(X[s]).subs(toY).doit().subs(n,-1-n)) for s in ('t1','t2')}
    rep('p2=+1, psi=t1=t2=0: Q E_xx-r^2 E_rr=E_t1, E_rx=-E_t2/(2Q r)',z(rd(E_(3,3)*Q/rn)-rd(E_(2,2)*r**2/rn)-Cq['t1'])==0 and z(rd(E_(2,3)*r/rn)+Cq['t2']/(2*Q))==0)
    a_,b_=[{s:D_[s] for s in ('p','y','al','be','sg','et')} for D_ in (X,Y)]; TT=lambda D_: d(D_['y'])-4*(Ph*D_['al']/Ga+d(Ph)*D_['be']); NN_=n*(n+1); sy=lambda f_: f_(a_,b_)+f_(b_,a_)
    ex=NN_*a_['p']*b_['p']-Q*d(a_['p'])*d(b_['p'])+3*(NN_*a_['sg']*b_['sg']-Q*d(a_['sg'])*d(b_['sg']))+Ga**2*F/Q**2*(NN_*a_['y']*b_['y']-Q*TT(a_)*TT(b_))-2*Q/(Ga**2*F)*a_['p']*b_['p']+2*sy(lambda c1,c2: c1['p']*TT(c2))-2*sy(lambda c1,c2: c1['al']*d(c2['be'])-c1['be']*d(c2['al'])) \
      +4*Ga*F/Q*(NN_*a_['al']*b_['al']-Q*d(a_['al'])*d(b_['al']))+4*Ga/Q*(NN_*a_['be']*b_['be']-Q*d(a_['be'])*d(b_['be']))-4*Ga*F*d(Ph)*sy(lambda c1,c2: (c1['sg']-c1['p'])*d(c2['al']))-4*Ph*sy(lambda c1,c2: (c1['sg']+c1['p'])*d(c2['be'])) \
      -2*Ga*F*d(Ph)**2*(a_['sg']-a_['p'])*(b_['sg']-b_['p'])-2*Ph**2/Ga*(a_['sg']+a_['p'])*(b_['sg']+b_['p'])+3*lS*Ga*(2*a_['et']-a_['p']-a_['sg'])*(2*b_['et']-b_['p']-b_['sg'])
    rep('p2=+1: L2 for psi=t1=t2=0 is (H16)',sp.simplify(sp.expand(L2.subs({X['ch']:0,X['t1']:0,X['t2']:0}).doit()-ex))==0); m_=-1-n; q=b_; G1=d(sp.log(Ga))+d(F)/(2*F)
    x2=-m_*((q['et']-q['p'])*d(Q)+Q*q['p']*G1-R_(3,2)*Q*q['sg']*d(F)/F-q['y']+4*Ph*q['be']-4*Ga*F*d(Ph)*q['al'])-2*Q*d(q['et'])
    x1=d(Q)*(d(q['et'])-d(q['p']))+Q*d(q['p'])*G1-R_(3,2)*Q*d(F)/F*d(q['sg'])-2*m_*q['et']+Q*q['p']/(Ga**2*F)-TT(q)+4*Ph*d(q['be'])-4*Ga*F*d(Ph)*d(q['al'])+2*Ga*F*d(Ph)**2*(q['p']-q['sg'])+2*Ph**2/Ga*(q['p']+q['sg'])
    x0=x1-2*d(Q*d(q['et']))-2*m_*(m_-1)*q['et']+3*lS*Ga*(2*q['et']-q['p']-q['sg']); rep('p2=+1: E_t1[Y], E_t2[Y], E_psi[Y] are (H17)',sp.simplify(sp.expand(EL(X['t1'])-x1))==0 and sp.simplify(sp.expand(EL(X['t2'])-x2))==0 and z(EL(X['ch'])-x0)==0)
    Lt=ex+X['ch']*x0+X['t1']*x1+X['t2']*x2; EU=lambda L_,q_: sp.diff(L_,q_)-d(sp.diff(L_,d(q_)))+d(sp.diff(L_,d(q_,2)),2); rep('p2=+1: Euler-Lagrange expressions E_j[X] of (H16) = those of the second variation of the 2D action',all(z(EU(Lt,Y[s])-EL(Y[s]))==0 for s in ('p','y','al','be','sg','et')))
    # (e) reduced gauge fields: V=r^(n+1) xi d_r+r^n ze d_x
    xi,ze=fn('xi'),fn('ze'); gf=dict(zip(NM,(ze*d(sp.log(Xb)),ze*Xb**2/Q,ze*d(Ph),-ze*Ph/Ga,ze*d(F)/(2*F),xi+ze*d(Q)/(2*Q),(2*d(ze)+ze*d(Q)/Q+2*n*xi)/4,(ze*d(Q)/Q+2*n*xi-2*d(ze))/2,d(xi)+n*ze/Q)))
    rep('p2=+1: reduced fields of L_V g_N solve E_p,...,E_eta=0',all(z(q.subs(dict(zip(U,[gf[s] for s in NM]))).doit())==0 for q in Eq.values()))
    # (f) boundary terms of the pairing: al,be=O(w), y=O(w^2), Q=w th; all other functions smooth
    th=fn('th'); reg=lambda D_,c_: {D_[s]:(w if s in ('al','be') else w**2 if s=='y' else 1)*fn(s+c_) for s in NM if D_[s]!=0}; B=sum(q*sp.diff(L2,d(q)) for q in Y.values() if q!=0)-sum(q*sp.diff(L2,d(q)) for q in X.values())
    at=lambda e_: sp.cancel(sp.together(sp.expand(e_.subs(reg(X,'1')).subs(reg(Y,'2')).subs(Q,w*th).doit()))); pole=lambda e_: all(sp.simplify(e_.subs(x,x0))==0 for x0 in (1,-1)); L_=(X['ch']+X['t1'])*d(Q)*(Y['et']-Y['p'])
    rep('p2=+1, (H19): int X.E[Y]=boundary terms if E[X]=0; at x=+-1 only (psi_X+t1_X)Q\'(eta_Y-p_Y) remains, and E_t2[Y]=(n+1)Q\'(eta_Y-p_Y) there',pole(at(B-L_)) and pole(at(EL(X['t2'])-(n+1)*d(Q)*(Y['et']-Y['p']))))
    # (g) eps=0
    b0={GaF:g,FF:R_(1,4),QF:w,PhF:sp.Integer(0),lS:sp.Integer(0)}; E0={s:sp.simplify(q.subs(b0).doit()) for s,q in Eq.items()}; hh0=sp.Matrix([[w/r**2*(1+k*rn*(2*et+t1)),k*rn*t2*w/r],[k*rn*t2*w/r,1+k*rn*(2*et-t1)]])
    st=star([sp.diff(sp.sqrt(w)*r*(1+k*rn*ps),q) for q in (r,x)],hh0); rep('eps=0: *d(sqrt(w) r)=d(x r)',[sp.simplify(zo(q)) for q in st]==[x,r]); zz1=fn('z1'); xi0,ze0=w*ps+x*zz1,w*(zz1-x*ps)
    eq=[sp.expand(sp.simplify(fo(st[0])/rn)-(n+1)*zz1),sp.expand(sp.simplify(fo(st[1])/(r*rn))-d(zz1))]; so=sp.solve(eq,[t1,t2],dict=True)[0]; g1=[q.subs({ze:ze0,xi:xi0}).subs(b0).doit() for q in (gf['ch'],gf['t1'],gf['t2'])]
    rep('eps=0: V=r^(n+1)(w psi+x z1)d_r+r^n w(z1-x psi)d_x removes psi,t1,t2 if dz=*d rho',all(sp.simplify(a_-b)==0 for a_,b in zip(g1,(ps,so[t1],so[t2]))))
    no0={ps:0,t1:0,t2:0}; E1={s:sp.simplify(q.subs(no0).doit()) for s,q in E0.items()}; NN=n*(n+1)
    rep('eps=0, (H20): (w p\')\'+N p-8w p/g^2+2y\'=0, (g^2 y\'/(4w))\'+N g^2 y/(4w^2)-2p\'=0; (w s\')\'+N s=0; U=al+2i be: (g U\')\'+N g U/w+2i U\'=0',sp.simplify(E1['p']-(d(w*d(p))+NN*p-8*w*p/g**2+2*d(y)))==0 and sp.simplify(E1['y']-(d(g**2*d(y)/(4*w))+NN*g**2*y/(4*w**2)-2*d(p)))==0 and sp.simplify(E1['sg']/3-(d(w*d(s_))+NN*s_))==0 and all(sp.simplify(q)==0 for q in (E1['al']-d(g*d(al))-NN*g*al/w+4*d(be),E1['be']/4-d(g*d(be))-NN*g*be/w-d(al))))
    pn={p:x*(6-2*x**2)/g,y:8*x**2*(3-x**2)/g**2,n:1}; rep('eps=0, n=1: additional solution p=x(6-2x^2)/g, y=8x^2(3-x^2)/g^2 with y(+-1)=4',all(sp.simplify(E1[s].subs(pn).doit())==0 for s in ('p','y')) and pn[y].subs(x,1)==4)
    dat=[]
    for k_ in ('T1','T2'):
        for c0,c1 in ((1,0),(0,1)): V=EVEN[k_]; ev=lambda q: sp.expand((q.A*c0+q.B*c1).subs(x,0)); dat.append([ev(V[0][0]),ev(V[0][0].d()),ev(V[1][0]),ev(V[1][0].d())])
    dt=sp.factor(sp.Matrix(dat).det()); rep('eps=0: (p,p\',y,y\')(0) of T1,T2 for (P,R)(0)=(1,0),(0,1): %s, determinant %s'%(dat,dt),sp.simplify(dt/(N*(N-2))).is_number)
    CP=lambda c_: sp.simplify(c_); U_=E(0,1/(1+sp.I*x)); r_=(U_.d()*g).d()+U_*(N*g/w)+U_.d()*(2*sp.I); rep('U=w P\'/(1+ix) solves the equation for U',CP(r_.A)==0 and CP(r_.B)==0)
def lin_ops(expr,Y,kmax,sub={}):
    out=[]
    for j,z in enumerate(NM):
        if Y[z]==0: continue
        for b in (2,1,0):
            q=d(Y[z],b) if b else Y[z]; c=expr.coeff(q)
            if c!=0: out.append((j,b,ser(bgsub(c.subs(sub)),kmax))); expr=sp.expand(expr-c*q)
    assert sp.simplify(expr)==0,expr
    return out
def even_terms(L2,X,Y,kmax=4):
    out=[]
    for i,zi in enumerate(NM):
        if zi in ('ch','t1','t2'): continue
        for a in (1,0):
            u=d(X[zi]) if a else X[zi]; cu=sp.expand(L2).coeff(u); 
            if cu==0: continue
            L2=sp.expand(L2-cu*u)
            for j,zj in enumerate(NM):
                if Y[zj]==0: continue
                for b in (1,0):
                    v=d(Y[zj]) if b else Y[zj]; c=cu.coeff(v)
                    if c!=0: out.append((i,a,j,b,ser(bgsub(c),kmax))); cu=sp.expand(cu-c*v)
            assert sp.simplify(cu)==0,(zi,cu)
    return out
P1=E(1,0)
# modes with first- and second-order responses: fields p,y,al,be,sg (series in e)
EVEN={'T1':[[E(-4*x/g),0,E(2*x*(x**2+3)/g**2)],[E(4*w**2/g**2),0,E(-8*w**2/g**3)],[0,E(-4*x*w/g**2)],[0,E(-w**2/g**2)],[0,0,E(-2*x*w/(3*g**2))]],
      'T2':[[E(2*N*w/g,-4*x/g),0,E(-N*w**2/g**2,2*x*(3*x**2+5)/g**2)],[E(8*N*x*w/g**2,-16*x**2/g**2),0,E(-8*N*x*w**2/g**3,-16*w/g**3)],[0,E(2*N*w**2/g**2,-4*x*(x**2+3)/g**2)],[0,E(-2*N*x*w/g**2,-4/g**2)],[0,0,E(-4*N*x**2/(3*g**2),-2*x*(3*x**2+5)/(3*g**2))]],
      'D':[[0,0,E(w/(2*g))],[],[0,E(-w/g)],[],[P1,0,E(-1/(3*g))]],
      'M1':[[0,E(0,-1/g)],[0,E(0,-2*x*w/g**2)],[E(0,1/g),0,E(0,(11*x**2-9)/(6*g**2))],[E(0,-x/(2*g)),0,E(0,4*x/(3*g**2))],[0,E(0,1/(3*g))]],
      'Mi':[[0,E(N*w/(4*g),x/(2*g))],[0,E(N*x*w/g**2,-2/g**2)],[E(0,-x/g),0,E(N*w**2/(4*g**2),x*(x**2+8)/(3*g**2))],[E(0,-1/(2*g)),0,E(-N*x*w/(4*g**2),5/(6*g**2))],[0,E(0,-x/(3*g))]]}
fix=lambda V: [[z if isinstance(z,E) else E() for z in f] for f in V]
EVEN={k:fix(v) for k,v in EVEN.items()}
# odd sector: fields u, W, a
ODD={'K1':fix([[E(0,1/g),0,E(0,(3*x**2-1)/(2*g**2))],[E(0,x/(8*g))],[0,E(0,1/(16*g))]]),
     'Ki':fix([[E(0,-x/g),0,E(0,-(3*x**3-x)/(2*g**2))],[E(0,1/(8*g))],[0,E(0,-x/(16*g))]]),
     'AX':fix([[0,E(-16*ph1)],[],[P1]])}
def odd_terms(kmax=4):
    Ga,F,Q,Ph=GaF,FF,QF,PhF; c=[(1,1,1,1,-Ga/F),(1,0,1,0,N*Ga/(F*Q)),(0,1,0,1,-Ga*F**2),(0,0,0,0,N*Ga*F**2/Q),(1,0,0,1,-1),(0,1,1,0,-1),(2,0,1,1,4*Ph/F),(1,1,2,0,4*Ph/F),(2,0,0,1,-4*Ga*F*d(Ph)),(0,1,2,0,-4*Ga*F*d(Ph)),(2,1,2,1,-4*Q/F),(2,0,2,0,4*N/F-16*Ph**2/(Ga*F))]
    return [t[:4]+(ser(bgsub(sp.sympify(t[4])),kmax),) for t in c]
def ops_from_terms(terms,nf,kmax):
    """E_i[Y] for the form sum c (X_i^(a))(Y_j^(b)): c Y^(b) if a=0, -(c Y^(b))' if a=1"""
    out=[[] for _ in range(nf)]
    for (i,a,j,b,c) in terms:
        c=c[:kmax+1]
        if a==0: out[i].append((j,b,c))
        else: out[i].append((j,b,[-d(z) for z in c])); out[i].append((j,b+1,[-z for z in c]))
    return out
def show(c): return '[%s]'%', '.join(str(z) for z in c)
RES={}
def odd_sector():
    print('4. first sector (p2=-1): fields (H10), coefficients'); T=odd_terms(); ops=ops_from_terms(T,3,3)
    for k in ('K1','Ki'): rep('E[%s]=0 through order e^2'%k,all(apply(o,ODD[k],j).zero() for o in ops for j in range(3)))
    rep('E[AX]=0 through order e',all(apply(o,ODD['AX'],j).zero() for o in ops for j in range(2)))
    f=lambda A,B,k: clq(form(T,ODD[A],ODD[B],k))
    RES['a']=canonical(f('AX','AX',2)); print('   a   =',show(RES['a'])); RES['b']=canonical(f('AX','Ki',3)); print('   b   =',show(RES['b']))
    RES['c']=total(form(T,ODD['Ki'],ODD['Ki'],4)); print('   c   =',show(RES['c']),flush=True); RES['s']=total(form(T,ODD['K1'],ODD['K1'],4)); print('   s   =',show(RES['s']),'  [%.0fs]'%(time.time()-t0),flush=True)
def even_sector():
    print('5. second sector (p2=+1): fields (H22), coefficients'); L2,X,Y=even_L2(); EL=lambda q: sp.expand(sp.diff(L2,q)-d(sp.diff(L2,d(q))))
    rep('L2 contains no derivatives of tau; E_nu[Y]=6 l Gam(2eta-p-sg)',not L2.has(d(X['t1'])) and not L2.has(d(X['t2'])) and sp.simplify(EL(X['et'])-6*lS*GaF*(2*Y['et']-Y['p']-Y['sg']))==0)
    # weights: everything is written for general weight m of Y; n=-1-m, N=m(m+1)
    sub={n:-1-m}; ops={z:lin_ops(EL(X[z]).subs(sub),Y,3) for z in NM if z!='et'}; NN={N:m*(m+1)}
    # eta from the constraints: Q'E_t2 - ... (algebraic elimination of eta')
    def eta(V,k):
        """order k of eta; from E_t1=0, E_t2=0 (order<=3: Q=w)"""
        W=V[:5]+[[],[E()],[],[]]; c1=apply(ops['t1'],W,k); c2=apply(ops['t2'],W,k)       # E_t1 = c1 - 2m eta + Q' eta',  E_t2 = c2 - 2Q eta' (-1)... coefficients read off below
        co1={b:[c[0] for (j,bb,c) in ops['t1'] if j==6 and bb==b][0] for b in (0,1)}; co2={b:[c[0] for (j,bb,c) in ops['t2'] if j==6 and bb==b][0] for b in (0,1)}
        den=co1[0]*co2[1]-co2[0]*co1[1]; r=c1*(-co2[1]/den)+c2*(co1[1]/den); return E(cl(r.A.subs(NN)),cl(r.B.subs(NN)))
    ETA={}
    for k,V in EVEN.items():
        et=[eta(V,j) for j in range(3)]; ETA[k]=et; W=V+[[],et,[],[]]
        a5=all(apply(ops[z],W,j).zero(NN) for z in NM[:5] for j in range(3)); c3=all(apply(ops[z],W,j).zero(NN) for z in ('ch','t1','t2') for j in range(3))
        rep('%-2s: field equations (p,y,al,be,sg) through order e^2; (rho equation, both constraints) with eta through order e^2: '%k,a5 and c3); print('        eta0 = [%s] P + [%s] R'%(cl(et[0].A),cl(et[0].B)))
    T=even_terms(L2.subs({z:0 for z in (X['ch'],X['t1'],X['t2'])}).doit(),X,Y); Tn=[t[:4]+([sp.expand(q.subs(n*n,N-n)) if q!=0 else q for q in t[4]],) for t in T]
    def full(k,mm): return EVEN[k]+[[],[E(sp.sympify(z.A).subs(m,mm),sp.sympify(z.B).subs(m,mm)) for z in ETA[k]],[],[]]
    toN=lambda q: tuple(cl(sp.together(z).subs(n,(sp.sqrt(4*N+1)-1)/2)) for z in q)
    def frm(A,B,k):
        q=form(T,full(A,n),full(B,-1-n),k); return q
    RED={}
    def red(q):         # rational in n -> polynomial in N: all entries depend on n only through n(n+1)
        out=[]
        for z in q:
            z=sp.expand(z); parts={}
            for s in (H4,Z4): parts[s]=sp.diff(z,s)
            z0=z.subs({H4:0,Z4:0}); r=0
            for s,c in ((1,z0),(H4,parts[H4]),(Z4,parts[Z4])):
                c=sp.cancel(sp.together(c)).subs(n,(sp.sqrt(4*N+1)-1)/2) if c.has(n) else c; r+=s*cl(sp.radsimp(sp.together(sp.expand(c)))) if c!=0 else 0
            out.append(r)
        return tuple(out)
    for A,B in (('M1','T1'),('Mi','T2')): rep('third order: coupling %s-%s vanishes'%(A,B),canonical(clq(red(frm(A,B,3))))==[0,0,0,0])
    RES['bD']=canonical(clq(red(frm('Mi','D',3)))); print('   b_D =',show(RES['bD']),flush=True)
    for k in ('T1','T2','M1'): RES['w'+k]=total(red(frm(k,k,4))); print('   w_%s ='%k,show(RES['w'+k]),'  [%.0fs]'%(time.time()-t0),flush=True)
# ---------------------------------------------------------------- signs for all n
def signs():
    print('6. signs for all n;  t=1/(1+x^2) in [1/2,1], <f>=int f P_n^2 dx/I_0, i1=<t>'); t,v,M=sp.symbols('t v M',nonnegative=True)
    def positive(q,N0):
        """q(t,N)>0 for 1/2<=t<=1, N>=N0: substitute t=(1/2+v)/(1+v), N=N0+M; numerator has only coefficients >=0 and a positive constant term"""
        z=sp.together(sp.sympify(q).subs({t:(R_(1,2)+v)/(1+v),N:N0+M})); a,b=sp.fraction(z); a,b=sp.Poly(sp.expand(a),v,M),sp.Poly(sp.expand(b),v,M)
        if b.coeffs()[0]<0: a,b=-a,-b
        return all(c>0 for c in b.coeffs()) and all(c>=0 for c in a.coeffs()) and a.eval({v:0,M:0})>0
    pol=lambda c: sum(sp.sympify(c[k])*t**k for k in range(4))
    C=dict(a=[0,-R_(128,3),R_(1024,3),-R_(1024,3)],b=[0,-8*(5*N-2)/9,32*(3*N-4)/9,-64*(N-2)/9],c=[N**2*(5*N-3)/(48*(4*N-3)),-(19*N**2-15*N+6)/144,(19*N**2-18*N+24)/72,-(2*N**2-3*N+6)/18],
           s=[5*N**2*(N-1)/(48*(4*N-3)),-N*(11*N-7)/144,N*(N-28)/72,N*(2*N+7)/18],bD=[0,R_(8,9),-16*(N+4)/9,R_(64,9)],wM1=[N**2*(15*N-13)/(9*(4*N-3)),(3*N**2+23*N-15)/27,-2*(2*N**2-13*N-60)/27,-8*(7*N+15)/27])
    if RES: rep('coefficients as computed in 4 and 5',all(all(cl(p-q)==0 for p,q in zip(RES[k],C[k])) for k in C))
    rep('b_D<0 for N>=2 (n>=1): integrand negative',positive(-pol(C['bD']),2)); rep('w_M1>0 for N>=6 (n>=2): integrand positive',positive(pol(C['wM1']),6)); rep('s>0 for N>=12 (n>=3): integrand positive',positive(pol(C['s']),12))
    third=lambda f: (d(w*d(w*d(f)))/2,2*w*d(f)-2*x*f)            # int (first + N second) P_n^2 dx=0
    tt=lambda q: sp.expand(sp.cancel(sp.together(q.subs(x,sp.sqrt(1/t-1)))))
    S2,S3=tt(-third(x/g)[0]),tt(-third(x/g**2)[0]); r2,r3=tt(third(x/g)[1]),tt(third(x/g**2)[1]); f=x/g; Yc=(N*w*f+w*d(w*d(f))/2,-w*d(f),f); rep('int ((w(w f\')\')\'/2+N(2w f\'-2x f)) P^2=0 (certificate for f=x/g)',all(cl(p-q)==0 for p,q in zip(Dq(Yc),(third(f)[0]+N*third(f)[1],0,0))))
    print('      N<%s>=<%s>\n      N<%s>=<%s>'%(r2,S2,r3,S3))
    A1=-R_(128,3)*sp.expand(S3/2+S2/8); B1=R_(8,9)*sp.expand(S3/2-R_(3,8)*S2-2*t+16*t**2-16*t**3); C1=-sp.expand(S3-R_(5,2)*S2-15*t+36*t**2-24*t**3)/144; C0=-(6*t-48*t**2+48*t**3)/144
    rep('decompositions a=(32/3)i1+<A1>/N, -b=(2/3)N i1+<B1>, c=c0+N<C1>+<C0> (units I_0)',all(sp.expand(z)==0 for z in (pol(C['a'])-(R_(32,3)*t-R_(128,3)*(r3/2+r2/8)),-pol(C['b'])-(R_(2,3)*N*t+N*R_(8,9)*(r3/2-R_(3,8)*r2)+R_(8,9)*(-2*t+16*t**2-16*t**3)),pol(C['c'])-C['c'][0]+(N**2*(r3-R_(5,2)*r2)+N*(-15*t+36*t**2-24*t**3)+6*t-48*t**2+48*t**3)/144)))
    bnd=[(A1,'A1',-171,82),(B1,'B1',R_(-5,4),R_(5,4)),(C1,'C1',None,R_(1,24)),(C0,'C0',None,R_(1,40))]
    for q,nm,lo,hi in bnd:
        P_=lambda z: sp.Poly(sp.expand(z),t); inside=lambda z: P_(z).count_roots(R_(1,2)+R_(1,10**6),1-R_(1,10**6))==0 and P_(z).eval(R_(3,4))>0 and P_(z).eval(R_(1,2))>=0 and P_(z).eval(1)>=0
        rep('%s on [1/2,1]: %s <= %s <= %s'%(nm,lo,nm,hi),(lo is None or inside(q-lo)) and inside(hi-q))
    # i1 >= (4N-3)/(6N-4) by Jensen: <1/(1+x^2)> >= 1/(1+<x^2>), <x^2>=(2N-1)/(4N-3)
    f=x; rep('<x^2>=(2N-1)/(4N-3)',cl(third(f)[0]+N*third(f)[1]-((2*N-1)-(4*N-3)*x**2))==0)
    j=(4*N-3)/(6*N-4); lam=sp.Symbol('lam',nonnegative=True)
    # a>0: (32/3) j-171/N>0 for N>=42
    pn=lambda q,N0: (lambda a,b: all(c>=0 for c in a.coeffs()) and a.eval(0)>0 and all(c>0 for c in b.coeffs()))(*[sp.Poly(sp.expand(z),M) for z in sp.fraction(sp.together(q.subs(N,N0+M)))])
    rep('a>0 for N>=42 (n>=6)',pn(R_(32,3)*j-171/N,42))
    # b^2-ac>0: G(i1)=((2/3)N i1-5/4)^2-((32/3)i1+82/N)(c0+N/24+1/40); G>0 at i1=j and dG/di1>0 for i1>=j
    i1=sp.Symbol('i1'); G=(R_(2,3)*N*i1-R_(5,4))**2-(R_(32,3)*i1+82/N)*(C['c'][0]+N/24+R_(1,40)); rep('b^2-a c>0 for N>=420 (n>=20)',pn(sp.together(G.subs(i1,j)),420) and pn(sp.together(sp.diff(G,i1).subs(i1,j)),420) and sp.diff(G,i1,2)==R_(8,9)*N**2)
    # n=2,4,..,18: exact values in Q+Q pi
    from fractions import Fraction as Fr
    import mpmath as mp
    mp.iv.dps=80; pi=mp.iv.pi; ivq=lambda q: mp.iv.mpf(int(q.p))/int(q.q); allok=True; print('      n    a            b            c            c-b^2/a      (values of I_k in Q+Q pi, interval arithmetic)')
    def I(k,nn):
        G_=sp.Symbol('G'); q=sp.Poly(sp.expand(sp.expand(sp.legendre(nn,x)**2).subs(x,sp.sqrt(G_-1))),G_); r,pc=R_(0),R_(0); base={1:(R_(0),R_(1,2)),2:(R_(1,2),R_(1,4)),3:(R_(1,2),R_(3,16))}
        for (jj,),c in q.terms():
            if jj>=k: r+=c*sp.integrate((1+x**2)**(jj-k),(x,-1,1))
            else: r+=c*base[k-jj][0]; pc+=c*base[k-jj][1]
        return ivq(r)+ivq(pc)*pi
    for nn in range(2,20,2):
        NN=nn*(nn+1); Is=[I(k,nn) for k in range(4)]; va,vb,vc=[sum(ivq(sp.Rational(sp.sympify(C[z][k]).subs(N,NN)))*Is[k] for k in range(4)) for z in 'abc']; q=vc-vb*vb/va; good=va.a>0 and q.b<0; allok=allok and good; print('      %2d  %.8f  %.8f  %.8f  %.8f'%(nn,*[float(z.mid) for z in (va,vb,vc,q)]))
    rep('n=2,4,...,18: a>0, c-b^2/a<0',allok)
if __name__=='__main__':
    if sys.argv[1]=='red': reduction(); print('ALL OK' if ok else 'FAILURE')
    if sys.argv[1]=='cas': background(); odd_sector(); even_sector(); signs(); print('ALL OK' if ok else 'FAILURE')
    if sys.argv[1]=='sign': signs(); print('ALL OK' if ok else 'FAILURE')
