"""R3: unequal-tip branch at M=4.  Start: blend of two symmetric two-tip states of different depth (deeper at T1), rows: phi(T1)-phi(T2)=d, K free.
usage: dd_asym.py A.pkl B.pkl d OUT tmax [lev]   (A deeper than B)"""
import os; os.environ.setdefault('OMP_NUM_THREADS','1')
import sys, time, pickle
_a=sys.argv; sys.argv=['x']
from dd_K import *
from dd_unequal import solve2
sys.argv=_a
def blend(ea,eb):
    def ev(S,C):
        a,b=ea(S,C),eb(S,C); t=np.tanh(S); p,p1,p2=(1+t)/2,(1-t*t)/2,-t*(1-t*t); d=a-b; o=b+p*d          # ev=b+p(a-b)
        o[:,1]+=p1*d[:,0]; o[:,3]+=2*p1*d[:,1]+p2*d[:,0]; o[:,4]+=p1*d[:,2]; return o
    return ev
if __name__=='__main__':
    A,B=[pickle.load(open(f,'rb')) for f in sys.argv[1:3]]; DA,DB=DD(**A['spec']),DD(**B['spec']); ea,eb=(lambda S,C:DA.at(A['c'],S,C)),(lambda S,C:DB.at(B['c'],S,C)); d=float(sys.argv[3]); lev=int(sys.argv[6]) if len(sys.argv)>6 else 0
    s=d/(B['phi']-A['phi']); mid=lambda S,C:0.5*(ea(S,C)+eb(S,C)); e1=lambda S,C:mid(S,C)+0.5*s*(ea(S,C)-eb(S,C)); e2=lambda S,C:mid(S,C)-0.5*s*(ea(S,C)-eb(S,C)); ph=(A['phi']+B['phi'])/2; pts=[]
    for f in (1.0,1.6):
        ev=blend(e1,e2) if not pts else (lambda a,b:(lambda S,C:b(S,C)+0.6*(b(S,C)-mid(S,C))))(None,pts[-1][1])
        D,c,_,h,ok=solve2((A['K']+B['K'])/2 if not pts else pts[-1][0]['K'],ev,lambda D,p,q:[p-q],[-d*f],ph,ph,lev,maxit=14); q=describe(D,c,4.); q['K']=D.K; print('start d=%.3f'%(d*f),ok,'res %.1e'%h[-1],'K %.6f T1 %.4f T2 %.4f O %.4f Z2E %.1e'%(D.K,q['T1'],q['T2'],q['O'],q['Z2E']),flush=True); pts.append((q,(lambda D,c:(lambda S,C:D.at(c,S,C)))(D,c)))
    follow(pts[-1][0]['K'],pts[-1][1],pts[-1][0],'T1',-1,0.06,float(sys.argv[5]),sys.argv[4],lev,pts=pts)
