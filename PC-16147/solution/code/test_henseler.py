"""Independent check of the exact spectra with the matrix PRINTED in arXiv:chao-dyn/9701018 (Henseler, Wirzba, Guhr), section "Four Spheres":
symmetry-reduced characteristic matrix M~(k) for A1 and A2, resonances = zeros of det M~. Nothing is shared with exact.py:
3j symbols from the Schulten-Gordon recursion, rotation matrices from exp(-i beta J_y), spherical harmonics from scipy, Bessel functions from scipy.
For every pole k* of the list: Newton on det M~ from k*, printed is the distance to the zero found; and the winding number of det M~ around the box.
usage: test_henseler.py A1|A2 k0 k1 C list.npz [g0]      (g0: weight g_m for m=0; the paper prints sqrt2, the symmetrised basis requires 1/sqrt2)"""
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS','2')
import sys, numpy as np
from numba import njit
from scipy.special import spherical_jn, spherical_yn, gammaln
from scipy.linalg import expm
@njit(cache=True)
def w3j(j2,j3,m2,m3):
    """(j1 j2 j3; -m2-m3 m2 m3) for all j1=0..j2+j3 (zero where not allowed)"""
    m1=-m2-m3; hi=j2+j3; lo=max(abs(j2-j3),abs(m1)); f=np.zeros(hi+2)
    A=lambda j:np.sqrt(max((j*j-(j2-j3)**2)*1.0*((hi+1)**2-j*j)*(j*j-m1*m1),0.0)); B=lambda j:-(2*j+1)*1.0*(j2*(j2+1)*m1-j3*(j3+1)*m1-j*(j+1)*(m3-m2))
    n=hi-lo+1
    if n==1: f[lo]=1/np.sqrt(2*lo+1.0)
    else:
        g=np.zeros(hi+2); g[hi]=1e-30                                   # downward
        stop=lo; last=hi
        for j in range(hi,lo,-1):                                       # j A(j+1) f(j+1)+B(j) f(j)+(j+1)A(j) f(j-1)=0
            g[j-1]=-(j*A(j+1)*g[j+1]+B(j)*g[j])/((j+1)*A(j)); last=j-1
            if abs(g[j-1])>1e200: g*=1e-200
            if lo>0 and j<hi and abs(g[j-1])<abs(g[j]) and abs(g[j])>=abs(g[j+1]): stop=j-1; break
        if last==lo: f[:]=g
        else:
            u=np.zeros(hi+2); u[lo]=1e-30                               # upward to the matching point
            for j in range(lo,last+1):
                am=0.0 if j==lo else (j+1)*A(j)*u[j-1]
                u[j+1]=-(am+B(j)*u[j])/(j*A(j+1))
                if abs(u[j+1])>1e200: u*=1e-200
            # match on the two points last,last+1 (least squares)
            s=(u[last]*g[last]+u[last+1]*g[last+1])/(u[last]**2+u[last+1]**2); f[last:]=g[last:]; f[lo:last]=s*u[lo:last]
    nrm=0.0
    for j in range(lo,hi+1): nrm+=(2*j+1)*f[j]**2
    sg=1.0 if (j2-j3-m1)%2==0 else -1.0
    f*=sg*(1.0 if f[hi]>0 else -1.0)/np.sqrt(nrm); return f
def rot(l,beta):
    m=np.arange(-l,l+1); jp=np.diag(np.sqrt(l*(l+1)-m[:-1]*(m[:-1]+1.0)),-1); Jy=(jp-jp.T)/2j; return expm(-1j*beta*Jy).real      # <l m|exp(-i beta Jy)|l m'>
def Ylm0(L,theta):
    """Y_lm(theta,0) with Condon-Shortley phase, array [l,m+L]"""
    from scipy.special import lpmv
    Y=np.zeros((L+1,2*L+1)); x=np.cos(theta)
    for m in range(L+1):
        l=np.arange(m,L+1); v=np.exp(0.5*(np.log((2*l+1)/(4*np.pi))+gammaln(l-m+1)-gammaln(l+m+1)))*lpmv(m,l,x); Y[m:,L+m]=v; Y[m:,L-m]=(-1)**m*v
    return Y
@njit(cache=True)
def angular(ls,ms,L,dd,Y,Q,i4):
    """G[l~; a, b]: all k-independent factors of the printed matrix (a=(l,m), b=(l',m'))"""
    n=len(ls); LL=2*L; G=np.zeros((LL+1,n,n),np.complex128)
    for a in range(n):
        l,m=ls[a],ms[a]
        for lp in range(L+1):
            t0=w3j(lp,l,0,0); acc1=np.zeros((LL+1,2*lp+1))
            for M in range(-lp,lp+1):
                q1=w3j(lp,l,M,-m); q2=w3j(lp,l,M,m)
                for lt in range(abs(lp-l),lp+l+1):
                    v=0.0
                    if abs(m-M)<=lt: v+=(1-2*(m%2))*Y[lt,LL+m-M]*q1[lt]
                    if abs(m+M)<=lt: v+=(1-2*Q)*Y[lt,LL-m-M]*q2[lt]
                    acc1[lt,M+lp]=v*(1-2*(abs(M)%2))
            for b in range(n):
                if ls[b]!=lp: continue
                mp=ms[b]
                for lt in range(abs(lp-l),lp+l+1):
                    s=0.0
                    for M in range(-lp,lp+1): s+=acc1[lt,M+lp]*(dd[lp,L+mp,L+M]+(1-2*((Q+mp)%2))*dd[lp,L-mp,L+M])
                    G[lt,a,b]=i4[(lp-l+lt)%4]*np.sqrt((2*l+1.0)*(2*lp+1)*(2*lt+1))*t0[lt]*s
    return G
class Printed:
    def __init__(self,irr,L,g0,ratio=6.0):
        Q=0 if irr=='A1' else 1; self.ratio=ratio; self.L=L; be=np.arccos(-1/3.); th=np.arccos(-2/np.sqrt(6.))
        st=[(l,m) for m in range(0,L+1,3) for l in range(m,L+1) if not (Q==1 and m==0)]           # for A2 the rows m=0 are those of the unit matrix
        self.l=np.array([s[0] for s in st]); self.m=np.array([s[1] for s in st]); dd=np.zeros((L+1,2*L+1,2*L+1))
        for l in range(L+1): dd[l,L-l:L+l+1,L-l:L+l+1]=rot(l,be)
        self.G=angular(self.l,self.m,L,dd,Ylm0(2*L,th),Q,np.array([1,1j,-1,-1j])); g=np.where(self.m==0,g0,1.0); self.G*=1.5*np.sqrt(4*np.pi)*g[None,:,None]*g[None,None,:]
    def mat(self,k):
        h=lambda l,z:spherical_jn(l,z)+1j*spherical_yn(l,z); L=np.arange(2*self.L+1); lt=h(L,k*self.ratio); j=spherical_jn(np.arange(self.L+1),k); hh=h(np.arange(self.L+1),k)
        W=np.tensordot(lt,self.G,1)*j[self.l][:,None]/hh[self.l][None]; r=np.exp(1j*k*0); return np.eye(len(self.l))+W*r
    def sld(self,k): return np.linalg.slogdet(self.mat(k))
    def newton(self,k,it=6):
        for _ in range(it):
            e=1e-6; s0,l0=self.sld(k); sp,lp=self.sld(k+e); sm,lm=self.sld(k-e); D=(sp/s0*np.exp(lp-l0)-sm/s0*np.exp(lm-l0))/(2*e); st=-1/D; k+=st
            if abs(st)<1e-12: break
        return k
    def winding(self,a,b,C,top=0.05):
        path=[complex(x,-C) for x in np.linspace(a,b,int(16*(b-a))+4)]+[complex(b,y) for y in np.linspace(-C,top,14)][1:]+[complex(x,top) for x in np.linspace(b,a,int(12*(b-a))+4)][1:]+[complex(a,y) for y in np.linspace(top,-C,14)][1:]
        s=[self.sld(p)[0] for p in path]
        for _ in range(14):
            ph=np.angle(np.array(s[1:])/np.array(s[:-1])); w=np.where(np.abs(ph)>0.8)[0]
            if len(w)==0: break
            for i in w[::-1]: q=(path[i]+path[i+1])/2; path.insert(i+1,q); s.insert(i+1,self.sld(q)[0])
        return np.angle(np.array(s[1:])/np.array(s[:-1])).sum()/2/np.pi,len(path)
if __name__=='__main__':
    from sympy.physics.wigner import wigner_3j
    rng=np.random.default_rng(1); w=0
    for _ in range(60):
        j2,j3=rng.integers(0,25,2); m2=rng.integers(-j2,j2+1); m3=rng.integers(-j3,j3+1); f=w3j(j2,j3,m2,m3); lo=max(abs(j2-j3),abs(m2+m3)); j1=rng.integers(lo,j2+j3+1); w=max(w,abs(f[j1]-float(wigner_3j(int(j1),int(j2),int(j3),int(-m2-m3),int(m2),int(m3)))))
    irr=sys.argv[1]; a,b,C=[float(x) for x in sys.argv[2:5]]; q=np.load(sys.argv[5]); g0=float(sys.argv[6]) if len(sys.argv)>6 else 1/np.sqrt(2); z=q['z']; z=z[(z.real>a)&(z.real<b)&(z.imag>-C)]
    L=int(np.ceil(b+4.5*b**(1/3)+4)); X=Printed(irr,L,g0); n=np.array([X.newton(k) for k in z]); wn=X.winding(a,b,C)
    print(f"3j symbols vs sympy: {w:.1e}.  {irr} g0={g0:.4f} L={L} n={len(X.l)}: {len(z)} poles of the list in ({a:g},{b:g}), Im k>-{C:g}; winding number of the printed determinant {wn[0]:.4f} ({wn[1]} points)")
    if len(z)==0: sys.exit()
    print("largest distance between a listed pole and the zero of the printed determinant: %.1e, median %.1e"%(np.abs(n-z).max(),np.median(np.abs(n-z)))); 
    for k,x in list(zip(z,n))[:6]: print("   list %.8f %+.8fi   printed matrix %.8f %+.8fi"%(k.real,k.imag,x.real,x.imag))
