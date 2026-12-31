# Tests the monotonicity/convexity claims behind Theorem 1 on random (lambda, C): number of sign changes of psi'(x) (d=2) and H'(s) (d=3)
# on each interval where radii can live, and the exclusion between the two intervals. No Bessel functions except the elementary lower bounds.
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1])); n=int(sys.argv[2])
def sc(v): 
    v=v[np.isfinite(v)&(v!=0)]; return int(np.sum(np.sign(v[1:])!=np.sign(v[:-1])))
worst={}
def rec(k,v): worst[k]=max(worst.get(k,-9),v)
for _ in range(n):
    l=np.exp(rng.uniform(np.log(0.01),np.log(100))); C=rng.choice([-1,1])*np.exp(rng.uniform(np.log(1e-3),np.log(1e4)))
    big=1e3*(1+abs(C))*(1+1/l**2)
    # d=2, variable x=s^2
    dpsi=lambda x: 1/(2*x)-(2/(x+C)**2+(l-1)/x**2)/l**2
    psi=lambda x: np.log(x)/2+(2/(x+C)+(l-1)/x)/l**2
    H=lambda s: 1/s+(-3/(s**3+C)-2*(l-1)/s**3)/l**2
    dH=lambda s: -1/s**2+(9*s**2/(s**3+C)**2+6*(l-1)/s**4)/l**2
    if C<0:
        M=-C
        lo=1.0 if l>1 else 1e-6
        if M>lo:
            x=lo+(M-lo)*(1-np.cos(np.linspace(0,np.pi,4001)[1:-1]))/2; rec('d2 C<0 inner turning points',sc(dpsi(x)))
            y=M*(1+np.geomspace(1e-9,1e6,4001)); 
            # exclusion: value of psi at any inner point < value at any outer point
            rec('d2 C<0 max(inner)-min(outer) (must be <0)',np.max(psi(x))-np.min(psi(y)))
        y=M*(1+np.geomspace(1e-9,1e6,4001)); rec('d2 C<0 outer turning points',sc(dpsi(y)))
        c=M**(1/3); lo=np.sqrt(3.) if l>1 else 1e-3
        if c>lo:
            x=lo+(c-lo)*(1-np.cos(np.linspace(0,np.pi,4001)[1:-1]))/2; rec('d3 C<0 inner turning points',sc(dH(x)))
            y=c*(1+np.geomspace(1e-9,1e4,4001))
            if l>1: rec('d3 C<0 l>1 max(outer H)-min(inner H) (must be <0)',np.max(H(y))-np.min(H(x)))
        y=c*(1+np.geomspace(1e-9,1e4,4001))
        if l>=1: rec('d3 C<0 l>=1 outer turning points',sc(dH(y)))
    else:
        if l>=1:
            x=np.geomspace(2*(l+1)/l**2,big*10,4001)[1:]; rec('d2 C>0 l>=1 min -psi\' beyond x_c (must be <0)',np.max(-dpsi(x)*x))
            s=np.geomspace(np.sqrt(6*l+3)/l,big,4001)[1:]; rec('d3 C>0 l>=1 max H\' beyond s_c (must be <=0)',np.max(dH(s)*s**2))
        else:
            x=np.geomspace(1e-8,big*10,8001); rec('d2 C>0 l<1 turning points (<=2)',sc(dpsi(x)))
for k,v in worst.items(): print(k,':',v)
