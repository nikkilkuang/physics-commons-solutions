"""Split the converted XENON1T events (reference/convert.py output) into what the agent may see and what only the
coordinator sees.   Usage: python -I prepare_xenon1t.py <task_dir> <derived_dir> <out_prep_dir>

  public/ER.npz, public/NR500.npz   train + validation events only, same arrays as convert.py (waveform offsets rebuilt),
                                    rows in the original order, event_id as in split.json
  public/split.json                 the task's split.json with only the train and validation lists
  predict/test_inputs.npz           test + test_aux events (ER, NR500, RN) in one file, same arrays, rows shuffled and
                                    event_id replaced by an opaque id (the real id names the source file, i.e. the class)
  truth/test_id_map.csv             opaque_id -> event_id (the truth itself is the task's answer_key.csv)
"""
import csv, json, os, secrets, sys
import numpy as np

task, derived, out = sys.argv[1:4]
WAVE = {"s1_raw": "s1_off", "s2_raw": "s2_off", "s1_hits": "s1_hits_off", "s2_hits": "s2_hits_off"}
ROW = ["event_id", "hits_bot", "hits_top", "ppeakS1", "ppeakS2", "pbot", "ptop"]


def subset(d, idx):
    o = {k: d[k][idx] for k in ROW}
    for w, off in WAVE.items():
        a, b = d[off][idx], d[off][idx + 1]
        o[w] = np.concatenate([d[w][x:y] for x, y in zip(a, b)]) if len(idx) else d[w][:0]
        o[off] = np.concatenate([[0], np.cumsum(b - a)]).astype(d[off].dtype)
    return o


def concat(parts):
    o = {k: np.concatenate([p[k] for p in parts]) for k in ROW + list(WAVE)}
    for w, off in WAVE.items():
        n = np.concatenate([np.diff(p[off]) for p in parts])
        o[off] = np.concatenate([[0], np.cumsum(n)]).astype(parts[0][off].dtype)
    return o


split = json.load(open(os.path.join(task, "split.json")))
D = {k: dict(np.load(os.path.join(derived, f"{k}.npz"))) for k in ["ER", "NR500", "RN"]}
for d in D.values():
    assert set(d) == set(ROW) | set(WAVE) | set(WAVE.values()), sorted(d)
pos = {k: {e: i for i, e in enumerate(d["event_id"].astype(str))} for k, d in D.items()}
for d in ("public", "predict", "truth"):
    os.makedirs(os.path.join(out, d))

seen = set(split["train"]) | set(split["validation"])
for k in ["ER", "NR500"]:
    idx = np.array(sorted(pos[k][e] for e in seen if e.startswith(k + "/")), dtype=np.int64)
    np.savez(os.path.join(out, "public", f"{k}.npz"), **subset(D[k], idx))
    print("public", k, len(idx), "events")
pub = {k: split[k] for k in ("data_source", "unit", "train", "validation")}
pub["expected_sizes"] = {s: len(split[s]) for s in ("train", "validation")}
pub["note"] = "public copy for the offline run: the test and test_aux lists are withheld (the ids reveal the class)"
json.dump(pub, open(os.path.join(out, "public", "split.json"), "w"), indent=0)

hidden = split["test"] + split["test_aux"]
rng = np.random.default_rng(secrets.randbits(128))
order = [hidden[i] for i in rng.permutation(len(hidden))]
parts = [subset(D[e.split("/")[0]], np.array([pos[e.split("/")[0]][e]])) for e in order]
P = concat(parts)
opaque = [f"x{v:07d}" for v in rng.choice(10 ** 7, len(order), replace=False)]
P["event_id"] = np.array(opaque)
np.savez(os.path.join(out, "predict", "test_inputs.npz"), **P)
with open(os.path.join(out, "truth", "test_id_map.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["opaque_id", "event_id"]); w.writerows(zip(opaque, order))
# self-check: every hidden event's arrays equal the source row
for j in rng.choice(len(order), 200, replace=False):
    k, i = order[j].split("/")[0], pos[order[j].split("/")[0]][order[j]]
    for w, off in WAVE.items():
        assert np.array_equal(P[w][P[off][j]:P[off][j + 1]], D[k][w][D[k][off][i]:D[k][off][i + 1]])
    assert all(np.array_equal(P[r][j], D[k][r][i]) for r in ROW if r != "event_id")
print("predict", len(order), "events (test + test_aux), opaque ids; self-check passed")
