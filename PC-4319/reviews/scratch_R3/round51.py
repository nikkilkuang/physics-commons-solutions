# is the growth of sup |e|/(D|z|) at m=1e-15 in lem5.out only rounding?  recompute with 50 digits
from mpmath import mp, mpf, sqrt, cos, sin, pi
import random
mp.dps=50; random.seed(1)
for n in (3,5):
    P=[(cos(2*pi*j/n),sin(2*pi*j/n),mpf(0)) for j in range(n)]
    sig=sum(1/(2*sqrt(sum((P[0][i]-P[b][i])**2 for i in range(3)))) for b in range(1,n))
    beta=min(sqrt(sum((P[0][i]-P[b][i])**2 for i in range(3))) for b in range(1,n))/8
    for m in (mpf(10)**-9,mpf(10)**-13,mpf(10)**-15):
        mx=0
        for s in (mpf(1)/2,mpf(1),mpf('1.37'),mpf(2)):
            D=(sig*m)**(mpf(1)/3); R=s*D; c=sig/R; mu=m
            for _ in range(100): mu=m*(1-R**2/4)*(1-mu*c)**3/(1+mu*c)
            Ph=1+R**2/4; A=1/((1-mu*c)**2*Ph); B=(1-R**2/4)/Ph*(1-mu*c)/(1+mu*c)
            for _ in range(400):
                v=[random.gauss(0,1) for _ in range(3)]; nv=sqrt(sum(x*x for x in v)); lo,hi=4*mu,2*beta*D
                rho=lo*(hi/lo)**mpf(random.choice([0,0,random.random()])); z=[rho*x/nv for x in v]
                x=[z[i]+R*P[0][i] for i in range(3)]; r2=sum(t*t for t in x)
                Ha=1/(2*rho); H=Ha+sum(1/(2*sqrt(sum((x[i]-R*P[b][i])**2 for i in range(3)))) for b in range(1,n))
                psi=1+mu/(1-mu*c)*H; phi=1-mu/(1+mu*c)*H; F=1+r2/4; N0=(1-r2/4)/F
                et=(N0*phi/psi)**2-(B*(1-mu*Ha)/(1+mu*Ha))**2; es=psi**4/F**2-A**2*(1+mu*Ha)**4
                mx=max(mx,abs(et)/(D*rho),abs(es)/(D*rho))
        print('n=%d m=%s  sup|e|/(D|z|) = %s'%(n,mp.nstr(m,2),mp.nstr(mx,6)))
