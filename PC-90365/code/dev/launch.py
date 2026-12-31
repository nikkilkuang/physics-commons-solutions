"""launch.py jobs.py [workers]: jobs.py defines JOBS = [(id, {opt: value})]; runs dev.py for each, `workers` at a time."""
import sys,subprocess,json,concurrent.futures as cf,runpy
J=runpy.run_path(sys.argv[1])['JOBS'];W=int(sys.argv[2]) if len(sys.argv)>2 else 4
def run(j):
    i,o=j;prog=o.pop('_prog','dev.py');cmd=['python','-W','ignore',prog,'--id',i]
    for k,v in o.items(): cmd+=[f'--{k}',json.dumps(v) if isinstance(v,(dict,list)) else str(v)]
    with open(f'/workspace/runs/{i}.log','w') as f: r=subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT)
    print(i,'exit',r.returncode,flush=True)
with cf.ThreadPoolExecutor(W) as ex: list(ex.map(run,J))
