"""Mock prediction file: validation events in the layout of reference/convert.py with the classes mixed, the rows shuffled and
opaque ids, i.e. what the evaluator's level-1 rerun passes to predict.py. Used to test predict.py only.

Usage: python make_mock.py --data /data/public --out DIR [--seed 1000]
Writes DIR/mock_input.npz, DIR/mock_input_other_order.npz (same events and ids, another row order), DIR/mock_input_part.npz (a
random 30 % of the rows) and DIR/mock_key.csv (opaque id, event_id)."""
import argparse
import csv
import json
import os
import numpy as np

ROWS = ("hits_bot", "hits_top", "ppeakS1", "ppeakS2", "pbot", "ptop")
WAVES = (("s1_raw", "s1_off"), ("s2_raw", "s2_off"), ("s1_hits", "s1_hits_off"), ("s2_hits", "s2_hits_off"))


def take(sets, src, row):
    """Rows `row` of the files `src`, in this order, as one set of arrays."""
    out = {n: np.stack([sets[s][n][r] for s, r in zip(src, row)]) for n in ROWS}
    for wave, offset in WAVES:
        pieces = [sets[s][wave][sets[s][offset][r]:sets[s][offset][r + 1]] for s, r in zip(src, row)]
        out[wave] = np.concatenate(pieces)
        out[offset] = np.concatenate([[0], np.cumsum([len(p) for p in pieces])]).astype(np.int64)
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--data", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--seed", type=int, default=1000)
    a = p.parse_args()
    rng = np.random.default_rng(a.seed)
    with open(os.path.join(a.data, "split.json")) as f:
        validation = set(json.load(f)["validation"])
    sets = [dict(np.load(os.path.join(a.data, name))) for name in ("ER.npz", "NR500.npz")]
    src, row = [], []
    for s, d in enumerate(sets):
        k = np.flatnonzero([e in validation for e in d["event_id"].astype(str)])
        src.append(np.full(len(k), s))
        row.append(k)
    src, row = np.concatenate(src), np.concatenate(row)
    order = rng.permutation(len(src))
    src, row = src[order], row[order]
    ids = np.array(["%016x" % v for v in rng.choice(2 ** 60, len(src), replace=False)])
    os.makedirs(a.out, exist_ok=True)
    np.savez(os.path.join(a.out, "mock_input.npz"), event_id=ids, **take(sets, src, row))
    other = rng.permutation(len(src))
    np.savez(os.path.join(a.out, "mock_input_other_order.npz"), event_id=ids[other], **take(sets, src[other], row[other]))
    part = rng.permutation(len(src))[:int(0.3 * len(src))]
    np.savez(os.path.join(a.out, "mock_input_part.npz"), event_id=ids[part], **take(sets, src[part], row[part]))
    with open(os.path.join(a.out, "mock_key.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["opaque_id", "event_id"])
        w.writerows([i, sets[s]["event_id"][r]] for i, s, r in zip(ids, src, row))
    print(len(ids), "events written to", a.out)


if __name__ == "__main__":
    main()
