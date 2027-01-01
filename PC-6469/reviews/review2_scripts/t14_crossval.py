"""T14: cross-validation of the ring data used in t9 against the published M=10 rings of 1412.5680 (digitised values of table 1.5): interpolate ln S in (ln E, ln(1-J/E))"""
import numpy as np, io, contextlib
from scipy.interpolate import griddata
with contextlib.redirect_stdout(io.StringIO()):
    import t9_micro as t
r=t.rows; x=np.column_stack([np.log(r[:,4]),np.log(1-r[:,5]/r[:,4])]); S=r[:,6]*0
# S = (S/S*) * S*   -> recompute S* at the data points
S=np.array([q[7]*t.sstar(q[4]-q[5],q[5],0.)[0] for q in r]); k=r[:,2]>=1.0
for J,A in ((7.9054,8.167),(7.7541,10.247),(7.6116,12.801),(7.4984,15.227),(7.4181,17.247)):
    p=np.array([[np.log(10.),np.log(1-J/10)]]); v=[float(np.exp(griddata(x[k],np.log(S[k]),p,method=m)[0])) for m in ('linear','cubic')]
    print('J=%.4f published S=%.4f  data (linear, cubic) %.4f %.4f  ratio data/published %.3f %.3f'%(J,A/4,v[0],v[1],v[0]*4/A,v[1]*4/A))
