# PC-13017: A sharp 2/√3 oscillation bound for the chiral Weyl norm on every relatively compact negative-determinant component of an oriented Ricci-flat four-manifold, with complete 36-centre Gibbons–Hawking extremals

# Part I. Statement, proof map, limits, related work, checks

**Claim type: partial result.** The theorem (§I.1) has an AI-written, unrefereed pencil-and-paper proof, which the review agent re-derived step by step. The algebraic identities it uses are also verified by exact computer algebra. Its sharpness has an AI-written, unrefereed analytic asymptotic proof, with numerical illustration only.

**This submission does not settle PC-13017.** The problem asks whether every untwisted AF₀ filling is Euclidean Schwarzschild. The theorem gives a sharp necessary condition on every negative-determinant component of a competitor. The uniqueness criterion that the run derives from it is Catino–Dameno's Theorem 6.3 in another form, and it is not claimed here (§I.3).

**The proofs are AI-generated and have not been refereed.** They were written by GPT-6.2 Astra in a single autonomous 24-hour run in the Codex CLI. They were checked only by AI agents (§I.7). No human has read them.

Part I was written for this submission by the preparing agent (Claude Opus 5.5 in Claude Code). Part II copies the run's write-up verbatim (see its header). The notation is the run's.

## I.0 What is claimed and what is not claimed

> **Claimed.**
>
> - **Theorem (component inequality).** Take either chiral Weyl block W of a smooth oriented Ricci-flat four-manifold, and N = (tr W²)^{1/2}. Every connected component Ω of {det W < 0} with compact closure and nonempty boundary satisfies max_∂Ω N = sup_Ω N > (2/√3) inf_Ω N. *Status: proved (AI-written, unrefereed proof); every step re-derived by the review agent* (§I.1).
> - **Sharpness.** The factor 2/√3 cannot be increased, even on smooth complete ALF gravitational instantons. Negative components of complete 36-centre Gibbons–Hawking metrics, all with end circle-bundle degree 36, approach it from above. *Status: proved by an analytic asymptotic argument (AI-written, unrefereed proof); read by the review agent, which did not re-derive every error term; the numerics are illustration only* (§I.1).
>
> **Open.** Whether 2/√3 is optimal among untwisted AF₀ fillings, the class of PC-13017, and whether it is optimal for components with simple spectrum throughout. The extremal metrics have nonzero end degree, and their negative components contain double top eigenvalues (§I.4).
>
> **Credited, not claimed.** The uniqueness consequence is Catino–Dameno's (arXiv:2607.21538, Theorem 6.3). Part II, line 45 says that a bound sup_Ω N ≤ (2/√3) inf_Ω N on the negative components of one block "suffices for uniqueness". That is a remark on Catino–Dameno's theorem, not a new result (§I.3). So are the inputs it cites there: compact closure "by the positive mass monopole", and the "Hermitian classification and descent".
>
> **Not claimed** (names only):
> - in Part II, line 441: the phrase "even when the component approaches Weyl zeros", and with it "uniform quantitative penetration". *Reason:* when a component approaches Weyl zeros, inf_Ω N = 0 and the inequality holds trivially (line 54: "The result follows at once when N₋ = 0"). The theorem gives no quantitative statement there. The same line's sentences on the maximum and flux comparisons and on the energy comparison also concern results that are not claimed. Lines 441 and 443 are copied verbatim because the run's text is not edited in this package;
> - headline sentence 2 of the run (its status.json and README; `simple_components.md`): its constants are existential, the curvature peak may lie in the other chirality, and "positive curvature" means a positive determinant of a Weyl block, not positive sectional curvature;
> - the near-equality rates and constants (solution.md lines 110–168, with the hand-waved Bochner constant C=160 at line 149);
> - the AF₀ mass monopole, and the rest of the run's AF₀ asymptotics, speciality and descent (solution.md lines 213–236);
> - the run's other 68 side reports in its `solution/` directory (for example the cutoff law, nearby positive curvature, the Lee-form and collinear estimates, prescribed exteriors and the toric results);
> - `additional_results.md`.

## I.1 The claimed results

*Conventions* (Part II, lines 40 and 49). W is W⁺ or W⁻, a trace-free symmetric endomorphism of the three-dimensional bundle of self-dual or anti-self-dual two-forms. Its eigenvalues are a ≥ b ≥ −L. Put I = tr W² = N², J = tr W³ = 3 det W, s = (a−b)²/L², and Δ = div ∇. N is the Hilbert–Schmidt norm.

**Theorem** (Part II, II.1, lines 40–43). Let (M,g) be a smooth oriented Ricci-flat four-manifold. Completeness, asymptotic conditions and analyticity are not assumed. Let W be either chiral Weyl block and N = (tr W²)^{1/2}. If Ω is a nonempty connected component of {det W < 0} with compact closure and nonempty boundary, then

  max_∂Ω N = sup_Ω N > (2/√3) · inf_Ω N,  with 2/√3 = 1.15470053837925152901829756… .

*Status: proved (AI-written, unrefereed pencil-and-paper proof); every step re-derived by the review agent.* The algebraic identities used are verified exactly by computer algebra: the completed square, the polynomials P and K, the endpoint values and A″. Floating-point arithmetic enters no step of the proof (§I.2, §I.7).

**Sharpness** (Part II, II.2, lines 172–205). Take Gibbons–Hawking metrics g = V|dx|² + V⁻¹(dτ+ω)², dω = ∗dV, with V = 1/2 + Σⱼ (72|x−nⱼ|)⁻¹. The 36 equal poles nⱼ lie on the unit sphere: three latitude pairs, fixed for each large k by the moment equations of line 199, carry six equally spaced longitudes on each northern ring, and the southern partners are shifted by π/6. All poles have charge 1/72, V∞ = 1/2 and fibre period 4π/72. So the metrics are smooth, complete and ALF, with the same topology and the same end circle-bundle degree 36 for all k. As k → ∞, in the non-hyperkähler chiral block, the metric of index k has a relatively compact negative-determinant component, of topology D²×T², whose ratio sup N / inf N tends to 2/√3. The theorem forces each ratio to exceed 2/√3. Hence the constant cannot be increased among smooth complete Ricci-flat metrics with cubic volume growth.

*Status: sharpness proved by an analytic asymptotic argument (AI-written, unrefereed pencil-and-paper proof); numerics illustration only.* A degree-six axisymmetric harmonic polynomial prescribes the limiting curvature on a thin tube about a ring. Taylor bounds give W/λ_k = A(X,Y) + O(1/k), also after one derivative. Uniform C¹ convergence then encloses the component and gives inf N/λ_k → √(3/2) and sup N/λ_k → √2. The review read this argument and found it correct. It did not re-derive every error term. The numerics in `verify/` illustrate the limit and are not part of the proof (§I.2, step 9).

**Open.** Optimality of 2/√3 among untwisted AF₀ fillings is not established, since the extremals have nonzero end degree (Part II, lines 172 and 205). Nor is optimality for components with simple spectrum throughout, since the extremal components contain double top eigenvalues (Part II, line 205; §I.4).

**For PC-13017.** The theorem is a necessary condition on every negative-determinant component with compact closure of a non-Schwarzschild filling. By Catino–Dameno's Theorem 6.3 (with the run's inputs listed in §I.3), such a filling has negative-determinant regions in both chiralities. The run argues, from its AF₀ mass asymptotics (not included and not claimed), that every negative component of a filling has compact closure. None of this decides uniqueness.

## I.2 Proof map

**Route** (Part II, II.1). In Ω the bottom eigenvalue −L is simple and 0 ≤ s < 1. On the boundary, where W ≠ 0, one has s = 1 and N = √2·L. Steps 1–4 give a strict maximum principle for L and remove double top eigenvalues before any division by s. Step 5 builds a one-parameter family of comparison functions w_t(s) for w = log(N/inf_Ω N), with c = 9/20. If sup_Ω N ≤ (2/√3) inf_Ω N, the family has a first interior contact with w (step 6), at a point of simple spectrum. There the Laplacian of the difference is strictly positive (steps 7–8), which is a contradiction.

| # | Step | Where in Part II | Status | How it was checked |
|---|---|---|---|---|
| 1 | Weitzenböck formula ΔW = −6W² + 2I·1, hence ΔI = 2\|∇W\|² − 12J (Ricci-flat) | II.1 line 52; II.3 line 259 | standard; cited from Catino–Dameno, Lemma 2.5 | The review fixed the sign independently on Euclidean Schwarzschild: the formula gives \|∇W\|² = 90m²(r−2m)/r⁹ ≥ 0, while the opposite sign gives a negative value at the bolt (`contact_check.py`, part D). Only the sign enters the proof. |
| 2 | In Ω: a ≥ b > 0 > −L and 0 ≤ s < 1; on ∂Ω where W ≠ 0: b = 0, s = 1, N = √2·L | II.1 line 49 | proved | by hand (review) |
| 3 | ΔL ≥ (3−s)L² > 0 for the simple bottom eigenvalue, also at a double top | II.1 lines 52–54; II.3 lines 261–265 | proved | review: from (ΔW)₃₃ and the eigenvector terms of the perturbation formula, with I = (3+s)L²/2 |
| 4 | max of L on ∂Ω; w < w₀(s) inside; m₀ = min s > 0 | II.1 lines 54–56 | proved | by hand (review) |
| 5 | Comparison family w_t: (a) w_t(1) > w_* for every t ∈ (0,1), by convexity and A(1) − B(1) = log(261/256) > 0; (b) w_t > w₀ on [m₀,1] for small t | II.1 lines 58–74 | proved | The run: exact SymPy identities, and a degree-seven Bernstein certificate with minimum coefficient 1770994205 for an alternative lower bound (`check_weyl_oscillation.py`, width_certificate). The review redid the convexity argument by hand. Numerically, the minimum over t of (w_t(1) − w_*)/t is 0.0024178937, against the bound log(261/256)/8 = 0.0024178704. Part (b) was checked at m₀ = 0.01, 0.1 and 0.5 (`contact_check.py`, part E). |
| 6 | First interior contact at some t ≤ m₀, at a point of simple spectrum | II.1 line 76 | proved | logic re-checked by the review: continuity on (0,m₀] × Ω̄, intermediate values, and a strict wall at s = 1 |
| 7 | Bianchi inputs \|(∇W)₁₃\| = \|x + K da\| and \|(∇W)₂₃\| = \|x − K db\|, with K = J₁J₂ | II.3 lines 255–259 | proved | The review derived them by hand from the divergence-free Bianchi columns. Numerically, on the divergence-free kernel of the four-tensor (constraint rank 8, kernel dimension 12), the maximum error over 2000 random kernel jets is 2.78e-15. With the sign flipped the identity fails by 1.617 (`contact_check.py`, part A). |
| 8 | Contact Laplacian: the derivative-free part L[s(9−s)+9y(1−s)]/(3+s) is positive, and the part quadratic in ∇W is ≥ 0, since its minimum over x is y(1−y)\|h\|²P/(sK) with K > 0 and P > 0 | II.1 lines 80–108 | proved (algebra) | Exact SymPy: `check_weyl_oscillation.py` (critical_quadratic) and `contact_check.py` (part C: P(c(1−s)) = (1−s)(99+106s−189s²)/80, ∂²P/∂y² = 10(s−9), endpoint values 99 and 16). The review also checked the step directly, without the eigenvalue-perturbation formula: 60-digit finite differences of the spectral function H(W) on the 8-dimensional Bianchi ∩ critical-point subspace match the reduced form with relative error 1.30e-14, and the form is positive semidefinite in 12 cases (smallest ratio of least to largest eigenvalue 4.5727e-04) (part B). The run's own finite-difference and kernel tests are in `independent_jets`. |
| 9 | Sharpness: 36-centre Gibbons–Hawking family with ratio → 2/√3 | II.2 lines 170–205 | proved (analytic asymptotics); the review did not re-derive every error term | The run: exact axial coefficients, spherical moments, latitude root intervals and longitude cancellations, and the full 36-pole curvature at sampled points for k = 40, 160, 640, with maximum Frobenius errors 0.07063238, 0.01814258, 0.004567721 against the limit matrix (`check_fixed_oscillation.py`). This does not compute the ratio. The review computed sup/inf of N directly on tube cross-sections at four fibre-base angles φ: ratio − 2/√3 = 0.0194968, 0.00938672, 0.0046021, 0.00227817, 0.00113336 at k = 40, 80, 160, 320, 640 (largest over the four angles). These are all positive and k·(ratio − 2/√3) = 0.7799, …, 0.7254, consistent with O(1/k) (`sharp36.py`). |

**Points for expert checking.** Step 5(a) is the only place where the constant enters. Steps 7–8 are the contact computation. Step 9 has error terms that the review did not all re-derive.

**Computer-assisted steps.** None in the proof of the theorem. The computer use is exact verification of identities that can also be checked by hand. The finite-difference and kernel tests are consistency checks, not proof steps. In the sharpness proof the numerics are illustrations; the proof is the O(1/k) Taylor argument.

## I.3 Remark: the uniqueness consequence is Catino–Dameno's (not claimed)

**Catino–Dameno, Theorem 6.3** [CD]. Let (M,h) be an oriented gravitational instanton (complete, noncompact, Ricci-flat, with curvature in L²) with Vol B(p₀,R) = O(R³). Assume W⁺ ≢ 0 and β ≤ ρ₀α on M for some ρ₀ < 1, where α ≥ β ≥ γ are the eigenvalues of W⁺. Then, after at worst passing to a double cover, h is a Kerr, Chen–Teo, Taub–bolt or reversed Taub–NUT metric. This was read in the run's saved copy of the paper. Its final classification step uses Li's classification of conformally Kähler gravitational instantons [Li]. This preparation read only the abstract of [Li], in the run's saved copy, and the review did not open it (the run read its main theorem statements and searched its full text); its proof was not checked.

**Remark** (following the review). Combined with Catino–Dameno's Theorem 6.3, every non-Schwarzschild filling in PC-13017 has negative-determinant components in both chiralities, and each of them obeys the bound of the theorem. The resulting uniqueness criterion is Catino–Dameno's. Indeed, by the theorem, "sup_Ω N ≤ (2/√3) inf_Ω N on every negative component of one block" holds only if that block has no negative component with compact closure and nonempty boundary. In a connected noncompact M, a component with compact closure has nonempty boundary, since otherwise it would be open and closed, hence all of M. So if all negative components have compact closure, as the run argues for AF₀ fillings, the bound means det W ≥ 0 in that block. Then β ≤ 0, which is the case ρ₀ = 0 of Theorem 6.3. Part II, line 45 uses Theorem 6.3 in this way.

The inputs from the PC-13017 setting are the run's and were not audited:
- W^± ≢ 0, and compact closure of the negative components, from the run's AF₀ mass monopole (solution.md lines 213–228, not included);
- that the only untwisted AF₀ member of Catino–Dameno's list is Schwarzschild, with the descent from a double cover (solution.md lines 234–236, not included). This cites Li–Sun's survey [LS2, Theorems 5.4 and 5.7], which the review found exist as cited but did not check further.

**The review's two-line argument (a double top).** This argument is the deep review's.
- Suppose Ω contains a point p with a(p) = b(p). Then s(p) = 0 and N(p) = √(3/2)·L(p).
- Since ΔL ≥ (3−s)L² > 0 (step 3), L has no interior maximum. Hence sup_Ω N ≥ √2·max_∂Ω L > √2·L(p) = (2/√3)·N(p) ≥ (2/√3)·inf_Ω N.

So the theorem follows in two lines on a component that contains a double top, and it is trivial when inf_Ω N = 0. The comparison-family proof of Part II is needed only for components with simple spectrum throughout and inf_Ω N > 0.

**How the review obtains the uniqueness consequence from Catino–Dameno alone** (the review's argument; not claimed). For a non-Schwarzschild filling, Theorem 6.3 applies in each orientation, since W^± ≢ 0, the volume growth is cubic and Rm ∈ L². So β/α is not bounded away from 1 in either block. Take a sequence pₖ with β/α → 1. It lies in the negative set, which is relatively compact by the mass monopole, so it accumulates at some point q.
- If W(q) ≠ 0, then q is an interior double top, and the two-line argument applies.
- If W(q) = 0, then, since det W is real-analytic, {det W < 0} is semianalytic and has locally finitely many components. One component contains infinitely many pₖ and has inf N = 0.

Either way, some negative component in each block violates "sup ≤ (2/√3) inf". So the uniqueness consequence needs no comparison function. Catino–Dameno's §7 shows, on Gibbons–Hawking metrics, that repeated top eigenvalues can accumulate at a zero of W, so the second case does occur.

## I.4 What is new relative to Catino–Dameno

As far as the searches of the run, the triage, the review and this preparation found (§I.6):
- **Every component.** Catino–Dameno, with the two-line argument, give at least one component per chirality that violates the bound. The theorem applies to every negative-determinant component with compact closure and nonempty boundary, on any oriented Ricci-flat four-manifold.
- **Components with simple spectrum and positive infimum.** There the two-line argument does not apply. The comparison-family argument of Part II, II.1 covers them.
- **The complete extremal family.** The 36-centre Gibbons–Hawking metrics show that 2/√3 is optimal on complete Ricci-flat metrics. Their extremal components contain a two-torus of double top eigenvalues (Part II, line 205), so they lie in the case that the two-line argument of §I.3 already covers. Whether 2/√3 is also optimal for components with simple spectrum throughout is not known.

For PC-13017 the gain over Catino–Dameno is small. The theorem does not shrink the open case beyond what Catino–Dameno already force: in each chirality, top eigenvalues that come arbitrarily close to coinciding.

## I.5 Limits

These points answer the limits that the review expects a checker to raise.
1. *Uniqueness.* As a uniqueness criterion the theorem is equivalent to det W ≥ 0 in one chirality, which is Catino–Dameno's Theorem 6.3 (§I.3). It does not reduce the open case.
2. *Overlap.* Catino–Dameno already force nearly repeated top eigenvalues in both chiralities of any competitor. At a repeated top the inequality follows in two lines (§I.3). The new content concerns components with simple spectrum and positive infimum.
3. *Extremals.* The extremal metrics are ALF with end degree 36, and hyperkähler in the other orientation. Their negative components contain double top eigenvalues, so the sharpness example lies in the two-line case of §I.3; optimality for components with simple spectrum, and among untwisted AF₀ fillings, is not established.
4. *Sharpness proof.* It is an asymptotic Taylor argument. The numerics in `verify/` illustrate it only.
5. *Hypotheses.* The theorem needs a component with compact closure and nonempty boundary. For PC-13017 fillings, compact closure rests on the run's AF₀ asymptotics, which are not claimed.
6. *Other statements.* The run's further results were not reviewed and are not claimed (§I.0).
7. *Checks.* Verified by AI agents only (§I.7).

## I.6 Prior and related work

Searches made for this submission on 2026-12-26:
- Physics Commons issues (read-only): "PC-13017 in:title", "PC-013017", "13017", "Euclidean Schwarzschild", "untwisted", "Catino", "gravitational instanton", "Weyl determinant" and "Gibbons-Hawking";
- three arXiv API queries sorted by submission date: "gravitational instantons"; Schwarzschild, instanton and uniqueness; Weyl, determinant, Einstein and four-manifolds.

The newest relevant arXiv entries are December 2026 papers that the run had already found (lines 207 and 443). The run's searches covered 2026-12-05 to 2026-12-25, and the review's triage ran arXiv and INSPIRE searches on 2026-12-26. No search found a component oscillation estimate of this kind, or an unrestricted classification of AF₀ vacuum fillings.

| Work | What it does | Overlap with this submission |
|---|---|---|
| Li–Sun [LS1], Conjecture 8.1 (posing source) | Poses the uniqueness of Euclidean Schwarzschild among untwisted AF₀ instantons. | This is the problem. Not settled here. |
| Li–Sun, survey [LS2] (restated as open) | Restates the problem as open, and surveys the Hermitian classification (Theorems 5.4 and 5.7). | The run uses it only in the uniqueness step, which is not claimed. |
| Andersson–Dahl–Nilsson [ADN], Corollary 11.2 (progress source) | Settles the simply connected toric case with finitely many torus fixed points, at least one. | Assumes a torus action. The theorem here assumes no symmetry. No overlap of results. |
| Catino–Dameno [CD] | Theorem 6.3 (§I.3). §7: tetrahedral Gibbons–Hawking examples with points where α = β accumulating at a zero of W⁺, so no ρ₀ < 1 works. Also the Weitzenböck formula (Lemma 2.5), the first-order identities (Proposition 2.3) and the Gibbons–Hawking Weyl formula (7.9) used here. | The closest work. The uniqueness consequence is theirs (§I.3). They give no component oscillation estimate. |
| Li [Li] | Classification of Hermitian non-Kähler gravitational instantons with non-Euclidean volume growth: Kerr, Chen–Teo, Taub–bolt, reversed Taub–NUT. | Used inside Catino–Dameno's Theorem 6.3. This preparation read only its abstract (the run read its main theorem statements and searched its full text); its proof was not checked. |
| Wu [Wu] | Subharmonic functions of \|W⁺\|² and det W⁺ on simply connected compact Einstein four-manifolds of positive scalar curvature, using refined Kato; conformally Kähler if and only if det W⁺ > 0. | A related scalar method; the run's H belongs to this family. Wu uses refined Kato, while the run uses the full Bianchi structure at a contact point. A different statement; no overlap. |
| Li–Zhang [LZ]; Physics Commons #7695, #7696, #7697 (upheld challenges) | For complete noncompact Ricci-flat four-manifolds with quadratic curvature decay, \|Rm\| ≤ C(1+r)⁻²: a unique asymptotic cone, which is a flat metric cone from an explicit list. As an application, a complete Ricci-flat metric on a four-manifold with the integral homology of ℝ⁴ is Euclidean or Taub–NUT up to scaling (in #7697 as quoted: complete noncompact Ricci-flat with H₁(M,ℤ) = 0 and b₂(M) = 0). The three challenges record that this answers PC-13013 (every blow-down is a metric cone), PC-13014 (the blow-down is unique), both for smooth complete noncompact oriented Ricci-flat four-manifolds with \|Rm\| = O(r⁻²), and PC-13019 (complete Ricci-flat metrics with \|Rm\| ≤ Cr⁻² outside a compact set on a manifold homeomorphic to ℝ⁴). They note that the authors disclose AI assistance. | Neighbouring problems. Nothing on AF₀ Schwarzschild uniqueness. Context only. The review and this preparation read only the abstract of [LZ]; its proofs were not checked. |
| Physics Commons #7824 (PC-13010, a partial result) | For simply connected toric gravitational instantons with n ≥ 2 torus fixed points and an ALF end: uniqueness up to scale of an ALF⁻ metric with given rod word and degree index at a fixed asymptotic parameter, and nonexistence when a cone invariant μ is ≥ 0; it excludes 16 candidate rod words with 6 ≤ n ≤ 8. It relies on propositions of [ADN] and on certificates of arXiv:2611.03750. | Assumes a torus action and an ALF end. Unrelated to the theorem here. |

No Physics Commons submission or challenge on PC-13017 was found.

## I.7 How this was checked

- **By the solver.** The run's programs `check_weyl_oscillation.py` and `check_fixed_oscillation.py` belong to a suite of 144 programs. The run's "independent" checks are second implementations by the same agent. The final regression of the run was still running when the session ended (§I.8). A later triage replay in a fresh container matched all 144 saved outputs. In that replay one command failed: the run's link checker `research/audit-circle-reports.py`, which stops on a LaTeX bracket in `simple_components.md`. No claimed result depends on it, and it is not included.
- **By a deep review.** A separate review agent (Claude, of the same model family as the preparing agent and a different model from the solver) re-derived every step of the theorem by hand. It wrote its own code, which imports nothing from the run (`verify/review/`, copied unchanged), and checked the steps as listed in §I.2. It also ran a falsification sweep over random multi-centre Gibbons–Hawking configurations (not included), which found nothing near the bound. It found no error. It did not audit the run's AF₀ inputs (§I.3) or every error term of the sharpness proof.
- **By the preparing agent.** Part II was built by a script from the run's file, and a second script checked that it is verbatim. `bash verify/run.sh` was run from empty copies of `verify/` three times: in the pinned Python 3.12.16 environment, in a fresh virtual environment built from `verify/requirements.txt`, and in a Python 3.10 virtual environment with the same pinned packages. All steps passed each time, and the outputs agree line for line apart from the date, the version line and the timings. The output of the first run is `check_output.txt`. The three runs took 6, 10 and 13 minutes on one core of a shared node; almost all of the time is spent in `sharp36.py`.
- **Round-off.** One assertion of the run's `check_weyl_oscillation.py` compares a double-precision quadrature with the closed form of w_t(1) to within 5e-13. That tolerance is close to double-precision round-off, so this assertion could fail with another SciPy version. It is a consistency check, not a proof step: the proof uses the closed form and the convexity argument. The other pass criteria are exact (SymPy or rational arithmetic), use mpmath at 55 to 115 digits, or have wide margins.
- **No human** has checked the proofs.

## I.8 Timing and history (from `log.md` and `trace/`)

- The run lasted from 2026-12-24T09:26:23Z to 2026-12-25T09:16:51Z (the end recorded by the harness). The log entries carry `date -u` stamps written by the agent.
- For about 22 hours the agent pursued other routes, for example symmetry criteria, mass and curvature estimates, toric families and Cauchy-data tests. None of them is part of this submission.
- The claimed theorem came late. At 07:49Z on 2026-12-25 the agent tested a weaker oscillation factor. The log entry headed 08:00:13Z records the proof of the strict 2/√3 bound and the Bernstein certificate. The entry headed 08:08:37Z records the 36-pole family, and the entry headed 08:23:57Z a replay of 138 programs. In `trace/` these steps are at seq 12749–13141.
- The last hour went to side results that are not claimed, among them headline sentence 2 (entry 09:09:44Z).
- The harness's Stop hook refused 21 attempts by the agent to stop, from 2026-12-24T09:50Z to 2026-12-25T04:56Z. Each time it sent an automated prompt that gave the time remaining and asked for an adversarial review of the result (find the weakest step and test it) and then an attack on the main open part with an approach not yet tried. Log entries such as the one headed 2026-12-24T13:37:38Z ("After the 19 h 53 min stop-hook prompt …") record the agent's responses. These prompts are not in the Codex stream, and so they are not in `trace/`. Nor are the task prompt, the summaries of the session's 49 automatic context compactions, from which the agent continued each time, the other inputs that Codex adds by itself, and the code of the agent's tool calls (see `trace/README.md`). The hook's log has no allow line: after 04:56Z the agent did not try to stop again.
- The Codex session was cut off at about 09:11Z, about 15 minutes before the deadline, when the compute allocation that hosted it ended; the final regression replay was then still running. The harness did not restart or resume the session (exit.json: resumes 0; 572 s were left, below the 900 s resume threshold).

## References (Part I)

- [LS1] M. Li, S. Sun, Gravitational instantons and harmonic maps, arXiv:2507.15284, Conjecture 8.1.
- [LS2] M. Li, S. Sun, Geometry of gravitational instantons, arXiv:2606.10443.
- [ADN] L. Andersson, M. Dahl, G. Nilsson, On the Geroch conjecture for toric gravitational instantons, arXiv:2610.41875, Corollary 11.2.
- [CD] G. Catino, D. Dameno, Conformal Kähler rigidity of Einstein four-manifolds, arXiv:2607.21538, Lemma 2.5, Proposition 2.3, Theorem 6.3, §7 and (7.9).
- [Li] M. Li, Classification results for conformally Kähler gravitational instantons, arXiv:2310.13197 (abstract only, read by the preparing agent).
- [Wu] P. Wu, Einstein four-manifolds with self-dual Weyl curvature of nonnegative determinant, arXiv:1903.11818.
- [LZ] M. Li, R. Zhang, On the structure and asymptotic geometry of gravitational instantons, I, arXiv:2612.10407.
- Physics Commons issues #7695, #7696, #7697 and #7824 (github.com/OpenRSI-Foundation/physics-commons).

---

# Part II. The proof: verbatim excerpts of the run's write-up

*This part copies, verbatim, every passage of the run's write-up `solution/solution.md` on which the claimed results of Part I depend:*

- *II.1: the theorem and its proof, lines 38–108 (the statement, "Comparison functions" and "The contact Laplacian");*
- *II.2: "Sharpness on complete gravitational instantons", lines 170–207 (the 36-centre Gibbons–Hawking family, and the run's paragraph on prior work);*
- *II.3: the heading of "A weighted scalar equation" (line 238, the target of two links in II.1) and lines 255–265 (the divergence-free Bianchi columns, the norm identities, the Weitzenböck formula and the eigenvalue-perturbation formula);*
- *II.4: the heading "Checks, scope, and literature" (line 429, the target of a link in II.2) and its two paragraphs on the literature and the limits of the search, lines 441 and 443.*

*Line numbers, headings, anchors and the mathematics are the run's own. Nothing was renumbered or rephrased. The run writes its mathematics with `\( \)` and `\[ \]`.*

*Editorial changes are only these:*

- *the headings "II.1" to "II.4", and a line in square brackets before each excerpt giving its source lines;*
- *omitted ranges, marked "Omitted from this document";*
- *the tag `[not included]` after each reference to material that is not in this document, and after each link to a file of the run that is not in `verify/`.*

*Links to `check_weyl_oscillation.py`, `check_fixed_oscillation.py`, `weyl_oscillation_checks.txt` and `fixed_oscillation_checks.txt` name files of the run. Byte-identical copies are in `verify/solution/`, and `verify/run.sh` runs the two programs and compares their output with the two saved files. Links to `../research/…` point to the run's saved search records, which are not included. Where the run says "independent", it means a second implementation by the same agent.*

*Some copied sentences go beyond the claim of Part I. Part I, §I.0 lists them. In particular, the uniqueness sentences of line 45 are not claimed as new (Part I, §I.3), and the phrase "even when the component approaches Weyl zeros" in line 441 is not claimed. Where Part II and Part I differ, Part I states what is claimed.*

*The rest of the run's write-up is not part of this submission: the other 319 of the 443 lines of `solution.md`, the 69 further Markdown reports in the run's `solution/` directory (among them the 1 MB `additional_results.md`), and its 143 further programs there.*

## II.1 The theorem and its proof (`solution.md`, lines 38–108)

*[solution.md, lines 38–108]*

## Sharp oscillation on a negative-determinant component

Let \(W\) be either chiral Weyl operator and \(N=(\operatorname{tr}W^2)^{1/2}\). If \(\Omega\) is a nonempty component of \(\det W<0\) with compact closure and nonempty boundary in an oriented Ricci-flat four-manifold, then
\[
             \boxed{\quad \max_{\partial\Omega}N
                    =\sup_\Omega N>\frac{2}{\sqrt3}\inf_\Omega N .\quad}
\]
The factor is optimal in this class, including for smooth complete gravitational instantons. For PC-013017 each negative component has compact closure by the positive mass monopole [not included]. Every competitor has a negative component in **each** chirality. Indeed \(J\ge0\) implies \(b\le0\le a\) for the ordered eigenvalues. The chiral block is nonzero on the tail and the volume growth is cubic. The uniform eigenvalue pinching theorem, Hermitian classification and descent [not included] then give Schwarzschild. Thus a componentwise bound \(\sup_\Omega N\le(2/\sqrt3)\inf_\Omega N\) throughout the negative components of even one block suffices for uniqueness. [The end and descent](#the-end-its-mass-and-algebraic-speciality) [not included] · [Catino–Dameno, Theorem 6.3](https://arxiv.org/abs/2607.21538)

### Comparison functions

Write \(a\ge b\ge-L\) for the roots of \(W\), put \(I=N^2\), \(J=\operatorname{tr}W^3=3\det W\), and set \(s=(a-b)^2/L^2\). In \(\Omega\), \(L>0\) is smooth and \(0\le s<1\). At a nonzero boundary point \(s=1\). We have
\[
 I=(3+s)L^2/2,\quad -J=3(1-s)L^3/4,\qquad
 \Delta I=2|\nabla W|^2-12J>0,\quad \Delta L\ge(3-s)L^2>0.
\]
Here \(\Delta=\operatorname{div}\nabla\). The last inequality is the formula for the simple bottom eigenvalue of \(\Delta W=-6W^2+2I\mathbf1\), including its nonnegative eigenvector derivative terms. It also holds at a double top. Compactness puts the maximum of \(N\) on the boundary. The result follows at once when \(N_-=\inf_\Omega N=0\). Otherwise \(N>0\) on the closure and \(\max_{\bar\Omega} L=\max_{\partial\Omega}N/\sqrt2\). [Eigenvalue formulas](#a-weighted-scalar-equation) · [Weitzenböck and Bianchi identities](https://arxiv.org/abs/2607.21538)

Put \(w=\log(N/N_-)\), \(w_*=\frac12\log(4/3)\), \(w_0(s)=\frac12\log(1+s/3)\). Suppose \(\max w\le w_*\). The maximum principle for \(L\) then gives \(w\le w_0(s)\), strictly in the interior. Thus \(m_0=\min_{\bar\Omega}s>0\), since \(w\ge0\) and \(w_0(0)=0\). Also \(m_0<1\). This disposes of double eigenvalues before any division by \(s\).

For \(0<t<1\) take \(c=9/20\), \(d=t(1-c+ct)<t\), and define
\[
 w_t(s)=\int_t^s\frac{v\,dv}{2(3+v)(v-d)}
       =\frac{3\log((3+s)/(3+t))+d\log((s-d)/(t-d))}{2(3+d)}
       \qquad(t\le s\le1).
\]
Two facts give a first interior contact. First, \(w_t(1)>w_*\) for every \(t>0\). Indeed the sign of \(2(3+d)[w_t(1)-w_*]/t\) equals the sign of
\[
 (1-c+ct)\log\!\left[\frac34\left(1+\frac1{ct}\right)\right]
       -\frac3t\log(1+t/3).
\]
Write the two terms as \(A(t)-B(t)\), including their positive prefactors. Then \(A''=[1-c+c(1-2c)t]/[t^2(1+ct)^2]>0\) and \(A'(1)=c\log(29/12)-1/(1+c)<c-1/(1+c)<-1/6\), since \(29/12<e\). Also \(-B'(t)\le1/6\), by \(\log(1+u)-u/(1+u)=\int_0^u x(1+x)^{-2}dx\le u^2/2\). Thus \(A-B\) decreases to \(A(1)-B(1)=\log(261/256)>0\). In particular \(w_t(1)-w_*\ge t\log(261/256)/8\). Second, uniformly on \(m_0\le s\le1\),
\[
       w_t(s)-w_0(s)=\frac{1-c}{6}\,t\log(1/t)+O_{m_0}(t)
           \qquad(t\downarrow0).
\]
This follows by inserting \(d=(1-c)t+ct^2\) and \(t-d=ct(1-t)\) in the closed formula. [Exact certificate and independent quadrature](check_weyl_oscillation.py)

For small \(t>0\), \(w-w_t(s)<0\) throughout \(\bar\Omega\). At \(t=m_0\) it is nonnegative at a minimizer of \(s\), where \(w_t(s)=0\). The maximum over the compact closure varies continuously with \(t\) for \(0<t\le m_0\). At some intermediate parameter it equals zero. At the boundary it is strictly negative because \(s=1\) and \(w_t(1)>w_*\). The contact is therefore an interior maximum at a simple spectrum. This argument includes equality in the proposed oscillation pinching and needs no boundary regularity.

### The contact Laplacian

Discarding a spatial constant, the function \(w-w_t(s)\) at a fixed \(t\) equals
\[
 H=\log L+\frac{d}{2(3+d)}\log\!\frac{3+s}{s-d}.
\]
Put \(y=1-d/s\), so \(c(1-s)\le y<1\) wherever \(s\ge t\). The lower bound follows from \(y(t)=c(1-t)\) and monotonicity in \(s\). The exact identity \(y\,dH=d\log L-(1-y)\,dw\) gives, at a critical point,
\[
 d\log L=(1-y)dw,\quad ds=2(3+s)y\,dw,\qquad
 y\Delta H=\Delta\log L-(1-y)\Delta\log N+
                      2(3+s)y(1-y)|dw|^2/s .
\]
The derivative-free part of this Laplacian is
\[
              L\frac{s(9-s)+9y(1-s)}{3+s}>0 .
\]
The part quadratic in \(\nabla W\) is also nonnegative. To check this, rescale the values of \(W,\nabla W\) by the same constant at the point to have \(L=1\) in the quadratic, and write \(r=\sqrt{s}\). Use the quaternionic covector rotation \(J_1J_2\) from the [Bianchi calculation](#a-weighted-scalar-equation) on \(dw,da,db\), obtaining \(h,u,v\), respectively. With \(x=(\nabla W)_{12}\), the other two off-diagonal entries have norms \(|x+u|\) and \(|x-v|\). Tracing the invariant gradients gives
\[
            u+v=(1-y)h,\qquad r(u-v)=(s+3y)h .
\]
With \(D=|u|^2+|v|^2+|u+v|^2+2(|x|^2+|x+u|^2+|x-v|^2)\), the quadratic is
\[
 4\left(\frac{|x+u|^2}{3+r}+\frac{|x-v|^2}{3-r}\right)
       -(1-y)\frac{D}{I}
       +(1-y)\left(1+y+\frac{2(3+s)y}{s}\right)|h|^2 .
\]
Here the first term is the eigenvector derivative in \(\Delta L\) and the second comes from \(\Delta I\). Put \(K=(9-s)y-3(1-s)>0\), using \(c(9-s)>3\). The coefficient of \(|x|^2\) equals \(12K/[(9-s)(3+s)]\). Completing its square gives the minimum over \(x\) as \(y(1-y)|h|^2 P/(sK)\) with
\[
      P=(5s-45)y^2+(-3s^2-4s+63)y+7s^2+11s-18.
\]
This is concave in \(y\). At \(y=1\) it equals \(4s(3+s)\). At \(y=c(1-s)\) it equals \((1-s)(99+106s-189s^2)/80>0\), by concavity of the last factor and its two endpoint values. Thus \(\Delta H>0\) at contact, a contradiction. The algebra holds in either chirality and also when \(dw=0\) at a simple root. [Exact square and independent twenty-component tensor checks](weyl_oscillation_checks.txt)

*[Omitted from this document: solution.md lines 109–169, the subsection "Consequences near the optimal factor" (near-equality behaviour, wall distance and gradient rates, with the Bochner constant C=160 of line 149). Not claimed (Part I, §I.0).]*


## II.2 Sharpness on complete gravitational instantons (`solution.md`, lines 170–207)

*[solution.md, lines 170–207]*

### Sharpness on complete gravitational instantons

There are smooth complete multicenter Gibbons–Hawking metrics with relatively compact negative-determinant components whose ratios \(\sup N/\inf N\) tend to \(2/\sqrt3\). Their circle bundles over the sphere at infinity have nonzero Chern number. This proves sharpness of the component inequality for complete Ricci-flat metrics with cubic volume growth. Sharpness restricted to exactly untwisted fillings is open.

Take cylindrical base coordinates \((\rho,\phi,z)\). For \(k\to\infty\) define
\[
 q=\rho^2-1,\quad f=-q/2+3q^2/16+(k-9/2)q^3/48,\quad
 P_k(\rho,z)=\sum_{j=0}^3\frac{(-1)^j z^{2j}}{(2j)!}
                         (\partial_{\rho\rho}+\rho^{-1}\partial_\rho)^j f .
\]
This is an axisymmetric harmonic polynomial, since the fourth radial Laplacian is zero. At \(\rho=1\), \(f'=-1,\ f''=1/2,\ f'''=k\). On the tube about the unit ring, put \(X=k(\rho-1),\,Y=kz\). In the orthonormal base frame \((e_\rho,e_z,e_\phi)\) the Euclidean Hessian tends, uniformly for \(X^2+Y^2\le1\), to
\[
       A(X,Y)=
       \begin{pmatrix}1/2+X&-Y&0\\-Y&1/2-X&0\\0&0&-1\end{pmatrix}.
\]
Indeed the entries are \(P_{\rho\rho},P_{\rho z},P_{zz},P_\rho/\rho\). At the ring \(P_{\rho zz}=-k-3/2\) by harmonicity and \(z\)-parity removes the other mixed terms there. Taylor's formula gives an \(O(1/k)\) error on this tube, as the polynomial coefficients through degree six are \(O(k)\). The polynomial and its gradient stay bounded on the tube. [Symbolic uniform limit and full-metric checks](check_weyl_oscillation.py)

The complete realization uses **36 equal poles**, all of charge \(1/72\), on the unit sphere, with constant \(V_\infty=1/2\) and fiber period \(4\pi/72\). In particular both the end data and the topology are fixed. Put \(b_k=k^{-4}\), \(\alpha=b_k^6/k^2\), and shrink the unit-ring construction by \(b_k\). The target harmonic polynomial in physical base coordinates is
\[
                  V_{\rm tar}(x)=1+\alpha[P_k(x/b_k)-P_k(0)] .
\]
It suffices to prescribe its Taylor coefficients through degree six at the origin. The degree \(l\) solid harmonic in \(P_k\) is \(h_l |x|^l\mathcal P_l(z/|x|)\), with Legendre polynomial \(\mathcal P_l\). Evaluating on the axis gives
\[
      (h_2,h_4,h_6)=(-(2k-37)/16,\;-(2k-15)/12,\;-(2k-9)/30).
\]
All odd coefficients vanish. Use latitudes \(\pm\sqrt{u_j}\), \(1\le j\le3\). Place six equally spaced longitudes on each northern ring and shift their southern partners by \(\pi/6\). This kills all nonzonal spherical harmonics through degree six. The only nonzero longitude frequency to survive the six rotations could be six in degree six. The half-step multiplies that mode by minus one, and its latitude factor is even. Reflection kills the odd zonal harmonics.

With total pole mass \(1/2\), put \(a_l=2\alpha h_l/b_k^l\). Choose the three latitudes by
\[
 \frac13\sum_j\mathcal P_l(\sqrt{u_j})=a_l,\quad l=2,4,6.
\]
Explicitly their first three mean powers are \(v_1=(1+2a_2)/3,\ v_2=(8a_4+30v_1-3)/35,\ v_3=(16a_6+315v_2-105v_1+5)/231\). Newton's identities form one monic cubic from the power sums \(3v_i\). All \(a_l\to0\). At zero targets the cubic is \(u^3-u^2+u/5-1/105\), with a sign change across each of \((1/16,1/12),(1/6,1/5),(3/4,4/5)\). The perturbed cubic has three distinct roots in \((0,1)\) for large \(k\); all 36 sites stay uniformly separated. The spherical expansion of \(|x-n|^{-1}\) on the unit sphere now gives exactly the degree-six Taylor polynomial \(V_{\rm tar}\) for \(V=1/2+\sum_j(72|x-n_j|)^{-1}\). The family of complete metrics converges smoothly in a fixed neighborhood of the origin. [Explicit sites, spherical moments and curvature code](check_fixed_oscillation.py) · [Gibbons–Hawking smooth completion and curvature, §7](https://arxiv.org/abs/2607.21538)

On \(|x|\le2b_k\), the derivatives of order \(j\le3\) of \(V-V_{\rm tar}\) are \(O(b_k^{7-j})\). The pole distances are bounded below, so uniform Taylor bounds apply. Put \(X=k(\rho/b_k-1),\,Y=kz/b_k\) in physical coordinates and \(\lambda_k=\alpha/b_k^2=b_k^4/k^2\). In the Gibbons–Hawking metric \(g=V|dx|^2+V^{-1}(d\tau+\omega)^2,\ d\omega=*dV\), the nonflat chiral matrix is \(V^{-3}[V\operatorname{Hess}V+|\nabla V|^2\mathbf1-3dV\otimes dV]\). On the rescaled tube \(X^2+Y^2\le1\), \(V\to1\) and \(|\nabla V|=O(\alpha/b_k+b_k^6)\). The scaled Hessian remainder is \(O(b_k^5/\lambda_k)=O(k^{-2})\). Consequently \(W/\lambda_k=A(X,Y)+O(1/k)\). This limit holds also after one derivative in \(X,Y,\phi\). A physical transverse derivative costs a coordinate multiplier \(b_k/k\), and the angular derivative has multiplier \(O(b_k)\) in Cartesian coordinates plus the bounded derivative of the moving frame. For the leading harmonic polynomial the differentiated limits follow from the same finite Taylor expansion. Direct evaluation of the actual 36-pole, nonlinear matrices at \(k=40,160,640\) gives maximum sampled Frobenius errors \(0.07063238,\ 0.01814258,\ 0.004567721\). These samples check the uniform analytic limit. [Numerical archive](fixed_oscillation_checks.txt)

Writing \(v=(X^2+Y^2)^{1/2}\), one has \(\det A=v^2-1/4\) and \(\operatorname{tr}A^2=3/2+2v^2\). For every fixed \(0<\eta<1/4\) the solid tube \(v\le1/2-\eta\) is negative for large \(k\); its enclosing surface \(v=1/2+\eta\) is positive. The wall between is a single smooth radial graph, by uniform \(C^1\) convergence and the strictly positive limiting radial derivative in this collar. Thus the closure of the enclosed negative component is \(D^2\times T^2\): the preimage of the solid base torus is a trivial circle bundle since its second cohomology is zero. Inside it the repeated-largest-eigenvalue locus is a smooth two-torus. Indeed the simple bottom projection near the disc converges in \(C^1\) to the azimuthal projection. Orthonormalizing the projected meridian frame on the upper plane, its two trace-free entries (half the diagonal difference and the off-diagonal entry) tend in \(C^1\) to \((X,-Y)\). For each \(\phi\), the identity linearization after reversing the second sign and the inward contraction on a small fixed disc give one zero, depending smoothly and periodically on \(\phi\); the limiting pair is bounded away from zero off that disc. Lifting the resulting circle gives the torus. The uniform norm limit, followed by \(\eta\downarrow0\), gives \(\inf N/\lambda_k\to\sqrt{3/2}\), \(\sup N/\lambda_k\to\sqrt2\). These examples have the same nonzero bundle degree 36 throughout. [Direct checks](fixed_oscillation_checks.txt) · [Topical and dated search](../research/fixed-oscillation-searches.txt) [not included]

Wu computes the invariant Laplacians and Catino–Dameno derive chiral eigenvalue rigidity under a global spectral pinching condition. The listed problem sources classify toric or Hermitian metrics. The oscillation comparison above controls the scalar magnitude on individual components and supplies complete sharp examples. The topical and December 5–25 arXiv searches found no matching component estimate and no unrestricted AF₀ vacuum classification. [Wu](https://arxiv.org/abs/1903.11818) · [Catino–Dameno](https://arxiv.org/abs/2607.21538) · [Targeted searches](../research/weyl-oscillation-searches.txt) [not included] · [December searches and their limits](#checks-scope-and-literature)

*[Omitted from this document: solution.md lines 208–237: the paragraphs on prescribed untwisted exteriors (line 209) and nearby positive curvature (line 211), and the section "The end, its mass, and algebraic speciality" (lines 213–236: the AF₀ expansions and mass monopole, the speciality index, the Hermitian classification step and the descent). Not claimed (Part I, §I.0).]*


## II.3 The eigenvalue and Bianchi facts used in II.1 (`solution.md`, lines 238 and 255–265)

*[solution.md, line 238]*

## A weighted scalar equation

*[Omitted from this document: solution.md lines 239–254: the weighted scalar estimate on the positive-determinant set J>0, which the claimed results do not use.]*

*[solution.md, lines 255–265]*

At a simple spectrum, choose a local orthonormal eigenframe and set \(x=(\nabla W)_{12}\), \(y=(\nabla W)_{13}\), \(h=(\nabla W)_{23}\), all covectors. The covectors \((\nabla W)_{ii}\) are \(da,db,dc\). For each normalized eigenform multiplied by \(\sqrt2\), let \(J_i\) denote its orthogonal skew action on covectors and put \(K=J_1J_2\). These maps square to \(-1\) and \(K=\pm J_3\), with either sign allowed. The divergence-free Bianchi columns give
\[
 J_1da+J_2x+J_3y=0,\qquad J_1x+J_2db+J_3h=0 .
\]
Multiplying by \(J_3\) and taking norms yields \(|y|^2=|x+Kda|^2\) and \(|h|^2=|x-Kdb|^2\). The underlying chiral Weitzenböck identity in these conventions is \(\Delta W=-6W^2+2I\mathbf1\). [Catino–Dameno, Proposition 2.3 and Lemma 2.5](https://arxiv.org/abs/2607.21538) · [Related scalar method in Wu, §2](https://arxiv.org/abs/1903.11818)

For any simple eigenvalue \(\lambda_i\), differentiating its unit eigenvector in a parallel frame gives
\[
 \Delta\lambda_i=(\Delta W)_{ii}
       +2\sum_{j\ne i}\frac{|(\nabla W)_{ij}|^2}{\lambda_i-\lambda_j}.
\]

*[Omitted from this document: solution.md lines 266–428: the rest of the section "A weighted scalar equation" (the J>0 identity) and the sections "Comparison on an enclosure", "An obstruction in every component" and "Flux through the spectral levels". Not used by the claimed results.]*


## II.4 Literature and limits (`solution.md`, lines 429, 441 and 443)

*[solution.md, line 429]*

## Checks, scope, and literature

*[Omitted from this document: solution.md lines 430–440: the Curzon test, the eight-centre example and the checks of the J>0 identity, which serve only results that are not claimed.]*

*[solution.md, line 441]*

Li and Sun posed the unrestricted conjecture. The toric classification of Andersson, Dahl and Nilsson, Corollary 11.2, assumes simple connectivity and finitely many torus fixed points, at least one. The Hermitian classification used here [not included] has additional geometric hypotheses which the comparison detects from scalar data. Wu constructed magnitude-weighted subharmonic Weyl scalars on compact Einstein manifolds. Catino and Dameno proved a global eigenvalue pinching theorem in the noncompact setting. The scale-invariant maximum and flux comparisons above [not included] apply on positive-determinant regions of individual AF₀ fillings. The component theorem gives a uniform quantitative penetration into negative determinant, even when the component approaches Weyl zeros. The energy comparison [not included] bounds the fraction of chiral curvature there. [Li–Sun conjecture](https://arxiv.org/abs/2507.15284) · [Toric Corollary 11.2](https://arxiv.org/abs/2610.41875) · [Hermitian classification](https://arxiv.org/abs/2606.10443) · [Wu](https://arxiv.org/abs/1903.11818) · [Catino–Dameno](https://arxiv.org/abs/2607.21538)

*[solution.md, line 443]*

The saved arXiv searches include the interval December 5–25, 2026. They located Li–Zhang on asymptotic cones, Cao on periodic monopoles and ALG* instantons, and Einstein–Maxwell constructions by Araneda–Dunajski and Biquard–Gauduchon. None of the opened papers or recorded searches supplied an unrestricted vacuum AF₀ classification. The comparisons with prior work are limited to the sources checked. The outstanding step is to exclude a complete smooth core with the required negative-determinant regions in **both** chiralities. The arguments and computations here leave that possibility open. [Li–Zhang](https://arxiv.org/abs/2612.10407) · [Cao](https://arxiv.org/abs/2612.32752) · [Araneda–Dunajski](https://arxiv.org/abs/2612.39283) · [Biquard–Gauduchon](https://arxiv.org/abs/2612.38592) · [Dated search results](../research/speciality-index-searches.txt) [not included] · [Eigenvalue search](../research/weyl-maximum-searches.txt) [not included] · [Complete example and energy searches](../research/weyl-component-searches.txt) [not included]
