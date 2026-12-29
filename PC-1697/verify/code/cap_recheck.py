"""Proves every interval of a certificate file again (candidate from the stored centre data, then the complete verification) and writes a new certificate.
usage: python3 cap_recheck.py q=8/5 out=new.json [n=8] [only=3,17,...] cert1.json cert2.json ...      (n processes; every interval takes one to four minutes)"""
import sys, os, json, time
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[k] = "1"
from fractions import Fraction as Fr
from multiprocessing import Pool
import cap_run as cr
def job(a):
    i, kind, o = a; t = time.time()
    try: rec, msg = (cr.one_finite if kind == 'finite' else cr.one_large)(**o)
    except Exception as ex: rec, msg = None, "exception "+repr(ex)[:200]
    return i, rec, msg, time.time()-t
if __name__ == "__main__":
    o = dict(z.split('=', 1) for z in sys.argv[1:] if '=' in z); files = [z for z in sys.argv[1:] if '=' not in z]; q = Fr(o['q']); L = []
    for fn in files: L += json.load(open(fn))
    assert all('q' not in z or Fr(z['q']) == q for z in L); fin = sorted((z for z in L if 'a' in z), key=lambda z: Fr(z['a'][0])); la = sorted((z for z in L if 'delta' in z), key=lambda z: Fr(z['delta'][0])); jobs = []
    tab = [[z['X'][2], z['X'][0], float(cr.np.log(z['X'][1])), float(Fr(z['a'][0])+Fr(z['a'][1]))/2] for z in fin]
    for z in fin: jobs.append(('finite', dict(q=q, lo=Fr(z['a'][0]), hi=Fr(z['a'][1]), guess=None, tab=tab)))
    for z in la: jobs.append(('large', dict(q=q, lo=Fr(z['delta'][0]), hi=Fr(z['delta'][1]), xM=z['xM'], x1=z['x1'], r=z.get('r', float(o.get('r', 3e-8))))))
    jobs = [(i, *j) for i, j in enumerate(jobs)]; sel = [int(z) for z in o['only'].split(',')] if 'only' in o else range(len(jobs)); out = {}; t0 = time.time(); cpu = 0.
    with Pool(int(o.get('n', 8)), maxtasksperchild=4) as P:
        for i, rec, msg, dt in P.imap_unordered(job, [jobs[i] for i in sel]):
            cpu += dt; print("%s %3d  %s  %.0fs" % ("PROVED" if rec else "FAILED", i, msg, dt), flush=True)
            if rec: out[i] = rec; json.dump([out[k] for k in sorted(out)], open(o['out'], 'w'), indent=0)
    print("DONE q=%s: %d of %d intervals proved, %.2f CPU hours, %.0f s" % (q, len(out), len(sel), cpu/3600, time.time()-t0))
