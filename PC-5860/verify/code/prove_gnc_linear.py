"""Symbolic PROOF (rational function field Q(w,x,s), w=sqrt z) of the near-horizon linearisation identity tested in check_gnc_linear.py:
 -2 B^{s+1} e^{2 i theta}(S11+i S12) = (p0 y')'-V_z y-D s(s+1) y  identically in w,x,s and in the jet of y.  (about 40 s)"""
import time
from sympy.polys.fields import field
from sympy import QQ
import check_gnc_linear as C
K,w,x,s=field('w,x,s',QQ); C.Fr=lambda a,b=1: a if hasattr(a,'field') else K(QQ(a,b))   # field elements pass through
if __name__=='__main__':
    t=time.time(); r=C.run(w,x,s); print('near-horizon linearisation (8.10): all %d coefficients vanish identically in Q(w,x,s):'%len(r[0]+r[1]),all(v==0 for v in r[0]+r[1]),'%.0fs'%(time.time()-t))
