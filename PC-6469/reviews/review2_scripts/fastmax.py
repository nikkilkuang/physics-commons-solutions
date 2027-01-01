"""Phase-agnostic S*: maximise S over ALL Kerr-AdS5 holes (r,a,b), a,b in (-1,1), such that q - q_hole lies in the gas cone.
At fixed (a,b) the charges are m*(e,j1,j2) and the cone condition is E - m e >= |J1-m j1|+|J2-m j2|, true for 0<=m<=mmax(a,b); S grows with m on the T>=0 branch."""
import numpy as np
pi=np.pi
def S_ab(d,J1,J2,a,b,ea,eb):
    """a,b signed, ea=1-|a|, eb=1-|b|; returns S at m=mmax, and (m,y)"""
    X,Y=ea*(1+np.abs(a)),eb*(1+np.abs(b)); dd=pi*(3+np.abs(a)+np.abs(b)-np.abs(a*b))/(4*X*Y*(1+np.abs(a))*(1+np.abs(b))); j1=pi*a/(2*X*X*Y); j2=pi*b/(2*X*Y*Y)
    # f(m)= d+J1+J2 - m(dd+|j1|+|j2|) - |J1-m j1|-|J2-m j2|  (J1,J2>=0)
    f=lambda m: d-m*dd-np.where(j1>0,2*np.maximum(m*j1-J1,0),2*m*np.abs(j1))-np.where(j2>0,2*np.maximum(m*j2-J2,0),2*m*np.abs(j2))
    hi=d/dd; lo=np.zeros_like(hi)
    for _ in range(60): mid=.5*(lo+hi); up=f(mid)>=0; lo=np.where(up,mid,lo); hi=np.where(up,hi,mid)
    m=lo; y=np.sqrt(2*m)+2*m+1e-300                                    # above the largest root? p(y)=(y+a2)(y+b2)(1+y)-2 m y
    a2,b2=a*a,b*b; P=lambda y:(y+a2)*(y+b2)*(1+y)-2*m*y; dP=lambda y:(y+b2)*(1+y)+(y+a2)*(1+y)+(y+a2)*(y+b2)-2*m
    for _ in range(80):
        st=P(y)/dP(y); y=np.maximum(y-np.where(np.isfinite(st),st,0),1e-300)
    good=(np.abs(P(y))<1e-9*(2*m*y+a2*b2))&(dP(y)>=-1e-9*m)
    S=pi**2*(y+a2)*(y+b2)/(2*np.sqrt(y)*X*Y); return np.where(good,S,-1.),m,y
def smax(d,J1,J2,n=121,rounds=16,lo=-14.):
    best=-1; arg=None
    for sa in (1,-1):
        for sb in (1,-1):
            c=np.array([lo/2,lo/2]); w=np.array([-lo/2,-lo/2])
            b0=-1
            for k in range(rounds):
                g=[np.clip(np.linspace(c[i]-w[i],c[i]+w[i],n),-40,0) for i in (0,1)]; A,B=np.meshgrid(*g,indexing='ij'); ea,eb=np.exp(A),np.exp(B)
                s,_,_=S_ab(d,J1,J2,sa*(-np.expm1(A)),sb*(-np.expm1(B)),ea,eb); i=np.unravel_index(np.argmax(s),s.shape)
                if s[i]>b0: b0=s[i]; c=np.array([A[i],B[i]])
                w=w*.3
            if b0>best: best=b0; arg=(sa*(-np.expm1(c[0])),sb*(-np.expm1(c[1])))
    return best,arg
