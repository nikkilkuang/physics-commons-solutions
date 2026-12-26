"""Convexity inequality of Section 8.3, Step 1:  e_red(Psi)-e_red(Psi_0) >= 2 d_i<d_i Psi_0,xi>, xi=exp^-1_(Psi_0)(Psi), at 240 points for
60 random maps Psi with the axis values of the extreme Kerr-Newman map Psi_0 (J=0.8, Q=0.9); 50 digits.  Written by an independent reviewer (AI agent) of solution.md; the author only merged files, fixed the number of samples and added pass criteria.
usage: python3 indep_convexity.py      Runtime: about 3 s."""
from mpmath import mp, mpf, sqrt, exp, log, cosh, acosh, sin, cos
import mpmath as mpm, random
mp.dps=50; h=mpf(10)**(-11); random.seed(2)
J,Q=mpf('0.8'),mpf('0.9'); m=sqrt((Q*Q+sqrt(Q**4+4*J*J))/2); a=J/m
def P0(x):
    rho=sqrt(x[0]**2+x[1]**2); z=x[2]; r=sqrt(rho**2+z*z); X=z/r; s2=(rho/r)**2; rt=r+m; Sg=rt**2+a*a*X*X
    U=log(r**2*Sg/((rt**2+a*a)**2-a*a*r**2*s2))/2
    return (U-log(rho),a*X/Sg*(-2*a*a*m-2*m**3-(a*a+5*m*m)*r-3*m*r**2+X*X*((a*a+m*m)*r+m*r**2)),-Q*X*(rt**2+a*a)/Sg,Q*a*rt*s2/Sg)
def mk():
    c=[mpf(random.randint(-100,100))/100 for _ in range(16)]; A=mpf(random.choice([1,3,10]))/3
    def P1(x):
        rho2=x[0]**2+x[1]**2; z=x[2]; u,v,ch,ps=P0(x)
        return (u+A*(c[0]*sin(z+c[1])+c[2]*cos(rho2)),v+A*rho2**2*(c[3]+c[4]*sin(z)+c[5]*rho2),ch+A*rho2*(c[6]+c[7]*z+c[8]*cos(rho2)),ps+A*rho2*(c[9]+c[10]*z*z+c[11]*sin(rho2)))
    return P1
def d(q0,q):
    X=q[0]-q0[0]; dv=q[1]-q0[1]+q0[2]*q[3]-q0[3]*q[2]; A=exp(2*q[0])*((q[2]-q0[2])**2+(q[3]-q0[3])**2); B=exp(4*q[0])*dv*dv
    return acosh(sqrt((cosh(X)+exp(-X)*A/2)**2+exp(-2*X)*B))
def sh(x,i,s): y=list(x); y[i]+=s; return y
def en(P,x):
    q=P(x); t=mpf(0)
    for i in range(3):
        D=[(p-n)/(2*h) for p,n in zip(P(sh(x,i,h)),P(sh(x,i,-h)))]
        t+=D[0]**2+exp(4*q[0])*(D[1]+q[2]*D[3]-q[3]*D[2])**2+exp(2*q[0])*(D[2]**2+D[3]**2)
    return t
mn=mpf(10)**9; neg=0; n=0
for t in range(60):
    P1=mk()
    for _ in range(4):
        x=[mpf(random.randint(10,150))/100,mpf(random.randint(-50,50))/100,mpf(random.randint(-200,200))/100]
        def W(i,y):
            q=P1(y); return -(d(P0(sh(y,i,h)),q)**2-d(P0(sh(y,i,-h)),q)**2)/(4*h)
        div=sum((W(i,sh(x,i,h))-W(i,sh(x,i,-h)))/(2*h) for i in range(3))
        e1=en(P1,x); e0=en(P0,x); val=(e1-e0-2*div)/(e1+e0); n+=1
        neg+= val<-mpf(10)**-12; mn=min(mn,val)
print("points:",n," violations:",neg," smallest normalized slack:",mpm.nstr(mn,6))
