"""Join the two complete unequal-frame traversals and check the saved partitions."""
from collections import Counter
import gzip
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent / "data" / "frame_projective"


def census():
    expected = set(range(612))
    primary = ROOT / "certificates"
    replay = ROOT / "replay"
    for folder in (primary, replay):
        assert {int(f.stem) for f in folder.glob("*.json")} == expected
    assert {int(f.name.split(".")[0]) for f in primary.glob("*.bin.gz")} == expected
    count = Counter()
    depth = denominator = 0
    for i in sorted(expected):
        stem = f"{i:03d}"
        p = json.loads((primary / (stem + ".json")).read_text())
        r = json.loads((replay / (stem + ".json")).read_text())
        assert p["index"] == r["index"] == i
        assert p["stop"] == 0 and r["first_failed"] == -1
        assert p["nodes"] == r["nodes"] == 2*r["leaves"]-1
        assert p["single"] + p["mixed"] == r["leaves"]
        raw = gzip.decompress((primary / (stem + ".bin.gz")).read_bytes())
        codes = np.frombuffer(raw, np.uint8)
        assert len(codes) == r["nodes"] and codes.max() <= 105
        leaf = codes == 0
        assert int(leaf.sum()) == r["leaves"]
        # A preorder traversal uses one outstanding slot per node. A split
        # creates two child slots, and a leaf creates none.
        slots = 1 + np.cumsum(np.where(leaf, -1, 1), dtype=np.int64)
        assert slots[-1] == 0 and slots[:-1].min() >= 1
        count.update(pieces=1, nodes=p["nodes"], leaves=r["leaves"],
                     primary_single=p["single"], primary_mixed=p["mixed"],
                     replay_mixed=r["multi"], replay_weights=r["weights"])
        depth = max(depth, p["depth"])
        denominator = max(denominator, r["highest_denominator"])
    domain = json.loads((ROOT / "domain_check.json").read_text())
    assert count["pieces"] == domain["simplices"] == len(expected)
    out = dict(count, maximum_depth=depth, largest_vertex_denominator=denominator,
               facet_vertices=domain["facet_vertices"])
    print(out)
    (ROOT / "census.json").write_text(json.dumps(out, indent=2) + "\n")


if __name__ == "__main__":
    census()
