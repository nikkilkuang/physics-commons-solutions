# PC-19 · n = 3: obstructions to a non-LCF static near-horizon geometry with λ > 0 on S³, and a compactness theorem for deep tips (no new solution)

# Part I. Statements, status of each step, scope, related work and checks

This document belongs to a Physics Commons submission on PC-19, for n = 3 only. It builds on our accepted submission #8960, whose materials are in `../PC-19/`.
- **Part I** was written for this submission.
- **Part II** is Sections 1–3 (statements and proofs) of the write-up `solution.md` of a follow-up run. **Part III** is its Section 4 (floating-point evidence, shortened) and Section 5 (its list of sources). Both are verbatim except for 15 editorial edits, which are listed at the head of Part II. They keep the run's numbering.

In Part I, "§", "Theorem", "Lemma" and equation numbers refer to Parts II and III.

**Claim type: partial result. Obstructions and a compactness theorem. Existence stays open, and Corollary 3 is conditional.**
- No non-LCF solution on S³ is constructed, and none is excluded. No candidate was found numerically either.
- What is proved closes particular routes to a non-LCF solution: continuation in the fibre dimension m ∈ (1,3], gluing of LCF pieces, λ = 0 pieces with circle symmetry, and deep tips with circle symmetry.
- The strongest statements need an isometric circle action, and Theorem 2 and Proposition 8 need one *with a fixed point*. Theorem 5 is only for λ = 0. Corollary 3 is conditional on the non-existence of a singular non-LCF body.
- The constants (ε, δ, C₀, v₀) are not explicit.
- The proofs are AI-written and were checked only by AI agents. No human has read them (I.6).

**What is not excluded** (Part II, §1, paragraph "What these statements do not say"):
- solutions whose tips are not deep and that never come close to an LCF solution;
- gluing constructions with a further piece: a non-LCF piece with λ > 0 and conical points, a complete non-LCF λ = 0 piece without circle symmetry, or a complete λ = 0 piece whose blow-downs are not all the cone (the last only if the volume tends to 0, so not with a circle action that has a fixed point);
- closed circle-symmetric solutions with λ > 0. The proof of Theorem 5 does not carry over to λ > 0.

## I.1 The results

The statements below are those of Part II, §1, quoted without change. The definitions they use are in Part II, §1: the three models (cone, sine-cone, bowl), "δ-close to a model at x", "equivariantly C²-asymptotic", "asymptotic to the cone", and "every blow-up is the cone".

**Setting** (Part II, §1).

M is a closed connected 3-manifold, g a smooth metric, u > 0 smooth, λ > 0. For real m > 1 consider

    (E_m)   u (Ric_g − λ g) = m Hess_g u .

m = 2 is the static near-horizon equation (X = −2 d log u). For every solution

    μ = u Δu + (m−1)|∇u|² + λ u²      is constant                                             (1.1)

([HPW, Prop. 2.1], for real m > 1). μ > 0 (evaluate at a minimum of u). LCF means locally conformally flat. 0 < α < 1 is fixed.
A solution is *rotationally symmetric* if, up to a diffeomorphism, M = S³ and

    g = dt² + a(t)² γ,   u = b(t),   0 ≤ t ≤ T,   γ the round unit metric of S²,                (1.2)

with a > 0 inside, a(0) = a(T) = 0; smoothness means that a is odd with |a'| = 1 and b is even at both ends. Such g is LCF. Conversely every LCF
solution on S³ is rotationally symmetric: for nonconstant u, [HPW, Theorem 1.5] (valid for real m > 1) gives g = dt² + ψ(t)²g_L, u = u(t), with g_L of constant curvature; S³ is closed and simply connected, so ψ vanishes
at both ends of a compact t-interval, and smoothness there makes L a round S². For constant u, g is Einstein, hence round, which is also of the form (1.2).

### A. No non-LCF solution near the LCF ones (real m, no symmetry assumed)

**Theorem 1 (no exit from the LCF solutions through the fibre dimension).** Let 1 < m₀ ≤ 3, λ₀ > 0 and let (g₀,u₀) be a rotationally symmetric
solution of (E_{m₀}) on S³, u₀ constant or not. There is ε > 0 such that every smooth solution (g,u) of (E_m) with |m−m₀| < ε, |λ−λ₀| < ε and
(g,u) ε-close to (g₀,u₀) in C^{2,α} is rotationally symmetric, hence LCF.

**Corollary 1.** Let 𝒮 be a connected set (for example a path) of smooth solutions (m, λ, g, u) on S³ with 1 < m ≤ 3 and λ > 0, in the topology of R² × C^{3,α}.
If one element of 𝒮 has an LCF metric, then all have. In particular no non-LCF solution at m = 2 can be reached from Böhm's solutions, or from the homogeneous one,
by continuation in the fibre dimension inside (1,3], and none bifurcates from them at m = 2.

**Theorem 3 (bowls, cones and sine-cones glue only to LCF solutions).** Let m > 1 be real. There is δ > 0, depending only on m and α, such that every smooth solution (g,u) of (E_m) on S³ with λ > 0 and μ = m−1 (multiply u by a constant) that is δ-close to a model at every point is rotationally symmetric, hence LCF.

**Corollary 2 (the LCF solutions are uniformly isolated).** Let 1 < m ≤ 3, λ > 0. Let (g₀,u₀) be an LCF solution of (E_m) on S³, with u₀ multiplied by a constant so that μ = m−1. Put G₀ = u₀^{−2}g₀, and for any solution (g,u) with the same m, λ let

    d(g,u) = ‖u₀^{−2}(g − g₀)‖_{C^{2,α}(S³,G₀)} + ‖u/u₀ − 1‖_{C^{2,α}(S³,G₀)} .

There is ε > 0, depending on m and α but **not on λ or (g₀,u₀)**, such that every smooth solution (g,u) with d(g,u) < ε is rotationally symmetric, hence LCF.

### B. Circle symmetry (m = 2)

**Theorem 2 (what a circle-symmetric non-LCF solution must look like).** Let m = 2 and let (g,u) be a solution on S³ with a nontrivial isometric circle action that has a fixed point.
 0. The fixed set is one circle Γ, and g = h + N² dθ², where u is a function on D, θ has period 2π, D is a closed disk with boundary Γ = {N = 0}, N > 0 inside D, and the metric h and N are smooth up to Γ.
    Let ĥ = h/N² and let κ be its Gauss curvature.
 1. κ extends continuously to D with κ = −1 on Γ; g is LCF if and only if κ ≡ −1.
 2. If g is not LCF then u has a critical point inside D, i.e. a critical circle off the axis. More precisely, if sup κ > −1 the supremum is
    attained at an interior critical point p of u with det Hess u(p) > 0, a strict local extremum of u; if inf κ < −1 the infimum is attained at an interior critical point
    with det Hess u(p) < 0 or Hess u(p) = 0. Here Hess u is the 2×2 Hessian of u as a function on D.
 3. At every critical point p of u inside D, κ(p) ≥ −1 + N(p)²(μ/u(p)² − 5λ/4). So in the case inf κ < −1 of part 2, u(p)² > 4μ/(5λ).
 4. (*Pieces for a gluing.*) Let (𝒩,g,u) be a connected 3-dimensional solution of (E_2) with λ ≥ 0, u > 0, with a nontrivial circle action that preserves g and u and has a fixed point. Suppose that the metric completion of 𝒩 adds at most finitely many points, that the complement of a compact subset of the completion consists of finitely many ends (at least one if λ = 0),
    and that (g,u) is equivariantly C²-asymptotic to the cone below (m = 2) at the added points and at the ends. Then parts 1, 2 and 3 hold on 𝒩, "inside D" meaning "off the axis". For λ = 0 this gives κ ≥ −1, and if g is not LCF, there is a circle off the axis on which du = 0 and the 2×2 Hessian of u transverse to the circle is positive definite: a ring of strict local minima of u.

**Proposition 8 (no collapse with circle symmetry).** There is v₀ > 0 such that Vol(S³,g) ≥ v₀ for every solution (g,u) of (E_2) on S³ with λ = 4 and μ = 1 that has a nontrivial isometric circle action with a fixed point. So for these solutions the condition on the volume in Theorem 7 and in Corollary 3 can be omitted.

**Theorem 7 (deep tips need a new non-LCF piece).** Let (g_i,u_i), i = 1, 2, …, be solutions of (E_2) on S³ that are not LCF, normalised by λ = 4 and μ = 1 (scale g and u). Suppose that min u_i → 0 and that Vol(S³,g_i) ≥ v > 0 for all i. Then a subsequence of (S³,d_{g_i}) converges in the Gromov–Hausdorff sense to a compact metric space N that is, away from a finite nonempty set of points, a connected smooth solution with λ = 4, μ = 1, u > 0 (there the convergence of (g_i,u_i) is smooth on compact sets, after composition with diffeomorphisms),
and at each of these points every blow-up is the cone. Moreover, at least one of the following holds.
 (A) The regular part of N is not LCF. (In particular N is not the sine-cone.)
 (B) There is a complete smooth solution with λ = 0 and one end, all of whose blow-downs are the cone, that is not LCF. It is a limit of rescalings of the (g_i,u_i).
If every (g_i,u_i) has a nontrivial isometric circle action, then (A) holds, N has a nontrivial isometric circle action too, and in the regular part of N there is a circle off the axis (the fixed set of the action) on which du = 0.

**Corollary 3.** Suppose that there is no compact metric space N that is, away from a finite nonempty set of points, a connected smooth non-LCF solution with λ = 4, μ = 1, u > 0, for which every blow-up at each of these points is the cone, and that has a nontrivial isometric circle action. (N need not be a limit of solutions on S³.) Then for every v > 0 there is c > 0 such that every non-LCF solution on S³ with a nontrivial isometric circle action, λ = 4, μ = 1 and Vol(S³,g) ≥ v satisfies min u ≥ c.

Corollary 3 is **conditional**: whether a space N as in its hypothesis exists is open. With Proposition 8, its volume condition can be dropped for circle actions with a fixed point (Part II, §1).

### C. λ = 0 pieces with circle symmetry (m = 2)

**Theorem 5 (the circle-symmetric λ = 0 pieces are bowls).** Let (𝒩,g,u) be a connected complete 3-dimensional solution of (E_2) with λ = 0 and u > 0. Suppose that outside a compact set 𝒩 consists of finitely many ends, at least one, that a circle acts nontrivially on 𝒩 and preserves g and u,
and that (g,u) is equivariantly C²-asymptotic to the cone (m = 2) at every end. Then (𝒩,g,u) is the bowl, up to scaling. In particular g is LCF.

### D. Further statements (remarks, not headline results)

- **Proposition 4** (§2.9) is a routine rigidity statement of "volume cone implies metric cone" type for λ = 0:

**Proposition 4 (no cluster of tips at scale zero).** Let m > 1 be real and let (N,g,u) be a connected 3-dimensional solution of (E_m) with λ = 0, u > 0. Suppose that the metric completion of (N,g) is N ∪ {p_1,…,p_k} with k ≥ 1, that (g,u) is asymptotic to the cone at every p_j, and that outside a compact subset of the completion
it consists of one or more ends asymptotic to the cone at infinity. Then (N,g,u) is the cone, and k = 1.

- **Proposition 6** (§3.7) concerns only the singular floating-point states of Part III, R3. As Part II, §1 says, it also follows from the codimension 4 theorem of Cheeger and Naber ([CN], Theorem 1.4), applied to the Einstein metrics g_i + u_i²dΩ². The proof in §3.7 uses the equation instead.

**Proposition 6 (a singular circle cannot be smoothed by a small change).** Let O ⊂ S³ be an embedded circle and (g₀,u₀) a smooth solution of (E_2) on S³∖O with λ₀ > 0 and μ > 0. Suppose that d_{g₀} extends to a distance on S³ that induces the usual topology, that u₀ extends to a continuous positive function on S³, and that at some point of O the tangent cone is R×C(ϑ),
C(ϑ) the flat cone of angle ϑ ≠ 2π. Then there is no sequence of smooth solutions (g_i,u_i) of (E_2) on S³ with λ_i > 0, (g_i,u_i) → (g₀,u₀) in C² on compact subsets of S³∖O, and d_{g_i} → d_{g₀} uniformly on S³×S³.

- **Lemma 4** (§3.7) is the tool for Proposition 6 and Theorem 7. Its gradient bound |du|² + λu²/4 ≤ 1 may be known in the quasi-Einstein literature: our search neither found it nor excludes it.

**Lemma 4 (curvature at the scale of u).** There is a number C₀ such that every smooth solution (g,u) of (E_2) on a closed 3-manifold with λ > 0 and μ = 1 satisfies |du|² + λu²/4 ≤ 1 and |Rm_g| ≤ C₀/u².

- **Lemma 3** (§3.4, degenerate critical points) is a technical step of Theorem 2, part 2. The text says the run's fifth reviewer contributed it.

## I.2 Status of each step (proof map)

Status labels: *proved* means a complete written proof in Part II, checked only by AI agents (I.6). *Exact algebra* means identities checked by sympy in the programs named, all with residual exactly 0 (`verify/run.sh`, step 1). Section, lemma and equation numbers are the run's.

| statement | status | uses | hypotheses | Part II |
|---|---|---|---|---|
| Theorem 1 | proved; exact algebra for the radial equations (`check_R1.py`, `check_bounds.py`) | [HPW, Prop. 2.1, Thm 1.5]; Lemma 1 (a lower bound), Lemma 2 (the kernel of degree ℓ ≥ 1 is pure gauge), the slice and the implicit function theorem (§2.5) | 1 < m₀ ≤ 3, λ₀ > 0; m and λ may vary; no symmetry | §2.1–2.5 |
| Corollary 1 | proved | Theorem 1; the Cotton tensor | 1 < m ≤ 3 | end of §2.5 |
| Theorem 3 | proved; long. Exact algebra for the models and Claim A (`check_cone.py`, `check_uniform.py`, `check_cluster.py`) | Claim A (rigidity of the three models), Claim B (an SO(3)-invariant background), Claim C (uniform estimates), a gauge with a slowly varying rotation, Schauder's fixed point theorem | every real m > 1, λ > 0, μ = m − 1; δ-close to a model at every point; δ not explicit | §2.6–2.7 |
| Corollary 2 | proved; exact algebra for (2.14), (2.15) (`check_uniform.py`) | Theorems 1 and 3, Lemma 1, Claim C; a compactness and Hartman–Grobman case split | 1 < m ≤ 3, λ > 0; ε(m,α) not explicit | §2.8 |
| Proposition 4 (remark) | proved; exact algebra (`check_cluster.py`) | the Bakry–Émery tensor of dimension m + 3 (zero for λ = 0) and volume comparison | λ = 0, real m > 1 | §2.9 |
| Theorem 2, parts 0–1 | proved; standard reductions; exact algebra (`check_static.py`, `check_orbit.py`) | Smith theory, integrability of the planes orthogonal to the Killing field, the Cotton tensor | m = 2, a circle action with a fixed point | §3.1–3.3 |
| Theorem 2, parts 2–4; Lemma 3 | proved; exact algebra (`check_orbit.py`, `check_ring.py`) | maximum principles for κ, (3.3), and for P = \|∇N\|² + λN²/4, (3.5) | as parts 0–1; part 4: the pieces 𝒩, λ ≥ 0 | §3.4–3.5 |
| Theorem 5 | proved; exact algebra for the key identity (3.10) and the other formulas (`check_minprinciple.py`), and a separate re-check of (3.10) by our deep review (`verify/review/indep_3_10.py`) | Theorem 2, part 4; a minimum principle based on identity (3.10) | m = 2, λ = 0, complete, finitely many ends, a nontrivial circle action, equivariantly C²-asymptotic to the cone at every end | §3.6 |
| Lemma 4 | proved; exact algebra for (3.15) (`check_minprinciple.py`) | Bochner's formula; a blow-up argument with standard facts of convergence theory, whose sources were not checked here | m = 2, λ > 0, μ = 1, any closed 3-manifold; C₀ not explicit | §3.7 |
| Proposition 6 (remark) | proved; also a corollary of [CN, Thm 1.4] | Lemma 4 | m = 2 | §3.7 |
| Theorem 7 | proved, relying on (F1)–(F3), taken from [CN] and [CJN] with their theorem numbers; exact algebra for the link equation (3.17) (`check_link.py`). In the circle case, the equivariant asymptotic chart of Step 7 is only sketched | Lemma 4, Theorem 3 (Step 6), Theorem 2 part 4 and Theorem 5 (Step 7), [HPW, Prop. 2.8, Thm 7.9, Rem. 1.6] | m = 2, λ = 4, μ = 1, Vol ≥ v > 0, min u_i → 0; the last sentence: a circle action (a fixed point is not required) | §3.8 |
| Corollary 3 | **conditional** on the non-existence of a space N as in its hypothesis | Theorem 7 (circle case) | m = 2, λ = 4, μ = 1, a circle action, Vol ≥ v | end of §3.8 |
| Proposition 8 | proved; exact algebra for (3.18) and the first integral (`check_link.py`) | Theorem 2 part 0, Lemma 4, a Riccati bound for the gradient, Gauss–Bonnet | m = 2, λ = 4, μ = 1, a circle action **with a fixed point** | §3.9 |
| Part III, R1, R3, R4, R16 | numerical evidence (floating point, no certificates) | not used in any proof | auxiliary coupling M (M = 4 is the static equation) | Part III |

**Where symmetry or λ = 0 is assumed.** Circle symmetry: Theorem 2, Theorem 5, Proposition 8 and the last sentence of Theorem 7 (hence Corollary 3). λ = 0: Proposition 4, Theorem 5, and κ ≥ −1 in Theorem 2, part 4. 1 < m ≤ 3: Theorem 1, Corollary 1, Corollary 2; Theorem 3 holds for every m > 1. Without symmetry the statements are Theorem 1, Corollary 1, Theorem 3, Corollary 2, Lemma 4, Proposition 6 and Theorem 7 with its volume hypothesis.

## I.3 Points for expert checking

Our deep review read Part II in full and found no error it could name. It could not recheck every uniform estimate. These are the places where the argument carries most and is shortest:
1. **Theorem 3, §2.7:** Claim B (chaining the charts into an SO(3)-invariant background), Claim C (uniform Schauder and Douglis–Nirenberg estimates through blow-ups onto the three models), and the twist gauge with Schauder's fixed point theorem (Step 4).
2. **Theorem 7, §3.8, Steps 3–7:** in particular the equivariant asymptotic chart in Step 7, which Theorem 5 needs and which is only sketched.
3. **Proposition 8, §3.9, Step 3.**
4. **The size of δ in Theorem 3.** It is not explicit. §2.8 reports measurements made with programs of the run's reviewers (not included). By them, the tips must be extremely small before the hypothesis of Theorem 3 holds.
5. **Lemma 2, §2.3:** the radial equations are derived by computer algebra for ℓ = 1, …, 4 and extended to all ℓ by an argument that they are affine in ℓ(ℓ+1). The deep review found this argument valid as written.

## I.4 What is not claimed

- No new solution: a non-LCF solution on S³ is neither constructed nor excluded. Its existence, and the classification of non-LCF solutions on S³, stay open. This is the registered sub-question, and the registered Lean statement `existsNonConformallyFlatStaticHorizonOnSphere3` is not addressed. There is no Lean proof.
- Nothing for solutions far from LCF pieces, for m > 3 in Theorem 1 and Corollaries 1–2, for λ > 0 in Theorem 5, or, in Theorem 7, for collapsing sequences without a circle action that has a fixed point.
- The numerical maps of Part III are floating point and uncertified. They are evidence, not claims. Searches can miss families that have no member at moderate depth (Part III, §4.4).

## I.5 Prior and related work

**#8960 (ours, accepted).** It classified the closed LCF solutions with λ > 0 in all dimensions (computer-assisted) and argued non-LCF solutions for n ≥ 4. Its README says that it claims nothing about a non-LCF solution on S³, nor any three-dimensional obstruction result. This submission is about n = 3 only.
- Its proofs do not use #8960's certificates. LCF implies rotationally symmetric is taken from [HPW, Theorem 1.5] (Part II, §1). Böhm's solutions are only named.
- One numerical test, R2 (cut from Part III; it is recorded in `log.md`), starts from the non-LCF solution on S⁴ of #8960.
- The run compared itself with #8960's materials (Part II, end of §1). #8960's log contains a version of Theorem 1 at m = 2 with m and λ fixed, the form of the metric in Theorem 2, part 0, the curvature κ, and a curvature bound like Lemma 4's, without a proof in the package. It also traces the family with one tip per wedge of Part III, R3 (maximum 2.0670 there).
- We add the further three-dimensional items of #8960's log (`../PC-19/log.md`; entries of 2026-12-24 unless a date is given), which the run's comparison does not mention. They are intermediate claims of that run: #8960 did not claim them (its README: "Not claimed: … all three-dimensional obstruction, recognition and observation results"), published no proof of them, and nobody has checked them. Nothing here uses them.
  - 09:21:04Z, 09:28:50Z: every Killing field vanishes somewhere, so an effective isometric circle action has a fixed circle. If this is true, the fixed-point hypothesis of Theorem 2 and Proposition 8 always holds; the proofs here do not use this claim.
  - 10:30:07Z: an identity Vol_g = (2π/μ)L_h (compare (3.19)) and a bound against collapse from an area estimate on the meridian disk, under a bound on max R (compare Proposition 8, which needs no curvature bound).
  - 10:39:45Z, 10:49:50Z: a lower volume bound λ^{3/2}Vol ≥ v* for all closed three-dimensional solutions (no symmetry), u²|Ric| < 30μ, and "a positive integrated misalignment gap".
  - 10:58:43Z: a singular-limit argument for noncollapsed sequences: links of two round spheres of radius 1/√3, density 2/3, and Ricci-flat blow-ups on R³×S² with asymptotic volume ratio 2/3 (compare Theorem 7, Steps 2–4 and 6). The entry does not refer to Cheeger–Naber.
  - 13:50:21Z, 14:13:15Z: an equation for the curvature of the orbit space (compare (3.3)) and the equation x ΔP − 2P_x = 0 for the first homogeneous term at a critical orbit with rank-one Hessian (compare Lemma 3(a)).
  - 14:20:35Z, 15:13:47Z, 2026-12-25 07:48:40Z and 08:36:46Z: blow-up alternatives near the axis, at tips and at isolated punctures (the cone or a smooth filling; a two-sphere link of radius 1/√3), and an isolation statement for two tips.
  - 2026-12-25 01:11:16Z: "a uniform positive integrated Cotton–York gap on every closed non-LCF three-horizon", with three limiting models in u^{−2}g and a rotation-flux slice (compare Corollary 2 and the gauge of Theorem 3).
- New here as written proofs, as far as we know: Theorems 1 (all real m in (1,3], m and λ varying), 3, 5 and 7, Corollaries 1–3, Propositions 4, 6 and 8, Theorem 2, parts 2–4, and Lemma 4. #8960 claimed none of them; for the related unchecked claims in its log, see the item above. This corrects the run's own comparison at the end of Part II, §1.

**Literature.** The novelty search was by keyword (the run's and our deep review's), not a review of the literature. It found no construction of a non-LCF static solution with λ > 0 on S³, and no proof of Theorems 1, 3, 5 or 7 or of Corollary 2. The search did not settle whether the uniqueness of Böhm's Einstein metrics among warped products (the content of Theorem 1 at m = 2) is known. We cite the following works only for what we read in them.
- Problem source: E. Bahuaud, S. Gunasekaran, H. K. Kunduri, E. Woolgar, arXiv:2208.02962, Theorem 1.2 (opened by the run).
- The LCF solutions: C. Böhm, *Inhomogeneous Einstein metrics on low-dimensional spheres and other low-dimensional spaces*, Invent. Math. 134 (1998) 145–176, doi:10.1007/s002220050261. The article was not opened, by the run or by us; we checked only that the DOI resolves. [HPW], Example 4, which we opened, states that Böhm constructed nontrivial rotationally symmetric solutions on Sⁿ for n = 3, …, 7, with this reference. Part II only names Böhm's solutions; no proof depends on his theorem (Part III, §5).
- The reduction to rotational symmetry: C. He, P. Petersen, W. Wylie [HPW], arXiv:1010.5488 (Prop. 2.1, 2.8, Theorems 1.5 and 7.9, Remark 1.6; opened by the run).
- Limits of Einstein manifolds, used in Theorem 7: J. Cheeger, A. Naber [CN], arXiv:1406.6534 (Theorem 1.4, §2.1 with (2.3), §2.2 with Definition 2.9 and Theorem 2.11), and J. Cheeger, W. Jiang, A. Naber [CJN], arXiv:1805.07988 (§4.1, Theorems 4.1 and 4.2). The run read them; we opened them again to give the theorem numbers.
- G. Catino, C. Mantegazza, L. Mazzieri, M. Rimoldi, arXiv:1010.1418 (J. Reine Angew. Math. 675 (2013) 181–189; abstract opened): every complete LCF quasi-Einstein manifold of dimension n ≥ 3 is locally a warped product with (n−1)-dimensional fibres of constant curvature. This is the type of local form that the proof of Theorem 7 takes from [HPW, Theorem 7.9] and proves directly at the end of §3.8, Step 8.
- J. Kim, J. Shin, arXiv:1712.03789 (abstract opened; also in the run's list): a classification of three-dimensional m-quasi-Einstein manifolds with two distinct Ricci eigenvalues, local and complete. It is not used here.
- M. Ranieri, E. Ribeiro, arXiv:1605.05592, and H. Baltazar, M. Matos Neto, arXiv:1709.07280 (abstracts opened): rigidity of complete noncompact *steady* (λ = 0) quasi-Einstein manifolds under curvature conditions. The first assumes Bach-flatness, positive Ricci curvature and a critical point of the potential; the second assumes n ≥ 4, nonnegative Ricci curvature, zero radial Weyl curvature and div⁴W = 0. In both the conclusion is a warped product with an Einstein fibre. They are the closest results to Theorem 5 that we found. Theorem 5 assumes instead dimension 3, a circle action and conical ends.
- J. Lucietti, *Intrinsic rigidity of extremal horizons and black hole uniqueness*, Gen. Rel. Grav. 58 (2026) 79, doi:10.1007/s10714-026-03584-5 (opened): this survey states that the classification of static near-horizon geometries with Λ > 0 and n ≥ 3 remains an open problem (p. 2).
- Related, not used in a proof (opened by the run; Part III, §5): Gursky–Viaclovsky arXiv:1105.4648, Kröncke arXiv:2011.03533, Gibbons–Hartnoll–Pope arXiv:hep-th/0208031, and Ozuch arXiv:1909.12957, 1909.12960 (abstracts).

**Physics Commons.** The only other issue on PC-19 is #8960. #1821, #3829 and #6329 (accepted) concern near-horizon geometries in other settings (D ≥ 5, or not static), as #8960 explained. There is no overlap.

## I.6 How this was checked

**Only AI agents have checked the proofs. No human has read them.**
- **The run's reviewers.** The run had its text read by 15 subagents, Claude Opus 5.6 like the run, each with a fresh context and a brief written by the run. Their reports are in `reviews/`, unchanged, with a list of who read what. They are not independent reviews.
- **Our deep review** (Claude Opus 5.5) read Part II in full and found no mathematical error. It re-derived by hand the key inequality of Theorem 1 and its case m = 3, ℓ = 2, Claim A of Theorem 3, (3.7), Steps 1, 3, 4 and 5 of Theorem 5 with (3.9), and (3.15). It also checked the link classification (3.17) and the volume count in Theorem 7, and (3.18), (3.19) and the gradient bound of Proposition 8. It wrote its own computer-algebra check of identity (3.10), the key step of Theorem 5, and of the remark on λ > 0 (`verify/review/indep_3_10.py`). That check uses other variables and all the equations with their first derivatives, and it gives residual 0. The review re-ran the 13 exact checks and one branch of R3 from a clean copy, with the same results.
- **An audit** of this package by a separate agent (Claude Opus 5.5, fresh context), which read our deep review only after writing its own findings. It re-ran `verify/run.sh` from empty copies: the default mode in the pinned environment and in a fresh virtual environment, and the `full` mode. It compared Parts II and III with the run's file by its own script, and checked the cited theorem numbers of [CN], [CJN] and [HPW] in their sources. It followed the proofs of Theorems 1, 2, 5 and 7 and Proposition 8 and re-derived their key steps by hand; it followed Claims B and C of Theorem 3, and Step 7 of Theorem 7, only in outline. It re-checked identity (3.10) and the mode equations (2.3)–(2.4) of Lemma 2 by its own computer algebra, with residual 0. It found no mathematical error.
- **The programs.** We ran `verify/run.sh` from an empty copy in a pinned Python 3.12.16 environment and in a fresh virtual environment built from `verify/requirements.txt`. Both runs ended as expected; the output is `check_output.txt`.
- **The text.** Parts II and III were built from the run's file by a script and checked against it by a second script.

---

# Part II. The run's write-up, Sections 1–3: statements and proofs

*Parts II and III are the file `solution/solution.md` of the follow-up run (148,190 bytes, 911 lines), with its own section, theorem, lemma and equation numbers. Part II is its Sections 1–3 (lines 1–736), Part III its Sections 4 and 5 (lines 737–911). The text differs from the run's file only by the 15 editorial edits below. Each replaces one passage that occurs exactly once in the original. A script checks that Parts II and III together equal the original with exactly these edits.*
- *(1) after Proposition 6, and (7)–(9) in (F1)–(F3) of §3.8: the theorem numbers of [CN] (arXiv:1406.6534) and [CJN] (arXiv:1805.07988) are added. We opened both papers for this. Before, the text cited them only by section or by the name of a result;*
- *(6) in §3.7, "which are quoted from memory and were not looked up" becomes "which are used as standard; their sources were not checked here", plus the one place in [CN] where one of these facts is recalled;*
- *(3), (15) the path of the prior package, `/workspace/prior` (the run's container), becomes the materials of #8960 in `../PC-19/`;*
- *(10) in the first paragraph of Section 4, "README.md" becomes "the run's README.md [not included in this package]", and the commands for the kept tables are said to be in `verify/run.sh`;*
- *(12), (13) in §4.3, the routes R2 and R4b, R5, R7, R9, R10, R11, R12, R13 are cut. Their headings stay, marked "[not included in this package]";*
- *(2), (11), (14) three references to these cut routes, in §1, §4.2 and R16, and (4), (5) two references to the reviewers' work folders in §2.8, are marked "[not included in this package]".*

*Paths and names.* Paths in Parts II and III are relative to the run's folder `solution/`. In this package:
- the programs (`check_R1.py`, `wedge_fast.py`, …) are in `verify/code/`. There are 46 of them: the 13 exact checks, run by `verify/code/run_checks.sh`, and the programs needed by the commands in `verify/run.sh`. Programs named in the text but not in `verify/code/` are not included, and neither is the run's `INDEX.md`;
- `solution/data` is `verify/data/`. It holds only the stored states and tables that `verify/run.sh` reads. The logs `data/logs/check_*.txt` and the outputs of the other commands are written by `verify/run.sh`, and `check_output.txt` prints them all;
- `reviews/review1_theorem1.md` and the other 14 reports are in `reviews/`. The reviewers' work folders `reviews/work*/` are not included;
- the run's `README.md` and `plan.md` are not included. The route numbers R1–R16 are those of `plan.md`;
- "the prior package", "the accepted package" and "the earlier package" mean the materials of #8960 in `../PC-19/`. Its log is `../PC-19/log.md`.

# PC-000019 (n = 3): which natural routes to a non-LCF horizon on S^3 are closed

Status of this file: AI-written, not refereed by a human. Sections 2 and 3 contain proofs. Section 4 is floating-point evidence and is labelled so.
**No non-LCF solution was found, and its existence is neither proved nor excluded.**

## 1. Setting and statements

M is a closed connected 3-manifold, g a smooth metric, u > 0 smooth, λ > 0. For real m > 1 consider

    (E_m)   u (Ric_g − λ g) = m Hess_g u .

m = 2 is the static near-horizon equation (X = −2 d log u). For every solution

    μ = u Δu + (m−1)|∇u|² + λ u²      is constant                                             (1.1)

([HPW, Prop. 2.1], for real m > 1). μ > 0 (evaluate at a minimum of u). LCF means locally conformally flat. 0 < α < 1 is fixed.
A solution is *rotationally symmetric* if, up to a diffeomorphism, M = S³ and

    g = dt² + a(t)² γ,   u = b(t),   0 ≤ t ≤ T,   γ the round unit metric of S²,                (1.2)

with a > 0 inside, a(0) = a(T) = 0; smoothness means that a is odd with |a'| = 1 and b is even at both ends. Such g is LCF. Conversely every LCF
solution on S³ is rotationally symmetric: for nonconstant u, [HPW, Theorem 1.5] (valid for real m > 1) gives g = dt² + ψ(t)²g_L, u = u(t), with g_L of constant curvature; S³ is closed and simply connected, so ψ vanishes
at both ends of a compact t-interval, and smoothness there makes L a round S². For constant u, g is Einstein, hence round, which is also of the form (1.2).

**Theorem 1 (no exit from the LCF solutions through the fibre dimension).** Let 1 < m₀ ≤ 3, λ₀ > 0 and let (g₀,u₀) be a rotationally symmetric
solution of (E_{m₀}) on S³, u₀ constant or not. There is ε > 0 such that every smooth solution (g,u) of (E_m) with |m−m₀| < ε, |λ−λ₀| < ε and
(g,u) ε-close to (g₀,u₀) in C^{2,α} is rotationally symmetric, hence LCF.

**Corollary 1.** Let 𝒮 be a connected set (for example a path) of smooth solutions (m, λ, g, u) on S³ with 1 < m ≤ 3 and λ > 0, in the topology of R² × C^{3,α}.
If one element of 𝒮 has an LCF metric, then all have. In particular no non-LCF solution at m = 2 can be reached from Böhm's solutions, or from the homogeneous one,
by continuation in the fibre dimension inside (1,3], and none bifurcates from them at m = 2.

**Theorem 2 (what a circle-symmetric non-LCF solution must look like).** Let m = 2 and let (g,u) be a solution on S³ with a nontrivial isometric circle action that has a fixed point.
 0. The fixed set is one circle Γ, and g = h + N² dθ², where u is a function on D, θ has period 2π, D is a closed disk with boundary Γ = {N = 0}, N > 0 inside D, and the metric h and N are smooth up to Γ.
    Let ĥ = h/N² and let κ be its Gauss curvature.
 1. κ extends continuously to D with κ = −1 on Γ; g is LCF if and only if κ ≡ −1.
 2. If g is not LCF then u has a critical point inside D, i.e. a critical circle off the axis. More precisely, if sup κ > −1 the supremum is
    attained at an interior critical point p of u with det Hess u(p) > 0, a strict local extremum of u; if inf κ < −1 the infimum is attained at an interior critical point
    with det Hess u(p) < 0 or Hess u(p) = 0. Here Hess u is the 2×2 Hessian of u as a function on D.
 3. At every critical point p of u inside D, κ(p) ≥ −1 + N(p)²(μ/u(p)² − 5λ/4). So in the case inf κ < −1 of part 2, u(p)² > 4μ/(5λ).
 4. (*Pieces for a gluing.*) Let (𝒩,g,u) be a connected 3-dimensional solution of (E_2) with λ ≥ 0, u > 0, with a nontrivial circle action that preserves g and u and has a fixed point. Suppose that the metric completion of 𝒩 adds at most finitely many points, that the complement of a compact subset of the completion consists of finitely many ends (at least one if λ = 0),
    and that (g,u) is equivariantly C²-asymptotic to the cone below (m = 2) at the added points and at the ends. Then parts 1, 2 and 3 hold on 𝒩, "inside D" meaning "off the axis". For λ = 0 this gives κ ≥ −1, and if g is not LCF, there is a circle off the axis on which du = 0 and the 2×2 Hessian of u transverse to the circle is positive definite: a ring of strict local minima of u.

(*Equivariantly C²-asymptotic*: near the point, or on the end, 𝒩 is diffeomorphic to (0,t₀)×S² or (t₁,∞)×S², the circle (after division by the kernel of the action) rotates S² once about an axis, and |∇^j(g−g_cone)| = o(t^{−j}), |∇^j(u/u_cone − 1)| = o(t^{−j}) for j = 0, 1, 2, with norms and ∇ of the cone.) Part 4 says: for a λ = 0 piece of this kind, local minima of u on the axis, whatever their number, sizes and distances, do not suffice for being non-LCF; u needs a ring of
strict local minima off the axis. Theorem 5 below shows that such a ring does not occur in a complete piece; a λ = 0 piece with conical points is the cone by Proposition 4. The condition on the ends cannot be dropped: g = dr²/f + 16M²f dθ² + dz² with f = 1 − 2M/r, u = r (Riemannian Schwarzschild times a line, without the sphere factor) is a complete non-LCF solution with λ = 0, and all critical points of u lie on the axis r = 2M; its end is not conical.

The next statement concerns gluing. Let β = √((m−1)/(m+1)). The *models* are the following three rotationally symmetric solutions of (E_m) with μ = m−1, up to the scaling (g,u,λ) → (c²g, cu, c^{−2}λ):

    cone:        g = dt² + t²γ/(m+1) ,         u = β t ,        0 < t < ∞ ,   λ = 0 ;
    sine-cone:   g = dt² + sin²t γ/(m+1) ,     u = β sin t ,    0 < t < π ,   λ = m+2 ;
    bowl:        the complete rotationally symmetric solution on R³ with λ = 0 and u = 1 at its pole.

Böhm's solutions with small min u look like two small bowls joined to a sine-cone by long conical necks (2.8). For a solution (g,u) on S³ and δ > 0 we say that (g,u) is *δ-close to a model at x* if there are a model (N,g_N,u_N), a point y ∈ N with u_N(y) = 1,
and a C^{3,α} diffeomorphism ψ from the ball B of radius 1/δ about y, in the metric G_N = u_N^{−2}g_N, onto an open subset of S³, such that ψ(y) = x and

    ‖u_N^{−2}( u(x)^{−2}ψ^*g − g_N )‖_{C^{2,α}(B,G_N)} + ‖ψ^*u/(u(x)u_N) − 1‖_{C^{2,α}(B,G_N)} < δ .

So near x the solution looks, at the scale u(x), like one of the three LCF pieces.

**Theorem 3 (bowls, cones and sine-cones glue only to LCF solutions).** Let m > 1 be real. There is δ > 0, depending only on m and α, such that every smooth solution (g,u) of (E_m) on S³ with λ > 0 and μ = m−1 (multiply u by a constant) that is δ-close to a model at every point is rotationally symmetric, hence LCF.

The sizes of the two tips are arbitrary, and no LCF solution with these sizes is assumed to exist. A cone and a sine-cone have two ends and a bowl has one, so the hypothesis forces a single chain bowl – cone – sine-cone – cone – bowl (Claim B); the theorem says nothing about three or more tips on one body. It shows that a gluing construction that joins only these pieces, with a correction
that is small at every scale, cannot produce a non-LCF solution. At least one piece that is not one of the three models is needed.

**Corollary 2 (the LCF solutions are uniformly isolated).** Let 1 < m ≤ 3, λ > 0. Let (g₀,u₀) be an LCF solution of (E_m) on S³, with u₀ multiplied by a constant so that μ = m−1. Put G₀ = u₀^{−2}g₀, and for any solution (g,u) with the same m, λ let

    d(g,u) = ‖u₀^{−2}(g − g₀)‖_{C^{2,α}(S³,G₀)} + ‖u/u₀ − 1‖_{C^{2,α}(S³,G₀)} .

There is ε > 0, depending on m and α but **not on λ or (g₀,u₀)**, such that every smooth solution (g,u) with d(g,u) < ε is rotationally symmetric, hence LCF.

(In Theorem 1 the number ε depends on (g₀,u₀), and Böhm's solutions form an infinite sequence with min u → 0. The condition on u is relative: |u−u₀| must be small compared with u₀, also at the small tips. So this is not a uniform ε in the norm of C^{2,α}(S³,g₀).)

**Proposition 4 (no cluster of tips at scale zero).** Let m > 1 be real and let (N,g,u) be a connected 3-dimensional solution of (E_m) with λ = 0, u > 0. Suppose that the metric completion of (N,g) is N ∪ {p_1,…,p_k} with k ≥ 1, that (g,u) is asymptotic to the cone at every p_j, and that outside a compact subset of the completion
it consists of one or more ends asymptotic to the cone at infinity. Then (N,g,u) is the cone, and k = 1.

(*Asymptotic to the cone* at p_j: a punctured neighbourhood is diffeomorphic to (0,t₀)×S² with |g − g_cone|_{g_cone} + |u/u_cone − 1| → 0 as t → 0; at infinity the same on (t₁,∞)×S² for t → ∞.) So there is no λ = 0 piece with two or more conical points that is conical at infinity, and a gluing construction cannot replace the tip of a cone by a group of tips that are much smaller than their distances.

**Theorem 5 (the circle-symmetric λ = 0 pieces are bowls).** Let (𝒩,g,u) be a connected complete 3-dimensional solution of (E_2) with λ = 0 and u > 0. Suppose that outside a compact set 𝒩 consists of finitely many ends, at least one, that a circle acts nontrivially on 𝒩 and preserves g and u,
and that (g,u) is equivariantly C²-asymptotic to the cone (m = 2) at every end. Then (𝒩,g,u) is the bowl, up to scaling. In particular g is LCF.

No smallness, no closeness to a model and no bound on the number of tips is assumed. Together with Theorem 3 and Proposition 4 this says: suppose a gluing construction with circle symmetry, with a correction that is small at every scale, uses only pieces with conical points and conical ends in the sense of Proposition 4 and Theorem 5. Then every piece with λ = 0 is a cone or a bowl,
and if the result is not LCF, at least one piece has λ > 0 and is not the sine-cone. (Two facts are used here. A piece with λ = 0 has an end, because Δ(u²/2) = μ > 0 has integral 0 otherwise. A piece with λ = 0 inherits the circle action: u is constant on the orbits and tends to ∞ along a conical end, so an orbit cannot leave the piece through an end.)

**Proposition 6 (a singular circle cannot be smoothed by a small change).** Let O ⊂ S³ be an embedded circle and (g₀,u₀) a smooth solution of (E_2) on S³∖O with λ₀ > 0 and μ > 0. Suppose that d_{g₀} extends to a distance on S³ that induces the usual topology, that u₀ extends to a continuous positive function on S³, and that at some point of O the tangent cone is R×C(ϑ),
C(ϑ) the flat cone of angle ϑ ≠ 2π. Then there is no sequence of smooth solutions (g_i,u_i) of (E_2) on S³ with λ_i > 0, (g_i,u_i) → (g₀,u₀) in C² on compact subsets of S³∖O, and d_{g_i} → d_{g₀} uniformly on S³×S³.

The floating-point solutions of Section 4, R3, with K not an integer have such a circle: near it g = e^{2ω}(dr² + r²dχ²) + N²dθ² with ω, N and u continuous up to r = 0, N > 0 there, and χ of period 2πk/K if k wedges are put together. If they are genuine solutions, they are not limits of smooth ones in the sense of Proposition 6. So a construction that replaces smaller and smaller neighbourhoods of the circle by smooth cores,
with errors that tend to 0 away from the circle and in the distances, is impossible. This gives no bound for how close a smooth solution can be to a given one of them, in particular when K is close to an integer. (Proposition 6 also follows from the codimension 4 theorem of Cheeger and Naber, the main theorem of [CN], Theorem 1.4 there (see Section 5 below), applied to the Einstein metrics g_i + u_i²dΩ²; the proof in 3.7 uses the equation instead.)

**Theorem 7 (deep tips need a new non-LCF piece).** Let (g_i,u_i), i = 1, 2, …, be solutions of (E_2) on S³ that are not LCF, normalised by λ = 4 and μ = 1 (scale g and u). Suppose that min u_i → 0 and that Vol(S³,g_i) ≥ v > 0 for all i. Then a subsequence of (S³,d_{g_i}) converges in the Gromov–Hausdorff sense to a compact metric space N that is, away from a finite nonempty set of points, a connected smooth solution with λ = 4, μ = 1, u > 0 (there the convergence of (g_i,u_i) is smooth on compact sets, after composition with diffeomorphisms),
and at each of these points every blow-up is the cone. Moreover, at least one of the following holds.
 (A) The regular part of N is not LCF. (In particular N is not the sine-cone.)
 (B) There is a complete smooth solution with λ = 0 and one end, all of whose blow-downs are the cone, that is not LCF. It is a limit of rescalings of the (g_i,u_i).
If every (g_i,u_i) has a nontrivial isometric circle action, then (A) holds, N has a nontrivial isometric circle action too, and in the regular part of N there is a circle off the axis (the fixed set of the action) on which du = 0.

**Corollary 3.** Suppose that there is no compact metric space N that is, away from a finite nonempty set of points, a connected smooth non-LCF solution with λ = 4, μ = 1, u > 0, for which every blow-up at each of these points is the cone, and that has a nontrivial isometric circle action. (N need not be a limit of solutions on S³.) Then for every v > 0 there is c > 0 such that every non-LCF solution on S³ with a nontrivial isometric circle action, λ = 4, μ = 1 and Vol(S³,g) ≥ v satisfies min u ≥ c.

**Proposition 8 (no collapse with circle symmetry).** There is v₀ > 0 such that Vol(S³,g) ≥ v₀ for every solution (g,u) of (E_2) on S³ with λ = 4 and μ = 1 that has a nontrivial isometric circle action with a fixed point. So for these solutions the condition on the volume in Theorem 7 and in Corollary 3 can be omitted.

(*Every blow-up at p is the cone* means: every sequence s_j → 0 has a subsequence for which (s_j^{−2}g, s_j^{−1}u), seen from p, converges to the cone with its vertex, in the Gromov–Hausdorff sense and smoothly on compact sets away from the vertex. *All blow-downs are the cone* means the same for every sequence s_j → ∞, seen from any fixed point.)
Theorem 7 turns the remark after Theorem 5 into a statement about every sequence of solutions with deeper and deeper tips whose volume does not tend to 0: it does not assume that they come from a gluing construction, or that a correction is small.
In particular, if solutions with circle symmetry, λ = 4 and μ = 1 converge to the sine-cone in C² on compact subsets of its regular part (0,π)×S² (after embeddings into S³), then they are LCF from some index on. The condition on the volume excludes a collapse to a lower dimension. It holds whenever the solutions converge smoothly on some fixed open set, so for every construction in which the tips shrink and a body stays, and by Proposition 8 it always holds for solutions with a circle action that has a fixed point. Whether other solutions with Vol → 0 exist is not decided here.
Theorem 7 relies on published theorems about limits of Einstein manifolds, listed at the beginning of 3.8.

What these statements do not say. Families whose tips are not deep and that never come close to an LCF solution are not excluded. A gluing construction with a further piece is not excluded either; such a piece could be a non-LCF solution with λ > 0 and conical points (with or without circle symmetry), or a complete non-LCF solution with λ = 0 all of whose blow-downs are the cone, if it has no circle symmetry (with a nontrivial circle action that preserves g and u there is none, by 3.8, Step 7, and Theorem 5), or a complete solution with λ = 0 whose blow-downs are not all the cone (a non-LCF example is given after Theorem 2; it has no three-dimensional blow-down at all, because its θ-circles have bounded length);
by 3.8, Step 4, the last kind can occur only if the volume of the closed solutions tends to 0 in the normalisation of Theorem 7, so by Proposition 8 not if they have a circle action with a fixed point. Whether pieces of the first two kinds exist is not decided here; Section 4, R9 [not included in this package], gives floating-point evidence about the first kind, only for circle symmetry (then all conical points lie on the axis). The proof of Theorem 5 does not carry over to λ > 0 (remark at the end of 3.6), so closed circle-symmetric solutions are not excluded.

What is new relative to the prior package (the materials of #8960, `../PC-19/`): the accepted package has no proof of any of this. Its log contains a version of Theorem 1 at the single value
m = 2 (fixed m and λ), the form of the metric in part 0, and the curvature κ. New here: all real m in (1,3] with m and λ varying, the statement on connected sets, Theorem 3, Corollary 2, Propositions 4, 6 and 8, Theorems 5 and 7, Corollary 3, and parts 2, 3 and 4 of Theorem 2. (The log also states a curvature bound like the one in Lemma 4, section 3.7, without a proof in the package.)

## 2. Proofs of Theorems 1 and 3, Corollaries 1 and 2, and Proposition 4
(2.1–2.5: Theorem 1 and Corollary 1. 2.6: the models. 2.7: Theorem 3. 2.8: Corollary 2. 2.9: Proposition 4. Theorem 2 is proved in Section 3.)

### 2.1 Background equations
Write (1.2) with u₀ = b nonconstant and scale u so that μ = m − 1. (E_m) and (1.1) become

    b''/b = (m−1)(1−b'²)/b² − 2a'b'/(ab) − λ ,   a''/a = (1−a'²)/a² − m a'b'/(ab) − λ ,   −2a''/a − m b''/b = λ .          (2.1)

### 2.2 One bound
Put K_θ = (1−a'²)/a².

**Lemma 1.** K_θ ≥ λ/(m+2) on (0,T).
*Proof.* Let N = a(t) sin φ on Q = [0,T] × [0,π], the length of the rotation field about an axis (φ is the polar angle on S²), and
P = |dN|² + λN²/(m+2). With Δ_b f = Δf + m⟨d log b, df⟩ on (Q, dt² + a²dφ²) one has the identity (check_bounds.py (a))

    Δ_b P − ⟨d log N, dP⟩ = 2 |Hess N + (λN/(m+2)) h|² + 2m ( ⟨dN,db⟩/b + λN/(m+2) )²  ≥ 0 .

P is continuous on the closed disk Q/~ (it is a smooth function on S³) and equals 1 where N = 0. The coefficients are smooth where N > 0, so by
the strong maximum principle P ≤ 1. But P − 1 = sin²φ (a'² − 1 + λa²/(m+2)). ∎

### 2.3 Infinitesimal rigidity
The background (1.2) is invariant under O(3). Decompose tensors under O(3) into degrees ℓ, and each degree into its polar part (built from Y and ∇̂Y, Y a harmonic of degree ℓ on S²) and its
axial part (built from S = ⋆dY). For given ℓ ≥ 1 the two parts have opposite parity under −1 ∈ O(3), so an O(3)-equivariant operator does not mix them.

**Lemma 2.** Let 1 < m ≤ 3, b nonconstant, ℓ ≥ 1. Let (h,v) be a smooth solution, of degree ℓ, of the linearisation of (E_m) at (g₀,u₀) with m and λ fixed.
Then (h,v) = (L_ξ g₀, ξu₀) for a smooth vector field ξ.

*Proof.* The linearised equation is O(3)-equivariant, so it can be solved in the polar and axial parts separately, and by
Schur's lemma the radial equations do not depend on the member Y of the space of degree-ℓ harmonics. The formulas (2.2)-(2.4) and the other radial equations below were derived with
Y = P_ℓ(cos φ) in check_R1.py for ℓ = 1, 2, 3, 4, with residual exactly 0. They hold for all ℓ because the linearised operator, applied
to the ansatz used, contains at most two angular derivatives, so every coefficient is affine in ℓ(ℓ+1). The behaviour at the poles is done by hand.

(a) *Polar part, ℓ ≥ 2.* Write
h = H₀Y dt² + H₁(dt⊗dY + dY⊗dt) + a²(K Yγ + G ∇̂²Y), v = V Y. For ξ = ξ₀Y ∂_t + ξ₁∇̂Y,

    L_ξg₀ = 2ξ₀'Y dt² + (ξ₀ + a²ξ₁')(dt⊗dY + dY⊗dt) + 2aa'ξ₀ Yγ + 2a²ξ₁∇̂²Y ,    ξu₀ = ξ₀b'Y .                          (2.2)

Behaviour at a pole t = 0. Let e stand for smooth even functions of t (different ones at each occurrence), x for normal coordinates, and use flat traces and divergences in x; since a² = t²e with e(0) = 1,
this only changes K, G by even factors. A smooth function F(t)Y has F = t^ℓe. A smooth 1-form αY dt + β dY has tα = t^ℓe (contract with x) and, taking its divergence α' + 2α/t − ℓ(ℓ+1)β/t², β = t^ℓe.
Hence V = t^ℓe; h(x,x) gives H₀ = t^{ℓ−2}e; the 1-form h(x,·) = tH₀Y dt + tH₁dY gives H₁ = t^{ℓ−1}e; the trace gives 2K − ℓ(ℓ+1)G = t^{ℓ−2}e; the dY component of the 1-form div h,
H₁' + 2H₁/t + K + (1−ℓ(ℓ+1))G, is t^ℓe, and together with the trace this gives (ℓ−1)(ℓ+2)G = t^{ℓ−2}e. So H₀, K, G = t^{ℓ−2}e. The same holds at t = T with T−t in place of t. Choose ξ₁ = −G/2, ξ₀ = −H₁ − a²ξ₁'. Then h̃ = h + L_ξg₀ has no H₁ and no G part, ξ₀ = t^{ℓ−1}e (at both poles, since ξ₀, ξ₁ are given by local formulas in H₁, G), and
ṽ = b χ Y with χ = t^ℓ e, since b' = t e. Denote the remaining components of h̃ again by H₀, K. The trace-free angular equation is

    H₀ = −2mχ .

Define Ψ by K = −2mχ − 2Ψ. The (t,Y) equation and then the (t,t) equation are

    Ψ' = m(m+1) χ b'/b ,        χ'' + pχ' + rχ = 0 ,   p = m b'/b + 2a'/a ,                                          (2.3)

where r = −ℓ(ℓ+1)/a² − (4(m+1)/m)K_θ + 8(m+1)a'b'/(ab) − 2(m+1)b'²/b² + (4m+2)λ/m. This r has one useful property: with y = a²/b^{m+1} and L_ℓ = −(∂² + p∂ + r),

    L_ℓ y / y = Q_ℓ := (ℓ(ℓ+1)−6)/a² + (6 + 2/m) K_θ − λ(m+1)/m .                                                (2.4)

By Lemma 1, for ℓ ≥ 2: Q_ℓ ≥ (6+2/m)λ/(m+2) − λ(m+1)/m = λ(3−m)/(m+2) ≥ 0.

Put χ = yz and w = a²b^m (so w'/w = p). Then (w y² z')' = w y (L_ℓy) z, hence

    ∫₀ᵀ ( w y² z'² + w y² Q_ℓ z² ) dt = [ w y² z z' ]₀ᵀ = 0 ;                                                   (2.5)

the boundary term vanishes because w y² = O(t⁶), z = t^{ℓ−2}e, so z z' = O(t^{2ℓ−5}) for ℓ ≥ 3 and O(t) for ℓ = 2; the same holds at T.
If m < 3, or ℓ ≥ 3, then Q_ℓ > 0 and z = 0. If m = 3 and ℓ = 2, then z is constant and either z = 0 or Q_2 ≡ 0, that is K_θ ≡ λ/5. In the
second case take t* in (0,T) with a'(t*) = 0. The second equation in (2.1) gives a''/a = K_θ − λ = −4λ/5 at t*. But differentiating 1 − a'² = λa²/5 twice gives a''² = −λaa''/5 at t*, so a''/a is 0 or −λ/5
there, a contradiction. Hence χ ≡ 0.

Now H₀ = 0 and Ψ is constant. The (Y-trace) angular equation is then −(ℓ−1)(ℓ+2) b Ψ = 0, so Ψ = 0, h̃ = 0, ṽ = 0, and (h,v) = −(L_ξg₀, ξu₀) off the poles.

*Poles.* In each of (a)-(d) we get L_ξg₀ = −h off the poles with ξ **bounded**. The distribution T = L_ξg₀ + h is then supported at the poles. Test it near a pole with ψ(x/ε), ψ any fixed smooth compactly supported tensor: since ξ and h are
bounded, |⟨T,ψ(·/ε)⟩| ≤ C ∫ (|∇(ψ(x/ε))| + |ψ(x/ε)|) dx = O(ε²). A nonzero finite combination of derivatives of a Dirac mass cannot satisfy this for all ψ, so T = 0. Hence δL_ξg₀ = −δh is smooth on S³, and ξ is
smooth by elliptic regularity. In case (a), |ξ| ≤ |ξ₀Y| + a|ξ₁||∇̂Y| is bounded because ξ₀ = t^{ℓ−1}e and ξ₁ = t^{ℓ−2}e.

(b) *Axial part, ℓ ≥ 2.* h = w₁(dt⊗S + S⊗dt) + a²w₂(∇̂_AS_B + ∇̂_BS_A), v = 0. The field ξ♭ = −a²w₂S removes w₂. In this gauge the (t,S) equation is algebraic,
(ℓ−1)(ℓ+2)/(2a²)·b·w₁ = 0. So the new w₁ is 0 and h is pure gauge. For ℓ ≥ 2 the tensor ∇̂_AS_B + ∇̂_BS_A is not identically zero, so |h| bounded gives w₂ bounded, and |ξ| = a|w₂||S| is bounded.

(c) *Axial part, ℓ = 1.* S is a Killing form of S², so h = w₁(dt⊗S + S⊗dt). By parity (axial tensors of degree 1 have even Taylor polynomials and no constant one) w₁ = O(t³) at the poles.
ξ♭ = a²cS with c' = −w₁/a² gives h = −L_ξg₀; c is smooth and even at both poles, and ξu₀ = 0.

(d) *Polar part, ℓ = 1.* Here ∇̂²Y = −Yγ, so there is no G and no trace-free equation; the two gauge functions are used instead.
Take ξ₀ = b^{−m}(C − ∫₀ᵗ b^m(H₀/2 + mV/b)) and ξ₁' = −(H₁+ξ₀)/a². After adding L_ξg₀ we have H₁ = 0 and H₀ = −2mχ, where bχ = V + ξ₀b', and (2.3) holds
(check_R1.py, ℓ = 1). The remaining freedom is C and an additive constant C₁ in ξ₁: C changes χ by C b'/b^{m+1}, and C₁ changes K by −2C₁. For ℓ = 1 the angular trace equation does not contain Ψ; it is
m(m+1)a²b'χ' + (…)χ = 0, and χ₁ = b'/b^{m+1} solves it (check_R1.py). So χ = cχ₁ on an interval where b' ≠ 0, hence on (0,T), since both solve the second-order equation in (2.3). A suitable C gives χ ≡ 0. Then H₀ = 0, Ψ is constant,
K = −2Ψ is constant, and C₁ removes it. So h̃ = 0, ṽ = 0. (No condition at the poles was used: modes of degree 1 are pure gauge on every background (2.1).) ξ₀ is bounded because b has a positive minimum, and ξ₁ = O(1/t) at both poles, so |ξ| ≤ |ξ₀Y| + a|ξ₁||∇̂Y| is bounded. ∎

### 2.4 The homogeneous solution
Let u₀ = c be constant, so g₀ is round with Ric = λg₀, and let (h,v) solve the linearised equation with δh = 0: c(DRic(h) − λh) = m Hess v. The linearised contracted Bianchi identity applied to
DRic(h) − λh gives δHess v + ½ d tr Hess v = 0 with δ = −div, i.e. d(Δv + 2λv) = 0. The eigenvalues of −Δ are j(j+2)λ/2, and j(j+2) = 4 has no integer solution, so v is
constant. Then DRic(h) = λh, δh = 0. The trace gives −Δ tr h = λ tr h, and j(j+2) = 2 has no solution, so tr h = 0. For TT tensors the equation is Δ_L h = 2λh with
Δ_L = ∇*∇ + 3λ on this space, so ∇*∇h = −λh and h = 0. The kernel in the slice consists of (0, const), which is SO(4)-invariant.

### 2.5 From the kernel to all nearby solutions
Let 𝒢 be SO(3) acting on S³ as in (1.2) if u₀ is nonconstant, and SO(4) if u₀ is constant. All norms are built from g₀, so they and all balls below are 𝒢-invariant. δ = −div and δ* are taken at g₀.

*Slice.* **Claim.** There are ε₁, C > 0 depending only on g₀ and α such that for every smooth g = g₀ + k with ‖k‖_{C^{2,α}} < ε₁ there is a smooth vector field X with ‖X‖_{C^{3,α}} ≤ C‖k‖_{C^{2,α}} and
δ(φ_X^*g) = 0, where φ_X(p) = exp_p X(p) (exp of g₀), and φ_X is a diffeomorphism of S³. (The last point: for ε₁ small, X is so small in C¹ that φ_X is a local diffeomorphism, hence a covering map of S³, hence a diffeomorphism.)

(The smallness must be in C^{2,α} only, uniformly in k. The inverse function theorem as in the proof of [GV, Lemma 2.10] needs one more derivative of k for this, so we argue directly.)
Let 𝒫 = δL_{(·)}g₀, which is elliptic and self-adjoint with kernel the Killing fields; let ω_1,…,ω_r be a basis of the Killing 1-forms. Since δg₀ = 0,

    δ(φ_X^*g) = 𝒫X + 𝒬(X) + B_k(X) ,     𝒬(X) = δ(φ_X^*g₀) − 𝒫X ,     B_k(X) = δ(φ_X^*k) .

 (i) 𝒬 is a smooth function of (x, X, ∇X, ∇²X), affine in ∇²X, vanishing to second order at X = 0. So ‖𝒬(X) − 𝒬(X')‖_{C^{0,α}} ≤ C(‖X‖+‖X'‖)‖X−X'‖ with C^{2,α} norms on the right, for X, X' in the unit ball of C^{2,α}.
 (ii) B_k is linear in k and contains k∘φ_X and (∂k)∘φ_X, but no second derivatives of k. The difference (∂k)∘φ_X − (∂k)∘φ_{X'} is an integral over s of (∂²k)∘φ_{X_s} contracted with ∂_sφ_{X_s}, X_s = X'+s(X−X'). Therefore
     ‖B_k(X) − B_k(X')‖_{C^{0,α}} ≤ C‖k‖_{C^{2,α}}‖X−X'‖_{C^{2,α}} and ‖B_k(0)‖_{C^{0,α}} ≤ C‖k‖_{C^{2,α}}.
 (iii) (X,c) ↦ 𝒫X + Σc_iω_i is an isomorphism from (C^{2,α} ∩ {Killing fields}^⊥) × R^r to C^{0,α}. So 𝒫X + 𝒬(X) + B_k(X) + Σc_iω_i = 0 is a fixed point problem for a contraction on a ball of radius C‖k‖_{C^{2,α}} once ‖k‖_{C^{2,α}} < ε₁.
     Its solution satisfies ‖X‖_{C^{2,α}} ≤ C‖k‖_{C^{2,α}}. Pairing with ω_j gives Σ_i c_i⟨ω_i,ω_j⟩ = −⟨δ(φ_X^*g), ω_j⟩ = −⟨φ_X^*g, δ*ω_j⟩ = 0, so c = 0.
 (iv) δ(φ_X^*g) = 0 is a quasilinear system for X with smooth coefficients, elliptic because X and k are small in C^{2,α}; so X is smooth. The Schauder estimate for 𝒫, with ‖𝒬(X)‖_{C^{1,α}} ≤ C‖X‖_{C^{2,α}}‖X‖_{C^{3,α}} and
     ‖B_k(X)‖_{C^{1,α}} ≤ C‖k‖_{C^{2,α}}(1 + ‖X‖_{C^{3,α}}), gives ‖X‖_{C^{3,α}} ≤ C‖k‖_{C^{2,α}} after absorbing the small terms. This proves the claim.

Consequently φ_X^*g − g₀ and φ_X^*u − u₀ are bounded in C^{2,α} by C(‖g−g₀‖_{C^{2,α}} + ‖u−u₀‖_{C^{2,α}}), and they are smooth.

*Equation.* On x = (h,v) ∈ C^{2,α} set Φ(x; m, λ) = ( u(Ric_g − λg) − m Hess_g u , δ*δh ) with g = g₀+h, u = u₀+v; Φ takes values in C^{0,α}.
Its derivative 𝓛 at x = 0 is a second-order operator with injective principal symbol: at a covector η ≠ 0, the second component forces h(η) = 0, then the first gives
|η|²h = −η⊗η (tr h + 2m v/u₀) up to sign conventions, so h is a multiple of η⊗η, which with h(η) = 0 gives h = 0 and then v = 0. So 𝓛*𝓛 is elliptic, 𝓚 = ker 𝓛 is finite-dimensional and consists of smooth elements, and Π = 𝓛G𝓛*,
with G the Green operator of 𝓛*𝓛 (zero on 𝓚, inverse on 𝓚^⊥), is a zero-order pseudodifferential projection onto the range of 𝓛, bounded on C^{0,α} and 𝒢-equivariant.

*Kernel.* If (h,v) ∈ 𝓚 then δ*δh = 0, so ‖δh‖² = 0. 𝓚 is finite-dimensional and 𝒢-invariant; decompose it under 𝒢. For 𝒢 = SO(3) the parts of degree ℓ ≥ 1 are, by Lemma 2, of the form (L_ξg₀, ξu₀) with δL_ξg₀ = 0, hence ξ is Killing and
h = 0. Every isometry ψ of g₀ preserves u₀: by the trace of (E_m), u₀ and u₀∘ψ are positive solutions of −mΔu + (R−3λ)u = 0, so both are ground states, which are unique up to a factor, and the factor is 1 because the maxima agree. Hence ξu₀ = 0. So 𝓚 has no part of degree ℓ ≥ 1,
that is, 𝓚 consists of 𝒢-invariant elements.
For 𝒢 = SO(4) this is 2.4.

*Conclusion.* ΠΦ has at (0; m₀, λ₀) the surjective partial derivative 𝓛 : C^{2,α} → ran 𝓛 ∩ C^{0,α} with kernel 𝓚. By the implicit function theorem its zeros near (0; m₀, λ₀) are x = k + ζ(k, m, λ) with k ∈ 𝓚 and ζ in the
L²-complement of 𝓚, unique and hence 𝒢-equivariant. All k are 𝒢-invariant, so all these x are. Every smooth solution that is C^{2,α}-close to (g₀,u₀) becomes, after the slice diffeomorphism φ_X, a smooth zero x of Φ that is C^{2,α}-close to 0, hence one of these. So it is SO(3)-invariant
for the standard action. A smooth SO(3)-invariant metric on S³ has the form (1.2) (there is no invariant 1-form on S²). This proves Theorem 1. ∎

*Corollary 1.* Let I be the set of elements of 𝒮 with an LCF metric. It is closed in 𝒮, because the Cotton tensor depends continuously on g in C³. It is open in 𝒮: an LCF solution on S³ is rotationally symmetric (Section 1), so Theorem 1 applies. It is not empty, so I = 𝒮. A
bifurcation from an LCF solution would give non-LCF solutions C^{2,α}-close to it, which Theorem 1 excludes. ∎

### 2.6 The three models
Let m > 1 be real, μ = m−1, β = √((m−1)/(m+1)). In the form (1.2), on an open interval, the models are

    cone (λ = 0):          a = t/√(m+1) ,       b = βt ,          0 < t < ∞ ;
    sine-cone (λ = m+2):   a = sin t/√(m+1) ,   b = β sin t ,     0 < t < π ;
    bowl (λ = 0):          the solution of (2.1) that is regular at the pole t = 0 with b(0) = 1 .

For a rotationally symmetric pair (g,u) put G = u^{−2}g and let s be the arc length of G along the meridians: ds = dt/b, G = ds² + (a/b)²γ. On the cone s = β^{−1} log t, and translations in s are homotheties.
In the variables p = a'b/a, q = b', Λ = λb² the equations (2.1) become the autonomous system (check_uniform.py)

    p_s = −p² + (m+1)pq − m(m−1)(1−q²)/2 + (m−1)Λ/2 ,   q_s = (m−1)(1−q²) − 2pq − Λ ,   Λ_s = 2qΛ ,
    (b/a)² = p² + 2mpq − m(m−1)(1−q²)/2 + (m+1)Λ/2 .                                                                (2.6)

The cone is the fixed point P = (β,β,0). The characteristic polynomial there is (x−2β)(x²+(m+1)βx+2(m+1)β²). So P is hyperbolic, its stable manifold is locally the invariant plane {Λ = 0}, and its unstable manifold is a curve. The half of this curve with Λ > 0 is the sine-cone; it ends at −P = (−β,−β,0), which is the cone run through in the
other direction. So both ends of the sine-cone are asymptotic to the cone.

*The bowl.* It exists for all t > 0, b' > 0 and 0 < a' < 1 for t > 0, and (p,q) → (β,β) exponentially in s for s → ∞. *Proof.* At the pole b''/b = (m−1)/(3b²) > 0, and b'' > 0 wherever b' = 0, so b' > 0. The expansion at the pole gives a'''(0) = −(m−1)m/(6b(0)²) < 0, so a' < 1 for small t. Where a' = 1 we have a''/a = −mb'/(ab) < 0, and where a' = 0
we have a''/a = 1/a² > 0; so a' stays in (0,1). For the limit let N = m+2, v = a²b^m, ξ = v'/v = 2a'/a + mb'/b > 0 and W = v^{1/N}ξ. With λ = 0 (check_uniform.py)

    W' = −(2m/N) v^{1/N} (a'/a − b'/b)² ≤ 0 ,        ξ² = 2(a'/a)² + m(b'/b)² + 2/a² + m(m−1)/b² .

So W is bounded for s ≥ s₀. From W² ≥ 2(b/a)^{2m/N} + m(m−1)(a/b)^{4/N} the quotient a/b stays in a compact subset of (0,∞), and p², q² ≤ b²ξ² = W²(b/a)^{4/N} are bounded. So the trajectory exists for all s. On its ω-limit set W is constant (LaSalle), so p = q there, and p_s = q_s gives 2q² = (m−1)(1−q²). As p, q > 0, the ω-limit set is {P}, and
the convergence is exponential because P is hyperbolic. Since b_s = qb, also t = ∫b ds → ∞. ∎

*The linearised equation on the models.* On the cone and on the sine-cone the coefficients in (2.3) are (check_cone.py)

    cone:  p = (m+2)/t ,  r = −(m+1)(ℓ−1)(ℓ+2)/t² ;        sine-cone:  p = (m+2)cot t ,  r = −(m+1)(ℓ−1)(ℓ+2)/sin²t − 2m .          (2.7)

On the cone χ = t^σ with σ² + (m+1)σ − (m+1)(ℓ−1)(ℓ+2) = 0. For ℓ ≥ 2 the exponents are real, σ₊ > 0 > σ₋, and σ₋ = −(m+1) − σ₊ < −(m+1). (For comparison, rotationally symmetric perturbations of the cone have exponents x² + (m+1)x + 2(m+1) = 0, complex for m < 7. This oscillation is what produces infinitely many LCF solutions near the sine-cone.
It is absent in all degrees ℓ ≥ 1; degree 1 is pure gauge by 2.3 (d).)

### 2.7 Proof of Theorem 3
*Conventions.* Let (g₀,u₀) = (dt²+a²γ, b) be rotationally symmetric, on S³ or a model, not necessarily a solution. Functions, vector fields and tensors are decomposed into degrees and polar/axial parts as in 2.3. dt⊙η = dt⊗η + η⊗dt. R₁, R₂, R₃ are the rotation fields of S², and ♭ is taken with respect to γ. The *rotation part* is the axial part of
degree 1: Σf^j(t)R_j for vector fields, dt⊙Σw^j(t)R_j^♭ for symmetric 2-tensors, 0 for functions. 𝒫₁ is the projection that removes the part of degree 0 and the rotation part; "of type 𝒫₁" means in the range of 𝒫₁. These projections are averages over O(3), so they are bounded on C^{k,α}(G₀) with a bound that does not depend on (g₀,u₀), and
they commute with O(3)-equivariant operators. All norms are taken with respect to G₀ = u₀^{−2}g₀. For h = u₀²k, v = u₀w let

    𝓛(k,w) = derivative of Ric_g − λg − (m/u)Hess_g u at (g₀,u₀) in direction (h,v) ,     𝔅(k) = u₀³ div_{g₀}(u₀^{−3}h) .            (2.8)

Both are unchanged under (g₀,u₀,λ) → (c²g₀,cu₀,c^{−2}λ).

**Step 1. Rigidity of the models.**

**Claim A.** *Let (N,g,u) be a model, G = u^{−2}g.*
 (i) *Every Killing field on a connected SO(3)-invariant open subset of N is a rotation field Σc_jR_j with constant c_j.*
 (ii) *A vector field X on N of type 𝒫₁ with |X|_G bounded and div_g(u^{−3}L_Xg) = 0 is 0.*
 (iii) *If (k,w) on N is of type 𝒫₁, bounded in C^{2,α}(G), 𝓛(k,w) = 0 and 𝔅(k) = 0, then (k,w) = 0.*

*Proof.* The equations are O(3)-equivariant, so it is enough to treat one degree, one parity and one harmonic Y at a time.
(i) Degree 0: ξ = f∂_t gives f' = 0 and a'f = 0, so f = 0. Rotation part: f^j' = 0. For ℓ ≥ 2 the trace-free angular part of L_ξg = 0 gives ξ₁ = 0 in the polar case, then ξ₀ = 0 by the dt⊙dY part, and c = 0 in the axial case ξ^♭ = a²c(t)S. For ℓ = 1, polar, (2.2) gives ξ₀ = const, ξ₁ = a'ξ₀/a and ξ₁' = −ξ₀/a², so ξ₀(aa''−a'²+1) = 0.
The bracket is m/(m+1) on the cone and on the sine-cone (check_uniform.py). On the bowl it tends to m/(m+1) for t → ∞, and it is real analytic in t > 0, so it does not vanish on any interval. So ξ₀ = 0 and ξ₁ = 0.
(ii) The equation is elliptic with bounded coefficients on G-balls of radius 1, so all derivatives of X are bounded. Since u^{−3}dvol_g = dvol_G, pairing with X shows that ½∫|L_Xg|²_g dvol_G over a piece s₁ < s < s₂ is a boundary term, bounded by C sup|L_Xg|_g|X|_G ≤ C'. So ∫_N|L_Xg|²_g dvol_G < ∞. All ends of N are asymptotic to the cone.
Translates X(s+s_j,·) with s_j → ±∞ have subsequences that converge to a bounded field X_∞ of type 𝒫₁ on the cone with L_{X_∞}g = 0, and X_∞ = 0 by (i). So X → 0 at the ends together with its derivatives, the boundary terms tend to 0, L_Xg = 0, and X = 0 by (i).
(iii) (k,w) is smooth, since (𝓛,∇𝔅) has injective principal symbol (see Step 3). We show (h,v) = (L_ξg, ξu) with a field ξ of type 𝒫₁ and |ξ|_G bounded. Then 𝔅(k) = 0 is the equation of (ii), so ξ = 0 and (k,w) = 0.
   *Axial, ℓ ≥ 2.* By 2.3 (b), ξ^♭ = ±a²w₂S. As |h|_g is bounded, w₂ is bounded, so |ξ|_g ≤ Ca ≤ C'u.
   *Polar, ℓ ≥ 2.* Reduce as in 2.3 (a) with ξ₁ = −G/2, ξ₀ = −H₁ − a²ξ₁'. The bounds on k and its first derivatives give |ξ₁| ≤ C and |ξ₀| ≤ Cu. So |ξ|_G is bounded, and so is χ = (V+ξ₀b')/b, which solves (2.3). We show χ = 0.
   Cone: χ = At^{σ₊} + Bt^{σ₋} is bounded for t → 0 and t → ∞ only if A = B = 0. Sine-cone: near both ends bounded solutions are O(t^{σ₊}), respectively O((π−t)^{σ₊}); so ∫a²b^m(χ'² − rχ²)dt = 0 without boundary terms, and r < 0. Bowl: at t = 0 all is as in 2.3. For t → ∞ we have tp = m+2+O(t^{−η}) and
   t²r = −(m+1)(ℓ−1)(ℓ+2)+O(t^{−η}) with some η > 0, because (p,q) → (β,β) exponentially in s; so each solution is asymptotic to a multiple of t^{σ₊} or of t^{σ₋}, and the bounded χ is O(t^{σ₋}) with χ' = O(t^{σ₋−1}). In (2.5) on [0,R] the boundary term at R is w(χχ' − χ²y'/y) = O(R^{m+1+2σ₋}) → 0.
   For λ = 0 (2.4) reads Q_ℓ = (ℓ(ℓ+1)−6)/a² + (6+2/m)(1−a'²)/a², which is ≥ 0. So z = χb^{m+1}/a² is constant, and z = O(t^{σ₋+m−1}) → 0. In all three cases χ = 0; then H₀ = 0, Ψ is constant, and the trace equation gives Ψ = 0 as in 2.3 (a).
   *Polar, ℓ = 1.* By 2.3 (d), (h,v) = (L_ξg, ξu) for a field ξ on N without the pole, and at the pole of the bowl ξ is bounded, hence smooth by the paragraph "Poles". By (2.2), ξ₀ = V/b' and ξ₁ = a'ξ₀/a − K/2. At an end b' → ±β ≠ 0, so |ξ₀| ≤ Cu and |ξ₁| ≤ C there, and |ξ|_G is bounded. ∎

**Step 2. A rotationally symmetric background.** Suppose that Theorem 3 is false. Then there are solutions (g_i,u_i) on S³, not rotationally symmetric, that are δ_i-close to a model at every point, with δ_i → 0. If the marked point y of a sine-cone or a bowl runs to an end, then the pointed models, scaled by u_N(y) = 1, converge to the cone. So the set of pointed models
is compact, and for every choice of points x_i ∈ S³ we get, after passing to a subsequence,

    (S³, u_i(x_i)^{−2}g_i, u_i/u_i(x_i), x_i)  →  a pointed model, in C^{2,α} on compact sets, after composition with C^{3,α} diffeomorphisms.          (2.9)

By (E_m) then also λ_iu_i(x_i)² → λ_N, the constant λ of the scaled model.

**Claim B.** *For large i there are smooth SO(3)-invariant pairs (g₀^i,u₀^i) on S³, with S³ written as [0,T_i]×S² with the ends collapsed, and C^{3,α} diffeomorphisms Ψ_i of S³ such that*
 (i) *ε_i := ‖(u₀^i)^{−2}(Ψ_i^*g_i − g₀^i)‖_{C^{2,α}} + ‖Ψ_i^*u_i/u₀^i − 1‖_{C^{2,α}} → 0 ;*
 (ii) *for all t_i ∈ [0,T_i] a subsequence of (g₀^i,u₀^i), scaled by u₀^i(t_i) and seen from the slice t_i, converges smoothly on compact sets to a model, by SO(3)-equivariant maps.*

*Proof.* *Homotheties.* Let F be a diffeomorphism from a connected SO(3)-invariant open subset of a model N onto an open subset of a model N' that maps (g_N,u_N) to a multiple (c²g_{N'},cu_{N'}). If R'_1, R'_2, R'_3 are the rotation fields of N', the pull-backs F^*R'_j are Killing fields, so by Claim A (i) they are rotation fields of N, and they span these. So F maps each slice {t}×S²
into a slice, and onto it, because the image is open and compact in the slice. F does this isometrically up to a factor, and it maps the orthogonal trajectories of the slices to such trajectories.
So F(s,ω) = (±s+c',Aω) with a constant c' and a constant A ∈ O(3).
*Charts.* Fix a large number L. For large i every x ∈ S³ has a chart ψ_x as in the definition of δ_i-closeness, defined on the slab {|s−s(y)| < 4L}, or, if a pole of a bowl lies within distance 4L, on the ball {s < s(y)+4L}. Where two charts overlap in a slab of s-length ≥ 1, the transition map is C^{3,α}-close to a homothety (±s+c',Aω), uniformly for i → ∞.
Otherwise there is a sequence of overlaps for which this fails; seen from points in the overlaps, the transition maps are homotheties between two sequences of metrics that both converge in C^{2,α}, so by the transformation formula of the Christoffel symbols they converge in C^{3,α} to a homothety between models, a contradiction.
Start with any chart ψ₀. At each end of it that is not closed by a pole, continue with a chart ψ₁ centred at a point at s-distance 3L from the centre, and compose ψ₁ with a map (±s+c',Aω) so that the transition map from ψ₀ to ψ₁ is close to the identity; and so on. The chain cannot close up: let Σ be the slice through the centre of the new chart ψ_{j+1}. The union of the earlier pieces before Σ and the part of ψ_{j+1} beyond Σ are connected and do not meet Σ, and since the transition map is close to the identity they lie on different sides of Σ. Σ separates S³, so they are disjoint. It cannot branch, because a slab has two ends and a ball has one.
(If ψ_{j+1} is a bowl chart, its pole is not on the side of ψ_j, unless it is the pole of ψ_j: otherwise a slab of ψ_j of length about 7L would lie in a ball of radius about 4L around the pole of the bowl, which contradicts the volumes.)
Every step adds a fixed amount of G_i-volume, so the chain stops after finitely many steps, on both sides at a pole. The union of the charts is open and closed, so it is S³, and s becomes a coordinate on all of it. (After the gluing below, s and t are redefined as the arc lengths of G₀ and g₀; this changes them by factors close to 1.)
*Gluing.* In the overlap of consecutive charts ψ_j, ψ_{j+1} let χ(s) be a cut-off function that goes from 0 to 1 on an interval of length 1. Put Ψ_i = ψ_j∘E, E(p) = exp_p( χ(s) exp_p^{−1}(ψ_j^{−1}ψ_{j+1}(p)) ), which is ψ_j where χ = 0 and ψ_{j+1} where χ = 1. Let (g₀^i,u₀^i) be the models (scaled back) of the charts, joined in the overlaps by
u₀ = (1−χ)u_j+χu_{j+1} and g₀ = (1−χ)g_j+χg_{j+1}. On an overlap both models are C^{2,α}-close to the same pair, and all their derivatives are bounded, so they are close in every C^k. This gives (i) and (ii). Ψ_i is a local diffeomorphism of S³, hence a covering, hence a diffeomorphism. ∎

From now on i is large, (g₀,u₀) = (g₀^i,u₀^i) = (dt²+a²γ, b), g = Ψ_i^*g_i, u = Ψ_i^*u_i, ε = ε_i, and "uniform" means independent of i. By (ii) and compactness the metrics G₀ have uniformly bounded geometry, all derivatives of log u₀ are uniformly bounded, a/b ≤ C, and a/b ≥ 1/C at s-distance ≥ 1 from the two poles.
So the coefficients of 𝓛 and 𝔅 are uniformly bounded.

**Step 3. Uniform estimates.**

**Claim C.** *For large i, with C independent of i,*

    ‖X‖_{C^{3,α}} ≤ C‖𝒬X‖_{C^{1,α}} ,   𝒬X := 𝔅(u₀^{−2}L_Xg₀) ,        for X of type 𝒫₁,                                    (2.10)
    ‖(k,w)‖_{C^{2,α}} ≤ C‖𝓛(k,w)‖_{C^{0,α}}        for (k,w) of type 𝒫₁ with 𝔅(k) = 0,                                (2.11)

*and 𝒬 is an isomorphism from the C^{3,α} fields of type 𝒫₁ to the C^{1,α} fields of type 𝒫₁.*

*Proof.* 𝒬 is elliptic. (𝓛,∇𝔅) has injective principal symbol by the computation in 2.5 (now the second component gives k(η) = 0). So both estimates hold with an additional sup|X|, sup|(k,w)| on the right, uniformly (interior Schauder estimates; for the overdetermined system (𝓛,∇𝔅) those of Douglis and Nirenberg for systems with injective symbol). If (2.10) or (2.11) failed for a sequence i → ∞, there would be X_i or (k_i,w_i) with sup norm 1, bounded in C^{3,α} or C^{2,α}, and
right side → 0. Look from points where the norm is ≥ ½ and pass to a limit by Claim B (ii). The limit lives on a model, is nonzero, bounded and of type 𝒫₁, and contradicts Claim A (ii) or (iii). Since ∫u₀^{−3}⟨𝒬X,Y⟩dvol_{g₀} = −½∫u₀^{−3}⟨L_Xg₀,L_Yg₀⟩dvol_{g₀}, 𝒬 is self-adjoint for a weighted pairing;
its kernel on type 𝒫₁ is 0, so it is an isomorphism. ∎

**Step 4. Gauge.** Let h⁰ = g − g₀, so ‖u₀^{−2}h⁰‖_{C^{2,α}} ≤ ε. A rotation can accumulate along a long neck, so the rotation part cannot be removed by a small diffeomorphism. We use a *twist* φ_A(t,ω) = (t,A(t)ω), A : [0,T] → SO(3) constant near the poles. Put Ω = A'A^{−1} and let R_Ω be the rotation field ω ↦ Ωω.
For ĝ = g₀ + ĥ, ĥ = ĥ_tt dt² + dt⊙η + ĥ_S, we have dφ_A(∂_t) = ∂_t + R_Ω, hence

    φ_A^*ĝ − g₀ = r_A S ,    S = ĥ + a²dt⊙R_Ω^♭ + [2η(R_Ω) + ĥ_S(R_Ω,R_Ω) + a²|R_Ω|²]dt² + dt⊙ĥ_S(R_Ω,·) ,                 (2.12)

where r_A rotates the components S_tt, S_{t·}, S_S on the slice t by A(t). From ∂_t(r_AS) = r_A(∂_tS + L_{R_Ω}S) (L_{R_Ω} taken slicewise) we get 𝔅(u₀^{−2}r_AS) = r_A[𝔅(u₀^{−2}S) + E(Ω,S)] with E(Ω,S) = R_Ω(S_tt)dt + L_{R_Ω}(S_{t·}), because S_tt and S_{t·} are the only components whose t-derivative occurs in 𝔅. If Ω vanishes near the poles, then ‖E(Ω,S)‖_{C^{1,α}} ≤ C‖bΩ‖_{C^{1,α}}‖u₀^{−2}S‖_{C^{2,α}}.
r_A and L_{R_Ω} act slice by slice through SO(3), so they commute with 𝒫₁ and preserve the rotation part. So

    k = u₀^{−2}(φ_A^*ĝ − g₀) has rotation part 0 and 𝔅(𝒫₁k) = 0   ⇔   S has rotation part 0 and 𝔅(u₀^{−2}𝒫₁S) + E(Ω,𝒫₁S) = 0 .        (2.13)

Take ĝ = φ_X^*g with φ_X(p) = exp_p X(p), exp of G₀, and X = X₁ + Z, X₁ of type 𝒫₁, Z = Σf^jR_j. The rotation part of L_Xg₀ + a²dt⊙R_Ω^♭ is a²dt⊙Σ(f^j'+Ω^j)R_j^♭.

*Solving for the rotation part.* Let η₁(s) be a cut-off function, 1 at s-distance ≤ 1 from the poles and 0 at distance ≥ 2. For a rotation part dt⊙Σw^jR_j^♭ in C^{2,α} let 𝒮(w) = (f,Ω) be given by f' = −η₁w/a², f = 0 where η₁ = 0, Ω = −(1−η₁)w/a². Then f'+Ω = −w/a². With W = ‖u₀^{−2}(dt⊙Σw^jR_j^♭)‖_{C^{2,α}} we have
‖Z‖_{C^{3,α}} + ‖bΩ‖_{C^{2,α}} ≤ CW. For Ω, and for f away from the poles, this is clear, since b/a is bounded there. At a pole let r be the s-distance. By parity, as in 2.3 (c), the second Taylor polynomial of an axial tensor of degree 1 is purely quadratic, so |w|/a ≤ CWr². Near a pole the scaled background is close to a bowl by Claim B (ii), and there d(a/b)/ds = a' − (a/b)b' is 1 at the pole; so a ≥ br/C for r ≤ 2. This gives |f'| = |w|/a² ≤ CWr/b, and |f| ≤ CW after integration over dt = b ds.
L_Zg₀ = −dt⊙Σw^jR_j^♭ where η₁ = 1; by the argument "Poles" (with a right side in C^{2,α}) this holds across the pole, and elliptic regularity bounds Z in C^{3,α}.

*Fixed point.* Let 𝔹 be the set of all (X₁,f,Ω) with X₁ of type 𝒫₁, f = 0 at s-distance ≥ 2 from the poles, Ω = 0 at s-distance ≤ 1 from the poles, and ‖X₁‖_{C^{3,α}} + ‖Z‖_{C^{3,α}} + ‖bΩ‖_{C^{2,α}} ≤ Kε. On 𝔹 define a map (X₁,f,Ω) ↦ (X̂₁,f̂,Ω̂): with S from (2.12) for ĥ = φ_X^*g − g₀ and S' = S − L_Xg₀ − a²dt⊙R_Ω^♭,

    (f̂,Ω̂) = 𝒮(rotation part of S') ,      X̂₁ = −𝒬^{−1}[ 𝔅(u₀^{−2}𝒫₁S') + E(Ω,𝒫₁S) ] .

At a fixed point the right side of (2.13) holds. S' consists of φ_X^*g₀ − g₀ − L_Xg₀, of φ_X^*h⁰, and of the quadratic terms in (2.12). For ‖X‖_{C^{3,α}} ≤ 1 the C^{2,α} norm of u₀^{−2}φ_X^*h⁰ is at most Cε (no difference of compositions is estimated, so no derivative is lost); the other terms are ≤ CK²ε². So for K large, uniformly, and then i large, 𝔹 is mapped
to itself. 𝔹 is convex, and compact in the topology of C^{3,α'} × C^{3,α'} × C^{2,α'}, α' < α. The map is continuous in this topology: if X_n → X in C^{3,α'} inside 𝔹, then h⁰∘φ_{X_n} is bounded in C^{2,α} and converges uniformly, so it converges in C^{2,α'}; all other terms are clearly continuous, and for the fixed background 𝒬^{−1} is also continuous from C^{1,α'} to C^{3,α'}. By Schauder's theorem there is a fixed point. Let A' = ΩA, A(0) = 1.
Then φ = φ_X∘φ_A is a C^{3,α} diffeomorphism of S³ (for φ_X as in 2.5), and the pair x = (k,w), k = u₀^{−2}(φ^*g − g₀), w = φ^*u/u₀ − 1, satisfies

    ‖x‖_{C^{2,α}} ≤ C'ε ,    rotation part of k = 0 ,    𝔅(𝒫₁k) = 0

(φ_A changes C^{2,α} norms by bounded factors because bΩ is small, and u₀∘φ_A = u₀, so w is small as well).

**Step 5. Conclusion.** Let Φ(x) = Ric_g − λg − (m/u)Hess_g u with g = g₀+u₀²k, u = u₀(1+w). Φ is equivariant under O(3), Φ(x) = 0, and with respect to G₀ it is a smooth function of (x,∇x,∇²x) with uniformly bounded derivatives for |x| ≤ ½. A function has no rotation part, so x = x₀ + x₁ with x₀ of degree 0 and x₁ = 𝒫₁x. Since (g₀,u₀) and x₀ are SO(3)-invariant,
Φ(x₀) is of degree 0 (it need not vanish), so

    0 = 𝒫₁(Φ(x) − Φ(x₀)) = 𝓛x₁ + 𝒫₁∫₀¹ (DΦ(x₀+τx₁) − DΦ(0)) x₁ dτ ,     hence   ‖𝓛x₁‖_{C^{0,α}} ≤ C''ε‖x₁‖_{C^{2,α}} .

By (2.11), ‖x₁‖_{C^{2,α}} ≤ CC''ε‖x₁‖_{C^{2,α}}, so x₁ = 0 for large i. Hence (Ψ_i∘φ)^*g_i and (Ψ_i∘φ)^*u_i are SO(3)-invariant. The maps Ψφ∘A∘(Ψφ)^{−1}, A ∈ SO(3), are isometries of the smooth metric g_i, hence smooth. They form a compact group H isomorphic to SO(3) that acts smoothly on S³ with two fixed points and otherwise 2-spheres as orbits, and preserves u_i.
It remains to bring (g_i,u_i) into the smooth form (1.2). Let p be a fixed point of H. An isometry that fixes p is determined by its differential at p, so H acts on T_pS³ by a faithful orthogonal representation; this is the standard one, and exp_p is equivariant. Geodesics from p are orthogonal to the orbits, because ⟨γ',K⟩ is constant along a geodesic γ for every
Killing field K, and K(p) = 0 for the fields of H. An SO(3)-invariant metric on S² is a multiple of γ. So in polar coordinates at p, which are regular up to the second fixed point, g_i = dr² + a(r)²γ and u_i = b(r). So (g_i,u_i) is rotationally symmetric, a contradiction. ∎

### 2.8 Proof of Corollary 2
d and the condition μ = m−1 do not change if (g₀,u₀,λ) and (g,u,λ) are scaled by the same (c²·, c·, c^{−2}·), so let λ = m+2. Suppose the corollary is false. Then there are LCF solutions (g₀^i,u₀^i) and solutions (g_i,u_i) that are not rotationally symmetric with d_i(g_i,u_i) → 0. If u₀^i is constant for infinitely many i, these (g₀^i,u₀^i) are isometric to each other, and
Theorem 1 gives a contradiction. So let (g₀^i,u₀^i) = (dt²+a_i²γ, b_i), b_i not constant, 0 ≤ t ≤ T_i.

*Three facts about nonconstant solutions (1.2) with λ = m+2, μ = m−1.* The first integral of (2.1) and the function F = b'² + λb²/(m+2) − 1 satisfy (check_uniform.py)

    2(1−a'²)/a² + m(m−1)(1−b'²)/b² − 4m a'b'/(ab) = (m+1)λ ,                                                        (2.14)
    F'' + (2a'/a + (m−2)b'/b)F' − 2(m−1)F/b² = 2[ (b''+b)² + 2(a'b'/a+b)² + (m−1)F²/b² ] .                            (2.15)

(1) *a'² + a² ≤ 1 and b'² + b² ≤ 1.* The first is Lemma 1. F is smooth and even at the poles. At a positive maximum of F, a pole included (there F''+2a'F'/a = 3F''), the left side of (2.15) is negative and the right side is not. So F ≤ 0.
(2) *b has no small critical point inside.* If b'(t) = 0, 0 < t < T, then (2.14) and (1) give (m+1)(m+2)b² ≥ m(m−1), i.e. b ≥ b_* with b_* > 0 depending on m only. At a maximum of b, (1.1) gives λb² ≥ μ, so max b² ≥ (m−1)/(m+2) > b_*². Hence every component of {b < b_*} contains exactly one pole, and b is strictly increasing in the distance from this pole there.
(3) *a/b is small only near the poles.* Multiply (2.14) by a² and put ρ = a/b: by (1), 2(1−a'²) ≤ (m+1)(m+2)ρ² + 4mρ. So there is ρ_* > 0 depending on m only such that |a'| ≥ ¾ and |dρ/ds| = |a' − ρb'| ≥ ½ where ρ < ρ_*. So {ρ < ρ'} consists, for every ρ' ≤ ρ_*, of two intervals next to the poles, of s-length ≤ 2ρ'.

*First case: b_i(0) and b_i(T_i) stay above some c > 0 on a subsequence.* By (2), b_i ≥ min(c,b_*). T_i ≤ π because ξ = 2a'/a + mb'/b satisfies ξ' ≤ −ξ²/(m+2) − λ. By (1) and (3) the coefficients of (2.1) are bounded outside any fixed neighbourhood of the poles, and solutions that are regular at a pole depend smoothly on the value of b there. So a subsequence of (g₀^i,u₀^i), with [0,T_i] mapped to the limit interval by a map that is a translation near the poles, converges smoothly
to an LCF solution on S³ (with constant or nonconstant u). The same then holds for (g_i,u_i) in C^{2,α}, and Theorem 1 gives a contradiction.

*Second case: b_i(0) → 0 or b_i(T_i) → 0.* **Claim D.** *For every δ > 0 and i large, (g₀^i,u₀^i) is δ-close to a model at every point.* Then (g_i,u_i) is 2δ-close to a model at every point for large i, because d_i → 0, and Theorem 3 gives a contradiction.
*Proof of Claim D.* Reverse t if necessary, so that e_i = b_i(0) → 0. Scaled by e_i, the solutions converge to the bowl on compact t-sets, since λe_i² → 0. So the trajectory of (2.6) enters any given neighbourhood U of P close to the stable manifold, with 0 < Λ → 0. By the theorem of Hartman and Grobman it stays in U until it leaves U close to the half Λ > 0 of the unstable
manifold, and then it follows the sine-cone for any prescribed s-length, until it is close to −P. There b < b_* and b' < 0, so by (2) b decreases from there to the pole T_i. Hence b_i(T_i) → 0, and the same description holds from the other pole. Now let t_i be points at which the claim fails for some fixed δ, and c_i = b_i(t_i). If c_i is bounded below on a subsequence, t_i lies in the part
that follows the sine-cone (elsewhere b_i → 0). If c_i → 0, let e be the value of b_i at the pole in the component of {b_i < b_*} that contains t_i. If c_i/e is bounded, t_i lies in the part that follows the bowl, because b → ∞ on the bowl and b_i is monotone there. If c_i/e → ∞, the trajectory at t_i lies in U for every U, once i is large. In the three cases (g₀^i,u₀^i), scaled by c_i and
seen from t_i, converges smoothly on compact sets to a sine-cone, to a bowl and to the cone, a contradiction. ∎

*Numerical check, not used in the proof* (check_uniform_num.py). For m = 1.5, 2, 3 the mirror-symmetric solutions were followed down to b(0) between 3·10⁻⁴ and 10⁻³. The bounds (1) and (2) hold for all of them, the profiles approach the sine-cone, and the lowest eigenvalue of the mode equation (2.3) at the scale of G₀ (weight w/b²) stays bounded
away from 0 along each sequence: for ℓ = 2 it is ≥ 1.69, 3.56, 7.82 for m = 1.5, 2, 3, with limits 1.717, 3.637, 8.094; for ℓ = 3 it is larger. This tests only the scalar equation. The third review computed the constants of Claim C for the full system, degrees ℓ ≤ 3, with its own finite-element code (reviews/review3_theorem3.md, Section 5; reviews/work4/uniform_test.py [not included in this package]): they converge
to positive limits as b(0) → 0. The smallest one is the lowest eigenvalue of 𝒬 in polar degree 1, with limits 0.0114, 0.0368, 0.1385 for m = 1.5, 2, 3. The fourth review found the same three numbers on glued backgrounds that are not solutions (reviews/work5/claimC.py [not included in this package]), and measured the distance of the small-tip solutions to the nearest model on balls of radius 4: for m = 2 it is 4.9, 0.52, 0.035,
0.0020 for b(0) = 0.12, 4.7·10⁻³, 1.8·10⁻⁴, 7.1·10⁻⁶. So the tips must be very small before Theorem 3 says something.

### 2.9 Proof of Proposition 4
Let N̄ = N ∪ {p_1,…,p_k} and dν = u^m dvol_g. In the coordinates of the total space of the warped product with an m-dimensional fibre, the equation with λ = 0 says that the (m+3)-dimensional Ricci curvature is 0; for real m the same formulas hold with the Bakry–Émery tensor Ric − (m/u)Hess u = 0 of the measure ν. Let Δ_ν f = Δf + m⟨∇u,∇f⟩/u.

*Geodesics avoid the tips.* N̄ is a complete locally compact length space, so any two points are joined by a minimal geodesic. It does not pass through a p_j in its interior: otherwise, by scaling at p_j, there would be two points of the cone at distance t from the apex, on opposite sides of a minimal geodesic through the apex; but the link S² has radius 1/√(m+1) and diameter
π/√(m+1) < π, so the distance of such points is less than 2t.

*Volume.* For a point q ∈ N the distance r_q satisfies Δ_ν r_q ≤ (m+2)/r_q on N∖{q} in the sense of distributions (Laplacian comparison for the (m+3)-dimensional Bakry–Émery tensor ≥ 0, with Calabi's argument at cut points; all minimal geodesics from q to points of N lie in N). Let q → p_1. Then r = d(p_1,·) satisfies Δ_ν r ≤ (m+2)/r, and f = r²/2 satisfies Δ_ν f ≤ m+3 on N.
Let V(R) = ν({r < R}). Integration of Δ_ν f over {r < R} gives R V'(R) ≤ (m+3)V(R) for almost all R; cut-off functions near the p_j do not contribute, because the ν-measure of the t-ball around p_j is O(t^{m+3}). So V(R)/R^{m+3} is nonincreasing. Let θ be the constant value of this quotient on the cone, with the apex as centre. For R → 0 the quotient tends to θ.
For R → ∞ it tends to θ times the number of ends. So there is one end, the quotient is constant, and Δ_ν f = m+3 on N.

*Equality.* So f is smooth and |∇f|² = 2f. Let y = ⟨∇u,∇f⟩/u. Bochner's formula for ν reads ½Δ_ν|∇f|² − ⟨∇f,∇Δ_νf⟩ = |Hess f|² + m y² + (Ric − (m/u)Hess u)(∇f,∇f). Here the left side is m+3, so

    m+3 = |Hess f|² + m y² ≥ (Δf)²/3 + m y² ≥ (Δf + m y)²/(m+3) = m+3 .

Hence Hess f = g and ⟨∇u,∇f⟩ = u on N, and |∇r| = 1. For small r₀ the level set Σ = {r = r₀} is compact and contained in the punctured neighbourhood of p_1. The backward flow line of ∇r through any x ∈ N is the minimal geodesic from p_1 to x, so it exists until r = 0; if r(x) ≥ r₀ it meets Σ, and if r(x) < r₀ the forward flow line meets Σ, because {0 < r ≤ r₀} contains no other tip. Therefore N = {(r,ω) : ω ∈ Σ, 0 < r < R(ω)} with a lower semicontinuous
function R : Σ → (0,∞], and Hess f = g, ⟨∇u,∇f⟩ = u integrate to g = dr² + r²g_Σ, u = r w(ω). This pair is invariant under r ↦ e^{−τ}r. Rescale the diffeomorphism from the definition of "asymptotic to the cone at p_1" by e^τ, τ → ∞: these maps from the cone to (dr²+r²g_Σ, rw) are bi-Lipschitz with constants tending to 1, so a subsequence converges to a distance-preserving map that sends apex to apex. It is a smooth isometry, so Σ = S² with g_Σ = γ/(m+1), and u/u_cone → 1 gives w = β. So N is an open subset of the cone with the metric and the function of the cone, and it remains to show R ≡ ∞.
If R(ω) < ∞, the curve r ↦ (r,ω), r → R(ω), converges in N̄ to one of the points p_2,…,p_k. Different ω give different points, because distances in N are not smaller than distances in the cone. So R(ω) < ∞ only for finitely many ω. If there were such an ω₀, then for every r₁ > R(ω₀) the points (r₁,ω') ∈ N, ω' → ω₀, ω' ≠ ω₀, would form a Cauchy sequence without
a limit in N; these are infinitely many different points of N̄∖N. This contradicts the assumption that only k points are added. So N is the cone and k = 1. ∎

## 3. Proofs of Theorem 2, Theorem 5, Proposition 6, Theorem 7 and Proposition 8

### 3.1 Part 0: the form of the metric
Divide the circle by the kernel of the action, so that it acts effectively, and let ξ be the generator with period 2π.

*u is invariant.* An isometry ψ of g maps u to another positive solution u∘ψ. Both lie in the kernel of −Δ + (R−3λ)/2 (trace of (E_2)), whose positive ground state is simple, so u∘ψ = cu, and c = 1 by comparing maxima.

*The planes ξ^⊥ are integrable.* The zero set of ξ is a union of finitely many circles, so {ξ ≠ 0} is connected and dense. Near each of its points g = h + N²(dθ + A)² with ξ = ∂_θ, N = |ξ|, h = e^{2a}(dx²+dy²) and A = A₁dx + A₂dy, all independent of θ. Let
w = *(ξ♭∧dξ♭) = N³e^{−2a}(∂_xA₂ − ∂_yA₁), a smooth function on S³. The mixed components of (E_2) between ξ and ξ^⊥ are, up to a nonzero factor, the components of d(w u²) (check_static.py (1)). So w u² is constant. It is 0 at a fixed point, so w ≡ 0 and dA = 0.

*Topology.* For a prime p the subgroup Z_p of the circle acts by orientation-preserving isometries, so its fixed set is a closed 1-dimensional submanifold; by Smith theory it is a mod p homology sphere, hence one circle. It contains the fixed set of the whole circle action, which is not empty and also a closed 1-dimensional
submanifold. So both are the same circle Γ, for every p, and the action is free on S³∖Γ (a proper nontrivial isotropy group is cyclic and contains some Z_p). D = S³/S¹ is a compact surface with boundary Γ, and π₁(S³) → π₁(D) is onto because orbits are connected, so D is a disk.

*Global form.* S³∖Γ → int D is a circle bundle with the flat connection ξ^⊥ over a simply connected base, so it has a global section Σ orthogonal to the orbits, and g = h + N²dθ² there, h being the induced metric of Σ. Near Γ use Fermi coordinates (s,r,ϑ), in which the circle acts by translation of ϑ. A geodesic that
leaves Γ orthogonally is orthogonal to ξ (⟨γ',ξ⟩ is constant along it and ξ = 0 on Γ), so it stays in a leaf of ξ^⊥. Hence Σ is {ϑ = Θ(s)} near Γ with a smooth function Θ, and its closure is a smooth surface with boundary Γ. So h, and N = |ξ| = r·(smooth positive), are smooth up to Γ.

### 3.2 Equations on D
Let f = 1/(Nu²), F = log f, L = log u, q = |dL|²_ĥ, S = N²(μ/u² − λ). All norms, Hessians and Laplacians below are those of ĥ on int D. The equation (E_2) is equivalent to

    Hess f + κ f ĥ = 6 f dL⊗dL ,      ΔL = ⟨dF,dL⟩ + S ,      κ = 3q − |dF|² + N²(μ/u² − 3λ/2) .                 (3.1)

The first is the D-part of (E_2) minus its θθ-part times h, the second is N²/u² times (1.1), the third follows from the trace, the θθ-part and (1.1) (check_orbit.py (1), before using any equation). The third is used only in 3.5, and the second only through the notation S = ΔL − ⟨dF,dL⟩ until then; so (3.2)-(3.4) are consequences of the first equation.

*First derivative of κ.* The trace of the first equation is Δf = 6fq − 2κf. Insert this and the first equation in the commutation formula div Hess f = dΔf + κdf, and use the second equation for ΔL:

    dκ = 6[ q dF + ½dq − 2⟨dF,dL⟩dL − S dL ] .                                                                (3.2)

*Second derivatives.* Where dL ≠ 0,

    Δκ = ⟨ d log q + 2σ dL − dF , dκ ⟩ ,        σ = ⟨dF,dL⟩/q .                                                (3.3)

Proof. Let e₁ = ∇L/|∇L|, e₂ = Je₁ and ω(X) = ⟨D_Xe₁,e₂⟩. From Hess L(X,·) = X(√q)e₁ + √q ω(X)e₂ and its symmetry one reads off ½ d log q − (ΔL/q) dL = *ω, so with S = ΔL − σq, (3.2) becomes

    dκ/(6q) = *ω + dF − σdL .

The Gauss equation dω = −κ dA says div(*ω) = κ. From (3.1), ΔF = 6q − 2κ − |dF|² and Hess F = 6dL⊗dL − κĥ − dF⊗dF, so ⟨dσ,dL⟩ = 6q − κ − σ²q + ½⟨d log q,dF⟩ − σ⟨d log q,dL⟩. Adding up, with ΔL = S + σq,

    div( dκ/(6q) ) = κ + ΔF − ⟨dσ,dL⟩ − σΔL = −|dF|² − ½⟨d log q,dF⟩ + σ⟨d log q,dL⟩ − σS = ⟨ 2σdL − dF , dκ/(6q) ⟩ ,

where the last step inserts (3.2). This is (3.3). (Also check_orbit.py (2), residual exactly 0.)

At a point with dL = 0, (3.2) gives dκ = 0 and Hess κ = 6(H² − (tr H)H) with H = Hess L, because S = ΔL there. By Cayley–Hamilton

    Hess κ = −6 det(Hess L) ĥ      where dL = 0                                                              (3.4)

(det with respect to ĥ; also check_orbit.py (3)).

### 3.3 Part 1
*Boundary values.* κ = N²K_h + NΔ_hN − |∇N|²_h. By part 0 the right side is continuous on D, and N = 0, |∇N|_h = 1 on Γ (g is smooth and θ has period 2π). So κ = −1 on Γ.
(Equivalently κ = R|ξ|²/2 − 2Ric(ξ,ξ) − |∇ξ|²/2 with ξ = ∂_θ, which is smooth on S³ and equals −1 where ξ = 0; check_static.py (3).)

*LCF.* A 3-dimensional metric is LCF if and only if its Cotton tensor C vanishes. On {N > 0}, with a, b, c indices on D, C_{aθθ} = −∂_aκ/2, C_{abc} = (∂_aκ ĥ_bc − ∂_bκ ĥ_ac)/2, and the components not related to these by symmetry are zero (check_static.py (2)). So C = 0 on {N > 0} if and only if dκ = 0.
C is smooth on S³ and {N > 0} is dense, so in that case C = 0 on Γ as well. With κ = −1 on Γ this proves part 1.

### 3.4 Part 2
Let s = sup κ > −1. By the boundary values s is attained, and 𝒞 = {κ = s} is a compact subset of int D. Suppose no point of 𝒞 is critical for u. Near each point of 𝒞, (3.3) is a linear elliptic equation
Δκ = ⟨V,dκ⟩ with a smooth vector field V, so by the strong maximum principle κ = s near it. So 𝒞 is open and closed in int D, 𝒞 = int D, a contradiction to κ = −1 on Γ. So 𝒞 contains a critical point p of u. There Hess κ ≤ 0,
and (3.4) gives det Hess L(p) ≥ 0. At a critical point of u, Hess L is 1/u times the Hessian of u on D, for ĥ as well as for h, so the determinants have the same sign. The case inf κ < −1 is the same with signs reversed, so there det Hess L(p) ≤ 0.
If g is not LCF, then κ ≢ −1 and one of the cases occurs. The degenerate case is settled by the next lemma: at the maximum det Hess L(p) > 0, and at the minimum det Hess L(p) < 0 or Hess L(p) = 0. ∎

**Lemma 3 (degenerate critical points).** Let g be not LCF and let p ∈ int D be a point with du = 0. (a) If Hess L(p) has rank 1, then κ has no local extremum at p. (b) If Hess L(p) = 0, then κ has a strict local minimum at p. (The lemma and its proof were contributed by the reviewer, reviews/review5; checked again here.)

*Proof.* g and u are real analytic in harmonic coordinates [HPW, Prop. 2.8], hence so are h, N = |ξ|, ĥ, κ and L on int D. κ is not constant near p, since otherwise it is constant on D. Use normal coordinates (x,y) of ĥ at p and polar coordinates r, θ; Δ₀ is the flat Laplacian.
(a) Rotate so that L = L(p) + ax²/2 + O(r³), a ≠ 0. By (3.2) and (3.4) κ − κ(p) = k + O(r^{l+1}) with a homogeneous polynomial k ≠ 0 of degree l ≥ 3. Multiply (3.3) by q = a²x² + O(r³): qΔκ = ⟨dq + 2⟨dF,dL⟩dL − q dF, dκ⟩. The terms of lowest order give x Δ₀k = 2∂_xk. With k = r^lΘ(θ), x = r cos θ, this is
(cos⁻²θ Θ')' + l(l−2) cos⁻²θ Θ = 0. For l = 3 a solution is cos³θ, and Green's formula with this function on [−π/2, π/2] gives

    (l−3)(l+1) ∫ Θ cos θ dθ = −3 [ Θ(π/2) + Θ(−π/2) ] .                                                         (3.8)

If l = 3, k is odd and changes sign. If l ≥ 4 and Θ ≥ 0, the left side of (3.8) is ≥ 0 and the right side is ≤ 0, so Θ = 0 on this half circle, and in the same way on the other one: a contradiction. The case Θ ≤ 0 is the same. So k takes both signs near p.
(b) L is not constant (else g is Einstein, hence of constant curvature). Let ℓ, of degree j ≥ 3, be the leading part of L − L(p). At p, S = ΔL − ⟨dF,dL⟩ = 0, so μ = λu(p)² and S = O(r^j). Then ΔL = ⟨dF,dL⟩ + S = O(r^{j−1}) gives Δ₀ℓ = 0, so ℓ = c r^j cos(jθ+θ₀), c ≠ 0, and
q = j²c²r^{2j−2} + O(r^{2j−1}). By (3.2) dκ = 3dq + O(r^{2j−2}), so κ − κ(p) = 3j²c²r^{2j−2} + O(r^{2j−1}). ∎ (check_ring.py (4) tests the identity (3.8).)

*Remark (why this does not finish the circle-symmetric case).* The argument is global, and interior critical circles of u are the only places where it can fail. It cannot be repaired by formulas (3.1)-(3.4) away from one such circle alone, provided the floating-point solutions of Section 4, R3, are genuine: they have a cone angle
2π/K, K not an integer, on one interior circle, satisfy (3.1)-(3.4) and the boundary values elsewhere, and have κ ≢ −1.

### 3.5 Parts 3 and 4
*A bound for N.* On {N > 0} let P = |∇N|² + λN²/4 (norm of h). For solutions (check_ring.py (1))

    Δ_hP + 2⟨d log u,dP⟩ − ⟨d log N,dP⟩ = 2|Hess_h N + (λN/4)h|² + 4( ⟨dN,du⟩/u + λN/4 )² ≥ 0 .                       (3.5)

(This is Bochner's formula for N on the static metric h + u²dΩ²; for rotationally symmetric g it is the identity of Lemma 1.) P is continuous on D with P = 1 on Γ. If P had a value > 1, it would have a maximum s > 1 at an interior point, then P = s on int D by the strong maximum principle, which contradicts the boundary values. So

    |∇N|² ≤ 1 − λN²/4 .                                                                                       (3.6)

*Part 3.* Let du = 0 at p. Then dL = 0, q = 0 and |dF|²_ĥ = |d log N|²_ĥ = |∇N|²_h at p, so the third equation of (3.1) and (3.6) give

    κ(p) = −|∇N|² + N²(μ/u² − 3λ/2) ≥ −1 + N²(μ/u² − 5λ/4) .                                                  (3.7)

*Part 4.* If λ > 0 there are no ends: on an end the asymptotics give |Ric_g| + |Hess_g u|/u = O(t^{−2}), which contradicts (E_2) for t → ∞. If λ = 0, there is at least one end by assumption, and its asymptotics give μ = 1.
By assumption the action preserves u, so the argument of 3.1 applies: w is defined up to sign (𝒩 need not be orientable), (wu²)² is constant and vanishes at a fixed point, hence ξ^⊥ is integrable on {ξ ≠ 0}, which is connected and dense in 𝒩. Near each of its points g = h + N²dθ² with ξ = ∂_θ, so (3.1)-(3.5) and the equality in (3.7) hold on small surfaces transverse to ξ; no global orbit space is needed. The functions
κ = R|ξ|²/2 − 2Ric(ξ,ξ) − |∇ξ|²/2 and P = |∇_ξξ|²/|ξ|² + λ|ξ|²/4 are invariant. κ is smooth on 𝒩, and P extends continuously to Γ = {ξ = 0} (the last lines of 3.1 are local). The action is effective (divide by the kernel) and 𝒩 is connected, so the circle rotates the normal planes of Γ once, and κ = −1, P = 1 on Γ. On the cone with the rotation field κ = −1 and
P = 1 − (2/3)sin²φ ≤ 1 (check_ring.py (3)). κ does not change under scaling and is a polynomial in g, g⁻¹, ξ and at most two derivatives of g; so κ → −1 at the added points and at the ends. For P, which is a quotient, let A = ∇^g − ∇^cone, |A| = o(t⁻¹). Then ∇^g_ξξ = ∇^cone_ξξ + A(ξ,ξ) with |A(ξ,ξ)| ≤ o(t⁻¹)|ξ|² and |ξ| = O(t), so |∇_ξξ|/|ξ| differs from its value on the cone by o(1), uniformly up to the axis. Also λ|ξ|² → 0 at an added point. So lim sup P ≤ 1 at the added points and at the ends. Hence sup P, if it is > 1, and sup κ, inf κ, if they differ from −1, are attained in {ξ ≠ 0}. The arguments for (3.6), (3.7) and
in 3.3 and 3.4 are then the same as before. (On an orbit whose isotropy group acts on the transverse disc by nontrivial rotations du = 0 holds by symmetry; there only the statements on κ and on the Hessian have content.)

Now let λ = 0. By (3.7), κ(p) ≥ −1 + μN²/u² > −1 at every critical point p of u with ξ ≠ 0. By part 2 inf κ < −1 is impossible, so κ ≥ −1. If g is not LCF, then sup κ > −1 is attained at a point p with ξ ≠ 0, du = 0 and det Hess L(p) > 0. The second equation of (3.1) gives ΔL = S = μN²/u² > 0 at p. So Hess L(p) has positive determinant and
positive trace: it is positive definite. At p it is Hess u/u. ∎

*Numerical test, not used in the proof* (check_ring_num.py). For the floating-point solutions of Section 4, R3 (M = 4, one singular circle O, wedge order K), P ≤ 1 holds up to 10⁻⁷. For K = 2.05 (u has a maximum at O) κ+1 lies between −2·10⁻⁵ and its value 0.009 at O, with a residual of 1.5·10⁻⁵ of the solution. For K = 1.81 and 1.69
κ+1 ≤ 0 with the minimum −0.030 and −0.051 at O; there u − u(O) has the leading term r^K cos(K·) with K < 2, whose Hessian has negative determinant. The script prints three more states; they are not used, because κ, a second derivative, is not accurate enough there (for K = 0.87 the error is larger than the values to be tested). O is a singular circle, so this is a test of the formulas and signs, not an instance of the theorem.


### 3.6 Proof of Theorem 5

*Set-up.* The ends give μ = 1, as in 3.5. Make the action effective, let ξ generate it and let Γ = {ξ = 0}. Γ is not empty, since the circle rotates the spheres of an end about an axis. As in 3.5, part 4, {ξ ≠ 0} is connected and dense in 𝒩, and near each of its points g = h + N²dθ², N = |ξ|. On {ξ ≠ 0} put

    n = log N ,   L = log u ,   ζ = dn − 2dL ,   A = |du|² ,   Y = u²|dn|² ,   Z = u²⟨dn,dL⟩ = u⟨dN,du⟩/N ,   𝓛f = Δ_g f + 2⟨dL,df⟩ ,

with the norms of g (in 3.6 the letters A, Y, Z have only this meaning). Since Hess_g u(ξ,ξ) = ½⟨∇|ξ|²,∇u⟩, we have Z = u Hess_g u(ξ,ξ)/|ξ|². At a point of Γ the form Hess_g u is invariant under the rotations of the normal plane, so Z extends continuously to Γ. On the cone A = Z = 1/3. By the C² asymptotics Hess_g u = Hess_cone u_cone + o(t⁻¹) and
|ξ|_g = (1+o(1))|ξ|_cone, so A → 1/3 and Z → 1/3 at every end, uniformly up to the axis.

*Step 1: A ≤ 1.* Let T = A − 1. Bochner's formula with Ric = 2 Hess u/u and uΔu = 1 − A gives

    Δ_g T = 2|Hess_g u|² + 2(T + T²)/u² .                                                                      (3.9)

T → −2/3 at the ends. If T were positive somewhere, it would have a positive maximum; there Δ_gT ≤ 0, but the right side of (3.9) is positive. So A ≤ 1.

*Step 2: Z ≥ 0.* Let Q = u N^{1/2} Z on {ξ ≠ 0} and Q = 0 on Γ. Q is continuous on 𝒩. **Claim:** at a point of {ξ ≠ 0} with dQ = 0 and ζ ≠ 0,

    u² 𝓛Q / (u N^{1/2}) = − [ 8Z² − 12Z³ − 9YZ + 12YZ² − ¾Y²Z + 2(1−A)Y ] / (Y − 4Z + 4A) ,                     (3.10)

where the denominator is u²|ζ|². Suppose that Z < 0 somewhere, so Q < 0 there. {Z ≤ 0} is compact because Z → 1/3 at the ends, so Q has a negative minimum, at a point x with ξ ≠ 0 and Z(x) < 0. There u²|ζ|² = Y − 4Z + 4A > 0, dQ = 0 and 𝓛Q = Δ_gQ ≥ 0. But for Z < 0 every term in the bracket of (3.10) is ≥ 0
(for the last one use Step 1) and 8Z² > 0, so the right side is negative. This is a contradiction. Hence Z ≥ 0 on {ξ ≠ 0}.

*Proof of the claim.* By (E_2) with λ = 0 and μ = 1 the metric g + u²dΩ² on 𝒩×S² is Ricci-flat; 𝓛 is its Laplacian on functions on 𝒩, 𝓛n = 0 and 𝓛L = u⁻². (These are the ξ- and the sphere components of Ric = 0.) Besides their parts on D, the Hessians of n and L for this metric have the entries |dn|² and ⟨dn,dL⟩ in the direction ξ,
and ⟨dn,dL⟩ and |dL|² in each of the two sphere directions. With ρ = ⟨dn,dL⟩ = Z/u², Bochner's formula for ⟨dn,dL⟩ gives

    𝓛ρ = 2⟨Hess_h n, Hess_h L⟩ + 2ρ|dn|² + 4ρ|dL|² − 2ρ/u² ,       Δ_h n = −|dn|² − 2ρ ,       Δ_h L = u⁻² − ρ − 2|dL|² .       (3.11)

The D-part of (E_2) is K_h h = Hess_h N/N + 2 Hess_h u/u. Let U be the trace-free part of Hess_h u/u; the index 0 denotes trace-free parts. Then

    Hess_h n = −2U − (dn²)₀ + ½(Δ_h n)h ,        Hess_h L = U − (dL²)₀ + ½(Δ_h L)h .                             (3.12)

At the given point dQ = 0, that is dZ = −Z(½dn + dL), or u²dρ = −Z(½dn + 3dL). Insert dρ = Hess_h n(∇L,·) + Hess_h L(∇n,·) and (3.12). The result is

    u² U(ζ,·) = (Z − ½(1−A)) dn − Z dL .                                                                      (3.13)

A trace-free symmetric form U on a plane is determined by its value on one vector ζ ≠ 0:

    |U|² = 2|U(ζ,·)|²/|ζ|² ,       U(v,v) = [ 2U(ζ,v)⟨ζ,v⟩ − U(ζ,ζ)|v|² ]/|ζ|² .

So ⟨Hess_h n, Hess_h L⟩ = −2|U|² + 2U(∇L,∇L) − U(∇n,∇n) + ρ² − ½|dn|²|dL|² + ½Δ_hn Δ_hL is a rational function of A, Y, Z and u. Finally 𝓛(u²) = 2 + 4A, hence 𝓛Z = u²𝓛ρ + 4⟨dL,u²dρ⟩ + ρ(2+4A), and with Φ = ½n + L, dZ = −Z dΦ,
𝓛Q/(uN^{1/2}) = 𝓛Z − Z|dΦ|² + Z/u². Collecting terms gives (3.10). ∎ (check_minprinciple.py (1) derives (3.10) from (E_2) by computer algebra without Bochner's formula, residual exactly 0; num_minprinciple.py compares it with explicit rotationally symmetric solutions.)

*Step 3: u has no critical point in {ξ ≠ 0}.* Let p be one. Then A = Z = 0 at p, so Q(p) = 0 is the minimum of Q ≥ 0, dQ(p) = 0 and 𝓛Q(p) = Δ_gQ(p) ≥ 0.
If dN(p) ≠ 0, then ζ = dn ≠ 0 at p and the right side of (3.10) is −2Y/Y = −2: a contradiction.
If dN(p) = 0, then (3.11) gives Δ_hN = 0 and Δ_hu = 1/u at p. Choose normal coordinates (x₁,x₂) of h at p with Hess_h u(p) = diag(a,b), a + b = 1/u. The trace-free part of the D-equation gives Hess_h N(p) = −(N/u)(a−b) diag(1,−1), so

    ⟨dN,du⟩ = −(N/u)(a−b)(a x₁² − b x₂²) + O(|x|³) .

Since Z ≥ 0, −(a−b)a ≥ 0 and (a−b)b ≥ 0; the sum is −(a−b)² ≥ 0. So a = b = 1/(2u) and Hess_h N(p) = 0. N is real analytic [HPW, Prop. 2.8] and not constant near p, since otherwise it would be constant on {ξ ≠ 0}, while N → 0 at Γ. Let ν be the leading part of N − N(p), a homogeneous polynomial of degree d ≥ 3. By (3.11)
Δ_hN = −2⟨dN,du⟩/u = O(|x|^d), so ν is harmonic for the flat Laplacian, and ⟨dN,du⟩ = a⟨∇ν,x⟩ + O(|x|^{d+1}) = a d ν + O(|x|^{d+1}). ν has mean value 0 on circles, so ⟨dN,du⟩ < 0 somewhere near p. This contradicts Z ≥ 0.

*Step 4: g is LCF.* By Theorem 2, part 2 (which holds on 𝒩 by part 4), a non-LCF g would have a critical point of u in {ξ ≠ 0}. So g is LCF and κ ≡ −1.

*Step 5: g is the bowl.* On {ξ ≠ 0, du ≠ 0} let e₁ = ∇L/|∇L|, e₂ ⊥ e₁ be an orthonormal frame of h. By (3.2) with dκ = 0 (check_minprinciple.py (3))

    Hess_h L(e₁,e₂) = 0 ,     Hess_h L(e₂,e₂) = ⟨dn,dL⟩ ,     Hess_h L(e₁,e₁) = u⁻² − 2|dL|² − 2⟨dn,dL⟩ .              (3.14)

By the first equation |dL| is locally constant on the level curves of u, so it is locally a function of u. Then e₁(|dL|) = Hess_h L(e₁,e₁) is constant on the level curves too, and by the third equation so is ⟨dn,dL⟩. Since Hess_g L(ξ,ξ)/|ξ|² = ⟨dn,dL⟩ = Hess_h L(e₂,e₂), the level surfaces of u in {du ≠ 0} are umbilic with a
locally constant principal curvature ⟨dn,dL⟩/|dL|. (Points of Γ with du ≠ 0 are limits of such points.) So near every point with du ≠ 0 we have g = dt² + a(t)²γ and u = b(t) with b' > 0, and γ has constant curvature by the tangential part of (E_2).

On an end the level surfaces of u far out are spheres (∂_tu > 0 there), so γ is a round unit sphere. Let (t₀,∞) be the maximal interval to which this form g = dt² + a²γ, u = b, a > 0, b' > 0 extends from one end, and Ω ≅ (t₀,∞)×S² the corresponding open subset of 𝒩. The function t is 1-Lipschitz along curves in Ω, so a boundary point of Ω
is a limit of points with t → t₀, t₀ finite; if t₀ = −∞, then Ω is closed.

- t₀ = −∞ is impossible: then Ω = 𝒩, a point with t → −∞ leaves every compact set, so it runs into an end, where u → ∞; but b is increasing.
- So t₀ is finite. 𝒩 is complete, so the lines of constant direction ω have limits x_ω in 𝒩 as t → t₀, and a² sin²φ = |ξ|², b = u and b' = |du| have limits a(t₀), b(t₀) > 0, b'(t₀) ≥ 0. If a(t₀) > 0 and b'(t₀) > 0, the form extends beyond t₀, against the maximality. If a(t₀) > 0 and b'(t₀) = 0, the x_ω are critical points of u, and |ξ|² ≠ 0 at those with sin φ ≠ 0,
  against Step 3. So a(t₀) = 0 and all x_ω are one point x, the only boundary point of Ω.
- A small punctured ball about x is connected, meets Ω and contains no boundary point of Ω, so it lies in Ω. Hence Ω ∪ {x} is open and closed, 𝒩 = Ω ∪ {x}, and (g,u) is a complete rotationally symmetric solution on R³ with λ = 0, μ = 1.
- The regular solution with given b(0) is unique: a and b are analytic, and at order k the two equations determine the Taylor coefficients a_{k+2} and b_{k+1}/b(0) at the pole, with determinant (k−1)(k+1)(k+2)², which is not 0 for k ≠ 1; for k = 1 use μ = 1. Scaling changes b(0) to 1. So (𝒩,g,u) is the bowl, up to scaling. ∎

*Remark (λ > 0).* For λ > 0, μ = 1 the same computation gives, at a point with dQ = 0 and Z = 0, the value −(2 − 2A − λu²)(2Aλu² + (1 − λu²)Y)/(Y + 4A) in place of −2(1−A)Y/(Y+4A) (check_minprinciple.py (5)). It is positive for example for A = 0, 1 < λu² < 2, Y > 0. So the argument can fail where λu² > 1, and such points exist in
every closed solution with u not constant, because Δ_g(u²/2) = 1 − λu² has integral 0.

### 3.7 Proof of Proposition 6

No symmetry is used in this subsection. It relies on standard facts of Riemannian convergence theory (harmonic coordinates under a curvature bound, the injectivity radius estimate of Cheeger, Gromov and Taylor, C^{1,α} convergence), which are used as standard; their sources were not checked here (the a priori C^{1,α} bounds in harmonic coordinates under a Ricci bound are recalled in [CN, §2.2], after Definition 2.9).

**Lemma 4 (curvature at the scale of u).** There is a number C₀ such that every smooth solution (g,u) of (E_2) on a closed 3-manifold with λ > 0 and μ = 1 satisfies |du|² + λu²/4 ≤ 1 and |Rm_g| ≤ C₀/u².

*Proof.* Let T = |du|² + λu²/4 − 1. Bochner's formula, Ric = λg + 2 Hess u/u and uΔu = 1 − |du|² − λu² give

    Δ_g T = 2|Hess_g u + (λu/4) g|² + 2(T + T²)/u² ,                                                          (3.15)

so T has no positive maximum (as in 3.6, Step 1) and T ≤ 0. (Checked by hand; check_minprinciple.py (2b) checks it for circle-symmetric g.)
Suppose that there is no C₀. Then there are solutions (g_i,u_i,λ_i) and points x_i where |Rm|u² has its maximum Λ_i² → ∞. Put r_i = |Rm|(x_i)^{−1/2}, g̃_i = r_i^{−2}g_i, w_i = u_i/u_i(x_i). Then u_i(x_i) = Λ_i r_i, and

    |dw_i|_{g̃_i} = |du_i|/Λ_i ≤ 1/Λ_i ,      w_iΔw_i = Λ_i^{−2} − |dw_i|² − ε_i w_i² ,      Ric_{g̃_i} = ε_i g̃_i + 2 Hess w_i/w_i ,      ε_i = λ_i r_i² = λ_iu_i(x_i)²/Λ_i² ≤ 4/Λ_i² .      (3.16)

On the g̃_i-ball of radius 2 about x_i we have |w_i − 1| ≤ 2/Λ_i, hence |Rm_{g̃_i}| = r_i²|Rm_{g_i}| ≤ w_i^{−2} ≤ 2 for large i. Pull g̃_i and w_i back to the unit ball of T_{x_i} by the exponential map, which is an immersion there. On a ball of fixed radius about 0 there are harmonic coordinates in which the metrics are uniformly elliptic and bounded in C^{1,α}.
By (3.16) Δw_i → 0 and w_i → 1 uniformly, so w_i → 1 in C^{1,α}; then the right side of the second equation tends to 0 in C^α, so w_i → 1 in C^{2,α} on a smaller ball. So Ric_{g̃_i} → 0 at the centre. But |Rm|² = 4|Ric|² − R² in dimension 3, and |Rm_{g̃_i}| = 1 at the centre: a contradiction. ∎

*Proof of Proposition 6.* Suppose that such a sequence exists. The convergence away from O gives λ_i → λ₀ (trace of (E_2)) and then μ_i → μ; multiply u₀ and u_i by constants so that μ = μ_i = 1. Let x ∈ O be the point with the tangent cone R×C(ϑ). There are c > 0 and r > 0 with u₀ ≥ 3c on the g₀-ball of radius 2r about x, and r ≤ c. Let i be large and y a point with d_{g_i}(x,y) ≤ r.
Since O is nowhere dense, there is a compact set K ⊂ S³∖O, independent of i and y, that contains a point y' with d_{g₀}(y,y') ≤ r/4. By the convergence of the distances y' lies in the g₀-ball of radius 2r about x and d_{g_i}(y,y') ≤ r/2, and u_i(y') ≥ 2c for large i. As |du_i| ≤ 1, u_i(y) ≥ 2c − r/2 ≥ c.
So |Rm_{g_i}| ≤ C₀/c² on the g_i-ball of radius r about x. The volumes of these balls are bounded below, because the metrics converge on a small g₀-ball inside the g₀-ball of radius r/2 about x and away from O. So the injectivity radius of g_i at x and at the points near x is bounded below, and a subsequence of the balls of a fixed small radius about x converges in C^{1,α} to a ball in a Riemannian manifold with a C^{1,α} metric.
By assumption the limit, as a metric space, is a ball about x for d_{g₀}. So the tangent cone at x is R³. But R×C(ϑ) is not isometric to R³ for ϑ ≠ 2π. ∎

### 3.8 Proof of Theorem 7

The theory of limits of Einstein manifolds is quoted from [CN] (Cheeger, Naber, arXiv:1406.6534) and [CJN] (Cheeger, Jiang, Naber, arXiv:1805.07988). The statements (F1)-(F3) were looked up there, not proved here; they go back to Cheeger, Colding and Anderson. Let (Y_i,p_i) be complete Einstein n-manifolds with Ric = κ_iG_i, 0 ≤ κ_i ≤ n−1, and Vol B(p_i,1) ≥ v₁ > 0, converging to (Y,p) in the pointed Gromov–Hausdorff sense.

 - (F1) Volumes of balls converge to n-dimensional Hausdorff measure. Every tangent cone C(Z) of Y is a metric cone, and Vol(Z) = lim_{r→0} n r^{−n} Vol B(q,r) at the point q in question. If κ_i → 0 and r^{−n}Vol B(p,r) is constant in r, then Y is a metric cone with vertex p. If κ_i → 0 and Vol B(p,r) ≥ c rⁿ for all r, then every tangent cone at infinity is a metric cone, because r^{−n}Vol B(p,r) is monotone and has a positive limit for r → ∞. ([CN, §2.1, (2.3)]; [CJN, §4.1: volume convergence, the volume cone formulas (4.1)-(4.3), Theorem 4.1 'almost volume cone implies almost metric cone', and Theorem 4.2 (2) on cross sections of tangent cones].)
 - (F2) The points of Y at which not every tangent cone is Rⁿ ("singular points") form a set of Hausdorff dimension ≤ n − 4 (main theorem of [CN], Theorem 1.4 there; regular and singular points as defined in [CN, §2.1]).
 - (F3) If q ∈ Y is not singular, there is s > 0 such that for large i the harmonic radius of Y_i is at least s at all points near q ([CN, §2.2], ε-regularity: Theorem 2.11 there, with the harmonic radius of Definition 2.9). The harmonic radius at a point is the largest r for which there are harmonic coordinates on a Euclidean ball of radius r, centred at this point, with |g_{ij} − δ_{ij}| + r|∂_kg_{ij}| ≤ 10⁻³.

*Set-up.* Let (g,u) be a solution on S³ with λ = 4 and μ = 1, and X = S³×S² with G = g + u²dΩ². By (1.1) and (E_2), Ric_G = 4G. SO(3) acts on X by isometries of the second factor; X/SO(3) = (S³,d_g), and the orbit {x}×S² over x is a round sphere of radius u(x). By Lemma 4 |du| ≤ 1, u ≤ 1 and |Rm_g| ≤ C₀/u². By (1.1) div(u∇u) = 1 − 4u², so Vol(S³,g) = 4∫u² dvol_g and Vol(X) = π Vol(S³,g).
By Myers diam ≤ π, and if Vol(S³,g) ≥ v, then Vol B(p,r) ≥ c(v)r⁵ for r ≤ π (Bishop–Gromov).

Fix v > 0. Let ℒ be the class of all pointed limits (X_∞,p_∞) of sequences (X_i, r_i^{−2}G_i, p_i), where G_i belongs to a solution with λ = 4, μ = 1, Vol(S³,g_i) ≥ v, 0 < r_i ≤ 1, and u_i(x_i)/r_i is bounded for the image x_i of p_i. By Gromov's theorem every such sequence has a convergent subsequence, for which also the actions of SO(3) converge. Then (S³, r_i^{−2}g_i, x_i) converges to
N_∞ = X_∞/SO(3), and the 1-Lipschitz functions u_i/r_i converge to a function u_∞ ≥ 0 on N_∞. Put N⁺ = {u_∞ > 0} and S = {u_∞ = 0}; a point over S is fixed by SO(3). By a diagonal argument ℒ contains the tangent cones of its members at points over S (there u_∞ = 0, so u_i/(s_jr_i) stays bounded, and even tends to 0, for the scales s_j → 0 if i = i(j) is large), and their tangent cones at infinity if r_i → 0 (i(j) is chosen such that the new scale is ≤ 1/j). In both cases the limit has κ = 0.

*Step 1: N⁺ is smooth.* Near a point of N⁺ the curvature of r_i^{−2}g_i is bounded by Lemma 4. The volume of its small balls is bounded below: the ball B(p,s) in X_i lies over B(x,s) and covers in each fibre at most a disc of radius C s, so c s⁵ ≤ C s² Vol B(x,s). So the injectivity radius is bounded below, and since (E_2) and (1.1) form an elliptic system for (g,u) in harmonic coordinates, a subsequence converges in C^∞ on compact subsets of N⁺, after composition with diffeomorphisms.
So N⁺ is a smooth 3-manifold with a solution (g_∞,u_∞) of (E_2), μ = 1, λ_∞ = 4 lim r_i², and X_∞ is g_∞ + u_∞²dΩ² over N⁺.

*Step 2: points over S are singular, and N⁺ is dense.* Let p_∞ ∈ X_∞ be not singular and p_i → p_∞, p_i over x_i. By (F3) there is s > 0 such that for large i the point p_i is the centre of a harmonic coordinate ball of radius s in (X_i, r_i^{−2}G_i). This is an open set diffeomorphic to a ball, and it contains B(p_i,s/2), because the metric differs from the Euclidean one by at most 10⁻³ there. The fibre {x_i}×S² through p_i has diameter at most πu_i(x_i)/r_i.
If p_∞ lies over S, this tends to 0, so for large i the fibre lies in the coordinate ball and is contractible in S³×S². But the projection to S² maps it homeomorphically onto S²: a contradiction. (This argument is the reviewer's, reviews/review9; it replaces a longer one.) By (F2) the points that are not singular are dense, so N⁺ is dense.

*Step 3: a metric cone in ℒ whose vertex lies over S, with κ = 0, gives the cone of Section 1.* Let X_∞ = C(Y) with vertex o fixed by SO(3).
(a) An isometry that fixes o maps rays from o to such rays, so SO(3) acts on Y and N_∞ is the metric cone over Σ = Y/SO(3), a compact space. Dilations commute with the action and scale the orbits, so u_∞ = t v with a continuous function v ≥ 0 on Σ, where t is the distance from o. On N⁺ = (0,∞)×{v > 0} we have g_∞ = dt² + t²γ with a smooth metric γ.
(b) v > 0 on Σ. Suppose v(y₀) = 0. The points (t,y₀) lie over S and are fixed by SO(3). A tangent cone of C(Y) at (1,y₀) has the form R×W, where R comes from the ray through y₀ and SO(3) acts only on W; it belongs to ℒ, and by (F1) it is a metric cone, so W is one too. By Step 2 u_∞ > 0 on a dense open part of (R×W)/SO(3) = R×(cone over J). This part is a 3-manifold on which u_∞ does not depend on the coordinate z of R and is homogeneous of degree 1,
so g_∞ = dz² + ds² + s²dψ² and u_∞ = s ω(ψ), where ψ is an arclength parameter on the 1-manifold {ω > 0} ⊂ J. Now g_∞ is flat, so (E_2) gives Hess u_∞ = 0, and (1.1) gives |du_∞| = 1; that is ω'' = −ω and ω² + ω'² = 1. So ω = sin(ψ−ψ₁), a component of {ω > 0} is an arc, not a circle, and as J is compact, it has an end point in J with ω = 0. The points (z,s) over this end point, z ∈ R, s > 0, form a half plane on which u_∞ = 0. But by Step 2 all points over it are singular,
and by (F2) the singular set of the 5-dimensional space R×W has dimension ≤ 1: a contradiction.
(c) So Σ is a closed surface with a smooth metric γ and v > 0. It is orientable, because by Step 1 a neighbourhood of {1}×Σ in (0,∞)×Σ embeds in S³. For g = dt² + t²γ, u = tv the equations (E_2) and (1.1) are

    2 Hess_γ v = v(K_γ − 3)γ ,        vΔ_γv + |∇v|² + 3v² = 1                                                  (3.17)

(check_link.py (1)). *v is constant on every component of Σ.* Suppose not, and let p be a maximum point of v on this component. Along every unit speed geodesic from p the function f(r) = v satisfies |∇v|² = f'², because both sides have the derivative Δ_γv·f' and vanish at p; so 2ff'' + f'² + 3f² = 1, f(0) = v(p), f'(0) = 0. So v depends only on r, f''(0) ≠ 0, and γ = dr² + (f'(r)/f''(0))²dφ² up to the first zero ℓ > 0 of f', which exists because v has a minimum on Σ.
At r = ℓ the circles close up to one point, and smoothness there gives f''(ℓ) = −f''(0). Let v₁ = f(0) ≠ v₂ = f(ℓ). At both ends f'' = (1−3f²)/(2f), so v₁v₂ = 1/3. The equation for f has the first integral f(f'² + f² − 1), so v₁³ − v₁ = v₂³ − v₂, that is v₁² + v₁v₂ + v₂² = 1. Together (v₁−v₂)² = 1 − 3v₁v₂ = 0: a contradiction (check_link.py (2)).
So v = 1/√3 and K_γ = 3, and every component of Σ is a round sphere of area 4π/3. The part of Y over it has the volume (4π/3)², which is 2/3 of Vol(S⁴) = 8π²/3. By Bishop–Gromov Vol(Y) ≤ Vol(S⁴), so there is only one component, and (g_∞,u_∞) is the cone.

*Step 4: the structure of N_∞.* Let X_∞ ∈ ℒ and p ∈ S. The tangent cones of X_∞ at the point over p are metric cones by (F1), their vertex is fixed by SO(3), and they lie in ℒ with κ = 0. By Step 3 they give the cone, and by Step 1 the convergence of the blow-ups is smooth away from the vertex. As every sequence of scales has a convergent subsequence (Gromov), every blow-up at p is the cone in the sense of Section 1. So S is discrete: if p_j → p in S, the blow-ups at p by the factors 1/d(p_j,p) would give a point ≠ o with u_∞ = 0. Near p the function u_∞ has no critical points and its level surfaces are spheres. So p has arbitrarily small punctured neighbourhoods diffeomorphic to (0,ε)×S²; these are connected and N_∞ is a length space, so N⁺ is connected.
If r_i → 0, then Vol B(p_∞,r) ≥ c r⁵ for all r, so N_∞ is not compact, the tangent cones at infinity are metric cones, SO(3) fixes their vertex because the orbit of p_∞ is bounded, and Step 3 applies again: all blow-downs are the cone (in the same sense), and S is finite. N_∞ has one end: for large R the annuli R/2 < d(p_∞,·) < 2R are, up to scale, close to those of the cone, so they are connected, and consecutive ones overlap. At p ∈ S for r → 0, and at infinity if r_i → 0, the quotient of Vol B(p,r) by the volume of the Euclidean ball tends to 2/3, the value for the cone.

*Step 5: the limit of the sequence in Theorem 7.* Take r_i = 1. The limit N = N_∞ is compact with λ = 4, S is finite, and S is not empty because min u_i → 0. This is the space N of the theorem.

*Step 6: the case that N is the sine-cone.* Let δ be the number of Theorem 3 for m = 2. As (g_i,u_i) is not LCF, there is x_i ∈ S³ such that (g_i,u_i) is not δ-close to a model at x_i. Let r_i = u_i(x_i) ≤ 1 and pass to a subsequence with r_i → r_∞. Consider the limit N_∞ of (S³, r_i^{−2}g_i, x_i), with the point x_∞ where u_∞ = 1. If N⁺ with (g_∞,u_∞) is one of the three models, then (g_i,u_i) is δ-close to it at x_i for large i,
because the ball of radius 1/δ about x_∞ in the metric u_∞^{−2}g_∞ is relatively compact in N⁺ and the convergence there is smooth. This is excluded.
If r_∞ > 0, then N_∞ is N scaled by 1/r_∞, a sine-cone: excluded. So r_∞ = 0, λ_∞ = 0. If S ≠ ∅, then by Step 4 the volume ratio r^{−5}Vol B(p,r) at a point p over S has the same limit for r → 0 and r → ∞; it is monotone by Bishop–Gromov, so it is constant, and X_∞ is a metric cone with vertex p by (F1). So X_∞ with the base point p is its own tangent cone at p, it lies in ℒ, and N⁺ is the cone by Step 3: excluded. So S = ∅, and N_∞ is a complete smooth solution with λ = 0 and one end,
all blow-downs are the cone, and it is not the bowl.

*Step 7: circle symmetry.* Suppose that every (g_i,u_i) has a nontrivial isometric circle action, generated by a Killing field ξ_i. It preserves u_i (3.1). Suppose that N is the sine-cone and let N_∞ be the complete solution of Step 6. A Killing field is determined by its value and first derivative at a point, by a linear ODE along curves. Normalise ξ_i by |ξ_i| + |∇ξ_i| = 1 at x_i in the metric r_i^{−2}g_i. Then a subsequence converges smoothly on compact sets to a Killing field ξ ≠ 0 on N_∞ with du_∞(ξ) = 0.
N_∞ is complete, so ξ generates a group of isometries, which preserve u_∞. As u_∞ → ∞ at the end, the group of all isometries that preserve u_∞ is compact. So the closure of the group of ξ is a torus, and it contains a circle group T acting effectively on N_∞, by isometries that preserve u_∞. We verify the hypothesis of Theorem 5 on the end, with t = √3 u_∞.
By Step 4, |dt| → 1 and Hess(t²/2) − g_∞ → 0 at the end, with all derivatives in the scale invariant sense, and the level surfaces Σ_τ = {t = τ} are spheres for large τ, with the metric τ²γ_τ, K(γ_τ) → 3 with all derivatives. T acts on Σ_τ effectively (an isometry that fixes a surface pointwise and preserves its sides is trivial), so by rotations with two fixed points. As in 3.5, part 4, the planes orthogonal to the orbits are integrable, and they contain ∇t. So there are coordinates (τ,σ,φ) on the end, φ ∈ R/2πZ
the parameter of T, with φ constant along ∇t and

    g_∞ = dτ²/|dt|² + τ²[ (dσ − η dτ/τ)² + ρ_τ(σ)²dφ² ] ,    0 ≤ σ ≤ ℓ_τ ,    ρ_τ'' = −K(γ_τ)ρ_τ ,  ρ_τ(0) = 0 , ρ_τ'(0) = 1 ,

where σ is the γ_τ-distance from one fixed point and η = dσ/d log τ along the flow lines of ∇t. So ρ_τ → sin(√3σ)/√3 and ℓ_τ → π/√3 with all derivatives. The length of a vector e ∈ TΣ_τ orthogonal to the orbits, |e| = 1, changes along the flow by the factor τHess t(e,e)/|dt|² per unit of log τ, so ∂_ση = τHess t(e,e)/|dt|² − 1 → 0, η(τ,0) = 0, and η → 0, τ dℓ_τ/dτ = η(τ,ℓ_τ) → 0, with all scale invariant derivatives.
With σ = αℓ_τ/π, the map (τ,α,φ) ↦ (τ,σ,φ) from (t₁,∞)×S² to the end is a T-equivariant diffeomorphism, smooth at the poles, and the pull-back of g_∞ is dτ² + τ²(dα² + sin²α dφ²)/3 up to terms that tend to 0 with all scale invariant derivatives; u_∞ = τ/√3. So (g_∞,u_∞) is equivariantly C²-asymptotic to the cone. By Theorem 5 it is the bowl, a contradiction to Step 6. Hence N is not the sine-cone.

*The space N of Step 5 has a circle action in this case, whether it is the sine-cone or not.* From here on (g_∞,u_∞) is the solution on N⁺ ⊂ N of Step 5. Normalise ξ_i at a point of N⁺ and take the limit as before. The flow of the limit field is complete on N⁺, because the flow lines stay in the compact sets {u_∞ = c}. N is the completion of N⁺ with its Riemannian distance (a curve through a point of S can be replaced by one that goes around it on a small level sphere, with an arbitrarily small increase of length), so the flow extends to isometries of the compact space N, and the closure of this group is a torus. Let T be a circle group in it that acts effectively. It preserves u_∞ and is connected, so it fixes every point p of the finite set S, and it acts on the small level spheres of u_∞ near p by rotations with two fixed points.
The computation above for the end applies word for word near p, with τ → 0 instead of τ → ∞ (by Step 4 the same scale invariant quantities tend to 0), so (g_∞,u_∞) is equivariantly C²-asymptotic to the cone at p. So Theorem 2, part 4, applies to 𝒩 = N⁺, whose completion N is compact: if N⁺ is not LCF, it contains a circle off the axis on which du_∞ = 0.

*Step 8: the new piece is not LCF.* (i) If N⁺ in Step 5 is LCF, then N is the sine-cone. Let p ∈ S. Near p we have du_∞ ≠ 0, and the Ricci tensor has two different eigenvalues (on the cone they are 0 and 2/t²). By [HPW, Theorem 7.9], a local statement (completeness is not used, see [HPW, Remark 1.6]; a direct proof for the case needed here is at the end of Step 8), g_∞ = dt² + a(t)²γ' and u_∞ = b(t) near every point near p, with γ' of constant curvature. The level surfaces of u_∞ near p are spheres, so connected, and |∇u_∞|, a'/a and the curvature of the level surfaces are locally constant on them, hence constant. So t, a and b are defined on the whole punctured neighbourhood, the level surfaces are round, and this is the form (1.2) on (0,t₀)×S².
All blow-ups at p are the cone, so the trajectory of (2.6) that belongs to (a,b) tends to P for s → −∞. As Λ = 4b² > 0, it is the half Λ > 0 of the unstable curve of P. So for t < t₀ the pair (g_∞,u_∞) is the sine-cone with λ = 4 (2.6). Continue the geodesics t ↦ (t,ω) in N⁺. Since g_∞ and u_∞ are real analytic [HPW, Prop. 2.8], u_∞ = sin t/√3 along them, so they do not leave N⁺ before t = π, because N is compact and N⁺ = {u_∞ > 0}.
They define an analytic map F: (0,π)×S² → N⁺, and F^*g_∞ is the metric of the sine-cone, because this holds for t < t₀. F is proper, as u_∞∘F = sin t/√3, so it is a covering. A deck transformation preserves u_∞∘F, so it preserves t or maps t to π − t. F is injective for t < t₀, so a deck transformation that preserves t is trivial. The others map t to π − t and act freely on the sphere t = π/2; if there is one, it is the only one, it is an involution, and the image of this sphere is a projective plane embedded in N⁺, hence in S³ by Step 1. This is impossible. (0,π)×S² is simply connected, so F is a diffeomorphism and N is the sine-cone.
(ii) If N_∞ in Step 6 is LCF, then it is the bowl. As in (i), g_∞ = dt² + a(t)²γ and u_∞ = b(t) on the end, γ the round metric of S². Let (t₀,∞) be the maximal interval on which this solution of (2.1) exists with a > 0 and b > 0, and continue the geodesics from the end inwards. N_∞ is complete and u_∞ > 0, so they exist for all times, and they define an analytic local isometry F: (t₀,∞)×S² → N_∞.
If t₀ is finite, the geodesics exist beyond t₀, so b = u_∞∘F and a² are analytic near t₀, and b(t₀) > 0. If a(t₀) > 0, the solution (a,b) would extend; so a(t₀) = 0, and all F(t₀,ω) are one point x. Then F(t₀+r,ω) = exp_x(r w(ω)) with a map w from S² to the unit sphere of T_xN_∞, and |dw(e)| = |a'(t₀)| for γ-unit vectors e. This number is not 0, because otherwise w would be constant and all these geodesics would coincide. So w is an immersion, hence a covering of the sphere, hence a diffeomorphism, and |a'(t₀)| = 1 by its area. The derivative b'(t₀) = du_∞(w(ω)) does not depend on ω, and w is onto, so b'(t₀) = 0.
So (a,b) is the solution that is regular at the pole t₀, the bowl (last item of 3.6, Step 5), and F extends to a local isometry of the bowl into N_∞.
This is a covering, and a deck transformation preserves b, which is strictly increasing on the bowl (2.6), so it fixes the pole and is trivial. So N_∞ is the bowl.
If t₀ = −∞, then F is a local isometry of complete manifolds, so it is a covering. R×S² has two ends and N_∞ has one, so there is a deck transformation ≠ 1. It is an isometry that preserves the nonconstant analytic function b(t), hence the direction ±∂_t of its gradient, so it maps slices to slices and t to t + c or c − t. A translation with c ≠ 0 would make b periodic, but b(t) → ∞ for t → ∞; c = 0 is excluded as in (i), because F is injective on the end. So it maps t to c − t, and a' = b' = 0 at t = c/2. But then p = q = Λ = 0 in (2.6), and (b/a)² = −1: a contradiction.

*Direct proof of the local form used in (i) and (ii)* (found in review 10, W1; check_link.py (7)). Let (g,u) be a 3-dimensional LCF solution of (E_2) and du ≠ 0. Put A = Ric − λg, so uA = 2Hess u. LCF means that Ric − (R/4)g is a Codazzi tensor. Antisymmetrising ∇(uA) = 2∇Hess u gives

    X(u)A(Y,Z) − Y(u)A(X,Z) + (u/4)[ X(R)g(Y,Z) − Y(R)g(X,Z) ] = 2⟨R(X,Y)∇u,Z⟩ .

By (1.1) and the trace of (E_2), dR + (2/u)A(∇u,·) is a multiple of du. So Z = ∇u gives (3/2)[X(u)A(Y,∇u) − Y(u)A(X,∇u)] = 0: ∇u is an eigenvector of Ric. For X = ∇u and orthonormal Y, Z ⊥ ∇u it gives 3|du|²Ric(Y,Z) = 0: Ric and Hess u are multiples of g on ∇u^⊥. Hence d|du|² = uA(∇u,·) is a multiple of du, so |du| is locally a function of u; so are Hess u(∇u,∇u), Δu and R by (1.1) and the trace, and the factor of Hess u on ∇u^⊥.
So the level surfaces are umbilic with constant principal curvature, g = dt² + a(t)²γ', u = b(t), and by the Gauss equation γ' has constant curvature.

*End of the proof.* If N is not LCF, (A) holds. If N is LCF, it is the sine-cone by Step 8 (i), and Step 6 gives a solution with λ = 0 that is not the bowl, so it is not LCF by Step 8 (ii): this is (B). If all (g_i,u_i) have a nontrivial isometric circle action, N is not the sine-cone by Step 7, so (A) holds, and the last paragraph of Step 7 gives the circle on which du = 0. ∎

*Proof of Corollary 3.* Otherwise there are v > 0 and non-LCF solutions with nontrivial isometric circle actions, λ = 4, μ = 1, Vol ≥ v and min u_i → 0. By Theorem 7 the space N in (A) exists and has such an action. ∎

*Proof of the statement on sequences that converge to the sine-cone.* The convergence gives a lower bound for the volume, and min u_i → 0. If infinitely many (g_i,u_i) were not LCF, take N from Theorem 7 for these. The embeddings f_i of a compact subset of (0,π)×S² into S³ have images in {u_i ≥ c} for some c > 0, which Step 1 compares with a compact subset of N⁺ (diam ≤ π). Composed with the inverse of the diffeomorphisms of Step 1 they are isometries between metrics that converge in C², so their second derivatives are bounded. So a subsequence converges in C¹, and for larger and larger compact sets one gets a local isometry f of the regular part of the sine-cone into N⁺ that preserves u. It is injective: if f(x) = f(y) with x ≠ y, then for large i the images under f_i of small disjoint balls about x and y would both contain a fixed ball about f(x).
The image of f is open, and closed in N⁺ because u → 0 at both ends of the sine-cone. N⁺ is connected, so N is the sine-cone, against (A). ∎

### 3.9 Proof of Proposition 8

Let (g,u) be as in the proposition. By Theorem 2, part 0, g = h + N²dθ² with h, N, u on the closed disk D, Γ = ∂D = {N = 0}, |∇N| = 1 on Γ. D is a totally geodesic surface in (S³,g), and Γ, the fixed set of an isometric action, is a closed geodesic of D. By Lemma 4 and (3.6), with λ = 4 and μ = 1,

    |du| ≤ 1 ,    u ≤ 1 ,    N ≤ 1 ,    |K_h| ≤ |Rm_g| ≤ C₀/u² .

Let dA be the area element of h. The θθ-part of (E_2) and (1.1) read (check_link.py (8))

    div_h(u²∇N) = −4u²N ,        div_h(N u∇u) = N(1 − 4u²) .                                                     (3.18)

Integrate over D. On Γ we have N = 0 and the outward derivative of N is −1. So

    ∫_D N dA = 4∫_D u²N dA = ∫_Γ u² ds ,        Vol(S³,g) = 2π ∫_D N dA = 2π ∫_Γ u² ds .                             (3.19)

So we need a point of the axis Γ where u is not small, and a lower bound for the length L(Γ). The constants C₁, C₂, ε₀, r₁ and L₀ below are universal, that is, they do not depend on (g,u). The numbers c, s and C in Step 3 depend on the limit solution there, but not on i and z.

*Step 1: a gradient bound.* Put C₁ = (4√C₀/3) coth(√C₀/3). Then |∇N| ≤ C₁N/u at every x ∈ D with d(x,Γ) ≥ u(x)/2. (This argument is the reviewer's, reviews/review12; it replaces one with Harnack's inequality.) Let x(t), |t| ≤ T = u(x)/4, be a unit speed geodesic of D with x(0) = x. It exists for |t| ≤ T and does not meet Γ, because D is compact and T < u(x)/2 ≤ d(x,Γ); and u ≥ ¾u(x) along it, because |du| ≤ 1.
For a unit vector X in TD we have Hess_h N(X,X) = −N sec(X,ξ). So y(t) = N(x(t)) > 0 satisfies |y''| ≤ k²y with k = 4√C₀/(3u(x)), and v = y'/y satisfies v' ≤ k² − v². If v(0) > k coth(kT), then by comparison v → ∞ at some t in (−T,0), so y has a zero there, a contradiction; if v(0) < −k coth(kT), the same happens at some t in (0,T). As kT = √C₀/3, this gives |dN(X)| ≤ C₁N(x)/u(x) for every unit vector X = x'(0) in T_xD.

*Step 2: u is not small on the whole axis: max_Γ u ≥ ε₀ with a universal ε₀ > 0.* Let ε = max_Γ u and suppose ε < 1/16. Take any δ with 2ε ≤ δ ≤ 1/8, and let φ = 0 where u ≤ δ, φ = log(u/δ)/log 2 where δ ≤ u ≤ 2δ, φ = 1 where u ≥ 2δ. φ vanishes near Γ, so by (3.18) 4∫_D u²Nφ dA = ∫_D u²⟨∇N,∇φ⟩dA. Where ∇φ ≠ 0 we have d(x,Γ) ≥ u(x) − ε ≥ u(x)/2, because |du| ≤ 1; so Step 1 applies there, and |∇φ| ≤ 1/(u log 2). Hence

    4∫_{u≥2δ} u²N dA  ≤  C₂ ∫_{δ≤u≤2δ} N dA ,        C₂ = C₁/log 2 .

By (3.19) the left side is ∫_D N dA − 4∫_{u<2δ}u²N dA ≥ (1 − 16δ²)∫_D N dA ≥ ¾∫_D N dA. Add these inequalities for δ = 2^{−k}/8, k = 0, 1, …, k₁, where k₁ is the largest number with 2^{−k₁}/8 ≥ 2ε. Every point of D lies in at most two of the sets {δ ≤ u ≤ 2δ}. So ¾(k₁+1)∫_D N dA ≤ 2C₂∫_D N dA, and k₁ + 1 ≤ 3C₂. By the choice of k₁ we have 2ε > 2^{−k₁−1}/8, so ε ≥ 2^{−3C₂}/16. So ε₀ = 2^{−3C₂}/16 has the property.

*Step 3: the axis is not short: L(Γ) ≥ L₀ with a universal L₀ > 0.* Suppose that there are solutions (g_i,u_i) as in the proposition with L_i = L(Γ_i) → 0. By Step 2 and |du_i| ≤ 1 we have u_i ≥ ε₀/2 on Γ_i for large i. Let γ_i : R → Γ_i be the parametrisation by arc length, with period L_i, and let r ↦ E_i(r,z) be the unit speed geodesic of D_i that starts at γ_i(z) orthogonally to Γ_i; it is defined until it meets Γ_i again. Then E_i^*h_i = dr² + f_i²dz² with f_i(0,z) = 1 and ∂_rf_i(0,z) = 0, everything is L_i-periodic in z,
and along each of these geodesics the functions y = f_i(·,z) and y = N_i(E_i(·,z)) satisfy

    y'' = −K_y y ,        |K_y| ≤ |Rm_{g_i}| ≤ C₀/u_i² ,                                                          (3.20)

with two different sectional curvatures K_y, since f_i is the signed length of a Jacobi field (it changes sign at its zeros), and by the formula for Hess_h N in Step 1. As u_i ≥ ε₀/2 − r along these geodesics, there is a universal r₁ > 0 such that for r ≤ r₁ all geodesics are defined and u_i ≥ ε₀/4, ½ ≤ f_i ≤ 2, N_i ≥ r/2.
*The limit.* On {r ≤ r₁} × R (with r, θ as polar coordinates of a disk and z ∈ R; E_i is extended to θ by the circle action) the metrics E_i^*g_i = dr² + f_i²dz² + N_i²dθ² have bounded curvature, and the volumes of small balls are bounded below. So, as in 3.8, Step 1, a subsequence converges smoothly for r < r₁; the coordinates r, θ, z come from the normal exponential map of the axis, so they converge too. As L_i → 0, the limit does not depend on z. So it is a solution of (E_2) with λ = 4, μ = 1 of the form dr² + f(r)²dz² + N(r)²dθ², u = u(r). For such data (E_2) is a system of second order ordinary differential equations that is regular as long as f, N, u > 0.
Let [0,R) be the maximal interval to which this solution extends with f, u > 0 on [0,R) and N > 0 on (0,R). The metric dr² + f²dz² + N²dθ² + u²dΩ² has Ric = 4, so H = (log(u²Nf))' satisfies H' ≤ −H²/4 − 4 and R ≤ π.
*For every r' < R the pull-backs converge on [0,r'] × R to this solution.* Otherwise let R* < R be the supremum of the r' for which this is true. On [r₁/2,R*] we have f, N, u ≥ 3c for some c > 0. Let s > 0 be small, depending on c, C₀ and the C¹ norms of f and N on [r₁/2,R*], and let i be large. From r = R* − s to r = R* + s we have u_i ≥ c, because |du_i| ≤ 1, and then f_i, N_i ≥ c by (3.20). So E_i is defined up to R* + s and the curvature is bounded there, and as before a subsequence converges to a limit that does not depend on z and solves the system; by uniqueness it is (f,N,u). As this holds for a further subsequence of every subsequence, the whole sequence converges there. This contradicts the choice of R*.
*The end point R.* As |u'| ≤ 1, u has a limit u_R at R. For the Killing fields ∂_θ and ∂_z the first equation in (3.18) is (u²fN')' = −4u²fN and (u²Nf')' = −4u²fN. So u²(fN' − Nf') is constant, and its value at r = 0 is u(0)² (check_link.py (8); this first integral was proposed in review 12).
 - Suppose u_R = 0. Then u(r) ≤ R − r, and N ≤ 1, so (f/N)' = −u(0)²/(u²N²) ≤ −u(0)²/(R−r)², whose integral up to R is −∞. This contradicts f/N > 0.
 - Suppose u_R > 0. Then u ≥ 3c on [0,R) for some c > 0, and the curvature of the limit is bounded there. So f'' and N'' are bounded by (3.20), and u'' = u(Ric(∂_r,∂_r) − 4)/2 is bounded by (E_2): f, N and u extend to R in C¹. If f(R) and N(R) were both positive, the solution would extend beyond R. If N(R) = 0, then N'(R) ≤ 0 and u²(fN' − Nf') ≤ 0 at R, which is impossible. So f(R) = 0 < N(R), and the first integral gives f'(R) < 0.
   Let s ≤ c/2 be small and i large. On [0,R−s] the functions f_i(·,z) and N_i(E_i(·,z)) are C¹-close to f and N, uniformly in z, and u_i ≥ c along the geodesics up to r = R + s. So by (3.20) N_i stays positive, the geodesics are defined up to R + s, and f_i(·,z) has no zero in [0,R−s] and a zero in (R−s,R+s). Let r_i(z) be the first zero. The geodesic E_i(·,z) has a focal point of Γ_i there, and beyond it it is not a shortest connection to Γ_i.
   Every point of the compact surface D_i is joined to Γ_i by a shortest curve, and this is one of the geodesics E_i(·,z). So D_i is the image under E_i of the set {0 ≤ z ≤ L_i, 0 ≤ r ≤ r_i(z)}. Hence u_i ≥ c and |K_{h_i}| ≤ C₀/c² on D_i, and the area of D_i is at most ∫₀^{L_i}∫₀^{r_i(z)} f_i dr dz ≤ C L_i, which tends to 0. But D_i is a disk bounded by a geodesic, so by the theorem of Gauss and Bonnet the integral of K_{h_i} over D_i is 2π: a contradiction.

*Conclusion.* Let q ∈ Γ be a point with u(q) ≥ ε₀. On the arc of Γ of length min(L₀,ε₀) with centre q we have u ≥ ε₀/2. So by (3.19) Vol(S³,g) ≥ 2π(ε₀/2)² min(L₀,ε₀) =: v₀. So the condition on the volume in Theorem 7 and Corollary 3 holds with v = v₀. ∎

(The topology of S³ is used through Theorem 2, part 0: D is a smooth disk. On the lens spaces S³/Z_p with the round metric and u constant the volume tends to 0 for p → ∞; there D has a cone point, and the integral of the curvature is 2π/p.)

---

# Part III. The run's write-up, Section 4 (floating-point evidence, shortened) and Section 5 (its sources)

*This part continues the run's `solution.md` from its Section 4 to its end, with edits (10)–(15) of the list at the head of Part II. Section 4 is floating-point evidence, without certificates. No proof in Part II uses it. Of the routes in §4.3, only R1, R3, R4 and R16 are kept. The headings of the others stay, marked "[not included in this package]". `verify/run.sh` runs the commands behind the kept tables and two tests of §4.2, from the stored data: the reference values of ode_family.py, and wedge_fast.py against stored states of ddwedge.py. With the argument `full` it also recomputes the first row of the R3 table and the R4 table; only then is the comparison of ddwedge.py with ode_family.py in §4.2 rerun, on the fine grid (the lines marked A in the output of wedge_table.py). As in the run, the R4 row for q = 6 is computed at the grid levels 1 and 2, and the rows for q = 3, 4, 5 at the levels 0 and 1 (the run's trace, seq 454; `verify/data/necklace_q6.json`). The output is in `check_output.txt`.*

## 4. Numerical evidence (floating point, not a proof)

Nothing in this section is used in Sections 2 and 3. The commands for the main tables are listed in the run's README.md [not included in this package]; those for the tables kept here are in verify/run.sh; the remaining numbers are in the tables and logs in solution/data. "res" is the norm of the vector of equation residuals (scaled covariantly) and matching conditions that the solver minimises.

### 4.1 The auxiliary coupling
For a constant M > 0 consider on S³

    Ric(ĝ) = (24/M) dφ² + V(φ) ĝ ,     V = 2(3e^{−4φ} − 2e^{−6φ}) .                                                     (4.1)

**M = 4 is the static equation**: then g = e^{−4φ}ĝ, u = e^φ solve (E_2) with λ = μ = 2. Other values of M are only a continuation device. φ = 0 with the round metric solves (4.1) for every M, and its linearisation is singular at M = ℓ(ℓ+2) = 3, 8, 15, ….
Nonconstant solutions come in one-parameter families along which M varies; a family gives a horizon when M passes through 4. A *tip* is a point where φ has a deep minimum, and φ_tip = log(u_tip/u_hom) is its depth. Families are followed in φ_tip with M as an unknown.
Two families are exact (check_family.py, check_torus.py): M = 3, e^{2φ} = 1 + εy (one tip, LCF), and M = 8, φ = log[cosh(τ+c)/cosh(τ−c)] (a ring with T² symmetry, not LCF).

### 4.2 Solvers and tests
| code | class of solutions | test |
|---|---|---|
| ode_family.py | rotationally symmetric, two equal tips (shooting) | reference values |
| ddwedge.py | circle symmetry and a K-fold wedge, K real; tip patches, spectral least squares, pivoted QR | M at depths −0.1795, −0.4322, −0.8822, −1.4457 on the two-tip family agrees with ode_family.py to 3·10⁻⁷ (coarse grid) and 4·10⁻⁸ (fine grid) |
| wedge_fast.py | as ddwedge.py, two tips of different depth per wedge, M = 4, block solver on patches | on the equal-tip states K agrees with ddwedge.py to 2·10⁻⁶ |
| mt.py | circle symmetry, several tips of different depth, no K-fold symmetry assumed | minimum of the three-tip family: M = 4.838771, ddwedge.py gives 4.838771 |
| verify_full.py | takes field values of a circle-symmetric solution and computes the full 3×3 Ricci tensor by finite differences | median relative residual 3·10⁻⁷ to 7·10⁻⁶, largest 3·10⁻⁵ to 3·10⁻³, at the four necklace minima below |
| near3d.py | finite symmetry group, also the trivial group | three-tip family at depth −0.25: M = 7.487; the branch of ddwedge.py, interpolated to this depth, gives 7.487 |
| tips3d.py | reflection group with one orbit of deep tips, no circle symmetry | three-tip family: M is off by 0.0003 at depth −0.5, 0.005 at −1.08, about 0.015 at −1.6 |
| piece2d.py | λ = 0 on a ball, circle symmetry, u = 1 and constant mean curvature on the boundary sphere | reproduces the LCF bowls from perturbed starts, u at the tip right to 10⁻⁵ (tips not deeper than −1.4) |
| s3solve.py, s3amp.py | all of S³, circle symmetry, no wedge symmetry; M fixed, or tip depth prescribed and M free | finds the homogeneous and Böhm's first solution from random starts; finds the known non-LCF families only near their origin (see R13 [not included in this package]) |

### 4.3 Results by route
(The numbers R1 to R16 are those of plan.md. R6 is Theorem 2 and R14 is Proposition 6; R8 and R15 are failed proof attempts, recorded only in plan.md.)

**R1 (fibre dimension).** Closed by Theorem 1. In the auxiliary coupling the same question was tested numerically (modes_M.py): on the LCF solutions no perturbation of degree ℓ ≥ 2 lies in the kernel for 3 ≤ M ≤ 7.5 (19 values of M, 69 initial depths each; computed for ℓ = 2, larger ℓ follow by monotonicity in ℓ; the margin is small, 0.03, at M = 7.5). So no non-LCF branch of (4.1) splits off the LCF ones in this range either.

**R2 (lower the dimension of a sphere factor).** [not included in this package]. (The run's log.md records it, in the entries at 02:35:11Z and 04:38:03Z.)

**R3 (cone angle 2π/K on the dual circle, M = 4).** A solution is smooth on S³ if and only if K is an integer. Tables: wedge_table.py for the first row, wedge_unequal_table.py for the others.
| family | range of K found | integers met |
|---|---|---|
| one tip per wedge | starts at the homogeneous solution, K = √5−1 = 1.236; K = 1.375, 1.532, 1.681, 1.829, 1.924 at depths −0.307, −0.552, −0.786, −1.039, −1.236; K = 2 at −1.4457; maximum K = 2.0663 at −1.94 (both grid levels; the earlier run's log has 2.0670); then K falls: 2.0602 (−2.13), 2.0478 (−2.30), 2.0255 (−2.58), 2.011 (−2.79) | K = 2 only: Böhm's first solution, LCF |
| two equal tips per wedge | half of the row above, so K ≤ 1.0332; followed further down: K − 1 = 0.0328, 0.0199, 0.0054, −0.0006, −0.0029, −0.0005, +0.0001 at depths −2.0, −2.4, −2.8, −3.1, −3.6, −4.4, −4.8 | K = 1 only at Böhm's solutions, depths −1.4457, −3.0546, −4.6764 |
| two unequal tips per wedge, first branch | splits off the equal tips near depth −1.00 with K = 0.905; K = 0.9001, 0.8901, 0.8689 at depths (−1.28,−0.78), (−1.55,−0.65), (−2.02,−0.52); smallest computed value 0.8487 near (−2.97,−0.47); 0.8515 at (−4.49,−0.49) | none |
| two unequal tips per wedge, second branch | splits off near depth −2.72 with K = 1.0076; K = 1.0077, 1.0094, 1.0120 at depths (−2.83,−2.63), (−3.35,−2.35), (−4.05,−2.25); maximum 1.0129 near (−4.85,−2.25); 1.0128 at (−5.26,−2.26) | none |
| two unequal tips per wedge, third branch | splits off near depth −4.33 with K − 1 = −0.0007; 10³(K − 1) = −0.688, −0.779, −0.882, −1.005, −1.093, −1.125 at depths (−4.56,−4.16), (−4.86,−4.01), (−5.13,−3.93), (−5.47,−3.87), (−5.85,−3.85), (−6.15,−3.85) | none |

The last three rows matter most: a state with K = 1 and two *unequal* tips would be a non-LCF solution on S³ at M = 4, unless it is rotationally symmetric. The rotationally symmetric solutions with depths between −9 and 0.6 were computed separately (lcf_unequal.py): they all have equal tips, at the depths −1.4457, −3.0546, −4.6764, −6.2986, −7.9210.
None of the three branches reaches K = 1 where it was computed. On the second branch K − 1 is small but not zero within the error: at depths (−3.353,−2.353) seven different grids (2088 to 3573 unknowns) give K − 1 between 0.00940 and 0.00942 (wedge_unequal/convergence.txt), the residuals are below 10⁻⁴ (wedge_unequal_table.py; on the first branch at most 1.5·10⁻⁴), and K − 1 is never below 0.0076 on the branch.
The branch points are the zeros of an indicator (sym_break.py: least size of the linearised residual on odd perturbations), near depths −1.00, −2.72 and −4.33.
A heuristic argument explains the numbers: the exponents of the cone are −3/2 ± i√15/2, so the picture should repeat itself when a depth is lowered by 2π/√15 = 1.622, with K − 1 multiplied by −e^{−3π/√15} = −0.0877. The spacing of Böhm's depths agrees with this, and so does the second branch compared with the first (ratio of K − 1: −0.080 at the start, −0.086 at the end).
On the third branch K − 1 is so small that the residual depends only weakly on the mean depth of the two tips. Therefore both depths are prescribed, K is free, and the branch is the place where the residual is smallest (wedge_third.py; data wedge_unequal/branch3.json). For 11 differences of the depths from 0.4 to 2.3, on the finer grid, the residual is 1.8·10⁻⁵ to 2.3·10⁻⁵ at the mean depth predicted by the scaling, and 1.8 to 4.1 times larger when both tips are moved up or down by 0.08.
A parabola through the squares of the three residuals puts the minimum within 0.012 of the predicted depth. K − 1 there agrees with the predicted value within 1.3 %, and within 0.4 % for differences from 1.2 on. At all 33 computed states K − 1 lies between −0.00123 and −0.00048. So the third branch has the predicted shape, and K − 1 has no zero on it for differences from 0.4 to 2.3; larger differences were not computed. (A first run stopped the iteration too early, with residuals up to 2.0·10⁻⁴; its values of K − 1 at the middle states differ by 0.1 to 2.5 % from these, and by 8 % at the difference 0.55, where it had not converged.)

In words: at the physical coupling at most 2.066 equal tips fit on the axis circle, on the family that was followed. Between the integers these are non-LCF solutions with one singular circle.

**R4 (necklaces of q ≥ 3 equal tips on the axis circle).** They branch off the exact ring family at φ_ring = −0.1232, −0.2123, −0.2822 for q = 3, 4, 5 (ring_modes1d.py, necklace_table.py; for q = 6 the branch point was not located). Along each branch M falls from 8 to a minimum and rises again:
| q | minimum of M | at depth | res | LCF defect (largest absolute value of Z²E) | later maximum of M |
|---|---|---|---|---|---|
| 2 (LCF, Böhm's family) | 3.9327 | −1.99 | ODE | 0 | tends to 4 |
| 3 | 4.838771 | −1.582 | 6·10⁻⁷ | 0.025 | 5.10 at −2.7 |
| 4 | 5.469037 | −1.487 | 1·10⁻⁶ | 0.055 | 5.83 at −2.6 |
| 5 | 5.884495 | −1.467 | 1·10⁻⁵ | 0.086 | 6.26 at −2.5 |
| 6 | 6.165404 | −1.473 | 9·10⁻⁶ | 0.119 | 6.53 at −2.5 |

**R4b (tips of different depth).** [not included in this package].
**R5 (direct search with circle symmetry).** [not included in this package].
**R7 (no circle symmetry).** [not included in this package].
**R9 (gluing with small tips).** [not included in this package].
**R10 (a non-LCF piece with λ = 0).** [not included in this package].
**R11 (a non-LCF solution at another fibre dimension).** [not included in this package].
**R12 (direct search for λ = 0 pieces with circle symmetry).** [not included in this package].
**R13 (direct search on S³ without wedge symmetry).** [not included in this package].

**R16 (K and M both unknown: sheets of wedge solutions).** R3 follows curves at M = 4. Here M and K are both unknown, and the values of φ at the two corners T1, T2 of the wedge are prescribed (wedge_sheet.py, with the block solver of wedge_fast.py). The solutions then form two-dimensional sheets, and a solution on S³ of the static equation is a point of a sheet where M = 4 and K is an integer.
Sheets 1 and 2 are the ones that contain the first and the second unequal branch of R3. For a fixed depth φ(T1) the solutions of a sheet form a curve. Each curve was followed from φ(T2) ≈ φ(T1), beyond which the picture repeats itself with T1 and T2 exchanged (for φ(T1) = −4.2 and −4.8 only from φ(T2) = −3.96 and −4.42), over the maximum of φ(T2) (not passed for φ(T1) = −3.2 and −4.8) and on to K = 2.2, or until the residual reached 2·10⁻³:
| sheet | φ(T1) | K where M = 4 (φ(T2) there) | M where K = 1 | the same from the ODE for LCF solutions | M where K = 2 |
|---|---|---|---|---|---|
| 1 | −1.2 | 0.9023 (−0.84) | 4.26488 | 4.26489 | 5.91 |
| 1 | −1.4 | 0.8960 (−0.71) | 4.30093 | 4.30096 | 6.06 |
| 1 | −1.6 | 0.8877 (−0.62) | 4.35225 | 4.35226 | 6.25 |
| 1 | −2.1 | 0.865 to 0.866 (−0.50) | 4.49806 | 4.49812 | 6.53 |
| 1 | −2.7 | 0.850 to 0.851 (−0.47) | 4.55573 | 4.55581 | 6.46 |
| 1 | −3.4 | 0.8490 (−0.48) | 4.53115 | 4.53115 | – |
| 1 | −4.2 | 0.8512 (−0.49) | 4.52265 | 4.52269 | – |
| 2 | −3.2 | 1.0088 (−2.41) | 3.98015 | 3.98014 | 5.66 |
| 2 | −3.6 | 1.0105 (−2.29) | 3.97666 | 3.97666 | 5.65 |
| 2 | −4.0 | 1.0119 (−2.25) | 3.97367 | 3.97367 | 5.66 |
| 2 | −4.8 | 1.0129 (−2.25) | 3.97143 | 3.97142 | – |

For φ(T1) = −2.1 and −2.7 the computed points next to M = 4 are far apart, and the fourth decimal of K depends on the interpolation; the branch of R3, which has more points along M = 4, gives 0.8655 and 0.8505.
The points with M = 4 agree with the branches of R3: K up to 4·10⁻⁴, mostly the error of the interpolation between the computed points, on five of the seven curves of sheet 1 up to 6·10⁻⁵ and on sheet 2 up to 5·10⁻⁶. (This is a check of consistency, not an independent one: R3 used the same solver and the same start states.)
On each of the 11 curves in the table M − 4 changes sign exactly once between computed points, and so does K − 1, and M and K always change in the same direction. At M = 4 K is not an integer, and at K = 1 M is not 4. The solution at K = 1 is the rotationally symmetric one with two tips of different depth: M and φ(T2) agree with the ODE (lcf_unequal.py) up to 8·10⁻⁵ and 2·10⁻⁴, and the LCF defect goes to 0 in proportion to |K − 1| (for φ(T1) = −1.6 it is 0.0038 at K = 0.913 and 0.0012 at K = 1.027). The ODE code has nothing in common with the wedge solver, so this is an independent check of the values at K = 1. If K = 1 consists of LCF solutions everywhere on these sheets, as on the 11 curves, then M = 4 and K = 1 cannot meet there, because at M = 4 all rotationally symmetric solutions with depths between −9 and 0.6 have equal tips (R3). The ODE alone also closes the gaps between the curves: followed in φ(T1), these LCF solutions with unequal tips have M between 4.248 and 4.556 for −8 ≤ φ(T1) ≤ −1.0 (sheet 1) and between 3.971 and 3.983 for −8 ≤ φ(T1) ≤ −2.76 (sheet 2) (found in review 14, computed again with wedge_sheet.py ode).
On the eight curves that reach K = 2 (four tips on S³, alternately of two depths) M is at least 5.65 there; this is not in conflict with R4b [not included in this package].
States for which the iteration did not converge were accepted if the residual was below 3·10⁻⁴. This concerns at least 46 of the 247 points, all with K < 0.90 and M < 3.75, where K is uncertain by about 0.01; none of them is next to a crossing in the table.
Two more curves, φ(T1) = −1.0 and −2.9, run close to the states with equal tips, where the sheets branch off, and are not in the table. On −1.0 the errors are 2·10⁻³ in K and 4·10⁻³ in M. On −2.9 the points with φ(T2) ≤ −2.76 did not converge; there M = 4 is met three times, at K = 1.0027 and 1.0029 (next to the state with equal tips, K = 1.0029, and probably artefacts) and at K = 1.0080. K is not an integer at any of them. (The table command includes these two curves in its last lines, which therefore show larger differences.)
The sheet of the third branch was tried but not resolved: there K − 1 and M − 4 are only about 10⁻³ at the crossings, and near K = 1 a conformal gauge direction is almost degenerate, so the iteration did not converge to this accuracy (data/wedge_sheets/sheet3_unresolved). For the third branch only the result at M = 4 in R3 is available.
Three curves (φ(T1) = −1.4 and −2.1 on sheet 1, −3.6 on sheet 2) were computed again on a finer grid: K where M = 4 changed by at most 2·10⁻⁵, M where K = 1 by at most 8·10⁻⁵, M where K = 2 by at most 10⁻³ (data/wedge_sheets/fine).
So on these 11 curves, and on the two others, there is no point with M = 4 and K an integer. Between the curves this is an interpolation, supported by the 18 and 17 states of R3 along M = 4.
As a test of this interpolation six more curves were computed in the gaps, after review 14 and checked only by the author (143 points, data/wedge_sheets/gap): φ(T1) = −1.8, −2.4, −3.0, −3.8 on sheet 1 and −3.4, −4.4 on sheet 2. Each meets M = 4 once, at K = 0.878, 0.856, 0.849, 0.850 and 1.0096, 1.0127, and K = 1 once, at M = 4.413, 4.546, 4.547, 4.524 and 3.978, 3.972; these values of M agree with the ODE up to 1.3·10⁻⁴, on the curve −1.8 up to 5·10⁻⁴. The three curves that reach K = 2 have M ≥ 5.65 there. (On −1.8 there is one step, at K = 0.56 and next to a state that did not converge, where M and K change in opposite directions.)
 It is about wedges with at most two tips, one at each corner. It does not cover K above 2.2 (above 1.83, 1.36 and 1.67 on the three curves that end earlier), depths φ(T1) outside [−4.2, −1.0] on sheet 1 and [−4.8, −2.9] on sheet 2, rings, more tips per wedge, the third sheet, or the further sheets that the scaling argument predicts near depths −5.95, −7.6, ….
A first attempt with random starts, real K and M free (search_K.py) gave 40 converged states from 546 starts: 10 on the ring family (M = 8), 3 tip-and-ring states (M > 11), 24 necklaces of equal tips (for the 17 of them with depth −0.15, M increases with the number of tips), and 3 with residuals above 10⁻² (M = 3.38, 7.89, 8.79) that were not resolved. All resolved states belong to known families. None of the 145 starts with a deep tip converged, so that search had no power for deep tips and is not counted as evidence.

### 4.4 What the evidence does not show
 - The families are isolated curves found by continuation and by random starts. A family that has no member at moderate depth, or that is not reached from the starts used, would be missed.
 - Deep tips without circle symmetry are resolved only when all tips lie on one orbit of a reflection group, and then only to res 5·10⁻² at depth −1.6. Several deep tips of different depth in general position were not computed.
 - On the wedge family with two tips (R3) the third branch of unequal tips was followed only up to a difference of 2.3 between the depths, and further branches, expected near depths −5.95, −7.6, …, were not computed. For these only the scaling argument says that they miss K = 1.
 - Only tips at points were followed to large depth. Deep rings, and combinations of deep tips and rings, were seen only at M ≥ 7.8.
 - The picture suggested by all tables is that each number of tips has its own range of M, that this range moves up with the number of tips, and that M = 4 is reached with two tips only. This is a heuristic statement. No candidate for a non-LCF solution at M = 4 was found.

## 5. Sources opened for this file
- [HPW] C. He, P. Petersen, W. Wylie, *On the classification of warped product Einstein metrics*, arXiv:1010.5488 (Prop. 2.1, Prop. 2.8, Theorems 1.5 and 7.9 and Remark 1.6 read; Prop. 2.1 and Theorem 1.5 used for real m > 1 as stated there, Prop. 2.8, real analyticity, and Theorem 7.9, the local form of Theorem 1.5, only for m = 2; what is used of Theorem 7.9 is also proved directly at the end of 3.8, Step 8).
- [GV] M. J. Gursky, J. A. Viaclovsky, *Rigidity and stability of Einstein metrics for quadratic curvature functionals*, arXiv:1105.4648 (Lemma 2.10 and its proof read; the slice claim in 2.5 is proved directly instead).
- [K] K. Kröncke, *Spectra, rigidity and stability of sine-cones*, arXiv:2011.03533 (introduction and Theorem 1.10 read; related work, not used in a proof). Theorem 1.10 (i): the sine-cone over a closed Einstein manifold with Einstein constant n−1 has bounded infinitesimal Einstein deformations if and only if that manifold has. For m = 2 the total space of our sine-cone is
the sine-cone over S² × S², so the case "m = 2, sine-cone" of Claim A (iii) is contained in this circle of results. New here are real m, the cone and the bowl in the same gauge, and the uniform nonlinear statement.
- G. W. Gibbons, S. A. Hartnoll, C. N. Pope, *Bohm and Einstein-Sasaki metrics, black holes and cosmological event horizons*, arXiv:hep-th/0208031 (abstract and introduction read; related work): the Böhm metrics on S³ × S², which are the total spaces of the LCF solutions for m = 2, have negative modes of the Lichnerowicz operator.
- [CN] J. Cheeger, A. Naber, *Regularity of Einstein manifolds and the codimension 4 conjecture*, arXiv:1406.6534 (introduction and Section 2 read: tangent cones of noncollapsed limits are metric cones, main theorem on the dimension of the singular set, ε-regularity; used in 3.8).
- [CJN] J. Cheeger, W. Jiang, A. Naber, *Rectifiability of singular sets in noncollapsed spaces with Ricci curvature bounded below*, arXiv:1805.07988 (statements on volume convergence, on almost volume cones and on the cross sections of tangent cones read; used in 3.8).
- T. Ozuch, *Noncollapsed degeneration of Einstein 4-manifolds I, II*, arXiv:1909.12957, 1909.12960 (abstracts only; related work): in dimension 4 every desingularisation of an Einstein orbifold in the Gromov–Hausdorff sense comes from a gluing-perturbation. Theorem 3 is a statement of this type for the conical models above, with the conclusion that nothing new arises from LCF pieces.
- E. Bahuaud, S. Gunasekaran, H. K. Kunduri, E. Woolgar, *Static near horizon geometries and rigidity of quasi-Einstein manifolds*, arXiv:2208.02962 (Theorem 1.2 and remarks read; the source of the problem, not used in a proof).
- Abstracts only, read through the arXiv API in a keyword search for novelty, not used: arXiv:2612.41231, 2606.08047, 2606.05519, 1712.03789, 1801.00421, 1607.05766, 1507.01782, 1110.2456, 2612.09848, 2504.18475, 2504.07860, 1904.11283, 2406.20068.
- The prior package, the materials of #8960 (`../PC-19/`: README.md, parts of proof.md, log.md).
Standard facts used without opening a source: Böhm's existence theorem for the rotationally symmetric solutions (only to name them; no proof depends on it), strong maximum principle, Schauder estimates and elliptic regularity (also on balls in manifolds of bounded geometry), Schauder's fixed point theorem, the Hartman–Grobman theorem, LaSalle's invariance principle, asymptotic integration of linear ODEs at a regular singular end (Levinson), smoothness of isometries of smooth metrics (Myers–Steenrod), the Laplacian comparison theorem for the Bakry–Émery tensor of dimension m+3 (for m = 2 it is the classical comparison theorem on the Ricci-flat 5-manifold N × S² with metric g + u²γ), the theorem of Hopf and Rinow for locally compact length spaces, mapping properties of zero-order pseudodifferential operators on Hölder spaces, the implicit function theorem, simplicity of the ground state of a
Schrödinger operator, Smith's theorem on fixed sets of Z_p actions on spheres, the structure of zero sets of Killing fields, surjectivity of π₁ for quotients by connected groups, the classification of compact surfaces, vanishing of the Cotton tensor as the criterion for LCF in dimension 3, harmonic coordinates and C^{1,α} convergence for metrics with bounded curvature and injectivity radius bounded below, the injectivity radius estimate from a curvature bound and a volume bound (these for 3.7 and 3.8), the theorems of Myers and Bishop–Gromov, Gromov's compactness theorem with convergence of isometric group actions, compactness of closed isometry groups that preserve a compact set, the fact that S³ contains no embedded projective plane (these for 3.8), the theorem of Gauss and Bonnet, and the fact that a geodesic is not a shortest connection to a curve beyond its first focal point (for 3.9).
