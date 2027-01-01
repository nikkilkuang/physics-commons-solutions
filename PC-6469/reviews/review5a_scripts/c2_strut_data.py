"""(4.1a) against the author's own strut runs: for every stored strut ring take R from the thin-ring J1 and compare the needed Lambda with the one imposed."""
import json,glob,os,numpy as np
from scipy.optimize import brentq
D='scratch/review5/solution/data'
# (b) of c1 numerically
import random
def F(R,k,O,O2,De):
    K=np.sqrt(1+(1-O*O)*R*R); rh=np.hypot(k,O2); mu=K/(2*(k+rh)); return 2*np.pi*R*np.sqrt(1+R*R)*mu/2-De/4*np.pi*R*R
mx=0
for _ in range(1000):
    O=random.uniform(0,1.0); R=10**random.uniform(-1,1); k=10**random.uniform(-.5,1); O2=random.uniform(0,2)
    lam=((1+2*R*R)/np.sqrt(1+R*R)*np.sqrt(1+(1-O*O)*R*R)+R*np.sqrt(1+R*R)*(1-O*O)*R/np.sqrt(1+(1-O*O)*R*R))/(2*R)
    De=2*lam/(k+np.hypot(k,O2)); h=1e-5*R; d=(F(R+h,k,O,O2,De)-F(R-h,k,O,O2,De))/(2*h); s=(F(R*1.01,k,O,O2,0)-F(R*.99,k,O,O2,0))/(.02*R); mx=max(mx,abs(d/s))
print('(b) |dF/dR| at the Lambda of (4.1a), relative to the ring part: max %.1e (1000 random points)'%mx)
def thin(R,k,O):
    K2=1+(1-O*O)*R*R
    if K2<=0: return None
    K=np.sqrt(K2); q=np.sqrt(1+R*R); lam=((1+2*R*R)/q*K+R*q*(1-O*O)*R/K)/(2*R); J=np.pi*R**3*q*O/(4*K*k); S=np.pi**2*R*q*K/(2*k*k); r0=K/(2*k); return lam,J,S,r0*q/R
print('tag   kappa  Omega1    L       J1      | R(thin,J1)  eps   Lambda_num  Lambda_thin(R)  ratio  (ratio-1)/eps | S/S_thin  cut')
out=[]
for f in sorted(glob.glob(D+'/STR*.jsonl')):
    for l in open(f):
        r=json.loads(l)
        if r['O2']!=0: continue
        k,O,J=r['kap'],r['O1'],r['J1']; Rm=(1/np.sqrt(O*O-1))*(1-1e-12) if O>1 else 1e4
        g=lambda x:np.log(thin(np.exp(x),k,O)[1]/J)
        try: R=np.exp(brentq(g,np.log(1e-3),np.log(Rm)))
        except Exception as e: continue
        lam,_,S,eps=thin(R,k,O); ln=k*(np.exp(-r['L']/2)-1); ok=r['kerr']<1e-3 and r['xi2']*min(1,r['S']**(2/3))<.1
        out.append((os.path.basename(f)[:-6],k,O,r['L'],J,R,eps,ln,lam,ln/lam,(ln/lam-1)/eps,r['S']/S,ok))
for o in out:
    if o[0] in('STR2','STR8','STR2b') : print('%-5s %6.3f %7.4f %7.3f %8.3f | %6.3f %6.3f  %8.4f %8.4f  %7.3f %7.2f | %6.3f %s'%o)
