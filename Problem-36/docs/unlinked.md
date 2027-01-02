# Sets of coils that can be pulled apart

The submitted design contains interlinked coils. This note answers the question how good a set can be whose sixteen coils can be
moved apart without cutting any of them.

**Criterion.** A vanishing link number of every pair of coils is necessary but not sufficient (example: the Whitehead link).
`code/splittest.py` therefore uses two tests on closed polygons with 96 to 256 nodes per coil:

1. *Reduction* (Koniaris-Muthukumar-Taylor): a vertex is removed when the triangle it forms with its neighbours is pierced by no
   segment of any coil. Every step is a deformation without contact. If all sixteen coils shrink to nothing, they can be pulled apart.
2. *Certificate for the opposite*: the nullity of the Fox (Alexander) matrix of all coils, evaluated at random values of the variables
   modulo a prime. For n curves that can be pulled apart it is at least n everywhere; a smaller value proves that some are linked.

Checked on a Hopf link, Borromean rings (link numbers zero, but linked), separate circles and a trefoil knot.

**Result** (`analysis/truly_unlinked.npz`: 362 designs with zero link numbers, the best ones of each combination of coil types, up to 60; F = log J + 2 x violation
of the exploration engine):

| Coil types (turns around the plasma, around the machine axis) | Best F with zero link numbers | Can be pulled apart? |
|---|---|---|
| (1,2) + three small loops | -20.99 | no: all 60 tested designs are linked |
| (1,0) + three small loops | -20.23 | yes (60 of 60) |
| three (1,0) + one small loop | -20.19 | yes (60 of 60) |
| four (1,0), the usual modular coils | -19.93 | yes (60 of 60) |
| two (1,0) + two small loops | -19.52 | yes (60 of 60) |
| one (2,0) + three (1,0) | -18.91 | yes (60 of 60) |
| one (2,0) + two (1,0) + one small loop | -18.69 | yes (2 of 2) |

The best set that can be pulled apart, polished and certified by check.py, is `side/unlinked/coils.json` (Q = 1.65158e-9). It is better than the record
in the checker (2.659043e-9), but not better than the best value known to us (4.85282e-10).

This was a small side search: `runs/unl_s`, about 4 % of all iterations of the staged searches, then 14 designs polished with the first version of the exact polisher
(`code/polish2.py`, which was later found to stop too early), 10 of them successfully. It shows what we found, not what is possible: a longer search may well find
better separable sets, and nothing here says that they cannot get below 4.85282e-10.

**Why coils with turns around the machine axis cannot be used.** *A coil whose net number of turns q around the machine axis is not zero
cannot be separated from its own image R(C) under the half-turn R about this axis.* Reason: if C and R(C) could be separated, the
equivariant sphere theorem (Meeks-Yau) would give a sphere S between them with R(S) = S or R(S) disjoint from S. In the first case R
exchanges the two sides of S, so all fixed points of R, i.e. the axis, lie on S, and C lies in a ball that does not meet the axis. In
the second case one of the two sides of S is disjoint from its image and contains no fixed point; it contains C or R(C). In both cases
the coil can be contracted without crossing the axis, so q = 0. This excludes the giant coils of the submission (q = 1), rings
around the axis (q = 1) and the coils with two turns (q = 2). It is our own argument, not taken from a reference. The numbers agree with
it: every tested design with a coil of q = 2 is linked. The converse does not hold. The designs with q = 0 for all coils that this side search produced (all link numbers
zero) can be pulled apart, but q = 0 alone is not enough: our best set without any coil with q different from 0 (J = 4.72e-10, two modular coils and two small loops,
`runs/race_b/d_357.npz`) has 12 linked pairs. Of all our closed designs with Q below 4.85282e-10 it is the only one without such a coil, so none of them can be pulled apart
(`code/linked_below_bar.py`, `analysis/linked_below_bar.json`). A separable set therefore consists of coils with q = 0: modular
coils (1,0), coils with several turns around the plasma such as (2,0), and loops that link neither the plasma nor the axis.

**Correction.** Until 2026-12-31 19:41 UTC the README, the statement draft and the log called a set with Q = 1.17517e-9 "without any
linked coils". That was wrong. Its link numbers all vanish, but the four images of its long coil (q = 2) are linked in pairs. The
file is kept in `side/zero_link_number/`.
