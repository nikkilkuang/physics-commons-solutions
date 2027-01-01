"""repeats checks4.py checks for single fugacities and merges the results into check_<name>.json/.txt.  usage: rerun_xi.py xi[,xi] name[,name..] nproc"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import checks4,json
from atdata import DATA
from multiprocessing import Pool
def job(a): return a,json.loads(json.dumps(getattr(checks4,a[0])(a[1])))
if __name__=='__main__':
    X=[float(a) for a in sys.argv[1].split(',')]; J=[(n,x) for n in sys.argv[2].split(',') for x in X]; O={}
    with Pool(int(sys.argv[3])) as P:
        for (n,x),r in P.imap_unordered(job,J): O[n,x]=r; print(n,x,'done',flush=True)
    for n in sorted({n for n,_ in O}):
        p=os.path.join(DATA,f'record4/check_{n}'); M=json.load(open(p+'.json')); M=[O.get((n,r['xi']),r) for r in M]; json.dump(M,open(p+'.json','w')); open(p+'.txt','w').write('\n'.join(r['text'] for r in M)+'\n')
