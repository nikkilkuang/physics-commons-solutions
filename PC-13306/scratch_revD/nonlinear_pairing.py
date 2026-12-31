"""Referee D: end-to-end test of Steps A-D along a NONLINEAR evolution of two discs (upper one with a bump at scale d).
P(tau)=sum_i int W_i psi_i chi dX,  W_i=d^(1/2) f_i''(c+dX), psi = dual function of Step A for time tau1; c(t)=0 in the frame of the central node of the lower curve.
(8.8) says P is nearly conserved. The nonlinear solver is adapted from num/two_patches.py (same discretisation); everything concerning psi is my own."""
import sys,time,numpy as np
from scipy.special import gamma,kv
from scipy.optimize import brentq
from scipy.linalg import expm
import numba as nb, mpmath as mp
nb.set_num_threads(8)
def dual(al,th,phi2,Xg,tau1,wide=.12):
    p=lambda x:2*gamma(1-2*al)*np.sin(np.pi*al)*x**(2*al-1); q=lambda x:2*np.sqrt(np.pi)/gamma(al)*(x/2)**(al-.5)*kv(.5-al,x)
    a=-np.sqrt(np.pi)*gamma(al-.5)/gamma(al); ks=brentq(lambda x:p(x)-a,1e-6,1e3); eta=wide*ks
    g,w=np.polynomial.legendre.leggauss(80); xi=ks+eta*g; xw=eta*w; chi=np.exp(1-1/(1-g**2))
    A=np.array([[[th[0]*p(x),-th[1]*q(x)],[th[0]*q(x),-th[1]*p(x)+(th[0]+th[1])*a]] for x in xi]); m0=.5*(A[:,0,0]+A[:,1,1])
    dx=Xg[1]-Xg[0]; f2h=np.array([np.sum(phi2*np.exp(-1j*x*Xg))*dx for x in xi]); fh=-f2h/xi**2
    Pm=np.array([0*xi,-chi*np.conj(fh)*np.exp(1j*xi*m0*tau1)])
    def psi(X,tau):
        z=np.array([expm(-1j*x*A[j].T*(tau1-tau))@Pm[:,j] for j,x in enumerate(xi)]).T
        E=np.exp(-1j*np.outer(X,xi)); return np.array([(E@(xw*z[i])).real/np.pi for i in (0,1)])
    s=np.sqrt(th[0]*th[1]*q(xi)**2-.25*(th[0]+th[1])**2*(p(xi)-a)**2)
    rhs=np.sum(xw*xi**2*abs(fh)**2*chi*np.cosh(xi*s*tau1))/np.pi; c2=np.sqrt(np.sum(xw*abs(fh)**2*chi**2)/np.pi)
    return psi,rhs,c2
def phi_un(X):
    Y=np.zeros_like(X); m=np.abs(X)<6; Y[m]=np.exp(1-1/(1-(X[m]/6)**2))*np.cos(.9*X[m]); return Y
Xg=np.linspace(-6,6,2**12,endpoint=False); kg=2*np.pi*np.fft.fftfreq(Xg.size,Xg[1]-Xg[0]); d2=np.fft.ifft(-kg**2*np.fft.fft(phi_un(Xg))).real; cphi=1/np.sqrt(np.sum(d2**2)*(Xg[1]-Xg[0])); phi2=cphi*d2
phi=lambda X:cphi*phi_un(X)
@nb.njit(parallel=True,fastmath=True)
def field(Z,Zp,TH,al,h):
    N=Z.shape[2]; V=np.zeros_like(Z)
    for q in nb.prange(2*N):
        i,p=q//N,q%N; ax=ay=0.0
        for kk in range(2):
            sx=sy=0.0; x,y=Z[i,0,p],Z[i,1,p]
            for m in range(N):
                r2=(x-Z[kk,0,m])**2+(y-Z[kk,1,m])**2; same=(kk==i and m==p)
                w=0.0 if same else np.exp(-al*np.log(r2+(1.0 if same else 0.0)))
                sx+=w*Zp[kk,0,m]; sy+=w*Zp[kk,1,m]
            ax+=TH[kk]*h*sx; ay+=TH[kk]*h*sy
        V[i,0,p]=ax; V[i,1,p]=ay
    return V
def run(al,th,d,b,tau1,ref=1.,dt=.2):
    TH=np.array(th); rd=np.sqrt(d); gx,gw=np.polynomial.legendre.leggauss(16); vm=np.arcsinh(np.pi/rd); ve=np.linspace(0,vm,161)
    dens=lambda v:(lambda s2:(4/(d+s2)+20/np.sqrt(d+s2)))(4*np.sin(rd*np.sinh(v)/2)**2)*rd*np.cosh(v)
    pan=lambda lo,hi:((hi-lo)/2*(dens(((hi+lo)/2)[:,None]+((hi-lo)/2)[:,None]*gx)*gw).sum(1))
    cum=np.concatenate([[0],np.cumsum(pan(ve[:-1],ve[1:]))]); N=2*int(np.ceil(ref*cum[-1])); xi=np.arange(-N//2,N//2)/N; tgt=np.abs(xi)*2*cum[-1]
    j=np.clip(np.searchsorted(cum,tgt,side='right')-1,0,159); v=np.interp(tgt,cum,ve)
    for _ in range(30): v=v-(cum[j]+pan(ve[j],v)-tgt)/dens(v)
    s=np.sign(xi)*rd*np.sinh(v); s[0]=-np.pi; z1=np.stack([-np.sin(s),-2*np.sin(s/2)**2]); x=np.sin(s); near=np.cos(s)>0
    Z=np.stack([z1,np.stack([x,d+2*np.sin(s/2)**2+np.where(near,b*d**1.5*phi(x/d),0)])])
    h=1./N; k=2*np.pi*np.fft.fftfreq(N,1/N); k1=1j*k; k1[N//2]=0; filt=np.exp(-36*(np.abs(k)/np.abs(k).max())**36); z0c,z2c=float(mp.zeta(2*al)),float(mp.zeta(2*al-2))
    D=lambda Z,n:np.fft.ifft((k1**n)*np.fft.fft(Z)).real
    def rhs(Z):
        Zp,Zpp,Z3=D(Z,1),D(Z,2),D(Z,3); V=field(Z,Zp,TH,al,h); sp2=(Zp**2).sum(1,keepdims=True); dot=(Zp*Zpp).sum(1,keepdims=True)
        V-=TH[:,None,None]*(2*z0c*h**(1-2*al)*sp2**(-al)*Zp+z2c*h**(3-2*al)*sp2**(-al)*(Z3-2*al*dot/sp2*Zpp)); return V-V[0,:,N//2][None,:,None]
    psi,rh,c2=dual(al,th,phi2,Xg,tau1)
    from scipy.interpolate import CubicSpline
    R=140.; XX=np.arange(-2*R,2*R+.05,.1); t=np.abs(XX)/R-1; cut=np.where(t<=0,1.,0.); I=(t>1e-6)&(t<1-1e-6); cut[I]=np.exp(-1/(1-t[I]))/(np.exp(-1/(1-t[I]))+np.exp(-1/t[I]))
    def P(Z,tau):
        Zp,Zpp=D(Z,1),D(Z,2); ps=psi(XX,tau); out=[0.,0.]; nW=[0.,0.]
        for i in (0,1):
            m=(np.abs(Z[i,0])<.6)&(np.abs(Z[i,1])<.5); X=Z[i,0,m]/d; W=rd*(Zp[i,0]*Zpp[i,1]-Zp[i,1]*Zpp[i,0])[m]/Zp[i,0,m]**3
            o=np.argsort(X); Wg=CubicSpline(X[o],W[o])(XX); out[i]=np.sum(Wg*ps[i]*cut)*.1; nW[i]=np.sqrt(np.sum(Wg[np.abs(XX)<60]**2)*.1)
        return sum(out),nW
    ns=int(round(tau1/dt)); hh=dt*d**(2*al); res=[]
    for n in range(ns+1):
        if n%max(1,ns//6)==0: res.append((n*dt,)+P(Z,n*dt))
        if n<ns:
            a1=rhs(Z); a2=rhs(Z+hh/2*a1); a3=rhs(Z+hh/2*a2); a4=rhs(Z+hh*a3); Z=np.fft.ifft(filt*np.fft.fft(Z+hh/6*(a1+2*a2+2*a3+a4))).real
    print(f"al={al:.3f} th={th} d={d:g} b={b} tau1={tau1} N={N}: b*(8.4)={b*rh:.6f}, 2-norm bound c2*||W2||; P(tau)/(b*(8.4)):",' '.join(f"{r[1]/(b*rh):.4f}" for r in res)," | ||W1||,||W2|| (|X|<60) at end /b:",f"{res[-1][2][0]/b:.2f} {res[-1][2][1]/b:.2f}",f" c2||W2(tau1)||/(b*(8.4))={c2*res[-1][2][1]/(b*rh):.2f} (>=|P(tau1)|/..)",flush=True)
if __name__=='__main__':
    t=time.time(); sel=sys.argv[1]
    if sel=='a':
        for al,th in ((1/6,(1.,1.)),(1/6,(1.,2.))):
            for d in (1e-3,1e-4,1e-5): run(al,th,d,.1,6.)
    if sel=='b': run(1/6,(1.,1.),1e-6,.1,6.,ref=.5)
    if sel=='c': run(1/6,(1.,2.),1e-6,.1,6.,ref=.5)
    if sel=='d':
        for d in (1e-4,1e-5): run(.1,(1.,1.),d,.1,8.)
    print(f'{time.time()-t:.0f}s',flush=True)
