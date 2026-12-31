# floating point exploration: for each lambda list all matched ball pairs (r,R), r<R<=S, by segment intersection
# of the compactified curve s -> (A(s), C(s)); then refine by Newton and look for shared radii (triples).
import numpy as np, sys
from scipy.special import j0,j1
def coef(d,s):
    if d==2:
        # d0=-s J1/J0, d1=s J0/J1-1 ; keep numerators/denominators
        return -s*j1(s), j0(s), s*j0(s)-j1(s), j1(s)
    S,Cc=np.sin(s),np.cos(s)
    return s*Cc-S, S, s*s*S-2*(S-s*Cc), S-s*Cc
def AC(d,s,l):
    n0,m0,n1,m1=coef(d,s)
    if d==2:
        return np.log(s)-m0/(l*n0), s*s*(m1-l*n1)/(m1+l*n1)
    return s*(m0/(m0+l*n0)-1), s**3*(m1-l*n1)/(2*m1+l*n1)
def refine(d,l,x,y):
    v=np.array([x,y])
    def f(v):
        a,c=AC(d,v,l); return np.array([a[0]-a[1],(c[0]-c[1])/v[0]**d])
    for _ in range(30):
        F=f(v); J=np.empty((2,2))
        for k in range(2):
            h=1e-6*max(1,v[k]); e=np.zeros(2); e[k]=h; J[:,k]=(f(v+e)-f(v-e))/(2*h)
        try: dx=np.linalg.solve(J,-F)
        except np.linalg.LinAlgError: return None
        v=v+dx
        if v.min()<=0.02: return None
        if np.abs(dx).max()<1e-12: break
    return v if np.abs(f(v)).max()<1e-8 else None
def pairs(d,l,S,N):
    s=np.linspace(0.05,S,N); a,c=AC(d,s,l)
    X=np.arctan(a); Y=np.arctan(np.sign(c)*np.abs(c)**(1/d)/3)     # bounded chart
    dx=np.diff(X); dy=np.diff(Y); good=(np.abs(dx)<0.3)&(np.abs(dy)<0.3); I=np.where(good)[0]
    res=[]
    xmin=np.minimum(X[:-1],X[1:]);xmax=np.maximum(X[:-1],X[1:]);ymin=np.minimum(Y[:-1],Y[1:]);ymax=np.maximum(Y[:-1],Y[1:])
    for i in I:
        J=I[I>i+3]
        J=J[(xmin[J]<=xmax[i])&(xmax[J]>=xmin[i])&(ymin[J]<=ymax[i])&(ymax[J]>=ymin[i])]
        if len(J)==0: continue
        det=dx[i]*(-dy[J])+dx[J]*dy[i]; bx=X[J]-X[i]; by=Y[J]-Y[i]
        with np.errstate(all='ignore'):
            t=(bx*(-dy[J])+dx[J]*by)/det; u=(dx[i]*by-dy[i]*bx)/det
        for j,tt,uu in zip(J,t,u):
            if -0.05<=tt<=1.05 and -0.05<=uu<=1.05:
                v=refine(d,l,s[i]+tt*(s[i+1]-s[i]),s[j]+uu*(s[j+1]-s[j]))
                if v is not None and v[1]-v[0]>1e-2 and v[1]<=S*1.02: res.append((round(v[0],9),round(v[1],9)))
    return sorted(set(res))
if __name__=="__main__":
    d=int(sys.argv[1]); S=float(sys.argv[2]); lo,hi,n=float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5])
    for l in np.exp(np.linspace(np.log(lo),np.log(hi),n)):
        P=pairs(d,l,S,3000); a,c=(AC(d,np.array([p[0] for p in P]),l) if P else ([],[]))
        for p,aa,cc in zip(P,a,c): print("%d %.8g %.8f %.8f %.6g %.6g"%(d,l,p[0],p[1],aa,-cc),flush=True)
