# Own example (reviewer L): f = t f_n in the ring R0<r<R around the handle surface of handle.py; coupled harmonics m+2nl with the
# continuous unknowns (u, conjugate function).  Finds critical points of rho_bar in r>=R from the exterior expansion.
import numpy as np, sys, time
from scipy.linalg import solve_banded
from handle import Handle, roots
def S5(x): x=np.clip(x,0,1); return x**3*(10-15*x+6*x*x)
def dS5(x): y=np.clip(x,0,1); return 30*y*y*(1-y)**2
class Ring:
    def __init__(s,R0,R,n,t,L=7,N=1200,Npsi=2048,w=0.05):
        s.R0,s.R,s.n,s.L=R0,R,n,L; ell=np.log(R/R0)
        x=np.linspace(0,1,N+1); g=x-0.97*np.sin(2*np.pi*x)/(2*np.pi)     # clustered at both ends
        sg=np.log(R0)+ell*g; s.h=np.diff(sg); sm=.5*(sg[1:]+sg[:-1]); tau=(sm-np.log(R0))/ell; r=np.exp(sm)
        p=1-S5((tau-1+w)/w); ps=-dS5((tau-1+w)/w)/(w*ell); q=S5(tau/w); qs=dS5(tau/w)/(w*ell)
        psi=2*np.pi*(np.arange(Npsi)+.5)/Npsi; P=2*L+1
        s.Qi=np.empty((N,2*P,2*P)); s.ebar=np.empty(N)
        idx=np.arange(P)[:,None]-np.arange(P)[None,:]
        for i in range(0,N,200):
            j=slice(i,min(N,i+200)); c=np.cos(psi)[None]; sn=np.sin(psi)[None]
            f_s=t*(ps[j,None]*(1-.5*q[j,None]*(1-c))-.5*p[j,None]*qs[j,None]*(1-c)); f_p=-t*n*p[j,None]*q[j,None]*sn
            Fs=f_s/r[j,None]; Fp=f_p/r[j,None]; J=np.sqrt(1+Fs**2+Fp**2)
            e=J/(1+Fs**2); gg=-Fs*Fp/(1+Fs**2)
            lag=np.arange(-2*L,2*L+1); E=np.exp(-1j*np.outer(psi,lag))/Npsi
            el=(e@E).real; gl=(gg@E)               # g_l=-i gamma_l  -> gamma_l = i g_l
            ga=(1j*gl).real
            Te=el[:,idx+2*L]; Tg=ga[:,idx+2*L]
            Q=np.concatenate([np.concatenate([Te,-Tg],2),np.concatenate([Tg,-Te],2)],1)
            s.Qi[j]=np.linalg.inv(Q); s.ebar[j]=el[:,2*L]
        s.P=P; s.N=N; s.mod=np.sum(s.h/s.ebar)       # effective log-modulus of the ring
    def T(s,m):
        P,N,L=s.P,s.N,s.L; b=2*P; K=(m+2*s.n*np.arange(-L,L+1)).astype(float); sg=np.sign(K)
        M=np.empty_like(s.Qi)                      # Q^{-1} [[0,-K],[K,0]]
        M[:,:,:P]=s.Qi[:,:,P:]*K; M[:,:,P:]=-s.Qi[:,:,:P]*K
        I=np.eye(b); B0=-(I/s.h[:,None,None]+M/2); B1=I/s.h[:,None,None]-M/2
        n=b*(N+1); lo=up=2*b; ab=np.zeros((lo+up+1,n)); rhs=np.zeros((n,2))
        def put(r,c,v): ab[up+r-c,c]+=v
        l0=L; ot=[l for l in range(P) if l!=L]
        row=0
        for l in ot: put(row,l,1.0*sg[l]); put(row,P+l,1.0); row+=1       # eta=-sgn u at R0
        put(row,l0,1.0); rhs[row,0]=1; row+=1                             # u_0(R0) given
        rr=row+b*np.arange(N)[:,None,None]+np.arange(b)[None,:,None]; cc=b*np.arange(N)[:,None,None]+np.arange(b)[None,None,:]
        sc=np.abs(np.concatenate([B0,B1],2)).max(2)[:,:,None]
        rr=np.broadcast_to(rr,B0.shape); cc=np.broadcast_to(cc,B0.shape)
        ab[up+rr-cc,cc]=B0/sc; ab[up+rr-cc-b,cc+b]=B1/sc
        row=row+b*N; c0=b*N
        for l in ot: put(row,c0+l,-sg[l]); put(row,c0+P+l,1.0); row+=1    # eta=sgn u at R
        put(row,c0+l0,float(m)); put(row,c0+P+l0,-float(m)); rhs[row,1]=1; row+=1      # v+m u = source at R (v=-m eta)
        y=solve_banded((lo,up),ab,rhs)
        # v(R0) = L0 u0 + L1 src ;  u(R) = P0 u0 + P1 src
        return np.array([-m*y[P+l0,0],-m*y[P+l0,1],y[c0+l0,0],y[c0+l0,1]])
class Ext:
    """exterior: Zbar^e = Z + sum g_m (R/Z)^m"""
    def __init__(s,H,rg,Mc):
        s.R=rg.R; T=[rg.T(m) for m in range(1,Mc+1)]; s.T=T
        H.solve(Mc=Mc,R0=rg.R0,ring=T,source=rg.R)
        u0=H.U@H.x; uR=np.array([T[m][2]*u0[m]+(T[m][3]*2*rg.R if m==0 else 0) for m in range(Mc)]); s.uR=uR
        uR=uR.copy(); uR[0]-=rg.R; s.b=uR; s.Mc=Mc; s.res=H.res
    def Z(s,Z):
        Z=np.asarray(Z,complex); w=s.R/Z; W=Z.copy(); D=np.ones_like(Z)
        for m in range(1,s.Mc+1):
            g=s.b[m-1]*(1.0 if m%2 else 1j)       # Re(i Z^-m)= sin(m phi) r^-m
            W=W+g*w**m; D=D-m*g*w**m/Z
        return W,D
    def crit(s):
        ph=2*np.pi*(np.arange(20000)+.5)/20000; D=s.Z(s.R*np.exp(1j*ph))[1]
        k=-np.round(np.sum(np.angle(np.roll(D,-1)/D))/(2*np.pi))     # zeros in |Z|>R (D->1 at infinity)
        rng=np.random.default_rng(0); Z=s.R*rng.uniform(.97,1.42,400)*np.exp(1j*rng.uniform(-np.pi/2,np.pi/2,400))
        with np.errstate(all="ignore"):
            for _ in range(30): f=s.Z(Z)[1]; d=(s.Z(Z+1e-6)[1]-s.Z(Z-1e-6)[1])/2e-6; Z=Z-f/d; Z=np.where(np.isfinite(Z)&(abs(Z)>.9*s.R)&(abs(Z)<50*s.R),Z,1e3)
            e=abs(s.Z(Z)[1]); 
        out=[]
        for z,q in zip(Z,e):
            if q<1e-9 and z.real>0 and .9*s.R<abs(z)<5*s.R and all(abs(z-o)>1e-5 for o in out): out.append(z)
        return int(k),out,np.abs(D).min()
if __name__=="__main__":
    al=0.9; H=Handle(1.0*np.exp(1j*al),0.5-0.05j,0.2,0.09,np.exp(2j*al),Md=30); H.solve(); rt=roots(H,n=1500)
    x1=max(rt,key=abs); print("f=0: residual %.1e, rc %.5f, critical points"%(H.res,H.rc),[complex(np.round(z,6)) for z in rt],"|x1| %.5f"%abs(x1))
    W_=float(sys.argv[3]) if len(sys.argv)>3 else .05; R0=1.012*H.rc; R=4.1*R0; Mc=int(sys.argv[2]) if len(sys.argv)>2 else 36
    print("R0 %.5f R %.5f |Z(x1)|/R0 %.5f"%(R0,R,abs(x1)/R0))
    for spec in sys.argv[1].split(","):
        a=spec.split(":"); n=int(a[0]); t=float(a[1]); L=int(a[2]) if len(a)>2 else 7; N=int(a[3]) if len(a)>3 else 1200
        t0=time.time(); rg=Ring(R0,R,n,t,L,N,w=W_); E=Ext(H,rg,Mc); k,z,mn=E.crit()
        pred=abs(x1)/R0*np.exp(-rg.mod)
        print("n %d t %.3f L %d N %d: ring modulus %.5f (f=0: %.5f), averaged prediction r/R %.5f | zeros in r>R (doubled plane) %d, min|D| on r=R %.4f, zeros at r/R"%(n,t,L,N,rg.mod,np.log(R/R0),pred,k,mn),["%.5f (angle %.3f)"%(abs(w)/R,np.angle(w)) for w in z],"res %.0e (%.0f s)"%(E.res,time.time()-t0),flush=True)
