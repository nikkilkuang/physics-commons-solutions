"""e_i of Lemma 3.6 on barely-H^2 data: f_i' has a |x-c|^(0.51) singularity AT the centre, so F_i'(X)-F_i'(0) ~ delta^(.51). Report e_i/delta^(2al).
u_ext arbitrary smooth; B_ik uses boundary data at +-r. Same formula for e_i as in the manuscript."""
import numpy as np
from check_36_312 import U1,U2,U1x,U1y,U2x,U2y
r=0.5; sg=(-1,1); th=(1.3,.6); c=0.01
f=[lambda x: 0.02*np.sin(2*x)+0.05*np.abs(x-c)**1.51, lambda x: 0.02*np.sin(2*x)+0.09*np.abs(x-c)**1.51+gap+0.1*(x-c)**2+gap**(1/3)*0.5*(x-c)]
fp=[lambda x: 0.04*np.cos(2*x)+0.05*1.51*np.sign(x-c)*np.abs(x-c)**.51, lambda x: 0.04*np.cos(2*x)+0.09*1.51*np.sign(x-c)*np.abs(x-c)**.51+0.2*(x-c)+gap**(1/3)*0.5]
W=[lambda X,d: np.sqrt(d)*(-0.08*np.sin(2*(c+d*X))+0.05*1.51*.51*(d*np.abs(X))**(-.49)), lambda X,d: np.sqrt(d)*(-0.08*np.sin(2*(c+d*X))+0.09*1.51*.51*(d*np.abs(X))**(-.49)+0.2)]
psi=(np.polynomial.Polynomial([1,0,-1])**6)*np.polynomial.Polynomial([1,0.5]); p1=psi.deriv(1)
g,w=np.polynomial.legendre.leggauss(60); t=(g+1)/2; X=np.concatenate((t**2,-t**2)); Xw=np.concatenate((w*t,w*t))   # x=t^2 grading at 0
for al in (0.02,0.1,1/6):
    out=[]
    for d in (1e-2,1e-4,1e-6,1e-8,1e-10):
        gap=d; row=[]
        for i in (0,1):
            K=lambda a,b:(a*a+b*b)**(-al); x=c+d*X
            def br(x):
                y=f[i](x);p=fp[i](x); B=0
                for k in (0,1):
                    h=lambda xp: K(x-xp,y-f[k](xp))*(fp[k](xp)-p); B=B-sg[k]*th[k]*(h(r)-h(-r))
                return B+U2x(x,y)+p*(U2y(x,y)-U1x(x,y))-p*p*U1y(x,y)
            e1=np.sum(Xw*p1(X)*W[i](X,d)*(U1(x,f[i](x))-U1(c,f[0](c))))*d**(2*al-1); e2=-d**(2*al-.5)*np.sum(Xw*p1(X)*(br(x)-br(np.array(c))))
            row.append(abs(e1+e2)/d**(2*al))
        out.append(row)
    print(f"al={al:.3f}: |e_1|/delta^(2al), |e_2|/delta^(2al) for delta=1e-2..1e-10:"," ".join(f"({a:.3f},{b:.3f})" for a,b in out))
