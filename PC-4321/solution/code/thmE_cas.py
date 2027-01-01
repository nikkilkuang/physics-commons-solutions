#!/usr/bin/env python3
"""Theorem E (cohomogeneity one, any lambda): exact computer-algebra checks.
General R x U(1) x SO(3)-invariant fields near a Killing horizon, Gaussian null chart (v,r,z,theta,phi):
  g = -f dv^2 + 2 dv dr + e^{2B}(dz + w dv)^2 + e^{2D} dOmega^2 ,  F = av' dr^dv + az' dr^dz + p sin(th) dth^dph .
Theory: R_mn = Lambda g_mn + 2(F_ma F_n^a - g_mn F^2/6),  nabla_m F^{mn} = (mu/4) eps^{nabcd} F_ab F_cd,  mu = 2 lambda/sqrt3, l=-Lambda.
Usage: thmE_cas.py [1|3|4|5]   1: reduction, 3: horizon data (2) and mode matrices (3), 4: exact solution (E6), 5: first integrals (E9)-(E14), (E14') for type I and the constraint (E1'); default: all"""
import sympy as sp, itertools, sys
part=sys.argv[1] if len(sys.argv)>1 else 'all'
R=sp.Rational
v,r,z,th,ph=sp.symbols('v r z theta phi'); X=[v,r,z,th,ph]
L,p,mu=sp.symbols('Lambda p mu')
f,B,D,w,av,az=[sp.Function(n)(r) for n in ('f','B','D','w','av','az')]
def geometry(E2B,E2D,f,w,Fm):
    g=sp.zeros(5); g[0,0]=-f+E2B*w**2; g[0,1]=g[1,0]=1; g[0,2]=g[2,0]=E2B*w; g[2,2]=E2B; g[3,3]=E2D; g[4,4]=E2D*sp.sin(th)**2
    gi=sp.zeros(5); gi[0,1]=gi[1,0]=1; gi[1,1]=f; gi[1,2]=gi[2,1]=-w; gi[2,2]=1/E2B; gi[3,3]=1/E2D; gi[4,4]=1/(E2D*sp.sin(th)**2)
    assert (g*gi-sp.eye(5)).applyfunc(sp.simplify)==sp.zeros(5)
    dg=[[[sp.diff(g[a,b],X[c]) for c in range(5)] for b in range(5)] for a in range(5)]
    Gam=[[[sum(gi[a,d]*(dg[d][b][c]+dg[d][c][b]-dg[b][c][d]) for d in range(5) if gi[a,d]!=0)/2 for c in range(5)] for b in range(5)] for a in range(5)]
    def Ric(b,c): return sum(sp.diff(Gam[a][b][c],X[a])-sp.diff(Gam[a][b][a],X[c])+sum(Gam[a][a][d]*Gam[d][b][c]-Gam[a][c][d]*Gam[d][b][a] for d in range(5)) for a in range(5))
    Fuu=gi*Fm*gi.T; F2=sum(Fm[i,j]*Fuu[i,j] for i in range(5) for j in range(5)); FF=Fm*gi*Fm.T
    E=[[sp.simplify(sp.expand(Ric(b,c)-L*g[b,c]-2*(FF[b,c]-g[b,c]*F2/6))) for c in range(5)] for b in range(5)]
    sq=sp.sqrt(E2B)*E2D*sp.sin(th); M=[]
    for n in range(5):
        lhs=sum(sp.diff(sq*Fuu[m,n],X[m]) for m in range(5)); rhs=0
        for (a,b,c,e) in itertools.permutations([i for i in range(5) if i!=n]): rhs+=sp.LeviCivita(n,a,b,c,e)*Fm[a,b]*Fm[c,e]
        M.append(sp.simplify(sp.expand((lhs-mu/4*rhs)/sp.sin(th))))
    return E,M
def field(avp,azp):
    F=sp.zeros(5); F[1,0]=avp; F[0,1]=-avp; F[1,2]=azp; F[2,1]=-azp; F[3,4]=p*sp.sin(th); F[4,3]=-F[3,4]; return F
d=lambda h: sp.diff(h,r); Z=lambda e: sp.simplify(sp.expand(e))==0
if part in ('1','all'):
    E,M=geometry(sp.exp(2*B),sp.exp(2*D),f,w,field(d(av),d(az)))
    U=sp.exp(B+2*D); El=d(av)-w*d(az); cQ=U*El; b2=p**2*sp.exp(-4*D); P2=f*sp.exp(-2*B)*d(az)**2; W2=sp.exp(2*B)*d(w)**2
    S=d(B)+2*d(D)
    a_=d(U*d(f))/(2*U)-(-L+R(2,3)*b2+R(4,3)*El**2+W2/2+R(2,3)*P2)
    b_=d(U*f*d(B))/U-(-L+R(2,3)*b2-R(2,3)*El**2-W2/2-R(4,3)*P2)
    c_=d(U*f*d(D))/U-(-L+sp.exp(-2*D)-R(4,3)*b2-R(2,3)*El**2+R(2,3)*P2)
    d_=d(S)+d(B)**2+2*d(D)**2+R(4,3)*0*r+2*sp.exp(-2*B)*d(az)**2
    w_=d(U*sp.exp(2*B)*d(w))/U+4*El*d(az)
    m1=d(cQ)+2*mu*p*d(az)
    m2=d(U*f*sp.exp(-2*B)*d(az))+cQ*d(w)+2*mu*p*El
    print('(1) 5D equations <=> reduced equations, no division by f:')
    Zs=lambda e: sp.simplify(sp.expand(sp.powdenest(e,force=True)).subs(sp.sqrt(sp.exp(2*B)),sp.exp(B)))==0
    print('    Maxwell: M_v=-(m1), M_z=(m2)+w(m1), others 0        :',Zs(M[0]+m1),Zs(M[2]-m2-w*m1),M[1]==0 and M[3]==0 and M[4]==0)
    print('    E_zz=-e^{2B}(b), E_thth=-e^{2D}(c), E_rr=-(d), E_rz=(w)/2 :',Z(E[2][2]+sp.exp(2*B)*b_),Z(E[3][3]+sp.exp(2*D)*c_),Z(E[1][1]+d_),Z(E[1][2]-w_/2))
    print('    E_vr=-(a)+w E_rz, E_vz=w E_zz-f E_rz, E_vv=2w E_vz-w^2 E_zz+f(a) :',Z(E[0][1]+a_-w*E[1][2]),Z(E[0][2]-w*E[2][2]+f*E[1][2]),Z(E[0][0]-2*w*E[0][2]+w**2*E[2][2]-f*a_))
    print('    all other components vanish identically :',all(E[i][j]==0 for i,j in ((0,3),(0,4),(1,3),(1,4),(2,3),(2,4),(3,4))) and Z(E[4][4]-sp.sin(th)**2*E[3][3]))
    # first integrals: UE = Q - 2 mu p az ,  U e^{2B} w' = J - 4 Q az + 4 mu p az^2
    Q,J=sp.symbols('Q J')
    print('    (UE+2 mu p az)\'=(m1);  (U e^{2B}w\'+4Q az-4 mu p az^2)\' = U(w)-4az\'(UE-Q+2 mu p az) :',Z(d(cQ+2*mu*p*az)-m1),Z(d(U*sp.exp(2*B)*d(w)+4*Q*az-4*mu*p*az**2)-U*w_+4*d(az)*(cQ-Q+2*mu*p*az)))

if part in ('3','all'):
    print('(2) horizon data (B=0, D=ln a, az=0, f=h0 r^2, w=w1 r; e=E(0), b=p/a^2, l=-Lambda):')
    l,e,b,w1,n,aa=sp.symbols('l e b w1 n a',real=True)
    bb=l+R(2,3)*b**2-R(2,3)*e**2-w1**2/2; cc=l+1/aa**2-R(4,3)*b**2-R(2,3)*e**2; h0=l+R(2,3)*b**2+R(4,3)*e**2+w1**2/2
    II={w1:-2*mu*b,e:sp.sqrt(R(3,2)*l+b**2*(1-3*mu**2))}
    print('    type II (w1=-2 mu b): (b)=0 =>',sp.solve(bb.subs(w1,-2*mu*b),e**2) if False else sp.simplify(bb.subs(II)),'; 1/a^2 =',sp.factor(sp.solve(cc.subs(II),1/aa**2)[0] if sp.solve(cc.subs(II),1/aa**2) else 0),'; h0-1/a^2 =',sp.simplify(h0.subs(II)-2*b**2*(1-mu**2)))
    print('    type I  (e=0): w1^2 = 2l+(4/3)b^2, h0-w1^2 =',sp.simplify((h0-w1**2).subs(e,0).subs(w1,sp.sqrt(2*l+R(4,3)*b**2))))

    print('(3) linearisation: dB=x1 r^n, dD=x2 r^n, d(az)=x3 r^n around the homogeneous solution')
    eps,x1,x2,x3=sp.symbols('epsilon x1 x2 x3'); rho=sp.symbols('rho',positive=True)
    def modes(Qv,w1v,ia2,h):       # returns matrix N with  n(n+1) h0 (x1,x2,x3)^T = N (x1,x2,x3)^T ; units a^2 absorbed: U=e^{B+2D'} a^2, p=b a^2, Q=e a^2
        B1,D1,A1=eps*x1*rho**n,eps*x2*rho**n,eps*x3*rho**n; U1=sp.exp(B1+2*D1)
        El1=(Qv-2*mu*b*A1)/U1; wp=(w1v-4*Qv*A1+4*mu*b*A1**2)*sp.exp(-2*B1)/U1; b21=b**2*sp.exp(-4*D1); P21=0      # f P^2 is second order when az(0)=0 is a perturbation
        rB=l+R(2,3)*b21-R(2,3)*El1**2-sp.exp(2*B1)*wp**2/2; rD=l+ia2*sp.exp(-2*D1)-R(4,3)*b21-R(2,3)*El1**2
        rA=-(El1)*(wp+2*mu*b/U1)                         # (U f e^{-2B} az')'/U
        lin=lambda q: sp.simplify(sp.expand(sp.diff(q,eps).subs(eps,0)/rho**n)); zero=[sp.simplify(q.subs(eps,0)) for q in (rB,rD,rA)]
        return sp.Matrix([[sp.diff(lin(q),x) for x in (x1,x2,x3)] for q in (rB,rD,rA)]).applyfunc(sp.simplify),zero
    e2v=R(3,2)*l+b**2*(1-3*mu**2); ev=sp.symbols('e0')       # e0^2 = e2v
    N2,z2=modes(ev,-2*mu*b,2*b**2*(1-mu**2),None)
    red=lambda q: sp.simplify(sp.expand(sp.expand(q).subs(ev**4,e2v**2).subs(ev**3,ev*e2v).subs(ev**2,e2v)))
    H0=2*ev**2+4*mu**2*b**2
    print('    type II: residual of (b),(c),(m2) at the background:',[red(q) for q in z2],'; h0=2e^2+4mu^2 b^2 :',red(h0.subs({w1:-2*mu*b,e:ev})-H0)==0)
    print('    N_II =',N2.applyfunc(lambda q: sp.factor(red(q))).tolist())
    tilt=sp.Matrix([-2*mu*b,0,ev]); print('    tilt (x1,x2,x3)=(w1,0,e) solves n=1:',(N2*tilt-2*H0*tilt).applyfunc(red)==sp.zeros(3,1))
    m=sp.symbols('m'); cp=sp.expand((N2-m*sp.eye(3)).det()); Xe,Yb=ev**2,b**2
    quad=m**2-(4*Xe+(4*mu**2+R(4,3))*Yb)*m+R(16,3)*(1-mu**2)*Xe*Yb
    print('    char. polynomial = -(m-2h0)(m^2-(4e^2+(4mu^2+4/3)b^2)m+(16/3)(1-mu^2)e^2b^2):',red(cp+(m-2*H0)*quad)==0)
    print('    quadratic factor at m=2h0 equals 16 mu^2 b^2 l :',red(quad.subs(m,2*H0)-16*mu**2*b**2*l)==0)
    print('    2h0-(sum of roots)/2 - [2(e^2-(1-3mu^2)b^2)+(4/3)b^2] =',sp.simplify(2*H0-(4*Xe+(4*mu**2+R(4,3))*Yb)/2-2*(Xe-(1-3*mu**2)*Yb)-R(4,3)*Yb))
    print('    discriminant-(4e^2-(4/3)(1+3mu^2)b^2)^2 =',sp.factor(sp.expand((4*Xe+(4*mu**2+R(4,3))*Yb)**2-R(64,3)*(1-mu**2)*Xe*Yb-(4*Xe-R(4,3)*(1+3*mu**2)*Yb)**2)))
    h=sp.symbols('h'); N1,z1=modes(0,h,R(4,3)*b**2-l,None); N1=N1.subs(l,(h**2-R(4,3)*b**2)/2).applyfunc(sp.factor); z1=[sp.simplify(q.subs(l,(h**2-R(4,3)*b**2)/2)) for q in z1]
    print('    type I (w1=h, e=0, h0=h^2): background residuals',z1,' N_I =',N1.tolist())

if part in ('4','all'):
    print("(4) exact type I solution (E6) with y=1 (w1=h=2 mu b): x=sqrt2*alpha*r,  D=ln a,  e^B=cos x,  az=sin(x)/sqrt2,  E from UE=-2mu p az (gives av'=0),  f=h^2 tan(x)^2/(2 alpha^2),  w=h tan(x)/(cos(x) sqrt2 alpha)")
    al,bs,m1s=sp.symbols('alpha b_s mu',positive=True); a0=1/sp.sqrt(2*(1-mu**2)*bs**2); hh=2*mu*bs; xx=sp.sqrt(2)*al*r
    azf=sp.sin(xx)/sp.sqrt(2); Yf=sp.cos(xx); fs=hh**2*sp.tan(xx)**2/(2*al**2); ws=hh*sp.tan(xx)/(sp.cos(xx)*sp.sqrt(2)*al)
    Elf=-hh*azf/Yf; avp=Elf+ws*sp.diff(azf,r)                      # E = av'-w az' = -2 mu b az/e^B
    print("    av' =",sp.simplify(avp))
    p0,L0=p,L
    E2,M2=geometry(Yf**2,sp.Symbol('A2',positive=True),fs,ws,field(avp,sp.diff(azf,r)))
    par={L:-(2*mu**2-R(2,3))*bs**2,p:bs*sp.Symbol('A2',positive=True)}
    def sub(q):
        q=q.subs(par).subs(sp.Symbol('A2',positive=True),1/(2*(1-mu**2)*bs**2)); return sp.simplify(sp.simplify(sp.expand_trig(sp.simplify(q))))
    resE=[[sub(E2[i][j]) for j in range(5)] for i in range(5)]
    print('    Einstein: all components vanish:',all(q==0 for row in resE for q in row),'  Maxwell:',[sub(q.subs(sp.sqrt(sp.cos(xx)**2),sp.cos(xx))) for q in M2])
    print('    g_vv =',sp.simplify(-fs+Yf**2*ws**2),' (the horizon generator is null everywhere), g_vz =',sp.simplify(Yf**2*ws))

if part in ('5','all'):
    # orbit-space form, valid also where g_zz<=0:  g=ds^2+G_AB(s)dx^A dx^B+e^{2D}dOmega^2 , F=A_A' ds^dx^A+p vol, x^A=(v,z); coordinates (v,s,z,th,ph) have the orientation of (v,r,z,th,ph)
    print('(5) first integrals in the orbit-space form (V=sqrt(-det G) e^{2D}, K^A_B=(1/2)G^{AC}G_CB\', k=mu p, X=G_vv, Y=G_vz):')
    s_=sp.symbols('s'); Xc=[v,s_,z,th,ph]; Gvv,Gvz,Gzz,Dd,Av,Az,Sq=[sp.Function(n)(s_) for n in ('Gvv','Gvz','Gzz','D','av','az','S')]; dd=lambda h: sp.diff(h,s_)
    g=sp.zeros(5); g[1,1]=1; g[0,0]=Gvv; g[0,2]=g[2,0]=Gvz; g[2,2]=Gzz; g[3,3]=sp.exp(2*Dd); g[4,4]=g[3,3]*sp.sin(th)**2; det=Gvv*Gzz-Gvz**2
    gi=sp.zeros(5); gi[1,1]=1; gi[0,0]=Gzz/det; gi[0,2]=gi[2,0]=-Gvz/det; gi[2,2]=Gvv/det; gi[3,3]=1/g[3,3]; gi[4,4]=1/g[4,4]
    Fm=sp.zeros(5); Fm[1,0]=dd(Av); Fm[0,1]=-Fm[1,0]; Fm[1,2]=dd(Az); Fm[2,1]=-Fm[1,2]; Fm[3,4]=p*sp.sin(th); Fm[4,3]=-Fm[3,4]
    dg=[[[sp.diff(g[a,b],Xc[c]) for c in range(5)] for b in range(5)] for a in range(5)]
    Gam=[[[sum(gi[a,e]*(dg[e][b][c]+dg[e][c][b]-dg[b][c][e]) for e in range(5) if gi[a,e]!=0)/2 for c in range(5)] for b in range(5)] for a in range(5)]
    Ric=lambda b,c: sum(sp.diff(Gam[a][b][c],Xc[a])-sp.diff(Gam[a][b][a],Xc[c])+sum(Gam[a][a][e]*Gam[e][b][c]-Gam[a][c][e]*Gam[e][b][a] for e in range(5)) for a in range(5))
    Fuu=gi*Fm*gi.T; F2=sum(Fm[i,j]*Fuu[i,j] for i in range(5) for j in range(5)); FF=Fm*gi*Fm.T
    Eq=lambda b,c: sp.expand(Ric(b,c)-L*g[b,c]-2*(FF[b,c]-g[b,c]*F2/6))
    def maxw(n):
        return sp.expand(sp.diff(Sq*sp.exp(2*Dd)*Fuu[1,n],s_)-mu/4*sum(sp.LeviCivita(n,a,b,c,e)*Fm[a,b]*Fm[c,e] for (a,b,c,e) in itertools.permutations([i for i in range(5) if i!=n]))/sp.sin(th))
    sec={q:sp.Symbol(str(q.func)+'2') for q in (Gvv,Gvz,Gzz,Dd,Av,Az)}; d2={q.diff(s_,2):sec[q] for q in sec}; Sd=Sq*dd(det)/(2*det)       # S=sqrt(-det G)
    solE=sp.solve([sp.expand(Eq(b,c).subs(d2)) for (b,c) in ((0,0),(0,2),(2,2),(3,3))],[sec[Gvv],sec[Gvz],sec[Gzz],sec[Dd]],dict=True)[0]
    solM=sp.solve([sp.expand(maxw(n).subs(dd(Sq),Sd).subs(d2)) for n in (0,2)],[sec[Av],sec[Az]],dict=True)[0]
    on=lambda e: sp.expand(e.doit()).subs(d2).subs({**solE,**solM}).subs(dd(Sq),Sd)                                    # second derivatives from the field equations
    def zero(e):                                                                                                        # uses S^2=-det G
        n=sp.Poly(sp.expand(sp.fraction(sp.together(e))[0]),Sq); return sp.simplify(sp.expand(sum(c*(Sq if k[0]%2 else 1)*(-det)**(k[0]//2) for k,c in n.terms())))==0
    k=mu*p; V=Sq*sp.exp(2*Dd); Auv=(Gzz*dd(Av)-Gvz*dd(Az))/det; Auz=(-Gvz*dd(Av)+Gvv*dd(Az))/det; q=Auv*dd(Av)+Auz*dd(Az)
    print("    (E9)  (V A'^v-2k az)'=0, (V A'^z+2k av)'=0 :",zero(on(dd(V*Auv-2*k*Az))),zero(on(dd(V*Auz+2*k*Av))),'; other Maxwell components vanish:',all(sp.simplify(maxw(n))==0 for n in (1,3,4)))
    a1,a2=sp.symbols('a1 a2'); im=sp.solve([V*(Gzz*a1-Gvz*a2)/det-2*k*Az,V*(-Gvz*a1+Gvv*a2)/det+2*k*Av],[a1,a2],dict=True)[0]; imp=lambda e: e.subs({dd(Av):im[a1],dd(Az):im[a2]})
    Kzv=(Gvv*dd(Gvz)-Gvz*dd(Gvv))/det/2; Kvz=(Gzz*dd(Gvz)-Gvz*dd(Gzz))/det/2; Kvv=(Gzz*dd(Gvv)-Gvz*dd(Gvz))/det/2; Kzz=(Gvv*dd(Gzz)-Gvz*dd(Gvz))/det/2
    print("    (E10) (V K^z_v-2k av^2)'=0, (V K^v_z+2k az^2)'=0, (V(K^v_v-K^z_z)+4k av az)'=0, given (E9) :",*[zero(imp(on(dd(e)))) for e in (V*Kzv-2*k*Av**2,V*Kvz+2*k*Az**2,V*(Kvv-Kzz)+4*k*Av*Az)])
    print("    (E11) av'=(2k/V)(X az-Y av), given (E9) :",zero(im[a1]-2*k/V*(Gvv*Az-Gvz*Av)),";  (E12) V K^z_v=(e^{2D}/(2S))(Y X'-X Y') :",zero(V*Kzv-sp.exp(2*Dd)*(Gvz*dd(Gvv)-Gvv*dd(Gvz))/(2*Sq)))
    J=sp.symbols('J'); sym=lambda a,b,c,e: Gvv*b+Gvz*e-Gvz*a-Gzz*c                                                      # G_vA K^A_z-G_zA K^A_v with K^v_v=a, K^v_z=b, K^z_v=c, K^z_z=e
    print("    (E13) V^2 q+k J X = -2k V (G_vA K^A_z-G_zA K^A_v) when (E9), (E10) are inserted :",zero(imp(V**2*q+k*J*Gvv)+2*k*V*sym(-4*k*Av*Az/V,(-J/2-2*k*Az**2)/V,2*k*Av**2/V,0)),"; the bracket vanishes :",sp.simplify(sym(Kvv,Kvz,Kzv,Kzz))==0)
    phi=-L+sp.exp(-2*Dd)-R(4,3)*p**2*sp.exp(-4*Dd)
    print("    (E14) (V D')'=V(phi(D)+(2/3)q) :",zero(on(dd(V*dd(Dd))-V*(phi+R(2,3)*q))),";  X'=2K^v_v X+2K^z_v Y :",sp.simplify(dd(Gvv)-2*Kvv*Gvv-2*Kzv*Gvz)==0)
    print("    (E14') av'^2=-k J X^2/V^2+4k^2 e^{-4D} av^2, given (E9) and k J X=-V^2 q :",zero(imp(dd(Av)**2-(q*Gvv+4*k**2*sp.exp(-4*Dd)*Av**2))))
    # limits r->0 of the constants, chart (E1): S=sqrt(f)e^B, d/ds=sqrt(f)d/dr
    Xr=-f+sp.exp(2*B)*w**2; Yr=sp.exp(2*B)*w; Zr=sp.exp(2*B); U=sp.exp(B+2*D); rr=lambda e: sp.simplify(sp.powsimp(sp.expand(e),force=True))
    gz=lambda A,B_: f*U*A*B_                                                                                            # V d/ds -> f U d/dr
    Gi={'vv':-1/f,'vz':w/f,'zz':1/Zr-w**2/f}
    print("    chart (E1): V A'^v=-UE, V A'^z=U(wE+f e^{-2B}P) :",rr(gz(1,Gi['vv']*d(av)+Gi['vz']*d(az))+U*(d(av)-w*d(az)))==0,rr(gz(1,Gi['vz']*d(av)+Gi['zz']*d(az))-U*(w*(d(av)-w*d(az))+f*d(az)/Zr))==0)
    print("    chart (E1): V K^v_z=-(1/2)U e^{2B}w', V K^z_v=(1/2)U(e^{2B}w^2 w'-w f'+f(w'+2wB')), V(K^v_v-K^z_z)=-(1/2)U(X'+2B'(f-w^2e^{2B})) :",rr(gz(R(1,2),Gi['vv']*d(Yr)+Gi['vz']*d(Zr))+U*Zr*d(w)/2)==0,rr(gz(R(1,2),Gi['vz']*d(Xr)+Gi['zz']*d(Yr))-U*(Zr*w**2*d(w)-w*d(f)+f*(d(w)+2*w*d(B)))/2)==0,rr(gz(R(1,2),Gi['vv']*d(Xr)-Gi['zz']*d(Zr))+U*(d(Xr)+2*d(B)*(f-w**2*Zr))/2)==0)
    # the constraint (E1') follows from (a)-(i); B,D,f,az are functions of r, second derivatives from (a),(b),(c),(m), w' and E from (i)
    Qc,Jc=sp.symbols('Q J'); Uu=sp.exp(B+2*D); Ee=(Qc-2*mu*p*az)/Uu; wp=(Jc-4*Qc*az+4*mu*p*az**2)/(Uu*sp.exp(2*B)); Pp=d(az); bb=p**2*sp.exp(-4*D); Ss=d(B)+2*d(D); l_=-L; X1=f*sp.exp(-2*B)*Pp**2; W2=sp.exp(2*B)*wp**2/2
    al=l_+R(2,3)*bb+R(4,3)*Ee**2+W2+R(2,3)*X1; be=l_+R(2,3)*bb-R(2,3)*Ee**2-W2-R(4,3)*X1; ga=l_+sp.exp(-2*D)-R(4,3)*bb-R(2,3)*Ee**2+R(2,3)*X1; mm=-Ee*(wp+2*mu*p/Uu)
    rp={f.diff(r,2):2*al-Ss*d(f),B.diff(r,2):(be-(Ss*f+d(f))*d(B))/f,D.diff(r,2):(ga-(Ss*f+d(f))*d(D))/f,az.diff(r,2):(mm-d(Uu*f*sp.exp(-2*B))/Uu*Pp)*sp.exp(2*B)/f}
    con=d(f)*Ss/2+f*(2*d(B)*d(D)+d(D)**2)-(R(3,2)*l_+sp.exp(-2*D)-bb-Ee**2-W2/2+X1); c1=(2*con+f*(d(Ss)+d(B)**2+2*d(D)**2+2*sp.exp(-2*B)*Pp**2)).subs(rp).doit(); c2=(d(Uu**2*f*con)/Uu**2).doit().subs(rp).doit()
    print("    constraint: 2con+f(S'+B'^2+2D'^2+2e^{-2B}P^2)=0 and (U^2 f con)'=0 by (a)-(i) :",sp.simplify(c1)==0,sp.simplify(sp.expand(sp.powsimp(sp.expand(c2),force=True)))==0)
