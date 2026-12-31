from d1_ode import *
from d3_jac import gapsF
import numpy as np, pickle, time, sys
import mpmath as mp
ETA=mpfr(sys.argv[1]); out=sys.argv[2]; TL=float(sys.argv[3]) if len(sys.argv)>3 else 50
names,J,piv=pickle.load(open('d3_jac.pkl','rb'))
A=np.linalg.inv(J[:,piv])
def E(q): return gmpy2.exp(-ETA/q)
x1,x2,y1,z1=E(l[0]),E(l[1]),E(2*l[1]),E(2*l[0])
def targets(F,sep,pool):
    # D maps by following orbits
    jobs=[(F,'S2J',sep['S2J'][1]-x1,'JI'),   # E below W^s(J) (side f_23)
          (F,'JI',sep['JI'][1]+x2,'IS1'),    # E above W^s(I) (side f_12)
          (F,'MI',sep['MI'][1]-y1,'IS2'),    # E2 below W^s(I)
          (F,'S1J',sep['S1J'][1]+z1,'JN')]   # E3 above W^s(J)
    r=pool.map(passage,jobs)
    D1=sep['JI'][0]-r[0]; D2=r[1]-sep['IS1'][0]; D3=sep['IS2'][0]-r[2]; D4=r[3]-sep['JN'][0]
    assert min(D1,D2,D3,D4)>0,(D1,D2,D3,D4)
    T={'S2J':-x1,'JI':x2+D1,'IS1':-D2,'S1M':mpfr(0),'MI':-y1,'IS2':D3,'S1J':z1,'JN':-D4,'NS2':mpfr(0)}
    return T,(D1,D2,D3,D4)
if __name__=='__main__':
    t0=time.time()
    try: mu=pickle.load(open(out,'rb'))
    except Exception: mu={int(m):mpfr(0) for m in piv}
    hist=[]
    with Pool(4) as pool:
        while time.time()-t0<TL:
            F=field(mu); nm,sep=gapsF(F,pool)
            T,D=targets(F,sep,pool)
            res=[(sep[a][0]-sep[a][1])-T[a] for a in names]
            err=max(abs(x) for x in res); hist.append(float(gmpy2.log10(err)) if err>0 else -99)
            pickle.dump(mu,open(out,'wb'))
            if err<mpfr(10)**(-52): break
            # Newton-like step with fixed inverse, high precision residual
            for i,m in enumerate(piv):
                mu[int(m)]-=sum([mpfr(float(A[i,k]))*res[k] for k in range(9)],mpfr(0))
    print("eta",ETA,"log10 residuals",["%.1f"%h for h in hist]); print("D:",["%.3e"%float(d) for d in D])
    print("mu",{MON[k]:float(v) for k,v in mu.items()}); print("time %.1f"%(time.time()-t0))
