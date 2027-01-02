"""Resume verified stages as their per-class input files become available."""
import argparse,time
from concurrent.futures import ProcessPoolExecutor,wait,FIRST_COMPLETED
from plane_cover import OUT
from plane_roots import run as isolate
from plane_hessians import run as hessian

def schedule(jobs):
    active={}
    with ProcessPoolExecutor(jobs) as pool:
        while True:
            ready=[]
            for i in range(39):
                have=lambda p:(OUT/f'{p}_{i:02d}.json').exists()
                if have('hess'):continue
                if have('roots'):ready.append(('hess',i))
                elif have('coarse'):ready.append(('roots',i))
            for tag,i in ready:
                if len(active)>=jobs:break
                if (tag,i) in active.values():continue
                fut=pool.submit(hessian,i) if tag=='hess' else pool.submit(isolate,i,True)
                active[fut]=(tag,i)
            if active:
                done,_=wait(active,timeout=15,return_when=FIRST_COMPLETED)
                for fut in done:
                    job=active.pop(fut)
                    print('completed',job,fut.result(),flush=True)
            elif all((OUT/f'hess_{i:02d}.json').exists() for i in range(39)):
                break
            else:time.sleep(5)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--jobs',type=int,default=5);a=ap.parse_args()
    schedule(a.jobs)
