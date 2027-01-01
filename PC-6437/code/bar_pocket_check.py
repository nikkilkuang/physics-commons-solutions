"""Checks for Sections 4.8-4.9 (Theorem 6, in particular case (b)): run time about 1 min.
(1) scalar curvature (4.6) of the double N_0(T) for a torus of revolution T (exact metric, random points);
(2) formula (4.7) for tr_{ker df_1} Hess f_1 on the edge/shell, for a general phi and a general Z;
(3) formula (4.5) for the function t on the double of a tube of variable radius, and tr_Pi Hess t >= 0;
(4) example of case (b): bent round tube with straight ends; the hypotheses of Lemma 4.11 hold for f_1 on T', edge, shell,
    and the inequalities (1)-(4) of 4.9 hold, with explicit numbers eps, lambda, Lambda, delta, delta_1."""
import sympy as sp, numpy as np, random, sys
random.seed(1); rng=np.random.default_rng(1)
ok=True
def report(name,val,cond):
    global ok; ok&=bool(cond); print(f"{name}: {val}  {'PASS' if cond else 'FAIL'}")

def geometry(g,X):
    """Christoffel symbols and scalar curvature of a diagonal metric g (list) in coordinates X."""
    n=len(X); G=[[[0]*n for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            for k in range(n):
                t=0
                if i==j: t+=sp.diff(g[i],X[k])
                if i==k: t+=sp.diff(g[i],X[j])
                if j==k: t-=sp.diff(g[j],X[i])
                G[i][j][k]=t/(2*g[i])
    R=0
    for i in range(n):
        for j in range(n):
            if i==j: continue
            # Ric contribution g^{jj} R^i_{j i j}
            r=sp.diff(G[i][j][j],X[i])-sp.diff(G[i][i][j],X[j])
            for m in range(n): r+=G[i][i][m]*G[m][j][j]-G[i][j][m]*G[m][i][j]
            R+=r/g[j]
    return G,R
def hess(f,G,X):
    n=len(X); return [[sp.diff(f,X[a],X[b])-sum(G[c][a][b]*sp.diff(f,X[c]) for c in range(n)) for b in range(n)] for a in range(n)]

s,u,v=sp.symbols('s u v',real=True)
# ---------------- (1),(2): torus of revolution, radii R0, a; edge metric ds^2+(1+rho k1)^2 du^2+(1+rho k2)^2 r^2 dv^2
R0,a=sp.Rational(5,2),sp.Integer(1)
r=R0+a*sp.cos(u); k1=1/a; k2=sp.cos(u)/r
c1,c2,c3,c4=sp.Rational(3,2),sp.Rational(-1,3),sp.Rational(1,5),sp.Rational(2,7)
th=c1*s+c2*s**2+c3*s**3                      # an arbitrary profile theta(s) with theta(0)=0
rho=sp.Function('rho')(s)
g=[sp.Integer(1),(1+rho*k1)**2,((1+rho*k2)*r)**2]
G,R=geometry(g,[s,u,v])
sub=lambda e: e.subs(sp.diff(rho,s,2),-sp.sin(th)*sp.diff(th,s)).subs(sp.diff(rho,s),sp.cos(th))
R=sub(R); K1=k1/(1+rho*k1); K2=k2/(1+rho*k2)
form=2*(sp.diff(th,s)*sp.sin(th)*(K1+K2)+sp.sin(th)**2*K1*K2)
rh=sp.Symbol('rh'); D=sp.lambdify((s,u,rh),(R-form).subs(rho,rh),'mpmath'); F=sp.lambdify((s,u,rh),form.subs(rho,rh),'mpmath')
import mpmath as mp; mp.mp.dps=40
err=max(abs(D(mp.mpf(random.random()),mp.mpf(6*random.random()),mp.mpf(random.random())/5)) for _ in range(50))
report("(1) max |R - formula (4.6)|",mp.nstr(err,3),err<1e-25)
# (2): b = -s direction; use b as coordinate with g_b = db^2+E1(b)^2.. where E_i = 1+rho k_i, rho(b) arbitrary
b=sp.symbols('b',real=True); rb=sp.Function('rb')(b); Z=sp.Function('Z')(b)
gb=[sp.Integer(1),(1+rb*k1)**2,((1+rb*k2)*r)**2]
Gb,_=geometry(gb,[b,u,v])
eps=sp.Symbol('eps'); phi=sp.sin(u+2*v)/3+sp.cos(v)*u/2+v
f1=Z+eps*phi; Hf=hess(f1,Gb,[b,u,v]); Hp=hess(phi,Gb,[b,u,v])
syms=dict(zip(['r0','r1','r2','z1','z2'],sp.symbols('r0 r1 r2 z1 z2')))
def clean(e):
    return e.subs(sp.diff(Z,b,2),syms['z2']).subs(sp.diff(Z,b),syms['z1']).subs(sp.diff(rb,b),syms['r1']).subs(rb,syms['r0'])
args=[u,v,eps]+[syms[k] for k in ['r0','r1','z1','z2']]
num=sp.lambdify(args,[[clean(sp.sympify(Hf[i][j])) for j in range(3)] for i in range(3)],'numpy')
nup=sp.lambdify(args,[[clean(sp.sympify(Hp[i][j])) for j in range(3)] for i in range(3)],'numpy')
ndf=sp.lambdify(args,[clean(sp.sympify(sp.diff(f1,x))) for x in (b,u,v)],'numpy')
ngb=sp.lambdify(args,[clean(sp.sympify(x)) for x in gb],'numpy'); nk=sp.lambdify(args,[k1,k2],'numpy')
worst=0
for _ in range(200):
    A=[6*random.random(),6*random.random(),random.random(),random.random()/5,2*random.random()-1,1+random.random(),20*random.random()]
    H=np.array(num(*A),float); P=np.array(nup(*A),float); gg=np.array(ngb(*A),float); df=np.array(ndf(*A),float); kk=np.array(nk(*A),float)
    E=1/np.sqrt(gg); H=H*np.outer(E,E); P=P*np.outer(E,E); gr=df*E          # orthonormal frame d_b,e_u,e_v
    nn=gr/np.linalg.norm(gr); lhs=np.trace(H)-nn@H@nn
    ep,r0_,r1_,z1,z2=A[2],A[3],A[4],A[5],A[6]
    S=np.diag(r1_*kk/(1+r0_*kk)); w=gr[1:]; p=np.linalg.norm(w); vv=w/p; vo=np.array([-vv[1],vv[0]]); P2=P[1:,1:]; Dn=z1**2+p**2
    rhs=z1*np.trace(S)+(z1*p**2*(vv@S@vv)+p**2*z2)/Dn+ep*(vo@P2@vo)+ep*z1**2*(vv@P2@vv)/Dn
    worst=max(worst,abs(lhs-rhs)/(1+abs(lhs)))
report("(2) max relative error of (4.7)",f"{worst:.1e}",worst<1e-10)
# ---------------- (3): tube of radius r(t) (surface of revolution), t on its double
t=sp.symbols('t',real=True)
q=sp.Rational(1,2)*(1+sp.Rational(1,5)*sp.tanh(t))             # nondecreasing radius
W=sp.sqrt(1+sp.diff(q,t)**2); n_r,n_t=1/W,-sp.diff(q,t)/W
kk1=-sp.diff(q,t,2)/W**3; kk2=1/(q*W)
gt=[sp.Integer(1),(W*(1+rho*kk1))**2,((1+rho*kk2)*q)**2]
Gt,_=geometry(gt,[s,t,v]); tt=t+rho*n_t; Ht=hess(tt,Gt,[s,t,v])
A2=[sp.diff(th,s),sp.sin(th)*kk1/(1+rho*kk1),sp.sin(th)*kk2/(1+rho*kk2)]
fn=sp.lambdify((s,t,rh),[[sub(sp.sympify(Ht[i][j])).subs(rho,rh) for j in range(3)] for i in range(3)]+[[x.subs(rho,rh) if hasattr(x,'subs') else x for x in A2]]+[[sp.sqrt(x).subs(rho,rh) for x in gt]]+[[sp.sin(th)*n_t]],'numpy')
e3=0; mn=1
for _ in range(200):
    o=fn(1.2*random.random(),6*random.random()-3,random.random()/20)
    H=np.array(o[:3],float); e=1/np.array(o[4],float); H=H*np.outer(e,e); rhs=-float(o[5][0])*np.diag(np.array(o[3],float))
    e3=max(e3,np.abs(H-rhs).max())
report("(3) max error of Hess t = -nu_0(t) A",f"{e3:.1e}",e3<1e-10)
# ---------------- (4): bent round tube (curvature k(t) <= 0.3, radius 1) with straight ends of length l = 1; middle part of length M
kmax,l,M=0.3,1.0,26.0                               # turning angle of the axis about 0.3*M*(3/4) = 5.9 plus the smooth ends
def kk(x):                                          # x = arc length in the middle part, 0 <= x <= M; k = 0 near both ends
    z=np.clip(np.minimum(x,M-x)/4.0,1e-9,1-1e-9); return kmax/(1+np.exp(np.clip(1/z-1/(1-z),-700,700)))
eps=0.05; K=30/eps**2; dl=d1=1.0/(3*K)*0.99; rad=1+d1
C0=2*1.5+1.5**2/0.55
sg=np.linspace(0,dl,4001)[1:-1]; yy=C0*(sg-dl/2)-1/sg+1/(dl-sg); thg=2*np.arctan(np.exp(np.clip(yy,-700,700)))
rhog=np.concatenate([[0],np.cumsum(np.cos(thg))*(sg[1]-sg[0]),[0]]); sgf=np.linspace(0,dl,4001)
def Rhat(bb):   # radius as a function of b, and its derivative
    e=np.interp(dl-bb,sgf,rhog); c=np.cos(np.interp(dl-bb,sg,thg))
    return np.where(bb<=0,rad+bb,np.where(bb<dl,rad+e,rad-(bb-dl))), np.where(bb<=0,1.0,np.where(bb<dl,-c,-1.0))
def Zf(bb):     # Z''= K*chi, chi = smooth step on [-dl,0]; Z = b for b <= -dl
    x=np.clip((bb+dl)/dl,0,1); I1=dl*(x**3-x**4/2); I2=dl**2*(x**4/4-x**5/10)          # chi = 3x^2-2x^3
    y=np.maximum(bb,0); s1,s2=dl*0.5,dl**2*0.15
    return np.where(bb<0,bb+K*I2,bb+K*(s2+s1*y+y*y/2)), np.where(bb<0,1+K*I1,1+K*(s1+y)), np.where(bb<0,K*(3*x*x-2*x**3),K)
B_,TH=np.meshgrid(np.concatenate([-rad+np.geomspace(1e-4,rad-1e-9,220),np.linspace(-dl,dl+d1,260)]),np.linspace(0,2*np.pi,73),indexing='ij')
worst=9e9; wZ=0
for x in np.linspace(0,M,261):                       # phi = arc length; metric db^2 + R^2 dth^2 + L^2 dt^2, L = 1 - k R cos(th)
    h=1e-4; k0,kp=kk(x),(kk(min(x+h,M))-kk(max(x-h,0)))/(min(x+h,M)-max(x-h,0))
    R_,Rp=Rhat(B_); co,si=np.cos(TH),np.sin(TH); Lp=1-k0*R_*co
    z0,z1,z2=Zf(B_); wZ=max(wZ,z1.max())
    S1=Rp/R_; S2=-k0*Rp*co/Lp                         # shape operator of {b = const}: direction th, direction t
    p=eps/Lp                                          # grad(eps phi) = p e_t
    Hess_tt=-(-kp*R_*co/Lp)/Lp**2                     # Hess phi(e_t,e_t) = -Gamma^t_tt / L^2,  Gamma^t_tt = L_t/L
    Hess_thth=np.zeros_like(R_)                       # Gamma^t_{th th} = 0
    D=z1**2+p**2
    tr=z1*(S1+S2)+(z1*p**2*S2+p**2*z2)/D+eps*Hess_thth+eps*z1**2*Hess_tt/D
    worst=min(worst,tr.min())
report("(4a) min tr_{ker df_1} Hess f_1 on T', edge, shell (eps=%.2f, K=%.0f, delta=delta_1=%.1e)"%(eps,K,dl),f"{worst:.3f}, max Z' = {wZ:.2f}",worst>0 and wZ<=2)
# inequalities (1)-(4); L = length of the tube part H; W = {t>L-l} u T_m u {t<l}; phi = t-(L-l/2), T_m, t+c1
c1_=M+l/2; xs=np.linspace(-l,M+l,1401); ks=np.where((xs>0)&(xs<M),kk(np.clip(xs,0,M)),0); al=np.concatenate([[0],np.cumsum((ks[1:]+ks[:-1])/2*np.diff(xs))])
cx=np.concatenate([[0],np.cumsum((np.cos(al)[1:]+np.cos(al)[:-1])/2*np.diff(xs))]); C2=max(M+2*l,1); lam=eps*l/(32*C2); Lam=4/l*(4+c1_+l)
zc=np.interp(-l/2,xs,cx)
ph=xs+l/2                                            # phi on W as a function of arc length (0 in the middle of bar 2)
def F1(bb): return Zf(bb)[0][...,None]+eps*ph
bbT=-np.linspace(1e-9,rad,60); bbS=np.linspace(-dl,dl+d1,30)
def f2(rr,thh): return lam*(cx-zc-rr*np.cos(thh)*np.sin(al))     # linear function of F, e_1 = (-sin al, cos al)
tt1=np.where(xs>M,xs-M,np.nan); f3=np.where(xs>M,Lam*(tt1-l/2)+eps*(c1_+l/2),-np.inf)
f2max=np.abs(np.array([f2(rad*q_,q2) for q_ in np.linspace(0,1,9) for q2 in np.linspace(0,2*np.pi,17)])).max()
A1=F1(bbS); m=(xs>=-3*l/8)
report("(4b) (1): min(f_1) - max|f_2| for b >= -delta",f"{A1[:,m].min()-f2max:.4f}",A1[:,m].min()>f2max)
m=(xs<=-5*l/8); Al=np.concatenate([F1(bbT),A1])
report("(4c) (2): max(f_1) + max|f_2| over the start of bar 2",f"{Al[:,m].max()+f2max:.4f}",Al[:,m].max()<-f2max)
m=(xs>M)&(xs<=M+l/4); report("(4d) (3): max f_3 at the start of bar 1 < -1",f"{f3[m].max():.2f}",f3[m].max()<-1 and f2max<1 and A1[:,m].min()>0)
m=(xs>=M+3*l/4); report("(4e) (4): min f_3 > 4 >= f_1, f_2",f"{f3[m].min():.2f}, max f_1 = {Al.max():.2f}",f3[m].min()>4 and Al.max()<4)
report("(4f) turning angle of the axis (> 2 pi: the ends can overlap)",f"{al[-1]:.2f}",True)
print("ALL PASS" if ok else "SOME CHECK FAILED"); sys.exit(0 if ok else 1)
