"""Discrete test of the lower bound in (4b) and of the structure claims in (4c), on cell complexes with random face weights and random topology
(handles glued with or without reflection).  Nodes = cells of X_sigma, N = N_sigma (one node), oo = the end.  Faces = weighted edges.
Sets <-> sets of nodes; a face is in the boundary iff exactly one side is in the set; trace of f on the S-face of cell x is f(x).
Test 1: for (near-)minimal E', minimizers Omega of F_eta (min cut) and ARBITRARY splittings Gamma^b = D^b u C, C subset of W, D^b = D + D^#:
        min_f P_{1,1}(f) >= A_sigma - |Gamma^#|.
Test 2: LP minimizers of P_{lambda,mu} are integral; level sets {f>=k}, k>=1 / {f<k}, k<=0: no S-cell carries both types; g is concave, nondecreasing.
"""
import numpy as np, itertools
from scipy.optimize import linprog
from scipy.sparse import lil_matrix, csr_matrix
from scipy.sparse.csgraph import maximum_flow, breadth_first_order
rng=np.random.default_rng(1)
def complex_(n,nz,handles,flat=False):
    idx={c:i for i,c in enumerate(itertools.product(range(n),range(n),range(nz)))}
    N=len(idx); oo=N+1; faces=[]           # (a,b,w): a,b node numbers; N = N_sigma
    w=lambda: 1.0 if flat else float(rng.integers(1,60))
    removed=set(); glue=[]
    for (c1,c2,refl) in handles:
        removed|={c1,c2}
        for d in itertools.product((-1,0,1),repeat=3):
            if sum(map(abs,d))!=1: continue
            e=(-d[0],d[1],d[2]) if refl else (-d[0],-d[1],d[2]) if False else (-d[0],d[1],d[2])
            if not refl: e=(-d[0],-d[1],d[2])          # rotation about the z axis by pi; with refl: a reflection
            glue.append((tuple(np.add(c1,d)),tuple(np.add(c2,e))))
    for c,i in idx.items():
        if c in removed: continue
        for d in ((1,0,0),(0,1,0),(0,0,1)):
            c2=tuple(np.add(c,d))
            if c2 in idx and c2 not in removed: faces.append((i,idx[c2],w()))
        if c[2]==0: faces.append((N,i,w()))
        if c[2]==nz-1 or c[0] in (0,n-1) or c[1] in (0,n-1): faces.append((i,oo,w()*0.6))
    for a,b in glue:
        if a in idx and b in idx and a not in removed and b not in removed: faces.append((idx[a],idx[b],w()*0.3))
    return N,oo,faces,{idx[c] for c in removed},{idx[c]:c for c in idx}
def mincut(nn,s,t,cap):
    M=csr_matrix((np.array([c for *_,c in cap]+[c for *_,c in cap]),(np.array([a for a,b,c in cap]+[b for a,b,c in cap]),np.array([b for a,b,c in cap]+[a for a,b,c in cap]))),shape=(nn,nn),dtype=np.int64)
    r=maximum_flow(M.astype(np.int32),s,t); res=(M-r.flow); res.data[res.data<0]=0; res.eliminate_zeros()
    o=breadth_first_order(csr_matrix(res),s,return_predecessors=False); return r.flow_value,set(o.tolist())
def lp(N,faces,Sf,c0,lam,mu,nodes):
    """min sum w|c0+df| over interior faces + lam f^+ + mu f^- on S-faces. faces: (a,b,w), df = f(b)-f(a)"""
    pos={v:i for i,v in enumerate(nodes)}; nv=len(nodes); nf=len(faces); ns=len(Sf)
    n=nv+nf+2*ns; c=np.zeros(n); A=lil_matrix((2*nf,n)); b=np.zeros(2*nf); Ae=lil_matrix((ns,n)); be=np.zeros(ns)
    for j,(a,q,w) in enumerate(faces):
        c[nv+j]=w
        for r,sg in ((2*j,1),(2*j+1,-1)):
            if q in pos: A[r,pos[q]]+=sg
            if a in pos: A[r,pos[a]]-=sg
            A[r,nv+j]=-1; b[r]=-sg*c0[j]
    for j,(x,w) in enumerate(Sf):
        c[nv+nf+j]=lam*w; c[nv+nf+ns+j]=mu*w; Ae[j,pos[x]]=1; Ae[j,nv+nf+j]=-1; Ae[j,nv+nf+ns+j]=1
    r=linprog(c,A_ub=A.tocsr(),b_ub=b,A_eq=Ae.tocsr(),b_eq=be,bounds=[(None,None)]*nv+[(0,None)]*(n-nv),method='highs-ds')
    return r.fun,{v:r.x[pos[v]] for v in nodes}
bad=0; tests=0; integral=0; both=0; ncv=0; types=[0,0]; slack=[]
for trial in range(60):
    n,nz=6,4
    H=[]
    if trial%3: H=[((1,1,1),(4,4,1),trial%3==2)]
    N,oo,faces,rem,_=complex_(n,nz,H)
    cap=[(a,b,int(round(10*w))) for a,b,w in faces]; faces=[(a,b,c/10) for a,b,c in cap]
    A,_=mincut(oo+1,N,oo,cap); A/=10
    # E' must contain every cell next to S_sigma (in the paper dist(S_sigma,T') >= sigma/2): minimal cut among such sets
    _,E=mincut(oo+1,N,oo,[(a,b,c if N not in (a,b) else 10**6) for a,b,c in cap])
    if rng.random()<0.5:                                  # a near-minimal E' : add a few cells
        E=set(E)|set(int(v) for v in rng.integers(0,N,3) if int(v) not in rem)
    bd=lambda G:[(a,b,w) for a,b,w in faces if (a in G)!=(b in G)]
    ar=lambda L:sum(w for *_,w in L)
    Y=E-{N}; nodes=[v for v in range(N) if v not in rem]
    if not Y: continue
    assert all((b if a==N else a) in Y for a,b,_ in faces if N in (a,b))      # T' and S_sigma have no common face
    # Omega: minimizer of F_eta by a cut: cost |W| - t/2 + (1/2-eta) s, eta random; realised as min cut on Y with terminal weights
    eta=rng.uniform(0,0.4); s_=oo+2; t_=oo+3; c2=[]
    for a,b,w in faces:
        if a in Y and b in Y: c2.append((a,b,int(round(1000*w))))
        elif N in (a,b): x=b if a==N else a; (x in Y) and c2.append((x,t_,int(round(1000*w*(0.5-eta)))))
        elif (a in Y)!=(b in Y): x=a if a in Y else b; c2.append((s_,x,int(round(1000*w*0.5))))
    _,O=mincut(oo+4,s_,t_,c2); Om=O&Y
    if rng.random()<0.4: Om={v for v in Y if rng.random()<0.5}
    W=[f for f in faces if N not in f[:2] and f[0] in Y and f[1] in Y and (f[0] in Om)!=(f[1] in Om)]
    Sall=[(b if a==N else a,w) for a,b,w in faces if N in (a,b)]
    D={x for x,_ in Sall if x in Om}
    C=[f for f in W if rng.random()<rng.choice([0.5,0.9,1.0])]; Cs=set((a,b) for a,b,_ in C)
    Dsh={x for x,_ in Sall if rng.random()<rng.choice([0.0,0.1,0.5])}; Db=D^Dsh
    F0={x for x in nodes if rng.random()<0.3 and x not in dict(Sall)}|Db      # any F_0 with trace 1_{D^b}
    inter=[f for f in faces if N not in f[:2]]                               # interior faces (incl. those to oo: f(oo)=0)
    chi=lambda G,x:1 if x in G else 0
    sgn=[rng.choice([-1,1]) if (a,b) in Cs else 0 for a,b,_ in inter]          # arbitrary co-orientation of the caps
    c0=[s-(chi(F0,b)-chi(F0,a)) for s,(a,b,_) in zip(sgn,inter)]              # Gamma_0 with co-orientation: N[C] = Gamma_0 + dF_0
    v,f=lp(N,inter,Sall,c0,1.0,1.0,nodes)
    Tp=ar(bd(E)); t=sum(w for a,b,w in bd(E) if (a in Om or b in Om) and N not in (a,b)); 
    Gsh=(sum(w for a,b,w in bd(E) if not((a in Om)or(b in Om)) and N not in (a,b)))+ar([g for g in W if (g[0],g[1]) not in Cs])+sum(w for x,w in Sall if x in Dsh)
    tests+=1; slack.append(v-(A-Gsh))
    if v<A-Gsh-1e-6: bad+=1; print('VIOLATION',trial,v,A-Gsh)
    # Test 2
    vals=[]
    for lam in (0.5,0.7,0.85,0.97):
        g,f=lp(N,inter,Sall,c0,lam,0.985,nodes); vals.append(g)
        fr=np.array([f[x] for x in nodes]); integral+=np.max(np.abs(fr-np.round(fr)))<1e-7
        tr=np.array([round(f[x]) for x,_ in Sall]); types[0]+=int((tr>0).any()); types[1]+=int((tr<0).any())
    d=np.diff(vals)/np.diff([0.5,0.7,0.85,0.97]); ncv+=int(np.all(d>=-1e-6) and np.all(np.diff(d)<=1e-5))
print(f'tests {tests}, violations of the lower bound {bad}; min slack {min(slack):.4f}, #(slack<1e-6) = {sum(abs(np.array(slack))<1e-6)}')
print(f'LP minimizers integral: {integral}/{4*tests};  g concave and nondecreasing in lambda: {ncv}/{tests};  minimizers with f^+<>0 on S: {types[0]}, with f^-<>0 on S: {types[1]}')
