"""export a solution of b3.py as plain lists: seven complex functions on S^3 (left-invariant frame) = sum of real coefficient * mode(m,n,l).  usage: export.py in.npz out.npz"""
import sys
from at1 import *
D=np.load(sys.argv[1]); g=lambda k:int(D[k]); B=B3(g('n'),g('K'),g('j'),g('Sm'),float(D['a'])); z=D['z']; mo=modes_of(B); names=['Gam','g33','gp','A3','g3W','AW','gWW']; acc={f:{} for f in names}
def add(f,m,n,l,c): acc[f][(m,n,l)]=acc[f].get((m,n,l),0)+c
for (f,m,n,l),i in mo[0].items():
    c=z[i]
    if f in ('Gam','g33','gp','A3'): add(f,m,n,l,c/2); add(f,-m,-n,l,c/2)          # real part of the mode
    else: add(f,m,n,l,c)
for s in range(1,B.Sm+1):
    for (f,m,n,l),i in mo[s].items():
        c=z[i]
        if f in ('Gam','g33','gp','A3'): add(f,m,n,l,c); add(f,-m,-n,l,c)             # 2 Re
        elif f in ('g3W','AW','gWW'): add(f,m,n,l,c)
        else: add({'g3B':'g3W','AB':'AW','gBB':'gWW'}[f],-m,-n,l,c)                    # complex conjugate mode
out={'xi':float(D['xi']),'e':1.0}
for f in names: ks=sorted(acc[f]); out[f+'_mnl']=np.array(ks,dtype=np.int16); out[f+'_c']=np.array([acc[f][k] for k in ks])
np.savez_compressed(sys.argv[2],**out); print({f:len(acc[f]) for f in names})
