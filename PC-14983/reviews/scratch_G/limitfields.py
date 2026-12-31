# quadratic fields qhat = B z + Qbar(z), Qbar = (2.1) with l_i>0: produce degenerate cases (beta) double zero, (gamma) triple zero
import sympy as sp, numpy as np, itertools
from scipy.integrate import solve_ivp
x,y=sp.symbols('x y'); b11,b12,b21,b22=sp.symbols('b11 b12 b21 b22')
def Qbar(l,ell):
    P=0;Q=0
    for i in range(3):
        j,k=[m for m in range(3) if m!=i]
        P+=l[i]*ell[j]*ell[k]*sp.diff(ell[i],y); Q+=-l[i]*ell[j]*ell[k]*sp.diff(ell[i],x)
    return sp.expand(P),sp.expand(Q)
def local_mult(P,Q):
    # multiplicity at 0 by resultant after generic linear change (number of roots at 0 of the resultant)
    X,Y=sp.symbols('X Y')
    P1=sp.expand(P.subs({x:X+sp.Rational(3,7)*Y,y:Y-sp.Rational(2,5)*X},simultaneous=True)); Q1=sp.expand(Q.subs({x:X+sp.Rational(3,7)*Y,y:Y-sp.Rational(2,5)*X},simultaneous=True))
    R=sp.Poly(sp.resultant(P1,Q1,Y),X); 
    c=R.all_coeffs()[::-1]; m=0
    while c[m]==0: m+=1
    return m
def index(P,Q,r=1e-3,n=20000):
    f=sp.lambdify((x,y),(P,Q),'numpy'); th=np.linspace(0,2*np.pi,n+1)
    p,q=f(r*np.cos(th),r*np.sin(th)); a=np.unwrap(np.arctan2(q*np.ones_like(th),p*np.ones_like(th))); return round((a[-1]-a[0])/(2*np.pi),3)
def stay(P,Q,R=0.02,T=2e5,n=48):
    f=sp.lambdify((x,y),(P,Q),'numpy'); F=lambda t,z:list(f(*z))
    ev=lambda t,z:z[0]**2+z[1]**2-(1.0001*R)**2
    ev.terminal=True
    worst=0
    for rad in (R*0.95,R*0.5,R*0.2):
        for th in np.linspace(0,2*np.pi,n,endpoint=False)+0.013:
            z0=[rad*np.cos(th),rad*np.sin(th)]
            r1=solve_ivp(F,(0,T),z0,events=ev,rtol=1e-9,atol=1e-15,method='LSODA'); r2=solve_ivp(F,(0,-T),z0,events=ev,rtol=1e-9,atol=1e-15,method='LSODA')
            if r1.status!=1 and r2.status!=1: worst+=1
    return worst
cases=[((3,1,4),(y,y-x,y+2*x)),((1,2,1),(y,y-x,y+x)),((3,1,3),(y-x,y+x,y-3*x))]
for l,ell in cases:
    P2,Q2=Qbar(l,ell)
    # rank-one / nilpotent linear parts: B=u v^T ; double zero generically ; look for u,v with triple zero.
    found=set()
    for (u1,u2,v1,v2) in itertools.product([-2,-1,0,1,2,3],repeat=4):
        if (u1,u2)==(0,0) or (v1,v2)==(0,0): continue
        P=P2+u1*(v1*x+v2*y);Q=Q2+u2*(v1*x+v2*y)
        # cheap multiplicity: along v.z=0 to second order: second order coefficient of component transversal to u
        # v z=0 direction w=(v2,-v1); transversal comp T=u2*P-u1*Q ; coefficient of quadratic part at w
        c2=(u2*P2-u1*Q2).subs({x:v2,y:-v1})
        kind=2 if c2!=0 else 3
        tr=u1*v1+u2*v2
        key=(kind,'nilp' if tr==0 else 'semihyp')
        if key in found: continue
        m=local_mult(P,Q); ind=index(P,Q)
        found.add(key)
        print('l=%s  %-14s multiplicity=%d index=%s  orbits staying in small disc in both directions: %d'%(l,key,m,ind,stay(P,Q)))
