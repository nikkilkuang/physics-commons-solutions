# PC-19: Closed locally conformally flat static vacuum near-horizon geometries with λ > 0, classified in every dimension (computer-assisted), and non-LCF horizons on S^n, RP^n (n ≥ 4) and odd-dimensional lens spaces (argued)

# Part I. Statements, proof map, limits, related work, checks

> **What is claimed.**
> - **Theorem A (computer-assisted proof).** The classification of closed, connected, locally conformally flat (LCF) static vacuum near-horizon geometries with λ > 0, in every dimension n ≥ 3 (§I.1). The two decisive parts are computer-assisted: **uniqueness and exhaustion of the solutions with nonconstant potential for 3 ≤ n ≤ 7, and their nonexistence for n ≥ 8.** They rest on interval certificates written by the solving agent.
> - **Theorem B (argued; numerical support only).** For every n ≥ 4, infinitely many pairwise inequivalent non-LCF horizons with nonconstant potential on S^n and RP^n, and for odd n ≥ 5 on every linear lens space (§I.1). The proof is an analytic matching and degree argument written by the solving agent. It is unrefereed, gives only the late members of each sequence (small pole radius) and no explicit member.
>
> **What is not claimed** (§I.5): a non-LCF horizon on S^3 (the registered Lean statement, which this submission does not address); a classification of non-LCF horizons; all other results of the run.
>
> **Arithmetic of the certificates.** Interval arithmetic in binary64 with round-to-nearest, in which every operation is widened outward by 2^-50|x| + 2^-1000 (`allowance` in `verify/solution/shape_flow.cpp`). This is **not directed rounding, and not an external validated library.** Pole series and hypergeometric tails use Arb (python-flint 0.9.0). The single parameter box (H27) that covers every n ≥ 26 clears its threshold 1/1024 by **only about 1.2%** in the default mode (about 7.1% in the refined mode).

**The proofs are AI-generated and have not been refereed.** They were written by GPT-6.2 Astra in a single autonomous 24-hour run in the Codex CLI. No human has read them.

Part I was written for this submission by the preparing agent (Claude Opus 5.5 in Claude Code). Part II copies the run's write-up verbatim (see its header). The notation is the run's.

## I.1 The claimed results

**Setting.** M is a smooth closed connected n-manifold, n ≥ 3, with a Riemannian metric g, a smooth function u > 0 and a constant λ > 0 such that

  u (Ric_g − λ g) = 2 Hess_g u.

This is the task's static vacuum near-horizon equation with m = 2 and horizon field X = −2∇log u (the task's "Relation to the horizon equation"; for λ > 0 the closed horizon one-form is exact [BGKW, Theorem 1.2]). The pair is *nontrivial* when u is nonconstant, that is X ≠ 0. Part II writes the equation as (1) with m = 2, and μ = uΔu + |∇u|² + λu² is constant (equation (3), from [HPW]). Scaling g and multiplying u by a constant are the two scale freedoms; Part II fixes them by λ = n + 1 and μ = 1.

**Theorem A (computer-assisted proof).** Suppose in addition that g is locally conformally flat.
1. If u is constant, (M, g) is a round spherical space form (any n ≥ 3).
2. If n ≥ 8, u is constant.
3. If 3 ≤ n ≤ 7 and u is nonconstant, M is diffeomorphic to S^n or RP^n. With λ = n + 1 and μ = 1, the solutions on S^n are, up to isometry, exactly one sequence (g_j, u_j), j = 1, 2, …, with g_j = dt² + a_j(t)² g_{S^{n−1}} and u_j = u_j(t). u_j takes the same value p_j at both poles (p_j is the S² radius of the Einstein lift, II.5 and II.6), and a_j, u_j are symmetric about the middle. p_j is the unique root of Θ(p_j) = −jπ, where Θ is the continuously lifted argument of the centre point of the cap equation, (D11) for n = 3 and (H1) for n ≥ 4. The index j = 0 gives the product of round spheres, with constant u. The ratios satisfy p_{j+1}/p_j → e^{−π/σ} with σ = ½√(n(8−n)). Every match is transverse. On RP^n the solutions are exactly the antipodal quotients of these, and every member has one.

*Status: computer-assisted proof, AI-written and unrefereed. The decisive steps (uniqueness for 3 ≤ n ≤ 7, nonexistence for n ≥ 8) rest on the solving agent's custom binary64 interval arithmetic (per-operation outward widening, not directed rounding, not an external validated library) and Arb; the other steps are analytic, and the reduction relies on [HPW, Theorem 1.5] and [BGKW, Theorem 1.2 and Remark (2)].*

Source statements: the theorem at line 5982 (n = 3), the paragraph "Exhaustion in the oscillatory dimensions" at line 8586 (4 ≤ n ≤ 7), the sections at lines 8633–8888 (n ≥ 8), and the threshold theorem at line 8817, which collects all dimensions. The run labels the n = 3 theorem "computer-assisted on a compact parameter interval". The threshold theorem at line 8817 is copied verbatim and carries no such label; it is computer-assisted in the same sense (§I.3).

Existence of these sequences is due to Böhm [Bö] (as stated in [HPW], Example 4: "Böhm [Bö1] has constructed non-trivial rotationally symmetric (λ, n+m)-Einstein metrics on S^n and D^n for n = 3, 4, 5, 6, 7"). What Theorem A adds is that the list is complete for 3 ≤ n ≤ 7 (one profile for each index, no asymmetric profiles) and empty for n ≥ 8. Through the Einstein lift dt² + a² g_{S^{n−1}} + u² g_{S²}, the last sentence of the theorem at line 8817 restates the n ≥ 8 part of Theorem A as a statement about doubly warped Einstein metrics on S^n × S² (§I.7).

**Theorem B (argued: an unrefereed analytic matching and degree argument by the solving agent; numerical support).** Fix 2 ≤ d ≤ 6 and k ≥ 1, and put n = k + d + 1. For all sufficiently large j there are smooth solutions (g_j, u_j) on S^n with nonconstant u_j and g_j not locally conformally flat, of the form

  g_j = dt² + A(t)² g_{S^k} + b(t)² g_{S^d},  u_j = c(t),

so that dt² + A² g_{S^k} + b² g_{S^d} + c² g_{S²} is Einstein on S^n × S² ((J1)). The S^d collapses at one end and the S^k at the other. The first-pole radii p_j = c(0) tend to zero with p_{j+1}/p_j → exp(−2π/√((d+1)(7−d))) ((J2)). No two members are isometric after rescaling g and u. The isometry group of each g_j is O(k+1) × O(d+1), and each fails LCF because the curvature combination W₄ of line 234 is positive. Consequently:
- every S^n with n ≥ 4 carries infinitely many such solutions (d = 2, k = n − 3);
- so does every RP^n with n ≥ 4 (the antipodal quotient);
- so does every linear lens space of odd dimension n ≥ 5, with any free weights (d = 3, k = n − 4).

*Status: argued. An AI-written, unrefereed analytic proof (inner–outer matching and a degree argument); numerically supported only, by floating-point shooting of the run and of the review; no certificate is claimed. The run also contains interval certificates of individual members ((J12)–(J13), solution.md lines 344 and 734–772; `sphere4_certificate.py`, `positive_join_certificate.py`); they were not reviewed and are not included.*

Source: the theorem at line 47 and its proof, lines 49–241. Two remarks on that statement:
- It says "conformally inequivalent". Its proof shows that infinitely many members are "pairwise inequivalent even allowing both scale freedoms" (line 224) and that distinct normalized members are not isometric (line 238). Only this is claimed here.
- Its two sentences on curvature-operator certificates and on the space forms in (Q1) are not claimed, and (Q1) is not included.

The argument gives existence only for small pole radius, with no explicit j and no explicit member. For n = 5 and n = 7, non-LCF horizons on S^n already follow from Siffert's Einstein metrics [Si] (II.1, line 59). We claim no novelty in these two dimensions.

## I.2 Proof map

Notation: d = n − 1 in Theorem A. p is the radius of the S² fibre at a pole of the Einstein lift. (D11) and (H1) are the run's cap equations for n = 3 and n ≥ 4. The table follows the critical path of the review (§I.6).

| # | Step | Where in Part II | Programs in `verify/` | Status |
|---|---|---|---|---|
| 1 | λ > 0: the horizon one-form is exact and π₁ is finite, so the universal cover is compact | II.3, line 1791 | – | published: exactness [BGKW, Theorem 1.2(i)]; finite π₁ [BGKW, Remark (2) after Theorem 1.2, via Limoncu's Myers-type theorem]; relied on, not re-checked by the review or by us |
| 2 | LCF on the simply connected cover gives g = dt² + a² g_{S^{n−1}}, u = u(t) | II.3; line 8819 | – | published [HPW, Theorem 1.5]; the review checked its hypotheses for m = 2 in the run's copy |
| 3 | The topology is S^n or RP^n; the only free quotient is antipodal and needs midpoint symmetry | II.3 | – | analytic |
| 4 | Einstein lift, cap equations (D11)/(H1), p ≤ 1; a match is y_c = 0 with equal centre energy J | II.5 (lines 5870–5920), II.6 (lines 8485–8530) | `check_spiral.py`, `check_dimension.py` | analytic |
| 5 | Small-pole asymptotics and spacing, (D10)–(D13), (H4)–(H9) | II.5, II.6 | `check_spiral.py` | analytic |
| 6 | **3 ≤ n ≤ 7: J_c and Θ strictly increasing**, (D14) on 2^-13 ≤ p ≤ 1 (n = 3), (H10) on 2^-18 ≤ p ≤ 1 (n = 4…7) | II.5 line 5986; II.6 line 8603 | `matching_certificate.py`, `dimension_certificate.py --d 3…6` | **computer-assisted** |
| 7 | Smaller poles: transfer-matrix bootstrap with explicit constants, (D15)–(D17) and the uniform continuation after (H10) | II.5 lines 6036–6066; II.6 lines 8621–8632 | the same programs (certified inputs) | analytic, with certified inputs |
| 8 | **n = 8:** sign split on 2^-18 ≤ p ≤ 1, and the tail (H11) | II.6 lines 8633–8654 | `dimension_certificate.py --d 7`, `check_critical_distance.py` | **computer-assisted**, analytic tail |
| 9 | **9 ≤ n ≤ 25:** the same structure with hypergeometric tails (H13)/(H14) | II.6 lines 8655–8694 | `dimension_certificate.py --d 8…24`, `check_dimension.py` | **computer-assisted** |
| 10 | **n ≥ 26:** (H22) via (B5), the barrier (H24), and (H25) by one three-parameter box (H27) over 0 ≤ 1/n ≤ 5/128, a₀ ∈ [0, 1], ω ∈ [0, ½] | II.6 lines 8695–8888; II.4 | `high_dimension_certificate.py`, `check_high_dimension.py`, `check_large_dimension.py` | analytic reduction and **one computer-assisted box** |
| 11 | Theorem B: inner Böhm-type oscillation (2 ≤ d ≤ 6), outer join limit, matching by a degree argument; W₄ > 0; isometry group; quotients | II.1 | `check_sphere_construction.py`, `check_diagonal_caps.py`; the review's `indep_join.py` | **argued**; numerical support only |

"None for n ≥ 8" is computed, not analytic. The analytic part of II.6 gives finitely many profiles in each dimension n ≥ 8 (lines 8530–8583) and reduces all n ≥ 26 to the box (H27). The nonexistence itself rests on the certificates for n = 8…25 and on the box for every n ≥ 26, including the limit 1/n → 0. In particular n = 8 is covered by an interval certificate (831 cells), not only by an estimate.

## I.3 The computer-assisted steps and their arithmetic

| Step | Program (in `verify/solution/`) | Arithmetic |
|---|---|---|
| 6, 7 (n = 3) | `matching_certificate.py` with `shape_flow.cpp` | interval Taylor flow (Lagrange remainder from a Picard box, log-norm error transport); pole series as exact rational polynomials in Arb/FLINT |
| 6–9 (n = 4…25) | `dimension_certificate.py --d 3…24` with `shape_flow.cpp`, `parameter_flow.hpp` | the same flow with cubic Taylor models in the pole parameter; Arb for the ₂F₁ tails |
| 10 (n ≥ 26) | `high_dimension_certificate.py` with `high_dimension_flow.cpp`, `shape_flow.cpp` | affine models in the three box coordinates over dyadic cells |

All C++ interval operations are binary64 in round-to-nearest. Each result is widened outward by 2^-50|x| + 2^-1000, which covers the error of one rounding (at most 2^-53|x| plus a subnormal term) with a factor 8 to spare. The code is compiled with `-ffp-contract=off -fno-fast-math`. The exponential error factor is bounded by (1 − x/1024)^-1024 ≥ e^x, using only arithmetic. Where Part II says "outward rounded", it means this widening. The 1,392 lines of agent-written interval code (the three C++ files and their three Python drivers; `wc -l` in `check_output.txt`) have not been re-implemented in an external validated package (Arb, CAPD, VNODE). The review checked by hand the Jacobians, Hessians, basis change and the error bounds of the affine models (§I.6).

**Decisive margins**, from `check_output.txt` (default and `--refined` modes of each program, both run by `verify/run.sh`):

| Certificate | Decisive inequality (threshold) | Default mode | Refined mode |
|---|---|---|---|
| n = 3: (D14) on 2^-13 ≤ p ≤ 1, tail input (D15) | tail norm R < 10^-3; relative derivative defect < 1/50 | R ≤ 0.000577673, defect ≤ 0.00623471; 8933 cells | R ≤ 0.000577637, defect ≤ 0.00586777; 6246 cells |
| n = 4…7: (H10) on 2^-18 ≤ p ≤ 1, uniform tail | tail norm < 10^-6; defect < 1/40; radial and angular margins > 0 | tightest values: tail norm ≤ 7.7051e-07 (n = 4), defect ≤ 0.0123748 (n = 7), radial margin ≥ 0.5923 (n = 4), angular margin ≥ 0.9238 (n = 7); 142, 142, 266, 507 cells for n = 4…7 | 7.70502e-07 (n = 4), 0.0105984 (n = 7), 0.5925 (n = 4), 0.9416 (n = 7); 142, 142, 259, 499 cells |
| n = 8: sign split on 2^-18 ≤ p ≤ 1, tail (H11) | mW + outer error < 0 | mW ∈ [−9.34e-12, −8.66e-12], error ≤ 1.96405e-12, sum ≤ −6.696e-12; 831 cells | mW ∈ [−9.325e-12, −8.675e-12], error ≤ 1.96392e-12, sum ≤ −6.711e-12; 799 cells |
| n = 9…25: sign split, tail (H14) | linear input + quadratic error < 0 | tightest at n = 25: −0.00378413 + 5.11139e-05 (ratio 74); 183 to 982 cells per dimension | the same tail values; 181 to 389 cells per dimension |
| n ≥ 26: box (H27), 0 ≤ 1/n ≤ 5/128 | early part: z < −1/16; late part: max(z, w) > 1/1024 = 0.0009765625 | −0.41258861488 and 0.000987883221619, margin 1.16%; 3588 boxes (Taylor order 6, 128 steps) | −0.419240813597 and 0.0010463714904, margin 7.15%; 3001 boxes (Taylor order 7, 256 steps) |

The interval bounds above are the conservative ends of the printed enclosures, compared in exact rational arithmetic by `verify/summary.py`. The values and cell counts that Part II states (for example 8,933 and 6,246 cells, defects below 0.00624 and 0.00588, the table at line 8645, and the bounds −0.00378 and 0.000052 at line 8691) are reproduced.

The tightest margin on the whole path is the n ≥ 26 box: its smallest certified lower bound exceeds 1/1024 by about 1.2% in the default mode and about 7.1% in the refined mode (256 steps, Taylor order 7). The threshold 1/1024 is a safety offset chosen by the solving agent: the argument after (H27) needs only max(z, ω) > 0, which the certified lower bound 0.000987883 clears by its full size. The claim for all n ≥ 26 relies on this one box.

## I.4 Points for expert checking

1. **The custom interval arithmetic** of §I.3: the widening scheme instead of directed rounding, the Picard and log-norm bounds, and the Taylor-model arithmetic. Within it, first the n ≥ 26 box (H27) with its margin of about 1.2%.
2. **The (J1) gluing argument for Theorem B** (II.1, lines 96–230): a long inner–outer matching and Brouwer-degree argument written by the solving agent, not refereed. The review found no gap. Its independent two-pole shooting (`verify/review/indep_join.py`, floating point) finds genuine closed matches with W₄ > 0 for S^4, S^8 and S^10, with the spacing (J2) predicts. The review's table (its addendum; rerun for this submission with identical results, `check_output.txt`, section C):

| (k, d) | Horizon | Genuine matches p (mismatch) | Successive ratios | (J2) |
|---|---|---|---|---|
| (1, 2) | S^4 | 0.01940618866 (5.2e-11), 0.003833241596 (1.6e-09), 0.000756889332 (6.8e-09) | 0.1975, 0.1975 | 0.1974 |
| (5, 2) | S^8 | 0.01255304149 (3.9e-11), 0.0024791893 (4.6e-09), 0.0004895138995 (6.5e-09) | 0.1975, 0.1974 | 0.1974 |
| (7, 2) | S^10 | 0.05557310241 (5.8e-12), 0.0110177323 (1.1e-09), 0.00217590965 (1.7e-09) | 0.1983, 0.1975 | 0.1974 |
| (6, 3) | S^10 | 0.05500658798 (5.9e-11), 0.01145229965 (4.0e-09) | 0.2082 | 0.2079 |

   A match counts only if all six matching components agree to better than 10^-6; for (6, 3) the review also excludes p < 2·10^-3, where its double-precision shooting loses resolution. W₄ at the centre is positive at every match (between 2.19 and 6.34). The first (1, 2) match agrees with the run's own shooting (`check_sphere_construction.py`, p = 0.019406188609) to a relative difference of 2.6e-09. This supports, but does not prove, Theorem B. No d = 3 case with k odd (a lens-space dimension) was shot. The 64-point grid of `run.sh` steps over the third (6, 3) match near p ≈ 0.00238, which a finer scan by an audit agent with the same script (`verify/review/indep_join.py 6 3 4 9.5 96`, not run by `run.sh`; its output is not in `check_output.txt`) finds with the predicted ratio.

## I.5 What is not claimed

- a non-LCF horizon on S^3 (the registered V1 Lean statement);
- the general classification of non-LCF horizons;
- all three-dimensional obstruction, recognition and observation results;
- curvature-operator certificates (including the two sentences of the theorem at line 47);
- spectral results;
- the seven-dimensional space-form corollary ((Q1));
- the non-product Einstein metrics on S^n × S² that Theorem B implies;
- the run's material citing Wikipedia;
- every other side result of the run.

Their proofs are not in this document or in `verify/`; a few of their statements occur inside the included excerpts (see the Part II header). The run's `Solution.lean` is not included: its lemmas are auxiliary real inequalities and do not touch the registered statement.

## I.6 How this was checked

- **By the solver.** The run reran its programs many times. Where the run says "independent", it means a second implementation by the same agent.
- **By a deep review.** A separate review agent (Claude, of the same model family as the preparing agent, and a different model from the solver) wrote the review, using its own code. It:
  - checked the statement and hypotheses of [HPW, Theorem 1.5] for m = 2 in the run's copy;
  - checked the topology argument (step 3), re-derived the change of variables of (H1), and reproduced y_c with its own proper-distance integrator;
  - checked by hand the (D17) constants, the (H22)/(H23) eigenvalue argument, the barrier (H24) and the rescaling (H26);
  - checked by hand the Jacobians and Hessians of the flow, the basis change and the error bounds of the affine models (§I.3);
  - reran all interval certificates on a compute node;
  - recomputed the (H14) constants for d = 8…24 in Arb balls, and evaluated the (H11) bounds on a fine grid (`verify/review/arb_constants.py`; the (H11) part is a sampled check, not an interval bound);
  - reproduced every certified root bracket for n = 3 and the monotonicity margins for 3 ≤ n ≤ 7 by floating-point shooting (not shipped);
  - shot (J1) independently (§I.4).

  It found no error. It did not re-implement the interval library.
- **For this submission.** Part II was built by a script from the run's file and checked line by line against it by a second script. A cross-reference script found every equation tag, anchor and file link in Part II that points outside the included lines; each is tagged " [not included]" (Part II header). `bash verify/run.sh` runs every certificate in its default and `--refined` modes, the seven small checks of the run and the review's two scripts, then `verify/summary.py` tests the printed bounds against their thresholds and the values in this document. It was run from an empty copy with the pinned Python 3.12.16 environment and again in a fresh virtual environment built from `verify/requirements.txt`. Both runs passed, with identical program outputs. The output is `check_output.txt`.
- **No human** has checked the proofs.

## I.7 Prior and related work

Searches for this submission on 2026-12-26: Physics Commons issues on PC-19 and on near-horizon geometries (read-only), and one arXiv query for quasi-Einstein and near-horizon papers since 2026-12-20.

| Work | What it does | Overlap with this submission |
|---|---|---|
| Böhm [Bö] | Infinitely many non-round cohomogeneity-one Einstein metrics on S^5…S^9 ([W], p. 1) and on other low-dimensional spaces; by [HPW], Example 4, also the rotationally symmetric m = 2 solutions on S^n, 3 ≤ n ≤ 7, behind Theorem A | Existence in Theorem A is Böhm's. New, as far as we know: exhaustion and uniqueness for 3 ≤ n ≤ 7. The inner oscillation of Theorem B is of Böhm's type. |
| He–Petersen–Wylie [HPW] | Warped product Einstein metrics through the quasi-Einstein equation on the base; Theorem 1.5: a complete simply connected solution with harmonic Weyl tensor and W(∇w, ·, ·, ∇w) = 0 is a warped product dt² + ψ² g_L | The reduction of Theorem A (step 2). |
| Bahuaud–Gunasekaran–Kunduri–Woolgar [BGKW] | The problem's source: static near-horizon geometries as quasi-Einstein manifolds; for λ > 0 the horizon form is exact (Theorem 1.2) and π₁ is finite (Remark (2) after it) | Step 1. The problem records the LCF branch through Böhm's examples and asks for more. |
| Nienhaus–Wink [NW] | Three non-round Einstein metrics on S^10; numerics on products (Remark 5.5, as cited by the run) | Numerical support for the n ≥ 8 part (the run's line 8483). No proof of it. |
| Wang [W] | Computer-assisted SO(d₁+1)×SO(d₂+1)-invariant Einstein metrics on S^10…S^13 and S^7 × S^3. Its numerical experiments suggest that there are no further non-round, non-product such metrics in dimensions ≥ 10 (p. 2, "consistently with Conjecture B of [NW]") | Through the Einstein lift, Theorem A for n ≥ 8 is the case S² × S^n (d₁ = 2, d₂ = n − 1 in [W]) of that numerical statement, here with a computer-assisted proof. We are not aware of an earlier proof of this case. |
| Siffert [Si] | Infinitely many Einstein metrics dt² + a² g_{S^p} + b² g_{S^p} + c² g_{S^q} on S^5 × S², S^5 × S³, S^5 × S^4 and S^7 × S², by an inner–outer matching | With q = 2 these give non-LCF horizons on S^5 and S^7, so Theorem B is not new there. The (J1) construction is of the same type, with one radius kept positive at the matching end (line 59). |
| Chi [Chi] | Non-existence of cohomogeneity-one Einstein metrics of two summands on a class of double disk bundles | Its hypothesis needs a positive structural constant, so direct products of spheres are not covered (the review). No conflict. |
| Cochran–Valiyakath–Wylie [CVW]; Araujo–Valiyakath [AV] (December 2026) | Classification of compact 4-dimensional m-quasi-Einstein metrics with constant scalar curvature (locally homogeneous); left-invariant quasi-Einstein metrics on solvmanifolds | Different classes of solutions (abstracts only). No overlap found. |
| Physics Commons #1821 (PC-3458), #3829 (PC-3461), #6329 (PC-11026), all accepted | #1821: for a fixed smooth metric on a closed connected section of a vacuum near-horizon geometry in D ≥ 5, the number of near-horizon data on it (one if Ricci-flat, otherwise zero or two) and their reconstruction. #3829: for Λ > 0, smooth compact *nonstatic* U(1)²-invariant vacuum near-horizon geometries on locally S³ cross-sections in 5D are the Kerr–dS₅ family; for Λ < 0, local bifurcation. #6329: closed connected *rotating* (h not exact) vacuum near-horizon geometries in D ≥ 5 with Λ = 0 | #3829 and #6329 assume a nonstatic or rotating horizon, and #6329 also Λ = 0; our horizons are static (X = −2∇log u is exact) with λ > 0. #1821 works at a fixed metric and does not classify metrics. No overlap of results. |

There is no other Physics Commons submission on PC-19.

**New here, if correct** (we are not aware of earlier proofs):
- exhaustion and uniqueness of the LCF solutions for 3 ≤ n ≤ 7, and their nonexistence for n ≥ 8 (computer-assisted);
- non-LCF horizons with nonconstant potential on S^4, S^6 and S^n for n ≥ 8, on RP^n for these n, and on lens spaces of odd dimension n ≥ 9 (argued). For n ≥ 8 we are not aware of any earlier horizon on S^n with nonconstant potential; Theorem A excludes LCF ones there.

The review could make only a limited literature search. The non-product Einstein metrics on S^n × S² implied by Theorem B were not checked against the cohomogeneity-one Einstein literature and are not claimed.

## I.8 Timing and history (from `log.md`)

The run lasted from 2026-12-24T09:09:49Z to 2026-12-25T09:07:37Z. The log entries carry `date -u` stamps written by the agent.
- 11:12:19Z: the n = 3 classification, with 8,933 and 6,246 certified cells in the two modes.
- 11:31:48Z and 11:33:10Z: the certificates for n = 4…7 and the exclusion of n = 8 (831 cells).
- 12:16:56Z: the first closed non-LCF constructions, from Siffert's metrics. The (J1) construction follows in the afternoon; its numerical shooting is recorded at 15:28:20Z.
- 14:53:25Z: the certificates up to n = 25.
- 2026-12-25T00:55:14Z: the complete dimension threshold for n ≥ 26, with 3,588 and 3,001 certified boxes.

The run spent most of its time on three-dimensional obstruction and recognition results, which are not part of this submission.

## References (Part I)

- [AV] R. Araujo, N. Valiyakath, *Quasi-Einstein metrics on solvmanifolds*, arXiv:2612.35795. Abstract opened by us.
- [BGKW] E. Bahuaud, S. Gunasekaran, H. K. Kunduri, E. Woolgar, *Static near horizon geometries and rigidity of quasi-Einstein manifolds*, Lett. Math. Phys. (2022), arXiv:2208.02962. Opened by the run (full text). Theorem 1.2 is relied on; neither the review nor we re-checked it.
- [Bö] C. Böhm, *Inhomogeneous Einstein metrics on low-dimensional spheres and other low-dimensional spaces*, Invent. Math. 134 (1998), 145–176, DOI 10.1007/s002220050261. The bibliographic data were checked on the publisher's article page (opened by the run) and in the Crossref record (opened by us; the publisher's page returned an error to us). The article's text was not opened by the run, the review or us; its content is credited as [HPW], Example 4 and [W], p. 1 state it.
- [Chi] H. Chi, *Non-existence of cohomogeneity one Einstein metrics of two summands*, arXiv:2505.06631. Opened by the review (full text).
- [CVW] E. Cochran, N. Valiyakath, W. Wylie, *Quasi Einstein metrics with constant scalar curvature in low dimensions*, arXiv:2612.41231. Abstract opened by us.
- [HPW] C. He, P. Petersen, W. Wylie, *On the classification of warped product Einstein metrics*, arXiv:1010.5488. Opened by the run (full text); Theorem 1.5 checked by the review in the run's copy.
- [NW] J. Nienhaus, M. Wink, *Einstein metrics on the ten-sphere*, arXiv:2303.04832. Opened by the run (§§2–5) and by the review (abstract). Remark 5.5 is cited as the run reports it.
- [Si] A. Siffert, *Detecting Einstein metrics on products of spheres*, arXiv:2610.00066. Opened by the run (full text) and by the review (abstract).
- [W] Q. S. Wang, *Doubly warped product Einstein metrics on spheres*, arXiv:2606.05519. Opened by the run (full text); the passages cited here were read by us in the run's copy.
- Physics Commons issues #1821, #3829 and #6329 (titles and status read by us, read-only).

# Part II. The proof: verbatim excerpts of the run's write-up

*This part copies, verbatim, the sections of the run's manuscript `solution/solution.md` (10,766 lines, about 2.1 MB) on which Theorems A and B of Part I depend. It was built by a script from the run's file, and a second script checks it line by line (Part I, §I.6).*

- *II.1 (lines 45–241): Theorem B, the non-LCF horizons (J1)–(J7), with its proof, the non-LCF test, the isometry group and the quotients.*
- *II.2 (lines 1162–1166 and 1234–1238): the definitions of equations (1) and (3), which the later excerpts use in every dimension. Both come from the run's three-dimensional section; the rest of that section is omitted.*
- *II.3 (lines 1789–1796): the topology of the closed LCF branch (only S^n and RP^n).*
- *II.4 (lines 5462–5474): the sign obstruction (B5), used in the proof of (H22).*
- *II.5 (lines 5718–6069): the rotational cap equations, the discreteness of matches, the small-pole analysis (D8)–(D13) and the classification for n = 3, (D14)–(D17).*
- *II.6 (lines 8481–8888): the higher-dimensional LCF branch (H1)–(H27) and the dimension threshold theorem.*

*Editorial changes are only these: a source line `*[solution.md, lines a–b]*` before each excerpt; a marker for each omitted range; the section headings II.1–II.6; and the tag " [not included]" after each of nine references to material that is neither in this document nor in `verify/`. Section titles, theorem statements and equation numbers are the run's own. The run's mathematics is copied as written, so `\( \)` and `$ $` both occur.*

*Links to programs (`…_certificate.py`, `check_….py`, `….cpp`, `….hpp`) name files of the run's `solution/` directory. Those without the tag are byte-identical copies in `verify/solution/`. Where the run says "independent", it means a second implementation by the same agent.*

*Some statements inside the included excerpts are not claimed here (Part I, §I.5). In particular: in II.1, the two sentences of the theorem at line 47 about curvature-operator certificates and the space forms in (Q1); in II.3, the remark on effective isometric T^{n−1} actions; in II.5, the "Local result", the "Angular deformation obstruction", the certified background near q ≈ 0.0555 (its certificate is not included) and the kernel statement in the last paragraph. They are kept because the sections are contiguous and the claimed proofs use their equations, for example (D3)–(D5) and (D8).*

*[Omitted from this document: solution.md lines 1–44, the run's title and headline (lines 1–3), and summaries of side results (lines 4–44). The headline states the LCF classification without saying that it is computer-assisted; the claimed statements, with their status, are in Part I, §I.1.]*

## II.1 Non-LCF horizons on spheres, projective spaces and lens spaces (Theorem B)

*[solution.md, lines 45–241]*

## Non-LCF horizons on every sphere from dimension four onward

**Theorem.** Every standard sphere \(S^n,\ n\ge4\), carries infinitely many conformally inequivalent smooth nonconstant static horizons with \(\lambda>0\) whose base metrics fail local conformal flatness. The same holds on every \(\mathbb{RP}^n,\ n\ge4\), and every linear lens space of odd dimension \(n\ge5\), with any free cyclic weights. For each $4\le n\le15$ a finite certificate gives a member of the three-factor ansatz with curvature operator greater than $\lambda/(n+2)$ everywhere. In this range the bound holds on every linear lens space and every space form in (Q1) [not included].

More precisely fix \(2\le d\le6,\ k\ge1,\ l=d+2,\ v=l-1,\ D=k+l,\ n=k+d+1\). There are smooth Einstein metrics of constant \(\lambda=D\) of the form
\[
 dt^2+A(t)^2\gamma_{S^k}+b(t)^2\gamma_{S^d}+c(t)^2\gamma_{S^2}
                 \quad\text{on } S^{k+d+1}\times S^2 .               \tag{J1}
\]
The \(S^d\) collapses at one end, the \(S^k\) at the other. The physical potential is the everywhere positive \(c\). At the first singular orbit \(A(0)\to1,\ p_j=c(0)\downarrow0\), and the sequence may be chosen with
\[
 \frac{p_{j+1}}{p_j}\ \longrightarrow\
  \exp\!\left(-\frac{2\pi}{\sqrt{(d+1)(7-d)}}\right).               \tag{J2}
\]
Only the \(S^d,S^2\) radii are small at this end. Away from it the limit has \(A=\cos t,\ b=\sqrt{(d-1)/v}\sin t,\ c=\sin t/\sqrt v\) on \(0<t\le\pi/2\). Its singular set is an \(S^k\). The dimension controlling the oscillation is \(l=d+2\), independent of \(k\). Siffert's construction shrinks all three principal radii together and treats \(S^5\times S^2,S^5\times S^3,S^5\times S^4,S^7\times S^2\). Here one radius has a positive limit, and the closing argument uses the rigidity of a round sphere in the directions which preserve the ratio of the other two radii. [Siffert, Theorem A and §1.2](https://arxiv.org/abs/2610.00066)

**Regular endpoints.** In proper distance the principal log velocities \(H_i=z_i'/z_i\) of unit sphere factors of dimensions \(d_i\) obey
\[
 H_i'=(d_i-1)/z_i^2-\lambda-H H_i,\qquad H=\sum d_i H_i.
\]
A single factor of dimension \(e\ge1\) collapses smoothly with radius derivative one. Arbitrary positive values \(P_j\) of the other radii initialize a unique even/odd analytic cap, analytically in these data. For details, index the collapsing factor by zero and set \(z_0=t e^{f_0},\ z_j=P_j e^{f_j},\ V_i=t f_i'\). Writing \(\delta_i=1\) for \(i=0\) and zero otherwise gives
\[
 t f_i'=V_i,\qquad
 t V_i'=(\delta_i+V_i)(1-e-\textstyle\sum d_j V_j)
   +\delta_i(e-1)e^{-2f_0}
   +t^2[(1-\delta_i)C_i e^{-2f_i}-\lambda],
\]
with \(C_j=(d_j-1)/P_j^2\) and \(C_0=0\). The indicial matrix \(L_0\) on \((f_i,V_i)\) at zero has collapsing-block eigenvalues \(-1,-2(e-1)\) and noncollapsing-block eigenvalues \(0,1-e\). The only off-block linear terms enter the collapsing row from the other velocities. Consequently \(\|\sigma^{-L_0}\|\le C(1+|\log\sigma|^m)\) for \(0<\sigma\le1\) and some integer \(m\). In the norm \(\sup|\mathbf f(t)|/|t|^2\) on even analytic vectors \(\mathbf f=(f_i,V_i)\), solve the equation by integrating its nonlinear plus \(t^2\) forcing against \(\sigma^{-L_0}d\sigma/\sigma\) at \(\sigma t\). The \(t^2\) source is bounded in that norm by \(\int_0^1\sigma(1+|\log\sigma|^m)d\sigma\) times a uniform coefficient. The nonlinear remainder after subtraction of \(L_0\) is quadratic in \(\mathbf f\) or \(t^2O(\mathbf f)\), hence has arbitrarily small Lipschitz constant on a sufficiently short time disk in a fixed large ball. This contraction proves the assertion also when a curvature parameter \(C_j\) or \(\lambda\) is zero. The normal Einstein equation follows from contracted Bianchi. Its defect \(E=\operatorname{Ric}_{tt}-\lambda\) satisfies \(E'+2HE=0\) once the tangential equations hold. Smoothness bounds \(E\) at the pole, where \(\exp(2\int H)\) is proportional to \(t^{2e}(1+O(t^2))\), so \(E=0\). The argument covers the collapsing circle \(e=1\).

**A section for matching.** Put \(\eta=d/l,\ \zeta=2/l,\ w=\log[(b/\sqrt{d-1})/c]\) and set \(r=\sqrt v\,(b/\sqrt{d-1})^\eta c^\zeta\). Thus
\[
 b=\sqrt{(d-1)/v}\,r e^{\zeta w},\qquad c=r e^{-\eta w}/\sqrt v .
\]
Use \(s=\log r\) when \(r_t>0\) in the orientation from the \(b=0\) end. Write \(a=\log A,\ V=a_s,\ Y=w_s,\ X=(w,Y)\),
\[
 P=\eta e^{-2\zeta w}+\zeta e^{2\eta w},\qquad
 U=e^{-2\zeta w}-e^{2\eta w}.
\]
The Hamiltonian constraint and the tangential equations give the following regular four-dimensional flow whenever its displayed ratios are defined:
\[
 \begin{split}
 F=r_t^2&=
 \frac{lv P+r^2[k(k-1)e^{-2a}-(D-1)\lambda]}
      {lv+2kl V+k(k-1)V^2-l\eta\zeta Y^2},\\
 a_s&=V,\quad w_s=Y,\\
 V_s&=[r^2((k-1)e^{-2a}-\lambda)-(vP-\lambda r^2)V]/F,\\
 Y_s&=[vU-(vP-\lambda r^2)Y]/F .                                   \tag{J3}
 \end{split}
\]
Indeed \(h=r_t/r\) gives the three log velocities \(hV,h(1+\zeta Y),h(1-\eta Y)\). Their weighted last-two average satisfies \(h_t=vP/r^2-\lambda-Hh\). These identities give (J3) by subtracting the two sphere equations and by differentiating the ratio \(H_A/h\). The singular reference solution is exactly \(r=\sin t,\ A=\cos t,\ X=0\). It is smooth at the \(A=0\) orbit. Fix a small \(r_0>0\) on its increasing-\(r\) arc where \(F>0\). Four data \((a,V,X)\) there determine all radii and all proper derivatives via (J3), with \(r_t=+\sqrt F\). For a trajectory integrated from the opposite end, take the increasing-\(r\) orientation on this section. The signs of both proper derivatives in each ratio defining \(Y,V\) reverse together.

**The smooth cap approaching the singular \(S^k\).** At the \(b=0\) pole set \(A(0)=A_*,\ c(0)=p\); allow \(A_*\) in a small compact neighborhood of one and take \(p\downarrow0\). We prove, at \(r_0\), the uniform limits
\[
 \begin{split}
 (a,V)_{\rm in}&=Z_0(A_*)+o(1),\\
 X_{\rm in}&=p^h P_0(A_*)\,R(-\sigma\log p)\,B+o(p^h),\qquad
 h=v/2,\quad \sigma=\sqrt{2v-h^2}.                                 \tag{J4}
 \end{split}
\]
Here \(Z_0\) is the diagonal \(X=0\) cap collapsing a formal round \(S^l\) at \(r=0\) with spectator radius \(A_*\). The matrix \(P_0(A_*)\) is continuous and invertible, \(B\ne0\), and \(R(\theta)\) is rotation through angle \(\theta\) in a fixed real linear basis. The constants may depend on \(d,k,r_0\).

First use lengths in units $p$ at the smooth pole. For $A/A_*$ the curvature coefficient in the scaled tangential equation is $p^2(k-1)/A_*^2$, the scaled Einstein constant is $p^2\lambda$, and the noncollapsing $S^2$ radius in these units is one. The endpoint contraction and ordinary ODE continuation give smooth convergence on compact scaled intervals, uniformly in $A_*$, with errors $O_T(p^2)$ on each fixed transverse scaled section. In the limit $A/A_*=1$ and the other two radii form the regular Ricci-flat $(d,2)$ cap.

Here its global continuation and limiting shape follow directly from (J3). Initially $r_t>0$ since $r$ is a constant times $t^\eta(1+O(t^2))$ in scaled distance. Set $q=\eta\zeta$. On this limiting cap $F=P/(1-qY^2/v)$ and
\[
 w_s=Y,\qquad Y_s=(v-qY^2)(U/P-Y),\qquad
          (\log F)_s=-2qY^2 .
\]
Indeed $P_w=-2qU$. Near the pole $Y\to1/\eta$ and $q/\eta^2=2/d<v$. The positive convex function $P$ has minimum one at zero and grows at both infinities. The sublevels of $\log F$ on $|Y|<\sqrt{v/q}$ are compact. Thus the flow continues for all later $s=\log(r/p)$, with $1\le F\le F(s_1)$ from any fixed finite entrance $s_1$ onward. Proper distance also goes to infinity since $dt/dr=F^{-1/2}$. The energy identity makes $Y^2$ integrable at infinity. Any limit of translates solves the same equations and has $Y=0$ throughout, which forces $U=0$, hence $w=0$. Therefore $X_*(T)\to0$ as $T=\log(r/p)\to\infty$. Every fixed $T$ is attained transversely, uniformly also for the perturbed caps when $p$ is sufficiently small.

With \(\lambda=0,\ V=0\) and zero spectator curvature, (J3) linearizes at \(X=0\) to
\[
             X_s=LX,\qquad L=\begin{pmatrix}0&1\\-2v&-v\end{pmatrix}.
\]
The nonlinear remainder is \(O(|X|^2)\). In a constant linear basis \(e^{Ls}=e^{-hs}R(\sigma s)\). The nonconstant cap never has \(X=0\) by ODE uniqueness. Its adapted norm \(R_*=|X_*|\) in this basis satisfies \((\log R_*)'=-h+O(R_*)\). First this gives exponential decay and then \(e^{hT}R_*(T)\to c>0\). Integrating the equation for \(e^{-L T}X_*\) gives a vector limit \(B\ne0\), since the transformed quadratic error is integrable. The limit and norm here depend only on \(d\).

For detail on transporting this oscillation across the long interval, start at \(s_*=\log p+T\), with \(T\) large but fixed. There \(X=X_*(T)+O_T(p^2),\ a=\log A_*+O_T(p^2),\ V=O_T(p^2)\). As long as \(r_0,|X|,|V|\) are small and \(A\) is in a fixed compact positive interval, \(F\) is positive and near one. The \(V\) equation has damping \((vP-\lambda r^2)/F\ge v/2\) and \(O(r^2)\) forcing. Hence
\[
 |V(s)|\le C r^2+O_T(p^2)e^{-(v/2)(s-s_*)},\qquad
 |a(s)-\log A_*|\le C r^2+O_T(p^2).
\]
The relative equation has the form \(X_s=(L+E)X\), with \(|E|\le C(r^2+|V|+|X|)\) by (J3) and invariance of \(X=0\). Variation of constants gives
\[
             |X(s)|\le C e^{-h(s-s_*)}|X(s_*)| .
\]
Indeed, in the adapted norm, bootstrap twice the constant linear bound. The integral of \(\|E\|\) is \(O(r_0^2+|X(s_*)|+O_T(p^2))\) under the bootstrap, so the multiplicative Gronwall factor is strictly below two by the ordered choices of \(r_0,T,p\). These estimates also keep \(F\) bounded away from zero and close the other continuation assumptions up to \(r_0\).

On every fixed interior \(r\)-interval, any subsequential limit now has \(X=0\), \(a-\log A_*=O(r^2),\ V=O(r^2)\) at its incoming end (allowing convergence of \(A_*\)). It is the indicated smooth diagonal cap. For a direct uniqueness check at this singular end, the second diagonal equation reads \(V_s=-vV+O(r^2)+O(V^2)\), where the derivative of the nonconstant part in \((a,V)\) is \(O(r^2+|V|)\) except for the displayed \(-vV\). For two bounded candidate solutions the damped integral for \(\Delta V\) therefore gives \(|\Delta V(s)|\le Cr^2\sup_{u\le s}(|\Delta a|+|\Delta V|)\); integrate \(a_s=V\) with identical incoming limit to bound \(\Delta a\) by the same expression. This gives equality near zero and hence everywhere. The smooth round-orbit cap built by the regular endpoint equations supplies existence. This proves the diagonal convergence in (J4).

Let \(L_*(s;A_*)\) be the exact relative linearization on that diagonal cap. It differs from \(L\) by \(O(r^2)\). Its transfer \(\Phi(s_0,s_*) e^{L s_*}\), \(s_0=\log r_0\), has a continuous invertible limit \(P_0(A_*)\) as \(s_*\to-\infty\). Indeed conjugation by \(e^{Ls}\) has uniformly bounded condition number and the perturbation is integrable. The conjugated evolution and its inverse converge by the integral equation. For the exact smooth cap, the coefficient difference from \(L_*\) has integral at most \(C|X(s_*)|+o_{p\to0;T}(1)\): use the exponential bound for \(|X|\), and use diagonal convergence on fixed bands for the other terms. For their lower tails, the terms are bounded by \(Cr^2+O_T(p^2)e^{-(v/2)(s-s_*)}\), since dependence on \(a\) in (J3) comes with \(r^2\). Thus the normalized transfer changes by \(O(|X(s_*)|)+o_{p\to0;T}(1)\). Multiply it by
\[
 p^{-h}e^{-L s_*}X(s_*)=
 R(-\sigma\log p)\,e^{-L T}[X_*(T)+O_T(p^2)] .
\]
The last factor stays bounded in the successive limits and tends to \(B\). Let \(p\downarrow0\) and then \(T\to\infty\). This proves (J4), uniformly by compactness in \(A_*\).

**The other cap and the two diagonal directions.** At the \(A=0\) end prescribe \(r=s_o>0,\ w=\delta\), near \(s_o=1,\delta=0\). The analytic cap reaches \(r_0\) transversely near the reference solution. Its data have
\[
 (a,V)_{\rm out}=Z_1(s_o)+O(|\delta|),\qquad
 X_{\rm out}=\delta\, e(s_o)+O(\delta^2).
\]
The vector \(e(1)\ne0\). The linearized relative equation is a homogeneous scalar second-order equation in the interior since \(X=0\) is invariant for all diagonal parameters. Zero relative Cauchy data at the section would imply zero relative variation throughout the open cap, contradicting the prescribed unit variation of \(w\) at its regular endpoint.

The map \((A_*,s_o)\mapsto Z_0(A_*)-Z_1(s_o)\) has an invertible derivative at \((1,1)\). On the invariant set \(X=0\) the orbit equations are exactly those for the two *unit round* factors \(S^k,S^l\) of radii \(A,r\). The normalized reference solution of these equations is the smooth unit round \(S^{D+1}\). A kernel vector of the indicated derivative gives two linearized diagonal cap variations with equal Cauchy data at \(r_0\). On an overlap use \(r\) as coordinate, so equality of the two data implies equality of all metric variations there by (J3) and uniqueness. The gauges at the original smooth endpoints are proper-distance gauges; patch by a radial coordinate adjustment supported away from the endpoints. This gives a smooth fixed-\(\lambda\) infinitesimal Einstein variation on the round sphere, invariant under \(O(k+1)\times O(l+1)\).

For completeness, any such round-sphere variation is a Lie derivative. Subtract a Lie derivative to impose divergence-free gauge by solving \(\operatorname{div}\operatorname{div}^*\), an elliptic operator whose kernel consists of Killing fields and whose range contains the divergence in question by orthogonality. Linearized scalar curvature then gives \(-\Delta\operatorname{tr}h=D\operatorname{tr}h\); the first positive scalar eigenvalue on the unit \(S^{D+1}\) is \(D+1\). Thus \(\operatorname{tr}h=0\). The fixed-constant linearized Einstein equation on transverse-traceless tensors is \(\nabla^*\nabla h-2\mathring R h=0\). On the unit sphere \(\mathring R h=(\operatorname{tr}h)g-h=-h\), so integration gives \(h=0\) in that gauge. Average a generator of the original Lie derivative over the displayed orthogonal groups. The invariant generator is radial on the principal part and vanishes on the singular orbits by their isotropy, also for \(k=1\) since the full orthogonal group acts. Consequently its Lie derivative does not vary either induced singular orbit radius. Those radius variations are exactly \(\Delta A_*\) and \(\Delta s_o\), and both vanish. This proves the claimed invertibility.

For an independent check at the collapsing-circle endpoint, when \(k=1\) the exact diagonal cap has \(r_t^2=1-r^2+B r^{1-l}=F,\ A=C\sqrt F\). At the \(r=0\) end \(B=0,C=A_*\). Smoothness at the other end \(r=s_o\) gives \(B=(s_o^2-1)s_o^{l-1}\) and \(C=2s_o/[(l+1)s_o^2-(l-1)]\) near \(s_o=1\). Differentiating at the reference gives the determinant of the two columns of \(Z_0-Z_1\) as \(r^{1-l}[(l-1)-(l+1)r^2]/(1-r^2)^2\). This also identifies a section away from the small-\(r\) regime where these coordinates lose rank. Independent proper-distance integrations from the two poles, halving the integration step and the endpoint perturbation, give determinants \(34.2932158\) and \(15.3397639\) at \(r=0.45,0.58\) for \((k,l)=(1,4)\). The corresponding values are \(27.4856398,9.04542085\) for \((2,5)\), and \(76.8839246,13.5432683\) for \((4,8)\). The numerical control at \(k=1,l=4,r=\sqrt{3/5}\) has determinant within \(2\times10^{-6}\) of zero. [Two-pole calculations and exact formula](check_diagonal_caps.py)

**Exact matching.** Put \(p=\exp[-(j\pi+\theta)/\sigma],\ \delta=p^h t_1\), and subtract the cap data at the section. Divide the two relative components of the difference by \(p^h\). For each parity of \(j\) the resulting continuous four-dimensional map converges uniformly, on compact parameter boxes near a zero, to
\[
 \left(Z_0(A_*)-Z_1(s_o),\
       (-1)^j P_0(A_*) R(\theta)B-t_1 e(s_o)\right).                 \tag{J5}
\]
For \(A_*=s_o=1\) the ellipse \(P_0(1)R(\theta)B\) meets the line through \(e(1)\) transversely at a nonzero vector. Pick one such \(\theta_0\) for both parities, reversing \(t_1\) between them. The limit has local Brouwer degree \(+1\) or \(-1\) there. In detail, the diagonal coordinates give an invertible local map in their two parameters, and at its zero the two relative derivatives in \(\theta,t_1\) are independent. If desired, homotope \(P_0(A_*),e(s_o)\) to their values at \(1\) in a small product neighborhood: zeros require \(A_*=s_o=1\) from the first block, so none crosses the boundary. The degree is the product of the two nonsingular local degrees. Uniform convergence preserves this degree on a fixed small closed neighborhood with no boundary zero. It supplies a zero for every sufficiently large \(j\), with the four parameters tending to those of the unique limiting zero for that parity. This proves (J2).

**Exhaustion near this singular model.** In a fixed sufficiently small neighborhood of the endpoint data $(A_*,s_o,\delta)=(1,1,0)$, for all sufficiently small $p$ the matches just constructed are the complete list. There is one transverse root per phase interval of length $\pi$, after fixing its origin as below. The assertion refers to (J1) with these two specified collapsing factors. There is no ambiguity from a repeated section crossing in a closed metric. In proper distance the full mean curvature satisfies $H_t=-\lambda-\sum d_i H_i^2<0$. The reference crosses $H=0$ where $\tan^2t=l/k$, after its increasing-$r$ crossing of the chosen small $r_0$. Both shots continue to this transverse central section by regular proper-distance dependence. Any closed metric joining these endpoint neighborhoods has just one $H=0$ orbit. Following it back to the preceding $r_0$ orbit matches the two section data used here. Here are the parameter estimates needed for uniqueness.

Use parameters $b_0=\log A_*$ and $\ell_p=\log p$. Derivatives taken on a fixed $s$-section will be denoted by subscripts. The initial scaled data at $s_*=\ell_p+T$ are analytic in $p^2,b_0$ by the endpoint contraction and the transversality of the scaled section. At fixed $s=s_*$, varying $\ell_p$ therefore gives
\[
 (a_{\ell_p},V_{\ell_p})=O_T(p^2),\qquad
 X_{\ell_p}=-f_*(X_*(T))+O_T(p^2),
\]
where $f_*$ is the autonomous inner relative vector field. The minus sign subtracts the motion of the entrance section. For the other variation the incoming data are $(a_{b_0},V_{b_0},X_{b_0})=(1,0,0)+O_T(p^2)$.

To check uniform transport, write $V_s=G$, $X_s=f$. Near the incoming diagonal (J3) gives
\[
 \begin{gathered}
 G_a=O(r^2),\quad G_V=-v+O(r^2+|V|+|X|^2),\quad
 G_X=O((r^2+|V|)|X|),\\
 f_X=L+O(r^2+|V|+|X|),\quad f_a=O(r^2|X|),\quad f_V=O(|X|).
 \end{gathered}
\]
In the diagonal bounds $P_w(0)=0$ and $F$ has zero first variation in $X$ at $X=0$. For either variation $(u_a,u_V,u_X)$ let
\[
 I=\int_{s_*}^{s_0}(|u_V|+r^2|u_a|)ds,\qquad
 K=\sup_{s_*\le s\le s_0}e^{h(s-s_*)}|u_X(s)|,\qquad R_*=|X(s_*)|.
\]
The same integrating factor as in (J4) and variation of constants give $K\le C(|u_{X*}|+R_*I)$. Integrating the $u_V$ equation with damping at least $v/2$ and using $u_a'=u_V$ gives, for fixed $T$,
\[
 I\le C(|u_{V*}|+r_0^2|u_{a*}|)+Cr_0^2 I+o_{p\to0;T}(1)K .
\]
For the last term integrate $(r^2+|V|)R_* e^{-2h(s-s_*)}$. The earlier bound on $V$ applies. With $z=s-s_*$ fixed, $r=p e^{T+z}\to0$, and $r_0^2e^{-2hz}$ is an integrable dominator. The inequalities hold on every shorter interval as well. First shrinking $r_0$ and then $p$ bounds both quantities; for the $\ell_p$ variation $I=o_{p;T}(1)$. For that variation also $u_a,u_V=o(1)$ at $s_0$, by $u_a'=u_V$ and the damped equation. For the $b_0$ variation we have $u_V=O(r^2)+O_T(p^2)$, $u_a=1+O(r^2)+O_T(p^2)$ uniformly, using the damped estimate and the integrability of its entrance error before integrating in $s$. More explicitly the $O_T(p^2)$ part of $u_V$ is bounded by $O_T(p^2)(1+s-s_*)e^{-(v/2)(s-s_*)}$, enlarging the constant on a short entrance interval. On fixed interior bands the limit of $(u_a,u_V)$ solves the diagonal variational equation, with incoming data $(1,0)$. The same damped uniqueness argument used for $Z_0$ identifies it with $\partial_{b_0}Z_0$. These subsequence arguments are uniform on the compact spectator-parameter interval.

At $s_0$ the bound for $K$ yields $p^{-h}X_{b_0}=O(1)$ using any fixed admissible $T$. For the $\ell_p$ derivative use $f_X$ instead of the coefficient of $X$ in the transfer proof of (J4). Its $L^1$ difference from $L_*$ is again at most $CR_*+o_{p;T}(1)$. The extra forcing $f_a u_a+f_V u_V$, multiplied at the terminal section by $p^{-h}$, contributes at most $C e^{hT}R_*I=o_{p;T}(1)$. At the entrance $e^{-LT}[-f_*(X_*(T))]\to -LB$, by the quadratic remainder and the nonzero asymptotic coefficient. The same two ordered limits as in (J4) give, uniformly,
\[
 \partial_{\ell_p}(p^{-h}X_{\rm in})
    =P_0(A_*)R(-\sigma\ell_p)(-L-hI_2)B+o(1).                    \tag{J6}
\]
In the chosen rotation basis $L=-hI_2+\sigma J$ with $J$ the generator of rotations. Thus this is exactly the derivative of the leading oscillation in (J4).

On a small fixed box, $X_{\rm out}=\delta(e(s_o)+O(\delta))$ and $e(1)\ne0$ show that *any* match has $|\delta|\le C p^h$. Write $\delta=p^h t_1$, in a bounded interval for $t_1$. For all such $t_1$ and all small $p$ the first two matching equations solve uniquely for $b_0,s_o$ near $0,1$. Indeed their Jacobian in those variables tends uniformly to the nonsingular diagonal Jacobian above, after shrinking the box to compare with its value at the reference. Multiplication by that fixed inverse makes the implicit fixed-point map a uniform contraction on a sufficiently small ball. Its center residual tends uniformly to zero. The derivatives of $b_0,s_o$ in $\theta,t_1$ tend to zero, since the fixed-parameter $\ell_p$ derivative of the incoming diagonal data tends to zero and the opposite-end dependence enters through $p^h t_1$. The two reduced relative equations now converge in $C^1(\theta,t_1)$ to the last two components of (J5) at $A_*=s_o=1$. For the chain rule use (J6), the bounded $p^{-h}X_{b_0}$ and the regular outgoing Taylor expansion. In each parity take $|\theta-\theta_0|\le\pi/2$. Its sole limiting zero is interior and nonsingular. Compactness excludes zeros away from it. On a small convex ball the reduced Jacobian, after preconditioning by its limit at the zero, is uniformly close to the identity. This gives at most one root there and guarantees transversality. Together with the degree argument this proves exhaustion and uniqueness throughout the stated endpoint neighborhood.

**The phase and the opposite-end observable.** Define the nonzero complex cap coefficient $B_d$ by
\[
 B_d=\lim_{T\to\infty}\frac12 e^{(h-i\sigma)T}
   \left(w_*(T)+\frac{Y_*(T)+h w_*(T)}{i\sigma}\right).
\]
This is (J4)'s real vector in complex coordinates, with lengths based on a unit physical fiber at the incoming pole. Put $\alpha=(-h+i\sigma)/2$ and
\[
 C_{kd}=\frac{\Gamma((k+1)/2)\Gamma(-i\sigma)}
                 {\Gamma(\bar\alpha)\Gamma(\bar\alpha+D/2)} .
\]
With an integer choice of phase origin the complete family near this model satisfies
\[
 -\sigma\log p_j=j\pi+\arg C_{kd}-\arg B_d+o(1),\qquad
 \delta_j/p_j^h=(-1)^j |B_d/C_{kd}|+o(1).                         \tag{J7}
\]
Indeed a unit outgoing relative variation solves
\[
 w_{tt}+(l\cot t-k\tan t)w_t+2v\csc^2t\,w=0,
       \qquad w(\pi/2)=1,
\]
with the regular even solution at that end. At $x=\sin^2t$ this solution is
\[
 w=x^\alpha\,{}_2F_1(\alpha,\alpha+D/2;(k+1)/2;1-x).
\]
Substitution yields the hypergeometric equation with parameters $a=\alpha,b=\alpha+D/2,c=1+i\sigma$ at $x=0$. The connection coefficient of $x^\alpha$ is $C_{kd}$ and the conjugate mode has conjugate coefficient. No gamma argument is a pole. Thus in $r=\sin t$ the two coefficients at the incoming end are $C_{kd},\overline{C_{kd}}$ for the powers $r^{-h\pm i\sigma}$. The same invertible linear transfer used in (J4) takes the incoming coefficient $B_d p^{-i\sigma}$ and the normalized outgoing coefficient $(\delta/p^h)C_{kd}$ to the same section, up to $o(1)$. Their equality gives (J7), including the sign. Formula (J7) controls an observable at the smooth opposite end as well as the pole spacings. [NIST DLMF, equations 15.10.11–13 and 15.10.17](https://dlmf.nist.gov/15.10#E17)

At a zero the reconstructed proper derivatives agree in the common orientation. Ordinary ODE uniqueness joins both caps into a smooth Einstein metric. The global product with the unchanged \(S^2\) factor gives exactly (J1), and the horizontal Einstein equation gives \(c(\operatorname{Ric}_g-\lambda g)=2\nabla^2c\) on the base. The two disk bundles of the base give the standard join presentation \(S^k*S^d\), with the identity angular gluing. Equivalently use the standard split \(\mathbb R^{k+1}\oplus\mathbb R^{d+1}\) on its unit sphere. Thus the smooth structure is standard. The oscillation ratios \(\max c/\min c\) are unbounded since \(p_j\to0\) and \(c\) at the opposite end tends to \(1/\sqrt v>0\). An infinite subsequence is therefore pairwise inequivalent even allowing both scale freedoms.

For any prescribed positive Einstein constant rescale the base and total metric by the same constant and rescale $c$ by its square root. In the same normalization the Lorentzian metric
\[
       g+c^2(2\,dv\,d\rho+\rho^2dv^2)
\]
is Einstein: the two-dimensional factor has Ricci tensor equal to its metric, also obtained directly from its two-coordinate Christoffel symbols. The Killing field $\partial_v$ generates a degenerate horizon at $\rho=0$ since $d|\partial_v|^2$ vanishes there. Its dual is $c^2(d\rho+\rho^2dv)$ and satisfies the Frobenius equation. In the defining coordinate $R=c^2\rho$ the horizon one-form is $-2\,d\log c$. This exhibits the required vacuum near-horizon spacetime as well as its intrinsic data, with $\Lambda=n\lambda/2$. [Symbolic Einstein, radius and curvature checks](check_sphere_construction.py)

At a fixed interior section take four base unit vectors in the proper radial direction, one $S^k$ direction, and two distinct $S^d$ directions, denoted $0,i,j,j'$. The sectional curvature combination
\[
  W_4=K_{0i}+K_{jj'}-K_{0j}-K_{ij'}
\]
vanishes for any conformally flat metric by the Schouten decomposition. On the limiting base all four curvatures are one except $K_{jj'}=1+2/[(d-1)\sin^2t]$. The regular-region convergence, including two proper derivatives, therefore gives $W_4>0$ in all sufficiently late members. This argument includes $k=1$. For convergence of the distance origin, the portion up to $s_*$ has length $O_T(p)$ and afterward $dt/dr=1/\sqrt F$ is uniformly bounded up to $r_0$. Away from the first orbit one may also use smooth dependence of the cap shot from the second orbit.

The end values $c(0)=p_j$ and $c(L_j)\to1/\sqrt v$ prove nonconstancy. Each isometry of the normalized base preserves $c$. In fact the trace of the horizontal equation makes a second positive potential $u$ with the same constant satisfy $\operatorname{div}(c^2\nabla(u/c))=0$. Integration gives $u/c$ constant, and an isometry preserves the maximum. The analytic nonconstant radial potential has as connected level components precisely the individual orbits, also at critical values. The distance between two such orbits is the distance between their interval coordinates. An isometry therefore acts isometrically on the quotient interval and fixes its ends, since their potential values differ. Orthogonality to the orbits forces the resulting slice isometry to be independent of $t$. Near the first end the two factors have distinguishable intrinsic Ricci eigenvalues $(k-1)/A^2$ and $(d-1)/b^2$. Thus the full base isometry group is $O(k+1)\times O(d+1)$. An equivalence between two different late normalized members must take the small-potential end to the small-potential end, so the distinct $p_j$ distinguish them. The chosen fixed values $\lambda=D,\mu=1$ remove both scale freedoms.

All free quotients of each such member are consequently described by finite subgroups of this orthogonal product for which no nonidentity element has eigenvalue one in either block. Indeed a fixed point on the unit sphere of the direct sum exists exactly when there is a fixed vector in at least one block. Local nonflatness of the Weyl tensor and nonconstancy descend. Taking $d=2$, $k=n-3$ covers every $S^n$, $n\ge4$, and the antipodal element gives every $\mathbb{RP}^n$ in these dimensions. In odd dimension $n\ge5$ take $d=3$, $k=n-4$. Every linear lens-space action preserves the real four-plane of two complex weight spaces and its real $(n-3)$-dimensional complement. This proves the lens-space assertion for all free weights.


*[Omitted from this document: solution.md lines 242–1161, three-dimensional obstructions, the seven-dimensional space-form corollary and further side results (not claimed; Part I, §I.5).]*

## II.2 Equations (1) and (3), used in the excerpts below

*[solution.md, lines 1162–1166]*

Let \(M^3\) be smooth, compact, connected and without boundary. Let \(u>0\) be smooth, let \(\lambda>0\), and suppose
\[
  \operatorname{Ric}=\lambda g+\frac{m}{u}\nabla^2u. \tag{1}
\]
The horizon problem has \(m=2\). The level and alignment arguments apply to real \(m>1\). We use \(\Delta=\operatorname{tr}\nabla^2\). All classifications are for connected components. A general compact cross-section is a finite disjoint union of them with the same \(\lambda\). On a component with constant \(u\), equation (1) is exactly \(\operatorname{Ric}=\lambda g\). Such an LCF component has constant sectional curvature \(\lambda/(n-1)\) by the curvature decomposition. On a nonconstant component the physical horizon field is \(X=-2\nabla\log u\).

*[Omitted from this document: solution.md lines 1167–1233, three-dimensional results (not claimed).]*

*[solution.md, lines 1234–1238]*

Two facts from He–Petersen–Wylie apply to (1). The function
\[
     \mu=u\Delta u+(m-1)|\nabla u|^2+\lambda u^2             \tag{3}
\]
is constant, and \(g,u\) are real analytic in harmonic coordinates since \(u>0\). Thus vanishing on an open set of the tensor in (2) [not included] implies its vanishing throughout the connected manifold. If \(u\) is constant, (1) gives constant sectional curvature \(\lambda/2\). Assume from now on that \(u\) is nonconstant. Its regular set is dense. [He–Petersen–Wylie, Propositions 2.1 and 2.8](https://arxiv.org/abs/1010.5488)

*[Omitted from this document: solution.md lines 1239–1788, three-dimensional results (not claimed).]*

## II.3 Topology of the closed LCF branch

*[solution.md, lines 1789–1796]*

### Topology with Ricci alignment

For a nonconstant aligned solution in dimension three the only possible underlying manifolds are \(S^3\) and \(\mathbb{RP}^3\). Here are the quotient details. The fundamental group is finite for \(\lambda>0\), so the universal cover is compact. The global warped form of He–Petersen–Wylie has round two-sphere orbits between two poles on this simply connected cover. Indeed both ends must close, a circle base is impossible on the simply connected cover, and smoothness at a collapsing end identifies the angular metric with the unit round tangent sphere after constant rescaling. Thus write \(g=dt^2+a(t)^2g_{S^2}\), \(u=u(t)\), \(0\le t\le T\). Smooth radiality makes both poles critical. The interior critical sets are two-spheres, and a nonconstant analytic radial function has isolated critical radii, including no accumulation at a pole. Thus the poles are the only isolated critical points. Deck transformations preserve \(u\), hence permute the poles. None but the identity can fix a pole. The deck group therefore embeds in the permutations of the two poles. [Bahuaud et al., Theorem 1.2 and Remark (2)](https://arxiv.org/abs/2208.02962) · [He–Petersen–Wylie, Theorem 1.5, Remark 1.6 and its proof in §7](https://arxiv.org/abs/1010.5488)

If the deck group is nontrivial, its involution interchanges the poles. Distance from a pole gives \(t\), and its radial geodesics are meridians. Thus the involution takes \((t,\omega)\) to \((T-t,A\omega)\) with \(A\) independent of \(t\). On the middle round sphere \(A\in O(3)\), \(A^2=I\), and freeness excludes eigenvalue \(+1\). Hence \(A=-I\), and both \(a,u\) are symmetric about the middle. This is the standard antipodal involution in polar coordinates on \(S^3\), proving the quotient assertion. Conversely, the midpoint-symmetric Böhm product metrics with \(p=q=2\) give such nonconstant potentials on \(\mathbb{RP}^3\). In the metric \(dt^2+a^2g_{S^2}+b^2g_{S^2}\) of the non-product members, \(u=b>0\), and both \(a,b\) are midpoint-symmetric. Consequently the antipodal map preserves the base metric and its potential. Smoothness and (1) descend through this free action. If \(b\) were constant the base would be Einstein and the total metric the homogeneous product. These quotients give infinitely many inequivalent horizons at fixed \(\lambda\). Indeed an equivalence lifts to the sphere. There the potentials agree up to a constant factor by the uniqueness argument above. Both have \(\mu=1\) from the unit two-sphere fiber, so this factor is one. The corresponding five-dimensional product metrics would then be isometric, whereas the Böhm sequence consists of inequivalent normalized Einstein metrics. [Gibbons, Hartnoll and Pope, §3.1, (41), and the discussion following (67)](https://arxiv.org/abs/hep-th/0208031)

The same quotient argument bounds the topology of the **LCF branch in every dimension \(n\ge3\)**. The complete simply connected HPW warped form has round \(S^{n-1}\) leaves between two poles on the compact cover. Those poles are exactly the isolated critical points of the nonconstant radial potential. An element interchanging them has the form \((t,\omega)\mapsto(T-t,A\omega)\) with \(A\in O(n)\), and the only free involution of this form has \(A=-I\). Hence a closed nonconstant LCF solution has the smooth topology \(S^n\) or \(\mathbb{RP}^n\). The projective quotient exists for a spherical profile exactly when its two radial functions are midpoint-symmetric. In higher dimensions this conclusion is conditional on LCF. Separately, every nonconstant compact solution in dimension \(n\ge3\) excludes an effective isometric \(T^{n-1}\) action. Its principal flat tori would be local regular levels since all isometries preserve \(u\) by the trace argument. The analytic continuation of \(p^4R_\Sigma\) and (16) [not included] exclude even one open flat regular patch. [He–Petersen–Wylie, Theorem 1.5 and its proof in §7](https://arxiv.org/abs/1010.5488)


*[Omitted from this document: solution.md lines 1797–5461, curvature tests and three-dimensional obstruction, recognition and observation results (not claimed).]*

## II.4 The sign obstruction (B5), used in (H22)

*[solution.md, lines 5462–5474]*

## A sign obstruction for conformal vector fields

In all dimensions \(n\ge3\) and for real \(m>1\), put \(\eta=(n-2)(m-1)/n\), \(E=\operatorname{Ric}-(R/n)g\), \(R_*=n(n-1)\lambda/(n+m-1)\). Contracted Bianchi and (1) give the weighted divergence
\[
 \operatorname{div}(u^\eta E)=
    -\frac{(n-2)(n+m-1)}{n^2}u^{\eta-1}(R-R_*)\,du .              \tag{B5}
\]
Indeed differentiating the trace of (1), taking its divergence and using \(\operatorname{div}\nabla^2u=d\Delta u+\operatorname{Ric}(\nabla u,\cdot)\) give \(u\,dR/2=-(m-1)\operatorname{Ric}(\nabla u,\cdot)+[(n-1)\lambda-R]du\). The derivative of the weight cancels the Ricci one-form in \(\operatorname{div}(u^\eta E)\). For every conformal Killing field \(Z\), integration of (B5) against \(Z\) gives
\[
                \int_M u^{\eta-1}(R-R_*)\,Zu\,dV_g=0 .
\]
The symmetric gradient of \(Z\) is pure trace. The factor \(R-R_*\) is nonnegative by the scalar curvature bound, and positive on a dense open set since \(R\ge n\lambda>R_*\) at a minimum of \(u\) and \(R\) is analytic. Thus \(Zu\) must vanish identically or take both signs. In particular on any closed two-pole rotational profile \(g=dt^2+a(t)^2\gamma,\ u=b(t)\), the conformal field \(Z=a\partial_t\) extends smoothly over both poles. Every nonconstant profile has both an increasing and a decreasing radial interval and at least one interior critical orbit. The sign change applies before imposing matching conditions on the two poles. [Scalar bound, He–Petersen–Wylie, Proposition 5.4](https://arxiv.org/abs/1010.5488) · [Divergence verification](check_cotton.py) [not included]


*[Omitted from this document: solution.md lines 5475–5717, a quantitative gap from a round solution (not claimed).]*

## II.5 Rotational solutions; the classification for n = 3 (Theorem A, n = 3)

*[solution.md, lines 5718–6069]*

## Rotational solutions and their deformations

Use normal distance \(t\) and the unit round angular metric \(\gamma_2\). With the fiber Ricci constant normalized to one, the total five-dimensional metric is
\[
 G=dt^2+a(t)^2\gamma_2+b(t)^2\gamma_2,\qquad u=b.
\]
Here the first sphere collapses smoothly at each pole, and \(b>0\). The base is the smooth three-sphere. A prime on a background profile in distance coordinates means an ordinary derivative in that distance.

**Local result.** Every smooth two-pole rotational solution is isolated among all smooth static solutions on the three-sphere modulo diffeomorphism, constant metric scaling and potential normalization. The separate interval certificate verifies transversality at one inhomogeneous parameter. The proof uses the following angular deformation obstruction.

**Angular deformation obstruction.** At every nonconstant compact rotational solution, every smooth nonradial infinitesimal solution of the static equations at fixed normalizations is pure coordinate change, mode by mode. The curvature estimate used for the comparison holds for all smooth two-pole profiles.

### The angular operator

On the three-dimensional base let \(h=u^4g\), \(\phi=\log u\). The conformal Ricci formula and the fiber first integral, in both directions, give
\[
 \operatorname{Ric}_h=6\,d\phi^2+U(\phi)h,\qquad
 \Delta_h\phi=F(\phi),\qquad
 U=3\lambda e^{-4\phi}-2e^{-6\phi},\qquad
 F=e^{-6\phi}-\lambda e^{-4\phi}.
\]
In this formula \(d\phi^2\) denotes the tensor square, and \(U_\phi=12F\). At the rotational background put \(d\tau=b^2dt\), \(R=b^2a\), \(k=R'/R\), with primes now denoting \(d/d\tau\). The background satisfies
\[
 h=d\tau^2+R^2\gamma_2,\quad \phi''+2k\phi'=F,\quad
 k'=-R^{-2}-6(\phi')^2 .
\]
The last equality is the normal minus angular Einstein equation.

Let \(Y\) be a round spherical harmonic, \(-\Delta_{\gamma_2}Y=LY\), \(L=\ell(\ell+1)\). In the scalar sector write the variations as
\[
 \delta h_{\tau\tau}=2A Y,\quad
 \delta h_{\tau i}=M\partial_iY,\quad
 \delta h_{ij}=2R^2[B Y\gamma_{2,ij}+E(\nabla^2Y)^0_{ij}],\qquad
 \delta\phi=\zeta Y ,
\]
where the amplitudes are functions of \(\tau\). For \(\ell\ge2\), subtract the Lie derivative along \(T Y\partial_\tau+J\nabla^{\gamma_2}Y\) with \(J=E\), \(T=M-R^2E'\). This sets the shift \(M\) and the trace-free angular coefficient \(E\) to zero. Use the same letters for the remaining amplitudes in this gauge. The trace-free angular Einstein equation gives \(A(\nabla^2Y)^0=0\), so \(A=0\). Indeed the intrinsic Ricci of a surface is pure trace, the shape endomorphism of these slices is pure trace to first order, the matter tensor has zero linearized tangential trace-free part, and the lapse term in the tangential Ricci is minus the surface Hessian of the lapse.

In this gauge the shape endomorphism varies by \(B' YI\). The mixed Einstein equation (contracted Codazzi), the angular Einstein equation and the scalar equation give
\[
 -B'=6\phi'\zeta,\qquad
 (L-2)B/R^2-B''-4kB'=U_\phi\zeta,\qquad
 \zeta''+2k\zeta'-L\zeta/R^2+2B'\phi'=F_\phi\zeta.                \tag{D1}
\]
For the middle equation use the variation \((L-2)BY/R^2\) of the intrinsic Gauss curvature. Substituting the first equation into the last and reverting to the original distance \(t\) gives
\[
 \mathcal L_\ell\zeta =
 -\frac{(a^2b^2\dot\zeta)^{\displaystyle\cdot}}{a^2b^2}
 +\left[\frac{L}{a^2}-\frac{6}{b^2}+12\frac{\dot b^2}{b^2}+4\lambda\right]\zeta=0,       \tag{D2}
\]
where dots denote \(d/dt\). The comparison function \(y=a^2b^{-3}\) is positive on the whole open interval. It satisfies
\[
     \frac{\mathcal L_\ell y}{y}
       =\frac{L-6}{a^2}+7\,\frac{1-\dot a^2}{a^2}
                 -\frac32\lambda\ \ge\ \frac{\lambda}{4}
                      \qquad(\ell\ge2).                         \tag{D3}
\]
For the identity, differentiate \(y\) using the two sphere equations in (D4). The difference between the resulting expression and the displayed right side before the inequality is exactly three times the Hamiltonian residual \(E\) displayed below (D4), hence zero.

Here the strict angular curvature bound \((1-\dot a^2)/a^2>\lambda/4\) holds on every such closed background. To see it, rotate a meridian of the collapsing round two-sphere, with polar angle \(\beta\). The circle radius on the total five-metric is \(v=a(t)\sin\beta\). The four-dimensional orbit metric \(G_4\) and \(v\) satisfy \(\nabla^2v=v(\operatorname{Ric}_{G_4}-\lambda G_4),\ \Delta v=-\lambda v\). Its compact orbit manifold is the disk times the noncollapsing two-sphere. The unit rotation weight gives \(v=0,\ |dv|=1\) at its entire boundary. In its interior let \(P=|dv|^2+\lambda v^2/4\). Then \(\operatorname{div}(v^{-1}\nabla P)=2v|\operatorname{Ric}_{G_4}-3\lambda G_4/4|^2\), obtained by differentiating \(P\) and using \(R_{G_4}=3\lambda\). The maximum principle with \(P=1\) at the boundary gives \(P\le1\). This weak bound already suffices for (D3). Strictness follows from (O11) [not included], or from the strong maximum principle and the boundary-topology argument there. At \(\beta=\pi/2\), \(P=\dot a^2+\lambda a^2/4\), as required. This use of the angular circle gives (D3) without any assumption about turning points or the ratio of the two radii.

For smooth ungauged data the transformed \(\zeta,\dot\zeta\) are bounded at both poles. For example, in conformal distance \(r\) from a pole, \(R=r+O(r^3)\), \(M=O(r)\), \(E=O(1)\), and the first two derivatives of \(E\) and first derivative of \(M\) are bounded. These estimates follow by projecting the smooth tensor in a radially parallel orthonormal polar frame onto a fixed angular harmonic. Thus \(T=O(r)\), \(T'=O(1)\), and the subtraction \(T\phi'\) has bounded first derivative. Integration of (D2) against \(a^2b^2\zeta\) gives
\[
 0=\int a^2 b^2\left[y^2\left|\frac{d}{dt}(\zeta/y)\right|^2+
            \frac{\mathcal L_\ell y}{y}\zeta^2\right]dt .
\]
For the ordinary energy flux \(a^2b^2\zeta\dot\zeta\) this follows from boundedness and linear collapse of \(a\). The extra comparison flux is \(a^2b^2(\dot y/y)\zeta^2=O(r)\) since \(y\) vanishes quadratically in distance \(r\) to either pole. Integrating on truncated intervals and passing to both endpoints therefore gives the displayed identity. Hence \(\zeta=0\), and (D1) gives \(B=0\) for \(L>2\).

In the scalar dipole \(L=2\) the trace-free angular Hessian vanishes. Choose \(T'=A\) and \(R^2J'=M-T\) so that lapse and shift perturbations vanish. Now (D1) still holds. Its first two equations and \(U_\phi=12(\phi''+2k\phi')\) imply \(\phi'\zeta'-\phi''\zeta=0\). At an interior zero of \(\phi'\), \(\phi''\ne0\) by ODE uniqueness for a nonconstant scalar profile. Therefore \(\zeta=C\phi'\) globally on the open interval, with the constants matching across these zeros by differentiability. The residual change of coordinates \(T=C,\ J'=-C/R^2\) induces exactly this scalar variation and \(B=kC-J\) up to a constant. Indeed its derivative is \(-6C(\phi')^2\) by the formula for \(k'\). The integration constant in \(J\) accounts for the constant term in \(B\).

For the odd sector use the one-form \(\eta=*_{\gamma_2}dY\). For \(L>2\), subtract a tangential Lie derivative to remove the angular part proportional to \(\nabla_{(i}\eta_{j)}\). The remaining shift \(M_o\eta\) gives variation \(-M_o R^{-2}\nabla^{(i}\eta_{j)}\) of the shape operator with zero trace. The mixed Einstein equation sets its divergence to zero, and \(\nabla^i\nabla_{(i}\eta_{j)}=(2-L)\eta_j/2\). Hence \(M_o=0\). For \(L=2\) the vector dual to \(\eta\) is Killing and the shift is itself removed by a tangential generator with coefficient derivative \(M_o/R^2\). These sectors exhaust the variations. One-forms on the round sphere split into gradients and rotated gradients. The trace-free symmetric gradient has adjoint minus divergence and elliptic symbol. On the unit two-sphere a trace-free divergence-free symmetric tensor is Codazzi. Commuting derivatives in its Codazzi equation gives \(\operatorname{tr}\nabla^2 T=2T\), and integration against \(T\) gives \(T=0\). This gives the indicated angular tensor expansion.

The coordinate generators just used extend in the requisite sense across each pole. In higher scalar and odd harmonics their lengths are bounded. The dipole integrations give \(T=O(1)\) and \(J=O(1/r+|\log r|)\), which again gives bounded length in the polar metric. Thus a relation \(\mathcal L_\xi h=\delta h\) on the punctured sphere extends distributionally over its poles, since boundary areas are \(O(r^2)\). Applying the formal adjoint of the symmetric gradient gives an elliptic equation for \(\xi\) with smooth right side. Its smooth extension generates the same metric and scalar variations globally.

### A certified background

Set \(b(0)=1\) by scaling, denote the resulting Einstein constant by \(q>0\), and let \(z\) be distance in these units. With \(P=a^2,\ Q=b^2\), the tangential Einstein equations are
\[
 (QP')'=2(1-qP)Q,\qquad (PQ')'=2(1-qQ)P.                       \tag{D4}
\]
At the pole \(P=z^2+O(z^4),\ Q=1+O(z^2)\). These equations imply the normal Einstein equation there and along the solution. In fact the Hamiltonian residual
\[
 E=(a'/a)^2+4(a'/a)(b'/b)+(b'/b)^2-1/a^2-1/b^2+3q/2
\]
satisfies \(E'=-4(a'/a+b'/b)E\). Since \((ab)^4E\to0\) at the pole, \(E=0\), which together with (D4) gives the normal equation. The phase \(S=P'Q+Q'P\) has derivative \(2(P+Q)-4qPQ\). At a zero of \(S\), vanishing of \(Q'\) makes both squared radii stationary. Reflecting the solution there supplies the other smooth pole.

[The interval certificate](bohm_certificate.py) [not included] verifies positive squared radii and \(P<2Q\) from the initial pole to such a reflection point for at least one \(q\) near \(0.055501677\). Its results use outward-rounded Arb arithmetic. The following bounds justify the pole initialization and the regular Taylor steps.

#### The singular initial value

For \(|q|\le 1/10\) put \(P=z^2 C(z),\ Q=D(z)\). With \(R_0=1/5\), the following integral equations have a unique analytic solution on \(|z|<R_0\) in the ball \(|C-1|\le c=1/4,\ |D-1|\le d=1/32\):
\[
\begin{split}
 C(z)&=2\int_0^1 r\,dr\int_0^1
   [1-q z^2r^2s^2 C(zrs)]\frac{D(zrs)}{D(zr)}\,ds,\\
 D(z)&=1+2z^2\int_0^1r\,dr\int_0^1s^2
   [1-qD(zrs)]\frac{C(zrs)}{C(zr)}\,ds .
\end{split}                                                       \tag{D5}
\]
Integrating (D4) twice gives (D5), including its pole data. For clarity, let \(g_0=1/10\) in the following estimates. The bounds on the two output deviations from 1 are at most
\[
 2d/(1-d)+g_0R_0^2(1+c)(1+d)/(1-d)=433/6200<c,
 \qquad (R_0^2/3)(1+g_0(1+d))(1+c)/(1-c)=353/14400<d .
\]
In the norm \(\max(\|\delta C\|/c,\|\delta D\|/d)\), the two row Lipschitz bounds are
\[
\begin{split}
 &g_0R_0^2(1+d)/(1-d)
 +(d/c)(1+g_0R_0^2(1+c))
          [(1-d)^{-1}+(1+d)(1-d)^{-2}]=65343/240250,\\
 &(R_0^2/3)\{g_0(1+c)/(1-c)
 +(c/d)(1+g_0(1+d))[(1-c)^{-1}+(1+c)(1-c)^{-2}]\}=2839/6750 .
\end{split}
\]
Both are below \(1/2\). Successive analytic iterates converge uniformly, also holomorphically in the interior of the parameter disk. The functions are even in \(z\). For a smooth regular pole, \(C,D\to1\) puts them in the same contraction ball on a sufficiently short real interval. This proves uniqueness among smooth caps. The positive square roots give \(a=z\sqrt C\) and \(b=\sqrt D\), with the odd/even smoothness required at a pole.

The certificate computes even Taylor coefficients of \(P,Q\) directly by equating powers in (D4). Since \(|P|,|Q|\le2\) on the complex disk, truncation at degree \(j\) at \(z=1/10\) has errors bounded by
\[
 2h^{j+1}/(1-h),\qquad (2/R_0)h^j[(j+1)/(1-h)+h/(1-h)^2],\qquad h=1/2,
\]
for value and \(z\)-derivative. To enclose the derivatives with respect to \(q\), multiply the two error bounds by 25, by Cauchy's estimate in the complex parameter disk of radius \(1/25\) around each real parameter used. This disk stays inside \(|q|<1/10\). The same small initial segment satisfies \(P<2Q\) directly from the ball bounds.

#### Regular continuation and matching

Write \(U_1=P', V_1=Q'\). The regular system is
\[
  P'=U_1,\quad Q'=V_1,\quad U_1'=2-2qP-U_1V_1/Q,\quad
  V_1'=2-2qQ-U_1V_1/P .                                        \tag{D6}
\]
At each step of length \(h_1>0\), the code verifies \(Y_0+[0,h_1]f(\mathcal B)\subset\operatorname{int}\mathcal B\) for a box containing the initial data, with \(P,Q>0\) there. A first-exit argument bounds the trajectory by this box. The test \(P<2Q\) is imposed on the entire box. Taylor coefficients through order \(N\) are evaluated on the initial ball. The coefficient of order \(N+1\), evaluated on the full box, bounds the Taylor remainder after multiplication by \(h_1^{N+1}\). All endpoint calculations use rational step lengths with outward-rounded conversion. The variational system is included by first-order parameter arithmetic \((y,\partial_qy)\), with the same Picard inclusion and Taylor bound applied to its eight components.

Put
\[
 I=[0.0555016767110,\ 0.0555016767112].
\]
For all \(q\in I\) the code verifies a unique zero \(z_c(q)\) of \(S\) in \((12.45,12.47)\), using opposite signs at the endpoints and a strictly negative enclosure of \(S_z\) throughout this interval. Define
\[
        H_c(q)=qQ(z_c(q)),\qquad W_c(q)=V_1(z_c(q)).
\]
Neither symbol denotes mean curvature here. The certified enclosing intervals, deliberately rounded outward, are
\[
\begin{array}{c|c}
 \text{quantity}&\text{enclosure}\\ \hline
 W_c(\min I)&[-5.6,-5.5]\,10^{-13}\\
 W_c(\max I)&[6.5,6.7]\,10^{-13}\\
 H_c'(I)&[0.80,0.82]\\
 W_c'(I)&[6.07,6.09].
\end{array}
\]
For the last two lines the code uses \(z_c'=-S_q/S_z\). Thus there is exactly one \(q_*\in I\) with \(W_c(q_*)=0\). Reflection there gives the compact rotational background asserted above. It has nonconstant \(b\), since \((b^2)''(0)=2(1-q_*)/3>0\). The certified construction recovers a member of the familiar rotational ansatz without requiring identification by its index in a numerical list. At the convention \(\lambda=4\), the polar radius is \(\sqrt{q_*/4}\), consistent with the nontrivial product profile illustrated in Figure 8 of Gibbons–Hartnoll–Pope. [Gibbons, Hartnoll and Pope, §3 and Appendix A](https://arxiv.org/abs/hep-th/0208031)

The matching functions also allow unequal data at the two poles. Restore any fixed \(\lambda>0\) and the unit round fiber. At a pole with noncollapsing radius \(b_0\) the rescaled problem has parameter \(q=\lambda b_0^2\). At the zero of mean curvature, \(\lambda b^2=H_c(q)\) in the original units. This zero is unique in any such two-cap Einstein solution, since the full mean curvature \(D=2\dot a/a+2\dot b/b\) satisfies \(\dot D=-\lambda-2(\dot a/a)^2-2(\dot b/b)^2<0\) and has opposite infinite limits at the poles. If the two cap parameters \(q_L,q_R\) lie in \(I\), they satisfy \(H_c(q_L)=H_c(q_R)\), hence \(q_L=q_R\) by strict monotonicity. The two identical cap derivatives must match after normal reversal, which forces \(W_c=0\). This gives \(q_L=q_R=q_*\). Thus the profile is isolated within the rotational class, including asymmetric two-cap variations.

### Discreteness of all rotational matches

Fix \(\lambda>0\) and unit fiber, so \(\mu=1\). Let \(p\) denote the noncollapsing radius \(b(0)\) at a marked pole. The set of all \(p>0\) giving smooth two-pole solutions with \(b>0\) is closed and discrete in \((0,\infty)\), without presupposing equality of the pole radii. It is bounded above by \(2/\sqrt\lambda\). Every infinite sequence of distinct normalized rotational solutions has both pole radii tending to zero and converges, away from its poles, to the same singular sine-cone. Consequently **every compact rotational solution is locally isolated even in the full static moduli space**. This last conclusion uses the angular-mode and elliptic arguments of this section. It does not require shooting transversality at an individual match.

**The cap curve.** Starting at \(a=0,\ \dot a=1,\ b=p,\ \dot b=0\), each cap reaches exactly one slice of zero total mean curvature before any possible singularity. In fact, \(D=2\dot a/a+2\dot b/b\) goes from \(+\infty\) to zero in time at most \(\pi/\sqrt\lambda\), by \(\dot D\le-\lambda-D^2/4\). For existence up to that time, on any finite subinterval starting strictly after the pole and with \(D\ge0\), the identity
\(\dot D=-\lambda-2(\dot a/a)^2-2(\dot b/b)^2\) bounds the time integral of both squared logarithmic velocities. Thus \(\log a,\log b\) stay bounded by Cauchy–Schwarz. The equations for their first derivatives are linear in the respective velocity with bounded coefficients \(D\) and sources \(a^{-2}-\lambda,\ b^{-2}-\lambda\). They preclude loss of regularity before the transverse zero. Call that time \(t_c(p)\), and define the plane curve
\[
                \Gamma(p)=(b(t_c(p)),\dot b(t_c(p))) .
\]
It is real analytic for \(0<p<\infty\). At the pole rescale both radii and distance by \(p\) as in (D5), with parameter \(q=\lambda p^2\). The same analytic contraction on a smaller initial disk works near every positive \(p\): on a bounded complex \(q\)-neighborhood the only terms previously bounded by \(|q|R_0^2\) can be made small by decreasing \(R_0\); the constant part of the first-row Lipschitz coefficient from \(D\) remains \(<1\), and the second row tends to zero. Ordinary analytic ODE dependence and the transverse event give the assertion.

At \(D=0\), \(B=\dot b/b=-\dot a/a\) and
\[
       a^{-2}=3\lambda/2-b^{-2}-2B^2 .
\]
Thus \(\Gamma(p)\) determines the full state there. Unique backward evolution makes \(\Gamma\) injective. It is also an immersion. Near any given pole choose the transverse section \(a=\delta\) with \(\delta>0\) sufficiently small. There \(b=p+O(\delta^2)\) with \(p\)-derivative \(1+O(\delta^2)\), by the analytic pole expansion uniformly near the chosen \(p\). This section and the section \(D=0\) are both transverse to the regular flow on the three-dimensional Hamiltonian constraint surface. The local flow between them is a diffeomorphism and \((b,\dot b)\) are coordinates on the latter section by the displayed formula. For the former section smoothness of the constraint follows also from its nonzero derivative in \(\dot a/a\) sufficiently near the pole. Hence \(\Gamma'(p)\ne0\).

Write \(J(b,v)=(b,-v)\). Two poles with parameters \(p,q>0\) match if and only if \(\Gamma(q)=J\Gamma(p)\). The displayed recovery of \(a,\dot a\) at \(D=0\) verifies all matching conditions, and ODE uniqueness gives smooth gluing by normal reversal. In particular a marked pole can have at most one partner.

**Small-pole limit.** Write \(\rho=\sqrt{ab}\), \(w=\log(a/b)\), \(d\eta=dt/\rho\), \(\xi=dw/d\eta\), and \(z=\dot\rho\). The two sphere equations and their Hamiltonian constraint give
\[
 \begin{aligned}
 w_\eta&=\xi,& \xi_\eta&=-3z\xi-2\sinh w,&
 z_\eta&=-\lambda\rho^2/4-\xi^2/4,& \rho_\eta&=\rho z,\\
 3z^2+3\lambda\rho^2/4&=\cosh w+\xi^2/4,\qquad&
 \mathcal H&=\xi^2/2+2(\cosh w-1),&
 \mathcal H_\eta&=-3z\xi^2 .                                   \tag{D8}
 \end{aligned}
\]
The center is \(z=0\). Under the pole rescaling \((a,b,t)\mapsto(a/p,b/p,t/p)\), the variables \(w,\xi,z,\eta\) and \(\mathcal H\) are unchanged, and the rescaled Einstein constant is \(\lambda p^2\).

First take the unit-pole cap with rescaled Einstein constant zero. After any positive initial time, \(z\ge1/\sqrt3\) by the constraint and initial positivity. The decreasing energy bounds \(w,\xi,z\) thereafter. The autonomous equations continue for all forward conformal time, since \(\rho\) grows at most exponentially on finite intervals; proper time tends to infinity as well. Also \(\int^\infty \xi^2d\eta<\infty\). Translating the bounded pairs \((w,\xi)\) by any sequence of conformal times tending to infinity gives a subsequence converging on compact intervals by their smooth autonomous equations with \(z=\sqrt{(\cosh w+\xi^2/4)/3}\). Its limit has \(\xi=0\) identically by the integral bound, so \(\sinh w=0\) by the second equation. Consequently \(\mathcal H\to0\).

Given any tolerance choose a finite positive rescaled proper time at which this zero-constant cap has energy below the tolerance. Analytic cap dependence at \(q=0\) and regular flow on that fixed interval give the same bound, up to an arbitrarily small increase, on every sufficiently small-\(p\) cap, with \(z>0\) up to that slice. Its energy continues decreasing until \(z=0\). Thus \(\mathcal H_c(p)\to0\). At that slice (D8) gives
\[
    \rho_c^2=\frac4{3\lambda}(1+\mathcal H_c/2),\qquad
    \Gamma(p)\ \longrightarrow\ \Gamma_*=(2/\sqrt{3\lambda},0).
                                                                    \tag{D9}
\]
No positive \(p\) attains \(\Gamma_*\). The unique backward solution from that state has
\(a=b=\tfrac2{\sqrt{3\lambda}}\cos(\sqrt\lambda(t-t_c)/2)\) and collapses both spheres at its first zero.

**No interval or finite positive accumulation of matches.** Locally an immersed analytic plane curve and its reflection have isolated intersections unless their germs coincide. This follows by projecting along a direction transverse to both tangents and applying the one-variable analytic identity theorem to the resulting graphs. Let \(I\subset(0,\infty)\) be the open set of parameters with locally coincident matched germs. It is also closed in \((0,\infty)\). Indeed suppose distinct \(p_j\in I\) tend to \(p>0\), with partners \(q_j\). Each matched pair gives a closed solution, so \(q_j\le2/\sqrt\lambda\) by the scalar lower bound and the first integral. Passing to a subsequence, its limit cannot be zero by (D9), since this would give \(\Gamma(p)=J\Gamma_*=\Gamma_*\). The limit \(q>0\) is matched with \(p\), and the accumulating intersections force the two germs at \(p,q\) to coincide. This proves closedness. Since every match also has \(p\le2/\sqrt\lambda\), the connected interval \((0,\infty)\) contains parameters outside \(I\). Hence \(I\) is empty. The same compactness of partners and graph argument apply to any hypothetical sequence of distinct matched parameters tending to a positive \(p\); it would give \(p\in I\). This proves the discrete-set assertion.

The only accumulation can therefore occur with both \(p,q\to0\). By (D9) and ordinary ODE dependence, the five-metrics in coordinates centered at \(D=0\) converge smoothly on compact subsets of \(|t|<\pi/\sqrt\lambda\) to
\[
 dt^2+\frac4{3\lambda}\cos^2(\sqrt\lambda t/2)
                        \big(\gamma_{S^2}+\gamma_{S^2}\big).
\]
Each half-length tends to \(\pi/\sqrt\lambda\), by interior convergence and the upper bound already proved. The ends have uniformly vanishing diameter as their distance width tends to zero and \(p,q\to0\): the bounds \(|\dot a|,|\dot b|\le1\) follow from the proof of (D3) and the scalar lower bound for \(g\), respectively. Within proper distance \(\delta\) of a left pole the radii are at most \(\delta,p+\delta\); the corresponding estimates hold at the right pole. This also gives convergence to the metric completion in Gromov–Hausdorff distance. Böhm's known sequences already have this cone limit. The argument to this point allows either pole radius. The full matching analysis below forces them to be equal. [Gibbons–Hartnoll–Pope, §3.1](https://arxiv.org/abs/hep-th/0208031) · [Verger, §2](https://arxiv.org/abs/2608.25865)

### Matching at small pole radius

Every sufficiently small marked pole of a **closed** rotational solution is paired with an equal pole. All but finitely many rotational solutions are thus midpoint-symmetric and descend to \(\mathbb{RP}^3\). On the small-parameter tail there is exactly one solution per half-turn of the shooting curve. The matches are transverse, and their ordered pole radii satisfy
\[
            \lim_{j\to\infty}p_{j+1}/p_j=e^{-2\pi/\sqrt{15}} .   \tag{D10}
\]
The complex indicial roots of the double cone are already in Gibbons–Hartnoll–Pope, equation (126). The issue for complete profiles is control of both the nonlinear matching curve and its derivative, including the possibility of unequal poles. [Gibbons–Hartnoll–Pope, §6, equation (126)](https://arxiv.org/abs/hep-th/0208031)

For this proof choose units with \(\lambda=4\). In (D8) set \(S^2=(\cosh w+\xi^2/4)/3=z^2+\rho^2\), \(z=S\cos\theta,\ \rho=S\sin\theta\), and
\[
  s=\log\tan(\theta/2),\qquad x=\tanh w,\quad y=\xi/(2S),\quad X=(x,y).
\]
The expanding cap runs from \(s=-\infty\) to its center \(s=0\). Indeed \(S_\eta/S=-zy^2\), and \(s_\eta=S(1+y^2)>0\). The equations now become a bounded system with a fixed center time,
\[
 x_s=\frac{2(1-x^2)y}{1+y^2},\qquad
 y_s=\frac{(3-y^2)(y\tanh s-x)}{1+y^2} .                       \tag{D11}
\]
At the center reversal acts by \((x,y)\mapsto(x,-y)\). These coordinates determine the entire center state since \(w=\operatorname{arctanh}x\), \(S^2=\cosh(w)/(3-y^2)\), \(\xi=2Sy\), and \(\rho=S\). Its energy coordinate is
\[
 J=-\tfrac12\log(1-x^2)-\log(1-y^2/3)=\log(1+\mathcal H/2).
\]
In particular a match requires equality of \(J\).

Write \(t=s-\log p\) in this paragraph for shifted logarithmic time. At fixed \(t\), the coefficient \(\tanh s=(p^2 e^{2t}-1)/(p^2 e^{2t}+1)\) tends to \(-1\). The cap at any finite \(t=T\) depends analytically on \(q=p^2\) down to zero. One way to see this is in the previously used unit-pole rescaling: putting \(\widetilde\rho=\rho/p\), the variable \(e^t=\widetilde\rho/(S+z)\) is analytic at each positive cap distance and increases strictly with that distance, also at \(q=0\). For the zero-constant cap it runs to infinity since \(S,z\to1/\sqrt3\) and \(\widetilde\rho\to\infty\). The pole expansion gives \(x=-1+2e^{2t}+O(e^{4t})\), \(y=1+O(e^{2t})\) as \(t\to-\infty\). Denote the zero-constant trajectory by \(X_0(t)\). By (D8) it tends to the origin. Put \(Z=\partial_{\log p}X\) at fixed \(s\), so \(Z_s=D_X f(X,s)Z\) with \(f\) the right side of (D11). At \(s_*=\log p+T\), analyticity gives
\[
   X_*=X_0(T)+O_T(p^2),\qquad Z_*=-X_0'(T)+O_T(p^2).             \tag{D12}
\]
The derivative here includes the time shift.

The linearization at zero is \(A(s)=\left(\begin{smallmatrix}0&2\\-3&3\tanh s\end{smallmatrix}\right)\). Set \(A_-=A(-\infty)\), \(\beta=\sqrt{15}/2\). A fixed real coordinate change puts \(A_-\) in rotation-dilation form with scalar part \(-3/2\) and angular speed \(\beta\). The nonlinear remainder is \(O(|X|^3)\), uniformly in \(s\), and its derivative is \(O(|X|^2)\). In these rotation coordinates the logarithmic derivative of \(|X_0|\) is \(-3/2+O(|X_0|^2)\). First this gives exponential decay with exponent at least one, then integration gives \(e^{3T/2}|X_0(T)|\) bounded above and below by positive constants. The trajectory cannot reach zero at finite time by uniqueness. Integrating \((e^{-A_-T}X_0)'=e^{-A_-T}O(|X_0|^3)\) gives a limit \(v\ne0\).

For the linear flow \(\Phi(s,s_*)\), let \(m(s)=\cosh^{3/2}s\) and set \(x=m(s)V\). Since \(x_s=2y\) in this flow, it reduces to
\[
       V''+k(s)V=0,\qquad k(s)=\beta^2(1+\operatorname{sech}^2s).
\]
The energy \(V'^2+kV^2\) increases for \(s\le0\) and this energy divided by \(k\) decreases. In particular \(\|\Phi(s,s_*)\|\le C m(s)/m(s_*)\) for \(s_*\le s\le0\), by the uniformly bounded change between \((x,y)/m\) and \((V,V')\). For sufficiently small \(|X_*|\), variation of constants in (D11) gives
\[
 \begin{aligned}
 X(s)&=\Phi(s,s_*)X_*+O\big((m(s)/m(s_*))|X_*|^3\big),\\
 Z(s)&=\Phi(s,s_*)Z_*+O\big((m(s)/m(s_*))|X_*|^2|Z_*|\big).
 \end{aligned}
\]
The constants are uniform in \(s_*\). Indeed \(m(s)/m(s_*)\le 2^{3/2}e^{-3(s-s_*)/2}\), so its square is integrable with a uniform bound. Bootstrap \(\sup|X|m(s_*)/m(s)\le2C|X_*|\) in the cubic integral and then use the same estimate in the linear equation for \(Z\).

There is an invertible real matrix \(P=\lim_{s_*\to-\infty}\Phi(0,s_*)e^{A_-s_*}\). Differentiating this product on the right introduces the coefficient \(e^{-A_-s_*}(A_--A(s_*))e^{A_-s_*}=O(e^{2s_*})\). Its integrability gives convergence of both the product and its inverse. Its determinant is positive. At \(s=0\) in the two preceding expansions, substitute (D12), divide by \(p^{3/2}\), and first let \(p\downarrow0\) at fixed large \(T\). The cubic and variational error bounds after division are at most \(C e^{3T/2}|X_0(T)|^3\), since \(|X_0'|\le C|X_0|\). Let \(T\to\infty\), using \(e^{-A_-T}X_0(T)\to v\) and \(e^{-A_-T}X_0'(T)\to A_-v\). This proves the joint asymptotics
\[
 X_c=P e^{-A_-\log p}v+o(p^{3/2}),\qquad
 Z_c=-P e^{-A_-\log p}A_-v+o(p^{3/2}).                          \tag{D13}
\]

To conclude strict increase of \(J_c(p)\), the eccentricity of the leading ellipse matters. In the incoming linear solution \(V\) the two sinusoidal coefficients have arbitrary phase. At fixed incoming amplitude the incoming energy \(E_-\) at \(-\infty\) is independent of phase. At the center \(E_-\le V'^2+(15/2)V^2\le2E_-\). The quadratic part of \(12J_c\) is \(6x^2+4y^2=6V^2+V'^2\) at \(s=0\). Thus its range over unit incoming amplitude lies between \((4/5)E_-\) and \(2E_-\). The incoming amplitude indeed stays fixed apart from the common factor \(p^{3/2}\) in (D13): translation by \(\log p\) in the constant-coefficient incoming equation shifts its phase at speed \(\beta\). The factor relating \(V=x/m\) to \(e^{3s/2}x\) at \(-\infty\) is constant.

The ratio of the two semiaxes in this quadratic norm is therefore \(d\le\sqrt{5/2}\). For the squared norm \(d^2\cos^2\alpha+\sin^2\alpha\) the absolute logarithmic derivative in \(\alpha\) is at most \(d-d^{-1}\), by differentiation. Formula (D13) also controls the derivative of the error, so
\[
  \frac{\partial\log J_c}{\partial\log p}
         \ge 3-\beta(\sqrt{5/2}-\sqrt{2/5})+o(1)>0.
\]
The phase \(\arg(x_c+i y_c)\) increases strictly with \(\log p\) near zero as well. Indeed \(\det(X,-A_-X)=3x^2+3xy+2y^2\) is positive definite, and \(\det P>0\). By (D13) the leading determinant dominates its \(o(p^3)\) error. Hence a sufficiently small match, whose partner must also tend to zero by (D9), has equal parameters. It occurs exactly at \(y_c=0\). The second component in (D13), divided by \(p^{3/2}\), is a nonzero sinusoid in \(\beta\log p\) plus an error tending to zero with its first logarithmic derivative. There is one simple zero near each successive zero of the sinusoid, giving (D10). At such a zero both the radial and angular derivatives are nonzero, so the cap curve and its reversal intersect transversely. The isolated matches outside this tail are finite by the earlier compact-parameter argument. [Exact reduction and numerical checks](check_spiral.py)

### Classification of the entire locally conformally flat branch

**Theorem (computer-assisted on a compact parameter interval).** Fix \(\lambda=4,\ \mu=1\). Up to diffeomorphism the nonconstant LCF solutions on \(S^3\) form a single sequence indexed by \(j=1,2,\ldots\). Both poles have the same noncollapsing radius \(p_j\), and both warping functions are reflection-symmetric at the middle. Define \(\Theta(p)\) to be the continuous lift of \(\arg(x_c(p)+iy_c(p))\) in (D11) with \(\Theta(1)=\pi/2\). Then \(p_j\) is the **unique** root of \(\Theta(p_j)=-j\pi\). The index zero gives the homogeneous product at \(p_0=1/2\). The spacing is (D10). There are no asymmetric profiles, and all matches are transverse. Every nonconstant member descends to \(\mathbb{RP}^3\), and these quotients exhaust the nonconstant LCF solutions on all other closed connected three-manifolds. The constants in this parametrization fix both scale freedoms. [Topology of the LCF branch](#topology-with-ricci-alignment)

The additional result needed after (D13) is strict increase of \(J_c(p)\) and \(\Theta(p)\) on the entire possible matching interval \(0<p\le1\). The bound on \(p\) was proved after (D8). We first describe what is enclosed by the finite certificate, then show why it controls the infinite range near zero. Write \(Z=(z_x,z_y)=\partial_{\log p}X\) at fixed \(s\), and let \(L(x,y)=(\beta x,3x/2+2y)\). All norms below are Euclidean norms in the indicated coordinates.

**Finite assertions.** The accompanying program certifies
\[
 \partial_{\log p}J_c> |X_c|^2/8,\qquad
 \det(X_c,Z_c)>|X_c|^2/8 \qquad (2^{-13}\le p\le1).             \tag{D14}
\]
It also encloses the following data simultaneously for \(0<p\le 2^{-13}\), at the common *shifted* section \(s_*=\log(128p)\):
\[
 0<R:=|L X_*|<10^{-3},\qquad |L(Z_*+A_-X_*)|<R/50.            \tag{D15}
\]
These sign claims concern the indicated continua of parameters. [Certificate driver](matching_certificate.py) · [Interval Taylor flow](shape_flow.cpp)

**Pole enclosures.** Put \(q=p^2,\ r=e^{2s}/q,\ c=(qr-1)/(qr+1)\), and write \(x=-1+rA(r),\ y=1+rB(r)\). Equation (D11) and the regular pole expansion give \(A(0)=2,\ B(0)=2(q-1)/3\). With \(D=(3-y^2)/(1+y^2)\), the equations for the analytic extensions read
\[
 A'=-A(rB^2+Ay)/(1+y^2),\qquad
 2r B'+3B=D(2q/(1+qr)-A)+(1+Dc)B.                              \tag{D16}
\]
For \(|q|\le2,\ |r|\le r_0=1/64\) one has \(|A-2|\le1/2,\ |B|\le4\). For details integrate the first equation from zero and apply \(H(r)\mapsto\int_0^1 t^2 H(rt^2)dt\) to the right side of the second. This integral operator inverts \(2r\partial_r+3\). On a small disk the joint map contracts in the sup norm: the first row has Lipschitz constant tending to zero with disk radius, and the only surviving coefficient in the second row is \(-1/3\) in the \(A\) input. The estimates can be made uniform in \(|q|\le2\), giving joint analyticity. To continue to \(r_0\), on the proposed bounds put \(e=8r_0+16r_0^2,\ d=2e/(2-e)\). Then \(|1+y^2|\ge2-e,\ |D-1|\le d\). The integral upper bounds for \(|A-2|,|B|\) are respectively
\[
 \frac{r_0(5/2)[16r_0+(5/2)(1+4r_0)]}{2-e}<\frac12,\qquad
 \frac{(1+d)[4/(1-2r_0)+5/2]+4[d+(1+d)4r_0/(1-2r_0)]}{3}<4.
\]
A first exit is impossible. The regular ODE away from zero continues the holomorphic solution, since its denominators have the displayed lower bounds. These solutions agree with the physical caps by their pole expansions and local integral uniqueness.

The program computes the two \(r\)-series through degree 16 as exact rational polynomials in \(q\), using
\[
 r(1+y^2)x_r=(1-x^2)y,\qquad
 2r(1+y^2)(1+qr)y_r=(3-y^2)[(qr-1)y-(1+qr)x].
\]
It substitutes all coefficients back into both identities. Each series for \(x,y\) has truncation error bounded by \(4|r| h^{16}/(1-h)\), \(h=|r|/r_0\), by the bounds on \(A,B\). The error for its \(q\)-derivative at fixed \(r\) is at most twice this by Cauchy on a \(q\)-circle of radius \(1/2\) around real \(q\in[0,1]\). The required fixed-\(s\) vector is \(Z=2q\partial_q X|_r-f(X,s)\). This subtraction is used in both parts of the certificate.

**Enclosing the regular flow.** For \(2^{-j}\le p\le2^{1-j}\), \(1\le j\le13\), start at \(s=-(5+j)\log2\), ending at zero. For (D15) start at shifted time \(s-\log p=-5\log2\) and end at \(7\log2\). In this latter run \(q\in[0,2^{-26}]\) is enclosed throughout. For each step the starting and full ranges of \(c=\tanh s\) and the step length are bounded by Arb. For any individual coefficient trajectory, \(c'=1-c^2\). At a point representative for \(X,Z\) use a Taylor polynomial of order 10 in time with an enclosing order-11 Lagrange remainder from a Picard box. To obtain such a box around initial intervals \(I_i\), radii \(r_i\) must pass \(h\sup|f_i|<r_i\) on the entire product of enlarged intervals, using the augmented field \((f,D_X f\,Z)\). This strict inclusion justifies existence and the derivative bounds on the step. Failed enclosures subdivide a parameter cell. The Taylor recursion multiplies (D11) by \(1+y^2\) before equating coefficients, including its derivative in the initial data via first jets. The coefficient \(c\) has zero derivative in the fixed-\(s\) variational equation. In the tail run each representative is propagated for the same \(c\)-trajectory as the true state with which it is compared, with the interval Taylor step enclosing all such representative outputs.

To control propagation of the initial uncertainties, let \(e_X,e_Z\) bound the norms of their images under \(L\). On a Picard box enclosing the entire input balls and the representative, let \(m\) bound the largest eigenvalue of the symmetric part of \(L D_X f L^{-1}\). Let \(n\) bound the norm of \(L D_X(D_X f\,\bar Z)L^{-1}\), differentiating in \(X\), with \(\bar Z\) in the representative's Picard box. The difference equations and the mean value theorem bound the two output differences by
\[
          e^{mh}e_X,\qquad e^{mh}(e_Z+hne_X).
\]
Indeed the first satisfies the scalar upper differential inequality with coefficient \(m\). In the second the extra source has norm at most \(ne_Xe^{mt}\) at time \(t\) into the step. Add the enclosing errors of the representative Taylor outputs after recentering. The row norms of \(L^{-1}\) are below \(0.52,0.64\), which bounds the input balls in physical coordinates. The code uses the explicit two-by-two symmetric eigenvalue formula, the Frobenius upper bound for the second matrix, and \(e^x\le(1-x/1024)^{-1024}\) with a verified positive denominator. The symbolic checks differentiate the field and its Jacobian. The interval driver tests the variational center against \(p=1\), where \(x=\tanh s,\ y=1,\ Z_c=(-1,\pi/4)\). For this exact check, \(z_x'=-2\tanh(s)z_x\), so \(z_x=-\operatorname{sech}^2s\); integrating \((z_y/\cosh s)'=\operatorname{sech}^3s\) gives the asserted value.

All fixed pole polynomials and time endpoints are evaluated in Arb. The interval step uses binary64 operations with fast-math and fused operations disabled. Each endpoint is expanded by \(2^{-50}|x|+2^{-1000}\), covering the rounding of each basic operation including underflow; nonfinite endpoints and invalid inversions fail the trial. Square roots in the norm bounds use binary64 square root. The normal run has 16 steps per interval of time \(\log2\). An independent step-size check uses 24, order 12 and 192-bit Arb. The program recursively bisects in \(-\log_2 p\) until the enclosed endpoints of the slope and area expressions satisfy (D14) on each entire cell. It also certifies five disjoint nonconstant pole brackets above \(2^{-13}\), in descending order,
\[
 \begin{array}{cc}
 0.1177939&0.1177941\\
 0.0235710&0.0235711\\
 0.00465644&0.00465646\\
 0.000919396&0.000919400\\
 0.0001815270&0.0001815283 .
 \end{array}
\]
The endpoints have opposite \(y_c\)-signs. On each of the six coarse root intervals given in the driver, including the homogeneous one, \(\partial_{\log p} y_c\) has no zero. On the remaining intervals \(y_c\) has no zero. The subdivision respects these exact dyadic boundaries. The 16-step run verified 8,933 cells and the 24-step run verified 6,246. Their relative derivative defects in (D15) were below 0.00624 and 0.00588 respectively. [Independent proper-distance computation of the five roots](check_spiral.py)

**Extending the slopes from (D15) to arbitrarily small poles.** Define
\[
 B_s(x,y)=(\sqrt{k(s)}x,\ 2y-\tfrac32\tanh(s)x),\quad
 H(x,y)=(\sqrt6 x,2y),\quad m(s)=\cosh^{3/2}s .
\]
In the linear flow \(|B_s X|^2/m(s)^2\) is the energy of \(V=x/m\). Its growth between two times is between factors one and \(k(s)/k(s_*)\le2\). At \(s_*\), \(0\le 1+\tanh s_*\le1/2048\) and \(1\le k(s_*)/\beta^2\le1+1/1024\). Consequently \(\|B_{s_*}L^{-1}-I\|<0.001\), by its two nonzero difference entries. At zero the ratios of the norms \(|HX|/|B_0X|\) are between \(\sqrt{4/5}\) and one. The linear transfer \(T=m(s_*)H\Phi(0,s_*)L^{-1}\) thus has both singular values in \([0.89,1.42]\) and positive determinant. Throughout this interval of times \(\|B_s\|<4\), \(\|B_s^{-1}\|<1\) by their Frobenius bounds.

In (D11) the remainder after the linear part is exactly
\[
 N=\left(-\frac{2y(x^2+y^2)}{1+y^2},\ -\frac{4y^2(y\tanh s-x)}{1+y^2}\right).
\]
For \(|X|\le1\), \(|N|\le7|X|^3,\ \|D_XN\|\le40|X|^2\). These bounds follow directly by differentiation using \(|c|\le1,1+y^2\ge1\). Write \(b(s)=m(s)/m(s_*)\le1\). The linear energy bound gives transfer norm at most \(\sqrt2 b(s)/b(t)\) in the moving \(B\)-norm from \(t\) to \(s\). Also \(\int_{s_*}^0 b^2 ds\le8/3\) as before. Bootstrap \(|B_sX|/b(s)\le2R\): the nonlinear contribution divided by \(b(s)\) is at most \(4\sqrt2\cdot7\cdot(8/3)(2R)^3<850R^3\), while the linear contribution is at most \(1.001\sqrt2 R\). At \(R<10^{-3}\) the sum is strictly below \(2R\). With \(R_Z=|LZ_*|\) the identical bootstrap for \(|B_s Z|/b(s)\le2R_Z\) gives variational error at most \(4\sqrt2\cdot40\cdot(8/3)(2R)^2(2R_Z)<4900R^2R_Z\). The normalized input \(W=L X_*\) obeys
\[
 L Z_*=(\tfrac32 I+\beta J_0)W+d,\quad |d|<R/50,\qquad
 J_0=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\]
since \(L(-A_-)L^{-1}=3I/2+\beta J_0\). In particular \(R_Z<(\sqrt6+1/50)R\). At the center this proves
\[
  m(s_*)H X_c=TW+e,\quad |e|<0.001R,\qquad
  m(s_*)H Z_c=T(3I/2+\beta J_0)W+e',\quad |e'|<0.05R .        \tag{D17}
\]
The bound on \(e'\) includes \(1.42R/50\) from (D15).

Let \(a=TW,\ b=T(3I/2+\beta J_0)W\). By the ellipse calculation preceding (D13)'s spacing conclusion, with \(d=1.42/0.89\),
\[
    a\cdot b\ge [3/2-\beta(d-d^{-1})/2]|a|^2>0.4R^2,
    \qquad \det(a,b)=\beta\det(T) R^2>1.5R^2 .
\]
Here \(|a|\le1.42R\) and \(|b|\le1.42\sqrt6 R\). The errors in (D17) change either expression by less than \(0.08R^2\). For \(6m(s_*)^2\partial_{\log p} J_c\), the first and second summands of the resulting dot product have the extra factors \((1-x_c^2)^{-1}\) and \((1-y_c^2/3)^{-1}\). Since \(|x_c|,|y_c|<10^{-3}\) by (D17), their total effect is less than \(0.001R^2\). Both the exact energy derivative and the exact oriented area are therefore positive throughout the tail. This gives the global sign result in combination with (D14).

**Exhaustion and rigidity.** Equal center energy now forces equal pole parameters for every closed profile. The matching condition is exactly \(y_c=0\), and every such zero gives a smooth solution by reflection. The exact cap at \(p=1\) is \((a,b)=(\sin t,\cos t)\), with \(X_c=(0,1)\). The homogeneous product at \(p=1/2\) has \(X_c=(1/3,0)\). The finite enclosure rules out intervening zeros, so \(\Theta(1/2)=0\). By (D13) the increasing phase tends to \(-\infty\) as \(p\downarrow0\). This proves the enumeration and (D10) for the entire sequence. At any match \(x_c\ne0\) by the uniqueness of the exact double-cone trajectory. Positivity of the energy and angle derivatives then gives both \(\partial_p x_c\ne0\) and \(\partial_p y_c\ne0\). The two cap curves have independent tangents under \((x,y)\mapsto(x,-y)\). The partial Lean lemma `ellipseDotBound` checks the radial dot-product inequality for semiaxis ratio at most \(8/5\) and angular speed at most two. [Lean verification](../Solution.lean) [not included]

In fact every nonconstant rotational solution has trivial normalized static linearized kernel modulo diffeomorphism. The angular argument already removes the nonradial modes. On each cap a radial variation in proper-distance gauge is uniquely determined by its pole-radius derivative. To see this, linearize the integral equations (D5) after the unit-pole rescaling. At fixed pole parameter the difference of two such smooth variations satisfies the homogeneous linearization of the contraction, of operator norm less than one on a short real interval. Thus the difference vanishes there and on the regular cap by ODE uniqueness. The moving center is a transverse \(D=0\) event, so linear matching now equates the two tangent vectors of the cap curves times their pole-radius derivatives. Independence forces both derivatives to vanish. The remaining coordinate change between proper-distance gauges is fixed by the center matching, yielding a pure gauge variation. This kernel statement concerns the static warped-product class on the base.


*[Omitted from this document: solution.md lines 6070–8480, volumes, spectra and further side results (not claimed).]*

## II.6 The LCF branch for n ≥ 4 and the dimension threshold (Theorem A, n ≥ 4)

*[solution.md, lines 8481–8888]*

## The locally conformally flat branch in higher dimensions

Write \(d=n-1\), \(D=d+2\), \(v=D-1\), \(h=v/2\), \(\kappa=2/d\), \(\alpha=d/D\) and \(\beta=2/D\). Take \(m=2,\lambda=D,\mu=1\). **In each fixed dimension \(n\ge8\) there are only finitely many closed nonconstant LCF profiles up to normalization and isometry**. The bound includes any profiles with unequal poles. The proof below does not require numerical information about an individual profile. In the oscillatory dimensions \(3\le n\le7\) an infinite sequence instead accumulates at zero pole radius. The topology argument above identifies the only possible quotients in all dimensions. Nienhaus and Wink analyze the two-round-sphere Einstein dynamical system, including its change of linear type and the ten-dimensional *total* space. They report numerical results on products in Remark 5.5. The distinction between collapsing the same sphere at both ends and collapsing opposite spheres matters for the static horizon problem. [Nienhaus and Wink, §§2–5](https://arxiv.org/abs/2303.04832) · [He–Petersen–Wylie, Theorem 1.5](https://arxiv.org/abs/1010.5488)

### A common cap equation

The total Einstein metric is \(dt^2+a^2\gamma_{S^d}+b^2\gamma_{S^2}\), with \(a=0,\ a'=1,\ b=p>0,\ b'=0\) at a marked pole. Put
\[
 A=a/\sqrt{d-1},\quad w=\log(A/b),\quad \rho=A^\alpha b^\beta,
 \quad d\eta=dt/\rho,\quad \xi=w_\eta,\quad z=\rho_t,
 \quad P=\alpha e^{-2\beta w}+\beta e^{2\alpha w}.
\]
The sphere equations are \((a'/a)'=(d-1)/a^2-D-(d a'/a+2b'/b)a'/a\) and the analogous equation for \(b\) with \(1/b^2\) in place of \((d-1)/a^2\). Subtraction, the normal Einstein equation and the Hamiltonian constraint give
\[
 \xi_\eta=-v z\xi+e^{-2\beta w}-e^{2\alpha w},\qquad
 z_\eta=-\rho^2-\alpha\beta\xi^2,\qquad v(z^2+\rho^2)=P+\alpha\beta\xi^2 .
\]
Set \(S^2=z^2+\rho^2\), \(e^s=\rho/(S+z)\), \(x=(e^{2w}-1)/(1+\kappa e^{2w})\), and \(y=\alpha\xi/S\). Then \(z/S=-\tanh s\), \(s_\eta=S(1+\kappa y^2)\), and the center of zero total mean curvature is always \(s=0\). Write \(F(x)=(1+x)(1-\kappa x)\). Direct differentiation gives the entire cap equation and its inverse:
\[
 \begin{split}
 x_s&=\frac{2F(x)y}{1+\kappa y^2},\qquad
 y_s=\frac{(v-\kappa y^2)(y\tanh s-x)}{1+\kappa y^2},\\
 t_s&=\frac{\operatorname{sech}s}{1+\kappa y^2},\quad
 a^2=\frac{(d-1)\operatorname{sech}^2s}{(v-\kappa y^2)(1-\kappa x)},\qquad
 b^2=\frac{\operatorname{sech}^2s}{(v-\kappa y^2)(1+x)} .                \tag{H1}
 \end{split}
\]
The forward and reverse equations follow also by substituting these inverse expressions into the two sphere and normal equations. The rectangle \(-1<x<1/\kappa,\ |y|<\sqrt{v/\kappa}\) is invariant on any finite time interval by uniqueness at its invariant faces. Consequently each initialized cap reaches its smooth center. Reversing normal distance there sends \((x,y)\) to \((x,-y)\).

For initialization let \(r=e^{2s}/q,\ q=p^2,\ x=-1+rA_1(r),\ y=1+rB_1(r)\). The smooth pole conditions give \(A_1(0)=a_0=4\alpha/(d-1)\), since \(t\sim2\alpha e^s\) and \(a/b\sim t/p\). With \(c=(qr-1)/(qr+1)\) and \(G=(v-\kappa y^2)/(1+\kappa y^2)\), substitution gives
\[
 \begin{split}
 A_1'&=A_1\,[B_1(1-\kappa y)-\kappa A_1 y]/(1+\kappa y^2),\\
 (2r\partial_r+d+1)B_1&=G\,[2q/(1+qr)-A_1]+(d-1+Gc)B_1 .        \tag{H2}
 \end{split}
\]
In particular \(B_1(0)=(d-1)(2q-a_0)/(d+1)\). Integration of the first equation and the inverse \(H(r)\mapsto\int_0^1 t^dH(rt^2)dt\) in the second give an analytic contraction on a sufficiently small complex disk, locally uniformly in \(q\). Indeed the sup-norm Lipschitz constants in the first row tend to zero with its radius, and the sole surviving second-row coefficient has magnitude \((d-1)/(d+1)<1\). Choose closed neighborhoods of the constant inputs with radii first fixed at \(q=q_0\) and then shrink the disk and parameter neighborhood. This gives the fixed point and uniqueness also for bounded continuous pole data on a real interval. The inverse formulas in (H1) give a smooth pole from that solution: \(t\) is odd in \(e^s\), \(a/t\) and \(b\) are even analytic with limits one and \(p\). This proves that the regular-singular initialization gives exactly the required caps.

Writing \(X=(x,y)\), the analytic center curve \(C(p)=X(0;p)\) is an injective immersion on \((0,\infty)\). Equal centers imply equal solutions backwards and \(e^{-2s}(1+x)\to a_0/p^2\) identifies the pole. Its logarithmic derivative in the \(x\) slot at fixed sufficiently negative \(s\) is \(-2a_0 e^{2s}/p^2+O_p(e^{4s})\ne0\) by (H2). The regular flow to the center is locally a diffeomorphism. The origin itself is never attained by uniqueness. Define
\[
 J=\log P-\log(1-\kappa y^2/v),\qquad
 P=(1+x)^{-\beta}(1-\kappa x)^{-\alpha}.
\]
It is nonnegative with compact sublevels in the rectangle and vanishes exactly at the origin. Equation (H1) gives \(J_s=2\kappa y^2\tanh s/(1+\kappa y^2)\).

In the shifted time \(t_1=s-\log p\), data on a fixed finite section depend analytically on \(p^2\) down to zero, by (H2) and continuation in (H1) using \(c=(p^2e^{2t_1}-1)/(p^2e^{2t_1}+1)\). The limiting trajectory \(X_0(t_1)\) solves (H1) with \(\tanh s\) replaced by \(-1\). Its strictly dissipated energy gives \(\int^\infty y^2dt_1<\infty\). All forward time translates on compact intervals have subsequential smooth limits in the rectangle by compactness of a sublevel. The limit has \(y=0\) identically, hence \(x=0\) from its equation. Thus \(X_0\to0\). On any positive-\(p\) cap the energy decreases from a fixed shifted section to its center. First making the limiting section energy small and then sending \(p\) to zero shows \(C(p)\to0\).

All closed profiles have \(p\le1\). Indeed \(R_g\ge n(n-1)\lambda/(n+1)\) and (3) gives \(R_g=(n-2)\lambda+2(1-|db|^2)/b^2\), hence \(b^2\le(n+1)/\lambda=1\). A pair of poles matches precisely when \(C(p)\) is the reflection of \(C(q)\), and each marked pole has at most one partner. No matched parameter accumulates in \((0,\infty)\): its partners would be bounded, and could not approach zero since the origin is not a center. As in the three-dimensional analytic curve argument, accumulating intersections force coincidence of the two local analytic germs. The set of parameters having coincident matched germs is open and is closed in \((0,\infty)\) by the same compactness of partners. It cannot be all of \((0,\infty)\) by the bound \(p\le1\). Thus the only possible accumulation of distinct matches requires **both** poles to tend to zero. [He–Petersen–Wylie, Proposition 5.4 and Remark 5.5](https://arxiv.org/abs/1010.5488)

### Finiteness from dimension eight onward

For \(d\ge7\), the zero-constant cap lies strictly in the wedge
\[
                  -1<x<0,\qquad 0<y<-2x .                       \tag{H3}
\]
It starts inside at \((-1,1)\). At \(y=0\), \(y_s=-v x>0\); at \(y=-2x\), the derivative of \(y+2x\) has the sign of
\[
           x\{v-8-8(1-\kappa)x+4\kappa x^2\}<0 .
\]
The remaining corner at the origin cannot be reached in finite time. This wedge distinguishes which incoming eigenspace actually occurs in the nonlinear cap. The Lean lemmas `coneWedgeInward` and `criticalJordanLoss` check this strict boundary sign and the strict sign in (H6). [Lean proofs](../Solution.lean) [not included]

The linearization about zero is \(A(s)=\left(\begin{smallmatrix}0&2\\-v&v\tanh s\end{smallmatrix}\right)\), with \(A_-=A(-\infty)\); the nonlinear remainder \(N\) is \(O_d(|X|^2)\) uniformly for \(s\le0\). First take \(d\ge8\), and put \(\gamma=\sqrt{h^2-2v}>0\), \(a_-=h-\gamma\), \(a_+=h+\gamma\). The slower eigenvector is \(e_-=(1,-a_-/2)\). Its coefficient in the spectral decomposition is \(\ell(X)=(2y+a_+x)/(a_+-a_-)\). Since \(a_+>4\), (H3) gives \(\ell(X_0)<0\) and \(|X_0|\le C_d|\ell(X_0)|\). The equation \(\ell'=-a_-\ell+O_d(|\ell|^2)\) first gives exponential decay, then integration of \((\log|\ell|)'\) gives
\[
                  e^{a_-T}\ell(X_0(T))\longrightarrow b_d<0 .   \tag{H4}
\]

Let \(\Phi(s,t)\) denote the linear evolution. For \(t\le s\le0\), \(\|\Phi(s,t)\|\le C_de^{-a_-(s-t)}\). This follows from the constant semigroup bound, variation of constants and Gronwall, since \(\|A(s)-A_-\|\) is integrable at \(-\infty\). Moreover
\[
       e^{-a_- t}\Phi(s,t)\longrightarrow \Psi(s)\ell,
       \qquad \Psi(s)=e^{-a_- s}(e_-+O_d(e^{2s}))\quad(s\to-\infty).
\]
For details, cut the linear evolution at \(-R\). From \(t\le-R\) to \(-R\), replacing \(A\) by \(A_-\) changes the evolution by at most \(C_de^{-a_-(-R-t)}e^{-2R}\), by Duhamel. After multiplication by \(e^{-a_-t}\) and propagation to fixed \(s\ge-R\) the error is at most \(C_d e^{-a_-s}e^{-2R}\). The constant evolution after normalization tends at \(-R\) to \(e^{a_-R}e_-\ell\), proving convergence by the Cauchy criterion. Cutting instead at \(s\) itself gives the incoming asymptotic. The limits at different \(s\) solve the linear equation by the composition law.

Take \(t=\log p+T\), and write \(X_*=X(t;p)\). For small \(|X_*|\), Duhamel with the quadratic remainder gives \(X(0;p)=\Phi(0,t)X_*+O_d(e^{a_-t}|X_*|^2)\), uniformly in \(t\le0\). A bootstrap with envelope \(2C_d e^{-a_-(s-t)}|X_*|\) proves this estimate since its extra exponential factor is integrable. Divide by \(p^{a_-}\), first take \(p\downarrow0\) at fixed \(T\), then let \(T\to\infty\), using (H4) and \(|X_0|\le C_d|\ell|\). It follows that \(C(p)/p^{a_-}\to b_d\Psi(0)\).

The second component of \(\Psi(0)\) is nonzero. Put \(x=\cosh^h(s)V\) in the linear equation. Its incoming solution satisfies \(V\sim c e^{\gamma s}\) as \(s\to-\infty\), \(c\ne0\), and
\[
  -V''-h(h+1)\operatorname{sech}^2s\,V=-\gamma^2 V.            \tag{H5}
\]
Its derivative at zero is twice the second component in question. If that derivative vanished, even reflection would give a nonzero square-integrable even solution on the full line. To exclude it write \(H_j=-\partial_s^2-j(j+1)\operatorname{sech}^2s\) and \(L_j=\partial_s+j\tanh s\). Then \(H_j=L_j^*L_j-j^2\) and \(H_{j-1}L_j=L_j H_j\). Applying \(L_h,L_{h-1},L_{h-2}\) successively gives an odd decaying eigenfunction of \(H_{h-3}\) of the same eigenvalue. No step kills the state, since that would require \(\gamma\in\{h,h-1,h-2\}\), whereas \(2<h-\gamma\le3\) for \(d\ge8\). The asymptotics and equation give decay of the derivatives used in the integrations. If \(h-\gamma<3\), the eigenvalue is below \(-(h-3)^2\), contradicting factorization. At equality the third state must be a multiple of \(\operatorname{sech}^{h-3}s\) by the kernel of \(L_{h-3}\); its odd parity rules that out. For the integer dimensions considered here the sign is always negative. At \(d=8\), \(h=9/2,\gamma=3/2\), an incoming solution of (H5) with positive leading coefficient is \(V=\operatorname{sech}^{3/2}s\,(12\tanh s-32\tanh^3s)\). Its derivative at zero is 12. The normalized incoming linear solution and its center derivative depend continuously on real \(d>7\): on every compact subinterval the spectral gap is bounded below, the constant semigroup bound is uniform, and the \(O(e^{-2R})\) approximation above is uniform in \(d\). The same factorization excludes a zero derivative for all real \(d\ge8\). Consequently the derivative is positive for every \(d\ge8\), and (H4) gives \(\lim_{p\downarrow0}p^{-a_-}y(0;p)<0\).

For the borderline \(d=7\) the root is double and \(h=4\). On the zero-constant cap write \(r_1=-y/x\in(0,2)\), \(z_1=4x+2y<0\). Its exact equation is
\[
 (1+\kappa y^2)(z_1'+4z_1)
 =-\frac{4r_1x^2}{7}\{10+(5r_1^2-9r_1-4)x\}<0 .                \tag{H6}
\]
The quadratic in parentheses multiplying \(x\) is negative on \([0,2]\). Thus \(e^{4T}z_1(T)\) decreases strictly and has a finite limit \(b_7<0\). For finiteness, the constant semigroup has norm at most \(C(1+t)e^{-4t}\le C'e^{-7t/2}\) in forward time. On a sufficiently late tail the nonlinear remainder is at most \(\epsilon |X_0|\); Duhamel and Gronwall then give \(|X_0(T)|\le C''e^{-3T}\). The right side of (H6) is \(O(|X_0|^2)\), which proves integrability after multiplication by \(e^{4T}\).

Here \(m(s)=\cosh^4s\), \(V=x/m\) in the linear flow satisfies \(V''+20\operatorname{sech}^2s\,V=0\). Two exact solutions are
\[
 P_4=(35z^4-30z^2+3)/8,\qquad Q_4=sP_4-35z^3/8+55z/24,
 \qquad z=\tanh s .
\]
Their Wronskian is one. Their fundamental matrix gives \(\|\Phi(s,t)\|\le C(1+s-t)m(s)/m(t)\) for \(t\le s\le0\): in its entries the terms linear in \(s,t\) combine into \(s-t\), with bounded coefficients from the polynomials and their derivatives. The changes between \((V,V')\) and \(X/m\) are uniformly bounded with bounded inverses. For the nonlinear cap the same estimate with a factor \(2C|X_*|\) bounds \(|X(s)|\) for small \(|X_*|\). Indeed in the quadratic Duhamel integral factor out \((1+s-t)m(s)/m(t)\) and bound the remaining integral by \(\int_t^0(1+\tau-t)^2m(\tau)/m(t)d\tau\le16\int_0^\infty(1+b)^2e^{-4b}db\).

To extract the smaller second component at the center put \(B=(2y-4\tanh(s)x)/m\) and \(W=P_4B-P_4'V\) on the nonlinear cap. The linear terms cancel, leaving \(W'=[P_4(2N_2-4\tanh(s)N_1)-P_4'N_1]/m\). The preceding estimate integrates to \(|W(0)-W(t)|\le C|X_*|^2/m(t)\). At \(t=\log p+T\), \(p^{-4}/m(t)\to16e^{4T}\) and \((P_4,P_4')\to(1,0)\). At zero \(W(0)=2P_4(0)y(0;p)\). Dividing by \(p^4\) and taking the same two successive limits now gives
\[
            \lim_{p\downarrow0}p^{-4}y(0;p)=\frac{16b_7}{2P_4(0)}<0 .    \tag{H7}
\]
The nonlinear error vanishes in the second limit since \(e^{4T}|X_0(T)|^2\to0\). In each dimension \(d\ge7\), two sufficiently small caps therefore cannot match: their nonzero center \(y\)-coordinates have the same sign and a match reverses that sign. The preceding compact-parameter discreteness argument proves the claimed finiteness, including every possible asymmetric match.

[Independent symbolic and physical-distance checks](check_dimension.py)

### Exhaustion in the oscillatory dimensions

For each \(3\le n\le7\) the nonconstant closed LCF solutions, up to scale and isometry, are **one sequence on \(S^n\) and its antipodal quotients**. Each member is symmetric across its middle and each radial match is transverse. To specify the parameters use \(\Theta(p)=\arg(x(0;p)+iy(0;p))\), continuously lifted from the principal argument at \(p=1\). Then \(\Theta(p_j)=-j\pi\) has exactly one solution for each \(j=1,2,\ldots\), giving the full list on the simply connected cover. The homogeneous product is the root at index zero, \(p_0=1/\sqrt D\). Set
\[
    \sigma=\tfrac12\sqrt{(d+1)(7-d)},\qquad r_d=e^{-\pi/\sigma}.
\]
Then \(p_{j+1}/p_j\to r_d\). The earlier proof covers \(d=2\); here we prove the assertions for \(3\le d\le6\). The finite enclosures cover the stated compact interval and the input to the uniform small-pole estimate.

The small-pole linear analysis of (D12)–(D13) applies with scalar part \(-h\) for \(A_-\), angular speed \(\sigma\), and nonlinear remainder \(O_d(|X|^2)\). More explicitly put \(L(x,y)=(\sigma x,hx+2y)\); then \(L(-A_-)L^{-1}=hI+\sigma J_0\), with \(J_0\) the positive quarter-turn. For the limiting autonomous cap \((\log|LX_0|)'=-h+O_d(|X_0|)\); as before this implies exponential decay and then upper and positive lower bounds for \(e^{hT}|LX_0(T)|\). Integrating \((e^{-A_-T}X_0)'\) yields a nonzero limit \(b\). The linear center transfer has an invertible limit \(P_*=\lim_{t\to-\infty}\Phi(0,t)e^{A_-t}\) with positive determinant: the conjugated difference \(e^{-A_-t}(A(t)-A_-)e^{A_-t}\) is \(O_d(e^{2t})\). Define \(Z=\partial_{\log p}X\) at fixed \(s\); at shifted section \(t=\log p+T\), \((X,Z)=(X_0(T),-X_0'(T))+O_T(p^2)\) by analytic pole dependence. In the linear flow \(x=mV,\ m=\cosh^h s\), gives
\[
 V''+k_s V=0,\qquad k_s=\sigma^2+h(h+1)\operatorname{sech}^2s .       \tag{H8}
\]
The energy estimate from (D13) gives \(\|\Phi(s,t)\|\le C_d m(s)/m(t)\). For a quadratic remainder, the errors in transferring \(X,Z\) are respectively \(O_d(m(s)|X(t)|^2/m(t))\) and \(O_d(m(s)|X(t)||Z(t)|/m(t))\), by Duhamel and \(\int_t^0m(s)/m(t)ds\le\log2+1/h\). The integral bound follows from \(m(s)/m(t)\le\min\{1,2^h e^{-h(s-t)}\}\). After division at the center by \(p^h\), these errors tend to zero in the successive limits \(p\downarrow0\), \(T\to\infty\) since \(e^{hT}|X_0(T)|^2\to0\). Thus
\[
   C(p)=P_*e^{-A_-\log p}b+o(p^h),\qquad
   \partial_{\log p}C(p)=-P_*e^{-A_-\log p}A_-b+o(p^h) .        \tag{H9}
\]
Its second component divided by \(p^h\) is a nonzero sinusoid in \(\sigma\log p\) plus an error tending to zero with its logarithmic derivative. This gives the spacing once the following global matching criteria are verified.

**The finite parameter calculation.** On every closed parameter cell covering \(2^{-18}\le p\le1\) the validated enclosures prove
\[
  \kappa^{-1}\partial_{\log p}J(C(p))> |C(p)|^2/16,\qquad
  \det(C(p),\partial_{\log p} C(p))>|C(p)|^2/16 .                \tag{H10}
\]
They also verify \(x>0\) or \(y>0\) at the center for \(p\ge1/4\). The round total sphere at \(p=1\) and the homogeneous product at \(p_0\) have centers \(((\kappa-1)/2,1/\sqrt\kappa)\) and \((1/v,0)\) respectively, directly by (H1) or their elementary radii. The quadrant condition identifies \(\Theta(p_0)=0\).

Here is the inclusion algorithm, also used for the dimension-eight computation below. For each certified \(3\le d\le24\), \(|q|\le2\), on the complex pole disk \(|r|\le R=1/128\) one has \(|A_1-a_0|\le1/2, |B_1|\le6\). In detail, put \(A=a_0+1/2,\ b_0=6,\ e=\kappa(2b_0 R+b_0^2R^2),\ l=1+\kappa-e,\ \delta=(v+1)e/[(1+\kappa)l]\). On the proposed bounds \(l>0,\ |G-(d-1)|\le\delta\). The two integrals in (H2) bound \(|A_1-a_0|,|B_1|\) by
\[
 R A[b_0(1-\kappa+\kappa b_0 R)+\kappa A(1+b_0R)]/l,
 \quad \frac{(d-1+\delta)[4/(1-2R)+A]+b_0[\delta+(d-1+\delta)4R/(1-2R)]}{d+1} .
\]
The driver checks these are strictly below \(1/2,6\), respectively. The contraction at the origin and the same continuation argument as for (D16) prove the bidisk enclosure.

At the starting time \(s_0=-(5+j)\log2\) in octave \(j-1\le-\log_2 p\le j\), the driver computes the \(r\)-series through degree \(N=18\) as exact rational polynomials in \(q\), and substitutes them back into both undivided equations coefficient by coefficient. The tail in either state component is at most \(e_0=6r_\max\tau^N/(1-\tau)\), \(\tau=128r_\max<1\), by Cauchy on the pole disk. For \(Z\) use \(2q\partial_q-2r\partial_r\). Cauchy on a \(q\)-circle of radius \(1/2\) around each \(0\le q\le1\), and summing the weighted geometric series for \(r\partial_r\), bound the derivative tail by \(2e_0[2+N+1+\tau/(1-\tau)]\). Because the coefficient of \(r^i\) has \(q\)-degree at most \(i\) (checked for every retained coefficient), substituting \(r=e^{2s_0}/q\) turns the truncation into an ordinary polynomial in \(w_1=1/q\). Translate and rescale its argument to \(w_1=w_c+\Delta\theta,\ |\theta|\le1\), covering the entire cell. Use \(-2w_1\partial_{w_1}\) on the truncation for \(Z\). Keep through degree three in \(\theta\) and enclose the sum of the absolute discarded coefficients plus the pole tail in the initial errors.

At each fixed time step the representative of each of the four components is a cubic in the *same* parameter \(\theta\). For addition or multiplication of interval-coefficient polynomials with absolute remainders, retain all coefficients through degree three. Add the absolute sum of the omitted product terms to the new remainder, together with the input remainder of each factor times an upper bound for the absolute value of the other. For a positive polynomial enclosure \(U\), form the truncated reciprocal \(T\) recursively in powers of \(\theta\), then enclose its additional error by \(\sup|1-UT|/\inf U\) with verified positive denominator. Thus each operation encloses its continuum of exact values. On a step, use this polynomial arithmetic for the time Taylor coefficients of the representative with its first jet, multiplying the equations by \(1+\kappa y^2\) as in (D11). Use the ordinary interval Taylor coefficient of order one higher, on the validated representative Picard box, for the time Taylor remainder. After evaluating at the end of the step, move the absolute coefficient rounding widths and the uniform polynomial remainders into the two Euclidean error radii for \(X,Z\). This reinitializes point coefficients for the next step while keeping the dependence on \(\theta\). The ordinary Picard inclusion, logarithmic norm and cross-derivative estimates are those proved after (D16) with the Jacobian and Hessians of (H1); the independent symbolic script checks all their entries. The pole error norm uses \((2x,3x/2+2y)\). When it switches to \(L\), inflate the radii by the Frobenius bound for the change-of-basis matrix. For the late repeated-root case take 1 in place of \(\sigma\) in this coordinate change. Rectangles at the end of each parameter cell give (H10) by interval evaluation. The comparisons and the strictly covering recursive bisection are in the driver. [Dimension certificate](dimension_certificate.py) · [Polynomial remainders](parameter_flow.hpp) · [Time integrator](shape_flow.cpp) · [Independent algebra and quadrature](check_dimension.py)

**Uniform continuation for arbitrarily small poles.** When \(p\le2^{-18}\), set \(t=\log(1024p)\). Integrate the regular starting series and the first variational equation to this fixed *shifted* time, enclosing \(q\in[0,2^{-36}]\) simultaneously as in (D15). Each compared point follows the same \(c=\tanh s\) as its representative. The enclosure gives \(0<R_*=|LX(t)|<10^{-6}\) and \(\delta_*=|L(Z(t)+A_-X(t))|/R_*<1/40\) in all four dimensions. The auxiliary coordinate \(B_s(x,y)=(\sqrt{k_s}\,x,2y-h\tanh(s)x)\) represents the energy of (H8) after division by \(m(s)\). Its transfer from \(r\) to \(s\) has norm at most \(K m(s)/m(r)\), \(K=\sqrt{(2v+h)/\sigma^2}\), by monotonicity of the energy and of the energy divided by \(k_s\). At the input \(1+\tanh t\le1/32768\), giving \(\|B_t L^{-1}-I\|<0.001\) from its two nonzero difference entries. At the center put \(H(x,y)=(\sqrt{2v}\,x,2y)\). The ratio \(|H X|/|B_0 X|\) lies in \([\sqrt{4/5},1]\). Hence \(T=m(t)H\Phi(0,t)L^{-1}\) has singular values between \(l_0=0.89\) and \(u_0=1.001K\) and positive determinant. Throughout the interval the Frobenius estimates give \(\|B_s\|<5,\ \|B_s^{-1}\|<1.61\).

For \(|X|\le0.01\) the nonlinear remainder has \(|N|\le2|X|^2,\ \|DN\|\le4|X|\). Its entries are \(2y[(1-\kappa)x-\kappa(x^2+y^2)]/(1+\kappa y^2)\) and \(-\kappa(v+1)y^2(cy-x)/(1+\kappa y^2)\). The first quadratic numerator has size at most \(|X|^2\) and gradient at most \(2|X|\). The two cubic numerators together have size at most \((2+4\sqrt2)|X|^3\) and gradient norm at most \((6+12\sqrt2)|X|^2\); differentiating the reciprocal adds at most \(2|X|\) times the sum of the numerator bounds. These give the stated estimates, also for \(d=7\).

Write \(b_s=m(s)/m(t)\) and \(R_Z=|LZ(t)|\). In the bootstrap \(|B_sX|\le4b_s R_*,\ |B_s Z|\le4b_sR_Z\), the Duhamel errors divided by \(b_s\) are bounded by \(1900R_*^2\) and \(3700R_*R_Z\) respectively. For example the second coefficient is bounded by \(5K\cdot4(4\sup\|B_s^{-1}\|)^2\int_t^0 b_s ds\); the driver checks the bounds individually. The input linear terms are bounded by \(1.001K\) times their radii, and the strict bootstrap and smallness conditions are checked there. With \(W=L X(t)\), this gives
\[
 m(t)HC(p)=TW+e,\quad m(t)H\partial_{\log p}C(p)=T(hI+\sigma J_0)W+e',
\]
where \(|e|/R_*\le1900 R_*=:e_x\) and \(|e'|/R_*\le u_0\delta_*+3700R_*(\sqrt{2v}+\delta_*)=:e_z\). For the main terms the dot product divided by \(R_*^2\) is at least \(l_0^2[h-\sigma(u_0/l_0-l_0/u_0)/2]\), by the ellipse bound of (D17); the determinant divided by \(R_*^2\) is at least \(\sigma l_0^2\). The errors change either bound by at most \(u_0e_z+u_0\sqrt{2v}\,e_x+e_xe_z\). For the exact energy derivative the two dot-product weights are \(1/F(x_c)\) and \(1/(1-\kappa y_c^2/v)\). Both differ from one by less than \(0.001\), since the center norm is bounded by \((u_0+e_x)R_*<10^{-4}\). The corresponding additional error bound is \(0.001(u_0+e_x)(u_0\sqrt{2v}+e_z)\). The driver checks strictly positive margins for both slopes using these explicit formulas.

Thus the center energy and angle increase on the full interval. Equal energy forces equal pole radii at a match, and then the sole closing equation is \(y(0;p)=0\). Reflection constructs a closed solution at every such parameter. By (H9) the increasing lifted angle tends to \(-\infty\); (H10) and the exact homogeneous center fix the enumeration. At the roots the positive energy and angle slopes respectively make both components of the derivative nonzero, proving transversality. Reflection allows the free antipodal quotient in every dimension here, and the earlier pole permutation argument excludes all further closed LCF quotients.

### The critical horizon dimension eight

**At \(n=8\) every closed LCF horizon has constant potential.** In this case \(d=7\) and we use \(J_0^{\rm prod}=J(1/v,0)\) for the homogeneous center energy. In the finite range \(2^{-18}\le p\le1\) the same polynomial cap enclosures establish the following signs. Write \(e=-\log_2p\). For \(e\le3/2\) they give \(y>0,\ J>J_0^{\rm prod}\); for \(e\ge27/16\) they give \(y<0,\ J<J_0^{\rm prod}\). On the entire intervening closed interval they give \(\partial_{\log p}y>0,\ \partial_{\log p}J>0\). The exact homogeneous root \(p_0=1/3\) belongs to that interval, so the same sign division occurs on its two sides. The dyadic split respects both endpoints.

There is a quantitative continuation of (H7) for the entire tail. At \(t=\log(1024p)\) let \(R=|X(t)|\), \(D_*=P_4(2y-4\tanh(t)x)-P'_4 x\). In the notation of (H7), \(D_*=m(t)W(t)\). The certified input gives \(J(X(t))<J_0^{\rm prod}\) and
\[
                  D_*+18(1040)^2(13/2)R^2<0 .                   \tag{H11}
\]
For the explicit error constant, writing \(Q_4=sP_4+B\), the bounds on \(|P_4|,|P'_4|,|B|,|B'|\) are \(1,3,3,4\) respectively, checked by rational Bernstein coefficients. The determinant-one matrix \(\left(\begin{smallmatrix}P_4&B\\P'_4&P_4+B'\end{smallmatrix}\right)\) and its inverse have norms below 7. The true fundamental matrix for \((V,V')\) is its product with \(\left(\begin{smallmatrix}1&s\\0&1\end{smallmatrix}\right)\), yielding transfer norm at most \(49(1+s-t)\). Converting to \(X\) adds the factor \(m(s)/m(t)\) and norm factors at most \(\sqrt{21},\sqrt{21}/2\). Their product with 49 is below 520. In the bootstrap \(|X(s)|\le1040(1+s-t)b_s R\), \(b_s=m(s)/m(t)\), we have \(\int_t^0(1+s-t)^2 b_s ds\le13/2\). Also \((1+s-t)b_s<4\), by splitting at \(s-t=\log2\). The driver verifies \(4(1040)R<0.01\) and \(2(1040)^2(13/2)R<1\). The quadratic Duhamel contribution is therefore strictly smaller than the linear allowance \(520(1+s-t)b_s R\), proving the bootstrap. The Wronskian derivative above is bounded by \(18|X(s)|^2/m(s)\). Equation (H11) implies \(W(0)<0\) and hence \(y(0;p)<0\) on the entire tail. Energy decreases from its already small input to the center. Thus a pole below \(p_0\) and one above have unequal energies, and two poles on the same side have center \(y\)-coordinates of the same strict sign. Reflection leaves only \(p=q=p_0\), the homogeneous product. This proves the obstruction for all smooth LCF profiles. A connected closed LCF solution in dimension eight is therefore a round spherical space form of sectional curvature \(\lambda/7\) with \(X=0\). The Euler characteristic of its round sphere cover is two, so the deck group has order one or two. A free orthogonal involution has only the eigenvalue \(-1\), giving exactly the round \(S^8\) and its standard antipodal quotient. It confirms the absence of a further closed profile for the \(S^8\times S^2\) case of the numerical comparison in Nienhaus–Wink. Their product candidate is \(S^3\times S^7\), with a noncollapsing seven-dimensional fiber. Their ten-sphere Einstein metrics have opposite sphere factors collapsing at their ends. [Nienhaus–Wink, Remark 5.5](https://arxiv.org/abs/2303.04832)

The covering counts are listed by horizon dimension. For dimensions four through seven the two runs use time Taylor orders 10 and 12 with 16 and 24 steps per \(\log 2\), respectively. For dimension eight the orders are 12 and 14 with 24 and 32 steps. The finite-interval parameter model has degree three in both runs. Each run also checks both exact center values and compares its four center components against a point integration away from those exact profiles. In dimension eight both runs enclose the transformed input Wronskian in \((-9.4,-8.6)\times10^{-12}\), with the outer error below \(1.965\times10^{-12}\). These signs are strict for all the covered inputs.

| Horizon dimension | Default closed cells | Refined closed cells |
| ---: | ---: | ---: |
| 4 | 142 | 142 |
| 5 | 142 | 142 |
| 6 | 266 | 259 |
| 7 | 507 | 499 |
| 8 | 831 | 799 |

An independent 240-bit proper-distance calculation at the critical cutoff returned \(y=-4.4041372928579165\times10^{-20}\) at \(p=2^{-18}\). It resolved opposite signs of both \(y\) and the energy difference at \(p=1/3\pm2^{-40}\). Two Taylor orders and step sizes agreed to an absolute \(10^{-33}\) at all six test parameters. The integration uses the physical logarithmic radius derivatives and takes midpoints after steps. The point comparisons supplement the uniform interval proof. At the same cutoff and at half that radius, the physical-distance solver also differentiates the two center coordinates for \(d=6\) with independent logarithmic parameter increments. The energy slope divided by \(\kappa |C|^2\) is respectively \(1.91238509,2.62422119\); the angle slope is \(1.30380630,2.13037202\). For \(d=16\) the center velocities are \(-5.54458037\times10^{-13},-1.11399034\times10^{-13}\), with negative energy differences at both points. These checks cross the finite-interval boundary in the extreme oscillatory and distinct-root dimensions. [Independent critical-distance program](check_critical_distance.py)

### Higher dimensions with distinct real roots

**For each \(9\le n\le25\) every closed LCF horizon has constant potential.** The finite-parameter part again encloses both center coordinates and both logarithmic derivatives by (H1)–(H2). Let \(e=-\log_2 p\), \(e_0=\tfrac12\log_2(d+2)\), \(j=\lfloor16e_0\rfloor\). On \([0,(j-1)/16]\) the certificate gives \(y>0,\ J>J_0^{\rm prod}\), and on \([(j+2)/16,18]\) it gives \(y<0,\ J<J_0^{\rm prod}\). On the intervening closed interval it gives strict positivity of both \(\partial_{\log p}y\) and \(\partial_{\log p}J\). Since the homogeneous center at \(p=1/\sqrt{d+2}\) is exact, these inequalities separate all finite-parameter caps on opposite sides of that pole. The small-pole argument below also works with distinct real indicial roots when their difference is an integer.

Write \(c=\tanh s,\ L=\log 8\). For every integer \(d\ge8\) and every cap up to \(s=-L\) there is an invariant region and a direct amplitude bound
\[
 -1<x<0,\qquad 1<r=-y/x<2,\qquad
 0<-x(s)\le\frac{(d-1)p^2}{4}e^{-2s}.                            \tag{H13}
\]
Indeed the numerator of \(r_s\), with denominator \(1+\kappa r^2x^2\), is
\((v-\kappa r^2x^2)(1+cr)+2F(x)r^2\). Expansion (H2) gives \(r>1\) just inside the pole since \(A_1(0)+B_1(0)>0\). At \(r=1\) the numerator is positive. At \(r=2,c=-1\) it is \(-v+8+8(1-\kappa)x-4\kappa x^2\le-v+8\). Increasing \(c\) to \(-63/65\) adds at most \(4v/65<v-8\) for \(v\ge9\). Finite-time arrival at \(x=0\) would give the excluded constant origin. Put \(a=-x\). On this region \(r/(1+\kappa r^2 a^2)\) increases with \(r\), since \(4\kappa\le1\). Thus
\[
 \frac{d}{ds}\log\frac{a}{(1-a)(1+\kappa a)}\le-2,
 \qquad
 \frac{d}{da}\log\frac{a}{(1-a)(1+\kappa a)}
  =\frac{1+\kappa a^2}{a(1-a)(1+\kappa a)} .
\]
At the pole the limit of \(e^{2s}a/F(-a)\) equals \(p^2/[(1+\kappa)a_0]=(d-1)p^2/4\). Since \(F(-a)\le1\), this proves (H13).

At \(s=-L\) set \(A=-x(-L)>0\). For \(p\le2^{-18}\), \(A\le A_*:=16(d-1)2^{-36}\). The center energy is no larger than \(J(-L)\le2\kappa A^2<J_0^{\rm prod}\). For the first inequality on the input use \(J_x=\kappa x/F(x)\), \(|y|\le2A\), \(-\log(1-t)\le2t\) for \(0\le t\le1/2\), and \(F(x)>1/2\) there. Throughout \([-L,0]\) one has \(|X|^2\le(5+2v)A^2\). In fact as long as \(|x|,|y|\le0.1\), \(F(x)\le5/4\), so the two nonnegative energy terms respectively bound \(2\kappa x^2/5\) and \(\kappa y^2/v\) from below. Energy dissipation and \(\sqrt{5+2v}A_*<0.01\) close this estimate by continuity. Write \(X'=A(s)X+N\) with the linearization displayed before (H4). For these small states \(|N_1|,|N_2|\le2|X|^2\). This follows from the two explicit remainders in the proof of (H10), using \(\kappa(v+1)\le5/2\).

Let \(E(0)=1,E'(0)=0\) solve \(E''-v\tanh(s)E'+2vE=0\). Put \(m_0(s)=\cosh^v s\), \(P=E/m_0\). Then \(P(-\theta)\) satisfies
\[
  P_{\theta\theta}+v\tanh\theta\,P_\theta+
                      v(2+\operatorname{sech}^2\theta)P=0 .
\]
Its energy \(P_\theta^2+v(2+\operatorname{sech}^2\theta)P^2\) decreases for \(\theta\ge0\). Hence \(|P|\le\sqrt{3/2}\), \(|E'|/m_0\le\sqrt{3v}+v\sqrt{3/2}\). For the nonlinear shape flow set \(W=(2Ey-E'x)/m_0\). Direct differentiation gives \(W'=(2EN_2-E'N_1)/m_0\), and \(W(0)=2y(0)\). The input value divided by \(A\) is \(2rP(-L)+E'(-L)/m_0(-L)\). The error in transporting this quantity to the center is at most
\[
 \frac{|W(0)-W(-L)|}{A}
 \le 2L(5+2v)\big[(v+2)\sqrt{3/2}+\sqrt{3v}\big]A_* .             \tag{H14}
\]

Only a single evaluation of an even linear solution is needed in each dimension. In \(z=\sinh s\) its equation is \((1+z^2)E_{zz}-dzE_z+2vE=0\), where the coefficient \(d z\) denotes the product of the dimension parameter and \(z\). Hence
\[
 E={}_2F_1(-a_-/2,-a_+/2;1/2;-z^2),\qquad a_\pm=h\pm\sqrt{h^2-2v}.
\]
The hypergeometric differential equation and the even initial conditions verify the formula. At the entrance \(z=-63/16\), \(\cosh s=65/16\). For \(d=8\) it reduces to \(1-9z^2+3z^4+z^6/5\). For every \(8\le d\le24\) the Arb evaluations give \(P(-L)>0\) and \(4P(-L)+E'(-L)/m_0(-L)<-0.00378\), while the right side of (H14) is below \(0.000052\). Thus every smaller pole has \(y(0)<0,\ J<J_0^{\rm prod}\). The center reflection and the strict finite-range signs leave only the homogeneous match, including when the two input pole radii are allowed to differ. The closed connected trivial LCF solutions are precisely the positive round spherical space forms. In an even dimension the Euler characteristic argument following (H11) leaves only the sphere and its standard antipodal quotient.

The numerical constants in this paragraph are strict uniform bounds for the seventeen listed dimensions. For $d=8,\ldots,24$ the default finite-parameter cover used respectively 297, 183, 185, 189, 196, 202, 211, 215, 222, 279, 347, 357, 364, 371, 379, 592 and 982 closed intervals. A separate finer mesh checks the same conclusions. The driver also verifies individual margins, and the transcript records each octave count. An independent integration of the damped adjoint checks both the value and derivative used in (H14). Proper-distance integration at three different pole parameters in each dimension checks the finite-parameter signs. These last point tests supplement the interval proof. [Interval certificate](dimension_certificate.py) · [Independent symbolic and physical checks](check_dimension.py) · [Verification transcript](verification.txt) [not included]

### Rigidity in all sufficiently large dimensions

**There is an integer \(N\) such that every connected closed LCF static horizon of dimension \(n\ge N\) has constant potential and is a positive round spherical space form. Across all dimensions \(n\ge8\) together there are at most finitely many nonconstant closed LCF profiles, up to isometry and the two scale freedoms.** The dimension threshold in this argument is qualitative. The preceding certificates exclude every \(8\le n\le25\) individually. The direct comparison (H22)–(H27) below gives the full threshold. The limiting arguments in this section also determine the large-dimension shape and its two possible scalings.

We use \(v=d+1=n,\ \kappa=2/(v-1)\) and the scale \(\lambda=d+2,\ \mu=1\) of (H1). Let \(C_v(p)=(x_c,y_c)\) denote the center of the cap with pole radius \(p\). Every closed solution has both poles in \(0<p\le1\), and smooth closing requires equality of the two \(x_c\)'s and opposite \(y_c\)'s. The homogeneous solution has \(p=(v+1)^{-1/2}\) and \(C_v(p)=(1/v,0)\). We exclude sequences of other matched pairs with \(v\to\infty\).

**Control up to the central scale.** For \(s<0\) set \(t=-\tanh s,\ a=-x,\ r=y/a,\ F=(1-a)(1+\kappa a),\ Z=a/F\). On \(t\ge K/\sqrt v\), where \(K\) is a sufficiently large absolute constant and \(v\) is large, the cap satisfies
\[
 0<a<1,\qquad 1\le r\le 2/t,\qquad
 \left|r-\frac1t\right|+
 \left|\partial_s\log\frac{Z}{\sinh^2 s}\right|
 \le \frac{C(F+1-t^2)}{v t^3}.                                      \tag{H15}
\]
The constants in the outer estimates are absolute. The exact equations are
\[
 a_s=-\frac{2Far}{1+\kappa a^2r^2},\quad
 r_s=G(1-tr)+\frac{2Fr^2}{1+\kappa a^2r^2},\quad
 G=\frac{v-\kappa a^2r^2}{1+\kappa a^2r^2},\quad
 (\log Z)_s=-\frac{2(1+\kappa a^2)r}{1+\kappa a^2r^2}.
\]
At \(r=1\) the vector field points up. At \(r=2/t\) the numerator of \(r_s\) is at most \(-v+(4\kappa+8)/t^2<0\), while \(2/t\) increases. Equation (H2) gives \(r>1\) immediately inside the pole. The bounded logarithmic speed of \(a\) keeps \(a>0\) at finite \(s\) in this region. There \(G\ge c v\). Subtracting \(1/t\) from \(r\) gives a scalar equation with damping \(Gt\) and forcing at most \(C(F+1-t^2)/t^2\) in absolute value. As \(s\) increases, \(F\) and \(1-t^2\) increase and \(t\) decreases. Integrating from \(-\infty\), where the difference tends to zero, gives the first error bound. For the second use
\[
 |r^2-1|\le (1-t^2)/t^2 + (3/t)|r-1/t|
\]
in the logarithmic equation and \(\kappa/t^2\le C/K^2\). The factor \(F+1-t^2\) in (H15) also controls the infinite part of the interval.

Define an amplitude at a fixed section by \(\xi=Z(-1)/\sinh^2(1)>0\), and put \(z=(v+1)p^2\). At the pole \(Z/\sinh^2s\to(d-1)p^2\) by (H2). On \(s\le-1\) the equation for \(a_s/a\) gives \(\int_{-\infty}^{-1}F\,ds\le C|\log a(-1)|\). On \([-1,s]\) integrate \(t^{-3}\,ds\le C|dt|/t^3\). Consequently
\[
 \left|\log\frac{\xi}{(d-1)p^2}\right|
 \le \frac{C}{v}(1+|\log a(-1)|),\qquad
 \left|\log\frac{Z(s)}{\xi\sinh^2 s}\right|\le\frac{C}{v t^2}
 \quad(-1\le s,\ t\ge K/\sqrt v).                                   \tag{H16}
\]
The relation \(a=Z(1-a)(1+\kappa a)\) gives
\(|\log a(-1)|\le C+\max(0,-\log\xi)\). If \(z\) stays in a compact subset of \((0,\infty)\), this first bounds \(|\log\xi|\), then gives \(\xi/z\to1\). Also \(p\to0\) implies \(\xi/v\to0\), since on \(\xi\ge1\) the logarithmic error is \(O(1/v)\). If \(p\to p_*>0\), (H16) forces \(\xi\ge1\) eventually (otherwise absorb \(C|\log\xi|/v\) on the small side), and \(\xi/v\to p_*^2\).

**Small poles.** Along every sequence \(v\to\infty,\ p\to0\),
\[
 \frac{v x_c}{\xi}\longrightarrow1,\qquad
 \frac{v^{3/2}y_c}{\xi(1+\xi)}-
               2\sqrt{2\pi}\,\frac{\xi-1}{\xi+1}\longrightarrow0 .
                                                                        \tag{H17}
\]
This includes arbitrarily fast decay of \(p\). Write \(S=\sqrt v s,\ \alpha_0=\xi/v,\ \eta=1/v,\ \epsilon=\alpha_0+\eta\), and \(X=x/\alpha_0,\ Y=y/(\sqrt v\,\alpha_0)\). Both \(\alpha_0,\epsilon\to0\). With primes denoting \(S\)-derivatives and \(T=\sqrt v\tanh(S/\sqrt v)\), set
\[
 \begin{split}
 X'&=\frac{2Y(1+\alpha_0 X)(1-\kappa\alpha_0 X)}
               {1+\kappa v\alpha_0^2Y^2}=2Y+E_1,\\
 Y'&=\frac{(1-\kappa\alpha_0^2Y^2)(TY-X)}
               {1+\kappa v\alpha_0^2Y^2}=SY-X+E_2 .
 \end{split}                                                          \tag{H18}
\]
On \(-\sqrt v\le S\le-L\), for a fixed sufficiently large \(L\ge2K\), (H15)–(H16) give \(|X|\le C S^2,\ |Y|\le C|S|\). Indeed \(a\le Z\le C\xi\sinh^2 s\), \(\sinh^2 s\le Cs^2\) and \(t\ge c|s|\) for \(-1\le s\le0\). On the remaining fixed interval \([-L,0]\) both components stay bounded along the sequence. Take a converging subsequence of the bounded data at \(-L\). On bounded sets the right sides converge with their first derivatives to a globally solvable linear system, giving continuous dependence across this interval.

Every subsequential limit on \((-\infty,0]\) satisfies \(X''-S X'+2X=0,\ 2Y=X'\), with polynomial growth at \(-\infty\). The Wronskian with \(P=1-S^2\) is a constant multiple of \(e^{S^2/2}\); polynomial bounds on \(X,Y\) force that constant to vanish. Thus \(X=A P,\ Y=-A S\). At each fixed large \(L\), (H16) gives
\[
 Z(-L/\sqrt v)/\alpha_0
       =v\sinh^2(L/\sqrt v)\exp(O(L^{-2})).
\]
Here \(Z\to0\), so \(a/Z=F\to1\). After \(v\to\infty\), letting \(L\to\infty\) gives \(A=1\). This determines the limit on compact intervals for the whole sequence.

The flux \(e^{-S^2/2}[2P Y+2S X]\) has derivative \(e^{-S^2/2}(2P E_2+2S E_1)\). Integrating it from \(-\sqrt v\) to zero gives \(2Y(0)\), up to a polynomial in \(v\) times \(e^{-v/2}\). The same error tends to zero after division by \(\epsilon\ge1/v\). Pass to a subsequence with \(\alpha_0/\epsilon\to l\in[0,1]\). Then at each fixed \(S\),
\[
 E_1/\epsilon\longrightarrow-2lS(1-S^2),\qquad
 E_2/\epsilon\longrightarrow(1-l)S^4/3 .
\]
These limits follow by subtraction in (H18), using \(\kappa v\le3,\ \alpha_0^2/\epsilon\to0\) and \(T=S-S^3/(3v)+O_S(v^{-2})\). On the entire integration interval the subtracted expressions divided by \(\epsilon\) are bounded by a fixed polynomial in \(1+|S|\). Use the preceding bounds on \(X,Y\), \(|T-S|\le |S|^3/(3v)\) and the positive denominators. Thus dominated convergence applies to the Gaussian integral. Its half-line even moments of orders \(0,2,4,6\) are \(I,I,3I,15I\) with \(I=\sqrt{\pi/2}\). The result is \(Y(0)/\epsilon\to4I(2l-1)\), giving (H17).

**Uniformity through the homogeneous cap.** On every compact subinterval of \(0<z<\infty\) one has convergence with one derivative in \(\log z\):
\[
 (v x_c,\ v^{3/2}y_c)\ \longrightarrow\
             (z,\ 2\sqrt{2\pi}\,z(z-1)).                             \tag{H19}
\]
Let a dot denote \(\partial_{\log z}\) at fixed \(S\) or \(s\). In the outer interval put \(h=\log Z,\ H=\dot h,\ R=\dot r\), with incoming values \(1,0\) by (H2). Write \(h_s=L(a,r),\ r_s=Q(a,r,t)\) for the explicit right sides above. Since \(a_h=aF/(1+\kappa a^2)\le F\), direct differentiation on \(1\le r\le2/t\) gives
\[
 |L_r|\le C,\quad |L_h|\le C F/(v t^3),\quad
 |Q_h|\le C F/t^2,\quad Q_r\le-c v t.
\]
For the last inequality the principal term is \(-Gt\). The derivative of \(G\) in \(r\) and the derivative of \(2Fr^2/(1+\kappa a^2r^2)\) contribute at most \(C/t\), absorbed for large \(K\). In the \(h\)-derivative, \(|G_a|\le C/t^2\) and the remaining terms are bounded by \(C/t^2\) before multiplying by \(a_h\). Integrating \(R_s=Q_r R+Q_h H\) therefore gives \(|R(s)|\le CF(s)\sup_{u\le s}|H(u)|/(v t(s)^3)\). The integral from the pole of \(F/(v t^3)\) is \(O(1/(v t^2))\) uniformly on the compact \(z\)-range, since \(a(-1)\) is bounded away from zero there. Gronwall on \(H_s=L_h H+L_r R\) gives
\[
                  H=1+O(1/(v t^2)),\qquad R=O(F/(v t^3)).
\]

Use (H18) now with the parameter-independent scale \(\alpha_0=1/v\). In these variables \(X=vx,\ Y=\sqrt v y\). On the outer interval \(\dot X=-v a_h H,\ \dot Y=\sqrt v(a_h H r+aR)\) obey the same polynomial bounds as \(X,Y\). On fixed central intervals boundedness of the linear variational equation follows by continuous dependence. Along \(z\to z_*>0\) each of \((X,Y)\) and \((\dot X,\dot Y)\) converges to \((z_* P,-z_* S)\). Both limiting systems are the Hermite system. At \(-L\) the amplitude is determined as before, using \(\xi\to z_*,\ a_h/a\to1\) and \(H=1+O(L^{-2})\). The flux identity can now be differentiated at fixed limits. The differentiated integrands times \(v\) have polynomial bounds before the Gaussian factor, by the displayed rational formulas for \(E_i\), the bounds on the four variables and the same Taylor estimate on \(T-S\). Their compact limits are
\[
 v\dot E_1\to2(\dot X Y+X\dot Y),\qquad
 v\dot E_2\to-S^3\dot Y/3
\]
evaluated on the limiting fields. The Gaussian moments give \(\partial_{\log z}(v^{3/2}y_c)\to2\sqrt{2\pi}(2z_*^2-z_*)\). Also \(\dot X(0)\to z_*\). The sequential argument on compact \(z\)-intervals proves (H19).

**Poles with a positive limiting radius.** Suppose now \(p\to p_*>0\). Retain \(S=\sqrt v\,s\), keep \(x\) unscaled and put \(U=y/\sqrt v\). On finite \(S\)-intervals the limiting system is
\[
 x_S=\frac{2(1+x)U}{1+2U^2},\qquad
 U_S=\frac{S U-x}{1+2U^2}.                                           \tag{H20}
\]
On the incoming end any limiting cap has
\[
 1+x\sim\frac{1}{p_*^2 S^2},\qquad U=-1/S+O(|S|^{-3})
 \qquad(S\to-\infty).
\]
At each fixed large \(-L\), (H16) and \(\xi/v\to p_*^2\) bound \(Z\) between \(p_*^2 L^2\exp(\pm C/L^2)\) in the limit. Use \(1-a=1/[1+Z(1+\kappa a)]\) and (H15) for \(U=ar/\sqrt v\). The constants in the incoming asymptotics can depend on \(p_*\). For subsequential convergence across a compact \(S\)-interval, in the exact equations \(|(\log(1+x))_S|\le C\), by (H18) with \(\alpha_0=1\) and the invariant rectangle. Its factor \(1-\kappa x\) is bounded by \(1+\kappa\). Also \(|U_S|\le |S U|+|x|\) by the same rectangle. The bounds at \(-L\) thus give a positive lower bound for \(1+x\) and compact upper bounds for both variables up to zero. A diagonal subsequence yields a smooth limit with the stated incoming behavior. Its center cannot be the origin, since that initial condition gives the identically zero solution of (H20).

If two positive-limit poles match, reflection continues these two limits to one solution of (H20) on all of \(\mathbb R\). At each end \(1+x\) tends to zero as \(|S|^{-2}\) and \(|U|=O(1/|S|)\). Define
\[
 d\tau=\frac{dS}{1+2U^2},\qquad B=(1+x)^{-1/2},\qquad
 \frac{df}{d\tau}=S-2U,\qquad g_*=d\tau^2+B^2\gamma_{S^2}.
\]
Both ends have infinite \(\tau\)-length and \(B\to\infty\), so \(g_*\) is a complete smooth metric on \(\mathbb R\times S^2\). It is LCF, since dividing by \(B^2\) and integrating \(d\tau/B\) gives the round product cylinder locally. In \(\tau\) one has \(B'/B=-U,\ U'=S U-x,\ S'=1+2U^2\). The sectional curvatures are
\[
 -B''/B=S U-x-U^2,\qquad (1-B'^2)/B^2=1+x-U^2 .
\]
Both are bounded. Substituting these derivatives gives the radial and tangential equations
\[
             -2B''/B+f''=1,\qquad
             (1-B'^2)/B^2-B''/B+f' B'/B=1.
\]
Thus \(g_*\) is a complete noncompact LCF gradient shrinking Ricci soliton with Ricci curvature bounded below. By Cao–Wang–Zhang's Theorem 3 its universal cover has nonnegative sectional curvature, being round cylindrical or Euclidean. This forces \(B''\le0\), incompatible with a positive \(B\) diverging at both ends. This rules out every positive-limit matched pair, including different limiting radii. [Cao–Wang–Zhang, Theorem 3](https://arxiv.org/abs/0807.0588)

**Closing the proof.** For a hypothetical sequence of nonconstant matches in unbounded dimensions, pass to a subsequence for the two pole radii in \([0,1]\). The preceding paragraph excludes two positive limits. A positive limit on one side and zero on the other are impossible since the center in \((x,U)\) is nonzero on the former side and tends to the origin on the latter by (H17). With both poles tending to zero, equality of \(x_c\) and the first part of (H17) imply \(\xi_1/\xi_2\to1\). Pass to a common extended limit of these amplitudes. If it differs from one, including zero and infinity, the second part of (H17) gives equal strict signs of the two \(y_c\)'s. Thus \(\xi_1,\xi_2\to1\), whence \(z_1,z_2\to1\) by (H16). On \(3/4\le z\le5/4\), both center coordinates have positive derivative in \(\log z\) for all sufficiently large \(v\) by (H19). Equal \(x_c\) then requires equal \(z\), and the reflected \(y_c\)'s must vanish. The unique zero here is the exact homogeneous \(z=1\). This contradiction proves eventual rigidity. The fixed-dimensional discreteness and small-pole obstruction (H3)–(H8) give finiteness across all \(n\ge8\). Any free deck group of a nonconstant LCF sphere profile has order at most two, by its action on the two poles. Including quotients preserves finiteness. [Symbolic and independent proper-distance checks](check_large_dimension.py)

### The complete dimension threshold for closed LCF horizons

**Theorem.** A closed, connected, locally conformally flat static vacuum horizon of dimension $n\ge8$ and $\lambda>0$ has constant potential. Its metric is a positive round spherical space form. In dimensions $3\le n\le7$ the nonconstant list consists of the one rotational sequence on the standard sphere in each dimension and its antipodal quotients. Both scale normalizations are understood. This completes the LCF classification in all dimensions. A smooth compact horizon with several connected components is a finite disjoint union of these connected solutions at a common $\lambda$. Potential normalizations are independent on the components, and the one-form is nonzero somewhere exactly when one component has nonconstant potential. In particular the round product is the only metric of the double-warped form on $S^n\times S^2$ with the $S^{n-1}$ collapsing at both ends when $n\ge8$.

The results (H7)–(H14) handle $8\le n\le25$, and (D10), (H10) handle the lower dimensions. Here we prove the assertion for every $n\ge26$ with one continuous parameter box. Its three coordinates include the reciprocal dimension and all possible entrance data, so the test includes the limit of arbitrarily small pole radii. The reduction to the two-radius metric on the compact simply connected cover uses He–Petersen–Wylie Theorem 1.5. [He–Petersen–Wylie](https://arxiv.org/abs/1010.5488) · [Dimension-eight certificate](#the-critical-horizon-dimension-eight) · [Dimensions nine through 25](#higher-dimensions-with-distinct-real-roots)

**A curvature obstruction in every dimension.** Write $d=n-1$ and take $\lambda=d+2,\ \mu=1$. Suppose there is a smooth closed nonconstant profile
\[
             dt^2+a^2\gamma_d+b^2\gamma_2
\]
in the Einstein lift, with $a$ collapsing at both poles and $b>0$. Denote the physical radial sectional curvature by $K=-a''/a$. Then
\[
                          \min K<1.                                  \tag{H22}
\]
For arbitrary normalization the right side is $\lambda/(n+1)$. To see the strict bound, write $L_j f=f''+j(a'/a)f'$ on the full meridian. The first integral gives $-L_d f=2(d+2)f$ for $f=b^2-1/(d+2)$. The conformal vector $a\partial_t$ and (B5) show that $b'$ takes both signs. The proof of (B5) uses the scalar bound and positivity at a minimum, and applies without any reflection symmetry. Thus $h=f'/a$ changes sign. At the two smooth endpoints, an even smooth radial $f$ has $f'/a$ smooth and even. Differentiating the radial equation gives the identity
\[
    -L_{j+2}(f'/a)+(j+1)K(f'/a)=\rho(f'/a)
                         \quad\text{when }-L_j f=\rho f.             \tag{H23}
\]
The radial Sturm operators have their usual smooth pole conditions. They can equally be considered on the smooth sphere with metric $dt^2+a^2\gamma_j$, using the same parity of $a$ in every integer dimension. The ground state of a scalar Schrödinger operator on the radial subspace is positive and simple, by the minimum principle on this smooth sphere, rotation invariance and uniqueness of the positive ground state. Since $h$ changes sign, $2(d+2)$ is at least the second radial eigenvalue (counting the ground state first) of $-L_{d+2}+(d+1)K$. If $K\ge1$, that eigenvalue is at least $\rho_1(-L_{d+2})+(d+1)$ by min–max. Here $\rho_1$ is the first positive radial eigenvalue. Applying (H23) to its eigenfunction, multiplying by its differentiated field and integrating in $a^{d+4}dt$ gives $\rho_1\ge d+3$. The inequality is strict if $K>1$ on any open set, since a nonconstant radial eigenfunction has derivative nonzero on a dense set by ODE uniqueness. If $K\equiv1$, the radial Einstein equation gives $b''=-b$, contradicting $b>0$ and $b'=0$ at both ends upon integration. This proves (H22). [Conformal-field identity](#a-sign-obstruction-for-conformal-vector-fields) · [He–Petersen–Wylie, Proposition 5.4 and Remark 5.5](https://arxiv.org/abs/1010.5488)

**A single maximum of the radius ratio forces the reverse bound.** Put $h_a=a'/a,\ h_b=b'/b$, $H=d h_a+2h_b$, and set $A=K-1,\ P=1+h_a h_b$. The tangential and normal Einstein equations give
\[
 A'=-H A+2(h_a-h_b)P,\qquad
 P'=(d h_a/2-h_b)A-(h_a+h_b)P .                                    \tag{H24}
\]
For verification let $T=(1-a'^2)/a^2-1$. Then $T'=2h_a(A-T)$, the tangential equation is $A+(d-1)T-2P=0$, and the normal equation is $-b''/b=1-dA/2$. These identities give both rows. At a pole with $b=p$, the scalar bound gives $p\le1$, and equality gives the round cap $a=\sin t,\ b=\cos t$ by the unique regular pole initialization. It ends with $b=0$, so it cannot belong to this positive closed profile. For $p<1$, one has $b''(0)=(1-(d+2)p^2)/((d+1)p)$ and hence $A(0)=2(1-p^2)/(d(d+1)p^2)>0$. Equality of the radial and tangential sectional curvatures in base directions at the smooth pole gives $P(0)=dA(0)/2>0$.

On any interval starting at a pole and oriented away from it on which $h_a-h_b>0$, both $A,P$ stay positive. At $A=0,\ P>0$ the first derivative in (H24) points into $A>0$. At $P=0$ one has $h_a h_b=-1$, and $h_a>h_b$ forces $h_a>0>h_b$. The second row of (H24) then gives $P'>0$ if $A>0$. A simultaneous zero contradicts uniqueness for the homogeneous linear system on the regular interval. If $a/b$ has only one critical point, both pole intervals end at this maximum. The integrating factor in the first row of (H24) gives $A>0$ through their common regular endpoint as well. This contradicts (H22). Thus every nonconstant closed LCF profile has an interior minimum of $a/b$ between two of its interior maxima. At any critical point of this ratio its logarithmic second derivative is $(d-1)/a^2-1/b^2$, which cannot vanish there by uniqueness of the diagonal trajectory in (H1).

**One critical point on the high-dimensional double.** Use $v=d+1=n,\ \kappa=2/d$ and the two shape variables $x,y$ of (H1), with $s$ increasing from a pole to the zero-mean-curvature orbit $s=0$. The sign of $y$ is the sign of $h_a-h_b$. At $y=0$, $x>0$ means $a>\sqrt{d-1}\,b$ and implies that this critical point is a strict maximum of the ratio, independently of the orientation of the meridian. It suffices to prove
\[
         y=0\quad\Longrightarrow\quad x>0
                \qquad\text{on every cap up to its center}.          \tag{H25}
\]
Indeed the two caps of any closed profile cover the meridian. The ratio starts and ends at zero and is positive inside. If all its interior critical points are strict nondegenerate maxima, it has exactly one.

Write $u_0=-x$ and $R=y/u_0$ in the incoming region, where $u_0$ is initially close to one. Put $t_0=-\tanh s$. Direct substitution in (H1) gives
\[
 \begin{split}
 (\log u_0)_s&=-2(1-u_0)(1+\kappa u_0)R/(1+\kappa u_0^2 R^2),\\
 (1+\kappa u_0^2R^2)R_s&=(v-\kappa u_0^2R^2)(1-t_0R)
                      +2(1-u_0)(1+\kappa u_0)R^2 .
 \end{split}
\]
Until $\sqrt v\,t_0=4$ we have $0<u_0<1,\ 0<R<2/t_0$. The incoming limits are $u_0=R=1$. For every finite time $u_0<1$ follows from $x>-1$ in (H1). At $R=0$ the right side is positive. At $R=2/t_0$ it is at most $-v+(4\kappa+8)/t_0^2<0$ whereas $2/t_0$ increases. Bounded logarithmic speed prevents $u_0$ from reaching zero at a finite such time.

At this section let $a_0=u_0\in(0,1)$, and use $T=\sqrt v\tanh s,\ e=1/v,\ z=x/a_0,\ \omega=y/(a_0\sqrt v)$. Then $T$ increases from $-4$ to zero and $z(-4)=-1,\ 0<\omega(-4)<1/2$. In the nonsingular scaled system
\[
 \begin{split}
 (1-eT^2)(1+B a_0^2\omega^2)z_T
      &=2(1+a_0z)(1-k a_0z)\omega,\\
 (1-eT^2)(1+B a_0^2\omega^2)\omega_T
      &=(1-k a_0^2\omega^2)(T\omega-z),\\
 B&=2/(1-e),\qquad k=eB.                                         \tag{H26}
 \end{split}
\]
The following validated enclosure covers the closed box $0\le a_0\le1,\ 0\le\omega(-4)\le1/2,\ 0\le e\le5/128$, which contains every physical $n\ge26$:
\[
 z<-1/16\quad (-4\le T\le-7/2),\qquad
       \max(z,\omega)>1/1024\quad(-7/2\le T\le0).                    \tag{H27}
\]
On the early part $\omega$ remains positive for every actual cap, since at $\omega=0$ its derivative has sign $-z>0$. On the rest, $\omega=0$ forces $z>0$. This proves (H25) without prescribing either pole radius or a symmetry at the center. Equations (H22)–(H25) prove the theorem.

**How to check the finite enclosure.** The driver subdivides the full three-dimensional parameter box into closed dyadic cells and tracks the sum of their exact rational volumes. The default mesh uses 128 equal time steps and Taylor order six. It certified 3,588 cells with maximum depth six per coordinate. The independent 256-step mesh at Taylor order seven certified 3,001 cells, also with maximum depth six. Integrating directly in proper distance gives a lower-dimensional control on the first three-sphere, where the middle is a ratio minimum and the sampled radial curvature falls below $0.877$. [Independent equations and proper-distance checks](check_high_dimension.py) Each complete time step, including its endpoints, passes (H27). [Reproduction driver](high_dimension_certificate.py) · [Interval integration](high_dimension_flow.cpp) · [Binary64 interval operations](shape_flow.cpp)

For details, abbreviate $Q=a_0^2\omega^2,\ D=(1-eT^2)(1-e+2Q)$. The two right numerators after clearing the denominator are $2[1-e+(1-3e)a_0 z-2e(a_0z)^2]\omega$ and $(1-e-2eQ)(T\omega-z)$. If a row has numerator $N$ and state variable $Z$, its next Taylor coefficient is
\[
 Z_{j+1}=\frac{N_j-\sum_{i=1}^j D_i(j+1-i)Z_{j+1-i}}{(j+1)D_0}.
\]
At the start of each step the state is enclosed by an affine function of three normalized cell coordinates in $[-1,1]$ plus a ball of radius $r$ in the norm $|(z,\sqrt2\,\omega)|$. Products retain constant and linear terms. If $s_f$ is the sum of absolute linear coefficients plus the tail radius of $f$, the product tail is bounded by $|f_0|r_g+|g_0|r_f+s_f s_g$. For a positive input the reciprocal tail follows from $1/(c+h)=1/c-h/c^2+h^2/[c^2(c+h)]$. All coefficient operations and truncation bounds are outward rounded.

A rectangle enclosing the trajectories from the whole initial ball is obtained by strict Picard inclusion $h\sup|F_i|<r_i$ for the two increments, where $h$ is the step length and the field is evaluated on the full rectangle and time interval. The order-one-higher time coefficient on this rectangle bounds the Taylor remainder for evolution from the affine model. To transport the old error, bound the largest eigenvalue $\mu$ of the symmetric part of the state Jacobian in the indicated norm on that same rectangle. In unscaled entries $J_{ij}$ the off-diagonal sum is $J_{12}/\sqrt2+\sqrt2J_{21}$. The Euclidean differential inequality for differences gives the error factor $\exp(h\mu)$, bounded above by $(1-h\mu/1024)^{-1024}$ with positive denominator. Replacing the endpoint affine coefficients by their floating midpoints and adding their enclosed tails and rounding errors completes the next ball. The mesh uses exact dyadic times, and the compiler disables fused operations and fast-math. The sign tests use the entire Picard rectangle. This verification checks the sign on a continuum of nonphysical initial values too. No inference from a finite sample of dimensions enters (H27).


*[Omitted from this document: solution.md lines 8889–10766, nonnegative Ricci curvature of the profiles, the three-factor quotient discussion, the eight-dimensional example and the scope section (not claimed).]*
