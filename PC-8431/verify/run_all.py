#!/usr/bin/env python3
"""Run all checks of solution.md, supplement.md and addendum_two_horizons.md in parallel and compare the last lines with what is expected.
[Submission package: trimmed copy of the run's run_all.py. Only the checks behind the claimed results are kept; the jobs for
check_ring_family.py, check_ps_regular.py, nonadjacent_pairs.py, two_horizons.py and for the addendum were removed, because
those programs are not in this package. Nothing else was changed.]
usage: run_all.py [outdir] [jobs] [scale] [filter]       defaults: ../rerun  4  1  (none);  with a filter only the output files whose names contain it are produced
scale multiplies the number of random parameter sets in the scans; with scale 1 the outputs are those in ../data (0 = no scans).
Every program is started as its own process with one thread; five short programs start a pool of 3-6 worker processes themselves.  The outputs go to outdir, under the names of the files in ../data.  At the end a table is printed: ok/FAILED and the
running time of every process.  The negative controls are ok if they report failures."""
import os,re,subprocess,sys,time
from concurrent.futures import ThreadPoolExecutor
here=os.path.dirname(os.path.abspath(__file__)); out=os.path.abspath(sys.argv[1]) if len(sys.argv)>1 else os.path.join(here,'..','rerun'); jobs=int(sys.argv[2]) if len(sys.argv)>2 else 4; scale=float(sys.argv[3]) if len(sys.argv)>3 else 1.
Z=r'fail\w*:? 0\b'                                     # "failures 0", "failed 0", "failed: 0"
J=[]                                                   # (output file, program, arguments, pattern that the output must contain)
def add(f,prog,args=(),pat=Z): J.append((f,prog,[str(a) for a in args],pat))
for c in range(9): add('check_full_metric.txt','check_full_metric.py',[c])
for g in range(6): add('verify_highprec.txt','verify_highprec.py',[g])
for g in range(6): add('check_rings.txt','check_rings.py',[g])
for g in range(4): add('check_main_proof.txt','check_main_proof.py',[g])
for g in range(6): add('check_ring_proof.txt','check_ring_proof.py',[g])
add('check_main_proof_control.txt','check_main_proof.py',['control'],r'failed 75\b'); add('check_ring_proof_control.txt','check_ring_proof.py',['control'],r'failed 20\b'); add('verify_highprec_control.txt','verify_highprec.py',['control'],r'failed 102\b'); add('check_rings_control.txt','check_rings.py',['control'],r'failed 82\b')
add('check_algebra.txt','check_algebra.py',(),'ALL PASS')
for n in ('exact_metrics','extremal_ring','linear_system','corner_smoothness','smooth_horizon','doubly_spinning_ring','optimality','static_example','static_many_rods','sharper_form'): add('check_%s.txt'%n,'check_%s.py'%n)
for a in (1,2): add('check_hypotheses.txt','check_hypotheses.py',[a],r'total failures: 0\b')
if scale>0:
    for m,g,N in (('int',1,3400),('int',2,3400),('long',3,1800),('real',5,3500),('deg',6,2400),('deg',7,2400)): add('scan_%s_%d.txt'%(m,g),'scan.py',[m,g,int(scale*N)],r'\b0 violations, mu\^2>0 fails for 0\b')
    for m,g in (('int',1),('int',2),('real',4),('real',7),('deg',5),('deg',6)): add('scan_rings.txt','scan_rings.py',[m,g,int(scale*2700)],r'\b0 violations of Theorem 2, mu\^2>0 fails for 0\b')
if len(sys.argv)>4: J=[j for j in J if sys.argv[4] in j[0]]
def run(j):
    f,prog,args,pat=j; t=time.time(); env=dict(os.environ,OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',NUMBA_NUM_THREADS='1')
    p=subprocess.run([sys.executable,os.path.join(here,prog)]+args,capture_output=True,text=True,env=env,cwd=here); return p.stdout,p.stderr,time.time()-t,bool(re.search(pat,p.stdout)) and 'VIOLATION' not in p.stdout and 'Traceback' not in p.stderr
if __name__=='__main__':
    os.makedirs(out,exist_ok=True); t0=time.time()
    with ThreadPoolExecutor(jobs) as ex: R=list(ex.map(run,J))
    files={}
    for (f,prog,args,pat),(so,se,dt,ok) in zip(J,R): files.setdefault(f,[]).append(so if ok else so+'\n'+se)
    for f,parts in files.items(): open(os.path.join(out,f),'w').write(''.join(parts))
    for (f,prog,args,pat),(so,se,dt,ok) in zip(J,R): print('%-6s %6.1f s  %s %s'%('ok' if ok else 'FAILED',dt,prog,' '.join(args)))
    bad=sum(not r[3] for r in R); print('%d processes, %d failed, %.0f s; outputs in %s'%(len(J),bad,time.time()-t0,os.path.normpath(out))); sys.exit(bad>0)
