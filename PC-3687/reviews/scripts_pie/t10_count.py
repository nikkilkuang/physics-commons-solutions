"""Argument principle (N from the definition) in a big rectangle versus number of tracked zeros."""
import sys,math,cmath,time; sys.path.insert(0,'reviews/scripts_pie')
from lib_pie import *
from t07_track import track,res_poly,F
from flint import acb_poly
from multiprocessing import Pool
def logarg(z):  # argument of an acb (mid) without overflow
    a=z.real.mid(); b=z.imag.mid(); m=abs(a)+abs(b); 
    return math.atan2(float((b/m).mid()),float((a/m).mid()))
def seg(args):
    which,t,a,b,prec,step=args
    ctx.prec=prec; N=F(which); L=abs(b-a); m=max(2,int(L/step)); tot=0; mxs=0
    pts=[a+(b-a)*i/m for i in range(m+1)]
    prev=logarg(N(pts[0],t))
    def rec(z0,p0,z1,p1,dep):
        d=(p1-p0+math.pi)%(2*math.pi)-math.pi
        if abs(d)>1.0 and dep<14:
            zm=(z0+z1)/2; pm=logarg(N(zm,t)); return rec(z0,p0,zm,pm,dep+1)+rec(zm,pm,z1,p1,dep+1)
        return d
    for i in range(m):
        q=logarg(N(pts[i+1],t)); tot+=rec(pts[i],prev,pts[i+1],q,0); prev=q
    return tot
if __name__=="__main__":
    for which,n,x,y in (('I',5,0.3,0.2),('II',5,0.3,0.2),('I',20,0.4,0.24),('II',20,0.4,0.24),('II',45,-0.35,0.22),('I',60,0.3,0.1)):
        t0=time.time(); t=complex(n+x,y); T=t.real; cut=6.5-x
        ctx.prec=max(600,14*n); R=res_poly(n,which); ap=acb_poly([acb(c) for c in R.coeffs()])
        st=[(float(r.real.mid()),float(r.imag.mid())) for r in ap.roots()]+[(float(k),0.0) for k in range(1,10)]
        with Pool(6) as p:
            res=p.map(track,[(n,which,s,[y],[abs(x)]) for s in st],chunksize=1)
            zs=[]
            for q in res:
                for r in q:
                    if abs(r[0]-t)<1e-9: zs.append(r[1])
            ntr=sum(1 for z in zs if z.real<cut)
            lo=-3*T-12; hi=cut; im=2.2*T+12
            c=[complex(lo,-im),complex(hi,-im),complex(hi,im),complex(lo,im),complex(lo,-im)]
            prec=300+int(3.5*n); jobs=[]
            for a,b in zip(c[:-1],c[1:]):
                k=12
                for i in range(k): jobs.append((which,t,a+(b-a)*i/k,a+(b-a)*(i+1)/k,prec,0.35))
            tot=sum(p.map(seg,jobs,chunksize=1))
        d=min(abs(a-b) for i,a in enumerate(zs) for b in zs[i+1:])
        print(f"M_{which} t={t}: winding number of N on [{lo:.1f},{hi:.1f}]x[+-{im:.1f}] = {tot/(2*math.pi):.6f}; tracked zeros with Re s<{cut:.2f}: {ntr} (min dist {d:.3f});  {time.time()-t0:.0f}s",flush=True)
