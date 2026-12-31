# Lemma 6: dDelta_i/de_j = delta_ij k_i, k_i=-4^{L/l_i} int |Z|^{L/l_i-1} dX / G(c_i) ; own difference quotients for (2.11) with d=0
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.special import beta
c=np.array([0.,1.,3.]);l=np.array([3.,1.,4.]);L=l.sum()
def G(z): return l[0]*(z-c[1])*(z-c[2])+l[1]*(z-c[0])*(z-c[2])+l[2]*(z-c[0])*(z-c[1])
def F(z): return -2*L*(z-c[0])*(z-c[1])*(z-c[2])
def epoly(e): return np.polyfit(c,e,2)
def sep(i,e,side):
    # separatrix of the saddle on X=side near c_i entering 0<X<1, to X=1/2 ; dc/dX=N/(Z G)
    p=epoly(e); N=lambda X,z:(X-.5)*F(z)+np.polyval(p,z)
    # root of N on X=side
    z=c[i]
    for _ in range(50):
        h=1e-7; z-=N(side,z)/((N(side,z+h)-N(side,z-h))/(2*h))
    # slope of the separatrix at the saddle: eigenvector of [[Z'(side)G,0],[F(z),N_c]]
    h=1e-6; Zp=-1. if side==0 else 1.
    a=Zp*G(z); b=(N(side,z+h)-N(side,z-h))/(2*h); s=F(z)/(a-b)
    X0=side+(1e-5 if side==0 else -1e-5)
    r=solve_ivp(lambda X,y:[N(X,y[0])/(X*(X-1)*G(y[0]))],(X0,.5),[z+s*(X0-side)],rtol=1e-11,atol=1e-13,method='LSODA')
    return r.y[0,-1]
M=np.zeros((3,3));h=1e-3
for j in range(3):
    e=np.zeros(3);e[j]=h
    for i in range(3):
        M[i,j]=((sep(i,e,0)-sep(i,e,1))-(sep(i,-e,0)-sep(i,-e,1)))/(2*h)
k=[-4**(L/l[i])*quad(lambda X:(X*(1-X))**(L/l[i]-1),0,1)[0]/G(c[i]) for i in range(3)]
np.set_printoptions(precision=6,suppress=True)
print('difference quotients:\n',M,'\nformula k_i:',np.array(k))
