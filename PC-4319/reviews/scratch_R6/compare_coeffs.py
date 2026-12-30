"""Compare the coefficient functions of onehole_control.py (imported, not read beyond the script itself) with the own derivation."""
import sys, os, pickle, numpy as np, sympy as sp
sys.dont_write_bytecode=True
sys.path.insert(0,'solution/code/fem')
import onehole_control as oc
here=os.path.dirname(os.path.abspath(__file__))
r,m=sp.symbols('r m',positive=True)
co=[[[sp.sympify(z) for z in c] for c in row] for row in pickle.load(open(os.path.join(here,'own_operator.pkl'),'rb'))]
rng=np.random.default_rng(6); worst=0
for mm in (1e-1,1e-2,1e-3,1e-5):
    ro=np.sort(np.roots([-1,0,1,-2*mm]).real); R=np.exp(rng.uniform(np.log(ro[1]),np.log(ro[2]),400))
    for i in range(4):
        for j in range(4):
            for k in range(3):
                a=np.broadcast_to(np.asarray(oc.co[i][j][k](R,mm),float),R.shape); b=np.broadcast_to(np.asarray(sp.lambdify((r,m),co[i][j][k],'numpy')(R,mm),float),R.shape)
                # scale: sum of absolute values of monomials would be fair; use max(|b|, r^-(2-k))
                e=np.max(np.abs(a-b)/np.maximum(np.abs(b),R**(k-2.))); worst=max(worst,e)
print('largest relative difference of the 48 coefficient functions:',worst)
