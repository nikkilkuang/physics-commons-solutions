"""Join both A4 shift covers and check the divided derivative algebra."""
from collections import Counter
from fractions import Fraction
from itertools import product
import json
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parent / "data" / "a4_local_shears"


def read(name):
    return json.loads((ROOT / name).read_text())


def run():
    first, second = Counter(), Counter()
    depths, samples = [], []
    for p, i, m in product((2, 3), range(352, 372), (1, 2)):
        v = read(f"cover_{p}_{i}_256_{m}_20.json")
        assert (v["rank"], v["bin"], v["den"], v["sum"], v["inner"], v["cut"]) == (p, i, 256, m, 20, 5)
        t = Counter(v["counts"])
        assert not v["open"] and set(t) <= {
            "empty", "short_primal", "short_dual", "vertical", "split",
            "negative_curvature_or_gradient", "nonzero_gradient", "equal_constraint", "four_equal"}
        assert v["visits"] == sum(t.values()) - t["vertical"]
        assert 2*t["split"] + t["equal_constraint"] + 1 == sum(t.values())
        first.update(t)
        depths.append(v["depth"])
    primary = sum(first.values()) - first["vertical"]
    parts = {tuple(map(len, x.split(" "))) for x in
             ("1" + "".join((" " if flag else "") + "1" for flag in flags)
              for flags in product((False, True), repeat=4))}
    assert len(parts) == 16
    for p, i in product((2, 3), range(276, 291)):
        v = read(f"composition_{p}_{i}_24.json")
        assert (v["rank"], v["lo"], v["hi"], v["inner"]) == (p, f"{i}/200", f"{i+1}/200", 24)
        assert len(v["records"]) == 32
        assert {(tuple(r["parts"]), r["total"]) for r in v["records"]} == set(product(parts, (1, 2)))
        n = 0
        for r in v["records"]:
            t = Counter({k: a for k, a in r["tree"].items() if k != "depth"})
            assert set(t) <= {"split", "sum_or_order", "short", "symmetry", "vertical", "angular_gradient", "negative_second"}
            assert sum(t.values()) == 2*t["split"] + 1
            second.update(t)
            n += sum(t.values())
        assert v["nodes"] == n
    qlo, qhi = Fraction(69, 50), Fraction(14523, 10000)
    assert 5*qlo**4/16 < Fraction(73, 64)
    assert Fraction(352, 256) <= qlo and qhi < Fraction(372, 256)
    assert Fraction(276, 200) <= qlo and qhi < Fraction(291, 200)
    masses = read("poisson_masses.json")["rows"]
    assert len(masses) == 155 and sum(z["multiplicity"] for z in masses) == 6750
    w = sp.Symbol("w", nonzero=True)
    for d in range(1, 17):
        sinc = sum(w**k for k in range(1-d, d, 2))
        assert sp.expand((w - 1/w)*sinc - (w**d - w**(-d))) == 0
    for g in read("gradient_checks.json"):
        e = max(abs(a - b) for a, b in zip(g["theta_gradient"], g["fourier"], strict=True))
        assert e == g["difference"] and e < 1.74e-9
        samples.append(e)
    assert len(samples) == 6
    out = dict(primary_cases=80, primary_visits=primary, primary_max_depth=max(depths),
               primary_counts=first, secondary_files=30, secondary_cases=960,
               secondary_visits=sum(second.values()), secondary_counts=second,
               frequency_classes=len(masses), frequencies=sum(z["multiplicity"] for z in masses),
               gradient_max_difference=max(samples))
    (ROOT/"joined.json").write_text(json.dumps(out, indent=2)+"\n")
    print(json.dumps(out))


if __name__ == "__main__":
    run()
