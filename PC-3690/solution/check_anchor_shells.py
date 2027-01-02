"""Recompute both comparison levels by exact Gauss enumeration and packing tails."""
from pathlib import Path
import json

import sympy as sp
from flint import arb, ctx

from certify import calculate, integer_multiple, lattices


def run():
    ctx.prec = 192
    directory = Path(__file__).resolve().parent / "data" / "marked_tree"
    plucker = json.loads((directory / "comparison_anchors.json").read_text())["levels"]
    basis = lattices()["D5"]
    gram = basis.T * basis
    dual = integer_multiple(gram.inv())
    assert abs(basis.det()) == 2
    assert all(sum(basis[:, i]) % 2 == 0 for i in range(5))
    assert sp.simplify(dual * gram) == (dual * gram)[0, 0] * sp.eye(5)
    names = ("D5", "D5dual")
    forms = {}
    for label, (a, b) in zip(names, ((gram, dual), (dual, gram)), strict=True):
        physical = calculate([(a, []), (b, [])], [], 24, 14)
        for key in ("E1", "E3", "Wilson"):
            other = arb(plucker[label][key])
            value = arb(physical[key][0])
            assert other.overlaps(value) and value.rad() < arb("1e-18")
        forms[label] = physical
    gaps = {}
    for key, (i, j) in (("E3", (0, 1)), ("Wilson", (1, 0))):
        value = arb(forms[names[i]][key][0]) - arb(forms[names[j]][key][0])
        assert value > 0
        gaps[key] = str(value)
    out = dict(vector=24, area=14, forms=forms, gaps=gaps)
    (directory / "comparison_anchor_shells.json").write_text(json.dumps(out, indent=2) + "\n")
    print(gaps, flush=True)


if __name__ == "__main__":
    run()
