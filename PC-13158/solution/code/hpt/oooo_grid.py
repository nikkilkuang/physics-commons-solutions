"""gam^4 coefficients: O,O,O,O integrals (kjs.py, equal regulator directions 1,1,1, all charge assignments) -> data/hpt/kjs/OOOO2.jsonl.   usage: oooo_grid.py nproc [levels [x values]]"""
import sys,os,json,subprocess
from concurrent.futures import ThreadPoolExecutor
D=os.path.dirname(os.path.abspath(__file__))+'/../../data/hpt/kjs/OOOO2.jsonl'; HERE=os.path.dirname(os.path.abspath(__file__)); PAR='40 10 16 .24 .17'.split()
def run(a):
    x,l=a; r=subprocess.run(['nice','-n','5',sys.executable,os.path.join(HERE,'kjs.py'),str(x),l,'OOOO']+PAR,capture_output=True,text=True,env=dict(os.environ,DIRS='1,1,1'))
    if r.returncode: print(x,l,'failed',r.stderr[-300:],flush=True); return
    open(D,'a').write(r.stdout); print(r.stdout[:-1][:330],flush=True)
if __name__=='__main__':
    lv=sys.argv[2].split(',') if len(sys.argv)>2 else ['0','pl','t','p']; xs=[float(t) for t in sys.argv[3].split(',')] if len(sys.argv)>3 else [.13,.145,.16,.12,.19,.22,.175,.205,.235,.137,.1525]
    done={(r['x'],r['lev']) for r in map(json.loads,open(D))} if os.path.exists(D) else set(); J=[(x,l) for l in lv for x in xs if (x,l) not in done]
    with ThreadPoolExecutor(int(sys.argv[1])) as p: list(p.map(run,J))
