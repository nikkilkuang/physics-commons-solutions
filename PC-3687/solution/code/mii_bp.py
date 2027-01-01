"""Branch points of the zero functions of M_II over D_II, Re t<=40 (Remark 4.1).
 (1) all solutions of N=N_s=0 with t in D_II, 1/2<Re t<=40: Newton from all critical points s_c(t) (F_s=0) in -1.6<Re s<0.55, |Im s|<1.6, for t on a grid of D_II with 0<=Im t<=1/4 (N(conj)=conj N gives the rest); polished with mpmath (25 digits);
 (2) comparison with the t-intervals of length 0.02 in which the number of real zeros in -3<s<0.6 changes by 2;
 (4) the sign change used in Remark 4.1 for large even k: 4G+E=F_left/(s+1/2) at s=0 and s=1/4 on the curve s+t=k-1/log t, and the real zero on it;
 (3) the two real zeros that collide at the first real one are the smallest real zeros, and the smallest is f_0 (continued from (1/2,1)): f_0'(t) (t*-t)^(1/2)."""
import os; os.environ["OMP_NUM_THREADS"]="1"
import numpy as np, mpmath as mp
from multiprocessing import Pool
from amp2 import F_left,f_left,sinf,N_ref
xs=np.linspace(-3,0.6,3000); FS=f_left(xs)
def cnt(t): t=t+1e-7; v=np.real(F_left(xs,t,sinf(t),FS)); return int((v[1:]*v[:-1]<0).sum())
def newton(s,t,n=25,h=1e-4):
    for _ in range(n):
        S=np.array([s-h,s,s+h]); A=F_left(S,t,sinf(t)); P=F_left(S,t+h,sinf(t+h)); M=F_left(S,t-h,sinf(t-h))
        Fs=(A[2]-A[0])/(2*h); Fss=(A[2]-2*A[1]+A[0])/h**2; Ft=(P[1]-M[1])/(2*h); Fst=((P[2]-P[0])-(M[2]-M[0]))/(4*h*h)
        d=np.linalg.solve(np.array([[Fs,Ft],[Fss,Fst]]),-np.array([A[1],Fs])); m=np.abs(d).max(); d=d*min(1,0.15/m); s+=d[0]; t+=d[1]
        if not (0.45<t.real<41 and abs(t.imag)<0.5 and -3<s.real<0.6 and abs(s.imag)<3): return None
        if m<1e-7: return s,t
    return None
gx=np.linspace(-1.6,0.55,87); gy=np.linspace(-1.6,1.6,129); G=gx[None,:]+1j*gy[:,None]; FG=f_left(G)
def starts(t):
    a=np.abs(np.gradient(F_left(G,t,sinf(t),FG),gx,axis=1)); c=a[1:-1,1:-1]; j,i=np.nonzero(c<=np.minimum.reduce([a[:-2,1:-1],a[2:,1:-1],a[1:-1,:-2],a[1:-1,2:]]))
    return [r for r in (newton(complex(x),complex(t)) for x in G[1:-1,1:-1][j,i]) if r is not None]
def polish(p):
    with mp.workdps(25):
        h=mp.mpf(10)**-8; r=mp.findroot(lambda s,t:(N_ref(s,t,25),(N_ref(s+h,t,25)-N_ref(s-h,t,25))/(2*h)),tuple(mp.mpc(x) for x in p),tol=1e-26,maxsteps=12,verify=False); return complex(r[0]),complex(r[1])
def f0(a):
    ts,ss,d=a; g=np.linspace(-3,ss,20001); t=ts-d; v=np.real(F_left(g,t,sinf(t))); i=np.nonzero(v[1:]*v[:-1]<0)[0]; assert len(i)==1       # exactly one real zero in (-3,s*)
    with mp.workdps(25):
        f=lambda s,t:mp.re(N_ref(s,t,25)); s=mp.findroot(lambda s:f(s,t),(g[i[0]],g[i[0]+1]),solver='anderson',tol=1e-35,verify=False); h=mp.mpf(10)**-10
        return float(s),float(-(f(s,t+h)-f(s,t-h))/(f(s+h,t)-f(s-h,t))*mp.sqrt(d))
def even(k):
    def H(s):
        t=k-s-0.2
        for _ in range(60): t=k-1/np.log(t)-s
        return float(np.real(F_left(np.array([s]),t,sinf(t)))[0]/(s+0.5)),t
    a,b=0.0,0.25; A,B=H(a)[0],H(b)[0]
    if not (A>0>B): return "k=%d: %.3f, %.3f"%(k,A,B)
    for _ in range(50): m=(a+b)/2; a,b=(m,b) if H(m)[0]>0 else (a,m)
    return "k=%d: %.3f, %.3f, zero at s=%.5f, t=%.5f"%(k,A,B,a,H(a)[1])
if __name__=="__main__":
    ts=np.arange(1.003,40,0.02); TG=[x+1j*y for x in np.arange(0.55,40.3,0.1) for y in (1e-3,0.05,0.1,0.15,0.2,0.25)]
    with Pool(16) as p:
        c=p.map(cnt,ts,chunksize=8); iv=[(ts[i],ts[i+1]) for i in range(len(ts)-1) if abs(c[i]-c[i+1])==2]; U=[]
        for s,t in sorted((q for r in p.imap_unordered(starts,TG,chunksize=4) for q in r),key=lambda q:q[1].real):
            if t.imag<0: s,t=s.conjugate(),t.conjugate()
            if 0.5<t.real<=40 and t.imag<0.25 and all(abs(t-u[1])>1e-4 for u in U): U.append((s,t))
        U=p.map(polish,U); re=[u for u in U if abs(u[1].imag)<1e-9]; co=[u if u[1].imag>0 else (u[0].conjugate(),u[1].conjugate()) for u in U if abs(u[1].imag)>=1e-9]
        O=polish((-0.4659+0.1103j,8.03254+0.25021j)); V=p.map(even,[20,100,1000,10000],chunksize=1)
        D=[0.5595,0.2,0.05,0.01,1e-3,1e-4,1e-5,1e-6]; Q=p.map(f0,[(re[0][1].real,re[0][0].real,d) for d in D])
    print("(1) real branch points t* (s*) in D_II, Re t<=40:"); print("; ".join("%.7f (%.5f)"%(t.real,s.real) for s,t in re))
    print("    non-real ones, up to complex conjugation:"); print("; ".join("%.6f%+.6fi (%.5f%+.5fi)"%(t.real,t.imag,s.real,s.imag) for s,t in co))
    print("    the next pair, just outside D_II: %.6f%+.6fi (%.5f%+.5fi)"%(O[1].real,O[1].imag,O[0].real,O[0].imag))
    print("(2) number of real ones: %d; they lie in the %d intervals in which the number of real zeros changes by 2: %s"%(len(re),len(iv),len(re)==len(iv) and all(a<=u[1].real<=b+1e-6 for (a,b),u in zip(iv,re))))
    print("(3) smallest real zero f_0(t) and f_0'(t)(t*-t)^(1/2) at t*-t="+", ".join("%g: %.5f, %.4f"%(d,a,b) for d,(a,b) in zip(D,Q)))
    print("(4) 4G+E at s=0, s=1/4 on s+t=k-1/log t: "+"; ".join(V))
