# Thin closed strings along orbits of zeta=n1 d_phi1+n2 d_phi2 at fixed (r,theta) around Kerr-AdS5; K=d_t+Om_i d_phi_i, |Om_i|<=1.
# Is d/dr ln[(-det h)(-K^2)] > 0 everywhere outside the horizon where K is timelike?
import numpy as np, sympy as sp
r,th,a,b,m,O1,O2,c1,c2=sp.symbols('r theta a b m O1 O2 c1 c2',real=True)
Xa,Xb=1-a**2,1-b**2
Dt=1-a**2*sp.cos(th)**2-b**2*sp.sin(th)**2; rho2=r**2+a**2*sp.cos(th)**2+b**2*sp.sin(th)**2
w=sp.Matrix([0,a*sp.sin(th)**2/Xa,b*sp.cos(th)**2/Xb]); e=sp.Matrix([Dt/(Xa*Xb),0,0])-w
g=sp.zeros(3,3); g[0,0]=-Dt*(1+r**2)/(Xa*Xb); g[1,1]=(r**2+a**2)/Xa*sp.sin(th)**2; g[2,2]=(r**2+b**2)/Xb*sp.cos(th)**2
g=g+2*m/rho2*(e*e.T)
K=sp.Matrix([1,O1,O2]); Z=sp.Matrix([0,c1,c2])
KK=(K.T*g*K)[0]; KZ=(K.T*g*Z)[0]; ZZ=(Z.T*g*Z)[0]; D2=KZ**2-KK*ZZ; N=-KK
args=(r,th,a,b,m,O1,O2,c1,c2)
f=sp.lambdify(args,[D2,N,sp.diff(D2,r),sp.diff(N,r),sp.diff(D2,th),sp.diff(N,th)],'numpy')
rng=np.random.default_rng(3); tot=0; mn=9; bad=0; ex=None
for _ in range(12):
    n=400000; rp=10**rng.uniform(-3,2,n); A=(1-10**rng.uniform(-6,0,n))*rng.choice([-1,1],n); B=(1-10**rng.uniform(-6,0,n))*rng.choice([-1,1],n)
    y=rp**2; T=2*y**3+y**2*(1+A*A+B*B)-A*A*B*B; k=T>0
    M=(y+A*A)*(y+B*B)*(1+y)/(2*y); R=rp*np.sqrt(1+10**rng.uniform(-6,6,n)); TH=rng.uniform(0,np.pi/2,n); ps=rng.uniform(0,np.pi,n)
    o1=np.where(rng.uniform(size=n)<.3,rng.choice([-1,1],n),rng.uniform(-1,1,n)); o2=np.where(rng.uniform(size=n)<.3,rng.choice([-1,1],n),rng.uniform(-1,1,n))
    d,N_,dr,nr,dt,nt=f(R,TH,A,B,M,o1,o2,np.cos(ps),np.sin(ps)); k&=(N_>1e-9*(1+R*R))&(d>0)
    q=R*(dr/d+nr/N_); q=q[k]; tot+=k.sum(); bad+=(q<=0).sum(); j=np.argmin(q)
    if q[j]<mn: mn=q[j]; idx=np.where(k)[0][j]; ex=(rp[idx],A[idx],B[idx],R[idx],TH[idx],ps[idx],o1[idx],o2[idx],N_[idx])
print('orbits tested %d; d ln[(-det h)N]/d ln r: min = %.4f, violations %d'%(tot,mn,bad)); print('at rp,a,b,r,theta,psi,O1,O2,N =',['%.4g'%z for z in ex])
import mpmath as mp
mp.mp.dps=50
F=sp.lambdify(args,[D2,N,sp.diff(D2,r),sp.diff(N,r)],'mpmath')
def q_mp(v): 
    d,n_,dr,nr=F(*[mp.mpf(x) for x in v[:4]],(mp.mpf(v[0])*0+v[9]),*[mp.mpf(x) for x in v[4:6]],mp.cos(v[6]),mp.sin(v[6])) ; return mp.mpf(v[0])*(dr/d+nr/n_),d,n_
# rerun with high precision re-evaluation of every suspicious point (q<0.5)
rng=np.random.default_rng(3); sus=0; badhp=0; mnhp=9
for _ in range(12):
    n=400000; rp=10**rng.uniform(-3,2,n); A=(1-10**rng.uniform(-6,0,n))*rng.choice([-1,1],n); B=(1-10**rng.uniform(-6,0,n))*rng.choice([-1,1],n)
    y=rp**2; T=2*y**3+y**2*(1+A*A+B*B)-A*A*B*B; k=T>0
    M=(y+A*A)*(y+B*B)*(1+y)/(2*y); R=rp*np.sqrt(1+10**rng.uniform(-6,6,n)); TH=rng.uniform(0,np.pi/2,n); ps=rng.uniform(0,np.pi,n)
    o1=np.where(rng.uniform(size=n)<.3,rng.choice([-1,1],n),rng.uniform(-1,1,n)); o2=np.where(rng.uniform(size=n)<.3,rng.choice([-1,1],n),rng.uniform(-1,1,n))
    with np.errstate(all='ignore'):
        d,N_,dr,nr,dt,nt=f(R,TH,A,B,M,o1,o2,np.cos(ps),np.sin(ps)); q=R*(dr/d+nr/N_)
    idx=np.where(k&(N_>-1e-3*(1+R*R))&~(q>1.0))[0]; sus+=len(idx)
    for i in idx[:400]:
        Rm,TM,Am,Bm,rpm=[mp.mpf(float(z)) for z in (R[i],TH[i],A[i],B[i],rp[i])]; ym=rpm**2; Mm=(ym+Am**2)*(ym+Bm**2)*(1+ym)/(2*ym)
        d1,n1,dr1,nr1=F(Rm,TM,Am,Bm,Mm,mp.mpf(float(o1[i])),mp.mpf(float(o2[i])),mp.cos(ps[i]),mp.sin(ps[i]))
        if n1>0 and d1>0:
            qq=Rm*(dr1/d1+nr1/n1); mnhp=min(mnhp,float(qq)); badhp+=qq<=0
print('suspicious points %d (first 400 per batch re-evaluated at 50 digits): min %.4f, true violations %d'%(sus,mnhp,badhp))
