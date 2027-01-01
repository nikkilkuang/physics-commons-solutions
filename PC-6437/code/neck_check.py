#!/usr/bin/env python3
"""Checks for Section 4.14 of solution.md (Theorem 8, one long straight bar).
usage: python3 neck_check.py PART ...   (without PART: all parts one after the other, about 2 min)
  A        identities with sympy (exact): leaves of zeta_b (4.49), walls {x^2+s^2=1} and {U_+=0}, projection of the plane in Lemma 4.22
  B1-B4    exit X of Lemma 4.23: mean curvature of {U=0}, signs in Lemma 4.23(v), for two rounded quadrants (r0) and two values of eps
  L        leaves of zeta_b, comparisons in Lemma 4.23(iv), the bar lies in X, area of Q_X
  C        Lemma 4.22 for zeta_b on the walls of X
  D,D4-D6  chimney K of Lemma 4.21 for Y_c = 8, 4, 12, 4
Floating point tests with explicit parameters (except part A); not a part of the proof.
Names: tee = exit X, neck = bar, t = height h, R_p = 12, Q_+ = Q_X, f_rot, f_in, f_b = zeta_b, zeta_a, zeta_c,
Q_- = Q_K, Y_- = Y_c, t_3 = h_3, a = w, a_1 = w_1, e_3 = e_0, e_4 = e', t_g' = h_0, t_- = h_1
(the script tests the unmixed wall a = max(...); D9 estimates its distance from g in the region t_g' <= t <= t_g'' < t_- where the text mixes them)."""
import sys, numpy as np, sympy as sp
rng = np.random.default_rng(1)
ok = True
def rep(name, cond, info=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ")+name+("   "+info if info else ""), flush=True)

# ---------- Part A
def partA():
    x,y,t,s,Y,mu,Rp = sp.symbols('x y t sigma Y mu R_p', real=True)
    psi = Rp-mu*x**2/2-s*(Y**2-y**2)/(2*Y)
    N = (1+sp.diff(psi,x)**2)*sp.diff(psi,y,2)+(1+sp.diff(psi,y)**2)*sp.diff(psi,x,2)-2*sp.diff(psi,x)*sp.diff(psi,y)*sp.diff(psi,x,y)
    rep("A1 leaves of f_rot", sp.simplify(N-(s/Y*(1+mu**2*x**2)-mu*(1+s**2*y**2/Y**2)))==0)
    # tr_Pi Hess f for f=-(Rp-t-mu x^2/2)/G equals -N/(G*(1+|grad psi|^2)) on the leaf
    G = (Y**2-y**2)/(2*Y); f = -(Rp-t-mu*x**2/2)/G
    X=[x,y,t]; g=sp.Matrix([sp.diff(f,v) for v in X]); H=sp.hessian(f,X)
    tr = H.trace()-(g.T*H*g)[0]/(g.T*g)[0]
    sig = (Rp-t-mu*x**2/2)/G
    rhs = -(sig/Y*(1+mu**2*x**2)-mu*(1+sig**2*y**2/Y**2))/(G*(1+mu**2*x**2+sig**2*y**2/Y**2))
    vals={x:sp.Rational(7,5),y:37,t:sp.Rational(3,2),Y:50,mu:sp.Rational(1,25),Rp:12}
    rep("A2 trace of the Hessian on the leaf", sp.simplify((tr-rhs).subs(vals))==0)
    # wall u=rho(x)-d, with |grad d|=1, D^2 d = k tau tau : use d = |(y,t)| (k=1/d) and general rho
    r=sp.symbols('r',positive=True); rho=sp.Function('rho')
    d=sp.sqrt(y**2+t**2); u=rho(x)-d
    gu=sp.Matrix([sp.diff(u,v) for v in X]); Hu=sp.hessian(u,X)
    num=(gu.T*gu)[0]*Hu.trace()-(gu.T*Hu*gu)[0]
    rep("A3 mean curvature of {rho(x)=d}", sp.simplify(num-(sp.diff(rho(x),x,2)-(1+sp.diff(rho(x),x)**2)/d))==0)
    # tube x^2+s^2=1, s=c-d
    c=sp.symbols('c',real=True); ss=c-d; Ps=(x**2+ss**2)/2
    gp=sp.Matrix([sp.diff(Ps,v) for v in X]); Hp=sp.hessian(Ps,X)
    num=(gp.T*gp)[0]*Hp.trace()-(gp.T*Hp*gp)[0]
    th=sp.symbols('theta',real=True)
    # on x=cos th, s = sin th : numerator should be 1-s/d
    e=sp.simplify(num)
    test=[]
    for (a,b,q) in [(0.3,1.9,0.7),(1.2,2.0,0.2),(0.1,2.5,0.95)]:
        dd=float(np.hypot(a,b)); cc=q+dd
        test.append(float(e.subs({y:a,t:b,c:cc,x:np.sqrt(1-q*q)}))-(1-q/dd))
    rep("A4 mean curvature of {x^2+s^2=1} is 1-s k_d", max(map(abs,test))<1e-10)
    a=sp.Function('a')(y,t); u=x-1+a
    gu=sp.Matrix([sp.diff(u,v) for v in X]); Hu=sp.hessian(u,X)
    num=sp.expand((gu.T*gu)[0]*Hu.trace()-(gu.T*Hu*gu)[0])
    ay,at=sp.diff(a,y),sp.diff(a,t)
    C=(1+at**2)*sp.diff(a,y,2)+(1+ay**2)*sp.diff(a,t,2)-2*ay*at*sp.diff(a,y,t)
    rep("A5 wall x=1-a", sp.simplify(num-C)==0)
    # edge lemma: tr_Pi(L^T D L) = h - (1-X^2) D(w,w)
    z1,zn,k=sp.symbols('z_1 z_n kappa',real=True)
    D=sp.Matrix(3,3,lambda i,j: sp.Symbol('D%d%d'%(min(i,j),max(i,j)),real=True))
    L=sp.diag(1,1,k); M=L*D*L
    m=sp.Matrix([z1,0,k*zn]); tr=M.trace()-(m.T*M*m)[0]/(m.T*m)[0]
    w=sp.Matrix([zn,0,-z1])/sp.sqrt(z1**2+zn**2); h=D[1,1]+(w.T*D*w)[0]
    X2=1-z1**2*(1-k**2)/(z1**2+k**2*zn**2)
    rep("A6 edge lemma, projection of the plane", sp.simplify(tr-(h-(1-X2)*(w.T*D*w)[0]))==0)

# ---------- helpers
def m0(z):  # even, convex, =|z|/2 for |z|>=1
    a=np.abs(z); return np.where(a<1,(-z**4+6*z**2+3)/16,a/2)
def m1(z): return np.where(np.abs(z)<1,(-4*z**3+12*z)/16,np.sign(z)/2)
def m2(z): return np.where(np.abs(z)<1,(12-12*z**2)/16,0.)
def smax(A,B,eps):
    """A,B = (value, grad(n,3), hess(n,3,3))"""
    z=(A[0]-B[0])/eps; p=0.5+m1(z)
    v=(A[0]+B[0])/2+eps*m0(z)
    g=p[:,None]*A[1]+(1-p)[:,None]*B[1]; dg=A[1]-B[1]
    H=p[:,None,None]*A[2]+(1-p)[:,None,None]*B[2]+(m2(z)/eps)[:,None,None]*dg[:,:,None]*dg[:,None,:]
    return v,g,H
def dist_Q(e,ta,r0):
    """distance to the quadrant {e>=0,ta>=0} with a corner rounded by a circle of radius r0; returns d, phi, k_d"""
    c1=e-r0; c2=ta-r0
    d=np.where(e>=r0,-ta,np.where(ta>=r0,-e,np.hypot(c1,c2)-r0))
    phi=np.where(e>=r0,0.,np.where(ta>=r0,np.pi/2,np.arctan2(-c1,-c2)))
    k=np.where((e>=r0)|(ta>=r0),0.,1/np.maximum(np.hypot(c1,c2),1e-9))
    return d,phi,k
def meancurv_num(g,H):
    q=np.einsum('ni,ni->n',g,g)
    return (q*np.einsum('nii->n',H)-np.einsum('ni,nij,nj->n',g,H,g))/q**1.5

Rc,Rp,Y,hh=8.,12.,400.,0.25; mu=2/Y
def u1(P):
    x,y,t=P.T; n=len(x); g=np.stack([2*x,0*x,-1+0*x],1); H=np.zeros((n,3,3)); H[:,0,0]=2; return x**2-2-t,g,H
def ur(P,r0,sgn=1):
    x,y,t=P.T; n=len(x); d,phi,k=dist_Q(sgn*y-Y,t-Rc,r0)
    g=np.stack([x/2,sgn*np.sin(phi),np.cos(phi)],1); H=np.zeros((n,3,3)); H[:,0,0]=0.5
    ty,tt=sgn*np.cos(phi),-np.sin(phi)
    H[:,1,1]=-k*ty**2; H[:,1,2]=H[:,2,1]=-k*ty*tt; H[:,2,2]=-k*tt**2
    return 6+x**2/4-d,g,H
def u3(P,s):
    x,y,t=P.T; n=len(x); g=np.stack([s+0*x,0.2*y/Y**2,0*x],1); H=np.zeros((n,3,3)); H[:,1,1]=0.2/Y**2
    return s*x-3.9+0.1*y**2/Y**2,g,H
def U(P,eps,r0):
    A=smax(u1(P),ur(P,r0,1),eps); A=smax(A,ur(P,r0,-1),eps); A=smax(A,u3(P,1),eps); return smax(A,u3(P,-1),eps)
def frot(P):
    """value, gradient, hessian of f_rot"""
    x,y,t=P.T; G=(Y*Y-y*y)/(2*Y); G1=-y/Y; G2=-1/Y; E=Rp-t-mu*x*x/2
    f=-E/G; g=np.stack([mu*x/G, E*G1/G**2, 1/G],1); n=len(x); H=np.zeros((n,3,3))
    H[:,0,0]=mu/G; H[:,0,1]=H[:,1,0]=-mu*x*G1/G**2; H[:,1,2]=H[:,2,1]=-G1/G**2
    H[:,1,1]=E*(G2/G**2-2*G1**2/G**3)
    return f,g,H
def wall_points(eps,r0,n,tmax=16.):
    """points of {U=0}: start inside at random points, go in random directions, bisection"""
    pts=[]
    # interior points
    y=np.concatenate([Y+1-12*rng.random(n//2)*rng.random(n//2)*1.0, (2*rng.random(n//2)-1)*(Y-6)])
    t=np.where(y>Y-6, -1.9+3.5*rng.random(n), -1.9+(tmax+1.9)*rng.random(n)); x=0*y
    P=np.stack([x,y,t],1); P=P[U(P,eps,r0)[0]<-1e-3]
    a=rng.normal(size=(len(P),3)); a/=np.linalg.norm(a,axis=1)[:,None]
    lo=np.zeros(len(P)); hi=np.full(len(P),0.05)
    for _ in range(34):
        v=U(P+hi[:,None]*a,eps,r0)[0]; hi=np.where(v<0,hi*1.25,hi)
    good=U(P+hi[:,None]*a,eps,r0)[0]>0
    P,a,lo,hi=P[good],a[good],lo[good],hi[good]
    for _ in range(44):
        mid=(lo+hi)/2; v=U(P+mid[:,None]*a,eps,r0)[0]; lo=np.where(v<0,mid,lo); hi=np.where(v<0,hi,mid)
    W=P+hi[:,None]*a
    return W[(np.abs(W[:,1])<=Y+1)&(W[:,2]<tmax)]

def partB(cases,n=80000):
    for (r0,eps) in cases:
        if True:
            W=wall_points(eps,r0,n)
            v,g,H=U(W,eps,r0); mc=meancurv_num(g,H)
            f,fg,fH=frot(W); G=(Y*Y-W[:,1]**2)/(2*Y)
            dom=(np.abs(W[:,1])<Y-hh)&(W[:,2]<Rp-1)
            pr=np.einsum('ni,ni->n',g,fg)*G
            rep("B1 tee r0=%g eps=%g: mean curvature of the wall > 0"%(r0,eps), mc.min()>0, "min %.4g at %s, %d points"%(mc.min(),np.round(W[mc.argmin()],3),len(W)))
            rep("B2 <grad U, G grad f_rot> < 0 on the domain of f_rot", pr[dom].max()<0, "max %.4g at %s"%(pr[dom].max(),np.round(W[dom][pr[dom].argmax()],3)))
            up=W[:,2]>Rp-2
            rep("B3 dU/dt <= 0 for t > R_p-2", g[up,2].max()<=1e-12, "max %.3g"%g[up,2].max())
            inn=np.abs(W[:,1])>Y-4*hh
            rep("B4 dU/d|y| >= 0 for |y| > Y-4h", (np.sign(W[inn,1])*g[inn,1]).min()>=-1e-12)
def partB2(n=150000):
    # leaves, all points of T_+
    y=np.concatenate([(2*rng.random(n)-1)*(Y-hh), Y-hh-30*rng.random(n)]); x=(2*rng.random(2*n)-1)*4; t=-2+13*rng.random(2*n)
    P=np.stack([x,y,t],1); P=P[U(P,0.01,1.0)[0]<=0]; P=P[(np.abs(P[:,1])<Y-hh)&(P[:,2]<Rp-1)]
    f,g,H=frot(P); q=np.einsum('ni,ni->n',g,g); tr=np.einsum('nii->n',H)-np.einsum('ni,nij,nj->n',g,H,g)/q
    G=(Y*Y-P[:,1]**2)/(2*Y)
    rep("B5 leaves of f_rot have the right sign", (tr*G).min()>0, "min of G tr Hess %.3g, %d points, sigma up to %.1f"%((tr*G).min(),len(P),(-f).max()))
    # crossings
    def sl(yv,tv,m=200000):
        P=np.stack([(2*rng.random(m)-1)*4, np.full(m,yv) if yv is not None else (2*rng.random(m)-1)*Y, -2+13*rng.random(m) if tv is None else np.full(m,tv)],1)
        return P[U(P,0.01,1.0)[0]<=0.01]
    fin=lambda y:-6/hh+(Y-y)
    P=sl(Y-hh,None); rep("C1 y=Y-h: f_in > f_rot", fin(Y-hh)>frot(P)[0].max(), "%.2f > %.2f"%(fin(Y-hh),frot(P)[0].max()))
    P=sl(Y-4*hh,None); rep("C2 y=Y-4h: f_in < f_rot", fin(Y-4*hh)<frot(P)[0].min(), "%.2f < %.2f"%(fin(Y-4*hh),frot(P)[0].min()))
    P=sl(None,Rp-2); P=P[np.abs(P[:,1])<Y-hh]; rep("C3 t=R_p-2: f_b < f_rot", -0.5<frot(P)[0].min(), "-0.5 < %.3f"%frot(P)[0].min())
    P=sl(None,Rp-1); P=P[np.abs(P[:,1])<Y-hh]; rep("C4 t=R_p-1: f_b > f_rot", 0>frot(P)[0].max(), "0 > %.2g"%frot(P)[0].max())
    # neck inside, constant cross-section above
    a=2*np.pi*rng.random(n); y=(2*rng.random(n)-1)*(Y+1); P=np.stack([np.cos(a),y,np.sin(a)],1)
    rep("C5 the neck lies inside the tee", U(P,0.01,1.0)[0].max()<-0.5, "max U %.3f"%U(P,0.01,1.0)[0].max())
    P=np.stack([(2*rng.random(n)-1)*4.2,(2*rng.random(n)-1)*Y,14+3*rng.random(n)],1); v,g,H=U(P,0.01,1.0); s=v<=0.01
    rep("C6 constant cross-section for t >= 14", np.abs(g[s,2]).max()<1e-12)
    s=v<=0; print("     area of Q_+ about %.0f"%(s.mean()*8.4*2*Y))

def partC(C0=400., n=60000):
    """edge lemma on the walls of the tee: trace of Hess(f_rot o xi) on ker d(f_rot o xi), and all planes near the critical points"""
    eps,r0=0.05,1.0
    W=wall_points(eps,r0,n); W=np.concatenate([W, np.stack([0.02*rng.normal(size=5000),2*rng.normal(size=5000),0*np.zeros(5000)],1)])
    # project the added points to the bottom of the trough
    k=len(W)-5000; W[k:,2]=W[k:,0]**2-2
    dom=(np.abs(W[:,1])<Y-hh)&(W[:,2]<Rp-1); W=W[dom]
    v,g,H=U(W,eps,r0); ng=np.linalg.norm(g,axis=1); nn=g/ng[:,None]
    f,fg,fH=frot(W); G=(Y*Y-W[:,1]**2)/(2*Y); fg=fg*G[:,None]; fH=fH*G[:,None,None]
    # orthonormal frame e1,e2,n
    a=np.where(np.abs(nn[:,[0]])<0.9,np.array([[1.,0,0]]),np.array([[0,1.,0]])); e1=a-np.einsum('ni,ni->n',a,nn)[:,None]*nn; e1/=np.linalg.norm(e1,axis=1)[:,None]; e2=np.cross(nn,e1)
    E=np.stack([e1,e2,nn],2)
    D=np.einsum('nia,nij,njb->nab',E,fH,E); z=np.einsum('nia,ni->na',E,fg)
    II=np.einsum('nia,nij,njb->nab',E,H,E)[:,:2,:2]/ng[:,None,None]
    worst=1e9; worst2=1e9
    for th in np.concatenate([np.linspace(0.001,np.pi-0.001,61),[np.pi/2]]):
        c,s=np.cos(th),np.sin(th); L=np.diag([1,1,c])
        A=np.zeros((len(W),3,3)); A[:,:2,:2]=II*s; A[:,2,2]=C0*s
        M=np.einsum('ab,nbc,cd->nad',L,D,L)-(s*z[:,2])[:,None,None]*A
        m=np.stack([z[:,0],z[:,1],c*z[:,2]],1); q=np.einsum('ni,ni->n',m,m)
        tr=np.einsum('nii->n',M)-np.einsum('ni,nij,nj->n',m,M,m)/np.maximum(q,1e-300)
        big=q>1e-12; worst=min(worst,tr[big].min())
        crit=q<0.01
        if crit.any():
            ev=np.linalg.eigvalsh(M[crit]); worst2=min(worst2,(ev[:,0]+ev[:,1]).min())
    rep("C7 edge lemma with C_0=%g: trace on the leaf planes >= 0"%C0, worst>0, "min %.3g"%worst)
    rep("C8 all planes near critical points", worst2>0, "min of the sum of the two smallest eigenvalues %.3g"%worst2)

def smax2(A,B,eps):
    """two variables (y,t): A,B = (value, a_y, a_t, a_yy, a_yt, a_tt)"""
    z=(A[0]-B[0])/eps; p=0.5+m1(z); q=1-p; c=m2(z)/eps; dy=A[1]-B[1]; dt=A[2]-B[2]
    return ((A[0]+B[0])/2+eps*m0(z), p*A[1]+q*B[1], p*A[2]+q*B[2], p*A[3]+q*B[3]+c*dy*dy, p*A[4]+q*B[4]+c*dy*dt, p*A[5]+q*B[5]+c*dt*dt)

def partD(Ym=8.,e3=0.05,tm=5e-4,k1=2e-5,r0=1.0,n=600000):
    t3=2*Ym+6; e4=1e-3*min(k1/2000,(tm/2)**2/2/20); eps=e4/4; tg1=tm/2; tg2=0.7*tm
    gs=lambda s:s*s/(1+np.sqrt(np.maximum(1-s**2,0)))
    g1=lambda s:s/np.sqrt(np.maximum(1-s**2,1e-12)); g2=lambda s:np.maximum(1-s**2,1e-12)**-1.5
    # a_1'' = g'' on [0,tm], smooth decrease to k1 on [tm,2tm], k1 afterwards; integrated by the trapezoidal rule from tm
    T=np.linspace(tm,2*tm,20001); w=(T-tm)/tm; st=1-w**3*(10-15*w+6*w*w); dd=g2(T)*st+k1*(1-st); hT=T[1]-T[0]
    d1=g1(tm)+np.concatenate([[0],np.cumsum((dd[1:]+dd[:-1])/2)*hT]); d0=gs(tm)+np.concatenate([[0],np.cumsum((d1[1:]+d1[:-1])/2)*hT])
    def a1(t):
        r=t-2*tm; A=t<=tm; B=(t>tm)&(t<2*tm)
        return (np.where(A,gs(np.minimum(t,tm)),np.where(B,np.interp(t,T,d0),d0[-1]+d1[-1]*r+k1*r*r/2)),
                np.where(A,g1(np.minimum(t,tm)),np.where(B,np.interp(t,T,d1),d1[-1]+k1*r)), np.where(A,g2(np.minimum(t,tm)),np.where(B,np.interp(t,T,dd),k1)))
    rep("D0 a_1(t_3+1) < e_3/2", a1(np.array([t3+1.]))[0][0]<e3/2, "%.4f < %.4f"%(a1(np.array([t3+1.]))[0][0],e3/2))
    def varpi(v):
        w=np.clip(v,0,1)
        return (np.where(v<=0,0,np.where(v>=1,0.15+0.5*(v-1)+0.5*(v-1)**2,w**3*w/4-w**5/10)), np.where(v<=0,0,np.where(v>=1,v-0.5,w**3-w**4/2)), np.where(v<=0,0,np.where(v>=1,1.,3*w**2-2*w**3)))
    def th(y):   # 0 for |y|<=Ym-1, 1 for |y|>=Ym
        w=np.clip(np.abs(y)-Ym+1,0,1); return w**3*(10-15*w+6*w*w), np.sign(y)*30*w**2*(1-w)**2, 60*w*(1-w)*(1-2*w)
    def ae(y,t,sg):
        d,phi,k=dist_Q(sg*y-Ym,t-3,r0); s=3-d; sp_=np.clip(s,0,1-1e-9)
        sy,st_=sg*np.sin(phi),np.cos(phi); ty,tt=sg*np.cos(phi),-np.sin(phi); G1,G2=g1(sp_),np.where(s>0,g2(sp_),0)
        return (gs(sp_),G1*sy,G1*st_,G2*sy*sy-G1*k*ty*ty,G2*sy*st_-G1*k*ty*tt,G2*st_*st_-G1*k*tt*tt),s,k
    def wall(y,t):
        A0,A1,A2=a1(t); h0,h1,h2=th(y); z=0*y
        a=(A0-e4*h0,-e4*h1,A1,-e4*h2,z,A2)
        W0,W1,W2=varpi(t3-t); c=e3/Ym**2
        b=(e3*(1+y*y/Ym**2)-c*W0, 2*c*y, c*W1, 2*c+z, z, -c*W2)
        (er,sr,kr),(el,sl,kl)=ae(y,t,1),ae(y,t,-1)
        late=t>t3
        a=tuple(np.where(late,(-9. if i==0 else 0.),a[i]) for i in range(6))
        M=smax2(smax2(smax2(a,b,eps),er,eps),el,eps)
        return M,np.maximum(sr,sl),np.where(sr>sl,kr,kl)
    # sample points: uniform, and concentrated near the foot and near the ends
    def rnd(m): return np.where(rng.random(m)<0.5,1,-1)
    ylist=[(2*rng.random(n)-1)*(Ym+1.3), rnd(n)*(Ym-1.2+2.6*rng.random(n)), (2*rng.random(n)-1)*(Ym+1.3), rnd(n)*(Ym+1-10**(-4*rng.random(n)))]
    tlist=[tg1+(t3+3)*rng.random(n), tg1+4*rng.random(n), tg1+4*tm*rng.random(n), tg1*10**(4*rng.random(n))]
    y=np.concatenate(ylist); t=np.concatenate(tlist)
    M,s,k=wall(y,t); a,ay,at,ayy,ayt,att=M
    side=(s<0.5); num=(1+at**2)*ayy+(1+ay**2)*att-2*ay*at*ayt
    rep("D1 side walls: mean curvature > 0", num[side].min()>0, "min %.3g at (y,t)=(%.3f,%.5f), %d points"%(num[side].min(),y[side][num[side].argmin()],t[side][num[side].argmin()],side.sum()))
    rep("D2 a_t >= 0", at[side].min()>=0, "min %.3g"%at[side].min())
    rep("D3 |grad a| <= 1 on the side walls", np.hypot(ay,at)[side].max()<=1, "max %.3f"%np.hypot(ay,at)[side].max())
    e=(s>=0.5)&(s<=1); rep("D4 for s >= 1/2 only the end tube counts", np.abs(a[e]-gs(s[e])).max()<1e-13)
    rep("D5 end tubes: mean curvature 1-s k_d >= 1/2", (1-s*k)[e].min()>=0.5-1e-9, "min %.3f"%(1-s*k)[e].min())
    n1=t<1; gap=(gs(np.minimum(t,1))-a)[n1&(s<=1)]
    rep("D6 the chimney contains the neck (a <= g(t))", gap.min()>-1e-12, "min of g-a: %.3g (e_4 = %.1g)"%(gap.min(),e4))
    far=(np.abs(y)>=Ym+1)&(t<1); rep("D7 wall = neck for |y| >= Y_-+1", np.abs(gs(t[far])-a[far]).max()<1e-13, "%d points"%far.sum())
    z=(t<=tm)&(np.abs(y)<=Ym-1); rep("D8 wall = neck for t_g' <= t <= t_-, |y| <= Y_- -1", np.abs(gs(t[z])-a[z]).max()<1e-15, "%d points"%z.sum())
    z=(t>=tg1)&(t<=tg2); dC=np.max(np.abs(np.stack([ay[z],at[z]-g1(t[z]),ayy[z],ayt[z],att[z]-g2(t[z])])),axis=0)
    rep("D9 C^2-distance of wall and neck for t_g' <= t <= t_g'' small", dC.max()<0.5, "max %.3g (tends to 0 with e_4, for a smooth set Q)"%dC.max())
    up=t>=t3; rep("D10 cross-section constant for t >= t_3", np.abs(at[up&(s<1)]).max()<1e-12)
    print("     Q_-: half width at y=0 %.4f, at |y|=Y_- -3: %.4f"%(1-e3,1-e3*(1+(Ym-3)**2/Ym**2)))

if __name__=="__main__":
    jobs={"A":partA,"B1":lambda:partB([(1.0,0.05)]),"B2":lambda:partB([(1.0,0.01)]),"B3":lambda:partB([(1e-6,0.05)]),"B4":lambda:partB([(1e-6,0.01)]),"L":partB2,"C":partC,"D":partD,"D4":lambda:partD(Ym=4.,e3=0.025,tm=4e-4,k1=2e-5),"D5":lambda:partD(Ym=12.,e3=0.025,tm=1.5e-4,k1=5e-6),"D6":lambda:partD(Ym=4.,e3=0.025,tm=4e-4,k1=2e-5,r0=1e-6)}
    for j in (sys.argv[1:] or list(jobs)): jobs[j]()
    print("ALL PASS" if ok else "SOME CHECKS FAILED")
