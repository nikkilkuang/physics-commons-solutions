"""Independent cross-check of the number 1,165 (types that are not self-adhesive, arXiv:2402.14053): for every orbit look for a linear inequality
that follows from ONE copy of N\\D over D (|D|=2 or 3) and is violated by the representative.  Every success is an exact integer certificate
(copyproof.package checks the identity in integers); failures are only the floating-point statement "LP infeasible".
usage: python3 one_copy.py [processes]     (not used in the proof)"""
import json,os,sys,time
from itertools import combinations
from multiprocessing import Pool
from copyproof import exclude
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'..','enum'))
from shannon import CARDLEX
DS=[D for r in (3,2) for D in combinations(range(1,6),r)]
def job(o):
    h=[0]*32
    for m,x in zip(CARDLEX,o['h']): h[m]=x
    for D in DS:
        r=exclude(h,[{'A':[x for x in range(1,6) if x not in D],'D':list(D),'k':1}])
        if r is not None:
            c,cert,val=r; assert val<0 and val==sum(v*h[S] for S,v in c.items()); return o['id'],D
    return o['id'],None
if __name__=='__main__':
    orb=json.load(open(os.path.join(H,'../enum/orbits.json'))); st={e['id']:e['status'] for e in json.load(open(os.path.join(H,'../data/classification.json')))}; t=time.time()
    with Pool(int(sys.argv[1]) if len(sys.argv)>1 else 16) as P: R=dict(P.imap_unordered(job,orb,chunksize=4))
    yes=[i for i in R if R[i]]; no=sorted(o['bbs'] or 0 for o in orb if not R[o['id']] and st[o['id']]!='entropic')
    print('excluded by one copy (exact certificates):',len(yes),'; of these entropic:',sum(st[i]=='entropic' for i in yes),'; |D|=3 suffices for',sum(len(R[i])==3 for i in yes)); print('not excluded by one copy and not entropic:',len(no),no,' time %.0f s'%(time.time()-t))
    assert len(yes)==1165 and not any(st[i]=='entropic' for i in yes) and no==[277,333,373,419,421,590,612,874,879,910,918,940,1138,1185,1198,1313]; print('the numbers quoted in solution.md are confirmed')
