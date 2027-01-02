import sys, os, time
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from flint import arb
from lattice import short_vectors, saturated_planes, H_D5, H_D5s
import energy_arb as E
from anchors_check import value
for name, H in (('D5*', H_D5s()),('D5',H_D5())):
    for obj in ('E3','W'):
        ref = value(H, obj, 14, 5)
        for R, A in ((5, 2.5), (6, 2.8), (7, 3.0), (8, 3.2)):
            t = time.time(); v = value(H, obj, R, A)
            G=np.linalg.inv(H)
            nv=len(short_vectors(H,R))+len(short_vectors(G,R)); npl=len(saturated_planes(H,A))+len(saturated_planes(G,A))
            print(name, obj, R, A, float((ref - v).mid()), nv, npl, round(time.time()-t,2), flush=True)
