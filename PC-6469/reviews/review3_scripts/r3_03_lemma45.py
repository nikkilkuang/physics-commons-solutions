"""Lemma 4 and Lemma 5 tested with own code: (i) lower bounds (3.1), tangent bounds (3.2),(3.3) against S*_K for random (d,J1,J2,T,S); (ii) kappa* bounds; (iii) directional derivative of S*_K in all phases,
incl. corners; (iv) upper semicontinuity / no jump of S*_K along lines of fixed (E,J2)."""
import numpy as np, sys
sys.path.insert(0,'reviews/review3_scripts/code_snapshot'); from gg_entropy import sstar_d
np.seterr(all='ignore'); pi=np.pi; rng=np.random.default_rng(7); n=12000
d=10**rng.uniform(-5,5,n); a=None
k=8*d/pi; q=np.sqrt((3+k)**2+4*k); a=2*k/((3+k)+q); Jh=pi*a*a/(4*(1-a)**2)
e1=8/((5+k)+q); Jh=pi*a*a/(4*e1**2); Sd=pi**2*a**1.5/(2*e1)
J1=Jh*(1+10**rng.uniform(-6,6,n)); J2=np.where(rng.uniform(size=n)<.3,0,J1*10**rng.uniform(-8,8,n))
S=sstar_d(d,J1,J2)
print('S*>=S(d): min ratio-1 %.2e'%np.nanmin(S/Sd-1),' (3.1) S(d)/bound min %.6f'%np.min(Sd/(pi*d*np.sqrt(2*d/(pi+2*d)))),' Jhat/bound max %.6f'%np.max(Jh/(16*d*d/(9*pi))),'nan',np.isnan(S).sum())
# Lemma 4: for any T, any S<=...: margin with W=d-TS. (3.2): S*-S >= (W-pi aT/8)/T for kappa>=2; (3.3) for kappa<2
T=10**rng.uniform(-3,3,n)/(2*pi); kap=2*pi*T; Sx=Sd*10**rng.uniform(-6,.5,n); W=d-T*Sx
x=(kap-np.sqrt(np.maximum(kap**2-4,0)))/2; aT=np.where(kap>=2,x*x,np.nan)
r1=np.where(kap>=2,(W-pi*aT/8)/T,pi*(W-(1/pi-T)*Sx-pi/8)); print('Lemma 4: min over samples of (S*-S-bound)/(S*+|bound|) = %.2e'%np.nanmin((S-Sx-r1)/(S+abs(r1))),'  a_T<=4/kappa^2:',np.nanmax(aT*kap**2/4))
# Lemma 5a corners
m=1500000; R=10**rng.uniform(-6,6,m); cap=np.minimum(R*R,1); A=cap*(1-10**rng.uniform(-12,0,m)); B=cap*(1-10**rng.uniform(-12,0,m)); A=np.where(rng.uniform(size=m)<.2,cap,A); B=np.where(rng.uniform(size=m)<.2,cap,B)
f=lambda r,a,b: r*(1+r*r)*(1/(r*r+a*a)+1/(r*r+b*b))-1/r
print('kappa* min (|Omega|<=1): %.6f ; with b=0: %.6f'%(f(R,A,B).min(),f(R,A,0*B).min()))
# Lemma 5b derivative
n=8000; d=10**rng.uniform(-4,4,n); J1=10**rng.uniform(-4,5,n); J2=np.where(rng.uniform(size=n)<.4,0,10**rng.uniform(-4,5,n)); h=1e-5*np.minimum(d,J1)
s0,ph,_=sstar_d(d,J1,J2,True); s1=sstar_d(d-h,J1+h,J2); D=(s1-s0)/h; ok=np.isfinite(D)&(h>1e-9*np.maximum(J1,J2))
for nm,c,t in (('J2=0',J2==0,pi),('J2>0',J2>0,2*pi)): print(nm,'min dS*/dJ1 / T0^-1 = %.6f'%(D[ok&c].min()/t),'max %.4g'%D[ok&c].max(),'phases',dict(zip(*np.unique(ph[ok&c],return_counts=True))))
# continuity along lines of fixed E,J2
worst=0
for _ in range(40):
    E=10**rng.uniform(-1,2); j2=rng.choice([0,rng.uniform(0,.45)])*E; g=np.linspace(1e-3,(E-j2)*(1-1e-3),1001); s=sstar_d(E-j2-g,g,np.full_like(g,j2)); ds=np.diff(s); worst=max(worst,np.nanmax(ds/(g[1]-g[0]))) 
print('S*_K along fixed (E,J2): largest upward slope %.3g (an upward jump would show as ~1000)'%worst)
