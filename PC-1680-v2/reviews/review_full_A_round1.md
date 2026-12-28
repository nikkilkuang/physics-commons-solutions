# Referee report on the whole document ("full A", round 1)

**Verdict: PASSED AFTER MINOR FIXES.**

I read all of `solution.md` and all of the code it relies on, re-derived every step of Parts 0–6, and tested the quantitative claims with my own programs.

* **Errors that break the theorem: none found.**
* **Gaps in Parts 0–5 that need a new argument: none found.** The Main Theorem (N = 4096 and N ≥ N_0) and the Corollary follow from what is proved.
* What must be fixed is outside the proof: one false statement and one wrong attribution in the comparison with Durkee (F1, F2), one wrong sentence in the one-page summary (F3), two missing credits (F4), and `run_all.py`, which fails from a clean state and reports "ok" although some of the quoted results are only printed and never tested (F5). The rest is cosmetic.

*Version read:* `front.md` md5 eb2d8159, part1 df188021, part2 fa75de56, part3 f207385d, part4 6865a488, part5 847d9222, part6 e7605a19, `solution.md` 3de4ff7c (byte-identical to the output of `make_solution.py`). Line numbers "s:n" are lines of `solution.md`. While I was working, `arb/ringpoly.py` and `arb/ringadm.py` were changed by somebody else in one line each (atomic writing of the cache; no change in the mathematics). My scripts are in `/workspace/scratch/review_full_A/`. I did not open `log.md`, `plan.md` or other people's `scratch/`; I opened the earlier files in `reviews/` only after this report was finished (Section 8).

## 1. Interfaces between the parts

"OK" means: the hypotheses of the statement that is used are satisfied where it is used. All of them were checked by re-derivation; "+ num." marks an additional numerical test of mine (Section 6).

| # | Statement used → place of use | What has to match | Result |
|---|---|---|---|
| 1 | (S1)–(S5) → Lemma 1.1, Thm 1.3 | t < t_*; free points and axes both covered | OK + num. |
| 2 | Lemma 0.2 → continuity in t (§1.4, Parts 3, 5) | compact I; g_t changes only by a diffeomorphism near infinity: D and the collar are untouched, and (C1) is a pointwise invariant statement | OK (wording: F6) |
| 3 | Thms 1.3, 1.6, 1.7 → Part 2 | T³-invariant fields, all 0 < t < 1, replacing T+bZ by T+b_φ∂_φ+b_ψ∂_ψ | OK |
| 4 | Index 0 → Cor. 1.9, Lemma 3.3, Prop. 3.5 | needed on the *whole* space of characters {jN}, not character by character, and on the real class X_(N); m ≥ 0 suffices, used with m ≥ 3 and m−1 ≥ 2 | OK, stated and proved in that form |
| 5 | Thm 2.1 → Lemma 3.3, Prop. 3.5 (j = 0) | T³- **and** Ĵ-invariant fields; X_(N) contains the Ĵ-condition | OK |
| 6 | Thm 1.8, Cor. 1.9 → (H_N) for large N | β_0 = 4η; r_N, ℓ_N of §1.4 depend continuously on t; signs at both ends of I_N | OK |
| 7 | Thm 5.1 → (H_N) for N = 4096 | β_0 = η = 0.14; r_N, ℓ_N of (5.10); scale k_t = 1/u versus κ = 1 | OK, see passage 7 below |
| 8 | (H_N) (complex, single character e^{iNθ}) → §3.3 (real class) | ℓ_N(σu) = conj ℓ_N(u) makes ℓ_N real on X_(N); r̃_N = r_N+Ĵ*r_N lies in Y_(N) | OK |
| 9 | (H_N)3 → sign change of D(t,s) | D(t,0) = d_N(t); D continuous on I×[−s_0,s_0]; needs only d_N ≠ 0 at the two ends | OK |
| 10 | Lemma 3.4 → Prop. 4.1 | bounds in all X^{m'} with a factor \|s\| | OK |
| 11 | (3.4) → Thm 4.7 | convergence in every X^{m'}, hence C^∞_loc | OK |
| 12 | Lemma 2.2 → Thm 4.7 | a solution that is only T,Z-invariant, with character e^{iNθ}, only O_∞(r^{-1}) | OK, needs only Thm 1.3(4) |
| 13 | (H_N)1 → Thm 4.7 | ŵ is a *complex* covector of one character, *without* reality or Ĵ-symmetry; (H_N)1 is formulated for exactly this class | OK |
| 14 | Constant μ in Prop. 4.1 → Lemma 4.6(b) | μ must not depend on the direction; the monopole term of the Newton potential is constant, and the seed's is constant by an exact formula | OK + num. |
| 15 | Re g^{ij} > 0 on the collar (Thm 1.3(a)) → Lemma 4.2, Prop. 4.3 | persists for small u | OK |
| 16 | Lemma 1.1 + smallness of u → Prop. 4.4 | on Σ° up to the horizon and infinity (b = Ω_t on the collar, b = 0 on the end) | OK |
| 17 | Prior Result A → (S5), §1.4, §3.5, §5.8 | statement in the prior `proof.md` is the one quoted | OK + num.; for N = 4096 it only serves to call the certified contact "t_*", since P_t > 0 on I follows from (C1), (C2) |
| 18 | Prior (A6) → Lemma 1.7a | re-proved in full here | OK + num. |
| 19 | Parts 3, 4 → Main Theorem 1–5 | 1: Prop. 3.5; 2: Prop. 4.1 (μ > 0: Lemma 4.6(a)); 3: Props. 4.3, 4.4; 4: Thm 4.7, Cor. 4.8; 5: §3.5, strict 0.54 < N(t_*−t_b) < 0.57 because d_N ≠ 0 at both ends | OK |

## 2. The passages that had never been refereed

| # | Passage | Result | How checked |
|---|---|---|---|
| 1 | Lemma 3.4 (s:547–557) | OK | Re-derived twice. 𝔏_u u = F_t(u) and the coefficients contain no ∇²u; product estimate (m'−\|α\|)+(\|α\|−1) = m'−1 > 5/2; W^{2,2} estimate for a scalar complex principal part; scaling on annuli; induction from m' = m+2 ≥ 5 |
| 2 | §3.5, convergence in every X^{m'} (s:569–573) | OK | Limit in X^{m+2} from the uniform O(s²) and continuity of u_1; bounded in X^{m'+1}; interpolation on compact sets and scaled annuli |
| 3 | Lemma 2.2, last two sentences; use in Thm 4.7 (s:368–370, 678) | OK | Proof uses only decay of the coefficients on the end. In Thm 4.7 the hypothesis is met with ŵ = O_∞(r^{-1}); the result O_∞(r^{-2}) gives ŵ ∈ X^1, which is what (H_N)1 needs |
| 4 | Prop. 4.1 (s:585–593) | OK | Re-derived: source O(r^{-4}) → r^{-2}(1+log r) → source r^{-6}(1+log r)² → constant·r^{-2}+O(r^{-3}); Z fixes no vector of ℝ⁴; parity count for the ti-components gives f_ti = O(r^{-7}). μ of the seed checked exactly and numerically |
| 5 | Lemma 4.2 (s:599–609) | OK | Re-derived: L_δ → constant-coefficient operator; U∘Θ_μ−U ∈ H; analytic implicit function theorem; evaluation at 0 is continuous on H since k+2 > n/2 |
| 6 | Prop. 4.3, Prop. 4.4 (s:611–641) | OK | Re-derived. With SymPy: pull-back of (4.4) equals (4.3) identically; g(K,K) = −aVW; determinant −(a/2)² det q on W = 0; g(K,·) = ½aV dW there. (4.2) is complete: the weight-2 part of Sym² is generated by ω_1²−ω_2² and ω_1ω_2. Lorentzian signature by boosting to \|V\| = \|W\|. DOC, event horizon, Cauchy property re-derived |
| 7 | Part 5, remark on the scale (s:705) | OK | W_s, r_Nℓ_N and G_N transform with s^{-2}, s^{-2}, s^{2}; β_0 and d_N are unchanged |
| 8 | §5.8, contact and t_*; `contact.unique_on_D` | OK | t' ≥ t_* by (S5) at t'; z_* ∈ D by (C1) at t_*; box covering starts from a rectangle that contains D̄; code read line by line. My own Newton solution for t_* agrees to 25 digits |
| 9 | Part 6 against arXiv:0812.0235 | formulas and verbatim quotations OK; **two statements wrong (F1, F2)** | All polynomial identities and (6.2), (6.3) re-derived with my own typing; (6.4), (6.5), c_* recomputed to 15 digits; every quotation compared with the TeX source |

## 3. Findings

### 3.1 False or misleading statements outside the proof (to be corrected)

**F1. Part 6, "The effect is confined to seeds very close to extremality" (part6_durkee.md:79–85 = s:982–988).**
Sentences: "*The effect is confined to seeds very close to extremality. … (6.5) … In addition the momentum ratio must be close to the co-rotating one, since otherwise the pit (6.3) at the horizon is present.*"
Nothing in the text proves this, and as written it is false or misleading in three ways.
(a) (6.5), 3.9·10⁻⁴, is the value at which trapping begins for the *single* ratio Φ/Ψ = −1/2. For neighbouring ratios it begins much earlier.
(b) The "since" is wrong: a trapped region and the pit coexist, separated by a potential barrier. All examples below have p(K) ≠ 0, so the pit is present.
(c) The reader is led to believe that the seeds used in the paper (t < t_*) carry no trapped zero-energy null geodesics. They do.
Examples on the document's own curve u = u(t), all with t < t_*, normalised to Ψ = 1. For each line I certified with Arb (`t20_trap_table.py`) that U_0/G is < c at the middle x and > c at both ends of the x-interval, and that V_0/|G| is < −c at the middle y and > −c at both ends of the y-interval. So a geodesic that starts at the middle point stays in the rectangle for ever:

| t | Φ/Ψ | c | x: left, middle, right | y: left, middle, right | y_h | λ/(2√ν)−1 |
|---|---|---|---|---|---|---|
| 0.86 | −0.4814 | 0.2962 | −0.36, −0.25, −0.14 | −3.32, −3.10, −2.88 | −3.7443 | 2.8·10⁻³ |
| 0.90 | −0.48775 | 0.3075 | −0.40, −0.25, −0.11 | −3.50, −3.00, −2.55 | −3.7380 | 1.4·10⁻³ |
| 0.9457155 (in I, σ = 0.553) | −0.4960 | 0.3212 | −0.43, −0.27, −0.08 | −3.68, −3.00, −2.43 | −3.7337 | 3.9·10⁻⁴ |

I also integrated such geodesics (t = 0.87, 0.90, 0.945) with the raw metric, without using separability: they oscillate about 45 times in x and 11 times in y and stay in the rectangle. A numerical scan (not a proof) finds trapping on this curve from t ≈ 0.845 on (excess 3.6·10⁻³, nine times (6.5)) and in the two-parameter family from t ≈ 0.83 on (small u, excess 4.5·10⁻³), at ratios up to 5% away from co-rotation.
*The theorem is not affected:* these momenta have p(Z) = Ψ+2Φ ≠ 0, and T,Z-invariant fields see only covectors with p(T) = p(Z) = 0. §6.4, first bullet (s:992–993), is true for the momenta (6.1).
*Repair:* "For the co-rotating momenta (6.1) on our curve the effect starts at t = t_*, where λ/(2√ν)−1 = 3.874·10⁻⁴. For slightly different ratios, for which the pit (6.3) is present but separated by a barrier, a numerical scan finds trapped geodesics on our curve down to t ≈ 0.845 (excess 3.6·10⁻³), always within about 5% of co-rotation. A survey that does not look at nearly co-rotating momenta of nearly extremal rings can miss this." Add to §6.4: "Seeds with 0.845 ≲ t < t_* do have trapped zero-energy null geodesics with other momenta; these have p(Z) ≠ 0 and play no role for T,Z-invariant fields."

**F2. Part 6, "Durkee *proves*" (part6_durkee.md:8–9 = s:911–912; also line 11 and the title of §6.2).**
Sentence: "*Durkee* proves *that there are no closed zero-energy null orbits when one of the two angular momenta vanishes (Φ = 0).*"
(a) The source gives no proof. It says "it can be shown (by differentiating and using the bounds on allowed values of λ, ν in various ways)" (`3geo.tex`:92). §6.2 itself says correctly "states (derivation indicated, not printed)".
(b) "one of the two" is not correct for Ψ = 0: the same paper, "Critical Case λ = 1−ν" (`3geo.tex`:126–129), exhibits a *stable circular zero-energy null orbit* on the axis y = −1 at x = 0. It is the closest relative of the orbit used here and should be mentioned. (It does not concern the present seeds: λ+ν ≤ 0.61 on the curve.)
(c) The introduction of that paper (`1intro.tex`:13) states without restriction that zero-energy null geodesics come out of the white hole and fall into the black hole in finite parameter time. The present orbit contradicts that sentence too, not only the "numerical investigations".
*Repair:* "states" instead of "proves", "when Φ = 0" instead of "when one of the two …", "The case Φ = 0" as title of §6.2, and one sentence each for (b) and (c).

**F3. Section C describes Part 2 wrongly (front.md:63 = s:63).**
Sentence: "*A linearized Mazur identity shows that it is pure gauge once four boundary numbers (conical deficits and surface gravity) vanish, and an explicit 4×4 determinant … shows that these four numbers are independent.*"
The Mazur step (Lemma 2.4) needs the vanishing of four *other* numbers, L(h): the variations of the two finite rod lengths and of the two angular momenta. The determinant concerns M(h): conical deficit, surface gravity, Ω_φ, Ω_ψ. As printed, the summary asserts a uniqueness statement that is not proved. Part 2 itself is correct.
*Repair:* "A linearized Mazur identity shows that it is pure gauge once the variations of four numbers (two rod lengths, two angular momenta) vanish. An explicit determinant on the unbalanced (Chen–Hong–Teo) family shows that these are determined by the variations of the conical deficit, the surface gravity and the two angular velocities, which are zero for a zero mode."

### 3.2 Missing credit

**F4. Sections D and G (front.md:76–77, 110–118), §1.1, §3.2.**
(a) *A. Adam, S. Kitchen, T. Wiseman, arXiv:1105.6347* lies in `/workspace/sources` and is cited nowhere. Its main point is that the Einstein–DeTurck ("harmonic Einstein") equation for stationary black holes is elliptic, also inside ergoregions, if the rotational Killing fields of the horizon are kept and the Killing orbits are Lorentzian. That is the starting idea of Theorem 1.3 and of §3.2. It must be cited, with a sentence on what is new here (smooth complex metric on the filled manifold, weighted spaces, Gårding inequality, index 0, exact place where ellipticity fails).
(b) *Dias, Figueras, Monteiro, Reall, Santos, arXiv:1001.4527.* The abstract (it is in the stored search result `sources/queries/single_killing.xml`) reports time-independent linear perturbations of Myers–Perry black holes in nine dimensions that break all but one rotational symmetry, "interpreted as evidence for the existence of a new 70-parameter family of black hole solutions with only a single rotational symmetry". This is the closest earlier evidence for the conjecture by the same mechanism (bifurcation from a stationary zero mode) and belongs in Section G.
(c) arXiv:2009.08762 is called "opened" in Part 4 (s:691) but is missing in the list of Section D.

### 3.3 Reproducibility

**F5. `run_all.py`.**
(a) *It fails from a clean state.* In a copy without the cache files `*.pkl` the first run (`quick` mode, 6 instead of 8 workers) gave 9 failures out of 21 (`FileNotFoundError: verify/seed_gram.pkl`), because `verify_seed_algebra.py`, which writes this file, is started in parallel with the scripts that read it. For the same reason the other scripts test the shipped cache, not the file just rebuilt from the metric. (The shipped caches are byte-identical to rebuilt ones, and the second run passed 21 of 21, so no result is in doubt.) *Repair:* run `verify_seed_algebra.py` first and alone, and let it compare with an existing file before replacing it atomically.
(b) *Some results are printed but not tested.* `check_durkee_orbit.py` (all identities of §6.1, (6.2), (6.3)), `verify_seed_horizon.py` (Ω_ψ/Ω_φ and the closed form of κ in (S3)) and `verify_cht_rank.py` (the determinant (2.9)) contain assertions for other statements, but only *print* these. "False" or another formula would still be reported as "ok". I read the logs and checked each of these statements independently; all are correct. *Repair:* turn them into assertions.

### 3.4 Cosmetic points

* **F6.** part1_B4.md:49 (s:172): "*for t ∈ I, where I = [t_0, t_*] is fixed in §1.4*". Parts 3 and 5 use other intervals I. Say that Lemma 0.2 is applied with a compact interval that contains the I of (H_N).
* **F7.** Section D (s:73–74) says that (A6) is "not re-proved here", but Lemma 1.7a proves it; and "a polynomial frame" should be "a constant frame" (§5.3).
* **F8.** front.md:47: the "Statement" cell of the Durkee row is empty.
* **F9.** s:116: "since June 2026". The stored query is `de > 2026-06`, i.e. after June.
* **F10.** Prop. 4.3 and Cor. 4.8 (s:623, 684): say explicitly that Z acts on the factor 𝓗 of 𝒩, so that Z and T = K−Ω_tZ extend to M and are complete there. `M_ext` (s:634) is never defined.
* **F11.** Double meanings that are not in the lists of local notation: μ (measure, mass coefficient, CHT parameter, translation parameter in Lemma 4.2, √−g in §5.3), V and W, N, Λ, η, σ (involution, ρ̇/ρ, flow parameter, and N(t_*−t) in Part 5, which is never defined there), s, κ, γ, p, δ_1. None of them stopped me, but one table of symbols would help.
* **F12 (suggestion).** Section F should say that Theorem 5.1 also rests on the correctness of FLINT/Arb, python-flint and about 1300 lines of code in `arb/`. For N ≥ N_0 only exact algebra is used.

## 4. Statement versus proof (Sections A–G)

* *Main Theorem 1–5, Corollary:* each clause is proved (row 19 of Section 1). The quotation of Reall's conjecture is verbatim, and D = 5 is the case settled. "Exactly" is correctly restricted to continuous isometries.
* *Section C:* correct except F3. *Section D:* correct except F4(c), F7. *Section F:* honest (non-effective N_0 and s_2, one curve of seeds, no human referee); see F12.
* *Section G:* the descriptions of 0912.2352, 2206.11782, 1105.4167, 1505.04793, 1302.0291 agree with their stored abstracts. The claim about newer papers is limited to the stored searches, and I found nothing in these that contradicts it. Incomplete, see F4.
* *Citations with technical content*, compared with the local sources: PS metric (retyped by me, Ricci-flat to 10⁻²⁶); Santos–Way Eq. (7); Hollands–Yazadjiev Φ-matrix and divergence identity = (2.7); Chen–Hong–Teo (3.1)–(3.4), (3.6), (3.7), App. A; Chruściel et al. (comparison only). All real and used for what they contain.
* *Prior package:* Result A is quoted correctly, and the "prior certificate" column of §5.8 agrees with the prior `proof.md`.

## 5. Reproducibility

`python3 /workspace/solution/run_all.py`, run once: **22 of 22 passed, 91 s.** All stages of `certify_4096.py` print PROVED, and the logged numbers are those of the table in §5.8 (7284 accepted and 482 excluded boxes, loss < 0.499881, tensors −0.327987, covectors −0.056448, ‖E‖ < 0.00113342 and < 0.00116954, join minimum > 0.0052297). From a clean state see F5.

I read all programs in `arb/` and `verify/` line by line against the formulas of the text (Taylor models, treatment of the parameter S, capped quotients at axes and horizon, Gram–Schmidt, curvature bound (5.5), slot phases, LDLᵀ test, box-skipping conditions, Gaussian masses, cutoff constants, corner and concavity argument, joining). **I found no error in them.**

## 6. What I did to try to break it

All tests use my own code, with the metric typed from hep-th/0612005 unless stated otherwise. No claimed inequality was violated.

| Claim | My test | Result (claimed constant) |
|---|---|---|
| (H_N) at N = 4096 | spectral discretisation (Hermite functions) of N⁻¹W_s near the contact | lowest eigenvalue −0.00899 at σ = 0.54, +0.01179 at σ = 0.57, zero at σ ≈ 0.553; second eigenvalue ≈ 0.16; j = 2: 0.386, j = 3: 0.770; covectors 0.351, 0.736. Exactly one soft mode, as claimed |
| (C1) | 24000 points outside D, clustered at the well, axes, horizon, corners, infinity; t up to t_* | largest loss 0.331 (½) |
| (C2), (C3) | 3781 points of D×I | H_1 ∈ [0.8292, 1.1743]; H_2 ∈ [0.9683, 1.0039]; min N(P−V_α) = 0.3716 (0.3700); λ_min = −0.3259 (−0.3285) and −0.0551 (−0.0570) |
| (C5) | same points | J_1 ∈ [0.7032, 1.4581], J_2 ∈ [0.04571, 8.8647], ‖C_1‖ ≤ 1.89 (2.33), ‖C_2‖ ≤ 3.62 (4.83), K_0 ≤ 0.404 (0.422), e ≤ 0.925 (0.975) |
| (C4), (C6), (C7) | direct quadrature | ε = 0.01805; min T = 0.0061 (> 0.0051); ‖E‖ = 0.000451 and 0.000437 (< 0.00125); ℓ_N(u) = 0.99998 |
| (A1) and (5.9) | tested as quadratic forms on 540- and 245-dimensional trial spaces at the contact, ℓ = 4096 and 8192 | smallest value of [left − right]/(ℓ\|v\|₊²) = 0.061 (tensors), 0.046 (covectors) for (A1); of (left − right)/‖𝖬f‖² = 0.080 for (5.9); all positive |
| `exterior.py` | 360 random points against my P, r, K_0, \|Riem\| | agreement to 1.5·10⁻⁴ relative (box width); curvature bound never violated |
| (S5), Result A | minimum of P over the rectangle for 400 values of t in (0,1), using separability | positive up to t = 0.94585054, not positive from 0.94585055 on |
| Lemma 1.7a, §3.5 | contact data to 25 digits; spectra of M_0 | ω = (1.16491879, 3.24601235), a = 2.43860943, γ_* = 5.34350660, ∂_tP = −9.66683808, σ_* = 0.55276674 |
| Part 2, identities | finite differences on the CHT family (own typing of 1108.1849); sigma-model identities | family Ricci-flat; κ, Ω's, κ_E as quoted; balanced limit = PS; (2.7), (2.8) hold; determinant (2.9) reproduced |
| Part 2, Lemma 2.4 | it implies, with (2.9), that the derivatives of (two rod lengths, χ_φ, χ_ψ on x = −1) along the CHT family are independent for *every* balanced ring; I computed this other determinant by quadrature | never zero on 60 balanced rings (11 on the seed curve, t = 0.05 … 0.99, and 49 others); no sign change |
| Part 4 | SymPy | see Section 2, row 6 |

Places where I expected an error and found none: index 0 on the whole space of infinitely many characters (row 4); constant μ although 𝒜_ij depends on the direction (row 14); time-dependent Killing fields in Lemma 4.6; the use of (H_N)1 without Ĵ-symmetry in Theorem 4.7 (row 13); smoothness of 𝖶 across 𝓗; the corners of the orbit space in Lemma 2.4 and the codimension-4 cutoff; the flux through the horizon in (5.1); concavity in a, and hence only two values of a, in (C6); the t-range of (C1) when t_* is identified.

## 7. Not checked, or not checkable for me

* Novelty beyond the stored search results and the local sources (no network access).
* Correctness of FLINT/Arb and python-flint themselves.
* The exact-algebra certificates of Result A in the prior package were not re-run (statement compared, conclusion tested numerically).
* The two numbers for acceptance tolerance 0.97 in §5.2 (4.148·10⁻⁵, 0.96976), which are not used in the proof.
* Statements of the document about the earlier reviews: not checked in the report itself, because I was asked not to open these files before finishing it. See Section 8.
* N_0 and s_2 are not effective, as the document says, so nothing can be tested numerically about the size of the nonlinear family.

## 8. Addendum, written after the report was finished

When the report was complete I read the four round-1 reviews, only to test what the document says about them. The verdict and the findings F1–F12 are my own and are unchanged. In a last check of my own text I made two statements more exact: F5(b), also where the verdict mentions it (these scripts do contain other assertions), and the numbers of the scan in F1 (the document's curve and the two-parameter family are now separated). The version before this step is `/workspace/scratch/review_full_A/before_addendum/report_final_before_reading_other_reviews.md`.

* *The document describes these reviews correctly* in §2.6 Remark 3, in §5.8 "Tests by the reviewer" and in Section F ("used their own code"). All four ended "passed after minor fixes".
* *All their findings are answered in the present text:* B4 M1–M3, C1–C11; j = 0 m1–m3, c1–c7; Parts 3–4 F1–F8; Part 5 1–6. I compared each one. Only a later remark of the Part 5 reviewer is still open: `_dec` in `arb/arbring.py` works with the 28 digits that are the default of Python's `decimal`, so its safety margin of 10⁻³⁰ has no effect (reproduced: `up(0.5+1e-33)` gives 0.500000000). This concerns printed strings only, no comparison. *Repair:* compute inside `decimal.localcontext()` with `prec = 60`.
* **F13 (cosmetic, new).** Section B and `status_line.md` credit round 1 with more than it saw. (a) front.md:45 names "review round 1 of Parts 3–4" as the check of global hyperbolicity (Prop. 4.4, item 3). This text was written after that review, which had proposed it. The same holds for Lemma 4.2, for the present proof of Lemma 3.4, for (4.1) and for the last sentences of Lemma 2.2. (b) The status line says "Every part … has passed a review … (round 1)", but Part 6 and the front matter had none. *Repair:* name the present review for these items, and write "Parts 0–5".
* *Agreement of independent computations.* The zero of d_N at N = 4096 lies at N(t_*−t) ≈ 0.553 in my calculation, in that of the B4 reviewer (0.5530), and between 0.54 and 0.555 in that of the Part 5 reviewer (d_N = −0.069, +0.010). These are three separate codes.
