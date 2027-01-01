"""Own derivation of the thin-ring formulas (sympy) from the effective stress tensor rho=mu, P=-mu/2 and own test of Prop. 4 with an own S*_K."""
import sympy as sp, numpy as np
from scipy.optimize import brentq
# --- sympy: F=int sqrt(-h)|K| f(T,O2), f = mass/2 of Kerr string (Gibbs free energy per length in rest frame = mu/2)
R,T,O1,O2,mu,ch=sp.symbols('R T O1 O2 mu chi',positive=True); pi=sp.pi
kap=2*pi*T; k=sp.sqrt(1+(1-O1**2)*R**2); D=R*sp.sqrt(1+R**2)
# Kerr string rest frame: mass/length mu, kappa_loc=s/(2mu(1+s)), Om_loc=chi/(2mu(1+s)) => 1/(4 mu)=(kappa+sqrt(kappa^2+Om^2))/2 ; redshift K
F=2*pi*D*k/(2*2*(kap+sp.sqrt(kap**2+O2**2)))
s=sp.sqrt(1-ch**2); w=(1+2*R**2)/(R**2*(2+3*R**2)); O1s=sp.sqrt(1+w); ks=sp.sqrt((1+R**2)/(2+3*R**2))
sub={T:ks*s/(4*pi*mu*(1+s)),O2:ks*ch/(2*mu*(1+s)),O1:O1s}
num={R:sp.Rational(7,5),mu:sp.Rational(1,37),ch:sp.Rational(3,7)}
def N(e): return sp.N(e.subs(sub).subs(num),25)
dR=N(sp.diff(F,R)); S=N(-sp.diff(F,T)); J1=N(-sp.diff(F,O1)); J2=N(-sp.diff(F,O2)); E=N(F)+N(T)*S+N(O1)*J1+N(O2)*J2
M_=3*pi*mu*R*(1+R**2)**sp.Rational(3,2); J1_=pi*mu*R**2*sp.sqrt((1+3*R**2)*(2+3*R**2)); J2_=2*pi*R*mu**2*ch*sp.sqrt(2+3*R**2); S_=4*pi**2*mu**2*R*sp.sqrt(2+3*R**2)*(1+s)
print('dF/dR at (4.1):',sp.N(dR,5)); 
for n,a,b in(('M',E,M_),('J1',J1,J1_),('J2',J2,J2_),('S',S,S_)): print(n,'own',sp.N(a,15),'paper-type formula',sp.N(b.subs(num),15))
# --- own S*_K
P=np.pi
def d_ab(a,b,r2):  # E-J1-J2 and charges of hole
    Xa,Xb=(1-a)*(1+a),(1-b)*(1+b); m=(r2+a*a)*(r2+b*b)*(1+r2)/(2*r2)
    return P*m*(3+a+b-a*b)/(4*Xa*Xb*(1+a)*(1+b)),P*a*m/(2*Xa**2*Xb),P*b*m/(2*Xa*Xb**2),P**2*(r2+a*a)*(r2+b*b)/(2*np.sqrt(r2)*Xa*Xb)
def own(d,j1,j2):
    j1,j2=max(abs(j1),abs(j2)),min(abs(j1),abs(j2))
    f=lambda l:np.log(P*(1-np.exp(l))*(2+np.exp(l))/(8*np.exp(2*l)))-np.log(d); l=brentq(f,-60,-1e-15,xtol=1e-15); e=np.exp(l);a=-np.expm1(l)
    if j2>=P*a*a/(4*e**3): return P**2*a**1.5/(2*e*e),2
    def bof(a,e):
        if j2==0: return 0.0
        g=lambda b:P*b*(1+a)**2*(a+b*b)/2/(2*e*(1+a)*((1-b)*(1+b))**2)-j2   # J2=pi b m/(2 Xa Xb^2), m=(1+a)^2(a+b^2)/2
        return brentq(g,0,1-1e-13,xtol=1e-16)
    def h(l):
        e=np.exp(l);a=-np.expm1(l);b=bof(a,e);m=(1+a)**2*(a+b*b)/2
        return np.log(P*m*(3+a+b-a*b)/(4*e*(1+a)*(1-b)*(1+b)*(1+a)*(1+b)))-np.log(d)
    hi=-1e-13; l=brentq(h,-50,hi,xtol=1e-15); e=np.exp(l);a=-np.expm1(l);b=bof(a,e);m=(1+a)**2*(a+b*b)/2
    if j1>=P*a*m/(2*(e*(1+a))**2*(1-b*b)): return P**2*(a+a*a)*(a+b*b)/(2*np.sqrt(a)*e*(1+a)*(1-b*b)),1
    return np.nan,0
if __name__=='__main__':
    rng=np.random.default_rng(4242); import sys; sys.path.insert(0,'scratch/review9/solution/code'); from gg_entropy import sstar_d
    worst={}; dev=0; n0=0; nt=0
    for eps in (1e-3,.01,.03,.1,.2,1/3,None):
        w=(0,)
        for i in range(250):
            e=eps if eps else 10**rng.uniform(-5,np.log10(1/3)); r=10**rng.uniform(-3,3); c=rng.choice([0,1,rng.uniform()]); u=r*r; m=e*r/np.sqrt(1+u)/2
            num=9*(1+u)**3-u*(1+3*u)*(2+3*u); d0=P*m*r*num/(3*(1+u)**1.5+r*np.sqrt((1+3*u)*(2+3*u)))
            j1=P*m*u*np.sqrt((1+3*u)*(2+3*u)); j2=2*P*r*m*m*c*np.sqrt(2+3*u); S=4*P*P*m*m*r*np.sqrt(2+3*u)*(1+np.sqrt(1-c*c)); d=d0-j2
            so,ph=own(d,j1,j2); st=sstar_d(d,j1,j2)[0]; nt+=1
            if ph==0: n0+=1; so=st
            else: dev=max(dev,abs(so/st-1))
            y=S/so; bound=(2.29*e+6.31*e*e*u)/(1+u)*(1.22 if c else 1)
            assert y*y<=bound*(1+1e-9),(e,r,c,y*y,bound)
            if y>w[0]: w=(y,r,c,ph)
        print('eps',eps,'max S_ring/S*_K (own) = %.4f at R=%.3g chi=%.2f phase %d'%w)
    print('samples',nt,'phase-0 cases',n0,'max |own/sstar-1| = %.1e'%dev)
