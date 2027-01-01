"""Test (not a step of the proof): errors planted in check_near_one_tail.py must be noticed by the second implementation (recompute_near_tail.py), by computed orbits (compare_near_tail.py)
or by the program itself.

python3 plant_near_tail.py PROCESSES [PART OF THE NAME]
Every entry replaces one formula by a wrong one that makes the inequalities easier to satisfy."""

import os, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

here = os.path.dirname(os.path.abspath(__file__))
source = open(os.path.join(here, "..", "check_near_one_tail.py"), encoding="utf-8").read()
PLANTS = {
    "(S27): eps_1, factor 2": ("e1 = up(frak_e / nu + 2 * (", "e1 = up(frak_e / nu + 1 * ("),
    "(S27): eps_2, second term": ("/ mu + 2 * C * (2 * e1).exp() * b * (-2 * mu * b).exp())", "/ mu)"),
    "(S27): eps_3, last term": ("+ (b - z0) * 2 * (-2 * mu * z0 + 2 * L + 2 * e1).exp())", ")"),
    "(S27): eps_4, last term": ("+ rest * 2 * (-2 * (mu * b", "+ 0 * rest * 2 * (-2 * (mu * b"),
    "(S27): eps_j / 2": ("ej = self.ej = up((eY / mu + eZ / nu) / 2)", "ej = self.ej = up((eY / mu + eZ / nu) / 4)"),
    "(S27): eps_m without 4 eps_j": ("+ e3 + e4 + 4 * ej)", "+ e3 + e4)"),
    "(S29): l on the right": ("v = self.mu * b * y - lam(self.mu, b * pos(1 - y)) - self.em", "v = self.mu * b * y - self.em"),
    "(S29): slope on the right": ("v = self.mu * b * y - lam", "v = self.nu * b * y - lam"),
    "(S29): j_+ on the left": ("v = self.nu * b * (y - self.iota)", "v = self.nu * b * (y - self.iota / 2)"),
    "(S29): l on the left": ("- self.iota) - lam(self.mu, b * pos(per - 1 - y)) - self.em", "- self.iota) - self.em"),
    "(S29): positions modulo h": ("for i in (-n - 1, -n, -n + 1):", "for i in (-n,):"),
    "eps_kappa": ("self.ek = up(2 * (-2 * W0).exp())", "self.ek = up(2 * (-4 * W0).exp())"),
    "K_-": ('K_m = cum(cells[1], 1, lambda c: half * c["g"]', 'K_m = cum(cells[1], 1, lambda c: half * half * c["g"]'),
    "K(s), factor": ('lambda c: half * c["g_"] * up(other(c))', 'lambda c: half * half * c["g_"] * up(other(c))'),
    "tau_*: start of the inner integral": ('up(c["G"] + inner)', 'c["G"]'),
    "(S35): d_0 without K_-": ("d0 = (h + 2 * K_m) / (1 - ek)", "d0 = h / (1 - ek)"),
    "(S35): 4 K for s > 0": ('c["D"] = big(d0 + 2 * x + 4 * K, d0', 'c["D"] = big(d0 + 2 * x, d0'),
    "(S35): 2 s for s > 0": ('c["D"] = big(d0 + 2 * x + 4 * K, d0', 'c["D"] = big(d0 + 4 * K, d0'),
    "(S35): G for s < 0": ("big(d0 * (1 + G) - 2 * x + 4 * K, 2 * x)", "big(d0 - 2 * x + 4 * K, 2 * x)"),
    "(S35): f": ("factor = up((1 + (1 + GL) / (2 * (1 - ek))) * tau)", "factor = up(tau / 10)"),
    "(S37): first bound": ("r = D * g / 2", "r = D * g / 4"),
    "(S37): second bound": ("arb.min(r, (-2 * m).exp() / arb(T0))", "arb.min(r, (-3 * m).exp() / arb(T0))"),
    "(S39): R_0 without the tails": ('up((-2 * c["m_"]).exp()), cells) + tail))', 'up((-2 * c["m_"]).exp()), cells)))'),
    "(S39): R_0, factor 2.24": ("R0 = up(2 * WMAX * b", "R0 = up(WMAX * b"),
    "(S39): z_0, tau_* b": ("((B.eta_psi + R0) / mu + WMAX * b * tau)", "((B.eta_psi + R0) / mu)"),
    "(S39): z_1, 3.12 b": ("(2 + WMAX) * b + Kst", "WMAX * b + Kst"),
    "(S39): z_1, K_*": ("(2 + WMAX) * b + Kst", "(2 + WMAX) * b"),
    "(S39): 2 + Gamma_*": ("sy1 = up((2 + Gam) *", "sy1 = up((1 + Gam) *"),
    "(S42): phi_1": ("(8 * m + 1) * (-2 * m).exp()", "(2 * m + 1) * (-2 * m).exp()"),
    "(S42): phi_0": ("2 * phi0(m) / arb(T0)", "phi0(m) / arb(T0)"),
    "(S42): g_1": ('arb.min(arb("0.77"), 8 *', 'arb.min(arb("0.77"), 4 *'),
    "(S42): the part with z_0": ("return up(first + second * sy0), up(second * sy1)", "return up(first), up(second * sy1)"),
    "(S44): Q": ("rough = up(Dmax * (", "rough = up(0 * Dmax * ("),
    "(S44): J": ("jump = (zero, up((2 * b + 2) * Dmax))", "jump = (zero, zero)"),
    "(S44): factor 2 of the denominator": ("half_mass = lo(2 * (1 - ek))", "half_mass = lo(4 * (1 - ek))"),
    "(S44): 1 + G": ('Y = up(Y0 * (1 + c["G"]) + c["FL%d" % k]', 'Y = up(Y0 + c["FL%d" % k]'),
    "(S44): F_*": ('Y = up(Y0 * (1 + c["G"]) + c["FL%d" % k]', 'Y = up(Y0 * (1 + c["G"])'),
    "(S45): only one of the two lags": ('* (c["N_"] + c["Np"]), rows) / h)', '* c["N_"], rows) / h)'),
    "(S45): M_i / 2": ('up((c["F"][k] + c["g"] * Y) / 2)', 'up((c["F"][k] + c["g"] * Y) / 4)'),
    "(S45): hat e without T_+": ("hat_e = up(top_T * nu * total", "hat_e = up(top_T * total"),
    "(S46): theta without the tails": ("+ tail))\n    need(e < 0.5", "))\n    need(e < 0.5"),
    "(S46): theta, factor 2 T_+": ("tiny = up(2 * ek + 2 * nu * (", "tiny = up(2 * ek + nu * ("),
    "(S47)": ("dbar = up(top_T**2 * (1 + e) / (1 - tiny / 2))", "dbar = up(top_T**2 / 2)"),
    "(S48): without z_0": ("WMAX * b) + sy0) * up(sech2", "WMAX * b)) * up(sech2"),
    "(S48): one lag only": ("lag = hull(one, B.per - 1)", "lag = one"),
    "(S49): without delta (...)": ("+ E2[0] + dbar * (A[1] / (1 - e) + E2[1]))", "+ E2[0])"),
    "(S49): right-hand side": ("right = lo((1 - dbar) / 2 * (2 - tiny - hat_e))", "right = lo((1 - dbar) / 2 * (2 - tiny))"),
}


def run(item):
    name, (old, new) = item
    if source.count(old) != 1:
        return name, "the text to be replaced occurs %d times" % source.count(old)
    folder = tempfile.mkdtemp(dir=here)
    try:
        os.mkdir(os.path.join(folder, "tests"))
        open(os.path.join(folder, "check_near_one_tail.py"), "w", encoding="utf-8").write(source.replace(old, new))
        env = dict(os.environ, PYTHONPATH=os.pathsep.join([os.path.join(here, q) for q in ("..", "../../code_extension", "../../code_extension/tests")] + [os.environ.get("PYTHONPATH", "")]))
        answers = []
        for test, args, mark in (("recompute_near_tail.py", ["1", "0"], "WRONG"), ("compare_near_tail.py", ["0", "1"], "VIOLATED"), ("recompute_near_tail.py", ["1", "0", "1200"], "WRONG")):
            if len(args) == 3 and not all(x.endswith("nothing") for x in answers):
                break  # the comparison with a finer grid is made only if the first two tests have not noticed anything
            for file in (test, "orbit_w.py"):
                shutil.copy(os.path.join(here, file), os.path.join(folder, "tests"))
            r = subprocess.run([sys.executable, test, *args], cwd=os.path.join(folder, "tests"), capture_output=True, text=True, env=env)
            lines = [" ".join(line.split()) for line in r.stdout.split("\n")[:-2] if mark in line]
            last = r.stderr.strip().split("\n")[-1]
            if "ArithmeticError" in last:
                answers.append("the program stops: " + last.split("Error: ")[-1][:70])
                break
            answers.append("%s: %d lines, e.g. %s" % (test, len(lines), lines[0][:60]) if lines else test + (": nothing" if "Error" not in last else " fails: " + last[:80]))
        return name, ("found      " if not all(x.endswith("nothing") for x in answers) else "NOT FOUND  ") + " | ".join(answers)
    finally:
        shutil.rmtree(folder)


if __name__ == "__main__":
    items = [item for item in PLANTS.items() if len(sys.argv) < 3 or sys.argv[2] in item[0]]
    found = 0
    with ThreadPoolExecutor(int(sys.argv[1])) as pool:
        for name, result in pool.map(run, items):
            found += result.startswith("found")
            print("%-38s %s" % (name, result), flush=True)
    print("%d planted errors, %d found" % (len(items), found))
