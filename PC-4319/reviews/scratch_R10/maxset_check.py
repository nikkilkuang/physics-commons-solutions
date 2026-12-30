"""R10: independent check of the minimisers of W(y)=|y|^2/2+(1/sigma) sum_b 1/|y-p_b| (leading-order lapse N=1-D^2 W).
Vectorised: projected gradient flow with backtracking, followed by Newton polish; all local minima found are clustered.
Also checks (i) sigma as defined in solution.md (sum 1/(2|p_a-p_b|)), (ii) the bound min W <= 5/2+(3/2) sigma^(-2/3),
(iii) the mean of W over the sphere of radius sigma^(-1/3) about p_a.
Configurations: regular n-gons (many n), the five Platonic solids, cuboctahedron, icosidodecahedron (also admissible: orbits of
2-fold axes).
"""
import sys, itertools, math
import numpy as np
phi=(1+5**.5)/2
def norm(v): v=np.array(v,float); return v/np.linalg.norm(v,axis=1)[:,None]
def ngon(n): t=2*np.pi*np.arange(n)/n; return np.stack([np.cos(t),np.sin(t),0*t],1)
def signs(k): return itertools.product((1,-1),repeat=k)
def cyc(t): return [t,(t[1],t[2],t[0]),(t[2],t[0],t[1])]
S={}
S['tetrahedron']=norm([(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)])
S['octahedron']=norm([tuple(s*(i==j) for j in range(3)) for i in range(3) for s in (1,-1)])
S['cube']=norm(list(signs(3)))
S['icosahedron']=norm([c for a,b in signs(2) for c in cyc((0,a,b*phi))])
S['dodecahedron']=norm(list(signs(3))+[c for a,b in signs(2) for c in cyc((0,a/phi,b*phi))])
S['cuboctahedron']=norm([c for a,b in signs(2) for c in cyc((0,a,b))])
S['icosidodecahedron']=norm([tuple(phi*s*(i==j) for j in range(3)) for i in range(3) for s in (1,-1)]
   +[c for a,b,d in signs(3) for c in cyc((a/2,b*phi/2,d*phi**2/2))])
def sigma(p):
    out=[sum(1/(2*np.linalg.norm(p[a]-p[b])) for b in range(len(p)) if b!=a) for a in range(min(len(p),4))]
    assert max(out)-min(out)<1e-9
    # force form
    a=0; d=p[a]-np.delete(p,a,0); f=(d/np.linalg.norm(d,axis=1)[:,None]**3).sum(0)
    assert np.linalg.norm(f-out[0]*p[a])<1e-8*max(1,out[0]), (f,out[0]*p[a])
    return out[0]
def W(y,p,s):
    r=np.linalg.norm(y[:,None,:]-p[None],axis=2); return .5*(y**2).sum(1)+(1/r).sum(1)/s
def gradhess(y,p,s):
    d=y[:,None,:]-p[None]; r=np.linalg.norm(d,axis=2)
    g=y-(d/r[...,None]**3).sum(1)/s
    H=np.eye(3)[None]+(3*np.einsum('nai,naj,na->nij',d,d,r**-5)-np.eye(3)[None]*(r**-3).sum(1)[:,None,None])/s
    return g,H
def minima(p,s,N=600,seed=7,starts=None):
    rng=np.random.default_rng(seed)
    if starts is None:
        y=rng.normal(size=(N,3)); y*=(2.0*rng.random(N)**(1/3)/np.linalg.norm(y,axis=1))[:,None]
        # extra starts near the axis, near the plane and near midpoints
        y=np.concatenate([y,1e-2*rng.normal(size=(20,3)),np.stack([1e-2*rng.normal(size=40),1e-2*rng.normal(size=40),np.linspace(-2,2,40)],1)])
    else: y=starts
    w=W(y,p,s)
    for it in range(400):
        g,H=gradhess(y,p,s)
        ev,V=np.linalg.eigh(H); ev=np.maximum(np.abs(ev),1e-2)
        st=-np.einsum('nij,nj->ni',V,np.einsum('nji,nj->ni',V,g)/ev)
        t=np.ones(len(y)); done=np.zeros(len(y),bool)
        for _ in range(45):
            yn=y+(t*(~done))[:,None]*st; wn=W(yn,p,s); ok=(wn<=w+1e-15)|done
            done|=ok
            if done.all(): break
            t=np.where(done,t,t/2)
        ynew=y+t[:,None]*st; wnew=W(ynew,p,s); good=wnew<=w+1e-15
        y=np.where(good[:,None],ynew,y); w=np.where(good,wnew,w)
        if np.max(np.linalg.norm(g,axis=1))<1e-11: break
    g,H=gradhess(y,p,s); ev=np.linalg.eigvalsh(H)
    sel=(np.linalg.norm(g,axis=1)<1e-7)&(ev[:,0]>-1e-7)
    y=y[sel]; w=W(y,p,s); ev=ev[sel]
    cl=[]
    for i in np.argsort(w):
        if not any(np.linalg.norm(y[i]-c[1])<1e-4 for c in cl): cl.append((w[i],y[i],ev[i]))
    return cl,sel.sum(),len(sel)
def sphere_mean(p,s):
    rho=s**(-1/3)
    x,wt=np.polynomial.legendre.leggauss(60); m=120; ph=2*np.pi*(np.arange(m)+.5)/m
    ct,pp=np.meshgrid(x,ph,indexing='ij'); st=np.sqrt(1-ct**2)
    n=np.stack([st*np.cos(pp),st*np.sin(pp),ct],2).reshape(-1,3); ww=np.repeat(wt,m)/(2*m)
    return (W(p[0]+rho*n,p,s)*ww).sum(),rho
if __name__=='__main__':
    ns=[int(a) for a in sys.argv[1].split(',')] if len(sys.argv)>1 else list(range(3,31))
    items=[(f'{n}-gon',ngon(n)) for n in ns]+([] if len(sys.argv)>2 else list(S.items()))
    for name,p in items:
        s=sigma(p); cl,k,K=minima(p,s,N=600 if len(p)<100 else 250)
        w0=cl[0][0]; glob=[c for c in cl if c[0]<w0+1e-8]
        bound=2.5+1.5*s**(-2/3); mean,rho=sphere_mean(p,s)
        line=f'{name:18s} n={len(p):4d} sigma={s:.6f} minW={w0:.6f} #global={len(glob)} #other_local={len(cl)-len(glob)} |y|={np.linalg.norm(glob[0][1]):.6f} evmin={min(c[2][0] for c in glob):.4f} bound={bound:.6f} mean_sphere={mean:.4f} ok={w0<=bound} conv={k}/{K}'
        if 'gon' in name:
            n=len(p); q=n/s; z=math.sqrt(q**(2/3)-1) if q>1 else 0.0
            line+=f' axis_formula|z|={z:.6f} onaxis={all(np.hypot(c[1][0],c[1][1])<1e-5 for c in glob)}'
        print(line,flush=True)
