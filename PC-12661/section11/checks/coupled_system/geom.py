# Orbit surface used as a test case (review round 7, part P):
# half plane rho>0 minus two half discs (Sigma_1, Sigma_2), minus one disc (boundary = circle Gamma_c of the axis),
# with one exceptional orbit e of order 3.   All in the coordinate Z = rho + i z.
import numpy as np
from scipy.spatial import Delaunay
Z1,A1 = 2.0,0.8          # centre on the axis and radius of Sigma_1
Z2,A2 = -1.6,0.6
CC,C0 = np.array([2.2,0.4]),0.5     # circle of the axis
E = np.array([1.6,-1.9]); P = 3     # exceptional orbit, order 3
SE = 0.8                            # radius of the region where q is flat on the slice / transition
R3 = 3.2; EPS2 = 2.0; R = 4*R3*np.exp(1/EPS2); R0 = 3.0
ROUT = 60.0
def smooth(t):   # C^infty step 0 -> 1 on [0,1]
    t = np.clip(t,0,1); a = np.where(t>0,np.exp(-1/np.maximum(t,1e-12)),0); b = np.where(t<1,np.exp(-1/np.maximum(1-t,1e-12)),0)
    return a/(a+b)
def d1(p): return np.hypot(p[:,0],p[:,1]-Z1)-A1
def d2(p): return np.hypot(p[:,0],p[:,1]-Z2)-A2
def dc(p): return np.hypot(p[:,0]-CC[0],p[:,1]-CC[1])-C0
def de(p): return np.hypot(p[:,0]-E[0],p[:,1]-E[1])
def rr(p): return np.hypot(p[:,0],p[:,1])
def sdf(p):      # negative inside
    return np.max(np.stack([-p[:,0],-d1(p),-d2(p),-dc(p),rr(p)-ROUT]),axis=0)
def hfun(p,h0):
    s = np.minimum(d1(p),d2(p))
    h = np.minimum.reduce([0.6+0.10*np.maximum(s,0)/h0*1.0, 0.6+0.12*np.maximum(dc(p),0)/h0, 0.35+0.18*de(p)/h0, 0.9+0.10*p[:,0]/h0+0.06*rr(p)/h0])
    hh = h0*h
    # resolve the ring where f vanishes at r=R
    hh = np.minimum(hh, 0.6+0.15*np.abs(rr(p)-R))
    return np.maximum(hh,0.2*h0)
# --- Changed after the review (the reviewer's version is in reviews/round7_P_scripts/geom.py): there q is flat near the circle Gamma_c.
# Then Gamma_c is not a geodesic of q, and the metric q + b^2 dphi^2 of M is only Lipschitz at Gamma_c.  Here q is the flat cylinder
# dt^2 + C0^2 dtheta^2 near Gamma_c, t = C0 log(|Z-CC|/C0) = distance to Gamma_c, and b = t; so the metric of M is smooth.
def tc(p): return C0*np.log(np.maximum(dc(p)+C0,1e-300)/C0)
def chic(p): return 1-smooth((dc(p)-0.35)/0.5)          # 1 for dc <= 0.35, 0 for dc >= 0.85
def mu(p):       # q = exp(2 mu)|dZ|^2 ; near e: Z-e = w^3, q = |dw|^2 ; near Gamma_c: the cylinder
    d = np.maximum(de(p),1e-14)
    chi = 1-smooth((d-0.3)/(SE-0.3))
    return chi*(-np.log(P)-(1-1/P)*np.log(d)) - chic(p)*tc(p)/C0
def b(p):        # norm of the Killing field: 0 on the axis and on Gamma_c, with unit gradient there; b = t for dc <= 0.1
    rho = np.maximum(p[:,0],0); t = np.where(dc(p)>0,np.maximum(tc(p),0),0); chb = 1-smooth((dc(p)-0.1)/0.2)
    with np.errstate(divide='ignore',invalid='ignore'):
        v = 1/np.sqrt((1-chb)/rho**2+chic(p)/t**2)
    return np.where((rho<=0)|(dc(p)<=0),0.0,v)
def mesh(h0,niter=60,seed=0):
    rng = np.random.default_rng(seed)
    # initial points by rejection from nested grids
    pts=[]
    L=ROUT
    # multi-level: rings
    edges=[0,4,8,16,30,ROUT]
    for a,bb in zip(edges[:-1],edges[1:]):
        # local size lower bound by sampling
        q=rng.uniform([0,-bb],[bb,bb],(4000,2)); q=q[(rr(q)>=a)&(rr(q)<bb)&(sdf(q)<0)]
        hm=hfun(q,h0).min()*0.9
        xs=np.arange(0,bb+hm,hm); ys=np.arange(-bb,bb+hm,hm*np.sqrt(3)/2)
        X,Y=np.meshgrid(xs,ys); X[1::2]+=hm/2
        g=np.c_[X.ravel(),Y.ravel()]; g=g[(rr(g)>=a)&(rr(g)<bb)]; g=g[sdf(g)<-1e-9]
        keep=rng.random(len(g))<(hm/hfun(g,h0))**2
        pts.append(g[keep])
    p=np.vstack(pts)
    fix=np.array([[0,Z1+A1],[0,Z1-A1],[0,Z2+A2],[0,Z2-A2],[0,ROUT],[0,-ROUT],[0,R],[0,-R],E])
    # points on the interface r=R
    nb=int(np.pi*R/0.6); th=np.linspace(0,np.pi,nb+1)[1:-1]
    fix=np.vstack([fix,np.c_[R*np.sin(th),R*np.cos(th)]]); nf=len(fix)
    d=np.min(np.hypot(p[:,None,0]-fix[None,:,0],p[:,None,1]-fix[None,:,1]),axis=1) if len(p)*nf<5e7 else np.ones(len(p))
    p=np.vstack([fix,p[d>0.5*hfun(p,h0)]])
    for it in range(niter):
        t=Delaunay(p).simplices; c=p[t].mean(1); t=t[sdf(c)<-1e-3*h0]
        e=np.unique(np.sort(np.vstack([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]),axis=1),axis=0)
        v=p[e[:,0]]-p[e[:,1]]; l=np.hypot(v[:,0],v[:,1]); hm=hfun((p[e[:,0]]+p[e[:,1]])/2,h0)
        l0=hm*1.2*np.sqrt((l**2).sum()/(hm**2).sum()) if False else hm*1.15
        F=np.maximum(l0-l,0)/l; Fv=F[:,None]*v
        dp=np.zeros_like(p); np.add.at(dp,e[:,0],Fv); np.add.at(dp,e[:,1],-Fv); dp[:nf]=0
        p=p+0.2*dp
        for k in range(2):
            d=sdf(p); o=d>0; o[:nf]=False
            if o.any():
                q=p[o]; dep=1e-6
                gx=(sdf(q+[dep,0])-d[o])/dep; gy=(sdf(q+[0,dep])-d[o])/dep
                p[o]=q-np.c_[d[o]*gx,d[o]*gy]/np.maximum(gx**2+gy**2,1e-12)[:,None]
    # snap points that are very close to the boundary curves
    for f,cen,rad in ((d1,np.array([0,Z1]),A1),(d2,np.array([0,Z2]),A2),(dc,CC,C0)):
        s=np.abs(f(p))<0.12*hfun(p,h0); s[:nf]=False
        w=p[s]-cen; p[s]=cen+rad*w/np.hypot(w[:,0],w[:,1])[:,None]
    s=(p[:,0]<0.12*hfun(p,h0)); s[:nf]=False; p[s,0]=0
    p=np.vstack([p[:nf],p[nf:][np.min(np.hypot(p[nf:][:,None,0]-p[None,:nf,0],p[nf:][:,None,1]-p[None,:nf,1]),axis=1)>1e-3*h0]]) if len(p)*nf<2e7 else p
    t=Delaunay(p).simplices; c=p[t].mean(1); t=t[sdf(c)<-1e-3*h0]
    a=0.5*((p[t[:,1],0]-p[t[:,0],0])*(p[t[:,2],1]-p[t[:,0],1])-(p[t[:,2],0]-p[t[:,0],0])*(p[t[:,1],1]-p[t[:,0],1]))
    t[a<0]=t[a<0][:,[0,2,1]]; a=np.abs(a)
    # remove slivers
    el=np.stack([np.hypot(*(p[t[:,i]]-p[t[:,(i+1)%3]]).T) for i in range(3)]); qual=4*np.sqrt(3)*a/(el**2).sum(0)
    t=t[qual>0.02]
    used=np.unique(t); m=-np.ones(len(p),int); m[used]=np.arange(len(used))
    return p[used],m[t],qual
if __name__=='__main__':
    import sys,time
    h0=float(sys.argv[1]); t0=time.time(); p,t,q=mesh(h0,int(sys.argv[2]))
    print('h0',h0,'nodes',len(p),'tri',len(t),'min qual kept',q[q>0.02].min(),'slivers',(q<=0.02).sum(),'time',time.time()-t0,'R',R)
    # Euler characteristic of the triangulated surface: half disc with one hole -> 0
    ed=np.unique(np.sort(np.vstack([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]),axis=1),axis=0); print('chi',len(p)-len(ed)+len(t))
    np.savez(sys.argv[3],p=p,t=t)
