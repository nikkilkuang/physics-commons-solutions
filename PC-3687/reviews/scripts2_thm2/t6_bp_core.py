# Branch points of zero functions in D' for large T (Claim (B)): solve Phi=Phi_s=0; check w*-k ~ -1/Lambda, Re s*~loglog/log,
# and lim |f'| |t-t*|^{1/2}, order 2.
import sys; sys.path.insert(0,'reviews/scripts2_thm2')
import numpy as np, warnings
warnings.filterwarnings('ignore')
from fast import *
from t4_scan import TD,newton
def bp(s,T0,tp,it=60,h=1e-3):
    s=complex(s);tp=complex(tp)
    def row(tpp):
        v=TD(T0,tpp).Phi(s+h*np.arange(-2,3))
        return v[2],(8*(v[3]-v[1])-(v[4]-v[0]))/(12*h),(-v[4]+16*v[3]-30*v[2]+16*v[1]-v[0])/(12*h*h)
    for k in range(it):
        f0,f1,f2=row(tp); a=row(tp+h); b=row(tp-h)
        J=np.array([[f1,(a[0]-b[0])/(2*h)],[f2,(a[1]-b[1])/(2*h)]])
        d=np.linalg.solve(J,np.array([f0,f1])); m=max(abs(d))
        if m>0.05: d=d*(0.05/m)
        s-=d[0];tp-=d[1]
        if m<1e-9: return s,tp,True,f2,(a[0]-b[0])/(2*h)
        if abs(tp.imag)>1 or abs(tp.real)>2.5 or abs(s)>2: return s,tp,False,0,0
    return s,tp,m<1e-6,f2,(a[0]-b[0])/(2*h)
