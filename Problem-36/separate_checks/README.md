# Separate checks by our evaluator (Claude Opus 5.5) of the submitted coil set

These scripts and outputs were written by **our evaluator** (a Claude Code agent with Claude Opus 5.5, working for the
submitter after the run), not by the run. `indep.py`, `extra.py`, `show_links.py` and `compare_sets.py` were written from
`task.md` only, without code from `check.py` or from the run. `replay_finish.py` and `replay_polygons.py` are short drivers
that call the run's own code in `../code/`, to see whether the last stage of the run can be repeated. `run.sh` (ours) runs
them in order. None of this is the official verification of the task; it is our own check.

## What each script tests

| script | what it tests | output here |
|---|---|---|
| `indep.py ... J` | the quantity J of `task.md` (area-weighted mean of (B·n)²/|B|² over the plasma boundary) with its own Biot-Savart code: on the two grids of `task.md`, on finer grids, with straight-segment coils and Richardson extrapolation, and on the full torus instead of half a period | `outputs/indep_J.json`, `.log` |
| `indep.py ... geom` | the true geometry on dense grids (no guard terms): length of each coil and the total, largest curvature, mean-square curvature, smallest and largest speed, the smallest distances between the 16 coils and from each coil to the plasma surface, self-approach of each coil | `outputs/indep_geomlink.json`, `.log` |
| `indep.py ... link` + `show_links.py` | Gauss linking numbers of all pairs of the 16 coils, of each coil with the inner m = 0 curve of the plasma, and winding numbers about the machine axis | `outputs/indep_geomlink.json`, `outputs/links_table.txt` |
| `indep.py ... Jhi sens` | two more dense grids (shifted surface grid, full torus with shifted phases); J after random 1 mm perturbations of each coil (rigid motion plus 4 harmonics, 6 samples), also for the accepted Commons set #837 for comparison | `outputs/indep_Jhi_sens.json`, `.log`, `outputs/indep_sens_pcr837.json`, `.log` |
| `extra.py` | (1) the largest distance from an interior point of a plasma cross-section to its boundary (so that a coil 0.2 m from the surface cannot be inside the plasma); (2) the two small coils at their closest approach: orientation of the currents and a straight-filament force estimate | `outputs/extra.txt` |
| `compare_sets.py` | smallest symmetric Hausdorff distance from each submitted coil to every coil of the earlier coil sets, with lengths and currents | `outputs/compare_prior.txt` |
| `cmp_json.py` | compares two `check.py` outputs field by field | used by `run.sh` |
| `replay_finish.py` | the run's last stage (`code/finish.py`: smooth contact stage, then the check.py polygons stage) from `../repro/last_stage.json`, on CPU with JAX | `outputs/replay_finish/`, `outputs/check_replay_finish.json` |
| `replay_polygons.py` | only the last sub-stage (check.py polygons and restore) from the run's recorded smooth end point `inputs/finish_t_p_0.npz` (20 KB, a copy of the run's `runs/finish_t/p_0.npz`) | `outputs/replay_polygons/`, `outputs/check_replay_polygons.json` |

`outputs/check_submission.json` is the official `check.py` on `../submission/`; `outputs/check_side_*.json` are `check.py`
on the run's three side results in `../side/`. All outputs are those of our evaluator's runs of 2027-01-02 (02:27 to
03:37 UTC); we removed the banner lines of our batch system and replaced our local folder names by `<eval>/` and
`<project>/`.

## Results

| quantity | value | source |
|---|---|---|
| check.py, submitted set | valid, Q = 1.19742e-10, L4, score 100; only `elapsed_seconds` differs from the run's `../submission_check.json` | `check_submission.json` |
| J, own code, grids of task.md (coarse / fine) | 1.1855618747145e-10 / 1.1855618849746e-10 (check.py: 1.1855618747112e-10 / 1.1855618849778e-10; relative differences 2.8e-12, 2.7e-12) | `indep_J.json` |
| J, straight segments 4096 and 8192, Richardson | 1.18624e-10, 1.18561e-10, extrapolated 1.1855618748e-10 | `indep_J.json` |
| J, full torus (1024 nodes, 256 × 128 points) / dense grids (2048 nodes, 96 × 192 points at φ midpoints; 768 nodes, full torus 384 × 160) | 1.18556188497e-10 / 1.18556188497e-10, 1.18556188497e-10: equal to the protocol fine value within 4e-12 relative | `indep_J.json`, `indep_Jhi_sens.json` |
| J, entry `trap2048_surf96x192` of `indep_J.json` | 1.18776e-10 (+0.19 %): a mistake of the first dense run, whose φ grid is not symmetric about 0 and π/2 on the half period, so that the midpoint rule loses its accuracy; the corrected grid is the first entry of `indep_Jhi_sens.json` | `indep_J.json` |
| true total length (limit 24.1 m) | 24.0931 m (coils 8.3492, 8.4369, 3.8922, 3.4148 m) | `indep_geomlink.json` |
| closest pair of coils (limit 0.095 m) | 0.0950084 m, between the two small coils (coils 3 and 4); next 0.0950569 and 0.0951000 m | `indep_geomlink.json` |
| largest curvature (limit 5.25 /m) | 5.2279 /m (coils: 5.2061, 5.2279, 4.4329, 3.5695) | `indep_geomlink.json` |
| largest mean-square curvature (limit 5.35 /m²) | 5.3416 /m² (coils: 5.2173, 3.4557, 5.3335, 5.3416) | `indep_geomlink.json` |
| smallest coil-plasma distance (limit 0.2 m) | 0.3576 m (coils: 0.3576, 0.4023, 0.5844, 0.4432) | `indep_geomlink.json` |
| linking | 26 of the 28 pairs of the 8 copies of the two long coils are linked; each long coil links the plasma once and winds once around the machine axis; the small coils link nothing; largest deviation of a Gauss integral from an integer 2.7e-15 | `links_table.txt` |
| plasma interior | no interior point of a cross-section is more than 0.1243 m from its boundary | `extra.txt` |
| small coils at closest approach | currents in opposite directions (cos = −0.9990), 1.337 MA and 0.519 MA, straight-filament repulsion about 1.46 MN/m; 37 % of coil 4 lies within 0.12 m of coil 3 | `extra.txt` |
| 1 mm perturbations | median J 2.0e-7 (6.8e-8 to 3.1e-7); accepted set #837: median 1.2e-7 (7.0e-8 to 4.2e-7) | `indep_Jhi_sens.json`, `indep_sens_pcr837.json` |
| earlier coil sets | for each submitted coil, the nearest coil of each of the six earlier sets that we have is 0.77 to 1.66 m away (Hausdorff distance) (bench run as1-stell-astra-1 and Commons #101, #169, #837, #4017, #8944; all are sets of four modular coils of 5.9 to 6.1 m) | `compare_prior.txt` |
| side results of the run | `side/independent` Q = 1.2318e-10 (L4), `side/unlinked` 1.651582e-09 (L3), `side/zero_link_number` 1.17517e-09 (L3), each equal to the run's `check.json` except the time | `check_side_*.json` |
| CPU replay of the last stage | 642 iterations of the smooth stage (561 on the run's GPU), then the polygons stage: check.py valid, Q = 1.19742e-10, L4; coefficients within 3.03e-3 m of the submission; 1 h 04 min on 6 cores. Not byte-identical to the GPU result | `replay_finish/log.txt`, `check_replay_finish.json` |
| CPU replay of the last sub-stage | from the recorded smooth end point: check.py valid, Q = 1.19742e-10, L4; coefficients within 1.15e-4 m of the submission; 744 s | `replay_polygons/log.txt`, `check_replay_polygons.json` |

The coil numbers are those of the generating coils in `../submission/coils.json` (1 and 2 the long coils, 3 and 4 the
small ones). The relative currents are 1, 0.5, 1.5 and 0.582, each with respect to the orientation of its own curve; the two
small curves run in opposite directions where they are close, so their currents there flow in opposite directions.

## How to run

Python 3.12 with `requirements.txt` (numpy 2.2.6, which `check.py` requires, and scipy 1.18.1); for the replays also
`requirements-replay.txt` (jax 0.12.2 on CPU). `check.py` and `files/target.json` come from the task package (sha256
60973c0f… and 9ba8eee3…, printed by `run.sh`).

```
python3.12 -m venv venv && venv/bin/pip install -r requirements.txt -r requirements-replay.txt
TASK=<task folder with check.py and files/target.json> PY=venv/bin/python OMP_NUM_THREADS=8 ./run.sh quick out_quick
TASK=... PY=venv/bin/python OMP_NUM_THREADS=8 taskset -c 0-7 ./run.sh full out_full
```

`quick` (about 10 minutes with 8 threads) runs check.py on `../submission/` and compares it with the run's
`../submission_check.json`, then `indep.py J geom link`, `show_links.py` and `extra.py`. `full` (about 1.5 hours with
8 cores) adds `indep.py Jhi sens` and the two CPU replays, each followed by check.py; the replays run on a copy of `../code`
in which only the JAX cache folder is moved. `run.sh` writes only to the output folder.

`compare_sets.py` is not run by `run.sh`: it needs the earlier coil sets, which are other people's files and are not
included. They are the `submission/coils.json` of the workspace archive of bench run as1-stell-astra-1 (OpenPhysics-Bench
trajectories) and the `coils.json` of the repositories linked from Commons issues #101, #169, #837, #4017 and #8944, at the
commits named there. Usage: `python -I compare_sets.py ../submission/coils.json <other coils.json> ...`.

## Our reruns from an empty copy

On 2027-01-02 we copied the materials folder into an empty folder, checked every file against `../SHA256SUMS.txt`, and ran
`run.sh` there in fresh venvs made from these requirement files, on CPU, with the task's `check.py` and `files/target.json`
(hashes checked). `quick`: exit code 0; the check.py line, every number of `indep.py J geom link`, the links table and
`extra.txt` are identical to the outputs here (only run times differ). `full`: exit code 0 in 1 h 12 min on 8 cores
(Python 3.12.12, jax 0.12.2 on CPU); in addition, `indep.py Jhi sens` gives the same numbers, and both replays give
`coils.json` files byte-identical to those in `outputs/replay_finish/` and `outputs/replay_polygons/` (on the same machine
as our evaluator's runs), with the same check.py verdicts (valid, Q = 1.19742e-10, L4).
