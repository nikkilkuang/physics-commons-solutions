"""Fast exact form of N for M_IV (connection formula 2F1(.;-1) -> 2F1(.;1/2)):
N_A = 2^s Gamma(s-t)/(Gamma(-t)Gamma(1-t)) F(-s,1-s;1-s+t;1/2) + 2^-s Gamma(t-s)/(Gamma(-s)Gamma(1-s)) F(1+s,s;1+s-t;1/2).
For large Re t everything is divided by E(t)=Gamma(t)^? -- not needed (Arb has large exponents)."""
from m4 import *
import m4
Hf=acb(1)/2
def NAf(s,t):
    x=s-t
    return acb(2)**s*x.gamma()*(-t).rgamma()*(1-t).rgamma()*Hf.hypgeom_2f1(-s,1-s,1-x)+acb(2)**(-s)*(-x).gamma()*(-s).rgamma()*(1-s).rgamma()*Hf.hypgeom_2f1(1+s,s,1+x)
def Nf(s,t):
    return m4.P(s,t)*NAf(s,t)-4*(s*s*gr(s)*(1-s/2-t).rgamma()+t*t*gr(t)*(1-s-t/2).rgamma())
def Pt(t):          # coefficients of P(.,t) in s
    C,C1,C0,Q0,E1,E2,E3=m4.CT; return C*t*t+C1*t+C0, C1*t*t+E1*t+E2, C0*t*t+E2*t+E3
if __name__=="__main__":
    import random,time
    random.seed(3); ctx.dps=50; m4.CT=m4.consts(); d=0
    for _ in range(80):
        s=acb(random.uniform(-15,8),random.uniform(-8,8)); t=acb(random.uniform(0.5,18),random.uniform(-.2,.2)); a,b=N(s,t),Nf(s,t); d=max(d,abs(complex((a-b)/(abs(a)+abs(b)))))
    print("fast against direct form, 80 random points: max relative difference %.1e"%d)
    for dps in (30,40):
        ctx.dps=dps; m4.CT=m4.consts()
        for T in (2.7,30.3,300.3,3000.3):
            s=acb(-3.3,1.2); t=acb(T,0.05); t0=time.time()
            for _ in range(300): Nf(s,t)
            v=Nf(s,t); print("dps=%d T=%g: %.0f us, relative radius %.0e"%(dps,T,(time.time()-t0)/300*1e6,float((v.real.rad()/abs(v).mid()))))
