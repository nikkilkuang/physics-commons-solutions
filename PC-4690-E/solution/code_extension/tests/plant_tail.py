"""Test (not a step of the proof): errors planted in check_tail_family.py must be noticed by recompute_tail.py (second implementation), by compare_tail.py (orbits), or by the program itself.

python3 plant_tail.py
Every entry replaces one formula of the program by a wrong one that makes the final inequalities easier to satisfy.  A planted error counts as found if the comparison with computed orbits
reports a violated statement, if the second implementation disagrees, or if the program does not verify the inequalities any more."""
import os, subprocess, sys, tempfile, shutil
from concurrent.futures import ThreadPoolExecutor

here = os.path.dirname(os.path.abspath(__file__))
source = open(os.path.join(here, "..", "check_tail_family.py")).read()
PLANTS = {
    "lambda too large": ("lam = lo(FF(y) / y)", "lam = lo(f(y))"),
    "t_0 too large": ("t0 = arb(below_zero(lambda t: float((FF(arb(t)) - y).upper()), 0.1, a0))\n    need(lam > 0 and FF(t0) <= y and t0 > 0", "t0 = arb(a0)\n    need(lam > 0 and t0 > 0"),
    "X_2 without the term 2a": ("/ ct - 2 * a + l(one) - l(eps)  # (4.9)", "/ ct - a + l(one) - l(eps)  # (4.9)"),
    "g_1 without -2a": ("g = lo((1 + lam) * t0 - 2 * a + X2", "g = lo((1 + lam) * t0 - a + X2"),
    "m too large": ("m = lo(smallest(f(xlow(t0)), lam - neg / a))", "m = lo(largest(f(xlow(t0)), lam - neg / a))"),
    "H without the tail": ("H = up(largest(h[-1], l(eps * (p * rho).exp()) + tail))", "H = up(h[1])"),
    "excess too small": ("need(ex < ETA, \"(4.23)\")", "ex = ex / 4"),
    "q_a without the factor R": ("smallest(Phi(-t + h[i + 1]), one) * R)", "smallest(Phi(-t + h[i + 1]), one) * R / 2)"),
    "q_z too small": ("qz = up(smallest(qa, r / (1 - r)))", "qz = up(smallest(qa, r / (1 - r))) / 3"),
    "mu_- too large": ("mu_low = lo(p * (1 - Phi(neg) / F0))", "mu_low = lo(p * p * (1 - Phi(neg) / F0))"),
    "mu_+ too small": ("value = up(1 / p + p * v /", "value = up(p * v /"),
    "k_1 too small": ("k1 = up(p * w * (1 + p * H))", "k1 = up(p * w * H) / 100"),
    "n_a without the max": ("na = up((largest(one, qa", "na = up((smallest(arb('0.8'), qa"),
    "rho too small": ("rho = arb(rho * (1 + 1e-6) + 1e-6)", "rho = arb(rho * 0.5)"),
}


def run(item):
    name, (old, new) = item
    if source.count(old) != 1:
        return name, "the text to be replaced occurs %d times" % source.count(old)
    folder = tempfile.mkdtemp(dir=here)
    try:
        os.mkdir(os.path.join(folder, "tests"))
        open(os.path.join(folder, "check_tail_family.py"), "w").write(source.replace(old, new))
        answers = []
        for test, mark in (("recompute_tail.py", "unsafe side [("), ("compare_tail.py", "VIOLATED")):
            shutil.copy(os.path.join(here, test), os.path.join(folder, "tests"))
            r = subprocess.run([sys.executable, test, "1"], cwd=os.path.join(folder, "tests"), capture_output=True, text=True)
            lines = [line for line in r.stdout.split("\n") if mark in line]
            if "NOT VERIFIED" in r.stderr:
                answers.append("the program stops: " + r.stderr.strip().split("\n")[-1].split("VERIFIED: ")[-1][:60])
            elif lines:
                answers.append(test + ": " + ("; ".join(line.split("  ")[0] for line in lines[:5]) if mark == "VIOLATED" else lines[0].split(";")[1].split("[")[0].strip()))
            else:
                answers.append(test + ": nothing" if not r.stderr else test + " fails: " + r.stderr.strip().split("\n")[-1][:80])
        return name, ("found    " if not all(x.endswith("nothing") for x in answers) else "NOT FOUND") + " | ".join(answers)
    finally:
        shutil.rmtree(folder)


if __name__ == "__main__":
    with ThreadPoolExecutor(2) as pool:
        for name, result in pool.map(run, PLANTS.items()):
            print("%-28s %s" % (name, result), flush=True)
