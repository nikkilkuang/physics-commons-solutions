"""r2: Section 4.6, remark 4 (example in Minkowski space), two independent routes.
Route A (ambient, symbolic): (4.15), (4.16) for an ARBITRARY function rho(s); unit speed, conformality, null direction, (t-z)', (t+z)'.
Route B (initial data only, exact rational arithmetic at random points): the surface is put into a slice t = F(rho,z) with arbitrary normal derivatives of F.
   g = delta - dF^2, K = Hess_flat F/sqrt(1-|DF|^2) (one sign convention), H = trace of the second fundamental form w.r.t. the outward normal, P = tr_S K, all from (g,K).
   Shown: H^2 - P^2 = 0 exactly at 300 random points for each part (an identity of rational functions), and the signs of H and P in random spacelike slices.
sinh u, cosh u are rational: S = (e-1/e)/2, C = (e+1/e)/2 with e = e^u rational.
"""
import sympy as sp, sys, random
from fractions import Fraction as Q
ok=True
def chk(n,c):
    global ok; ok&=bool(c); print(f'  {n:108s} {"ok" if c else "FAIL"}',flush=True)
S,C,w,wu,wuu,R=sp.symbols('S C w w_u w_uu R',real=True)
def zero(e):
    num,den=sp.fraction(sp.together(e)); return sp.expand(sp.rem(sp.Poly(sp.expand(num),C),sp.Poly(C**2-1-S**2,C)).as_expr())==0
Du=lambda e: sp.diff(e,S)*C+sp.diff(e,C)*S+sp.diff(e,w)*wu+sp.diff(e,wu)*wuu+sp.diff(e,R)*R*w      # d/du, rho_u = rho w
Ds=lambda e: Du(e)/R
print('Route A (rho arbitrary: w = rho\', w_u = rho rho\'\')')
zp=-C+w*S; tp=S-w*C
chk("(4.15): rho'^2+z'^2-t'^2 = 1",zero(w**2+zp**2-tp**2-1))
Xu=[R*w,R*zp,R*tp]; chk('|X_u|^2 = rho^2 = |X_phi|^2 (conformal coordinates)',zero(Xu[0]**2+Xu[1]**2-Xu[2]**2-R**2))
k=[1,S,-C]; ruu=Du(R*w)
for i,n in enumerate(('rho','z','t')): chk(f'X_uu+X_phiphi = (rho_uu-rho)(1,sinh u,-cosh u): component {n}',zero(Du(Xu[i])-(R if i==0 else 0)-(ruu-R)*k[i]))
chk("(rho_uu-rho)/rho^2 = rho''-(1-rho'^2)/rho",zero((ruu-R)/R**2-(Ds(w)-(1-w**2)/R)))
chk('(1,sinh u,-cosh u) is null and normal to the surface',zero(1+S**2-C**2) and zero(k[0]*Xu[0]+k[1]*Xu[1]-k[2]*Xu[2]))
chk("(t-z)' = e^u(1-rho')",zero(tp-zp-(C+S)*(1-w))); chk("(t+z)' = -e^{-u}(1+rho')",zero(tp+zp+(C-S)*(1+w)))
# ---- Route B: numbers are Fractions; the profile derivatives in z are the closed forms obtained from (4.15)
def HP(Fr,Fz,Frr,Frz,Fzz,qr,qz,qrr,qrz,qzz,rho):
    """H*sqrt(n2), P*sqrt(W2), n2, W2 for the slice t = F and the surface {q = 0}, q > 0 outside"""
    W2=1-Fr*Fr-Fz*Fz
    g=((1+Fr*Fr/W2,Fr*Fz/W2),(Fr*Fz/W2,1+Fz*Fz/W2)); dq=(qr,qz)
    c=(Fr*qr+Fz*qz)/W2                                            # Hess_g q = Hess q + <DF,Dq> Hess F/W2  (Gam^k_ij = -F_k F_ij/W2)
    HD=((qrr+c*Frr,qrz+c*Frz),(qrz+c*Frz,qzz+c*Fzz)); HF=((Frr,Frz),(Frz,Fzz))
    nu=[g[i][0]*dq[0]+g[i][1]*dq[1] for i in (0,1)]; n2=dq[0]*nu[0]+dq[1]*nu[1]
    PS=[[g[i][j]-nu[i]*nu[j]/n2 for j in (0,1)] for i in (0,1)]
    tr=lambda T: sum(PS[i][j]*T[i][j] for i in (0,1) for j in (0,1))
    return tr(HD)+(qr+c*Fr)/rho,tr(HF)+Fr/rho,n2,W2
Rz=w/zp; Tz=tp/zp; dz=lambda e: Du(e)/(R*zp)                      # d/dz along the profile
fs=[sp.lambdify((S,C,w,wu,R),e,'math') for e in (Rz,Tz,dz(Rz),dz(Tz))]
random.seed(3); rq=lambda a,b,n=97: Q(random.randint(int(a*n),int(b*n)),n)
def middle():
    e=rq(.15,6); s_,c_=(e-1/e)/2,(e+1/e)/2; w_,wu_,R_=rq(-1,1),rq(-3,3),rq(.2,3); be,bz,ka=rq(-1,1),rq(-2,2),rq(-2,2)
    r1,t1,r2,t2=[f(s_,c_,w_,wu_,R_) for f in fs]
    # rho = R(z), t = T(z), q = rho - R(z) (outside: q>0), F = T(z)+beta(z) q + kappa q^2/2
    return HP(be,t1-be*r1,ka,bz-ka*r1,t2-2*bz*r1-be*r2+ka*r1*r1,Q(1),-r1,Q(0),Q(0),-r2,R_),(wu_-(1-w_*w_))/R_
def cap(sg,out):
    z1,z2,R_,be,br,ka=rq(-3,3),rq(-3,3),rq(.2,3),rq(-1.5,1.5),rq(-2,2),rq(-2,2); qr,qz,qrr=-out*z1,Q(out),-out*z2
    # z = Z(rho), t = sg*Z(rho)+const, q = out*(z-Z(rho)), F = sg*Z(rho)+beta(rho) q + kappa q^2/2
    return HP(sg*z1+be*qr,be*qz,sg*z2+2*br*qr+be*qrr+ka*qr*qr,br*qz+ka*qr*qz,ka*qz*qz,qr,qz,qrr,Q(0),Q(0),R_),z2+z1/R_
res={}
for nm,draw in (('middle',middle),('top cap',lambda:cap(1,1)),('bottom cap',lambda:cap(-1,-1))):
    n=0; bad=0; sg=set(); m=0
    while m<3000:
        try: (H,P,n2,W2),c=draw()
        except ZeroDivisionError: continue                        # 1-|DF|^2 = 0: not a spacelike slice
        if W2<=0 or n2<=0 or c==0: continue
        m+=1
        if m<=300: bad+=(H*H*W2!=P*P*n2)
        sg.add((H/c>0,P/c>0))
    chk(f'{nm}: H^2 = P^2 exactly at 300 random points',bad==0); res[nm]=sg
    print(f'       sign pattern (H/c > 0, P/c > 0) in {m} random spacelike slices: {sg};  c = {"rho_pp-(1-rho_p^2)/rho" if nm=="middle" else "(rho z_rho)_rho/rho"}')
one=lambda s: list(res[s])[0] if len(res[s])==1 else (None,None)
chk("middle: H >= 0 for the outward normal iff rho'' <= (1-rho'^2)/rho",one('middle')[0] is False)
chk('top cap: H >= 0 iff (rho z_rho)_rho <= 0',one('top cap')[0] is False); chk('bottom cap: H >= 0 iff (rho z_rho)_rho >= 0',one('bottom cap')[0] is True)
sm,st,sb=not one('middle')[1],not one('top cap')[1],one('bottom cap')[1]
chk('where H > 0, tr_S K has one sign on the middle part and the opposite sign on both caps',sm!=st and st==sb)
print('Rim matching: slope z_rho = z\'/rho\' of the middle part where rho\' = +1 (u = -u0+log(rho/r1)) and rho\' = -1 (u = u0-log(rho/r1))')
E,q=sp.symbols('E q',positive=True); shc=lambda x:((x-1/x)/2,(x+1/x)/2)     # E = e^{u0}, q = rho/r1; sinh, cosh of log x
s_,c_=shc(q/E); chk('rho\' = +1 end: z_rho = -e^{u0} r1/rho',sp.simplify((-c_+s_)+E/q)==0)
s_,c_=shc(E/q); chk('rho\' = -1 end: z_rho = +e^{u0} r1/rho',sp.simplify((-c_-s_)/(-1)-E/q)==0)
print('ALL PASS' if ok else 'FAILURE'); sys.exit(0 if ok else 1)
