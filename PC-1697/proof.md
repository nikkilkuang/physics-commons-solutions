# PC-1697 · Can charged fields of nonzero spin restore weak cosmic censorship in driven AdS gravity?

# Part I. Statements, status, scope, related work and checks

This document belongs to a Physics Commons submission on PC-1697.
- **Part I** was written for this submission.
- **Part II** gives verbatim excerpts of the run's write-up `solution/solution.md`: Section 1 and the sections on which the claimed results depend (Sections 5″, 5‴ and 6.7). It keeps the run's own numbering. Omitted line ranges are marked, references to omitted material are tagged " [not included]", and the eleven editorial edits (credit, scope, "numerical" labels) are listed in §I.8.

In Part I, "§", "Theorem", "Lemma", "Corollary", "Remark" and equation numbers refer to Part II, which uses the run's numbering.

**Claim type: partial result.** The problem asks whether a charged field of spin ≥ 1 (or ½) that obeys the AdS weak gravity bound q ≥ Δ removes the unbounded curvature growth of driven Einstein–Maxwell–AdS₄ for every amplitude and profile, and whether the bound is the minimal charge. This submission answers both halves only in a model, with these restrictions:
- **the profile**: the boundary potential is A_t = a/r. It is scale invariant, **singular at r = 0** and **not localized** (it decays only like 1/r), whereas the problem asks for a localized profile. Its Einstein–Maxwell critical amplitude is known exactly, a_max = 0.677490746943573, from the point-charge solution of arXiv:1412.1830 (Sec. II.A);
- **the states**: all theorems are about **static, scale-invariant** configurations (the ansätze (5.10) and (5.16)); Theorem 9 is further restricted to **polar** ones. Static states without this symmetry (for example hovering black holes) and time evolutions are not covered;
- **the notion of "removed"**: Theorem 8 uses the criterion of arXiv:1709.07880, existence of a smooth static solution without an interior horizon at the given amplitude. Theorem 9 uses a weaker notion, a family of such solutions whose curvature is **bounded uniformly in a**;
- **the fields**: Theorem 8 is for the massless SU(2) W (Δ = 2) at four charges; Theorem 9 for heavy charged fields, and it holds for **scalars** as well as for vectors, so it shows no effect of the spin.

## I.1 The result

**Setting** (§1, §5″, §5‴). Einstein–Maxwell theory in AdS₄ (L = 1) with flat boundary metric and the normalisation of arXiv:1709.07880, in which the AdS weak gravity bound is q ≥ Δ. The charged vector is the W of an SU(2) gauge field, W = (A¹ − iA²)/√2, with Δ = 2 for pure Einstein–Yang–Mills, and for Δ > 2 a Higgsed SU(2) with a frozen adjoint Higgs field (m² = (Δ−1)(Δ−2), gyromagnetic ratio 2). The boundary potential is A³_t = a/r with no source for W. Static, scale-invariant configurations are written in the form (5.10) (massless W) or (5.16) (with a mass, W may also have a component along the distance s from the axis), with all fields functions of s.

**Theorem 8** (§5″). Massless W, profile a/r, configurations of the form (5.10).
- (a) *Known; re-derived by the run.* With W = 0 a regular configuration exists if and only if a ≤ a_max = 0.677490746943573. This is the point charge of arXiv:1412.1830, Sec. II.A (eqs. (II.10)–(II.11)), whose two branches meet at a_λmax ≈ 0.678 at λ = (√33−3)/2; `pointcharge_check.py` verifies that solution and this value symbolically.
- (b) For q = 3/2, 8/5, 2 and 12/5 (q/Δ = 0.75, 0.8, 1 and 1.2) and **every** a ≥ a_q = 0.6774, 0.677, 0.65 and 0.6 there is a regular configuration with W ≠ 0, without a horizon at finite r, with R_abcdR^abcd ≤ K_q = 132.4, 100.6, 53.7 and 43.5, the same for all a.
- **Corollary 6.** For each of these charges there is a regular static horizonless solution of the form (5.10) at every amplitude a ≥ 0 (a_q < a_max), while Einstein–Maxwell theory has none of this form for a > a_max. So, for this profile and this class of solutions, the smallest charge with static horizonless solutions at all amplitudes is at most 0.75 Δ at Δ = 2: **the weak gravity bound is not the minimal charge.**
- *Status: computer-assisted proof.* Verified integration in ball arithmetic (python-flint/Arb, 200-bit dyadic Taylor models) with a Brouwer argument, on 551 amplitude intervals; for large amplitudes (a ≥ 44.5–54.6, depending on q) a hand-derived lemma on the vacuum core (Lemma 8.1) whose estimates are encoded as constants in the program, and a degree argument (Lemma 8.2). Checked only by AI agents (§I.7).
- *Not said:* the theorem gives one static solution for each a; not that they form one family, nor their stability, nor how they are reached in time. Curvature invariants are bounded, but frame components for an observer who falls through the Poincaré horizon are not (§5″, "What the theorem does not say").

**Theorem 9** (§5‴). Let 0 < q < √2 m. For every K₀ there is a₁(K₀, q, m) such that for a > a₁ every static, polar, scale-invariant configuration of the form (5.16) with a regular axis and no horizon (α, β, ε > 0 for s > 0), with profile a/r and no source for the charged field, has sup R_abcdR^abcd > K₀. This holds for (a) the massive vector above (Δ > 2), (b) a charged perfect fluid at zero temperature (any equation of state of the stated kind, so the Thomas–Fermi description of any number of fermion species, and charged dust; a₁ independent of the equation of state), (c) a charged scalar with m² = Δ(Δ−3) > 0.
- **Corollary 7.** The range q < √2 m contains the weak gravity bound q = Δ if Δ > 3+√5 ≈ 5.236 (vector), Δ > 3(2+√2)/2 ≈ 5.121 (fluid with m = Δ − 3/2) and Δ > 6 (scalar). For such Δ, **no family of polar scale-invariant horizonless solutions with curvature bounded uniformly in a exists at the bound**, or at superextremal charges up to √2 m.
- *What it does not show.* It does not exclude a static horizonless solution at any fixed amplitude, nor families whose curvature grows with a; it gives no value of a₁; it says nothing about configurations outside (5.16) (axial or chiral W, broken scale invariance, time dependence) or about dynamics. As it holds for scalars with Δ > 6 too, it is **not an effect of the spin**. Under the criterion of arXiv:1709.07880 (a static solution at the given amplitude) it does not show that the bound is insufficient.
- *Status: proved by hand* (about two pages, Steps 1–5 and Lemma 9.1); the identities (5.17)–(5.24) and the curvature formula are derived by computer algebra from the metric and the field strengths. Checked only by AI agents (§I.7).

**Theorem 10** (§5‴), parts (i), (ii), (iii) and (v). Einstein–Maxwell theory (W = 0 in (5.16)) with profile a/r has, for every Y₀ ∈ (0, 6), a static scale-invariant solution with flat boundary metric that has an extremal horizon (a throat AdS₂ × ℝ² wrapped around the axis) at s → −∞ instead of an axis, with
- (i) χ = A_t/√(−g_tt) < 1/√2, decreasing from 1/√2 at the horizon to 0 at the boundary;
- (ii) E² ≤ 3 and R_abcdR^abcd < 144;
- (iii) a continuous amplitude a(Y₀) > β₀/√2 with a(5.99) < 0.29690, so that such a solution exists **for every a ≥ 0.2969**, in particular for every a > a_max;
- (v) a **singular horizon**: all scalar curvature invariants stay bounded, but the tidal component R(T, φ̂, T, φ̂) seen by an observer who falls in diverges like V^{γ₀−2} with 0 < γ₀ < 1 (as for almost all extremal horizons in AdS₄, arXiv:2210.02473).
- *Status: proved by hand*, with the values of a(Y₀) by verified integration (ball arithmetic, `horizon_bound.py`). Part (iv), on stability and on condensates that could branch off, uses Theorem 7 and Corollary 5, which are not included; it is **not claimed**.
- *Meaning.* For Δ > 5.236 and Δ ≤ q < √2 m, static polar scale-invariant states of bounded curvature exist at large amplitude (Theorem 10), but by Theorem 9 they cannot have a regular axis instead of a horizon. These states are not a regular alternative end state: their horizon is singular, and whether a driven system reaches them was not computed.

**Result** (as in the issue). Profile A_t = a/r (singular at r = 0, not localized), static scale-invariant configurations only. (1) Computer-assisted proof: for the massless SU(2) W (Δ = 2) with q = 0.75Δ, 0.8Δ, Δ and 1.2Δ, smooth horizonless solutions exist at every amplitude, with R_abcdR^abcd ≤ 132.4, 100.6, 53.7 and 43.5 uniformly; Einstein–Maxwell has none above a_max = 0.6775 (arXiv:1412.1830), so the weak gravity charge is not necessary there. (2) Proof: for vectors, charged fluids and scalars with q < √2 m, which includes q = Δ for Δ > 5.236, 5.121 and 6, polar horizonless solutions cannot have curvature bounded uniformly in a. (3) Einstein–Maxwell solutions with a singular extremal horizon in place of the axis exist for all a ≥ 0.2969.

## I.2 Status labels

| Statement | Where | Status |
|---|---|---|
| Theorem 8(a): W = 0 regular iff a ≤ a_max = 0.677490746943573 | §5″.1 | known (arXiv:1412.1830, Sec. II.A); re-derived by hand in the run's text; the solution and a_max checked by computer algebra |
| reduction of the field equations to (5.11)–(5.13), propagation of the constraints, polynomial form at the boundary, curvature formula | §5″.1 | computer algebra from the action (`cap_derive.py`, `cap_sys.py`) |
| Theorem 8(b) for a_q ≤ a ≤ 45.3–55.0, depending on q (finite amplitudes) | §5″.2, §5″.4 | computer-assisted proof: verified integration and Brouwer, 499 intervals |
| Theorem 8(b) for a ≥ 44.5–54.6, depending on q (large amplitudes) | §5″.3 | computer-assisted proof resting on the hand-derived Lemma 8.1 (its estimates are hard-coded in `core_lemma` of `cap_verify.py`) and on Lemma 8.2 (degree argument); 52 intervals of 1/a |
| Corollary 6 | §5″ | consequence of Theorem 8 |
| Theorem 9(a), (b), (c), Corollary 7 | §5‴ | proved by hand (pencil and paper); identities by computer algebra (`scale_invariant_identities.py`) |
| Theorem 10(i), (ii), (v) | §5‴ | proved by hand; identities and the inequality of (ii) by computer algebra (`scale_invariant_horizon.py`) |
| Theorem 10(iii): a(5.99) < 0.29690 and the table of a(Y₀) | §5‴ | computer-assisted (ball arithmetic, `horizon_bound.py`); the rest of (iii) by hand |
| Theorem 10(iv) | §5‴ | not claimed (it uses Theorem 7 and Corollary 5, not included) |
| remarks (1)–(3) of §5″.4, remarks (2)–(5) of Theorem 9, the paragraph "How a branch of condensates ends", Figure 7, Section 6.7 | §5″.4, §5‴, §6.7 | numerical evidence, not claimed; produced by programs of the run that are not in `verify/` |

## I.3 Proof maps

**Theorem 8** (the map follows the deep review).

| Step | Content | Status |
|---|---|---|
| T8(a) | the W = 0 solutions: e = 0, k₁ = k₂, β′ = ε, and ρ′² = ρ² − 1 − a²/ρ² + C/ρ with a smooth axis; a² = ρ₀²(1−ρ₀)(1+3ρ₀) ≤ a_max² | known (arXiv:1412.1830); proof by hand in §5″.1 |
| reduction | (5.10) is a consistent truncation of Einstein–Yang–Mills; (5.11) with the constraints H = M = G = 0 is equivalent to the field equations, and the constraints propagate; regular axis data form a three-parameter family; three boundary conditions (5.13) at the regular point y = 0 of a polynomial system | computer algebra |
| finite a | for a = a_c + a_h p, |p| ≤ 1: an untrusted candidate, then a rigorous bound for the defect, the error (comparison system), the singular axis (contraction), and |F_i − rξ_i| ≤ r on the cube, so Brouwer gives F = 0 for every p; also u_c > 0 (W ≠ 0) and the bound on R_abcdR^abcd | computer-assisted |
| Lemma 8.1 | vacuum core for large a: barriers for ϱ, I, \|R\|, \|J\| and integrals over regions I and II, which bound the state at x = x_M | hand-derived estimates, evaluated in ball arithmetic by `core_lemma`. **Residual risk**: a wrong inequality here would not be caught by the arithmetic. It is tested by 60-digit integrations (`cap_test.py`), not checked by a human |
| Lemma 8.2 | invertibility of T, continuity of the map 𝓜, degree 1, Tietze extension: a solution for every δ = 1/a in the interval | proof by hand; invertibility also checked directly (`cap_det.py`) |
| coverage | the intervals cover [a_q, ∞) | exact fractions (`cap_cover.py`) |

**Theorem 9.** Step 1 (bounds from sup R_abcdR^abcd ≤ K₀; k₁ ≥ c where Y ≤ 1), Step 2 (limits at "good" base points; Lemma 9.1: G ≥ 0 and N ≤ ½ in every limit, where q < √2 m enters), Step 3 (estimates to the right of a good point), Step 4 (β cannot be large everywhere, using the flat boundary metric), Step 5 (W disappears where β, ε ≳ √a, and then the potential βp cannot grow from O(√a) to a). Cases (b) and (c) change the steps as listed after the proof; for (c) the quantity k̃₁ = k₁ + ff′ replaces k₁.

**Theorem 10.** The constraint (5.29) is a first integral of (5.30); the throat is a line of fixed points with a one-dimensional unstable manifold; an invariant set gives global existence; (5.19) gives monotonicity and an AdS boundary with flat metric; (ii) is an inequality between quadratic forms whose coefficients are all ≥ 0; (iii) is the verified integration; (v) is a geodesic computation in the throat.

## I.4 What is not claimed

- **The run's headline.** The run's README and status file say that "the weak gravity bound is neither necessary nor sufficient for removing the growth of curvature" and that "superextremal charge is not sufficient for every amplitude and profile". These are not claimed. Theorems 8–10 are about static scale-invariant states for the profile a/r, not about removing the growth in time; the non-sufficiency side is only the weak statement of Theorem 9; and Theorem 9 is not specific to spin.
- **Smooth, localized profiles.** All results for the profiles a(1+r²)^{−n/2} (n = 2, 4, 8): onset of condensation, condensates and minimal charges (0.80–0.98 Δ for Δ = 2 in the run's numerics), the end of the condensates at the bound for Δ = 4, 5, 8, and the continuation of the Einstein–Maxwell branch beyond the published critical amplitudes. They are numerical, axisymmetric and limited to the channels computed (Sections 6.1–6.6 and 6.8–6.12 of the run, not included).
- **Time evolutions.** All of them (Sections 6.13–6.15 of the run, not included): polar, axisymmetric and finite-time, among them the collapse to a black hole at Δ = 4 and the massless-W evolutions. Some evolutions (M16, M16b, T24, T24b, V16, M17 and T17) violated the W equation because of a defect in a gauge condition. The run found the defect and discarded these runs; the deep review reproduced the violation. None of the evolutions is used here.
- **Spin ½.** Theorem 6 and Corollary 4 (Section 7 of the run, not included) are conditional: Theorem 6 assumes that no regular static horizonless Einstein–Maxwell solution exists at the given amplitude. That premise is known only for **scale-invariant configurations** with the profile a/r (Theorem 8(a)), not for the profile a/r in general nor for smooth profiles. Corollary 4 also assumes that the renormalised vacuum polarisation is bounded. The fermion back-reaction is computed only in the fluid approximation. The only spin-½ statement here is Theorem 9(b), for a Thomas–Fermi fluid.
- **Other theorems of the run.** Theorems 1, 2, 3, 3′, 5 and 7, Proposition 4, Corollaries 1–5 and the heavy-field limits of Section 5 (Sections 2–5′, not included), and part (iv) of Theorem 10.
- **Numerical remarks in Part II.** Remarks (1)–(3) of §5″.4 and check (5) there, remarks (2)–(5) of Theorem 9, the paragraph "How a branch of condensates ends", Figure 7 and Section 6.7 report the run's numerics. In particular, that the polar W branch at Δ = q = 5.5 ends by forming a long throat whose outer part approaches the Theorem 10 solution is **numerical evidence only**: the branch was followed to the resolution limit, and inside the throat the solution has not converged to the extremal one. The deep review re-ran `throat_compare.py` and reproduced the stated numbers.
- **A minor open discrepancy.** Not on the critical path: the run's Section 6.9 (not included) finds a curvature value that differs from arXiv:1709.07880 (its Fig. 7) by a factor of about 1.9, for unknown reasons.

## I.5 Limits

Each limit below answers a point that a checker would raise.
1. **Model profile.** The theorems concern the scale-invariant profile a/r, which is singular at r = 0 and decays only like 1/r. It is not one of the localized profiles of the problem. It is what every profile with a 1/r tail looks like far away, but the localized profiles of the problem decay faster.
2. **Symmetric states only.** Only static scale-invariant configurations are considered. Static states without this symmetry, such as hovering black holes (arXiv:1412.1830 finds them also for one profile with a 1/r tail, its profile M2), and all dynamics are not covered.
3. **Theorem 9 is weak.** It is restricted to polar configurations and excludes only families whose curvature is bounded uniformly in a. It does not show non-existence of a static solution at any fixed amplitude. It holds for scalars with Δ > 6, so it does not distinguish spin.
4. **Credit.** The Einstein–Maxwell point-charge solution, its two branches and a_max are from arXiv:1412.1830, Sec. II.A. Theorem 8(a) is that known statement, re-derived.
5. **Computer assistance.** Theorem 8 is computer-assisted. Its large-amplitude part rests on Lemma 8.1, a chain of hand-derived estimates encoded as constants in the program. A human has not verified it.
6. **Singular horizon.** The horizon of the Theorem 10 solutions is singular (divergent tidal forces), although every curvature invariant stays bounded.
7. **Numerics are not claimed.** Results for smooth profiles, massive vectors at finite Δ and all time evolutions are numerical, axisymmetric and finite-time, and the (non-)sufficiency of the bound for smooth profiles holds only in the channels computed. None of them is part of this submission.
8. **Spin ½.** The spin-½ statements of the run use the fluid approximation and an assumption on the vacuum polarisation. Here only Theorem 9(b) (fluid) is claimed.

## I.6 How to check, and what `verify/run.sh` reruns

`bash verify/run.sh` (about 15 minutes with 6 cores; Python 3.12 with `verify/requirements.txt`) runs these programs of the run, unchanged, and `verify/check.py` checks their outputs against the statements above. Its output is `check_output.txt`.
- Theorem 8:
  - `cap_cover.py` for the four charges: the intervals cover all a ≥ a_q, with exact fractions; numbers of intervals, K_q and the largest |F − rξ|/r;
  - `cap_derive.py`, `cap_sys.py`, `cap_identities.py`: the reductions, (5.14), (5.15) and the curvature formula by computer algebra, all residuals 0;
  - `pointcharge_check.py`: the point charge of arXiv:1412.1830 solves the field equations, and a_max = 0.677490746943573;
  - `cap_tm.py` (test of the arithmetic), `cap_destroy.py` (13 manipulated inputs, all rejected; the input u_c = 0 through an index error of the program rather than a check, while u → −u is rejected by the check u_c > 0), `cap_test.py` (60-digit integrations against the enclosures, a finite and a large-amplitude case);
  - `cap_check.py`: an ordinary double-precision integration of the original system (5.11) from the certified centre data of all 499 finite intervals;
  - `cap_recheck.py`: 38 of the 551 intervals proved again from the stored centre data, chosen as the first and last interval of each charge, those with the largest |F − rξ|/r and the largest curvature bound, the first and last large-amplitude interval, and three random ones per charge (seed 1697). `bash verify/run.sh full` proves all 551 again (about 20 CPU hours; the audit ran it, §I.7);
  - `cap_det.py`: the map T of Lemma 8.2 is invertible on all 52 large-amplitude intervals.
- Theorem 9: `scale_invariant_identities.py` (equations (5.17) and identities (5.18)–(5.24), (5.22′), the fluid and the scalar cases, by computer algebra) and `scale_invariant_onset.py` (six onset amplitudes of the linearised system (5.17), as an independent check against the run's PDE code); `check.py` also checks the thresholds of Corollary 7 by arithmetic.
- Theorem 10: `scale_invariant_horizon.py` (identities, the inequality of (ii), the family by ordinary integration, the tidal exponent of (v)) and `horizon_bound.py` (proved enclosures of a(Y₀)).

Not rerun: the numerical remarks listed in §I.2 (their programs are not shipped), and Theorem 10(iv).

## I.7 How this was checked

The proofs were checked only by AI agents: the run's own same-model subagents, a deep review and an audit by Claude Opus 5.5. No human has read them.
- **The run** (Claude Opus 5.6) checked its reductions by computer algebra, tested its verifier with 60-digit integrations (16,260 comparisons, largest ratio 0.91), with 13 manipulated inputs and with an ordinary integration, and proved all 551 intervals with the final program (its log counts 553: for q = 3/2 it also proved again two finite intervals, a ∈ [54.90, 55.65], that lie inside the range a ≥ 54.61 of the large-amplitude intervals and are not part of the certificates). It launched 8 subagents of the same model as referees: for Theorems 8, 9 (twice, the second time for the scalar case), 10, the other theorems, and the descriptions of the sources. They were briefed by the run and are not independent of it. Its text calls one of them "an independent reading … by a second AI agent".
- **The deep review** (Claude Opus 5.5) re-ran the algebra, the coverage, the tests of the verifier and `cap_det.py`, and proved 66 of the 551 intervals again: for each charge the critical ones, and 40 at random. All 66 were proved. It derived the curvature formula itself with sympy, and it integrated (5.11) from the certified data at six intervals with its own code. It read Lemma 8.2 and found no gap, and it spot-checked Lemma 8.1 (580 more 60-digit comparisons at the worst cell). It read Steps 1–5 and Lemma 9.1 of Theorem 9 and found no gap, but not line by line. It checked the inequality K < 144 of Theorem 10 by hand and re-ran `horizon_bound.py`. It also checked the cited passages against the papers. It found no error on the critical path. It asked for the credit, the scope and the labels of §I.8.
- **This packaging** ran `verify/run.sh` from empty copies in a pinned Python 3.12.16 environment and in a fresh virtual environment made from `verify/requirements.txt`; both ended with all checks passed (`check_output.txt`). A script checks Part II against the run's file.
- **The audit** (a further Claude Code agent, Claude Opus 5.5) ran `bash verify/run.sh full` from an empty copy in the pinned environment with 12 parallel jobs (1.2 h wall time, 12.5 CPU hours): all 551 intervals were proved again, with the interval, centre data, dev and K of the stored certificates, and all 35 checks of `check.py` passed. With its own computer algebra, not the run's, it re-derived the reductions (5.11)–(5.12) and (5.17) from the action, (5.14), the identities (5.18)–(5.24), the curvature formula and the algebra of Theorem 10 (ii), (v); by hand it re-checked steps (i)–(iv) of Lemma 8.1 and the region-I bounds of (v) against `core_lemma`, and the proof of Theorem 9 step by step. It found no error. It did not check the region-II terms, the bound on ln(εz/(k₂E₀)) and the constants of (vi)–(vii) of Lemma 8.1, nor the Taylor-model integrator beyond its tests.

## I.8 Map of Part II and editorial edits

Part II contains, in the run's order and numbering:
- §1: setting, normalisation (S with −F², charged scalar, SU(2) vector with frozen Higgs, Dirac field), the bound q ≥ Δ, the static equations (1.1), the profiles and a_max(n);
- §5″: Theorem 8 and Corollary 6, the reduction (§5″.1), finite amplitudes (§5″.2), large amplitudes with Lemmas 8.1 and 8.2 (§5″.3), and results and checks (§5″.4);
- §5‴: Theorem 9 with Corollary 7, its proof (Steps 1–5, Lemma 9.1, cases (b) and (c)) and remarks; Theorem 10 with its table and proof; the paragraphs on singular extremal horizons, on the meaning of the theorems, and on how a branch of condensates ends (numerical); Figure 7;
- §6.7: the profile a/r: exact data at the fold, polar W condensates at q = Δ, charged dust (numerical).

The eleven editorial edits. Each `old` passage occurs exactly once in the run's file.

| Edit | Where | Old | New |
|---|---|---|---|
| E1: credit (deep review, fix 2) | Section 1, definition of a_max(n) | the exact end (a fold) of the smooth static Einstein–Maxwell branch, 0.677491; | the exact end (a fold) of the smooth static Einstein–Maxwell branch, 0.677491 (known: the point-charge solution of arXiv:1412.1830, Sec. II.A, eqs. (II.10)–(II.11), whose two branches meet at a_λmax ≈ 0.678, λ = (√33−3)/2); |
| E2: credit and scope (deep review, fixes 1 and 2) | Section 5″, first paragraph | for the profile a/r, whose critical amplitude is known exactly, with only 75 % of the bound charge there is a smooth static solution without a horizon at **every** amplitude. | for the profile a/r, whose critical amplitude is known exactly (arXiv:1412.1830, Sec. II.A), with only 75 % of the bound charge there is a smooth static scale-invariant solution of the form (5.10) without a horizon at **every** amplitude. |
| E3: scope of a summary of Theorem 5 (deep review, fix 1), with the tag of the omitted Theorem 5 | Section 5″, first paragraph | Theorem 5 says that for heavy vectors (Δ ≥ 5.24) the weak gravity bound is not enough. | Theorem 5 [not included] says that for heavy vectors (Δ ≥ 5.24) the weak gravity bound is not enough for a homogeneous condensate in the planar core at large amplitude. |
| E4: credit: Theorem 8(a) is known (deep review, fix 2) | Section 5″, statement of Theorem 8(a) | (a) With W = 0 (u = ψ₂ = 0) a regular configuration exists if and only if a ≤ a_max = 0.677490746943573… | (a) (Known: the point charge of arXiv:1412.1830, Sec. II.A, with its two branches and a_max; re-derived here.) With W = 0 (u = ψ₂ = 0) a regular configuration exists if and only if a ≤ a_max = 0.677490746943573… |
| E5: credit and scope (deep review, fixes 1 and 2) | Section 5″, Corollary 6 | whereas Einstein–Maxwell theory has none of the form (5.10) for a > a_max. So the smallest charge for which regular static solutions exist at every amplitude of this profile is at most 0.75 Δ | whereas Einstein–Maxwell theory has none of the form (5.10) for a > a_max (Theorem 8(a), known from arXiv:1412.1830). So the smallest charge for which regular static solutions of the form (5.10) exist at every amplitude of this profile is at most 0.75 Δ |
| E6: scope of Theorem 9 (deep review, fix 1: polar, uniformly bounded curvature) | Section 5″.4, remark (4) | for Δ = 2 less is enough; for Δ > 5.236 the bound is not enough. | for Δ = 2 less is enough; for Δ > 5.236 the bound is not enough for a family of polar scale-invariant solutions whose curvature is bounded uniformly in a. |
| E7: throat statement marked numerical (deep review, fix 5) | Section 5‴, remark (3) of Theorem 9 | where R_abcdR^abcd = 332 on the axis and an infinite throat develops between the axis and the boundary region, as for Δ = 5. | where R_abcdR^abcd = 332 on the axis and a throat develops between the axis and the boundary region and grows longer as a increases (numerical; followed only to the resolution limit, and not converged to the extremal throat), as for Δ = 5. |
| E8: throat statement marked numerical (deep review, fix 5) | Section 5‴, remark (3) of Theorem 9 | What seems to form there is the horizon of Theorem 10 (see below). | What seems to form there is the horizon of Theorem 10 (see below; numerical evidence only). |
| E9: throat statement marked numerical (deep review, fix 5) | Section 6.7, table of W condensates, Δ = 5 | \| 219, infinite throat (an extremal horizon forms) \| | \| 219, throat grows; approach to the extremal solution of Theorem 10 (numerical) \| |
| E10: throat statement marked numerical (deep review, fix 5) | Section 6.7, table of W condensates, Δ = 5.5 | \| 332 on the axis, an infinite throat develops \| | \| 332 on the axis, a throat develops and grows (numerical) \| |
| E11: credit (deep review, fix 2) | Section 6.7, first paragraph | the Einstein–Maxwell solution is known in closed form (hyperbolic RN–AdS in conformal coordinates; `pointcharge_check.py`) | the Einstein–Maxwell solution is known in closed form (arXiv:1412.1830, Sec. II.A, eqs. (II.10)–(II.11); hyperbolic RN–AdS in conformal coordinates; `pointcharge_check.py`) |

## I.9 Prior and related work

**Physics Commons.** A search on 2026-12-28 for "PC-1697 in:title", "PC-001697", "1697", "weak cosmic censorship", "weak gravity", "Yang-Mills", "superextremal", "Einstein-Maxwell AdS", "charged vector" and "Proca" found no submission on this problem and none on a closely related one. The hits are on other problems, for example a solution on PC-1696 (#6404) and challenges on PC-1695 (#11346) and PC-1696 (#6736); the hit #1697 is a review of a solution on PC-90040. The run used none of them.

**Literature.** "Opened" says who opened the source: "the run" means that it is in the run's `papers/` folder and cited by it; the abstract pages of the five works below were also opened for this packaging.

| Work | What it has | Overlap with this submission | Opened |
|---|---|---|---|
| Horowitz, Iqbal, Santos, Way, *Hovering black holes from charged defects*, Class. Quantum Grav. 32 (2015) 105001, arXiv:1412.1830 | Sec. II.A: the exact "point charge" solution of Einstein–Maxwell–AdS₄ for the potential a/r, eqs. (II.10)–(II.11), with two branches that meet at a_λmax ≈ 0.678, λ = (√33−3)/2; hovering black holes above a critical amplitude for several profiles (its Table I); on its marginal profiles (1/r tails), "We were unable to extend our marginal profiles above this value" | **Theorem 8(a) is this known result**, re-derived. The solutions of Theorem 10 are not in this paper, as far as the run and the deep review found: its point charge has a smooth axis, and its extremal horizon is the AdS₂ horizon η = 0 of the coordinates (II.9), not a horizon in place of the axis | the run; Sec. II.A and the quote checked by this packaging and by the deep review |
| Crisford, Horowitz, Santos, *Testing the weak gravity–cosmic censorship connection*, Phys. Rev. D 97 (2018) 066005, arXiv:1709.07880 | numerically, for smooth profiles, a charged scalar condenses before the critical amplitude exactly when q ≥ Δ (its normalisation, used here); the criterion "a smooth static solution without horizon exists" | the normalisation and the criterion. Theorem 9(c) (scalar, profile a/r, Δ > 6) is about a different profile and a weaker notion; there is no contradiction with its data, which are for Δ ≤ 6 (onset) and Δ = 2 (nonlinear) | the run; abstract |
| Song, Cui, Wang, *Weak cosmic censorship with SU(2) gauge field and bound on charge-to-mass ratio*, arXiv:2207.11703 (the problem's "progress" source) | the massless SU(2) vector in one channel (axial) for the smooth profile n = 4: onset and back-reacted condensates, with a minimal charge that decreases with the amplitude and tends to 0.78 Δ in our units; it does not compare it with the bound | that less than the bound suffices at large amplitude for the massless W is numerically known from its data. New in Theorem 8: a proof at every amplitude, for the profile a/r and the polar channel | the run; abstract; the deep review checked its Fig. 5 and the factor 2 of the normalisation |
| Horowitz, Kolanowski, Santos, *Almost all extremal black holes in AdS are singular*, arXiv:2210.02473 | near-horizon tidal forces of generic extremal horizons in AdS₄ diverge, while all scalar curvature invariants stay finite | Theorem 10(v) is an instance | the run; abstract; quotes checked by the deep review |
| Harlow, Heidenreich, Reece, Rudelius, *The weak gravity conjecture: a review*, arXiv:2201.08380 | poses the problem (its Sec. 7.3); no computation for spin ≥ ½ | none | the run; abstract |

**Newer work.** An arXiv search on 2026-12-28 (two queries of the arXiv API on "cosmic censorship" with "weak gravity", or with AdS and vector, Yang–Mills, fermion or Proca) found nothing on this question after the problem's literature date of 2026-11-30.

**What is new, as far as the run and the deep review could find:** the existence at every amplitude for the profile a/r below the bound (Theorem 8(b)), the statement of Theorem 9, and the family of Theorem 10. Theorem 8(a) is not new.

## I.10 Sources

Opened by the run (its `papers/` folder) and, for their abstract pages, by this packaging: arXiv:1412.1830, 1709.07880, 2207.11703, 2210.02473, 2201.08380 (https://arxiv.org/abs/<id>). The run opened 15 further papers (arXiv:0805.2960, 0901.1160, 0908.3677, 0909.3557, 0911.4999, 1008.2828, 1112.3979, 1201.2132, 1604.06465, 1610.03496, 1702.05490, 1901.11096, 1906.00235, 2008.02513, 2401.07866), on which none of the claimed results depends.

---

# Part II. The run's write-up: verbatim excerpts on the critical path

*This part consists of excerpts of the run's file `solution/solution.md` (250,141 bytes, 1,639 lines, sha256 cf9f66231eb4a637ce0eec83fea6c5ba38c689268de8a5d12b57c24375296378): its title line, Section 1 (setting and conventions), Sections 5″ and 5‴ (Theorems 8, 9 and 10 with their proofs, checks and remarks) and Section 6.7 (the profile a/r). These are the sections on which the results of Part I depend. They keep the run's own section, theorem, lemma, remark and equation numbers.*
- *Each omitted range of lines is replaced by one line "[Not included: lines a–b of the run's solution.md, …]".*
- *References inside the copied text to material that is not included carry the tag " [not included]".*
- *The copied text differs from the run's file in eleven editorial edits. Each replaces a passage that occurs exactly once in the original, and each was asked for by the deep review:*
  - *credit to arXiv:1412.1830, Sec. II.A, for the exact point-charge solution, its two branches and a_max (edits E1, E2, E4, E5 and E11, in Section 1, the first paragraph of Section 5″, the statement of Theorem 8(a), Corollary 6 and Section 6.7). Theorem 8(a) is marked as a known statement that the run re-derives;*
  - *scope (E2, E3, E5, E6): the existence statement is for scale-invariant solutions of the form (5.10); the run's one-line summary of Theorem 5 (not included) is restricted to what that theorem is about, a homogeneous planar condensate; remark (4) of Section 5″.4 now carries the two qualifiers of Theorem 9, "polar scale-invariant" and "bounded uniformly in a";*
  - *the throat statements are marked as numerical (E7 and E8 in remark (3) of Theorem 9, E9 and E10 in the table of Section 6.7). The run's text said "an infinite throat develops" and "an extremal horizon forms".*

  *The list with the old and the new text of each edit is in Part I, §I.8.*

*A script checks that this part equals the run's text with exactly these edits and tags, and that the omitted ranges are the ones marked.*

*Names and paths.*
- *The programs named in the text as `code/…` or by their names, such as `cap_verify.py`, and the certificates `data/cap_*.json` are in `verify/code/` and `verify/data/`, unchanged. `verify/run.sh` reruns the ones listed in Part I, §I.6.*
- *Not shipped: `radial_branch.py`, `throat_compare.py`, `a_over_r_modes.py`, `dust_n1.py`, `scale_invariant_scalar.py`, `scalar_shoot.py` and `horizon_modes.py`. They produce the numerical remarks of Sections 5″.4, 5‴ and 6.7 and part (iv) of Theorem 10, none of which is claimed here (Part I, §I.4). Three of them (`radial_branch.py`, `throat_compare.py`, `scale_invariant_scalar.py`) need the run's JAX solver code.*
- *Figure 7 is in `figures/`, byte-identical to the run's file.*
- *The status words of the run's text ("proved", "proved with computer assistance") are the run's own. Part I gives the status of each claimed statement. Where the run's text says "independent reading" or "second AI agent", it means subagents of the same model, briefed by the run; they are not independent of it.*

# PC-001697: Can charged fields of nonzero spin restore weak cosmic censorship in driven AdS gravity?

*[Not included: lines 2–83 of the run's solution.md, Section 0, the run's results in brief, its table of answers, its reading guide, Figure 1 and its table of the status of each claim. Part I of this document replaces them.]*

## 1. Setting and conventions

L = 1 unless shown. Normalisation of arXiv:1709.07880 ("CHS"):

    S = (1/16πG) ∫ √−g [ R + 6 − F_ab F^ab + L_matter ].

* charged scalar: L_matter = −4|(∇−iqA)ψ|² − 4m²|ψ|², m² = Δ(Δ−3);
* charged vector: SU(2) field A^a with F^a = dA^a + q ε^{abc}A^b A^c, A³ = A the Maxwell field, W = (A¹−iA²)/√2 of charge q, and
  L_matter = −F^a·F^a (a = 1,2) − 2m²(A¹·A¹ + A²·A²), m² = (Δ−1)(Δ−2). Δ = 2 is pure Einstein–Yang–Mills. For Δ > 2 it is the Higgsed theory with a
  frozen adjoint Higgs field (m = q v, gyromagnetic ratio 2), i.e. a charged Proca field with the consistent Yang–Mills magnetic coupling;
* Dirac field: m = Δ − 3/2.

Weak gravity bound (CHS): **q ≥ Δ** (q_W := Δ). For heavy fields this is q/m ≥ 1. In terms of the usual coupling, q = eL/√(4πG) for a particle of charge e.
Static metric and potential: ds² = −V²dt² + g_ij dx^i dx^j, A = Φ dt. D is the connection of g, dv its volume element, and

    E_i = D_iΦ/V   (F² = −2E²),     w = D ln V,     **χ := Φ/V = A_t/√(−g_tt)**.

The static energy of a classical particle at rest is mV − qΦ = V(m − qχ). It is negative somewhere iff max χ > m/q.
Static Einstein–Maxwell equations (Λ = −3):

    D²V = V(3+E²),   D·E = 0,   R_ij = V⁻¹D_iD_jV − 3g_ij − 2E_iE_j + E²g_ij,   and   R_ab R^ab = 36 + 4E⁴.      (1.1)

Boundary data: flat boundary metric and A_t → a p(r). Main family: p = (1+r²)^{−n/2}. The profile a/r (called n = 1 below) is scale invariant ("point charge"); it is singular at r = 0, and it is what every smooth profile with a tail a/r looks like at large distances.
a_max(n): for n = 1 the exact end (a fold) of the smooth static Einstein–Maxwell branch, 0.677491 (known: the point-charge solution of arXiv:1412.1830, Sec. II.A, eqs. (II.10)–(II.11), whose two branches meet at a_λmax ≈ 0.678, λ = (√33−3)/2); for n = 2, 4, 8 the end points quoted in arXiv:1709.07880, 2.64, 4.88 and 7.97 ("published a_max"; later papers give up to 2.74, 5.1 and 8.08). The branch in fact goes on beyond all of these (section 6.11 [not included]).


*[Not included: lines 109–575 of the run's solution.md, Sections 2–5′: Theorems 1, 2, 3, 3′, 5 and 7, Proposition 4, Corollaries 1, 2, 3 and 5, a lemma (level-set identity), the heavy-field limits of Section 5 and the planar core of Section 5′. They are not part of this submission.]*

## 5″. Below the bound and at every amplitude: Theorem 8 (massless W, profile a/r; computer-assisted proof)

Theorem 5 [not included] says that for heavy vectors (Δ ≥ 5.24) the weak gravity bound is not enough for a homogeneous condensate in the planar core at large amplitude. Here we prove that for the massless W (Δ = 2) it is not needed either: for the profile a/r, whose critical amplitude is known exactly (arXiv:1412.1830, Sec. II.A), with only 75 % of the bound charge there is a smooth static scale-invariant solution of the form (5.10) without a horizon at **every** amplitude.

**Setting.** Einstein–Yang–Mills theory of section 1 with Δ = 2, weak gravity bound q = 2. Boundary data: flat metric −dt²+dr²+r²dφ², A³_t = a/r, no source for A^{1,2}. We consider static, axisymmetric, scale-invariant configurations

    ds² = −α² dt²/r² + β² dr²/r² + ds² + ε² dφ²,   A³ = (ψ₁/r) dt,  A² = (ψ₂/r) dt,  A¹ = (u/r) dr,                    (5.10)

with functions of s ≥ 0, the proper distance from the axis, φ of period 2π. "Regular" means: metric and gauge field are smooth for 0 < r < ∞, s ≥ 0, including the axis s = 0, and have a smooth conformal boundary at s → ∞ with the data above.

**Theorem 8.** (a) (Known: the point charge of arXiv:1412.1830, Sec. II.A, with its two branches and a_max; re-derived here.) With W = 0 (u = ψ₂ = 0) a regular configuration exists if and only if a ≤ a_max = 0.677490746943573…
(b) For each charge in the table and **every a ≥ a_q** there is a regular configuration with W ≠ 0, α, β, ε > 0 for s > 0 (so there is no horizon at finite r) and R_abcdR^abcd ≤ K_q; K_q does not depend on a.

| q | **3/2 = 0.75 Δ** | 8/5 = 0.8 Δ | 2 = Δ (the bound) | 12/5 = 1.2 Δ |
|---|---|---|---|---|
| a_q | 0.6774 | 0.677 | 0.65 | 0.6 |
| K_q | 132.4 | 100.6 | 53.7 | 43.5 |

**Corollary 6.** For the profile a/r and for each of these charges a regular static solution, with R_abcdR^abcd ≤ K_q for a ≥ a_q, exists for every amplitude a ≥ 0 (a_q < a_max in all cases), whereas Einstein–Maxwell theory has none of the form (5.10) for a > a_max (Theorem 8(a), known from arXiv:1412.1830). So the smallest charge for which regular static solutions of the form (5.10) exist at every amplitude of this profile is at most 0.75 Δ: *it is not the weak gravity bound.*

*What the theorem does not say.* It gives a static solution for each a. It does not say that they form one continuous family (numerically they do, remark 1), nor anything about their stability or about how they are reached in time. The profile a/r is singular at r = 0. With W ≠ 0 the ratio α/β depends on s, so the solution is invariant under scaling but not under the full SO(2,1) of the Einstein–Maxwell solution; curvature *invariants* are bounded,
but components in the frame of an observer who falls through the Poincaré horizon r → ∞ are not. This is a property of the slowly decaying profile (the condensate extends along the whole axis), and the same holds for any static scale-invariant condensate without that symmetry.

### 5″.1 Reduction

Put k₁ = α′/α, k₂ = β′/β, k₃ = ε′/ε, K = k₁+k₂+k₃, Y = β⁻², f = (ψ₁,ψ₂)/α, e = (ψ₁′,ψ₂′)/α, w = u′, f∧e = f₁e₂−f₂e₁, E₁ = (1+q²u²)|f|²Y, E₂ = |e|², B = w²Y. The field equations are equivalent to

    k₁′ = −Kk₁ − Y + 3 + E₁+E₂+B,   k₂′ = −Kk₂ − Y + 3 + E₁−E₂−B,   k₃′ = −Kk₃ + 3 − E₁−E₂+B,   Y′ = −2k₂Y,   f′ = e − k₁f,
    e₁′ = −(k₂+k₃)e₁ + Y(q²u²f₁+quf₂),   e₂′ = −(k₂+k₃)e₂ + Y(q²u²f₂−quf₁),   u′ = w,   w′ = (k₂−k₁−k₃)w − q²u|f|²,         (5.11)

and the constraints H = M = G = 0,

    H = k₁k₂+k₁k₃+k₂k₃ + Y − 3 − E₁ + E₂ − B,   M = k₁−k₂ − 2(f·e + qu f∧e),   G = q f∧e − wY,                           (5.12)

and (5.11) implies H′ = −2KH + YM, M′ = −KM − 2wG, G′ = −KG (`code/cap_derive.py`, computer algebra from the metric and the field strengths). On a regular axis K = 1/s + O(s) while G, M, H are bounded, so all three vanish identically.

The regular solutions at the axis form a three-parameter family: Y_c = Y(0), f_c = |f(0)|, u_c = u(0) (a global rotation about the isospin-1 axis gives f₂(0) = 0). There are three conditions at s → ∞:

    u = 0  (no source of W),     Z := ε²Y = 1  (flat boundary metric),     |f|²/Y = a²  (amplitude).                        (5.13)

(When u → 0, ψ tends to a constant vector, which a constant gauge rotation turns into the 3-direction; α/β → 1 by rescaling t.) Both ends can be made regular. Near the axis we use t = s² and k₁ = sK₁, k₂ = sK₂, k₃ = 1/s+sK₃, e = sê, w = sŵ, Z = tẐ. Near the boundary we use y = e^{−(s−s₀)} and

    v = (Ŷ, φ, ê, u, ŵ, Z, κ, τ) = (Y/y², f/y, e/y², u, w/y, Z, (K−3)/y², [(k₃−1)/y² − Ŷ/2]/y).

After k₁−k₂ and k₁k₂ have been eliminated with (5.12), dv/dy is a *polynomial* in (y,v), down to and including y = 0 (`code/cap_sys.py`, checked by computer algebra). So (5.13) are conditions at the regular point y = 0. On a regular solution of (5.11) the constraints hold identically, so it also solves this polynomial system, and since solutions of the polynomial system are unique, the solution that starts from the data of (5.11) at y = 1 *is* the solution of (5.11). A solution with Z = 1 at y = 0 has Z > 0 for s > 0, because Z′ = 2(k₃−k₂)Z, and therefore Y_c = Ẑ(0) > 0.

*Proof of (a).* With u = ψ₂ = 0 the e-equation reads (βεe)′ = 0, and ε = 0 on the axis, so e = 0. Then M = 0 gives k₁ = k₂, so α ∝ β and |f|² = a²Y. With H = 0 the second equation of (5.11) reads k₂′ = −k₂²+k₂k₃, i.e. (β′/ε)′ = 0. So β′ = cε, where c = 1 because β → ∞, k₂ → 1 and ε/β → 1 at the boundary. Hence β increases and can be used as coordinate ρ = β, with ε = ρ′, and H = 0 integrates to ρ′² = F(ρ) = ρ²−1−a²/ρ²+C/ρ on ρ ≥ ρ₀ > 0. Smoothness of the axis (ε = 0, ε′ = 1) requires F(ρ₀) = 0, F′(ρ₀) = 2, i.e.
a² = ρ₀²(1−ρ₀)(1+3ρ₀). The maximum of the right-hand side is at ρ₀ = (3+√33)/12 and equals a_max². For 0 ≤ a ≤ a_max the root ρ₀ ∈ [0.728, 1] gives (ρF)′ = 3ρ²−1+a²/ρ² > 0, so F > 0 for ρ > ρ₀. ∎

### 5″.2 Finite amplitudes: verified integration

Fix an interval of amplitudes a = a_c + a_h p, |p| ≤ 1, and parametrise the axis data by (Y_c, f_c, u_c) = X̄(p) + r C(p)ξ with ξ ∈ [−1,1]³, r = 10⁻¹². A numerical solver, which need not be trusted, produces X̄(p), C(p) and for every step y = y_j − h_jσ, 0 ≤ σ ≤ 1, polynomials v̄(σ;p,ξ) (degree 40 in σ, 15 in p, linear in ξ) with exact dyadic coefficients.
The rest is rigorous (`code/cap_verify.py`, ball arithmetic of python-flint/Arb, 200-bit coefficients):

1. *Defect.* D = ∂_σv̄ + h g(y,v̄) is computed as a polynomial with a bound for everything truncated or rounded, and bounded by the ℓ¹ norm of its coefficients, for all σ, p, ξ at once.
2. *Error.* The true solution v̄+η satisfies |η_i|′ ≤ Σ_j M_ij|η_j| + |D_i| where M_ij ≥ |h ∂g_i/∂v_j| (on the diagonal only the positive part of the signed entry is needed) on a tube around v̄. Ball arithmetic gives M on four pieces of every step, and exp(M) the growth of the bound. The bound increases with σ, so if it is inside the tube at the end of the step, η never left the tube.
3. *Axis.* For the singular equations 2t v′+Λv = S the integral form v = ½t^{−Λ/2}∫₀ᵗ τ^{Λ/2−1}S dτ gives |η_i| ≤ sup(Σ_jM_ij|η_j|+|D_i|)/Λ_i; for the regular ones, 2v′ = S, the factor 1/Λ_i is replaced by t₀/2. If a vector e inside the tube satisfies M̂e+d̂ < e (with these factors included), the integral operator maps {|η_i| ≤ e_i} into itself and is a contraction there in the norm max|η_i|/e_i. So the regular solution lies in this set and depends continuously on the axis data. The integral form gains one derivative in t at every application, so v is a smooth function of t = s²: the configuration is smooth on the axis.
4. *Conclusion.* The three conditions (5.13), suitably scaled, define a continuous F(ξ) for every p, and the enclosures show |F_i(ξ) − rξ_i| ≤ r on the whole cube. Then ξ ↦ ξ − F(ξ)/r maps the cube into itself, and by Brouwer's theorem it has a fixed point: F = 0. This holds for every p, i.e. for every amplitude in the interval.

α = exp∫k₁ and ε, β are positive because the k_i are bounded on compact subsets of s > 0; W ≠ 0 because the program also verifies u_c > 0. The enclosures also give the bound for R_abcdR^abcd (formula in `cap_sys.py`, checked by computer algebra).

### 5″.3 All larger amplitudes

Let δ = 1/a. In the variables u = U/δ, w = xW/δ, Y = δ²𝒴x² (x = const·e^{−s}) the vector field near the boundary depends polynomially on δ and is regular at δ = 0, where it describes the planar condensate. The axis is at x = O(1/δ). Between the axis and a fixed x = x_M (= 29) the fields f, w are exponentially small. So the solution there is a vacuum solution up to exponentially small terms; the following lemma makes this quantitative.

*Vacuum core.* Write z = √Y, z₀ = 1/b₀ for its value on the axis, and in the core x := z/δ. For f = 0 the solution is k₁ = k₂ = √h, k₃ = (3−z²−h)/(2√h), εz = E₀√h with h(z) = 1−z²+C₀z³, C₀ = b₀−b₀³, E₀ = 2b₀/(3b₀²−1) (a double Wick rotation of the hyperbolic black hole). With complex f = f₁+if₂, e = e₁+ie₂ the W-components obey on this background
a linear equation; its Riccati variable 𝓌 := (R/(νz)−1)/(R/(νz)+1), R = e/f, ν² = q²u²−iqu, satisfies

    d𝓌/dx = (2N/√h) 𝓌 − (h_x/4h)(1−𝓌²),   N = δν = (q²U²−iqUδ)^{1/2}.                                                  (5.14)

Going outward (x decreasing) all solutions with |𝓌| ≤ 1 are attracted exponentially to each other. We use a reference solution 𝓌̃ that starts at x₁ = min(0.96/δ₊, x_M+28) (for q = 12/5 and a < 67: 0.90/δ₊; for q = 3/2 the certificates use x_M = 35 … 40 and x₁ = 0.90/δ₊ … 0.97/δ₊). The program verifies |𝓌̃| ≤ 1.

*Good axis data.* Let [δ₋,δ₊] be the interval of δ that is being verified (δ₋ = 0 is allowed), δ ∈ [δ₋,δ₊], δ > 0, let (b₀,U) vary in a small box 𝔅, U = δu_c, and let c₊ > 0. Put φ = f/x and c₀ := |φ|/|1−𝓌| at x = x_M (the amplitude of the growing solution). Call (b₀,U,f_c) *good* if the solution exists from the axis to x = x_M, |φ|² < 8c₊²e^{−2λ(x−x_M)} on this whole range (λ = 0.95 q(U_min−10⁻⁹)) and c₀ < c₊.

**Lemma 8.1.** For good data the state at x = x_M is 𝒴 = 1, φ = c₀(1−𝓌̃), e/x² = c₀N(1+𝓌̃) (after a global rotation), U, W = 0, Z = E₀²h, k₁ = k₂ = √h, k₃ = (3−z²−h)/(2√h), up to errors bounded by the explicit numbers that `core_lemma` in `cap_verify.py` computes with ball arithmetic, the same for all these δ (at most 3·10⁻¹⁵ for q = 3/2, 3·10⁻¹⁴ for q = 8/5, 10⁻¹⁹ for q = 2 and 4·10⁻¹⁷ for q = 12/5 in 𝓌, relative to c₀ in φ and e, and absolute in U, W, Z). In the core R_abcdR^abcd ≤ 24+12(z₀²−1)²+10⁻⁶.

*Proof.* Let Q = qu, A = |f|², R = ϱ − iI, J = ϱ − QI, μ = k₁−k₂ and C := z⁻³(k₂²−1)+z⁻¹. The constraints give μ = 2AJ, w = −qAI/z², B = q²A²I²/z². (5.11) becomes (`code/cap_identities.py`, computer algebra)

    z′ = −k₂z,   A′ = 2A(ϱ−k₁),   ϱ′ = −ϱ²+I²−(k₃−μ)ϱ+Q²z²,   I′ = −(2ϱ+k₃−μ)I + Qz²,   J′ = −(k₃−μ)J − ϱ²+I²+2QϱI − Q′I,
    C′ = 2z⁻³k₂Σ,  Σ = ½(E₁−E₂) − (3/2)B − ½μ(k₂−k₃),   k₂′ = z² − (3/2)Cz³ + Σ,   k₂k₃ − k₂² − k₂′ = 2B − μk₃,
    k₃(2k₂+μ) = 3 − z² − k₂² + E₁ − E₂ + B − μk₂,   (ln(εz/k₂))′ = (2B−μk₃)/k₂.                                           (5.15)

If f ≡ 0, then C = C₀ and εz/k₂ = E₀. Region I is δx_M ≤ z ≤ 1, region II is 1 ≤ z ≤ z₀. Start on the axis and go outward as long as |k₂²−h| and |δu−U| are below 10⁻⁹; the following steps bound them by far smaller numbers, so this never ends before x_M. "Tiny" means bounded by A times powers of Q.

(i) I ≥ 0, because I(0) = 0 and I′ > 0 where I = 0. As long as ϱ ≥ 0: |R|′ ≤ −(k₃−μ)|R| + |ν|²z². In region II k₂′+k₂k₃−μk₂ = 3−z²−2k₂²+tiny ≥ g₂ > 0, so Λ₂k₂ with Λ₂ = (1+10⁻³)|ν|²z₀²/g₂ is a barrier: |R| ≤ Λ₂k₂. In the same way I ≤ Λ₁k₂, Λ₁ = (1+10⁻³)Qz₀²/g₂.
Then |J|′ ≤ −(k₃−μ)|J| + (1+Q+q²A)|R|² gives |J| ≤ Λ₃k₂², Λ₃ = (1+Q+q²A)Λ₂²/g₃, with g₃ ≤ (2k₂′+k₂k₃−μk₂)/k₂ in region II. So μk₃/k₂, B/k₂ and Σ are bounded up to the axis, although k₃ ~ 1/s.

(ii) ϱ > θQzk₂ with θ = 0.95 for z ≥ δx_M. This holds near s = 0. At a first point of equality (ϱ−θQzk₂)′ ≥ θQz[ (Q z/θ)(1−θ²k₂²) − 2z² + 3Cz³ − tiny ], and the bracket is positive because Q(1−θ²h) > θ(2z−3C₀z²)+tiny (checked on 128 subintervals of (0,z₀]). Contradiction.

(iii) By (ii) d ln A/dz ≤ −2θQ + 2/z + 2μ/(k₂z). So for z₁ < z in the core, A(z) ≤ A(z₁)(z/z₁)² exp(−2λ(z−z₁)/δ + 2∫|μ|ds): going towards the axis the fields decay exponentially. In particular |φ|² ≤ |φ(x_M)|² e^{−2λ(x−x_M)}(1+10⁻⁶), and in region II there is a factor e^{−2λ(1/δ−x_M)}, which beats every power of 1/δ that occurs (at most seven).

(iv) Where k₂² ≥ k_*² := g₂/(2θQz₀²): |R| ≤ C₃z/k₂ and I ≤ C₄z/k₂ with C₃ = (1+10⁻³)|ν|²/(θQ), C₄ = (1+10⁻³)/(2θ). At k₂ = k_* (which lies in region II, where k₂′ > 0) this follows from (i). Afterwards it cannot fail: at a point of equality (ii) and k₂k₃−k₂²−k₂′ = 2B−μk₃ give |R|′ < (C₃z/k₂)′ and I′ < (C₄z/k₂)′, provided A/k₂⁴ is below an explicit small constant.

(v) Integrate (5.15) in region I with k₂² ≥ k_m² := C₀−10⁻⁹, k₂k₃ ≤ 1.51, ϕ² := sup|φ|²e^{2λ(x−x_M)}, Ĉ₃ = δC₃, Ĉ_J = δ(C₃+QC₄), S₀ = max(δ²+δ²Q², Ĉ₃²/k_m²):

    |k₂²−h| at x_M ≤ x_M³ϕ²[ (S₀+3q²C₄²ϕ²/k_m²)/(2λ) + 1.51 Ĉ_J/(λk_m²x_M) ],   |δu−U| ≤ qC₄ϕ²/(2λk_m²),   |W| ≤ qC₄ϕ²/k_m,   |μ| ≤ 2x_M³ϕ²Ĉ_J/k_m,
    |ln(εz/(k₂E₀))| ≤ (3.02 Ĉ_Jϕ² ∫x²e^{−2λ(x−x_M)}dx + 2q²C₄²ϕ⁴ ∫x³e^{−2λ(x−x_M)}dx)/k_m⁴,

plus the contributions of region II, which by (i) and (iii) are smaller than 10⁻²⁰. All this is of order c₀²x_M³.

(vi) Both R and ν lie in the quadrant Re ≥ 0 ≥ Im, so Re(R/ν) ≥ 0 and |𝓌| ≤ 1 in the whole core. The exact equation for 𝓌 is (5.14) plus terms bounded by a constant π of order c₀²x_M³. Hence |𝓌−𝓌̃| at x_M is at most 2 exp(−∫_{x_M}^{x₁}(2qU/√h−|h_x/2h|)dx) + π/(2qU−max|h_x/2h|). (For the exponent the program takes the smallest value on [δ₋,δ₊].)

(vii) On the vacuum solution the curvature formula of `cap_sys.py` gives 24+12C₀²z⁶ ≤ 24+12(z₀²−1)². By (i)–(v) its six arguments (Y+k₁k₂, (k₁−k₂)k₃, E₁, E₂, B, Y(k₁−k₂)²) differ from their vacuum values by less than 2·10⁻⁹, and the program bounds the effect of this by 10⁻⁶. ∎

From x_M to x = 0 the integration is verified as in 5″.2, now with δ = δ_c+δ_hp as parameter, unknowns (b₀,U,c₀) = T(ξ), ξ ∈ [−1,1]³ (T affine for each p), r = 3·10⁻⁸ (for q = 3/2, where the solution is more sensitive to its data, r = 3·10⁻¹¹ … 2·10⁻¹⁰), and the errors of Lemma 8.1 as errors of the initial state.

**Lemma 8.2.** If for some δ ∈ [δ₋,δ₊], δ > 0, the enclosures give |F_i(ξ)−rξ_i| ≤ 0.9r for all ξ ∈ [−1,1]³, then there are axis data whose solution satisfies all conditions at the boundary.

*Proof.* T is invertible: otherwise T(ξ) = T(−ξ) for some ξ with max|ξ_i| = 1. The reference states of ξ and of −ξ at x_M then have the same b₀, U and c₀, and their values of 𝓌̃ differ by less than the error that Lemma 8.1 allows for 𝓌 (both solve (5.14) with |𝓌̃| ≤ 1 from x₁ on, so the contraction in (vi) applies to their difference). The enclosures hold for every state within these errors; so the solution that starts from the reference state of ξ lies in both enclosures, |F_i−rξ_i| ≤ 0.9r and |F_i+rξ_i| ≤ 0.9r for all i, which is impossible. Let 𝒫 = T([−1,1]³), let 𝔅 contain the projection of 𝒫 to (b₀,U), and let 0 < c₋ < c₀ < c₊ on 𝒫 (the program uses c₊ = (1+10⁻⁷)·(upper bound of c₀ on 𝒫)). On 𝒟 = 𝔅×[0,f_max], f_max = 3z₀c₊/δ, define 𝓜(b₀,U,f_c) = max(c₀,c₋) for good data and 𝓜 = c₊ otherwise.
*𝓜 is continuous.* Good data form an open set, on which c₀ is continuous. Suppose data P_j → P, P not good, and P_j good with c₀ ≤ c₊−η. By (iii) the P_j satisfy |φ|² ≤ 4c₊²e^{−2λ(x−x_M)}(1+10⁻⁶), so they stay away from the limit 8c₊²; with the uniform bounds of Lemma 8.1 the solution of P exists up to x_M, satisfies the same bounds and has c₀ ≤ c₊−η, so P is good: a contradiction.
*Boundary values.* For f_c = 0, 𝓜 = c₋. For f_c = f_max, (α|f|)′ = αϱ|f| ≥ 0 and (ln αz)′ = μ give |φ(x_M)| ≥ 0.99 f_maxδ/z₀, so c₀ ≥ 0.99 f_maxδ/(2z₀) > c₊ if the data were good; so 𝓜 = c₊.
*Degree.* Let S(b₀,U,f_c) = (b₀,U,𝓜). S maps ∂𝒟 to the boundary of 𝔅×[c₋,c₊] and is homotopic, with this property, to the map that is linear in f_c, so it has degree 1. On the closed set S⁻¹(𝒫) we have c₋ < 𝓜 < c₊, so all its points are good and 𝓜 = c₀ there; hence F is defined, and g = ξ − F/r, ξ = T⁻¹S, is continuous with values in [−0.9,0.9]³. Extend g to 𝒟 with the same bound (Tietze).
On ∂𝒟 S lies on the boundary of 𝔅×[c₋,c₊] and T(λ′g), 0 ≤ λ′ ≤ 1, in the interior of 𝒫, so S − T∘g has degree 1 too and vanishes at some P ∈ 𝒟. Then S(P) = T(g(P)) lies in 𝒫, so P is good, ξ(P) = g(P) = ξ(P) − F(P)/r and F(P) = 0. ∎

### 5″.4 Results and checks

| | q = 3/2 = 0.75 Δ | q = 8/5 = 0.8 Δ | q = 2 = Δ | q = 12/5 = 1.2 Δ |
|---|---|---|---|---|
| finite amplitudes (5″.2) | 0.6774 ≤ a ≤ 55.00: 164 intervals | 0.677 ≤ a ≤ 47.70: 124 intervals | 0.65 ≤ a ≤ 47.70: 107 intervals | 0.6 ≤ a ≤ 45.28: 104 intervals |
| large amplitudes (5″.3) | a ≥ 54.62: 14 intervals of 1/a | a ≥ 47.63: 12 intervals of 1/a | a ≥ 47.63: 12 intervals of 1/a | a ≥ 44.53: 14 intervals of 1/a |
| largest \|F−rξ\|/r (must be ≤ 1; ≤ 0.9 for large a) | 0.223 (finite), 0.774 (large) | 0.104 (finite), 0.367 (large) | 0.118 (finite), 0.152 (large) | 0.883 (finite; 0.15 for a < 44.2), 0.056 (large) |
| proved bound for R_abcdR^abcd | 132.4 (finite), 79.7 (large) | 100.6 (finite), 59.2 (large) | 53.7 (finite), 36.4 (large) | 43.5 (finite), 30.6 (large) |
| largest R_abcdR^abcd on the branch (numerical, `cap_check.py`) | 98.3 at a ≈ 0.98 | 72.5 at a ≈ 0.96 | 37.6 at a ≈ 0.93 | 29.5 at a ≈ 0.86 |

The certificates (`data/cap_*.json`: charge, intervals, centre data, margins) are produced by `code/cap_run.py`; `code/cap_cover.py` checks with exact fractions that the intervals cover [a_q,∞). `code/cap_recheck.py` proves the intervals of a certificate file again from the centre data (one to four minutes each); the certificates given here are its output, i.e. all 551 intervals were proved with the final version of the program (about 20 CPU hours).

*Checks of the program.* (1) The three reductions (axis, boundary, scaled system), (5.14), (5.15) and the curvature formula: computer algebra, all residuals zero. (2) Arithmetic: 200 random polynomial expressions against exact evaluation at random points and corners, no violation, largest error/bound 0.64.
(3) `code/cap_test.py` integrates the *original* system (5.11), without elimination of constraints, with 60-digit Taylor steps from the axis for random (p,ξ), and compares all ten variables at all grid points with the enclosures: 16 260 comparisons at thirteen parameter values (a = 1, 20 and 1/a ∈ [22,31]/4096, [66,70]/4096 for q = 3/2; a = 0.9, 2, 40 and 1/a ∈ [83,86]/4096 for q = 8/5; a = 20 and 1/a ∈ [62,67]/4096 for q = 2; a = 2, 20 and 1/a ∈ [72,76]/4096 for q = 12/5), no violation, largest ratio of the true difference to the proved bound 0.91. For large a this also tests Lemma 8.1 (the axis datum f_c is found by solving for c₀).
(4) `code/cap_check.py` integrates (5.11) with an ordinary double-precision integrator from the certified centre data: amplitude, (5.13) and the constraints are reproduced (constraints to 10⁻¹²; the amplitude to 5·10⁻⁵ and u(∞) = 0 to 10⁻³ in the least favourable case, q = 3/2 and a = 55, where |f| on the axis is of order 10⁻³⁶). (5) The onset of the W branch, a = 0.6095329 for q = 2, and the values at q = 2 agree with the earlier independent code (`radial_branch.py`, section 6.7). (6) `code/cap_destroy.py`: thirteen manipulated inputs (a step removed or doubled, a coefficient changed by 10⁻⁹, the sign of u reversed, another charge, a wider interval, …) are all rejected. (7) An independent reading of the proof and of the program by a second AI agent, with its own test programs, found no fatal error; its remarks led to additional checks in the program (u_c > 0, |𝓌̃| ≤ 1, number of steps, rounding of K_q) and to more precise statements above. (8) `code/cap_det.py`: that T is invertible, which the proof of Lemma 8.2 obtains from the enclosures, was also checked directly for all 52 large-amplitude intervals (det T as an exact polynomial in p; |det T| never falls below 0.87 of its value at p = 0).

*Remarks.* (1) Numerically the W branch starts at a = 0.676944 for q = 3/2, 0.674328 for q = 8/5, 0.609533 for q = 2 and 0.535145 for q = 12/5, below the end of the Einstein–Maxwell branch, and both branches are continuous families. So a can be increased from 0 to any value along static solutions without a horizon although q is 25 % below the bound. (Whether a driven system follows them depends on their stability, which the theorem does not address.)
(2) Along the W branch the largest R_abcdR^abcd has a maximum near a ≈ 1, a minimum near a ≈ 1.8, and then rises slowly to the planar value (numerically 98.3, 45.0, 60.5 for q = 3/2, 72.5, 38.7, 47.0 for q = 8/5, 37.6, 28.8, 30.7 for q = 2 and 29.5, 26.1, 26.8 for q = 12/5). So beyond the critical amplitude a stronger drive does not produce curvature without limit. For large a the neighbourhood of the axis is a piece of a vacuum solution with R_abcdR^abcd = 24+12(z₀²−1)² there: the proved upper bound is 30.43, 28.45, 25.51 and 24.67 for q = 3/2, 8/5, 2 and 12/5.
(3) The charge 0.75 Δ is close to the best possible: the planar threshold for Δ = 2 is 0.7103 Δ (section 5′ [not included], numerical), so for large a the statement is expected to fail below that. At smaller amplitudes condensates exist at even lower charges (0.61 Δ at a = 0.813, 0.64 Δ at 1.24, 0.714 Δ at 17.3, section 6.3 [not included]). So numerically the smallest charge that works at every amplitude of this profile is about 0.71 Δ, the planar value.
(4) Together with Theorem 9 (next section) the weak gravity bound fails as minimal charge on both sides, by proof and for the same profile and the same kind of configurations: for Δ = 2 less is enough; for Δ > 5.236 the bound is not enough for a family of polar scale-invariant solutions whose curvature is bounded uniformly in a.
(5) All conditions that the program verifies are strict inequalities between continuous functions of q, and there are finitely many of them; so (b) holds with the same intervals for all q in some (small, not computed) neighbourhoods of these charges.

## 5‴. Heavy fields: with q < √2 m no static solutions of bounded curvature at large amplitude (Theorem 9, proved; profile a/r)

Theorem 5 [not included] is about a homogeneous planar core. Here is the corresponding statement for scale-invariant polar configurations with the profile a/r, axis included. It is the counterpart of Theorem 8: for the massless W there is a static solution with R_abcdR^abcd ≤ 101 for every amplitude; for a vector with Δ > 5.236 at the weak gravity bound no number can replace the 101.

**Setting.** The vector field of section 1 with Δ > 2, m² = (Δ−1)(Δ−2), and static configurations

    ds² = −α² dt²/r² + β² dr²/r² + ds² + ε² dφ²,   A³ = (ψ₁/r) dt,  A² = (ψ₂/r) dt,  A¹ = (u/r) dr + n ds,                (5.16)

with functions of the distance s ≥ 0 from a regular axis and φ of period 2π: α, β, u, ψ_i are even and n is odd in s, α(0), β(0) > 0, ε = s+O(s³). No horizon: α, β, ε > 0 for s > 0. (With a mass W may have a component n along ds, which is absent in (5.10).) At s → ∞ the boundary metric is flat, A_t → a/r and W has no source: after rescaling t, α/β → 1, ε/β → 1, βψ₁/α → a, and the frame components of W and of its field strength (h, v, n, H, e₂ below) are O(e^{−Δs}).

We also treat a charged perfect fluid at zero temperature: A = (ψ/r) dt, χ = |A_t|/√(−g_tt), pressure P(χ) ≥ 0 and energy density ρ ≥ 0 with ρ+P = χP′(χ), and P = 0 for qχ ≤ m (units and normalisation: L = R+6−F²+2P). This contains the Thomas–Fermi description of degenerate fermions of mass m and charge q, with any number of species, and charged dust (P = 0, ρ ≠ 0 only where qχ = m).

Finally we treat the charged scalar of section 1 with m² = Δ(Δ−3) > 0: A = (ψ₁/r) dt and a real scalar f(s) = √2 ψ, even in s, with f = O(e^{−Δs}) at infinity (no source); the conditions on the metric, the axis and A_t are those of (5.16). So L = R+6−F²−2|Df|²−2m²|f|².

**Theorem 9.** Let 0 < q < √2 m. For every K₀ there is a number a₁(K₀,q,m) such that for a > a₁ *every* such configuration has sup R_abcdR^abcd > K₀. This holds (a) for the vector, (b) for the charged fluid and (c) for the charged scalar; in (b) a₁ does not depend on the function P.

**Corollary 7.** (a) Let Δ > 3+√5 = 5.236. For the profile a/r and every charge q < √(2(Δ−1)(Δ−2)), in particular at the weak gravity bound q = Δ *and in a whole interval of superextremal charges above it*, there is no family of static horizonless solutions of the form (5.16) with uniformly bounded curvature: at large amplitude either no such solution exists or its curvature exceeds every given bound.
If q_min(Δ) is the infimum of the charges for which static solutions (5.16) with uniformly bounded curvature exist at all amplitudes (+∞ if there are none), then q_min ≤ 0.75 Δ at Δ = 2 (Theorem 8), but q_min ≥ √(2(Δ−1)(Δ−2)) > Δ for Δ > 5.236.
(b) For spin-½ fields with m = Δ−3/2 in the fluid approximation the same holds for every q < √2(Δ−3/2), which includes the weak gravity bound for Δ > 3(2+√2)/2 = 5.121, *whatever the number of species*.
(c) For the charged scalar the same holds for every q < √(2Δ(Δ−3)), which includes the weak gravity bound for Δ > 6. So for heavy fields this is not an effect of the spin: for this profile and in this class of states q ≥ Δ does not suffice for static horizonless solutions with uniformly bounded curvature at all amplitudes for the scalar either. (As for (a) and (b), solutions whose curvature grows with a are not excluded. arXiv:1709.07880 treats smooth profiles, with onset charges for 1 ≤ Δ ≤ 6 and nonlinear solutions for Δ = 2; there is no contradiction.)

*What the theorem does not say.* It does not decide whether solutions with large curvature exist, and it does not exclude configurations outside (5.16) (axial or chiral W, broken scale invariance, time dependence, a horizon). States with a horizon do exist (Theorem 10). The constant a₁ is not computed.

**Notation and equations.** k₁ = α′/α, k₂ = β′/β, k₃ = ε′/ε, K = k₁+k₂+k₃, S = αβε, Y = β⁻², p = ψ₁/α, v = ψ₂/α, N = p²+v² (= χ²), h = u/β, H = u′/β, e₁ = (ψ₁′+qnψ₂)/α, e₂ = (ψ₂′−qnψ₁)/α, |e|² = e₁²+e₂², E₁ = NY+q²h²N. The Einstein and vector equations are equivalent to

    k₁′+Kk₁ = 3−Y+E₁+|e|²+H²+2m²v²,   k₂′+Kk₂ = 3−Y+E₁−|e|²−H²−2m²h²,   k₃′+Kk₃ = 3−E₁−|e|²+H²,
    p′ = e₁−k₁p−qnv,   v′ = e₂−k₁v+qnp,   h′ = H−k₂h,   H′ = −(k₁+k₃)H+(m²−q²N)h,
    e₁′ = −(k₂+k₃)e₁+q²h²p+q√Y hv−qne₂,   e₂′ = −(k₂+k₃)e₂+q²h²v−q√Y hp+m²v+qne₁,                                       (5.17)
    m²n = √Y H−q(pe₂−ve₁),   k₁−k₂ = 2(pe₁+ve₂)+2hH,   k₁k₂+k₁k₃+k₂k₃ = 3−Y+E₁−|e|²+H²+m²(n²+v²−h²),

and they imply the following identities, in which λ := k₃−k₂−2hH:

    (S(k₁−k₂))′ = 2S(|e|²+H²+m²v²+m²h²),                                                                               (5.18)
    (Sλ)′ = SY(1−2N),    Sλ = α(0)β(0) on the axis,                                                                      (5.19)
    N′ = k₁(1−2N)−k₂−2hH = k₁(1−2N)−(k₃−λ),                                                                              (5.20)
    (k₂+k₃)′−k₁(k₂+k₃) = −k₂²−k₃²+Y(1−2N)−2q²h²N−2H²−2m²(n²+v²),                                                          (5.21)
    (S hH)′ = S[H²+(m²−q²N)h²],                                                                                          (5.22)
    (S(hH+ve₂))′ = S·Q,   Q = H²+(m²−q²p²)h²+(1−q²p²/m²)e₂²+(m²+q²e₁²/m²)v²+(q√Y/m²)H(pe₂+ve₁)−q√Y phv,                  (5.23)
    (βp)′ = β[e₁(1−2p²)−qnv−2pve₂−2phH],    (βεe₁)′ = βε[q²h²p+q√Y hv−qne₂].                                              (5.24)

Finally

    R_abcdR^abcd = 4[ Σ(k_i′+k_i²)² + (Y+k₁k₂)² + (k₁k₃)² + (k₂k₃)² ] + 8Y(k₁−k₂)²,

a sum of squares because the metric is static. All these formulas are derived by computer algebra from the metric and the field strengths in `code/scale_invariant_identities.py`. As a further check, the linearised system (5.17) on the exact Einstein–Maxwell background gives the same six onset amplitudes as the DeTurck code
(`code/scale_invariant_onset.py`: Δ = q = 3, 4, 5, 5.5 and Δ = 5.5 with q = 5.7, 6.2, agreement in all 7 digits).

*Proof.* We write the case (a); the changes for (b) and (c) are listed at the end. Suppose there are configurations with R_abcdR^abcd ≤ K₀ and a → ∞. C, c > 0 denote constants that depend only on K₀, q, m; o(1), "large", "→" refer to this sequence; x₊ = max(x,0), x₋ = max(−x,0).

**Step 1 (bounds).** Let κ² = ½√K₀. Then |k_i′+k_i²| ≤ κ². With k₁(0) = k₂(0) = 0, k₃ = 1/s+O(s) and no poles at s > 0, comparison with the Riccati equation gives |k₁|,|k₂| ≤ κ and −κ ≤ k₃ ≤ κ coth κs. Next Y ≤ 2κ². The left-hand sides k_i′+Kk_i in (5.17) are sums of curvature components and Y, so |e|, |H|, |v|, |h|, E₁ ≤ C, in particular

    N Y ≤ C,   q²h²N ≤ C;   then |n| ≤ C from the last constraint, and |λ|, |k₃−k₂| ≤ C for s ≥ const > 0.                   (5.25)

By (5.18) k₁ ≥ k₂. *If k₁(s₁) = 0 for some s₁ > 0, then β(s₁) ≤ 1/√3.* Indeed if k₁′(s₁) ≤ 0, the first equation gives Y ≥ 3. If k₁′(s₁) > 0, let (s₂,s₁) be the component of {k₁ < 0} next to s₁. At s₂ (which may be 0; there Kk₁ = k₁′) k₁ = 0 and k₁′ ≤ 0, so Y(s₂) ≥ 3, and k₂ ≤ k₁ < 0 in between, so β(s₁) < β(s₂) ≤ 1/√3.
Consequently: *if Y ≤ 1 on [s_b,∞), then k₁ ≥ 0 there and k₁ ≥ c on [s_b+1,∞)*, because (Sk₁)′ ≥ S(3−Y) ≥ 2S and S(s′)/S(s) ≥ e^{−2κ(s−s′)} sinh κs′/sinh κs for s′ < s. (The same with any fixed length instead of 1, with another c.)

**Step 2 (limits).** Call base points s_b "good" if s_b → ∞ and for every L, on [s_b−L,∞): Y → 0 uniformly, k₁ ≥ c and N ≤ C, for large members of the sequence, with c and C independent of L. Any points to the right of good ones are good. By (5.25) and (5.17) the shifted solutions (k_i, √Y, p, v, e, h, H, n, λ)(s_b+σ) and their derivatives are bounded; so a subsequence converges, locally uniformly in σ ∈ ℝ, to a bounded solution of (5.17) with Y = 0 and k₁ ≥ c. In the limit:

* θ := (k₂+k₃)/2 ≥ 0. By (5.21) ((k₂+k₃)/α)′ ≤ Y(1−2N)₊/α, and (k₂+k₃)/α → 0 at infinity, so k₂+k₃ ≥ −α∫_s^∞ Y(1−2N)₊α⁻¹ds′ ≥ −sup Y/c → 0.                                        (5.26)
* λ ≡ 0, since λ′ = −Kλ with K ≥ c and λ is bounded on ℝ.
* So with G := hH: k₂ = θ−G, k₃ = θ+G, N′ = k₁(1−2N)−θ−G, and G(1+h²) = ½(h²)′+θh². F := S G → 0 for σ → −∞, because S → 0 exponentially.

**Lemma 9.1.** In every such limit G ≥ 0 and N ≤ ½.

*Proof.* (A) *If G ≥ 0 on (−∞,σ₀], then N ≤ ½ there.* If N(σ₁) > ½, then N′ ≤ −2c(N−½) as long as N > ½, so N−½ grows at least like e^{2c(σ₁−σ)} for σ → −∞, but N is bounded.
(B) Suppose h ≢ 0 and {F < 0} ≠ ∅; let (σ_a,σ_b) be one of its components. (h,H) solves a linear system, so h and H have no common zero. At a zero of h, F′ = SH² > 0; at a zero of H, F′ = S(m²−q²N)h².
(i) *σ_a = −∞ is impossible.* With β = exp∫k₂ and u = βh we have u′ = βH, so (u²)′ = 2β²G < 0: |u| increases to the left, and since h = u/β is bounded, β is bounded below. As (ln β)′ = θ+|G| ≥ 0, ∫_{−∞}(θ+|G|)dσ < ∞. Then N′ = −2k₁(N−½)+(|G|−θ) with an integrable last term, so N → ½ for σ → −∞. Here q² < 2m² enters: m²−q²N → m²−q²/2 > 0, so F′ > 0 near −∞, and F → 0 gives F > 0 there, a contradiction.
(ii) *σ_a > −∞.* F(σ_a) = 0 ≥ F′(σ_a), so H(σ_a) = 0 and N(σ_a) ≥ N_* := m²/q² > ½. Equality is impossible, because then F′ = 0, F″ = −Sq²N′h² > 0 (N′ = k₁(1−2N_*)−θ < 0) and F > 0 on the right. So F > 0 on a maximal interval (σ_d,σ_a) to the left. There N′ < 0 as long as N > ½, so N increases to the left and N > N_* on [σ_d,σ_a). By (A) σ_d > −∞. F′(σ_d) ≥ 0 and N(σ_d) > N_* exclude a zero of H at σ_d; so h(σ_d) = 0, F′(σ_d) > 0 and F < 0 on the left of σ_d.
Between a zero of h and a zero of H the angle of (h,H) turns by at least π/2 with bounded velocity, so σ_a−σ_d ≥ ℓ₀ > 0. The component of {F < 0} that ends at σ_d has a finite left end by (i), and the argument repeats there. So there are infinitely many disjoint intervals [σ_d^i,σ_a^i], i = 0, 1, 2, …, moving to −∞, of length ≥ ℓ₀, with N ≥ N_* on them.
Integrate N′ from σ = σ_d^i to σ_a = σ_a^0: N(σ)−N(σ_a) = ∫_σ^{σ_a}[k₁(2N−1)+θ+G]. Let 𝒟 be the open set where N < ½. It lies inside {F < 0}, and N = ½ at the ends of its components, so 𝒟 contributes zero. On the rest 2N−1 ≥ 0, hence

    N(σ)−N(σ_a) ≥ (i+1)ℓ₀c(2N_*−1)+∫_{[σ,σ_a]∖𝒟}G ≥ (i+1)ℓ₀c(2N_*−1)+∫_σ^{σ_a}G,    ∫_σ^{σ_a}G = ∫_σ^{σ_a}(½(h²)′+θh²)/(1+h²) ≥ −½ln(1+sup h²),

because G < 0 on 𝒟. For i → ∞ this contradicts the boundedness of N. So F ≥ 0, i.e. G ≥ 0, and N ≤ ½ by (A). ∎

It follows that **N ≤ ½+o(1) uniformly on [s_b,∞)** for good s_b (otherwise shift to points where N ≥ ½+δ).

**Step 3 (estimates to the right of a good point).** Put M₀ = ½(m²−q²/2) > 0. For large members m²−q²N ≥ M₀ on [s_b,∞). S hH → 0 at infinity (it is O(e^{(3−2Δ)s})), so by (5.22) **hH ≤ 0 on [s_b,∞)** and |S hH|′ ≤ −2√M₀|S hH|. Let ϖ = sup_{[s_b,∞)}Y, J = ∫_{s_b}^∞Y|1−2N|ds, N₊ = (N−½)₊ and 𝔅 = |λ(s_b)|+|hH(s_b)|+N₊(s_b)+J. For large members

    ∫_{s_b}^∞ ( |hH| + |λ| + θ₋ + k₁N₊ ) ds ≤ C𝔅,      J ≤ Cϖ.                                                          (5.27)

For |hH| this is the exponential decay (S increases, since K = k₁+2θ ≥ c/2 by (5.26)); for λ it follows from λ′ = −Kλ+Y(1−2N); for θ₋ from (5.26). For N₊: by (5.20) and k₃−λ = θ−½λ+hH, N₊′ ≤ −2k₁N₊+θ₋+½|λ|+|hH| where N > ½. For J: |1−2N| = (1−2N)+4N₊ and, by (5.20) and ∫Yk₂ = ½Y(s_b),
c J ≤ ∫Y(N′+k₂+2hH)+4ϖ∫k₁N₊ ≤ 2∫k₂YN+½ϖ+Cϖ𝔅 ≤ 2∫(k₂)₊Y+½ϖ+Cϖ𝔅 ≤ (3/2)ϖ+2ϖ∫(k₂)₋+Cϖ𝔅, and k₂ = θ−½λ−hH, so ∫(k₂)₋ ≤ C𝔅. Thus J ≤ Cϖ(1+J) with J < ∞ (Y = O(e^{−2s}), N bounded), and ϖ → 0.

**Step 4 (β cannot be large everywhere).** *There is ρ = ρ(K₀,q,m) ≥ 1 with min_s β ≤ ρ for all large members.* Suppose min β → ∞ along a subsequence. Then ϖ = sup Y → 0 on the whole half line, and as in Step 1 k₁ ≥ c on [s₁,∞) for the fixed distance s₁ = min(1, π/(2κ)). Let β_c = β(0), α_c = α(0).
On [0,s₁] all of α/α_c, β/β_c, and at s₁ also ε, lie between positive constants (sin κs ≤ κε ≤ sinh κs), so by (5.19) Sλ ≤ Cα_cβ_c at s₁. By (5.20) N′ ≤ C−2cN for s ≥ s₁; choose C₃ ≥ 1 with N′ ≤ −cN whenever N ≥ C₃, and let s₅ = inf{s ≥ s₁: N ≤ C₃}. Then N ≤ C₃ on [s₅,∞) and N ≥ C₃e^{c(s₅−s)} on [s₁,s₅]. On [s₁,s₅]:
 (a) ∫|hH| ≤ C∫N^{−1/2} ≤ C by (5.25). (b) In (5.26) the integrand vanishes for s′ < s₅, so k₂+k₃ ≥ −(ϖ/c)e^{−c(s₅−s)} and βε ≥ cβ_c. (c) Sλ does not increase (N ≥ ½) and S = αβε ≥ cα_cβ_ce^{c(s−s₁)}, so ∫λ₊ ≤ C. Hence

    ln(ε/β)(s₅) = ln(ε/β)(s₁)+∫_{s₁}^{s₅}(λ+2hH)ds ≤ −ln β_c+C.

The points s_b = s₅+ℓ with ℓ → ∞, ℓ = o(ln β_c), are good. Between s₅ and s_b ln(ε/β) changes by at most Cℓ, and to the right of s_b by (5.27) and hH ≤ 0 it grows by at most C. So ln(ε/β) at infinity is at most −ln β_c+o(ln β_c) → −∞. But ε/β → 1 because the boundary metric is flat. Contradiction.

**Step 5 (contradiction with a → ∞).** Let s_ρ be the last point with β = ρ. On [s_ρ,∞) Y ≤ 1, so k₁ ≥ 0, and k₁ ≥ c on [s_ρ+1,∞). By (5.25) N(s_ρ) ≤ Cρ², and N′ ≤ C−2k₁N gives N ≤ C on [s_ρ,∞). Let s₄ be the smallest number such that β ≥ √a and ε ≥ √a on [s₄,∞). Then min(β,ε)(s₄) = √a, s₄−s_ρ ≥ κ⁻¹ln(√a/ρ) → ∞, and Y ≤ e^{2κL}/a on [s₄−L,∞): *s₄ is good.*

(a) *W disappears.* Take a limit with base points ≥ s₄. By Step 3 hH ≤ 0 for σ ≥ 0, by Lemma 9.1 hH ≥ 0; so hH = 0 for σ ≥ 0, and (5.22) gives h = H = 0 there, hence everywhere. On [s₄,∞) p² ≤ ½+o(1) and Y ≤ 1/a, so Q ≥ c(H²+h²+e₂²+v²); since S(hH+ve₂) → 0 at infinity, hH+ve₂ ≤ 0 on [s₄,∞).
In the limit Sve₂ has the derivative S[(1−q²p²/m²)e₂²+(m²+q²e₁²/m²)v²] ≥ 0 and tends to 0 at −∞, so ve₂ ≥ 0. Together ve₂ = 0 for σ ≥ 0, so v = e₂ = 0, and n = 0. Therefore h, H, v, e₂, n, λ = o(1) uniformly on [s₄,∞).

(b) *The region starts isotropically.* Now 𝔅 = o(1) and ϖ ≤ 1/a in (5.27), so |ln(ε/β)(s₄)| = |∫_{s₄}^∞(λ+2hH)ds| = o(1), and β(s₄), ε(s₄) = (1+o(1))√a. Moreover

    ∫_{s₄}^∞ |1−2N| ε⁻¹ds ≤ C/√a.                                                                                       (5.28)

To see this use k₁(1−2N) = N′+k₃−λ, ∫k₃ε⁻¹ = 1/ε(s₄), ∫N′ε⁻¹ ≤ ∫Nk₃ε⁻¹ ≤ ∫(k₃)₊ε⁻¹, k₃ = θ+½λ+hH, ε ≥ √a and (5.27).

(c) *The amplitude.* (5.23) gives ∫_{s₄}^∞S(H²+h²+e₂²+v²) ≤ C|S(hH+ve₂)|(s₄) = o(S(s₄)). α increases, so ∫βε(H²+h²+e₂²+v²) = o((βε)(s₄)) = o(a), and with ε ≥ √a also ∫β(H²+h²+e₂²+v²) = o(√a). As |n| ≤ C(|H|+|e₂|+|v|), (5.24) gives βε|e₁| ≤ Ca on [s₄,∞), and

    a = lim βp ≤ β(s₄)|p(s₄)| + ∫_{s₄}^∞ βε|e₁| |1−2p²| ε⁻¹ds + o(√a) ≤ C√a + Ca ∫_{s₄}^∞(|1−2N|+2v²)ε⁻¹ds + o(√a) ≤ C√a.

(For the v² term: ε⁻¹ ≤ β/a because βε ≥ a.) This is false for large a. ∎

*Case (b), fluid.* Put h = H = v = e₂ = n = 0, N = p² = χ², e = e₁. The first line of (5.17) becomes k₁′+Kk₁ = 3−Y+NY+e²+½(ρ+3P), k₂′+Kk₂ = 3−Y+NY−e²−½(ρ−P), k₃′+Kk₃ = 3−NY−e²−½(ρ−P), the constraints k₁−k₂ = 2pe and k₁k₂+k₁k₃+k₂k₃ = 3−Y+NY−e²+P, and (βεe)′ = ½βεP′(χ). Then (5.18) holds with 2e²+ρ+P on the right, (5.19), (5.20) and the first equation of (5.24) are unchanged, and (5.21) has −ρ−P in place of the matter terms
(all from the same script). Every matter term has the sign used above. Step 1 and Step 2 hold as they stand; in the limits G = 0, so part (A) of the lemma alone gives N ≤ ½. Hence N ≤ ½+o(1) < m²/q² to the right of good points, and *there is no fluid there at all* (P = ρ = P′ = 0) for large members. Steps 3 and 4 hold without the hH terms. In Step 5 βεe is constant on [s₄,∞), so βε|e| ≤ Ca, and a = lim βp ≤ C√a follows as in (c). ∎

*Case (c), scalar.* Put N = p² = χ², e = ψ₁′/α, λ = k₃−k₂. The equations are

    k₁′+Kk₁ = 3−Y+NY+e²+2q²Nf²−m²f²,   k₂′+Kk₂ = 3−Y+NY−e²−m²f²,   k₃′+Kk₃ = 3−NY−e²−m²f²,
    p′ = e−k₁p,   (βεe)′ = βεq²f²p,   (Sf′)′ = S(m²−q²N)f,   k₁−k₂ = 2pe,   k₁k₂+k₁k₃+k₂k₃ = 3−Y+NY−e²+f′²+(q²N−m²)f².

(5.18) holds with 2e²+2q²Nf² on the right, (5.19), (5.20) and the first equation of (5.24) hold as for the fluid, (5.21) has −2f′²−2q²Nf² in place of the matter terms, and (5.22) is replaced by (Sff′)′ = S[f′²+(m²−q²N)f²]. The only new difficulty is the term −m²f² in the first equation: k₁ need not be positive where Y is small. It cancels in the combination

    k̃₁ := k₁+ff′ = α̃′/α̃,   α̃ := αe^{f²/2}:        (Sk̃₁)′ = S[3−Y+NY+e²+q²Nf²+f′²] ≥ S(3−Y).                          (5.22′)

(All these identities: part 4 of the script.) As in Step 1 the k_i are bounded; the left side of the k₃-equation is a sum of three curvature components of modulus ≤ κ², so NY+e²+m²f² ≤ 3(1+κ²); the difference of the first two equations gives q²Nf² ≤ C, the constraint f′² ≤ C. So f² ≤ 3(1+κ²)/m², a bound that is the same for the whole sequence, 1 ≤ α̃/α ≤ C, and α̃ can replace α wherever the proof uses the growth of α:

* *Step 1.* If k̃₁(s₁) = 0 for some s₁ > 0, then β(s₁) ≤ ρ₀ := 3^{−1/2}exp(3(1+κ²)/(2m²)), which depends only on K₀ and m. As before (5.22′) gives Y ≥ 3 at s₁ or at the left end s₂ of the component of {k̃₁ < 0} next to s₁, and in the second case k₂ ≤ k₁ < −ff′ on (s₂,s₁), so ln β increases by at most ½ sup f² there. Consequently, if β > max(1,ρ₀) on [s_b,∞), then k̃₁ ≥ 0 there and k̃₁ ≥ c on [s_b+1,∞).
* *Step 2.* "Good" is defined with k̃₁ ≥ c instead of k₁ ≥ c. (5.26) holds with another constant, because α(s)/α(s′) ≤ Ce^{−c(s′−s)} for s < s′. In a limit (Y = 0) S → 0 exponentially for σ → −∞, so λ ≡ 0, k₂ = k₃ = θ ≥ 0 and (α²(N−½))′ = −α²θ ≤ 0. If N(σ₁) > ½, then N−½ ≥ (N(σ₁)−½)α(σ₁)²/α(σ)² → ∞ for σ → −∞, but N is bounded. So N ≤ ½ in every limit, and N ≤ ½+o(1) on [s_b,∞) for good s_b.
* *Step 3.* m²−q²N ≥ M₀ on [s_b,∞). At infinity (Sf′)′ = O(e^{(3−Δ)s}) is integrable (Δ > 3), so Sf′ has a limit; it is zero, because otherwise f ~ e^{−3s}, in contradiction to f = O(e^{−Δs}). Hence f′ = O(e^{−Δs}) and Sff′ = O(e^{(3−2Δ)s}) → 0. So Sff′ increases to 0, ff′ ≤ 0, and **k₁ ≥ k̃₁ ≥ c on [s_b,∞)**. From here on Step 3 is that of the fluid.
* *Step 4.* Take ρ > max(1,ρ₀). In the definition of C₃ and s₅ replace N by N̂ := Ne^{−f²}, for which N̂′ = e^{−f²}(k₁−k₂)−2k̃₁N̂ ≤ C−2cN̂. Then N ≥ N̂ ≥ 1 on [s₁,s₅] and N ≤ CN̂ ≤ C on [s₅,∞). The rest is unchanged (without hH); S ≥ cα_cβ_ce^{c(s−s₁)} follows from α ≥ cα̃.
* *Step 5.* N ≤ C on [s_ρ,∞) follows with N̂ again, and s₄ is good. (a) Take a limit with base points ≥ s₄. As s₄−L is good for every L, Step 3 gives ff′ ≤ 0 on the whole line. In the limit Sff′ does not decrease and tends to 0 for σ → −∞, so ff′ ≥ 0. Hence ff′ ≡ 0, f′ = 0, (m²−q²N)f² = 0 and f = 0. So f, f′, λ = o(1) uniformly on [s₄,∞). (b) is unchanged. (c) ∫_{s₄}^∞S(f′²+M₀f²)ds ≤ |Sff′|(s₄) = o(S(s₄)), and α increases on [s₄,∞), so ∫βεf² = o((βε)(s₄)) = o(a). Hence βε|e| ≤ Ca on [s₄,∞), and a = lim βp ≤ β(s₄)|p(s₄)|+Ca∫|1−2N|ε⁻¹ds ≤ C√a. This is false for large a. ∎

*Remarks.* (1) The mechanism: if the curvature is bounded, then where β and ε are large the solution looks like a planar one, there χ² ≤ ½ + o(1), and a field with q < √2 m is not bound. So W is absent outside the region where β, ε ~ √a, and without W the electric potential βp cannot grow from O(√a) to a. For the massless W (m = 0) the hypothesis is empty: it is bound at every χ > 0.
(2) The hypothesis q < √2 m is what the proof needs. For Δ ≥ 3 the numerical threshold of the planar problem is √(3+2m²) (section 5′ [not included]), so the statement may hold up to there; for Δ close to 2 it cannot, because there the planar transition is of first order and lies lower. For Δ = 5 (q = Δ = 5 > √2 m = 4.899 but < √(3+2m²) = 5.196) the branch of condensates indeed ends, at a ≈ 1.17 (section 6.7).
(3) *Numerical illustration for Δ = 5.5, q = 5.5 < √2 m = 5.612* (`radial_branch.py`): the W branch starts at a = 0.6772357, and was followed to a = 1.053, where R_abcdR^abcd = 332 on the axis and a throat develops between the axis and the boundary region and grows longer as a increases (numerical; followed only to the resolution limit, and not converged to the extremal throat), as for Δ = 5. So here the branch seems to end at a finite amplitude, before its curvature diverges. What seems to form there is the horizon of Theorem 10 (see below; numerical evidence only).
(4) Charged dust shows the threshold √2 m numerically: the static branch ends for q/m = 1.02 … 1.41 and continues for 1.45 and 1.6 (section 6.7). For the Fermi fluid with q/m = 1.1 the branch ends at a ≤ 0.93 for every β up to 10⁴ (section 6.8 [not included]).
(5) *The scalar, numerically* (Δ = 7; `radial_branch.py`, `scale_invariant_scalar.py`, `scalar_shoot.py`). At the bound, q = 7 < √2 m = 7.483, no condensate branches off on the static Einstein–Maxwell branch up to a_max (section 4 [not included]), but condensates exist beyond it. We reached them from q = 8 by lowering the charge at a = 0.909. Their family ends near a = 1.072 like that of the heavy vector: the largest R_abcdR^abcd is 501 at a = 0.966 and falls to 444, the stretch with 130 < R_abcdR^abcd < 158 grows (0.05, 0.23, 0.76, 1.34, 1.55 at a = 0.909, 1.038, 1.064, 1.0706, 1.0714), and the mean of k₁ on it reaches 1.990, against κ₀ = 1.997 for the solution of Theorem 10 with the same a. For q = 8 > √(3+2m²) = 7.681 the family was followed to a = 2.466, with R_abcdR^abcd ≤ 148 and without a throat.
(An ordinary integration of the equations of case (c) from the values on the axis reproduces these solutions, compared at equal β, to 4·10⁻⁵ for q = 7, a ≤ 1.064, and to 8·10⁻⁵ for q = 8, a ≤ 2.21; along longer throats such an integration is exponentially sensitive. A separate shooting program, which the AI agent that checked the proof wrote from its own derivation of the equations, gives the same largest R_abcdR^abcd to 5·10⁻⁴ for a = 1.013 … 1.068 and follows the throat to the length 2.56 at a = 1.07245; for q = 7.4, still below √2 m, it finds the end near a = 1.256.)

### Static solutions with an extremal horizon at every large amplitude (Theorem 10, proved)

For q < √2 m and a → ∞ Theorem 9 excludes horizonless states of bounded curvature. With a horizon static states exist at every large amplitude, already in Einstein–Maxwell theory.

**Theorem 10.** Take W = 0 in (5.16). For every Y₀ ∈ (0,6) there is a static solution on −∞ < s < ∞ with boundary data a/r, a = a(Y₀), and flat boundary metric, which has an *extremal horizon* at s → −∞ instead of an axis. By this we mean: −g_tt → 0 at infinite proper distance, and the solution approaches a throat AdS₂×ℝ² wrapped around the axis, β → β₀ = Y₀^{−1/2}, ε → ε₀ > 0, α ∝ e^{κ₀s} with κ₀² = 6−Y₀, χ → 1/√2. On the whole solution

(i) α′, β′, ε′ > 0, and χ decreases from 1/√2 at the horizon to 0 at the boundary;
(ii) E² ≤ 3 for the total electric field, and **R_abcdR^abcd < 144**.
(iii) a is a continuous function of Y₀ with a > β₀/√2, so a → ∞ for Y₀ → 0; and a(5.99) < 0.29690 (verified integration). So there is a solution for **every a ≥ 0.2969**, in particular for every a > a_max = 0.6775, where the horizonless solutions of Theorem 8(a) have ended.
(iv) *Stability; no condensate branches off.* As χ² < ½, Theorem 7 [not included] applies for every q ≤ √2 m: for spin 0, ½ and 1 there is no static mode of finite energy, and for spin 0 and 1 no exponentially growing one. At the bound q = Δ this means Δ ≥ 6, 5.121 and 5.236. Nor are there scale-invariant static modes r^γf(s), 0 ≤ Re γ ≤ 1, with ∫αβε|f|²ds < ∞ (for Dirac fields V^{1/2}ψ = r^{iν}f(s) with ∫βε|f|²ds < ∞), from which scale-invariant condensates could branch off (γ = 0): for scalar and Dirac fields if q ≤ √2 m, for the vector if q² ≤ 2m²−Y₀/2 (at the bound: Δ ≥ 5.829 for all Y₀), and in the polar channel (5.16) for all q < √2 m.
(v) *The horizon is not smooth.* All scalar invariants formed from the curvature tensor stay bounded, but for an observer who falls in with zero angular momentum (four-velocity T) the component R(T,φ̂,T,φ̂) grows like V^{γ₀−2}, V² = −g_tt, with 0 < γ₀ < 1, and diverges after a finite proper time.

| Y₀ | → 6 (numerical) | 5.99 | 5.5 | 5 | 4 | 3.68 | 2 | 1 | 0.1 | 0.01 |
|---|---|---|---|---|---|---|---|---|---|---|
| a (for Y₀ ≤ 5.99 proved, error ≤ 5·10⁻⁷) | → 0.2887 = 1/(2√3) | 0.2968904 | 0.4021045 | 0.4769800 | 0.6250849 | 0.6774860 | 1.0748832 | 1.6310336 | 5.4464605 | 17.310814 |
| β₀ | 0.4082 | 0.4086 | 0.4264 | 0.4472 | 0.5000 | 0.5213 | 0.7071 | 1.0000 | 3.1623 | 10.000 |
| ε₀ (numerical) | → 0 | 0.0194 | 0.1314 | 0.1912 | 0.2967 | 0.3318 | 0.5829 | 0.9168 | 3.1370 | 9.9920 |

Numerically a(Y₀) decreases monotonically to 1/(2√3) as Y₀ → 6. For a → ∞ the solutions become planar extremal Reissner–Nordström–AdS (a/β₀ → √3).

*Proof.* With e = e₁ and h = H = v = e₂ = n = 0 the constraints in (5.17) are k₁ = k₂+2pe and

    k₁k₂+k₁k₃+k₂k₃ + Y(1−N) + e² = 3,                                                                                    (5.29)

and with them the equations become

    k₂′ = k₁k₃−k₂²,   k₃′ = k₁k₂−k₃²+Y(1−2N),   Y′ = −2k₂Y,   p′ = e(1−2p²)−k₂p,   e′ = −(k₂+k₃)e.                      (5.30)

The left side of (5.29), with k₁ = k₂+2pe inserted, is an exact first integral of (5.30). The throat k₂ = k₃ = 0, p = 1/√2, e = κ₀/√2, Y = Y₀ is a line of fixed points. Small perturbations behave as e^{ℓκ₀s} with (ℓ²−1)(ℓ+2) = 2Y₀/κ₀², besides the change of Y₀ itself. Exactly one root is positive (ℓ > 1), the other two have negative real parts. So every fixed point has a one-dimensional unstable manifold, which depends continuously on Y₀. Take the half with k₂ > 0; near the throat k₃ ≈ ℓk₂ > 0 and p < 1/√2 there.
*Global existence.* The set k₂, k₃, e > 0, 0 < p < 1/√2 is invariant: k₂′ = k₁k₃ > 0 at k₂ = 0, k₃′ > 0 at k₃ = 0, p′ < 0 at p = 1/√2, p′ > 0 at p = 0. In it all terms of (5.29) are positive, so k₂² ≤ k₁k₂ ≤ 3, e² ≤ 3, Y ≤ Y₀ and k₃′ ≤ 9−k₃². Hence the solution exists for all s.
*Boundary.* (Sλ)′ = SY(1−2N) ≥ 0 by (5.19), and Sλ → 0 at the throat, so λ = k₃−k₂ ≥ 0 and k₂′ ≥ k₂λ ≥ 0. So k₂ increases to a limit k_∞ > 0, Y and e decrease exponentially, k₁−k₂ = 2pe → 0, k₂′ → 0 gives k₃ → k_∞, and (5.29) gives k_∞ = 1. This is an AdS boundary. As 2pe and λ decrease exponentially, α/β and ε/β have finite limits. A rescaling of t makes the first equal to 1. The second can be set to 1 with φ of period 2π, because ε enters (5.30) only through k₃ and there is no axis that would fix its normalisation. So the boundary metric is flat.
At a zero of p′ we have p″ = e′(1−2p²)−k₂′p < 0; since p′ < 0 near the throat, p′ < 0 everywhere. This is (i).
*(ii)* Put X = Y(1−N), w = YN ≤ X. The curvature formula above becomes
¼R_abcdR^abcd = (k₂k₃+2e²)² + 2(k₁k₃)² + (k₁k₂+X−w)² + (k₁k₂+X+w)² + (k₂k₃)² + 8we². It increases with w. For w = X it is at most 4(k₁k₂+k₁k₃+k₂k₃+X+e²)² = 36, because all coefficients of the difference are ≥ 0, and that of (k₂k₃)² is positive. And E² = e²+YN ≤ e²+X ≤ 3.
*(iii)* By (5.24) (βp)′ = βe(1−2p²) > 0, so a = β₀/√2+∫βe(1−2p²)ds > β₀/√2. The integrand decays exponentially at both ends, uniformly for Y₀ in compact subsets of (0,6), so a is continuous. The bound for a(5.99) and the other proved values come from `code/horizon_bound.py` (ball arithmetic). In the variables R = k₃/k₂, T = (1−2p²)/k₂ the unstable manifold enters through a small box around the attracting point R = ℓ, T = 2/(κ₀(2+ℓ)); the program checks that the vector field points inwards on the faces of the box, integrates from k₂ = 2⁻⁴⁴ outwards with verified error bounds, and uses βp < a ≤ βp+βe/k₂ at the end, which holds because (βe)′ = −k₃βe and k₃ ≥ k₂, k₂′ ≥ 0. With a → ∞ for Y₀ → 0 the intermediate value theorem gives all a ≥ a(5.99).
*(iv)* Scalar: (Sf′)′ = S[m²−q²p²−Yγ(γ−1)]f. For F = |f|² and γ_r = Re γ this gives ½(SF′)′ ≥ S[m²−q²p²+Yγ_r(1−γ_r)]F ≥ 0, so SF′ does not decrease. If its limit at s → ∞ were positive, F would be bounded below there, and if its limit at s → −∞ were negative, SF would be bounded below there (S ∝ e^{κ₀s}); both contradict ∫SF ds < ∞. So SF′ is constant, and F = 0 because m²−q²p² > 0 (p < 1/√2). Vector: use the identity in the proof of Corollary 5 [not included] with w = β², 1/w = Y, and s, φ in place of the angles. The flux terms at s → ±∞ vanish along a sequence, because the coefficients are bounded and so the first derivatives have finite norm as well. The condition q²χ²+1/(4w) ≤ m² holds, since q²p²+Y/4 < q²/2+Y₀/4 ≤ m². Dirac: take the norm of the equation for φ = V^{1/2}ψ as in Theorem 7 [not included], on a shell r₁ < r < r₂; |φ|² does not depend on r, so the flux terms at r₁ and r₂ cancel (those at s → ±∞ vanish along a sequence because the norm is finite), and (m²−q²/2)‖φ‖² < 0 unless φ = 0.
Scale-invariant polar vector: (5.22) with N = p² and u = βh reads ½((αε/β)(u²)′)′ = S[H²+(m²−q²p²)h²] ≥ 0, and as for the scalar u = 0. Then (5.23) is (Sve₂)′ = S[(1−q²p²/m²)e₂²+(m²+q²e₁²/m²)v²] ≥ 0, and Sve₂ has limits at both ends, which are zero for a mode of finite norm, so v = e₂ = 0.
*(v)* A static observer frame is singular at the horizon, so take a geodesic with energy 𝓔 and zero angular momentum. As ∂_φ is a hypersurface-orthogonal Killing vector, R(T,φ̂,T,φ̂) = −ε̈/ε, where the dot is the derivative with respect to proper time. In the throat |∇ln V|² = κ₀²+Y₀ = 6, and ln V = √6 n for a unit coordinate n of AdS₂; so s = κ₀n/√6+const·y with y along the orthogonal flat direction, and the perturbation of ε is ∝ e^{ℓκ₀s} = V^{γ₀}·e^{const·y}, γ₀ = ℓκ₀²/6. On the geodesic dV/dτ → −√6 𝓔 while y stays finite. So −ε̈/ε ≈ 6𝓔²γ₀(1−γ₀)V^{−2}·δε/ε₀ ∝ V^{γ₀−2}. Finally γ₀ < 1, i.e. ℓ < 1/u with u = κ₀²/6 ∈ (0,1), because (ℓ²−1)(ℓ+2)−2(1−u)/u increases with ℓ and equals (1−u)(1+3u)/u³ > 0 at ℓ = 1/u. ∎
(`code/scale_invariant_horizon.py`: all identities from the metric by computer algebra, the family by ordinary numerical integration, which agrees with the proved values of a in all digits, and a geodesic integrated into the throat, which gives the exponent γ₀−2 and the coefficient in (v) to five digits for eight values of Y₀. `code/horizon_modes.py`: smallest charge of a static scalar mode for five values of Y₀ and m² = 4, 18. It is above √2 m, as (iv) says, and agrees with the threshold of the throat, q² = 2m²+κ₀²/2 for γ = 0 and q² = 2m²+3 for γ = ½, to 1.2·10⁻³.)

Property (v) is not special to this profile. arXiv:2210.02473 finds that almost all extremal horizons in AdS₄ are singular in this sense ("tidal forces diverge as one crosses the horizon") while "all scalar curvature invariants remain finite". The growth at issue in the question concerns curvature invariants in the region outside horizons. They stay bounded here; but (v) shows that the static state is not a smooth geometry at its horizon.

*Meaning.* Let Δ > 5.236 and Δ ≤ q < √2 m. At large amplitude there are static, polar, scale-invariant states with bounded R_abcdR^abcd, but those with a regular axis instead of a horizon are excluded by Theorem 9. The states of Theorem 10 carry the electric flux βεe ≠ 0 per unit of ln r through the horizon. Without charged matter a regular axis forces this flux to vanish, so the charge has to be brought there, for instance by pair creation.
So within this class of states the charged field can replace the growth of the curvature invariants by the formation of a horizon, but not by a horizonless condensate, as the scalar with Δ = 2 does in arXiv:1709.07880. (By Theorem 9(c) a scalar with Δ > 6 at the bound cannot do so either.) We do not claim that the states of Theorem 10 are the only ones, and we did not compute whether a driven system reaches them.

*How a branch of condensates ends (numerical, `throat_compare.py`).* For Δ = q = 5.5 the horizonless W branch was followed to a = 1.053. A throat opens between the W field at the axis and the boundary region: the proper length of the stretch with 130 < R_abcdR^abcd < 158 (AdS₂×ℝ²: 144) is 0.21, 0.56, 0.78, 1.00, 1.21 at a = 1.0243, 1.0429, 1.0478, 1.0511, 1.0531, and the mean of k₁ on it is 1.62, 1.81, 1.87, 1.90, 1.91, rising towards the value κ₀ = 1.98 of the solution of Theorem 10 with the same a. At the same time V at the axis falls (−ln α = 3.5 … 5.9).
Outside the throat the solution at a = 1.0511 agrees with that of Theorem 10 of the same amplitude (Y₀ = 2.069): for β > 0.83, where R_abcdR^abcd < 55 and |W_t|/V < 6·10⁻⁴, ε(β) agrees to 1.4·10⁻⁴ and χ(β) to 7·10⁻⁴, and for β > 1.1 to 3·10⁻⁵ and 1.5·10⁻⁴. The same is found for Δ = 5.5, q = 5.7 (a = 1.214) and, less far into the throat, for Δ = q = 5 (a = 1.121). This suggests that the branch ends when the throat becomes infinitely long, i.e. when the charge of the condensate is enclosed by the extremal horizon of Theorem 10. For a → ∞ its throat is linearly stable against W as long as q² < 3+2m² (section 5′ [not included], (5.9) [not included]).

![Profile a/r: largest curvature invariant against the amplitude](figures/fig7_profile_a_over_r.png)

*Figure 7. The profile a/r. Static solutions without interior horizon: Einstein–Maxwell theory (blue, solid; exact), massless W at the bound (orange) and at 0.75 Δ (orange, dotted; existence proved for all amplitudes, Theorem 8), and a heavy W at the bound (green; numerical). Blue, dashed: solutions with an extremal horizon along the axis (Theorem 10); R_abcdR^abcd → 144 at the horizon.*

We have not found these solutions in the literature we opened. arXiv:1412.1830, which treats the profile a/r and profiles with a 1/r tail, reports for the latter: "We were unable to extend our marginal profiles above this value" (the maximal amplitude). The same paper has hovering black holes also for a smooth profile with a 1/r tail (its profile M2).


*[Not included: lines 902–1036 of the run's solution.md, the heading of Section 6 and Sections 6.1–6.6: numerical static condensates for smooth profiles (method, onset, massless and Higgsed vectors). Not part of this submission.]*

### 6.7 The profile a/r: exact data at the fold, dust, and W condensates

For the scale-invariant profile A_t = a/r on the boundary the Einstein–Maxwell solution is known in closed form (arXiv:1412.1830, Sec. II.A, eqs. (II.10)–(II.11); hyperbolic RN–AdS in conformal coordinates; `pointcharge_check.py`). Its branch ends at a fold a_max = 0.677490746943573, where χ = 0.929707898718 < 1. So particles with 1 ≤ q/m < 1/χ = 1.0756 have not condensed when the branch ends:
the onset charge at a_max crosses q = Δ at Δ = 5.19 (spin 0), 4.63 (spin ½), 5.69 (spin 1) and tends to 1.0756 m (`a_over_r_modes.py`). For this (singular) profile superextremality is not sufficient even for condensation on the stable branch; for Δ ≥ 22.12, 21.34, 21.43 and spin 0, ½, 1 this is proved (Corollary 5 [not included]).

*W condensates at q = Δ, polar channel* (one-dimensional problem, `radial_branch.py`):

| Δ | onset a | followed to | K at the end |
|---|---|---|---|
| 2 | 0.6095329 | 109.6 | 30.3 (coarse grid, about 1 % too low: the ordinary integration from the certified data of Theorem 8 gives 30.68 at a = 47.5; planar limit 30.69) |
| 3 | 0.6596360 | 20.27 | 63.58 (planar limit 63.56) |
| 4 | 0.6727399 | 2.353 | 124.3 |
| 5 | 0.6765899 | ends at a ≈ 1.17 | 219, throat grows; approach to the extremal solution of Theorem 10 (numerical) |
| 5.5 | 0.6772357 | 1.053 (resolution limit) | 332 on the axis, a throat develops and grows (numerical) |

For Δ = 2 the existence at every amplitude is proved, also for q = 0.75 Δ, 0.8 Δ and 1.2 Δ (Theorem 8). For Δ = 5 the branch at the bound has to end, because the planar core needs q ≥ 5.196 (section 5′ [not included], numerical); for Δ = 5.5 Theorem 9 proves that it cannot go on to all amplitudes with bounded curvature. At a = 1.666 the charge needed is below 5.281 (K = 127, still falling). In-plane channels at Δ = 3 (a = 0.80 and 0.77): solutions down to q = 2.944 (chiral) and 2.97 (linear).

*Charged dust* (`dust_n1.py`): the static branch continues past a_max for every σ > 1 tested. It ends in a throat at a = 0.8902 (σ = 1.02), 0.9074 (1.05), 0.9433 (1.1), 1.188 (1.3), ≈ 1.55 (1.41) and continues without end for σ > √2 (1.45 and 1.6 tested), as Theorem 5 [not included] and Theorem 2 [not included] lead one to expect.


*[Not included: lines 1056–1639 of the run's solution.md, Sections 6.8–6.15 (Fermi fluid, scalars, verification of the numerics, the Einstein–Maxwell branch beyond the published maximal amplitudes, metastable states and all time evolutions), Section 7 (spin ½, with Theorem 6 and Corollary 4), Section 8 (what the results mean for the question) and Section 9 (sources, limitations and how the text was checked), the end of the run's write-up. Part I, §§I.4–I.7, replaces Sections 8 and 9.]*
