import sys
sys.argv=['x','7']
from e1_general import *
from scipy.special import beta
np.set_printoptions(precision=6,suppress=True)
J=np.column_stack([(Delta(1e-4*np.eye(3)[k],0.0)-Delta(-1e-4*np.eye(3)[k],0.0))/2e-4 for k in range(3)])
k=[-4**(L/l[i])*beta(L/l[i],L/l[i])/Pl.polyval(c[i],Gc) for i in range(3)]
print(J); print("formula",np.array(k)); print("Delta(0,0)",Delta(np.zeros(3),0.0))
