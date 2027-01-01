"""Truncated system for one-U(1) horizons with |K|^2+A(K)^2=m^2=4pq (xi=1).  Unknown (t,s even in j; r odd in j).
 Gam=e^t cosh r, |K|=m sech r, A(K)=m tanh r, orbit metric e^s cosh r gB, gB=dx^2/(4xy)+(xy/L^2)dth^2.
Background: t=lam*bt+T, s=lam*bs+S  (lam=ln L).  Lap=Dh-<dlam,d.>.
 G1: Lap t+|dt|^2+2e^{s-t}-2e^{s-2t}cosh3r ; G2: Lap r+<dt,dr>+2e^{s-2t}sinh3r ; G3: Lap s-R-|dt|^2/2+3/2|dr|^2-2e^{s-t}+4e^{s-2t}cosh3r"""
import numpy as np, sys, time
from capnum import Cap
class Capt(Cap):
    def __init__(S,p,q,K,bt=0.0,bs=0.0,Nx=None,Nt=None,Jmax=None,jl=None):
        super().__init__(p,q,K,Nx,Nt,Jmax); S.bt,S.bs=bt,bs; S.par=[0,0,1]; S.sl=[]; a=0
        for c in range(3):
            d={}
            for j in range(S.par[c],S.J+1,2): d[j]=slice(a,a+S.lm[j]+1); a+=S.lm[j]+1
            S.sl.append(d)
        S.n=a; S.kv=np.zeros(a); S.muv=np.zeros(a); S.jv=np.zeros(a,int); S.cv=np.zeros(a,int)
        for c in range(3):
            for j,s in S.sl[c].items(): S.kv[s]=S.k[j]; S.muv[s]=S.mu[j]; S.jv[s]=j; S.cv[s]=c
        S.nc=3; S.lam=np.log(S.L)
    def jets(S,u):
        out=np.zeros((3,4,S.Nx,S.Nt))
        for c in range(3):
            for j,s in S.sl[c].items():
                f,f1,fD=S.D[j]@u[s],S.D1[j]@u[s],S.D[j]@(-S.mu[j]*u[s]); out[c,0]+=np.outer(f,S.C[j]); out[c,1]+=np.outer(f1,S.C[j]); out[c,2]-=np.outer(j*f,S.Sn[j]); out[c,3]+=np.outer(fD,S.C[j])
        return out
    def F(S,J):
        (t,tx,tt,Dt),(s,sx,st,Ds),(r,rx,rt,Dr)=J; c1,c2,lx=S.c1,S.c2,S.lx; dot=lambda a1,a2,b1,b2:c1*a1*b1+c2*a2*b2
        t=t+S.bt*S.lam; tx=tx+S.bt*lx; Dt=Dt+S.bt*S.Dl; s=s+S.bs*S.lam; sx=sx+S.bs*lx; Ds=Ds+S.bs*S.Dl; cl=c1*lx
        A=np.exp(s-t); B=np.exp(s-2*t); ch,sh=np.cosh(3*r),np.sinh(3*r)
        G1=Dt-cl*tx+dot(tx,tt,tx,tt)+2*A-2*B*ch; G2=Dr-cl*rx+dot(tx,tt,rx,rt)+2*B*sh
        G3=Ds-cl*sx-S.R-.5*dot(tx,tt,tx,tt)+1.5*dot(rx,rt,rx,rt)-2*A+4*B*ch
        return np.stack([G1,G3,G2])
    def res(S,u):
        F=S.F(S.jets(u)); return sum(S.proj(F[c],c) for c in range(3))
    def mults(S,u):
        J=S.jets(u).astype(complex); h=1e-30; out=np.zeros((3,3,3,S.Nx,S.Nt))
        for a in range(3):
            for r,rr in ((1,0),(2,1),(0,2)):
                J[a,r]+=1j*h; out[rr,:,a]=S.F(J).imag/h; J[a,r]=J[a,r].real
        return out
    def jacobian(S,u,Sout=None,diag=True):
        """matrix of DG(u): columns = modes of S, rows = modes of Sout (default S); Sout must share nodes"""
        O=Sout or S; M=S.mults(u); mm=max(S.J,O.J)*2+2; C=np.cos(np.outer(np.arange(mm),S.th)); Sn=np.sin(np.outer(np.arange(mm),S.th))
        Pc=np.einsum('abxt,mt->abxm',M[0],C)/S.Nt; Qs=np.einsum('abxt,mt->abxm',M[1],Sn)/S.Nt; Rc=np.einsum('abxt,mt->abxm',M[2],C)/S.Nt; A=np.zeros((O.n,S.n)); w=S.wx
        for b in range(3):
            for jp,sp in O.sl[b].items():
                T=(O.D[jp]*w[:,None]).T*((O.k[jp]+1)*(2 if jp else 1))[:,None]
                for a in range(3):
                    for j,s in S.sl[a].items():
                        m1,m2=jp+j,abs(jp-j); sg=np.sign(j-jp); Pm=.5*(Pc[b,a,:,m1]+Pc[b,a,:,m2]); Qm=-j*.5*(Qs[b,a,:,m1]+sg*Qs[b,a,:,m2]); Rm=.5*(Rc[b,a,:,m1]+Rc[b,a,:,m2])
                        A[sp,s]=T@(Pm[:,None]*S.D1[j]+(Qm+Rm)[:,None]*S.D[j])
        if diag and O is S: A[np.arange(S.n),np.arange(S.n)]-=S.muv
        return A
    def gauge(S,J):
        X=S.x[:,None]; Y=1-X; y1=2*X*Y/S.L; z=[y1*(J[0,1]+S.bt*S.lx),y1*(J[1,1]+S.bs*S.lx)+2*(Y-X)/S.L-4*X*Y*S.lx/S.L,y1*J[2,1]]; o=np.ones((1,S.Nt)); return sum(S.proj(z[c]*o,c) for c in range(3))
    def info(S,u):
        J=S.jets(u); R=S.F(J); t=J[0,0]+S.bt*S.lam; s=J[1,0]+S.bs*S.lam; r=J[2,0]; m2=4.0*S.p*S.q; m=np.sqrt(m2); ch=np.cosh(r); G=np.exp(t)*ch; V=m/ch; so=np.exp(s)*ch; al=m*np.tanh(r); kk=-m2-3*al*al
        w=S.wx[:,None]*2*np.pi/S.Nt*so*S.meas; P=abs((kk/(G*V**3)*w).sum())*S.p*S.q; vol=P*(V*w).sum()/(2*np.pi**2)
        return dict(res2=float(np.sqrt((S.wx[:,None]*(R**2)).sum()/S.Nt)),maxres=abs(R).max(),Gmin=G.min(),Gmax=G.max(),rmax=abs(r).max(),P2pi=P/2/np.pi,vol=vol,Gav=P*(G*V*w).sum()/(2*np.pi**2)/vol,smin=s.min(),smax=s.max(),tmin=t.min(),tmax=t.max())
def from_cap(S0,u0,S,m):
    """project a solution of the full system (Cap) to (T,S,r) on the grid of S0 (S must have same Nx,Nt grid as given)"""
    J=S0.jets(u0); g=J[0,0]; v=np.log(S0.L)+J[1,0]-g; al=J[3,0]; r=np.arctanh(np.clip(al/m,-.999999,.999999)); t=g-np.log(np.cosh(r)); s=J[2,0]-np.log(np.cosh(r)); return np.stack([t,s,r])
def newton(S,u,it=8,tol=1e-12,verbose=True,z0=None):
    M=None;nd=1
    for i in range(it):
        r=S.res(u)
        if M is None or nd>1e-2:
            z=S.gauge(S.jets(u)); z/=np.linalg.norm(z); J=S.jacobian(u); A=np.block([[J,z[:,None]],[z[None],np.zeros((1,1))]]); M=np.linalg.inv(A)
        d=M@np.r_[-r,0.]; nd=np.linalg.norm(d[:-1]); u=u+d[:-1]
        if verbose: print('    it',i,'|r|_1 %.2e step %.2e mu %.1e'%(abs(r).sum(),nd,d[-1])); sys.stdout.flush()
        if nd<tol: break
    S.Minv=M; S.mu_=d[-1]; return u
def gaugeopt(S,u,rounds=10,s=2,tol=1e-4,maxg=.1,verbose=False):
    W=S.kv**(2*s)
    for r in range(rounds):
        Z=S.gauge(S.jets(u)); t=-(W*Z)@u/((W*Z)@Z); f=min(1,maxg/abs(t)); u=newton(S,u+f*t*Z,it=6,verbose=False)
        if verbose: print('   gauge',r,'t %.2e'%t,'tail',abs(u[S.kv>=S.K-1]).max(),'mu %.1e'%S.mu_); sys.stdout.flush()
        if abs(t)<tol: break
    return u
def embed(S0,u0,S):
    u=np.zeros(S.n)
    for c in range(3):
        for j,s in S.sl[c].items():
            if j in S0.sl[c]:
                s0=S0.sl[c][j]; m=min(s0.stop-s0.start,s.stop-s.start); u[s.start:s.start+m]=u0[s0.start:s0.start+m]
    return u
def report(S,u,tag,t0):
    k=S.kv; g=[]
    for c in range(3): g.append(' '.join('%d:%.0e'%(kk,abs(u[(S.cv==c)&(k==kk)]).max()) for kk in range(0,S.K+1,max(1,S.K//12)) if ((S.cv==c)&(k==kk)).any()))
    print(tag,'K',S.K,'n',S.n,{a:'%.13g'%v for a,v in S.info(u).items()},'tail %.1e'%abs(u[k>=S.K-1]).max(),'l1',[round(float(abs(u[S.cv==c]).sum()),3) for c in range(3)],'l1grad',[round(float((abs(u)*k)[S.cv==c].sum()),2) for c in range(3)],'t %.0f'%(time.time()-t0))
    for c in range(3): print('    ','tsr'[c],g[c])
    sys.stdout.flush()
if __name__=='__main__':
    # usage: capt.py cap_file bt bs K1 K2 ... tag
    d=np.load(sys.argv[1]); p,q,K0=int(d['p']),int(d['q']),int(d['K']); bt,bs=float(sys.argv[2]),float(sys.argv[3]); tag=sys.argv[-1]; Sp=None
    for K in map(int,sys.argv[4:-1]):
        t0=time.time(); S=Capt(p,q,K,bt,bs)
        if Sp is None:
            S0=Cap(p,q,K0,Nx=S.Nx,Nt=S.Nt); f=from_cap(S0,d['u'],S,2*np.sqrt(p*q)); f[0]-=bt*S.lam; f[1]-=bs*S.lam; u=sum(S.proj(f[c],c) for c in range(3))
        else: u=embed(Sp,u,S)
        u=newton(S,u,verbose=(Sp is None)); Sp=S; report(S,u,tag,t0); np.savez('capt_%s_K%d.npz'%(tag,K),u=u,p=p,q=q,K=K,bt=bt,bs=bs)
