import numpy as np, sympy as sp, time
from tay import *
x,y=sp.symbols('x y')
def base(l,g):
    f=[y-gi for gi in g]
    P=sum(l[i]*sp.prod([f[k] for k in range(3) if k!=i]) for i in range(3))
    Q=sum(l[i]*sp.diff(g[i],x)*sp.prod([f[k] for k in range(3) if k!=i]) for i in range(3))
    return polyarr(P,x,y),polyarr(Q,x,y)
g=[sp.Integer(0)*x, x**2-3*x, 2*x**2-10*x+10]
p,q=base((3,1,4),g)
r5=np.sqrt(5.0)
Z={'M':(0,0),'S1':((5-r5)/2,0),'I':(2,-2),"I'":(3,0),'S2':((5+r5)/2,0),"M'":(5,10)}
N=ORD
t0=time.time()
for n,z in Z.items():
    zz,J=newton(p,q,z); 
    for wh in 'us':
        X,Y,lam,w=manifold(p,q,zz,J,wh)
        for side in (1,-1):
            s0=start(X,Y,side); s1=start(X,Y,side,0.04)
            # consistency: distance to nearest parabola
            d=min(abs(s1[1]-float(gi.subs(x,s1[0]))) for gi in g)
            print(n,wh,side,np.round(s0,5),'dist to parabolas %.1e'%d, 'exponent %.6f'%(-w.min()/w.max()))
print(time.time()-t0)
