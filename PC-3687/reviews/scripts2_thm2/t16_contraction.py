# Section 5, Step 3: size of omega and of F'_lambda on Re zeta>=l0, |tau|<rho=e^{-4 l0} (so an explicit rho can be read off)
import sys; sys.path.insert(0,'reviews/scripts2_thm2')
from lib2 import *
import math, cmath
print("min |beta(-1/2+tau)| on |tau|=1/8: %.4f (text: >=0.36)"%min(abs(complex(beta(A(-0.5+0.125*cmath.exp(2j*math.pi*k/64))))) for k in range(64)))
def V2(s,t): return (1-s).gamma()*(1-t).gamma()*(1-s-t).rgamma()
def onepomega(z,tau):
    t=tau-HALF; s=-z*z
    K0=(s+HALF)*(V2(s,t)+(beta(s)+beta(t))/4)+(f(t)-fmh())/(100*tau)
    return -f(s)*beta(t)*(2*z).exp()/(4*(acb.pi()*acb(1).exp()).sqrt()*K0)
for l0 in (1.5,2,3,5,8,12):
    ctx.prec=200
    rho=math.exp(-4*l0); mo=md=0; mre=1e9
    c=lambda tau: ((acb.pi()*acb(1).exp()).sqrt()/(25*beta(tau-HALF))).log()
    for k in range(-60,61):
        y=math.copysign((abs(k)/60)**2*150,k); z=acb(l0,y)
        ctx.prec=200+int(3*(l0+0)**1)+int(12*abs(y)**1)
        for tau in (acb(rho),acb(0,rho),acb(-rho)):
            h=acb(1e-12); w=onepomega(z,tau); d=(onepomega(z+h,tau)-onepomega(z-h,tau))/(2*h)
            mo=max(mo,abs(complex(w)-1)); md=max(md,abs(complex(d/w))/2)
            re=0.5*(4*l0+complex(c(tau)).real+math.log(abs(complex(w)))); mre=min(mre,re)
    print("l0=%4.1f rho=%.1e: sup|omega|=%.3f on Re zeta=l0, sup|F'|=%.3f, min Re F_lambda at Re lambda=log rho: %.2f (needs >l0)"%(l0,rho,mo,md,mre),flush=True)
