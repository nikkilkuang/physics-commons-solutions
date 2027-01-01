"""PIE bound for M_II at very large t: all zeros with -1.1<Re s<0.3, |Im s|<2.4 (for large t zeros collide only near Re s=0, case (c) of Section 4), in the windows T<=Re t<=T+2, |Im t|<=1/4.
Reported: number of branch points in the window, max |f'| r^{1/2} (r=min(1,distance to the nearest branch point)) and max |f'| for r>=0.05. Two search grids must give the same number of zeros at every t."""
import os; os.environ.setdefault("OMP_NUM_THREADS","1")
import numpy as np, sympy as sp, warnings; warnings.filterwarnings('ignore')
from multiprocessing import Pool
from scipy.special import loggamma
from amp2 import f_left,f_left_grid,FH,beta,LAM,DELTA
# sin(pi t)f(t)=(1/2i)[e^{-i pi t}T_-(t)-e^{i pi t}T_+(t)], T_-(t)=sqrt(pi e) t e^{2i sqrt t}(1+sum a_j t^{-j/2}): the a_j follow from the recurrence s f(s+1)=(2s+1/2)f(s)-(s+3/2)f(s-1)
def coeffs(J=8):
    x=sp.symbols('x'); a=sp.symbols('a1:%d'%(J+1)); E=lambda y:1+sum(a[j-1]*y**j for j in range(1,J+1)); N=J+4       # x=t^{-1/2}
    def term(sg): # T(t+sg)/(sqrt(pi e) t e^{2i sqrt t})
        r=sp.series(sp.sqrt(1+sg*x**2),x,0,N+2).removeO(); ex=sp.series(sp.exp(2*sp.I*sp.expand((r-1)/x)),x,0,N).removeO(); y=sp.series(x/r,x,0,N).removeO()
        return sp.expand((1+sg*x**2)*ex*E(y))
    q=sp.series(sp.expand(term(1)-(2+x**2/2)*E(x)+(1+sp.Rational(3,2)*x**2)*term(-1)),x,0,N).removeO(); q=sp.Poly(sp.expand(q),x); sol={}
    for c in reversed(q.all_coeffs()):
        c=sp.expand(c.subs(sol)); fr=[s for s in a if c.has(s)]
        if len(fr)>=1:
            s=[v for v in a if c.has(v)][-1]; r=sp.solve(c,s)
            if r and not any(r[0].has(v) for v in a): sol[s]=sp.simplify(r[0])
    return [complex(sol[s]) for s in a if s in sol]
CO=None
def init(c): global CO; CO=c
def sinf_as(k,x):
    t=k+x; y=1/np.sqrt(t); em=ep=1.0
    for j,c in enumerate(CO,1): em=em+c*y**j; ep=ep+np.conj(c)*y**j
    r=2*np.sqrt(t); sg=1-2*(k%2); return np.sqrt(np.pi*np.e)*t*sg*(np.exp(-1j*(np.pi*x-r))*em-np.exp(1j*(np.pi*x-r))*ep)/2j
def b1(t): return 1/(2*t)+1/(4*t**2)-1/(8*t**4)            # beta(1-t)
def lgr(s,t): return s*np.log(t)+s*(s-1)/(2*t)-s*(s-1)*(2*s-1)/(12*t*t)+s*s*(s-1)**2/(12*t**3)   # log Gamma(t+s)/Gamma(t)
def F(s,k,x,fs=None,bs=None,sf=None):
    """(s+1/2)[G/lam+1+r], t=k+x"""
    t=k+x; sg=1-2*(k%2); st=np.sin(np.pi*x)*sg; g=np.exp(loggamma(1-s)+lgr(s,t))*np.sin(np.pi*(s+x))*sg/np.pi/LAM
    fs=f_left(s) if fs is None else fs; bs=beta(s) if bs is None else bs; sf=sinf_as(k,x) if sf is None else sf
    return (s+0.5)*(g+1+st/np.pi*(bs-b1(t)))+DELTA/(LAM*np.pi)*(st*(fs-FH)+sf)/(t+0.5)
def Fs(s,k,x,h=1e-5): return (F(s+h,k,x)-F(s-h,k,x))/(2*h)
def Fx(s,k,x,h=1e-5): return (F(s,k,x+h)-F(s,k,x-h))/(2*h)
def branch_points(k):
    L=np.log(1.0*k); out=[]
    for m in range(-int(L)-2,int(L)+3):
        for br in (0,1):
            s=np.array((np.log(L/4)+1j*np.pi*((k+br)%2+2*m))/L,complex); x=-s-1/L; h=1e-4
            for _ in range(60):
                f,g=F(s,k,x),Fs(s,k,x,h); M=np.array([[g,Fx(s,k,x,h)],[(F(s+h,k,x)-2*f+F(s-h,k,x))/h**2,(Fs(s,k,x+h,h)-Fs(s,k,x-h,h))/(2*h)]]); d=np.linalg.solve(M,-np.array([f,g])); r=max(1,np.abs(d).max()/0.2); s=s+d[0]/r; x=x+d[1]/r
                if np.abs(d).max()<1e-8: break
            else: continue
            if abs(np.imag(x))<0.6 and -1.2<np.real(s)<0.6 and all(abs(x-y)>1e-5 for y in out): out.append(complex(x))
    return out
WR=lambda d:(d+np.pi)%(2*np.pi)-np.pi
def newton(st,T,x,step,sf):
    for _ in range(50):
        h=1e-5; d=-F(st,T,x,sf=sf)*2*h/(F(st+h,T,x,sf=sf)-F(st-h,T,x,sf=sf)); d=np.where(np.isfinite(d),d,0.1*step); st=st+np.where(np.abs(d)>step,step*d/np.maximum(np.abs(d),1e-300),d)
        if (np.abs(d)<1e-10).all(): break
    return st,np.abs(d)<1e-9
def add(u,c):
    if all(abs(c-p)>1e-7 for p in u): u.append(c)
def zeros(S,h,P,T,x):
    sf=sinf_as(T,x); ph=np.angle(F(S,T,x,P[0],P[1],sf)); dx=WR(np.diff(ph,axis=1)); dy=WR(np.diff(ph,axis=0)); W=np.rint((dx[:-1,:]+dy[:,1:]-dx[1:,:]-dy[:,:-1])/(2*np.pi)).astype(int); a,b=np.nonzero(W); u=[]
    if len(a):
        c=S[a,b]+(h+1j*h)/2; z,ok=newton(c,T,x,0.3*h,sf)
        for q,o,m in zip(z,ok,c):
            if o and abs(q-m)<4*h: add(u,q)
    e=1e-3
    for q in list(u):          # possible close partner of every zero: second root of the local quadratic
        f0,fp,fm=F(np.array([q,q+e,q-e]),T,x,sf=sf); g=(fp-fm)/(2*e)/((fp-2*f0+fm)/(e*e))
        if abs(g)<0.06:
            z,ok=newton(np.array([q-2*g]),T,x,0.01,sf)
            if ok[0] and abs(z[0]-q)<0.2: add(u,z[0])
    u=np.array(u,complex); return u[(u.real>-1.1)&(u.real<0.3)&(np.abs(u.imag)<2.4)]
NCH=12
def bpk(T,k): return [k-T+x for x in branch_points(k)]
def job(a):
    T,ch,bp=a; T=int(T); inside=int(((bp.real>=0)&(bp.real<=2)&(np.abs(bp.imag)<=0.25)).sum()); best=far=0; nz=dis=0; G=[]
    for h,ox,oy in ((0.025,0.0031,0.0125),(0.029,0.0107,0.0043)):
        re=np.arange(-1.2,0.4+h,h)+ox; im=np.arange(-2.5,2.5+h,h)+oy; S=re[None,:]+1j*im[:,None]; G.append((S,h,(f_left_grid(re,im),beta(S))))
    X=[x0+1j*y0 for x0 in np.linspace(0.003,2.003,17) for y0 in np.linspace(-0.25,0.25,7)]+[c+q*np.exp(1j*th) for c in bp for q in (0.2,0.06,0.02,0.006) for th in np.pi*(np.arange(6)/3+0.1)]
    X=[x for x in X if 0<=x.real<=2.01 and abs(x.imag)<=0.25][ch::NCH]
    for x in X:
        u=list(zeros(*G[0],T,x)); n1=len(u); v=zeros(*G[1],T,x); dis+=len(v)!=n1
        for q in v: add(u,q)
        if not u: continue
        u=np.array(u); v=np.abs(Fx(u,T,x)/Fs(u,T,x)); r=min(1,np.abs(bp-x).min()) if len(bp) else 1; nz+=len(u); best=max(best,(v*np.sqrt(r)).max()); far=max(far,v.max() if r>=0.05 else 0)
    return inside,nz,dis,len(X),best,far
if __name__=="__main__":
    import mpmath as mp; from amp2 import F_left,sinf,f_ref
    c=coeffs(); init(c); print("coefficients a_1..a_%d of T_-:"%len(c),np.round(c,4).tolist())
    e=max(abs(sinf_as(k,x)/sinf(k+x)-1) for k,x in ((400,0.3+0.2j),(1000,0.71),(1001,1.2-0.25j))); e2=max(np.abs(F(np.array([0.1+0.3j,-0.7,-0.2-2j]),k,x)/F_left(np.array([0.1+0.3j,-0.7,-0.2-2j]),k+x,sinf(k+x))-1).max() for k,x in ((400,0.3+0.2j),(1000,0.71)))
    print("large-t formulas against the exact evaluation at Re t=400...1001: sin(pi t)f(t) rel.err %.1e, N_II rel.err %.1e"%(e,e2))
    J=(1e3,1e4,1e5,1e6,1e7,1e8)
    with Pool(14,initializer=init,initargs=(c,)) as p:
        K=[(int(T),k) for T in J for k in range(int(T)-1,int(T)+5)]; B=p.starmap(bpk,K,chunksize=1)
        R=p.map(job,[(T,ch,np.array([x for q,b in zip(K,B) if q[0]==int(T) for x in b])) for T in J for ch in range(NCH)],chunksize=1)
    tot=0
    for i,T in enumerate(J):
        r=R[i*NCH:(i+1)*NCH]; nz,dis,nt=[sum(x[j] for x in r) for j in (1,2,3)]; tot+=nz
        print(f"M_II T={T:.0e}: branch points in the window {r[0][0]}; {nz} zeros at {nt} values of t (values where the two grids disagree: {dis}); max|f'| r^(1/2)={max(x[4] for x in r):.3f}; max|f'| for r>=0.05: {max(x[5] for x in r):.3f}")
    print("total number of zeros",tot)
