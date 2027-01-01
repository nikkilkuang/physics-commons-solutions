"""Completeness and degeneracy test without any symmetry reduction: characteristic matrix of all four spheres in one common coordinate frame,
 M = 1 + j_l'(k) S_{l'm',lm}(c_i-c_j) / h_l(k)   (i != j),   S = 4 pi sum_l'' i^(l'+l''-l) h_l''(k d) Y_l''m''(c_i-c_j) int Y_lm Y*_l'm' Y*_l''m'' ,
 programmed from this formula with 3j symbols (nothing in common with exact.py). Checks: (1) winding number of det M in the box = sum over sectors of
 (dimension)*(number of listed poles); (2) at every listed pole the number of vanishing singular values of M equals the dimension of the sector.
usage: test_full_matrix.py k0 k1 C listA1 listA2 listE listT1 listT2 [L]"""
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS','2')
import sys, numpy as np
from numba import njit
from scipy.special import spherical_jn, spherical_yn
import tetra
from test_henseler import w3j, Ylm0
@njit(cache=True)
def gaunt(L):
    """int Y_lm Y*_l'm' Y*_l'',m-m' , array [lm, l'm', l'']"""
    n=(L+1)**2; G=np.zeros((n,n,2*L+1))
    for l in range(L+1):
        for lp in range(L+1):
            z=w3j(l,lp,0,0)
            for m in range(-l,l+1):
                for mp in range(-lp,lp+1):
                    q=w3j(l,lp,m,-mp); s=1-2*(abs(m)%2)
                    for t in range(max(abs(l-lp),abs(m-mp)),l+lp+1): G[l*l+l+m,lp*lp+lp+mp,t]=s*np.sqrt((2*l+1)*(2*lp+1)*(2*t+1)/(4*np.pi))*z[t]*q[t]
    return G
class FullMatrix:
    def __init__(self,d,L):
        self.L=L; self.d=d; n=(L+1)**2; G=gaunt(L); c=tetra.centers(d); l=np.concatenate([[i]*(2*i+1) for i in range(L+1)]); m=np.concatenate([np.arange(-i,i+1) for i in range(L+1)]); self.l=l; self.n=n
        self.S={}                                                      # S[(i,j)][l'', l'm', lm] without h_l''
        ph=np.array([1,1j,-1,-1j])[(l[:,None,None]+np.arange(2*L+1)[None,None]-l[None,:,None])%4]             # i^(l'+l''-l), index [l'm', lm, l'']
        for i in range(4):
            for j in range(4):
                if i==j: continue
                v=(c[i]-c[j])/d; Y=Ylm0(2*L,np.arccos(np.clip(v[2],-1,1))); f=np.arctan2(v[1],v[0]); dm=m[None,:]-m[:,None]      # m''=m-m'
                YY=np.where(np.abs(dm)[...,None]<=np.arange(2*L+1),np.moveaxis(Y[:,2*L+dm],0,-1),0)*np.exp(1j*dm*f)[...,None]; self.S[(i,j)]=np.moveaxis(4*np.pi*ph*YY*np.swapaxes(G,0,1),-1,0)
    def mat(self,k):
        h=lambda l,z:spherical_jn(l,z)+1j*spherical_yn(l,z); L=self.L; ht=h(np.arange(2*L+1),k*self.d); j=spherical_jn(np.arange(L+1),k)[self.l]; hh=h(np.arange(L+1),k)[self.l]; n=self.n; M=np.eye(4*n,dtype=complex)
        for (a,b),S in self.S.items(): M[a*n:(a+1)*n,b*n:(b+1)*n]=j[:,None]*np.tensordot(ht,S,1)/hh[None]
        return M
if __name__=='__main__':
    a,b,C=[float(x) for x in sys.argv[1:4]]; L=int(sys.argv[9]) if len(sys.argv)>9 else int(np.ceil(b+4.5*b**(1/3)+3)); F=FullMatrix(6.0,L); tot=0; print(f"d/R=6, full matrix of the four spheres, L={L}, dimension {4*F.n}")
    for irr,dim,f in zip(('A1','A2','E','T1','T2'),(1,1,2,3,3),sys.argv[4:9]):
        q=np.load(f); z=q['z']; z=z[(z.real>a)&(z.real<b)&(z.imag>-C)]; tot+=dim*len(z); r=[]
        for k in z: s=np.sort(np.linalg.svd(F.mat(k),compute_uv=False)); r.append((int((s<1e-6).sum()),s[dim-1],s[dim]))
        print(f"  {irr}: {len(z)} poles, number of vanishing singular values {sorted(set(x[0] for x in r))} (expected {dim}); largest vanishing one {max([x[1] for x in r] or [0]):.1e}, smallest of the others {min([x[2] for x in r] or [0]):.1e}",flush=True)
    c={}
    def f(k):
        if k not in c: c[k]=np.linalg.slogdet(F.mat(k))[0]
        return c[k]
    def edge(u,v,lev=0):
        w=(u+v)/2; p=np.angle(f(w)/f(u)); q=np.angle(f(v)/f(w))
        if (abs(p)<0.7 and abs(q)<0.7 and abs(p-q)<0.5) or lev>30: return p+q
        return edge(u,w,lev+1)+edge(w,v,lev+1)
    P=[complex(a,-C),complex(b,-C),complex(b,0.03),complex(a,0.03),complex(a,-C)]; t=0
    for u,v in zip(P,P[1:]): n=max(1,int(abs(v-u)/0.1)); g=[u+(v-u)*i/n for i in range(n+1)]; t+=sum(edge(x,y) for x,y in zip(g,g[1:]))
    print(f"  winding number of det M in {a:g}<Re k<{b:g}, Im k>-{C:g}: {t/2/np.pi:.4f} ({len(c)} points); sum of dimension*(listed poles) = {tot}")
