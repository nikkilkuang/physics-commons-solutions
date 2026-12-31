"""Parse check.py outputs (out/check/*.txt) and summarise TPRs, seed spread, the record-rule terms and the level-2 agreement.
Host-side, stdlib only: python3 -I summarize.py OUTDIR"""
import json
import math
import os
import statistics
import sys

D = sys.argv[1]
SIG = ["Ato4l", "leptoquark", "hToTauTau", "hChToTauNu"]
LINES = {"Ato4l": 5.691, "leptoquark": 0.073, "hToTauTau": 0.10, "hChToTauNu": 0.063}
LINE_SIGMA = {"Ato4l": 1.431, "leptoquark": 0.012, "hToTauTau": 0.0, "hChToTauNu": 0.006}
UNTR = {"Ato4l": (4.1005, 0.5957), "leptoquark": (0.0784, 0.0118), "hToTauTau": (0.1973, 0.0163), "hChToTauNu": (0.4001, 0.0602)}
SIMPLE = {"Ato4l": 0.026800550304632922, "leptoquark": 0.004111069347866943, "hToTauTau": 0.022711393163147367, "hChToTauNu": 0.12363996043521265}
DECL = {"open": 0.103, "budget10k": 0.108}   # largest declared relative seed spread on background families


def load(name):
    p = os.path.join(D, name + ".txt")
    if not os.path.exists(p):
        return None
    txt = open(p).read()
    if not txt.strip():
        return None
    last = json.loads(txt.strip().splitlines()[-1])
    i, j = txt.find("{"), txt.rfind("\n{\"valid\"")
    res = json.loads(txt[i:j]) if last["valid"] else None
    return {"res": res, "verdict": last}


out = {}
for track, names in (("open", ["L0_open", "L0_open_seed2", "L0_open_seed3"]), ("budget10k", ["L0_b10k", "L0_b10k_seed2", "L0_b10k_seed3"])):
    runs = [load(n) for n in names]
    if any(r is None for r in runs):
        continue
    t = {q: [r["res"]["per_signal"][q]["tpr_at_1e-5_percent"] for r in runs] for q in SIG}
    s = {q: runs[0]["res"]["per_signal"][q]["tpr_at_1e-5_sigma_percent"] for q in SIG}
    tab = {}
    for q in SIG:
        sd = statistics.stdev(t[q])
        tpr, sg = t[q][0], s[q]
        gain_line = (tpr - LINES[q]) / math.hypot(sg, LINE_SIGMA[q]) if math.hypot(sg, LINE_SIGMA[q]) else float("inf")
        gain_untr = (tpr - UNTR[q][0]) / math.hypot(sg, UNTR[q][1])
        tab[q] = {"tpr_seeds_1_2_3": [round(v, 4) for v in t[q]], "sigma_seed1": round(sg, 4), "seed_sd": round(sd, 4),
                  "seed_mean": round(statistics.mean(t[q]), 4), "line": LINES[q], "untrained": UNTR[q][0],
                  "pull_vs_line_combined": round(gain_line, 2), "pull_vs_untrained_combined": round(gain_untr, 2),
                  "loss_pull_vs_line_sub_sigma": round((LINES[q] - tpr) / sg, 2) if sg else None,
                  "at_or_above_line_and_untrained": tpr >= max(LINES[q], UNTR[q][0]), "above_simple": tpr > SIMPLE[q],
                  "auc_seeds": [round(r["res"]["per_signal"][q]["auc"], 4) for r in runs],
                  "tpr_1e-4_seeds": [round(r["res"]["per_signal"][q]["tpr_at_1e-4_percent"], 4) for r in runs]}
    out[track] = {"per_signal": tab, "thresholds": [r["res"]["threshold"] for r in runs], "gm": [round(r["res"]["gm_tpr_percent"], 4) for r in runs],
                  "verdicts": [r["verdict"] for r in runs]}
# level 2: retrained vs submitted
for track, sub, l2 in (("open", "L0_open", "L2_open"), ("budget10k", "L0_b10k", "L2_b10k")):
    a, b = load(sub), load(l2)
    if a is None or b is None or track not in out:
        continue
    cmp = {}
    for q in SIG:
        ta, tb = a["res"]["per_signal"][q]["tpr_at_1e-5_percent"], b["res"]["per_signal"][q]["tpr_at_1e-5_percent"]
        sg = a["res"]["per_signal"][q]["tpr_at_1e-5_sigma_percent"]
        sd = out[track]["per_signal"][q]["seed_sd"]
        tol1, tol2 = 2 * sg + sd, 2 * sg + DECL[track] * ta
        cmp[q] = {"submitted": round(ta, 4), "retrained": round(tb, 4), "diff": round(tb - ta, 4), "tol_2sigma_plus_seed_sd": round(tol1, 4),
                  "pass_seed_sd": abs(tb - ta) <= tol1, "tol_2sigma_plus_declared_rel": round(tol2, 4), "pass_declared": abs(tb - ta) <= tol2}
    out[track]["level2"] = {"per_signal": cmp, "verdict": b["verdict"]}
json.dump(out, open(os.path.join(D, "summary.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
