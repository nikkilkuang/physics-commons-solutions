"""T13: corner limit R->inf, a->-1 at fixed lam=2m/(x(1+a)^2): |K|^2=(1-2lam)/3 , gain=[9s/8+3/(8s)]/(2 sqrt3 r0)-1 , s=sqrt(1-2lam), min 3/(8 r0)-1 at lam=1/3.  Checked against the full test-ring formulas (own code)."""
import numpy as np
from sat import *; from vecstar import vstar; np.seterr(all='ignore')
r0=.1; rp=1.; b=0.
for lam in (.02,.1,.25,1/3,.4,.45):
    x=1e10; ea=1e-5
    for _ in range(200): a=-(1-ea); m=(1+a*a)*(1+b*b); ea=np.sqrt(2*m/(x*lam))
    a=-(1-ea); X=np.array([x]); g,d,w1,w2=omegas(rp,np.array([a]),b,X,np.array([ea])); h=hole(rp,1-ea,b,ea,1-b); q0=X+1+a*a+rp*rp; d=(X-rp*rp)*q0/g['X']**2
    for w in (w1,w2):
        r=ringq(g,d,np.array([a]),w,np.array([r0]))
        if not (r['k2'][0]>0 and w[0]>-1): continue
        J=r['J']; J1c=-h['J1']; dt=h['d']+r['MmJ']+2*np.minimum(h['J1'],J); S,ph=vstar(dt,J1c+J,np.zeros(1)); s=np.sqrt(1-2*lam); print('lam=%.3f |K|^2=%.5f (formula %.5f)  gain=%.4f (formula %.4f)  S_c/S_r=%.1e'%(lam,r['k2'][0],(1-2*lam)/3,((S-h['S']-r['S'])/r['S'])[0],(9*s/8+3/(8*s))/(2*np.sqrt(3)*r0)-1,h['S']/r['S'][0]))
