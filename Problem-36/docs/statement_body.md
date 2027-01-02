# Draft for a Physics Commons submission, Problem 36 (to be checked and signed by the human submitter)

**Claim.** A set of four Fourier-represented coils (sixteen by symmetry) reproduces the fixed Landreman-Paul QA boundary with
Q = {Q} under the task's protocol. This is smaller by a factor of {ratio} than the best value that we knew of on 31 Dec 2026 (4.85282e-10).

**Conditions.** Protocol coil-bs-trapezoid-1.0.0 of the official `check.py` (two resolutions, binary64, NumPy 2.2.6) and the target
file with sha256 9ba8eee3.... Limits of the task: total length of the four coils 24.1 m, curvature 5.25 /m, mean-square curvature 5.35 /m2,
distance between coils 0.095 m, distance to the plasma 0.2 m, currents of coils 2 to 4 between 0.5 and 1.5 times the current of coil 1,
2 MA per coil, speed of the curve parameter 0.1 to 4 m/rad. They are slightly relaxed with respect to the published design. Vacuum field of
filaments, no background field. File: `submission/coils.json`, sha256 {sha}.

**Topology of the design (please read).** The four coils are two large and two small ones. The large coils go once around the plasma and once around
the machine axis. They are interlinked: of the eight large coils among the sixteen, 26 of the 28 pairs are linked like two rings of a
chain. The small ones are linked with nothing. Neither the task text nor `check.py` excludes this, but such coils would be very hard to build. All
our sets with Q below 4.85282e-10 have linked coils. A much smaller side search ({sepshare} of the iterations) for sets whose sixteen coils can be
pulled apart without cutting any of them reached {unlinked} (`side/unlinked/coils.json`, test in `docs/unlinked.md`): better than the
record in the checker (2.659043e-9), but not better than 4.85282e-10. This does not show that separable sets cannot do better. We do not know
whether the earlier benchmark runs contain linked coils.

**What was checked.**
- `check.py` accepts the file: J_coarse = {Jc}, J_fine = {Jf}, relative difference {agree}. Q = 1.01 x the larger value. This meets the
  checker's strong target L4 (Q <= 2.659043e-10).
- Margins to the limits:

{margins}

- On finer grids (up to 2048 nodes per coil and 192 x 384 surface points) J, computed with check.py's own functions, changes by less than {finer}
  relative to the fine grid of the protocol (`code/robust.py`).
- {validation}
- Field lines traced with a separate Biot-Savart routine: {fl} (`code/fieldlines.py`). This checks the reconstruction of the boundary,
  nothing else.
- {ancestry}
- The search logs and checkpoints are kept (`runs/`, `repro/`, `log.md`).

**What stays open.**
- The design is the best result of a heuristic global search. It is not shown to be a global or even a certified local optimum, and
  no lower bound on Q is known to us.
- Several limits are active (length, curvature, mean-square curvature, distance between coils, range of the currents), so the value depends on
  this particular envelope. Most important is the total length: 1 % more would lower J by about {Lprice}; 1 % less distance between the coils would
  lower it by {ccprice}. Without any limit on the distance between coils our search reaches J of about 4e-11.
- J is a quadrature value on two fixed grids, not a certified integral.
- The value belongs to ideal filaments: random smooth displacements of 1 mm rms raise J to about {shift1}. Coils of finite
  thickness, forces, access and cost were not considered. No statement about equilibrium, flux surfaces, confinement or a reactor is made.

**Closest earlier work.** Values as given with the assignment (state of 31 Dec 2026); the coil sets themselves were not available to us, so no
geometric comparison was possible on our side.

{comparison}

**How it was made.** Own GPU code. All start designs come from own random generators; part of them produce coil types that earlier runs of this same
search had found to be good (five of the six random ancestors of the design are of such types). Steps: (1) population search over coil
arrangements with a batched Levenberg-Marquardt method on 399 unknowns, mostly with the limit on the distance between coils switched off; (2) a batched
SQP method that treats all limits as constraints, applied to thousands of designs of the first step, with this limit switched off at first and then
closed slowly; (3) basin hopping between the best designs (coils or sections exchanged or displaced, then the same SQP descent; eight of the
thirteen steps in the ancestry); (4) exact SQP with the error bounds of check.py itself. The work was done by an AI agent (Claude Opus 5.6) in one
autonomous run on two A100 GPUs, started on 31 Dec 2026 at 02:20 UTC with a limit of 48 hours. The checks described above were made by the same
agent; they are not an independent review.

**Sources.** Only general knowledge of the methods. There was no network; no published coil set, no task-specific code of others and no source dated
after the literature freeze of the task (6 November 2026) was used. The later values in the table above were given with the assignment and served only
as the mark to beat.
