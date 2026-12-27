# PC-1668 · A vacuum counterexample: an exact Kerr horizon collar with a lighter Kerr end of the same angular momentum

**Revision 1 (2026-12-27).** The cited analytic theorem below (§I.4, the finite-dimensional-error clause of Corvino–Schoen used at the Kerr reference) is no longer needed. Appendix A of [`v2/solution/solution.md`](v2/solution/solution.md) proves the projected gluing on the shell 1801/1000 ≤ r ≤ 22, which meets the ergoregion (its Proposition 4.2), without quoting any gluing theorem; its Section 4 cross-checks the step against Chruściel–Delay. Theorem A and the Corollary are unchanged. See [`v2/README.md`](v2/README.md). This note is the only change to this file; Part II is unchanged byte for byte.

**Claim type: negative result.** The claim is Theorem A and its Corollary (§I.2). They answer the main question of PC-1668, as repaired in Physics Commons #6270, negatively. The second question (exterior assumptions) gets only a negative partial answer (§I.7).

**Status: proved, with one cited analytic theorem and one computer-assisted step.**
- The cited theorem is the finite-dimensional-error form of the Corvino–Schoen local deformation theorem, applied at a Kerr reference (§I.4). Corvino–Schoen write this case out near Minkowski data. Its use at Kerr is a standard extension, not a literal citation.
- The computer step is exact rational arithmetic for three ring values, with rational interval bounds on small tubes (§I.6).
- The proof is AI-generated and was checked only by AI agents (§I.10). It has not been refereed, and no human has read it.

Part I was written for this submission. Part II copies, verbatim, the parts of the run's write-up on which the claim depends, tagged with source lines ("Lnn" = line nn).

## I.1 The question

For asymptotically flat data satisfying the dominant energy condition, with a designated end and a connected outermost future MOTS S that minimizes area among its enclosures toward that end, the problem's candidate inequality is m² ≥ A/(16π) + q²/2 + π(q⁴+4J²)/A on the branch A ≥ 4π√(q⁴+4J²). After the challenge #6270 was upheld, the live statement asks for a quasi-local angular momentum J of S, computed only from the fields induced on S, continuous in a stated C^k topology, and equal to the full Kerr–Newman angular momentum on Kerr–Newman horizon cross-sections. Theorem A shows that **no such J makes the inequality hold**. This holds even without continuity, even if J may use any jet of the fields at S, and already in vacuum, with an exact Kerr end of the same signed angular momentum as the horizon.

## I.2 Claimed result

The statement is the review's. r is the Boyer–Lindquist radius.

**Theorem A (vacuum; proved).** Let (M_K, g_K, K_K) be the complete two-ended t_BL = 0 slice of Kerr with M = 1, a = 3/5. Let S be its bifurcation sphere (a cross-section of the Kerr event horizon in the maximal extension), with r_+ = 9/5, area A = 72π/5, and ADM and Komar spin of magnitude 3/5. There is ε₀ > 0 (not quantified) such that, for every ε ∈ (0, ε₀), there are smooth, complete, asymptotically flat vacuum initial data (M, g, K), with E = B = 0, such that:
1. (g, K) coincides with (g_K, K_K) on {r < r₁} and on the other Kerr end, for a fixed r₁ > r_+. So every field induced on S, and every jet of the data at S, is that of the Kerr bifurcation sphere.
2. Outside a compact set of the designated end, (g, K) is the Boyer–Lindquist t = 0 slice of the Kerr solution of mass 1 − ε and the same signed angular momentum. Hence E = 1 − ε, P = 0 and m = 1 − ε.
3. With respect to the designated end, S is a connected outermost (future) MOTS, with θ₊ = θ₋ = 0, and it strictly minimizes area among all enclosures, including finite-perimeter ones.
4. The data may be taken with no axial (U(1)) symmetry (L120).
5. On the gluing shell the data converge to the Kerr slice in every fixed C^k, as O_k(√ε), when ε → 0. The end converges in the usual weighted sense.

**Corollary (proved).** Let J be any function of the fields induced on S, or of their jets, that equals |J_KN| on Kerr horizon cross-sections. Then J(S) = 3/5. The branch condition holds strictly: A/(4π) − 2|J| = 18/5 − 6/5 = 12/5. The right side of the candidate inequality is 9/10 + 1/10 = 1, while m² = (1 − ε)² < 1. Continuity of J is not used. By item 5, no exterior hypothesis that is open at the Kerr slice, relative to vacuum data with this collar and the same signed end spin, restores the inequality (§I.7).

`verify/prep/kerr_numbers.py` prints 9/5, 72π/5, 3/5, 12/5, 9/10, 1/10 and 1.

## I.3 Proof map and status

The chain is solution.md L24–L122 and L126 (§II.1), with axial-constraint-inverse.md L1–L39 (§II.2). The table is the review's; §I.10 says what the review checked at each step.

| # | Step | Where | Status |
|---|---|---|---|
| 1 | Constraint densities H, M_j; pairings 𝒫 with the Killing data (N, 2βη), (0, η) | L30–L40 | proved, routine |
| 2 | The adjoint kernel on the shell is 2-dimensional | L41 | proved |
| 3 | Projected local solve | L43 | cited theorem, standard extension (§I.4) |
| 4 | The two uncut pairings detect the residual (Gram determinant) | L45–L50 | proved, elementary |
| 5 | Exact compact directions and **formula (1)** | L52–L71; §II.2, L12–L39 | proved but compressed; completed by R1–R6 (§I.5) |
| 6 | Ring values; e₁ + e₂ < 0 < e₂ + e₃ | L73–L90 | computer-assisted: exact rationals, rigorous enclosure (§I.6) |
| 7 | Taylor expansion (2) and the degree argument | L96–L102, L106, L112–L116 | proved, routine |
| 8 | b₀ = (−1, 0) from the linear Green identity for the Kerr family | L106, L112 | routine |
| 9 | H > 0, tr_{S_r}K = 0 on Boyer–Lindquist spheres; outermost; strict area minimization | L118 | proved, routine |
| 10 | J(S) = 3/5; right side 1 | L122 | exact |
| 11 | No open exterior condition suffices | L126 | proved (from item 5) |

The weakest steps are 3 and 5. Neither is a gap, but the run writes both very tersely; §I.4 and §I.5 spell them out. The run's gluing lemma (L28) allows arbitrary nearby vacuum inputs and uses three waves, and (2) is proved in that generality. Theorem A uses only the two-wave case (L112–L116), with the first two rings. The general lemma is not separately claimed.

## I.4 The analytic input: Corvino–Schoen, precisely

- **Version.** J. Corvino, R. M. Schoen, *On the asymptotics for the vacuum Einstein constraint equations*, arXiv:gr-qc/0301071. The input is the last sentence of Theorem 2 (§4): "If the adjoint of the linearization has nontrivial kernel, then the analogous theorem holds for solving Φ(g,π) = (v,W) up to a finite-dimensional error". The proof is in §4.1 (basic estimate on the L²(dμ_g)-complement of the kernel), §4.2 (variational solution) and §4.3 (Picard iteration with the fixed linearization; smoothness with an exponential weight for C_c^∞ errors).
- **Hypotheses.** They hold, and the run checks them (L43):
  - Ω is a closed Boyer–Lindquist annulus D ⋐ {r > r_+} containing the three tubes;
  - the reference (Kerr) is smooth;
  - the error is supported in a fixed compact subset of Ω and is O(σ) in the weighted C^{k,α} × C^{k+1,α} norm, with n fixed before σ → 0;
  - the data are C^{k+4,α}-close to the reference.
- **Kernel.** On the shell it is span{(N, 2βη), (0, η)}, the stationary and axial Killing data (step 2).
- **The one non-literal point.** Corvino–Schoen carry out the cokernel case in detail only near Minkowski data (§4.1: "For data (g,π) with[in] ε of the Minkowski data, the estimate follows by perturbation"). For general reference data they state the analogous result and sketch the basic estimate (with a lower-order term removed by a Rellich argument) in the Remark at the end of §4.3. The run applies this at the Kerr reference with the 2-dimensional kernel above, keeping the complement fixed at the reference for nearby data (L43). This is a standard and correct extension, not a literal citation. A reader who wants a literal citation should read Theorem A as conditional on the cokernel clause of Corvino–Schoen Theorem 2 at a smooth non-flat reference, with continuous dependence on the data. Chruściel–Delay (arXiv:gr-qc/0301073) generalize the Corvino–Schoen analysis; only their abstract was opened, and no theorem of theirs is used.
- **Continuity in the base data.** The degree arguments (L102, L106, L116) need it. Corvino–Schoen state continuity in (v, W). They use continuity in the glued data in §5 ("a continuous map I from an open set O ⊂ R¹⁰"), and it follows from the parameter-uniform contraction of §4.3, as in their §5.
- **Detection.** The residual left in ζK is detected by 𝒫, because the 2×2 Gram matrix ⟨k_a, ζk_b⟩ is positive definite (L45–L50).

## I.5 Formula (1): the routine steps R1–R6

The run proves (1) in compressed form at L52–L71 and in §II.2 ((CO1)–(CO4)). The prolonged 24-row adjoint system is uniformly invertible for large n: in the frozen limit, trace reversal recovers the six lapse jets and (CO3) the 18 shift jets. Integrating the left inverse of L_n* by parts gives an exact right inverse of L_n. The alternative of L62 (WKB to O(n^{−L}), then the linear inverse on a subannulus) is also correct. The run's finite-frequency certificates are not needed, since n is taken large.

**The following steps were written out and checked by the review agent.** They make explicit what the run compresses at L58 ("Both are transverse and trace-free") and L71 ("Undifferentiated metric variations cost 1/n …", "Integrate terms h∇²h by parts once …"), and add no new mathematics. R1 and R2 are checked symbolically by `verify/review/q1_symbolic.py` (`q1`), for a general background diag(A₁, A₂, X²)(r, z) with P_* having only rφ and zφ components and tr P_* = 0.
- **R1 (exact Gauss identity).** For g = diag(e^u A₁, e^{−u} A₂, X²) with u = e b cos(nφ)/n, the determinant is φ-independent. So tr k = 0 and R_g = R_γ − 2X^{−1}Δ_γX − (∂_φu)²/(2X²) *exactly*; `q1` (a) returns 0.
- **R2 (which second-order terms are O(1)).** Only (∂_φu)², |v|² and v:∂_φh survive. g·P vanishes to first order (g_*·v = 0, h·P_* = 0 and P_*·v = 0 by index structure), and ∂_i(v^{ik}h_{kφ}) = 0 because h_{kφ} = 0. Result: H₂ = −√g b² sin²(nφ)/X² + O(n^{−2}) and M_{φ,2} = −s√g b² sin²(nφ)/(2X) exactly. `q1` (c) prints the n⁰ part of H₂ as −S²√(A₁A₂)(s²+1)b²/(2X), which is the same because s² = 1. The first-order residual of the raw wave is O(1/n) in the scalar row and O(1) only in the meridional momentum rows, as (CO4) requires.
- **R3.** The second derivative of the path is compactly supported, so 𝒫 annihilates DΦ_* of it (Green identity with Killing data). Hence q(V) = −𝒫(Φ₂ along the path), as L71 says.
- **R4.** b is φ-independent, so ∫₀^{2π} sin²(nφ) dφ = π exactly, and q(V_raw) = (1/16π)∫(N/X + sβ, s) b² sin²(nφ) X^{−1} dV + O(n^{−2}) = ∫(N/X + sβ, s) dμ_b + O(n^{−2}), with dμ_b = b² dV/(32πX). The energy entry comes from −(1/16π)∫(N H₂ + 2βM_{φ,2}), the spin entry from −(1/8π)∫M_{φ,2}. For V_raw the run's O(1/n) is conservative; for the corrected V_n, R6 gives O(1/n).
- **R5.** V_n = V_raw − Re CO4(L_n V_raw). The correction has metric part O(n^{−2}) (so its ∂_φ is O(n^{−1})) and momentum part O(n^{−1}), and is supported in the tube.
- **R6.** After one integration by parts of h∇²h, and of the divergence term in M against β, q is a bounded quadratic form on compactly supported H¹ × L² variations. With ‖V_raw‖ = O(1) and ‖V_n − V_raw‖ = O(1/n), q(V_n) = q(V_raw) + O(1/n). That is (1).

*Physical check (the review's).* (1) is the geometric-optics charge of an azimuthally moving null packet, E = N|L|/X − βL. In the run's spin convention the s = +1 ergoregion packet counter-rotates relative to the hole (p = −Ma < 0), consistent with its negative Killing energy.

## I.6 The computer-assisted step

This is the only computer step of the proof.
- **The run's program** `verify/solution/check_charge_cone.py` (unchanged). The ring values N/X + sβ at z = 0 (formulas at L75) are exact rationals: −2475/16861 at r = 496/275 (s = +1), 2280/48413 at r = 485/24 (s = −1) and 650/14919 at r = 567/26 (s = +1). On the tubes |r − r_i| ≤ 10⁻⁴, |z| ≤ 10⁻², exact Fractions with integer-square-root brackets and monotone component bounds put the first value below −1/8 and the other two in (1/32, 1/16) (L85). This gives e₁ + e₂ < 0 < e₂ + e₃. Its quadrature means and linear-programming test are floating-point illustrations. Its output lines 5–8 concern the run's charged extension, which is not claimed.
- **The review's re-check** `verify/review/q2_rings.py` (unchanged). It recomputes the three values exactly and checks the formulas for β and N² against the Kerr metric. Outward-rounded mpmath interval arithmetic on a 40 × 40 subdivision of each tube gives sup e₁ + sup e₂ < −0.0993 and inf e₂ + inf e₃ > 0.0906.
- The exact point values plus continuity would also suffice: the strict inequalities "also follow by shrinking the tubes" (L85).

## I.7 The second question: a negative partial answer only

The problem also asks for the exterior assumptions on charge and on angular momentum flux or falloff that a sharp formulation needs. The answer here is **only negative and only partial**:
- exact Kerr falloff, vacuum (no matter, no flux), and equal signed horizon and ADM spins do not suffice (Theorem A);
- no exterior condition that is open at the Kerr slice in a C^k-type topology suffices, relative to vacuum data with this horizon collar and the same signed asymptotic spin (L126).

No positive sufficient condition is claimed.

## I.8 What is not claimed

None of the following run results is part of this submission:
- the run's headline "maximal" vacuum example at a fixed end mass, and "every m > R/2";
- the conserved prescribed-circle currents and strictly future cuts;
- maximality, and the charged extensions;
- all affirmative "sufficient conditions", including those conditional on entry 260;
- the remnant-flux results, and the differential-rotation, Möbius, four-band and three-current results;
- the extension to every rotating subextremal Kerr slice (L92–L94);
- the general three-wave gluing lemma as a separate result;
- the explicit example with ordinary DEC matter (explicit-matter-example.md). It is a robustness add-on, and Xu's Remark 1.4 already names its mechanism, exterior matter carrying angular momentum.

The run's winding numbers, Galerkin energies and other numerical tests are not part of the proof.

## I.9 Prior and related work

- **Problem sources.** Szabados (Living Reviews in Relativity, §13.2.1) poses the question. Entry 260 of the OpenAI math repository is the progress source, with its preprints on the Kerr–Newman Penrose inequality for axisymmetric electrovacuum exteriors and on electromagnetic tails. **Xu (arXiv:2512.06918)** concerns axisymmetric data with a vacuum exterior. Its Remark 1.4: "The theorem requires axisymmetry and exterior vacuum … The cases of multiple horizons, dynamical horizons, and non-axisymmetric data remain open." Theorem A settles the non-axisymmetric case negatively for every horizon-local J: axisymmetry cannot be dropped, even in vacuum with an exact Kerr end of the same spin.
- **Hirsch–Huang (arXiv:2510.10306).** Theorem 5.4: if the lapse–shift pair of a KID is spacelike (f < |X|_g) on an open set where J = 0, then adding DEC matter of negative Killing energy there (uf + g(W, X) < 0) lowers E² − |P|² to first order and keeps the Bartnik data (g^⊺, H, k(ν)^⊺, tr_{g^⊺} k) on ∂M. The remark after Theorem 7 applies this to Kerr with boundary on the event horizon. It is not a theorem about Penrose inequalities, and it differs from Theorem A as follows:
  - (a) DEC matter, not vacuum;
  - (b) the deformation is global (Proposition 5.3, local surjectivity on all of M), so there is no Kerr collar and no Kerr end;
  - (c) only the Bartnik data are kept, so K^{TF}_{AB}, K(ν,ν) and the trace-free second fundamental form of S may change;
  - (d) the ADM angular momentum is not controlled;
  - (e) the outermost property and the area minimization of ∂M are not addressed.

  By (c), a continuous horizon-local J may change by an amount that tends to zero but is not O(t), and so absorb the first-order mass drop. So Hirsch–Huang do not settle the #6270 question, even with DEC matter. Theorem A is new as a statement, and its proof uses different tools (vacuum waves and Corvino–Schoen gluing, not DEC matter and local surjectivity). **The negative-energy ergoregion mechanism is anticipated** by Hirsch–Huang and, for compact linearized vacuum perturbations, by the remark of Green et al. in their §1 (below). It is also the mechanism of the classical Penrose process; no result about the Penrose process is used or cited here.
- **Czimek–Rodnianski (arXiv:2210.09663), Theorem 1.1.** Gluing far out to Kerr reaches any angular momentum, but only with a positive energy increment (E^Kerr_ADM − E_ADM > 0). This is the contrast. It explains why the shell here reaches into the ergoregion, where the inner wave has negative Killing energy. The idea of removing linear gluing obstructions through the quadratic terms of high-frequency perturbations is theirs (abstract and §1.3, in the null setting); the construction here uses it on a spacelike Kerr shell that meets the ergoregion, where one wave has negative Killing energy.
- **Huang–Schoen–Wang (arXiv:1008.4996)** show that any asymptotically flat vacuum data can be perturbed, by a linear-level change in a shell near infinity followed by a small correction that imposes the constraints, to vacuum data with the same energy and linear momentum but any prescribed angular momentum and center of mass, in contrast to the axisymmetric case. So without symmetry the ADM spin is not tied to the interior. Theorem A instead keeps the ADM spin equal to the horizon spin and lowers the mass.
- **Chruściel–Delay (arXiv:gr-qc/0301073), abstract.** They prove existence of initial data for many black holes that are exactly Kerr (or Schwarzschild) near infinity and near each component of the apparent horizon. The technique is known. What is new here is the *lighter end of the same spin*.
- **Green–Hollands–Ishibashi–Wald (arXiv:1512.02644)** prove their instability theorem for *asymptotically anti-de Sitter* black holes. Their compactly supported perturbation of negative canonical energy is built locally, from high-frequency WKB data near a point where the horizon Killing field is spacelike, corrected by the Corvino–Schoen technique. The run's use of this construction at L62 is accurate. In their introduction (§1) they also note that the statement would hold for a black hole in an asymptotically flat spacetime, and that "by the same construction, we could obtain another perturbation γ_ab with E_T(γ) < 0 whenever T^a is spacelike", where T^a is the stationary Killing field. In an asymptotically flat ergoregion this gives a compactly supported linearized vacuum perturbation of negative stationary canonical energy, the counterpart of the inner wave used here. The run's literature paragraph (solution.md L257, not included) paraphrases this remark; its "explicitly obtain" overstates a remark made "by the same construction". Green et al. do not glue, keep a Kerr collar, or control the mass or spin of an end.
- **Physics Commons.**
  - PC-1668 has no solution submission. There are two challenges: #5565 (citation metadata; no change to the problem) and #6270 (the locality of J; upheld and implemented).
  - #2880 (PC-12660, accepted) disproves A ≥ 8πJ_K for Korzyński's J without axial symmetry. It is a related negative result, but a local area–spin statement without asymptotically flat data or mass, so it does not overlap with this one.
  - #7018 (accepted) and #8642 (open) concern PC-12661, mass bounds for data with a U(1) action. They do not conflict with Theorem A.
- **After the task's cutoff (2026-11-30).** No counterexample of this kind was found by the run's arXiv searches on 2026-12-24, or by the review's arXiv API queries and two further ones (sorted by last update) on 2026-12-26. Priority beyond the inspected records is undetermined.

## I.10 How this was checked

- **The solver** (GPT-6.2 Astra) ran its own checks. Its "independent" checks are second implementations by the same agent.
- **The review agent** (Claude Opus 5.5) did the following, and found no error in the chain of Theorem A:
  - re-derived the leading quadratic densities behind (1) in general (`q1_symbolic.py`, which also shows that their correction for the raw wave is O(n⁻²));
  - checked R1–R6 and (CO2)–(CO4) by hand;
  - checked the adjoint condition L_Y g = −2NK and its factor 2 (as in Corvino–Schoen Lemma 2.3) and the signs (in the run's convention the Kerr spin is p = −Ma);
  - checked the kernel argument: Re and Im of 48M²/(r+iaz)⁶ (Abdelqader–Lake, Eq. (A.2)) are holomorphic in r + iaz, with (r, z) Jacobian a·\|I′\|² ≠ 0, and the block determinant is −g_φφ²∂_rβ ≠ 0;
  - checked the Corvino–Schoen version and hypotheses (§I.4), the Gram determinant, the Taylor orders O(σ), O(σ^{3/2}) and the 2×2 solve x₁ = x₂ = −1/(e₁+e₂) > 0 (det Q = −(e₁+e₂) ≠ 0), and the sign of b₀;
  - re-derived H = √(Δ/Σ)∂_rD_K/(2D_K) and checked the comparison at the point of maximal r and the calibration by div ν = H > 0;
  - recomputed and rigorously enclosed the ring values (`q2_rings.py`).
- **The preparing agent** (Claude Opus 5.5) did the following:
  - assembled this document (Part II is built by a script and checked to be verbatim);
  - checked the cited statements of Corvino–Schoen, Hirsch–Huang, Czimek–Rodnianski, Xu, Abdelqader–Lake and Green et al. in the copies the run downloaded, and the abstract of Chruściel–Delay;
  - ran `bash verify/run.sh` from empty copies with identical outputs: Python 3.12 and 3.10 with the pinned packages, and Python 3.12 with current numpy and scipy (`check_output.txt`; 38 of 38 tests pass).
- **Not done.**
  - No human has read the proof.
  - Nobody re-derived the Corvino–Schoen estimates at the Kerr reference in full detail.
  - ε₀ is not quantified.

---

# Part II. The proof: verbatim excerpts of the run's write-up

*This part copies, verbatim, the parts of the run's write-up on which Theorem A depends (Part I, §I.3):*

- *II.1: the section "A fixed-shell proof" of the run's main document `solution.md` (its lines 24–126), without the paragraphs that serve other results;*
- *II.2: lines 1–39 of the run's note `axial-constraint-inverse.md`, the exact compact correction behind formula (1).*

*Equation numbers are the run's own: (1) and (2) in II.1, and (CO1)–(CO4) in II.2. "Lnn" in Part I means line nn of the source file.*

*Editorial changes are only these:*

- *Omitted line ranges are marked "Omitted from this document".*
- *Inside a kept line, an omitted sentence or link is replaced by a marker "Omitted: …" or "Link …" in square brackets. Links to files of the run that are not in this package are removed in this way. The one link to a script that is included now points to its copy in `verify/`.*
- *One note, "Note added for this submission", follows line 43.*
- *A line in square brackets before each excerpt gives its source file and lines.*

*Where the run says "independent", it means a second implementation by the same agent. Links to arXiv are the run's own; the papers were opened by the run. The rest of the run's write-up (about 85 documents) is not part of this submission. It is available on request.*

## II.1 The fixed-shell proof

*[Omitted from this document: solution.md lines 1–23: the title and the summary of the run's results, which lead with results that are not claimed here (Part I, §I.8).]*

*[solution.md, lines 24–91]*

## A fixed-shell proof

For the negative answer alone it suffices to take the end mass $1-\epsilon$ with $\epsilon>0$ arbitrarily small. The squared deficit is then $-2\epsilon+\epsilon^2$. An inner gravitational wave with negative stationary energy and a second wave farther out can carry opposite angular momenta at a negative combined energy. The local vacuum constraint equations leave two scalar errors, paired with stationary time and axial rotation. Varying the two wave amplitudes cancels both errors exactly and leaves the horizon collar untouched. A third wave in the lemma below allows arbitrary nearby vacuum inputs on either side of the shell.

**Gluing lemma.** On the $t_{\rm BL}=0$ slice of Kerr with $M=1,\ a=3/5$, there is a fixed bounded spherical annulus $D\Subset\{r>r_+\}$ with the following property. Give two smooth vacuum data sets $U_{\rm in},U_{\rm out}$ on a neighborhood of $\bar D$, each sufficiently close to the reference $U_*$ there. They can be joined in $\bar D$ with exact smooth vacuum data, keeping the specified respective data on the inner and outer sides. For any prescribed finite $C^k$ norm with $k\ge2$, the join differs from $U_*$ by $O_k(\sqrt{\sigma})$ on $\bar D$, where $\sigma$ is the sum of the input differences in a sufficiently high fixed Hölder norm. The two inputs need have no symmetry. This lemma uses the unrestricted vacuum constraints.

**The two equations left by local gluing.** Write $P^{ij}=\sqrt{g}\,(K^{ij}-(\operatorname{tr}K)g^{ij})$, a contravariant tensor density. The Hamiltonian and covector momentum constraint densities are
$$
 {\cal H}=\sqrt g\,R_g+
   \frac{(g_{ij}P^{ij})^2/2-P^{ij}P^{kl}g_{ik}g_{jl}}{\sqrt g},
 \qquad {\cal M}_j=\partial_i(P^{ik}g_{kj})-\tfrac12P^{ik}\partial_jg_{ik}.
$$
Use $K=\tfrac12{\cal L}_{n}g$ with $n$ the future normal. Decompose the stationary time as $Nn+\beta\eta$, $\eta=\partial_\phi$. For a residual $F=(H,M_j)$ define its two signed pairings by
$$
 \mathscr P(F)=\left(\frac1{16\pi}\int_D(NH+2\beta M_\phi)\,d^3x,\
             \frac1{8\pi}\int_D M_\phi\,d^3x\right).
$$
They vanish on the linearized constraint of every compact variation at $U_*$. The stationary and axial Killing data give the two multipliers. They span the whole adjoint kernel on a Kerr shell. Indeed the real and imaginary Weyl invariants in $48M^2/(r+iaz)^6$ have independent gradients in $(r,z)$ for $a\ne0$ off the axis. A spacetime Killing field must therefore have zero $r,z$ components. The mixed Killing equations give $\partial_r V^A=\partial_z V^A=0$ for $A=t,\phi$ by invertibility of the stationary-axial block. Varying $r$ in the $\phi\phi$ equation gives $\partial_\phi V^A=0$ since $\partial_r(g_{t\phi}/g_{\phi\phi})=\partial_r\beta\ne0$. The $t\phi$ and $tt$ equations then give $\partial_tV^A=0$ by the same block invertibility. Smoothness extends the conclusion to the axis. [Weyl invariant, Eq. (A.2)](https://arxiv.org/abs/1412.8757) · *[Link omitted: "Kernel and Green identity" (full-construction.md, App. D).]* · [Kerr metric](https://arxiv.org/abs/0706.0622)

The analytic input is the finite-dimensional-error statement immediately following Theorem 2 of Corvino–Schoen. On a fixed smooth shell it corrects a small compactly supported constraint error, with a correction supported in the closure of the shell, up to the cut-off adjoint kernel. The correction is continuous in the input, of size bounded by a constant times the error in the weighted source norm, and smooth across the edges for smooth data with an exponential boundary weight. Use a fixed complement at $U_*$. The complementary inverse stays bounded for nearby coefficients by the operator perturbation estimate in the proof. All input residuals used below are supported in a fixed compact subset of the open shell, so a sufficiently high ordinary Hölder norm controls that source norm. In the variables of the published theorem one can apply its solver directly and then convert the residual to densities. The two uncut pairings $\mathscr P$ detect the entire resulting residual. At $U_*$ their matrix on the cutoff space is an invertible Gram matrix up to fixed changes of basis, and invertibility persists under the density conversion for nearby $g$. [Corvino–Schoen, Theorem 2 and §§4.1–4.3](https://arxiv.org/abs/gr-qc/0301071)

*[Note added for this submission: the precise version of this input and its use at the Kerr reference are in Part I, §I.4.]*

The detection of the residual also follows from a positive determinant for every trial metric. Use the undensitized scalar and contravariant momentum rows, absorb fixed normalization factors in the basis, and for the stationary and axial multipliers take $(N,2\beta\eta)$ and $(0,\eta)$. For a nonnegative cutoff $\chi$, write $d\mu=\chi\,dV_g$, $w=g(\eta,\eta)$ and $\langle\beta\rangle_w=\int\beta w\,d\mu/\int w\,d\mu$. Pairing the corresponding two cutoff sources after density conversion gives a Gram determinant
$$
 \left(\int w\,d\mu\right)\left[\int N^2\,d\mu+
                 4\int w(\beta-\langle\beta\rangle_w)^2\,d\mu\right]>0 .
$$
This uses the actual metric to lower the momentum source index. The fixed shell has positive reference lapse and contains off-axis points where the cutoff is positive. Thus disappearance of both uncut pairings detects the whole projected error even after a nonaxial metric change. *[Link omitted: "Independent density conversion and wrong-sign test" (a script).]*

**Compact linearized vacuum directions.** For such a direction $V$ define $q(V)=-\mathscr P(D^2({\cal H},{\cal M})_*[V,V])/2$. Its two entries are the order-two mass and spin required of the outer model. On a latitude tube away from the axis use $z=\cos\theta$ and $g_*=A_1dr^2+A_2dz^2+X^2d\phi^2$. Let $b(r,z)$ be a smooth bump, nonzero and supported strictly inside the tube. For $s=\pm1$, start with the metric path multiplying $A_1,A_2$ by $e^u,e^{-u}$, where $u=e\,b\cos(n\phi)/n$. Add $e v$ to $P_*$, where
$$
 v=-\frac{s\,b\sqrt{g_*}}{2X}\sin(n\phi)
       (A_1^{-1}\partial_r\otimes\partial_r-
        A_2^{-1}\partial_z\otimes\partial_z).
$$
Let $h$ be the metric derivative at $e=0$. The displayed fields have vanishing leading constraint symbols at $\xi=d\phi$. Both are transverse and trace-free. They can be made exact compact linearized directions with changes $O(n^{-1})$ in $C^1\times C^0$ as follows.

There is a direct, support-preserving correction. On Fourier mode $n$ the adjoint of $D(\mathcal H,2\mathcal M)$ has six metric rows $G$ and six momentum rows $D$. The 24 rows $(G/n^2,D/n,\partial_rD/n^2,\partial_zD/n^2)$ determine the meridional two-jet of the four lapse and shift components for all sufficiently large $n$. In the frozen limit the trace-reversed Hessian recovers every lapse jet. The symmetric gradient and its three derivatives recover every second shift derivative, with $\partial_\phi=in$ recovering the lower jets as well. Taking the first four rows of the inverse and integrating by parts gives an exact differential right inverse. Its corrections on these waves have size $O(n^{-1})$ in $C^1\times C^0$, so the charge limit below applies. *[Omitted: three sentences on a finite-frequency certificate and an inverse at every nonzero Fourier number; not needed, since n is taken large.]* *[Links: "Proof and continuum certificate": the proof is [§II.2](#ii2-the-right-inverse-behind-formula-1); the certificate is not included. "Exact low-mode ranks" (a script) omitted.]*

An alternative compact correction uses successive orders. For complex amplitudes $(n^{-1}h_0,v_0)e^{in\phi}$, the leading scalar row at order $n$ is a nonzero density factor times $|\xi|^2\operatorname{tr}h_0-h_0(\xi^\sharp,\xi^\sharp)$. The leading momentum row is $i g_{jk}\xi_i v_0^{ik}$. Both have smooth algebraic right inverses on the support. Use a transverse metric trace for the first and prescribe the longitudinal tensor row for the second. Once the leading rows vanish, eliminate the order-zero error with metric and momentum amplitudes of orders $n^{-2}$ and $n^{-1}$, respectively. The terms containing one metric derivative in the momentum row and the algebraic momentum terms in the scalar row enter one order lower. Repeating eliminates any fixed number of powers of $n^{-1}$, with smooth compact coefficients obtained by differentiating the original bumps. Thus after taking real parts the residual in any preassigned strong norm is $O(n^{-L})$ for any preassigned $L$, by a sufficiently long finite truncation. Remove it with the linear complementary inverse on a slightly larger fixed subannulus. Compatibility with every uncut adjoint field holds since the residual itself is a compact linearized constraint. This gives an exact compact direction there. Three disjoint subannuli give disjoint exact directions. This is the spatial high-frequency construction used in the negative-canonical-energy argument of Green et al. [Linearized constraints and compact correction, especially (36) and (44)–(46)](https://arxiv.org/abs/1512.02644)

For the exact direction so obtained the quadratic vector tends to
$$
 q(V_n)=\int_D (N/X+s\beta,\ s)\,d\mu_b+O(n^{-1}),\qquad
 d\mu_b=\frac{b^2}{32\pi X}\,dV_* .                                    \tag{1}
$$
To see the sign and normalization, foliate the tube by meridians $\phi=\mathrm{constant}$, with angular lapse $X$ and induced metric $\gamma$. Its determinant is independent of $\phi$. The spatial scalar curvature is
$R_\gamma-2X^{-1}\Delta_\gamma X-(\partial_\phi u)^2/(2X^2)$.
At order $e^2$, the last term and the quadratic kinetic term each give $-b^2\sin^2(n\phi)/(2X^2)$ per reference volume. The compact momentum pairing with $Y=y\eta$ is $-\int P:{\cal L}_Y g/2$ after removing the boundary term. Its order-two coefficient is $-s\,y b^2\sin^2(n\phi)/(2X)$ per reference volume up to $O(n^{-1})$. Undifferentiated metric variations cost $1/n$, and all background coefficients are axial. The azimuthal mean of the sine square is $1/2$. A compact second derivative of the trial path contributes zero to the uncut linear pairings. Finally, the integrated Hessians are bounded bilinear forms in $H^1\times L^2$ on compact variations. Integrate terms $h\nabla^2h$ by parts once in the scalar pairing. The compact linear corrections consequently preserve (1). *[Link omitted: "Independent curvature and momentum computations" (a script); see Part I, §I.5.]*

**Three directions enclose the origin.** Normalize each bump to have $\int d\mu_b=1$. In Kerr put $\Delta=r^2-2r+a^2,\ \Sigma=r^2+a^2z^2,\ D_K=(r^2+a^2)^2-a^2\Delta(1-z^2)$. Then
$$
 N/X=\frac{\Sigma\sqrt\Delta}{D_K\sqrt{1-z^2}},\qquad \beta=-\frac{2ar}{D_K}.
$$
Take three equatorial rings. The entries in the last column are exact.

| $r$ | $s$ | $N/X+s\beta$ |
|---:|---:|---:|
| $496/275$ | $+1$ | $-2475/16861$ |
| $485/24$ | $-1$ | $2280/48413$ |
| $567/26$ | $+1$ | $650/14919$ |

In each tube $|r-r_i|\le10^{-4},\ |z|\le10^{-2}$, the first cost is $<-1/8$ and each of the other two is in $(1/32,1/16)$. These strict inequalities also follow by shrinking the tubes about the displayed rings. They are certified for the stated widths by interval arithmetic with rational square-root brackets. Choose $D$ to contain their disjoint radial subannuli with its closure outside the horizon. Fix $n$ large in (1). Rescale each direction by the inverse square root of its actual absolute spin coefficient. Their exact quadratic vectors now have the form
$$
 q_1=(e_1,1),\quad q_2=(e_2,-1),\quad q_3=(e_3,1),\qquad
 e_1+e_2<0<e_2+e_3 .
$$
Thus $q_1,q_2$ are independent and $\sum w_iq_i=0$ with the strictly positive weights $(e_2+e_3,e_3-e_1,-e_1-e_2)$. This positivity is needed because the energy of a fixed perturbation scales as its amplitude *squared*. *[Link: "Exact interval certificate and independent null-cone integration" is [verify/solution/check_charge_cone.py](verify/solution/check_charge_cone.py).]*

*[Omitted from this document: solution.md lines 92–95: the shell criterion for other shells and the outer radius of a Boyer–Lindquist shell. They concern other Kerr slices and are not needed for Theorem A.]*

*[solution.md, lines 96–103]*

**Solving with both inputs fixed.** Write $\Phi=({\cal H},{\cal M})$. Interpolate the two inputs in $(g,P)$ with a fixed smooth cutoff to obtain $I$. For $\sigma>0$ write $b_0=\mathscr P(D\Phi_*[I-U_*])/\sigma$, uniformly bounded in $\mathbb R^2$. To $I$ add $\sum_i\sqrt{\sigma x_i}\,V_i$ for controls $x_i$ in a fixed compact subset of $(0,\infty)$. Its residual in the strong source norm is $O(\sigma)$, since $D\Phi_* V_i=0$ and the frequencies are already fixed. The local projected solver gives a compact correction of size $O(\sigma)$. Its linear pairing is zero. By Taylor expansion the two uncut residuals of the corrected data, divided by $\sigma$, are
$$
 b_0-\sum_{i=1}^3 x_i q_i+O(\sqrt{\sigma}).                           \tag{2}
$$
All constants are uniform on the chosen control set. Cross Hessians between distinct directions vanish by disjoint supports. Cross terms involving $I-U_*$ or the correction are $O(\sigma^{3/2})$ before division. The same estimate bounds the third Taylor remainder.

Let $Q$ have columns $q_1,q_2$. Set $x=\lambda w+(y_1,y_2,0)$ with $\lambda>0$ fixed large enough for all controls to stay positive on the closed unit disks about $y=Q^{-1}b_0$ for every possible $b_0$. This is possible by uniform boundedness. On each disk boundary the leading residual $b_0-Qy$ has norm at least the smallest singular value of $Q$. For sufficiently small $\sigma$, (2) has the same nonzero Brouwer degree, so a zero in the disk. Both residuals therefore vanish exactly. At $\sigma=0$ use the reference data. The square-root norm bound and smooth matching follow from the estimates above. This proves the gluing lemma.

*[Omitted from this document: solution.md lines 104–105: a remark on imbalanced waves, with a separating functional.]*

*[solution.md, lines 106–107]*

**Degree for the lighter end.** Take an end mass decrease $\epsilon$ at fixed signed spin. At first order the interpolation has uncut pairings $\epsilon(-1,0)$. This follows by continuing the outer Kerr parameter derivative to infinity and applying the linear Green identity, where the two boundary terms are the ADM mass and angular momentum derivatives. Only the first two directions are needed. In their spin normalization set $c=-1/(e_1+e_2)>0$, so $cQ(1,1)^T=(-1,0)^T$. Use squared wave amplitudes $\epsilon c x_i$, with $(x_1,x_2)\in[1/2,3/2]^2$. After the full projected solve the residual, divided by $\epsilon$ and multiplied by $(cQ)^{-1}$, is $(1,1)-x+O(\sqrt\epsilon)$ uniformly. The affine map has max-norm at least $1/2$ on the entire boundary and degree $+1$. The straight homotopy preserves that degree for small $\epsilon$. If both physical waves instead have positive signed spin, the scaled axial residual is strictly negative throughout any such box bounded away from zero. Its degree at zero is then zero.

*[Omitted from this document: solution.md lines 108–111: finite-projection winding computations (numerical illustrations) and the optimality of the square-root bound.]*

*[solution.md, lines 112–123]*

**The two packets needed for the counterexample.** For an outer Kerr mass change $-\epsilon$ at fixed signed spin, take $\sigma=\epsilon$ in the normalization of (2). The linearized Kerr boundary pairings give $b_0=(-1,0)+O(\epsilon)$ by the Green identity. The first two columns alone solve the limiting equation, with
$$
        x_1=x_2=\frac{1}{-e_1-e_2}>0 .
$$
On a sufficiently small disk about this point both controls stay positive. The two-column matrix is invertible, so (2) has a zero there for every sufficiently small prescribed $\epsilon>0$. This establishes the negative answer directly with one inner and one outer packet. The third packet allows both signs of arbitrary charge changes in the stronger gluing lemma. *[Link omitted: "Boundary normalization" (nonlinear-charge-test.md).]*

**Application to the horizon.** Keep the inner Kerr data exactly and choose as outer input a rest-frame Kerr end of mass $1-\epsilon$ and the same signed spin $p$, $|p|=3/5$. Use its ordinary Boyer–Lindquist slice on the common shell. All models are smooth there for sufficiently small $\epsilon>0$. The lemma keeps both stationary regions fixed. At the bifurcation sphere $S$, $H=\operatorname{tr}_S K=0$. On every reference coordinate sphere with $r>r_+$, $\operatorname{tr}_{S_r}K=0$ and $H=\sqrt{\Delta/\Sigma}\,\partial_r D_K/(2D_K)>0$. These strict mean-curvature and outward-expansion margins persist on the compact gluing shell. They hold on the untouched inner collar and on the exact outer Kerr end. At an outermost contact with this foliation a compact weakly outer trapped surface would have expansion at least that of the tangent leaf, a contradiction. Integrating the divergence of the unit leaf normal from $S$ to any enclosure gives strictly larger area whenever the enclosed region has gained positive volume. The field is smooth up to $S$ in the coordinate $\sqrt{r-r_+}$. The same inequality for finite-perimeter enclosures follows by Gauss–Green. The unchanged inner Kerr bridge gives a complete second end if the initial manifold is taken without boundary. *[Link omitted: "Horizon and enclosure details" (full-construction.md, §4.3).]*

If one wants a direct witness excluding every axial symmetry of the data, make a compact, arbitrarily small spacelike change of slice in a farther exact Kerr annulus. Take a time graph $t_{\rm BL}=\eta_0 b(r)(1-z^2)\cos(2\phi)$ with smooth nonzero radial bump. Its coordinate spheres retain both strict margins for sufficiently small $\eta_0$. A spatial isometry preserving $K$ would extend there to a spacetime Killing field. On the open stationary portion the only tangential spacetime Killing direction is axial, since stationary time has positive lapse. The same axial field cannot be tangent throughout the time graph. Thus the initial data can be genuinely nonaxisymmetric with both exact Kerr regions and unchanged charges. *[Omitted: one sentence and a link on strictly future cross-sections; not claimed.]*

Every admissible $J(S)$ now equals $3/5$. The branch is strict and the right side of the proposed bound is $1$, whereas $m^2=(1-\epsilon)^2<1$. This argument gives every sufficiently small $\epsilon>0$. *[Omitted: one sentence on a larger mass decrease from a separate construction; not claimed.]*

*[Omitted from this document: solution.md lines 124–125: the conditional future-flux (remnant) result. Not claimed.]*

*[solution.md, line 126]*

**Consequence for exterior assumptions.** No exterior condition that is open at this Kerr slice, relative to vacuum data with this exact horizon collar and the same signed asymptotic spin, suffices for the inequality. Indeed for each fixed finite smooth norm the examples converge to Kerr on the compact shell and the end is exactly a smoothly varying Kerr model. For convergence in all smooth norms at once, choose the allowed mass change only after choosing successively higher norms, and use a diagonal sequence. The optional far time graph can shrink in the same norms. This also proves convergence in the usual differentiated Kerr falloff on the end. A strict upper tolerance on a continuous measure of exterior torque that vanishes at Kerr is one example of such an open condition.

*[Omitted from this document: solution.md lines 127–261: the run's further constructions, charged results, sufficient conditions, numerical checks and literature paragraph. None is part of the claim. The literature paragraph (line 257) is discussed and corrected in Part I, §I.9.]*

## II.2 The right inverse behind formula (1)

*[axial-constraint-inverse.md, lines 1–39]*

# A support-preserving right inverse for nonzero angular modes

Let $(g,P)$ be smooth axial data on a tube $U\times S^1$, with $U$ an open meridional rectangle of compact closure away from the rotation axis. Write $P^{ij}=\sqrt{g}(K^{ij}-\operatorname{tr}_g K\,g^{ij})$ and $L=D(\mathcal H,2\mathcal M)$ in the constraint density conventions of the fixed-shell proof. On all sufficiently large Fourier numbers $|n|$, $L_n$ has an **exact differential right inverse** on this tube. It keeps the meridional support of each source. For a demodulated amplitude $S$ its output $(h,p)$ obeys
$$
 \|h\|_{C^j(U)}\le C_j |n|^{-2}\|S\|_{C^j(U)},\qquad
 \|p\|_{C^j(U)}\le C_j\big(|n|^{-1}\|S\|_{C^j(U)}
                         +|n|^{-2}\|S\|_{C^{j+1}(U)}\big).
 \tag{CO1}
$$
The norms in (CO1) differentiate only in the two meridional variables. *[Omitted: one sentence on a finite-frequency certificate (lines 41–146); not needed.]* The result concerns the linearized constraints. The nonlinear join uses the finite-dimensional-error statement following Corvino–Schoen Theorem 2. *[Link: "Application to the lighter same-spin end" is the fixed-shell proof, [§II.1](#ii1-the-fixed-shell-proof).]* · [Corvino–Schoen](https://arxiv.org/abs/gr-qc/0301071)

## The pointwise inverse

Use product coordinates $(x^1,x^2,\phi)$ and the coordinate measure. Let $L_n^*(f,X)=(G,D)$, the six rows paired with a metric variation and the six paired with a momentum density variation. The second-order term in $G$ is $\sqrt{g}(\nabla^2 f-g\Delta f)^{\sharp\sharp}$. The shift term in $G$ is $\mathcal L_X P$ for the contravariant density $P$. The other terms have at most one derivative of $f$ and none of $X$. Exactly $D=-2 f K-\mathcal L_Xg$. These formulas follow by integrating the scalar curvature variation twice and the momentum divergence once. In independent symmetric-component coordinates each off-diagonal dual row includes its factor of two.

At each meridional point form the linear map on the 24 components $|n|^{-|\alpha|}\partial_x^\alpha(f,X)$, $|\alpha|\le2$, with output
$$
 \left(G/|n|^2,\quad D/|n|,\quad
        \partial_1D/|n|^2,\quad\partial_2D/|n|^2\right).
 \tag{CO2}
$$
Take $n>0$ first. As $n\to\infty$ its coefficients converge smoothly to the frozen principal coefficients. If the limiting $G$ rows vanish, the full normalized Hessian of the lapse vanishes by the inverse of trace reversal in dimension three. Its $\phi\phi$, $a\phi$ and $ab$ entries are $-f$, $i\partial_a f/n$ and $\partial_a\partial_bf/n^2$ in this frozen calculation. They detect all six lapse jets.

The limiting $D$ rows give the frozen symmetric gradient of the shift. Its two independent meridional derivatives come from the last rows. Its longitude derivative is $i$ times the same normalized symmetric gradient. For $S_{ij}=\partial_iX_j+\partial_jX_i$ with indices lowered by the frozen metric,
$$
 2\partial_i\partial_jX_k
  =\partial_iS_{jk}+\partial_jS_{ik}-\partial_kS_{ij}.
 \tag{CO3}
$$
Vanishing of all the outputs implies vanishing of every normalized second shift derivative, including the $\phi\phi$ and mixed ones. They detect the 18 shift jets. The limiting square matrix is thus injective everywhere. Compactness gives a uniformly invertible matrix for sufficiently large $n$ with bounded meridional derivatives of its inverse of every fixed order. Negative $n$ follows by conjugation.

Let $B_0,B_1,B_2,B_3$ be the four blocks of the first four value rows of this inverse. Applying them to (CO2) recovers $(f,X)$ identically for arbitrary test fields. With $^\dagger$ denoting the Hermitian transpose in independent component coordinates, integration by parts therefore gives a right inverse for a source $S$,
$$
 h=|n|^{-2}B_0^\dagger S,\qquad
 p=|n|^{-1}B_1^\dagger S
       -|n|^{-2}\sum_{a=1}^2\partial_a(B_{a+1}^\dagger S).
 \tag{CO4}
$$
The equality $L_n(h,p)=S$ follows in distributions against every test multiplier, hence classically on smooth inputs. Formula (CO4) proves support preservation and (CO1). For the raw wave in (1), its transverse trace-free symbols make $L_n(h_{\rm raw},p_{\rm raw})$ bounded in every fixed meridional norm. Subtract (CO4) applied to this residual. Restoring the oscillatory factor costs at most one power of $|n|$ in the first metric derivatives, so the change in the physical $C^1\times C^0$ norm is $O(|n|^{-1})$. The integrated quadratic charges are continuous in $H^1\times L^2$ on compact variations. This proves the compact-direction step of (1) directly, with the original disjoint supports.

*[Omitted from this document: axial-constraint-inverse.md lines 40–146: "A finite-frequency certificate on Kerr" and the later sections. They give numerical thresholds for n and are not needed, since the proof takes n large.]*
