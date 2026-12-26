# Test of the identity  sum_e int_O K_e |grad log(rhobar/K_e)|^2 dA = 2 pi * sum_i k_i rhobar(x_i)
# annulus = strip/(tau Z), coordinates zeta=t+i theta, 0<theta<pi; ends at poles (t0,side)
import numpy as np, sys, os
os.environ.setdefault("OMP_NUM_THREADS","1")
from scipy.optimize import fsolve
def gauss(a,b,n):
    x,w=np.polynomial.legendre.leggauss(n); return 0.5*(b-a)*x+0.5*(b+a),0.5*(b-a)*w
def fields(zeta,tau,poles,amps):
    kmax=int(45/tau)+2
    S=0;dZ=0;Q=0
    for p,a in zip(poles,amps):
        for k in range(-kmax,kmax+1):
            z=zeta-p[0]-k*tau-(1j*np.pi if p[1] else 0)
            # Martin kernel with pole at z=0: w=-coth(z/2), K=Im w=sin y/(cosh x-cos y), dw/dz=1/(2 sinh^2(z/2))
            x,y=z.real,z.imag; K=a*np.abs(np.sin(y))/(2*(np.sinh(x/2)**2+np.sin(y/2)**2)); d=a*(-1 if p[1] else 1)*0.5/np.sinh(z/2)**2
            S=S+K; dZ=dZ+d; Q=Q+np.abs(d)**2/K
    return S,dZ,Q-np.abs(dZ)**2/S
def test_annulus(tau,poles,amps):
    t0=min(p[0] for p in poles)
    grid=np.concatenate([[0],np.geomspace(1e-7,1,28)])
    brk=sorted([((p[0]-t0)%tau) for p in poles])+[tau]
    te=[]
    for a,b in zip(brk[:-1],brk[1:]):
        h=(b-a)/2; te+=list(a+h*grid)+list(b-h*grid)
    te=np.unique(np.round(np.array(te),15))+t0
    the=np.unique(np.concatenate([np.pi/2*grid,np.pi-np.pi/2*grid]))
    def nodes(e,n):
        X=[gauss(a,b,n) for a,b in zip(e[:-1],e[1:]) if b-a>1e-14]; return np.concatenate([x for x,_ in X]),np.concatenate([w for _,w in X])
    xt,wt=nodes(te,5); xh,wh=nodes(the,5)
    T,H=np.meshgrid(xt,xh,indexing='ij')
    S,dZ,Q=fields(T+1j*H,tau,poles,amps)
    assert (S>0).all()
    tot=float((wt[:,None]*wh[None,:]*Q).sum())
    zs=[]; rng=np.random.default_rng(0)
    f=lambda v:(lambda z:[z.real,z.imag])(complex(fields(np.array([v[0]+1j*v[1]]),tau,poles,amps)[1][0]))
    for _ in range(25):
        s=np.array([t0+tau*rng.random(),0.1+(np.pi-0.2)*rng.random()])
        sol,info,ier,_=fsolve(f,s,full_output=True,xtol=1e-12)
        if ier==1 and 1e-6<sol[1]<np.pi-1e-6 and np.hypot(*f(sol))<1e-7:
            z=((sol[0]-t0)%tau+t0,sol[1])
            if not any(abs((z[0]-q[0]+tau/2)%tau-tau/2)+abs(z[1]-q[1])<1e-5 for q in zs): zs.append(z)
    val=[float(fields(np.array([z[0]+1j*z[1]]),tau,poles,amps)[0][0]) for z in zs]
    print("tau=%.2f poles=%s: int Q=%.8f  2pi*sum rhobar(x_i)=%.8f  rel.diff=%.1e zeros:%d"%(tau,poles,tot,2*np.pi*sum(val),tot/(2*np.pi*sum(val))-1,len(zs)),flush=True)
if __name__=="__main__":
    test_annulus(4.0,[(0.0,0)],[1.0]); test_annulus(1.5,[(0.0,0)],[1.0])
    test_annulus(3.0,[(0.0,0),(1.1,0)],[1.0,1.7]); test_annulus(3.0,[(0.0,0),(1.1,1)],[1.0,0.6])
