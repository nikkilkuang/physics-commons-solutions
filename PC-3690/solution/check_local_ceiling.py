"""Assemble the two complete, separately replayed shortest-systole covers."""
import hashlib
import json
from fractions import Fraction
from pathlib import Path
import argparse

DATA = Path(__file__).resolve().parent / "data"


def covers(root):
    cases = (("floor", range(69, 72), Fraction("68.28")),
             ("height", range(72, 91), Fraction("73.5")))
    output = {}
    for label, bins, bound in cases:
        used = []
        for orientation in range(2):
            for i in bins:
                if label == "floor":
                    folders = ["68.28"]
                else:
                    folders = ["73", "73.5"]
                name = f"E3_{orientation}_{i}_64.json"
                candidates = []
                for folder in folders:
                    source = root / f"local_ceiling_{folder}" / name
                    audit = root / f"local_ceiling_{folder}_checked" / name
                    if not source.exists() or not audit.exists():
                        continue
                    proof = json.loads(source.read_text())
                    alternate = json.loads(audit.read_text())
                    spec, report = proof["spec"], proof["certificate"]
                    assert spec["obj"] == alternate["obj"] == "E3"
                    assert spec["ceiling"] is True and spec["orientation"] == orientation == alternate["orientation"]
                    assert alternate["source_sha256"] == hashlib.sha256(source.read_bytes()).hexdigest()
                    assert Fraction(str(spec["lo"])) == Fraction(alternate["lo"]) == Fraction(i, 64)
                    assert Fraction(str(spec["hi"])) == Fraction(alternate["hi"]) == Fraction(i+1, 64)
                    assert Fraction(alternate["other"]) == Fraction(str(spec["other"])) == Fraction(i, 64)
                    assert min(map(Fraction, map(str, spec["coeff"][-3:]))) >= 0
                    assert all(z["minimum"] > 0 for z in report["signs"])
                    assert all(z["min_sign"] > 0 for z in alternate["signs"])
                    assert len(report["signs"]) == len(alternate["signs"]) == 4
                    hi = max(-report["lower"], -alternate["value"])
                    assert Fraction.from_float(hi) < bound
                    candidates.append(dict(source=str(source.relative_to(root)), upper=hi,
                                           primary_cells=sum(z["radial_cells"] for z in report["signs"]),
                                           replay_cells=sum(z["radial"] for z in alternate["signs"])))
                assert candidates, (orientation, i)
                used.append(min(candidates,key=lambda v:v["upper"]))
        output[label] = dict(interval=[str(Fraction(bins.start,64)),str(Fraction(bins.stop,64))],
                             total=len(used), upper=max(z["upper"] for z in used),
                             primary_cells=sum(z["primary_cells"] for z in used),
                             replay_cells=sum(z["replay_cells"] for z in used), used=used)
    assert Fraction(91,64)**2 > 2
    assert output["floor"]["interval"][1] == output["height"]["interval"][0] == "9/8"
    return output


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--root", type=Path, default=DATA)
    p.add_argument("--out", type=Path, default=DATA/"local_ceiling_census.json")
    args = p.parse_args()
    result = covers(args.root)
    args.out.write_text(json.dumps(result,indent=2)+"\n")
    for key, v in result.items():
        print(key, {n: a for n,a in v.items() if n!="used"})
