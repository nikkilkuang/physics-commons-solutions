"""T5: Prop.5 (|Omega_ring|>1), first law of the ring family at fixed hole, high-precision recheck of delicate cases"""
import numpy as np, mpmath as mp
from sat import *; np.seterr(all='ignore'); rng=np.random.default_rng(5); mp.mp.dps=60
for rp,a,b in ((.7,.3,.5),(1.3,-.8,.6),(.2,.05,0.)):
    x=np.array([rp*rp*(1+z) for z in (1e-9,.5,30)]); g=geom(rp,a,b,x); d,dx=D2(g,x,a,rp,b); print('D2 two ways',np.abs(((1+g['Y'])*g['Y']-g['lam']*x)[1:]/d[1:]-1).max(),' |K_h|^2 at horizon',K2(g,a,a*(1+rp*rp)/(rp*rp+a*a))[0][0])
n=3000000; rp=10**rng.uniform(-3,3,n); ea=10**rng.uniform(-7,0,n); a=rng.choice([-1,1],n)*(1-ea); b=1-10**rng.uniform(-7,0,n); y0=rp**2; T=hole(rp,np.abs(a),b,ea)['T']; k=T>0; x=y0*(1+10**rng.uniform(-6,9,n)); O=np.clip(np.where(rng.uniform(size=n)<.3,rng.choice([-1,1],n)*(1-10**rng.uniform(-9,0,n)),rng.uniform(-1,1,n)),-1,1)
g=geom(rp,a,b,x,ea); d,dx=D2(g,x,a,rp,b); v,vx=K2(g,a,O); f=(x-y0)*(dx/d+vx/v); ok=k&(v>0); print('(1) %d orbits |O|<=1 with K timelike: min (x-x+) dln[D2 K2]/dx = %.4f'%(ok.sum(),f[ok].min()))
def mpomega(rp,a,b,x):
    rp,a,b,x=[mp.mpf(float(z)) for z in (rp,a,b,x)]; y0=rp**2; X=1-a*a; m=(y0+a*a)*(y0+b*b)*(1+y0)/(2*y0); Y=(x+a*a)/X; l=2*m/((x+b*b)*X*X); lx=-l/(x+b*b); d=(1+Y)*Y-l*x; dx=(1+2*Y)/X-l-lx*x
    A=dx*(-Y-l*a*a)+d*(-1/X-lx*a*a); B=dx*l*a+d*lx*a; C=dx*(1+Y-l)+d*(1/X-lx)          # K2=(1+Y-l)+2 l a O-(Y+l a^2)O^2
    disc=B*B-A*C
    if disc<0: return []
    out=[]
    for s in (1,-1):
        o=(-B+s*mp.sqrt(disc))/A; k2=1+(1-o*o)*Y-l*(1-a*o)**2
        if k2>0: out.append((o,k2))
    return out
g,d,w1,w2=omegas(rp,a,b,x,ea); cnt=0; sus=[]
for nm,w in (('w1',w1),('w2',w2)):
    r=ringq(g,d,a,w,1e-3); ok=k&(r['k2']>0); cnt+=ok.sum(); ab=np.where(w>-1,w,-w-2); sus+=list(np.where(ok&(ab<1e-3))[0])
print('    equilibria in double precision: %d; candidates with |Omega|-1<1e-3: %d'%(cnt,len(sus)))
mn=9; nn=0
for i in sus[:4000]:
    for o,k2 in mpomega(rp[i],a[i],b[i],x[i]): mn=min(mn,abs(o)-1); nn+=1
print('    of these redone with 60 digits: %d roots, min |Omega|-1 = %s'%(nn,mp.nstr(mn,5)))
for rp_,a_,b_,x_ in ((.5,.2,.3,2.),(1.5,-.7,.4,400.),(.1,.0,.0,.05)):
    def q(x,r0,hc=0.):
        g,d,w1,w2=omegas(rp_,a_,b_,np.array([x])); o=[]
        for w in (w1,w2):
            r=ringq(g,d,a_,w,r0,hc)
            if r['k2'][0]>0 and w[0]>-1: o.append([r[z][0] for z in ('M','J','S','T','O','J2')])
        return o[0] if o else [np.nan]*6
    h=1e-5; p,m_,c=q(x_*(1+h),.01),q(x_*(1-h),.01),q(x_,.01); print('(2) first law residual/|dM| %.1e  Omega=%.4f'%((p[0]-m_[0]-c[3]*(p[2]-m_[2])-c[4]*(p[1]-m_[1]))/abs(p[0]-m_[0]),c[4]))
# (3) every equilibrium that double precision cannot decide (|Omega|-1 below 1e-7 relative to nothing safe, or negative) redone with 60 digits
low=[]; dec=0; mind=9
for nm,w in (('w1',w1),('w2',w2)):
    r=ringq(g,d,a,w,1e-3); ok=k&(r['k2']>0); ab=np.where(w>-1,w,-w-2); est=1/(3*g['Y'])            # leading size of |Omega|-1 at large radius ~ 1/(3R^2)
    bad=ok&((ab<=0)|(ab<.05*est)); low+=list(np.where(bad)[0]); dec+=(ok&~bad).sum(); mind=min(mind,ab[ok&~bad].min())
low=sorted(set(low)); mn=9; nr=0
for i in low:
    for o,k2 in mpomega(rp[i],a[i],b[i],x[i]): mn=min(mn,abs(o)-1); nr+=1
print('(3) decided in double precision: %d (min |Omega|-1 = %.2e); undecided: %d, redone with 60 digits: %d (%d roots), min |Omega|-1 = %s'%(dec,mind,len(low),len(low),nr,mp.nstr(mn,4)))
