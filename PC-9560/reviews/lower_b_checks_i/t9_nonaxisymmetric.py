r"""(4.7) without symmetry (flat space, R=0, A=0 on W, so only 2 pi chi and the boundary terms are tested).
W = planar domain in {z=0}, bounded by closed curve(s) c; the container wall is X(u,z) = c(u) + n(u) (a z + b(u) z^2/2), n = outer normal of the domain:
contact angle constant along c, arbitrary second-order shape b(u), curve c arbitrary (no symmetry). Omega = part below the plane (normal e_z, speed 1: W_tau = section at height tau).
F(tau) = |section(tau)| - cos(gamma) |wall below tau| ; compare F''(0) with 2 pi chi + (1/sin gamma) int H (H: normal INTO G).
Second part: annular domain with two different walls ('S' inside, 'T' outside) and two different angles: chi = 0."""
import os; [os.environ.setdefault(k,'1') for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS')]   # at most one core per script
import numpy as np
N=4096; u=2*np.pi*np.arange(N)/N; k=np.fft.fftfreq(N,1/N)*1j
D=lambda f: np.real(np.fft.ifft(k*np.fft.fft(f)))
def wall(c,a,b,sgn):       # sgn=+1: domain inside c, n = outer normal of the enclosed region;  sgn=-1: domain outside c, n points to the enclosed region
    x,y=c; xu,yu=D(x),D(y); v=np.hypot(xu,yu); n=sgn*np.array([yu,-xu])/v       # curve counterclockwise
    def P(z): return x+n[0]*(a*z+b*z*z/2), y+n[1]*(a*z+b*z*z/2)
    def enclosed(z): X,Y=P(z); return np.mean(X*D(Y)-Y*D(X))*np.pi            # area enclosed by the section curve
    def dS(z):                                                               # d/dz of the wall area
        X,Y=P(z); Xu,Yu=D(X),D(Y); Xz,Yz=n[0]*(a+b*z),n[1]*(a+b*z)
        cr=np.array([Yu*1.0, -Xu*1.0, Xu*Yz-Yu*Xz]); return np.mean(np.sqrt((cr**2).sum(0)))*2*np.pi
    # mean curvature at z=0 w.r.t. the unit normal pointing INTO the domain (towards W)
    Xu,Yu=D(x),D(y); Xz,Yz=n[0]*a,n[1]*a; Xuu,Yuu=D(Xu),D(Yu); Xuz,Yuz=D(n[0]*a*np.ones(N)),D(n[1]*a*np.ones(N)); Xzz,Yzz=n[0]*b,n[1]*b
    Nn=np.array([Yu,-Xu,Xu*Yz-Yu*Xz]); Nn/=np.sqrt((Nn**2).sum(0)); inward=-(Nn[0]*n[0]+Nn[1]*n[1]); Nn*=np.sign(inward)
    E,F_,G_=Xu**2+Yu**2,Xu*Xz+Yu*Yz,Xz**2+Yz**2+1
    L=Xuu*Nn[0]+Yuu*Nn[1]; M=Xuz*Nn[0]+Yuz*Nn[1]; Q=Xzz*Nn[0]+Yzz*Nn[1]
    H=-(E*Q-2*F_*M+G_*L)/(E*G_-F_**2)                                         # H = div N (outer sphere normal: +2/R), hence minus <II,N>
    # angle inside Omega (below the plane): conormal of W = n; conormal of the wetted wall out of Omega = (n a,1)/sqrt(1+a^2)
    cosg=a/np.sqrt(1+a*a); return enclosed,dS,np.mean(H*v)*2*np.pi/np.sqrt(1-cosg**2),cosg
def d2(f,h=1e-3): return (-f(2*h)+16*f(h)-30*f(0)+16*f(-h)-f(-2*h))/(12*h*h)
def d1(f,h=1e-3): return (8*(f(h)-f(-h))-(f(2*h)-f(-2*h)))/(12*h)
ok=True
for a,(A,B) in ((0.5,(2,1)),(-0.8,(1.3,0.9)),(0.0,(1.5,0.7))):
    c=(A*np.cos(u)+0.1*np.cos(3*u),B*np.sin(u)+0.07*np.sin(2*u)); b=0.4*np.cos(2*u)-0.3*np.sin(u)+0.2
    enc,dS,HI,cg=wall(c,a,b,+1)
    F1=d1(enc)-cg*dS(0.0); F2=d2(enc)-cg*d1(dS); Qf=2*np.pi+HI; g=abs(F2-Qf)<1e-6*max(1,abs(Qf)) and abs(F1)<1e-8; ok&=g
    print(f'disc, cos gamma={cg:+.3f}: F\'={F1:+.1e}  F\'\'={F2:+.8f}  2 pi + oint H/sin = {Qf:+.8f} {"ok" if g else "FAIL"}')
cS=(0.5*np.cos(u)+0.05*np.cos(2*u),0.4*np.sin(u)); cT=(2*np.cos(u)+0.1*np.sin(2*u),1.6*np.sin(u)+0.1*np.cos(3*u))
for aS,aT in ((0.6,-0.3),(-0.5,0.7)):
    eS,dSS,HS,cgS=wall(cS,aS,0.5*np.sin(u)+0.3,-1); eT,dST,HT,cgT=wall(cT,aT,0.2*np.cos(3*u)-0.4,+1)
    F1=d1(eT)-d1(eS)-cgS*dSS(0.)-cgT*dST(0.); F2=d2(eT)-d2(eS)-cgS*d1(dSS)-cgT*d1(dST); Qf=HS+HT; g=abs(F2-Qf)<1e-6*max(1,abs(Qf)) and abs(F1)<1e-8; ok&=g
    print(f'annulus, cos=({cgS:+.3f},{cgT:+.3f}): F\'={F1:+.1e}  F\'\'={F2:+.8f}  0 + sum oint H/sin = {Qf:+.8f} {"ok" if g else "FAIL"}   (H_T out of Y = -H into G)')
print('ALL OK' if ok else 'FAIL')
