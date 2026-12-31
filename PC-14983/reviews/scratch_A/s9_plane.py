# plane verification of the double eye in the smooth family: separatrices, singular points, faces
import sys; which=sys.argv[1]; dv=float(sys.argv[2])
sys.argv=['x']+(['b'] if which=='b' else [])
exec(open('reviews/scratch_A/s8_smooth.py').read().split("if __name__=='__main__':")[0])
dat=np.load('reviews/scratch_A/T_%s_%g.npy'%(which,dv)); z=dat[1:16]
a=z[:12]; xp,yp,sl=z[12:]; args=(dv,a,xp,yp,sl)
ro,si,rs,_=dirs(*args)
Nbig=0.35/dv      # boundary of U_0 in the scaled variable
print('scaled radius of U_0:',Nbig)
def N(u,v): 
    X_,Y_=u+xp,v+yp+sl*u; return (X_**4+Y_**2)**0.25
def sep(point,side,j,tdir):
    r=(ro if point=='p' else si)[j-1]; h=2e-3 if side=='R' else -2e-3
    u0=0 if point=='p' else 1.0
    # second order: slope of c along separatrix by secant
    def slope(b):
        u=u0+h; zz=u*(u-1); cc=r+b*h; P,Q=gfield(u,cc*zz,*args); return (Q/zz-cc*(2*u-1)*P/zz)/P-b
    b0,b1=0.,.1; g0,g1=slope(b0),slope(b1)
    for _ in range(8):
        if g1==g0: break
        b2=b1-g1*(b1-b0)/(g1-g0); b0,g0=b1,g1; b1=b2; g1=slope(b1)
    u=u0+h; v=(r+b1*h)*u*(u-1)
    def rhs(s,y):
        P,Q=gfield(y[0],y[1],*args); n=np.hypot(P,Q)+1e-300; return [tdir*P/n,tdir*Q/n]
    ev1=lambda s,y:N(*y)-Nbig; ev1.terminal=True
    other=(1.0,0.0) if point=='p' else (0.0,0.0)
    ev2=lambda s,y:np.hypot(y[0]-other[0],y[1])-3e-2; ev2.terminal=True; ev2.direction=-1
    sol=solve_ivp(rhs,(0,3000),[u,v],events=[ev1,ev2],method='DOP853',rtol=1e-10,atol=1e-12,max_step=5)
    y=sol.y[:,-1]
    if len(sol.t_events[0]): 
        X_,Y_=y[0]+xp,y[1]+yp+sl*y[0]; return 'leaves U_0 at x%s0, y/x^2=%.3f (c=%s)'%('>' if X_>0 else '<',Y_/X_**2,np.round(c0,2))
    if len(sol.t_events[1]):
        cc=y[1]/(y[0]*(y[0]-1)); rr=si if point=='p' else ro
        return 'arrives at %s with c=%.4f (directions there %s)'%('q' if point=='p' else 'p',cc,np.round(rr,4))
    return 'stays'
for point in 'pq':
    for side in 'RL':
        for j in (1,2,3):
            out=(side=='R')==(j!=2)
            print(point,side,j,'outgoing' if out else 'incoming',':',sep(point,side,j,1 if out else -1))
# singular points in U_0 (grid of Newton starts)
from scipy.optimize import root
rng=np.random.default_rng(1); pts=[]
def F2(y): P,Q=gfield(y[0],y[1],*args); return [P,Q]
for k in range(3000):
    R=Nbig*rng.uniform()**2; th=rng.uniform(0,2*np.pi)
    u=R*np.cos(th)-xp; v=R*R*np.sin(th)*rng.uniform(0,1)
    if k%2: u,v=rng.uniform(-1,2),rng.uniform(-1,1)
    s_=root(F2,[u,v],tol=1e-13)
    if s_.success and np.max(np.abs(s_.fun))<1e-11 and N(*s_.x)<Nbig:
        if all(np.hypot(*(s_.x-p))>2e-2 for p in pts): pts.append(s_.x)
for p in pts:
    h=1e-6; J=np.array([(np.array(F2(p+h*e))-np.array(F2(p-h*e)))/(2*h) for e in np.eye(2)]).T
    print('singular point',np.round(p,5),'det J=%.3e tr=%.3e'%(np.linalg.det(J),np.trace(J)),' N/(rho/d)=%.3f'%(N(*p)/sum(abs(a[j])**(1/w[j]) for j in range(12))))
