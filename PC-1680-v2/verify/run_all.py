"""Run every verification of the solution and report pass/fail.  Outputs go to solution/logs/; the output of the certificate
is also copied to solution/arb/out/certify_4096.txt.
Usage: python3 run_all.py [quick]     (quick: exact algebra and point checks only, without the ball-arithmetic certificate)
Each script stops with a nonzero exit code if one of its assertions fails.  verify_seed_algebra.py runs first and alone, because
it (re)builds the file seed_gram.pkl from the metric that several of the other scripts read."""
import os, shutil, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
if not __debug__: sys.exit("run_all.py: assertions are switched off (python -O or PYTHONOPTIMIZE); the checks would be meaningless")
ENV = {k: v for k, v in os.environ.items() if k != "PYTHONOPTIMIZE"}
H = os.path.dirname(os.path.abspath(__file__)); LOG = os.path.join(H, "logs"); os.makedirs(LOG, exist_ok=True)
FIRST = ("verify", "verify_seed_algebra.py")
V = [("verify", c) for c in ("verify_seed_axes.py", "verify_seed_horizon.py", "verify_seed_flat_end.py", "verify_seed_positivity.py", "verify_seed_charges.py",
     "check_contact_spin.py ricci", "check_contact_spin.py contact", "verify_cht_exact.py alg", "verify_cht_exact.py hor", "verify_cht_exact.py kappa", "verify_cht_ricci_modp.py",
     "verify_sigma_identity.py", "verify_sigma_model.py", "verify_cht_is_ps.py", "verify_cht_rank.py", "check_cht_numeric.py", "check_durkee_orbit.py")]
A = [("arb", c) for c in ("contact_separated.py", "check_exterior_point.py", "check_interior_point.py", "check_residual_point.py")]
def run(job):
    d, c = job; t = time.time(); name = c.replace(".py", "").replace(" ", "_"); out = os.path.join(LOG, d+"_"+name+".txt")
    with open(out, "w") as f: r = subprocess.run([sys.executable, "-u"]+c.split(), cwd=os.path.join(H, d), stdout=f, stderr=subprocess.STDOUT, env=ENV)
    print("%-6s %5.1f s  %s/%s" % ("ok" if r.returncode == 0 else "FAILED", time.time()-t, d, c), flush=True); return r.returncode == 0
if __name__ == "__main__":
    t0 = time.time(); ok = [run(FIRST)]
    if not ok[0]: print("stopped: the seed algebra failed"); sys.exit(1)
    with ThreadPoolExecutor(8) as ex: ok += list(ex.map(run, V+A))
    if "quick" not in sys.argv[1:]:
        ok.append(run(("arb", "certify_4096.py")))                    # uses 16 processes itself
        if ok[-1]:                                                    # the output quoted in the text is always the one of the last successful run
            os.makedirs(os.path.join(H, "arb", "out"), exist_ok=True); shutil.copyfile(os.path.join(LOG, "arb_certify_4096.txt"), os.path.join(H, "arb", "out", "certify_4096.txt"))
    print("%d of %d passed, %.0f s" % (sum(ok), len(ok), time.time()-t0)); sys.exit(0 if all(ok) else 1)
