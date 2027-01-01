"""Second set of predictions for the rows L=24, with version 6 of the theory (coefficients of x_sigma computed; terms l^-8, l^-10; length scale l0 of the l^-n terms proportional to sqrt|bT|), written after the comparison of
version 5 with L=24 at xi=3.4 and 3.2 (c failed by 4 errors) and before any other L=24 spectrum was looked at.  usage: predict6.py <file> xi,xi,... nproc    (comparison: predict5.py compare <file>)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,time,at5
from at5 import *
from record5 import from_result
from predict5 import dummy,value,poly
from multiprocessing import Pool
def one(xi):
    for g in ('row','diag'): SIG.pop(('R',g),None)      # gam^2 g^2 of sigma: table not complete at this time
    if xi<2:
        for g in ('row','diag'): SIG.pop(('E4',g),None)      # gam^4 of sigma: table ends at x_p=.17
    D=load_diag(); R=load_row(); assert (xi,24) not in R
    r=json.load(open(os.path.join(DATA,f'record5/xi_{xi:g}.json')))['ref']; S=dict(START); S[xi]=from_result(r); dummy(R,xi,24,'L','lnL0')
    q=fit(D,R,xi,start=S,ghost=lambda g,n:(g,n)==('row',24),nit=60); T=q['Tc']; f0=float(fval(D,xi,D[(xi,min(n for n in sizes(D,xi) if n*R2>=14))],'diag',T)[0])
    return dict(xi=xi,Tc=T,f0=f0,conv=q['conv'],l0=L0(xi),rows=[(*t,value(D,R,xi,*t,T,f0)-rs,er,poly(D,R,xi,*t,T,f0)) for t,rs,er in q['ghost']])
if __name__=='__main__':
    XI=[float(x) for x in sys.argv[2].split(',')]
    with Pool(int(sys.argv[3])) as P: out=dict(time=None,pred=list(P.imap(one,XI)))
    out['time']=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()); json.dump(out,open(sys.argv[1],'w'),indent=0)
    for p in out['pred']: print(p['xi'],'l0 %.2f'%p['l0'],'conv',p['conv'],' '.join(f'{k}={a:.7f}({e*1e7:.0f})' for g,n,k,a,e,_ in p['rows']))
