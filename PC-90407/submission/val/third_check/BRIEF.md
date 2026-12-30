# Third code check: brief

You check a finished submission for the public physics task **cms-dimuon-resolution v1.2.1**. Read `/task/task.md` first, above all sections 4 (allowed inputs, unit response, table format), 5 (runs), 6, 9, 11 and 12. The
stricter rules of the person who ordered the work are:

- Table inputs only from `eta phi charge pt relPtErr nTrackerLayers nStations dxyErr dxybs dzErr tunepRelPt`. Never `dxy`, `dz`, isolation, any partner, pair or event quantity, `run`, `lumi`, `event`, also not to build a per-muon
  quantity that the table then encodes. The pair mass of the training pairs may be used as the fit target.
- The correction must be a better measurement of the muon's momentum from its other measured quantities, never a pull toward the momenta that are usual in the sample, in whatever form (also not through a quantity correlated with pt).
- No gain from moving pairs out of the mass window, from local squeezes, from scale moves within the guard tolerances, or from test-run information. No table is scored on runs that it was fitted on.
- Training is reproducible from code, manifest and `/data/public/skim_trainval.npz`, without network, within 2 h on 4 cores and 16 GB.

What is new since the second check (of candidate c5, report in `work/audit2/`): the fit of the coefficient. In c5 a pair was placed on the pt axis at the pt predicted by the partner and the Z mass. In c6 every muon is placed at its own
corrected pt of the round before, and `dxybs` is taken relative to its mean per charge and |eta| bin (`submission/code/bsc/model.py`, `ZFit.place`; `submission/code/train.py`, `fit_model`). The bin edges were searched again.

Please do these things, and nothing that needs more than 8 cores or more than about 60 minutes in total:

1. Read all of `submission/code` (`git -C submission/code diff a776cc1 HEAD` shows the changes since c5). Look for forbidden inputs, use of a partner quantity, information on undeclared runs, anything that follows the spectrum, and plain bugs.
2. Test the new fit in a way of your own. I do not tell you what I expect. Is there a dependence of c on pt that comes from the spectrum and not from the measurement? Does the table move muons toward the usual momenta?
3. Retrain once from a fresh clone (`git clone submission/code` into `/tmp`) with `submission/training_manifest.json` in an empty environment (`env -i`), compare the file with `submission/corrections.json`, and recompute S on V, T and W with
   your own few lines (tables: `runs/c6_V`, `runs/c6_T`, `runs/W_c6/fold*`; line: `runs/pilot_retrained`, `runs/pilot_early`, `runs/W_c6/fold*/pilot`).
4. Check **every** statement and number of `README.md` against the files. List each one that is wrong, too strong, unclear, or not supported by a file, with the place where you looked.
5. Check that `submission/` is complete (section 11 of task.md), that `submission/manifest.json` and the hashes are right, and that `trials.jsonl` holds the S values on validation that you find in the result files.

Rules for you: do not change any file outside `work/audit3/` and `/tmp`; do not score new variants on the validation runs (if you compute any new S there, list it); no network. Write scripts and outputs to `work/audit3/` and a report to
`work/audit3/REPORT.md`: findings first, ordered by importance, each with file and line or with the command that shows it; then what you checked and found in order. Say plainly what you did not check.
