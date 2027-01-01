## D. Zero dipole charge: a ring horizon must have k ≠ 0 parallel to the Killing field that vanishes at the poles (all λ)

### D.1 Near-horizon data with U(1)² symmetry

Theory: L = R − 3Λ − F² − (8λ/3√3)A∧F∧F, i.e. R_{μν} = Λg_{μν}+2(F_{μρ}F_ν{}^ρ−g_{μν}F²/6), ∇_μF^{μν} = (λ/(2√3)) ε^{νabcd}F_{ab}F_{cd}; l := −Λ, μ := 2λ/√3.
(λ=0: Einstein–Maxwell; |λ|=1: minimal gauged supergravity.) The orientation is fixed by ε^{vrxφ¹φ²}<0 in the coordinates of (D1); a change of orientation is equivalent to λ→−λ.

As recalled in arXiv:1808.02727 (for the vacuum) and arXiv:2606.26263 (with Maxwell field), for a degenerate horizon with compact non-toroidal section S and U(1)² symmetry the
near-horizon geometry has the form

    ds² = Γ(−C²r²dv² + 2dv dr) + Γ dx²/Q + γ_{ij}(dφ^i + k^i r dv)(dφ^j + k^j r dv),     det γ = Q/Γ,
    A = e r dv + a_i (dφ^i + k^i r dv),      Φ := e + k^i a_i ,                                                         (D1)

with constants C², k^i, e and functions Γ>0, Q, γ_{ij}, a_i of x∈[x₋,x₊]; Q>0 inside, Q(x±)=0, **Q'(x₋)>0>Q'(x₊)**; for every smooth U(1)²-invariant function f on S, Qf'→0 at x±.
We use this form as the definition of the class considered. It is not restrictive: starting from Γ(−C₂(x)r²dv²+2dvdr)+Γdx²/Q+γ_{ij}(dφ^i+k^i(x)r dv)(dφ^j+k^j(x)r dv) and
A = A_v(x)r dv+a_idφ^i, the xi-components of the Einstein equation give k^i'=0, the x-component of the Maxwell equation gives A_v=e+k^ia_i, and the vx-component of the Einstein equation gives C₂'=0.
S = S¹×S² ("ring") means: **the same** Killing field v (up to scale) vanishes at x₋ and at x₊. The S²-flux ("dipole
charge") is proportional to

    q := a(v)|_{x₊} − a(v)|_{x₋},      a(v) := v^i a_i .                                                               (D2)

The field equations for (D1) are equivalent to six second-order ODEs and one first-order constraint. This was verified by computer algebra from the full 5D equations. ODEs+constraint ⇒ field equations:
`code/nh_reduction_check.py` (frame with k=∂₁) and `code/nh_vframe_check.py suff` (arbitrary frame and arbitrary k). Field equations ⇒ ODEs, which is the direction needed for Theorem D:
`code/nh_vframe_check.py nec`; the six components E_vr, E₁₁, E₁₂, E₂₂ (Einstein) and M₁, M₂ (Maxwell) are affine in the second derivatives of (Q,Γ,p,ω,a₁,a₂) with determinant −Q⁵/(16Γ⁶)≠0, and they
vanish on the reduced system. The ODEs were also tested on known solutions (`code/m1_known_solutions.py`).

**Theorem D.** Let λ∈ℝ, Λ<0, and consider a near-horizon geometry (D1) with sections S¹×S².

 1. If k≠0 is not parallel to v, normalise v = ∂₂−ω₀∂₁ in the frame of D.2 (∂₁=k, det γ=Q/Γ). Then 2|Λ|∫Γdx < (8/3) c q with c the constant defined in (D3). In particular q≠0.
 2. If k=0, then λ=0 and q≠0.

Hence a near-horizon geometry with sections S¹×S² and **zero dipole charge, q=0, must have k≠0 parallel to v.**

In words: with zero dipole charge the near-horizon rotation vector k points along the S². Part B shows that this remaining case does occur for |λ|≤1 (Theorems B and B2). For λ=0 statement 2 is sharp: the throat
AdS2×S²×S¹ of Theorem A has k=0, q≠0.

*Relation to Physics Commons #16581* *(added for the submission to Physics Commons)*. Part 1 of Theorem D and the remark (converse for λ≠0) below coincide with Results 1 and 2 of the accepted Physics Commons submission #16581 (another contributor, posted on 2026-12-31): a near-horizon rotation vector transverse to the collapsing axis forces a signed magnetic dipole product larger than (3/4)|Λ|∫Γdx (the inequality of part 1, which reads (3/4)|Λ|∫Γdx < c q), and for a non-zero Chern–Simons coupling the converse holds. They are not claimed here as new. They were derived here independently; the referee report on part D, `../reviews/review_BD_1.md`, is of 2026-12-30, and the two works do not refer to each other. Part 2 (k=0 ⇒ λ=0 and q≠0) also excludes zero dipole charge with k=0, which the statement of #16581 allows.

*Remark (converse for λ≠0).* If λ≠0 and k is parallel to v, then q=0; so for λ≠0 the dipole charge vanishes if and only if k∥v. Proof: k≠0 by part 2 of Theorem D; in the frame ∂₁=k=v one has a(v)=a₁=Φ−e, so q=Φ(x₊)−Φ(x₋), and the first integrals of the Maxwell and Einstein equations are Γp(a₂'−ωa₁')=c+μΦ², Γp²ω'=−(β+4cΦ+(4μ/3)Φ³), p=|v|². Both
right-hand sides vanish at both poles, because p=0 there and a₁, a₂, ω=γ₁₂/γ₁₁ are smooth functions of x up to the poles (as in D.3). The first condition gives c=−μΦ(x₊)²=−μΦ(x₋)². If Φ(x₊)=−Φ(x₋)=:Φ*, the second one gives β=±(8/3)μΦ*³ with both signs, so Φ*=0. Hence Φ(x₊)=Φ(x₋) in all cases. ∎ (For λ=0 the two conditions reduce to c=β=0 and do not restrict Φ(x±).)

*Remark (purely electric data, static data).* There is no ring horizon (D1) with Λ<0 whose Maxwell field is purely electric, i.e. a₁'=a₂'=0, for any λ. Indeed, then F=Φdr∧dv with a constant Φ, F∧F=0, and the φ^i-components of the Maxwell equation are k^iΦ=0 (`code/thmL_equations.py`, line B0). If k≠0, then F=0, and there is no vacuum horizon of this kind (arXiv:1808.02727). If k=0, then q=0, which contradicts part 2 of Theorem D. *Static* data (k=0) occur for λ=0 only, and then with a dipole charge q≠0 (part 2 of Theorem D), as in the throat of Theorem A.

### D.2 k not parallel to v (k≠0)

Choose the frame ∂₁ = k (so k¹=1, k²=0). Write γ = P(dφ¹+ωdφ²)² + (Q/(ΓP))(dφ²)², P=|k|². P vanishes only where k=0; as k∦v, P>0 on [x₋,x₊]. The Maxwell equations and the
(x-independent) first integrals give, with primes d/dx, a₁'=Φ' and constants c, β,

    ΓP(a₂'−ωa₁') = c̃ := c+μΦ²,      ΓP²ω' = −β̃,  β̃ := β+4cΦ+(4μ/3)Φ³,                                              (D3)
    (QΦ'/P)' = −c̃β̃/(ΓP²) − Φ/Γ − 2μΦc̃/(ΓP),                                                                       (D4)
    (QP'/P)' = β̃²/(ΓP²) + 2lΓ − P/Γ − 4QΦ'²/P − (4/3)Φ²/Γ + (4/3)[QΦ'²/P + c̃²/(ΓP)],                                 (D5)
    (QΓ'/Γ)' = −2C² + 2lΓ + P/Γ + (8/3)Φ²/Γ + (4/3)[QΦ'²/P + c̃²/(ΓP)],        Q'' = −2C² + 6lΓ.                       (D6)

*Ring conditions.* The vector vanishing at x± is ∂₂−ω(x±)∂₁; so ω(x₊)=ω(x₋)=:ω₀, i.e. ∫β̃/(ΓP²)dx = 0. With v=∂₂−ω₀∂₁ and ∫ω'dx=0,
q = ∫(a₂'−ω₀a₁')dx = ∫(a₂'−ωa₁')dx − ∫ω'a₁dx = ∫c̃/(ΓP)dx + ∫Φβ̃/(ΓP²)dx (integration by parts; a₁ differs from Φ by a constant).

*Integration.* All boundary terms QP'/P, QΓ'/Γ, ΦQΦ'/P vanish at x± because P,Γ>0. Put ℓ=x₊−x₋ and
I=∫Γ, A=∫P/Γ, B=∫β̃²/(ΓP²), E=∫Φ²/Γ, M=∫QΦ'²/P, N=∫c̃²/(ΓP). Then

    (D5):   0 = B + 2lI − A − (8/3)M − (4/3)E + (4/3)N,
    (D6):   0 = −2C²ℓ + 2lI + A + (8/3)E + (4/3)M + (4/3)N,         0 > Q'(x₊)−Q'(x₋) = −2C²ℓ + 6lI,
    (D4)·Φ: E − M = −∫Φc̃β̃/(ΓP²) − 2μ∫Φ²c̃/(ΓP).

Eliminating C² and A: 2lI < B + (4/3)(E−M) + (8/3)N. Insert E−M, write B=∫β̃(β+4cΦ+(4μ/3)Φ³)/(ΓP²) and use ∫β̃/(ΓP²)=0:

    B + (4/3)(E−M) + (8/3)N = (8/3)c [ ∫Φβ̃/(ΓP²) + ∫c̃/(ΓP) ] = (8/3) c q .

So **2lI < (8/3)c q**. As I>0 and l>0, q≠0. ∎   (Example: for BTZ×S² k is along S¹, and indeed cq>0.)

### D.3 k = 0

Now Φ=e is constant. Choose the frame ∂₁=v, γ = p(dφ¹+ωdφ²)²+f(dφ²)², pf=Q/Γ; p vanishes at x±, f>0 on [x₋,x₊], and ω=γ₁₂/γ₁₁, a₁, a₂ are smooth. Put Z:=Γp(a₂'−ωa₁'),
T:=Γp²ω', W:=Qa₁'/p. The equations are

    Z' = 2μe a₁',   T' = −4a₁'Z,   W' = ω'Z − 2μe(a₂'−ωa₁'),                                                              (D7)
    (Qf'/f)' = 2lΓ − T²/(Γp²) − (4/3)e²/Γ − (8/3)Z²/(Γp) + (4/3)Qa₁'²/p,                                                    (D8)
    (QΓ'/Γ)' = −2C² + 2lΓ + (8/3)e²/Γ + (4/3)[Qa₁'²/p + Z²/(Γp)],      Q'' = −2C²+6lΓ.                                       (D9)

*The case λ≠0.* Z vanishes at x±, so (D7) gives 0=[Z]=2μe q. If q≠0, then e=0, and (D7) gives Z≡0, T≡0; the integral of (D8) then reads 0 = 2lI + (4/3)∫Qa₁'²/p > 0, a contradiction.
So for λ≠0 it remains to exclude q=0, and for λ=0 we must show q≠0. Both follow from:

*The case q=0 is impossible (all λ).* Suppose q=0, i.e. a₁(x₊)=a₁(x₋)=:a*, and let δ:=a₁−a*. Z and T vanish at x±, so

    Z = 2μeδ,     T = −4μeδ²,     W' = −δ[ 8μ²e²δ²/(Γp²) + 4μ²e²/(Γp) ].                                                     (D10)

Multiply the last equation by δ and integrate by parts (δW→0 at the poles, since Q/p=Γf is bounded): with X₄=μ²e²∫δ⁴/(Γp²), X₂=μ²e²∫δ²/(Γp), E₀=e²∫1/Γ,

    ∫Qa₁'²/p = 8X₄+4X₂,     ∫Z²/(Γp) = 4X₂,     ∫T²/(Γp²) = 16X₄.

The integral of (D8) gives 2lI = (4/3)E₀ + (16/3)(X₂+X₄). The integral of (D9) gives 2C²ℓ = 2lI + (8/3)E₀ + (32/3)(X₂+X₄) = 6lI. Hence Q'(x₊)−Q'(x₋) = −2C²ℓ+6lI = 0,
which contradicts Q'(x₋)>0>Q'(x₊). ∎

(For μe=0 (D10) still holds: then Z=T=0, W is constant, and q=∫a₁'dx=W∫dx/(Γf)=0 forces a₁'=0.)

The algebraic identities of D.2 and D.3, including (D4) and the formula for q, are verified with computer algebra in `code/thmD_identities.py`. The vacuum case Φ=c=0 reproduces the case "P>0" of arXiv:1808.02727.
