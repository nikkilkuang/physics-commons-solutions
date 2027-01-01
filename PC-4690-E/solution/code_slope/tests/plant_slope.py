"""Test (not a step of the proof): errors planted in the new parts of check_slope_tail.py and certify_slope.py.

python3 plant_slope.py PROCESSES [PART OF THE NAME]
Every entry replaces one formula by a wrong one that makes the inequalities easier to satisfy.  It counts as found if the program stops, if the second implementation (recompute_slope.py)
disagrees, if a bound is violated by a computed orbit (compare_slope.py), or, for certify_slope.py, if a comparison with independent values fails (sample_slope.py, parts 2 and 3)."""
import os, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

here = os.path.dirname(os.path.abspath(__file__))
TAIL = {
    "N_2 without the term 4": ("else (p * nb + 4) / c)", "else (p * nb) / c)"),
    "b without phi": ("b = up(p * w + phi * (1 + p * w) + k1 * N)", "b = up(p * w + k1 * N)"),
    "n_b without 1/Phi(y_0)": ("nb = up(((1 + inv_m) * na + 1 / F0) / (1 - gam1))", "nb = up(((1 + inv_m) * na) / (1 - gam1))"),
    "e_Q: first term without 1 + 1/m": ("eQ = up(r[0] * (mu_up + (1 + inv_m) / F0))", "eQ = up(r[0] * mu_up)"),
    "e_Q: omega_j too small": ("up((1 + 1 / lo(f(xlow(v)))) * Phi(U(v)) / Phi(top_x))", "up(Phi(U(v)) / Phi(top_x))"),
    "e_Q: steps one further": ("theta = up(Phi(-d + h[k]))", "theta = up(Phi(-d - dt * 4 + h[k]))"),
    "e_M, type B: y_0 forgotten": ("(-p * (X2 + y)).exp() * (y + d *", "(-p * (X2 + y)).exp() * (d *"),
    "e_M, type A: factor mu_+ forgotten": ("eM = up(mu_up * Phi(-X2) / lam)", "eM = up(Phi(-X2) / lam)"),
    "(S12): beta only once": ("low = p * (1 - beta) - beta - ", "low = p * (1 - beta) - "),
    "(S12): b/Phi(y_0) forgotten": ("(p * Phi(-A0) + b) / F0", "(p * Phi(-A0)) / F0"),
    "(S12): 1 + beta forgotten": ("- (1 + beta) * (eQ + eM)", "- (eQ + eM)"),
    "(S12): n_b Phi(rho - a_1) forgotten": (" - nb * gam\n", "\n"),
    "(S12): divided by F(a) at its largest value": ("bound = lo(F0 * low)", "bound = lo(Phi(top_x) * low)"),
}
CURVE = {
    "(S2): derivative of T^3": ("tp, rp = [None, arb(1), 2 * T, 3 * T * T]", "tp, rp = [None, arb(1), 2 * T, 2 * T * T]"),
    "(S2): tau instead of tau^2": ("(d * self.tau_ball(T, R) ** 2) - 4", "(d * self.tau_ball(T, R) ** 3) - 4"),
    "(S2): factor 2 pi": ("value = -2 * arb.pi() * slope", "value = -arb('6.3') * slope"),
    "(S2): P' > 4 + the true excess": ("** 2) - 4\n                need(value > 0", "** 2) - 4\n                need(value > 1"),
}


def run(item):
    file, name, (old, new) = item
    source = open(os.path.join(here, "..", file), encoding="utf-8").read()
    if source.count(old) != 1:
        return name, "the text to be replaced occurs %d times" % source.count(old)
    folder = tempfile.mkdtemp(dir=here)
    try:
        os.mkdir(os.path.join(folder, "tests"))
        for other in ("check_slope_tail.py", "certify_slope.py"):
            shutil.copy(os.path.join(here, "..", other), folder)
        open(os.path.join(folder, file), "w", encoding="utf-8").write(source.replace(old, new))
        env = dict(os.environ, PYTHONPATH=os.pathsep.join(os.path.join(here, p) for p in ("../../code_extension", "../../code_extension/tests")) + os.pathsep + os.environ.get("PYTHONPATH", ""))
        answers = []
        if file == "check_slope_tail.py":
            tests = (("recompute_slope.py", [], "unsafe side [("), ("compare_slope.py", ["1"], "violated: ["))
        else:
            tests = (("sample_slope.py", ["1", "none", "0"], "VIOLATED"),)
        for test, args, mark in tests:
            shutil.copy(os.path.join(here, test), os.path.join(folder, "tests"))
            r = subprocess.run([sys.executable, test, *args], cwd=os.path.join(folder, "tests"), capture_output=True, text=True, env=env)
            lines = [line for line in r.stdout.split("\n") if mark in line]
            last = r.stderr.strip().split("\n")[-1]
            if "ArithmeticError" in last:
                answers.append("the program stops: " + last.split("Error: ")[-1][:70])
            elif lines:
                answers.append("%s: %d lines, e.g. %s" % (test, len(lines), lines[0].split(";")[1].strip()[:90] if ";" in lines[0] else lines[0][:90]))
            else:
                answers.append(test + (": nothing" if "Error" not in last else " fails: " + last[:80]))
        return name, ("found      " if not all(x.endswith("nothing") for x in answers) else "NOT FOUND  ") + " | ".join(answers)
    finally:
        shutil.rmtree(folder)


if __name__ == "__main__":
    items = [("check_slope_tail.py", k, v) for k, v in TAIL.items()] + [("certify_slope.py", k, v) for k, v in CURVE.items()]
    items = [item for item in items if len(sys.argv) < 3 or sys.argv[2] in item[1]]
    found = 0
    with ThreadPoolExecutor(int(sys.argv[1])) as pool:
        for name, result in pool.map(run, items):
            found += result.startswith("found")
            print("%-45s %s" % (name, result), flush=True)
    print("%d planted errors, %d found" % (len(items), found))
