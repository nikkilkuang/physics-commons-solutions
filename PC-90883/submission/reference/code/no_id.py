"""TFlaT without the 160 identification columns, to compare with the same run of this method (a trial for the README; not a part of the matched reference).
Public code, settings, early stopping and choice of the weights as in the matched reference. The only change: the 16 identification variables of each track
are taken out of trk_variable_list in config.yaml; the public code derives the size of its input from that list.

  python no_id.py --seed 1601 --work /workspace/runs/tflat_no_id [--smoke] [--allow-cpu]          (continues after an interruption)"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.environ.setdefault("TF_FORCE_GPU_ALLOW_GROWTH", "true")
os.environ.pop("PYTORCH_CUDA_ALLOC_CONF", None)
import gpu  # noqa: E402
import run_tflat as r  # noqa: E402

OUT = [k + "ID" for k in ("electron", "muon", "kaon", "pion", "proton")]
public_edit = r.edit_config


def edit(text, changes):
    """config.yaml without the identification variables (exactly 16 lines), then the changes of the runner."""
    changes = {k: v for k, v in changes.items() if k != "left_out"}
    lines = text.split("\n")
    keep = [x for x in lines if not (x.startswith("- ") and (x[2:].strip() in OUT or x[2:].startswith("pidPairProbabilityExpert(")))]
    assert len(lines) - len(keep) == 16, len(lines) - len(keep)
    return public_edit("\n".join(keep), changes)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=1601)
    ap.add_argument("--work", required=True)
    ap.add_argument("--data", default="/data")
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--allow-cpu", action="store_true")
    a = ap.parse_args()
    assert a.seed >= 1000, "a trial: seed of 1000 or more"
    r.edit_config = edit
    gpu.require(a.allow_cpu)
    data = r.small_files(a.data, os.path.join(a.work, "small_data")) if a.smoke else a.data
    public, folder = os.path.join(a.work, "public_code"), os.path.join(a.work, f"net{a.seed}")
    r.fetch(public)
    s = r.train(public, folder, a.seed, data, {"left_out": "electronID, muonID, kaonID, pionID, protonID and all pidPairProbabilityExpert of every track (160 columns)", **({"epochs": 2} if a.smoke else {})})
    val = os.path.join(data, r.VALIDATION)
    p = r.in_new_process(folder, val)
    r.write(os.path.join(a.work, f"predictions_seed{a.seed}.parquet"), p)
    out = {k: s[k] for k in ("seed", "epochs", "best_epoch", "events", "stopped_early", "best_validation_loss")} | {"eps_validation": r.score(val, p)}
    r.write_json(os.path.join(a.work, "result.json"), out)
    print(json.dumps(out), flush=True)
