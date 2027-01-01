#!/usr/bin/env python3
"""Part G: analytic families of inhomogeneous near-horizon geometries (sections S^1 x S^2, dipole charge, |k|>0) that start at BTZ x S^2.
Frame of D.2 with k=d_1, C^2=1, |Lambda|=1, beta=0, x in [-1,1]:  Gam=e^U, P=|k|^2=e^Pi (even in x), Phi (odd), Q=(1-x^2) th.

  thmG_families.py cas                      exact checks (sympy; a few seconds); sections 1-6: G.2, G.3; sections 7, 8: G.4
  thmG_families.py num LAM SIGMA S1 S2 ..   members with amplitude s (coefficient of P_3 in Phi) of the L=3 branch; N=36 and 40 (about half a minute for each s):
                                            residual of the 5D equations, exponents in (0.4,5.6), kernel at n=1
  thmG_families.py follow LAM SIGMA DS S    the same branch in steps DS up to S, without exponents
  thmG_families.py mag LAM S1 S2 ..         the magnetic family of G.4 (Phi=beta=0, L=8, start H=72/19), W=s(P_8+..); N=48 and 56 (5 to 7 minutes for each s): 5D residual, exponents in (0.4,5.6)"""
import os
for _k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(_k,'1')
import sys, pickle, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)

def cas():
    import sympy as sp
    ok=True
    def rep(name,val):
        nonlocal ok; ok=ok and bool(val); print(('  ok    ' if val else '  FAIL  ')+name,flush=True)
    zero=lambda e: sp.simplify(sp.together(sp.expand(e)))==0
    # ---- 1. weight-n gauge transformations, (G2)
    print('1. (L_V g)_{r.} for V=r^(n-1) al d_v+r^(n+1) be d_r+r^n eta^a d_a, all coefficients functions on S^2 (coordinates y1,y2), general g')
    v,r,y1,y2,z,n=sp.symbols('v r y1 y2 z n'); X=[v,r,y1,y2,z]; f=lambda s: sp.Function(s)(y1,y2)
    ha=[f('h1'),f('h2'),f('h3')]; FF=f('FF'); ga=sp.Matrix(3,3,lambda i,j: f('g%d%d'%(min(i,j),max(i,j)))); g=sp.zeros(5); g[0,1]=g[1,0]=1; g[0,0]=r**2*FF
    for a in range(3):
        g[0,2+a]=g[2+a,0]=r*ha[a]
        for b in range(3): g[2+a,2+b]=ga[a,b]
    al,be=f('al'),f('be'); et=[f('e1'),f('e2'),f('e3')]; V=[r**(n-1)*al,r**(n+1)*be]+[r**n*e for e in et]; el=[sum(ga[a,b]*et[b] for b in range(3)) for a in range(3)]
    Lie=lambda i,j: sum(V[m]*sp.diff(g[i,j],X[m])+g[m,j]*sp.diff(V[m],X[i])+g[i,m]*sp.diff(V[m],X[j]) for m in range(5))
    rep('(L_V g)_rr = 2(n-1) r^(n-2) al',zero(Lie(1,1)-2*(n-1)*r**(n-2)*al))
    rep('(L_V g)_ra = r^(n-1)[n eta_a + d_a al + (n-1) h_a al]',all(zero(Lie(1,2+a)-r**(n-1)*(n*el[a]+sp.diff(al,X[2+a])+(n-1)*ha[a]*al)) for a in range(3)))
    rep('(L_V g)_rv = r^n[(n+1) be + (n-1) FF al + n h.eta]',zero(Lie(0,1)-r**n*((n+1)*be+(n-1)*FF*al+n*sum(ha[a]*et[a] for a in range(3)))))
    # ---- 2. trace functional at n=1
    x,p1,p2,c1,c2=sp.symbols('x p1 p2 c1 c2'); Ga,Q,P,om,f0=[sp.Function(s)(x) for s in ('Ga','Q','P','om','f0')]; Y=[x,p1,p2]
    gm=sp.Matrix([[Ga/Q,0,0],[0,P,P*om],[0,P*om,P*om**2+Q/(Ga*P)]]); gi=gm.inv().applyfunc(sp.simplify); ff=f0+c1*p1+c2*p2; h=[-sp.diff(Ga,x)/Ga,P/Ga,P*om/Ga]; e_=[-sum(gi[a,b]*sp.diff(ff,Y[b]) for b in range(3)) for a in range(3)]
    LL=lambda a,b: sum(e_[m]*sp.diff(gm[a,b],Y[m])+gm[m,b]*sp.diff(e_[m],Y[a])+gm[a,m]*sp.diff(e_[m],Y[b]) for m in range(3))+h[a]*sp.diff(ff,Y[b])+h[b]*sp.diff(ff,Y[a])
    S1=Ga*sum(gi[a,b]*LL(a,b) for a in range(3) for b in range(3))/2
    print('2. trace functional'); rep("Gam gam^ab X_ab/2 = -(Q f0')'+c1 for the section v=f0(x)+c1 phi1+c2 phi2, k=d_1, det gam=1",zero(S1+sp.diff(Q*sp.diff(f0,x),x)-c1))
    # ---- 3. constraint
    print('3. first-order constraint of the reduced system (D4)-(D6)'); C2,l,c,bt,mu=sp.symbols('C2 l c beta mu'); U,Pi,Ph,q=[sp.Function(s)(x) for s in ('U','Pi','Ph','q')]; G=sp.exp(U); Pk=sp.exp(Pi); d=lambda e: sp.diff(e,x)
    ct=c+mu*Ph**2; b=bt+4*c*Ph+4*mu/3*Ph**3; Mq=q*d(Ph)**2/Pk; K=ct**2/(G*Pk)
    dd={'Ph':(Pk*(-ct*b/(G*Pk**2)-Ph/G-2*mu*Ph*ct/(G*Pk))-d(q)*d(Ph)+q*d(Ph)*d(Pi))/q,
        'Pi':(b**2/(G*Pk**2)+2*l*G-Pk/G-4*Mq-sp.Rational(4,3)*Ph**2/G+sp.Rational(4,3)*(Mq+K)-d(q)*d(Pi))/q,
        'U':(-2*C2+2*l*G+Pk/G+sp.Rational(8,3)*Ph**2/G+sp.Rational(4,3)*(Mq+K)-d(q)*d(U))/q,'q':-2*C2+6*l*G}
    con=2*C2-3*l*G+d(q)*(d(U)+d(Pi)/2)-q*(d(U)**2+d(U)*d(Pi)+d(Pi)**2)/2-Pk/(2*G)-2*Ph**2/G-2*q*d(Ph)**2/Pk-b**2/(2*G*Pk**2)-2*ct**2/(G*Pk)
    e=d(q*con).subs({d(d(Ph)):dd['Ph'],d(d(Pi)):dd['Pi'],d(d(U)):dd['U'],d(d(q)):dd['q']}); rep('(Q con)\'=0 modulo (D4)-(D6), con = (G8)',zero(e))
    try:
        src=open(os.path.join(HERE,'nh_reduction_check.py')).read(); src=src[:src.index('con_num=')]; ns={}; exec(src,ns); J=ns['J']; ph1=ns['e']+ns['kap']*J['a1'][0]; s=ns
        w1,b2=J['w'][1],J['a2'][1]-J['w'][0]*J['a1'][1]; G_,P_,Q_=J['G'][0],J['P'][0],J['Q'][0]; G1,P1,Q1=J['G'][1],J['P'][1],J['Q'][1]
        mine=2*s['C']**2+3*s['L']*G_+Q1*(G1/G_+P1/P_/2)-Q_*((G1/G_)**2+G1*P1/(G_*P_)+(P1/P_)**2)/2-P_*s['kap']**2/(2*G_)-2*ph1**2/G_-2*Q_*J['a1'][1]**2/P_-G_*P_**2*w1**2/2-2*G_*P_*b2**2
        rep('con = Q x (E_xx of the 5D equations modulo the ODEs), with (D3)',sp.simplify(sp.expand(sp.cancel(Q_*s['con'])-mine))==0)
    except FileNotFoundError: rep('nh_reduction_check.py not found',False)
    # ---- 4. base point and linearisation
    print('4. base point (b=c^2/Gam0^2=1/H) and linearisation'); bb,sg,u,pi_,ph,ch=sp.symbols('b sigma u pi phi chat'); G0=sp.Rational(1,2)-2*bb/3; th0=1-3*G0; c0=sg*sp.sqrt(bb)*G0
    red=lambda e: sp.simplify(sp.expand(sp.simplify(e)).subs(sg**2,1)); eps=sp.Symbol('eps'); UU=sp.log(G0)+eps*u; PP=sp.log(G0)+eps*pi_; FI=eps*ph; cc=c0+eps*ch; ct=cc+mu*FI**2; b=4*cc*FI+4*mu/3*FI**3
    RU=-2+2*sp.exp(UU)+sp.exp(PP-UU)+sp.Rational(8,3)*FI**2*sp.exp(-UU)+sp.Rational(4,3)*ct**2*sp.exp(-UU-PP); RP=b**2*sp.exp(-UU-2*PP)+2*sp.exp(UU)-sp.exp(PP-UU)-sp.Rational(4,3)*FI**2*sp.exp(-UU)+sp.Rational(4,3)*ct**2*sp.exp(-UU-PP); RF=-ct*b*sp.exp(-UU-2*PP)-FI*sp.exp(-UU)-2*mu*FI*ct*sp.exp(-UU-PP)
    rep('U=Pi=ln Gam0, Phi=0 solves the system; th0=2b-1/2',red(RU.subs(eps,0))==0 and red(RP.subs(eps,0))==0 and zero(th0-2*bb+sp.Rational(1,2)))
    dU,dP,dF=[red(sp.diff(e,eps).subs(eps,0)) for e in (RU,RP,RF)]; cst=sp.Rational(8,3)*sg*sp.sqrt(bb)*ch/G0
    rep("(th0(1-x^2)u')' = 2Gam0 u+(pi-u)-(4/3)b(u+pi)+(8/3)sig sqrt(b) chat/Gam0",red(dU-(2*G0*u+(pi_-u)-sp.Rational(4,3)*bb*(u+pi_)+cst))==0)
    rep("(th0(1-x^2)pi')' = 2Gam0 u-(pi-u)-(4/3)b(u+pi)+(8/3)sig sqrt(b) chat/Gam0",red(dP-(2*G0*u-(pi_-u)-sp.Rational(4,3)*bb*(u+pi_)+cst))==0)
    rep('difference: -2(u-pi);  for u=pi: -2 th0 u + const',red(dU-dP+2*(u-pi_))==0 and red(dU.subs(pi_,u)+2*th0*u-cst)==0)
    nu=4*bb+1+2*mu*sg*sp.sqrt(bb); rep("(th0(1-x^2)phi')' = -(4b+1+2 mu sig sqrt b) phi",red(dF*G0+nu*ph)==0)
    Jn=sp.Symbol('J',positive=True); g=nu-Jn*th0; mus=sp.solve(g.subs(sg,1),mu)[0]; rep('g=nu-J th0=0 <=> mu sig=(J(2b-1/2)-4b-1)/(2 sqrt b); there dg/db=2-J-(J+2)/(4b) (<0 for J>=2)',zero(sp.diff(g.subs(sg,1),bb).subs(mu,mus)-(2-Jn-(Jn+2)/(4*bb))))
    m3=mus.subs(Jn,12); rep('J=12: mu sig=(20b-7)/(2 sqrt b), increasing on (1/4,3/4), from -2 to 8/sqrt3',zero(m3-(20*bb-7)/(2*sp.sqrt(bb))) and m3.subs(bb,sp.Rational(1,4))==-2 and zero(m3.subs(bb,sp.Rational(3,4))-8/sp.sqrt(3)) and zero(sp.diff(m3,bb)-(20*bb+7)/(4*bb**sp.Rational(3,2))))
    rep('dc0/db = sig (1/4-b)/sqrt b',zero(sp.diff(c0,bb)-sg*(sp.Rational(1,4)-bb)/sp.sqrt(bb)))
    # ---- 5. arithmetic at |lambda|=1
    print('5. |lambda|=1: conditions (C3),(CS0) at the base points, units B=1, h=-sigma sqrt(H)'); H,Yy,m,N=sp.symbols('H Y m N'); K=(2-H/2)*Yy; muh=(7*H-20)/2; aa=N+Yy/2; half=sp.Rational(1,2)
    qm=lambda mh: sp.Poly(sp.expand(K**2-2*K*(H*m**2+mh*m+2-H/2)+H*(m**2-1)*(H*m**2+2*mh*m)),H); P3=sp.Poly(sp.expand((H*N-K)**2-(H+sp.Rational(4,3))*H*N-(4-H)*K),H)
    rep('minimal polynomial of H: 147H^2-856H+1200, discriminant 64*424',zero(3*((7*H-20)**2-sp.Rational(16,3)*H)-(147*H**2-856*H+1200)) and sp.discriminant(147*H**2-856*H+1200,H)==64*424 and sp.Poly(147*H**2-856*H+1200,H).is_irreducible)
    p2,p1_,p0=P3.all_coeffs(); q2,q1,q0=qm(muh).all_coeffs()
    rep('(P3): coefficients c2,c1,c0',zero(p2-aa*(aa-1)) and zero(p1_-(4*Yy*(1-aa)-sp.Rational(4,3)*N)) and zero(p0-4*Yy*(Yy-2)))
    rep('(P3) with (G16): 25N(N+Y-1)=6Y(Y-2), 25N(3Y+1)=16Y(Y-2);  N=(Y+11)/8 gives 53Y^2-1106Y-275=0',zero(400*p2-49*p0-16*(25*N*(N+Yy-1)-6*Yy*(Yy-2))) and zero(150*p1_+107*p0+8*(25*N*(3*Yy+1)-16*Yy*(Yy-2))) and zero(8*(25*N*(3*Yy+1)-16*Yy*(Yy-2)).subs(N,(Yy+11)/8)+53*Yy**2-1106*Yy-275))
    rep('(CS): coefficients c2,c1,c0',zero(q2-(Yy**2/4+Yy*(m**2+7*half*m-half)+m*(m**2-1)*(m+7))) and zero(q1-(-2*Yy**2-4*Yy*(m**2+6*m-1)-20*m*(m**2-1))) and zero(q0-4*Yy*(Yy-2+10*m)))
    g1=6*Yy**2-(25*m**2-35*m+12)*Yy-25*m*(m**2-1)*(m+7); g2=16*Yy**2-(75*m**2-85*m+32)*Yy-375*m*(m**2-1); cub=53*m**3+159*m**2-72*m-286
    rep('(CS) with (G16) is (G17); 8(I)-3(II)=25m(m+1)[Y-(m-1)(8m+11)]; then (II)=8(m-1)(53m^3+159m^2-72m-286)',zero(49*q0-400*q2-16*g1) and zero(150*q1+107*q0-8*g2) and zero(8*g1-3*g2-25*m*(m+1)*(Yy-(m-1)*(8*m+11))) and zero(g2.subs(Yy,(m-1)*(8*m+11))-8*(m-1)*cub))
    rep('the cubic polynomial has no integer root',not [k for k in range(-287,288) if cub.subs(m,k)==0]); rep('m=-1, Y=12: all coefficients vanish (tangent of the branch)',all(e.subs({m:-1,Yy:12})==0 for e in (q2,q1,q0)))
    for LL_ in (3,5,7,9):                       # general L: 2 mu h = H+4-(2-H/2)J, (2 mu h)^2=(16/3)H
        J_=LL_*(LL_+1); mh=(H+4-(2-H/2)*J_)/2; mp=sp.Poly(3*(4*mh**2-sp.Rational(16,3)*H),H); irr=mp.is_irreducible; two=lambda poly: [sp.numer(sp.together(c)) for c in (lambda r: (r.coeff_monomial(1),r.coeff_monomial(H)))(sp.Poly(sp.rem(poly,mp),H))]
        A,B=two(qm(mh)); ms=[k for p,_ in sp.factor_list(sp.resultant(A,B,Yy),m)[1] if sp.degree(p,m)==1 for k in sp.solve(p,m) if k.is_integer and k not in (0,-1)]; bad=[(k,y) for k in ms for y in sp.roots(sp.gcd(sp.Poly(A.subs(m,k),Yy),sp.Poly(B.subs(m,k),Yy)),Yy) if y.is_integer and y>=2]
        A3,B3=two(P3); Ys=[y for p,_ in sp.factor_list(sp.resultant(A3,B3,N),Yy)[1] if sp.degree(p,Yy)==1 for y in sp.solve(p,Yy) if y.is_integer and y>=2]; bad3=[(k,y) for y in Ys for k in sp.roots(sp.gcd(sp.Poly(A3.subs(Yy,y),N),sp.Poly(B3.subs(Yy,y),N)),N) if k.is_integer and k>=2]
        rep('L=%d: H irrational (%s); (CS) and (P3) have no solution with n>=1, ell>=1 (elimination by resultants)'%(LL_,', '.join('%.6f'%float(z) for z in sp.Poly(mp,H).nroots())),irr and not bad and not bad3)
    # ---- 6. orientation: the tangent of the branch is a mode with n=0
    print('6. dimension of the kernel of M(0,3), sector {X3,X6,X9,X10,X11,X12} (two gauge modes: rotation field eps_A^B D_B Y, chi=Y)'); D=pickle.load(open(os.path.join(HERE,'deform_rows.pkl'),'rb')); by={}
    n_,L,h_,F0,E,B_,k2,lc,mu_=sp.symbols('n L h F0 E B k2 Lambda mu')
    for nm,key,row in D['rows']: by.setdefault(nm,[]).append((key,row))
    rows=[]; one=lambda nm,i: [rw for k,rw in by[nm] if k[i]==1][0]
    for nm,lst in by.items():
        if nm=='E33': rows+=[[p-L/2*q_ for p,q_ in zip(one(nm,0),one(nm,1))],one(nm,1)]
        elif nm=='E44': rows.append([p+L/2*q_ for p,q_ in zip(one(nm,0),one('E33',1))])
        else: rows+=[rw for k,rw in lst]
    dims=[]; Ph0=sp.Symbol('t')      # t=sqrt3 h, lambda=1: 7H-+2 mu h-20=0
    for eps_ in (-1,1):
        t0=sp.solve(7*Ph0**2+eps_*4*Ph0-60,Ph0); out=[]
        for tt in t0:
            hh=sp.N(tt/sp.sqrt(3),30); sb={B_:1,E:0,F0:0,lc:(sp.Rational(4,3)-hh**2)/2,k2:2-hh**2/2,L:12,n_:0,h_:hh,mu_:sp.N(2/sp.sqrt(3),30)}; M=np.array([[float(sp.sympify(rw[i]).subs(sb)) for i in (3,6,9,10,11,12)] for rw in rows]); sv=np.linalg.svd(M,compute_uv=False); out.append(int((sv<1e-9*sv[0]).sum()))
        dims.append(out)
    print('     q(-h)=0: ',dims[0],'   q(+h)=0: ',dims[1]); rep('the additional mode exists if and only if q(-h)=0',dims==[[3,3],[2,2]])
    # ---- 7. magnetic family, base point
    print('7. magnetic family (G18): base point and linearisation'); R=sp.Rational; b=sp.Symbol('b',positive=True); G0=R(1,2)-2*b/3; th0=1-3*G0; c0=sp.sqrt(b)*G0; RU=lambda U_,W_,c_: -2+2*sp.exp(U_)+sp.exp(-W_)+R(4,3)*c_**2*sp.exp(W_-2*U_)
    rep('(D4)-(D6) with Phi=beta=0, P=exp(U-W): (QU\')\'=-2+2Gam+e^-W+(4/3)c^2 e^W/Gam^2, (QW\')\'=2(e^-W-1), no lambda',all(zero(e) for e in (
        (dd['U']*q+d(q)*d(U)).subs({Ph:0,bt:0,C2:1,l:1}).doit().subs(Pi,U-sp.Function('W')(x)).doit()-RU(U,sp.Function('W')(x),c),
        ((dd['U']-dd['Pi'])*q+d(q)*(d(U)-d(Pi))).subs({Ph:0,bt:0,C2:1,l:1}).doit().subs(Pi,U-sp.Function('W')(x)).doit()-2*(sp.exp(-sp.Function('W')(x))-1))))
    rep('W=0, U=ln Gam0, c=sqrt(b)Gam0 is a solution',zero(RU(sp.log(G0),0,c0)))
    rep("linearisation at W=0: (th0(1-x^2)u')'=-2 th0 u+(8/3)sqrt(b) chat/Gam0",zero(sp.diff(RU(sp.log(G0)+eps*u,0,c0+eps*ch),eps).subs(eps,0)+2*th0*u-R(8,3)*sp.sqrt(b)*ch/G0))
    rep('2/th0=J <=> b=1/4+1/J, H=1/b=4J/(4+J); J=72: H=72/19, b=19/72, Gam0=35/108, th0=1/36',zero(2/th0.subs(b,R(1,4)+1/Jn)-Jn) and zero(1/(R(1,4)+1/Jn)-4*Jn/(4+Jn)) and [e.subs(b,R(19,72)) for e in (1/b,G0,th0)]==[R(72,19),R(35,108),R(1,36)])
    rep('dc0/db=(1/4-b)/sqrt(b), d th0/db=2',zero(sp.diff(c0,b)-(R(1,4)-b)/sp.sqrt(b)) and sp.diff(th0,b)==2)
    # ---- 8. arithmetic at H=72/19
    print('8. integer conditions at H=72/19 (units B=1), a=2l+1'); H=R(72,19); Yy,T,n,a,b,j,m,mh=sp.symbols('Y T n a b j m mh'); s_,t_=sp.symbols('s t',nonnegative=True); K=(2-H/2)*Yy; tri=lambda v: (v**2-1)/4
    rep('(P1),(P2): a^2-36m^2=-35 with m=2n-1, m=2n+3',zero((H*n*(n-1)-K).subs(Yy,tri(a))*(-38)-(a**2-36*(2*n-1)**2+35)) and zero((H*(n+1)*(n+2)-K).subs(Yy,tri(a))*(-38)-(a**2-36*(2*n+3)**2+35)))
    rep('(P3): (36T-Y)^2=1752T+2Y',zero(((H*T-K)**2-(H+R(4,3))*H*T-(4-H)*K)*R(361,4)-((36*T-Yy)**2-1752*T-2*Yy)))
    uu=(j**2+31)/8; q3=3*(3*j**2-152)*b**2+12*j*uu*b+4*uu**2+455; rep('   a=6b+j, b=2n+1: this is (G20)',zero(((36*T-Yy)**2-1752*T-2*Yy).subs({T:tri(b),Yy:tri(6*b+j)})-q3))
    nonneg=lambda e: (lambda p: all(co>=0 for co in p.coeffs()) and p.coeff_monomial(1)>0)(sp.Poly(sp.expand(e),s_,t_)); sol=[]
    for jj in range(-11,8,2):
        p=sp.Poly(q3.subs(j,jj),b); sol+=[(jj,r) for r in sp.roots(p,b) if r.is_integer and r>=3 and 6*r+jj>=3]; print('      j=%3d: %s'%(jj,sp.factor(p.as_expr())))
    rep('   -11<=j<=7: only b=57, j=7 (n=28, l=174)',sol==[(7,57)]); rep('   j>=9, and j<=-13 with b>=(3-j)/6: all coefficients of the shifted polynomial >=0, constant term >0',nonneg(q3.subs(j,9+s_).subs(b,t_)) and nonneg(q3.subs(j,-13-s_).subs(b,(16+s_)/6+t_)))
    qh=sp.expand(K**2-2*K*(H*m**2+mh*m+2-H/2)+H*(m**2-1)*(H*m**2+2*mh*m)); A=qh.subs(mh,0); B=2*H*(m**2-1)-2*K
    rep('(CS): q(hm)=A+mu h m B, B=2H(m^2-1)-2K; K=H(m^2-1) gives A=-4K',zero(qh-A-mh*m*B) and zero((A+4*K).subs(Yy,H*(m**2-1)/(2-H/2))))
    rep('   lambda=0: (36m^2-Y)^2=1296m^2+2Y',zero(A*R(361,4)-((36*m**2-Yy)**2-1296*m**2-2*Yy))); tau=(j**2-1)/8; q4=9*(j**2-38)*m**2+3*j*(2*tau-1)*m+tau*(tau-1); rep('   a=12m+j: this is 4 x (G21)',zero(((36*m**2-Yy)**2-1296*m**2-2*Yy).subs(Yy,tri(12*m+j))-4*q4)); sol=[]
    for jj in range(-9,6,2):
        p=sp.Poly(q4.subs(j,jj),m); sol+=[r for r in sp.roots(p,m) if r.is_integer and r>=1]; print('      j=%3d: %s'%(jj,sp.factor(p.as_expr())))
    rep('   -9<=j<=5: no root m>=1',not sol); rep('   j>=7, and j<=-11 with m>=(3-j)/12: all coefficients of the shifted polynomial >=0, constant term >0',nonneg(q4.subs(j,7+s_).subs(m,t_)) and nonneg(q4.subs(j,-11-s_).subs(m,(14+s_)/12+t_)))
    rep('   discriminants 937, 4609, 1529 and the number 96/19 are not squares',not any(sp.sqrt(v).is_rational for v in (937,4609,1529,R(96,19))) and [sp.discriminant(e,m) for e in (39*m**2-25*m-2,33*m**2-77*m+10,43*m**2-57*m+10)]==[937,4609,1529])
    from math import isqrt; sq=lambda v: isqrt(v)**2==v; found=[]
    for k in range(1,5001):
        t=k*(k+1); found+=[(nm,k) for nm,v in (('P1',36*k*(k-1)),('P2',36*(k+1)*(k+2))) if v>0 and sq(4*v+1)]
        for nm,p,r in (('P3',72*t+2,1296*t*t-1752*t),('CS',72*k*k+2,1296*k*k*(k*k-1)),('CS',72*(k+1)**2+2,1296*(k+1)**2*k*(k+2))):
            D=p*p-4*r
            if sq(D): found+=[(nm,k,(isqrt(2*(p+e*isqrt(D))+1)-1)//2) for e in (1,-1) if (p+e*isqrt(D))>0 and (p+e*isqrt(D))%2==0 and sq(2*(p+e*isqrt(D))+1)]
    rep('direct search n<=5000 of (P1),(P2),(P3) and (CS, lambda=0): %s'%found,found==[('P1',2),('P3',28,174)])
    print('ALL OK' if ok else 'FAILURE')

# ---- numerical part
leg=np.polynomial.legendre
def rng(x,f):
    """minimum and maximum on [-1,1], poles included, of the function with values f at the Gauss-Legendre nodes x"""
    v=leg.legval(np.linspace(-1,1,4001),leg.legfit(x,f,len(x)-1)); return v.min(),v.max()
def base(mu,sigma,L=3):
    """root of (2-H/2)J=H+4+2 mu sigma sqrt(H), J=L(L+1)"""
    J=L*(L+1); a=1+J/2; h=(-mu*sigma+np.sqrt((mu*sigma)**2-a*(4-2*J)))/a; b=1/h**2; G=0.5-2*b/3; return h*h,b,G,sigma*np.sqrt(b)*G
class Branch:
    """collocation at N Gauss-Legendre nodes; unknowns th,U,Pi (even), Phi (odd), c"""
    def __init__(s,lam,sigma,N,L=3):
        import thmF_modes as M
        s.M=M; s.lam=lam; s.mu=2*lam/np.sqrt(3); s.N=N; s.L=L; s.x,s.wq=leg.leggauss(N); s.D=M.diffmat(s.x); s.w=1-s.x**2; s.PL=leg.Legendre.basis(L)(s.x); s.H,s.b,s.G0,s.c0=base(s.mu,sigma,L); s.top=np.linalg.inv(leg.legvander(s.x,N-1))[-1]; m=N//2; s.E=np.zeros((4*N+1,4*m+1)); s.E[4*N,4*m]=1
        for i in range(m):
            for k,p in ((0,1),(1,1),(2,1),(3,-1)): s.E[k*N+i,k*m+i]=1; s.E[k*N+N-1-i,k*m+i]=p
        o=np.ones(N); s.Y0=np.concatenate([o*(1-3*s.G0),np.log(s.G0)*o,np.log(s.G0)*o,0*o,[s.c0]]); s.prev=(0.0,s.Y0); s.cur=None
    def F(s,Y,amp):
        N=s.N; D=s.D; w=s.w; mu=s.mu; th,U,Pi,Ph,c=Y[:N],Y[N:2*N],Y[2*N:3*N],Y[3*N:4*N],Y[4*N]; G=np.exp(U); P=np.exp(Pi); Q=w*th; Q1=-2*s.x*th+w*(D@th); f=D@Ph; ct=c+mu*Ph**2; bt=4*c*Ph+4*mu/3*Ph**3; Mq=Q*f*f/P; K=ct**2/(G*P)
        return np.concatenate([Q1*f+Q*(D@f)-Q*f*(D@Pi)+ct*bt/(G*P)+Ph*P/G+2*mu*Ph*ct/G,Q1*(D@Pi)+Q*(D@(D@Pi))-(bt**2/(G*P**2)+2*G-P/G-4*Mq-4/3*Ph**2/G+4/3*(Mq+K)),Q1*(D@U)+Q*(D@(D@U))-(-2+2*G+P/G+8/3*Ph**2/G+4/3*(Mq+K)),D@Q1+2-6*G,[s.top@th,(2*s.L+1)/2*(s.wq@(Ph*s.PL))-amp]])
    def step(s,amp):
        """Newton iteration from the extrapolation of the last two members"""
        (a0,Y0),cur=s.prev,s.cur; Y=(Y0+np.concatenate([np.zeros(3*s.N),amp*s.PL,[0]])) if cur is None else cur[1]+(amp-cur[0])/(cur[0]-a0)*(cur[1]-Y0); y=np.linalg.lstsq(s.E,Y,rcond=None)[0]; old=None
        for it in range(40):
            r=s.F(s.E@y,amp); f=np.abs(r).max()
            if f<1e-14 or (it>3 and f>0.3*old and f<1e-10): break
            old=f; C=y.astype(complex); J=[]
            for i in range(len(y)): C[i]+=1e-30j; J.append(s.F(s.E@C,amp).imag/1e-30); C[i]=y[i]
            y=y+np.linalg.lstsq(np.array(J).T,-r,rcond=1e-14)[0]
        assert f<1e-9,'Newton iteration failed at s=%g'%amp
        if cur is not None: s.prev=cur
        s.cur=(amp,s.E@y); return f
    def nh(s):
        N=s.N; x=s.x; w=s.w; D=s.D; mu=s.mu; Y=s.cur[1]; th,U,Pi,Ph,c=Y[:N],Y[N:2*N],Y[2*N:3*N],Y[3*N:4*N],Y[4*N]; G=np.exp(U); P=np.exp(Pi); ct=c+mu*Ph**2; bt=4*c*Ph+4*mu/3*Ph**3
        integ=lambda q: (lambda ci: leg.legval(x,ci)-leg.legval(-1.0,ci))(leg.legint(leg.legfit(x,q,N-1))); om=integ(-bt/(G*P**2)); dav=ct/(G*P)+om*(D@Ph); q=s.wq@dav; a1=(integ(dav)-q*(1+x)/2)/w; o1=om/w
        # thmF_modes uses the order (x, angle on S^2, S^1 direction k), which is the opposite orientation of (x,phi^1,phi^2) in D.2 with d_1=k: hence -lambda
        return s.M.NH(N,-s.lam,G,{'V':-G+P,'H1':P*o1,'H2':P,'gxx':G/th,'g11':P*o1**2*w+th/(G*P),'g12':P*o1,'g22':P,'av':Ph,'a1':a1,'a2':Ph},p=q/2),q
    def info(s,f):
        o,q=s.nh(); N=s.N; Y=s.cur[1]; U,Pi,Ph=Y[N:2*N],Y[2*N:3*N],Y[3*N:4*N]
        return o,'s=%.3f N=%d: Newton %.0e, 5D residual %.0e, c=%.6f, Gam in [%.4f,%.4f], |k|^2/Gam in [%.4f,%.4f], max|Phi|/Gam=%.3f, dipole charge %.4f'%(s.cur[0],N,f,o.check(),Y[4*N],*rng(s.x,np.exp(U)),*rng(s.x,np.exp(Pi-U)),np.abs(Ph*np.exp(-U)).max(),q)
ODDG={'Hx','gx1','gx2','av','a1','a2'}      # components that change sign under the reflection x->-x, A->-A
def exact(H,lam,sigma,par,a=0.4,b=5.7,lmax=80,rot=False):
    """exponents at s=0 in (a,b) from (C3), (CS0) with h/B=-sigma sqrt(H), for one parity under x->-x, A->-A: first sector of C.4 has parity (-1)^l, second sector -(-1)^l (F.4).
    rot=True: parity under the rotation (x,phi)->(-x,-phi), (-1)^l in both sectors"""
    mu=2*lam/np.sqrt(3); h=-sigma*np.sqrt(H); out=([(-1+np.sqrt(5+16/(3*H)))/2] if par==1 else [])+([-2*mu/h,2*mu/h-1] if par==(1 if rot else -1) else [])
    for l in range(1,lmax+1):
        K=(2-H/2)*l*(l+1); two=(-1)**l==(par if rot else -par)
        if (-1)**l==par: r=np.sqrt(1+4*K/H); out+=[(1+r)/2,(r-3)/2]+[(-1+np.sqrt(1+4*z/H+0j))/2 for z in np.roots([1,-2*K-(H+4/3),K*K-(4-H)*K])]
        if two: y=np.roots([1,2*mu,-H-2*K,-2*mu*H-2*K*mu,K*K-2*K*(2-H/2)]); out+=list(y/h)+list(-y/h-1)
    return sorted(float(np.real(z)) for z in out if abs(np.imag(z))<1e-12 and a<np.real(z)<b)
near=lambda S: ' '.join('%.5f'%min(S or [np.nan],key=lambda y:abs(y-k)) for k in range(1,6))
if __name__=='__main__':
    if sys.argv[1]=='cas': cas(); sys.exit()
    import thmF_modes as M
    if sys.argv[1]=='mag':           # orientation: thmF_modes orders the angles as (S^2, S^1), hence -lambda (see Branch.nh)
        lam=float(sys.argv[2]); print('magnetic family, lambda=%g, H=72/19; exact exponents at s=0 next to 1..5: even'%lam,near(exact(72/19,lam,1,1,rot=True)),'| odd',near(exact(72/19,lam,1,-1,rot=True)),flush=True)
        for amp in map(float,sys.argv[3:]):
            res=[]
            for N in (48,56): o=M.squashed(N,amp,-lam,l0=8,verbose=(N==48)); print('  s=%g N=%d: 5D residual %.0e'%(amp,N,o.check()),flush=True); C=[M.pencil(o,M.parity_columns(N,M.ODD['sq'],p)) for p in (1,-1)]; res.append([[z[0] for z in M.exponents_eig(c,0.4,5.6)] for c in C])
            for i,p in enumerate(('even','odd')):
                a,b=res[0][i],res[1][i]; both=[y for y in b if min(abs(y-z) for z in a)<1e-3]; single=[y for y in b if y not in both]+[y for y in a if min(abs(y-z) for z in b)>=1e-3]; al=[y for y in both+single if y!=1.0]
                print('  %s: %d exponents in (0.4,5.6) found at both N, %d at one N only; next to 1..5: %s; smallest singular value at n=k over that at k+0.05, k=2..5: %s'%(p,len(both),len(single),near(al),' '.join('%.0e'%(M.smin(C[i],k)/M.smin(C[i],k+0.05)) for k in range(2,6))),flush=True)
        sys.exit()
    lam,sigma=float(sys.argv[2]),int(sys.argv[3])
    if sys.argv[1]=='follow':
        ds,smax=float(sys.argv[4]),float(sys.argv[5]); B=Branch(lam,sigma,40); print('lambda=%g sigma=%+d: H=%.10f'%(lam,sigma,B.H))
        for k in range(1,int(round(smax/ds))+1): print(B.info(B.step(k*ds))[1],flush=True)
    else:
        for amp in map(float,sys.argv[4:]):
            res=[]
            for N in (36,40):
                B=Branch(lam,sigma,N); m=max(1,int(np.ceil(abs(amp)/0.01))); fs=[B.step(amp*k/m) for k in range(1,m+1)]; o,txt=B.info(fs[-1])
                if N==36: print('lambda=%g sigma=%+d: H=%.10f'%(lam,sigma,B.H)); print('  exact exponents at s=0 next to 1..5: even',near(exact(B.H,lam,sigma,1)),'| odd',near(exact(B.H,lam,sigma,-1)))
                print(' ',txt,flush=True); res.append([[z[0] for z in M.exponents_eig(M.pencil(o,M.parity_columns(N,ODDG,p)),0.4,5.6)] for p in (1,-1)])
            for i,p in enumerate(('even','odd')):
                a,b=res[0][i],res[1][i]; both=[y for y in b if min(abs(y-z) for z in a)<1e-3]; single=[y for y in b if y not in both]+[y for y in a if min(abs(y-z) for z in b)>=1e-3]; al=[y for y in both+single if y!=1.0]
                print('  %s: %d exponents in (0.4,5.6) found at both N, %d at one N only; next to 1..5: %s; smallest singular value at n=k over that at k+0.05: %s'%(p,len(both),len(single),near(al),' '.join('%.0e'%(lambda C: M.smin(C,k)/M.smin(C,k+0.05))(M.pencil(o,M.parity_columns(N,ODDG,(1,-1)[i]))) for k in range(2,6))),flush=True)
            r=M.kernel_n1(o,ODDG); print('  n=1, modes with Gam^(1/2)S1=const: smallest singular values even',' '.join('%.1e'%z for z in r[1][0]),'(const %.3f)'%r[1][1][0][-1],'| odd',' '.join('%.1e'%z for z in r[-1][0]),flush=True)
