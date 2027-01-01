"""Lemma 4.5(c),(d) with zeros of Dv resolved (referee script).
Surface: torus [-1,1]x[-1/2,1/2], metric e^{2w} delta, w even in x and y (random cosine series), holes: d_1V centred (0,1/2), Gamma centred (1,1/2), and optionally two d_2V holes at (+-1/2,0).
By symmetry one quarter [0,1]x[0,1/2] suffices; the zeros of Dv are at (0,0),(1,0) (interior saddles) and at (1/2 +- R3, 0) (zeros on d_2V): corners of blocks, geometric mesh grading there."""
import os,sys,time
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(k,'1')
sys.path.insert(0,'reviews/local_checks_lemma')
import numpy as np, scipy.sparse as sps, scipy.sparse.linalg as spl
from numpy.polynomial import legendre as Le
from sem import Surf,gll,lag
ok=True
class Blocks(Surf):
    def __init__(s,blocks,w,p=6,q=None):
        s.p=p; q=q or p+5; s.q=q; s.w=w; g=gll(p); gx,gw=Le.leggauss(q); s.gx,s.gw=gx,gw; s.B,s.D=lag(g,gx); s.DG=lag(gx,gx)[1]; s.shear=0; maps=[]; s.tag=[]
        for (c,R,tA,tB,A,Bp,ident,xb,eb) in blocks:
            c,A,Bp=[np.array(z,float) for z in (c,A,Bp)]
            for a in range(len(xb)-1):
                for b in range(len(eb)-1):
                    def f(r,z,A=A,Bp=Bp,tA=tA,tB=tB,x0=xb[a],x1=xb[a+1],e0=eb[b],e1=eb[b+1],c=c,R=R):
                        x=x0+(x1-x0)*(1+r)/2; e=e0+(e1-e0)*(1+z)/2; th=tA+(tB-tA)*x
                        C=c[:,None]+R*np.array([np.cos(th),np.sin(th)]); Cp=R*(tB-tA)*np.array([-np.sin(th),np.cos(th)]); S=A[:,None]+(Bp-A)[:,None]*x; Sp=(Bp-A)[:,None]*np.ones_like(x)
                        return (1-e)*C+e*S,((1-e)*Cp+e*Sp)*(x1-x0)/2,(S-C)*(e1-e0)/2
                    maps.append(f); s.tag.append((ident,R,c) if b==0 else None)
        s.maps=maps; Rg,Sg=[a.ravel() for a in np.meshgrid(g,g,indexing='ij')]; s.ne=len(maps)
        Xn=np.array([f(Rg,Sg)[0] for f in maps]); key=np.round(np.stack([Xn[:,0].ravel(),Xn[:,1].ravel()],1)*1e9).astype(np.int64)+0
        un,inv=np.unique(key,axis=0,return_inverse=True); s.con=inv.reshape(s.ne,-1); s.N=len(un)
        Rq,Sq=[a.ravel() for a in np.meshgrid(gx,gx,indexing='ij')]; s.W=np.outer(gw,gw).ravel(); s.Br=np.kron(s.D,s.B); s.Bs=np.kron(s.B,s.D)
        X,Xr,Xs=[np.array(a) for a in zip(*[f(Rq,Sq) for f in maps])]; det=Xr[:,0]*Xs[:,1]-Xr[:,1]*Xs[:,0]; assert np.all(np.sign(det)==np.sign(det[:,:1]))
        s.rx,s.ry,s.sx,s.sy=Xs[:,1]/det,-Xs[:,0]/det,-Xr[:,1]/det,Xr[:,0]/det; s.det=np.abs(det); s.dA0=s.det*s.W; s.w0=w(X[:,0],X[:,1])[0]; s.e2=np.exp(-2*s.w0)
    def bdry(s,v,ident):
        out=[]
        for e,t in enumerate(s.tag):
            if t is None or t[0]!=ident: continue
            _,R,c=t; x,wq=Le.leggauss(24); B,D=lag(gll(s.p),x); X,Xr,Xs=s.maps[e](x,-np.ones(24)); V=v[s.con[e]].reshape(s.p+1,s.p+1); v0=B@V[:,0]; vr=D@V[:,0]
            vs=B@(V@lag(gll(s.p),np.array([-1.0]))[1][0]); det=Xr[0]*Xs[1]-Xr[1]*Xs[0]; vx=(Xs[1]*vr-Xr[1]*vs)/det; vy=(-Xs[0]*vr+Xr[0]*vs)/det; er=(X-c[:,None])/R
            out.append((X,np.hypot(Xr[0],Xr[1])*wq,v0,vx*er[0]+vy*er[1],-vx*er[1]+vy*er[0],er,np.full(24,R)))
        return [np.concatenate([o[k] for o in out],-1) for k in range(7)]
def cosw(rng,amp,K=2,L=1):
    co=[(rng.normal()*amp/(1+k+l),k,l) for k in range(K+1) for l in range(L+1) if k+l]
    def w(x,y):
        a=b=c=d=0*x
        for A,k,l in co:
            kx,ky=np.pi*k,2*np.pi*l; a=a+A*np.cos(kx*x)*np.cos(ky*y); b=b-A*kx*np.sin(kx*x)*np.cos(ky*y); c=c-A*ky*np.cos(kx*x)*np.sin(ky*y); d=d-A*(kx**2+ky**2)*np.cos(kx*x)*np.cos(ky*y)
        return a,b,c,d
    return w
def geo(n,s,rev=False,extra=()):           # breakpoints graded towards 0 (or 1)
    g=np.r_[0,s**np.arange(n,-1,-1.0)]; return 1-g[::-1] if rev else g
def merge(a,b): return np.unique(np.round(np.r_[a,b],12))
def geometry(R1,R2,R3,lev,sig=.35):
    pi=np.pi; h=geo(lev,sig)*.5; both=merge(h,1-h[::-1]); e1=1-geo(lev,sig)[::-1]*1.0; e1=merge(e1,[0,.3,.6]); e0=merge(geo(lev,sig),[.4,.7,1.])
    H=lambda *a:np.array(a,float)
    if R3 is None:
        xb1=merge(geo(lev,sig),[.5,1.]); xb2=np.array([0,.5,1.])
        # left square: arc centred (0,1/2); block 1 angles -pi/2..-pi/4 <-> bottom side (zero of Dv at (0,0)); block 2 <-> right side
        B=[(H(0,.5),R1,-pi/2,-pi/4,H(0,0),H(.5,0),'d1',xb1,e1),(H(0,.5),R1,-pi/4,0,H(.5,0),H(.5,.5),'d1',xb2,e1),
           (H(1,.5),R2,-pi/2,-3*pi/4,H(1,0),H(.5,0),'G',xb1,e1),(H(1,.5),R2,-3*pi/4,-pi,H(.5,0),H(.5,.5),'G',xb2,e1)]
    else:
        xb=merge(geo(lev,sig),[.4,.7,1.]); eb=merge(e0,e1)
        B=[(H(0,.5),R1,-pi/2,0,H(0,0),H(.5,.5),'d1',xb,e1),(H(.5,0),R3,pi,pi/2,H(0,0),H(.5,.5),'d2',xb,eb),
           (H(1,.5),R2,-pi/2,-pi,H(1,0),H(.5,.5),'G',xb,e1),(H(.5,0),R3,0,pi/2,H(1,0),H(.5,.5),'d2',xb,eb)]
    return B
def J_and_I3(S,v,eps,rho2,m):
    X,dA0,v0,vx,vy,vxx,vxy,vyy=S.second(v,m); w,wx,wy,wl=S.w(X[:,0],X[:,1]); e2=np.exp(-2*w); n2=vx**2+vy**2; T=e2*n2; Tx=e2*(2*(vx*vxx+vy*vxy)-2*wx*n2); Ty=e2*(2*(vx*vxy+vy*vyy)-2*wy*n2)
    a=np.pi/(2*rho2); f0=np.cos(a*v0); f1=-a*np.sin(a*v0); ps=f0*f0; ps1=2*f0*f1; ps2=-2*a*a*np.cos(2*a*v0); e=eps**2; om=T/(e+T); vT=e2*(vx*Tx+vy*Ty); TT=e2*(Tx**2+Ty**2); Ts=np.maximum(T,1e-300)
    gphi2=f1**2*om*T+f0*f1*e/(e+T)**2*vT+ps*e*e/(e+T)**3*TT/(4*Ts); phi2=ps*om; dA=dA0/e2
    J=4*(np.sum(gphi2*dA)-np.sum(wl*phi2*dA0)); chi=-4*np.sum(wl*dA0); dnt=vT/(2*Ts); gt2=TT/(4*Ts); perp2=np.maximum(gt2-dnt**2,0); wpt=2*e/(e+T)**2; mm=1+2*om
    I3=4*np.sum((om*T*(f1**2-1.5*ps2)-1.5*ps1*wpt*T*dnt-ps*wpt*(dnt**2*(mm-(1-om)/2)+perp2*(1+om)/2))*dA); sing=-4*np.sum(ps*wpt*(dnt**2*(mm-(1-om)/2)+perp2*(1+om)/2)*dA)
    main=4*np.sum((om*T*(f1**2-1.5*ps2)+9*e*om**2*f1**2)*dA); mt={}
    for ij in S.ids:
        Xb,ds,vb,vr,vt,er,R=S.bdry(v,ij); wb=S.w(Xb[0],Xb[1]); Tb=np.exp(-2*wb[0])*(vr**2+vt**2); kds=(-1/R-(wb[1]*er[0]+wb[2]*er[1]))*ds; J+=4*np.sum(kds*np.cos(a*vb)**2*Tb/(e+Tb)); chi+=4*np.sum(kds); mt[ij]=(np.sqrt(Tb).min(),(np.exp(-wb[0])*np.abs(vr)).max())
    return dict(J=J,I3=I3,main=main,chi=chi/(2*np.pi),area=4*np.sum(dA),dir=4*np.sum(T*dA),mt=mt,sing=sing,K=((-wl*e2).min(),(-wl*e2).max()))
def run(name,R1,R2,R3,seed,amp,epss,lev,p=6,tol=1e-3,rho=None):
    global ok
    rng=np.random.default_rng(seed); w=cosw(rng,amp); t0=time.time(); S=Blocks(geometry(R1,R2,R3,lev),w,p=p); S.ids=['d1','G']+(['d2'] if R3 else [])
    # distance d_1V -> Gamma in the metric (Dijkstra on the quarter, 16 neighbours; upper bound for the distance, times .96)
    from scipy.sparse.csgraph import dijkstra
    h=1/160; I,Jj=np.meshgrid(np.arange(161),np.arange(81),indexing='ij'); x,y=I*h,Jj*h; act=(np.hypot(x,y-.5)>=R1)&(np.hypot(x-1,y-.5)>=R2); act&=(np.hypot(x-.5,y)>=R3) if R3 else True; W=np.exp(w(x,y)[0]); id_=np.arange(x.size).reshape(x.shape); a_,b_,l_=[],[],[]
    for a,b in ((1,0),(0,1),(1,1),(1,-1),(2,1),(1,2),(2,-1),(1,-2)):
        I2,J2=I+a,Jj+b; g=(I2<=160)&(J2>=0)&(J2<=80); I2,J2=np.where(g,I2,0),np.where(g,J2,0); g&=act&act[I2,J2]; a_.append(id_[g]);b_.append(id_[I2,J2][g]);l_.append((h*np.hypot(a,b)*(W+W[I2,J2])/2)[g])
    G=sps.csr_matrix((np.concatenate(l_),(np.concatenate(a_),np.concatenate(b_))),shape=(x.size,)*2); D=dijkstra(G,directed=False,indices=id_[act&(np.hypot(x,y-.5)<R1+1.5*h)],min_only=True); rho1=rho or .96*D[id_[act&(np.hypot(x-1,y-.5)<R2+1.5*h)]].min()
    nd=lambda i:np.unique(np.concatenate([S.con[e].reshape(S.p+1,-1)[:,0] for e,t in enumerate(S.tag) if t is not None and t[0]==i])); n1,n2=nd('d1'),nd('G'); dn=np.r_[n1,n2]; dv=np.r_[0*n1,rho1+0*n2]; chi=-4 if R3 else -2
    print(f'{name}: {S.ne} elements p={p}, {S.N} unknowns, rho_1={rho1:.4f}, chi(D)={chi}',flush=True)
    for eps,v in S.solve(dn,dv,epss):
        r=J_and_I3(S,v,eps,rho1,2); er=abs(r['J']-r['I3']); A=r['area']; bound=8*A/rho1**2; good=er<tol*(1+abs(r['J'])) and r['J']<=r['main']+er and r['J']<=bound and r['dir']<=(1+eps**2)*A and abs(r['chi']-chi)<1e-6; ok&=bool(good)
        print(f"  eps={eps:<6g} J={r['J']:+.5f} (L3)int={r['I3']:+.5f} |diff|={er:.1e} <= {r['main']:.4f} <= {bound:.2f}; zeros of Dv contribute {r['sing']:+.4f}; int|Dv|^2/|D|={r['dir']/A:.3f}; chi(GB)={r['chi']:+.6f}; min|d_n v| on d_1V={r['mt']['d1'][0]:.5f}"+(f"; max|d_n v| on d_2V={r['mt']['d2'][1]:.0e}" if R3 else '')+f"; K in [{r['K'][0]:.0f},{r['K'][1]:.0f}] {'ok' if good else 'FAIL'} ({time.time()-t0:.0f}s)",flush=True)
if __name__=='__main__':
    which=sys.argv[1:] or ['A','B','C','D']; E=(1.,.3,.1,.03,.01)
    if 'A' in which: run('A flat torus, 2 holes',.2,.2,None,0,0.,E,9)
    if 'B' in which: run('B curved torus, 2 holes',.15,.25,None,3,.5,E,9)
    if 'C' in which: run('C flat torus, d_1V, Gamma, two d_2V holes',.15,.2,.2,0,0.,E,8)
    if 'D' in which: run('D curved torus, d_1V, Gamma, two d_2V holes',.12,.2,.17,11,.6,E,8)
    print('ALL OK' if ok else 'SOME FAILED'); sys.exit(0 if ok else 1)
