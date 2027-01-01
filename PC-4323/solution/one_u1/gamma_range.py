#!/usr/bin/env python3
"""[N] Range of the warp factor Gamma (normalisation F = -1/Gamma, e = 1) for the horizons of Theorem 3, from the stored approximate solutions one_u1/data/ubar_n*.json, (10.1), (10.2): Gamma = e^t cosh r.
Values on a grid in double precision; the exact solutions differ from the approximate ones by less than 1e-6 in t and r (Section 10.5).  Used only in Remark 1 of Section 17; the numbers quoted there are compared at the end (last line ALL OK, exit status 0).   usage: python3 gamma_range.py"""
import json,os,sys,numpy as np
from scipy.special import gammaln
H=os.path.dirname(os.path.abspath(__file__)); u=np.linspace(0,np.pi/2,1601); X=np.cos(u)**2; Y=np.sin(u)**2; T=np.linspace(0,np.pi,241); z=X-Y; out=[]
for n in range(2,17):
    d=json.load(open(os.path.join(H,'data/ubar_n%d.json'%n))); f={}
    for nm in 'tr':
        s=np.zeros((len(X),len(T)))
        for j,v in d[nm].items():
            j=int(j); a,b=j,j*n; pre=X**(b/2)*Y**(a/2); p0,p=np.zeros_like(X),pre.copy(); g=np.zeros_like(X)      # Jacobi polynomials P_l^(a,b)(x-y), multiplied by x^(b/2) y^(a/2)
            for l,c in enumerate(v):
                g+=float.fromhex(c)*np.exp((gammaln(l+a+b+1)+gammaln(l+1)-gammaln(l+a+1)-gammaln(l+b+1))/2)*p; q=l+1
                if q==1: p0,p=p,((a+1)+(z-1)*(a+b+2)/2)*p
                else: h=2*q+a+b; p0,p=p,((h-1)*(h*(h-2)*z+a*a-b*b)*p-2*(q+a-1)*(q+b-1)*h*p0)/(2*q*(q+a+b)*(h-2))
            s+=np.outer(g,np.cos(j*T))
        f[nm]=s
    G=np.exp(f['t'])*np.cosh(f['r']); i,k=np.unravel_index(G.argmin(),G.shape); i2,k2=np.unravel_index(G.argmax(),G.shape)
    out.append((G.min(),G.max(),G.max()/G.min())); print('n = %2d   min Gamma = %.4f (x = %.3f, theta = %.2f)   max Gamma = %.4f (x = %.3f, theta = %.2f)   ratio %.4f'%(n,G.min(),X[i],T[k],G.max(),X[i2],T[k2],out[-1][2]))
r=[o[2] for o in out]; near=lambda a,b,d: bool(abs(a-b)<=.5*10.**-d*(1+1e-9))
ok=[near(out[0][0],3.994,3),near(out[0][1],5.519,3),near(r[0],1.382,3),near(r[-1],15.75,2),bool(all(a<b for a,b in zip(r,r[1:])))]
print('numbers of Section 17, Remark 1: n = 2: 3.994 to 5.519, ratio 1.382; n = 16: 15.75; the ratio increases with n:',ok); print('ALL OK' if all(ok) else 'FAILED'); sys.exit(0 if all(ok) else 1)
