# find boundary vertices that are on none of the boundary curves, snap them, write the mesh again
import numpy as np, sys
import geom as G
d=np.load(sys.argv[1]); p,t=d['p'].copy(),d['t']
ed=np.sort(np.vstack([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]),axis=1); u,cn=np.unique(ed,axis=0,return_counts=True); bv=np.unique(u[cn==1])
D=np.stack([p[bv,0],np.abs(G.d1(p[bv])),np.abs(G.d2(p[bv])),np.abs(G.dc(p[bv])),np.abs(G.rr(p[bv])-G.ROUT)],axis=1); k=D.argmin(1); m=D.min(1)
bad=m>1e-7; print('boundary vertices',len(bv),'not on a boundary curve:',bad.sum()); 
for i in np.where(bad)[0]: print('   vertex',np.round(p[bv[i]],4),'nearest curve',['axis','Sigma1','Sigma2','Gamma_c','outer'][k[i]],'distance %.4f'%m[i])
for i in np.where(bad)[0]:
    v=bv[i]
    if k[i]==0: p[v,0]=0
    else:
        cen,rad={1:(np.array([0,G.Z1]),G.A1),2:(np.array([0,G.Z2]),G.A2),3:(G.CC,G.C0),4:(np.array([0,0]),G.ROUT)}[k[i]]; w=p[v]-cen; p[v]=cen+rad*w/np.hypot(*w)
x=p[t]; a=0.5*((x[:,1,0]-x[:,0,0])*(x[:,2,1]-x[:,0,1])-(x[:,2,0]-x[:,0,0])*(x[:,1,1]-x[:,0,1])); el=sum(((x[:,i]-x[:,(i+1)%3])**2).sum(1) for i in range(3)); q=4*np.sqrt(3)*a/el
# drop boundary slivers created by the snapping
while True:
    ed=np.sort(np.stack([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]],axis=1).reshape(-1,2),axis=1); u,inv,cn=np.unique(ed,axis=0,return_inverse=True,return_counts=True); onb=(cn[inv.reshape(-1,3)]==1).any(1); dr=(q<0.03)&onb
    print('min quality',q.min(),'dropped',dr.sum())
    if not dr.any(): break
    t=t[~dr]; q=q[~dr]
used=np.unique(t); mm=-np.ones(len(p),int); mm[used]=np.arange(len(used)); np.savez(sys.argv[2],p=p[used],t=mm[t]); print('nodes',len(used),'min area',a.min())
