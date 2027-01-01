"""M_III near t=3/2: N_III(s,t) != 0 on |s|=2j for |t-3/2|<=rho (lower bound of |Z|e^{-pi|Im s|} on the right half circle, of |M/(Gamma(1-t)(-s)^t s^2)| on the left one).
Hence the zeros with |s|<2j are the roots of a polynomial in s with coefficients holomorphic in |t-3/2|<rho: products over complete pairs ARE single-valued."""
import os; os.environ["OMP_NUM_THREADS"]="1"
import mpmath as mp, numpy as np
mp.mp.dps=20
h=mp.mpf(1)/2; pi=mp.pi; lg=mp.loggamma
def ZR(s,t):      # Re s>=0 : sin(pi s) M/(Gamma(1-t)s^(t+2)) * e^{-pi|Im s|}
    L=mp.log(s); sc=mp.exp(-pi*abs(s.imag))
    A=(s-3*h)**2*(t-3*h)**2*mp.exp(lg(s+t)-lg(s)-(t+2)*L)*mp.sinpi(s+t)
    B=(s+h)**2*(t+h)**2*mp.exp(lg(s/2+t)-lg(s/2)-(t+2)*L)*(mp.sinpi(s+t)+mp.sinpi(t))
    C=(s+h)**2*(t+h)**2*mp.sqrt(pi)*mp.mpf(2)**t*mp.rgamma((1-t)/2)*mp.exp(lg(s+t/2)-lg(s)-(t+2)*L)*mp.sinpi(s+t/2)
    return (A+B+C)*sc
def W(s,t):       # Re s<=0
    L=mp.log(-s)
    return ((s-3*h)**2*(t-3*h)**2*mp.exp(lg(1-s)-lg(1-s-t)-t*L)+(s+h)**2*(t+h)**2*(mp.exp(lg(1-s/2)-lg(1-s/2-t)-t*L)+mp.sqrt(pi)*mp.mpf(2)**t*mp.rgamma((1-t)/2)*mp.exp(lg(1-s)-lg(1-s-t/2)-t*L)))/s**2
rho=mp.mpf('0.2')
T=[3*h+r*mp.expjpi(mp.mpf(2*k)/12) for r in (0,rho/2,rho) for k in range(12 if r else 1)]
for j in (10,20,40,80,160,320):
    R=mp.mpf(2*j); 
    # angles: fine near the positive axis (scale 1/R), coarse elsewhere
    ths=sorted(set([float(x)/float(R) for x in np.linspace(-6,6,61)]+list(np.linspace(-0.5,0.5,41))))
    mR=min(abs(ZR(R*mp.expjpi(th),t)) for t in T for th in ths)
    mL=min(abs(W(R*mp.expjpi(th),t)) for t in T for th in np.linspace(0.5,1.5,21))
    print("|s|=%4d, |t-3/2|<=%s: min |Z|e^{-pi|Im s|} on Re s>=0: %s ; min |M/(Gamma(1-t)(-s)^t s^2)| on Re s<=0: %s"%(2*j,mp.nstr(rho,2),mp.nstr(mR,4),mp.nstr(mL,4)))
