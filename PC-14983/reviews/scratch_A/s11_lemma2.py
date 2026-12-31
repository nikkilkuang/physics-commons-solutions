# Lemma 2: signs of a, b at the six zeros; escape of orbits through N>=R0*rho (scaled polynomial family + generic higher order terms)
import numpy as np, numba as nb
c0=np.array([-1.,0.,1.]); l0=np.array([3.,1.,4.])
Ns=[(0,0,0),(0,1,0),(0,2,0),(1,0,0),(1,1,0),(1,2,0),(1,3,0),(1,4,0),(1,0,1),(1,1,1),(1,2,1),(1,0,2)]
deg=lambda k:k[1]+2*k[2]-(1 if k[0]==0 else 2); w=np.array([3-deg(k) for k in Ns])
G=sum(l0[i]*np.poly([c0[(i+1)%3],c0[(i+2)%3]]) for i in range(3));H=sum(2*c0[i]*l0[i]*np.poly([c0[(i+1)%3],c0[(i+2)%3]]) for i in range(3))
hi=[(0,5,0),(0,3,1),(0,1,2),(1,6,0),(1,4,1),(1,2,2),(1,0,3)]
A=np.array([[k[0],k[1],k[2]] for k in Ns+hi])
@nb.njit
def fld(x,y,co):
    P=G[2]*x**4+G[1]*x*x*y+G[0]*y*y; Q=H[2]*x**5+H[1]*x**3*y+H[0]*x*y*y
    for m in range(A.shape[0]):
        t=co[m]*x**A[m,1]*y**A[m,2]
        if A[m,0]==0: P+=t
        else: Q+=t
    return P,Q
@nb.njit
def run(x,y,co,sg,Nmax,Tmax):
    # rk4 in the time s with dt=ds/(N^3+small); returns True if N exceeds Nmax
    s=0.0
    for it in range(200000):
        N=(x**4+y*y)**0.25
        if N>Nmax: return True
        h=0.02/(N**3+0.05)
        k1=fld(x,y,co);k2=fld(x+sg*h/2*k1[0],y+sg*h/2*k1[1],co);k3=fld(x+sg*h/2*k2[0],y+sg*h/2*k2[1],co);k4=fld(x+sg*h*k3[0],y+sg*h*k3[1],co)
        x+=sg*h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]);y+=sg*h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
        s+=0.02
        if s>Tmax: return False
    return False
F=np.poly1d(H)-2*np.poly1d([1,0])*np.poly1d(G)
for i in range(3):
    for sx in (1,-1):
        a=sx*np.polyval(G,c0[i]); bp=sx*np.polyval(F.deriv().c,c0[i])   # theta increases with c for x>0, decreases for x<0; eigenvalue x^3F'(c)
        # on x<0: c'=x^3F(c) -> eigenvalue sign(x)F'(c)
        print('c_%d, x%s0: a~%+.1f  b\'~%+.1f  %s'%(i+1,'>' if sx>0 else '<',a,bp,'out' if a>0 else 'in'))
rng=np.random.default_rng(0)
def test(R,trials,r):
    bad=0;tot=0;mx=0
    for k in range(trials):
        u=rng.normal(size=12); u/= np.sum(np.abs(u)**(1/w)) if False else 1
        # normalise rho=1 : scale alpha_j -> t^{w_j} alpha_j
        rho=np.sum(np.abs(u)**(1.0/w)); al=u/rho**w
        co=np.concatenate([al,r*rng.normal(size=len(hi))])
        for th in np.linspace(0,2*np.pi,49)[:-1]:
            X=np.cos(th);Y=np.sin(th); q=(X**4+Y*Y)**0.25; X=X/q*R;Y=Y/q**2*R*R
            # start point with N=R
            tot+=1
            if not (run(X,Y,co,1.0,0.35/r if r>0 else 60.0,400.0) or run(X,Y,co,-1.0,0.35/r if r>0 else 60.0,400.0)): bad+=1
    return bad,tot
for R in (0.3,0.6,1.0,2.0):
    print('scaled N=%.1f*rho: orbits that do not leave (alpha random with rho=1): r=0: %d/%d, r=0.02: %d/%d'%((R,)+test(R,40,0.0)+test(R,40,0.02)))
