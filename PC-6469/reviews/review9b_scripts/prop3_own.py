"""Own check of Prop. 3: maximise S_Kerr over (r,a,b) subject to q-q_h in the gas cone, T>=0. Independent of gg_entropy (only compared at the end)."""
import numpy as np, sys
from scipy.optimize import minimize
sys.path.insert(0,'scratch/review9/solution/code')
pi=np.pi
def K(r,a,b):
    Xa,Xb=1-a*a,1-b*b; m=(r*r+a*a)*(r*r+b*b)*(1+r*r)/(2*r*r)
    E=pi*m*(2*Xa+2*Xb-Xa*Xb)/(4*Xa**2*Xb**2); J1=pi*a*m/(2*Xa**2*Xb); J2=pi*b*m/(2*Xa*Xb**2)
    S=pi**2*(r*r+a*a)*(r*r+b*b)/(2*r*Xa*Xb)
    T=r*(1+r*r)/(2*pi)*(1/(r*r+a*a)+1/(r*r+b*b))-1/(2*pi*r)
    return E,J1,J2,S,T,a*(1+r*r)/(r*r+a*a),b*(1+r*r)/(r*r+b*b)
def up(u): return np.exp(u[0]),np.tanh(u[1]),np.tanh(u[2])
def best(q,rng,nst=60):
    E,J1,J2=q; sc=max(E,1e-3); bestS=-1;bu=None
    def obj(u):
        return -np.log(K(*up(u))[3])
    def con(u):
        e,j1,j2,s,t,_,_=K(*up(u)); g=E-e;g1=J1-j1;g2=J2-j2
        d=max(E-abs(J1)-abs(J2),1e-9)
        return np.array([(g+s1*g1+s2*g2)/d for s1 in(1,-1) for s2 in(1,-1)]+[t])
    # random search for feasible starts
    N=40000
    rr=10**rng.uniform(-2.5,1.5,N); aa=np.sign(rng.uniform(-.3,1,N))*np.sign(J1 if J1 else 1)*(1-10**rng.uniform(-4,0,N)); bb=np.sign(rng.uniform(-.3,1,N))*np.sign(J2 if J2 else 1)*(1-10**rng.uniform(-4,0,N))
    e,j1,j2,s,t,_,_=K(rr,aa,bb); ok=(t>=0)&(E-e>=abs(J1-j1)+abs(J2-j2))
    idx=np.where(ok)[0]; rs=s[idx].max() if len(idx) else 0
    idx=idx[np.argsort(-s[idx])][:nst//2]; idx=np.concatenate([idx,rng.choice(np.where(ok)[0],nst//2)]) if len(idx) else idx
    for i in idx:
        u0=np.array([np.log(rr[i]),np.arctanh(aa[i]),np.arctanh(bb[i])])
        try: res=minimize(obj,u0,constraints=[{'type':'ineq','fun':con}],method='SLSQP',options=dict(maxiter=400,ftol=1e-14))
        except Exception: continue
        if np.isfinite(res.fun) and con(res.x).min()>-1e-9 and np.exp(-res.fun)>bestS: bestS=np.exp(-res.fun); bu=res.x
    return bestS,bu,rs
if __name__=='__main__':
    from gg_entropy import sstar
    rng=np.random.default_rng(90210); rows=[]
    for k in range(24):
        d=10**rng.uniform(-1.3,1.7); j1=10**rng.uniform(-1.5,1.8); j2=10**rng.uniform(-1.5,1.8)
        if k%6==5: j2=0.0
        if k%6==4: j2=j1
        s1,s2=np.sign(rng.uniform(-1,1,2)); q=(d+j1+j2,s1*j1,s2*j2)
        S,u,rs=best(q,rng); st,ph,sd=sstar(*[np.array([x]) for x in q],full=True)
        h=K(*up(u)); g=(q[0]-h[0],q[1]-h[1],q[2]-h[2])
        print('%2d q=(%9.4f,%9.4f,%9.4f) ph %d S*=%.8f own=%.8f own/S*-1=%+.1e  Om=(%+.5f,%+.5f) T=%.4f gas=(%.4f,%.4f,%.4f) rnd/S*=%.3f'%(k,*q,ph[0],st[0],S,S/st[0]-1,h[5],h[6],h[4],*g,rs/st[0]),flush=True)
        rows.append((S/st[0]-1,ph[0]))
    rows=np.array(rows); print('max own/S*-1 = %.2e, min = %.2e; phases'%(rows[:,0].max(),rows[:,0].min()),np.unique(rows[:,1],return_counts=True))
