"""A1 resonances of this work against those of Main et al. (arXiv:nlin/0209032, figure 1a, 0 < Re k < 50, d/R = 6, read from the vector file by digitize_main2002.py).
usage: cmp_main2002.py exact.npz semiclassical.npz Im_limit"""
import sys, json, numpy as np
from scipy.optimize import linear_sum_assignment
J=json.load(open('../data/main2002_A1_digitized.json')); C=float(sys.argv[3]); rx,ry=J['resolution']; print(f"one unit of the figure is {rx:.4f} in Re k and {ry:.5f} in Im k; range 0.3 < Re k < 49.9, Im k > -{C:g}")
for key,f in (('exact',sys.argv[1]),('cycle_expansion',sys.argv[2])):
    cut=lambda z,e:z[(z.imag>-C-e)&(z.real>0.3-e)&(z.real<49.9+e)]; P=np.array([complex(*a) for a in J[key]]); z=np.load(f)['z']; Q=cut(P,0); R=cut(z,0.02); D=np.abs(Q[:,None]-R[None]); i,j=linear_sum_assignment(np.sqrt(np.minimum(D,0.5))); e=R[j]-Q[i]; ok=np.abs(e)<0.05
    print(f"{key}: published {len(Q)}, with a partner here {ok.sum()}; differences: Re largest {abs(e.real[ok]).max():.4f}, Im median {np.median(abs(e.imag[ok])):.5f}, largest {abs(e.imag[ok]).max():.4f}; published without partner {np.round(Q[i][~ok],3).tolist()}")
    S=cut(z,0); T=cut(P,0.02); a=np.abs(S[:,None]-T[None]).min(1); print(f"   here {len(S)}, without a published partner: {np.round(S[a>0.05],3).tolist()}")
