"""Direct numerical test of the two Schur inequalities (3.3) behind Theorem 1 (independent of theorem_constants.py):
  (i)  P_j h  <= C_1 phi(sigma_j) + C_J |tau|^{1-a}        (ii) P_j^* h <= C_2 phi(sigma_j) + C_J |tau|^{1-a}
with the TRUE jump density p, h = phi(sigma_j)+|tau|^-a 1{|tau|<=1}, phi(y)=(1+|y|)^{1-a}, at random and adversarial tau (tau parallel to gamma(psi0), all scales).
No stress ceiling.  Importance sampling: psi uniform + log-uniform distance to the angle where gamma is parallel to tau and to the zeros of 1-alpha; delta = mixture of Cauchy laws.
Usage: schur_check.py L a seed C_J C_1 C_2 ntau"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, kernel
B=[(0,0),(1,0),(0,1),(1,1),(1,-1),(2,1),(1,2)]
L=int(sys.argv[1]); a=float(sys.argv[2]); rng=np.random.default_rng(int(sys.argv[3])); CJ,C1,C2=map(float,sys.argv[4:7]); ntau=int(sys.argv[7])
P=np.linspace(0,np.pi/2,129)[:-1]; g=np.array([[k[m[0]%L,m[1]%L] for m in B] for k in (kernel.ob_kernel(L,p) for p in P)]); f=np.fft.fft(g,axis=0)/128
NT=1<<16; TAB=np.fft.ifft(np.concatenate([f[:64],np.zeros((NT-128,len(B)),complex),f[64:]]),axis=0).real*NT      # band-limited interpolation
zer=(np.where((1+TAB[:,0])*(1+np.roll(TAB[:,0],-1))<=0)[0]+.5)*(np.pi/2)/NT
def GAM(psi): x=(psi/(np.pi/2))%1.0*NT; i=x.astype(np.int64)%NT; w=(x-np.floor(x))[:,None]; return TAB[i]*(1-w)+TAB[(i+1)%NT]*w
def pdens(d,y): z=1-np.abs(y)+d*np.where(y>=0,1,-1); return np.where(z>0,np.exp(-np.maximum(z,0)),0)
phi=lambda y:(1+np.abs(y))**(1-a); LL=np.log(np.pi/4/1e-7)
def h(t): r=np.sqrt((t**2).sum(-1)); return phi(t[...,0])+np.where(r<=1,np.maximum(r,1e-15)**-a,0)
def ratio(tau,psi0,adj,n=100000):
    cen=[*zer]+([psi0] if psi0 is not None else []); nc=len(cen); c=rng.integers(0,nc+1,n); x=np.exp(rng.uniform(np.log(1e-7),np.log(np.pi/4),n))*rng.choice([-1,1],n)
    psi=np.where(c==nc,rng.random(n)*np.pi/2,np.array(cen+[0])[c]+x)%(np.pi/2); q=(2/np.pi)*np.ones(n)
    for z in cen: ds=np.abs((psi-z+np.pi/4)%(np.pi/2)-np.pi/4); q=q+np.where(ds>1e-7,1/(2*np.maximum(ds,1e-7)*LL),0)
    wp=(2/np.pi)/(q/(nc+1)); G=GAM(psi); t=-tau if adj else tau; ng2=(G**2).sum(1); c0=-(G@t)/ng2; r=np.sqrt(np.maximum((t**2).sum()-(G@t)**2/ng2,1e-24)/ng2)
    W=np.stack([np.maximum(r,1e-10),np.ones(n),30*np.ones(n),np.minimum(1/np.abs(1+G[:,0]),1e7)]); k=rng.integers(0,5 if adj else 4,n); d=c0+W[np.minimum(k,3),np.arange(n)]*np.tan(np.pi*(rng.random(n)-.5)); qd=(W/np.pi/(W**2+(d-c0)**2)).mean(0)
    if adj:                      # fifth component: z ~ Exp(1) and the sign of the pre-event stress drawn directly (covers |delta| ~ |sigma_j|/|1-alpha|)
        be=1+G[:,0]; be=np.where(np.abs(be)<1e-12,1e-12,be); sg=rng.choice([-1,1],n); d5=(sg*(rng.exponential(size=n)-1)+tau[0])/be; d=np.where(k==4,d5,d); qd=(W/np.pi/(W**2+(d-c0)**2)).sum(0)
        for sg in (1,-1): zz=1+sg*(d*be-tau[0]); qd=qd+.5*np.abs(be)*np.where(zz>0,np.exp(-np.clip(zz,0,700)),0)
        qd=qd/5
    if not adj: dens=pdens(d,tau[0]); new=tau+d[:,None]*G
    else: dens=pdens(d,tau[0]-d*G[:,0]); new=tau-d[:,None]*G
    v=dens/qd*wp*h(new); b=(C2 if adj else C1)*phi(tau[0])+CJ*(tau**2).sum()**((1-a)/2); return v.mean()/b, v.std()/n**.5/b
bi=bs=(0,0); worst=0
for k in range(ntau):
    sc=10**rng.uniform(-3,2)
    if k%3==1: p0=rng.random()*np.pi/2; tau=sc*GAM(np.array([p0]))[0]*rng.choice([-1,1])+(0 if k%2 else sc*1e-3*rng.normal(size=len(B)))
    elif k%3==2: p0=None; tau=np.zeros(len(B)); tau[0]=sc*rng.choice([-1,1]); tau[1:]=1e-2*rng.normal(size=len(B)-1)      # only the yielding site is stressed
    else: p0=None; tau=sc*rng.normal(size=len(B))
    for adj in (False,True):
        x=ratio(tau,p0,adj); m=100000
        while x[1]>.01 and m<6e6: m*=4; x=ratio(tau,p0,adj,m)      # repeat with more samples until the error is below 1% of the bound
        if adj: bs=max(bs,x)
        else: bi=max(bi,x)
        worst=max(worst,x[1])
print('L=%d a=%.1f, %d tau: max (P h)/bound = %.3f(%.0e) ;  max (P* h)/bound = %.3f(%.0e)   (both must be <= 1; largest error of any point %.0e)'%(L,a,ntau,*bi,*bs,worst))
