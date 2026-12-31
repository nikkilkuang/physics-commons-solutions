# Referee report: Theorem B, Corollary 1.3 (Section 1 and Section 6)

**Text refereed.** `solution/solution.md`, version sha256 `ffb62c91...` (15:25 UTC). The file was edited twice while I worked. Lines 1-368 (Sections 1-6) are identical in the last two versions. I kept no copy of the first version; I noticed no change in Sections 1 and 6 against it.

**Taken as given:** Prop. 2.1, the conservation laws of 3.2, (3.3), (3.4), (3.7), (4.1), Lemmas 4.1, 4.2, 4.4. Everything below is conditional on these. Section 7 was not refereed.

**Short answer.** I could not break the proof. Theorem B and Corollary 1.3 follow from the given lemmas. The main defect is one of scope: Corollary 1.3, labelled "answer to the question", is an empty statement for the shells with -1/2 < l <= 0, which belong to the GRS family. A change of norm repairs this (Problem 1).

## 0. Corrections to the first version of this report (15:43 UTC)

The first version was already in use when I rechecked it. These points were wrong or unfair:

1. **Problem 3.** I wrote that the method needs delta < about 3e-3 in the example. **That is wrong.** The loss of coercivity at delta = 3.08e-3 concerns only perturbations that change M_ADM, and Theorem B controls these separately through Delta_infinity^2. For Delta_infinity = 0 there is no loss for any delta I tested (up to 0.06). Sentences that rest on my wrong claim are listed under Problem 3; they should be removed.
2. **Section 3, item (6).** The quadratic form I gave holds only if Delta(r_b) = 0. In general there is one more term, which is positive.
3. **Problem 4.** The reference to Lemma 6.1 is not wrong, only too short.
4. **Section 4, items 1 and 3** asked for more than is missing.
5. **Particle runs.** The "mild" run did finish (t = 250). The smallest transit margin of the faint beam is 0.0086, not 0.0090.
6. **Problem 1** now has a proof for l = 0 that covers every Phi, instead of three examples.

The verdicts have not changed.

---

## 1. Verdict per statement

| Statement | Verdict | Remark |
|---|---|---|
| 1.1, 1.2, (1.4), (1.5), consequences (a)-(c) | correct | GRS equation numbers checked |
| 1.3: g, K, L_1, (1.6), good/foreign | correct | |
| (Phi4) "contains GRS's linearly stable family" | correct, not proved in the text | Problem 6 |
| Theorem B, parts 1-4 | **correct** | wording: Problem 5 |
| Corollary 1.3 | **correct as written, empty for -1/2 < l <= 0** | Problem 1 |
| Lemma 6.1, (6.1) | correct | |
| (6.2), (6.3) | correct | re-derived symbolically |
| Lemma 6.2, identity (6.4) | correct, all masses evaluated where stated | |
| (6.5), (6.5') | correct | two reasons missing (Section 4) |
| Casimir function, (6.6a) | correct | one argument too short: Problem 4 |
| Lemma 6.3: (6.7), (6.8) | correct | |
| Lemma 6.4: (6.9) | correct, every sign checked | |
| 6.5, including "no continuity argument is needed" | correct | |
| 6.6, all three bullets | correct | |
| 6.6, closing Remark | last sentence **false as worded** | Problem 2 |

---

## 2. Problems, most serious first

### Problem 1 (moderate, scope of the headline claim). Corollary 1.3 is empty for -1/2 < l <= 0

*Where.* Section 1.4, Corollary 1.3; hypothesis sup|f - f^delta| <= c_1' delta.

*What is wrong.* The corollary is stated for every shell with (Phi1), (Phi3), (Phi4), hence for all l > -1/2. GRS Theorem 7.1 covers the same range of l (it only asks for Phi in C^1).
- **l < 0:** f^delta is unbounded at L = L_0, so the sup-distance to any C^1 datum is infinite.
- **l = 0:** f^delta jumps at L = L_0. Let J = delta Phi(alpha^delta) be the largest jump, where (0, alpha^delta) is the range of 1 - E/E^delta on the shell. J is also the maximum of f^delta.
  - If c_1' delta < J/2, no continuous datum satisfies the hypothesis.
  - If c_1' delta > J/2, smooth data close to (f^delta - J/2)_+ satisfy it. As 0 <= f^delta <= J, (f^delta - J/2)_+ <= f^delta/2, so they carry less than M^delta/2 at t = 0 and the conclusion is false.

  So for l = 0 no choice of c_1' gives a true and non-empty statement. (For Phi = a, a^2, e^a - 1 such data carry 5-8% of M^delta.)

Theorem B itself is not empty for these l (see the test below), and Theorem A does not use the sup norm, so the overall answer of the paper is not in danger.

*Smallest fix.* Replace the sup norm by an L^1 norm plus a pointwise bound:

> Fix R, W, Lambda as before and B < infinity. There are delta_1, c_1' > 0, depending on (M, L_0, E^0, l, Phi, R, W, Lambda, B), such that the conclusion holds for 0 < delta <= delta_1 and all f in A(M') supported in the fixed set with
> f(r,w,L) <= B delta (1 + |L-L_0|^l) and eps := |M'-M| + iint |f - f^delta| dx dv <= c_1' delta.

The proof of 6.6 carries over:
- *Bullet 1.* <v> is bounded on the support, so the mass differences are <= C eps. Also eta <= C_B delta, because (1+L)(1 + |L-L_0|^l) is integrable on [0, Lambda].
- *Bullet 2.* The first part is <= C eps after the substitution w = e^{-lambda} q. The dilation part is unchanged.
- *Bullet 3.* |d_f C(s,L)| <= 1 + s/A(L) <= 1 + 2B/K_2, because 1 + x <= 2 max{1,x}. Hence D(0) <= C_B eps.

For l > 0 this contains the present corollary (take B = max{sup Phi, 1}). For l <= 0 it applies to mollified shells with B independent of the scale sigma: the mollified weight is <= C sigma^l <= C' |L-L_0|^l for |L-L_0| <= 2 sigma, and comparable to |L-L_0|^l elsewhere.

*Test.* `fix_cor.py neg|pos` (l = -0.4, -0.25, 0, 1; delta = 1e-5 and 1e-7; perturbations on ever thinner sets): D(0)/eps stays between 0.18 and 0.24, while the sup-distance does not become small. `test_molly.py`: D(0) of mollified shells decays like sigma^{1+l}, and int F dL/delta stays constant.

### Problem 2 (minor, a false sentence). Closing Remark of 6.6

*Where.* "Theorems A and B apply to all data with small d" (d = the fraktur d of Theorem B).

*What is wrong.*
- Theorem B also needs |M'-M| + eta <= c_0, and small d does not bound eta. A tall spike on a fixed L-interval and a shrinking (r,w)-set has D(0) -> 0 while int (1+L)F dL stays fixed. In `spike.py`, D(0)/M^delta falls from 21 to 2e-5 at constant int (1+L)F dL = 0.94.
- Theorem A needs (1.8). That follows from d <= c delta with small c, not from small d alone. Example: only foreign matter, N_g = 0, M_ADM > M'.
- "If l <= 0 or Phi is not C^1, sup-norm closeness ... may be impossible": under (Phi4) and l > 0, f^delta is continuous, so C^1 regularity of Phi is irrelevant. For l <= 0 closeness *is* impossible.
- "Data with arbitrarily small d exist (mollify)" is true but not proved.

*Fix.* Write "to all data with |M'-M| + eta + D(0) <= c_0 (Theorem B), respectively with eta <= eta_0 and (1.8) (Theorem A)". With the corollary of Problem 1, the existence claim becomes one line.

### Problem 3 (minor, misleading numbers; outside my sections but about the coercivity of Theorem B)

*Where.* Section 8, "The energy identity and coercivity"; Section 9, first bullet: the negative part of the second variation is "0.34% / 4.4%" of the positive part at delta = 1e-4 / 1e-3.

*What is wrong.* These values belong to one test function (psi in `check_energy_identity.py`). The worst cases are:

| delta | M^delta | M' = M, M_ADM free | Delta_infinity = 0, m(r_b) free |
|---|---|---|---|
| 1e-4 | 3.3e-3 | 4.4% | 0.94% |
| 1e-3 | 2.9e-2 | 39% | 8.1% |
| 3e-3 | 7.0e-2 | 98% | 19% |
| 1e-2 | 1.4e-1 | 223% | 37% |
| 6e-2 | 2.5e-1 | 542% | 67% |

- *Third column.* The supremum is about 440 delta for small delta, so the O(delta) statement is right. It passes 100% at delta = 3.08e-3. The perturbations that cause this change M_ADM.
- *Fourth column.* This is the case Theorem B needs: Delta_infinity^2 is a separate term of fraktur d, while Delta(t,r_b) is free because M' may differ from M and matter may be lost. It stays below 100% for every delta I tested.

The "agreement with (5.3) to 14 digits" is for Delta(r_b) = 0. See (6) in Section 3 for the extra term.

*Evidence.* Matrix discretisation and shooting agree to about five digits in both columns (`worst_ratio.py`, `worst_ratio_fixedM.py`, `worst_ratio_thmB.py`, `worst_ratio_thmB_shoot.py`).

*Fix.* Say that the numbers are for one test perturbation, or quote both columns. Remove what rests on my earlier wrong claim. In the working copy `scratch/review2_input/solution.md` (sha256 `45e9bd0d...`):
- line 488: "the method of Theorem B would need a further idea there (for instance a restriction to perturbations with the same Casimirs)";
- line 533: "The coercivity behind Theorem B does fail for larger shells (delta > 3.1e-3 in the example of Section 8)".

In the newer copy `scratch/solution_v2.md` (sha256 `c6552374...`) these are lines 492 and 537. The same statement is in line 59 of `plan.md`.

A correct version would be: "Over all perturbations with M' = M the ratio is at most 4.4% and 39% at delta = 1e-4 and 1e-3. It exceeds 1 for delta > 3.08e-3, but only for perturbations that change M_ADM, which Theorem B controls separately. For Delta_infinity = 0 it is at most 0.9%, 8% and 37% at delta = 1e-4, 1e-3 and 1e-2."

### Problem 4 (minor, argument too short). 6.3, "As in Lemma 6.1, 1 - E_m(L)/E^delta lies in [0, alpha_*]"

The bound in Lemma 6.1 is for r > s_{L_0}. Here r >= s_L, and s_L < s_{L_0} for L > L_0. For s_L <= r <= s_{L_0} one needs the last line of that proof. Shorter: on [s_L, infinity), Psi_L >= Psi_L(r_L) >= e_min, then (b) of 1.2.

### Problem 5 (minor, wording of the two statements)

- D(t) is not a function of the state at time t. It depends on the labels good/foreign given at t = 0, on the constant c_1 in (1.6) and on delta. Say so in Theorem B, and say that c_1 is fixed once and for all.
- Corollary 1.3 should say that delta_1 and c_1' depend on R, W, Lambda, and that the sup compares the functions at equal (r,w,L). At present the second point appears only in the proof.
- Optional: part 2 of Theorem B also holds at equal (r,w,L), with the extra term C delta |Delta|_infinity, by the dilation argument of 6.6. That form is easier to interpret.

### Problem 6 (minor, unproved parenthesis after (Phi4))

GRS (S3) for the shell f^delta gives Phi' > 0 only on (0, alpha^delta), with alpha^delta <= alpha_*. One needs (S3) for all small delta, together with alpha^delta -> alpha_* (by (b) of 1.2 and GRS Lemma 3.3). Then Phi' > 0 on (0, alpha_*). Add this sentence.

### Problem 7 (cosmetic)

- After (6.9): "every particle that falls in lowers the distance by at least kappa_b g/2". What is lowered is D + Rem, not D.
- Introduction, idea (2): "exchanges only O(eta) energy". Lemma 4.4 shows this only while |theta| <= 4; for faster particles it gives only a lower bound on the energy, which is all that is needed.
- Section 8: "The integrand bound (6.7) holds in all cases". That script tests the integrated inequality, not the integrand. My `test_67.py` tests the integrand.
- 6.3: "As l > -1"; the standing assumption is l > -1/2.

---

## 3. What I checked, following the task list

**(1) Re-derivation.** (6.2), (6.3) with sympy. (6.4) by hand, and numerically for three shells (l = 1, -0.4, 0), arbitrary f and M' different from M, at r_1 = 2.5, 7, 20: residual at most 2e-11, even for perturbations heavier than the black hole. (6.5), (6.5'), (6.6a), (6.8), (6.9) and 6.5 by hand.

**(2) Canonical coordinates.** Consistent throughout. D, (6.4) and the Casimir integral all use functions of z = (r,q,L) with the fixed measure dz. Two different lambdas meet only in bullet 2 of 6.6, which treats them correctly. Bullet 3 is right because f_max(L) bounds f_0 over all (r,w), so the shift in w does not matter.

**(3) Casimir function.**
- Well defined and C^1 in f, jointly measurable.
- L in K outside the shell: E_m = E^delta, f_max = 0, and only the second branch is used.
- l < 0: A(L) tends to infinity at L_0 but is integrable. l > 0: the max{1, .} in A(L) keeps 1/A <= 1/(delta K_2), which is what bullet 3 needs.
- (6.1), (6.6a), (6.7) tested pointwise at 2 million random points for each of six shells (l = -0.45 to 3, L_0 = 12.5 to 30, f up to 100 max{f_max, delta}): no violation beyond rounding (1e-16 relative).
- Uniformity in delta: D(0)/eps is constant to within 0.3% from delta = 1e-6 to 1e-10.

**(4) Accounting in (6.9).** Contribution of each class to [D + Rem](t) - [D + Rem](0):

| class | contribution | treatment in the text |
|---|---|---|
| good, still in r > r_b (well, transit, beyond the shell) | 0 net, exact identity | exact |
| good, lost | <= E^delta - kappa_b eps_cross <= -kappa_b g/2 per particle | kept |
| foreign, falls in from r > r_b | -kappa_b eps_cross < 0 | dropped, sign is right |
| foreign, starts in r < r_b and comes out | +kappa_b eps_cross, total <= kappa_b omega | kept |
| foreign, comes out and falls back | second crossing negative | dropped, sign is right |
| foreign, stays in r < r_b | 0 | cancels in m(t,r_b) - m(0,r_b) |

Nothing is counted twice. "No continuity argument is needed" is correct: N(t), |Delta|_infinity and hence Rem(t) are small for every t by conserved quantities alone, so (6.9) makes D(t) small before anything is absorbed.

**(5) Statement against proof.** Quantifiers and dependence of constants are right. M' different from M is handled: the shell quantities always use M, the lemmas of Section 4 use M', and Delta(t,r_b) contains M'-M. The closeness assumption does not need the shell to be C^1. For a fixed shell with delta <= delta_1 and l > 0, Corollary 1.3 does answer the question. For l <= 0 see Problem 1.

**(6) Coercivity against the linear theory.** For delta f at fixed (r,w,L) and delta lambda = e^{2 lambda_0} Delta/r, the quadratic part of D + Rem(.;r_b) is

(1/2) iint (delta f)^2/|phi'| dz - (1/2) int_{r_b}^inf e^{mu_0-lambda_0} (2 r mu_0' + 1) (delta lambda)^2 dr + (1/2) [e^{mu_0+3 lambda_0}/r](r_b) Delta(r_b)^2.

By hand: the cross terms are -int (e^{mu_0+3 lambda_0}/r) Delta Delta' dr, the terms with f_0 are -(3/2) int e^{mu_0-lambda_0} r (mu_0' + lambda_0') (delta lambda)^2 dr, and one integration by parts gives the expression. For Delta(r_b) = 0 it is (5.3) of arXiv:2305.02098, with the same weight 2 r mu_0' + 1 as the GRS operator R and kernel K. The boundary term is positive.

Check: by (6.4), D + Rem is the change of iint C(f,L) dz + M_ADM - kappa_b m(r_b). Second differences of this exact functional agree with the formula to a relative 7e-5 or better in 18 cases (`worst_ratio_thmB_check.py`).

GRS's proof of Theorem 7.1 also drops the projection and gets ||K^delta|| <= C_0 delta, so coercivity on *all* perturbations for small delta is what one expects.

**Attempts to violate (6.7) or (6.9).** Own particle code (`pic.py`, independent of `evolve.py`), L_0 = 15, E^0 = 0.965, l = 1, Phi = a. The first two runs contain at once lost good particles, foreign matter with L < L_0, foreign matter coming out of r < r_b, foreign matter with L in K starting inside a_L, and matter far beyond the shell. The last two contain the shell and a beam of good particles just above the barrier.

| run | N_lost/N^delta | min transit energy - (E^0+5g/8) | (6.9) |
|---|---|---|---|
| delta = 0.01, mild, t = 250 | 0.022 | +0.0075 | holds |
| delta = 0.1, strong, t = 250 | 0.19 | +0.0043 | holds |
| delta = 0.03, beam just above the barrier, t = 160 | 0.099 | +0.0086 | holds up to discretisation |
| same, beam 20 times fainter | 0.0049 | +0.0086 | holds up to discretisation |

In the last two runs (6.9) is an equality until the first loss. The computed slack is slightly negative there (-3.3e-6 and -1.6e-7 M^delta), below the residual of (6.4) in the same runs (3e-5 M^delta). Afterwards the slack per lost particle, in units of kappa_b g/2, is 7.396 and 2.151; the accounting above predicts 7.396 and 2.149 from the initial data. No lost particle came back. D stayed positive.

---

## 4. Places a careful reader could not follow

1. Theorem B: dz is used before its definition in 3.2, h_0 is given only in words (formula in 6.1), and "q = e^lambda w" should say lambda(t) for f(t) and lambda_0 for f_0.
2. (1.4): state the convention (L-L_0)_+^l = 0 for L <= L_0, needed for l <= 0.
3. Lemma 6.1, "|y^delta - y^0| <= C delta": add p^delta <= rho^delta <= C delta.
4. (6.5), "|d_m^2 e(xi)| <= C e(m)": (6.3) gives C e(xi); one then needs e(xi) <= C e(m), by integrating (6.3) in m.
5. "As N <= C(eta + M^delta)": the reason is h_0 <= C e(m) on r >= r_b, plus (3.3).
6. 6.3: say that f_max(L) = 0 for L in K above the L-range of the shell, so the first branch is the single point f = 0.
7. Lemma 6.3, third case: name the smallness used, C|Delta|_infinity <= g/(8(E^0+g)).
8. (6.8), "bounds r": this uses e^{mu_0} >= kappa_b sqrt(1-2M/r), i.e. (b) with L = 0, and kappa_b > 1 - 3g/4 with a margin.
9. Lemma 6.4, second inequality after (3.7): say that the inflow of foreign particles is nonnegative and is dropped.
10. 6.6, bullet 2: the absolute value can be removed because phi(aq) - phi(bq) has one sign for even, nonincreasing phi; the integral is then (1/a - 1/b) int phi.
11. Corollary 1.3: say why R, W, Lambda exist: on the shell r <= R^0_max, <v> <= e^{y^delta} <= e^{y^0}, L <= L_1.

---

## Addendum: the working copy

I compared Sections 1 and 6 of `scratch/solution_v2.md` (sha256 `c6552374...`, 15:58 UTC) with the refereed text and read only the changed lines.
- The changes are correct. This includes the restated Corollary 1.3 (L^1 norm plus pointwise bound), its proof in 6.6, and part 2 of Theorem B at equal (r,w,L).
- One slip, after Theorem A: "|N_g - N^delta| <= c_1' delta" needs a constant, C c_1' delta, because particle numbers are counted with the factor e^lambda and dx dv is not. The conclusion there does not change.

---

## 5. Overall verdict

**Are Theorem B and Corollary 1.3 proved as written, given Lemmas 4.1, 4.2 and 4.4? Yes.**

I found no gap and no wrong sign in Section 6. Before release, Problem 1 should be fixed, because the corollary called "answer to the question" is empty for the part -1/2 < l <= 0 of the GRS family, and so should the false sentence in the closing Remark (Problem 2) and the coercivity percentages (Problem 3). The rest is wording.

Limits of this review: it is conditional on the given lemmas. I read Section 4 only to confirm that Section 6 uses its lemmas within their hypotheses (it does). The numerical tests support the algebra and the accounting; they do not replace the proofs.

Scripts: `scratch/review_B/` (`sym62.py`, `test_64.py`, `test_67.py`, `test_secondvar.py`, `worst_ratio.py`, `worst_verify.py`, `crit.py`, `worst_ratio_fixedM.py`, `worst_ratio_fixedM_check.py`, `worst_ratio_thmB.py`, `worst_ratio_thmB_check.py`, `worst_ratio_thmB_shoot.py`, `test_cor13.py`, `test_molly.py`, `fix_cor.py`, `l0_vacuous.py`, `spike.py`, `pic.py`; particle runs: `run_pic1.py 0.01 250 mild`, `run_pic1.py 0.1 250 strong`, `run_pic_tight.py 0.03 160 strong`, `run_pic_tight2.py 0.03 160 strong`).
