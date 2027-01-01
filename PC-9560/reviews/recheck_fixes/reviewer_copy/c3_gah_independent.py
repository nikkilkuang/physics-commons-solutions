"""c3: independent check of Remark 4.6.3 (closed generalized apparent horizon in Minkowski space R^{1,3}, signature (+,+,+,-)).
Own parametrisation:  X(u,phi) = (rho cos phi, rho sin phi, z(u), t(u)),  rho = rho(u) > 0 ARBITRARY,
      z_u = -rho cosh u + rho_u sinh u ,   t_u = rho sinh u - rho_u cosh u.                       (*)
(The text's angle alpha is the Gudermannian of u, and u' = 1/rho in arc length.)
A. symbolic: (*) is conformal, g = rho^2 (du^2+dphi^2); mean curvature vector by the generic Gauss formula  h = g^{ij}(X_ij - Gamma^k_ij X_k):
   <h,h> = 0 for every rho(u).   Agreement with the ODE system printed in the text.
B. symbolic: (t-z)_u = e^u rho (1-w) and (t+z)_u = -e^{-u} rho (1+w), w = rho_u/rho.  For |w| <= 1 this gives |Delta t| <= |Delta z| for all pairs of
   points of the profile -> a hand proof that the surface is embedded and acausal.
C. an explicit closed C^4 example with elementary rho(u), 40 digits: smooth matching at the junctions, h null, outward H >= 0, H = |tr_S K|
   for random spacelike slices through the surface, tr_S K changes sign, brute-force acausality.
"""
import sympy as sp, mpmath as mp, random, sys
ok=True
def chk(name,cond,extra=''):
    global ok; ok&=bool(cond); print(f'  {name:88s} {extra} {"ok" if cond else "FAIL"}')
# ---------------------------------------------------------------- A
u,f=sp.symbols('u phi',real=True); r=sp.Function('rho',positive=True)(u)
ru=r.diff(u); zu=-r*sp.cosh(u)+ru*sp.sinh(u); tu=r*sp.sinh(u)-ru*sp.cosh(u)
Z=sp.Function('Z')(u); T=sp.Function('T')(u)
X=sp.Matrix([r*sp.cos(f),r*sp.sin(f),Z,T]); eta=sp.diag(1,1,1,-1)
back={sp.Derivative(Z,(u,2)):zu.diff(u),sp.Derivative(T,(u,2)):tu.diff(u)}; back1={sp.Derivative(Z,u):zu,sp.Derivative(T,u):tu}
sub=lambda e: sp.simplify(sp.expand(sp.sympify(e).subs(back).subs(back1).doit().rewrite(sp.exp)))
Y=[u,f]; D=[X.diff(a) for a in Y]; ip=lambda a,b:(a.T*eta*b)[0]
g=sp.Matrix(2,2,lambda i,j: sub(ip(D[i],D[j]))); print('A. symbolic'); chk('induced metric = rho^2 (du^2 + dphi^2)',sp.simplify(g-r**2*sp.eye(2))==sp.zeros(2))
gi=g.inv(); h=sp.zeros(4,1)
for i in range(2):
    for j in range(2):
        Xij=X.diff(Y[i]).diff(Y[j]); N=Xij
        for k in range(2):
            for l in range(2): N=N-gi[k,l]*ip(Xij,D[l])*D[k]          # normal part
        h+=gi[i,j]*N
h=h.applyfunc(sub)
chk('h is normal',all(sub(ip(h,d))==0 for d in D)); chk('<h,h> = 0 for arbitrary rho(u)',sub(ip(h,h))==0)
# h = q * (cosh u e_rho + sinh u e_z ... ) : null direction (1, sinh u, -cosh u) in (e_rho,e_z,e_t), coefficient h2
h2=(r*r.diff(u,2)-ru**2)/r**3-(1-(ru/r)**2)/r       # rho'' - (1-rho'^2)/rho in arc length
e=sp.Matrix([sp.cos(f),sp.sin(f),sp.sinh(u),-sp.cosh(u)])
chk("h = [rho''-(1-rho'^2)/rho] (e_rho + sinh u e_z - cosh u e_t)",all(sub(c)==0 for c in (h-h2*e)))
al=sp.Symbol('alpha'); s_=sp.Symbol('w')
# text: z' = -sec a + rho' tan a, t' = tan a - rho' sec a with tan a = sinh u, sec a = cosh u ; alpha' = cos a/rho <=> u' = 1/rho
chk("text's ODE: z'=z_u/rho, t'=t_u/rho, d alpha/du = cos alpha for alpha = gd(u)",sp.simplify(zu/r-(-sp.cosh(u)+ru/r*sp.sinh(u)))==0 and sp.simplify(tu/r-(sp.sinh(u)-ru/r*sp.cosh(u)))==0 and sp.simplify((sp.atan(sp.sinh(u)).diff(u)-1/sp.cosh(u)).rewrite(sp.exp))==0)
print('B. acausality identities')
w=ru/r
chk('(t-z)_u = e^u rho (1-w)',sp.simplify((tu-zu-sp.exp(u)*r*(1-w)).rewrite(sp.exp))==0); chk('(t+z)_u = -e^-u rho (1+w)',sp.simplify((tu+zu+sp.exp(-u)*r*(1+w)).rewrite(sp.exp))==0)
# cap, graph over the disc in the null plane t = z + c:
R,F=sp.symbols('R F'); p=sp.Function('p')(R)
Xc=sp.Matrix([R*sp.cos(F),R*sp.sin(F),sp.Function('zc')(R),sp.Function('zc')(R)]); q=[R,F]
Dc=[Xc.diff(a) for a in q]; gc=sp.Matrix(2,2,lambda i,j: sp.simplify(ip(Dc[i],Dc[j]))); gci=gc.inv(); hc=sp.zeros(4,1)
for i in range(2):
    for j in range(2):
        Xij=Xc.diff(q[i]).diff(q[j]); N=Xij
        for k in range(2):
            for l in range(2): N=N-gci[k,l]*ip(Xij,Dc[l])*Dc[k]
        hc+=gci[i,j]*N
zc=sp.Function('zc')(R); lapz=zc.diff(R,2)+zc.diff(R)/R
chk('cap: h = (z_RR + z_R/R)(e_z + e_t)',all(sp.simplify(c)==0 for c in (hc-lapz*sp.Matrix([0,0,1,1]))))
# ---------------------------------------------------------------- C
print('C. explicit closed example (elementary rho(u)), 40 digits')
mp.mp.dps=40; k=3; u0=mp.mpf('0.7')
co=[mp.binomial(k,j)*(-1)**j/mp.mpf(2*j+1) for j in range(k+1)]; nrm=mp.fsum(co)
Pk=lambda x: mp.fsum(co[j]*x**(2*j+1) for j in range(k+1))/nrm                 # odd, P(1)=1, P' ~ (1-x^2)^k
IP=lambda x: mp.fsum(co[j]*x**(2*j+2)/(2*j+2) for j in range(k+1))/nrm
W=lambda v: -Pk(v/u0)
rho=lambda v: mp.exp(-u0*(IP(v/u0)-IP(mp.mpf(0))))                              # rho(0)=1, rho_u/rho = W
zu_=lambda v: rho(v)*(-mp.cosh(v)+W(v)*mp.sinh(v)); tu_=lambda v: rho(v)*(mp.sinh(v)-W(v)*mp.cosh(v))
zm=lambda v: mp.quad(zu_,[0,v]); tm=lambda v: mp.quad(tu_,[0,v])                # z odd, t even
r1=rho(u0); c=r1*mp.exp(u0); z1=zm(-u0); t1=tm(-u0)
def zcap(R):   # z on the top cap; z_R = -(c/R)(1-(1-R^2/r1^2)^(k+1)), z(r1)=z1
    # closed form of  z1 + int_R^{r1} (c/y)(1-(1-(y/r1)^2)^(k+1)) dy
    G=lambda x: mp.fsum(-(-1)**j*mp.binomial(k+1,j)*x**(2*j)/(2*j) for j in range(1,k+2))
    return z1+c*(G(mp.mpf(1))-G(R/r1))
zcR=lambda R: -(c/R)*(1-(1-(R/r1)**2)**(k+1))
print('   rho_1 =',mp.nstr(r1,8),' c =',mp.nstr(c,8),' equator (rho,z,t) = (1,0,0),  rim z,t =',mp.nstr(z1,8),mp.nstr(t1,8),'  pole z,t =',mp.nstr(zcap(mp.mpf('1e-30')),8),mp.nstr(t1+zcap(mp.mpf('1e-30'))-z1,8))
# smooth matching at the rim: slope dz/drho as a function of rho from both sides, derivatives up to order k
sl_mid=lambda v: (-mp.cosh(v)+W(v)*mp.sinh(v))/W(v)
mism=[]
for j in range(k+1):
    # derivative w.r.t. rho of the middle slope: d/drho = (1/(rho W)) d/du ; use Taylor of the parametrised curve via mp.diff composition
    ff=sl_mid
    for _ in range(j): ff=(lambda G: (lambda v: mp.diff(G,v,h=mp.mpf('1e-7'))/(rho(v)*W(v))))(ff)
    mism.append(abs(ff(-u0)-mp.diff(zcR,r1,j)))
chk(f'cap and middle part agree at the rim: slope and its first {k} rho-derivatives (surface is C^{k+1})',all(m<mp.mpf(10)**(-4) for m in mism),' '.join(mp.nstr(m,2) for m in mism))
random.seed(3)
def frame_test(Xf,a,b,side):
    """generic: numerical 2nd-order jet of the immersion, mean curvature vector, random slice frame (nu,n); returns H, P, <h,h>, |h|"""
    J=lambda i,j: [mp.diff(lambda x,y: Xf(x,y)[m],(a,b),(i,j)) for m in range(4)]
    X1,X2,X11,X12,X22=J(1,0),J(0,1),J(2,0),J(1,1),J(0,2)
    ip4=lambda p,q: p[0]*q[0]+p[1]*q[1]+p[2]*q[2]-p[3]*q[3]
    g=mp.matrix([[ip4(X1,X1),ip4(X1,X2)],[ip4(X1,X2),ip4(X2,X2)]]); gi=g**-1
    v=[gi[0,0]*X11[m]+2*gi[0,1]*X12[m]+gi[1,1]*X22[m] for m in range(4)]
    def perp(y):
        a1,a2=ip4(y,X1),ip4(y,X2); c1=gi[0,0]*a1+gi[0,1]*a2; c2=gi[1,0]*a1+gi[1,1]*a2
        return [y[m]-c1*X1[m]-c2*X2[m] for m in range(4)]
    h=perp(v)
    # frame: n0 = normalized projection of e_t (future), nu0 = outward unit normal orthogonal to n0
    n0=perp([0,0,0,1]); L=mp.sqrt(-ip4(n0,n0)); n0=[y/L for y in n0]
    # euclidean outward normal of the projected surface
    A,B=X1[:3],X2[:3]; cr=[A[1]*B[2]-A[2]*B[1],A[2]*B[0]-A[0]*B[2],A[0]*B[1]-A[1]*B[0]]
    out=side(a,b); sg=1 if sum(cr[m]*out[m] for m in range(3))>0 else -1
    nu0=perp([sg*x for x in cr]+[0]); al=ip4(nu0,n0); nu0=[nu0[m]+al*n0[m] for m in range(4)]; L=mp.sqrt(ip4(nu0,nu0)); nu0=[y/L for y in nu0]
    res=[]
    for psi in (mp.mpf(0),mp.mpf(random.uniform(-2,2)),mp.mpf(random.uniform(-2,2))):    # random boost = random slice through the surface
        nu=[mp.cosh(psi)*nu0[m]+mp.sinh(psi)*n0[m] for m in range(4)]; n=[mp.sinh(psi)*nu0[m]+mp.cosh(psi)*n0[m] for m in range(4)]
        H=-ip4(h,nu); P=ip4(h,n)       # H = tr_S(grad nu) ; K(X,Y) = <D_X Y,n>*(sign convention), only |P| matters
        res.append((H,P))
    return res,ip4(h,h),mp.sqrt(sum(y*y for y in h))
mid=lambda v,p: (rho(v)*mp.cos(p),rho(v)*mp.sin(p),zm(v),tm(v))
top=lambda x,y: (x,y,zcap(mp.sqrt(x*x+y*y)),t1+zcap(mp.sqrt(x*x+y*y))-z1)
bot=lambda x,y: (x,y,-zcap(mp.sqrt(x*x+y*y)),t1+zcap(mp.sqrt(x*x+y*y))-z1)
wn=0; wd=0; Hmin=mp.inf; signs={'cap':set(),'mid':set()}; table=[]
mp.mp.dps=26
for v in [mp.mpf(j)/10*u0 for j in (-9,-5,0,3,7)]:
    res,hh,sz=frame_test(mid,v,mp.mpf('0.4'),lambda a,b:(mp.cos(b),mp.sin(b),0) )
    for H,P in res: wn=max(wn,abs(H-abs(P))/(1+abs(H))); Hmin=min(Hmin,H); signs['mid'].add(int(mp.sign(P)))
    table.append(('middle u/u0=%.1f'%(v/u0),rho(v),res[0][0],res[0][1])); wd=max(wd,abs(hh)/sz**2)
for fr in ('0.15','0.4','0.7','0.9'):
    R=mp.mpf(fr)*r1; x,y=R*mp.cos(1),R*mp.sin(1)
    for nm,S_,o in (('top',top,(0,0,1)),('bottom',bot,(0,0,-1))):
        res,hh,sz=frame_test(S_,x,y,lambda a,b,o=o:o)
        for H,P in res: wn=max(wn,abs(H-abs(P))/(1+abs(H))); Hmin=min(Hmin,H); signs['cap'].add(int(mp.sign(P)))
        table.append((f'{nm} cap R/r1={fr}',R,res[0][0],res[0][1])); wd=max(wd,abs(hh)/sz**2)
for a_,b_,c_,d_ in table: print(f'    {a_:22s} rho={float(b_):.5f}  H={float(c_):+.8f}  tr_S K={float(d_):+.8f}')
chk('max |<h,h>|/|h|^2',wd<1e-15,mp.nstr(wd,3)); chk('max |H-|tr_S K||/(1+|H|) over random slices',wn<1e-15,mp.nstr(wn,3))
chk('H > 0 with respect to the outward normal at all test points',Hmin>0,mp.nstr(Hmin,4)); chk('sign of tr_S K: caps and middle part have opposite constant signs',signs['cap']!=signs['mid'] and len(signs['cap'])==1 and len(signs['mid'])==1,str(signs))
# brute force acausality incl. closed profile
import numpy as np
mp.mp.dps=15
U=np.linspace(-float(u0),float(u0),121); prof=[(float(rho(mp.mpf(v))),float(zm(mp.mpf(v))),float(tm(mp.mpf(v)))) for v in U]
Rg=np.linspace(1e-6,float(r1),200); zt=np.array([float(zcap(mp.mpf(x))) for x in Rg]); tt=float(t1)+zt-float(z1)
P=np.array(prof+[(a,b,c_) for a,b,c_ in zip(Rg,zt,tt)]+[(a,-b,c_) for a,b,c_ in zip(Rg,zt,tt)])
dR=P[:,None,0]-P[None,:,0]; dZ=P[:,None,1]-P[None,:,1]; dT=np.abs(P[:,None,2]-P[None,:,2]); dist=np.sqrt(dR**2+dZ**2); m=dist>1e-9
chk('brute force: max |dt|/|dx| over pairs of profile points',(dT[m]/dist[m]).max()<1,f'{(dT[m]/dist[m]).max():.4f}'); chk('brute force: |dt| <= |dz| for all pairs',(dT-np.abs(dZ)).max()<1e-12,f'{(dT-np.abs(dZ)).max():.1e}')
print('ALL PASS' if ok else 'FAILURE'); sys.exit(0 if ok else 1)
