"""As l3d_order.py for a configuration with zeros of Dv ON d_2V: curved torus (configuration D of l3c), eps = 1, 0.1; order p refined."""
import os,sys,time
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(k,'1')
sys.path.insert(0,'reviews/local_checks_lemma')
import numpy as np
from l3c_graded import Blocks,geometry,cosw,J_and_I3
w=cosw(np.random.default_rng(11),.6)
for p in [int(a) for a in sys.argv[1:]] or [4,6]:
    t0=time.time(); S=Blocks(geometry(.12,.2,.17,5),w,p=p); S.ids=['d1','G','d2']; nd=lambda i:np.unique(np.concatenate([S.con[e].reshape(S.p+1,-1)[:,0] for e,t in enumerate(S.tag) if t is not None and t[0]==i])); n1,n2=nd('d1'),nd('G'); s=f'p={p} N={S.N}'
    for eps,v in S.solve(np.r_[n1,n2],np.r_[0*n1,.6635+0*n2],(1.,.1)):
        r=J_and_I3(S,v,eps,.6635,2); s+=f' | eps={eps}: J={r["J"]:+.6f} diff={r["J"]-r["I3"]:+.1e} chi={r["chi"]:+.6f}'
    print(s,f'({time.time()-t0:.0f}s)',flush=True)
