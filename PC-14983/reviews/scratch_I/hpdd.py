import sys, time, numpy as np
from ddtay import *
ORD=44
r5=mp.sqrt(5)
G1=lambda t:mpf(0)
G2=lambda t:t*t-3*t
G3=lambda t:2*t*t-10*t+10
def pm(a,b):
    r={}
    for (i,j),c in a.items():
        for (k,l),d in b.items(): r[(i+k,j+l)]=r.get((i+k,j+l),mpf(0))+c*d
    return r
def pa(*L):
    r={}
    for a in L:
        for k,c in a.items(): r[k]=r.get(k,mpf(0))+c
    return {k:c for k,c in r.items() if c!=0}
def ps(a,s): return {k:c*s for k,c in a.items()}
def base(l):
    g=[{},{(2,0):mpf(1),(1,0):mpf(-3)},{(2,0):mpf(2),(1,0):mpf(-10),(0,0):mpf(10)}]
    dg=[{},{(1,0):mpf(2),(0,0):mpf(-3)},{(1,0):mpf(4),(0,0):mpf(-10)}]
    f=[pa({(0,1):mpf(1)},ps(gi,-1)) for gi in g]
    P={};Q={}
    for i in range(3):
        j,k=[t for t in range(3) if t!=i]; w=ps(pm(f[j],f[k]),mpf(l[i])); P=pa(P,w)
        if dg[i]: Q=pa(Q,pm(w,dg[i]))
    return P,Q
Z0={'M':(0,0),'S1':((5-r5)/2,0),'I':(2,-2),'J':(3,0),'S2':((5+r5)/2,0),'N':(5,10)}
ARR={'S2J':(3.3125,G1,-1),'JI':(2.5,G2,-1),'IS1':(1.6875,G3,-1),'S1M':(0.6875,G1,-1),'MI':(1.0,G2,1),'IS2':(2.8125,G3,1),'S1J':(2.1875,G1,1),'JN':(4.0,G2,1),'NS2':(4.3125,G3,-1)}
names=list(ARR); xs=np.array([ARR[n][0] for n in names]); ye=np.array([float(ARR[n][1](mpf(ARR[n][0]))) for n in names]); dr=np.array([float(ARR[n][2]) for n in names])
box=np.array([-2.0,7.0,-6.0,20.0])
mon=[(0,0),(1,0),(2,0),(3,0),(4,0),(0,1),(1,1),(2,1),(0,2)]
SEP={'S2J':(('S2','u',-1),('J','s',1)),'JI':(('J','u',-1),('I','s',1)),'IS1':(('I','u',-1),('S1','s',1)),'S1M':(('S1','u',-1),('M','s',1)),
 'MI':(('M','u',1),('I','s',-1)),'IS2':(('I','u',1),('S2','s',-1)),'S1J':(('S1','u',1),('J','s',-1)),'JN':(('J','u',1),('N','s',-1)),'NS2':(('N','u',-1),('S2','s',1))}
class Field:
    def __init__(s,P,Q,mu):
        s.P=P;s.Q=dict(Q)
        for k,m in zip(mon,mu): s.Q[k]=s.Q.get(k,mpf(0))+m
        s.pa=toarr(P);s.qa=toarr(s.Q);s.man={};s.sad={}
        for n,z in Z0.items(): s.sad[n]=newton(s.P,s.Q,z)
    def M(s,n,wh):
        if (n,wh) not in s.man: s.man[(n,wh)]=manifold(s.P,s.Q,s.sad[n][0],s.sad[n][1],wh)
        return s.man[(n,wh)]
    def expo(s,n):
        w=s.M(n,'u')[3]; return -w[0]/w[1]
    def orbit(s,n,wh,side,ncross=1,maxsteps=4000):
        X,Y,lam,w=s.M(n,wh); z=start(X,Y,side); return s.follow(z,1 if wh=='u' else -1,ncross,maxsteps)
    def follow(s,z,sgn,ncross=1,maxsteps=4000,tol=0.45):
        out=np.zeros((ncross+1,5))
        nc=run(todd(z[0]),todd(z[1]),s.pa,s.qa,float(sgn),xs,ye,dr,tol,ncross,box,maxsteps,out,ORD)
        s.end=out[nc,0]
        return [(names[int(out[k,0])],frdd(out[k,1],out[k,2]),out[k,3]) for k in range(nc)]
def first(res,nm):
    for r in res:
        if r[0]==nm: return r[1]
    return None
def sepy(F,a,who): return first(F.orbit(*SEP[a][who],1),a)
def gaps(F): return [sepy(F,a,0)-sepy(F,a,1) for a in names]
def getJ(P,Q,h=mpf(10)**(-9)):
    b=[gaps(Field(P,Q,[h if i==k else mpf(0) for i in range(9)])) for k in range(9)]
    c=[gaps(Field(P,Q,[-h if i==k else mpf(0) for i in range(9)])) for k in range(9)]
    return matrix(9,9), np.array([[float((b[k][i]-c[k][i])/(2*h)) for k in range(9)] for i in range(9)])
if __name__=='__main__':
    t0=time.time(); P,Q=base((3,1,4)); F=Field(P,Q,[mpf(0)]*9); print('fields',time.time()-t0)
    b=gaps(F); print([mp.nstr(v,3) for v in b],time.time()-t0)
    b=gaps(F); print(time.time()-t0)
