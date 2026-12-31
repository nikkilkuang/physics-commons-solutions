# Plan (final state, 2026-12-30 15:41 UTC)

Deadline 2027-01-02 08:02 UTC. M3 (due 2026-12-31 08:02 UTC) is not met, so the exploration ended and the best honest submission was made final, as the rules ask.

## Where things stand
- **Final program: `runs/next13`** = `final/` = `submission/training/` (checksums in `runs/next13.sha256` and `runs/submission_code.sha256`). 64 groups with different settings, 2 networks each (128), plain mean. Half of the groups train on the first recipe of own mixed events, half on the second.
- **Three final runs** (seeds 1, 2, 3) finished on 30 December, 15:18. Validation events: 5.242, 5.279, 5.248, mean 5.256 (reference reproduction 5.887, -10.7 %).
- **Held-out training events (main proxy):** 5.354 (first seeds) and 5.366 (second seeds), reference reproduction 6.335: -15.5 % and -15.3 %.
- **Expected test limit** 5.26 +- 0.15. L3 needs a mean of about 5.22, chance about 40 %. L2 looks safe.

## Checklist
1. [done] Proxies calibrated, reproduction of the reference (M1).
2. [not met] M2 (21 %), M3 (18 %).
3. [done] Ablation, stand-ins for the tests of L3, negative results.
4. [done 12:16] Dress rehearsal with seeds 3240, 3241, 3242.
5. [done 15:18] Three final runs, none stopped, repeated or left out.
6. [done 15:36] Predictions of the validation events with `/task/run_model.py`; checks of batch size, row order, device and number format.
7. [done 15:39] Manifest, rules 1 to 8 of the checker, README, statement draft, negative results with the final numbers.
8. [done 15:41] `trials.jsonl` with the final runs; leftovers of my program tests removed (`runs/tmp_*`, `logs/tmp13_*`, `runs/h11*`); outdated drafts moved to `drafts/old/`.
9. [coordinator] Judge the two points named first in `status.json` (fits with `FvT` and helper fits on validation events in the study); test and shift predictions; `test_evaluations`, `signed_by`, `date`; repeated training with new seeds (README, section 10).

Nothing is running any more. No further trainings are planned: exactly three runs with the final settings are allowed, and they are made.
