"""Independent check of two statements about M_I: the row segments.py (real s,t>=1) and Remark 2.1 (two branch points between hat t_{k-1} and hat t_k,
distance ~ 12/sqrt(pi) 2^{-k}/k).  N_I from the hypergeometric formula (Arb balls), not from the matrix pencil."""
import os; os.environ["OMP_NUM_THREADS"]="1"
import sys, math
from flint import acb, arb, ctx
ctx.prec=200
Q=arb(1)/4; H=arb(1)/2
def NAB(s,t):
    s=acb(s); t=acb(t); z=acb(Q)
    A=z.hypgeom_2f1(-s,-t,1-s-t,regularized=True); B=acb(arb(3)/4)*z.hypgeom_2f1(1-s,1-t,2-s-t,regularized=True)
    return A,B
def NI(s,t):
    A,B=NAB(s,t); s=acb(s); t=acb(t); return ((s+H)*(t+H)+1)*A+B
def G(s,t):     # normalised by Gamma(w)/pi (3/4)^t (s+1/2)(t+1/2): ~ sin(pi w)
    s=acb(s); t=acb(t); return NI(s,t)*acb.pi()*(s+t).rgamma()*acb(arb(4)/3)**t/((s+H)*(t+H))
def fl(x): return float(x.real.mid())
def root(f,a,b,n=60):
    fa,fb=f(a),f(b)
    if fa==0: return a
    assert fa*fb<0
    for _ in range(n):
        m=(a+b)/2; fm=f(m)
        if fa*fm<=0: b,fb=m,fm
        else: a,fa=m,fm
    return (a+b)/2
def newton(s,t,N=40):
    s=acb(s); e=acb(arb(2)**-60)
    for _ in range(N):
        d=G(s,t)/((G(s+e,t)-G(s-e,t))/(2*e)); s=acb((s-d).real.mid(),(s-d).imag.mid())
        if abs(complex(d))<1e-25: break
    return s
def speed(s,t):
    e=acb(arb(2)**-60); Gs=(NI(s+e,t)-NI(s-e,t))/(2*e); Gt=(NI(s,acb(t)+e)-NI(s,acb(t)-e))/(2*e); return -Gt/Gs
if __name__=="__main__":
    mode=sys.argv[1]
    if mode=="seg":
        # t = i + x ; count zeros in (j-1,j) for 2<=j<=40 by sign changes on a fine grid; speeds; gaps
        cnt_ok=True; mx=0; mn=9; gap=9; nt=0; bad=[]
        for i in range(1,13):
            for x in ((0.013,0.11,0.26,0.41,0.5,0.63,0.77,0.9,0.985) if i<=3 else (0.05,0.3,0.55,0.85)):
                t=arb(i)+arb(x); nt+=1; zs=[]
                for j in range(2,41):
                    # G(s,t)*Gamma-normalisation is real and continuous on [j-1,j]
                    m=12; v=[fl(G(arb(j-1)+arb(k)/m,t)) for k in range(m+1)]
                    ch=[k for k in range(m) if v[k]*v[k+1]<0]
                    if len(ch)!=1: cnt_ok=False; bad.append((float(t.mid()),j,len(ch)))
                    for k in ch:
                        z=root(lambda s:fl(G(arb(s),t)),j-1+k/m,j-1+(k+1)/m,45); zs.append(newton(z,t))
                sp=[abs(complex(speed(z,t))) for z in zs]; mx=max(mx,max(sp)); mn=min(mn,min(sp))
                g=min(fl(zs[k+1])-fl(zs[k]) for k in range(len(zs)-1)); gap=min(gap,g)
        print("M_I: %d values of t in (1,13): exactly one sign change of N_I(.,t) in every (j-1,j), 2<=j<=40: %s %s; speeds in [%.6f,%.6f]; smallest gap %.6f"%(nt,cnt_ok,bad[:5],mn,mx,gap))
    if mode=="rem":
        # Remark 2.1 : near sigma_k, double zeros of N_I(.,t), t real in (hat t_{k-1}, hat t_k)
        def that(k):   # (2.14): 1+(X+1/2)tau-1/X=0, X=k+1-tau
            f=lambda tau:1+((k+1-tau)+0.5)*tau-1/(k+1-tau); return root(f,-2.0/k,0.0)-0.5
        def dbl(s,t):
            s=acb(s); t=acb(t); e=acb(arb(2)**-50)
            for _ in range(60):
                g=G(s,t); gs=(G(s+e,t)-G(s-e,t))/(2*e); gss=(G(s+e,t)-2*g+G(s-e,t))/(e*e); gt=(G(s,t+e)-G(s,t-e))/(2*e)
                gst=(G(s+e,t+e)-G(s-e,t+e)-G(s+e,t-e)+G(s-e,t-e))/(4*e*e)
                D=gs*gst-gt*gss; ds=(g*gst-gt*gs)/D; dt=(gs*gs-g*gss)/D
                s=acb((s-ds).real.mid(),(s-ds).imag.mid()); t=acb((t-dt).real.mid(),(t-dt).imag.mid())
                if abs(complex(ds))+abs(complex(dt))<1e-24: break
            return s,t
        ctx.prec=260
        lim=12/math.sqrt(math.pi)
        for k in range(8,27,2):
            # sigma_k and residue of -G_ratio: zero of N_A near k-t ; local quadratic model gives starting points
            t0=that(k-1)*0.5+that(k)*0.5
            # position where X(t)=sigma_k(t): solve (s+1/2)tau+1-1/s=0 at s=sigma_k ~ k - t
            f=lambda t:((k-t)+0.5)*(t+0.5)+1-1/(k-t); tc=root(f,that(k-1)-0.01,min(that(k)+0.01,-0.5001))
            rho=9/math.pi*k*4.0**-k; dt=2*math.sqrt(rho*k)/k**2; out=[]
            for sg in (-1,1):
                for fac in (1.0,0.8,1.2,0.6,1.5):
                    try:
                        s,t=dbl(k-tc+sg*(-1)*math.sqrt(rho*k)*fac,tc+sg*dt*fac)
                        c=(complex(s),complex(t))
                        if abs(c[1].imag)<1e-15 and that(k-1)-1e-6<c[1].real<that(k)+1e-6 and abs(complex(G(s,t)))<1e-20: 
                            if all(abs(c[1]-u[1])>1e-3*dt for u in out): out.append((c[0],c[1],t))
                    except Exception as ex: pass
            out.sort(key=lambda u:u[1].real)
            if len(out)==2:
                d=float((out[1][2]-out[0][2]).real.mid()); print("k=%d: hat t_{k-1}=%.8f < t*=%.10f, %.10f < hat t_k=%.8f ; s*=%.6f, %.6f; distance*k*2^k=%.4f (limit %.4f)"%(k,that(k-1),out[0][1].real,out[1][1].real,that(k),out[0][0].real,out[1][0].real,d*k*2**k,lim))
            else: print("k=%d: found %d double zeros"%(k,len(out)),out)
            sys.stdout.flush()
        # number of branch points between hat t_{k-1} and hat t_k: number of real zeros in (sigma_k-1/2, sigma_k+1/2) on a fine t-grid
        for k in (10,12,14,16):
            a,b=that(k-1),that(k); ch=[]; prev=None
            for m in range(0,161):
                # refine around the crossing
                f=lambda t:((k-t)+0.5)*(t+0.5)+1-1/(k-t); tc=root(f,a-0.01,min(b+0.01,-0.5001)); dt=2*math.sqrt(9/math.pi*k*k*4.0**-k)/k**2
                t=a+(b-a)*m/40 if m<=40 else tc+dt*4*((m-40)/120*2-1)
                pass
            ts=sorted(set([a+(b-a)*m/60 for m in range(61)]+[tc+dt*u/10 for u in range(-60,61)]))
            seq=[]
            for t in ts:
                N=64; v=[fl(G(arb(k-t-0.45+0.9*j/N),arb(t))) for j in range(N+1)]
                w=8*math.sqrt(9/math.pi*k*k*4.0**-k); v2=[fl(G(arb(k-t-w+2*w*j/200),arb(t))) for j in range(201)]
                n=sum(1 for j in range(N) if v[j]*v[j+1]<0); n2=sum(1 for j in range(200) if v2[j]*v2[j+1]<0)
                seq.append((n,n2))
            comp=[]
            for q in seq:
                if not comp or comp[-1]!=q: comp.append(q)
            print("k=%d: sequence of (number of sign changes in |s-k+t|<.45, in the small window) along (hat t_{k-1},hat t_k):"%k,comp); sys.stdout.flush()
