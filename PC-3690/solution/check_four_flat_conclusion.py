"""Join every rational four-dimensional root to its audited leaf decisions."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import gzip
import json


DATA = Path(__file__).resolve().parent / "data"
DIR = DATA / "four_flat_minima"


def get(p):
    raw = p.read_bytes()
    return json.loads(gzip.decompress(raw) if p.suffix == ".gz" else raw)


def cover(rows):
    decisions = {r[0]: r[1:] for r in rows}
    assert len(decisions) == len(rows)
    prefixes = {k[:i] for k in decisions for i in range(len(k))}
    assert not prefixes.intersection(decisions)
    full, pending = set(), [""]
    while pending:
        key = pending.pop()
        assert key not in full
        full.add(key)
        if key not in decisions:
            assert key in prefixes
            pending.extend((key+"0", key+"1"))
    assert set(decisions) <= full and len(full) == 2*len(decisions)-1
    return decisions


def run():
    dom = get(DIR / "domains.json")
    low = get(DIR / "weakest.json")
    cats = get(DATA / "strata_catalogue.json")
    census = get(DIR / "replay" / "census_all.json")
    selected = []
    tallies = Counter()
    leaves = patches = visits = 0
    assert len([r for r in cats if r["dim"] == 4]) == 37
    assert dom["split"] == 21 and len(dom["other"]) == 8
    for i, r in enumerate(dom["nonsplit_flats"]):
        m = get(DIR/f"manifest_{i}.json.gz")
        assert m["id"] == r["id"] and m["i"] == i
        partition = cover(m["rows"])
        count = Counter(v[0] for v in partition.values())
        assert dict(count) == census["manifests"][str(i)]
        maps = {k: v[1:] for k,v in partition.items() if v[0] == "patch"}
        expected = {(k or "root") for k in maps}
        assert expected == {f.name[:-8] for f in (DIR/f"flat_{i}").glob("*.json.gz")}
        assert expected == {f.stem for f in (DIR/"replay"/f"flat_{i}").glob("*.json")}
        tested = Counter()
        kinds = {}
        own = 0
        for k, box in maps.items():
            src = DIR/f"flat_{i}"/((k or "root")+".json.gz")
            z = get(src)
            check = get(DIR/"replay"/f"flat_{i}"/((k or "root")+".json"))
            assert check["source_sha256"] == sha256(src.read_bytes()).hexdigest()
            assert check["head"] == z["head"] == k and check["i"] == z["i"] == i and z["box"] == box
            actual = cover(z["records"])
            tally = Counter(v[0] for v in actual.values())
            assert dict(tally) == z["tally"] == check["tally"] and "open" not in tally
            assert 2*len(actual)-1 == z["nodes"] == check["nodes"]
            for loc, v in actual.items():
                kind = v[0]
                if kind in ("gradient","mean","mirror"):
                    g = min(map(abs, v[2]))
                elif kind in ("scale_curvature","shear_curvature","indefinite"):
                    g = -v[2]
                else:
                    continue
                assert g > 0 and check["weakest"][kind][0] > 0
                if kind not in kinds or g < kinds[kind][0]:
                    kinds[kind] = (g, [(k,loc)])
                elif g == kinds[kind][0]:
                    kinds[kind][1].append((k,loc))
            tested.update(tally)
            own += check["nodes"]
        samples = [v for v in low if v["family"] == i]
        assert len(samples) == len(kinds) and set(kinds) == {v["kind"] for v in samples}
        for v in samples:
            value, ties = kinds[v["kind"]]
            assert v["original"] == value and (v["head"],v["path"]) in ties
            assert v["directed_min"] > 0 and v["pieces"] == sum(v["depth"].values()) and v["cut"] == [15,6.5]
        selected.append(dict(family=r["id"], patches=len(maps), visits=own, leaves=sum(tested.values()),
                             directed_tests=len(samples), tally=dict(tested)))
        patches += len(maps)
        visits += own
        leaves += sum(tested.values())
        tallies.update(tested)
    assert patches == census["patches"] and visits == census["nodes"]
    assert 2*leaves-patches == visits and dict(tallies) == census["patch_leaves"]
    out = dict(families=selected, patches=patches, visits=visits, leaves=leaves,
               tests=len(low), pieces=sum(v["pieces"] for v in low),
               weakest=min(v["directed_min"] for v in low), tallies=dict(tallies))
    (DIR/"complete.json").write_text(json.dumps(out, indent=2)+"\n")
    print({k:v for k,v in out.items() if k != "families"},flush=True)


if __name__ == "__main__":
    run()
