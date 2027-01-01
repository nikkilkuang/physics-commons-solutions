"""Test (not a step of the proof): errors planted in certify_family.py must be noticed by the program itself, by sample_cells.py, by sample_increments.py or by recompute_curve.py.

python3 plant_curve.py PROCESSES [NAME]"""
import os, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

here = os.path.dirname(os.path.abspath(__file__))
source = open(os.path.join(here, "..", "certify_family.py")).read()
PLANTS = {
    "(3.3): sign of the cubic term": ("+ self.p + self.d * q - self.c * r", "+ self.p + self.d * q + self.c * r"),
    "(3.3): factor 2 of d_jlm": ("c1, c2 = (a + b) * self.oo + 2 * (a * self.ov)", "c1, c2 = (a + b) * self.oo + (a * self.ov)"),
    "(3.5): kappa missing": ("return t + self.kappa * (", "return t + (1 / 2) * self.kappa * ("),
    "(3.6): 2 o v in A, j odd": ("c * (s * (oo + 2 * ov) + ss * vv)", "c * (s * (oo + ov) + ss * vv)"),
    "(3.6): 2 in B, j even": ("0: d * (s * (a + b)) - 2 * (c", "0: d * (s * (a + b)) - 1 * (c"),
    "(3.7): factor 1 - c": ("z2 = (1 - x.c.c[0]) * acb(2, -1) / 5", "z2 = acb(2, -1) / 5"),
    "(3.14): factor 24": ("self.bound(mul(arb(24), ", "self.bound(mul(arb(1), "),
    "(3.14): nodes only": ('return up(arb("2.69") * self.nodes + arb("0.000515") * (self.T4 + arb("1.64") * self.R4))', "return up(self.nodes)"),
    "(ii): derivatives / 8": ("(zero + DT / 2 + DR / 2) * UP", "(zero + DT / 8 + DR / 8) * UP"),
    "(ii): no radii": ("E = absA @ (self.R + ", "E = absA @ (0 * self.R + "),
    "(ii): rows |k| > N missing": ("self.high = np.concatenate([tail, high]) * UP + 1e-300", "self.high = 0 * np.concatenate([tail, high]) + 1e-300"),
    "(3.15): tau - tau_m only": ("(abs(P.tau.c[0] - self.tau_m) + (1 + 2 * du", "(abs(P.tau.c[0] - self.tau_m) + 0 * (1 + 2 * du"),
    "(3.16): without delta": ("dl = self.dl = self.kap * E / W_TAU", "dl = self.dl = 0 * E / W_TAU"),
    "(3.16): K / 10": ("return largest(out)", "return largest(out) / 10"),
    "(3.17): K_T / 20": ("vtau, vs, y = up(abs(v.tau.c[1])), up(abs(v.s.c[1])), v.z.c[1]", "vtau, vs, y = up(abs(v.tau.c[1])) / 20, up(abs(v.s.c[1])) / 20, mul(v.z.c[1], arb(1) / 20)"),
    "(3.18): without h_T": ("rho = up((h_T + self.M * inc.tangent(v))", "rho = up((self.M * inc.tangent(v))"),
    "(3.13): E / 3 -> E / 4": ("self.z, self.zu = (O, V), (O + E / 3, V + E / 2)", "self.z, self.zu = (O, V), (O + E / 4, V + E / 2)"),
    "(3.17): without Delta W": ("(self.d * self.taumax + kap * vtau, self.d * E / W_TAU)", "(self.d * self.taumax + kap * vtau, arb(0))"),
    "(3.19): without Delta_y": ("need(D - dy - arb(\"1.1\") * F1 * da > 0", "dy = arb(0)\n        need(D - dy - arb(\"1.1\") * F1 * da > 0"),
    "(3.19): l(1) missing": ("X = a - log_quotient(c) + eps", "X = a - 1 + eps"),
    "(3.20): error / 1000": ("2.0**-53 * (2 * n + 16) * 2 * abs(self.M)", "2.0**-63 * (2 * n + 16) * 2 * abs(self.M)"),
}


def run(item):
    name, (old, new) = item
    if source.count(old) != 1:
        return name, "the text to be replaced occurs %d times" % source.count(old)
    folder = tempfile.mkdtemp(dir=here)
    try:
        os.mkdir(os.path.join(folder, "tests"))
        open(os.path.join(folder, "certify_family.py"), "w").write(source.replace(old, new))
        for file in ("family_fourier.py", "check_tail_family.py"):
            shutil.copy(os.path.join(here, "..", file), folder)
        for file in ("sample_cells.py", "sample_increments.py", "recompute_curve.py", "compare_tail.py"):
            shutil.copy(os.path.join(here, file), os.path.join(folder, "tests"))
        answers, found = [], False
        for command in (["sample_cells.py", "1", "quick"], ["sample_increments.py", "quick"], ["recompute_curve.py", "1", "quick"]):
            try:
                r = subprocess.run([sys.executable, *command], cwd=os.path.join(folder, "tests"), capture_output=True, text=True, timeout=400)
            except subprocess.TimeoutExpired:
                answers.append(command[0] + ": no cell verified in 400 s")
                found = True
                continue
            if r.returncode == 0:
                answers.append(command[0] + ": nothing")
                continue
            last = r.stdout.strip().split("\n")
            stop = [l for l in r.stderr.split("\n") if "NOT VERIFIED" in l]
            if stop:
                answers.append("the program stops: " + stop[-1][stop[-1].find("NOT VERIFIED") :][:60])
            elif "Traceback" in r.stderr:  # the changed program is not a valid program: no result
                return name, "INVALID: " + r.stderr.strip().split("\n")[-1]
            elif "recompute" in command[0]:
                names = [" ".join(l.split()[:2]).rstrip(":") if "margin" in l else l.split("  ")[1] for l in last if "<--" in l]
                names += ["(3.9) does not follow"] * any("do not follow" in l for l in last)
                answers.append("recompute_curve.py: " + "; ".join(dict.fromkeys(names)))
            elif "increments" in command[0]:
                answers.append("sample_increments.py: " + "; ".join(l.split("  ")[0] for l in last if any(float(x) > 1 for x in l.split(":")[1].split())))
            else:
                answers.append("sample_cells.py: largest quotients " + " ".join(r.stdout.split("largest quotients")[1].split("]")[0].split()) + "]")
            found = True
        return name, ("found      " if found else "NOT FOUND  ") + " | ".join(answers)
    finally:
        shutil.rmtree(folder)


if __name__ == "__main__":
    if len(sys.argv) > 2:  # only the errors whose names contain the given text
        PLANTS = {name: p for name, p in PLANTS.items() if sys.argv[2] in name}
    with ThreadPoolExecutor(int(sys.argv[1])) as pool:
        for name, result in pool.map(run, PLANTS.items()):
            print("%-30s %s" % (name, result), flush=True)
