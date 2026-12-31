"""S11: full nonlinear contour dynamics of two closed patches on the plane. Lower patch: unit disc centred (0,-1). Upper patch: unit disc centred
(0,1+d), so the pair touches at the origin for d=0. Perturbation: upper curve moved vertically by b*d^(3/2)*phi(x/d), ||phi''||_{L2}=1, phi in C_c^inf(-6,6).
Kernel K=|x|^(-2al) (kappa_0=1): u = sum_i th_i oint K(x-z_i) dz_i, sign of (1.5).
Lagrangian nodes, spectral derivatives in the node variable, node spacing 0.25*(d+s^2) near the contact. Self term: trapezoid with zeta corrections (normal part
O(h^(5-2al))), cross term: trapezoid (spectrally accurate, since spacing <= gap/4). RK4; time unit d^(2al).
The run is done twice, with the bump (b) and without (b=0), from the same Lagrangian nodes; the response is ||kappa_i^(b)-kappa_i^(0)||_{L2(ds)}/b and is compared
with the linear strip prediction (which is its limit as d->0).
Usage: two_patches.py al th1 th2 d b tau_max threads [refine=1] [dt=0.2]"""
import sys,time,numpy as np
al,t1,t2,d,b,taumax,nth=[float(v) for v in sys.argv[1:8]]; ref=float(sys.argv[8]) if len(sys.argv)>8 else 1.; dt=float(sys.argv[9]) if len(sys.argv)>9 else .2
import numba as nb; nb.set_num_threads(int(nth)); import mpmath as mp
from strip import A as Amat
TH=np.array([t1,t2]); T0=time.time()
def phi_un(X):
    Y=np.zeros_like(X); m=np.abs(X)<6; Y[m]=np.exp(1-1/(1-(X[m]/6)**2))*np.cos(.9*X[m]); return Y
Xg=np.linspace(-6,6,2**14,endpoint=False); kg=2*np.pi*np.fft.fftfreq(Xg.size,Xg[1]-Xg[0]); cphi=1/np.sqrt(np.sum(np.fft.ifft(-kg**2*np.fft.fft(phi_un(Xg))).real**2)*(Xg[1]-Xg[0]))
phi=lambda X:cphi*phi_un(X)
# node map: density n(s)=4/(d+sig^2)+20/sqrt(d+sig^2), sig=2 sin(s/2), s = angle from the contact, s=sqrt(d) sinh(v)
rd=np.sqrt(d); gx,gw=np.polynomial.legendre.leggauss(16); vm=np.arcsinh(np.pi/rd); ve=np.linspace(0,vm,161)
dens=lambda v:(lambda s2:(4/(d+s2)+20/np.sqrt(d+s2)))(4*np.sin(rd*np.sinh(v)/2)**2)*rd*np.cosh(v)
pan=lambda lo,hi:((hi-lo)/2*(dens(((hi+lo)/2)[:,None]+((hi-lo)/2)[:,None]*gx)*gw).sum(1))
cum=np.concatenate([[0],np.cumsum(pan(ve[:-1],ve[1:]))]); N=2*int(np.ceil(ref*cum[-1]))
xi=np.arange(-N//2,N//2)/N; tgt=np.abs(xi)*2*cum[-1]; j=np.clip(np.searchsorted(cum,tgt,side='right')-1,0,159); v=np.interp(tgt,cum,ve)
for _ in range(30): v=v-(cum[j]+pan(ve[j],v)-tgt)/dens(v)
s=np.sign(xi)*rd*np.sinh(v); s[0]=-np.pi
# curves, both counterclockwise: lower disc top at 0 (x decreasing), upper disc bottom at (0,d) (x increasing)
z1=np.stack([-np.sin(s),-2*np.sin(s/2)**2]); x=np.sin(s); near=np.cos(s)>0
mk=lambda bb:np.stack([z1,np.stack([x,d+2*np.sin(s/2)**2+np.where(near,bb*d**1.5*phi(x/d),0)])])
Z,Zb=mk(b),mk(0.)
h=1.0/N; k=2*np.pi*np.fft.fftfreq(N,1/N); k1=1j*k; k1[N//2]=0; filt=np.exp(-36*(np.abs(k)/np.abs(k).max())**36)
z0c,z2c=float(mp.zeta(2*al)),float(mp.zeta(2*al-2))
D=lambda Z,n:np.fft.ifft((k1**n)*np.fft.fft(Z)).real
@nb.njit(parallel=True,fastmath=True)
def field(Z,Zp,TH,al,h):
    N=Z.shape[2]; V=np.zeros_like(Z)
    for q in nb.prange(2*N):
        i,p=q//N,q%N; ax=ay=0.0
        for kk in range(2):
            sx=sy=0.0; x,y=Z[i,0,p],Z[i,1,p]
            for m in range(N):
                r2=(x-Z[kk,0,m])**2+(y-Z[kk,1,m])**2
                w=0.0 if (kk==i and m==p) else np.exp(-al*np.log(r2+(1.0 if (kk==i and m==p) else 0.0)))
                sx+=w*Zp[kk,0,m]; sy+=w*Zp[kk,1,m]
            ax+=TH[kk]*h*sx; ay+=TH[kk]*h*sy
        V[i,0,p]=ax; V[i,1,p]=ay
    return V
def rhs(Z):
    Zp,Zpp,Z3=D(Z,1),D(Z,2),D(Z,3); V=field(Z,Zp,TH,al,h); sp2=(Zp**2).sum(1,keepdims=True); dot=(Zp*Zpp).sum(1,keepdims=True)
    # corrections: sum' = int + 2 zeta(2al) h^(1-2al) g(0) + zeta(2al-2) h^(3-2al) g''(0); g(0) and part of g'' are tangential (irrelevant for the shape)
    V-=TH[:,None,None]*(2*z0c*h**(1-2*al)*sp2**(-al)*Zp + z2c*h**(3-2*al)*sp2**(-al)*(Z3-2*al*dot/sp2*Zpp))
    return V-V[0,:,N//2][None,:,None]          # frame: central node of the lower curve is fixed
def curv(Z):
    Zp,Zpp=D(Z,1),D(Z,2); sp=np.sqrt((Zp**2).sum(1)); return (Zp[:,0]*Zpp[:,1]-Zp[:,1]*Zpp[:,0])/sp**3,sp
# linear prediction
Ng=2**14; Lg=400.; Xl=Lg*np.arange(-Ng//2,Ng//2)/Ng; kl=2*np.pi*np.fft.fftfreq(Ng,Lg/Ng); ph=np.fft.fft(phi(Xl))*(-kl**2)
pos=(kl>0)&(kl<12); Ak=np.array([Amat(q,al,t1,t2) for q in kl[pos]]); ev,EV=np.linalg.eig(-1j*kl[pos][:,None,None]*Ak); co=np.linalg.solve(EV,np.stack([0*ph[pos],ph[pos]],1)[:,:,None])[:,:,0]
nor=np.sqrt(2*np.sum(np.abs(ph[pos])**2))
lin=lambda tau:np.sqrt(2*np.sum(np.abs(np.einsum('nij,nj->ni',EV,np.exp(ev*tau)*co))**2,0))/nor
ns=int(round(taumax/dt)); ev_=max(1,int(round(2/dt))); hh=dt*d**(2*al)
print(f"al={al:.4f} th=({t1:g},{t2:g}) d={d:g} b={b:g} N={N} dt={dt:g} threads={int(nth)}; time unit d^(2al)={d**(2*al):.4f}")
print("  tau    t      | with bump: ||z1||_H2 ||z2||_H2 | without: ||z1||_H2 ||z2||_H2 | response/b: curve 1  curve 2 | linear strip: curve 1  curve 2 | min gap/d")
def step(Z):
    a1=rhs(Z); a2=rhs(Z+hh/2*a1); a3=rhs(Z+hh/2*a2); a4=rhs(Z+hh*a3); return np.fft.ifft(filt*np.fft.fft(Z+hh/6*(a1+2*a2+2*a3+a4))).real
for n in range(ns+1):
    if n%ev_==0:
        K,sp=curv(Z); Kb,spb=curv(Zb); e=np.sqrt(((K-Kb)**2*sp*h).sum(1))/b; nr=np.sqrt((K**2*sp*h).sum(1)); nb_=np.sqrt((Kb**2*spb*h).sum(1)); l=lin(n*dt); c=np.abs(Z[0,0])<40*d
        g=min(np.min(np.hypot(Z[0,0,p]-Z[1,0],Z[0,1,p]-Z[1,1])) for p in np.nonzero(c)[0])/d
        print(f" {n*dt:5.1f} {n*dt*d**(2*al):7.4f} |           {nr[0]:9.4f}  {nr[1]:9.4f} |        {nb_[0]:9.4f}  {nb_[1]:9.4f} |          {e[0]:9.4f} {e[1]:9.4f} |            {l[0]:9.4f} {l[1]:9.4f} | {g:.3f}",flush=True)
    if n<ns: Z=step(Z); Zb=step(Zb)
print(f"  wall time {time.time()-T0:.1f} s")
