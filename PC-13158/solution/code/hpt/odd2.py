"""Second-order coefficients of the Z2-odd partner of the polarization, (|1>-|-1>)/sqrt2 (twisted sector of the diagonal geometry with an odd number of sites): the channel that turns |1> into |-1>
 (two operators O or (1,2) of equal charge) enters with the opposite sign.  Same routines as cpt.py, crossb.py, cross12.py.   usage: odd2.py nproc -> data/hpt/odd2.json
 output per x: S = {row,diag}: S_j-S_0 of the partner;  Soff: the off-diagonal part (row,diag);  QT,QW: (same,opp) coefficients of gam^2 bT, gam^2 bW;  S12: (same,opp)"""
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path[0]=os.path.join(HERE,'..'); sys.path.insert(1,HERE)
for _k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(_k,'1')
import json, inspect, mpmath as mp
import cpt, crossb, cross12
DATA=os.environ.get('ATDATA',os.path.dirname(os.path.abspath(__file__))+'/../../data')
def soff(x):
    """off-diagonal part of the second-order sum of O for the polarization: (ab,mm), row=ab+mm, diagonal=-ab+mm"""
    x=mp.mpf(x); q=mp.sqrt(x); a,b,m,m1=cpt.untw(x,q,-1,-1); E0=2*(-q*q+x/2); ab=[2*a[n]*b[n] for n in range(len(a))]; mm=[2*m[n]*m1[n] for n in range(len(a))]
    return tuple(float(cpt.regsum(t,E0,2,-2*x+1,0)/2) for t in (ab,mm))
s_=inspect.getsource(crossb.second); a_="chans=[(a,-a,1),(-a,a,1)]+([(-a,-a,1)] if (desc and lev=='p') else [])"; assert a_ in s_
ns=dict(crossb.__dict__); exec(s_.replace(a_,"chans=[(-a,-a,1)]").replace('def second(','def second_off('),ns); second_off=ns['second_off']
def job(a):
    k,x=a
    if k=='S': return a,soff(x)
    if k=='T': return a,second_off('p','O',x,crossb.TT)
    if k=='W': return a,second_off('p','O',x,crossb.W4)
    if k=='0': return a,second_off('p','O',x)      # check of S
    if k=='12':      # (1,2) operator: the opposite-spin part is off-diagonal only
        q=x**.5; o=(0,0); p,pb=crossb.charges('p',q); s=mp.mpf(0)
        for sg in (1,-1): s+=cross12.untwc(p,pb,-q+sg/q,-q-sg/q,-q-sg/q,-q+sg/q,o,o,x)/2
        return a,float(s)
if __name__=='__main__':
    from multiprocessing import Pool
    X={'S':[r['x'] for r in json.load(open(os.path.join(DATA,'cpt_table.json')))],'O':[r['x'] for r in json.load(open(os.path.join(DATA,'hpt/crossb.json')))['O']],'12':[r['x'] for r in json.load(open(os.path.join(DATA,'hpt/cross12.json')))]}
    J=[('S',x) for x in X['S']]+[(k,x) for x in X['O'] for k in 'TW0']+[('12',x) for x in X['12']]; R={}
    with Pool(int(sys.argv[1])) as P:
        for (k,x),v in P.imap_unordered(job,J,chunksize=1): R.setdefault(k,{})[x]=v
    json.dump({k:[dict(x=x,off=R[k][x]) for x in sorted(R[k])] for k in R},open(os.path.join(DATA,'hpt/odd2.json'),'w'),indent=0); print('done')
