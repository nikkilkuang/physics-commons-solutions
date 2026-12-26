# PC-980: Maxwell fields on extremal Kerr for general data. Boundedness and inverse-time decay on r ≥ M+δ, uniformly in the azimuthal modes

# Part I. Statement, proof map, limits, related work, checks

**Claim type: full solution.**

The proof was written by GPT-6.2 Astra in a single autonomous 24-hour run in the Codex CLI. The checks made since then are listed in §I.6, and the status of each step is given in §I.0. The result concerns only the region r ≥ M+δ on exactly extremal Kerr. **Nothing is claimed on or near the horizon.**

Part I was written for this submission by the preparing agent, except Appendix A at its end, which a further review agent added in revision 1 (§I.6, item 6). Part II copies the run's proof verbatim (see its header); revision 1 does not change it. The notation is the run's.

## I.0 Proof map (start here)

**Statement.** The claimed result is estimate (R15), stated in §I.1 and in Part II §7.

**Route.** The run gives the shortest route itself (Part II, §0, second paragraph). The proof of (R15) is the proof of the variant (R1) in §§1–6, with the source estimates of §5 replaced by those of §7. The table below lists the steps.

Two agents checked these steps after the run (§I.6): a review agent, which read §§0–7, and a later targeted audit agent, which re-derived steps (A)–(C) only. The status column gives the audit's verdict where there is one. "Routine" is the audit's word: a referee could fill the gap without a new idea; it does not mean that the gap has been filled. **Revision 1.** After the review of the issue, a further review agent wrote out these gaps of steps 2–4 in Appendix A, one lemma per item of the review, and found no step that fails (§I.6, item 6). A separate audit agent then checked Appendix A and also found no step that fails (§I.6, item 7).

| # | Step | Where in Part II | Status |
|---|---|---|---|
| 1 | Teukolsky separation in log radius, (R2); holomorphic groups of angular levels at scale B | §1; notes derivations §5.1, §35.1 | standard; (R2) re-derived by the review for both spins |
| 2 | **(A) Mode-uniform real Green bound (R3)**, \|K\| ≤ CB w(y)w(y′), including superradiance, trapping and detuning d → 0 | §2; notes derivations §14.1, §5.1; sharper §50.1 | **audit: proved with gaps, all routine** (large-index part, including the 09:05Z closure). The bounded-index part reduces to step 3. **Revision 1:** written out in Appendix A1–A9 (bounded-index part: A7, B5). |
| 3 | **(B) Bounded-index matching at the two thresholds ω = 0 and ω = m/(2M)** (Whittaker columns; real, zero and imaginary indicial roots; Wronskian floor) | §3 from its start to "…use compactness and the real mode theorem"; notes sharper §58 | **audit: proved with gaps, routine.** The imaginary-index Wronskian floor: **proved**. **Revision 1:** written out in Appendix B1–B5 and C1. |
| 4 | **(C) Causal identification** of the real inverse with forward evolution: Galerkin compression at m/2, Teixeira da Costa's mode stability applied to compressed eigenvalues, (R53)–(R54), (R55)–(R56), and the horizon particular of §5 | §3 from "For the passage to forward evolution" to the end of §3; last two paragraphs of §5; notes sharper §42.3 | **audit: proved with gaps, routine but long** (the §5 horizon particular was not audited). **Revision 1:** written out in Appendix C1–C3; the §5 horizon particular is not treated there. |
| 5 | Two real frequency derivatives, including derivatives of the radiation conditions, (R4)–(R9) | §4; notes derivations §36.2, §5.2 | argued; not audited |
| 6 | Cauchy data that reach the future horizon: penetrating phase, two-row Taylor particular, (R10)–(R12) | §5; notes derivations §8.1 | argued; not audited; the review re-derived the determinant identity |
| 7 | Fourier inversion lemma (R14); dyadic and azimuthal sums giving k⁻² | §6 | argued; not audited; the review checked the arithmetic |
| 8 | Middle component from the four Maxwell rows and the charge; energy from the cut-off stationary current | end of §6; notes derivations §8.3, §1 | argued; standard type; not audited |
| 9 | Standard radial weights: a distance in the forbidden interval near zero frequency, (R16)–(R22) | §7 | argued; not audited |

**Coverage of the audit.** The targeted audit covered steps 2–4 only. §§4–7 (steps 5–9: the two frequency derivatives, the horizon-reaching data, the inversion lemma (R14) and the Maxwell reconstruction) were outside it; the review read them. On steps 2–4 the audit found no error, no circular dependence and no constant that depends on m, and it concluded that (R15) needs no added hypothesis there.

**Gaps named by the audit** (all routine). Part II has not been changed to fill them. In revision 1 they are written out in Appendix A, at the places named in brackets:
- **(A).**
  - The order of the constants is never stated. A consistent order exists: the §1 group multiplier C₀, then ε ≲ C₀⁻², then K₀(ε), then C₂, the collar width, and finally B_*. In the first group ℓ can be close to |m| and much smaller than B₀, so "λ ≳ B² in superradiance" holds only with a constant of order C₀⁻². [A1, A2]
  - The bounded-B part ("real nonthreshold mode stability and continuous dependence") is one sentence. It is correct only because §3 supplies the two thresholds: [a₀, b₀] grows as d → 0 or α → 0, so the parameter set is not compact without §3. [A7, B5]
  - The arm estimates (|K| ≲ B⁻²√|k(y)k(z)| up to |k| = T) are stated, not proved. In the numerical test this is where the supremum sits for small m. [A3, A5, A8]
  - Wording and symbols. "The end on the same side of the impulse" should read "the end beyond q, away from the impulse". W denotes w_*(z) in §2 and the Wronskian in §3, besides the data norm W₂₉ of the statement; q is first an interval centre, then B⁻²√|k(z)|; b is the half-width and also √C/(2k). [A0 renames the symbols; A4(vii) uses the corrected wording]
- **(B).**
  - The closed-sector error E_* and the Duhamel–Grönwall propagation are sketched (§3; sharper §58). [B1–B3]
  - At the double root μ = 0 the error bound (1+|log|D||)³ is asserted, not shown. This case cannot be tested on physical levels. [B3, B4(b): the bound is (1+L)², one logarithm better, so the cube holds a fortiori]
  - The extensions from |t_e| = 1 to T are one sentence. [B2, B5]
  - The uniformity of the leading vector across integer root differences, for compressed zero-frequency levels, is argued in one paragraph. [B4(a), C1]
  - The o(1) in the imaginary-index floor is not uniform in ν, so the floor is used, as the text says, only for bounded indices; at large m the flux and collar argument of §2 covers synchrony. [unchanged: the floor is used only at bounded index, in B5 and C1; large indices are covered by A9]
- **(C).**
  - Real bounds near zero frequency, uniform in the compression dimension n, for the low compressed levels. [C1]
  - The Rayleigh–Ritz convergence of eigenprojections and the dominated-convergence step are asserted. [C2]
  - The regularity of the causal synthesis needed for uniqueness in (R56) is one clause. [C3]
  - The step uses Teixeira da Costa's theorems as a black box, including at extremality and for s > 0. [still used as a black box, with the cited passages checked: A7, C1, C2 and §R of Appendix A]
  - Convention: the angular eigenvalue in Teixeira da Costa's paper equals A_s + s, while the parameter of their radial equation (2.10) is A_s, as Part II says. The audit found this harmless: the strict inequality required by their Definition 2.1 also holds with A_s + s in place of A_s, so the theorems apply under either reading. [A7 needs only that the parameter is real, which holds under either reading]

**A stale cross-reference outside Part II.** The run's supplement §2.3 (not included; it proves (R57), which is not claimed) says that "§2 bounds the normalized current at the zero by \(CN^{-3}[e^{-cN}(N^{3/2}A+1)+1]^2\)". This is the bound of the version of §2 before the 09:05Z rewrite; that version survives in (401)–(402) of the run's sharper notes, which are not in this document. The present §2 bounds the current at the point q of the collar, without the "+1". The audit found that the inequality used there follows from either version. Part II does not contain the sentence, and it does not cite the old bound.

**Points for expert checking.** The result stands or falls with (A), (B) and (C), and with the steps of §§4–7 that the audit did not cover.

- **(A) (R3), §2.**
  - The equal-sign (superradiant) closure: the paragraph of §2 that begins "The flux jump divided by \(C\) costs…" and uses two disjoint comparison intervals inside the forbidden collar. **The run rewrote this paragraph about 4 minutes before its last log entry.** The log entry recording the change is timed **2026-12-25T09:05:55Z** ("Two source-free intervals give a second proof of the equal-sign flux closure"). The last log entry is at 09:09:41Z, and the run ended at 09:11:32Z. The solver did not re-read the paragraph afterwards. The review agent and the audit agent each checked it and found it correct; the audit also found the replaced version correct (§I.6).
  - The angular lower bound in the paragraph "For λ < εB² at large scale…". It was replaced in the last log entry (09:09:41Z: "Replaced the case split for the angular lower bound in the main proof by its one-step round min–max argument"). The review and the audit re-derived it (λ ≥ ℓ²/8 for ℓ ≥ 16).
  - The rest of §2: the current J, the transfer on the monotone arms, modulus convexity in the forbidden region, and the small-λ diagonalization S₀ (notes sharper §50.1).
- **(B) Thresholds, §3.**
  - The Wronskian leading terms for μ > 0, μ = 0 and μ = iν.
  - The floor 2ν|A_L A_R|e^{−πν}(1 − r_ν) in the imaginary-index case. The review names this floor as a second place where an independent check is most valuable.
  - The extended real-kernel bound "Division by 1+S₁…", which gives the bounded-index part of (R3).
  - Uniformity over the compressed indices used in step (C).
- **(C) Causality, §3 and §5.**
  - That Theorems 4.1–4.2 of Teixeira da Costa (arXiv:1910.02854) apply to every compressed eigenvalue, via Im(z̄A_s) < 0.
  - Holomorphy at eigenvalue collisions.
  - The large-arc bound (R53).
  - The truncation argument leading to (R54).
  - The Laplace-line bound (R55), the local identity (R56) and the uniqueness argument.
  - The d²-particular identification for horizon-reaching data in §5.

## I.1 The claimed result

**Setting.** This is the run's own setting (Part II, §0 and §7), restated.
- **Background.** Exactly extremal Kerr, M > 0, |a| = M.
- **Foliation.** A fixed smooth stationary spacelike foliation S*_τ. It agrees with ingoing v − r near the future horizon and with Boyer–Lindquist t near infinity. The changes of height and azimuth depend only on r. The initial slice S*_0 crosses the future horizon.
- **Data.** Smooth constrained Maxwell data on S*_0. They may be nonzero on the horizon.
- **Charge subtraction.** Subtract the stationary field with the same electric and magnetic fluxes. F is the resulting solution and f its initial electric and magnetic one-forms.
- **Energy and norm.** E is the ordinary Maxwell energy with respect to the future unit normal n of the slice, E_X = ∫_X (|F(n,·)|² + |⋆F(n,·)|²) dμ. The pointwise norm is the square root of the same density.
- **Observation region.** For δ > 0 fixed, X_τ = S*_τ ∩ {r ≥ M+δ}.
- **Data norm.** W_j(f) = Σ_{h=0}^{j} M^h ‖(1+r/M)^h ∇^h f‖_{L²(S*_0)}, where ∇ is the Levi-Civita connection of the slice.
- **Azimuthal projection.** P = I with k = 1, or P = P_{|m|≥k}, the Fourier projection onto azimuthal modes |m| ≥ k under the axial isometry, for a positive integer k.

**Theorem (R15).** *For every δ > 0 and smooth constrained data with finite W₂₉(f),*

  sup_{τ≥0} [ E_{X_τ}(PF)^{1/2} + (1+τ/M)‖PF‖_{L^∞(X_τ)} ] ≤ C_{M,δ} k⁻² W₂₉(f).

*The constant C_{M,δ} also depends on the fixed foliation.* All azimuthal modes are allowed. P = I gives the full field, and P = P_{|m|≥k} gives the tail, with factor k⁻².

**Corollary (local energy decay; stated and proved in Part II §7).**

  (1+τ/M)² ∫_{X_τ} (1+r/M)⁻⁴ (|F_P(n,·)|² + |⋆F_P(n,·)|²) dμ ≤ C_{M,δ} k⁻⁴ W₂₉(f)², with F_P = PF.

In particular, the ordinary energy on every fixed exterior annulus is O((1+τ/M)⁻²).

**Remark (original data; Part II §7).** W₂₉(f) ≤ C_M W₂₉(f_orig), so the right-hand side can be written with the original measured data f_orig. For the tail, the charge field has zero projection, so (R15) applies to P f_orig directly.

**Status.** The proof is a pencil-and-paper analytic argument, not computer-assisted. Steps (A)–(C) of §I.0 are argued in condensed form in Part II; §I.0 gives the audit verdict for each and the gaps the audit names. In revision 1, Appendix A writes these gaps out; a separate audit agent checked it (§I.6, item 7). No step uses floating-point data as a bound. The programs check identities, end asymptotics and finite examples (§I.6).

**Not part of the claim.**
- The run also states (R1), a variant with 24 derivatives and the extra weight (1+r/M)⁴. Its proof in Part II §§1–6 is the base that §7 modifies. It is not claimed separately here.
- The further statements in §7 on extra azimuthal regularity (o_f(k⁻²) and k^{−2−q}) are not claimed.

## I.2 What Part II contains, and how the linked note sections are used

Part II holds §§0–7 of the run's `solution.md` (about 82 KB). It adds the eleven sections of the run's supporting notes that §§1–7 link to (about 66 KB), as the review asked. These are the sections that §§1–7 use, and the statement each one supplies:

| Note section | Linked from | Used for |
|---|---|---|
| derivations §1, charge subtraction on each sphere | §0 | the Coulomb normalization, the flux integral q, and the identity ⟨W⟩ = 1 |
| derivations §5.1, separation and a uniformly forbidden interval | §1, §2 | the Kinnersley frame and Teukolsky identification; the admissibility check for the mode-stability theorems; the angular Rayleigh potential |
| derivations §35.1, holomorphic groups of angular levels | §1 | Riesz projections, (322) and the group norms |
| derivations §14.1, pairing the two spins on an oscillatory end | §2 | the first-order system (120), the identity 4kJ = \|v\|² − C\|u\|² in (121), the end normalization and the symmetrizer |
| sharper §50.1, a real radial estimate through a vanishing Starobinsky constant | §2 | the two directed integral equations (448) for λ < εB², including C = 0 |
| sharper §58, a direct bound on the small upper semicircles | §3 | the Whittaker connection and the determinant calculation (498)–(501) |
| derivations §36.2, continuation of the normalized end matrices | §4 | the end-column construction (R5) on rays |
| derivations §5.2, polynomial estimates from the two asymptotic ends | §4 | the differentiated pure end expansions |
| derivations §8.1, the penetrating data as sources | §5 | the conjugation by P_s and the regular source (64)–(66) |
| sharper §42.3, reflected signals and a horizon-reaching source | §5 | the local energy uniqueness on a shrinking cylinder and the two-row horizon particular (393) |
| derivations §8.3, square integrability at nonzero synchrony | §6 | the four Maxwell identities (70)–(71) |

Several of these sections were first written for earlier proof routes of the run. Part II reproduces them complete. Their references to other parts of the notes are tagged "[not included]".
- In §§0–7 these references are all remarks: (400), (R59)–(R68), (R69) and §§8–11. No step of the proof depends on them.
- In the note sections there are more such references. Most of them are in passages that §§1–7 do not use. Examples are the strip and contour estimates around (63) in derivations §8.1, which cite (52)–(54a), and the square-integrability argument of derivations §8.3, which cites (68), (69).
- A few occur in the passages that are used, for example (35), (37), §5.4 and §6.1 in derivations §14.1, and (55d), (479) and (48) in sharper §58. In these places §§1–7 state the step themselves. Examples are the flux signs in §2, and the outgoing end construction on t + iu, the coefficients A_e, B_e and the gamma identities in §3.

An expert who needs a tagged section can ask for the full notes. This is the main remaining weakness of the presentation (see "steps deferred to supporting notes" in §I.3).

## I.3 Limits

- **Checks.** The checks made are listed in §I.6. The targeted audit covered steps (A)–(C) only; §§4–7 were outside it (§I.0). Appendix A, added in revision 1, was checked by a separate audit agent (§I.6, item 7).
- **Region.** Only r ≥ M+δ on exactly extremal Kerr is covered.
  - Nothing is claimed on or near the horizon.
  - Nothing is claimed uniformly as δ → 0 or as |a| → M.
  - The constants may deteriorate as δ → 0. This leaves room for the known growth of transverse derivatives at the extremal horizon (Aretakis; Lucietti–Reall; §I.4). The problem statement requires this compatibility only for bounds that reach the horizon.
- **Constants.** C_{M,δ} is not explicit. It depends on δ, on the foliation and on several "sufficiently large" choices in §§2–4.
- **Derivatives.** Twenty-nine weighted derivatives suffice for the proof given. **This order is not claimed to be optimal.** The run also proposed a version with fewer derivatives ("Theorem 67", seven derivatives). It is not part of this submission and was not checked.
- **Energy and decay.**
  - The slice-normal energy on X_τ is only **bounded**. It does not decay, because outgoing radiation keeps finite energy at growing radii on these asymptotically flat slices.
  - The decay is **pointwise (1+τ/M)⁻¹**, uniformly on all of X_τ.
  - The **local energy** (weight (1+r/M)⁻⁴) decays as **(1+τ/M)⁻²**.
- **Sharpness.** No sharpness of the rate (1+τ/M)⁻¹ is claimed for general data. Gralla–Zimmerman (arXiv:1804.04753) argue from the near-horizon symmetry that the rate 1/t off the horizon commonly occurs for extremal perturbations. This is consistent with (R15), but it is not used.
- **Frames.** All norms use the unit normal of the stated slices. The extreme components are converted to this frame on r ≥ M+δ (Part II §§1, 6).
- **Steps deferred to supporting notes.** Step (A) is argued on about one page. Steps (B) and (C) take a few dense paragraphs each, with many "sufficiently large" constants. In revision 1, Appendix A writes out the gaps in these steps that the audit names, and fixes the order of the constants (Lemma A1). The details linked from §§1–7 are reproduced in Part II; deeper references in the notes are not (§I.2).
- **Numerical programs.** They check identities and examples only (§I.6). They are not part of the proof.

## I.4 Prior and related work

The posing paper is Benomio–Teixeira da Costa (arXiv:2512.08917). Its Theorem 1.2 at extremality is restricted to a fixed azimuthal mode and is conditional on a conjecture for the extreme components (its Conjecture 5.6). Its Remark 7.3 calls the limit m → ∞ "a major open problem already for scalar wave equations". The Oberwolfach report 36/2024 (p. 2094, Conjecture 1) also fixes the azimuthal mode. (R15) addresses this open part for the Maxwell field away from the horizon. Newer work was searched for on 2026-12-26 (arXiv API and INSPIRE: extremal or extreme Kerr, submitted since 2026-11-30). It found nothing on this problem.

**Method: what is borrowed.**
- The architecture of the proof is the one introduced by Dafermos–Rodnianski–Shlapentokh-Rothman for scalar waves on subextremal Kerr (arXiv:1402.7034): estimates for the separated radial ODEs at real frequencies, uniform in the separation parameters, followed by mode stability and Fourier synthesis.
- Shlapentokh-Rothman–Teixeira da Costa carried this out for the Teukolsky equation of spin ±1, ±2 on subextremal Kerr: uniform frequency-space estimates (arXiv:2007.07211), upgraded to boundedness and decay of the PDE (arXiv:2302.08916).
- The radial mode-stability theorems used for causality are Teixeira da Costa's (arXiv:1910.02854, Definition 2.1 and Theorems 4.1–4.2).
- The separated equations are Teukolsky's (ApJ 185 (1973), §§IV–V).
- The threshold analysis uses the DLMF Whittaker and gamma formulas. The Whittaker structure at the two extremal thresholds has formal and heuristic precedents:
  - Casals–Gralla–Zimmerman (arXiv:1606.08505): the branch point of the Green function at the superradiant bound frequency;
  - Gralla–Zimmerman (arXiv:1711.00855, 1804.04753): critical exponents, and the rate 1/t that commonly occurs off the horizon;
  - Casals–Zimmerman (arXiv:1801.05830): late-time tails, including the electromagnetic case.
  The run's sharper notes say so.
- The radial-ODE mechanism in log radius is the same as in two earlier Physics Commons submissions on scalar waves on extremal Kerr:
  - [#2643](https://github.com/OpenRSI-Foundation/physics-commons/issues/2643) (PC-5850): qualitative pointwise decay in the exterior;
  - [#2672](https://github.com/OpenRSI-Foundation/physics-commons/issues/2672) (PC-4674): decay (1+τ)^{−1/1000} uniform in m, up to the horizon.

  The shared ingredients are modulus convexity in forbidden zones, monotone energy in allowed zones, polynomial losses in the angular scale, and a monotone superradiant k with no trapped cavity. Both submissions are by another group, were made with GPT-6-series models, and were accepted as solutions. The run never consulted them; its trajectory does not mention them.

**What is new here, if the proof is correct.**
1. The spin ±1 (Teukolsky–Maxwell) version of the mode-uniform real Green bound. It uses the current J of §2 with the Teukolsky–Starobinsky constant C in place of the scalar flux, including the equal-sign superradiant case and C = 0.
2. Causality obtained by applying Teixeira da Costa's admissibility condition to every Galerkin compression at the horizon frequency, with large-arc and Laplace-line bounds that are uniform in the angular dimension.
3. The quantitative rate (1+τ/M)⁻¹ for the general Maxwell field with all azimuthal modes, with the explicit k⁻² tail, on horizon-crossing data. It includes the reconstruction of the middle component and the charges.

**Comparison** (statements as written by the respective authors; only the first two rows concern the extremal case with all azimuthal modes):

| Work | Field | Azimuthal modes | Region | Rate | Status |
|---|---|---|---|---|---|
| this submission, (R15) | Maxwell (Teukolsky s = ±1) | all, k⁻² tail | r ≥ M+δ | (1+τ)⁻¹ pointwise; energy bounded | AI-generated; checks in §I.0, §I.6 |
| #2672 (PC-4674) | scalar | all | up to and including H⁺ | (1+τ)^{−1/1000} | AI-generated; accepted on Commons |
| #2643 (PC-5850) | scalar | all | exterior r > M | qualitative (ψ → 0) | AI-generated; accepted on Commons |
| Gajic, arXiv:2302.06636 | scalar | bounded set of modes | whole exterior | sharp late-time tails | proof |
| Aretakis, arXiv:1110.2006 | scalar | axisymmetric | up to the horizon | power-law decay; no decay of transverse derivatives | proof |
| Benomio–Teixeira da Costa, arXiv:2512.08917, Thm 1.2 | Maxwell, \|a\| ≤ M | one fixed azimuthal mode | away from the horizon | boundedness and decay | proof, conditional at \|a\| = M on their Conjecture 5.6 |

The two Commons rows are not like-for-like with (R15). #2672 is weaker in rate but covers the horizon, which (R15) does not. Both concern scalar waves.

**Other related work.**
- *Horizon behaviour.* Lucietti–Reall (arXiv:1208.1437) show a horizon instability for electromagnetic and linearized gravitational perturbations of extreme Kerr. This is the transverse-derivative growth that a bound reaching the horizon must allow. (R15) stays away from the horizon.
- *Maxwell on slowly rotating Kerr.* Andersson–Blue (arXiv:1310.2664) prove a uniform energy bound and convergence to the Coulomb solution for |a| ≪ M. Ma (arXiv:1705.06621) proves energy and Morawetz estimates for the extreme components there. Neither covers extremal Kerr.
- *Other Commons items.*
  - #2769 (PC-4673): near-extremal, fixed m, scalar.
  - [#7661](https://github.com/OpenRSI-Foundation/physics-commons/issues/7661): an open challenge to PC-30 about the statement of Benomio–Teixeira da Costa's Conjecture 5.6. The exterior bounds here bear on the exterior part of that conjecture only. PC-30 is not claimed.
  - No earlier submission on PC-980 exists (search of 2026-12-26).

## I.5 What is not claimed

These statements of the run are not part of this submission. Their sections are not included. They were not checked by the review, except where the review says so.
- Theorem 67 and estimate (491): seven derivatives for the pointwise bound.
- §§8–11 of the run's `solution.md`: retarded-time and timelike-cone decay, the energy at spatial infinity, convergence to outgoing radiation, sharp azimuthal weights, and the "sharp half radial moment".
- The supplements (R41)–(R52) and (R57)–(R72):
  - explicit scattering constants;
  - forced bounds;
  - the photon-orbit limit;
  - the angular approximation theorems (R59)–(R68), including the round-truncation obstruction (R67) for a dipole, with its computer-assisted constant;
  - the explicit exponential suppression and analyticity statements (R69)–(R72).
- Any sharpness or optimality statement: of the rate, of the derivative order 29, or of the weights.
- The numerical Maxwell and Teukolsky evolutions of the dipole and their stored grids.
- Any statement on or near the horizon, or uniform as |a| → M.

## I.6 How this was checked

1. **By the solver (the same run, not independent).**
   - The run's 133-program offline suite checks identities, end asymptotics, threshold determinants, time inversion and the tensor reconstruction on finite examples. The run itself says: "These are finite comparisons. The proof of the uniform bounds is analytic."
   - At 08:58:41Z the run logged a re-read of §§1–7 after a context reset. This was the same agent.
   - The run's own `open_issues` say that independent review of (R3), of the threshold matching and of the causal identification is outstanding.
2. **By a separate review agent** (Claude, run on 2026-12-26; not the solver; of the same model family as the preparing agent).
   - It read §§0–7, the remark sections of the supplements, sharper §§57–58 and the cited passages of the sources.
   - It re-derived independently:
     - (R2) for both spins;
     - k‴ = k′;
     - the current J and its forced variation;
     - 4kJ = |v|² − C|u|²;
     - the collar formula;
     - the angular bound λ ≥ ℓ²/8 for ℓ ≥ 16;
     - the gamma/cosh ratio of §3;
     - the constants of (R53) and (R56);
     - the determinant identity of §5;
     - Im(z̄A_s) < 0 for compressed eigenvalues.
   - It checked the cited passages of Teixeira da Costa's paper, including that the separation parameter need not be a physical eigenvalue.
   - It ran an independent numerical test of (R3) at compact observers, with its own spheroidal and radial code. The test covers 198 cases: 190 at m = 2, 8, 32, 64 and 8 partial cases (s = +1) at m = 128: physical spin ±1 levels, detunings |2α − m|/m from 10⁻² down to 10⁻¹³ on both sides of synchrony, and the superradiant and trapping regimes. All cases passed.
     - With y, y′ ∈ [−1, 1], the maximum of |K|·B over each m is 6.987, 13.204, 17.120 and 17.743 at m = 2, 8, 32, 64. It levels off in m, and the largest values occur on the superradiant side of synchrony.
     - The bound (R3) allows |K| ≤ CB, so the margin is wide. This is numerical evidence for (R3), not a proof.
   - It found no error on the critical path. It did not read the supporting notes beyond the linked anchors.
   - The scripts of these checks are in `verify/independent/`. They were written by the review agent and share no code with the run.
3. **By a targeted audit agent** (Claude, run on 2026-12-26; not the solver; same model family). It used the review only to locate the steps and did not see the review agent's scratch work or code.
   - Scope: (R3) (large-index part, including the 09:05Z closure, and bounded-index part), the §3 imaginary-index floor, the threshold matching, the causal identification, and the consistency of the 09:05Z and 09:09Z rewrites with the rest of §2. Its verdicts and the gaps it names are in §I.0.
   - It re-derived, among others:
     - the current identities, for s = ±1, with sympy;
     - the flux signs 4J_R/C = s·A_R² and 4J_L/C = −s·sgn(d)·A_L², also numerically on its own columns;
     - the eigenvector bounds of the regime λ < εB²;
     - the collar identity k(y₀+v) = k′(y₀) sinh v + 2α(1 − cosh v) and the one-step min–max bound λ ≥ ℓ²/8 for ℓ ≥ 16;
     - the throat structure of the Wronskian and the ratio cosh π(m−ν)/cosh π(m+ν) of the imaginary-index case;
     - Im(z̄A_s) < 0 for compressed eigenvalues, also numerically at 9600 random points with m ≤ 64.
   - It checked Definition 2.1, equation (2.10), Theorems 4.1–4.2 and Proposition 2.2 of Teixeira da Costa's paper (convention finding in §I.0).
   - It ran its own numerical test of (R3): spin-weighted harmonic angular basis, end columns by Riccati integration along complex rays, and a 4th-order Magnus core.
     - 1290 cases: m = 1, 2, 4, …, 256 for both spins; the superradiant side of synchrony with |d|/m from 10⁻¹ down to 10⁻²⁴; just above synchrony; α down to 10⁻⁶; mid-band; exact prograde trapping; retrograde m = −1, −4, −32, −128. The observers range over the whole computed segment inside [a₀, b₀].
     - With B = 1 + ℓ + α and T = B², which is the audit's normalization of the run's unspecified constants, the largest value of sup|K|/(B w w′) is 5.01, at m = 1, s = −1, ℓ = 1, d = −10⁻⁴. For |m| ≥ 32 it is at most 0.28. At fixed m it does not grow as |d|/m decreases from 10⁻⁴ to 10⁻²⁴.
     - The Wronskian is constant to 9·10⁻⁸ in every case. Halving the step changes the suprema by at most 0.9%.
     - This is numerical evidence and cannot prove (R3). The suprema are over a finite set of levels and frequencies; levels ℓ > m + 30 at m = 256 were not sampled.
   - The code of this test is in `verify/audit_r3/` (part C of `run.sh`). The quick mode runs m = 1, 2, 4, 8 (420 cases, including the worst case); the full mode runs all 1290 cases. The audit's other scripts are not included.
4. **Reproduction.**
   - `bash verify/run.sh` (quick mode) was run from an empty copy of `verify/` in two environments: the solver container's pinned versions plus numba (149 s), and a fresh virtual environment built only from `verify/requirements.txt` (156 s). Both exited with status 0. Their outputs are identical apart from run times. These two runs were made before revision 1.
   - Part A runs eight of the run's programs on the critical path, with their helper modules. Their outputs match the run's stored transcript exactly, except for one contour residual of `verify_gauss_correction.py`: 4.12·10⁻¹⁷ against the stored 4.09·10⁻¹⁷, where the program asserts a value below 3·10⁻¹⁴.
   - Part B reproduces the review agent's test with identical per-case output: m = 2 and 8 in the quick mode, and also m = 32 and 64 in the full mode. That is 190 of its 198 cases; its 8 partial cases at m = 128 are not run.
   - Part C reproduces the audit's test: the same summary at m = 1, 2, 4, 8 in the quick mode, and the same summary for all 1290 cases in the full mode (largest value 5.01; at most 0.276 for |m| ≥ 32).
   - The full mode (`bash verify/run.sh full`) took 892 s on 16 cores with `NPROC=12`, in the fresh environment. It exited with status 0, and all comparisons agreed as in the quick mode. The full mode was not rerun in revision 1; part D is the same in both modes.
   - **Revision 1.** Part D runs `verify/appendix_a/check_appendix_a.py`, the checks of Appendix A (item 6). The quick mode, now with part D, was run again from an empty copy of `verify/` in the fresh environment (224 s, `NPROC=4`). It exited with status 0, and the outputs of parts A–C are identical to those of the earlier runs apart from run times. Its output is `check_output.txt`.
   - Separately, the run's complete offline suite was replayed offline in a container built like the run's. Its transcript matched the run's `verification.txt` byte for byte. That replay is not part of this package.
5. **By the preparing agent** (Claude; same model family as the review and audit agents).
   - It built Part II by script from the run's files.
   - It checked by script that Part II is verbatim apart from the marked omissions and "[not included]" tags.
   - It opened every work cited in Part I.
   - It ran `verify/`.
   - It did not check the mathematics.
6. **By a further review agent, in revision 1** (Claude, run on 2026-12-26; not the solver, and not the agents of items 2, 3 and 5; same model family).
   - After the review of the issue (#8644), it wrote Appendix A. Appendix A writes out the gaps of steps (A)–(C) that the audit names (§I.0), one lemma per item of the review. It quotes four passages of the run's write-up verbatim; two of them are parts of longer paragraphs, as marked there.
   - It worked from Part II and from the passages of the run's notes that each lemma names. It opened the cited parts of Teixeira da Costa's paper and of DLMF §13.14 in the run's copies.
   - It found no step that fails. Two steps come out slightly stronger than Part II states: the double-root error and the arm estimates (Appendix A, "Outcome"). The constants are fixed in an explicit order (Lemma A1); the large-scale threshold B_* is at least 10⁵ C₀ and otherwise depends only on C₀, ε and K₀.
   - Its program `verify/appendix_a/check_appendix_a.py` (part D of `run.sh`, 76 checks) checks identities, constants and examples; it is not part of the proof. It shares no code with the run or with the other agents.
   - It did not change Part II.
7. **By a separate audit agent, in revision 1** (Claude, run on 2026-12-26; not the solver, and not the agents of items 2, 3, 5 and 6; same model family).
   - It read Appendix A step by step against Part II and against the run passages that each lemma names. It checked the four quotations against the run's files, and that Part II is unchanged byte for byte.
   - With its own code, independent of part D, it re-derived the identities of A3, A4 and B1–B2 (sympy) and the inequalities of A1, A2, A9, C1(b) and C2(b). It checked the leading vector of B4(a) for μ ∈ [3/2, 4], including 2μ ∈ ℤ; the double-root propagation of B3 and the double-root Wronskian of B4(b), by its own integrations for |D| down to about 10⁻¹⁰; and the bounds of C1 on the compressed levels for m ≤ 8 and n ≤ 40, in its own spin-weighted basis.
   - It ran `bash verify/run.sh` (quick mode), and part D alone, from empty copies of `verify/` in a fresh virtual environment built from `verify/requirements.txt`. Both exited with status 0, and the output agrees with `check_output.txt` apart from run times.
   - It found no step that fails. It proposed corrections of wording, which are included. Its scripts are not part of this package.

## I.7 Timing and history (from `log.md`)

- **Run.** 2026-12-24T09:23:23Z to 2026-12-25T09:11:32Z, in one Codex session with one turn and no restarts. The harness's Stop hook refused 19 of the agent's attempts to stop, between 2026-12-24T10:01Z and 2026-12-25T04:29Z. Each time it sent an automated prompt: "Time remaining: H h M min. Before stopping: adversarially review your result (find the weakest step and test it), then attack the main open part with an approach you have not tried yet. Keep log.md, README.md, solution/ and status.json current." The `codex exec --json` stream does not record these prompts, so they are not in `trace/`. The context was also compacted automatically many times. The "Resumed …" and "handoff" notes in log.md are the agent's own words for taking up its work again after these prompts and compactions. No human took part.
- **History of the claim.**
  - The first general-data theorem appears at 2026-12-24T10:42:45Z ("candidate Theorem 9").
  - The rate was improved to (1+τ/M)^{−1/1024} at 10:56:40Z.
  - A near-inverse-time estimate followed at 11:17:50Z.
  - Later versions had many derivatives (e.g. "Theorem 44", 17 derivatives, and "Theorem 47", W₁₃). They belong to the large derivation tree of the notes.
- **Present proof.** The R-numbered proof was written in the last three hours of the run:
  - (R1) at 2026-12-25T06:15:11Z, in a new file `real_axis_proof.md`;
  - (R15)–(R22) at 06:27:44Z;
  - the first passing run of `verify_real_outer_weights.py`, and the move of this proof into `solution.md`, at 06:34:06Z.
  
  In the Codex event stream in `trace/`, these steps are events 13711–13939 (`trace/README.md`).
- **Last edits.** The last edits of §2 (09:05:55Z and 09:09:41Z) are described in §I.0. They came after the run's final 133-program replay at 08:55:37Z. Neither edit changes a program.

## Appendix A (revision 1). The routine gaps of steps (A)–(C), written out

*[Added in revision 1, after the review of the issue. Written by a further review agent (Claude; not the solver, and not the review or audit agents of §I.6, items 2–3; see item 6). Part II is unchanged. This appendix writes out the argument that Part II §§2–3 gives in condensed form, one lemma per item of the review. Each lemma names the passage of the run that it expands. Four short passages of the run's write-up are quoted verbatim, as block quotes, each with its source and the setting for which the run wrote it; everything else is the review agent's text. A separate audit agent checked it afterwards (§I.6, item 7). The results it takes as given, and its programs, are listed in §R.]*

**Where each item of the review is answered.**

| Item | Content | Here |
|---|---|---|
| 1a | the order of C₂, K₀, ε, the group multiplier C₀ and the large-B threshold | A1 |
| 1b | every large superradiant level has λ ≥ εB², also in the first group, where ℓ ≪ B is possible | A2 |
| 1c | the arm estimates up to \|k\| = T, with constants independent of m | A3, A5, A8 |
| 2a | the closed-sector error E∗ and its propagation, including the double root | B1–B4; B5 for the extended kernel |
| 2b | real bounds near ω = 0, uniform in the compression dimension n | C1 |
| 2c | convergence of the Rayleigh–Ritz eigenprojections; the limit that gives (R54) | C2 |
| 2d | the regularity needed for the uniqueness argument with (R56) | C3 |

**Outcome.** No step failed. Two steps come out slightly stronger than Part II states.
- At the double root, the propagated error in value and log derivative is O((1+L)²E∗), with L = \|log\|D\|\| (Lemma B3). Part II's (1+L)³ therefore holds a fortiori. In the Wronskian the error is O((1+L)³(E∗ + δ₀)) (Lemma B4).
- For an arm source, all four combinations of source and observation are obtained directly (Lemma A5). The symmetry of the scalar kernel, which Part II uses at this point, is not needed there. It is used only for derivatives in the second argument (Lemma A8).

The appendix relies on statements of Part II that it does not re-prove, and on standard results; they are listed in §R at the end, with the checks.

### A0. Conventions

*[added in revision 1, after the review of the issue: written by a review agent]*

- Part II's units M = a = 1, x = r − 1, y = log x. In A1–A9, Part II's reflection makes $\alpha>0$. Then $k=k_b=\alpha e^y+2\alpha+de^{-y}$, $d=2\alpha-m$, $d_0=\lambda-1/4$, and $\mathfrak C:=d_0^2+4\alpha(m-\alpha)$ is the constant that Part II §2 calls $C$.
- $C$ and $c$ denote positive constants that depend only on the constants already fixed at that point of the list in A1. They never depend on $m$, $j$, $\alpha$, $\ell$, $\lambda$ or $B$. They may change from line to line.
- Symbols renamed to avoid the clashes named by the audit. $\mathrm{Wr}(f,g)=f\,\partial_yg-g\,\partial_yf$ is the Wronskian. Part II's $W$ of §2 is $w_{\ast}(z)$. Part II's $q$ and $b$ of the collar paragraph are the centre $\tilde y$ and half-width $\tilde b$. Part II's $q=B^{-2}\sqrt{|k_b(z)|}$ is $q_z$. The ratio $b/h$ of the arm symmetrizer is $\vartheta$.
- Labels. For the $k$-th real eigenvalue, in increasing order, of $A(\alpha)$ or of a compression of $A(\alpha)$, the label is $\ell=\max(|m|,1)+k-1$. This is the label of the $k$-th eigenvalue $(\ell+1/2)^2$ of $A_0$. Put $N=1+\ell+\alpha$ and $m_+=\max(m,0)$.
- Groups (Part II §1). $I_j=[j/2,(j+1)/2]$, $H=2+|m|+|j|$, $B_0$ is the least power of two $\ge C_0H$, and $B=2^qB_0$. The group of scale $B$ consists of the levels inside the circle of radius $r_B\in[B^2,2B^2]$ and, for $B>B_0$, outside the circle of radius $r_{B/2}$. Further $T=C_2B^2$, and $a_0,b_0,w$ are as in Part II §2.
- Core and arms. The sections $l_{\ast}<r_{\ast}$ are the two points where $|k|=K_0B$ (A1 shows there are exactly two). The arms are $y\le l_{\ast}$ and $y\ge r_{\ast}$; the core is $[l_{\ast},r_{\ast}]$. On the core $w_{\ast}(y)=1+\min(|y|,\,y-l_{\ast},\,r_{\ast}-y)$. $A_L,A_R$ are the normalized end amplitudes (limits of $|\psi|$ on the arms) and $A=A_L+A_R$.
- Case I means $\lambda\ge\varepsilon B^2$, and Case II means $\lambda<\varepsilon B^2$.

### A1. Group facts and the order of the constants (item 1a)

*[added in revision 1, after the review of the issue: written by a review agent, expanding solution.md l.54–56 (Part II §1, the groups), l.66–79 and l.89 (Part II §2: T, a₀, b₀, ε, K₀, C₂), l.112 and l.119]*

**Group facts.** Fix $m$, $j$, a group of scale $B$, $\alpha\in I_j$ with $\alpha>0$, and a level $\lambda$ of the group with label $\ell$.

- (G1) $1+|m|+\alpha\le H\le B/C_0$, and $|d|\le2\alpha+|m|\le2B/C_0$.
- (G2) $\lambda<2B^2$. For $B>B_0$, $\lambda>B^2/4$. Negative levels belong to the first group.
- (G3) $B/(4C_0)\le N\le4B$.
- (G4) $\lambda\ge(\ell+1/2)^2-2\alpha-2m_+\alpha$ and $\lambda\ge5/4-4\alpha$. Both bounds hold for every eigenvalue of every compression of $A(\alpha)$ to a subspace of the form domain, with $\ell$ its label.

*Proof.* (G1): $\alpha\in I_j$ gives $(|j|-1)/2\le\alpha\le(|j|+1)/2$. This also holds after the reflection of Part II §2, which maps $I_j$ to $I_{-j-1}$. Also $B\ge B_0\ge C_0H$.

(G2): This is the construction of Part II §1. There the circles have distance at least $cB$ from the spectrum, no level crosses them on $I_j$, and the negative spectrum has modulus at most $CH^2<B_0^2$ for $C_0$ large.

(G4): $A(\alpha)-A_0=\alpha^2\sin^2\theta+2s\alpha\cos\theta-2m\alpha\ge-2\alpha-2m_+\alpha$. Min–max relative to $A_0$ gives the first bound. On a subspace, the $k$-th compressed eigenvalue is at least the $k$-th eigenvalue of $A(\alpha)$, by min–max. For the second bound: the multiplication part of the shifted angular form is $(m+s\cos\theta-\alpha\sin^2\theta)^2/\sin^2\theta+4s\alpha\cos\theta+5/4\ge5/4-4\alpha$ (Part II §1; check A.2), and the derivative part is nonnegative.

(G3): Upper bound. $(\ell+1/2)^2\le\lambda+2(1+|m|)\alpha<2B^2+2H^2\le3B^2$, so $N\le1+\sqrt3B+B/C_0\le4B$. Lower bound in the first group: $\ell\ge\max(|m|,1)$ and $\alpha\ge(|j|-1)/2$ give $N\ge H/2>B_0/(4C_0)$. Lower bound in later groups: upper min–max gives $\lambda\le(\ell+1/2)^2+\alpha^2+2\alpha+2|m|\alpha\le(\ell+1/2)^2+2H^2$. Hence $(\ell+1/2)^2\ge B^2/4-2B^2/C_0^2\ge B^2/8$ and $N\ge B/3$. ∎

**Lemma A1 (order of the constants).** The constants of Part II §2 can be fixed in the following order. Each depends only on those before it.

1. $C_0\ge8$ is the multiplier of Part II §1. It is absolute (§1 allows any sufficiently large multiple). It is used in (G1)–(G4).
2. $\varepsilon:=10^{-4}C_0^{-2}$. It is used in A2 and in Case I below.
3. $K_0:=100$. It is absolute; it depends neither on $\varepsilon$ nor on $C_0$. It is used in (K1)–(K3) below.
4. $C_2\ge3K_0$. It is used in (C1)–(C2) below. It may be enlarged later, for the end construction (R5) of Part II §4 ("by increasing $C_2$"), or so that a given compact set $Y$ of radii lies in $[a_0,b_0]$. This changes nothing in A2–A5, because no inequality there involves $C_2$; in A6–A8 it changes only the final constants. For $Y$, note $a_0\le-\log(C_0C_2/2)$ and $b_0\ge\log(C_0C_2)$, by (G1).
5. The collar: $|y-y_0|\le\log(5/4)$ about the zero $y_0$ of $k$ (when $d<0$), with the subintervals $I_\pm=y_0\pm[0.05,0.2]$ and $\gamma=(\varepsilon/2)^{1/2}B$. The numbers are absolute.
6. $B_{\ast}\ge10^5C_0$. This gives $\varepsilon B^2\ge10^6$, which Case I below uses, and it covers the explicit conditions $B\ge240C_0$ of A2(b) and $\alpha\ge32$ of A2(c). It is also so large that $\gamma\tilde b\ge1$, $1/B\le\tilde b/2$, and the absorption conditions of A4(vii) and A5 hold for $B\ge B_{\ast}$. Those conditions involve only constants that depend on $C_0,\varepsilon,K_0$, so $B_{\ast}$ does not depend on $C_2$.
7. The constant of (R3). It depends on all of the above, including $C_2$ and the finitely many cases $B<B_{\ast}$ of A7.

No item uses a constant that is fixed after it.

*Consequences used below.* Let $B\ge B_{\ast}$.

- (Case I) If $\lambda\ge\varepsilon B^2$, then $0<d_0<2B^2$ and $\varepsilon^2B^4/4\le\mathfrak C\le9B^4$. Indeed $|4\alpha(m-\alpha)|\le4\alpha(\alpha+|m|)\le8B^2/C_0^2=8\cdot10^4\,\varepsilon B^2$ by (G1). With $x=\varepsilon B^2\ge10^6$, $\mathfrak C\ge(x-1/4)^2-8\cdot10^4x\ge x^2/4$. The upper bound follows from $d_0<2B^2$.
- (K1) $|k(y)|\le(B/C_0)(e^y+2+2e^{-y})<K_0B$ for $|y|\le2$. So $[-2,2]$ lies in the core.
- (K2) If $d>0$, then $k_0=\min k=2\alpha+2\sqrt{\alpha d}<B<K_0B$. Thus, for $d>0$, the convex function $k$ takes the value $K_0B$ exactly once on each side of its minimum and never takes $-K_0B$; for $d<0$, the increasing function $k$ takes each value $\pm K_0B$ exactly once. In both cases there are exactly two sections. On each arm $|k|$ is monotone and tends to $\infty$.
- (K3) In Case I, on the arms, $|\vartheta|=\sqrt{\mathfrak C}/(2k^2-d_0)\le3B^2/(2K_0^2B^2-2B^2)\le3/K_0^2\le1/2$. Since $\vartheta$ is a monotone function of $k^2$ on each arm and tends to zero at the end, its total variation on each arm is at most $3/K_0^2$.
- (C1) $|k(a_0)|\ge T-2\alpha-\alpha|d|/T>K_0B$ and $k(b_0)\ge T>K_0B$, so $a_0\le l_{\ast}$ and $r_{\ast}\le b_0$.
- (C2) $|k|\le2T$ on $[a_0,b_0]$, and $w_{\ast}\le w$ on the core.

### A2. Superradiant levels and small levels at large scale (item 1b)

*[added in revision 1, after the review of the issue: written by a review agent, expanding solution.md l.47–52 (Part II §1, the shifted angular potential) and l.112 (Part II §2, "For λ < εB² at large scale…")]*

**Lemma A2.**
- (a) Let $m\ge24$ and $0<\alpha<m/2$ (superradiance, $d<0$). Then every eigenvalue of $A(\alpha)$, and every eigenvalue of every compression of $A(\alpha)$, is at least $m^2/8$.
- (b) Let $B\ge B_{\ast}$. Then every superradiant level of a group of scale $B$ has $\lambda\ge\varepsilon B^2$. This includes first-group levels with $\ell\ll B$: there $\ell\ge m>B/(10C_0)$, and $\lambda\ge m^2/8>B^2/(800C_0^2)\ge\varepsilon B^2$. It is the parameter $m$, not $\ell$, that controls $\lambda$.
- (c) Let $B\ge B_{\ast}$ and $\lambda<\varepsilon B^2$. Then the level belongs to the first group, $d>0$, and $\alpha\ge B/(33C_0)$ (so $\alpha>3000$). Moreover $k_0\ge2\alpha$, $|d_0|\le k_0^2/32$ and $|\mathfrak C|\le k_0^4/256$.

*Proof.* (a) For $0<\alpha<m/2$ and $0<\theta<\pi$ we have $m+s\cos\theta-\alpha\sin^2\theta\ge m/2-1\ge0$. Hence $(m+s\cos\theta-\alpha\sin^2\theta)^2/\sin^2\theta\ge(m/2-1)^2$, and $4s\alpha\cos\theta\ge-4\alpha>-2m$. So the multiplication part of the angular form is at least
```math
\Big(\frac m2-1\Big)^2-2m+\frac54=\frac{m^2}8+\frac{m^2-24m+18}8\ \ge\ \frac{m^2}{8}\qquad(m\ge24),
```
since the roots of $m^2-24m+18$ are $12\pm\sqrt{126}\approx0.78,\ 23.22$. The derivative part is nonnegative. So every Rayleigh quotient, on any subspace, is at least $m^2/8$.

(b) First group. $\alpha\in I_j$ and $\alpha<m/2$ give $|j|\le2\alpha+1<m+1$. So $H<3+2m\le5m$, and $B=B_0<2C_0H<10C_0m$. As $B\ge240C_0$, this gives $m>24$, and (a) applies. Later groups: $\lambda>B^2/4$ by (G2).

(c) By (G2) the level is in the first group. By (b) it is not superradiant, and $\alpha d\ne0$, so $d>0$, that is $m<2\alpha$ and $m_+<2\alpha$. Suppose $\alpha<B/(33C_0)$. By (G3), $\ell+1/2=N-\alpha-1/2\ge B/(4C_0)-B/(33C_0)-1/2\ge0.2B/C_0$. Then (G4) gives
```math
\lambda\ \ge\ (\ell+\tfrac12)^2-2\alpha-4\alpha^2\ \ge\ 0.04\,B^2/C_0^2-4B^2/(1089\,C_0^2)-2B/(33C_0)\ \ge\ 0.03\,B^2/C_0^2\ >\ \varepsilon B^2 ,
```
a contradiction. So $\alpha\ge B/(33C_0)\ge10^5/33$.

Now $k_0=2\alpha+2\sqrt{\alpha d}\ge2\alpha$, and $-4\alpha<d_0<\varepsilon B^2$ by (G4). Thus $|d_0|\le\max(\varepsilon B^2,4\alpha)$. Here $\varepsilon B^2\le10^{-4}(33\alpha)^2<\alpha^2/8\le k_0^2/32$, and $4\alpha\le\alpha^2/8\le k_0^2/32$ because $\alpha\ge32$. Next, $|4\alpha(m-\alpha)|\le k_0^2$: if $m\le\alpha$ it equals $4\alpha(\alpha-m)\le4\alpha(\alpha+d)\le k_0^2$, and if $\alpha<m<2\alpha$ it is at most $4\alpha^2$. Hence $|\mathfrak C|\le k_0^4/1024+k_0^2\le k_0^4/256$, because $k_0\ge2\alpha>19$. ∎

Part II proves the angular lower bound of this case through $\lambda\ge\ell^2/8$ for $\ell\ge16$, which the review and the audit re-derived (§I.6). The route above uses (G4) instead and does not need that bound.

### A3. The arms (item 1c)

*[added in revision 1, after the review of the issue: written by a review agent, expanding solution.md l.89, l.91 and l.93–98 (Part II §2: the arm system, the amplitudes and the flux signs)]*

**Lemma A3.** Assume Case I and $B\ge B_{\ast}$. On each arm, with $v$ and $\psi=|k|^{-1/2}(u,v/\sqrt{\mathfrak C})^t$ as in Part II §2, $h=k-d_0/(2k)$, $b=\sqrt{\mathfrak C}/(2k)$ and $\vartheta=b/h$:

- (a) The system is
```math
\psi'=-is\begin{pmatrix}h&b\\-b&-h\end{pmatrix}\psi+\big(0,\ 2is\,\mathrm{sgn}(k)|k|^{1/2}g/\sqrt{\mathfrak C}\big)^t .
```
- (b) If $\psi$ is homogeneous on an arm interval with end points $y_1,y_2$ (possibly infinite), then $|\psi(y_1)|^2\le3e\,|\psi(y_2)|^2$. **The constant $3e$ does not depend on the length of the arm, nor on $m,\alpha,\ell,B$.**
- (c) If the solution is homogeneous on the whole arm and radiating at its end, then $|\psi|$ has a limit $A_e$ there. On the arm $4J/\mathfrak C=\mathrm{sgn}(k)\,(|\psi_2|^2-|\psi_1|^2)$, and $4J_R/\mathfrak C=sA_R^2$, $4J_L/\mathfrak C=-s\,\mathrm{sgn}(d)A_L^2$.
- (d) At a section, $|u|\le(K_0B)^{1/2}|\psi|$, $|u'|\le CB^{3/2}|\psi|$, and $\sqrt E\le CB^{3/2}|\psi|$, where $E=|u'|^2+(k^2-\lambda)|u|^2$.
- (e) At a unit impulse at $z$ on the arm, $\psi$ jumps by $\big(0,\ 2is\,\mathrm{sgn}(k(z))|k(z)|^{1/2}/\sqrt{\mathfrak C}\big)^t$, of norm at most $(4/\varepsilon)\,q_z$, where $q_z:=B^{-2}|k(z)|^{1/2}$.

*Proof.* (a) Direct differentiation; check A.3 verifies both rows of (120), with the forcing.

(b) Let $H$ be the real matrix in (a), and $P$ the real symmetric matrix with diagonal entries $1$ and off-diagonal entries $\vartheta$. Then $PH=H^tP$ (check A.3). Hence for homogeneous $\psi$, $(\psi^{\ast}P\psi)'=2\vartheta'\,\mathrm{Re}(\bar\psi_1\psi_2)$. Since $|\vartheta|\le1/2$ (A1 (K3)), $(1-|\vartheta|)|\psi|^2\le\psi^{\ast}P\psi\le(1+|\vartheta|)|\psi|^2$, and so $|(\psi^{\ast}P\psi)'|\le2|\vartheta'|\,\psi^{\ast}P\psi$. The total variation of $\vartheta$ on the arm is at most $1/2$. Grönwall gives $|\psi(y_1)|^2\le\frac{3/2}{1/2}e^{2\cdot1/2}|\psi(y_2)|^2=3e|\psi(y_2)|^2$.

(c) $\psi^{\ast}P\psi$ has an integrable logarithmic derivative, so it has a limit at the end; since $\vartheta\to0$, so does $|\psi|^2$. The identity $4kJ=|v|^2-\mathfrak C|u|^2$ (Part II (121); check A.3) equals $|k|\mathfrak C(|\psi_2|^2-|\psi_1|^2)$. The flux signs are those of Part II §2 (display before "To see the signs"); the audit re-derived them, also numerically (§I.6, item 3).

(d) $|u|=|k|^{1/2}|\psi_1|$ and $|v|=|k|^{1/2}\sqrt{\mathfrak C}|\psi_2|\le3B^2(K_0B)^{1/2}|\psi|$. Also $2isku'=v-(d_0-2k^2-isk')u$. At a section $|k|=K_0B$, $|d_0|\le2B^2$, and $|k'|\le(K_0+6)B$, because $(k')^2=(k-2\alpha)^2-4\alpha d$ (check A.3). Hence $|u'|\le(5B^2+2K_0^2B^2+(K_0+6)B)(K_0B)^{1/2}|\psi|/(2K_0B)$, and $\sqrt E\le|u'|+|k||u|$.

(e) $u$ is continuous and $u'$ jumps by one, so $v$ jumps by $2isk(z)$. Use $\sqrt{\mathfrak C}\ge\varepsilon B^2/2$. ∎

### A4. A unit impulse in the core

*[added in revision 1, after the review of the issue: written by a review agent, expanding solution.md l.100, l.102 and l.104–108 (Part II §2, from "For a unit impulse in the core…" to "…an arm observation costs only…")]*

**Lemma A4.** Assume Case I and $B\ge B_{\ast}$. Let $z\in[l_{\ast},r_{\ast}]$, and let $u=K(\cdot,z)$ be the scalar radiating solution with unit derivative jump at $z$ (it exists by A8(a)). Then $A\le CB^{-1/2}w_{\ast}(z)$. Moreover $|u(y)|\le CBw_{\ast}(y)w_{\ast}(z)$ on the core, and $|u(y)|\le C(|k(y)|/B)^{1/2}w_{\ast}(z)$ on the arms.

*Proof.* (i) *Section data.* The solution is homogeneous on each arm. By A3(b)–(d), $|\psi(y_e)|\le(3e)^{1/2}A_e$, so $\sqrt{E(y_e)}\le CB^{3/2}A$ and $|u(y_e)|\le CB^{1/2}A$.

(ii) *Allowed parts.* For (R2) one has (check A.4)
```math
E'=(k^2)'|u|^2+4sk'\,\mathrm{Im}(\bar u'u)+2\,\mathrm{Re}(\bar u'g).
```
Consider the part of the core between a section and the nearest turning point. If $k^2>\lambda$ on the whole core, which is possible only for $d>0$, go instead to the minimum of $k$. On this part $|k|$ decreases inward and $k^2>\lambda$. Write $\tau$ for arclength in the inward direction. Since $4|k'||u'||u|\le2|k'|(k^2-\lambda)^{-1/2}E$, we get $d\sqrt E/d\tau\le|k'|(k^2-\lambda)^{-1/2}\sqrt E+|g|$. The integrating factor is $\exp\int|k'|(k^2-\lambda)^{-1/2}d\tau=\exp\operatorname{arcosh}(K_0B/\sqrt\lambda)\le2K_0/\sqrt\varepsilon$. The impulse changes $\sqrt E$ by at most one. Hence $\sqrt E\le D_1:=C_1(B^{3/2}A+1)$ on all allowed parts of the core, with $C_1=C_1(C_0,\varepsilon,K_0)\ge1$.

(iii) *Forbidden part.* The set $\lbrace k^2<\lambda\rbrace$ meets the core in at most one interval $[p_1,p_2]$, because $k$ is convex and positive for $d>0$ and increasing for $d<0$. Its end points are turning points, where $|u'|\le\sqrt E\le D_1$. Let $f=|u|$; regularize by $(|u|^2+\eta^2)^{1/2}$ and let $\eta\to0$. Then $f''\ge\mathrm{Re}(\bar uu'')/|u|=(\lambda-k^2)f+\mathrm{Re}(\bar ug)/|u|\ge(\lambda-k^2)f-\delta_z$, since $\mathrm{Re}(\bar u\cdot2isk'u)=0$. So on $[p_1,p_2]$, $f'$ is nondecreasing except for a drop of at most one at $z$, and $|f'|\le D_1+1\le2D_1$ there. On the allowed parts $|f'|\le|u'|\le D_1$. Thus $|f'|\le2D_1$ on the whole core.

(iv) *Anchors.* At the sections, $f(y_e)\le CD_1$ by (i). At $0$, put $a=\alpha/B$, $d'=d/B$, $\Lambda=\lambda/B^2$. By (G1) and Case I, $(a,d',\Lambda)$ lies in the compact set $Q=[0,1]\times[-2,2]\times[\varepsilon,2]$. The function $F(y)=(ae^y+2a+d'e^{-y})^2-\Lambda$ does not vanish identically on $[-1,1]$ for any point of $Q$. Otherwise $ae^y+2a+d'e^{-y}$ would be a nonzero constant, which forces $a=d'=0$, and then the constant is $2a=0$. So $\sup_{[-1,1]}|F|$, which is continuous on $Q$, is at least some $c_1(\varepsilon)>0$, and $|\partial_yF|$ is bounded on $[-1,1]\times Q$. Hence there is an interval $J_0\subset[-1,1]$ of length $\ell_1(\varepsilon)>0$ on which $|k^2-\lambda|\ge c_1B^2/2$, with a fixed sign. By (K1), $J_0$ lies in the core.
- If $k^2-\lambda\ge c_1B^2/2$ on $J_0$, then $(k^2-\lambda)f^2\le E\le D_1^2$ gives $f\le CD_1/B$ there.
- If $\lambda-k^2\ge c_1B^2/2$ on $J_0=[j_1,j_2]$, then integrating the inequality of (iii) gives $(c_1B^2/2)\int_{J_0}f\le f'(j_2)-f'(j_1)+1\le5D_1$, so $\min_{J_0}f\le CD_1/B^2$.

In both cases the slope bound gives $f(0)\le CD_1$.

(v) *Values and slopes.* Start from the nearest of $l_{\ast},0,r_{\ast}$. This gives $f(y)\le CD_1+2D_1\min(|y|,y-l_{\ast},r_{\ast}-y)\le CD_1w_{\ast}(y)$. On the core $|V|\le k^2+\lambda+2|k'|\le CB^2$, and $w_{\ast}$ changes by at most a factor two over length $1/B$. Integrated Taylor on a core segment of length $1/B$, crossing the unit derivative jump at most once, gives $|u'(y)|\le CBD_1w_{\ast}(y)+1$.

(vi) *The jump of the current.* At a derivative jump $g$ the current jumps by $2k\,\mathrm{Re}(\bar u'_{\rm av}g)-s(d_0-2k^2)\mathrm{Im}(\bar ug)-k'\mathrm{Re}(\bar ug)$, where $u'_{\rm av}$ is the average of the two traces (check A.3). On the core $|k|\le K_0B$, $|k'|\le CB$ and $|d_0|\le2B^2$. With (v) and $\mathfrak C\ge\varepsilon^2B^4/4$ this gives
```math
|\Delta J|/\mathfrak C\le C\big(B^{-2}D_1w_{\ast}(z)+B^{-3}\big).
```

(vii) *Closing the estimate.* $J$ is constant on each side of $z$. Its values are the end currents $J_L$ (left of $z$) and $J_R$, so $\Delta J=J_R-J_L$. Use the signs of A3(c).
- *Opposite signs* ($d>0$): $4\Delta J/\mathfrak C=s(A_R^2+A_L^2)$, so $A^2\le2(A_L^2+A_R^2)=8|\Delta J|/\mathfrak C$.
- *Equal signs* ($d<0$): $4\Delta J/\mathfrak C=s(A_R^2-A_L^2)$, which controls only the difference. Here $k$ has a zero $y_0$, and $k(y_0+v)=k'(y_0)\sinh v+2\alpha(1-\cosh v)$ with $0<k'(y_0)=(4\alpha(m-\alpha))^{1/2}\le m$ (check A.4). For $|v|\le\log(5/4)$ this gives $|k|\le m(|\sinh v|+\cosh v-1)\le m/4$.
  - If $m\ge24$, then $\lambda\ge m^2/8\ge2k^2$ by A2(a).
  - If $m<24$, the level is not in the first group (proof of A2(b)), so $\lambda>B^2/4>72>2k^2$.
  
  Either way $\lambda-k^2\ge\lambda/2\ge\gamma^2:=\varepsilon B^2/2$ on the collar, which lies in the core by (K1)–(K2). The disjoint intervals $I_\pm=y_0\pm[0.05,0.2]$ have half-width $\tilde b=0.075$ and centres $\tilde y_\pm=y_0\pm0.125$. At least one of them, call it $I$, does not contain $z$. On $I$, $f''\ge\gamma^2f$, and $|f'|\le2D_1$ at both end points. The comparison function
  ```math
  h(y)=\frac{2D_1\cosh(\gamma(y-\tilde y))}{\gamma\sinh(\gamma\tilde b)}
  ```
  satisfies $h''=\gamma^2h$ and $h'=\pm2D_1$ at $\tilde y\pm\tilde b$. Put $\varphi=f-h$. Then $\int_I\varphi''\varphi_+\ge\gamma^2\int_I\varphi_+^2$. After integration by parts the boundary terms are nonpositive, so $\varphi_+=0$ and $f\le h$ on $I$. On the middle half of $I$, $h\le D_1/(\gamma\sinh(\gamma\tilde b/2))\le4D_1e^{-\gamma\tilde b/2}/\gamma$ (as $\gamma\tilde b\ge1$). Taylor's formula on length $1/B\le\tilde b/2$ gives $|u'(\tilde y)|\le CD_1e^{-\gamma\tilde b/2}$. On the collar $|k|,|k'|,|k''|\le2B$ and $|d_0|+2k^2\le3B^2$. Inserting the two bounds in all terms of $J$ gives $|J(\tilde y)|\le CBD_1^2e^{-\gamma\tilde b}$, that is $|J(\tilde y)|/\mathfrak C\le CB^{-3}D_1^2e^{-\gamma\tilde b}$.

  Since $I$ lies on one side of $z$, $J(\tilde y)$ is the current on that side. It is **the end current at the end beyond $\tilde y$, away from the impulse**; this is the wording the audit corrected (§I.0). That end amplitude squared is $4|J(\tilde y)|/\mathfrak C$, and the other one is at most $4(|J(\tilde y)|+|\Delta J|)/\mathfrak C$.

In both cases
```math
A^2\ \le\ C\big(B^{-2}D_1w_{\ast}(z)+B^{-3}\big)+CB^{-3}D_1^2e^{-\gamma\tilde b}.
```
Insert $D_1=C_1(B^{3/2}A+1)$, so that $B^{-3}D_1^2\le2C_1^2(A^2+B^{-3})$. Take $B_{\ast}$ so large that $2CC_1^2e^{-\gamma\tilde b}\le1/2$ for $B\ge B_{\ast}$. This gives $A^2\le C(B^{-1/2}w_{\ast}A+B^{-2}w_{\ast}+B^{-3})$. Young's inequality on the first term gives $A\le CB^{-1/2}w_{\ast}(z)$, and then $D_1\le CBw_{\ast}(z)$. Now (v) gives the core bound. On an arm, A3(b) gives $|u(y)|=|k(y)|^{1/2}|\psi_1(y)|\le(3e)^{1/2}|k(y)|^{1/2}A_e$. ∎

### A5. A unit impulse on an arm (item 1c)

*[added in revision 1, after the review of the issue: written by a review agent, expanding solution.md l.110 (Part II §2, "For a unit arm source set q=…"), with the run's own version quoted from sharper_estimates.md l.600]*

The run wrote this step out once, for its sharper bound (400). That bound is not included and not claimed; $\mathfrak C$ there is the constant $\mathfrak C$ here, and $q$ is $q_z$. Verbatim (sharper_estimates.md, line 600, in §43.1):

> Now place the impulse at $z$ on either arm. In $\psi$ its jump has norm $2\sqrt{|k(z)|}/\sqrt{\mathfrak C}\lesssim q$, where $q=B^{-2}\sqrt{|k(z)|}$. At either section the difference from the pure end wave of the same end amplitude is $O(q)$ in $\psi$ by the arm symmetrizer. Its normalized quadratic flux changes by $O((A+q)q)$. The core is homogeneous, with energy and slope scale $D_1=CB^{3/2}(A+q)$ from the two sections. For opposite flux signs this gives $A^2\lesssim(A+q)q$ by conservation there. For equal signs, the same forbidden-collar comparison with *zero* source in the core gives the additional $O(e^{-cB}(A+q)^2)$ term. Thus $A\lesssim q$. At every arm observation this yields $|u(y)|\lesssim\sqrt{|k(y)|}\,q$, exactly the two-arm bound in (400). Core observations follow by radial symmetry of the ordered scalar Green kernel. Approximation from either side and continuity allow a source or observation on a natural section.

**Lemma A5.** Assume Case I and $B\ge B_{\ast}$, and let $z$ lie on an arm. Then $A\le Cq_z$. Moreover
```math
|u(y)|\le CB^{-2}|k(y)k(z)|^{1/2}\ \ (y\ \text{on an arm}),\qquad |u(y)|\le C(|k(z)|/B)^{1/2}w_{\ast}(y)\ \ (y\ \text{in the core}).
```

*Proof.* Let $z>r_{\ast}$; the left arm is symmetric. Let $\Psi$ be the homogeneous solution that equals $u$ on $(z,\infty)$. It radiates at the right end with amplitude $A_R$, and $|\Psi|\le(3e)^{1/2}A_R$ on $[r_{\ast},\infty)$ by A3(b). On $[r_{\ast},z)$, $u-\Psi$ is homogeneous with jump $-\Delta\psi$ at $z$. So by A3(b),(e), $|\psi-\Psi|\le(3e)^{1/2}(4/\varepsilon)q_z$ there.

The current of $u$ on $(-\infty,z)$ is $J_L$, and the current of $\Psi$ is $J_R$. At $r_{\ast}$, where $k>0$, A3(c) gives $4J_L/\mathfrak C=|\psi_2|^2-|\psi_1|^2$ and $4J_R/\mathfrak C=|\Psi_2|^2-|\Psi_1|^2$. Hence $4|J_L-J_R|/\mathfrak C\le2|\psi-\Psi|(|\psi|+|\Psi|)\le Cq_z(A+q_z)$.
- If $d>0$: $4(J_L-J_R)/\mathfrak C=-s(A_L^2+A_R^2)$, so $A_L^2+A_R^2\le Cq_z(A+q_z)$.
- If $d<0$: the core is source-free, and its section data satisfy $|\psi(r_{\ast})|\le C(A+q_z)$ and $|\psi(l_{\ast})|\le CA$. So A4(ii)–(v) hold with $D_1'=CB^{3/2}(A+q_z)$ and no impulse term. A4(vii), with either collar subinterval, gives $A_L^2=4|J_L|/\mathfrak C\le CB^{-3}D_1'^2e^{-\gamma\tilde b}=C(A+q_z)^2e^{-\gamma\tilde b}$. Also $A_R^2=4|J_R|/\mathfrak C\le A_L^2+Cq_z(A+q_z)$.

In both cases $A^2\le C[q_z(A+q_z)+e^{-\gamma\tilde b}(A+q_z)^2]$, and for $B\ge B_{\ast}$ this gives $A\le Cq_z$.

*Observations.* On the left arm $|\psi|\le(3e)^{1/2}A_L$. On $[r_{\ast},z]$, $|\psi|\le|\Psi|+Cq_z$. Beyond $z$, $\psi=\Psi$. So $|\psi|\le Cq_z$ on both arms, and $|u(y)|=|k(y)|^{1/2}|\psi_1(y)|\le Cq_z|k(y)|^{1/2}$. In the core, A4(iv)–(v) with $D_1'$ give $|u(y)|\le CD_1'w_{\ast}(y)\le CB^{3/2}q_zw_{\ast}(y)=C(|k(z)|/B)^{1/2}w_{\ast}(y)$. A source or an observation exactly on a section follows by continuity. ∎

Part II and the quoted passage obtain core observations "by radial symmetry". The direct argument above does not need it.

### A6. The small-level case λ < εB²

*[added in revision 1, after the review of the issue: written by a review agent, expanding solution.md l.112–117 (Part II §2, last paragraph before "At bounded B") and (448) of sharper §50.1, which Part II reproduces]*

**Lemma A6.** Let $B\ge B_{\ast}$ and $\lambda<\varepsilon B^2$. Then on $[a_0,b_0]^2$, $|K|\le C(C_0,C_2)$ and $T^{-1}|\partial_yK|\le C(C_0,C_2)$.

*Proof.* By A2(c), the hypotheses of (448) hold with room: $d>0$, $k_0\ge1$, $|d_0|\le k_0^2/8$, $|\mathfrak C|\le k_0^4/256$. (448) gives $|K|\le37\sqrt{k(y)k(z)}/k_0^2$ and $|\partial_yK|\le60\,k(y)\sqrt{k(y)k(z)}/k_0^2$. On $[a_0,b_0]$, $0<k\le2T$ by A1 (C2), and $k_0\ge2\alpha\ge2B/(33C_0)$. Hence $|K|\le74T/k_0^2\le74C_2(33C_0)^2/4$ and $T^{-1}|\partial_yK|\le240T/k_0^2\le C$. ∎

### A7. Bounded scale

*[added in revision 1, after the review of the issue: written by a review agent, expanding solution.md l.119 (Part II §2, "At bounded B, real nonthreshold mode stability…") and l.160 (Part II §3, "For the extended real kernel…")]*

**Lemma A7.** For $B<B_{\ast}$, (R3) holds with a constant that depends on $C_0$, $C_2$ and $B_{\ast}$.

*Proof.* Since $B\ge C_0H$, the condition $B<B_{\ast}$ leaves finitely many $(m,j)$ and finitely many dyadic $B$. Every group is finite-dimensional. Fix one, and $s$. At real $\alpha$ the group matrix is Hermitian, and by A8(b) it suffices to bound the scalar kernels $K(y,y';\alpha,\lambda_k(\alpha))$ at its eigenvalues. The ordered eigenvalues are Lipschitz in $\alpha$ by Weyl's inequality.

The parameter set is not compact, because $[a_0,b_0]$ grows as $d\to0$ or $\alpha\to0$ (the audit's remark, §I.0). The thresholds are handled separately.
- For $|\alpha-\zeta|\le\delta_1$, with $\zeta\in\lbrace0,m/2\rbrace$, Lemma B5 gives the bound $Cw(y)w(y')$ for each of the finitely many level branches, each with its own index $\mu$.
- On the rest of $\bar I_j$, $|\alpha|$ and $|d|$ are bounded below. So $[a_0,b_0]$ stays in a fixed compact interval, and the pairs $(\alpha,\lambda_k(\alpha))$ stay in a compact set $\Lambda$ of real parameters with $\alpha\notin\lbrace0,m/2\rbrace$. The two radiating end columns depend continuously on $(\alpha,\lambda)\in\Lambda$, by (R5) and finite-interval ODE dependence. Their Wronskian does not vanish: a zero would give a nontrivial outgoing solution of the homogeneous radial equation at a real frequency $\alpha\ne0$, $\alpha\ne m/2$ (the extremal superradiant threshold $m\omega_+$ in these units) with a real radial parameter. Teixeira da Costa's Theorem 4.1 excludes this for every real value of the parameter (their Definition 2.1, items 4–5, and their remark after Theorem 4.2). Part II §3 identifies that parameter as $A_s=\lambda-(s+1/2)^2-\alpha^2+2m\alpha$, which is real. So the kernel and its first derivatives are continuous on $\Lambda\times[a_0,b_0]^2$, hence bounded, and $w\ge1$. ∎

### A8. Assembly of (R3); derivatives; independence of m

*[added in revision 1, after the review of the issue: written by a review agent, expanding solution.md l.110 (last two sentences) and l.119 (Part II §2)]*

**Lemma A8.**
- (a) *Existence.* For $B\ge B_{\ast}$ in Case I, a radiating solution without source vanishes. Indeed A4 with $\Delta J=0$ and no impulse gives $A=0$ for opposite signs, and $A^2\le Ce^{-\gamma\tilde b}A^2$ for equal signs. So $\psi\equiv0$ on the arms by A3(b), and $u\equiv0$. Hence the Wronskian of the two radiating columns is nonzero and $K$ exists. In Case II, (448) constructs the unique outgoing solution. For $B<B_{\ast}$, use A7.
- (b) *Group bound.* At real $\alpha$, $A(\alpha)$ restricted to the group range is Hermitian. With its spectral decomposition $\sum\lambda\,\Pi_\lambda$, the group kernel is $\sum K(\cdot,\cdot;\alpha,\lambda)\Pi_\lambda$, because the radial operators commute with the angular matrix. Its operator norm is therefore the largest scalar value, and the same holds for each derivative entry.
- (c) *Symmetry.* $K(y,y')=H_L(y_<)H_R(y_>)/\mathrm{Wr}(H_L,H_R)$ is symmetric in $(y,y')$.
- (d) *Derivatives.* On $[a_0,b_0]$, $|V|\le k^2+\lambda+2|k'|\le CT^2$, since $|k|\le2T$, $|k'|\le3T$ and $\lambda<T$. For $y\in[a_0,b_0]$, take a segment $S\subset[a_0,b_0]$ of length $h=c/T$ with end point $y$. The weight $w$ changes by at most a factor two on $S$. For $u=K(\cdot,y')$, integrated Taylor on $S$, with a derivative jump of size one if $y'\in S$, gives $|u'(y)|\le2\sup_S|u|/h+h\,CT^2\sup_S|u|+1$. So $T^{-1}|\partial_yK|\le C\sup|K|+T^{-1}$. By (c) the same bound holds for $\partial_{y'}$. As a function of $y$, $G=\partial_{y'}K(\cdot,y')$ solves the homogeneous equation off $y'$. It has a value jump $-1$ at $y'$ and a continuous derivative, from the product formula in (c). The same Taylor argument gives $T^{-1}|\partial_yG|\le C(\sup_S|G|+1)$. Hence every entry of (R3) is bounded by $C\sup|K|$ plus lower-order terms.
- (e) *(R3) and independence of m.* On $[a_0,b_0]^2$ the bounds are as follows.
  - Core–core: A4 gives $CBw_{\ast}w_{\ast}\le CBww'$.
  - Arm–core and core–arm: A4 and A5 give $C(|k|/B)^{1/2}w_{\ast}\le C(2C_2B)^{1/2}w\le CBww'$.
  - Arm–arm: A5 gives $CB^{-2}\cdot2T=2CC_2\le CBww'$.
  - Case II: A6. $B<B_{\ast}$: A7.

  So (R3) holds in value, and by (d) for all four entries. All constants depend only on $C_0,\varepsilon,K_0,C_2,B_{\ast}$, and none on $m$, $j$, $\alpha$, $\ell$ or $B$. In particular the arm estimates hold up to $|k|=2T$ with the transfer constant $3e$ of A3(b). That constant depends on the total variation of $\vartheta$, not on the length of the arm, which grows like $\log B$.

### A9. A per-level version

*[added in revision 1, after the review of the issue: written by a review agent, expanding solution.md l.164 (Part II §3, "On the real line the large-index proof of (R3) applies uniformly to these trial spaces")]*

**Lemma A9.** Let $\lambda$ be the $k$-th eigenvalue of $A(\alpha)$, or of its compression to a subspace $V$ of the form domain ($k\le\dim V$), with label $\ell$ and $N=1+\ell+|\alpha|$. Assume $\lambda\le10N^2$; this holds for physical levels and for the synchronous compressions of C1, see C1(b). Then there are absolute constants $\varepsilon'$ and $N_{\ast}$ such that for $N\ge N_{\ast}$ and any $C_2\ge3K_0$ the scalar kernel $K(\cdot,\cdot;\alpha,\lambda)$ satisfies (R3) with $B$ replaced by $N$ and $T=C_2N^2$, with a constant $C$ that depends only on $C_2$.

*Proof.* Proofs A3–A6 and A8 use the group only through three facts:
- (P1) $\alpha\le N$, $|m|\le\ell\le N$ and $|d|\le2N$;
- (P2) $\lambda\le10N^2$ together with the two bounds of (G4);
- (P3) A2(a).

These facts hold here. Fix $K_0=100$ and $\varepsilon'=1/800$, and let $N_{\ast}\ge10^4$ be so large that the absorption conditions of A4(vii) and A5 hold with $\varepsilon'$ in place of $\varepsilon$ (as for $B_{\ast}$ in A1, item 6). Like $B_{\ast}$, it depends only on these fixed constants.
- *Case I* ($\lambda\ge\varepsilon'N^2$): $\varepsilon'^2N^4/4\le\mathfrak C\le121N^4$, because $|4\alpha(m-\alpha)|\le8N^2$.
- *Superradiant levels are in Case I.*
  - If $\ell\ge2m$, then $\lambda\ge(\ell+1/2)^2-m-m^2\ge3\ell^2/4\ge N^2/3$.
  - If $\ell<2m$ and $m\ge24$, then $\lambda\ge m^2/8\ge N^2/72$, because $N\le3m$.
  - If $m<24$, then $\ell>N-13$ and $\lambda\ge(N-13)^2-600\ge N^2/72$.
- *The collar.* $\lambda-k^2\ge\lambda/2$ as in A4(vii); for $m<24$ use $k^2<36\le\lambda/2$.
- *Case II* ($\lambda<\varepsilon'N^2$): $d>0$. If $\alpha<N/10$, then $\ell+1/2>0.9N-1/2$ and $\lambda\ge0.7N^2$, a contradiction. So $\alpha\ge N/10\ge1000$, $k_0\ge N/5$, $|d_0|\le\max(\varepsilon'N^2,4\alpha)\le k_0^2/32$ and $|\mathfrak C|\le k_0^4/256$, and A6 applies.
- *The anchor.* $(\alpha/N,d/N,\lambda/N^2)\in[0,1]\times[-2,2]\times[\varepsilon',10]$.
- *The arms.* $|k|\le(e^y+2+2e^{-y})N<K_0N$ on $[-2,2]$, $k_0<5N<K_0N$, and $|\vartheta|\le11/(2K_0^2-11)<1/2$.

With these replacements the proofs go through unchanged. ∎

### B0. Step (B): setting for B1–B5

*[added in revision 1, after the review of the issue: written by a review agent; the setting is that of solution.md l.123–128 (Part II §3, first paragraph)]*

**Setting.** By reflection $m\ge0$. Fix $s=\pm1$, a threshold $\zeta\in\lbrace0,m/2\rbrace$, and a level branch $\lambda(z)$ with $|\lambda(z)-\lambda(\zeta)|\le\Lambda_1|z-\zeta|$. Either $z$ ranges over the closed upper half-disk $\lbrace|z-\zeta|\le\delta_1,\ \mathrm{Im}\,z\ge0\rbrace$ and $\lambda$ is a holomorphic scalar branch, or $z$ is real and $\lambda$ is a real Lipschitz function. Put $\mu^2=\lambda(\zeta)-4\zeta^2$ with $\mu\ge0$ or $\mu=i\nu$, $\nu>0$. Further $D=z(2z-m)$, $L=|\log|D||$, $t_R=zx$ and $t_L=(2z-m)/x$, so $\arg t_e\in[0,\pi]$ on the fixed rays $x>0$. Then $|z-\zeta|\le C\sqrt{|D|}$, and $|z-\zeta|\le C|D|$ if $m>0$.

In B1–B5, $C$ depends on $(m,s,\zeta,\Lambda_1,\delta_1)$ and $\mu$. For $\mu>0$ it is uniform for $\mu$ in compact subsets of $(0,\infty)$ in B1–B3, and of $(1/2,\infty)$ in B4(a). This uniformity is what C1 needs.

**End equations.** At end $e$, $\partial_y=e\,t_e\partial_{t_e}$, $k=t+2z+D/t$ and $k'=e(t-D/t)$ (check B.1). So homogeneous (R2) reads $(t\partial_t)^2u+P(t)u=0$, with
```math
P(t)=(t+2z+D/t)^2+2ies(t-D/t)-\lambda(z),\qquad P_0(t)=(t+2\zeta)^2+2iest-\lambda(\zeta)=-\mu^2+(4\zeta+2ies)t+t^2 .
```

### B1. The closed-sector error E∗ (item 2a)

*[added in revision 1, after the review of the issue: written by a review agent, expanding solution.md l.130–134 (Part II §3, "On √|D_z| ≤ |t| ≤ 1, inserting the exact potential…")]*

**Lemma B1.** On every ray with $\sqrt{|D|}\le|t|\le1$,
```math
P-P_0=\big(2(z-\zeta)+D/t\big)\big(2t+2z+2\zeta+D/t\big)-2iesD/t-\big(\lambda(z)-\lambda(\zeta)\big)
```
(check B.1). Hence $|P-P_0|\le C(|z-\zeta|+|D|/|t|)$, and
```math
E_{\ast}:=\int_{\sqrt{|D|}}^{1}|P-P_0|\,\frac{dr}{r}\ \le\ C\big(|z-\zeta|(1+L)+\sqrt{|D|}\big)\ \le\ C\sqrt{|D|}\,(1+L),
```
using $\int_{\sqrt{|D|}}^1|D|r^{-2}dr=\sqrt{|D|}-|D|$. This is Part II's $E_{\ast}$. In particular $E_{\ast}(1+L)^j\to0$ for every $j$.

### B2. End data at |t| = 1

*[added in revision 1, after the review of the issue: written by a review agent, expanding solution.md l.123–128 (Part II §3, first paragraph) and the end construction (R5), solution.md l.286–300 (Part II §4)]*

**Lemma B2.** Let $H_e^{\rm ex}$ be the outgoing column of the exact end equation constructed by (R5), with $p=\rho=1$ and $l=t_e$, normalized by $h_1(t)=t^{-1/2-es}e^{i(t+2z\log t-D/t)}$. Let $H_e$ be the same construction for the model ($z=\zeta$, $D=0$, $\lambda=\lambda(\zeta)$).
- (a) $H_e(t)=(-2i)^{-\kappa_e}t^{-1/2}W_{\kappa_e,\mu}(-2it)$ with $\kappa_e=2i\zeta-es$.
- (b) On every ray $0\le\arg t\le\pi$, at $|t|=1$: $|H^{\rm ex}_e-H_e|+|t\partial_t(H^{\rm ex}_e-H_e)|\le\delta_0\le C(|z-\zeta|+|D|)\le C\sqrt{|D|}$.

*Proof.* (a) $u=\xi^{-1/2}f(\xi)$, with $f$ a solution of Whittaker's equation and $\xi=-2it$, solves the model equation (check B.1). For $0\le\arg t\le\pi$ we have $|\mathrm{ph}\,\xi|\le\pi/2$, so DLMF 13.14.21 gives $(-2i)^{-\kappa}t^{-1/2}W_{\kappa,\mu}(-2it)=t^{-1/2-es}e^{i(t+2\zeta\log t)}(1+o(1))$. Its $t$-derivative has the differentiated asymptotics, by Cauchy's formula in a slightly smaller sector. The (R5) column has the same leading term, with its differentiated remainder (Part II §4). On the vertical line $t_0+iu$, $u\to\infty$, both decay like $|t|^{C}e^{-u}$, so their Wronskian, which is constant in $t\partial_t$, tends to zero. They are therefore proportional, and the leading terms show that they are equal.

(b) For base points $|t_0|=T_0$ with $T_0$ large, the (R5) integral operator on $t_0+iu$, $u\ge0$, is a contraction. At bounded parameters the coupling in (R5) is $O(|l|^{-2})$ in $dl$, so the operator norm is $O(1/T_0)$. This holds uniformly for $\arg t_0\in[0,\pi]$, since $|t_0+iu|\ge(|t_0|+u)/\sqrt2$, and for the parameters $(\beta,D,\lambda)=(2z,D,\lambda(z))$ in a fixed polydisk about $(2\zeta,0,\lambda(\zeta))$ (Part II §4). The fixed point is a uniform limit of iterates that are holomorphic in the parameters, so it is holomorphic. By Cauchy's estimate it is Lipschitz on a smaller polydisk, and so is $h_1$ at $|t|=T_0$. Hence at $|t|=T_0$ the exact and model data differ by $C(|z-\zeta|+|D|+|\lambda(z)-\lambda(\zeta)|)$. Then propagate along the ray to $|t|=1$. There $|P-P_0|\le C(|z-\zeta|+|D|)$ on $1\le|t|\le T_0$, by the identity of B1, and Grönwall on this fixed interval gives (b). ∎

### B3. Propagation to the matching point; the double root (item 2a)

*[added in revision 1, after the review of the issue: written by a review agent, expanding solution.md l.135 (Part II §3, "The limiting inward propagator…")]*

**Lemma B3.** Put $v=-\log|t|\in[0,L/2]$ on a ray and $X=(u,\,t\partial_tu)^t$. Then $\partial_vX=M(v)X$, where $M$ has first row $(0,-1)$ and second row $(P,0)$. Let $\Phi_0(v,v')$ be the propagator of the model system, with $P_0$ in place of $P$.
- (a) For $0\le v'\le v$: $\Vert \Phi_0(v,v')\Vert \le Ce^{\mu(v-v')}$ if $\mu>0$; $\Vert \Phi_0(v,v')\Vert \le C$ if $\mu=i\nu$; $\Vert \Phi_0(v,v')\Vert \le C(1+v-v')$ if $\mu=0$.
- (b) Let $X$ solve the exact system and $X_0$ the model system, with $|X(0)-X_0(0)|\le\delta_0$ and $|X_0(0)|\le1$, and assume $(1+L)E_{\ast}\le1$. Then for $0\le v\le L/2$,
```math
|X(v)-X_0(v)|\ \le\ \begin{cases}C(\delta_0+E_{\ast})\,e^{\mu v}, & \mu>0,\\ C(\delta_0+E_{\ast}), & \mu=i\nu,\\ C(1+v)\,\delta_0+C(1+v)(1+L)\,E_{\ast}, & \mu=0.\end{cases}
```
At the matching point of the double root, $v=L/2$, the error in value and in log derivative is therefore at most $C(1+L)\delta_0+C(1+L)^2E_{\ast}\le C\sqrt{|D|}(1+L)^3$. This is one logarithm better than the $O(E_{\ast}(1+L)^3)$ of Part II, which holds a fortiori. The same bounds hold for a second solution with any prescribed bounded data at $|t|=1$.

*Proof.* (a) The constant part $M_\mu$, with rows $(0,-1)$ and $(-\mu^2,0)$, has $\Vert e^{vM_\mu}\Vert \le C_\mu e^{\mu v}$ for $\mu>0$ (eigenvalues $\pm\mu$, with a diagonalizer whose condition number is at most $C(\mu+\mu^{-1})$); $\Vert e^{vM_\mu}\Vert \le C_\nu$ for $\mu=i\nu$; and $e^{vM_0}=I+vM_0$. The model remainder is $|P_0+\mu^2|\le Ce^{-v}$. For $\mu=0$, divide the Duhamel inequality by $1+v-v'$ and use $(1+v-w)(1+w-v')/(1+v-v')\le1+w-v'$ and $\int_0^\infty(1+w)e^{-w}dw=2$ (check B.3). Grönwall gives the bound; the other cases are the same with the weights $e^{\mu(v-v')}$ and $1$.

(b) $\Delta=X-X_0$ satisfies $\Delta(v)=\Phi_0(v,0)\Delta(0)+\int_0^v\Phi_0(v,w)R(w)(X_0+\Delta)(w)\,dw$, with $\Vert R(w)\Vert =\rho(w):=|P-P_0|$ and $\int_0^{L/2}\rho=E_{\ast}$. For $\mu=0$, $|X_0(w)|\le C(1+w)$. Using $(1+v-w)\le1+v$ and $1+w\le1+v$, the function $\psi(v)=|\Delta(v)|/(1+v)$ satisfies
```math
\psi(v)\le C\delta_0+C(1+v)E_{\ast}+C\int_0^v\rho(w)(1+w)\psi(w)\,dw .
```
Grönwall gives $\psi\le C(\delta_0+(1+L)E_{\ast})\exp(C(1+L)E_{\ast})$. For $\mu>0$ apply the same argument to $e^{-\mu v}|\Delta|$, and for $\mu=i\nu$ to $|\Delta|$. ∎

A numerical test of (b) at the double root (check B.3): the exact and model systems were integrated from $|t|=1$ to $|t|=\sqrt{|D|}$, for $|D|$ from $10^{-4}$ to $10^{-12}$ in 180 cases. The ratio error$/(E_{\ast}(1+L)^2)$ stays below 4.4 and does not grow as $|D|\to0$.

### B4. The Wronskian at the matching point (item 2a)

*[added in revision 1, after the review of the issue: written by a review agent, expanding solution.md l.137–158 (Part II §3, the three leading terms, and "These formulas follow by taking the determinant…")]*

**Lemma B4.** At the radius where $|t_L|=|t_R|=\sqrt{|D|}$, let $\mathrm{Wr}=\mathrm{Wr}(H_L^{\rm ex},H_R^{\rm ex})$ and $\mathcal L=\log z+\log(2z-m)$ (upper determinations, so that $\log t_L+\log t_R=\mathcal L$).
- (a) If $\mu>0$: $\mathrm{Wr}=-2\mu C_LC_Re^{-\mu\mathcal L}(1+o(1))$ with $C_e=(-2i)^{1/2-\mu-\kappa_e}\Gamma(2\mu)/\Gamma(1/2+\mu-\kappa_e)$. The $o(1)$ is $O(\sqrt{|D|}+\delta_0+E_{\ast})$, uniformly for $\mu$ in compact subsets of $(1/2,\infty)$.
- (b) If $\mu=0$ (possible only at $\zeta=m/2>0$):
```math
\mathrm{Wr}=b_Lb_R\mathcal L+a_Lb_R+b_La_R+O\big((1+L)^3(\delta_0+E_{\ast})+\sqrt{|D|}(1+L)^2\big),\qquad b_e=-\frac{(-2i)^{1/2-\kappa_e}}{\Gamma(1/2-\kappa_e)}\ne0 ,
```
and $|\mathrm{Wr}|\ge c(1+L)$ for $|D|$ small. The error, even multiplied by one more factor $1+L$, tends to zero, since $\delta_0+E_{\ast}\le C\sqrt{|D|}(1+L)$.
- (c) If $\mu=i\nu$: $\mathrm{Wr}=2i\nu(A_LA_Re^{i\nu\mathcal L}-B_LB_Re^{-i\nu\mathcal L})+O(\sqrt{|D|}+\delta_0+E_{\ast})$, with $A_e,B_e$ as in Part II §3.

*Proof.* *Model expansions at small $t$.* The model equation has the regular singular point $t=0$ with indices $\pm\mu$. For $\mu\ge0$, $p_\mu(t)=t^\mu\sum_ja_jt^j$, $a_0=1$, with $j(j+2\mu)a_j=-(4\zeta+2ies)a_{j-1}-a_{j-2}$, converges with $p_\mu=t^\mu(1+O(t))$ and $t\partial_t(t^{-\mu}p_\mu)=O(t)$, uniformly for $\mu\ge0$ and $|t|\le1$. A second solution is $q_\mu=2\mu\,p_\mu\int_t^{t_0}p_\mu^{-2}dr/r$, with the integral taken along the ray. It satisfies $p_\mu\,t\partial_tq_\mu-q_\mu\,t\partial_tp_\mu=-2\mu$ (check C.1).
- For $\mu>0$: $q_\mu=t^{-\mu}(1+o(1))$ and $t\partial_tq_\mu=-\mu t^{-\mu}(1+o(1))$. For $2\mu>1$ the error is $O(t)$ uniformly on compact $\mu$-sets: bound $\int_t^{t_0}r^{-2\mu}dr\le C|t|^{1-2\mu}/(2\mu-1)$. For $0<2\mu\le1$ the error is $O(t^{2\mu}(1+|\log t|))$. Write $H_e=a_eq_\mu+b_ep_\mu$. As $t\to0$ along a ray, $t^\mu H_e\to a_e$, so DLMF 13.14.15–13.14.18 give $a_e=C_e$, including when $2\mu$ is an integer. (In the exceptional case of 13.14.15, $1/2-\kappa-\mu=-n$, that formula gives the same coefficient.) At zero frequency $\mu\ge3/2$, for physical levels and by C1(c) for compressed ones, so $1/2+\mu-\kappa_e=1/2+\mu+es\ge1$ and $C_e\ne0$. At $\zeta=m/2>0$ it is not a pole, since $\mathrm{Im}\,\kappa_e=m\ne0$. The coefficient $b_e=-\mathrm{Wr}_t(H_e,q_\mu)/(2\mu)$, evaluated at a fixed $t_0$, is continuous in $\mu$, because $W_{\kappa,\mu}$ is entire in $\mu$ (DLMF 13.14 (ii)). Hence $H_e=C_et^{-\mu}(1+O(t))$ and $t\partial_tH_e=-\mu C_et^{-\mu}(1+O(t))$, uniformly for $\mu$ in compact subsets of $(1/2,\infty)$. This is the uniformity of the leading vector across integer root differences that the audit asked for; see also the quotation in C1.
- For $\mu=0$: in the same way $H_e=b_e\log t+a_e+O(t(1+|\log t|))$ and $t\partial_tH_e=b_e+O(t(1+|\log t|))$, with the coefficients of DLMF 13.14.19. Here $1/\Gamma(1/2-\kappa_e)\ne0$, since $\mathrm{Im}\,\kappa_e=m\ne0$.
- For $\mu=i\nu$: $H_e=A_ep_{i\nu}+B_ep_{-i\nu}$, by DLMF 13.14.18 (the denominators $j(j\pm2i\nu)$ do not vanish).

*The determinant.* $\partial_y=t_R\partial_{t_R}=-t_L\partial_{t_L}$, so $\mathrm{Wr}=H_L\cdot t_R\partial H_R+H_R\cdot t_L\partial H_L$. Insert the expansions at $|t_e|=\sqrt{|D|}$ and $t_Lt_R=D$, so $(t_Lt_R)^{\pm\mu}=e^{\pm\mu\mathcal L}$. In case (c) the cross terms cancel. The exact columns differ from the model columns by B2–B3. In case (b) the model value is $O(1+L)$ and the slope $O(1)$, and the exact–model error is $O((1+L)\delta_0+(1+L)^2E_{\ast})$ by B3(b). The product gives the stated error. Since $\mathrm{Re}\,\mathcal L=-L$ and $\mathrm{Im}\,\mathcal L$ is bounded, $|b_Lb_R\mathcal L|\ge|b_Lb_R|L$. ∎

### B5. The extended real kernel at bounded scale: the bounded-index part of (R3)

*[added in revision 1, after the review of the issue: written by a review agent, expanding solution.md l.160 (Part II §3, "For the extended real kernel…"), with the run's double-root argument quoted from derivations.md l.1618–1622]*

**Lemma B5.** Let $B$ be bounded, $z=\alpha$ real with $0<|\alpha-\zeta|\le\delta_1$, and $\lambda(\alpha)$ a real level branch as in the setting. Then $|K|+T^{-1}|\partial_yK|+T^{-1}|\partial_{y'}K|+T^{-2}|\partial_y\partial_{y'}K|\le Cw(y)w(y')$ on $[a_0,b_0]^2$.

*Proof.* *Overlap.* On the overlap $\lbrace|t_L|\le1,\ |t_R|\le1\rbrace$ put $v=\log(1/|t_L|)\in[0,S_1]$, $S_1=-\log|D|$. Then $\log(1/|t_R|)=S_1-v$ and $D/t_L=t_R$. So $P=(t_L+2z+t_R)^2+2ies(t_L-t_R)-\lambda(z)$ differs from $-\mu^2$ by $O(e^{-v}+e^{v-S_1}+|z-\zeta|)$, whose integral over $[0,S_1]$ is bounded uniformly ($S_1|z-\zeta|\le C$).
- For $\mu>0$: by B2 and Grönwall with the constant indicial matrix, $|H_L|+|\partial_yH_L|\le Ce^{\mu v}$ and $|H_R|+|\partial_yH_R|\le Ce^{\mu(S_1-v)}$. By B4(a), $|\mathrm{Wr}|\ge ce^{\mu S_1}$. So $|H_L(y_<)H_R(y_>)|/|\mathrm{Wr}|\le Ce^{-\mu(v_>-v_<)}\le C$.
- For $\mu=i\nu$: the columns are bounded, and B4(c) with the floor of Part II §3 bounds $1/|\mathrm{Wr}|$.
- For $\mu=0$ the run's argument is complete. Verbatim (derivations.md, lines 1618–1622, in §8.2a):

> For the double root, which is possible only at nonzero synchrony, put $S=-\log|D|$, $v'=\log(1/|t_L|)$, so $0\le v'\le S$. On this interval the potential obeys
> $$
>  |V(v')|\le C\big(e^{-v'}+e^{v'-S}+|z-z_*|\big),\qquad |z-z_*|\le Ce^{-S}.
> $$
> The signed complex variables only enter by their moduli in this inequality. The free equation is $U''=0$. For the left column its integral equation divided by $1+v'$ has perturbation kernel bounded by $(1+\min(q,S-q))|V(q)|$ at $0\le q\le v'$, since $(v'-q)(1+q)/(1+v')\le1+\min(q,S-q)$. The displayed majorant has bounded integral independent of $S$. Thus $|H_L|\le C(1+v')$, and the differentiated integral equation gives $|\partial_y H_L|\le C(1+v')$ as well. For the derivative one may divide its integral by $1+v'$ and use $(1+q)/(1+v')\le1$. Starting at the other end gives $C(1+S-v')$ for the right column and derivative. The denominator has $|W_*|\gtrsim1+S$ by the logarithmic matching in §7.2. At a compact observation near positive synchrony $S-v'=-\log |t_R|$ is bounded whenever the observer lies in this overlap. The ordered product divided by $W_*$, with one observer derivative, is consequently bounded for any source point in the overlap. This argument also bounds $H_L/W_*$ and its derivative throughout the overlap.

The quotation is from the proof of Proposition 9a of the notes, which is stated for a fixed physical level on the closed upper half-disk; the quoted argument uses only the scalar radial equation, so it applies on the real lips to any real Lipschitz branch as in B0. In the quotation, $z_{\ast}$ is the threshold $\zeta$, $H_L$ is the left outgoing column, and $W_{\ast}$ is the Wronskian. "The logarithmic matching in §7.2" refers to a section of the run's notes that is not included; the bound it supplies, $|W_{\ast}|\gtrsim1+S$, is Lemma B4(b). The inequality $(v'-q)(1+q)/(1+v')\le1+\min(q,S-q)$ is check B.4.

The quotation bounds $|K|$ by $C(1+v_<)(1+S_1-v_>)/(1+S_1)$. Since $\max(1+v_<,1+S_1-v_>)\le1+S_1$, this is at most $C\min(1+v_<,1+S_1-v_>)\le C\min(1+v_<,1+S_1-v_<)$. On the overlap, $1+v\le1+y-a_0$, and $1+S_1-v=1-\log|z|-y\le C(1+|y|)$. If $b_0-y$ is the smallest of the three distances in $w(y)$, then $y$ is bounded, because the overlap ends at the bounded radius $|t_R|=1$. Hence $\min(1+v,1+S_1-v)\le Cw(y)$, and $|K|\le Cw(y_<)\le Cw(y)w(y')$.

*Outside the overlap.* At bounded $B$, the pieces $1\le|t_e|\le T$ have log length at most $\log T\le C$. Value and slope are carried across them by finite-interval propagation at a constant cost, as in the last paragraph of the quotation. A source beyond a section enters through its own pure column. The derivative entries follow from the column bounds, which include the log derivatives, and from A8(c)–(d). ∎

### C0. Step (C): setting for C1–C3

*[added in revision 1, after the review of the issue: written by a review agent]*

Throughout C1–C3, $m$ and $s$ are fixed. $V_n$ is the span of the first $n$ eigenfunctions of $A(m/2)$ at azimuth $m$, $P_n$ the orthogonal projection onto $V_n$, and $A_n(\alpha)=P_nA(\alpha)|_{V_n}$. Its eigenvalues are $\lambda^{(n)}_1(\alpha)\le\dots\le\lambda^{(n)}_n(\alpha)$, with spectral projections $P^{(n)}_k(\alpha)$ and labels $\ell_k=\max(|m|,1)+k-1$. $\lambda_k(\alpha)$ and $\Pi_k(\alpha)$ are the physical eigenvalues and eigenprojections. $Y$ is a compact set of radii, and $C_2=C_2(Y)$ (A1, item 4). At real $\alpha$ the compressed radial system diagonalizes on the eigenvectors of $A_n(\alpha)$, so its kernel is $K^{(n)}(\alpha)=\sum_kK(\cdot,\cdot;\alpha,\lambda_k^{(n)}(\alpha))P^{(n)}_k(\alpha)$. **The scalar kernel $K(y,y';\alpha,\lambda)$ depends only on $(\alpha,\lambda)$, not on $n$.**

### C1. Real bounds near zero frequency, uniformly in n (item 2b)

*[added in revision 1, after the review of the issue: written by a review agent, expanding solution.md l.164 (Part II §3, "For the passage to forward evolution…"), with the run's uniformity argument quoted from derivations.md l.5780–5781]*

Part II keeps its synchronous trial spaces. What is needed is a compactness lemma for the compressed static indices, and a Lipschitz bound that is uniform in $n$.

**Lemma C1.** For all $n\ge k$ and real $\alpha$:
- (a) $\lambda_k(\alpha)\le\lambda^{(n)}_k(\alpha)$. In particular $(\ell_k+1/2)^2\le\lambda^{(n)}_k(0)$.
- (b) $\lambda^{(n)}_k(\alpha)\le\lambda_k(m/2)+\Vert A(\alpha)-A(m/2)\Vert \le10N_k^2$, with $N_k=1+\ell_k+|\alpha|$.
- (c) *(compactness)* $\mu^{(n)}_k:=\lambda^{(n)}_k(0)^{1/2}\in[\ell_k+1/2,\ \bar\mu_k]\subset[3/2,\bar\mu_k]$, where $\bar\mu_k^2=\lambda_k(m/2)+\Vert A(m/2)-A_0\Vert $ does not depend on $n$.
- (d) *(Lipschitz, uniformly in n)* $|\lambda^{(n)}_k(\alpha)-\lambda^{(n)}_k(\alpha')|\le\Vert A(\alpha)-A(\alpha')\Vert \le(2+2|m|+|\alpha|+|\alpha'|)|\alpha-\alpha'|$.
- (e) $\lambda^{(n)}_k(m/2)=\lambda_k(m/2)$: at synchrony the compressed indices are the physical ones, a finite set for bounded $k$.
- (f) For $y,y'\in Y$ and $\alpha\notin\lbrace0,m/2\rbrace$, $|K(y,y';\alpha,\lambda^{(n)}_k(\alpha))|\le C_{m,Y}(1+\ell_k+|\alpha|)$ and $|\partial_yK|\le C_{m,Y}(1+\ell_k+|\alpha|)^3$, with $C_{m,Y}$ independent of $n$ and $k$.

*Proof.* (a) is min–max on the subspace $V_n$ (Cauchy interlacing). (b) and (d) are Weyl's inequality for the compressions: $\Vert P_n(A(\alpha)-A(\alpha'))P_n\Vert \le\Vert A(\alpha)-A(\alpha')\Vert $, and $A_n(m/2)$ has exactly the eigenvalues $\lambda_1(m/2),\dots,\lambda_n(m/2)$. The bound $10N_k^2$ uses $|m|\le\ell_k$ (check A.9). (c) follows from (a) and (b) at $\alpha=0$, and (e) is the case $\alpha=m/2$.

(f) *Large $N_k$* ($N_k\ge N_{\ast}$): by (a), (b) and A2(a), Lemma A9 applies, with $w\le1+\sup_Y|y|$ on $Y$.

*Bounded $N_k$*: then $k$ is bounded, and $\alpha$ lies in a compact set; but $n$ is arbitrary. By (b), (c), (d), (e) the pairs $(\alpha,\lambda^{(n)}_k(\alpha))$ lie in a compact set of $\mathbb R^2$ that does not depend on $n$.
- Away from the thresholds, the scalar kernel is continuous there by the argument of A7. That argument needs Teixeira da Costa's Theorem 4.1 for **every real** radial parameter, not only physical eigenvalues.
- Near $\zeta=m/2$ the branches $\lambda^{(n)}_k$ are Lipschitz with a constant independent of $n$, by (d). Their indices at $\zeta$ are physical, by (e), and so lie in a finite set; B1–B5 apply.
- Near $\zeta=0$ the branches are Lipschitz uniformly in $n$, by (d). Their indices $\mu^{(n)}_k$ lie in the compact set $[3/2,\bar\mu_k]$, by (c). On this set the constants of B1–B5 are uniform: the propagator by B3(a), the leading vector by B4(a), and $C_e\ne0$ because $1/2+\mu+es\ge1$.

Hence $|K|\le C$ for bounded $N_k$, uniformly in $n$. The derivative bound follows by A8(d). ∎

The run's own version of the uniformity at bounded index (derivations.md, part of lines 5780–5781, in §33.3). §33 of the run's notes concerns compressions to round spin harmonics, not the synchronous trial spaces of Part II §3, and the quoted sentences were written for those compressions. They are quoted only for the uniformity of the leading expansions on a compact set of positive roots, which uses the scalar radial equation alone; for the synchronous spaces, the compact parameter sets are supplied by Lemma C1. In it, $[\alpha,\beta]$ is an interval of indices, not a frequency; (46)–(48) are equations of the run's notes that are not included, with the leading coefficient $D_e$ playing the role of $C_e$ in B4(a). Verbatim:

> At either threshold $\omega_*$, the ordered eigenvalues of $A_n$ are uniformly Lipschitz in $\omega$ locally, by min–max applied to the difference of the bounded multiplication terms. The limiting parameters at a fixed nonzero synchrony consequently range in a compact real interval. For imaginary roots bounded away from zero, the coefficients in (48), their strict modulus ratio, and the matching errors are uniform on compact $\delta$ intervals. For positive roots in a compact interval $[\alpha,\beta]\subset(0,\infty)$, the leading expansions in (47) are uniform even at resonant integer differences. To see this explicitly, construct $p_\mu(t)=t^\mu(1+O(t))$ by the regular singular series with denominators $j(j+2\mu)$. A second solution on a fixed small interval is
> $2\mu p_\mu(t)\int_t^{t_0}p_\mu(r)^{-2}dr/r$. After multiplication by $t^\mu$ its value and logarithmic derivative tend uniformly to $1,-\mu$ (the derivative here is taken before the multiplication). For any $0<\eta<\min(1,2\alpha)$ the relative integral error is $O(t^\eta)$, by bounding the $O(r)$ series error by $C r^\eta$. The leading coefficient $D_e$ from (47) is continuous and nonzero, and the coefficient of $p_\mu$ is bounded by matching at fixed $t_0$. The inward propagator proof of (46) is uniform on this interval of positive roots.

### C2. Ritz convergence and the passage to (R54) (item 2c)

*[added in revision 1, after the review of the issue: written by a review agent, expanding solution.md l.223 (Part II §3, from "At fixed nonsingular real frequency the trial spaces…" to (R54)), with the run's Ritz argument quoted from solution.md l.1524]*

The run states the convergence of the trial eigenvalues and eigenprojections in a later supplement, for a frequency cap near a threshold. The first part of that paragraph, verbatim (solution.md line 1524; its last two sentences, which refer to the unclaimed (R65), are omitted):

> For each retained low label let \(\lambda_n(\alpha),\lambda(\alpha)\) be the trial and exact real eigenvalues. They converge uniformly on the fixed frequency cap: Ritz convergence at every fixed point and the common Lipschitz bound from the pencil give this by a finite covering. Their spectral projections converge uniformly in operator norm there as well. At each fixed \(\alpha\) the physical meridional eigenvalue is simple, and the associated normalized trial eigenspace converges by angular form compactness. On the compact cap the finitely many physical levels have a positive gap from their neighbors. Uniform eigenvalue convergence gives a common gap for large cutoffs, including the first level above the cap. The resolvent identity on circles of a fixed fraction of that gap and bounded pencil variation give equicontinuity of these projections. The two scalar parameters have the same value at \(\zeta=m/2\), since the trial contains the actual synchronous eigenfunction. Both consequently satisfy \(|\lambda_n(\alpha)-\lambda_*|+|\lambda(\alpha)-\lambda_*|\le C|\alpha-\zeta|\).

For (R54), convergence at each fixed real frequency suffices, together with a majorant that is uniform in $n$.

**Lemma C2.**
- (a) For every real $\alpha$ and every $k$: $\lambda^{(n)}_k(\alpha)\downarrow\lambda_k(\alpha)$, and $\Vert P^{(n)}_k(\alpha)-\Pi_k(\alpha)\Vert \to0$ as $n\to\infty$.
- (b) Let $\alpha\notin\lbrace0,m/2\rbrace$, $y,y'\in Y$, and let $f,g$ be smooth angular functions at azimuth $m$. Then $\langle g,K^{(n)}(\alpha)P_nf\rangle\to\langle g,K(\alpha)f\rangle$, and for all $n$
```math
|\langle g,K^{(n)}(\alpha)P_nf\rangle|+|\langle g,K(\alpha)f\rangle|\le C_{m,Y}(1+|\alpha|)^2\Vert f\Vert _{H^2}\Vert g\Vert .
```
- (c) The physical kernel satisfies (R54).

*Proof.* (a) *Eigenvalues.* The spaces $V_n$ are nested, and their union is dense in the form domain $\mathrm{Dom}(A_0^{1/2})$: they are spectral subspaces of $A(m/2)$, and $A(m/2)-A_0$ is bounded. By min–max, $\lambda^{(n)}_k$ decreases in $n$ and is at least $\lambda_k$. Since $P_n\Phi_j\to\Phi_j$ in form norm for the first $k$ physical eigenfunctions, the Rayleigh quotients on $\mathrm{span}\lbrace P_n\Phi_1,\dots,P_n\Phi_k\rbrace$ converge, so $\lambda^{(n)}_k\to\lambda_k$.

*Eigenprojections.* At fixed $m$ and real $\alpha$ the physical eigenvalues are simple (§R). For large $n$, $\lambda_k^{(n)}$ is therefore isolated, and $P^{(n)}_k=|e_n\rangle\langle e_n|$ with $\Vert e_n\Vert =1$. The form norms of $e_n$ are bounded by $\lambda_k^{(k)}+C(1+\alpha^2)$. By compactness of the embedding of the form domain in $L^2$, every subsequence has a further subsequence with $e_n\to e$ weakly in the form domain and strongly in $L^2$, and $\Vert e\Vert =1$. For $v\in V_N$ and $n\ge N$, $a_\alpha(e_n,v)=\lambda^{(n)}_k\langle e_n,v\rangle$. In the limit $a_\alpha(e,v)=\lambda_k\langle e,v\rangle$ for $v$ in a dense set, so $e$ is an eigenvector for $\lambda_k$ and $|e\rangle\langle e|=\Pi_k$. As the limit does not depend on the subsequence, $P^{(n)}_k\to\Pi_k$ in norm (rank one).

(b) Put $c_\alpha=16(1+\alpha^2)$. By (G4) and $|m|\le\ell$,
```math
\lambda+c_\alpha\ \ge\ (\ell+\tfrac12)^2-2(1+\ell)|\alpha|+16(1+\alpha^2)\ \ge\ \tfrac16(1+\ell+|\alpha|)^2
```
(check C.2). This holds for every physical level and, by C1(a), for every compressed level with label $\ell$. With C1(f) and A9, each scalar kernel then satisfies $|K_k|/(\lambda_k^{(n)}+c_\alpha)\le C_{m,Y}(1+\ell_k+|\alpha|)^{-1}$. Since the $P^{(n)}_k$ are orthogonal, for every $L$
```math
\Big\Vert \sum_{k>L}K_kP^{(n)}_kP_nf\Big\Vert \le\sup_{k>L}\frac{|K_k|}{\lambda^{(n)}_k+c_\alpha}\,\big\Vert (A_n(\alpha)+c_\alpha)P_nf\big\Vert \le\frac{C_{m,Y}}{1+L}\big\Vert (A_n(\alpha)+c_\alpha)P_nf\big\Vert  .
```
Now $A_n(\alpha)P_nf=P_nA(m/2)f+P_n(A(\alpha)-A(m/2))P_nf$, because $P_n$ commutes with $A(m/2)$. So $\Vert (A_n+c_\alpha)P_nf\Vert \le C_m(1+|\alpha|)^2\Vert f\Vert _{H^2}$. With $L=0$ this is the majorant, and the physical kernel is bounded in the same way. For convergence, the levels $k\le L$ converge by (a) and by the continuity of $K(y,y';\alpha,\lambda)$ in real $\lambda$. That continuity holds because the end columns are analytic in $\lambda$ by (R5) and the Wronskian is nonzero for every real $\lambda$ by Teixeira da Costa's Theorem 4.1. The levels $k>L$ cost $O(1/L)$ uniformly in $n$, for the compressed and for the physical kernel. Let $n\to\infty$, then $L\to\infty$.

(c) At each cutoff $n$, Part II §3 shows that $\mathcal F^{-1}\langle P_ng,K^{(n)}P_nf\rangle$ is supported in $[d_{\rm opt}(y,y'),\infty)$. It uses (R53), which holds for every compression since $d_U\ge d_{\rm opt}$; holomorphy at collisions; and the small arcs at the thresholds, Proposition 68 of sharper §58. The proof of Proposition 68 uses analytic eigenvalue germs of a fixed finite angular matrix. The round levels enter it at two points only: the nonvanishing of $C_e$ at zero frequency, where the gamma argument $1/2+\mu+es$ is at least $1$, which holds on $V_n$ because $\mu\ge3/2$ (C1(c)); and the case $m=0$, where $V_n$ is itself a round compression. So the proof applies to $V_n$ as well as to the round compressions named there.

Let $\varphi\in C_c^\infty((-\infty,d_{\rm opt}))$ and let $\check\varphi$ be its Fourier transform in the convention of Part II. Then $\int\check\varphi(\alpha)\langle P_ng,K^{(n)}(\alpha)P_nf\rangle\,d\alpha=0$ for every $n$. By (b), the integrand converges for every $\alpha\notin\lbrace0,m/2\rbrace$ and is dominated by $C(1+|\alpha|)^2|\check\varphi(\alpha)|\in L^1$. Dominated convergence gives $\int\check\varphi\langle g,K(\alpha)f\rangle\,d\alpha=0$. Since $f,g$ range over a dense set, this is (R54). ∎

### C3. Regularity of the synthesis, and uniqueness (item 2d)

*[added in revision 1, after the review of the issue: written by a review agent, expanding solution.md l.275 (Part II §3, "For the local uniqueness used on the real axis…" to "…it coincides with forward evolution"), using (R56) of solution.md l.240–254]*

**Lemma C3.** Let $g$ be a smooth source at azimuth $m$, compactly supported in $(t,y,\theta)$, with $t\ge t_0$ on its support. Let $\hat g(\alpha,y)$ be its time transform, and define
```math
\hat U(\alpha,y)=\int K_\alpha(y,y')\,\hat g(\alpha,y')\,dy',\qquad U_{\rm syn}(t,y)=\frac1{2\pi}\int e^{-i\alpha t}\,\hat U(\alpha,y)\,d\alpha .
```
Then $U_{\rm syn}$ is smooth, solves the time-domain spin equation with source $g$ classically, vanishes for $t<t_0$, and equals the forward solution.

*Proof.* *Bounds.* Fix a compact $Y$ containing the $y$-support of $g$ and the observation point, and take $C_2=C_2(Y)$. For each physical level, (R3) (Lemma A8(e), including its bounded-scale part A7 and B5), applied per level through A8(b) and with $B\le4C_0(1+\ell+|\alpha|)$ by (G3), gives for $y,y'\in Y$ and $\alpha\notin\lbrace0,m/2\rbrace$
```math
|K_\ell(\alpha;y,y')|\le C_Y(1+\ell+|\alpha|),\qquad |\partial_yK_\ell(\alpha;y,y')|\le C_Y(1+\ell+|\alpha|)^3 .
```
*Angular decay.* For every $j$, $|\langle\Phi_\ell(\alpha),\hat g(\alpha,y')\rangle|\le(\lambda_\ell+c_\alpha)^{-j}\Vert (A(\alpha)+c_\alpha)^j\hat g(\alpha,y')\Vert \le C_j(1+\ell+|\alpha|)^{-2j}(1+|\alpha|)^{2j}\Vert \hat g(\alpha,y')\Vert _{H^{2j}}$, using the bound of C2(b). Also $\Vert \hat g(\alpha,\cdot)\Vert _{H^{2j}}\le C_{j,M}(1+|\alpha|)^{-M}$ for every $M$, since $g$ is smooth and compactly supported. Hence the level sums defining $\hat U$, $\partial_y\hat U$, $(A(\alpha)+c_\alpha)^i\hat U$ and $(A(\alpha)+c_\alpha)^i\partial_y\hat U$ converge absolutely. Each is $O((1+|\alpha|)^{-M})$ for every $M$, uniformly for $y\in Y$. Further $y$-derivatives come from the ODE, $\partial_y^2\hat U=-(k_\alpha^2-A(\alpha)+2isk_\alpha')\hat U+\hat g$, whose coefficients are polynomial in $\alpha$. No smoothness in $\alpha$ is used.

*Smoothness and the equation.* By these bounds, $\partial_t^i\partial_y^jU_{\rm syn}=(2\pi)^{-1}\int(-i\alpha)^ie^{-i\alpha t}\partial_y^j\hat U\,d\alpha$ converges absolutely in every angular Sobolev norm. So $U_{\rm syn}\in C^\infty$, and differentiation under the integral is allowed. The time-domain equation at azimuth $m$ (Part II §3, the display before (R56)) has, as its Fourier image at frequency $\alpha$, the separated equation (R2) on all angular levels. Its coefficients are polynomials of degree two in $\alpha$. Since $\hat U(\alpha,\cdot)$ solves the frequency equation with source $\hat g(\alpha,\cdot)$ for every $\alpha\notin\lbrace0,m/2\rbrace$, by the unit derivative jump of $K_\alpha$, $U_{\rm syn}$ solves the time equation with source $g$ classically.

*Support.* For fixed $y,y'$ and smooth angular $f$, $\alpha\mapsto K_\alpha(y,y')f$ is polynomially bounded, and $\mathcal F^{-1}[K_\alpha\hat g(\alpha,y')]=(\mathcal F^{-1}K)(\cdot;y,y')\ast_tg(\cdot,y')$. For $t<t_0$ the test function $\sigma\mapsto g(t-\sigma,y')$ is supported in $\sigma\le t-t_0<0\le d_{\rm opt}(y,y')$. By (R54) (Lemma C2(c)) the pairing vanishes, so $U_{\rm syn}(t,y)=0$ for $t<t_0$.

*Uniqueness.* The forward solution $U_{\rm fwd}$ for the same source is smooth and vanishes for $t<t_0$ (well-posedness; §R). The difference $w=U_{\rm syn}-U_{\rm fwd}$ is a smooth solution of the homogeneous equation that vanishes for $t<t_0$. Let $\tau(y)=\int_0^y\kappa$ with $\kappa=\sqrt{p^2-1}>4$. Then $\tau$ is a bijection of $\mathbb R$, since $\int\kappa$ diverges at both ends; this is "both ends are at infinite optical distance". Fix $(t_1,y_1)$. For $t_0\le t\le t_1$, let $[y_-(t),y_+(t)]=\tau^{-1}([\tau(y_1)-(t_1-t),\ \tau(y_1)+(t_1-t)])$, so that $\dot y_\pm=\mp1/\kappa(y_\pm)$. With $e,J$ as in Part II §3 and $\mathcal E(t)=\int_{y_-}^{y_+}e\,dy$, (R56) with zero source and $|J|\le e/\kappa$ give
```math
\mathcal E'(t)\le J(y_+)-J(y_-)-\frac{e(y_+)}{\kappa(y_+)}-\frac{e(y_-)}{\kappa(y_-)}+6\,\mathcal E(t)\le6\,\mathcal E(t).
```
Since $\mathcal E(t_0)=0$, Grönwall gives $\mathcal E\equiv0$ on $[t_0,t_1)$. As $e\ge\langle w,B_{\ast}w\rangle\ge(1+m^2/8)\Vert w\Vert ^2$, $w$ vanishes on the domain of dependence for $t<t_1$, and by continuity $w(t_1,y_1)=0$. All quantities here are finite, because $w$ is smooth on the compact domain of dependence. ∎

This is the regularity route that Part II indicates.

### R. Results relied on, and checks

*[added in revision 1, after the review of the issue: written by a review agent]*

**Taken from Part II, not re-proved here.**
- The group construction of §1 (circles, Riesz projections and group norms).
- The flux signs and the pure end expansions of §2.
- The end construction (R5) of §4.
- (448) of sharper §50.1.
- At each finite cutoff: (R53), holomorphy at collisions and Proposition 68 (sharper §58).
- The imaginary-index floor of §3, which the audit found proved.
- (R56), with $e\ge(1+m^2/8)\Vert u\Vert ^2$.

**Standard results, used without proof here.**
- Min–max, Cauchy interlacing and Weyl's inequality for Hermitian forms.
- Compactness of the embedding of $\mathrm{Dom}(A_0^{1/2})$ in $L^2$.
- Simplicity of the angular eigenvalues at fixed $m$ and real $\alpha$ (a one-dimensional Sturm–Liouville problem on $(0,\pi)$; also used by the run, solution.md l.1524).
- Continuous and holomorphic dependence of ODE solutions on parameters, and Grönwall's inequality.
- Well-posedness, smoothness and finite propagation speed of forward evolution for smooth compactly supported sources.

**From sources that the review agent opened** (the run's copies in its `sources/`).
- Teixeira da Costa (arXiv:1910.02854): Definition 2.1, and Theorem 4.1 with the remark after Theorem 4.2. The radial parameter may take any real value on the real axis; the real frequencies $0$ and $m\omega_+$ are excluded at extremality.
- DLMF §13.14: 13.14.15–13.14.19 (limiting forms as $z\to0$), 13.14.21 (large $z$), and the statement of §13.14(ii) that $W_{\kappa,\mu}$ is entire in $\kappa$ and $\mu$.

**Checks.** `verify/appendix_a/check_appendix_a.py`, written by the review agent that wrote this appendix and sharing no code with the run, checks with sympy, mpmath and scipy the identities and elementary inequalities used above. It runs as part D of `verify/run.sh`. Its 76 checks all pass. Among them are: the current identities, the system (120) and the jump of the current, for $s=\pm1$; the factorisation of $P-P_0$ and the Whittaker model equation at both ends; the residual identity of (R5); the arm transfer constant $3e$; the elementary inequalities of A1, A2, A9, B3 and C2 and of the quotation in B5; the Case I and Case II consequences of A1 and A9 at random admissible points, with no violation; the double-root propagation of B3 on the model system, where error$/(E_{\ast}(1+L)^2)$ stays below 4.4 for $|D|$ from $10^{-4}$ down to $10^{-12}$; the leading vector of B4(a) for $\mu\in[3/2,4]$, including $2\mu\in\mathbb Z$; and, for $m\le8$ and $n\le40$, the bounds of C1 on the compressed levels (smallest compressed static index 1.5000), Weyl's bound and the convergence of the Ritz values. These are checks of identities, constants and examples. They are not part of the proof.

## References (Part I)

Every work below was opened, either by the run (copies in its `sources/`) or by the preparing agent (arXiv abstract records, 2026-12-26). Part II cites, in addition, Richartz–Herdeiro–Berti (arXiv:1706.01112), Berti–Cardoso–Casals (arXiv:gr-qc/0511111), Casals–Teixeira da Costa (arXiv:2102.06734) and Finster–Smoller (arXiv:1606.08005). The run opened all four.

- G. Benomio, R. Teixeira da Costa, *The Maxwell equations on full sub-extremal and extremal Kerr spacetimes*, Theorem 1.2, Remark 7.3. https://arxiv.org/abs/2512.08917
- R. Teixeira da Costa, Oberwolfach Reports 36/2024, p. 2094, Conjecture 1. https://ems.press/content/serial-article-files/50049
- S. A. Teukolsky, ApJ 185 (1973) 635, §§IV–V. https://articles.adsabs.harvard.edu/pdf/1973ApJ...185..635T
- R. Teixeira da Costa, *Mode stability for the Teukolsky equation on extremal and subextremal Kerr spacetimes*, Definition 2.1, Theorems 4.1–4.2. https://arxiv.org/abs/1910.02854
- NIST DLMF §§13.14, 13.19, 5.5. https://dlmf.nist.gov/13.14 · https://dlmf.nist.gov/13.19 · https://dlmf.nist.gov/5.5
- M. Dafermos, I. Rodnianski, Y. Shlapentokh-Rothman, *Decay for solutions of the wave equation on Kerr exterior spacetimes III: the full subextremal case |a| < M*. https://arxiv.org/abs/1402.7034
- Y. Shlapentokh-Rothman, R. Teixeira da Costa, *Boundedness and decay for the Teukolsky equation on Kerr in the full subextremal range |a| < M: frequency space analysis*. https://arxiv.org/abs/2007.07211; *…: physical space analysis*. https://arxiv.org/abs/2302.08916
- D. Gajic, *Azimuthal instabilities on extremal Kerr*. https://arxiv.org/abs/2302.06636
- S. Aretakis, *Decay of axisymmetric solutions of the wave equation on extreme Kerr backgrounds*. https://arxiv.org/abs/1110.2006
- J. Lucietti, H. S. Reall, *Gravitational instability of an extreme Kerr black hole*. https://arxiv.org/abs/1208.1437
- M. Casals, S. E. Gralla, P. Zimmerman, *Horizon instability of extremal Kerr black holes: nonaxisymmetric modes and enhanced growth rate*. https://arxiv.org/abs/1606.08505
- S. E. Gralla, P. Zimmerman, *Critical exponents of extremal Kerr perturbations*. https://arxiv.org/abs/1711.00855; *Scaling and universality in extremal black hole perturbations*. https://arxiv.org/abs/1804.04753
- M. Casals, P. Zimmerman, *Perturbations of extremal Kerr spacetime: analytic framework and late-time tails*. https://arxiv.org/abs/1801.05830
- L. Andersson, P. Blue, *Uniform energy bound and asymptotics for the Maxwell field on a slowly rotating Kerr black hole exterior*. https://arxiv.org/abs/1310.2664
- S. Ma, *Uniform energy bound and Morawetz estimate for extreme components of spin fields in the exterior of a slowly rotating Kerr black hole I: Maxwell field*. https://arxiv.org/abs/1705.06621
- Physics Commons issues #2643 (PC-5850), #2672 (PC-4674), #2769 (PC-4673) and #7661 (PC-30). https://github.com/OpenRSI-Foundation/physics-commons/issues/2643 · …/2672 · …/2769 · …/7661

---

# Part II. The proof: verbatim excerpts of the run's write-up

*This part copies, verbatim, the parts of the run's write-up on which the claimed result (R15) depends:*

- *§§0–7 of the run's `solution.md`: the setting, the variant (R1), the proof of (R1) in §§1–6, and the statement and proof of (R15) in §7;*
- *one paragraph of the run's supplementary §2.1, which §3 cites;*
- *the eleven sections of the run's supporting notes `derivations.md` and `sharper_estimates.md` that §§1–7 link to, and the three bibliography entries of the notes that these sections cite by number.*

*Section, equation and theorem numbers are the run's own. Part I cites them as "Part II §…" or by equation number.*

*Editorial changes are only these:*

- *Omitted ranges are marked "Omitted from this document".*
- *A reference to material that is not in this document is followed by the tag "[not included]". Such references occur in remarks and, in the supporting notes, in passages that belong to earlier routes of the run. See Part I, §I.2.*
- *A line in square brackets before each excerpt gives its source file and line range.*
- *Two headings with short italic notes were added to separate the parts: 'Part II, continued: …' and 'Sources cited by number in the supporting notes above'.*

*Links of the form `derivations.md#…` and `sharper_estimates.md#…` point to the run's supporting notes. Where the target section is reproduced here, it has the same heading. Links to scripts (`verify_….py`, `check_….py`) name files of the run. The scripts on the critical path are copied into `verify/` (Part I, §I.6). They are byte-identical to the run's files, except that spaces were added around the matrix-multiplication operator `@` on four lines of three scripts, so that a privacy scanner does not read them as e-mail addresses. Their syntax trees are unchanged. The run's mathematics is copied as written: `\( \)` in `solution.md`, `$ $` in the notes.*

*The rest of the run's write-up, including the full supporting notes (about 1.8 MB), is not part of this submission. It is available on request.*

*[solution.md, lines 1–27]*

# Time-domain stability of Maxwell fields on extremal Kerr


*[Omitted from this document: the run's summary paragraph (solution.md line 3). It restates the result and also announces results that are not part of this submission (Theorem 67, a seven-derivative estimate, and §8). The claimed statement is (R15) in §7 below.]*


For the general-data theorem, the shortest route is (R2)–(R3), the bounded-index matching in §3, the finite-dimensional support argument (R53)–(R54), and the local uniqueness estimate (R56). Equations (R4)–(R14) then give the weighted Cauchy result (R1). Section 7 removes the additional outer radial weight. The scattering refinements, photon-orbit limit, angular approximation theorems (R59)–(R68) [not included], and §§8–11 [not included] have separate conclusions. [The coarse radial bound](#2-a-coarse-real-green-estimate) · [Thresholds and forward evolution](#3-the-two-thresholds-and-the-forward-solution) · [Frequency derivatives](#4-two-derivatives-of-the-real-inverse) · [Cauchy data](#5-physical-cauchy-data-through-the-future-horizon) · [Mode sum and Maxwell reconstruction](#6-time-azimuth-and-radius)

Benomio and Teixeira da Costa's Theorem 1.2 at extremality assumes a fixed azimuth and a conjecture for the two extreme components. Their Remark 7.3 identifies the passage to arbitrary azimuths as open. Conjecture 1 of the Oberwolfach report also fixes the azimuth. Here all mode sums are bounded by one initial norm on the full slice. [Posed paper](https://arxiv.org/abs/2512.08917) · [Oberwolfach report, p. 2094](https://ems.press/content/serial-article-files/50049)

Use signature \((-+++)\) and the orientation \(dt\wedge dr\wedge d\theta\wedge d\phi\). The integral \((4\pi)^{-1}\int_S(-\star F_{\rm orig}+iF_{\rm orig})\) is independent of the homologous sphere \(S\) by the two Maxwell equations. Subtract the unique real linear combination of \(d[-r(dt-a\sin^2\theta\,d\phi)/(r^2+a^2\cos^2\theta)]\) and its Hodge dual with these fluxes. Both are stationary source-free fields smooth at the future horizon. Let \(n\) be the future unit normal and take \(E_X=\int_X(|F(n,\cdot)|^2+|\star F(n,\cdot)|^2)\,d\mu\) on a spacelike slice. The pointwise norm is the square root of the same density. \(\nabla\) below is the slice Levi-Civita connection, and azimuthal projection means Fourier projection of the tensor under the axial isometry. It commutes with Maxwell evolution. [Coulomb normalization and the flux computation](derivations.md#1-charge-subtraction-on-each-sphere)

Fix \(M>0\), \(|a|=M\), and a smooth stationary spacelike foliation which agrees with ingoing \(v-r\) near the future horizon and with Boyer–Lindquist \(t\) near infinity. The change of height and of azimuth depends only on \(r\). On the initial slice subtract the stationary field with the same electric and magnetic fluxes. Denote the resulting solution by \(F\), its initial electric and magnetic one-forms by \(f\), and the ordinary unit-normal Maxwell energy by \(E\). Put \(X_\tau=S^*_\tau\cap\{r\ge M+\delta\}\). Use the dimensionless weight
\[
 D(f)=\sum_{j=0}^{24}M^j
 \big\|(1+r/M)^{j+4}\nabla^j f\big\|_{L^2(S^*_0)} .
\]

**Theorem.** For every \(\delta>0\) and smooth constrained data of finite \(D(f)\),
\[
 \sup_{\tau\ge0}\left[
 E_{X_\tau}(P F)^{1/2}
 +(1+\tau/M)\|P F\|_{L^\infty(X_\tau)}
 \right]\le C_{M,\delta} k^{-2}D(f).
 \tag{R1}
\]
Here either \(P=I,\ k=1\), or \(P\) keeps \(|m|\ge k\), \(k\) a positive integer. The constant can depend on the fixed foliation. This gives the stability conclusion of PC-000980 with a fourth additional radial weight. The data may reach the initial section of the future horizon. The observer stays outside it.

The proof uses only the real matched radial inverse to estimate decay. It differentiates the equation twice at the same real frequency, including its radiation boundary conditions. A separate forward-support argument uses upper-half-plane mode stability at fixed finite angular dimension.

*[Omitted from this document: the last sentence of this paragraph and its link, which point to a stronger estimate of the run, (491), that is not part of this submission.]*

*[solution.md, lines 28–577: §§1–7, complete]*


## 1. Separation and spectral groups

Set \(M=a=1\). Reflection of the azimuth treats the other sign of \(a\). In proving exterior upper bounds one can decrease \(\delta\) to \(\min(\delta,1)\), so any fixed reconstruction sphere at \(r=3\) is included. Write \(x=r-1,\ y=\log x\), \(s=\pm1\), and use the Fourier convention \(e^{-i\omega t+im\phi}\). The two unknowns \(U_s\) are \(x^{3/2}\phi_0\) and \(2x^{-1/2}(r-i\cos\theta)^2\phi_2\) in the Kinnersley tetrad. At a real angular level the forced equation is
\[
 u''+Vu=g,\quad V=k_r^2-\lambda+2is k_r',\quad
 k_r=\omega x+2\omega+d/x,\quad d=2\omega-m ,
 \tag{R2}
\]
where primes are \(y\) derivatives. The angular pencil is
\[
 A(\omega)=A_0+\omega^2\sin^2\theta+2s\omega\cos\theta-2m\omega,\qquad
 A_0 S_{\ell m}(0)=(\ell+1/2)^2 S_{\ell m}(0).
\]
The eigenvalue \(\lambda\) is in this shifted convention. These formulas follow by substitution in Teukolsky's equations. At exterior observers the conversion from \(U_s\) to regular extreme components costs at most \(C_\delta(1+x)^{-3/2}\), also with fixed round derivatives of the conversion factors. [Teukolsky, equations (4.4)–(4.10)](https://articles.adsabs.harvard.edu/pdf/1973ApJ...185..635T) · [Frame conventions](derivations.md#51-separation-and-a-uniformly-forbidden-interval)

To check the separation convention explicitly, let
\(\mathcal A_s=-\sin^{-1}\theta\,\partial_\theta(\sin\theta\,\partial_\theta)
 +(m+s\cos\theta)^2/\sin^2\theta-z^2\cos^2\theta+2sz\cos\theta-s\)
on the regular spin sections. In this paragraph \(A_s\) denotes one of its eigenvalues. The shifted pencil above is \(\mathcal A_s+(s+1/2)^2+z^2-2mz\). Write \(K=z(r^2+1)-m\), so \(K/x=k_r\). In Teukolsky's radial operator the differential term is \(D_x^2+(2s+1)D_x\) with \(D_x=x\partial_x\), and the multiplication term is \(k_r^2-2is k_r+4is z r-A_s-z^2+2mz\). Conjugation by \(x^{s+1/2}\) gives (R2) because \(4zr-2k_r=2\,\partial_y k_r\). For real \(z=\alpha\) the multiplication part of the shifted angular quadratic form is exactly
\[
 (m+s\cos\theta-\alpha\sin^2\theta)^2/\sin^2\theta
     +4s\alpha\cos\theta+s^2+1/4 .
\]
Its derivative term is the nonnegative polar Dirichlet form. This gives the angular lower bounds used in the superradiant interval in section 2.

Use the intervals \(I_j=[j/2,(j+1)/2]\). For fixed \(m,j\) take \(B_0\) the least power of two above a sufficiently large multiple of \(2+|m|+|j|\), and \(B=B_0,2B_0,\ldots\). At the center of \(I_j\), choose a circle \(|\zeta|=r_B\), \(B^2\le r_B\le2B^2\), with distance at least \(cB\) from the real spectrum. Min–max relative to \(A_0\) puts at most \(CB\) eigenvalues in \([B^2-B,2B^2+B]\), which leaves room for the circle. Its integrated squared resolvent norm is \(O(B^{-1})\). Near the positive real axis use distance \(\gtrsim B+r_B|\arg\zeta|\), and on the left semicircle use distance \(\gtrsim r_B\). The negative spectrum has magnitude at most \(C(2+|m|+|j|)^2\).

The bounded variation of the pencil over the complex unit neighborhood of \(I_j\) is \(O(2+|m|+|j|)\). The resolvent identity therefore continues each circle projection there, with change of norm at most \(C(2+|m|+|j|)/B\). Take the first inner projection and then consecutive differences for the groups. At a real \(\alpha\in I_j\) a group has orthogonal range \(E\), scale \(1+\ell+|\alpha|\asymp B\), and projection \(\Pi(\alpha)\). The shift \(A(\alpha)+16(1+\alpha^2)\) on it is positive and comparable to \(B^2\). For the first group the lower bound follows from the round min–max estimate and the added positive multiple of \(1+\alpha^2\), using \(|m|\le\ell\). For higher groups use their inner circle. The constants include the fixed multiplier defining \(B_0\).

In the coordinates \(S(z)=\Pi(z)|_E\), the matrix \(A_b(z)=S(z)^{-1}A(z)S(z)\) satisfies
\[
 A_b(z)-A_b(\alpha)=S(z)^{-1}\Pi(z)(A(z)-A(\alpha))|_E .
\]
The maps \(S,S^{-1}\Pi(z)\) are bounded uniformly on a fixed disk about \(\alpha\). Thus \(A_b\) has norm \(O(B^2)\), its first two derivatives cost \(O(B)\), and \((A_b+16(1+z^2))^{-10}\) has norm \(O(B^{-20})\) on a smaller disk. One can extract this factor and its first two Taylor coefficients by applying \((A(z)+16(1+z^2))^{10}\) to the input before projection. This differential operator uses at most twenty round and time derivatives in total. The term \(mz\) represents one derivative of each kind. The output map \(S(z):E\to H^4(S^2)\) costs \(CB^4\), including these two Taylor coefficients. For this estimate apply \(A_0=A(z)-(A(z)-A_0)\) twice to \(S(z)w\). The bounded multiplication and its fixed angular derivatives cost \(O(B^2)\), and \(A(z)S(z)=S(z)A_b(z)\). The intermediate \(H^2\) bound followed by the \(H^4\) elliptic estimate gives the assertion. Cauchy's inequality here uses only the angular pencil. All group estimates are made on the common interval projection, so its values and derivatives in a frequency integral are well defined. [Riesz projections and the shifted angular bound](derivations.md#351-holomorphic-groups-of-angular-levels)

## 2. A coarse real Green estimate

In this section \(\alpha d\ne0,\ d=2\alpha-m,\ \sigma=\min(1,|\alpha|,|d|)\). Put
\[
 T=C_2 B^2,\quad a_0=\log(|d|/T),\quad b_0=\log(T/|\alpha|),
 \quad w(y)=1+\min(|y|,y-a_0,b_0-y)\quad(a_0\le y\le b_0).
\]
Take \(C_2\) sufficiently large. Let \(K\) be the radiating Green matrix in the group with unit derivative jump, using \(dy'\) in the source. Radiation means ingoing into the future horizon and outgoing at infinity. On the two closed ordered triangles in \([a_0,b_0]^2\),
\[
 \big\|(T^{-1}\partial_y)^i(T^{-1}\partial_{y'})^j K_\alpha(y,y')\big\|
 \le CB\, w(y)w(y'),\qquad i,j\in\{0,1\}.
 \tag{R3}
\]
We give the argument since polynomial dependence on \(B\) is essential. The sharper turning-point gain of (400) [not included] is unnecessary here.

Reverse frequency and azimuth and reflect the polar angle if necessary, so \(\alpha>0\). For a scalar real level write \(k_r=k_b\) in the formulas below, \(d_0=\lambda-1/4,\ C=d_0^2+4\alpha(m-\alpha)\). For \(\lambda\ge\varepsilon B^2\) and large \(B\), \(C\asymp B^4\). The current
\[
 J=k_b|u'|^2+[k_b(k_b^2-\lambda)+k_b''/2]|u|^2
   -s(d_0-2k_b^2)\Im(\bar u u')-k_b'\Re(\bar u u')
\]
is constant without forcing. Its variation for (R2) is \(2k_b\Re(\bar u'g)-s(d_0-2k_b^2)\Im(\bar ug)-k_b'\Re(\bar ug)\). At a unit impulse use the average of the two derivative traces. These statements follow from \(k_b'''=k_b'\). On either monotone arm past \(|k_b|=K_0B\), put
\[
 v=(d_0-2k_b^2-is k_b')u+2is k_bu',\qquad
 \psi=|k_b|^{-1/2}(u,v/\sqrt C)^t .
\]
Apart from forcing its matrix is \(-is\left(\begin{smallmatrix}h&b\\-b&-h\end{smallmatrix}\right)\), \(h=k_b-d_0/(2k_b)\), \(b=\sqrt C/(2k_b)\). The real symmetric matrix with diagonal one and off-diagonal \(b/h\) symmetrizes it. For large fixed \(K_0\), \(|b/h|\le1/2\) and its total variation on each arm is at most \(1/2\). The homogeneous transfer in \(\psi\) is bounded both ways by integrating the symmetrized quadratic norm. A unit impulse at \(z\) on that arm costs \(O(B^{-2}\sqrt{|k_b(z)|})\) in \(\psi\). The two arms enclose a fixed enlargement of \([-1,1]\). Increasing \(K_0,C_2\) also encloses any fixed compact observing annulus in \([a_0,b_0]\).

The identity \(4k_b J=|v|^2-C|u|^2\) relates the two pure radiating amplitudes to flux. Normalize an amplitude as the limiting norm of \(\psi\) on its arm. One component alone has nonzero limiting modulus on a pure wave, and \(4|J|/C\) equals the amplitude squared. This follows by inserting the two pure waves of powers \(1/2,-3/2\) in the two rows. For the larger wave the leading \(k_b^2u\) terms cancel. The next cancellation follows by substituting \(u=\sqrt{|k_b|}e^{-is\int k_b}a\) in (R2), giving \(2is k_b a'=-d_0 a+O(1/|k_b|)\). Pure waves have the differentiated asymptotic expansion at that end. The outgoing fluxes have opposite signs when \(d>0\), and equal signs when \(d<0\), because their phase directions are opposite and the sign of \(k_b\) reverses only in the latter case. [Current, end expansions and forcing normalization](derivations.md#141-pairing-the-two-spins-on-an-oscillatory-end)

More explicitly the two fluxes, on pure outgoing ends, satisfy
\[
 \frac{4J_R}{C}=s\,\mathrm{sgn}(\alpha)A_R^2,\qquad
 \frac{4J_L}{C}=-s\,\mathrm{sgn}(d)A_L^2 .
\]
To see the signs, the large wave has phase \(-s\int k_b\,dy\) in the exponential \(e^{i(\cdot)}\). Inserting \(u=\sqrt{|k_b|}e^{-is\int k_b}a\) gives \(v/\big(\sqrt{|k_b|}e^{-is\int k_b}\big)=d_0a+2is k_ba'=O(|k_b|^{-1})\). The small wave has phase \(+s\int k_b\,dy\) and \(v=(-4k_b^2+O(|k_b|))u\). Thus the large and small waves contribute the negative and positive signs, respectively, to \(4k_bJ\). The right radiation phase is \(+\int k_b\,dy\), the left one \(-\int k_b\,dy\), including when \(d<0\). This uses the end powers and differentiated remainders in (R5). [Paired current identity](verify_paired_inverse.py) · [Direct spin and flux algebra](check_superradiance.py)

For a unit impulse in the core let \(A\) be the sum of the two normalized end amplitudes and \(D_1=C'(B^{3/2}A+1)\). Inward propagation of \(\sqrt{|u'|^2+(k_b^2-\lambda)|u|^2}\) from each section in the allowed parts costs \(O(1)\). The derivative of \(k_b^2-\lambda\) has favorable sign there, and the remaining logarithmic cost is at most a constant times \(\int_{\sqrt\lambda}^{K_0B} dv/\sqrt{v^2-\lambda}=O(1)\). Stop at a turning point or the sole minimum if the entire core is allowed. The impulse changes the square-root energy by at most one. On the forbidden interval \(f=|u|\) obeys \(f''\ge(\lambda-k_b^2)f-\delta_z\) in distributions, by differentiating the modulus or using regularized moduli. Its endpoint slopes therefore bound all its one-sided slopes by \(CD_1\). The same slope bound holds in the allowed pieces by their energy.

There is an anchor \(f(0)\le CD_1\). On \([-1,1]\) a fixed-length subinterval has \(|k_b^2-\lambda|\ge cB^2\) with constant sign. To see the uniformity, the coefficients of \(k_b/B=a e^y+2a+d'e^{-y}\) lie in a fixed compact set and \(\lambda/B^2\in[\varepsilon,C']\). None of these exponential polynomials has its square identically equal to this positive constant. Compactness gives a positive lower bound for the supremum of the absolute difference, and bounded first derivatives give the subinterval. In an allowed subinterval the energy bounds \(f\) somewhere by \(CD_1\). In a forbidden one, integrate the modulus inequality between endpoints, using the two slope bounds and the unit source mass. Transfer that value to zero by the slope bound. The two natural sections also supply anchors, by their arm estimates. If their radii are \(l_*,r_*\), set \(w_*=1+\min(|y|,y-l_*,r_*-y)\) in the core. We have \(f\le CD_1w_*\) and \(|u'|\le CB D_1w_*+C\). The derivative estimate follows by integrated Taylor on a core segment of length \(1/B\), allowing the unit derivative jump.

The flux jump divided by \(C\) costs at most \(C'(B^{-2}D_1 w_*(z)+B^{-3})\). For opposite flux signs this controls \(A^2\). For equal signs \(k_b\) has a zero \(y_0\), with \(0<k_b'(y_0)=\sqrt{4\alpha(m-\alpha)}\le m\). The exact formula \(k_b(y_0+v)=k_b'(y_0)\sinh v+2\alpha(1-\cosh v)\) gives a fixed-width forbidden collar there with \(\lambda-k_b^2\ge cB^2\). Choose two disjoint closed subintervals of fixed positive length strictly inside the collar, one on each side of its center. For every source point \(z\) at least one of these intervals lies strictly on one side of \(z\). In its interior \(f''\ge\gamma^2 f\) with \(\gamma\asymp B\). At both endpoints its outward slope is at most \(D_1\). On an interval of width \(2b\) and center \(q\), comparison with \(D_1\cosh(\gamma(y-q))/(\gamma\sinh(\gamma b))\) gives \(|u|\le C B^{-1} e^{-cB}D_1\) on the middle half. Indeed subtract this comparison function, multiply the differential inequality by the positive part, and integrate. The boundary terms are nonpositive. Taylor's formula on length \(1/B\) gives \(|u'(q)|\le C e^{-cB}D_1\). Here \(|k_b|+|k_b'|+|k_b''|\lesssim B\) and \(\lambda\asymp B^2\), so inserting the two bounds in *all* terms of the current gives \(|J(q)|/C\lesssim B^{-3}e^{-cB}D_1^2\). This value is the current at the end on the same side of the impulse. Its magnitude and the jump therefore bound both end currents. In detail, with \(W=w_*(z)\ge1\), the sign formulas and the bounds just obtained give
\[
 A^2\le C'B^{-2}W(B^{3/2}A+1)+C'B^{-3}+C'e^{-cB}A^2 .
\]
For equal signs the sum of the two end magnitudes costs at most twice the controlled end magnitude plus the absolute jump. When the forcing lies between the two subintervals, this argument controls both end magnitudes separately. The explicit estimate (R69) [not included] below gives their exponential smallness uniformly up to both ends of the superradiant frequency range. With opposite signs their sum is the absolute jump itself. Absorb the last term at large \(B\), then use Young's inequality on \(C'B^{-1/2}WA\). This gives \(A\le C' B^{-1/2}W\) and \(D_1\le C'B W\). This gives the claimed core-to-core value bound, and an arm observation costs only \(C'\sqrt{|k_b(y)|/B}\,w_*(z)\).

For a unit arm source set \(q=B^{-2}\sqrt{|k_b(z)|}\). Each section is within \(O(q)\) in \(\psi\) of the corresponding pure outgoing wave by the arm transfer. There is no core forcing. The same slope and collar bounds now have \(D_1=C'B^{3/2}(A+q)\) and zero added impulse term. The normalized section fluxes differ from their end fluxes by \(O((A+q)q)\). Thus \(A^2\le C'[(A+q)q+e^{-cB}(A+q)^2]\), the last term needed only in superradiance. We obtain \(A\lesssim q\). Two arm arguments cost \(C'B^{-2}\sqrt{|k_b(y)k_b(z)|}\). Core and arm arguments can be interchanged by scalar radial symmetry. On \([a_0,b_0]\) both \(|k_b|\le C'T\) and \(w_*\le w\) in the core, giving (R3) in value.

For \(\lambda<\varepsilon B^2\) at large scale, min–max gives \(\lambda\ge(\ell+1/2)^2-2(|m|+1)\alpha\), hence \(\alpha\gtrsim B\) for small fixed \(\varepsilon\). In superradiance \(\lambda\gtrsim B^2\). On the round complement below \(\ell\), the derivative pair in the completed angular square has norm at least \(\sqrt{\ell(\ell+1)-1}\) times the norm of the input. Shifting its second component by \(-\alpha\sin\theta\) costs at most \(\alpha\le\ell/2\). Min–max thus gives \(\lambda\ge \ell^2/4-2\ell+5/4\ge\ell^2/8\) for \(\ell\ge16\), while the lower labels have bounded \(B\) in this band. The completed square also gives \(\lambda\ge-4\alpha\) everywhere. Thus \(d>0\) and \(k_0=\min k_b=2\alpha+2\sqrt{\alpha d}\gtrsim B\). Taking \(\varepsilon\) small and \(B\) large ensures \(|d_0|\le k_0^2/8,\ |C|\le k_0^4/256\). The following regular diagonalization also works on a compressed angular space. In \((u,v/b_0)/\sqrt{k_b}\) use \(b_0=k_0^2/16\). The matrix before multiplication by \(-is\) has diagonals \(h,-h\) and off-diagonals \(b_0/(2k_b),-C/(2k_b b_0)\). Its eigenvectors are the columns of
\[
 S_0=\begin{pmatrix}1&-b_0/D_b\\-C/(b_0D_b)&1\end{pmatrix},
 \quad D_b=2k_b^2-d_0+\sqrt{(2k_b^2-d_0)^2-C}.
\]
They give real eigenvalues. Since \(D_b\ge15 k_b^2/8\) is monotone in \(k_b\) on each arm, \(\|S_0-I\|_\infty\le1/30\) and \(\int\|S_0^{-1}S_0'\|_\infty\,dy\le2/29\). In eigenvector coordinates integrate the incoming-zero row from each end along its free unit-modulus phase. The two directed integrals of the coupling form a contraction. A unit impulse costs \(O(\sqrt{k_b(z)}/b_0)\) and recovery of \(u(y)\) costs \(O(\sqrt{k_b(y)})\). This proves \(|K|\le C'\sqrt{k_b(y)k_b(z)}/k_0^2\), including \(C=0\). The end conditions follow from the same differentiated pure expansions, since \(S_0\to I\) and each eigenphase differs from \(\pm\int k_b\) by an integrable end correction. [Angular square](derivations.md#51-separation-and-a-uniformly-forbidden-interval) · [Two directed integral equations](sharper_estimates.md#501-a-real-radial-estimate-through-a-vanishing-starobinsky-constant)

At bounded \(B\), real nonthreshold mode stability and continuous dependence suffice on compact parameter sets. Section 3 gives the limiting bounds at the two thresholds. Orthogonal diagonalization at the real frequency proves the group value bound. For the trace derivatives apply integrated Taylor on length \(c/T\) to \(K\) in either argument. The potential costs \(O(T^2)\), the weight changes by a bounded factor, and crossing the source adds at most \(c/T\) to the integrated formula. As a function of \(y\), \(\partial_{y'}K/T\) has a value jump \(-I/T\) and equal derivative traces. The same one-sided Taylor bound applied to it gives the last mixed entry in (R3).

## 3. The two thresholds and the forward solution

Here are the low-index facts used on the real line and on small upper semicircles. Fix a threshold \(\zeta=0\) or \(m/2\). By reflection it suffices to consider \(m\ge0\). Write \(D_z=z(2z-m)\), \(t_R=zx,\ t_L=(2z-m)/x\), and use upper determinations of the two logarithms. Take a scalar angular branch near the real threshold, or a real Lipschitz eigenvalue for the real-only assertion. Write \(\mu^2=\lambda(\zeta)-4\zeta^2\), choosing \(\mu\ge0\) or \(\mu=i\nu,\ \nu>0\). At each end \(e=+1,-1\) the signed limiting outgoing column is
\[
 H_e(t)=(-2i)^{-\kappa_e}t^{-1/2}W_{\kappa_e,\mu}(-2it),
 \qquad \kappa_e=2i\zeta-es .
\]
Indeed its equation in \(t\partial_t\) has potential \((t+2\zeta)^2+2ies t-\lambda(\zeta)\). The unit outgoing exponential at large \(t\) gives this normalization. At \(|t|=1\) the exact column and log derivative differ by \(O(|z-\zeta|+|D_z|)\) from the model on the same ray. This follows by imposing the outgoing phase on \(t+iu,\ u\ge0\), at a fixed large \(|t|\), and propagating on a finite interval. The integral construction with the phase factored out is given explicitly in section 4 below. It is analytic in the bounded coefficients at that large section and uniform for \(0\le\arg t\le\pi\), where \(|t+iu|\ge(|t|+u)/\sqrt2\). [Whittaker connection formulas](https://dlmf.nist.gov/13.14) · [Large-argument expansions](https://dlmf.nist.gov/13.19)

On \(\sqrt{|D_z|}\le|t|\le1\), inserting the exact potential
\((t+2z+D_z/t)^2+2ies(t-D_z/t)-\lambda(z)\) gives integrated absolute error, in \(d\log|t|\),
\[
 E_*=O\big((|z-\zeta|+|D_z|)(1+|\log|D_z||)+\sqrt{|D_z|}\big).
\]
The limiting inward propagator from \(t'\) to \(t\) costs \(C(|t'|/|t|)^\mu\) when \(\mu>0\), by factoring out the growth of the constant diagonalizable indicial matrix and integrating the \(O(|t|)\) remainder. Duhamel and Grönwall give errors \(O(E_*|t|^{-\mu})\) up to this matching point. For imaginary \(\mu\ne0\) the Frobenius matrix and inverse are bounded. At the double root they cost \(O(1+|\log|t||)\), so variation in those coordinates gives errors \(O(E_*(1+|\log|D_z||)^3)\) in value and log derivative. The same estimates apply to a second solution with prescribed bounded data at \(|t|=1\), using the model with those data.

At \(|t_L|=|t_R|=\sqrt{|D_z|}\), let \(\mathcal L=\log z+\log(2z-m)\). The Wronskian in \(y\) of the two outgoing columns has the following leading terms.

- For \(\mu>0\) it is \(-2\mu c_L c_R e^{-\mu\mathcal L}(1+o(1))\), where \(c_e=(-2i)^{1/2-\mu-\kappa_e}\Gamma(2\mu)/\Gamma(1/2+\mu-\kappa_e)\). At zero frequency the denominator argument is positive for the physical and compressed indices used here. At nonzero synchrony it has nonzero imaginary part.
- For \(\mu=0\) it is \(b_Lb_R\mathcal L+O(1)\), with \(b_e=-(-2i)^{1/2-\kappa_e}/\Gamma(1/2-\kappa_e)\ne0\).
- For \(\mu=i\nu\) it is \(2i\nu(A_LA_R e^{i\nu\mathcal L}-B_LB_R e^{-i\nu\mathcal L})+o(1)\). Here \(A_e=(-2i)^{1/2+i\nu-\kappa_e}\Gamma(-2i\nu)/\Gamma(1/2-i\nu-\kappa_e)\) and \(B_e\) uses \(-i\nu\) in place of \(i\nu\). This case occurs only at \(2\zeta=m>0\). On both real lips and in the intervening upper sector \(0\le\Im\mathcal L\le\pi\) locally, since \(\Im D_z=(4\Re z-m)\Im z\ge0\). Gamma recurrence and reflection give
  \[
  |B_L B_R/(A_L A_R)|\,e^{2\pi\nu}
     =\cosh\!\big(\pi(m-\nu)\big)/\cosh\!\big(\pi(m+\nu)\big)<1 .
  \]

In the imaginary-root case the gap in the last formula has a direct lower-bound interpretation. For real \(v\), recurrence and reflection give
\[
 |\Gamma(3/2-iv)\Gamma(-1/2-iv)|
       =|\Gamma(1/2-iv)|^2=\pi/\cosh(\pi v).
\]
The two possible signs of the spin merely interchange these two gamma factors. The moduli of \(\Gamma(2i\nu)\) and \(\Gamma(-2i\nu)\) agree, and each left or right factor \((-2i)^{-2i\nu}\) has modulus \(e^{-\pi\nu}\). This proves the displayed ratio with the chosen logarithm. If \(r_\nu=\cosh(\pi(m-\nu))/\cosh(\pi(m+\nu))\), then throughout the small upper sector the absolute Wronskian is at least
\[
 2\nu |A_L A_R|e^{-\pi\nu}(1-r_\nu)-o(1).
\]
This positive floor is used only for bounded indices. Section 2 supplies the mode-independent polynomial estimate when the indices grow.

These formulas follow by taking the determinant of the two small-\(t\) expansions with opposite \(y\)-derivative signs. The error bound at the double root tends to zero even after multiplication by another logarithm. Positive half-integer indices at zero frequency use only the leading singular power. At a common threshold the two signed logarithms must be retained separately. [Connection and determinant calculation](sharper_estimates.md#58-a-direct-bound-on-the-small-upper-semicircles) · [Gamma identities](https://dlmf.nist.gov/5.5)

For the extended real kernel, throughout the overlap where \(|t_e|\le1\) put \(v=\log(1/|t_L|)\) and \(S_1=-\log|D_z|\). The potential differs from the constant indicial one by \(O(e^{-v}+e^{v-S_1}+|z-\zeta|)\). Its integral is uniformly bounded. In the real positive-index case the left and right columns cost \(C e^{\mu v}\) and \(C e^{\mu(S_1-v)}\), so the ordered product divided by the Wronskian is bounded. The imaginary-index columns are bounded. At the double root their costs are \(C(1+v)\) and \(C(1+S_1-v)\). In the Duhamel inequality the free linear convolution divided by its final linear weight costs at most \(1+\min(v',S_1-v')\) at each intermediate point \(v'\). The product of this weight with the potential error is integrable uniformly. Division by \(1+S_1\) bounds the ordered kernel by \(Cw(y)w(y')\), since at this nonzero threshold the regular end of the overlap stays at a bounded \(y\). The finite extensions from \(|t_e|=1\) to \(T\) have bounded log length at bounded \(B\). Transferring value and slope there proves the bounded-index part of (R3). The same column bounds apply to their log derivatives. If \(D_z\) is separated from zero use compactness and the real mode theorem.

For compact observers and sources the upper-sector kernel at **fixed finite angular dimension** is bounded as well. At \(m\ne0\) one end stays regular. Complete its outgoing column to a basis by independent data at a fixed compact radius. At the overlap midpoint both Wronskians expressing the other column in that basis cost \(O(|D_z|^{-\mu})\), \(O(1+|\log|D_z||)\), or \(O(1)\) respectively. In the logarithmic case use the bounded log slopes and the preceding quantitative errors. The denominator just computed cancels the cost. At \(m=0\), compact \(y\)'s are within bounded distance of the midpoint and the two \(O(|D_z|^{-\mu/2})\) factors cancel. Finite-dimensional angular branches at a real point can be chosen analytic with a bounded diagonalizer. Indeed isolate the distinct eigenvalues by Riesz projections, transport their bases unitarily on the real axis, subtract the scalar trace on each block, and divide by the first nonzero Taylor power. The resulting nonscalar Hermitian constant splits into smaller blocks. Induction proves the assertion.

For the passage to forward evolution fix \(m\) here only. Compress the entire spin equation, including its time coefficient, onto the first \(n\) angular eigenfunctions **at \(m/2\)**. On the real line the large-index proof of (R3) applies uniformly to these trial spaces. The angular lower bounds are quadratic-form or min–max bounds on subspaces. The upper bound follows by comparison with the diagonal operator at \(m/2\), whose difference from \(A(\alpha)\) costs \(O((|m|+|\alpha|+1)^2)\). At synchrony every included low eigenvalue is exactly the corresponding physical eigenvalue, including a possible zero indicial root. At zero \(m\ne0\), the compressed eigenvalues of \(A_0\) are at least the round ones and uniformly bounded for each fixed low label by the same comparison. Their positive indices range in a compact subset of \([3/2,\infty)\). The growing-power estimate and the Wronskian floor above are uniform there. One way to see uniformity of the Whittaker leading vector across integral root differences is to propagate the limiting model in its two constant indicial projections. After multiplying by \(|t|^\mu\), the growing coefficient has an integrable \(O(|t|)\) derivative in log radius, uniformly on this compact set. The other coefficient in these scaled variables tends uniformly to zero by convolution with \(e^{-2\mu v}\). The nonzero limiting growing coefficient is the displayed continuous gamma quotient. The trial eigenvalues change by \(O_m(|\alpha-\zeta|)\) near either threshold, uniformly in \(n\), by the bounded angular perturbation. Thus compact real Green bounds \(C_m(1+\ell+|\alpha|)\) hold on every retained level. No uniformity in \(n\) of the *complex* threshold expansions is required.

For completeness, the finite-dimensional kernel is causal. Above the real axis each compressed angular eigenvalue, in the original Teukolsky convention \(A_s=\lambda-(s+1/2)^2-z^2+2mz\), obeys for its unit eigenvector \(v\)
\[
 \Im(\bar z A_s)=-\Im z\,[\langle v,(A_0-(s+1/2)^2)v\rangle
                                   +|z|^2\|\cos\theta\,v\|^2]<0 .
\]
The first term is nonnegative and multiplication by \(\cos\theta\) has trivial \(L^2\) kernel. Comparison of the radial operators shows that the parameter in equation (2.10) of the cited paper is \(A_s\). Its mode theorems allow every real radial parameter on the nonsingular real axis and every parameter satisfying the displayed strict inequality in the open upper half-plane. They therefore exclude a zero Wronskian for each compressed eigenvalue. For holomorphy at a collision, fix \(z_0\) above the real axis. In the independent scalar separation variable \(\lambda\), draw small disjoint circles around the distinct eigenvalues of \(A_n(z_0)\). End dependence by (R5), followed by finite-interval ODE dependence, makes the scalar ordered kernel holomorphic in \((z,\lambda)\) on neighborhoods of the closed disks, because the Wronskian is nonzero at their centers and the disks can be shrunk. The contour integral of this scalar kernel times \((\lambda I-A_n(z))^{-1}\), summed over the circles and divided by \(2\pi i\), is the matrix kernel locally in \(z\). The holomorphic matrix calculus gives its equation, radiation conditions and identity jump even on a Jordan block. [Teixeira da Costa, Definition 2.1 and Theorems 4.1–4.2](https://arxiv.org/abs/1910.02854)

#### A uniform upper-half-plane estimate for the finite angular approximation

The large semicircle can be controlled directly on the angular vector space, including at collisions of angular eigenvalues. In this paragraph \(z\) is complex frequency and \(y,y'\) are logarithmic radii. Fix \(m\) and any finite angular trial space at this azimuth. Write its compressed pencil as
\[
 A(z)=A_c+zV+z^2U,\qquad 0\le U\le I,\quad
 \|V\|\le2(1+|m|),\quad N=1+|m|+\sqrt{\|A_c\|}.
\]
Here \(A_c\) is the compression of the shifted round operator, and all three coefficients are Hermitian. Set \(p=x+2+2/x\). In the closed upper half-plane, whenever \(|z|\ge1024N\), the matrix Green kernel satisfies
\[
 \|K_z(y,y')\|\le
 \frac{3\sqrt{p(y)p(y')}}{|z|}
 \exp\left(-\tfrac45\Im z\,
                 \left|\int_{y'}^y p(v)\,dv\right|\right).              \tag{R53}
\]
This bound is independent of the angular dimension. For the first \(n\) levels at synchrony, min–max and \(\|A(m/2)-A_0\|\le m^2+|m|\) give
\(\|A_c\|\le(\max(1,|m|)+n-1/2)^2+2(m^2+|m|)\). Thus the required circle radius grows at most linearly with \(n+|m|+1\).

Put \(w=1/z,\ H=p-wm/x,\ k=zH,\ a=w^2(A(z)-I/4),\ c=a^2+4w^2(mw-1)I\). All radial matrices below are commuting functions of the single matrix \(a\) at fixed \(z\); their norm estimates use the unmodified Hilbert norm on the trial space. For \(|w|\le1/(128N)\),
\[
 |H/p-1|\le1/256,\quad |H'|\le257p/256,\quad
 \|a\|\le33/32,\quad \|c\|\le9/8.
\]
Indeed \(p\ge2+2\sqrt2>24/5,\ |p'|\le p,\ 1/x\le p/2\), and \(a=U+wV+w^2(A_c-I/4)\). Define the square root by its convergent binomial series about \(I\),
\[
 R=\big(I-a/H^2+(a^2-c)/(4H^4)\big)^{1/2},\qquad Q=(H/p)R,\qquad q=zpQ.
\]
The perturbation of \(I\) under the square root has norm less than \(1/16\), by the preceding bounds. Binomial majorization gives \(\|R-I\|<1/24,\ \|R^{-1}\|<21/20,\ \|Q\|<9/8\). The coefficients \(Q_j(y)\) in the Taylor series of \(Q\) at \(w=0\) are Hermitian, since \(Q\) is Hermitian for real \(w\). Cauchy's inequality gives \(\|Q_j\|\le(9/8)(128N)^j\), uniformly in radius. In \(q/p=zQ_0+Q_1+\cdots\), the constant correction has vanishing imaginary part, and
\(|\Im z^{1-j}|\le(j-1)|z|^{-j}\Im z\) for \(j\ge2\). In the sense of Hermitian quadratic forms, with \(\rho_0=128N/|z|\le1/8\),
\[
 \Im q\ \ge\ (\Im z)p
 \left[\sqrt{1-\|U\|/p^2}
        -\tfrac98\rho_0^2/(1-\rho_0)^2\right] I
 \ \ge\ \tfrac45 (\Im z)p I .
\]
This calculation controls nonnormal angular matrices at complex frequency.

Use \(d_0=A(z)-I/4,\ C=d_0^2+4z(m-z)I\) and the vector \(Y=k^{-1/2}(u,v/z^2)^t\) with \(v\) from section 2; the choice of square root along the radial line is continuous. Its homogeneous evolution matrix is \(-is\mathcal H\) with diagonal \(h,-h\), \(h=k-d_0/(2k)\), and off-diagonals \(z^2/(2k),-C/(2kz^2)\). Introduce
\[
 B_d=(2H^2 I-a+2H^2 R)^{-1},\qquad
 S=\begin{pmatrix}I&-B_d\\-c B_d&I\end{pmatrix}.
\]
Then \(S^{-1}\mathcal H S=\operatorname{diag}(q,-q)\), by \(q^2=h^2-C/(4k^2)\). Dividing \(B_d^{-1}\) by \(4H^2\) gives a matrix within \(1/16\) of \(I\). Hence \(\|B_d\|<(3/10)p^{-2}\), and \(\|S-I\|<1/50\). Differentiating the identity \((2H^2R)^2=(2H^2I-a)^2-c\) gives \(B_d'=-2(H'/H)R^{-1}B_d\). Thus \(\|S'\|<(3/4)p^{-2}\) and \(\|S^{-1}S'\|<(4/5)p^{-2}\). Since
\(\int_{\mathbb R}p^{-2}dy\le\int_0^\infty x(x^2+2)^{-2}dx=1/4\), the total coupling has norm integral at most \(1/5\).

In the variable \(S^{-1}Y\), propagate the \(+iq\) row forward from the left and the \(-iq\) row backward from the right. The free evolution in either directed interval has norm at most \(\exp[-(4/5)\Im z\,|\int p|]\), by differentiating its squared Hilbert norm. At each fixed observer the two integrals use disjoint source intervals, so this free inverse maps \(L^1_y\) to \(L^\infty_y\) with norm at most one. The same holds with the exponential weight \(\exp[(4/5)\Im z\,|\int_{y'}^y p|]\) by the triangle inequality. The integral equation for the off-diagonal and diagonal coupling \(-S^{-1}S'\) is a contraction of norm at most \(1/5\). The unit impulse at \(y'\) has size at most \((50/49)2\sqrt{|k(y')|}/|z|^2\) in these variables. Recovering \(u(y)\) costs at most \((51/50)\sqrt{|k(y)|}\). The Neumann factor \(5/4\) and \(|k|\le(257/256)|z|p\) give (R53). At positive height the outgoing Green column and its polynomially rescaled derivative decay at both ends by their pure end expansions. They satisfy the same unweighted directed equations by integration from the ends. Uniqueness of the unweighted fixed point identifies them with the weighted solution just constructed. At the regular real boundary take the continuous limit.

The more precise imaginary-part inequality also gives a radial propagation time. In the directed equations retain the full positive scalar lower bound on \(\Im q\) above. On fixed compact radii the exponential in (R53) can then be replaced by
\(\exp(-d_U\Im z+O_{N,y,y'}(\Im z/|z|^2))\), where
\(d_U=|\int_{y'}^y\sqrt{p(v)^2-\|U\|}\,dv|\). In particular every compression has \(d_U\ge d_{\rm opt}:=|\int_{y'}^y\sqrt{p(v)^2-1}\,dv|\). The same bounds hold on both radial orderings. [Exact matrix inequalities and two complex-frequency boundary calculations](verify_uniform_complex_arc.py)

For a smooth compact time test supported in \(t<d_{\rm opt}\), close the integral of its negative-exponential transform times the kernel in the upper half-plane. The test transform is bounded by a fixed inverse power of \(|z|\) times \(e^{(\sup t)\Im z}\) by time integration by parts. The large arc therefore vanishes by the preceding bound. The small arcs vanish by the fixed-dimensional threshold bounds. Thus the real inverse at every cutoff is causal. At fixed nonsingular real frequency the trial spaces, nested and dense in the angular form norm, give convergence of any fixed low eigenvalue and spectral projection by min–max and form compactness. The end columns depend continuously on the separation parameter. The compact real bound \(C_m(1+\ell+|\alpha|)\) controls the omitted high levels on a smooth angular input by one extra angular power. More explicitly \(A_n(\alpha)+16(1+\alpha^2)\) dominates \(c(1+\ell+|\alpha|)^2\) on a level, and its first power applied to the projected input has norm bounded by \(C_m(1+|\alpha|)^2\) times the input \(H^2\) norm. This follows by writing \(A_n(\alpha)=A(m/2)|_{V_n}+P_n(A(\alpha)-A(m/2))|_{V_n}\). Hence the truncation error of the output levels \(\ell>L\) is \(O_{m,\alpha}(1/L)\) on each smooth input. These bounds give dominated convergence against a smooth compact time test. The physical real kernel on compact observers and sources consequently has the distributional time support
\[
 \operatorname{supp}_t\mathcal F^{-1}K_m(\cdot;y,y')
    \ \subset\ \left[\left|\int_{y'}^y\sqrt{p(v)^2-1}\,dv\right|,\infty\right).
                                                                         \tag{R54}
\]
In particular it is causal. The lower limit in (R54) is independent of the azimuth.

#### An upper-half-plane bound on the full angular space

The high Laplace line has a second construction in physical time. It gives a bound uniform in *all* time and angular frequencies above that line. Let \(\eta=\Im z>3\), in mass-one units. For each spin and all exterior \(y,y'\), the finite-energy Green operator on the full angular space satisfies
\[
 \|K_z(y,y')\|_{L^2(S^2)\to L^2(S^2)}
 \le \frac{2}{\eta-3}\,\exp[-(\eta-3)d_{\rm opt}(y,y')] .            \tag{R55}
\]
The same estimate holds for every orthogonal angular form compression within a fixed azimuth, uniformly in its dimension. It includes complex frequencies whose real part is synchronous at the horizon. This proof of (R55) is independent of the real-axis and threshold estimates. Finster and Smoller give a high-imaginary-frequency Hamiltonian resolvent bound in their fixed-azimuth, subextremal setting. Here the norm is the angular operator norm between two individual radii and the exponent records their optical separation. [Finster–Smoller, §4](https://arxiv.org/abs/1606.08005)

Use \(\Omega=(xp)^{-1}=(x^2+2x+2)^{-1}\) and \(D=\partial_t+im\Omega(y)\) in one azimuth. The scalar coefficient \(\Omega\) commutes with every angular operation. Put \(P=p^2I-U,\ \kappa=\sqrt{p^2-1},\ A_*=A(m\Omega)\), \(H_*=2m(I-\Omega U)-2s\cos\theta\), with multiplication compressed when appropriate. Expanding \(k=p(z-m\Omega)\) and \(A(z)\) in powers of \(z-m\Omega\), the time equation is exactly
\[
 P D^2u-u''+A_*u+(2s p'-iH_*)Du+2is m p\Omega' u=-g .
\]
The self-adjoint \(H_*\) drops out after testing with \(Du\). For \(B_*=A_*+10I\) one has \(B_*\ge(1+m^2/8)I\). In fact the round angular derivative pair of §2.1 has norm at least \(|m|\|u\|\). Subtracting \(m\Omega\sin\theta\,u\) in the second component and using the completed square of §1 gives \(A_*\ge m^2/4-2|m|+5/4\), because \(0<\Omega<1/2\). The claimed lower bound follows by completing the square in \(|m|-8\). Define
\[
 e=\|P^{1/2}Du\|^2+\|u'\|^2+\langle u,B_*u\rangle,\qquad
 J=2\Re\langle u',Du\rangle .
\]
The inner product here is conjugate linear in the first argument. Then \(|J|\le e/\kappa\), and
\[
 \big|\partial_t e-\partial_y J+2\Re\langle Du,g\rangle\big|\le6e .
                                                                    \tag{R56}
\]
Indeed the four terms to bound are \(4|p'|\|Du\|^2\), \(20\|u\|\|Du\|\), \(4|m|p|\Omega'|\|u\|\|Du\|\), and \(2|m\Omega'|\|u\|\|u'\|\). The last comes from commuting \(D\) with the radial derivative. Their costs in units of \(e\) are at most \(1,5/2,3/2,3/4\), respectively. Use \(\kappa>4,\ 4|p'|\le\kappa^2,\ p/\kappa<21/20\), and \(|\Omega'|\le1/4\); the last follows from \((x^2+2x+2)^2-8x(x+1)=x^4+4x^3+4\).

For the stationary solution with source \(h\delta_{y'}\), replace \(D\) by \(D_z=-i(z-m\Omega)\). Off the source (R56) gives \(J'\ge2(\eta-3)e\). On the left of the source \(J\ge0\), and on the right \(J\le0\), using the zero limit at the respective outer endpoint for the finite-energy solution. In fact \(J\in L^1\) and it is monotone on each side. The inequality \(e\ge\kappa |J|\) gives
\[
 |J(y)|\le |J(y'\pm)|e^{-2(\eta-3)d_{\rm opt}(y,y')},\qquad
 \int_{\text{outward from }y}e\le \frac{|J(y)|}{2(\eta-3)} .
\]
The outward half-line stays on the same side of the source. Write \(b=|z-m\Omega(y')|\). At every radius,
\[
 b\le |z-m\Omega(y)|+|m|/2
   \le \tfrac32\sqrt{\kappa^2|z-m\Omega(y)|^2+m^2/8},
\]
by Cauchy–Schwarz and \(\kappa^{-2}+2<9/4\). Thus \(e\ge \|u'\|^2+(2b/3)^2\|u\|^2\), and integration of the derivative of \(\|u\|^2\) from the outer endpoint yields \(\|u(y)\|^2\le3|J(y)|/[4b(\eta-3)]\). At the impulse the two absolute fluxes add to the modulus of the jump, at most \(2b\|h\|\|u(y')\|\). Using their smaller value in the last inequality at \(y'\) gives \(\|u(y')\|\le3\|h\|/[4(\eta-3)]\). Using the sum for either outward estimate then gives (R55), since \(3/\sqrt8<2\).

For existence and passage to the full angular space one may work entirely on this Laplace line. At fixed \(m,z\) use the form domain
\[
 \mathcal X_m=H^1_y L^2_\Omega\ \cap\ L^2_y\operatorname{Dom}(A_0^{1/2})
                    \ \cap\ L^2(p^2dy\,d\Omega).
\]
Its squared norm is equivalent to \(\int e\), by \(|z-m\Omega|\ge\eta\), boundedness of \(A_*-A_0\) at fixed \(m\) and the lower bound on \(B_*\). Let \(L_z=-\partial_y^2+A(z)-k^2-2is k'\). The form \(b_z(v,u)=\int\langle D_z v,L_z u\rangle dy\) has its radial and angular second derivatives interpreted by integration by parts. It is bounded on \(\mathcal X_m\), since \(D_z,D_z'\) are bounded and \(|k|+|k'|\lesssim_{m,z}p\). Applying (R56) to a compact test vector at time frequency \(z\) with \(g=-L_z u\), then using density, gives \(\Re b_z(u,u)\ge(\eta-3)\int e\). The functional \(-\langle D_z v(y'),h\rangle\) is bounded by the one-dimensional trace. Coercivity gives a unique weak solution; multiplication by \(D_z\) is an isomorphism on this domain. The same argument works on each finite angular trial space. There the stationary equation gives the classical one-sided flux calculation above. Round spectral cutoffs are dense in \(\mathcal X_m\). Galerkin orthogonality and coercivity bound the error by a fixed multiple of the best approximation error, at each fixed \(m,z\). Convergence in \(H^1_y L^2_\Omega\) passes the point evaluations to the limit. Finally the norm of the orthogonal sum over azimuths is the supremum of the individual norms. This gives the stated full-space bound.

For a smooth compact spacetime source, the forward spin solution has energy square root \(O(e^{3t})\) after forcing by (R56), first on finite domains and then on the line. In particular its transform at \(\eta>3\) supplies the same variational solution. For the weighted \(p u\) term in the transform one can integrate \(D u\) in time at fixed radius: its transform is \(D_z\widehat u\), with \(|D_z|\ge\eta\), and \(P^{1/2}Du\) has the energy bound. For the local uniqueness used on the real axis, integrate (R56) on a shrinking interval with each boundary traveling inward at speed \(1/\kappa\); the flux inequality and Grönwall give uniqueness from zero past data. Both ends are at infinite optical distance. The causal synthesis from (R54) solves the equation by the unit jump; compactly supported smooth inputs permit differentiation by (R3) and (R2). Hence it coincides with forward evolution. Section 5 treats the Cauchy source that reaches the horizon. [Exact energy identities and independent complex-frequency tests](verify_all_mode_laplace.py)

## 4. Two derivatives of the real inverse

Fix a real \(\alpha\) and group. In taking derivatives, **hold \(a_0,b_0,T,w,y,y'\) fixed** at their values for that base point. All angular matrices use the moving coordinates of section 1. Write \(V^{[j]}=(\partial_\alpha^j V)/j!\), and use the same divided Taylor coefficient convention for other quantities. For \(j=1,2\),
\[
 \int_{a_0}^{b_0}w^2\|V^{[j]}\|\,dy\le C T^2\sigma^{-j}.
 \tag{R4}
\]
In fact with \(p=x+2+2/x=\partial_\alpha k_r\) we have
\(\sigma p\lesssim \sigma+T(e^{y-b_0}+e^{a_0-y})\), \(|p'|\le p\), \(|k_r|\lesssim T\). The integrals of \(w^2\) times either endpoint exponential are bounded, using \(w\le1+\operatorname{dist}(y,e)\) at each endpoint \(e\). Also \(\sigma\int w^2\lesssim \sigma(1+\log(T/\sigma))^3\lesssim T\). Insert \(2k_rp+2is p'-A_b'\) and \(p^2-A_b''/2\), respectively.

We record the end estimates needed when differentiating the boundary conditions. On an end put \(\xi=z\) or \(2z-m\), \(\rho=\operatorname{sgn}\xi(\alpha)\), \(l=\rho\xi x^e\) with \(e=+1\) or \(-1\), and \(\varsigma=e\rho s\). Put
\[
 \beta=2\rho z,\quad D_z=z(2z-m),\quad q=l+\beta+D_z/l,\quad
 h_p(l)=l^{\gamma_p}\exp\{ip(l+\beta\log l-D_z/l)\},
 \quad\gamma_p=-1/2-p\varsigma,\quad p=\pm1 .
\]
The end equation in \(l\partial_l\) has potential \(q^2+2i\varsigma(l-D_z/l)-A_b\). The radiation phase has \(p=\rho\). To construct either pure column, write its variation-of-constants coefficients in the elementary pair \(h_\pm\) as \(a_\nu\), and set \(c_\nu=h_\nu a_\nu/h_p\). Direct differentiation gives
\[
 l\partial_l c_\mu=(\gamma_\mu-\gamma_p+i(\mu-p)q)c_\mu
 +\frac{\mu}{\gamma_--\gamma_+-2iq}
 \sum_{\nu=\pm1}\big[\gamma_\nu^2+2i\nu\gamma_\nu(\beta+2D_z/l)-A_b\big]c_\nu .
 \tag{R5}
\]
Integrate from infinity on \(l+ipu,\ u\ge0\), with free pair \(c_p=I,\ c_{-p}=0\). The undesired row's integrating factor has absolute value at most \(C(1+u/|l|)^2e^{-u}\), since \(\Re(1+\beta/l+D_z/l^2)\ge1/2\) there. For \(\Re l\ge T/2,\ |\Im l|\le c'\) the norm of the resulting integral operator is bounded by \(CB^2\int_0^\infty(|l|+u)^{-2}du<1/4\), by increasing \(C_2\). The same estimate holds at the later ray points. This gives analytic dependence of the individual end data. For the pure expansion at any fixed order, insert a polynomial in \(1/l\) multiplying \(h_p\). The leading transport coefficient \(2ip\ne0\) determines the next coefficient, leaving a source of the next lower order uniformly on the ray. Iteration gives the differentiated remainder. In particular the subdominant oscillatory wave is excluded even for a dominant power on the real ray. The signed outgoing construction in section 3 uses \(p=1,\ \rho=1,\ l=\xi x^e\), extending \(0\le\arg l\le\pi\) at bounded parameters by the same upward-ray estimate. [End-column construction](derivations.md#362-continuation-of-the-normalized-end-matrices) · [Differentiated pure expansions](derivations.md#52-polynomial-estimates-from-the-two-asymptotic-ends)

At the fixed section divide each column by \(h_p(T)\), take value and \(y\)-derivative divided by \(T\), and denote the full two-phase trace by \(H_e\). At \(\alpha\) the scalar determinant has modulus two on each orthogonal level. Indeed the Wronskian is the constant determined at infinity, and \(h_+(T)h_-(T)=T^{-1}\). Its inverse thus has bounded norm. At the *fixed physical section*, a change \(|z-\alpha|\le c\sigma/T\) keeps \(l\) within a fixed small distance of \(T\). Equation (R5) proves
\[
 \|H_e(\alpha)^{-1}\|\le C,\qquad
 \|H_e^{[j]}(\alpha)\|\le C(T/\sigma)^j,\quad j=0,1,2 .
 \tag{R6}
\]
Only these individual pure end traces enter (R6). At a physical argument beyond the section write \(l_\alpha=|\xi(\alpha)|x^e\). The value row transferring data from the section costs \(C(l_\alpha/T)^{1/2}\). Its \(j\)-th coefficient costs the same times \(C_j(T/\sigma+x^e)^j\). For this use (R5) on the disk \(c/(T/\sigma+x^e)\). There \(|\Im l|\le2c\), \(|l|\asymp l_\alpha\) and the normalized phase \(h_p(l)/h_p(T)\) costs at most \(C(l_\alpha/T)^{1/2}\). In the phase difference the imaginary part from \(\beta\arg l\) is \(O(B/T)\), that from \(\Im\beta\log(|l|/T)\) is bounded using \(|z-\alpha|\le c/x^e\) and \(l_\alpha\lesssim Bx^e\), and \(|D_z|/T\) is bounded. The inverse of the two-phase trace remains bounded on a smaller disk by (R6) or its Cauchy estimate. This calculation requires no continuation estimate for a *matched* solution.

Write \(K^{[j]}\) for the coefficients of the real kernel in these coordinates. At any fixed nonsingular real frequency these coefficients exist locally by ordinary end dependence, the angular projection and the nonvanishing of the real Wronskian. To **bound** them use only the inverse at \(\alpha\). For fixed interior \(y'\) and a unit input let \(U_j=K^{[j]}(\,\cdot\,,y')v\), \(d_j=\sup_y w(y)^{-1}(\|U_j\|+\|U_j'\|/T)\). At either section the outgoing trace is the pure columns times a coefficient \(c_e\). Denote their Taylor coefficients by \(H_{e,\mathrm{out}}^{[h]},c_{e,j}\). Set \(N_j=d_j+\max_e\|c_{e,j}\|\). From (R3), (R6) and \(w(e)=1\), \(N_0\le CBw(y')\). For \(j\ge1\) the source and the non-pure part of the trace of \(U_j\) are exactly
\[
 -\sum_{h=1}^{j}V^{[h]}U_{j-h},\qquad
 E_{e,j}=\sum_{h=1}^{j}H_{e,\mathrm{out}}^{[h]}c_{e,j-h}.
 \tag{R7}
\]
This follows by differentiating (R2) and the two boundary conditions. The jump was fixed and contributes zero to these sources. In the real Green identity the pure trace \(H_{e,\mathrm{out}}^{[0]}c_{e,j}\) cancels in the boundary Wronskian. The remaining contribution to \(d_j\) costs \(CBT\sum_e\|E_{e,j}\|\), including the observation derivative by (R3). Its volume contribution costs \(CB\sum_{h=1}^j\int w^2\|V^{[h]}\|\,d_{j-h}\). Moreover \(\|c_{e,j}\|\le C(d_j+\|E_{e,j}\|)\) by the real trace inverse. Equations (R4)–(R7) give
\[
 N_j\le C\sum_{h=1}^j \big[BT^2\,\sigma^{-h}+BT(T/\sigma)^h\big]N_{j-h},
 \qquad
 N_j\le C_j B w(y')(B^5/\sigma)^j,\quad j=0,1,2 .
 \tag{R8}
\]
For a scaled source derivative use \(\partial_{y'}K/T\) in this calculation. Its fixed value jump \(-I/T\) and equal slope traces have zero parameter derivative, and its starting bound is the mixed entry of (R3). Taking limits from either ordered triangle permits an argument on a section.

For arguments beyond the two sections apply the value transfer following (R6) in each argument to the corresponding four section traces. For arguments on the same end retain their radial order and use the left and right columns of the ordered product. At \(z=\alpha\) the two column matrices and their Wronskian are commuting functions of \(A_b(\alpha)\). At nearby parameters the same is true at each individual parameter, so treating both arguments before taking the real derivatives preserves the required product order. All factors are finite-dimensional operators on the same angular space.

Consequently with \(X=1+x,\ S=1+x',\ x\ge\delta\), the physical value of either extreme kernel satisfies for \(j=0,1,2\)
\[
 \|\partial_\alpha^j K_{\rm phys}(y,y')\|
 \le C_\delta B X^{-1}(1+x'+1/x')^{1/2}
       \big[C_\delta B^5(\sigma^{-1}+X+S+1/x')\big]^j .
 \tag{R9}
\]
This is an angular \(L^2\) bound with the smooth physical-frame multiplier on the output. Indeed \(w(\log x)\le1+|\log x|\lesssim(1+x+x^{-1})^{1/2}\), and the square-root end transfer obeys the same bound. The frame contributes \(C_\delta X^{-3/2}\). An observation \(y\)-derivative on a prescribed compact exterior interval costs a further \(CT\). Such observers are inside the matching sections, and the derivative of their frame multiplier is bounded. A round \(H^4\) observation costs \(CB^4\) by section 1 and multiplication in regular spin charts. A time derivative costs \(CB\). These operations, including up to two parameter derivatives of the observing maps, cost altogether at most \(CB^6\) for each of the values, first round derivatives, first time derivatives and compact first radial derivatives in the supremum norm. The observation estimate uses \(H^4(S^2)\hookrightarrow C^1(S^2)\). Bounds (R7)–(R9) retain forcing contributions at both radiation boundaries.

## 5. Physical Cauchy data through the future horizon

Multiply the true field by a smooth cutoff \(\chi(\tau)\) equal to zero before \(0\) and one after \(1\) in mass-one units. Each commutator source of the spin equation requires one derivative of the original field. Near \(x'=0\), ingoing coordinates have \(t=\tau+2/x'-2\log x'+\mathrm{const}\), \(\psi=\phi-1/x'\). The regular field is \((x')^{2s}\alpha^{[s]}\), so the radial source is \(P_s g_s\), where \(g_s\) is the penetrating-time transform of a regular commutator source and
\[
 P_s=(x')^{1/2-s-2iz}e^{i(2z-m)/x'} .
\]
Conjugating (R2) by this factor gives the regular operator on a group, with \(D_x=x'\partial_{x'}\), \(b_s=1/2-s-2iz\),
\[
 D_x^2+2b_sD_x-2i(2z-m)\partial_{x'}
 +(1/2-s)^2-4iz(1/2-s)+2z(2z-m)-A_b(z)
 +2z(2z+is)x'+z^2(x')^2 .
 \tag{R10}
\]
All regular physical coefficients are smooth at the axis in spin charts. The commutator and any two penetrating radial derivatives of its regular input have projected angular \(L^2\) size \(O(B^{-20}D(f))\), also with their first two frequency Taylor coefficients in these coordinates. Indeed use the twenty angular-time derivatives from section 1, two radial derivatives and one more for the one-dimensional \(H^1_{x'}\) trace. The commutator uses the twenty-fourth derivative. Time moments up to order two are bounded on the compact \(\tau\)-slab. These estimates follow by the regular finite-time Maxwell energy estimate with null outflow at the horizon, or a bounded extension across the initial horizon for this finite-slab estimate. They hold for each fixed \(m\), uniformly in \(m\), since rotation projection is an \(L^2\) contraction and the regular estimate precedes projection. [Direct conjugation and source](derivations.md#81-the-penetrating-data-as-sources)

For \(s=+1\) remove \(P_+\eta(x')(a+b x')\), with a fixed smooth cutoff equal to one near zero and supported below the observing region. Put \(\gamma=1/4+2iz+2zd-A_b,\ \beta=2z(2z+i),\ d=2z-m\). The first two rows to solve are
\[
 \begin{pmatrix}\gamma&-2id\\\beta&1+2b_++\gamma\end{pmatrix}
 \binom ab=\binom{g_+(0)}{g_+'(0)} .
\]
On a real level the determinant is \(D_*=|\gamma|^2-4\alpha d+8id\alpha^2\). Since \(2\alpha\Re D_*+\Im D_*=2\alpha|\gamma|^2\), its modulus is bounded below when \(|\alpha|\ge1\). For bounded \(\alpha\) and large \(\ell\), min–max gives \(\lambda\gtrsim\ell^2\) and \(|d|=O(\ell)\). On the remaining compact sets the same projection identity excludes every zero at \(\alpha\ne0\), and at zero \(D_*=[\ell(\ell+1)]^2\). The real matrix inverse therefore costs at most \(CB^2\), by its adjugate and orthogonal angular diagonalization. Its first two Taylor coefficients cost \(C_jB^{2+3j}\) by differentiating the matrix identity, since the matrix derivatives cost \(CB\). The residual where \(\eta=1\) is \(P_+\) times
\[
 g_+(x')-g_+(0)-x'g_+'(0)-(\beta b+\alpha^2a)(x')^2-\alpha^2 b(x')^3.
\]
For its values and two real parameter derivatives the resulting source bound is
\[
 C_j (x')^{3/2} B^{4-20} D(f)\,
       [C B^5(1+1/x')]^j .
 \tag{R11}
\]
Use the integral Taylor remainder on the input and the explicit derivatives of \(P_s\), which cost \(O(1+1/x')\) each. The same estimate holds on the fixed transition, up to a collar-dependent constant. Spin minus already has the \(3/2\) power. On the bounded part separated from zero all commutator estimates apply directly, with fixed chart constants.

On \(S=1+x'\asymp R\gg1\) the physical field on an enlarged unit-time slab in the rescaled spatial charts has \(H^h\) size at most \(C R^{-3/2-4}D(f)\) through \(h=24\). For this estimate rescale space **and time** by \(R\). The Kerr coefficients are uniformly smooth in the scaled annuli, with uniformly spacelike horizontal slices. The components in the scaled unit frames of the pulled-back two-form divided by \(R^2\) equal the physical unit-frame components. The ordinary symmetric hyperbolic energy inequality on an enlarged initial annulus therefore gives the stated bound for scaled spacetime derivatives. A time interval of physical length one has bounded scaled duration. The power \(R^{-3/2}\) is the spatial volume conversion and \(R^{-4}\) is the additional data weight. Use the cutoff and unscaled time derivatives afterwards. The functions \(\chi^{(j)}(t)\) on this outer slab have bounded unscaled derivatives.

The extreme unknowns cost \(O(R^{3/2})\) times the physical field, including round derivatives of the frame factors. In the equation for \(U_s\) the coefficient of \(\partial_t^2\) is \(O(R^2)\). The coefficients of the first time derivative and the mixed time–axial derivative are also \(O(R^2)\) by (R2). Pairing with \(\chi(t)\) thus costs at most \(C R^{7/2}\) times the regular field with one derivative in unscaled time or angle. A radial trace on the scaled annulus uses one further derivative. The twenty projected derivatives of section 1 and time moments through order two therefore give
\[
 \|\partial_\alpha^j G_{\rm far}\|\le C_j B^{-20}R^{-2}D(f),
 \qquad 0\le j\le2 .
 \tag{R12}
\]
This proof uses the fixed finite switch throughout the exterior.

It remains to identify the real particular at the inner end with forward evolution. First truncate the raw forcing at a finite outer radius. Fix \(m\) and work locally in time at an exterior observer. With \(d=2z-m\), multiply the plus source by \(d^2\) and instead use the particular \(P_+\eta(c_1x'+c_2(x')^2)\) with
\[
 c_1=id\,g_+(0)/2,\qquad
 c_2=id\,g_+'(0)/4+(1+2b_++\gamma)g_+(0)/8 .
\]
The first two regular rows of this polynomial are \(d^2g_+(0),d^2g_+'(0)\). Before angular projection all coefficients are differential operators in penetrating time and angle. The residual retains the original compact penetrating-time support and is \(O((x')^{3/2})\) on the real line times smooth spectral factors of fixed polynomial cost. Cutting it off at \(x'\ge\epsilon>0\) gives a compact spacetime forcing. The removed part first activates at \(t\to+\infty\) as \(\epsilon\to0\). By (R9) the integrable inner radial envelope for the full residual is \(C x'\) in \(dx'/x'\). Smoothness at fixed outer truncation gives arbitrarily many angular and temporal derivatives for this identification. Thus dominated convergence and section 3 identify the limiting real inverse of this residual with its forward solution.

At each nonsingular real frequency, its value at the observer equals \(d^2\) times the first, bounded-inverse construction. Indeed the difference of the two particulars is supported inside the collar and starts as \(P_+(h_0+h_1x'+O((x')^2))\) with \(\gamma h_0-2id h_1=0\). The left pure column has the same first two normalized coefficients in this ratio by (R10). The boundary Wronskian of the difference with that column is \(P_+^2 O((x')^2)=O(x')\) on each real level. This uses the differentiated pure expansion. Integration of the differential image against the ordered kernel gives zero at the exterior observer. It follows that \((2i\partial_t-m)^2\) annihilates the difference of the first real synthesis and the forward field there. The former tends to zero as \(t\to-\infty\) by its integrable frequency envelope, and the latter vanishes there. A function \((a+bt)e^{-imt/2}\) with this property vanishes. For spin minus take the compact residual limit directly. Finally remove the outer truncation. For fixed observers and finite time the domain of dependence excludes all sufficiently distant sources on the slab, and (R9), (R12) give absolute convergence of their real integrals. This order of limits permits data of finite \(D(f)\) without bounds on higher derivatives at spatial infinity. [Local horizon particular and the two time derivatives](sharper_estimates.md#423-reflected-signals-and-a-horizon-reaching-source)

## 6. Time, azimuth and radius

Let \(F_I(\alpha;x,x')\) be a grouped integrand for either physical extreme in any of the observations following (R9). Its radial measure is \(dx'/x'\). Absorbing harmless fixed transition constants, put \(h(x')=x'\) on the inner collar, \(h=S^{-3/2}\) at large radius, and \(h=1\) on the compact part between them. For \(a=\operatorname{dist}(\alpha,\partial I_j)\) the two thresholds lie on the half-integer grid, so \(\sigma^{-1}\le C/a\). From (R9), (R11), (R12) we have
\[
 \|\partial_\alpha^j F_I\|
 \le C_\delta H [C_\delta B^5(a^{-1}+L)]^j,\quad
 H=B^{-9} D(f)X^{-1}h(x'),\quad L=X+S+1/x',\quad j=0,1,2 .
 \tag{R13}
\]
The exponent \(-9\) is \(1+6+4-20\), counting the radial kernel, observation, two source coefficients and projected regularity. A derivative of a smooth angular output factor is covered by the same bound. The term \(1/x'\) includes the derivative of the penetrating phase. In particular the threshold cost adds to the spatial costs inside the parentheses.

For a Banach-valued integrand obeying (R13), with \(u=|t|/(C_\delta B^5)\),
\[
 \left\|\int_{I_j}e^{-it\alpha}F_I(\alpha)\,d\alpha\right\|
 \le C_\delta H\left[(1+u)^{-1}+(1+u/L)^{-2}\right].
 \tag{R14}
\]
For \(u\ge8\) delete intervals of length \(1/u\) at the endpoints at cost \(2H/u\). Integrating twice on the remaining interval costs \(CH/|t|\) for the first boundary, \(CH(C_\delta B^5)(u+L)/|t|^2\) for the second, and \(CH(u+L^2)/u^2\) for the second-derivative integral. Take also the trivial \(CH\) bound. When \(L\le u\) these estimates give the right side of (R14), and when \(L>u\) or \(u<8\) the trivial bound suffices.

The spatial integral of (R14) is at most \(C_\delta B^{-9} D(f)/(1+u)\). To see this, the term with \(L\) is bounded by a fixed multiple of the sum using its three entries separately. Use \(X^{-1}(1+u/X)^{-2}\le (1+u)^{-1}\) for the observer. On the inner collar use \(\int_0^c(1+ux')^{-2}dx'\le C_c/(1+u)\). At the far end use \((1+u/S)^{-2}\le S/(1+u)\) and \(\int_2^\infty S^{-1/2}\,dx'/x'<\infty\). The other spatial terms are bounded or integrable. The argument did not differentiate a nonintegrable horizon source under an uncut radial integral.

There are at most \(CB^2\) pairs \((m,I_j)\) at scale \(B\), since \(B\gtrsim1+|m|+|j|\). At a given pair and scale there is one angular group. The time factor in (R14) costs at most \(CB^5/(1+|t|)\) after radial integration. For a tail \(|m|\ge k\) one has \(B\gtrsim k\), so summing the dyadic bound \(CB^{2+5-9}=CB^{-2}\) gives \(C k^{-2}\). This proves the inverse-time estimate for the extremes, their first time and round derivatives, and their first radial derivatives on any fixed compact exterior interval. The absolute envelope at each fixed observer is integrable in \(\alpha\), also before time inversion. The change from \(t\) to the stationary slice time is bounded on \(x\ge\delta\). On the initial finite switch slab the corresponding physical estimates follow directly from finite-time energy, local Sobolev and two axial commutations for the tail. The latter cost at most two additional weighted derivatives, since the axial Killing field has size \(O(1+r)\).

For the reconstruction write \(A=r^2+a^2,\ H=r^2+a^2\cos^2\theta,\ \kappa=r-ia\cos\theta,\ \Delta=(r-1)^2\). Let \(T_0=\partial_t,\ Z=\partial_\phi,\ V_1=a\sin\theta\,T_0+\csc\theta Z\) and use the vector fields
\[
 D_\pm=\partial_\theta\pm i V_1,\qquad
 P_r=AT_0+aZ-\Delta\partial_r,\qquad Q_r=AT_0+aZ+\Delta\partial_r .
\]
Here \(P_r\) is a vector field distinct from the axial projection \(P\). Put \(e_3=P_r/\Delta,\ e_4=Q_r/H\), \(h_1=H^{-1/2}\partial_\theta,\ h_2=H^{-1/2}V_1\),
\(\rho=F(e_3,e_4)/2,\ \sigma_{\rm em}=F(h_1,h_2)\), \(U=\bar\kappa^2(\rho+i\sigma_{\rm em})\).
Take \(E=D_+/\bar\kappa,\ A_h=F(E,e_4),\ B_h=F(\bar E,e_3)\). In these conventions
\[
 A_h=-\sqrt2\,(\Delta/H)x^{-3/2} U_+,\qquad
 B_h=\sqrt2\,(H/\kappa^2)x^{-3/2}U_- .
\]
Thus the estimates for \(U_s\) after the physical frame conversion in (R9) are estimates for \(A_h,B_h\).

The four components of \(d(F-i\star F)=0\) on the triples from \(D_\pm,P_r,Q_r\) give, for a real field,
\[
 \begin{aligned}
 D_-\bar U&=-\kappa^2 Q_r(\kappa\Delta B_h/H)/\Delta,&
 D_+\bar U&=\kappa^2P_r(\bar\kappa A_h)/\Delta,\\
 Q_r\bar U&=\kappa^2(D_-+\cot\theta)(\bar\kappa A_h),&
 P_r\bar U&=-\kappa^2\Delta(D_++\cot\theta)(B_h/\bar\kappa).
 \end{aligned}
\]
For example the mixed brackets of the radial and angular vector fields vanish, \([P_r,Q_r]=-4r\Delta T_0\), and \([D_-,D_+]=2i(2a\cos\theta T_0-\cot\theta V_1)\). Inserting the self-dual contractions \(2A_h,2B_h,2(\rho-i\sigma_{\rm em})\) into the exterior derivative gives the four displayed identities. The polar terms combine into smooth round spin derivatives in regular charts. The projection keeping \(|m|\ge k\) preserves reality, so the same identities apply to the projected field. On a fixed compact exterior radial interval these rows bound the round gradient of \(U\) from the extremes and their first derivatives. Indeed they bound \(\partial_\theta U,\ V_1 U,\ (AT_0+aZ)U\), and \(H\csc\theta Z=AV_1-a\sin\theta(AT_0+aZ)\). The sphere diameter therefore bounds \(U-\langle U\rangle\). [Derivation of the four Maxwell identities](derivations.md#83-square-integrability-at-nonzero-synchrony)

For its mean use \(G=-\star F+iF,\ W=A/\bar\kappa^2\). Contraction on the sphere of constant \(r,t\) gives
\[
 0=\langle WU+L_{\rm em}\rangle,\qquad
 L_{\rm em}=-a\sqrt H\sin\theta\,
 [G(h_1,e_4)+(\Delta/H)G(h_1,e_3)]/2 .
\]
Here brackets denote normalized round average. This follows by writing \(Z/\sin\theta=(A/\sqrt H)h_2-(a\sin\theta/2)(e_4+(\Delta/H)e_3)\). Direct integration of \(W\) using the primitive \(A u/[r(r+iau)]\) for \(u=\cos\theta\) gives \(\langle W\rangle=1\). Hence \(|\langle U\rangle|\le \|W\|_\infty\|U-\langle U\rangle\|_\infty+\|L_{\rm em}\|_\infty\). The second term is controlled by the extremes. On \(r\ge3\), subtract the last two radial rows and use \(Q_r-P_r=2\Delta\partial_r\). At fixed horizontal time this yields
\[
 |\partial_r U|\le C r\sum_{\beta=A_h,B_h}
         (|\beta|+|\nabla_\Omega\beta|+|\partial_t\beta|) .
\]
Indeed \(|\kappa|\asymp r,\ \Delta\asymp r^2\) there, and the angular derivatives of \(\kappa,\bar\kappa\) are bounded. Integrating from \(r=3\) and dividing by \(H\asymp r^2\) proves the full-field pointwise bound at the outer end. All exterior frames here are uniformly equivalent to the slice-normal measurement for the fixed \(\delta\).

Finally, apply the conserved stationary Maxwell stress-energy current with a radial cutoff equal to one for \(r\ge4\) and zero for \(r\le3\). The timelike Killing field gives a uniformly coercive flux on its support. Its divergence is supported on the compact transition and bounded by \(C|PF|^2\), whose time integral is \(O(k^{-4}D(f)^2)\) by the pointwise estimate. The initial exterior energy has the same bound by axial Parseval and two weighted commutations. A further cutoff at large radius can be removed on each finite time interval by ordinary finite-time energy. On the remaining compact observed region the pointwise bound controls the energy directly. Rescaling \(M\) proves (R1). No estimate in this conclusion takes \(\delta\) to zero.

## 7. The usual radial weights on a horizontal exterior

The real-frequency proof also works without the extra fourth radial moment in \(D\). Keep the hypotheses, initial slice, frame, energy and projections of (R1), and put
\[
 W_j(f)=\sum_{h=0}^j M^h\|(1+r/M)^h\nabla^h f\|_{L^2(S^*_0)} .
\]
Then smooth constrained data of finite \(W_{29}\) satisfy
\[
 \sup_{\tau\ge0}
 \left[E_{X_\tau}(PF)^{1/2}+(1+\tau/M)\|PF\|_{L^\infty(X_\tau)}\right]
 \ \le C_{M,\delta} k^{-2} W_{29}(f).
 \tag{R15}
\]
The same estimate gives a global weighted exterior energy bound
\[
 (1+\tau/M)^2\!\int_{X_\tau}(1+r/M)^{-4}
      (|F_P(n,\cdot)|^2+|\star F_P(n,\cdot)|^2)\,d\mu
 \le C_{M,\delta} k^{-4} W_{29}(f)^2,\qquad F_P=PF .
\]
Indeed the weight has finite volume integral on the stationary exterior slices, whose radial volume density at infinity is comparable to \(r^2dr\). In particular on every fixed exterior annulus the ordinary energy is \(O((1+\tau/M)^{-2})\). All constants can depend on the stationary foliation. The argument below uses the coarse real inverse (R3), including its forward identification in section 3. A forbidden interval near zero frequency gives decay between widely separated radii. Both real derivatives preserve that decay by the triangle inequality for the length of the forbidden interval between the two arguments.

The right side can also be expressed in terms of the original measured electric and magnetic data \(f_{\rm orig}\). Integrate the two conserved sphere fluxes over a fixed annulus in the initial slice. Cauchy–Schwarz on each sphere and the bounded coarea density there give \(|Q_e|+|Q_m|\le C_M\|f_{\rm orig}\|_{L^2(3M<r<4M)}\). Both unit-charge fields are smooth at the inner boundary. On the horizontal end their \(h\)-th spatial derivatives in unit frames are \(O_{M,h}(r^{-2-h})\) by the potential displayed above and the asymptotically flat metric. They therefore have finite \(W_{29}\). The triangle inequality gives \(W_{29}(f)\le C_M W_{29}(f_{\rm orig})\).

For \(P=P_{|m|\ge k}\), the stationary charge has zero projection. Applying (R15) to \(P f_{\rm orig}\) itself gives the sharper right side \(C_{M,\delta}k^{-2}W_{29}(P f_{\rm orig})\). Rotations preserve the slice metric and its connection, so axial Parseval applies separately to each weighted derivative. Thus for each fixed finite-\(W_{29}\) datum the left side is \(o_f(k^{-2})\). For \(q\) extra weighted derivatives it is uniformly at most \(C_{M,\delta,q}k^{-2-q}W_{29+q}(f_{\rm orig})\): each Lie derivative in the rotation generator supplies one power of \(m\), and the generator and its \(j\)-th covariant derivatives have size at most \(C_j(1+r/M)^{1-j}\) in mass-one-scaled charts. These statements quantify the error of truncating the time evolution in azimuth.

### 7.1. A distance in the forbidden interval

Work in the mass-one variables of (R2). When \(0<|\alpha|<1/1024\) let \(J_\alpha=[\log 64,\log(1/(16|\alpha|))]\). Write \(\pi_\alpha(y)\) for the nearest point of this closed interval to \(y\) and put \(d_\alpha(y,y')=|\pi_\alpha(y)-\pi_\alpha(y')|\). For all other real nonthreshold frequencies put \(d_\alpha=0\). Thus \(d_\alpha\) is the length of the part of the interval between \(y,y'\) inside \(J_\alpha\). It satisfies the triangle inequality on the whole line, even when some arguments are outside the two matching sections. The angular min–max estimate in section 2 gives
\[
 \lambda(\alpha)-k_r(y)^2
 \ge(\ell+1/2)^2-\frac{2(\ell+1)}{1024}
   -\left(\frac1{16}+\frac2{1024}+\frac{\ell+2/1024}{64}\right)^2
 > (4/3)^2,\qquad y\in J_\alpha .
 \tag{R16}
\]
Indeed \(|m|\le\ell\), \(\ell\ge1\), \(|\alpha|x\le1/16\) and \(x\ge64\). After subtracting \(16/9\) the polynomial in \(\ell-1\) on the right has positive coefficients. Throughout \(J_\alpha\), \(|V|\lesssim B^2\). The matching sections \(a_0,b_0\) of (R3) enclose this interval.

Put \(g=4/3,\ b(y)=w(y)^3\). On each ordered triangle of \([a_0,b_0]^2\),
\[
 \|(T^{-1}\partial_y)^i(T^{-1}\partial_{y'})^j K_\alpha(y,y')\|
 \le C B^4 b(y)b(y')\,e^{-g d_\alpha(y,y')},\qquad i,j=0,1 .
 \tag{R17}
\]
Here and below \(i,j=0,1\) allows all four pairs of indices. To prove this, first diagonalize the angular matrix at the real frequency. For two ordered arguments \(y<y'\) let \([l,r]\) be the part between them inside \(J_\alpha\) and set \(L=r-l\). The case \(L\le2\), including an empty interval, follows from (R3). In its interior use the two scalar functions
\[
 u(v)=(T^{-1}\partial_y)^i K_\alpha(y,v),\qquad
 h(v)=(T^{-1}\partial_{y'})^j K_\alpha(v,y') .
\]
Take at the endpoints their one-sided limits from the interval. Each modulus \(f\) satisfies \(f''\ge g^2 f\) in the open interval by (R16) and the homogeneous equation. On \([l,r]\) it lies below the solution of the equality with the same endpoint values. This follows by testing the positive part of the difference. If the larger endpoint modulus is \(D_0\), this solution is at most \(D_0\cosh(g(v-(l+r)/2))/\cosh(gL/2)\). Thus on the unit interval about the midpoint each function is \(O(D_0 e^{-gL/2})\). Its derivative at the midpoint costs a further \(CB\) by integrated Taylor on length \(c/B\) and \(|V|\lesssim B^2\).

At the midpoint \(h u'-h'u\) equals \((T^{-1}\partial_y)^i(T^{-1}\partial_{y'})^j K_\alpha(y,y')\). To see the sign, write \(K(y,y')=H_L(y)H_R(y')/(H_L H_R'-H_L'H_R)\) in this ordering. By (R3) the two endpoint maxima cost \(CBw(y)\max(w(l),w(r))\) and \(CBw(y')\max(w(l),w(r))\), respectively. At the left endpoint \(l\) one has \(w(l)\le C w(y)\), since \(l=y\) or \(l=\log64\). At the right endpoint \(r\) one has \(w(r)\le C(1+\log B)w(y')\), since at the right edge of \(J_\alpha\), \(b_0-r=\log(16T)\). Now \(w\ge1\) and \((1+\log B)^2\le CB\). The product and the midpoint derivative prove (R17). The other ordering follows by scalar radial symmetry, with the external derivative indices interchanged. Real orthogonal diagonalization gives the operator-norm assertion for every angular group.

### 7.2. Real derivatives preserve the radial estimate

Fix \(\alpha,a_0,b_0,T,\pi_\alpha,b\) as base-point quantities in the differentiations of section 4. From the proof of (R4) one has \(\int b^2\|V^{[j]}\|\le C_j T^2\sigma^{-j}\) for \(j=1,2\). Indeed the endpoint exponential moments against \(w^6\) are bounded by \(\int_0^\infty (1+t)^6 e^{-t}dt\). The remaining part uses \(\sigma(1+\log(T/\sigma))^7\le C T\) for \(0<\sigma\le1,\ T\ge1\). To apply (R7) with source point \(y'\), measure the value and scaled derivative at \(y\) in units \(b(y)e^{-g d_\alpha(y,y')}\), and measure the two pure coefficients at each section \(e\) in units \(e^{-g d_\alpha(e,y')}\). By the triangle inequality
\[
 e^{-g d_\alpha(y,v)}e^{-g d_\alpha(v,y')}\le e^{-g d_\alpha(y,y')}.
\]
This applies also when \(v\) is either section. The Green identity giving (R8) now has \(B^4\) in place of \(B\) in both its volume and its boundary costs. The zeroth cost is \(CB^4b(y')\). At order \(h=1,2\) the factor for a previous coefficient is at most
\[
 C_h\big[B^4 T^2\sigma^{-h}+B^4T(T/\sigma)^h\big]
 \le C_h(B^8/\sigma)^h ,
\]
since \(T=C_2 B^2\). Induction in (R7), including the coefficients of **both** radiation traces, gives for \(j=0,1,2\)
\[
 \|\partial_\alpha^j (T^{-1}\partial_y)^{i_1}
                 (T^{-1}\partial_{y'})^{i_2} K_\alpha(y,y')\|
 \le C_j B^4 b(y)b(y') e^{-g d_\alpha(y,y')}(C B^8/\sigma)^j .
 \tag{R18}
\]
The scaled source derivative has a fixed value jump and the same recurrence as in section 4. In (R18) \(T\) is held fixed. The estimate controls derivatives of the kernel itself through changes in which two physical arguments enter the forbidden interval. It uses no frequency derivative of \(\pi_\alpha\).

Extend a value row beyond either matching section using (R6). The projection \(\pi_\alpha\) is constant on the extension, and \(b(e)=1\) at the section. Thus the distance factor in (R18) persists. Write \(b_{\rm ext}(x)=b(\log x)\) between the sections, and \((|\xi|x^e/T)^{1/2}\) on the outer side of the corresponding section, with \(\xi,e\) as in section 4. For \(x\ge\delta,\ X=1+x\), these factors obey
\[
 b_{\rm ext}(x)\le C_\delta\big[(1+\log X)^3+(|\alpha|X)^{1/2}\big].
 \tag{R19}
\]
In the interior use \(w(\log x)\le1+|\log x|\). The outer transfer gives the square-root term. At an inner-end argument with \(x\ge\delta\), \(|2\alpha-m|/(xT)\) is bounded by a constant depending on \(\delta\). A first compact radial observation costs \(T\), as in (R9). Each parameter derivative of an extended row adds at most \(C_\delta B^8(\sigma^{-1}+X+S)\) for an observer \(x\ge\delta\) and a far source \(S=1+x'\). This follows from (R6) and the product rule. The smooth physical conversion at the observer supplies \(C_\delta X^{-3/2}\).

### 7.3. The Maxwell source on a far annulus

Use the single switch \(\chi(\tau/L(x))\). Here \(L=1\) on an inner compact collar and \(L=1+x\) for all sufficiently large \(x\), with a smooth positive interpolation. Choose the transition of \(\chi\) inside a sufficiently short fixed positive time interval. In a far shell \(R\le S\le 2R\), \(R\) dyadic, the source requires the Maxwell field for a physical time \(O(R)\). On rescaling that shell by \(R\) in space and time, all coefficients of Maxwell's symmetric hyperbolic system in regular scaled charts are bounded with their required derivatives, and the horizontal surfaces are uniformly spacelike. By finite propagation the enlarged initial annulus can be taken inside \([R/2,4R]\) for this choice of transition time. The finite-slab estimate bounds scaled field derivatives in spatial \(L^2\) through order 29 by \(C R^{-3/2} W_{29}(f)\). This includes mixed time derivatives by the first-order system. In scaled orthonormal frames the pulled-back two-form is divided by \(R^2\) to measure the physical unit-frame components.

On the scaled annulus \(U_s\) costs \(C R^{3/2}\) times the field. The coefficients of (R2) in scaled time, logarithmic radius and angle are uniformly bounded there as spacetime differential coefficients, apart from the round elliptic operator and its usual smooth spin derivatives. For example \(p^2\partial_t^2\) becomes \((p/R)^2\partial_{t/R}^2\). The switch and its scaled derivatives are bounded. Thus the commutator requires one scaled field derivative. After the scaled radial \(H^1\) trace, its time transform \(G_R\), in the moving input coordinates of section 1, satisfies
\[
 \|\partial_\alpha^j G_R\|\le
 C_j B^{-22} R^{1+j}(1+R|\alpha|)^{-5} W_{29}(f),\qquad j=0,1,2 .
 \tag{R20}
\]
For the factor \(B^{-22}\) move \((A(\alpha)+16(1+\alpha^2))^{11}\) to the spin source before projection. This uses at most 22 angular and ordinary time derivatives. Each unscaled time derivative costs at most its scaled-coordinate counterpart on \(R\ge1\). In the inverse multiplier and projection the first two parameter coefficients have the same \(CB^{-22}\) cost by the angular disk estimate in section 1. In the transformed differential source each parameter derivative also allows a moment of time, bounded by \(C R\). Equivalently, first apply the degree-22 differential operator in spacetime, then take the moments. Five integrations by parts in scaled time give the indicated frequency weight, including on those moments. The time measure gives \(R\). The derivative count is \(22+5+1+1=29\), with the last two for the commutator and the radial trace. The bounded radial part of this switch obeys (R11) with \(W_{29}\) by the same local argument used there.

At fixed real frequency, the purely spatial and temporal weights on the far shell obey
\[
 \begin{split}
 &X^{-3/2} b_{\rm ext}(x)b_{\rm ext}(x')
 e^{-g d_\alpha(\log x,\log x')}(1+R|\alpha|)^{-5}\\
 &\qquad\le
 C_\delta (1+\log R)^6 R^{-g}\min(1,R/X)(1+R|\alpha|)^{-2}.
 \end{split} \tag{R21}
\]
For \(X\le R\), the interval length gives
\(e^{-g d_\alpha}\le C_\delta (X/R)^g(1+R|\alpha|)^g\). Indeed clipping at \(\log64\) replaces the smaller radius by at most \(C_\delta X\), and clipping at the right edge leaves radius at least \(cR/(1+R|\alpha|)\) unless the clipped interval is empty, when the same inequality holds with a fixed constant. For \(|\alpha|\ge1/1024\) its right side has a uniform positive lower bound. Both factors (R19) then cost at most \(C_\delta(1+\log R)^6(1+R|\alpha|)\) in product. Use \(g<3/2\) and \(1+g+2\le5\). For \(X\ge R\), use \(e^{-g d_\alpha}\le1\) and
\[
 X^{-1/2}b_{\rm ext}(x)\le
 C_\delta R^{-1/2}(1+\log R)^3(1+R|\alpha|)^{1/2}.
\]
Indeed for \(X/R\ge1\), \((1+\log(X/R))^3(X/R)^{-1/2}\) is bounded. Apply (R19) at \(S\asymp R\) for the other factor. The remaining \(X^{-1}R^{-1/2}\) is at most \(X^{-1}R^{1-g}\).

### 7.4. The time and azimuth sums

Let \(F_I\) be the integrand on one angular group of a half-integer interval \(I\), for the physical extreme, or for its first time or round derivative or its first radial derivative at a fixed compact observer. By (R18)–(R21), \(F_I\) and its real derivatives through order two have bounds of the form
\[
 \begin{split}
 \|\partial_\alpha^j F_I\|
 &\le H(1+R|\alpha|)^{-2}
   [C_\delta B^8(\sigma^{-1}+X+R)]^j ,\\
 H&=C_\delta B^{-12}W_{29}(f)
       (1+\log R)^6 R^{1-g}\min(1,R/X).
 \end{split} \tag{R22}
\]
The exponent is \(4+6-22=-12\), using the \(B^6\) allowance of (R9) for the observation. Fix \(x'\) in the shell for this estimate. Divide \(I\) into \(R\) cells of length \(1/(2R)\), indexed by their left endpoints \(a\). In \(\theta=R(\alpha-a)\) the distance to the cell edge controls \(1/(R\sigma)\) from above by \(C/\operatorname{dist}(\theta,\partial[0,1/2])\). All physical thresholds lie on cell boundaries. Apply (R14) on \([0,1/2]\) to the rescaled integrand with time \(t/R\), frequency-cost factor \(C_\delta B^8\), and \(L=1+X/R\). On multiplying by \(1+|t|\) and restoring the measure \(d\theta/R\), its bound is
\[
 C_\delta B^8 H(1+X/R)\sup_{\rm cell}(1+R|\alpha|)^{-2}.
\]
This uses \(u(1+u/L)^{-2}\le L\) for \(u=|t|/(C_\delta R B^8)\). The cell suprema have uniformly bounded sum, even on summing over the entire rescaled half-unit grid. The product \(\min(1,R/X)(1+X/R)\le2\). Integration in \(dx'/x'\) over a far shell has bounded mass. Consequently its contribution per interval and group in inverse-time units is at most \(C_\delta B^{-4}W_{29}(f)R^{-1/3}(1+\log R)^6\). The dyadic \(R\)-sum converges. There are at most \(CB^2\) pairs of azimuth and interval at scale \(B\). On the axial tail \(B\gtrsim k\). The sum over dyadic \(B\) gives \(C_\delta k^{-2}W_{29}(f)\).

Use sections 3 and 5 to identify the forward solution. At each fixed finite outer truncation the forcing has bounded penetrating-time support, and the inner switch and its two-time-derivative particular are exactly those of section 5. After the inner limit, the removed far shells either have not switched on at a fixed time, or are outside its finite radial domain of dependence. Absolute convergence of the real integrals follows already from (R22) and the cell estimates at \(t=0\). Thus the truncations converge both in the real synthesis and in forward evolution. At radii where the physical switch has yet to reach one, \(\tau\lesssim X\), and the same enlarged-annulus finite-slab estimate and spatial Sobolev bound the extreme components and their first derivatives by \(C X^{-3/2}W_{29}(f)\). For \(|m|\ge k\) commute twice with the axial rotation on the datum before the initial Sobolev estimate. Equivalently apply the scaled finite-slab and Sobolev estimates to the projected datum and bound its required lower Sobolev norms by \(k^{-2}W_{29}\) by axial Parseval. These derivatives are available at finite times and on the outer scaled charts. Hence the unswitched contribution also obeys the inverse-time estimate. The reconstruction of the middle component from the charge and the four Maxwell rows, followed by the cutoff stationary current in section 6, proves (R15).


*[Omitted from this document: solution.md lines 578–1117: §§8–11 (retarded time, timelike cones, radiation fields, azimuthal weights), which are not part of this submission.]*

*[solution.md, lines 1118 and 1122, headings, and line 1134: the paragraph of the supplementary §2.1 that §3 cites for the round angular derivative pair]*

## Supplements to the radial and angular estimates

*[Omitted from this document: solution.md lines 1119–1121 (introduction of the supplements).]*

### 2.1. Explicit scattering constants at high azimuth

*[Omitted from this document: solution.md lines 1123–1133: the statement (R41) of §2.1 and its discussion, which are not part of this submission.]*

Use \(M=a=1\), \(m>0,\ 0<\alpha<m/2\) by symmetry. Let \(L=\sqrt{\lambda}\) in (R2), \(n=\ell-\alpha\). On the round subspace orthogonal to the levels below \(\ell\) at this \(m\), the norm of the map \(S\mapsto(\partial_\theta S,(m+s\cos\theta)S/\sin\theta)\) is at least \(\sqrt{\ell(\ell+1)-1}\|S\|\ge\ell\|S\|\). Subtracting \(\alpha\sin\theta\,S\) from its second entry costs at most \(\alpha\|S\|\). The completed square in section 1 and min–max then give \(\lambda\ge n^2-4\alpha\ge n^2-4n\). For \(\ell\ge128\), \(n\ge64\), \(L\ge n-3\ge61\), and \(m\le 2n\le 21L/10\). The current constant satisfies \(9L^4/10<C<(11L^2/10)^2\).

*[Omitted from this document: the rest of the supplements (solution.md lines 1135–1625: the rest of §2.1, §§2.2–2.4, (R41)–(R52), (R57)–(R72) and the further angular approximation results), and the section "Verification and limits of the estimates" (lines 1626–1666); see Part I, "How this was checked".]*


# Part II, continued: the sections of the supporting notes that §§1–7 link to

*The run's supporting notes were written over the whole run. Several of these sections were first written for earlier proof routes. They also contain material that §§1–7 do not use. Part I, §I.2 states which statement of each section §§1–7 cite. References in these sections to other parts of the notes carry the tag "[not included]".*

*[derivations.md, lines 65–108: §1, complete]*

## 1. Charge subtraction on each sphere

Write $r_+=M+\sqrt{M^2-a^2}$, $A=r^2+a^2$, $H=r^2+a^2\cos^2\theta$ and $\Delta=r^2-2Mr+a^2$. The proof works for $|a|\le M$, including either sign of extremal rotation. Use signature $(-+++)$ and orientation $dt\wedge dr\wedge d\theta\wedge d\phi$ in Boyer–Lindquist coordinates. Denote $\partial_t,\partial_\phi$ by $T,Z$. In the smooth principal null normalization of [1, (2.10)–(2.11)], let
$$
 e_3=(AT+aZ)/\Delta-\partial_r,\qquad
 e_4=(AT+aZ+\Delta\partial_r)/H.
$$
An oriented orthonormal horizontal frame off the axis is
$$
 h_1=H^{-1/2}\partial_\theta,\qquad
 h_2=H^{-1/2}(a\sin\theta\,T+\csc\theta\,Z).
$$
It differs from [1, (2.13)] by an oriented rotation. In ingoing coordinates $(v,r,\theta,\psi)$, one has $e_3=-\partial_r$, $e_4=H^{-1}(2A\partial_v+\Delta\partial_r+2a\partial_\psi)$. For a real source-free Maxwell two-form $F$, put
$$
 \alpha_i=F(h_i,e_4),\quad \underline\alpha_i=F(h_i,e_3),\quad
 \rho=\tfrac12 F(e_3,e_4),\quad \sigma=F(h_1,h_2),\quad
 U=(r+ia\cos\theta)^2(\rho+i\sigma).
$$
Thus $U=\widehat\rho+i\widehat\sigma$ in [1, (3.29)–(3.31)]. All spheres below have constant $r,t$, or equivalently constant $r$ and a time shifted by a function of $r$. Use round measure $d\Omega$ and normalized average $\langle f\rangle=(4\pi)^{-1}\int f\,d\Omega$. Define
$$
 G=-\star F+iF,\qquad q=(4\pi)^{-1}\int_{S}G.
$$
These signs specify the normalization of electric and magnetic charge throughout. Stokes' theorem and $dG=0$ make $q$ independent of the homologous sphere and computable on the initial slice. In the above orientation $G(h_1,h_2)=\rho+i\sigma$. Also $|G(h_1,e_4)|=|\alpha|$ and $|G(h_1,e_3)|=|\underline\alpha|$, since the spacetime Hodge dual rotates the horizontal components at either null leg, up to sign.

The exact tangent vector decomposition is
$$
 \frac{Z}{\sin\theta}=\frac{A}{\sqrt H}h_2
 -\frac{a\sin\theta}{2}\left(e_4+\frac{\Delta}{H}e_3\right).
 \tag{1}
$$
Contracting with $\partial_\theta=\sqrt H h_1$ gives
$$
 q=\langle WU+L\rangle,\quad W=\frac{A}{(r+ia\cos\theta)^2},\quad
 L=-\frac{a\sqrt H\sin\theta}{2}
 \left(G(h_1,e_4)+\frac{\Delta}{H}G(h_1,e_3)\right).
 \tag{2}
$$
The regular-frame expression extends to $r=r_+$. The $e_3$ component in (2) carries a full factor of $\Delta$. Since $A/r^2\le2$, $|W|\le2$. Direct integration with $x=\cos\theta$ gives
$$
 \langle W\rangle=1,\qquad
 \frac{d}{dx}\frac{Ax}{r(r+iax)}=\frac{A}{(r+iax)^2}.
$$
Consequently the aligned Coulomb field with $U=q$, $\alpha=\underline\alpha=0$, has exactly this physical charge. Its existence follows from the explicit stationary fields in [1, §3.3.1], or from the real and dual Kerr–Newman test fields. For example $d[-r(dt-a\sin^2\theta\,d\phi)/H]$ has $U=-1$ in our conventions. Subtraction changes $U$ to $U-q$.


*[derivations.md, lines 588–639: §5.1, complete]*

### 5.1. Separation and a uniformly forbidden interval

Scale to $M=1$ and orient the axis so $a=1$. Frequency reversal and complex conjugation, with reflection of the polar angle in the angular equation, allow $m>0$ and $0<\omega<m/2$. We use the conventional separation $e^{-i\omega t+im\phi}S(\theta)R(r)$. To fix the separation-constant convention, let $A_s$ be the eigenvalue of
$$
 -\frac1{\sin\theta}\partial_\theta(\sin\theta\,\partial_\theta)
 +\frac{(m+s\cos\theta)^2}{\sin^2\theta}
 -\omega^2\cos^2\theta+2s\omega\cos\theta-s .
$$
The eigenfunctions are regular spin-weighted harmonics at the poles. At $\omega=0$, $A_s=\ell(\ell+1)-s(s+1)$. Put $\lambda_s=A_s+\omega^2-2m\omega$. With $x=r-1$, $\Delta=x^2$ and $K=(r^2+1)\omega-m$, the radial equation is
$$
 \Delta^{-s}(\Delta^{s+1}R_r)_r+
 \big[(K^2-2is x K)/\Delta+4is\omega r-\lambda_s\big]R=0 .
$$
These are the separated Teukolsky equations. The combination $L^2=\lambda_s+(s+1/2)^2$ is the same for both spins by polar reflection in the angular operator. In the notation of [9] the angular eigenvalue there is $\Lambda=A_s+s+\omega^2$, and their $\mathring\Lambda=\Lambda-2m\omega+1$ for spin magnitude one equals $L^2-1/4$. [Radial convention and asymptotics, Richartz–Herdeiro–Berti, §II](https://arxiv.org/abs/1706.01112) · [Angular equation and spin-one flux conventions, Casals–Teixeira da Costa, §§2, 4](https://arxiv.org/abs/2102.06734)

For the precise identification with the physical field, put $\kappa=r-ia\cos\theta$, $E=e_1^{\rm as}+i e_2^{\rm as}$ in the frame of [1, (2.13)]. The Kinnersley vectors in Boyer–Lindquist coordinates are
$$
 l=(A/\Delta,1,0,a/\Delta)=H e_4/\Delta,\quad
 n_{\rm K}=(A,-\Delta,0,a)/(2H)=\Delta e_3/(2H),\quad
 m_{\rm K}=(ia\sin\theta,0,1,i\csc\theta)/(\sqrt2\,\bar\kappa)=E/\sqrt2.
$$
Writing $\phi_0=F(l,m_{\rm K})$ and $\phi_2=F(\bar m_{\rm K},n_{\rm K})$, direct contraction in [1, (3.28)] gives $\alpha^{[+1]}=\phi_0$ and $\alpha^{[-1]}=2\kappa^2\phi_2$. Teukolsky's Table 1 assigns $\phi_0$ and $\rho_{\rm NP}^{-2}\phi_2$ to spins $+1$ and $-1$, with $\rho_{\rm NP}=-1/\kappa$. Thus the radial and angular equations above follow directly from his (4.4)–(4.10). This also specifies the power of $H$ in the physical principal-frame conversion without relying on the lower-order coefficients as printed in [1, (3.27)]. [Teukolsky, pp. 639–641](https://articles.adsabs.harvard.edu/pdf/1973ApJ...185..635T) · [Gralla–Zimmerman, §III, Kinnersley tetrad and radial operator](https://arxiv.org/abs/1711.00855) · [Berti–Cardoso–Casals, §II, angular convention](https://arxiv.org/abs/gr-qc/0511111)

Here is the parameter check for the mode-stability input. In the radial equation (2.10) of the arXiv version of [8] the parameter denoted $\lambda$ is our $A_s$, since the remaining constant there is $-a^2z^2+2amz$. Theorems 4.1 and 4.2 of [8] apply to arbitrary real radial parameters at real nonthreshold frequencies, and to parameters satisfying $\operatorname{Im}(\bar z A_s)<0$ for $\operatorname{Im}z>0$. For a normalized angular eigenfunction $S$, in our units,
$$
 \operatorname{Im}(\bar z A_s)
 =-\operatorname{Im}z\big(\langle S,A_s(0)S\rangle+
                                  |z|^2\|\cos\theta\, S\|^2\big)<0 .
$$
Here $A_s(0)$ in the quadratic form denotes the round angular operator with lowest eigenvalue $|s|(|s|+1)-s(s+1)\ge0$. The linear angular term $2sz\cos\theta$ contributes a real number after multiplication by $\bar z$. A nonzero $L^2$ eigensection has $\|\cos\theta\,S\|>0$. This verifies the hypothesis in the radial theorem even for a complex spheroidal eigenvalue, independently of how an angular separation constant is shifted by the authors. [Teixeira da Costa, Definition 2.1 and Theorems 4.1–4.2](https://arxiv.org/abs/1910.02854)

Uniformly for $\ell\ge64$, $L\asymp\ell+1$ and $m\le3L$, taking the positive square root. In fact min–max relative to $\omega=0$ gives
$L^2\ge(\ell+1/2)^2-2(m+1)\omega\ge(\ell+1/2)^2-m(m+1)$.
This suffices for $\ell\ge2m$. For $\ell<2m$, the angular Rayleigh potential for $L^2$, on writing $z=\cos\theta$, is exactly
$$
 \frac{(m+s z-\omega(1-z^2))^2}{1-z^2}+4s\omega z+s^2+\tfrac14 .
$$
It is at least $(m/2-1)^2-2m+5/4\ge m^2/8$ for $m\ge24$. The upper bound follows by min–max from boundedness of the added multiplication operator by $C(m+1)^2$.

Set $y=\log x$, $u=x^{s+1/2}R$, $b=2\omega$, $h=m-2\omega>0$, $\eta=\omega h$, and write a prime for $d/dy$. Then
$$
 u''+(k^2-L^2+2is k')u=0,\qquad k=\omega x+b-h/x .
 \tag{31}
$$
Indeed $k=K/x$, and $4\omega r-2K/x=2k'$. The sign of $K$ is the sign of frequency measured by the future timelike vector $T+(a/(r^2+a^2))Z$, since $K=(r^2+a^2)(\omega-ma/(r^2+a^2))$. The quantity $k$ increases strictly from $-\infty$ to $\infty$ and obeys
$$
 k''=k-b,\qquad (k')^2=(k-b)^2+4\eta .
$$
Let $y_0$ be its zero. Then $k'_0=\sqrt{b^2+4\eta}=\sqrt{4m\omega-4\omega^2}\le m$ and
$k(y_0+v)=k'_0\sinh v+b(1-\cosh v)$.
On the fixed interval $|y-y_0|\le d=\log(9/8)$ we have $|k|\le m(e^d-1)\le L/2$ and $k'\le C L$. In particular this interval stays strictly inside the two points $k=\pm L$ even as those points move along the infinite throat.


*[derivations.md, lines 640–682: §5.2, complete]*

### 5.2. Polynomial estimates from the two asymptotic ends

Use $e=+1$ at infinity and $e=-1$ at the horizon. At each end take an outward increasing variable $t=\omega x$ or $t=h/x$, respectively. In this subsection $t$ is a radial variable. Set
$$
 q=t+e b-\eta/t=e k,\qquad p=t+\eta/t=k',\qquad
 \phi_e=t+e b\log t+\eta/t .
$$
Thus $t\partial_t\phi_e=q$ and $\partial_y=e t\partial_t$. Denote the pure modes of (31) there by $H_{e,\sigma}$, $\sigma=\pm1$, normalized to leading term $e^{i\sigma\phi_e}t^{\gamma_\sigma}$ with $\gamma_\sigma=-1/2-s\sigma$. The minus phase is ingoing and the plus phase outgoing in the usual Boyer–Lindquist conventions at each end. In particular the *future horizon* condition sets the plus coefficient at the horizon to zero. The signs follow directly from phases $e^{\pm i(\omega x+b\log x+h/x)}$ up to constant factors of modulus one.

We need an end estimate uniform even as $\omega$ or $h$ tends to zero. Here are the construction and its parameter dependence. Let $D_t=t\partial_t$. Insert
$$
 H^{(n)}_{e,\sigma}=e^{i\sigma\phi_e}t^\gamma\sum_{j=0}^n c_j t^{-j},
 \qquad c_{-1}=0,\quad c_0=1,\quad \gamma=\gamma_\sigma
$$
in (31). The operator on the sum becomes
$(D_t+\gamma)^2-L^2+2i\sigma q D_t+2i\sigma\gamma(q-p)$.
Equating successive powers gives
$$
 2i\sigma(j+1)c_{j+1}
 =[(\gamma-j)^2-L^2+2i\sigma e b(\gamma-j)]c_j
       +2i\sigma\eta(j-1-2\gamma)c_{j-1}.                         \tag{32}
$$
Since $b\le m\le3L$ and $\eta\le m^2$, for each fixed $n$, $|c_j|\le C_n(1+L)^{2j}$ for $j\le n$. The residual in (31) at $t\ge1$ has magnitude at most $C_n(1+L)^{2n+2} t^{\gamma-n}$.

Take $n=8$, $T_0=C_0(1+L)^4$ with $C_0$ a sufficiently large absolute constant. Form the two-column matrix $H$ of approximate solutions and their $D_t$ derivatives. On $t\ge T_0$ its determinant is $-2i(1+O((1+L)^2/t))$. This follows by differentiating the two series, using $\gamma_++\gamma_-=-1$ and $q/t=1+O((1+L)^2/t)$. The first row of each column is bounded by $C t^{\gamma_\sigma}$ and the second by $C t^{\gamma_\sigma+1}$. To make an exact fundamental matrix write it as $H B$. The differential equation in $\log t$ for $B$ has coefficient matrix of norm at most $C_n(1+L)^{2n+2}t^{1-n}$, by multiplying the two residuals in the bottom row by $H^{-1}$. This is integrable from $T_0$ to infinity in $dt/t$, with integral at most one after increasing $C_0$. The Volterra integral with $B(\infty)=I$ therefore has a unique solution, by iteration with factorial bounds, and
$\|B(t)-I\|\le C_n(1+L)^{2n+2}t^{1-n}$. In particular these modes and their first derivatives have pure asymptotic expansions to more than three relative orders for fixed parameters. Taking further orders constructs any prescribed finite expansion and gives the same modes by uniqueness. In detail the coefficients of any difference in the two-mode basis must vanish if its value and $D_t$ derivative are smaller than both leading modes by arbitrarily many powers. Already the specified $n=8$ error forces this for two such constructions. At $T_0$ an arbitrary solution with coefficient vector $a_e=(a_{e,+},a_{e,-})$ consequently obeys
$$
             |u|\le C T_0^{1/2}|a_e|,\qquad
             |u'|\le C T_0^{3/2}|a_e| .                           \tag{33}
$$

Next move inward on each oscillatory arm from $K_0=|k(T_0)|\asymp T_0$ to $|k|=L$. Write $z=e y$, $K_1=|k|$ there, hence $dK_1/dz=p>0$. The positive quadratic form
$E=|u_z|^2+(K_1^2-L^2)|u|^2$ obeys
$$
 \frac{dE}{dz}=2K_1p |u|^2+2\operatorname{Re}(-2is p\,u\overline{u_z})
 \ge -\frac{2p}{\sqrt{K_1^2-L^2}} E,\qquad K_1>L.
$$
The inward cost in the logarithm of $E$ is at most $2\operatorname{arcosh}(K_0/L)$ because $p\,dz=dK_1$. This integral stays finite at the turning point for every strictly superradiant frequency, with a bound independent of the turning slope. At the turning point the controlled quantity is the **derivative**. Calling the two turning points $y_\pm$ gives, by (33),
$$
                      |u'(y_e)|\le C(1+L)^{10}|a_e| .             \tag{34}
$$
A bound obtained by dividing $E$ by $K_1^2-L^2$ there would lose this uniformity.


*[derivations.md, lines 1502–1574: §8.1, complete]*

### 8.1. The penetrating data as sources

Scale and orient to $M=a=1$ and work at fixed $m$. Take a smooth temporal cutoff $\chi(\tau)$ as in section 7.2 [not included]. The actual cutoff field is zero for $t_{\rm BL}$ below a fixed constant on the entire exterior, since $h_*$ is bounded below. It is allowed to have Gauss source on a horizontal slice. For a complex Maxwell polarization let $b$ be the spatial two-form of this cutoff field, $q_3=db$ its Gauss source. For $m\ne0$ put $b_0=(im)^{-1}\iota_\xi q_3$. Then $db_0=q_3$ by Cartan's identity in three spatial dimensions. At $m=0$, write $q_3=dx\wedge q_2$ on each sphere. The sphere integral of $q_2$ is zero: the spatial cutoff derivative is radial, and the original self-dual field has zero sphere charge after subtraction. Choose the round coexact angular one-form $a_2$ with $d_\Omega a_2=q_2$ (apply the inverse round scalar Laplacian on mean-zero functions to its scalar density and then take the rotated gradient with the matching sign). Set $b_0=-dx\wedge a_2$. Then $db_0=q_3$, and the sphere operator is bounded from every angular $H^k$ to $H^{k+1}$ by the round harmonic expansion. It preserves the time and radial support because the foliation height depends only on radius. Both $q_3$ and $b_0$ are supported in $0\le\tau\le1$. The evolution of $b$ is (52) [not included] with an added source even without closure: its source is the pullback of $\iota_T d(\chi\mathcal F)$ minus $\iota_{-\Omega\xi}q_3$, by $d\iota_{-\Omega\xi}b=\mathcal L_{-\Omega\xi}b-\iota_{-\Omega\xi}db$. Hence the closed $b-b_0$ solves (52) [not included] with a closed source $S_c$ on the same slab, obtained by subtracting the evolution operator of (52) [not included] applied to $b_0$.

For use in the contour argument, on every fixed strip $0<v=\operatorname{Im}z\le c$ one has, for fixed $m$,
$$
 \|(1+|\xi|)\widehat S_c(z)\|_{h_0}+\|\widehat b_0(z)\|_{h_0}
       \le C_{m,c,k}(1+v^{-L})(1+|\operatorname{Re}z|)^{-k}.        \tag{63}
$$
A fixed finite $L$ suffices; only $k\le4$ is needed here. To check this near the horizon, pull back the ingoing fields on the compact $\tau$ slab to $(t_{\rm BL},x,\theta,\phi)$. The coordinate differentials involve at most second-order poles in $x$, and the operators in $S_c$ use only one additional derivative of $b_0$ and the displayed algebraic metric factors. In regular angular charts all amplitudes of these terms and their time derivatives therefore grow at most as a fixed power of $1/x$, uniformly for $0\le\tau\le1$. The same is true in optical orthonormal norms: the angular metric factors are comparable to $(1/x)^2$ and the radial coordinate at the end is $2/x$. At fixed $x$, change time variable back to $\tau$ in the Fourier–Laplace transform. The resulting modulus contains $e^{-vh_*(x)}$, bounded by $C_c e^{-v/x}$ for small $x$. The end measure is comparable to $R^2dR\,d\Omega$ with $R=2/x$. Integrating a fixed power times this exponential costs at most a fixed power of $1/v$. Integration by parts in $\tau$ supplies the frequency factors without differentiating $h_*$. At infinity the graph is horizontal, and the spatial derivatives and factors $1+|\xi|$ in (63) cost only fixed polynomial powers of $r$, covered by (59) [not included]. At any fixed $t_{\rm BL}$ the source is zero for $1/x>C(1+|t_{\rm BL}|)$ near the inner end, with at most polynomial growth of its full norm in positive $t_{\rm BL}$. This also proves that the retarded Duhamel solution for $b-b_0$ has a Laplace transform on a sufficiently high line and agrees there with the physical resolvent. Uniqueness can first be applied in compact domains of dependence; the field has finite horizontal energy on finite time slabs by the same support property and the exterior finite-time energy bound. The proof of (54) [not included] gives its version with $\|(1+|\xi|)\widehat S_c\|$ on the right for a source without a compact support restriction: this is exactly the weight needed in the momentum error and the stress divergence. Thus (63) controls the vertical sides away from the thresholds.

**The vertical sides for a penetrating source.** Here the dependence on the height $v$ in (63) can be made explicit. In units $M=a=1$, for fixed $m$, any $k$ with sufficiently many initial derivatives and $0<v\le c$, one has
$$
 \|\widehat b_0\|_{h_0}\le C_{k,m,c}(1+|\Re z|)^{-k}(1+v^{-1/2}),\qquad
 \|(1+|\xi|)\widehat S_c\|_{h_0}\le
 C_{k,m,c}(1+|\Re z|)^{-k}(1+v^{-3/2}).                            \tag{63a}
$$
The constants include the initial norm. This permits the single factor $(1-z^2/R_c^2)^2$ for the contour of half-width $R_c>C_m$ in §7.2 [not included].

For the proof use $R=2/x$ near the horizon. On a horizontal slice $\tau=t-h(R)$ and $\psi=\phi+p(R)$ with $h=R+2\log R+\mathrm{const}$, $p=-R/2$. Let $b^{\rm in}=b_2+dR\wedge b_1$ be the original spatial two-form expressed on a penetrating slice. In regular angular charts $b_2=O(1)$, $b_1=O(R^{-2})$. These statements hold with every fixed angular or time derivative on the cutoff slab. Write $j_2,j_1$ for the $\tau$ transforms of $\chi' b_2,\chi' b_1$, and $D=e^{izh+imp}$. Direct pullback of $d\chi\wedge\mathcal F$ gives its horizontal spatial and time-contracted forms
$$
 \widehat q_3=-Dh' dR\wedge j_2,\qquad
 \widehat s=D[j_2+dR\wedge(j_1+p'\iota_\xi j_2)] .
$$
Choose $a$ with $d_\Omega a=j_2$ as above, with the same angular estimates, and put $\widehat b_0=Dh'dR\wedge a$. If $e(b)=i\epsilon *_0b-\Omega\iota_\xi b$, then
$$
 d_\Sigma\widehat b_0=\widehat q_3,\qquad
 \widehat S_c=\widehat s+d_\Sigma e(\widehat b_0)+iz\widehat b_0,\qquad
 d_\Sigma\widehat S_c=0 .                                            \tag{63b}
$$
Indeed $d_\Sigma\widehat s=-iz\widehat q_3$ by spacetime closure of the cutoff current. This also accounts for the Gauss term when (52) [not included] is written in its expanded form.

The optical metric in $(R,\theta,\phi)$ has radial coefficient $\mathcal B/4$ and angular metric $R^2$ times a smooth uniformly positive metric up to $R^{-1}=0$. Thus its star takes $dR\wedge a$ to a bounded angular one-form with smooth coefficients in $1/R$. The shift contraction is a bounded multiple of $dR$. Consequently both the angular and mixed coordinate rows of $\widehat S_c/D$ are $O_{k,m,c}((1+|\Re z|)^{-k})$. A radial derivative of $D$ costs $O(1+|z|+|m|)$, absorbed by one additional integration by parts in the compact $\tau$ interval. Radial derivatives of the factored amplitudes have bounded coefficients. The optical norms of $\widehat S_c,\widehat b_0$ are therefore $O(R^{-1}e^{-vh}(1+|\Re z|)^{-k})$. Multiplying the first by $1+|\xi|\lesssim R$ and integrating using $d\mu_0\asymp R^2dR\,d\Omega$ gives (63a). The compact part and the weighted outer part are covered by the slab estimate preceding (64). Inserting (63a) in (54) [not included] bounds the compactly tested transform on either vertical side by $C(1+R_c)^{-k}(1+v^{-5/2})$. The squared factor costs $C_c v^2/R_c^2$. The remaining $v^{-1/2}$ is integrable uniformly down to the real axis and the side integral tends to zero.

There is also a contour using a **single** zero at each large real endpoint. Before multiplying by $1+|\xi|$, the preceding optical source bound integrates to
$$
 \|\widehat S_c\|_{h_0}+\|\widehat b_0\|_{h_0}
 \le C_{m,k,c}(1+|\Re z|)^{-k}(1+v^{-1/2}),\qquad 0<v\le c.
$$
Indeed the inner squared integral is bounded by a multiple of $\int e^{-2vh(R)}dR\le C_c(1+v^{-1})$ after the $R^{-1}$ pointwise factor is squared. At fixed $m$ choose both vertical sides with $R_c\ge C_0(1+|m|)$ and apply (54a) [not included] to the closed source. On each fixed compact observer the transform of the physical spin field is then bounded by $C_{m,k,c,I}(1+R_c)^{-k}(1+v^{-3/2})$, including the explicit Gauss correction. The multiplier $1-z^2/R_c^2$ alone costs at most $C_c v/R_c$ on these sides. The majorant is integrable at $v=0$ and the integral tends to zero with $R_c^{-1}$. In passing first to the full angular projection at fixed $R_c$, (53) [not included] is uniform on that rectangle; mode-dependent constants in this identification do not enter the subsequent sum on the real axis.

The power $v^{-3/2}$ for the **weighted** corrected source in (63a) can occur even with smooth physical data. For $m\ne0$ choose $a=(im)^{-1}\iota_\xi j_2$, a meridional one-form. Let $z\to\omega_0$ vertically with $\omega_0\ne m/2$. Where $j_2(0,\omega_0)\ne0$ off the poles, the mixed row of $\widehat S_c/D$ tends at the horizon to
$i(\omega_0-m/2)(a-i\epsilon *_\perp a)$, with $*_\perp$ for the limiting positively oriented angular metric. In this formula the horizon argument $0$ denotes $x=0$. The minus sign in the star term comes from the reversed radial orientation of $R=2/x$, and $\iota_\xi\widehat b_0=0$. The two angular directions are independent. The radial derivative of a factored limiting amplitude tends to zero, and the term $p'\iota_\xi j_2$ supplies $-im a/2$. Smooth convergence on a compact patch then gives a lower bound $c v^{-3/2}$ by integrating over $1/v\le R\le 2/v$. Such traces are realized by smooth exact spatial data with nonzero angular two-form at $x=0$, evolving them over a sufficiently short cutoff slab so that their cutoff moment remains nonzero. In particular the charge constraint does not annul the Gauss correction. An independent first-order evolution with this trace tests (63b) and the compact-slab contour integral. [Gauss and contour verification](verify_gauss_correction.py)

We describe the Fourier sources for the extreme components in (31). Near $x=0$ put $d=2z-m$, $b_f=2z$, $d_s=1/2-s$ (the subscript $f$ distinguishes a frequency coefficient from a spatial form). The regular field in ingoing coordinates is $x^{2s}\alpha^{[s]}$, by [1, (3.28)]. The azimuth there is $\psi=\phi-1/x$. It follows that the horizontal-frequency unknown and its source have the common prefactor
$$
 P_s(x)=x^{d_s-i b_f}e^{id/x}.
$$
Up to a constant phase from the time origin, $u=P_s v_s$ where $v_s$ is the penetrating-frequency regular amplitude. Indeed $t_{\rm BL}=\tau+2/x-2\log x+\mathrm{const}$ on the inner collar. In this paragraph allow the angular eigenvalue parameter $\lambda=L^2$ to be independent. With $D_x=x\partial_x$, direct conjugation gives
$$
 P_s^{-1}\mathcal L_s(P_s v)
 =\mathcal L_{\rm reg}v
 =D_x^2v+2(d_s-i b_f)D_xv-2id\,\partial_x v+
 [d_s^2-2i b_f d_s+2zd-\lambda+2z(b_f+is)x+z^2x^2]v .          \tag{64}
$$
Here $\mathcal L_s$ is the left side of (31) as an operator. The $x^{-2}$ and $x^{-1}$ terms cancel. Thus the cutoff source on the collar is $G_s=P_s g_s$, where before angular projection $g_s$ is the penetrating time transform of a smooth regular spin field compact in $0\le\tau\le1$. It is the commutator of the operator in (64), with $z,m,\lambda$ interpreted as differential operators, against $\chi$ on the original regular extreme. In particular it costs at most one derivative there.

We give useful bookkeeping for estimates of the sources. Choose a fixed small collar $0\le x\le x_0$ on which the ingoing formulas apply. On real frequencies, for $j\ge0$, each normalized spheroidal coefficient satisfies
$$
 \sum_{k=0}^3\sup_{0\le x\le x_0}|\partial_x^k g_{s,\ell m}(\omega,x)|
 +\sup_{x\ge x_0/2}(1+x)^8|G_{s,\ell m}(\omega,x)|
       \le C_j N^{-j}\mathcal N_{j+20},\qquad N=1+\ell+|\omega|.  \tag{65}
$$
The field before projection, and its explicit frequency derivative before projection, are also bounded in angular $L^2$ with these radial weights for $j=0$. For (65), apply $\mathcal D^{\lceil j/2\rceil}$ in the appropriate time and angular variables before transforming and use its positive symbol from (44) [not included]. At any $x$ the temporal $L^1$ norm on the cutoff slab and the spherical $L^2$ norm bound an individual coefficient. On the outer part $h_*$ is bounded, so a time factor for an explicit frequency derivative costs a bounded constant. On the inner part this assertion uses $g_s$ in penetrating variables. The radial trace norms and three radial derivatives on the inner collar follow from ordinary finite-time Sobolev estimates in smooth horizon and axis charts. On the outer end each coordinate-time or unit-sphere derivative costs at most $C(1+r)$ per physical derivative, since the rotation fields and angular chart frames have spatial length $O(r)$. All undifferentiated coefficient changes in the raw Teukolsky equation cost at most $(1+r)^8$: the radial rescaling is $x^{s+1/2}$, the coefficient of the second time derivative in (31) is $O((1+r)^2)$, and (3.28) costs at most $C(1+r)^2$ for conversion from the physical extremes. Differentiating these rational coefficients in smooth spin charts has the same bounds for spherical derivatives. The trace and local Sobolev estimates can be performed on unit-size physical balls, and the surface area costs at most another two powers of $r$. The weight in (59) [not included] more than covers these factors and the eight powers in (65). On the unit time slab the corresponding weighted physical Sobolev norms are propagated by the finite-time Maxwell estimate: spatial covariant derivatives on the regular foliation have bounded coefficient commutators in a finite atlas on the core and uniform Cartesian charts on the end. The logarithmic derivative of each fixed radial weight is bounded. Energy estimates for the commuted symmetric hyperbolic system followed by Grönwall give the claimed control by the initial norm. Near the future horizon one may use the outgoing-flux inequality for the regular Maxwell symmetric hyperbolic system with null outflow boundary, or extend smooth data across that boundary over a bounded collar for the finite-time local estimate. No high frequency estimate in this proof requires a vanishing Taylor coefficient at $x=0$.

For $s=-1$ the inner factor has modulus $x^{3/2}$ at real frequency. For $s=+1$ remove three source jets at every $d\ne0$. In (64) choose $p_3=c_1x+c_2x^2+c_3x^3$ so that $g_s-\mathcal L_{\rm reg}p_3=O(x^3)$. The first equation is $-2id c_1=g_s(0)$; at order $j=1,2$ the new term is $-2id(j+1)c_{j+1}$. Set $\rho=|d|/(1+|d|^2)^{1/2}$ and use a smooth cutoff $\eta_\rho$ equal to one for $x\le x_0\rho/4$ and zero for $x\ge x_0\rho/2$. Subtract the known function $P_s\eta_\rho p_3$ from the solution on this collar. It is an allowed particular term at the future horizon for $\operatorname{Im}z>0$, and does not alter the infinity condition. One can use this nonholomorphic cutoff for pointwise estimates of the already holomorphic physical transform. The new source is obtained by subtracting its exact differential image. On the inner collar its modulus is at most
$$
 C N^{10} a_j\, |x^{d_s-i b_f}e^{id/x}|
          \min(1,(x/\rho)^3),\qquad a_j=C_j N^{-j}\mathcal N_{j+20}
                         \quad(s=+1) .                              \tag{66}
$$
Here $a_j$ bounds the source Taylor norms by (65); for fixed-index complex arcs use a fixed finite bound instead. Indeed the recursion gives $|c_k|\le C(1+|\lambda|+|z|^2+|m|^2)^k\rho^{-k} a_j$ for $1\le k\le3$. With $\lambda=L^2=O(N^2)$ this costs at most $C N^6$. In the transition $D_x$ derivatives of the cutoff are bounded and $|d|/\rho=O(N)$ for the remaining radial derivative. Off the transition Taylor's formula and (64) prove (66); one further $O(N^2)$ factor from the potential is covered. The unsubtracted minus source has the same bound with $N^{10}$ and the minimum replaced by one. At observation radii $x\ge\delta$ the subtracted particular term has at most polynomial frequency cost, supported where $\rho\ge c\delta$. It will always be added back.


*[derivations.md, lines 1725–1767: §8.3, complete]*

### 8.3. Square integrability at nonzero synchrony

For the minus spin, (65), (68) [not included] and (69) [not included] give local spacetime $L^2$, including any prescribed finite number of time and angular commutations with enough initial derivatives. On compact radii this also holds for its first two radial derivatives by (31). On bounded-parameter sets any remaining powers of $L_{\log}$ are square integrable in frequency. The plus-spin upper bound in (69) [not included] gives absolute time-frequency integrability with sufficiently many derivatives, but squaring $|d|^{-1/2}$ does not suffice. We now use the first-order Maxwell equations for the **physical** cutoff field.

On $|2\omega-m|\le1/4$, $m\ne0$, one has $|\omega|\le5|m|/8$. Take $\kappa=r-ia\cos\theta$ and $v_0=(-\widehat\rho+i\widehat\sigma)/2=-\kappa^2(\rho-i\sigma)/2$; in this paragraph put the time cutoff on all field components. From [1, (2.13)], $\kappa(e_1^{\rm as}-i e_2^{\rm as})=\partial_\theta-i(a\sin\theta\,T+\csc\theta\,Z)$. The two Maxwell relations corresponding to [1, Remark 3.4] give the following triangular form after Fourier transformation, with hats on the cutoff fields understood:
$$
 L_0 v_0=c_0 e_4(\kappa^{-1}\alpha^{[-1]})+j_0,\qquad
 L_1(\kappa^{-1}\alpha^{[+1]})=c_1 e_4 v_0+j_1,\qquad
 L_i=\partial_\theta+m\csc\theta-\omega\sin\theta+i\cot\theta
                   \quad(i=0,1).                                   \tag{70}
$$
In the last term $i$ is the integer index $0$ or $1$. The $c_i$ are smooth bounded factors with their derivatives on each compact exterior annulus ($c_0=\kappa^2 H/(\sqrt2\Delta)$, $c_1=\sqrt2 H/(\Delta\kappa^2)$). The $j_i$ collect the cutoff commutators of these first-order equations and are controlled there by ordinary finite-time estimates. To interpret this Fourier transformation before having an $L^2_t$ bound for the middle field, use $im v_0=Z v_0$. The modified Maxwell equations express the latter in local first derivatives and values of the two extremes, plus the compact-slab terms. By (65), (68)–(69) [not included] these are inverse transforms of absolutely integrable profiles, as are their fixed-order derivatives with enough data regularity. Thus the Fourier identities hold distributionally and then almost everywhere with ordinary angular functions. The same procedure handles the conjugate polarization for a real field.

The factor $1/2$ in our $v_0$ is important for the coefficients just displayed. Here is a direct derivation with (3.28) of [1]. For $\mathcal F=F-i\star F$, put $w=\rho-i\sigma$, $E=e_1^{\rm as}+i e_2^{\rm as}$, $A_h=\alpha(E)$, $B_h=\underline\alpha(\bar E)$. The self-dual components are $\mathcal F(E,e_4)=2A_h$, $\mathcal F(\bar E,e_3)=2B_h$, $\mathcal F(e_3,e_4)=2w$, $\mathcal F(\bar E,E)=-2w$; the other mixed components vanish. Use $D=\kappa\bar E=\partial_\theta-iV_1$, $D_+=\bar\kappa E=\partial_\theta+iV_1$, $V_1=a\sin\theta T+\csc\theta Z$, $P=\Delta e_3$, $Q=H e_4$. All mixed radial-angular brackets vanish, $[P,Q]=-4r\Delta T$, $[D,D_+]=2i(2a\cos\theta T-\cot\theta V_1)$, and $HT=(P+Q)/2-a\sin\theta V_1$. Cartan's formula now gives
$$
 \tfrac12 d\mathcal F(D,P,Q)
    =\Delta H\kappa^{-2}D(\kappa^2w)+H Q(\kappa\Delta B_h/H),\qquad
 \tfrac12 d\mathcal F(D,D_+,Q)
    =H(D+\cot\theta)(\bar\kappa A_h)-H\kappa^{-2}Q(\kappa^2 w).
$$
Setting these equal to zero and inserting $\alpha^{[+1]}=-HA_h/(\sqrt2\Delta)$, $\alpha^{[-1]}=\Delta\kappa^2 B_h/(\sqrt2 H)$ proves (70) by the product rule. With the unhalved middle scalar in [1, (3.39)], the two right coefficients become $2c_0,c_1/2$ in these conventions.

For use in the full gradient and radial estimates, the other two triples give
$$
 \begin{split}
 \tfrac12 d\mathcal F(D_+,P,Q)&=\Delta H\kappa^{-2}D_+(\kappa^2 w)-H P(\bar\kappa A_h),\\
 \tfrac12 d\mathcal F(D,D_+,P)&=-\Delta H(D_++\cot\theta)(B_h/\bar\kappa)
                                   -H\kappa^{-2}P(\kappa^2 w).
 \end{split}
$$
For example $[D,D_+]=(2ia\cos\theta/H)(P+Q)-(\cot\theta+2a^2\sin\theta\cos\theta/H)(D_+-D)$. Substitution in Cartan’s formula, with $P H=-2r\Delta$ and $D_+\kappa=ia\sin\theta$, gives these expressions. Setting these four components of $d\mathcal F$ to zero determines $D,D_+,P,Q$ applied to $\kappa^2w=\bar U$ for a real field. On compact exterior annuli this gives the gradient estimate used in reconstruction directly from the two-form equation. In regular axis charts the paired $D+\cot\theta$ and $D_++\cot\theta$ on spins $+1,-1$ are the ordinary round lowering and raising derivatives up to a sign, together with $\mp ia\sin\theta\,T$. Their norms are bounded by the round covariant gradient and the time derivative. The invariant frame relations give the corresponding local bounds across the rotation axis.

For $i=0,1$ the real part of the round inner product of $L_i v$ against $\operatorname{sgn}(m)v$, integrating its derivative by parts in $\theta$, is bounded below by
$$
 \int \frac{|m|-\operatorname{sgn}(m)\omega\sin^2\theta+
                (i-1/2)\operatorname{sgn}(m)\cos\theta}{\sin\theta}
                  |v|^2 d\Omega
 \ \ge\ \frac{11}{40}|m|\,\|v\|_{L^2(S^2)}^2 .                   \tag{71}
$$
In fact the first expression equals the real part. The boundary term $\sin\theta\,|v|^2$ vanishes for bounded smooth spin components. For the inequality minimize $3/8+(5/8)z^2-|z|/2$ on $[-1,1]$, and use $|m|\ge1$. Consequently $\|v\|\le 40\|L_i v\|/(11|m|)$. Apply this first to $v_0$ and $\partial_r v_0$; $L_0$ is independent of $r$. On a compact annulus $e_4$ at fixed frequency is a bounded radial derivative plus a coefficient of size $O_K(1+|m|+|\omega|)$. The first equation controls those two middle quantities by up to two radial derivatives of the minus field, times a polynomial of degree at most two in $1+|m|+|\omega|$, and local source derivatives. The second equation and (71) now control the plus field by the same data, allowing one further such power. All the resulting square sums and frequency integrals are finite by (65) and the minus-spin estimate. Off this near-synchronous band the plus estimate (69) [not included] is square integrable as well. There the first derivatives of both extremes are square integrable on compacts and the middle is reconstructed as above from $im v_0$. This proves integrated local energy of the entire nonzero-mode part. For example $j=200$ in (65) covers the $N^{100}$ in (68) [not included], the $N^{12}$ in (69) [not included], two radial differentiations, spherical derivatives and all the extra spectral powers just used. Time commutation once more costs one initial derivative.

The same estimates apply to the compact portion of the penetrating slices by the change $t=\tau+h_*(x)$ and bounded frame comparison there. At large radius the physical conserved $T$-current with an exterior cutoff now proves uniform exterior energy for the nonzero-mode sum, exactly as in section 7.3 [not included]. For noncompact spatial data the outer flux truncation can use shrinking spheres on any bounded time interval as in section 3 [not included], or smooth cutoffs at radius $R$ with derivative $O(1/R)$ and the ordinary finite-time outer energy bound. In the compact exterior portion use the integrated estimate and its first time commutation to control the time supremum. For the axial average use the positive current of section 3 [not included] on $S^*_\tau$. These slices have axis-orthogonal normal, bounded positive lapse, and regular bounded geometry: they are the slices of that section on the inner collar, horizontal near infinity, and smoothly stationary spacelike in the intermediate compact region. Thus the lower comparison away from the horizon, the initial Hardy upper bound and the horizon flux balance in (10) [not included] apply with the same proof. The axial average contains all the stationary charge; throughout this argument it has already been subtracted. Orthogonality in azimuth proves (60) [not included].


*[derivations.md, lines 2937–2971: §14.1, complete]*

### 14.1. Pairing the two spins on an oscillatory end

Take $M=a=1$ and reverse $(m,\omega)$ to make $\omega>0$. Write $d=2\omega-m$, $k=\omega x+2\omega+d/x$, $\lambda=L^2$, $d_0=\lambda-1/4$ and $C=d_0^2+4\omega(m-\omega)$. The constant $C$ is strictly positive at every physical real angular level by [9, real algebraically special frequencies]. Define the companion of a *forced* scalar solution of (31) by
$$
 v=(d_0-2k^2-is k')u+2is k u'.
$$
Thus $v=((\partial_y+is k)^2-1/4)u-G$. This definition works also for an integrable source. When $k\ne0$, put $\psi=|k|^{-1/2}(u,v/\sqrt C)^t$. Using $k''=k-2\omega$ and $(k')^2=k^2-4\omega k+4\omega(m-\omega)$ gives
$$
 \psi'=-isH\psi+
 \begin{pmatrix}0\\2is\,\mathrm{sgn}(k)\sqrt{|k|}\,G/\sqrt C\end{pmatrix},
 \quad H=\begin{pmatrix}h&b\\-b&-h\end{pmatrix},\quad
 h=k-d_0/(2k),\qquad b=\sqrt C/(2k).                              \tag{120}
$$
For example the derivative of $v$ is the expression for $V_s'$ after (35) [not included] plus $2is kG$. Alternatively, differentiating the two entries in (120) yields (31) and the definition of $v$. For $D=\operatorname{diag}(1,-1)$ one has $DH=H^tD$ and
$$
 |v|^2-C|u|^2=4kJ,\qquad
 W(u_1,u_2)=\frac{\sqrt C}{2is\,\mathrm{sgn}(k)}
                         \det[\psi_1,\psi_2].                       \tag{121}
$$
These are pointwise algebraic identities. For the end coefficients of §6.1 [not included] the limiting squared Euclidean norm of $\psi$ on either end is
$$
 |a_{e,-s}|^2+16|a_{e,s}|^2/C .
$$
For the pure $\sigma=s$ column, $u$ has power $t_e^{-3/2}$, $u'=i s k u+O(u)$, and $v=-4k^2u+O(|k|\,|u|)$. Consequently only the second normalized component survives in modulus at the end. In the $\sigma=-s$ column the first component has limiting modulus one. The flux identity (37) [not included], with overall sign $\mathrm{sgn}(k)$ as in §5.4 [not included], and (121) then give $|v|/\sqrt{C|k|}\to0$ for this column. This proves the formula also for sums of the two phases. In particular for a single pure end the absolute flux $4|J|/C$ is the squared normalized amplitude. No uniform lower bound on $C$ has been used. [Real spin-one flux and positivity](https://arxiv.org/abs/2102.06734)

Choose a sufficiently large constant $K_0$, allowed to depend on the fixed compact observation and source regions. For each end use the outer section $|k|=K_0N$ on its monotone arm. In the one-minimum case it exists on both arms because $k_{\min}=2\omega+2\sqrt{\omega d}=O(N)$. The interval between the sections, called the core in this section, contains any prescribed fixed enlargement of $I\cup J$ when $K_0$ is chosen for that enlargement. Indeed $|k|+|k'|\le C_{I,J}N$ there, and the sets $|k|\le K_0N$ are intervals. On either outer end $|k|\asymp t_e$ where $t_R=\omega x$, $t_L=|d|/x$. This follows from the two exponentials in $k$, whose product has size $O(N^2)$, and $2\omega=O(N)$. On the ends define the positive symmetrizer $P$ with diagonal entries one and off-diagonals
$$
 q=b/h=\frac{\sqrt C}{2k^2-d_0}.
$$
Here $|q|\le1/2$, because $|d_0|+\sqrt C=O(N^2)$. One has $PH=H^tP$. On each outer monotone arm $q$ is monotone in $k^2$, with total variation at most $1/2$. Differentiating $\psi^*P\psi$, using uniform equivalence to $|\psi|^2$, and integrating the resulting inequality for its square root transfers each normalized homogeneous amplitude to the section with cost $O(1)$ in both directions. For (120), relative to the homogeneous column with the prescribed outgoing coefficient the error in $\psi$ at the section or farther out is at most
$$
 \frac{C'}{\sqrt C}\int_{\text{that end}}\sqrt{|k|}\,|G|\,dy.       \tag{122}
$$
This follows by Duhamel with that uniformly bounded propagator. For an integrable tail as in (122), the usual variation-of-constants end amplitudes exist at each fixed frequency, by the end expansions. The first-order variables are used only where $k\ne0$.


*[derivations.md, lines 5932–5944: §35.1, complete]*

### 35.1. Holomorphic groups of angular levels

Scale to $M=a=1$, fix $s=\pm1$ and a signed $m$. Partition the real axis into intervals $I_j=[j/2,(j+1)/2]$, $j\in\mathbb Z$. Both thresholds are endpoints. In one interval put $H=2+|m|+|j|$, $\alpha_c=(2j+1)/4$. Use $A(z)$ for the angular pencil in the $\lambda=L^2$ convention and $\mathcal D(z)=A(z)+16(1+z^2)$. On the complex unit neighborhood of $I_j$ its bounded change from $A(\alpha_c)$ has norm at most $C H|z-\alpha_c|$, by the angular formula after (41) [not included]. At real $\alpha_c$ its eigenvalues differ from $(\ell+1/2)^2$ by at most $C H^2$, by min–max. In particular all negative eigenvalues have magnitude at most $C H^2$.

For $n_0=\lceil C_0 H\rceil$ with a large absolute $C_0$, and $n=2^q n_0$, $q\ge0$, choose $\mathfrak r_n\in[n^2,2n^2]$ at distance at least $c n$ from the spectrum of $A(\alpha_c)$. To see existence, the slightly larger interval $[n^2-n,2n^2+n]$ contains at most $C n$ eigenvalues even after counting multiplicity, by the round comparison. Removing intervals of radius $c n$ around them leaves an available radius for a sufficiently small absolute $c$. On the circle $|\zeta|=\mathfrak r_n$ near its positive real point the distance to the spectrum is at least $c'(n+\mathfrak r_n|\arg\zeta|)$: use the radial gap on $|\arg\zeta|\le c''n/\mathfrak r_n$ and then the imaginary part through $|\arg\zeta|\le\pi/2$. On the rest the distance is at least $c'\mathfrak r_n$, since the negative spectrum is confined to $[-CH^2,0]$. As a result the integral of the squared resolvent norm along the circle is at most $C/n$. The resolvent identity and the Neumann series on the circle give a holomorphic projection $P_n(z)$ satisfying $\|P_n(z)-P_n(\alpha_c)\|\le C H/n$. Choose $C_0$ so this bound is at most $1/16$. The projections are nested and exhaust the identity strongly, by the same bound tending to zero and orthogonal exhaustion at $\alpha_c$.

Use the projections $\Pi(z)=P_{n_0}(z)$ for the first group, and $P_n(z)-P_{n/2}(z)$ for the others. For $\alpha\in I_j$ real let $E=\operatorname{Ran}\Pi(\alpha)$. The map $S(z)=\Pi(z)|_E$ identifies $E$ holomorphically with the moving range near $\alpha$. In fact $\|\Pi(z)-\Pi(\alpha)\|\le1/4$ by the preceding estimates. Both $S(z)$ and its inverse on that range are bounded by two. The inverse is $(\Pi(\alpha)S(z))^{-1}\Pi(\alpha)$ there. The angular matrix $A_b(z)=S(z)^{-1}A(z)S(z)$ in these coordinates satisfies
$$
 A_b(z)-A_b(\alpha)=S(z)^{-1}\Pi(z)(A(z)-A(\alpha))|_E,\qquad
 \|A_b(z)-A_b(\alpha)\|\le C H|z-\alpha| .                          \tag{322}
$$
The identity follows since $A(\alpha)$ maps $E$ into itself and $\Pi(z)$ commutes with $A(z)$. At each real $\alpha$, the eigenvalues of $\mathcal D(\alpha)$ on the group are comparable to $n^2$. For the bottom group the lower bound uses (44) [not included] and $1+\ell+|\alpha|\gtrsim H$, and $n_0\asymp H$. For the others use the enclosing two circles. The upper bound follows from the upper circle in either case. Consequently $\|A_b(z)\|\le C n^2$ and, for $|z-\alpha|\le c$ with sufficiently small fixed $c$, the inverse of $\mathcal D_b(z)=A_b(z)+16(1+z^2)$ has norm at most $C n^{-2}$. Thus inserting $\mathcal D^J$ on any angular-time input gives a factor $C_J n^{-2J}$ on this complex group. The coordinates based at $\alpha_c$ can be used to define a single holomorphic expression throughout the interval. The ones based at $\alpha$ give its local norm estimates. None of these constants depends on a gap between adjacent physical levels inside a group.


*[derivations.md, lines 6106–6152: §36.2, complete]*

### 36.2. Continuation of the normalized end matrices

Work in the holomorphic coordinates (322) based at $\alpha$. Use $e=+1$ at the outer end and $e=-1$ at the inner end, $\xi_+=z$, $\xi_-=2z-m$, $\rho=\operatorname{sgn}\xi_e(\alpha)$. In the end variable $t=\rho\xi_e(z)x^e$ put
$$
 \beta=2\rho z,\quad D=z(2z-m),\quad \varsigma=e\rho s,\quad
 q=t+\beta+D/t,\quad \Phi=t+\beta\log t-D/t,\quad
 \gamma_p=-\tfrac12-p\varsigma,\quad h_p=t^{\gamma_p}e^{ip\Phi},
 \qquad p=\pm1 .
$$
Here the logarithm is real on the positive ray. The outgoing choice at either end is $p=\rho$, since its leading exponential is $e^{i\xi_e(z)x^e}$. The equation is $(t\partial_t)^2 U+(q^2+2i\varsigma(t-D/t)-A_b(z))U=0$. In place of a high-order end series use the two leading columns $h_\mu I$ and denote their variation-of-constants coefficients by $a_\mu$. To construct phase $p$ use $c_\mu=(h_\mu/h_p)a_\mu$. With $q=t\Phi'$ the residual divided by $h_\nu$ is
$$
 R_\nu=\big[\gamma_\nu^2+2i\nu\gamma_\nu(\beta+2D/t)\big]I-A_b(z).
$$
Indeed $t\partial_t q=t-D/t$. The determinant of the two scalar leading columns in $(U,t\partial_t U)$ is $h_+h_-\,d_0$ with $d_0=\gamma_- -\gamma_+-2iq$. Variation of constants gives
$$
 (t\partial_t)c_\mu=
    [\gamma_\mu-\gamma_p+i(\mu-p)q]c_\mu
       +\frac{\mu}{d_0}\sum_{\nu=\pm1} R_\nu c_\nu.                 \tag{335}
$$
The angular matrix in (335) occurs polynomially in the numerator. The scalar denominator is controlled by the end variable.

For each phase use the ray $t'=t+ipu$, $u\ge0$, and integrate (335) from infinity with free pair $c_p=I,c_{-p}=0$. At the section $|z-\alpha|\le c\sigma/T$ implies $\Re t\asymp T$ and $|\Im t|\le C$. At every later ray point $|t'|\ge c'(|t|+u)$, also when the integral starts from a point already up the ray. This follows from the positive real part and the outward imaginary direction, with at most a bounded initial imaginary displacement in the opposite direction. The angular norm is $O(B^2)$, $|\beta|=O(B)$ and $|D|=O(B^2)$. By enlarging the multiplier in $B=C_1n$ we may use $B\ge4$, $\|A_b\|\le B^2$, $|\beta|\le B$ and $|D|\le B^2$. Thus $|d_0(t')|\gtrsim |t'|$, $\|R_\nu(t')\|\le C B^2$. The integration factor in the diagonal evolution from $t'$ back to $t$ is one for $\mu=p$. For $\mu=-p$ it is
$$
 (t/t')^{\gamma_{-p}-\gamma_p}
       \exp\!\big(2ip[\Phi(t')-\Phi(t)]\big).
$$
The magnitude is at most $C(1+u/|t|)^2 e^{-u}$ since
$d\,\Im(p\Phi(t+ipu))/du=\Re(1+\beta/t'+D/(t')^2)\ge1/2$.
Including $|dt'/t'|$ the Volterra operator on bounded pairs has norm at most $C B^2\int_0^\infty(|t|+u)^{-2}du\le C B^2/|t|$. Choose the fixed multiplier $C_2$ in (332) [not included] so this is at most $1/4$ on all section rays. For an explicit sufficient size for this contraction, start with $|\Re t_0-T|+|\Im t_0|\le 1/4$, decreasing $c$ in the section disk. Along the whole ray $|t_0+ipu|\ge (T+u)/2$. The triangle inequality also gives $|t/t'|\le2$ for two successive ray points, because the modulus can decrease only across an initial imaginary displacement of at most $1/4$. For the negative exponent in the integration factor use $|t'/t|^2e^{-u}\le(1+u/|t|)^2e^{-u}\le1$ at $|t|\ge2$. For $T\ge 1024B^2$ these facts give $\|R_\nu\|\le3B^2$, $|d_0|\ge |t'|$ and modulus at most four for either integration factor. Summing the two columns gives norm at most $24B^2\int_0^\infty 4(T+u)^{-2}du=96 B^2/T<1/4$. At an exterior evaluation on (340) [not included] the same bounds hold after reducing $c_4$ to make its initial imaginary displacement at most $1/4$ and replacing $T$ in the ray lower bound by $t_\alpha$. Its Neumann series converges uniformly there, gives analytic dependence on $z$, and has error $O(B^2/|t|)$ from the free pair. Variation of constants gives $U=h_p\sum_\nu c_\nu$ and $t\partial_t U=h_p\sum_\nu(\gamma_\nu+i\nu q)c_\nu$.

These are the pure radiation solutions in §35.2 [not included]. One way to check the choice even for the dominant power on the real line is to go far enough up the vertical ray for the higher-order construction in §35.2 [not included] to apply at the same fixed parameters. Dividing that column and its derivative by $h_p$ and solving the leading two-by-two system gives $c_p\to I$, $c_{-p}\to0$. Its error after removing the leading derivative is smaller than $o(|t|)$ there, by its pure series. The column consequently satisfies the integral equation just proved. For the opposite row the factor $e^{-u}$ annihilates its bounded terminal value in the limit. The two columns agree by contraction and ordinary uniqueness back to the section. This check avoids imposing a real-axis leading-power condition alone on a dominant column.

At the section use columns $T^{-\gamma_p}U_p$, and rows consisting of their values and their derivatives $\partial_*$. Call the resulting matrix $\mathbb T_e(z)$. For $|z-\alpha|\le c\sigma/T$ the phase moduli at the section are bounded since $|\Im t|\le C$, $|\beta\arg t|\le CB/T$, $|\Im\beta|\log |t|\le C T^{-1}\log T$, and $|D/t|\le C$. Hence
$$
 \|\mathbb T_e(z)\|\le C,\quad \|\mathbb T_e(\alpha)^{-1}\|\le C,\qquad
 \|\mathbb T_e(z)-\mathbb T_e(\alpha)\|
        \le C T |z-\alpha|/\sigma .                                 \tag{336}
$$
The last bound uses the concentric half disk and the operator Cauchy estimate. On each real orthogonal angular level the original trace determinant has modulus two by the real pure end expansion. The derivative row scaling contributes $1/T$, the column scalings contribute $T^{-\gamma_+-\gamma_-}=T$, and every entry is bounded. This proves the inverse bound independently of the dimension. On a sufficiently small concentric disk the continued inverse is bounded as well.

Past either section on a lower contour at real part $\alpha$ with $|\Im z|(x+x^{-1})\le C$ and $|z-\alpha|\le c\sigma B^{-5}$, the same ray proof yields
$$
 \|T^{-\gamma_p}U_p(z,y)\|\le C(t_\alpha/T)^{\gamma_p},
 \qquad t_\alpha=|\xi_e(\alpha)|x^e\ge T .                          \tag{337}
$$
Here $|\Im t|\le C$ at the evaluation point, $|\arg t|\le C|z-\alpha|/\sigma$, and $|\Im z|\log(2+t_\alpha)\le C$. For the latter use $|\xi_e(\alpha)|\le C B$, $|\Im z|\le c B^{-5}$ and $|\Im z|x^e\le C$. This proves the bound for both end columns also when their physical arguments go arbitrarily far down the throat or out to infinity.


*[sharper_estimates.md, lines 431–451: §42.3, complete]*

### 42.3. Reflected signals and a horizon-reaching source

Here is the finite-cylinder uniqueness step in physical variables. For a fixed $m$ the principal time matrix is $A_2=p^2-P_n\sin^2\theta P_n$ on the finite range, or $p^2-\sin^2\theta$ in the full equation. With angular pairing at each radius put
$$
 e=\tfrac12\big(\langle U_t,A_2U_t\rangle+\|U_y\|^2+
        \langle U,A_0U\rangle+p^2\|U\|^2\big),\qquad
 j=\Re\langle U_t,U_y\rangle .
$$
Testing (55d) [not included] by $U_t$ gives $\partial_t e-\partial_y j\le C_m e+\|U_t\|\,\|G\|$, since the first- and zeroth-order coefficients have norm at most $C_m p^2$. Also $|j|\le e/\sqrt{p^2-1}$. At a fixed left wall $a$ and right wall $b$ the contribution to the time derivative of cylinder energy is $j(b)-j(a)$. Homogeneous Dirichlet walls have $j=0$. The local characteristic conditions $U_y(a)=A_2(a)^{1/2}U_t(a)$, $U_y(b)=-A_2(b)^{1/2}U_t(b)$ contribute the negative sums of the two $A_2^{1/2}$ quadratic forms. On a shrinking domain whose edges move inward with speed $1/\sqrt{p^2-1}$ the edge terms are nonpositive by the bound for $j$. These identities give uniqueness and the domain of dependence by Grönwall. For smooth compact forcing the real synthesis solves the forced equation by the unit radial jump and angular exhaustion, initially in distributions. Smooth data give local regularity by angular and time commutation in the real synthesis and then by the radial equation. Its proved past support therefore identifies it with forward evolution on every such cylinder. In particular, for initial or forced support in $J$ active only after time zero, the earliest possible effect of a wall at $b$ on $I$ is at least $\inf_{y'\in J,y\in I}(D(b,y')+D(y,b))$, with the corresponding bound at $a$. The energy identity allows lower-order growth on an artificial cylinder. It only asserts agreement up to the first return. The exact end maps (389) [not included] retain the exterior scattering.

There is a local-in-time reduction from the physical horizon source to these compact forcings. Keep a finite outer source truncation, fix $m$, take an inner cutoff $\eta$ below the observing annulus and use the penetrating representation $G=P_s g$ of (64). Set $d=2z-m$, $c=-1/2-2iz$, $\Gamma=(1/4+2iz+2zd)I-A(z)$ and $g_0=g(0),g_1=\partial_xg(0)$ in regular variables. In the plus equation multiply the source by $d^2$ and subtract the differential image of $P_+\eta(c_1x+c_2x^2)$, where
$$
 c_1=\tfrac{i d}{2}g_0,\qquad
 c_2=\tfrac{i d}{4}g_1+\tfrac18(1+2c+\Gamma)g_0 .                 \tag{393}
$$
The constant and linear rows of the image are $-2idc_1=d^2g_0$ and $(1+2c+\Gamma)c_1-4idc_2=d^2g_1$. Both coefficients in (393) are differential operators in angular variables and penetrating time. Hence this particular is supported on the same finite regular time slab near the horizon. The residual is $P_+O(x^2)$ and thus has absolute size $O(x^{3/2})$ on the real frequency axis, times smooth transformed inputs and polynomial spectral factors. The minus equation already has that radial power.

Cut off this residual smoothly at $x'\ge\epsilon$, then send $\epsilon\downarrow0$. For each positive $\epsilon$ the force is compact in horizontal time and radius. The omitted force near zero first activates at $t=2/x'-2\log x'+O(1)\to+\infty$ by the regular time transformation. On a prescribed finite observation interval its removal therefore leaves the forward solution unchanged once $\epsilon$ is small. On the real synthesis side the kernel for a compact observer costs at most $C B(x')^{-1/2}$ near the inner end by (334) [not included], (337), and $1+|\log x'|\lesssim (x')^{-1/2}$ in the core. The remaining radial measure is bounded by a smooth spectral envelope times $x' dx'/x'$. For a fixed outer truncation smoothness on the bounded regular switch slab supplies as many angular and temporal powers as needed to absorb the polynomial factors in (393) before dominated convergence. The cutoff simply multiplies the residual forcing. No radial derivative of this last cutoff is taken. [Regular source equation](derivations.md#81-the-penetrating-data-as-sources) · [Real core and end bounds](derivations.md#361-the-real-kernel-between-the-matching-surfaces) [not included]

The limiting real result is $d^2$ times the synthesis of §40.2 [not included] at the observer. Indeed compare (393) with $d^2$ times the particular (126) [not included]. For a real nonthreshold angular level the difference has the form $P_+(h_0+h_1x+O(x^2))$ near zero with $h_1=\Gamma h_0/(2id)$ because its differential image vanishes to second regular order. The pure left column has the same first coefficient relative to its leading one by its end expansion and (64). Their Wronskian is $P_+^2 O(x^2)=O(x)$ in the $y$ derivative and hence vanishes at the horizon end. At the outer end the difference of the particulars is zero. Green's identity gives equality at the observer. Thus $(2i\partial_t-m)^2(U_{\rm real}-U_{\rm forward})=0$ there. The forward field vanishes below a finite time. The compact-observer unfiltered real synthesis tends to zero as $t\to-\infty$ by its integrable real envelope, proved before causal identification in §40.2 [not included]. A function of the form $(A+Bt)e^{-imt/2}$ with that property has $A=B=0$. For the minus equation one takes the compact residual limit directly. Finally remove the outer truncation by the increasing activation times and summable shells of (379) [not included]. This gives the general-data identification used in Theorem 48. The auxiliary differentiations at fixed truncation do not enter its $W_{11}$ estimate. $\square$


*[sharper_estimates.md, lines 1417–1444: §50.1, complete]*

### 50.1. A real radial estimate through a vanishing Starobinsky constant

For $\alpha>0$, $d_h=2\alpha-m>0$, put $k=\alpha e^y+2\alpha+d_he^{-y}$, $k_0=2\alpha+2\sqrt{\alpha d_h}$, $d_0=\lambda-1/4$ and $C=d_0^2+4\alpha(m-\alpha)$. Every real separation level satisfying $k_0\ge1$, $|d_0|\le k_0^2/8$, $|C|\le k_0^4/256$ obeys
$$
 |K(y,z)|\le 37\frac{\sqrt{k(y)k(z)}}{k_0^2},\qquad
 \frac{|\partial_y K(y,z)|}{k(y)}
          \le 60\frac{\sqrt{k(y)k(z)}}{k_0^2}.                       \tag{448}
$$
Here $z$ is the **source log radius**, and diagonal derivatives are one-sided. The formula includes both signs of $C$ and $C=0$. It supplies the small-$\lambda$ step of (400) [not included] and the same step for general angular compressions.

In (120) use the positive normalizer $b_0=k_0^2/16$ and write $Y=(u,v/b_0)^t/\sqrt k$, with $v=(d_0-2k^2-is k')u+2is k u'$. Direct differentiation of the forced equation gives
$$
 Y'=-is H Y +(0,2is\sqrt{k}\,g/b_0)^t,\qquad
 H=\begin{pmatrix}h&b_0/(2k)\\-C/(2kb_0)&-h\end{pmatrix},
 \quad h=k-d_0/(2k).
$$
Put $b=2k^2-d_0$, $q=\sqrt{b^2-C}/(2k)$, $d_b=b+\sqrt{b^2-C}$ and
$$
 S=\begin{pmatrix}1&-b_0/d_b\\-C/(b_0 d_b)&1\end{pmatrix}.
$$
Then $HS=S\operatorname{diag}(q,-q)$. The square root is positive, $d_b\ge 15k^2/8$, and $d_b$ increases with $k$. In the induced maximum row-sum norm, $\|S-I\|\le1/30$. Since $1/d_b$ goes from zero to its maximum and back, $\int\|S'\|\,dy\le2/30$, whence $\int\|S^{-1}S'\|\,dy\le2/29$.

For $Z=S^{-1}Y$ the diagonal free phases have modulus one. The $+iq$ row is integrated from $-\infty$ and the $-iq$ row backwards from $+\infty$. These conditions set the incoming coefficients to zero. To check the choice, $q-k=O(1/k)$ on each end and $S\to I$. For a pure large solution write $u=\sqrt{k}\, e^{-is\int k}a$. Its end expansion gives $a\to a_\infty\ne0$, $a',a''=O(1/k)$. Its equation gives $2is k a'=-d_0a+O(1/k)$ since $k''/(2k)-(k')^2/(4k^2)\to1/4$ with error $O(1/k)$. Thus $v/\sqrt k=e^{-is\int k}(d_0 a+2is k a')\to0$ in modulus. The other pure solution has $u\sim c k^{-3/2}e^{is\int k}$, its first row vanishes and its second row has nonzero limiting modulus. The prescribed outgoing phases at the two ends are respectively $-\int k$ and $+\int k$. These expansions follow from the pure end construction before the matching problem, including at $C=0$. [Radiation convention and end columns](derivations.md#362-continuation-of-the-normalized-end-matrices)

The integral operator for the coupling $-S^{-1}S'$ on bounded pairs has norm at most $2/29$. For $g=\delta_z$ its free term costs at most $(30/29)2\sqrt{k(z)}/b_0$. The convergent Neumann series constructs the unique outgoing solution. Recovery of $u$ costs at most $(31/30)\sqrt{k(y)}$. After $P$ terms (indices $0$ through $P-1$) the error in the kernel, in units of $\sqrt{k(y)k(z)}/k_0^2$, is at most $(992/27)(2/29)^P$. The full bound is $992/27<37$. The first row of the original system gives $u'=(k'/(2k)-is h)u-is b_0\sqrt{k}\,Y_2/(2k)$. The corresponding factor after division by $k$ is at most $1/2+17/16+1/32=51/32$. This proves (448).

For a finite radial check place both end sections at $k=k_e>k_0$ and set the coupling $-S^{-1}S'$ to zero beyond them. Its discarded $L^1$ norm is at most $\epsilon_e=(60/29)\max(b_0,|C|/b_0)/d_b(k_e)$ by the two monotone tails. The resolvent identity for the two contractions gives a value error at most $(992/27)\epsilon_e/(1-2/29)$ in the units of (448), with $60$ in place of $992/27$ for the scaled derivative at interior observations. The code compares this regular first-order propagation against integration of the original radial Teukolsky equation in 24 cases. At $k_e=12 k_0$ the maximum normalized discrepancy was $2.95\times10^{-5}$ rounded up, inside the individual analytic truncation allowances. The largest allowance in those cases was below $0.0145$. These allowances concern the finite-section error of exact ODE solutions. [Radial check](verify_threshold_subspaces.py)


*[sharper_estimates.md, lines 2248–2292: §58, complete]*

## 58. A direct bound on the small upper semicircles

**Proposition 68.** Fix the azimuth $m$, the spin $s=\pm1$, a finite round angular compression as in §42 [not included], and a compact set of pairs of exterior log radii. For $z$ approaching either real threshold through $0\le\arg(z-\zeta)\le\pi$, the compact Green matrix and each of its two one-sided first radial derivatives are bounded. The bound here may depend on the compression. At the common threshold $m=\zeta=0$ the limiting kernel on a round level $\ell$ is
$$
        -\frac{e^{-(\ell+1/2)|y-y'|}}{2\ell+1}.                      \tag{498}
$$
This bound supplies the small semicircles in §42.2 [not included] independently of (55c) [not included]. The uniform real bound (391) [not included] and the large-arc estimate (388) [not included] there are still used for passage to all angular levels.

It suffices to use analytic scalar eigenvalue germs $\lambda(z)$ of the fixed angular matrix at $\zeta$. To see this even for repeated compressed eigenvalues, separate the distinct eigenspaces of the Hermitian matrix at the real point by small Riesz circles. On each corresponding range the map sending its old basis to the new range by projection is analytic and invertible onto its image. Normalize its columns by the inverse square root of $S(\bar z)^*S(z)$, which is analytic near the identity. The resulting matrix is orthonormal for real $z$ there. In each block subtract its scalar analytic trace divided by dimension. If the remainder vanishes identically the block is scalar. Otherwise divide by the lowest nonzero power of $z-\zeta$ in that remainder. The new limiting coefficient is a nonzero traceless Hermitian matrix, so its distinct eigenspaces split the block into strictly smaller ones. Induction gives a local analytic diagonalizer with bounded inverse. Since the radial operators commute with this same matrix at each $z$, it suffices to prove the assertion on each germ.

Write $d=2z-m$, $D=zd$, $t_R=z e^y$, $t_L=d e^{-y}$ and use upper determinations of the two separate logarithms. Put $\mathscr L=\log z+\log d$. Start with $m\ge0$; conjugation with $z\mapsto-\bar z$, $m\mapsto-m$ and polar reflection gives the kernel bound at the reflected thresholds. The outgoing scalar end columns are normalized with leading factor $e^{i(t_e+2z\log t_e-D/t_e)} t_e^{-1/2-es}$, where $e=+1$ on the right and $-1$ on the left. Let $\mu^2=\lambda(\zeta)-4\zeta^2$ with $\mu\ge0$ or $\mu=i\nu$, $\nu>0$, and put $\kappa_e=2i\zeta-es$. On the ray at that end the model column at the limiting parameters is
$$
 U_e(t)=(-2i)^{-\kappa_e}t^{-1/2}W_{\kappa_e,\mu}(-2it).
$$
The arguments of $-2it$ range from $-\pi/2$ to $\pi/2$. The unit coefficient in its expansion at infinity fixes its normalization. [Whittaker definitions and connections](https://dlmf.nist.gov/13.14) · [Large-argument expansion](https://dlmf.nist.gov/13.19)

Here are error bounds sufficient on the *closed* sector. At a fixed large $|t|=T_0$ the exact value and log slope differ from the model evaluated on the same ray by $O(|z-\zeta|+|D|)$. Indeed the signed outgoing Volterra construction after (55d) [not included] on $t+iu$, $u\ge0$, is a uniform contraction for the bounded parameter set: $|t+iu|\ge (|t|+u)/\sqrt2$, and the opposite exponential decays at least as $e^{-u}$ after increasing $T_0$. The factored series and its integral are analytic in the coefficients $2z,D,\lambda$ in a fixed neighborhood of their limits, uniformly in $\arg t\in[0,\pi]$ at that section. This follows by the same uniform contraction on a slightly enlarged parameter neighborhood and Cauchy's inequality there. Finite propagation to $|t|=1$ preserves this error. Now take $\sqrt{|D|}\le|t|\le1$ at fixed argument and $v=-\log |t|$. In the equation with derivative $t\partial_t$, the potential is
$$
 (t+2z+D/t)^2+2ies(t-D/t)-\lambda(z).
$$
The logarithmic $L^1$ difference from the model is at most $C[(|z-\zeta|+|D|)(1+|\log|D||)+\sqrt{|D|}]$, denoted by $E$. This tends to zero at least as a positive power of $|z-\zeta|$ times a logarithm. For $\mu>0$ the inward model propagator from $v'$ to $v\ge v'$ costs $C e^{\mu(v-v')}$ by diagonalization of the constant matrix and the integrable $O(e^{-v})$ perturbation. Hence Duhamel and Grönwall give error $O(E |t|^{-\mu})$ in value and log slope. For $\mu=i\nu$ the two normalized model Frobenius solutions have bounded fundamental matrix and inverse on all these rays. For $\mu=0$ both matrices have norm $O(1+v)$. Variation in the model basis bounds the error in either case by $C E(1+|\log |D||)^3$, including the data error at $|t|=1$. These arguments apply also to a second solution with prescribed bounded data at $|t|=1$; general data are compared to the model with the same two values there.

Evaluate $W=H_L H_R'-H_L'H_R$, with prime denoting $d/dy$, at $e^y=\sqrt{|d|/|z|}$ so both $|t_e|=\sqrt{|D|}$. In every power retain the two logarithms in $\mathscr L$. Three different estimates result.

* For $\mu>0$ the Whittaker coefficient of $t_e^{-\mu}$ is $C_e=(-2i)^{1/2-\mu-\kappa_e}\Gamma(2\mu)/\Gamma(1/2+\mu-\kappa_e)$. It is nonzero, since $2\zeta=m>0$ at nonzero synchrony and at zero the denominator has argument $\ell+1+es\ge1$. Its leading vector in value and $t\partial_t$ slope is $C_e t_e^{-\mu}(1,-\mu)+o(|t_e|^{-\mu})$. This includes integer indicial differences by the leading term at a regular singular point; the logarithmic term there has the smaller size $O(|t_e|^\mu(1+|\log |t_e||))$. All rays used have bounded argument. The opposite signs of the two log slopes in $d/dy$ give
$$
 W=-2\mu C_L C_R\exp(-\mu\mathscr L)(1+o(1)).                        \tag{499}
$$
* For $\mu=0$ write the expansion as $a_e+b_e\log t_e+O(|t_e|(1+|\log |t_e||))$, with $b_e=-(-2i)^{1/2-\kappa_e}/\Gamma(1/2-\kappa_e)\ne0$. The same error holds after subtracting $b_e$ in the log slope. This case requires nonzero synchrony. The two products involving logarithms in the Wronskian have the *same* sign. The quantified overlap error above allows one extra logarithm, giving
$$
 W=b_L b_R\mathscr L+a_L b_R+b_L a_R+o(1).                          \tag{500}
$$
* For $\mu=i\nu$ the two coefficients $A_e,B_e$ of $t_e^{i\nu},t_e^{-i\nu}$ are as in (479) [not included] with $\kappa_e=im-es$. Again $m=2\zeta>0$. The Wronskian is $2i\nu(A_LA_R e^{i\nu\mathscr L}-B_LB_R e^{-i\nu\mathscr L})+o(1)$. On a sufficiently small upper half-disk around $m/2$, $\Im D=(4\Re z-m)\Im z\ge0$, and $0\le\Im\mathscr L\le\pi$. The modulus ratio of the second term to the first is at most
$$
 \left|\frac{B_LB_R}{A_LA_R}\right| e^{2\pi\nu}
       =\frac{\cosh\pi(m-\nu)}{\cosh\pi(m+\nu)}<1 .                 \tag{501}
$$
This follows from gamma recurrence and reflection as in (48) [not included], for either spin. Both terms are bounded and the first is bounded away from zero on this sector. [Gamma identities](https://dlmf.nist.gov/5.5)

To check the numerator at $m\ne0$, take at the *regular* end, whose nonzero frequency has a nonzero limit, a companion to its radiating column. Choose independent fixed data for the companion at a fixed compact radius such that the determinant with the limiting radiating column is nonzero. This gives a basis there, with uniformly bounded inverse also on any fixed compact hull. At the matching point both members of this basis have bounds $O(|D|^{-\mu/2})$ on their values and slopes for $\mu>0$, $O(1)$ on both for imaginary root, and $O(1+|\log |D||),O(1)$ respectively for the double root. For the companion, transfer from the fixed radius to the regular $|t|=1$ section is a uniformly bounded distance, and the above comparison with arbitrary section data gives those same estimates. The singular radiating column has the corresponding matching bounds. Express it in this regular basis by taking its Wronskians with the basis columns. Each Wronskian in the numerator costs at most $C|D|^{-\mu}$, $C$, or $C(1+|\log |D||)$ respectively; the double root uses the bounded slope in each product. Equations (499)–(501) divide exactly these costs. The singular column divided by $W$ thus has bounded coefficients throughout the compact hull, proving the Green and derivative bounds.

For $m=0$ the matching radius is $\sqrt2$ and the round endpoint has $\mu=\ell+1/2$. On any compact hull the same dominant vectors as in (499) hold: a bounded log-radius displacement propagates their errors by a fixed constant, and the limiting equation is $u''-\mu^2u=0$ there. In the ordered product $H_L(y_<)H_R(y_>)/W$ the signed factors $d^{-\mu}z^{-\mu}$ cancel against $\exp(-\mu\mathscr L)$. The remaining exponential gives (498). Taking $\log D$ on the principal branch would give a spurious sign in (499) at the negative real boundary for these half-integer $\mu$, because $\mathscr L=\log2+2\log z$ spans a full turn. The radial derivative estimates follow from the same two vectors on each ordered triangle. Analytic angular diagonalization gives the assertions for the whole fixed compression.

To use this in (392) [not included], take the **first** power of each rational factor there. At fixed $\epsilon>0$ the factor vanishes like the arc radius while the compact kernel is bounded by the proposition. Let the two small arcs shrink, then use (388) [not included] on the large arc, and finally send $\epsilon$ to zero at fixed interior $z$. The resulting maximum-principle bound has the real constant of (391) [not included]. Neither the angular condition number nor any of the fixed-block constants in (499)–(501) enters the subsequent angular limit. $\square$


## Sources cited by number in the supporting notes above

*[derivations.md, lines 6924, 6938 and 6940: the three entries of the supporting notes' bibliography that the excerpts above cite as [1], [8] and [9]; the other entries are not reproduced]*

[1] G. Benomio and R. Teixeira da Costa, *The Maxwell equations on full sub-extremal and extremal Kerr spacetimes*. https://arxiv.org/abs/2512.08917

[8] R. Teixeira da Costa, *Mode stability for the Teukolsky equation on extremal and subextremal Kerr spacetimes*. https://arxiv.org/abs/1910.02854

[9] M. Casals and R. Teixeira da Costa, *The Teukolsky–Starobinsky constants: facts and fictions*. https://arxiv.org/abs/2102.06734
