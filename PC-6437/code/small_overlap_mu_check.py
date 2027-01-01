"""Section 4.13, Step 1: Lemma 4.14 for the collar of Lemma 2.12 with mu != 0 (numerical check, not a part of the proof).
Written by the fresh-context reviewer (review 20, reviews/scratch20/t2_lemma414_mu.py, with ps.py = power_series3.py);
only the last part (several seeds, assertions) was added.  Run: python3 code/small_overlap_mu_check.py   (about 3 s)
Lemma 4.14 for the collar of Lemma 2.12 (with mu, P_sigma = P + theta sigma P'), compared with ghat = delta + theta h (Lemma 2.10).
Local data: graph z=u(x,y); alpha, mu arbitrary; P, P' power series solutions of div P=-alpha H, div P'=-alpha mu (Y=0 as outside V^+).
 collar: gamma_sigma = gamma+theta(sigma^2-sigma)T_theta, T_theta = 2 alpha A+L_{P+theta P'}gamma+theta alpha mu gamma.
 outside: ghat = (1-theta s mu/J)ds^2+(1+theta s mu/J)gamma_s, x -> f+s nu (used also for s<0, the extension to the inner side)."""
import numpy as np, sys
from power_series3 import *
SEEDS=(1,2,3,4)
if len(sys.argv)<2:
    import subprocess
    ps=[subprocess.Popen([sys.executable,__file__,str(k)]) for k in SEEDS]
    bad=sum(p.wait()!=0 for p in ps); print('ALL PASS' if bad==0 else 'FAIL'); sys.exit(bad)
rng=np.random.default_rng(int(sys.argv[1]))
X,Y,S=var(0),var(1),var(2)
def rp(sc,c0,deg=6):
    c=np.zeros(M)
    for n,(i,j,k) in enumerate(idx):
        if k==0 and 0<i+j<=deg: c[n]=sc*rng.normal()/(1+i+j)
    c[0]=c0; return P(c)
def dot(a,b): return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
u=rp(.6,0.); al=rp(.5,1.2); mu=rp(1.5,2.0); f=[X,Y,u]
e=[[f[a].d(i) for a in range(3)] for i in range(2)]
n=[e[0][1]*e[1][2]-e[0][2]*e[1][1],e[0][2]*e[1][0]-e[0][0]*e[1][2],e[0][0]*e[1][1]-e[0][1]*e[1][0]]; q=dot(n,n).sqrt().inv(); nu=[q*a for a in n]
g=[[dot(e[i],e[j]) for j in range(2)] for i in range(2)]; A=[[dot([nu[a].d(i) for a in range(3)],e[j]) for j in range(2)] for i in range(2)]
gi=inv2(g); tr=lambda B: sum((gi[i][j]*B[i][j] for i in range(2) for j in range(2)),C(0.)); H=tr(A); sq=(g[0][0]*g[1][1]-g[0][1]*g[1][0]).sqrt()
def solve_div(rhs):
    P2=rp(.7,.4); p0=np.zeros(M)
    for j in range(6): p0[pos[(0,j,0)]]=.5*rng.normal()
    return [((sq*rhs-(sq*P2).d(1)).integ(0)+P(p0))/sq,P2]
def lie(V,h): return [[V[0]*h[i][j].d(0)+V[1]*h[i][j].d(1)+sum((h[k][j]*V[k].d(i)+h[i][k]*V[k].d(j) for k in range(2)),C(0.)) for j in range(2)] for i in range(2)]
Pv=solve_div(-(al*H)); Pp=solve_div(-(al*mu))
def lapl(a): return (sum(((sq*(gi[i][0]*a.d(0)+gi[i][1]*a.d(1))).d(i) for i in range(2)),C(0.))/sq).v()
n2=lambda B:(np.trace(np.linalg.solve(val(g),val(B))@np.linalg.solve(val(g),val(B))))
def run(th,sig0):
    sg=S+1.0                                                             # base point sigma=1
    W=[Pv[i]+th*Pp[i] for i in range(2)]; LW=lie(W,g)
    T=[[2*al*A[i][j]+LW[i][j]+th*al*mu*g[i][j] for j in range(2)] for i in range(2)]
    gs=[[g[i][j]+th*(sg*sg-sg)*T[i][j] for j in range(2)] for i in range(2)]
    Ps=[Pv[i]+th*sg*Pp[i] for i in range(2)]
    gsi=inv2(gs); s=C(0.)
    gr=lambda a,b: sum((gsi[i][j]*a.d(i)*b.d(j) for i in range(2) for j in range(2)),C(0.)); PD=lambda a: Ps[0]*a.d(0)+Ps[1]*a.d(1)
    for _ in range(N+2): s=(th*PD(s)+al*(1.-th*th*gr(s,s)).sqrt()).integ(2)       # (4.13)
    rt=(1.-th*th*gr(s,s)).sqrt(); xp,yp=X,Y
    for _ in range(N+2): xp,yp=X+(th*PD(xp)-th*th*al*gr(s,xp)/rt).integ(2),Y+(th*PD(yp)-th*th*al*gr(s,yp)/rt).integ(2)
    h=sig0-1.; sh=lambda a:a.shift_s(h)
    gsh=[[sh(gs[i][j]) for j in range(2)] for i in range(2)]; Psh=[sh(a) for a in Ps]; r=th*sh(s); xq,yq=sh(xp),sh(yp)
    Pl=[gsh[i][0]*Psh[0]+gsh[i][1]*Psh[1] for i in range(2)]
    G=[[gsh[0][0],gsh[0][1],th*Pl[0]],[gsh[1][0],gsh[1][1],th*Pl[1]],[th*Pl[0],th*Pl[1],th*th*(al*al+Psh[0]*Pl[0]+Psh[1]*Pl[1])]]
    Rc=scal(G); Hr=hess(G,r); J=np.array([[a.d(i).v() for i in range(3)] for a in (xq,yq,r)]); Ji=np.linalg.inv(J)
    G2=Ji.T@val(G)@Ji; H2=Ji.T@Hr@Ji                                       # in the coordinates (p',r)
    # ghat in its own normal coordinates about the face s=0, at the point (p',r)
    Jac=(1.+S*H+S*S*((A[0][0]*A[1][1]-A[0][1]*A[1][0])/(g[0][0]*g[1][1]-g[0][1]*g[1][0])))
    fs=[f[a]+S*nu[a] for a in range(3)]; gm=[[dot([fs[a].d(i) for a in range(3)],[fs[a].d(j) for a in range(3)]) for j in range(2)] for i in range(2)]
    N2=1.-th*S*mu/Jac; om=1.+th*S*mu/Jac; gg=[[om*gm[i][j] for j in range(2)] for i in range(2)]; ggi=inv2(gg); rr=C(0.)
    gg2=lambda a,b: sum((ggi[i][j]*a.d(i)*b.d(j) for i in range(2) for j in range(2)),C(0.))
    for _ in range(N+2): rr=(N2.sqrt()*(1.-gg2(rr,rr)).sqrt()).integ(2)
    rt=(1.-gg2(rr,rr)).sqrt(); a1,b1=X,Y
    for _ in range(N+2): a1,b1=X+(-(N2.sqrt()*gg2(rr,a1)/rt)).integ(2),Y+(-(N2.sqrt()*gg2(rr,b1)/rt)).integ(2)
    # point with ghat-normal coordinates (p'0,r0), p'0=(xq,yq)(0), r0=r(0): Newton
    r0=r.v(); tgt=np.array([xq.v(),yq.v(),r0]); z=np.array([tgt[0],tgt[1],r0])
    def ev(P_,z): return sum(P_.c[m]*z[0]**i*z[1]**j*z[2]**k for m,(i,j,k) in enumerate(idx) if P_.c[m]!=0)
    dd=[[a.d(i) for i in range(3)] for a in (a1,b1,rr)]
    for _ in range(6):
        F=np.array([ev(a1,z),ev(b1,z),ev(rr,z)])-tgt; z=z-np.linalg.solve(np.array([[ev(d_,z) for d_ in row] for row in dd]),F)
    Gh=[[gg[0][0],gg[0][1],C(0.)],[gg[1][0],gg[1][1],C(0.)],[C(0.),C(0.),N2]]
    Xs=[X+z[0],Y+z[1],S+z[2]]; Gh=[[subs(Gh[i][j],Xs) for j in range(3)] for i in range(3)]; rrs=subs(rr,Xs); Jh=np.array([[ev(d_,z) for d_ in row] for row in dd]); Jhi=np.linalg.inv(Jh)
    Hh=Jhi.T@hess(Gh,rrs)@Jhi; Gh2=Jhi.T@val(Gh)@Jhi
    Q=H2[:2,:2]-Hh[:2,:2]; g0=np.linalg.inv(val(g)); nQ=np.sqrt(np.trace(g0@Q@g0@Q)); T0=val(T); nT=np.sqrt(np.trace(g0@T0@g0@T0))
    # limit R0-2mu/alpha of R(g^c)
    Tv=T; As=[[A[i][j]+(sig0-1)*(Tv[i][j]/al) for j in range(2)] for i in range(2)]; a0=al.v()
    R0=-n2(A)-n2(As)+(2/a0)*(-lapl(al)+(Pv[0]*H.d(0)+Pv[1]*H.d(1)).v())+(6*sig0**2-6*sig0+1)*n2(T)/a0**2-2*mu.v()/a0
    return dict(d=-r0/th,shift=np.hypot(tgt[0],tgt[1])/th,cross=max(abs(G2[2,0]),abs(G2[2,1]),abs(G2[2,2]-1),abs(Gh2[2,0]),abs(Gh2[2,1]),abs(Gh2[2,2]-1)),
        hdiff=abs(G2[:2,:2]-Gh2[:2,:2]).max()/th,hg=abs(G2[:2,:2]-val(g)).max()/th,nQ=nQ,ratio=(nQ*th/abs(r0) if r0 else nQ),trQ=np.trace(np.linalg.inv(val(g))@Q)/th,lim=abs(Q-r0/th*T0/a0**2).max()/th,
        H1=np.trace(np.linalg.solve(G2[:2,:2],H2[:2,:2]))-(H.v()+th*mu.v()),R=Rc,Rerr=(Rc-R0)/th, trT=np.trace(g0@T0))
ok=True; out=[]
for sig0 in (1.0,.7,.3,.0):
    for th in (1e-2,1e-3,1e-4):
        o=run(th,sig0)
        # (a) d<=3 theta, (b),(c),(e): bounded after division by theta; first and second fundamental form of the outer face at sigma=1
        ok&=-1e-12<=o['d']<=3 and (sig0>0 or o['d']>=1/3)
        ok&=o['shift']<=5 and o['hdiff']<=10 and o['hg']<=10 and o['ratio']<=10 and abs(o['trQ'])<=20 and o['cross']<1e-9
        ok&=abs(o['H1'])<=10*th and abs(o['Rerr'])<=50
        if sig0==1.0: ok&=o['nQ']<1e-12 and abs(o['H1'])<1e-12
        if th==1e-4: out.append("sigma=%.1f: d/th=%.3f |Q|th/|r|=%.3f trQ/th=%+.3f (R-lim)/th=%+.2f"%(sig0,o['d'],o['ratio'],o['trQ'],o['Rerr']))
print("seed %s: H=%.3f |A|^2=%.3f mu=%.2f alpha=%.2f; theta=1e-4: %s  %s"%(sys.argv[1],H.v(),n2(A),mu.v(),al.v(),"; ".join(out),"PASS" if ok else "FAIL"))
sys.exit(0 if ok else 1)
