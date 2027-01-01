"""Can S and the minimal sheet T separate quickly after touching?  Linearised, but with curvature of S of ANY sign and size:
   gap u >= 0, u(0)=u'(0)=0:   Lap u = K u - q u + H_S,  q = (R+|A|^2+H^2)/2 >= 0 for R >= 0     (Gauss equation).
q > 0 only slows the growth down, so q = 0.  S near the contact point: disc with metric dr^2+f(r)^2 dphi^2, g = f', K f = -g'.
Constraint (h2) for all centred discs: (2 pi f)^2 >= 3.5 pi A(r).  Units: total area A(1)=1 (so A_0 ~ 1), H_S = 1; u is proportional to H_S.
A contact example inside the hypotheses would need u ~ 1/(H_S sqrt(A_0)) >= 1e4 in these units; output: the largest u found by random search + hill climbing.
g is piecewise constant (curvature concentrated on circles, both signs); at a jump of g:  p = f u' jumps by -(dg) u."""
import numpy as np
rng=np.random.default_rng(5)
def solve(g,h):
    """g: values of f' on cells of width h.  returns ok, u_end*... in units with total area 1"""
    f=0.0; A=0.0; u=0.0; p=0.0; ok=True; gprev=1.0
    for i,gi in enumerate(g):
        p-= (gi-gprev)*u; gprev=gi                    # curvature on the circle
        f1=f+gi*h
        if f1<=1e-9: return False,0.
        n=4; dh=h/n                                   # inside the cell K=0: (f u')' = f
        for k in range(n):
            fm=f+gi*dh/2; pm=p+f*dh/2
            u+=dh*(pm/fm); p+=dh*fm; f+=gi*dh; A+=dh*fm*2*np.pi
        if u<0: return False,0.                      # T would cross S
        if (2*np.pi*f)**2<3.5*np.pi*A: ok=False
        if not ok: return False,0.
    return True,u/A                                   # u scales like H_S*length^2
def optimise(n,iters,bound,start=None):
    g=np.ones(n) if start is None else start.copy(); ok,best=solve(g,1/n)
    step=0.3
    for it in range(iters):
        h=g.copy(); i=rng.integers(0,n); j=min(n,i+rng.integers(1,max(2,n//4)))
        h[i:j]+=rng.normal()*step
        h=np.clip(h,-bound,bound)
        ok,v=solve(h,1/n)
        if ok and v>best: g,best=h,v; step=min(step*1.3,1.0)
        else: step=max(step*0.995,1e-3)
    return best,g
print('flat disc: u/A =',solve(np.ones(400),1/400)[1],' (exact 1/(4 pi) = %.5f)'%(1/(4*np.pi)))
for beta in (0.9,0.875):
    n=400; g=np.full(n,beta); g[0]=1.0
    print('cone with factor',beta,':',solve(g,1/n))
res=[]
for n,b in ((12,1.5),(12,4.0),(24,2.0),(24,6.0),(40,4.0),(40,12.0)):
    r=[optimise(n,3500,b) for _ in range(3)]; m=max(x[0] for x in r); res.append(m)
    g=max(r,key=lambda x:x[0])[1]; print('cells %3d |f\'|<=%4.1f : largest u/(H_S A) = %.4f ;  total positive curvature/2pi = %.3f, negative %.3f'%(n,b,m,np.sum(np.maximum(-np.diff(np.r_[1,g]),0)),np.sum(np.maximum(np.diff(np.r_[1,g]),0))))
print('largest u =',max(res),'* H_S A  -> gap/sqrt(A_0) <= ',max(res)*3*np.sqrt(1e-9),' for H_S<=3, A_0<=1e-9; escape needs a gap of order sqrt(A_0)')
