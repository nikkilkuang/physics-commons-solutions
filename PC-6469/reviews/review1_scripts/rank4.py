# I9: in the rank-4 region a single thin ring in the plane 1 can only replace the J1-gas. Compare S*_K(q) with sup_t S_K(q-(t,t,0)).
import sys; sys.path.insert(0,'<tmp>/ref1/authorcode')
import numpy as np, warnings; warnings.filterwarnings('ignore')
from gg_entropy import sstar_d,_bh,kerr,delta
from scipy.optimize import brentq
def SK(d,J1,J2):            # bare Kerr hole at (delta,J1,J2), no gas, any Omega (vectorised)
    d,J1,J2=[np.array(z,float) for z in np.broadcast_arrays(d,J1,J2)]; s,r,ea,eb,ok=_bh(d,np.maximum(J1,J2),np.minimum(J1,J2)); return np.where(ok,s,np.nan)
# smallest delta of any Kerr-AdS5 hole with J2 = 5 (random holes; a may have either sign -> use |a|)
def dmin(J2,n=400000,seed=0):
    rng=np.random.default_rng(seed); r=10**rng.uniform(-4,1,n); ea=10**rng.uniform(-4,0,n); a=1-ea
    a[:n//4]=0; ea[:n//4]=1
    # solve J2=pi b m/(2 Xa Xb^2) for b by bisection in log(1-b)
    lo=np.full(n,-40.); hi=np.full(n,-1e-12); Xa=ea*(2-ea)
    for _ in range(80):
        mid=(lo+hi)/2; eb=np.exp(mid); b=1-eb; m=(r*r+a*a)*(r*r+b*b)*(1+r*r)/(2*r*r); up=np.pi*b*m/(2*Xa*(eb*(2-eb))**2)>J2; lo=np.where(up,mid,lo); hi=np.where(up,hi,mid)
    eb=np.exp((lo+hi)/2); b=1-eb; T=r*(1+r*r)*(1/(r*r+a*a)+1/(r*r+b*b))-1/r; d=delta(r,ea,eb); d[T<0]=np.inf; i=np.argmin(d); return d[i],r[i],a[i],b[i]
for J2 in (5.,1.,.3): print('J2=%g: min delta over all holes with this J2 = %.4f at r=%.2g a=%.3g b=%.4f'%((J2,)+dmin(J2)))
for d,J1,J2 in ((1.,5.,5.),(2.5,30.,5.),(3.,8.,5.),(.5,3.,.2),(1.,5.,.5),(.3,2.,.05)):
    st,ph,sd=sstar_d(np.array([d]),np.array([J1]),np.array([J2]),True); lo,hi=0.,J1*(1-1e-9); best=(np.nan,np.nan)
    for _ in range(6):
        t=np.linspace(lo,hi,1601); v=SK(d,J1-t,J2)
        if np.isnan(v).all(): break
        k=int(np.nanargmax(v)); best=(v[k],t[k]); lo,hi=t[max(k-1,0)],t[min(k+1,len(t)-1)]
    print('d=%.2f J=(%g,%g): phase %d S*=%.5f; bare hole %.5f; best hole + J1-carrier only: %.5f (t=%.3f), ratio to S* %.4f'%(d,J1,J2,ph[0],st[0],SK(d,J1,J2),best[0],best[1],best[0]/st[0]))
