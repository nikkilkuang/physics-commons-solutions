"""Exact doubly spinning flat black ring (Pomeransky-Sen'kov, arXiv:hep-th/0612005: mass, angular momenta, horizon volume), G=1.
J1: S^1 rotation (their S_phi), J2: S^2 rotation (their S_psi).  T, Omega1, Omega2 follow from the first law dM=TdS+Omega1 dJ1+Omega2 dJ2, which is solved
for them with exact derivatives (the Smarr relation M=(3/2)(TS+Omega1 J1+Omega2 J2) then holds identically because of the scaling M~k^2, S~k^3, J~k^3; printing it only tests the code).
usage: ps_flat.py [TAG ...]   compares stored small AdS5 rings with the flat ring at equal (kappa,Omega1,Omega2)"""
import sys,json,os,numpy as np,sympy as sp; from scipy.optimize import fsolve
pi=np.pi; data=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'data')
k,l,n=sp.symbols('k l n',positive=True); y=(-l+sp.sqrt(l*l-4*n))/(2*n); q=sp.sqrt((1+n)**2-l*l); P=sp.pi
Q=sp.Matrix([3*k**2*P*l/(1-l+n),8*P**2*k**3*(1+l+n)*l/((1/y-y)*(1-n)**2),2*k**3*P*l*(1+l-6*n+l*n+n*n)*q/((1-n)**2*(1-l+n)**2),4*k**3*P*l*sp.sqrt(n)*q/((1-n)**2*(1-l+n))])
F=sp.lambdify((k,l,n),[list(Q),Q.jacobian([k,l,n]).tolist()],'numpy')
def ring(k,l,n):
    """M,S,J1,J2,kappa,Omega1,Omega2"""
    v,D=F(k,l,n); D=np.array(D,float); T,O1,O2=np.linalg.solve(D[1:].T,D[0]); return np.array([*map(float,v),2*pi*T,O1,O2])
def at(kap,O1,O2,x0=None):
    """ring with given kappa, Omega1, Omega2 (Omega2>0)"""
    sg=lambda z:1/(1+np.exp(-z)); par=lambda z:(np.exp(z[0]),(lambda n:2*np.sqrt(n)+(1+n-2*np.sqrt(n))*sg(z[2]))(sg(z[1])),sg(z[1])); f=lambda z:np.log(np.abs(ring(*par(z))[4:])/np.array([kap,O1,O2]))
    best=None
    for g in ([x0] if x0 is not None else [])+[(np.log(.5/O1),a,b) for a in (-6,-4,-2.5) for b in (-1.,0,1.,-2)]:
        z,i,ok,m=fsolve(f,g,full_output=True,xtol=1e-13); 
        if ok==1 and np.abs(f(z)).max()<1e-9: return ring(*par(z)),z
    return None,None
if __name__=='__main__':
    np.seterr(all='ignore'); rng=np.random.default_rng(1); w=0; amax=0; X=[]
    for _ in range(20000):
        n_=rng.uniform(0,.99)**2; l_=2*np.sqrt(n_)+(1+n_-2*np.sqrt(n_))*rng.uniform(0.0005,.9995); r=ring(1.,l_,n_); w=max(w,abs(1.5*(r[4]/(2*pi)*r[1]+r[5]*r[2]+r[6]*r[3])/r[0]-1)); X.append((r[1]/(4*np.sqrt(2/pi)*pi/3**1.5*r[0]**1.5/ (1)),l_,n_))
    X=np.array(X); print('Smarr relation (identity, test of the code), 20000 random members: max relative error %.1e'%w)
    S0=lambda M:2*pi**2*(8*M/(3*pi))**1.5/4       # static hole
    a=np.array([ring(1.,l_,n_)[1]/S0(ring(1.,l_,n_)[0]) for _,l_,n_ in X[:6000]]); i=a.argmax(); print('largest S/S_static(M) over doubly spinning flat rings: %.4f at lambda=%.3f nu=%.2e (single spin: 1/(2 sqrt2)=%.4f)'%(a[i],X[i,1],X[i,2],1/np.sqrt(8)))
    for t in sys.argv[1:]:
        print(t,'  kappa  Omega1 Omega2   S/S_flat-1  J1/J1_flat-1  J2/J2_flat-1   times Omega1^2'); x0=None
        for L in open(os.path.join(data,t+'.jsonl')):
            r=json.loads(L)
            if r['O2']<=0.05: continue
            f,x0=at(r['kap'],r['O1'],r['O2'],x0)
            if f is None: x0=None; print('  no flat ring found at',r['kap'],r['O1'],r['O2']); continue
            d=np.array([r['S']/f[1],r['J1']/f[2],r['J2']/f[3]])-1; print('   %.4f %.4f %.4f  '%(r['kap'],r['O1'],r['O2']),' '.join('%8.4f'%z for z in d),'  ',' '.join('%7.3f'%z for z in d*r['O1']**2))
