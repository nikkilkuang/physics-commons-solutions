"""Adversarial search for a counterexample to the STATEMENT of Lemma 4.5 (referee script).
Polyhedral surfaces: triangulation with edge lengths exp((u_i+u_j)/2); curvature = angle defects (exact), area exact, J exact for piecewise linear phi:
   J(phi) = int |D phi|^2 + sum_int (2 pi - theta_v) phi_v^2 + sum_bdry (pi - theta_v) phi_v^2 .
R = min_phi J * rho^2 / |V|, phi = 1 on d_1V, phi = 0 on {D >= rho}, D = graph distance (edges and unfolded diagonals) >= true distance d.  All simplifications increase R
(PL class smaller, support condition stricter, only the area of triangles that meet {D<rho} is counted), so R <= 8 confirms the lemma, R > 8 would need a closer look.
The parameters (bumps of u, holes, rho) are optimised by an evolution strategy that maximises R."""
import os,sys,time
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ[k]='1'
import numpy as np, scipy.linalg as sl, scipy.sparse as sps
from scipy.sparse.csgraph import dijkstra
class Mesh:
    def __init__(s,nx,ny,holes=(),pery=False,cap=False):
        """nx around (periodic), ny rows; holes: list of (i,j,a,b) vertex blocks removed; cap: last row coned to one vertex"""
        id_=np.arange(nx*ny).reshape(nx,ny); s.nx,s.ny,s.pery=nx,ny,pery; dead=np.zeros(nx*ny,bool)
        for (i,j,a,b) in holes: dead[id_[np.ix_((i+np.arange(a))%nx,(j+np.arange(b))%ny)]]=True
        T=[]
        for i in range(nx):
            for j in range(ny if pery else ny-1):
                a,b,c,d=id_[i,j],id_[(i+1)%nx,j],id_[(i+1)%nx,(j+1)%ny],id_[i,(j+1)%ny]
                T+=[(a,b,d),(b,c,d)]                      # equilateral pattern after shearing rows by 1/2
        T=np.array(T); T=T[~dead[T].any(1)]
        if cap: apex=nx*ny; T=np.r_[T,[(id_[i,ny-1],id_[(i+1)%nx,ny-1],apex) for i in range(nx)]]
        s.used,inv=np.unique(T,return_inverse=True); s.T=inv.reshape(-1,3); s.n=len(s.used)
        ii,jj=s.used//ny,s.used%ny; s.xy=np.stack([ii+.5*jj,jj*np.sqrt(3)/2],1)
        if cap: s.xy[-1]=[0,ny*np.sqrt(3)/2]
        E={}
        for t,(a,b,c) in enumerate(s.T):
            for p,q,r in ((a,b,c),(b,c,a),(c,a,b)): E.setdefault((min(p,q),max(p,q)),[]).append(r)
        s.E=np.array(list(E)); s.bd=np.zeros(s.n,bool)
        for (p,q),r in E.items():
            if len(r)==1: s.bd[p]=s.bd[q]=True
        # each boundary vertex must have exactly 2 boundary edges (manifold)
        cnt=np.zeros(s.n,int); [cnt.__setitem__(v,cnt[v]+1) for (p,q),r in E.items() if len(r)==1 for v in (p,q)]; s.manifold=set(np.unique(cnt[s.bd]))<= {2}
        s.dia=np.array([(p,q,r[0],r[1]) for (p,q),r in E.items() if len(r)==2]); s.row=jj; s.col=ii
        s.chi=s.n-len(s.E)+len(s.T)
    def build(s,u):
        L=lambda a,b:np.exp((u[a]+u[b])/2); a,b,c=s.T.T; la,lb,lc=L(b,c),L(c,a),L(a,b)
        if np.any(la+lb<=lc*1.02) or np.any(lb+lc<=la*1.02) or np.any(lc+la<=lb*1.02): return None
        sp=(la+lb+lc)/2; ar=np.sqrt(sp*(sp-la)*(sp-lb)*(sp-lc)); an=lambda o,p,q:np.arccos(np.clip((p*p+q*q-o*o)/(2*p*q),-1,1)); A,B,C=an(la,lb,lc),an(lb,lc,la),an(lc,la,lb)
        th=np.zeros(s.n); [np.add.at(th,v,w) for v,w in ((a,A),(b,B),(c,C))]; k=np.where(s.bd,np.pi,2*np.pi)-th
        I=[];J=[];W=[]
        for p,q,ang in ((b,c,A),(c,a,B),(a,b,C)): I.append(p);J.append(q);W.append(.5/np.tan(ang))
        I,J,W=map(np.concatenate,(I,J,W)); M=sps.coo_matrix((-W,(I,J)),shape=(s.n,s.n)); M=(M+M.T).tocsr(); M=M+sps.diags(-np.asarray(M.sum(1)).ravel()+k)
        # distances: edges + unfolded diagonals
        p,q,r,t=s.dia.T; l=L(p,q); x=lambda o:(l*l+L(p,o)**2-L(q,o)**2)/(2*l); xr,xt=x(r),x(t); yr,yt=np.sqrt(np.maximum(L(p,r)**2-xr**2,0)),np.sqrt(np.maximum(L(p,t)**2-xt**2,0)); xc=xr+(xt-xr)*yr/(yr+yt); g=(xc>0)&(xc<l)
        D=sps.coo_matrix((np.r_[L(*s.E.T),np.hypot(xr-xt,yr+yt)[g]],(np.r_[s.E[:,0],r[g]],np.r_[s.E[:,1],t[g]])),shape=(s.n,s.n)).tocsr()
        return M,ar,k,D
    def R(s,u,d1,fr,full=False):
        b=s.build(u)
        if b is None: return None
        M,ar,k,D=b; d=dijkstra(D,directed=False,indices=np.nonzero(d1)[0],min_only=True); rho=fr*d.max(); on=d<rho; f=on&~d1
        if f.sum()<8: return None
        Mf=M[f][:,f].toarray(); rhs=-np.asarray(M[f][:,d1].sum(1)).ravel()
        try: c=sl.cho_factor(Mf,lower=True,check_finite=False)
        except np.linalg.LinAlgError: return -1e3
        ph=np.zeros(s.n); ph[d1]=1; ph[f]=sl.cho_solve(c,rhs); J=ph@(M@ph); area=ar[(on[s.T]).any(1)].sum(); val=J*rho**2/area
        return (val,J,rho,area,ph.min(),ph.max(),k) if full else val
def field(s,x,nb):
    x=x.reshape(nb,4); u=np.zeros(s.n)
    for a,i,j,w in x:
        dy=s.xy[:,1]-j*s.xy[:,1].max(); dy=dy if not s.pery else dy-np.round(dy/(s.ny*np.sqrt(3)/2))*(s.ny*np.sqrt(3)/2); dx=s.xy[:,0]-i*s.nx; dx=dx-np.round(dx/s.nx)*s.nx; w=1.5+abs(w)*s.nx/2; u+=a*np.exp(-(dx**2+dy**2)/(2*w*w))
    return u
def search(name,mesh,d1,nb,seed,nmax):
    """deterministic: budget = number of evaluations.  Starting points with an indefinite form (value -1e3, unconstrained infimum -infinity) are resampled; their share is reported."""
    rng=np.random.default_rng(seed); best=-1e9; bx=None; nev=0; rest=0; nind=0; nst=0
    assert mesh.manifold,name
    while nev<nmax:
        x=np.stack([rng.normal(0,1.2,nb),rng.random(nb),rng.random(nb),rng.random(nb)],1).ravel(); fr=rng.uniform(.4,.99); cur=mesh.R(field(mesh,x,nb),d1,fr); nev+=1; nst+=1
        if cur is None: continue
        if cur==-1e3: nind+=1; continue
        sg=.25; stall=0; rest+=1
        while stall<120 and nev<nmax:
            y=x+sg*rng.normal(size=x.size)*(rng.random(x.size)<.4); g=np.clip(fr+.1*sg*rng.normal(),.25,.9999)
            r=mesh.R(field(mesh,y,nb),d1,g); nev+=1
            if r is not None and r>cur: cur,x,fr=r,y,g; sg=min(sg*1.3,.6); stall=0
            else: sg=max(sg*.93,.02); stall+=1
        if cur>best: best,bx=cur,(x.copy(),fr)
    v=mesh.R(field(mesh,bx[0],nb),d1,bx[1],True); return name,mesh,best,v,nev,rest,nind,nst
if __name__=='__main__':
    which=int(sys.argv[1]) if len(sys.argv)>1 else -1; NMAX=2500; ok=True
    def row(m,j): return m.row==j
    def around(m,box):                                         # vertices adjacent to a removed block
        i,j,a,b=box; di=(m.col-i+1)%m.nx; return (di<=a+1)&(m.row>=j-1)&(m.row<=j+b)&m.bd
    cases=[]
    m=Mesh(16,22); cases.append(('cylinder, far end is not reached or is d_2V',m,row(m,0)))
    H=[(3,6,2,3),(10,9,3,2)]; m=Mesh(16,22,H); cases.append(('cylinder with 2 holes in d_2V',m,row(m,0)))
    H=[(1,4,2,2),(8,4,2,2),(4,10,2,2),(12,11,2,2),(2,16,2,2),(9,16,2,2)]; m=Mesh(16,22,H); cases.append(('cylinder with 6 holes in d_2V',m,row(m,0)))
    m=Mesh(16,14,cap=True); cases.append(('disc (closed by a cone vertex)',m,row(m,0)))
    H=[(6,8,3,3)]; m=Mesh(18,20,H,pery=True); cases.append(('torus with one hole = d_1V',m,around(m,H[0])))
    H=[(3,8,2,2),(11,9,3,3)]; m=Mesh(18,20,H,pery=True); cases.append(('torus with two holes, both in d_1V',m,around(m,H[0])|around(m,H[1])))
    H=[(3,8,2,2),(11,9,3,3)]; m=Mesh(18,20,H,pery=True); cases.append(('torus with two holes, d_1V and d_2V',m,around(m,H[0])))
    H=[(6,8,3,3)]; m=Mesh(18,20,H,cap=False); cases.append(('cylinder: hole = d_1V, both ends d_2V',m,around(m,H[0])))
    for c,(nm,m,d1) in enumerate(cases):
        if which>=0 and c%4!=which: continue
        for nb in (3,8):
            _,_,best,v,nev,rest,nind,nst=search(nm,m,d1,nb,100*c+nb,NMAX); ok&=best<8; k=v[6]
            print(f'{nm:46s} chi={m.chi:+d} {m.n:4d} vertices, {nb} bumps: max R = {best:.4f} (<=8)  [J={v[1]:.3f}, rho={v[2]:.2f}, area={v[3]:.1f}, phi in [{v[4]:.2f},{v[5]:.2f}], vertex curvature in [{k.min():.2f},{k.max():.2f}]; {nev} surfaces, {rest} ascents; {nind} of {nst} random starts indefinite]',flush=True)
    print('NO VIOLATION' if ok else 'VIOLATION FOUND'); sys.exit(0 if ok else 1)
