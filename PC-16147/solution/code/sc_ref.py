"""Reference semiclassical poles in a stretch at high k for the comparison with exact poles: more memory and higher degree than in production, windows of width 0.5, strips
Im k > -0.7 (d/R = 6), -0.56 (8), -0.47 (10).
usage: sc_ref.py sector k0 k1 [m,q,n [d [folder]]]      writes scref_d<d>_<sector>_<k0>.npz to ../data or to the folder"""
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import sys, numpy as np
from semiop import SemiOp
from zeros import window_block
irr=sys.argv[1]; k0=float(sys.argv[2]); k1=float(sys.argv[3]); q=tuple(int(x) for x in sys.argv[4].split(',')) if len(sys.argv)>4 else (4,1,6); d=int(sys.argv[5]) if len(sys.argv)>5 else 6; C={6:0.7,8:0.56,10:0.47}[d]; S=SemiOp(float(d),*q); n=int(round((k1-k0)/0.5))
z=np.sort_complex(np.concatenate([window_block(S,irr,k0+0.25+0.5*i-0.5j*C,0.25,C) for i in range(n)])); np.savez(os.path.join(sys.argv[6] if len(sys.argv)>6 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data'),f'scref_d{d}_{irr}_{k0:g}.npz'),z=z); print(d,irr,k0,k1,q,len(z),'zeros')
