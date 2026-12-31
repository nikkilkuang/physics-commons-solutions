# e3/e4 plus stretching along the tangent: rate g(t)=gam*t, a=int g dt=gam t^2/2, local gap h=exp(-a) (min gap/d in num/out_tp_a16_11_*.txt gives gam ~ 3.1).
# f''=:W obeys W_t=-3gW-g(XW')+strip operator with gap h. Fourier: W^(xi,tau)=exp(-2a)V(xi e^a,tau), V_tau=-i xi [h^(1-2al) A(xi h)+diag(0,eps h)]V, xi=eta e^-a.
import numpy as np
src=open('scratch_revE/e3_rotation.py').read().split("taus=(0.,2.,4.,6.,8.)")[0]; exec(src)
def phihat(x): return np.exp(-1j*np.outer(x,Xg))@ph*h
def Amat(x): 
    P,Q=pf(x),qf(x); return np.array([[t1*P,-t2*Q],[t1*Q,-t2*P+(t1+t2)*a]]).transpose(2,0,1).astype(complex)
taus=(2.,4.,6.,8.)
def model(d,gam,shear,rot=True,n=40):
    mu=d**(1/3); dbe={1e-4:.1226,1e-5:.0574,1e-6:.0267}[d] if rot else 0.; eps=shear*mu+dbe; out=[]
    for T in taus:
        aT=gam*(mu*T)**2/2; eta_=xq*np.exp(aT); V=np.stack([0*eta_,-eta_**2*phihat(eta_)],1).astype(complex); st=T/n
        for i in range(n):
            t=(i+.5)*st; aa=gam*(mu*t)**2/2; hh=np.exp(-aa); x=eta_*np.exp(-aa); M=hh**(1-2*al)*Amat(x*hh); M[:,1,1]+=eps*hh
            V=np.array([expm(-1j*xx*m*st)@v for xx,m,v in zip(x,M,V)])
        out.append(1-np.exp(-2*aT)*np.sum(xw*np.sum(V*psi_minus(T),1)).real/np.pi/1.3078710146835257)
    return np.round(out,4)
meas={1e-6:[.0026,.0103,.0254,.0536],1e-5:[.0122,.0528,.1424,.3098],1e-4:[.0608,.2810,.7175,1.1377]}
for d in (1e-6,1e-5,1e-4):
    print(f'd={d:g}  measured 1-P/P_lin (tangent frame):',meas[d])
    print('   rotation+shear only          ',model(d,0.,.445)); print('   strain only (gam=3.1)        ',model(d,3.1,0.,rot=False)); print('   rotation+shear+strain        ',model(d,3.1,.445))
