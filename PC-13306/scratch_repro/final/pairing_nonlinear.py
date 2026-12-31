"""Section 8 along the NONLINEAR flow: pairing P(tau) = sum_i int W_i psi~_i dX for two discs at distance d, the upper one with a bump (set-up and time stepping of two_patches.py),
psi = dual function of Step A (band B with rho1<=5/4 rho0, final time tau1). Section 8 predicts P(tau) = P_lin + small, P_lin = b int phi'' psi_2(.,0), with an error that tends to 0 with d,
although the norm of the response grows and ||psi|| decreases by large factors. Usage: pairing_nonlinear.py al th1 th2 d b tau1 threads [refine] [dt] [nobase]   (nobase: skip the run without bump)"""
import sys,numpy as np,os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'two_patches.py')).read().split("ns=int(round(taumax/dt))")[0]; exec(src)
from scipy.special import gamma,kv
from scipy.optimize import brentq
nu=.5-al; pf=lambda x: 2*gamma(1-2*al)*np.sin(np.pi*al)*x**(2*al-1); qf=lambda x: pf(x)*2**(1-nu)/gamma(nu)*x**nu*kv(nu,x); aa=-np.sqrt(np.pi)*gamma(al-.5)/gamma(al)
ks=brentq(lambda x:pf(x)-aa,1e-8,1e3); s2=lambda x: t1*t2*qf(x)**2-.25*(t1+t2)**2*(pf(x)-aa)**2; eta=.4*ks
while True:
    g_=np.linspace(ks-eta,ks+eta,2001); w_=s2(g_)
    if w_.min()>0 and (g_*np.sqrt(np.abs(w_))).max()<=1.25*(g_*np.sqrt(np.abs(w_))).min(): break
    eta*=.98
gl,glw=np.polynomial.legendre.leggauss(20); e_=np.linspace(ks-eta,ks+eta,41); xq=((e_[1:]+e_[:-1])[:,None]/2+(e_[1:]-e_[:-1])[:,None]/2*gl).ravel(); xw=((e_[1:]-e_[:-1])[:,None]/2*glw).ravel()
chi=np.exp(1-1/(1-((xq-ks)/eta)**2)); S=np.sqrt(s2(xq)); rho=xq*S; Pq,Qq=pf(xq),qf(xq); m0=.5*(t1*Pq-t2*Pq+(t1+t2)*aa); n0=t1*Pq-m0
phh=np.exp(-1j*np.outer(xq,Xg))@phi(Xg)*(Xg[1]-Xg[0]); Psp=np.conj(-chi*np.conj(phh)*np.exp(1j*xq*m0*taumax))
def psihat(t):                                             # exp(i xi A^T (tau1-t)) (0,Psi_2^)
    r=taumax-t; E=np.exp(1j*xq*m0*r); return np.array([E*1j*np.sinh(rho*r)/S*(t1*Qq)*Psp, E*(np.cosh(rho*r)-1j*np.sinh(rho*r)/S*n0)*Psp])
R=min(400.,.35/d); cut=lambda X: np.where(np.abs(X)<=R,1.,np.where(np.abs(X)>=2*R,0.,.5*(1+np.cos(np.pi*(np.clip(np.abs(X)/R,1,2)-1)))))
def angle(Z):
    T=-D(Z,1)[0,:,N//2]; return np.arctan2(T[1],T[0])          # direction of the tangent of the lower curve at the moving centre c(t)
def pair(Z,t,rot=0.):
    """rot = 0: fixed frame, as in the proof. rot = angle(Z): coordinates along the tangent at c(t) (same limit, since the angle tends to 0 with d at fixed tau)"""
    c,s_=np.cos(rot),np.sin(rot); Q=Z-Z[0,:,N//2][None,:,None]; Z=np.stack([c*Q[:,0]+s_*Q[:,1],-s_*Q[:,0]+c*Q[:,1]],1)
    K,sp=curv(Z); Zp=D(Z,1); h_=psihat(t); P=[]
    for i in (0,1):
        X=(Z[i,0]-Z[0,0,N//2])/d; ok=(np.abs(X)<2*R)&((Z[i,1]>-.8) if i==0 else (Z[i,1]<.8)); fpp=(1,-1)[i==0]*K[i]*(sp[i]/np.abs(Zp[i,0]).clip(1e-300))**3    # f''=+-kappa (1+f'^2)^(3/2)
        ps=(np.exp(1j*np.outer(X[ok],xq))@(xw*h_[i])).real/np.pi*cut(X[ok]); P.append(np.sum(np.sqrt(d)*fpp[ok]*ps*np.abs(Zp[i,0][ok])*h/d))
    nr=np.sqrt(2*np.sum(xw*np.abs(h_)**2)/(2*np.pi)); return sum(P),nr
Plin=b*np.sum(np.fft.ifft(-kg**2*np.fft.fft(phi(Xg))).real*((np.exp(1j*np.outer(Xg,xq))@(xw*psihat(0.)[1])).real/np.pi))*(Xg[1]-Xg[0])
exec("def step"+open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'two_patches.py')).read().split("\ndef step")[1].split("\nfor n in range")[0].replace("hh/","(dt*d**(2*al))/").replace("hh*","(dt*d**(2*al))*"))
print(f"al={al:.4f} th=({t1:g},{t2:g}) d={d:g} b={b:g} tau1={taumax:g} N={N} B={ks:.3f}+-{eta:.3f} R={R:g}; P_lin={Plin:.6e}")
ns=int(round(taumax/dt)); ev_=max(1,int(round(2/dt))); base='nobase' not in sys.argv
for n in range(ns+1):
    if n%ev_==0:
        P,nr=pair(Z,n*dt); be=angle(Z); Pr=pair(Z,n*dt,be)[0]; P0=pair(Zb,n*dt,angle(Zb))[0] if base else np.nan; K,sp=curv(Z); print(f"  tau={n*dt:4.1f} t={n*dt*d**(2*al):.4f} tangent angle={be:+.4f}  P/P_lin: fixed frame {P/Plin:+.5f}, along the tangent {Pr/Plin:+.5f} (without bump {P0/Plin:+.5f})   ||psi||={nr:.4f}   ||z2||_H2={np.sqrt((K[1]**2*sp[1]*h).sum()):.4f}",flush=True)
    if n<ns: Z=step(Z); Zb=step(Zb) if base else Zb
print(f"  wall time {time.time()-T0:.1f} s")
