"""Independent discrete shear transforms against Ewald, and a matrix-gamma check of chi."""
import argparse
from pathlib import Path
from time import perf_counter
import json

import numpy as np
from scipy.integrate import quad

from ewald import energy
from flat_support import DATA
from parabolic23 import Expansion, characteristic, gram


def from_matrix_gamma(x,y):
    # Matrix Laplace representation followed by two triangular coordinates
    # and the ordinary Gaussian integral over the off-diagonal coordinate.
    def row(h):
        def integrand(k):
            return np.exp(-k*k-y*y/(4*k*k))/np.sqrt(1+x*x/(4*h*h*k*k))
        return h*np.exp(-h*h-x*x/(4*h*h))*quad(integrand,0.,12.,epsabs=1.e-18,epsrel=1.e-11)[0]
    return 4/np.sqrt(np.pi)*quad(row,0.,12.,epsabs=1.e-16,epsrel=1.e-10)[0]


def test(n,cut):
    z=json.loads((DATA/'parabolic23_trial.json').read_text());B=np.array(z['B']);C=np.array(z['C'])
    E=Expansion(B,C,cut,30);generator=np.array([1,13,47,81,121,156])
    t=np.arange(n)
    x=((np.outer(t,generator)+n//2)%n-n//2)/n
    true=np.array([energy(gram(B,C,u.reshape(2,3)),4.5,11.) for u in x])
    ft=np.fft.fft(true,axis=0).real/n
    tabs=np.zeros((n,3));tabs[0]=E.const
    k=E.freq@generator%n
    np.add.at(tabs,k,E.coeff/2);np.add.at(tabs,(-k)%n,E.coeff/2)
    maxerr=np.max(abs(ft-tabs),axis=0)
    pairs=np.array([[1.7,1.1],[3.,3.],[8.5,2.2],[9.1,6.4],[10.2,.7]])
    c=characteristic(pairs[:,0],pairs[:,1],40)
    other=np.array([from_matrix_gamma(*v) for v in pairs])
    assert max(maxerr)<3.e-6 and np.max(abs(c-other)/c)<1.e-8
    return dict(order=n,cut=cut,ewald_area=4.5,ewald_vector=11,generator=generator.tolist(),
                rank_one=E.n1,rank_two=E.n2,max_transform_error=maxerr.tolist(),singular_values=pairs.tolist(),
                bessel=c.tolist(),matrix_gamma=other.tolist(),relative_error=float(np.max(abs(c-other)/c)))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--order',type=int,default=257);p.add_argument('--cut',type=float,default=30.)
    p.add_argument('--out',type=Path,default=DATA/'shear_mode_check.json');a=p.parse_args();at=perf_counter()
    r=test(a.order,a.cut);r['seconds']=perf_counter()-at
    a.out.write_text(json.dumps(r,indent=2)+'\n')
    print(r['max_transform_error'],r['relative_error'],flush=True)
