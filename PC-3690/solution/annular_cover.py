"""Fit and verify radial intervals for the two comparison problems about either D form."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
from pathlib import Path
import json
from time import perf_counter
from flat_support import DATA
from geodesic_exchange import Fit
from geodesic_verify import test

TARGET=dict(Wilson=26.231529092,E3=68.831070127)


def case(job):
    chart,objective,reverse,i,j,den,root,mode=job
    start=perf_counter()
    tag=f'{chart}_{objective}_{reverse}_{i}_{j}_{den}_{mode}'
    proposal=root/'proposals'/f'{tag}.json'
    check=root/'checked'/f'{tag}.json'
    fail=root/'incomplete'/f'{tag}.json'
    if check.exists():
        old=json.loads(check.read_text())
        if old['lower']>TARGET[objective]:
            return tag,'existing',old['lower']
    if fail.exists():
        return tag,'previous',json.loads(fail.read_text())['status']
    if mode==0:
        n,d,marks,power,margin,it=7,2,12,3,(.009 if objective=='E3' else .005),12
        mesh=(41,9,5)
    else:
        n,d,marks,power,margin,it=9,2,16,4,(.022 if objective=='E3' else .011),24
        mesh=(51,11,6)
    try:
        if not proposal.exists():
            f=Fit(objective,chart,i/den,j/den,reverse,n,d,marks,power,'energy',True)
            rec=f.fit(TARGET[objective],margin,mesh,it)
            if not isinstance(rec,dict):raise ArithmeticError(rec)
            proposal.write_text(json.dumps(rec,separators=(',',':'))+'\n')
        rec=test(proposal,1024,256,22,max(2,(j-i)*160//den+1))
        check.write_text(json.dumps(rec,separators=(',',':'))+'\n')
        if rec['lower']>TARGET[objective]:return tag,'passed',rec['lower'],round(perf_counter()-start,2)
        why=f"interval lower {rec['lower']}"
    except (ArithmeticError,AssertionError,ValueError) as exc:
        why=f'{type(exc).__name__} {exc}'
    fail.write_text(json.dumps(dict(status=why,seconds=perf_counter()-start))+'\n')
    return tag,'incomplete',why,round(perf_counter()-start,2)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--charts',nargs='+',default=['D5'])
    p.add_argument('--objectives',nargs='+',default=['Wilson','E3'])
    p.add_argument('--orientations',nargs='+',type=int,default=[0,1])
    p.add_argument('--start',type=int,default=6);p.add_argument('--end',type=int,default=18)
    p.add_argument('--step',type=int,default=1);p.add_argument('--den',type=int,default=32)
    p.add_argument('--mode',type=int,default=0)
    p.add_argument('--jobs',type=int,default=3);p.add_argument('--out',type=Path,default=DATA/'annular')
    a=p.parse_args()
    for d in ['checked','proposals','incomplete']:(a.out/d).mkdir(parents=True,exist_ok=True)
    tasks=[(c,ob,b,i,min(i+a.step,a.end),a.den,a.out,a.mode)
           for i in range(a.start,a.end,a.step) for c in a.charts for ob in a.objectives for b in a.orientations]
    with ProcessPoolExecutor(a.jobs) as pool:
        for t in as_completed([pool.submit(case,job) for job in tasks]):print(t.result(),flush=True)
