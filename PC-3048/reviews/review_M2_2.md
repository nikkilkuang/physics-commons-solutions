# Referee report on Part (a) of `solution/solution.md` (Secs. 1-7) and `solution/M1_A2_construction.md`

Started 2026-12-31 09:14:39 UTC. I did not read `reviews/`, `log.md`, `plan.md` or the other folders in `scratch/` before writing this.
Version reviewed: `solution.md`, sha256 beginning 96e769c4e0cc; `M1_A2_construction.md`, sha256 beginning b3d394c28b07. My scratch code and all rerun outputs: `scratch/review_b/`.

## Verdict

**No FATAL finding. Three MAJOR findings; after they are fixed, Part (a) is an honest partial result.**
The form of (E), the formulas for sigma, mu1, mu2, mu3 and Gamma, the scaling form (U) and d_c = 6 are correct at the level of trees plus one loop. I re-derived them and reproduced every number of Sec. 6 that I tried, Gamma also with my own code.
What is not right yet is the description of the control: a fourth assumption is used but not listed (MAJOR 1), known formulas are presented as new (MAJOR 2), and the noise strength in the result table contradicts the "exact" bound printed next to it (MAJOR 3).

## FATAL

None.

## MAJOR

### MAJOR 1. Loops built from three-ladder vertices (class 4) are a fourth, unlisted assumption, and the stated control parameter does not suppress them
**Where.** Sec. 1, "It rests on three assumptions"; Sec. 5, table "What is dropped" and paragraph "Control parameter" ("all entries vanish. In this limit (E) is the leading order within [H1], [H2]"); Sec. 7, item 1 and the last sentence.

**What is wrong.** Sec. 2.3 says itself that beyond one loop the cancellation of class 4 at lambda = 1 is supported by simulation only, "there is no proof", and Sec. 7, item 1, claims it "at one loop" only. But the condition is absent from the list of assumptions, from the table of dropped terms and from the control paragraph. It is not a small matter, because the naive size of this class does not contain the small parameter:
* no insertion, only three-ladder vertices: T/(mu3 Dsig2) per loop relative to the terms kept at |g| ~ g0. This is independent of g0 and Gamma, and equals 0.084 at the square-well A3 point;
* two loops with one insertion: T/(mu3^3 Dsig2 g0^2), which *grows* as g0 -> 0 (4.4 at the A3 point).

So for Gamma -> infinity (E) is the leading order, and d_c = 6 holds, only if these diagrams cancel at every order. The source also covers static replica theory only, not the dynamics.

**How I know.** Power counting with (2.8) and (5.1). arXiv:1203.4849 says: "Though we believe the result to be valid to all orders the general mechanism for cancellation of the contribution of the cubic vertexes remains to be found". The one-loop statement is right: I recomputed the one-loop propagator correction for n -> 1 with my own code (`replica_fast.py`). At omega1 = omega2 the orders m1^(D/2-6) and m1^(D/2-5) vanish; m1^(D/2-4) survives, in the replica-uniform component only.

**Smallest fix.** Add **[H4]** (cancellation of class 4 beyond one loop, and in the dynamics) to Sec. 1, add a row to the table in Sec. 5, and make the control statement, d_c = 6 and the last sentence of Sec. 7 conditional on it.

**Possible stronger fix (re-derive it before using it).** While testing two loops I found what looks like the missing mechanism in the static theory of arXiv:1203.4849, n -> 1, omega1 = omega2 = omega. Notation: i, j are replica pairs, e = (1,1,...,1) is the replica-uniform vector on pairs, U_ij is the number of replicas common to i and j, V is the cubic vertex. Near m1 = 0 the propagator is T/P + const x (e e^T)/P^2 + non-critical part, with T_ij = -1, -3, -4 for pairs that have both, one or no replica in common. After the sums over internal replicas, for n -> 1:

    V.e = omega U ,    T U = U T = 4 e e^T ,    U e = 0 ,    T e = e ,    e.e = 0 .

A frozen (uniform) leg turns its vertex into U; a U next to a T line makes the leg at the neighbouring vertex uniform; this runs through the diagram and ends in U e = 0 or e.e = 0. Hence every diagram with at least one frozen line or uniform external leg, and at most one further external leg, vanishes *separately*, at any number of loops.
Class 4 then gives only a g-independent shift of sigma and a g-dependence of the noise strength of relative order g0 T/Dsig2. (Non-critical part: N = (2/m2) U + const x e e^T, so N e = 0 and T U N = 0. Only loops made entirely of non-critical lines survive; they shift couplings analytically.)
Checks: the identities; eight two-loop cases (nested and crossed; zero, one, two insertions; `uniform_leg.py`); six three-loop cases (two-rung ladder and crossed rungs, with and without insertions; `uniform_leg_3loop.py`, modular arithmetic). All are 0 at omega1 = omega2 and non-zero at omega1 = 2 omega2. Beyond that I have only the induction argument.
The dynamic counterpart is J[g + c] = J[g] for every time-independent c(x): at lambda = 1 a frozen leg drops out of the three-ladder vertices. This covers fluctuations that obey the fluctuation-dissipation theorem inside a state; for others I have no argument, so in the dynamics an assumption remains.

### MAJOR 2. Known formulas are presented as new
**Where.** Sec. 1, last sentence ("New are the dynamic equation, its microscopic couplings, ..."), column "derived in" of the table, and the label [D] of Sec. 4.

**What is wrong.** mu3 in (4.3), zeta, and the construction with R, X and Y are those of Goetze and Sperl, cond-mat/0205289, equations labelled `eq:mu3`, `eq:zeta`, `eq:epsilon2_A` in `logpaper.tex`: mu3 = 2 zeta - sum a*[A^(3)aaa + 2A^(2)aX], with A^(3) = 0 for the quadratic kernel. mu1 is minus their second separation parameter epsilon_2, up to the term 2 epsilon_1 sum a*aX.
The operator behind Gamma is the one of cond-mat/0605733 and of the LJS appendix. The solution cites cond-mat/0205289 only for the S-transform, and cond-mat/0307562 only for the values 0.109 and 0.157.

**How I know.** Direct comparison with the LaTeX sources.

**Smallest fix.** Cite the equations in Sec. 4 and in the table, relabel Sec. 4 as [C, D], and restrict the claim to what is new: the assembly of (E) with gradient and frozen noise at lambda = 1, the expression for Dsig2, and the explicit formula for Gamma if no published one is found.

### MAJOR 3. The noise strength: the listed formula violates the "exact" bound, the bound is conditional, and the numbers use the bound instead of the formula
**Where.** Sec. 1, last row of the table; Sec. 2.2 (iii); Sec. 6.

**What is wrong.**
1. At the A3 point (2.6) gives 0.0158 and the "exact lower bound" (2.7) gives 0.0170. The two expressions in the same table row contradict each other at the point to which they are applied. This is said only in Sec. 6, where 0.017, the bound, is then used for all scales. A reader of Sec. 1 cannot know which expression is "the" coupling.
2. The Cauchy-Schwarz step is fine, but "exact" is not. It needs (a) c strictly a property of the state, i.e. e = 0 and an infinitely long plateau; (b) the true d(sigma)/dn and the true F_c(0), whereas MCT values are inserted; (c) the density as the only conserved field, i.e. Brownian dynamics at fixed temperature. In the text (a) is asserted as a fact, although Sec. 2.1 shows it only "up to non-critical terms"; (b) appears only in a row label of the table in Sec. 6 ("with f_0 from MCT"); (c) is not stated.
3. The mismatch is not small in general. Equality of (2.6) and (2.7) would require f_0 = 0.953 at the A3 point (MCT: 0.887), and 0.255 for hard spheres (MCT: 0.433).

**How I know.** Reran `noise_strength.py` and re-derived (2.4)-(2.7) by hand.

**Smallest fix.** In Sec. 1 call Dsig2 an estimate, say that (2.6) and (2.7) disagree by 7 % at the A3 point and which value is used, replace "exact lower bound" by "lower bound under (a)-(c)", and list (a)-(c) at (2.7). The effect on g0 is only 2.4 %; the form of (E) is not affected.

## MINOR

1. **Sec. 2.1, origin of (2.1).** The equations are right if the memory function acts pairwise, M[p] with p and M[q] with q; I also get them from the replica inverse with one reference replica and n -> 0 state replicas, without a potential. The sentence "after partial integration of the memory integral" gives them only for p = q. For p != q a boundary term (M[q]-M[p]) times the initial fluctuation is left over, which has to be removed by the static (cavity) argument. arXiv:1004.3526 restricts itself to replica-symmetric correlations, so p != q is an extension. Say so and give the three-line derivation. The replica check in `noise_strength.py` uses a single-mode potential model; for the MCT kernel it is an analogy.
2. **Sec. 2.3, the list of one-loop classes is not complete.** A loop *without* insertion that closes *one* three-ladder vertex is missing. It gives about -2T int_q chi_q in (E), does not cancel at lambda = 1, and is subleading by one power of g. Its size at |g| = g0 is g0 T/Dsig2 = 0.012 at the A3 point, larger than row 5 (0.0016). Row 6 has no entry in the table of Sec. 5. Add both.
3. **Secs. 1, 2.3, 7, "sum of all tree diagrams".** The weights come from re-expanding the local MCT closure [H1]; no diagram of arXiv:0705.3645 has been summed to that order. Say "re-expansion of the closure [H1] in the frozen source" where the claim is made, not only under "Not derived".
4. **Sec. 5, "In the notation of LJS".** LJS have A^(2n) ~ |eps|^{n(d-4)/4} at A2, because they do not count ladders that merge. The tree counting used here gives 1 - n(8-d)/4 at A2 and 1 - n(6-d)/3 at A3. The two agree at A2 only for n = 1. The solution's counting is the consistent one, but it is not what LJS write; say that it differs for n >= 2. `M1_A2_construction.md`, Sec. 2, repeats the LJS formula without comment.
5. **Sec. 2.4 (ii).** (2.10) is a correct identity. Reading its second term as "a soft mode exchanged between them (vertex V22)" is not shown: the lowest-order V22 of arXiv:0705.3645 is a hard vertex and carries no soft static factor S_0. Mark this as an interpretation.
6. **Sec. 3.2, "Conflict with the literature".** My own code (`independent_gamma.py`: own structure factor, own MCT solution, explicit vectors) gives 0.0971 (Q = 0.1) and 0.0968 (Q = 0.2), i.e. 0.0972 for Q -> 0. The solution's value stands. cond-mat/0605733 writes delta(lambda) = -Gamma q^2, but in the same sentence chi ~ 1/(sqrt|eps| + Gamma q^2), which is the normalisation of arXiv:1305.4136. In that reading the difference is 0.0761 against 0.072 (5-6 %), not 26 %. Mention this in Sec. 3.2 and in M1, Sec. 4.
7. **Sec. 2.3, arXiv:1405.6557 "worked out".** That letter states the all-order result for the dynamics but defers the computation ("details elsewhere"). Write "stated".
8. **Sec. 1, arXiv:1401.3253** is a dynamical (inhomogeneous MCT) calculation that draws the analogy with the random-field Ising model; it is not a static mapping.
9. **(2.8).** T ~ sum (a*)^2/w_k is not derived. It is what I obtain for the replicon part (variance (S-F)^2 per mode). One line is enough.
10. **Sec. 4, J[g] for a two-time quantity.** Local time-translation invariance and e = 0 are used silently when J is written for g(x,t). State it.
11. **Sec. 4, check (2).** The table is reproducible with L = 16 and lattice spacing 0.5 (I obtained all 15 entries), but these two values are given neither in the text nor in the script. The final values depend on them: at sigma = 0, first sample, the limit is -0.092 for this lattice, -0.044 for (16, 0.7) and +0.163 for (12, 0.5). At sigma = 0 it does not support the reduction (wrong sign at g0 = 0.05), as the text admits; only sigma = -0.3 does. The second sample at -0.3, which is not shown, also converges: 0.003, -0.523, -0.605, -0.630, limit -0.648. Add it.
12. **Missing evidence files.** No script is named for the eigenvalues 0.59 and 0.45 of Sec. 2.1 (I find 0.589 and 0.450, `e_operator.py`). No `.out` file exists for `test_reduction.py`, `a3_scales.py`, `run_hs.py`, `find_a3.py`, although the header of the solution says so.
13. **Sec. 5, control parameter.** Gamma -> infinity at fixed mu3, Dsig2 and T is a formal limit; no liquid parameter is named that realises it. Say "formal".
14. **Sec. 2.2.** For Newtonian dynamics the energy is a second conserved field and adds a (d sigma/dT)^2 term to Dsig2. One sentence.
15. The docstring of `noise_strength.py` refers to Sec. 2.3; it should be 2.2.

## Step-by-step table

| step | verdict | how checked |
|---|---|---|
| (2.1) reference-state equations | CORRECT as a closure; GAP in the justification for p != q | own derivation from the replica inverse and from the equation of motion |
| (2.2), (2.3), 2dp-dq critical, dp-dq not | CORRECT | by hand; operator of e diagonalised: 0.589 (A3), 0.450 (hard spheres) |
| (2.4) hard-mode noise | CORRECT within [H1], [H3] | by hand; script rerun; form of -(m2+m3) in arXiv:1206.2482 compared |
| (2.5) density source | CORRECT; "by symmetry" can be replaced by an explicit proof (see below) | by hand |
| (2.6) | CORRECT under [H1]-[H3]; violates (2.7) at A3 | rerun |
| (2.7) "exact" bound | GAP: conditional | by hand (MAJOR 3) |
| (2.8) | GAP: T not derived, value plausible | by hand |
| Sec. 2.3 rows 1, 2, 3, 5, 6: signs and powers | CORRECT | by hand |
| row 4 at one loop | CORRECT | own replica calculation, n -> 1 |
| row 4 beyond one loop, and in the dynamics | GAP | MAJOR 1; two- and three-loop cases vanish in my static check |
| completeness of the one-loop list | GAP | tadpole without insertion missing (MINOR 2) |
| "sum of all trees" | GAP: re-expansion of the closure | reading |
| 2.4 (i), weight 2:1, d_c = 7 | CORRECT, fair to LJS and to #12785 | own contraction count; rerun; same factor in the published formula of arXiv:1305.4136 |
| (2.9), (2.10) | CORRECT; V22 reading GAP | by hand |
| 2.4 (iii), (iv) numbers and quotations | CORRECT | rerun; sources |
| (3.1), (3.2), Gamma, O(Q^4) statement | CORRECT | by hand; rerun; own independent code |
| Sec. 4 algebra: (4.1)-(4.3), mu1 with sign, mu3; missing terms of the same order | CORRECT, none found | by hand; rerun (0.10849 both ways) |
| Sec. 4 attribution | WRONG | MAJOR 2 |
| (5.1), (U), start 4/l^2, stopping rule | CORRECT | by hand |
| d_c = 6 | CORRECT for trees and one loop; conditional on [H4] beyond | by hand |
| sentence in LJS notation | WRONG for n >= 2 | LJS source |
| table of dropped terms | values CORRECT; list incomplete | recomputed: 0.42, 2.35, 3.65, 5.22, 2.03, 1.70, 0.0016; shifts -0.13, -0.44 |
| control-parameter paragraph | WRONG as stated | MAJOR 1 |
| Sec. 6 numbers | CORRECT | `run_hs.py`, `find_a3.py`, `a3_scales.py`, `noise_strength.py`, `b1_class.py`, `check_couplings.py`, `check_covariance.py`, `cas_checks.py`, `test_reduction.py` rerun, all agree; a_k g reaches 3.03 at g0; own code gives the LJS formula 7.1e-7, a^2F(0) = 4.4e-7 and a cancellation to 5.6 % for hard spheres (`hs_cancel.py`), as the text says |
| Sec. 7 | GAP: item 1 and last sentence omit [H4]; the argument for diagrams beyond MCT is honestly labelled | reading; arXiv:0903.4619 sets A_n aside in a footnote, as stated |

## Places a reader cannot follow

* Sec. 2.1: where zeta_k comes from, and why M[p] appears in the force but M[q] in the stiffness.
* Sec. 2.2 (ii), "by symmetry". Explicit version: with p = S(0) chi(t) M_p, M_p ~ v(t)v(0), and q = chi(t)^2 {S(0)M_p^2 + M_q}, one finds 2dp - dq = F(2-f) d ln S(0) + F(1-f) d ln M(0). Only quantities at time 0 remain, and they add up to the full density derivative.
* Sec. 2.2 (iii): the proportionality factor in <c rho> ~ sigma' n S_0, and which F_c(0) is meant.
* (2.8): origin of T.
* Sec. 2.4 (ii): why x is "absorption, or emission" and w a "static weight at the end of the line"; why the second term is V22.
* Sec. 2.4 (iv): conversion of b^(1), b^(2) to units of (2.6). It is n[2g(1-lambda)]^2 = 1.606; not given.
* Sec. 5, "Control parameter": which quantity is taken to infinity in which system, and why the shift of sigma does not vanish.

## What I did not check

* Part (b), `oneloop.py`, and all lattice scripts except `test_reduction.py`.
* Grid convergence of the A3 numbers. I reran `find_a3.py` on the stored grid only (M = 500, spacing 0.4: identical). A finer run (M = 800, spacing 0.25) was too slow and I stopped it.
* The cancellation of class 4 at four or more loops, or in the three-loop topologies not listed above, by explicit calculation; in the dynamics, anything beyond the identity J[g + c] = J[g].
* The small-q formula for f_0, the value of b^(2), and the novelty search in M1, Sec. 7. cond-mat/0403278 was not read.
* A first, slower version of the one-loop replica check (`replica_selfenergy.py`) was stopped by its time limit without output; `replica_fast.py` replaces it.

Finished 2026-12-31 09:54:41 UTC.
