# numba version of the random search for Lemma 8
import numpy as np, sys, time, numba as nb
from scipy.optimize import root
SEED=int(sys.argv[1]); TT=float(sys.argv[2])
sys.argv=['x','1','0']
src=open('reviews/scratch_N/f_lemma8.py').read().split('found=[]')[0]
exec(src)
rng=np.random.default_rng(SEED); T=TT
@nb.njit(cache=True)
def shootnb(c,V0,V1,e0,e1,sg,O0,O1,n0,n1,t0_,t1_,size,h0,nmax):
    # c: coefficients P:(1,x,y,xx,xy,yy), Q
    x=V0+1e-5*size*e0; y=V1+1e-5*size*e1; h=h0; t=0.0
    def f(x,y):
        return sg*(c[0]+c[1]*x+c[2]*y+c[3]*x*x+c[4]*x*y+c[5]*y*y), sg*(c[6]+c[7]*x+c[8]*y+c[9]*x*x+c[10]*x*y+c[11]*y*y)
    s0=(x-O0)*n0+(y-O1)*n1
    for it in range(nmax):
        # RK4 step doubling
        def step(x,y,h):
            k1=f(x,y);k2=f(x+h/2*k1[0],y+h/2*k1[1]);k3=f(x+h/2*k2[0],y+h/2*k2[1]);k4=f(x+h*k3[0],y+h*k3[1])
            return x+h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]), y+h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
        a=step(x,y,h); b=step(x,y,h/2); b=step(b[0],b[1],h/2)
        err=(abs(a[0]-b[0])+abs(a[1]-b[1]))/size
        if err>1e-11: h*=max(0.2,0.9*(1e-11/err)**0.2); continue
        xn=b[0]+(b[0]-a[0])/15; yn=b[1]+(b[1]-a[1])/15
        s1=(xn-O0)*n0+(yn-O1)*n1
        if s0*s1<0 and it>0:
            # bisection for crossing
            lo=0.0;hi=h
            for _ in range(50):
                m=(lo+hi)/2; q=step(x,y,m/2); q=step(q[0],q[1],m/2)
                sm=(q[0]-O0)*n0+(q[1]-O1)*n1
                if s0*sm<0: hi=m
                else: lo=m
            rr=(q[0]-O0)*t0_+(q[1]-O1)*t1_
            if rr>0: return t+lo, rr/size
        if (xn-O0)**2+(yn-O1)**2>400*size*size: return -1.0,0.0
        t+=h; x=xn;y=yn;s0=s1
        if err<1e-13: h*=1.6
        elif err<5e-12: h*=1.1
    return -1.0,0.0
def shoot(p,J,V,stable,O,m):
    P2,Q2,A,b=p
    c=np.array([b[0],A[0,0],A[0,1],*P2,b[1],A[1,0],A[1,1],*Q2],float)
    w,U=np.linalg.eig(J(V)); w=w.real;U=U.real
    k=np.argmin(w) if stable else np.argmax(w); e=U[:,k]/np.linalg.norm(U[:,k]); sg=-1.0 if stable else 1.0
    size=np.linalg.norm(m-O); n=np.array([-(m-O)[1],(m-O)[0]])/size; t=(m-O)/size
    best=None
    for s in (1,-1):
        r=shootnb(c,V[0],V[1],s*e[0],s*e[1],sg,O[0],O[1],n[0],n[1],t[0],t[1],size,0.01/abs(w[k]),4000)
        if r[0]>=0 and (best is None or r[0]<best[0]): best=r
    return None if best is None else best[1]
def gaps(p,perm):
    an=analyse(p)
    if an is None: return None
    S,O=an; f,J=field(p)
    S=sorted(S,key=lambda z:np.arctan2(*(z-O)[::-1]))
    if perm: S=S[::-1]
    g=[]
    for i in range(3):
        a,b=S[i],S[(i+1)%3]; m=(a+b)/2
        if np.linalg.norm(m-O)<1e-3*np.linalg.norm(a-b): return None
        ru=shoot(p,J,a,False,O,m); rs=shoot(p,J,b,True,O,m)
        if ru is None or rs is None: return None
        g.append(ru-rs)
    return np.array(g)
found=[];tried=0;fail=0;t0=time.time()
while time.time()-t0<T:
    l=np.exp(rng.uniform(-1.3,1.3,3)); phi=np.sort(rng.uniform(0,np.pi,3))
    if min(phi[1]-phi[0],phi[2]-phi[1],np.pi-phi[2]+phi[0])<0.25: continue
    P2,Q2=make_Q(l,phi)
    # rotate so that P2 is a nondegenerate form is generic; normal form with first row of A = 0
    def par(v): return (P2,Q2,np.array([[0,0],[v[0],v[1]]]),np.array([v[2],v[3]]))
    v=rng.normal(size=4); v/=np.linalg.norm(v)
    for perm in (0,1):
        g=gaps(par(v),perm)
        if g is None or np.abs(g).max()>2.5: continue
        tried+=1
        # damped Gauss-Newton on the sphere
        ok=False
        for it in range(40):
            if np.abs(g).max()<1e-7: ok=True;break
            Jm=np.zeros((3,4)); bad=False
            for k in range(4):
                w=v.copy(); w[k]+=1e-6; gg=gaps(par(w),perm)
                if gg is None: bad=True;break
                Jm[:,k]=(gg-g)/1e-6
            if bad: break
            dv=np.linalg.lstsq(np.vstack([Jm,v]),np.append(-g,0),rcond=None)[0]
            s=min(1.0,0.3/np.linalg.norm(dv)); acc=False
            while s>1e-4:
                w=v+s*dv; w/=np.linalg.norm(w); gg=gaps(par(w),perm)
                if gg is not None and np.linalg.norm(gg)<np.linalg.norm(g): v,g=w,gg; acc=True; break
                s/=2
            if not acc: break
        if not ok: fail+=1; continue
        p=par(v); S,O=analyse(p); f,J=field(p); dev=0
        for i in range(3):
            a,b=S[i],S[(i+1)%3]; n=np.array([-(b-a)[1],(b-a)[0]])/np.linalg.norm(b-a)
            for s in np.linspace(0.1,0.9,9):
                q=f(a+s*(b-a)); dev=max(dev,abs(q@n)/np.linalg.norm(q))
        A=np.array([[*z,1] for z in S]).T; bc=np.linalg.solve(A,np.array([*O,1]))
        ex=sorted([(-np.linalg.eigvals(J(z)).real.min()/np.linalg.eigvals(J(z)).real.max()) for z in S])
        th1=sorted([l[0]/l[1],l[1]/l[2],l[2]/l[0]]); th2=sorted([l[1]/l[0],l[2]/l[1],l[0]/l[2]])
        found.append((dev,min(bc),min(np.abs(np.array(ex)/th1-1).max(),np.abs(np.array(ex)/th2-1).max())))
print('time',round(time.time()-t0),'starts with defined gaps',tried,'solutions',len(found),'not converged',fail)
if found:
    a=np.array(found); print('max deviation from straight sides',a[:,0].max(),' min barycentric coordinate of Omega',a[:,1].min(),' max rel |exponent-l_i/l_j|',a[:,2].max())
