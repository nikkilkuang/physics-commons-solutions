"""All zeros of the FULL determinant det(1-T(k)) of one sector in a rectangle: subdivision with winding numbers, then Newton. For small k only (dense matrices)."""
import numpy as np, scipy.linalg as sla
def dense(X,k):
    X.setk(k); n=X.n; V=np.zeros((X.dim,X.M+1,X.L+1,n),complex)
    for i,(v,m,l) in enumerate(X.free): V[v,m,l,i]=1
    return X.apply(V)[tuple(np.array(X.free).T)]
class Full:
    def __init__(self,X): self.X=X; self.c={}
    def f(self,k):
        """phase and log-modulus of det(1-T(k)) (cached)"""
        k=complex(k); q=self.c.get(k)
        if q is None: s,l=np.linalg.slogdet(np.eye(self.X.n)-dense(self.X,k)); q=self.c[k]=(s,l)
        return q
    def edge(self,a,b,lev=0):
        """phase change of the determinant from a to b, bisected until the phase steps are small and consistent"""
        c=(a+b)/2; fa,fb,fc=self.f(a)[0],self.f(b)[0],self.f(c)[0]; p1=np.angle(fc/fa); p2=np.angle(fb/fc)
        if (abs(p1)<0.7 and abs(p2)<0.7 and abs(p1-p2)<0.5) or lev>30: return p1+p2
        return self.edge(a,c,lev+1)+self.edge(c,b,lev+1)
    def count(self,x0,x1,y0,y1,h=0.13):
        P=[complex(x0,y0),complex(x1,y0),complex(x1,y1),complex(x0,y1)]; t=0.0
        for a,b in zip(P,P[1:]+P[:1]):
            n=max(1,int(np.ceil(abs(b-a)/h))); g=[a+(b-a)*i/n for i in range(n+1)]; t+=sum(self.edge(u,v) for u,v in zip(g,g[1:]))
        n=t/2/np.pi; assert abs(n-round(n))<1e-6; return int(round(n))
    def newton(self,k,it=15):
        for _ in range(it):
            e=1e-5; s0,l0=self.f(k); sp,lp=self.f(k+e); sm,lm=self.f(k-e); st=-1/((sp/s0*np.exp(lp-l0)-sm/s0*np.exp(lm-l0))/(2*e)); k+=st
            if abs(st)<1e-11: return k
            if abs(st)>1: return None
        return None
    def zeros(self,x0,x1,y0,y1,n=None,lev=0):
        n=self.count(x0,x1,y0,y1) if n is None else n
        if n==0: return []
        if n<0: raise RuntimeError("pole of T inside the box")
        if n==1:
            for s in (0.5,0.25,0.75):
                z=self.newton(complex(x0+s*(x1-x0),y0+s*(y1-y0)))
                if z is not None and x0<=z.real<=x1 and y0<=z.imag<=y1: return [z]
        if lev>25: raise RuntimeError("zeros not separated")
        if x1-x0>y1-y0: m=x0+(x1-x0)*0.4987; q=[(x0,m,y0,y1),(m,x1,y0,y1)]
        else: m=y0+(y1-y0)*0.4987; q=[(x0,x1,y0,m),(x0,x1,m,y1)]
        c=[self.count(*b) for b in q]; assert sum(c)==n,(q,c,n); return sum((self.zeros(*b,n=k,lev=lev+1) for b,k in zip(q,c)),[])
