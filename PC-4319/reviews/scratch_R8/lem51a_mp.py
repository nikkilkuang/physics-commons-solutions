# Lemma 5.1(a), j=0,1 near |z|=4mu with 60 digits: is the increase at m=1e-15 in errbounds.log only rounding?
from mpmath import mp, mpf, sqrt, cos, sin, pi, norm, matrix, rand, diff, exp, log
mp.dps=60
import random; random.seed(2)
def setup(P,m,s):
    d=[sqrt(sum((P[0][i]-q[i])**2 for i in range(3))) for q in P[1:]]; sig=sum(1/(2*x) for x in d)
    D=(sig*m)**(mpf(1)/3); R=s*D; c=sig/R; mu=m
    for _ in range(300): mu=m*(1-R**2/4)*(1-mu*c)**3/(1+mu*c)
    return dict(P=P,D=D,R=R,c=c,mu=mu,beta=min(d)/8)
def e(S,x):
    q=[[S['R']*t for t in p] for p in S['P']]; r=[sqrt(sum((x[i]-w[i])**2 for i in range(3))) for w in q]
    mu,c,R=S['mu'],S['c'],S['R']; H=sum(1/(2*t) for t in r); Ha=1/(2*r[0]); x2=sum(t*t for t in x)
    Phi=1+x2/4; N0=(1-x2/4)/Phi; Pq=1+R**2/4; Nq=(1-R**2/4)/Pq
    psi=1+mu/(1-mu*c)*H; phi=1-mu/(1+mu*c)*H; A=1/((1-mu*c)**2*Pq); B=Nq*(1-mu*c)/(1+mu*c)
    return (psi**4/Phi**2-A**2*(1+mu*Ha)**4, (N0*phi/psi)**2-B**2*((1-mu*Ha)/(1+mu*Ha))**2)
P3=[[cos(2*pi*k/3),sin(2*pi*k/3),mpf(0)] for k in range(3)]
for m in ('1e-9','1e-12','1e-15'):
    for s in ('0.5','1','2'):
        S=setup(P3,mpf(m),mpf(s)); w0=w1=0
        for k in range(150):
            z=exp(mpf(random.uniform(float(log(4*S['mu'])),float(log(2*S['beta']*S['D'])))) if k%2 else mpf(random.uniform(0,0.7))+log(4*S['mu']))
            v=[mpf(random.gauss(0,1)) for _ in range(3)]; n=sqrt(sum(t*t for t in v)); u=[t/n for t in v]
            x=[S['R']*P3[0][i]+z*u[i] for i in range(3)]; a=e(S,x); w0=max(w0,max(abs(t) for t in a)/(S['D']*z))
            h=z*mpf(10)**-20
            for i in range(3):
                xp=list(x);xm=list(x);xp[i]+=h;xm[i]-=h; ap,am=e(S,xp),e(S,xm); w1=max(w1,max(abs(p-q)/(2*h) for p,q in zip(ap,am))/S['D'])
        print('m=%s s=%s  sup|e|/(D|z|)=%.3f  sup|de|/D=%.3f'%(m,s,float(w0),float(w1)))
