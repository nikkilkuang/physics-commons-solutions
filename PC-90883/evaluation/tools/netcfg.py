"""Config stored in each submitted net.pt against summary.json, config.json + train.DEFAULT of commit 952ed9c."""
import json, sys
import torch
sys.path.insert(0, "/sub/code")
from train import DEFAULT  # noqa: E402
cfg = {**DEFAULT, **json.load(open("/sub/code/config.json"))}
for d in ["networks/seed1", "networks/seed2", "networks/seed3", "networks/seed1301", "networks/seed1302", "networks/seed1303", "networks_without_identification/seed1"]:
    f = torch.load(f"/sub/{d}/net.pt", map_location="cpu", weights_only=True)
    c = dict(f["config"]); s = json.load(open(f"/sub/{d}/summary.json"))
    seed = c.pop("seed"); noid = c.pop("no_id")
    ref = {k: v for k, v in cfg.items() if k not in ("seed", "no_id")}
    print(d, "seed", seed, "no_id", noid, "| config = config.json+DEFAULT:", c == ref, "| = summary.json:", f["config"] == s["config"], "| k", round(f["k"], 6), "= summary k:", f["k"] == s["k"],
          "| keys", sorted(f.keys()), "| tensors", len(f["state"]), "params", sum(v.numel() for v in f["state"].values()))
