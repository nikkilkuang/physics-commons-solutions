> **Note added while packaging this submission (2027-01-02).** This is the run's own `README.md`, unchanged below this note
> except for three passages that repeated the wording of our runner prompt and are reworded here: the names of the two bench
> runs in the first table (now "bench run op56-stell-opus56-1 (Claude Opus 5.6, run on 2026-12-21, released)" and "bench run
> a63-stell-astra63-1 (GPT-6.3 Astra, run on 2026-12-12, released)") and "below the best value that we knew of" in the section
> "What is claimed, and what is not". The run wrote it by 2027-01-02 02:07 UTC. Our summary, with our own checks, is `README.md` of this folder, and the statement
> of the submission is `statement.md`. Read this file with four corrections:
> 1. The best value known before this work, 4.85282e-10, was re-checked on 2 Jan 2027; nothing newer was found.
> 2. The public record of that bench run (`op56-stell-opus56-1`) shows the same kind of coil arrangement as this design: two
>    long coils around the plasma with relative currents 1 and 0.5, and two nearly coincident short loops with opposite
>    currents (`README.md`, "The design"). The run had no access to it.
> 3. The two small coils are oriented oppositely; the relative currents in the file (0.5 to 1.5) are magnitudes with respect
>    to each curve's own orientation.
> 4. The margins under "Admission margins" are those of check.py's guarded bounds. The true curves meet every limit with a
>    real margin (total length 24.093 m, closest pair 0.0950084 m, largest curvature 5.228 /m, largest mean-square curvature
>    5.342 /m², clearance 0.358 m; `README.md`, "Margins").
>
> *(End of the note. The text below is the run's file, unchanged except for the passages named in the note.)*

# Stellarator coils for the Landreman-Paul QA boundary (Physics Commons Problem 36)

| Quantity | Value |
|---|---|
| **Q (check.py)** | **1.197420e-10** |
| J coarse | 1.1855618747e-10 |
| J fine | 1.1855618850e-10 |
| abs(J coarse - J fine), relative | 8.7e-09 (limit 5e-3) |
| check.py milestone | L4 (Q <= 2.659043e-10) |
| best value known to us (31 Dec 2026) | 4.85282e-10 |
| difference to it | -3.65540e-10 |
| ratio | 4.05 times smaller |
| largest local normal field, B.n / B | 5.62e-05 (fine grid of the protocol) |
| file | `submission/coils.json`, sha256 `738804675dcbe29257c57f51941f8feb0a5d9ea476815bd9281cf45a98173808` |

Found 2027-01-01T10:21:01Z by the exact finishing of a design from the basin hopping (steps 7 and 8 of the method); the complete ancestry is described under "Reproduction". Record, with the names of runs and designs used in `log.md`: exact finishing (polish7, 561 smooth iterations) of runs/hop_c:0:120: child of 0:103 (section d:26 0.2343), rng [3, 0, 5792]; command `code/finish.py runs/finish_t 1 runs/hop_c`; seed / origin finish:runs/finish_t:0<runs/hop_c:0:120; code commit d64501c+dirty.

### Comparison

| Result | Q | Q / ours |
|---|---|---|
| this work | 1.197420e-10 | 1.00 |
| best known before: bench run op56-stell-opus56-1 (Claude Opus 5.6, run on 2026-12-21, released) | 4.85282e-10 | 4.05 |
| second best: bench run a63-stell-astra63-1 (GPT-6.3 Astra, run on 2026-12-12, released) | 6.65918e-10 | 5.56 |
| best accepted Physics Commons result (#837) | 2.207466e-9 | 18.44 |
| record in the checker (published 2022 design, re-optimised) | 2.659043e-9 | 22.21 |

### Admission margins (geometry block of check.py)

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

| Coil | Length (m) | Curvature max (/m) | Mean-square curvature (/m2) | Relative current | Current (MA) |
|---|---|---|---|---|---|
| 1 | 8.354 | 5.2500 | 5.3500 | 1.0000 | 0.891 |
| 2 | 8.439 | 5.2500 | 3.4975 | 0.5000 | 0.446 |
| 3 | 3.892 | 4.4412 | 5.3500 | 1.5000 | 1.337 |
| 4 | 3.415 | 3.5720 | 5.3500 | 0.5820 | 0.519 |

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
be very hard to build. All our sets with Q below 4.85282e-10 have linked coils (`code/linked_below_bar.py`: 12,744 closed designs). A much smaller side search (about 4 % of
the iterations) for sets whose sixteen coils can be pulled apart reached Q = 1.65158e-09 (`side/unlinked/`), which is above that value; this does not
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
   machine axis). The best set certified from these runs alone has Q = 1.2318e-10 (`side/independent/`).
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
   - with a search for families that are not on the list (`code/novelty2.sh`; `runs/stage_r` and `runs/stage_s`): staged evolution without the coil-coil limit in which every known ghost minimum is tabu, then deep descents of its best designs. Effort so far: 49 million iterations, 411,881 designs in 2,437 clans. From them 1,152 designs were followed in 3 rounds; 297 reached a ghost minimum that was known already, one reached a new one below log J = -22.95 (-23.09). Closed slowly it reaches nothing useful, best J at the full limits 4.2e-10 (family 27 in the table below). The best of the other designs stayed at log J = -22.92.
   - with closings from other relative positions of the two coils that run side by side (`code/twin_closings.py`, 3,239 closings of all 27 families): nothing better;
   - in a landscape between the two (`code/semi.py`): the coil-coil limit acts only between coils that link neither the plasma nor the machine axis, all other pairs are free.
     A closed design always lies above a minimum of this landscape, so its minima say which arrangements can compete at all. It was searched with random designs, changed copies of known minima and all archives
     (numbers and results below, "How well the search is covered"). All minima found there below 1.186e-10, the value of the submitted design, lie in its basin; closed with all 16 combinations of the sides of their four crossings
     (`code/semi_close.py`) they lead to the submitted design or to worse ones;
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

| Limit | J changes by |
|---|---|
| total length, 24.1 m | -31.4 % |
| range of the relative currents, 0.5 to 1.5 (both ends by 0.01) | -3.9 % |
| mean-square curvature, 5.35 /m2 | -3.3 % |
| coil-coil distance, 0.095 m | -2.1 % |
| curvature, 5.25 /m | -0.3 % |
| coil-plasma distance, speed, fourth derivative, 2 MA | 0 (not active) |

In the staged search of 31 Dec 26 m instead of 24.1 m lowered the best F by 2.6, a factor of 13 (`log.md`, 09:19 UTC).

The cap of 16 Fourier modes is felt as well: the long coils still have coefficients of 2 to 7 mm at the highest order, and the outer part of coil 1 is passed
at nearly the largest allowed speed (3.99 of 4 m/rad). But it costs little. Continued with 24 or 32 modes per coil (not admissible), J falls by less than 2 % (`code/bandwidth_test.py`).

## How well the search is covered

**In short.** Could another arrangement of the coils do better? The question is decided in relaxed landscapes, in which some of the coils may pass through each other. Every design that meets all limits flows down to some minimum there (it lies in the *basin* of that minimum); so only a basin with a minimum below 1.186e-10, the value of the submitted design, can hold a better design. Two such landscapes were searched with 3.6 million designs (random ones, changed copies of known minima, coils exchanged between known minima, half known and half random ones), and 20,835 batched descents followed the survivors and all earlier results. All minima found below 1.186e-10 lie close together (descriptor distance at most 0.07) and are counted as one basin, that of the submitted design; the lowest minimum found outside it is 1.24e-10. With all limits on, this basin splits into several linking patterns of the coils; six of them reach 1.186e-10 to 1.408e-10, the others stay at 2.3e-9 or more. The submitted design has the best pattern, and basin hopping with 28,343 changed copies found nothing below it. These are random searches: evidence, not a proof. The details follow in the order of the work.

Terms: log is the natural logarithm. A *ghost minimum* is a minimum found without the coil-coil limit, a *family* a group of similar ghost minima. For the *descriptor distance* of two designs every coil is described by its length, the absolute values of the three coordinates of its centroid and its radius of gyration; the distance is the largest difference of any of these numbers (in m) for the best assignment of the coils. Designs within 0.07 of the submitted one (or of its minimum in a relaxed landscape) are counted as its basin.

**All classes of coils, limit off and limit on** (`code/ghostramp.py`). The start list held 28,206 different designs of 33 classes: the best ones of every clan of all earlier runs, in the order of F. The survey was stopped after 11,083 descents without the coil-coil limit (18 classes), when new minima had become rare: 161 came from the first 500 designs, 13 from the last 7,700. 193 different ghost minima lie below log J = -22.95 (J = 1.08e-10, just below the submitted design); they were closed in 4,801 ways. A class is named by the turns of its four coils around the plasma and around the machine axis.

| Class | Ghost minima below -22.95 | Lowest J, limit off | Lowest J, limit on |
|---|---|---|---|
| 1,1 + 1,1 + 0,0 + 0,0 | 175 | 4.33e-11 | 1.1878e-10 |
| 1,1 + 0,1 + 0,0 + 0,0 | 18 | 8.60e-11 | above 1.38e-10 |

23 classes had got fewer than 64 descents, 15 of them none. Their up to 96 best designs were followed later without any cut (`code/class_survey.py`, 1,435 descents of 500 iterations): the lowest value is log J = -22.41 (class 1,1 + 0,2 + 0,0 + 0,0), far from the -22.95 that is needed. Table of all classes: `docs/classes.md`.

**Fresh random designs and closings of all ghost families** (`code/stream.py`, `code/fo.sh`, `code/thd.sh`, `code/patient.py`, `code/family_table.py`). Ghost minima that look alike form a family; 26 families lie below log J = -22.95. 663,410 fresh random designs (no earlier result used) went through a fast filter without the coil-coil limit; 96 of them reached values below -22.95, and none of these fell into a family that was not known before. Every family was then brought to the full limits: by 82,877 random openings (crossings led past each other on random sides, random displacements up to 7 cm; the 1,522 most promising ones were followed; most of them were recognised as known designs after 30 iterations, so the 76 best ones, up to six per family, were made again from their seeds and followed to convergence with `code/reopen.py`), by 208 patient closings (limit raised slowly over 400 iterations, then 1,100 iterations at the full limit, no threshold) and by the systematic closings of `code/twin_closings.py` and `code/enum_closings.py` (see "Method", 6).

The good fresh designs were made again from their seeds to see where they end (`code/fresh_hits.py`): 101 of them are below -22.95 after 300 iterations, in 16 of the 26 families (column "Fresh hits"). The other 10 families were reached only by the evolution runs, so further rare families may exist.

| Family | Class | Ghost minima | Fresh hits | J, limit off | J, limit between small coils only | Best J at the full limits | Best J outside the basin of the submitted design |
|---|---|---|---|---|---|---|---|
| 1 | 1,1 + 1,1 + 0,0 + 0,0 | 77 | 23 | 4.31e-11 | 9.60e-11 | 1.20e-10 (S) | 1.58e-10 |
| 2 | 1,1 + 1,1 + 0,0 + 0,0 | 34 | 2 | 4.38e-11 | 9.54e-11 | 1.19e-10 (S) | 1.53e-10 |
| 3 | 1,1 + 1,1 + 0,0 + 0,0 | 50 | 15 | 4.46e-11 | 1.26e-10 | 1.51e-10 | 1.51e-10 |
| 4 | 1,1 + 1,1 + 0,0 + 0,0 | 17 | 0 | 5.30e-11 | 2.24e-10 | 2.79e-10 | 2.79e-10 |
| 5 | 1,1 + 1,1 + 0,0 + 0,0 | 30 | 1 | 5.46e-11 | 9.54e-11 | 1.19e-10 (S) | 1.60e-10 |
| 6 | 1,1 + 1,1 + 0,0 + 0,0 | 73 | 6 | 5.94e-11 | 9.56e-11 | 1.19e-10 (S) | 2.22e-10 |
| 7 | 1,1 + 1,1 + 0,0 + 0,0 | 14 | 2 | 6.38e-11 | 4.10e-10 | 4.36e-10 | 4.36e-10 |
| 8 | 1,1 + 1,1 + 0,0 + 0,0 | 7 | 0 | 6.58e-11 | 1.49e-10 | 1.19e-10 (S) | 4.12e-10 |
| 9 | 1,1 + 1,1 + 0,0 + 0,0 | 3 | 0 | 6.90e-11 | 3.61e-10 | 3.79e-10 | 3.79e-10 |
| 10 | 1,1 + 1,1 + 0,0 + 0,0 | 8 | 1 | 7.09e-11 | 2.76e-10 | 3.47e-10 | 3.47e-10 |
| 11 | 1,1 + 1,1 + 0,0 + 0,0 | 16 | 0 | 7.46e-11 | 9.54e-11 | 1.20e-10 (S) | 1.52e-10 |
| 12 | 1,1 + 1,1 + 0,0 + 0,0 | 8 | 1 | 7.57e-11 | 2.14e-10 | 1.24e-10 (S) | 1.58e-10 |
| 13 | 1,1 + 1,1 + 0,0 + 0,0 | 25 | 7 | 7.74e-11 | 2.19e-10 | 2.53e-10 | 2.53e-10 |
| 14 | 1,1 + 1,1 + 0,0 + 0,0 | 1 | 0 | 7.77e-11 | 3.92e-10 | 3.93e-10 | 3.93e-10 |
| 15 | 1,1 + 1,1 + 0,0 + 0,0 | 13 | 11 | 7.81e-11 | 3.34e-10 | 3.34e-10 | 3.34e-10 |
| 16 | 1,1 + 1,1 + 0,0 + 0,0 | 2 | 0 | 8.18e-11 | 9.59e-11 | 1.90e-10 (S) | 2.10e-10 |
| 17 | 1,1 + 1,1 + 0,0 + 0,0 | 28 | 6 | 8.20e-11 | 1.68e-10 | 1.88e-10 | 1.88e-10 |
| 18 | 1,1 + 1,1 + 0,0 + 0,0 | 12 | 11 | 8.33e-11 | 2.84e-10 | 3.15e-10 | 3.15e-10 |
| 19 | 1,1 + 1,1 + 0,0 + 0,0 | 4 | 0 | 8.41e-11 | 1.51e-10 | 1.20e-10 (S) | 1.58e-10 |
| 20 | 1,1 + 0,1 + 0,0 + 0,0 | 7 | 4 | 8.60e-11 | 1.61e-10 | 2.02e-10 | 2.02e-10 |
| 21 | 1,1 + 1,1 + 0,0 + 0,0 | 7 | 8 | 8.86e-11 | 2.17e-10 | 2.17e-10 | 2.17e-10 |
| 22 | 1,1 + 0,1 + 0,0 + 0,0 | 10 | 1 | 9.17e-11 | 5.17e-10 | 2.02e-10 | 2.02e-10 |
| 23 | 1,1 + 1,1 + 0,0 + 0,0 | 9 | 2 | 9.56e-11 | 2.21e-10 | 2.53e-10 | 2.53e-10 |
| 24 | 1,1 + 1,1 + 0,0 + 0,0 | 1 | 0 | 1.05e-10 | 1.49e-10 | 1.19e-10 (S) | 1.70e-10 |
| 25 | 1,1 + 0,1 + 0,0 + 0,0 | 1 | 0 | 1.05e-10 | not possible | none | none |
| 26 | 1,1 + 1,1 + 0,0 + 0,0 | 3 | 0 | 1.07e-10 | 2.84e-10 | 3.12e-10 | 3.12e-10 |
| 27 | 1,1 + 0,1 + 0,0 + 0,0 | 1 | - | 9.35e-11 | 3.32e-10 | 4.15e-10 | 4.15e-10 |

All values at the full limits belong to converged, stored end designs. (S): the best design of families 1, 2, 5, 6, 8, 11, 12, 16, 19, 24 lies in the basin of the submitted design (1.186e-10 after the long descents; the closings here are shorter). The best of the other families are family 3 with 1.51e-10 and family 17 with 1.88e-10. No closing of family 25 met all limits with J below 2e-9. The first survey found 193 of the ghost minima in the third column, later runs the others; family 27 was found last, by the search for families that are not on the list (`code/novelty2.sh`), after the "fresh hits" had been counted.

**Limit on between the small coils only** (`code/semi.py`, `code/semi_minima.py`). Without any limit the small coils lie on top of each other, and opening this contact costs a factor of 2 in every family; the crossings of the giant coils cost much less. Therefore the 27 families were followed once more with the coil-coil limit acting between coils that link neither the plasma nor the machine axis (images included), all other pairs free: 805 descents from all their ghost minima, the small coils moved apart to six sides. A design at the full limits always lies above a minimum of this landscape, so a family needs a value below 1.186e-10 here to compete. Minima found:

| J, limit between small coils only | Families that lead there |
|---|---|
| 0.95e-10 | 1, 2, 5, 6, 11, 16 |
| 1.24e-10 | 2, 3, 5 |
| 1.49e-10 | 8, 11, 24 |
| 1.51e-10 | 1, 19 |
| 1.59e-10 | 11 |
| 1.61e-10 | 20 |
| 1.66e-10 | 1, 19 |
| 1.68e-10 | 17 |
| 1.73e-10 | 11 |
| 1.80e-10 | 8, 11, 24 |

These descents miss minima: some families have designs at the full limits (table above) that are better than their value here. Therefore the same was done from every design that ever converged at the full limits (`code/semi_pool.py`, `code/semi_deep.py`): 36,499 end designs of all deep runs, 1,235 different ones with J below 4.2e-10 followed. They end in 91 minima; the lowest are

| J, limit between small coils only | Designs that lead there | Best J of them at the full limits |
|---|---|---|
| 0.95e-10 | 104 | 1.19e-10 |
| 1.26e-10 | 73 | 1.51e-10 |
| 1.49e-10 | 75 | 1.89e-10 |
| 1.51e-10 | 14 | 1.58e-10 |
| 1.55e-10 | 5 | 2.20e-10 |
| 1.57e-10 | 1 | 2.12e-10 |
| 1.60e-10 | 32 | 2.10e-10 |
| 1.67e-10 | 4 | 2.33e-10 |

Only the first is low enough to compete with the submitted design, and the submitted design lies in its basin. So does the best design with other coil types (one giant and one modular coil, 1.33e-10): when coils may pass through each other, the number of their turns around the machine axis can change.

Its four crossings closed slowly with all 16 combinations of sides (`code/semi_close.py`, 96 closings; A: coil 2 with its own image, B and C: the closer and the wider one of the two crossings of coil 1 with coil 2 or its image, D: coil 1 with its own image):

| Crossings led past on the other side | J at the full limits |
|---|---|
| A | 1.192e-10 |
| none | 1.197e-10 |
| C | 1.223e-10 |
| B | 1.224e-10 |
| B + C | 1.318e-10 |
| A + C | 1.330e-10 |
| A + B | 1.330e-10 |
| A + B + C | 1.408e-10 |
| the other 8 (D among them) | 2.3e-9 or more |

Below 1.186e-10 17 variants of this minimum are known (4 groups by the wider criterion, distance 0.06, of the counts below), all within a descriptor distance of 0.07 of the lowest one. Each was closed with all 16 combinations of sides (`code/semi_low.py`, `code/semi_close.py`, 272 closings, the six best of each continued to 3,500 iterations). The best closings of 16 of them end between 1.1860e-10 and 1.192e-10 in the batched engine (the submitted design has 1.1859e-10 there), 4 of them within 0.05 % of the submitted design and none below it; the last one ends at 1.241e-10.

Sorted by how the coils are linked (`code/linktype.py`), all closings below 2.07e-10 show 6 different linking patterns, and every one of them was reached from all 17 variants. Their lowest values: 1.186e-10, 1.197e-10, 1.223e-10, 1.319e-10, 1.330e-10, 1.408e-10. The first is the pattern of the submitted design. The other eight combinations, those with crossing D on the other side, are poor local minima: 128 of these closings continued for 2,500 iterations without any threshold (`code/close_more.py`) stay at 2.3e-9 or more.

The low values of the designs with rings around the axis cannot be used. There the rings and the large loops pass through each other at 5 to 13 places (basin of the submitted design: 4), and this is expensive to undo: 10 low minima with rings (1.24e-10 to 1.64e-10) were closed in 736 ways (`runs/th_calib/semi_close_ring.npz`, `semi_close_ring1.npz`); 9 of them end at 9.71e-10 or more at the full limits, one reaches 2.03e-10. In the other kinds the crossings cost a factor of 1.05 to 1.4.

Search for further minima of this landscape. The exploration engine judges new designs here (20 iterations at a time, a falling limit at every age), the survivors are followed with the batched SQP engine (14,031 descents in all, `code/semi_stream.py`, `code/hop_loop.sh`, `code/semi_deep.py`); besides, 78,054 designs of all archives were screened and one evolution run was made (`code/semi_screen.py`, `code/evo14.py`).

| Start designs | Number | Arrived in a known minimum during the scan | Passed all limits (the different ones of them were followed) |
|---|---|---|---|
| random designs of any kind (`founders.py`) | 4,224 | - | 0 |
| random designs with two large loops around the plasma (`skeleton.py`) | 1,112,415 | 412 | 2,215 |
| random designs, wider mixture: one to three large loops, rings, coils with two turns | 151,983 | 5 | 78 |
| changed copies of known minima (`semi_hop.py`) | 278,196 | 72,503 | 10,991 |

Below 1.69e-10 38 different minima are known; the scans reached 37 of them, 761 times in all, 7 of them only once. The lowest minimum for every combination of coil types, without the basin of the submitted design (minima within a descriptor distance of 0.07 of its lowest one):

| Coils | Minima below 2.1e-10 | Lowest J, limit between small coils only |
|---|---|---|
| 1 large loop around plasma and axis, 1 ring around the axis, 2 small loops | 54 | 1.24e-10 |
| 2 large loops around plasma and axis, 2 small loops | 52 | 1.24e-10 |
| 1 large loop around plasma and axis, 2 rings around the axis, 1 small loop | 37 | 1.29e-10 |
| 1 loop with two turns around the axis, 3 small loops | 126 | 1.79e-10 |
| 1 large loop around plasma and axis, 1 coil around the plasma only, 2 small loops | 4 | 1.91e-10 |

None of them is below 1.186e-10, the value of the submitted design, so none of these basins can hold a better design.

For designs with two large and two small loops the three ways of searching can be compared (`code/recapture.py`): below 1.69e-10 19 minima are known; 17 were reached from the evolution runs and archives, 10 from random designs (all 10 of them known from the first), 18 from changed copies (16 of them known). Below 2.07e-10 the numbers are 56; 53; 23 (23); 52 (49). The random designs are the only independent sample: every minimum they reached was known before. A capture-recapture estimate from the archives and the changed copies gives 19 and 56 minima in all; since the copies start from known minima, these are lower estimates. So the minima that are easy to reach are known; some with small basins may be missing.

A tighter variant of the same idea (`FREE=plasma`): only coils that go around the plasma may pass through each other, rings and small loops keep their distance from all coils. The basin of the submitted design has the same minimum there. All 1,235 converged closed designs and 190,002 changed copies of the minima they lead to were followed (6,804 batched descents, with those named next). Then the coils of the known minima were exchanged systematically: the two large loops of one minimum with the two small ones of another, 97,902 of the 240,590 ordered pairs of 491 minima, those with the lowest sum of their values first (`code/semi_cross.py`); and one large loop of a minimum with a large loop of another, 70,714 of 494,208 designs. Half known, half random designs followed: the two small loops of a known minimum with two new random large loops (810,421 designs), the two large loops of a known minimum with new random small ones (65,094 designs), and the small loops of the eight lowest minima with random large loops of a much wider range of shapes (855,995 designs; `code/semi_mix.py`). The 1,512 different designs of these searches that passed all limits of the filter were followed with the batched SQP engine; 1,020 ended below 2.07e-10, 6 of them in one minimum that can be called new (1.71e-10; the nearest known minima differ by 0.04 in the descriptors and 0.11 in log J), all others in minima that the other searches know. The searches with two random large loops are a further sample for the completeness of the list (`code/recapture2.py`): below 1.69e-10 they reached 16 of the 21 minima known from all other searches, 1836 times in all, and no unknown one; below 2.07e-10 35 of 65 and no unknown (the one just named is counted as a variant of a known one here), which gives an estimate of 21 and 65 minima in all. Two coils of every such design come from a known minimum, so these are lower estimates, too. Two evolution runs from random starts searched this landscape with all known minima on the tabu list (`code/evo15.py`, `code/semi_loop2.sh`; 17 million iterations, 130,047 designs); of their 2,121 best designs, followed in the same way, 54 ended below 2.07e-10, all of them in minima that were known before. In the first round of one of them (refusal radius 0.15) five clans with random start designs ran to below 2.07e-10 next to the minimum of the submitted design before they were refused. The lowest minimum for every combination of coil types, without the basin of the submitted design (minima within a descriptor distance of 0.07 of its lowest one):

| Coils | Minima below 4.2e-10 | Lowest J |
|---|---|---|
| 2 large loops around plasma and axis, 2 small loops | 231 | 1.25e-10 |
| 1 loop with two turns around the axis, 3 small loops | 176 | 1.79e-10 |
| 1 large loop around plasma and axis, 1 ring around the axis, 2 small loops | 72 | 1.87e-10 |
| 1 large loop around plasma and axis, 3 small loops | 73 | 2.28e-10 |
| 1 large loop around plasma and axis, 1 coil around the plasma only, 2 small loops | 21 | 2.29e-10 |
| 1 loop with two turns around the axis, 1 ring around the axis, 2 small loops | 2 | 3.82e-10 |

Again nothing else comes below 1.186e-10.

**Systematic scan of all combinations of coil types** (`code/knots.py`, `code/fod.sh`). The older class lists used typical coil lengths and left out combinations that only fit with compact coils. All 771 combinations whose shortest possible length is below 24.1 m (up to four turns around the plasma, up to three around the axis, both senses) were sampled with 253,183 random designs without the coil-coil limit. Turns around the machine axis can change freely in this search, turns around the plasma cannot; the table is therefore sorted by the latter.

| Turns of the four coils around the plasma | Combinations | Random designs | Lowest log J in the filter (limit off) |
|---|---|---|---|
| 1 + 0 + 0 + 0 | 55 | 23,798 | -21.8 |
| 1 + 1 + 0 + 0 | 88 | 30,378 | -21.7 |
| 2 + 0 + 0 + 0 | 39 | 16,391 | -20.3 |
| 1 + 1 + 1 + 0 | 73 | 21,685 | -20.0 |
| 2 + 1 + 0 + 0 | 89 | 31,856 | -19.3 |
| 1 + 1 + 1 + 1 | 33 | 8,442 | -19.2 |
| 3 + 2 + 0 + 0 | 14 | 4,941 | above -18.5 |
| 2 + 1 + 1 + 0 | 81 | 24,423 | above -18.5 |
| 2 + 2 + 1 + 0 | 35 | 11,105 | above -18.5 |
| 4 + 1 + 0 + 0 | 14 | 4,371 | above -18.5 |
| 4 + 1 + 1 + 0 | 9 | 2,366 | above -18.5 |
| 3 + 1 + 1 + 0 | 28 | 8,059 | above -18.5 |
| 3 + 1 + 0 + 0 | 36 | 12,484 | above -18.5 |
| 2 + 2 + 0 + 0 | 28 | 11,147 | above -18.5 |
| 3 + 0 + 0 + 0 | 20 | 8,660 | above -18.5 |
| 3 + 3 + 1 + 1 | 1 | 130 | above -18.5 |
| 2 + 2 + 2 + 0 | 7 | 2,175 | above -18.5 |
| 3 + 3 + 1 + 0 | 2 | 331 | above -18.5 |
| 2 + 1 + 1 + 1 | 37 | 9,289 | above -18.5 |
| 3 + 2 + 1 + 0 | 13 | 3,452 | above -18.5 |
| 3 + 2 + 1 + 1 | 6 | 1,282 | above -18.5 |
| 4 + 0 + 0 + 0 | 11 | 4,412 | above -18.5 |
| 3 + 1 + 1 + 1 | 12 | 2,950 | above -18.5 |
| 2 + 2 + 2 + 1 | 5 | 1,066 | above -18.5 |
| 4 + 2 + 1 + 1 | 1 | 137 | above -18.5 |
| 2 + 2 + 1 + 1 | 18 | 4,527 | above -18.5 |
| 4 + 2 + 1 + 0 | 2 | 386 | above -18.5 |
| 4 + 2 + 0 + 0 | 3 | 739 | above -18.5 |
| 4 + 1 + 1 + 1 | 4 | 916 | above -18.5 |
| 3 + 3 + 0 + 0 | 3 | 693 | above -18.5 |
| 3 + 2 + 2 + 1 | 1 | 110 | above -18.5 |
| 3 + 2 + 2 + 0 | 2 | 360 | above -18.5 |
| 2 + 2 + 2 + 2 | 1 | 122 | above -18.5 |

4 designs of the scan were followed with `deep.py`; 0 fell into a new ghost minimum below -22.86. This scan only judges how the designs start: 98 % of them were dropped within 200 iterations. In the leading group 1 + 1 + 0 + 0 it stayed 2 in log J above minima that are known there (-23.86), so it shows which combinations start well, not that the others cannot compete.

**Classes by the turns around the plasma, with sign** (`code/signed_table.py`, `code/evo13.py`). Without the coil-coil limit a descent can change everything except the number of turns of each coil around the plasma, counted with its sense of current. Until 7 h on 1 Jan designs in which one coil runs against the others were rare: 5,295 of 185,042 archived designs, mostly by chance or from two leagues of `runs/stage_a`; then such classes got searches of their own (`runs/stage_n`, `runs/stage_q`). The table counts all archived designs of the staged searches without the limit. To compete, a class has to come below log J = -22.95.

| Turns of the four coils | Archived designs | Lowest log J (limit off) |
|---|---|---|
| 1, 1, 0, 0 | 61,386 | -23.84 |
| 1, 0, 0, 0 | 102,342 | -23.14 |
| 2, 0, 0, 0 | 24,851 | -21.74 |
| 1, 1, 0, -1 | 13,815 | -21.55 |
| 2, 0, 0, -1 | 5,101 | -21.11 |
| 1, 1, 1, 0 | 22,275 | -20.75 |
| 1, 1, -1, -1 | 625 | -20.27 |
| 2, 1, 0, 0 | 10,961 | -20.01 |
| 1, 1, 1, 1 | 1,971 | -19.97 |
| 2, 1, 0, -1 | 670 | -19.71 |
| 1, 1, 1, -1 | 1,164 | -19.71 |
| 2, 1, 1, 0 | 2,534 | -19.15 |
| 2, 1, 1, 1 | 2,968 | -18.91 |
| 2, 1, 1, -1 | 504 | -18.40 |
| 3, 1, 1, 1 | 2,858 | -17.66 |
| 2, 2, 1, 1 | 1,028 | -17.62 |
| 3, 0, 0, 0 | 1,074 | -17.57 |
| 3, 1, 1, 0 | 791 | -17.31 |
| 2, 2, 1, 0 | 744 | -17.15 |
| 2, 2, 0, 0 | 669 | -16.68 |
| 3, 0, 0, -1 | 35 | -16.16 |

Classes with fewer than 20 archived designs (1) are left out; the best value there is -13.34. The class (1, 0, 0, -1) cannot satisfy the 2 MA rule with any allowed currents: one coil would have to carry less than 0.3315 of the current of the other, the current box allows 0.3333 (lowest value without regard to this rule: -22.81).

**Other tests at the deep level**

| Test | Result |
|---|---|
| descents of all 3,350 archived designs of the two leading classes (`runs/deep_d`) | two giant coils: best J = 1.1860e-10; one giant and one modular coil: 1.3289e-10 |
| basin hopping from the deep minima of the leading family (`runs/hop_*`) | 28,343 children, 524 new minima, none below the best start minimum (log J = -22.8553) |
| long descents with the exact polisher, every class on its own (`runs/race_b`, `code/race_classes.py`) | two giant coils 1.188e-10; giant + modular coil 1.328e-10; coil with two turns around the axis 1.790e-10; giant coil + ring 1.874e-10; one giant coil 2.275e-10; no coil around plasma and axis 4.718e-10 (linked as well: `docs/unlinked.md`) |
| leading family from random starts (`code/recapture_class.py`, three runs without any earlier design; their generators make the coil types of this family often) | reached by 65 independent clans; an earlier run with unmodelled generators only (`runs/ghost_a`, seed 9801) reached it within 25 minutes |

This is evidence, not a proof of optimality: all lists come from random searches, and a family that none of the start designs belongs to would not be noticed.

## Validation of the GPU code

**Values and gradients against the functions of check.py itself** (`code/validate_direct.py`), at both resolutions, for 24 random admissible and all 25 registered designs:

| Largest deviation from check.py | `polish7.py` (exact finishing) | `deep.py` (batched descents) | `lm_engine3.py` (exploration) |
|---|---|---|---|
| J, coarse grid, relative | 1.0e-11 | 6.6e-05 | 6.4e-05 |
| J, fine grid, relative | 8.8e-09 | 6.6e-05 | 6.4e-05 |
| total length (m) | 3.6e-15 | 1.4e-06 | 1.3e-02 |
| coil-coil separation (m) | 7.1e-16 | 5.8e-05 | 1.5e-03 |
| coil-plasma clearance (m) | 5.4e-04 | - | - |
| curvature (/m) | 2.1e-14 | 1.4e-05 | 5.3e-02 |
| mean-square curvature (/m2) | 2.7e-15 | 1.5e-05 | 1.3e-01 |
| smallest speed (m/rad) | 4.4e-16 | 2.3e-04 | - |
| fourth-derivative bound | 9.1e-13 | 9.1e-13 | - |
| gradient of J against differences of check.py, relative to abs(grad J), random designs | 1.5e-07 | 4.5e-05 | 4.5e-05 |
| gradient of J against differences of check.py, relative to abs(grad J), registered designs, where abs(grad J) is about 1e-8 | 1.8e-06 | 1.3e-02 | 5.0e-03 |

The first stages of the exploration runs use a still coarser grid (96 nodes per coil, 16 x 36 surface points). There J deviates by up to 1e-05 (random designs) and 0.8 % (registered designs), and the gradient by up to 8e-04 and 43 % of abs(grad J).

The 3 side results in `side/` were compared in the same way (`analysis/validation_side.json`, `analysis/validation_side_v2_v3.json`): J agrees to 8.8e-09 (`polish7.py`), 7.7e-05 (`deep.py`) and 7.5e-05 (`lm_engine3.py`), the limits stay within the deviations of the table, except coil-coil separation (m) in `lm_engine3.py`: 3.1e-03.

The exact polisher works with the bounds of check.py (the clearance, which is not active, is only estimated). The two search engines are screening tools. `deep.py` uses smooth distances
and 144 nodes per coil; the exploration engine samples the limits coarsely (without the error terms of check.py), so its designs can violate them slightly; they
serve as start designs only. Every registered design went through the exact polisher and check.py.

Further tests, repeated after each change:

| Routine | Compared on | Largest deviation |
|---|---|---|
| exploration engine on the two grids of check.py: J, relative, coarse / fine (`code/validate_all.py`) | 24 random admissible designs, 25 registered designs | 1.1e-11 / 5.3e-12 |
| dJ/dx of it against central differences of check.py, random / registered designs, relative to abs(grad J) | the same | 8.3e-10 / 1.4e-06 |
| Jacobian of the constraints of `deep.py`, and its gradient of J, against differences (`code/validate_deep.py`) | 24 designs of the search | 2e-04 (gradient) |
| Jacobian of the constraints of `polish7.py` against differences (`code/validate_polish3.py`) | 3 registered designs, 20 disturbed copies | 3e-06 |

The link numbers and the gradient of the 2 MA rule were tested separately (log.md, 2026-12-31T06:57:48Z).

**Is J converged?** With check.py's own functions on finer grids than the protocol asks for (`code/robust.py`):

| Nodes per coil | Surface points | J | max abs(B.n)/B |
|---|---|---|---|
| 256 | 32 x 64 | 1.1855618747e-10 | 5.69e-05 |
| 512 | 64 x 128 | 1.1855618850e-10 | 5.62e-05 |
| 1024 | 128 x 256 | 1.1855618850e-10 | 5.70e-05 |
| 2048 | 192 x 384 | 1.1855618850e-10 | 5.72e-05 |

**Is the boundary a flux surface of the coil field?** `code/fieldlines.py` follows field lines with its own Biot-Savart routine (numba, RK4). A line that starts on the target boundary stays within 0.047 mm of it during 300 turns around the machine axis (rms 0.011 mm). Eleven lines between the axis and the boundary lie on nested surfaces; the rotational transform falls from 0.4227 near the axis to 0.4157 on the boundary.

![Points of eleven field lines (blue) and the target boundary (red) at the toroidal angles 0, 45 and 90 degrees](docs/fig/poincare.png)

**How exact would the coils have to be?** J after random smooth displacements of the four coils (rigid motion plus three
harmonics, images by symmetry, 16 samples each). Values of J far below 1e-9 are statements about ideal filaments:

| rms displacement (mm) | median J | range |
|---|---|---|
| 0.01 | 1.4e-10 | 1.3e-10 to 2.0e-10 |
| 0.03 | 3.9e-10 | 1.6e-10 to 7.9e-10 |
| 0.1 | 2.5e-09 | 7.8e-10 to 1.6e-08 |
| 0.3 | 2.0e-08 | 6.6e-09 to 7.2e-08 |
| 1 | 4.7e-07 | 1.4e-07 to 1.3e-06 |
| 3 | 2.6e-06 | 7.6e-07 to 7.0e-06 |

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

## Compute used

Status 2027-01-02T02:06Z.

| Quantity | Value |
|---|---|
| hardware | 2 x NVIDIA A100-SXM4-40GB, 16 CPU cores |
| GPU-hours occupied (two GPUs) | 89.3 (about 10 before 10:21 UTC on 31 Dec, sum of the recorded wall times of the runs; then 79.1 from one utilisation sample per GPU and minute) |
| mean GPU utilisation since 10:21 UTC | 86 % (88 % of the samples above 50 %) |
| CPU-hours (all processes of the container) | 176.4 |
| Levenberg-Marquardt iterations of one design (staged searches, runs with a state file) | 582 million |
| SQP iterations of one design in the batched descents (`deep.py`) | 12.4 million |

| Throughput (one A100, FP64, 399 variables) | Value |
|---|---|
| exploration engine (`lm_engine3.py`), full exploration fidelity (nq 128, 20 x 48 points on a half period), batch 256, free GPU | 4,004 design-iterations/s |
| the same, coarse fidelity | 6,548 design-iterations/s |
| staged searches as run (mixed fidelity, with all bookkeeping; mean of every run `stage_*`) | 3,200 to 5,100 design-iterations/s |
| batched SQP engine (`deep.py`: nq 144, 20 x 40 points, all limits as constraints), batch 64 / 128 / 256, free GPU | 509 / 729 / 765 design-iterations/s |
| the same in the searches, with bookkeeping and the exact finisher beside it (mean of every process of the runs gr_a, hop_b, hop_c) | 450 to 570 design-iterations/s |
| exact polisher (`polish7.py`), 8 processes on one GPU | 26 design-iterations/s |

Largest staged runs (million iterations; children started):

| Run | Million iterations | Starts |
|---|---|---|
| stage_a | 41.0 | 322,879 |
| stage_f | 37.1 | 337,533 |
| stage_r | 33.5 | 269,504 |
| stage_g | 26.9 | 232,630 |
| pool_r | 26.7 | 200,057 |
| ban_d | 26.2 | 185,622 |
| unl_s | 20.5 | 137,675 |
| stage_d | 19.2 | 347,052 |

Runs at the deep level (batched descents; finished descents):

| Run | Million iterations | Descents |
|---|---|---|
| gr_a | 2.71 | 15,884 |
| hop_c | 2.25 | 16,004 |
| hop_b | 1.49 | 11,159 |
| deep_b | 1.48 | 3,350 |
| deep_d | 1.16 | 3,350 |
| gh_a | 0.53 | 6,312 |
| deep_c | 0.44 | 1,016 |
| deep_e | 0.44 | 2,365 |
| rc_a | 0.37 | 2,893 |
| deep_a | 0.28 | 3,331 |
| rc_b | 0.24 | 1,289 |
| hop_t | 0.13 | 1,180 |


Searches in the two landscapes in which the coil-coil limit acts only for some of the pairs (1 Jan, from 10:26 UTC):

| Start designs | Designs | Million iterations |
|---|---|---|
| coils exchanged between known minima, systematic list (`runs/sq_cross*`) | 168,616 | 56.3 |
| changed copies of known minima (`runs/ss_hop*`, `runs/sq_hop*`) | 468,198 | 112.1 |
| two coils of a known minimum with two random ones (`runs/sq_mix*`) | 1,731,510 | 158.0 |
| random designs (`runs/ss_skel*`, `runs/ss_cal*`) | 1,268,622 | 84.9 |
| batched descents of the survivors, of the archives and of the closed designs (`runs/sm_*`, `runs/sp_*`) | 20,835 | 5.1 |

## Reproduction

```
./reproduce.sh            # check.py on submission/; all start designs of the ancestry from seeds and parents; exact finishing again, then check.py (about 3 min, one GPU)
./reproduce.sh chain      # in addition the whole way from the seed of the first random design to a finished coils.json (about 15 min more)
./reproduce.sh search     # the first line and the search part of the method from random starts, seed 9971: staged search, batched descents, ghost and ramp (steps 3 to 5; HOURS=1 per part;
                          # statistical replay, see below; no basin hopping, no exact finishing, so no new coils.json)
```

There is no build step: Python 3.12 with JAX 0.12.2 (CUDA), numba and NumPy 2.2.6 from `/opt/venv`; kernels are compiled at first use.

- **Ancestry.** Complete back to a random start design, 13 recorded steps.
- `repro/last_stage.json`: start of the exact finishing (the replay gives the submitted file again, coefficient by coefficient, on the same machine). `repro/deep_stage.json`: start of the batched descent before it (runs/hop_c:0:120, 460 iterations; logged end value J = 1.188376e-10).
- `repro/chain.json`, `repro/chain.npz`: seed, parents, donors, start design and result of every step of the main line. `code/chain.py starts` makes all start designs again; `code/chain.py through` goes the whole way from the seed of the first random design, every step from the result of the step before; only the donors are read from the file. Our own run of it: the results of all 12 descents equal the records in every bit; the exact finishing then gave the submitted file again (same sha256) (check.py: Q = 1.197420e-10, valid). Report: `runs/chain/through/`. One step, the slow closing runs/gr_a:1:3, was made before a repair of the program (1 Jan, 02:55 UTC) and repeats only with the version of that time, which is kept in `code/chain.py` (`variants_first`); with the present version it ends at J = 1.227e-10 instead of 1.188e-10.
- `repro/tree.txt`: the complete ancestry, 49 designs with the donors of exchanged coils and sections, back to 6 random start designs (`code/tree.py`; * marks the main line). The 26 descents of `deep.py` in it were repeated from start designs made again from parents, donors and seeds: all results equal the records in every bit. The descents of the staged search were repeated for the main line only.
- `repro/lineage.txt` / `.json`: the main line of ancestors of the design with run, counter, operator, merit and coefficients. The shards
  `runs/*/shard_*.npz` hold every improving design of every coarse run; `runs/deep_*/`, `runs/hop_*/`, `runs/gr_*/` hold the end designs of the long
  descents; `log.md` has the command and seed of every run and every new best; `candidates.jsonl` has every registered best with sha256, seed,
  command and code commit.
- A bit-for-bit replay of a whole *search* is not possible: children are drawn from the archive while GPU batches run asynchronously. What
  can be repeated is the result: the staged search reached the coil arrangement of the best design from random starts in 27 independent clans
  within about 30 minutes on each GPU (`log.md`, 31 Dec, 14:42 UTC; its generators make the coil types of this arrangement often), and the ghost-and-ramp search
  leads many of these start designs to the same deep minima (table above). An earlier run with unmodelled generators only (`runs/ghost_a`, seed 9801) had found the
  versions of this arrangement without the coil-coil limit again within 25 minutes on one GPU (`log.md`, 31 Dec, 11:22 UTC).
- Commands of the searches that the ancestry passes through (each can be stopped and started again):

```
CUDA_VISIBLE_DEVICES=<g> python code/evo12.py runs/stage_i 9992 40 runs/stage_i.json                     # random starts, no coil-coil limit
python code/gather.py runs/deep_g/gathered.npz ghost -19.5 0.03; cp runs/deep_g/gathered.npz runs/gr_a/pool.npz      # start designs from all coarse runs
CUDA_VISIBLE_DEVICES=<g> python code/ghostramp.py runs/gr_a <g> 2 40 runs/gr_a/pool.npz                  # deep descents without the limit, slow closings
python code/full_ancestry.py analysis/full_ancestry.npz -22.0 runs/gr_a                                   # closed designs with a complete ancestry
python code/deephop_init.py runs/hop_c analysis/full_ancestry.npz:24 -- analysis/full_ancestry.npz        # start minima and donors of the basin hopping
CUDA_VISIBLE_DEVICES=<g> python code/deephop.py runs/hop_c 0 1 40 3                                       # basin hopping from these
MARGIN=0.0025 NS=800 CUDA_VISIBLE_DEVICES=<g> python code/finish.py runs/finish_c 46 runs/hop_c           # exact finishing, check.py, registration: Q = 1.19747e-10
MARGIN=0.0025 NS=1000 GAIN=2e-8 TOL=1e-10 NP=200 ONLY=runs/hop_c:0:120 CUDA_VISIBLE_DEVICES=<g> python code/finish.py runs/finish_t 1 runs/hop_c      # the same design with tighter stop rules: the submitted file
```
