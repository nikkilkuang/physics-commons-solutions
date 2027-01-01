"""r4: small numerical checks.
(1) Step 2 of Prop. 4.4: |W| - cos(g)*s = int_W (1+cos(g)<Z,N>) - cos(g) int_Omega div Z, Z = outward normal of G on the wall, N = normal of W out of Omega.
    G = {z > 0}, Omega = {z > 0} cut with an ellipsoid (tilted shift), Z = -eta(z) e_z, eta(0)=1.  The sign of the N-term is tested by also evaluating the wrong sign.
(2) numbers quoted in the changed passages: c_eps for eps = 0.1, J = 0;  (3.5/3) reserve for (h2) on S_sigma;  1/(4 pi - 0.2) in 4.4;  (4b) and (3e) thresholds.
(3) dependence of c_eps on eps (needed for the remark on what Theorem 4.1(i) still gives when r^3 sup|tr K| does not tend to 0).
"""
import os
for k_ in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ[k_]='1'
import numpy as np, math, sys
ok=True
def chk(n,c,e=''):
    global ok; ok&=bool(c); print(f'  {n:92s} {e} {"ok" if c else "FAIL"}')
A,B,Cc=1.0,0.7,1.3; h=0.45                                     # ellipsoid x^2/A^2+y^2/B^2+(z-h)^2/C^2 = 1
eta=lambda z: np.exp(-2*z*z)*(1+0.3*z); deta=lambda z: np.exp(-2*z*z)*(0.3-4*z*(1+0.3*z))
xg,wg=np.polynomial.legendre.leggauss(200); n=400; ph=2*np.pi*np.arange(n)/n
th0=math.acos(max(-1,-h/Cc)); th=(xg+1)/2*th0; wt=wg*th0/2      # polar angle from the top, down to z = 0
T,P=np.meshgrid(th,ph,indexing='ij')
nx,ny,nz=np.sin(T)*np.cos(P)*B*Cc,np.sin(T)*np.sin(P)*A*Cc,np.cos(T)*A*B; J=np.sin(T)*np.sqrt(nx**2+ny**2+nz**2); nn=np.sqrt(nx**2+ny**2+nz**2)
z=h+Cc*np.cos(T); I=lambda f: (f*J*wt[:,None]).sum()*2*np.pi/n
area=I(np.ones_like(T)); s=np.pi*A*B*(1-h*h/Cc**2)
zz=(xg+1)/2*(h+Cc); wz=wg*(h+Cc)/2; divint=(-deta(zz)*np.pi*A*B*(1-(zz-h)**2/Cc**2)*wz).sum()
ZN=-eta(z)*nz/nn
print('(1) lower semicontinuity identity')
for cg in (0.5,-0.499,0.97):
    lhs=area-cg*s; rhs=I(1+cg*ZN)-cg*divint; wrong=I(1-cg*ZN)-cg*divint
    chk(f'cos(gamma) = {cg:+.3f}: left {lhs:.10f}, right {rhs:.10f} (with the other sign {wrong:.6f})',abs(lhs-rhs)<1e-9); chk('   integrand >= 1-|cos gamma|',(1+cg*ZN).min()>=1-abs(cg)-1e-12)
print('(2) constants')
def ceps(eps,v=0.0):
    t0=(eps/8)**2/5; A0=2e12/t0**2; c1=12/(1-v); return (80*(12*(2*c1+12)*A0+49))**-.5      # in units 1/m_*
chk(f'c_eps(0.1, J=0) = {ceps(.1):.3e}/m_*  ("about 10^-13/m_*")',0.5e-13<ceps(.1)<2e-13)
chk('(h2) on S_sigma: ((1+x)^4)/3.5 <= 1/3 for a bi-Lipschitz constant 1+x with x <= 0.03',1.03**4/3.5<=1/3)
chk('3 pi*1.036e-9 < 1/4 and sqrt(2e-9)/2 < 1/2',3*math.pi*1.036e-9<.25 and math.sqrt(2e-9)/2<.5)
a=2*math.pi-math.sqrt(4*math.pi**2-1.01**2); chk(f'round sphere, l <= 1.01: smaller area <= {a:.4f} < 0.2 ; 4 pi-0.2 = {4*math.pi-.2:.3f} > 3.5 pi = {3.5*math.pi:.3f}',a<.2 and 4*math.pi-.2>3.5*math.pi)
print('(3) c_eps (units 1/m_*):',', '.join(f'eps={e}: {ceps(e):.2e}' for e in (.05,.1,.2,.2499)),'  c_eps/eps^2 =',', '.join(f'{ceps(e)/e**2:.3e}' for e in (.05,.1,.2)))
print('ALL PASS' if ok else 'FAILURE'); sys.exit(0 if ok else 1)
