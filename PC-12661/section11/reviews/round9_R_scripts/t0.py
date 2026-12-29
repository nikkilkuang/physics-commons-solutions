# Proposition 11.4: choose eta, h', M', T0 as in l. 1355-1357 (all before R, Lambda, E are known) and test the conclusion
# for all Lambda in [1,1e14] (so also Lambda ~ R) and all E<=C'Lambda, A_ax<=1.
import mpmath as mp, random
mp.mp.dps=30; random.seed(3)
def choose(Cd,C8,C13,Cp,h,d,M,Phi0,ts):
    eta=mp.mpf(h)/(2*Cd)*1; eta=min(eta,mp.mpf('0.5'))
    X0=C13*(1+C8*2/eta+2*Cp/eta)                 # uses h'<=eta: A/delta''^2<=2C8 h'/eta^2<=2C8/eta
    C14=Cd*(1+(1/mp.mpf(d)+M)*X0)
    hp=min(eta,(mp.mpf(h)/2)**2/(C14*2*C8))      # (C14*2*C8*h')^(1/2)<=h/2
    lM=mp.sqrt(32*Cp/hp)                          # 16 C'/(log M')^2<=h'/2
    T0=ts+2+2*mp.exp(lM/2)*Phi0/(d*hp)
    return eta,hp,lM,T0
def concl(Lam,E,Cd,C8,C13,d,M,Phi0,ts,eta,lM,T):
    ec=mp.exp(lM/2)*Phi0/(d*(T-ts))+16*E/lM**2
    A=C8*(Lam*ec+ec**3/Lam); dd=eta*Lam
    X0=C13*(1+A/dd**2+(E+1)/dd); D=Cd*(1+(1/mp.mpf(d)+M)*X0)
    return (Cd*dd+mp.sqrt(D*A))/Lam
for n in [3,6,10]:
    d=1/n; M=mp.exp(n); h=n**-3.; Cd,C8,Cp=20.,1e3,500.; C13=mp.mpf(1e6)*M; Phi0=mp.mpf(10)**(15+n); ts=mp.mpf(10)**(8+n)
    eta,hp,lM,T0=choose(Cd,C8,C13,Cp,h,d,M,Phi0,ts); w=0
    for _ in range(1500):
        Lam=mp.mpf(10)**random.uniform(0,14); E=Cp*Lam*random.choice([1,random.random()]); T=T0*mp.mpf(10)**random.choice([0,random.uniform(0,20)])
        w=max(w,concl(Lam,E,Cd,C8,C13,d,M,Phi0,ts,eta,lM,T))
    print("n=%d h=%.3g eta=%s h'=%s log10 T0=%s : max of (bound/Lambda)/h = %s"%(n,h,mp.nstr(eta,3),mp.nstr(hp,3),mp.nstr(mp.log10(T0),5),mp.nstr(w/h,5)))
