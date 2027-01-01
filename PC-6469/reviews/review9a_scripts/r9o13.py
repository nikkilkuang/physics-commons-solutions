import numpy as np, tables6 as t6
from check_lines import lines,integral
R,_=t6.ring_rows(); o=lines([r for t in R for r in R[t]]); a=1.3; w=.45; V=sorted(k[1] for k in o if k[0]==a and k[1]>0); print(V[:4], 'knots of (1.3,0):',np.exp(o[a,0.][3]).round(4))
for k in (1.0,1.05,1.1,1.1223,1.15,1.193,1.24,1.2654,1.3,1.4268,1.6):
    x=np.log(k); g=lambda v,n:float(np.exp(o[a,v][2][n](x))); N=[v for v in V if o[a,v][0]<=x<=o[a,v][1]][:3]; P=g(w,'Phi'); u=[(v*v,g(v,'J2')/v) for v in N]
    print('%.4f %+.2e'%(k,(P-g(0.,'Phi')+integral([z[0] for z in u],[z[1] for z in u],0.,w*w,lambda t,p:p/2))/P))
