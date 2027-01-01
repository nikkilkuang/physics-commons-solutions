"""Small AdS5 rings against the exact flat Emparan-Reall ring at the same kappa/Omega (hep-th/0608012, Sec. 3): the ratios S/S_flat, J/J_flat must tend to 1 like 1/Omega^2.
Flat ring in units M=1: j^2=(27pi/32)J^2/M^3=(1+nu)^3/(8 nu), a_H=(3/16)sqrt(3/pi)A/M^{3/2}=2 sqrt(nu(1-nu)); T, Omega from the first law at fixed M (a_H(nu), j(nu)) and Smarr."""
import json,os,sys,numpy as np
from scipy.optimize import brentq
pi=np.pi; data=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'data')
def ring(nu,M=1.0):
    j=np.sqrt((1+nu)**3/(8*nu)); a=2*np.sqrt(nu*(1-nu)); J=j*np.sqrt(32*M**3/(27*pi)); S=a*M**1.5*16/3*np.sqrt(pi/3)/4
    dj=j*(3/(1+nu)-1/nu)/2; da=(1-2*nu)/np.sqrt(nu*(1-nu)); r=-(da/a*S)/(dj/j*J)     # Omega/T = -dS/dJ at fixed M
    T=2*M/3/(S+r*J); return S,J,T,r*T
def flat(w):
    """S,J scaled to Omega=1 for kappa/Omega=w"""
    f=lambda nu:2*pi*ring(nu)[2]/ring(nu)[3]-w; nu=brentq(f,1e-6,1-1e-9); S,J,T,O=ring(nu); return nu,S*O**3,J*O**3
if __name__=='__main__':
    for t in sys.argv[1:] or ['L45','L36','L30','L26','L23','L21','L19','L17','L15']:
        L=[json.loads(l) for l in open(os.path.join(data,t+'.jsonl'))][:4]
        for r in L[:3:2]:
            w,O=r['kap']/r['O1'],r['O1']; nu,s,j=flat(w); a,b=r['S']*O**3/s,r['J1']*O**3/j; print('%s kappa=%.3f Omega=%.3f nu=%.3f 1/Omega^2=%.4f  S/S_flat %.4f  J/J_flat %.4f   (ratio-1)Omega^2: %.2f %.2f'%(t,r['kap'],O,nu,1/O**2,a,b,(a-1)*O*O,(b-1)*O*O))
