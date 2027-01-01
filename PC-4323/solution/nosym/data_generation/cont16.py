"""pseudo-arclength continuation of the branch from (round sphere, xi=3/4).  usage: cont16.py lev ds nsteps ximax tag [restart.npz]"""
import sys; from s16b import *
lev=int(sys.argv[1]); ds=float(sys.argv[2]); ns=int(sys.argv[3]); xm=float(sys.argv[4]); tag=sys.argv[5]; t0=time.time()
B=S16(lev); print('lev',lev,'n',B.n,'charges',len(B.ch),'points',B.S.N,B.Np,'t=%.1f'%(time.time()-t0),flush=True); wx=4.0; n=B.n
if len(sys.argv)>6:
    d=np.load(sys.argv[6]); 
    if int(d['lev'])==lev: z,xi,tz,tx=d['z'],float(d['xi']),d['tz'],float(d['tx'])
    else: B2=S16(int(d['lev'])); z=B.embed(B2,d['z']); tz=B.embed(B2,d['tz']); xi=float(d['xi']); tx=float(d['tx'])
    z,xi,nb,k,LU=newton(B,z,xi,row=np.append(np.zeros(n),1.0),val=xi); print('restart xi %.6f res %.1e it %d'%(xi,nb,k),fmt(B.info(z,xi)),flush=True)
else:
    J=B.jac(B.z0,.75); U,s,Vt=np.linalg.svd(J); N=Vt[-3:]
    def proj(sel):   # kernel vector supported in the blocks sel
        ix=np.concatenate([np.arange(a,b) for c,f,key,a,b in B.blk if sel(c)]); M=N[:,ix]; w,V=np.linalg.eigh(M@M.T); v=V[:,-1]@N; print('   kernel vector, weight inside: %.6f'%w[-1]); return v
    vA=proj(lambda c:c[0]%2==1); vf=proj(lambda c:c==(0,1)); best=None
    for sg in (1,):
        t1=.2; z=B.z0+t1*vA+sg*4.71*t1*vf; row=np.append(vA,0.0); z,xi,nb,k,LU=newton(B,z,.755,row=row,val=vA@B.z0+t1,verbose=True); print('start: xi %.6f t2/t1 %.4f'%(xi,vf@(z-B.z0)/t1),'res %.1e'%nb,fmt(B.info(z,xi)),flush=True)
    dz=z-B.z0; nn=np.sqrt(dz@dz+wx**2*(xi-.75)**2); tz,tx=dz/nn,wx**2*(xi-.75)/nn
LU=None
for k in range(ns):
    zg,xg=z+ds*tz,xi+ds*tx/wx**2
    zn,xn,nb,it,LU=newton(B,zg,xg,row=np.append(tz,tx),val=tz@z+tx*xi+ds,it=12,tol=1e-10)
    if nb>1e-7 or not np.isfinite(nb):
        ds*=.5; print('halved',ds,'res %.1e'%nb,flush=True); LU=None
        if ds<.01: break
        continue
    dz,dx=zn-z,xn-xi; nn=np.sqrt(dz@dz+wx**2*dx*dx); z,xi,tz,tx=zn,xn,dz/nn,wx**2*dx/nn; I=B.info(z,xi)
    print('%3d xi %.6f |dz| %.3f it %d res %.0e '%(k,xi,np.linalg.norm(z-B.z0),it,nb),fmt(I),'t=%.0f'%(time.time()-t0),flush=True); np.savez('b16_%s.npz'%tag,z=z,xi=xi,tz=tz,tx=tx,lev=lev)
    if it<=5: ds=min(ds*1.3,.6)
    if xi>xm: break
