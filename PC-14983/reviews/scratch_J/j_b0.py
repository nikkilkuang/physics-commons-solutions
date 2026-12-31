import time
from j_model_b import *
setprec(160); t0=time.time(); M=ModelB(); print('v*+dR1+d^2R2 rebuilt from the text minus stored coefficients: max',M.devP,M.devQ,' monomials',sorted(M.stP),sorted(M.stQ))
print('15 monomials:',M.MX,M.MY,' degrees',[a+2*b-1 for a,b in M.MX]+[a+2*b-2 for a,b in M.MY])
M.field([arb(0)]*9); lam={v:float(-M.S[v]['mm']/M.S[v]['mp']) for v in M.S}; print('exponents at the stored point of T\':',{v:round(a,4) for v,a in lam.items()}); print('stored',{v:round(a,4) for v,a in M.D['exponents'].items()})
import math
a=math.log(lam['S1']*lam['S2']); print('ratio there %.4f'%((a+math.log(lam['M']))/-(a+math.log(lam["M'"]))))
for e in EDGE: print(e,'gap %.2e'%float(M.sepsec(e,'u')-M.sepsec(e,'s')),end='; ')
print('\ntime',round(time.time()-t0,1)); V=M.D['V']; import numpy as np; V=np.array(V); print('V orthonormal: max|V^T V-1| = %.1e, shape'%abs(V.T @ V-np.eye(9)).max(),V.shape)
be=[float(b) for b in M.D['beta']]; w=M.D['weights']; d=M.D['d']; print('weights ok:',w==[3-(a+2*b-1) for a,b in M.MX]+[3-(a+2*b-2) for a,b in M.MY]); al=[d**w_*b for w_,b in zip(w,be)]; print('alpha',[float('%.3g'%a) for a in al],' rho=%.3f'%sum(abs(a)**(1/w_) for a,w_ in zip(al,w)))
