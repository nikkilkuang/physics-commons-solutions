"""absolute gam^2 coefficients S_j(x_p) on a fine grid .10-.20 (cpt.py), for the pole subtraction in taboovv.py -> data/hpt/S_fine.json"""
import os
import sys,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/..')
from cpt import *
from concurrent.futures import ProcessPoolExecutor
def f(x): r=S_all(x); return dict(x=x,**{g:{k:float(c*r[k][0]+r[k][1]) for k in ('0','s','p','t','pl')} for g,c in (('row',1),('diag',-1))})
if __name__=='__main__':
    xs=[round(.1003+.004*i,4) for i in range(27)]
    with ProcessPoolExecutor(3) as ex: json.dump(list(ex.map(f,xs)),open(os.path.dirname(os.path.abspath(__file__))+'/../../data/hpt/S_fine.json','w'),indent=0)
