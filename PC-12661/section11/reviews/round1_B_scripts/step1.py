# rho_bar' on O' = {Re zeta>=0} minus |zeta-2|<1 (Dirichlet), |zeta-+3i|<1 (Neumann): collocation with Laurent terms
import numpy as np
M=60; K=400
t=2*np.pi*(np.arange(K)+0.5)/K
def basis(z):
    # returns list of (h, h') for unknowns a0,a_n (real), b_n
    out=[]
    out.append((np.log(z-2)-np.log(z+2),1/(z-2)-1/(z+2)))
    for n in range(1,M+1):
        s=(-1)**n
        out.append(((z-2)**(-n)-s*(z+2)**(-n), -n*(z-2)**(-n-1)+s*n*(z+2)**(-n-1)))
    for n in range(1,M+1):
        c=1.0 if n%2 else 1j
        out.append((c*(z-3j)**(-n)+np.conj(c)*(z+3j)**(-n), -n*c*(z-3j)**(-n-1)-n*np.conj(c)*(z+3j)**(-n-1)))
    return out
z1=2+np.exp(1j*t); z2=3j+np.exp(1j*t)
B1=basis(z1); B2=basis(z2)
A=np.vstack([np.array([b[0].real for b in B1]).T, np.array([(b[1]*np.exp(1j*t)).real for b in B2]).T])
rhs=-np.concatenate([z1.real,(np.exp(1j*t)).real])
x,res,rk,sv=np.linalg.lstsq(A,rhs,rcond=1e-14)
print('max boundary residual %.2e'%abs(A@x-rhs).max())
def h(z,d=0):
    B=basis(z); r=(z if d==0 else np.ones_like(z))+0j
    for c,b in zip(x,B): r=r+c*b[d]
    return r
print('rho>0 inside (sample):',min(h(np.array([a+1j*b for a in np.linspace(.01,8,80) for b in np.linspace(-8,8,161) if abs(a+1j*b-2)>1.001 and abs(a+1j*b-3j)>1.001 and abs(a+1j*b+3j)>1.001])).real)>0)
print('oddness/symmetry check', abs(h(np.array([-0.3+1.1j]))+np.conj(h(np.array([0.3+1.1j]))))[0], abs(h(np.array([0.3-1.1j]))-np.conj(h(np.array([0.3+1.1j]))))[0])
# critical points: Newton from many starts, keep those in closed O'
def hp(z): return h(z,1)
pts=set()
for a in np.linspace(0.0,5,41):
    for b in np.linspace(-6,6,81):
        z=a+1j*b
        if min(abs(z-2),abs(z-3j),abs(z+3j))<0.98: continue
        zz=np.array([z])
        ok=True
        for it in range(60):
            f=hp(zz)[0]; e=1e-6; df=(hp(zz+e)[0]-hp(zz-e)[0])/(2*e)
            if abs(df)<1e-14: ok=False;break
            st=f/df; 
            if abs(st)>0.5: st*=0.5/abs(st)
            zz=zz-st
            if abs(st)<1e-13: break
        z=zz[0]
        if ok and abs(hp(zz)[0])<1e-9 and z.real>-1e-6 and min(abs(z-2),abs(z-3j),abs(z+3j))>1-1e-6 and abs(z)<30: pts.add((round(z.real,7)+0.0,round(z.imag,7)+0.0))
for p in sorted(pts):
    z=p[0]+1j*p[1]; e=1e-5; d2=(hp(np.array([z+e]))[0]-hp(np.array([z-e]))[0])/(2*e)
    where='sigma' if min(abs(z-3j),abs(z+3j))<1+1e-5 else ('Gamma' if (p[0]<1e-6 or abs(abs(z-2)-1)<1e-5) else 'interior')
    print('critical point zeta=%.6f%+.6fi  %s  |h\'\'|=%.4f  rho_bar=%.6f'%(p[0],p[1],where,abs(d2),h(np.array([z]))[0].real))
# argument principle for h' on the doubled plane domain: big circle minus the 4 small ones (slightly outside sigma: use double count)
def wind(f):
    a=np.unwrap(np.angle(f)); return (a[-1]-a[0])/(2*np.pi)
tt=np.linspace(0,2*np.pi,20001)
W=wind(hp(12*np.exp(1j*tt)))-sum(wind(hp(c0+(1-1e-3 if abs(c0.imag)>1 else 1)*np.exp(1j*tt))) for c0 in (2+0j,-2+0j,3j,-3j))
print('zeros of h\' in the r-doubled domain (circles around +-3i shrunk by 1e-3 to include sigma): %.4f'%W)
print('prediction 2 sum k_i + sum k_j = 2-2chi+N = 2-0+2 = 4: one interior (x1) + 2 on sigma')
