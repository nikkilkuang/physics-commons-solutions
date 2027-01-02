"""Process each completed degree-32 character family and retain the unresolved models."""
from collections import Counter
from pathlib import Path
from subprocess import run
from tempfile import NamedTemporaryFile
import json
import sys
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
sys.path.insert(0,str(HERE.parent/'small_degree'))
from geometry_export import records,planar_centralizer
GAP=ROOT/'.software/gapsite/gap'

def inputs():
    for folder in ('mixed-order','batches'):
        for p in sorted((HERE/folder).glob('mates-*.log')):
            yield p.with_suffix('.txt')

def screened_actions():
    seen=set()
    for f in inputs():
        for n,i,order,actions in records(f):
            if len(actions)<3 or i in seen:continue
            seen.add(i)
            yield i,order,actions
def main(maximum):
    progress=HERE/'action-screen.txt'
    existing={int(l.split()[0]) for l in progress.read_text().splitlines()} if progress.exists() else set()
    jobs=[]
    for i,order,actions in screened_actions():
        if i in existing:continue
        m=len(actions)
        if order<=256:reason='previous-order-bound'
        elif sum(planar_centralizer(a) for a in actions)<3:reason='deck'
        else:
            jobs.append((i,order,m,actions[0]))
            if len(jobs)>=maximum:break
            continue
        with progress.open('a') as out:print(i,order,reason,m,file=out)
    for start in range(0,len(jobs),16):
        block=jobs[start:start+16]
        with NamedTemporaryFile('w',suffix='.g',dir=HERE) as f:
            print('SizeScreen([4096,100]);;',file=f)
            print('Read("search/forty_gluings/generation.g");',file=f)
            for i,order,m,rows in block:
                nums=[[v+1 for v in p] for p in rows]
                print(f'GenerationTest({i},{order},{json.dumps(nums)});',file=f)
            print('QUIT;',file=f,flush=True)
            p=run([GAP/'gap','-l',GAP,'-A','-q','-T',f.name],cwd=ROOT,capture_output=True,text=True)
        assert p.returncode==0 and not p.stderr,(p.stdout,p.stderr)
        rows=p.stdout.splitlines()
        assert [int(t.split()[0]) for t in rows]==[x[0] for x in block]
        with progress.open('a') as out:
            for line in rows:print(line,file=out)
    if progress.exists():
        report=progress.read_text().splitlines()
        print('model decisions',len(report),sorted(Counter(line.split()[2] for line in report).items()))
if __name__=='__main__':main(int(sys.argv[1]) if len(sys.argv)>1 else 2000)
