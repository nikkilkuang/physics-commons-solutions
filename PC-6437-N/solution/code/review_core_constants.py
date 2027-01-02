# simultaneous satisfiability and order of constants in Lemmas 6,7,9: c6=c4/100<=0.01, L=exp(c6/k)
import numpy as np
for c6 in (0.01,0.001):
    for k in (1e-3,1e-4,1e-5,1e-6):
        lL=c6/k
        # log of t2/s bound: L^{1/2}/16*exp(-4pi/k) <= exp(-12/k)
        a=(0.5*lL-np.log(16)-4*np.pi/k)<=-12/k
        b=(lL-4*np.pi/k)<=0                       # L t2 <= rho/16
        # third bullet: worst case of (1+C r/t)(2-(s/(t+r))^{1/4}) <= 2-(t2/t)^{1/4}, C=100
        ok=True
        if lL>20:
            C=100.; lt=np.linspace(lL-np.log(4),lL+60,400)        # log t/s
            for lr in np.linspace(np.log(16),0.5*lL,40):          # log rho/s
                x=np.exp(lr-lt); q=np.exp(-lt/4)
                lhs=C*x*2-q*(1+x)**-0.25*(1+C*x); rhs=-np.exp(-3/k)*q
                ok&=bool(np.all(lhs<=rhs))
        print('c6=%g k=%g log L=%.3g  t2<=e^{-12/k}s:%s  L t2<=rho/16:%s  third condition (C=100):%s  L^{1/8}>=512:%s  L^{-1/4}<=k^{7/4}:%s  |I0|~%.3g'%(c6,k,lL,a,b,ok if lL>20 else 'L too small',lL/8>=np.log(512),-lL/4<=1.75*np.log(k),lL/4/np.log(2)))
