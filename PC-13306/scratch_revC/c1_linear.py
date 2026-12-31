# Independent check of Step 6: transforms p,q, constant a, matrix, s^2, cosh lower bound, (3.17)
import os
os.environ.setdefault("OMP_NUM_THREADS","4")
import numpy as np
from mpmath import mp, mpf, quad, quadosc, gamma, besselk, sin, cos, pi, inf, sqrt, findroot, exp
from scipy.linalg import expm
mp.dps = 25
def p_closed(xi,al): return 2*gamma(1-2*al)*sin(pi*al)*xi**(2*al-1)
def q_closed(xi,al): return 2*sqrt(pi)/gamma(al)*(xi/2)**(al-mpf(1)/2)*besselk(mpf(1)/2-al,xi)
def G(s,al):
    nu=mpf(1)/2-al
    return 2**(1-nu)/gamma(nu)*s**nu*besselk(nu,s)
def a_num(al):
    f=lambda X: X**(-2*al)-(X*X+1)**(-al)
    return 2*(quad(f,[0,0.01,0.1,1,10])+quad(f,[10,100,1000,inf]))
def pmq_num(xi,al):   # transform of K0-K1 (integrable) by oscillatory quadrature
    f=lambda X:(X**(-2*al)-(X*X+1)**(-al))*cos(xi*X)
    return 2*(quad(f,[0,0.01,0.1,1])+quadosc(f,[1,inf],omega=xi))
for al in [mpf('0.05'),mpf('0.1'),mpf(1)/6]:
    a=a_num(al)
    err=0
    for xi in [mpf('0.3'),mpf(1),mpf('2.7')]:
        d=pmq_num(xi,al)-(p_closed(xi,al)-q_closed(xi,al)); err=max(err,abs(d))
        err=max(err,abs(q_closed(xi,al)-p_closed(xi,al)*G(xi,al)))
    ks=findroot(lambda k:p_closed(k,al)-a, 1.0)
    print("alpha",float(al),"a",float(a),"max err transforms",float(err),"k*",float(ks),"q(k*)",float(q_closed(ks,al)),
          "limit p-q at 0 (xi=1e-4)",float(p_closed(mpf('1e-4'),al)-q_closed(mpf('1e-4'),al)))
    for (t1,t2) in [(1,1),(1,2),(-1,-3),(1,-1),(0.3,5)]:
        ks_=float(ks)
        best=None
        xis=np.linspace(0.02,6,600)
        s2=[t1*t2*float(q_closed(x,al))**2-0.25*(t1+t2)**2*(float(p_closed(x,al))-float(a))**2 for x in xis]
        s2=np.array(s2)
        # brute-force eigenvalues of -i xi A
        rates=[]
        for x in xis:
            P=float(p_closed(x,al));Q=float(q_closed(x,al))
            A=np.array([[t1*P,-t2*Q],[t1*Q,-t2*P+(t1+t2)*float(a)]])
            rates.append(np.max((-1j*x*np.linalg.eigvals(A)).real))
        rates=np.array(rates)
        pred=np.where(s2>0,xis*np.sqrt(np.maximum(s2,0)),0)
        print("   theta",(t1,t2),"max growth",rates.max(),"at xi",xis[rates.argmax()],"| max|rate-pred|",np.abs(rates-pred).max(),"| unstable set",(xis[s2>0].min(),xis[s2>0].max()) if (s2>0).any() else None)
        # cosh lower bound for second component starting from (0,1)
        ok=True
        if (s2>0).any():
            for x in xis[s2>0][::7]:
                P=float(p_closed(x,al));Q=float(q_closed(x,al))
                A=np.array([[t1*P,-t2*Q],[t1*Q,-t2*P+(t1+t2)*float(a)]])
                S=np.sqrt(t1*t2*Q**2-0.25*(t1+t2)**2*(P-float(a))**2)
                for tau in [0.5,2,5]:
                    v=expm(-1j*x*A*tau)@np.array([0,1.0])
                    if abs(v[1])<np.cosh(x*S*tau)*(1-1e-9): ok=False
            print("      cosh lower bound holds:",ok)
