import sys, os, pickle, numpy as np, sympy as sp
sys.dont_write_bytecode=True
sys.path.insert(0,'solution/code/fem')
import onehole_control as oc
here=os.path.dirname(os.path.abspath(__file__))
r,m=sp.symbols('r m',positive=True)
co=[[[sp.sympify(z) for z in c] for c in row] for row in pickle.load(open(os.path.join(here,'own_operator.pkl'),'rb'))]
rng=np.random.default_rng(6); worst=0; cnt=0; nz=0; nans=0
for mm in (1e-1,1e-2,1e-3,1e-5):
    ro=np.sort(np.roots([-1,0,1,-2*mm]).real); R=np.exp(rng.uniform(np.log(ro[1]),np.log(ro[2]),400))
    for i in range(4):
        for j in range(4):
            for k in range(3):
                a=np.broadcast_to(np.asarray(oc.co[i][j][k](R,mm),float),R.shape)
                b=np.broadcast_to(np.asarray(sp.lambdify((r,m),sp.expand(co[i][j][k]),'numpy')(R,mm),float),R.shape)   # expanded form: different rounding on purpose
                nans+=int(np.isnan(a).sum()+np.isnan(b).sum()); cnt+=1; nz+=int(np.max(np.abs(b))>0)
                e=np.max(np.abs(a-b)/np.maximum(np.abs(b),R**(k-2.))); worst=max(worst,float(e)) if e==e else float('inf')
print('coefficient functions compared:',cnt,' not identically zero:',nz,' NaNs:',nans,' largest relative difference:',worst)
R=np.array([0.01,0.1,0.5]); print('sample script  A in rr:',[np.asarray(oc.co[1][0][k](R,1e-3)) for k in range(3)]); print('sample own     A in rr:',[np.asarray(sp.lambdify((r,m),co[1][0][k],'numpy')(R,1e-3)) for k in range(3)])
# the cut-off and the tensor T used in the script: compare chi with own formula
t=np.linspace(0,3,3001); import own_singvals as os_; print('max |chi_script-chi_own| =',np.max(np.abs(oc.chi(t)-os_.chi(t))))
