"""data file (data.npz): polynomials Y, z (degree n) and the weight s (degree ns) ; usage mkdata.py in.npz ns out.npz"""
import sys
from lin3 import *
D=Data.load(sys.argv[1]); ns=int(sys.argv[2]); S1,f,mx,_=weights(D,Grid(2*D.n+20),ns,1.0005); d={'%s%d'%(nm,i):v for nm in 'Yz' for i,v in enumerate(getattr(D,nm).v)}; np.savez(sys.argv[3],n=D.n,ns=ns,s0=S1.v[0],**d); print('degree',D.n,'scale',f,'largest s*min eig Y',mx)
