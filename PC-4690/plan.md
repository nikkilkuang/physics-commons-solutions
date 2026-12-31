> **Header note (added for the submission).** This is the run's plan, unchanged below the line, as of 22:18:06 UTC, when
> the files of this folder were taken from the run; the run then continued on another, optional question (its section 4,
> nothing claimed). It records intermediate states, among them Theorem H, the earlier target with isolas left open; the
> submitted claim is stated in `README.md`. "Prior" refers to the output of an earlier run of ours on this problem, and
> `scratch/` is the run's working folder; neither is included.

---

# Plan (PC-4690, second run)

Status words: **done**, **open**, **failed (reason)**. Times UTC. Milestones: M1 2027-01-01 02:20 (done), M2 2027-01-01 08:20 (done 2026-12-31 21:46), end 20:20.
The plan as written at 20:31 is kept in `scratch/plan_2031Z.md`.

## 1. Target statement

Equation (W_mu): x'(t) = -mu f(x(t-1)), f(xi) = e^xi - 1, mu > 0. The only constant solution is 0.

*Space.* Pi = set of all (mu, phi) in (0,oo) x C([-1,0]) such that phi is the restriction to [-1,0] of a nonconstant periodic solution
x: R -> R of (W_mu); topology of R x C([-1,0]) (sup norm), the usual phase space of the equation. The period is NOT a coordinate.
*Periodic orbit*: a class of points of Pi with the same mu whose solutions differ by a time shift.
*Component*: connected component of Pi (a union of whole orbits). It *starts at the Hopf point* H_k = (mu_k*, 0),
mu_k* = pi/2 + 2 k pi, if H_k lies in its closure in R x C([-1,0]).

**Theorem H (the target of the task).** Let k >= 0.
(a) Exactly one component C_k of Pi starts at H_k. It contains all points of Pi in some neighbourhood of H_k.
(b) For every mu > mu_k* the component C_k contains exactly one periodic orbit, and none for mu <= mu_k*. If x_mu is the solution on it with
    x_mu(0) = 0 < x_mu'(0) and T_k(mu) is its least period, then mu -> (T_k(mu), x_mu(T_k(mu) .)) in R x C^1(R/Z) is continuously
    differentiable on (mu_k*, oo); T_k -> 4/(4k+1) and sup|x_mu| -> 0 as mu decreases to mu_k*.
(c) alpha = mu (1 - k T_k(mu)) is an increasing C^1 diffeomorphism of (mu_k*, oo) onto (pi/2, oo), and dmu/dalpha >= 4k+1 (> for k >= 1).
So C_k is one C^1 curve of orbits with mu as a global regular parameter: it has no fold, not even a degenerate one.

**Theorem 1 (stronger, since 21:05).** Theorem H, and in addition: Pi has no other components (no isolas).

*Not used:* [J, Theorem 1.1] (uniqueness), Commons #148, Commons #11278, or any other theorem on Wright's equation.

## 2. Gap list for prior Section 10

| No. | Step of prior Section 10 | What was missing | State |
|---|---|---|---|
| S0 | meaning of "component" | natural phase space Pi, continuity of the least period, sets {k < 1/T < k+1/2} open and closed | **done**: solution.md 1.1, 1.2, Section 3 |
| S1 | slow curve for pi/2 < alpha <= a* with alpha'(omega) < 0 | one section, one program, C^1 by the implicit function theorem | **done** by route R1(i): Sections 4.1-4.5, `certify_curve.py` (348 cells). First weights (2, 2, beta = 3/4) **failed**: derivative test violated in 421 of 599 cells, because the term with tau - taubar is weighted with 1/W_TAU; weights 16 and 8 without beta work |
| S2 | the orbit at a* has a small history | enclosure from the same ball as S1 | **done** by route R2(i): Prop. 4.6 |
| S3 | bounds of Section 5 for every fixed point | statement for every "good orbit", for all a >= 3 | **done**: Section 5, `check_tail.py` |
| S4 | continuation to alpha = oo | compactness and covering argument | **done** by route R3(i): Prop. 5.3, 5.4 |
| S5 | one C^1 curve through a* | change of the phase normalisation; gluing | **done**: Prop. 6.1 |
| S6 | (b) the curve is open and closed in the set of slow orbits | the same in Pi | first text (`scratch/text/old_theoremH.md`) proved it with the implicit function theorem; **replaced** by Theorem 7.1 (every slow orbit lies on the curve) |
| S7 | (c) local uniqueness at the Hopf point | bound for the period near H_k | first text proved it by route R4(i); **replaced** by Section 8 (a), which follows from Theorem 7.1 and P > 2 pi |
| S8 | consequence for k >= 1 | full statement (a), (b), (c) | **done**: Section 8 |
| S9 | what stays open (isolas) | exact statement | **closed**: there are no isolas (Theorem 7.1) |
| S10 | classification (prior Lemmas 2.1, 2.2) | full details | **done**: Lemmas 2.1-2.3 |

New idea for S6, S7, S9: for two periodic solutions with the same mu the planar curves {(x(t), x(t-1))} are disjoint or equal. Cooke's rescaling keeps
these curves and moves mu from alpha to alpha + m P(alpha). As P is strictly increasing on the constructed curve, any other slow orbit can be brought to a
common mu with members of the curve for a dense set of alpha. The planar curves of the family grow from 0 to infinity, so one of them is the curve of the
given orbit. (The trick with the rescaling is from [LN, Lemma 5.2].)

Fallback if Section 7 fails the review: `scratch/text/old_theoremH.md` (Theorem H, isolas open).

## 3. Checklist for the main target

1. **done** 20:31: re-run of all prior programs from a clean copy, novelty re-check (`solution/notes/novelty_check.md`).
2. **done** 20:41: new program for S1 and S2. Second, independent verification: the prior program (other norm, other form of the equations) encloses the same
   curve (952 overlapping pairs of cells, no contradiction); a program written by a referee: requested in the review.
3. **done** 20:46, rewritten 21:12: program for the inequalities of S3 for all a >= 3.
4. **done** 21:10: `solution/solution.md`.
5. **done** 21:13: own check of the text against the programs; 15 planted errors, all found; time integration without Fourier series.
6. **done** 21:46: fresh-context review by two referees, `reviews/review1_analysis.md` and `reviews/review1_computer.md`. Verdict "yes" twice, no FATAL and no GAP item. 2 MINOR and 5 WORDING items
   (attribution of the reduction to [J, Section 7]; bounded inverse theorem missing in the list of inputs; attribution of Lemma 2.3(a); what [LN] says about folds; uniqueness follows from both items
   together; mu_k' > 4k+1 only for k >= 1; conclusion of the novelty note): all repaired. No statement and no step of the proof changed.
7. README, status: **done** 21:47. **Open**: last novelty check and last review of the final text at the end of the run.

## 4. Stretch target (only after item 6)

To be planned after the review (rule 4 of the task). Nothing is claimed about it before.
