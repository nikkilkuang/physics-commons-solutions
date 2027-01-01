"""First-law integration of the ring data (solution/data/*.jsonl) and comparison with the Kerr-AdS5 / Grey Galaxy entropy.
Along a leg (straight in log kappa, log(Omega1-1), Omega2) Phi = E-TS-Omega.J obeys dPhi = -S dT - J1 dOmega1 - J2 dOmega2.
S, J1 are interpolated by cubic splines in their logarithm, J2/Omega2 likewise.  Start value at a small ring: Phi0=(TS+Omega1 J1)/2/(1+1.5R^2)
(flat-space Smarr relation with the thin-ring AdS correction), R=2a/(1-a^2)."""
import numpy as np, json, sys, os
from scipy.interpolate import CubicSpline
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from gg_entropy import sstar_d
pi=np.pi; data=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'data')
def load(tag):
    L=[json.loads(l) for l in open(os.path.join(data,tag+'.jsonl'))]; out=[]
    for r in L:
        if out and abs(np.log(r['kap']/out[-1]['kap']))+abs(np.log((r['O1']-1)/(out[-1]['O1']-1)))+abs(r['O2']-out[-1]['O2'])<1e-9: out[-1]=r
        else: out.append(r)
    return out
def P(r): return np.array([np.log(r['kap']),np.log(r['O1']-1),r['O2']])
def legs(L):
    """split a list of solutions into straight legs"""
    X=np.array([P(r) for r in L]); out=[]; i=0
    while i<len(L)-1:
        j=i+1; d=(X[j]-X[i])/np.linalg.norm(X[j]-X[i])
        while j+1<len(L):
            e=(X[j+1]-X[j]); n=np.linalg.norm(e)
            if n<1e-12 or np.abs(e/n-d).max()>1e-5: break
            j+=1
        out.append((i,j)); i=j
    return X,out
def integrate(L,Phi0):
    X,lg=legs(L); Phi=np.full(len(L),np.nan); Phi[0]=Phi0; gx,gw=np.polynomial.legendre.leggauss(8)
    for i,j in lg:
        s=np.array([np.linalg.norm(X[k]-X[i]) for k in range(i,j+1)]); d=(X[j]-X[i])/s[-1]; Y=np.log(np.array([[r['S'],r['J1']] for r in L[i:j+1]]))
        kind='not-a-knot' if len(s)>=4 else 'natural'; f=CubicSpline(s,Y,bc_type=kind) if len(s)>2 else (lambda z:Y[0]+(np.asarray(z)[...,None]/s[1])*(Y[1]-Y[0]))
        o2=np.array([r['O2'] for r in L[i:j+1]]); g2=None
        if o2.max()>0:
            q=np.array([r['J2'] for r in L[i:j+1]])/np.where(o2>0,o2,1); 
            if o2[0]==0: q[0]=q[1] if len(q)<3 else (q[1]*o2[2]**2-q[2]*o2[1]**2)/(o2[2]**2-o2[1]**2)
            g2=CubicSpline(s,q,bc_type=kind) if len(s)>2 else (lambda z:q[0]+np.asarray(z)/s[1]*(q[1]-q[0]))
        for k in range(len(s)-1):
            z=s[k]+(s[k+1]-s[k])*(gx+1)/2; w=gw*(s[k+1]-s[k])/2; F=np.exp(f(z)); kap=np.exp(X[i,0]+d[0]*z); om=np.exp(X[i,1]+d[1]*z); I=-(F[:,0]*kap*d[0]/(2*pi)+F[:,1]*om*d[1])
            if g2 is not None: O=X[i,2]+d[2]*z; I-=g2(z)*O*d[2]
            Phi[i+k+1]=Phi[i+k]+np.sum(w*I)
    return Phi
def seedphi(r): R=2*r['a']/(1-r['a']**2); return (r['kap']/(2*pi)*r['S']+r['O1']*r['J1'])/2/(1+1.5*R*R)
def thinphi(kap,O1):
    """leading-order thin ring at given kappa, Omega1: R, r0, S, J, Phi"""
    k=O1*O1-1; u=(2-2*k+np.sqrt((2-2*k)**2+12*k))/(6*k); mu=np.sqrt((1+u)/(2+3*u))/(4*kap); R=np.sqrt(u); S=8*pi**2*mu**2*R*np.sqrt(2+3*u); J=pi*mu*u*np.sqrt((1+3*u)*(2+3*u)); return R,2*mu,S,J,kap/(2*pi)*S
def rows(L,Phi):
    out=[]; q=lambda k:np.array([r[k] for r in L]); D=np.asarray(Phi)+q('kap')/(2*pi)*q('S')+(q('O1')-1)*q('J1')+(q('O2')-1)*q('J2'); ST=sstar_d(D,q('J1'),q('J2'))
    for r,f,d,st in zip(L,Phi,D,ST):
        T=r['kap']/(2*pi); d,st=float(d),float(st); W=d-T*r['S']
        if r['kap']>=2: t=(r['kap']-np.sqrt(r['kap']**2-4))/2; m=W-pi/8*t*t
        else: m=W-(1/pi-T)*r['S']-pi/8
        out.append(dict(r,Phi=f,delta=d,Sst=st,ratio=r['S']/st,TdS=T*(st-r['S']),m=m))
    return out
def show(R):
    print(' kappa   Omega1  Omega2      S          J1         J2         Phi       delta      S*       S/S*   T(S*-S)   m(3.2/3)  kerr    xi2   Phi/Phi_thin S/S_thin')
    for r in R:
        t=thinphi(r['kap'],r['O1']); print('%6.3f %8.5f %6.3f %10.6f %10.6f %10.6f %10.6f %10.6f %10.6f %7.4f %8.4f %8.4f  %.0e %.0e  %.3f %.3f'%(r['kap'],r['O1'],r['O2'],r['S'],r['J1'],r['J2'],r['Phi'],r['delta'],r['Sst'],r['ratio'],r['TdS'],r['m'],r['kerr'],r['xi2'],r['Phi']/t[4],r['S']/t[2]))
if __name__=='__main__':
    for tag in sys.argv[1:]: L=load(tag); print(tag); show(rows(L,integrate(L,seedphi(L[0]))))
