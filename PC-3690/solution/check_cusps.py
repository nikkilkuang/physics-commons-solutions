"""Check the constant-term algebra in SymPy and the actual face limits numerically."""
from collections import Counter
import json
from math import gcd, isqrt, pi
import numpy as np
import mpmath as mp
import sympy as sp
from ewald import energy, xi, X5, X4, X2, XI_FP
from large_s import chart_planes

half=sp.Rational(1,2)
s,e=sp.symbols('s e')
z=sp.Function('xi')
def algebra():
    expected={1:([0,5],-3), 2:([0,half*5,10],-6),
              3:([0,5,15],-4), 4:([0,half*15],-2)}
    out=[]
    for p in [1,3]:
        for k in range(1,5):
            l=5-k
            exps=[];rows=[]
            for j in range(max(0,p-l),min(p,k)+1):
                h=p-j
                power=(5*j-k*p)*s+half*5*(k-j)*h
                exponent=power.subs(s,half*5)
                assert exponent==half*5*j*(l-h)
                coeff=sp.S.One*sp.prod(z(2*s-k+j-i)/z(2*s-i) for i in range(h))
                if exponent==0:
                    pole=z(1+2*e)/z(5+2*e)
                    levi=1
                    if p==1:
                        if l>1: levi=z(1+2*e)/z(l+2*e)
                    else:
                        pole*=z(2+2*e)/z(4+2*e)
                        if k==1: levi=z(1+2*e)/z(4+2*e)
                        if k==3: levi=z(1+2*e)/z(3+2*e)
                        if k==4: levi=z(1+2*e)*z(2+2*e)/(z(4+2*e)*z(3+2*e))
                    assert sp.cancel(coeff.subs(s,e+5*half)*levi-pole)==0
                    slope=power.diff(s)
                rows.append([j,str(exponent),str(coeff.subs(s,5*half))])
                exps.append(exponent)
            assert (exps,slope)==(([0,5*half*l],-k) if p==1 else expected[k])
            out.append(dict(p=p,k=k,terms=rows,log_slope=int(slope)))
    return out


def J(u,x):
    return mp.gammainc(u,x,mp.inf)/x**u


def fv(n,s,hat=False):
    if n==1:
        return 0. if hat else 1.
    P=np.zeros(21,dtype=np.int64)
    P[0]=1
    for j in range(1,5):P[j*j]=2
    t=P
    for _ in range(1,n): t=np.convolve(t,P)[:21]
    f=-1/(2*s)+(-XI_FP if hat else 1/(2*s-n))
    f+=sum(int(t[k])*(J(s,pi*k)+J(n/2-s,pi*k))/2 for k in range(1,len(t)) if t[k])
    return float(f/xi(2*s))


def rank2four(s,hat,planes):
    u=Counter(np.sum(planes**2,axis=1).astype(int))
    f=(1/(2*s-3)-1/(2*s-1))*float(xi(2))*fv(4,1)
    if hat:
        f+=-X2*(1/(2*s)+XI_FP)-float(mp.diff(xi,2))
    else:
        f+=X2*(1/(2*s-4)-1/(2*s))
    for n,count in u.items():
        # Euclidean radius 6 covers the primitive and imprimitive bivectors.
        for j in range(1,isqrt(36//n)+1):
            a=mp.sqrt(n)*j
            sigma=sum(i for i in range(1,j+1) if j%i==0)
            f+=count*2*sigma/a*(J(2*s-1,2*mp.pi*a)+J(4-2*s-1,2*mp.pi*a))
    return float(f/(xi(2*s)*xi(2*s-1)))


def check():
    planes=chart_planes(6)
    # Lex order of PAIRS, omit all Pluecker coordinates with an index 4.
    planes=planes[np.all(planes[:,[3,6,8,9]]==0,axis=1)]
    e42=rank2four(2.,True,planes)
    e425=rank2four(2.5,False,planes)
    x3=float(xi(3))
    out=[]
    for k in range(1,5):
        l=5-k
        for t in [1.25,1.5]:
            logs=np.log(t)
            u=np.eye(5)
            u[:k,k:]=0.17 # test away from the zero shear as well
            h=u.T@np.diag([t**(-l)]*k+[t**k]*l)@u
            actual=energy(h,3.8,9)
            e1=t**(2.5*l)*fv(k,2.5)-k*logs/(2*X5)
            if l>1:e1+=float(xi(l))/X5*fv(l,l/2,True)
            if k==1: e3=t**5*e425+X2/X5*fv(4,2,True)
            if k==2: e3=t**10*fv(3,2.5)+t**2.5*x3/X5*fv(2,1.5)*fv(3,2)
            if k==3: e3=t**15+t**5*X4/X5*fv(3,2)*fv(2,2)+x3*X2/(X5*X4)*fv(3,1.5,True)
            if k==4: e3=t**7.5*fv(4,2.5)+x3/X5*e42
            e3-=[3,6,4,2][k-1]*X2*logs/(2*X5*X4)
            out.append(dict(k=k,t=t,actual=actual[:2].tolist(),constant=[e1,e3],
                            residual=(actual[:2]-[e1,e3]).tolist()))
    return out

if __name__=='__main__':
    print(json.dumps(dict(algebra=algebra(),numerics=check()),indent=2))
