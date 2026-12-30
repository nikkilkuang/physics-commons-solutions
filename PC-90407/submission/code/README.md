# Training code

    python train.py --skim /data/public/skim_trainval.npz --task /task --manifest <training_manifest.json> --out <dir> [--seed k]

writes `<dir>/corrections.json` (the table) and `<dir>/train_info.json` (fit results and checks). It uses the `train_runs` of the manifest and nothing else.
It needs numpy, scipy 1.12 or newer, and the packages that the task's own `dimuon.py` imports. No network, no GPU; 6 to 8 minutes and 3 GB with 4 threads on a machine that others use, too.

The training is deterministic: `--seed` is accepted and recorded, but no random number enters the table. The last digits of the sums depend on the number of threads, so the script always
uses 4 (environment variable `TRAIN_THREADS` to change it).

**Files used from the task package:** `dimuon.py` (table application, pair mass, peak fits, constants), `reference/rochester_2016bUL.json` (first table) and
`split.json` (only to refuse a manifest that lists test runs, in `train_runs` or in `selection_runs`).

**Inputs of the table** (all from the allowed list, all of the muon that is corrected): `eta`, `phi` (first table, the bins of the Rochester correction), `pt`, `relPtErr`, `dxyErr`, `dxybs` and `eta` (beam-spot
tables); the charge enters only as the sign of the curvature q/pt.

**Columns read from the skim:** `run` (only to select the declared runs) and, for each muon, `pt eta phi charge ptErr dxyErr dxybs`. The partner muon is used for the pair mass
(the target of the fits, with its expected resolution and background fraction, which depend on both muons) and for the selection of pairs in which both muons lie within 5 expected widths
of the beam line, and for nothing else.

| File | Content |
|---|---|
| `train.py` | the complete training, step by step |
| `bsc/data.py` | checks of the manifest, reading of the declared runs |
| `bsc/lineshape.py` | likelihood of the Z line shape |
| `bsc/model.py` | the coefficient c(η, pT, relPtErr, dxyErr), the additive constants, and their maximum-likelihood fit |
| `bsc/density.py`, `bsc/tables.py` | the smooth correction written as a sum of three tables; safety checks |
| `bsc/scale.py` | global scale factor |
| `settings.json` | the settings (knots, smoothing, limits). Constants of the line shape are in `bsc/lineshape.py`, those of the weights at the top of `bsc/tables.py`, the start of the edge search in `make_layout.py` |
| `layout.json` | bin edges of the three tables, a stored setting |
| `make_layout.py`, `bsc/layout.py` | how `layout.json` was made |

`layout.json` was made once, from the 35 train runs of the task's split, with

    python make_layout.py --skim ... --task ... --manifest layout_manifest.json --out layout.json --seeds 1401,1402,1403,1404,1405,1406,1407,1408,1409 --rounds 12 --jobs 9

(about 41 minutes on 9 cores; the best of the 9 searches, seed 1404, was kept). The search follows the smooth correction with weights from the noise model of the fit; it looks neither at S nor
at the likelihood of any pair. `train.py` stops if the edges were made from runs that its manifest does not declare.
