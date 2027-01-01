## B. Near-horizon geometries S¹×S² with Λ<0 and zero dipole charge exist (|λ|≤1)

Notation as in part D. By Theorem D we must take k=v≠0. We use the frame ∂₁=v=k (k¹=1, k²=0), γ = p(dφ¹+ωdφ²)²+F(dφ²)², pF=Q/Γ.

**Theorem B.** Let |λ|<1. For every Λ<0 there is a one-parameter family of smooth U(1)²-invariant near-horizon geometries (D1) with sections S¹×S², zero dipole charge q=0 and non-zero
Maxwell field, solving the Einstein–Maxwell–Chern–Simons–Λ equations.

Description of the family. Normalise C²=1, k¹=1, x±=±1 and put g:=1/(2√F(0)), ε:=Φ(0)/√g. For fixed g the family is a real-analytic curve in ε∈(0,ε₀(λ)), and Λ is a function of ε. As ε→0 it tends to
the extreme Kerr string throat Γ=g(1+x²), Q=1−x², F=1/(4g²), Φ=0, Λ=0, with

    Φ = √g [ ε (1−x²)/(1+x²) + O(ε³) ],       |Λ| g = ε⁴(1−λ²)/9 + O(ε⁶).                                                    (B0)

By scaling, every Λ<0 is reached; at fixed Λ the parameter is ε, and g = ε⁴(1−λ²)/(9|Λ|)·(1+O(ε²)).

*Consequence* (together with Theorem B2 below for |λ|=1). For |λ|≤1 no argument that uses only the near-horizon equations, the topology S¹×S², Λ<0 and zero dipole charge can exclude such horizons. If non-zero dipole charge is allowed, the same is true for
all λ because of BTZ×S² (arXiv:1308.6461). So a near-horizon no-go lemma of the kind that proves the vacuum theorem of arXiv:1808.02727 does not exist here. (A near-horizon geometry is not yet a
black hole with AdS5 asymptotics; Theorems B and B2 do not claim that these throats extend to one. For λ=0, and for all other |λ|<1 outside a countable set, Theorem H shows that for all but countably many values of the parameter they do not extend to a smooth ring in global AdS5; for |λ|=1 Theorem M shows the same for a curve that contains the four horizons of Theorem B2, and for these four that a smooth ring would need an odd mode of an order n≥60.)

### B.1 The equations

q=0 means Φ(x₊)=Φ(x₋)=:Φ*. The first integrals are Γp(a₂'−ωa₁') = c+μΦ² and Γp²ω' = −(β+4cΦ+(4μ/3)Φ³); both must vanish at the poles (p=0 there), so c=−μΦ*², β=(8μ/3)Φ*³ and, with δ:=Φ−Φ*,

    Γp(a₂'−ωa₁') = c̃ := μ(Φ²−Φ*²),        Γp²ω' = −β̃,   β̃ := (4μ/3)δ²(Φ+2Φ*).

The field equations become (C²=1, l=−Λ, p=Q/(ΓF))

    Q'' = −2 + 6lΓ,                                                                                                           (B1)
    (QF'/F)' = 2lΓ − 𝒩,   𝒩 := (4/3)Φ²/Γ − (4/3)ΓFΦ'² + (8/3)c̃²F/Q + β̃²ΓF²/Q²,                                              (B2)
    (QΓ'/Γ)' = ℛ := −2 + 2lΓ + Q/(Γ²F) + (8/3)Φ²/Γ + (4/3)ΓFΦ'² + (4/3)c̃²F/Q,                                                 (B3)
    (ΓFΦ')' = −Φ/Γ − 2μΦc̃F/Q − c̃β̃ΓF²/Q²,                                                                                   (B4)

and one first-order constraint 𝒞=0. **The constraint is automatic:** (Q𝒞)'=0 modulo (B1)–(B4) (computer algebra, `code/thmB_perturbation.py` (1)); for functions smooth up to the
poles 𝒞 is bounded there while Q→0, so Q𝒞≡0. (The two terms of 𝒞 that are singular one by one combine to (p'/p)Q'−Q(p'/p)² = (p'/p)Q(Γ'/Γ+F'/F), which is bounded because Qp'/p is.)

*From a solution to a near-horizon geometry.* Let Γ,F>0 and Φ be even functions, smooth on [−1,1], and Q=(1−x²)θ with θ>0 smooth and even, solving (B1)–(B4). Then δ/Q is smooth, so
ω'=−β̃ΓF²/Q² and a₂'−ωa₁'=c̃F/Q are smooth and determine ω, a₂. Near x=±1 let s be the distance to the pole; x is a smooth function of s² and p = s²·(smooth positive function), so
p(dφ¹+ωdφ²)² + F(dφ²)² + Γdx²/Q is smooth at the pole when φ¹ has period 2π·2Γ√F/|Q'| evaluated at the pole; this value is the same at x=±1 because all functions are even. Identify also φ²
with an arbitrary period. The result is a smooth metric on S¹×S². The potential δdφ¹+a₂dφ² (gauge a₁→a₁−a₁(±1)) is a smooth one-form on S¹×S² since δ=0 at both poles: the S² carries no flux.

*Scaling.* If ds², A solve the equations with Λ, then σ²ds², σA solve them with Λ/σ²; after re-normalising C²=1, k¹=1, x±=±1 this acts as g→σ²g on the family. So it suffices to
find solutions with g=1 and l>0 small; every Λ<0 is then reached.

### B.2 Implicit function theorem

Set g=1 and write Γ=(1+x²)e^{η}, F=¼e^{ζ}, Φ=εφ, with the normalisations ζ(0)=0, φ(0)=1 (this is F(0)=¼, Φ(0)=ε). Let C¹_ev be the space of even C¹ functions on [−1,1]. Unknowns:
X=(l,ζ,η,φ) in the affine space ℝ×{ζ∈C¹_ev: ζ(0)=0}×C¹_ev×{φ∈C¹_ev: φ(0)=1}.

*Elementary bounded operators.*
(O1) For u∈C¹_ev: χ[u](x) := (u(x)−u(1))/(1−x²) is in C⁰_ev, |χ[u]| ≤ sup|u'|.
(O2) For f∈C⁰_ev with ∫₀¹f=0: V[f](x) := (1−x²)^{-1}∫₀^x f is continuous on [−1,1], odd, |V[f]| ≤ sup|f| (use ∫₀^xf=−∫_x^1f).
(O3) (B1) with Q even, Q(±1)=0 is solved by Q=(1−x²)θ, θ = 1−6l(1−x²)^{-1}∫_x^1∫₀^yΓ dz dy, which is in C⁰_ev, depends analytically on (l,Γ), and is >0 for small l.

By (O1), c̃/Q = μ(Φ+Φ*)χ[Φ]/θ and β̃/Q = (4μ/3)δ(Φ+2Φ*)χ[Φ]/θ (Φ*=Φ(1)) are analytic maps into C⁰. For a function f let 𝒫f := f−∫₀¹f. Equations (B2)–(B4) with the regularity
at the poles are equivalent to 𝓕(X,ε)=0 with

    𝓕₁ = ∫₀¹(2lΓ−𝒩)dx,                         𝓕₂ = ζ − ∫₀^x θ^{-1}V[𝒫(2lΓ−𝒩)],
    𝓕₃ = ( ∫₀¹ℛ dx ,  η−η(0)−∫₀^x{θ^{-1}V[𝒫ℛ] − 2y/(1+y²)}dy ),
    𝓕₄ = φ − 1 + ∫₀^x (ΓF)^{-1}∫₀^y{ φ/Γ + ε^{-1}[2μΦc̃F/Q + c̃β̃ΓF²/Q²] }dz dy .

(Since Φ=εφ, ε^{-1}[…] is a polynomial in ε, divisible by ε², whose coefficients are analytic in X.) 𝓕 is a real-analytic map near (X₀,0), X₀ := (0,0,0,φ₁), φ₁ := (1−x²)/(1+x²), into ℝ×{ζ∈C¹_ev:ζ(0)=0}×(ℝ×{η∈C¹_ev:η(0)=0})×{φ∈C¹_ev:
φ(0)=0}, and 𝓕(X₀,0)=0: at ε=0 and l=0, Γ=1+x², F=¼, Q=1−x² solve (B1)–(B3), and φ₁ solves (¼(1+x²)φ')'=−φ/(1+x²), φ(0)=1.

*The derivative D_X𝓕(X₀,0) is an isomorphism.* At ε=0 all terms of 𝒩 and all Φ-terms of ℛ are absent, together with their X-derivatives. So the derivative is block-triangular in the order (l,ζ,η,φ):
 - 𝓕₁: l̇ ↦ 2l̇∫₀¹(1+x²)dx = (8/3)l̇: invertible.
 - 𝓕₂: given l̇, ζ̇ ↦ ζ̇ + (term in l̇): invertible.
 - 𝓕₃: given l̇, ζ̇, η̇ ↦ (∫₀¹Wη̇, η̇−η̇(0)−∫₀^xV[𝒫(Wη̇)]) + (terms in l̇,ζ̇), W := −2Q/(Γ²F)|₀ = −8(1−x²)/(1+x²)². This is a compact perturbation of the isomorphism η̇↦(η̇(0),η̇−η̇(0)), so it is an isomorphism iff it is injective. A function
   η̇ in the kernel is an even C¹ solution of ((1−x²)η̇')' + 8(1−x²)/(1+x²)² η̇ = 0 on [−1,1]. The even solutions of this ODE are the multiples of −½+2x·artanh(x)/(1+x²), which is unbounded at x=±1 (the odd ones are multiples of 2x/(1+x²)).
   So the kernel is 0. (Origin of these functions: with x=tanh s and y=ln(Γ/Q) the vacuum equation is the Liouville equation y_ss=F^{-1}e^{−2y}.)
 - 𝓕₄: given l̇,ζ̇,η̇, φ̇ ↦ φ̇ + ∫₀^x(ΓF)^{-1}∫₀^yφ̇/Γ + …: identity plus a Volterra operator, invertible.

By the analytic implicit function theorem there is a unique analytic curve X(ε) near X₀ with 𝓕(X(ε),ε)=0, |ε|<ε₀(λ).

*Smoothness.* Let η,ζ,φ∈C^m, m≥1. Then Γ∈C^m, so Q∈C^{m+2} by (B1) and θ∈C^{m+1}. Further χ[φ]∈C^{m−1}, so (B4) gives φ'∈C^m, φ∈C^{m+1}; then χ[φ], φ'∈C^m, 𝒩,ℛ∈C^m, and V maps C^m to C^m; so ζ',η'∈C^m. Hence all functions are C^∞ on [−1,1].

### B.3 The sign of Λ

The identity obtained by integrating (B2) and using (B4)·δ (`code/thmD_identities.py`, case 3) is

    2l∫Γdx = Φ* ∫ { (4/3)Φ/Γ + (16/9)μ²δ⁴(Φ+2Φ*)/(Γp²) + (8/3)μ²δ²(Φ+Φ*)/(Γp) } dx .                                          (B5)

𝓕 depends on ε only through ε², so Φ=ε(φ₁+ε²φ₃+O(ε⁴)), η=ε²γ₂+…, ζ=ε²f₂+…; as φ₁(1)=0, Φ*=ε³φ₃(1)+O(ε⁵). In (B5) the bracket is (4/3)εφ₁/(1+x²)+O(ε³), ∫_{−1}^1φ₁/(1+x²)dx=1 and ∫_{−1}^1(1+x²)dx=8/3, so
l = ¼φ₃(1)ε⁴+O(ε⁶). The second-order equations are solved by

    f₂ = (2/3)/(1+x²) − 2/3,        γ₂ = (1−3x²)/(6(1+x²)) + 1/3 ,

and the third-order part of (B4), multiplied by φ₁ and integrated over [−1,1] (Green's identity, (1+x²)φ₁'/4 = −½ at x=1), gives

    φ₃(1) = ∫{ ¼(1+x²)(γ₂+f₂)φ₁'² + γ₂φ₁²/(1+x²) }dx − ½μ²∫φ₁⁴/(1−x²)dx = 4/9 − μ²/3 = (4/9)(1−λ²).

So l = |Λ| = ε⁴(1−λ²)/9 + O(ε⁶) > 0 for |λ|<1 and small ε≠0. (Both integrals and f₂, γ₂ are checked exactly in `code/thmB_perturbation.py`.) Since l>0 the left side of (B5) is non-zero, so Φ*≠0 and the Maxwell field is not zero. ∎

### B.4 |λ|=1 (minimal gauged supergravity): computer-assisted proof

At |λ|=1 the leading coefficient in (B0) vanishes. In fact Λ=0 on the whole branch of Theorem B, as the following second identity shows. Let 𝑎:=QF'/F, 𝑏:=QΓ'/Γ, 𝑚:=ΓFΦ' and K:=QΦ'+Φ(𝑏+𝑎−Q')+Φ*(𝑎+Q')−(4/3)(Φ−Φ*)(Φ+2Φ*)𝑚. Then (B1)–(B4) imply

    K' = −2lΓΦ + 8lΦ*Γ − 2Φ* − 2(μ²−4/3)Φ(Φ²−Φ*²)/Γ,        K(±1)=0

(`code/thmB_lambda1_proof.py eqs`). For μ²=4/3 the integral over [−1,1], combined with the integral of (B1), is

    2Λ∫Γ(Φ−Φ*)dx = Φ*(|Q'(−1)|+|Q'(1)|) .                                                                                     (B6)

Let I₅ be the integral on the right side of (B5), J:=∫Γ(Φ−Φ*)dx and c₆:=|Q'(−1)|+|Q'(1)|>0. (B5) reads 2l∫Γdx=Φ*I₅ and (B6) reads −2lJ=Φ*c₆; so Φ*(c₆∫Γdx+I₅J)=0. On the branch of Theorem B with g=1 one has I₅=(4/3)ε+O(ε³) and J=(4/3)ε+O(ε³), so the bracket is positive for small ε≠0.
Hence Φ*=0 and, by (B5), Λ=0 for small ε, and by analyticity on the whole branch. If Λ<0, then Φ*≠0 by (B5), and (B6) says that Φ−Φ* and Φ* have opposite signs on average. Solutions of this kind exist:

**Theorem B2.** Let |λ|=1. For every Λ<0 there are real-analytic U(1)²-invariant near-horizon geometries (D1) with sections S¹×S², zero dipole charge q=0 and non-zero Maxwell field, solving the Einstein–Maxwell–Chern–Simons–Λ equations. More precisely, normalise C²=1, k¹=1, x±=±1 and Λ=−1. For g=0.28, 0.30, 0.32, 0.35 the equations (B1)–(B4) have an even real-analytic
solution on [−1,1] with Γ,F,θ>0 (Q=(1−x²)θ) and Γ(0)=g. All digits of the following table are correct up to one unit in the last place:

| Γ(0) | Φ*=Φ(±1) | Φ(0) | F(0) | Q(0) | Γ(1) | −Q'(1) |
|---|---|---|---|---|---|---|
| 0.28 | −0.333999477208912 | −0.016576575762541 | 2.07498131942056 | 0.171365513841689 | 0.368450383093249 | 0.292385143670009 |
| 0.30 | −0.313309356460172 | 0.055195008615179 | 2.09074717603797 | 0.167527444534457 | 0.309310461326961 | 0.369123673744217 |
| 0.32 | −0.293633281763076 | 0.100989384472981 | 2.22009032123632 | 0.161927319092179 | 0.258198898831971 | 0.434799966813171 |
| 0.35 | −0.262835184212511 | 0.141846655933049 | 2.64271031102129 | 0.153121749787549 | 0.188990453383636 | 0.525070184067986 |

Each of these solutions lies on a real-analytic one-parameter family of such solutions, parametrised by Γ(0) near g, and persists for λ in a neighbourhood of ±1. (By Theorem M (a) all four lie on one such family.)

(The equations contain λ only through μ²=4λ²/3. Other values of Λ are obtained by the scaling in B.1.)

*Proof* (`code/thmB_lambda1_proof.py`; all bounds are computed in ball arithmetic with the library Arb, F. Johansson, arXiv:1611.02831, through python-flint). By symmetry it is enough to solve on [0,1].

*1. Pieces and unknowns.* Write 𝒰=(Q, Q', Γ, 𝑏:=QΓ'/Γ, F, 𝑎:=QF'/F, Φ, 𝑚:=ΓFΦ'). For Q,Γ,F>0 the equations (B1)–(B4) are a regular analytic first-order system for 𝒰, with the constant Φ* as a parameter. [0,1] is divided into a centre piece with local variable y=x, k middle pieces with y=x−X_j (k=1,2,3) and a pole piece with y=1−x. The unknown vector p∈ℝ^{8k+8} contains Φ*; Q(0),F(0),Φ(0)
(at x=0 we prescribe Γ(0)=g, Q'=𝑎=𝑏=𝑚=0); the values 𝒰(X_j); and −Q'(1),F(1),Γ(1),−Φ'(1) (at x=1 we prescribe Q=0, Φ=Φ*).

*2. Integral form.* On each piece the initial value problem is u=T(u) for u=(Γ,F,Φ_y), where T(u) is computed in this order: Q from Q_yy=−2+6lΓ; χ:=(Φ−Φ*)/Q; σ:=χ(Φ+Φ*)F and τ:=χ(Φ−Φ*)(Φ+2Φ*)F (so c̃F/Q=μσ, β̃F/Q=(4μ/3)τ); the right-hand sides of (B2)–(B4), which are polynomials in Q,Γ,F,Φ,1/Γ,1/F,𝑚,σ,τ
(`… eqs` checks symbolically that the function used by the program is the right-hand side of (B2)–(B4)); 𝑎,𝑏,𝑚 by integration; the new Γ and F from Γ_y=Γ𝑏/Q, F_y=F𝑎/Q; and the new Φ_y=𝑚/(ΓF) with the new Γ, F. On the pole piece Q=yθ, Φ−Φ*=yδ₁, 𝑎=yâ, 𝑏=yb̂, where θ, δ₁, â, b̂ are averages (1/y)∫₀^y of Q_y, Φ_y and of the right-hand sides; so only 1/θ occurs, and T has no singularity.
For n≥1 the coefficient of yⁿ of T(u) depends only on the coefficients of order <n of u. So there is exactly one formal power series solution u=Σu_nyⁿ, and its coefficients are obtained by iterating T.

*3. Tails.* Let ‖Σa_nyⁿ‖_ρ:=Σ|a_n|ρⁿ. With this norm the power series with ‖·‖_ρ<∞ form a Banach algebra; they converge for |y|≤ρ. Let u_{≤N} be the truncation of the formal solution and 𝔹_r the set of all u_{≤N}+w, w containing only orders >N, ‖w_i‖_ρ≤r_i (i=1,2,3). The computation of T is carried out for the whole set 𝔹_r: sums, products, integrals and averages are bounded in the obvious way,
and for a reciprocal 1/(a+w), with b the truncation of 1/a at order N, ε:=‖1−(a+w)b‖_ρ<1 gives 1/(a+w)=b+(tail of norm ≤‖b‖_ρε/(1−ε)). The result is a set of the same form, with tail bounds e_i(r). If e_i(r)≤r_i, then T(𝔹_r)⊂𝔹_r. The iterates T^j(u_{≤N}) lie in 𝔹_r and their coefficients of order n do not change any more for j≥n; so the formal solution lies in 𝔹_r.
Hence it converges for |y|≤ρ, together with the series of 1/Γ, 1/F and 1/Q, resp. 1/θ; in particular Γ,F,Q, resp. θ, have no zeros there. The end points of the pieces satisfy |y|<ρ, and the values of 𝒰 there are enclosed by the polynomial plus e(|y|/ρ)^{N+1}, where e is the tail bound of the function in question.

*4. Matching.* Let G(p)∈ℝ^{8k+8} be the differences of the values of 𝒰 at the k+1 points where two pieces meet. A zero of G gives a solution on [0,1]: the pieces fit together because of the uniqueness for the regular first-order system; at x=0 the data are those of an even solution; Q=(1−x)θ near x=1. The constraint is automatic (B.1), and q=0 because Φ(1)=Φ(−1).

*5. Newton–Kantorovich.* Let p⁰ be an approximate zero (found by Newton iteration with 420-bit numbers). Steps 2–3 also work for complex parameters; carried out with the complex balls |p_i−p⁰_i|≤R=10⁻¹² they show that G is holomorphic on this polydisc and give a bound M≥|G_i(p)−G_i(p⁰)| on it. (This run uses smaller orders N; the bounds are valid for every N.) By Cauchy's estimates the difference quotients (G(p⁰+he_j)−G(p⁰−he_j))/2h, h=10⁻²⁰, differ from ∂_jG(p⁰) by at most
(M/R)(h/R)²/(1−(h/R)²), and |∂_jG_i(p)−∂_jG_i(p⁰)|≤(n+1)Mr/(R−r)² for |p−p⁰|_∞≤r, n=8k+8. Let A be an approximate inverse of the matrix of difference quotients, and κ the resulting bound for sup{‖1−A·DG(p)‖_∞: |p−p⁰|_∞≤r}, 𝒴≥|A·G(p⁰)|_∞. If κ<1 and 𝒴+κr≤r, then p↦p−A·G(p) is a contraction of the ball |p−p⁰|_∞≤r into itself, so G has exactly one zero p* there,
and DG(p*) is invertible. The program obtains, with r=10⁻⁴⁰:

| Γ(0) | equations | orders N | 𝒴 | κ | ‖A‖ | M |
|---|---|---|---|---|---|---|
| 0.28 | 24 | 194,113,86,157 | 8.1·10⁻⁴⁸ | 9.1·10⁻¹¹ | 85 | 4.4·10⁻¹⁰ |
| 0.30 | 16 | 194,113,167 | 4.9·10⁻⁴³ | 8.7·10⁻¹¹ | 66 | 8.3·10⁻¹⁰ |
| 0.32 | 24 | 198,113,86,156 | 6.3·10⁻⁵⁰ | 1.3·10⁻¹⁰ | 130 | 4.2·10⁻¹⁰ |
| 0.35 | 32 | 194,113,86,90,157 | 3.2·10⁻⁴⁸ | 2.7·10⁻¹⁰ | 310 | 2.7·10⁻¹⁰ |

*6. Conclusion.* Γ,F,Q, resp. θ, have no zeros (step 3) and are positive at the points y=0 (checked), so they are positive. Φ*≠0, so the Maxwell field is not zero. By B.1 the solution gives a smooth near-horizon geometry with sections S¹×S² and q=0. Steps 2–3 work with g and μ² as complex parameters too: the coefficients are rational functions of (p,g,μ²), and the program verifies the self-map property also for complex balls of radius 10⁻¹² in all of p, g, μ². So G is holomorphic in (p,g,μ²), and since DG(p*) is invertible, the implicit function theorem
gives the families in Γ(0) and λ. ∎

*Independent check.* `code/thmB_lambda1_numerics.py` (collocation in t=x², started from random initial guesses, no use of the code above) finds the same solutions: all 12 digits printed there agree with the table for Γ(0)=0.30 and 0.35; the constraint, which is not imposed, holds to 10⁻¹², and both sides of the identity above agree to 10 digits. It also finds the members Γ(0)=0.25 and 0.40, for which the
subdivision used above is too coarse (smaller radii of convergence). The full 5D equations were tested in double precision on solutions of this family (`thmF_modes.py n1 zd …`: residuals 4·10⁻⁸, 4·10⁻⁶, 5·10⁻⁵ for Γ(0)=0.30, 0.33, 0.35). A referee certified the four members a second time with a rigorous program of a different kind (single shooting with
Picard enclosures; `../reviews/review_B2_1.md`), and with it also Γ(0)=0.25 and 0.40.
