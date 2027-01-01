"""Prop. 4 and Sec. 4.1/4.3: own checks (formulas typed from the text)."""
import numpy as np, sympy as sp
from sstar_own import sstar
pi=np.pi
# (i) bounds on h
u=np.logspace(-10,10,200001); R=np.sqrt(u); h=3*(1+u)**1.5-R*np.sqrt((1+3*u)*(2+3*u)); q=h/np.sqrt(1+u)
# for large u use series-safe form h=(A^2-B^2)/(A+B)
A=3*(1+u)**1.5; B=R*np.sqrt((1+3*u)*(2+3*u)); h=(9*(1+u)**3-u*(1+3*u)*(2+3*u))/(A+B); q=h/np.sqrt(1+u)
print('h/sqrt(1+R^2): min %.4f at R=%.3f, max %.4f'%(q.min(),R[q.argmin()],q.max()))
U=sp.Symbol('u'); c=sp.Rational(23,25); print('9(1+u)(1+u-c)^2-u(1+3u)(2+3u) =',sp.expand(9*(1+U)*(1+U-c)**2-U*(1+3*U)*(2+3*U)),' disc',sp.discriminant(sp.expand(9*(1+U)*(1+U-c)**2-U*(1+3*U)*(2+3*U)),U))
# bound (4.2) against direct evaluation with own S*, incl. chi
def ring(R,eps,chi):
    r0=eps*R/np.sqrt(1+R*R); mu=r0/2; c2=np.sqrt(2+3*R*R); s=np.sqrt(1-chi*chi); u=R*R
    A=3*(1+u)**1.5; B=R*np.sqrt((1+3*u)*(2+3*u)); h=(9*(1+u)**3-u*(1+3*u)*(2+3*u))/(A+B)
    d0=pi*mu*R*h; J1=pi*mu*R*R*np.sqrt((1+3*u)*(2+3*u)); J2=2*pi*R*mu*mu*chi*c2; S=4*pi**2*mu**2*R*c2*(1+s); return d0-J2,J1,J2,S
mx={}; viol=0; worst=0
for eps in (.001,.01,.03,.1,.2,1/3):
    m=(0,)
    for R_ in np.logspace(-3,3,61):
        for chi in (0,.3,.6,.9,1.):
            d,J1,J2,S=ring(R_,eps,chi); s,_=sstar(d,J1,J2); 
            if not np.isfinite(s): continue
            q=S/s; b2=(2.29*eps+6.31*eps**2*R_**2)/(1+R_**2)*1.22
            if q*q>b2*(1+1e-9): viol+=1
            m=max(m,(q,R_,chi))
    mx[eps]=m
print('sup of leading-order S/S*: ',{round(k,3):(round(v[0],3),'R=%.3g chi=%.1f'%v[1:]) for k,v in mx.items()},' violations of 1.22*(4.2):',viol)
# chi factor
e=1/3; x=np.linspace(0,1,10001); f=((1+np.sqrt(1-x*x))/2)**2*(1-np.sqrt(3)/2.76*e*x)**-3; print('largest spin factor at eps=1/3: %.4f'%f.max(),'; bound at eps=1/3: %.3f, times factor %.3f'%(max((2.29*e+6.31*e*e*t)/(1+t) for t in np.logspace(-8,8,1001)),f.max()*max((2.29*e+6.31*e*e*t)/(1+t) for t in np.logspace(-8,8,1001))))
# 4.1: no fold
Rs,mu,ch=sp.symbols('R mu chi',positive=True); V=1+Rs**2; ca=sp.sqrt(2+3*Rs**2); sa=sp.sqrt(1+3*Rs**2); M=3*sp.pi*mu*Rs*V**sp.Rational(3,2); J1=sp.pi*mu*Rs**2*sa*ca; J2=2*sp.pi*Rs*mu**2*ch*ca
J=sp.Matrix([M,J1,J2]).jacobian([Rs,mu,ch]).det(); print('Jacobian ratio to the text:',sp.simplify(J/(-12*sp.pi**3*mu**3*Rs**3*sp.sqrt(V)*(1+7*Rs**2+9*Rs**4)/sa)))
# 4.3: near-cancellation of the two terms of delta
R=np.logspace(-4,4,4001); D=R*np.sqrt(1+R*R); K=np.sqrt((1+R*R)/(2+3*R*R)); O=np.sqrt((1+R*R)*(1+3*R*R)/(R*R*(2+3*R*R))); ut=1/K; zt=O*R*R/(D*K)
lu=(1+R*R-O*R*R)/K                                   # -L.u with L=d_t+d_psi, u=(d_t+O d_psi)/|K|
zz=np.array([O*R*R/(D*K)*np.ones_like(R),(1+R*R)/(D*K)])   # z^t, z^psi: unit spacelike, orthogonal to u
lz=-(-(1+R*R)*zz[0]+R*R*zz[1])
t1=1*lu*ut; t2=.5*lz*zt; print('sum of moduli/difference: %.4f..%.4f, ends %.4f %.4f'%(((abs(t1)+abs(t2))/abs(t1-t2)).min(),((abs(t1)+abs(t2))/abs(t1-t2)).max(),((abs(t1)+abs(t2))/abs(t1-t2))[0],((abs(t1)+abs(t2))/abs(t1-t2))[-1]))
u_=R*R; h=(9*(1+u_)**3-u_*(1+3*u_)*(2+3*u_))/(3*(1+u_)**1.5+R*np.sqrt((1+3*u_)*(2+3*u_))); print('delta formula: max rel. dev. from M-J1: %.1e'%np.abs(2*pi*D*(t1-t2)/(pi*R*h)-1).max())
