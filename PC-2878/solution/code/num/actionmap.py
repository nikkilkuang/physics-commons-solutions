"""Numerical (non-rigorous) action map: for (mu, k/k_c) the action of B and of every other low-action closed orbit found on L.
 (1) symmetric orbits: scan of the two fixed circles Fix(R)={Z real, w imaginary}, Fix(R sigma)={Z imaginary, w real};
 (2) arbitrary closed orbits: Gauss-Newton on (x,T) -> (flow_T(x)-x, Khat(x)) from random starts.
Orbits that leave R < R_L are dropped (they belong to the other components of {Khat=0}).
Actions are the scaled ones (kappa^-2 times int lambda).  usage: actionmap.py mu fac [nscan nrandom]"""
import sys, numpy as np, numba as nb
from numba import njit, prange
from rtbp import *
from rtbp import _A,_B
from scan1 import Khat, find_B, uB_fourier, Wstar, random_points

@njit(cache=True)
def refine(s,j,c,kap,Gam,A,B,K,tmp,f):
    t=0.0
    for m in range(14):
        field(s,c,kap,Gam,f)
        if f[j]==0: break
        dt=-s[j]/f[j]; dt=max(-0.05,min(0.05,dt)); rk8(s,dt,c,kap,Gam,A,B,K,tmp); t+=dt
        if abs(dt)<1e-15: break
    return t

@njit(cache=True,parallel=True)
def scan(S0,c,kap,Gam,A,B,h,Amax,nmax):
    """for each start: list of crossings (type 0: Z2=0, type 1: Z1=0; g=w1 resp. w2; time; action)"""
    N=S0.shape[0]; out=np.full((N,nmax,4),np.nan)
    for i in prange(N):
        K=np.zeros((12,5)); tmp=np.zeros(5); f=np.zeros(5); s=S0[i].copy(); s[4]=0; t=0.0; n=0; first=True
        while s[4]<Amax and n<nmax:
            old=s.copy(); rk8(s,h,c,kap,Gam,A,B,K,tmp); t+=h
            for j in (1,0):
                if old[j]*s[j]<0 and not(first and abs(old[j])<1e-14):
                    q=s.copy(); dt=refine(q,j,c,kap,Gam,A,B,K,tmp,f)
                    if n<nmax: out[i,n,0]=1-j; out[i,n,1]=q[2] if j==1 else q[3]; out[i,n,2]=t+dt; out[i,n,3]=q[4]; n+=1
            first=False
    return out

def start(al,typ,c,kap,Gam,XM):
    """point of the fixed circle: Z=X (or iX), V=w-2iRZ = i|V| (typ 0) or |V| (typ 1); X=XM sin(al)"""
    X=XM[typ]*np.sin(al); R=X*X; T=tide(R if typ==0 else -R,0.0,kap)[0]; U=R*(Gam/2-R*R/2-c*T)-1; V=np.sqrt(max(0,-8*U))
    if typ==0: return np.array([X,0,0,V+2*R*X,0.0])
    return np.array([0,X,V-2*R*X,0,0.0])

def xmax(typ,c,kap,Gam,RL):
    from scipy.optimize import brentq
    f=lambda R: R*(Gam/2-R*R/2-c*tide(R if typ==0 else -R,0.0,kap)[0])-1
    g=np.linspace(1e-6,RL,4001); v=np.array([f(r) for r in g]); i=np.argmax(v>0); return np.sqrt(brentq(f,g[i-1],g[i],xtol=1e-16))

@njit(cache=True,parallel=True)
def flows(S,T,c,kap,Gam,A,B,ns):
    out=np.empty_like(S)
    for i in prange(S.shape[0]):
        K=np.zeros((12,5)); tmp=np.zeros(5); s=S[i].copy(); s[4]=0; h=T[i]/ns
        for j in range(ns): rk8(s,h,c,kap,Gam,A,B,K,tmp)
        out[i]=s
    return out

def newton(P,T,c,kap,Gam,TB,it=25,ns=400):
    """vectorised Gauss-Newton with central differences"""
    eps=1e-6; n=len(P); alive=np.ones(n,bool)
    for m in range(it):
        S=np.zeros((n*9,5)); TT=np.repeat(T,9)
        for q in range(9): S[q::9]=P
        for j in range(4): S[1+2*j::9,j]+=eps; S[2+2*j::9,j]-=eps
        O=flows(S,TT,c,kap,Gam,_A,_B,ns); st=0
        for i in range(n):
            if not alive[i]: continue
            o=O[9*i:9*i+9]; J=np.zeros((5,5)); r=np.zeros(5); r[:4]=o[0,:4]-P[i,:4]; r[4]=Khat(P[i],c,kap,Gam)
            for j in range(4):
                J[:4,j]=(o[1+2*j,:4]-o[2+2*j,:4])/(2*eps); J[j,j]-=1; e=np.zeros(5); e[j]=eps; J[4,j]=(Khat(P[i]+e,c,kap,Gam)-Khat(P[i]-e,c,kap,Gam))/(2*eps)
            f=np.zeros(5); field(np.append(o[0,:4],0.0),c,kap,Gam,f); J[:4,4]=f[:4]
            if not np.isfinite(J).all(): alive[i]=False; continue
            d=np.linalg.lstsq(J,-r,rcond=1e-7)[0]; q=min(1,0.3/np.abs(d[:4]).max(),0.15*TB/abs(d[4]) if d[4] else 1); P[i,:4]+=q*d[:4]; T[i]+=q*d[4]
            if T[i]<0.02*TB or T[i]>2.6*TB or np.abs(P[i,:4]).max()>10: alive[i]=False
    O=flows(P,T,c,kap,Gam,_A,_B,2*ns); err=np.abs(O[:,:4]-P[:,:4]).max(1)+np.array([abs(Khat(p,c,kap,Gam)) for p in P]); ok=alive&(err<1e-9)
    return P[ok],T[ok],O[ok,4]

def link(p,T,k,uc,nu,c,kap,Gam,ns=1500):
    K=np.zeros((12,5)); tmp=np.zeros(5); s=p.copy(); W=Wstar(s,k,uc,nu); tot=0; Rm=0
    for i in range(ns):
        rk8(s,T/ns,c,kap,Gam,_A,_B,K,tmp); W2=Wstar(s,k,uc,nu); tot+=np.angle(W2*np.conj(W)); W=W2; Rm=max(Rm,s[0]**2+s[1]**2)
    return tot/(2*np.pi),Rm

def run(mu,fac,N=1500,Nr=400,seed=5,Amul=2.05):
    RL,Gc,kc=crit(mu); k=kc*fac; c,kap,Gam=params(mu,k); x,TB,AB,err=find_B(mu,k); a,ug,um=uB_fourier(mu,k,x,TB); nu=20; uc=np.array([a[(2*j)%len(a)] for j in range(-nu,nu+1)])
    found=[]                                                     # (action, lk, X-period, start, how)
    XM=[xmax(0,c,kap,Gam,RL),xmax(1,c,kap,Gam,RL)]; al=np.linspace(-np.pi/2,np.pi/2,N+2)[1:-1]; h=0.05*4/k
    for typ in (0,1):
        S0=np.array([start(q,typ,c,kap,Gam,XM) for q in al]); nm=40; O=scan(S0,c,kap,Gam,_A,_B,h,Amul*AB/2,nm)
        for i in range(N-1):
            for m in range(nm):
                if np.isnan(O[i,m,0]): break
                for m2 in (m,m-1,m+1):
                    if 0<=m2<nm and O[i,m,0]==O[i+1,m2,0] and abs(O[i,m,2]-O[i+1,m2,2])<0.25*4/k and O[i,m,1]*O[i+1,m2,1]<0:
                        mult=2 if O[i,m,0]==typ else 4; Ta=O[i,m,2]
                        if mult*O[i,m,3]>Amul*AB: continue
                        lo,hi=al[i],al[i+1]; gl=O[i,m,1]; ok=True
                        for b in range(60):
                            mid=0.5*(lo+hi); o=scan(np.array([start(mid,typ,c,kap,Gam,XM)]),c,kap,Gam,_A,_B,h,Amul*AB/2,nm)[0]
                            ca=[q for q in o if q[0]==O[i,m,0] and abs(q[2]-Ta)<0.3*4/k]
                            if not ca: ok=False; break
                            q=min(ca,key=lambda q:abs(q[2]-Ta)); Ta=q[2]
                            if q[1]*gl>0: lo=mid
                            else: hi=mid
                            if hi-lo<1e-14: break
                        if ok and abs(q[1])<1e-7: found.append((mult*q[3],None,mult*q[2],start(0.5*(lo+hi),typ,c,kap,Gam,XM),'sym'))
                        break
    rng=np.random.default_rng(seed); P=random_points(mu,k,Nr,rng,RL); T=TB*(0.1+1.3*rng.random(Nr)); P,T,A=newton(P,T,c,kap,Gam,TB)
    for p,t,q in zip(P,T,A): found.append((q,None,t,np.append(p[:4],0.0),'newton'))
    # merge
    found.sort(key=lambda f:f[0]); res=[]
    for f in found:
        if f[0]>Amul*AB or f[0]<=1e-6: continue
        hit=[r for r in res if abs(r[0]-f[0])<1e-6*AB]
        if hit: hit[0][3].add(f[4]); hit[0][4]+=1; continue
        l,Rm=link(f[3],f[2],k,uc,nu,c,kap,Gam)
        if Rm>=RL: continue                                      # not on L: Newton's method can jump to an orbit around the other primary
        res.append([f[0],l,Rm,{f[4]},1,f[2]])
    return dict(mu=mu,fac=fac,k=k,TB=AB,XB=TB,res=res,nn=len(P),um=um/k)

if __name__=="__main__":
    nb.set_num_threads(min(int(sys.argv[5]) if len(sys.argv)>5 else 2,nb.config.NUMBA_NUM_THREADS))
    mu=float(sys.argv[1]); N=int(sys.argv[3]) if len(sys.argv)>3 else 1500; Nr=int(sys.argv[4]) if len(sys.argv)>4 else 400
    for fac in [float(q) for q in sys.argv[2].split(',')]:
        r=run(mu,fac,N,Nr); print("mu=%g k/k_c=%g k=%.5f T_B=%.8f T_B*k/(8pi)=%.8f; Newton converged %d; orbits as (action/T_B, lk with B, max R, how, hits):"%(mu,fac,r['k'],r['TB'],r['TB']*r['k']/(8*np.pi),r['nn']))
        for q in r['res']:
            v=q[0]/r['TB']; l='B'+'%4s'%'' if abs(v-round(v))<2e-6 and q[2]<=1.0001*r['res'][0][2] else '%.3f'%q[1]     # B itself and its double cover: no linking number
            print("    %.7f  lk=%s  Rmax=%.4f  %s %d"%(v,l,q[2],'+'.join(sorted(q[3])),q[4]))
        sys.stdout.flush()
