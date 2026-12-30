"""Numerical test of (I3), decay through the forbidden interval J_w, as w -> 0 (used in Sections 10 and 12). usage: test_forbidden.py [m, default 0]
m = 0: J_w = [log(64|w|), log(1/(16|w|))], gamma = 3/2;  m != 0: J_w = [log 64, log(1/(16|w|))], gamma = 4/3.
Printed: sup over y < y' in [a0,b0] of |K_l(y,y')| exp(gamma d(y,y')) / (N^4 w^3 w'^3), d = length of the part of [y,y'] in J_w (must stay bounded);
the plain ratio without the weights on the core points |k| <= |m|+1 (should be O(1)); and, as a control, |K| exp(g |J_w|) between the two ends of J_w for g = l+1/2 (must level off: this is
the true exponent) and g = l+0.6 (must grow by the factor 10^0.2 = 1.58, or its square 2.51 if m = 0, from column to column).
For m != 0 also the minimum of lambda_l-k^2 on J_w, to be compared with the lower bound 2.23 > 16/9 in the proof."""
import sys,numpy as np
from radial import kernel_columns,eig
m=int(sys.argv[1]) if len(sys.argv)>1 else 0; gam=1.5 if m==0 else 4/3
for s in (1,-1):
  for k in (0,2):
    for sg in (1,-1):
      out=[]; low=[]
      for e in (1e-4,1e-6,1e-8,1e-10):
        w=sg*e; ell=max(abs(m),1)+k; N=1+ell+abs(w); T=300.*N*N; a0,b0=np.log(abs(2*w-m)/T),np.log(T/e)
        l,r=np.log(64*e) if m==0 else np.log(64),np.log(1/(16*e)); ys=np.sort(np.concatenate([np.linspace(a0,b0,500),[l,r]])); il,ir=np.argmin(abs(ys-l)),np.argmin(abs(ys-r))
        uL,dL,uR,dR,W,sp,lam,N,_=kernel_columns(m,s,k,w,ys); K=np.abs(np.outer(uL,uR)/W)
        c=np.clip(ys,l,r); d=c[None,:]-c[:,None]; wt=1+np.minimum(np.abs(ys),np.minimum(ys-a0,b0-ys)); U=np.triu(np.ones_like(K))>0
        kk=lambda y:w*np.exp(y)+2*w+(2*w-m)*np.exp(-y); kr=np.abs(kk(ys)); core=np.outer(kr<=abs(m)+1,kr<=abs(m)+1)&U
        low.append((lam-kk(np.linspace(l,r,2001))**2).min())
        R=lambda g,M,den: (K*np.exp(g*d)/den)[M].max()
        out.append('%.0e: %.2e / %.3f / %.4f / %.3f'%(e,R(gam,U,N**4*np.outer(wt,wt)**3),R(gam,core,1.0),K[il,ir]*np.exp((ell+.5)*(r-l)),K[il,ir]*np.exp((ell+.6)*(r-l))))
      print('m=%d s=%+d l=%d sign %+d  |w|: weighted / core / ends(l+1/2) / ends(l+0.6):  '%(m,s,ell,sg)+' ; '.join(out)+('' if m==0 else ' ; min(lambda-k^2) = %.4f'%min(low)),flush=True)
# the elementary bound of the proof, exact at its worst case l = 1, |w| = 1/1024, and its monotonicity in l
from fractions import Fraction as F
B=lambda l,w:(l+F(1,2))**2-2*(l+1)*w-(F(1,16)+2*w+(l+2*w)/64)**2
w0=F(1,1024); ok=B(1,w0)>F(223,100) and all(B(l+1,w0)>B(l,w0) for l in range(1,200)) and all(B(l,w0*j/16)>=B(l,w0) for l in range(1,50) for j in range(17))
print('lower bound for lambda_l-k^2, m != 0, l = 1, |w| = 1/1024: %.4f  increasing in l, decreasing in |w|: %s'%(float(B(1,w0)),'PASS' if ok else 'FAIL'))
