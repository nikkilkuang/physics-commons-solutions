"""Independent check of tied_period.py: own reading and binning of the lists, scan over the exponent s with a linear problem at every s (Gauss-Newton for the logarithmic residual), global minimum.
Printed: median and range of the 18 fits, constant fixed and free.     usage: test_tied_period.py"""
import glob,re,numpy as np
from scipy.optimize import minimize_scalar
D='../data/'; RULE={6:(.60,.65,.70),8:(.48,.52,.56),10:(.405,.44,.47)}; CH={'A2':-1,'E':0,'T1':-1,'T2':1}; L3=np.log(3)
def dens(d,irr,C,km):
    z=np.load(f'{D}d{d}_{irr}_full_1e4.npz')['z']; x=z.real[-z.imag<C]; e=1e4*10**(-np.arange(0,200)/24.); K=[];R=[]
    for hi,lo in zip(e[:-1],e[1:]):
        if lo<km*(1-1e-9): break
        n=np.count_nonzero((x>lo)&(x<=hi)); 
        if n: K.append((lo*hi)**.5); R.append(n/(hi-lo))
    for f in glob.glob(f'{D}d{d}_{irr}_*.npz'):
        if not re.search(r'_(log|ext|far)_',f): continue
        q=np.load(f); w=-q['z'].imag<C
        for j,(a,b) in enumerate(q['runs']):
            c=(a+b)/2
            if c>1e4 and c>km: K.append(c); R.append(np.count_nonzero(w&(q['run']==j))/(b-a))
    o=np.argsort(K); return np.array(K)[o],np.array(R)[o]
def cost(s,lk,y,J,b,free,full=False):
    X=[np.ones_like(lk)]+[f(2*np.pi*j*s*lk/L3) for j in range(1,J+1) for f in (np.cos,np.sin)]; X=np.array(X).T*np.exp(s*(lk-lk.mean()))[:,None]
    if free: X=np.hstack([X,np.ones((len(lk),1))]); b=0.
    w=np.exp(-y); c=np.linalg.lstsq(X*w[:,None],(np.exp(y)-b)*w,rcond=None)[0]; F=lambda c:np.sum((np.log(np.maximum(X@c+b,1e-9))-y)**2); v=F(c)
    for _ in range(60):
        m=np.maximum(X@c+b,1e-9); h=np.linalg.lstsq(X/m[:,None],y-np.log(m),rcond=None)[0]; t=1.
        while t>1e-7 and F(c+t*h)>v: t/=2
        if t<=1e-7: break
        c=c+t*h; u=F(c)
        if v-u<1e-14*v: v=u; break
        v=u
    return v
S=np.arange(.25,.6501,.004); big=0
for d in (6,8,10):
    for irr in CH:
        o=[]
        for free in (False,True):
            r=[]
            for C in RULE[d]:
                for km in (300,1000,3000):
                    K,R=dens(d,irr,C,km); lk,y=np.log(K),np.log(R); b=CH[irr]*(d-2)/(4*np.pi)
                    for J in (2,3):
                        v=[cost(s,lk,y,J,b,free) for s in S]; i=int(np.argmin(v)); i=min(max(i,1),len(S)-2); m=minimize_scalar(lambda s:cost(s,lk,y,J,b,free),bounds=(S[i-1],S[i+1]),method='bounded',options=dict(xatol=1e-7)); r.append(m.x)
            o.append(np.array(r))
        print(d,irr,f'n={len(K)}','fixed: %.4f (%.4f-%.4f)'%(1+np.median(o[0]),1+o[0].min(),1+o[0].max()),' free: %.4f (%.4f-%.4f)'%(1+np.median(o[1]),1+o[1].min(),1+o[1].max()),flush=True)
