from d1_ode import *
import numpy as np, pickle, time
from scipy.linalg import qr
def gapsF(F,pool):
    names=list(AR); jobs=[(F,a,w) for a in names for w in ('u','s')]
    res=pool.map(arc,jobs)
    return names,{a:(res[2*i][0],res[2*i+1][0]) for i,a in enumerate(names)}
if __name__=='__main__':
    t=time.time()
    with Pool(4) as pool:
        names,b0=gapsF(field({}),pool)
        e=mpfr(10)**(-25)
        J=np.zeros((9,15))
        for m in range(15):
            _,b=gapsF(field({m:e}),pool)
            for i,a in enumerate(names): J[i,m]=float(((b[a][0]-b[a][1])-(b0[a][0]-b0[a][1]))/e)
    Q,R,p=qr(J,pivoting=True)
    print("singular values",np.linalg.svd(J)[1]); print("pivots",p[:9],"cond",np.linalg.cond(J[:,p[:9]]))
    pickle.dump((names,J,p[:9]),open('d3_jac.pkl','wb')); print(time.time()-t)
