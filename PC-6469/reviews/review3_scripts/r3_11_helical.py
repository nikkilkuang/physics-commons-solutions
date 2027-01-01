"""Remark at the end of Sec. 5.2: 'In the rank-4 region a single thin ring cannot carry both gas charges'.  Test with HELICAL thin rings in AdS5:
string along n1 d_1+n2 d_2 at (x1,x2)=(R1^2,R2^2), K=d_t+O1 d_1+O2 d_2.  |K|^2=1-s1 x1-s2 x2 (s_i=O_i^2-1), -det h=|K|^2 g+(K.C)^2, g=n1^2 x1+n2^2 x2, K.C=n1 O1 x1+n2 O2 x2.
Equilibrium: d/dx1=d/dx2=0 of (-det h)|K|^2.  Charges from T^ab=(mu/2)(u u-h) -> Q[xi]."""
import numpy as np, sys
from scipy.optimize import fsolve
sys.path.insert(0,'reviews/review3_scripts/code_snapshot'); from gg_entropy import sstar, seed11
pi=np.pi
def FF(x1,x2,O1,O2,n1,n2):
    K2=1+(1-O1**2)*x1+(1-O2**2)*x2; g=n1**2*x1+n2**2*x2; kc=n1*O1*x1+n2*O2*x2; return K2,g,kc,(K2*g+kc**2)*K2
def eq(O,x1,x2,n1,n2):
    O1,O2=O; K2,g,kc,_=FF(x1,x2,O1,O2,n1,n2); D=K2*g+kc**2; r=[]
    for (k2,gg,kk) in ((1-O1**2,n1**2,n1*O1),(1-O2**2,n2**2,n2*O2)): r.append(((k2*g+K2*gg+2*kc*kk)*K2+D*k2)*(1+x1+x2)/ (D*K2+1e-300))
    return r
def solve(x1,x2,n1,n2,s2=1):
    best=[]
    for a in (1.0001,1.001,1.01,1.1,1.5,3):
        for b in (1.0001,1.001,1.01,1.1,1.5,3):
            for sg in (1,-1):
                z,i,ok,_=fsolve(eq,[a,sg*b],args=(x1,x2,n1,n2),full_output=True,xtol=1e-13); K2,g,kc,_=FF(x1,x2,*z,n1,n2)
                if ok==1 and K2>0 and K2*g+kc**2>0 and np.abs(eq(z,x1,x2,n1,n2)).max()<1e-7 and not any(np.allclose(z,y,rtol=1e-6) for y in best): best.append(z)
    return best
def charges(x1,x2,O1,O2,n1,n2,r0):
    """E,J1,J2,S of the helical ring (string traversed once, sigma in 0..2pi)"""
    K2,g,kc,_=FF(x1,x2,O1,O2,n1,n2); D=np.sqrt(K2*g+kc**2); mu=r0/2; h=np.array([[-K2,kc],[kc,g]]); hi=np.linalg.inv(h)
    # T^t_xi = (mu/2)(u^t u.xi - delta^t_xi^par), worldsheet coords (t along K, sigma); xi projected: components via h^{-1}(K.xi, C.xi)
    def Q(xiK,xiC): tup=hi@np.array([xiK,xiC]); return 2*pi*D*(mu/2)*((1/K2)*xiK-tup[0])   # = int sqrt(-h) T^t_xi , momentum along +xi
    # inner products with d_t,d_1,d_2
    Et=Q(-(1+x1+x2),0.); return -Et,Q(O1*x1,n1*x1),Q(O2*x2,n2*x2),2*pi*D*4*pi*mu**2/np.sqrt(K2)
if __name__=='__main__':
    # sanity: planar ring limit n=(1,0), x2->0 handled analytically: compare with (1.3)
    R=1.7; O=np.sqrt((1+R*R)*(1+3*R*R)/(R*R*(2+3*R*R))); 
    print('planar check (E,J1,J2,S):',charges(R*R,1e-300,O,1.,1,0,.02),' (1.3):',3*pi*.01*R*(1+R*R)**1.5,pi*.01*R*R*np.sqrt((1+3*R*R)*(2+3*R*R)),8*pi**2*1e-4*R*np.sqrt(2+3*R*R))
    for n1,n2 in ((1,2),(2,1),(1,3)):
        for X in (1e2,1e4,1e6):
            for z in solve(X,X,n1,n2):
                E,J1,J2,S=charges(X,X,*z,n1,n2,1.); print('n=(%d,%d) R1=R2=%.0f: O1=%.8f O2=%.8f  J1/J2=%.4f  (E-|J1|-|J2|)/E=%.3e  S/E=%.3e'%(n1,n2,np.sqrt(X),z[0],z[1],J1/J2,(E-abs(J1)-abs(J2))/E,S/E))
