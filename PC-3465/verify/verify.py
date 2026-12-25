"""Entry point: runs every check behind the claimed results of proof.md and prints their full output.

    python3 verify.py            (about 3 minutes with 10 or more cores; 5 scripts run at a time, some with 2 processes)

Adapted during preparation of the submission from the run's run_all.py: only the scripts that the claimed results use,
plus the pilot review's independent check (review_cov_check.py) and the comparison with Physics Commons issue #6431
(compare_issue6431.py). Each script prints its checks; a script that fails exits non-zero. Exit status = number of
failed scripts. Versions: requirements.txt.
"""
import subprocess, sys, time, os
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.dirname(os.path.abspath(__file__)))
jobs = [x + '.py' for x in '''check_main_symbolic check_linear check_setting check_domain check_exceptional check_rational
 check_resonance_curve check_resonances_m1 check_large_N check_resolvent check_horizon_symbolic check_horizon check_notcclp
 check_twisted check_fuchs check_infinity check_boundary check_ctc check_5d review_cov_check compare_issue6431'''.split()]
def run(j):
    t = time.time()
    r = subprocess.run([sys.executable, j], capture_output=True, text=True, timeout=1800,
                       env=dict(os.environ, NP='2', OPENBLAS_NUM_THREADS='1'))
    return j, r.returncode, time.time() - t, r.stdout + r.stderr
t0 = time.time()
with ThreadPoolExecutor(5) as ex: res = list(ex.map(run, jobs))
print('Python', sys.version.split()[0], '| CPUs available:', len(os.sched_getaffinity(0)) if hasattr(os, 'sched_getaffinity') else os.cpu_count())
for j, c, t, out in res:
    print('\n' + '=' * 100 + '\n%s   exit %d   %.1f s\n' % (j, c, t) + '=' * 100)
    print(out.rstrip())
print('\n' + '=' * 100 + '\nSummary\n' + '=' * 100)
bad = 0
for j, c, t, out in res:
    print('%-28s %s %6.1fs  %s' % (j, 'ok  ' if c == 0 else 'FAIL', t, (out.strip().splitlines() or [''])[-1][:100])); bad += c != 0
print('%d of %d scripts passed; wall clock %.0f s' % (len(jobs) - bad, len(jobs), time.time() - t0))
sys.exit(bad)
