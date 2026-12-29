# independent bounds from positivity of the energy in B_R:  sum n a_n^2 <= 1  (R=1), rho_bar = r sin + sum a_n r^-n sin n th
import numpy as np
from scipy.optimize import minimize_scalar
f=lambda t: t+np.sqrt(-np.log(1-t**-2))
r=minimize_scalar(f,bounds=(1.01,3),method='bounded'); print("min_t t+sqrt(-log(1-t^-2)) =",r.fun,"at t =",r.x)
print("zbar on r=2R: 2+sqrt(log(4/3)) =",2+np.sqrt(np.log(4/3)))
# random Markovian interiors (nonlocal conductances + killing), lattice exterior
M=120; h=np.pi/(M+1); th=h*np.arange(1,M+1); n=np.arange(1,M+1)
S=np.sin(np.outer(th,n)); Sinv=2/(M+1)*S.T; lam=2*np.arcsinh(np.sin(n*h/2)); A=S@np.diag(np.sinh(lam))@Sinv; b=2*np.sinh(lam[0])*np.sin(th)
rng=np.random.default_rng(5); E=[];mx=[];zz=[]
tg=np.linspace(0,np.pi,361)
for t in range(3000):
    C=np.zeros((M,M)); m=rng.integers(0,400); i=rng.integers(0,M,m); j=rng.integers(0,M,m); C[i,j]+=10**rng.uniform(-4,3,m); C=C+C.T; np.fill_diagonal(C,0)
    k=np.where(rng.random(M)<rng.random()**2,10**rng.uniform(-4,3,M),0.)
    g=np.linalg.solve(A+np.diag(C.sum(1)+k)-C,b); a=Sinv@g; a[0]-=1
    w=np.sinh(lam)/np.sinh(lam[0])           # lattice version of n
    E.append((w*a*a).sum()); mx.append(g.max()); zz.append(np.abs(2*np.cos(tg)-np.cos(np.outer(tg,n))@(a*2.0**-n)).max())
print("random interiors: max sum n a_n^2 =",max(E)," max rho_bar/R =",max(mx)," max |zbar^e|/R on r=2R =",max(zz))
