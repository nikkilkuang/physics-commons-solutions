"""Test (not a step of the proof): errors planted in certify_near_one.py must be noticed by the program itself, by recompute_near.py or by sample_near.py.

python3 plant_near.py PROCESSES [PART OF THE NAME]
Every entry replaces one formula by a wrong one; most of them make the conditions easier to satisfy."""

import os, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

here = os.path.dirname(os.path.abspath(__file__))
source = open(os.path.join(here, "..", "certify_near_one.py"), encoding="utf-8").read()
PLANTS = {
    "(S14): sign of the cubic term": ("* v) + self.p + q - r", "* v) + self.p + q + r"),
    "(S14): eta = 1/4 in the quadratic term": ("return ETA * (a * self.o) + r1", "return (1.0001 * ETA) * (a * self.o) + r1"),
    "(S14): 16 rho s^2": ("rho * (1 / ETA), rho * (1 / ETA**2)", "rho * (1 / ETA), rho * (1 / ETA)"),
    "D_x H, column tau: alpha missing": ("* v) + self.kappa * (self.p.map(f)", "* v) + arb(1) * (self.p.map(f)"),
    "D_x H, column s: factor 2": ("r1 * q1, c1 + 2 * (r2 * (s * c2))", "r1 * q1, c1 + (r2 * (s * c2))"),
    "D_x H, odd columns: 2 o v": ("{1: ETA * o + rs * v - (s * (oo + 2 * ov)", "{1: ETA * o + rs * v - (s * (oo + ov)"),
    "D_x H, even columns: factor 2": ("0: rs * (a + b) - 2 * (s * ao", "0: rs * (a + b) - 1 * (s * ao"),
    "Lambda_0 too small": ("L0 = largest([L0, total(abs(value(q, x)) for q in lagrange)])", "L0 = largest([L0, total(abs(value(q, x)) for q in lagrange[2:4])])"),
    "Lambda_1 too small": ("total(abs(value(q.derivative(), x)) for q in lagrange)", "total(abs(value(q.derivative(), x)) for q in lagrange[1:])"),
    "e_0 too small": ("up(e0 / 720)", "up(e0 / 5040)"),
    "(S18): Lambda_0 only once": ("LEB0**2 * self.nodes", "LEB0 * self.nodes"),
    "(S18): T_6 missing": ("ERR0 * (self.T6 + LEB0", "ERR0 * (0 * self.T6 + LEB0"),
    "(S18): factor 720": ("self.bound(mul(arb(720), ", "self.bound(mul(arb(1), "),
    "|A(T,R)u|: A_pq forgotten": ("for p, q in ORDERS[1:]:\n            X, n = self.As", "for p, q in []:\n            X, n = self.As"),
    "M: only A_00": ("float((self.w @ self.sup).max())", "float((self.w @ self.abs[0, 0]).max())"),
    "(ii): mixed coefficient of D": ("x.M, x.high = x.M - y.M - z.M,", "x.M, x.high = x.M - z.M,"),
    "(ii): weights 2^-(p+q)": ("* 2.0 ** -(p + q)\n        rest = 0", "* 4.0 ** -(p + q)\n        rest = 0"),
    "(ii): orders 3 and 4 missing": ("for p in range(5):\n            for q in range(5 - p):", "for p in range(3):\n            for q in range(3 - p):"),
    "(ii): Taylor remainder missing": ('parts["rest"] = rest', 'parts["rest"] = 0 * rest'),
    "(ii): remainder, one direction": ("((half, arb(0), 2), (arb(0), half, 2), (half, half, 1), (half, -half, 1))", "((half, arb(0), 1),)"),
    "(ii): rows |k| > N": ("high = self.D[p, q].high / tau_m if (p, q) in self.D else 0", "high = 0"),
    "(iii): 1/(J+1) too small": ("+ (1 + entries) / (self.J + 1)) / self.tau_m", "+ (1 + entries) / (4 * self.J + 1)) / self.tau_m"),
    "(iii): tau - tau_m": ("up((abs(P.tau.c[0] - self.tau_m) + (1 + entries) / (self.J + 1))", "up(((1 + entries) / (self.J + 1) / 2)"),
    "(iii): |A| |B| forgotten": ("self.J - self.N) for i in (0, 1)])", "self.J) for i in (0, 1)])"),
    "(iv): q without the odd-odd term": ("return ETA * a[0] * b[0] + self.r1", "return 0 * a[0] * b[0] + self.r1"),
    "(iv): q, derivative": ("return self.r1 * (a[0] * b[1] + a[1] * b[0] + a[1] * b[1])", "return self.r1 * (a[0] * b[1])"),
    "(iv): t, one even index": ("a[0] * b[0] * g[0] + a[1] * b[0] * g[0] + a[0] * b[1] * g[0] + a[0] * b[0] * g[1]", "a[0] * b[0] * g[0]"),
    "(iv): 16 rho s^2": ("s * self.few(a, b, g) + self.r2 * s * s", "s * self.few(a, b, g) + 0 * s * s"),
    "(S19): T_6 missing": ("LEB1 * LEB0 * self.nodes + ERR1 * self.T6", "LEB1 * LEB0 * self.nodes + 0 * self.T6"),
    "(S19): h_* missing": ("h_T = LEB1 * LEB0 * self.nodes + ", "h_T = 0 * self.nodes + "),
    "(S19): K_T missing": ("(h_T + self.M * Increments(self, P, E).tangent(v))", "(h_T)"),
    "(S16): sign of the even terms": ("sign, y = -((-1) ** (k // 2)), k * g", "sign, y = (-1) ** (k // 2), k * g"),
    "(S16): sign of the odd terms": ("sign, y = (-1) ** ((k - 1) // 2), k * g", "sign, y = 1, k * g"),
    "(S16): factor 16": ("/ ETA**2, (dR2 + pm", "/ ETA, (dR2 + pm"),
    "(S17): 2 omega gamma": ("dh / d + 2 * omega * h) / omega**2", "dh / d + 3 * omega * h) / omega**2"),
    "(S17): derivative of sin(k w)/w": ("(da * k * y.sinc() + a * k * k * psi(y) * dg)", "(da * k * y.sinc() + a * k * psi(y) * dg)"),
    "(viii): |u_k| <= E/(2k) too small": ("x.z.c[0][k] + ball(E / (2 * k)), x.z.c[1][k] + ball(rho / (2 * k))", "x.z.c[0][k] + ball(E / (20 * k)), x.z.c[1][k] + ball(rho / (20 * k))"),
    "(viii): radius of tau' missing": ("x.tau.c[1] + pm * rho / W_TAU", "x.tau.c[1]"),
}


def run(item):
    name, (old, new) = item
    if source.count(old) != 1:
        return name, "the text to be replaced occurs %d times" % source.count(old)
    folder = tempfile.mkdtemp(dir=here)
    try:
        os.mkdir(os.path.join(folder, "tests"))
        shutil.copy(os.path.join(here, "..", "symmetric_fourier.py"), folder)
        open(os.path.join(folder, "certify_near_one.py"), "w", encoding="utf-8").write(source.replace(old, new))
        env = dict(os.environ, PYTHONPATH=os.pathsep.join([os.path.join(here, q) for q in ("..", "../../code_extension", "../../code_extension/tests")] + [os.environ.get("PYTHONPATH", "")]))
        answers = []
        # some errors have a visible effect only in other cells: for larger alpha, where pi/2 - omega is not small, and where the values at the nodes dominate Y_0
        cells = ("5", "6") if "derivative of sin" in name else ("0,2", "2") if "(S18)" in name else ("1,2", "2")
        for test, args in (("recompute_near.py", ["1", cells[0]]), ("sample_near.py", ["1", "none", cells[1]])):
            shutil.copy(os.path.join(here, test), os.path.join(folder, "tests"))
            r = subprocess.run([sys.executable, test, *args], cwd=os.path.join(folder, "tests"), capture_output=True, text=True, env=env)
            lines = [" ".join(line.split()) for line in r.stdout.split("\n")[:-2] if "WRONG" in line or "the program stops" in line]
            last = r.stderr.strip().split("\n")[-1]
            stops = [line for line in lines if "the program stops" in line]
            if stops:
                answers.append("the program stops" + stops[0].split("the program stops")[1][:60])
                break
            answers.append("%s: %d lines, e.g. %s" % (test, len(lines), lines[0][:70]) if lines else test + (": nothing" if "Error" not in last else " fails: " + last[:80]))
        return name, ("found      " if not all(x.endswith("nothing") for x in answers) else "NOT FOUND  ") + " | ".join(answers)
    finally:
        shutil.rmtree(folder)


if __name__ == "__main__":
    items = [item for item in PLANTS.items() if len(sys.argv) < 3 or sys.argv[2] in item[0]]
    found = 0
    with ThreadPoolExecutor(int(sys.argv[1])) as pool:
        for name, result in pool.map(run, items):
            found += result.startswith("found")
            print("%-42s %s" % (name, result), flush=True)
    print("%d planted errors, %d found" % (len(items), found))
