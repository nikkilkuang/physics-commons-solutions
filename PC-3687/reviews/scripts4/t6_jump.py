# numbering f_0,f_1,... on both sides of the arc through z in Z (6.3(v))
import sys; sys.path.insert(0,'reviews/scripts4')
from t6_pf import *
import cmath
for z in (0.878984+0.671231j, 0.293907+1.360126j):
    tau=z+0.5; rz=abs(tau); pz=cmath.phase(tau)
    for phi,lab in ((pz-0.12,'below z on the arc'),(pz+0.3,'beyond z on the arc'),(2.9,'near the half line')):
        lists=[]
        for r in (rz-2e-3,rz+2e-3):
            z0=realzeros(-0.5+r,7); lists.append([complex(follow_arc(x,r,phi)) for x in z0])
        A,B=lists
        perm=[min(range(8),key=lambda j:abs(A[i]-B[j])) for i in range(8)]
        print('z=%s phi=%.3f (%s): label map r_z-0 -> r_z+0:'%(z,phi,lab),perm,' max matching distance %.1e'%max(min(abs(a-b) for b in B) for a in A))
