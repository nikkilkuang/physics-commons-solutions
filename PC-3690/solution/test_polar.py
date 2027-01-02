"""Check the higher heat identities on a generic metric by direct Gauss-basis sums."""
import numpy as np
from flint import ctx
from polar_heat import Polar
from ewald import generic,charges,compound,PAIRS
from scipy.special import eval_jacobi


def test(plane=7,vector=16):
    ctx.prec=160
    m=Polar('Wilson',0,1.34,1.35,1.34,9,4,5)
    total=np.zeros(len(m.tags));B=np.linalg.cholesky(generic()).T
    e=np.array([2.,-1.,3.,0.,1.]);e/=np.linalg.norm(e)
    for du,S in enumerate([B,np.linalg.inv(B).T]):
        vec,pl,w=charges(S.T@S,plane,vector)
        for p,V,W in [(1,vec@S.T,np.ones(len(vec))),(2,pl@compound(S).T,w)]:
            s=2*(p-1)+du
            norm=(V*V).sum(axis=1)
            if p==1:u=(V@e)**2/norm
            else:
                ct=np.zeros((len(V),5))
                for k,(i,j) in enumerate(PAIRS):
                    ct[:,i]-=e[j]*V[:,k];ct[:,j]+=e[i]*V[:,k]
                u=(ct*ct).sum(axis=1)/norm
            t=norm**(1/p);xx=p*np.pi*t
            for ix in np.array_split(np.arange(len(xx)),max(1,len(xx)//1500)):
                R,f=m.radial(s,xx[ix]);hor=np.stack([u[ix]**j for j in range(m.S+1)],axis=1)
                values=np.einsum('ain,ai->an',R[:,:,:len(m.tags)],hor)
                total+=(np.exp(-xx[ix])*W[ix]/t[ix]**(p-1))@values
    dd=total-m.rhs_float[:len(m.tags)]
    return [max(abs(dd[i]) for i,(o,t,j) in enumerate(m.tags) if o==k) for k in range(m.order+1)]


if __name__=='__main__':
    print('7 / 16',test());print('8.75 / 22',test(8.75,22))
