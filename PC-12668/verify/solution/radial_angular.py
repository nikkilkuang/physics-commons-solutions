"""First normal correction to the finite-distortion slow radial solution."""
import numpy as np
from numpy.polynomial import Chebyshev as Cheb
from scipy.linalg import solve


def differentiation(n, evaluation=None):
    """Rows give values and derivatives with respect to x in [0,1]."""
    grid=(1-np.cos(np.pi*np.arange(n)/(n-1)))/2
    pts=grid if evaluation is None else np.asarray(evaluation)
    basis=[Cheb.basis(i,domain=[0,1]) for i in range(n)]
    source=np.column_stack([p(grid) for p in basis])
    return grid,tuple(solve(source.T,np.array([p.deriv(j)(pts) for p in basis])).T
                      for j in range(3))


def normal(t,S=1.,a=-10/171,n=33):
    x,(Id,D,DD)=differentiation(n)
    m=1-2*x
    w=x*(1-x)
    k=np.exp(t)
    p=k*(1-x)+x/k
    c=2*x/(k*p)-1
    # b^2 and (d_xi b^2)/[x(1-x)]
    W=3/p**4
    dW=-8*W*(1/k-k)/p
    wp=12*S+4*a*W**2
    wm=-12*S+4*a*W**2
    anchor=differentiation(n,[.5])[1][0][0]
    def scalar(A,rhs,coef):
        bordered=np.block([[A,np.full((n,1),coef)],[anchor[None,:],np.zeros((1,1))]])
        y=solve(bordered,np.r_[rhs,0.])
        return y[:-1],y[-1]
    lapse,kap=scalar(4*w[:,None]*DD+6*m[:,None]*D,-p**2*wm,4.)
    v=(lapse[0]-lapse[-1])/3
    X=np.cosh(2*t)-1
    delta=S+9*a
    vt=-2*np.sinh(2*t)*(8*delta+288*a*X/5)/24
    assert abs(v-vt)<1e-8*max(1,abs(v)),(v,vt)
    op=2*w[:,None]*DD+2*m[:,None]*D
    U,cu=scalar(op,-D@lapse-3*v,1.)
    # S_A/(6w) = tanh(A) p² wp/3 -8 a (d_xi W)/p².
    A,ca=scalar(op,-D@lapse+v-c*p*p*wp/3+8*a*w*dW/p**2,1.)
    # The normal-to-geodesic angle is pi/2 + eps sqrt(w) B.
    B=solve(4*w[:,None]*DD+8*m[:,None]*D-8*Id,
            4*p*wp/3+8*a*c*dW/p)
    dc=(3*(A[0]-A[-1])+U[0]-U[-1]-2*(lapse[0]+lapse[-1]))/4
    common=(2*(lapse[0]+dc)-3*A[0]-U[0])/4
    A+=common
    U+=common
    conf=lapse+dc
    constraints=[
        cu,ca,
        2*conf[0]-3*A[0]-U[0],2*conf[-1]+3*A[-1]+U[-1],
        np.max(abs(-2*(4*w*(DD@conf)+2*m*(D@conf))-(6*D@A+2*D@U-p*p*wp))),
    ]
    return x,np.array([lapse,conf,U,A,B]),kap,v,np.asarray(constraints)


if __name__=='__main__':
    for t in (0.,.2,.45,np.log(2)):
        for n in (25,41):
            x,V,kap,v,res=normal(t,n=n)
            print(t,n,'kappa',kap,'t_z/eps',v,'defects',res,
                  'area/eps',Cheb.fit(x,V[1],n-1,domain=[0,1]).integ()(1)
                  -Cheb.fit(x,V[1],n-1,domain=[0,1]).integ()(0))
