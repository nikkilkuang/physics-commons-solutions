"""refinement of a coarse solution of search.py in small steps with adapted maps: refine.py file [beta]"""
import sys; from auto import *
d,B=load(sys.argv[1]); U=d['U']; b=float(sys.argv[2]) if len(sys.argv)>2 else float(d['b']); U,_,nd,k,_,_=newton(B,U,b,it=20,maxstep=.5); print('start %dx%d lam %.2f: it %d |d| %.0e'%(B.Nr,B.Na,B.lam,k,nd),fmt(B.info(U)),'tails %.0e %.0e'%tails(B,U),flush=True)
def choose2(B,U,Nr,Na):
    best=None
    for lam in (1.,.8,.6,.45,.35,.25,.2,.12,.07):
        for kap in (None,1.,.6,.3,.15,.08,-.6,-.3,-.15):
            C=Lite(B.n,Nr,Na,lam,kap if (kap or 1)>0 else None)
            if kap is not None and kap<0: k_=-kap; s=C.s; C.kap=kap; C.r=s*k_/(1+k_-s); C.R=np.repeat(C.r,Na)
            V=np.concatenate([B.interp(f,C.R,C.A) for f in B.split(U)]); q=max(tails(C,V))
            if best is None or q<best[0]: best=(q,lam,kap)
    return best
for Nr,Na in ((18,16),(20,18),(22,20),(24,22),(28,26),(32,30),(36,34),(40,40),(46,46),(52,52)):
    q,lam,kap=choose2(B,U,Nr,Na); C=U2(B.n,Nr,Na,lam,kap=kap); V=transfer(B,C,U); r0=np.abs(C.res(V,b)).max(); V,_,nd,k,_,_=newton(C,V,b,it=25,tol=1e-9,maxstep=.3); I=C.info(V) if np.isfinite(V).all() and (V[:C.N]>0).all() else None
    print('%dx%d lam %.2f kap %s: it %d |d| %.0e'%(Nr,Na,lam,kap,k,nd),fmt(I) if I else '-','tails %.0e %.0e'%tails(C,V) if I else '',flush=True)
    if I is None or not nd<1e-6: print('lost'); break
    B,U=C,V
    if max(tails(B,U))<1e-7: print('resolved'); save(sys.argv[3] if len(sys.argv)>3 else 'refined',0,B,U,b); break
