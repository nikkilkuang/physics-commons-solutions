"""queue.py jobs.py [limit]: like launch.py, but starts the next job of the list as soon as fewer than `limit` trainings (of any kind, also the final ones) are running."""
import sys,subprocess,json,time,runpy
J=runpy.run_path(sys.argv[1])['JOBS'];W=int(sys.argv[2]) if len(sys.argv)>2 else 4
def running():
    o=subprocess.run(['ps','-eo','args'],capture_output=True,text=True).stdout.split('\n')
    return sum(1 for l in o if l.startswith('python') and any(k in l for k in (' dev.py --id',' loco.py --id',' distill_dev.py --id','code/train.py --data',' eval_ae.py')))
P=[]
for i,o in J:
    prog=o.pop('_prog','dev.py');cmd=['python','-W','ignore',prog,'--id',i]
    for k,v in o.items(): cmd+=[f'--{k}',json.dumps(v) if isinstance(v,(dict,list)) else str(v)]
    while running()>=W: time.sleep(4)
    P.append((i,subprocess.Popen(cmd,stdout=open(f'/workspace/runs/{i}.log','w'),stderr=subprocess.STDOUT)));print(time.strftime('%H:%M:%S',time.gmtime()),i,'started',flush=True);time.sleep(6)
for i,p in P: print(i,'exit',p.wait(),flush=True)
print('queue done',flush=True)
