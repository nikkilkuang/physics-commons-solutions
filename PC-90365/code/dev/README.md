Scripts of the exploration, copied as they were used (paths point to /workspace/scratch and /workspace/runs). Not used by `train.py`.
`dev.py` trains and evaluates one configuration, `launch.py jobs/<file>.py` runs lists of them, `cmp2.py` makes the paired comparisons,
`strict.py` the strict leave-one-group-out check, `loco.py` + `cats.py` the validation with held-out SM categories, `distill_dev.py` + `students.py`
the students, `eval_ae.py` the autoencoders. `old_generators/`: versions 1-6 of `synth.py` (see plan.md section 8). Generator v5: `pairiso.py`, `collstudy.py` (how the data set
stores close lepton pairs), `check_v5.py` (validation), `pairtest.py`/`pairtest5.py` (response to new close pairs), `blind.py` (search for topologies the generator cannot make), `coll_v3.py`.
`build_fresh.py`, `fresh_cmp.py`: rotated split. `ablation.py`: paired ablation table. `top5.py`: highest held-out background events. `final/`: the scripts of `/workspace/final` (evaluation,
NaN scan, tables, figures, packaging) as used for the submission.
Generator v6: `envstudy.py`, `envpool.py`, `envpool2.py`, `envw.py`, `jetlep.py`, `isolim.py`, `isolim2.py` (activity around prompt leptons in the background), `check_v6.py`, `isojet6.py` (test with real Z pairs), `zall_purity.py`, `gapscan.py`, `select6.py`
(declared selection), `v5on6.py` (networks of v5 on suite v6). Generator v7: `tests_v7/` (tests of the hidden-jet model), `check_v7.py`, `select7.py`, `v6on7.py`, `corejet7.py` (jet moved onto the core of a not-last lepton). `jobqueue.py` replaces `launch.py`
(one global limit of parallel trainings). `jitter_cause.py`: which feature boundaries react to a 1e-4 jitter.
