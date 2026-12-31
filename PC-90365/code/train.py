"""Trains the anomaly score from the train background only and exports it to ONNX.

  python train.py --data /data/public/train_background.npy --task /task --out <dir> --seed k

writes <dir>/model.onnx, <dir>/submission.json (track open), <dir>/budget10k/ with the same two files (track budget10k, a small student
of the same ensemble), <dir>/train_log.txt and <dir>/members.pt (PyTorch weights, only for the leave-one-group-out evaluation of
evaluate.py). Reads nothing but --data (float32 [N,57]) and, if present, <task>/check.py for its
model inspection. No network access, no signal, no test background.

Method: a multi-class network is trained to separate SM background from generic perturbations of SM background (synth.py);
the softmax gives the likelihood ratios r_f(x) = q_f(x)/p(x), averaged in log r over several networks with different random
streams. Score = log of the power mean (exponent alpha) of the r_f over the classes. See README.md.
"""
import argparse
import hashlib
import json
import os
import platform
import resource
import subprocess
import sys
import time

import numpy as np
import torch

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import data  # noqa: E402
import distill  # noqa: E402
import export  # noqa: E402
import nets  # noqa: E402
import synth  # noqa: E402
import trainlib  # noqa: E402

CFG = {
    "classes": ["A1", "A2", "A3", "O2", "O3", "S", "K", "V"],
    "net": {"d": 64, "h": 96, "top": [256, 128]},
    "members": 4,
    "alpha": 0.5,
    "weights": "group",
    "steps": 8000,
    "bs": 8192,
    "lr": 3e-3,
    "wd": 1e-4,
    "rounds": 3,
    "pool": 500_000,
    "chunks": 8,
    "student": {"net": {"d": 16, "h": 28, "top": [36, 24], "use": "ljp"}, "steps": 20_000, "rounds": 5, "pool": 200_000, "lr": 5e-3},
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--task", default="/task")
    ap.add_argument("--out", required=True)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--threads", type=int, default=4)
    ap.add_argument("--override", default="{}", help="JSON changes to CFG (development only)")
    a = ap.parse_args()
    cfg = {**CFG, **json.loads(a.override)}
    torch.set_num_threads(a.threads)
    os.makedirs(a.out, exist_ok=True)
    t0 = time.time()
    a.commit = code_commit()                                       # of the code that is running, not of later edits
    logf = open(os.path.join(a.out, "train_log.txt"), "w")

    def log(s):
        print(s, flush=True)
        logf.write(s + "\n")
        logf.flush()

    log(f"config {json.dumps(cfg)} seed {a.seed} threads {a.threads} torch {torch.__version__} commit {a.commit}")
    x = np.load(a.data, mmap_mode="r")
    h = data.split_hash(x)
    ho, va, fit = data.parts(h)
    log(f"events {len(x)}: held out (unused here) {int(ho.sum())}, VA {int(va.sum())}, FIT {int(fit.sum())} "
        f"({time.time() - t0:.0f}s)")
    xf = torch.from_numpy(np.ascontiguousarray(x[fit]))
    xv = torch.from_numpy(np.ascontiguousarray(x[va]))
    del h, ho, va, fit
    F = len(cfg["classes"])
    members, ces = [], []
    T = None
    for m in range(cfg["members"]):
        s = 1_000_000 + 10_000 * a.seed + 100 * m               # independent random streams per seed and member
        torch.manual_seed(s)
        net = nets.SetNet(F + 1, **cfg["net"])
        if T is None:
            T = trainlib.Trainer(net.pre, net.keys, xf, xv, cfg["classes"], log=log)
        log(f"member {m} (stream {s})")
        hist = T.fit(net, cfg["steps"], bs=cfg["bs"], lr=cfg["lr"], wd=cfg["wd"], seed=s, rounds=cfg["rounds"],
                     pool=cfg["pool"])
        ces.append(hist[-1][2])
        members.append(net.eval())
    train_wall = time.time() - t0
    torch.save({"config": cfg, "seed": a.seed, "members": [m.state_dict() for m in members]}, os.path.join(a.out, "members.pt"))
    combine = export.PowerMean(F, cfg["alpha"], synth.class_weights(cfg["classes"], cfg["weights"]))
    score = export.Score([members], combine).eval()
    finish(a, cfg, log, t0, train_wall, score, a.out, "open", cfg["chunks"], xf, xv, {"validation_cross_entropy": ces})
    if cfg.get("student"):
        st = dict(cfg["student"])
        s = 1_000_000 + 10_000 * a.seed + 5000
        torch.manual_seed(s)
        student = nets.SetNet(1, **st.pop("net"))
        log(f"student (stream {s})")
        hist = distill.fit_student(student, T, members, combine, cfg["classes"], seed=s, log=log, **st)
        finish(a, cfg, log, t0, time.time() - t0, export.Student(student).eval(), os.path.join(a.out, "budget10k"), "budget10k", 1,
               xf, xv, {"distillation_loss": hist[-1][1]})
    log(f"done: {time.time() - t0:.0f}s, peak RSS {peak_gb()} GB")


def code_commit():
    """Commit of this repository; "-dirty" if tracked files differ from it, "unknown" without git."""
    try:
        g = lambda *c: subprocess.run(["git", "-C", HERE, *c], capture_output=True, text=True, check=True).stdout.strip()
        return g("rev-parse", "HEAD") + ("-dirty" if g("status", "--porcelain", "--untracked-files=no") else "")
    except Exception:  # noqa: BLE001
        return "unknown"


def peak_gb():
    return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6, 2)


def finish(a, cfg, log, t0, train_wall, model, out, track, chunks, xf, xv, extra):
    """Export, check (ONNX = PyTorch, task inspection) and submission.json of one track."""
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "model.onnx")
    export.export(model, path, chunks=chunks)
    chk = export.verify(model, path, xv[:200_000], a.task)
    log(f"{track}: export check {json.dumps(chk)}")
    if not chk["ok"] or (track == "budget10k" and (chk.get("stored_numbers") or 0) > 10_000):
        raise SystemExit("exported model failed its check")
    with open(path, "rb") as f:
        sha = hashlib.sha256(f.read()).hexdigest()
    meta = {
        "name": "generic-perturbation likelihood ratio, " + ("ensemble of set networks" if track == "open" else "small distilled set network"),
        "task": "l1-trigger-anomaly", "task_version": "1.1", "task_commit": "03a5f72af711f46968b79ba531d0efef6913be19",
        "track": track, "seeds": [a.seed], "code_commit": a.commit, "model_sha256": sha,
        "training_manifest": {
            "training_sets": ["train_background"], "model_selection_sets": ["train_background"],
            "synthetic_sets": [{
                "name": "synthetic_from_train_background", "derived_from": "train_background only",
                "used_for": "training classes and background-only model selection", "recipe": "code/synth.py", "families": cfg["classes"],
                "note": "generic perturbed / mixed background events and structureless noise; no signal event, no process-specific "
                        "choice. Listed here and not in training_sets because check.py accepts only the literal name train_background there."}],
            "split": "h = int(key[8:16],16) % 100 with key = sha256(event)[:16]; h < 30 held out, 30-34 validation, >= 35 fit",
            "n_fit_events": len(xf), "n_validation_events": len(xv)},
        "config": cfg, **extra, "onnx_check": chk,
        "resources": {"threads": a.threads, "train_wall_s": round(train_wall), "total_wall_s": round(time.time() - t0),
                      "peak_rss_gb": peak_gb(), "machine": platform.platform(), "python": platform.python_version()}}
    with open(os.path.join(out, "submission.json"), "w") as f:
        json.dump(meta, f, indent=1)


if __name__ == "__main__":
    main()
