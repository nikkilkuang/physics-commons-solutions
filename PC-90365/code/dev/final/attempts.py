"""attempts.md: every configuration trained or evaluated, from trials.jsonl."""
import json
L = [json.loads(l) for l in open('/workspace/trials.jsonl')]
f = lambda v, n=3: '' if v is None else (f'{v:.{n}f}' if isinstance(v, float) else str(v))
out = ["# Complete attempt log", "", "Generated from `trials.jsonl` (one JSON record per trial, with all settings). All metrics are background-only: held-out train background (HO) and generic",
       "perturbations of it. **No signal event and no test-background event was ever evaluated.** J values of different suite versions (v1-v5, see plan.md section 8) are not comparable.",
       "J_LOGO: equal class weights, exponent 1 (as computed at training time); J_all: the same with all classes. CE: validation cross-entropy (only comparable for the same classes).",
       "Methods without synthetic classes have J_LOGO = J_all. Seeds >= 1000 are trials; seeds 1-3 are the final settings.", ""]
R = [r for r in L if r.get('status') not in ('aborted', 'validation')]
out += ["## Trained and evaluated configurations", "", "| time (UTC) | suite | id | family | seed | CE / loss | J_LOGO | J_all | stored numbers | train wall [s] | threads |", "|---|---|---|---|---|---|---|---|---|---|---|"]
for r in R:
    jl = r.get('J_LOGO_equal', r.get('J_LOGO')); ja = r.get('J_all_equal', r.get('J_all')); 
    if r['family'] in ('A', 'B'): jl = ja = r['J_all']
    out.append(f"| {r.get('time','')[5:16]} | {r.get('suite','v1')} | {r['id']} | {r['family']} | {r.get('seed')} | {f(r.get('val_ce') or r.get('distill_loss'),4)} | {f(jl)} | {f(ja)} | {f(r.get('stored_numbers'))} | {f(r.get('train_wall_s'),0)} | {r.get('cores','')} |")
V = [r for r in L if r.get('status') == 'validation']
out += ["", "## Validation with held-out SM categories (not used for selection)", "", "Efficiency in % for real held-out background events of a category that was removed from training (threshold from the other held-out events).", "",
        "| id | generator | category events in HO | score | at 1e-5 | at 1e-4 | at 1e-3 |", "|---|---|---|---|---|---|---|"]
for r in V:
    for k, v in r['tpr_percent'].items(): out.append(f"| {r['id']} | {r.get('generator','v3')} | {r['n_category_heldout']} | {k} | {v['1e-05'][0]} ± {v['1e-05'][1]} | {v['1e-04'][0]} ± {v['1e-04'][1]} | {v['1e-03'][0]} ± {v['1e-03'][1]} |")
A = [r for r in L if r.get('status') == 'aborted']
out += ["", "## Aborted or failed runs", "", "| id | family | suite | reason |", "|---|---|---|---|"] + [f"| {r['id']} | {r['family']} | {r['suite']} | {r['note']} |" for r in A]
n = {k: len({r['id'].rsplit('-s1', 1)[0] for r in R if r['family'] == k}) for k in sorted({r['family'] for r in R})}
out += ["", f"Counts: {len(R)} evaluated trials, {len(V)} validation runs, {len(A)} aborted runs. Notes on single trials are in the `note` field of `trials.jsonl`."]
open('/workspace/attempts.md', 'w').write('\n'.join(out) + '\n'); print(out[-1])
