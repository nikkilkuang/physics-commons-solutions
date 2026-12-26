"""Independent symmetric Rayleigh form for toric perturbations."""
import numpy as np
from numpy.polynomial.legendre import leggauss
import scipy.linalg as la
from toric_spectrum import operators

def forms(k,n,nquad=None,mode=2):
    y,w = leggauss(nquad or max(40,3*n))
    H,P,Q,I,E,_,_,C,_,_,Cx,B,Bx,Ix = operators((1+y)/2,k,n,extras=True,mode=mode)
    # Flux vector X^i = B/(4 e) (div H - dP)^i, exact solution of the warp constraint.
    # Keep just the three tensor functions and P. There is no Maxwell trial scalar.
    N = 4*n
    H,P,E,C,Cx = (v[...,:N] for v in (H,P,E,C,Cx))
    e = np.sqrt(3)/4
    Xlo = B*C/(4*e)
    dflux = ((Ix[0]*B+I[0]*Bx)*C[0]+I[0]*B*Cx[0]+1j*mode*I[1]*B*C[1])/(4*e)
    gram = np.zeros((N,N),complex)
    stiff = np.zeros_like(gram)
    for i,j in np.ndindex(3,3):
        test = (w[:,None]*I[i]*I[j]*H[i,j]).conj().T
        gram += test@H[i,j]/2
        stiff += test@(B*E[i,j])
    for i in range(3):
        gram += 4*(w[:,None]*I[i]*Xlo[i]).conj().T@Xlo[i]
    stiff += 4*(w[:,None]*dflux).conj().T@(B*dflux+e*P)
    asym=la.norm(stiff-stiff.conj().T)/la.norm(stiff)
    return (stiff.real+stiff.real.T)/2,gram.real,asym

def eig(k,n,mode=2):
    stiff,gram,asym=forms(k,n,mode=mode)
    vals,vecs=la.eigh(stiff,gram,subset_by_index=(0,min(3,len(gram)-1)))
    return vals,vecs,asym
if __name__=='__main__':
    for k in (1.,1.02,1.1,1.2,1.5,2.,3.,6.):
        print('k',k)
        for n in (1,2,4,8):
            vals,vecs,asym=eig(k,n)
            print(n, vals[0],asym, (vecs[:,0]/max(abs(vecs[:,0]))) if n==1 else '')
