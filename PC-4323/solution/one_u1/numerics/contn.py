"""continuation of the truncated system in the (real) cone parameter n=p, q=1.  usage: contn.py start.npz n_end step K tag"""
import sys,time,numpy as np
from capt import *
d=np.load(sys.argv[1]); n0=float(d['p']); n1=float(sys.argv[2]); st=float(sys.argv[3]); K=int(sys.argv[4]); tag=sys.argv[5]
def make(n,K0):
    # truncation by the same (j,l) index set for all n: level K0 measured with the integer part of the start value
    return Capt(n,1.0,K0,0.0,0.0)
import capnum
class CaptR(Capt): pass
def modes_fix(S): return S
J0=int(K//(int(max(n0,n1))+1)); t0=time.time()
def build(n):
    S=Capt.__new__(Capt); Kk=K
    # allow real p: j(p+q)+2l<=K
    p=float(n); q=1.0; J=int(K//(p+q)); 
    from scipy.special import roots_legendre
    from u1solver import jac
    S.p,S.q,S.K=p,q,K; S.k0=-4*p*q; S.J=J; S.Nx=int(1.3*K)+20; t,w=roots_legendre(S.Nx); S.x=x=(1+t)/2; S.wx=w/2; y=1-x; S.y=y; S.Nt=2*(int(1.5*J)+6); S.th=np.pi*(np.arange(S.Nt)+.5)/S.Nt
    S.lm=[int((K-j*(p+q))//2) for j in range(J+1)]; S.D=[];S.D1=[];S.k=[];S.mu=[]
    for j in range(J+1):
        M,nn=j*q,j*p; pre=y**(M/2)*x**(nn/2)*np.sqrt(2.0**(M+nn+1)); r=-M/(2*y)+nn/(2*x); A=[];A1=[]
        for l in range(S.lm[j]+1):
            k=j*(p+q)+2*l; c=pre/np.sqrt(k+1); P0,P1=jac(l,M,nn,t,0),2*jac(l,M,nn,t,1); A.append(c*P0); A1.append(c*(P1+r*P0))
        k=j*(p+q)+2*np.arange(S.lm[j]+1); S.D.append(np.array(A).T); S.D1.append(np.array(A1).T); S.k.append(k); S.mu.append(k*(k+2.0)-j*j*(p-q)**2)
    S.bt=S.bs=0.0; S.par=[0,0,1]; S.sl=[]; a=0
    for c in range(3):
        dd={}
        for j in range(S.par[c],J+1,2): dd[j]=slice(a,a+S.lm[j]+1); a+=S.lm[j]+1
        S.sl.append(dd)
    S.n=a; S.kv=np.zeros(a); S.muv=np.zeros(a); S.jv=np.zeros(a,int); S.cv=np.zeros(a,int)
    for c in range(3):
        for j,s in S.sl[c].items(): S.kv[s]=S.k[j]; S.muv[s]=S.mu[j]; S.jv[s]=j; S.cv[s]=c
    S.C=np.cos(np.outer(np.arange(3*J+3),S.th)); S.Sn=np.sin(np.outer(np.arange(3*J+3),S.th)); X=x[:,None]; Y=1-X; L=p*Y+q*X; S.L=L; Lp=float(q-p)
    S.R=16*p*q/L**2-4*(p+q)/L; S.Dl=-4*(p-q)*(p*Y*Y-q*X*X)/L**2; S.c1=4*X*Y; S.c2=L**2/(X*Y); S.lx=Lp/L; S.meas=1/(2*L); S.nc=3; S.lam=np.log(L); return S
S0=Capt(int(d['p']),1,int(d['K'])); S=build(n0); u=embed(S0,d['u'],S); u=newton(S,u,it=8,verbose=False); n=n0; prev=None
while abs(n-n1)>1e-9:
    h=np.sign(n1-n)*min(abs(st),abs(n1-n)); nn=n+h; Sn=build(nn); un=embed(S,u,Sn)
    pass
    un=newton(Sn,un,it=8,verbose=False); 
    if abs(nn-round(nn))<1e-9 : un=gaugeopt(Sn,un,rounds=6)
    un_ok=np.isfinite(un).all(); prev=(S,u,h); S,u,n=Sn,un,nn
    if abs(n-round(n))<1e-9:
        I=S.info(u); print(tag,'n=%.3f'%n,'K',K,'size',S.n,{a:'%.9g'%I[a] for a in ('res2','Gmin','Gmax','rmax','P2pi','vol','Gav')},'mu %.0e'%S.mu_,'tail %.0e'%abs(u[S.kv>=S.K-2]).max(),'t %.0f'%(time.time()-t0)); sys.stdout.flush()
        np.savez('capt_%s%d_K%d.npz'%(tag,round(n),K),u=u,p=int(round(n)),q=1,K=K,bt=0.0,bs=0.0)
    if I_stop:=(abs(u[S.cv==2]).max()<1e-6): print('rho vanished at n=%.3f'%n); break
