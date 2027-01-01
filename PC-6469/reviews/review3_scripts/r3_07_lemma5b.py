"""Lemma 5(b): directional derivative of S*_K at fixed (E,J2), with noise control (step h and 2h must agree), plus exact envelope value -Omega_1*/T* from the seed hole."""
import numpy as np, sys
sys.path.insert(0,'reviews/review3_scripts/code_snapshot'); from gg_entropy import sstar_d, kerr
np.seterr(all='ignore'); pi=np.pi; rng=np.random.default_rng(11); n=9000
d=10**rng.uniform(-4,4,n); J1=10**rng.uniform(-4,5,n); J2=np.where(rng.uniform(size=n)<.4,0,10**rng.uniform(-4,5,n)); h=1e-4*np.minimum(d,J1)
s0,ph,sd=sstar_d(d,J1,J2,True); s1=sstar_d(d-h,J1+h,J2); s2=sstar_d(d-2*h,J1+2*h,J2); D=(s1-s0)/h; D2=(s2-s0)/(2*h); noise=1e-12*s0/h; ok=np.isfinite(D)&np.isfinite(D2)&(abs(D-D2)<.02*(1+abs(D)))&(noise<.01)&(h>1e-9*np.maximum(J1,J2))
r,ea,eb=sd.T; big=J1>=J2; T=kerr(r,1-ea,1-eb,ea,eb); Oa,Ob=T[5],T[6]; Om1=np.where(big,Oa,Ob); env=-Om1/T[4]
for nm,c,t in (('J2=0',J2==0,pi),('J2>0',J2>0,2*pi)):
    q=ok&c; print(nm,'n=%d'%q.sum(),'min dS*/dJ1*T0 = %.6f'%(D[q].min()/t),' min of -Omega1*/T* times T0 (exact envelope) = %.6f'%(np.nanmin(env[c])/t),' max |FD-envelope|/(1+|env|) = %.2e'%np.nanmax(abs(D-env)[q]/(1+abs(env[q]))),'phases',dict(zip(*[x.tolist() for x in np.unique(ph[q],return_counts=True)])))
