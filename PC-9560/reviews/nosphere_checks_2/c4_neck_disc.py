"""c4: disc-type surfaces (chi = 1).  X = {z>0} with the scalar-flat metric psi^4 delta, psi = 1 + m1/(2|x-x0|) + m2/(2|x+x0|), x0=(0,0,h), m1>=m2, so that R=0 and the
wall S={z=0} has H_S = 4 psi_z/psi^3 >= 0 for the normal into X.  Gamma_0 = sphere around the neck at x0.  Candidates: discs Sigma_lambda (domes over the neck) with
boundary on S, contact angle cos(gamma) = -lambda inside the region between D and Sigma.  We compute s^+(lambda)=|D|, G(lambda)=|Sigma|+lambda|D| and test
   G' = s^+,   -G'' >= u^2/Q(1),  Q(1) = 2 pi - 1/2 int |A|^2 + (1/sin) oint H_S,   u = length/sin,   and  -G'' >= u^2/(2 pi + max(H_S) u)."""
import numpy as np, sys
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss
def family(m1,m2,h,zs):
    def psi(r,z): return 1+m1/(2*np.hypot(r,z-h))+m2/(2*np.hypot(r,z+h))
    def dpsi(r,z):
        a=np.hypot(r,z-h); b=np.hypot(r,z+h)
        return -m1*r/(2*a**3)-m2*r/(2*b**3), -m1*(z-h)/(2*a**3)-m2*(z+h)/(2*b**3)
    def rhs(s,y):
        r,z,cr,cz,A,B=y; p=psi(r,z); pr,pz=dpsi(r,z); fr=1/r+4*pr/p; fz=4*pz/p; q=fr*cr+fz*cz
        F=2*np.pi*r*p**4
        dN=(1/r+2*pr/p)*(-cz)+2*pz/p*cr       # derivative of log(orbit radius r psi^2) in the Euclidean unit normal (-cz,cr)
        return [cr,cz,fr-q*cr,fz-q*cz,F,2*np.pi*r*2*dN*dN]        # |A|^2 dA = 2 (d_N log b)^2 psi^-4 * psi^4 dA_eucl
    ev=lambda s,y:y[1]; ev.terminal=True; ev.direction=-1
    x,w=leggauss(60); out=[]
    for z1 in zs:
        e=1e-4; k=2*dpsi(0.0,z1)[1]/psi(0.0,z1)
        sol=solve_ivp(rhs,(0,8),[e,z1+k*e*e/2,1.0,k*e,np.pi*e*e*psi(0,z1)**4,0.0],method='DOP853',rtol=1e-12,atol=1e-13,events=ev)
        if len(sol.t_events[0])==0: continue
        r,z,cr,cz,A,B=sol.y_events[0][0]; n=np.hypot(cr,cz); lam=-cr/n
        rr=r*(x+1)/2; sp=np.sum(w*2*np.pi*rr*psi(rr,0.0)**4)*r/2
        p=psi(r,0.0); l=2*np.pi*r*p*p; H=4*dpsi(r,0.0)[1]/p**3; H0=4*dpsi(0.0,0.0)[1]/psi(0.0,0.0)**3
        sg=np.sqrt(1-lam*lam); out.append((z1,lam,sp,A,l,H,sg,2*np.pi-0.5*B+H*l/sg,H0,r))
    return np.array(out)
ok=True
# (m1,m2,h, range of z1-h) with discs of contact parameter lambda in (0,1)
for m1,m2,h,a,b in ((1,1,.3,.40,.70),(1,1,.15,.30,.75),(1,1,.07,.25,.80),(1,.9,.3,.42,.68),(1,.95,.15,.32,.75),(1,.99,.07,.27,.80)):
    T=family(m1,m2,h,h+np.linspace(a,b,57))
    lam=T[:,1]; G=T[:,3]+lam*T[:,2]; z=T[:,0]
    from scipy.interpolate import CubicSpline as CS
    dl=CS(z,lam)(z,1); dG=CS(z,G)(z,1); ds=CS(z,T[:,2])(z,1)
    sel=(lam>0.02)&(lam<0.99)&(dl<0); sel[:2]=False; sel[-2:]=False       # branch on which lambda decreases with the height
    u=T[:,4]/T[:,6]; mg=-ds/dl; Hm=np.maximum(T[:,5],T[:,8]); r1=(mg/(u*u/T[:,7]))[sel]; r2=(mg/(u*u/(2*np.pi+Hm*u)))[sel]; e=np.abs(dG/dl/T[:,2]-1)[sel].max()
    good=r1.min()>1-1e-3 and r2.min()>1-1e-3 and e<1e-2; ok&=bool(good)
    iso=(T[:,4]**2/(3*np.pi*T[:,2]))[sel]
    print(f"m=({m1},{m2}) h={h}: {sel.sum()} discs, lambda {lam[sel].min():.3f}..{lam[sel].max():.3f}, |D| {T[sel,2].min():.1f}..{T[sel,2].max():.1f}, |Sigma| {T[sel,3].min():.1f}..{T[sel,3].max():.1f}, H_S>= {min(T[sel,5].min(),T[sel,8].min()):.3f}")
    print(f"      |G'/s^+ -1| <= {e:.1e};  (-G'')/(u^2/Q(1)) in [{r1.min():.4f},{r1.max():.3f}];  (-G'')/(u^2/(2pi+max H u)) >= {r2.min():.4f};  l^2/(3 pi |D|) in [{iso.min():.3f},{iso.max():.3f}] (>=1 would be (h2))  {'ok' if good else 'FAIL'}")
print('ALL OK' if ok else 'FAILURES'); sys.exit(0 if ok else 1)
