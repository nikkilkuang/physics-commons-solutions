"""usage: export_bar.py bar_file K out.json : approximate solution (t,s,r) and polynomial approximations EA,EC,ES of e^{s-t}, e^{s-2t}cosh3r, e^{s-2t}sinh3r.
Coefficients w.r.t. d_{jl}(x) cos(j th) as hex floats (double precision, not rigorous; the proof code checks everything)."""
import sys,json,numpy as np
from capt import *
d=np.load(sys.argv[1]); p,q,K0=int(d['p']),int(d['q']),int(d['K']); K=int(sys.argv[2]); S=Capt(p,q,K0,Nx=2*K0+40,Nt=2*(3*(K0//(p+q))+8)); u=d['u']
J=S.jets(u); t,s,r=J[:,0]; E=[np.exp(s-t),np.exp(s-2*t)*np.cosh(3*r),np.exp(s-2*t)*np.sinh(3*r)]; ue=[S.proj(E[0],0),S.proj(E[1],0),S.proj(E[2],2)]
out={'p':p,'q':q,'K':K,'basis':'d_{jl}(x) cos(j th), k=j(p+q)+2l<=K'}
cut=lambda v,c:{str(j):[float(a).hex() for a in v[sl][:max(0,(K-j*(p+q))//2+1)]] for j,sl in S.sl[c].items() if j*(p+q)<=K}
for c,nm in enumerate(('t','s','r')): out[nm]=cut(u,c)
for c,nm,v in ((0,'EA',ue[0]),(0,'EC',ue[1]),(2,'ES',ue[2])): out[nm]=cut(v,c)
json.dump(out,open(sys.argv[3],'w'),indent=0); print(sys.argv[3],{nm:sum(len(v) for v in out[nm].values()) for nm in ('t','s','r','EA','EC','ES')})
