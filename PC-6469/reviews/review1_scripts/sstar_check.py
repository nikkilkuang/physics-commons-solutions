# Independent test of S*_K: maximise S over all holes (r,a,b) with q-q_h in the gas cone, by constrained optimisation (no use of Prop. 3)
import sys; sys.path.insert(0,'<tmp>/ref1/authorcode')
import numpy as np, warnings, time
warnings.filterwarnings('ignore')
from scipy.optimize import minimize
from gg_entropy import sstar_d
pi=np.pi
def hole(p):
    lr,la,lb,=p; r=np.exp(lr); ea=1/(1+np.exp(la)); eb=1/(1+np.exp(lb)); a,b=1-ea,1-eb   # a,b in (0,1)
    Xa,Xb=ea*(2-ea),eb*(2-eb); m=(r*r+a*a)*(r*r+b*b)*(1+r*r)/(2*r*r)
    J1=pi*a*m/(2*Xa**2*Xb); J2=pi*b*m/(2*Xa*Xb**2); d=pi*m*(3+a+b-a*b)/(4*Xa*Xb*(1+a)*(1+b)); S=pi**2*(r*r+a*a)*(r*r+b*b)/(2*r*Xa*Xb)
    T=r*(1+r*r)*(1/(r*r+a*a)+1/(r*r+b*b))/(2*pi)-1/(2*pi*r); return d,J1,J2,S,T
rng=np.random.default_rng(5); t=time.time(); worst=-1; low=9; n=0; ph={0:0,1:0,2:0}
while time.time()-t<50 and n<160:
    d=10**rng.uniform(-3,3); J2=10**rng.uniform(-4,3) if rng.uniform()<.85 else 0.; J1=J2+10**rng.uniform(-4,4)
    st,p,_=sstar_d(d,J1,J2,True); st=st[0]
    # constraint: d_total: E-|J1-J1h|-|J2-J2h|-E_h>=0 ; E=d+J1+J2, E_h=dh+J1h+J2h
    def con(p): 
        dh,j1,j2,S,T=hole(p); return ((d-dh)+(J1-j1)-abs(J1-j1)+(J2-j2)-abs(J2-j2))/d
    best=0
    for k in range(8):
        # start: small holes satisfying the constraint
        x0=np.array([rng.uniform(-3,2),rng.uniform(-3,3),rng.uniform(-3,3)])
        for _ in range(60):
            if con(x0)>0 and hole(x0)[4]>0: break
            x0=np.array([rng.uniform(-5,2),rng.uniform(-6,4),rng.uniform(-6,4)])
        try: r=minimize(lambda p:-np.log(hole(p)[3]),x0,method='SLSQP',constraints=[{'type':'ineq','fun':con},{'type':'ineq','fun':lambda p:hole(p)[4]}],bounds=[(-12,8),(-16,16),(-16,16)],options={'maxiter':200,'ftol':1e-13})
        except Exception: continue
        if con(r.x)>-1e-9 and hole(r.x)[4]>=-1e-9: best=max(best,hole(r.x)[3])
    n+=1; ph[int(p[0])]+=1; q=best/st; worst=max(worst,q); low=min(low,q)
print('charges %d, phases %s: S_opt/S*_author: max %.10f  min %.6f  time %.0f'%(n,ph,worst,low,time.time()-t))
