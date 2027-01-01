"""Lemma 1(a),(b), (3.3), (3.4), (4.1), (4.4) against the definition; rho_sigma by quadrature."""
import sys; sys.path.insert(0,'reviews/scripts_pie')
from lib_pie import *
import mpmath as mp, random
ctx.prec=700; mp.mp.dps=40
def toc(x):
    return mp.mpc(mp.mpf(x.real.mid().str(60,radius=False)),mp.mpf(x.imag.mid().str(60,radius=False)))
def rho(sig,s,t):
    # first integral with v=(1-exp(i sig phi))/2 ; dv = -(i sig/2) exp(i sig phi) dphi ; remove end point singularity at phi=pi by phi=pi-x^k
    k=12
    def g(x):
        ph=mp.pi-x**k
        c=mp.sin(x**k/2)            # cos(phi/2)
        return mp.exp((t-1)*(mp.log(c)+1j*sig*ph/2))*mp.exp(1j*sig*ph*(s-1))*(-0.5j*sig)*mp.exp(1j*sig*ph)*k*x**(k-1)
    X=mp.pi**(mp.mpf(1)/k)
    I1=mp.quad(g,[0,X/4,X/2,0.75*X,0.9*X,X])
    def h(x):
        v=1-x**k
        return mp.exp((t-1)*k*mp.log(x)+(s-1)*mp.log(1-v/2))*k*x**(k-1)
    I2=mp.quad(h,[0,0.25,0.5,0.75,0.9,1])
    return (I1+I2/2)/3
def P(s,t):
    w=s+t
    # v=1-x^k handles (1-v)^{-w}
    k=12
    g=lambda x: mp.exp(-w*k*mp.log(x))*((2-x**k)**(s-1)+(2-x**k)**(t-1))*k*x**(k-1)
    return mp.quad(g,[0,0.25,0.5,0.75,0.9,1])/3
eps=mp.mpf(1)/4; dl=mp.mpf(1)/100
random.seed(7); wa=wb=w33=w34=w41=0
cases=[]
for i in range(26):
    T=random.choice([0.2,0.5,1.3,3.7,9.2,21.0]); t=complex(T*(1+0.05*random.random()),random.uniform(-0.9,0.9))
    s=complex(random.uniform(-2.5*T-2,6),random.uniform(-12,12))
    cases.append((s,t))
for s,t in cases:
    S,Tt=mp.mpc(s),mp.mpc(t); w=S+Tt
    n1=toc(NI(s,t)); X1=mp.rgamma(1-w); X2=eps/3*mp.gamma(Tt)*mp.power(2,-S)*mp.rgamma(1-S)
    for sig in (1,-1):
        r=rho(sig,S,Tt); q=mp.power(2,S-Tt)*mp.exp(sig*1j*mp.pi*w)
        v=X1*(1+eps*r)-X2*(1-q); scale=max(abs(X1),abs(X1*eps*r),abs(X2),abs(X2*q))
        d=abs(v-n1)/abs(n1); wa=max(wa,d)
        # (3.4)
        l=mp.pi*n1*mp.rgamma(w); rr=mp.sin(mp.pi*w)*(1+eps*r)-eps/3*mp.beta(S,Tt)*mp.sin(mp.pi*S)*(mp.power(2,-S)-mp.power(2,-Tt)*mp.exp(sig*1j*mp.pi*w))
        w34=max(w34,abs(l-rr)/abs(l))
        # (4.1)
        K=toc(f_fun(s)+f_fun(t)-fmhalf())
        p=3*dl/(mp.pi*eps)*mp.power(2,S)*mp.sin(mp.pi*Tt)*K/((S+.5)*(Tt+.5))
        n2=toc(NII(s,t))/((S+.5)*(Tt+.5)); vv=X1*(1+eps*r)-X2*(1-q-p); w41=max(w41,abs(vv-n2)/abs(n2))
    if w.real<0.9:
        d=abs(X1*(1-eps*P(S,Tt))-n1)/abs(n1); wb=max(wb,d)
print("Lemma 1(a) max rel dev:",mp.nstr(wa,3)," (b):",mp.nstr(wb,3)," (3.4):",mp.nstr(w34,3)," (4.1):",mp.nstr(w41,3))
# (3.3) : B'_- by quadrature along a contour below x=1
def Bm(s,t):
    F=lambda x: mp.exp(-s*mp.log(x))*mp.exp(-t*mp.log(1+x))/((1-x)*(2+x))
    a=mp.quad(lambda y: F(y**8)*8*y**7,[0,0.4,0.8,mp.mpf(0.5)**(mp.mpf(1)/8)])
    b=mp.quad(lambda th: F(1+0.5*mp.exp(1j*th))*0.5j*mp.exp(1j*th),[mp.pi,1.5*mp.pi,2*mp.pi])
    c=mp.quad(lambda x: F(1/x)/x**2,[0,0.2,0.4,mp.mpf(2)/3])
    return a+b+c
for _ in range(6):
    s=mp.mpc(random.uniform(0.1,0.9),random.uniform(-2,2)); t=mp.mpc(random.uniform(0.1,0.9),random.uniform(-2,2)); w=s+t
    J=toc(j_series(complex(s),complex(t))[0]*(1-C(complex(s))).gamma()*(1-C(complex(t))).gamma())
    l=mp.sin(mp.pi*t)*J; r=mp.pi/3*(mp.power(2,-s)-mp.power(2,-t)*mp.exp(1j*mp.pi*w))-mp.sin(mp.pi*w)*Bm(s,t)
    w33=max(w33,abs(l-r)/abs(l))
    # relation B'_- = Gamma(1-s)Gamma(w)/Gamma(t) rho_+
    w33=max(w33,abs(Bm(s,t)-mp.gamma(1-s)*mp.gamma(w)/mp.gamma(t)*rho(1,s,t))/abs(Bm(s,t)))
print("(3.3) and B'_-=...rho_+ max rel dev:",mp.nstr(w33,3))
