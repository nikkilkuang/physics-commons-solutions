# Lemma 6 by integrating (2.11) directly (d=0), and a double eye with terms of higher degree (own data)
import numpy as np
from scipy.integrate import solve_ivp, quad
c0=np.array([-0.7,0.4,1.9]); l=np.array([2.0,0.8,1.7]); L=l.sum()
G=lambda c: sum(l[i]*np.prod([c-c0[j] for j in range(3) if j!=i]) for i in range(3))
F=lambda c: -2*L*np.prod(c-c0)
def epoly(e,c): return sum(e[i]*np.prod([(c-c0[j])/(c0[i]-c0[j]) for j in range(3) if j!=i]) for i in range(3))
def sep(i,e,side,X1=0.5,h=1e-5):
    # zero of N at X=side
    from scipy.optimize import brentq
    N=lambda c,X:(X-0.5)*F(c)+epoly(e,c)
    cs=brentq(lambda c:N(c,side),c0[i]-0.2,c0[i]+0.2,xtol=1e-15)
    # slope of the separatrix: eigenvector for X-eigenvalue
    dc=1e-6
    a=(N(cs+dc,side)-N(cs-dc,side))/(2*dc); b=F(cs)      # c' = a (c-cs) + b (X-side)
    mu=(2*side-1)*G(cs)                                  # X' = (2 side-1) G (X-side)
    sl=b/(mu-a)
    X0=side+(h if side==0 else -h)
    f=lambda X,c:[N(c[0],X)/(X*(X-1)*G(c[0]))]
    r=solve_ivp(f,(X0,X1),[cs+sl*(X0-side)],rtol=1e-12,atol=1e-14,method='DOP853')
    return r.y[0,-1]
def Delta(e): return np.array([sep(i,e,0)-sep(i,e,1) for i in range(3)])
h=1e-4
J=np.array([(Delta(h*np.eye(3)[j])-Delta(-h*np.eye(3)[j]))/(2*h) for j in range(3)]).T
k=[-(1/G(c0[i]))*4**(L/l[i])*quad(lambda X:(X*(1-X))**(L/l[i]-1),0,1)[0] for i in range(3)]
print('numerical dDelta/de:\n',np.round(J,6)); print('formula k_i:',np.round(k,6))
