"""Grand potential on the net of stored paths (singly or doubly spinning rings, Saturns).  Phi is fixed at the first point of a root path and carried along
all paths by the first law.  A path is attached where one of its points lies on a leg of a path that is already known (S, J interpolated by the same
splines as in thermo.integrate); points that lie on two known paths, and crossings of two paths, give closed loops, i.e. a test of the first law."""
from thermo import *
AXC=5e-3                                                                                   # largest conical defect on the axes (stored by the runs made after 21:30 UTC; the older runs that are still used have defects <= 1e-3)
def good(r,kmax=3e-4,xmax=2.): return r['kerr']<kmax and r['xi2']*min(1.,r['S']**(2/3))<xmax and max(r.get('axes',[0.]))<AXC      # xi^2 times (size)^2, size=S^(1/3) for small horizons, so that the cut is scale invariant
START={'L13':dict(kap=1.5,O1=1.18123,O2=0.,S=1.681242,J1=2.539491,J2=0.,kerr=1e-5,xi2=1e-5,anchor=True)}      # common start (not stored as a record) of the paths L13,L11,L09; anchor: only links the path to the net, not counted in the tables
START['L11']=START['L09']=START['L13']
PARENT={'K105j':('K105i',0),'K107h':('K107g',0)}                                            # runs whose own first solution is on no other path: linked by solution number i of the run they were started from
SKIP={}                # number of solutions left out at the start of a path
TRIM={'A102b':.99,'A103':.99,'A105':1.02,'A107':1.02,'A110':1.03,'A115':1.04,'A120':1.02,'A130':.99}      # cold ends that were computed again on a finer grid (runs A102c ... A130c): solutions with smaller kappa are not used
TRIM={t:k for t,k in TRIM.items() if os.path.exists(os.path.join(data,t[:4]+'c.jsonl'))}
def paths(tags,**k):
    out={}
    for t in tags:
        L=([dict(START[t])] if t in START else [])+[r for r in load(t) if r['kap']>TRIM.get(t,0.)]; M=[]
        if t in PARENT:                                                                    # continuation of a stored path: start with its last solution (or with solution number i)
            u,i=PARENT[t] if isinstance(PARENT[t],tuple) else (PARENT[t],-1)
            if os.path.exists(os.path.join(data,u+'.jsonl')): q=load(u)[i]; d=np.abs(P(q)-P(L[0])).max(); L=([dict(q,anchor=True)] if 1e-9<d<.2 else [])+L
        i=SKIP.get(t,0)
        if i<len(L) and not good(L[i],**k): M.append(dict(L[i],anchor=True)); i+=1          # a start solution outside the cut only links the path to the net (it is not counted in the tables)
        while i<len(L) and not good(L[i],**k): i+=1                                      # stop at the first later solution outside the cut
        for r in L[i:]:
            if not good(r,**k): break
            M.append(r)
        if len(M)>('anchor' in M[0] if M else 0): out[t]=M
    return out
_PTS={}
def points(L):
    """array of the coordinates P of a stored path (cached; paths are not changed after loading)"""
    k=id(L)
    if k not in _PTS or _PTS[k][0] is not L or len(_PTS[k][1])!=len(L): _PTS[k]=(L,np.array([P(r) for r in L]))
    return _PTS[k][1]
def locate(L,q,tol=2e-5):
    """index i and flag: q equals point i, or lies between i and i+1 on a leg"""
    X=points(L); d=np.abs(X-P(q)).max(1); i=int(d.argmin())
    if d[i]<1e-7: return i,True
    if len(L)<2: return None
    e=X[1:]-X[:-1]; n=(e*e).sum(1); s=((P(q)-X[:-1])*e).sum(1)/np.where(n>0,n,1.); m=(n>0)&(s>0)&(s<1)&(np.abs(X[:-1]+s[:,None]*e-P(q)).max(1)<tol)
    return (int(m.argmax()),False) if m.any() else None
def value(L,F,q):
    """Phi at q on the known path (L,F)"""
    z=locate(L,q)
    if z is None: return None
    i,ex=z
    if ex: return F[i]
    X,lg=legs(L); a,b=next((a,b) for a,b in lg if a<=i<b); s=np.array([np.linalg.norm(X[k]-X[a]) for k in range(a,b+1)]); Y=np.array([[np.log(r['S']),np.log(r['J1'])] for r in L[a:b+1]]); f=CubicSpline(s,Y,bc_type='not-a-knot' if len(s)>=4 else 'natural')
    y=np.exp(f(np.linalg.norm(P(q)-X[a]))); m=dict(L[i],kap=q['kap'],O1=q['O1'],O2=q['O2'],S=y[0],J1=y[1]); M=L[:i+1]+[m]+L[i+1:]; g=integrate(M,F[0]); return g[i+1]
def net(P,root,Phi0):
    """returns {tag: Phi array} and the list of loop defects (tag, other tag, point, Phi(tag)-Phi(other))"""
    done={root:integrate(P[root],Phi0)}; loops=[]; first,cross={},{}                       # caches: first solution of path t that lies on path u; crossings of t and u
    def common(t,u):
        if (t,u) not in first: first[t,u]=next((i for i,r in enumerate(P[t]) if locate(P[u],r) is not None),None)
        return first[t,u]
    def meet(t,u):
        if (t,u) not in cross: cross[t,u]=crossings(P[t],P[u],True)
        return cross[t,u]
    while True:
        new=None
        for t in P:
            if t in done: continue
            for u in done:
                i=common(t,u)
                if i is not None: new=(t,i,value(P[u],done[u],P[t][i])); break
            if new: break
        if not new:                                                                      # no common point: attach where two legs cross
            for t in P:
                for u in (done if t not in done and len(P[t])>2 else ()):
                    for q in meet(t,u):
                        v=value(P[u],done[u],q); f=integrate(P[t],0.0); w=value(P[t],f,q)
                        if v is not None and w is not None: done[t]=f+v-w; new=True; break
                    if new: break
                if new: break
            if new: continue
            break
        t,i,v=new; f=integrate(P[t],0.0) if len(P[t])>1 else np.zeros(1); done[t]=f+v-f[i]
    for t in done:
        for u in done:
            if u!=t:
                for r,x in zip(P[t],done[t]):
                    v=None if 'anchor' in r else value(P[u],done[u],r)
                    if v is not None and abs(v-x)>1e-12: loops.append((t,u,round(r['kap'],4),round(r['O1'],5),round(r['O2'],3),x-v,(x-v)/x))
    k=sorted(done)
    for i,t in enumerate(k):                                                             # crossings of two legs without a common solution
        for u in k[i+1:]:
            if len(P[t])>2 and len(P[u])>2:
                for q in crossings(P[t],P[u]):
                    v,w=value(P[t],done[t],q),value(P[u],done[u],q)
                    if v is not None and w is not None: loops.append((t,u,round(q['kap'],4),round(q['O1'],5),round(q['O2'],3),w-v,(w-v)/w))
    return done,loops
def crossings(A,B,ends=False):
    """points (kappa,Omega1,Omega2) where a leg of path A crosses a leg of path B in the interior of both (ends=True: end points of the legs count too)"""
    X,la=legs(A); Y,lb=legs(B); out=[]
    for a,b in la:
        for c,d in lb:
            M=np.c_[X[b]-X[a],Y[c]-Y[d]]; v=Y[c]-X[a]; G=M.T@M
            if np.linalg.det(G)<1e-6*G[0,0]*G[1,1]: continue
            s=np.linalg.solve(G,M.T@v)
            e=-1e-6 if ends else 1e-6
            if (s>e).all() and (s<1-e).all() and np.abs(M@s-v).max()<1e-9: q=X[a]+s[0]*(X[b]-X[a]); out.append(dict(kap=float(np.exp(q[0])),O1=float(1+np.exp(q[1])),O2=float(q[2])))
    return out
def seed_ray(L,flat,k=3):
    """Phi at the first point of a path that starts at a small ring (or Saturn).  Along the ray kappa=w Omega: S=s(1+c1 e+c2 e^2)/Omega^3, J1=j(1+d1 e+d2 e^2)/Omega^3, e=1/Omega^2,
    s(w), j(w): exact flat solution (function flat(w) returning s,j for Omega=1); c,d are fitted to the first k points (they depend weakly on w).  Then
    Phi=int_Omega^infinity (S w/2pi+J1) dOmega."""
    e=np.array([1/r['O1']**2 for r in L[:k]]); y=[]
    for r in L[:k]: s,j=flat(r['kap']/r['O1']); y.append((r['S']*r['O1']**3/s-1,r['J1']*r['O1']**3/j-1))
    y=np.array(y); A=np.c_[e,e*e]; c=np.linalg.lstsq(A,y,rcond=None)[0]; r=L[0]; w=r['kap']/r['O1']; s,j=flat(w); E=e[0]
    I=lambda v:E/2+v[0]*E**2/4+v[1]*E**3/6
    return s*w/(2*pi)*I(c[:,0])+j*I(c[:,1]),c
def flat_ring(w):
    from ring_flatcheck import flat
    return flat(w)[1:]
def seed(L): return seed_ray(L,flat_ring)[0]
