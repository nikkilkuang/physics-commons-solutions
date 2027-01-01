> **Header added for the submission.** AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. This file is a review written by one of them, the run's file. The container path of the run folder was removed in 2 place(s), so that the paths are relative to the run folder, which is this materials folder; nothing else was changed. It refers to the text as it was at the time of the report (section, line and equation numbers may have changed since), and it may name files of the run folder that are not in these materials (`plan.md`, `log.md`, `status.json`, `scratch/`, `sources/`). The session of the subagent is in `trace/subagents/` (see `reviews/README.md`).

---

# Referee report: Lemma 4.5 (cut-off) and the second variation formulas (4.6), (4.7)

* Date (`date -u`): Wed Dec 30 20:50:12 UTC 2026
* Object: `solution/parts/04_lower_b.md`, Step 2 (from "Let φ be a smooth function on W") and Lemma 4.5 with proof. Line numbers "L…" refer to the version with sha256 4308ec601ca87109….
* The file was edited at 20:40 UTC, during this review (Section 4.1, Proposition 4.4, Steps 0, 1, 3d, 3g, 4.6). Step 2, Lemma 4.5 with its proof, and the passages that use it (L206, L221, L242) are identical in both versions.
* Read only for context: Steps 3d, 3f, 4c. I did not read the parallel report on that part.

## 1. Verdict

**Lemma 4.5: correct. Formulas (4.6), (4.7): correct, with the stated signs, also for non-constant φ.**
No finding of grade (A) and none of grade (B). There are seven remarks of grade (C). C1-C3 are worth doing before submission, because they remove a sign trap and two theorems that are quoted without a source.

The lemma as stated gives what Steps 3d, 3f and 4c need.

## 2. Findings

**(A) Errors or gaps that invalidate a claim:** none.

**(B) Gaps that need a repair:** none.

**(C) Presentation**

**C1. Undefined symbols with a sign trap (L133).** "q = II(ν̄,ν̄)/sinγ + cotγ A(ν,ν)": ν, ν̄, II and A are not defined.
In the cited paper N points *into* the set and A(X,Y) = ⟨∇_X Y, N⟩; here N points *out of* Ω. A reader who combines Li's definition of A with the N of this text gets the wrong sign of the cotγ term. (4.7) itself is not affected.
*Repair:* add "ν = n is the outer conormal of W, ν̄ the conormal of the trace of Ω in ∂G pointing out of Ω, A(X,X) = ⟨∇_X N, X⟩, and II(X,X) = ⟨∇_X N̄, X⟩ with N̄ the normal out of G". In Lemma 4.5 the letter ν means ∇v/|∇v|; use another letter in one of the two places.

**C2. Regularity in (b) has no source (L150).** "Near this set v is smooth up to ∂_1V and ∂_2V, by the classical regularity theory for non-degenerate variational integrals of this type". The claim is true, but the reader gets no reference.
*Repair:* cite C. A. Antonini, arXiv:2601.07140v3, Theorems 1.1 (interior), 1.2 (Dirichlet) and 1.3 (Neumann/conormal). All three are local, which is what is needed because Γ has to be avoided.
Its hypotheses hold: in a chart 𝒜^i = √g g^{ij}(ε²+|ξ|²)ξ_j, a(t) = ε²+t² (up to normalisation), and ta'/a = 2t²/(ε²+t²) ∈ [0,2], so the constants do not even depend on ε. This gives C^{1,β}; for fixed ε > 0, Schauder theory then gives C^∞.
(I read the statements and hypotheses in the TeX source, not the proofs.)
Alternatively, in Fermi coordinates reflect v evenly across ∂_2V and oddly across ∂_1V. The reflected metric is Lipschitz and v is a weak solution across the boundary, so interior regularity is enough.

**C3. The Krylov-Safonov theorem in (d) can be replaced by five elementary lines (L178).** "The Harnack inequality of Krylov and Safonov, used along chains of discs". This is correct, but a deep theorem is not needed because 4 > 2 = dim V:
> Let 0 ≤ η ≤ 1 be a cut-off that vanishes near ∂_1V∪Γ. Test (L2) with η⁴(v+ε)^{-3}. With a := η|∇v|/(v+ε) and ε/(v+ε) ≤ 1, Young's inequality gives
> ∫η⁴|∇log(v+ε)|⁴ ≤ (27/2)∫|∇η|⁴ + (2/3)∫η²|∇η|², which does not depend on ε.
> By Morrey's inequality the oscillation of log(v+ε) on a connected compact set K ⊂ 𝒟∖(∂_1V∪Γ) with regular boundary is ≤ C_K. Every component of 𝒟 has Γ in its closure by (a), so K can be chosen to contain {z = τ_0} in that component and a point where v ≥ ϱ_1/2 for all ε.
> Hence v ≥ e^{−C_K}ϱ_1/2 − ε ≥ c > 0 on {z = τ_0} for small ε.

Whichever version is used, say that every component of 𝒟 reaches Γ. This is proved in (a) and used in (d), but not mentioned there.

**C4. Zeros of ∇v on the boundary (L170).** "where ∇v = 0 we have φ = 0. So ∫_{∂V}φ²⟨Z,n⟩+∫_{∂V}k_gφ² = 0." The flux is that of the *extended* field, so one also needs that this field vanishes at these points. It does, by the formula in L168.
*Repair:* write "where ∇v = 0, both φ and the extended field φ²Z vanish". This is not a marginal case: every circle of ∂_2V that lies in 𝒟 carries at least two zeros of ∇v (maximum and minimum of v on the circle).

**C5. The descriptions of the check scripts claim too much (L135, L181).**
* `check_second_variation.py` "tests (4.6), (4.7)": it does not test the second formula of (4.6), the derivative of s, and its φ are all axisymmetric.
* `check_cutoff.py`, "the minimum of J_V over all admissible φ": the constraint 0 ≤ φ ≤ 1 is not imposed, although Steps 3f and 4c use it, and 65 of 105 surfaces are skipped because the form is indefinite.
* Its "curved rectangles" contain no zero of ∇v (I find min|∇v| ≥ 0.47 over all nodes), so the delicate part of the lemma, zeros and topology, is not tested there.
* (L3) is tested for p = 4 at one random jet only.

*Repair:* correct the sentences, or cite the scripts of Section 5, which close all four points.

**C6. Small points.**
* L179 "c_V > 0": the constant depends on 𝒟 (so on δ, f̃, ϱ'), not on V only. This is harmless, since δ is fixed before ε → 0.
* L143: one line on the smoothing f̃ up to the boundary, e.g. "extend f to a slightly larger surface by f∘(nearest-point projection) and mollify".

**C7. Optional remark.** The constant 8 has a margin of more than 3. With ξ defined by arcsin√ξ − √(ξ(1−ξ)) = (π/2)(1−s/ϱ_0) one has −ξ'²−2ξξ'' = π²/(4ϱ_0²). So J(ξ) = (π²/4)|{s<ϱ_0}|/ϱ_0² *exactly* on every surface of revolution, and numerically π²/4 = 2.467 is the best constant there. (ξ is only Hölder continuous at s = ϱ_0; Lipschitz approximations come arbitrarily close.) Nothing in Section 4 needs this.

## 3. Derivations I did independently

**(a), (b).** ϱ' is a regular value of f̃ and of f̃|_{∂V}, so Γ is transversal to ∂_2V. Hence 𝒟̄ has corner angles in (0,π) and 𝒟 is a fixed Lipschitz domain. The competitor (f̃−δ)^+ has the right boundary values and gradient ≤ 1+δ, which gives (L1).
∫|∇v|⁴ is bounded independently of ε, so Morrey's inequality gives a C^{0,1/2} bound on 𝒟̄, *including the corners*, independent of ε. Since v = ϱ_1 on Γ and ϱ_2 = ϱ_1−δ, the set {v ≤ ϱ_2} has distance ≥ (δ/C)² from Γ, uniformly in ε. Both claims of the text hold.

**(c), pointwise.** Away from zeros take coordinates (v,h) with h constant along gradient lines. Then g = dv²/t² + M²dh², and (L2) says exactly ∂_v[(ε²+t²)tM] = 0. So *every* solution without critical points is given by arbitrary functions t(v,h), c(h) with M = c/((ε²+t²)t).
In these coordinates I verified symbolically, for arbitrary t, c, φ_0: div Z = K_V; t div ν + m∂_νt = 0; ∇_νν = ∇^⊥t/t; (L3); t²Z = ½∇|∇v|²−Δv∇v; and ⟨Z,n⟩ = −k_g on level sets and on gradient lines, with k_g = +1 for the unit disc.
By hand: (L4) with the constant 9; the bracket is ½ + (5/2)ω ≥ ½ for the (∂_νt)² part; φ_0'²−(3/2)ψ'' = (π²/ϱ_2²)(¾−(5/4)sin²) ≤ 3π²/(4ϱ_2²) = 7.4022/ϱ_2².

**(c), zeros and integration.** φ²Z is ψ(v) times a smooth field and ωψ'∇v is ψ'(v) times a smooth field; ψ is C^{1,1}, so both are Lipschitz up to ∂V. A Lipschitz function has derivative 0 at almost every point of its zero set, so (L4) reads 0 ≤ 9ε²φ_0'² there. No separate analysis of the zeros is needed. The jump of ψ'' at v = ϱ_2 is harmless because ψ' is continuous. All fields vanish near Γ, so the corners do not contribute.

**(d).** a^{ij}∇_i∇_jv = 0 with g^{-1} ≤ a ≤ 3g^{-1}; the Christoffel terms are bounded first-order terms, independent of ε. The barrier satisfies a^{ij}∇_i∇_jb ≥ const·αe^{αz}(α−3|∇²z|) > 0. The comparison is correct, and so is the order of choices (δ', then δ, then ε).

**(4.6), (4.7).** On ∂W: n = cosγ ν̄ + sinγ N̄, N = sinγ ν̄ − cosγ N̄, velocity (φ/sinγ)ν̄, and cosθ = −⟨N,N̄⟩.
1. 𝓕' = ∫Hφ + ∮(φ/sinθ)(cosθ−cosγ), so 𝓕'' = −∫φ(Δφ+(|A|²+Ric(N,N))φ) − ∮φ∂_τθ.
2. Differentiating cosθ along (φ/sinγ)ν̄ gives −∂_τθ = ∂_nφ − qφ with q as in L133 (conventions of C1).
3. k_g = cotγ A(τ,τ) + II(τ,τ)/sinγ, hence k_g + q = H_{∂G}/sinγ for minimal W. With the Gauss equation this is (4.7). H_{∂G} = −H_{S_σ} on S_σ and +H_{T'} on T' give the two stated signs.
4. ds/dτ = (1/sinγ_S)∮φ, and J_V(1) = 2πχ(V) by Gauss-Bonnet.

The formula agrees with the one in the TeX source of arXiv:1710.08067.

## 4. Is the statement true? Attempts to break it

* *f far from a distance function:* f ≤ d := intrinsic distance to ∂_1V, so {f ≥ ϱ_0} ⊂ {d ≥ ϱ_0}, and it is enough to treat f = d. No counterexample can come from the choice of f.
* *Independent argument if ∂_2V = ∅* (not needed for the proof; it uses the Fiala-Hartman inequality from memory): for φ = ξ(d) one gets J ≤ 2π∫|(ξ²)'|χ({d<r})dr + (π²/4)|V|/ϱ_0². Every component of {d<r}, r < ϱ_0, has a circle of ∂_1V and another boundary piece, so χ ≤ 0. This also covers V a disc or V closed up far away.
* *Surfaces of revolution:* necks, bulges with K ≫ 0 next to ∂_1V, thin cones, spheres minus a small disc, 300 random profiles, and optimisation over all profiles. Supremum of min J·ϱ_0²/|V|: 2.4825, 2.4749, 2.4710 for 40, 80, 160 nodes, consistent with π²/4.
* *Polyhedral surfaces* (exact curvature and area, every simplification increases the ratio), 8 topologies: cylinder, disc, torus, one or two circles in ∂_1V, up to 6 holes in ∂_2V. 40 000 surfaces chosen by an ascent algorithm: largest ratio 2.30.
* *With 0 ≤ φ ≤ 1 imposed and indefinite forms included:* 24 000 surfaces from the ascent, largest ratio 2.44; 701 random surfaces, 487 of them indefinite, largest ratio 1.54 (1.11 among the indefinite ones).

The allowed value is 8. I found no counterexample and expect none.

## 5. Numerical tests

All scripts are in `reviews/local_checks_lemma/`; `run_all.sh` runs them (one thread each, at most 4 at a time), logs in `logs/`. None uses the author's code (the only exception is `aux/author_check_cutoff_patched_copy.py`, the author's script with one added print, used for the number 0.47 in C5).

| Script | Test | Result |
|---|---|---|
| `l1` | all pointwise and boundary identities, symbolic, arbitrary functions, p = 4 and p = 3 | all hold |
| `l2` | complete construction (δ, ϱ', ϱ_1, ϱ_2, v_ε) on surfaces of revolution | J computed directly = integrated (L3) up to 1e-6·(1+\|J\|+\|V\|); largest J·ϱ_0²/\|V\|: 2.74 (8 is allowed) |
| `l3`, `l3c` | variational problem solved with spectral elements on tori and strips with 2-6 holes, random metrics (K from −290 to 41), circles of ∂_2V inside 𝒟, zeros of ∇v in the interior and on ∂_2V, corners Γ∩∂_2V with angles 90°, 63°, 117°, ε from 1 to 0.01 | J = integrated (L3) within mesh error; J ≤ bound; Gauss-Bonnet gives χ = −2, −4, −6 |
| `l3d`, `l3e` | is the remaining difference a mesh error? order of the elements raised | interior zeros, ε = 0.01: 2e-2, 6e-4, 2e-5, 9e-7 for order 4, 6, 8, 10; zeros on ∂_2V, ε = 0.1: 1.5e-2, 4e-4, 1.5e-5, 2.4e-6 for order 4, 6, 8, 9 (orders 9 and 10: single runs, not in the logs) |
| `l3c`, `l6` | min\|∂_nv_ε\| on ∂_1V as ε → 0 | converges to positive values: 0.6397, 0.5413, 0.5183, 0.5151, 0.5148 for ε = 1, .3, .1, .03, .01; behind a neck 0.2228 → 0.1943 for ε = 1 → 0.001 |
| `l4` | (4.6), (4.7): curved minimal W without symmetry (Weierstrass data), curved ambient metric, curved walls, non-constant φ, angles 35° to 145°, 7 annuli and 2 discs | \|𝓕''−Q\| ≤ 6e-9; ds/dτ and dt/dτ agree to 7 digits |
| `l5`, `l5b` | search for a counterexample | Section 4 |

The author's two scripts also run without failure (16 s and 6 s).

## 6. Use in Steps 3d, 3f, 4c

* Hypotheses: V is a component of the compact smooth surface W; S_σ and T' are disjoint, so each boundary circle lies in one of them; d_σ|_V is 1-Lipschitz for the intrinsic metric and 0 on V∩S_σ; V ⊄ X_σ(ϱ_0) means max d_σ ≥ ϱ_0. All satisfied.
* 0 ≤ φ ≤ 1 is what the H_S-, H_{T'}- and R-terms use. φ ≠ 0 only where d_σ < ϱ_0, which is where R_g ≥ −κ_σ² is known. 1−δ' ≤ φ ≤ 1 on V∩S_σ gives the rate x' ∈ [(1−δ')x, x].
* The bound 8|V|/ϱ_0² does not depend on δ'. The constant in O(|τ|³) does, but h → 0 is taken before δ' → 0, as the text says.
* 8|V|/ϱ_0² = ½·(16/ϱ_0²)|V| is the term in κ_*². In 4c a disc that leaves X_σ(ϱ_0) is covered, with ∂_2V = ∅.
* Lipschitz φ: Q and ds/dτ are continuous in H¹(W) by the trace theorem, so smoothing is legitimate.

## 7. Limits of this review

* The regularity theorem and the Krylov-Safonov theorem were used as black boxes; C3 removes the second one.
* The tests at zeros of ∇v cover specific families; the general case rests on the argument in Section 3, which I consider complete.
* The search for counterexamples used meshes with at most about 350 vertices.
* My first runs contained errors of my own (a kink inside a quadrature element, branch points in three test surfaces, a time-limited search that stopped on indefinite forms). They were found and fixed; the logs are from the corrected versions.
* A few single runs exceeded the limit of about one minute (76 s, 128 s, 70 s, and one convergence study stopped by its time limit after 400 s). arXiv was contacted twice.
