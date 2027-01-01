# M_I on a domain containing -1/2: sup |f'| over all zeros at points whose distance from the finite-order branch points t*_k is >= eta
import sys; sys.path.insert(0,'reviews/scripts4')
from t6_pf import *
import math,cmath
setdps(40)
def allz(t,K=70):
    z=[]
    def add(s):
        if s is None: return
        for y in z:
            if abs(complex(s-y))<1e-10: return
        z.append(s)
    tau=t+h
    add(corr(mid(-1/tau-h+tau*0),t,30))
    for k in range(1,K+1):
        add(corr(acb(k)-t,t,30))
        if k<8:
            for d in (0.3,-0.3,0.6,-0.6,0.9): add(corr(acb(k+d)-t,t,30))
    return z
def pfdev(t,z,K=70):
    # completeness test with (PF): needs exactly K+1 zeros with index up to K
    zz=sorted(z,key=lambda s:complex(s).real)
    s=acb('0.37','0.41'); w=s+t
    P=((q(3,4).log())*t).exp()*(t+h)*(1-w).rgamma()
    # f0 := any one; the others are paired with k=1..K
    P=P*(s-zz[0])
    for i,x in enumerate(zz[1:]): P=P*(x-s)/(i+1-w)
    return len(zz),abs(complex(P/NI(s,t)-1))
for eta in (0.05,0.02):
    best=0;arg=None;bad=0;n=0;second=0
    pts=[]
    for i in range(13): pts.append(-0.5+eta*1.02*cmath.exp(1j*math.pi*i/13))
    for x in (0.02,0.05,0.08,0.11,0.15,0.2,0.3): pts.append(complex(-0.5-x,eta*1.02))
    for tc in pts:
        t=acb(tc.real,tc.imag); z=allz(t); L,d=pfdev(t,z); n+=1
        if L!=71 or d>1e-6: bad+=1; continue
        fp=[]
        for s in z:
            f,fs,ft,fss=der(s,t); fp.append(abs(complex(ft/fs)))
        fp.sort(); 
        if fp[-1]>best: best=fp[-1];arg=tc
        second=max(second,fp[-2])
    print('eta=%.3f: %d points (incomplete zero lists: %d), max |f\'| over 71 zeros = %.1f at t=%s, 1/eta^2=%.0f; second largest |f\'| at a point: %.2f'%(eta,n,bad,best,arg,1/eta**2,second))
