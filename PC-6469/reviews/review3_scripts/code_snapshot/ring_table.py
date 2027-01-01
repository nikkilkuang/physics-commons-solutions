"""Fat singly spinning rings: join the stored paths Lxx and Cxx (same kappa, Omega -> 1), integrate the first law and compare with S*.
usage: ring_table.py [step]     prints every step-th point; writes solution/data/ring_table.json"""
import sys,json,os
from phi_net import *
KAP={'09':.9,'11':1.1,'13':1.3,'15':1.5,'17':1.7,'19':1.9,'21':2.1,'23':2.3,'26':2.6,'30':3.,'36':3.6,'45':4.5}
def good(r,kmax=3e-4,xmax=2.): return r['kerr']<kmax and r['xi2']<xmax
def joined(k,extra='C'):
    L=load('L'+k)
    for e in extra:
        fn=os.path.join(data,e+k+'.jsonl')
        if os.path.exists(fn):
            C=load(e+k); i=[j for j,r in enumerate(L) if abs(r['O1']-C[0]['O1'])<1e-9 and abs(r['kap']-C[0]['kap'])<1e-9]
            if i: L=L[:i[-1]]+C
    out=[]
    for r in L:                      # stop at the first unreliable point
        if len(out)>3 and not good(r): break
        out.append(r)
    return out
if __name__=='__main__':
    st=int(sys.argv[1]) if len(sys.argv)>1 else 3; res={}
    for k in KAP:
        if k in ('09','11','13'): continue
        L=joined(k); R=rows(L,integrate(L,seed(L))); res[k]=R; print('kappa',KAP[k],len(R),'points'); show(R[::-st][::-1])
    json.dump(res,open(os.path.join(data,'ring_table.json'),'w'))
