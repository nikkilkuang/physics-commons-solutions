"""Quick reproduction of the main numbers (p=200): alpha_d and Sigma_d of flat, f_1 (contact x2.5), f_2 (contact x4.6), fa4 (largest alpha_d), fS (largest Sigma_d without empty bins) and h85 (diluted weight h_.85).
Build the kernel first:  cc -O3 -ffast-math -march=native -shared -fPIC -o libpd.so pd.c -lm      (or: python3 -m ziglang cc ... after `pip install ziglang`)
usage: quick_check.py [U=16384] [processes=8]"""
import sys, os, json, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
from qfit import load, result
U = sys.argv[1] if len(sys.argv) > 1 else "16384"; np_ = int(sys.argv[2]) if len(sys.argv) > 2 else 8; here = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(tempfile.mkdtemp(), "quick.jsonl"); W = dict(flat=("c=1.0", 35.2, (.88, .85, .82, .79)), f1=("c=2.5", 39.0, (.93, .905, .88, .855)), f2=("c=4.6", 33.4, (.93, .905, .88, .855)),
         fa4=("file:../runs/fa4.npy", 39.6, (.94, .915, .89, .865)), fS=("file:../runs/fS_full.npy", 31.8, (.93, .905, .88, .855)), h85=("file:../runs/rough/h85_p200.npy", 16.8, (.93, .91, .89, .87)))
jobs = [[sys.executable, "qrun.py", n, s, "200", str(q), str(a), U, "14", "60", str(sd), out] for sd in (1, 2) for n, (s, a, Q) in W.items() for q in Q]
with ThreadPoolExecutor(np_) as ex: assert all(r == 0 for r in ex.map(lambda j: subprocess.call(j, cwd=here, env=dict(os.environ, OPENBLAS_NUM_THREADS="1")), jobs))
ref = dict(flat=(34.628, .0910), f1=(38.505, .1982), f2=(32.625, .4489), fa4=(39.010, .0909), fS=(31.059, .4856), h85=(16.674, .6999)); g = load(out)
for k in g: m, er, ok, ns, n = result(g[k]); print("%-5s alpha_d = %.3f +- %.3f (solution.md %.3f)   Sigma_d = %.4f +- %.4f (solution.md %.4f)" % (k[0], m[0], er[0], ref[k[0]][0], m[2], er[2], ref[k[0]][1]))
