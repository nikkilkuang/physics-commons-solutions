"""Reproduction of published numbers: exponents alpha of N(k)=a k^alpha, least squares on [0,2000], d/R=6, against Fig. 6 of the posing paper
(arXiv:1008.0718v1; curves digitized from the vector PDF, digitize_fig6.py -> data/posing_paper_fig6_digitized.json).
Second part: the same fit on longer ranges, showing that the agreement of A1 with 1.2354 on [0,2000] does not survive."""
import os, json, numpy as np
from scipy.optimize import least_squares
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data',''); g0=0.84974; pub=json.load(open(D+'posing_paper_fig6_digitized.json'))
def fit(z,C,K):
    """least squares of N(k)=a k^alpha on a uniform grid of 4000 points"""
    x=np.sort(z.real[z.imag>-C]); x=x[x<=K]; k=np.linspace(1,K,4000); N=np.searchsorted(x,k,side='right').astype(float)
    return least_squares(lambda p:np.exp(p[0]+p[1]*np.log(k/K))-N,[np.log(len(x)),1.3],x_scale=[1,0.1]).x[1]
if __name__=='__main__':
    for irr,f in (('A1','fig06a'),('A2','fig06b')):
        fn=D+f'd6_{irr}_full_1e4.npz'
        if not os.path.exists(fn): print(irr,'list not available'); continue
        z=np.load(fn)['z']; X,Y=map(np.array,pub[f]); print(f"{irr}  C~    published  here (k<=2000)  N(2000) |  same fit on k<=4000, 7000, 10000")
        for ct in (1.1,1.2,1.3,1.4,1.5): C=ct*g0/2; print('   %.2f   %.4f     %.4f       %6d   |  %.4f  %.4f  %.4f'%(ct,np.interp(ct,X,Y),fit(z,C,2000),((z.imag>-C)&(z.real<=2000)).sum(),fit(z,C,4000),fit(z,C,7000),fit(z,C,10000)))
