# random search: quadratic fields with quadratic part (2.1), l_i>0, 3 saddles + 1 antisaddle and a closed triangle of saddle connections.
import numpy as np, sys, time
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
rng=np.random.default_rng(int(sys.argv[1])); T=float(sys.argv[2])
def make_Q(l,phi):
    # l_i = cos(phi) y - sin(phi) x  (vanishes on direction phi);  J grad l = (l_y,-l_x)=(cos,sin)
    a=np.array([[-np.sin(p),np.cos(p)] for p in phi])
    P=np.zeros(3);Q=np.zeros(3) # coefficients of x^2,xy,y^2
    for i in range(3):
        j,k=[m for m in range(3) if m!=i]
        pr=np.array([a[j,0]*a[k,0],a[j,0]*a[k,1]+a[j,1]*a[k,0],a[j,1]*a[k,1]])
        P+=l[i]*pr*a[i,1]; Q+=-l[i]*pr*a[i,0]
    return P,Q
def field(p):
    P2,Q2,A,b=p
    def f(z):
        x,y=z
        return np.array([b[0]+A[0,0]*x+A[0,1]*y+P2[0]*x*x+P2[1]*x*y+P2[2]*y*y, b[1]+A[1,0]*x+A[1,1]*y+Q2[0]*x*x+Q2[1]*x*y+Q2[2]*y*y])
    def J(z):
        x,y=z
        return np.array([[A[0,0]+2*P2[0]*x+P2[1]*y, A[0,1]+P2[1]*x+2*P2[2]*y],[A[1,0]+2*Q2[0]*x+Q2[1]*y, A[1,1]+Q2[1]*x+2*Q2[2]*y]])
    return f,J
def zeros(p):
    P2,Q2,A,b=p
    pol=np.poly1d
    # as polynomials in y with coefficients in x
    p2,p1,p0=pol([P2[2]]),pol([P2[1],A[0,1]]),pol([P2[0],A[0,0],b[0]])
    q2,q1,q0=pol([Q2[2]]),pol([Q2[1],A[1,1]]),pol([Q2[0],A[1,0],b[1]])
    r=(p2*q0-p0*q2)**2-(p2*q1-p1*q2)*(p1*q0-p0*q1)
    out=[]
    for x in r.roots:
        if abs(x.imag)<1e-9*(1+abs(x)):
            x=x.real
            den=(p2*q1-p1*q2)(x)
            y=-(p2*q0-p0*q2)(x)/den
            z=np.array([x,y]); f,J=field(p)
            for _ in range(4):
                try: z=z-np.linalg.solve(J(z),f(z))
                except np.linalg.LinAlgError: return None
            out.append(z)
    return out
def analyse(p):
    zs=zeros(p)
    if zs is None or len(zs)!=4: return None
    f,J=field(p)
    d=[np.linalg.det(J(z)) for z in zs]
    S=[z for z,q in zip(zs,d) if q<0]; O=[z for z,q in zip(zs,d) if q>0]
    if len(S)!=3 or len(O)!=1: return None
    return S,O[0]
def shoot(f,J,V,stable,O,m):
    # follow separatrix branches of V (backward if stable); first intersection with the ray O + r*(m-O), r>0
    w,U=np.linalg.eig(J(V)); w=w.real; U=U.real
    k=np.argmin(w) if stable else np.argmax(w)
    e=U[:,k]/np.linalg.norm(U[:,k]); sg=-1 if stable else 1
    size=np.linalg.norm(m-O); n=np.array([-(m-O)[1],(m-O)[0]])/size; t=(m-O)/size
    best=None
    for s in (1,-1):
        z0=V+s*1e-5*size*e
        ev=lambda tt,z:(z-O)@n
        ev.terminal=False
        far=lambda tt,z: np.linalg.norm(z-O)-12*size
        far.terminal=True
        r=solve_ivp(lambda tt,z:sg*f(z),(0,40/abs(w[k])),z0,events=[ev,far],rtol=1e-8,atol=1e-10*size,method='RK45')
        for tt,z in zip(r.t_events[0],r.y_events[0]):
            rr=(z-O)@t
            if rr>0:
                if best is None or tt<best[0]: best=(tt,rr/size)
                break
    return None if best is None else best[1]
def gaps(p,perm):
    an=analyse(p)
    if an is None: return None
    S,O=an
    f,J=field(p)
    # order saddles by angle around O
    S=sorted(S,key=lambda z:np.arctan2(*(z-O)[::-1])); 
    if perm: S=S[::-1]
    g=[]
    for i in range(3):
        a,b=S[i],S[(i+1)%3]; m=(a+b)/2
        ru=shoot(f,J,a,False,O,m); rs=shoot(f,J,b,True,O,m)
        if ru is None or rs is None: return None
        g.append(ru-rs)
    return np.array(g)
found=[];tried=0;t0=time.time()
while time.time()-t0<T:
    l=np.exp(rng.uniform(-1,1,3)); phi=np.sort(rng.uniform(0,np.pi,3))
    if min(phi[1]-phi[0],phi[2]-phi[1],np.pi-phi[2]+phi[0])<0.35: continue
    P2,Q2=make_Q(l,phi)
    v=rng.normal(size=4); v/=np.linalg.norm(v)
    # general affine part modulo translation is 4-dimensional: use A=[[a,b],[c,-a+t]]... take b=(b1,b2), A with first row removed by translation
    def par(v): return (P2,Q2,np.array([[0,0],[v[0],v[1]]]),np.array([v[2],v[3]]))
    for perm in (0,1):
        g=gaps(par(v),perm)
        if g is None or np.abs(g).max()>1.5: continue
        tried+=1
        def F(v):
            if time.time()-t0>T: raise RuntimeError
            v=v/np.linalg.norm(v)
            g=gaps(par(v),perm)
            return np.full(3,5.0) if g is None else g
        try: r=least_squares(F,v,method='trf',diff_step=1e-6,max_nfev=12,xtol=1e-12,ftol=1e-14)
        except Exception as ex: continue
        if np.abs(r.fun).max()<1e-5:
            p=par(r.x/np.linalg.norm(r.x)); S,O=analyse(p); f,J=field(p)
            # deviation of sides from invariance: max |f.n| / |f| along the segments
            dev=0
            for i in range(3):
                a,b=S[i],S[(i+1)%3]; n=np.array([-(b-a)[1],(b-a)[0]])/np.linalg.norm(b-a)
                for s in np.linspace(0.1,0.9,9):
                    q=f(a+s*(b-a)); dev=max(dev,abs(q@n)/np.linalg.norm(q))
            A=np.array([[*z,1] for z in S]).T; bc=np.linalg.solve(A,np.array([*O,1]))
            ex=sorted([(-np.linalg.eigvals(J(z)).real.min()/np.linalg.eigvals(J(z)).real.max()) for z in S])
            th1=sorted([l[0]/l[1],l[1]/l[2],l[2]/l[0]]); th2=sorted([l[1]/l[0],l[2]/l[1],l[0]/l[2]])
            found.append((dev,min(bc),min(np.abs(np.array(ex)-th1).max(),np.abs(np.array(ex)-th2).max())))
print('time',round(time.time()-t0),'starts with defined gaps',tried,'solutions',len(found))
if found: 
    a=np.array(found); print('max deviation from straight sides',a[:,0].max(),' min barycentric coordinate of Omega',a[:,1].min(),' max |exponent-l_i/l_j|',a[:,2].max())
