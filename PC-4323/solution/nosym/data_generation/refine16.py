"""Newton at xi=1 on increasing resolution, reference metric Lam fixed.  usage refine16.py start.npz lev,lev,... outprefix"""
import sys; from stretch import *
from regauge import spec
d=np.load(sys.argv[1]); A=SL(int(d['lev']),d['Lam']); z=d['z']; t0=time.time()
for lev in [int(x) for x in sys.argv[2].split(',')]:
    B=SL(lev,A.Lam); z=B.embed(A,z); print('lev',lev,'n',B.n,'P',B.P,'Lam',B.Lam,'t=%.0f'%(time.time()-t0),flush=True)
    z,xi,nb,k,LU=newton(B,z,1.0,verbose=True,it=9,maxstep=1.0,fac=.02); I=B.info(z,1.0); print('  res %.1e it %d'%(nb,k),fmt(I),'meanA2 %.8f'%I['meanA2'],'t=%.0f'%(time.time()-t0)); print('   ',spec(B,z),flush=True); np.savez(sys.argv[3]+'_L%d.npz'%lev,z=z,xi=1.0,lev=lev,Lam=B.Lam); A=B; del LU
