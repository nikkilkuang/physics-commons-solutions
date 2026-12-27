# PC-5843 · Smooth supersymmetric AdS₅ black holes with spherical CCLP/KLR near-horizon data inherit the horizon rotation on their whole exterior, and at fixed electric peak are CCLP/KLR off a countable set of areas

**Claim type: partial result.** The proofs are AI-generated and have not been refereed. No human has read them.

This file has two parts.
- **Part I** (this part) was written for the submission. It states what is claimed and under which hypotheses, maps each claim to its proof in Part II with the status of each step, names the points for expert checking, and compares with prior work. It adds no mathematics.
- **Part II** is the run's write-up, verbatim, restricted to the critical path of Claims A and B. It keeps the run's section, theorem and equation numbers. Its header lists the only editorial changes. "SD" is the run's `supporting_derivations.md`, "SOL" its `solution.md`; line numbers refer to those files.

Revision 1 adds the run's complete write-up, unchanged, as the folder `writeup/`, and §I.9 at the end of Part I, which says where each item that Part II cites but omits is in it and which of these items carry steps of the proofs.

## I.0 What is claimed, and what is not

> **Setting** (in full in §I.1). (H1) Minimal five-dimensional gauged supergravity, or the U(1)³ STU model with Xⁱ > 0. (H2) A smooth (C^∞) supersymmetric black hole with a smooth future horizon whose cut is compact and connected, marked by its supersymmetric generator V. (H3) On the spherical cover of the cut, the near-horizon data are the regular CCLP (minimal) or KLR (STU) near-horizon solution. In STU this rests on Kayani's horizon theorem (arXiv:2608.22509, an unrefereed preprint) and on the run's own exclusion of the trivial canonical branch in SD §1. (H4) The hypotheses of the run's Theorem 25 (SD §26): a connected, globally hyperbolic domain of outer communications with a smooth timelike conformal boundary, which is the round global-AdS₅ Einstein cylinder, with source-free fields and vacuum-limit scalars.
>
> **Claim A** (the run's Theorem 82, SD §82). Let k be the angular Killing field of the AdS₂ fibration of the near-horizon solution, normalized as in (467), and T_k the closure of its flow in the intrinsic torus. k ≠ 0 by (226) and (385).
>
> - **A0 (formal invariance; (H1)–(H3)).** In the Gaussian-null chart fixed by the order-one recut (472), every transverse Taylor coefficient at the horizon of the metric, the gauge fields and the scalars is T_k-invariant. No analyticity, no Diophantine condition and no exterior hypothesis is used.
>
>   *Status: proved (AI-written, unrefereed proof; re-derived by a review agent, except the STU gauge and constraint bookkeeping, step A-v of §I.2, which it followed by reading).*
> - **A1 (collar; (H1)–(H3)).** T_k preserves all fields on a smooth outer collar {0 < r < r₀}.
>
>   *Status: detailed proof, checked only by AI. It rests on Theorem 21 (SD §22) and its new quasi-polynomial resolvent estimate (103).*
> - **A2 (whole exterior; (H1)–(H4)).** T_k acts on the whole exterior and preserves all fields. Hence the exterior has at least one rotational circle action for every admissible spin and charge datum, and a T² action when the two components of k in primitive angles, proportional to (a(P_* + 3(a−b)), b(P_* − 3(a−b))) by (226), are rationally independent. At equal spins the circle is the Hopf circle.
>
>   *Status: detailed proof, checked only by AI. It rests on A1, on Theorem 80 (SD §80) with SD §28 (continuation of Killing fields through interior null points of V, codimension-two estimate, simple connectivity), and on SD §§6–7.*
> - **A2′ (fallback that avoids Theorem 80).** If V is in addition timelike on the whole exterior, analytic continuation of Killing fields in the timelike region (SD §§6–7 and the end of SD §28) carries the collar action of A1 to the whole exterior.
>
>   *Status: detailed proof, checked only by AI. It uses A1, the analyticity of SD §6 in the timelike region, the Killing continuation of SD §7, and the simple-connectivity, completeness and period paragraphs at the end of SD §28; it does not use Theorem 80 or the null-point analysis of SD §28.*
>
> *Sources in Part II:* SD §82 (Theorem 82 and (467)–(472)); §§21–22 (Theorems 20–21, (93)–(112)); §§26, 28, 80 and 6–7; (226) in §44 and (385) in §66; §1 and SOL "Geometric input and notation" for (H3).
>
> **Claim B** (the run's "Corollary of Theorems 171 and 198", SOL §198, lines 1008–1016). Assume (H1)–(H4). Fix the squared peak electric strength e = d₊²/g² > 0 and the scalar values Xⁱ at the peak; write h = Σᵢ Xⁱ, u = Σᵢ 1/Xⁱ (h = u = 3 in minimal theory), and suppose e > 4u − h². Let T = V/√e (the run's "physical normalized area"), where V = g³|𝓗|/π² is the run's physical area, and T_h = 16/(e + h² − 4u)². Then, **on this slice of fixed e and peak scalars, for all T off a countable, possibly dense, exceptional set**, the complete list of exteriors is, up to the orientation, species and axis conventions of SOL §198:
> - exactly one regular CCLP or KLR exterior for 0 < T < T_h;
> - exactly two distinct regular CCLP or KLR exteriors for T_h < T < T_max;
> - none above a finite T_max. Here T_max = ∞ for e ≤ e_crit, with e_crit given by (1077); e_crit = 27 in minimal theory.
>
> *Example:* at e = 27 with unit scalars (h = u = 3), T_h = 1/36 and T_max = ∞: one exterior below normalized area 1/36, two above, off the exceptional set.
>
> *Status: argued (AI-written, unrefereed). It uses A0 and Theorems 21, 25 and 26 (SD §§22, 26, 27), not Theorem 80. In STU it is conditional on Kayani 2608.22509 and on SD §1. The count of model exteriors (one or two roots, T_h) is exact algebra, and the e = 27 example was re-checked exactly by a review agent (`verify/review/e27_count.py`).*
>
> *Sources in Part II:* SOL §198 (Theorem 198, (1077)–(1082) and the Corollary); SOL §193 ((1048)–(1049)) and §192; SD §§164, 168–171 (the toric angular system and its analytic Fredholm continuation) with §46 ((245)) and §45 (STU); SD §§18–19, 21–22 and 26–27; SD §§84 and 182 (homogeneous and finite-quotient cases); three subsections of SD §172 (the model exteriors).
>
> **Scope of B.** The exceptional set is countable on each one-parameter slice of fixed e and peak scalars. The argument does not show that it is discrete, so it may be dense in the slice, and its union over slices is not controlled. At T = T_h itself the run does not decide whether a further exterior exists.
>
> **One sentence of Part II is claimed only in a weaker form.** The third bullet of Theorem 82 (SD l. 6616) says that the statements need no "analytic extension across an interior zero". That holds only **given Theorem 80**. Without Theorem 80, the whole-exterior statement needs V timelike (A2′).
>
> **Not claimed** (names only; §I.6):
> - a symmetry-free classification at rational directions of k, and anything about the exceptional sets;
> - non-spherical cuts, and Theorem 84's extension of Claim A to all cuts with α ≢ 0 (it rests on SD §77, which nobody has checked);
> - the prime-denominator area arithmetic (SOL §§199–203) and the run's former headline built on it;
> - the curvature-measurement inverses (SOL §§186–191), the scalar dependence of the model count (SOL §194), the fixed-measurement dimension bounds (SOL §§195–197), the sharp area bound of Theorem 198 beyond its use in Claim B, and Theorem 172 as stated;
> - the multi-horizon remark and every other theorem of the run's 185 SD sections that is not listed above.
>
> **Open:** rational directions of k (only one rotation is obtained there, and the run exhibits smooth one-rotation collars: SD §10, the (12,1) example, and SOL §199); the exceptional data; cuts with α ≡ 0 and b₁ > 0; a classification without the generic restriction.

## I.1 Hypotheses and notation

- **(H1) Theory.** Minimal five-dimensional gauged supergravity, or the U(1)³ STU model with all Xⁱ > 0 ("physical STU"). The coupling is g; the AdS radius is 1/g.
- **(H2) Black hole.** The solution is C^∞. It has a smooth future horizon with a compact connected cut, and it is marked by its supersymmetric Killing vector V, which is null on the horizon. No analyticity is assumed anywhere.
- **(H3) Near-horizon data.** On the spherical cover of the cut, the near-horizon data are the regular CCLP (minimal) or KLR (STU) near-horizon solution.
  - In minimal theory this holds for spherical and lens-space cuts by Grover–Gutowski–Sabra (arXiv:1306.0017), whose classification rests on an earlier supersymmetry-enhancement theorem cited there.
  - In STU it holds on the branch with nonvanishing canonical rotational Killing vector by Kayani, *A second rotational Killing field on gauged D = 5 vector-multiplet horizons* (arXiv:2608.22509, unrefereed), together with the run's exclusion of the trivial canonical branch in SD §1 ((10a), SD l. 238) and Kayani's constant-moduli analysis (arXiv:1801.08833), used in SD §1.
  - SOL "Geometric input and notation" (Part II, II.1) states this input as the run uses it.
- **(H4) Global hypotheses** (Theorem 25, SD §26, l. 2187). The domain of outer communications 𝒟 is connected; 𝒟 ∪ 𝓘 is globally hyperbolic as a spacetime with timelike boundary; the conformal boundary 𝓘 is the full Einstein cylinder ℝ × S³ up to conformal equivalence; the field strengths and the vacuum-limit STU scalars extend smoothly to it, with no sources; every interior point can send and receive timelike signals to 𝓘.

Notation used in Part I:
- (467) is the Gaussian-null (GN) form of the near-horizon solution, Γ(−r²dv² + 2dv dr) + γ(dy + k r dv)², with k the angular Killing field of the AdS₂ fibration. T_k is the closure of the flow of k in the intrinsic torus of the cut.
- In Claim B, d₊ is the peak of the intrinsic electric scalar Δ on the cut, e = d₊²/g², h and u are as in §I.0, s_h is the positive root of s³ − hs − 2 = 0, and e_crit = 4u + 8s_h − 4/s_h² (1077). In minimal theory s_h = 2 and e_crit = 12 + 16 − 1 = 27.

## I.2 Claim A: proof map

| Step | Part II | Status | What was checked independently |
|---|---|---|---|
| A-i. Near-horizon input (H3) | SOL l. 30–51; SD §1 (l. 126–260) | Cited; in STU conditional on Kayani 2608.22509 and SD §1 | The review agent read §1 and the abstracts of 1306.0017 and 2608.22509. It did not re-derive §1. |
| A-ii. GN form (467) and the special conformal Killing field C = v²∂_v − 2(vr+1)∂_r + 2vk | SD l. 6618–6630 | Proved | Re-derived by hand and with sympy: L_C g₀ = 0 for the general (467) metric. |
| A-iii. Shift identity (470), L(p) − L(p−1) = M(p − 𝓛_k), hence (471), L(p) = H + M[p(p+1)/2 − (p+½)𝓛_k], with H formally self-adjoint by (469) | SD l. 6649–6676 | Proved | Re-derived (470) from C-equivariance at v = 0; checked that (469) and (470) force H* = H. Scalar sector checked symbolically. |
| A-iv. Imaginary-part argument at integer order n ≥ 1: a character with 𝓛_k U = iλU and L(n)U = 0 has (n+½)λ⟨U, MU⟩ = 0, M > 0 by (468), so λ = 0 | SD l. 6676 | Proved | Checked. Complex exponents p = n + iμ would give μ = λ; such terms are not smooth in GN coordinates and do not occur in a smooth solution. |
| A-v. Gauge and constraint bookkeeping (trace through the vv-constraint for n ≥ 2; g_vv, g_vA by the constraints; a potential gauge that preserves characters; M > 0 on the trace-free metric, gauge and scalar sector) | SD l. 6649, 6684–6686 | Proved at reading level | Followed, not redone symbolically for the full STU system; the run's coupled numerical test agrees (§I.5). |
| A-vi. Order-one recut (472): −2 div(Γ∇T) + 2k(T) = mean-zero source | SD l. 6682–6684 | Proved | Energy identity: kernel and cokernel are the constants, the range is all mean-zero functions, no angular frequency is inverted. |
| A-vii. Induction: all jets are T_k-invariant (**A0**) | SD l. 6686 | Proved | Sources at order n are built from invariant lower coefficients, so a non-invariant character solves the homogeneous linearized equation and A-iv removes it. |
| A-viii. Collar (**A1**): Theorem 21 applied to the fields and their pull-back by an element generating a dense subgroup of T_k, then closure | SD l. 6686; §22 (Theorem 21, (99)–(112)) | Detailed proof, checked only by AI | The hypotheses of Theorem 21 hold for the pull-back. For Theorem 21 itself see §I.4. |
| A-ix. Whole exterior (**A2**): Theorem 80 (Killing germs continue through interior null points of V), with §28 and §§6–7 | SD §80 (l. 6486–6567), §28 (l. 2295–2440), §6, §7 | Detailed proof, checked only by AI | The review agent read §80 and the codimension and simple-connectivity parts of §28. It did not verify them. Theorem 80 does not use (103). |
| A-x. k ≠ 0; T² iff the primitive components of k are rationally independent | (226) in §44 (SD l. 3613); (385) in §66; SD l. 6688 | Proved (algebra) | Read; consistent with (226). |

**What the whole-exterior step needs.** T_k acts on the whole exterior if (1) the collar action of A1 holds, (2) Theorem 80 continues each periodic generator through every interior null point of V, with §28's codimension-two and simple-connectivity arguments, (3) the domain of outer communications is simply connected (topological censorship under (H4), as used in §28 and §80), and (4) periods and brackets agree with the collar (SD l. 6686; completeness of the continued fields is part of Theorem 80). If V is timelike on the exterior, analytic continuation in the timelike region (SD §§6–7) replaces (2), and the end of SD §28 gives the completeness in (4) (A2′).

## I.3 Claim B: proof map

| Step | Part II | Status | What was checked independently |
|---|---|---|---|
| B-i. The cut: inhomogeneous cuts have CCLP/KLR near-horizon data on the spherical cover; homogeneous cuts give the Berger sphere when e + h² − 4u > 0 | SOL l. 30–51, l. 986; SD §1; §84; §182 | Cited / argued. Minimal: Grover–Gutowski–Sabra. STU: Kayani, SD §1 and the constant-moduli branch | SOL l. 986: the base curvature e + h² − 4u > 0 is exactly the hypothesis e > 4u − h² of the Corollary. |
| B-ii. A0 makes the jets T_k-invariant (toric jets) | SD §82 | Proved (A0) | as in §I.2 |
| B-iii. Toric angular system (245) and analytic Fredholm continuation along a complex path to a formal endpoint (911), invertible by (885); only countably many p = LS are exceptional on each slice | SD §46 (l. 3821 ff.), §164, §§168–171 (l. 12348–12607) | Argued | The review agent followed the logic: index zero at physical spins, constant along the path, so the exceptional set is the zero set of an analytic determinant. The ellipticity along the path is argued in the text; `check_fixed_electric_cubic.py` only samples margins (§I.5). |
| B-iv. Equal jets with the model give the fixed GN comparison (93)–(94) | SD §21 (Theorem 20) | Proved at reading level | Read. |
| B-v. Collar through Theorem 21 | SD §22 | Detailed proof, checked only by AI | as A1 |
| B-vi. One model patch gives the whole exterior as CCLP/KLR, including the absence of interior null points; global-AdS end, V timelike near the end, null branch excluded | SD §26 (Theorem 25), §27 (Theorem 26), §6 | Argued in detail. Does not use Theorem 80 | The review agent read §§26–27. |
| B-vii. Count of model exteriors: one root of (1078) for T < T_h and two for T_h < T < T_max; (1048)–(1049) turn the countably many p into countably many areas; finite quotients add a countable union | SOL l. 964–986, 601–608, 1013; SD §172 (the regular model exteriors, (915)–(921)) | Proved (exact algebra) | Re-checked exactly at e = 27, h = u = 3 (`verify/review/e27_count.py`): one root at T = 1/100, 1/50, 1/37, 1/36 (at T = T_h = 1/36 the second root lies at the excluded endpoint S = √σ; the Corollary does not decide this area) and two at T = 1/35, 1/20, 1, 10, 1000; T_h = 16/24² = 1/36. `check_peak_area_bound.py`: at e = 27 and scaled area 3√3 (T = 1) the two exteriors have primitive-angle directions R = −154.909 and −104.528 (SOL l. 1004); Sturm counts [[2, 1, 1], [2, 1], [2, 1]]. |

**Minimal versus STU.** In minimal theory Claim B rests on Grover–Gutowski–Sabra (published) and on the run's proofs. In STU it also needs Kayani 2608.22509 (unrefereed), the run's exclusion of the K ≡ 0 branch in SD §1, Kayani's constant-moduli analysis (1801.08833) and SD §45.

## I.4 Points for expert checking, and what survives without them

**1. The estimate (103) of Theorem 21** (SD §22, l. 1877). Every "smooth" conclusion (A1, A2, B) rests on it. It is a quasi-polynomial resolvent bound, ‖W‖ + ‖U‖ ≤ exp(C log²(2+T)) (‖s_W‖ + ‖s_U‖), for one weight τ in each interval [T, T+1], for the mixed elliptic–transport system (99)–(102) on the log-cylinder t = log r. Its proof (l. 1881–1937) counts eigenvalues per character in windows ((104)–(105b)), eliminates the transport part by Fourier reduction ((106)–(107)), reduces to a d × d holomorphic matrix with d ≤ C log T, and bounds its determinant from below by a Cartan-type argument, choosing τ off T⁻⁴-intervals. The outer convex Carleman estimate and the gluing (l. 1939–1989) are standard in structure. The weakest links, in the review agent's judgement:
   1. uniformity of the window count (104) up to the axes η = ±1, where the angular metric degenerates and the potential is singular;
   2. torus equivariance of the limiting operator in the transported-frame variables, which needs "constant component shifts" for frames that are not themselves torus-invariant (l. 1914–1923);
   3. control of the transport elimination (106) at small Re z.

   If (104) failed, d would not be O(log T) and the quasi-polynomial loss would be lost; as l. 1879 says, a generic analytic-Fredholm bound would not suffice. (103) is not a known lemma. Its frame prolongation follows Wong–Yu (arXiv:0904.0465) in a degenerate setting.

**2. Theorem 80 with SD §28** (A2 only). It continues Killing germs through the interior null points of V by a degenerate one-sided Carleman estimate (459), and uses a codimension-two estimate for the bad set and simple connectivity of the domain. It does not use (103). Nobody has checked it beyond reading.

**3. The continuation path of B-iii** (SD §170). Its ellipticity is argued in the text; the script `check_fixed_electric_cubic.py` samples it (smallest sampled relative margin 0.0095938588) and does not prove it.

**4. The STU input** (H3): Kayani 2608.22509 and the run's SD §1.

**5. Omitted material that the included arguments cite.** Part II is the critical path as the review defined it, not a full recursive closure. Some included sections cite omitted sections in steps of their arguments; the header of Part II lists the main ones (for example SD §§2 and 5 in §6, §§40 and 43 in §45, §§165–167 in §§168 and 171, §41 in §182, and (341)–(342) of §61 in §170). They are tagged in place. Revision 1 adds all of it, unchanged, in `writeup/`; §I.9 gives the place of each item and says which carry steps of the proofs. On that reading two of the examples above are not steps: §§165–167 in §§168 and 171, used only for homogeneous cuts, which Claim B excludes (as the header of Part II says), and §41 in §182.

**What survives if (103) failed.** A0 survives unchanged. A1 and A2 then hold for solutions that are real-analytic near the horizon in GN coordinates (equal jets give equal germs), and A2 still needs Theorem 80 or V timelike. That analytic version is the supersymmetric, matter-coupled AdS₅ analogue of Physics Commons #2502 (§I.7). Claim B would also drop to the analytic class.

**What survives if Theorem 80 failed.** A0, A1 and B are unaffected. A2 then holds when V is timelike on the exterior (A2′).

## I.5 Computer-assisted steps

No proof on the critical path rests on floating-point enclosures. `bash verify/run.sh` runs, unchanged, the run's 24 programs behind Claims A and B and the review agent's exact count at e = 27, and `verify/check.py` tests their exit codes and printed values (`check_output.txt`). The programs fall into three groups.
- **Exact certificates** (rigorous where used):
  - Sturm counts and resultants in `check_peak_area_bound.py` (the two-reference sign certificate [−1, 215/2304, −133/80] at e = 27 and scaled area 3√3, and the Sturm counts [[2, 1, 1], [2, 1], [2, 1]]), `check_positive_size_roots.py` (92 exact Sturm root distributions) and `check_rotation_electric_inverse.py`;
  - exact factorizations in `check_one_point_laplacian.py`, `check_toric_separation.py` (the separation that gives (245)), `check_hopf_stu.py` and the other symbolic identities;
  - `verify/review/e27_count.py`, the review agent's exact count of the real roots of (1078) at e = 27, h = u = 3.
- **Illustrative floating-point checks of identities that are proved symbolically:**
  - `check_horizon_casimir.py`: a quadrature test of (470)–(471) for the coupled metric, Maxwell and scalar action (relative shift, adjoint and imaginary-part errors below 10⁻⁹). The run itself says that "neither a spectral truncation nor a numerical gap enters (471)" (SD l. 6690);
  - `check_angular_window.py`: finite-element and Jacobi thresholds for (104), over 84 angular thresholds with max |N − I/π| = 0.493506, and the Schur inverse norm times distance³ tending to 1/8 near poles;
  - `check_null_sheet.py`, `check_synchronized_jets.py`, `check_mixed_resolvent.py` and the numerical parts of the other scripts.

  These are not proofs and need not be.
- **Sampled margins:** the "path margin" and "ellipticity margin" of `check_fixed_electric_cubic.py` (smallest 0.0095938588) are sampled floats. They support, but do not prove, the ellipticity along the continuation path of SD §170.

## I.6 Not claimed, and open

**Not claimed.** These are not part of this submission. Some of them appear in Part II as context, or are cited there with the tag "[not included]".
- Rational directions of k: a classification there, and the sharpness statements at rational direction (SD §10, the (12,1) example; SOL §199).
- The exceptional sets of Claims A and B, and the area T = T_h itself.
- Non-spherical cuts. Theorem 84 (SD §84) extends Claim A to all cuts with α ≢ 0, but it uses SD §77 for the homogeneous non-spherical models, which nobody has checked; §84 is in Part II only for the homogeneous spherical case used in Claim B.
- The prime-denominator area arithmetic and its exponents (SOL §§199–203), and the run's former headline built on it.
- The curvature-measurement inverses (SOL §§186–191), the dependence of the model count on the scalar values (SOL §194) and the fixed-measurement dimension bounds (SOL §§195–197).
- The sharp area bound of Theorem 198 as a result of its own, and Theorem 172 as stated (three of its subsections are in Part II because SD §182 and SOL §§193, 198 cite them).
- The multi-horizon remark ("one classified component"), the black-ring and positive-genus consequences of SD §§28 and 80, and every other theorem of the run that is not in §I.0.
- The run's floating-point stress tests as evidence for anything beyond §I.5.

**Reading notes on Part II.**
- Theorem 82's third bullet holds only given Theorem 80 (§I.0).
- SOL l. 32 calls Kayani 2608.22509 "the 2026 horizon result" without saying that it is an unrefereed preprint. Claims A and B in STU are conditional on it.
- SOL l. 1018 mentions "effective symmetry conclusions at rational data" ((1096)–(1106)); these belong to the omitted SOL §§199–203 and are not claimed.
- Where the run says "independent", it means a second implementation by the same agent.

**Open.** Rational directions of k; the exceptional data; cuts with α ≡ 0 and b₁ > 0 (static products, which SD §84 leaves open); a classification without the generic restriction; multi-horizon configurations.

## I.7 Prior and related work

**The posing question.** The task asks whether the symmetries and separability assumed by the toric uniqueness theorems can be deduced for the exterior, or whether there is a regular solution outside the known families. Claim A deduces one rotation, and a second at irrational k, for the whole spherical class. Claim B deduces the full CCLP/KLR identification, including both rotations, separability and strict timelikeness, at all areas of a fixed-peak slice off a countable set. Neither is a classification.

**Hollands–Ishibashi** (arXiv:0809.2659, CMP 291 (2009) 403, INSPIRE record read by the review agent). Analytic extremal black holes satisfying the Einstein equations have rotational symmetry provided the angular velocities satisfy a Diophantine condition (which holds except on a measure-zero set). A0 needs no Diophantine condition, is for smooth solutions at the level of jets, and includes Maxwell, Chern–Simons and scalar fields; A1 drops analyticity, and A2 the analytic continuation through interior null points. The run never cites HI. The problem paper arXiv:2606.27843 (Gutowski–Saelim–Wolf, opened by the run) also notes that HI's extremal rigidity needs Diophantine conditions and that extending near-horizon rigidity into the bulk is open.

**Physics Commons #2502** (PC-3475, accepted). For D ≥ 5, real-analytic, asymptotically flat, stationary vacuum black holes with a globally hyperbolic exterior and a rotating degenerate horizon, it proves a rotational Killing field without a Diophantine condition, by elliptic transport on the cut and pull-back boundedness in the all-order induction. **How A0 differs:** A0's order-one recut (472) is the same idea as #2502's elliptic cut transport; at all higher orders A0 uses instead the special conformal Killing field of the near-horizon AdS₂ ((470)–(471)) and the imaginary-part argument, not pull-back boundedness. A0 is for matter-coupled supersymmetric AdS₅ horizons, not vacuum and asymptotically flat ones. #2502 then needs analyticity to pass from jets to the exterior; A1 and A2 do not, but they rest on the new estimates of §I.4.

**Colling** (arXiv:2512.10200, CMP 408, INSPIRE record read by the review agent). Under the null energy condition every rotating extremal horizon cut admits a near-horizon Killing field, with SO(2,1) or Poincaré enhancement. That is a statement about the near-horizon data; Claim A extends a near-horizon symmetry off the horizon.

**Transverse deformations.** Li–Lucietti (arXiv:1509.03469, opened by the run) reduce the linearised Einstein equations for transverse deformations of an extreme horizon to an elliptic PDE for the extrinsic curvature of a cross-section, so that a given near-horizon geometry has a finite-dimensional moduli space of infinitesimal transverse deformations. Durkee–Reall (arXiv:1012.4805, opened and cited by the run in SD §82) used self-adjoint angular operators for decoupled gravitational perturbations of vacuum near-horizon geometries and for test fields; (469)–(471) apply the same self-adjointness to the coupled metric, Maxwell and scalar system at a non-vacuum, varying-scalar background, as SD §82 itself says. Fontanella–Gutowski (arXiv:1610.09949; INSPIRE record read by the review agent) prove the same finiteness as Li–Lucietti in Einstein–Maxwell–dilaton theory with topological terms and in D = 11 supergravity, from elliptic systems for the moduli. Kolanowski (arXiv:2111.00806; INSPIRE record read by the review agent) shows, with no symmetry assumed, that for extremal RN-(A)dS a generic charge allows only the spherically symmetric deformation, and fine-tuned charges a larger but finite-dimensional space. A0 is a nonlinear, all-order statement of this type for supersymmetric AdS₅, restricted to the non-invariant sector; the invariant sector is handled in Claim B by (245) and SD §§164–171.

**Unique continuation.** Wong–Yu (arXiv:0904.0465, opened and cited by the run) prove strong unique continuation for coupled Einstein systems by radial frame prolongation, the frame idea of (99)–(100), in a non-degenerate setting. Yin–Zhang–Zhang (arXiv:2610.09721, opened by the run but not cited in SD §22) prove Carleman estimates for scaling-critical electromagnetic Schrödinger operators on cones, the closest scalar model of the cylinder problem of Theorem 21.

**Near-horizon classification.** Grover–Gutowski–Sabra (arXiv:1306.0017) for minimal theory; Kunduri–Lucietti–Reall (arXiv:0708.3695) for the toric STU near-horizon classification; Kayani (arXiv:2608.22509, unrefereed; and 1801.08833) for STU without a torus assumption. These are the input (H3).

**Toric uniqueness.** Lucietti–Ntokos–Ovchinnikov (arXiv:2311.06124) classify separable toric timelike solutions; Ovchinnikov (arXiv:2612.21238) proves toric timelike uniqueness under a hidden-symmetry (CKY) hypothesis. Both assume a torus, V timelike and separability or hidden symmetry. Claim B assumes none of these, but is generic only on slices.

**Physics Commons on this problem: #6450** (PC-5843, accepted). Six assumption-bound results:
- Theorem 1 (the f∞ = 0 branch with global-AdS₅ asymptotics and zero Δ = 2 sources has M = J = Q = 0) is, for black holes, the same exclusion as the null-branch exclusion in the run's Theorem 25, obtained by another route. That exclusion is not claimed here as new.
- Theorems 2–3 (single-U(1) Calabi bases, a separability-type ansatz) and Theorem 6 (linearized STU modes on the full Gutowski–Reall solution) are independent of this submission.
- Theorem 4 (formal rigidity near Gutowski–Reall at fixed J₀, with an integer-power radial series, off a dense resonant set) is extended by A0 and Claim B if they are correct: A0 is all-order without fixed J₀, covers CCLP/KLR, and holds at every datum. In the review agent's reading, #6450's charged resonances are integer powers in Kähler-base coordinates, i.e. complex GN exponents r^(n+iμ), which are not smooth in GN coordinates; this matches A-iv (μ = λ), so there is no contradiction.
- Theorem 5 (a formal U(1)_R-invariant non-Gutowski–Reall family at A² = 1/6) is consistent with the Hopf circle that A2 gives at equal spins.

**Physics Commons on the toric problem PC-3465: #7104** (accepted; an earlier submission of the same contributor) **and #6431** (accepted).
- #7104 assumes a toric ℝ × U(1)² symmetry with V timelike and smooth horizons of any number. It proves that the exterior is CCLP if one horizon has near-horizon parameters (A², B²) outside an exceptional set ℰ, which has measure zero and is dense; its C^∞ step is a detailed sketch. **How B relates to ℰ:** Claim B assumes neither the torus nor V timelike, and its exceptional set lies in a different parametrization: countably many normalized areas T on each slice of fixed peak e and peak scalars, rather than a measure-zero set of near-horizon parameters. Claim A supplies, at the level of jets and (given A1) on a collar, the torus that #7104 assumes. The two exceptional sets have not been compared point by point.
- #6431 removes the analyticity assumption for SU(2) and A² = B², proves all-orders and analytic uniqueness for A² ≠ B², generic rigidity off a measure-zero set, and linearized rigidity of the full Gutowski–Reall solution, all in the toric class.

| Result | Hypotheses | Overlap with this submission |
|---|---|---|
| Hollands–Ishibashi 0809.2659 | analytic, Einstein, Diophantine | A0 removes the Diophantine condition in this setting |
| #2502 | vacuum, D ≥ 5, analytic, asymptotically flat | same order-one idea as (472); different all-order mechanism; A1/A2 non-analytic |
| #6450 Thm 1 | f∞ = 0 branch, global AdS₅ | same exclusion as in Theorem 25; not claimed as new |
| #6450 Thm 4 | fixed J₀ near Gutowski–Reall, formal | extended by A0 and B, if correct |
| #7104 | toric, V timelike | B is a non-toric analogue on slices; different exceptional set |
| #6431 | toric | none beyond the toric case |

**Searches.** Physics Commons, on 2026-12-26, with read-only `gh`: the only issue with PC-5843 in its title is #6450. The review agent's INSPIRE search for records after 2026-11-15 on this topic found only 2612.21238, which the run cites.

## I.8 How this was checked

- **The solver** (GPT-6.2 Astra) ran its own checks; its "independent" checks are second implementations by the same agent. A triage replay of the run's final suite ran 11 commands with exit status 0, and the run's suite reports that all 203 of its programs passed.
- **A separate review agent** (Claude Opus 5.5, of the same model family as the preparing agent) wrote its own code and found no error on the critical path. It:
  - re-derived A0: that C is a Killing field of (467) (sympy), the shift identity (470), the self-adjointness of H from (469), the imaginary-part argument and the order-one recut (472);
  - checked the logic of each link in the proof of (103) (the Schur-complement norms, the Cartan-type lower bound with d ≤ C log T, the choice of τ, the transport inverse, and the weight exponents of the gluing), and ran its own finite-element window count, which supports (104);
  - re-checked exactly the e = 27 count of Claim B (`verify/review/e27_count.py`) and re-ran four of the run's programs.

  It did not re-derive SD §1, did not redo the full STU gauge bookkeeping of A-v symbolically, and did not verify Theorem 80, SD §28, SD §45 or SOL §§192–193 beyond reading their structure.
- **The drafting agent** (Claude Opus 5.5) built Part II with a script from the run's files and checked with a second script that every excerpt is verbatim after undoing the listed editorial changes. It ran `verify/run.sh` from an empty copy in a pinned environment and in a fresh virtual environment, with identical outputs (`check_output.txt`).
- **Revision 1** (after the maintainer's request on the issue, #9858). A drafting agent (Claude Opus 5.5) added the run's `solution/` folder as `writeup/` and checked with sha256 that every file is byte-identical to the run's. With a script it found and resolved every omitted item that Part II cites; it read the citing sentence of each for the classification in §I.9, and it checked which of the references cited only in the added sections the run had opened. Part II is unchanged byte for byte, and the verbatim check of Part II still passes. A separate audit agent (Claude Opus 5.5) re-checked this with its own scripts: the byte identity of Part II, of `writeup/` and of the unchanged files, the extraction and resolution of the omitted items, every row of §I.9 marked "Not a step" and a sample of the others, and the citation counts. Nobody has audited the mathematics of the added sections.
- **No human has checked the proofs.**

## I.9 Revision 1: the complete write-up

*Added in revision 1, in answer to the maintainer's request on the issue (#9858): Part II cites omitted sections and equations in steps of its arguments, so the material they rely on has to be in the package. Part II itself is unchanged.*

**What was added.** The folder `writeup/` is the run's complete write-up, unchanged: its `solution/` folder, byte for byte (213 files, 4.8 MB; each file has the same sha256 as the run's; two hidden partial transcripts that interrupted runs of its `verify.py` left in the folder are not included). It holds `supporting_derivations.md` (SD, 13,622 lines), `solution.md` (SOL, 1,305 lines), the run's 203 programs `check_*.py` with their driver `verify.py`, four other scripts, the run's transcript `verification.txt` and two plots.
- The line numbers in this file ("SD lines a–b", "SD l. n", "SOL l. n") are line numbers of `writeup/supporting_derivations.md` and `writeup/solution.md`.
- The links inside SD and SOL now resolve, to each other and to the scripts, except their 141 links to `../sources/…` (100 files). Those are the run's saved arXiv searches, which are not in the package; they record novelty searches and are not proof material.
- The 24 programs in `verify/solution/` are byte-identical to their namesakes in `writeup/`. `verify/` is unchanged: `bash verify/run.sh` runs those 24 and the review's count at e = 27. The run's final suite ran all 203 of its programs with exit status 0 (§I.8); revision 1 did not rerun the other 179. The run's driver `writeup/verify.py` needs the run's `work/` folder, which is not in the package, so it stops at once there.

**Every omitted item except 12 saved searches is now in `writeup/`.** Every "[not included]" tag of Part II, in all its forms ("[§194 not included]", "[Theorems 4, 6 not included]", "[only part of §163 included]", …), and every link written `[text] [not included: target]`, refers to material that is now in `writeup/`, except the links to 12 of the run's saved literature searches (last row of the table), which are not in the package. The last sentence of the Part II header, that the rest of the write-up "is available on request", is superseded.

**Where each item is.** A script of the drafting files found the items mechanically. Part II has 213 tags and 32 unlinked links. Together they cite 152 distinct omitted items, 282 times: 40 whole sections, the rest of §163, 77 equations (a range such as (1033)–(1039) counts by its two endpoints; the equations inside it are in the same rows of the table), 8 theorems and 26 link targets. Each item resolves to a heading or an equation tag of SD or SOL, or to a file of `writeup/`. The exception is the 12 saved searches in the last row of the table, which are not in the package. Part II also names Theorem 19 (SD §20, l. 1679) twice without a tag, in the statements of Theorems 20 and 26 (SD l. 1745 and 2253). The table has one row per section of the write-up that holds cited items, 57 rows. "Cited in Part II" gives the citing excerpt and the source line of each citation: SD lines, or SOL lines for II.1 and the SOL sections. The maintainer's examples are in the rows of SD §§4, 10, 11, 17, 40, 43 and 61.

**Which items carry steps of the proofs.** The last column says whether an item carries a step of the proof of A1, A2 (with A2′) or B, and of which; "A" means Claim A as a whole.
- The revision-1 drafting agent read the sentence of each of the 282 citations. A citation counts as a step if it is inside an argument that these claims use, as §§I.2–I.3 map them, unless its sentence is only about a result that is not claimed (§I.6) or is an example, a remark, an overview or a numerical cross-check. So the reading is conservative.
- 164 citations are steps; 63 are only for results that are not claimed or for their sharpness examples; 34 are overviews, remarks, examples or numerical cross-checks; 21 are scripts or saved searches. 29 of the 57 rows carry steps.
- Three of the "main ones" that the Part II header lists are not steps on this reading. §28 cites Sections 4 and 8 only in its ring and product-horizon parts (SD l. 2299 and 2380–2428), which are not claimed; A2 uses the other parts of §28. §182 cites §41 and the rest of §163 only for the exterior at equality in Theorem 182, which is a homogeneous cut. Claim B does not need that case: a homogeneous cut has cover area T_h, so its physical area is T_h or one of the countably many quotient areas T_h/d (SOL l. 1013), and the Corollary excludes T_h and leaves the others in its countable exceptional set. SOL §192 cites SOL §191 only in its point-data corollary (SOL l. 578), which is not claimed.
- The classification is an AI agent's reading. No human has checked it.

| Omitted item that Part II cites | Cited in Part II (source lines) | In `writeup/` | Role |
|---|---|---|---|
| SD "Statements" (its opening section): Theorem 4 | §28 (l. 2299, 2380) | `supporting_derivations.md` l. 17–124 | Not a step: the ring and product-horizon consequences of §28 (not claimed) |
| SD §2 *The exterior with a transitive \(SU(2)\) action*: §2; (14), (21) | II.2 (l. 98); §1 (l. 260); §6 (l. 512, 524, 542); §7 (l. 594, 598); §18 (l. 1537, 1573) | `supporting_derivations.md` l. 262–407 | Step (A2, B). Also cited for: the statement of Theorem 2 (not claimed) in II.2; an example at the end of §1 |
| SD §3 *An exterior obstruction from the closed spinor two-form*: (22) | §18 (l. 1560); §19 (l. 1594); §28 (l. 2313) | `supporting_derivations.md` l. 409–436 | Step (A2, B) |
| SD §4 *A transverse equation for a static ring*: §4; (25) | §28 (l. 2299, 2407, 2422, 2428) | `supporting_derivations.md` l. 438–474 | Not a step: the ring and product-horizon consequences of §28 (not claimed) |
| SD §5 *Smoothness in two toric uniqueness theorems*: §5 | II.2 (l. 101); §6 (l. 512, 552); §7 (l. 624, 626) | `supporting_derivations.md` l. 476–506 | Step (A2, B). Also cited for: a sentence on the other results of §5 in II.2 |
| SD §8 *A smooth ring cannot leave the null class to infinite order*: §8; Theorem 6 | §28 (l. 2380, 2428) | `supporting_derivations.md` l. 628–713 | Not a step: the ring and product-horizon consequences of §28 (not claimed) |
| SD §9 *Minimal supergravity without assumed spacetime rotations*: §9; (33)–(34) | §19 (l. 1594, 1601); §21 (l. 1802); §26 (l. 2219); §46 (l. 3913); §82 (l. 6686); SOL §192 (l. 496, 556) | `supporting_derivations.md` l. 715–862 | Step (A, B). Also cited for: a remark that the exact deformations of §23 violate the boundary hypothesis (H4) |
| SD §10 *Smooth unequal-spin deformations with one compatible rotation*: §10; (44)–(46), (48), (50) | §19 (l. 1675); §22 (l. 1858, 1937); §26 (l. 2219); §82 (l. 6616, 6688); SOL §192 (l. 566) | `supporting_derivations.md` l. 864–984 | Step (A1, B). Also cited for: a stress test showing that the exceptional sets are nonempty; a numerical cross-check of the window count (104); the rational-direction sharpness examples (not claimed); a remark that the exact deformations of §23 violate the boundary hypothesis (H4) |
| SD §11 *STU reconstruction from the base and two scalars*: §11; (51) | §21 (l. 1804, 1806) | `supporting_derivations.md` l. 986–1050 | Step (A1, B) |
| SD §15 *A single local Calabi ansatz gives the second rotation*: (64) | §19 (l. 1601) | `supporting_derivations.md` l. 1202–1302 | Step (B) |
| SD §16 *Linearized uniqueness about the equal-spin minimal black hole*: §16; (69)–(75), (78) | §18 (l. 1529, 1547, 1549); §19 (l. 1601) | `supporting_derivations.md` l. 1304–1443 | Step (B) |
| SD §17 *Nonzero Hopf charge and the full linearized kernel*: §17; Theorem 16; (79)–(83) | §18 (l. 1529, 1539, 1543, 1545, 1551, 1564); §19 (l. 1601); §22 (l. 1997); §66 (l. 5605, 5613) | `supporting_derivations.md` l. 1445–1525 | Step (A, B). Also cited for: a remark on the exceptional size C = 6 |
| SD §20 *Generic spherical STU data and the equal-field linearized kernel*: §20; Theorem 19; (89), (92) | §18 (l. 1556, 1577); §22 (l. 1818, 1997); §44 (l. 3592, 3643, 3653); §45 (l. 3768); §46 (l. 3823, 3831); §66 (l. 5600, 5662); §168 (l. 12360) | `supporting_derivations.md` l. 1677–1741 | Step (A, B). Also cited for: a remark on Theorems 18 and 19; a consequence for Theorems 17–19; a remark on parameters outside the generic comparison |
| SD §23 *Dense exceptional parameters with exact deformations*: §23; (114)–(116), (118) | §26 (l. 2219); §44 (l. 3600, 3607, 3609, 3645); §82 (l. 6627); §172 (l. 12674); SOL §192 (l. 556, 562, 566) | `supporting_derivations.md` l. 1999–2070 | Step (A, B). Also cited for: a remark that the exact deformations of §23 violate the boundary hypothesis (H4); the rational-direction sharpness examples (not claimed) |
| SD §25 *Families through an equal-spin black hole*: (122) | §26 (l. 2197) | `supporting_derivations.md` l. 2136–2183 | Step (A2, B) |
| SD §29 *Unequal-spin Maxwell differences and one electric potential on a KLR base*: (144), (150) | §45 (l. 3697); §46 (l. 3829) | `supporting_derivations.md` l. 2442–2557 | Step (B) |
| SD §30 *A quadratic radial identity and equal horizon scalars*: (154) | §45 (l. 3684); §46 (l. 3872, 3877) | `supporting_derivations.md` l. 2559–2631 | Step (B) |
| SD §31 *The full linearized matter kernel for a marked Kähler base*: (160)–(162) | §45 (l. 3693); §46 (l. 3858, 3890) | `supporting_derivations.md` l. 2633–2693 | Step (B) |
| SD §37 *An equal-spin Kähler base fixes all three STU fields*: Theorem 36; (187), (189) | §45 (l. 3671, 3684, 3693, 3760) | `supporting_derivations.md` l. 3027–3136 | Step (B). Also cited for: a remark on Theorem 36 |
| SD §39 *Unequal spins and three distinct STU horizon scalars on a model base*: (202)–(203), (206) | §45 (l. 3677, 3697) | `supporting_derivations.md` l. 3241–3333 | Step (B) |
| SD §40 *A separable STU base with unrestricted matter and unknown radial metric*: §40; (207)–(211) | §44 (l. 3607); §45 (l. 3677, 3695, 3704, 3754, 3758, 3819); §46 (l. 3850, 3858, 3872) | `supporting_derivations.md` l. 3335–3418 | Step (A, B) |
| SD §41 *Finite horizon data at every homogeneous minimal size*: §41; (212), (214)–(215) | II.1 (l. 48); §182 (l. 13342, 13414, 13422) | `supporting_derivations.md` l. 3420–3499 | Not a step: II.1 overview: an example at e = 8; the exterior at equality in Theorem 182 (a homogeneous cut), which Claim B does not use: homogeneous covers occur only at T = T_h (SOL l. 1013) |
| SD §43 *Repeated charges at fixed unequal spins*: §43; Theorem 42; (221)–(224) | §44 (l. 3643, 3649, 3651); §45 (l. 3669, 3671, 3697, 3704, 3738, 3740, 3754, 3758, 3762, 3766, 3768, 3778, 3788, 3790) | `supporting_derivations.md` l. 3540–3588 | Step (A, B) |
| SD §47 *Restriction to a charge line and the equal-spin exchange spectrum*: §47 | §46 (l. 3823, 3915) | `supporting_derivations.md` l. 3917–3986 | Not a step: the charge-line refinement of Theorem 45 |
| SD §49 *A convergent one-rotation STU horizon collar*: §49 | §66 (l. 5596) | `supporting_derivations.md` l. 4060–4132 | Not a step: a remark that one-rotation collars exist (sharpness) |
| SD §55 *Generic uniqueness along every polynomial curve of STU horizon charges*: (296) | §171 (l. 12595) | `supporting_derivations.md` l. 4531–4641 | Step (B) |
| SD §61 *A two-end linear rigidity theorem for every toric CCLP and KLR background*: §61; (338)–(342) | §66 (l. 5605, 5621, 5662); §170 (l. 12513); SOL §192 (l. 519) | `supporting_derivations.md` l. 5087–5205 | Step (A, B) |
| SD §62 *Fixed-horizon infinitesimal rigidity at all regular spins and charges*: §62 | SOL §192 (l. 519) | `supporting_derivations.md` l. 5207–5283 | Step (B) |
| SD §70 *Local loss of the second rotation at three distinct horizon scalars*: §70; (402), (405)–(406) | §164 (l. 12160) | `supporting_derivations.md` l. 5824–5920 | Not a step: the sharpness subsection of §164 (one-rotation collars) |
| SD §76 *Compact Nil and hyperbolic circle fibrations*: Theorem 76 | §80 (l. 6490, 6565) | `supporting_derivations.md` l. 6266–6316 | Not a step: the positive-genus consequences of §80 (not claimed) |
| SD §77 *The central circle on a smooth Nil or hyperbolic horizon collar*: §77; Theorem 77; (445) | §80 (l. 6490); §84 (l. 6725, 6750); §163 (l. 12071) | `supporting_derivations.md` l. 6318–6374 | Step (B). Also cited for: the positive-genus consequences of §80 (not claimed); the non-spherical homogeneous models of Theorem 84 (not claimed) |
| SD §78 *A generic global obstruction for compact Nil and hyperbolic horizon data*: (450), (453) | §80 (l. 6490); §164 (l. 12142) | `supporting_derivations.md` l. 6376–6443 | Step (B). Also cited for: the positive-genus consequences of §80 (not claimed) |
| SD §87 *The angular symmetry at a zero-electric horizon*: §87 | II.1 (l. 32); §182 (l. 13346) | `supporting_derivations.md` l. 6836–6878 | Step (B). Also cited for: II.1 overview of the input (H3), which Claims A and B assume |
| SD §163 *Exterior uniqueness at fixed horizon scalars*: the rest of the section (Part II has only l. 12059–12066 and 12069–12087) | §164 (l. 12150, 12160); §168 (l. 12360); §171 (l. 12552); §182 (l. 13342, 13422) | `supporting_derivations.md` l. 12057–12112; the lines not in Part II: 12057–12058, 12067–12068, 12088–12112 | Step (B). Also cited for: the sharpness subsection of §164 (one-rotation collars); the homogeneous tests (l = 0, i.e. a homogeneous cut), which Claim B excludes: homogeneous covers occur only at T = T_h (SOL l. 1013); the exterior at equality in Theorem 182 (a homogeneous cut), which Claim B does not use: homogeneous covers occur only at T = T_h (SOL l. 1013) |
| SD §165 *The equal-scalar horizon maximizes the largest transverse exponent*: §165 | §168 (l. 12360); §171 (l. 12552) | `supporting_derivations.md` l. 12162–12200 | Not a step: the homogeneous tests (l = 0, i.e. a homogeneous cut), which Claim B excludes: homogeneous covers occur only at T = T_h (SOL l. 1013) |
| SD §166 *Two possible angular modes and a complete family of horizon collars*: §166 | §168 (l. 12360); §171 (l. 12552) | `supporting_derivations.md` l. 12202–12266 | Not a step: the homogeneous tests (l = 0, i.e. a homogeneous cut), which Claim B excludes: homogeneous covers occur only at T = T_h (SOL l. 1013) |
| SD §167 *Algebraic-integer horizon sizes have a unique exterior*: §167 | §168 (l. 12360); §171 (l. 12552) | `supporting_derivations.md` l. 12268–12346 | Not a step: the homogeneous tests (l = 0, i.e. a homogeneous cut), which Claim B excludes: homogeneous covers occur only at T = T_h (SOL l. 1013) |
| SD §176 *A round horizon and one spacetime curvature determine an STU exterior*: (939) | §182 (l. 13358, 13368) | `supporting_derivations.md` l. 12875–12952 | Step (B). Also cited for: the sharpness of the STU endpoint of Theorem 182 (not claimed) |
| SD §181 *A sharp lower curvature bound on every compact horizon*: §181; (969) | §182 (l. 13346, 13352, 13376, 13387) | `supporting_derivations.md` l. 13279–13316 | Step (B) |
| SOL §186 *An unmarked spacetime curvature measurement identifies a black hole in both theories*: §186 | II.1 (l. 50) | `solution.md` l. 52–127 | Not a step: II.1 overview of the sections of SOL |
| SOL §187 *A sharp spacetime curvature ambiguity at an STU horizon axis*: §187 | II.1 (l. 50) | `solution.md` l. 130–181 | Not a step: II.1 overview of the sections of SOL |
| SOL §188 *One spacetime curvature jet determines every lifted STU horizon*: §188 | II.1 (l. 50) | `solution.md` l. 184–253 | Not a step: II.1 overview of the sections of SOL |
| SOL §189 *Exactly what scalar polynomial curvature invariants determine at the horizon*: §189 | II.1 (l. 50) | `solution.md` l. 255–290 | Not a step: II.1 overview of the sections of SOL |
| SOL §190 *An algebraic inverse on every principal STU orbit and its sharpness*: §190; (1027)–(1028) | II.1 (l. 50); SOL §192 (l. 572) | `solution.md` l. 293–391 | Not a step: II.1 overview of the sections of SOL; the point-data corollary from the curvature inverses of SOL §§190–191 (not claimed) |
| SOL §191 *The full algebraic Riemann tensor distinguishes all regular KLR black holes*: §191; (1033), (1039) | II.1 (l. 50); SOL §192 (l. 578) | `solution.md` l. 394–478 | Not a step: II.1 overview of the sections of SOL; the point-data corollary from the curvature inverses of SOL §§190–191 (not claimed) |
| SOL §194 *The minimal critical rotation bounds every STU scalar triple*: §194 | II.1 (l. 50) | `solution.md` l. 698–735 | Not a step: II.1 overview of the sections of SOL |
| SOL §195 *Exterior uniqueness with both the horizon rotation and electric maximum prescribed*: §195; (1062) | II.1 (l. 50); SOL §198 (l. 995) | `solution.md` l. 738–815 | Step (B). Also cited for: II.1 overview of the sections of SOL |
| SOL §196 *A sharp local obstruction at fixed rotation, electric maximum and area*: §196 | II.1 (l. 50) | `solution.md` l. 818–860 | Not a step: II.1 overview of the sections of SOL |
| SOL §197 *Exterior uniqueness with any two of direction, electric maximum and area prescribed*: §197 | II.1 (l. 50) | `solution.md` l. 863–944 | Not a step: II.1 overview of the sections of SOL |
| SOL §199 *Which fixed-area data can lose a rotation on a smooth collar*: §199 | II.1 (l. 50) | `solution.md` l. 1037–1066 | Not a step: II.1 overview of the sections of SOL |
| SOL §200 *Electric peak and physical area force two exterior rotations at explicit rational data*: §200 | II.1 (l. 50) | `solution.md` l. 1069–1130 | Not a step: II.1 overview of the sections of SOL |
| SOL §201 *Only finitely many exceptional dyadic areas above a positive cutoff*: §201 | II.1 (l. 50) | `solution.md` l. 1133–1176 | Not a step: II.1 overview of the sections of SOL |
| SOL §202 *A sharp denominator threshold for deducing the second rotation*: §202; (1096) | II.1 (l. 50); SOL §198 (l. 1015) | `solution.md` l. 1179–1232 | Not a step: II.1 overview of the sections of SOL; the effective conclusions at rational data of SOL §§199–203 (not claimed) |
| SOL §203 *Which prime denominators force toricity and how often the test can fail*: §203; (1106) | II.1 (l. 50); SOL §198 (l. 1015) | `solution.md` l. 1235–1305 | Not a step: II.1 overview of the sections of SOL; the effective conclusions at rational data of SOL §§199–203 (not claimed) |
| The whole of `supporting_derivations.md` | II.1 (l. 50) | `writeup/supporting_derivations.md` | Not a step: II.1 overview of the sections of SOL |
| Scripts of the run: `check_curvature_area_bound.py`, `check_horizon_jets.py`, `check_prescribed_rotation.py`, `check_transverse_ellipticity.py` | §18 (l. 1539); §19 (l. 1606); §182 (l. 13366, 13410); SOL §192 (l. 544, 580) | `writeup/` (same names) | Not a step: checks cited as support |
| Saved literature searches of the run: `search_angular_masses.xml`, `search_area_curvature_bounds_dec25.xml`, `search_casimir_rotation_dec.xml`, `search_fixed_area_peak_inverse_dec25.xml`, `search_hopf_stu_dec.xml`, `search_point_horizon_dec25.xml`, `search_prescribed_rotation_dec25.xml`, `search_rotation_electric_inverse_dec25.url`, `search_rotation_electric_inverse_dec25.xml`, `search_scalar_strength_dec25.xml`, `search_sheet_continuation_dec.xml`, `search_spherical_periods_dec.xml` | §66 (l. 5670); §80 (l. 6567); §82 (l. 6690); §84 (l. 6752); §164 (l. 12160); §168 (l. 12437); §169 (l. 12466); §170 (l. 12544); §171 (l. 12607); §182 (l. 13424); SOL §192 (l. 580); SOL §193 (l. 695); SOL §198 (l. 1034) | **not in the package**: the run's `sources/` folder (links `../sources/…`) | Not a step: novelty searches |

**Status.** The added sections are the run's text, unchanged. We did not audit them the way we audited the Part II excerpts (§I.8): for this revision nobody has checked their arguments, re-derived them or rerun their programs. Only Claims A and B of §I.0 are submitted (A0, A1, A2 with A2′, and B); the other results in the write-up are not claimed (§I.6).

**Citations in the added text.** SD and SOL cite 85 distinct references, by arXiv id or URL; there are no DOIs. 25 of them occur in Part II. The other 60 occur only in the added sections: 56 arXiv papers, three articles in the Numdam archive and one Wikipedia page. All 60 were opened by the run: its copies are in its `sources/` folder, which is not in the package, and its `log.md` names 49 of them. We have not checked what the run takes from them.

---

# Part II. The proof: verbatim excerpts of the run's write-up

*This part copies, verbatim, the parts of the run's write-up on which Claims A and B of Part I (§I.0) depend, as listed by the review. Equation numbers are the run's own and are global across its two documents. "SD" is `supporting_derivations.md` (13,622 lines), "SOL" is `solution.md` (1,305 lines).*

- *II.1: SOL lines 30–51, "Geometric input and notation" (the near-horizon input (H3)).*
- *II.2: SD lines 91–101 from the opening section "Statements": Theorem 1, the timelike collar (10a) and the spatial-completion hypotheses stated after Theorem 2, which SD §1 and §6 cite.*
- *II.3: SD sections, in their original order.*
  - *Claim A: §§1, 6, 7, 21, 22, 26, 28, 44, 66, 80, 82.*
  - *Claim B adds: §§18, 19, 27, 45, 46, 84, 164, 168, 169, 170, 171, 182.*
  - *Added to resolve references (not whole sections): the statement of Theorem 163 (lines 12059–12066), whose setting Theorem 164 uses; the subsection of §163 with (882)–(883) (lines 12069–12087), which §§164 and 170 use; three subsections of §172 (lines 12617–12681) with the model data (915)–(918) and the regularity check (920)–(921), which §182 and SOL §§193 and 198 cite. Theorem 172 itself is not included.*
- *II.4: SOL §§192, 193 and 198 (Claim B, with the Corollary of Theorems 171 and 198 at lines 1008–1016).*

*Editorial changes are only these (`tools/check_verbatim.py` in the drafting files undoes them and compares every excerpt with the run's files):*

- *Omitted ranges are marked "Omitted from this document", with their line ranges.*
- *A reference to a section, theorem or equation that is not in this document is followed by the tag "[not included]". Where only part of a list or range is missing, the tag names that part, for example "[§20 not included]" or "[Theorems 4, 6 not included]". A section of which only some lines are included (§163, §172) is tagged "[only part of §163 included]".*
- *A link to a file or heading that is not in this document is unlinked. It is written as `[text] [not included: target]`, with the original target in code font.*
- *A link to one of the run's scripts points to its byte-identical copy: `(x.py)` becomes `(verify/solution/x.py)`.*
- *In the SOL excerpts, a link into SD whose target heading is included points to it here: `(supporting_derivations.md#s)` becomes `(#s)`.*
- *A line in square brackets before each excerpt gives its source file and line range.*

*The included arguments cite omitted sections in steps of their proofs. Every such reference is tagged in place, and nobody has checked the omitted material. The main ones:*
- *§6 (used by A2′ and B-vi): Section 2 (the equal-spin model germ, its horizon constants and area inequality, the anti-self-dual projection) and Section 5 (the smooth toric model germs).*
- *§19: Sections 16–17 (the conical indicial operator and the joint-kernel calculation). §21: Section 11 (anti-self-duality of the field differences). §22: Section 17 (the pure-gauge step at nonzero Hopf charge).*
- *§28: Sections 4 and 8, and Theorems 4 and 6 (the latter for the ring consequence, which is not claimed).*
- *§45 (STU part of Claim B): §§40 and 43 (the radial coefficient of a first joint departure, the min–max brackets, local finiteness and the global KLR identification), and Theorems 36 and 42.*
- *§§46 and 66: §20 (the Cartan contractions "as in §§18 and 20").*
- *§82: §9 (preservation of the Kähler structure in the timelike region) and §10 (the sharpness example at rational direction, not claimed).*
- *§164: (453) of §78 (the determinant at A = 1, which (914) in §171 also gives), and (402)–(406) and the construction of §70 (in the sharpness subsection only). §§168 and 171: the homogeneous tests of §§165–167 and the rest of §163, used only at l = 0, which Claim B excludes.*
- *§170: (341)–(342) of §61 (the principal part used for the ellipticity along the continuation path, §I.4 point 3).*
- *§182: §§41, 87 and 181, and the rest of §163. SOL l. 32 (II.1): §87 (purely magnetic cuts).*
- *SOL §192: §§10, 23, 61–62 and SOL §191.*
- *§80 cites Theorems 76 and 77 for its applications to positive-genus cuts, and §84 cites §77 for the non-spherical homogeneous models; neither is claimed.*

*Some excerpts state or mention results that are not claimed (Part I, §I.6). Among them:*
- *the third bullet of Theorem 82 (SD line 6616), which is claimed only given Theorem 80;*
- *the rational-direction sharpness statements of Theorem 82 and of SOL §192;*
- *Theorem 84's extension to all cuts with α ≢ 0 (SD §84);*
- *the black-ring and positive-genus consequences in SD §§28 and 80;*
- *Theorem 198's area bound as a result of its own, and the "effective symmetry conclusions at rational data" of SOL line 1018.*

*Where the run says "independent", it means a second implementation by the same agent. The rest of the run's write-up is not part of this submission: the other SD and SOL sections, and the run's other notes. It is available on request.*

## II.1 The input on the horizon (`solution.md`, "Geometric input and notation")


*[Omitted from this document: SOL lines 1–29 (the title and "Result and scope"; Part I states what is claimed).]*

*[SOL lines 30–51]*

## Geometric input and notation

The near-horizon classification is an input to the inverse. In minimal theory the supersymmetry conditions give the intrinsic symmetries and the local metrics. In physical STU the 2026 horizon result gives the second intrinsic rotation on the nontrivial canonical branch. The compact divergence argument and the polar regularity argument in the supporting derivations handle the branch condition and the varying-scalar zero-electric alternative. These are statements on the cut. The known spacetime uniqueness theorem with a toric separable base uses stronger hypotheses than the cut classification. [Minimal classification, §§3–4 and Appendix C](https://arxiv.org/abs/1306.0017) · [Second horizon rotation](https://arxiv.org/abs/2608.22509) · [Compact reduction and polar obstruction](#1-integrating-the-intrinsic-horizon-equations) · [Purely magnetic cuts] [not included: `supporting_derivations.md#87-the-angular-symmetry-at-a-zero-electric-horizon`] · [Separable uniqueness theorem](https://arxiv.org/abs/2311.06124)

Here is the local input used throughout the proof. On the inhomogeneous branch, after scaling the affine coordinate to make \(\sigma(0)=1\) at the event, choose \(s=0\) there and use coupling units \(g=1\). Write \(u_i=1/X^i(0)>0\), \(\prod_i u_i=1\), and set
\[
 H(s)=\prod_i(s+u_i),\qquad \sigma=H^{1/3},\qquad
 P(s)=H(s)-\frac m4(s+\tau)^2-\frac{k^2}{m},\qquad E_s=4P/\sigma .
\]
The scalar profiles are \(X^i(s)=\sigma/(s+u_i)\). The electric strength is \(d(s)=|k|/\sigma^2\). The signed electric convention takes \(k>0\). In angular coordinates \((y,z)\), with \(Y=\partial_y\),
\[
 \gamma=\frac{ds^2}{E_s}+G_{ij}\,dy^i dy^j,\qquad
 G=\begin{pmatrix} m\sigma-k^2/\sigma^2 & -k(s+\tau)/\sigma^2\\
             -k(s+\tau)/\sigma^2 &4\sigma/m-(s+\tau)^2/\sigma^2\end{pmatrix},
 \qquad h_{\rm NH}=Y^\flat/\sigma-d\log\sigma .
\]
Here \(m>0\) and \(\det G=E_s\). The smallest two of the three distinct ordered roots of \(P\) enclose the physical interval, where all scalar factors are positive. Simple endpoint roots are smooth axes in the primitive angles on the spherical cover. These constants fix the metric, scalars and Maxwell curvatures in the Gaussian-null near-horizon solution. Each admissible triple of distinct roots and scalar offsets is realized by a regular standard KLR reference. In the homogeneous case write \(h=\sum X^i, u=\sum1/X^i, Y_0=h^2-4u\). The cut Ricci eigenvalues are \(e/2,e/2+Y_0,e/2+Y_0\), where \(e=d^2\) in coupling units. The fiber curvature has magnitude \(d\) and the base curvature is \(e+Y_0\). These parameters and the scalar triple determine the metric and near-horizon fields on the complete cover, including the zero-electric products. [Intrinsic fields and root range](#1-integrating-the-intrinsic-horizon-equations) · [Homogeneous branches](#84-a-rotation-from-the-electric-horizon-field-or-the-topology-alone) · [Global realizations of the interval](#each-retained-root-gives-a-regular-global-ads-model) · [Published STU metrics](https://arxiv.org/abs/0708.3695)

For the global corollary the comparison has three distinct steps. Once the intrinsic parameters are recovered, on the spherical cover the first transverse difference from a radially scaled reference must solve the homogeneous angular equations. At \(e=8\) the equal-field size is \(C=(e+9)/(e-3)=17/5\). The finite gravitational divisor test (214)–(215) [not included] has right side 1152 and no positive-degree solutions. The traceless STU test is empty there as well. The sole monopole is a change of radial scale. Induction identifies all stationary Gaussian-null jets. The smooth comparison then gives a model collar, and the causal covering argument forces the standard positive-scale exterior and its angular periods. These are analytic arguments with their proofs in the supporting derivations. The invariant inversion and the sharp competing black holes below require only the intrinsic classification and the regular explicit solutions. [Transverse equations and finite tests] [not included: `supporting_derivations.md#41-finite-horizon-data-at-every-homogeneous-minimal-size`] · [Checking the size](verify/solution/check_homogeneous_sizes.py) · [Smooth continuation](#22-smooth-continuation-from-spherical-horizon-jets) · [Conformal hypotheses](#26-the-supersymmetric-time-flow-at-a-standard-conformal-end) · [Causal covering](#27-global-identification-without-a-compact-spatial-quotient)

The numbering continues the [supporting derivations] [not included: `supporting_derivations.md`]. Sections 186–191 [not included] give the curvature inverses. Section 192 proves the fixed-direction exterior comparison and constructs its sourced one-rotation collars. Sections 193–194 [§194 not included] give the sharp model count and its dependence on the scalar values. Sections 195–197 [not included] prove the fixed-measurement dimension bounds. Sections 198–200 [§§199–200 not included] give the sharp area inequality, the collar obstruction and the quintic symmetry tests. Sections 201–203 [not included] give the integral-area finiteness theorem, the first rational denominator allowing a local exception, and sharp counting bounds over all possible quotient degrees.


## II.2 Three statements from the opening of `supporting_derivations.md`

*[SD lines 91–101, from its opening section "Statements": Theorem 1 (proved in §1), the timelike collar (10a), and Theorem 2 with the spatial-completion hypotheses that §6 cites]*

**Theorem 1 (varying horizon scalars).** In physical \(U(1)^3\) STU gauged supergravity, let \(S\) be a smooth, compact, connected horizon cross-section in the standard gauging. Its canonical horizon field obeys \(\widetilde V\not\equiv0\) by the compact horizon identity recalled below. If the scalars vary on \(S\), its near-horizon data have the local Kunduri–Lucietti form given in (7)–(9) below, with **nonzero** near-horizon electric parameter. The topology is \(S^3\) or a lens space. Consequently every smooth \(S^1\times S^2\) horizon in physical STU has constant horizon scalars, including the zero-electric case. There is no rotational, timelikeness or separability hypothesis on the exterior in this statement. The physical scalar cone is \(X^I>0\), \(X^1X^2X^3=1\), with the standard equal positive FI gauging. [Kayani 2026](https://arxiv.org/abs/2608.22509) · [Kunduri and Lucietti 2007](https://arxiv.org/abs/0708.3695)

**Timelike collar for rational homology spheres.** In either theory every smooth compact connected horizon with \(b_1(S)=0\), including every spherical space form, has \(V\) strictly timelike throughout a one-sided exterior collar. Section 1 gives an explicit positive lower bound for the minimum of the horizon coefficient \(|f/r|\) using the first coexact one-form eigenvalue and the horizon data. Regular global-AdS black holes with round STU horizons attain its maximum estimate and the refinement (10b) for the minimum. The statement requires no action on the exterior and includes constant as well as varying horizon scalars.

**Theorem 2 (a rank-one rotational hypothesis in the exterior).** In physical STU supergravity, suppose a smooth supersymmetric horizon has a compact spacelike cross-section on which \(SU(2)\) acts transitively with three-dimensional orbits. Suppose this is an action on a spacetime collar preserving the metric, the field strengths, the scalars and the supersymmetric Killing field \(V\). All fields and spinor bilinears are smooth at the horizon in regular coordinates. The resulting outer collar has the following properties.

- \(V\) is timelike. A circle commuting with the transitive \(SU(2)\) action preserves **all** the bosonic fields on a sufficiently small collar.
- In AdS units the complete local radial data are the polynomial solution (21) [not included]. The positive-scale branch is the equal-angular-momenta Gutowski–Reall STU black hole, a subfamily of the Kunduri–Lucietti–Reall solution. The zero-scale branch is its near-horizon limit.
- For a global exterior conclusion, take a connected regular cohomogeneity-one exterior with this compatible action. More precisely, the principal joint orbits of \(V\) and \(SU(2)\) form an interval from the horizon to the global-AdS end, with spacelike three-dimensional \(SU(2)\) orbits, transitive on the spatial boundary sphere. Then \(V\) is timelike throughout the open exterior and the exterior is locally isometric to the positive-scale black hole. Its two transverse orbit radii must grow at the AdS end, which selects that branch. The collar result permits finite orbit quotients and does not require an AdS end.

With a regular spatial completion the \(SU(2)\) action need only be assumed on the horizon collar. Precisely, take a connected causal exterior with free proper complete \(V\)-flow. Its smooth four-dimensional spatial quotient has a compact completion by the horizon cross-section and the spatial conformal \(S^3\) as its only two boundary components, with their usual collars. At the standard global-AdS end use a \(V\)-invariant defining function \(z\) with \(z^2{\bf g}\) smooth and nondegenerate there, and the vacuum limits for scalars and field strengths. Then the entire exterior is globally isometric, with its bosonic field strengths, to the standard equal-spin black hole. Section 6 derives this without extending any group action as a hypothesis, and also treats unequal rotations. Smoothness is sufficient throughout. The equal-field truncation gives the corresponding minimal-theory result. Section 5 [not included] also removes enhanced-horizon analyticity from the timelike toric separable STU theorem and the minimal toric hidden-symmetry theorem in the global-AdS problem. The general black hole in the question need not have the transitive group or the orbit interval of Theorem 2.

*[Omitted from this document: SD lines 1–90 and 102–125 (the title, "Main results" and the rest of "Statements").]*


## II.3 Sections of `supporting_derivations.md`

*[SD lines 126–260: §1 (Claim A)]*

## 1. Integrating the intrinsic horizon equations

Use \(g>0\) for the gauge coupling, \(V_I=1/3\) for the FI constants, \(X_I=1/(3X^I)\) and \(\Phi=g\sum_I V_I X^I>0\). Vector and covector versions of the same horizon field are identified by the Riemannian metric \(\gamma\). Write \(K=\widetilde V\) for the canonical Killing vector and \(U\) for the second one. In this section \(K\) denotes a vector, not Kayani's nonnegative scalar invariant. Our hypotheses are those of the varying-moduli part of his theorem. In particular the physical STU potential is positive. The branch condition on \(K\) is automatic for these compact physical horizons. If \(K\equiv0\), Kayani's compact horizon spinor identities give a positive function \(D\) with \(h=d\log D\) and \(\nabla^i(D^{-2}Z_i)=-6D^{-2}\Phi\). Its integral vanishes on the left and is strictly negative on the right. This uses the published enhancement theorem in its nonnegative-potential regime and does not require \(K\) to be pointwise nonzero. [Kayani 2018, §5.4](https://arxiv.org/abs/1801.08833) · [Kayani 2026, Lemma 2.1 and §§2–3, 7](https://arxiv.org/abs/2608.22509)

Here are the precise horizon identities used as input. Let \(Z,W\) be the two unit spinor bilinears, \(P=Z+W,\ N=Z-W,\ Y=Z\times W,\ F=|P|^2,\ \sigma=\|\eta_-\|^2>0\). Let \(\alpha\) be the electric scalar, so the coefficient of \(-r^2dv^2\) in the near-horizon metric is \(\alpha^2\). Write \(h\) for the horizon one-form in Gaussian null coordinates. Then
\[
\begin{split}
d\log\sigma&=-\Phi P,\qquad
dX^I=\tfrac32g C^I P,\qquad C^I=(Q^{IJ}-\tfrac23 X^I X^J)V_J,\\
K^\flat&=\sigma(\Phi P-h),\qquad
U=\sigma\alpha Z-Z\times K,\\
m&=\sigma(|K|^2/\sigma^2+\alpha^2)>0,\qquad k=\sigma^2\alpha .
\end{split} \tag{1}
\]
Both \(m\) and \(k\) are constants. The commuting fields \(K,U\) extend smoothly and generate a two-dimensional torus up to closure. The same global extension applies when \(k=0\). [Kayani, Prop. 4.1, Thm. 7.7, Lemma 7.9](https://arxiv.org/abs/2608.22509)

On \(0<F<4\), \(N,Y\) are orthogonal, with squared lengths \(4-F,F(4-F)/4\). Put \(A=h\cdot N/(4-F)\), \(B=2\alpha/(4-F)\). In this frame
\[
\begin{split}
K&=-\sigma(AN+BY),& U&=\sigma(BN-AY),\\
dA&=[A(A-\Phi)-B^2]P,& dF&=2(A-\tfrac32\Phi)(4-F)P,\\
d\alpha&=2\Phi\alpha P,& (4-F)(A^2+B^2)&=m/\sigma .
\end{split} \tag{2}
\]
The last equality follows by taking the norm of \(K\) and adding the \(\sigma^2\alpha^2\) term from (1). These are local input equations. No smooth extension of \(A\) or \(B\) through \(F=4\) will be used. [Kayani, Lemma 6.11, Thms. 7.5 and 7.7](https://arxiv.org/abs/2608.22509)

**A global transverse coordinate.** In STU, \(Q_{IJ}=\delta_{IJ}/[2(X^I)^2]\) with no sum in the denominator. Lowering the scalar derivative in (1) gives \(dX_I=(\Phi X_I-gV_I)P\). Consequently \(d(3\sigma X_I)=-g\sigma P\) for each \(I\). Take \(x\) to be their arithmetic mean. There are real constants \(b_I\), of sum zero, such that
\[
 3\sigma X_I=x+b_I>0,\quad dx=-g\sigma P,\quad
 H(x):=\prod_I(x+b_I)=\sigma^3,\quad X^I=\frac{\sigma}{x+b_I}. \tag{3}
\]
Thus \(x\) is a single globally defined, nonconstant smooth function, and \(H'(x)>0\) throughout its range.

**An affine first integral.** Set \(L=A+iB\). Equations (2) give \(dB=(2A-\Phi)BP\) and \(dL=L(L-\Phi)P\), including \(B=0\). In the frame region \(L\ne0\). Two consequences are
\[
 d(\sigma/L)=-\sigma P=dx/g,\qquad
 \frac{\sigma}{L}=\frac{\sigma^2}{m}\big(h\cdot N-2i\alpha\big). \tag{4}
\]
The rightmost scalar in (4) is smooth on *all* of \(S\). To justify extending its differential identity, the frame region is dense on the varying branch. Indeed \(F=4\) has empty interior by Kayani's Lemma 7.6′. On the interior of \(F=0\), one has \(h=3\Phi Z,\ W=-Z\), with \(\Phi,\sigma,\alpha\) constant on each component. There \(K=-3\sigma\Phi Z\) and \(U=\sigma\alpha Z\). A constant nontrivial linear combination would vanish on an open set and hence vanish globally by uniqueness of Killing transport, contradicting independence somewhere. The two closed degeneracy sets thus have dense joint complement. Continuity and connectedness now give one real constant \(x_0\) on \(S\), even when \(F=4\) separates frame patches. [Kayani, Prop. 7.4, Lemmas 7.6 and 7.6′](https://arxiv.org/abs/2608.22509)
\[
 \frac{\sigma^2}{m}(h\cdot N-2i\alpha)
       =\frac{x-x_0}{g}-\frac{2ik}{m}. \tag{5}
\]
Taking squared norms in (4) and using (3) gives, globally,
\[
 \Pi(x)=H(x)-\frac{m}{4g^2}(x-x_0)^2-\frac{k^2}{m},\qquad
 F=\frac{4\Pi}{H},\qquad E:=|\nabla x|^2=\frac{4g^2\Pi}{\sigma}. \tag{6}
\]
This supplies the cubic directly from the intrinsic system, including at the zero-electric degeneracy. The cubic itself occurred in the classification with torus symmetry imposed. [Kunduri and Lucietti, §4](https://arxiv.org/abs/0708.3695)

An independent differential check of the real part uses Cartan's identity. Equation (2) gives \(K\cdot Z=-\sigma(4-F)A/2\) and
\[
 (m\sigma/2)N=(K\cdot Z)K+\sigma\alpha U.
\]
The identity \(dZ=h\wedge Z-\alpha\star_3 Z\), invariance of \(Z\) under \(K\), \(h=-d\log\sigma-K^\flat/\sigma\), and \(h(K)=-m+\sigma\alpha^2\) then yield
\[
 d(\sigma K\cdot Z)=m\sigma Z-(K\cdot Z)K^\flat-\sigma\alpha U^\flat
                    =(m\sigma/2)P .
\]
This reproduces \(d[-2g\sigma(K\cdot Z)/m]=dx\). Invariance follows, for example, from \(2\Phi Z=h-\star_3(X_I\widetilde F^I)\) and invariance of the bosonic data. [Kayani, §§2–3](https://arxiv.org/abs/2608.22509)

**Local fields.** On principal orbits choose coordinates \(\partial_y=-K,\ \partial_z=-2gU/m\), and propagate \(y,z\) orthogonally to the orbits. Both rotations preserve \(x\) and its gradient. Put \(t=x-x_0\). From (2), (5), the Gram matrix of \((\partial_y,\partial_z)\), denoted by \(G\), is
\[
 G=\begin{pmatrix}
 m\sigma-k^2/\sigma^2&-kt/\sigma^2\\
 -kt/\sigma^2&4g^2\sigma/m-t^2/\sigma^2
 \end{pmatrix},\qquad
 \det G=E,\qquad
 \gamma=\frac{dx^2}{E}+G_{ab}dy^a dy^b,\quad (y^1,y^2)=(y,z). \tag{7}
\]
For example, \(|K|^2=m\sigma-k^2/\sigma^2\), \(K\cdot U=\sigma\alpha(K\cdot Z)\), and \(|U|^2=m\sigma-(K\cdot Z)^2\) follow directly from (1). Inverting the first line of (2) gives \(N=(t\partial_y-k\partial_z)/(g\sigma^2)\). It follows that
\[
 h=\sigma^{-1}(\partial_y)^\flat-d\log\sigma,\quad
 \alpha=k/\sigma^2,\quad
 Z^\sharp=-\frac{E}{2g\sigma}\partial_x+
                  \frac{t\partial_y-k\partial_z}{2g\sigma^2}. \tag{8}
\]
Use Kayani's flux convention \(F^I_{vr}=+\alpha X^I\). The spatial flux is
\(\widetilde F^I=\star_3(dX^I+X^Ih-2g(X^I)^2 Z)\). With orientation \(dx\wedge dy\wedge dz\), the dual vector has components \((0,(b_I+x_0)/(x+b_I)^2,k/(x+b_I)^2)\). The orientation follows from \(P\times N=-2Y\), or by using (2) on the frame region. The metric determinant in these coordinates is one. The spatial flux and the full near-horizon fields in Gaussian null coordinates are therefore
\[
 \begin{split}
 \widetilde F^I&=-d\!\left(\frac{k\,dy+t\,dz}{x+b_I}\right),\\
 ds^2_{\rm NH}&=2dv\big(dr+r h-\tfrac12 r^2\alpha^2 dv\big)+\gamma,\qquad
 {\bf F}^I=-d(r\alpha X^I\,dv)+\widetilde F^I .
 \end{split} \tag{9}
\]
The \(r\,dv\) dependence in the flux also follows from the Bianchi identity. For comparison with Kunduri–Lucietti use \(\Gamma=\sigma,\ C^2=m,\ \Delta_0=k,\ \alpha_0=x_0,\ K_I=b_I/3,\ \xi=1\), up to orientation and electric sign convention. Their gauge potential has \(F_{rv}=+\Delta X^I\). Equations (7)–(9) specify local data on regular orbits. The global angular period lattice is additional information. [Kunduri and Lucietti, §§4.2–4.3](https://arxiv.org/abs/0708.3695) · [Kayani, §2](https://arxiv.org/abs/2608.22509)

**Compactness and the zero-electric obstruction.** Let the range of \(x\) be \([x_1,x_2]\), where \(x_1<x_2\). Equation (6) forces \(\Pi=0\) at both ends and \(\Pi\ge0\) throughout. A multiple zero \(a\) anywhere in the range would give \(|\nabla (x-a)|\le C|x-a|\) near its level. Grönwall's inequality along short paths starting on that level would make it open as well as closed. This contradicts the variation of \(x\). In particular no critical level lies in the interior, since an interior zero of the nonnegative polynomial would be multiple. The monic cubic has three simple real roots \(x_1<x_2<x_3\), by its sign between the first two.

When \(k=0\), \(|U|^2=m\Pi/\sigma^2\), \(|K|^2=m\sigma>0\). The *same* nontrivial Killing field \(U\) vanishes on both end levels. Its infinitesimal rotation speed at a zero on the \(i\)-th level satisfies
\[
 \omega_i^2=\lim_{x\to x_i} E\left(\frac{d|U|}{dx}\right)^2
             =\frac{g^2m\,\Pi'(x_i)^2}{H(x_i)} . \tag{10}
\]
For justification, at a zero the derivative of a nontrivial Killing field on an oriented Riemannian three-manifold is a nonzero skew map of rank two. Along a unit normal geodesic its norm is \(\omega_i s+O(s^2)\), with \(|\nabla |U||\to\omega_i\). The minimal positive period of the **global** flow is \(2\pi/\omega_i\). At that time the isometry fixes the point with identity derivative and hence is the identity on the connected manifold. Conversely an identity flow map has identity derivative there. This proves equality of the two speeds, including for a possible finite quotient or a nonprimitive choice of generator. But equality in (10) requires
\[
 \frac{H(x_2)}{H(x_1)}
 =\left(\frac{x_3-x_2}{x_3-x_1}\right)^2 .
\]
The left side exceeds one by strict monotonicity of the product in (3). The right side lies strictly between zero and one. This excludes the whole compact smooth varying-moduli \(k=0\) branch. It recovers the conical balance condition of the toric analysis with no assumption on extension of the horizon torus. [Kunduri and Lucietti, §4.3.1](https://arxiv.org/abs/0708.3695)

For \(k\ne0\), the endpoint Gram matrices are rank one. Indeed at \(\Pi=0\), \(\sigma^2G\) is the square of \(mt\,dy/(2g)-2gk\,dz/m\). Its two endpoint kernels are distinct since \(x_1\ne x_2\). Equivalently, one may apply Kayani's interval and topology theorems directly at this step. Geometrically the effective torus orbits over the interval interior are principal, and each end caps the interval family by a solid torus. Two distinct primitive collapsing slopes give a finite fundamental group and the genus-one gluing gives \(S^3\) or a lens space. This proves Theorem 1. Constant-moduli horizons have \(x\) constant in the nonminimal \(P=0\) case. The endpoint argument requires a nonconstant \(x\). [Kayani, Prop. 7.10 and Thms. 7.12–7.14](https://arxiv.org/abs/2608.22509)

### An intrinsic lower bound for a timelike collar

This argument uses the horizon equations in the conventions of (1), and includes the minimal truncation. Let \(d\mu\) and \(\|\cdot\|_2\) denote the volume measure and unnormalized \(L^2\) norm of \(\gamma\). Suppose \(H^1(S;\mathbb R)=0\). Write the orthogonal Hodge decomposition \(h=d\psi+q\), with \(q\) coexact, and set \(a=e^{-2\psi}\). The expression below is independent of the additive constant in \(\psi\). Write \(\lambda_c>0\) for the first eigenvalue of \(\delta d\) on coexact one-forms. Then
\[
 M:=\max_S|\alpha|\ \ge
 B_S:=\frac{3\sqrt{\lambda_c}\int_S a\Phi\,d\mu}
                  {\|a\|_2\,\|h-6\Phi Z\|_2}>0,
 \qquad
 \min_S|\alpha|\ \ge\ e^{-4(\max_S\Phi)\,\mathrm{diam}(S)} B_S . \tag{10a}
\]
Replacing the last denominator norm by \(\|\,|h|+6\Phi\,\|_2\) gives a version computable from the metric, \(h\) and scalars alone.

Indeed the two local identities are \({\rm div}\,Z=2h\cdot Z-6\Phi\) and \(\star dh=d\alpha+\alpha(h-6\Phi Z)\). The first gives \(3\int_S a\Phi=\int_S a\,q\cdot Z\), by integrating \({\rm div}(aZ)\). The right hand side is bounded by \(\|a\|_2\|q\|_2\). The Rayleigh quotient gives \(\sqrt{\lambda_c}\|q\|_2\le\|dh\|_2\). Finally \(\star dh\) is co-closed, hence orthogonal to \(d\alpha\). Taking its inner product with the second identity proves \(\|dh\|_2\le M\|h-6\Phi Z\|_2\). Neither side can vanish because \(\int_S a\Phi>0\). Combining the three inequalities proves the first bound. In particular, an identically zero electric parameter on a general compact horizon requires a nonzero class \([h]\). In that case \(dh=0\), and a globally exact \(h\) would give the same strictly positive integral with \(q=0\). [Kayani, equations for \(\nabla_iZ_j\) and \(\star dh\)](https://arxiv.org/abs/2608.22509)

On the nonminimal branch \(|d\alpha|\le4\Phi|\alpha|\) follows from \(d\alpha=2\Phi\alpha P\) and \(|P|\le2\), including the constant-moduli case. In the minimal theory this estimate follows directly on each nonzero patch from Grover, Gutowski and Sabra's equation for \(d\Delta\), with \(\Phi=1/\ell\) and \(|\Delta|=|\alpha|\). In their notation the squared norm of \(\Delta\star(Z\wedge N)-|N|^2 Z+(N\cdot Z)N\) is \((\Delta^2+|N|^2)(|N|^2-(N\cdot Z)^2)\), giving \(|d\Delta|\le4|\Delta|/\ell\). Integrating the logarithmic bound along unit-speed shortest paths from a maximum rules out a first zero, and yields the second inequality of (10a). Since \(f=r\Delta(r,y)\) with \(|\Delta(0,y)|=|\alpha(y)|\), compactness and smoothness give a common positive-width timelike collar. [Kayani, Corollary 6.13](https://arxiv.org/abs/2608.22509) · [Grover, Gutowski and Sabra, §3.1](https://arxiv.org/abs/1306.0017)

In nonminimal STU the first integral \(k=\sigma^2\alpha\) yields the stronger minimum estimate
\[
 \min_S|\alpha|\ \ge\
 \frac{3\sqrt{\lambda_c}\int_S a\Phi\,d\mu}
 {\|a\|_2\,\|(\sigma_{\max}/\sigma)^2(h-6\Phi Z)\|_2}.
 \tag{10b}
\]
Indeed the last Hodge step gives \(\|dh\|_2\le\|\alpha(h-6\Phi Z)\|_2\) before using any pointwise bound. Substitute \(|\alpha|=(\min|\alpha|)(\sigma_{\max}/\sigma)^2\). Since \(|d\log\sigma|\le2\max\Phi\), (10b) implies the minimum estimate in (10a).

For sharpness of the first inequality take constant horizon scalars in the ratio \(1:1:4\), divided by \(4^{1/3}\), in the spherical homogeneous solution of Kunduri and Lucietti. The combination \(T^2-4\sum_{I<J}X^I X^J\) vanishes. The cross-section is round of radius \(R=2/|\alpha|\), and in the conventions here \(h=3\Phi Z\), with \(Z\) unit Killing. Thus \(a\) is constant, \(\star dZ=-\alpha Z\), and \(B_S=\sqrt{\lambda_c}=|\alpha|\). To see that this is the first eigenvalue, use the integrated Weitzenböck identity on a round three-sphere for co-closed \(q\),
\[
 \|dq\|_2^2=\|\nabla q\|_2^2+2R^{-2}\|q\|_2^2
       \ge\tfrac12\|dq\|_2^2+2R^{-2}\|q\|_2^2.
\]
A Killing one-form attains equality, giving \(\lambda_c=4/R^2\). Also \(\sigma\) is constant, so (10b) is attained for the minimum. To realize these data on full global-AdS black holes, take the equal-spin STU solution with \((\mu_1,\mu_2,\mu_3)=(4q,4q,q)\), \(q>0\). The horizon scalar ratios are the reciprocals of the \(\mu_I\) ratios. The original regularity condition \(4\prod\mu_I(\sum\mu_I+\ell^2)-(\sum_{I<J}\mu_I\mu_J)^2>0\) has left side \(64q^3\ell^2\). Equivalently (21) [not included] has \(h_1=h_2=q,\ h_3=q/4\) in AdS units, with equal coefficients of all three angular squares at the horizon. [Kunduri and Lucietti, §2, homogeneous spherical solution](https://arxiv.org/abs/0708.3695) · [Kayani, Prop. 7.4](https://arxiv.org/abs/2608.22509) · [Gutowski and Reall, §3.3, black-hole regularity](https://arxiv.org/abs/hep-th/0401129)

*[Omitted from this document: SD lines 261–507 (SD §§2–5).]*

*[SD lines 508–578: §6 (Claim A)]*

## 6. Propagation from a single timelike patch

Assume the spatial completion and AdS hypotheses in Theorem 2. Free and proper here refer to the \(\mathbb R\) action generated by \(V\) on the open exterior. The spatial quotient \(B\) is a smooth manifold even at possible exterior null points. Its compact completion \(\overline B\) is a hypothesis about the ends, not a compactification of a timelike Kähler metric.

**Propagation theorem.** Suppose the connected horizon has a strictly timelike outer collar. Equation (10a) supplies this whenever \(b_1(S)=0\). In the timelike component adjoining the collar suppose there is one open patch locally isometric, with \(V\), scalars and field strengths, to a patch of (14) [not included], (21) [not included] on its positive-scalar branch, with the horizon constants and area inequality of Section 2 [not included]. The initial scale \(b\) is real. Then \(b>0\) and the entire exterior is the equal-spin black hole. The same conclusion, with the appropriate rotating black hole, holds for a local patch of the models of Section 5 [not included] with regular locally spherical horizon parameters. The patch can cover an arbitrarily small range of angles and need not meet the horizon. A finite horizon identification is initially allowed.

### Analyticity inside the open timelike region

Let \(B_t\) be the connected timelike component adjoining the given collar, projected into \(B\). Use the convention \(f=|V|=\sqrt{-{\bf g}(V,V)}>0\) on this component. The Riemannian base metric \(h_B\), \(f\), \(X^I\), the curvature of the time connection \(\theta=-V^\flat/f^2\), and the basic two-forms \({\cal B}^I={\bf F}^I-d(fX^I\theta)\) are real analytic in suitable local coordinates. Here \(\theta(V)=1\) and \(d\theta=d\omega\). We give the elliptic argument for this matter system. Tod states the interior analytic regularity theorem for nonlinear analytic elliptic systems used in his four-dimensional Einstein–Maxwell proof. The principal symbol check below applies it in four spatial variables to the five-dimensional STU equations. [Tod, §1, Morrey's theorem](https://arxiv.org/abs/0704.2508) · [Kunduri and Lucietti, §3.1, STU action and field equations](https://arxiv.org/abs/0708.3695)

In flow coordinates \((t,y^a)\), the wave operator restricted to stationary functions has positive-definite principal matrix \({\bf g}^{ab}\), since covectors annihilating timelike \(V\) are spacelike. Choose stationary harmonic spatial coordinates by the local elliptic harmonic-coordinate construction. For example, on a sufficiently small coordinate ball solve the Dirichlet problems with linear boundary values. Upon rescaling, their gradients converge to those linear coordinate gradients. Correct \(t\) by a stationary solution of a scalar elliptic equation so that \(t\) also is harmonic and \(Vt=1\). All physical fields inherit \(V\). Stationary Maxwell potentials exist locally by the Bianchi identity and \(i_V{\bf F}^I=-d(fX^I)\). Put each in Lorenz gauge by solving the same elliptic scalar operator for a stationary gauge function.

In these coordinates the principal part of the trace-reversed Einstein equations is \(-\tfrac12{\bf g}^{ab}\partial_a\partial_b {\bf g}_{\mu\nu}\). Its source uses at most first derivatives of potentials and scalars. Lower the free Maxwell index. The second derivative with interchanged indices disappears from its principal part by differentiating the Lorenz condition \({\bf g}^{\mu\nu}\partial_\mu A^I_\nu=0\) in harmonic coordinates. After inverting \(Q_{IJ}\), the principal part for each potential component is \({\bf g}^{ab}\partial_a\partial_b A^I_\nu\). Derivatives of \(Q_{IJ}\) and the Chern–Simons term are lower order. Use \(\log X^1,\log X^2\) as independent scalar coordinates and \(X^3=(X^1X^2)^{-1}\). Inverting their positive kinetic matrix gives the same scalar principal operator in each row. All coefficients and lower-order terms are analytic functions of the unknowns and their first derivatives on the physical cone. This is an analytic elliptic system locally uniformly elliptic on the open timelike patch. Interior analytic regularity gives the assertion, including the displayed base tensors by their algebraic and differential definitions. Harmonic quotient coordinate changes are analytic by the same interior linear regularity. None of this argument asserts analyticity through a null point or at the horizon.

### Continuing the isometry

Use \(\widetilde B=(0,x_*)\times S^3\) for the model base with the polynomial fields (21) [not included], where \(x_*=\infty\) for \(b\ge0\), and \(x_*=\min_i h_i/(-b)\) for \(b<0\). This is the full interval with \(u_i=h_i+bx>0\). The metric (14) [not included] is positive there, because \(v=1+4(h_j+h_k+u_i)>0\), and all its tensors are analytic. The spacetime isometry on the patch gives a germ \(E\) of a spatial isometry matching \(f,X^I,d\theta,{\cal B}^I\) as well as \(h_B\).

First continue \(E\) along an arbitrary finite piecewise smooth path on the model. If a continuation stopped before or at the endpoint, its physical image up to that time would have finite length in \(h_B\). The model values of \(f\) along the compact path are bounded above and below by positive constants. While the local isometry exists the same bounds hold on the image. This prevents escape through a null point or through the horizon boundary, where the continuous spacetime norm of \(V\) vanishes. It also prevents escape to conformal infinity at finite base length. In fact on a stationary end collar
\[
 |d\log z|_{h_B}^2=f^{-1}{\bf g}^{-1}(d\log z,d\log z)
                  = f^{-1}(z^2{\bf g})^{-1}(dz,dz).
 \tag{27}
\]
The expression on the right is bounded there wherever \(f\) has a positive lower bound. Equivalently one can truncate \(\log z\) smoothly to a constant away from that collar and apply the length estimate to the truncated function. Compactness of \(\overline B\) now puts the image in a compact subset of \(B_t\). Any interior limit with \(f>0\) lies in the same open component.

For detail on analytic continuation, choose normal balls at corresponding points of the path and its image. In these balls the germ extends as the exponential map at the image point composed with its isometric derivative and the inverse exponential at the source point. This analytic map pulls back the metric and all the analytic tensors correctly on the whole connected ball, by equality on a neighbourhood of its center. The positive normal radii can be chosen uniformly on compact interior subsets of the two Riemannian manifolds. This extends the germ past any purported first stopping time. Uniqueness of the continuation gives homotopy invariance with fixed endpoints by subdividing a path homotopy into small normal neighbourhoods, the usual monodromy argument for germs. Since \(\widetilde B\) is simply connected this gives a single local isometry \(E:\widetilde B\to B_t\).

Conversely, lift a finite piecewise smooth path from an image point in \(B_t\) by local inverses. Its length is finite, and along it \(f\) stays in a compact subinterval of \((0,\infty)\). On the model \(f=x/(\prod u_i)^{1/3}\) is strictly increasing since \(D\log f=\tfrac13\sum h_i/u_i>0\). Hence the lift cannot approach \(x=0\). If \(b<0\), \(f\) diverges at \(x_*\), which excludes that endpoint. For \(b\ge0\) the radial distance to infinity is infinite,
\[
 \int^{\infty}\frac{dx}{\sqrt{x(v_0+4bx)}}=\infty .
\]
Together with compactness of \(S^3\), these estimates keep the lift in a compact interior set. The local inverse thus continues to the endpoint. This proves surjectivity and the covering property. For the latter, lift all radial segments of a small convex normal ball from each preimage of its center. The resulting inverse sheets are disjoint by uniqueness of lifting, and cover the preimage of the ball by lifting its reversed radial segments.

For every sufficiently small \(c>0\), the model sublevel \(0<f<c\) is connected and its level \(f=c\) is compact. For (21) [not included] these facts follow from strict radial monotonicity. By surjectivity the physical sublevel in \(B_t\) is connected as well. Take any small *physical* collar slice \(\lambda=\delta\), on which \(f\) has a positive minimum. For \(c\) below this minimum, the physical sublevel meets \(0<\lambda<\delta\) because \(f\) vanishes at the horizon. It cannot leave this collar across \(\lambda=\delta\), so it lies wholly within it. As \(\delta\) can be arbitrarily small, a sequence in \(B_t\) with \(f\to0\) cannot approach an interior point of \(B\). At any interior boundary point of \(B_t\), continuity would instead give \(f=0\). Thus \(B_t=B\) by connectedness. This uses strict timelikeness in some horizon collar of the physical solution, regardless of the fields or the isometries on that collar.

The fiber over a point with \(f=c\) for sufficiently small \(c>0\) is a closed discrete subset of the compact model level, hence finite. A finite covering of degree \(d\) is proper. The simply connected spatial AdS end \(S^3\times(0,\epsilon)\) lifts to \(d\) disjoint ends of the model, and the horizon end lifts to at least one more. Indeed, remove successively larger compact cores of \(B\). Their preimages are compact and cofinal among compact subsets of the model. Each lifted boundary collar is a product of its connected finite covering of a compact section with an open interval. Since the model has exactly two ends, \(d=1\). The sublevel argument identifies its lower end with the horizon. Its upper end corresponds to the AdS end.

It remains to select the scale. For \(b<0\) and unequal \(h_i\), some \(u_i\) vanish at \(x_*\) while another stays positive, forcing at least one \(X^i\to0\) at the AdS end. If all \(h_i=h\), \(w(x_*)=-h^2\) and hence the spatial coefficient \((v\prod u_i-w^2)/(\prod u_i)^{2/3}\) of \(\sigma_3^2\) is negative sufficiently near this end. The closed axial circle in the spacetime model is then timelike. These conclusions contradict, respectively, the vacuum boundary scalars and causality. For \(b=0\), unequal \(h_i\) give constant scalars different from the AdS vacuum. For \(b=0,\ h_i=h\), the gauge potential is \(A^i=(x/h)d\tau-h\sigma_3\). Then \(F^i\wedge F^i=2\,dx\wedge d\tau\wedge\sigma_1\wedge\sigma_2\) has nonzero constant squared norm. Indeed the volume density in this coframe is \(x/f=h\), and the squared length of the remaining axial vector is \(h(1+3h)>0\). This contradicts the vacuum Maxwell limit. Hence \(b>0\).

To make the spacetime identification used here explicit, the free proper time flow gives a principal \(\mathbb R\) bundle. A global time coordinate with \(V\tau=1\) is obtained by patching local ones by a partition of unity on the quotient. Over the simply connected model base, equality of \(d\theta\) makes the difference of the time potentials exact, removable by a global time shift. Equality of \({\cal B}^I,f,X^I\) then gives equality of \({\bf F}^I=d(fX^I\theta)+{\cal B}^I\). Thus the degree-one spatial isometry lifts to the claimed isometry of the exterior fields. The same lift to the model prior to choosing the scale justifies the causal-circle test.

### Toric collars and unequal rotations

The toric hypotheses in Section 5 [not included] can be applied on a whole small collar of a locally spherical horizon, lifting its angular sections to \(S^3\). The moment maps there are single-valued. The local classification uses the compact horizon and both axes and does not use a conformal end. Before normalization of the radial scale it gives \(F(\rho)=\rho^2(1+s\rho)\) and the displayed fields of the cited STU paper for a real constant \(s\). Smoothness suffices by Section 5 [not included]. In the minimal CKY case the December paper first gives the Calabi form, and the same reconstruction applies in the equal-field truncation. To see the angular range on a small collar, observe that \(\rho/\lambda\) is smooth and uniformly positive at zero, its small positive levels are compact, and \(\eta\) runs from \(-1\) to \(1\) along their torus orbit intervals with nonzero derivative on principal orbits. On the angular cover the two primitive collapsing circles generate the period lattice, since their determinant gives the order of the fundamental group. Thus the regular torus patches fill in both axes with the spherical periods. A local time gauge in this description gives a global one on the simply connected lifted collar because a closed difference of potentials is exact. [Lucietti et al., §§2.3, 4, near-horizon matching and recovered fields](https://arxiv.org/abs/2311.06124) · [Ovchinnikov, local toric CKY theorem](https://arxiv.org/abs/2612.21238)

For \(\mathcal A^2=\mathcal B^2\) the models are the equal-spin ones already treated. Otherwise use \((\rho,\eta)\) with \(-1\le\eta\le1\). In the standard FI normalization \(\ell\zeta_I=1\), \(\sum_I\mathcal K_I=0\), the model lapse is a positive constant times
\[
 f\ \propto\ \rho\left[\prod_I(C_I(\eta)+3s\rho)\right]^{-1/3},
 \qquad C_I(\eta)=\Delta_2(\eta)+\mathcal K_I>0 .
\]
The base radial term is \(d\rho^2/[\rho(1+s\rho)]\). For \(s\ge0\) the base is \((0,\infty)\times S^3\), \(f\to0\) uniformly as \(\rho\to0\), \(\inf_{\rho\ge\epsilon}f>0\), and the radial distance to infinity diverges.

If \(s<0\), take the model on \(0<\rho<\rho_*(\eta)=\min_I C_I(\eta)/(3|s|)\). This domain is diffeomorphic to \((0,1)\times S^3\) by scaling with \(\rho_*(\eta)\), a smooth positive function since the \(C_I\) differ by constants. It terminates before the base radial coefficient is singular. Indeed \(\min_I C_I\le\Delta_2\), and the affine function \(\Delta_2=1-(1+3\eta)\mathcal A^2/2-(1-3\eta)\mathcal B^2/2\) has maximum less than \(2\) since \(0<\mathcal A^2,\mathcal B^2<1\). Thus \(1+s\rho_*>1/3\). At the upper end \(f\to\infty\) uniformly, since at least one denominator factor tends to zero, the others are bounded and \(\rho_*\) is bounded below. The remaining metric and fields are analytic on the open model including its smooth axes. For example the angular metric is \( (F/\rho)(d\psi+\eta d\varphi)^2+\rho(d\eta^2/G+Gd\varphi^2)\) with \(G=(1-\eta^2)\Delta_1(\eta)\). At a pole the contraction of \(d\psi+\eta d\varphi\) with the collapsing generator vanishes to order two in the distance, so the regular angular periods persist for all \(F>0\).

At every fixed angle, \(\rho\partial_\rho\log f=\tfrac13\sum_I C_I/(C_I+3s\rho)>0\). For sufficiently small \(c>0\), the implicit function theorem and the uniform positive horizon coefficients give a single positive graph \(\rho=\rho_c(\eta)\) of \(f=c\) over \(S^3\). The level is compact and the sublevel below it is connected. These observations and the end estimates give every compactness condition of the two continuation arguments for each sign of \(s\). The same proof gives a degree-one isometry onto the full exterior starting from one patch. For \(s<0\) the model cannot be causal. In the regular time gauge \(\omega\) is a linear combination of \(\sigma=d\psi+\eta d\varphi\) and \(\tau=-(1-\eta^2)\Delta_1(\eta)d\varphi\). Its coefficient of \(\tau\) is
\[
 -\frac{\ell^3(\mathcal A^2-\mathcal B^2)}{16}
       \left(\frac{s}{\Delta_1(\eta)}-\frac1\rho\right).
\]
Fix a principal angle \(\eta=\eta_0\), set \(G=(1-\eta_0^2)\Delta_1(\eta_0)\) and \(m=\partial_\varphi-\eta_0\partial_\psi\). Then \(\sigma(m)=0,\ \tau(m)=-G,\ h_B(m,m)=\rho G\). With the published normalization \(f=12\rho/(\ell^2[\prod_I(C_I+3s\rho)]^{1/3})\), the sign test reads
\[
 f^{-2}{\bf g}(m,m)=
 \frac{\ell^6G}{12^3\rho^2}\prod_I(C_I+3s\rho)
 -\left[\frac{\ell^3(\mathcal A^2-\mathcal B^2)G}{16}
              \left(\frac{s}{\Delta_1}-\frac1\rho\right)\right]^2 .
 \tag{28}
\]
At \(\rho_*(\eta_0)\) the first term tends to zero and the second to a strictly negative contribution. On a nearby torus orbit a rational periodic generator also lies in this open cone of timelike directions. It gives a closed timelike curve, contradicting causality. [Lucietti et al., §4, lapse and rotation one-form](https://arxiv.org/abs/2311.06124)

For \(s=0\) the solution is the exact near-horizon geometry. At its horizon in null coordinates each field \(F^I\) consists of a nonzero electric multiple of \(dv\wedge dr\) and a purely spatial two-form. If the spatial part is zero then \(F^I\) has nonzero squared norm. Otherwise \(F^I\wedge F^I\) has negative squared norm, since there is one timelike direction on the electric plane. The near-horizon dilation leaves scalar invariants unchanged along the radius at fixed horizon angle, so some such invariant fails to decay at the outer end. This contradicts the standard vacuum Maxwell limit. Hence \(s>0\), giving the standard KLR exterior, or CCLP in the minimal truncation. The argument proves that rotations on the collar extend as symmetries of the entire exterior. It gives no procedure for producing the collar torus from just an intrinsic horizon torus. [Kunduri and Lucietti, §2, nonstatic near-horizon fields](https://arxiv.org/abs/0708.3695) · [Kunduri, Lucietti and Reall, rotating black holes](https://arxiv.org/abs/hep-th/0601156)
*[SD lines 580–626: §7 (Claim A)]*

## 7. Recovering rotations and separability from an exterior patch

**Theorem 5.** Impose the causality, flow, spatial-completion and vacuum AdS boundary hypotheses stated after Theorem 2. Suppose \(\pi_1(S)\) is finite. In the timelike component adjoining \(S\), the following are sufficient hypotheses, each of which need hold only on one nonempty open patch.

1. In either theory, there are three real local spacetime Killing fields with \(\mathfrak{su}(2)\) brackets, independent modulo \(V\) somewhere.
2. In STU theory there are two commuting local spacetime Killing fields, independent modulo \(V\) somewhere. In local moment coordinates for them the base and magnetic fields are separable in the same orthogonal coordinates.
3. In minimal theory there are two such commuting local spacetime Killing fields and the base has a real conformal Killing–Yano two-form independent of \(J\) over the constants.

In each case the Killing fields commute with \(V\) and preserve the scalar fields and field strengths on the patch. No periods, group action on the horizon or alignment of the patch with a rotation axis are prescribed. In case 1 the entire exterior is the equal-spin black hole. In cases 2 and 3 it is respectively KLR and CCLP. In each case \(V\) is strictly timelike throughout. Two commuting local fields alone generate a global rotational torus on the universal cover of the adjoining timelike component, after constant time shifts and a change of basis. This latter assertion by itself leaves the classification open.

### Extending and closing the local flows

Finite \(\pi_1(S)\) gives \(b_1(S)=0\), so (10a) supplies a component \(B_t\) containing a collar. On that side \(f=\sqrt{-{\bf g}(V,V)}\) extends smoothly with \(f=0,\ df\ne0\) at the horizon. After shrinking the collar, \(f\) is a valid transverse coordinate and its small level sections are compact copies of \(S\). We use the simply connected spatial cover of \(B_t\) and the pullback of its time bundle. This is also the universal spacetime cover of this component, since the time fiber is \(\mathbb R\).

Every local Killing field continues along paths inside the timelike component. Here are details that also identify where analyticity is used. A Killing field and its first covariant derivative solve a linear parallel-transport system whose first equation defines the derivative and whose second expresses the second derivative of the field by curvature times the field, by the Ricci identity and the Killing equation. The connection is analytic in the harmonic charts of Section 6. For any analytic connection a germ of a parallel section extends over a coordinate ball by radial parallel transport from its center. The transported section is analytic by analytic dependence for linear ODEs, and its covariant derivative vanishes first near the center and then on the entire ball by analytic identity. Chains of balls give continuation along arbitrary paths, with the usual homotopy argument giving a global parallel section on the universal cover. The Killing fields obtained this way retain their brackets, stationarity and matter invariance, all analytic identities. They preserve \(h_B,f,J,d\theta,{\cal B}^I\), with the assertion about \(J\) following from the anti-self-dual projection used in Section 2 [not included]. The rank assumed on the patch is attained in every nonempty open collar by analytic identity applied to the wedge of their projections. [Lucietti, Ntokos and Ovchinnikov, §2.2, symmetry of the base data](https://arxiv.org/abs/2311.06124)

Pull the fields back to the simply connected cover of the horizon collar, with coordinates \((t,f,y)\) on \(\mathbb R\times(0,\epsilon)\times\widetilde S\). This pullback needs no injectivity of the homomorphism from the collar fundamental group. To extend the fields smoothly up to \(f=0\), integrate the same linear transport system along the transverse lines of **regular spacetime coordinates**, starting at a fixed positive \(f\). Its coefficients, including the spacetime curvature, are smooth through zero, so solutions and their dependence on the initial angular coordinates are smooth. The extensions are Killing up to the boundary and tangent to its slices of constant \(f\). Each constant linear combination generates a complete flow on every such slice, including the horizon. Its spatial projection is smooth on the compact \(\widetilde S\), and its time component is a bounded function there, independent of \(t\).

For the \(\mathfrak{su}(2)\) fields this integrates to a smooth \(SU(2)\) action on the lifted closed-sided collar. Integrating time-dependent linear combinations along paths in \(SU(2)\) gives this action. The compact-slice estimate ensures existence along every finite path, and the bracket identities and simple connectivity give independence of the path. Average a stationary transverse field \(N\) with \(df(N)=1\) over this compact group. Its flow identifies the nearby spatial levels equivariantly with the horizon. At a small level of full rank a three-dimensional orbit is open and closed in the connected level. Thus the action is transitive there and at the horizon. Averaging \(t\) gives an invariant time coordinate with \(Vt_{\rm av}=1\). The horizon cut \(t_{\rm av}=0\) is spacelike, and the neighbouring cuts stay spacelike by compactness. Section 2 [not included] now applies on the lifted collar and gives a model germ. Section 6 proves case 1.

For the abelian case, take a small positive level on the lifted collar where the two projections are independent somewhere. They generate isometries of its compact Riemannian metric induced by \(h_B\). The closure of the commuting flows in its isometry group is an effective torus of dimension at least two. The principal stabilizer is trivial, since each of its elements fixes the dense principal set of the abelian group and the action is effective. Hence the torus has dimension at most three. In dimension three a principal orbit would be open, compact and therefore the whole level. A three-dimensional torus modulo a finite subgroup cannot be the simply connected \(\widetilde S\). The closure has dimension two, and the two flows map \(\mathbb R^2\) onto it with a full period lattice. Each spatial period fixes the level pointwise and its derivative fixes the normal \(\nabla_{h_B} f\). It is consequently the identity on the connected lifted collar. In spacetime the corresponding period covers the identity and commutes with \(V\). It translates \(t\) by a spatial function which is constant by invariance of \(\theta\). These shifts define a homomorphism on the lattice. Extend it linearly to \(\mathbb R^2\) and subtract the resulting multiples of \(V\) from the original generators. Their flows now induce a compact torus on the lifted spacetime collar, up to and including its horizon. The averaging construction for \(N\) and \(t\) gives effective rotations on a compact spacelike horizon cut. The orbit space on the simply connected three-dimensional cut is an interval, since a circular orbit space would give a torus bundle over the circle. There is no exceptional codimension-one orbit with reflection isotropy, since a torus preserves orientation and acts trivially on orbit tangents at an isotropy element. A fixed point of the whole torus would require a faithful rank-two subgroup of \(SO(3)\). The endpoints are the usual circle axes and the two primitive collapsing slopes generate the period lattice by simple connectivity. Thus the lifted horizon is \(S^3\), with both axes regular. [Kayani, §§7.4–7.5, compact torus actions and the two solid tori](https://arxiv.org/abs/2608.22509)

The continued fields are complete on the universal timelike cover as well. For a projected Killing field each integral curve has constant \(h_B\)-speed and fixed \(f>0\). On every finite time interval its projection to \(B_t\) has bounded length, stays away from the horizon and from null points by its lapse, and stays away from infinity by (27). It remains in a compact interior set by spatial completion. A putative finite terminal time would give a Cauchy curve converging downstairs, with its tail in one evenly covered normal ball. The lift converges in the corresponding sheet and the flow continues. The spacetime lift also continues, as its stationary time component is bounded in a chart about the spatial endpoint. Each period already fixed on a lifted collar is now a globally defined isometry, hence the identity throughout the connected universal cover because it fixes an open set. This proves the claim about rotations even before assuming separability. A global torus on a nonsimply connected physical timelike component would additionally require descent through its deck group.

### Continuing the separated equations

For case 2 we give an algebraic continuation argument. On the simply connected timelike base cover choose analytic torus moment maps \(p=(x,y)\) and magnetic moment maps \(\mu=(\mu_x,\mu_y)\) for each \({\cal B}^I\), integrating \(-\iota_m J\) and \(-\iota_m{\cal B}^I\) for the same ordered pair of projected generators. Changes of real basis and constant origins are allowed. \(J(m_1,m_2)={\cal B}^I(m_1,m_2)=0\) holds by analytic continuation from the original patch. On every principal patch the moment maps are local coordinates on the orbit space. The magnetic forms are \(J\)-invariant, so also vanish on a pair of horizontal vectors there, which are spanned by \(Jm_1,Jm_2\) using the complex structure. [Lucietti et al., §§2.2, 3.1–3.2, toric forms and the canonical moments](https://arxiv.org/abs/2311.06124)

On the original separable patch put \(p\) in one of the three canonical forms in the table. The middle column is the polynomial metric identity equivalent to \(\langle d\xi,d\eta\rangle_{h_B}=0\) on principal orbits. The right column is an endomorphism of the two-dimensional moment space.

| \(p(\xi,\eta)\) | Metric identity | \(K\) |
|---|---|---|
| \((\xi,\eta)\) | \(\langle dx,dy\rangle=0\) | \(\operatorname{diag}(1,-1)\) |
| \((\xi,\xi\eta)\) | \(x\langle dx,dy\rangle-y\lvert dx\rvert^2=0\) | \(\left(\begin{smallmatrix}0&0\\-y&x\end{smallmatrix}\right)\) |
| \((\xi+\eta,\xi\eta)\) | \(\lvert dy\rvert^2-x\langle dx,dy\rangle+y\lvert dx\rvert^2=0\) | \(\left(\begin{smallmatrix}0&1\\-y&x\end{smallmatrix}\right)\) |

The middle identity extends analytically even through loss of orbit rank. In the Calabi row, on the principal set \(y=x\eta\) with the globally smooth ratio \(\eta=\langle dx,dy\rangle/\lvert dx\rvert^2\). Independence of \(dx,dy\) implies \(x\ne0\) there. In the orthotoric row one has
\[
 \big|dy-\tfrac12 x\,dx\big|^2=(x^2/4-y)|dx|^2 .
\]
The left side is strictly positive on principal orbits. The two ordered roots of \(z^2-xz+y=0\) give distinct, real analytic \(\xi,\eta\) there. In both rows the reconstructed coordinates are independent and orthogonal. In the product row \(x,y\) themselves suffice. Thus the same separable base type is obtained throughout the regular part of the lifted collar.

The one-variable functions in the classification can also be chosen consistently across the small collar orbit space. In the primitive axis basis let \(p_i^0\) be the moment maps shifted to zero at the horizon. The toric near-horizon formula gives \((\mathcal A^2p_1^0,\mathcal B^2p_2^0)=c(\hat\eta)\lambda(1-\hat\eta,1+\hat\eta)+O(\lambda^2)\) with smooth \(c>0\). Half the sum of these components and the ratio of their difference (second minus first) to their sum give coordinates \(R=c\lambda+O(\lambda^2)\), \(e=\hat\eta+O(\lambda)\). The ratio extends smoothly by canceling \(\lambda\). Smooth invariant scalars are smooth in \(\hat\eta\) at the axes, since \(1\pm\hat\eta\) there is a positive smooth multiple of the squared normal radius. Each axis moment vanishes along its own axis, so the end values of \(e\) are exactly \(\pm1\). The positive transverse derivative of \(R\), followed on its small levels by the positive derivative of \(e\), gives the full strip \(0<R<\epsilon,\ -1<e<1\). Its image in moment space is a convex triangle. In each row of the table a level of either separated variable is a straight line in moment space, restricted if necessary to the half-line selecting one ordered root. Its intersection with this triangle is connected. Thus the locally separated functions are single-valued on these levels. [Lucietti et al., §2.3, moment maps in Gaussian-null coordinates](https://arxiv.org/abs/2311.06124)

For each magnetic field put \(P_{ij}=\langle dp_i,dp_j\rangle\), \(Q_{ij}=\langle d\mu_i,dp_j\rangle\), and \(H=Q\,\operatorname{adj}(P)\). On the principal set \(M=H/\det P\) is the derivative matrix \(\partial\mu/\partial p\). The two columns \(p_\xi,p_\eta\) are the distinct eigenlines of the corresponding \(K\) in the table. Magnetic separability is precisely \(\det(p_\xi,\partial_\xi\mu)=\det(p_\eta,\partial_\eta\mu)=0\). These equations say that \(M\) preserves both lines, equivalently that \([H,K]=0\). This last tensor expression has no denominator, so it continues from the patch to the entire cover. Dividing on the principal set recovers simultaneous separability of all three fields on the lifted collar. No global choice of angular potential or a path avoiding all axes is needed. The smooth-horizon results of Section 5 [not included] on this collar now give a classified model germ. Section 6 proves case 2. The base argument alone shows that even a local product-toric or orthotoric patch for two such compatible rotations is impossible, since either type would persist to the horizon collar, where the two base-only exclusions of the cited classification apply. [Lucietti et al., §§3.1–3.2, 4.1](https://arxiv.org/abs/2311.06124)

For case 3, Semmelmann's prolongation of the conformal Killing form equation gives a parallel section with components \((\chi,d\chi,\delta\chi,d\delta\chi)\). Its connection coefficients are built from the metric, curvature and its covariant derivative and are analytic on the timelike base. The same radial parallel-transport argument therefore continues the CKY germ to the simply connected cover, including its regular axes. Its independence from \(J\) over the constants persists by analytic identity. Pulling it back gives a smooth CKY form at every positive radius of the lifted collar. The torus there and the smooth minimal corollary of Section 5 [not included] then identify a model germ, and Section 6 gives CCLP throughout the exterior. [Semmelmann, §5, Killing connection](https://arxiv.org/abs/math/0206117) · [Ovchinnikov, hypotheses and Calabi-type reduction](https://arxiv.org/abs/2612.21238)

*[Omitted from this document: SD lines 627–1526 (SD §§8–17).]*

*[SD lines 1527–1579: §18 (Claim B)]*

## 18. Nonlinear rigidity at a nonresonant homogeneous horizon

**Theorem 17.** In minimal theory suppose a smooth connected horizon has the supersymmetric near-horizon data of the regular equal-spin spherical black hole, including its canonical generator and Kähler bilinear, with horizon parameter \(C>1\) in (69) [not included]. Work on the spherical angular cover, which is compact; a spherical space-form identification is allowed. No symmetry of any exterior patch is assumed. Use \(P_{0,L}\) from (72)–(73) [not included], equivalently (80) [not included] with \(m=0\). Define
\[
 \mathcal E=\{C>1:\ P_{0,j(j+1)}(n+1;C)=0\text{ for some integers }n,j\ge1\}.
 \tag{84}
\]
The following statements concern actual nonlinear solutions.

1. For every \(C>1\) the Hopf rotation preserves the formal transverse expansion in suitable stationary coordinates: for every finite order there is a horizon-smooth coordinate change making all coefficients to that order Hopf invariant. If the spacetime fields are real analytic at the horizon, there is an actual compatible periodic Hopf rotation on a collar of the spherical cover.
2. For \(C\notin\mathcal E\) the full transverse expansion is, up to stationary coordinate changes, that of the homogeneous polynomial model (21) [not included] for one real radial scale. This jet statement requires only smoothness. If the spacetime fields are real analytic at the horizon, the solution is locally that model on an exterior patch. With the causal two-ended spatial completion, stationary flow and standard AdS end of the propagation theorem in Section 6, the **entire exterior is the equal-spin Gutowski–Reall black hole**. Neither analyticity elsewhere outside the horizon nor global exterior timelikeness is an additional hypothesis.

Here real analyticity at the horizon may be taken in regular stationary Gaussian-null charts for the metric, field strength and supersymmetric data. The theorem gives its exterior criterion in terms of *intrinsic near-horizon data* and regularity. The exceptional set is at most countable and consists of algebraic values of \(C\). In fact the constant coefficient in \(C\) of the polynomial in (84) is \(L^2(L-2)^2\). For \(j=1\), \(L=2\) and its coefficient linear in \(C\) is \(-32n^2/3\ne0\). None of these polynomials is identically zero. For an actual exceptional case the first quadrupole polynomial is \(P_{0,6}(2;C)=96(C-1)(C-6)\). A formal first-order obstruction at \(C=6\) is therefore absent in that harmonic; no corresponding nonlinear exterior is asserted. The two-end linear Theorem 16 [not included] covers even this horizon size when perturbing the complete black hole. [Polynomial and coordinate checks] [not included: `check_horizon_jets.py`]

### The homogeneous linear problem on the near-horizon geometry

The exact background for the Taylor induction is now the equal-spin *near-horizon solution*: \(U=Cx,\ R=2q/x,\ f=-\kappa/R\), with the physical \(\kappa=24/\ell^2\) fixed. Thus the radial slope in the base is zero; this operation does not set the supergravity coupling to zero. Its untwisted complex modulus is proportional to \(x^{1/(2C)}\). Its ingoing Hopf shift is exactly logarithmic with the same nonzero coefficient (83) [not included], since just the leading terms of \(X,U,G_{KK}\) enter. A near-horizon dilation is an isometry of the spacetime and scales the stationary spinor normalization as described below.

Every horizon-smooth charged linear perturbation on a collar of this geometry is an exterior coordinate variation. Indeed the proof in Section 17 [not included] uses only the conical indicial operator, smooth physical horizon, and the logarithmic Hopf drift. On the cone (79) [not included] and the top-form extension work on any punctured ball collar, the scalar operator is exactly Euler, and for (82) [not included] one uses \(\mu=2q/R\). The argument gives a smooth charged spatial gauge vector on the horizon collar. After removing it the holomorphic time curvature vanishes by (83) [not included]. A stationary time shift accounts for the remaining exact potential. There are no outer boundary conditions in this conclusion.

For the neutral part of any perturbation of positive integer dilation order \(n\), the scalars in (74) [not included] use \(a=0\) in \(I\) and \(M(R)=CR^3/(2q)\). Both are invariant under simultaneous constant rescaling of the base metric and lapse. With zero background values their linear changes are homogeneous of degree \(n\) in physical radial affine distance. On the near-horizon geometry that distance is proportional to \(x\); the ingoing angle shift does not change a neutral scalar. The complex-potential reduction (70)–(71) [not included] gives the Euler equation \(P_{0,L}(E)p=0\). Its homogeneous powers \(x^s\) give scalar powers \(x^{s-1}\) in (75) [not included], including the derivatives with respect to \(s\) for log terms. If \(P_{0,L}(n+1)\ne0\), both scalar changes must be zero: no finite Euler solution can produce a nonzero multiple of \(x^n\) in either. The joint-kernel calculation in Section 16 [not included] is valid verbatim on this cone, so the only neutral base response in positive angular degree is a coordinate change. For \(j=1\) it includes the pure \(p=x\) possibility. The neutral reconstruction with fixed base is again trivial. The argument first treats the entire smooth neutral geometry in moment coordinates and then projects sphere functions; in the nonresonant case it leaves only the monopole and the finite-dimensional sphere-coordinate dipole.

In the monopole, \(u=\delta(U/x)\) at fixed transverse radius is smooth by the horizon argument after (78) [not included]. The radial factorization there, with zero base slope, gives \(u=A+B x\) exactly. As \(U/x=C\) on the near-horizon background, its variation is gauge independent once the Hopf and sphere normalization is fixed. It has dilation degree \(n\). Only \(n=1\) can contribute, by a single change in radial slope. All these conclusions concern the metric, Maxwell field, lapse and the Kähler form together, since the base and full reconstruction were both included.

There is a shorter independent check for just the homogeneous coefficients needed in the nonlinear theorem. Work at degree \(n\ge1\) on the exact cone and in one complex Hopf charge \(m\). In the untwisted coordinates its dilation on the base is \(x\partial_x\pm\alpha K\) by (83) [not included], with \(K=\partial_\psi\), and \(E_z+\bar E_z=2C x\partial_x\). A complex-structure perturbation has dilation weight \(n\). Thus the two Euler weights entering the Dolbeault Cartan identities for its Beltrami tensors are \(C(n\mp i m\alpha)\pm m\), both nonzero. The radial contraction in (79) [not included] divided by the corresponding weight directly supplies a homogeneous spatial gauge eliminating the complex-structure change. For the resulting closed \((1,1)\) form \(\delta J\) the same weights have \(n+1\) in place of \(n\) and are again nonzero. Consecutive \(\partial\) and \(\bar\partial\) Cartan contractions give a global scalar potential of exponent \(s=n+1\mp i m\alpha\). These operations are on the punctured cone; smoothness of a gauge at the physical horizon is addressed below. Project the scalar on the sphere harmonics. For \(m\ne0\) the exponent is nonreal and (81) [not included] eliminates it. For \(m=0,j\ge1\), (84) eliminates it off \(\mathcal E\). For \(m=j=0\), direct substitution in (80) [not included] gives
\[
 P_{0,0}(n+1)=\tfrac13 C^3 n^2(n-1)^2(n+1)^2(3Cn^2-4C-8).
 \tag{84a}
\]
At \(C>1\) no integer \(n\ge2\) makes this zero. Only the potential \(p\propto x^2\) at \(n=1\) is left by homogeneity. The actual slope direction exists and (86) or (86c) detects it. With the base fixed, a time-curvature difference is a real holomorphic top form plus its conjugate. Its holomorphic coefficient extends through the puncture. Under the common phase the holomorphic summand has strictly positive charge, and each charge has a real untwisted radial power by its monomials. It cannot have the nonreal exponent required of a charged homogeneous coefficient. The neutral summand is absent. This proves the required seed kernel count using only the exact cone, without the global two-end linearized energy argument. The same reasoning for the two traceless STU sectors is given below (89) [not included].

### Successive Taylor coefficients and stationary gauges

In stationary Gaussian-null coordinates use \(D_\epsilon(v,\lambda,y)=(v/\epsilon,\epsilon\lambda,y)\). The transformed data are \(D_\epsilon^*{\bf g},D_\epsilon^*F\), with \(V=\partial_v\) kept fixed by normalizing the spinor. The accompanying lapse and spatial Kähler forms are \(\epsilon^{-1}D_\epsilon^*f,\epsilon^{-1}D_\epsilon^*J\). They solve the same equations for \(\epsilon>0\) by covariance and the constant spinor normalization. Their smooth expansions at \(\epsilon=0\) on compact collar subannuli follow from stationarity, the Gaussian-null metric coefficients, and (22) [not included]. In particular these are genuine Taylor coefficients of the smooth fields, even when the Taylor series need not converge. At order zero they agree with the given near-horizon solution. A coefficient at order \(n\) is stationary, homogeneous for dilation (with the stated weights), and smooth as a spacetime perturbation at the horizon in these coordinates. For example the \(vv,vA,AB\) components of a metric coefficient have radial powers \(n+2,n+1,n\), respectively. Stationary smooth gauge changes made below preserve these weighted expansions.

If two solutions match through order \(n-1\), the difference at order \(n\) solves the **homogeneous linearized** supersymmetry constraints and field equations at the order-zero near-horizon solution on every open subannulus. This follows by differentiating the nonlinear equations in \(\epsilon\): every product involving only lower-order coefficients cancels. One can equally use the analytic timelike base curvature and reconstruction identities at fixed positive radius; the lower-order metric, lapse and Kähler forms have been matched. If only Hopf invariance is known through order \(n-1\), the same argument after projection onto nonzero charges shows that their sum at order \(n\) solves the homogeneous linearized equations. The source formed out of lower-order coefficients is then Hopf invariant. This latter observation does not require a reference solution with the same neutral coefficients.

For use in the induction, a pure-coordinate solution of the linear comparison can be removed by a stationary, horizon-smooth gauge vector of **the same dilation order**. First obtain a stationary vector generating the full coordinate variation on the open collar, using the spatial changes and exact time shifts above. It extends smoothly to the horizon even if a particular time-potential primitive was initially given in singular stationary coordinates. For detail, if \(\mathcal L_Y {\bf g}_{\rm NH}=H\) with horizon-smooth \(H\), differentiate \(\nabla_{(a}Y_{b)}=H_{ab}/2\) and commute derivatives. This writes \(\nabla (Y,\nabla_{[a}Y_{b]})\) as a linear expression in \((Y,\nabla_{[a}Y_{b]})\) with smooth coefficients from the near-horizon curvature and a smooth source from \(H,\nabla H\). Integrating this system along finite physical ingoing radial segments gives a smooth extension including tangential derivatives, by smooth dependence of a linear ODE on the other coordinates. It agrees with the initial vector at all positive radii by uniqueness. The argument is global on the angular cover by agreement on its charts; the sum over charges of the spatial vector can be obtained by the circle primitive in Section 17 [not included]. The closed time difference has a global primitive since the cover collar retracts to \(S^3\).

Take the coefficient at order \(n\) in \(D_\epsilon^*Y\) in this smooth chart. Its components have the form
\[
 Y_n^v=\lambda^{n-1}a(y),\qquad Y_n^\lambda=\lambda^{n+1}b(y),\qquad
 Y_n^A=\lambda^n c^A(y).                                                       \tag{85}
\]
The corresponding Lie derivative is the prescribed homogeneous order-\(n\) variation of every background tensor by covariance and homogeneity. For the weighted \(f,J\) include their common normalization on both sides. An order-one time-section shift in (85) is permitted. This vector is smooth, tangent to the horizon and commutes with \(V\). Conjugating its local flow by \(D_\epsilon\) gives the flow of \(\epsilon^nY_n\), so it changes no lower coefficient. Use the sign that removes the coordinate difference. For nonzero charges alone the generating vector can be projected to have zero Hopf average. These are finite smooth coordinate changes on a compact angular collar for each finite order.

Starting at order one, this proves by induction the first formal assertion for every \(C\): normalize away the nonzero charges and keep the neutral coefficients. For the second assertion choose an exact reference after the first-order comparison. The equal-field polynomials (21) [not included] give homogeneous solutions with the same \(C\) and *any real* coefficient of \(x\) in \(U/x\). All have the same order-zero near-horizon data. They have analytic ingoing coordinates locally at the horizon for either sign of this coefficient. Indeed their functions \(f/x,X=f\omega_K,G_{KK}=U/f-X^2,x/f\) have regular expansions there with \(G_{KK}(0)>0\). In the stationary \((dt,dx,\sigma)\) metric block substitute \(dt=dv-\sqrt{G_{KK}}\,dx/(fU)\), \(\sigma=\hat\sigma-X\,dx/(U\sqrt{G_{KK}})\). The only radial term left is \(2dv\,dx/\sqrt{G_{KK}}\), so \(d\lambda=dx/\sqrt{G_{KK}}\) is a regular affine coordinate. The invariant Maxwell potential's purely radial term has zero exterior derivative. The same formulas also verify analytic regularity for zero slope. Choose this slope to match the monopole at order one. For \(C\notin\mathcal E\), every order-\(n\) difference from this reference, after previous matches, is pure gauge by the cone calculation. Equation (85) removes it. This establishes the full jet statement with one reference, allowing a different finite diffeomorphism at each truncation order.

### Passing from jets to an analytic spacetime

No convergence of an infinite series of coordinate changes is needed. For the nonresonant comparison, fix a horizon point. The successive corrections (85) stabilize the image point and differential of the comparing diffeomorphism after finitely many steps: for \(n\ge3\) they are the identity there to first ordinary derivative. For any fixed higher ordinary jet the same stabilization holds eventually, because the lowest radial power in (85) is \(n-1\). Matching to successively larger weighted orders matches all ordinary jets, including mixed angular derivatives. Hence one fixed tangent isometry intertwines the spacetime curvatures, Maxwell fields, canonical generators and all their covariant derivatives at the two corresponding points. In analytic normal coordinates an isometry germ follows: radial parallel frames have matching curvature Taylor series along corresponding geodesics; analyticity gives equality along them. The Jacobi equations for exponential variations then give identical metrics pulled back to the tangent space. The same parallel-frame Taylor argument identifies the analytic fields. This gives a genuine exterior patch of the reference. For this comparison, real analyticity of the metric and the compared fields in one regular neighbourhood of a single horizon point suffices; the jet argument on the rest of the compact horizon uses smoothness alone. The same one-point observation applies to the model-germ conclusions of Theorems 18 and 19 [Theorem 19 not included]. The propagation theorem of Section 6 selects the positive scale and identifies the whole global-AdS exterior, including exclusion of an interior null boundary.

For the rotation assertion at possibly resonant \(C\), pull back the Hopf generator after each finite normalization. Its ordinary jets along the horizon likewise stabilize to each fixed order. This defines a formal vector field satisfying the Killing equation, commuting with \(V\) and preserving the Maxwell field and bilinears to all orders. At a horizon point use its value and first covariant derivative as initial data for the Jacobi equation on all radial geodesics of an analytic normal ball. The resulting analytic vector has precisely the formal Taylor series: the restriction of a formal Killing field to every radial geodesic satisfies that same Jacobi equation, with the same first jet. Thus its Lie derivatives of the metric and the analytic fields vanish by analytic identity, and it commutes with \(V\). The germs from neighbouring horizon points agree. Their stabilized first jets along the horizon solve the tangential homogeneous Killing-transport equations, so uniqueness of that transport identifies them along each short horizon path and then on overlapping balls. Compactness of the angular cover gives a collar. The flow has period \(4\pi\) there: its value and first derivative along the whole horizon agree with the conjugated Hopf action at a sufficiently large *finite* normalization order. The time-\(4\pi\) isometry therefore fixes a horizon point with identity differential, by the variational equation of the flow. Such an isometry is the identity on a normal ball and on the connected collar where defined. Stationarity and compact angular sections allow the collar to be chosen for the whole finite period. This recovers a spacetime rotation from horizon data at every homogeneous size under analyticity. The formal conclusions alone do not exclude smooth transverse remainders flat at the horizon.
*[SD lines 1581–1675: §19 (Claim B)]*

## 19. Generic unequal-spin spherical horizons

**Theorem 18 (generic minimal spherical data).** Label the regular minimal spherical near-horizon parameters \(a=\mathcal A^2,b=\mathcal B^2\), and let
\[
 \mathcal P=\{(a,b)\in(0,1)^2:\ 
 -9a^2b^2+6ab(1+a+b)^2-(1+a+b)^3(a+b-1/3)>0\}.
\]
There is a countable union \(\mathcal Z\) of **proper closed real-analytic subsets** of \(\mathcal P\) such that the following hold for every \((a,b)\in\mathcal P\setminus\mathcal Z\), including unequal spins. A smooth minimal supersymmetric horizon with those near-horizon data, on its spherical angular cover, agrees with a single radially scaled CCLP model through *every finite transverse order*, modulo stationary coordinates. If the fields are real analytic at the horizon, there is an actual model germ on the exterior. Under the two-ended global-AdS, flow and causality hypotheses of Section 6, the full exterior is the regular CCLP black hole. There is no assumption about rotations, timelikeness or separability in the open exterior. The spherical near-horizon data and analyticity are assumptions. The complement of \(\mathcal Z\) is dense, of full planar measure, and residual in \(\mathcal P\). The theorem does not assert it is open. It gives a spectral definition of \(\mathcal Z\) below, not explicit exceptional curves for unequal spins.

The compact elliptic problem behind this extension concerns the *transverse coefficients*, not an elliptic global boundary problem for the spacetime. Li and Lucietti used a gauge-fixed elliptic problem for first transverse vacuum deformations, and Katona and Lucietti used higher transverse coefficients to prove analytic uniqueness for a static extremal vacuum horizon. Here the coefficients include the unrestricted five-dimensional metric, Maxwell field and Kähler bilinear. The homogeneous minimal calculation supplies one invertible point at every Taylor order; analytic parameter dependence then treats unequal spins. [Li and Lucietti, §§2–4](https://arxiv.org/abs/1509.03469) · [Katona and Lucietti, §§2–4](https://arxiv.org/abs/2309.04238)

### A transverse operator on the compact three-sphere

At each \(p=(a,b)\in\mathcal P\) use the *exact near-horizon solution* in stationary Gaussian-null coordinates on the spherical cover. These constitute a real-analytic family in \(p\) on one fixed sphere, also through \(a=b\). For precision use the unified near-horizon formulas in §2.4 of the toric minimal paper for \(\Delta^{(0)},\beta^{(0)},\gamma^{(0)},Z^{(0)}\), with the angles of period \(2\pi\) on the sphere. They involve \(a,b\), the positive square root of the displayed regularity polynomial, and rational operations with \(\Delta_1,\Delta_2>0\). The usual polar factors \((1\mp\eta)d\phi^{1,2}\) are smooth on their respective axes. Terms with \(1-\eta^2\) in the denominator combine into smooth polar metrics, with the circle periods independent of \(p\); equivalently in a polar disk their radial and angular leading coefficients agree and the difference is divisible by the squared polar radius. These divisions preserve analyticity in \(p\) on compact subsets of \(\mathcal P\). Equation (22) [not included] gives the spatial form and (33) [not included] gives the Maxwell field at positive radius. This is an analytic family into every fixed \(C^k\) space needed below. The parameter domain is connected. At fixed \(a+b\), moving to \(a=b\) increases \(ab\), and the derivative of the regularity polynomial in \(ab\) is \(6[(1+a+b)^2-3ab]>0\). On the diagonal the polynomial equals \((1-a)^3(1+3a)/3>0\). [Unified near-horizon fields and angular conventions](https://arxiv.org/abs/2208.00896)

Fix an integer \(n\ge1\). A stationary homogeneous variation is encoded at \(\lambda=1\) by a triple \(u=(H,B,j_2)\) of a symmetric spacetime two-tensor, a spacetime two-form and a basic spatial two-form, respectively the variations of \({\bf g},F,J\). Their pullbacks by the spacetime dilation have weights \(n,n,n+1\). The coefficients on the slice thus determine them everywhere for \(\lambda>0\); derivatives in the dilation direction are algebraic, and \(\partial_v=0\) on coefficients. These are sections of a fixed rank-31 bundle on \(S^3\). At \(n=1\) impose the extra algebraic row \(H_{\lambda\lambda}=0\); otherwise this component would have a simple pole at the horizon. All other components with the indicated weights are smooth in physical horizon coordinates. In particular the variation of the positive inner coefficient \(f/\lambda\) is smooth. For \(n\ge2\) no such potential pole occurs. Every normalized coefficient difference used in the induction has these properties, also after the smooth changes (85).

Use the following differential rows on the slice, evaluated by homogeneous extension before differentiation.

- Linearize the trace-reversed Einstein equation, the Bianchi and Maxwell–Chern–Simons equations, and \(\nabla_{h}J=0\). Compute \(f,h,\theta=-V^\flat/f^2\) from the metric and fixed \(V\) on this timelike slice.
- Include the algebraic Kähler compatibility and orientation conditions, the scalar and Ricci relations for \(f,G^+\), the field-strength relation (33) [not included], the \(J\)-component of \(G^-\) fixed by \(W\), and the necessary scalar base equation displayed before (64) [not included]. Here \(G^\pm\) are the two projections of \(f d\theta\). All are finite-order analytic tensor identities. Linearize these as well. These rows contain all the timelike equations used in the cone classification in Sections 16–18 [§§16–17 not included]. They need only be necessary for a physical perturbation.
- Infinitesimal stationary coordinate changes have the form (85), with five smooth coefficients on the sphere. Write \(G_nY=(\mathcal L_Y {\bf g},\mathcal L_Y F,\mathcal L_Y J)|_{\lambda=1}\). Use the row \(G_n^*u=0\), with adjoints taken in fixed smooth positive bundle metrics and a fixed sphere measure. Maxwell gauge is already absent since \(B\) is the field-strength variation.

The physical equations are covariant under these coordinate changes. The principal symbol of \(G_n\) is injective: already its metric component is \(\xi\otimes Y^\flat+Y^\flat\otimes\xi\) at a nonzero angular covector \(\xi\). Thus \(G_n^*G_n\) is elliptic. Every triple is gauge equivalent to one in the slice, by solving \(G_n^*G_nY=G_n^*u\) on the compact sphere. The right side is orthogonal to the kernel and elliptic regularity gives a smooth solution for smooth data. The slice representatives of a given gauge class are identical. Gauge solutions also obey the \(n=1\) horizon row, since \((\mathcal L_Y{\bf g})_{\lambda\lambda}=2\partial_\lambda Y^v=0\) in Gaussian-null gauge at that order.

For the ellipticity test regard the Einstein row as order two, and the Bianchi, Maxwell, parallel-form and gauge-slice rows as order one, on all variables together. Any nonzero angular covector annihilates the timelike \(V\) at \(\lambda=1\), so \({\bf g}^{-1}(\xi,\xi)>0\). The kernel of the Einstein principal symbol on \(H\) then consists exactly of \(\xi\otimes Y^\flat+Y^\flat\otimes\xi\): set \(Y^\flat=[H(\xi^\sharp,\cdot)-\frac12(\mathrm{tr}H)\xi]/|\xi|^2\) in the linearized Ricci formula. Covariance makes the joint principal symbol of the natural rows vanish on the full gauge column, including the changes of \(B,j_2\). Subtract that column. At \(H=0\) the remaining Maxwell symbols are \(\xi\wedge B=0\), \(\iota_{\xi^\sharp}B=0\), which imply \(B=0\). The parallel-form equation similarly gives \(\xi\otimes j_2=0\). The joint symbol before the slice therefore has exactly the five gauge columns as kernel. The symbol of \(G_n^*\) kills their orthogonal complement and is injective on their span. This proves injectivity of the joint principal symbol in the slice. It does not presume ellipticity along the spacetime horizon generator. [Two full component symbol checks] [not included: `check_transverse_ellipticity.py`]

### Detecting the scale at first order

For \(n=1\) impose one more condition which removes the physical radial scale *only in the kernel test*. Let
\[
 \mathcal V(c)=\operatorname{Vol}\big(\{f=c\},c^{-1}h|_{\{f=c\}}\big).
\]
For a homogeneous perturbation of the near-horizon background its first change is \(c^n\) times its value at \(c=1\), by dilation. Use the linear functional \(b_p(u)=\delta\mathcal V(1)\), varying the level along with the fields. This is invariant under all the stationary gauges. The levels in background Gaussian-null coordinates are \(\lambda=c/\Delta^{(0)}(y)\). The graph variation, its tangential derivative, and the variation of the induced metric are analytic in \(p\) and linear in \(u\) and at most its first angular derivatives. After integration by parts this is integration against a smooth parameter-analytic coefficient on the fixed compact sphere.

This functional detects the first-order departure of the known CCLP solution for *every* regular pair. In the Calabi coordinates of Section 6 let \(D=4/\ell^2\), let \(s_*>0\) be the positive base slope, set \(T=\partial_\eta\log\Delta_2\), and write \(\rho=c\Delta_2/[3(D-s_*c)]\). Up to the positive fixed angular measure from the periods, the lapse-level volume density is
\[
 m(c)=\left(\frac\rho c\right)^{3/2}
       \sqrt{1+s_*\rho+G T^2},\qquad
 \partial_c\log m(0)=\frac{s_*}{D}\left(\frac32+
                                     \frac{\Delta_2}{6(1+GT^2)}\right)>0 .    \tag{86}
\]
Indeed \(d_\eta\rho=\rho T\,d\eta\) at fixed lapse, so the \(d\rho^2\) term contributes precisely the \(GT^2\) under the square root. For the family obtained by near-horizon dilation of the full black hole the varying level volume at \(c=1\) is its original \(\mathcal V(\epsilon)\). Equation (86) shows that its first transverse coefficient \(u_{\rm ref}\) has \(b_p(u_{\rm ref})>0\). Thus any first-order coefficient can have this functional matched by one real scale, even if its sign is negative or zero.

There is a second choice of \(b_p\) whose sign is equally explicit for **all** regular spherical STU data. Use the complex orientation of the base and put
\[
 {\cal W}(c)=c^{-2}\int_{0<f<c} \tfrac12 J\wedge J,\qquad
 b_p(u)=\delta{\cal W}(1).
 \tag{86a}
\]
The domain is the inner component adjoining the horizon. For a homogeneous normal variation write on the near-horizon base \(f=\lambda\Delta\), \(J=d\lambda\wedge z+\lambda w\), and \(\delta f=\lambda^{n+1}d\), \(\delta J=\lambda^n d\lambda\wedge z_1+\lambda^{n+1}w_1\), with angular coefficients only. The first variation of (86a) is
\[
 \delta{\cal W}(c)=c^n\int_{S^3}\Delta^{-n-2}
       \left[\frac{z_1\wedge w+z\wedge w_1}{n+2}
                         -\frac d\Delta z\wedge w\right].
 \tag{86b}
\]
Indeed the original volume density is \(\lambda\,d\lambda\wedge z\wedge w\) and the graph \(\lambda_c=c/\Delta\) moves by \(-\lambda_c^{n+1}d/\Delta\). The lower face contributes zero. This gives a parameter-analytic functional of differential order zero on the compact sphere. It vanishes on stationary coordinate changes by invariance of the integral and its moving domain.

In the model base \(J=\pm d(\rho\sigma)\), where \(\sigma=d\psi+\eta\,d\varphi\). Its positive volume is \(\rho\,d\rho\,d\mu\), with \(d\mu\) the angular measure \(|d\psi\,d\eta\,d\varphi|\) and the specified circle periods. Let \(C_I=\Delta_2+k_I>0\), \(P(\rho)=[\prod_I(C_I+3s_*\rho)]^{1/3}\), and \(D=4/\ell^2\). The inner graph has \(Q(c)=\rho_c/c=P(cQ(c))/(3D)\), with the dependence on \(\eta\) understood. Hence
\[
 Q_0=\frac{(\prod_I C_I)^{1/3}}{3D},\qquad
 {\cal W}(c)=\frac12\int_{S^3}Q(c)^2\,d\mu,\qquad
 {\cal W}'(0)=s_*\int_{S^3}Q_0^3\sum_I C_I^{-1}\,d\mu .
 \tag{86c}
\]
The last expression is strictly positive for the positive model scale at every parameter, including a repeated charge and either ordering of the spins. Under near-horizon dilation the normalized sublevel volume at \(c=1\) becomes \({\cal W}(\epsilon)\) in the original solution. Thus (86c) evaluates \(b_p(u_{\rm ref})\) and gives the signed first-order scale of any matching germ by a ratio. Either normalization works in the minimal proof. In the STU proof we use (86a). [Calabi base and time normalization, §§3–4](https://arxiv.org/abs/2311.06124) · [Sublevel-volume checks](verify/solution/check_synchronized_jets.py)

With both primitive spherical angles of period \(2\pi\), \(d\mu=2|d\eta\,d\phi^1\,d\phi^2|/(ab)\). Since \(Q_0^3\sum C_I^{-1}=(\Delta_2^2+c_1)/(9D^3)\) with \(c_1=-\sum k_I^2/6\), the explicit slope is
\[
 {\cal W}'(0)=
 \frac{16\pi^2 s_*}{9abD^3}
 \left[\left(1-\frac{a+b}{2}\right)^2+\frac34(a-b)^2+c_1\right].
 \tag{86d}
\]
This formula uses the spherical cover. Both volumes in the scale ratio acquire the same degree factor on a quotient.

### Analytic dependence and all orders

Construct a nonnegative elliptic operator on the fixed compact sphere. Let \(T_i\) be the local rows above, including the horizon row if applicable, and let \(d_i\) be their differential orders (or fixed upper orders, using the actual principal orders just checked for the ellipticity subset). Pick a common integer \(M\ge\max_i d_i\). Use any fixed positive fiber metrics, fixed metric connections and their nonnegative rough Laplacians \(\Delta_i\) on the row bundles. Put
\[
 A_n(p)=\sum_i T_i^*(1+\Delta_i)^{M-d_i}T_i
           +\boldsymbol1_{n=1} b_p^*b_p.                                     \tag{87}
\]
This self-adjoint operator has order \(2M\), elliptic by the injective symbol just proved: the principal quadratic form is a sum of the squared row symbols weighted by positive powers of the angular covector norm. The last summand is smoothing of finite rank. Its kernel consists exactly of smooth triples satisfying all rows and, at order one, the zero scale functional. In these fixed Sobolev spaces \(A_n(p):H^{2M}\to L^2\) is an analytic family of Fredholm operators of index zero by compact ellipticity and self-adjointness. In particular, higher-order scalar curvature rows may be included without forfeiting the lower-order Einstein, Maxwell, and parallel-form symbol control.

Take a diagonal pair \((1/C,1/C)\) with \(C\notin\mathcal E\), whose existence follows from (84). The kernel in (87) is zero there **for every \(n\)**. Indeed its elements are smooth homogeneous horizon perturbations obeying all identities used in the linear cone proof of Section 18. For \(n>1\) all are coordinate variations and the slice removes them. At \(n=1\) the sole other direction changes the radial scale, removed by (86). This argument concerns the actual overdetermined supersymmetric rows, not the larger kernel of vacuum or unconstrained Einstein–Maxwell perturbations.

Define \(\mathcal Z_n=\{p:\ker A_n(p)\ne0\}\). It is a closed real-analytic subset in the parameter domain. To see this locally at a singular point, split off the finite-dimensional kernel and cokernel in the fixed domain and range. On the complementary subspaces the operator is invertible and stays so analytically in a small neighbourhood by the inverse series. The Schur complement on the two finite-dimensional spaces is a square analytic matrix, whose determinant vanishes exactly on \(\mathcal Z_n\) there. At an invertible point the set is locally empty. If such a local zero set contained an open ball, analytic identity and overlapping neighbourhoods would propagate noninvertibility along paths in the connected parameter domain. The diagonal point excludes this. Thus \(\mathcal Z_n\) is proper, nowhere dense and of planar measure zero (a nonidentically zero real-analytic function has a measure-zero zero set). This proves the assertions about \(\mathcal Z=\bigcup_{n\ge1}\mathcal Z_n\). It is harmless to include the sets with the two axis labels exchanged.

For a fixed pair off \(\mathcal Z\), compare as in Section 18. At first order subtract \(b_p(u)u_{\rm ref}/b_p(u_{\rm ref})\). The remaining homogeneous solution is a coordinate change by the slice and invertibility. Choose the exact reference with this real radial scale. One explicit construction is to take the near-horizon dilations of the known CCLP fields, including the zero-scale limit. Its ingoing metric and inverse are analytic through the regular horizon and the field strengths are analytic after removal of the radial gauge pole. Thus the normalized metric, field strength, lapse and spatial form extend analytically in the signed dilation parameter near zero on a local collar. On any finite real signed scale the germ is obtained by shrinking the collar. The local timelike identities continue in that parameter from positive values with positive lapse on a sufficiently small exterior collar; equivalently these are the signed radial models of Section 6. This permits the first coefficient to have either sign before using infinity. [Kunduri, Lucietti and Reall, horizon extension in §2.7, including the minimal truncation](https://arxiv.org/abs/hep-th/0601156)

At each higher order the nonlinear difference, once earlier orders agree, solves exactly the homogeneous physical rows, and \(\ker A_n=0\) makes it a stationary gauge. The induction (85) and the analytic normal-coordinate argument of Section 18 apply without any assumed rotational action on the exterior. They give the claimed jet agreement and, under horizon analyticity, a field-preserving model germ. Section 6 then proves timelikeness, fixes the covering and selects the positive-scale CCLP exterior from the global hypotheses. This proves Theorem 18. The argument gives no criterion deciding membership in each unequal-spin exceptional subset without a further spectral calculation.

There is an explicit stress test on these exceptional sets. The data \((a,b)=(5/17,8/17)\) of (44) [not included] lie in \(\mathcal Z_{2k+1}\) for every \(k\ge1\). Indeed freeze the first nonzero dilation coefficient of its mode \((12k,k)\) about the corresponding exact CCLP reference. In the logarithmic coframe the leading \(\alpha_k\) has weight \(2k\) by (48) [not included], and \(V^\flat\) has near-horizon weight one. Thus its metric and field variation has weight \(2k+1\); the higher quadratic term is of strictly higher weight. Equivalently work directly on the exact cone using the leading holomorphic monomial in (44) [not included]. Its phase is unchanged by the ingoing shift since \(12k k_1+k k_2=0\). The variation has fixed base and nonzero time curvature \(d\alpha_k\), and is not pure gauge. If it were, its homogeneous gauge vector could be chosen as in (85). Its spatial component would be a Killing field of the near-horizon cone with base norm \(O(\rho^{2k+1+1/2})\) at its tip. In the chart (46) [not included] the angular change is a torus translation with logarithmic radial derivative, hence preserves this uniform norm bound in the cone logarithmic frame. Smooth changes to affine radius have bounded leading factors on the compact section. Along a cone ray each component of a Killing field in a parallel frame is affine in radial arclength \(2\sqrt\rho\), by the Jacobi equation. The bound forces every component to vanish. A remaining stationary time shift cannot change \(d\omega\). This supplies a nonzero gauge class in each of these infinitely many transverse kernels, also in the equal-field STU embedding. It is a local check on the exceptional-set conclusion; these exact deformations fail the specified boundary tests.

*[Omitted from this document: SD lines 1676–1742 (SD §20).]*

*[SD lines 1743–1814: §21 (Claim A)]*

## 21. A fixed Gaussian-null comparison and radial uniqueness

**Theorem 20.** Take spherical data for which the all-order model comparison of Theorems 17, 18 or 19 holds. Fix any smooth stationary Gaussian-null chart system of the physical horizon on its spherical cover, with the given generator \(V\) and the affine parameter \(\lambda\) increasing outwards. There is **one** smooth choice of cut and Gaussian-null coordinates for the signed-scale model such that the difference of the full fields is flat along the whole horizon in these fixed coordinates. Only the choice of cut at first order is required. For every smooth solution the scale can be read from (86a)–(86d).

A sufficient condition for an actual isometry on a collar is the following one-sided regularity condition. On a set of positive three-dimensional measure in the horizon section, assume the components of the physical metric along each of the corresponding **transverse null geodesics** belong to a radial quasianalytic class as specified below. In STU impose the same condition on **one** of the scalar fields, with the same set of initial points. For equal-field STU near-horizon data the metric condition alone suffices. All other fields may be smooth. In particular, convergence to the functions of their one-variable Taylor series in affine radius on such a set suffices. No angular analyticity or uniform radius over that set is needed. The two-ended global hypotheses of Section 6 then give the entire CCLP or KLR exterior. The angular set refers to the labels of ingoing transverse geodesics, not to points on a single null generator of the horizon.

### The one remaining cut freedom

In a Gaussian-null chart \(g_{\lambda\lambda}=g_{\lambda A}=0,\ g_{\lambda v}=1\). Suppose a homogeneous order \(n\) difference in two such charts is the gauge \(G_nY\) in (85). Using \(\gamma,\beta\) for the near-horizon coefficients, the three rows with a radial index give
\[
 \partial_\lambda Y^v=0,\qquad
 \gamma_{AB}\partial_\lambda Y^B=-\partial_A Y^v,\qquad
 \partial_\lambda Y^\lambda=-\lambda\beta_A\partial_\lambda Y^A .
 \tag{93}
\]
The second and third equations already use the first. For \(n>1\), all components of (85) therefore vanish. At order one the only freedom is
\[
 Y^v=a(y),\qquad Y^A=-\lambda\nabla_\gamma^A a,\qquad
 Y^\lambda=\tfrac12\lambda^2\beta\cdot da .
 \tag{94}
\]
This is exactly the leading effect of replacing the reference cut \(v=0\) by \(v=a(y)\) and constructing its Gaussian-null coordinates afresh. At that cut the new transverse normal with \(g(L,V)=1\) is \(L=\partial_\lambda-\nabla_\gamma a-\tfrac12|da|_\gamma^2 V\), as follows by pairing it with \(V,\partial_A+a_A V,L\). The new coordinate map starts with \(v'=v+a(y)+O(\lambda)\), \(y'=y-\lambda\nabla_\gamma a+O(\lambda^2)\), \(\lambda'=\lambda+O(\lambda^2)\). Its first coefficient under dilation must satisfy (93) because both charts are Gaussian-null. This fixes the coefficient of \(\lambda^2\) in \(\lambda'\) to the value in (94). Smoothness of \(a\) follows either from the elliptic gauge on the compact sphere or from the inhomogeneous Killing-transport argument before (85). A constant in \(a\) is a stationary translation.

First match the scale, then choose the sign of this actual reference cut change to absorb the remaining order-one difference. At each later order the homogeneous difference is pure gauge by the corresponding transverse theorem, and (93) kills it in the two fixed charts. This proves the smooth assertion without any infinite composition of diffeomorphisms. The comparison concerns the metric and the fields simultaneously. The high transverse order is measured in the weighted expansion of Section 18. Each fixed ordinary partial derivative is determined by finitely many of those coefficients. Smoothness and compactness also give uniform flatness estimates on the angular cover. [Exact gauge and finite-cut tests](verify/solution/check_synchronized_jets.py)

### From radial regularity on a measurable set to the metric on a collar

For precision it suffices that, for each initial angle in the given set, all the required one-variable functions \(g(\lambda)\) obey
\[
 \sup_{0\le\lambda\le d}|g^{(k)}(\lambda)|\ \le A B^k M_k,\qquad
 M_0=1,\quad M_k\ge k!,\quad R_k=M_k/M_{k-1}\text{ nondecreasing},\quad
 \sum_{k\ge1}R_k^{-1}=\infty .
 \tag{95}
\]
The constants, interval \(d>0\), and sequence may depend on the function and the initial angle. For instance \(M_k=k!\) works for analytic radial data, and \(R_k=k\log(e+k)\) gives a larger allowed bound. The model satisfies the analytic bound along every such geodesic even if its chosen cut \(a(y)\) is merely smooth. The model geodesic flow in regular analytic coordinates is analytic in affine parameter, initial position and initial tangent. Differentiating it once in the smooth angular labels multiplies derivatives of this analytic flow by the initial angular derivatives of the cut data. Thus the model metric components in its recut chart are still analytic in \(\lambda\) at each fixed label. Scalar pullbacks have the same property.

Here is a short one-sided proof of the implication used from (95). Subtract the analytic model and absorb the constants into \(M_k\) by rescaling the function and parameter. For a resulting flat function \(u\) with \(|u^{(k)}|\le M_k\), let \(B_u(t)=\max_{k\ge0}|u^{(k)}(t)|/(e^kM_k)\). This is continuous by the uniform tail \(e^{-k}\). Taylor's formula through derivative order \(q\), and \(M_{k+j}/M_k\le R_q^j\) for \(k+j\le q\), give
\[
 B_u(t+h)\le \max\{B_u(t),e^{-q}\}\exp(eR_q|h|)
 \quad (0\le t,t+h\le d).
 \tag{96}
\]
For \(k<q\) bound all Taylor terms up to \(q-k-1\) by \(B_u(t)\), and the order-\(q\) remainder by \(e^{-q}\) with the same exponential-series weights. For \(k\ge q\) the tail bound suffices. If \(B_u\) rose from zero to any positive value, the distances between its successive first crossings of \(e^{-q}\) and \(e^{-q+1}\) would be at least \(1/(eR_q)\). Their divergent sum cannot fit in the finite interval. Thus \(u=0\) there. Applied to the finitely many components separately, this gives equality with the model along every selected ray on some nonzero interval.

Work in one angular chart with a set of positive measure. For some \(\delta>0\) the set of labels for which equality holds throughout \([0,\delta]\) has positive measure, by taking the countable intervals \(1/j\). Such equality sets are measurable by testing rational radii. Choose a density point \(y_*\). A smooth angular function zero on a set of density one at \(y_*\) has all its derivatives zero there: a first nonzero homogeneous Taylor polynomial would be bounded away from zero on a set of angular directions of positive measure. Apply this also to every radial derivative at each fixed interior radius. Hence along the **one transverse ray** \(y=y_*,\,0<\lambda<\delta\), the two metrics, \(V\), and the one scalar when used agree to all ordinary orders in the synchronized coordinates. The interior ellipticity in Section 6 gives analytic metrics and fields in appropriate stationary coordinates. At each point of this ray, the identity on the tangent spaces intertwines all curvature derivatives and gives an actual local isometry by the normal-coordinate argument of Section 18. It intertwines \(V\) and the scalar there as well. These germs agree along the ray: it is an affinely parametrized geodesic for both metrics, and the two connection matrices along it are identical, so parallel transport preserves the identity differential.

We explain how the isometry identifies the synchronized coordinates all the way around the horizon. This is relevant when only the metric and one scalar were tested. Fix a piecewise smooth angular path from \(y_*\) and a smooth family of nearby endpoint paths. Continue the interior germ along each path at constant positive \(\lambda,v=0\). In regular charts the transport equations for the image \(z\) and derivative \(P\) of a local isometry along \(x(t)\) are
\[
 \dot z=P\dot x,\qquad
 \dot P^i{}_j=P^i{}_k\Gamma^k{}_{lj}(x)\dot x^l
               -\Gamma_0^i{}_{ab}(z)\dot z^aP^b{}_j .
 \tag{97}
\]
At \(\lambda=0\) the identity \(z=x,\ P=1\) solves these equations along the whole path, since the synchronized metric jets coincide along the horizon. Smooth ODE dependence and finitely many regular charts give transport on the entire path for sufficiently small \(\lambda\), with image and derivative in a compact regular neighbourhood. For each fixed positive \(\lambda\) this transport is continuation by actual isometry germs. At a potential stopping point, equality of the curvature derivatives and the derivatives of the compared fields passes to the limiting frames. The source is timelike, and the model is analytic even at its horizon. The matching metric and \(V\) also make the image timelike. The analytic normal-coordinate construction at the limit supplies the next germ. For nearby paths and nearby positive \(\lambda\) the endpoint maps locally agree with this continued germ: cover any one fixed path by finitely many overlapping interior normal balls and continue the neighbouring paths through the same balls. Consequently the endpoint map has differential \(P\) and is an isometry on its open domain.

As \(\lambda\downarrow0\), equation (97) gives the identity position and derivative at every one of these endpoints. For each fixed endpoint label the radial line is again an affine geodesic. Its image has the specified initial position and tangent \(\partial_\lambda\) at the model cut, so uniqueness of the regular geodesic initial-value problem makes its image the same coordinate line, with the same parameter. Preservation of \(V\) extends this to the time coordinate. A finite collection of endpoint neighbourhoods covers the compact sphere. Thus the two metrics agree in the fixed comparison throughout a collar, and so does the scalar if tested. This step uses smoothness of both spacetime connections at the horizon. It does not use analyticity of the physical connection there.

### Recovering the remaining matter from smoothness

The metric and \(V\) now give equality of \(f,h,\theta\). The Kähler forms are parallel for this common \(h\). Their difference is flat along the horizon, so its \(h\)-norm tends to zero: \(h/f\) is uniformly regular in the logarithmic Gaussian-null coframe, and a power of \(f^{-1}\) preserves flatness. Its parallel norm is constant. Thus \(J=J_0\). In minimal theory (33) [not included], including the Ricci-form expression for \(G^+\), gives \(F=F_0\).

In STU the scalar-curvature relation before (51) [not included] fixes \(\sum_I(X^I)^{-1}\) from \(f,R\) in the standard gauging, since \(X_I=1/(3X^I)\). The product of the three inverses is one. Given agreement of \(X^1\), these facts determine the two remaining inverses as an unordered pair by their sum and product. For the model their difference has constant sign when \(k_2\ne k_3\), since the two factors \(C_I+3s_*\rho\) differ by \(k_2-k_3\). Their horizon labels therefore select them uniquely. If \(k_2=k_3\) the root is repeated everywhere. A permutation gives the same argument if a different scalar was tested. For \(k_I=0\) for all \(I\), the sum equals three and equality in the arithmetic-geometric mean inequality already fixes all three scalars to one.

It remains to identify three smooth magnetic fields on this collar without boundary conditions. Their differences \(\Xi^I={\cal B}^I-{\cal B}^I_0\) are closed and primitive of type \((1,1)\), hence anti-self-dual in the complex orientation by Section 11 [not included]. They are flat since the original spacetime fields agree to all orders in the synchronized coordinates. In fact \(\Xi^I={\bf F}^I-{\bf F}^I_0\) on the common geometry with its matched scalars. Four-dimensional Hodge duality on two-forms is conformally invariant. In the model set \(dt=d\rho/(\rho\sqrt{1+s_*\rho})\). Here \(t\) is a logarithmic radial variable confined to this argument. The conformal base \(h/\rho=dt^2+m(t)\) has \(m(t)=(1+s_*\rho)\sigma^2+d\eta^2/G+G\,d\varphi^2\), a smooth family of metrics on \(S^3\). In smooth angular charts \(m\) tends to a positive metric and \(\partial_t m=O(e^t)\) with all fixed angular derivatives as \(t\to-\infty\). The flatness estimate is intrinsic: \(\rho,f,\lambda\) are uniformly comparable on the model collar and \(h/\rho\) is uniformly equivalent to \(h/f\). No agreement of singular model and physical angle coordinates is needed for the norm bound.

Write \(b(t)\) for a tangential restriction of \(\Xi^I\). The radial component is \(\pm *_m b\) by duality, with a fixed sign, and closedness gives \(d_S b=0,\ b_t=A(t)b,\ A=\pm d_S *_m\). The operator \(A\) is symmetric on two-forms in the \(m(t)\) inner product, by integration by parts on the closed three-manifold. On closed forms \(\|\nabla b\|\le C(\|Ab\|+\|b\|)\) by the integrated Weitzenböck formula since \(\|d_m^*b\|=\|Ab\|\) and the curvature of \(m(t)\) is bounded. Consequently \(\|A'b\|\le C e^t(\|Ab\|+\|b\|)\), and the derivative of the inner product is \(O(e^t)\) in its own norm. Wherever \(\|b\|\ne0\), put \(N=\langle Ab,b\rangle/\|b\|^2,\ S=\|(A-N)b\|/\|b\|\). Differentiation gives
\[
 N'\ge 2S^2-C e^t(1+|N|+S)\ge -C' e^t(1+|N|),\qquad
 (\log\|b\|)'=N+O(e^t).
 \tag{98}
\]
Here the two \(b_t\) terms produce \(2S^2\); differentiating \(A\) and both metric pairings gives the error bound using \(\|Ab\|/\|b\|\le S+|N|\). On a component ending at any point with \(\|b\|>0\), backward integration of the first inequality bounds its positive part \(N_+\) by a finite constant since \(\int_{-\infty}^{t_0}e^t\,dt<\infty\). The second then bounds \(\|b(t)\|\) below by a positive constant times \(e^{K t}\) toward the left. The component can neither begin at a finite zero nor extend to \(-\infty\) with the known \(O(e^{jt})\) bounds for every \(j\). Thus each \(\Xi^I\) vanishes. This also proves unique continuation from a flat inner end for closed forms of either duality on any such compact cylindrical collar with these bounds on \(m,m_t\). It is a first-order matter argument on a **matched base**. The coupled Einstein and scalar equations of an unknown smooth base have additional terms. The propagation theorem in Section 6 now applies to the full field-preserving collar. [STU timelike field decomposition](https://arxiv.org/abs/2311.06124) · [Frequency-identity test](verify/solution/check_synchronized_jets.py)
*[SD lines 1816–1997: §22 (Claim A)]*

## 22. Smooth continuation from spherical horizon jets

**Theorem 21 (smooth spherical comparison).** Let two smooth stationary supersymmetric solutions in the theory under consideration have the same regular spherical minimal or STU near-horizon solution. Work on its spherical angular cover. Suppose in one pair of stationary Gaussian-null charts with the same horizon coordinates and generator their bosonic fields agree to all transverse orders. Then they agree on a full exterior collar in these charts. In particular **ordinary smoothness suffices in the global conclusions of Theorems 17(2), 18 and 19 [Theorem 19 not included] at their nonexceptional data**. The fixed comparison needed here was proved in (93)–(94). For the global identification use the causal two-ended hypotheses of Section 6. The continuation assertion itself includes exceptional parameters whenever the matching of all orders is given.

For *every* homogeneous equal-field spherical horizon, including resonant sizes, smoothness also gives an actual compatible Hopf rotation on the lifted collar in both theories. The proof of this last assertion is given after the continuation estimate. None of the angular spectral decompositions below requires either exterior to preserve the horizon torus.

### Curvature equations and radial transport

Use \(r=\lambda\), \(s=\log r\) in the Gaussian-null comparison. The stationary logarithmic frame is \(X_-=r\partial_r,\ X_+=r^{-1}\partial_v,\ X_a\) for a smooth frame on \(S^3\) independent of \(r,v\). All stationary component functions have \(X_+=0\) acting on them. The leading metric in the dual frame is nondegenerate and its stationary inverse is positive definite since the spherical data have \(\Delta^{(0)}>0\). The coefficients and their fixed \(s\) and angular derivatives tend to the near-horizon coefficients with error \(O(e^s)\). This follows directly from the smooth Gaussian-null expansion. The same holds for the Maxwell fields and scalars, by their regular near-horizon dilation. Powers of \(r^{-1}\) preserve flatness of a difference.

For each metric, also use an internal null frame. Parallel transport \(\partial_r,V\), and a common orthonormal horizon triad along the affine \(r\)-geodesics from the cut. Multiply the first transported vector by \(r\), the second by \(r^{-1}\) and the other three by one. The first vector is exactly \(X_-\). Inner products in this internal frame are constant. Let \(e_i\) be the internal components of \(X_i\), and \(A_i\) its connection matrix along \(X_i\) acting on internal vectors. Then \(e_-\) is the constant first basis vector and \(A_-\) is the constant diagonal matrix of frame weights \(1,-1,0,0,0\). These variables, and components of physical tensors in the internal frame, have the same \(O(e^s)\) convergence just stated. One way to verify this even for the \(r^{-1}\) vector is to pull back the smooth metric by \(D_\epsilon\) on \(0\le r\le 1\). Its Gaussian-null coefficients there extend smoothly to \(\epsilon=0\). Parallel transport with the common normalized horizon frame depends smoothly on these coefficients and on the initial triad. At \(r=1\) the scaled physical frame at \(r=\epsilon\) is precisely this transported frame after pullback, since \(D_\epsilon\) multiplies the two initial null vectors by reciprocal constants. Fixed tensor derivatives are computed from the same metric and transported frames. This proves bounded convergence with all fixed derivatives and flat agreement of the differences. The frames are stationary by construction.

Write \(\phi\) for two scalar coordinates \(\log X^I\) in STU and suppress scalar rows in minimal theory. The trace-reversed Einstein, Maxwell and scalar equations have the form
\[
 {\rm Ric}=H_0(\phi,\nabla\phi,F),\quad
 dF=0,\quad d_g^* F=H_1(\phi,\nabla\phi,F),\quad
 \Box_g\phi=H_2(\phi,\nabla\phi,F).
 \tag{99}
\]
The \(H_i\) are smooth algebraic contractions in an internal frame with constant metric on the physical scalar cone. In particular the Maxwell row follows after inverting its positive kinetic matrix. Its source includes both \(\nabla\phi\,F\) and the dual of a Chern–Simons quadratic in \(F\). [STU bosonic equations, §§2–3](https://arxiv.org/abs/hep-th/0401129)

Use the tensor list \(W_{\rm phys}=({\rm Riem},F,\nabla F,\phi,\nabla\phi,\nabla^2\phi)\). Every tensor on this list has a covariant wave equation with right side involving the list and at most **one** covariant derivative of it. Here are the derivative counts. The second Bianchi identity and its contraction give \(\Box{\rm Riem}\) as contractions of \({\rm Riem}^2\) and second derivatives of Ricci. Differentiating \(H_0\) twice uses at most \(\nabla^2F,\nabla^3\phi\). The identity for \(dd^*+d^*d\) on two-forms gives \(\Box F\) from curvature times \(F\) and \(\nabla H_1\). Commuting one further derivative gives terms \(\nabla{\rm Riem}\,F,\ {\rm Riem}\,\nabla F,\ \nabla^2H_1\), of the required orders. Commuting one or two derivatives in the scalar wave equation gives derivatives through \(\nabla^2H_2\), curvature times the scalar derivatives, and \(\nabla{\rm Riem}\,\nabla\phi\). These use no higher derivative of the list. Covariant differentiations of metric contractions create no derivatives of the metric. This prolongation and a radial parallel frame have a precedent in the pointwise Riemannian Einstein–scalar continuation argument of Wong and Yu. We use the stationary cylinder estimates proved below for the degenerate horizon. [Wong and Yu, §§1, 3–4](https://arxiv.org/abs/0904.0465)

Write \(W\) for the difference of the tensor lists in the two internal frames and \(U\) for the differences of \(e_i,A_i\), \(i\ne-\). The radial transport of \(U\) costs no angular derivatives. In fact the torsion and curvature equations are
\[
 \begin{split}
 X_-e_i&= -A_-e_i+A_i e_-+e_{[X_-,X_i]},\\
 X_-A_i&= -[A_-,A_i]+A_{[X_-,X_i]}+
                             {\rm Riem}(X_-,X_i).
 \end{split} \tag{100}
\]
Both missing derivative terms \(X_i e_-,X_i A_-\) vanish. The brackets are zero or \(-X_+\), and the last curvature endomorphism is obtained algebraically from the internal curvature tensor and \(e\). In the wave equations for the component list, passing from covariant derivatives to the \(X_i\) uses only \(e,A\) and their first derivatives in the lower-order terms. In particular, a first derivative of \(A\) multiplying a background tensor is allowed. Subtract the two equations keeping the scalar principal operator of the first metric on the left. The difference of its principal coefficients multiplies a bounded second derivative of the second list. Applying the ordinary mean-value formula to the other smooth coefficient functions gives a **linear system for the differences**, with coefficients depending on the two given solutions. Its wave rows have scalar principal symbol on every component, and their right sides have order at most one in \(W,U\). Its transport rows have order zero on the right. The coefficient limits are those of linearization at the common near-horizon fields. They are invariant under the intrinsic horizon torus. Coefficient errors and their fixed derivatives are \(O(e^s)\) since the two fields share that smooth limit.

### The stationary cone in product coordinates

Only for estimates, change the cylinder coordinates using the **exact model near-horizon base**. In both theories this base is
\[
 h_0=\rho\,(dt^2+m),\qquad t=\log\rho,\qquad
 m=(d\psi+\eta\,d\varphi)^2+\frac{d\eta^2}{G}+G\,d\varphi^2,\quad
 G=(1-\eta^2)\Delta_1(\eta).
 \tag{101}
\]
It is (45) [not included] with base slope zero, with the specified positive \(\Delta_1\) for general \(a,b\). The stationary spacetime principal quadratic form is \(f_0 h_0^{-1}\). Multiplication by the positive smooth angular factor \(\rho/f_0\) gives the inverse of the product cylinder in (101). The quotient generator of Gaussian-null dilation \(X_-\) becomes \(\partial_t+K\) for a **constant torus generator** \(K\). To check this, the exact near-horizon limit of the moment formulas is \(\rho=r\ell\kappa/(4\hat H^{1/3}),\ \eta=\hat\eta\), with \(\hat H=\Delta_2^3\) in minimal theory. Therefore \(X_-\rho=\rho,\ X_-\eta=0\). Both \(X_-\) and \(\partial_t\) have Lie derivative \(h_0\) on the base and commute with the primitive axial fields. Their difference is a Killing field tangent to the torus orbits. In (101) the mixed orbit and transverse Killing equations force its translation coefficients to be constant on the principal region, hence globally. This includes the case of equal spins. In particular the time-dependent angle change in these estimates is just a torus translation linear in \(t\) after a fixed smooth identification of angular sections. The latter can be made at \(\rho=1\) on the exact cone, a regular compact lapse-comparable graph. The relation \(t-s\) is a smooth bounded torus-invariant function. All fixed derivative bounds are preserved by the change since the translating group is compact. [Calabi near-horizon coordinates and base, §§3–4](https://arxiv.org/abs/2311.06124) · [Minimal moment formulas, §§2.4 and 3](https://arxiv.org/abs/2208.00896)

Here are details about components in this change of coordinates. Identify the model sphere with the usual \(S^3\subset\mathbb C^2\) carrying the two phase rotations. The global left-invariant frame of \(SU(2)=S^3\) transforms by constant orthogonal matrices under this torus: in the group description these are left and right diagonal translations, and only right translations rotate the frame. A \(\gamma\)-orthonormal horizon triad with the same transformation law is obtained by the positive inverse square root of \(\gamma\) relative to the round metric. Transport is natural for the limiting geometry, so all tensor and connection differences have a finite-dimensional component representation under the *limiting* torus. For the connection differences the possible inhomogeneous term in a constant frame rotation is zero. Under the \(t\)-dependent torus translation, rotate the component vectors by this same representation. This keeps the limiting system independent of \(t\); differentiating the rotation adds constant zeroth-order matrices. Equivalently, the translation acts on full sections and commutes with equivariant limiting operators. Bundle frames on the compact graph \(\rho=1\) can first be carried to the usual sphere by its smooth equivariant identification. For a fixed torus character, each resulting scalar component has one of finitely many fixed shifts of that character. The coefficient transformation is used equally on nonsymmetric differences, for which it is a bounded smooth change with bounded inverse and derivatives.

Let \(D=(\partial_t,\nabla_m)\) denote product derivatives on component functions. With a fixed positive product density the subtracted system has the form
\[
 \begin{split}
 P W&=L_1(D)W+L_2(D)U,\\
 (\partial_t+K)U&=E U+H W .
 \end{split} \tag{102}
\]
Here \(P\) is in divergence form with real symmetric stationary matrix \(p=(dt^2+m)^{-1}+O(e^t)\); converting to divergence form changes only first-order terms. The \(L_i\) have order at most one, \(E,H\) are matrices of functions, and every coefficient tends in fixed \(C^k\) norms to its \(t\)-independent torus-equivariant limit with error \(O(e^t)\). Expressions such as \(O(e^t)\) on the cylinder include any fixed number of product derivatives. The fields \(W,U\) and those derivatives are \(O(e^{jt})\) for every \(j\). The next two estimates show they vanish.

### A resolvent estimate on the limiting cylinder

Denote by \({\cal L}_0\) the pair of left sides minus right sides of (102) with their limiting coefficients. Its first principal part is \(\partial_t^2+\Delta_m\), where \(\Delta_m\) is nonpositive. Write \(\|u\|_{j,\tau,w}=\sum_{l=0}^j(1+\tau)^{j-l}\|wD^lu\|_{L^2}\) and \(\|u\|_w=\|wu\|_{L^2}\). There are weights \(\tau\to\infty\), one in each sufficiently large interval \([T,T+1]\), for which, with \(w=e^{-\tau t}\) and \((s_W,s_U)={\cal L}_0(W,U)\),
\[
 \|W\|_{2,\tau,w}+\|U\|_{1,\tau,w}
 \ \le\ \exp(C (\log(2+T))^2)\big(\|s_W\|_w+\|s_U\|_{1,\tau,w}\big).
 \tag{103}
\]
Constants may depend on the fixed near-horizon solution. The exponent strictly below one in the logarithm of the loss is important. An arbitrary analytic Fredholm resolvent bound would not give the estimate used here.

First count scalar angular eigenvalues **in a single torus character** \(k\in\mathbb Z^2\). Put \(\lambda_j=\sqrt{\operatorname{eig}_j(-\Delta_m)}\) within this character. For fixed \(R,C_0\), uniformly over \(|k|\le C_0T\),
\[
 \#\{j:|\lambda_j-T|\le R\}\ \le\ C_R\log(2+T).
 \tag{104}
\]
In the \(\psi,\varphi\) angles a primitive character has angular momenta \(q_0,q_1\), fixed real linear combinations of \(k_1,k_2\). By (101) its scalar operator on the interval, with constant measure \(d\eta\), is
\[
 -\partial_\eta(G\partial_\eta)+V_k,\qquad
 V_k=q_0^2+(q_1-\eta q_0)^2/G .
 \tag{105}
\]
Write \(q=q_0,\ p=q_1\), retain \(G=(1-\eta^2)(A+B\eta)\) with \(A>|B|\), and let \(N_k(T)\) count frequencies below \(T\). The choice of strict or non-strict inequality costs at most one in a scalar character by one-dimensional Sturm theory. We prove the uniform estimate
\[
 N_k(T)=\frac{I_k(T)}{\pi}+O(\log(2+T)),\qquad
 I_k(T)=\int_{-1}^1\frac{\sqrt{(D_T)_+}}{G}\,d\eta,\qquad
 D_T=(T^2-q^2)G-(p-q\eta)^2.                                                 \tag{105a}
\]
The constants in this counting argument are independent of \(p,q\). Use \(T\ge2\). Cut off intervals of \(\eta\)-width \(T^{-2}\) at both axes. Their arclength in \(dx=d\eta/\sqrt G\) is \(O(T^{-1})\), and their contribution to the action is at most \(T\int dx=O(1)\). Even with a free cut the number of endpoint eigenvalues below \(T^2\) is \(O(1)\). Indeed the form in arclength has both kinetic and mass density \(b=\sqrt G\) comparable to distance to the axis, and nonnegative potential. Subdivide an end into a bounded number of equal cells of length \(h\le c/T\). Impose zero at the endpoint of each cell farther from the axis. On the first cell \(|u(x)|^2\le \log(h/x)\int_0^h s|u'(s)|^2 ds\). Integration with \(x\,dx\) gives a factor \(h^2/4\). On later cells the weight ratio is bounded and the ordinary anchored Poincaré inequality suffices. Taking \(c\) small and applying min–max gives the bound. Dirichlet and free bracketing now reduce the full count, up to \(O(1)\), to the Dirichlet count on the truncated middle interval. Switching both interior endpoint conditions costs at most two by restriction of the form domain.

In \(dz=d\eta/G\) the middle interval has length \(O(\log T)\). The threshold equation is exactly \(u_{zz}+D_T u=0\). Its Dirichlet counting function equals the number of interior zeros of the left Dirichlet solution up to one, by Sturm oscillation. Where \(D_T\le1\), consecutive zeros have separation at least \(\pi\), by testing the equation between zeros and using the interval Dirichlet inequality. The corresponding action is also at most the interval length. On a piece where \(D_T\ge1\), put \(w=\sqrt{D_T}\) and lift the angle of \(u_z+iw u\) continuously. Its derivative equals \(w+(w'/2w)\sin(2\theta)\). It crosses a multiple of \(\pi\) with positive derivative at each zero. The count on the piece differs from \(\pi^{-1}\int w\,dz\) by at most \(2+(2\pi)^{-1}\int |d\log w|\). The cubic has a bounded number of monotonicity and threshold intervals and \(1\le w\le CT\) on these pieces. Constant polynomials obey the same bound directly. This proves (105a), including modes localized at either axis.

It remains to control how the action changes across a fixed-size window. Reverse the axes if necessary so \(B\ge0\). If \(T>|q|\), put \(\alpha=1-q^2/T^2\), \(\beta=q/T\). When there is any allowed interval \(D_T>0\) in the sphere it has endpoints \(l,r\in[-1,1]\), and there
\[
 D_T/T^2=(\eta-l)(r-\eta)\,C(\eta),\qquad
 C(\eta)=\beta^2+\alpha[A+B(\eta+l+r)] .                                     \tag{105b}
\]
For \(B>0\) the third root is at most \(-A/B<-1\). Indeed the polynomial is nonpositive at \(-A/B\), positive sufficiently far to its left, and nonpositive at both axes. Its two remaining roots delimit the allowed interval, allowing a root at an axis. Thus \(C=\alpha B(\eta-\text{third root})\ge\alpha(A-B)\). Vieta's formula gives the other expression in (105b), which tends uniformly to one as \(\alpha\to0\). Together these give \(C\ge c_*>0\) independently of character and threshold. For \(B=0\) one has \(C=\beta^2+\alpha A\ge\min(1,A)\). A coalesced interval has zero action. For \(\eta\) strictly inside the sphere, the positive square root in (105a) is absolutely continuous in \(T\) on compact positive intervals, with derivative \(TG/\sqrt{D_T}\) where \(D_T>0\) and zero elsewhere almost everywhere. Tonelli applied to its nonnegative increments gives a Lipschitz bound with constant
\[
 \sup_T\int_{D_T>0}\frac{T\,d\eta}{\sqrt{D_T}}
 \ \le\ c_*^{-1/2}\int_l^r\frac{d\eta}{\sqrt{(\eta-l)(r-\eta)}}=\pi/\sqrt{c_*}.
\]
The integral on an empty interval is zero, including for \(T\le|q|\). Equations (105a)–(105b) prove (104) uniformly across merging turning points. [Angular counts and action checks](verify/solution/check_angular_window.py)

Fourier transform in \(t\) after multiplying by \(e^{-\tau t}\), so \(\partial_t\) acts by \(z=\tau+i\xi\). Decompose *the limiting equations* by \(k\), keeping all component shifts. The transport row first gives
\[
 U=(z+i k(K)-E_0'(y))^{-1}(H_0 W+s_U).
 \tag{106}
\]
Here \(E_0'\) includes the bounded constant action on components, and the expression in parentheses is a multiplication matrix. Its inverse and its first angular derivative are \(O(1/\Re z)\) uniformly in \(k,\Im z\) for \(\Re z\) large. Substitution gives a holomorphic family of wave operators
\[
 {\cal P}_k(z)=z^2+\Delta_m+B_k(z),\qquad
 \|B_k(z)w\|\le C\big[(1+|z|)\|w\|+\|\nabla_m w\|\big] .
 \tag{107}
\]
The corrected source obeys the bound \(\|s_W\|+C[\|\nabla_m s_U\|+(1+|z|)\|s_U\|]/\Re z\). All component derivatives here are on scalar functions in the fixed global frame. The principal operator is diagonal on components, even though their characters can be shifted.

For an eigenfrequency \(\lambda\ge0\), the unperturbed denominator is \((z-\lambda)(z+\lambda)\) with \(|z+\lambda|\ge c(|z|+\lambda)\) for \(\Re z>0\). Thus away from \(|\Im z|<B_*\), for a sufficiently large fixed \(B_*\), the bound in (107) times the unperturbed inverse has norm less than \(1/2\). The same holds for \(|k|>C_0T\), \(\Re z\in[T,T+1]\), \(|\Im z|\le B_*\), by taking \(C_0\) large. Indeed bounded lengths of the two primitive generators give \(\lambda\ge c|k|-C\) on the shifted characters. In these cases the inverse from \(L^2\) to the norm with weights \((1+|z|+\lambda)^2\) costs at most a polynomial in \(T\), uniformly even as \(|\Im z|\) grows.

For \(|k|\le C_0T\), keep a fixed large disk centered at \(z_a=T+iB_*\), chosen so that \(\Re z\in[T,T+1],|\Im z|\le B_*\) lies in its inner quarter. Increase the fixed \(R\) in (104) so on this disk the complement \(Q\) of the spectral projector \(\Pi\) onto \(|\lambda-T|\le R\) has \(|z-\lambda|\) larger than the constant in (107) by a sufficient factor. The inverse of \(Q{\cal P}_kQ\) on \(Q\) then exists by the same inverse series. Its bound into the weighted first Sobolev norm is uniform, and into the second is \(O(1+T)\). Here and below the scalar spectral second Sobolev norm controls two angular derivatives by the integrated Bochner formula on the fixed smooth sphere. The rank \(d\) of \(\Pi\) is at most \(C\log(2+T)\) since the number of components and shifts is fixed. If \(d=0\) the complement already suffices.

Take the Schur complement on \(\Pi\) and divide it by \(T\), obtaining a \(d\times d\) holomorphic matrix \(M_k(z)\). Its norm on the disk is bounded by a fixed constant. Indeed \(\|\Pi{\cal P}_k\Pi\|=O(T)\), \(\|Q B_k\Pi\|=O(T)\), and \(\|\Pi B_k Q(Q{\cal P}_kQ)^{-1}\|=O(1)\). At \(z_a\) the full inverse exists with \(L^2\)-operator norm \(O(1/T)\) by the large imaginary-part bound. Its \(\Pi\)-compression is the inverse of the unnormalized complement, giving \(\|M_k(z_a)^{-1}\|=O(1)\). Consequently \(|\det M_k|\le C^d\) throughout the disk and \(|\det M_k(z_a)|\ge C^{-d}\).

For clarity, these bounds give both a zero count and a lower determinant estimate. Divide the determinant by \(C^d\) so it is bounded by one. Jensen's formula at the center bounds the number of zeros in the inner three quarters of the disk by \(C'd\). Remove these zeros with their disk Blaschke factors. The resulting quotient is bounded by one by the maximum principle, is nonzero on that smaller disk, and still has center modulus at least \(\exp(-C''d)\). Harnack's inequality for minus the logarithm of its modulus bounds that function by \(C'''d\) on the inner quarter. At distance at least \(\delta\) from the removed zeros each Blaschke factor has modulus at least \(c\delta\) there, with fixed disk radius. This yields the lower bound \(\exp[-C d(1+|\log\delta|)]\) for \(|\det M_k|\) on the required region away from the zeros. Boundary zeros on a chosen intermediate circle can be included or the radius can be varied slightly.

There are \(O(T^2)\) relevant torus weights. Discard intervals of radius \(T^{-4}\) about the **real parts** of all their removed zeros. By (104) the total discarded length is \(O(T^{-4}T^2\log(2+T))=o(1)\). Choose \(\tau\in[T,T+1]\) outside those intervals. The determinant bound controls the inverse matrix by its smallest singular value, using \(\|M_k\|\le C\). The Schur inverse, (106), and the estimates away from the disk now cost at most \(\exp(C (\log(2+T))^2)\) in the full weighted second norm of \(W\) and first norm of \(U\), with a first norm allowed on the transport source. Taking the orthogonal sum over characters and using Plancherel in \(t\) gives (103). For instance the norm with multiplier \((1+\lambda+|\tau+i\xi|)^2\) is equivalent to the indicated weighted product Sobolev norm because \(|\tau+i\xi|\asymp\tau+|\xi|\). This proves the limiting estimate without assuming that the indicial pencil is self-adjoint or has real roots.

A near-pole control uses an exact eigenvalue of (105). For \(k_1,k_2\ge0,\ q>0\), the regular ground state solves \(G u'=(p-q\eta)u\). It has the two smooth polar orders and no interior zero, and substitution gives \(\lambda^2=q^2+q\). On three copies of that eigenspace add \(zN\), with \(N\) a size-three unit Jordan nilpotent, to the scalar wave pencil. The largest-pole entry of the inverse of \([(z^2-\lambda^2){\bf1}+zN]/\lambda\) at \(z=\lambda+\delta\) has magnitude \(\lambda |z|^2/|z^2-\lambda^2|^3\). At \(\delta=\lambda^{-4}\) it grows as \((8\delta^3)^{-1}\). Thus a bounded inverse test away from the real axis cannot substitute for the determinant argument. On the unequal-spin sphere of §10 [not included], two finite-element resolutions and an independent Jacobi basis gave identical counts at 84 thresholds, including near coalescence and the axes. The largest observed \(|N-I/\pi|\) was below \(0.494\). The three near-pole tests use an artificial lower-order coupling and an exact physical angular eigenvalue. [Reproduction and parameters](verify/solution/check_angular_window.py)

### Joining the two radial estimates

Put \(R_\tau=\tau^{11/12}\), \(\alpha=21/22\) and use, for negative \(t\),
\[
 \varphi(t)=-t-(-t)^\alpha,\quad \eta_*(t)=\varphi''(t)>0,\qquad
 w_i=\exp[\tau(-t-R_\tau^\alpha)],\quad w_o=\exp[\tau\varphi(t)] .
 \tag{108}
\]
Choose a fixed \(t_0<0\) sufficiently far into the collar that \(-\varphi'\ge1/2\), and \(e^t/\eta_*(t)\) is sufficiently small for \(t<t_0\). On \(t\le-3R_\tau/4\), estimate (103) works for the **actual** system (102) with \(w_i\) and at most twice its right-side constant. Indeed the coefficient error contributes at most \(C e^{-3R_\tau/4}(\|W\|_{2,\tau,w_i}+\|U\|_{1,\tau,w_i})\) in the wave-source \(L^2\) and transport-source first norm. Taking one derivative of the transport error uses no second derivative of either unknown. The product of this bound's coefficient with \(\exp(C(\log(2+\tau))^2)\) tends to zero. The constant shift of the inner logarithmic weight leaves (103) invariant.

For completeness, on \(-5R_\tau/4\le t\le t_0\) there is the outer estimate
\[
 \|W\|_{1,\tau,w_o}+\|U\|_{1,\tau,w_o}
 \le C\big(\|s_W\|_{w_o}+\|s_U\|_{1,\tau,w_o}\big)
 \tag{109}
\]
for compactly supported test fields, now with \(s_W,s_U\) the residuals of (102). Here \(\tau\eta_*(t)\gtrsim \tau^{1-(11/12)(2-21/22)}=\tau^{1/24}\). We give the proof so that the differentiations of the unknown metric and the limited convexity at the inner end are explicit.

On scalar components first conjugate \(P={\rm div}(p\,d)\) by \(e^{\tau\varphi}\). With \(v=e^{\tau\varphi}u\), its symmetric and skew parts in the product density are \(S=P+\tau^2 h\) and \(A=-\tau(2Z+{\rm div}Z)\), where \(Z=p\,d\varphi,\ h=p(d\varphi,d\varphi)\). Integrating by parts gives the identity
\[
 2\Re\langle Sv,Av\rangle
 =-2\tau\int ({\cal L}_Z p)(dv,d\bar v)
   +\int [2\tau^3 Z(h)-\tau P({\rm div}Z)]\,|v|^2 .
 \tag{110}
\]
For the exact product its first term is \(4\tau\int\eta_*|\partial_t v|^2\), and the potential term is \(4\tau^3(\varphi')^2\eta_*-\tau\varphi''''\). The error in these two expressions is bounded in absolute value by \(C\tau\int e^t|Dv|^2+C(\tau^3+\tau)\int e^t |v|^2\), since \(p-p_0\) and its first three derivatives are \(O(e^t)\). Also \(|\varphi''''|\le C\eta_*\). To control the full angular gradient, integrate \(P\) against \(\eta_*\bar v\). Positivity of \(p\) gives
\[
 c\int\eta_*|Dv|^2
 \le |\langle Sv,\eta_*v\rangle|+
       C(\tau^2+1)\int\eta_*|v|^2 ,
 \]
where \(|P\eta_*|\le C\eta_*\) controls the differentiated weight. Multiply this inequality by a small fixed multiple of \(\tau\) and use Cauchy–Schwarz on the term with \(S\). The available \(\|Sv\|^2\) in \(\|(S+A)v\|^2\) and a fraction of \(4\tau^3(\varphi')^2\eta_*\) absorb the right side. Choosing \(t_0\) so that \(C e^t\) is a smaller multiple of \(\eta_*\) absorbs the gradient error in (110). This proves
\[
 \|e^{\tau\varphi}Pu\|^2
 \ \ge\ c\int\tau\eta_* e^{2\tau\varphi} (|Du|^2+\tau^2|u|^2).
 \tag{111}
\]
The passage from \(Dv\) to \(Du\) uses bounded \(\varphi'\) and the displayed zeroth-order term. This estimate applies separately to every wave component with precisely the variable principal coefficients in (102).

The transport generator \(K\) is skew-adjoint in both \(L^2(m)\) and the first angular Sobolev norm, since its flow is isometric. The real part after conjugating \(\partial_t+K\) contains \(-\tau\varphi'\ge\tau/2\). Test against the unknown in either of these norms and absorb the bounded multiplication by \(E\). Using (102) to recover \(\partial_t U\) then gives
\[
 \tau\|U\|_{w_o}+\|DU\|_{w_o}
 \le C\big(\|W\|_{w_o}+\tau^{-1}\|\nabla_m W\|_{w_o}
                    +\|s_U\|_{w_o}+\tau^{-1}\|\nabla_m s_U\|_{w_o}\big).
 \tag{112}
\]
Inserting this in the wave equation, (111) absorbs its bounded first-order couplings since \(\inf \tau\eta_*\to\infty\) on this outer interval. This proves (109). A spatial derivative lost in estimating the transport source has already been included on the right of (103) and (109).

Use an inner cutoff equal to one at \(t\le-9R_\tau/10\) and zero at \(t\ge-4R_\tau/5\), and an outer cutoff equal to zero at \(t\le-6R_\tau/5\) and one at \(t\ge-11R_\tau/10\). Also cut off on the fixed outer strip \([t_0-1,t_0]\). Choose uniformly bounded first and second cutoff derivatives. The inner estimate can be applied down to \(t=-\infty\) by first cutting at \(-N\) and then letting \(N\to\infty\) for fixed \(\tau\), since the actual fields and their derivatives are flat. On the derivative support of each moving cutoff the other cutoff equals one. For the inner cutoff error there \(w_i/w_o\le\exp(-c\tau R_\tau^\alpha)\); for the outer cutoff error \(w_o/w_i\) has this bound. Both follow directly from (108) on the specified fractions of \(R_\tau\). The wave commutator uses at most one derivative of \(W\) and undifferentiated \(U\); differentiating the transport cutoff source uses at most one derivative of \(U\). Thus these errors, with the required factors \(1+\tau\), are controlled by the other estimate's left side. Even after the loss in (103), their coefficients tend to zero, so adding the two estimates absorbs both. The sole remaining source lies in the fixed outer strip and is bounded by \(C(1+\tau)^C \exp[\tau\sup_{[t_0-1,t_0]}\varphi]\).

For any fixed finite interval farther inward where \(\inf\varphi>\sup_{[t_0-1,t_0]}\varphi\), the outer cutoff equals one for all sufficiently large selected \(\tau\). The combined estimate on that interval forces its unweighted \(L^2\) norm of \(W,U\) to vanish upon taking \(\tau\to\infty\). Such intervals cover a whole inner collar. Equality of \(e\) identifies the metrics in the original charts, and equality of the internal matter components identifies the spacetime fields and scalars. Equality of the Kähler forms follows by parallelism and their flat difference as in Section 21. This proves the smooth continuation assertion. The special case \(W=U=0\) to finite order only does not justify the cutoff limit at \(-\infty\).

### Consequences for the exterior and for the Hopf rotation

Off the exceptional sets of (87), use (93)–(94) to compare with the signed-scale model on the spherical cover in fixed Gaussian-null coordinates. Theorem 21 makes this a true field-preserving isometry on a collar. Section 6 selects the positive scale, excludes an interior null boundary, and gives the unquotiented standard global-AdS exterior. This argument derives both rotational symmetries and separability for those horizon data from smoothness and the stated global conditions. In the homogeneous STU subfamily the restriction of the exceptional sets is again a countable union of proper analytic subsets: the subdomain \(a=b\) is connected by the same charge contraction and contains the equal-field nonresonant seed.

**One classified component is sufficient.** In the spatial-completion formulation the number of horizon components need not be prescribed, nor need one prescribe that there is only one AdS end. More precisely, permit a compact smooth spatial completion whose boundary components are regular horizons and standard conformal \(S^3\) ends, with at least one of each; keep the other stationary and causal hypotheses of Section 6. Suppose just one horizon component gives a classified collar. At every other horizon \(V^2\) tends to zero, since a causal field tangent to a null horizon is null there. The path continuation in Section 6 works unchanged with all these ends: the lapse lower bound keeps a path off every horizon, and (27) prevents finite-length escape at each conformal end. The connected small-lapse sublevel of the covered timelike component is trapped in an arbitrarily small collar of the chosen horizon, by the positive minimum on its outer face. This excludes any interior null boundary, so the timelike component is the entire connected exterior. A sequence tending to any other horizon would have lapse tending to zero outside that collar, contradicting the same sublevel assertion. The cover has finite degree \(d\) by compactness of the model small-lapse level. If there are \(b\ge1\) simply connected conformal ends, at least \(db+1\) ends lift, counting also the horizon. The model has two. This gives \(d=b=1\), and the scale selection then proceeds as before. A finite spherical quotient of the chosen horizon is likewise excluded by the degree-one identification. The compactness hypothesis here concerns the completion by the indicated sorts of ends; the argument does not presume a topology of its interior.

At any equal-spin minimal size, remove the nonzero Hopf charges at order one using the single smooth cut change (94), now applied to the physical chart. Projection commutes with the radial gauge rows of the homogeneous near-horizon background. If the lower coefficients are Hopf invariant, each higher nonzero-charge difference solves the homogeneous linear cone equations as in Section 18. It is pure gauge by Section 17 [not included], and (93) makes it zero in this fixed Gaussian-null chart for \(n>1\). The same induction holds in full STU at equal-field homogeneous near-horizon data, since (89) [not included] and the angular drift eliminate both traceless charged modes for every \(C>1\). Thus the fields and their pullbacks by any fixed Hopf rotation of the angular labels have equal jets. Choose a rotation by an irrational fraction of the period, extended by keeping \(v,r\) fixed. The smooth comparison makes it an exact isometry on a whole collar \(0<r<r_0\). All its iterates act on that same collar, so continuity under their closure gives the full circle preserving all fields. The result at resonant parameters supplies this one rotation; the second rotation and classification at every exceptional parameter remain open.

*[Omitted from this document: SD lines 1998–2184 (SD §§23–25).]*

*[SD lines 2185–2249: §26 (Claim A)]*

## 26. The supersymmetric time flow at a standard conformal end

**Theorem 25.** Let \({\cal D}\) be a connected domain of outer communications of one smooth standard global-AdS conformal end \(\mathscr I\) in either theory. The boundary is the full Einstein cylinder \(\mathbb R\times S^3\) up to conformal equivalence, with AdS radius \(\ell>0\). Assume the physical field strengths and the vacuum-limit STU scalars extend smoothly in a smooth conformal compactification. Suppose \({\cal D}\cup\mathscr I\) is globally hyperbolic as a spacetime with timelike boundary. In particular its causal diamonds are compact. Every interior point can both receive and send a timelike signal to this boundary. Suppose \({\cal D}\) adjoins a regular supersymmetric horizon with a smooth compact cross-section. The following conclusions hold for the supersymmetric Killing vector \(V\), without any exterior rotation hypothesis.

- Its flow is complete, free and proper on \({\cal D}\). On the conformal boundary, a global conformal change of cylinder coordinates puts its generator in the form \(\omega(\partial_\tau+H)\), where \(\tau\) is the time for the unit-radius round spatial sphere, \(\omega>0\), and \(H\) is a unit Hopf rotation. A change of orientation can reverse the sense of a circle.
- The spacetime field \(V\) is strictly timelike in an exterior neighbourhood of the conformal end. Its physical lapse tends to \(\ell\omega>0\), so a single constant spinor normalization sets the limiting lapse to one. A smooth \(V\)-invariant defining function exists there. The tangential boundary Maxwell sources vanish.
- For a smooth generic spherical future horizon the entire exterior is the standard model by Theorem 26, using only the globally hyperbolic conformal domain in this formulation. A match on one interior patch of the component adjoining a positive-defining-lapse future horizon also suffices.

The first two assertions require the compact horizon but place no restriction on its topology or intrinsic parameters. For example, the timelike conformal-end collar is an input to Section 28, which excludes an open null horizon collar and hence a nonresonant STU ring in the smooth causal domain. Cassani et al. already obtained the boundary null conformal Killing field and its relation to the twist in the minimal holographic setting. The global step here uses the compact horizon flux and causal diamonds to exclude the alternative boundary generator with fixed points. [Cassani et al., §§2, 4–5](https://arxiv.org/abs/1207.2181) · [Spinor bilinears in STU](https://arxiv.org/abs/hep-th/0401129)

### Boundary regularity and the Maxwell source

In geodesic defining coordinates write \(g=z^{-2}(\ell^2 dz^2+\gamma_z)\). Locally these exist for any smooth boundary representative by the characteristic construction before (122) [not included]. The Killing equation gives, before taking a boundary limit,
\[
 V^z=z\sigma(x),\qquad
 \partial_z V^i=-\ell^2 z\,\gamma_z^{ij}\partial_j\sigma,\qquad
 {\cal L}_{K}\gamma_0=2\sigma\gamma_0,\qquad K=V|_{\mathscr I}.                \tag{125}
\]
The first two equations extend the bulk field smoothly to \(z=0\). They follow from the \(zz,zi\) components, and the last equation follows on taking the leading tangential component. If \(K\) vanished identically then \(\sigma\) would vanish identically and (125) would give \(V=0\) in the collar. The smooth spinor identities \(V^2=-f^2,\ df=-X_I\iota_V{\bf F}^I\), or their minimal normalization, show that the signed \(f\) extends smoothly and finitely by local integration. Hence \(K\) is everywhere null, allowing zeros at this stage.

We record why conformal flatness with a **smooth** metric compactification enforces zero Maxwell sources here. Take \(\ell=1\) temporarily. Write \(\phi_I=\log X^I\) with \(\sum_I\phi_I=0\). The kinetic energy is \(-\tfrac12\sum(d\phi_I)^2\) and the potential term in the action is \(4\sum e^{-\phi_I}\). The constrained linear scalar equation at the vacuum is \((\Box+4)\phi_I=0\), with nonlinear sources of higher order for a smooth vacuum-limit field and smooth \({\bf F}^I\). In particular \(\phi_I=O(z)\) initially and its order-one coefficient must vanish, since the indicial expression at power \(s\) is \(s(s-4)+4=(s-2)^2\). Thus \(\phi_I=O(z^2)\). The Hodge star on a two-form is \(z^{-1}\star_{\bar g}\) for \(\bar g=z^2g\). Multiplication of the Maxwell equation \(d(Q_{IJ}\star_g{\bf F}^J)=O(1)\) by \(z^2\) at the boundary gives \(dz\wedge Q_{IJ}\star_{\bar g}{\bf F}^J=0\). The Chern–Simons term is bounded and the vacuum kinetic matrix is positive definite, so all normal Maxwell contractions vanish there. [STU action, §2](https://arxiv.org/abs/0708.3695)

Locally choose a flat representative \(\gamma_0\) of the boundary conformal structure. With \(L=\gamma'_z/2,\ H=\operatorname{tr}_{\gamma_z}L\), the tangential part of \({\rm Ric}(g)+4g\) is
\[
 {\rm Ric}(\gamma_z)-L'-HL+2L\gamma_z^{-1}L+
                         z^{-1}(3L+H\gamma_z).
\]
This follows from the Gaussian-normal curvature and the Ricci conformal change, or by differentiating the Christoffel symbols. If the first metric coefficient being tested is \(z^m B\), its term at \(z^{m-2}\) for \(1\le m\le4\) is
\[
             \tfrac m2\big[(4-m)B+(\operatorname{tr}_{\gamma_0}B)\gamma_0\big].
                                                                            \tag{126}
\]
The Einstein matter source is \(O(z^2)\): its scalar potential departure is \(O(z^4)g\) and tangential scalar gradients have product \(O(z^4)\). The coefficients at \(m=1,2,3\) consequently vanish in succession. At \(m=4\) (126) has zero trace-free part. The remaining trace-free source is a positive constant times the sum of the four-dimensional Maxwell stress tensors of the tangential field strengths, with the positive vacuum kinetic matrix. In a boundary orthonormal frame the time-time component after diagonalizing the species is a positive weighted sum of \((|E_I|^2+|B_I|^2)/2\). Thus every tangential Maxwell field vanishes. This uses ordinary smoothness through fourth metric order; a \(z^4\log z\) coefficient would contribute differently. It follows also that \(d_\partial f=0\), so \(f_\infty\) is constant.

In particular **every** nonzero polynomial deformation (116) [not included] has boundary metric conformally nonflat on every nonempty open boundary patch. Its explicit metric and field strengths are smoothly compactifiable in \(z=\rho^{-1/2}\), with a nondegenerate timelike boundary for the causal solutions of Section 23 [not included]. This follows from the model conformal metric by the smooth boundary time-covector shear, since \(\alpha|_\partial\) and its extension are smooth in \(z\) by (34) [not included]. At a principal point \(z_1z_2\ne0\) on the angular boundary sphere, its magnetic source is the restriction of the real part of a nonzero holomorphic volume form on \(\mathbb C^2\). Such a real form is symplectic and cannot vanish on a real three-plane. The principal points are dense. A conformally flat open patch would contradict (126). This applies in particular to the unequal-charge example after (118) [not included], beyond the direct Weyl-component calculation (50) [not included] for the minimal examples. [Independent spacetime and stress checks](verify/solution/check_conformal_end.py)

### The two possible boundary flows

Represent the round cylinder as the time cover of the projectivized null cone in \(\mathbb R^{2,4}\). Use \(X=(\cos\tau,\sin\tau,n)\), \(|n|=1\). Its induced metric on this section is \(-d\tau^2+g_{S^3}\). The projective actions of \(\mathfrak{so}(2,4)\) give all conformal Killing fields there. For a direct dimension check, a conformal Killing field is determined by \(K,\nabla_{[i}K_{j]},\sigma,d\sigma\) at one point. Differentiating the conformal Killing equation determines its second derivative from \(K,d\sigma\), curvature and the metric. The remaining Hessian of \(\sigma\) is \(-{\cal L}_K P\) with \(P=({\rm Ric}-R\gamma_0/6)/2\) the Schouten tensor, by the infinitesimal conformal change of \(P\). This is a linear transport system with at most 15 initial components. The 15 ambient generators act faithfully. Indeed for an ambient vector \((u,n)\) with each component unit, a vanishing projective field has vanishing time-angle component. In the skew block decomposition \(A_{--}u+A_{-+}n\) of its time-plane component, replace \(n\) by \(-n\) and vary both vectors. This first gives \(A_{--}=A_{-+}=0\). The remaining spatial skew matrix then has to annihilate each \(n\). The dimension count holds on the cover too. All the boundary flows so obtained are complete, by lifting the projective one-parameter groups.

For the generator \(A\) of \(K\), nullity is \(\langle AX,AX\rangle=0\) on the ambient null cone. A symmetric quadratic form vanishing there is a multiple of \(\langle X,X\rangle\). In fact testing \((u,\pm n)\) kills the mixed block, and the two diagonal quadratics must be opposite constants on their respective unit spheres. Thus
\[
                              A^2=-\nu\,{\rm id}.                             \tag{127}
\]
A negative \(\nu\) would give an anti-isometry up to scale, impossible in signature \((2,4)\). For \(\nu>0\), \(J=A/\sqrt\nu\) is an orthogonal complex structure. A negative unit vector and its image under \(J\) span a negative plane. Its orthogonal complement is positive and splits into two orthogonal complex lines. In this ambient orthogonal basis \(K=\omega(\partial_\tau+H)\) as in the statement, with \(\omega=\sqrt\nu\) after choosing time orientation. The ambient orthogonal coordinate change is a global conformal map that lifts to the cylinder.

For \(\nu=0\), the nonzero \(A\) has totally isotropic image and even rank, hence rank two. Every nonzero point of its image is a null vector in its kernel, so \(K\) has zeros. At such a point (125) gives \(V^i=O(z^2)\), \(V^z=z\sigma\). Causality forces \(\sigma=0\) there since the limiting physical norm would otherwise be \(\ell^2\sigma^2>0\). Consequently \(f_\infty=0\) over this entire connected end by its constancy. Moreover every boundary orbit in this case stays in a **bounded global Einstein time interval** for all flow parameters \(s\). Its ambient representative is \(X+sAX\). Its time-plane projection is an affine line or a point avoiding the origin, since a null vector with zero time-plane projection vanishes and \(1+sA\) is invertible. The unwrapped polar angle of such a line ranges through at most \(\pi\). This bound includes fixed orbits. [Ambient generator and norm checks](verify/solution/check_conformal_end.py)

### A compact horizon excludes the bounded-time branch

First prove completeness of the bulk flow. Through any interior \(p\) take a piecewise smooth timelike path from a boundary event \(b_-\) to a boundary event \(b_+\). For any prescribed finite flow-parameter interval containing zero, the boundary translates of both endpoints are compact. Choose fixed boundary events \(B_-,B_+\) chronologically before and after all the corresponding endpoint translates. Such events exist since the spatial boundary sphere has finite diameter. For as long as the whole path can be flowed inside the conformal domain, it remains a causal path in the compact diamond \(J^+(B_-)\cap J^-(B_+)\). The flow preserves causal directions also up to the boundary by (125). On this compact set the smooth vector, tangent to the timelike boundary, has a uniform local existence time. A first failure to flow any point on the compact path before the prescribed parameter endpoint is therefore impossible. This applies also backwards, giving a complete isometric action on the interior.

Under \(\nu=0\), the same **one** diamond contains the whole \(V\)-orbit of \(p\) for all real \(s\), by the bounded boundary times just proved. It remains to exclude escape of this orbit to \(\mathscr I\) within the conformal diamond. If \(f\ne0\) at any interior point, use that point and its invariant \(f\), since \(f_\infty=0\). If instead \(f\equiv0\) on the exterior, then \(\iota_V{\bf F}^I=-d(fX^I)=0\) up to the horizon, with the analogous minimal identity. The intrinsic horizon flux supplies an alternative invariant. In the conventions of Section 1 use the unit \(Z\) and \(\widetilde F=X_I\widetilde F^I\); the horizon identities give
\[
 \star_3\widetilde F=h-2\Phi Z,\qquad
 {\rm div}\, Z=2h\cdot Z-6\Phi,\qquad
 \int_S Z\cdot\star_3\widetilde F\,d\mu=\int_S\Phi\,d\mu>0 .                 \tag{128}
\]
These are the canonical horizon spinor identities, including the minimal truncation, with the standard positive gauging. In a regular Gaussian-null frame the contraction \(I=(X_I{\bf F}^I)_{\mu\nu}(X_J{\bf F}^J)^{\mu\nu}\) at this null-branch horizon is exactly the positive spatial contraction of \(\widetilde F\): all \(v\) rows vanish, and any radial row would have to pair with a \(v\) row. By (128) it is strictly positive somewhere on the horizon and thus at some exterior point \(p\). This invariant tends to zero at conformal infinity because \(g^{-1}=z^2\bar g^{-1}\) and the fields are smooth. Choose this \(p\). [Kayani, horizon flux identity and divergence of \(Z\)](https://arxiv.org/abs/2608.22509) · [STU electric contraction](https://arxiv.org/abs/hep-th/0401129)

In either case the orbit lies in the intersection of a compact conformal causal diamond with a closed nonzero invariant level missing \(\mathscr I\). This is a compact **interior** set. A globally hyperbolic spacetime is strongly causal and admits no future-inextendible causal curve imprisoned in such a set. For example, take an accumulation point and a small causally convex neighbourhood inside a flow box. The nonvanishing causal field has a local coordinate whose flow derivative is one, so the orbit cannot stay in the box forever, while arbitrarily late returns contradict causal convexity. The spinor vector is nowhere zero in the physical exterior. This contradiction excludes \(\nu=0\) for any of the compact horizons in the theorem.

In the remaining case use the globally round representative after the conformal change, so \(K\) is Killing, \(\sigma=0\), and (125) gives \(V^z=0,\ V^i=K^i\) in its geodesic collar. The second metric coefficient for a curved representative is \(\gamma_2=-\ell^2 P\). This follows by retaining \({\rm Ric}(\gamma_0)\) at \(m=2\) in (126) and restoring the factor \(\ell^{-2}\) on the radial terms. The matter has zero contribution at this order. For the unit round cylinder \(P(K,K)=\omega^2\). Thus \(g(V,V)\to-\ell^2\omega^2\), uniformly on a compact time cut. Translating a sufficiently small collar of the cut by the flow yields the end neighbourhood. The local geodesic defining functions agree on boundary overlaps by their unique boundary representative and normal geodesics. One can also rule out distant mutual returns of the translated cuts using the chronology argument below; a sufficiently short cut thickening then gives a single invariant end collar.

Finally, suppose \(p_j\to p\) and \(\Phi_{s_j}(p_j)\to q\) in the exterior. Choose \(b_-\ll p,\ q\ll b_+\) on \(\mathscr I\). For \(s_j\to+\infty\) chronology would give \(\Phi_{s_j}(b_-)\ll b_+\) for large \(j\). But its boundary time is \(\tau(b_-)+\omega s_j\), so that \(b_+\ll_{\mathscr I}\Phi_{s_j}(b_-)\) once the time gap exceeds the sphere diameter. This contradicts causality. The case \(s_j\to-\infty\) follows by reversing the argument. This proves properness; closed causal orbits are excluded by causality, proving freeness. The same bound holds for points in a compact cut thickening up to \(\mathscr I\), using earlier and later boundary events there. If distinct translated points of a time-zero slice returned arbitrarily close to its boundary cut, their translation parameters would have a bounded subsequence with limit zero by the boundary time formula. Local transversality on the compact cut excludes such returns. Each complete interior orbit is inextendible as a causal curve. A spacelike Cauchy hypersurface in the conformal domain therefore identifies its interior smoothly with the spatial quotient. The next proof uses the causal diamonds and a stationary covering of a short future horizon collar.
*[SD lines 2251–2293: §27 (Claim B)]*

## 27. Global identification without a compact spatial quotient

**Theorem 26.** Assume the globally hyperbolic conformal domain of outer communications and the smooth standard end of Theorem 25. At one smooth compact **future** horizon cut \(S\), suppose the positive lapse on the adjoining outer collar vanishes simply. Suppose any one open patch in its timelike component agrees in the metric, supersymmetric generator and bosonic fields with a patch of a signed-scale regular spherical minimal or STU model. Then the entire connected open exterior, with its angular identifications, is the standard positive-scale CCLP or KLR black hole. In particular one smooth nonexceptional spherical future horizon as in Theorems 18–21 suffices. Both rotations, global timelikeness and separability follow. The compact spatial-completion result of Section 22 also counts the components of that prescribed completion.

The proof uses small-lapse levels twice. Their connectedness on the model gives a covering by a short **physical** collar. The advanced time on that covering controls future curves even if the original isometry is specified only away from the horizon.

**Developing the model.** By Theorem 25 the smooth quotient \(B={\cal D}/\mathbb R\) exists, and there is an invariant end defining function \(z\). Write \(h\) for the timelike Kähler metric and \(B_t\) for the adjoining timelike component. The only place the forward continuation of a model isometry in Section 6 used spatial compactness was to obtain a compact physical stopping set. Here a causal diamond gives this directly. Along any compact finite model path the lapse has a lower bound \(f\ge c>0\) and the base path has finite \(h\)-length. On its physical image while defined, lift horizontally from a fixed spacetime point \(p_0\) using \(\theta=-V^\flat/f^2\). Choose a single \(T\) larger than \(\int f^{-3/2}|d b|_h\) along the entire model path. Every point \(p(u)\) of the lift lies in
\[
 J^+(\Phi_{-T}p_0)\ \cap\ J^-(\Phi_T p_0).                                  \tag{129}
\]
Indeed for a horizontal tangent \(\dot p\) projecting to \(\dot b\), the squared norm of \(\dot p+aV\) is \(f^{-1}|\dot b|_h^2-f^2a^2\). Adding stationary flow at the rate \(a=f^{-3/2}|\dot b|_h\) gives a future causal lift. Apply this first on the path and then on its reverse, using extra future flow time as needed. Horizontal lifts exist on every already developed compact subarc because the time action is a principal \(\mathbb R\) action.

The diamond (129) is compact in the conformal domain. An interior null point is excluded as a limit by \(f\ge c\). A conformal-boundary limit is excluded by finite base length and (27): in an invariant collar \(d\log z\) has bounded base norm along the compact diamond whenever \(f\ge c\). One can truncate \(\log z\) to a constant off a smaller collar. Thus the projection of the lifted path stays in a compact subset of \(B_t\). This proves the forward continuation on the whole simply connected model by the same analytic normal-ball and monodromy arguments as Section 6. In the reverse direction lengths and lapse bounds are on the explicit model, requiring no physical compactness. Its two radial endpoint estimates in Section 6 prove surjectivity and the covering property. We have obtained a covering of \(B_t\); no identification of a conformal or horizon completion has yet been used in this step.

**A covering by the physical future collar.** Let \(\pi:{\cal D}\to B\) be the orbit projection. Use a stationary Gaussian-null chart \((v,\lambda,y)\) on a neighbourhood of the compact physical cut, with \(v=0\) on its spatial section, \(\lambda>0\) outside, \(g_{v\lambda}=1\), and \(V=\partial_v\) future directed. On this collar the positive lapse satisfies \(f=\lambda\Delta(\lambda,y)\) with \(\Delta(0,y)>0\). Compactness and the implicit function theorem give a smooth function \(\lambda(c,y)\) on \([0,c_0]\times S\) with \(f=c\), \(\lambda(0,y)=0\). Use this single branch and a sufficiently small \(c_0>0\). Write \(p(c,y)\) for the corresponding point on the physical section.

Let \(U=\{0<f<c_0\}\cap B_t\). The map \(P:(0,c_0)\times S\to U\), \(P(c,y)=\pi p(c,y)\), is a local diffeomorphism because the section is transverse to \(V\). It is proper because the inverse image of a compact set is closed and lies in \([a,b]\times S\) with \(0<a\le b<c_0\), by the lapse coordinate. For each \(c\) its image on that level is open and compact. The level in \(B_t\) is connected, being the image under the surjective model covering of the model graph \(\rho=\rho_c(\eta)\) over \(S^3\) of Section 6. Thus \(P\) covers the entire \(U\), and is a finite covering there. Properness and the local diffeomorphism supply evenly covered neighbourhoods by taking disjoint inverse charts at the finite fiber and shrinking the common image.

The map \((v,c,y)\mapsto\Phi_v p(c,y)\) from \(\mathbb R\times(0,c_0)\times S\) covers \(\pi^{-1}U\). Indeed the pullback of the principal time bundle by \(P\) has the section \(p(c,y)\); translating it trivializes that pullback. Its map to the original time bundle is the pullback of a covering, hence a covering. In coordinates \((v,\lambda,y)\) the lifted metric has the physical Gaussian-null coefficients for **all** \(v\), by stationarity and completeness. This construction allows self-overlap of the flowed physical collar and finite angular monodromy. It uses no extension of the given model isometry to a horizon cut.

There is a fixed boundary event \(b_0\ll p(c,y)\) for every \(y\) and all sufficiently small positive \(c\). At a point of the cut use the future timelike vector \(V-\partial_\lambda\) pointing inwards across it. Flowing a short time backwards gives an exterior point \(x\) in the timelike past of that cut point. Some boundary event is chronologically before \(x\) by the definition of the domain. The final short timelike segment to nearby points on the exterior side can be chosen inside that side, by transversality and smoothness of the short geodesics. Compactness of the cut gives finitely many such neighbourhoods. A single earlier boundary event precedes all the selected boundary events, since the round spatial boundary has finite diameter. Shrink \(c_0\) if needed. This proves the uniform assertion in the physical domain.

**Future curves.** No future timelike curve starting in \({\cal D}_t=\pi^{-1}B_t\) can first leave this component at an interior point \(q\). At such an exit \(f\to0\) by continuity. Its final open segment therefore lies in \(\pi^{-1}U\); choose a lift of that segment to the physical covering just constructed. Then \(\lambda\to0\) uniformly with \(c\to0\). On this short collar the inverse of the Gaussian-null block metric gives
\[
 g^{-1}\big(d(v-\lambda),d(v-\lambda)\big)
        =-2+\lambda^2(\Delta^2+|\beta|_\gamma^2)<0,\qquad
                          V(v-\lambda)=1 .                                     \tag{130}
\]
Hence \(v-\lambda\) increases to the future. A lower bound at any one point on **this final segment** bounds \(v\) from below for the rest of the lift. Take \(q_j\to q\) along it, write \(q_j=\Phi_{v_j}p(c_j,y_j)\), and choose a single boundary event \(b_+\) with \(q\ll b_+\). This also gives \(q_j\ll b_+\) for large \(j\). If a subsequence \(v_j\to v_*\) is bounded, the smooth complete flow gives \(p(c_j,y_j)\to\Phi_{-v_*}q\) inside the open exterior. In the physical spacetime a subsequence of the same points tends to the compact future cut, contradicting Hausdorffness. Otherwise take \(v_j\to+\infty\). The relation \(\Phi_{v_j}b_0\ll q_j\ll b_+\) contradicts boundary chronology: the round time of \(\Phi_{v_j}b_0\) tends to \(+\infty\), so eventually \(b_+\ll_{\mathscr I}\Phi_{v_j}b_0\). This proves the claim.

From any point of \({\cal D}_t\) a future timelike curve reaches \(\mathscr I\). It must enter the connected timelike conformal collar from Theorem 25 while still in \({\cal D}_t\). The whole conformal collar is therefore in this component. Conversely each \(q\in{\cal D}\) receives a future timelike curve from \(\mathscr I\). Starting on its initial interior segment in the conformal collar and applying the same first-exit conclusion gives \(q\in{\cal D}_t\). Thus \(B=B_t\). This causal argument applies whenever the small positive lapse levels of the adjoining component are connected and there is a connected timelike collar at infinity, with the complete boundary-translating flow of Theorem 25.

**The standard end and the scale.** The covering has finite degree \(d\), since the fiber over a point of a small lapse level is closed and discrete in its compact model level. The stationary conformal collar of Section 26 projects to \(S^3\times(0,\epsilon)\) in \(B\), bounded on its inner side by a compact face. As \(z\to0\) its points cannot accumulate at an interior orbit. To see this, use representatives on a compact boundary time cut and suppose their translates converged to an interior point. The causal comparison in Theorem 25 bounds the translate times using boundary events chronologically before and after that cut and before and after the interior point. A bounded translate would instead have a boundary limit. Thus this collar is a genuine spatial end, and \(f\to\ell\omega>0\) towards it in the physical normalization.

A finite cover is proper. Its preimage of the simply connected conformal collar has \(d\) sheets, each giving an end with compact inner face: after removal of those finitely many faces each sheet is a separate component escaping compact sets. None is the model's lower end since \(f\to0\) uniformly there. The model \((0,x_*)\times S^3\), or its equivalent angular graph description in Section 6, has only one other end. Thus \(d=1\). At upper ends of the zero- and negative-scale models the lapse diverges uniformly, inconsistent with the finite conformal value. The scale is positive, and equality of the curvatures lifts to the spacetime by simple connectivity as in Section 6. This gives the full standard exterior under the stated causal assumptions.

### Continuity at exceptional horizon parameters

Normalize the supersymmetric time by its standard end so \(f_\infty=1\). Suppose solutions satisfying this theorem's causal hypotheses depend continuously in \(C^2\) for the metric and \(C^0\) for the normalized generator and matter on interior compact sets, in common identifications. Assume also continuous dependence on a regular future collar (in particular of the positive defining coefficient of the lapse) and of the regular spherical near-horizon parameters. The subset of family members with the CCLP or KLR exterior is closed relative to this parameter space. The comparison includes the bosonic fields and normalized generator. Take a metrizable family parameter space. No compactness assertion about an entire sequence of exteriors is required.

Indeed suppose model members converge to a member with regular spherical near-horizon parameter \(p\). Choose a fixed point on a short physical collar of the limit so that its positive lapse \(c\) is strictly between zero and one. Shrink the collar or take a smaller \(c\) if necessary. The same point belongs to the adjoining timelike component in all nearby family members. Under the known isometries its model images have lapse tending to \(c\). Translate them to stationary time zero. The model parameters tend to \(p\), permitting a subsequence for the finite axis and species markings. On a compact subset of the regular parameter domain the normalized model lapse tends uniformly to zero at the lower end and to one at the upper end. This follows from its explicit increasing radial expression in Section 6 at positive normalized scale. Hence the image points have a convergent subsequence on a compact interior radial band with compact angles. The derivatives of the isometries at these points have a convergent subsequence as well: use the normalized timelike vectors as time axes and convergent spatial orthonormal frames at source and target. The spatial blocks belong to the compact group \(O(4)\). On a small fixed tangent ball the two spacetime exponential maps and their first differentials converge by the geodesic and Jacobi equations, under precisely the indicated local metric bounds. The exact metric and matter identifications there pass to the limit. The resulting smooth local isometry gives a matching patch for the limit member and Theorem 26 gives its whole exterior.

It follows that every member is standard in a smooth family whose map to spherical horizon data has full rank on a dense set. The horizon map takes open sets near its full-rank points onto neighbourhoods, so members with nonexceptional horizon parameter are dense. The same conclusion holds on a connected real-analytic family parameter manifold if **only its horizon-parameter map** is real analytic and its image is contained in none of the sets \(\mathcal Z_n\) in (87). Each inverse image is then a proper real-analytic subset. Their union has dense complement by Baire's theorem. In particular, one nonexceptional member suffices for this last image hypothesis. This argument covers exceptional individuals by approximating them within the given family. It gives no approximation of an isolated unclassified solution by such a family.
*[SD lines 2295–2440: §28 (Claim A)]*

## 28. Interior null points and the exclusion of nonresonant STU rings

**Theorem 27.** In either physical theory assume the smooth conformal domain and compact future horizon of Theorem 25. The supersymmetric field is timelike on an open dense subset of full measure in the domain of outer communications. At **every** interior zero of its signed scalar \(f\), both signs occur arbitrarily nearby. The zero has finite order. More precisely, on each of the radial graphs constructed below its first nonzero Taylor polynomial is a homogeneous harmonic polynomial of positive degree in three variables for the metric at the point. The interior contains no local null hypersurface normal to \(V\). In particular a weak sign condition on \(f\) throughout the exterior implies strict timelikeness there.

Every compact STU ring in this class has constant horizon scalars and must realize the finite-order resonance (25) [not included]. In the notation of Theorem 4 [not included],
\[
 \frac{(\sum_I X^I)^2}{(\sum_I X^I)^2-4\sum_{I<J}X^I X^J}
       =\frac{j(j+1)}{n(n+1)},\qquad j>n\ge1.                              \tag{131}
\]
Its signed scalar has both signs on every sufficiently small outer radial slice. Thus even a smooth ring with a null open collar is excluded, and a ring at any nonresonant scalar ratio is impossible. The resonant condition is necessary; existence at resonance is unresolved.

### A three-dimensional equation at a point of either causal type

In a small stationary chart at an interior null point take a spacelike three-disk transverse to \(V\) and a smooth transverse null normal \(L\) with \(g(V,L)=1\). For example take the disk tangent to a spacelike complement to \(V\) in \(V^\perp\) at the point and choose the other null normal there. Extend the null normal geodesics by the \(V\)-flow. With their affine parameter \(r\), stationary parameter \(v\) and angular labels \(y=(y^1,y^2,y^3)\), the metric and the spinor forms in a local gauge read
\[
 g=-f^2dv^2+2dv\,\nu+\gamma_{ab}dy^ady^b,\quad
 \nu=dr+B_a dy^a,\qquad J_i=\nu\wedge Z_i-f\star_3 Z_i.                       \tag{132}
\]
Indeed \(g_{ra}=g_{rr}=0\) along the geodesics and \(g_{rv}=1\) is their conserved Killing energy. The \(Z_i\) form an orthonormal coframe for the positive \(\gamma\) after shrinking the chart. The algebraic argument following (22) [not included] gives (132) also at \(f=0\). In the orientation of (22) [not included], \(\star_5 J_i=-\nu\wedge\star_3 Z_i+f^2 dv\wedge\star_3 Z_i-fdv\wedge\nu\wedge Z_i\). Only the metric, \(V\) and \(f\) need to be stationary in the argument on \(v=0\). [Gutowski and Reall, spinor identities in §2](https://arxiv.org/abs/hep-th/0401129) · [Kunduri and Lucietti, §3](https://arxiv.org/abs/0708.3695)

Center the labels at \(y=0\). On \(v=0\) construct a graph \(r=r(y)\) through the chosen point by horizontal lifting of the straight rays in \(y\) for the one-form \(\nu\). In detail solve \(r'(s)=-y^a B_a(r(s),sy)\) from \(s=0\) to \(1\) with the chosen initial \(r\). The graph is smooth, depends smoothly on its center, and its pulled-back \(A=dr(y)+B(r(y),y)\) satisfies \(\iota_Y A=0\) for \(Y=y^a\partial_a\). Write \(w=f(r(y),y)\) and use the pulled-back matrix \(\gamma(r(y),y)\) on the three-ball. The bilinear equations \(dJ_i=3g\epsilon_{1ij} V_I({\bf A}^I\wedge J_j+X^I\star_5 J_j)\), restricted to this graph, give
\[
                  dA=\star_\gamma dw+E(w,A),\qquad \iota_Y A=0.              \tag{133}
\]
Here \(E\) is a smooth pointwise linear map with values in two-forms, for the fixed given solution and graph. To verify the derivative terms, the left side of the spinor equation is \(dA\wedge Z_i-A\wedge dZ_i-dw\wedge\star_3 Z_i-wd\star_3Z_i\). Its right side is linear in \(A,w\) because \(J_i\) pulls back to \(A\wedge Z_i-w\star_3Z_i\) and \(\star_5J_i\) to \(-A\wedge\star_3 Z_i\). Taking the three coframe components gives (133). This reduction involves no inverse of \(f\).

**Graph continuation lemma.** If the Taylor series of \(w\) vanishes at the center of a radial graph, then \(w=A=0\) near that center. Consequently the graph and its stationary translates form a local null hypersurface normal to \(V\).

Here are the estimates proving the lemma with smooth coefficients. Make a linear change so \(\gamma(0)\) is Euclidean. Taking \(d\) of (133) bounds \(|\Delta_\gamma w|\) by \(C(|dw|+|w|+|\partial A|+|A|)\) in Cartesian components, while the radial equation is
\[
       (Y+1)A_i=y^j(\star_\gamma dw+E(w,A))_{ji}.                            \tag{134}
\]
In particular if \(w\) is flat so is \(A\), by comparison of its successive homogeneous Taylor coefficients in (134). Put \(R=|y|,\ t=\log R\), and let \(D\) denote product derivatives on the round \(t,S^2\) cylinder. Use \(w=R^{-1/2}u, A_i=R^{-1/2}b_i\) with the three **Cartesian** components. In these variables the linear system has the form
\[
 L u=O(R)(Du,u,Db,b),\qquad
 (\partial_t+1/2)b=C_1 Du+C_0u+O(R)b,\quad L=\operatorname{div}(pD)-1/4.     \tag{135}
\]
The notation on the right means linear combinations with the indicated coefficient bounds. The measure is fixed product measure and \(p\) is the inverse product metric plus \(O(R)\), with the same error after any fixed product derivatives. Indeed \(\gamma=R^2\widehat\gamma\) in polar logarithmic coordinates, with \(\widehat\gamma=dt^2+g_{S^2}+O(R)\). Then \(R^2\Delta_\gamma=\Delta_{\widehat\gamma}+\widehat\gamma^{-1}(dt,d\,\cdot)\). Its extra leading \(\partial_t\) is removed by the displayed conjugation. A Cartesian derivative in the lower-order divergence equation costs at most \(R^{-1}\) times a product derivative; the factor \(R^2\) leaves \(O(R)\). Equation (134) gives the second row with bounded smooth \(C_1,C_0\) and bounded derivatives. This distinction between the sizes of the two off-diagonal couplings is needed below.

Set \(\varphi=-t+R^{1/2}\), \(h=e^{\tau\varphi}\), and \(N_1(u;q)=\|qDu\|_2+\tau\|qu\|_2\); all integrals use the product measure. For compact support in \(t<t_0<0\), with \(t_0\) sufficiently negative and \(\tau\) sufficiently large,
\[
  \sqrt\tau\,N_1(u;hR^{1/4})\le C\|hLu\|_2,\qquad
  \|hR D^2u\|_2
       \le C\big(\|hR Lu\|_2+\tau N_1(u;hR)\big).                          \tag{136}
\]
For the first inequality use (110) with \(\varphi''=R^{1/2}/4\) in the fixed product density. The constant potential commutes with the skew part. The positive zeroth-order commutator is \(4\tau^3(\varphi')^2\varphi''\). The errors are bounded by \(C\tau R|D(hu)|^2+C(\tau^3 R+\tau\varphi'')|hu|^2\) in the integrand. The test of the symmetric part against \(\varphi''hu\) just before (111) controls \(\tau\varphi''|D(hu)|^2\) since \(|P\varphi''|\le C\varphi''\) for \(P=L+1/4\). Taking \(R/\varphi''\) small absorbs the variable-principal errors. This proof requires only the displayed weighted lower bound, which may approach zero at the lower end. For the second inequality apply the ordinary product Hessian estimate to \(hRu\): integration by parts in the Bochner identity bounds its Hessian by the product Laplacian and first derivative. The \(O(R)\) change in second-order coefficients can be absorbed. Differentiating \(hR\) costs at most \(C\tau\) once or \(C\tau^2\) twice. These facts prove (136).

For the residual \(s_b\) of the transport row of (135), integration by parts in \(t\) gives
\[
 N_1(b;hR)\le C\left[N_1(u;hR)+\tau^{-1}\|hR D^2u\|_2+
                                  \tau^{-1}N_1(s_b;hR)\right].               \tag{137}
\]
Indeed after conjugation by \(hR\) the real zeroth-order transport term is \(-\tau\varphi'-1/2\ge \tau/3\). Use this first on \(b\), then after differentiating the unweighted transport equation in the product directions. The differentiated coupling uses \(D^2u\); bounded multiplication by \(b,Db\) is absorbed for large \(\tau\). Product angular differentiation commutes with \(\partial_t\).

With \(s_u\) the wave-row residual, (135) bounds \(\|hLu\|_2\) by \(\|hs_u\|_2+C[N_1(u;hR)+N_1(b;hR)]\). Insert (136)–(137). The coefficient multiplying \(\|hLu\|_2\) on the right is \(O(\tau^{-1/2}+\tau^{-1})\), using \(R\le R^{1/4}\). This absorbs both the spatial derivative of the transport unknown and the Hessian of the scalar. The resulting bound controls the left sides of the first inequality in (136) and of (137) by \(C[\|hs_u\|_2+\tau^{-1}N_1(s_b;hR)]\). Apply it to the solution cut off on one fixed outer strip. A cutoff at \(t=-N\) can first be removed at fixed \(\tau\) by flatness of the fields and their derivatives. The sole remaining errors grow at most polynomially in \(\tau\) times \(\exp(\tau\sup_{\rm strip}\varphi)\). On every fixed interval strictly farther inward the minimum of \(\varphi\) exceeds that supremum. Letting \(\tau\to\infty\) proves vanishing there and hence the lemma. In particular the proof allows dependence of all coefficients on the unobserved transverse coordinate through the graph.

### Excluding interior null hypersurfaces

Let \(\mathcal K\) be the set of interior points lying on a local null hypersurface normal to \(V\). It is invariant under the complete flow. It is also **closed in the interior**. To see this, use the chart (132) near a candidate limit point. At any point on such a hypersurface, the slice \(v=0\) after a stationary translation meets it in a graph over the three labels, since \(g(V,\partial_r)=1\) guarantees transversality. This graph is horizontal for \(\nu\), so coincides locally with the graph constructed by lifting straight rays from its center. There \(w=0\). Conversely if all center derivatives of \(w\) vanish, the lemma gives a graph with \(w=A=0\). On its stationary translates \(V\) is null and orthogonal to all tangents, proving membership in \(\mathcal K\). The derivatives at the center of each radial graph depend smoothly on the center by smooth dependence of its ODE. The condition that they all vanish is closed. This also proves closedness through a change of chart. Every \(V\)-orbit in \(\mathcal K\) is an affine null geodesic because \(\nabla_VV=f\nabla f=0\) there. No such orbit reaches the timelike conformal collar.

We give the causal argument for this AdS boundary. Chruściel and Galloway excluded closed unions of invariant null leaves for asymptotically flat or Kaluza–Klein flat domains. Their flight-time argument uses a local focusing proposition of Chruściel, Galloway and Solis. We use the construction above to prove closedness and check the light expansions and flow near the standard AdS end. [Chruściel and Galloway, §§1–2](https://arxiv.org/abs/1004.0513) · [Chruściel, Galloway and Solis, proposition on local minimization in §3](https://arxiv.org/abs/0808.3233)

Take a smooth spacelike Cauchy surface \(\Sigma\) up to the timelike conformal boundary, using the smooth splitting theorem for globally hyperbolic spacetimes with timelike boundary. Its translates by \(V\) define a smooth temporal coordinate \(t_*\) with \(V t_*=1\), since every complete causal orbit meets \(\Sigma\) exactly once, and the translates are spacelike and disjoint. At the boundary \(\Sigma\) cuts the round cylinder in a compact smooth graph, by intersecting the timelike lines over \(S^3\). Choose a stationary tube \(\mathcal T=\{z=\epsilon\}\) in the invariant end of Theorem 25. For small \(\epsilon\) its time cuts are compact; near the boundary cut the initial surface gives a smooth section of every neighbouring orbit by transversality and compactness. The flow gives the other cuts. [Aké, Flores and Sánchez, smooth Cauchy splitting](https://arxiv.org/abs/1808.04412)

On the initial cut of this tube the conformal future null normals can be scaled to \(\bar k=T\pm\ell^{-1}\partial_z\) for its unit future normal \(T\) *within* the timelike tube in \(\bar g=z^2g\). Their conformal expansions are uniformly bounded at small \(z\). The physical expansion with the same null vector is
\[
              \theta_g(\bar k)=\theta_{\bar g}(\bar k)-3\bar k(z)/z .        \tag{138}
\]
This follows by differentiating spatial area in the two conformally related metrics. The future inward expansion is strictly negative and the future outward expansion strictly positive. The same signs hold on every cut by stationarity. The physical equations give null convergence, \({\rm Ric}(k,k)\ge0\), because only the positive scalar kinetic term and the Maxwell quadratic form on \(\iota_k{\bf F}^I\) contribute. These contractions are orthogonal to \(k\), where the metric is positive semidefinite.

If \(\mathcal K\ne\varnothing\), consider future causal curves from \(\mathcal T\) back to \(\mathcal T\) meeting \(\mathcal K\). Such curves exist by two-way chronological communication with \(\mathscr I\). Translate their initial times to \(t_*=0\). The infimum of their flight times is attained. In fact a bounded sequence of flight times places both endpoints in compact parts of the tube, and the curves in a compact conformal causal diamond (choose uniform earlier and later boundary events). The causal limit-curve argument gives a limit through \(\mathcal K\) since this set is closed and misses the whole end collar. Equivalently, parametrize by the temporal coordinate: unit-time causal tangents have bounded auxiliary norm in the compact diamond, so a uniformly convergent subsequence exists and is causal by the local closed cones. The two disjoint locations, the tube and \(\mathcal K\), exclude a zero-length limit. To see that a minimizer stays on the inner side between its endpoints, cut it at the last tube crossing before a chosen hit and at the first crossing after it. Any discarded segment of positive duration would contradict minimality.

At a hit \(p\) the incoming and outgoing portions must be null geodesics, since a timelike improvement would allow a later start or an earlier finish on the tube. Both meet the local null hypersurface at \(p\) transversely. Its sole tangent null direction is \(V\), whose geodesic does not reach the tube. The two future geodesic directions therefore cross this hypersurface in the same sense because each has strictly negative inner product with its future null normal. A small perturbation of the path still crosses a disk of the hypersurface. A corner could thus be rounded to a nearby timelike curve still hitting \(\mathcal K\), again shortening the flight. The minimizer is consequently a smooth null geodesic which is locally fastest even among unrestricted nearby causal curves. Its endpoint tangents are normal to the spacelike cuts; a nonorthogonal endpoint admits a first-order timelike improvement by sliding that endpoint in its cut. It starts inward and ends outward.

For the focusing contradiction choose an affine tangent \(k\) and three parallel orthonormal vectors in the screen \(k^\perp/\langle k\rangle\). Choose lifts \(E_i\) tangent to the cuts at both ends by adding smooth multiples of \(k\). The summed null index form for these endpoint variations equals
\[
        \theta_{\rm start}(k)-\theta_{\rm finish}(k)
                     -\int {\rm Ric}(k,k)\,ds<0 .                            \tag{139}
\]
In detail the bulk terms are \(\int(|\nabla_k E_i|^2-g(R(E_i,k)k,E_i))\); the derivatives are multiples of \(k\) and their squared norms vanish. The endpoint acceleration term is \(g(k,\nabla_{E_i}E_i)=-g(\nabla_{E_i}k,E_i)\) on the respective cuts, with final minus initial signs. This proves (139). A negative index direction gives a nearby timelike path with endpoints on the same cuts. To see the pointwise improvement, the first variation of the squared speed vanishes identically since each variation field is perpendicular to \(k\). Its second variation has negative integral. Add to the variation acceleration a scalar multiple of a parallel null vector \(l\) with \(g(k,l)=-1\), zero at the endpoints. Its derivative in the parameter shifts the second variation of the squared speed by a total derivative along the curve, so it may be made its constant negative average. For small nonzero variation the whole path is timelike and still intersects the transverse local sheet. Timelike openness shortens the flight, a contradiction. This proves \(\mathcal K=\varnothing\).

### The first nonzero polynomial

At every interior null point the graph lemma now forces a first nonzero homogeneous Taylor polynomial \(P_m\) of \(w\) of degree \(m\ge1\). In the normalized Cartesian labels (134) gives \(A=O(R^m)\) by induction. Equating degree \(m-1\) in (133) fixes \(d A_m=\star_{\rm Eucl}dP_m\), or explicitly \(A_m=\iota_Y\star_{\rm Eucl}dP_m/(m+1)\). Thus \(\Delta_{\rm Eucl}P_m=0\), also automatically for \(m=1\). A nonzero homogeneous harmonic polynomial of positive degree has zero spherical mean and both signs. Scaling on two rays where the signs are strict gives both signs of the actual \(f\) arbitrarily near the point.

In particular \(f\) cannot be flat as a spacetime function at any interior point. At a zero of finite order \(d\), some coordinate derivative of order \(d-1\) vanishes and has nonzero differential. Over a countable atlas the zero set is therefore contained in a countable union of smooth hypersurface patches, using the regular zero loci of those derivatives. This gives measure zero and density of the timelike region. The ring consequence follows from Theorems 1, 4 and 6 [Theorems 4, 6 not included], since the open-null alternative would contain interior points of \(\mathcal K\). The same reasoning excludes compact flat-torus horizon data with dense parallel flow in the final application of Section 8 [not included]. [Radial graph, harmonic polynomial and null expansion checks](verify/solution/check_null_locus.py)

### Regular sheets and their exceptional points

On the four-dimensional stationary quotient, the part of the null locus at which \(d_H f\ne0\) is a smooth hypersurface with a natural contact form. Here in the local chart (132) put \(E_a=\partial_a-B_a\partial_r\) and \((d_H f)_a=E_a f\). At a zero this differential is intrinsically the restriction of \(df\) to \(V^\perp/\langle V\rangle\). Its nonvanishing says that the spacetime normal to \(\{f=0\}\) is spacelike, so the corresponding spacetime hypersurface is timelike. These sheets are relatively open and dense in the entire null locus. The remaining points lie in a countable union of submanifolds of codimension at least two, both on the quotient and in spacetime.

For the contact assertion evaluate the spinor equations on the three \(E_a\) using the coframe in (132). Their right sides and all undifferentiated terms in \(dJ_i\) are multiples of \(f\) on these planes, since \(dv=\nu=0\) there. It follows that
\[
   d\nu(E_a,E_b)=(\star_\gamma d_H f)_{ab}+f M_{ab},\qquad
   [E_a,E_b]=-d\nu(E_a,E_b)\partial_r,                                      \tag{140}
\]
with smooth local coefficients \(M\). At a noncharacteristic zero the restriction of \(\nu\) to the three-dimensional quotient hypersurface is nonzero, and its kernel there is the two-plane perpendicular to \(d_H f\) in the three horizontal labels. Equation (140) restricts to a nonzero area form on that plane. Thus \(\nu\wedge d\nu\ne0\) on the hypersurface. The form itself is the restriction of the physical \(V^\flat\), which descends since it is stationary and annihilates \(V\) there. Niehoff and Reall derived the contact condition for hypersurface evanescent ergosurfaces in *ungauged* minimal supergravity. Here the horizontal identity includes gauging and the statement also controls the possible failure of hypersurface regularity. [Niehoff and Reall, §4 and Appendix A](https://arxiv.org/abs/1601.01898)

The published gauged soliton offers an independent check on a regular sheet. In its orthotoric coordinates \(f=(y-x)/P(y)^{1/3}\). Substituting its two time-potential components in \(V^\flat=-f^2(dt+\omega)\) at \(y=x\) gives \(\nu=-2P(x)^{1/3}(d\Phi+x\,d\Psi)/g\). The coefficient of its contact volume in \(d\Phi\wedge dx\wedge d\Psi\) is \(4P(x)^{2/3}/g^2\) on principal angular orbits. This example tests the local identity in an actual gauged solution with a bolt. [Supersymmetric multi-charge solitons, §§2–3](https://arxiv.org/abs/2111.06831) · [Direct calculation](verify/solution/check_null_locus.py)

For density, choose a regular zero away from the origin of the leading harmonic polynomial \(P_m\). For existence, a Euclidean open ball centered at a positive point, of radius the distance to the closed zero set, is positive and touches the zero set. The boundary point lemma for a nonconstant harmonic function gives a nonzero normal derivative there (equivalently compare on a concentric annulus with the harmonic barrier \(1/|y-y_0|-1/R_{\rm ball}\)). For \(m>1\) the touching point cannot be the origin since \(dP_m(0)=0\). For \(m=1\) the assertion is immediate. By homogeneity the sphere has a transverse zero of the angular restriction. The rescaled graph functions \(w(Ry)/R^m\) converge in \(C^1\) on compact angular bands to \(P_m(y)\). They have transverse zeros nearby for each sufficiently small \(R\). At such points \(|dw|\gtrsim R^{m-1}\), while \(dw-d_Hf=f_r A=O(R^m)\) on the graph. This produces regular sheets arbitrarily close to the original zero.

To check the dimension assertion, a repeated derivative along a horizontal ray of constant direction \(e\) is \((e^a E_a)^j f\). Thus the symmetrizations of the ordered horizontal derivatives through order \(m-1\) vanish at a zero of graph order \(m\), and the order-\(m\) symmetrization is the coefficient tensor of \(P_m\) times \(m!\). In fact all these tensors are already symmetric at that point. Induct on their order \(j\le m\). In an adjacent interchange inside a string of \(j\) derivatives, (140) and Leibniz give factors consisting of at most \(j-2\) outer horizontal derivatives on a smooth linear combination of \(f,E_a f\). Every such factor vanishes by the lower-order induction. Other factors may include radial derivatives and are smooth. This proves the interchange, hence the claim.

If \(m\ge2\) the linear covectors obtained by evaluating \(m-1\) slots of the nonzero symmetric order-\(m\) tensor span at least two dimensions. Rank one would give a pure power of one real linear form, whose Laplacian is nonzero. Therefore two of the functions \(E_{a_1}\cdots E_{a_{m-1}}f\) have independent differentials at the point, already on the horizontal three-plane. All points of order \(m\) are in their common zero locus. Using the regular joint zero loci over all \(m\), choices of labels and a countable atlas proves the stated codimension bound. As another consequence, on an open part where the null locus itself is a smooth timelike hypersurface, \(f\) has a simple zero at **every** point. The transverse radial graph intersects the hypersurface in a smooth surface. On its two sides the signs are constant and opposite by Theorem 27. The leading \(P_m\) thus has weak opposite signs on the two half-spaces of their tangent plane. Its product with a signed linear equation of that plane has nonzero spherical integral. Orthogonality of spherical harmonics of distinct degrees gives \(m=1\).

### Testing the resonant ring condition against the Maxwell equation

Its electric projection at the first departure order gives no extra algebraic restriction on the three distinct scalar species. To see the cancellation, write \(p=n+1\), \(x_I=X^I|_S\), \(T=\sum x_I\), \(H=-gT Z\), and \(D_p=d_S-p H\wedge\). At the horizon the magnetic field has dual \(m_I Z\), with \(m_I=gx_I(T-2x_I)\) and \(Q_{II}=1/(2x_I^2)\). These fluxes follow from the static ring solution. In the stationary null coframe write the full field as \({\bf F}^I=-dv\wedge d(fX^I)+\nu\wedge a_I+B_I\) with \(a_I,B_I\) spatial. Direct duality gives
\[
 \iota_V\star_5{\bf F}^I=\nu\wedge\star_3 B_I-\star_3 d_H(fX^I)+f^2\star_3a_I.
\]
Use \(d(Q_{IJ}\iota_V\star_5{\bf F}^J)+\tfrac12 C_{IJK}d(fX^J)\wedge{\bf F}^K=0\), the contraction of the stationary Maxwell equation. Restrict to \(dv=\nu=0\). At order \(r^p\) one has \(d_H(fX^I)=r^p x_I D_p u+O(r^{p+1})\) and \(d\nu|_H=r^p\star_0 D_pu+O(r^{p+1})\) by Section 4 [not included]. The notation \(|_H\) here denotes the three horizontal directions. Smooth changes of the magnetic fields, scalar kinetic matrix and angular metric enter at higher orders. The Jacobi equation \(D_{p-1}\star_0 D_p u=0\) gives \(D_p\star_0D_pu=-H\wedge\star_0 D_pu\). The whole electric Maxwell row is now \(Z\wedge\star_0D_pu\) times
\[
         Q_{II}(m_I-gT x_I)+\tfrac12\sum_{J,K} C_{IJK}x_Jm_K
               =-g+g x_1x_2x_3=0                                             \tag{141}
\]
for each \(I\), with no sum on the first \(I\). Thus a contradiction at resonance requires information beyond this projected leading equation. The higher-order and global field equations at resonance remain open. [Ring flux and action, §§2–3](https://arxiv.org/abs/0708.3695) · [Component and sign checks](verify/solution/check_null_locus.py)

### Which ring ratios are resonant

The spectral test has an exact arithmetic description. Write \(R_*=T^2/L>1\). All irrational values are excluded. Every *nonsquare rational* \(R_*=a/b\), in relatively prime positive integers, is resonant at infinitely many orders. Set \(J=2j+1, N=2n+1\). The equation becomes \(b J^2-a N^2=b-a\). A positive integer unit \(U+W\sqrt{ab}>1\) of norm one with \(U\) odd and \(W\) even sends
\[
                   (J,N)\longmapsto (UJ+aWN,\ bWJ+UN).                       \tag{142}
\]
Iterate from \((1,1)\). The pairs are odd, positive, strictly increasing and have \(J>N\) after the first step. For existence of the unit, for nonsquare integral \(d=ab\) the pigeonhole approximation to \(\sqrt d\) gives unbounded positive denominators \(q\) with \(|p-q\sqrt d|\le 1/q\). Indeed two of \(0,\sqrt d,\ldots,M\sqrt d\) have fractional parts within \(1/M\), and irrationality prevents bounded denominators as \(M\to\infty\). The nonzero norms \(p^2-dq^2\) are bounded integers. On a subsequence they equal the same \(h\) and both residues of \(p,q\) modulo \(|h|\) are fixed. The quotient of two such positive increasing elements has integer coefficients by multiplying by the conjugate and dividing by \(h\). It has norm one and can be chosen greater than one. Squaring gives the required parity.

For a rational square \(R_*=a^2/b^2\) in lowest terms all the possible orders form a finite explicit set. Use the positive integers \(h=aN-bJ\), \(k=aN+bJ\). Then \(hk=a^2-b^2\). Conversely each positive pair \(h<k\) with this product gives a resonance precisely when \((h+k)/(2a)\) and \((k-h)/(2b)\) are odd integers giving \(N\ge3\) and \(J>N\). For example \(R_*=4\) has no such order, while \(R_*=36\) allows \((n,j)=(1,8)\). The nonresonant value four occurs at the regular horizon scalar ratios \(1:1:(10+4\sqrt7)/3\). The resonant ratios are countable and dense. In the physical two-dimensional ring scalar space their inverse images have measure zero and are meagre: \(T^2/L\) is nonconstant real analytic on each connected component. For example with the largest scalar labeled third, the two positive ratios to that scalar range over \(\sqrt{x_1/x_3}+\sqrt{x_2/x_3}<1\), a connected region; restricting to the equal-small-scalar line gives the nonconstant function in Section 4 [not included]. The ring length is unrestricted by this argument.

A simple infinite excluded class consists of the reduced square ratios for which \(a\) is a prime power. Indeed \(a^2\mid j(j+1)\) by coprimality with \(b\). The consecutive factors \(j,j+1\) are coprime, so one must be divisible by \(a^2\). But \(2j+1=(k-h)/(2b)\le(a^2-b^2-1)/(2b)\) in the finite test, and \(0<j<j+1<a^2\). This proves the exclusion.

As a check using independently published near-horizon data, in the flux convention \(g_i=1,\ \sum_i p^i=-1\) of Hosseini, Hristov and Zaffaroni the five-dimensional horizon scalars have ratios \(X^i\propto p^i(1+2p^i)\). Their purely magnetic potential is \(-\sqrt2\,p^i\cos\theta\,(d\varphi-{\cal J}\,dy/(2p^1p^2p^3))\), giving sphere flux \(4\pi\sqrt2\,p^i\) with the indicated orientation. Put \(\Theta=\sum_i(p^i)^2-2\sum_{i<j}p^ip^j\) and \(\Pi=\prod_i(-1-2p^i)\). Substituting the scalar ratios and using the twist constraint gives \(R_*=\Theta^2/\Pi\) on the physical spherical branch. For \(p=(2,2,-5)\) the scalar ratios are \(2:2:9\), giving \(R_*=169/9\). The prime \(13\) rules out these horizon scalars for a smooth global-AdS black ring under Theorem 27. The string solutions themselves have spatial conformal boundary \(S^1\times S^2\). The comparison uses their horizon scalars and makes no assumption of flux quantization for a classical ring. [Hosseini, Hristov and Zaffaroni, §4, five-dimensional uplift](https://arxiv.org/abs/1909.08000) · [Symbolic identity and independent integer test](verify/solution/check_null_locus.py)

For another explicit spectral application, take a compact product \(S^1\times\Sigma\) with the nonminimal static constant-scalar data, parallel \(H\) along the circle and the constant-curvature metric on \(\Sigma\) allowed by the horizon equations. Theorem 27 again excludes an open null collar, and the proof of (25) [not included] implies that \(n(n+1)|H|^2\) belongs to the positive spectrum of \(-\Delta_\Sigma\) for some \(n\ge1\). For a surface of curvature \(-g^2|L|<0\) normalize its metric to curvature minus one, with spectrum \(\{\lambda_j\}\). Then \(T^2/|L|=\lambda_j/[n(n+1)]\) is necessary. For a fixed normalized compact hyperbolic surface this again excludes all but countably many scalar ratios. For a flat torus quotient \(\mathbb R^3/\Lambda\) the exact condition is a nonzero covector in the Fourier period lattice, orthogonal to \(H\), with squared norm \(n(n+1)|H|^2\); the lattice is normalized by periods in \(2\pi\mathbb Z\). A first transverse mode must also descend through any further quotient. These obstructions use the smooth frequency result of Section 8 [not included] and the compact conformal-domain assumptions, without an exterior rotation. [Constant-moduli product horizons](https://arxiv.org/abs/2608.22509) · [Horizon field conventions](https://arxiv.org/abs/0708.3695)

### A global exterior rotation at resonant homogeneous horizons

Under the hypotheses of Theorem 25, suppose one compact future horizon has the homogeneous equal-field equal-spin near-horizon data of minimal theory or of its STU embedding. At *every* such size the exterior admits a compatible periodic rotation if the signed scalar has weakly fixed sign throughout the domain. Alternatively the same rotation follows if the bosonic fields and metric are real analytic on the open exterior, permitting a change of sign and only a smooth horizon. The one-circle conclusion at resonance uses no analytic extension through the horizon. No second circle is inferred in these exceptional cases.

For detail, the exterior in Theorem 25 is simply connected. Truncate the invariant conformal end at the tube \(\mathcal T\) of (138), retaining the inner side and the tube as boundary. The truncated spacetime has Cauchy time \(t_*\). Indeed its closed inclusion in the original conformal domain means that a causal curve inextendible in the truncation is inextendible in the full domain, since at a putative endpoint on the tube it can be continued along the timelike tube. Each translated Cauchy slice therefore still meets it exactly once. The entire truncation communicates with the tube in both directions, by trimming paths from and to \(\mathscr I\) at the last entry and the first exit. The compact-cut, trapping and null convergence hypotheses of the timelike-boundary topological censorship theorem hold by (138) and the physical field equations. Thus \(\pi_1(\mathcal T)\) surjects onto the fundamental group of the truncation. The tube has topology \(\mathbb R\times S^3\), and replacing the removed product collar preserves the fundamental group. [Chruściel, Galloway and Solis, surjectivity theorem in §3](https://arxiv.org/abs/0808.3233)

For the first alternative Theorem 27 gives strict timelikeness, so the elliptic argument of Section 6 gives analytic interior charts for all the fields. In the second alternative this regularity is given. Isometries between analytic metric charts have analytic transition maps by the normal-coordinate formula. From Section 22 take the germ of the compatible Hopf Killing field on the lifted smooth horizon collar. Project a small patch into the physical exterior and continue its Killing-transport data along paths by the analytic connection argument of Section 7. Simple connectivity gives a single global Killing field. Commutation with \(V\) and preservation of the bosonic fields follow by analytic identity. Its pullback agrees on the entire connected lifted collar with the original generator by Killing transport. This also settles descent of the infinitesimal action if the original horizon was a finite quotient.

The extended field is complete. The first two equations of (125) for this field extend it to the standard conformal boundary, and its boundary conformal generator is complete by the ambient cylinder construction in Section 26. On every finite flow-parameter interval, translate a boundary-to-boundary timelike path through any given interior point. The compact-diamond proof of completeness in Theorem 25 uses only preservation of the cones and bounded translates of the two endpoints on that finite interval. It applies to this Killing field as well. The time corresponding to the period on the lifted Hopf collar acts as the identity on an open set and hence on the entire connected exterior. The action is nontrivial, since its collar generator has spatial rank one.

After a global conformal choice preserving the normalized boundary time generator, this circle acts by ordinary spatial rotations at infinity. In the ambient representation (127) the boundary time is a multiple of an orthogonal complex structure \(J\). The second generator commutes with it, hence acts complex linearly preserving the associated Hermitian form of signature \((1,2)\), up to overall sign. Its ambient one-parameter subgroup is compact: one period projects to the identity on the projectivized cone and therefore to \(\pm{\rm id}\) in the ambient orthogonal group. The latter assertion follows, for example, since a linear map fixing all null lines scales each by the same constant, as is seen on varying a unit time-plane vector and unit spatial vector independently. Average a positive Hermitian metric over the compact group. The negative complex eigenspace of the indefinite Hermitian form relative to this metric is one invariant line, and its positive orthogonal complement is an invariant two-plane. In this adapted basis its action has constant time-angle speed and unitary spatial action. A nonzero time-angle speed is incompatible with a periodic action on the **time cover** of the Einstein cylinder. The source of the rotation is therefore a spatial one-parameter subgroup of \(U(2)\) in this representative. Its action cannot be trivial on the whole boundary since (125) would then force its Killing field to vanish on an exterior open set.

*[Omitted from this document: SD lines 2441–3589 (SD §§29–43).]*

*[SD lines 3590–3665: §44 (Claim A)]*

## 44. Rotations at fixed spins without a base hypothesis

**Theorem 43.** Consider a smooth future horizon with the regular spherical STU near-horizon data, in the spherical marking and with the supersymmetric generator of §21. Fix *any* admissible pair of unequal spins \(a,b\). For a full-measure residual set in the two-dimensional charge domain at these specified spins, both rotations preserve all the fields on an exterior collar of the spherical cover. On the repeated-charge line \((w,w,-2w)\) at most countably many regular \(w\) can be exceptions. These statements require no local geometric, magnetic-field or analyticity assumption on the exterior. At *any* fixed equal spins the corresponding statements hold for the Hopf rotation, including on the repeated-charge line. The exceptional sets here test only the destruction of the stated rotations. The torus-invariant part of the nonlinear exterior is a further problem at parameters outside the generic model comparison of §§19–22 [§20 not included].

There are also arcs on which a specified rotation follows at **every** sufficiently small positive discriminant. Two examples below have minimal-theory rotation \(4\partial_{\phi^1}-\partial_{\phi^2}\) and STU rotation \(5\partial_{\phi^1}+\partial_{\phi^2}\), with the primitive angles of period \(2\pi\). For each homogeneous spin there are unequal-charge examples with a full open region next to the zero-discriminant surface on which the Hopf rotation is compulsory. None of the zero-discriminant endpoints is asserted to be a regular black hole.

Under the global hypotheses of Theorem 25, the recovered circle or torus acts on the *whole exterior* if the signed lapse has weakly fixed sign there, or if the bosonic spacetime and fields are real analytic in the open exterior. On the smooth lifted collar neither additional assumption is required. [Intrinsic geometry and timelike field equations](https://arxiv.org/abs/2311.06124) · [Frequency, discriminant and independent spacetime checks](verify/solution/check_torus_frequencies.py)

### A uniform frequency bound for physical transverse kernels

Put \(t=\log x\), \(u\) for stationary time, \(C_i=Q+k_i\), \(L_0=(\prod C_i)^{1/3}/12\), and \(U_0\) for the smooth angular one-form in (114) [not included]. In the exact stationary near-horizon coordinates on the timelike side the metric and its scalar wave operator on stationary functions are
\[
 g_0=L_0(dt^2+m)-L_0^{-2}(x\,du+U_0)^2,\qquad
                 L_0\Box_{g_0}=\partial_t^2+\partial_t+\Delta_m .             \tag{225}
\]
Indeed its volume density in these coordinates is \(xL_0\,du\,dt\,d\mu_m\), and its inverse on basic covectors is \(L_0^{-1}(dt^2+m)^{-1}\). These identities remain regular in these coordinates at \(\kappa=0\) whenever the \(C_i\) stay strictly positive. This concerns a timelike patch at \(x>0\). In particular it does not use a smooth spacelike angular horizon cut at that endpoint.

Use a smooth sphere coframe transforming under the torus by constant orthogonal matrices as in §22. Adjoin \(x\,du,dt\). Components of the background and all their fixed derivatives are independent of \(t\) in this frame. The STU electric potentials are \(12x/C_i\); consequently the full field strengths in this frame, the scalar ratios and their derivatives are bounded whenever the parameters vary on a compact set with \(C_i>0\) and spins in \((0,1)\). There are no factors of \(\kappa^{-1}\) in these coefficients: the stationary magnetic forms and \(U_0\) are the polynomial cone expressions in §§23 and 40 [not included]. The same boundedness holds along any local complex continuation in the charges on which all \(C_i\) stay nonzero on the closed angular interval, after continuing the cube roots. Integral powers, ratios, and fixed angular derivatives in the physical equations preserve these properties. Along real spin variation near a regular link \(m\), its smooth sphere norms stay uniformly equivalent.

On the exact cone the stationary Gaussian-null dilation projects on the base to \(\partial_t+d^i\partial_{\phi^i}\), up to reversing the sign convention for the angle shifts in (114) [not included]. In the stationary chart its lift differs from \(\partial_t-u\partial_u+d^i\partial_{\phi^i}\) by at most a constant multiple of \(V\). Indeed both vectors are spacetime Killing fields, and a vertical multiple of timelike \(V\) can be Killing only for a constant multiplier. The stationary tensors under consideration are insensitive to this last constant. Thus a stationary homogeneous coefficient of order \(n\ge1\) and total primitive character \(m_*=(m_1,m_2)\) in Gaussian-null coordinates has scalar factor \(x^z\) in the dilation-invariant stationary frame, where
\[
 z=n+i\beta,\qquad
   |\beta|=\frac{|a(P_*+3h)m_1+b(P_*-3h)m_2|}{2\kappa},\qquad
 P_*=1-a-b-ab+a^2+b^2-\tfrac16\sum_i k_i^2 .                                \tag{226}
\]
One can keep either consistent signed choice of \(\beta\) in the holomorphic families below. This statement concerns the Lie weight of the *full tensor*. Its scalar sphere components can have fixed shifts of the primitive character, which do not change their common \(t\)-exponent in this frame. A change of angularly dependent normalization of affine radius only changes the smooth coefficient on the fixed positive cone section.

We use three square linear problems: the stationary harmonic gauge equation for a vector, the stationary scalar Lorenz gauge equation, and the metric, vector-potential and scalar field equations in these two linearized gauges. On stationary homogeneous components, after multiplying the principal rows by their invertible algebraic physical factors, they all have form
\[
           \mathcal P(z)=(z^2+\Delta_m){\rm id}
                     +B^A(y)\partial_A+zB^t(y)+B^0(y).                       \tag{227}
\]
Here the first-order angular term is interpreted globally in the chosen smooth coframe. To verify this without discarding gauge solutions, write
\(B_g H=\mathrm{div}_g H-\tfrac12 d\operatorname{tr}_g H\) for the metric variation. The identity \(B_g\mathcal L_Yg=\Box_gY^\flat+\mathrm{Ric}(Y,\cdot)\) gives the vector gauge row. After imposing \(B_gH=0\), the varied Ricci tensor has only its scalar wave principal part on the metric. The matter sources in Einstein's equation include at most one derivative of a varied potential or scalar. Stationary potentials for the varied field strengths exist in these weights. If a closed variation is \(du\wedge e+b\) on stationary sections then \(e,b\) are closed basic forms of \(t\)-weights \(z+1,z\). A potential is
\[
                -\frac{\iota_{\partial_t} e}{z+1}\,du+
                            \frac{\iota_{\partial_t}b}{z}.
\]
This follows from Cartan's formula and applies also after subtracting a stationary metric gauge. At the real parameters \(\Re z=n\). Use \(\Box_g\) on a stationary scalar to impose the background Lorenz condition on this potential. Maxwell's equations then have diagonal scalar wave principal part after inversion of the kinetic matrix. Their metric and scalar variations differentiate those fields at most once, also in the Chern–Simons row. The scalar equation in physical scalar coordinates likewise varies the metric and potentials at most once. Replacing covariant by frame derivatives in the tensor wave operators adds only lower orders with the bounds above. These are square necessary reduced equations together with the two gauge solvers; no implication from their generic kernels to an actual supersymmetric mode is needed. [Einstein and matter equations](https://arxiv.org/abs/hep-th/0401129)

Here is an estimate independent of \(n\), the angular character and the angular eigenvalue. At a scalar eigenfrequency \(\lambda=\sqrt{\operatorname{eig}(-\Delta_m)}\), \(\Re z=n\ge1\) gives
\[
 \frac{1+|z|+\lambda}{|z^2-\lambda^2|}\le\frac{2\sqrt2}{|\Im z|}
                       \quad (\Im z\ne0).                                     \tag{228}
\]
Indeed \(|z+\lambda|\ge(|z|+\lambda)/\sqrt2\) and \(|z-\lambda|\ge|\Im z|\). By spectral calculus and the gradient quadratic form, the first-order remainder of (227) times the unperturbed inverse is bounded by \(C/|\Im z|\) on \(L^2\). The bound holds on the whole sphere and hence on each full tensor character, with the shifted scalar characters. In particular for \(|\beta|>C_*\) all three problems are invertible by the Neumann series, for some constant uniform on the compact background sets specified after (225). This threshold only compares coefficients of the *timelike* equations. It does not grow as \(\kappa\downarrow0\) when the stationary metric and fields retain these bounds. The same proof works when the bounded lower-order coefficients are complex but the link \(m\) remains the fixed real Riemannian metric and \(\Re z=n\).

Solve the vector and Maxwell gauge equations, then use the injective field row in (227). The original homogeneous metric and matter variation is pure stationary coordinate gauge in these weights. The vector produced in the timelike chart is smooth on every positive angular section and homogeneous, so in the Gaussian-null marking it has exactly the horizon-smooth form (85) with smooth coefficients read on the compact slice \(\lambda_{\rm GN}=1\). A remaining variation of \(J\) on the fixed base is parallel there. Its Hermitian norm has positive radial weight \(n\) after removal of the base metric scaling, whereas a parallel form has constant norm. It therefore vanishes. This proves the uniform necessary bound \(|d\cdot m_*|\le C_*\) on any nongauge coefficient of any positive order. The source of a noninvariant term at its first occurrence is homogeneous because all lower coefficients are invariant under the rotations in question.

### Fixing the spins and varying the charges

For each fixed \(n,m_*\) the three operators in (227) are analytic Fredholm families of index zero on their sphere character. Their common domain for each wave row is the corresponding \(H^2\) space. This follows immediately by comparison with \(\Delta_m-1\), since the remaining terms are of lower order. No horizon gauge or integral scale functional is imposed on these square matrices of differential operators. It is sufficient to avoid the union of their three noninvertibility sets.

At fixed unequal \(a,b\) first use the repeated-charge line in (222) [not included]. There exists a root of \(K\) with drift numerator nonzero **and** with all \(Q+w,Q-2w\) nonvanishing everywhere on the closed real angular interval. Here the second condition is needed for the coupled waves. Interchange the axes to take \(a>b\) and put \(\delta=1-2a+b>0\). The quartic has a simple negative root \(w_-\in(-\delta,0)\): at \(-\delta\) its value is \(-9a^2(a-b)^2<0\), at zero it is positive, and the derivative is strictly positive between them by the contraction estimate after (92) [not included]. It has one simple positive root \(w_+\), since its derivative at positive \(w\) is \(-4w(1-a^2-b^2+ab+2w+w^2)<0\). Furthermore \(w_+<|w_-|\) by \(K(-w)-K(w)=16w^3/3\) for positive \(w\).

The only root at which a scalar denominator could vanish is \(w_+\). For nonreal \(w\) this follows from reality and positivity of \(Q\). For negative real \(w\), only \(Q+w\) needs testing. At a root of \(K\), (114) [not included] gives the polynomial identity
\[
 \tfrac43(Q+w)^2(Q-2w)=(P_0-w^2-3h\eta)^2+9h^2G .                           \tag{229}
\]
Its right side is strictly positive on the open angular interval. At the axes the two candidate negative \(w\)'s are \(-(1-2a+b)\) and \(-(1+a-2b)\); the values of \(K\) there are \(-9a^2h^2,-9b^2h^2\). Thus every root other than \(w_+\) is admissible for the stationary coefficient continuation. The simple \(w_-\) and \(w_+\) leave at least one further distinct root, since neither can repeat. Such a root cannot equal \(-w_-\) by strict inequality for the positive root. If the numerator in (222) [not included] vanishes at \(w_-\), its only other possible zero is \(-w_-\). It is not identically zero for this nontrivial character and unequal spins. Therefore either \(w_-\) or that further root meets both requirements.

Join the real physical parameter to a punctured neighbourhood of the chosen pole, keeping off the finitely many roots of \(K\) and the two real segments of scalar-denominator zeros \(-Q([-1,1]),Q([-1,1])/2\). These compact segments lie on the real axis and the admissible root lies outside them. The path can pass through a complex half-plane. The square root and the smooth angular cube roots can be continued locally along it: compactness and nonvanishing give a common parameter disk at each stage, and the angular interval is contractible. The resulting coefficient functions in (227) are holomorphic in the parameter as bounded operators \(H^2\to L^2\). They have bounded geometric entries as the chosen root is approached. The signed drift has a pole on a uniformizing coordinate there. Choosing real \(\beta\) of sufficiently large magnitude, as in §43 [not included], gives a single point where all three operators are invertible by (228). This argument also covers a zero of \(K\) where two scalars outside the physical region have negative real values. The proof uses analytic continuation of a differential operator identity, with no physical interpretation required there.

Consequently noninvertibility of each of the three operators is discrete along the real regular repeated-charge line, by the finite-dimensional determinant argument of (87). In particular for every \(n,m_*\ne0\) there is an invertible point of the real charge plane at these very spins. Its regular domain is connected by the charge contraction in (92) [not included]. The parameter-analytic Fredholm argument gives a proper closed real-analytic exceptional set on that plane for each of the three rows and labels. Taking the countable union gives the full-measure residual assertion. At equal spins, instead restrict to characters with nonzero common Hopf weight, so \(q\ne0\). Here \(Q=1-a\) and \(P_0=(1-a)^2\). At \(w=Q/2\), \(K<0\) by (229) with \(h=0\), while \(K(0)>0\). The positive root is strictly between, and \(P_0-w_+^2>0\). Thus this real endpoint supplies an unbounded drift and uniformly positive scalar denominators for every such character. The same Fredholm argument proves the fixed-equal-spin assertion.

To pass to a geometric action, let \(G_*\) be the desired torus or circle of intrinsic rotations. At order one project the physical coefficient onto the complement of its \(G_*\)-average. This entire smooth projection is pure gauge when every noninvariant character is pure gauge: project into the fixed compact elliptic gauge slice using \(G_1^*G_1\) as in §19, with invariant auxiliary metrics. Its noninvariant Fourier coefficients all vanish and Fourier projections are complete on smooth sections. The remaining smooth pure gauge is of the form (94) in Gaussian-null coordinates. Make the actual one-time cut choice that removes it. At all subsequent orders, noninvariant coefficients solve the homogeneous equations once lower coefficients are invariant. A pure gauge in the fixed chart then vanishes by (93). Thus pullback by any one fixed element generating a dense cyclic subgroup of \(G_*\) preserves all jets. The smooth collar comparison of Theorem 21 makes it an actual symmetry on a whole collar. Iterating it and taking the closure within the fixed angular action gives \(G_*\) there. Under the stated global alternatives, analytic Killing transport, simple connectivity, completeness and preservation of a period are proved in §28. Apply them to each primitive generator; commutation holds by continuation of their bracket and effectiveness up to a finite kernel follows from the collar. This proves the claimed global action with those additional hypotheses.

### Concrete arcs where one rotation is compulsory

Put \(U=a(P_*+3h),\ W=b(P_*-3h)\), using \(W\) here for a real number. If \((U,W)\) is a nonzero multiple of one fixed primitive integer pair \((v_1,v_2)\), the numerator in (226) is at least the magnitude of that multiple for every character not fixed by the corresponding circle. Suppose this multiple is bounded away from zero, the spins have a regular link limit, all \(C_i\) stay uniformly positive and \(\kappa\downarrow0\). The bound (228) excludes *every* noninvariant character at *every* positive order once \(\kappa\) is sufficiently small. The induction just proved recovers the circle at every such parameter, regardless of radial or synchronized angular resonances. Three instances are as follows.

- In minimal theory solve \(U+4W=0,\ \kappa_{\min}^2=\epsilon\) through \((a,b)=(32/49,27/49)\) at \(\epsilon=0\). At this point \(W=-1296/16807,\ \min Q=12/49\), and the Jacobian determinant of these two functions with respect to \((a,b)\) is \(-839808/823543\). The implicit function theorem yields a regular parameter arc for \(0<\epsilon\) small. The forced circle is generated by \(4\partial_{\phi^1}-\partial_{\phi^2}\). This example needs neither vector multiplets nor a charge variation.
- In STU fix \((a,b)=(1/6,1/12)\), and take \(k_i\) to be the three roots of \(s^3-9s/16-(1/12+\epsilon)=0\). At \(\epsilon=0\) the three roots lie in \((-3/4,-1/2),(-1/4,0),(3/4,1)\), respectively, by direct substitution. Since \(\min Q=3/4\), all denominators stay positive on a neighbourhood. The fixed quadratic invariant is \(-c_1=3/16\), \((U,W)=(5,1)/36\), and \(\kappa^2=4\epsilon/3\). For every sufficiently small \(\epsilon>0\) the complete smooth collar has the \((5,1)\) rotation.
- At every fixed homogeneous spin \(a=b\), near the positive repeated-charge endpoint just used the drift vector is always parallel to the common Hopf generator. Its numerator stays nonzero on a charge-plane neighbourhood, and the timelike coefficients stay uniformly bounded. After shrinking that neighbourhood all its regular points have the Hopf rotation on the collar. This includes three distinct horizon charges arbitrarily near the endpoint.

The thresholds in these arc statements are existential. They come from bounded geometric coefficients on the compact limiting link, not from a finite angular or transverse truncation. As checks, direct differentiation of the full five-dimensional metric at two nonzero discriminants and at the limiting stationary patch reproduced (225) to better than \(5\times10^{-45}\). The separate pole test includes \((a,b)=(9/16,1/2)\), where the positive root has a scalar zero on an axis and cannot serve as a uniform background. The negative roots still supply the required continuation. [Exact parameter tests and numerical divergence checks](verify/solution/check_torus_frequencies.py)
*[SD lines 3667–3819: §45 (Claim B)]*

## 45. Quadratic obstruction for the remaining STU charge pair

**Theorem 44.** Under the hypotheses on the physical exterior, horizon and local Kähler geometry in Theorem 42 [not included], fix any two unequal intrinsic spins. On each repeated-charge line, the set of regular charges at which a nonlinear exterior outside KLR can occur is **locally finite**. At any nonzero repeated charge, agreement of the radial and centered magnetic data on the lifted Calabi collar through a sufficiently high *finite* order with the signed-scale reference implies the standard global KLR exterior. The bound on the first possible magnetic departure is uniform on compact regular parameter sets of these unequal-spin data. It also stays bounded as the two spins approach a regular common value with a nonzero repeated charge. This bound concerns nonlinear physical solutions.

There is an open neighbourhood of \((a,b,w)=(3/10,3/10,-4/25)\) in which **every unequal-spin** solution with the local Kähler condition is KLR. Within this neighbourhood there is a curve of genuine exchange-odd linear cone resonances accumulating at the common-spin point. At the explicit data (221) [not included], *every* nonzero first-order magnetic departure violates a second-order equation, including the certified linear mode of §43 [not included]. The final all-order certificate in (240) gives the full KLR exterior throughout the explicit interval of repeated charges from −0.18 to −0.14 at those two spins. The result permits a varying radial function as well as matter fields with no symmetry. The equal-spin statement for a matched positive model base is already unconditional in Theorem 36 [not included].

The proof tests the quadratic gravitational response against angular polynomials that eliminate the unknown second-order matter. The radial metric requires a separate argument in complex angular coordinates. [Field equations and the Calabi variables](https://arxiv.org/abs/2311.06124) · [Polynomial identity, explicit estimates and independent second-order solve](verify/solution/check_quadratic_exchange.py)

### The equations at twice the first order

Use (207) [not included] and compare with \(S_*=1+s_*x\), where \(s_*=S'(0)\). For a first joint departure of order \(n\), §40 [not included] forces its radial coefficient to be zero. If \(w\ne0\), the first centered magnetic departure is exchange-odd. Take its real unit species direction \((1,-1,0)/\sqrt2\), denote its scalar two-form by \(E\), and set \(c=(d,d,-2d),\ d=w/6\). The equations for the radial metric and for the even species projection \(\sum_i c_i E_i\) have no linear odd term. In particular both radial and even differences are zero through order \(N-1\), where \(N=2n\). Indeed at a first earlier order in them the system is the unforced joint linear system of §40 [not included] around the radial reference. The odd quadratic terms have strictly higher order. Equations (210)–(211) [not included] first remove the radial coefficient, then (203)–(206) [not included] remove the parallel coefficient, including the possible critical characters. This induction uses the actual fixed Calabi coordinates on the open collar. The first nonzero coefficient of a physical smooth difference there is transported by the compact limiting angular motion in §40 [not included]. A torus average of that coefficient has an ordinary real dilation weight. Taking a leading product of two opposite characters likewise cancels their angular drift. No higher Taylor coefficient of a coordinate identification is used.

Write \(L=-\partial_\eta(G\partial_\eta)\) for the *trivial* character in the next pair of equations, and set \(C_e=(1+2A)/3+2B\eta+4d\). Use the normalized angular average \(\langle\cdot\rangle\) with measure \(\sigma\wedge d\sigma\); on functions of \(\eta\) only this is \(d\eta/2\). Let \(M_E\) denote the Hermitian matrix of the leading real two-form in the cylinder metric \(dt^2+\sigma^2+g_\Sigma\), with diagonal components \(e,h_1\), mixed complex component \(l\), and determinant \(D=e h_1-|l|^2\). Put \(s=(e+h_1)/2\) and
\[
   T=s(M_E-s\,\mathrm{id})-D\,\mathrm{id}/6,\qquad
   T_v=(e^2-h_1^2)/4-D/6,\quad T_h=-(e^2-h_1^2)/4-D/6 .                     \tag{230}
\]
In quadratic products take the angular translation at a common fixed model slice; averaging makes the formulas independent of that choice. Denote by \(D_0\) the torus average of \(D\), and by \(T_0\) the average of the coefficient of \(x^3\operatorname{div}\operatorname{div}\mathcal T[E]\) at order \(N\) in (154) [not included], with the tensor in (230). Its weak pairing with a scalar test \(b(\eta)\) contracts \(T\) with the cone Hessian of \(x^{1-N}b\), removing the common radial power. This follows from the density \(x^2dt\,d\mu\) or by two integrations by parts as for (189) [not included]. With \(m=1-N\), the vertical and horizontal plane traces are \(m^2 b,\,m b-Lb\). The mixed terms of the test have size at most \(C|m|\sqrt G |b'|\), by differentiation of \(d^c(x^m b)=x^m(m b\sigma+G b' d\varphi)\). Only the Hermitian part of the Hessian enters.

Let \(y\) be the neutral angular potential for the parallel form \(\sum c_i E_i\) at order \(N\), taken to be zero if this coefficient is zero. It exists by the noncritical vertical-entry construction since \(P=-N^2\). Once any possible radial coefficient at this same order has been eliminated, the two exact necessary rows are
\[
 \begin{split}
   \mathcal M y&=-4d D_0,&\quad \mathcal M&=(L-N^2)^2-N^2 C_e,\\
   \mathcal G y&=-T_0,&\quad \mathcal G&=[3L^2-2N^2 L-(N^4-N^2)]/6 .
 \end{split}                                                                  \tag{231}
\]
These are (160) [not included],(162) [not included] with the nonlinear sources before (189) [not included]. The projected Maxwell determinant is \(4\sum c_i\det E_i=4d D\) for the unit odd direction. In the gravitational row the species squares sum to one. The logarithmic angular shift affects the individual leading entries and leaves these averaged equations unchanged.

Here is the radial elimination, needed if the assumed base patch has unknown \(S\). Before setting its coefficient \(v_N\) to zero add the radial terms of (210) [not included] to (231): a constant multiple of \(v_N\) in the first row and a polynomial of degree two in the second, with quadratic coefficient \(-v_N N(N-1)B^2/2\). These follow by evaluating the reference forms on the actual radial metric before subtracting, as in (208)–(210) [not included]. All terms involving both its deviation and an odd field have higher order.

There are only finitely many leading odd characters at any fixed \(n\). For detail, use the scalar potential from (223) [not included] with the operator \(L_k\) of (202) [not included] in that character, \(z=n+i\beta\), \(P=q^2-z^2\), \(C_o=1-2(Q+w)/3\). On the physical interval \(0<C_o<1\) by (150) [not included] and \(Q+w>0\). If \(\Im P\ne0\), the imaginary part of the quadratic form gives \(\Re P=-\langle L_k\rangle_u-\langle C_o\rangle_u/2<0\), for the probability weight of a normalized mode \(u\) (the first expression is the ordinary operator expectation). At real \(P\ge0\), \(L_k\ge|q|\) excludes positive \(P\), and (206) [not included] excludes zero. Thus \(|q|<n,\ |\beta|<n\) in all cases. The operator \(L_k+P\) is normal. Equation (223) [not included] and Cauchy–Schwarz for its spectral measure give
\[
   \|(L_k+P)u\|^2\le \|(L_k+P)^2u\|\,\|u\|
                  \le(q^2+|P|\|C_o\|_\infty)\|u\|^2 .                        \tag{232}
\]
Hence \(\langle L_k\rangle_u=O(n^2)\) and \(|p|\le |q|+O(n)\), by the nonnegative potential \((p-\eta q)^2/G\). The change between \((p,q)\) and the primitive weights is invertible. The constants are uniform on compact regular parameter sets.

Continue the finitely many leading angular functions along the complex ray used for (211) [not included]. The scalar equation (223) [not included] also has limiting Euler roots \(0,-1,-2,-3\) there, because its extra potential \((p-\eta q)^2/G\) is \(O(\eta^{-1})\) with the same Euler derivative bounds. With \(u_* = \log\eta\), the limiting companion matrix has a one-dimensional constant eigenspace, whose last three entries vanish. Its forward propagator on the three stable eigenspaces is \(O(e^{-u_*})\) for elapsed time \(u_*\). The full solution is bounded by the integrable-error argument of (211) [not included]. Duhamel projection onto this stable space improves the first three Euler derivatives of each angular function to \(O((1+\log\eta)/\eta)\). The same estimate for all higher fixed Euler derivatives follows by differentiating the companion equation, whose coefficient errors are analytic in \(1/\eta\). This argument applies separately to the two real-interval conjugate coefficients in an averaged product, continuing each by its own linear equation.

Consequently \(e=-Pu\), \(h_1=(z-L_k)u\) are \(O(\eta^\epsilon)\) for every \(\epsilon>0\), also after any fixed Euler derivatives. The mixed entries are \(O(\eta^{-1/2+\epsilon})\). In fact the mixed entries of \(dd^c(x^z u)\) use only fixed multiples of \(\sqrt G\,u'\) and \((p-\eta q)u/\sqrt G\) in the two horizontal directions. This follows by taking one vertical and one horizontal slot in the differentiated potential; the horizontal curvature term is diagonal. Choose a local branch of \(\sqrt G\) on the ray. The same bounds hold for the entries with conjugate Fourier character. It follows that \(D_0,T_v,T_h=O(\eta^\epsilon)\) after averaging, while the averaged mixed entry of \(T\) is \(O(\eta^{-1/2+\epsilon})\). In its weak Hessian formula the only angular operations needed to recover \(T_0\) pointwise are \(\partial_\eta(G\partial_\eta)\) on a horizontal diagonal entry and a single derivative on \(\sqrt G\) times a mixed entry. Thus \(T_0=O(\eta^{1+\epsilon})\). These estimates are on continuations of angular ODE solutions, with constants allowed to depend on the finite first order.

The parallel Maxwell row for \(y\) has forcing \(O(\eta^\epsilon)\), including the constant radial term. After division by \(\eta^2\) this gives an integrable forcing for the same Euler companion argument. Thus \(y\) and its first three Euler derivatives are bounded for large \(\eta\), and \(L^2 y=O(\eta^{1+\epsilon})\) directly from that row. In the gravitational row neither the linear nor the quadratic matter response can supply a nonzero multiple of \(\eta^2\). Since \(B\ne0,\ N\ge2\), this proves \(v_N=0\) and establishes (231) for the unknown Calabi radial metric also.

### Two polynomial tests eliminate the second-order unknown

Both angular operators in (231) are self-adjoint on smooth neutral functions. There are polynomials \(u_N,b_N\) of degree at most two, with
\[
 \mathcal M u_N+\mathcal G b_N=0,\qquad
            u_N=1+O(N^{-2}),\quad b_N=6+O(N^{-2}) .                          \tag{233}
\]
The asymptotics hold in every fixed angular derivative norm, uniformly on compact parameter sets. Here is an exact calculation overcoming the possible small eigenvalues of either individual operator. Put \(Z=B\eta,\ t_*=N^2\); in the formal polynomial variable \(Z\) use \(L=-\partial_Z[(B^2-Z^2)(A+Z)\partial_Z]\). Form a five-by-six matrix with columns the coefficients in ascending powers through degree four of \(\mathcal M(1,Z,Z^2),\mathcal G(1,Z,Z^2)\). Its signed five-column minors give a vector in the nullspace by Laplace expansion. In column order, their degrees in \(t_*\) and leading coefficients are
\[
   (6,740/9),\ (5,-200/3),\ (4,-1440),\ (6,1480/3),\ (5,-4160/3),\ (4,2880).
                                                                                \tag{234}
\]
These identities are polynomial in \(A,B,d\). They follow by the displayed degree-two differentiation and ordinary determinants, reproduced exactly in the accompanying polynomial calculation. Divide the vector by \((740/9)t_*^6\); its first and last triples are the coefficients of \(u_N,b_N\), respectively. This proves (233) without a spectral separation assumption. Substitution of \(Z=B\eta\) yields the advertised uniformity also as \(B\to0\).

Testing (231) with this pair gives the quadratic necessary condition
\[
                  4d\langle u_N D\rangle+\langle b_N,T_0\rangle=0 .          \tag{235}
\]
We show its second term has a uniform positive leading part for large first order. In the following estimates an absolute square on a Fourier component denotes its Hermitian scalar norm; opposite characters together give the ordinary real angular average. There are constants \(c_*>0,n_0\) on each compact regular parameter set such that for \(n\ge n_0\) every leading superposition satisfies
\[
       \langle T_v\rangle\ge c_*\langle e^2+h_1^2+2|l|^2\rangle .             \tag{236}
\]
Only the diagonal coefficient \((|e|^2-|h_1|^2)/4-\Re(e\overline{h_1})/6\) in each character requires proof; \(|l|^2/6\) already has positive sign in the real-field sum. Orthogonality reduces to a single scalar \(u\) of unit norm in any character. We prove uniform positivity by considering any putative sequence of increasing \(n\).

Set \(T_k=L_k+P\). The entries are \(e=-Pu,\ h_1=(z-L_k)u\), and
\[
         e+h_1=(z-T_k)u,\qquad (T_k+z)(e+h_1)=(1-C_o)e .                    \tag{237}
\]
The second identity follows by multiplying out (223) [not included]. As \(|P|\le3n^2\), (232) gives \(\|T_k u\|\le 2n\) and \(|\beta|\le1\) from \(|\Im P|=2n|\beta|\). If \(|P|/n\to\infty\), (237) gives \(h_1=-e+o(\|e\|)\) in \(L^2\), yielding (236).

Otherwise take a subsequence with \(P/n\to p_*\in\mathbb C\). Now \(|q|/n\to1,\ z/n\to1\), and (223) [not included] gives
\[
         \|[(T_k/n)^2-1]u\|\longrightarrow0 .                                 \tag{238}
\]
Use the spectral probability measure of \(L_k/n\) on \(u\). It is supported above \(|q|/n\). Factoring the polynomial in (238), the distance of \((\lambda+P)/n\) to \(\{1,-1\}\) tends to zero in mean square. For example its fourth power is at most the squared modulus of the product of its distances to the two roots, so Cauchy–Schwarz gives the assertion. Here \(\lambda\) is the unscaled angular eigenvalue under this measure. Thus \(p_*\) is real and, since \(\Re P<0\), nonpositive. If \(p_*=0\), the real part of \(T_k+z\) is at least \(|q|+\Re P+n\ge n\) for all sufficiently large \(n\). The second row of (237) again gives \(h_1=-e+O(\|e\|/n)\). This step handles arbitrarily small nonzero vertical entries.

Finally take \(-p_*=s_*>0\), using this symbol temporarily only for a limiting number. The angular spectral variable \(\lambda/n\) is within an error tending to zero in \(L^2\) of either \(s_*+1\) or \(s_*-1\). When \(s_*<2\) the latter branch has measure tending to zero by the lower support bound. Relative to \(e=-Pu\), the spectral multiplier of \(h_1\) therefore tends in mean square to \(-1\) on the first branch and \(-1+2/s_*\in[-1,0]\) on any second branch of positive limiting weight. The diagonal quadratic form divided by \(\|e\|^2\) has the corresponding limits for \(r=h_1/e\). For \(-1\le r\le0\),
\[
       (1-r^2)/4-r/6\ \ge\ (1+r^2)/12,
\]
as the difference is \((1+r)(1-2r)/6\). Cauchy–Schwarz handles the errors in the quadratic form. All three sequence alternatives give, for instance, the uniform lower constant \(1/24\) on the two diagonal norms for sufficiently large orders. If it failed one could take a violating sequence, then one of the subsequences just excluded. Fourier summation and the mixed square prove (236).

Use (230),(233) in the weak test defining the second term of (235). Its vertical trace equals \(6(1-N)^2+O(1)\), its horizontal trace is \(O(1+N)\), and its two mixed test entries are bounded by \(C(1+N)\), uniformly on each compact parameter set. Every entry of \(T\) and the determinant is bounded pointwise by a fixed multiple of \(|M_E|^2\). Thus (235) equals \(6(1-N)^2\langle T_v\rangle+O((1+N)\langle |M_E|^2\rangle)\). Equation (236) excludes nonzero \(E\) for all sufficiently large \(n\). This proof uses no lower bound on the distance of the *linearized* orders from resonance.

For fixed unequal spins the remaining \(n\)'s and primitive characters are finite on any compact regular charge interval, by (232). For each such character and order the test (223) [not included] can fail to be invertible at only a discrete subset by §43 [not included]. This proves local finiteness for possible nonlinear exteriors there. The same uniform high-order estimate applies along a punctured interval about \(w=0\), since no estimate in (230)–(238) divides by \(d\), and the linear test extends analytically through zero. The equal-charge point may simply be included as one additional exception for the local Calabi hypothesis. When no first order remains, smooth continuation of the full radial and magnetic system and source-free reconstruction in §40 [not included] give global KLR. Finite agreement is imposed in the marked radial and centered magnetic data relative to the model; this argument does not assert finite determination for arbitrary pairs of nonmodel solutions.

### An open neighbourhood containing linear resonances

We verify the claim by contradiction with a sequence of unequal spins tending to \(A=3/10,\ B=0\) and repeated charges tending to \(w=-4/25\). Three distinct charges are already settled by §40 [not included]. At a nonmodel point let \(n\) be its first joint order. The uniform high-order result bounds \(n\), so pass to a fixed order and the finite list of characters allowed by (232). Normalize the sum of squared norms of their potential functions to one. Equation (223) [not included] gives uniform bounds in every fixed angular Sobolev norm and a nonzero smooth limiting superposition on the homogeneous link. For detail, in a fixed primitive character \(L_k=-\Delta_m-q^2\); the smooth links on the common sphere converge and the scalar fourth-order elliptic equation bounds \(H^{j+4}\) by lower norms with uniform constants. The possible varying physical drifts are smooth here. In the homogeneous limit \(C_o=16/25\) is constant, so at each eigenvalue the quadratic in \(P\) has real roots by its positive discriminant \(C_o^2+4C_o\lambda+4q^2\). The homogeneous drift is a nonzero multiple of the Hopf charge, hence only Hopf-neutral modes survive and \(P=-n^2\). Their eigenvalues are \(L_*=n^2+ns_1\) with \(s_1=\pm4/5\).

For fixed \(N=2n\) the torus-average even potential \(y\) remains bounded along this sequence. If its \(L^2\) norm were unbounded, divide it by that norm and use the first row of (231) and compact elliptic regularity. The smooth sources are bounded from the normalized leading modes, so the second row would give a nonzero common kernel of \(\mathcal M,\mathcal G\) on the limiting homogeneous link. On a common harmonic this requires \(L_*=N^2+Ns_2,\ s_2^2=C_e=32/75\) and \(1+4Ns_2+3s_2^2=0\). Neither sign works for any \(N\ge2\): for the negative sign \(8\sqrt{32/75}>1+3(32/75)\). Thus the averaged even rows pass to the limit. Pairing (231) with constants there yields exactly the homogeneous quadratic mean condition (187) [not included] in the odd direction. In particular it is valid for nonzonal real harmonics as well as zonal ones, by angular integration. One can also use \(\langle D\rangle=n^2(n-2L_*)\) and the plane traces \(m^2,m\) of the constant test to evaluate the two rows directly. At \(d=-2/75\), both coefficients \(B_{n,\pm4/5}\) of (187) [not included] are strictly positive for every \(n\ge1\). Multiplication by \(4n^2-32/75\) gives polynomials with strictly positive coefficients in \(n-1\) for both signs. At \(n=1\) the exact values are \(1719/1675,2199/1675\). The necessary positive-weight sum cannot vanish for the nonzero limiting modes. This contradiction proves existence of the claimed neighbourhood. Its radius is existential.

Holding \(A=3/10\), define \(w(B)\) by the second eigenvalue in (224) [not included] for small \(B\). The simple eigenvalue is continuous (even analytic) by compact elliptic perturbation from \(B=0\); equivalently the min–max brackets of §43 [not included] give its limit directly. At zero it is the \(j=2\) value and \(w(0)=-4/25\). The construction of the actual smooth linearized odd cone solution following (224) [not included] applies at all sufficiently small nonzero \(B\). The neighbourhood just proved gives full source-free KLR uniqueness under the local Kähler hypothesis *on that resonant curve*.

### Explicit second-order failure at the enclosed charge

Finally take \(A=3/10,B=1/1000\) and the charge defined in (221) [not included]. We can exclude an actual order-one departure there directly. First, among all torus characters only the trivial character can carry a leading odd order-one mode at these data. To check the finite weight bound use \(-0.18<w<-0.14\) and (223) [not included] at \(n=1\). If \(\Im P\ne0\), the imaginary part above gives \(\langle L_k\rangle<1,\ |q|,|\beta|<1\). Write \(\Gamma=(1+2A)/3-2w/3>3/5\). At any eigenvalue \(\lambda\ge|q|\) the two real roots in \(P\) of \((\lambda+P)^2-q^2+\Gamma P\) are separated by at least \(\Gamma\). The absolute product of distances to two real roots separated by \(D\) is at least \(D|\Im P|\), by squaring. The difference from (223) [not included] is bounded by \(2B|P|\), so \(|\beta|\le B|P|/\Gamma<0.004\), using \(|P|^2\le5\). For real \(P\) we have \(\beta=0,\ |q|<1\), and (232) gives \(\langle L_k\rangle\le2\) since \(q^2+(1-q^2)\|C_o\|_\infty\le1\). In either case \(|p|\le|q|+\sqrt{2(A+B)}\) gives \(|m_i|\le9\).

In (226) write the numerator as \(W(m_1+m_2)+(U-W)m_1\). On these coarse parameters \(U-W=h(P_*+6A)>0.004\), \(W-9|U-W|>0.09\), and \(2\kappa<1\) by (92) [not included] and charge contraction. Thus every nontrivial character in the bound has \(|\beta|>0.004\), excluding it in both cases. The only remaining angular potential is the neutral eigenfunction of (224) [not included].

Normalize it by \(\langle u^2\rangle=1\), put \(h_1=(1-L)u,\ e=u\). Then \(\langle h_1^2\rangle=\langle C_o u^2\rangle<2/3\) and \(D=u h_1-G(u')^2\), so \(\langle D\rangle=1-2\langle Lu,u\rangle\le1\) and \(\|D\|_1\le1+2\sqrt{2/3}<3\). Equation (231), now with \(N=2,m=-1\), integrated against constants gives
\[
 \langle y\rangle=(1-\langle h_1^2\rangle)/4>1/12,\qquad
 (16-4\bar C_e)\langle y\rangle-8B\langle\eta y\rangle=-4d\langle D\rangle ,
                                                                                \tag{239}
\]
where \(\bar C_e=(1+2A)/3+4d\). The first equation follows since the determinant coefficient \(m^2+m\) in the constant gravitational test vanishes.

Here \(|\langle\eta y\rangle|<16\). For a short rigorous bound set \(M_0=(L-4)^2-4\bar C_e\). The Legendre min–max intervals of §43 [not included] imply \(|(\lambda-4)^2-4\bar C_e|>7/5\) and \((1+\lambda)/|(\lambda-4)^2-4\bar C_e|<5\) on the spectrum. Test the intervals for \(j=0,1,2,3,4\); above \(j=4\) the latter function decreases and the denominator increases. The perturbation \(-8B\eta\) then gives \(\|(1+L)\mathcal M^{-1}\|_{2\to2}<6\) by the inverse series. For the round Legendre operator \(L_*\), \(L=(A+B\eta)L_*-B\nabla\eta\cdot\nabla\). The estimates \(|\nabla\eta|\le1\) and \(\|\nabla u\|\le(\|L_* u\|+\|u\|)/2\) give \(\|(1+L_*)u\|<5\|(1+L)u\|\) for nonzero \(u\). In normalized measure the Legendre expansion gives \(\|u\|_\infty\le\sqrt2\|(1+L_*)u\|\), using \(|P_j(\eta)|\le1\) and \(\sum(2j+1)/(1+j(j+1))^2<2\) by telescoping the upper bound for \(j\ge1\). Hence \(\|\mathcal M^{-1}\eta\|_\infty<43\), and self-adjointness in (231) bounds \(|\langle\eta y\rangle|\le4|d|\cdot43\cdot3<16\).

But \(16-4\bar C_e>14\) and \(-4d\langle D\rangle<0.12\). The second equation in (239) would require its left side, which exceeds \(14/12-0.008\cdot16>1\), to be below \(0.12\). This proves the explicit second-order obstruction. As an independent numerical control, solving the forced neutral Maxwell row in a Legendre trial space and integrating the gravitational equation against a radial test gave residual \(0.218809683241\), with \(\langle u^2\rangle=1\). The contradiction (239) uses the rational bounds and applies to the exact eigenfunction. [Polynomial and numerical checks](verify/solution/check_quadratic_exchange.py)

### Closing every transverse order on an explicit charge interval

In fact the same unequal spins give the full conditional nonlinear result throughout the closed interval
\[
   a=301/1000,\qquad b=299/1000,\qquad -9/50\le w\le-7/50.                    \tag{240}
\]
Every solution there under the local Kähler and global hypotheses of Theorem 42 [not included] is KLR, including (221) [not included]. The preceding order-one proof used just these coarse parameter bounds and applies also at the endpoints. We detail the other orders to give a conclusion at the explicitly enclosed linear resonance with no existential neighbourhood test.

Let \(\Gamma=(1+2A)/3-2w/3>3/5\) and normalize one leading odd angular mode to unit norm. Comparing (223) [not included] with the constant-coefficient polynomial in \(L_k\) shows that some eigenvalue \(\lambda\) of \(L_k\) obeys
\[
 |(\lambda+P)^2-q^2+\Gamma P|\le2B|P|.
\]
As in the order-one test, the separation of the two real roots gives \(2n|\beta|\Gamma\le2B|P|\). This also holds trivially for real \(P\). Thus \(|\beta|\le0.005n\) from \(|P|\le3n^2\). By (232), \(\langle L_k\rangle\le3n^2\) and \(|p|\le|q|+n\). In the drift equation \(\kappa|\beta|=|P_*q-3hp|\), use \(P_*>0.4576,\ \kappa<1/2,\ 3h=0.006\). This gives \(|q|<0.019n\) and
\[
  -\Re P>0.9995n^2,\quad |P|<1.001n^2,\quad
  \|T_k u\|<0.82n,\quad \|e+h_1\|<1.83n.                                    \tag{241}
\]
The third inequality uses \(\|C_o\|_\infty<0.66\) and (232); the fourth follows from (237).

For \(2\le n\le6\), the sharper \(|p|\le |q|+\sqrt{0.301(n^2+2n)}\) bounds \(|m_i|\le13\) using \(\langle L_k\rangle\le n^2+2n\). If \(m_1+m_2\ne0\), then \(|q|\ge0.15-0.013>0.019n\). For \(m_1=-m_2\), any nonzero mode has \(|\beta|>0.004\) by the numerator bound before (239). But the eigenvalue just chosen satisfies \(|\lambda+P|^2\le q^2+(\Gamma+2B)|P|<(0.82n)^2\), so \(\lambda>0.58n^2\). The actual root separation is \(\sqrt{\Gamma^2+4\Gamma\lambda+4q^2}>1.17n\), implying \(|\beta|<0.001\). Thus only the zero character is possible. For that character a spectral value of \((L-n^2)^2\) must lie between \(n^2(c_0-4d_{\max}-2B)\) and \(n^2(c_0-4d_{\min}+2B)\), where \(c_0=8/15\) and \([d_{\min},d_{\max}]=[-3/100,-7/300]\). None can do so for these five orders. To reproduce this finite rational check take the interval \([(A-B)j(j+1)-n^2,(A+B)j(j+1)-n^2]\), take its squared image, and test disjointness from the indicated interval for \(0\le j\le16\). At 16 its lower endpoint is positive with square already above the target, and subsequent intervals go farther out. The program checks all endpoints exactly.

For \(n\ge7\) use the tests (233) normalized by the constant coefficient of \(b_N\). With this normalization throughout (240),
\[
 \|u_N\|_\infty<0.501,\quad
 \|b_N-1\|_\infty<0.001,\quad |b_N'|<0.000502,\quad |L b_N|<0.001.           \tag{242}
\]
For an exact certificate let \(c_j\) be the six signed cofactor polynomials in (234), indexed from zero. Substitute the rational \(A,B\) of (240). The eleven polynomials \(c_3\) and \(c_3/2\pm c_j\), \(j=0,1,2,4,5\), are strictly positive on \(t_*=N^2\ge196,\ d_{\min}\le d\le d_{\max}\). For each polynomial \(F\) make the substitutions \(t_*=196+v,\ d=(d_{\min}+d_{\max}k)/(1+k)\) and multiply by \((1+k)^{\deg_d F}\). The script expands it over the rationals and checks strict positivity of every nonzero coefficient, including its constant term and a coefficient at the top possible \(k\)-degree (also checked by the endpoint evaluation). This proves the sign throughout the closed interval. Now \(|Z|=|B\eta|\le0.001\), \(|G'|\le0.603\), \(G\le0.301\); the coefficient bounds just obtained give (242) directly.

By (241), \(\|e+h_1\|\le0.27\|e\|\) in every mode and hence in their real superposition. Put \(X=\langle e^2\rangle,Y=\langle |l|^2\rangle\) and \(S=e+h_1\). The identities
\[
 T_v=e^2/6+eS/3-S^2/4+|l|^2/6,\qquad
 T_h=e^2/6-2eS/3+S^2/4+|l|^2/6
\]
give explicit bounds in (235). In detail, the lower coefficient of \(X\) in \(\langle T_v\rangle\) is \(1/6-0.27/3-0.27^2/4\), and \(\langle|T_v|\rangle\) is bounded with the plus signs. For \(\langle|T_h|\rangle\) use \(1/6+2(0.27)/3+0.27^2/4\). The mixed component of \(T\) is \(Sl/2\) and \(\langle|D|\rangle\le1.27X+Y\). With the Hessian entries following (230), the absolute mixed contraction is at most \(2|m|\sqrt{\max G}\sup|b_N'|\langle |Sl|/2\rangle<0.001|m|(X+Y)\). Inserting these bounds, (242) and \(4|d|\le0.12\) in (235) gives the following lower bound for its left side:
\[
  [0.055m^2-0.38|m|-0.10]X+[0.16m^2-0.18|m|-0.08]Y,\qquad m=1-2n .
\]
Both brackets are strictly positive and increasing in \(|m|\ge13\). A nonzero leading form has \(X>0\), by the noncritical vertical-entry formula. This excludes every \(n\ge7\). Together with (239) and the five finite order tests, no first joint departure at any order is possible throughout (240). Smooth flat continuation and the standard end in §40 [not included] finish the global identification. [Complete rational certificates and independent residual](verify/solution/check_quadratic_exchange.py)
*[SD lines 3821–3915: §46 (Claim B)]*

## 46. Global STU uniqueness at generic charges for every fixed spin pair

**Theorem 45.** Fix *any* pair of intrinsic spherical spin parameters \(a,b\) for which the physical KLR charge domain (92) [not included] is nonempty. In that two-dimensional charge domain there is a full-measure residual set on which the smooth marked future horizon alone determines the signed-scale KLR solution on an exterior collar of its spherical cover. With the globally hyperbolic smooth global-AdS domain and regular compact future cut of Theorems 25–26, the whole exterior is the unquotiented positive-scale KLR black hole. Both rotations, exterior timelikeness and separability follow. This includes prescribed unequal spins and prescribed equal spins. It requires no local Kähler geometry assumption. At each fixed spin pair we may also restrict to any line of charge triples through zero on which none of the three entries vanishes identically. On that line at most countably many regular amplitudes can be exceptions. At equal spins this last statement holds for *every* charge line. Sections 46–47 [§47 not included] prove these assertions.

The restriction on the spin pair in earlier generic arguments is material. A countable union of proper analytic subsets of four-dimensional parameter space can contain an entire fixed-spin charge plane. Section 44 removed this possibility for rotational symmetry. We address the remaining invariant metric and magnetic perturbations together. All the differential equations below come from varying the general Kähler and magnetic fields of the timelike system. Only the reference cone has the specified radial form. [Full STU reconstruction and field equations, §2.1](https://arxiv.org/abs/2311.06124) · [Metric, Maxwell, species and spectral checks](verify/solution/check_neutral_charges.py)

### Invariant variables at one transverse order

Use the cone (101), (144) [not included] with \(x=\rho,\ S=1,\ E=x\partial_x,\ K=\partial_\psi\). Write \(L\) for the nonnegative horizontal scalar Laplacian on the invariant functions on its compact angular sphere. At unequal spins use the full intrinsic torus. Then \(L=-\partial_\eta(G\partial_\eta)\) with smooth axial conditions. At equal spins use just the Hopf circle, so all smooth functions on the round quotient two-sphere are included and its degree-\(j\) eigenvalue is \(a j(j+1)\). In each case \(L=-\Delta_m\) restricted to these functions, with the link metric and measure in (101). Its only zero eigenfunctions are constants. Use the physical regular angular sections of the three-sphere for Sobolev norms. This avoids imposing separate surface boundary conditions at unequal-weight axes.

At positive transverse order \(n\) the affine radial generator and \(E\) differ on the base by a translation in the angular group just specified. Thus their weights coincide on invariant tensors. The cone complex structure \(I\) satisfies \(IE=K\) in the convention \(d^c=-d\circ I\). Both \(E,K\) are real holomorphic. The Beltrami differential of an arbitrary invariant complex-structure perturbation is \(\bar\partial\)-closed by linearized integrability. The antiholomorphic vector \((E+iK)/2\) has Lie derivative \(n/2\) on this tensor. In a holomorphic frame of the holomorphic tangent bundle its Dolbeault Cartan formula is \(\bar\partial\iota+\iota\bar\partial\). Dividing the contraction by \(n/2\) yields a global homogeneous vector generating the change of complex structure. Use its real coordinate gauge. On the resulting closed invariant \((1,1)\) forms, successive conjugate Cartan contractions give scalar \(dd^c\) potentials, as in §§18 and 20 [§20 not included]. The nonzero weights are \((n+1)/2\) for the Kähler variation and \(n/2\) for each centered magnetic variation. These operations are equivariant on the punctured cone. We may therefore work at fixed complex structure with
\[
 \delta J=dd^c(x^{n+1}u),\qquad \delta D_i=dd^c(x^n p_i),\qquad
 D_i^0=c_i d\sigma,\quad c_i=k_i/6,\quad \sum c_i=\sum p_i=0 .                \tag{243}
\]
Here \(u,p_i\) are unrestricted smooth invariant angular functions. The pure coordinate changes are on the timelike cone initially. For a pure gauge full spacetime variation, its smooth representative of the required dilation weight at the future horizon follows by the inhomogeneous Killing transport and extraction (85).

Set \(C_0=(1-G'')/3\) and let \(S_c=\Pi\operatorname{diag}(c_i)\) on the traceless species plane, with \(\Pi\) the orthogonal projection. Use the following scalar angular operators:
\[
 M=(L-n^2)^2-n^2 C_0,\qquad
 B=n^4-n^2+2n^2 L-3L^2,\qquad b_n=4n^2 .                                    \tag{244}
\]
The full projected Maxwell equation and gravitational integrability equation give the necessary square system
\[
 \begin{aligned}
 (M\mathrm{id}+b_n S_c)p+\tfrac13 c B u&=0,\\
 (H_n-\tfrac12 q L^2)u-\tfrac16 B(c\cdot p)&=0,\qquad q=c\cdot c .
 \end{aligned}                                                                 \tag{245}
\]
The dot product here is bilinear for complex parameters. \(H_n u\) is by definition \(x^{3-n}\) times the variation of \(-{\cal P}_{\min}/24\) in the potential \(x^{n+1}u\), with the minimal curvature expression in (209) [not included]. It depends on the spins and on \(n\) alone. The scalar Laplacian in the minimal expression occurs twice on the scalar curvature, with coefficient \(1/2\), and \(\delta R=-\Delta_h^2(x^{n+1}u)\) up to terms of order at most two. Consequently the principal angular part of \(H_n\) is \(L^4/48\). In particular, for fixed spin and order,
\[
 \Re\langle H_n v,v\rangle\ \ge\ c_*\|v\|_{H^4}^2-C_*\|v\|_2^2 .              \tag{246}
\]
Indeed the principal term pairs to \(\|L^2 v\|^2/48\), and integration by parts bounds the order-at-most-seven remainder by \(C\|v\|_{H^4}\|v\|_{H^3}\). This uses smooth coefficients of the cone differential operator on the full compact link before taking invariants. The same estimate holds for the real part after multiplication of the operator by \(1+i\) or \(1-i\). No self-adjointness of the lower orders of \(H_n\) is needed.

### Deriving both mixed terms and the term quadratic in charge

The terms involving only \(p\) in (245) are (160) [not included], (161)–(162) [not included]. The full equations that also vary the metric have a short derivation in fixed complex coordinates. Write \(d\mu_h=J^2/2\) in complex orientation, and \(\operatorname{tr}D\) for the trace of its associated Hermitian endomorphism. The left side of (208) [not included] for the centered species is
\[
 \tfrac12\Delta_h\operatorname{tr}D_i
    -\frac{{\cal R}\wedge D_i}{3d\mu_h}
    +\frac{\Pi(D_i\wedge D_i)}{d\mu_h},
\]
using the polarization of the complex two-dimensional determinant. Keep \(D_i=c_i d\sigma\) fixed. Its wedge square and its wedge with the unvaried cone Ricci form are zero. For an invariant potential \(x^s v\) the Hermitian endomorphism of \(dd^c(x^s v)\) has diagonal entries \(x^{s-1}s^2 v\) and \(x^{s-1}(s-L)v\). The mixed entry has the same power of \(x\) and contracts against that of \(x^{s'}v'\) with sphere integral \(s s'\langle v,Lv'\rangle\) after factoring out both powers. These expressions follow by differentiating \(d^c(x^s v)=x^s(sv\sigma+d^c_\Sigma v)\), using the transverse surface complex structure. They apply also to nonaxisymmetric functions in the homogeneous Hopf quotient.

Put \(v=(n+1)^2u,\ h=(n+1-L)u\), so that the two metric entries are \(x^nv,x^nh\). The trace of the reference magnetic form changes by \(-c_i x^{n-1}h\). The metric variation of the Laplacian on \(1/x\) is \(-x^{n-2}(v-h)\), because the two entries of \(dd^c(1/x)\) are \(1/x^2,-1/x^2\). Finally \(\delta {\cal R}=-dd^c[x^n(v+h)]/2\) by the Hermitian volume formula. Multiplying the Maxwell variation by \(2x^{2-n}\) leaves the additional term
\[
 c_i\{-(v-h)-[n(n-1)-L]h+n^2(v+h)/3\}=c_i B u/3 .
\]
Only the second term differentiates the angular magnetic trace. The fact that \({\cal R}\) on the cone is horizontal matters for this cancellation even when its coefficient depends on angle.

For the gravitational row use (209) [not included], valid on a general Kähler base by the species decomposition of the source integrability equation (154) [not included]. Test its double divergence against a compactly supported scalar. If \(D\) has Hermitian endomorphism \(N\), and the test function has complex Hessian endomorphism \(P\) defined by \(dd^c\), the weak integrand is
\[
 d\mu_h\,\operatorname{tr}\{P[s(N-s\mathrm{id})-(\det N)\mathrm{id}/6]\},
                  \qquad s=\tfrac12\operatorname{tr}N .
\]
The real Hessian paired with a Hermitian tensor in (154) [not included] gives exactly this complex trace. At the horizontal rank-one reference write \(N=(c_i/x)\operatorname{diag}(0,1)\). For the variation of the metric endomorphism with entries \(v_g,h_g,m_g\), and test Hessian entries \(V,H,m_P\), the derivative of this density at fixed \(D\), divided by the unvaried volume, is
\[
 \frac{c_i^2}{4x^2}
  [v_g H+h_g V-2\Re(m_g\bar m_P)-2h_g H] .                                  \tag{247}
\]
To check, put the metric perturbation equal to \(I+\epsilon U\) in an initially unitary frame. Both \(P,N\) acquire the inverse matrix on their left, and the volume acquires \(\det(I+\epsilon U)\). The determinant of the rank-one \(N\) remains zero. Differentiating gives (247), including the two real mixed planes.

For the angular row pair a metric potential \(x^{n+1}u\) with a test potential of dual exponent \(d=1-n\). This rule follows by integrating in \(t=\log x\). The volume is \(x^2dt\,d\mu_m\), the output scales as \(x^{n-3}\), and every test Euler derivative integrates by parts with factor \(1-n\). Thus a compactly supported radial test gives precisely the angular polynomial evaluated at this dual exponent. With angular spectral variable \(z\) for \(L\), the bracket in (247) integrates on the link to the polynomial
\[
 (n+1)^2(d-z)+(n+1-z)d^2-2(n+1)d z-2(n+1-z)(d-z)=-2z^2 .
\]
Summing over species yields \(-q L^2/2\). For a magnetic potential at fixed metric the derivative of the same stress has bracket
\([-(n-z)d^2+(n-z)(d-z)+2ndz-n^2(d^2+d-z)/3]/2=-B(z)/6\)
after removing \(c_i\). This recovers the other mixed coefficient independently from (162) [not included]. These polynomial identities require neither \([L,C_0]=0\) nor a restriction to a finite set of harmonics. [Exact matrix variations and independent finite-metric calculation](verify/solution/check_neutral_charges.py)

### Removing the invariant kernel on a fixed-spin charge plane

For each \(n\) the system (245) is an entire analytic Fredholm family in the two complex components of \(c\). Use \(H^8\) for \(u\), \(H^4\) for each \(p_i\), and scalar \(L^2\) range spaces, restricted to the invariant angular functions. The fourth-order mixed map from \(u\) is compact into \(L^2\). The triangular operator left after its removal has Fredholm diagonal blocks of index zero, by comparison with powers of \(1+L\) and (246). Its remaining off-diagonal block is bounded. At \(n=1\), constants in \(u\) are the known one-dimensional radial scale, and \(B1=H_1 1=0\). Indeed varying \(J\) by \(dd^c(x^2)\) changes the affine slope of \(S\) in moment gauge, while \(d\sigma\) is unchanged by this radial coordinate change. The signed-slope models solve the full equations. At this order remove the mean of \(u\) and project the gravitational output orthogonally to constants. Removing these single dimensions in domain and range preserves the zero index. Injectivity of the projected system suffices for the physical comparison after matching the scale by (86c).

The following complex parameter test treats all invariant angular frequencies simultaneously at any prescribed \(n\). Write \(h_3=\sum c_i^3\). On the species plane,
\[
 S_c^2=q\,\mathrm{id}/6,\qquad c\cdot S_c c=h_3 .
\]
Choose \(q=-R<0\). Any \(h_3\) is admissible for this algebraic test by taking the three roots of \(s^3-qs/2-h_3/3=0\). The Maxwell block is invertible since \(M\) is self-adjoint on its invariant domain and \(M^2+b_n^2 R/6>0\). Eliminating it without commuting \(B\) across \(M\) gives
\[
 \left[H_n-\frac q2 L^2+
   \frac1{18} B(qM-b_n h_3)(M^2-b_n^2 q/6)^{-1}B\right]u=0,                \tag{248}
\]
with the output projection at order one. The order of the factors matters at unequal spins. These complex charges are used only in the polynomial system (245).

Choose \(R\) large enough that \(\Re\langle H_n u,u\rangle+R\|Lu\|^2/2>0\) for every nonzero \(u\in\ker B\) in the chosen domain. This kernel is finite-dimensional since \(B\) is elliptic. It contains no kernel of \(L\), since \(B(0)=n^2(n^2-1)\) and the constant direction has been removed at order one. Next let \(h_3=-D\), \(D\to+\infty\). Suppose kernels existed for an unbounded sequence and normalize \(\|u\|=1\). Set \(J_R=(M^2+b_n^2 R/6)^{-1}\). Taking the real part of the pairing of (248) with \(u\) gives a bound
\[
 c\|u\|_{H^4}^2+ b_n D\|J_R^{1/2}B u\|^2/18\ \le\ C(R,n).
\]
Here the negative-order operator \(M J_R\) is compact on \(L^2\). More explicitly its pairing on \(Bu\) costs at most \(\epsilon\|u\|_{H^4}^2+C_\epsilon\|u\|^2\): discard a finite spectral subspace of \(M\) to obtain arbitrarily small operator norm, and transfer \(B\) to the smooth eigenfunctions on that finite subspace. This proves the bound by (246). A subsequence converges weakly in \(H^4\) and strongly in \(H^3\), to a unit vector \(u_*\in\ker B\). The order-eight principal quadratic form is weakly lower semicontinuous, and its lower orders pass to the limit by integration by parts and strong \(H^3\) convergence. The term with \(M J_R\) converges by compactness and \(Bu\rightharpoonup0\). Dropping the nonnegative last term now contradicts the specified strict inequality on \(\ker B\). Thus an invertible point exists for the normalized problem at this spin pair and order.

Local finite-dimensional kernel reduction as in (87) gives a proper complex analytic exceptional set in \(\mathbb C^2\). It cannot contain a real open charge patch: holomorphic identity in both variables would propagate noninvertibility to the invertible point in this connected complex parameter plane. Its restriction to the real regular charge plane is closed, of measure zero and nowhere dense. Take the countable union over orders. At unequal spins Section 44 already removes the noninvariant coefficients for generic charges at these same spins. At equal spins it removes the nonzero Hopf weights. An invariant pure reconstruction with also \(u=p=0\) has at most a real holomorphic top-form difference in the time curvature. The cone coordinates (34) [not included] use \(x\) in place of \(s\rho/(1+s\rho)\), as follows either by the cone limit or by differentiating the logarithms. The puncture is removable for its holomorphic coefficient. Every holomorphic monomial top form has strictly positive common phase weight. Invariance under the torus, or under the homogeneous Hopf phase, makes this difference zero. The remaining exact stationary time change is pure gauge.

It follows that at generic charges every positive-order difference is a stationary coordinate variation once its first-order scale has been matched. The Gaussian-null cut alignment (93)–(94), smooth continuation in §22 and global selection in §27 give Theorem 45 on the full fixed-spin charge plane. In particular the separability of both the metric and the magnetic fields is a conclusion even in the neutral sector. Section 47 [not included] gives the more precise assertion on charge lines.

*[Omitted from this document: SD lines 3916–5591 (SD §§47–65).]*

*[SD lines 5592–5670: §66 (Claim A)]*

## 66. The Hopf rotation at every regular homogeneous STU horizon

**Theorem 66.** Let a smooth supersymmetric future Killing horizon have regular homogeneous spherical KLR intrinsic data. The three horizon scalars may all be different. On the spherical cover, the Hopf circle of the near-horizon data preserves the metric, scalars and all three field strengths on an actual outer collar. No exterior isometry, separability, global timelikeness, perturbative assumption or restriction on the homogeneous charge parameters is needed. Under the conformal-domain hypotheses of §26 this circle acts on the whole exterior if the signed spinor scalar has weakly fixed sign there, or if the bosonic fields are analytic on the open exterior. The collar assertion uses only smoothness.

The indicial calculation treats the Kähler metric and both relative STU fields together. All the squared radial exponents of their potential system on the **untwisted** cone are real. The change to a regular future-horizon chart is decisive for the circle conclusion. The surviving Hopf-invariant sector still contains the nonlinear one-rotation collars of §49 [not included], so recovery of a second rotation on a general such collar would be false. No example of theirs has been completed to the required conformal boundary. [STU and horizon conventions](https://arxiv.org/abs/2311.06124) · [Near-horizon data](https://arxiv.org/abs/0708.3695) · [Exact determinant and independent check](verify/solution/check_hopf_stu.py)

### The homogeneous angular matrix

Use the common spin \(0<a=b<1\), with the three numbers \(k_i\) of (92) [not included]. Conjugating the character if necessary, let \(m\ge0\) be its half-integral right Hopf weight in the primitive sphere marking. The left spin is \(j=m,m+1,\ldots\). Define
\[
 q=am,\quad L=a[j(j+1)-m^2],\quad S=1+2a,\quad
 g_i=(S+k_i)/3,\quad b_i=\sqrt{g_i},\quad c_i=k_i/6 .                        \tag{379}
\]
Here \(L\) is the eigenvalue of the horizontal operator in (338) [not included], as follows from the round-sphere harmonic calculation preceding (80) [not included] and the homogeneous link (101). Each \(g_i>a\) by positivity of \(1-a+k_i\), and \(\sum g_i=S\). Write \(b,c\) for the three columns. For a squared radial exponent \(T\), use \(v=L+q^2-T\) and \(p=v-L\). In a single angular representation the differential blocks of (340) [not included] are scalar polynomials except for the constant two-dimensional species matrix. Put \(r_c=\sum c_i^2,\ h_c=\sum c_i^3\). The determinant of (340) [not included] multiplied by 48 is
\[
 \begin{split}
 D(v)={}&[Q(v)-24r_c(L^2-q^2)]\,[M^2-8r_c p^2/3]
          +\tfrac83 B^2(r_cM+4p h_c),\\
 M={}&v^2+Sp/3-q^2,\qquad B=v^2+(1-4L)v-L+3q^2 .                          \tag{380}
 \end{split}
\]
Indeed \(S_c^2=(r_c/6)\mathbf1\) on the species plane, \(c^tS_c c=h_c\), and taking the adjugate of its two-by-two block gives this formula also when that block is singular. Here \(Q=48H(T)\). In the cone curvature calculation (80) [not included] substitute \(C=1/a,\ m=q/a,\ L_{(80)}=L/a,\ s=1+\sqrt T\) and divide by \(C^4\). Only even powers of \(\sqrt T\) occur. In descending powers of \(v\) the five coefficients are
\[
 \begin{gathered}
 1,\quad 2+4S/3,\quad 1+8S/3-10SL/3-10q^2,\\
 4S/3-14SL/3-(4S+2)q^2,\qquad
 S^2 L^2+(6Sq^2-4S/3)L+9q^4-(S-1)^2q^2.                                  \tag{381}
 \end{gathered}
\]
This normalization is also obtained directly from (341)–(342) [not included] at unit cone radial coefficient and horizontal curvature parameter \(a-1\).

For \(j\ge m+1\), define a real symmetric eight-by-eight matrix in block sizes \((1,3,3,1)\). Its diagonal and upper adjacent blocks, in order, are
\[
\begin{split}
 &-3q-1,\qquad
    -q\mathbf1+\operatorname{diag}(2g_i-S)-bb^t,\qquad
      q\mathbf1-bb^t,\qquad 3q+2a,\\
 &\sqrt{L+q}\,b^t,\qquad \sqrt{L-q}\,B_b,\qquad
           \sqrt{L-3q-2a}\,b,\qquad
 (B_b)_{ii}=0,\quad (B_b)_{ij}=b_k\quad(\{i,j,k\}=\{1,2,3\}).
                                                                            \tag{382}
\end{split}
\]
All other upper blocks vanish. In particular \(L-3q-2a=a(j-m-1)(j+m+2)\ge0\). Then
\[
                        D(v)=\det(v\mathbf1-\mathsf H),                     \tag{383}
\]
where \(\mathsf H\) is (382).

Here is a polynomial verification of (383), specifying the entire calculation. Index the block basis by the empty set, the three singletons, the three two-element sets labelled by their missing element, and the full set. In an edge adding index \(i\), the symmetric off-diagonal entries are \(b_i\sqrt{d}\), with \(d=L+q,L-q,L-3q-2a\) according to the level. A diagonal similarity replaces these by upper entry \(g_i\) and lower entry \(d\). Namely take the diagonal factor for a subset to be the product of its \(b_i\) divided by the square root of the product of the preceding level factors \(d\); conjugate by its inverse on the left. Inside the singleton and missing-element blocks the off-diagonal entries become \(-g_j\) and \(-g_i\), respectively, in row \(i\), column \(j\). The diagonal is unchanged. This gives a matrix \(A\) with linear polynomial entries and extends the determinant identity to a vanishing edge by continuity. Compute the minor on its first \(k\) rows and columns \(J=(j_1,\dots,j_k)\) in increasing order by
\[
 f(\varnothing)=1,\qquad
 f(J)=\sum_{i=1}^k(-1)^{k+i}(v\delta_{k,j_i}-A_{k,j_i})
                                      f(J\setminus\{j_i\}).                  \tag{384}
\]
Use one-based indexing in this formula. Substituting \(S=\sum g_i,\ 2a=S-1,\ c_i=(g_i-S/3)/2\) in (380), subtract that polynomial from the final minor. All 456 monomial coefficients present in the expanded final minor agree, with zero residual over \(\mathbb Q[g_1,g_2,g_3,L,q,v]\). The accompanying program implements (384) in the rational polynomial ring. It also derives (381) from the independent curvature recurrence and compares the real symmetric eigenvalues with the determinant of the original three metric and Maxwell rows at complex ingoing weights. [Reproducible coefficient calculation](verify/solution/check_hopf_stu.py)

At \(j=m\), the last level factor in (382) can be negative. Use the *polynomial* representation above. Since \(L=q\), the middle connection has zero lower block. Thus the characteristic polynomial splits into two four-dimensional factors. The first uses the first two diagonal blocks and the ordinary real symmetric coupling \(\sqrt{2q}\,b\). In the second use the formal upper and lower entries \(b\) and \(-2(q+a)b^t\) between the last two blocks, before the similarity removing \(b_i\). The two directions orthogonal to \(b\) have eigenvalue \(q\). In the remaining two-dimensional block the characteristic polynomial is
\[
     (v-q+S)(v-3q-2a)+2(q+a)S=(v-q)(v-3q+1).
\]
Thus the last four roots are \(q,q,q,3q-1\), including multiplicities. The calculation is valid also at \(q=0,j=0\). Every root of (380) is real throughout the physical harmonic range, including at degenerate eigenvalues. The proof uses no continuity argument based on a numerical gap.

### The physical horizon and the remaining isotropy

A first non-Hopf-invariant coefficient of a smooth solution in normalized Gaussian-null dilation has some integer order \(n\ge1\) and nonzero total right weight. Its complex exponent in the untwisted cone is \(z=n+i\beta\), where, up to orientation,
\[
 \beta=-\frac{q}{\kappa}\left[(1-a)^2-\frac{\sum k_i^2}{6}\right].
                                                                            \tag{385}
\]
The square bracket is strictly positive: the domain \(k_i>-(1-a),\ \sum k_i=0\) is the open triangle whose maximum of \(\sum k_i^2\) on its closure is \(6(1-a)^2\). By regularity \(\kappa>0\). Thus \(T=z^2\) is nonreal whenever \(m\ne0\). Lower Hopf-invariant coefficients give only invariant sources at the first potentially noninvariant order. The nonzero-weight equations there are the homogeneous linearization on the exact cone. Cartan contraction with the two complex Euler fields eliminates the change of complex structure and supplies the potentials used in (340) [not included]; all the relevant divisors are proportional to \(z\pm q\) or \(z+1\pm q\), nonzero by (385). The construction in §§18, 20, 46 [§20 not included] is on the whole punctured spherical cone and preserves each total character. Harmonic projection therefore leaves (380) as a necessary condition for any nonzero metric or centered-field potential there. Equations (382)–(385) exclude every such component.

With these potentials zero, the traces fix the electric potentials and scalars. The only independent time-curvature change is the real part of a holomorphic top form. Its coefficient extends through the puncture on the complex two-ball and its monomials have real dilation weights, incompatible with the nonzero drift. A residual time shift is a coordinate change. The joint spacetime variation is consequently pure gauge. At order one its noninvariant Gaussian-null representative can be removed by a single real change of cut (93)–(94), projecting out its Hopf average. At higher orders the normalized Gaussian-null radial gauge equations (93) have no such pure-gauge coefficient. This is the same horizon comparison as in §22 and involves all bosonic fields. An irrational Hopf translation of the resulting angular labels preserves every jet. The smooth comparison theorem of §22 gives exact equality on a collar; the iterates of this translation act on the same collar and their closure gives the circle action. The two global alternatives follow by the continuation, completeness and period argument at the end of §28, which used only the existence of this local compatible circle.

For a neutral coefficient of positive sphere degree, \(j\) is integral, \(q=0\), and (382) gives the explicit necessary restriction
\[
 |a j(j+1)-n^2|\le\Big(\sum_i\sqrt{g_i}\Big)\sqrt{a j(j+1)}+2S .           \tag{386}
\]
Indeed the norm of the block diagonal part is at most \(2S\). The off-diagonal part is a sum over the three indices of flips of the corresponding subset membership. For each index the four pairs are disjoint and their edge weights are at most \(\sqrt{g_i L}\). This proves (386) at every order. All left weights of a surviving neutral harmonic are allowed by this necessary test. Its roots alone do not establish a nonlinear germ. The post-cutoff search on STU horizons and transverse deformations returned zero records for its terms. [Archived search] [not included: `../sources/search_hopf_stu_dec.xml`]

*[Omitted from this document: SD lines 5671–6485 (SD §§67–79).]*

*[SD lines 6486–6567: §80 (Claim A)]*

## 80. Smooth continuation of a spacetime symmetry through interior null points

**Theorem 80.** In minimal or physical STU theory, take the smooth connected conformal domain of Theorem 25. A germ of a spacetime Killing vector commuting with the supersymmetric generator \(V\) and preserving the bosonic fields extends uniquely to the entire open exterior. Its flow is complete. A periodic local action on a collar gives a global periodic action. This includes smooth sign-changing exteriors. More locally, two stationary solutions coinciding to infinite order across a regular timelike sheet of \(V^2=0\), in common stationary spacelike Gaussian normal coordinates, coincide near every point of the sheet. The sheet may be a coordinate patch. The global statement uses the codimension estimate in §28 and simple connectivity of the domain.

In particular every regular homogeneous spherical horizon in either theory forces a global Hopf rotation, for every common spin and all allowed STU charges. For a compact Nil or locally \(\widetilde{SL}(2,\mathbb R)\) horizon with positive electric parameter the central circle is global. Such a cut with **positive underlying quotient genus is impossible**, even at resonance (450) [not included], allowing sign changes of the spinor scalar. These applications use Theorems 66, 76 and 77 [Theorems 76, 77 not included]. A second rotation for all spherical exteriors does not follow.

### Order of the degenerating direction

At a regular point in the sense of (140) let \(x\) be signed spacelike Gaussian normal distance to the timelike sheet, oriented into the comparison side. Extend stationary coordinates \((v,y)\), \(V=\partial_v\), by the normal geodesics. The geodesic flow commutes with \(V\). Choose a small spacelike three-dimensional slice of the sheet for the labels \(y\). In these coordinates
\[
 g=dx^2-f^2dv^2+2\beta\,dv+\gamma,\quad
 b=|\beta|_\gamma^2,\qquad
 p=\gamma^{-1}-\frac{\beta^\sharp\otimes\beta^\sharp}{b+f^2}.                 \tag{457}
\]
Here \(\beta,\gamma\) are tangential in the three labels, \(\gamma>0\), and \(p\) is the tangential stationary cometric. This is direct block inversion. Set \(\theta=\beta|_{x=0}\), nonzero, and choose an \(x\)-independent frame \(H_1,H_2,T\) with \(H_1,H_2\) spanning \(\ker\theta\), \(\theta(T)=1\). If \(n=\partial_x\), then at the sheet \(n=\pm\nabla f/|df|_g\). In \(V^\perp/\langle V\rangle\) it is parallel to \((d_Hf)^\sharp\). For either \(H_i\),
\[
 \partial_x\beta(H_i)|_0=dV^\flat(n,H_i)|_0=0.
\]
Indeed \(g(V,n)=0\) throughout the normal chart. At \(f=0\), \(dV^\flat\) on two horizontal vectors is \(\star_3 d_H f\) by (132), (140); adding \(V\) to either representative has no effect because \(\iota_V dV^\flat=-d(V^2)=0\) there. The horizontal representative of \(n\) annihilates that two-form by contraction. Hence \(\beta=(1+b_1(y)x)\theta+O(x^2)\). In the dual frame of \((H_1,H_2,T)\) the matrix is consequently
\[
 p=\begin{pmatrix}
 B(x,y)&x^2 d(x,y)\\
 x^2d(x,y)^t&x^2 c(x,y)
 \end{pmatrix},\quad B(0,y)>0,\qquad c(0,y)=(\partial_x f|_0)^2>0 .           \tag{458}
\]
For the last coefficient use \(p^\sharp\beta=f^2\beta^\sharp/(b+f^2)\) and \(p(\beta,\beta)=f^2 b/(b+f^2)\). All divided coefficients are smooth. An order-one rotation of the kernel line in the stationary cometric would generally give an order-\(x\) mixed term. The spinor identity excludes it in these normal coordinates.

### A localized estimate on one side

Work in a fixed relatively compact ball \(|y|<1\) of these coordinates after rescaling it. Write \(\psi=1-|y|^2\), \(\varphi=\log(\psi/x)\), \(h=e^{\tau\varphi}\), on \(0<x<\epsilon\psi\). Bounds below hold up to the closed label ball, chosen inside a larger chart. Let \(P=\mathrm{div}(p_* d)\) in product coordinate density, \(p_*=\partial_x\otimes\partial_x+p\). For test functions compactly supported in that region, small fixed \(\epsilon>0\), and all large \(\tau\),
\[
 \|hPu\|^2\ \ge\ c_0\tau\!\int h^2\!
 \left(\frac{|\partial_xu|^2+\sum_i|H_i u|^2}{x^2}
       +|Tu|^2+\frac{\tau^2}{x^4}|u|^2\right)dx\,dy .                         \tag{459}
\]
In particular the unweighted-in-\(x\) derivative along \(T\) is controlled. It occurs in lower-order spacetime couplings even though its coefficient in the principal quadratic form vanishes on the sheet.

Here are details of the commutator, including the lateral boundary of the patch. In the frame \({\cal E}=(\partial_x,H_1,H_2,xT)\), \(p_*\) has a bounded, uniformly positive matrix with smooth bounded coefficients. Its structure constants in this frame are \(O(1/x)\), including those from \([H_1,H_2]\) and \([\partial_x,xT]\). Put \(Z=p_*^\sharp d\varphi\) and \(q=p_*(d\varphi,d\varphi)\). With \(w=hu\) the symmetric and skew parts of the conjugated operator are \(S=P+\tau^2 q\) and \(A=-\tau(2Z+\mathrm{div}Z)\). Identity (110) applies in this smooth coordinate density at \(x>0\).

First use \(\varphi_0=-\log x\). In the \(x\)-independent frame its gradient contribution \(-2{\cal L}_{Z_0}p_*\) is \(4x^{-2}\partial_x\otimes\partial_x+2\partial_xp/x\). The \(TT\) entry of the second term is \(4c(0,y)+O(x)>0\). Its horizontal-horizontal error is \(O(1/x)\) and its off-diagonal entry is \(O(1)\). Thus in the scaled frame it is bounded below as a quadratic form by \(-C x^{-1}\mathrm{id}\), keeping the positive normal and vertical parts if desired. Also \(2Z_0(q_0)=4/x^4\).

Adding \(\log\psi\) changes the Lie derivative in the scaled frame by at most \(C\epsilon/x^2\) and \(2Z(q)\) by at most \(C\epsilon/x^4\). To verify the bounds directly, the first through fourth ordinary label derivatives of \(\log\psi\) are bounded by \(C_j\psi^{-j}\). Each scaled derivative of order \(j\) is bounded by \(C_j\epsilon x^{-j}\) on the indicated region, including derivatives falling on the smooth frame coefficients. Thus \(Z-Z_0\) has frame coefficients \(O(\epsilon/x)\) and first scaled derivatives \(O(\epsilon/x^2)\). In its Lie derivative of \(p_*\), commutation with a frame vector costs at most another \(C/x\). Moreover \(q=x^{-2}+p(d\log\psi,d\log\psi)\); the second summand and its first scaled derivatives are bounded by \(C\epsilon^2 x^{-2}\) and \(C\epsilon^2 x^{-3}\). These bounds give the two claimed errors. In ordinary coordinates \(|P(\mathrm{div}Z)|=|P^2\varphi|\le C x^{-4}\), using bounded coefficients and the derivative estimates through order four. The zeroth-order commutator in (110) is therefore at least \((4-C\epsilon-C/\tau^2)\tau^3/x^4\).

To supply all scaled derivatives, integrate \(P\) once by parts against \(w/x^2\), taking the real part. Uniform positivity in the scaled frame, \(q\le C/x^2\) and \(P(x^{-2})=6x^{-4}\) give
\[
 c\|x^{-1}{\cal E}w\|^2\le |\langle Sw,w/x^2\rangle|+
                   C(1+\tau^2)\|w/x^2\|^2 .                                   \tag{460}
\]
Use a sufficiently small fixed multiple of \(\tau\) times this inequality. The term with \(S\) costs part of \(\|Sw\|^2\) and an \(O(\tau^2)\|w/x^2\|^2\) term. The positive zeroth-order commutator absorbs the remaining zeroth-order cost. Since \(x<\epsilon\), reducing \(\epsilon\) then absorbs the negative gradient errors. Finally \(|{\cal E}\varphi|\le C/x\), so the zeroth-order bound allows replacement of \({\cal E}w\) by \(h{\cal E}u\). This proves (459). With \(x^2T\otimes T\) and an \(x\)-independent horizontal cometric, the vertical commutator alone is \(4\tau\|Tw\|^2\). It has the favourable sign on *either* side when \(x\) is taken positive into that side.

### Field comparison and extension of a germ

Use parallel transport of one common smooth stationary spacetime frame at the sheet along the unit normal geodesics for each of the two metrics. In these frames compare the curvature, matter and scalar derivatives in (99) and the frame components and connection as in (100). Now the normal frame vector is exactly \(\partial_x\), its components are constant, its connection matrix vanishes, and fixed tangential coordinate vectors commute with it. Both spacetime metrics are nonsingular. Thus the differences \(W,U\) satisfy on a compact chart
\[
 PW=L_1(D)W+L_2(D)U,\qquad \partial_x U=E U+J W ,                            \tag{461}
\]
where \(D\) denotes all four stationary coordinate derivatives and the first-order and zeroth-order coefficients and their derivatives are bounded. In particular no inverse of \(f\) is used in subtracting the spacetime equations. The derivative orders follow by commuting the twice contracted Bianchi identity and the Maxwell and scalar wave equations exactly as in (99)–(100). Converting the stationary principal part of the first Lorentz metric to the product-density divergence changes only bounded first-order terms. Matching Taylor series in normal coordinates makes all these differences and their derivatives flat at \(x=0\). [Curvature and matter system](#curvature-equations-and-radial-transport) · [Radial frame comparison in the elliptic Einstein–scalar setting](https://arxiv.org/abs/0904.0465)

For cutoff fields denote the residuals by \(s_W,s_U\). Conjugation of \(\partial_x\) gives \(\partial_x+\tau/x\), whose squared norm bounds \(\tau(\tau+1)\|w/x\|^2\) on compactly supported tests, by one integration by parts. Apply this to \(U\) and to each \(\partial_y U\), differentiating the *unweighted* transport equation first. Bounded zeroth-order coefficients are absorbed for large \(\tau\), and the equation itself gives \(\partial_x U\). Consequently
\[
 \|h(U,DU)\|\le C\big(\|hW\|+\tau^{-1}\|hD_yW\|
               +\|hs_U\|+\tau^{-1}\|hD_y s_U\|\big).                          \tag{462}
\]
On this cone (459) bounds \(\sqrt\tau\|h(W,DW)\|\) by \(C\|hPW\|\). Insert (462) into the wave equation and absorb its couplings for large \(\tau\). Both weighted unknown norms, with their first derivatives, are now bounded by \(C(\|hs_W\|+\|hs_U\|+\|hD_y s_U\|)\).

Take the common cutoff to be one for \(x/\psi\le\epsilon/2\) and zero for \(x/\psi\ge3\epsilon/4\). For fixed \(x>0\) its support is interior to the label ball. Its derivatives through any fixed order are bounded by fixed inverse powers of \(x\). A temporary cutoff at \(x=\delta\) can be removed at each fixed \(\tau\) as \(\delta\downarrow0\) by uniform flatness on the closed ball and \(h\le x^{-\tau}\). On the remaining derivative support \(h\le(2/\epsilon)^\tau\), and all unweighted residuals, including their required derivatives, have finite norms by that same flatness. On each compact inner subset where \(\psi/x>2/\epsilon\) the weighted bound gives zero by \(\tau\to\infty\). This proves local comparison across the sheet without matching anything on the sides of the label patch.

Consider now a compatible Killing germ on the timelike side. The stationary Einstein and matter equations are analytic elliptic in the strictly timelike gauges of §6. Analytic Killing transport as in §7 continues the germ to the whole simply connected one-sided coordinate patch, preserving \(V\) and matter by identity. Its vector and derivative extend smoothly to \(x=0\) by the linear smooth Killing transport ODE along the normal lines starting at a fixed interior section. The commutation with \(V\) and preservation of \(f\) on that side imply tangency to the sheet, since \(df\ne0\) there. The \(xx\) and mixed \(x\mu\) components of the Killing equation now give first \(\partial_x K^x=0\), then \(K^x=0\) and \(\partial_x K^\mu=0\). Extend these same components constantly in \(x\) into the other side. The small flows preserve the Gaussian gauge and \(V\). On the initial side their pulled-back metrics and fields equal the originals, so they match jets all along the sheet. Applying (459)–(462) to these pullbacks proves they preserve the solution across it. Use a slightly smaller fixed label ball for all sufficiently small flow parameters; the wedge of equality above depends only on the first metric and that ball. Differentiating yields the desired extended vector. Reversing the normal gives the converse. Uniqueness of a Killing germ is immediate from its value and first derivative. Thus the compatible germs form a local system on the exterior with the exceptional null points removed.

### The exceptional points and monodromy

Here is the removability argument for this local system. In spacetime the exceptional set \(B\) is closed and contained in a countable union of smooth submanifold patches of codimension at least two by §28. Work in a small ordinary coordinate ball of dimension five. For two points outside \(B\) sufficiently near its center there is a polygonal path outside \(B\) with length at most a fixed multiple of their mutual distance. Indeed choose an intermediate point in a ball of comparable radius about their midpoint. The lines from either endpoint through a point of \(B\) other than that endpoint form a null set of possible intermediate points. They are covered by countably many smooth images of dimension at most four, parametrized by the lower-dimensional patches and one line parameter. This works also when the endpoint is in one of the containing patches but outside \(B\). Shrinking the ball ensures the path stays in the coordinate chart. In particular the complement is locally path-connected across the omitted set in this quantitative sense, and is connected in the connected exterior.

Use the smooth Killing transport connection on \(TM\oplus\mathfrak{so}(TM,g)\). Over the complement take the subspace \(E_p\) of the values of all compatible Killing germs and their first derivatives. The preceding local extension and strict-timelike analyticity make this a constant-rank parallel subbundle with a local basis of parallel sections. No basis needs to be invariant under monodromy around the removed set. In a fixed smooth trivialization put an auxiliary Euclidean inner product on the fibers and let \(\Pi\) be the orthogonal projector onto \(E\). Write the (possibly nonmetric for this inner product) connection as \(\partial_i+\Gamma_i\). Differentiating \(\Pi^2=\Pi\) and using preservation of \(E\) gives
\[
 \partial_i\Pi=-(1-\Pi)\Gamma_i\Pi-\Pi\Gamma_i^t(1-\Pi).                     \tag{463}
\]
Indeed the first term is its block from the image to the perpendicular space and the second is its Euclidean transpose. These derivatives are uniformly bounded independently of any choice of local parallel basis. The polygonal-path estimate gives a Lipschitz extension of \(\Pi\) to the whole smaller ball. The right side of (463) extends continuously, and equals the weak derivative there since the omitted set has measure zero and the extension is Lipschitz. For example convolution on smaller balls upgrades this equality to a classical continuous derivative. Induction gives smoothness. The extended projectors still define the same-rank subbundle and agree on overlaps by continuity of the limiting subspaces. Equation (463) makes this bundle parallel everywhere. The Killing transport curvature vanishes on it by continuity from the dense complement, so its restricted connection is flat on the *whole* exterior.

Simple connectivity from topological censorship in §28 therefore gives a single parallel extension of every germ. The first Killing transport equation makes the vector Killing with the indicated skew first derivative. Its commutation with \(V\) and preservation of matter persist on the good set by local compatibility and on \(B\) by continuity. The standard boundary extension (125) and the compact-diamond argument in §28 give completeness. If a local action has a period on an entire collar, its time-period map is the identity there and hence throughout the connected exterior by ordinary isometry determination. This proves the theorem, including descent from a lifted spherical collar by agreement of germs on its connected cover. For the positive-genus conclusion the central rotation extends smoothly to the cut by its original collar construction, exactly the action excluded in Theorem 76(2) [not included].

As a check in a physical solution, the orthotoric gauged soliton of Durgut and Kunduri has \(|\partial_x f|^2=4g^2\) in unit spacelike Gaussian distance at its regular sheet. Its normal derivative of \(V^\flat\) on the horizontal angular vector vanishes identically. Two-sided geodesic integration and direct inversion of the Lorentzian block independently check the diagonal and mixed rates in (458). A contact-chart test lets \(\psi\) decrease to \(10^{-8}\) at the lateral edge; an exact integrated test includes arbitrary vertical frequency. The December arXiv search for symmetry continuation and evanescent ergosurfaces returned one magnetic Bertotti–Robinson construction with locally \(\mathrm{AdS}_3\times S^2\) asymptotics. [Gauged soliton, §§2, 4](https://arxiv.org/abs/2111.06831) · [Algebra, geodesics and commutator checks](verify/solution/check_null_sheet.py) · [Archived search and abstract] [not included: `../sources/search_sheet_continuation_dec.xml`]

*[Omitted from this document: SD lines 6568–6609 (SD §81).]*

*[SD lines 6610–6690: §82 (Claim A)]*

## 82. A global rotation at every regular spherical horizon

**Theorem 82.** Let a smooth supersymmetric future horizon in either theory have regular spherical CCLP or KLR intrinsic data on its spherical cover, with its marked supersymmetric generator. Let \(k\) be the angular Killing field in the \(\mathrm{AdS}_2\) fibration of that intrinsic solution, with unit \(\mathrm{AdS}_2\) curvature parameter as in (467) below. The closure of the flow of \(k\) in the intrinsic torus preserves all the spacetime fields on a smooth outer collar. Under the smooth conformal and causal hypotheses of Theorem 25 it acts on the whole exterior. In particular:

* **Every** admissible spherical spin and charge datum gives at least one global rotation. This includes unequal spins at arbitrary exceptional charges, including all three-distinct and repeated-charge data.
* At unequal spins both rotations follow when the two components of \(k\) in primitive angular coordinates are rationally independent, regardless of transverse resonance in other sectors. In the notation of (226) they are proportional to \((a(P_*+3(a-b)),b(P_*-3(a-b)))\). At fixed unequal spins the sole directions which this test can leave with just one rotation lie on explicit countably many circles of constant \(\sum_i k_i^2\) in the charge plane, including a point circle if the charges vanish. At homogeneous spins the recovered direction is the Hopf circle.
* These statements need no second exterior Killing field as input, timelikeness throughout the exterior, separability, or analytic extension across an interior zero or through the horizon. Toricity alone does not settle the general separability problem. At rational direction the one-circle collar result is sharp, for instance at the unequal spins in §10 [not included].

The transverse argument below uses the full bosonic equations and the \(\mathrm{AdS}_2\) isometries of the *given near-horizon limit*. It does not impose those isometries on the spacetime away from the cut. Durkee and Reall used self-adjoint angular operators for decoupled gravitational perturbations of vacuum near-horizon metrics and for test fields. Here the Maxwell fields, scalar fields and metric vary together at a nonvacuum, varying-scalar background. [Intrinsic gauge fields and metric](https://arxiv.org/abs/0708.3695) · [Vacuum and test-field angular equations, §2](https://arxiv.org/abs/1012.4805) · [Smooth collar comparison](#22-smooth-continuation-from-spherical-horizon-jets)

### The two-dimensional isometry in regular null coordinates

On the exact near-horizon solution choose stationary ingoing coordinates in which
\[
 g_0=\Gamma(y)(-r^2dv^2+2dv\,dr)+\gamma_{AB}(dy^A+k^A r\,dv)(dy^B+k^B r\,dv),
 \qquad C=v^2\partial_v-2(vr+1)\partial_r+2v k .                            \tag{467}
\]
The smooth positive \(\Gamma\), Riemannian cut metric \(\gamma\), scalars and intrinsic fields are \(k\)-invariant. The fields, including the field strengths, are invariant under \(C\). For example the unequal-spin potentials in Kunduri–Lucietti's nonstatic formula depend on the angles only through \(dx^1+Rdv,dx^2\), with coefficients depending on their interval coordinate. The special conformal vector preserves these forms, after the constant radial rescaling for the coefficient of \(-R^2dv^2\). At equal spins the possible remaining constant multiple of \(rdv\) changes by an exact form. In adapted coordinates the intrinsic shift corresponds to the nonzero constant generator of the fibration. One may also complete the square directly in (225): the angular metric is \(\gamma=L_0 m-L_0^{-2}U_0^2\), the \(du^2\) term after taking out its angular square is \(-L_0 x^2/A^2\), and \(r=x/|A|\) gives the angular field \(-U_0^{\sharp_m}/|A|=d\) of (114) [not included]. Passing from Poincaré time to \(v\) and subtracting \(k\log r\) in the angles gives (467). Its null affine radius normalized by \(g_{v\lambda}=1\) is \(\lambda=\Gamma(y)r\). Use this last, smooth change on both physical and model Gaussian-null charts. In these charts the radial metric entries of every variation are zero.

Consider homogeneous stationary solutions of the **linearized bosonic equations** on (467). At order \(p\) the angular metric variation \(h_{AB}\), potential variation \(a_A^I\), and scalar variation \(s^u\) have the factor \(r^p\), the \(vA\) metric and \(v\) potential entries have \(r^{p+1}\), and the \(vv\) metric entry has \(r^{p+2}\). The physical coefficient at first occurrence of a symmetry-breaking term has integer \(p=n\ge1\); complex \(p\) below tests differential identities on \(r>0\). Use \(h_{r\mu}=0,\ a_r^I=0\). At positive physical order the potential variation exists globally with this gauge: integrate \(\delta F_{rA},\delta F_{rv}\) from zero along the ray. Closure and the positive order recover all the other field-strength entries. This varies a connection by a global one-form, regardless of gauge patches for its reference.

### The null constraints and the positive angular kinetic term

Use the Euler–Lagrange **densities** paired with covariant metric and potential variations, and with two independent scalar coordinates in STU. Equivalently divide each density by the same fixed angular measure \(d\mu_\gamma\) and use the dual pairing in that measure. Suppress the constant positive gravitational normalization. The second variation of the action is formally symmetric after integration by parts. Its Chern–Simons contribution can be integrated by parts into the pairing of a global potential variation with the other varied field strength and the background field strength, so this symmetry also holds for nontrivial reference bundles. The physical scalar metric and the gauge kinetic matrix \(Q_{IJ}\) are positive definite. [Bosonic action in differential forms](https://arxiv.org/abs/2311.06124)

The \(vv\) contravariant Einstein equation sets \(\partial_r^2\operatorname{tr}_\gamma h=0\). For now restrict to trace-free angular input. Write its unconstrained data as \(U=(h_{AB}^{\rm TF},a_A^I,s^u)\) with radial power stripped. The remaining auxiliary equations are the \(vA\) contravariant Einstein and \(v\) contravariant Maxwell equations. For any angular \(U\) and real or complex \(p\ne0,-1\) they solve uniquely for the coefficients of \(h_{vA},a_v^I\). They use no time derivatives, also when the input is multiplied by an arbitrary function of \(v\). The trace-free angular equations are independent of \(h_{vv}\).

For detail on all these derivative assertions, in the smooth coordinates (467) use dilation \((v,r)\mapsto(v/\epsilon,\epsilon r)\). An equation obtained by varying an entry of weight \(r^{p+j}\) has raw density weight \(r^{p-j}\) on stationary inputs. Here \(j=0,1,2\) for the three groups of entries above. A term on input \(r^{p+i}V(v)\) involving \(b\) radial derivatives and \(l\) time derivatives requires coefficient proportional to \(r^{b-i-j-l}\), by this scaling. The coefficients of the unsubstituted equations are smooth at zero, so a negative exponent kills that term. Total derivative order is at most two. Thus on the weight-two constraint the only possible term is two radial derivatives of free data. On the weight-one constraints the only possible auxiliary block is two radial derivatives of the weight-one fields, without angular derivatives. In neither case is a time derivative possible. On a free output every term containing a time derivative must be precisely \(\partial_v\partial_r\) on a free input. The weight-two auxiliary input to a free output can occur only through \(\partial_r^2 h_{vv}\).

One can therefore compute each required block just from the principal symbol at the cut. In a cut-orthonormal frame the inverse metric has \(g^{rv}=1/\Gamma,\ g^{AB}=\delta^{AB}\). For a symbol covector \(\xi=\xi_vdv+\xi_rdr\) use
\[
 2\delta R_{\mu\nu}=\xi_\mu(h\xi^\sharp)_\nu+\xi_\nu(h\xi^\sharp)_\mu
       -|\xi|^2 h_{\mu\nu}-\xi_\mu\xi_\nu\operatorname{tr}h .
\]
Raising the negative Einstein tensor and multiplying by \(\Gamma\) gives \(\xi_r^2\operatorname{tr}_\gamma h/(2\Gamma)\) in the \(vv\) row. The auxiliary symmetric \(vA\) rows have block \(-\xi_r^2 h_{vA}/\Gamma\) counting both symmetric entries. In the angular rows the \(h_{vv}\) term is a pure trace with coefficient \(\xi_r^2/(2\Gamma)\) per diagonal. The Maxwell auxiliary block is \(-2Q_{IJ}\xi_r^2 a_v^J/\Gamma\). Matter couplings to the metric have at most one derivative in either off-diagonal block. Substituting \(r^{p+1}\) in the auxiliary block gives the claimed invertible multiple of \(p(p+1)\). These calculations fix both the constraint inversion and the sign of the free kinetic term. In the free dual pairing the coefficient \(M\) of \(\xi_v\xi_r\) is positive, with quadratic density
\[
 \langle U,MU\rangle_\gamma
  = |h^{\rm TF}|_\gamma^2
   +4Q_{IJ}\langle a^I,a^J\rangle_\gamma
   +4Q_{IJ}\overline{\delta X^I}\delta X^J,                                  \tag{468}
\]
where the last variation is tangent to the scalar constraint. The scalar term is omitted in the minimal theory. The \(k\) action preserves this pairing and the measure. In particular the gravitational trace, whose action need not have a positive kinetic term, has been removed before using (468).

### A shift identity for the constrained Euler equations

Let \(L(p)U\) be the three free Euler rows on stationary input after solving the auxiliary equations and stripping \(r^p\); the first row is projected trace-free. This is an angular differential operator with rational dependence on \(p\), since constraint inversion divided only by \(p(p+1)\). Before substitution one may multiply auxiliary input variables by \(r^{-1}\) and the corresponding auxiliary rows by \(r\), meaning that the action pairs a coefficient of \(h_{vA}/r,a_v/r\) with \(r\) times the corresponding raw row. The resulting common-weight stationary block matrix is a polynomial in \(r\partial_r\), with angular operator coefficients independent of \(r\). The formal adjoint of \(r\partial_r\) in \(dr\) is \(-1-r\partial_r\). Stationarity reduces the variational identity at zero time derivative (or integrate in periodic test time on the exact coefficient system). Thus the full matrix symbol at \(p\) is the angular adjoint of that at \(-1-\bar p\). The same holds after taking its Schur complement in the invertible auxiliary block:
\[
                          L(p)^*=L(-1-\bar p).                                 \tag{469}
\]
All angular integrations are on the smooth compact cut. A trace-free test with all other auxiliary variations allowed is sufficient for this identity. Varying the trace would give a further equation of the physical system.

On input \(V(v)r^p U\) the free output is exactly \(V r^p L(p)U+V' p r^{p-1}MU\). Apply \({\cal L}_C\) to stationary constrained input. Its free part is
\[
             -2p\, r^{p-1}U+2v r^p({\cal L}_k-p)U .
\]
The null gauge is preserved since \(\partial_r C^v=\partial_r C^A=0\); the free tensors have no extra index terms apart from the angular Lie derivative since \(\partial_A C^r=\partial_A C^v=0\). Thus trace-freeness is preserved. The transformed auxiliary data are precisely the constrained solutions at their respective exponents for generic \(p\): the \(vA,vv,v\) constraint densities transform among themselves and are zero. There may be a transformed \(h_{vv}\), which drops out of the free rows just proved. On a free Euler density the Lie derivative has, in addition to its intrinsic angular terms, at most multiples of the zero \(vA,vv,v\) densities since \(\partial_r C^A=0\). The normal and time coordinate divergences in the density action cancel. These facts also follow directly by transforming the indicated contravariant tensors and using \({\cal L}_k\gamma=0\).

Evaluate the equivariance of the linearized Euler system under \(C\) at \(v=0\). Acting on the outputs gives \(-2p r^{p-1} L(p)U\). Acting on the input first gives \(-2p r^{p-1} L(p-1)U+2p r^{p-1} M({\cal L}_k-p)U\). Consequently, as a rational angular operator identity,
\[
               L(p)-L(p-1)=M(p-{\cal L}_k).                                 \tag{470}
\]
It was enough to compare away from the finitely many possible poles of both inversions. Subtract \(M[p(p+1)/2-(p+1/2){\cal L}_k]\). The remainder is period one and rational in \(p\); a pole would have infinitely many translates, and a period-one polynomial is constant. This holds coefficient by coefficient in angular charts. The constant operator \(H\) is formally self-adjoint by (469) at \(p=-1/2\), where the displayed subtraction is real symmetric. We have therefore obtained
\[
                     L(p)=H+M\left[\frac{p(p+1)}{2}
                                         -(p+1/2){\cal L}_k\right].           \tag{471}
\]
No sign of the angular second variation \(H\) is needed. At integer \(p=n\ge1\), project to any character with \({\cal L}_k U=i\lambda U\). Taking the imaginary part of the integral pairing of \(L(n)U=0\) with \(U\) gives \(-(n+1/2)\lambda\int\langle U,MU\rangle_\gamma=0\). Thus \(U=0\) for \(\lambda\ne0\). Both weight-one auxiliaries then vanish. The angular trace equation fixes \(\partial_r^2 h_{vv}=0\) when all these inputs vanish, so its order \(r^{n+2}\) coefficient also vanishes. This last use of the trace equation recovers the full spacetime conclusion.

### First order, nonlinear jets and closure of the rotation

At \(n>1\) the \(vv\) constraint already removes the angular trace. At \(n=1\) a true change of cut \(v\mapsto v+T(y)\) changes the coefficient of the trace of \(h_{AB}/r\) by
\[
              -2\mathrm{div}_\gamma(\Gamma\nabla T)+2k(T).                   \tag{472}
\]
Indeed (94) gives the angular component \(-r\Gamma\nabla T\); pairing \(dT\) with the two \(g_{vA}=r k_A\) entries gives the other term. On a compact connected cut the kernel of this elliptic operator and of its adjoint consists only of constants. Take its real energy against \(T\), using that \(k\) is divergence-free and \(\Gamma>0\). The elliptic range is therefore all mean-zero smooth functions, by the orthogonal range theorem. Subtract the compact-group average of the physical order-one trace under the closure of \(k\). This is mean zero. Solve (472) to remove it in one actual recutting, as in §21. No division by the angular frequencies is involved, even if their nonzero values accumulate at zero.

Use the resulting stationary Gaussian-null coordinates. If all lower coefficients are invariant, the noninvariant part at the next order solves the homogeneous **linearized** full field equations at the exact near-horizon background by smooth Taylor expansion. The positive-order field-strength potential and all the gauge choices above preserve the torus characters. At order one the projected trace is zero by (472), and at every later order it is zero by the constraint. Applying (471) to each noninvariant character proves that the metric, scalars and field strengths are invariant to every order on the entire cut. The original \(\lambda=\Gamma r\) and \(r\) normalizations give equivalent jets, with \(\Gamma\) invariant. One angular translation with dense cyclic subgroup in the closure of \(k\) now preserves all jets when extended holding the ingoing time and affine radius fixed. Smooth comparison in §22 gives equality on a whole outer collar; the iterates act on that same collar and their closure gives the group there. Theorem 80 extends each primitive periodic generator through the open exterior. Periods and brackets agree with the collar, also when one starts on the spherical cover. In the timelike region these actions preserve the associated Kähler structure as in §9 [not included].

At unequal spins the two coefficients in (226) cannot both vanish; at equal spins \(P_*>0\) by (385). At unequal spins the slope as a projective function of \(P_*\) is nonconstant since its two affine components have nonzero determinant proportional to \(ab(a-b)\). Each rational projective slope therefore selects at most one value of the centered charge norm at fixed spins. At \((5/17,8/17)\) with zero centered charges the ratio of the two components is \(-1/12\), so the explicit collar character \((12,1)\) of §10 [not included] is allowed. This calculation also illustrates the role of the regular future-coordinate exponent in (471).

As an adversarial check on (469)–(471), the program forms the second variation of the original **five-dimensional action** on a varying-scalar patch of the unequal-spin near-horizon solution. Its independent metric, gauge and scalar test tensors have a common compact angular profile; all three angular shifts and all three time-potentials are varied and eliminated. The chosen trial space is preserved by the free-to-auxiliary contractions with \(k\). The gravitational density is evaluated in its first-derivative Christoffel form, and the Chern–Simons interaction is included. At angular momenta \((2,-1)\) the three projected kinetic entries are positive, and all three pairs of distinct free-field rows couple. The relative errors in the shift, adjoint and imaginary-part tests at order three were below \(4\times10^{-10}\). Order one was independently tested with a different quadrature and extraction radius. The symbolic part checks the constraint symbols and the cut trace exactly. These finite tests illustrate the operator proof; neither a spectral truncation nor a numerical gap enters (471). The targeted post–December 1 arXiv search returned two papers on Kerr Proca and BTZ spectra. [Action and reproducible checks](verify/solution/check_horizon_casimir.py) · [December search and abstracts] [not included: `../sources/search_casimir_rotation_dec.xml`] · [Earlier near-horizon perturbation search] [not included: `../sources/search_angular_masses.xml`]

*[Omitted from this document: SD lines 6691–6720 (SD §83).]*

*[SD lines 6721–6752: §84 (Claim B)]*

## 84. A rotation from the electric horizon field or the topology alone

**Theorem 84.** Let a connected smooth compact future-horizon cut in minimal or physical STU gauged supergravity have near-horizon electric scalar \(\alpha\), and let its supersymmetric generator be the one defining the Gaussian-null chart. If \(\alpha\not\equiv0\), the spacetime has a compatible rotational circle on a whole outer collar. Under the smooth round conformal-boundary and causal hypotheses of Theorem 25, this circle acts on the entire exterior. Either of the following intrinsic conditions suffices: \(H^1(S;\mathbb R)=0\), or some STU scalar varies on the cut. In particular **every finite-fundamental-group cut**, including every topologically spherical cut in both theories, has a global exterior rotation. No near-horizon model or angular lattice needs to be specified as a hypothesis. The conclusion also covers electrically nonzero cuts with infinite fundamental group. The electric condition concerns the leading coefficient in \(V^2=-\lambda^2\alpha^2+O(\lambda^3)\), not an electric charge at infinity.

When the intrinsic solution is inhomogeneous, the spherical cover has the two primitive rotations computed below. Both act on the full exterior if the two components in (475) are rationally independent. A finite period identification cannot change that test. A homogeneous spherical cover gives the Hopf circle, including for noncyclic space forms. On the Nil and hyperbolic-base branches the distinguished rotation is the vertical circle of §77 [not included]. Thus a black hole lacking even one rotation under these global hypotheses would need constant horizon scalars, \(\alpha\equiv0\) and \(b_1(S)>0\). These necessary conditions leave the static-product horizon problem open.

### Which intrinsic branch occurs

The differential bound after (10a) shows that a nonidentically zero \(\alpha\) is everywhere nonzero. The integral estimate (10a) gives one sufficient condition, and (3)–(10) give the other. On a nonminimal STU cut, varying scalars give (7)–(9). If they are constant, at least one \(C^I\) in (1) is nonzero, so \(P=0\). Proposition 7.4 of the horizon classification makes \(h\) a nonzero constant multiple of the unit Killing form \(Z\), with constant electric scalar. The constant-curvature transverse metric in the local classification gives a squashed sphere, Nil or \(\widetilde{SL}(2,\mathbb R)\) according to the sign of \(D=\alpha^2+g^2[(\sum X^I)^2-4\sum_{I<J}X^I X^J]\). This includes a round metric on the positive branch. Each simply connected model is homogeneous and complete. The local isometries of the metric together with the distinguished unit form extend on the model: a point, a vertical unit vector and an oriented transverse orthonormal frame are matched by a translation and a transverse rotation. Those fix the local isometry by its value and derivative. Developing along paths on the universal cover therefore yields a local isometry to the model. Completeness of the lifted Riemannian cut makes it onto and a covering, by lifting geodesics and their normal balls. Only the spherical model can occur on a compact universal cover. The full intrinsic fluxes in this branch are constant multiples of the transverse area and of the electric plane. [Local classification, §3.3](https://arxiv.org/abs/0708.3695) · [Derivation of its hypotheses, Proposition 7.4](https://arxiv.org/abs/2608.22509)

For the minimal intrinsic branch, including a physical STU solution whose **horizon data** reduce to it, take \(\Delta=|\alpha|>0\) in the conventions of the minimal classification. Grover, Gutowski and Sabra give the global candidate angular vectors \(N^\sharp/\Delta,\widehat N^\sharp/\Delta\), where \(N=h+2Z/\ell\) and \(\widehat N=-\Delta Z+\star(N\wedge Z)\). Here the ungauged one-form bilinear \(Z\) is globally defined and the formulas require no choice of phase. On the open noncollinear locus the two fields are commuting symmetries of all intrinsic data, as is also visible in their explicit local coordinates. On the interior of the collinear locus the same equations give constant \(\Delta\) and \(N=-Z/\ell\), with \(Z\) Killing. The two fields there are constant multiples of \(Z^\sharp\) and again preserve the flux. An open \(N=0\) patch would instead require \(\Delta=0\) by their §2.1. By continuity the Killing, commutation and preservation identities hold on the whole cut. If the vectors are independent somewhere, their closure in the compact isometry group is a torus of dimension two: a three-dimensional principal orbit of a torus would fill the three-manifold, making \(\Delta\) constant even on the noncollinear patch where its derivative is nonzero. The intrinsic toric integration for nonconstant \(x\) now gives (7)–(9) at equal fields. If they are everywhere collinear the three homogeneous models above are exactly the ones in the minimal classification. This argument permits an STU exterior with independent gauge fields away from a minimal intrinsic datum. [Minimal enhancement and coordinates, §§2–3](https://arxiv.org/abs/1306.0017) · [Toric integration, §4](https://arxiv.org/abs/0708.3695) · [Minimal intrinsic subbranch](https://arxiv.org/abs/2608.22509)

### The periods and the fibration vector

In the inhomogeneous family use (7), let \(x_1<x_2<x_3\) be the roots of \(\Pi\), \(t_i=x_i-x_0\), and \(D_i=\Pi'(x_i)\). In this paragraph \(k_e\) is the constant called \(k=\sigma^2\alpha\) in (5)–(9); the angular vector of (467) will be denoted by \(k_{\rm ang}\). All formulas allow either sign of \(k_e\). On the simply connected cover, the period-\(2\pi\) collapsing fields at the two endpoints can be chosen to be
\[
 l_i=\frac{1}{D_i}\left(\frac{k_e}{g m}\partial_y+
                            \frac{m t_i}{4g^3}\partial_z\right),\qquad i=1,2 . \tag{474}
\]
Indeed write \(\sigma^2G=L\otimes L+\Pi[m\,dy^2+(4g^2/m)dz^2]\), with \(L=mt\,dy/(2g)-2gk_e\,dz/m\). At \(x_i\) its null vector \(v_i=(2gk_e/m)\partial_y+(m t_i/2g)\partial_z\) has squared length \(4g^2\sigma_i\Pi+O((x-x_i)^2)\) in \(G\). The squared normal distance is \(\sigma_i|x-x_i|/(g^2|D_i|)+O((x-x_i)^2)\), by (6). Their quotient gives the square of the infinitesimal rotation speed \(2g^2|D_i|\). At a zero of a Killing field, the least identity time of the rotation on the normal plane is also the least identity time on the connected cut: the axis is fixed and an isometry with identity derivative fixing a point is the identity. This proves (474), including the case \(t_i=0\) at which formulas using the reciprocal of \(x_i-x_0\) need a limit. The factor \(k_e\) follows from the original Gram matrix.

The interval interior is a product with principal tori. There is no reflection orbit for an oriented effective torus on this oriented three-manifold: an element fixing the orbit tangent pointwise must preserve the remaining normal orientation. The two end solid tori kill exactly the two primitive slopes \(l_1,l_2\). In the units with period \(2\pi\), if \(\Lambda\) is the physical torus lattice, van Kampen gives \(\pi_1(S)=\Lambda/(\mathbb Z l_1+\mathbb Z l_2)\). The determinant is nonzero since \(k_e(x_2-x_1)\ne0\); the quotient is cyclic since each slope is primitive. On the universal cover those slopes are a basis. In this basis the two solid tori are precisely the standard angular gluing of \(S^3\), as in coordinates \((\cos u\,e^{i\phi_1},\sin u\,e^{i\phi_2})\) up to exchanging poles. No continuous angular period parameter is left. A shift of the orbit coordinates along the interval can be removed by following the orthogonal curves, which are normal geodesics when parametrized by arclength. Metric and matter therefore match the spherical model including its regular axes. Explicitly, writing \(s=x_1+x_2+x_3\), the model parameters are \(a=(x_3-x_1)/s,\ b=(x_3-x_2)/s,\ k_I=3b_I/s\) with the \(b_I\) of (3). The interval coordinate is \(\eta=(x_1+x_2-2x)/(x_2-x_1)\). The scalar denominators equal \(3(x+b_I)/s>0\) and \(\kappa=3\ell|k_e|/s^2>0\). In the homogeneous spherical case the full Hopf fibration on the simply connected cover supplies the periods instead: \(a=b=(\ell^2\alpha^2+Y)/(\ell^2\alpha^2+X^2)\), where \(X=\sum X^I\) and \(Y=X^2-4\sum_{I<J}X^IX^J\). The positive transverse curvature and positive scalars give \(0<a<1\). The flux and scalar parameter map and the regular Euler angles are given in the enhanced-symmetry part of the same source. [Angular coordinate and parameter identification, Appendix on the unified near-horizon geometry](https://arxiv.org/abs/2311.06124) · [Original compact interval and degenerate axes](https://arxiv.org/abs/0708.3695)

There is also an intrinsic way to mark the angular direction on a quotient. Equation (467) in the affine radius \(\lambda=\Gamma r\) gives \(k_{\rm ang}^\flat=\Gamma h+d\Gamma\). It is divergence-free. A positive solution of \(\mathrm{div}(d\Gamma+\Gamma h)=0\) is unique up to a positive constant. For a second one \(u\Gamma\), its equation reduces to \(\mathrm{div}(\Gamma\nabla u)+k_{\rm ang}(u)=0\). Integration against \(u\) on the closed cut gives \(\int\Gamma|du|^2=0\). Thus every deck transformation of the spherical cover preserves \(\Gamma\) after fixing its integral, and preserves the vector itself. In the inhomogeneous metric \(\Gamma=\sigma/m\), hence \(k_{\rm ang}=\partial_y/m\). By (474) its two projective components are
\[
 [k^1:k^2]=[(x_3-x_1)(x_2-x_0):(x_3-x_2)(x_1-x_0)]. \tag{475}
\]
In fact \(6(x_{2,1}-x_0)/s=P_*\mathbin{\pm}3(a-b)\) by the cubic coefficients, giving exactly (226). Rational dependence is invariant under the rational invertible change of basis to any finite-index period lattice. In the homogeneous geometry \(\Gamma\) is constant and \(h^\sharp\) generates the nonzero vertical rotation. These identifications concern the marked metric, field strengths and scalars, and require no trivialization of a torsion gauge bundle. [Divergence decomposition of the horizon form](https://arxiv.org/abs/1509.03469)

Now apply the coupled symmetry argument of §82 and the smooth comparison of §22 on the spherical cover. Its cut change can be taken deck-invariant: the equation (472), its source and the normalized solution commute with the deck group, since the compact flow closure of \(k_{\rm ang}\) does. Thus the circle or torus descends already to the physical collar. Even if intrinsic orientation conventions reverse the sense of the angular drift or electric scalar, the argument (468)–(472) uses the real variational equations on that background and \(\Delta^{(0)2}>0\) for the timelike leading cone. Equivalently one can apply the operator proof with the signed data in (7)–(9). Under the spherical comparison of §22 the stationary principal coefficients are metric coefficients, and the possible signs in the limiting matter rows change only their bounded lower-order terms. On the other two nonstatic homogeneous models §77 [not included] gives the smooth circle on the physical collar; it is also possible to get its Taylor invariance directly from (471) since \(k_{\rm ang}\) is vertical and the coefficients in (467) are constant along it. The square, rather than the sign, of the electric coefficient enters the positive stationary cone in the flat comparison of §77 [not included]. Theorem 80 continues the resulting collar rotations globally. In the finite-fundamental-group case the alternatives Nil and \(\widetilde{SL}(2,\mathbb R)\) were already excluded by completeness of the compact universal cover. This proves the theorem.

For an axis test take \(g=1,(x_1,x_2,x_3)=(1,2,4), b_I=0\). Then \(x_0=x_1\); the angular vector vanishes on that axis and still generates a nontrivial circle. For an irrational example take the roots \((5,6,7)\) and \(b_I=(1,\sqrt2,-1-\sqrt2)\). Here \(x_0=(110+\sqrt2)/36\), all three scalar factors are positive, and \(k_e^2/m=H(5)-18(5-x_0)^2>0\). Formula (475) gives the irrational ratio \(2(106-\sqrt2)/(70-\sqrt2)\). The check reconstructs the metric in affine-null coordinates and independently integrates normal distance in the original coordinates at both axes in both examples. The maximum relative polar-normalization discrepancy at coordinate distance \(10^{-15}\) was \(1.87\,10^{-15}\). A post-cutoff arXiv search returned the toric hidden-symmetry theorem and a charged-particle orbit calculation on a known black hole. [Calculation](verify/solution/check_horizon_periods.py) · [Archived search and abstracts] [not included: `../sources/search_spherical_periods_dec.xml`]

*[Omitted from this document: SD lines 6753–12058 (SD §§85–162; the heading of SD §163).]*

*[SD lines 12059–12066: the statement of Theorem 163, from §163, whose setting Theorem 164 uses (added to resolve that reference)]*

**Theorem 163.** Work in units of unit AdS radius, on the physical cone of STU with its standard equal FI gauging, or in minimal theory with all three \(X^i=1\). Let a smooth supersymmetric black hole have a smooth compact connected future horizon cut. Use the connected globally hyperbolic domain of outer communications with timelike conformal boundary of §26, one smooth source-free round global-AdS end and smooth vacuum-limit matter there. All measurements in this theorem are intrinsic to the cut. Assume the electric scalar \(\Delta_0\) of the near-horizon geometry is constant and strictly positive. Put
\[
 t_i=\frac{1/X_H^i}{\sum_l1/X_H^l},\qquad
 A=1-\frac{4\sum_i1/X_H^i}{\Delta_0^2+(\sum_i X_H^i)^2},\qquad
 K=\mathbb Q(e_2,e_3),\quad e_2=\sum_{i<l}t_it_l,\quad e_3=t_1t_2t_3 .       \tag{881}
\]
The \(t_i\) are constant. Suppose \(A>0\), and let \(d\) be the number of distinct \(t_i\). If \(A\) is transcendental over \(K\), or is algebraic over \(K\) of degree greater than \(2d+2\), the entire exterior is the **equal-spin KLR black hole** with \(\mu_i=(A^{-1}-1)t_i\) in the unit-radius normalization. In minimal theory this is the **Gutowski–Reall black hole**. Its angular topology, both exterior rotations, strict exterior timelikeness and separable base follow. In particular, on *every* fixed intrinsic scalar ray only countably many positive electric strengths in the spherical range can require further analysis. This conclusion uses neither an exterior field-alignment hypothesis nor an assumed isometry of the exterior.


*[Omitted from this document: SD lines 12067–12068 (the sharpness remark after Theorem 163).]*

*[SD lines 12069–12087: the subsection "Horizon reduction and the degree of the first angular coefficient" of §163, with (882) and (883), which §164 and §170 use (added to resolve those references)]*

### Horizon reduction and the degree of the first angular coefficient

In (1) the signed horizon scalar \(\alpha\) has modulus \(\Delta_0>0\) and constant sign. Since \(\sigma^2\alpha\) is constant and \(\sigma,\Phi>0\), \(\sigma\) is constant, \(P=0\), and \(dX^i=0\). The compact horizon equations give the homogeneous branch. Completing the square as in (445) [not included] gives a circle direction over a surface of constant curvature \(A\), with the same local calculation for either sign of that curvature. For \(A>0\) the simply connected completed cut is the squashed three-sphere. Its normalized cone has \(a=A\) in (379). The physical pole coefficients are \(h_i=(1-A)t_i/4\), hence
\[
 g_i=A+(1-A)t_i,\qquad c_i=(1-A)(t_i-1/3)/2,\qquad S=1+2A .                 \tag{882}
\]
Conversely the scalar ray and \(A\) specify \(X_H^i=e_3^{1/3}/t_i\) and a unique \(\Delta_0>0\) if they are regular. The reference parameters obey \(\sum\mu_i=A^{-1}-1\), \(\mu_i/\sum\mu_l=t_i\). As a check on the positive-electric interval, its regularity discriminant \(4(\prod\mu_i)(1+\sum\mu_i)-(\sum_{i<k}\mu_i\mu_k)^2\) is \((1-A)^3[4e_3-(1-A)e_2^2]/A^4\). Thus the open regular spherical interval is \(0<A<1,\ 4e_3>(1-A)e_2^2\). [Intrinsic spinor identities](https://arxiv.org/abs/2608.22509) · [Constant-moduli horizon equations](https://arxiv.org/abs/0708.3695) · [Reference parameters](https://arxiv.org/abs/hep-th/0601156)

Lift to the spherical cover. The nonzero Hopf characters cannot occur at a first nonsymmetric order, by the real-root and ingoing-coordinate argument (382)–(385). For a first nonradial coefficient in the neutral sector, let \(j\ge1\) be the integral sphere degree and \(n\ge1\) the integral transverse order. Set \(J=j(j+1),\ L=AJ,\ v=L-n^2\) and \(q=0\) in (380). The resulting \(D_{j,n}(A)\) is a polynomial over \(K\), since the coefficients are symmetric in \(t_i\). For clarity, write
\[
 R=\tfrac14\sum_i(t_i-1/3)^2=\tfrac16-\tfrac12 e_2,\qquad
 H=\tfrac18\sum_i(t_i-1/3)^3=\tfrac1{36}-\tfrac18e_2+\tfrac38e_3 .
\]
In (380) insert \(r_c=(1-A)^2R,\ h_c=(1-A)^3H,\ p=-n^2\). Multiplying the polynomials (380)–(381) gives
\[
 \deg_A D_{j,n}\le8,\qquad [A^8]D_{j,n}=J^6(J-2)^2,\qquad
 [A^7]D_{1,n}=-576n^2(e_2-e_3).                                               \tag{883}
\]
Since \(e_2-e_3=\prod(1-t_i)>0\), this also covers the dipole. At two repeated values \(t=(b,b,1-2b)\), the exchange-odd Maxwell potential supplies the quadratic factor \((AJ-n^2)^2-n^2[A+(1-A)(1-2b)]\). The other factor has degree at most six by exact division. Both factors lie in \(K[A]\): the unique repeated root \(b\) belongs to \(K\), as follows by taking the monic greatest common divisor of \(x^3-x^2+e_2x-e_3\) and its derivative. At three coincident values \(D=QM^2\), where \(Q\) from (381) is at most quartic and \(M=(AJ-n^2)^2-Sn^2/3\) is quadratic. Equation (883) makes every necessary polynomial nonzero, also after specialization of the scalar values. Thus a nonzero angular coefficient requires a root of a nonzero polynomial of degree at most \(2d+2\).

*[Omitted from this document: SD lines 12088–12113 (the rest of SD §163).]*

*[SD lines 12114–12160: §164 (Claim B)]*

## 164. All conjugate sizes at a transverse resonance are positive

**Theorem 164.** In Theorem 163 fix the scalar ratios \(t_i\), with coefficient field \(K=\mathbb Q(e_2,e_3)\). A nonmodel exterior requires that \(A\) be algebraic over \(K\) and that **every root of its minimal polynomial over this real field be strictly positive real**. If at least one conjugate exceeds 1, the degree over \(K\) is at most \(d+2\), for \(d\) distinct scalar values, and at least one of the two intervals \((0,1),(1,\infty)\) contains only one of the conjugates. For all other sizes the entire exterior is equal-spin KLR, or Gutowski–Reall in minimal theory. For instance \(A=1/\sqrt2\) works on every regular scalar ray on which \(\sqrt2\notin K\). This includes rational \(t_i\) of any multiplicity.

At any irrational algebraic \(A\) over \(K\) which survives these tests, equations (886)–(887) below give an explicit finite list of the angular and radial orders to test. None of these assertions requires a measurement in the exterior. They follow from the following root count, which treats \(A\) as a variable through the entire positive half-line, including formal values outside the physical spherical interval.

Put \(m_{-1}=m_2=1,\ m_0=m_1=3\). At every fixed \(j,n\ge1\) all nonzero roots of \(D_{j,n}(A)\) are positive. Count roots with polynomial multiplicity, and write \(N_<,N_=,N_>\) for the numbers in \((0,1),\{1\},(1,\infty)\). Then
\[
\begin{split}
 N_< &=\sum_{s=-1}^2m_s\,\mathbf1_{j+s>n}-2\mathbf1_{n=1},\qquad
 N_= =\sum_{s=-1}^2m_s\,\mathbf1_{j+s=n},\\
 N_> &=8-\mathbf1_{j=1}-\sum_{s=-1}^2m_s\,\mathbf1_{j+s\ge n}.
\end{split}                                                                   \tag{885}
\]
Zero occurs exactly at \(n=1\), with multiplicity two. Every positive root is a crossing from negative to positive of the eigenvalues of \(AJ\mathbf1-\mathsf H(A)-n^2\mathbf1\) which vanish there. The crossing is transverse on its kernel, allowing higher-dimensional kernels. The count depends only on \(j,n\), while the individual strengths usually depend on all three scalars. [Exact endpoint and Sturm checks](verify/solution/check_positive_size_roots.py) · [Physical angular operator](#66-the-hopf-rotation-at-every-regular-homogeneous-stu-horizon)

### Counting by the inertia of a real matrix

Call the symmetric matrix in (885) \(M(A)\). Equation (383) identifies its determinant with \(D_{j,n}(A)\). For every real \(A>0\), \(g_i=t_i+(1-t_i)A>0\), so \(M\) is real analytic there. It extends continuously to zero. At \(A=0\) the four diagonal blocks of \(\mathsf H\) are \(-1,\ \operatorname{diag}(2t_i-1)-bb^t,\ -bb^t,\ 0\), with \(b_i=\sqrt{t_i}\), and the connecting blocks vanish. In particular \(\mathsf H(0)\ge-2\mathbf1\). For \(n\ge2\) all eight eigenvalues of \(M\) start negative. At \(n=1\) the singleton block of \(M(0)\) is congruent to \(\mathbf1_3\mathbf1_3^t-2I_3\), where \(\mathbf1_3\) here is the all-ones column. It has one positive and two negative directions. The doubleton block has two negative and one zero, the empty vertex is zero and the full vertex is negative. The two zero values must be resolved on the positive side. Multiplication in (380) gives
\[
 D_{j,1}(A)=16J^2(e_2^2-e_3)A^2+O(A^3).
\]
Since \(e_2^2\ge3e_3>0\) by the three pair products and \(\sum t_i=1\), the determinant is strictly positive for small \(A>0\). Of the one positive and five negative directions at zero none changes sign there. The total number of negatives for small positive \(A\) is even and lies between five and seven, so it is six. Thus the positive index of \(M(0^+)\) is \(2\mathbf1_{n=1}\).

To treat infinity, allow \(J\) to vary continuously in \((2,\infty)\). The limit \(B_J=\lim_{A\to\infty}M(A)/A\) exists. Its entries involve \(\sqrt{1-t_i}\) and the edge factors \(\sqrt J,\sqrt{J-2}\), its main diagonal includes \(J I\), and its remaining norm after that subtraction is \(O(1+\sqrt J)\). Thus \(B_J\) is positive definite for sufficiently large \(J\). Its determinant is \(J^6(J-2)^2\) by (883), so no eigenvalue can change sign on \(J>2\). The limit \(B_2\) is positive semidefinite. At \(J=2\) the full vertex is isolated for every \(A\) and equals \(-n^2\) in \(M\). The complementary seven-dimensional block of \(B_2\) has determinant \(576(e_2-e_3)>0\) by the dipole coefficient in (883). Its seven eigenvalues are positive. The final positive index is therefore \(8-\mathbf1_{j=1}\).

At each positive zero of the determinant the increase of positive index across it is at most the kernel dimension, and that is at most the order of the zero. For the last assertion split off the invertible complement and take the determinant of the Schur complement, whose entries vanish at the point. The total increase from \(0^+\) to infinity already equals the entire polynomial degree less the multiplicity at zero. Hence equality holds at *every* step and there are no remaining complex or negative zeros. At equality the first derivative of the Schur complement on its kernel is invertible, with all its eigenvalues positive by the index jump. This proves the crossing assertion without assuming monotonicity of individual eigenvalues away from their zeros.

At \(A=1\) the centered charges vanish, \(S=3\). Replacing \(n\) by an indeterminate \(z\) in (453) [not included] gives \(\det M(1;z)=\prod_{s=-1}^2[(j+s)^2-z^2]^{m_s}\). The positive index at 1 counts exactly the eigenvalues \((j+s)^2>n^2\). The zeros at 1 have the positive crossing just proved. Subtract the initial index and compare with the final one to give (885).

### Conjugate restrictions and finite determination

A physical exception has \(0<A<1\), and its minimal polynomial divides \(D_{j,n}\) in \(K[A]\). Characteristic zero makes its conjugates distinct. Positive real roots are forced because the only possible additional root, zero, has a linear minimal polynomial. If some conjugate exceeds 1, (885) requires \(n=j\) or \(n=j+1\). In either case 1 has multiplicity exactly three, and the counts below and above 1 have minimum at most one. This also gives the necessary angular restriction in the ordinary physical interval
\[
                        1\le n\le j+1 .                                      \tag{886}
\]
On a two-equal-scalar ray the exchange-odd quadratic of §163 [only part of §163 included] has a simple root at 1 for these two orders: its derivative is \(\pm2Jn-(1-t_3)n^2\ne0\), with the plus sign at \(n=j\). Thus the complementary sextic has at least a double root at 1. Its factors of mixed conjugate type have degree at most four. With all scalars equal, two copies of that quadratic leave one unit root in the gravitational quartic, giving degree at most three. With three distinct species the original degree eight leaves at most five. These prove the asserted \(d+2\) bound even in the dipole, where the full degree drops by one.

For two distinct positive conjugates \(u,w\) of the physical \(A\), the same \(j,n\) must serve at both. Put \(S_z=1+2z,\ U_z=\sqrt z\sum_i\sqrt{z+(1-z)t_i}\). The matrix estimate (386) applies on this entire formal half-line: its proof uses only \(g_i>0\), \(\sum g_i=S_z\) and \(J\ge2\). Subtract the two estimates for \(n^2\); the resulting necessary bound is
\[
 |u-w|J\le (U_u+U_w)\sqrt J+2(S_u+S_w).                                    \tag{887}
\]
This quadratic inequality bounds \(j\) explicitly; (886) bounds \(n\). It is valid for basing the test on any two conjugates. Cauchy–Schwarz also permits \(U_z\le\sqrt{3zS_z}\) when only the symmetric field and the sizes have been specified. For algebraic input the finite test consists solely of computing (380) and reducing modulo the minimal polynomial at each remaining pair. A zero is a necessary horizon condition. It does not certify an exterior solution.

### Sharpness of the bound for conjugates on opposite sides of one

For the three rational triples of §163 [only part of §163 included] take \(j=40,\ n=41\). Each determinant has a factor with exactly one conjugate in \((0,1)\) and all its others greater than 1. In the order of the triples, its degrees are 3, 4, 5 and irreducibility holds modulo 11, 17, 11. All three physical roots lie strictly between 0.952376 and 0.952377. The coefficients and disjoint rational sign intervals for every conjugate are in the verifier. At the physical roots, \(39<\sqrt{1640A}<40,\ 0.97<b_i<1,\ -120<1640A-1681<-119\). The perturbation error in (402) [not included] is less than seven, so the second eigenvalue is greater than \((-3+1.94)40-7>-119\). Moreover \(119^2/41^2>3>S\), and (405) [not included] and (406) [not included] hold since \(83>7+6\) and \(3(0.97)39+40A>14+3\). The same convergent §70 [not included] construction gives smooth nonlinear one-rotation collars for these exact physical roots. No global counterexample follows. The verifier separately tests the full root counts by exact rational Sturm calculations on 92 cases and compares interior inertia with direct symmetric diagonalization. [Verification and exact factors](verify/solution/check_positive_size_roots.py) · [Post-cutoff query for uniqueness, rigidity and transverse deformations] [not included: `../sources/search_scalar_strength_dec25.xml`]

*[Omitted from this document: SD lines 12161–12347 (SD §§165–167).]*

*[SD lines 12348–12437: §168 (Claim B)]*

## 168. Recovering a horizon from fields at one spacetime event

**Theorem 168.** Consider minimal gauged supergravity, or physical STU with equal positive gauging and \(X^1X^2X^3=1\). Take one event on a smooth compact connected supersymmetric future horizon. Write \(G=\sum_i X_i{\bf F}^i,\ X_i=1/(3X^i),\ \Phi=g\sum_i X^i/3\). In minimal theory use the equal-field STU normalization \(X^i=1\) of (9). Regard \(G^\mu{}_{\nu}\) as an endomorphism at this event. Suppose it has a real nonzero electric eigenvalue of magnitude \(d\). Denote the magnitude of its imaginary magnetic eigenvalue by \(b\), including \(b=0\). Let \(K_{\rm el}\) be the spacetime sectional curvature of the real Lorentzian two-plane on which \(G^2=d^2 I\), with AdS sectional curvature negative. Define
\[
                  \mathcal I=4(K_{\rm el}+d^2)+3b^2+6\Phi^2 .                 \tag{895}
\]
Then \(\mathcal I\ge0\), and **equality at this one event is equivalent to a locally homogeneous horizon with constant electric scalar on the entire cut**. If positive, the numbers \(d^2,b^2,K_{\rm el}\) and the values of the matter scalars at this event determine the continuous parameters of the entire inhomogeneous near-horizon solution. These are spacetime measurements. They require neither a chosen rotational field nor derivatives of a Maxwell field. When two scalar values differ, three scalar contractions of just those two Maxwell tensors suffice, without measuring any spacetime curvature. The continuous data determine the near-horizon fields on the spherical cover after fixing the signed electric convention. A discrete angular quotient need not be detectable at one point.

For the exterior conclusions use the smooth source-free round global-AdS end, vacuum scalar limits and globally hyperbolic conformal domain of §26. If (895) vanishes, form the normalized size
\[
 A=1-\frac{4g^2\sum_i1/X^i}{d^2+9\Phi^2}
\]
at the same event. For \(A>0\) the fixed-ray, degree, conjugate and algebraic-integer tests of §§163–167 [§§165–167 not included; only part of §163 included] identify the **entire** equal-spin KLR exterior, or Gutowski–Reall in minimal theory. In particular at fixed scalar values at most countably many electric strengths in the spherical range remain possible exceptions. For every algebraic-integer size on a rational scalar-ratio ray there is no exception. If (895) is positive, the reconstructed parameters can instead be used in the generic unequal-spin exterior comparison of §§19–22, 27 [§20 not included] and the rotational criterion (475). Neither this inverse nor the equality criterion imposes exterior toricity, global timelikeness or separability. [Smooth global comparison](#27-global-identification-without-a-compact-spatial-quotient) · [Fixed-ray tests] [not included: `#163-exterior-uniqueness-at-fixed-horizon-scalars`] · [Integrality] [not included: `#167-algebraic-integer-horizon-sizes-have-a-unique-exterior`]

### Measuring the horizon one-form by a spacetime curvature

For any two-form \(D\), put \(I_D=D_{\mu\nu}D^{\mu\nu}/2\) and take traces of its mixed-index endomorphism. At a stationary supersymmetric horizon \(F^i(V,e_A)=0\) for vectors tangent to the cut. In Gaussian-null coordinates this follows directly from the smooth electric potential relation \(\iota_V{\bf F}^i=\pm d(fX^i)\) with \(f=0\) along the cut. A form of this type has electric magnitude \(d_D\) in the normal plane of the near-horizon limit and magnetic magnitude \(b_D=|\star_3 D|_{S}\), where the star acts on the tangential pullback. At the event its scalar invariants are
\[
 I_D=b_D^2-d_D^2,\quad \operatorname{tr} D^4=2(b_D^4+d_D^4),\quad
 d_D^2+b_D^2=\sqrt{\operatorname{tr}D^4-I_D^2}.                              \tag{896}
\]
Indeed on the limit the normal and tangential blocks are separate. The Gaussian-null dilation fixes the event with time origin on its cut. The dilated fields converge smoothly to the near-horizon fields including at that event, so every scalar contraction computed there has the same value in the original spacetime and in the limit. Equivalently the \(D_{rA}\) entries of the original fields form a strictly triangular off-diagonal block in a null basis. For \(d_D>0\) the spectral projector on the electric plane is \(D^2(D^2+b_D^2 I)/[d_D^2(d_D^2+b_D^2)]\), which remains smooth at \(b_D=0\). Its sectional curvature is also a continuous scalar contraction of the curvature and this projector. [Horizon field conventions](https://arxiv.org/abs/2311.06124) · [Null-frame verification](verify/solution/check_point_horizon.py)

For \(D=G\) the electric magnitude is \(d=|\alpha|=\Delta\), and the tangential one-form in the convention of §1 is \(\star_3G|_S=h-2\Phi Z\). In the limit the normal-plane curvature is \(-R_{vrvr}\), with \(g_{vr}=1\). From \(g_{vv}=-r^2d^2,\ g_{vA}=rh_A\) one obtains \(R_{vrvr}=d^2+|h|^2/4\). The contribution from the second derivative of \(g_{vv}\) is \(d^2\); the Christoffel product contributes \(\gamma_{AB}(h^A/2)(h^B/2)\). Thus at the event
\[
       H_h:=|h|^2=-4(K_{\rm el}+d^2),\qquad
       z:=h\cdot Z=\frac{H_h+4\Phi^2-b^2}{4\Phi},\qquad
       \mathcal I=2|h-3\Phi Z|^2.                                             \tag{897}
\]
For example the local magnetic equation used here is the contraction of Kayani's horizon gaugino equations, and holds also in the equal-field truncation. This explains why an ambient curvature contraction, despite the generally unknown transverse derivatives of the physical fields, supplies the requisite intrinsic norm. [Kayani, horizon relations for the graviphoton and unit form](https://arxiv.org/abs/2608.22509)

### Inverting the cubic, including on either axis

By (1), a nonzero electric scalar at the event is nonzero on the connected cut. The homogeneous alternatives have \(h=3\Phi Z\) and constant \(X^i,\Delta\). For the inhomogeneous alternatives use (3)–(9) and §84, including the minimal intrinsic branch. Rescale the auxiliary \(\sigma\) to be one at the chosen event. Put \(u_i=1/X^i\) there, \(s=x-x(p)\), \(\tau=x(p)-x_0\). Then
\[
 H(s)=\prod_i(u_i+s),\qquad P_3(s)=H(s)-\frac{m}{4g^2}(s+\tau)^2-\frac{d^2}{m},
 \qquad \Delta(s)=dH(s)^{-2/3}.                                               \tag{898}
\]
Write \(p_0=P_3(0)\). The inverse is
\[
       p_0=\frac{H_h-z^2}{b^2+d^2},\qquad
       m=d^2+H_h-4\Phi^2 p_0,\qquad m\tau=2g(z-2\Phi p_0).                    \tag{899}
\]
For a direct derivation, use the angular vectors \(Y=\partial_y\), \(T=k\partial_z-\tau\partial_y\) at the event, where the signed constant \(k=\alpha(p)\) has \(k^2=d^2\). With metric duals understood, set \(P=-ds/g,\ N=-T/g\) there. From (7)–(8),
\[
 h=Y+\Phi P,\quad 2Z=P+N,\quad P\perp Y,T,\quad |P|^2=4p_0,\quad
 |Y|^2=m-d^2,\quad Y\cdot T=-m\tau,\quad |T|^2=4g^2(1-p_0).                 \tag{900}
\]
All scalar products extend to the collapsing orbits by continuity. These equations give the last two formulas in (899). In \(m(1-p_0)=d^2+(m\tau)^2/(4g^2)\) substitute them and cancel the quadratic terms in \(p_0\). The remaining equation is the first formula in (899). Its denominator is strictly positive.

If \(h=3\Phi Z\), pairing with \(P\) in (900) gives \(p_0=0\), since \(\Phi>0\). Then \(z=3\Phi\) and \(m\tau=6g\Phi\). But \(H'(0)=\sum_i X^i=3\Phi/g\), and hence \(P_3'(0)=0\) as well. Every endpoint root on a nonconstant compact cut is simple. Indeed \(|ds|^2=4g^2P_3/H^{1/3}\) would bound \(|ds|\le C|s-s_*|\) near a multiple root and force \(s=s_*\) along paths from its level. This proves the equivalence in (895) even at an axis. On a homogeneous cut (899) formally gives the double root at zero and reproduces its constant data.

For an inhomogeneous cut let \(s_1<s_2<s_3\) be the roots. The physical range is \([s_1,s_2]\), with \(s_1+\min u_i>0\). In the primitive spherical angles the two spins and the three traceless charge parameters are
\[
  C=\frac{m}{4g^2},\qquad a=\frac{s_3-s_1}{C},\quad b_{\rm spin}=\frac{s_3-s_2}{C},
       \qquad k_i=\frac{3(u_i-\bar u)}{C},\quad \bar u=\tfrac13\sum_i u_i .     \tag{901}
\]
The mean shift restores the zero-sum convention of (3), so that the original roots are \(x_i=s_i+\bar u\) and have sum \(C\). Formula (474) fixes the two collapsing periods on the cover. This proves the claimed reconstruction directly, without identifying any physical horizon angle in advance. [Published spherical parameter map, Appendix on near-horizon geometry](https://arxiv.org/abs/2311.06124) · [Intrinsic reduction, including minimal data](#84-a-rotation-from-the-electric-horizon-field-or-the-topology-alone)

### Two Maxwell tensors suffice at unequal scalar values

Take any pair \(i,j\) with \(u_i\ne u_j\) and form two physical two-forms *at the event*,
\[
   D=\frac{u_i^2{\bf F}^i-u_j^2{\bf F}^j}{u_i-u_j},\qquad
   L=u_i^2{\bf F}^i-u_iD .
\]
The electric magnitudes of \(D,L\) are \(d,0\), respectively. From (9), \(u_i^2\star_3{\bf F}^i|_S=u_iY+T\), so their magnetic one-forms are \(Y,T\) up to a common orientation. This last formula also holds for homogeneous data by taking \(Y=3\Phi Z,\ T=-2gZ\) in the horizon flux equation. Consequently
\[
     m=\sqrt{\operatorname{tr}D^4-I_D^2},\qquad
     d^2=\frac{m-I_D}{2},\qquad m\tau=-\tfrac12D_{\mu\nu}L^{\mu\nu}.             \tag{902}
\]
These three contractions and the scalars reconstruct (898), even where the two magnetic vectors are collinear. Moreover a single test for homogeneity is
\[
      (D+\tfrac{3\Phi}{2g}L)\wedge(D+\tfrac{3\Phi}{2g}L)=0
                                      \quad\hbox{at the event}.               \tag{903}
\]
Indeed the tested form has nonzero electric component and zero \(vA\) entries. Its wedge square vanishes exactly when its whole tangential magnetic part vanishes, as is seen first in the \(vrAB\) components and then by factoring out \(dr\). On an inhomogeneous cut this would require \(Y=(3\Phi/2)N\). The Gram determinant of \(Y,T\), by (900), is \(4g^2d^2p_0\). Thus \(p_0=0\), so \(P=0,\ N=2Z,\ h=3\Phi Z\), already excluded there. Conversely (903) holds everywhere on a homogeneous cut. In particular it is enough to measure simplicity of one specified combination of field strengths at one point for the homogeneous exterior tests of this theorem. No pairwise alignment on an open subset of the timelike exterior is required.

### An alternative using only the electric function on the cut

Let \(q=|\nabla_\gamma\Delta|^2\), \(l=\operatorname{div}_\gamma\nabla_\gamma\Delta\) at the event, where \(\gamma\) is its cut metric. For (898) set \(D_1=(dH^{-2/3})'(0)=-2d\sum X^i/3\ne0\), \(D_2=(dH^{-2/3})''(0)\). The density in (7) is constant, so with \(B=4g^2P_3/H^{1/3}\) one has \(q=B(0)D_1^2,\ l=B'(0)D_1+B(0)D_2\). Hence
\[
 B_0=q/D_1^2,\quad B_1=(l-B_0D_2)/D_1,\quad
 p_0=B_0/(4g^2),\quad p_1=(B_1+H'(0)B_0/3)/(4g^2).
\]
Here \(m\tau=2g^2(H'(0)-p_1)\) and \(m=[d^2+(m\tau)^2/(4g^2)]/(1-p_0)\). The denominator is positive by (898). These formulas remain regular at either axis because the expressions on the principal orbits extend continuously. In particular **one critical point of positive electric strength with zero Laplacian forces homogeneity**. At an axis of an inhomogeneous cut the Laplacian is \(B'(0)D_1\ne0\).

Even in minimal theory the scalar value and its first derivative cannot replace this test. To see this, prescribe any homogeneous minimal strength \(d^2>3g^2\) in the spherical range. For \(u_i=1\) take \(w>3\) close to 3, \(m=d^2+g^2w^2,\ m\tau=2g^2w\). Then (898) factors as \(s[s^2+(3-m/(4g^2))s+3-w]\). There is one negative root strictly above \(-1\), the second root is zero, and the third is positive. The first assertion follows also by evaluating (898) at \(-1\). At the second axis \(\Delta=d,\ d_\gamma\Delta=0\), exactly as on the homogeneous solution, but the root is simple. These are regular unequal-spin CCLP data arbitrarily close to the regular equal-spin reference. Choosing the usual positive radial scale gives the corresponding CCLP black holes. [Minimal polar metric](https://arxiv.org/abs/2208.00896) · [Original CCLP solution](https://arxiv.org/abs/hep-th/0506029)

The checker verifies the Lorentzian projector with arbitrary transverse Maxwell components, the curvature calculation in a varying Gaussian-null metric and all three inverses algebraically. A second implementation uses the primitive-angle metric and differentiates the published gauge potentials. It recovers the spins and charge parameters at fifteen samples, including points within \(10^{-20}\) of both axes. The maximum absolute discrepancy was \(9.70\times10^{-79}\) at 80-decimal working precision. Exact axis validity follows from the simple-root argument. A December search on supersymmetry, rigidity and near-horizon geometry returned the toric CKY paper and an elliptic deformation of a ten-dimensional product geometry. [Checker](verify/solution/check_point_horizon.py) · [Archived query] [not included: `../sources/search_point_horizon_dec25.xml`] · [December toric theorem](https://arxiv.org/abs/2612.21238)
*[SD lines 12439–12466: §169 (Claim B)]*

## 169. When rational field measurements force two exterior rotations

**Theorem 169.** Use the positive-electric horizon and conformal-domain assumptions of Theorem 168. For an inhomogeneous cut, compute \(P_3(s)\) and \(\tau\) from one event by (898)–(902). If the cubic is irreducible over a real field \(K\) containing its coefficients and \(\tau\), the **two primitive rotations act on the whole exterior**. On the spherical cover the ratio of the canonical angular components generates the splitting field over \(K\), with degree three or six. For rational coefficients and \(\tau\) the reducible cases also have an exact test below. These statements deduce toricity even if the spacetime admits interior null points. Toricity alone leaves the separability question open.

For example, in unit AdS radius suppose the scalar values at the event are \((2,1,1/2)\) and the two forms of (902), constructed with the first two species, give
\[
          (I_D,\operatorname{tr}D^4,D_{\mu\nu}L^{\mu\nu}/2)=(0,576,-6).       \tag{904}
\]
Then the exterior is toric. No exterior measurements or assumptions about the angular identifications are needed. More generally fix rational \(u_i=1/X^i>0\) of product one, \(c=d^2/(4g^2)>0\) and \(M=m/(4g^2)>0\), in fixed units. On every bounded regular interval for the remaining displacement \(\tau\), the number of reduced rational displacements of denominator at most \(B\) at which this argument can fail to give toricity is \(O(B^{4/3})\), out of order \(B^2\). The assertion counts intrinsic parameters; it assigns no probability distribution to black holes. [Intrinsic period vectors](#84-a-rotation-from-the-electric-horizon-field-or-the-topology-alone) · [Symmetry continuation from a spherical horizon](#82-a-global-rotation-at-every-regular-spherical-horizon)

Write \(s_1<s_2<s_3\) for the roots, \(y=-\tau\), and introduce the three ordinary residues
\[
                  w_i=\frac{s_i-y}{P_3'(s_i)},\qquad
                  w_1+w_2+w_3=0,\qquad R=-w_2/w_1 .                          \tag{905}
\]
The sum follows from the partial fractions of \((s-y)/P_3(s)\) at infinity. Substitution gives \(R=(s_3-s_1)(s_2-y)/[(s_3-s_2)(s_1-y)]\), the primitive ratio (475), allowing infinity. A dense line on the horizon torus has the same closure after a finite period change. Its extension to the physical collar and through the exterior is Theorem 84.

For an irreducible cubic the transitive permutation group contains a three-cycle. No residue vanishes. If \(R\) belonged to \(K\), the consecutive residue ratios under this cycle would coincide, be real and have cube one. Three equal nonzero residues cannot sum to zero. In fact the cycle acts by \(R\mapsto (R-1)/R\), and the interchange of the first two acts by \(R\mapsto1/R\). A cycle has no real fixed point. The fixed points of the three transpositions, obtained by conjugating the second transformation by the first, are all rational or infinity. They have just been excluded. The stabilizer of \(R\) in the splitting group is therefore trivial, proving the field assertion and the torus conclusion.

If the cubic and the mark \(y\) are rational, complete splitting gives a rational direction. In the remaining reducible case factor \(P_3(s)=(s-r)(s^2-U s+V)\) with \(r,U,V\) rational and the quadratic irreducible. The direction is rational exactly when
\[
                         y=r\quad\hbox{or}\quad (2r-U)y=rU-2V .              \tag{906}
\]
Indeed the quadratic conjugation fixes the residue at \(r\) and swaps the others. If the fixed residue is nonzero, rational projective ratios force the swapped pair to agree. Conversely equality forces the projective triple to be a permutation of \((1,1,-2)\). If the fixed residue is zero the other two are opposite, also a rational direction. To test equality of the swapped pair, let \(x_1,x_2\) be the quadratic roots and subtract \((x_i-y)/P_3'(x_i)\) for them. Multiplying by the nonzero \((x_1-x_2)(x_1-r)(x_2-r)\) reduces the numerator to \((2r-U)y-rU+2V\). This proves (906) without choosing the rational root's position in the ordering. In a rational-direction case this test provides one exterior circle; there can still be a second.

At (904), (902) gives \(m=24,d^2=12,\tau=1/4\), and \(8P_3=8s^3-20s^2+4s+1\). The signs at \(-1/2,0,1/2,3\) are \(-,+,-,+\), verifying positivity of all scalar factors on the compact interval and the physical event placement. The cubic has no root modulo three, proving irreducibility. The two measured unscaled spatial magnetic fields have squared norms \(8,7/2\) and mutual product two. Evaluation in the independent unified-angle formula (226) yields \(R=7.6449325809191\ldots\). The torus conclusion uses the exact cubic.

For the counting statement it suffices to count reducible cubics, since every irreducible one gives both rotations. Exclude finitely many primes so that \(u_i,c,M\) are integral at all remaining primes and \(M\) is a unit there; include 2 among the excluded primes. If such a prime divides the reduced denominator of \(\tau\) to order \(e>0\), the cubic coefficients in descending order have valuations \(0,\ge0,-e,-2e\). A rational root must have negative valuation \(-f\). If \(3f<2e\) only the constant term has the least valuation; if \(3f>2e\) only the cubic term has it. Hence \(3f=2e\), which requires \(3\mid e\). Every exceptional denominator is thus one of finitely many fixed integers times a perfect cube, by reducing the excluded prime exponents modulo three. There are \(O(B^{1/3})\) such denominators and \(O(B)\) possible numerators for each in the fixed bounded interval. For comparison, counting coprime numerators by Möbius inversion gives \( |J| B^2\prod_p(1-p^{-2})/2+O_J(B\log B)\) for any interval \(J\) of positive length: sum first over the common divisor and use the interval length times the denominator with error at most two. The product is positive by absolute convergence. The example's independent finite check finds irreducible cubics at all 798 tested displacements in \((1/5,2/7)\) of denominator at most 180 satisfying the valuation criterion. [Symbolic and numerical checks](verify/solution/check_measured_rotations.py) · [December search] [not included: `../sources/search_point_horizon_dec25.xml`]
*[SD lines 12468–12544: §170 (Claim B)]*

## 170. Uniqueness at every fixed positive electric strength and scalar triple

**Theorem 170.** Work in either of the physical theories under the smooth future-horizon, causal-domain and round source-free global-AdS hypotheses of Theorem 168. Fix **arbitrary** scalar values \(X^i>0,\ \prod X^i=1\), an electric magnitude \(d>0\) and a value \(m>0\) at **one horizon event**, in fixed units. Here \(d,m\) are the spacetime measurements (896)–(899), or just (902) when two scalar values differ. In minimal theory set \(X^i=1\). On the inhomogeneous branch, only **countably many** values of the remaining displacement \(\tau\) can allow a black-hole exterior other than the regular CCLP solution in minimal theory or KLR in STU. At every other admissible \(\tau\) the complete unquotiented exterior, including its parameters (901), is determined by that event. The two rotations, separability of the base and fields, and strict exterior timelikeness follow. The countability conclusion remains true if the homogeneous spherical datum on this slice is included, as it adds at most one value of \(\tau\). No nonresonance assumption on a homogeneous reference is needed.

Equivalently, in the unified spherical reference parameters fix both independent traceless \(k_i\) and the positive parameter \(\kappa\). The same uniqueness holds off at most countably many points on **each such one-dimensional level**, including every minimal \(\kappa>0\) for which the level exists. Indeed set the sum of the original three roots to one, take \(H(x)=\prod(x+k_i/3)\) and write the orbit cubic as \(H(x)-(x-x_0)^2-\kappa^2/36\). The varying scalar displacement here is \(-x_0\). More generally at the normalized event (898) the sum in the zero-mean coordinate is \(M=m/(4g^2)\) and \(\kappa=3d/(gM^2)\). Thus fixing \(X^i,d,m\) at one point prescribes the unified charges and this electric parameter, while also prescribing which point can be sampled. A full-measure result in the four-dimensional space does not exclude an exceptional level of either kind. [Pointwise reconstruction](#168-recovering-a-horizon-from-fields-at-one-spacetime-event) · [Unified spherical coordinates, Appendix B](https://arxiv.org/abs/2311.06124)

### The interval of compact cuts with these fixed quantities

It is enough to allow any real constants \(u_i\) and set \(H(s)=\prod_i(s+u_i)\), restricting physical roots to \(s>e=-\min_i u_i\). In the event formulation \(u_i=1/X^i,\ H(0)=1\). Fix \(M>0,c>0\). In (898) \(c=d^2/(4g^2)\). Write
\[
 P_3(s)=H(s)-M(s+\tau)^2-c/M,\qquad
 Z(s)=3s+\sum u_i,\qquad M_*(s)=\frac{H'(s)^2+4c}{4H(s)} .                  \tag{907}
\]
We will allow the sampling coordinate zero to lie outside the candidate compact interval. Only the intrinsic parameter family is extended this way. Every actual inhomogeneous cut with the prescribed positive-electric measurements belongs to the family with ordered roots \(e<s_1<s_2<s_3\). Conversely these inequalities give a smooth spherical cover with compact range \([s_1,s_2]\) by (7)–(9), (474). The event condition is then \(0\in[s_1,s_2]\).

On \(s>e\), \(H,H',Z>0\). The function \(M_*\) diverges at both ends and has one strict minimum at \(s_c\). In fact
\[
 (H'^2+4c-4HZ)'=-12H,\qquad
 M_*'=-H'(H'^2+4c-4HZ)/(4H^2).
\]
The expression in parentheses starts positive at \(e\) and tends to minus infinity. If the compact interval exists then \(M>M_*(s_c)\). In that case let \(v_-<s_c<v_+\) be the two roots of \(M_*(s)=M\). Define
\[
  \tau_{\rm hi}=H'(v_-)/(2M)-v_-,\qquad
  \tau_{\rm lo}=H'(v_+)/(2M)-v_+ .                                           \tag{908}
\]
Exactly the open interval \(\tau_{\rm lo}<\tau<\tau_{\rm hi}\) yields three such roots. To check this, let \(s_d>e\) solve \(H(s_d)=c/M\). All three roots must have \(s\ge s_d\). Plot algebraically the two functions \(-s\pm\sqrt{(H(s)-c/M)/M}\) on this half-line. The minus branch decreases strictly. The plus branch increases at its two ends. Its derivative is negative precisely when \(M>M_*(s)\), namely between \(v_-\) and \(v_+\); both are strictly above \(s_d\). This proves (908) and the interval count, including a possible simple root at \(s_d\) where the branches join. At the upper endpoint the two smaller roots merge at \(v_-\); at the lower endpoint the two larger ones merge at \(v_+\). Each merger has \(P_{3,ss}=2(Z-M)\ne0,\ P_{3,\tau}=-H'\ne0\).

The components of the intrinsic rotation obey (905). Their ratio is a nonconstant real-analytic projective function of \(\tau\) in this open interval. At the upper merger it tends to one since \(v_-+\tau_{\rm hi}=H'(v_-)/(2M)>0\). In the interior, equality to one would require \((s_2-s_1)(s_3+\tau)=0\). But \(s_3\) lies on the positive square-root branch strictly above \(s_d\). The denominator of (905) may vanish; projective analyticity includes that direction as well. Each rational direction has a discrete preimage. Removing these countably many displacements makes the collar toric by §84. That step uses smoothness and the coupled five-dimensional equations. A rational direction can still give a toric or a standard exterior.

The area of the spherical cover is another choice of the last measurement. Integrating (7) over the primitive periods (474) gives
\[
   |S|_{\rm cov}=\frac{\pi^2 |k|}{g^4(s_3-s_1)(s_3-s_2)}
                  =\frac{\pi^2\kappa}{3g^3 ab}.
\]
In fact the absolute determinant of the two period vectors is \(|k|(s_2-s_1)/(4g^4|P_3'(s_1)P_3'(s_2)|)\). As \(\tau\) increases, \(ab=P_3'(s_3)/M^2\) increases strictly. Set \(D=s_3-s_1, E=s_3-s_2\); differentiating gives \(d[P_3'(s_3)]/d\tau=2M[2(D+E)(s_3+\tau)/(DE)-1]>0\), since \(H(s_3)>H(s_1)\) implies \(2(s_3+\tau)>D\). The cover area therefore decreases from infinity to its minimum at the homogeneous endpoint. Even if only the physical area on an unspecified finite quotient is known, the exceptional areas are contained in the countable union of exceptional cover areas divided by positive integers. At all other admissible areas the global identification fixes the covering degree to one. In particular every prescribed pair of intrinsic charges and positive \(\kappa\) has at most countably many exceptional *physical areas*. This uses no period quantization for the exterior Maxwell fields.

### A path of angular operators at fixed electric parameter

We recall exactly which angular problem is used. At any integer radial order \(n\ge1\), for torus-invariant coefficients about the reference cone use the metric potential \(u\) and two centered Maxwell potentials of (243). Their necessary linear system is (245), with \(L=-\partial_\eta G\partial_\eta\),
\[
 G=(1-\eta^2)C(\eta),\qquad C(\eta)=\tfrac12[(1+\eta)a+(1-\eta)b],
 \quad a=(s_3-s_1)/M,\quad b=(s_3-s_2)/M .                                  \tag{909}
\]
The charge entries \(k_i=3(u_i-\bar u)/M\) are fixed throughout. For minimal theory retain only the gravitational row, or embed in equal-field STU. The normalized operator removes the constant metric potential and projects its output off the constants at \(n=1\), precisely (245)–(248). This fixes the known radial scale. All domains below are fixed Sobolev spaces of axisymmetric functions on the unit round two-sphere, with \(H^8\) for the metric potential, \(H^4\) for the magnetic potentials and \(L^2\) for the outputs. The measure on invariant functions is a constant multiple of \(d\eta\).

The normalized family is holomorphic and Fredholm of index zero along any continuation with \(a,b\ne0\) and \(b/a\notin(-\infty,0]\). Here is the regularity argument at the axes, including complex values of the two parameters. The invariant \(L\) extends as \(-\operatorname{div}_{S^2}(C\nabla)\), elliptic whenever the segment from \(a\) to \(b\) avoids zero. The smooth invariant operators \(L\), multiplication by functions of \(\eta\), and \(G\partial_\eta=C\nabla\eta\cdot\nabla\) suffice for the lower terms of (245). In (341) [not included] at zero weight and on the cone, the four Hessian entries on \(x^w f(\eta)\), after stripping the radial power, are \(w^2f,wG f',w f',(w-L)f\). In each trace product of (342) [not included] an off-diagonal derivative is multiplied by \(G\) times a smooth reference derivative; all contractions of two transverse gradients also carry \(G\). Thus there are no singular bare derivatives at a pole in the resulting scalar operator. The metric leading part is \(L^4/48\), the magnetic leading part \(L^2 I\); the other diagonal terms are lower order. The Maxwell-output map from \(u\) has order at most four and is compact on the stated domain. Removing it leaves a triangular Fredholm operator with a bounded upper off-diagonal block. Elliptic parametrices on the round sphere can be averaged over its axial rotations to obtain the invariant-space parametrices. Smooth elliptic regularity then gives the usual smooth polar conditions on kernels. The index starts at zero at physical spins and is constant on the path. The equality of the physical and two-sphere domains can also be seen at a regular pole: an invariant smooth function on the solid torus is smooth in squared normal distance, a smooth coordinate in \(1\mp\eta\). These statements require no extension of a physical spacetime to complex parameters. [Angular system and removal of the slope](#46-global-stu-uniqueness-at-generic-charges-for-every-fixed-spin-pair) · [Tensor derivation of the gravitational principal part] [not included: `#61-a-two-end-linear-rigidity-theorem-for-every-toric-cclp-and-klr-background`]

At the real endpoint with the two smaller roots equal, the common positive spin can be a genuine transverse resonance. Instead we reach a **negative** common spin by continuing the labels of the three roots. It matters that the angular operator stay elliptic on this path. For that purpose set
\[
                        t=\frac{s_2-s_1}{s_3-s_1}\quad(0<t<1).               \tag{910}
\]
It decreases from one to zero along (908), with nonzero derivative throughout. Indeed \(s_i'=2M(s_i+\tau)/P_3'(s_i)\) and both \(s_2+\tau,s_3+\tau\) are positive. Also \(|s_1+\tau|<s_2+\tau\) since \(H(s_1)<H(s_2)\). Thus \(s_3'-s_2'>0\) and \(s_2'-s_1'<0\). In the case \(s_1'<0\), use \(|P_3'(s_1)|=(s_2-s_1)(s_3-s_1)>|P_3'(s_2)|\) for the second inequality. At either merger the corresponding pair separates linearly in a local square root of the parameter difference, with nonzero coefficient by the derivatives following (908). Hence \(t\) is a regular complex coordinate there on the curve of labeled roots. The physical root functions \(A(t),B(t),C_3(t)\), in increasing order on the real interval, and \(\tau(t)\) extend holomorphically to a neighbourhood of the closed segment \([0,1]\); one glues their local inverses along the segment. The separation \(C_3-A\) stays nonzero there after shrinking the neighbourhood.

Start at a physical point with labeling \((A,B,C_3)\). Near \(t=1\), interchange \(B,C_3\) on the square-root cover. On the resulting sheet \((A,C_3,B)\) the ratio \(b/a=(t-1)/t\) is negative on the open real interval, so use the segment displaced slightly into \(\Im t>0\). Its ratio has strictly positive imaginary part. At the first junction \(b/a\) itself is a regular coordinate through zero at the merger, with \(a\ne0\). The starting positive ray and the displaced middle sheet can be joined in its upper half punctured disk. Near \(t=0\) interchange the physical \(A,B\) on the cover and continue with labeling \((B,C_3,A)\). At this junction \(a/b\) is a regular coordinate through zero with \(b\ne0\); on the displaced middle segment its imaginary part is negative. A small lower half disk joins it to the positive ray on the last sheet. These two charts describe ordinary transpositions at simple double roots, independently of any other complex branch points. On the last sheet follow real \(t\) to one. Both spins are negative, \(b/a=1/t>0\), and both have the same nonzero limit
\[
                 a_*=1-Z(v_+)/M<0 .                                          \tag{911}
\]
The formula follows since the third, now smallest, root at the merger is \(M-\sum u_i-2v_+\). Throughout both junctions and the intervening path no segment from the two spins contains zero. This gives a connected chain of holomorphic Fredholm charts from the physical interval all the way to (911). Passing straight through a spin of zero, or using the middle sheet on the real segment, would not establish this fact.

### Invertibility of the formal endpoint for every order

Set \(v=v_+\), \(t_i=(v+u_i)/Z(v)>0\), so that \(\sum t_i=1\). The common-spin coefficients have exactly the form (882) with \(A=a_*\): for example \((1-a_*)(t_i-1/3)/2=(u_i-\bar u)/(2M)=k_i/6\). The angular functions are now ordinary axial spherical harmonics. Their eigenvalues for \(L\) are \(a_*j(j+1)\). At every \(j,n\ge1\) the determinant is \(D_{j,n}(a_*)\) from (380). Equation (885) proves that its nonzero roots are all positive for **every** positive triple \(t_i\). Thus no positive-degree kernel exists. This invocation is a polynomial statement at a real negative argument, for which no Riemannian common-spin solution is being asserted.

For the monopole the individual coefficients \(g_i=a_*+(1-a_*)t_i\) are positive even at this formal endpoint. Write \(U_i=v+u_i\), \(Q=H'^2+4c=4MH\), evaluated at \(v\). Directly,
\[
 Q g_i=Q-4H(U_j+U_k)=[U_i(U_j+U_k)-U_jU_k]^2+4c>0 .
\]
Also \(H'^2\ge3HZ\), by the sum of the squared differences of the three pair products, so \(-1/3<a_*<0\). At angular degree zero, \(S=\sum g_i=1+2a_*<1\) and the eight-dimensional characteristic identity (383) remains a polynomial identity. Its edge factors are \(0,0,-2a_*\), now nonnegative. The first singleton level of dimension three has eigenvalues at least \(-2S>-2\); the first scalar level is \(-1\). The last four-dimensional block is minus the outer product of \((\sqrt{g_1},\sqrt{g_2},\sqrt{g_3},-\sqrt{-2a_*})\) with itself, with its sole nonzero eigenvalue \(-1\). An order \(n\ge2\) would require eigenvalue \(-n^2\), which is impossible. At \(n=1\) the gravitational monopole was removed. Its two centered Maxwell equations have least eigenvalue
\[
           1-S/3-4\sqrt{r_c/6}
  = (1-a_*)\left[2/3-2\sqrt{\sum_i(t_i-1/3)^2/6}\right]>0 .
\]
The strict inequality follows from positivity of the three \(t_i\). This proves injectivity of the normalized angular system at (911) for each \(n\); index zero gives invertibility.

For fixed \(n\), noninvertibility on the physical interval is consequently discrete. Indeed at each point of the holomorphic parameter path split off the finite-dimensional kernel and cokernel. Invert the complement locally to leave a square matrix with holomorphic determinant. An accumulation on the physical interval would make each such local determinant vanish identically along the chain, contradicting the invertible endpoint. Taking the countable union over \(n\) and over rational directions completes the parameter exclusion. At a remaining value every first angular difference is zero in (245). The only remaining reconstruction freedom at fixed invariant potentials is a holomorphic two-form, whose monomials have strictly positive common phase weight and cannot be torus invariant, as proved in §§44–46. Removing the signed slope by a cut comparison now gives equality of all physical coefficients in one Gaussian-null chart. Section 22 gives equality of the smooth fields on an outer collar; §27 continues the identified model over the whole causal exterior and fixes its sign and angular cover. This proves the exterior conclusion without imposing timelikeness beyond the collar.

The verifier continues the actual roots of three complex cubics, reidentifying them only by proximity between successive points. The resulting permutation of the physical order is \((2,3,1)\) in every test. It includes the resonant *positive* homogeneous size \(1/6\). The minimum sampled relative distance from zero to the complex angular segment was \(0.0095938588\); the maximum normalized cubic residual was \(2.413\times10^{-16}\). An exact check removes the angular coefficient poles in the curvature expression and verifies its eighth-order principal term. There were 195 direct nonprojected matrix checks at the three formal endpoints and three separate order-one projections. These finite checks control normalizations and the choice of sheet. The exclusion at unbounded order follows from (885) and the monopole argument. [Verifier](verify/solution/check_fixed_electric_cubic.py) · [Positive-root proof](#164-all-conjugate-sizes-at-a-transverse-resonance-are-positive) · [Post-cutoff search] [not included: `../sources/search_point_horizon_dec25.xml`]
*[SD lines 12546–12607: §171 (Claim B)]*

## 171. A single electric Laplacian determines the exterior on every fixed first-derivative slice

**Theorem 171.** Let a smooth compact connected supersymmetric future horizon in either physical theory bound a connected domain of outer communications with the smooth, source-free round global-AdS end and causal hypotheses of §26. Let \(\gamma\) be the cut metric and \(\Delta=|\alpha|\) the intrinsic electric scalar in \(g_{vv}=-r^2\Delta^2+O(r^3)\) in affine Gaussian-null coordinates. Fix the values of \(X^i\), \(d=\Delta>0\) and \(q=|\nabla_\gamma\Delta|^2\) at **one event**. In minimal theory the scalar values are all one. For **every** such choice there are at most countably many values of
\[
                         l=\operatorname{div}_\gamma\nabla_\gamma\Delta
\]
at the same event that can support a nonmodel exterior. At every other admissible value the entire exterior is the known positive-scale CCLP solution in minimal theory or KLR in STU. The measured scalars and the electric two-jet give its parameters by (898)–(901). This includes unequal spins and varying horizon scalars, without assuming the horizon topology or any exterior rotational symmetry, separability, or a strictly timelike open exterior. In particular **at a positive electric minimum**, for every prescribed minimum value and every prescribed scalar tuple there can be only countably many exceptional values of its Laplacian. At a critical point with \(l=0\) the separate homogeneous tests of §§163–168 [§§165–167 not included; only part of §163 included] apply.

With two inequivalent STU species this theorem has a version using only Maxwell tensors at the event. Construct \(D,L\) as in (902). Fix the scalar values, the electric magnitude of \(D\), and \(L_{\mu\nu}L^{\mu\nu}\). Then at most countably many values of \(D_{\mu\nu}L^{\mu\nu}\) can fail to give the entire KLR exterior. In this formulation neither derivatives, curvature, nor the two horizon rotations are measured. This generic conclusion does not identify the exceptional set with a set of actual black holes.

### A real curve through all the measured data

Put \(u_i=1/X^i,\ U=\sum_i u_i,\ h=\sum_i X^i,\ c=d^2/(4g^2)\) and \(H(s)=\prod_i(s+u_i)\). Thus \(H=1+hs+Us^2+s^3\). At an inhomogeneous cut use the normalization (898). Define
\[
 D_1=-2dh/3,\qquad D_2=d(10h^2/9-4U/3),\qquad
 p=\frac{q}{4g^2D_1^2},\qquad w=\frac{m\tau}{2g^2},\qquad M=\frac{m}{4g^2}.
\]
Equations (898)–(900) give the pointwise restriction \(0\le p<1\) and the real parameterization
\[
 M=\frac{w^2/4+c}{1-p},\quad
 P_3(s)=p+(h-w)s+(U-M)s^2+s^3,\quad
 l=4g^2[(h-w-hp/3)D_1+pD_2].                                                 \tag{912}
\]
Thus \(l\) is an affine function of \(w\) with nonzero derivative. In the two-species formulation, \(p=1-L_{\mu\nu}L^{\mu\nu}/(8g^2)\), \(w=-D_{\mu\nu}L^{\mu\nu}/(4g^2)\). The inequality \(q<16\Phi^2d^2\) follows. All values \(0\le p<1\) occur in regular compact intrinsic data for the prescribed scalars and strength, as the large-parameter construction below also shows.

For \(p>0\) one has \(P_3(-\min u_i)<0\) from (898), and \(P_3(0)>0\). Three distinct compact-cut roots with the measurement in their physical interval exist precisely when \(P_3(s)<0\) for some \(s>0\). Then there is one root between \(-\min u_i\) and zero and two positive roots. At \(p=0\) divide off \(s\). For \(w>h\) the quadratic has opposite-sign roots and zero is the second endpoint. For \(w<h\) it must have two positive simple roots, again equivalent to the same strict negative test at some positive \(s\). At \(w=h\) a double zero can be a homogeneous endpoint. In particular the entire range \(l>0\) at a minimum satisfies the strict intrinsic regularity test. A homogeneous nonspherical alternative could occur only at \(q=l=0\).

At each fixed \(s>0\), \(P_3(s)\) is a strictly concave quadratic in \(w\). The intersection of the sets on which all these quadratics are nonnegative is a closed interval, possibly empty, bounded since any one of the inequalities bounds \(w\). The open set passing the strict test therefore consists of the real line or at most two unbounded intervals. There is one detail at \(p=0,w=h\) when \(M>U\). The third root there is \(M-U>0\) and the two small roots cross at zero. One of them is identically zero; the other is analytic by the simple-root theorem on the residual quadratic. Continue the physical operator through this point with these **analytic** labels. Sorting them on the other side exchanges the axial variables, which conjugates (245) by \(\eta\mapsto-\eta\) and preserves its kernel dimension. The common positive spin and the charge parameters there are regular. For \(M\le U\) the point does not pass the strict test. Thus every relevant analytic interval reaches a large real \(|w|\) end, including when the homogeneous data at the measured point are resonant or outside the spherical range.

### The angular inverse near the flat cone

For fixed first-derivative data and \(|w|\to\infty\), two small roots are \(O(1/|w|)\), and the third is \(s_3=M-U+O(1/|w|)\). Indeed substitute \(s=y/w\) into (912). The limiting polynomial for bounded \(y\) is \(p-y-y^2/[4(1-p)]\), with distinct roots \(-2(1-p)\pm2\sqrt{1-p}\). This includes the exact zero root at \(p=0\). The implicit function theorem in \(1/w\) treats both signs; Vieta gives the remaining root. In particular the short interval lies in the physical scalar range and contains the measured event. Set
\[
 A=1-U/M,\qquad \epsilon=1-A,\qquad t_i=u_i/U .
\]
Then (901) implies
\[
       a=A+O(\epsilon^{3/2}),\qquad b=A+O(\epsilon^{3/2}),\qquad
       k_i=3\epsilon(t_i-1/3),\qquad \epsilon\downarrow0.                     \tag{913}
\]
The last equality of parameters is exact. Thus the unequal-spin torus-invariant angular operator is within \(O_n(\epsilon^{3/2})\) of a fixed-scalar-ratio common-spin operator, in the fixed domain-to-range norms of §170. This uses the coefficients of (245) at \(a=b=1\), where (909) is elliptic and the differential coefficients are analytic. The pole behavior of the stationary spinor lapse in a physical metric is unnecessary for this estimate.

We claim the inverse of the normalized common-spin operator for fixed \(n\) costs at most \(C_n/\epsilon\) in these norms. It preserves each Legendre degree \(j\). At \(A=1\), set \(J=j(j+1)\). The Maxwell scalar block and gravitational quartic of (380) reduce respectively to
\[
  (j^2-n^2)((j+1)^2-n^2),\qquad
                      \prod_{i=-1}^2[(j+i)^2-n^2].                          \tag{914}
\]
The charge couplings vanish there, and the metric entry is the second expression divided by 48. Thus at positive degree the nullity is three for \(n=j,j+1\), one for \(n=j-1,j+2\) if positive, and zero otherwise. The order of the zero of the **whole** three-by-three determinant in \(A\) is exactly that nullity by (885) at fixed positive \(t\). Indeed (380) differs from the determinant by a fixed nonzero factor. Split its matrix at \(A=1\) into kernel, cokernel and invertible complement. If the nullity is \(k\), the zero Schur complement has the form \((A-1)S'+O((A-1)^2)\); its determinant has order \(k\) only if \(S'\) is invertible. The block inverse therefore loses at most one power. This argument deals with degeneracy between the two matter modes and the metric.

At \(j=0,n=1\) the remaining Maxwell eigenvalues are bounded below by the strictly positive constant in square brackets after (911) times \(\epsilon\). For \(j=0,n>1\), let \(N=n^2\). The gravitational entry at \(L=0\) is \(N(N-1)^2(3N-8A-4)/144\) as in (296) [not included]. At \(A=1\) the Maxwell block is \(N(N-1)I\). Only \(n=2\) requires lifting the metric kernel and the displayed entry has a nonzero first derivative. The mixed entries are \(O(\epsilon)\) and change its Schur complement only by \(O(\epsilon^2)\). Finally the fixed \(n\) problem has only finitely many singular Legendre degrees at \(A=1\). On the complementary high-degree space the inverse at one is bounded in the stated Sobolev norms by ellipticity, or directly by (245) and its triangular principal part. The common-spin system preserves this space and differs by \(O_n(\epsilon)\) there. Its inverse on the complement stays bounded. This proves the claimed bound on the whole space. By (913) the product of the inverse with the unequal-spin correction is \(O_n(\sqrt\epsilon)\); the inverse series gives injectivity for large real \(|w|\). The threshold for this last statement can depend on \(n\).

### Closing the physical comparison

It remains to check that the canonical direction need not be assumed irrational on a whole curve. Formula (905) is projectively analytic on each nonhomogeneous part. On either long tail \(R\to-1\), since \(w(s_{1,2}+\tau)\) tends, up to ordering, to \(\pm2\sqrt{1-p}\), and \((s_3-s_1)/(s_3-s_2)\to1\). It cannot be identically minus one. That equality would give
\[
           s_3(s_1+s_2+2\tau)=2s_1s_2+\tau(s_1+s_2).
\]
The right side tends to zero, whereas Vieta gives the left side as \(h-s_1s_2-(w/M)(U+s_1+s_2)\), tending to \(h>0\). At the simple crossing on the polar slice one may again follow analytic labels; taking the reciprocal ratio on reordering preserves constancy or nonconstancy. Thus the rational directions and infinity have only countably many preimages. Elsewhere (475) gives the full torus on the horizon collar.

For each order the normalized elliptic determinant is locally analytic in the parameter in the Fredholm sense proved in §170. Invertibility at one end of each interval implies its exceptional points there are discrete. The analytic polar crossing just treated cannot invalidate this argument. Adjoin the countable rational-direction set, the possible homogeneous point and the singular sets at all positive integer orders. Outside this union the toric angular comparison, smooth collar uniqueness and causal global identification at the end of §170 apply. Since (912) is affine in the measured Laplacian, this proves Theorem 171. The statement does not assert a locally finite exceptional set after all orders are included. [General torus-invariant perturbations](#46-global-stu-uniqueness-at-generic-charges-for-every-fixed-spin-pair) · [Smooth and global steps](#22-smooth-continuation-from-spherical-horizon-jets) · [Global model identification](#27-global-identification-without-a-compact-spatial-quotient)

Twelve independent measurements from the published angular metric and fields, on both signs of \(w\) and including poles, agreed with (912) to \(2.66\times10^{-62}\) in absolute value. A separate Legendre projection of the differentiated curvature and Maxwell rows through degree seven tested (913). At orders one, two and four the operator norms of the common-spin inverse times the unequal-spin correction for \(w=320\) were respectively \(0.07002742,0.04264245,0.05085941\), smaller in each case than half their values at 80. The proof of the inverse estimate covers the omitted degrees by ellipticity. [Algebra and independent controls](verify/solution/check_one_point_laplacian.py) · [Primitive-angle fields](https://arxiv.org/abs/2311.06124) · [December novelty search] [not included: `../sources/search_point_horizon_dec25.xml`]

*[Omitted from this document: SD lines 12608–12616 (the start of SD §172).]*

*[SD lines 12617–12681: three subsections of §172 ("A cubic measured by four electric quantiles", "The inverse and its two branches", "Each retained root gives a regular global-AdS model"), with the cut data (915)–(918) and the regularity check (920)–(921) that §182, §193 and §198 cite for the model exteriors (added to resolve those references; the statement of Theorem 172 is not included)]*

### A cubic measured by four electric quantiles

The nonconstant positive-electric cut has the orbit cubic (898). For varying STU moduli this follows from the two intrinsic fields of Kayani and the integration (1)–(9). Nonminimal constant moduli give constant electric strength. In the minimal intrinsic theory the two vectors in §84, from the compact horizon-spinor classification, give the same local formulas with all scalars one. Simple zeros bound the orbit interval, and its two different collapsing circles give the spherical cover. Changing the finite period lattice changes the total volume by its degree. This reduction concerns fields on the cut. [Intrinsic proof](#1-integrating-the-intrinsic-horizon-equations) · [Minimal and constant-moduli alternatives](#84-a-rotation-from-the-electric-horizon-field-or-the-topology-alone) · [Intrinsic vector-multiplet theorem](https://arxiv.org/abs/2608.22509) · [Toric horizon metric](https://arxiv.org/abs/0708.3695)

Normalize \(\sigma=1\) and set \(s=0\) at the electric maximum. Write \(u_i=1/X^i\) there, \(h=\sum_i1/u_i,\ U=\sum_i u_i,\ c=d^2/(4g^2)\). The positive numbers \(u_i\) have product one. The other two ordered roots are denoted by \(L,S\), with \(0<L<S\). Put \(M=m/(4g^2)\) and \(w=2M\tau\) in the notation of (898). The formulas on \(0\le s\le L\) read
\[
 \begin{split}
 H(s)&=\prod_i(s+u_i)=1+hs+Us^2+s^3,\qquad
 P(s)=s(s-L)(s-S)=H(s)-M(s+w/(2M))^2-c/M,\\
 \Delta(s)&=dH(s)^{-2/3},\qquad X^i(s)=H(s)^{1/3}/(s+u_i),\qquad
 |ds|_\gamma^2=4g^2 P(s)/H(s)^{1/3}.
 \end{split}                                                               \tag{915}
\]
The determinant in the coordinates of (7) is one, and the period lattice is fixed, so normalized volume pushes forward to \(ds/L\), also on a finite quotient. Since \(H'>0\), the fraction \(t\) of the cut with electric strength at least \(\Delta(s)\) equals \(s/L\). Thus the decreasing quantile \(D(t)\) satisfies
\[
         (d/D(t))^{3/2}=1+hLt+UL^2t^2+L^3t^3.                               \tag{916}
\]
In particular the four values at \(0,1/3,2/3,1\) recover the entire cubic by interpolation, including \(d=D(0)\). Its positive leading coefficient gives \(L\), and the other coefficients give \(h,U\). The \(u_i\) are the roots of \(z^3-Uz^2+hz-1\), including multiplicities. Labeled scalars at the maximum resolve the permutation. When those scalars are given, the minimum \(D(1)\) alone in addition to \(d\) determines \(L\) by strict monotonicity of \(H(L)\). In minimal theory \(L=\sqrt{d/D(1)}-1\).

### The inverse and its two branches

Comparison of the three coefficients of the monic orbit cubic gives
\[
 M=U+L+S,\qquad w=h-LS,\qquad c=M-w^2/4 .
\]
Set \(\delta=c+h^2/4-U\). The last identity becomes
\[
 \delta=L+S+\tfrac12 hLS-\tfrac14L^2S^2,\qquad
 S_\pm=\frac{2+hL\ \pm 2\sqrt{H(L)-cL^2}}{L^2}.                            \tag{917}
\]
Take the real, distinct *values* in this formula which satisfy \(S>L\), so that a zero discriminant supplies a single candidate. For an actual cut there is at least one. Conversely these conditions, together with the positive \(u_i,d,L\), give two simple endpoint roots, positive scalar factors and \(P>0\) in the interval. The unified squared spin parameters, centered charges, positive electric parameter and cover area are
\[
 a=S/M,\qquad b=(S-L)/M,\qquad k_i=3(u_i-U/3)/M,\qquad
 \kappa=3d/(gM^2),\qquad
 |\mathcal H|_{\rm cov}=\frac{\pi^2 d}{g^4 S(S-L)} .                         \tag{918}
\]
Here \(0<b<a<1\) and \(1-2a+b+k_i=3u_i/M>0\). The primitive-angle change is \(\eta=1-2s/L\). The area follows either by integrating (7) with the periods (474), or from the determinant \(\sqrt{\det\gamma}=\kappa/(24g^3ab)\) in \((\eta,\phi^1,\phi^2)\), where both angles have period \(2\pi\). For the latter computation use \(4\hat H-3\Delta_3^2-27(a-b)^2(1-\eta^2)\Delta_1=3\kappa^2\) in the published horizon metric. The area strictly decreases for \(S>L\). [Unified spherical metric and parameter change, §2.3 and Appendix B](https://arxiv.org/abs/2311.06124)

There is a quotient-independent way to measure the missing parameter. Regard the observable percentile \(t=\Pr(\Delta\ge\Delta(x))\) as a smooth function on the cut, including the axes by (915). Use angle brackets for normalized volume integration. Equation (915) gives the exact inverse
\[
  \mathcal D=\frac1{4g^2}\left\langle (d/\Delta)^{1/2}|\nabla_\gamma t|^2\right\rangle
       =\int_0^1 t(1-t)(S-Lt)\,dt=\frac S6-\frac L{12}.                      \tag{919}
\]
This integral and four electric quantiles determine all the continuous horizon data. If the full joint distribution is measured, (915) gives its complete dependence on \(u_i,d,L\), with no dependence on \(S\).

At fixed \(d,u_i\), the normalized maximum has \(q=0\) and Laplacian \(-8g^2dhLS/3\). Each product \(v=LS\) gives exactly one possible sorted pair \(L,S\), since by (917) its sum is \(\delta-hv/2+v^2/4\). Consequently the countable exceptional Laplacians of Theorem 171 give at most countably many exceptional minima. At the other minima that theorem fixes the exterior for every candidate. If \(\delta\le0\), the constant term \(L-\delta\) in the concave quadratic equation for \(S\) in (917) is positive, so it has only one positive root. If \(\delta>0\), then as \(L\downarrow0\), \(S_-\to\delta\) and \(S_+\sim4/L^2\) by rationalizing the numerator. Both exceed \(L\) for all sufficiently small \(L\). The ratio of their areas is asymptotic to \(16/(\delta^2 L^4)\). In particular even outside the countable exception the two measured extrema, or the entire joint distribution, can give two different black holes. Homogeneous cuts have an atomic distribution and require their separate comparison. [Fixed-first-derivative theorem](#171-a-single-electric-laplacian-determines-the-exterior-on-every-fixed-first-derivative-slice)

### Each retained root gives a regular global-AdS model

The positive radial scale in the published CCLP/KLR metric supplies a candidate for each root. Here is a direct regularity check throughout its open exterior. Work in units \(g=1\) and put \(r=4\rho\), a dimensionless *squared* radial coordinate in the published Calabi metric. Write \(B=\Delta_1=(a+b+(a-b)\eta)/2,\ D=\Delta_2=1-(a+b)/2-3(a-b)\eta/2,\ G=(1-\eta^2)B\), \(T=\Delta_3=1-2D+ab-a^2-b^2-c_1\), \(c_1=-\sum k_i^2/6\), and \(H_r=\prod_i(3r+D+k_i)\). All its factors are positive for \(r\ge0\), since \(D+k_i\ge1-2a+b+k_i>0\). The lapse is \(f=3r/H_r^{1/3}\). The base angular metric is \(r[(1+r)\sigma^2+\tau_{\rm ang}^2/G]/4\). The components of \(\omega\) in these one-forms are \(r/2+(1-B)/2-T/(12r)\) and \(-(a-b)(1/B-1/r)/4\). Compute the squared norm of \(dt\) in \(-f^2(dt+\omega)^2+f^{-1}h_B\) to obtain
\[
 \begin{split}
 4B(1+r)H_r(1-f^3|\omega|_{h_B}^2)
 ={}&3B\kappa^2+4B\left[\prod_i(1+a+b+k_i)-27ab\right]r\\
    &+108ab(1-B)r^2+108ab r^3 .
 \end{split}                                                                \tag{920}
\]
All coefficients are strictly positive. For the linear one the bracket is \(27[H(S)-M S(S-L)]/M^3=27[1+S(h+UL+L^2)]/M^3\). This proves that \(dt\) is timelike at every exterior point, including the axes. The primitive angles remove the polar degeneracies and \(\kappa>0\) gives the regular future ingoing horizon in the KLR extension. Its coordinate construction uses cancellation of the double and simple radial poles, detailed in (114)–(115) [not included] in the same unified variables. No extrapolation of a sampled causality test is needed. [Published Calabi base, time one-form and gauge fields](https://arxiv.org/abs/2311.06124) · [Original future extension](https://arxiv.org/abs/hep-th/0601156) · [Unified ingoing cancellations] [not included: `#23-dense-exceptional-parameters-with-exact-deformations`]

For clarity the boundary also follows directly from these coordinates. Set \(C_1=(1-\eta)/(2a),\ C_2=(1+\eta)/(2b),\ W=C_1+C_2=B/(ab)\). The tangential limit of \(r^{-1}\mathbf g\) is
\[
             -Wdt^2+C_1(d\phi^1-dt)^2+C_2(d\phi^2-dt)^2+d\eta^2/(4G).
                                                                            \tag{921}
\]
Dividing by \(W\) and putting \(\sin^2\theta=C_1/W\) gives the round Einstein cylinder in the shifted angles, because \(d\theta^2=d\eta^2/(4GW)\). The scalar fields tend to one. The leading local gauge potential from the same published formulas is \(dt+(2-a-b-k_i)d\psi/6\), with \(\sigma=d\psi+\eta\,d\varphi\), so the tangential boundary field strengths vanish. The conformally rescaled metric, scalars and field strengths are smooth in the conformal radius \(1/\sqrt r\). Near the horizon \(g^{rr}=O(r^2)\), \(-g^{tt}\ge c_0/r^2\) uniformly for a positive \(c_0\), and \(g^{tr}=0\). On causal curves the two-dimensional dual cone gives \(|dr/dt|\le\sqrt{g^{rr}/(-g^{tt})}\le C r^2\). Thus on any bounded interval of \(t\) a curve starting in the exterior stays away from the horizon. With the timelike boundary included it stays in a compact spatial band. The smooth temporal function there bounds the speed in any fixed background metric for \(dt/d\lambda=1\), so a causal curve with a finite end time extends. The time slices are Cauchy. This verifies the conformal-domain hypotheses for the examples.

*[Omitted from this document: SD lines 12682–13318 (the rest of SD §172; SD §§173–181).]*

*[SD lines 13319–13424: §182 (Claim B)]*

## 182. Sharp area at fixed maximum curvature and identification of the exterior

**Theorem 182.** Consider a smooth compact connected supersymmetric future horizon in minimal or physical STU gauged supergravity with gauge coupling \(g>0\). Let \(r=g^{-2}\max R_\gamma\) for the scalar curvature of its Riemannian cut. Let \(V\) be the volume (three-dimensional horizon area) of the cut's universal Riemannian cover. For a three-sphere cut this is the ordinary horizon area. A finite \(V\) requires \(r>-3/2\). Write \(\varepsilon=r+3/2\). Then
\[
 \boxed{\quad g^3 V\ \ge\ F(r):=
       \frac{36\pi^2\sqrt{3+2\varepsilon/3}}{\varepsilon^2}\quad}
 \qquad
 \begin{cases}
    -3/2<r\le0 &\text{in physical STU},\\
    -3/2<r\le138 &\text{in minimal theory}.
 \end{cases}                                                               \tag{971}
\]
At every indicated maximum the unique minimizing intrinsic data are the homogeneous, equal-field Gutowski–Reall horizon of \(g^2 R_0^2=6/\varepsilon\) on the cover. The bound is attained by the regular global-AdS black hole. Above the respective upper endpoint, at **every fixed maximum**, regular unquotiented KLR or CCLP black holes have areas tending to zero. Thus the thresholds in (971) are inclusive and sharp. The proof below also gives the exact answer in STU at every fixed triple of matter scalars at the curvature maximum.

With the connected globally hyperbolic conformal domain, smooth standard global-AdS end, and vacuum matter limits in §26, either of the following pairs of **one-sided gravitational measurements** determines the entire exterior:
\[
\begin{array}{lll}
 \max R_\gamma\le0, & g^3V\le32\pi^2,
   &\text{minimal or STU},\\
 \max R_\gamma\le138g^2, & g^3V\le64\sqrt6\,\pi^2/8649,
   &\text{minimal}.
\end{array}                                                                \tag{972}
\]
The result is Gutowski–Reall with \(gR_0=2\) or \(gR_0=2/\sqrt{93}\), respectively. The two rotations, strict exterior timelikeness, separability, and the unquotiented three-sphere horizon follow. For all but countably many \(r\) in (971), attaining (971) similarly identifies the entire exterior. These exterior assertions use the smooth angular and continuation theorems of §§22,27,41,163 [§41 not included; only part of §163 included]. The sharp intrinsic inequality, equality data, and competitors above threshold have a finite-dimensional proof. A finite quotient divides the physical area by its degree, which is why the theorem specifies the cover if the cut topology is unknown.

### Nonpositive curvature maximum in either theory

A compact cut with infinite fundamental group has infinite cover volume, since a positive-volume evenly covered patch has infinitely many disjoint lifts. Finite cover volume reduces, by §§1,84,87 [§87 not included], to the inhomogeneous interval metric or the homogeneous spherical geometry. At an inhomogeneous maximum use the lower-axis variables of (969) [not included]: \(h=\sum X^i,\ Y=h^2-4\sum1/X^i,\ T=L+S,\ p=LS,\ 0<L<S,\ e=d^2/g^2\). The dimensionless squared electric strength \(e\) is positive. The exact area with the primitive angular periods on the cover is
\[
     g^3 V=\frac{\pi^2\sqrt e}{S(S-L)} .                                    \tag{973}
\]
For example the published coordinates give the constant density \(\kappa/(24g^3ab)\) on the primitive sphere, where \(a=S/M,\ b=(S-L)/M,\ \kappa=3\sqrt e/M^2\). Integrating the latitude from \(-1\) to one and the two angles through \(2\pi\) gives (973). [Primitive horizon metric, §2.3](https://arxiv.org/abs/2311.06124) · [Root identification and direct regularity check](#each-retained-root-gives-a-regular-global-ads-model)

Put \(q=4T\) in the inhomogeneous case, and \(q=D/g^2\) in the homogeneous case of §181 [not included]. On the former, (969) [not included] gives
\[
 e=4q-2r+\tfrac{20}{3}hp,\qquad
 q< q_*:=\tfrac23\varepsilon,\qquad
 g^3 V=\frac{16\pi^2\sqrt e}{q^2}\,\frac{(1+L/S)^2}{1-L/S}.                 \tag{974}
\]
The middle inequality uses \(Y\ge-3\) and \(\varepsilon=(Y+3)/2+6T+7hp/3+p^2/2\). On a homogeneous spherical cut \(q=e+Y>0,\ r=2q-e/2\), so \(e=4q-2r\), \(Y=2r-3q\) and \(q\le q_*\). Its area is \(16\pi^2\sqrt e/(g^3 q^2)\) by (939) [not included]. The cut can attain \(q=q_*\) exactly when \(Y=-3\), hence all three scalars equal one. In both cases \(r>-3/2\). In fact for this part one could simply use the curvature of the electric maximum in place of \(g^2r\): it is at most \(\max R_\gamma\), and the bound derived below decreases with \(r\).

For \(r\le0\) the function \(\sqrt{4q-2r}/q^2\) decreases strictly for \(q>0\), since the derivative of its square is \(4(2r-3q)/q^5<0\). Equations (973)–(974) give (971) on substituting \(q_*\), with strict inequality at every inhomogeneous cut. The original GR black hole has
\[
 R_\gamma=6/R_0^2-3g^2/2,\qquad
 V=2\pi^2R_0^3\sqrt{1+3g^2 R_0^2/4}.
                                                                            \tag{975}
\]
These follow directly from its Berger cut metric, and give equality for every \(r>-3/2\). The known solution proves attainment in (971). [Original GR metric and area, §4](https://arxiv.org/abs/hep-th/0401042) · [Independent Ricci and volume calculation] [not included: `check_curvature_area_bound.py`]

For \(r>0\) in STU take constant scalars \((w^{-1/3},w^{-1/3},w^{2/3})\), so \(Y=w^{1/3}(w-4)\). This function increases from zero to infinity for \(w>4\). Approach \(Y=r/2\) from below, holding \(r\) fixed by \(e=2(r-2Y)/3>0\). Then \(q=e+Y\to r/2>0\) and the homogeneous area tends to zero. Each member is a regular round-end equal-spin KLR black hole by (939) [not included]. One may take three distinct scalars by multiplying the first two entries by reciprocal factors \(\exp(\pm\tau)\) for small fixed \(\tau\ne0\); the crossing of \(Y=r/2\) persists with positive derivative by the implicit function theorem. This proves sharpness of the STU endpoint.

There is quantitative rigidity of a near-minimizer in the nonpositive range. If \(g^3V\le(1+\delta)F(r)\), then
\[
 \frac{L}{S}\le\frac{\delta}{3}\quad\hbox{in the inhomogeneous case},\qquad
 Y+3\le2\varepsilon\big[1-(1+\delta)^{-2/3}\big]
                                                                            \tag{976}
\]
at the maximum, including the homogeneous case for the second bound. Indeed the area ratio is at least \((q_*/q)^{3/2}\) times the last factor in (974), interpreted as one in the homogeneous case. This follows from \((4q-2r)/(4q_*-2r)\ge q/q_*\) when \(r\le0\). The extra factor is at least \(1+3L/S\). Finally \(Y+3\le3(q_*-q)\) by (969) [not included], with equality for homogeneous data.

### Exact minimization at fixed matter scalars and the minimal endpoint

Fix a scalar triple of product one at the maximum, so \(h,Y\) are prescribed. Suppose \(r\) occurs for a finite-cover horizon and set \(T_0=(r-Y/2)/6>0\), \(\alpha=7h/18,\ \beta=1/12\). Let \(x>0\) solve \(T_0=2x+\alpha x^2+\beta x^4\) and define
\[
 e_0=4T_0-Y,\qquad e_1=-Y+8x+2hx^2-x^4 .
                                                                            \tag{977}
\]
If \(e_0>0\) and \(e_1\ge0\), the sharp minimum is \(g^3V=\pi^2\sqrt{e_0}/T_0^2\), attained only by the homogeneous spherical horizon with those scalars. In every other realizable case the infimum is zero. This computes the full fixed-scalar area threshold in STU, including maxima for which these matter scalars have no homogeneous reference.

For the proof use \(p=LS\) as parameter. At fixed \(r\) equations (969) [not included] become
\[
 T=T_0-\alpha p-\beta p^2,\qquad
 E(p):=e=e_0+4hp/9-4p^2/3,\qquad
 D_p=T^2-4p,\qquad S=(T+\sqrt{D_p})/2 .
                                                                            \tag{978}
\]
The range without the electric inequality is exactly \(0<p<x^2\), since \(T-2\sqrt p\) decreases strictly from \(T_0\) to zero at \(x^2\). On it impose \(E(p)>0\). Every retained point gives a regular KLR exterior by (915), (918)–(921), and every inhomogeneous candidate supplies one such point. As \(p\downarrow0\), \(S\to T_0\); as \(p\uparrow x^2\), \(D_p\to0\) and \(E(p)\to e_1\). The separate homogeneous cut exists precisely when \(e_0>0\), since its parameters are \(q=4T_0\) and \(e=e_0\). This cut is realized by the original equal-spin solution.

Assume \(e_0>0, e_1\ge0\). The following function is strictly concave on the closed parameter interval, using its continuous extension at zero:
\[
 \frac{T_0^2 E(p)-e_0D_p}{p}
 =T_0^2(4h/9-4p/3)
    +e_0\big[2T_0(\alpha+\beta p)+4-p(\alpha+\beta p)^2\big].
                                                                            \tag{979}
\]
Its second derivative is \(-e_0(4\alpha\beta+6\beta^2p)<0\). Its value at zero is positive and at \(x^2\) is \(T_0^2 e_1/x^2\ge0\), so its interior values are positive. Now (973) gives
\[
  \frac{g^3V}{\pi^2}=\frac{\sqrt{E(p)}}{S\sqrt{D_p}}
        >\frac{\sqrt{e_0}}{T_0 S}>\frac{\sqrt{e_0}}{T_0^2}.
\]
If \(e_0>0\) but \(e_1<0\), the first positive zero of \(E\) is interior, with \(S\sqrt{D_p}>0\); approach it from the positive side to obtain arbitrarily small areas. If \(e_0\le0\) and there is any regular point, approach the left endpoint of its \(E>0\) component. The same denominator is positive there, including at zero where it equals \(T_0^2\). This proves (977) without an endpoint compactness assumption about a family of exteriors.

In minimal theory \(h=3,\ Y=-3\), hence \(e_0>0\) and \(e_1=(3-x)(x+1)^3\). Its unique positive zero is \(x=3\). This corresponds to \(T_0=93/4\) and \(r=138\). Equations (977)–(979) give exactly the minimal range in (971), including the endpoint. At this limiting maximum both \(E\) and \(D_p\) vanish as \(p\to9\); (979) handles this simultaneous degeneration. In fact \(E=(4/3)(9-p)(p+8)\) there, \(D'_p(9)=-36\), and \(g^3V/\pi^2\to\sqrt{51}/27>0\). Above 138 the zero producing small area is strictly before the two roots merge. The fixed-curvature model construction provides actual black holes on each side. The original KLR area formula checks the resulting volumes independently even at a displacement of \(10^{-24}\) from a limiting value. [KLR area in the original parameters](https://arxiv.org/abs/hep-th/0601156) · [Endpoint, stability and original-metric checks] [not included: `check_curvature_area_bound.py`]

### From a minimizing cut to the complete black hole

The function \(F\) decreases strictly for all \(\varepsilon>0\). The two pairs of upper bounds in (972) therefore each force equality at the indicated endpoint of (971), hence the homogeneous intrinsically minimal horizon. To exhibit the angular exclusion in these two cases, the size \(C=A^{-1}=1+18/\varepsilon\) in (212) [not included] is respectively \(13\) and \(35/31\). For \(C=c/e'\) in lowest terms the positive divisor pairs in (214) [not included] have product \(3(c+3e')(c-e')\). The possible integral shifts \(D\) after testing integrality of \(Y,D\) in (214) [not included] are
\[
\begin{array}{c|r|l}
 C & \text{divisor product}& D\\ \hline
 13&576&-20,-7,-5,0,2,15\\
 35/31&1536&-33,0,29,62 .
\end{array}                                                               \tag{980}
\]
None gives a positive integer square \(n^2\) by (215) [not included]. The omitted zero prefactor at \(d=-C\) gives only the angular monopole. The STU traceless condition at 13 would require \(\sqrt{65}\) rational. An independent calculation factors the original angular quartic in the eigenvalue at each order up to the proven bound \(n\le c+1\), and finds no positive integral roots in either example. Thus the only remaining smooth radial freedom is the scale of the GR model. Section 22 promotes matching jets to equality on an exterior collar, and §27 promotes the model patch to the standard positive-scale exterior with the global angular periods. For generic \(r\) on the equality locus the same conclusion follows from §163 [only part of §163 included], since \(A=\varepsilon/(18+\varepsilon)\) varies strictly and the scalar-ratio field is rational. [Angular polynomial and finite divisor test] [not included: `#41-finite-horizon-data-at-every-homogeneous-minimal-size`] · [Smooth collar comparison](#22-smooth-continuation-from-spherical-horizon-jets) · [Causal continuation to the round end](#27-global-identification-without-a-compact-spatial-quotient)

A targeted December 1–25 arXiv search returned three records. Two concern generalized-entropy Kerr metrics and complex entropy functionals. The five-dimensional paper integrates geodesics in the existing three-charge rotating solution. The earlier December CKY theorem assumes a timelike toric exterior and an independent hidden symmetry. None of these search results gives the fixed-curvature area minimum or the unrestricted classification. [ArXiv query and three abstracts] [not included: `../sources/search_area_curvature_bounds_dec25.xml`] · [Three-charge geodesics paper](https://arxiv.org/abs/2612.30563) · [Toric CKY theorem](https://arxiv.org/abs/2612.21238)

*[Omitted from this document: SD lines 13425–13622 (SD §§183–185).]*


## II.4 Sections of `solution.md`


*[Omitted from this document: SOL lines 52–480 (SOL §§186–191).]*

*[SOL lines 481–580: §192 (Claim B)]*

## 192. Exterior uniqueness at every prescribed horizon rotation slope

**Theorem 192.** Consider minimal gauged supergravity or physical STU at fixed coupling. Assume a smooth compact connected supersymmetric future horizon and the smooth source-free round global-AdS end and connected globally hyperbolic conformal domain of §26. Suppose the intrinsic electric strength is nonconstant. It is positive and the horizon is locally spherical by §§1,84. At its electric maximum fix the unordered three positive scalar values with product one, all one in the minimal theory. On the spherical cover also fix the direction of the canonical angular field of the horizon in its two primitive angular coordinates. This is horizon data. An observer can recover it from the lifted horizon solution. It prescribes no angular action on the exterior.

In the primitive convention below the direction is \([R:1]\), with \(R>1\), \(R<-1\), or \(R=\infty\). **For every such direction and every such scalar triple**, at most countably many values of the remaining shape parameter \(t\) can admit an exterior different from the regular CCLP or KLR black hole. At every other admissible \(t\) the known black hole is the entire exterior, with an actual three-sphere horizon, two compatible rotations, strict timelikeness of the supersymmetric generator, and separable base and gauge fields. This includes each rational slope, where taking the closure of the canonical angular flow supplies only one circle. On the prescribed slice, the horizon parameter must be constant on every connected family consisting entirely of nonmodel exteriors, provided it varies continuously on that family.

For each **negative rational** slope and every fixed triple, there is also a dense countable subset of the admissible \(t\) at which a smooth supersymmetric outer collar with only one compatible rotation actually exists. At each such parameter the collar can agree with the model through any prescribed finite transverse order. The explicit deformations continue to exteriors with a nonzero boundary Maxwell source. Whether a symmetry-breaking collar can instead have a standard global-AdS completion at any exceptional parameter remains open.

### The entire prescribed slice has a common-spin limit

Work in coupling units and move the lower affine root to zero. Write \(U_i=1/X^i>0,\ h=\sum_i X^i,\ u=\sum_i U_i\) there. The other roots are \(0<L<S\). The shape parameter is \(t=L/S\), between zero and one. It is invariant under the normalization of the affine coordinate. The regular spherical near-horizon data and the two dimensionless spins and charge offsets of the reference are
\[
 M=u+L+S,\quad e=4M-(h-LS)^2,\quad
 a=S/M,\quad b=(S-L)/M,\quad k_i=(3U_i-u)/M .                              \tag{1041}
\]
The smooth compact branch has \(e>0\), and each such point is realized by the standard-end black hole by (918)–(921). The primitives and their signs here are those of the two complex coordinates in (34) [not included], with the first circle collapsing at the lower root. The canonical direction comes from \(k_{\rm ang}^\flat=\Gamma h_{\rm NH}+d\Gamma\) in the \(\mathrm{AdS}_2\) fibration. In these angles (475) gives
\[
      R=\frac{S(h+2uL+2L^2+LS)}{(S-L)(h-LS)} .                              \tag{1042}
\]
When \(h>LS\), the numerator exceeds the positive denominator. When \(h<LS\), it exceeds its absolute value as well, since their difference in that case is \((2S-L)h+2uLS+3L^2 S>0\). The remaining case is the projective direction at infinity. In particular \(R=\pm1\) does not occur for distinct affine roots in this marking.

For finite \(R\), solving (1042) amounts to finding the positive root of
\[
 [1+2t+R(1-t)]L^2+2ut L-ht[R(1-t)-1]=0,\qquad S=L/t .                     \tag{1043}
\]
For \(R>1\) the coefficient of \(L^2\) is positive and the constant must be negative, which gives \(0<t<1-1/R\). For \(R=-r<-1\) the constant is positive and the leading coefficient must be negative, which gives \(0<t<(r-1)/(r+2)\). In either interval exactly one positive simple root exists and depends real analytically on \(t\). At \(R=\infty\), use \(L=\sqrt{ht}\) and the interval \(0<t<1\). Keep the physical points \(e>0\). Even across a possible gap in this inequality the two spins in (1041) remain positive, with the angular coefficients below regular. The analytic operator comparison can run on the full displayed interval.

At \(t\downarrow0\), \(LS=L^2/t\) tends to \(h(R-1)/(R+1)>0\), or to \(h\) at infinity. This follows by setting \(L=\sqrt t\,v\) in (1043) and taking its nonzero simple limiting root. Thus \(M\to\infty,\ L=O(1/M)\) and an actual physical tail has \(e>0\). Put \(\epsilon=u/M,\ A=1-\epsilon,\ t_i=U_i/u\). Then
\[
 a=A-L/M,\qquad b=A-2L/M,\qquad
 k_i=3\epsilon(t_i-1/3),\qquad t_i>0,\quad \sum t_i=1 .                     \tag{1044}
\]
The unequal-spin correction to the common-spin coefficients is \(O(\epsilon^2)\). The weighted angular calculation that follows is important at rational \(R\), where nonconstant Fourier characters can be invariant under the recovered circle.

### Transverse equations with a nonzero angular weight

We state the comparison used from the supporting derivations. In stationary Gaussian-null coordinates the first difference at an integer dilation order \(n\ge1\) satisfies the coupled linearized equations at the exact near-horizon solution. Lower orders have already been matched to a signed radial scale of the model. The angular field in (1042) preserves the Taylor coefficients in one choice of cut by §82. One way to see the frequency restriction is the radial variation identity (469)–(471). On a nonzero frequency \(i\lambda\) for this field, the imaginary part of the constrained linearized Einstein–Maxwell–scalar equations is \(-(n+1/2)\lambda\) times the positive free kinetic norm (468). The trace obstruction at order one is removed by solving (472) for a single change of cut. Hence a surviving character is invariant under this field, and its exponent in the untwisted timelike cone is real, namely \(n\). This use of the field equations concerns the unknown solution, including its matter. [Derivation of the frequency identity and cut choice](#82-a-global-rotation-at-every-regular-spherical-horizon)

Let \((d_1,d_2)\in\mathbb Z^2\) be a primitive-angle Fourier character, with any integer multiples allowed. Write \(q=(ad_1+bd_2)/2\), \(m=(d_1+d_2)/2\). We will bound the angular system at the **real exponent** for each character separately. This is sufficient even if a character fails the rotation-invariance condition on part of a parameter curve. Away from \(n,n+1\in\{q,-q\}\), the Cartan integrations of §§18,61–62 [§§61–62 not included] remove the complex-structure variation and give scalar potentials of weights \(n+1,n\) for the Kähler form and the two centered magnetic fields. Concretely the two complex Euler derivatives act by multiples of \(n\pm q\) on the complex-structure and magnetic variations and of \(n+1\pm q\) on the Kähler variation. Cartan contraction and \(\bar\partial\)-closedness first give its coordinate gauge. Applying the conjugate contractions to the closed \((1,1)\) forms gives the scalar potentials. The degree-\(n\) necessary square angular system on these potentials is (339)–(342) [not included] evaluated at \(T=n^2\). Its metric and magnetic leading parts have orders eight and four. At \(n=1\) in the trivial character the known radial scale and its matching scalar row are removed by (247)–(248). [Weighted horizon potentials and full angular equations] [not included: `supporting_derivations.md#61-a-two-end-linear-rigidity-theorem-for-every-toric-cclp-and-klr-background`] · [Scale normalization](#46-global-stu-uniqueness-at-generic-charges-for-every-fixed-spin-pair)

For precision about the functional setting, take the fixed character on the fixed primitive three-sphere in \(H^8\oplus H^4\oplus H^4\), with target three copies of \(L^2\); take the indicated codimension-one restriction and projection when required. On this space the horizontal angular operator is the ordinary scalar Laplacian with positive sign on the link, minus the fixed squared Reeb charge \(q^2\). Thus its powers have the usual elliptic orders. In primitive angles the link metric (101) and its inverse extend smoothly over both solid tori for all \(a,b>0\). For example its transverse polar part in \(\vartheta\) has coefficient \(1/\Delta_1\) and its collapsing square has the matching leading coefficient times \(\vartheta^2\). The tensorial Kähler and Maxwell equations on this cone are real analytic in these parameters and \(k_i\), including at \(a=b=1\). Their coefficients may be read off before reduction to the singular angular coordinate \(\eta\). The principal diagonal operators are \(L^4/48,L^2,L^2\), with \(L\) the horizontal operator. The map from the metric input to the magnetic rows has order at most four and is compact on the stated domain. Removing it gives a triangular Fredholm operator with bounded other off-diagonal entries. Equivalently one can replace the horizontal operator by the full elliptic link Laplacian in these highest terms since they differ by a constant at each fixed character. The index is zero, first by the diagonal powers on the compact smooth sphere and then by the triangular and lower-order perturbations. Complexifying the real parameter in a neighbourhood of any point preserves this Fredholm property. These facts justify using operator-norm perturbation and a finite Schur complement. They do not require an analytically extended spacetime.

### Inverting the common-spin limit on every character

Take the common-spin comparison in (1044) with \(a=b=A\) and the same \(k_i\). On the sphere harmonic of spin \(j\) one has \(q=Am\), \(L=A[j(j+1)-m^2]\), \(|m|\le j\). The left and right weights select the allowed \(j\), which can be half integral. At \(A=1\) the two Maxwell entries are \(\prod_{i=0}^1[(j+i)^2-n^2]\) and the gravitational entry is \(\prod_{i=-1}^2[(j+i)^2-n^2]/48\). This follows by substituting in (379)–(381), and in particular no half-integral \(j\) is singular. When \(n=1,j=0\), the removed gravitational input is the radial scale. Only the degrees \(j=n-2,n-1,n,n+1\) need a calculation on the flat kernel, retaining nonnegative allowed degrees.

Multiply the Maxwell rows by \(-1/2\). The first derivative in \(\epsilon=1-A\) from the flat kernel to its cokernel is symmetric in these blocks. For \(j=n-2,n+1\) the gravitational derivatives are, respectively,
\[
 \tfrac12 n(n-1)(2n-3)(m^2+n^2-n),\qquad
 -\tfrac12 n(n+1)(2n+3)(m^2+n^2+n) .                                       \tag{1045}
\]
They are nonzero whenever the corresponding degree occurs. For the two central degrees let \(N=n^2,\ z_i=t_i-1/3\), and let \(T_0\) be the compression of \(\operatorname{diag}(t_i)\) to the traceless species plane. On \(j=n-1\) take the negative of the derivative block and on \(j=n\) take the derivative itself. In the order metric, then two species, their entries are as follows:
\[
\begin{array}{c|cc}
 & j=n-1 & j=n\\ \hline
 \text{metric}&
 [N(n-1)^2(6n+5)+m^2(n-1)(6n^2+n+2)]/18&
 [N(n+1)^2(6n-5)+m^2(n+1)(6n^2-n+2)]/18\\
 \text{mixed column}&(N-m^2)(n-1)z/3&(N-m^2)(n+1)z/3\\
 \text{species}&N[(n-1)I+T_0]+m^2(nI-T_0)&
                   N[(n+1)I-T_0]+m^2(nI+T_0).
\end{array}                                                                  \tag{1046}
\]
A direct way to reproduce (1045)–(1046) uses \(v=L+q^2-N,\ P=q^2-N,\ S_0=1+2A\). Differentiate the quartic (381) divided by 48 for the gravitational row. In the Maxwell diagonal differentiate \(v^2+S_0P/3-q^2\) and the term \(-4P\Pi\operatorname{diag}(k_i/6)\), where \(\Pi\) is projection to the traceless plane. The mixed entry before multiplying by \(k_i/6\) is proportional to \(B=P^2+(1-2L)P-3(L^2-q^2)\). At the two central degrees its values are \(4(N-m^2)(n-1)\) and \(-4(N-m^2)(n+1)\). The quadratic charge correction to the gravitational row vanishes to first order. [Original multipliers on an arbitrary charged harmonic](#66-the-hopf-rotation-at-every-regular-homogeneous-stu-horizon) · [Symbolic differentiation and independent cone recurrence] [not included: `check_prescribed_rotation.py`]

Both central blocks in (1046) are positive definite. At \(m=0\) one has \(0<T_0\le2I/3\) and \(|z|^2<2/3\), since the \(t_i\) are strictly positive and sum to one. The first operator bound follows from \(|v_i|^2\le 2|v|^2/3\) on the traceless plane. After scaling the metric variable by \(1/(n-1)\) or \(1/(n+1)\), and dividing by \(N\), the metric entries at \(m=0\) are \((6n+5)/18\) and \((6n-5)/18\), with mixed entry \(z/3\). In the first case \(n\ge2\) gives a species block at least \(I\); at \(n=1\) keep only the positive \(T_0\). In the second case it is at least \(4I/3\), so its Schur correction is strictly below \(1/18\). At \(|m|>0\) the mixed entries are their neutral values times \(1-m^2/N\in[0,1]\). Reducing just those entries gives a convex combination of the positive definite neutral matrix and its positive block diagonal. Every added diagonal term in (1046) is positive semidefinite. This proves invertibility of the derivative on the entire finite flat kernel for each character.

On the complementary harmonic subspace the flat inverse is bounded in the indicated Sobolev norms. For large \(j\) this follows at once from its scalar degree-eight and degree-four multipliers. The common-spin family preserves each harmonic eigenspace. For fixed \(n,d_1,d_2\), its inverse therefore costs at most \(C/\epsilon\) near the flat endpoint, by the finite-dimensional Schur complement with its invertible first derivative. Equation (1044) makes the unequal-spin correction \(O(\epsilon^2)\) in the same operator norm. Its product with the inverse tends to zero. In particular the true angular system is invertible at some interior point of the analytic parameter interval for every order and character. No uniformity in either index has been used. The proof works just as well with an \(o(\epsilon)\) correction to common-spin data of (1044).

### From the angular test to the outer spacetime

At each order and character, noninvertibility on the parameter interval is discrete. Locally split off the finite kernel and cokernel of the analytic Fredholm family and invert the complement. An accumulation of zeros of the remaining square determinant forces it to vanish identically by analytic continuation along the interval, contradicting the endpoint just proved. Also the exceptional Cartan divisors have discrete zero sets unless they are permanently absent. In fact
\[
               q=m-m\epsilon+O(\epsilon^2).
\]
For \(m\ne0\) this is nonconstant. If \(m=0\) it tends to zero, so cannot be identically \(\pm n\) or \(\pm(n+1)\). After the potentials vanish, the only independent variation of the time curvature is the real part of a holomorphic two-form on the punctured cone. In the global complex coordinates (34) [not included] it extends through the puncture, and its monomials have two strictly positive torus weights, or two strictly negative ones under conjugation. For positive weights their radial weight is \(q=(ad_1+bd_2)/2\) and their stationary dilation order is \(q+1\), as in (116) [not included]. At each fixed order this is again an excluded discrete equality, since \(m\ne0\). A residual exact change of the time one-form is a stationary coordinate change. [Time-curvature reconstruction and holomorphic weights] [not included: `supporting_derivations.md#23-dense-exceptional-parameters-with-exact-deformations`]

There are countably many integer orders and characters. Off their combined exceptional set, compare to the signed-scale model at successive orders. All circle-noninvariant parts vanish by (471). All potentially invariant parts, including the nonzero characters allowed at a rational slope, vanish by the angular inversion and time-curvature argument above. Account for the single radial scale at order one, and remove the remaining first-order coordinate freedom in one true choice of Gaussian-null cut. Higher-order pure gauge coefficients vanish in this fixed chart by (93). The jets agree on the spherical cover. The smooth two-solution comparison of §22 then makes the fields equal on an outer collar. The causal developing and covering argument of §§26–27 propagates this to the entire connected exterior and selects the regular positive scale and primitive identifications. These last steps use the smooth standard end and the stated global causal hypotheses. The connected-family assertion follows because a connected subset of a countable set of real parameters is a point. [Smooth identification from coincident Gaussian-null data](#22-smooth-continuation-from-spherical-horizon-jets) · [Conformal-domain hypotheses](#26-the-supersymmetric-time-flow-at-a-standard-conformal-end) · [Global causal continuation](#27-global-identification-without-a-compact-spatial-quotient)

### A dense obstruction to deducing a second rotation from a smooth collar

Fix \(R=-J/I<-1\) in lowest terms, \(I,J>0\). The holomorphic weight \((I,J)\) has zero canonical drift. Along the curve (1043), \(D=(Ia+Jb)/2=(I+J)(1-\epsilon)/2+O(\epsilon^2)\) is nonconstant real analytic. Consequently the points with \(D\in\mathbb Q\) form a countable dense set on every open physical interval. Any such point admits a positive integer multiple \((I',J')\) for which the corresponding \(D'\) is an integer at least two. The modification (116) [not included] of the stationary time one-form by a small multiple of
\[
               \operatorname{Re}(z_1^{I'}z_2^{J'-1}dz_2/I')
\]
then has exactly zero angular logarithmic phase in the future ingoing chart and radial factor \((4\rho/(1+4\rho))^{D'}\). Its derivative is the real part of a holomorphic two-form, an allowed homogeneous solution of the timelike reconstruction for fixed base and fixed magnetic data. The smoothness and causality calculations (114)–(118) [not included] apply, since they only use zero phase, integral weight and strict parameter regularity. Larger multiples give arbitrarily late first nonmodel dilation order \(D'+1\). A torus rotation preserving the modified time curvature must annihilate the character \((I',J')\). The unequal-spin base has only the two compatible local angular translations, as shown in §§10,23 [not included]. Exactly one compatible rotation survives in these examples. Their boundary Maxwell helicity in STU normalization is \(2\pi^2\varepsilon^2(I'-1)!(J'-1)!/(I'+J')!>0\) at amplitude \(\varepsilon\ne0\), so the standard source-free end fails. [Exact nonlinear fields and boundary source calculation] [not included: `supporting_derivations.md#23-dense-exceptional-parameters-with-exact-deformations`]

For instance take lower reciprocals \((1/2,1,2)\), \(L=1,\ S=7\). One obtains \((a,b)=(14/23,12/23),\ e=135/4,\ R=-13/2\). The weight \((2,13)\) has \(D=4\), first nonmodel order five, and helicity \(\pi^2\varepsilon^2/1365\). Both the countable-exception uniqueness theorem and the dense set of local failures concern this fixed rational direction and this fixed scalar triple.

### A fixed point-data corollary, including ambiguous axes

At any principal orbit fix instead the four reconstructed dimensionless data \(u,h,p,q_0\) in (1027)–(1028) [not included], where \(q_0=m_{\rm mass}\tau/2\) is the shift parameter, not a Fourier weight. Then **at most countably many** admissible electric squares \(e\) at that event can have an exterior different from the identified reference. The same assertion holds at every inhomogeneous axis for fixed \(u,h,b_0\), including \(h=b_0\). To prove it, at a principal event vary \(M=(e+q_0^2)/(4(1-p))\); the orbit polynomial is exactly
\[
              p+(h-q_0)s+(u-M)s^2+s^3 .                                      \tag{1047}
\]
The requirement that it be negative at some positive \(s\) defines an upper ray of \(M\), since it is strictly decreasing in \(M\) at each such \(s\). It is negative at \(-\min U_i\) by (898) and positive at zero. These signs give precisely the regular simple-root interval. As \(M\to\infty\) its two small roots are \(s_{1,2}=\mp\sqrt{p/M}+(h-q_0)/(2M)+O(M^{-3/2})\); its third is \(M-u+O(M^{-1})\). This follows by substitution in (1047), or the simple-root theorem after scaling \(s\) by \(\sqrt M\). The formulas \(a=(s_3-s_1)/M,\ b=(s_3-s_2)/M\) therefore differ from \(1-u/M\) by \(O(M^{-3/2})\). The ratios of centered charge parameters in (1044) are still exact. These errors are \(o(\epsilon)\), so the same all-character inverse and discrete-exception proof applies. For \(m=0\) the Fourier charge tends to zero, and for \(m\ne0\) its linear term is still \(-m\epsilon\).

At an axis choose its other endpoint \(L\) signed, and the third root \(S>\max(0,L)\) as in §191 [not included]. Now \(LS=b_0\ne0\), so \(L=b_0/S\) and \(M=u+L+S\). The physical tail is connected: when \(b_0>0\) require \(S>\sqrt{b_0}\), and when \(b_0<0\) require \(L>-\min U_i\); also require \(e=4M-(h-b_0)^2>0\). In both cases \(M\) is strictly increasing in the allowed \(S\). The two spin corrections in (1044) are \(O(M^{-2})\) at either pole, using the axis relabeling of §191 [not included] at an upper pole. This proves the axial assertion by the same argument, including when the canonical rotation has a fixed polar circle throughout the slice. If the polynomial measurements admit two distinct polar candidates, take the union of their two countable exceptional sets in \(e\). Outside this union both possible completions are the regular KLR black holes, and the full uncontracted Riemann tensor selects the unique complete exterior by (1033)–(1039) [not included].

A December arXiv query combining supersymmetric black holes or gauged supergravity with horizon and uniqueness terms returned two papers. One classifies toric, exterior-timelike black holes with a CKY tensor. The other treats thermodynamic topology in a two-charge STU family. Neither gives the fixed rational-direction exterior result. [December abstracts and exact query] [not included: `../sources/search_prescribed_rotation_dec25.xml`] · [CKY paper](https://arxiv.org/abs/2612.21238) · [Symbolic and independent numerical checks] [not included: `check_prescribed_rotation.py`]
*[SOL lines 583–695: §193 (Claim B)]*

## 193. How many exteriors share a horizon rotation and an electric maximum

**Theorem 193.** Take the inhomogeneous horizon in Theorem 192. Fix its canonical angular direction \([R:1]\) on the spherical cover and the three positive scalar values \(X^i\) at its electric maximum, with \(\prod_iX^i=1\). In minimal supergravity these values are automatically one. The first primitive angle collapses at the electric maximum, with the phase orientations of (1042). Write \(d_+\) and \(d_-\) for the maximum and minimum electric strength, \(e=d_+^2/g^2\), \(h=\sum_iX^i\), and \(u=\sum_i1/X^i\).

* **For every admissible direction, including each rational direction**, at most countably many values of \(e\) can admit an exterior outside the regular CCLP or KLR family under the conformal and causal hypotheses of §26. At every other \(e\), the following count gives the exact number of exteriors. The same count holds for lifted horizon data and regular model black holes at **every** \(e\), independently of the exterior comparison.
* For \(R>1\) there is one reference when \(e>\max(0,4u-h^2)\). For \(R=\infty\) there is one when \(e>4(u+2\sqrt h)\). These are the precise ranges on the nonconstant-electric branch. For \(R<-1\) every \(e>0\) occurs and there are **at most three** references. For every scalar triple there is a critical \(R_\dagger<-1\). For \(R_\dagger\le R<-1\) the count is always one. For each \(R<R_\dagger\) precisely one open interval of electric squares gives three. Its two endpoints give two each, and all other positive electric squares give one. Equations (1050)–(1054) determine the critical direction and both endpoints.
* At every finite \(R\), a single additional local measurement can also replace the absolute electric strength. The cut Laplacian of \(\log(\Delta/g)\) at the maximum, with the prescribed \(X^i\) and direction, identifies a **unique** lifted horizon. At \(R<-1\) the electric contrast \(d_+/d_-\) alone does this as well. Each gives a unique complete exterior away from at most countably many of its values on the prescribed slice. At a prescribed electric square and scalar triple there are likewise at most countably many exceptional *directions*.
* In the minimal theory, \(-94.670<R_\dagger<-94.669\). For example \(R=-128,\ e=27\) gives three distinct regular CCLP exteriors. In STU the lower reciprocal scalars \((1/2,1,2)\), \(R=-512,\ e=119/4\) likewise give three distinct regular KLR exteriors. The counts are sharp among the known black holes at these particular rational measurements. The countable-exception argument does not establish the absence of an additional nonmodel exterior at either particular measurement.

### A quadratic reconstruction from the relative electric Laplacian

Translate the lower root to zero as in (915). Let \(0<L<S\) be the other roots. The increasing scalar polynomial \(H(s)=1+hs+us^2+s^3\) gives \(\Delta(s)=d_+H(s)^{-2/3}\), \(0\le s\le L\). Write
\[
 p=LS,\qquad J=L+S,\qquad \delta=S-L=\sqrt{J^2-4p}.
\]
Equations (1041)–(1042) are equivalently
\[
 e=4(u+J)-(h-p)^2,\qquad
 (2R-1)(h-p)\sqrt{J^2-4p}=(h+3p)J+4up .                                    \tag{1048}
\]
The last equality follows by replacing \(2S\) with \(J+\delta\) and \(2L\) with \(J-\delta\) in the slope numerator. At infinity use \(p=h\). Every \(p>0,\ J>2\sqrt p\) with \(e>0\) yields regular ordered roots \((J\mp\delta)/2\), the horizon and a standard-end black hole by (918)–(921). Those formulas give positive scalars throughout the exterior, the regular future extension and a global time function. [Horizon metric and fields, §2.3](https://arxiv.org/abs/2311.06124) · [Primitive periods and regularity of all reconstructed exteriors](#each-retained-root-gives-a-regular-global-ads-model)

At the maximum the cut Laplacian is particularly simple. The volume density in the affine and angular coordinates is constant and \(\gamma^{ss}=4g^2s(s-L)(s-S)/H^{1/3}\). Evaluate \(\partial_s(\gamma^{ss}\partial_s\log\Delta)\) at zero by continuity from the principal orbits. Thus
\[
 p=-\frac{3}{8g^2h}\,\left.\operatorname{div}_\gamma\nabla_\gamma
                         \log(\Delta/g)\right|_{\max}.                       \tag{1049}
\]
At fixed \(p\), the right side of (1048) divided by \(\sqrt{J^2-4p}\) decreases strictly from infinity to \(h+3p\) as \(J\) increases from \(2\sqrt p\). Its derivative is \(-4p(h+3p+uJ)/(J^2-4p)^{3/2}\). There is precisely one root if \((2R-1)(h-p)>h+3p\), before the final \(e>0\) check. Squaring gives a quadratic in \(J\) with positive leading coefficient and negative constant. This proves the polar inverse, including rational slopes. Once \(J,p\) are known, (1041) supplies both spin parameters and the three charge offsets. Distinct values of \(p\) at the same measurements always distinguish black holes by the intrinsic observable (1049).

For \(R>1\) use \(t=L/S\). In (1042) the slope at fixed \(t\) is
\[
 R=\frac{h+2u\sqrt{pt}+(1+2t)p}{(1-t)(h-p)},\qquad 0<p<h .
\]
It increases strictly in either \(t\) or \(p\). Hence \(p\) decreases along the fixed-\(R\) curve. Its endpoints from (1043) are \(h(R-1)/(R+1)\) at \(t=0\) and \(0\) at \(t=1-1/R\), approached as limits. The sum \(J=\sqrt p(\sqrt t+1/\sqrt t)\) decreases strictly, diverging at the first end and tending to zero at the second. In (1048) both \(4J\) and \(-(h-p)^2\) decrease strictly. This proves the positive-direction count and range. At \(R=\infty\), \(J>2\sqrt h\) is unrestricted and \(e=4(u+J)\).

### Counting the opposite-sign directions

Take \(R<-1\). Define \(B=1-2R>3,\ w=p-h>0\) and \(c=e/4-u\). At fixed \(e\) retain only \(J>2\sqrt{h+w}\). Equation (1048) becomes a single real function equation
\[
 \begin{split}
 J&=c+w^2/4,\qquad D=J^2-4(h+w),\qquad N=(3w+4h)J+4u(h+w),\\
 B&=F(w,c):=\frac{N}{w\sqrt D}.                                               \tag{1050}
 \end{split}
\]
Thus a sextic \(B^2 w^2 D-N^2=0\), together with \(w>0,\ J>2\sqrt{h+w}\), is an exact inverse at every measurement. In particular these inequalities remove any negative-\(J\) roots introduced by squaring. The last allowed interval in \(w\) extends to infinity, where \(F\to3\) from above. At its lower end \(F\to+\infty\) if \(D\to0\) or \(w\to0\). At least one solution exists.

The domain is determined by the strictly convex \(G=J-2\sqrt{h+w}\), with \(G'(0)<0\), \(G''=1/2+1/[2(h+w)^{3/2}]\). Define
\[
 c_0=2\sqrt h,\qquad w_0\sqrt{h+w_0}=2,\qquad
 c_1=2\sqrt{h+w_0}-w_0^2/4>c_0 .                                            \tag{1051}
\]
The unique minimum of \(G\) is at \(w_0>0\). For \(c\le c_0\) the physical domain is a single upper interval. At its lower endpoint \(J=2\sqrt{h+w}\) and \(G'>0\), so \(J-w(h+w)<0\) there. The latter expression is \(c-hw-3w^2/4\), strictly decreasing, and it gives the sign of \(\partial_w[(h+w)/J^2]\) throughout the interval. Consequently both positive factors in
\[
 F=\big[3+4h/w+4u(1+h/w)/J\big]\,[1-4(h+w)/J^2]^{-1/2}
\]
decrease strictly. There is one solution for every \(B>3\), including at \(c=c_0\).

It remains to examine \(c>c_0\), so \(J,N>0\). The sign of \(\partial_w F\) on the physical domain is the sign of \(K=2D(wN_w-N)-wND_w\). It is a polynomial in \(w\) with coefficients, in descending order from degree six to degree zero,
\[
 \begin{split}
 &-h/8,\quad -u,\quad -3[h(c+u)+6]/2,\quad -4(cu+4h),\\
 &-2(3c^2h+4chu-6c+4h^2-8u),\quad 48h(c+u),\quad
                   -8h(c+u)(c^2-4h).                                       \tag{1052}
 \end{split}
\]
The derivative \(K_w\) has exactly one positive zero, which is simple. Its descending coefficient list has precisely one sign change even if its linear coefficient is zero, and its constant is positive and leading coefficient negative. Descartes' rule of signs and the intermediate value theorem apply. Thus \(K\) rises and then falls, with a unique maximum. It is negative at both endpoints \(w=0,+\infty\).

As \(c\) increases through \(c\ge c_0\), this maximum decreases strictly to a negative value and then to minus infinity. Indeed
\[
 K_c=-\tfrac32h w^4-4uw^3-(12hc+8hu-12)w^2
                  +48hw-8h(3c^2+2cu-4h).                                    \tag{1053}
\]
Here \(h,u\ge3\) by positivity and unit product of the scalars. The quadratic coefficient in absolute value is at least \(12h\), so the quadratic and linear terms together are at most \(48h\). The last term is at most \(-64h^2\), and its bound tends to minus infinity as \(c\to\infty\). This gives a uniform negative upper bound for \(K_c\). The unique positive maximizer varies continuously by simplicity of the root of \(K_w\).

At \(c=c_1\) the domain omits exactly \(w_0\). There \(D=D'=0,\ D''>0\), where primes denote \(w\)-derivatives. Hence \(K(w_0,c_1)=0\) and \(K_w(w_0,c_1)=-w_0 N D''<0\). In particular the maximum of \(K\) is still positive. There is therefore exactly one \(c_\dagger>c_1\) and one \(w_\dagger>0\) such that
\[
 K(w_\dagger,c_\dagger)=K_w(w_\dagger,c_\dagger)=0,\qquad
 B_\dagger=F(w_\dagger,c_\dagger),\qquad R_\dagger=(1-B_\dagger)/2 .         \tag{1054}
\]
Here \(D>0\). For \(c\ge c_\dagger\), \(F\) decreases strictly from infinity to three, even at equality where its derivative has a single zero.

For \(c_0<c<c_1\) there are two physical \(w\)-intervals with a gap between them. At the two gap edges \(D'\) is negative and positive respectively. The identity \(K=-wND'\) there makes \(K\) positive at the first edge and negative at the second. Its two positive zeros must therefore be one on the first physical interval and one inside the gap. On the first interval \(F\) has one minimum, denoted \(B_-(c)\), and tends to infinity at both ends. On the final interval it decreases strictly. At \(c=c_1\) the zero inside the gap reaches \(w_0\). The sign of \(K_w(w_0,c_1)\) gives the same count on the two sides of that excluded point. For \(c_1<c<c_\dagger\) all \(w>0\) are allowed. The two roots of \(K\) give a local minimum \(B_-(c)\) and a strictly larger local maximum \(B_+(c)\), in that order. This proves the upper bound of three, including at the boundaries of the physical domain.

Each of the extremal values \(B_\pm(c)\) decreases strictly on its indicated domain. In fact
\[
 \partial_c F=-\frac{4(h+w)(3w+4h+uJ)}{w D^{3/2}}<0 .
\]
The roots of \(K\) used here are simple, so the derivative of each extremal value equals this partial derivative. When \(c\downarrow c_0\), the first physical interval shrinks to zero and \(B_-(c)\to\infty\). When \(c\downarrow c_1\) from above, the larger root of \(K\) tends to \(w_0\), giving \(B_+(c)\to\infty\). As \(c\uparrow c_\dagger\) both reach \(B_\dagger\). The smaller root and its minimum pass smoothly across \(c_1\). Thus each \(B>B_\dagger\) determines one \(c_-(B)\in(c_0,c_\dagger)\) with \(B_-(c_-)=B\) and one \(c_+(B)\in(c_1,c_\dagger)\) with \(B_+(c_+)=B\). Since \(B_+>B_-\) where both exist, \(c_-<c_+\). Exactly the interval \(4(u+c_-)<e<4(u+c_+)\) gives three. If \(3<B\le B_\dagger\), every \(e>0\) gives one. In particular the exact open range of electric squares that admit three references at *some* negative rational direction is \(4(u+c_0)<e<4(u+c_\dagger)\). Each interior electric square admits an open interval of such real directions, which contains rational directions.

### Exact controls, the electric contrast and the exterior statement

For the minimal theory \(h=u=3\), one finds \(w_0=1,\ c_1=15/4\). At \(e=27\) the physical inverse reduces to
\[
 F(w,15/4)=\frac{3(w^3+4w^2+31w+108)}
                      {w|w-1|\sqrt{w^2+2w+33}} .                             \tag{1055}
\]
It diverges at \(0,1^-,1^+\), tends to three at infinity, and at \(w=1/2\) equals \(2991/\sqrt{137}<257\). This gives one root in each of \((0,1/2),(1/2,1),(1,\infty)\) for \(B=257\), hence exactly three for \(R=-128\). Their electric Laplacians (1049) are different. For the unequal STU example in the statement, \(h=u=7/2,\ c=63/16\). At \(0\) one has \(D>0\), at \(1/2\) one has \(D=0,\ D'<0\), and at \(1/4\) direct rational substitution gives \(F^2<1025^2\) with \(D>0\). This gives two left-interval roots and the third root on the upper interval, with three distinct horizon scalar profiles.

The minimal critical electric square \(e_\dagger=4(3+c_\dagger)\) is the unique root greater than 27 of
\[
 e^7-6e^6-723e^5+5076e^4-30024e^3+18684e^2+1296e+324=0 .                    \tag{1056}
\]
Indeed \(\operatorname{Res}_w(K,K_w)\) at \(c=e/4-3\) is \(-177147e^5/32\) times the displayed polynomial. Sturm counting and rational interval evaluation of \(K_w\) and \(N^2-B^2w^2D\) give \(27.186336<e_\dagger<27.186337\) and \(-94.670<R_\dagger<-94.669\). The program includes the rational boxes and the polynomial coefficient bounds. It also locates the same critical point independently by differentiating the angular direction and electric strength in the published squared spin coordinates \((a,b)\). The measured direction is obtained by raising the angular part of the physical near-horizon one-form with the full angular metric at a principal orbit. This checks its primitive marking independently of (1048). [Exact certificates, real-root isolation and independent field computations](verify/solution/check_rotation_electric_inverse.py) · [Published primitive-angle fields](https://arxiv.org/abs/2311.06124)

For either theory the electric contrast gives \(L\) from \((d_+/d_-)^{3/2}=H(L)\) by strict monotonicity. At a finite slope (1042) becomes the quadratic
\[
 (R+1)L S^2-\big[(R-1)h-2uL+(R-2)L^2\big]S+RhL=0 .                         \tag{1057}
\]
At \(S=L\) its value is \(L(h+2uL+3L^2)>0\). For \(R<-1\) its values at zero and at plus infinity are negative, so precisely one root exceeds \(L\). Retain it if \(e>0\). At \(R=\infty\) use \(S=h/L\) and check \(S>L\). The two-candidate bound from (1057) for \(R>1\) is sharp. In minimal theory the two regular pairs \(L=1/4,\ S=2\) and \(L=1/4,\ S=41/39\) both give \(R=82/35\) and \(d_+/d_-=25/16\). Their respective electric squares are \(59/4\) and \(236375/24336\).

Finally the countable exceptional set of shapes from Theorem 192 has a countable image under any of the scalar measurements just used. At a value outside this image every candidate extends only to its regular CCLP or KLR exterior. Conversely each candidate gives such an exterior by direct construction. For the fixed-\(e\) assertion, apply §171 at the electric maximum, where \(\nabla_\gamma\Delta=0\). It leaves at most countably many exceptional Laplacians. Each gives one \(p\) by (1049), then one \(J\) by the first equation of (1048), hence one projective direction. These two countability statements use the exterior angular equations and smooth and global continuation. The inverse, the exact multiplicity diagram, and the examples of distinct regular black holes use only the intrinsic data and explicit models. The threefold ambiguity is an ambiguity of the specified measurements within the standard family. [Fixed-electric-square comparison](#171-a-single-electric-laplacian-determines-the-exterior-on-every-fixed-first-derivative-slice) · [Fixed-direction comparison](#192-exterior-uniqueness-at-every-prescribed-horizon-rotation-slope)

A further post-cutoff arXiv search returned seven papers, including the toric, exterior-timelike CKY theorem, a study of geodesics in the three-charge solution, and a separation of perturbations about an explicit rotating black hole. The retrieved abstracts contain neither an unrestricted classification nor a count of exteriors from the rotation direction and electric maximum. [December abstracts] [not included: `../sources/search_rotation_electric_inverse_dec25.xml`] · [Exact query] [not included: `../sources/search_rotation_electric_inverse_dec25.url`] · [December CKY theorem](https://arxiv.org/abs/2612.21238)

*[Omitted from this document: SOL lines 696–946 (SOL §§194–197).]*

*[SOL lines 947–1034: §198 (Claim B)]*

## 198. A sharp horizon area bound forces exterior rotations

**Theorem 198.** Fix \(g>0\) and a smooth compact connected supersymmetric future horizon in minimal gauged supergravity or physical STU. Give its squared peak electric strength \(e=d_+^2/g^2>0\) and the scalar values \(X^i\) at that peak. Write \(h=\sum_iX^i,\ u=\sum_i1/X^i\). In minimal theory \(h=u=3\). Let \(s_h\) be the unique positive solution of \(s_h^3-hs_h-2=0\), and put
\[
                         e_{\rm crit}=4u+8s_h-4/s_h^2.                       \tag{1077}
\]
For \(e>e_{\rm crit}\) there is a sharp finite upper bound \(V_*(e,h,u)\) on the **physical** area \(V=g^3|\mathcal H|/\pi^2\), given by (1080). Equality forces a three-sphere cut with one particular inhomogeneous near-horizon geometry. For \(0<e\le e_{\rm crit}\), **every positive physical area** occurs already among the regular inhomogeneous global-AdS reference black holes at the prescribed scalars and peak. These assertions use the intrinsic horizon classification and the explicit reference metrics. They hold without an exterior rotational, causal-completion or separability hypothesis.

In minimal theory the transition is **exactly \(e_{\rm crit}=27\)**. In STU \(e_{\rm crit}\ge27\), with equality precisely at the unit scalar triple. If the scalars are left free in STU, every fixed positive peak admits arbitrarily large areas. In both theories and on every specified scalar triple, for **all but at most countably many \(e>e_{\rm crit}\)** equality in the bound identifies the *entire exterior* as the regular model under the conformal-domain and causal hypotheses of §26. This gives strict exterior timelikeness, two rotations and separability. There are also individual arithmetic tests for the two exterior rotations. With \(F=\mathbb Q(h,u)\), at saturation they follow whenever \(e\) has degree greater than six over \(F\), including transcendental \(e\). In minimal theory degree greater than three suffices. The two rotations follow also at the rational measurements **\(e=28\) in minimal theory** and **\(e=32\) in STU with reciprocal scalars \((1/2,1,2)\)** when their respective area bounds are saturated. At these last two examples the proof of toricity does not establish separability or complete exterior uniqueness.

A related inverse concerns all inhomogeneous horizons. At fixed \(e\), scalar triple and sphere-cover area, there are at most two possible lifted horizons and regular reference black holes, and their intrinsic rotation directions always distinguish them. The bound of two is attained. Thus a single area measurement separates the three inequivalent regular black holes that can otherwise have identical peak, direction and scalars in §193.

### Reduction to a one-variable maximum

First take a nonconstant electric strength. With \(p=LS,\ J=L+S,\ 0<L<S\) as in (1048), the direct intrinsic formulas give \(e=4(u+J)-(h-p)^2,\ V_c=\sqrt e/[S(S-L)]\). Here \(V_c=dV\) is the dimensionless sphere-cover area. Given \(e,V_c\), put \(\sigma=\sqrt e/V_c\). Necessarily \(S>\sqrt{\sigma},\ L=S-\sigma/S,\ p=S^2-\sigma\). The entire inverse is the real equation
\[
             e=F_\sigma(S)=4u+8S-4\sigma/S-(S^2-\sigma-h)^2,\quad
                               S>\sqrt{\sigma}.                              \tag{1078}
\]
Every such root supplies the full cut and a regular CCLP or KLR black hole with a standard end. In particular no further horizon regularity inequality discards a root after \(e>0\) and \(0<L<S\) have been imposed. The explicit reconstruction gives two positive spins below one, positive scalars, a regular future horizon and a global exterior time function. [Primitive horizon metric and fields, §2.3](https://arxiv.org/abs/2311.06124) · [Realization and exterior regularity, §172](#each-retained-root-gives-a-regular-global-ads-model)

Write \(w=S^2-\sigma-h\). The derivative of \(F_\sigma\) is \(8+4\sigma/S^2-4Sw\). It is positive for \(w\le0\) and strictly decreasing for \(w\ge0\), with derivative \(-8\sigma/S^3-4(2S^2+w)\). As \(S\to\infty\) it tends to minus infinity. Hence for each \(\sigma\ge0\) there is just one strict interior maximizer \(S_*(\sigma)\), with \(w>0\) and strictly negative second derivative. For \(\sigma>0\), the limiting value at the excluded left endpoint is \(F_{\rm left}=4u+4\sqrt{\sigma}-h^2\). Denote the maximum by \(E(\sigma)\). If \(F_{\rm left}<e<E(\sigma)\) there are two roots, if \(e>E(\sigma)\) there are none, and in the remaining cases with \(e>0\) there is one. The same root count includes \(e=F_{\rm left}\) because the endpoint is excluded.

At the maximum, \(w=2/S+\sigma/S^3\). Implicit differentiation gives
\[
          E'(\sigma)=-4/S_*+2w=2\sigma/S_*^3,\qquad E(0)=e_{\rm crit}.        \tag{1079}
\]
At zero the stationarity equation reduces to \(S^3-hS=2\), with \(S>\sqrt h\). The cubic has only this one positive root since its negative values for \(0<S\le\sqrt h\) are less than two in \(S^3-hS\). The maximum grows to infinity, since \(F_{\rm left}\to\infty\). Thus \(E\) is continuous and strictly increasing on \([0,\infty)\), and for \(e>e_{\rm crit}\) the smallest possible \(\sigma\) is the positive solution of \(E(\sigma_*)=e\). For \(e\le e_{\rm crit}\) every \(\sigma>0\) is admissible. Solving the stationarity equation for \(\sigma\) gives an explicit parametrization of the sharp curve,
\[
 \begin{split}
 S>s_h,\qquad
 w=\frac{3S^2-h}{S^3+1},\quad L=\frac{S(hS+3)}{S^3+1},\quad
 \sigma_*=\frac{S^2(S^3-hS-2)}{S^3+1},\\
 e=4(u+L+S)-w^2,\qquad
                    V_*(e,h,u)=\frac{\sqrt e}{\sigma_*}.                     \tag{1080}
 \end{split}
\]
Every \(S>s_h\) gives \(\sigma_*>0,\ S>\sqrt{\sigma_*}\) and the unique critical point of \(F_{\sigma_*}\). Conversely each positive \(\sigma\) gives exactly this point. This and (1079) establish the uniqueness of \(S\) at fixed supercritical \(e\). As \(e\downarrow e_{\rm crit}\), \(E(\sigma)=e_{\rm crit}+\sigma^2/s_h^3+O(\sigma^3)\) by (1079) and the implicit function theorem. In particular the divergence of \(V_*\) has leading term \(\sqrt{e_{\rm crit}}/[s_h^{3/2}\sqrt{e-e_{\rm crit}}]\). At large \(e\), (1080) gives \(V_*\sim16e^{-3/2}\).

For completeness this upper bound applies even if the electric distribution or the topology is unspecified. A positive constant electric magnitude at a compact horizon gives homogeneous data by §§1,84. The transverse base curvature in coupling units is \(e+h^2-4u\). At \(e>e_{\rm crit}\) this is strictly positive, giving the Berger sphere cover. Its volume is \(16\sqrt e/(e+h^2-4u)^2\). Equivalently this is the excluded left endpoint of (1078), at \(\sigma=[(e+h^2-4u)/4]^2\). The strict interior maximum exceeds the left endpoint at every \(\sigma\). Thus at supercritical \(e\) the homogeneous volume is strictly smaller than \(V_*\). Every allowable finite quotient divides the cover area by its degree. The known unquotiented black hole attains \(V_*\), so physical equality forces \(d=1\). In fact \(V>V_*/2\) forces \(d=1\). Finally \(h,u\ge3\), \(s_h\) grows strictly with \(h\), and \(8s-4/s^2\) grows strictly with \(s>0\). These facts give the minimal threshold and the STU statement with unconstrained scalars. [Compact positive-electric alternatives](#84-a-rotation-from-the-electric-horizon-field-or-the-topology-alone) · [Homogeneous volume and base curvature](#182-sharp-area-at-fixed-maximum-curvature-and-identification-of-the-exterior)

### The area resolves every reference ambiguity at fixed rotation

If two roots of (1078) give opposite signs of \(w\), their canonical directions have opposite signs in (1042). Only at \(w=0\) is the direction infinite. At positive finite direction there is a single root for the specified \(R,e,h,u\) already by §193. It remains to distinguish \(0<w_x<w_y\) at \(x<y\), with \(w_x=x^2-b,\ w_y=y^2-b,\ b=\sigma+h\). The common value of \(e\) yields
\[
             (x+y)(w_x+w_y)=8+4\sigma/(xy)<12,\qquad
                         w_xw_y<9/b .                                       \tag{1081}
\]
For the last inequality use \(x,y>\sqrt b\) and the arithmetic-geometric mean. Equation (1062) [not included] gives, at either root,
\[
 \sigma R(S)=-3S^2-2uS+2\sigma-4h-\frac{2h(uS+\sigma+2h)}{S^2-b}.
\]
The divided difference \(\sigma[R(y)-R(x)]/(y-x)\) is precisely
\[
 -3(x+y)-2u+\frac{2h}{w_xw_y}
              [u(xy+b)+(\sigma+2h)(x+y)] .                                  \tag{1082}
\]
It is strictly positive. Indeed \(h,b\ge3,\ w_xw_y<9/b\le3\), so \(h(xy+b)>w_xw_y\) and \(2h(\sigma+2h)>3w_xw_y\). This proves the separation. For sharpness set \(h=u=3,\ \sigma=1,\ e=27\), or \(V_c=3\sqrt3\). The differences \(F_\sigma(S)-27\) at \(S=2,9/4,5/2\) are \(-1,215/2304,-133/80\). Both distinct physical roots have \(w>0\). The primitive metric gives their directions approximately \(-154.909\) and \(-104.528\). This example is an ambiguity between two regular CCLP black holes. For *every* given \(e\) and scalar triple, at most countably many sphere-cover areas can admit a nonmodel standard exterior. Indeed the countably many exceptional Laplacians of §171 give countably many \(p\) by (1049), and each \(p,e\) fixes \(J\) by (1048), hence fixes the area. Allowing physical finite quotients takes a further countable union. [Fixed-peak angular comparison](#171-a-single-electric-laplacian-determines-the-exterior-on-every-fixed-first-derivative-slice)

### The complete model count at almost every area

**Corollary of Theorems 171 and 198.** Fix the positive electric peak \(e\) and the peak scalars, and suppose \(e>4u-h^2\). Write \(T=V/\sqrt e\) for the *physical* normalized area and \(T_h=16/(e+h^2-4u)^2\). Under the smooth, source-free conformal and causal hypotheses of §26, outside an at most countable set of \(T\)'s the following is the complete list of exteriors, up to the orientation, species and axis conventions already specified.

- For \(0<T<T_h\), there is exactly **one** regular CCLP or KLR exterior.
- For \(T_h<T<T_{\max}\), there are exactly **two** distinct regular CCLP or KLR exteriors. Here \(T_{\max}=\infty\) for \(e\le e_{\rm crit}\) and \(T_{\max}=V_*/\sqrt e\) for \(e>e_{\rm crit}\). There are no black holes above a finite \(T_{\max}\), including exceptional measurements.

To prove the exhaustiveness, at a nonconstant maximum the electric gradient vanishes. By §171 and (1049), only countably many values of \(p=LS\) can then support a nonmodel exterior at the chosen \(e,h,u\). Equation (1048) fixes \(J=L+S=e/4-u+(h-p)^2/4\) for each of them. Thus the positive ordered roots, hence the cover area, have only countably many exceptions. Passing to physical area adds only the positive integers \(d\) in \(T=T_{\rm cover}/d\). The positive-curvature hypothesis puts any homogeneous cover at the *single* area \(T_h\), also giving only countably many candidate quotient areas. At every other area the smooth global comparison identifies the entire ordinary unquotiented model. This last step is why one sets \(d=1\) when counting the known exteriors, despite allowing every degree when excluding unknown ones. [Angular invertibility and extension](#171-a-single-electric-laplacian-determines-the-exterior-on-every-fixed-first-derivative-slice) · [Global model and period identification](#27-global-identification-without-a-compact-spatial-quotient)

For \(0<T<T_{\max}\) the strict maximum of (1078) exceeds \(e\). Its excluded left-end value is \(4u+4/\sqrt T-h^2\), equal to \(e\) exactly at \(T_h\). The strict increase and decrease on the two sides of the maximum give respectively one allowed root below \(T_h\) and two above it. Every root gives a regular reference. The direction separation in (1081)–(1082), or the reconstructed inequivalent ordered roots, distinguishes the two. In particular at \(e=27,\ h=u=3\) the transition is **\(T_h=1/36\)** with \(T_{\max}=\infty\). At \(T_h\) itself a homogeneous Gutowski–Reall model and one inhomogeneous CCLP reference exist. Generic exhaustiveness does not decide whether an additional exterior exists at that individual value. Equations (1096)–(1106) [not included] give effective symmetry conclusions at rational data which the countability statement alone cannot settle. [Direct Sturm counts and metric checks](verify/solution/check_peak_area_bound.py)

### What equality forces in the exterior

Hold an arbitrary scalar triple fixed and follow the equality curve \(S>s_h\). It is connected and real analytic. At \(S\to\infty\) it has \(M=u+L+S\to\infty,\ L=O(1/M)\) and \(e>0\). Its two spins are exactly \(1-(u+L)/M,\ 1-(u+2L)/M\). Its charges are exactly \((3U_i-u)/M\) with \(U_i=1/X^i\) fixed. Thus it approaches the common-spin comparison (1044) to error \(O(M^{-2})\), and (1045)–(1046) give an invertible point for the normalized angular equations at *each* order and fixed character. The Cartan and reconstruction weights satisfy \(q=m-mu/M+O(M^{-2})\) as in §192. The weights for holomorphic time curvature have \(m>0\) on the positive branch. For \(m=0\) the Cartan weight tends to zero and cannot equal a fixed nonzero exceptional order identically. Analytic Fredholm continuation along \(S>s_h\) therefore leaves a countable union of discrete sets. Section 82 supplies the restriction to zero frequency for the canonical rotation at a putative first jet discrepancy at each physical datum, including when its direction changes along this curve. The smooth jet comparison and the standard-end covering then give precisely the model exterior. Since \(e\) is strictly increasing on the sharp curve, this proves the countable-exception assertion at saturation. A regular family which attains the bound throughout at fixed scalars and uses \(e\) as a continuous interval coordinate consists entirely of the known black holes, including its exceptional members, by closedness in the metric, field and regular-collar topology of §27. [Common-spin inverse for all angular characters](#inverting-the-common-spin-limit-on-every-character) · [Closedness of the model family](#continuity-at-exceptional-horizon-parameters)

Toricity alone admits the stronger arithmetic test. At saturation substitute (1080) in \(R=(S-2M(h+w)/w)/(S-L)\), where \(M=u+L+S\). This is a nonconstant rational function of \(S\) over \(F\). Its numerator and denominator can be taken of degrees six and five, respectively, and \(R\sim-2hS/3\) as \(S\to\infty\). In minimal theory it reduces to
\[
                R=-\frac{2S^3+S^2+3S+1}{(S-2)(S-1)} .                       \tag{1083}
\]
Both formulas are finite for \(S>s_h\). A rational \(R\) forces the degree of \(S\) over \(F\) to be at most six, or three in the minimal case. As \(e\in F(S)\) this bounds its degree too. At any irrational projective direction the closure of the canonical rotation on the sphere cover is the full two-torus. Section 82 proves that this closure acts by compatible rotations of the exterior under the stated causal and conformal assumptions. The physical cut here is already known to be a three-sphere.

For \(h=u=3,\ e=28\), clearing the electric equation (1080) and cancelling \((S-1)(S+1)^2\) gives the quartic in the first row below. For the reciprocal STU triple \((1/2,1,2)\) and \(e=32\) the primitive equation is the second row,
\[
 \begin{split}
 4S^4-20S^3+36S^2-41S+25&=0,\\
 16S^7-72S^6+56S^5+44S^4-144S^3+140S^2+64S-121&=0 .                        \tag{1084}
 \end{split}
\]
The first polynomial has a root in \((2,4)\), the second in \((11/5,4)\) with \(11/5>s_h\) for \(h=7/2\). Each interval contains the unique physical root by (1079)–(1080). The quartic is irreducible modulo 13 and the septic modulo 7. The verifier uses modular powering of \(S\), checking \(S^{p^d}=S\) modulo the polynomial of degree \(d\) and the coprimality of \(S^{p^{d/q}}-S\) for each prime \(q\mid d\). Hence the physical roots have degrees four and seven, exceeding their rational-direction bounds. The two areas determined by (1080) are approximately \(1.307561\) and \(0.784876\), in the dimensionless units of the statement. An independent stationary-area solve in the original two squared spins used the published five-dimensional horizon fields and the determinant of the angular metric in primitive periods. It recovered both areas and both irrational slopes and tested smaller areas on both sides of each extremum at fixed peak. The exact upper bounds, irrationality and global symmetry assertions use the proof above. [Verifier and independent metric calculation](verify/solution/check_peak_area_bound.py) · [Canonical angular action on the exterior](#82-a-global-rotation-at-every-regular-spherical-horizon) · [Recent horizon and area search] [not included: `../sources/search_fixed_area_peak_inverse_dec25.xml`]

*[Omitted from this document: SOL lines 1035–1305 (SOL §§199–203).]*

