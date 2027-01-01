"""(1) residue of P(sigma,tau)=prod_{n>=0}(sigma tau-q^n)/((sigma-q^n)(tau-q^n)) at tau=q^i against const*sigma^{-i} prod_{n<i}(sigma q^i-q^n)  (6.5(ii)).
(2) with the factor exp(log sigma log tau/log q) the residue is a polynomial of degree i in sigma; without it, it has a pole of order i at sigma=0.
(3) (S3) for M1=[GJ,(7.4)] and M2 of acc_poles.py: independent evaluation."""
import mpmath as mp
mp.mp.dps=40
def P(si,ta,q,Nm=400):
    r=mp.mpf(1)
    for n in range(Nm):
        a=q**n; r*=(1-a/(si*ta))/((1-a/si)*(1-a/ta))       # = (si ta-a)/((si-a)(ta-a)) up to the factor (si ta)/(si ta)=1
    return r
for q in (mp.mpf('0.5'),mp.mpf('0.7')):
    for i in range(0,5):
        d=mp.mpf(10)**-20; vals=[]
        for si in (mp.mpc('0.3','0.9'),mp.mpc('-1.7','0.2'),mp.mpc('2.3','-0.4'),mp.mpc('0.01','0.02')):
            res=(P(si,q**i+d,q)-P(si,q**i-d,q))*d/2            # residue in tau (symmetric difference)
            form=si**(-i)
            for n in range(i): form*=(si*q**i-q**n)
            vals.append(res/form)
        sp=max(abs(v/vals[0]-1) for v in vals)
        print("q=%s i=%d: residue/formula constant in sigma up to %s ; constant=%s"%(mp.nstr(q,2),i,mp.nstr(sp,2),mp.nstr(vals[0],8)))
# winding number of residue around sigma=0 on a small circle: -i for the product, so it is no polynomial for i>=1
q=mp.mpf('0.5')
for i in range(0,4):
    pts=[]
    for k in range(400):
        si=mp.mpf('0.01')*mp.expj(2*mp.pi*k/400); f=si**(-i)
        for n in range(i): f*=(si*q**i-q**n)
        pts.append(f)
    w=sum(mp.arg(pts[(k+1)%400]/pts[k]) for k in range(400))/(2*mp.pi); print("i=%d: winding number of the residue around sigma=0: %s"%(i,mp.nstr(w,6)))
# (S3)
def M1(s,t): return mp.nsum(lambda i: (1/(s-(1-1/i))+1/(t-(1-1/i)))/i**2,[1,mp.inf])
def M1c(s,t): return 2*mp.euler+mp.digamma(s/(s-1))+mp.digamma(t/(t-1))
print("M1 closed form against the sum:",mp.nstr(abs(M1(mp.mpf('1.7'),mp.mpf('0.3'))-M1c(mp.mpf('1.7'),mp.mpf('0.3'))),3))
def M2(s,t,K=80):
    r=mp.mpf(0)
    for i in range(1,K):
        c=1/mp.factorial(i)**2; m=1-mp.mpf(2)**-i; r+=c*((1+t)**(i-1)/(s-m)+(1+s)**(i-1)/(t-m))
    return r
def zero_in(f,a,b):
    lo=a+(b-a)*mp.mpf(10)**-30; hi=b-(b-a)*mp.mpf(10)**-30; fl,fh=f(lo),f(hi); assert fl>0>fh,(fl,fh)
    # bisection in a coordinate which resolves both end points
    g=lambda y: a+(b-a)/(1+mp.exp(-y)); l,h=mp.mpf(-69),mp.mpf(69)
    for _ in range(150):
        m=(l+h)/2
        if f(g(m))>0: l=m
        else: h=m
    return g(l)
for name,f,m in (("M1",M1c,lambda i:1-mp.mpf(1)/i),("M2",M2,lambda i:1-mp.mpf(2)**-i)):
    for i in (1,2,3):
        print(name,"i=%d"%i,[mp.nstr(zero_in(lambda t:f(1+mp.mpf(10)**x,t),m(i),m(i+1)),8) for x in (-6,-3,-1,0,1)])
