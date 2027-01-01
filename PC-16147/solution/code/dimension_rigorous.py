"""Rigorous two-sided bounds for the Hausdorff and box dimension of the forward-trapped set in a cross section, in ball arithmetic (Arb, python-flint).
Theorem used (solution.md 2.2). Let W run over the admissible words (y_-m,...,y_{b+q}) of spheres and let G_W be the expansion of a dispersing wave front over the
b flights y_0 -> ... -> y_b along ANY ray with this itinerary and ANY dispersing incoming front. With
   hi(W) >= sup 1/sigma_2(G_W),      lo(W) <= inf 1/sigma_1(G_W)        (sigma_1>=sigma_2: expansion factors)
and the nonnegative matrices M_hi(s), M_lo(s) with entries hi(W)^s, lo(W)^s between the first and the last sub-word of length m+q+1:
   spectral radius of M_hi(s) < 1  =>  box dimension <= s ;      spectral radius of M_lo(s) > 1  =>  Hausdorff dimension >= s.
Enclosures: every reflection point of every ray with the itinerary is confined by iterating the law of reflection
   y_j - c_j  parallel to  (y_{j-1}-y_j)/|.| + (y_{j+1}-y_j)/|.|
on balls, starting from the whole unit spheres; front curvature operators B by B- = (1-(1+tau B+)^{-1})/tau, B+ = rho B- rho + 2 cos(phi) P^T P,
starting from 0 <= B- <= 1/tau. Spectral radii by the Collatz-Wielandt quotients of an approximate eigenvector.
usage: dimension_rigorous.py d m b q [processes]"""
import sys, itertools, time, numpy as np, multiprocessing as mp
from flint import arb, arb_mat, ctx
ctx.prec=80
def I3(): return arb_mat(3,3,[1,0,0,0,1,0,0,0,1])
def centers(d):
    s=arb(d)/(2*arb(2).sqrt()); return [[s*x for x in v] for v in ((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1))]
dot=lambda a,b:a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
sub=lambda a,b:[x-y for x,y in zip(a,b)]
add=lambda a,b:[x+y for x,y in zip(a,b)]
def unit(v):
    n=dot(v,v).sqrt(); return [x/n for x in v],n
def turn(r,n):
    """if |v-v0|<=r<|v0|=n then |v/|v|-v0/|v0|| <= 2 sin(asin(r/n)/2)"""
    x=r/n
    if not x<1: raise RuntimeError("enclosure too wide")
    return ((x.asin()/2).sin()*2)
def points(w,c,sweeps=80):
    """centres Y_j and radii r_j with |y_j-Y_j|<=r_j for the reflection points of EVERY ray with itinerary w"""
    n=len(w); one=arb(1); Y=[list(c[i]) for i in w]; r=[one]*n                 # start: y_j on the unit sphere around c_j
    def step(j):
        a=sub(Y[j-1],Y[j]); b=sub(Y[j+1],Y[j]); a,na=unit(a); b,nb=unit(b); q=turn(r[j-1]+r[j],na)+turn(r[j+1]+r[j],nb); m,ns=unit(add(a,b)); return add(c[w[j]],m),turn(q,ns)
    for it in range(sweeps):
        old=[float(x.mid()) for x in r]
        for j in (range(1,n-1) if it%2==0 else range(n-2,0,-1)):
            y,q=step(j); q=q+arb(y[0].rad())+arb(y[1].rad())+arb(y[2].rad()); q=arb(q.mid())+arb(q.rad())      # exact centre; its rounding error goes into the radius
            if q<r[j]: Y[j]=[arb(x.mid()) for x in y]; r[j]=q                 # both enclosures are valid; keep the smaller one
        if it>3 and all(float(x.mid())>0.9995*o for x,o in zip(r,old)): break
    return Y,r
def outer(a,b): return arb_mat(3,3,[x*y for x in a for y in b])
def frob(M):
    t=arb(0)
    for x in M.entries(): t+=x*x
    return t.sqrt()
hi_=lambda x:arb(x.mid())+arb(x.rad())                              # upper end of a ball
def expansion(w,c,m,b,d):
    """centre G (3x3) and radius g (operator norm) of the expansion over the flights y_0->..->y_b (y_0 has index m>=2 in w); on the ray direction it is an isometry.
    Every matrix is carried as (centre, bound of the operator norm of the deviation)."""
    Y,r=points(w,c); n=len(w); U=[];T=[];mu=[];dt=[]
    for j in range(n-1): u,t=unit(sub(Y[j+1],Y[j])); U.append(u); T.append(t); dt.append(r[j]+r[j+1]); mu.append(turn(r[j]+r[j+1],t))           # |u-U|<=mu, |tau-T|<=dt
    I=I3(); lam=arb(8)
    # first reflection (index 1): any incoming front B->=0, curvature term >= 2cos(phi)  =>  0<=E^-1<=eps on the plane orthogonal to the ray, eps=1/(1+2 tau cos(phi)); B-=(1-E^-1)/tau
    al=(arb(2)/d).asin(); half=al if w[0]==w[2] else al+arb.pi()/6; eps=1/(1+2*(T[1]-dt[1])*half.cos()); h=eps/2
    Bm=(I-outer(U[1],U[1]))*((1-h)/T[1]); bm=h/(T[1]-dt[1])+(2*mu[1]+mu[1]**2)/T[1]+dt[1]/(T[1]*(T[1]-dt[1])); G=None; g=arb(0)
    for j in range(2,m+b):                                         # reflection at y_j, then flight j -> j+1
        nn,nl=unit(sub(Y[j],c[w[j]])); nu=r[j]+abs(nl-1); u=U[j]; m_=mu[j]; co=dot(u,nn); p=[x-co*y for x,y in zip(nn,u)]; sn=hi_(dot(p,p)).sqrt()     # sn: upper bound (dot(p,p) may contain 0)
        # curvature term K(u,n)=2 cos I+2 p p^T/cos on u-orthogonal vectors, p=n-(n.u)u. K(u,n)=R K(U,n')R^T with a rotation |R-1|<=mu, |n'-N|<=nu+mu
        v=nu+m_; K=(I-outer(u,u))*(2*co)+outer(p,p)*(2/co); dc=sn*v+v*v; cm=co-dc
        if not cm>0: raise RuntimeError("grazing ray in the enclosure")
        dK=2*dc+2*((2*sn*v+v*v)/cm+sn*sn*dc/(co*cm)); nK=frob(K); dK=dK+(2*m_+m_*m_)*(nK+dK)
        rho=I-outer(nn,nn)*2; dr=4*nu+2*nu*nu; nB=frob(Bm); Bp=rho*Bm*rho+K; bp=bm+(2*dr+dr*dr)*(nB+bm)+dK                                       # reflection of the front (|rho|=1)
        tau=T[j]; D=dt[j]; nBp=frob(Bp); E=I+Bp*tau; e=(tau+D)*bp+D*nBp
        if j>=m:
            if G is None: G,g=E,e
            else: H=rho*G; gh=g+dr*(frob(G)+g); G2=E*H; g=frob(E)*gh+e*(frob(H)+gh); G=G2
        if j<m+b-1:                                                # E_l = E+(lam-1)u u^T has the inverse E^-1 on the plane and 1/lam on the ray direction; B-=(1-(1-1/lam)u u^T-E_l^-1)/tau
            uu=outer(u,u); du=2*m_+m_*m_; El=E+uu*(lam-1); el=e+(lam-1)*du; Ei=El.inv(); q=frob(Ei); z=q*q*el/(1-q*el)
            if not q*el<1: raise RuntimeError("enclosure too wide")
            Bm=(I-uu*(1-1/lam)-Ei)*(1/tau); bm=((1-1/lam)*du+z)/(tau-D)+frob(Bm)*D/(tau-D)
    return G,g
def bounds(w,c,m,b,d):
    G,g=expansion(w,c,m,b,d); mid=np.array([[float(G[i,k].mid()) for k in range(3)] for i in range(3)]); s=np.linalg.svd(mid,compute_uv=False); e=float(hi_(g).mid())*(1+1e-9)+1e-10*s[0]
    if not max(float(x.rad()) for x in G.entries())<1e-12*s[0]: raise RuntimeError("rounding radii of the centre matrix too large")
    if not s[1]-e>0: raise RuntimeError("enclosure too wide")
    return 1/(s[1]-e),1/(s[0]+e)                                   # hi >= 1/sigma_2, lo <= 1/sigma_1 (Weyl); the last term covers the radii of the centre matrix and the rounding of the SVD
def canon(w):
    """representative under permutations of the spheres"""
    p={}; return tuple(p.setdefault(x,len(p)) for x in w)
def words(n):
    out=[(0,)]
    for _ in range(n-1): out=[v+(t,) for v in out for t in range(4) if t!=v[-1]]
    return sorted(set(canon(v) for v in out))
_g={}
def job(w): return w,bounds(w,_g['c'],_g['m'],_g['b'],_g['d'])
def init(d,m,b): _g.update(c=centers(d),m=m,b=b,d=d)
def radius(E,s,n):
    """Collatz-Wielandt bounds (lower, upper) of the spectral radius of M_ij = sum mult*a^s, E = (rows, cols, a, mult)"""
    r,cc,a,mu=E; v=np.ones(n); p=mu*a**s
    for _ in range(400):
        u=np.bincount(r,p*v[cc],n); u/=u.max()
        if np.abs(u-v).max()<1e-13: v=u; break
        v=u
    q=np.bincount(r,p*v[cc],n)/v; return q.min()*(1-1e-11),q.max()*(1+1e-11)          # rounding of sums of positive terms
if __name__=='__main__':
    d,m,b,q=[int(x) for x in sys.argv[1:5]]; npr=int(sys.argv[5]) if len(sys.argv)>5 else 1; t=time.time(); L=m+q+1; W=words(m+b+q+1); S=words(L); ix={v:i for i,v in enumerate(S)}
    with mp.Pool(npr,initializer=init,initargs=(d,m,b)) as p: R=p.map(job,W,chunksize=16)
    A=dict(R)
    # transitions: from the state S (first L symbols of W) to the state of the last L symbols. Words are taken modulo permutations of the spheres; a class [W] stands for
    # |Stab(S)|/|Stab(W)| words that extend the same S (|Stab|=(4-number of different symbols)!). The quotient has the spectral radius of the full matrix (invariant Perron vector).
    fac=lambda v:{1:6,2:2,3:1,4:1}[len(set(v))]
    r=np.array([ix[canon(w[:L])] for w in W]); cc=np.array([ix[canon(w[-L:])] for w in W]); hi=np.array([A[w][0] for w in W]); lo=np.array([A[w][1] for w in W]); mult=np.array([fac(w[:L])//fac(w) for w in W])
    assert np.all(np.bincount(r,mult,len(S))==3**b), "every state must have 3^b successors"
    rel=(hi/lo-1).max(); print(f"d/R={d}, m={m}, b={b}, q={q}: {len(W)} words, {len(S)} states; largest hi/lo - 1 = {rel:.3f}; {time.time()-t:.0f}s",flush=True)
    def solve(a,which):
        l,h=0.1,1.5
        for _ in range(60):
            s=(l+h)/2; x=radius((r,cc,a,mult),s,len(S)); up=(x[1]<1) if which=='hi' else not (x[0]>1)
            if up: h=s
            else: l=s
        return h if which=='hi' else l
    sh,sl=solve(hi,'hi'),solve(lo,'lo'); print(f"   {np.floor(sl*1e5)/1e5:.5f} <= Hausdorff dimension <= box dimension <= {np.ceil(sh*1e5)/1e5:.5f}     check: spectral radius of M_lo at the lower value >= {radius((r,cc,lo,mult),sl,len(S))[0]:.9f}, of M_hi at the upper value <= {radius((r,cc,hi,mult),sh,len(S))[1]:.9f}",flush=True)
