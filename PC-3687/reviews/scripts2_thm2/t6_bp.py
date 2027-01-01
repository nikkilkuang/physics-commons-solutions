# Branch points of zero functions in D' for large T (Claim (B)): solve Phi=Phi_s=0; check w*-k ~ -1/Lambda, Re s*~loglog/log,
# and lim |f'| |t-t*|^{1/2}, order 2.
import sys; sys.path.insert(0,'reviews/scripts2_thm2')
import numpy as np, warnings
warnings.filterwarnings('ignore')
from fast import *
from t4_scan import TD,newton
def bp(s,T0,tp,it=60,h=1e-3):
    s=complex(s);tp=complex(tp)
    def row(tpp):
        v=TD(T0,tpp).Phi(s+h*np.arange(-2,3))
        return v[2],(8*(v[3]-v[1])-(v[4]-v[0]))/(12*h),(-v[4]+16*v[3]-30*v[2]+16*v[1]-v[0])/(12*h*h)
    for k in range(it):
        f0,f1,f2=row(tp); a=row(tp+h); b=row(tp-h)
        J=np.array([[f1,(a[0]-b[0])/(2*h)],[f2,(a[1]-b[1])/(2*h)]])
        d=np.linalg.solve(J,np.array([f0,f1])); m=max(abs(d))
        if m>0.05: d=d*(0.05/m)
        s-=d[0];tp-=d[1]
        if m<1e-9: return s,tp,True,f2,(a[0]-b[0])/(2*h)
        if abs(tp.imag)>1 or abs(tp.real)>2.5 or abs(s)>2: return s,tp,False,0,0
    return s,tp,m<1e-6,f2,(a[0]-b[0])/(2*h)
for T0 in (10,40,200,2000,10**5+0,2*10**6,2*10**8,2*10**10,2*10**12,2*10**14):
    L=np.log(T0); found=[]
    for k in (-1,0,1):
        for y in np.linspace(-0.45,0.45,13):
            s=np.log(max(L/4,1.0))/L+1j*y; tp=k-1/L-s
            r=bp(s,T0,tp)
            if r[2] and abs(r[1].imag)<0.45 and abs(r[1].real)<1.6 and r[0].real<0.45:
                if all(abs(r[1]-q[1])>1e-5 for q in found): found.append(r)
    print("T0=%.0e Lambda=%.2f: %d branch points with |Im t|<.45, |t-T0|<1.6"%(T0,L,len(found)))
    for r in sorted(found,key=lambda q:(q[1].real,q[1].imag)):
        s,tp=r[0],r[1]; w=s+tp; kk=round(w.real); lam=np.log(T0+tp)
        # local: Phi ~ f_t (t-t*) + f_ss/2 (s-s*)^2 ; |f'| |t-t*|^{1/2} -> |f_t/(2 f_ss)|^{1/2}
        c=abs(r[4]/(2*r[3]))**.5
        # numerical check at distance 1e-3 in direction i
        dt=1e-3j; vals=[]
        s1=s+np.sqrt(-2*r[4]*dt/r[3]+0j); z,_=newton(TD(T0,tp+dt).Phi,s1)
        td=TD(T0,tp+dt); e=1e-6; ps=(td.Phi(np.array([z+e]))-td.Phi(np.array([z-e])))[0]; pt=(TD(T0,tp+dt+e).Phi(np.array([z]))-TD(T0,tp+dt-e).Phi(np.array([z])))[0]
        print("    t*-T0=%.4f%+.4fi s*=%.4f%+.4fi  k-T0=%d omega*=Lambda(w-k)=%s  lim|f'|d^.5=%.3f (at d=1e-3: %.3f)  in D':%s in D:%s"%(tp.real,tp.imag,s.real,s.imag,kk,np.round(lam*(w-kk),3),c,abs(pt/ps)*1e-3**.5,abs(tp.imag)<5/16,abs(tp.imag)<1/4))
