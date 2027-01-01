"""Function balls: tensor fields on S^3 (components in the left-invariant frame, invariant under the group F up to the signs p, im) = polynomial with explicit double coefficients + error of known sup norm.
Component vectors are Euclidean (Frobenius norm of the tensor = Euclidean norm of the component vector)."""
from grids import *
r2=np.sqrt(2.0); eps=np.zeros((3,3,3))
for a,b,c in ((0,1,2),(1,2,0),(2,0,1)): eps[a,b,c]=1; eps[b,a,c]=-1
B9=np.zeros((9,3,3)); B9[0,2,2]=1; B9[1,0,0]=B9[1,1,1]=1/r2; B9[2,0,0]=1/r2; B9[2,1,1]=-1/r2; B9[3,0,1]=B9[3,1,0]=1/r2; B9[4,0,2]=B9[4,2,0]=1/r2; B9[5,1,2]=B9[5,2,1]=1/r2
for l in range(3): B9[6+l]=eps[:,:,l]/r2
BT=B9[:6]; I3=np.eye(3)
B18=np.zeros((18,3,6))            # V x Sym^2 : products of the typed functions F_V=v0-i v1, F_2=h2-i h3, F_1=h4-i h5
def _s(k,*t):
    for a,m,x in t: B18[k,a,m]=x
for m in range(6): _s(m,(2,m,1))
_s(6,(0,0,1)); _s(7,(1,0,1)); _s(8,(0,1,1)); _s(9,(1,1,1)); h_=1/r2
_s(10,(0,2,h_),(1,3,-h_)); _s(11,(1,2,h_),(0,3,h_)); _s(12,(0,2,h_),(1,3,h_)); _s(13,(0,3,h_),(1,2,-h_)); _s(14,(0,4,h_),(1,5,-h_)); _s(15,(1,4,h_),(0,5,h_)); _s(16,(0,4,h_),(1,5,h_)); _s(17,(0,5,h_),(1,4,-h_))
class MB:
    """magnitude bound m and error bound e of the entries of a tensor (sup over the points considered)"""
    __array_priority__=1000
    def __init__(s,m,e): s.m=np.asarray(m,float); s.e=np.asarray(e,float)
    def __add__(s,o): o=mb(o); m=s.m+o.m; return MB(m,s.e+o.e+2*U*(m+s.e+o.e))
    __radd__=__add__; __sub__=__add__; __rsub__=__add__
    def __neg__(s): return s
    def __mul__(s,o): o=mb(o); M=(s.m+s.e)*(o.m+o.e); return MB(s.m*o.m,(M-s.m*o.m)*(1+8*U)+4*U*M)
    __rmul__=__mul__
    def __getitem__(s,k): return MB(s.m[k],s.e[k])
    @property
    def shape(s): return s.m.shape
def mb(x): return x if isinstance(x,MB) else MB(np.abs(x),0*np.abs(x))
def es(sub,*ops):
    if any(isinstance(o,MB) for o in ops):
        ops=[mb(o) for o in ops]; m=np.einsum(sub,*[o.m for o in ops]); M=np.einsum(sub,*[o.m+o.e for o in ops]); l,r=sub.replace('...','').split('->'); d={}
        for t,o in zip(l.split(','),ops):
            for c,n in zip(t,o.m.shape): d[c]=n
        n=len(ops)+int(np.prod([v for c,v in d.items() if c not in r])); return MB(m,(M-m)*(1+8*U)+(3*n+12)*U*M*(1+1e-9))      # rounding of the sum itself and of m, M
    return np.einsum(sub,*ops,optimize='greedy' if len(ops)>2 else False)
def stackes(L,axis=0):
    if isinstance(L[0],MB): return MB(np.stack([x.m for x in L],axis),np.stack([x.e for x in L],axis))
    return np.stack(L,axis)
# parts (q, components, im) ; tensor type name -> function of the parity under complex conjugation (c=0: even, 1: odd)
def parts(kind,c=0):
    if kind=='S': return [(0,(0,),c%2)]
    if kind=='V': return [(1,(0,1),(c+1)%2),(0,(2,),(c+1)%2)]
    if kind in ('M6','V6'): return [(0,(0,),c),(0,(1,),c),(2,(2,3),c),(1,(4,5),c)]
    if kind=='M9': return parts('M6',c)+[(q,tuple(6+i for i in k),im) for q,k,im in parts('V',c)]
    if kind=='T18': d=(c+1)%2; return [(0,(0,),d),(0,(1,),d),(2,(2,3),d),(1,(4,5),d),(1,(6,7),d),(1,(8,9),d),(3,(10,11),d),(1,(12,13),d),(2,(14,15),d),(0,(16,),d),(0,(17,),c%2)]
NC=dict(S=1,V=3,M6=6,V6=6,M9=9,T18=18)
def put(out,cs,F):
    out[cs[0]]+=F.real
    if len(cs)==2: out[cs[1]]-=F.imag
def get(vals,cs): return vals[cs[0]]+0j if len(cs)==1 else vals[cs[0]]-1j*vals[cs[1]]
class FB:
    def __init__(s,kind,p,c,n,v=None,eps=0.0,eps1=None,eps2=None):
        s.kind,s.p,s.c,s.n=kind,p%2,c%2,n; s.parts=parts(kind,s.c); s.nc=NC[kind]; s.T=[Typ(q,s.p,n) for q,k,im in s.parts]; s.v=v if v is not None else [np.zeros((T.nc,T.J)) for T in s.T]; s.eps,s.eps1,s.eps2=eps,eps1,eps2
    def degnorm(s):
        """L2 norms (measure of mass 1) of the parts of degree l, upper bounds"""
        o=np.zeros(s.n+1)
        for T,v in zip(s.T,s.v): np.add.at(o,T.deg[T.mask],v[T.mask]**2)
        return np.sqrt(o)*(1+1e-10)
    def trunc(s,n):
        """polynomial part of degree <= n; the tail is added to the error (sup norm of degree-l part <= (l+1) |.|_2 ; derivatives: factors sqrt(l(l+2)))"""
        d=s.degnorm(); l=np.arange(s.n+1.0); t=l>n; f=lambda k: float((d*(l+1)*(l*(l+2))**(k/2))[t].sum())*(1+1e-9); o=FB(s.kind,s.p,s.c,n,[embed(T,v,n)[1] for T,v in zip(s.T,s.v)],s.eps+f(0)); o.eps1=(s.eps1 or 0)+f(1) if (s.eps==0 or s.eps1 is not None) else None; o.eps2=(s.eps2 or 0)+f(2) if (s.eps==0 or s.eps2 is not None) else None; return o
    def supl(s):
        d=s.degnorm(); return float((d*(np.arange(s.n+1.0)+1)).sum())+s.eps
    def vals(s,G,ix=slice(None),order=0):
        """component arrays [f, E_a f, E_a E_b f] at the nodes, and for every array the bounds (max modulus of the typed functions at the nodes, evaluation error) per entry.
        Entries that belong to one typed function get the modulus of this function, so that the covering lemma (honest functions on S^3) applies to them."""
        n0=(len(range(*ix.indices(G.Nx))),)+G.shape[1:]; V=[np.zeros((3,)*k+(s.nc,)+n0) for k in range(order+1)]; Q=[MB(np.zeros((3,)*k+(s.nc,)),np.zeros((3,)*k+(s.nc,))) for k in range(order+1)]
        def add(k,idx,cs,F,m,e):
            put(V[k][idx],cs,F)
            for c in cs: Q[k].m[idx+(c,)]+=m; Q[k].e[idx+(c,)]+=e
        comb=lambda W,B,T3:(.5*(W+B),.5j*(W-B),T3); cb=lambda W,B,T3:(.5*(W+B)*(1+8*U),.5*(W+B)*(1+8*U),T3); mx=lambda F: abs(F).max()*(1+4*U)
        for (q,cs,im),T,v in zip(s.parts,s.T,s.v):
            F,e=G.syn(T,v,im,ix); add(0,(),cs,F,mx(F),e.max())
            if order<1: continue
            D={'W':dW(T,v),'B':dB(T,v),'3':d3(T,v)}; X={k:G.syn(t,w,im+1,ix,extra=8) for k,(t,w) in D.items()}
            for a,(F,m,e) in enumerate(zip(comb(*[X[k][0] for k in 'WB3']),cb(*[mx(X[k][0]) for k in 'WB3']),cb(*[X[k][1].max() for k in 'WB3']))): add(1,(a,),cs,F,m,e+4*U*m)
            if order>1:
                R=[]
                for k in 'WB3': Y={h:G.syn(*f(*D[k]),im+2,ix,extra=16) for h,f in (('W',dW),('B',dB),('3',d3))}; R.append((comb(*[Y[h][0] for h in 'WB3']),cb(*[mx(Y[h][0]) for h in 'WB3']),cb(*[Y[h][1].max() for h in 'WB3'])))      # E_a (k f)
                for a in range(3):
                    for b,(F,m,e) in enumerate(zip(comb(*[R[i][0][a] for i in range(3)]),cb(*[R[i][1][a] for i in range(3)]),cb(*[R[i][2][a] for i in range(3)]))): add(2,(a,b),cs,F,m,e+8*U*m)
        return V,Q
    def glob(s,order=0,n=40,r=4.0):
        """bounds valid on all of S^3 for the modulus of the entries of the polynomial part (derivatives up to the given order): degree <= n on a covering grid + tail"""
        if getattr(s,'_gl',None) is None or len(s._gl)<=order:
            P=FB(s.kind,s.p,s.c,s.n,s.v); F=P.trunc(n) if s.n>n else P; ep=[F.eps,F.eps1 or 0,F.eps2 or 0]; G=_grid(F.n,r); L=G.loss(F.n); mx=None
            for ix in chunks(G,max(1,int(2e6//(G.n1*G.N2*s.nc*3**order)))): V,Q=F.vals(G,ix,order); mx=Q if mx is None else [MB(np.maximum(x.m,y.m),np.maximum(x.e,y.e)) for x,y in zip(mx,Q)]
            s._gl=[(q.m+q.e)*L+e for q,e in zip(mx,ep)]
        return s._gl[:order+1]
    def input_errors(s,order):
        o=[s.eps,s.eps1,s.eps2][:order+1]
        if s.eps==0: return [v or 0. for v in o]
        assert None not in o; return o
    def save(s): return dict(kind=s.kind,p=s.p,c=s.c,n=s.n,eps=s.eps,eps1=-1. if s.eps1 is None else s.eps1,eps2=-1. if s.eps2 is None else s.eps2,**{'v%d'%i:v for i,v in enumerate(s.v)})
def tens(kind,c):
    """component vector (axis 0) -> tensor"""
    if kind=='S': return c[0]
    if kind in ('V','V6'): return c
    return es('kij,k...->ij...',B18 if kind=='T18' else B9[:NC[kind]],c)
def comps(kind,t):
    if kind=='S': return stackes([t]) if not isinstance(t,np.ndarray) else t[None]
    if kind in ('V','V6'): return t
    return es('kij,ij...->k...',B18 if kind=='T18' else B9[:NC[kind]],t)
_GR={}
def _grid(D,r):
    if (D,r) not in _GR: _GR[D,r]=CGrid.cover(D,r,nmax=D)
    return _GR[D,r]
def chunks(G,m): return [slice(i,min(i+m,G.Nx)) for i in range(0,G.Nx,m)]
def node(formula,inp,kind,p,c,n,D,r=1.6,res=None,defect=None,name='',Dq=None,verbose=True):
    """inp: dict name -> (FB, order). formula(dict name -> tensors [t0,t1,..], es) -> tensor of the output kind, polynomial of total degree <= D in the data.
    The output polynomial (degree n) is computed by approximate projection and certified: sup |formula - output| on S^3 by a covering grid of degree max(D,n) plus the propagated errors.
    defect: function(dict, output tensor) -> tensor; then the certified quantity is sup |defect| (returned instead of the error)."""
    import time; t_=time.time(); ne=max([F.n for F,o in inp.values()]+[n]); Gq=CGrid.quad(Dq or 2*n+40,nmax=ne); out=FB(kind,p,c,n); acc=[None]*len(out.T); m=max(1,int(3e6//(Gq.n1*Gq.N2*sum(NC[F.kind]*(1+3*(o>0)+9*(o>1)) for F,o in inp.values()))+1))
    def load(G,ix):
        A,M={},{}
        for k,(F,o) in inp.items(): V,E=F.vals(G,ix,o); A[k]=[tens(F.kind,np.moveaxis(v,j,0)) for j,v in enumerate(V)]; M[k]=E
        return A,M
    tm=lambda F,E:[tens(F.kind,MB(np.moveaxis(e.m,j,0),np.moveaxis(e.e,j,0))) for j,e in enumerate(E)]
    mxm=lambda P,E: E if P is None else [MB(np.maximum(a.m,b.m),np.maximum(a.e,b.e)) for a,b in zip(P,E)]
    for ix in chunks(Gq,m):
        A,_=load(Gq,ix); f=comps(kind,formula(A))
        for i,((q,cs,im),T) in enumerate(zip(out.parts,out.T)): acc[i]=Gq.ana(T,get(f,cs),im,ix,acc[i])
    out.v=[np.where(T.mask,v,0) for T,v in zip(out.T,acc)]; DD=max(D,n); Gc=CGrid.cover(DD,r,nmax=ne); sup=0.0; m=max(1,int(3e6//(Gc.n1*Gc.N2*30)+1)); glob={k:None for k in inp}; go=None
    for ix in chunks(Gc,m):
        A,M=load(Gc,ix); V,E=out.vals(Gc,ix,0); w=tens(kind,V[0]); d=defect(A,w) if defect else formula(A)-w; k=d.ndim-3; sup=max(sup,np.sqrt((d**2).sum(axis=tuple(range(k)))).max()); go=mxm(go,E)
        for k in inp: glob[k]=mxm(glob[k],M[k])
    mk=lambda F,mag,err: tm(F,[MB(m,np.broadcast_to(e,m.shape)) for m,e in zip(mag,err)])
    ev=lambda F,q,o: mk(F,F.glob(o),[x.e for x in q]); pr=lambda F,o: mk(F,F.glob(o),F.input_errors(o))
    def nrm(M,wM): d=defect(M,wM) if defect else formula(M)-wM; return np.sqrt((d.e**2).sum())*(1+1e-9)
    L=Gc.loss(DD); ee=nrm({k:ev(F,glob[k],o) for k,(F,o) in inp.items()},ev(out,go,0)[0]); ep=nrm({k:pr(F,o) for k,(F,o) in inp.items()},mk(out,out.glob(0),[0.])[0]); tot=(sup*(1+1e-9)+ee)*L+ep; out.eps=tot; out.sup=float(np.sqrt((out.glob(0)[0]**2).sum()))+tot
    # formula(polynomial parts)-output is a polynomial: bounded by L*(max on the grid + evaluation error ee); the errors of the inputs change the formula by at most ep everywhere
    if verbose: print('  %-12s degree %d of %d: sup on grid %.1e, evaluation %.1e, loss %.2f, inputs %.1e -> error %.2e ; sup norm <= %.4g [%.0f s]'%(name,n,D,sup,ee,L,ep,tot,out.sup,time.time()-t_),flush=True)
    return out
