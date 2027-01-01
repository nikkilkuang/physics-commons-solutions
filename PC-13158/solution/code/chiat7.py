"""chi2 of the reference fit and of variations with wider or narrower priors: four deviations free, and (A)-(D) imposed.  Question: how much of the rise of chi2 caused by imposing (A)-(D) is due to the assumed widths of the omitted terms?
The fits start from the results in data/record7/xi_*.json.  -> data/record7/check_chiat.json, .txt      usage: chiat7.py nproc [add]      (add: keep the fits that are already in check_chiat.json)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json
from multiprocessing import Pool
from at7 import *
import record7
from record7 import fitx,from_result
V={'ref':{},'s1':dict(s=1.),'l0 x 1.25':dict(l0f=1.25),'kG4':dict(kG=4.),'lmin14':dict(lmin=14.),'lmin17':dict(lmin=17.),'s.1':dict(s=.1),'sd1e-6':dict(sd=1e-6),'orders g^7-g^10':dict(gmax=10),'s.1 kG1':dict(s=.1,kG=1.)}      # g^7-g^10: KT side only; the last one: the choice with the highest evidence, no stored fit
from atdata import XIALL as XIS
def rec(xi): return json.load(open(os.path.join(DATA,f'record7/xi_{xi:g}.json')))
def job(a):
    """both fits are started from the reference result and from the stored fit with imposed relations, the free fit also from the result of the constrained one (there can be two minima with almost the same evidence, e.g. at xi=.02);  of the converged fits the one with the lowest chi2 is taken, so that the rise cannot be negative"""
    xi,n=a; r=rec(xi); S=[from_result(r['ref']),from_result(r['AT imposed'])]; low=lambda L:min(L,key=lambda t:(not t['conv'],t['chi']))
    q=low([fitx(xi,dict(V[n],fix=('s','t','pl','c')),s) for s in S]); f=low([fitx(xi,V[n],s) for s in S+[from_result(q)]]+([r[n]] if n in r else []))
    big=sorted(((k,v) for k,v in q['pull'].items() if abs(v)>1.),key=lambda t:-abs(t[1]))[:4] if isinstance(q.get('pull'),dict) else []
    return xi,n,f['chi'],f['conv'],q['chi'],q['conv'],q['n'] if 'n' in q else None,q['ev']-f['ev'],big
if __name__=='__main__':
    A=[(xi,n) for xi in XIS for n in V if not record7.kskip(xi,n)]; old={(o[0],o[1]):o for o in json.load(open(os.path.join(DATA,'record7/check_chiat.json')))} if 'add' in sys.argv else {}
    with Pool(int(sys.argv[1]) if len(sys.argv)>1 else 4) as P: new=P.map(job,[a for a in A if a not in old],chunksize=1)
    old.update({(o[0],o[1]):o for o in new}); O=[old[a] for a in A]
    json.dump(O,open(os.path.join(DATA,'record7/check_chiat.json'),'w'))
    with open(os.path.join(DATA,'record7/check_chiat.txt'),'w') as f:
        for xi in XIS:
            t=f'xi={xi:<4} chi2 free -> (A)-(D) imposed: '+'; '.join(f"{n}: {o[2]:.1f}{'' if o[3] else '*'} -> {o[4]:.1f}{'' if o[5] else '*'}" for n in V for o in O if o[0]==xi and o[1]==n); print(t); f.write(t+'\n')
