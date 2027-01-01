# NOTE: useless, the .npz does not contain the reference metric; loadS sets b=u, so xi=0 identically
"""DeTurck norm of stored Saturns, patch by patch, with THEIR saturnsolve.py (from my copy of the folder): value, place, distribution; coarse against fine grid."""
import sys,os,numpy as np
sys.path.insert(0,'reviews/review5b_scripts/work/solution/code'); os.chdir('reviews/review5b_scripts/work/solution/code')
from saturnsolve import loadS,compiledS
K='scratch/keep/'
for fn in sys.argv[1:]:
    r=loadS(K+fn); C=compiledS(r.spin); S=r.charges(); s2=min(1,(S['S'] if isinstance(S,dict) else S[0])**(2/3)); print('\n%s n %s  s^2=%.3f'%(fn,r.g.n,s2))
    for k,p in enumerate(r.g.P):
        v=np.abs(np.array(C[0 if k<3 else 1][2](*r.args(k)))).ravel()*s2; X,Y=np.array(p.X).ravel(),np.array(p.Y).ravel(); i=v.argmax(); n=len(v)
        if k<3: pos='x=%.3f y/yh=%.4f'%(X[i],Y[i]/r.g.yh)
        else: pos='(u-uc)/(um-uc)=%.3f w=%.3f'%((X[i]-r.g.uc)/(r.g.um-r.g.uc),Y[i])
        print('  patch %d: z=xi^2 s^2: median %.1e 90%% %.1e max %.1e at %s ; |xi|s: median %.1e max %.1e  (%d points)'%(k+1,np.median(v),np.quantile(v,.9),v.max(),pos,np.sqrt(np.median(v)),np.sqrt(v.max()),n),flush=True)
