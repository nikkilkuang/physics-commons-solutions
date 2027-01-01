"""follow H_n(xi) from the electric family to xi>1 and record sign det L_j, smallest singular values in the sectors of charge j=1..J"""
import os,sys,time
os.environ.setdefault('OPENBLAS_NUM_THREADS','2')
import numpy as np, pickle
from kbreak import *
from cont import *
n=int(sys.argv[1]); K=int(sys.argv[2]); a=float(sys.argv[3]); xc=float(sys.argv[4]); ds=float(sys.argv[5]); J=int(sys.argv[6]); XM=float(sys.argv[7]); nmax=int(sys.argv[8]) if len(sys.argv)>8 else 60
q,p=1,n; t0=time.time(); S,u0,ref,phi=start(q,p,K,a,xc); wx=3.0; u,xi,tu,tx=u0,xc,phi,0.0; js=list(range(1,J+1)); print('n=%d K=%d unknowns %d'%(n,K,S.n)); rec=[]
prev=None
for k in range(nmax):
    un,xn,nb,ok,it=newton(S,u+ds*tu,xi+ds*tx/wx**2,ref,(tu,tx),tu@u+tx*xi+ds)
    if not ok:
        ds*=.5; print('step halved %.4f |r| %.1e'%(ds,nb)); 
        if abs(ds)<0.01: break
        continue
    du,dx=un-u,xn-xi; nn=np.sqrt(du@du+wx**2*dx*dx); u,xi=un,xn; tu,tx=du/nn,wx**2*dx/nn
    o=sector(S,S.jet(u),ref,xi,js,K); sg=''.join('+' if o[j]['sign']>0 else '-' for j in js); rec.append((xi,u.copy(),{j:(o[j]['sign'],o[j]['sv'],o[j]['ev']) for j in js}))
    print('%2d amp %.3f xi %.5f'%(k+1,phi@(u-u0),xi),info(S,u,ref,xi),' signs',sg,' min sv',' '.join('%.3f'%o[j]['sv'][-1] for j in js),'t=%.0f'%(time.time()-t0)); sys.stdout.flush()
    if xi>XM: break
pickle.dump(dict(n=n,K=K,a=a,rec=rec),open('kb_n%d_K%d.pkl'%(n,K),'wb'))
