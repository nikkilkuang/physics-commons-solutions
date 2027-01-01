"""Lemma 4.5 (c),(d) by direct numerical solution of the variational problem on surfaces with topology (referee script; uses sem.py).
V: torus with holes (genus 1) or annular strip with holes, metric e^{2w} delta with random w.  d_1V, Gamma, d_2V are circles (or Gamma cuts d_2V at corners).
Checks:  GB  : J_V(1) = 2 pi chi ;  (L3): J(phi) computed directly = integral of the non-divergence terms (this contains every boundary term, and all zeros of Dv)
         ;  (L1): int |Dv|^2 <= (1+eps^2)|D| with rho_1 <= distance;  final bound J <= 8|D|/rho_1^2;  min |d_n v_eps| on d_1V as eps -> 0."""
import os,sys
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(k,'1')
sys.path.insert(0,'reviews/local_checks_lemma')
import numpy as np, scipy.sparse as sps
from scipy.sparse.csgraph import dijkstra
from sem import Surf,trigw
ok=True
def dist_grid(S,src,dst,h=1/60):
    """Dijkstra upper bound for the g-distance between unions of holes (or 'sides'), 16-neighbour stencil"""
    nx,ny=int(round(S.nx/h)),int(round(S.ny/h)); I,J=np.meshgrid(np.arange(nx+(not S.perx)),np.arange(ny+(not S.pery)),indexing='ij'); y=J*h; x=I*h+S.shear*y
    w=S.w(x,y)[0]; act=np.ones_like(x,bool); lab={}
    for (i,j),R in S.holes.items():
        cx,cy=i+.5+S.shear*(j+.5),j+.5; dx=x-cx; dy=y-cy
        if S.perx: dx=(dx+S.nx/2)%S.nx-S.nx/2
        if S.pery: dy=(dy+S.ny/2)%S.ny-S.ny/2
        r=np.hypot(dx,dy); act&=r>=R; lab[(i,j)]=(r<R+h*1.5)&(r>=R)
    if not S.perx: lab['sides']=(I==0)|(I==nx)
    id_=np.arange(x.size).reshape(x.shape); r_,c_,l_=[],[],[]
    for a,b in ((1,0),(0,1),(1,1),(1,-1),(2,1),(1,2),(2,-1),(1,-2)):
        I2,J2=I+a,J+b
        if S.perx: I2=I2%nx
        if S.pery: J2=J2%ny
        g=(I2>=0)&(I2<x.shape[0])&(J2>=0)&(J2<x.shape[1]); I2c,J2c=np.where(g,I2,0),np.where(g,J2,0); g&=act&act[I2c,J2c]
        dl=h*np.hypot(a+S.shear*b,b)*(np.exp(w)+np.exp(w[I2c,J2c]))/2; r_.append(id_[g]);c_.append(id_[I2c,J2c][g]);l_.append(dl[g])
    G=sps.csr_matrix((np.concatenate(l_),(np.concatenate(r_),np.concatenate(c_))),shape=(x.size,)*2)
    s=np.any([lab[k] for k in src],0)&act; d=np.any([lab[k] for k in dst],0)&act
    D=dijkstra(G,directed=False,indices=id_[s],min_only=True); return D[id_[d]].min()
def J_and_I3(S,v,eps,rho2,m):
    X,dA0,v0,vx,vy,vxx,vxy,vyy=S.second(v,m); w,wx,wy,wl=S.w(X[:,0],X[:,1]); e2=np.exp(-2*w)
    n2=vx**2+vy**2; T=e2*n2; Tx=e2*(2*(vx*vxx+vy*vxy)-2*wx*n2); Ty=e2*(2*(vx*vxy+vy*vyy)-2*wy*n2)      # T = t^2
    a=np.pi/(2*rho2); on=v0<rho2; f0=np.cos(a*v0)*on; f1=-a*np.sin(a*v0)*on; ps=f0*f0; ps1=2*f0*f1; ps2=-2*a*a*np.cos(2*a*v0)*on; e=eps**2; om=T/(e+T)
    vT=e2*(vx*Tx+vy*Ty); TT=e2*(Tx**2+Ty**2); Ts=np.maximum(T,1e-300)         # <Dv,DT>, |DT|^2
    gphi2=f1**2*om*T+f0*f1*2*e/(e+T)**2*vT/2*1.0+ps*e*e/(e+T)**3*TT/(4*Ts)    # |D phi|^2   (phi0 phi0' w' <Dv,Dt> = f0 f1 * [2e t/(e+T)^2] * vT/(2t))
    phi2=ps*om; dA=dA0/e2
    J=np.sum(gphi2*dA)-np.sum(wl*phi2*dA0); chi=-np.sum(wl*dA0); kmin,kmax=(-wl*e2).min(),(-wl*e2).max()
    dnt=vT/(2*Ts); gt2=TT/(4*Ts); perp2=np.maximum(gt2-dnt**2,0); wpt=2*e/(e+T)**2      # omega'/t
    mm=1+2*om
    I3=np.sum((om*T*(f1**2-1.5*ps2)-1.5*ps1*wpt*T*dnt-ps*wpt*(dnt**2*(mm-(1-om)/2)+perp2*(1+om)/2))*dA)
    main=np.sum(om*T*(f1**2-1.5*ps2)*dA)+9*e*np.sum(om**2*f1**2*dA)
    mt={}
    for ij in S.holes:
        Xb,ds,vb,vr,vt,er,R=S.bdry(v,ij); wb=S.w(Xb[0],Xb[1]); Tb=np.exp(-2*wb[0])*(vr**2+vt**2); kds=(-1/R-(wb[1]*er[0]+wb[2]*er[1]))*ds; fb=(np.cos(a*vb)*(vb<rho2))**2*Tb/(e+Tb)
        J+=np.sum(kds*fb); chi+=np.sum(kds); mt[ij]=(np.sqrt(Tb).min(),np.sqrt(Tb).max(),np.abs(np.exp(-wb[0])*vr).max(),np.abs(vb).max())
    if not S.pery:                      # boundary lines y=0 and y=ny (straight in the background): k_g ds = d_n w ds0
        for y0,sg in ((0.0,-1.0),(float(S.ny),1.0)):
            from sem import lag,gll
            for el,f in enumerate(S.maps):
                for (r_,s_,name) in ((S.gx,-1.0,'s-'),(S.gx,1.0,'s+'),(-1.0,S.gx,'r-'),(1.0,S.gx,'r+')):
                    rr=r_*np.ones(S.q); ss=s_*np.ones(S.q); P,Pr,Ps=f(rr,ss)
                    if np.abs(P[1]-y0).max()>1e-9: continue
                    V=v[S.con[el]].reshape(S.p+1,S.p+1); g=gll(S.p); Br,Dr=lag(g,rr); Bs,Ds=lag(g,ss)
                    vb=np.einsum('qi,ij,qj->q',Br,V,Bs); va=np.einsum('qi,ij,qj->q',Dr,V,Bs); vc=np.einsum('qi,ij,qj->q',Br,V,Ds); det=Pr[0]*Ps[1]-Pr[1]*Ps[0]
                    vxb=(Ps[1]*va-Pr[1]*vc)/det; vyb=(-Ps[0]*va+Pr[0]*vc)/det; tg=Pr if name[0]=='s' else Ps; ds=np.hypot(*tg)*S.gw; wb=S.w(P[0],P[1])
                    Tb=np.exp(-2*wb[0])*(vxb**2+vyb**2); kds=sg*wb[2]*ds; J+=np.sum(kds*(np.cos(a*vb)*(vb<rho2))**2*Tb/(e+Tb)); chi+=np.sum(kds)
    area=np.sum(dA); dir_=np.sum(T*dA); return dict(J=J,I3=I3,main=main,chi=chi/(2*np.pi),area=area,dir=dir_,mt=mt,K=(kmin,kmax),vmin=v0.min(),vmax=v0.max())
def run(name,nx,ny,holes,d1,gam,seed,amp,epss,p=8,nxi=2,etab=(0,.2,.5,1.),shear=0.0,perx=True,pery=True,m=4,K=2,frac2=1.0,tol=2e-4,w=None):
    global ok
    rng=np.random.default_rng(seed); w=w or trigw(rng,nx,ny,amp,K=K,pery=pery); S=Surf(nx,ny,holes,w,p=p,nxi=nxi,etab=etab,shear=shear,perx=perx,pery=pery); S.holes=holes
    d0=.96*dist_grid(S,d1,gam); rho1=d0
    dn1=np.concatenate([S.nodes_hole(h) for h in d1]); parts=[S.nodes_hole(h) for h in gam if h!='sides']
    if 'sides' in gam: parts.append(np.nonzero((np.abs(S.un[:,0])<1e-9)|(np.abs(S.un[:,0]-nx)<1e-9))[0])
    dn2=np.concatenate(parts); dn=np.r_[dn1,dn2]; dv=np.r_[0*dn1,rho1+0*dn2]
    chi=-len(holes)            # chi(V); for the strip V is the annulus (Gamma is a cut) minus the holes, and Gauss-Bonnet is tested on V
    print(f'{name}: {S.ne} elements, {S.N} unknowns, rho_1 = {rho1:.4f}, chi(V) = {chi}')
    for eps,v in S.solve(dn,dv,[e for e in epss]):
        r=J_and_I3(S,v,eps,frac2*rho1,m); r2=J_and_I3(S,v,eps,frac2*rho1,m+3); er=abs(r2['J']-r2['I3']); scale=1+abs(r2['J'])
        dn_min=min(r2['mt'][h][0] for h in d1); neu=max([r2['mt'][h][2] for h in holes if h not in d1 and h not in gam] or [0])
        A=r2['area']; bound=8*A/(frac2*rho1)**2; good=er<tol*scale and r2['J']<=r2['main']+tol*scale and r2['J']<=bound and r2['dir']<=(1+eps**2)*A and abs(r2['chi']-chi)<1e-6; ok&=bool(good)
        print(f"  eps={eps:<7g} J={r2['J']:+.6f} (L3)int={r2['I3']:+.6f} |diff|={er:.1e} (coarser quad: {abs(r['J']-r['I3']):.1e})  <= {r2['main']:.4f} <= 8|D|/rho^2={bound:.3f}  int|Dv|^2/|D|={r2['dir']/A:.3f}  GB: chi={r2['chi']:+.6f}  min|d_n v| on d_1V={dn_min:.4f}  max|d_n v| on d_2V={neu:.1e}  K in [{r2['K'][0]:.0f},{r2['K'][1]:.0f}]  v in [{r2['vmin']:.3f},{r2['vmax']:.3f}] {'ok' if good else 'FAIL'}")
if __name__=='__main__':
    # zeros of Dv lie at unknown places here, so eps is kept >= 0.3 (see l3b: the difference is a mesh error, it tends to 0); small eps: l3c
    which=sys.argv[1:] or ['a','b','c','d','e']
    E=(1.,.3); f=dict(nxi=3,etab=(0,.15,.35,.65,1.),m=3)
    if 'a' in which: run('a  torus, 2 holes (d_1V, Gamma), interior saddles',2,1,{(0,0):.2,(1,0):.15},[(0,0)],[(1,0)],1,.5,E,tol=1e-3,**f)
    if 'b' in which: run('b  torus, 4 holes (d_1V, Gamma, 2 x d_2V)',2,2,{(0,0):.15,(1,0):.25,(0,1):.2,(1,1):.2},[(0,0)],[(1,1)],2,.45,(1.,.5),tol=1e-3,nxi=4,etab=(0,.15,.35,.65,1.),m=2,p=7)
    if 'c' in which: run('c  torus, 6 holes (2 x d_1V, Gamma, 3 x d_2V)',3,2,{(0,0):.15,(1,0):.25,(2,0):.3,(0,1):.2,(1,1):.2,(2,1):.25},[(0,0),(1,1)],[(2,0)],5,.35,(1.,.5),tol=1e-3,nxi=2,etab=(0,.3,1.),m=3)
    if 'd' in which: run('d  strip cut open: Gamma = 2 segments, 4 corners Gamma/d_2V (right angles), holes d_1V, d_2V',2,1,{(0,0):.2,(1,0):.25},[(0,0)],['sides'],7,.4,E,perx=False,pery=False,tol=1e-3,**f)
    if 'e' in which: run('e  same with sheared Gamma: corner angles 63 and 117 degrees, rho_2 = 0.8 rho_1',2,1,{(0,0):.2,(1,0):.2},[(0,0)],['sides'],9,.4,E,perx=False,pery=False,shear=.5,frac2=.8,tol=1e-2,**f)
    print('ALL OK' if ok else 'SOME FAILED'); sys.exit(0 if ok else 1)
