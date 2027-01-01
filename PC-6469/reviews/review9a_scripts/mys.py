"""own S*: maximise Kerr-AdS5 entropy over (r,a,b) with q-q_h in the gas cone; own code, three inequality constraints for each sign pattern"""
import numpy as np, json
from scipy.optimize import minimize, brentq
pi=np.pi
def hole(r,ea,eb):
    a,b=1-ea,1-eb; Xa,Xb=ea*(2-ea),eb*(2-eb); m=(r*r+a*a)*(r*r+b*b)*(1+r*r)/(2*r*r)
    J1=pi*a*m/(2*Xa*Xa*Xb); J2=pi*b*m/(2*Xa*Xb*Xb); S=pi*pi*(r*r+a*a)*(r*r+b*b)/(2*r*Xa*Xb)
    # E-J1-J2 : m pi/(4 Xa^2 Xb^2) [2Xa+2Xb-XaXb-2a Xb-2b Xa] = m pi/(4Xa^2Xb^2)[2Xa(1-b)+2Xb(1-a)-XaXb]
    d=pi*m/(4*Xa**2*Xb**2)*(2*Xa*eb+2*Xb*ea-Xa*Xb)
    return S,J1,J2,d
def sstar(d,J1,J2,starts=40,seed=0):
    """max ln S s.t. J1-J1h>=0, J2-J2h>=0, d-dh>=0 (gas with J_g>=0) ; also the other sign patterns through the general cone constraint"""
    rng=np.random.default_rng(seed); best=(-np.inf,None)
    def H(x): return hole(np.exp(x[0]),np.exp(x[1]),np.exp(x[2]))
    def cons(x):
        S,a,b,dd=H(x); return np.array([1-a/J1,1-b/max(J2,1e-9) if J2>0 else 1e-9-b,1-dd/d])
    def consJ0(x):
        S,a,b,dd=H(x); return np.array([1-a/J1,1-dd/d])
    for k in range(starts):
        x0=np.array([rng.uniform(-1.5,.7),rng.uniform(-5,-.05),rng.uniform(-4,-.02)])
        try: s=minimize(lambda x:-np.log(H(x)[0]),x0,method='SLSQP',constraints=[dict(type='ineq',fun=cons)],bounds=[(-4,3),(-9,-1e-9),(-9,-1e-12)],options=dict(maxiter=400,ftol=1e-13))
        except Exception: continue
        c=cons(s.x).min()
        if c>-1e-7 and -s.fun>best[0]: best=(-s.fun,s.x)
    return float(np.exp(best[0])),best[1]
def general(d,J1,J2,x,n=200000,seed=1):
    """random local+global check with the full cone E_g>=|J_g1|+|J_g2|, signs free"""
    rng=np.random.default_rng(seed); y=np.concatenate([x+rng.normal(size=(n//2,3))*np.array([.05,.1,.1]),np.c_[rng.uniform(-2,1,n//2),rng.uniform(-6,0,n//2),rng.uniform(-6,0,n//2)]]); y[:,1:]=np.minimum(y[:,1:],-1e-9)
    S,a,b,dd=hole(np.exp(y[:,0]),np.exp(y[:,1]),np.exp(y[:,2])); Eg=(d-dd)+(J1-a)+(J2-b); ok=Eg>=np.abs(J1-a)+np.abs(J2-b); return S[ok].max() if ok.any() else 0
if __name__=='__main__':
    D='scratch/review9/solution/data/'; z=lambda r:r['xi2']*min(1.,r['S']**(2/3))
    R=json.load(open(D+'rows_rings.json'))['rows']; T=json.load(open(D+'rows_saturns.json'))['rows']
    A=[dict(r,t=t) for t in R for r in R[t] if z(r)<.01]; B=[dict(r,t=t) for t in T for r in T[t] if z(r)<.01]
    top=max(A,key=lambda r:r['ratio']); one=max((r for r in A if r['O2']==0),key=lambda r:r['ratio']); x10=max((r for r in A if abs(r['O2']-1)<1e-6),key=lambda r:r['ratio'])
    st=max(B,key=lambda r:r['ratio']); s2=min((r for r in B),key=lambda r:abs(r['kap']-.793)+abs(r['O1']-1.2)+abs(r['O2']-1))
    for r in (top,one,x10,st,s2):
        T_=r['kap']/(2*pi); dl=r['Phi']+T_*r['S']+(r['O1']-1)*r['J1']+(r['O2']-1)*r['J2']
        s,x=sstar(dl,r['J1'],r['J2']); g=general(dl,r['J1'],r['J2'],x)
        lo=dl; f=lambda q:sstar(q,r['J1'],r['J2'],12)[0]-r['S']; hi=dl; lo=dl/2
        while f(lo)>0: hi=lo; lo/=2
        q=brentq(f,lo,hi,xtol=1e-6*hi); y=1-(dl-q)/r['Phi']; h=.003; e=(np.log(sstar(dl+h*r['Phi'],r['J1'],r['J2'])[0])-np.log(sstar(dl-h*r['Phi'],r['J1'],r['J2'])[0]))/(2*h)
        rr,ea,eb=np.exp(x); print(r['t'],'kap %.4f O1 %.4f O2 %.3g: S %.5f delta %.6f (stored %.6f) S* %.6f (stored %.6f, random full cone max/S* %.6f) S/S* %.5f y %.4f dlnS*/dlnPhi %.3f'%(r['kap'],r['O1'],r['O2'],r['S'],dl,r['delta'],s,r['Sst'],g/s,r['S']/s,y,e),'hole O1 %.5f O2 %.5f'%((1-ea)*(1+rr*rr)/(rr*rr+(1-ea)**2),(1-eb)*(1+rr*rr)/(rr*rr+(1-eb)**2)),flush=True)
