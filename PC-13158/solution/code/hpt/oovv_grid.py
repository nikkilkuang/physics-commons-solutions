"""table of the O,O,V,V integrals (oovv.py) on a grid of x_p, results appended to data/hpt/kjs/OOVV.jsonl.  usage: oovv_grid.py nproc [levels [x values]]"""
import sys,os,json,subprocess
from concurrent.futures import ThreadPoolExecutor
D=os.path.dirname(os.path.abspath(__file__))+'/../../data/hpt/kjs/'+os.environ.get('OUT','OOVV.jsonl'); HERE=os.path.dirname(os.path.abspath(__file__))
def run(a):
    x,l,eps=a; r=subprocess.run(['nice','-n','5',sys.executable,os.path.join(HERE,'oovv.py'),str(x),l,str(eps)],capture_output=True,text=True)
    if r.returncode: print(x,l,'failed',r.stderr[-300:],flush=True); return
    open(D,'a').write(r.stdout); print(r.stdout[:-1][:330],flush=True)
if __name__=='__main__':
    lv=sys.argv[2].split(',') if len(sys.argv)>2 else ['0','pl','p','t']; xs=[float(t) for t in sys.argv[3].split(',')] if len(sys.argv)>3 else [.14,.15,.16,.13,.12,.11,.145,.155,.165,.135,.115,.17,.18,.19]
    done={(r['x'],r['lev'],r['eps']) for r in map(json.loads,open(D))} if os.path.exists(D) else set(); J=[(x,l,1e-3) for l in lv for x in xs if (x,l,1e-3) not in done]
    with ThreadPoolExecutor(int(sys.argv[1])) as p: list(p.map(run,J))
