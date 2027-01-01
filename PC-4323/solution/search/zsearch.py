"""Random-start search for static horizons with e=1 on S^3 invariant under K=d/dphi1 (fixed points at y=0), conformal gauge on the orbit disc.
Unknowns (functions of x and th=phi2, even in th): phi=ln Gamma, sigma, s, a ;  V=2 sqrt(y) exp(sigma+y s), alpha=4 y a, gamma_B = 4 exp(2 sigma)(dx^2/(4xy)+x dth^2)."""
import os
os.environ.setdefault('XLA_FLAGS','--xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1'); os.environ.setdefault('OMP_NUM_THREADS','1'); os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np, jax, jax.numpy as jnp, sys, time, pickle
jax.config.update('jax_enable_x64',True)
from numpy.polynomial import legendre as Lg
class Disc:
    def __init__(s,NR,NK,m,dy=True,par=1,over=1.6):
        """NR radial degree, NK angular modes k=0,m,..,NK*m ; dy: include alpha"""
        s.NR,s.NK,s.m,s.dy=NR,NK,m,dy
        nx=int(over*(NR+1+NK*m/2))+4; nt=int(2.0*NK)+4
        t,w=np.polynomial.legendre.leggauss(nx); x=(t+1)/2; th=(np.arange(nt)+.5)*np.pi/nt/m
        X,TH=[u.ravel() for u in np.meshgrid(x,th,indexing='ij')]; s.X,s.TH=X,TH; W=np.repeat(w,nt); s.W=np.sqrt(W/W.sum())
        cols=[];s.lab=[]
        for k in range(NK+1):
            q=k*m
            for j in range(NR+1-min(NR//2,(q)//4)):
                c=np.zeros(j+1); c[j]=1; P=Lg.legval(2*X-1,c); P1=2*Lg.legval(2*X-1,Lg.legder(c)) if j else 0*X; P2=4*Lg.legval(2*X-1,Lg.legder(c,2)) if j>1 else 0*X
                f=X**(q/2); C=np.cos(q*TH); Sg=np.sin(q*TH)
                v=f*P; vx=f*(P1+q/2*P/X); vxx=f*(P2+q*P1/X+q/2*(q/2-1)*P/X**2)
                lap=4*(X*(1-X)*vxx+(1-2*X)*vx)-q*q*v/X          # Laplacian of S^3 (unit) on K-invariant functions
                nr=1/(1+q)**.0
                cols.append(np.array([v*C,vx*C,-q*v*Sg,lap*C])*nr); s.lab.append((k,j))
        s.B=np.array(cols).transpose(1,2,0); s.n=len(cols); s.nf=4 if dy else 3; s.N=s.nf*s.n
        X_,Y_=jnp.array(X),jnp.array(1-X); B=jnp.array(s.B)
        def fields(c):
            u=c.reshape(s.nf,s.n); return [[B[i]@u[f] for i in range(4)] for f in range(s.nf)]
        def ip(f,g): return 4*X_*Y_*f[1]*g[1]+f[2]*g[2]/X_
        def resid(c,xi=1.0,full=False):
            F=fields(c); ph,sg,ss=F[:3]; a=F[3] if s.dy else [0*ph[0]]*4
            y=[Y_,-1+0*Y_,0*Y_,4*(X_-Y_)]                       # y as a function on S^3: Lap(y)=4 d(xy*(-1))/dx = -4(1-2x)
            def mul(f,g): return [f[0]*g[0],f[1]*g[0]+f[0]*g[1],f[2]*g[0]+f[0]*g[2],f[3]*g[0]+f[0]*g[3]+2*ip(f,g)]
            ys=mul(y,ss); v=[sg[i]+ys[i] for i in range(4)]
            G=jnp.exp(ph[0]); rho=4*jnp.exp(2*sg[0]); V2=4*Y_*jnp.exp(2*v[0]); al=[4*t for t in mul(y,a)]
            aV=16*Y_*a[0]**2/(4*jnp.exp(2*v[0]))                 # alpha^2/V^2
            da2=ip(al,al)/V2; dv0=lambda f:-2*X_*f[1]            # <d ln V0, df>
            pv=[ph[i]+v[i] for i in range(4)]
            F1=ph[3]+ip(ph,pv)+rho*(2/G-2/G**2-4*aV/G**2)-da2
            F2=-2+v[3]+dv0(pv)+ip(v,pv)+rho*(-4.5*aV**2+.5-2*aV)/G**2+da2
            pmv=[ph[i]-v[i] for i in range(4)]
            F3=(al[3]-2*dv0(al)+ip(pmv,al)+rho*al[0]*(6*aV+4*xi)/G**2)/(4*Y_)      # Lap_B = Lap_S3 - <dlnV0,.>
            F4=-2+2*(sg[3]-dv0(sg))-.5*ip(ph,ph)-2*dv0(ph)-2*ip(ph,v)+da2/2+rho*((13.5*aV**2+2.5+14*aV)/G**2-2/G)
            if full: return dict(F1=F1,F2=F2,F3=F3,F4=F4,G=G,rho=rho,V2=V2,aV=aV,ph=ph,v=v,sg=sg,al=al)
            w=jnp.array(s.W); return jnp.concatenate([w*F1,w*F2,w*F4]+([w*F3] if s.dy else []))
        s.resid=jax.jit(resid); s.jac=jax.jit(jax.jacfwd(resid)); s.full=lambda c,xi=1.0:resid(c,xi,True)
    def solve(s,c,xi=1.0,it=60,tol=1e-11,lm0=1e-2,verbose=False,maxamp=60):
        lam=lm0; r=np.array(s.resid(c,xi)); f=r@r
        for k in range(it):
            if not np.isfinite(f) or np.abs(c).max()>maxamp: return c,np.inf,k
            J=np.array(s.jac(c,xi)); g=J.T@r; H=J.T@J; ok=False
            for _ in range(8):
                try: d=np.linalg.solve(H+lam*np.diag(np.diag(H)+1e-12)+1e-13*np.trace(H)/len(H)*np.eye(len(H)),-g)
                except np.linalg.LinAlgError: lam*=10; continue
                cn=c+d; rn=np.array(s.resid(cn,xi)); fn=rn@rn
                if np.isfinite(fn) and fn<f: ok=True; break
                lam=lam*6+1e-12
            if not ok: return c,np.sqrt(f),k
            df=f-fn; c,r,f=cn,rn,fn; lam=max(lam/8,1e-14) if df>.25*(f+df) else lam*1.5
            if verbose: print(k,np.sqrt(f),lam)
            if np.sqrt(f)<tol: break
        return c,np.sqrt(f),k
    def invariants(s,c,xi=1.0):
        """volume/(16 pi^2), min/max Gamma, max |alpha/V|, and a measure of the absence of a second U(1): max |dphi ^ dv| relative"""
        D=s.full(c,xi); X=s.X; V=np.sqrt(np.array(D['V2'])); rho=np.array(D['rho']); w2=s.W**2
        vol=2*np.pi*np.sum(w2*V*rho/(2*np.sqrt(1-X)))*2*np.pi     # dA = dx dth/(2 sqrt y) for dx^2/(4xy)+x dth^2 ; w2 sums to 1 over x in (0,1), th average
        ph,v=[ [np.array(t) for t in D[k]] for k in ('ph','v')]; vx=v[1]-1/(2*(1-X)); br=2*np.sqrt(1-X)*(ph[1]*v[2]-ph[2]*vx)
        nr=lambda a,b:np.sqrt(4*X*(1-X)*a**2+b**2/X); den=np.max(np.sqrt(1-X)*nr(ph[1],ph[2]))+1e-300
        return dict(vol=vol/(16*np.pi**2),G=(float(np.min(D['G'])),float(np.max(D['G']))),aV=float(np.max(np.sqrt(np.array(D['aV'])))),br=float(np.max(np.abs(br))/den),tail=float(np.max(np.abs(s.B[0]@c.reshape(s.nf,s.n)[0]))))
    def convert(s,c,o):
        """coefficients on another Disc with the same m and larger resolution"""
        u=c.reshape(s.nf,s.n); r=np.zeros((o.nf,o.n))
        for i,l in enumerate(s.lab):
            if l in o.lab: r[:s.nf,o.lab.index(l)]=u[:,i]
        return r.ravel()
def exactD(D,lam):
    """member D_electric(lambda): Gamma=w^2/lam, V^2=4y/(lam w), gamma_B=(w^2/lam)dx^2/(xy)+4 lam^2 x/w dth^2, x,y the coordinates of Section 4: conformal coordinate X=x/(x+..)"""
    return None
if __name__=='__main__':
    D=Disc(8,3,2); print('unknowns',D.N,'equations',D.resid(np.zeros(D.N)).shape); c=np.zeros(D.N); r=D.resid(c); print('AdS2xS3 residual',np.abs(np.array(r)).max())
    rng=np.random.default_rng(0)
    for t in range(4):
        u=np.array([rng.normal(size=D.nf)*0+rng.normal(size=D.nf)*.3/(1+l[0]+l[1])**1.5 for l in D.lab]).T.ravel(); t0=time.time(); c,f,k=D.solve(u); print('start',t,'res %.2e it %d'%(f,k),D.invariants(c) if np.isfinite(f) else '','%.1fs'%(time.time()-t0))
