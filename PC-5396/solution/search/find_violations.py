"""Stage 1: for every orbit the minimum value and the simplest violated instance of each inequality of ../data/inequalities.json, over all
substitutions of nonempty subsets of {1..5} (simplest.c).  ZY is evaluated on all 1,320 orbits, the other inequalities on the orbits that ZY does
not exclude.   usage: python3 find_violations.py out.json [processes]     about 1 minute on 16 cores
Needs ./simplest:  cc -O3 -march=native -o simplest simplest.c"""
import json,os,subprocess,sys,tempfile
from multiprocessing import Pool
H=os.path.dirname(os.path.abspath(__file__)); D=os.path.join(H,'..','data'); sys.path.insert(0,os.path.join(H,'..','enum'))
from shannon import CARDLEX
orb=json.load(open(os.path.join(H,'../enum/orbits.json'))); ineq=json.load(open(os.path.join(D,'inequalities.json'))); NV={q['name']:q['variables'] for q in ineq}
def vec(o):
    h=[0]*32
    for m,x in zip(CARDLEX,o['h']): h[m]=x
    return h
def job(t):
    ids,names,tmp=t
    with tempfile.NamedTemporaryFile('w',dir=tmp,suffix='.txt',delete=False) as f: f.write('%d\n'%len(ids)+''.join(' '.join(map(str,[i]+vec(orb[i])))+'\n' for i in ids))
    out=subprocess.run([os.path.join(H,'simplest'),f.name]+[os.path.join(tmp,n+'.ineq') for n in names],capture_output=True,text=True,check=True).stdout; res={}
    for l in out.splitlines():
        a=list(map(int,l.split())); p=1; r={}
        for n in names: r[n]={'min':a[p],'value':a[p+1],'S':a[p+2:p+2+NV[n]]}; p+=2+NV[n]
        res[a[0]]=r
    return res
if __name__=='__main__':
    ids=[o['id'] for o in orb]; rest=[n for n in NV if n!='ZY']; R={}
    with tempfile.TemporaryDirectory() as tmp, Pool(int(sys.argv[2]) if len(sys.argv)>2 else 16) as pool:
        for q in ineq:
            with open(os.path.join(tmp,q['name']+'.ineq'),'w') as f: f.write('%d %d\n'%(q['variables'],len(q['coefficients']))+''.join('%d %d\n'%(sum(1<<(i-1) for i in S),v) for S,v in q['coefficients']))
        for r in pool.imap_unordered(job,[(ids[k::64],['ZY'],tmp) for k in range(64)]): R.update(r)
        left=[i for i in ids if R[i]['ZY']['min']>=0]
        for r in pool.imap_unordered(job,[([i],rest,tmp) for i in left]):
            for i,x in r.items(): R[i].update(x)
    json.dump({str(i):R[i] for i in ids},open(sys.argv[1],'w')); none=[i for i in left if min(x['min'] for x in R[i].values())>=0]
    print('excluded by ZY:',len(ids)-len(left),'; by one of the others:',len(left)-len(none),'; no violated instance of any inequality:',len(none))
    print('minimum over all instances on the orbits not excluded by ZY but by another inequality:\n   type orbit ',*('%3s'%n for n in rest))
    for i in sorted(set(left)-set(none),key=lambda i:orb[i]['bbs'] or 0): print('  %5s %5d '%(orb[i]['bbs'],i),*('%3d'%R[i][n]['min'] for n in rest))
