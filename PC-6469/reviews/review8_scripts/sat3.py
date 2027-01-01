import io,contextlib,json,numpy as np
src=open('sat.py').read().split("print('Saturns 1.12')")[0].replace('zc=.01','zc=.1'); buf=io.StringIO(); g={}
with contextlib.redirect_stdout(buf): exec(src,g)
t=g['test']
print('all with z<0.1'); t(2.,1.,1.8,(1.,1.8),(1.862,1.95,2.1),4.0); t(2.,0.,1.8,(1.,1.8),(1.985,2.1),4.0); t(1.12,1.,1.25,(1.,1.25),(.711,.74,.777),2.081); t(1.4,0.,.7,(.7,1.3),(1.2,1.36,1.546),2.0)
d=json.load(open('scratch/review8/solution/data/rows_rings.json'))['rows']; z=lambda r:r['xi2']*min(1,r['S']**(2/3))<.01
L=sorted((r['kap'],t,r['O1'],r['Phi'],r['S'],r['J1'],r['kerr'],r['xi2']) for t in d for r in d[t] if abs(r['O1']-1.3)<3e-5 and r['O2']==0 and z(r) and 1.0<r['kap']<2.4)
from scipy.interpolate import CubicSpline
from scipy.integrate import quad
A=[(k,f) for k,tt,o,f,*_ in L if tt.startswith('A130')]; x=np.array([a[0] for a in A]); u=np.argsort(x); x=x[u]; y=np.log(np.array([a[1] for a in A])[u]); m=np.r_[True,np.diff(x)>1e-6]; F=CubicSpline(np.log(x[m]),y[m]) if m.sum()>3 else None
for k,tt,o,f,S,J,ke,xi in L: print('(1.3,0) k=%.4f %-6s Phi=%.7f  S=%.6f J1=%.6f  rel. to A130 spline %s'%(k,tt,f,S,J,'%+.1e'%(f/np.exp(F(np.log(k)))-1) if F is not None and x.min()<=k<=x.max() else '-'))
