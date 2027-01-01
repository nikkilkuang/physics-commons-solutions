"""As l5_adversarial.py, but with the constraint 0 <= phi <= 1 of Lemma 4.5 enforced, and including surfaces on which the quadratic form J is INDEFINITE
(there the unconstrained infimum is -infinity and l5 / the author's 'fem' test say nothing).  R_c = (upper bound for min over 0<=phi<=1 of J) * rho^2/|V| is maximised.
The upper bound is the value of a feasible phi: start xi(D) with the sharp radial profile  int_0^xi sqrt(x/(1-x)) dx = (pi/2)(1-D/rho), then bound-constrained descent."""
import os,sys,time
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ[k]='1'
sys.path.insert(0,'reviews/local_checks_lemma')
import numpy as np
from scipy.sparse.csgraph import dijkstra
from scipy.optimize import minimize
from l5_adversarial import Mesh,field
xg=np.sin(np.linspace(0,np.pi/2,400))**2; Ig=np.arcsin(np.sqrt(xg))-np.sqrt(xg*(1-xg))            # int_0^x sqrt(y/(1-y)) dy = asin(sqrt x) - sqrt(x(1-x)), = pi/2 at x=1
prof=lambda r:np.interp((np.pi/2)*(1-np.clip(r,0,1)),Ig,xg)
def Rc(m,u,d1,fr,full=False):
    b=m.build(u)
    if b is None: return None
    M,ar,k,D=b; d=dijkstra(D,directed=False,indices=np.nonzero(d1)[0],min_only=True); rho=fr*d.max(); on=d<rho; f=on&~d1; n=f.sum()
    if n<8: return None
    area=ar[(on[m.T]).any(1)].sum(); sc=rho**2/area; ph=np.where(d1,1.0,0.0); best=None
    for start in (prof(d/rho),np.cos(np.pi*np.minimum(d/rho,1)/2)):
        ph0=np.where(d1,1.0,np.where(on,start,0.0)); J=ph0@(M@ph0)*sc
        if best is None or J<best[0]: best=(J,ph0)
    J0=best[0]; Mf=M[f][:,f].tocsr(); g0=np.asarray(M[f][:,d1].sum(1)).ravel(); c0=np.ones(d1.sum())@(M[d1][:,d1]@np.ones(d1.sum()))
    fg=lambda x:(lambda y:((x@y+2*(g0@x)+c0)*sc,2*(y+g0)*sc))(Mf@x)
    r=minimize(fg,best[1][f],jac=True,method='L-BFGS-B',bounds=[(0,1)]*n,options=dict(maxiter=60,maxfun=80)); val=min(r.fun,J0)
    if full:
        try: np.linalg.cholesky(Mf.toarray()); de='definite'
        except np.linalg.LinAlgError: de='INDEFINITE'
        return val,J0,rho,area,de,(r.x>1-1e-9).sum(),n
    return val
def search(m,d1,nb,seed,nmax):
    rng=np.random.default_rng(seed); best=-1e9; bx=None; nev=0; rest=0      # deterministic budget: number of evaluations
    while nev<nmax:
        x=np.stack([rng.normal(0,1.5,nb),rng.random(nb),rng.random(nb),rng.random(nb)],1).ravel(); fr=rng.uniform(.4,.99); sg=.25; cur=None; stall=0; rest+=1
        while stall<60 and nev<nmax:
            y=x+sg*rng.normal(size=x.size)*(rng.random(x.size)<.4); g=np.clip(fr+.1*sg*rng.normal(),.25,.9999) if cur is not None else fr
            r=Rc(m,field(m,y,nb),d1,g); nev+=1
            if r is not None and (cur is None or r>cur): cur,x,fr=r,y,g; sg=min(sg*1.3,.6); stall=0
            else: sg=max(sg*.92,.02); stall+=1
        if cur is not None and cur>best: best,bx=cur,(x.copy(),fr)
    return best,Rc(m,field(m,bx[0],nb),d1,bx[1],True),nev,rest
if __name__=='__main__':
    which=int(sys.argv[1]); NMAX=1500; ok=True
    row=lambda m,j:m.row==j
    def around(m,box): i,j,a,b=box; di=(m.col-i+1)%m.nx; return (di<=a+1)&(m.row>=j-1)&(m.row<=j+b)&m.bd
    cases=[]
    m=Mesh(16,22); cases.append(('cylinder',m,row(m,0)))
    H=[(1,4,2,2),(8,4,2,2),(4,10,2,2),(12,11,2,2),(2,16,2,2),(9,16,2,2)]; m=Mesh(16,22,H); cases.append(('cylinder with 6 holes in d_2V',m,row(m,0)))
    m=Mesh(16,14,cap=True); cases.append(('disc (closed by a cone vertex)',m,row(m,0)))
    H=[(6,8,3,3)]; m=Mesh(18,20,H,pery=True); cases.append(('torus with one hole = d_1V',m,around(m,H[0])))
    H=[(3,8,2,2),(11,9,3,3)]; m=Mesh(18,20,H,pery=True); cases.append(('torus with two holes, d_1V and d_2V',m,around(m,H[0])))
    H=[(6,8,3,3)]; m=Mesh(18,20,H); cases.append(('cylinder: hole = d_1V, both ends d_2V',m,around(m,H[0])))
    H=[(3,8,2,2),(11,9,3,3)]; m=Mesh(18,20,H,pery=True); cases.append(('torus with two holes, both in d_1V',m,around(m,H[0])|around(m,H[1])))
    H=[(3,6,2,3),(10,9,3,2)]; m=Mesh(16,22,H); cases.append(('cylinder with 2 holes in d_2V',m,row(m,0)))
    # (i) optimisation of R_c; (ii) plain random sampling, statistics of definite / indefinite forms
    for c,(nm,m,d1) in enumerate(cases):
        if c%4!=which: continue
        for nb in (3,8):
            best,v,nev,rest=search(m,d1,nb,7*c+nb,NMAX); ok&=best<8
            print(f'{nm:40s} {nb} bumps: max R_c = {best:.4f} (<=8)  (distance profile alone: {v[1]:.4f}; form {v[4]}; {v[5]} of {v[6]} nodes at the bound phi=1; {nev} surfaces, {rest} restarts)',flush=True)
        rng=np.random.default_rng(99+c); w=-9; ni=nt=0; wi=-9
        for _ in range(120):
            nb=rng.integers(2,12); x=np.stack([rng.normal(0,rng.choice([1.,2.,3.]),nb),rng.random(nb),rng.random(nb),rng.random(nb)],1).ravel(); r=Rc(m,field(m,x,nb),d1,rng.uniform(.3,.99),True)
            if r is None: continue
            nt+=1; w=max(w,r[0])
            if r[4]!='definite': ni+=1; wi=max(wi,r[0])
        ok&=w<8; print(f'{"":40s} random sample: {nt} surfaces, {ni} indefinite; largest R_c {w:.4f}, among the indefinite ones {wi:.4f}',flush=True)
    print('NO VIOLATION' if ok else 'VIOLATION FOUND'); sys.exit(0 if ok else 1)
