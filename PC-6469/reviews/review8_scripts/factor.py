# independent S*: own root finding with the Kerr-AdS5 charges; factor d ln S*/d ln Phi
import json,numpy as np
from scipy.optimize import brentq, minimize_scalar
pi=np.pi; D='scratch/review8/solution/data/'
def K(r,a,b):
    Xa,Xb=1-a*a,1-b*b; m=(r*r+a*a)*(r*r+b*b)*(1+r*r)/(2*r*r)
    return (pi*m*(2*Xa+2*Xb-Xa*Xb)/(4*Xa**2*Xb**2), pi*a*m/(2*Xa**2*Xb), pi*b*m/(2*Xa*Xb**2), pi**2*(r*r+a*a)*(r*r+b*b)/(2*Xa*Xb*r))
def Sstar(E,J1,J2):
    """max of S over holes with Omega_i<=1 plus gas with E_gas>=|J1g|+|J2g| : only the three candidates of Sec 3"""
    J1,J2=max(J1,J2),min(J1,J2); d=E-J1-J2; out=[]
    # both Omega=1: a=b=r^2
    f=lambda u:(lambda a:K(np.sqrt(a),a,a))(1-np.exp(u)); g=lambda u:(lambda q:q[0]-q[1]-q[2]-d)(f(u))
    u=brentq(g,np.log(1e-5),-1e-12,xtol=1e-14,rtol=1e-14); q=f(u)
    if q[1]<=J1 and q[2]<=J2: return q[3],2
    # Omega1=1: r^2=a; J2 fixed by b
    def hole(u):
        a=1-np.exp(u); r=np.sqrt(a)
        if J2<=0: return K(r,a,0.)
        v=brentq(lambda v:np.log(K(r,a,1-np.exp(v))[2]/J2),np.log(1e-6),-1e-13,xtol=1e-14,rtol=1e-14); return K(r,a,1-np.exp(v))
    u=brentq(lambda u:(lambda q:q[0]-q[1]-q[2]-d)(hole(u)),np.log(1e-5),-1e-9,xtol=1e-13,rtol=1e-14); q=hole(u)
    if q[1]<=J1: return q[3],1
    return np.nan,0
def rows(name):
    d=json.load(open(D+'rows_%s.json'%name))['rows']; return [(t,r) for t in d for r in d[t] if r['xi2']*min(1.,r['S']**(2/3))<.01]
for name in ('rings','saturns'):
    A=rows(name); A.sort(key=lambda z:-z[1]['ratio']); rng=np.random.default_rng(3)
    sel=A[:3]+[z for z in A if z[1]['O2']==0][:1]+sorted(A,key=lambda z:z[1]['kap'])[:4]+sorted(A,key=lambda z:-z[1]['Phi'])[:1]+[A[i] for i in rng.integers(0,len(A),8)]
    for t,r in sel:
        E=r['Phi']+r['kap']/(2*pi)*r['S']+r['O1']*r['J1']+r['O2']*r['J2']; h=1e-4*abs(r['Phi'])
        try:
            s0,ph=Sstar(E,r['J1'],r['J2']); sp,_=Sstar(E+h,r['J1'],r['J2']); sm,_=Sstar(E-h,r['J1'],r['J2'])
            print('%-8s %-7s k=%.3f O1=%.4f O2=%.2f E=%.4g Phi/E=%.4f  ratio own %.5f stored %.5f phase %d  dlnS*/dlnPhi=%.3f'%(name,t,r['kap'],r['O1'],r['O2'],E,r['Phi']/E,r['S']/s0,r['ratio'],ph,(sp-sm)/(2*h)*r['Phi']/s0))
        except Exception as e: print(name,t,r['kap'],r['O1'],r['O2'],'fail',e)
