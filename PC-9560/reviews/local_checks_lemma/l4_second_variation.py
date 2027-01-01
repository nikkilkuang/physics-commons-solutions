"""Independent test of (4.6), (4.7) for NON-CONSTANT phi (referee script).  No symmetry at all, W curved and minimal, ambient metric curved, walls curved, contact angles constant.
W: minimal surface in R^3 from Weierstrass data F(z)=1/z^2+c0+c1 z, g(z)=z+d z^2 restricted so that there are no periods (g=z for annuli), or polynomial data (discs/annuli, no periods), z=exp(s+i th).
Ambient metric e^{2f} delta with f = f0(s,th)+rho^2 f2(s,th)+rho^3 f3 in Fermi coordinates (s,th,rho) of W: d_N f = 0 on W, so W is minimal in the curved metric too; angles are conformally invariant.
Walls: s = s0 + a(th) rho + b(th) rho^2 + c(th) rho^3, a fixed by the prescribed constant angle, b, c arbitrary.  W_tau = {rho = tau u(s,th)}, i.e. g-normal speed phi = e^{f0} u.
F(tau) = |W_tau| - cos(gS) s(tau) - cos(gT) t(tau) is integrated spectrally and differentiated numerically."""
import os,sys
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ[k]='1'
import numpy as np
from numpy.polynomial import polynomial as Po, legendre as Le
ok=True
class Lau:                                   # Laurent polynomial sum c_k z^k
    def __init__(s,d): s.d={k:complex(c) for k,c in d.items() if c!=0}
    def __call__(s,z): return sum(c*z**k for k,c in s.d.items()) if s.d else 0*z
    def D(s): return Lau({k-1:c*k for k,c in s.d.items() if k})
    def I(s): assert abs(s.d.get(-1,0).imag if False else 0)==0; return Lau({k+1:c/(k+1) for k,c in s.d.items() if k!=-1}),s.d.get(-1,0)
    def __mul__(s,o):
        if not isinstance(o,Lau): return Lau({k:c*o for k,c in s.d.items()})
        r={}
        for k,c in s.d.items():
            for l,e in o.d.items(): r[k+l]=r.get(k+l,0)+c*e
        return Lau(r)
    __rmul__=__mul__
    def __add__(s,o): r=dict(s.d); [r.__setitem__(k,r.get(k,0)+c) for k,c in o.d.items()]; return Lau(r)
class Weier:
    def __init__(w,F,g):
        one=Lau({0:1}); w.F,w.g=F,g; g2=g*g; w.P=[F*(one+g2*(-1))*.5,F*(one+g2)*.5j,F*g]; w.I=[p.I() for p in w.P]; w.dP=[p.D() for p in w.P]; w.dg=g.D(); w.dF=F.D()
        for (_,r) in w.I: assert abs(r.imag)<1e-14                    # no real periods:  Re(r log z) = r s
    def X(w,s,t): z=np.exp(s+1j*t); return np.array([(I(z)).real+r.real*s for I,r in w.I])
    def X1(w,s,t): z=np.exp(s+1j*t); a=np.array([p(z)*z for p in w.P]); return a.real,(1j*a).real
    def X2(w,s,t): z=np.exp(s+1j*t); a=np.array([p(z)*z+q(z)*z*z for p,q in zip(w.P,w.dP)]); return a.real,(1j*a).real,-a.real   # ss, st, tt
    def N(w,s,t): g=w.g(np.exp(s+1j*t)); q=1+abs(g)**2; return np.array([2*g.real,2*g.imag,abs(g)**2-1])/q
    def N1(w,s,t):
        z=np.exp(s+1j*t); g=w.g(z); q=1+abs(g)**2; n=np.array([2*g.real,2*g.imag,abs(g)**2-1]); out=[]
        for gd in (w.dg(z)*z,1j*w.dg(z)*z): m=2*(g.conjugate()*gd).real; out.append(np.array([2*gd.real,2*gd.imag,m])/q-n*m/q**2)
        return out
    def lam(w,s,t): z=np.exp(s+1j*t); return abs(z*w.F(z))*(1+abs(w.g(z))**2)/2
    def lam_s(w,s,t): z=np.exp(s+1j*t); g=w.g(z); return 1+(w.dF(z)*z/w.F(z)).real+2*(g.conjugate()*w.dg(z)*z).real/(1+abs(g)**2)      # d_s log lam
    def lap(w,s,t): z=np.exp(s+1j*t); return 4*abs(z*w.dg(z))**2/(1+abs(w.g(z))**2)**2                                         # (d_s^2+d_t^2) log lam = -K0 lam^2
def tri(rng,amp,m=3,q=2):                    # random function sum s^i cos(j th + ph); returns callable (s,t,ds,dt)
    co=[(amp*rng.normal()/(1+j+i),i,j,rng.uniform(0,6.28)) for i in range(q+1) for j in range(m+1)]
    def f(s,t,a=0,b=0):
        r=0*s*t
        for A,i,j,ph in co:
            c=1.0; e=i
            for _ in range(a): c*=e; e-=1
            if c==0: continue
            r=r+A*c*s**max(e,0)*(j**b)*np.cos(j*t+ph+b*np.pi/2)
        return r
    return f
def triD(rng,amp,m=3):                     # smooth functions on a disc: sum A r^i cos(j th+ph), i = j or j+2, r = e^s
    co=[(amp*rng.normal()/(1+j+i),j+2*i,j,rng.uniform(0,6.28)) for i in range(2) for j in range(m+1)]
    def f(s,t,a=0,b=0):
        r=0*s*t
        for A,i,j,ph in co: r=r+A*(float(i)**a)*(float(j)**b)*np.exp(i*s)*np.cos(j*t+ph+b*np.pi/2)
        return r
    return f
def fun1(rng,amp,m=3):
    f=tri(rng,amp,m,0); return lambda t,b=0:f(0*t,t,0,b)
def test(name,W,s0,s1,gS,gT,seed,amp=.25,disc=False,nt=128,ns=40,h=.02,uamp=.5):
    global ok
    rng=np.random.default_rng(seed); tr=triD if disc else tri; f0,f2,f3=tr(rng,amp),tr(rng,amp),tr(rng,amp); u=tr(rng,uamp); u0=1.0 if rng.random()<.5 else 0.0
    U=lambda s,t,a=0,b=0:u(s,t,a,b)+(u0 if a==b==0 else 0)
    bS,cS,bT,cT=[fun1(rng,.4) for _ in range(4)]; t=np.arange(nt)*2*np.pi/nt; dt=2*np.pi/nt; gx,gw=Le.leggauss(ns); hx,hw=Le.leggauss(16)
    s0=s1 if disc else s0; gS=gT if disc else gS; lS,lT=W.lam(s0+0*t,t),W.lam(s1+0*t,t); cotS,cotT=1/np.tan(gS),1/np.tan(gT)
    # n = -e_s at S, +e_s at T;  cos g = <n,nubar>, nubar = (a lam e_s + N)/sqrt(1+a^2 lam^2)
    aS=-cotS/lS; aT=cotT/lT; laS_t=(W.lam(s0+0*t,t+1e-5)-W.lam(s0+0*t,t-1e-5))/2e-5
    def fourier_d(y): k=np.fft.fftfreq(nt,1/nt); return np.fft.ifft(1j*k*np.fft.fft(y)).real
    walls=[('T',s1,aT,fourier_d(aT),bT,cT)]+([] if disc else [('S',s0,aS,fourier_d(aS),bS,cS)])
    fc=lambda s,th,r:f0(s,th)+r*r*f2(s,th)+r**3*f3(s,th)
    def endpt(sb,a,b,c,tau):                 # solve s = sb + a r + b r^2 + c r^3, r = tau U(s,th)
        s=sb+0*t
        for _ in range(60):
            r=tau*U(s,t); G=s-(sb+a*r+b(t)*r*r+c(t)*r**3); dG=1-(a+2*b(t)*r+3*c(t)*r*r)*tau*U(s,t,1,0); d=G/dG; s=s-d
            if np.abs(d).max()<1e-15: break
        return s,tau*U(s,t)
    def wall_area(sb,a,ad,b,c,r1):           # signed area of the wall between rho=0 and rho=r1(th)
        r=.5*(hx[:,None]+1)*r1; w=.5*hw[:,None]*r1; s=sb+a*r+b(t)*r*r+c(t)*r**3; sr=a+2*b(t)*r+3*c(t)*r*r; st=ad*r+b(t,1)*r*r+c(t,1)*r**3; th=np.broadcast_to(t,r.shape)
        Xs,Xt=W.X1(s,th); N=W.N(s,th); Ns,Nt=W.N1(s,th); A=(Xs+r*Ns)*sr+N; B=(Xs+r*Ns)*st+Xt+r*Nt; cr=np.cross(A,B,axis=0); return np.sum(w*np.exp(2*fc(s,th,r))*np.sqrt((cr**2).sum(0)))*dt
    slo=-14.0 if disc else None
    def F(tau):
        eT,rT=endpt(s1,aT,bT,cT,tau); tA=wall_area(s1,aT,walls[0][3],bT,cT,rT); sA=0.0
        if disc: lo=np.full(nt,slo)
        else: lo,rS=endpt(s0,aS,bS,cS,tau); sA=wall_area(s0,aS,walls[1][3],bS,cS,rS)
        s=lo+(eT-lo)*(gx[:,None]+1)/2; w=gw[:,None]*(eT-lo)/2; th=np.broadcast_to(t,s.shape); uu=U(s,th); r=tau*uu; Xs,Xt=W.X1(s,th); N=W.N(s,th); Ns,Nt=W.N1(s,th)
        A=Xs+r*Ns+tau*U(s,th,1,0)*N; B=Xt+r*Nt+tau*U(s,th,0,1)*N; cr=np.cross(A,B,axis=0); ar=np.sum(w*np.exp(2*fc(s,th,r))*np.sqrt((cr**2).sum(0)))*dt
        return ar-np.cos(gT)*tA-(0 if disc else np.cos(gS)*sA),sA,tA
    n=11; nd=h*np.cos(np.pi*(np.arange(n)+.5)/n); V=np.linalg.inv(np.vander(nd/h,n,increasing=True)); D=np.array([F(x) for x in nd]); C=V@D; F1,F2=C[1,0]/h,2*C[2,0]/h**2; sp,tp=C[1,1]/h,C[1,2]/h
    # --- right-hand side of (4.7)
    s=s0+(s1-s0)*(gx[:,None]+1)/2 if not disc else slo+(s1-slo)*(gx[:,None]+1)/2; w=np.broadcast_to(gw[:,None]*((s1-s0) if not disc else (s1-slo))/2,(ns,nt)); s=np.broadcast_to(s,(ns,nt)); th=np.broadcast_to(t,s.shape)
    L2=W.lam(s,th)**2; e0=np.exp(f0(s,th)); ph=e0*U(s,th); ps=e0*(U(s,th,1,0)+f0(s,th,1,0)*U(s,th)); pt=e0*(U(s,th,0,1)+f0(s,th,0,1)*U(s,th)); lf0=f0(s,th,2,0)+f0(s,th,0,2)
    J=np.sum(w*(ps**2+pt**2-(W.lap(s,th)+lf0)*ph**2))*dt
    Rg=-np.exp(-2*f0(s,th))*(4*(lf0/L2+2*f2(s,th))+2*(f0(s,th,1,0)**2+f0(s,th,0,1)**2)/L2); A2=np.exp(-2*f0(s,th))*2*W.lap(s,th)/L2
    bulk=-.5*np.sum(w*(Rg+A2)*ph**2*e0**2*L2)*dt; Rint=np.sum(w*Rg*e0**2*L2)*dt; bd={}; fl={}; gb=-np.sum(w*(W.lap(s,th)+lf0))*dt
    for nm,sb,a,ad,b,c in walls:
        o=sb+0*t; pb=np.exp(f0(o,t))*U(o,t); W0s=W.lam_s(o,t)+f0(o,t,1,0); sg=1 if nm=='T' else -1; J+=sg*np.sum(W0s*pb**2)*dt; gb+=sg*np.sum(W0s)*dt; ga=gT if nm=='T' else gS
        Xs,Xt=W.X1(o,t); Xss,Xst,Xtt=W.X2(o,t); N=W.N(o,t); Ns,Nt=W.N1(o,t); Pr,Pt=a*Xs+N,Xt; Prr=2*b(t)*Xs+a*a*Xss+2*a*Ns; Prt=ad*Xs+a*Xst+Nt; Ptt=Xtt; m=np.cross(Pr,Pt,axis=0); m/=np.sqrt((m**2).sum(0)); m*=np.sign((m*Xs).sum(0))
        dot=lambda p,q:(p*q).sum(0); E,Fm,G=dot(Pr,Pr),dot(Pr,Pt),dot(Pt,Pt); H0=-(G*dot(Prr,m)-2*Fm*dot(Prt,m)+E*dot(Ptt,m))/(E*G-Fm**2)
        Hg=np.exp(-f0(o,t))*(H0+2*(f0(o,t,1,0)*dot(Xs,m)+f0(o,t,0,1)*dot(Xt,m))/W.lam(o,t)**2); dl=np.exp(f0(o,t))*W.lam(o,t)*dt
        bd[nm]=(1 if nm=='S' else -1)/np.sin(ga)*np.sum(Hg*pb**2*dl); fl[nm]=np.sum(pb*dl)/np.sin(ga)
        nb=(a*W.lam(o,t)*Xs/W.lam(o,t)+N)/np.sqrt(1+(a*W.lam(o,t))**2); chk=np.abs(sg*dot(Xs/W.lam(o,t),nb)-np.cos(ga)).max(); assert chk<1e-12
    Q=J+bulk+sum(bd.values()); chi=1 if disc else 0
    e6=abs(tp-fl['T'])+(0 if disc else abs(sp-fl['S'])); good=abs(F2-Q)<2e-6*(1+abs(Q)) and abs(F1)<1e-7 and e6<1e-6 and abs(gb/(2*np.pi)-chi)<1e-6; ok&=good
    print(f"{name:34s} F'={F1:+.1e} F''={F2:+.8f} Q={Q:+.8f} diff={F2-Q:+.1e} | J={J:+.4f} bulk={bulk:+.4f} (int R={Rint:+.2f}) "+' '.join(f'{k}-term={v:+.4f}' for k,v in bd.items())+(f" | ds/dtau {sp:+.7f} vs {fl['S']:+.7f}" if not disc else '')+f" dt/dtau {tp:+.7f} vs {fl['T']:+.7f} | J(1)/2pi={gb/(2*np.pi):+.6f} {'ok' if good else 'FAIL'}",flush=True)
if __name__=='__main__':
    d=np.pi/180
    L=Lau; cat=Weier(L({-2:1.0}),L({1:1})); dc1=Weier(L({-2:1.0,0:.2+.1j,1:.06-.04j}),L({1:1})); dc2=Weier(L({-2:.8,0:-.15j,1:.05,2:.03+.05j}),L({1:1})); en=Weier(L({0:1,1:.3-.2j}),L({1:1,2:.25j})); en2=Weier(L({0:1.0,1:.2}),L({0:.4,1:.7,2:.2-.1j}))
    gam=np.arccos(-.4)                          # cos gamma_S = -(1/2-eta), eta = .1, the range used in Step 3
    test('catenoid, flat, 60/60',cat,-.5,.6,60*d,60*d,1,amp=0.)
    test('deformed catenoid 1, flat, 114/60',dc1,-.5,.4,gam,60*d,2,amp=0.)
    test('deformed catenoid 1, curved, 114/60',dc1,-.5,.4,gam,60*d,3)
    test('deformed catenoid 2, curved, 97/60',dc2,-.6,.3,97*d,60*d,4,amp=.3)
    test('deformed catenoid 2, curved, 35/145',dc2,-.4,.3,35*d,145*d,5,amp=.3)
    test('Enneper annulus 1, curved, 114/60',en,-.9,-.1,gam,60*d,6,amp=.3)
    test('Enneper annulus 2, curved, 50/80',en2,-1.,-.2,50*d,80*d,7,amp=.3)
    test('Enneper disc, flat, T-wall, 45',en,None,-.2,None,45*d,8,amp=0.,disc=True,ns=120)
    test('Enneper disc 2, curved, T-wall, 100',en2,None,-.3,None,100*d,9,amp=.4,disc=True,ns=120)
    print('ALL OK' if ok else 'SOME FAILED'); sys.exit(0 if ok else 1)
