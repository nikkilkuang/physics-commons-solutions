#!/usr/bin/env python3
"""Thin black Saturns: thin ring (boosted black string, leading blackfold order) in the equatorial plane of an arbitrary
Kerr-AdS5 hole, compared with S*_Kerr at the same total charges.   G5=1, unit AdS radius.

Ring at r^2=x on theta=pi/2, generator K=L+w d_phi, L=d_t+d_phi, i.e. Omega_ring=1+w.  The spin parameter a of the hole is signed,
a<0 meaning counter-rotation, so Omega_ring>0 is no restriction.
  D=sqrt(-det h_(t,phi)), N=-K.K, F=D sqrt(N)/(8T), S_r=F/T, J_r=D(K.d_phi)/(8 T sqrt N), M_r-J_r=2F+w J_r, T=sqrt(N)/(4 pi r0)
  equilibrium: d(D^2 N)/dx=0 at fixed w:  A w^2+2B w+C=0.
S^2 spin chi (Kerr string): S_r -> S_r(1+sqrt(1-chi^2))/2, |J2_r|=2 pi chi mu^2 D/sqrt(N), mu=r0/2.
All differences E-|J| are formed analytically.   usage: scan_thin_saturn.py [n_samples] [n_proc] [seed]
"""
import sys, warnings, numpy as np
from multiprocessing import Pool
from gg_entropy import kerr, delta, sstar_d
warnings.filterwarnings('ignore'); pi=np.pi
NAMES='rp a b x w eps r0 chi Sc Sr Sstar gain O1c Tr Tc dtot J1 J2 Mr Jr KphiN N'.split()

def saturn_mp(rp,sa,ea,sb,eb,y,eps,chi,s2,root):
    """one equilibrium with 60 digits: returns (S*-S_c-S_r)/S_r"""
    import mpmath as mp; mp.mp.dps=60; rp,ea,eb,y,eps,chi=[mp.mpf(float(v)) for v in (rp,ea,eb,y,eps,chi)]; sa,sb,s2=int(sa),int(sb),int(s2); q=mp.sqrt; P=mp.pi
    a=sa*(1-ea); b=1-eb; Xa,Xb=1-a*a,1-b*b; y0=rp**2; x=y0*(1+y); m=(y0+a*a)*(y0+b*b)*(1+y0)/(2*y0)
    E=P*m*(2*Xa+2*Xb-Xa*Xb)/(4*Xa**2*Xb**2); J1c=P*a*m/(2*Xa**2*Xb); J2c=sb*P*b*m/(2*Xa*Xb**2); Sc=P**2*(y0+a*a)*(y0+b*b)/(2*Xa*Xb*rp)
    tt=lambda X:-(1+X)/Xa+2*m/((X+b*b)*Xa**2); tp=lambda X:-2*m*a/((X+b*b)*Xa**2); pp=lambda X:(X+a*a)/Xa+2*m*a*a/((X+b*b)*Xa**2); D2=lambda X:tp(X)**2-tt(X)*pp(X)
    A,B,C=[mp.diff(lambda X:D2(X)*g(X),x) for g in (pp,tp,tt)]; d=q(B*B-A*C); O=sorted([(-B+d)/A,(-B-d)/A],key=lambda o:abs(o-root))[0]; N=-(tt(x)+2*O*tp(x)+O*O*pp(x)); Kp=tp(x)+O*pp(x)
    R=q(pp(x)); r0=eps*min(R/q(1+R*R),1,(q(x)-rp)/q(1+x)); D=q(D2(x)); T=q(N)/(4*P*r0); F=D*q(N)/(8*T); Jr=D*Kp/(8*T*q(N)); Mr=2*F+O*Jr; Sr=F/T*(1+q(1-chi**2))/2; J2r=s2*2*P*chi*(r0/2)**2*D/q(N)
    J1,J2=J1c+Jr,J2c+J2r; dt=E+Mr-abs(J1)-abs(J2); return float((mp.mpf(float(sstar_d(float(dt),float(J1),float(J2))[0]))-Sc-Sr)/Sr),float(dt),float(O-1)

DROP=[]
def saturns(rp,sa,ea,sb,eb,y,eps,chi,s2):
    a=sa*(1-ea); b=1-eb; Xa=ea*(2-ea); opa=np.where(sa>0,1+a,ea); y0=rp**2; x=y0*(1+y)
    _,J1c,J2c,Sc,Tc,O1,O2=kerr(rp,a,b,ea,eb); J2c=J2c*sb; dc=delta(rp,ea,eb)
    m=(y0+a*a)*(y0+b*b)*(1+y0)/(2*y0); c=2*m/(x+b*b); c1=-c/(x+b*b)
    L2,L2x=-1+c/opa**2,c1/opa**2; Lp,Lpx=(x+a*a)/Xa-c*a/(Xa*opa),1/Xa-c1*a/(Xa*opa); pp,ppx=(x+a*a)/Xa+c*a*a/Xa**2,1/Xa+c1*a*a/Xa**2
    bb=b*b*(y0+a*a)*(1+y0)/y0; q=x+1+a*a+y0-bb/(x+b*b); qx=1+bb/(x+b*b)**2; D2=y0*y*q/Xa**2; D2x=(q+y0*y*qx)/Xa**2
    A,B,C=D2x*pp+D2*ppx,D2x*Lp+D2*Lpx,D2x*L2+D2*L2x; disc=B*B-A*C; sq=np.sqrt(np.maximum(disc,0))
    out=[]
    for root in (0,1):                                  # all roots with Omega_ring>0
        w=np.where(B>0,-C/(B+sq),(-B+sq)/A) if root==0 else np.where(B>0,(-B-sq)/A,-C/(B-sq))
        N=-(L2+2*w*Lp+w*w*pp); Kp=Lp+w*pp; ok=(disc>0)&(D2>0)&(N>0)&(1+w>0)&(Tc>0)
        R=np.sqrt(np.maximum(pp,0)); dist=(np.sqrt(x)-rp)/np.sqrt(1+x); r0=eps*np.minimum(np.minimum(R/np.sqrt(1+R*R),1),dist)
        D=np.sqrt(np.maximum(D2,0)); sN=np.sqrt(np.maximum(N,1e-300)); T=sN/(4*pi*r0); F=D*sN/(8*T); Jr=D*Kp/(8*T*sN)
        Mr=2*F+(1+w)*Jr; Sr=F/T*(1+np.sqrt(1-chi**2))/2; J2r=s2*2*pi*chi*(r0/2)**2*D/sN
        dr=np.where(Jr>0,2*F+w*Jr,2*F+(2+w)*Jr)-np.abs(J2r)
        mis=lambda p,q:np.where(p*q<0,2*np.minimum(np.abs(p),np.abs(q)),0)
        dt=dc+dr+mis(J1c,Jr)+mis(J2c,J2r); i=np.where(ok&(dt>0))[0]; DROP.extend(tuple(v[j] for v in (rp,sa,ea,sb*np.ones_like(rp),eb,y,eps*np.ones_like(rp),chi*np.ones_like(rp),s2*np.ones_like(rp)))+(1+w[j],) for j in np.where(ok&~(dt>0))[0])
        st=sstar_d(dt[i],(J1c+Jr)[i],(J2c+J2r)[i]) if len(i) else np.zeros(0)
        g=(st-Sc[i]-Sr[i])/Sr[i]
        out.append((i,np.stack([rp[i],a[i],(sb*b)[i],x[i],w[i],eps[i],r0[i],chi[i],Sc[i],Sr[i],st,g,O1[i],T[i],Tc[i],dt[i],(J1c+Jr)[i],(J2c+J2r)[i],Mr[i],Jr[i],Kp[i],N[i]],-1)))
    return out

def sample(n,rng):
    rp=10**rng.uniform(-3,2,n); ea=np.where(rng.uniform(size=n)<.6,10**rng.uniform(-5,0,n),1-10**rng.uniform(-3,0,n))
    eb=np.where(rng.uniform(size=n)<.4,1,np.where(rng.uniform(size=n)<.6,10**rng.uniform(-5,0,n),1-10**rng.uniform(-3,0,n)))
    return rp,rng.choice([-1,1],n),np.clip(ea,1e-6,1),rng.choice([-1,1],n),np.clip(eb,1e-6,1),10**rng.uniform(-3,8,n)

def run(a):
    n,seed=a; rng=np.random.default_rng(seed); s=sample(n,rng); chi=np.where(rng.uniform(size=n)<.7,0,rng.uniform(0,1,n))
    DROP.clear(); r=np.concatenate([o[1] for o in saturns(*s,10**rng.uniform(-4,np.log10(.3),n),chi,rng.choice([-1,1],n))]); return r,[saturn_mp(*z) for z in DROP]

def worst(a):
    """differential evolution for min gain at fixed eps (vectorised), chi=0"""
    eps,seed=a; rng=np.random.default_rng(seed); n=240; sa=rng.choice([-1,1]); lo=np.array([-3,-6,-6,-3.]); hi=np.array([2,0,0,8.])
    def f(P):
        P=np.clip(P,lo,hi); o=np.full(len(P),1e9); one=np.ones(len(P))
        for i,r in saturns(10**P[:,0],sa*one,10**P[:,1],one,10**P[:,2],10**P[:,3],eps*one,0*one,one): o[i]=np.fmin(o[i],np.where(np.isfinite(r[:,11]),r[:,11],1e9))
        return o
    P=rng.uniform(lo,hi,(n,4)); v=f(P)
    for _ in range(45):
        i,j,k=[rng.permutation(n) for _ in range(3)]; Q=np.where(rng.uniform(size=(n,4))<.8,P[np.argmin(v)]*.5+P[i]*.5+.7*(P[j]-P[k]),P); Q=np.clip(Q,lo,hi); u=f(Q); b=u<v; P[b]=Q[b]; v[b]=u[b]
    t=np.argmin(v); return eps,v[t],sa,P[t]

if __name__=='__main__':
    n=int(sys.argv[1]) if len(sys.argv)>1 else 240000; P=int(sys.argv[2]) if len(sys.argv)>2 else 12; s0=int(sys.argv[3]) if len(sys.argv)>3 else 0
    with Pool(P) as p:
        o=p.map(run,[(n//(4*P),s0+i) for i in range(4*P)]); r=np.concatenate([z[0] for z in o]); dropped=sum([z[1] for z in o],[]); w=p.map(worst,[(e,s0+100*k+i) for k,e in enumerate((.03,.1,.2,.3)) for i in range(6)],chunksize=1)
    ix={k:i for i,k in enumerate(NAMES)}; col=lambda k:r[:,ix[k]]
    print('equilibrium thin Saturns: %d (co- and counter-rotating); S* not converged: %d'%(len(r),np.isnan(col('Sstar')).sum())); r=r[~np.isnan(col('Sstar'))]
    print('min Omega_ring-1 = %.3e'%col('w').min()); print('J_r<0: %d cases; M_r<|J_r|: %d cases'%((col('Jr')<0).sum(),(col('Mr')<np.abs(col('Jr'))*(1-1e-12)).sum()))
    print('equilibria with E-|J1|-|J2| <= 0 in double precision, redone with 60 digits: %d'%len(dropped),'' if not dropped else ', smallest gain %.3f, smallest E-|J1|-|J2| %.2e, smallest Omega-1 %.2e'%tuple(min(z[k] for z in dropped) for k in range(3)))
    for lo,hi in ((0,.01),(.01,.03),(.03,.1),(.1,.2),(.2,.3)):
        k=(col('eps')>=lo)&(col('eps')<hi); print('  eps in [%.2f,%.2f): n=%d, min (S*-S_c-S_r)/S_r = %.3f'%(lo,hi,k.sum(),col('gain')[k].min()))
    print('smallest gain:'); print('  '+' '.join('%9s'%z for z in NAMES))
    for i in np.argsort(col('gain'))[:5]: print('  '+' '.join('%9.3g'%z for z in r[i]))
    print('differential evolution, worst case at fixed eps:')
    for e in (.03,.1,.2,.3):
        o=min((q for q in w if q[0]==e),key=lambda q:q[1]); print('  eps=%.2f: min gain %.4f at r+=%.3g a=%+.6f 1-b=%.3g x/r+^2-1=%.3g'%(e,o[1],10**o[3][0],o[2]*(1-10**o[3][1]),10**o[3][2],10**o[3][3]))
