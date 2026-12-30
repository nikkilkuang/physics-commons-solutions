"""The estimates of Theorems A and B tested over a whole space of initial data (numerical support only).
For each estimate: the largest ratio (left side at time tau, squared norm) / (data norm D^K of (1.2) at tau = 0) over ALL data (Psi, T Psi)
with Psi, T Psi = polynomials of degree <= Nd in X times Nl angular harmonics. These data reach H+ and null infinity.
An angular derivative of the level l is measured by sqrt(l(l+1)), which gives an equivalent norm.
The ratio is a largest singular value, so no choice of an example enters. Time-domain solver: evolve.py.
usage: test_all_data.py s m [N Nd Nl K kmax]        defaults 128 20 4 2 9 ;  times 2^k, k <= kmax
(for m = 5 use N = 160 or more: with N = 128 the energy at tau = 512 for s = -1 has a grid error of 13 percent)
(for even N the node X = 1/2, where the weight of E^1 jumps, is counted on the horizon side only; this shifts the ratio for E^1 by a few percent, not its exponents)
Columns (norms in L^2 of the spheres; A_j = all words in T, D, angular derivatives of length <= j), with the power of tau that is proved
as an upper bound, up to powers of log(tau):
 E^1    majorant of the degenerate energy (Lemma 9.1, J = 0)                       -2      (1.3)
 s=+1:  |A_1 Psi_+| on H+  -3  (1.4), Theorem B(a) ;    |d_x A_1 Psi_+| on H+  -1  (1.5)
 s=-1:  |Psi_-| on H+  +1 (m != 0), -2 (m = 0)  Theorem B(b),(c) ;   |K A_1 Psi_-| on H+  -1  (1.6)
 far    sup over r >= 2 of |r albar|^2, or of |r^2 alpha|^2/min(r,tau)             -2      (1.6')
In brackets: local exponent of tau. FAIL is printed if the last local exponent exceeds the proved one by more than 0.45 (logarithms)."""
import sys,time
from evolve import *
import numpy.polynomial.legendre as leg
a=[int(v) for v in sys.argv[1:]]; s,m=a[:2]; N,Nd,Nl,K,kmax=a[2:]+[128,20,4,2,9][len(a)-2:]; t0=time.time()
P=build(s,m,N,Nl); L=P['L']; D=P['D']; X=P['X']; w=np.maximum(P['w'],0); n=P['n']; ell=P['ell']; lam=np.sqrt(ell*(ell+1.)); XD=X*(1-X)
B=np.zeros((2,n,Nl,2,Nd+1,Nl)); V=leg.legvander(2*X-1,Nd)*np.sqrt(2*np.arange(Nd+1)+1)
for c in range(2):
    for l in range(Nl): B[c,:,l,c,:,l]=V
B=B.reshape(2*n*Nl,-1).astype(complex); M=B.shape[1]
comp=lambda U: U.reshape(2,n,Nl,-1)[0]                               # Psi from the state (Psi, T Psi)
dX=lambda u: (D @ u.reshape(n,-1)).reshape(u.shape)
def words(U,k):
    """T^i D^j nabla^l Psi, i+j+l <= k"""
    out=[]; Ui=U
    for i in range(k+1):
        u=comp(Ui)
        for j in range(k-i+1):
            out+=[u*(lam**l)[None,:,None] for l in range(k-i-j+1)]; u=XD[:,None,None]*dX(u)
        if i<k: Ui=L@Ui
    return out
stack=lambda lst,wt: np.concatenate([(u*np.sqrt(wt)[:,None,None]).reshape(n*Nl,-1) for u in lst])
R=np.linalg.qr(stack([v for u in words(B,K) for v in (u,dX(u),dX(dX(u)))],w),mode='r')      # |R c|^2 = data norm of the data B c
def ratio(A): return np.linalg.svd(sl.solve_triangular(R,A.conj().T,trans='C',lower=False),compute_uv=False)[0]**2   # |A R^{-1}|^2
z=np.minimum(X,1-X); left=X<=0.5; far=np.where(X>=0.5)[0]; hor=lambda lst: np.concatenate([u[0].reshape(Nl,-1) for u in lst])
def lhs(U,tau):
    A1=words(U,1); TU=L@U; KA=words(TU+0.5j*m*U,1)
    if s==1: E=[stack(words(U,2),w*np.where(left,1,z**2)),stack([dX(u) for u in A1],w*left),stack(words(TU,1),w*(~left))]
    else:    E=[stack(words(U,2),w*np.where(left,z**2,1)),stack([dX(u) for u in A1],w*(~left)),stack(KA,w*left)]
    q=[ratio(np.concatenate(E))]+([ratio(hor(A1)),ratio(hor([dX(u) for u in A1]))] if s==1 else [ratio(hor([comp(U)])),ratio(hor(KA))])
    wt=[(1-X[i])**2*max(1-X[i],1/tau) if s==1 else 1. for i in far]
    return q+[max(ratio(comp(U)[i].reshape(Nl,-1)*np.sqrt(v)) for i,v in zip(far,wt))]
names=['E^1']+(['H+ A_1 Psi_+','H+ d_x A_1 Psi_+'] if s==1 else ['H+ Psi_-','H+ K A_1 Psi_-'])+['far']; bound=[-2]+([-3,-1] if s==1 else [1 if m else -2,-1])+[-2]
print('s=%+d m=%d N=%d Nd=%d Nl=%d K=%d; data space of dimension %d'%(s,m,N,Nd,Nl,K,M)); print('%6s'%'tau'+''.join('%26s'%('%s [%+d]'%c) for c in zip(names,bound)))
Pk=powers(L,1.0,kmax); prev=None
for k in range(1,kmax+1):
    v=lhs(Pk[k]@B,2.0**k); r=[np.log2(p/q) for p,q in zip(v,prev)] if prev else [np.nan]*4; prev=v
    print('%6.0f'%2**k+''.join('%17.3e (%+6.2f)'%c for c in zip(v,r)))
print('last exponents below the proved ones up to 0.45: '+('PASS' if all(p<=q+0.45 for p,q in zip(r,bound)) else 'FAIL')); print('time %.0f s'%(time.time()-t0),file=sys.stderr)
