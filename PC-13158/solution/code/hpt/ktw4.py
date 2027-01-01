"""Table of the third- and fourth-order coefficients of x_sigma (twisted sector; ktw.py, for four operators with the quadrature kjs2.py): energy of the twist-field level itself, not relative to the ground state.
 OOV: gam^2 g,  OOO: gam^3 in the half splitting of the two components (row geometry),  OOOO: gam^4,  OOVV: gam^2 g^2,  OOOV: gam^3 g in the splitting,  OVV: gam g^2 in the splitting
 usage: ktw4.py ops[,ops..] x[,x..] nproc ["dict(K=..,TH=..,NG=..)" [output file]]    -> data/hpt/kjs/SIG.jsonl"""
import sys,os,time,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
for _k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'): os.environ[_k]='1'
import kjs,kjs2,ktw
from multiprocessing import Pool
kjs2.Q.update(dict(K=26,TH=.4,NG=8,NMAX=3e5)); kjs2.Q.update(eval(sys.argv[4]) if len(sys.argv)>4 else {}); kjs.PMAX=8
# relative deformations of the charges: only where disjoint clusters or a cluster of four have exponent zero (O,O,O,O and O,O,V,V)
CASE={'OOV':((1.,1.),None),'OOO':((1.,1.),None),'OVV':((1.,.55),None),'OOOO':((1.,1.,1.),(.6,.6,.6,-.7)),'OOVV':((1.,1.,.55),(.4,.4,.7,-.5)),'OOOV':((1.,1.,1.),None)}
if __name__=='__main__':
    with Pool(int(sys.argv[3])) as P:
        for x in map(float,sys.argv[2].split(',')):
            for ops in sys.argv[1].split(','):
                t0=time.time(); d,eta=CASE[ops]; v,p=ktw.coef(x,ops,d,eta=eta,pool=P); r=dict(x=x,ops=ops,lev='s',Q={k:kjs2.Q[k] for k in ('K','TH','NG')},E={k:t.real for k,t in v.items()},imag={k:float('%.1e'%abs(t.imag)) for k,t in v.items()},poles={k:[float('%.1e'%u) for u in q] for k,q in p.items()},sec=round(time.time()-t0,1)); print(json.dumps(r),flush=True); open(sys.argv[5] if len(sys.argv)>5 else os.path.dirname(os.path.abspath(__file__))+'/../../data/hpt/kjs/SIG.jsonl','a').write(json.dumps(r)+'\n')
