# Referee report on Theorem A (Sections 1.1-1.4, 2, 3, 4, 5)

- File: `solution/solution.md`, md5 `ffd3cdf3859e8ddd0940e6ed1c4e692c` (70225 bytes). All line numbers refer to this version.
- Not reviewed: Sections 6-10 and the appendix. I consulted them only for definitions and cross-references. I did not read the other two reports in `reviews/`.
- Method: every formula and inequality in my part was re-derived by hand. The key ones were then tested with my own code in `scratch/review_A/`, written independently of `solution/code/`. The only author script I ran is a private copy of `check_budget.py`; it works. The cited statements were compared with the TeX sources of GRS (2204.10620) and RRS (gr-qc/9306020).

## 0. Verdict

**Theorem A is proved as written: yes.** The inputs taken on trust are the two the text names: the GRS construction of the shells and the RRS exterior existence theorem. I found no false statement and no gap in the chain Prop. 2.1 -> Lemma 3.1 -> Lemmas 4.1-4.4 -> Section 5.

The main defect lies outside the theorem. The sentence that turns Theorem A into "every sufficiently small perturbation of the shell" (l.74, used by the Answer, l.6) is not proved, and "small" is not defined there (problem 1).

Section 3 of this report gives an exact identity that would replace Lemmas 4.3 and 4.4 by a half-page argument, remove the sup norm from the hypotheses, and raise the explicit threshold from 1.5e-16 M to about 8e-5 M for the GRS example. It is optional.

## 1. Verdict per statement

| Statement | Line | Verdict |
|---|---|---|
| (1.1)-(1.3), class A(M') | 18-30 | correct |
| (1.4), (1.5), consequences (a)-(c) | 34-46 | correct; they follow from GRS as cited |
| g, K, L_1, "the shell has L in K", (1.6), good particles | 50-58 | correct |
| Theorem A, statement | 66-72 | correct |
| Paragraph after Theorem A | 74 | **correct after a fix in the text** (problems 1, 2) |
| Prop. 2.1 | 99-105 | correct; two one-line additions (problem 6) |
| Remark on the momentum bound | 107 | correct |
| (3.1)-(3.4) | 115-138 | correct |
| Lemma 3.1, (3.5), (3.6), antisymmetry | 140-148 | correct |
| (3.7) and the comment on the black hole mass | 152-154 | correct |
| Energy-budget paragraph | 156 | statement true, **justification incomplete** (problem 3); not used in any proof |
| (4.1) | 164-165 | correct; the displayed rounding does not give the third bound (problem 4) |
| Lemma 4.1, (4.2), (4.3), "Consequence" | 169-177 | correct |
| Lemma 4.2, (4.4) | 181-186 | correct |
| (4.5), Lemma 4.3, (4.6), (4.7) | 192-222 | correct |
| Lemma 4.4, (4.8), (4.9) | 226-238 | correct; add eta_3 <= eta_1 (problem 5) |
| Section 5: M^delta <= E^0 N^delta, partition, (5.1), (5.2) | 244-260 | correct |
| Fixed set of bound particles | 262 | correct |

**Order of constants (no circularity).** c_1, L_1, g -> eta_1, c_2 -> Theta = 4 -> T = 5/c_2 -> C(Theta,T), eta_2 -> eta_3 -> R_* -> eta_0. No constant uses a later one, and none depends on delta, t, the particle or the momentum support.

## 2. Problems, most serious first

### Problem 1. "Sufficiently small perturbation" is neither defined nor proved (l.74, l.6). Medium for the claimed answer, none for Theorem A

Quote (l.74): "Condition (1.8) is open ... So Theorem A applies to all shells with delta <= delta_A and to all their sufficiently small perturbations."

What is wrong:

- No topology is given, and the choice matters. In the plain sup norm (1.8) is not open, because a small amplitude on a huge support has large mass. In the number norm it is not open either, because a few very fast particles carry large energy.
- The other hypothesis, eta <= eta_0, contains M * int (1+L/M^2) sup_{r,w} f dL. So a perturbation that is small in mass, energy or L^1 is not covered as written. The sup part is really used, in the near part of Lemma 4.3 (l.203).
- Corollary 1.3 supplies a precise statement, but only through Theorem B and under the extra assumption (Phi4).

Smallest fix with the present proof. Add this corollary:

> Let B = {r <= R, |w| <= W, L <= Lambda} contain supp f^delta for all delta <= 1. There are delta_A, c > 0, independent of delta, such that for delta <= delta_A every (M', f) with f in A(M') supported in B, |M'-M| <= c and sup|f - f^delta| <= c delta satisfies the hypotheses of Theorem A.

Proof. In the variables (r,w,L) there is no metric factor in M_ADM - M' = 4 pi^2 int <v> f dr dw dL, so M_ADM - M' <= M^delta + C c delta. Also F(L) <= F^delta(L) + c delta for L <= Lambda, so eta <= eta[f^delta] + C c delta. On r > a_L one has |m - m_0| <= c + C c delta, so N_g >= (1 - C c)(N^delta - C c delta). Insert M^delta <= E^0 N^delta and N^delta >= c' delta (Lemma 6.1).

The black hole mass may therefore change by an amount independent of delta.

Better fix: use Section 3 below. Then smallness of |M'-M| and of the perturbation in the energy norm is enough.

### Problem 2. The shell itself is in general not in the class of Theorem A (l.74). Minor

Theorem A assumes f in C^1_c. The shell f^delta is not C^1 if l <= 1, or if Phi fails to be C^1 on the range of 1 - E/E^delta (including at 0). This includes the example computed in Section 8 (Phi = alpha_+, l = 1). For the static shell itself nothing needs proving, but the sentence "applies to all shells" is not literally true.

Fix: move the remark on regularity (l.365, end of 6.6) to Section 1.4.

### Problem 3. Energy budget: existence of the data is only sketched (l.156). Minor, not used in any proof

- The area count gives a measurable rearrangement, not an element of A(M), which must be C^1 (or at least as regular as f^delta).
- "By continuity one of them has energy M^delta" names no continuous family.

Fix: use an explicit smooth map. At fixed L let (r,q) -> (R(r), q/R'(r) + tau), where the tortoise coordinate R + 2M ln(R/2M - 1) is a linear function alpha r + beta. The map preserves dr dq, L, the particle number and all Casimirs exactly. The energy is continuous in tau and unbounded, and at tau = 0 it is below M^delta for suitable alpha and small delta.

I computed this for the GRS example. The energy agrees with M^delta to 10 digits and all matter is in r < 2.49 M:

| delta | alpha | energy at tau = 0 | tau | min(1-2m/r) |
|---|---|---|---|---|
| 1e-5 | 0.2 | 0.540 M^delta | 23.90 | 7.7e-3 |
| 1e-6 | 0.3 | 0.349 M^delta | 62.0 | 1.2e-3 |
| 1e-8 | 0.5 | 0.170 M^delta | 292 | 3.1e-5 |

So the claim in the text is true.

### Problem 4. (4.1): the third bound does not follow from the first two (l.165). Minor

From e^mu >= 2/5 and e^{2 lambda} <= 6 one gets e^{mu-lambda} >= 0.4/sqrt(6) = 0.1633 < 1/6. The bound itself is true: the unrounded values are e^mu >= 0.4188, e^{2 lambda} <= 5.435 and e^{mu-lambda} >= 0.1796.

Fix: write e^mu >= 0.41, since 0.41/sqrt(6) = 0.1674 > 1/6.

### Problem 5. Lemma 4.4 needs eta_3 <= eta_1 (l.226). Trivial

The proof uses Lemma 4.1(b) and (4.2), which need |M'-M| <= eta_1. Say so in the statement or in the first line of the proof.

### Problem 6. Prop. 2.1: uniqueness and m = M' at the inner boundary (l.99-105). Trivial

- "Unique" is claimed but not argued. Add: M_ADM is conserved, so any solution restricts to an exterior solution with m_infinity = M_ADM. RRS uniqueness applies on r >= r_1 + t. Inside, |dr/dt| <= 1 gives f = 0, hence m = M' and mu is determined. Iterate.
- "m = M' near the inner boundary" deserves a reason: by (3.2) m is constant in time where f = 0.
- For information: RRS say that the proof of their local existence theorem (Theorem 3.1) "will only be sketched". The proposition is as solid as that citation.

### Problem 7. Idea (2) is too strong for fast particles (l.8). Trivial

"Exchanges only O(eta) energy" is true for bounded rapidity. For fast particles the exchange is O(eta * epsilon). I measured up to 14.9 eta for fast particles (2.4 eta * epsilon). The proof is not affected, because Phase 2 of Lemma 4.4 treats them separately.

### Problem 8. The threshold is extremely small and this is not quantified (Section 4.3, l.473). Information

Following the constants literally for the GRS example (L_0 = 15 M^2, E^0 = 0.98) gives

c_2 = 3.3e-4, T = 1.5e4 M, int X dt <= 3.9e8 eta, **eta_0 = 1.5e-16 M**.

For (L_0, E^0) = (20, 0.985) it is 1.2e-15 M, and for (12.5, 0.9477) it is 8.5e-18 M. So the theorem is purely qualitative as proved. For comparison, the delta = 1e-4 shell of the numerical runs has M^delta = 3.3e-3 M, about 13 orders of magnitude above this eta_0; M^delta <= eta_0 would need delta of order 1e-18. The text (l.473) only says "very small".

Fix: quote a number, or use Section 3 below.

### Problem 9. Cosmetic

- l.181: "0 < R <= 3M', R > 2M'" should read "2M' < R <= 3M'".
- l.184: the "otherwise" covers only the claim w > 0. The claim r < R on [0,s) then follows because r is increasing. Say it.
- l.197: eta_2 does not depend on T, and the constants of Lemma 4.3 do not depend on L_1. L_1 enters only in Phase 1 of Lemma 4.4, through <v> <= N cosh(Theta).
- l.233: "the largest interval" should be "the largest interval with left endpoint t_0".
- l.67: theta_0 < 1/4 strictly.
- Notation: N = sqrt(1+L/r^2) against N_g, N_in, N^delta; In_R against N_in; theta_0 (a fraction) against theta(t_0) (a rapidity); T is used for three different times.

## 3. Optional: an exact identity that replaces Lemmas 4.3 and 4.4

Status: derived by me by hand and checked numerically as described below. Nobody else has read it, so the author should re-derive it before using it.

Units M = 1. Put h := M_ADM - M'. Along a characteristic let m = m(t,r(t)), E = M_ADM - m, let Q and Sigma be the integrals of q f and S f over {r~ > r(t)}, and let B be the second term of (4.5) without its sign, that is e^{mu-lambda} times the bracket. The flux through the moving sphere, with the antisymmetry used for (4.7), gives

    E' = 4 pi r^2 e^{mu-lambda} (j - u rho),      Q' = 4 pi r^2 e^{mu+lambda} (p - u j) + Sigma .

So (4.5) and (3.5) are *exactly*

    theta' = -(Q' - Sigma)/r - B ,      (ln eps)' = [ e^{2 lambda} E' - u (Q' - Sigma) ] / r .

With phi = theta + Q/r, A = (1/2) ln[(r-2m)/(r-2M_ADM)], H = ln cosh(phi) - ln cosh(theta) this becomes

    (*)   phi' = -B - Q r'/r^2 + Sigma/r
    (**)  d/dt[ ln eps - A + H ] = r' E/((r-2m)(r-2M_ADM)) + (tanh phi - tanh theta) phi' - u Q r'/r^2 + u Sigma/r .

No pointwise matter term is left.

**Lemma (replacement).** Let h <= 1/100, |M'-M| <= min{1/100, eta_1}, h <= 10 c_2. If a good particle reaches a_L at time t_0 and stays in r > r_b on [t_0, t_b), t_b <= infinity, then |ln eps(t) - ln eps(t_0)| <= 12.1 h on [t_0, t_b).

*Proof.* On r~ >= r(t) >= 5/2 we have 2m <= 2.04. Hence:

- 0 <= E <= h and |Q| <= h r/(r-2.04).
- |Sigma| <= h s(r) with s(r) = max{2.04/(r(r-2.04)), 1/r}, and the positive part of Sigma is at most h/r. This holds because S/eps = e^{mu+lambda} [ -(e^{2 lambda} m/r^2)(1+u^2) + (L/r^2)/(r <v>^2) ] and (L/r^2)/<v>^2 <= 1 - u^2.
- Since r' < 0 and |u| = |r'| e^{lambda-mu} with e^{lambda-mu} <= e^{2h/(r-2.04)} r/(r-2.04), the first, third and fourth terms of (**) integrate to at most 1.921 h, 0.626 h and 1.364 h. These are integrals over r in [5/2, 6], so the duration of the transit does not enter.
- As B >= 2 c_2 >= (positive part of Sigma)/r, (*) gives phi' <= |Q r'|/r^2. So the total variation of tanh(phi) is at most 1.04, and the second term contributes at most 2.35 h.
- The boundary terms satisfy 0 <= A <= h/(r-2.04) and |H| <= |Q|/r <= h/(r-2.04), which gives at most 5.76 h.

The sum is 12.02 h. QED

**What it gives.**

1. (4.8) holds as stated with eta_0 = min{M/100, eta_1, 10 c_2 M, gM/120}. Section 5 needs only E^0 + g/2, and there gM/60 is enough in place of gM/120. For the GRS example gM/60 = 7.5e-5 M is the smallest of the four numbers, compared with 1.5e-16 M before. It covers shells up to delta of about 2e-6 (for Phi = alpha_+, l = 1).
2. The second entry of the maximum in (1.7) can be dropped in Theorem A, because in Sections 1-5 the bound F(L) is used only at l.203. I did not check whether Sections 6 and 7 need it elsewhere.
3. Theta, T, the near/far split and the two phases disappear. Finiteness of t_b is not needed in Section 5 either.
4. Problem 1 gets a clean answer, for every shell of GRS and every f in A(M'). Let d = 4 pi^2 int <v> |f - f^delta| dr dw dL. If M^delta + d <= eta_0, |M'-M| <= eta_0 and d <= g N^delta/32, then (1.8) holds. Reason: M_ADM - M' <= E^0 N^delta + d and N_g >= (1 - 1.45(|M'-M| + d)) N^delta - 2d. No further condition on the support or on the sup norm is needed.

**Checks.**

- (*) and (**) against the characteristic system and the Vlasov PDE differentiated directly, with none of (3.5), (3.6), (4.5), (4.7) used on the left side: differences at most 5e-13 in (*), for matter masses 0.05-0.24 M' and 1.9-2.9 M', and at most 2e-13 in (**), for matter masses 0.05-0.24 M'. The quantities compared are of size 4e-4 to 8e-2 (`a9_exact_theta.py`, `a10_sharp_energy.py`).
- Attack with very thin cold shells, for which the sup-norm part of eta is huge, with 200 test particles in each of 6 set-ups: the largest |change of ln eps| is 2.9 h, against the bound 12.02 h (`a12_sharp_dynamic.py`).
- Constants: `a11_sharp_constants.py`. The inequality in item 4: `a13_L1_corollary.py`.

## 4. Places a careful reader could not follow without extra work

1. l.74: which topology "open" refers to (problem 1).
2. l.184: the step from "at time s the outgoing particles in r < R are exactly G(s)" to the displayed identity needs "s < tau if and only if the particle is in G(s)", and Fubini.
3. l.214: the sign of the boundary flux. Say that the relative velocity is dr~/dt - dr/dt and that a positive value means entering the outer region. Say also that E has no source term because (3.5) is a pure pair exchange.
4. l.222: name the final constant, C(Theta,T) = 2 C_Theta (1+T).
5. l.165: the rounding (problem 4).
6. l.248: the four states are disjoint because R_* >= 6M > a_L. Say it.
7. l.253: the constant C is uniform because r >= 5M/2 and L <= L_1.
8. l.156: "by continuity" (problem 3).
9. l.262: the A_n are subsets of the *initial* phase space with the measure f dz. This is what makes the limsup argument meaningful.

## 5. Attempts to break the proof

### 5.1 Special cases, checked by reasoning

| Case | Result |
|---|---|
| Very large momentum of the particle | Phase 2 of Lemma 4.4; the energy is at least 4.3 |
| Very large momentum of the partners | far part of Lemma 4.3; the constant depends only on the particle's own rapidity |
| L = 0, L outside K, start inside r_b | foreign; their energy is positive and is dropped in (5.1); the outflow is bounded by Lemma 4.2 |
| Start far away | good if L is in K, and then state 3 or 4 applies; foreign otherwise |
| w = 0 exactly at a_L | impossible at a first arrival (l.177) |
| w = 0 at r_b | Lemma 4.1(a) applies |
| Several crossings of the same partners | handled by the functional G; no counting of crossings is needed |
| Grazing encounters | near part, sup bound |
| Particle in transit at time t | (4.8) holds on all of [t_0, t_b] |
| Matter arbitrarily close to r = 2M' | Lemma 4.2 needs no smallness |
| N_g = 0 | then (1.8) forces f = 0; trivial |
| M' < M or M' > M | (4.2) uses only m >= M' and the distance of M' from M being at most eta_1 |

### 5.2 Numerical attacks

| Test | Result |
|---|---|
| All pointwise identities of Sections 2-4 at 200 random points, 50 digits | deviation at most 6e-46 |
| (3.4) and (4.7) against the PDE, matter mass 1.9-2.9 M' | relative difference at most 4e-12 |
| Claims of 1.2, 1.3, (4.2) and e_min > sqrt(8/9) for 3530 pairs (L_0, E^0) | 0 violations |
| GRS shell facts for 72 shells with my own solver | all hold |
| Inequalities in the proof of Lemma 4.3, 200000 random configurations, partner rapidity up to 25 | 0 violations |
| 12 beam set-ups, 240 test particles each, eta = 1e-3 to 1e-2, run to t = 130 M | all 2880 reach r_b; longest transit 21.7 M; none turns round; int X dt <= 0.043 eta |
| Lemma 4.2 with 2-25% of M' placed near the hole | outflow / initial outgoing energy = 0.68-0.93 (must be <= 1); (4.4) holds; at most one inward crossing |
| Theorem A for the delta = 1e-4 shell with perturbations 2e-5 below the threshold (1.8), t = 400 M, 4 kinds | N_in/N_g >= 0.756, bound (5.2) is 0.049; lowest crossing energy 0.98461 > E^0 + g/2 = 0.98226; none re-emerges |

Limits of this evidence:

- The simulations use eta = 1e-3 to 1e-2, about 13 orders of magnitude above the literal eta_0. They can expose gross errors but cannot confirm the constants.
- In the first version of the Lemma 4.2 test, (4.4) appeared to fail (by 0.029). The cause was unresolved pile-up at the horizon in my code (ADM drift 2.5e-2). With a finer grid the violation is gone. In the four resolved set-ups the ADM drift is 3e-4, 9e-4, 8e-3 and 8e-7, each smaller than the margin in (4.4).
- Several runs took longer than one minute (up to a few minutes).

## 6. Overall verdict

**Is Theorem A proved as written? Yes**, given the GRS construction and the RRS existence theorem as cited.

Before the file claims to answer the question for "every sufficiently small perturbation" on the basis of Theorem A, problem 1 must be fixed by adding a corollary with a stated norm. Problems 2-6 are short text changes.
