"""S0: compare (1.5) (area form) with (1.6) (contour form, sign as printed) of arXiv:2509.01687 for an ellipse.
c_alpha = 1. Point outside and point on the boundary."""
import numpy as np
from scipy.integrate import dblquad
def area(x, al, a=1.0, b=0.7):
    # substitute y = x + r(cos,sin): the integral of (x-y)^perp/|x-y|^(2+2al) in polar coordinates around x, x outside ellipse
    f=lambda r,ph,i:( (lambda X: ( -X[1], X[0])[i]/(X[0]**2+X[1]**2)**(1+al))((x[0]-a*r*np.cos(ph), x[1]-b*r*np.sin(ph))) )*a*b*r
    return [dblquad(lambda r,ph:f(r,ph,i),0,2*np.pi,0,1,epsabs=1e-10,epsrel=1e-10)[0] for i in (0,1)]
def contour(x, al, a=1.0, b=0.7, N=4000):
    t=2*np.pi*(np.arange(N)+.5)/N
    zx,zy=a*np.cos(t),b*np.sin(t); dx,dy=-a*np.sin(t),b*np.cos(t)      # counterclockwise
    K=1/(2*al)*((x[0]-zx)**2+(x[1]-zy)**2)**(-al)
    return [np.sum(K*dx)*2*np.pi/N, np.sum(K*dy)*2*np.pi/N]            # + int K dz (no minus sign)
for al in (0.05,1/6):
    for x in ((0.3,1.1),(1.4,-0.2)):
        A=area(x,al); C=contour(x,al)
        print(f"alpha={al:.4f} x={x} area form (1.5)={A[0]:+.8f},{A[1]:+.8f}   +oint K dz={C[0]:+.8f},{C[1]:+.8f}")
