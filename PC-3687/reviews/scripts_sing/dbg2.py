from t06_MIII import *
def crit_v(F,s,t,it=12):
    s=mid(A_(s)); t=mid(A_(t)); h=acb(2)**(-ctx.prec//5)
    for _ in range(it):
        f0=F(s,t); fp=F(s+h,t); fm=F(s-h,t)
        fs=(fp-fm)/(2*h); fss=(fp-2*f0+fm)/(h*h)
        ft=(F(s,t+h)-F(s,t-h))/(2*h)
        fst=(F(s+h,t+h)-F(s+h,t-h)-F(s-h,t+h)+F(s-h,t-h))/(4*h*h)
        D=fs*fst-ft*fss
        ds=(-f0*fst+ft*fs)/D; dt=(-fs*fs+fss*f0)/D
        print("  s",c(s),"tau",c(t)+0.5,"ds",c(ds),"dt",c(dt), "f0",c(f0))
        s=mid(s+ds); t=mid(t+dt)
crit_v(N3,acb(21.45,2.0),-0.5+0.0023*cmath.exp(1j*math.pi/2*0.98))
