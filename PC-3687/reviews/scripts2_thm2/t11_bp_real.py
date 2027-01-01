# real branch points in D_II for small T; which one does f_0 hit first (along the real axis)?
import sys; sys.path.insert(0,'reviews/scripts2_thm2')
import numpy as np, warnings
warnings.filterwarnings('ignore')
from fast import *
from t4_scan import TD,newton,speeds
import t6_bp_core as c
lst=[]
for k in range(2,42,2):
    T0=k; best=None
    for s0 in (-0.5,-0.4,-0.3,-0.2,-0.1,0,0.05,0.1):
        for tp0 in (-0.45,-0.35,-0.25,-0.2):
            r=c.bp(s0,T0,tp0)
            if r[2] and abs(r[0].imag)<1e-7 and abs(r[1].imag)<1e-7 and -1<r[1].real<0.5:
                q=(T0+r[1].real,r[0].real)
                if all(abs(q[0]-x[0])+abs(q[1]-x[1])>1e-5 for x in lst): lst.append(q)
print("real branch points (t*,s*):",[(round(a,4),round(b,4)) for a,b in sorted(lst)])
# f_0 along the real axis towards the first branch point
s=-0.5088; T0=2
for tp in np.concatenate((np.arange(-1+0.01,-0.45,0.01),[-0.445,-0.442,-0.441,-0.4406])):
    td=TD(T0,tp); s,e=newton(td.Phi,s)
    if tp>-0.6 or abs(tp+0.8)<1e-9: print("  t=%.4f f_0=%.5f%+.1ei f_0'=%.3f"%(T0+tp,s.real,s.imag,speeds(np.array([s]),T0,tp,td)[0].real))
