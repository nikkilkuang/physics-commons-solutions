"""Search for counterexamples to (PIE): all zeros over cells of D, t in [n-1/2,n+1/2] x i[0,1/4], tracked from the exact zeros at t=n.
N evaluated from the DEFINITION only (lib_pie)."""
import sys,time,math,cmath,pickle; sys.path.insert(0,'reviews/scripts_pie')
from lib_pie import *
from flint import fmpq_poly, acb_poly
from multiprocessing import Pool
H=acb(arb(2)**-110)
def res_poly(n,which):
    x=fmpq_poly([0,1]); p=fmpq_poly([1]); a=[fmpq_poly([1])]
    for k in range(n): p*=(x+k)
    q=fmpq_poly([1]); f=fmpq(1)
    for m in range(1,n): a.append(a[-1]*(x+(m-1))*fmpq(1,m)); f*=m
    phi=[(fmpq((-1)**k)+fmpq(1,2**(k+1)))/3 for k in range(n)]
    c=fmpq_poly([0])
    for k in range(n): c+=a[k]*phi[n-1-k]
    R=p/f+c*EPS
    if which=='I': return R
    al=fmpq(5,2); L=[fmpq(1),al]         # L_n^{(5/2)}(1)
    for m in range(1,n): L.append(((2*m+al)*L[m]-(m+al)*L[m-1])/(m+1))
    return (x+fmpq(1,2))*R*(n+fmpq(1,2))-DEL*L[n-1]
def F(which): return NI if which=='I' else NII
def derivs(N,s,t):
    v=N(s,t); return v,(N(s+H,t)-v)/H,(N(s,t+H)-v)/H
def mid(z): return acb(z.real.mid(),z.imag.mid())
def fl(z): return complex(float(z.real.mid()),float(z.imag.mid()))
def newton(N,s,t,tol=1e-25,maxit=30):
    for _ in range(maxit):
        v,vs,vt=derivs(N,s,t); d=v/vs; s=mid(s-d)
        if float(abs(d).mid())<tol: return s,-vt/vs,True
    return s,-vt/vs,False
def track(args):
    n,which,s0,grid_im,grid_re=args
    ctx.prec=300+int(1.3*n)
    N=F(which); out=[]
    s=acb(arb(s0[0]),arb(s0[1])); t=acb(n)
    s,fp,ok=newton(N,s,t); out.append((n+0j,fl(s),fl(fp),ok))
    # vertical path
    cur=(s,fp); base={}
    y=0.0
    for yt in grid_im:
        while y<yt-1e-12:
            dy=min(0.0626,yt-y); y+=dy; t1=acb(arb(n),arb(y))
            s1=mid(cur[0]+cur[1]*acb(0,arb(dy))); s1,fp1,ok=newton(N,s1,t1)
            cur=(s1,fp1)
        out.append((complex(n,y),fl(cur[0]),fl(cur[1]),ok)); base[yt]=cur
        for sg in (1,-1):
            c=cur; x=0.0
            for xt in grid_re:
                while x<xt-1e-12:
                    dx=min(0.0626,xt-x); x+=dx; t1=acb(arb(n)+arb(sg*x),arb(y))
                    s1=mid(c[0]+c[1]*acb(arb(sg*dx))); s1,fp1,ok=newton(N,s1,t1); c=(s1,fp1)
                if n+sg*x>0.4999: out.append((complex(n+sg*x,y),fl(c[0]),fl(c[1]),ok))
    return out
def branch(which,s,t,prec,it=60):
    """2D Newton for N=N_s=0"""
    ctx.prec=prec; N=F(which); s=C(s);t=C(t); h=acb(arb(2)**-70)
    for k in range(it):
        v=N(s,t); vp=N(s+h,t); vm=N(s-h,t); vtp=N(s,t+h); vst=(N(s+h,t+h)-vtp-vp+v)/(h*h)
        vs=(vp-vm)/(2*h); vss=(vp-2*v+vm)/(h*h); vt=(vtp-v)/h
        det=vs*vst-vt*vss
        ds=(-v*vst+vt*vs)/det; dt=(-vs*vs+vss*v)/det
        a=float(abs(ds).mid())+float(abs(dt).mid())
        if a!=a: return None
        lim=0.5
        if a>lim: ds*=lim/a; dt*=lim/a
        s=mid(s+ds);t=mid(t+dt)
        if a<1e-15: return fl(s),fl(t)
    return None
if __name__=="__main__":
    n=int(sys.argv[1]); which=sys.argv[2]; smax=int(sys.argv[3]) if len(sys.argv)>3 else 12
    t0=time.time(); ctx.prec=max(600,14*n)
    R=res_poly(n,which)
    ap=acb_poly([acb(c) for c in R.coeffs()]); rts=[(float(r.real.mid()),float(r.imag.mid())) for r in ap.roots()]
    starts=rts+[(float(k),0.0) for k in range(1,smax+1)]
    g_im=[0.03,0.125,0.2499]; g_re=[0.125,0.25,0.375,0.5]
    with Pool(6) as p: res=p.map(track,[(n,which,s,g_im,g_re) for s in starts],chunksize=1)
    allrec=[r for q in res for r in q]
    bad=[r for r in allrec if not r[3]]
    # distinctness at each t
    byt={}
    for r in allrec: byt.setdefault(complex(round(r[0].real,6),round(r[0].imag,6)),[]).append(r)
    mind=9e9
    for t,rs in byt.items():
        ss=sorted((r[1] for r in rs),key=lambda z:(z.real,z.imag))
        for i in range(len(ss)):
            for k in range(i+1,len(ss)):
                d=abs(ss[i]-ss[k]); mind=min(mind,d)
    mx=max(allrec,key=lambda r:abs(r[2]))
    mind_=mind
    # manuscript's quantity |f'| min(1,dist to next zero)
    q=0
    for t,rs in byt.items():
        for r in rs:
            dd=min([1]+[abs(r[1]-o[1]) for o in rs if o is not r]); q=max(q,abs(r[2])*dd)
    pickle.dump(allrec,open(f'reviews/scripts_pie/zeros_{which}_{n}.pkl','wb'))
    print(f"M_{which} n={n}: #starts={len(starts)} (deg R={len(rts)}), #zeros recorded={len(allrec)}, not converged={len(bad)}, min pairwise dist={mind:.3f}, "
          f"max|f'|={abs(mx[2]):.4f} at t={mx[0]:.4f}, s={mx[1]:.4f}; max |f'|min(1,dist)={q:.4f}; {time.time()-t0:.0f}s",flush=True)
