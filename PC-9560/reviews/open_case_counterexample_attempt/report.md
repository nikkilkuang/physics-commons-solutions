> **Header added for the submission.** AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. This file is an attempt at the open case written by one of them, the run's file. It is unchanged. It refers to the text as it was at the time of the report (section, line and equation numbers may have changed since), and it may name files of the run folder that are not in these materials (`plan.md`, `log.md`, `status.json`, `scratch/`, `sources/`). The session of the subagent is in `trace/subagents/` (see `reviews/README.md`).

---

# Open case of rule (b): attempt at a counterexample (fresh context, time box 2027-01-01 06:42:45–07:12:45 UTC)

**Outcome: no counterexample, and no general exclusion.** What I can write down completely is an exclusion of one class of building blocks:
thin or thick DEC layers over S_r that have a weakly untrapped outer side and whose structure is periodic (Theorem A) or homogeneous (Lemma B, quantitative) in the directions tangent to S_r. K, curvature and matter may be arbitrarily wild, and no spacetime development is used.
The open question is thereby reduced to, but not settled at, the *edge* of the contact set (Section 2).
I thought alone for 15 minutes (until 06:57:51) and then searched plan.md and contact_notes.md. Overlap with them is stated in Section 4. The toroidal exclusion and the null-plane/edge picture come from the first phase; the complete proof of Theorem A and Lemma B were worked out after that search.

Notation: θ_± = H ± P for the normal ν pointing away from S_r, P = tr_ΣK. "Weakly untrapped": θ_+ ≥ 0 and θ_- ≥ 0, i.e. H ≥ |P|.
T* = boundary of the largest region around S_r with H ≤ |P| on its boundary off S_r (T* = S_r if there is none). Rule (b) means that T* meets S_r, and T* is weakly untrapped (H = |P| off S_r, existence and regularity of T* as in Eichmair's theorem; used here only to describe the problem). A counterexample of the type "a cap D of S_r pokes through the neck" has T* ∩ S_r = D tiny and S_r∖D hidden under T*.
At scales ≪ r the sphere S_r is a flat plane with θ_± = 2/r ≈ 0, P ≈ 0, ω ≈ 0.

## 1. What is proved

### Theorem A (periodic layers are trivial)
Let M ≅ T²×[0,1], (g,K) smooth on M, DEC μ ≥ |J|, boundary S ⊔ T, ν pointing from S to T, with θ_+ ≤ 0, θ_- ≤ 0 on S and θ_+ ≥ 0, θ_- ≥ 0 on T.
Then (M,g,K) is isometrically immersed as a spacelike hypersurface in a flat spacetime (R²/Λ)×R^{1,1}. S and T are flat tori that are isometric to each other (so |T| = |S|), and both are totally geodesic there (H = P = 0).

*Proof.* (1) Potentials. Let u_± solve Δu_± = ∓(tr K)|∇u_±|, u_± = 0 on S, u_± = 1 on T. (Existence in C^{2,α}: the equation is Δu + b·∇u = 0 with |b| ≤ |tr K|, so W^{2,p} bounds and Leray–Schauder apply; see Hirsch–Kazaras–Khuri.) By Hopf's lemma ∂_νu_± > 0 on ∂M.
(2) Identity. At points with ∇u ≠ 0, for u = u_+ and the level set Σ with Gauss curvature K_Σ,

    div(∇|∇u| + K(∇u,·)) = |∇²u + K|∇u||²/(2|∇u|) + 8π(μ|∇u| + J(∇u)) − K_Σ|∇u|      (1)

(Hirsch–Kazaras–Khuri; I checked it numerically, `check_identity.py`, 3 random jets, difference < 10^{-27}). For u_- replace K by −K, J by −J. The flux through a boundary component on which u is constant and ∂_νu > 0 is −θ_+|∇u| in direction ν, because ∇²u(ν,ν) = Δu − H∂_νu.
Integration (critical points as in that paper, coarea formula, Gauss–Bonnet) gives

    ∫_M [ |∇²u + K|∇u||²/(2|∇u|) + 8π(μ|∇u| + J(∇u)) ] ≤ ∫_S θ_+|∇u| − ∫_T θ_+|∇u| + 2π∫_0^1 χ(Σ_t)dt.      (2)

(3) χ(Σ_t) ≤ 0 for regular t: a spherical component would bound a ball in int M (T²×[0,1] is irreducible), and u would be constant there by the maximum principle. So the right side of (2) is ≤ 0. The left side is ≥ 0 by the DEC. Hence ∇²u_+ = −K|∇u_+| and, in the same way, ∇²u_- = +K|∇u_-|, where the gradients do not vanish.
There |∇|∇u_±|| ≤ |K||∇u_±|. So along a curve that starts on S (where |∇u_±| > 0) the gradient cannot reach 0 (Gronwall), and |∇u_±| > 0 on all of M. Hence every level set is regular and diffeomorphic to S, a torus.
(4) Parallel null sections. On TM⊕Rτ, ⟨τ,τ⟩ = −1, let D_X(Y+aτ) = ∇_XY + aK(X) + (X(a)+K(X,Y))τ. Then N_+ = ∇u_+ + |∇u_+|τ and N_- = ∇u_- − |∇u_-|τ are null and D-parallel. ⟨N_+,N_-⟩ is constant, and it is 2|∇u_+||∇u_-| > 0 on S, so N_± span a parallel Lorentzian plane bundle Π.
Let E = Π^⊥ (rank 2, spacelike, parallel), θ: TM → E the projection. TM∩Π is a line (TM is spacelike, Π is not), so θ is onto.
(5) Flatness. The curvature F of D kills N_±, so F(X,Y) = ω(X,Y)j, with j the rotation by 90° in E. D is torsion free, so F(X,Y)θ(Z) + cyclic = 0. With Z ∈ ker θ this gives ω(Z,·) = 0, hence ω = k θ*vol_E with a function k. The Gauss equation gives

    16πμ = R + (tr K)² − |K|² = 2k Σ_{i<j}(θ*vol_E(e_i,e_j))²,   the sum being > 0,      (3)

so k ≥ 0 because μ ≥ 0. A vector X tangent to a level set Σ_t of u_+ is orthogonal to N_+, so X − θX is a multiple of N_+ and |θX| = |X|. So θ maps TΣ_t isometrically to E and carries the Levi-Civita connection to D^E; the Gauss curvature of Σ_t is k. Then ∫_{Σ_t}k = 2πχ(Σ_t) = 0, so k = 0 on every level set, and F = 0.
(6) So the universal cover of M has an isometric immersion Φ into R^{3,1} with second fundamental form K, N_± are constant vectors and u_± = ⟨N_±,Φ⟩ + const. S̃ lies in the plane {u_+ = u_- = 0}, T̃ in the parallel plane {u_+ = u_- = 1}. The orthogonal projection along Π restricts to local isometries of the complete surfaces S̃ and T̃ to R², so to isometries.
They are equivariant for the same action of π_1(M) = π_1(S) = π_1(T) = Z² on R². So S ≅ T. ∎

*Remarks.* (i) Time-symmetric special case: rigidity of tori in R ≥ 0. (ii) For other topologies (for example lattices of tiny black holes whose insides are closed off by DEC regions) the rigidity theorem of Eichmair–Galloway–Mendes ("Initial data rigidity results", homotopy condition) should give M ≅ T²×[0,1] first. I quote this from memory and could not check its wording offline; Theorem A itself does not use it.

**Corollary A1.** Let L_n be DEC layers over flat tori (the period cells of a layer over a piece of S_{r_n}, in units of the period ℓ_n ≪ r_n) that converge smoothly on T²×[0,1], with θ_±(S) ≤ o(1) and θ_±(T) ≥ −o(1). Then |T|/|S| → 1. (Theorem A for the limit.)
So a fixed periodic microstructure (folds, folds with strings or shells at the creases, ripples in phase with null dust or gravitational waves, umbilic bumps) cannot shrink S_r∖D and have a weakly untrapped outer side. This answers the expectation in contact_notes, Notes 146.4: the factor is exactly 1.

### Lemma B (homogeneous layers, quantitative, no compactness)
g = ds² + a²dx² + b²dy², K = k ds² + a²p dx² + b²q dy² on [0,l]×T², all functions of s only, DEC. Put κ(s) = ∫_0^s k and L_± = ∫_0^l e^{±κ}ds (the null lengths of the layer). If θ_±(0) = η_± ≥ 0 and θ_±(l) ≥ 0, then

    |log(a(l)/a(0))| ≤ (η_+L_+/2)^{1/2} + (η_-L_-/2)^{1/2},   and the same for b.      (4)

*Proof.* Put α_± = a'/a ± p, β_± = b'/b ± q, so θ_± = α_±+β_±. The constraints are (computer algebra, `check_layers.py`: both differences are 0)

    θ_±' = ±kθ_± − ½(α_±²+β_±²) − ½θ_+θ_- − 8π(μ ± J_s).      (5)

By the DEC, (θ_± exp(∓κ+½∫θ_∓))' ≤ 0. So θ_±(l) ≥ 0 implies θ_± ≥ 0 on [0,l]. Hence (e^{∓κ}θ_±)' ≤ −½e^{∓κ}(α_±²+β_±²), and ∫e^{∓κ}(α_±²+β_±²)ds ≤ 2η_±. By Cauchy–Schwarz |∫α_±| ≤ (2η_±L_±)^{1/2}. Finally log(a(l)/a(0)) = ½∫(α_++α_-). ∎
**Moreover the area never decreases:** (ab)'/(ab) = ½(θ_++θ_-) ≥ 0 on [0,l], so |T| ≥ |S| for every length of the layer; (4) concerns only changes of shape at (almost) constant area.
(Numerical test with wild k: 128 random layers, largest quotient of the two sides 0.64.)

*Meaning.* The bound contains neither K nor the matter. For S_r, η_± = 2/r: changing one tangential length by a factor e^{δ} under a weakly untrapped surface needs max(L_+,L_-) ≥ (1−o(1))δ²r/4, i.e. a layer as long as r in a null direction. Thinness in g does not help.

## 2. The exact point where this stops

1. T* may be trapped-looking inside (a bag over S_r∖D, heavy shells, then a neck): this is no problem for a construction, because only T* itself has to be weakly untrapped. So Theorem A and Lemma B do not exclude hiding S_r∖D. **Everything is decided where T* leaves S_r, at the edge ∂D of the contact set.**
2. There T* has null distance 0 from S_r at ∂D. To be closed and small it has to compress S_r∖D by a factor → ∞ within a lateral distance ρ_n ≪ r_n of ∂D. Where the layer is laterally homogeneous (on scales small against its own variation) this is impossible: by Lemma B areas do not decrease, and even a change of shape of order one needs a null length ≥ c r_n, whereas the null length is 0 at ∂D. So the zone in which T* separates from S_r is not laterally homogeneous at any scale, and there neither A nor B applies. (This sentence is a description of what is left, not a theorem.)
   **Gap (G1):** show that this cannot happen (contact theorem for weakly untrapped T* and unbounded K), or realise it. I could do neither.
3. To first order it cannot happen, uniformly in the matter. Displace S (flat, θ_± = η) by f ≥ 0 along ℓ = τ+ν and w ≥ 0 along ℓ' = −τ+ν. Then δθ_+ = −2Δw − (terms ≥ 0 by the DEC)·w − (…≥ 0)·f, and the same for δθ_- with f and w exchanged. So θ_±(T*) ≥ 0 gives Δf ≤ η/2, Δw ≤ η/2 (up to the curvature of S), and f = w = 0 at a contact point forces averages O(ηR²) on discs of radius R. No bound for the matter is used.
   This is a linearised statement (not a proof for T*). The nonlinear equation on a null hypersurface with shear has further terms, quadratic in ∇f, multiplied by the shear. With unbounded shear near ∂D I have no sign for them.
4. By the same token a counterexample needs all of the following near ∂D: no smoothly convergent blow-up, centred at a point of ∂D, at the scale where T* separates from S_r (in a smooth limit T* = S near the contact point, by the strong maximum principle); genuinely three-dimensional structure (for structures that are product-like along the edge the 2+1-dimensional slope argument speaks against it: both null slopes of T* are monotone; by hand, not written out here);
   no regular NEC development up to the null hypersurfaces N^±(S) and N^∓(T*) (contact_notes, Notes 136).
5. **Gap (G2):** T* touching S_r and being large, with small mass. Nothing here treats it.

## 3. Other ideas and why they fail (by hand unless stated)

* *Leave S_r along a null plane.* T = {t = x_3 = f(x')}, f = 0 on D, has θ_+ = 0 for every f and all curvature in K(ν,ν); so one null expansion can hide S_r∖D for free, in Minkowski space. But θ_- = −2Δf < 0 somewhere near the rim (f ≥ 0 vanishes on D, so it is not superharmonic). So T has H ≤ |P| off D but is not T*; T* lies farther out, and whether it still touches S_r is again question (G1). For a weakly untrapped surface both null heights f and w have to be superharmonic (to first order).
* *Hide one part with T_+ (θ_+ = 0) and another with T_- (θ_- = 0).* Rule (b) uses H² = P² pointwise, so T* encloses both, and T*∩S_r ⊂ D_+∩D_-. One is back at a common cap.
* *Fine folds (Remark 6) plus matter at the creases.* At a crease with boost ±a the outer side is weakly untrapped only if a string with deficit angle α, cosh(a)cos(α/2) ≤ 1, sits below it. Every crease then turns T towards S_r, and T closes up around the strings. Periodic versions are excluded by Theorem A.
* *Null shells (dust or gravitational waves) crossing S_r∖D.* By Penrose's cut-and-paste (to first order), S_r∖D seen from the far side is the surface (w_2−w_1, x', w_1+w_2) with w_i = 0 on D and Δw_i ≥ 0 by the null energy condition, so w_i ≥ 0 in the mean over circles: it bends up towards T*. The sign is wrong.
* *Lattices of tiny black holes over S_r∖D.* They act as matter of positive mass: same sign as shells. Periodic ones: Remark (ii) after Theorem A.
* *Umbilic K = (h/2)g.* DEC reads R + (3/2)h² ≥ 2|∇h| and surfaces H = |h| are critical points of area minus ∫|h|, so they have the stability inequality of the case K = 0; the argument of Prop. 4.4 should go through (not written out; contact_notes, Notes 137, item 4, says the same).
* *Extremal or long throats.* To reach S_r the area has to grow again inside the throat, so there is a minimal surface strictly enclosing S_r unless the throat touches S_r: again the edge.
* *Contact set of large size (a hemisphere pokes out).* Then the neck has size ~ r and, for K = 0, the mass is ~ r ≫ r³. No use.
* *Spikes.* Superharmonic f may have logarithmic poles, so T* may have exponentially thin tubes away from S_r; but it still covers almost all of S_r.

## 4. Relation to the existing notes, and checks
Already in contact_notes.md (found after my own phase; all by hand there): the potentials u_± (Notes 34, 131–133) and their K-free combination (Notes 37), the linear superharmonic argument (Notes 38, 57, 80), the 2+1 argument (Notes 2, 12, 144), the regular-development case (Notes 136), flat-space periodic wrinkles by spinors (Notes 15), growth of area in T²-symmetric columns (Notes 89, in the Jang gauge), and the heuristic "compression needs length" for K = 0 (Notes 146).
There the rigidity of periodic DEC layers is "expected, not checked" (Notes 146.4; also used heuristically in Notes 57.3).
New here, as far as the search shows: the complete proof of Theorem A for arbitrary DEC layers, and the proof of Lemma B from the constraints alone, with the bound (4) for arbitrary K. Neither has had an independent review. Neither closes the open case, and neither gives a reason to change the claim "partial result".
Scripts: `check_identity.py` (identity (1)), `check_layers.py` (equation (5) by computer algebra, bound (4) numerically).
