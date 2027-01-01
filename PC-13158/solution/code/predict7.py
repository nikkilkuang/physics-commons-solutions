"""Predictions of the reference fit (at7.fit, all sizes available: N<=22, L<=24, odd N<=19) for the diagonal cylinders with N=21 sites, stored before any of these spectra was computed.
Predicted numbers: ln|q|/N of the three partner levels at the fitted T_c.  For comparison: polynomial of degree 5 in 1/N through N=9...19 (no theory).
usage: predict7.py <file> nproc [xi,...]        (comparison with the data: blind7.py)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,time,at7
from at7 import *
from record7 import from_result
from multiprocessing import Pool
M=21; XI=(.02,.05,.1,.15,.2,.3,.4,.6,.8,1.0,1.4,1.8,2.2,2.6,3.0,3.2,3.4,3.5)
def yval(d,k,T): return (d[k]+d['d'+k]*(T-d['T']))/d['N']
def one(xi):
    assert (xi,M) not in ODDDATA,'the spectrum exists already'
    D=load_diag(); R=load_row(); r=json.load(open(os.path.join(DATA,f'record7/xi_{xi:g}.json')))['ref']; S=dict(START); S[xi]=from_result(r); a,b=ODDDATA[xi,M-4],ODDDATA[xi,M-2]; d=dict(N=M,xi=xi,T=b['T'])
    for k in ('pb','tb','plb'):      # placeholder with weight 1e-12:  f+e/N^2 through N=17, 19
        for k_ in (k,'d'+k): e=(b[k_]/b['N']-a[k_]/a['N'])/(b['N']**-2-a['N']**-2); d[k_]=M*(b[k_]/b['N']+e*(M**-2-b['N']**-2))
    ODDDATA[xi,M]=d; q=fit(D,R,xi,start=S,nit=60,ghost=lambda g,n:(g,n)==('odd',M)); T=q['Tc']; K=M*M/np.pi; rows=[]
    for (g,n,k),rs,er in q['ghost']:
        ns=[m for (x,m) in sorted(ODDDATA) if x==xi and 9<=m<M]; p=float(np.polyval(np.polyfit([M/m-1 for m in ns],[yval(ODDDATA[xi,m],k,T) for m in ns],len(ns)-1),0.)); rows.append((k,yval(d,k,T)+rs/K,er/K,p))      # the data enter as -K*(y-ref)
    return dict(xi=xi,Tc=T,conv=q['conv'],chi=(q['chi'],q['n']),odd=[m for (x,m) in sorted(ODDDATA) if x==xi and m<M],Lmax=max(sizes(R,xi)),rows=rows)
if __name__=='__main__':
    xs=[float(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else XI
    with Pool(int(sys.argv[2])) as P: o=dict(time=None,pred=list(P.imap(one,xs)))
    o['time']=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()); json.dump(o,open(sys.argv[1],'w'),indent=0)
    for p in o['pred']: print(p['xi'],'conv',p['conv'],'chi2 %.1f/%d'%tuple(p['chi']),'N',p['odd'][-1],'L',p['Lmax'],' '.join(f'{k}={a:.10f}({e*1e10:.0f}; poly {(b-a)*1e10:+.0f})' for k,a,e,b in p['rows']))
