"""F. The conserved pairing behind the growth of alphabar (solution.md, section 11). |a| = M = 1.
F = f1 (n^l + m^mb) + f2 l^m + f0 mb^n is the self-dual Maxwell form.  With V = e^{i w t - i m phi} h(y) S(theta), h and S separated
solutions, int V L(chi u) = const * int A_V ^ d(chi F), A_V = P n + Q mb.  All identities are identities of rational functions in
(r, cos, sin, omega, m, lambda) and in independent jet symbols; they are tested at random points with 40 digits (residual < 1e-30).
(F1) n^dF, mb^dF reproduce (3.43), (3.41); (F2) mb^n^(...) : A_V does not see f0; (F3) dA_V has no self-dual part on shell;
(F4) dA_V(nn,mm) = const * kappa * nn(De^{-1} nn rho) S; (F5) this vanishes only if (lambda-1/4)^2 + 4 w (m-w) = 0;
(F6) the Teukolsky operator from the residuals of (3.41), (3.43); (F7) l^dF, m^dF reproduce (3.42), (3.40), and the normalisation of
upsilon, alpha^{[+-1]} from the definitions of the paper: upsilon = kappa^2 f1 is one half of (3.39) as printed."""
import sympy as sp, random, mpmath as mp
mp.mp.dps=40; random.seed(5)
r,c,s,w,m,lam=sp.symbols('r c s omega m lambda'); I=sp.I; rt2=sp.sqrt(2)
De=(r-1)**2; Sg=r**2+c**2; ka=r-I*c; kb=r+I*c; x=r-1; cot=c/s
R=sp.symbols('R0:4'); T=sp.symbols('T0:4'); f=[sp.symbols('f%d_:3'%i) for i in range(3)]
def d_r(e): return sp.diff(e,r)+sum(sp.diff(e,R[i])*R[i+1] for i in range(3))+sum(sp.diff(e,g[0])*g[1] for g in f)
def d_th(e): return -s*sp.diff(e,c)+c*sp.diff(e,s)+sum(sp.diff(e,T[i])*T[i+1] for i in range(3))+sum(sp.diff(e,g[0])*g[2] for g in f)
class Mode:
    def __init__(q_,q,p): q_.q,q_.p=q,p
    def d(q_,e,k): return I*q_.q*e if k==0 else d_r(e) if k==1 else d_th(e) if k==2 else I*q_.p*e
def wedge(a,b):
    o={}
    for i1,va in a.items():
        for i2,vb in b.items():
            idx=i1+i2
            if len(set(idx))<len(idx): continue
            sg=1
            for i in range(len(idx)):
                for j in range(i+1,len(idx)):
                    if idx[i]>idx[j]: sg=-sg
            k=tuple(sorted(idx)); o[k]=o.get(k,0)+sg*va*vb
    return o
def add(*fs):
    o={}
    for g in fs:
        for k,v in g.items(): o[k]=o.get(k,0)+v
    return o
mul=lambda q,a:{k:q*v for k,v in a.items()}
def ext(a,M):
    o={}
    for k,v in a.items():
        for i in range(4):
            if i not in k: o=add(o,wedge({(i,):M.d(v,i)},{k:1}))
    return o
syms=[r,c,s,w,m,lam,*R,*T,*[q for g in f for q in g]]
def pts(n=4):
    for _ in range(n):
        th=random.uniform(.3,2.8); v={r:mp.mpf(random.uniform(1.3,6)),c:mp.cos(th),s:mp.sin(th),w:mp.mpf(random.uniform(-2,2)),m:mp.mpf(random.randint(-3,3)),lam:mp.mpf(random.uniform(1,9))}
        for q in syms[6:]: v[q]=mp.mpc(random.uniform(-1,1),random.uniform(-1,1))
        yield [v[q] for q in syms]
P0=list(pts())
def zero(e,scale=None):
    g=sp.lambdify(syms,e,'mpmath'); return max(abs(g(*p)) for p in P0)<mp.mpf(10)**-28
ok=True
def chk(n,b):
    global ok; ok&=bool(b); print(('PASS ' if b else 'FAIL ')+n,flush=True)
# coframe, signature (+,-,-,-)
l={(0,):1,(1,):-Sg/De,(3,):-s**2}; n={(0,):De/(2*Sg),(1,):sp.Rational(1,2),(3,):-De*s**2/(2*Sg)}
mm={(0,):I*s/(rt2*kb),(2,):-Sg/(rt2*kb),(3,):-I*(r**2+1)*s/(rt2*kb)}; mb={(0,):-I*s/(rt2*ka),(2,):-Sg/(rt2*ka),(3,):I*(r**2+1)*s/(rt2*ka)}
lv=[r**2+1,De,0,1]; nv=[r**2+1,-De,0,1]; mv=[I*s,0,1,I/s]; mbv=[-I*s,0,1,-I/s]
ctr=lambda a,v,q:sum(a.get((i,),0)*v[i] for i in range(4))*q
fl,fn,fmv,fmb=1/De,1/(2*Sg),1/(rt2*kb),1/(rt2*ka)
chk('F0 l.n = 1, m.mb = -1, all other products 0',all(zero(e) for e in (ctr(l,nv,fn)-1,ctr(n,lv,fl)-1,ctr(mm,mbv,fmb)+1,ctr(mb,mv,fmv)+1,ctr(l,lv,1),ctr(n,nv,1),ctr(mm,mv,1),ctr(mb,mbv,1),ctr(l,mv,1),ctr(l,mbv,1),ctr(n,mv,1),ctr(n,mbv,1),ctr(mm,lv,1),ctr(mm,nv,1),ctr(mb,lv,1),ctr(mb,nv,1))))
g=sp.zeros(4); g[0,0]=-(1-2*r/Sg); g[0,3]=g[3,0]=-2*r*s**2/Sg; g[3,3]=((r**2+1)**2-De*s**2)*s**2/Sg; g[1,1]=Sg/De; g[2,2]=Sg
low=lambda v,q:[-q*sum(g[i,j]*v[j] for j in range(4)) for i in range(4)]
chk('F0 the coframe is the metric dual of the frame',all(zero(u-a.get((i,),0)) for a,v,q in ((l,lv,fl),(n,nv,fn),(mm,mv,fmv),(mb,mbv,fmb)) for i,u in enumerate(low(v,q))))
nn=lambda e,M:(r**2+1)*M.d(e,0)-De*d_r(e)+M.d(e,3); ll=lambda e,M:(r**2+1)*M.d(e,0)+De*d_r(e)+M.d(e,3)
md=lambda e,M:d_th(e)+I/s*M.d(e,3)+I*s*M.d(e,0); mbd=lambda e,M:d_th(e)-I/s*M.d(e,3)-I*s*M.d(e,0)
W1=add(wedge(n,l),wedge(mm,mb)); W2=wedge(l,mm); W0=wedge(mb,n); vol=(0,1,2,3)
vv=sp.lambdify(syms,wedge(wedge(n,l),wedge(mm,mb))[vol]/(I*Sg*s),'mpmath'); print('   (n^l^m^mb)/(i Sigma sin) at random points:',[mp.nstr(vv(*q),12) for q in P0])
chk('F0 n^l^m^mb = i Sigma sin(theta) dt dr dth dphi',zero(wedge(wedge(n,l),wedge(mm,mb))[vol]-I*Sg*s))
fm=Mode(-w,m); dF=ext(add(mul(f[1][0],W1),mul(f[2][0],W2),mul(f[0][0],W0)),fm)
# ups = kappa^2 f1, alpha^{[-1]} = u2 kappa^2 f2, B = alpha^{[-1]}/kappa;  J1, J3 = (3.41), (3.43) as residuals
for u2 in (sp.Integer(1),sp.Integer(2),sp.Rational(1,2),-sp.Integer(1),-sp.Integer(2),-sp.Rational(1,2)):
    ups=ka**2*f[1][0]; B=u2*ka*f[2][0]
    J1=mbd(ups,fm)-ka**2/(rt2*De)*ll(B,fm); J3=nn(ups,fm)-ka**2/rt2*(md(B,fm)+cot*B); q3=I*s/(2*ka**2); q1=I*Sg*s/(rt2*ka**3)
    if zero(wedge(n,dF)[vol]-q3*J3): break
else: chk('identification of alpha^{[-1]}',False)
print('   alpha^{[-1]} = %s kappa^2 f2, upsilon = kappa^2 f1'%u2)
chk('F1 n ^dF = (i s/2 kappa^2) J3 vol',zero(wedge(n,dF)[vol]-q3*J3)); chk('F1 mb^dF = (i Sigma s/sqrt2 kappa^3) J1 vol',zero(wedge(mb,dF)[vol]-q1*J1))
# F7: the same for (3.40), (3.42) with alpha^{[+1]} = f0; the factors are read off from one coefficient
J2=md(ups,fm)-ka**2/(rt2*De)*nn(De*f[0][0]/ka,fm); J4=ll(ups,fm)-De*ka**2/rt2*(mbd(f[0][0]/ka,fm)+cot*f[0][0]/ka)
for nm,fo,J in (('l ^dF ~ (3.42)',l,J4),('m ^dF ~ (3.40)',mm,J2)):
    v=f[1][1] if J is J4 else f[1][2]; W=wedge(fo,dF)[vol]; q=sp.simplify(sp.diff(W,v)/sp.diff(J,v)); print('   factor:',sp.factor(q.subs(s**2,1-c**2))); chk('F7 '+nm+', alpha^{[+1]} = f0, upsilon = kappa^2 f1',zero(W-q*J))
# F7: the definitions of the paper for a real field F = calF + c.c.: rho = F(e3,e4)/2, sigma = F(e1,e2), rho^ = (r^2-c^2)rho-2rc sigma, sigma^ = 2rc rho+(r^2-c^2)sigma, (3.28)
def num(p):
    v=dict(zip(syms,p)); ev=lambda e:mp.mpmathify(sp.lambdify(syms,e,'mpmath')(*p)); f0,f1_,f2_=[v[g_[0]] for g_ in f]
    val2=lambda a,b:sum(co*(ev(W.get((i_,j_),0))) *(a[i_]*b[j_]-a[j_]*b[i_]) for co,W in ((f1_,W1),(f2_,W2),(f0,W0)) for i_ in range(4) for j_ in range(i_+1,4))
    FF=lambda a,b:val2(a,b)+mp.conj(val2([mp.conj(q_) for q_ in a],[mp.conj(q_) for q_ in b]))       # F = calF + conj(calF) on complex vectors
    E4=[ev(q_/Sg) for q_ in lv]; E3=[ev(q_/De) for q_ in nv]; M_c=[ev(q_/kb) for q_ in mv]; Mb_c=[ev(q_/ka) for q_ in mbv]; k_=ev(ka); r_,c_=v[r],v[c]
    rho=FF(E3,E4)/2; sig=mp.mpc(0,.5)*FF(M_c,Mb_c); rh=(r_**2-c_**2)*rho-2*r_*c_*sig; sh=2*r_*c_*rho+(r_**2-c_**2)*sig
    ap=-ev(Sg)/mp.sqrt(2)*FF(M_c,E4)/ev(De); am=ev(De)*k_**2/(mp.sqrt(2)*ev(Sg))*FF(Mb_c,E3)
    return abs(mp.im(rho))+abs(mp.im(sig)),abs(-rh+mp.mpc(0,1)*sh-2*k_**2*f1_),abs(ap-f0),abs(am-2*k_**2*f2_)
N7=[num(p_) for p_ in P0]; tiny=mp.mpf(10)**-28
chk('F7 rho, sigma real for F = calF + c.c.',all(q_[0]<tiny for q_ in N7)); chk('F7 -rho^+i sigma^ = 2 kappa^2 f1: (3.39) as printed is twice the upsilon of (3.40)-(3.43)',all(q_[1]<tiny for q_ in N7))
chk('F7 (3.28): alpha^{[+1]} = f0, alpha^{[-1]} = 2 kappa^2 f2',all(q_[2]<tiny and q_[3]<tiny for q_ in N7))
vm=Mode(w,-m); wt=R[0]*T[0]/ka
P=-2*rt2*I*ka**2/De*(mbd(wt,vm)+cot*wt); Q=2*I*ka**3/(Sg*De)*nn(wt,vm)
AV=add(mul(P,n),mul(Q,mb))
chk('F2 (P n + Q mb)^dF = sqrt2 De^{-1} { -J1 nn(wt) + J3 (mb+cot) wt } s vol',zero(wedge(AV,dF)[vol]-rt2*s/De*(-J1*nn(wt,vm)+J3*(mbd(wt,vm)+cot*wt))))
# separated equations: h = x^{-1/2} R0, (x d_r)^2 h + (k^2 - 2 i x k_r - lam) h = 0;  A(omega) S = lam S, spin -1
k=w*x+2*w+(2*w-m)/x; Vr=k**2-2*I*x*sp.diff(k,r)-lam
R2=sp.expand(-(Vr*R[0]/x**2)-R[0]/(4*x**2))      # (x d_r)^2 (x^{-1/2} R) = x^{-1/2}( x^2 R'' + R/4 )
chk('F  (x d_r)^2 (x^{-1/2} R) = x^{-1/2}(x^2 R\'\' + R/4)',sp.simplify(sp.diff(x*sp.diff(sp.Function('q')(r)/sp.sqrt(x),r),r)*x*sp.sqrt(x)-(x**2*sp.Function('q')(r).diff(r,2)+sp.Function('q')(r)/4))==0)
T2=-c/s*T[1]+((m-c)**2/s**2+1)*T[0]+T[0]/4+(w**2*s**2-2*w*c-2*m*w-lam)*T[0]
on=lambda e:e.subs({R[2]:R2,T[2]:T2})
G=ext(AV,vm)
for nm,Wi in (('n^l+m^mb',W1),('l^m',W2),('mb^n',W0)): chk('F3 on shell dA_V ^ (%s) = 0'%nm,zero(on(wedge(G,Wi)[vol])))
val=lambda G_,a,b:sum(v*(a[k_[0]]*b[k_[1]]-a[k_[1]]*b[k_[0]]) for k_,v in G_.items())
chk('F4 dA_V(nn,mm) = -2 sqrt2 i kappa nn(De^{-1} nn R) S',zero(val(G,nv,mv)+2*rt2*I*ka*nn(nn(R[0],vm)/De,vm)*T[0]))
a1,a2=sp.symbols('a1 a2'); K=w*(r**2+1)-m; q=a1+a2*x; Rp=a2+I*K/De*q; Rpp=I*sp.diff(K/De,r)*q+2*I*K/De*a2-(K/De)**2*q
chk('F5 nn(De^{-1} nn R) = 0 for R = (a1 + a2 x) e^{i Theta}, Theta\' = K/De',sp.simplify(nn(nn(R[0],vm)/De,vm).subs({R[2]:Rpp,R[1]:Rp,R[0]:q}))==0)
X=sp.symbols('X'); po=sp.Poly(sp.expand(sp.cancel(((Rpp-R2.subs(R[0],q))*x**2).subs(r,X+1))),X); eq=[sp.factor(e) for e in po.coeffs()]; print('   the radial equation requires:',eq)
Mx=sp.Matrix([[sp.diff(sp.expand(e),a1),sp.diff(sp.expand(e),a2)] for e in eq]); print('   determinant of the 2x2 system:',sp.expand(Mx.det()) if Mx.rows==2 else Mx,'; (lam-1/4)^2+4w(m-w) =',sp.expand((lam-sp.Rational(1,4))**2+4*w*(m-w)))
if Mx.rows==2: chk('F5 determinant = +-[(lam-1/4)^2 + 4 w (m-w)]',sp.expand(Mx.det()**2-((lam-sp.Rational(1,4))**2+4*w*(m-w))**2)==0)

# F6: Teukolsky from the residuals: calL u = sqrt2 kappa^{-1} x^{-1/2} ( nn J1 - mb J3 ), alpha^{[-1]} = x^{1/2} u, upsilon arbitrary
U=sp.symbols('U_:4_:4'); Y=sp.symbols('Y_:4_:4')          # jets: U[4*i+j] = d_r^i d_theta^j
def jr(e): return sp.diff(e,r)+sum(sp.diff(e,F_[4*i+j])*F_[4*(i+1)+j] for F_ in (U,Y) for i in range(3) for j in range(4))
def jt(e): return -s*sp.diff(e,c)+c*sp.diff(e,s)+sum(sp.diff(e,F_[4*i+j])*F_[4*i+j+1] for F_ in (U,Y) for i in range(4) for j in range(3))
Tt=lambda e:-I*w*e; Zz=lambda e:I*m*e
N_=lambda e:(r**2+1)*Tt(e)-De*jr(e)+Zz(e); L_=lambda e:(r**2+1)*Tt(e)+De*jr(e)+Zz(e)
M_=lambda e:jt(e)+I/s*Zz(e)+I*s*Tt(e); Mb_=lambda e:jt(e)-I/s*Zz(e)-I*s*Tt(e)
A_=sp.sqrt(x)*U[0]; B_=A_/ka
J1_=Mb_(Y[0])-ka**2/(rt2*De)*L_(B_); J3_=N_(Y[0])-ka**2/rt2*(M_(B_)+cot*B_)
angA=-(U[2]+c/s*U[1])+((m-c)**2/s**2+1)*U[0]+U[0]/4+(w**2*s**2-2*w*c-2*m*w)*U[0]
calL=x*(U[4]+x*U[8])+(k**2-2*I*x*sp.diff(k,r))*U[0]-angA
syms2=[r,c,s,w,m,*U,*Y]; g6=sp.lambdify(syms2,calL-rt2/(ka*sp.sqrt(x))*(N_(J1_)-Mb_(J3_)),'mpmath'); res=0
for _ in range(4):
    th=random.uniform(.3,2.8); v=[mp.mpf(random.uniform(1.3,6)),mp.cos(th),mp.sin(th),mp.mpf(random.uniform(-2,2)),mp.mpf(random.randint(-3,3))]+[mp.mpc(random.uniform(-1,1),random.uniform(-1,1)) for _q in range(32)]
    res=max(res,abs(g6(*v)))
print('   residual F6:',mp.nstr(res,3)); chk('F6 calL u = sqrt2 kappa^{-1} x^{-1/2} (nn J1 - mb J3) for arbitrary u, upsilon',res<mp.mpf(10)**-28)
print('ALL PASS' if ok else 'SOME CHECK FAILED')
