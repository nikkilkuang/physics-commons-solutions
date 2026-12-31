import numpy as np, sympy as sp, time, sys
from tay import *
x,y=sp.symbols('x y')
r5=np.sqrt(5.0)
G2=lambda t:t*t-3*t
G3=lambda t:2*t*t-10*t+10
G1=lambda t:0.0
Z0={'M':(0,0),'S1':((5-r5)/2,0),'I':(2,-2),"J":(3,0),'S2':((5+r5)/2,0),"N":(5,10)}   # J=I', N=M'
ARR={'S2J':(3.3,G1,-1),'JI':(2.5,G2,-1),'IS1':(1.69,G3,-1),'S1M':(0.69,G1,-1),'MI':(1.0,G2,1),'IS2':(2.8,G3,1),'S1J':(2.2,G1,1),'JN':(4.0,G2,1),'NS2':(4.3,G3,-1)}
names=list(ARR); xs=np.array([ARR[n][0] for n in names])
box=np.array([-2.0,7.0,-6.0,20.0])
mon=[(0,0),(1,0),(2,0),(3,0),(4,0),(0,1),(1,1),(2,1),(0,2)]
def base(l):
    g=[sp.Integer(0)*x, x**2-3*x, 2*x**2-10*x+10]
    f=[y-gi for gi in g]
    P=sum(sp.nsimplify(l[i])*sp.prod([f[k] for k in range(3) if k!=i]) for i in range(3))
    Q=sum(sp.nsimplify(l[i])*sp.diff(g[i],x)*sp.prod([f[k] for k in range(3) if k!=i]) for i in range(3))
    return polyarr(P,x,y),polyarr(Q,x,y)
class Field:
    def __init__(s,p,q0,mu):
        q=q0.copy()
        for (a,b),m in zip(mon,mu): q[a,b]+=m
        s.p=p;s.q=q; s.sad={};s.man={}
        for n,z in Z0.items():
            zz,J=newton(p,q,z); s.sad[n]=(zz,J)
            for wh in 'us': s.man[n+wh]=manifold(p,q,zz,J,wh)
    def expo(s,n):
        w=s.man[n+'u'][3]; return -w.min()/w.max()
    def orbit(s,n,wh,side,ncross=1,maxsteps=20000,s0=0.02):
        """list of (arrowname, y) for the consecutive passages of the arrows; arrows recognised by line, direction and y"""
        X,Y,lam,w=s.man[n+wh]; z=start(X,Y,side,s0)
        return s.follow(z,1 if wh=='u' else -1,ncross,maxsteps)
    def follow(s,z,sgn,ncross=1,maxsteps=20000):
        out=np.zeros((ncross*40+40,3)); dirs=np.zeros(len(xs))
        nc=run(z[0],z[1],s.p,s.q,float(sgn),xs,dirs,out.shape[0],box,maxsteps,out,ORD)
        res=[]
        for k in range(nc):
            i=int(out[k,0]); yv=out[k,1]; X0=xs[i]
            P=fval(s.p,X0,yv)
            nm=names[i]; ye=ARR[nm][1](X0)
            if P*ARR[nm][2]>0 and abs(yv-ye)<0.45: res.append((nm,yv,out[k,2]))
        return res
def first(res,nm):
    for r in res:
        if r[0]==nm: return r[1]
    return None
SEP={ # separatrix leaving v towards w: (saddle, side) ; side>0 = right
 'S2J':(('S2','u',-1),('J','s',1)),'JI':(('J','u',-1),('I','s',1)),'IS1':(('I','u',-1),('S1','s',1)),'S1M':(('S1','u',-1),('M','s',1)),
 'MI':(('M','u',1),('I','s',-1)),'IS2':(('I','u',1),('S2','s',-1)),'S1J':(('S1','u',1),('J','s',-1)),'JN':(('J','u',1),('N','s',-1)),'NS2':(('N','u',-1),('S2','s',1))}
def gaps(F):
    out=[]
    for a in names:
        (v,s1,d1),(w,s2,d2)=SEP[a]
        yu=first(F.orbit(v,s1,d1,1),a); ys=first(F.orbit(w,s2,d2,1),a)
        out.append(np.nan if (yu is None or ys is None) else yu-ys)
    return np.array(out)
if __name__=='__main__':
    p,q0=base((3,1,4))
    t0=time.time()
    b0=gaps(Field(p,q0,np.zeros(9)))
    print(dict(zip(names,b0)),time.time()-t0)
    h=1e-5
    J=np.array([(gaps(Field(p,q0,h*np.eye(9)[k]))-gaps(Field(p,q0,-h*np.eye(9)[k])))/(2*h) for k in range(9)]).T
    np.set_printoptions(linewidth=200,precision=4,suppress=True)
    print(J); print('singular values',np.linalg.svd(J)[1], time.time()-t0)
