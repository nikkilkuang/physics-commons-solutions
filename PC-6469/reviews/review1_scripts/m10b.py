import sys; sys.path.append('~/.local/lib/python3.12/site-packages')
import pymupdf, numpy as np
pi=np.pi
p=pymupdf.open('sources/arXiv_1412.5680/src/micro_M_10.pdf')[0]; dr=p.get_drawings()
fx=lambda x:5+(x-160.09)/(1965.44-160.09)*5; fy=lambda y:(1312.57-y)/(1312.57-36.0)*40
def curve(i):
    P=[]; kinds=set()
    for it in dr[i]['items']:
        kinds.add(it[0]); q=[(z.x,z.y) for z in it[1:] if hasattr(z,'x')]
        if it[0]=='c':
            a,b,c,d=map(np.array,q)
            for t in np.linspace(0,1,6)[(1 if P else 0):]: P.append((1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d)
        else: 
            for z in q[(1 if P else 0):]: P.append(np.array(z))
    P=np.array(P); return fx(P[:,0]),fy(P[:,1]),kinds
for nm,i in (('red(thin)',4),('blue(fat)',5)):
    J,A,k=curve(i); print(nm,k,len(J),'first (%.4f,%.3f) last (%.4f,%.3f)'%(J[0],A[0],J[-1],A[-1]))
    s=np.concatenate([[0],np.cumsum(np.hypot(np.diff(J)*30,np.diff(A)))]); 
    # smooth slope dA/dJ by local fits
    for f in np.linspace(0.02,0.98,13):
        c=f*s[-1]; w=np.abs(s-c)<0.04*s[-1]
        if w.sum()>5 and np.ptp(J[w])>1e-6:
            q=np.polyfit(J[w]-J[w].mean(),A[w],1); print('   J=%.4f A=%.3f dA/dJ=%.2f  => Omega/kappa=%.4f'%(J[w].mean(),A[w].mean(),q[0],-q[0]/(8*pi)))
