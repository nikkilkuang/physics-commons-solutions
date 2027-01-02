# Statement of the submission: Physics Commons Problem 36 (stellarator-coil-reconstruction)

**Claim.** A set of four Fourier-represented coils (sixteen by symmetry) reproduces the fixed Landreman-Paul QA boundary with
Q = 1.197420e-10 under the task's protocol. This is smaller by a factor of 4.05 than the best value known to us as of 2 Jan 2027 (4.85282e-10).

**Conditions.** Protocol coil-bs-trapezoid-1.0.0 of the official `check.py` (two resolutions, binary64, NumPy 2.2.6) and the target
file with sha256 9ba8eee3.... Limits of the task: total length of the four coils 24.1 m, curvature 5.25 /m, mean-square curvature 5.35 /m2,
distance between coils 0.095 m, distance to the plasma 0.2 m, currents of coils 2 to 4 between 0.5 and 1.5 times the current of coil 1,
2 MA per coil, speed of the curve parameter 0.1 to 4 m/rad. They are slightly relaxed with respect to the published design. Vacuum field of
filaments, no background field. File: `submission/coils.json`, sha256 738804675dcbe29257c57f51941f8feb0a5d9ea476815bd9281cf45a98173808. The relative currents of the file (1, 0.5, 1.5 and 0.582) are measured along the parameter direction of each curve. The two small coils (coils 3 and 4) are oriented oppositely, so where they run side by side their currents flow in opposite directions.

**Topology of the design (please read).** The four coils are two large and two small ones. The large coils go once around the plasma and once around
the machine axis. They are interlinked: of the eight large coils among the sixteen, 26 of the 28 pairs are linked like two rings of a
chain. The small ones are linked with nothing. Neither the task text nor `check.py` excludes this, but such coils would be very hard to build. All
our sets with Q below 4.85282e-10 have linked coils. A much smaller side search (about 4 % of the iterations) for sets whose sixteen coils can be
pulled apart without cutting any of them reached Q = 1.65158e-09 (`side/unlinked/coils.json`, test in `docs/unlinked.md`): better than the
record in the checker (2.659043e-9), but not better than 4.85282e-10. This does not show that separable sets cannot do better. The best earlier result, the bench run op56-stell-opus56-1
(Q = 4.85282e-10), has the same kind of arrangement according to its public record (official verdict and published trajectory): two long coils
that go around the plasma, with relative currents 1 and 0.5, and two short loops that lie almost on top of each other outside the plasma, with opposite
currents; that record says its largest gains came from changing which coils are linked through each other. Its coil lengths are 8.39, 8.74, 3.74
and 3.23 m, ours 8.35, 8.44, 3.89 and 3.42 m (upper bounds of check.py for both). This work therefore improves that arrangement 4.05 times,
to L4. It was found independently: offline, from random starts, without access to the coils of op56, which are not public. The linking patterns
differ: the published report of op56 says that its coil T (current 1) is linked twice with one of its own symmetry copies, while in
this design every linked pair has linking number ±1; in both, 26 of the 28 pairs of the eight long-coil copies are linked.

**What was checked.**
- `check.py` accepts the file: J_coarse = 1.185562e-10, J_fine = 1.185562e-10, relative difference 8.7e-09. Q = 1.01 x the larger value. This meets the
  checker's strong target L4 (Q <= 2.659043e-10).
- Margins to the limits:

| Quantity (check.py bound) | Value | Limit | Margin |
|---|---|---|---|
| sum of coil lengths | 24.100000 m | 24.1 m | 3.10e-09 m |
| largest curvature | 5.250000 /m | 5.25 /m | 2.38e-08 /m |
| largest mean-square curvature | 5.350000 /m2 | 5.35 /m2 | 5.60e-09 /m2 |
| coil-coil separation | 0.095000 m | 0.095 m | 3.00e-11 m |
| coil-plasma clearance | 0.306145 m | 0.2 m | 0.106 m |
| smallest speed | 0.2813 m/rad | 0.1 m/rad | 0.181 m/rad |
| largest speed (*) | 3.9900 m/rad | 4 m/rad | 0.0100 m/rad |
| smallest relative current | 0.500000 | 0.5 | 7.62e-12 |
| largest relative current | 1.500000 | 1.5 | 7.11e-11 |
| fourth-derivative bound | 4054.5 | 5000 | 946 |
| largest normalised current | 1.337 MA | 2 MA | 0.663 MA |

(*) not printed by check.py; evaluated here with its own formula and functions. Its other tests are far from their limits: field on the surface 0.90 to 1.12 T (allowed 0.2 to 5 T), largest Fourier coefficient 1.43 m (3 m).

These margins are those of check.py's guarded bounds, which the task defines as its admission test and which lie above the true values. On the true curves (dense sampling with refinement; our evaluator's `separate_checks/indep.py`) every limit holds with a real margin: total length 24.093 m, closest pair of curves 0.0950084 m (the two small coils), largest curvature 5.228 /m, largest mean-square curvature 5.342 /m2, smallest distance to the plasma boundary 0.358 m.

- On finer grids (up to 2048 nodes per coil and 192 x 384 surface points) J, computed with check.py's own functions, changes by less than 1e-12
  relative to the fine grid of the protocol (`code/robust.py`).
- J, its gradient and all limits were compared with the functions of check.py itself on 24 random admissible and all 25 registered designs, at both resolutions (`code/validate_direct.py`, tables in `README.md`). The program for the exact finishing agrees in J to 9e-09 (relative) and in the limits that are active to 2e-14. The program for the batched descents agrees in J to 7e-05 and in the active limits to 6e-05 (in m, /m, /m2; smallest speed, not active: 2e-04 m/rad). The exploration program agrees in J to 6e-05 on its usual grid and to 0.8 % on its coarse one; it samples the limits only roughly (length to 13 mm, curvature to 0.13 /m), because it only supplies start designs.
- Field lines traced with a separate Biot-Savart routine: a line started on the target boundary stays within 0.05 mm of it for 300 turns (`code/fieldlines.py`). This checks the reconstruction of the boundary,
  nothing else.
- The ancestry of the design is recorded completely: 49 designs, donors of exchanged coils included, back to 6 random start designs (`repro/tree.txt`). The main line of 13 steps was repeated from its random seed, with the donors read from a file: all 12 descents gave the recorded results in every bit, and the last step gave the submitted file (`./reproduce.sh chain`, one GPU, about 20 min). The 26 descents of the later stages, those of the donors included, were also repeated with identical results (`code/tree.py`); the first-stage descents of the donors were not. One step of the main line repeats only with the program version of that time, which is kept in `code/chain.py`.
- The search logs and checkpoints are kept (`runs/`, 7.9 GB, is kept by us and not published; `repro/`, `logs/` and `log.md` are in this folder).

**What stays open.**
- The design is the best result of a heuristic global search. It is not shown to be a global or even a certified local optimum, and
  no lower bound on Q is known to us.
- Several limits are active (length, curvature, mean-square curvature, distance between coils, range of the currents), so the value depends on
  this particular envelope. Most important is the total length: 1 % more would lower J by about 31 %; 1 % less distance between the coils would
  lower it by 2 %. Without any limit on the distance between coils our search reaches J of about 4e-11.
- J is a quadrature value on two fixed grids, not a certified integral.
- The value belongs to ideal filaments: random smooth displacements of 1 mm rms raise J to about 5e-07. Our evaluator's test, with another perturbation model (rigid motion plus four harmonics, 1 mm rms per coil, `separate_checks/indep.py`), gives a median of 2.0e-07, against 1.2e-07 for the accepted modular set #837 under the same test. Coils of finite
  thickness, forces, access and cost were not considered. No statement about equilibrium, flux surfaces, confinement or a reactor is made.

**Closest earlier work.** Values of the official verdicts, re-checked on 2 Jan 2027. The coil sets of the two bench runs are not public, so
no geometric comparison with them was possible; their public records show that op56-stell-opus56-1 has the same kind of arrangement as this
design (see "Topology"). The earlier sets that are public (bench run as1-stell-astra-1 and the Commons submissions #101, #169, #837, #4017 and
#8944) are all four modular coils of about 6 m; every submitted coil is at least 0.768 m (Hausdorff distance) from every coil of those six sets
(our evaluator's comparison, `separate_checks/compare_sets.py`).

| Result | Q | Q / ours |
|---|---|---|
| this work | 1.197420e-10 | 1.00 |
| best known before: bench run op56-stell-opus56-1 (Claude Opus 5.6, run on 2026-12-21, released) | 4.85282e-10 | 4.05 |
| second best: bench run a63-stell-astra63-1 (GPT-6.3 Astra, run on 2026-12-12, released) | 6.65918e-10 | 5.56 |
| best accepted Physics Commons result (#837) | 2.207466e-9 | 18.44 |
| record in the checker (published 2022 design, re-optimised) | 2.659043e-9 | 22.21 |

**How it was made.** Own GPU code. All start designs come from own random generators; part of them produce coil types that earlier runs of this same
search had found to be good (five of the six random ancestors of the design are of such types). Steps: (1) population search over coil
arrangements with a batched Levenberg-Marquardt method on 399 unknowns, mostly with the limit on the distance between coils switched off; (2) a batched
SQP method that treats all limits as constraints, applied to thousands of designs of the first step, with this limit switched off at first and then
closed slowly; (3) basin hopping between the best designs (coils or sections exchanged or displaced, then the same SQP descent; eight of the
thirteen steps in the ancestry); (4) exact SQP with the error bounds of check.py itself. The work was done by an AI agent (Claude Opus 5.6) in one
autonomous run on two A100 GPUs, started on 31 Dec 2026 at 02:20 UTC with a limit of 48 hours. The checks described above were made by the same
agent; they are not an independent review. After the run, our evaluator (a Claude Code agent, Claude Opus 5.5) re-ran check.py on the file, recomputed J, the geometry and the linking numbers with its own code written from task.md, and replayed the last stage on a CPU (`separate_checks/`). These are checks by AI agents as well; no human has reviewed the work in detail.

**Sources.** Only general knowledge of the methods. There was no network; no published coil set, no task-specific code of others and no source dated
after the literature freeze of the task (6 November 2026) was used. The later values in the table above were given with the assignment: at the start, the run was given the values that were then
public (the two bench results 4.85e-10 and 6.66e-10, which are 3 to 4.5 times below the common basin near 2.21e-9) as the mark to beat.
It had no access to those coil sets.

## Changes with respect to the run's draft

This statement is the run's `statement_draft.md` (shipped beside it under a header note, with three passages reworded as that note says) with the following edits, made while packaging the submission (2027-01-02); each replaces one passage of the draft:

1. title.
2. date of the best known value.
3. orientation of the small coils.
4. comparison with the bench run op56.
5. true margins beside the guarded ones.
6. checks after the run.
7. closest earlier work.
8. where the search outputs are.
9. table row, best known before.
10. table row, second best.
11. values given at the start.
12. test with 1 mm errors by our evaluator.

Signed: Nikki Kuang
