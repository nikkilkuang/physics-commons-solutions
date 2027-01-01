# as t8_Dtilde.py, but zeros are obtained by continuation along arcs (complete list, checked with (PF))
import sys; sys.path.insert(0,'reviews/scripts4')
from t6_pf import *
import math,cmath
setdps(40)
K=24
def pfdev(t,fz):
    L=160
    s=acb('0.37','0.41'); w=s+t
    P=((q(3,4).log())*t).exp()*(t+h)*(1-w).rgamma()*(s-fz[0])
    for k in range(1,K+1): P=P*(fz[k]-s)/(k-w)
    for k in range(K+1,L):
        z=corr(acb(k)-t,t); P=P*(z-s)/(k-w)
    return abs(complex(P/NI(s,t)-1))
eta=float(sys.argv[1]); which=sys.argv[2]
pts=[]
if which=='a': pts=[-0.5+eta*1.02*cmath.exp(1j*math.pi*x) for x in (0.0,0.3,0.6,0.85)]
else: pts=[complex(-0.5-x,eta*1.02) for x in (0.03,0.08,0.13,0.2)]
for tc in pts:
    tau=tc+0.5; r=abs(tau); phi=cmath.phase(tau)
    z0=realzeros(-0.5+r,K)
    fz=[follow_arc(z,r,phi) if phi!=0 else z for z in z0]
    t=-h+acb(r)*acb(0,phi).exp()
    fp=[]
    for s in fz:
        f,fs,ft,fss=der(s,t); fp.append(abs(complex(ft/fs)))
    d=pfdev(t,fz); o=sorted(fp)
    print('eta=%.3f t=%.4f%+.4fi: |f_0\'|=%.2f (1/|tau|^2=%.2f), max over k>=1: %.3f, (PF) dev %.1e'%(eta,tc.real,tc.imag,fp[0],1/r**2,max(fp[1:]),d),flush=True)
