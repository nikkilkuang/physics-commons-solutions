"""Do the positions of the steps (absolute_count.py) measure the dimension? From one level to the next the steps grow by exp(lambda), lambda = mean logarithm of the contraction per reflection with all words of a level weighted equally
(minus the derivative of the pressure at s = 0). The dimension is the zero of the pressure. The pressure is convex, so ln 3/lambda is not larger than the zero; the program computes the difference, and the variance of the logarithm per reflection
(minus its square root times sqrt(m) = spread of the steps of single words, in ln K). Three measures of the size of a cell: its larger diameter, the square root of its area, its smaller diameter.
Pressure per reflection from blocks of 6 and 5 reflections (dimension_bounds.py, memory 2, degree 3).     usage: mean_contraction.py d"""
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import sys, numpy as np
from scipy.optimize import brentq
from dimension_bounds import Blocks
from semiop import cheb
d=float(sys.argv[1]); c=Blocks(d,2,3,16); P=c.paths(6); S=c.S; Nw=len(S.W)
B=[[(w,w0,cheb(xi,S.n,S.idx),np.linalg.svd(M,compute_uv=False)) for w,xi,M,w0 in p] for p in P[4:]]           # blocks of 5 and 6
def logL(blk,f,s):
    A=np.zeros((Nw,S.Np,Nw,S.Np))
    for w,w0,T,sv in blk: A[w0,:,w,:]+=S.Pp@(f(sv)[:,None]**s*T)
    ev=np.linalg.eigvals(A.reshape(Nw*S.Np,-1)); return np.log(ev[np.argmax(abs(ev))].real)
print(f"d/R = {d:g}\n| size of a cell | pressure at 0 (ln 3 = {np.log(3):.6f}) | zero of the pressure | mean log contraction lambda | ln 3/lambda | zero minus ln 3/lambda | variance of the log per reflection |\n|"+'---|'*7)
for name,f in (('larger diameter',lambda v:v[:,0]),('square root of the area',lambda v:np.sqrt(v[:,0]*v[:,1])),('smaller diameter',lambda v:v[:,1])):
    p=lambda s:logL(B[1],f,s)-logL(B[0],f,s); h=0.02; p0,q,r=p(0.),p(h),p(-h); lam=(r-q)/(2*h); z=brentq(p,0.2,0.8,xtol=1e-10)
    print(f"| {name} | {p0:.6f} | {z:.6f} | {lam:.6f} | {np.log(3)/lam:.6f} | {z-np.log(3)/lam:.6f} | {(q-2*p0+r)/h**2:.6f} |",flush=True)
