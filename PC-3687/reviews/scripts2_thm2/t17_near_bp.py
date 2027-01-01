# (4.8): |f'(t)| <= 1+C |Lambda (t-t*)|^{-1/2} near the (also non-real) branch points for large T
import sys; sys.path.insert(0,'reviews/scripts2_thm2')
import numpy as np, warnings
warnings.filterwarnings('ignore')
from fast import *
import t6_bp_core as c
from t4_scan import TD,newton,speeds
from t5_large import zeros_strip
for T0 in (40,2000,10**5,2*10**6,2*10**8,2*10**10):
    L=np.log(T0); bps=[]
    for k in (0,1):
        for y in np.linspace(-0.32,0.32,9):
            s=np.log(max(L/4,1.0))/L+1j*y; r=c.bp(s,T0,k-1/L-s)
            if r[2] and abs(r[1].imag)<5/16 and all(abs(r[1]-q[1])>1e-5 for q in bps): bps.append(r)
    for s,tp,_,f2,ft in bps:
        mx=[]; oth=0; tw=0
        for rho in (1e-5,1e-4,1e-3,1e-2,3e-2):
            m=0
            for ph in np.linspace(0,2*np.pi,8,endpoint=False)+0.1:
                t1=tp+rho*np.exp(1j*ph); td=TD(T0,t1)
                for sg in (1,-1):
                    z,e=newton(td.Phi,s+sg*np.sqrt(-2*ft*(t1-tp)/f2+0j)); m=max(m,abs(speeds(np.array([z]),T0,t1,td)[0]))
            mx.append(m*np.sqrt(L*rho))
        print("T0=%.0e t*-T0=%.4f%+.4fi: max|f'| sqrt(Lambda |t-t*|) for |t-t*|=1e-5..3e-2: %s   (limit 1/sqrt2=0.707)"%(T0,tp.real,tp.imag,np.round(mx,3)),flush=True)
# largest speed at points of D with distance >= 0.25/Lambda from every branch point of that zero (T0=2e8)
