import sys,os; sys.path.insert(0,'scratch/r7/run/solution/code'); os.chdir('scratch/r7/run/solution/code')
import numpy as np, warnings; warnings.filterwarnings('ignore')
import check_lines as cl, tables6 as t6
from numpy.polynomial import Polynomial as Po
R,_=t6.ring_rows(); o=cl.lines([r for t in R for r in R[t]]); qx,qw=np.polynomial.legendre.leggauss(30)
def test(O1,a,b,k,nodes,mode):
    x=np.log(k); N=[v for v in nodes if (O1,v) in o and o[(O1,v)][0]-1e-9<=x<=o[(O1,v)][1]+1e-9]
    g=lambda v,n:float(np.exp(o[(O1,v)][2][n](x))); X=np.array([v*v for v in N]); Y=np.array([g(v,'J2')/v for v in N])
    if mode=='lin': p=Po.fit(X,Y,len(N)-1); f=lambda t:p(t)
    elif mode=='log': p=Po.fit(X,np.log(Y),len(N)-1); f=lambda t:np.exp(p(t))
    else: p=Po.fit(X,1/Y,len(N)-1); f=lambda t:1/p(t)
    t=a*a+(b*b-a*a)*(qx+1)/2; I=-(b*b-a*a)/2*np.sum(qw*f(t)/2); P=g(a,'Phi'); return (g(b,'Phi')-P-I)/P,N
for O1,a,b,k in ((1.05,.7,1.,.518),(1.05,.7,1.,.6),(1.1,1.,1.2,.388),(1.1,.7,1.,.532),(1.03,.7,1.,.699),(1.05,1.1,1.2,.32)):
    for nodes in ((.4,.7,1.,1.1,1.2,1.25,1.3,1.5,1.6),(.4,.7,1.,1.2),(.7,1.,1.1,1.2)):
        d=[test(O1,a,b,k,nodes,m) for m in ('lin','log','inv')]; print((O1,a,b,k),'nodes',d[0][1],'defect with J2/O2, log, 1/: '+', '.join('%+.1e'%q[0] for q in d))
