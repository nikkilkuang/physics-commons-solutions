"""other rows of the table of Section 8"""
import math, cmath, time, random
from multiprocessing import Pool
from trk import *
import mpmath as mp
ctx.prec=300
def resid(kind,n,t):
    """Res_{s=n} M via contour average, exact numerator * known residue of Gamma(1-s)"""
    t=A_(t); f=N1 if kind==1 else N2
    fac=1
    for q in range(1,n): fac*=q
    return f(acb(n),t)*(1-t).gamma()*(-1)**n/fac      # (s-n)Gamma(1-s) -> (-1)^n/(n-1)!
def polydeg(a):
    kind,n=a
    # finite differences: polynomial of degree d <=> (d+1)-th difference vanishes, d-th does not; sample at t=k+1/3
    v=[resid(kind,n,acb(k)+acb(1)/3).real for k in range(-3,n+6)]
    d=0; w=v[:]
    ds=[]
    while len(w)>1:
        w=[w[i+1]-w[i] for i in range(len(w)-1)]; ds.append(max(abs(float(x.mid())) for x in w))
    deg=max(i+1 for i,x in enumerate(ds) if x>1e-40)
    # positivity for t>=1/2 : fine sampling incl. t=1/2 and large t
    mn=min(float(resid(kind,n,acb(0.5+0.07*q)).real.mid()) for q in range(120))
    return kind,n,deg,mn
def ie1(n):
    """|f_n'(t)| at Re t<0: compare with log(n)/pi"""
    t=-0.5+0.3j
    s,_=solve(N1,acb(n-1),acb(1.001)); s=follow(N1,s,[1.001+0j,1+0.3j,t])
    h=acb(2)**-60
    d=c(-(N1(s,A_(t)+h)-N1(s,t))/(N1(s+h,t)-N1(s,A_(t)))); return n,c(s)+t,abs(d)
def regge(a):
    kind,t,R,th=a; s=R*cmath.exp(1j*th); f=M1 if kind==1 else M2
    return kind,t,R,th,abs(c(f(acb(s.real,s.imag),acb(t))))
if __name__=="__main__":
    T=time.time()
    with Pool(6) as p:
        R=p.map(polydeg,[(k,n) for k in (1,2) for n in range(1,16)])
        for k in (1,2): print("M_"+"I"*k,"(n,degree):",[(n,d) for kk,n,d,_ in R if kk==k]," min of R_n on t in[.5,8.9]:",f"{min(m for kk,_,_,m in R if kk==k):.4f}")
        # ratio to n^{5/4} for II at t=1/2
        print("IE row, M_I: f_n' at t=-1/2+0.3i (first sheet):",", ".join(f"n={n}: w-n={w-n:.3f}, |f'|={d:.3f}, log(n)/pi={math.log(n)/math.pi:.3f}" for n,w,d in p.map(ie1,(10,40,160,320))))
        G=p.map(regge,[(k,t,R,th) for k in (1,2) for t in (0.0,-0.3,-1.2,-3.4) for R in (50.5,200.5,400.5) for th in (0,0.3,0.8,1.6,2.4,math.pi)])
        for k in (1,2):
            for t in (0.0,-0.3,-1.2,-3.4):
                print(f"Regge M_{'I'*k} t={t}: "+"; ".join(f"|s|={R}: max|M|={max(g[4] for g in G if g[0]==k and g[1]==t and g[2]==R):.3g}, /|s|={max(g[4] for g in G if g[0]==k and g[1]==t and g[2]==R)/R:.3g}" for R in (50.5,200.5,400.5)))
    print("time",time.time()-T)
