"""Direction of the truncation error: the zeros of an operator with smaller parameters are followed to the zeros of a better one, and the
mean and the median of the differences (better minus production) are printed.  Counting is not the point here, so only matched zeros enter.
    python3 shift_sign.py d irr k m,q,n(production) m,q,n(better) [width of the window]"""
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import sys, numpy as np
from semiop import SemiOp
from zeros import window_block
from cmp_lists import match
d=float(sys.argv[1]); irr=sys.argv[2]; k=float(sys.argv[3]); p,b=[tuple(int(x) for x in s.split(',')) for s in sys.argv[4:6]]; W=float(sys.argv[6]) if len(sys.argv)>6 else 0.3
C={6:0.7,8:0.56,10:0.47}[int(d)]; h=W/2; za,zb=[np.sort_complex(window_block(SemiOp(d,*q),irr,k+h-0.5j*C,h,C)) for q in (p,b)]
i,j,D=match(za,zb,0.02); x=zb[j]-za[i]; n=len(x)
print(f"d/R={d:g} {irr} k={k:g}, width {W:g}: {p} {len(za)} zeros, {b} {len(zb)} zeros, {n} matched; better minus production: Im k mean {x.imag.mean():+.1e}, median {np.median(x.imag):+.1e}, "
      f"range {x.imag.min():+.1e} to {x.imag.max():+.1e}, negative for {(x.imag<0).sum()} of {n}; Re k mean {x.real.mean():+.1e}, median {np.median(x.real):+.1e}, range {x.real.min():+.1e} to {x.real.max():+.1e}; |dk| median {np.median(abs(x)):.1e}, max {abs(x).max():.1e}")
