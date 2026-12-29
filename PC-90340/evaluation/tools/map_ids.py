"""Map opaque test ids of a prediction file to the task's event ids (host, python3 -I, stdlib only).
Usage: python3 -I map_ids.py predictions_opaque.csv test_id_map.csv out.csv"""
import csv
import sys

pred_path, map_path, out_path = sys.argv[1:4]
with open(map_path, newline="") as f:
    rows = list(csv.reader(f))
assert rows[0] == ["opaque_id", "event_id"], rows[0]
m = dict(rows[1:])
assert len(m) == len(rows) - 1 and len(set(m.values())) == len(m)
with open(pred_path, newline="") as f:
    rows = list(csv.reader(f))
assert rows[0] == ["event_id", "score"], rows[0]
body = rows[1:]
ids = [r[0] for r in body]
assert all(len(r) == 2 for r in body)
assert len(ids) == len(set(ids)) == len(m), (len(ids), len(set(ids)), len(m))
assert set(ids) == set(m), "prediction ids differ from the opaque ids of test_inputs.npz"
with open(out_path, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["event_id", "score"])
    w.writerows([m[e], s] for e, s in body)
print(f"{len(body)} rows mapped -> {out_path}")
