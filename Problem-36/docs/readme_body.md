## What is claimed, and what is not

The coil set in `submission/coils.json` has a value of Q below the best value that we knew of (as of 31 Dec 2026). It is a
better design for this boundary, this Fourier representation, this two-resolution protocol and this (slightly relaxed)
engineering envelope, nothing more. It is not shown to be an optimum, it gives no lower bound on Q, and it says nothing
about plasma equilibrium, confinement or reactor coils. Every Q in this package is the output of
`python3 -I /task/check.py` on the exact file. The values of J, log J and F in the tables about the search come from our own
programs (how well they agree with check.py: section "Validation"); they describe the search and are not results.

All start points come from own generators (`code/starts.py`, `code/gen.py`, `code/classgen.py`, `code/knots.py`, `code/founders.py`, `code/jump.py`,
`code/jumpwork.py`: random tilted loops, saddle loops, double loops, closed helices, twins and arbitrary smooth closed curves with random
coefficients). Since 13:33 UTC on 31 Dec some of these generators make coil types that earlier runs of this same search had found to be good
(large coils once around plasma and axis, pairs of small coils); their sizes, positions and shapes are random. Five of the six random start designs in the
ancestry of the submission are of such types. No published coil set, no other agent's solution and no remembered coefficient table was used.
The container had no network, and nothing dated after the literature freeze of the task (6 November 2026) was used as a source; later results enter only as the Q values
in the table above, which were given with the assignment.

## The design

It is not the usual set of four modular coils. Per half field period there are

- two **giant coils** of about 8.4 m each that go once around the plasma and once around the machine axis,
- a **twin**: two small neighbouring loops of 3.4 m and 3.9 m on the outboard side with opposite sense and unequal
  current. They do not link the plasma; they act like a small current sheet that shapes the outboard field.

![The submitted coils](docs/fig/coils.png)

*From left to right: all sixteen coils from above (grey: plasma); the four coils of the file in the (R, z) plane with cross-sections
of the plasma; side view; toroidal angle (horizontal) and poloidal angle of the coils. Blue: coil 1, orange: coil 2, green: coil 3,
red: coil 4; pale: symmetric images.*

The eight copies of the giant coils are interlinked: 26 of their 28 pairs are linked like two rings of a chain; the twins are not
linked with anything and can be pulled out (`code/links16.py`, `code/splittest.py`). Active limits are the total length, the
mean-square curvature of coil 1 and of both twin coils, the curvature of the giants, the coil-coil distance, the smallest allowed relative current
(coil 2) and the largest one (coil 3). The coil-plasma distance, the speed and the 2 MA rule are not active. The task sets no rule
against linked coils, but this is a solution of the posed mathematical problem, not a practical proposal: interlinked coils would
be very hard to build. All our sets with Q below 4.85282e-10 have linked coils (`code/linked_below_bar.py`: {nbelow} closed designs). A much smaller side search ({sepshare} of
the iterations) for sets whose sixteen coils can be pulled apart reached {unlinked} (`side/unlinked/`), which is above that value; this does not
show that such sets cannot be better. A coil with a net number of turns around the machine axis can never be separated from
its own symmetric image, so a separable set consists of coils without such a turn (`docs/unlinked.md`).

## Method

1. **Unknowns.** 399 numbers: 4 coils x 3 axes x 33 Fourier coefficients + 3 relative currents.
2. **Exploration engine** (`code/lm_engine3.py`, own code in JAX, FP64). Levenberg-Marquardt with the Gauss-Newton matrix of
   log J plus penalties for the admission limits. The Jacobian uses the closed form of the field change of a displaced filament.
   Batches of 192-256 designs run in parallel. Merit: F = log J + 2 x (weighted violations).
3. **Staged clan search from random starts** (`code/evo9.py` ... `evo12.py`, 31 Dec). A *clan* is everything that descends from one
   random start design. Clans climb a ladder of effort goals and compete only with clans of the same topology; known results are on
   tabu lists. Part of the search lives in the *ghost* landscape, in which the coil-coil limit is switched off and coils may pass
   through each other. These runs supply start designs in 33 classes of coil types (number of turns around the plasma and around the
   machine axis). The best set certified from these runs alone has {independent} (`side/independent/`).
4. **Batched SQP engine** (`code/deep.py`, 1 Jan). The exploration engine gets stuck where several limits are active at once; its merit
   says little about the value that can be reached (designs ranked 1,000th and worse became the best ones). `deep.py` treats all limits
   as constraints of a quadratic programme and runs 128 designs at once:
   Gauss-Newton matrix of log J, positive part of the curvature of the constraints written as sums of squares, dual interior-point
   solver, one second-order correction step, exact penalty function. Peaks of the curvature bound and contact points are located
   exactly (sign change of the slope, then Newton), otherwise the descent jams.
5. **Ghost and ramp** (`code/ghostramp.py`). Every start design first descends with the coil-coil limit off. The few minima found
   there show what a family could reach if the limit cost nothing; only families below log J = -22.95 (J = 1.08e-10) go on. Then the limit is
   closed slowly (0.02 m to 0.095 m in 200 iterations), from the ghost minimum as it is and with every combination of its crossings led
   past each other on the other side, and the descent continues at the full limit until it converges. A whole family is searched
   in minutes this way.
6. **Search for other arrangements** (1 Jan, from 03:00 UTC). A filter with successive halving (`code/stream.py`) runs the exploration
   engine for 20 iterations at a time and drops a design as soon as it falls behind the values that later winners had at the same age: 100 to 150
   designs per second and GPU. Behind it `deep.py` follows the survivors. It was used
   - with changed copies of known minima, with and without the coil-coil limit (`code/ghosthop.py`: coils replaced from a library of 5,700, exchanged,
     merged, split, moved, led past each other, or rejoined with their own mirror images, `code/reconnect.py`);
   - with fresh random designs (`code/founders.py`, `code/knots.py`), to see whether the list of families is complete;
   - with random openings of every ghost family (`code/thd.sh`);
   {novelty}
   {twin}
   None of these found a better arrangement than the one that was known at 02:01 UTC on 1 Jan.
7. **Basin hopping between deep minima of the best arrangement** (`code/deephop.py`, `code/deepgen.py`): sections or whole coils exchanged between minima, other
   parametrisations, displacements along soft directions. A child is stopped as soon as it falls into a known minimum. The last run (`runs/hop_c`) started
   only from closed designs whose ancestry is recorded without a gap back to a random start design; the submitted set comes from it.
8. **Exact finishing** (`code/finish.py`, `code/polish7.py`). SQP with the analytic Hessian of all constraints, first with smooth coils, then
   with the polygons and guarded bounds of check.py itself, then a few restoring steps until every bound holds with zero tolerance. Then
   `check.py`; a new best is registered automatically (`code/record.py`). The end designs of `deep.py` in the best arrangement differ by up to 1 % in J and by
   the way the 16 modes are distributed along the large coils; the 22 best ones were polished.

## What limits the value

With the coil-coil limit switched off the best design goes from J = 1.19e-10 to 0.44e-10. In that minimum the large coils cross
each other at four places in the hole of the torus, 2 to 3 cm apart, and the twin coils lie on top of each other, 2 to 4 cm apart at their sides.
Opening these gaps to 0.095 m costs a factor of 2.7. Two contacts carry nearly all of it (`code/pairlim.py`: a limit of its own
for every pair of coils, `analysis/pair_price.json`):

| Coil-coil limit switched off for | Lowest J |
|---|---|
| nothing | 1.19e-10 |
| the two twin coils | 0.60e-10 |
| the crossing of coil 1 with its own image at the inboard side (R = 0.76 m) | 1.02e-10 |
| both of these | 0.46e-10 |
| everything except these two | 1.13e-10 |
| everything | 0.44e-10 |

The inner twin coil carries a smaller, opposite current and cancels the ripple of the outer one at the plasma; this works better the
closer the two lie together.

The most important limit is nevertheless the total length. Effect of relaxing each limit by 1 % at the submitted design (`code/multipliers.py`,
`analysis/multipliers_best.json`):

{prices}

In the staged search of 31 Dec 26 m instead of 24.1 m lowered the best F by 2.6, a factor of 13 (`log.md`, 09:19 UTC).

The cap of 16 Fourier modes is felt as well: the long coils still have coefficients of 2 to 7 mm at the highest order, and the outer part of coil 1 is passed
at nearly the largest allowed speed ({vmax} of 4 m/rad). But it costs little. Continued with 24 or 32 modes per coil (not admissible), J falls by less than 2 % (`code/bandwidth_test.py`).

## How well the search is covered

{coverage}

## Validation of the GPU code

**Values and gradients against the functions of check.py itself** (`code/validate_direct.py`), at both resolutions, for {vd_n}:

{vtable}

{vside}

The exact polisher works with the bounds of check.py (the clearance, which is not active, is only estimated). The two search engines are screening tools. `deep.py` uses smooth distances
and 144 nodes per coil; the exploration engine samples the limits coarsely (without the error terms of check.py), so its designs can violate them slightly; they
serve as start designs only. Every registered design went through the exact polisher and check.py.

Further tests, repeated after each change:

| Routine | Compared on | Largest deviation |
|---|---|---|
| exploration engine on the two grids of check.py: J, relative, coarse / fine (`code/validate_all.py`) | 24 random admissible designs, {nval} registered designs | {val_J} |
| dJ/dx of it against central differences of check.py, random / registered designs, relative to abs(grad J) | the same | {val_grad_r} / {val_grad_f} |
| Jacobian of the constraints of `deep.py`, and its gradient of J, against differences (`code/validate_deep.py`) | {deep_n} designs of the search | {deep_g} (gradient) |
| Jacobian of the constraints of `polish7.py` against differences (`code/validate_polish3.py`) | 3 registered designs, 20 disturbed copies | {p7_jac} |

The link numbers and the gradient of the 2 MA rule were tested separately (log.md, 2026-12-31T06:57:48Z).

**Is J converged?** With check.py's own functions on finer grids than the protocol asks for (`code/robust.py`):

{fine}

{lines}

**How exact would the coils have to be?** J after random smooth displacements of the four coils (rigid motion plus three
harmonics, images by symmetry, 16 samples each). Values of J far below 1e-9 are statements about ideal filaments:

{shift}

## What did not work

- **Four modular coils.** The usual arrangement has a sharp best value near J = 2.16e-9, found hundreds of times.
- **Racing by rank.** In the first four versions children were compared with each other after 30-100 iterations. Their
  rank there says almost nothing about the final success; comparison with the parent doubled the yield.
- **Replacing a coil** in a mature design never succeeded while the child was compared with its mature parent; it became
  one of the best moves once such children were raced against each other. That led to clans and leagues.
- **A jammed polisher taken for a converged one.** Until 22:50 UTC on 31 Dec every design was finished with `code/polish2.py`. It stopped because
  sampled bounds jumped (curvature peaks between nodes, a contact point missing in the list), not because a minimum was reached. Its "converged"
  value for the design of that time (J = 1.2128e-10) was 1.9 % above the minimum the same design reached later (1.1906e-10), and such
  end points looked like many separate minima. Corrected in the log at 23:37 UTC; the same fault came back twice in
  `deep.py` and was removed there.
- **Ranking by the coarse merit F.** Within one class the deep value is nearly independent of F; the search selected by it for 20 hours.
- **Going back to abandoned designs.** 302 designs that earlier runs had left after fewer than 150 children were developed further
  (`runs/ripe_a`): they improved by up to 0.6 in log J, but only to the known second-best type (F = -22.53).
- **Another coil as the reference.** The task measures the currents against the first coil of the file. With each of the other three coils in that
  place the current limits become others, but the best J is 2.4e-10 or worse (`code/reftest.py`). All 104 minima below log J = -22.2 that were
  known at 12:31 UTC on 1 Jan in the landscape with the limit between small coils only were started again in the same way (`code/semi_ref.py`, 312 descents):
  no new minimum below -22.5. The random designs have
  any of their coils in first place; the lowest minimum with a small coil there is 1.49e-10 (two large and two small coils, `FREE=plasma`).
- **Coils that run around the plasma against the others.** The best admissible class of this kind stops at J = 4.4e-10 even without the coil-coil limit.
- **A fifth coil, higher Fourier order, temporarily longer coils** brought nothing (order 12: F = -22.65, 14: -22.77, 16: -22.81,
  20: -22.814) or are not allowed by the format.
- **Coils with many turns.** Several turns around the plasma: even without the coil-coil limit the best log J is 2 (two turns) to 6 (three turns) above
  that of the best families (table of the classes by turns around the plasma). A coil with two turns around the machine axis does better, 1.79e-10 at the full
  limits, but not well enough. Three turns around the axis were sampled little (5,389 designs in the scan of the coil types, five in the archives of the staged
  searches); their best log J is -20.8 without the coil-coil limit, 3 above the best families.
- **An even parametrisation of the giant coils** shifts them by 1-2 cm (16 harmonics are not enough) and ends in worse
  minima; only coils that can be refitted within 2 mm are changed.
- **Exact second derivatives** help in polishing but not in the search, where the Gauss-Newton matrix is more robust.
- **Errors of mine.** The first league for coils in the opposite sense spent an hour of GPU time mostly on a class that no allowed currents can bring below
  the 2 MA rule (1 Jan, 08:09 UTC). A sign error in the descriptors (`centroid_canon`, fixed 2026-12-31T04:53Z) destroyed all children
  of parents with a coil outside the first quadrant. The 2 MA rule was missing in the GPU code until
  2026-12-31T06:57Z; the class with one plasma-linking coil looked best (F = -22.92) but had 4 MA, and check.py
  rejected it. Registered results were not affected in either case, search time was lost. Until 2026-12-31T19:41Z this file
  called a side result with Q = 1.17517e-9 a set "without any linked coils" because the link number of every pair is zero.
  That test is not sufficient; its long coils are linked like a Whitehead link. Corrected, see `docs/unlinked.md`.
