"""tabulate S_j-S_0 (row, diagonal), S_0 and u on a grid of x_p; saved for the fits"""
import os
import sys,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cpt import *
from concurrent.futures import ProcessPoolExecutor
def f(x):
    r=S_all(x); g=lambda k,c: float(c*r[k][0]+r[k][1]); return dict(x=x,u=float(r['u']),row={k:g(k,1)-(g('0',1) if k!='0' else 0) for k in ('0','s','p','t','pl')},diag={k:g(k,-1)-(g('0',-1) if k!='0' else 0) for k in ('0','s','p','t','pl')})
if __name__=='__main__':
    xs=[round(0.1207+0.01*i,4) for i in range(38)]
    with ProcessPoolExecutor(10) as ex: R=list(ex.map(f,xs))
    json.dump(R,open(os.path.dirname(os.path.abspath(__file__))+'/../data/cpt_table.json','w'),indent=0)
    for r in R[::4]: print(r['x'],'u %.5f'%r['u'],'row',{k:round(v,5) for k,v in r['row'].items()},'diag',{k:round(v,5) for k,v in r['diag'].items()})
