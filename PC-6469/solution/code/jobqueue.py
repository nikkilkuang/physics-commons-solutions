"""Run many paths in parallel, one core each.   usage: jobqueue.py JOBFILE CORES(e.g. 0-15) [threads]
job line:  TAG | START | TMAX | ENV (K=V ...) | leg leg ...     (empty lines and lines starting with # are skipped; a job whose START does not exist yet waits)
JOBFILE is read again before every start, so jobs can be appended while the queue runs.  Common settings of the improved solver: COMMON below; solver script: ringpath.py, or SCRIPT=... in ENV."""
import sys,os,subprocess,time
here=os.path.dirname(os.path.abspath(__file__)); root=os.path.dirname(os.path.dirname(here)); scr=os.path.join(root,'scratch')
COMMON=dict(KEEP='1',LOGV='1',REG='1',DIP='3',MX='3',MXO='3',MPF='1.5',MODE='car',N='18,26,28',HMAX='.12')
def jobs(fn): return [[c.strip() for c in l.split('|')] for l in open(fn) if l.strip() and not l.startswith('#')]
if __name__=='__main__':
    fn=sys.argv[1]; a,b=map(int,sys.argv[2].split('-')); nt=int(sys.argv[3]) if len(sys.argv)>3 else 1; cores=[','.join(str(c+i) for i in range(nt)) for c in range(a,b+1,nt)]; run={}; done=set()
    while True:
        for c in list(run):
            t,p=run[c]
            if p.poll() is not None: print(time.strftime('%H:%M:%S',time.gmtime()),'end',t,p.returncode,flush=True); del run[c]
        J=[j for j in jobs(fn) if j[0] not in done]
        for c in cores:
            if c in run: continue
            for j in J:
                st=j[1] if os.path.isabs(j[1]) or not j[1].endswith('.npz') else os.path.join(scr,j[1])
                if j[1].endswith('.npz') and not os.path.exists(st): continue
                env=dict(os.environ,OMP_NUM_THREADS=str(nt),OPENBLAS_NUM_THREADS=str(nt),MKL_NUM_THREADS=str(nt),XLA_FLAGS='--xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=%d'%nt,**COMMON); env.update(kv.split('=',1) for kv in j[3].split()); out=os.path.join(root,'solution','data',j[0]+'.jsonl')
                if os.path.exists(out): os.remove(out)
                p=subprocess.Popen(['taskset','-c',c,'timeout',str(int(float(j[2]))+300),sys.executable,os.path.join(here,env.get('SCRIPT','ringpath.py')),st,j[0],j[2]]+j[4].split(),env=env,cwd=scr,stdout=open(os.path.join(scr,j[0]+'.log'),'w'),stderr=subprocess.STDOUT)
                run[c]=(j[0],p); done.add(j[0]); J.remove(j); print(time.strftime('%H:%M:%S',time.gmtime()),'start',j[0],'core',c,flush=True); break
        if not run and not J: break
        time.sleep(3)
