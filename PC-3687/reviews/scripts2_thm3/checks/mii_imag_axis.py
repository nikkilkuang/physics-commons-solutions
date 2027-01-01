"""Referee, exploratory (not needed for any verdict): M_II near the imaginary t-axis, where V ~ Gamma(1-t)(-s)^t and beta(t)/4 have the same size as |s|->oo.
Leading order: (-s)^t = -beta(t)/(4 Gamma(1-t)), i.e. log(-s_m) = (c(t)+2 pi i m)/t, c=log(-beta/(4 Gamma(1-t))), |arg(-s)|<pi: infinitely many zeros at t=iy.
For t=x+iy, x>0, the m-th one reaches the positive s-axis (arg(-s)=pi) at x_m ~ const/m; there it joins the chain of lattice zeros.
Test: (1) the zeros s_m at t=i; (2) for m=1..4 critical points of the map s -> t(s) on {M_II=0} near (s_m(t_m), t_m), i.e. N=N_s=0, N_ss, N_t !=0 : square-root branch points.
For (2) f(s) is replaced by the leading term of Lemma 3(iii) (relative error O(|s|^(-1/2)), and the f-term has weight 1/100); for m=1 the result is refined with the exact f."""
import mpmath as mp
mp.mp.dps=28
def beta(s): return (mp.digamma(1-s/2)-mp.digamma((1-s)/2))/2
fex=lambda s: mp.gamma(1-s)*mp.hyperu(1-s,mp.mpf(7)/2,1)
fm=fex(-mp.mpf(1)/2); SP=mp.sqrt(mp.pi*mp.e)
def fsin(s):                     # sin(pi s) f(s)
    if abs(s)<30: return fex(s)*mp.sinpi(s)
    r=2*mp.sqrt(s); return SP*s*(mp.exp(-1j*(mp.pi*s-r))-mp.exp(1j*(mp.pi*s-r)))/2j
def G(s,t):                      # sin(pi s) M_II/((s+1/2)(t+1/2)) for Re s>0
    V=mp.gamma(1-t)*mp.exp(mp.loggamma(s+t)-mp.loggamma(s))*mp.sinpi(s+t)
    b=mp.pi-beta(1-s)*mp.sinpi(s)
    return V+b/4+beta(t)*mp.sinpi(s)/4+(fsin(s)+(fex(t)-fm)*mp.sinpi(s))/(100*(s+.5)*(t+.5))
def Gl(s,t):                     # M_II/((s+1/2)(t+1/2)) for s away from the positive axis
    V=mp.gamma(1-t)*mp.exp(mp.loggamma(1-s)-mp.loggamma(1-s-t)) if abs(s)>50 else mp.gamma(1-t)*mp.gamma(1-s)/mp.gamma(1-s-t)
    return V+beta(s)/4+beta(t)/4+((fex(s) if abs(s)<1000 else 0)+fex(t)-fm)/(100*(s+.5)*(t+.5))
c=lambda t: mp.log(-beta(t)/(4*mp.gamma(1-t)))
sm=lambda m,t: -mp.exp((c(t)+2j*mp.pi*m)/t)
print("check of Lemma 3(iii) at s=40.3+0.5i: ratio leading/exact =",mp.nstr((lambda s:SP*s*(mp.exp(-1j*(mp.pi*s-2*mp.sqrt(s)))-mp.exp(1j*(mp.pi*s-2*mp.sqrt(s))))/2j/(fex(s)*mp.sinpi(s)))(mp.mpc(40.3,.5)),6))
t=mp.mpc(0,1)
for m in (1,2,3):
    s0=s=sm(m,t)
    for _ in range(60):
        h=mp.mpf(10)**(-12)*abs(s); d=Gl(s,t)*2*h/(Gl(s+h,t)-Gl(s-h,t)); s-=d
        if abs(d)<1e-20*abs(s): break
    print("t=i, m=%d: predicted zero %s, Newton %s, arg(-s)=%s"%(m,mp.nstr(s0,8),mp.nstr(s,8),mp.nstr(mp.arg(-s),6)))
def tof(s,t):                    # solve G(s,t)=0 for t
    for _ in range(25):
        h=mp.mpf(10)**(-10); d=G(s,t)*2*h/(G(s,t+h)-G(s,t-h))
        if abs(d)>0.05: d*=0.05/abs(d)
        t-=d
        if abs(d)<1e-18: return t
    return None
for m in (1,2,3,4):
    g=lambda x: mp.im((c(mp.mpc(x,1))+2j*mp.pi*m)/mp.mpc(x,1))-mp.pi
    a,b=mp.mpf(0),mp.mpf(1)/m
    for _ in range(80):
        q=(a+b)/2
        if g(a)*g(q)<=0: b=q
        else: a=q
    tm=mp.mpc(a,1); s_=sm(m,tm); k0=mp.nint(abs(s_)); best=[]
    for im in [-float(mp.log(k0))/3.14159+u for u in (-.5,0,.5)]:
        for ds in (0,.5,1,1.5):
            s=mp.mpc(k0+ds,im); T=tof(s,tm)
            if T is None or abs(T-tm)>0.5/m: continue
            ok=False
            for _ in range(15):  # Newton for t'(s)=0
                h=mp.mpf(10)**(-4); T0=tof(s,T); Tp=tof(s+h,T); Tm=tof(s-h,T)
                if None in (T0,Tp,Tm): break
                d1=(Tp-Tm)/(2*h); d2=(Tp-2*T0+Tm)/h**2
                if d2==0: break
                d=d1/d2; d=d if abs(d)<.3 else .3*d/abs(d); s-=d; T=T0
                if abs(d)<1e-7: ok=True; break
            if ok and s.real>1 and abs(T0-tm)<0.5/m and all(abs(s-u[0])>1e-5 for u in best): best.append((s,T0,d2))
    print("m=%d: crossing predicted at t=%s, |s|=%s; %d double zeros found, nearest three:"%(m,mp.nstr(tm,7),mp.nstr(abs(s_),6),len(best)))
    for s,T,d2 in sorted(best,key=lambda u:abs(u[1]-tm))[:3]:
        h=mp.mpf(10)**(-9); print("    t*=%s  s*=%s  |G|=%s |G_s|=%s  t''(s*)=%s"%(mp.nstr(T,10),mp.nstr(s,12),mp.nstr(abs(G(s,T)),2),mp.nstr(abs((G(s+h,T)-G(s-h,T))/(2*h)),2),mp.nstr(d2,4)))
