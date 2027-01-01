"""A small neck (mouth of a handle or of the end) near a totally geodesic S (H_S = 0): u = 1+m/(2|x-p|)+m/(2|x+p|), S = {z=0}, R = 0.
T_2 = minimal sphere round p in z>0 (exists for every h>0 by the maximum principle, never touches S).
Table: h/m, distance(S,T_2)/sqrt(A), iso(S) = min l^2/|D| over centred discs ((h2): >= 3.5 pi = 10.996), priced quantities g(0)/A, g(0.7)/A, s(0.7)/A for the class of T_2
   (g(lambda) = least |Sigma|+lambda|D| among axisymmetric domes and the closed sphere).
Tests the mechanism of Step 4: with (h2) the priced surfaces have left S long before lambda = 1, so a sphere D u cap with |cap| << |D| cannot be almost minimizing."""
import numpy as np
from scipy.integrate import quad
src=open('reviews/nosphere_checks_1/k3_contact_threshold.py').read().split("print('  h/m")[0]; src=src.replace('(0,40)','(0,14)').replace('max_step=0.05','max_step=0.2').replace('rtol=1e-10,atol=1e-12','rtol=1e-9,atol=1e-11').replace('(0.01,30,400)','(0.02,20,70)').replace('limit=200,epsrel=1e-9','limit=80,epsrel=1e-7'); exec(src)
src2=open('reviews/nosphere_checks_1/k2_priced_domes.py').read().split("def run(")[0]
src2=src2.replace('(0,60)','(0,20)').replace('max_step=0.05','max_step=0.2').replace('rtol=1e-11,atol=1e-13','rtol=1e-9,atol=1e-11').replace('epsabs=1e-12,epsrel=1e-12,limit=200','epsabs=1e-9,epsrel=1e-9,limit=80'); ns={}; exec(src2,ns); dome=ns['shoot']
def sphere(h):
    g=lambda zb: closes(1.0,h,zb)
    zs=np.linspace(0.0,h*0.98,26); v=[g(z) for z in zs]
    for i in range(25):
        if v[i]<0<v[i+1]:
            lo,hi=zs[i],zs[i+1]
            for _ in range(30):
                mid=(lo+hi)/2
                if g(mid)<0: lo=mid
                else: hi=mid
            k,y=shoot_up(1.0,h,hi); return hi,y[3]
    return None
print('  h/m   z_b/h   A/m^2   dist(S,T2)/sqrt(A)   iso(S)  (h2)?   g(0)/A   g(0.7)/A   s(0.7)/A   lambda_max')
for h in (8.0,5.0,3.5,2.5,1.6,0.9,0.5,0.3):
    r=sphere(h)
    if r is None: print(h,'no sphere found'); continue
    zb,A=r; u,_=fields(1.0,h)
    d=quad(lambda z:u(0,z)**2,0,zb)[0]
    L=[x for x in (dome(1.0,h,h+q) for q in np.geomspace(0.05,2.5,45)) if x is not None and -np.pi<x['th']<0]
    def g(l):
        c=[(A,0.0)]
        # stationary domes at price l: interpolate where lambda(z0) crosses l
        lam=np.array([x['lam'] for x in L]); P=np.array([x['area'] for x in L]); S=np.array([x['s'] for x in L])
        for i in range(len(L)-1):
            if (lam[i]-l)*(lam[i+1]-l)<=0 and lam[i]!=lam[i+1]:
                t=(l-lam[i])/(lam[i+1]-lam[i]); c.append((P[i]+t*(P[i+1]-P[i])+l*(S[i]+t*(S[i+1]-S[i])),S[i]+t*(S[i+1]-S[i])))
        return min(c)
    i=iso(1.0,h); g0,g7=g(0.0),g(0.7)
    print('%5.2f %7.4f %8.3f %12.4f %14.3f   %s %9.4f %9.4f %9.4f %10.3f'%(h,zb/h,A,d/np.sqrt(A),i,'yes' if i>=3.5*np.pi else 'no ',g0[0]/A,g7[0]/A,g7[1]/A,max(x['lam'] for x in L) if L else np.nan))
