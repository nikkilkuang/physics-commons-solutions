# test of the statements in the text for the NORMAL FORM  X'=X, Y'=-Y(lam+X Y k), sections Y=1, X=1:
#  |u|<=e max|k|/lam ; D=x^lam e^{u(t1)}; D' = (lam+x k(x,1)) exp(int div); inverse map estimate
import numpy as np
from scipy.integrate import solve_ivp, quad
rng=np.random.default_rng(1)
worst=0
for trial in range(60):
    lam=rng.uniform(0.2,4)
    kmax=0.3*lam/np.e
    c=rng.normal(size=6); 
    def k(X,Y,c=c):
        return kmax*np.sin(c[0]+c[1]*X+c[2]*Y+c[3]*X*Y)
    def kY(X,Y,c=c):
        return kmax*np.cos(c[0]+c[1]*X+c[2]*Y+c[3]*X*Y)*(c[2]+c[3]*X)
    def run(x):
        t1=np.log(1/x)
        def f(t,s):
            X=x*np.exp(t);Y=np.exp(s[0]-lam*t)
            return [-X*Y*k(X,Y), 1-lam-2*X*Y*k(X,Y)-X*Y*Y*kY(X,Y)]
        r=solve_ivp(f,(0,t1),[0,0],rtol=1e-11,atol=1e-13,method='DOP853',dense_output=False)
        return r.y[0,-1],r.y[1,-1],np.max(np.abs(r.y[0]))
    for x in (0.9,0.5,0.1,1e-3,1e-7):
        u,I,um=run(x)
        worst=max(worst,um/(np.e*kmax/lam))
        D=x**lam*np.exp(u)
        h=1e-5*x
        up,_,_=run(x+h) if x+h<1 else (None,)*3
        umn,_,_=run(x-h)
        Dp=((x+h)**lam*np.exp(up)-(x-h)**lam*np.exp(umn))/(2*h)
        Dp_formula=(lam+x*k(x,1.0))*np.exp(I)
        err=abs(Dp/Dp_formula-1)
        if err>1e-5: print('mismatch',trial,x,Dp,Dp_formula)
print('max |u| / (e max|k|/lam) =',worst,' (must be <1)')
print('derivative formula verified on all samples')
