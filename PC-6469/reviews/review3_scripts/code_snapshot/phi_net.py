"""Grand potential on the net of stored paths (singly or doubly spinning rings, Saturns).  Phi is fixed at the first point of a root path and carried along
all paths by the first law.  A path is attached where one of its points lies on a leg of a path that is already known (S, J interpolated by the same
splines as in thermo.integrate); points that lie on two known paths give closed loops, i.e. a test of the first law."""
from thermo import *
def good(r,kmax=3e-4,xmax=2.): return r['kerr']<kmax and r['xi2']<xmax
START={'L13':dict(kap=1.5,O1=1.18123,O2=0.,S=1.681242,J1=2.539491,J2=0.,kerr=1e-5,xi2=1e-5)}      # common start (not stored) of the paths L13,L11,L09
START['L11']=START['L09']=START['L13']
PARENT={'N10h':'N10','N15h':'N15','N20h':'N20','N30h':'N30','N200h':'N200','N150h':'N150','N10b':'N10','S27b':'S27','C45b':'C45'}
def paths(tags,**k):
    out={}
    for t in tags:
        L=([dict(START[t])] if t in START else [])+load(t); M=[]
        if t in PARENT and os.path.exists(os.path.join(data,PARENT[t]+'.jsonl')):          # continuation of a stored path: start with the last common solution
            q=load(PARENT[t]); q=q[-1] if len(PARENT[t]) else q; d=np.abs(P(q)-P(L[0])).max(); L=([q] if 1e-9<d<.2 else [])+L
        for r in L:
            if len(M)>1 and not good(r,**k): break
            M.append(r)
        out[t]=M
    return out
def locate(L,q,tol=2e-5):
    """index i and flag: q equals point i, or lies between i and i+1 on a leg"""
    X=np.array([P(r) for r in L]); d=np.abs(X-P(q)).max(1); i=int(d.argmin())
    if d[i]<1e-7: return i,True
    for i in range(len(L)-1):
        e=X[i+1]-X[i]; n=e@e
        if n>0:
            s=(P(q)-X[i])@e/n
            if 0<s<1 and np.abs(X[i]+s*e-P(q)).max()<tol: return i,False
    return None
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
    done={root:integrate(P[root],Phi0)}; loops=[]
    while True:
        new=None
        for t in P:
            if t in done: continue
            for u in done:
                for i,r in enumerate(P[t]):
                    v=value(P[u],done[u],r)
                    if v is not None: new=(t,i,v); break
                if new: break
            if new: break
        if not new: break
        t,i,v=new; f=integrate(P[t],0.0) if len(P[t])>1 else np.zeros(1); done[t]=f+v-f[i]
    for t in done:
        for u in done:
            if u!=t:
                for r,x in zip(P[t],done[t]):
                    v=value(P[u],done[u],r)
                    if v is not None and abs(v-x)>1e-12: loops.append((t,u,round(r['kap'],4),round(r['O1'],5),round(r['O2'],3),x-v,(x-v)/x))
    return done,loops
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
