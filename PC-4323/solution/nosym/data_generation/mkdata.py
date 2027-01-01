"""data file of the proof: polynomials Y, z, A (degree n) and the weight s (degree 16) ; usage mkdata.py in.npz out.npz"""
import sys
from lin3 import *
D=Data.load(sys.argv[1]); S1,f,mx,_=weights(D,Grid(2*D.n+20),16,1.0005); d={'%s%d'%(nm,i):v for nm in 'YzA' for i,v in enumerate(getattr(D,nm).v)}; np.savez(sys.argv[2],n=D.n,ns=16,s0=S1.v[0],**d); print('degree',D.n,'scale',f)
