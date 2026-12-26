# PC-3935: Schwarzschild–de Sitter uniqueness with Λ > 0 in three special cases (partial result)

# Part I. Statements, status, prior work, checks

**The primary document of the submission. Partial result: the question of PC-3935 is not settled in general.** The proofs are pencil-and-paper proofs written by an AI system (Claude Opus 5.6) in an autonomous 24-hour run. **They were checked only by AI systems; no human has read them.**

- **Structure.** Part I gives the setting (I.1), the exact statements of the claimed results with a status label and a pointer to the proof (I.2), what remains open (I.3), the inputs from the literature (I.4), prior and related work (I.5), what is not claimed (I.6) and how the results were checked (I.7). Part II contains the proofs: every section of the run's write-up `solution.md` on which a claimed result depends, copied verbatim, with the run's own section, theorem and equation numbers. Part I cites Part II as [II §…], for example [II 14.7] or [II §8]; bare numbers such as 8.3 or (14.7) are also those of the run. Sections of Part I are called I.1, I.2, ….
- **Statements.** The statements in I.2.1–I.2.4 and I.2.6 are copied verbatim from the run's write-up (they also appear in Part II). Only the status labels, the proof pointers and the specialisation to PC-3935 in I.2.5 are added.
- **Scripts.** `bash verify/run.sh` (about 1 minute) runs the computer checks described in I.7; its output is `check_output.txt`. The scripts check formulas and identities used in the proofs, and test the inequalities of Theorem 9 on numerical solutions. They are not parts of the proofs.

## I.1 Setting

From [II §0]:

**Static triple** (M³,g,u): M compact connected with non-empty boundary, g and u smooth up to ∂M, u > 0 in the
interior M°, u = 0 on ∂M, and for a constant Λ > 0

    ∇²u = u (Ric − Λ g),      Δu = −Λ u.                                                      (0.1)

The components S_i of ∂M are the *horizons*, κ_i := |∇u| on S_i the *surface gravities*, A_i := |S_i|, and MAX(u) := {x ∈ M : u(x) = max u}.
All horizons are 2-spheres if and only if M is orientable ([Amb, Thm B(iii)]; the other direction is in 1.3). All statements are invariant under u → c·u, so no normalisation of u is imposed. Taking the trace of (0.1),
R = 2Λ. We write E := Ric − (2Λ/3) g (trace-free Ricci tensor); then div E = 0 and ∇²u = u(E − (Λ/3)g).

SdS with mass 0 < m < 1/(3√Λ): g = dr²/V + r² g_{S²}, u = √V, V = 1 − 2m/r − Λr²/3 between the two positive
roots r_b < r_c of V. Nariai: g = ds² + Λ^{-1} g_{S²}, u = sin(√Λ s), 0 ≤ s ≤ π/√Λ.

The question of PC-3935, in this notation: is every static triple with exactly two horizons, both 2-spheres, with surface gravities κ_b > √Λ max u > κ_c > 0 (one horizon of black-hole type and one of cosmological type; the problem normalises max u = 1), SdS? Nothing is to be assumed about MAX(u) or about virtual masses.

## I.2 The claimed results

### I.2.1 Theorem 9 (infinite isometry group)

> **Theorem 9 (triples with infinitely many isometries).** Let (M,g,u) be a static triple whose horizons S₁,…,S_n, n ≥ 1, are 2-spheres, and let the isometry group of (M,g) be infinite. Then one of the following holds.
> (i) (M,g,u) is SdS, Nariai, the quotient of Nariai named in Theorem 2, or the de Sitter hemisphere.
> (ii) M is simply connected, n ≥ 3, and MAX(u) is one circle.
> (iii) π₁(M) is cyclic of order m ≥ 2 with mn ≥ 3, MAX(u) is one circle, and κ_i > √Λ max u for every i.
>
> So a static triple with exactly two horizons, both 2-spheres, with infinite isometry group and κ_i ≤ √Λ max u for at least one i is SdS or Nariai. In particular, the answer to the question of PC-003935 is positive for all triples with infinite isometry group.
> For any number of horizons: if the isometry group is infinite and MAX(u) is not just one circle (for example, if MAX(u) separates two horizons), then (i) holds.
>
> *The hypothesis can be checked on one horizon:* the isometry group is infinite if (and only if) the induced metric of at least one horizon S_i has a nontrivial Killing field on some non-empty open subset of S_i; also if g has a Killing field ≢ 0, or only a conformal Killing field ≢ 0, on some non-empty open subset of M (Proposition 14.2).

- **Status: proved (pencil and paper); checked only by AI.** For M ≅ S²×[0,1] with the standard rotation this classification is **Tian's theorem** [Tian] (arXiv:2612.29932, posted 18 Dec 2026, before the run of 23–24 Dec 2026). New in Theorem 9 is that nothing is assumed about the topology of M: case (iii), in which π₁(M) is cyclic of order ≥ 2 and every horizon has κ_i > √Λ max u, so that such triples cannot occur in PC-3935, and the statement on MAX(u) in case (ii). See I.5.
- **Proof:** [II §14], 14.1–14.7 (the last paragraph of 14.7 completes the proof). It uses [II 1.1, 1.3], Theorem 2 (I.2.6; proof in [II 7.1–7.3]) in 14.5, and, for the last paragraph of the statement, Proposition 14.2. Inputs from the literature: I.4.

### I.2.2 Proposition 14.2 (the hypothesis of Theorem 9 can be checked locally)

**Proposition 14.2.** *For a static triple (M,g,u) all of whose horizons are 2-spheres the following conditions are equivalent, so each of them implies the conclusion of Theorem 9.*

*(K1) The isometry group of (M,g) is infinite.*
*(K2) g has a Killing field ≢ 0 on some non-empty open subset of M.*
*(K3) For at least one horizon S_i the induced metric has a nontrivial Killing field on some non-empty open subset of S_i (that is, an open piece of S_i is isometric to a piece of a surface of revolution).*
*(K4) g has a conformal Killing field ≢ 0 on some non-empty open subset of M.*

*If the field in (K4) is not a Killing field, then (M,g,u) is SdS, Nariai, the quotient of Nariai named in Theorem 2, or the de Sitter hemisphere.*

- **Status: proved (pencil and paper); checked only by AI.**
- **Proof:** [II 14.8], from "*Proof.* (K1) ⇒ (K2) ⇒ (K4) is clear." to "This proves (K3) ⇒ (K1). ∎". It uses [II 1.1, 1.3], Remark 7.2 [II, after 7.3], [II 14.1] and, for the descent from the universal cover, [II 14.4–14.6 (c)] applied to M̃.

### I.2.3 Corollary 9.1 (one horizon of revolution suffices)

> **Corollary 9.1 (one horizon of revolution suffices).** Let (M,g,u) be a static triple with exactly two horizons, both 2-spheres, and let κ_i ≤ √Λ max u for at least one i. If one of the two horizons is a surface of revolution (or if only an open piece of it is isometric to a piece of a surface of revolution), then (M,g,u) is SdS or Nariai.

- **Status: proved (pencil and paper); checked only by AI.** Immediate from Proposition 14.2 and Theorem 9.
- **Proof:** [II 14.8], "Proof of Corollary 9.1".

### I.2.4 Theorem 3 (a), (b) (an Israel-type theorem)

> **Theorem 3 (Israel-type uniqueness theorem; no assumption on virtual masses or on the types of the horizons).** Let (M,g,u) be a static triple all of whose horizons are 2-spheres.
>
> (a) Let there be exactly two horizons, and let some component N of M∖MAX(u) have the following property: *at every critical point p ∈ N of u the Hessian ∇²u(p) has at least two negative eigenvalues.*
> Then (M,g,u) is SdS or Nariai. The property holds in particular if u has no saddle point in N, that is, if every critical point of u in N is a local maximum (then there is no critical point in N at all), and also if Ric_p is positive definite at every critical point p ∈ N of u.
>
> (b) Let there be exactly two horizons S₁, S₂, and let MAX(u) separate them, i.e. let S₁, S₂ lie in different components N₁, N₂ of M∖MAX(u). Then Σ := N̄₁∩N̄₂ is a connected closed orientable surface, and if Σ is a sphere, (M,g,u) is SdS or Nariai. In other words: *if MAX(u) contains a 2-sphere, then (M,g,u) is SdS or Nariai.*

- **Status: proved (pencil and paper); checked only by AI.** Parts (c) and (d) of the run's Theorem 3 are not part of this submission.
- **Proof:** [II §8]: 8.1 (structure of MAX(u)), 8.2 (comparison functions), 8.3 (gradient estimate), 8.4 (consequences), 8.5 (proof of (b)) and 8.6 (proof of (a)). It uses [II 1.1–1.3] and the last paragraph ("Globalisation") of [II 7.3]. The gradient estimate 8.3 and its consequences 8.4 (i)–(iv) are due to Borghini–Mazzieri [BM2] and Borghini–Chruściel–Mazzieri [BCM]; the first assertion of 8.3, κ_N > 1, is [BM1, Thm 2.2]. The run gives its own short proof of 8.3, so the section does not depend on these papers.

### I.2.5 Consequence for the question of PC-3935

Let (M,g,u) be a static triple as in PC-3935: exactly two horizons, both 2-spheres, with κ_b > √Λ max u > κ_c > 0. Then (M,g,u) is a subextremal Schwarzschild–de Sitter triple (0 < m < 1/(3√Λ), as in I.1) in each of the following cases:
1. the isometry group of (M,g) is infinite; equivalently (Proposition 14.2), g has a Killing field or a conformal Killing field ≢ 0 on some non-empty open subset of M, or an open piece of one of the two horizons is isometric to a piece of a surface of revolution;
2. MAX(u) contains a 2-sphere (nothing is assumed about virtual masses);
3. some component N of M∖MAX(u) has the property that at every critical point p ∈ N of u the Hessian ∇²u(p) has at least two negative eigenvalues; for example, u has no saddle point in N.

*Status:* immediate from I.2.1–I.2.4. Those results give "SdS or Nariai". Nariai is excluded: for it u = sin(√Λ s), so κ₁ = κ₂ = √Λ max u, which contradicts κ_b > √Λ max u > κ_c. (The run's file `core.md` says the same: "Nariai has κ₁ = κ₂, so it does not occur in PC-003935".) In case 1 the hypothesis "κ_i ≤ √Λ max u for at least one i" of the second paragraph of Theorem 9 holds for the cosmological horizon.

### I.2.6 A result used in the proofs: Theorem 2 and Remark 7.2

> **Theorem 2 (Ricci-eigenvalue rigidity).** Let (M,g,u) be a static triple whose horizons are spheres (any number of
> them). If the smallest eigenvalue of Ric_g is simple at every point of M, then (M,g,u) is SdS, or Nariai, or the
> quotient of Nariai by (s,ω) ↦ (π/√Λ − s, −ω) (which has only one horizon). (A sharper version, an index formula for the set where the eigenvalue is not simple, is Proposition 7.5.)

Theorem 2 is used in the proof of Theorem 9 (in 14.5, in the case ρ ≡ 1), and Remark 7.2 [II, after 7.3] (a horizon of constant Gauss curvature forces SdS, Nariai, the quotient of Nariai or the hemisphere) in the proofs of Proposition 14.2 and Corollary 9.1.
- **Status: proved (pencil and paper) in [II 7.1–7.3] and [II, Remark 7.2]; checked only by AI.** Proposition 7.5, named in the statement, is not part of this submission. Theorem 2 is included as an ingredient, **not claimed as new**: its analytic core is contained in Catino–Dameno [CD, Prop. 4.1], as the run itself says in [II §7, "What is new here"].

## I.3 What remains open

The question of PC-3935 in general. By the results above, a triple as in PC-3935 that is not SdS must have all of the following properties:
- its isometry group is finite; g has no Killing field and no conformal Killing field ≢ 0 on any non-empty open set, and no open piece of either horizon is isometric to a piece of a surface of revolution (Theorem 9, Proposition 14.2);
- MAX(u) contains no 2-sphere (Theorem 3 (b)); so if MAX(u) separates the two horizons, the interface Σ, which is a connected closed orientable surface by Theorem 3 (b), has genus ≥ 1;
- every component N of M∖MAX(u) contains a critical point of u at which ∇²u has at most one negative eigenvalue (Theorem 3 (a)).

Whether such triples exist is open. In particular it is open whether MAX(u) can fail to separate the horizons, or can separate them along a surface of genus ≥ 1. (These properties are only the contrapositives of the claimed results. The run's longer list, Corollary 3.1 and "What remains open" in its Section 0, is not part of this submission.)

## I.4 Inputs from the literature and standard facts

Apart from the proofs in Part II, the claimed results use only the following inputs, which the run quotes (the works are in the reference list at the end of this document).
- **Theorem 2** [II 7.2, 7.3]: the Weitzenböck formula Δ_GW⁺ = 2ΛW⁺ − 6W⁺∘W⁺ + 2|W⁺|²I for δW⁺ = 0 and scalar curvature 4Λ (attributed to Derdziński), and the conformal change of [Der, Prop. 5]. Derdziński's paper was **not opened** by the agent, which quoted it through [CD] and [LeB] (see the reference list). It was opened during the preparation of this submission (Compositio Math. 49 (1983) 405–433, https://www.numdam.org/item/CM_1983__49_3_405_0/). There, (34) on p. 414 is the condition δW⁺ = 0 in terms of the eigenvalues of W⁺ and the connection forms, which is the form of (7.1). (35) on p. 414 is the formula for the Laplacian of an eigenvalue λ of W⁺ when δW⁺ = 0; its terms without derivatives, 2λ² + 4μν − λu/2 (Derdziński's Laplacian is δd, u is the scalar curvature), agree with those of the run's formula for Δλ₁ in (7.2) for u = 4Λ. The operator form of the Weitzenböck formula is not printed on pp. 414 or 420; only its consequence for λ₁ is used, and (7.2) is also checked by `check_kasner.py` and `check_identities.py` (I.7). Proposition 5 (i) on p. 420 is the statement used in 7.3: if δW⁺ = 0 and W⁺ has at most two distinct eigenvalues, then (24|W⁺|²)^{1/3}g is locally Kähler where W⁺ ≠ 0, with Kähler form a multiple of the eigenform of the simple eigenvalue. For this step the text of 7.3 also gives the short computation of the connection forms.
- **The Kazdan–Warner identity** (in 7.3 and 14.8), quoted from memory as a standard fact.
- **1.1:** smoothness of the double of M across the horizons ("well known"; a detailed proof is [FR, Thm A and §5]) and real-analyticity of Einstein metrics in harmonic coordinates. The run's list of standard facts names DeTurck–Kazdan for this; the agent did not open the paper. It was opened during the preparation of this submission (D. DeTurck, J. L. Kazdan, *Some regularity theorems in Riemannian geometry*, Ann. Sci. École Norm. Sup. (4) 14 (1981) 249–260, https://www.numdam.org/item/ASENS_1981_4_14_3_249_0/). Theorem 5.2 on p. 258 is the statement used: a connected Einstein manifold of class C² with dimension ≥ 3 is real analytic in harmonic and in geodesic normal coordinates. In 1.1 it is applied to the 4-dimensional Einstein metric u²dθ²+g on M°×S¹ and on the double; the resulting real-analyticity of g and u is used again in 7.3 ("Globalisation"), in §8 and in 14.8.
- **Section 8:** the local structure of real-analytic sets, elementary Morse theory (C²-small Morse perturbations, attachment of handles) and the strong maximum principle; standard facts quoted from memory (the part of the run's list for §8 that 8.1–8.6 use).
- **Section 14:** the Poincaré–Hopf theorem for vector fields that point inwards at the boundary, the Gauss–Bonnet theorem for surfaces with corners and cone points, elementary facts on circle actions on 3-manifolds, the strong maximum principle, Brouwer's fixed point theorem for the disc, the variation formulas (14.14), and Nomizu's theorem on the extension of local Killing fields (a short proof is included in 14.8); standard facts quoted from memory.

The estimates of 14.4 and most formulas of 14.2–14.5 are taken from Li–Sun [LiSun, §7] and Tian [Tian], with the proofs repeated in [II §14] ("What is known, and what is new").

## I.5 Prior and related work

**Overlap table.**

| work | what it proves | overlap with the claimed results |
|---|---|---|
| B. Tian, arXiv:2612.29932 (18 Dec 2026) | static triples on S²×I with the standard SO(2)-symmetry on S² and two non-degenerate horizons are SdS or Nariai | **Theorem 9 for M ≅ S²×[0,1] with the standard rotation; not new.** Most of 14.2–14.5 follows [Tian, §§2, 3, App. B] and [LiSun, §7] |
| M. Li, S. Sun, arXiv:2610.10425; K. Broder, R. A. Lafuente, arXiv:2610.18219 (Oct 2026) | uniqueness of toric Einstein metrics on closed simply connected 4-manifolds, proved independently | by [II §14], they contain Theorem 9 when M is simply connected, n ≤ 2 and all surface gravities are equal; e > 0 and ρ ≤ 1 in 14.4 are [LiSun, Prop. 7.8, Lemma 7.9] and [Tian, Props. 3.3, 3.6] |
| T. Ozuch, arXiv:2610.08052 (Oct 2026) | among other things, the critical points of u\|J\| [Oz, Cor. 5.2] | a similar count for the function u\|J\| alone; 14.6 counts the critical points of u and of \|J\| |
| S. Borghini, L. Mazzieri, arXiv:1711.07024 [BM2, Thm 1.9]; S. Borghini, P. T. Chruściel, L. Mazzieri, arXiv:1909.05941 [BCM, Thm 1.1] | uniqueness of SdS (or Nariai) when MAX(u) separates the horizons and the virtual masses of the two sides are equal | **Theorem 3 (b)** replaces the equal-mass hypothesis by "the interface is a 2-sphere". Its proof is a short consequence of their gradient estimate and mean-curvature bounds (8.3, 8.4) and the Gauss–Bonnet theorem on the interface (8.5) |
| S. Borghini, L. Mazzieri, arXiv:1710.10990 [BM1, Thm 2.2] | max κ_i ≥ √(Λ/3) max u for the horizons in one component of M∖MAX(u) | the first assertion (κ_N > 1) of 8.3 |
| P. G. LeFloch, L. Rozoy, arXiv:1009.0936 (2010 announcement with a one-page outline) | announces: a static triple whose maximal level set MAX(u) is a regular surface is SdS or de Sitter | if a complete proof exists, it contains the cases of Theorem 3 (a), (b) in which all of MAX(u) is a surface. The run found no complete proof; [McC] and [DGSW] cite it as a theorem. The proofs in [II §8] do not use it |
| G. Catino, D. Dameno, arXiv:2607.21538 (July 2026) | conformal Kähler rigidity of Einstein 4-manifolds; their Prop. 4.1 also covers incomplete manifolds | the analytic core of Theorem 2, which is used as a lemma (I.2.6) |
| I. Rácz, gr-qc/0701104, arXiv:1307.1683; LeFloch–Rozoy, arXiv:2610.34555, Thm 8.2 | the metric of a horizon determines a static vacuum solution near it; for simply connected M an isometry between horizons extends | related to Remark 7.2 and to the step "(K3) gives a Killing field X ≢ 0 on M̃" in 14.8 (credited in [II 14.8]) |
| S. McCormick, arXiv:2612.13691 (Dec 2026) | non-uniqueness for static triples with ≥ 3 horizons | no overlap; by [II §14] it shows that there is no uniqueness in case (ii) of Theorem 9 |
| K. Maeda, T. Koike, M. Narita, A. Ishibashi, gr-qc/9712029 (1997) | A_B + A_C + √(A_B A_C) ≤ 12π/Λ for the limits of the areas of the black-hole and cosmological event horizons of asymptotically de Sitter space-times, assuming cosmic censorship and their conditions (i)–(vii); no equality case | **none.** It overlaps only the run's Corollary 1.2 (the same inequality for static triples, with an equality case), which is not part of this submission (I.6) |
| an earlier claimed proof of the general statement | uniqueness in general | reported to be incorrect in [McC, Introduction] and [DGSW]; not used |
| A. J. Fang, arXiv:2509.05789; D. Katona, J. Lucietti, arXiv:2309.04238 (sources of the problem) | results on Kerr–de Sitter; classification of analytic vacuum space-times with Λ > 0 containing a static extremal (κ = 0) horizon with maximally symmetric compact cross-sections | settle none of the claimed cases (here κ_i > 0) |

**What is new, stated modestly.**
- *Theorem 9* adds to Tian's theorem the case of arbitrary topology. If M is not simply connected, every horizon has κ_i > √Λ max u (case (iii)), so such triples cannot occur in PC-3935; if M is simply connected and n ≥ 3, MAX(u) is one circle (case (ii)). The new ingredients are the count of the critical points of u and of |J| (14.6) and the function Π of (14.7) and its dual Π′ (end of 14.7).
- *Proposition 14.2 and Corollary 9.1:* a Killing field on an open piece of one horizon, or a Killing or conformal Killing field of g on one non-empty open set, already implies that the isometry group is infinite.
- *Theorem 3 (a)* is an analogue of Israel's theorem: a condition on the critical points of u in one component of M∖MAX(u), and nothing on MAX(u) or on virtual masses. The run found no earlier theorem of this kind for Λ > 0.
- *Theorem 3 (b)* is a short consequence of the gradient estimate and mean-curvature bounds of [BM2], [BCM] (8.3, 8.4) and the Gauss–Bonnet theorem on the interface. It removes the hypothesis of equal virtual masses when the interface is a 2-sphere. The 2010 announcement [LR10] would contain the case in which all of MAX(u) is a regular surface.

The novelty statements inside Part II (for example "What is new here" in [II §§7, 8]) are the run's own; the description above is the one used for this submission.

**Physics Commons.** No earlier submission on PC-3935 was found (GitHub searches of OpenRSI-Foundation/physics-commons on 2026-12-26 for "PC-3935 in:title", "PC-3935", "PC-003935", "Schwarzschild–de Sitter", "static triple(s)", "de Sitter uniqueness" and "Israel-type"). A related accepted problem is #5819 (now PC-90781: is the round hemisphere the only compact simply connected static triple with Λ > 0 and connected horizon?). The run's Corollary 16.1 (not claimed) relates PC-3935 to it; this submission does not address it.

**Literature search at drafting time.** Date-sorted arXiv API queries on 2026-12-26 (Schwarzschild–de Sitter and uniqueness; static triple(s); static, positive cosmological constant and uniqueness; static vacuum, cosmological constant and horizon; static, de Sitter and Killing, axisymmetric or Israel) found nothing relevant after Tian (18 Dec 2026). The newest related entries are Tian 2612.29932, Freitas–Rodrigues 2612.29207 and McCormick 2612.13691, all credited. A citation search at INSPIRE could not be made (the API ignored the query).

## I.6 What is not claimed

The run's write-up contains many further results. They are **not part of this submission**, their sections are not included, and they were checked only by AI (same-model reviews):
- Theorems 1, 4, 5, 6, 7, 8, 10, 12 and 15; Corollaries 1.1–1.3, 9.2, 9.3, 14.3, 16.1, 16.2, 17.1, 17.2; Propositions 7.5, 12.4 and 14.1; the statement of 7.4 (one side suffices); Remarks 7.1, 8.1 and 14.4; Theorem 3 (c), (d) and Corollary 3.1.
- Theorem 11 (static triples with three horizons, two of them stable and of cosmological type, which would disprove the conjecture of [BM2, §1.5]). It concerns triples with three horizons and is outside PC-3935.
- Theorem 13, and Theorem 14 with Corollary 17.3 (uniqueness for small black holes when MAX(u) separates the horizons, with a non-explicit constant K). Section 17 (Theorems 13–15, Corollaries 17.1–17.3) was written in the final hour of the run.
- All numerical studies of the run (the lens-space solutions of its §10.4 are used here only as test cases in part C of `check_axisymmetric.py`; the three-horizon solutions of §10.6; Remark 16.6).
- Statements in Part II that rest on the run's Theorem 5 (examples) or on its numerics, for example that case (iii) of Theorem 9 occurs with n = 2 and that the bound κ_i > √Λ max u there is optimal ([II §0], the paragraph after Corollary 9.1, and [II §14], "What is known, and what is new").

## I.7 How this was checked

1. **Computer checks** (`verify/`, scripts of the run, unchanged apart from spaces around `@` in one line, with the same syntax tree; output in `check_output.txt`). They test formulas and identities used in the proofs, and test the inequalities of Section 14 on numerical solutions; they are not parts of the proofs.
   - `check_kasner.py`, `check_identities.py 9`: the identities (7.1)–(7.4) behind Theorem 2, exactly on Kasner-type Einstein metrics, and numerically on three generic static Einstein metrics without symmetry (truncated power series). They also test (8.13), which belongs to Theorem 3 (c), (d) (not claimed).
   - `check_regions.py`: Section 8. (A) the formulas of 8.2 for the comparison functions ((8.6), (8.7), (8.10)), the expansion (8.11) and the flux function Φ of 8.4 (iii), symbolically; A3 and A4 also test (8.14), which belongs to Theorem 3 (c), (d) (not claimed). (B) the identities (8.8), (8.9) on two generic static metrics without symmetry (truncated power series). (C) 8.4 on SdS. Part D concerns Theorem 3 (d) (not claimed).
   - `check_axisymmetric.py ABCDH`: Section 14. (A) the identities (14.1), (14.3)–(14.7), (14.7′) in exact rational arithmetic, as identities of power series on 6 random solutions without further symmetry; two deliberately wrong versions must fail. (B) Π on SdS (sympy). (C) on the run's 15 numerical lens-space solutions (its §10.4, not included), which belong to case (iii) of Theorem 9: e > 0, ρ ≤ 1, (14.7), (14.8), Π ≥ max u², the dual inequality for Π′, the critical points of u and of |J|, κ_i > max u (Λ = 1), and the sign of K of Proposition 14.1 (not claimed). This is numerical evidence; the smallest value of κ_i/(√Λ max u) is 1.0010. (D) the formulas (14.14) for conformal Killing fields on generic metrics and their restriction to a horizon with arbitrary metric, which gives (14.14′) (exact power series and sympy). (H) the equations on a horizon used in the last statement of Proposition 14.2 (sympy).
   - `bash verify/run.sh` exits 0 from an empty copy in the pinned environment (Python 3.12.16, about 1 minute), in fresh virtual environments made from `verify/requirements.txt` with Python 3.12.16 and with Python 3.10.12, and with Python 3.11.15, numpy 2.4.6 and scipy 1.17.1. For these versions the outputs are identical apart from the start time, the version line and the timings. No pass criterion sits at the limit of double precision: the symbolic and rational checks are exact; the numerical tolerances in `check_identities.py` and part B of `check_regions.py` (10⁻⁵ to 10⁻¹) bound truncation errors of power series; part C of `check_regions.py` allows a relative error of 10⁻⁹ and finds 2e-14. In part C of `check_axisymmetric.py` the inequalities themselves are tested on numerical solutions. There the margins are small but far above round-off: the relative residual of (14.7) must be below 10⁻⁴ and is at most 9.5·10⁻⁵ (printed as 9e-05; a discretisation error of the stored solutions); the smallest values of 1 − max ρ, of −max (14.8)/(2|q|) and of min Π/max u² − 1 are about 4·10⁻⁶, 5·10⁻⁶ and 2·10⁻⁵. The criterion for (14.7) was set during the run after two versions had failed (log, 23 Dec 2026 20:01 UTC; trace seq 69–75): an absolute error, which failed for 7 of the 15 solutions, mostly those with very small horizons (trace seq 70; the run's log says 8), and a relative error without the term u² in the denominator, which failed for all 15 because of the 0/0 at the centre o (seq 73). The final residual is |∇Π − 2u²(A+K)q| divided by the sum of the sizes of the terms of ∇Π plus u². A relative measure is the right one here: near the small horizons (κ_b up to 42.5 max u) the terms of ∇Π are large, so an absolute tolerance measures their size rather than the accuracy of the solutions, and the added u² only removes the 0/0 at o, where all terms vanish. (14.7) itself is proved in 14.2 and checked exactly in part A. Part C only shows that the stored numerical solutions satisfy it to discretisation accuracy, so this criterion is numerical evidence about the solutions and is not part of a proof.
2. **The agent's own checks.** The agent derived every proof once more by hand from the printed text, by the same system that wrote it (log, entries of 24 Dec 2026 02:38, 03:25 and 03:58 UTC).
3. **Same-model reviews** (the run's `reviews.md`). Separate runs of the same model, started by the agent, were asked to find errors; most wrote their own programs. Their errors are not independent of the author's. Reports on the claimed results: C (Section 8: no error, no gap); E (among other things Remark 7.2 and 8.6: no error in a proof, no gap); H (Sections 7, 9, 10: small repairs); I (Section 14, Theorem 9, own programs: no error, no gap); J (among other things 14.8 and the end of 14.7: small repairs, missing credits added); K (among other things the short form of Theorem 3 (b): correct); S (the run's `core.md` from scratch, with complete proofs of Theorem 9, Corollaries 9.1 and 9.3, Theorem 3 (a), (b) and Theorem 2: no error, no gap; repairs included a short proof of the step quoted from Derdziński in 7.3 and a second proof of a step in 14.6 (c)); T (the passages on conformal Killing fields in 14.8: no error; T found the last statement of Proposition 14.2, with proof); U (the passages written after S and T, including the last statement of Proposition 14.2: no mathematical error). Report G (Sections 1–6) found that the heading of 1.3 lacked the hypothesis "spherical horizons" (corrected). Not reviewed again: changes of wording made after reports S, T and U.
4. **Pilot review** (a separate Claude session after the run, not a human). It checked Theorem 3 (b) line by line, assuming the published gradient estimate: it re-derived (8.11), the flux identity of 8.4 (iii), 8.4 (i), and the case analysis behind (8.12). It checked the Morse-theory reduction of 8.6. It spot-checked Theorem 9: (14.7), the sign in (14.8), the counts (14.10) and (14.11), and the case of a cone point (14.6 (f), 14.7). It found the equivalences of Proposition 14.2 standard and correct. It re-ran `check_regions.py` and `check_axisymmetric.py`, among others. It found no error.
5. **Preparation of this submission** (further Claude Code agents with Claude Opus 5.5, supervised by the human, after the run): the write-up was cut down to the claimed results, and the computer checks were re-run as in item 1. No mathematics was added or changed, and the preparing agents did not re-derive the proofs. The package is checked by an independent auditing agent before it is submitted.
6. **No human has read the proofs.**

## I.8 Conventions of Part II

- Part II is a verbatim copy of parts of the run's `solution.md` (2026-12-24, 08:52 UTC). Omitted ranges are marked *[Omitted from this document: …]*. References inside the copied text to material that is not included are tagged " [not included]".
- The run's text refers to its scripts as `code/…`; the scripts behind the claimed results are in `verify/`. Parts E, F and G of `check_axisymmetric.py` belong to Corollary 9.3 (not claimed) and are not run by `verify/run.sh`; part E is mentioned once in 14.2, in a remark marked "not used in the proof".
- In [II §8] the run normalises Λ = 3 and max u = 1.

---

# Part II. Proofs: excerpts of the run's write-up `solution.md`, verbatim

*Section, theorem and equation numbers are the run's own. Omitted ranges are marked "Omitted from this document"; references to omitted material are tagged "[not included]". Conventions: see I.8 in Part I.*

## 0. Setting and results

**Static triple** (M³,g,u): M compact connected with non-empty boundary, g and u smooth up to ∂M, u > 0 in the
interior M°, u = 0 on ∂M, and for a constant Λ > 0

    ∇²u = u (Ric − Λ g),      Δu = −Λ u.                                                      (0.1)

The components S_i of ∂M are the *horizons*, κ_i := |∇u| on S_i the *surface gravities*, A_i := |S_i|, and MAX(u) := {x ∈ M : u(x) = max u}.
All horizons are 2-spheres if and only if M is orientable ([Amb, Thm B(iii)]; the other direction is in 1.3). All statements are invariant under u → c·u, so no normalisation of u is imposed. Taking the trace of (0.1),
R = 2Λ. We write E := Ric − (2Λ/3) g (trace-free Ricci tensor); then div E = 0 and ∇²u = u(E − (Λ/3)g).

SdS with mass 0 < m < 1/(3√Λ): g = dr²/V + r² g_{S²}, u = √V, V = 1 − 2m/r − Λr²/3 between the two positive
roots r_b < r_c of V. Nariai: g = ds² + Λ^{-1} g_{S²}, u = sin(√Λ s), 0 ≤ s ≤ π/√Λ.

*[Omitted from this document: Theorem 1, Corollaries 1.1–1.3 and the comparison with prior work on them, including [MKNI] (not part of this submission).]*

> **Theorem 2 (Ricci-eigenvalue rigidity).** Let (M,g,u) be a static triple whose horizons are spheres (any number of
> them). If the smallest eigenvalue of Ric_g is simple at every point of M, then (M,g,u) is SdS, or Nariai, or the
> quotient of Nariai by (s,ω) ↦ (π/√Λ − s, −ω) (which has only one horizon). (A sharper version, an index formula for the set where the eigenvalue is not simple, is Proposition 7.5 [not included].)

> **Theorem 3 (Israel-type uniqueness theorem; no assumption on virtual masses or on the types of the horizons).** Let (M,g,u) be a static triple all of whose horizons are 2-spheres.
>
> (a) Let there be exactly two horizons, and let some component N of M∖MAX(u) have the following property: *at every critical point p ∈ N of u the Hessian ∇²u(p) has at least two negative eigenvalues.*
> Then (M,g,u) is SdS or Nariai. The property holds in particular if u has no saddle point in N, that is, if every critical point of u in N is a local maximum (then there is no critical point in N at all), and also if Ric_p is positive definite at every critical point p ∈ N of u.
>
> (b) Let there be exactly two horizons S₁, S₂, and let MAX(u) separate them, i.e. let S₁, S₂ lie in different components N₁, N₂ of M∖MAX(u). Then Σ := N̄₁∩N̄₂ is a connected closed orientable surface, and if Σ is a sphere, (M,g,u) is SdS or Nariai. In other words: *if MAX(u) contains a 2-sphere, then (M,g,u) is SdS or Nariai.*

*[Omitted from this document: parts (c) and (d) of Theorem 3 (not part of this submission).]*


*[Omitted from this document: the remainder of the statements of Section 0: the history of Israel's theorem, Corollary 3.1, Theorems 4–8 (not part of this submission).]*

> **Theorem 9 (triples with infinitely many isometries).** Let (M,g,u) be a static triple whose horizons S₁,…,S_n, n ≥ 1, are 2-spheres, and let the isometry group of (M,g) be infinite. Then one of the following holds.
> (i) (M,g,u) is SdS, Nariai, the quotient of Nariai named in Theorem 2, or the de Sitter hemisphere.
> (ii) M is simply connected, n ≥ 3, and MAX(u) is one circle.
> (iii) π₁(M) is cyclic of order m ≥ 2 with mn ≥ 3, MAX(u) is one circle, and κ_i > √Λ max u for every i.
>
> So a static triple with exactly two horizons, both 2-spheres, with infinite isometry group and κ_i ≤ √Λ max u for at least one i is SdS or Nariai. In particular, the answer to the question of PC-003935 is positive for all triples with infinite isometry group.
> For any number of horizons: if the isometry group is infinite and MAX(u) is not just one circle (for example, if MAX(u) separates two horizons), then (i) holds.
>
> *The hypothesis can be checked on one horizon:* the isometry group is infinite if (and only if) the induced metric of at least one horizon S_i has a nontrivial Killing field on some non-empty open subset of S_i; also if g has a Killing field ≢ 0, or only a conformal Killing field ≢ 0, on some non-empty open subset of M (Proposition 14.2).

> **Corollary 9.1 (one horizon of revolution suffices).** Let (M,g,u) be a static triple with exactly two horizons, both 2-spheres, and let κ_i ≤ √Λ max u for at least one i. If one of the two horizons is a surface of revolution (or if only an open piece of it is isometric to a piece of a surface of revolution), then (M,g,u) is SdS or Nariai.

*[Omitted from this document: Corollaries 9.2 and 9.3 and the remarks on them (not part of this submission).]*

That u is invariant under the isometries is not a hypothesis but follows (Section 14.1). Theorem 9 is proved in §14. For M ≅ S²×[0,1] with the standard rotation it is Tian's theorem [Tian]; new are (iii) and the statement on MAX(u) in (ii). The main tool is a function Π which decreases along the gradient of the length of the Killing field, is equal to κ_i² on S_i
and equal to Λ(max u)² on the exceptional orbit. The examples in Theorem 5 [not included] show that (iii) occurs with n = 2, and that the lower bound κ_i > √Λ max u is optimal.

*[Omitted from this document: Theorems 10–15, Corollaries 16.1, 16.2, 17.1–17.3, the remarks between them and the reading guide (not part of this submission).]*

*Prior work on Theorem 3.* Uniqueness is known when MAX(u) separates the horizons and the virtual masses of the two sides are equal [BM2, Thm 1.9], [BCM, Thm 1.1]; Theorem 3 (b) replaces this analytic hypothesis by a topological one. LeFloch and Rozoy [LR10] announced in 2010, with a one-page outline of a proof,
that a static triple whose maximal level set MAX(u) is a regular surface is SdS or de Sitter (the Nariai triple, whose maximal level set is regular too, is missing from the printed statement). If a complete proof of that announcement exists, it contains the cases of (a) and (b) in which the whole set MAX(u) is a surface; we found none (although [McC, Introduction and §5.9] and [DGSW] cite [LR10] as a uniqueness theorem), [BM2] and
[BCM] (which treat the same situation with the extra hypothesis on masses) do not refer to one, and our proof is independent of [LR10]. In (a) nothing is assumed about MAX(u); we found no earlier theorem of this kind for Λ > 0. Part (c) [not included] localises [Amb, Thm E], where Ric ≥ 0 is assumed on all of M; that theorem does not see SdS, which has Ric ≥ 0 exactly on the cosmological side {r ≥ r₀} of MAX(u).
The analytic core of Theorem 2 is due to Catino–Dameno [CD] (July 2026), who build on Derdziński and LeBrun (their Prop. 4.1 applies to static triples with arbitrary surface gravities);
see §7 for what is and is not new.


*[Omitted from this document: a paragraph on an earlier claimed proof of the general statement, which [McC, Introduction] and [DGSW] report to be incorrect (not used here).]*


*The sources of the problem.* [BCM], where the question is posed, proves uniqueness if MAX(u) separates the horizons and the virtual masses agree; Theorem 3 (b) removes the second condition if the interface is a sphere. A. J. Fang (*On the uniqueness of Kerr–de Sitter spacetimes* [Fang], Introduction) states that a complete equivalent of Israel's theorem for Λ > 0 does not
exist and refers to [BCM]; the theorems of that paper concern Kerr–de Sitter. D. Katona and J. Lucietti (*Uniqueness of the extremal Schwarzschild de Sitter spacetime* [KL]) classify analytic vacuum spacetimes with Λ > 0 that contain a static *extremal* horizon (κ = 0) with maximally symmetric compact cross-sections; here κ_i > 0 by 1.1, so their result does not apply.

*[Omitted from this document: "What remains open", "Why the full question is hard", a numerical remark on cone singularities and a remark on higher dimensions (see Part I, I.3 for what remains open).]*

## 1. Preliminaries

**1.1 Horizons.** On ∂M, ∇²u = 0, so |∇u| is constant on each S_i, and κ_i > 0 (otherwise u would vanish identically,
being a solution of a linear ODE along geodesics leaving S_i). Hence S_i is totally geodesic. Write g = ds² + q_s
near S_i (s = distance), h = ½∂_s q, H = tr h. The tangential part of (0.1) and Δu = −Λu read
∂_s(uh) = u(Ric^{q}+2h²−Hh−Λq) − ∇²_{q}u and ∂_s²u + H∂_su + Δ_q u = −Λu. The formal power series solution of this
system is determined by (q_0, κ_i), and the system is invariant under (s,u) → (−s,−u);
hence q_s is even and u is odd in s to all orders. Consequently:

* G := (u/κ_i)² dθ² + g, θ ∈ ℝ/2πℤ, extends to a smooth metric on (disc) × S_i near S_i, and by (0.1) Ric_G = Λ G;
* a function on M that is smooth and even in s at ∂M (we say **admissible**) is the same thing, near S_i, as a smooth
  θ-invariant function on this 4-manifold, and L v := Δ_G v = u^{-1} div(u∇v), dvol_G = (u/κ_i) dθ dμ.

So θ-invariant elliptic theory on (M, u dμ) is *local* smooth 4-dimensional elliptic theory; since only one period can be
normalised at a time, there is in general no global smooth 4-manifold (the two surface gravities differ), but none is needed.
Also, for admissible v,w,  ∫_M v L w u dμ = −∫_M ⟨∇v,∇w⟩ u dμ, because the boundary terms carry the factor u = 0.
The double of M is a smooth Riemannian manifold in which ∂M is totally geodesic. (All this is well known; a detailed proof of the smoothness of the double, also with a cosmological constant, was given recently by Freitas and Rodrigues [FR, Thm A and §5].)
*Analyticity.* On M°×S¹ the metric u²dθ²+g is Einstein by (0.1), so it is real-analytic in harmonic coordinates. M° = {θ = 0} is a component of the fixed point set of the isometry θ ↦ −θ, and u = |∂_θ|. So g and u are real-analytic in M°; in the same way the metric of the double, and u extended as an odd function, are real-analytic near ∂M.

**1.2 Area identities.** ∫_M: from Δu = −Λu,  Λ∫_M u dμ = Σκ_iA_i. From div(E(∇u)) = ⟨E,∇²u⟩ = u|E|²,
and E(ν,ν) = Λ/3 − K on S_i (Gauss equation, S_i totally geodesic, R = 2Λ), Gauss–Bonnet gives for spherical horizons

    ∫_M u|E|² dμ = Σ_i κ_i ∫_{S_i}(K − Λ/3) = 4π Σκ_i − (Λ/3) Σκ_iA_i .                          (1.1)

**1.3 Topology.** *π₁(M) is finite. If all horizons are 2-spheres, M is orientable.* Let γ:[0,l] → M̃° be a unit-speed minimising geodesic in the
universal cover between interior points (minimisers do not touch the totally geodesic boundary: in the double they would be
tangent to it, hence contained in it). With e₁,e₂ parallel, ⟂ γ′ and η(0)=η(l)=0, summing the second variations in the
directions ηe_i gives ∫(2η′² − η²Ric(γ′,γ′)) ≥ 0. By (0.1) Ric(γ′,γ′) = Λ + (u∘γ)″/u, and with v = (u∘γ)′/u,
−∫η²(u∘γ)″/u = ∫(2ηη′v − η²v²) ≤ ∫η′². So ∫(3η′² − Λη²) ≥ 0; η = sin(πs/l) gives l ≤ π√(3/Λ). Hence M̃ is compact and
π₁(M) is finite. If all horizons are 2-spheres, capping them by balls gives a closed M̂ with the same π₁. If M̂ were non-orientable,
its Euler characteristic 0 = 1 − b₁ + b₂ would give b₁ ≥ 1, contradicting finiteness.


*[Omitted from this document: Sections 2–6 (Theorem 1; not part of this submission).]*

## 7. Proof of Theorem 2

**What is new here.** For a closed oriented 4-manifold with δW⁺ = 0 (e.g. Einstein) whose W⁺ has everywhere simple top eigenvalue,
Catino–Dameno [CD, Thm 1.1–1.2] prove that the metric is conformally Kähler; earlier partial versions are due to Derdziński,
Wu [Wu] and LeBrun [LeB]. The integral over a closed manifold of identity (7.4) below is one half of the key identity in the proof of [CD, Thm 1.2]
(∫[3(1−ρ)(2+ρ)/(2ρ²+2ρ+5)·|∇ω₁|² + 8α(ρ+½)²] = 0 for the metric g̃ = λ₁^{2/3}G): put ρ = δ−½, α = λ₁^{1/3}, and |𝒟|²_{g̃} = 9|∇̃ω̃₁|²/(9+4δ²).
We found (7.4) independently, but they have priority. Their Theorems 1.1–1.2 are stated for closed manifolds, but [CD, Prop. 4.1] also covers incomplete manifolds whose ends have zero capacity. With logarithmic cut-off functions at the horizons (their energy tends to 0 because of the weight u)
it applies to M°×S¹ for arbitrary surface gravities, and it gives the conclusion δ ≡ 0, 𝒟 ≡ 0 of 7.2. So the analytic core of Theorem 2 is contained in [CD]. What we add is the pointwise divergence form (7.4), which makes the cut-off functions unnecessary and which is needed for 7.4 [not included] and 7.5 [not included],
the classification of the static triples (§7.3), the one-sided version (§7.4 [not included]), and the index formula (§7.5 [not included]).

**7.1 Set-up.** Let N⁴ = M°×S¹ with G = u²dθ²+g, Ric_G = ΛG, e₀ = u^{-1}∂_θ. Identify v ∈ TM with the self-dual form
ω_v = e₀^♭∧v^♭ + *₃v^♭, |ω_v|² = 2|v|². For unit X ∈ TM the curvature of the plane e₀∧X is −∇²u(X,X)/u = Λ/3 − E(X,X), so W⁺ω_v = ω_{Wv} with
W := −E. Let λ₁ ≥ λ₂ ≥ λ₃ be the eigenvalues of W; "the smallest eigenvalue of Ric is simple" means λ₁ > λ₂, and then λ₁ > 0. Write

    λ₂ = −λ₁/2 + δλ₁,   λ₃ = −λ₁/2 − δλ₁,   0 ≤ δ < 3/2      (δ < 3/2 ⟺ λ₂ < λ₁).

Let ω₁,ω₂,ω₃ be a local oriented orthogonal eigenframe of Λ⁺ with |ω_i|²=2, J₁J₂ = J₃, ∇ω_i = Σ_jη_ij⊗ω_j, and V_ij := J_iJ_jη_ij^♯ = V_ji
(such smooth frames exist on an open dense set). Put 𝒮 := V₁₂+V₁₃, 𝒟 := V₁₂−V₁₃.

**7.2 The divergence identity.**

    (7.1)  ∇λ_i = Σ_{j≠i}(λ_i−λ_j)V_ij;                              hence  ∇log λ₁ = (3/2)𝒮 − δ𝒟,
    (7.2)  Δ_Gλ₁ = 2Λλ₁ − 6λ₁² + 2Σλ_j² + 2Σ_{j≠1}(λ₁−λ_j)|V_1j|²,
    (7.3)  div_G 𝒮 = 4Λ/3 − 2λ₁ − ½(|𝒮|²−|𝒟|²),
    (7.4)  −div_G(λ₁^{2/3} δ𝒟) = λ₁^{2/3}[ 4δ²λ₁ + (3/4 − δ²/3)|𝒟|² ].

*(7.1)*: δW⁺ = 0 with W⁺ = ½Σλ_iω_i⊗ω_i reads J_k∇λ_k + Σ_j(λ_k−λ_j)J_jη_kj = 0. *(7.2)*: for δW⁺ = 0 and scalar curvature 4Λ, the Weitzenböck formula is
Δ_GW⁺ = 2ΛW⁺ − 6W⁺∘W⁺ + 2|W⁺|²I (Derdziński), and Δλ₁ = ⟨(ΔW⁺)ω₁,ω₁⟩/2 + 2Σ_j(λ₁−λ_j)|η_1j|². *(7.3)*: the curvature of Λ⁺ of an Einstein metric is
dη₁₂ − η₁₃∧η₃₂ = −(λ₃+Λ/3)ω₃, dη₁₃ − η₁₂∧η₂₃ = (λ₂+Λ/3)ω₂; since V₁₂ = J₃η₁₂, V₁₃ = −J₂η₁₃,
div V₁₂ = −⟨dη₁₂,ω₃⟩ + ⟨J₁η₁₂,η₃₁⟩ + ⟨J₂η₁₂,η₃₂⟩, similarly for V₁₃, and in the sum everything cancels except
2(λ₂+λ₃+2Λ/3) − 2⟨J₁η₁₂,η₁₃⟩ = 4Λ/3 − 2λ₁ − 2⟨V₁₂,V₁₃⟩. *(7.4)*: write (7.2) as
Δlog λ₁ = 2Λ − 3λ₁ + 4δ²λ₁ − ¾|𝒮|² + (3/2)|𝒟|² + δ⟨𝒮,𝒟⟩ − δ²|𝒟|², compare with the divergence of (7.1) computed with (7.3), and use (7.1) once more to
differentiate λ₁^{2/3}. (All four identities, including signs, are checked exactly on Kasner-type metrics and numerically on generic static
metrics by `code/check_kasner.py`, `code/check_identities.py`.)

Where λ₁ is simple, ω₁ is smooth up to sign, and so are 𝒮 (it depends only on ±ω₁) and |𝒟|² = |∇ω₁|² − |𝒮|²; by (7.1) λ₁δ𝒟 = (3/2)λ₁𝒮 − ∇λ₁ is smooth
too. So 𝒱 := λ₁^{2/3}δ𝒟 is a smooth θ-invariant vector field on N, and by 1.1 it is smooth up to the horizons (in the local smooth
4-manifolds there), and (7.4) holds everywhere. For θ-invariant 𝒱, div_G𝒱 = u^{-1}div_g(u𝒱^{TM}). Therefore

    0 = −∫_M div_g(u𝒱^{TM})dμ = ∫_M u λ₁^{2/3}[4δ²λ₁ + (3/4−δ²/3)|𝒟|²]dμ,

the boundary term being zero because u = 0 on ∂M — for arbitrary surface gravities. As δ < 3/2, the integrand is ≥ 0, so δ ≡ 0 and 𝒟 ≡ 0.

**7.3 Classification.** Now ∇log λ₁ = (3/2)𝒮, V₁₂ = V₁₃ = 𝒮/2 and for h := χ²G, χ := λ₁^{1/3}, the form χ²ω₁ is h-parallel (Derdziński [Der,
Prop. 5]): the connection forms of Λ⁺ for h are η₁₂ + J₃∇log χ and η₁₃ − J₂∇log χ, so V₁₂ and V₁₃ are replaced by V₁ⱼ − ∇log χ = 𝒮/2 − ⅓∇log λ₁ = 0. Let n be the (local) unit eigenvector field of W for λ₁. The isometry
θ → −θ of G exchanges Λ⁺ and Λ⁻, so also χ²(e₀^♭∧n^♭ − *₃n^♭) is h-parallel. Hence χ²e₀^♭∧n^♭ and χ²*₃n^♭ are parallel, and h is locally a product of
two surfaces. The first contains the Killing field ∂_θ, so with dψ = uχ²n^♭ and P := |∂_θ|_h² = u²χ²,

    h = (P(ψ)dθ² + dψ²/P(ψ)) ⊕ γ,        g = χ^{-2}(dψ²/P + γ),       γ a metric on the leaves of n^⊥.             (7.5)

For a Kähler metric W⁺ has eigenvalue s_h/6 on the Kähler form; here this eigenvalue is λ₁/χ² = χ. So χ = (2K_γ − P″)/6 = α(ψ)+β, with
α = −P″/6 and β = K_γ/3 a function on the leaf space. The trace-free part of Ric_G = Ric_h + 2χ^{-1}∇²_hχ + (…)h vanishes; on the leaves this says
(∇²_γβ)₀ = 0, and on the first factor α″ = 0.

*β is constant.* Each horizon S_i is a leaf (E(ν,·) ∥ ν there, and W is rotation-invariant about ν at S_i, so that ν spans the simple eigenspace),
(S_i, γ) is a 2-sphere with K_γ = 3β and ∇β is a conformal vector field. The Kazdan–Warner identity ∫_{S_i}⟨∇K_γ,X⟩dA_γ = 0 for conformal X, with
X = ∇β, gives ∫|∇β|² = 0.

So near S_i, K_γ is a positive constant and χ = α(ψ)+β is an affine function of ψ. If α′ ≠ 0, r := 1/χ (up to a factor) brings (7.5) to the form
g = dr²/V + r²g_{S²}, u² ∝ V, and R = 2Λ, that is (rV)′ = 1−Λr², gives V = 1−2m/r−Λr²/3; if α′ = 0 we get Nariai. On this metric W = −E has the
eigenvalues 2m/r³, −m/r³, −m/r³; as the largest one is simple, m = λ₁r³/2 > 0. As V > 0 somewhere, 0 < m < 1/(3√Λ).


*[Omitted from this document: a parenthetical remark that the classification also follows from a theorem in the literature on locally conformally flat static triples (not used; the text gives a direct argument).]*


*Globalisation.* Let 𝓜 be the closed SdS (or Nariai) region between the two horizons. The local isometry from a neighbourhood of a horizon of 𝓜 to a
neighbourhood of S_i given by the normal exponential map extends along normal geodesics to all of 𝓜: both metrics are analytic in the interior and M is compact, and u∘F is a
multiple of the SdS potential, so F maps the interior to M° and the second horizon to a horizon. A local isometry between compact manifolds that respects
the boundaries is a covering, so M = 𝓜/Γ. Γ acts freely. For SdS κ_b ≠ κ_c, so Γ preserves each horizon and acts freely on it by isometries; since the
horizons of M are spheres, Γ = 1. For Nariai the same holds for the subgroup preserving each horizon, so |Γ| ≤ 2 and a non-trivial element is
(s,ω) ↦ (π/√Λ − s, Aω), A ∈ O(3), A² = 1, free only if A = −1. ∎

*[Omitted from this document: 7.4 (one side suffices) and Remark 7.1 (not used for the claimed results).]*

**Remark 7.2 (one round horizon suffices).** *If all horizons are 2-spheres and the Gauss curvature K is constant on one horizon S, then (M,g,u) is SdS, Nariai, the quotient of Nariai, or the de Sitter hemisphere* (any number of horizons). Indeed, by 1.1 the expansion of (g,u) at S is determined by the metric of S and by κ, and
the metric u²dθ²+g is Einstein, hence real-analytic, near S. So near S the triple is the Kottler solution with a horizon of curvature K: V = 1−2m/r−Λr²/3 with V(r_h) = 0, r_h = K^{-1/2}, if K ≠ Λ, and Nariai if K = Λ. If m < 0, then V is positive and decreasing on (0,r_h); so u > 0 along the geodesics orthogonal to S, they stay in M°, and after a finite length they reach r = 0, where |E| = √6|m|/r³ → ∞. This is impossible because M is compact.
If m = 0, E ≡ 0, and M is the hemisphere (follow the geodesics orthogonal to S; they meet in one point). If m > 0, the last paragraph of 7.3 applies. So a counterexample in PC-003935 has two horizons of non-constant curvature (by Corollary 9.1 they are not even surfaces of revolution). (For simply connected M and K ≥ Λ/3 this also follows from a theorem of LeFloch and Rozoy [LR26a, Theorem 8.2]: the metric of one horizon determines the triple up to scaling u; they mention the case of a round black-hole horizon at the end of their §8. For Λ = 0, Rácz [Rác, part II, §7] shows that near a round bifurcation surface a static vacuum black hole is Schwarzschild.)

*[Omitted from this document: 7.5, the index formula (Proposition 7.5; not part of this submission).]*

## 8. Proof of Theorem 3

In this section Λ = 3 and max u = 1. So E = Ric − 2g, ∇²u = u(E − g), Δu = −3u, and with W := −E (eigenvalues λ₁ ≥ λ₂ ≥ λ₃)

    ∇|∇u|² = −2u( W∇u + ∇u ),      div(W∇u) = −u|E|².                                              (8.1)

All horizons are 2-spheres, so M is orientable (see 1.3).

**What is new here.** The gradient estimate 8.3 and its consequences 8.4 (i)–(iv) are due to Borghini–Mazzieri [BM2] and Borghini–Chruściel–Mazzieri [BCM], the first assertion κ_N > 1 of 8.3 is [BM1, Thm 2.2]; the short proof of 8.3
given here (no conformal metric, no reverse Łojasiewicz inequality) seems to be new, and it makes this section self-contained. New are parts (a), (c) [not included], (d) [not included] of Theorem 3 and, in part (b), the absence of
any hypothesis on virtual masses or on the types of the horizons.

**Plan of the proof of (a) and (b).** In a component N of M∖MAX(u) the function |∇u| is bounded by the same function of u as in the SdS (or Nariai) triple with the same value of the largest κ_i/max u (8.3). For the two-dimensional part of MAX(u) this gives a bound for the mean curvature on the side of N and, if N contains only one horizon, a bound for the area (8.4).
If MAX(u) separates the two horizons and the interface is a sphere, these bounds for both sides and the Gauss–Bonnet theorem on the interface leave only the case of equality; this is (b) (8.5). If ∇²u has at least two negative eigenvalues at all critical points in N, then by Morse theory N contains only one horizon and the interface is a sphere, and (b) applies; this is (a) (8.6).

**8.1 The set MAX(u) and the components of its complement.** Let p ∈ MAX(u). Then −∇²u(p) = diag(a₁,a₂,a₃) with a_i ≥ 0 and Σa_i = 3, so W(p) has the eigenvalues a_i − 1. Hence

    λ₁ ≤ 2 on MAX(u), with equality at p if and only if ∇²u(p) has rank one.                         (8.2)

Let e₁ be a direction with ∇²u(e₁,e₁) < 0. Near p the set Z := {∂₁u = 0} is a real-analytic surface which contains all critical points of u, and u = 1 − q on Z with q ≥ 0 analytic. Either q ≡ 0 near p; then MAX(u) = Z
is a surface near p. Or {q = 0} is a proper analytic subset of Z, so that MAX(u) has dimension ≤ 1 near p, and p has arbitrarily small neighbourhoods O with O∖MAX(u) connected. Let MAX₂ and MAX₁ be the sets of points of the first and second kind.
MAX₂ is open in MAX(u). It is also closed: if points of MAX₂ converge to p, then q vanishes on an open subset of Z, hence identically near p. So **MAX(u) is the disjoint union of a closed (not necessarily connected) real-analytic surface MAX₂ and a compact analytic set MAX₁
of dimension ≤ 1.** On MAX₂ we have ∇²u = −3ν⊗ν, hence Ric = 3(g − ν⊗ν), and the Gauss equation (R = 6) reads

    K = 3 + H²/4 − ½|Å|²      on MAX₂.                                                               (8.3)

(This structure is also contained in [BCM, §3].) *Every component N of M∖MAX(u) contains a horizon*: otherwise the superharmonic function u would attain its minimum over N̄ on ∂N ⊂ MAX(u), so u ≥ 1 in N.

**8.2 Comparison functions.** For b > 0 and 0 ≤ u ≤ 1 let y = y_b(u) be the solution of

    (y−1)²(y+2)/y = b(1−u²),    i.e.  y² + 2/y = 3u² + (3+b)(1−u²),                                  (8.4)

with y ≥ 1 (*outer branch*) or 0 < y ≤ 1 (*inner branch*), and put

    p_b(u) := (y − y^{-2})²/b,      q_b(u) := 2/y³,      D_b := p_b(u) − |∇u|².                        (8.5)

For b = 0 put y ≡ 1, y′ := 0, p_0 := 3(1−u²), q_0 := 2. These are the quantities of the models: for SdS of mass m put r₀ = m^{1/3} (the radius where V is maximal), b = r₀^{-2} − 3 and u = (V/V(r₀))^{1/2}; then y = r/r₀, |∇u|² = p_b(u), and W has the
eigenvalues q_b, −q_b/2, −q_b/2; outer and inner branch are the two sides of {r = r₀}. b = 0 is Nariai. With ′ = d/du,

    p_b = (1−u²)k(y),   k(y) := (y²+y+1)²/(y³(y+2)),   k decreases strictly from ∞ to 1 on (0,∞), k(1) = 3;            (8.6)
    p_b′ = −2u(1+q_b),    y′ = −b u y²/(y³−1),    3u q_b² = 6u q_b − 2q_b′p_b.                                            (8.7)

So q_b′ > 0 on the outer and q_b′ < 0 on the inner branch (b > 0, 0 < u < 1). By (8.1) and (8.7)

    ∇D_b = 2u( W∇u − q_b∇u ).                                                                                (8.8)

Divide by u and take the divergence: div(u^{-1}∇D_b) = −2u|E|² − 2q_b′|∇u|² + 6u q_b. Where ∇u ≠ 0, let n := ∇u/|∇u| and t := ⟨∇D_b,∇u⟩; then W(n,n) = q_b + t/(2u|∇u|²), and |E|² ≥ (3/2)W(n,n)² because E is trace-free. With |∇u|² = p_b − D_b and (8.7),

    div(u^{-1}∇D_b) + 3q_b t/|∇u|² + (3/4) t²/(u|∇u|⁴) − 2q_b′ D_b ≤ 0        where u > 0, ∇u ≠ 0.                      (8.9)

(All formulas of 8.2 and the expansion (8.11) are checked in `code/check_regions.py`, symbolically and on generic static metrics.)

**8.3 Proposition (gradient estimate, [BM2, BCM]).** *Let (M,g,u) not be the de Sitter hemisphere, let N be a component of M∖MAX(u) and κ_N the largest surface gravity of the horizons in N. Then κ_N > 1. Let y_N be the solution of k(y_N) = κ_N² and
b := (y_N−1)²(y_N+2)/y_N; use the outer branch if y_N > 1, the inner branch if y_N < 1. Then D_b ≥ 0 in N.*

*Proof.* *κ_N > 1.* The function P := |∇u|² + u² satisfies ΔP − ⟨∇log u,∇P⟩ = 2u²|E|² ≥ 0 (Bochner). Suppose κ_N ≤ 1. Then P ≤ 1 on ∂N, hence in N. Let p ∈ N̄ ∩ MAX(u). If p ∈ MAX₂ and s is the distance to MAX₂, then |∇u|² = 9s² + O(s³) and 1 − u² = 3s² + O(s³), so P > 1 near p, a contradiction. If p ∈ MAX₁,
then P ≤ 1 = P(p) in a full neighbourhood O of p (O∖MAX(u) is connected and meets N), so P ≡ 1 and E ≡ 0 in O by the strong maximum principle, and in M by analyticity. Then g has constant curvature 1, ∇²u = −ug, and u = cos(d(p,·)) along the geodesics from p; so exp_p is a local isometry from the closed hemisphere onto M, and it is injective because u = 1 only at the centre. So M is the hemisphere, which was excluded.

*D_b ≥ 0.* On MAX(u) we have D_b = 0; at a horizon S ⊂ N, D_b = p_b(0) − κ_S² = κ_N² − κ_S² ≥ 0. At points where D_b < 0 we have |∇u|² > p_b(u) ≥ 0, so (8.9) is available there.

*Outer branch.* A negative minimum of D_b would be attained at some x ∈ N with u(x) > 0. There ∇D_b = 0, ΔD_b ≥ 0, and (8.9) gives −2q_b′D_b ≤ 0, although q_b′ > 0 > D_b. 

*Inner branch.* Put ζ := 2p_b − u p_b′ = 2p_b + 2u²(1+q_b), a positive continuous function on [0,1]. (ζ is the derivative at c = 1 of c²p_b(u/c), that is, of the comparison function for u rescaled.) One computes ζ′ = 2u²q_b′ and

    (ζ′/u)′p_b − 3(1−q_b)ζ′ − 2q_b′ζ = 0,      ζ(ζ′/u)′ − (3/4)ζ′²/u = −12uQ/(y⁶(1−y³)³),                                          (8.10)
    Q := 4(1−y³)⁴ + 2(1−y³)²(7y³+2)X + (1+7y³+10y⁶)X²,    X := b u² y.

Suppose Θ := D_b/ζ has a negative minimum, attained at x ∈ N, u(x) > 0. There ∇D_b = Θζ′∇u and ΔΘ ≥ 0, so div(u^{-1}∇D_b) ≥ Θ div(u^{-1}ζ′∇u) = Θ[(ζ′/u)′|∇u|² − 3ζ′] with |∇u|² = p_b − Θζ. Insert this in (8.9) and divide by Θ < 0:

    [(ζ′/u)′p_b − 3(1−q_b)ζ′ − 2q_b′ζ] + |Θ|[ζ(ζ′/u)′ − (3/4)ζ′²/u] ≥ 0 .

By (8.10) the first bracket is 0 and the second is negative, a contradiction.

*y_N = 1.* For every b > 0 the inner branch has p_b(0) = k(y_b(0)) > 3 = κ_N², so the proof just given shows D_b ≥ 0; let b → 0. ∎

**8.4 Proposition (consequences).** *Let N and b be as in 8.3; put σ := 1, −1, 0 if y_N > 1, y_N < 1, y_N = 1. Let |∂₂N| be the total area of the local sides of MAX₂ that belong to N.*

*(i) K ≥ (3+b)/y_N² on every horizon S ⊂ N with κ_S = κ_N. (ii) On the sides of MAX₂ that belong to N the mean curvature with respect to the normal pointing into N satisfies H ≥ 2σ√b.
(iii) |∂₂N| ≤ y_N^{-2} Σ_{S⊂N}|S|, with equality only if D_b ≡ 0 in N. (iv) If N contains only one horizon, then |∂₂N| ≤ 4π/(3+b), with equality only if D_b ≡ 0 in N.
(v) If D_b ≡ 0 in N, then (M,g,u) is SdS, Nariai or the quotient of Nariai by (s,ω) ↦ (π/√Λ−s,−ω).*

*Proof.* (i) Near S, u = κ_Ss + O(s³), and (8.8) gives D_b = κ_S²s²(W(ν,ν) − q_b(0)) + O(s³). As D_b ≥ 0 and W(ν,ν) = K − 1 (see 1.2), K ≥ 1 + 2/y_N³, which is (3+b)/y_N² by (8.4) with u = 0.
(ii) Let s be the distance to MAX₂ in N. From Δu = −3u, u = 1 − (3/2)s² + (H/2)s³ + O(s⁴), so |∇u|² = 9s² − 9Hs³ + O(s⁴), and y = 1 + σ√b s + O(s²), so

    D_b = 6(H − 2σ√b)s³ + O(s⁴).                                                                                                (8.11)

(iii) Let Φ := 1/(y²√p_b) (0 ≤ u < 1). Then Φ′ = 3uΦ/p_b > 0 for u > 0, hence div(Φ∇u) = Φ′|∇u|² − 3uΦ = −Φ′D_b ≤ 0. The field Φ∇u is bounded, |Φ∇u| ≤ y^{-2}. Integrate over N. The outward flux through a horizon S is −κ_S|S|/(y_N²κ_N) ≥ −|S|/y_N²; the flux through surfaces
converging to the sides of MAX₂ converges to |∂₂N|, because Φ|∇u| → 1 there. MAX₁ does not contribute: it is a finite union of points and analytic arcs of finite length, so there are cut-off functions η, zero near MAX₁, with ∫|∇η|dμ → 0, and the field is bounded. So |∂₂N| − y_N^{-2}Σ|S| ≤ −∫_NΦ′D_b dμ ≤ 0.
(iv) By (i), Gauss–Bonnet and (iii), 4π ≥ (3+b)|S|/y_N² ≥ (3+b)|∂₂N|.
(v) Now |∇u|² = p_b(u) > 0 in N and W∇u = q_b∇u by (8.8). Since |∇u| is a function of u, the integral curves of n = ∇u/|∇u| are geodesics, and u is a function of the arc length s along them, which solves the same equation u_s = √p_b(u) as in the model. The mean curvature H of the level surfaces, given by
−3u = Δu = ∂_s|∇u| + H|∇u|, is the same function of s as in the model. In the Riccati equation ∂_sH = −½H² − |Å|² − Ric(n,n) we have Ric(n,n) = 2 − q_b as in the model, where Å = 0. So Å = 0 and g = ds² + ρ(s)²ĝ with a fixed metric ĝ; the Gauss equation K = 3 − Ric(n,n) + H²/4
shows that ĝ has the same constant positive curvature as in the model. So near a horizon in N, g is isometric to SdS (b > 0) or Nariai (b = 0), and the last paragraph of 7.3 applies. ∎

**8.5 Proof of (b).** Let S₁, S₂ be the horizons and N₁ ∋ S₁, N₂ ∋ S₂ the components of M∖MAX(u) containing them; by 8.1 there are no others. As MAX(u) has empty interior, M = N̄₁ ∪ N̄₂, and since M is connected, Σ := N̄₁ ∩ N̄₂ ≠ ∅. A point of MAX₁ lies in only one of N̄₁, N̄₂. So Σ ⊂ MAX₂, and
near a point of Σ one side of MAX₂ belongs to N₁ and the other one to N₂. Hence Σ is a union of components of MAX₂, two-sided, and orientable because M is. If Σ had two components Σ₁, Σ₂, a loop going from Σ₁ to Σ₂ in N₁ and back in N₂ would cross Σ₁ exactly once, and the crossing number with Σ₁
would be a non-zero homomorphism π₁(M) → ℤ, contradicting 1.3. So Σ is connected.

Let Σ be a sphere. Let b_i, σ_i belong to N_i, and let H be the mean curvature of Σ with respect to the normal pointing into N₁. By 8.4 (ii) for N₁ and N₂,

    2σ₁√b₁ ≤ H ≤ −2σ₂√b₂ ,      so   H²/4 ≤ max(b₁,b₂) =: b_j .                                                                       (8.12)

By (8.3), Gauss–Bonnet and 8.4 (iv) for N_j, which contains only one horizon,

    4π = ∫_Σ K dA ≤ (3+b_j)|Σ| ≤ (3+b_j)|∂₂N_j| ≤ 4π .

So equality holds in 8.4 (iv) for N_j, and 8.4 (v) shows that M is SdS or Nariai (the quotient of Nariai has only one horizon). ∎

*If MAX(u) contains a 2-sphere F, we are in this situation.* By 8.1 F is a component of MAX₂. It is two-sided, because M is orientable, and it separates M into two parts, because π₁(M) is finite. Each part contains a component of M∖MAX(u), hence a horizon (8.1). So F separates S₁ from S₂, and N₁, N₂ lie on different sides of F. Near a point of F, MAX(u) = F, so both local sides of F belong to components of M∖MAX(u); as N₁ and N₂ are the only components, one local side belongs to N₁ and the other one to N₂. So F ⊂ N̄₁∩N̄₂ = Σ, and as Σ is connected, F = Σ.

*[Omitted from this document: Remark 8.1 (an interface of genus ≥ 1) and the remark after it (not used for the claimed results).]*

**8.6 Proof of (a).** ∇²u = u(Ric − 3g). If ∇²u(p) has at most one negative eigenvalue, then the two larger eigenvalues of Ric_p are ≥ 3, and since the trace is 6, the smallest one is ≤ 0. So the property in (a) holds if Ric_p > 0 at all critical points in N.

u is real-analytic in M° and has no critical points near ∂M; so its critical set is a compact analytic set, which has finitely many components, and u is constant on each of them. Thus u has only finitely many critical values. Choose η > 0 such that there are none in [1−2η,1), and put N_t := N ∩ {u ≤ t}. N_t is compact, because {u ≤ t} is compact and disjoint from MAX(u).
For t ∈ [1−2η,1) the sets N_t are compact manifolds with boundary (N∩∂M) ∪ (N∩{u = t}), diffeomorphic to each other by the flow of ∇u/|∇u|², and they exhaust N; so N_t is connected.
On the compact set 𝒦 of critical points in N, ∇²u has at least two eigenvalues < −c < 0. So there is a Morse function ũ, C²-close to u and equal to u near ∂M and on {u ≥ 1−2η}, all of whose critical points in N_t have index (= number of negative eigenvalues of the Hessian) at least two.
Therefore N_t arises from (N∩∂M)×[0,1] by attaching handles of index 2 and 3 to the upper boundary. Attaching such a handle does not change the number of components; so N contains exactly one horizon, S₁ say. A 2-handle is attached along a circle; it replaces a component of the upper boundary which is a sphere by two spheres.
A 3-handle removes a sphere. So all components of N∩{u = t} are spheres.

The other horizon S₂ is not in N. So MAX(u) separates S₁ from S₂ and 8.5 applies, with N₁ = N. For t close to 1 the part of {u = t} near Σ on the side of N is a graph over Σ (by the expansion of u in 8.4 (ii)), hence diffeomorphic to Σ, and it is a component of N∩{u = t}. So Σ is a sphere, and (b) finishes the proof. ∎

*If every critical point of u in N is a local maximum, there is no critical point in N.* Let A be a component of the critical set in N and u = c on A. All points of A are local maxima, so u ≤ c in a neighbourhood O of A. Hence every point of O with u = c is a local maximum too, so it is critical, and if O is small enough it belongs to A. Thus u < c in O∖A, A is asymptotically stable for the
flow of ∇u, and its basin of attraction is open. The same holds for MAX(u). A trajectory of ∇u in N stays away from ∂M, and its limit set is a connected set of critical points; so the connected set N is the disjoint union of the basins of the finitely many sets A and of MAX(u), intersected with N. All of them are open and that of MAX(u) is not empty, so there is no A.

*[Omitted from this document: the remarks after the proof of (a), 8.7 and 8.8 (proofs of (c) and (d)) and 8.9 (proof of Corollary 3.1) (not part of this submission); Sections 9–13 (not part of this submission).]*

## 14. Triples with infinitely many isometries

**Theorem 9.** *Let (M,g,u) be a static triple whose horizons S₁,…,S_n, n ≥ 1, are 2-spheres, and let the isometry group of (M,g) be infinite. Then one of the following holds.*

*(i) (M,g,u) is SdS, Nariai, the quotient of Nariai named in Theorem 2, or the de Sitter hemisphere.*
*(ii) M is simply connected, n ≥ 3, and MAX(u) is one circle.*
*(iii) π₁(M) is cyclic of order m ≥ 2 with mn ≥ 3, MAX(u) is one circle, and κ_i > √Λ max u for every i.*

*So a static triple with exactly two horizons, both 2-spheres, with infinite isometry group and κ_i ≤ √Λ max u for at least one i is SdS or Nariai. In particular, the answer to the question of PC-003935 is positive for all triples with infinite isometry group. The isometry group is infinite as soon as an open piece of one horizon is isometric to a piece of a surface of revolution (Proposition 14.2).*

*What is known, and what is new.* For M ≅ S²×[0,1] with the standard rotation the classification is Tian's theorem [Tian] (without a hypothesis on the types of the horizons). If M is simply connected, n ≤ 2 and all surface gravities are equal, it is contained in the uniqueness theorems for toric Einstein metrics which Li and Sun [LiSun, §7] and Broder and Lafuente [BrL] proved
independently of each other. From these papers we take the use of the orbit space and most of 14.2–14.5: (14.1)–(14.5) are in [Tian, §§2, 3 and App. B] and, for toric Einstein metrics, in [LiSun, (7.10)–(7.16)]; (14.6) is [LiSun, (7.19)] in our notation; e > 0 and ρ ≤ 1 are [LiSun, Prop. 7.8, Lemma 7.9] and [Tian, Props. 3.3, 3.6]; and 14.5 is the argument of [LiSun, (7.20)] and
[Tian, Prop. 3.8]. We repeat the short proofs, because in [Tian] the orbit space is a rectangle, and in [LiSun] and [BrL] the 4-manifold is smooth, closed and simply connected, whereas here it is an orbifold with sides of arbitrary surface gravities. New is that nothing is assumed about the topology of M; the new ingredients are the count of the critical points of |J| and u in 14.6 and the functions Π in (14.7) and Π′ in 14.7,
which give the lower bound κ_i > √Λ max u in case (iii) and the set MAX(u) in case (ii). (For the function u|J| alone, the critical points are determined in [Oz, Cor. 5.2] and [BrL, §7]; in one family of perturbative solutions with three horizons the critical set of u, one circle and three saddle points on the axis, was found in [LR26a, §7].) So part (B) of the open question in Section 0 [not included] has a positive answer for triples with infinite isometry group. By Theorem 5 [not included] this is not vacuous: the triples there are axisymmetric and belong to (iii). In case (ii) there is no uniqueness [McC].

*Plan of the proof.* (1) The isometry group contains a circle; let J be its Killing field. Then u is invariant and J is orthogonal to surfaces. The orbit space N = M/S¹ is a surface; its boundary consists of n horizon sides (u = 0) and of axis sides (J = 0), which meet at 2n right angles, and exceptional orbits are cone points of N (14.1, 14.3).
(2) On N, (0.1) is a system in which u and v := |J| play symmetric roles. The maximum principle gives e := Λ/3−K > 0 for the curvature K of N, except for the hemisphere, and ρ ≤ 1 for a second quantity ρ; if ρ ≡ 1, the smallest eigenvalue of Ric is simple and Theorem 2 applies (14.2, 14.4).
(3) Hence Δlog e ≥ 3K, and the Gauss–Bonnet theorem gives χ(N) − Σ_j(1−1/m_j) ≤ n/2 for the orders m_j of the cone points, with equality only if ρ ≡ 1 (14.5). (4) In the interior of N all critical points of u and of v are non-degenerate maxima. By the theorem of Poincaré and Hopf N is a disc with at most one cone point. So for n = 2 either ρ ≡ 1, or there is exactly one cone point, and then M is not simply connected (14.6).
(5) In the last case the cone point o is the only critical point of v in the interior, and MAX(u) is the orbit over o. The function Π := |∇u|²+(Λ−2K)u² decreases along ∇v, is equal to κ_i² on S_i and to Λ(max u)² at o. This implies κ_i² > Λ(max u)² for every i (14.7), which is excluded if one horizon has κ_i ≤ √Λ max u.

**14.1 The circle action and the orbit space.** The isometry group of (M,g) is a compact Lie group (a closed subgroup of the isometry group of the double). As it is infinite, it contains a circle group. So S¹ = ℝ/2πℤ acts effectively on M by isometries; let J be the Killing field which generates the action. It is tangent to ∂M.

*u is invariant.* For f ∈ S¹ the function u∘f is positive in M°, vanishes on ∂M and satisfies Δ(u∘f) = −Λu∘f. As the first Dirichlet eigenvalue is simple, u∘f = cu, and c = 1 because the maxima agree.

*Fixed points.* An isometry of M which fixes S_i pointwise is the identity, because M is connected. So S¹ acts effectively on each S_i, with exactly two fixed points, the *poles* of S_i (the zeros of J on a sphere have index 1), and freely on the rest of S_i: an element of S¹ which fixes another point x ∈ S_i fixes also J(x) and preserves the orientation of S_i, so it is the identity on T_xS_i, hence on S_i. M is orientable by 1.3; we fix an orientation. The action preserves it. At a fixed point it rotates a plane and fixes the orthogonal line; hence F := {J = 0} consists of
geodesics, and since the action is effective, |J| = dist(·,F) + O(dist³). F meets ∂M orthogonally, exactly in the poles. If x ∉ F, the isotropy group of x is finite and acts faithfully and by rotations on the plane J(x)^⊥; so it is cyclic. If its order m is ≥ 2, the orbit is called *exceptional of order m*; exceptional orbits are isolated and lie in M°.

*J is orthogonal to surfaces.* Write ⟨∇_XJ,Y⟩ = vol(X,Y,a) with a vector field a (a is one half of the curl of J). The identity div∇J = −Ric(J) reads curl a = Ric(J), and from ℒ_Ja = 0 we get ∇⟨J,a⟩ = J×curl a = J×Ric(J). As J preserves u, uRic(J) = ∇_J∇u + ΛuJ = a×∇u + ΛuJ. So u∇⟨J,a⟩ = J×(a×∇u) = −⟨J,a⟩∇u, that is, u⟨J,a⟩ is constant, and it is 0 on ∂M.
Hence ⟨J,a⟩ = 0, that is J^♭∧dJ^♭ = 0, and outside F ∪ {exceptional orbits} the metric is locally g = h + |J|²dφ² with J = ∂_φ.

*The orbit space.* N := M/S¹ is a compact connected surface with boundary; |N| denotes the topological surface. It is orientable, because M is and the action preserves the orientation, and h is a Riemannian metric on it, except that near an exceptional orbit of order m it is the quotient of a disc with a smooth metric by a group of m rotations; we call the image o of such an orbit a *cone point* of order m, and we call functions and tensors near o smooth if they are smooth on
this disc. The boundary of |N| consists of the image of F and of the n arcs c_i := S_i/S¹ (*horizon sides*), each of which joins the two poles of S_i. Let N° be N without its boundary (the cone points belong to N°).

**14.2 Equations on N.** On N put v := |J|, p := ∇log u, q := ∇log v, and let K be the Gauss curvature of h (in 14.2–14.7 and in Proposition 14.1 [not included] K always has this meaning; elsewhere K is the curvature of a horizon). From now on ∇, Δ, |·| refer to h. For the metric h+v²dφ² we have Ric = Kh − ∇²v/v on TN, Ric(J,J) = −vΔv, ∇²u(J,J) = uv²⟨p,q⟩. So (0.1) says

    ∇²u = uA ,   ∇²v = vC ,   A = ½(K−Λ)h + B ,   C = ½(K−Λ)h − B ,   tr B = 0 ,   K = −⟨p,q⟩ .                    (14.1)

Put e := Λ/3 − K. Then E = Ric − (2Λ/3)g is given by

    E(J,J) = e v² ,     E(J,·) = 0 on TN ,     E|_{TN} = A + (Λ/3)h = B − (e/2)h .                                     (14.2)

Let b := (|B|²/2)^{1/2}, so that ±b are the eigenvalues of B, and P := p+q = ∇log(uv), Q := q−p = ∇log(v/u); so |Q|² − |P|² = 4K. Since ∇p = A − p⊗p and ∇q = C − q⊗q, we get ∇K = −Aq − Cp − KP. This is the first of the equations

    ∇e = −(3/2)eP + BQ ,             div B = ¾eQ − ½BP .                                                               (14.3)

For the second one, insert (14.1) into div∇²w = ∇Δw + K∇w: for w = u this gives div B = ½∇K + ½(3K−Λ)p − Bp, for w = v it gives −div B = ½∇K + ½(3K−Λ)q + Bq; take half of the difference. The divergence of the first equation, computed with the second one and with div P = 2(K−Λ) − ½(|P|²+|Q|²), ∇Q = −2B − q⊗q + p⊗p, is

    Δe + 3⟨P,∇e⟩ = 4Λe − 3e² − 4b² .                                                                                   (14.4)

Where e > 0 put ρ := 2b/(3e) and Y := Λ + ¾|P|². Then, by (14.4) and (14.3),

    Δlog e = 3K + 3(1−ρ²)Y ,                                                                                            (14.5)
    Δlog ρ + (3e/(2b²))⟨BQ,∇log ρ⟩ = (1−ρ^{-2})[ e + ⅓(9ρ²−1)Y ]          where also b > 0.                          (14.6)

*Proof of (14.6).* In a local conformal coordinate z let h = e^{2f}|dz|², B = Re(β dz²), and write w_z = ∂_zw for functions and P_z, Q_z for the components of the 1-forms P, Q. (14.3) reads e_z̄ = −(3/2)eP_z̄ + e^{−2f}β̄Q_z and β_z̄ = ¾e^{2f}eQ_z − ½βP_z̄. With β = b e^{2f+iϑ} and σ := e^{−iϑ}Q_z this is

    (log e)_z̄ = (3/2)(ρσ − P_z̄) ,        (log β)_z̄ = σ/(2ρ) − ½P_z̄ .

Apply ∂_z to both, take real parts and eliminate Re σ_z. Since log b = Re log β − 2f, Δf = −K, div P = −2Λ − |P|², the result is

    Δlog b = 2K − ½div P + (1/(3ρ²))[ Δlog e + (3/2)div P ] − 4e^{−2f}ρ^{-1}Re(σ(log ρ)_z) ,

the last term is −(3e/(2b²))⟨BQ,∇log ρ⟩, and with (14.5) we get (14.6). ∎

*The new identity.* Let

    Π := |∇u|² + (Λ−2K)u² = |∇u|² + (Λ/3+2e)u² ;        then        ∇Π = 2u²(A+K)q ,     A+K := A+Kh = −(3/2)e h + B .  (14.7)

Indeed ½u^{-2}∇Π = Ap + (Λ−2K)p − ∇K = (A+C)p + (Λ−2K)p + Aq + K(p+q), and A+C = (K−Λ)h. So if e > 0 and ρ < 1,

    ⟨∇Π,∇v⟩ = 2u²v⟨(A+K)q,q⟩ < 0        at all points of N° where ∇v ≠ 0 .                                              (14.8)

(For SdS, Π = Λ/3 + 2m/r³ − 2mΛ/r − 3m²/r⁴, dΠ/dr = −(6m/r⁴)V, and |J| = r sinθ.) The formulas (14.1) and (14.3)–(14.7) were also checked in exact arithmetic on power-series solutions of (14.1) without further symmetry (`code/check_axisymmetric.py`).

*Geometric meaning (not used in the proof).* −Π is the Gauss curvature of the metric u^{-2}h on N, because this curvature is u²(K+Δlog u) = u²(2K−Λ) − |∇u|² by (14.1). The metric u^{-2}h is induced by the optical metric u^{-2}g of the static space-time on the surfaces orthogonal to J, which are totally geodesic for it; at a horizon its curvature tends to −κ_i². So 14.7 says that in case (iii) this curvature is largest at the exceptional orbit, where it is −Λ(max u)². (For every static triple the optical metric has the curvature −( |∇u|² + (Λ/3+2E(Z,Z))u² ) on the plane orthogonal to a vector Z with g(Z,Z) = 1; checked on C-metrics in part E of the same script.)

**14.3 The sides.** The boundary arcs of N° in F are called *axis sides*. By 1.1, and because smooth S¹-invariant functions near F are even functions of the distance to F, reflection at any side extends h to a smooth metric, near the poles by reflection at both sides. For x := distance to the side: near a horizon side u is odd and v even in x, near an axis side v is odd and u is even in x; e and b² = ½|E|² − ¾e² are even at
all sides. So the sides are geodesics, and they meet at the poles at right angles. Let ν be the inner unit normal of a side and t a unit tangent. At a horizon side u = κ_ix + O(x³), so p = ν/x + O(x) and K = −⟨p,q⟩ = −∇²v(ν,ν)/v; with tr C = K−Λ and the symmetry this gives the first line of

    horizon sides:   C(ν,ν) = −K ,   C(t,t) = 2K−Λ = −(Λ/3+2e) ,   B(ν,ν) = −(3/2)e ,   B(ν,t) = 0 ;
    axis sides:      A(ν,ν) = −K ,   A(t,t) = 2K−Λ = −(Λ/3+2e) ,   B(ν,ν) = +(3/2)e ,   B(ν,t) = 0 ,                    (14.9)

and the second line follows in the same way, since |∇v| = 1 on axis sides. In particular b = (3/2)|e| at all sides.

**14.4 e > 0 and ρ ≤ 1** (after [LiSun, §7], [Tian]). *(1) Either e > 0 on N, or (M,g,u) is the de Sitter hemisphere.* For functions w which are even at all sides consider 𝖣w := Δw + 3⟨P,∇w⟩. Near a side ⟨P,∇w⟩ = x^{-1}∂_xw + ⟨a smooth field,∇w⟩. As ∂_x²+(3/x)∂_x is the Laplacian of ℝ⁴ on functions of |y| = x, 𝖣 is near each boundary point the expression of an elliptic operator without zeroth-order term and with
smooth coefficients, on ℝ⁴×ℝ (at the poles ℝ⁴×ℝ⁴), for functions with this symmetry. (At a pole let x = |𝐱|, y = |𝐲| be the distances to the two sides. The coefficient of ∂_x∂_y in Δ is odd in x and in y, so it is 2cxy with c smooth and even, and xy∂_x∂_y is the expression of Σ_{i,j}𝐱_i𝐲_j∂_{𝐱_i}∂_{𝐲_j} on functions of x and y.) So the strong maximum principle holds on all of N for even functions. Let e(x₀) = min e ≤ 0. Then 0 ≤ 𝖣e(x₀) ≤ 4Λe(x₀) by (14.4); so min e = 0, and since 𝖣e − 4Λe ≤ 0, e ≡ 0. By (14.4) b ≡ 0, so E ≡ 0 and ∇²u = −(Λ/3)ug on M. Along every unit speed geodesic from a maximum point o′ of u we get
u = max u·cos(√(Λ/3)s). So u is a function of the distance to o′, o′ is its only critical point, every geodesic from o′ reaches ∂M orthogonally at the distance (π/2)√(3/Λ), and M, which has constant curvature Λ/3, is a hemisphere: exp_{o′} is a local isometry of the closed hemisphere onto M, and it is injective because the maximum is attained only at o′.

From now on let e > 0. *(2) ρ ≤ 1, and either ρ ≡ 1 or ρ < 1 in N°.* ρ is continuous on N and = 1 on the sides. If max ρ > 1, then at a maximum point ∇ρ = 0 and Δlog ρ ≤ 0, but the right side of (14.6) is positive, a contradiction. So w := log ρ ≤ 0. If w = 0 at a point of N°, then near this point (14.6) has the form Δw + ⟨X,∇w⟩ − cw = 0 with smooth X and c ≥ 0, so w ≡ 0 there. As N° is connected, w ≡ 0.

**14.5 Gauss–Bonnet.** As log e is even at the sides, ∫_NΔlog e dA = 0, so ∫_NK dA ≤ 0 by (14.5), with equality if and only if ρ ≡ 1. The sides are geodesics, there are 2n corners with angle π/2, and a cone point of order m_j contributes 2π(1−1/m_j). So

    χ(|N|) − Σ_j(1−1/m_j) ≤ n/2 ,        with equality if and only if ρ ≡ 1 .                                          (14.10)

*If ρ ≡ 1,* the eigenvalues of E at every point of M are e, e, −2e with e > 0, by (14.2). So the smallest eigenvalue of Ric is simple everywhere, and by Theorem 2 we are in case (i). *From now on let ρ < 1 in N°.*

**14.6 The critical points of u and v.** *(a) In N°.* At a critical point of v in N° we have K = 0 by (14.1), so e = Λ/3 and C = −(Λ/2)h − B, where b < (3/2)e = Λ/2. Hence ∇²v < 0: *every critical point of v in N° is a non-degenerate local maximum.* For the same reason this is true for u. By rotational symmetry every cone point is a critical point of u and of v.

*(b) On the sides.* On axis sides and at the poles |∇v| = 1. On the horizon side c_i we have ∂_νv = 0, v > 0 except at the ends, where v = 0, and (v|_{c_i})″ = −(Λ/3+2e)v < 0 by (14.9). So v has exactly one critical point s_i on c_i. Take coordinates (x,t) near s_i = (0,0) in which c_i = {x = 0} and the reflection is x → −x. As v_tt < 0, near 0 the set {v_t = 0} is the graph of a smooth even function t = τ(x), and the critical
points of v near s_i are the points (x,τ(x)) with φ′(x) = 0, φ(x) := v(x,τ(x)). By (a), φ has a strict local maximum at every zero x > 0 of φ′. Between two such zeros φ would have a minimum, that is, a zero of φ′ which is not a strict local maximum; so near 0 there is at most one zero, and φ′ ≠ 0 on some interval (0,ε). We say that s_i is of type + if φ′ < 0 on (0,ε), and of type − if φ′ > 0 there. In the double of N along c_i the gradient of v can be deformed near s_i,
without new zeros, to the field (φ′(x), τ(x)−t); so its index at s_i is +1 for type + and −1 for type −. If s_i is a local maximum of v, it is of type +.

*(c) Counting for v.* Let N̂ be the double of |N| along the n horizon sides. It is a compact surface with smooth boundary, on which ∇v is the inner unit normal, and χ(N̂) = 2χ(|N|) − n. Let k_v be the number of critical points of v in N°; it is finite by (a) and (b), and because |∇v| = 1 on axis sides and at the poles. Each of them has index +1 (at a cone point, where |N| has only a topological structure, we mean the index of the continuous field ∇v on |N|; it is +1 because the field points into small discs around the point). By Poincaré–Hopf

    2k_v + Σ_{i=1}^n ι_i = 2χ(|N|) − n ,        ι_i = ±1 according to the type of s_i .                                (14.11)

So k_v ≤ χ(|N|), with equality only if all s_i are of type −. As |N| has a boundary, χ(|N|) ≤ 1. If χ(|N|) ≤ 0, then k_v = 0 and all s_i are of type −; but v is positive inside N̂ and zero on ∂N̂, so it has a maximum point inside, which is a critical point in N° or its mirror image or an s_i of type +, a contradiction. So *|N| is a closed disc, and there is at most one cone point.* (Another proof of this statement: the regular orbits can be contracted, because F ≠ ∅; so π₁(M) is the orbifold fundamental group of N, which is the free product of the free group π₁(|N|) and the groups ℤ/m_j. As it is finite by 1.3, |N| is simply connected, and there is at most one cone point.) Now (14.11) says

    k_v + #{i : s_i is of type +} = 1 .                                                                                 (14.11′)

*(d) Counting for u.* No component of F is a closed curve, because on it we would have u > 0 and u″ = −(Λ/3+2e)u < 0 by (14.9). So F consists of n arcs, and the roles of u and v, and of horizon and axis sides, can be interchanged in (b) and (c): u has exactly one critical point on each axis side, and if k_u is the number of critical points of u in N°, then k_u + #{critical points of u on axis sides of type +} = 1. So if k_u = 1, then all critical points of u on axis sides are of type −, in
particular they are not local maxima of u.

*(e) No cone point.* Then M∖F → N∖F is a circle bundle over a contractible surface, so π₁(M∖F) is generated by a fibre. As F ≠ ∅ has codimension 2, π₁(M∖F) → π₁(M) is surjective, and the fibre can be contracted to a point of F. So M is simply connected. By (14.10), 1 < n/2. This is case (ii); that MAX(u) is one circle is shown at the end of 14.7.

*(f) One cone point o, of order m ≥ 2.* M∖F retracts to a solid torus around the exceptional orbit, in which a regular orbit is m times a generator of the fundamental group, up to sign. Adding F kills exactly the class of the regular orbits, so π₁(M) ≅ ℤ/m. (If we cap the horizons by balls, F becomes a circle, and we get the union of two solid tori, neighbourhoods of F and of o. So M is a lens space, and S³ in case (e), with n open balls removed.) By (14.10), 1/m < n/2, that is, mn ≥ 3. By (a), (c), (d) k_u = k_v = 1: *o is the only critical point of u and of v in N°, all s_i are of type −, and u has no local maximum on the axis sides.* So
max u is attained only at o; that is, MAX(u) is the exceptional orbit, a circle. Moreover K(o) = 0 and ∇u(o) = 0, so

    Π(o) = Λ(max u)² .                                                                                                 (14.12)

**14.7 The lower bound for the surface gravities.** Let there be a cone point o. *Claim: Π ≥ Π(o) on N.* Otherwise there is x₁ ∈ N° with Π(x₁) < Π(o). Since Π = κ_i² on c_i, we can choose a number c with Π(x₁) < c < Π(o) which is different from κ₁²,…,κ_n². The set R := {Π ≤ c} is compact; let y be a point of R at which v|_R is maximal. As v(y) ≥ v(x₁) > 0, y does not lie on an axis side, and y ≠ o.
If y ∈ N°, then ∇v(y) ≠ 0, and by (14.8) a small step from y in the direction ∇v leads to a point of R with a larger value of v, a contradiction. If y ∈ c_i, then κ_i² = Π(y) < c, so R contains a neighbourhood of y in N, and y is a local maximum of v; so y = s_i is of type +, a contradiction.

So κ_i² ≥ Π(o) for every i. To exclude equality, consider for small x > 0 the points γ(x) := (x,τ(x)) of (b) near s_i. There v_t = 0 and v_x > 0, because s_i is of type −. We take Fermi coordinates (the type of s_i does not depend on the coordinates, because it is given by the index of the doubled field), so that ∂_x = ν at c_i and h_{xt} = 0; then q = (v_x/v)∂_x at γ(x), and by (14.7)

    dΠ(γ(x))/dx = 2u²(v_x/v)[ (A+K)(∂_x,∂_x) + τ′(x)(A+K)(∂_x,∂_t) ] < 0        for small x > 0,

since (A+K)(ν,ν) = −3e < 0 on c_i by (14.9), and τ′(x) → 0. So Π < κ_i² at some points of N°, and the claim gives κ_i² > Π(o) = Λ(max u)². This is case (iii).

*MAX(u) in case (ii).* Let there be no cone point; so n ≥ 3. By 14.6 (a), (d) it is enough to show that k_u = 1. Suppose that k_u = 0. Then by (d) exactly one of the n axis sides contains a critical point of u of type +; so there is another axis side, with a critical point z of u of type −. Let

    Π′ := |∇v|² + (Λ−2K)v² ;        then        ∇Π′ = 2v²(C+K)p ,     C+K = −(3/2)e h − B ,        ⟨∇Π′,∇u⟩ < 0  where ∇u ≠ 0 in N° ,       (14.7′)

because (14.1) does not change if we interchange u and v and replace B by −B. On all axis sides Π′ = |∇v|² = 1. *We have Π′ ≥ 1 on N.* Otherwise there are x₁ ∈ N° and c with Π′(x₁) < c < 1; let y be a point of the compact set {Π′ ≤ c} at which u is maximal. As u(y) ≥ u(x₁) > 0 and Π′ = 1 > c on the axis sides, y ∈ N°. As k_u = 0, ∇u(y) ≠ 0, and
by (14.7′) a small step from y in the direction ∇u leads to a point of the same set with a larger value of u, a contradiction. On the other hand, the computation above with u and v interchanged, applied at z, where (C+K)(ν,ν) = −3e by (14.9), shows Π′ < 1 at some points of N° near z. This contradiction proves k_u = 1.
So u has no local maxima except one point of N°, and MAX(u) is the orbit over this point, a circle. This completes the proof of Theorem 9. If n = 2 and κ_i ≤ √Λ max u for some i, then (ii) and (iii) are excluded; so M is SdS or Nariai, because the other two triples in (i) have only one horizon. ∎

*[Omitted from this document: Proposition 14.1 and its proof (not used for the claimed results).]*

**14.8 A local Killing field, a local conformal Killing field, or one horizon of revolution, is enough.**

**Proposition 14.2.** *For a static triple (M,g,u) all of whose horizons are 2-spheres the following conditions are equivalent, so each of them implies the conclusion of Theorem 9.*

*(K1) The isometry group of (M,g) is infinite.*
*(K2) g has a Killing field ≢ 0 on some non-empty open subset of M.*
*(K3) For at least one horizon S_i the induced metric has a nontrivial Killing field on some non-empty open subset of S_i (that is, an open piece of S_i is isometric to a piece of a surface of revolution).*
*(K4) g has a conformal Killing field ≢ 0 on some non-empty open subset of M.*

*If the field in (K4) is not a Killing field, then (M,g,u) is SdS, Nariai, the quotient of Nariai named in Theorem 2, or the de Sitter hemisphere.*

(K4) depends only on the conformal class of g; so it says the same about every metric conformal to g, for example about the optical metric u^{-2}g. The four triples in the last statement are locally conformally flat; so near each point they have a 10-dimensional space of conformal Killing fields, and at most 6 dimensions of it are Killing fields.

*Proof.* (K1) ⇒ (K2) ⇒ (K4) is clear.

*Continuation.* Near S_i the Einstein metric G of 1.1 is real-analytic, and M together with its mirror image is there the fixed point set of the isometry θ ↦ −θ. So the double of M is a real-analytic Riemannian manifold, and u, extended as an odd function, is real-analytic. Let M̃ be the universal cover of M; it is compact (1.3). Let M̃⁺ ⊃ M̃ be the open
manifold obtained by adding a thin collar of the double beyond each horizon; it is simply connected. *Every Killing field X on a non-empty connected open set O ⊂ M̃⁺ extends to a Killing field on M̃⁺* (Nomizu's theorem): in a small geodesic ball around y ∈ O the field X is along each geodesic starting at y the Jacobi field with the initial values
X(y), ∇X(y); these Jacobi fields define a real-analytic extension of X to the ball, which is a Killing field by analyticity. The radius of the balls is bounded below along a given path; so X can be continued along all paths, and the result does not depend on the path, because M̃⁺ is simply connected. If X(u) = 0 on O, then X(u) = 0 everywhere.
*Every conformal Killing field Y on O extends to a conformal Killing field on M̃⁺ in the same way:* if ℒ_Yg = 2wg, then Y, ∇Y, w and ∇w satisfy a linear system of ordinary differential equations along every geodesic, by (14.14) below. So Y ≡ 0 if these four quantities vanish at one point.

*A conformal Killing field at a horizon.* Let Y ≢ 0 be a conformal Killing field of g on a non-empty connected open subset of M, ℒ_Yg = 2wg; we extend Y and w to M̃⁺. Let P := Ric − (Λ/2)g be the Schouten tensor (note R = 2Λ), R(X,Z) := [∇_X,∇_Z] − ∇_{[X,Z]} and ∇²_{X,Z}Y := ∇_X∇_ZY − ∇_{∇_XZ}Y. In dimension 3

    ℒ_YP = −∇²w ,        ∇²_{X,Z}Y = −R(Y,X)Z + X(w)Z + Z(w)X − ⟨X,Z⟩∇w ;                                             (14.14)

these are standard formulas; as tr P = Λ/2, the trace of the first one is Δw = −Λw. Let S be a horizon of M̃ with inner unit normal ν, metric q₀ and Gauss curvature K, and write Y = T + yν on S with T tangent to S. S is totally geodesic; so ℒ_Tq₀ = 2wq₀. By 1.1, h = ½(K−Λ)s q₀ + O(s³), and (0.1) gives Ric|_{TS} = ½(K+Λ)q₀ on S; hence P|_{TS} = ½Kq₀, and by the Gauss equation R_ν = ½(Λ−K)q₀, where R_ν(X,Z) := ⟨R(ν,X)Z,ν⟩; moreover ⟨R(T,X)Z,ν⟩ = 0. As g is invariant under the reflection at S, P(ν,·) = 0 on TS and (∇_νP)|_{TS} = 0. Now restrict the first formula (14.14) to TS, and take the normal component of the second one for X, Z tangent to S:

    ∇²_Sw = −( ½T(K) + Kw ) q₀ ,        ∇²_Sy = −( ½(Λ−K)y + ∂_νw ) q₀        on S.                                     (14.14′)

We shall use twice: *if f is a function on S whose Hessian is a multiple of q₀, then 𝖩∇f, 𝖩 the rotation through 90°, is a Killing field of S.*

*(K4) ⇒ (K3) if Y is a Killing field.* Then w = 0. If y is not constant on S, 𝖩∇y is a Killing field ≢ 0 of S. Let y be constant on S. T is a Killing field of S. If T ≡ 0, then y ≠ 0; for otherwise Y = 0 on S, ∇_XY = 0 for X ∈ TS, ⟨∇_νY,X⟩ = −⟨∇_XY,ν⟩ = 0 and ⟨∇_νY,ν⟩ = 0, so Y and ∇Y vanish on S and Y ≡ 0. So K = Λ by (14.14′), and S is round. In each case S has a Killing field ≢ 0. S covers a horizon of M, which is a 2-sphere; so the two are isometric, and (K3) holds.

*If Y is not a Killing field, some horizon of M̃ is round.* Now w ≢ 0.
*Case 1: w ≢ 0 on some horizon S.* As 2∫_Sw dA = ∫_S div T dA = 0, w is not constant on S. By (14.14′) 𝖩∇w is a Killing field ≢ 0 of S. So it generates a circle action on S, q₀ = dt²+v(t)²dφ² with v > 0 between the two fixed points, w is a function of t, and w′ = a₁v with a constant a₁, because 𝖩∇w is a constant multiple of ∂_φ. The mean value of T over the circle action has the form τ(t)∂_t+σ(t)∂_φ and satisfies the same equation as T, that is, τ′ = w and τv′ = wv (and σ′ = 0). So (τ/v)′ = 0, τ = av and w = av′ with a constant a ≠ 0. Hence av″ = w′ = a₁v, and the curvature −v″/v of S is constant.
*Case 2: w = 0 on all horizons of M̃.* As Δw = −Λw, w = cu with a constant c ≠ 0 (the first Dirichlet eigenvalue of M̃ is Λ, and it is simple). Let S be any horizon; then ∂_νw = cκ ≠ 0 on S. By (14.14′) ∇²_Sy = ½(Δ_Sy)q₀ with Δ_Sy = (K−Λ)y − 2cκ; so y does not vanish on any open subset of S. Taking the divergence we get ½d(Δ_Sy) = d(Δ_Sy) + K dy, that is, d(Δ_Sy) = −2K dy, hence y dK + 3(K−Λ/3)dy = 0: *the function (K−Λ/3)y³ is constant on S.* If it is 0, then K = Λ/3 on a dense set, hence everywhere. If it is C ≠ 0, then y has no zeros and K = Λ/3 + Cy^{-3}; the Kazdan–Warner identity ∫_S⟨∇K,∇y⟩dA = 0 (∇y is a conformal field of the 2-sphere S) says ∫_Sy^{-4}|∇y|²dA = 0, so y and K are constant.

So a horizon of M̃, and hence one of M, is round, and by Remark 7.2 (M,g,u) is one of the four triples in the last statement of the proposition. In particular (K3) holds. This proves this statement and (K4) ⇒ (K3).

(On SdS the field Y = r√V ∂_r has w = u = √V, y = r_b on S_b, y = −r_c on S_c, and (K−Λ/3)|y|³ = 2m on both horizons.)

*(K3) gives a Killing field X ≢ 0 on M̃ with X(u) = 0.* Let φ_t be the local flow of a Killing field on an open subset of S_i. By 1.1 the power series of q_s and of u/κ_i in s are determined by the metric q₀ of S_i, by recursion formulas which are natural with respect to isometries. So the maps exp_x(sν) ↦ exp_{φ_t(x)}(sν), ν the inner unit normal, preserve g and u to infinite order at s = 0, hence,
by analyticity, exactly. This gives a Killing field X with X(u) = 0 on an open set; lift it to M̃ and extend it.

*From M̃ to M.* Let X ≢ 0 be a Killing field on M̃ with X(u) = 0. It is tangent to ∂M̃, because ∇u ≠ 0 there. So its flow exists for all times, and the isometry group of M̃ is infinite. Let G₀ be its identity component. It preserves every horizon of M̃ and acts effectively on it (Section 14.1). If one of the horizons of M̃ is round, then so is its image in M (to which it is
isometric), and by Remark 7.2 M is one of the triples in (i), which have infinite isometry groups. Otherwise dim G₀ = 1: two linearly independent Killing fields on a surface are linearly independent at the points of a dense open set, so the curvature of the surface would be constant. So G₀ is a circle group; let J be the Killing field which generates it with period 2π. J is unique up to sign. The
group Γ ≅ π₁(M) of deck transformations normalises G₀, so γ_*J = ±J for γ ∈ Γ. *We claim that γ_*J = J.* Suppose that γ_*J = −J. M̃ is not one of the triples in (i), since these have round horizons. So by 14.4–14.6 (c), applied to M̃, the orbit space of M̃ is a closed disc. γ maps orbits to orbits, and by Brouwer's theorem the homeomorphism of the disc induced by γ has a fixed point; so γ maps an orbit O
to itself. If O is a point, it is a fixed point of γ. If O is a circle, then γ|_O is an isometry of this circle which reverses its orientation, and it has a fixed point too. But Γ acts freely, a contradiction. So J is invariant under Γ and descends to a Killing field on M: (K1) holds.

This proves (K3) ⇒ (K1). ∎

**Proof of Corollary 9.1.** Under its hypotheses (K3) holds, so the isometry group is infinite by Proposition 14.2, and the statement on two horizons in Theorem 9 gives the claim. ∎

(The formulas (14.14), and the restriction of ℒ_YP to a horizon which leads to (14.14′), were checked in exact arithmetic on generic metrics and on static power-series solutions with arbitrary horizon metric: `code/check_axisymmetric.py`, part D. That the metric of one horizon determines a static black hole near the horizon, on both sides in the analytic case, was shown before by I. Rácz [Rác, part I] (part I states this for stationary black holes; by part II, footnote in the Introduction, its proofs cover only those for which the spin coefficient τ vanishes on the bifurcation surface); for simply connected M the statement that an isometry between horizons extends to M is [LR26a, Theorem 8.2]. New here are the use of a Killing field on a piece
of one horizon, the reduction of (K2) and (K4) to (K3), the descent from M̃ to M, and the uniqueness theorem that follows from it together with Theorem 9. For static triples of any dimension which have a conformal Killing field on M whose factor is a multiple of u (Case 2 above), Freitas, Evangelista and Viana [FEV] characterised the hemisphere by an additional integral condition. Conformal Killing fields on closed static spaces are discussed next [not included].)

*[Omitted from this document: Corollary 14.3 and the remark on a question of Ye, the proof of Corollary 9.3 with the remarks after it, 14.9 (proof of Corollary 9.2) and Remark 14.4 (not part of this submission); Sections 15–17 and Appendices A, B (not part of this submission).]*

---

## References

*The entries of the run's reference list for the works cited in Parts I and II, copied verbatim, with "[not included]" after pointers to material that is not in this document, and one marked omission in the bullet "In §14 we use". The other entries of the run's list are omitted. [Der], which the run quoted at second hand, and DeTurck–Kazdan, named in that bullet, were opened during the preparation of this submission (I.4). The run's heading of the list is: "References (all opened by us unless stated otherwise)".*

* [Amb] L. Ambrozio, *On static three-manifolds with positive scalar curvature*, arXiv:1503.03803. (Thm B(i) there also contains the finiteness of π₁(M) shown in 1.3; another
  proof is in Z. Wang, arXiv:2408.12180. Thm B(ii): at most one horizon is unstable, and if there is one, M is simply connected.)
* [BM1] S. Borghini, L. Mazzieri, *On the mass of static metrics with positive cosmological constant – I*, arXiv:1710.10990 (Class. Quantum Grav. 35 (2018) 125001): Thm 2.2 is the inequality max κ_i ≥ √(Λ/3) max u for the horizons in one component of M∖MAX(u); see §8 and Remark 12.5 [not included].
* [BM2] S. Borghini, L. Mazzieri, *On the mass of static metrics with positive cosmological constant – II*, arXiv:1711.07024.
* [BCM] S. Borghini, P. T. Chruściel, L. Mazzieri, *On the uniqueness of Schwarzschild–de Sitter spacetime*, arXiv:1909.05941.
* [DGSW] Ó. J. C. Dias, G. W. Gibbons, J. E. Santos, B. Way, *Static Black Binaries in de Sitter*, arXiv:2303.07361: numerical construction of two static black holes in de Sitter space, and comments on earlier uniqueness claims.
* [FR] A. Freitas, E. Rodrigues, *On the regularity of the gluing constructions for black holes and photon spheres in static spaces*, arXiv:2612.29207 (17 Dec 2026): smoothness of the double of a static triple across its horizons, see 1.1.
* [CD] G. Catino, D. Dameno, *Conformal Kähler rigidity of Einstein four-manifolds*, arXiv:2607.21538 (July 2026).
* [LeB] C. LeBrun, *Einstein Manifolds, Self-Dual Weyl Curvature, and Conformally Kähler Geometry*, arXiv:1908.01881.
* [LR10] P. G. LeFloch, L. Rozoy, *Uniqueness of Kottler spacetime and Besse conjecture*, C. R. Acad. Sci. Paris (2010), arXiv:1009.0936: announcement with an outline of proof
  (static triples whose maximal level set is a regular surface). See also the remark on this paper in [DGSW].
* [LR26a] P. G. LeFloch, L. Rozoy, *Existence of static axisymmetric solutions to the Einstein equations*, arXiv:2610.34555 (Oct 2026): three horizons (two small black holes in de Sitter space); the reduced equation with obstruction tensors which vanish for the right positions is used in §16 [not included]; Theorem 8.2 (uniqueness from the metric of one horizon) is related to Remark 7.2.
* [Fang] A. J. Fang, *On the uniqueness of Kerr–de Sitter spacetimes*, arXiv:2509.05789; [KL] D. Katona, J. Lucietti, *Uniqueness of the extremal Schwarzschild de Sitter spacetime*, arXiv:2309.04238. (Sources named in the problem; see §0.)
* [Tian] Baohua Tian, *Uniqueness of axisymmetric static triples on S²×I*, arXiv:2612.29932 (18 Dec 2026): the axisymmetric case of the problem on S²×[0,1]; see §14.
* [MKNI] K. Maeda, T. Koike, M. Narita, A. Ishibashi, *Upper bound for entropy in asymptotically de Sitter space-time*, arXiv:gr-qc/9712029 (Phys. Rev. D 57 (1998) 3503): inequality (0.3) [not included] for event horizons under extra assumptions, see §0.
* [McC] S. McCormick, *Static systems with many black holes and positive cosmological constant*, arXiv:2612.13691 (Dec 2026): non-uniqueness for ≥ 3 horizons. The method is used in §§10, 16 [not included]. (The backgrounds there are de Sitter and SdS, not Nariai; the conjecture of [BM2] is not discussed.)
* [Oz] T. Ozuch, *Positive Einstein metrics on infinitely many four-manifolds*, arXiv:2610.08052 (Oct 2026): static Einstein metrics with k+1 ≥ 3 horizons of equal surface gravity; used in §10 [not included].
* [Rác] I. Rácz, *Stationary black holes as holographs*, arXiv:gr-qc/0701104, and part II, arXiv:1307.1683: the metric of the bifurcation surface (and, with charge, an electromagnetic potential) determines static (electro-)vacuum black holes, also with cosmological constant; for stationary ones the spin coefficient τ is an additional datum (part II corrects part I in this point); see 14.8 and Remark 7.2.
* [FEV] A. Freitas, I. Evangelista, E. Viana, *Conformal vector fields and the De-Rham Laplacian on a Riemannian manifold with boundary*, arXiv:2112.11220 (introduction read).
* [LiSun] M. Li, S. Sun, *Compact toric Einstein four-manifolds*, arXiv:2610.10425 (Oct 2026). Thm 7.1 there: a smooth toric Einstein metric with λ > 0 on a closed simply connected 4-manifold is conformally Kähler if and only if b₂⁺ = 1. For static triples this covers the axisymmetric ones on S²×[0,1] with *equal* surface gravities; [Tian] treats arbitrary surface gravities. The estimates of §7 there are used in 14.4.
* [Wu] P. Wu, *Einstein four-manifolds with self-dual Weyl curvature of nonnegative determinant*, arXiv:1903.11818.
* [BrL] K. Broder, R. A. Lafuente, *T²-invariant Einstein metrics on closed 4-manifolds*, arXiv:2610.18219 (Oct 2026): existence (independently of [Oz], [LiSun]) and uniqueness of toric Einstein metrics on S⁴, CP², S²×S² and CP²#−CP² (independently of [LiSun]); see §§14, 16.8 [not included].
* In §8 we use, as standard facts quoted from memory: (in Remark 8.1 [not included]) the fundamental theorem of surface theory in space forms, the conformal invariance of |Å|²dA and the area formula; the local structure of real-analytic sets, elementary Morse theory (C²-small Morse perturbations, attachment of handles), Alexandrov's theorem on semiconvex functions, and the strong maximum principle and the Hopf lemma for linear elliptic
  inequalities.
* In §14 we use, as standard facts quoted from memory: the Poincaré–Hopf theorem for vector fields that point inwards at the boundary, the Gauss–Bonnet theorem for surfaces with corners and cone points, elementary facts on circle actions on 3-manifolds, the strong maximum principle, Brouwer's fixed point theorem for the disc, the classification of the surfaces in the round 3-sphere which are umbilic or have constant principal curvatures (Corollary 9.3 (d) [not included]), the fact that a trace-free and divergence-free symmetric 2-tensor on a 2-sphere is zero (Corollary 9.3 (e) [not included]), the variation formulas (14.14), Liouville's theorem on conformal maps and the extension of isometries between complete, simply connected analytic manifolds (Corollary 14.3 [not included]), the Petrov types, the real-analyticity of Einstein metrics in suitable coordinates (DeTurck–Kazdan), and, for Corollary 9.2 [not included], *[Omitted from this document: two results used only there]*. Nomizu's theorem on the extension of local Killing fields is also quoted from memory; a short proof is included in 14.8.
*Quoted at second hand; **not opened by us**:*
* [Der] A. Derdziński, *Self-dual Kähler manifolds and Einstein manifolds of dimension four*, Compositio Math. 49 (1983), 405–433; quoted through [CD], [LeB].
