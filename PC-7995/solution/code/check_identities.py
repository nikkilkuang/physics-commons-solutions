#!/usr/bin/env python3
"""CAS checks of the pointwise identities used in solution.md (Einstein-Vlasov, Schwarzschild gauge, black hole in the centre).
Notation: q = canonical radial momentum p_r = e^lambda w, <v> = sqrt(1+w^2+L/r^2), eps = e^{-lambda}<v>, x = 1-2m/r."""
import sympy as sp
r,m,q,L,w,u,ut,lam,mu,rho,p,j,ldot = sp.symbols('r m q L w u ut lambda mu rho p j ldot', real=True)
rp=sp.symbols('r',positive=True); Lp=sp.symbols('L',nonnegative=True)
ok=lambda name,e: print(('PASS ' if sp.simplify(e)==0 else 'FAIL ')+name)

# --- field equations (GRS (1.7)-(1.9), solved for the derivatives) ------------------------------------
E2L=sp.exp(2*lam)
mup=E2L*(m/r**2+4*sp.pi*r*p)            # mu'
lap=E2L*(4*sp.pi*r*rho-m/r**2)          # lambda'
lad=-4*sp.pi*r*sp.exp(lam+mu)*j         # lambda-dot
vv=sp.sqrt(1+w**2+L/r**2)
rd=sp.exp(mu-lam)*w/vv
wd=-ldot*w-sp.exp(mu-lam)*mup*vv+sp.exp(mu-lam)*L/(r**3*vv)

# (I1) canonical form: q=e^lambda w, H=e^mu sqrt(1+e^{-2lam}q^2+L/r^2); check rdot=dH/dq, qdot=-dH/dr
lamf,muf=sp.Function('lamf')(r),sp.Function('muf')(r)
H=sp.exp(muf)*sp.sqrt(1+sp.exp(-2*lamf)*q**2+L/r**2)
sub=lambda e: e.subs({sp.Derivative(lamf,r):lap,sp.Derivative(muf,r):mup}).subs({lamf:lam,muf:mu}).subs(q,sp.exp(lam)*w)
ok('I1a rdot = dH/dq', sub(sp.diff(H,q))-rd)
qd=sp.exp(lam)*((ldot+lap*rd)*w+wd)
ok('I1b qdot = -dH/dr', sp.expand(sp.simplify((sub(-sp.diff(H,r))-qd))))

# (I2) d eps/dt = 4 pi r e^mu [ j(<v>+w^2/<v>) - (rho+p) w ]
eps_dot=sp.exp(-lam)*(-(ldot+lap*rd)*vv+(w*wd-L/r**3*rd)/vv)
ok('I2 eps-dot', sp.simplify((eps_dot-4*sp.pi*r*sp.exp(mu)*(j*(vv+w**2/vv)-(rho+p)*w)).subs(ldot,lad)))

# (I3) pair form: contribution of a particle with velocity ut=wt/<vt>: jt=<vt>ut, rhot=<vt>, pt=<vt>ut^2
V,Vt=sp.symbols('V Vt',positive=True)
ok('I3 pair form of eps-dot', (V*(1+u**2)*(Vt*ut)-(Vt+Vt*ut**2)*V*u)-V*Vt*(ut-u)*(1-u*ut))

# (I4) rapidity: w=N sinh th, <v>=N cosh th, N^2=1+L/r^2:  th-dot = -ldot tanh th - e^{mu-lam}(mu' - L/(r(r^2+L)))
th=sp.symbols('theta',real=True); N=sp.sqrt(1+L/r**2)
Np=sp.diff(N,r)
w_=N*sp.sinh(th); v_=N*sp.cosh(th)
rd_=sp.exp(mu-lam)*sp.tanh(th)
wd_=-ldot*w_-sp.exp(mu-lam)*mup*v_+sp.exp(mu-lam)*L/(r**3*v_)
thd=(wd_-Np*rd_*sp.sinh(th))/(N*sp.cosh(th))
target=-ldot*sp.tanh(th)-sp.exp(mu-lam)*(mup-L/(r*(r**2+L)))
ok('I4 theta-dot', sp.simplify((thd-target).rewrite(sp.exp)))
# matter part of theta-dot: 4 pi r e^{mu+lam}(j tanh th - p) = sum over partners of <vt> ut (u-ut)
ok('I4b pair form', (Vt*ut)*u-Vt*ut**2-Vt*ut*(u-ut))

# (I5) mass equation: m-dot = -4 pi r^2 e^{mu-lam} j from lambda-dot, with e^{-2lam}=1-2m/r
mdot=sp.symbols('mdot')
ok('I5 m-dot', sp.simplify((-2*lad*sp.exp(-2*lam)*(-r/2)) + 4*sp.pi*r**2*sp.exp(mu-lam)*j))

# (I6) e(r,q,L;m)=sqrt(x)sqrt(1+x q^2+L/r^2): first and second m-derivative
x=1-2*m/r
e=sp.sqrt(x)*sp.sqrt(1+x*q**2+L/r**2)
wq=sp.sqrt(x)*q; vq=sp.sqrt(1+x*q**2+L/r**2)
e2=x*(1+L/r**2+x*q**2)                  # e^2 is polynomial in m: e_m=(e^2)_m/(2e), e_mm=((e^2)_mm/2-e_m^2)/e; multiply by e, e^3
ok('I6a de/dm = -(1/r) x^{-1/2} (<v>+w^2/<v>) = -(N^2+2 x q^2)/(r e)', sp.expand(sp.diff(e2,m)/2+(1+L/r**2+2*x*q**2)/r))
ok('I6a de/dm, first form of the label, directly from e; e^2 is the polynomial used in the line above', sp.simplify(sp.diff(e,m)+(vq+wq**2/vq)/(r*sp.sqrt(x)))+sp.simplify(e**2-e2)**2)
ok('I6b d2e/dm2 = -N^4/(r^2 e^3)', sp.expand(sp.diff(e2,m,2)/2*e2-(sp.diff(e2,m)/2)**2+(1+L/r**2)**2/r**2))
Nn,qq=sp.symbols('N q_',positive=True); xx=sp.symbols('x',positive=True)
ok('I6c |d ln e/dm| <= 2/(r x): 2(N^2+x q^2)-(N^2+2 x q^2) = N^2 >= 0', 2*(Nn**2+xx*qq**2)-(Nn**2+2*xx*qq**2)-Nn**2)
ok('I6d mass derivative of the shell source: 4 pi^2 dq dL = 4 pi r^2 e^lambda dv, so the integral is -4 pi r e^{2 lambda}(rho+p)',
   (4*sp.pi*r**2*sp.exp(lam))*(-sp.exp(lam)/r)*(rho+p)+4*sp.pi*r*sp.exp(2*lam)*(rho+p))

# (I7) q-dot = pair exchange + F, solution.md (3.6): matter part 4 pi r e^{mu+2lam}(rho w^2/<v> - p <v>), partner has rho=<vt>, p=<vt>ut^2
Sq=-sp.exp(mu+2*lam)*m/r**2*(vv+w**2/vv)+sp.exp(mu)*L/(r**3*vv)
ok('I7a q-dot = matter part + F', sp.simplify(sp.expand(sp.simplify(qd.subs(ldot,lad)-(4*sp.pi*r*sp.exp(mu+2*lam)*(rho*w**2/vv-p*vv)+Sq)))))
ok('I7b pair form of the matter part of q-dot', Vt*V*u**2-Vt*ut**2*V-V*Vt*(u**2-ut**2))

# (I8) Schwarzschild: (ln Psi_L)' = M/(r(r-2M)) - L/(r(r^2+L)) and >= (3M-r)/(r(r-2M)) for all L>=0
M=sp.symbols('M',positive=True)
Psi=sp.sqrt(1-2*M/r)*sp.sqrt(1+L/r**2)
ok('I8a (ln Psi)prime', sp.simplify(sp.diff(sp.log(Psi),r)-(M/(r*(r-2*M))-L/(r*(r**2+L)))))
ok('I8b difference to the L->oo bound = r/(r^2+L) >= 0', sp.simplify((M/(r*(r-2*M))-L/(r*(r**2+L)))-(3*M-r)/(r*(r-2*M))-r/(r**2+L)))

sL=(L-sp.sqrt(L**2-12*M**2*L))/(2*M); rL=(L+sp.sqrt(L**2-12*M**2*L))/(2*M)
ok('I8c (ln Psi)prime = M(s_L-r)(r_L-r)/(r(r-2M)(r^2+L))', sp.simplify((M/(r*(r-2*M))-L/(r*(r**2+L)))-sp.expand(M*(sL-r)*(rL-r))/(r*(r-2*M)*(r**2+L))))

# (I9) covariant form used in Section 7: Hess r = (m/r^2) g - 4 pi r (T - g tr T) on the quotient -Omega^2 du dv,
# compared with the null equations of gr-qc/0411075 (evol1),(constr1),(constr2)
Om,ru,rv,Tuu,Tuv,Tvv,R=sp.symbols('Omega r_u r_v T_uu T_uv T_vv R',real=True)
guv=-Om**2/2; trT=2*Tuv/guv; mH=R/2*(1+4*ru*rv/Om**2)
ruv=-Om**2/(4*R)-ru*rv/R+4*sp.pi*R*Tuv                    # d_u d_v r
ok('I9a uv-component', ruv-((mH/R**2)*guv-4*sp.pi*R*(Tuv-guv*trT)))
ok('I9b uu-component (Omega^2 d_u(Omega^-2 d_u r) = -4 pi r T_uu)', Om**2*(-4*sp.pi*R*Tuu/Om**2)-(0-4*sp.pi*R*(Tuu-0)))
# geodesic equation on the quotient: p^b nabla_b p^u = (L/r^3) nabla^u r; gr-qc/0411075 (vlasoveq) has -2 Omega^-2 r r_v gamma p^A p^B with gamma p^A p^B = L/r^4
ok('I9c geodesic force', (L/R**3)*(rv/guv)-(-2/Om**2*R*rv*L/R**4))
# (7.5): p^a p^b Hess r + (L/r^3)|grad r|^2 with g(p,p)=-(1+L/r^2)
TT,tr=sp.symbols('Tpp trT'); N2=1+L/R**2; mm=sp.symbols('mm')
ok('I9d r-double-dot formula (7.5)', (mm/R**2)*(-N2)-4*sp.pi*R*(TT+N2*tr)+(L/R**3)*(1-2*mm/R)-(-mm/R**2+(L/R**4)*(R-3*mm)-4*sp.pi*R*(TT+N2*tr)))

# (I10) Lemma 4.3 and the formula for F/eps used in (4.11)
ok('I10a pair form of (ln eps)-dot: (ut-u)(1-u ut) = (ut-u) - u ut (ut-u)', (ut-u)*(1-u*ut)-((ut-u)-u*ut*(ut-u)))
ok('I10b flux measure: 4 pi^2 e^{mu-lam} dq~ dL~ = 4 pi r^2 e^mu dv~  (dq=e^lam dw, dv=pi/r^2 dw dL)', 4*sp.pi**2*sp.exp(mu-lam)*sp.exp(lam)-4*sp.pi*r**2*sp.exp(mu)*(sp.pi/r**2))
ok('I10c E-dot = -(m-dot + m-prime r-dot) = 4 pi r^2 e^{mu-lam}(j - u rho)', -(-4*sp.pi*r**2*sp.exp(mu-lam)*j+4*sp.pi*r**2*rho*sp.exp(mu-lam)*u)-4*sp.pi*r**2*sp.exp(mu-lam)*(j-u*rho))
ok('I10d F/eps = e^{mu+lam}[-(e^{2 lam} m/r^2)(1+u^2) + (L/r^3)/<v>^2]', sp.expand(sp.simplify(Sq/(sp.exp(-lam)*vv)-sp.exp(mu+lam)*(-sp.exp(2*lam)*m/r**2*(1+w**2/vv**2)+L/(r**3*vv**2)))))
ok('I10e (L/r^2)/<v>^2 = 1 - u^2 - 1/<v>^2', L/r**2/vv**2-(1-w**2/vv**2-1/vv**2))

# (I9e-h) null-coordinate identities of Section 7: 1-2m/r=-4 Om^-2 r_u r_v, (7.1),(7.2), momentum p^u,p^v with Om^2 p^u p^v=1+L/r^2=N2
pu,pv,Tuu_,Tuv_,Tvv_=sp.symbols('p_u p_v T1 T2 T3',positive=True); X=-4*ru*rv/Om**2
eloc=pv*rv-pu*ru; rdot_=pu*ru+pv*rv
ok('I9e local energy: eps^2 = rdot^2 + (1-2m/r)(1+L/r^2)', sp.expand(eloc**2-rdot_**2-X*Om**2*pu*pv))
ok('I9f flux: with T_ab=p_a p_b (p_u=-Om^2 p^v/2, p_v=-Om^2 p^u/2) d_v m = 2 pi r^2 Om^2 p^u eps',
   sp.expand(8*sp.pi*R**2/Om**2*((Om**4/4*pu*pv)*rv-(Om**4/4*pu**2)*ru)-2*sp.pi*R**2*Om**2*pu*eloc))
# kappa = r_v/(1-2m/r) = -Om^2/(4 r_u); d_u ln kappa = -d_u(Om^-2 r_u)/(Om^-2 r_u) = 4 pi r T_uu / r_u;  T_uu part of d_u m = 2 pi r^2 T_uu (1-2m/r)/r_u
ok('I9g (7.3): 4 pi r T_uu/r_u = [T_uu part of d_u m] * 2/(r(1-2m/r))', 4*sp.pi*R*Tuu_/ru-(-8*sp.pi*R**2/Om**2*Tuu_*rv)*2/(R*X))
ok('I9h grad r = -2 Om^-2 (r_u d_v + r_v d_u): both terms of dr are equal and |grad r|^2 = 1-2m/r', sp.expand((-2/Om**2*ru)*rv+(-2/Om**2*rv)*ru-X))

# (I11) Section 2: form (2.1) of w-dot, momentum law (2.2) for j, total-derivative form (2.3), algebra of the momentum bound
mu_p,ld_,jp,pp,Xi=sp.symbols('mu_p ldot_ j_p p_p Xi',real=True)
wd_g=-ld_*w-sp.exp(mu-lam)*mu_p*vv+sp.exp(mu-lam)*L/(r**3*vv)
ok('I11a (2.1): w-dot = 4 pi r e^{lam+mu}(jw-p<v>) - e^{lam+mu}(m/r^2)<v> + e^{mu-lam}L/(r^3<v>)', sp.simplify(wd.subs(ldot,lad)-(4*sp.pi*r*sp.exp(lam+mu)*(j*w-p*vv)-sp.exp(lam+mu)*m/r**2*vv+sp.exp(mu-lam)*L/(r**3*vv))))
# per particle, after integration by parts in w: d_t j + e^{mu-lam} p' = int [ d_w(w w-dot) + e^{mu-lam} r^2 d_r(r^-2 w^2/<v>) ] f dv ; the d_r f terms cancel
ok('I11b the terms with d_r f cancel', -w*rd+sp.exp(mu-lam)*w**2/vv)
ok('I11c (2.2): Xi = -e^{mu-lam}[(2/r)(p-p_T)+mu-prime(rho+p)] - 2 lambda-dot j', sp.diff(w*wd_g,w)+sp.exp(mu-lam)*(-2/r*w**2/vv+sp.diff(w**2/vv,r))
   -(-sp.exp(mu-lam)*(2/r*(w**2/vv-L/r**2/(2*vv))+mu_p*(vv+w**2/vv))-2*ld_*w))
ok('I11d (2.3): 4 pi r e^{lam+mu}(j-prime w - p-prime <v>) = 4 pi r e^{2 lam}<v>(dj/dt - Xi)', 4*sp.pi*r*sp.exp(lam+mu)*(jp*w-pp*vv)-4*sp.pi*r*sp.exp(2*lam)*vv*((-sp.exp(mu-lam)*pp+Xi+rd*jp)-Xi))
wt_,Lt_=sp.symbols('w_t L_t',real=True); vt_=sp.sqrt(1+wt_**2+Lt_/r**2)
ok('I11e (w<v~>)^2-(w~<v>)^2 = w^2(1+L~/r^2)-w~^2(1+L/r^2)', w**2*vt_**2-wt_**2*vv**2-(w**2*(1+Lt_/r**2)-wt_**2*(1+L/r**2)))

# (I12) Section 7.6 in the Kruskal spacetime of mass M: r(U,V) defined by U V = (1-r/2M) e^{r/2M}, Omega^2 = 32 M^3 e^{-r/2M}/r (metric -Omega^2 dU dV)
rK,UU,VV,MK=sp.symbols('r_K U V M_K',positive=True); fr=sp.exp(rK/(2*MK))*(1-rK/(2*MK)); frp=sp.diff(fr,rK)
rU=VV/frp; rV=UU/frp; Om2=32*MK**3*sp.exp(-rK/(2*MK))/rK
dU=lambda e: sp.diff(e,UU)+sp.diff(e,rK)*rU; dV=lambda e: sp.diff(e,VV)+sp.diff(e,rK)*rV
UVrel=lambda e: sp.simplify(sp.expand(sp.simplify(e)).subs(UU,fr/VV))
ok('I12a r_UV = -Omega^2/(4r) - r_U r_V/r in Kruskal', UVrel(dV(rU)+Om2/(4*rK)+rU*rV/rK))
ok('I12b r_VV = 2 (ln Omega)_V r_V in Kruskal (vacuum Raychaudhuri)', UVrel(dV(rV)-sp.diff(sp.log(Om2),rK)*rV*rV))
ok('I12b r_UU = 2 (ln Omega)_U r_U in Kruskal', UVrel(dU(rU)-sp.diff(sp.log(Om2),rK)*rU*rU))
ok('I12c (ln Omega)_UV = Omega^2/(4r^2) + r_U r_V/r^2 in Kruskal', UVrel(dV(sp.diff(sp.log(Om2),rK)/2*rU)-Om2/(4*rK**2)-rU*rV/rK**2))

# (I13) Section 2: after inserting (1.2), (1.3) the field equation GRS (1.10), with q_f = p_T, is 4 pi r e^{lam-mu} times the momentum law (2.2)
tt,rr=sp.symbols('t_ r_',positive=True); Mu,La,Mf,Rho,Pf,Jf,PT=[sp.Function(n)(tt,rr) for n in ('mu_','lam_','m_','rho_','p_','j_','pT_')]
Mup=sp.exp(2*La)*(Mf/rr**2+4*sp.pi*rr*Pf); Lap=sp.exp(2*La)*(4*sp.pi*rr*Rho-Mf/rr**2); Lat=-4*sp.pi*rr*sp.exp(La+Mu)*Jf; Mut=sp.Symbol('mu_t')
sub_r=lambda e: sp.diff(e,rr).subs({sp.diff(Mu,rr):Mup,sp.diff(La,rr):Lap,sp.diff(Mf,rr):4*sp.pi*rr**2*Rho})
sub_t=lambda e: sp.diff(e,tt).subs({sp.diff(Mu,tt):Mut,sp.diff(La,tt):Lat})
lhs=sp.exp(-2*La)*(sub_r(Mup)+(Mup-Lap)*(Mup+1/rr))-sp.exp(-2*Mu)*(sub_t(Lat)+Lat*(Lat-Mut))-8*sp.pi*PT
law=sp.diff(Jf,tt)+sp.exp(Mu-La)*sp.diff(Pf,rr)+sp.exp(Mu-La)*(2/rr*(Pf-PT)+Mup*(Rho+Pf))+2*Lat*Jf
ok('I13 GRS (1.10) = 4 pi r e^{lam-mu} (2.2)', sp.simplify((lhs-4*sp.pi*rr*sp.exp(La-Mu)*law).subs(Mf,rr/2*(1-sp.exp(-2*La)))))

# (I14) Lemma 7.6: motion in null coordinates with tau=u+v as parameter, p^u=(N/Om)e^-vt, p^v=(N/Om)e^vt, N^2=1+L/r^2; geodesic equation as in I9c
uN,vN,vt,LN=sp.symbols('u_N v_N vartheta L_N',real=True); rN,wN=sp.Function('rN',positive=True)(uN,vN),sp.Function('wN',real=True)(uN,vN)   # wN = ln Omega
NN=sp.sqrt(1+LN/rN**2); pU=NN*sp.exp(-wN-vt); pV=NN*sp.exp(-wN+vt)
along=lambda e,vtd: pU*sp.diff(e,uN)+pV*sp.diff(e,vN)+vtd*sp.diff(e,vt)
vtd=(pU+pV)*(sp.exp(-vt)*sp.diff(wN+sp.log(NN),uN)-sp.exp(vt)*sp.diff(wN+sp.log(NN),vN))/(sp.exp(vt)+sp.exp(-vt))       # d vartheta/ds = (d tau/ds) * right side of (7.8)
ok('I14a (7.8), component p^u', along(pU,vtd)+2*sp.diff(wN,uN)*pU**2+2*sp.exp(-2*wN)*LN/rN**3*sp.diff(rN,vN))
ok('I14b (7.8), component p^v', along(pV,vtd)+2*sp.diff(wN,vN)*pV**2+2*sp.exp(-2*wN)*LN/rN**3*sp.diff(rN,uN))

# (I15) Section 7: (7.1), (7.2), (7.7) derived from the Einstein tensor of -Omega^2 du dv + r^2 (d theta^2 + sin^2 theta d phi^2), with T := G/(8 pi)
u4,v4,th4,ph4=sp.symbols('u_4 v_4 theta_4 phi_4',real=True); X4=[u4,v4,th4,ph4]; O4=sp.Function('O4',positive=True)(u4,v4); r4=sp.Function('r4',positive=True)(u4,v4)
g4=sp.zeros(4); g4[0,1]=g4[1,0]=-O4**2/2; g4[2,2]=r4**2; g4[3,3]=r4**2*sp.sin(th4)**2; h4=g4.inv(); D4=sp.diff; I4=range(4)
Ga=[[[sum(h4[a,d]*(D4(g4[d,b],X4[c])+D4(g4[d,c],X4[b])-D4(g4[b,c],X4[d])) for d in I4)/2 for c in I4] for b in I4] for a in I4]
Rc=sp.Matrix(4,4,lambda b,c: sp.simplify(sum(D4(Ga[a][b][c],X4[a])-D4(Ga[a][b][a],X4[c])+sum(Ga[a][a][d]*Ga[d][b][c]-Ga[a][c][d]*Ga[d][b][a] for d in I4) for a in I4)))
T4=((Rc-g4*sum(h4[a,b]*Rc[a,b] for a in I4 for b in I4)/2)/(8*sp.pi)).applyfunc(sp.simplify); m4=r4/2*(1+4*D4(r4,u4)*D4(r4,v4)/O4**2)
ok('I15a (7.1), u', D4(D4(r4,u4)/O4**2,u4)+4*sp.pi*r4*T4[0,0]/O4**2)
ok('I15b (7.1), v', D4(D4(r4,v4)/O4**2,v4)+4*sp.pi*r4*T4[1,1]/O4**2)
ok('I15c (7.2), u', D4(m4,u4)-8*sp.pi*r4**2/O4**2*(T4[0,1]*D4(r4,u4)-T4[0,0]*D4(r4,v4)))
ok('I15d (7.2), v', D4(m4,v4)-8*sp.pi*r4**2/O4**2*(T4[0,1]*D4(r4,v4)-T4[1,1]*D4(r4,u4)))
ok('I15e (7.7), r', D4(r4,u4,v4)+O4**2/(4*r4)+D4(r4,u4)*D4(r4,v4)/r4-4*sp.pi*r4*T4[0,1])
ok('I15f (7.7), ln Omega', D4(sp.log(O4),u4,v4)-O4**2/(4*r4**2)-D4(r4,u4)*D4(r4,v4)/r4**2+4*sp.pi*T4[0,1]+sp.pi*O4**2/r4**2*(T4[2,2]+T4[3,3]/sp.sin(th4)**2))

# (I16) Lemma 7.6: weights of the matter terms in (7.7), T_ab = int p_a p_b f d^3p/p^0, and the integration by parts (7.9), written as a divergence identity
aN=wN+sp.log(NN); fN=sp.Function('f_N')(uN,vN,vt); LP=sp.Symbol('L_P',positive=True); nP=sp.sqrt(1+LP/R**2)
p1_,pt2_,p0_=nP*sp.sinh(vt),LP/R**2,nP*sp.cosh(vt)                      # radial momentum, |p_perp|^2 and energy in an orthonormal frame; d^3p = pi dp^1 d|p_perp|^2
ok('I16a d^3p/p^0 = (pi/r^2) d vartheta dL', sp.pi*sp.Matrix([[sp.diff(p1_,vt),sp.diff(p1_,LP)],[sp.diff(pt2_,vt),sp.diff(pt2_,LP)]]).det()/p0_-sp.pi/R**2)
Tuv7=sp.pi/R**2*(Om**2/2*nP/Om*sp.exp(vt))*(Om**2/2*nP/Om*sp.exp(-vt)); W7=sp.pi**2*Om**2/R**2*(1+2*LP/R**2)      # p_u=-(Om^2/2)p^v, p_v=-(Om^2/2)p^u, gamma^AB p_A p_B = L
ok('I16b 4 pi r T_uv = (pi^2 Omega^2/r) int nu^2 f', 4*sp.pi*R*Tuv7-sp.pi**2*Om**2/R*nP**2)
ok('I16c 4 pi T_uv + (pi Omega^2/r^2) gamma^AB T_AB = int W f', 4*sp.pi*Tuv7+sp.pi*Om**2/R**2*(sp.pi/R**2*LP)-W7)
WN=sp.pi**2*sp.exp(2*wN)/rN**2*(1+2*LN/rN**2); Dd=sp.diff
ok('I16d weight W and exponent alpha in (7.9) are those of I16c and (7.8)', (W7.subs({Om:sp.exp(wN),R:rN,LP:LN})-WN)**2+sp.expand_log(sp.log(pU*pV)/2+wN-(aN-wN),force=True)**2)
Vl=sp.exp(-vt)*Dd(fN,uN)+sp.exp(vt)*Dd(fN,vN)+(sp.exp(-vt)*Dd(aN,uN)-sp.exp(vt)*Dd(aN,vN))*Dd(fN,vt)                  # Vlasov operator from (7.8)
ok('I16d (7.9)', sp.expand(Dd(WN*fN,uN)+Dd(WN*sp.exp(2*vt)*fN,vN)+Dd(WN*(Dd(aN,uN)-sp.exp(2*vt)*Dd(aN,vN))*fN,vt)
   -(Dd(WN,uN)+sp.exp(2*vt)*(Dd(WN,vN)-2*WN*Dd(aN,vN)))*fN-WN*sp.exp(vt)*Vl))
