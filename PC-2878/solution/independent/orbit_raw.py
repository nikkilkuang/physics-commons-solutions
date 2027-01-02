# the retrograde orbit by integrating the regularised flow in (Z,w) (scipy DOP853); no coordinates (theta,u), no formula of section 7
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
def field(kap,c,G):
    def f(t,y):
        Z=complex(y[0],y[1]); w=complex(y[2],y[3]); R=abs(Z)**2; m=(Z.conjugate()*w).imag
        Kw=w-2j*R*Z; Kz=4*G*Z-4*Z*m+2j*R*w
        q=kap*Z*Z; e=2*q.real+abs(q)**2; U=q.real+np.expm1(-.5*np.log1p(e)); gU=-q-(1+q)*np.expm1(-1.5*np.log1p(e))   # = 1/|1+q|-1+Re q and its gradient, without cancellation
        Kz+=-(4*c/kap**2)*(2*Z*U+R*2*kap*Z.conjugate()*gU)
        XZ=Kw/4; Xw=-Kz/4; L=0.5*((w*XZ.conjugate()).real-(Z*Xw.conjugate()).real)
        return [XZ.real,XZ.imag,Xw.real,Xw.imag,L]
    return f
def K(kap,c,G,Z,w):
    R=abs(Z)**2; q=kap*Z*Z; return abs(w)**2/2+2*G*R-4-2*R*(Z.conjugate()*w).imag-4*c*R/kap**2*(q.real+np.expm1(-.5*np.log1p(2*q.real+abs(q)**2)))
class Orb:
    def __init__(s,kap,p):
        s.k=k=1/p; s.kap=kap; s.c=c=1-kap**3; s.G=G=k*k/4-4/k; s.f=field(kap,c,G); s.P=p**3
        ev=lambda t,y: y[0]          # Z crosses the imaginary axis: theta=-pi/2
        ev.terminal=True; ev.direction=-1
        def start(x):                # Z=x real, w=i w2, K=0, root near w2=-k x
            a=.5; b=-2*x**3; cc=K(kap,c,G,complex(x,0),0j); d=np.sqrt(b*b-4*a*cc); return (-b-d)/(2*a)
        def end(x,dense=False):
            r=solve_ivp(s.f,(0,30*p),[x,0,0,start(x),0],method='DOP853',rtol=1e-13,atol=1e-14,events=ev,dense_output=dense); return r
        def g(x): y=end(x).y[:,-1]; return ((y[2]+1j*y[3])/(y[0]+1j*y[1])).real/k
        x0=np.sqrt(4.0)/k; h=0.02; a,b=x0*(1-h),x0*(1+h); ga,gb=g(a),g(b)
        while ga*gb>0 and h<.3: h*=1.6; a,b=x0*(1-h),x0*(1+h); ga,gb=g(a),g(b)
        s.x=brentq(g,a,b,xtol=1e-15,rtol=1e-14); s.r=end(s.x,True); s.T=4*s.r.y[4,-1]; s.tend=s.r.t[-1]
    def uB(s,sv):
        th=lambda t: -np.angle(complex(*s.r.sol(t)[:2]))-sv
        t=0.0 if sv<=0 else (s.tend if sv>=np.pi/2-1e-14 else brentq(th,0,s.tend,xtol=1e-15)); y=s.r.sol(t); return complex(y[2],y[3])/complex(y[0],y[1])+1j*s.k
if __name__=='__main__':
    import subprocess,sys,random
    random.seed(2); bad=0
    print(' kappa      p        b_B(0) raw          centre of enclosure     eps      max dist/eps over cells   k T_B/(8 pi)-1 raw       certified interval')
    for kap,p in [(1e-3,.2175),(1e-3,.1),(.3,.21),(.5,.214),(.6,.2165),(.7937,.2182),(.9,.225),(.98,.235),(.999,.244),(.5,.05),(.8,.15),(.95,.2)]:
        o=Orb(kap,p); h=1e-9
        out=subprocess.run(['./t_orbit',repr(kap-h),repr(kap+h),repr(p-h),repr(p+h),'x'],capture_output=True,text=True).stdout.split('\n'); 
        cells=[l.split() for l in out if l.startswith('C ')]; eps=float(cells[0][5]); lo,hi=[float(t) for t in [l for l in out if l.startswith('T ')][0].split()[1:3]]; P=p**3
        m=0
        for c in cells[::7]:
            s0,s1=float(c[1]),float(c[2]); b=o.uB((s0+s1)/2)/(o.k*P); m=max(m,abs(b-complex(float(c[3]),float(c[4])))/eps)
        raw=o.k*o.T/(8*np.pi)-1; I=(-P*P*hi,-P*P*lo); ok=I[0]<=raw+1e-12 and raw-1e-12<=I[1] and m<=1; bad+=not ok
        print('%.4f %.4f %10.6f  (%.6f)  %.2e   %.3f      %.9e  [%.6e,%.6e] %s'%(kap,p,(o.uB(0)/(o.k*P)).imag,float(cells[0][4]),eps,m,raw,I[0],I[1],'ok' if ok else 'BAD'))
    print('disagreements:',bad)
