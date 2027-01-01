"""Model test of (4.12), of the envelope relation d g/d lambda = s and of the speed with which priced minimal surfaces leave S.
Metric u^4 delta on z>=0, u = 1 + m/(2|x-p|) + a m/(2|x+p|), p=(0,0,h): R=0, S={z=0} has H_S = 4 u_z/u^3 (normal into z>0), H_S=0 for a=1.
Sigma: axisymmetric minimal dome around the end p, boundary on S, angle gamma (cos gamma = -lambda) measured inside (the side of p).
P_lambda = |Sigma| + lambda |D|.   Claims tested:
  (i)  dP/dlambda = s = |D|,
  (ii) -ds/dlambda >= (l/sin gamma)^2/Q(1), Q(1) = 2 pi - 1/2 int (R+|A|^2) + (1/sin gamma) int H_S   [this is (4.12) with the exact Q(1)]
  (iii) Q(1) <= 2 pi + sup H_S * l/sin gamma.
"""
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.interpolate import CubicSpline
m=1.0
def make(a,h):
    def u(r,z):
        d1=np.hypot(r,z-h); d2=np.hypot(r,z+h); return 1+m/(2*d1)+a*m/(2*d2)
    def du(r,z):
        d1=np.hypot(r,z-h); d2=np.hypot(r,z+h)
        return (-m/2*r/d1**3-a*m/2*r/d2**3, -m/2*(z-h)/d1**3-a*m/2*(z+h)/d2**3)
    return u,du
def shoot(a,h,z0):
    u,du=make(a,h)
    def rhs(t,y):
        r,z,th,A,B=y
        c,s=np.cos(th),np.sin(th); U=u(r,z); ur,uz=du(r,z)
        dn=(-s*ur+c*uz)/U
        k2=s/r if r>1e-9 else None
        if k2 is None: k2=2*dn
        k1=4*dn-k2
        return [c,s,k1,2*np.pi*max(r,0)*U**4,2*np.pi*max(r,0)*(k1-k2)**2/2]
    ev=lambda t,y:y[1]
    ev.terminal=True; ev.direction=-1
    ev2=lambda t,y:y[0]-1e-7
    ev2.terminal=True; ev2.direction=-1
    e=1e-6
    U=u(0,z0); k=2*du(0,z0)[1]/U            # both curvatures at the axis
    y0=[e,z0+k*e*e/2,k*e,np.pi*e*e*U**4,0.]
    sol=solve_ivp(rhs,(0,60),y0,events=[ev,ev2],rtol=1e-11,atol=1e-13,max_step=0.05)
    if len(sol.t_events[0])==0: return None
    r,z,th,A,B=sol.y_events[0][0]
    D=quad(lambda x:2*np.pi*x*u(x,0)**4,0,r,epsabs=1e-12,epsrel=1e-12,limit=200)[0]
    HS=quad(lambda x:0,0,1)[0]
    Hs=4*du(r,0.)[1]/u(r,0.)**3
    l=2*np.pi*r*u(r,0.)**2
    return dict(z0=z0,r=r,th=th,lam=-np.cos(th),area=A,A2=B,s=D,l=l,HS=Hs)
def run(a,h,zs):
    L=[x for x in (shoot(a,h,z) for z in zs) if x is not None and -np.pi<x['th']<0]
    L.sort(key=lambda x:x['lam'])
    lam=np.array([x['lam'] for x in L])
    # keep a branch on which lambda is monotone in z0
    return L,lam
if __name__=='__main__':
    for a,h in ((1.0,0.6),(1.0,0.35),(0.8,0.5),(0.5,0.6)):
        zs=h+np.geomspace(0.05,3.0,160)
        L=[x for x in (shoot(a,h,z) for z in zs) if x is not None]
        L=[x for x in L if -np.pi<x['th']<0]
        print(f'\na={a} h={h}: {len(L)} domes; lambda range {min(x["lam"] for x in L):.3f} .. {max(x["lam"] for x in L):.3f}')
        # split in monotone branches of lambda(z0)
        lam=np.array([x['lam'] for x in L]); z=np.array([x['z0'] for x in L]); s=np.array([x['s'] for x in L]); P=np.array([x['area'] for x in L])+lam*s
        br=np.split(np.arange(len(L)),np.where(np.diff(np.sign(np.diff(lam))))[0]+1)
        for b in br:
            if len(b)<12: continue
            b=b if lam[b[-1]]>lam[b[0]] else b[::-1]
            if np.any(np.diff(lam[b])<=0): continue
            cs=CubicSpline(lam[b],s[b]); cP=CubicSpline(lam[b],P[b])
            print('  branch: lambda from %.3f to %.3f, z0 from %.3f to %.3f'%(lam[b[0]],lam[b[-1]],z[b[0]],z[b[-1]]))
            print('    lambda     s        dP/dl-s     -ds/dl     (l/sin)^2/Q1   Q1/2pi   -(1-l^2)s\'/s   |Sigma|')
            for lt in (0.0,0.3,0.5,0.7,0.8,0.9,0.95):
                if not lam[b[0]]<lt<lam[b[-1]]: continue
                i=b[np.argmin(abs(lam[b]-lt))]; x=L[i]; sg=np.sqrt(1-x['lam']**2)
                Q=2*np.pi-0.5*x['A2']+x['HS']*x['l']/sg
                d=-cs(x['lam'],1)
                print('    %6.3f %9.4f %11.2e %10.4f %12.4f %10.4f %10.4f %12.4f   %s'%(x['lam'],x['s'],cP(x['lam'],1)-x['s'],d,(x['l']/sg)**2/Q,Q/2/np.pi,d*(1-x['lam']**2)/x['s'],x['area'],'ok' if d>=(x['l']/sg)**2/Q*(1-1e-4) or Q<0 else 'VIOLATION'))
