# Same thin-Saturn comparison but with r0 = eps*min(R/sqrt(1+R^2), 1, PROPER distance to the horizon at theta=pi/2) instead of the coordinate distance
import sys; sys.path.insert(0,'<tmp>/ref1/authorcode')
import numpy as np, warnings, time
warnings.filterwarnings('ignore')
import scan_thin_saturn as A
from gg_entropy import kerr, delta, sstar_d
from multiprocessing import Pool
pi=np.pi; gx,gw=np.polynomial.legendre.leggauss(60)
def proper(rp,a,b,x):
    # int_{r+}^{r} sqrt(rho^2/Delta_r) dr, rho^2=r^2+b^2 (theta=pi/2), Delta_r=(r^2-x+)(r^2+x1..)/r^2 ; substitute r=r+ + u^2 (r-r+)
    y0=rp*rp; r1=np.sqrt(x)
    tot=0
    for t,w in zip((gx+1)/2,gw/2):
        # map log-graded: s in (0,1), r-r+ = (r1-r+)*s^2 ; for large r1/r+ use geometric split
        L=np.log1p((r1-rp)/rp); z=t*L; r=rp*np.exp(z*z/L); y=r*r        # r-r+ ~ z^2
        q=y+1+a*a+y0-b*b*(y0+a*a)*(1+y0)/(y0*(y+b*b))
        Dl=(y-y0)*q*(y+b*b)/y                         # Delta_r
        dr=r*2*z/L*L                                   # dr/dt
        tot=tot+w*np.sqrt((y+b*b)/Dl)*dr
    return tot
def sat(rp,sa,ea,sb,eb,y,eps,chi,s2):
    # copy of the author's formulas with r0 from the proper distance
    a=sa*(1-ea); b=1-eb; Xa=ea*(2-ea); opa=np.where(sa>0,1+a,ea); y0=rp**2; x=y0*(1+y)
    _,J1c,J2c,Sc,Tc,O1,O2=kerr(rp,a,b,ea,eb); J2c=J2c*sb; dc=delta(rp,ea,eb)
    m=(y0+a*a)*(y0+b*b)*(1+y0)/(2*y0); c=2*m/(x+b*b); c1=-c/(x+b*b)
    L2,L2x=-1+c/opa**2,c1/opa**2; Lp,Lpx=(x+a*a)/Xa-c*a/(Xa*opa),1/Xa-c1*a/(Xa*opa); pp,ppx=(x+a*a)/Xa+c*a*a/Xa**2,1/Xa+c1*a*a/Xa**2
    bb=b*b*(y0+a*a)*(1+y0)/y0; q=x+1+a*a+y0-bb/(x+b*b); qx=1+bb/(x+b*b)**2; D2=y0*y*q/Xa**2; D2x=(q+y0*y*qx)/Xa**2
    AA,B,C=D2x*pp+D2*ppx,D2x*Lp+D2*Lpx,D2x*L2+D2*L2x; disc=B*B-AA*C; sq=np.sqrt(np.maximum(disc,0)); out=[]
    dp=proper(rp,a,b,x)
    for root in (0,1):
        w=np.where(B>0,-C/(B+sq),(-B+sq)/AA) if root==0 else np.where(B>0,(-B-sq)/AA,-C/(B-sq))
        N=-(L2+2*w*Lp+w*w*pp); Kp=Lp+w*pp; ok=(disc>0)&(D2>0)&(N>0)&(1+w>0)&(Tc>0)
        R=np.sqrt(np.maximum(pp,0)); r0=eps*np.minimum(np.minimum(R/np.sqrt(1+R*R),1),dp)
        D=np.sqrt(np.maximum(D2,0)); sN=np.sqrt(np.maximum(N,1e-300)); T=sN/(4*pi*r0); F=D*sN/(8*T); Jr=D*Kp/(8*T*sN)
        Mr=2*F+(1+w)*Jr; Sr=F/T*(1+np.sqrt(1-chi**2))/2; J2r=s2*2*pi*chi*(r0/2)**2*D/sN
        dr=np.where(Jr>0,2*F+w*Jr,2*F+(2+w)*Jr)-np.abs(J2r)
        mis=lambda p,q:np.where(p*q<0,2*np.minimum(np.abs(p),np.abs(q)),0)
        dt=dc+dr+mis(J1c,Jr)+mis(J2c,J2r); bad=ok&~(dt>0); i=np.where(ok&(dt>0))[0]
        st=sstar_d(dt[i],(J1c+Jr)[i],(J2c+J2r)[i]) if len(i) else np.zeros(0)
        out.append((i,bad.sum(),np.stack([rp[i],a[i],b[i],x[i]/y0[i]-1,w[i],r0[i],dp[i],Sc[i],Sr[i],st,(st-Sc[i]-Sr[i])/Sr[i],O1[i],T[i],Tc[i],N[i],(Mr/np.maximum(delta(rp,ea,eb)+np.abs(J1c)+np.abs(J2c),1e-300))[i]],-1)))
    return out
NM='rp a b y w r0 dprop Sc Sr Sstar gain O1c Tr Tc N Mr/Ec'.split()
def run(z):
    n,seed,emin,emax=z; rng=np.random.default_rng(seed); s=A.sample(n,rng); s=list(s); 
    s[5]=np.where(rng.uniform(size=n)<.5,10**rng.uniform(-8,0,n),10**rng.uniform(-3,8,n))
    # concentrate half of the holes near Omega_1=1
    k=rng.uniform(size=n)<.4; s[0]=np.where(k,np.sqrt(1-s[2])*(1+10**rng.uniform(-6,-.5,n)*rng.choice([-1,1],n)),s[0]); s[0]=np.maximum(s[0],1e-4)
    eps=rng.uniform(emin,emax,n); chi=np.where(rng.uniform(size=n)<.8,0,rng.uniform(0,1,n)); o=sat(*s,eps,chi,rng.choice([-1,1],n))
    return sum(q[1] for q in o),np.concatenate([np.concatenate([q[2],eps[q[0]][:,None],chi[q[0]][:,None]],1) for q in o])
if __name__=='__main__':
    t=time.time()
    for emin,emax in ((.02,.03),(.09,.1),(.19,.2),(.29,.3)):
        with Pool(3) as p: o=p.map(run,[(60000,100+i,emin,emax) for i in range(6)])
        bad=sum(q[0] for q in o); r=np.concatenate([q[1] for q in o]); g=r[:,10]; nan=np.isnan(g).sum(); r=r[~np.isnan(g)]; g=r[:,10]
        near=r[:,3]<0.05
        print('eps %.2f-%.2f: n=%d, NaN %d, ok-but-delta<=0: %d, min gain %.3f; near-horizon (x/x+-1<0.05): n=%d min gain %.3f; min w %.2e   t=%.0f'%(emin,emax,len(r),nan,bad,g.min(),near.sum(),g[near].min() if near.any() else 9,r[:,4].min(),time.time()-t))
        print('   '+' '.join('%9s'%z for z in NM+['eps','chi']))
        for i in np.argsort(g)[:3]: print('   '+' '.join('%9.3g'%z for z in r[i]))
        if near.any():
            rr=r[near]
            for i in np.argsort(rr[:,10])[:2]: print('  N'+' '.join('%9.3g'%z for z in rr[i]))
