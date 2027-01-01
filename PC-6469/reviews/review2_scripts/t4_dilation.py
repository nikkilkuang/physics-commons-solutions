"""T4: strings of any shape. Independent check with the embedding of AdS5 in R^{2,4} (X0=sqrt(1+r^2)e^{it}, X_i=z_i): induced metric from embedding coordinates, random closed curves"""
import numpy as np
rng=np.random.default_rng(4); n=512; s=np.arange(n)*2*np.pi/n; ks=np.arange(-6,7)
def F2(z,zp,O):                      # z,zp: (2,n) complex ; O=(O1,O2); compute h from the flat R^{2,4} metric  -|dX0|^2+|dz|^2
    r2=(abs(z)**2).sum(0); W=np.sqrt(1+r2); Wp=(z.conj()*zp).real.sum(0)/W
    KX0=1j*W; Kz=1j*O[:,None]*z; ip=lambda A0,A,B0,B:-(np.conj(A0)*B0).real+(A.conj()*B).real.sum(0)
    kk=ip(KX0,Kz,KX0,Kz); kc=ip(KX0,Kz,Wp+0j,zp); cc=ip(Wp+0j,zp,Wp+0j,zp); D2=kc**2-kk*cc; return D2,-kk
bad=0; mn=9e9; m2=9e9; tot=0
for t in range(4000):
    amp=10**rng.uniform(-3,2); c=(rng.normal(size=(2,13))+1j*rng.normal(size=(2,13)))*np.exp(-rng.uniform(0,1.5)*abs(ks))*amp*10**rng.uniform(-2,0,(2,1)); e=np.exp(1j*np.outer(ks,s)); z=c@e; zp=(c*(1j*ks))@e; O=rng.uniform(-1,1,2)
    if t%5==0: O=rng.choice([-1.,1.],2)
    f=[]
    for l in (1-1e-4,1+1e-4): D2,N=F2(l*z,l*zp,O); f.append(np.sqrt(np.maximum(D2,0)*N)); tot+=1
    g=(f[1]-f[0])/2e-4/((f[1]+f[0])/2+1e-300); mn=min(mn,g.min()); G=(f[1].sum()-f[0].sum())/2e-4/(f[0].sum()); m2=min(m2,G); bad+=G<=0
print('random closed curves: %d, violations of dF/dlambda>0: %d, min local dln(integrand)/dln lambda = %.4g, min dlnF/dln lambda = %.4g'%(tot//2,bad,mn,m2))
# uniformity: for |Omega|<=1 the log-derivative of F under dilation is >= 1/(1+r^2max)^? : radial needle-like curves at large r give a weak force
for r0 in (1,10,100,1000):
    z=np.zeros((2,n),complex); z[0]=r0*np.cos(s); zp=np.zeros((2,n),complex); zp[0]=-r0*np.sin(s); O=np.array([0.,0.]); f=[]
    for l in (1-1e-5,1+1e-5): D2,N=F2(l*z,l*zp,O); f.append(np.sqrt(np.maximum(D2,0)*N).sum())
    print('  collapsed radial (folded) string of length ~2r0=%g, Omega=0: dlnF/dln lambda=%.4g'%(2*r0,(f[1]-f[0])/2e-5/f[0]))
    z[0]=r0*np.exp(1j*s); zp[0]=1j*z[0]; O=np.array([1.,1.]); f=[]
    for l in (1-1e-5,1+1e-5): D2,N=F2(l*z,l*zp,O); f.append(np.sqrt(np.maximum(D2,0)*N).sum())
    print('  circle R=%g, Omega=1: dlnF/dln lambda=%.4g'%(r0,(f[1]-f[0])/2e-5/f[0]))
