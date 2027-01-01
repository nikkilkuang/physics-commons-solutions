## C. Rigidity of the homogeneous S¹×S² horizons: consequences for rings with any asymptotics

Theorem A gives a ring horizon with *locally* AdS5 asymptotics. Here we prove a statement in the opposite direction that does not depend on the asymptotics, so it also applies to
rings in global AdS5: if the solution has U(1)² symmetry and its near-horizon geometry is one of the homogeneous ones (the only ones with U(1)×SO(3) symmetry) of type I (any λ) or of type II with λ=0, then the whole
Taylor expansion of the solution at the horizon is fixed, except for countably many values of the dipole parameter. (Type II with 0<λ²<3/4 is treated with SO(3) symmetry in part E and with U(1)² symmetry in F.4, Lemma F5.) The method is that of Li–Lucietti (arXiv:1509.03469, 1809.08164), Katona–Lucietti (arXiv:2309.04238) and Katona
(arXiv:2403.08467, where the same kind of countable exceptional set occurs for 4D charged de Sitter horizons).

Conventions as in part D: l=|Λ|, μ=2λ/√3.

### C.1 The homogeneous horizons

If the horizon data on S¹×S² are invariant under U(1)×SO(3), the near-horizon geometry is, in Gaussian null coordinates,

    g₀ = 2dv dr + 2h r dv dz + F₀ r²dv² + dz² + a²dΩ²,       F = 𝓔 dr∧dv + 𝓑 a² vol,                                       (C1)

with constants h, F₀, 𝓔, 𝓑, a (there is no invariant one-form on S², and dF=0 excludes other components). The orientation is fixed by ε^{vrzθφ}<0 (coordinates (v,r,z,θ,φ), vol=sinθ dθ∧dφ); part E uses the opposite one. The field equations are equivalent to (computer algebra, `code/deform_lin.py`)

    𝓔(h−2μ𝓑)=0,    h² = (4/3)(𝓑²−𝓔²)+2l,    F₀ = −2𝓔²,    1/a² = (4/3)𝓑²+(2/3)𝓔²−l .                                         (C2)

* **Type I**: 𝓔=0. h² = (4/3)𝓑²+2l, 1/a² = (4/3)𝓑²−l > 0. This is AdS3×S²; it exists for every λ (arXiv:1308.6461). In units 𝓑=1: H:=h² = 4/3+2l/𝓑² ∈ (4/3, 4), l=(H−4/3)/2, 1/a²=2−H/2.
* **Type II**: 𝓔≠0. h=2μ𝓑, 𝓔²=(3/2)l+(1−4λ²)𝓑²>0, 1/a²=(2−(8/3)λ²)𝓑²; it needs λ²<3/4. For λ=0: h=0, 1/a²=2𝓑², AdS2×S²×S¹, the horizon of Theorem A; parameter w:=𝓔²/𝓑² = 1+3l/(2𝓑²) > 1.

In both cases 𝓑≠0 (𝓑=0 would give 1/a²=−l or 1/a²=0), so units with 𝓑=1 are possible. In particular, **for |λ| ≥ √3/2, hence in minimal gauged supergravity (|λ|=1), only type I exists.**

The identification may be twisted, (z,φ) ~ (z+L_z, φ+α), without any change below, because only fields invariant under ∂_z and ∂_φ are considered.

### C.2 Exceptional sets

For integers n≥1, ℓ≥1 put L_ℓ=ℓ(ℓ+1).

Type I (units 𝓑=1, h real, H=h²∈(4/3,4)); K:=(2−H/2)L_ℓ, s:=Hn(n+1), and q(y) := K²−2K(y²+μy+2−H/2)+(y²−H)(y²+2μy). h is *exceptional* (h∈𝓗_λ) if for some n≥1, ℓ≥1 one of

    (P1) Hn(n−1)=K,    (P2) H(n+1)(n+2)=K,    (P3) (s−K)²−(H+4/3)s−(4−H)K=0,    (CS) q(hn)=0 or q(−h(n+1))=0                    (C3)

holds, or, for some n≥1, (CS0) hn=−2μ or h(n+1)=2μ.

Type II with λ=0; s:=wn(n+1), L=L_ℓ. w is exceptional (w∈𝓦) if for some n≥1, ℓ≥1 one of

    (D1) s=L,    (D2) (s−L)²=2L+2ws,    (D3) 3(s−L)²−6ws−2s−2wL−6L+4w=0                                                       (C4)

holds.

**Lemma C1.** 𝓗_λ and 𝓦 are countable. *Proof.* For fixed (n,ℓ) each condition is a polynomial equation in h (or w) that is not an identity: (P1),(P2),(D1),(CS0) are linear in H, w or h
with a non-zero coefficient. At H=0 (P3) and (CS) take the value 4L(L−2), and (D2),(D3) at w=0 take the values L²−2L and 3L(L−2); all are non-zero for ℓ≥2. For ℓ=1 they factor:
(P3)=(s/3)(3H(n²+n+1)−28); q(y)=y(y³+2μy²+(H−8)y−8μ), whose bracket at y=hn, y=−h(n+1) has the h³-coefficient n³+n, −(n+1)³−(n+1); (D2) becomes s(s−2w−4)=0 and (D3) becomes
s(3s−6w−14)=0, i.e. w(n²+n−2)=4 and w(3n²+3n−6)=14, which are not identities. ∎

The sets are countable, hence of measure zero, but not discrete: (P1) alone, H=2L_ℓ/(n(n−1)+L_ℓ/2), gives a dense set. "Non-exceptional" is therefore a genericity condition, like the
condition on the horizon radius in arXiv:2403.08467.

### C.3 Theorem

**Theorem C.** Let (g,F) solve the field equations with Λ<0 and Chern–Simons coupling λ near a degenerate Killing horizon of a Killing field ξ with 𝓛_ξF=0, with compact cross-section S¹×S², and let it be
invariant under a U(1)² that commutes with ξ and acts effectively on the cross-sections. Let g and F be C^∞ up to the horizon (from one side is enough), and let the near-horizon geometry be
(C1).

(I) *Type I, h/𝓑∉𝓗_λ.* Then there are Gaussian null coordinates in which the Taylor coefficients of g and F at r=0 agree, to all orders in r, with those of

    g_c = 2dvdr + 2h(r+½c r²)dvdz + (1+cr)²dz² + a²dΩ²,     F=𝓑a²vol,     for some c∈ℝ                                             (C5)

(extremal BTZ×S² for c≠0; its near-horizon geometry for c=0; both are locally AdS3×S²).

(II) *Type II, λ=0, w∉𝓦.* Then the Taylor coefficients agree, to all orders, with those of a member of the two-parameter family G_{α,τ}, α,τ∈ℝ: G_{α,0} is the analytic local solution with
(B',D')(0)=αv. For α≠0 it is the solution of part A.3 (which has α=1) after (v,r)→(v/α,αr); G_{0,0} is (C1). G_{α,τ} is obtained from G_{α,0} by v→v+τz. (α>0: the solution of Theorem A seen from outside; α<0: seen from inside; τ: momentum along S¹.)

*If g, F are analytic at the horizon, then a neighbourhood of the horizon is isometric to these exact solutions.*

(By Proposition F2 in part F the word "analytic" can be replaced by "C^∞" here, and by Lemma F4 the Corollaries C2 and C4 below hold for C^∞ horizons if (R2) holds, i.e. if the span of the Killing fields contains a timelike vector at every point outside the horizon.)

### C.4 Proof

*Step 1 (expansion).* A U(1)²-invariant cross-section exists (average a section of the ℝ-bundle H→H/ξ over U(1)²). Choose one and Gaussian null coordinates: g = 2dv(dr+rh_adx^a+½r²𝖥dv)+γ_{ab}dx^adx^b, with h_a, 𝖥, γ_{ab} depending smoothly on (r,x), ξ=∂_v; and a potential with
A_r=0: A = (𝓔r+…)dv+A_adx^a (F is closed and ξ-invariant, and F_{va}=0 at r=0 because R(ξ,ξ)=2|ι_ξF|²=0 on a Killing horizon; A_v:=−∫₀^rF_{vr}, A_a:=A_a|_{r=0}+∫₀^rF_{ra}; A_a|_{r=0} is the potential of 𝓑a²vol, the higher Taylor coefficients of A are globally defined on S¹×S²). Under
(v,r)→(v/ε,εr) we get g_ε=Σεⁿg^{[n]}, A_ε=ΣεⁿA^{[n]}, where (g^{[0]},A^{[0]}) is (C1) and

    g^{[n]} = rⁿ( r²X₀dv² + 2r dv X_a dx^a + X_{ab}dx^adx^b ),     A^{[n]} = rⁿ( r X_v dv + X̃_a dx^a ),                                       (C6)

with coefficients that are functions or tensors on S¹×S². The fields (g_ε,A_ε) solve the field equations for each ε. So at order n

    𝓛₀(g^{[n]},A^{[n]}) = 𝒮_n(g^{[k]},A^{[k]}; 1≤k<n),        𝒮₁=0,                                                                        (C7)

with 𝓛₀ the linearised field equations about (C1).

*Step 2 (harmonics).* The isometry group of the horizon data (C1) is U(1)×SO(3) up to discrete factors, or for a twisted identification of (z,φ) with α≠0 just the torus generated by ∂_z, ∂_φ. In the first case every U(1)² in it is conjugate to
this maximal torus. So all coefficients in (C6) depend on θ only and
are expanded in the axisymmetric scalar, vector and tensor harmonics on S² built from Y=P_ℓ(cosθ): Y; D_AY, ε_A{}^BD_BY; Y W_{AB}, D_AD_BY+½L Y W_{AB}, D_{(A}(ε_{B)}{}^CD_CY) (W_{AB}: metric of the unit S²; for ℓ=0 only the scalars,
for ℓ=1 no tracefree tensors). This gives 14 amplitudes for ℓ≥2, 12 for ℓ=1, 6 for ℓ=0. The operator 𝓛₀ becomes a matrix 𝖬(n,ℓ) that is polynomial in n, L and the background parameters; it is computed in `code/deform_lin.py`.

*Step 3 (kernel of 𝖬(n,ℓ)).* `code/deform_spectrum.py` performs an exact elimination in which only entries that cannot vanish for the parameters in question are used as pivots (products of n, n+1, n+2, n−1 for n≥2, L, L−2 for ℓ≥2,
h, h²−4, 𝓔, w). In every decoupled sector one of the remaining maximal minors is equal to a factor of the same non-vanishing kind times the characteristic polynomial listed here (option `-v`):

| background | ℓ | n | characteristic polynomials (up to non-vanishing factors) |
|---|---|---|---|
| type I | 0 | ≥2 | 3H(n²+n−1)−4 ;  (hn+2μ)(h(n+1)−2μ) |
| type I | 0 | 1 | kernel spanned by the first-order part of (C5), if 3H≠4 (true for Λ<0) and (h−μ)(h+2μ)≠0 |
| type I | ≥1 | ≥2 | (Hn(n−1)−K)·(H(n+1)(n+2)−K)·P3 ;  q(hn)·q(−h(n+1)) |
| type I | ≥1 | 1 | kernel spanned by the gauge mode, if (6H−K)·P3·q(h)·q(−2h) ≠ 0 |
| type II, λ=0 | 0 | ≥2 | 3wn(n+1)−2 ;  the second sector has only the trivial solution |
| type II, λ=0 | 0 | 1 | kernel spanned by two modes: the first-order parts of G_{α,0} (B=αv₁r, D=ln a+αv₂r, f=h₀r²+O(r³)) and of G_{0,τ} |
| type II, λ=0 | ≥1 | ≥2 | D1·D2·D3 ;  D1·D2 |
| type II, λ=0 | ≥1 | 1 | kernel spanned by the gauge mode, if D1·D2·D3≠0 |

(P3, q, D1–D3 denote left minus right sides in (C3),(C4).) 3H(n²+n−1)=4 has no solution with n≥2, H>4/3, and 3wn(n+1)=2 none with n≥1, w>1. The *gauge mode* is the effect of changing the cross-section: the vector field
f∂_v − r D^Af∂_A with f=Y_ℓ generates X_{zA}=hD_Af, X_{AB}=−2D_AD_Bf, X_{vA}=F₀D_Af, X̃_A=𝓔D_Af±𝓑ε_A{}^BD_Bf at order n=1 (upper sign if ε_{AB} is the orientation of vol in (C1), lower sign, used in the code, for the opposite one); the code checks that it solves all rows. At orders n≥2 the Gaussian null gauge and A_r=0 leave no freedom once the cross-section is fixed.
So for non-exceptional parameters: ker𝖬(n,ℓ)=0 for n≥2, and for n=1 the kernel consists of the gauge modes (ℓ≥1) and of the modes of the exact solutions (ℓ=0).

*Step 4 (first order).* By Step 3, (g^{[1]},A^{[1]}) is a mode of (C5) or G_{α,τ} plus a sum of gauge modes with a smooth function f=Σ_{ℓ≥1}f_ℓY_ℓ on S² (f is smooth because hD_Af, resp. 𝓔D_Af, is a component of the smooth first-order
data and h≠0, resp. 𝓔≠0). Replacing the cross-section {v=0} by {v=−f} or {v=f} (sign according to convention) removes the gauge part. Now (g^{[1]},A^{[1]}) is equal to the first-order data of an exact solution (ĝ,Â): (C5) with suitable c, or G_{α,τ}, written in
Gaussian null coordinates.

*Step 5 (induction).* Suppose (g^{[k]},A^{[k]})=(ĝ^{[k]},Â^{[k]}) for all k<n, n≥2. Both satisfy (C7) with the same right-hand side, so the difference at order n lies in ker𝖬(n,ℓ) for every ℓ, which is 0. So they agree at order n. This proves the statement on Taylor
coefficients. Analytic functions with equal Taylor coefficients agree. ∎

*Checks of the linear algebra* (`code/deform_checks.py`): at Λ=0, |λ|=1 all exponents n solving (C3) are the integers ℓ±1, as they must be because of the smooth BPS multi-string solutions; the ℓ=0 exponent of type I is n=1/γ with the exponent γ published in arXiv:0708.2402 for extremal
magnetic strings in AdS5; the ℓ=0 exponents of type II are those of the ODE system of part A (n(n+1) = 2 or m₂=2/(3w)); (C5) is verified directly to solve the 5D equations.

### C.5 Consequences

**Corollary C2 (type I, non-exceptional: not locally AdS5).** Let (M,g,F) be a solution as in Theorem C (I) with h/𝓑∉𝓗_λ whose exterior is connected and which is analytic up to the horizon. Then it is not asymptotically locally AdS5, in particular not asymptotically globally AdS5.
*Proof.* The scalar curvature R = 5Λ+F²/3 equals 5Λ+(2/3)𝓑² near the horizon, hence everywhere by analyticity. In an asymptotically locally AdS5 spacetime R→5Λ at infinity. ∎

*(Corollary C3 of an earlier version, on solutions with U(1)×SO(3) symmetry, is contained in the stronger Theorem E of part E, which needs neither analyticity nor the exclusion of exceptional parameters.)*

**Corollary C4 (type II: no ring in global AdS5).** Let λ=0 and let (M,g,F) be a solution as in Theorem C (II), w∉𝓦, whose exterior is connected and analytic up to the horizon. Then it is not asymptotically globally AdS5 (conformal boundary ℐ=ℝ×S³ with the conformal class of −dt²+dΩ₃², ρ²g of class C³ up to ℐ).
*Proof.* By Theorem C, near the horizon there is a Lie algebra 𝔤 of Killing fields containing 𝔰⊕𝔞 with 𝔰≅so(3) and 𝔞=span(∂_v,∂_z) abelian; the 𝔰-orbits have dimension ≤2. Local Killing fields of an analytic metric extend analytically along every path (a standard theorem of Nomizu, quoted from general knowledge; we did not consult the original paper). Extend 𝔤 to a neighbourhood of ℐ, which is simply connected. There we still have
𝔰⊕𝔞, and the 𝔰-orbits have dimension ≤2 (the vanishing of all 3×3 minors formed from three generators of 𝔰 is an analytic condition). Every Killing field ξ extends to a conformal Killing field of ℐ (it is a conformal Killing field of ρ²g, and (ξ,∇ξ,φ,∇φ), φ=ξ(ρ)/ρ, solves a linear transport system that is regular up to ℐ), and this map is injective (see the footnote), so 𝔰⊕𝔞 embeds in so(4,2). The subalgebra 𝔰 is compact, so up to
conjugation 𝔰⊂so(4)⊕so(2), hence 𝔰⊂so(4)=su(2)_L⊕su(2)_R, and 𝔰 is su(2)_L, su(2)_R, or conjugate to the diagonal so(3). In the first two cases the orbits of 𝔰 on ℐ are 3-dimensional, so nearby orbits in M have dimension ≥3: a contradiction. In the diagonal case ℝ^{4,2}=ℝ³⊕ℝ^{1,2} under 𝔰, so the centraliser of 𝔰 in so(4,2) is
so(1,2), all of whose abelian subalgebras have dimension ≤1; but it must contain the 2-dimensional 𝔞: a contradiction. ∎

*Footnote (injectivity).* Let ξ be a Killing field of g=ρ^{-2}ĝ, so 𝓛_ξĝ=2φĝ with φ=ξ(ρ)/ρ, and suppose ξ=0 on ℐ={ρ=0}. With X,Y tangent and N normal to ℐ, the conformal Killing equation at ℐ gives 0=2φĝ(X,X), so φ=0, then ∇_Nξ=0; so ξ and ∇ξ vanish on ℐ. The identity ∇_a∇_bξ_c=R_{dabc}ξ^d+φ_aĝ_{bc}+φ_bĝ_{ac}−φ_cĝ_{ab} (φ_a=∇_aφ), contracted with X^aX^b, gives
0=2X(φ)X−ĝ(X,X)∇φ, so ∇φ=0 on ℐ. A conformal Killing field is determined by (ξ,∇ξ,φ,∇φ) at a point; so ξ≡0.

**What this says about the conjecture.** Consider an extremal ring in global AdS5 with U(1)² symmetry whose near-horizon geometry is of type I (any λ) or of type II with λ=0. If it is analytic at the horizon, then 𝓑²/|Λ| lies in a countable set.
In particular, in a one-parameter family of such rings along which 𝓑²/|Λ| varies continuously, the analytic members have 𝓑²/|Λ| in this countable set. This applies to the extremal AdS5 ring candidates of arXiv:2611.26287 if their near-horizon geometry stays
exactly locally AdS3×S²; that paper finds this form at leading order and states that the leading approximation does not establish whether it persists. (Part J treats this question: Theorem J, Corollary J5.) The result does **not** cover near-horizon geometries that are not homogeneous (such as those of part B), exceptional parameters, or (as far as part C alone is concerned) type II with λ≠0 and horizons that are not analytic. The last two restrictions are removed in part F, which also treats rings in
global AdS5 more directly.

**Remark (the exceptional values (P1) are not an artefact of the method).** Let H∈(4/3,4) satisfy (P1) for some n≥2, ℓ≥1 (units 𝓑=1), and let ξ^♭=dr+hr dz. For every λ and every c∈ℝ

    g = 2dvdr + 2hr dvdz + dz² + a²dΩ² + c r^{n−2}P_ℓ(cosθ) ξ^♭⊗ξ^♭,       F=𝓑a²vol                                          (C8)

is an exact solution of the field equations (`code/deform_waves.py`; for g₀+Ψ(r,θ)ξ^♭⊗ξ^♭ they reduce to one linear equation for Ψ, so solutions of this kind with the same H can be added). It is analytic at r=0, r=0 is a degenerate horizon of ξ=∂_v, and the near-horizon geometry is BTZ×S². For c≠0 it is not locally isometric to any of the solutions (C5):
there ∇F=0, here ∇_rF_{rφ}=½𝓑 sinθ ∂_θΨ≠0 with Ψ=c r^{n−2}P_ℓ(cosθ). So at these values, which are dense, the conclusion of Theorem C (I) is false, and for odd ℓ there is a smooth solution with an odd mode of order n in the sense of part F.
The solutions (C8) are not rings, because ξ and ∂_z are linearly independent for r>0. This does not remove the values (P1) from the exceptional set: for n≥3 the same H satisfies (P2) at the order n−2, and for solutions that begin with such a mode no explicit form is known to us.
