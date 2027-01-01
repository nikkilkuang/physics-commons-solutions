"""continuation with stretched reference metric.  usage: cont_s.py lev l1,l3,l4 ds nsteps ximax tag start.npz"""
import sys; from stretch import *
lev=int(sys.argv[1]); l=[float(x) for x in sys.argv[2].split(',')]; Lam=(l[0],l[0],l[1],l[2]); ds=float(sys.argv[3]); ns=int(sys.argv[4]); xm=float(sys.argv[5]); tag=sys.argv[6]; t0=time.time(); wx=4.0
B=SL(lev,Lam); n=B.n; print('lev',lev,'Lam',Lam,'n',n,'P',B.P,'t=%.1f'%(time.time()-t0),flush=True)
def load(f):
    d=np.load(f); A=SL(int(d['lev']),d['Lam'] if 'Lam' in d else (1,1,1,1)); return A,d['z'],float(d['xi'])
A,zA,xi=load(sys.argv[7])
if A.lev==lev and np.allclose(A.Lam,B.Lam): z=zA
elif np.allclose(A.Lam,B.Lam): z=B.embed(A,zA)
else: z=transfer(B,A,zA)
print('transferred: ',fmt(B.info(z,xi)),flush=True)
z,xi,nb,k,LU=newton(B,z,xi,verbose=True,it=15,maxstep=.5); print('xi %.6f res %.1e it %d'%(xi,nb,k),fmt(B.info(z,xi)),'t=%.0f'%(time.time()-t0),flush=True); assert nb<1e-6
np.savez('s_%s.npz'%tag,z=z,xi=xi,lev=lev,Lam=B.Lam)
# tangent
tv=np.linalg.solve(B.jac(z,xi),-B.dxi(z,xi)); nn=np.sqrt(tv@tv+wx**2); tz,tx=tv/nn,wx**2/nn; LU=None
for k in range(ns):
    zg,xg=z+ds*tz,xi+ds*tx/wx**2
    zn,xn,nb,it,LU=newton(B,zg,xg,row=np.append(tz,tx),val=tz@z+tx*xi+ds,it=12,tol=1e-10)
    if nb>1e-7 or not np.isfinite(nb):
        ds*=.5; print('halved',ds,'res %.1e'%nb,flush=True); LU=None
        if ds<.01: break
        continue
    dz,dx=zn-z,xn-xi; nn=np.sqrt(dz@dz+wx**2*dx*dx); z,xi,tz,tx=zn,xn,dz/nn,wx**2*dx/nn; I=B.info(z,xi)
    print('%3d xi %.6f it %d res %.0e '%(k,xi,it,nb),fmt(I),'t=%.0f'%(time.time()-t0),flush=True); np.savez('s_%s.npz'%tag,z=z,xi=xi,lev=lev,Lam=B.Lam); np.savez('s_%s_%d.npz'%(tag,k),z=z,xi=xi,lev=lev,Lam=B.Lam)
    if it<=5: ds=min(ds*1.3,.8)
    if xi>xm: break
