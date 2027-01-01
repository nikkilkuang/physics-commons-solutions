"""Random-start search for static horizons with e=1 on S^3 invariant under K=p d/dphi1+q d/dphi2 (no fixed points), conformal gauge on the orbit surface (no use of the truncation |K|^2+A(K)^2=const).
Unknowns: phi=ln Gamma, v=ln V, sigma, alpha (functions of x and vt=q phi1-p phi2, even in vt; with CHIR=1, see below, vt=q phi1+p phi2) and the constant k0;  gamma_B = 4 exp(2 sigma) ghat, ghat=dx^2/(4xy)+(xy/L^2)dvt^2, L=p y+q x."""
import os
os.environ.setdefault('OMP_NUM_THREADS','1'); os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np, jax, jax.numpy as jnp, sys, time, pickle
jax.config.update('jax_enable_x64',True)
from numpy.polynomial import legendre as Lg
from zsearch import Disc
SGN=float(os.environ.get('CHIR','-1'))   # -1 (default): K = p d/dphi1 + q d/dphi2 (k0 < 0);  CHIR=1: K = p d/dphi1 - q d/dphi2 (k0 > 0)
class PQ(Disc):
    def __init__(s,p,q,NR,NK,dy=True,over=1.5):
        s.p,s.q,s.NR,s.NK,s.dy=p,q,NR,NK,dy; s.nf=4 if dy else 3
        nx=int(over*(NR+1+NK*(p+q)/4))+4; nt=2*NK+4
        t,w=np.polynomial.legendre.leggauss(nx); x=(t+1)/2; th=(np.arange(nt)+.5)*np.pi/nt
        X,TH=[u.ravel() for u in np.meshgrid(x,th,indexing='ij')]; s.X,s.TH=X,TH; W=np.repeat(w,nt); s.W=np.sqrt(W/W.sum()); Y=1-X; L=p*Y+q*X; s.L=L
        cols=[]; s.lab=[]
        for k in range(NK+1):
            a,b=p*k/2,q*k/2
            for j in range(max(3,NR+1-(k*(p+q))//4)):
                c=np.zeros(j+1); c[j]=1; P=Lg.legval(2*X-1,c); P1=2*Lg.legval(2*X-1,Lg.legder(c)) if j else 0*X; P2=4*Lg.legval(2*X-1,Lg.legder(c,2)) if j>1 else 0*X
                f=X**a*Y**b*((a+b)**(a+b)/(a**a*b**b) if k else 1); l1=a/X-b/Y; l2=-a/X**2-b/Y**2; f1=f*l1; f2=f*(l1*l1+l2)
                v=f*P; vx=f1*P+f*P1; vxx=f2*P+2*f1*P1+f*P2; C=np.cos(k*TH); Sg=np.sin(k*TH)
                lap=4*(X*Y*vxx+(1-2*X)*vx)-L**2/(X*Y)*k*k*v-4*X*Y*(q-p)/L*vx        # Laplacian of ghat
                cols.append(np.array([v*C,vx*C,-k*v*Sg,lap*C])); s.lab.append((k,j))
        s.B=np.array(cols).transpose(1,2,0); s.n=len(cols); s.N=s.nf*s.n+1
        X_,Y_,L_=jnp.array(X),jnp.array(Y),jnp.array(L); B=jnp.array(s.B); w2=jnp.array(s.W**2); R=16*p*q/L_**2-4*(p+q)/L_
        def ip(f,g): return 4*X_*Y_*f[1]*g[1]+L_**2/(X_*Y_)*f[2]*g[2]
        def resid(c,xi=1.0,full=False):
            u=c[:-1].reshape(s.nf,s.n); F=[[B[i]@u[f] for i in range(4)] for f in range(s.nf)]; ph,v,sg=F[:3]; al=F[3] if s.dy else [0*X_]*4
            k0=SGN*c[-1]; G=jnp.exp(ph[0]); rho=4*jnp.exp(2*sg[0]); V2=jnp.exp(2*v[0]); XX=k0-3*al[0]**2; aV=al[0]**2/V2; da2=ip(al,al)/V2; XV=XX/V2
            pv=[ph[i]+v[i] for i in range(4)]; pmv=[ph[i]-v[i] for i in range(4)]
            F1=ph[3]+ip(ph,pv)+rho*(2/G-2/G**2-4*aV/G**2)-da2
            F2=v[3]+ip(v,pv)+rho*(-XV**2/2+.5-2*aV)/G**2+da2
            F3=al[3]+ip(pmv,al)+rho*al[0]*(-2*XV+4*xi)/G**2
            F4=-(R-2*sg[3])-.5*ip(ph,ph)-2*ip(ph,v)+da2/2+rho*((1.5*XV**2+2.5+14*aV)/G**2-2/G)
            kap=XX/(G*V2*jnp.exp(v[0])); E=jnp.sum(w2*kap*rho/(2*L_))*p*q-SGN
            if full: return dict(F1=F1,F2=F2,F3=F3,F4=F4,G=G,rho=rho,V2=V2,aV=aV,ph=ph,v=v,sg=sg,al=al,k0=k0,E=E)
            w=jnp.array(s.W); return jnp.concatenate([w*F1,w*F2,w*F4]+([w*F3/2] if s.dy else [])+[jnp.array([3*E])])
        s.resid=jax.jit(resid); s.jac=jax.jit(jax.jacfwd(resid)); s.full=lambda c,xi=1.0:resid(c,xi,True)
    def start(s,rng,amp,dec):
        p,q=s.p,s.q; u=rng.normal(size=(s.nf,s.n))*amp/np.array([(1+l[0]+l[1])**dec for l in s.lab])[None,:]; i0=s.lab.index((0,0)); i1=s.lab.index((0,1))
        u[1,i0]+=np.log(2*np.sqrt((p*p+q*q)/2)); return np.append(u.ravel(),4*p*q*np.exp(.3*rng.normal()))
    def invariants(s,c,xi=1.0):
        D={k:(np.array(v) if not isinstance(v,list) else [np.array(t) for t in v]) for k,v in s.full(c,xi).items()}; w2=s.W**2; X=s.X; Y=1-X; V=np.sqrt(D['V2'])
        vol=4*np.pi**2*np.sum(w2*V*D['rho']/(2*s.L)); ph,v,al=D['ph'],D['v'],D['al']; br=2*s.L*(ph[1]*v[2]-ph[2]*v[1]); nr=lambda f:np.sqrt(4*X*Y*f[1]**2+s.L**2/(X*Y)*f[2]**2)
        m2=D['V2']+al[0]**2
        return dict(vol=float(vol/(16*np.pi**2)),G=(float(D['G'].min()),float(D['G'].max())),aV=float(np.sqrt(D['aV'].max())),br=float(np.abs(br).max()/(1e-300+np.max(nr(ph))*np.max(nr(v)))),mc=float((m2.max()-m2.min())/m2.mean()),k0=float(D['k0']),tail=float(np.max(np.abs(s.B[0]@c[:-1].reshape(s.nf,s.n)[0]))))
    def convert(s,c,o):
        u=c[:-1].reshape(s.nf,s.n); r=np.zeros((o.nf,o.n))
        for i,l in enumerate(s.lab):
            if l in o.lab: r[:s.nf,o.lab.index(l)]=u[:,i]
        return np.append(r.ravel(),c[-1])
if __name__=='__main__':
    os.sched_setaffinity(0,{max(os.sched_getaffinity(0))})
    # curvature formula test
    import sympy as sp
    x,p,q=sp.symbols('x p q',positive=True); L=p*(1-x)+q*x; E=1/(2*sp.sqrt(x*(1-x))); G=sp.sqrt(x*(1-x))/L; Kc=-sp.diff(sp.diff(G,x)/E,x)/(E*G); print('R formula',sp.simplify(2*Kc-(16*p*q/L**2-4*(p+q)/L)))
    rng=np.random.default_rng(0)
    for (P,Q) in ((1,1),(2,1),(3,1)):
        D=PQ(P,Q,8,3); print(P,Q,'unknowns',D.N)
        for t in range(6):
            u=D.start(rng,.3,1.2); t0=time.time(); c,f,k=D.solve(u,it=100,maxamp=200); print('  start',t,'res %.2e it %d'%(f,k),D.invariants(c) if np.isfinite(f) else '','%.1fs'%(time.time()-t0))
