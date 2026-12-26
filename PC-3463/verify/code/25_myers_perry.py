"""Section 7.7: algebraic ingredients of the existence proof near the Myers-Perry black holes (exact).   Usage: python3 25_myers_perry.py A | B i | C
 A   : for arbitrary fields G_ij,Y_i (and test Maxwell potentials a_i,E) on a two-dimensional base: the reduced vacuum equations are div(rho Phi^-1 dPhi)=0 and the
       Maxwell equations are div(rho Phi dW)=0, Phi=((1/D,Y/D),(Y/D,G+YY/D)), W=(E-Y.u,u), u=G^-1 a          (7.14)-(7.16)
 B i : the Myers-Perry metric (parameter set i=0,1,2): equations, potentials Y_i, the form (7.13), the charged test field, 5D Ricci tensor
 C   : parameter Jacobians, Weyl coordinates, the vector field X and the smoothness of delta z in the proof of Proposition P'
Conventions: x=r^2, zeta=sin^2(theta); *dx=sqrt(Delta/(zeta(1-zeta))) dzeta."""
import sympy as sp, time, sys
t0=time.time()
def ok(name,c): print(('PASS ' if c else 'FAIL ')+name+'   (%.1fs)'%(time.time()-t0),flush=True)
def partA():
    # ---------------- A. algebraic identities for arbitrary fields: a function g is represented by (value, gradient (2 comps), L g), div(f dg)=<df,dg>+f L g
    class Fn:
        def __init__(s,v,g,L): s.v,s.g,s.L=v,g,L
        def __add__(s,o): o=o if isinstance(o,Fn) else Fn(sp.sympify(o),(0,0),0); return Fn(s.v+o.v,(s.g[0]+o.g[0],s.g[1]+o.g[1]),s.L+o.L)
        __radd__=__add__
        def __neg__(s): return Fn(-s.v,(-s.g[0],-s.g[1]),-s.L)
        def __sub__(s,o): return s+(-o)
        def __mul__(s,o): o=o if isinstance(o,Fn) else Fn(sp.sympify(o),(0,0),0); return Fn(s.v*o.v,tuple(s.v*o.g[k]+o.v*s.g[k] for k in (0,1)),s.v*o.L+o.v*s.L+2*sum(s.g[k]*o.g[k] for k in (0,1)))
        __rmul__=__mul__
        def inv(s): i=1/s.v; return Fn(i,tuple(-i*i*a for a in s.g),-i*i*s.L+2*i**3*sum(a*a for a in s.g))
    def sym(n): return Fn(sp.Symbol(n),sp.symbols(n+'_1 '+n+'_2'),sp.Symbol('L'+n))
    dot=lambda f,g: f.g[0]*g.g[0]+f.g[1]*g.g[1]
    def dv(f,g): return dot(f,g)+f.v*g.L                                  # div(f dg)
    G=[[sym('G11'),sym('G12')],[None,sym('G22')]]; G[1][0]=G[0][1]; Y=[sym('Y1'),sym('Y2')]; a=[sym('a1'),sym('a2')]; E=sym('E')
    D=G[0][0]*G[1][1]-G[0][1]*G[0][1]; Di=D.inv(); Gi=[[G[1][1]*Di,-(G[0][1]*Di)],[-(G[0][1]*Di),G[0][0]*Di]]
    I=(0,1)
    VY=[sum(dv(Di*Gi[i][j],Y[j]) for j in I) for i in I]                   # div(G^-1 G^ij dY_j)
    VG=[[sum(dv(Gi[k][j],G[i][k]) for k in I)+sum(Di.v*dot(Y[i],Y[k])*Gi[k][j].v for k in I) for j in I] for i in I]   # div(dG G^-1)+G^-1<dY,dY>G^-1
    ME=dv(Di,E)-sum(Di.v*Gi[i][j].v*dot(Y[i],a[j]) for i in I for j in I)
    MA=[sum(dv(Gi[i][j],a[j]) for j in I)+sum(Di.v*Gi[i][j].v*dot(Y[j],E) for j in I) for i in I]
    one=Fn(sp.Integer(1),(0,0),0)
    Ph=[[Di,Di*Y[0],Di*Y[1]],[Di*Y[0],G[0][0]+Di*Y[0]*Y[0],G[0][1]+Di*Y[0]*Y[1]],[Di*Y[1],G[0][1]+Di*Y[0]*Y[1],G[1][1]+Di*Y[1]*Y[1]]]
    w=[None,sum((Gi[0][j]*a[j] for j in I),one*0),sum((Gi[1][j]*a[j] for j in I),one*0)]; w[0]=E-Y[0]*w[1]-Y[1]*w[2]
    T=range(3)
    z=lambda e: sp.cancel(sp.together(e))==0
    M3=sp.Matrix(3,3,lambda i,j: Ph[i][j].v); ok('A1 det Phi=1',sp.cancel(M3.det()-1)==0)
    nrm=sum(w[i].v*M3[i,j]*w[j].v for i in T for j in T); ok('A2 w^T Phi w = G^ij a_i a_j + E^2/G',z(nrm-sum(Gi[i][j].v*a[i].v*a[j].v for i in I for j in I)-E.v**2*Di.v))
    Rw=[sum(dv(Ph[i][j],w[j]) for j in T) for i in T]
    # claimed: R_0 = ME - a_i VY^i ;  R_i = Y_i R_0 + G_ij MA^j - VG_i^j a_j
    r0=ME-sum(a[i].v*VY[i] for i in I); ok('A3 row 0 of div(Phi dw) = Maxwell(E) - a_i VY^i',z(Rw[0]-r0))
    for i in I: ok('A4 row %d of div(Phi dw) = Y_i row0 + G_ij Maxwell^j - VG_i^j a_j'%(i+1),z(Rw[i+1]-Y[i].v*r0-sum(G[i][j].v*MA[j] for j in I)+sum(VG[i][j]*a[j].v for j in I)))
    # vacuum: div(Phi^-1 dPhi)=0 equivalent to VY=VG=0:  div(dPhi Phi^-1) rows
    Pi=M3.inv().applyfunc(sp.cancel)
    def fninv():  # Phi^-1 = [[G+Y^T G^-1 Y, -Y^T G^-1],[-G^-1 Y, G^-1]]
        q=sum((Gi[i][j]*Y[i]*Y[j] for i in I for j in I),one*0); c=[-(sum((Gi[i][j]*Y[j] for j in I),one*0)) for i in I]
        return [[D+q,c[0],c[1]],[c[0],Gi[0][0],Gi[0][1]],[c[1],Gi[1][0],Gi[1][1]]]
    Pn=fninv(); ok('A5 formula for Phi^-1',all(z(Pn[i][j].v-Pi[i,j]) for i in T for j in T))
    Vac=[[sum(dv(Pn[i][k],Ph[k][j]) for k in T) for j in T] for i in T]      # div(Phi^-1 dPhi)
    Ls=[sp.Symbol('L'+n) for n in ('G11','G12','G22','Y1','Y2')]
    sol=sp.solve([VY[0],VY[1],VG[0][0],VG[0][1],VG[1][1]],Ls,dict=True)[0]
    ok('A6 VY=VG=0 implies div(Phi^-1 dPhi)=0 and the remaining component of VG',all(z(sp.together(Vac[i][j]).subs(sol)) for i in T for j in T) and z(sp.together(VG[1][0]).subs(sol)))
x,c,a,b,m=sp.symbols('x zeta a b mu'); I=(0,1); can=lambda e: sp.factor(sp.cancel(sp.together(e)))
def partB(sb,tag):
    A,B,M_=[sp.sympify(e).subs(sb) for e in (a,b,m)]
    S=x+A**2*(1-c)+B**2*c; De=sp.expand((x+A**2)*(x+B**2)-M_*x); r=c*(1-c); aa=(A,B); mu2=(c,1-c); X=(x+A**2,x+B**2)
    G=[[ (X[i]*mu2[i] if i==j else 0)+M_*aa[i]*aa[j]*mu2[i]*mu2[j]/S for j in I] for i in I]; gt=[-M_*aa[i]*mu2[i]/S for i in I]; gtt=-1+M_/S
    D=can(G[0][0]*G[1][1]-G[0][1]**2); Gi=[[can(G[1][1]/D),can(-G[0][1]/D)],[can(-G[0][1]/D),can(G[0][0]/D)]]
    g3=sp.Matrix([[gtt,gt[0],gt[1]],[gt[0],G[0][0],G[0][1]],[gt[1],G[1][0],G[1][1]]]); ok(tag+' B1 -det(gamma)=Delta zeta(1-zeta)',can(g3.det()+De*r)==0)
    om=[can(sum(Gi[i][j]*gt[j] for j in I)) for i in I]
    d=lambda f: (sp.diff(f,x),sp.diff(f,c)); div=lambda al: sp.diff(De*al[0],x)+sp.diff(r*al[1],c); dot=lambda al,be: De*al[0]*be[0]+r*al[1]*be[1]
    star=lambda al: (-al[1]/De,al[0]/r)                       # *alpha/rho , with *dx=sqrt(Delta/(zeta(1-zeta))) dzeta
    dY=[tuple(can(D*sum(G[i][j]*star(d(om[j]))[k] for j in I)) for k in I) for i in I]
    ok(tag+' B2 dY_i closed',all(can(sp.diff(dY[i][0],c)-sp.diff(dY[i][1],x))==0 for i in I))
    # integrate: Y_i = int_0^zeta (dY_i)_zeta dzeta (vanishes on the axis zeta=0)
    Y=[]
    for i in I:
        f=sp.integrate(sp.apart(dY[i][1],c),c); f=can(f-f.subs(c,0)); Y.append(f); assert can(sp.diff(f,x)-dY[i][0])==0 and can(sp.diff(f,c)-dY[i][1])==0
    ok(tag+' B3 Y_i constant on both axes, jump = const*mu*a_i: %s'%[can(Y[i].subs(c,1)/(M_*aa[i])) if aa[i]!=0 else can(Y[i].subs(c,1)) for i in I],all(sp.diff(can(Y[i].subs(c,1)),x)==0 for i in I))
    ok(tag+' B4 div(G^-1 G^ij dY_j)=0',all(can(div(tuple(sum(Gi[i][j]*dY[j][k] for j in I)/D for k in I)))==0 for i in I))
    ok(tag+' B5 div(dG G^-1)+G^-1<dY,dY>G^-1=0',all(can(div(tuple(sum(sp.diff(G[i][k],v)*Gi[k][j] for k in I) for v in (x,c)))+sum(dot(dY[i],dY[k])*Gi[k][j] for k in I)/D)==0 for i in I for j in I))
    # test field A0=(dt-a zeta dphi1-b(1-zeta)dphi2)/Sigma
    at=1/S; ai=[-aa[i]*mu2[i]/S for i in I]; gi=g3.inv().applyfunc(can); av=[at]+ai
    ok(tag+' B6 A0 solves the Maxwell equations div(gamma^AB dA_B)=0',all(can(div(tuple(sum(gi[P,Q]*sp.diff(av[Q],v) for Q in range(3)) for v in (x,c))))==0 for P in range(3)))
    da=tuple(can(sp.diff(at,v)-sum(om[i]*sp.diff(ai[i],v) for i in I)) for v in (x,c)); dE=tuple(can(D*e) for e in star(da)); ok(tag+' B7 dE closed',can(sp.diff(dE[0],c)-sp.diff(dE[1],x))==0)
    E=sp.integrate(sp.apart(dE[1],c),c); E=can(E-E.subs(c,0)); assert can(sp.diff(E,x)-dE[0])==0
    ok(tag+' B8 E constant on both axes, jump (charge) %s'%can(E.subs(c,1)),sp.diff(can(E.subs(c,1)),x)==0 and can(E.subs(c,1))!=0)
    w=[0]+[can(sum(Gi[i][j]*ai[j] for j in I)) for i in I]; w[0]=can(E-Y[0]*w[1]-Y[1]*w[2])
    Ph=[[1/D,Y[0]/D,Y[1]/D],[Y[0]/D,G[0][0]+Y[0]**2/D,G[0][1]+Y[0]*Y[1]/D],[Y[1]/D,G[0][1]+Y[0]*Y[1]/D,G[1][1]+Y[1]**2/D]]
    ok(tag+' B9 div(Phi dw)=0 for this field',all(can(div(tuple(sum(Ph[i][j]*sp.diff(w[j],v) for j in range(3)) for v in (x,c))))==0 for i in range(3)))
    # frame dphi_i = theta_i + omega_i dt, omega_i=a_i/(x+a_i^2)
    Pi=X[0]*X[1]; W=[aa[i]/X[i] for i in I]; tt=gtt+2*sum(gt[i]*W[i] for i in I)+sum(G[i][j]*W[i]*W[j] for i in I for j in I); ti=[gt[i]+sum(G[i][j]*W[j] for j in I) for i in I]
    ok(tag+' B10 g(dt,dt)=-x Sigma Delta/Pi^2, g(dt,theta_i)=a_i mu_i^2 Delta/Pi in the frame theta_i',can(tt+x*S*De/Pi**2)==0 and all(can(ti[i]-aa[i]*mu2[i]*De/Pi)==0 for i in I))
    pot=can(at+sum(ai[i]*W[i] for i in I)); ok(tag+' B11 A0(d_t+omega_i d_i)=x/Pi = 1/mu on the horizon',can(pot-x/Pi)==0 and can(x/Pi-1/M_-(-De/(M_*Pi)))==0)
    # full five-dimensional Ricci tensor at two rational points (coordinates t,x,zeta,phi1,phi2)
    g5=sp.zeros(5,5); g5[0,0]=gtt; g5[1,1]=S/(4*De); g5[2,2]=S/(4*r)
    for i in I:
        g5[0,3+i]=g5[3+i,0]=gt[i]
        for j in I: g5[3+i,3+j]=G[i][j]
    good=True; ctl=False; g5c=g5.copy(); g5c[1,1]=g5[1,1]*sp.Rational(101,100)                                          # control: g_xx changed by 1 %
    for px,pc,g5 in ((sp.Rational(7,2),sp.Rational(1,3),g5),(sp.Rational(13,5),sp.Rational(3,7),g5),(sp.Rational(7,2),sp.Rational(1,3),g5c)):
        ev=lambda e: sp.Rational(sp.sympify(e).subs({x:px,c:pc})) if sp.sympify(e).free_symbols else sp.Rational(e)
        V=(None,x,c,None,None); g0=g5.applyfunc(ev); g1=[g5.applyfunc(lambda e: ev(sp.diff(e,V[k]))) if V[k] is not None else sp.zeros(5,5) for k in range(5)]
        g2=[[g5.applyfunc(lambda e: ev(sp.diff(e,V[k],V[l]))) if V[k] is not None and V[l] is not None else sp.zeros(5,5) for l in range(5)] for k in range(5)]; gi5=g0.inv(); n=range(5)
        Gl=[[[ (g1[m_][l,k]+g1[k][l,m_]-g1[l][m_,k])/2 for k in n] for m_ in n] for l in n]                       # Gamma_{l,mk}
        # R_{abcd} = (1/2)(g_ad,bc+g_bc,ad-g_ac,bd-g_bd,ac)+g^{ef}(Gamma_{e,bc}Gamma_{f,ad}-Gamma_{e,bd}Gamma_{f,ac})
        Gu=[[[sum(gi5[e,f]*Gl[f][m_][k] for f in n) for k in n] for m_ in n] for e in n]
        Rm=lambda a_,b_,c_,d_: (g2[b_][c_][a_,d_]+g2[a_][d_][b_,c_]-g2[b_][d_][a_,c_]-g2[a_][c_][b_,d_])/2+sum(Gu[e][b_][c_]*Gl[e][a_][d_]-Gu[e][b_][d_]*Gl[e][a_][c_] for e in n)
        flat=all(sum(gi5[a_,c_]*Rm(a_,b_,c_,d_) for a_ in n for c_ in n if gi5[a_,c_]!=0)==0 for b_ in n for d_ in range(b_,5))
        if g5 is g5c: ctl=not flat
        else: good&=flat
    ok(tag+' B12 all components of the 5D Ricci tensor vanish at two rational points',good)
    ok(tag+' B13 control: with g_xx multiplied by 101/100 the Ricci tensor does not vanish',ctl)
def partC():
    def zero(e,n=0):                      # exact: numerator of the combined fraction expands to 0
        return sp.expand(sp.numer(sp.together(e)))==0
    A,B,r=sp.symbols('A B r')             # a_i=r A, r B, x_+=r^2: kappa r=(1-A^2B^2)/((1+A^2)(1+B^2)), Omega_i r = A/(1+A^2), B/(1+B^2)
    P=A*(1+B**2)/(1-A**2*B**2); Q=B*(1+A**2)/(1-A**2*B**2)
    ok('C0 Omega1/kappa, Omega2/kappa as functions of A,B',zero(A/(1+A**2)-P*(1-A**2*B**2)/((1+A**2)*(1+B**2))) and zero(B/(1+B**2)-Q*(1-A**2*B**2)/((1+A**2)*(1+B**2))))
    J=sp.diff(P,A)*sp.diff(Q,B)-sp.diff(P,B)*sp.diff(Q,A); ok('C1 d(Omega1/kappa,Omega2/kappa)/d(A,B)=(1+A^2)(1+B^2)/(1-A^2B^2)^2',zero(J-(1+A**2)*(1+B**2)/(1-A**2*B**2)**2))
    M,a1,a2=sp.symbols('m a1 a2'); m2=sp.Symbol('n')
    s2=lambda n: (n-(M*a1)**2/n**2-(M*a2)**2/n**2)**2-4*(M*a1)**2*(M*a2)**2/n**4
    ok('C2 d(x_+-x_-)^2/dm at fixed m a_i = 2(m-a1^2-a2^2)(1+2(a1^2+a2^2)/m)+16a1^2a2^2/m > 0',zero(sp.diff(s2(m2),m2).subs(m2,M)-(2*(M-a1**2-a2**2)*(1+2*(a1**2+a2**2)/M)+16*a1**2*a2**2/M)))
    x,c,xp,xm,f,g=sp.symbols('x zeta x_p x_m f g'); De=(x-xp)*(x-xm); y=1-2*c; X=x-(xp+xm)/2; sg=(xp-xm)/4; rho2=De*c*(1-c); zz=X*y/2; Dx=sp.diff(De,x)
    ok('C3 *d rho = -dz for rho^2=Delta zeta(1-zeta), z=(x-s/2)(1-2 zeta)/2',zero(Dx/2+sp.diff(zz,c)) and zero(-y/2+sp.diff(zz,x)))
    den=X**2-4*sg**2*y**2; p=-2*(f*(1-y**2)*X/2+y*g)/den; q=-2*(-2*X*g+De*y*f)/den
    ok('C4 vector field X=Delta p d_x+zeta(1-zeta) q d_zeta: X(ln rho^2)=-2f, X(z)=-g',zero(p*Dx+q*y+2*f) and zero(De*p*sp.diff(zz,x)+c*(1-c)*q*sp.diff(zz,c)+g))
    ok('C5 denominator (x-s/2)^2-4sigma^2(1-2zeta)^2 = Delta+16 sigma^2 zeta(1-zeta), sigma=(x_+-x_-)/4',zero(den-De-16*sg**2*c*(1-c)))
    # C6: perturbation h|_B = p1 dx^2/(4 Delta)+p2 dzeta^2/(4 zeta(1-zeta))+p3 dx dzeta of g_B=Sigma(dx^2/(4 Delta)+dzeta^2/(4 zeta(1-zeta))): (delta *)d rho is smooth on B
    p1,p2,p3,Sg,e=sp.symbols('p1 p2 p3 Sigma e'); w=c*(1-c)
    M11=(Sg+e*p1)/(4*De); M22=(Sg+e*p2)/(4*w); M12=e*p3/2; det=M11*M22-M12**2                                   # *dx^a=sqrt(g) g^{ab} eps_{bc} dx^c, eps_{x zeta}=1
    # first-order variation of (g_{zeta zeta},-g_{x zeta},g_{xx})/sqrt(det), written without roots: 1/sqrt(det)=(4 sqrt(Delta w)/Sigma)(1-e(p1+p2)/(2 Sigma)), rho=sqrt(Delta w)
    lin=lambda E: sp.diff(E,e).subs(e,0); root=(1-e*(p1+p2)/(2*Sg)); xx=lin(4*M22/Sg*root)*rho2; xz=lin(-4*M12/Sg*root)*rho2; zzc=lin(4*M11/Sg*root)*rho2     # each divided by rho
    # (delta *)dx=(xx dzeta-xz dx)/rho, (delta *)dzeta=(xz dzeta-zzc dx)/rho; d rho=(rho2_x dx+rho2_zeta dzeta)/(2 rho)
    cz=sp.factor(sp.together((sp.diff(rho2,x)*xx+sp.diff(rho2,c)*xz)/(2*rho2))); cx=sp.factor(sp.together(-(sp.diff(rho2,x)*xz+sp.diff(rho2,c)*zzc)/(2*rho2)))
    ok('C6 (delta *)d rho has coefficients that are polynomial in x, zeta, p_i and 1/Sigma',all(set(sp.Poly(sp.denom(v),Sg).gens)=={Sg} and not (sp.denom(v).free_symbols-{Sg}) for v in (cz,cx)))
Q_=sp.Rational; SETS=[({a:Q_(1,3),b:Q_(-2,5),m:2},'[a1=1/3,a2=-2/5,m=2]'),({a:Q_(3,4),b:0,m:1},'[a1=3/4,a2=0,m=1]'),({a:Q_(1,2),b:Q_(1,2),m:Q_(5,4)},'[a1=a2=1/2,m=5/4]')]
if sys.argv[1]=='A': partA()
elif sys.argv[1]=='B': partB(*SETS[int(sys.argv[2])])
else: partC()
