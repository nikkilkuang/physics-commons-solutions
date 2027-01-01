# Review F6_1: new section "(R2) and (R3) hold in the domain of outer communication" (Lemmas F6, F7)

Time: started 2026-12-30 13:56 UTC, finished 2026-12-30 14:14 UTC (both from `date -u`).
Text reviewed: `scratch/timelike/F6_draft.md`, md5 a49108b2a735c181409e6f18b842efda (same md5 at the end; my copy: `scratch/review_timelike/F6_draft_snapshot.md`).
Read for context: `solution.md` A.0, D.1, F.1-F.6; `code/thmF_orthogonal.py`; arXiv:0812.3424 (local). Scripts: `scratch/review_timelike/`. No existing file was changed.

## Verdict

**Correct after minor fixes.** I tried to break every step and found no gap; the only inaccuracies are of wording (issues 1, 8). Lemma F6 and Lemma F7 are proved, and (R3) as stated in F.1 follows completely.
The fixes are missing reasons and wording; no statement changes. The one that matters most is issue 1: the Poincaré-Bendixson step needs the co-orientation ν to be continuous *across* the leaves. This is true and takes one line. The draft asserts it without a reason and mentions the orientation only in passing, after saying that "only" Jordan's theorem and the local product structure are used; without a continuous orientation the step would be false.
The lemma can also be strengthened: its hypothesis "timelike at one point" is automatic (issue 9).

## Answers

### 1. (T3) from M=I⁺(ℐ)∩I⁻(ℐ): complete

(Φ_{cs}∘y)'=(Φ_{cs})_*(cT+y'), because T is invariant under its own flow. On the compact curve y one has |cT+y'|²=c²|T|²+O(c)<0 and g(cT+y',T)<0 for large c, so the curve is timelike and future-directed. Φ_{cs} keeps the time orientation because 𝒢 is connected. The three pieces fit: p→a→Φ_c(b)→Φ_c(p).
*Pushing off ℐ:* use the flow of a vector field that points inwards on ℐ and vanishes near p and Φ_c(p). On a compact interval "timelike" is an open condition; continuity of ϱ²g is enough.
*Staying in M:* a point x of the new curve has x∈I⁺(p), p∈I⁺(ℐ), and x∈I⁻(Φ_c(p)), Φ_c(p)∈I⁻(ℐ); so x∈M.
Wording: 𝒢 must act on M∪ℐ, not only on ℐ; the end points stay fixed; "another point" is never used (issue 8).

### 2. Step 1, (F12): correct, (T2) is enough

* F(X,Y) is constant (Cartan formula, [X,Y]=0). F(ξ,∂₁) and F(∂₁,∂₂) vanish because of the zero of ∂₁, F(ξ,∂₂) by (T2).
* ι(F∧F)=2[F(X₁,X₂)ι₃F−F(X₁,X₃)ι₂F+F(X₂,X₃)ι₁F]=0. So ι⋆F is constant, and 0 at the zeros of ∂₁.
* d(ι⋆dX^♭)=−2 ι⋆(Ric(X)^♭) in my convention. The terms ∝X^♭ drop out. With E=(ι_XF)^♯, which is orthogonal to 𝔞 because F(X,Y)=0, the rest is ±(ι⋆F)E^♭=0. So ι⋆dX^♭ is constant, and 0 at the zeros of ∂₁.
* *Killing horizon of ξ:* the null generators have no expansion, shear or twist, so R(ξ,ξ)=0. The Λ and F² terms carry |ξ|²=0. E=(ι_ξF)^♯ is orthogonal to ξ, so |E|²≥0 with equality only for E∥ξ. Then F(ξ,∂₂)=g(E,∂₂)∝g(ξ,∂₂)=0, since ∂₂ is tangent to ℋ. Correct, for every Λ, degenerate or not.

*Checked.* `step1_identities.py`: for 300 random metrics that are not block diagonal the factor is −2.000000000; if any one of the four constants F(ξ,∂₁), F(ξ,∂₂), F(∂₁,∂₂), ι⋆F is non-zero, the source of ι⋆dX^♭ is non-zero for generic F. So the third clause of (T2) is not redundant.
`cclp_check.py`: the two-rotation black hole of hep-th/0506029 (|λ|=1, F∧F≠0), in coordinates regular at r=r₊: field equations hold to 1e-25; F(X,Y)=0, ι⋆F=0 and (F12) hold to 1e-43 outside, on and inside the null orbits. The author's script reproduces.

### 3. Step 2: correct

* *Axis points.* The isotropy circle acts faithfully on T_pM and fixes 𝔞_p (dimension 2), so it rotates exactly one plane, with weight ±1. An invariant form on that plane is a multiple of the Euclidean one; the plane is orthogonal to the fixed space, so the multiple is non-zero, and it is positive because there is only one time direction. So E_p is spacelike and T_p𝒜 is Lorentzian, *also if 𝔞_p is degenerate*. Corners: same argument, two different characters, ξ_p timelike.
* *Blow-up.* M̃ is the real blow-up of M∖{corners} along the closed submanifold 𝒜. The action is free on {u=0} because the isotropy circle turns the directions e with weight ±1. It is proper because M̃→M∖{corners} is proper and equivariant.
* *|η|⁻²η^♭.* With x=(u cosφ,u sinφ): |η|²=u²a, a→1; g(η,∂_A)=x¹g_{2A}−x²g_{1A} with g_{iA}=O(|x|). So b_A is smooth in (u,φ,y).
* *Rank.* At u=0 X₁^♭, X₂^♭ restrict to independent forms on T_p𝒜 (non-degenerate), and the third form is dφ+…: rank 3, so 𝒟 has rank 2.
* *Integrability at u=0.* The Frobenius identity extends by continuity. Since ∂_u∈𝒟, the leaves near the boundary are [0,ε)×(curves in ∂M̃), so there is no problem with Frobenius on a manifold with boundary.
* *Plane.* By the slice theorem M/𝒢 is a topological surface with boundary (half planes at axes, quarter planes at corners) and interior 𝖡'. A collar gives the homotopy equivalence, and ∂≠∅ gives non-compactness. A simply connected non-compact surface is ℝ².

*Checked* (`cclp_axis.py`, both axes, at a regular and at a null orbit): |η|⁻²η^♭ converges with error O(u²) and has no du-component; rank 3; Frobenius expressions vanish at u→0.
Unstated: the action must be effective (issue 3).

### 4. Step 3: correct, also at u=0

The argument in the draft is right. Independent proof that K is constant: let ω₁,ω₂,ω₃ be the forms that define 𝒟 on M̃. By integrability up to the boundary dω_i=Σα_ij∧ω_j with smooth α_ij. As 𝓛_Kω_i=0, for V∈𝒟

    V(ω_i(K)) = −dω_i(K,V) = Σ_j α_ij(V) ω_j(K),

a linear homogeneous ODE along every curve in a leaf. So if all ω_i(K) vanish at one point, they vanish on the whole leaf, with the same K, including u=0.
*Checked on CCLP:* the K fixed on the axis by "radical of 𝔞_p" and (|η|⁻²η^♭)(K)=0 is ∂_v+Ω_φ∂_φ+Ω_ψ∂_ψ of the leaf r=r₊, to 50 digits, on both axes (`extra_checks.py`).

* *Closed:* the null set is {q: K_q∈𝒟_q for some K in the unit sphere of 𝔞}; the sphere is compact and 𝒟 is continuous.
* *Disjoint:* if two leaves meet at z, then D_{q'}=gD_q. So they coincide, and the germ at z is unique (injective immersion).
* *Flow boxes:* let X be a timelike field along a local section of π. 𝒟∩X^⊥ is a spacelike line that depends continuously on the point of 𝒵. Its geodesics have uniform existence time and C²-bounds, and π∘c is an immersion. This gives graphs over a common interval; two graphs that meet coincide by an open-closed argument.

### 5. Step 4: correct

* T_qS=𝔞_q+𝔞_q^⊥=(𝔞_q∩𝔞_q^⊥)^⊥=K_q^⊥, so S is null (a Killing prehorizon of K). −g(K_q,·) induces on T_z𝖡' a functional with kernel T_zs that is positive on future timelike vectors. It does not depend on q over z, because 𝒢 is connected.
* *Continuity across leaves: true, but not justified in the text.* Take X as above, future-directed. π_*X is continuous near z, transversal to *all* leaves of 𝒵 there, and on the side ν. See issue 1.
* *Deformation: legitimate.* First avoid M∖M' (codimension ≥2, end points in M'). 𝖡' is contractible, so M'≅𝖡'×𝒢 and γ=(Γ,h). Every C¹-small perturbation Γ_ε with fixed end points lifts to (Γ_ε,h), which is still timelike. A generic Γ_ε is an immersion with finitely many transversal double points, none at z₀. (F13) holds for every timelike γ, so it survives. Γ'≠0 on leaves, because 𝔞_q contains no timelike vector there.

### 6. Step 5: correct

* *(a)* Correct. No simplicity of Γ is needed.
* *Decomposition.* Remove the first loop, repeat; the remaining curve always starts and ends at z₀. At a cut point w on a leaf, the incoming and the outgoing velocity belong to different branches, but both lie strictly on the ν-side. So every partial curve passes from − to +.
* *s⁺ enters Δ.* At z₀ the rays −v_in (side −) and v_out (side +) separate the two directions of s, so exactly one half of s starts into the interior. The same holds at corners.
* *s⁺ cannot leave Δ.* If s⁺ meets Γ₁ again, there is a first such point z₁ (transversality at z₀), and z₁≠z₀ by (a). The arc σ of s is a cross-cut. The outgoing arc of Γ₁ at z₀ bounds Δ₊ and reaches z₁ from the side +, but (F13) requires that it arrives from the side −. Contradiction. s⁺ has no end in Δ, because Δ⊂𝖡' contains no axis point.
* *Poincaré-Bendixson for the lamination: valid.* My proof: 𝒵∩Δ is compact with uniform flow boxes, so s⁺ has infinite length and ω(s⁺)⊂𝒵∩Δ is non-empty, closed and a union of leaves. (It does not meet Γ₁, because a leaf through a point of Γ₁ leaves Δ.) Let Σ be a small transversal at w∈ω(s⁺). By continuity of ν all leaves cross Σ in the same direction. So Jordan's theorem, applied to an arc of s⁺ between consecutive hits plus a piece of Σ, makes the hits monotone, and ω(s⁺)∩Σ={w}. Take a leaf s'⊂ω(s⁺). If it is not closed, take w∈ω(s'⁺): s' hits Σ infinitely often, but only at w, so it is closed after all.
* *𝒵 with interior, or infinitely many accumulating leaves:* no difference. The proof uses only that 𝒵 is closed, the flow boxes and ν; nothing is assumed about 𝒵∩Σ.
* *Orientation is indispensable.* The irrational foliation of T² modulo x→−x, with its four separatrices blown up (Denjoy), is a compact lamination in the plane with local product structure and **no** closed leaf. It is not orientable. `step5_orientation.py` (for the foliation itself, before the blow-up): one leaf hits a small transversal 40 times in one direction and 41 times in the other, and the hits are not monotone. Here time orientation excludes this.
* *Simple connectedness is indispensable.* g=2dvdr−(1−cos r)dv²+dΩ²+dz² with r periodic satisfies (F12) and (T3), but 𝔞 is degenerate at r=0 (`need_simply_connected.py`). (It does not solve the field equations; it tests Steps 2-5, which use only (F12).)

### 7. Step 6: correct

W≠0 on M', so its sign is constant; W>0 means signature (−,+,+). At an axis Gram(X₁,X₂,η) has mixed terms O(u²), so its determinant is |η|²(det Gram(X₁,X₂)+O(u²)). The change of basis gives a positive factor. Limit ≥0 and ≠0, so the signature is (−,+). Corners are covered by Step 2.

### 8. Definition and Lemma F7

*Definition: reasonable, not contradictory.* The tube is S¹×B³ and does not contain the origin; ∂₁ vanishes at both poles, ∂₂ nowhere on ℋ. With a ball instead of 𝒯 it is the structure expected of the known extremal black holes in AdS5 (not checked in detail). Rotating rings are covered: only *some* T∈𝔞 must be timelike on ℐ, and ξ=T+Ω₁∂₁+Ω₂∂₂ may be spacelike there. The boundary metric on ℝ×S³ is arbitrary, so the class is larger than "global AdS5" in the strict sense. *Not* covered, by definition: bubbles or further horizons in M. Two points should be made explicit (issue 6).

*Lemma F7: (R3) follows completely.* (T1)-(T3) hold; M/𝒢={(a,b): a,b≥0, a²+(b−1)²>¼} is contractible; the components 𝒜_± and the isotropy groups are as stated; c₋ reaches the corner z=0 at finite distance; c₊ has infinite length; ξ, ∂₂ are independent on 𝒜₊. Two reasons are missing, both facts are true:
* *c_± runs through all orbits* does not follow from "isometric" alone; c_± could a priori end at an inner orbit by running off along it. It cannot: by homogeneity all normal geodesics of an orbit 𝒪 exist for the same length δ>0 on both sides, and a geodesic orthogonal to the orbits that comes closer than δ to 𝒪 is one of them.
* *Length ≥C⁻¹∫dϱ/ϱ* needs |dϱ(ċ₊)|≤|dϱ|_g. In Lorentzian signature this is not automatic. It holds because ϱ is 𝒢-invariant: ∇ϱ is tangent to 𝒜₊ and orthogonal to 𝔞, hence parallel to ċ₊. The bound C exists because {z₁=0}∩ℐ is a single orbit.

### 9. The last two sentences: correct

(R1) gives ∂₁ a zero in M, F(ξ,∂₂)=0 (Killing horizon) and a timelike vector near ℋ. So (R1) and (T1)-(T3) give (R2), which is all that is used of (R2) in part 2 and in Corollary F1 (III). For M≅ℝ×S¹×(ℝ³∖B³) the orbit space is {(ρ,z): ρ≥0, ρ²+z²>1}, simply connected, while π₁(M)=ℤ.

### Unstated assumptions

| property | used? |
|---|---|
| effective action | **yes, not stated** (issue 3) |
| completeness | of the Killing fields only (part of "𝒢 acts"); no geodesic completeness |
| global hyperbolicity, chronology, stable causality | no. The U(1)² orbits need not be spacelike |
| analyticity | no |
| simple connectedness of M | no, only of M/𝒢 (stated) |
| smoothness at the horizon | only F continuous up to ℋ, if the third clause of (T2) is evaluated there, and C²>0 through (R1) |
| orientability | not for λ=0 (⋆ up to sign is enough); for λ≠0 it is part of the theory |

## Issues

| # | severity | place | problem and proposed fix |
|---|---|---|---|
| 1 | minor, **should be fixed** | Step 4, l. 41-42; Step 5(b), l. 48-49 | Continuity of ν across the leaves is asserted without a reason, and Step 5 says that the Bendixson proof uses "only Jordan's theorem and the local product structure". That is not enough (example in answer 6); the orientation, mentioned right after it, is an essential ingredient. Fix, Step 4: "ν is continuous on 𝒵∩𝖡': for a continuous future-directed timelike field X along a local section of π, π_*X is transversal to all leaves and points to the side ν." Step 5: "uses only Jordan's theorem, the local product structure of Step 3 *and a continuous orientation of the leaves*, which is given by ν and the orientation of the plane". |
| 2 | minor | Step 5(b), l. 48 | Poincaré-Bendixson is quoted for a lamination, not for a flow. Add the four-line proof of answer 6, or a reference for laminations. |
| 3 | minor | (T1), l. 7 | Effectiveness is missing. If ∂₁≡0, then ∂₁ "has a zero", every isotropy group contains a circle, M'=∅ and Step 2 is empty, although (T1) as written holds. Write "acts effectively and properly". |
| 4 | minor | Step 4, l. 42 | Say "with fixed end points" and why any perturbation of Γ is allowed: M'≅𝖡'×𝒢, γ=(Γ,h)→(Γ_ε,h); generic Γ_ε is an immersion, z₀ is not a double point. |
| 5 | minor | Lemma F7, l. 58-60 | Add the two missing reasons: (i) homogeneity, for "runs through all orbits"; (ii) "ϱ is 𝒢-invariant, so ∇ϱ∥ċ₊", for the length estimate. |
| 6 | minor | Definition, l. 53-54; (T3), l. 11 | Say that ξ acts by translations of ℝ, and that M∪ℋ∪ℐ is 𝒢-equivariantly ℝ×(closed ball∖𝒯), so that 𝒢 acts on M∪ℐ (used in (T3)). Say in one sentence that bubbles and further horizons in M are excluded by definition, also where the summary speaks of "rings in global AdS5". |
| 7 | minor | Step 3, l. 38-39 | "It is closed" and the common interval have no reason. Add "(the unit sphere of 𝔞 is compact)" and "(e∈𝒟∩X^⊥ depends continuously on the point, X timelike)". |
| 8 | cosmetic | l. 9; l. 12; l. 14; l. 25 | (T3): "another point" → "a point", nothing else is used. (T3) proof: end points stay fixed. Lemma F6: C²>0 is proved in F.2 for Λ<0 only, while (T) allows all Λ. Step 2: an invariant form on a rotated plane is "definite *or zero*" (zero is excluded by the orthogonal splitting). |
| 9 | optional, strengthens the lemma | Lemma F6, l. 14; Step 6 | "If 𝔞_p contains a timelike vector at one point" is automatic. If 𝔞_p were spacelike on M', the quotient metric on 𝖡'≅ℝ² would be Lorentzian. One of its two null line fields is then a co-oriented foliation of the plane that every Γ of Step 4 crosses in one direction only, and Step 5 applied to it gives a contradiction. So **(T1)-(T3) alone imply (R2)**, and C²>0 is not needed. |
| 10 | editorial | whole section | "F.6" is already "Scope" (`solution.md` l. 987): renumber. In F.1 M∖ℋ is the exterior, here M is: say so. 𝒟 is already an operator in F.2, and E is used twice (Step 1, Step 2). Update the places that still *assume* (R2)/(R3): table and text of Section 0 (l. 18, 19, 22, 41), F.1 (l. 780), the sentence after Corollary F1 (l. 800), Scope (l. 993). Add `thmF_orthogonal.py` to `README_codes.md` and to "Reproduction"; it is in neither. |

## What I verified and what I only read

*Derived myself:* everything in answers 1-9, including the ODE proof of Step 3, the Bendixson argument for laminations, the strengthening in issue 9 and the two controls in answer 6.
*Checked by computer (own scripts):* the identities of Step 1 on random metrics; field equations, (F12), blow-up boundary and constancy of K on the CCLP solution; the two controls. The author's script was run from a copy.
*Only read or taken as given:* the near-horizon form (D1) and C²>0 (F.2); Theorem F, Lemma F4 and Corollary F1; the literature behind arXiv:0812.3424. That paper refers for its planar argument to Chruściel-Costa, Theorem 5.6, which is not available locally, so I could not compare Step 5 with it. The draft does not depend on it.
