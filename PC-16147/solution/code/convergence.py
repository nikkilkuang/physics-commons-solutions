"""Convergence audit of the semiclassical spectra: production parameters vs larger memory / degree / finer windows, at the upper end of
each parameter regime (worst case).  convergence.py d irr k m,q,n(prod) m,q,n(better) [width] [C]"""
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import sys, numpy as np, time
from semiop import SemiOp
from zeros import window, window_block
from cmp_lists import match
d=float(sys.argv[1]); irr=sys.argv[2]; k=float(sys.argv[3]); p=[tuple(int(x) for x in s.split(',')) for s in sys.argv[4:6]]; W=float(sys.argv[6]) if len(sys.argv)>6 else 1.5
C=float(sys.argv[7]) if len(sys.argv)>7 else {6:0.7,8:0.56,10:0.47}[int(d)]; Z=[]; T=[]
for q,h in ((p[0],0.75 if W>=1.5 else W/2),(p[1],W/2/np.ceil(W/0.5-1e-9))):
    S=SemiOp(d,*q); t=time.time(); n=int(round(W/(2*h))); Z.append(np.sort_complex(np.concatenate([window_block(S,irr,k+(2*i+1)*h-0.5j*C,h,C) for i in range(n)]))); T.append(time.time()-t)
a,b=Z; i,j,D=match(a,b,0.05); g={6:0.849742,8:0.682295,10:0.576185}[int(d)]
cnt=' '.join(f"C={c*g/2:.3f}:{(a.imag>-c*g/2).sum()}/{(b.imag>-c*g/2).sum()}" for c in (1.0,1.1,1.2,1.4,1.6)+((1.8,2.0,2.2) if C>1.65*g/2 else ()))
print(f"d={d:g} {irr} k={k:g} width {W:g}: prod {p[0]} {len(a)} zeros ({T[0]:.0f}s), better {p[1]} {len(b)} zeros ({T[1]:.0f}s); matched {len(D)}, |dk| median {np.median(D):.1e} max {D.max():.1e}; counts prod/better {cnt}",flush=True)
for name,x,u in (('first',a,i),('second',b,j)):          # zeros without a partner, with their distance from the nearer side of the window
    for z in np.delete(x,u): print(f"only in the {name} list: {z.real:.4f}{z.imag:+.4f}i, {min(z.real-k,k+W-z.real):.4f} from the side of the window, {C+z.imag:.4f} from its lower edge",flush=True)
