"""Reading events.

Only allowed inputs (task.md section 4) leave this module: the two hit patterns, the pulse features, the pattern sums and the
summed hit waveform of the S2. The event_id is returned separately and is used for bookkeeping only (output table, manifest)."""
import os
import numpy as np

FIELDS = ("hits_bot", "hits_top", "ppeakS1", "ppeakS2", "pbot", "ptop")
SOURCES = (("ER.npz", 0), ("NR500.npz", 1))     # training files and their class label (training target only)


def read_inputs(path):
    """Ids and per-event inputs of one .npz file in the layout of reference/convert.py."""
    with np.load(path) as d:
        ev = {name: np.asarray(d[name], np.float64) for name in FIELDS}
        ev["s2_hits"] = np.asarray(d["s2_hits"], np.float64)            # all waveforms, concatenated
        ev["s2_hits_off"] = np.asarray(d["s2_hits_off"], np.int64)      # start of every waveform
        try:
            ids = d["event_id"].astype(str)
        except ValueError:
            raise SystemExit(f"{path}: event_id must be an array of strings, bytes or integers (not of Python objects)")
    return ids, ev


def without_nonfinite(ev):
    """Marks the events with a NaN or infinite input and replaces all their inputs by zeros. Returns (events, marks)."""
    bad = np.zeros(len(ev["pbot"]), bool)
    for name in FIELDS:
        bad |= ~np.isfinite(ev[name]).reshape(len(bad), -1).all(1)
    sample = np.flatnonzero(~np.isfinite(ev["s2_hits"]))
    bad[np.searchsorted(ev["s2_hits_off"], sample, side="right") - 1] = True
    if not bad.any():
        return ev, bad
    out = {name: np.where(bad.reshape((-1,) + (1,) * (ev[name].ndim - 1)), 0.0, ev[name]) for name in FIELDS}
    out["s2_hits"] = np.where(np.repeat(bad, np.diff(ev["s2_hits_off"])), 0.0, ev["s2_hits"])
    out["s2_hits_off"] = ev["s2_hits_off"]
    return out, bad


def select(ev, k):
    """Events k (boolean mask or index array) of a set, waveforms included."""
    k = np.asarray(k)
    index = np.flatnonzero(k) if k.dtype == bool else k
    out = {name: ev[name][index] for name in FIELDS}
    first, last = ev["s2_hits_off"][index], ev["s2_hits_off"][index + 1]
    pieces = [ev["s2_hits"][a:b] for a, b in zip(first, last)]
    out["s2_hits"] = np.concatenate(pieces) if len(index) else np.zeros(0)
    out["s2_hits_off"] = np.concatenate([[0], np.cumsum(last - first)]).astype(np.int64)
    return out


def concat(sets):
    out = {name: np.concatenate([ev[name] for ev in sets]) for name in FIELDS}
    out["s2_hits"] = np.concatenate([ev["s2_hits"] for ev in sets])
    lengths = np.concatenate([np.diff(ev["s2_hits_off"]) for ev in sets])
    out["s2_hits_off"] = np.concatenate([[0], np.cumsum(lengths)]).astype(np.int64)
    return out


def read_training(data_dir, manifest):
    """Events listed in the manifest, from the public training files, in file order. Returns ids, inputs, label (1 = NR)."""
    with open(manifest) as f:
        wanted = {line.strip() for line in f if line.strip()}
    ids, sets, labels = [], [], []
    for name, label in SOURCES:
        file_ids, ev = read_inputs(os.path.join(data_dir, name))
        k = np.array([e in wanted for e in file_ids])
        ids.append(file_ids[k])
        sets.append(select(ev, k))
        labels.append(np.full(int(k.sum()), label))
    ids = np.concatenate(ids)
    if len(ids) != len(wanted):
        raise SystemExit(f"manifest lists {len(wanted)} events, {len(ids)} found in {data_dir}")
    return ids, concat(sets), np.concatenate(labels)
