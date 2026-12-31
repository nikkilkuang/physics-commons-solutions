"""Independent nonlinear test of Prop. 2.1 (periodic two-front geometry, graphs in the moving frame c(t) of the proof).
f1 = -A(1-cos x), f2 = delta + A(1-cos x) + b delta^{3/2} phi(x/delta), period 2pi, lower/upper half-plane-like patches.
Unknowns f_i(c(t)+y,t) on nodes y=2 atan(eps tan(xi/2)); d/dt = v_i + c' f_i', c' = u_1 on front 1 at y=0 (as in Section 3).
Trapezoid in xi; i=k: puncture + modified neighbour weight. Compare W-response with exp(-i xi A tau)."""
import sys,time,numpy as np,numba as nb,mpmath as mp
al=eval(sys.argv[1]); th=np.array([float(sys.argv[2]),float(sys.argv[3])]); d=float(sys.argv[4]); b=float(sys.argv[5]); tm=float(sys.argv[6]); nt=int(sys.argv[7]); dt=float(sys.argv[8]) if len(sys.argv)>8 else 0.2
nb.set_num_threads(nt); A=float(sys.argv[10]) if len(sys.argv)>10 else 1.0; midframe=int(sys.argv[11]) if len(sys.argv)>11 else 0; T0=time.time()
w0m=0.65 if A>0 else 0.0; eps=0.5*np.sqrt(d/A) if A>0 else 1.0; res=float(sys.argv[9]) if len(sys.argv)>9 else 1.0
N=int(2*np.ceil(res*np.pi/(0.6*w0m*np.sqrt(d*A)))) if A>0 else int(2*np.ceil(res*np.pi/(0.3*d)))
h=2*np.pi/N; xi=-np.pi+h*np.arange(N)+0.0
# xi(y)=w*2atan(tan(y/2)/eps)+(1-w)*y : clustered at y=0, uniform component far away; solved by bisection+Newton
X_=lambda y: w0m*2*np.arctan2(np.sin(y/2),eps*np.cos(y/2))+(1-w0m)*y
S_=lambda y: w0m*eps/(eps**2*np.cos(y/2)**2+np.sin(y/2)**2)+(1-w0m)
lo=-np.pi*np.ones(N); hi=np.pi*np.ones(N)
for _ in range(60):
    ym_=.5*(lo+hi); up=X_(ym_)<xi; lo=np.where(up,ym_,lo); hi=np.where(up,hi,ym_)
y=.5*(lo+hi)
for _ in range(3): y=y-(X_(y)-xi)/S_(y)
y[0]=-np.pi; y[N//2]=0.0; yx=1/S_(y)
k=np.fft.fftfreq(N,1/N); k1=1j*k; k1[N//2]=0
def D(f): return np.fft.ifft(k1*np.fft.fft(f)).real/yx
filt=np.exp(-36*(np.abs(k)/(N/2))**30)
def phi(X):
    o=np.zeros_like(X); m=np.abs(X)<5; o[m]=np.exp(1-1/(1-(X[m]/5)**2))*np.cos(X[m]+0.3); return o
Xg=np.linspace(-5,5,2**13,endpoint=False); hg=Xg[1]-Xg[0]; kg=2*np.pi*np.fft.fftfreq(Xg.size,hg)
nrm=np.sqrt(np.sum(np.fft.ifft(-kg**2*np.fft.fft(phi(Xg))).real**2)*hg)
ph=lambda X:phi(X)/nrm
from scipy.special import zeta
# periodic kernel: 2 images each side directly + Taylor of the remainder up to order 6 (constants dropped = Galilean shift common to both fronts)
M=1
S=[zeta(2*al+2*m,M+1)*(2*np.pi)**(-2*al-2*m) for m in range(0,5)]
from scipy.special import eval_gegenbauer
@nb.njit(parallel=True,fastmath=True)
def vel(f,fp,y,yx,h,al,th,zc,c2,c4,c6,M):
    N=y.size; v=np.zeros((2,N)); u0=np.zeros(1); L=2*np.pi
    for q in nb.prange(2*N):
        i,p=q//N,q%N; s=0.0
        for kk in range(2):
            sg=(-1.0 if kk==0 else 1.0)*th[kk]; t=0.0
            for m in range(N):
                X=y[p]-y[m]
                if X>np.pi: X-=L
                if X<-np.pi: X+=L
                Y=f[i,p]-f[kk,m]; 
                r2=X*X+Y*Y; w=1.0
                if kk==i:
                    if m==p: continue
                    dd=abs(m-p)
                    if dd==1 or dd==N-1: w=1.0-zc
                kv=r2**(-al)
                for j in range(1,M+1): kv+=((X+j*L)**2+Y*Y)**(-al)+((X-j*L)**2+Y*Y)**(-al)
                x2=X*X; y2=Y*Y
                # harmonic-like expansion of sum_{|j|>M}|(X+jL,Y)|^{-2al} (order 2,4,6 Gegenbauer terms)
                kv+=c2*(2*al*(al+1)*x2-al*r2)
                kv+=c4*(2.0/3*al*(al+1)*(al+2)*(al+3)*x2*x2-2*al*(al+1)*(al+2)*x2*r2+0.5*al*(al+1)*r2*r2)
                t+=w*kv*(fp[kk,m]-fp[i,p])*yx[m]
            s+=sg*t*h
        v[i,p]=s
    return v
@nb.njit(fastmath=True)
def u1c(f,fp,y,yx,h,al,th,c0,z0,c2,c4,M,p):
    # u_1 at the node p of front 0 (with the same dropped constants)
    N=y.size; s=0.0; L=2*np.pi
    for kk in range(2):
        sg=(-1.0 if kk==0 else 1.0)*th[kk]; t=0.0
        for m in range(N):
            X=y[p]-y[m]
            if X>np.pi: X-=L
            if X<-np.pi: X+=L
            Y=f[0,p]-f[kk,m]; r2=X*X+Y*Y
            kv=0.0
            if not(kk==0 and m==p): kv=r2**(-al)
            for j in range(1,M+1): kv+=((X+j*L)**2+Y*Y)**(-al)+((X-j*L)**2+Y*Y)**(-al)
            x2=X*X; kv+=c2*(2*al*(al+1)*x2-al*r2)+c4*(2.0/3*al*(al+1)*(al+2)*(al+3)*x2*x2-2*al*(al+1)*(al+2)*x2*r2+0.5*al*(al+1)*r2*r2)
            t+=kv*yx[m]
        t*=h
        if kk==0: # puncture correction: -2 zeta(2al) h^{1-2al} g(0)
            t-=2*z0*h**(1-2*al)*yx[p]*(yx[p]**2*(1+fp[0,p]**2))**(-al)
        s+=sg*t
    return s
zc=float(mp.zeta(2*al-2)); z0=float(mp.zeta(2*al)); c2=2*S[1]; c4=2*S[2]; p0=N//2
def rhs(f):
    fp=np.stack([D(f[0]),D(f[1])]); v=vel(f,fp,y,yx,h,al,th,zc,c2,c4,0.0,M); cp=u1c(f,fp,y,yx,h,al,th,0.0,z0,c2,c4,M,p0); return v+(cp+midframe*0.5*(th[0]+th[1])*float(-mp.sqrt(mp.pi)*mp.gamma(al-0.5)/mp.gamma(al))*d**(1-2*al))*fp
def init(b): return np.stack([-A*(1-np.cos(y)),d+A*(1-np.cos(y))+b*d**1.5*ph(y/d)])
Fb,F0=init(b),init(0.0)
# linear prediction
Ng=2**14; Lg=400.; Xl=Lg*np.arange(-Ng//2,Ng//2)/Ng; kl=2*np.pi*np.fft.fftfreq(Ng,Lg/Ng); w0=np.fft.fft(ph(Xl))*(-kl**2)
pos=(kl>0)&(kl<15); kp=kl[pos]
mp.mp.dps=20
pf=lambda x:2*mp.gamma(1-2*al)*mp.sin(mp.pi*al)*mp.mpf(x)**(2*al-1); qf=lambda x:2*mp.sqrt(mp.pi)/mp.gamma(al)*(mp.mpf(x)/2)**(al-0.5)*mp.besselk(0.5-al,x); a=float(-mp.sqrt(mp.pi)*mp.gamma(al-0.5)/mp.gamma(al))
P=np.array([float(pf(x)) for x in kp]);Q=np.array([float(qf(x)) for x in kp])
Am=np.zeros((kp.size,2,2),complex); Am[:,0,0]=th[0]*P;Am[:,0,1]=-th[1]*Q;Am[:,1,0]=th[0]*Q;Am[:,1,1]=-th[1]*P+(th[0]+th[1])*a
ev,EV=np.linalg.eig(-1j*kp[:,None,None]*Am); co=np.linalg.solve(EV,np.stack([0*w0[pos],w0[pos]],1)[:,:,None])[:,:,0]
n0=np.sqrt(np.sum(np.abs(w0[pos])**2))
lin=lambda t:np.sqrt(np.sum(np.abs(np.einsum('nij,nj->ni',EV,np.exp(ev*t)*co))**2,0))/n0
print(f"al={al:.4f} th={tuple(th)} delta={d:g} b={b} N={N} dt={dt} unit={d**(2*al):.4f} periodic fronts")
print(" tau | ||W1||,||W2|| resp/b | linear | gap at c(t)/delta, slope diff at c / delta^(1/3) | ||f2''|| no bump, with bump")
hh=dt*d**(2*al); ns=int(round(tm/dt))
def step(f):
    a1=rhs(f);a2=rhs(f+hh/2*a1);a3=rhs(f+hh/2*a2);a4=rhs(f+hh*a3); g=f+hh/6*(a1+2*a2+2*a3+a4); return np.fft.ifft(filt*np.fft.fft(g)).real
for n in range(ns+1):
    if n%max(1,int(round(2/dt)))==0:
        dd=[D(D(g)) for g in (Fb[0]-F0[0],Fb[1]-F0[1])]; r=[np.sqrt(np.sum(q*q*yx)*h)/b for q in dd]; l=lin(n*dt)
        g=Fb[1]-Fb[0]; sl=(D(Fb[1])-D(Fb[0]))[p0]; nn=[np.sqrt(np.sum(D(D(F[1]))**2*yx)*h) for F in (F0,Fb)]
        print(f" {n*dt:4.1f} | {r[0]:8.4f} {r[1]:8.4f} | {l[0]:8.4f} {l[1]:8.4f} | {g[p0]/d:.4f} {sl/d**(1/3):+.4f} | {nn[0]:.4f} {nn[1]:.4f}",flush=True)
    if n<ns: Fb=step(Fb);F0=step(F0)
print(f" wall {time.time()-T0:.1f} s")
