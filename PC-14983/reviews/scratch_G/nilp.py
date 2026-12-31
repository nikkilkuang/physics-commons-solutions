# tests for the paragraph "No elliptic sectors" (1.5), nilpotent case  xdot=y, ydot=f(x)+y g(x)+y^2 h(x,y)
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(7)
def field(m,a,c):
    f=lambda x: a*x**m*(1+c[0]*x+c[1]*x*x)
    g=lambda x: c[2]*x+c[3]*x*x
    h=lambda x,y: c[4]+c[5]*x+c[6]*y
    return lambda t,z:[z[1], f(z[0])+z[1]*g(z[0])+z[1]**2*h(z[0],z[1])]
def index(F,r=1e-3,n=40000,m=2):
    # weighted small circle so that both components matter: x=r cos, y=r^{(m+1)/2} sin
    th=np.linspace(0,2*np.pi,n+1)
    X=r*np.cos(th);Y=r**((m+1)/2)*np.sin(th)
    P=Y;Q=np.array([F(0,(x,y))[1] for x,y in zip(X,Y)])
    # rescale Q to be comparable (does not change the degree)
    Q=Q/np.max(np.abs(Q));P=P/np.max(np.abs(P))
    ang=np.unwrap(np.arctan2(Q,P)); return (ang[-1]-ang[0])/(2*np.pi)
print('index checks (m, sign a, index):')
for m in (2,3):
    for a in (1.7,-0.6):
        c=rng.normal(size=7)*2
        print('  m=%d a=%+.1f index=%.3f'%(m,a,index(field(m,a,c),m=m)))
# search for orbits homoclinic to z inside a small disc: start on the axis at x0, integrate both ways, record exits, number of crossings
def follow(F,z0,T,R):
    ev=lambda t,z: z[0]**2+z[1]**2-R*R
    ev.terminal=True
    cr=lambda t,z: z[1]
    r=solve_ivp(F,(0,T),z0,events=[ev,cr],rtol=1e-10,atol=1e-16,max_step=np.inf)
    crossings=[te for te in r.t_events[1] if abs(te)>1e-9]
    return r.status==1, len(crossings), r.y[:,-1]
R=0.05
bad=0;maxcross=0;N=0
for m,sg in ((2,1),(2,-1),(3,1)):
    for trial in range(60):
        a=sg*rng.uniform(0.2,3); c=rng.normal(size=7)*3
        F=field(m,a,c)
        for x0 in (0.02,-0.02,0.004,-0.004,0.01,-0.01):
            N+=1
            T=3e4
            e1,c1,_=follow(F,[x0,0.0],T,R); e2,c2,_=follow(F,[x0,0.0],-T,R)
            maxcross=max(maxcross,c1+c2)
            if not e1 and not e2: bad+=1; print('possible homoclinic/periodic orbit',m,a,x0)
print('axis starts tested:',N,' orbits staying in the disc both ways:',bad,' further crossings of the axis:',maxcross)
# counter-case: m=3, a<0 with large g:  elliptic sector must appear (hypothesis index=-1 is needed)
F=lambda t,z:[z[1], -z[0]**3+4*z[0]*z[1]]
cnt=0
for x0 in (0.02,0.01,-0.02,-0.01):
    e1,c1,z1=follow(F,[x0,0.0],3e5,R);e2,c2,z2=follow(F,[x0,0.0],-3e5,R)
    if not e1 and not e2 and np.hypot(*z1)<1e-3 and np.hypot(*z2)<1e-3: cnt+=1
print('m=3,a<0,b=4: homoclinic orbits found for',cnt,'of 4 starts (elliptic sector exists there, as expected)')
