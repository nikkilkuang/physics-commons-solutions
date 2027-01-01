# follow f_0 from (1/2,1) along the real axis into D_II and to large t; also on Im t=+-0.24; and to t=-1/2+
import sys; sys.path.insert(0,'reviews/scripts2_thm2')
import numpy as np, warnings
warnings.filterwarnings('ignore')
from fast import *
from t4_scan import TD,newton,speeds
for im in (0.0,0.24,0.31):
    s=-0.52; out=[]; mx=0; mxd=0; mstep=0
    ts=np.arange(0.5,45.0,0.01)
    for t in ts:
        T0=2*int(round(t/2)); tp=complex(t-T0,im)
        if T0==0 and tp.real<0.3: tp=complex(t,im)
        td=TD(T0,tp); s1,e=newton(td.Phi,s); mstep=max(mstep,abs(s1-s)) if t>0.5 else 0; s=s1
        sp=abs(speeds(np.array([s]),T0,tp,td)[0]); mx=max(mx,sp); mxd=max(mxd,abs(s+0.5))
        if any(abs(t-q)<1e-9 for q in (0.5,0.75,1,2,3,5,10,20,40)): out.append("f(%.2f)=%.4f%+.4fi"%(t,s.real,s.imag))
    print("Im t=%.2f: max|f0+1/2|=%.4f max|f0'|=%.3f max step %.3f |"%(im,mxd,mx,mstep),"; ".join(out),flush=True)
