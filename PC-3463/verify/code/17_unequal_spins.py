"""Section 7.4 (independent J1,J2), symbolic.  Usage: python3 17_unequal_spins.py [parts]
 A  the mixed second-order fields (K,H0,H2,Phi) solve the full 5D Einstein-Maxwell equations at order j_L j_R alpha^2 exactly
 B  regularity on the horizon in the co-rotating frame, fall-off at infinity
 C  third order, l=1, coefficient j_L^3 (control): explicit solution with g_*, obstruction Ob_A=-1024 q^3/(3s)
 D  third order, l=1, coefficient j_L j_R^2 : obstruction Ob_C=+1024 q^3/(9s)
 E  linear parts for general l
 F  the formulas exactly as printed in Section 7.3: E_2,N_2,G_2,Phi_2,phi_2; total coefficient of g_* in each plane; decoupling of the odd perturbations (7.1) for all l;
    no solution of L_0 y=0 is the a-component of a solution of (7.1) with l=3 (needed for the Bezout argument in Section 7.4)"""
import sympy as sp, sys, time
from uneq import *
t0=time.time()
def partA():
    from nil5d import N,ZERO,EM
    t,p1,p2=sp.symbols('t phi1 phi2'); X=[t,x,z,p1,p2]; ss,qq=sp.symbols('ss qq',positive=True); D=x**2-ss*x+qq**2; ff=D/x**2; Om=-4*ss/x**2+4*qq**2/x**3; a1=-2*qq/x
    fn=[sp.Function(n)(x) for n in ('H0','H2','K','Phi')]; h0,h2_,k_,ph=fn; gam=[1/(4*z*(1-z)),z,1-z]; g0=sp.diag(-ff,1/(4*x*ff),*[x*g for g in gam])
    g=[[N({0:g0[i,j]}) for j in range(5)] for i in range(5)]
    for i in range(2): g[0][3+i]=g[3+i][0]=N({1:-x*Om*VL[i],2:-x*Om*VR[i]})                     # nilpotent parameters e1 (left), e2 (right); mask 3 = coefficient e1 e2
    g[0][0]+=N({3:-ff*h0*S}); g[1][1]+=N({3:h2_*S/(4*x*ff)})
    for i in range(3): g[2+i][2+i]+=N({3:x*k_*S*gam[i]})
    r3=sp.sqrt(3); A=[N({0:-r3*qq/(2*x),3:r3*ph*S}),ZERO,ZERO,N({1:r3*a1*VL[0],2:r3*a1*VR[0]}),N({1:r3*a1*VL[1],2:r3*a1*VR[1]})]
    E,M=EM(X,g0,g,A,x/4,3,want=(3,)); eqs=[e.get(3) for e in list(E.values())+list(M.values())]; eqs=[e for e in eqs if sp.simplify(e)!=0]
    # insert the closed forms: jets = r + c l with r,c in QQ(x,z,u,v); each equation is linear in the jets
    dom=sp.QQ.frac_field(x,z,u,v); cv=lambda e: dom.from_sympy(sp.sympify(e)); jets=[]; val=[]
    for F_,cl in zip(fn,(H0,H2,K,Ph)):
        c1=sp.expand(cl).coeff(l,1); c0=sp.cancel(sp.together(cl.subs(l,0))); c1=sp.cancel(sp.together(c1))
        for k in range(3):
            jets.append(sp.Derivative(F_,(x,k)) if k>1 else (sp.Derivative(F_,x) if k==1 else F_)); val.append((cv(c0),cv(c1))); c0,c1=sp.cancel(sp.together(sp.diff(c0,x)+c1*dl)),sp.cancel(sp.together(sp.diff(c1,x)))
    sy=sp.symbols('J0:%d'%len(jets)); order=sorted(range(len(jets)),key=lambda i:-(jets[i].derivative_count if isinstance(jets[i],sp.Derivative) else 0)); ok=True
    for e in eqs:
        e=sp.numer(sp.together(e.subs(r3,1)))
        for i in order: e=e.subs(jets[i],sy[i])
        P=sp.Poly(sp.expand(e.subs({ss:s,qq:q})),*sy); tot=[dom.zero,dom.zero]
        for mon,cf in P.terms():
            c=cv(cf); i=[k for k,m_ in enumerate(mon) if m_]
            if not i: tot[0]+=c
            else: assert sum(mon)==1; tot[0]+=c*val[i[0]][0]; tot[1]+=c*val[i[0]][1]
        ok&=(tot[0]==0 and tot[1]==0)
    print('A  %d non-trivial components of the 5D equations at order e1 e2; all vanish for the closed forms: %s   (%.0fs)'%(len(eqs),ok,time.time()-t0),flush=True)
def partB():
    at=lambda e: sp.simplify(sp.cancel(sp.together(e)).subs(l,lp).subs(x,xp))
    Hh=rat(H0-2*x*Om1**2/f); num,den=sp.fraction(sp.together(Hh)); co=sp.Poly(num,l).all_coeffs(); reg=all(sp.simplify(c.subs(x,xp))==0 for c in co) or sp.simplify(den.subs(x,xp))!=0
    Hh2=rat(H2); print('B  co-rotating lapse H0-2x Om^2/f has no pole at x_+:',sp.simplify(sp.fraction(sp.together(Hh))[1].subs(x,xp))!=0,'; H2 has no pole at x_+:',sp.simplify(sp.fraction(sp.together(Hh2))[1].subs(x,xp))!=0,
          '; difference at x_+ (constant surface gravity):',at(Hh-Hh2),'; Phi-4 b1 Om1 at x_+ (constant potential):',at(Ph-4*b1*Om1))
    y=sp.Symbol('y'); ser=lambda e: sp.series(sp.expand(sp.together(e.subs(l,sum(-(xm*y)**k/k for k in range(1,8))).subs(x,1/y))),y,0,3).removeO()
    print('   expansion at infinity: K =',sp.factor(ser(K)),'(y=1/x) ; H0 =',sp.factor(ser(H0)),'; H2 =',sp.factor(ser(H2)),'; Phi =',sp.factor(ser(Ph)),'  (%.0fs)'%(time.time()-t0),flush=True)
def third(which):
    if which=='A': sm,se=project(currents(LL(VL),VL),VL)
    else: a=project(currents(LL(VR),VL),VL); b=project(currents(LR(),VR),VL); sm,se=a[0]+b[0],a[1]+b[1]
    y1,y0,Ob=(y1A,y0A,ObA) if which=='A' else (y1C,y0C,ObC); c1,c2,G,Gp=sp.symbols('c1 c2 G Gp')      # G=g_*, Gp=g_*'
    Gpp=(1/x**4+(1/x+3*q**2/x**3)*G-sp.diff(De/x,x)*Gp)/(De/x)
    D=lambda e: dx(e)+sp.diff(e,G)*Gp+sp.diff(e,Gp)*Gpp
    b=y1*l+y0+c1/x+Ob*G
    # M-equation gives Om'; then the E-equation must hold identically with one constant c1 fixed
    Omp=(2*(D(De/x*D(b))-b/x)+sm)*2/q; E=De/x**3*(D(x**3*Omp)-12*q*D(b))+se
    n=sp.numer(sp.together(E)); P=sp.Poly(sp.expand(n),l,lp,G,Gp,c1); left={m:sp.factor(c) for m,c in P.terms()}
    ok=all(sp.simplify(c)==0 for c in left.values()) if left else True
    print('%s  third order, l=1, %s: b = y1 l + y0 + c1/x + Ob g_* , Ob = %s , solves both projected equations: %s   (%.0fs)'%('C' if which=='A' else 'D','j_L^3' if which=='A' else 'j_L j_R^2',sp.factor(Ob),ok,time.time()-t0),flush=True)
    if not ok: print('   left over:',{k:str(c)[:200] for k,c in left.items()})
def partE():
    Of,bf=sp.Function('Om')(x),sp.Function('b')(x); w=x*Of/f; gxx,gzz=4*x*f,4*z*(1-z)/x; r2=range(2); I=lambda e: sp.integrate(sp.expand(sp.cancel(sp.together(e))),(z,0,1))
    for l_ in (1,3):
        V=harmonic(l_); m=l_*(l_+2)-3; Hx=[2*sp.diff(bf,x)*V[a]-phi0p*w*V[a] for a in r2]; Hz=[2*bf*sp.diff(V[a],z) for a in r2]; nr=I(sum(gi[a]*V[a]**2 for a in r2))
        M=(sp.diff(I(sum(gxx/4*gi[a]*Hx[a]*V[a] for a in r2)),x)-I(sum(gzz/4*gi[a]*Hz[a]*sp.diff(V[a],z) for a in r2)))/nr
        E=(sp.diff(I(sum(f*gxx/4*gi[a]*sp.diff(w,x)*V[a]*V[a] for a in r2)),x)-I(sum(f*gzz/4*gi[a]*w*sp.diff(V[a],z)**2+12*gxx/4*gi[a]*Hx[a]*phi0p*V[a] for a in r2)))/nr
        print('E  l=%d: M = 2[(Delta b\'/x)\'-(l+1)^2 b/(4x)]-(q/2)Om\' :'%l_,sp.simplify(M-(2*(sp.diff(De/x*sp.diff(bf,x),x)-R((l_+1)**2,4)*bf/x)-q/2*sp.diff(Of,x)))==0,
              '; E = (f/x)[(x^3 Om\')\'-12 q b\'] - m Om/(4) :',sp.simplify(E-(f/x*(sp.diff(x**3*sp.diff(Of,x),x)-12*q*sp.diff(bf,x))-R(m,4)*Of))==0,flush=True)
def partF():
    E2_=64/(3*q**2)*(x+s+q**2/x)*l+64/(3*xp)+32*(2*xp+3*xm)/(3*xp*x)-32*s/x**2-16*(2*s**2+q**2)/x**3+80*q**2*s/x**4-48*q**4/x**5
    N2_=-64/(3*q**2)*(2*x-s+2*q**2/x)*l-128/(3*xp)+32*(3*xp**2+2*q**2-3*xm**2)/(3*q**2*x)+96*s/x**2+32*(s**2-q**2)/x**3-112*q**2*s/x**4+96*q**4/x**5-32*(xp**2-xm**2)/(q**2*(x-xm))
    G2_=64/(3*q**2)*(x-2*s+q**2/x)*l+64/(3*xp)-32*(3*xp+4*xm)/(3*xm*x)-64*s/x**2+16*(8*s**2+15*q**2)/x**3-448*q**2*s/x**4+336*q**4/x**5+32*(xp**2-xm**2)/(q**2*(x-xm))
    Ph_=32*De/(3*q*x**2)*l+32*q/(3*xp*x)+16*q*(4*xp+3*xm)/(3*xp*x**2)-8*q*(2*s**2+3*q**2)/x**4+40*q**3*s/x**5-24*q**5/x**6
    ph2=16/(3*q)*(s/x-2)*l+16*q/(3*x**2)-32*xm/(3*q*x)
    print('F  printed forms of E_2, N_2, G_2, Phi_2, phi_2 agree:',[sp.simplify(rat(e))==0 for e in (E2_-K,N2_-(H0-2*x*Om1**2/f),G2_-H2,Ph_-Ph,dx(ph2)-phi2p)])
    a1,a2=sp.symbols('j1 j2'); jl,jr=(a1+a2)/2,(a1-a2)/2; print('   coefficient of g_* in planes 1, 2:',sp.factor(ObA*(jl**3+jr**3)+ObC*(jl*jr**2+jr*jl**2)),',',sp.factor(ObA*(jl**3-jr**3)+ObC*(jl*jr**2-jr*jl**2)))
    r,L=sp.symbols('r ell',positive=True); ff=1-s/r**2+q**2/r**4; m=L*(L+2)-3; Qh=sp.sqrt(3)*q; ps,a_=sp.Function('psi')(r),sp.Function('a')(r); Psi=r**2*ps; Om=ff*sp.diff(Psi,r)/(m*r**3)
    op=lambda y: r*sp.diff(r*ff*sp.diff(y,r),r)-((L+1)**2+12*q**2/r**4)*y
    e1=(r**5*sp.diff(Om,r)-4*Qh*a_-Psi)*m/r**2-(op(ps)-(-8*s*ps+4*m*Qh*a_)/r**2); e2=r*(sp.diff(r*ff*sp.diff(a_,r),r)-(L+1)**2*a_/r-Qh*(Psi+4*Qh*a_)/r**5)-(op(a_)-Qh*ps/r**2)
    print('   decoupling of (7.1), psi=Psi/r^2 :',sp.simplify(e1)==0,sp.simplify(e2)==0)
    # decaying solution of L_0: y=1/x+..., inserted as a(r) in (7.1), l=3: the second equation gives Psi, the first Om, and Psi-(r^5 Om'-4 Qh a) must vanish
    c=sp.symbols('c2:4'); y=1/x+sum(ck/x**(k+2) for k,ck in enumerate(c)); Ly=sp.expand(sp.diff(De/x*sp.diff(y,x),x)-(1/x+3*q**2/x**3)*y)
    so=sp.solve([Ly.coeff(x,-3),Ly.coeff(x,-4)],c,dict=True)[0]; a3=y.subs(so).subs(x,r**2); Ps=sp.expand(((sp.diff(r*ff*sp.diff(a3,r),r)-16*a3/r)*r**5/Qh)-4*Qh*a3); Om3=ff*sp.diff(Ps,r)/(12*r**3); d=sp.expand(Ps-r**5*sp.diff(Om3,r)+4*Qh*a3)
    print('   l=3: leading term of the mismatch for the decaying solution of L_0: r^2 *',sp.simplify(d.coeff(r,2)),'(non-zero)   (%.0fs)'%(time.time()-t0),flush=True)
for c in (sys.argv[1] if len(sys.argv)>1 else 'ABCDEF'):
    {'A':partA,'B':partB,'C':lambda:third('A'),'D':lambda:third('C'),'E':partE,'F':partF}[c]()
