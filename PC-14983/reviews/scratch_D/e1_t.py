import time,sys
sys.argv=['x','7']
from e1_general import *
t=time.time()
for d in (0.1,0.05,0.025):
    e=np.zeros(3)
    for it in range(8):
        D0=Delta(e,d); 
        if np.abs(D0).max()<1e-12: break
        J=np.column_stack([(Delta(e+1e-5*np.eye(3)[k],d)-Delta(e-1e-5*np.eye(3)[k],d))/2e-5 for k in range(3)])
        e=e-np.linalg.solve(J,D0)
    s=s_of_e(e); lp=residues(d,s,0)[0]; lq=residues(d,s,1)[0]
    print(d,"e/d",np.round(e/d,3),"Delta %.0e"%np.abs(Delta(e,d)).max(),"res p",np.round(lp/lp[1],4),"q",np.round(lq/lq[1],4),"%.1fs"%(time.time()-t),flush=True)
