"""Runs the check scripts of this package in parallel and applies an explicit pass criterion to the numbers they print.
usage: python3 run_checks.py [number of parallel processes, default 5] [regular expression: run only the matching commands]
Exit code 0 if everything passes.  The full output of each script is written to outputs/ (or to $CHECK_OUT).
(Adapted from the run's run_all_checks.py: the helper functions, the job tuples and their pass criteria are copied
unchanged; only the list of jobs is restricted to the scripts of this package, and the output directory differs.)"""
import os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
here=os.path.dirname(os.path.abspath(__file__)); out=os.environ.get('CHECK_OUT',os.path.join(here,'outputs')); os.makedirs(out,exist_ok=True)
NUM=r'([-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?)'
def nums(pat,s): return [float(v) for v in re.findall(pat+r'\s*'+NUM,s)]
def small(pat,tol,n):                                    # n numbers after the pattern, all of modulus < tol
    return (lambda s: len(nums(pat,s))==n and max(map(abs,nums(pat,s)))<tol), f'{n} differences, all < {tol:g}'
def pairs(p1,p2,tol,n):                                  # n pairs that agree to relative accuracy tol
    def f(s):
        a,b=nums(p1,s),nums(p2,s); return len(a)==len(b)==n and all(abs(x-y)<=tol*(1+abs(x)) for x,y in zip(a,b))
    return f, f'{n} pairs agree, relative tolerance {tol:g}'
def has(txt,n=1): return (lambda s: s.count(txt)>=n), f'"{txt}"'+(f' x{n}' if n>1 else '')
def last(pat,lo,hi): return (lambda s: len(nums(pat,s))>0 and lo<=nums(pat,s)[-1]<=hi), f'last value after "{pat}" in [{lo:g},{hi:g}]'
def every(pat,lo,hi,n): return (lambda s: len(nums(pat,s))==n and all(lo<=v<=hi for v in nums(pat,s))), f'{n} values after "{pat}" in [{lo:g},{hi:g}]'
def zeros(n): return (lambda s: len(re.findall(r'[=:] 0(?![.\d])',s))==n), f'{n} expressions equal to 0'
def mono(pat,sign): return (lambda s: len(nums(pat,s))>1 and all(sign*(y-x)>0 for x,y in zip(nums(pat,s),nums(pat,s)[1:]))), f'"{pat}" '+('increasing' if sign>0 else 'decreasing')
JOBS=[
 ('indep_lemma63.py',[every(r'\^\{1/6\}\)=',0,.75,2)]),
 ('indep_convexity.py',[every('violations:',0,0,1),every('slack:',0,1,1)]),
 ('indep_exact_identity.py',[has('ALL PASSED'),every(r'm-1=',-1e-7,1e-7,31)]),
 ('check_identity.py',[small('diff=',1e-35,2)]),
 ('check_fequation.py',[small('diff=',1e-35,3)]),
 ('check_mass_identity.py',[small('diff=',2e-8,6)]),
 ('check_bulk.py',[has('expected -c x/(4x+8c/3): True'),last('over samples:',-1e-12,1),last(r'8\):',-1,1e-12),last('EM: min =',-1e-12,1)]),
 ('check_jets.py',[small('diff=',1e-18,10)]),
 ('check_maxprinciple.py',[every('coef L1L2 =',0,0,1),every(r'minus a\(1\+a\)\(1-a g\):',0,0,1),every(r'minus c\*a\(1-a\)\(1-a g\):',0,0,1),every('Theta_L ->',0,0,1)]),
 ('check_gradient.py',[every('consistency=',0,1e-12,12),every('min_res=',-40,1e9,12)]),
 ('check_extreme_KN.py',[has('twist potential found: True'),has(': True',5),pairs(r'I=',r'\)/2\)=',1e-6,5)]),
 ('check_target_geometry.py 1',[has('eikonal equation: True'),every(r'curvatures in \[',-4-1e-9,-3.9,1),every(r'curvatures in \[-?[\d.]+,',-1.1,-1+1e-9,1)]),
 ('check_target_geometry.py 2',[every('min e =',-1e-12,1,1),every(r'2log\+h\+1\)\) =',-1,0,1),every(r'\(h>0.03\) =',0,2,1),every(r'- h\) =',-1,0,1),every(r'and sup e/h\^2 =',0,2,1)]),
 ('check_target_geometry.py 3',[every(r'\|\^2\) =',0,9,1)]),
 ('check_equality_case.py',[has('verified')]),
 ('check_cone_point.py',[has('ALL PASSED')]),
 ('check_handle.py',[has('ALL PASSED'),every('rel.err=',-3e-6,3e-6,4)]),
 ('check_section6.py 1',[pairs(r'\(6.3\) lhs=',r'\(6.3\) lhs=\S+ rhs=',1e-6,3),pairs('flux lhs=',r'flux lhs=\S+ rhs=',1e-6,3),has(': True',3)]),
 ('check_section6.py 2',[pairs(r'\(6.3\) lhs=',r'\(6.3\) lhs=\S+ rhs=',1e-6,3),pairs('flux lhs=',r'flux lhs=\S+ rhs=',1e-6,3),has(': True',3)]),
 ('check_alpha.py',[zeros(2)]),
 ('check_subadditivity.py',[every(r'= \+cross:',0,1e-10,1),every(r'm0\(2\)\):',.99,1+1e-9,1)]),
 ('check_cover_identity.py',[every('rel.diff=',-1e-7,1e-7,4),every('zeros:',1,2,4)]),
 ('check_boundary_term.py 1',BT:=[pairs('flux lhs=',r'flux lhs=\S+ rhs=',3e-6,6),has(': True',3),mono('int rho H\\+ dl=',-1),every('X_0=',0,20,3)]),
 ('check_boundary_term.py 2',BT),
 ('check_two_slits.py',[every(r'RHS = \S+\s+rel.diff',-1e-9,1e-9,1)]),
 ('check_interior_critical.py',[every('rel.diff',0,1e-6,2)]),
 ('check_boundary_term_RN.py',[has('ALL PASSED')]),
 ('check_coupled_annulus.py',[has('boundary term decreases: True'),has('(11.12) holds: True'),has('converged: True'),mono('int rb H\\+ dl=',-1)]),
 ('check_force_formula.py 2',[every('largest relative difference',0,1e-3,1),every('largest b_j',-9,0,1),has('RESULT: OK')]),
 ('check_force_formula.py 3',[every('largest relative difference',0,1e-2,1),every('largest b_j',-9,0,1),every('F/m0',1,9,1),has('RESULT: OK')]),
 ('indep_gradient_jets.py 1 40',[every(r'cases D\(w\)<=0:',0,0,5),every(r'min D\(w\)/S =',.015,1e9,5),every('residual of the constraints',0,1e-60,1)]),
 ('indep_cover.py reflections',[every('folded/P-1=',-1e-9,1e-9,4),every('direct/P-1=',-1e-4,1e-4,4),every(r'\(b\)-1=',-1e-6,1e-6,4),every(r'int\+sig-N\*=',0,0,4)]),
 ('indep_cover.py handle',[every('folded/P-1=',-1e-6,1e-6,1),mono('1-direct/P=',-1),every('1-direct/P=',0,.03,4),every(r'\(b\)-1=',-1e-3,1e-3,1),every(r'int\+sig-N\*=',0,0,1)]),
 ('indep_cover.py count 1 150',[every('violations:',0,0,1),every('surfaces tested:',150,150,1)]),
 ('check_slit_limit.py',[has('ALL PASSED'),every(r'F/m0=',.4,1,28)]),
 ('check_cover_reflections.py',[every('rel=',-1e-5,1e-5,8)]),
 ('check_count_lemma.py',[every('bad',0,0,1),every('configs',500,1e9,1)]),
 ('check_mass_handles.py',[every('rel=',-3e-4,3e-4,10)]),
 ('check_chain_charged.py',[every('rel',-1e-6,1e-6,6),has('I>=|Q|: True',6)])]
# these use several processes themselves and are run one after the other at the end
JOBS_MULTI=[
 ('check_two_punctures.py',[every('F=',0,10,35),has('PASS')]),
 ('check_two_punctures.py near',[every('F=',0,10,18),has('PASS')]),
 ('check_cover_rank2.py',[every('rel.diff=',0,1e-4,4),every('critical points',3,3,4),has('PASS')])]
def job(j):
    cmd,crit=j; t=time.time()
    env=dict(os.environ,OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1')
    r=subprocess.run([sys.executable]+cmd.split(),cwd=here,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    open(os.path.join(out,re.sub(r'[^A-Za-z0-9]+','_',cmd.replace('.py','')).strip('_')+'.txt'),'w').write(r.stdout)
    bad=[c[1] for c in crit if not c[0](r.stdout)]; ok=r.returncode==0 and not bad
    print(('PASS ' if ok else 'FAIL ')+f'{cmd:62s} {time.time()-t:5.0f} s   '+('; '.join(c[1] for c in crit) if ok else f'exit code {r.returncode}; not satisfied: {bad}'),flush=True)
    return ok
if __name__=='__main__':
    sel=lambda js: [j for j in js if len(sys.argv)<3 or re.search(sys.argv[2],j[0])]
    with ThreadPoolExecutor(int(sys.argv[1]) if len(sys.argv)>1 else 5) as ex: res=list(ex.map(job,sel(JOBS)))
    res+=[job(j) for j in sel(JOBS_MULTI)]
    print(f'{sum(res)} of {len(res)} checks passed'); sys.exit(0 if all(res) else 1)
