"""Upper bounds of |f| on compact sets of complex (xi,s,a) by adaptive covering with balls.
A cell is (tri, X, S, k) : X=('r',i,n) real interval [i/n,(i+1)/n] ; ('E',i,n) arc i of n of the Bernstein ellipse ; ('0',i,n) arc of the circle |xi|=r0 ; S likewise ('r' or 'E') ; k = arc of the circle |a-a0|=ra or None."""
import fields as FF, sys, time, json
from fields import *
P={}
def init(par):
    P.update(par); P['D']=FF.load('ubar.json'); P['S']={}
def L_(rho): return (arb(rho)+1/arb(rho))/2
def arc(kind,i,n,rho,r0):
    th=arb.pi()*(2*i+1)/n+arb(0,1)*arb.pi()/n; c,s=th.cos(),th.sin()
    if kind=='0': return acb(c,s)*r0
    r=arb(rho); return acb((1+(r+1/r)/2*c)/2,(r-1/r)/2*s/2)
def var(v,rho,r0):
    kind,i,n=v; return arb(fmpq(2*i+1,2*n))+arb(0,1)*fmpq(1,2*n) if kind=='r' else arc(kind,i,n,rho,r0)
def getS(k,cplx):      # approximate solution for the a-arc k ; Legendre bounds on the ellipse with parameter zs
    key=(k,cplx)
    if key not in P['S']:
        zs=(P['zs'] if cplx else 1+arb(2)**(-20)); 
        if k is None: P['S'][key]=FF.sol(P['D'],t=P.get('t'),zs=zs)
        else: i,n=k; th=arb.pi()*(2*i+1)/n+arb(0,1)*arb.pi()/n; P['S'][key]=FF.sol(P['D'],t=acb(th.cos(),th.sin())*(arb(P['ra'])/arb(P['D']['deltaq'])),zs=zs)
    return P['S'][key]
def quantities(R,S,what):
    o={}; m=lambda *v:max((fup(abs(t)) if t.is_finite() else float('inf')) for t in v)
    if 'G' in what: o['G']=m(*R['G'])
    if 'J' in what: o['J']=m(3*(R['gp'][0]**2+R['gp'][1]**2)/2-3*R['t2']/2)
    if 'er' in what: o['er']=m(R['ee_rho'])
    if 'B' in what or 'z' in what:
        B,c=FF.coeffs(R)
        if 'B' in what: o['B']=m(*[v for k in B for v in B[k]]); o['c']=m(*c.values())
        if 'z' in what: o['z']=m(*FF.zrho(S,R,B,c))
    return o
def ev(c):
    tri,X,Sv,k=c; cplx=X[0]!='r' or Sv[0]!='r'; S=getS(k,cplx)
    try:
        xi,s=var(X,P['rho'],P['r0']),var(Sv,P['rho'],P['r0']); R=S.derived(S(tri,xi,s,lap='G' in P['what']),lap='G' in P['what'])
        # positive real parts on these sets (distinguished boundaries) imply positive real parts inside, by the minimum principle: no zeros of denominators, principal branches
        if not all((t.real if isinstance(t,acb) else t)>0 for t in R['chk']+((S.a*S.a+s*s) if tri==1 else 1+S.a*S.a*s*s,)): return {k:float('inf') for k in P['keys']}
        return quantities(R,S,P['what'])
    except (ZeroDivisionError,ValueError,AssertionError): return {k:float('inf') for k in P['keys']}
def sub(v): kind,i,n=v; return [(kind,2*i,2*n),(kind,2*i+1,2*n)]
def cover(pool,cells,target,maxlev=12,name='',verb=True):
    mx={k:0. for k in target}; t0=time.time(); tot=0
    for lev in range(maxlev):
        v=pool.map(ev,cells,chunksize=max(1,min(64,len(cells)//200))); tot+=len(cells); nxt=[]
        for c,r in zip(cells,v):
            if all(r[k]<=target[k] for k in target):
                for k in target: mx[k]=max(mx[k],r[k])
            else: nxt+=[(c[0],a,b,c[3]) for a in sub(c[1]) for b in sub(c[2])]
        if not nxt: 
            if verb: print(name,'levels',lev+1,'cells',tot,{k:'%.3g'%v for k,v in mx.items()},'[%.0fs]'%(time.time()-t0)); sys.stdout.flush()
            return mx
        cells=nxt
    raise RuntimeError('target not reached '+name)
def grid(X,S,k=(None,),i0=0): return [(tri,(X[0],i,X[1]),(S[0],j,S[1]),q) for tri in (1,2) for i in range(i0,X[1]) for j in range(S[1]) for q in k]
def ellipse_sets(pool,what,target,rho,n0=32,r0=None,name=''):
    """sup over {xi in dE, s in [0,1]} (index 0) and over {xi in [0,1], s in dE} (index 1; if r0=1/m is given, xi in [0,r0] is replaced by the circle |xi|=r0)"""
    a=cover(pool,grid(('E',2*n0),('r',n0)),target,name=name+' xi-ellipse'); 
    if r0 is None: b=cover(pool,grid(('r',n0),('E',2*n0)),target,name=name+' s-ellipse')
    else:
        b=cover(pool,grid(('r',n0),('E',2*n0),i0=n0//r0),target,name=name+' s-ellipse'); b2=cover(pool,grid(('0',n0),('E',2*n0)),target,name=name+' s-ellipse, circle'); b={k:max(b[k],b2[k]) for k in b}
    return a,b
def main(which,procs):
    rho=1.5; L=float(L_(rho).mid()); zs=(1+L)/2+.01; base=dict(rho=rho,zs=zs,r0=1/8)
    if which=='fields':      # coefficient fields at a=a0 on the two families of ellipses
        with Pool(procs,initializer=init,initargs=(dict(base,what=('B','er','z'),keys=('B','c','er','z')),)) as pool: r=ellipse_sets(pool,None,dict(B=1e3,c=1e4,er=1e3,z=1e4),rho,32,8,'fields')
    if which=='res':         # G and the integrand of J for all a in I
        with Pool(procs,initializer=init,initargs=(dict(base,what=('G','J','er'),keys=('G','J','er'),t=arb(0,1)),)) as pool: r=ellipse_sets(pool,None,dict(G=1e6,J=1e4,er=1e3),rho,32,8,'residual')
    if which=='disc':        # all fields for |a-a0|=ra, xi,s in [0,1] (xi<=r0 replaced by |xi|=r0)
        ra=.01; Na=16
        with Pool(procs,initializer=init,initargs=(dict(base,zs=1.02,ra=ra,what=('B','er','z'),keys=('B','c','er','z')),)) as pool:
            K=[(k,Na) for k in range(Na)]; T=dict(B=16.,c=60.,er=5.,z=40.); a=cover(pool,grid(('r',32),('r',32),K,i0=4),T,name='disc (fields)'); b=cover(pool,grid(('0',32),('r',32),K),T,name='disc, circle (fields)'); r1={k:max(a[k],b[k]) for k in a}
        with Pool(procs,initializer=init,initargs=(dict(base,zs=1.02,ra=ra,what=('G',),keys=('G',)),)) as pool:
            K=[(k,Na) for k in range(Na)]; T=dict(G=2e3); a=cover(pool,grid(('r',16),('r',16),K,i0=2),T,name='disc'); b=cover(pool,grid(('0',32),('r',16),K),T,name='disc, circle'); r={k:max(a[k],b[k]) for k in a}; r=dict(r,**r1,ra=ra)
    store('cover_%s.json'%which,'cover.py',rho=rho,data=r); print(which,r)
if __name__=='__main__': main(sys.argv[1],int(sys.argv[2]))
