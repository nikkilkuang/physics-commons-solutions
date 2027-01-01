## M. |λ|=1 (minimal gauged supergravity): all but countably many members of a curve of zero-dipole horizons belong to no smooth ring in global AdS5

Part H needs a limit in which all exponents are known (the throat of the extreme Kerr string). For the zero-dipole horizons of Theorem B2 no such limit is known (H.1, (b)). Here we use a different point of comparison: the family is continued to a *complex* value g_c of its parameter g=Γ(0). There the number ∫₀¹dx/√Q is not real, and this makes it possible to exclude the odd modes of *all* orders n: those with n≥60 by an energy estimate on a path in the complex x-plane, those with n≤59 one by one.
By analyticity in g the odd modes are then excluded for all but countably many real g. For the four horizons of Theorem B2 themselves the orders n≤59 are excluded directly (M.7). The proof is computer-assisted: the statements marked **[Arb]** are proved by programs that compute with balls (Arb through python-flint, as for Theorem B2), those marked **[cas]** by exact computer algebra (`code/thmM_equations.py`).

### M.1 Statement

Notation and normalisation of parts B and H: q=0, C²=1, k¹=1 (∂₁=k=v), x±=±1, Λ=−1, ω(0)=a₂(0)=0. Γ,F,Q,Φ are even, ω, a₂ odd in x, and 𝓡:(x,φ¹,φ²)↦(−x,φ¹,−φ²) is a reflection with 𝗌=+1 (H.1). The tilt 𝖦(φ²) is odd.

**Theorem M.** *Let |λ|=1.*
 (a) *There is a real-analytic curve g↦N_g, 0.277<g<0.354, of near-horizon geometries as in Theorem B2 (Λ=−1, sections S¹×S², zero dipole charge, non-zero Maxwell field, Γ,F,θ>0) with Γ(0)=g. N_{0.28}, N_{0.30}, N_{0.32}, N_{0.35} are the four members given in Theorem B2.*
 (b) *For n≥1 let Z_n be the set of all g∈(0.277,0.354) for which N_g has an odd mode of order n that is not a gauge mode. Z_n has no accumulation point in the interval (0.277,0.354). Hence the union Z of all Z_n is countable. For g∉Z the geometry N_g is not the near-horizon geometry of a regular extremal ring (F.1), in particular not of a smooth extremal black ring in global AdS5 (F.6).*
 (c) *For the four geometries given in Theorem B2 (g=0.28, 0.30, 0.32, 0.35) all odd modes of the orders n=1,…,59 are gauge modes. So if one of these four geometries is the near-horizon geometry of a regular extremal ring, in particular of a smooth ring in global AdS5, then it has an odd mode of some order n≥60 that is not a gauge mode.*

For other Λ<0 the same holds with g=|Λ|Γ(0) (scaling, B.1), and for every period and twist of φ². Statement (b) remains true along every real-analytic continuation of the curve on which Γ,F,θ>0 (the proof uses only that the parameter runs through an interval).

*Not covered:* (1) the exceptional values g∈Z. Numerically Z is not empty: odd exponents pass through n=1 at g≈0.3007, through n=2 at g≈0.3185 and g≈0.3400, and through n=3 at g≈0.2944 (M.8). As for λ=0 (H.9) one has to expect that Z is dense in the interval (not proved). So the theorem excludes no whole interval of g, and for a single given member it says nothing beyond the partial statement (c), because at real g the orders n≥60 are not controlled. (2) Zero-dipole horizons at |λ|=1 that do not lie on this curve (or a continuation of it), for example the one without reflection symmetry in N.6, and further reflection symmetric ones with the same values of g (scan in N.6; numerical; whether they lie on a continuation of the curve is not proved). (3) Asymptotically locally AdS5 ends: Theorem F, part 2, needs the even modes, too.

### M.2 The odd modes as solutions of ten ordinary differential equations

Fix a real g from (a), write N=N_g, and let n≥1. Coordinates as in H.3: t=v+1/r, φ=φ¹+ln r, r the coordinate of (D1); then

    g_N = Γ(−r²dt²+dr²/r²+dx²/Q)+p(dφ+ωdφ²+r dt)²+F(dφ²)²,        A_N = Φ(dφ+ωdφ²+r dt)+(a₂−ωΦ)dφ²,        p=Q/(ΓF).                              (M1)

It is enough to treat λ=1. Indeed (B1)–(B4) contain only μ², and φ²↦−φ² (a change of orientation, D.1; ω,a₂↦−ω,−a₂) maps N_g for λ=1 to N_g for λ=−1. This map commutes with 𝓡 and maps odd modes to odd modes and gauge modes to gauge modes; in (M5) and in the constraints below it is μ↦−μ, (W2,Hx,B2)↦−(W2,Hx,B2). All programs use μ=+2/√3.

ξ_a (a=t,φ,2) denotes the Killing fields ∂_t,∂_φ,∂₂, y^A=(r,x) the other coordinates. As in H.3 𝒱¹ is the space of invariant fields (g₁,A₁) whose components in the frame (r^{-1}∂_t,r∂_r,∂₂,TS²) are rⁿ×(smooth on S²), and 𝒱⁰ consists of the (V,χ), V=r^{n−1}α∂_t+rⁿ(βr∂_r+η), χ=rⁿχ̂, with smooth α,β,χ̂ and smooth vector fields η on H̃ (G.2, Step 1; for n=1 the condition g₁(∂_r|_v,∂_r|_v)=0 is part of the definition of 𝒱¹, and 𝖣₀ maps into it).
Let X=(g₁,A₁)∈𝒱¹ be invariant under U(1), odd under 𝓡̂, and 𝖣₁X=0. We change X by elements 𝖣₀(V,χ) of im𝖣₀ with odd (V,χ); 𝖣₀ commutes with 𝓡̂, so X remains odd.

*Step 1 (no mixed components).* F(ξ_a,ξ_b)=0 for F=dA with invariant A, so ι_{ξ₁}ι_{ξ₂}ι_{ξ₃}(F∧F)=0, and by the Maxwell equation the function c_F:=ι_{ξ_t}ι_{ξ_φ}ι_{ξ_2}⋆F is constant; it is (up to a factor) the component of F normal to the orbits. For N it vanishes. For g_N+εg₁, A_N+εA₁ its part of first order in ε is constant, too, and has the form r^{n+1}s(x); so it is zero. For an Einstein–Maxwell solution with c_F=0 one has
Ric(ξ_a,·)∈span{g(ξ_b,·)}, because F(ξ_a,ξ_b)=0; hence the twist functions T_a:=⋆(ξ_t^♭∧ξ_φ^♭∧ξ_2^♭∧dξ_a^♭) are constant. The same is true for the terms of first order in ε, which are r^{n+2}s(x) for a=t and r^{n+1}s(x) for a=φ,2; so they vanish. For V^a_A:=G^{ab}g₁(ξ_b,∂_A), (G_ab)=(g_N(ξ_a,ξ_b)), this means dV^a=0 (Frobenius: the first-order change of the distribution orthogonal to the orbits is −V^a_Aξ_a).
With the smoothness of X at the poles (an invariant one-form on S² is f₁dx+(1−x²)f₂dφ, and the xφ-component of an invariant symmetric tensor is (1−x²)×smooth) and G^{tt}=−1/(Γr²), G^{tφ}=1/(Γr), G^{t2}=0, G^{φφ}=1/p+ω²/F−1/Γ, G^{φ2}=−ω/F, G^{22}=1/F one finds V^a=r^{m−1}α^a(x)dr+r^mβ^a(x)dx, m=n+s_a, s_t=−1, s_φ=s_2=0, with α^a,β^a smooth on [−1,1]. If m≥1, then dV^a=0 gives V^a=d(r^mα^a/m).
If m=0 (n=1, a=t), α^t is constant; it is an odd function of x, so α^t=0 and V^t=dB(x), B(0)=0. So −V^a=df^a with V:=f^aξ_a∈𝒱⁰, and 𝖣₀(V,0) removes all g₁(ξ_a,∂_A). Now c_F contains only ∂_rA₁(∂_x)−∂_xA₁(∂_r), which therefore vanishes; A₁(∂_A)dy^A=r^{n−1}a_rdr+rⁿa_xdx=d(rⁿa_r/n) is removed by 𝖣₀(0,−rⁿa_r/n).

*Step 2 (conformal gauge).* Let χ(x):=∫₀^xdx/√Q, χ₁:=χ(1), s:=ln r. The orbit space metric of N is Γ(ds²+dχ²); let its perturbation be Γrⁿ(𝖺ds²+2𝖻dsdχ+𝖼dχ²). 𝖺, 𝖼 are smooth odd functions of x, 𝖻=√Q×(smooth even function of x). Put V=rⁿ(ξ̂∂_s+β̂∂_χ). 𝓛_Vg_N has no mixed components, and adding it makes the perturbation of the orbit space metric a multiple of ds²+dχ² if and only if

    2(nξ̂−β̂_χ)=𝖼−𝖺=:f₁,   ξ̂_χ+nβ̂=−𝖻=:f₂,        i.e.   β̂_χχ+n²β̂ = nf₂−½f₁,χ ,   ξ̂=(β̂_χ+½f₁)/n .                                                 (M2)

Solve (M2) with β̂(χ₁)=0, β̂_χ(0)=0; this is possible if cos(nχ₁)≠0, which we assume from now on (by Step 5 this is no restriction). Then β̂ is even and ξ̂ odd in x. x is a smooth even function of σ:=χ₁−χ with x_σσ≠0 at σ=0 (x_χχ=½Q'), and √Q is an odd one. So the right side of (M2) is an odd function of σ, hence so is β̂, i.e. β̂=√Q×(smooth function of x); and ξ̂ is even in σ, i.e. a smooth function of x. Therefore V=rⁿ(ξ̂r∂_r+β̂√Q∂_x)∈𝒱⁰.

*Step 3 (the equations).* Now X has only the components G₁_ab=g₁(ξ_a,ξ_b), A₁(ξ_a), and g₁=2rⁿ𝖭·Γ(dr²/r²+dx²/Q) on the orbit space (𝖭(x) is called N in the programs). For metrics e^{2ν}(dr²/r²+dx²/Q)+G_abdy^ady^b and A=A_ady^a, all functions of (r,x), and with ∂:=r∂_r, '=∂_x, 𝖷:=∂A ∂Aᵀ+QA'A'ᵀ, the field equations are

    ∂²G+½tr(G⁻¹∂G)∂G+QG''+½(Q'+Q tr(G⁻¹G'))G'−∂G G⁻¹∂G−QG'G⁻¹G'+2Λe^{2ν}G+4𝖷−(4/3)tr(G⁻¹𝖷)G = 0,
    ∂²A+½tr(G⁻¹∂G)∂A+QA''+½(Q'+Q tr(G⁻¹G'))A'−∂G G⁻¹∂A−QG'G⁻¹A'−2μ(Q/(−det G))^{1/2}G(∂A×A') = 0,
    ∂²ν+Qν''+½Q'ν'−½Λe^{2ν}−⅛[(tr G⁻¹∂G)²+Q(tr G⁻¹G')²]+⅛tr[(G⁻¹∂G)²+Q(G⁻¹G')²]+⅓tr(G⁻¹𝖷) = 0,                                                     (M3)

together with two constraints ([cas] `red`: (M3) and the constraints are linear combinations of the five-dimensional equations; exact test at random 2-jets; the constraints are written out in the program). We write the unknowns in Kaluza–Klein form: u=(P,Wt,W2,H0,Hx,H2,aa,B0,B2,𝖭), functions of x, with

    G₁(φφ)=rⁿpP,   G₁(tφ)=r^{n+1}p(P+Wt),   G₁(φ2)=rⁿp(ωP+W2),   G₁(tt)=r^{n+2}[−ΓH0+p(P+2Wt)],   G₁(t2)=r^{n+1}[Hx+p(ωP+ωWt+W2)],   G₁(22)=rⁿ[FH2+p(ω²P+2ωW2)],
    A₁(φ)=rⁿQ·aa,   A₁(t)=r^{n+1}[B0+ΦWt+Q·aa],   A₁(2)=rⁿ[Qω·aa+ΦW2+B2] .                                                                             (M4)

X∈𝒱¹ implies that all ten functions are smooth on [−1,1] (the further conditions P=2𝖭 at x=±1 and, for n=1, H0=2𝖭 are not needed), and 𝓡̂X=−X that W2,Hx,B2 are even and P,Wt,H0,H2,aa,B0,𝖭 are odd. [cas] (`lin`): the linearisation of (M3) about N is

    Q u''+L₁u'+(L₀₀+nL₀₁+n²)u = 0,                                                                                                                      (M5)

where L₁,L₀₀,L₀₁ are 10×10 matrices whose entries are polynomials in Q,Q',Γ,1/Γ,Γ',F,1/F,F',Φ',Φ*,μ and (Φ−Φ*)/Q (no negative powers of Q; ω and a₂ drop out). The matrices and the two linearised constraints are listed in `code/thmM_matrices.py`; the program derives them from (M3) and compares all entries symbolically.

*Step 4 (behaviour at the pole).* [cas] (`pole`): Let k₁=4FΓΦ'/Q', k_D=−Φ'/Q', k_H=Φ'/Q', k_B=2μΦ*/(FΓQ'), all evaluated at x=1, and

    D=P+H0+H2,  b0=B0+Φ*Wt,  b2=B2+Φ*W2,  w0=Wt+k₁b0,  w2=W2+k₁b2,  a=aa+k_D D+k_H(H0+H2)+k_B x b2 .                                                     (M6)

In the variables (D,H0,H2,Hx,b0,b2,w0,w2,a,𝖭) (because of the factor x in the last term D,H0,H2,b0,w0,a,𝖭 are odd and Hx,b2,w2 even) the matrix L₁(1)/Q'(1) is triangular with the diagonal elements c=3/2 (D), 1 (H0,H2,Hx,b0,b2), 2 (w0,w2,a), ½ (𝖭). So with y=1−x (M5) reads yu_yy+C(y)u_y+𝖣(y)u=0, with C, 𝖣 analytic and all eigenvalues of C(0) positive: for every value u(1) there is exactly one formal power series solution, it converges, and a C^∞ solution that has the same u(1) differs from it by a flat solution of an equation with
a regular singular point, i.e. by zero. *So the solutions of (M5) that are smooth at x=1 form a 10-dimensional space parametrised by u(1), and they are analytic.*

*Step 5 (conclusion).* Let 𝒰_n(g) be the space of all solutions u of (M5) and of the linearised constraints that are smooth at x=1 and satisfy the parity conditions at x=0,

    P=Wt=H0=H2=aa=B0=𝖭=0,        W2'=Hx'=B2'=0        at x=0.                                                                                          (M7)

If cos(nχ₁)=0, the functions β̂=cos(nχ), ξ̂=−sin(nχ) solve (M2) with f₁=f₂=0, and as in Step 2 V=rⁿ(ξ̂∂_s+β̂∂_χ)∈𝒱⁰. Then 𝓛_V(g_N,A_N) is of the form (M4) with Wt=ξ̂≠0 and Hx=0, a non-zero element of 𝒰_n(g). So 𝒰_n(g)=0 implies cos(nχ₁)≠0, and *if 𝒰_n(g)=0, every X as above lies in im𝖣₀.* So m_n^−(N_g)=0 (G.2, Step 5), i.e. 𝒦_n^−(N_g)=0 for n≥2, and every element of 𝒦₁^− is a gauge mode 𝖦(f₀) for n=1. For n=1 this cannot happen, because of the tilt: 𝓛_{φ²∂_t}(g_N,A_N) is invariant and has the form (M4) with

    W2=1,   Hx=−Γ,   P=Wt=H0=H2=aa=B0=B2=𝖭=0                                                                                                            (M8)

([cas] `pole`: (M8) solves (M5) and the constraints for n=1). The field V_f that belongs to 𝖦(f), f=φ² (F.1), is f∂_v plus an element of 𝒱⁰, because df=dφ² is invariant; so (M8) and 𝖦(φ²) have the same class in (ker𝖣₁/im𝖣₀)^{U(1)} up to the sign. *If 𝒰₁(g)∩{Hx(1)=0}=0, i.e. if 𝒰₁(g) consists of the multiples of (M8), then all elements of 𝒦₁^−(N_g) are gauge modes:* cosχ₁≠0 as before (Hx=0), and for X∈𝒦₁^− the class of X−c𝖦(φ²) is zero for some c, so X−c𝖦(φ²)=𝖦(f₀) by (G3).

### M.3 The family and its continuation to g_c [Arb]

*Discs.* We use the matching system G(p;g)=0 of B.4 with 7 pieces of [0,1] (48 unknowns p). On a disc |g−g₀|≤δ put g=g₀+δγ. All functions are treated as power series in the local coordinate y of the piece and in γ, with the norm Σ_{i,k}|c_{ik}|ρ^i; this is a Banach algebra, and steps 2 and 3 of B.4 (integral form, self-map) work in it without change (the program keeps a separate bound of the higher powers of γ for every order i≤N in y, and one bound for all orders i>N). Let p⁰(γ) be a polynomial of degree 8 (approximate zero) and A(γ) an approximate inverse of D_pG(p⁰(γ);g). The program computes
κ≥max_iΣ_j‖(1−A·D_pG)_{ij}‖ for all p with ‖p_j−p⁰_j‖≤r:=10⁻⁷, and e≥max_i‖(A·G(p⁰))_i‖/(1−κ). If κ<1 and e≤r, the contraction p↦p−A·G(p) gives an analytic function p(γ) with G(p(γ);g₀+δγ)=0 and |p−p⁰|≤e; for every fixed γ with |γ|≤1 it is the only zero with |p_j−p⁰_j(γ)|≤r (evaluate the estimates at γ). The self-map also shows that Γ, F and Q (at the pole: θ) have no zeros on the pieces.

*Chains.* `thmM_family.py discs` certifies 37 discs that form three chains, which start with the same disc (g₀=0.30):

| chain | from | to | discs | δ | max κ | max e |
|---|---|---|---|---|---|---|
| A | 0.30 | 0.30−0.10i | 19 | 0.004–0.008 | 0.048 | 8.2·10⁻⁸ |
| B | 0.30 | 0.349 | 12 | 0.0045–0.005 | 0.052 | 1.8·10⁻⁸ |
| C | 0.30 | 0.28 | 8 | 0.003–0.0045 | 0.019 | 6.9·10⁻⁸ |

The centre g₀' of every disc lies in the preceding disc, and the zero of the preceding disc at g₀' lies in the uniqueness box of the new one (`glue`: |p−p⁰|≤8.2·10⁻⁸<r). So the two families coincide near g₀', hence on the intersection of the discs, which is connected. The real parts cover (0.277,0.354).

*Real members.* `members`: the parameters of the four solutions of Theorem B2, computed again with the certificate of B.4, lie in the uniqueness boxes of the discs that contain g=0.28, 0.30, 0.32, 0.35 (distance ≤5·10⁻¹³); so these solutions are members of the family. G has real coefficients, so g↦conj p(ḡ) is a second analytic family of zeros; at g=0.30 both are equal to the real solution of Theorem B2, and DG is invertible there; so they coincide, and p(g) is real for real g. Γ,F,θ have no zeros and are positive at g=0.30, hence for all g∈(0.277,0.354). With B.1 (the constraint is automatic, Φ*≠0 because of (B5)) this proves part (a). ∎

*The point g_c:=0.30−0.10i.* `thmM_ball.py` computes the solution at g_c with 12 pieces (88 unknowns) and certifies it with a precision of 10⁻³⁰ (κ=1.9·10⁻¹³). `link`: its values at the nodes of the 7 pieces lie in the uniqueness box of the last disc of chain A (distance ≤5·10⁻¹⁶); so it is the member g_c of the family.

*Consequences.* The matrices in (M5) and in the constraints, and Q, are analytic functions of (x,g) for x near [0,1] and g in the discs, and Q≠0 for x≠1. By Step 4 the solutions of (M5) that are smooth at x=1 are u=𝖲(x;g)u(1) with a matrix 𝖲 that is analytic in (x,g) (the eigenvalues of C(0) are the constants c>0, and Q'(1)≠0). So (M7) and the vanishing of the Taylor coefficients of the constraints at x=1 are linear conditions on u(1)∈ℂ¹⁰ whose coefficients are analytic in g:

    𝒰_n(g) ≅ {u(1): 𝖳_j(g)·u(1)=0, j=1,2,…},        𝖳_j analytic along the chains .                                                                       (M9)

We show in M.4 and M.5:

    𝒰_n(g_c)=0 for n≥2;          𝒰₁(g_c)∩{Hx(1)=0}=0 .                                                                                                     (M10)

### M.4 The orders n≤59 at g_c [Arb]

For n≤59 the constraints are not needed. On each of the 12 pieces the coefficients of (M5) are power series in y with rigorous tail bounds (from the certificate at g_c), and the solutions of (M5) are determined by their first two coefficients (pole piece: the first one) through a recursion. Tail: let ‖·‖ be the norm Σ_k|·|ρ^k, for vectors the maximum over the components, for matrices the maximum over the rows of the sums. Write (M5) as u''=M₁u'+M₀u, resp. at the pole yu''+Cu'+𝖣u=0. For the parts S, T of the norm of u that belong to the orders ≤N, >N one gets

    T ≤ q(S+T),    q=ρ‖M₁‖/(N+1)+ρ²‖M₀‖/((N+1)N),      resp.   q=(1−|C(0)|/N)⁻¹(‖C−C(0)‖/N+ρ‖𝖣‖/((N+1)N)),        so T≤Sq/(1−q) if q<1.                 (M11)

(Apply the estimate first to the partial sums N<k≤K of T; so T<∞ need not be assumed.)

The unknowns are: at x=0 the 10 numbers left free by (M7); at the centres of the 10 middle pieces u and u' (20 each); at the pole u(1) (10; for n=1 only 9, Hx(1)=0). The equations are the continuity of u and u'/n at the 11 interfaces. This gives a 220×220 matrix M (n=1: 220×219) of balls. If ‖1−BM‖_∞<1 for some matrix B (an approximate inverse), M is injective, and (M5), (M7) have no solution but 0 (n=1: none with Hx(1)=0 but 0). `thmM_orders.py` finds ‖1−BM‖_∞≤7·10⁻⁵ for n=1,…,59 (and 9·10⁻⁴ for n=60,61,62, which is not needed). So (M10) holds for n≤59.

### M.5 The orders n≥60 at g_c: an energy estimate [Arb]

Let n≥n₀:=60 and u∈𝒰_n(g_c). We use the variables (M6), v=(v_i), i∈𝖬:=(H0,H2,Hx,b0,b2,w0,w2,a), D and 𝖭; c_i∈{1,2} as in Step 4. L₁ etc. now denote the matrices of the system for (D,v,𝖭). (Since a contains k_Bx b2, the terms −2k_BQ, −k_B(L₁)_{ia} and −k_BK¹_a are added to (L₁)_{a,b2}, (L₀₀)_{i,b2} and K⁰⁰_{b2}.)

*Structure* ([cas], `pole`). The equations for v_i contain 𝖭 only in the form ν_i𝖭; the constraint K:=Q'·(first constraint×Q)+Q·(second constraint) contains 𝖭 only algebraically (the constraints belong to the definition of 𝒰_n(g) for every g in the discs, (M9)); D decouples from v:

    Q v_i''+Σ_j(L₁)_{ij}v_j'+Σ_j(L₀₀+nL₀₁+n²)_{ij}v_j+(L₁)_{iD}D'+(L₀₀+nL₀₁)_{iD}D+ν_i𝖭 = 0,        (L₀₁)_{ii}=1,
    Q D''+(3/2)Q'D'+n(n+2)D = 12Γ𝖭,
    Σ_j(K¹_jv_j'+(K⁰⁰_j+nK⁰¹_j)v_j)+Q(k⁰+nk¹)D'+(K⁰⁰_D+nK⁰¹_D−n²Q)D+2(n𝗊+3ΓQ)𝖭 = 0,        𝗊:=Q+Q'²/4 .                                                   (M12)

At x=1 the following functions vanish, so that they can be divided by Q: (L₁)_{ij} for i≠j, c_i≤c_j; (L₁)_{ii}−c_iQ'; (L₁)_{iD}; (L₀₁)_{ij} for c_i<c_j; (L₀₀)_{ij} for c_i<c_j, except for i∈{H0,H2,b2}, j=a, where (L₀₀)_{ia}−Q'g_i vanishes with g_{H0}=g_{H2}=−(8/3)FΓΦ', g_{b2}=−2μFΦ; K¹_j; K⁰⁰_j, K⁰¹_j for c_j=2; m⁰Q:=2K⁰⁰_D−k⁰Q', m¹Q:=2K⁰¹_D−k¹Q'.

*Contour.* By Step 4 and M.3 u is analytic in x in the union of the 12 discs |x−X_i|<ρ_i of the pieces (Q≠0 there except at x=1). We take the path x=X(τ), 0≤τ≤1, 1−X=s²H(s), s:=1−τ, with a polynomial H of degree 6, H(1)=1 (coefficients in `thmM_data.json`); X(0)=0, X(1)=1. It lies in the union of the discs [Arb]. With θ̂:=Q/(1−x) one has √Q=s(Hθ̂)^{1/2}; put

    κ:=Ẋ/√Q=(2H+sH_s)/(Hθ̂)^{1/2},      ϑ:=arg κ,     ψ:=arg√Q,      ψ̇=½Im[−H_s/H−s(2H+sH_s)θ̂_y/θ̂]      (˙=d/dτ, y=1−x).

[Arb]: Re(Hθ̂)>0 and 0.07<sinϑ<0.19 on the path (coarse bounds; numerically 0.127<sinϑ<0.134). That ϑ can be made positive on the whole path is the reason for going to complex g: ∫κdτ=∫₀¹dx/√Q does not depend on the path, and for real g it is real.

*Energy identity for v.* Let J:=n(n+1), w_i:=|Q|^{c_i−1/2}, d_i>0 constants (1.503, 1.799, 2.191, 4.530, 1.755, 4.834, 0.904, 1 for i=H0,H2,Hx,b0,b2,w0,w2,a), p_i:=d_i(w_i/|κ|)^{1/2}v̇_i, q_i:=d_i(w_i|κ|)^{1/2}v_i, q̂:=√J q. Multiply the i-th equation (M12) by −iκd_i²w_iv̄_i, integrate over τ and take the real part. Because of Qv''+c_iQ'v'=(κw_i)^{-1}[(w_iv̇_i/κ)˙+i(2c_i−1)ψ̇w_iv̇_i/κ] an integration by parts gives

    ∫{ sinϑ(|p|²+J|q|²)+Re[q*𝖡p+p*𝖯q+n q*𝖠q+q*𝖢q] }dτ = Re∫iκΣ_id_i²w_iv̄_i[ν_i𝖭+(L₁)_{iD}D'+(L₀₀+nL₀₁)_{iD}D]dτ ,                                       (M13)

with (e^{iψ}=√Q/|Q|^{1/2}, δ_{ij}=(c_i−c_j)/2)

    𝖡_ii=−i[((L₁)_{ii}−c_iQ')/√Q+i(2c_i−1)ψ̇/κ],      𝖡_ij=−i(d_i/d_j)|Q|^{δ_ij}(L₁)_{ij}/√Q,      𝖠_ij=−ie^{iϑ}(d_i/d_j)|Q|^{δ_ij}(L₀₁)_{ij},      𝖢_ij=−ie^{iϑ}(d_i/d_j)|Q|^{δ_ij}(L₀₀)_{ij}      (i≠j; 𝖠_ii=0; 𝖢_ii: the same with i=j),

except for i∈{H0,H2,b2}, j=a. There (L₁)_{ia}a'+(L₀₀)_{ia}a=g_i(Qa)'+Q(λ_i−g_i)a'+Qℓ_ia, λ_i:=(L₁)_{ia}/Q, ℓ_i:=((L₀₀)_{ia}−Q'g_i)/Q, and the first term is integrated by parts:

    𝖡_ia=−i(d_i/d_a)e^{iψ}(λ_i−g_i),    𝖯_ia=i(d_i/d_a)e^{iψ}g_i,    𝖢_ia=i(d_i/d_a)e^{iψ}(g_i'√Q e^{iϑ}−iψ̇g_i/|κ|)−ie^{iϑ}(d_i/d_a)|Q|^{1/2}e^{2iψ}ℓ_i .

All boundary terms vanish: at x=1 because of w_i=0 resp. Q=0, at x=0 because v_i is odd (v_i(0)=0) or even (v_i'(0)=0), and v̄_ia=0 there. All matrices are bounded on the path.

*D and 𝖭.* ρ₁:=½√Q D is zero at both ends of the path and satisfies κ⁻¹(ρ̇₁/κ)˙+((n+1)²−3Γ)ρ₁=6Γ√Q𝖭 ([cas]). Let σ₁:=|κ|^{-1/2}|ρ̇₁|, σ₂:=(n+1)|κ|^{1/2}|ρ₁|. The constraint gives 𝖭=𝖭_v+𝖭_D (𝖭_D: the part with D), and |2(n𝗊+3ΓQ)|≥2ne with e:=|𝗊|−3|ΓQ|/n₀>0 [Arb]. Inserting

    √Q𝖭_D = −[2√Q(k⁰+nk¹)ρ̇₁/κ+Qρ₁(m⁰+nm¹−2n²)]/(2(n𝗊+3ΓQ)),

multiplying the equation for ρ₁ by −iκρ̄₁ and integrating one obtains, with the pointwise quantities

    s'':=sinϑ−(6n₀/(n₀+1)²)|Im(e^{iϑ}ΓQ/𝗊)|−(n₀+1)^{-2}[3|Γ|+18|ΓQ|²/(|𝗊|e)+3|ΓQ|(|m¹|+|m⁰|/n₀)/e]−3|Γ||Q|^{1/2}(|k¹|+|k⁰|/n₀)/((n₀+1)e) ,

the estimate ∫s''(σ₁²+σ₂²)≤6∫|κ||Γ||Q|^{1/2}|𝖭_v||ρ₁|. (The term −2n² in 𝖭_D is of the same order as the left side; it is kept with its phase, −n²Q/(n𝗊+3ΓQ)=−nQ/𝗊+3ΓQ²/(𝗊(𝗊+3ΓQ/n)).) From the constraint |Q|^{1/2}|κ|^{1/2}|𝖭_v|≤𝗀₁|p|/n+𝗀₀|q|. With sup and inf over the path this gives

    ‖(σ₁,σ₂)‖ ≤ ζ‖(p,q̂)‖,       ζ:=6 sup|Γ|·(𝗀₀²+𝗀₁²(n+1)/n)^{1/2}/((n+1)J^{1/2}inf s'')      (norms of L²(dτ)).                                                (M14)

*The right side of (M13).* Multiply by √J and insert 𝖭=𝖭_v+𝖭_D and D=2ρ₁/√Q. By the Cauchy–Schwarz inequality (first in the index i, then in τ) √J|right side|≤(E_N+E_D)‖(p,q̂)‖², with

    E_N=β₁/(2n)+β₀/√J,        E_D=ζ[𝖺₁+(n𝖺₂₁+𝖺₂₀)(h_c/(2(n+1)))^{1/2}+𝖺_{3S}+𝖺_{3R}] ,

    β₁=sup‖(d_i/d_j)|ν_i||Q|^{δ_ij−1/2}|K¹_j|/(2e)‖_F ,         β₀=sup‖(d_i/d_j)|ν_i||Q|^{δ_ij}(|K⁰¹_j|+|K⁰⁰_j|/n₀)/(2e)‖_F ,
    𝗀₁=sup[Σ_j(|K¹_j|/(d_jw_j^{1/2}))²]^{1/2}/(2e) ,              𝗀₀=sup[Σ_j(|Q|^{1/2}(|K⁰¹_j|+|K⁰⁰_j|/n₀)/(d_jw_j^{1/2}))²]^{1/2}/(2e) ,
    𝖺₁=2sup[Σ_i(d_iw_i^{1/2}|l_i|)²]^{1/2} ,   l_i:=(L₁)_{iD}/Q ,      𝖺₂₁=sup[Σ_i(d_i|Q|^{(c_i−1)/2}|2(L₀₁)_{iD}|)²]^{1/2} ,      𝖺₂₀=sup[Σ_i(d_i|Q|^{(c_i−1)/2}|2(L₀₀)_{iD}−Q'l_i|)²]^{1/2} ,
    𝖺_{3S}=sup 𝖺₃(|k¹|+|k⁰|/n₀)/e ,    𝖺_{3R}=sup 𝖺₃|Q|^{1/2}(1+|m¹|/(2n₀)+|m⁰|/(2n₀²))/e ,    𝖺₃:=[Σ_i(d_iw_i^{1/2}|ν_i|)²]^{1/2} ,        h_c²=4sup(|κ|/|Hθ̂|)·sup|κ| .

(‖·‖_F: Frobenius norm of the 8×8 matrix. The factor h_c comes from the term with D/√Q: ∫|κ||ρ₁|²|Q|^{-1/2}≤‖|κ|^{1/2}ρ₁‖·‖|κ|^{1/2}ρ₁/(s|Hθ̂|^{1/2})‖ and Hardy's inequality ∫|ρ₁|²s^{-2}ds≤4∫|ρ₁,_s|²ds.)

*Conclusion.* Let 𝔤(𝖡,𝖯,𝖠;r) be the Hermitian 16×16 matrix of the form Re[q̂*𝖡p+p*𝖯q̂+r q̂*𝖠q̂], and E_C:=sup‖𝖢‖/√J, η_n:=E_C+E_N+E_D, r_n:=(n/(n+1))^{1/2} (so n/J=r_n/√J). (M13) times √J gives

    ∫(p,q̂)*[(√J sinϑ−η_n)1+𝔤(𝖡,𝖯,𝖠;r_n)](p,q̂)dτ ≤ 0 .                                                                                                     (M15)

[Arb] (`thmM_large_n.py`): for n=n₀=60 interval arithmetic gives the following upper bounds of the suprema (for s'': a lower bound of the infimum)

| β₁ | β₀ | 𝖺₁ | 𝖺₂₁ | 𝖺₂₀ | 𝖺_{3S} | 𝖺_{3R} | 𝗀₁ | 𝗀₀ | inf s'' | sup\|Γ\| | sup\|𝖢\| | h_c | ζ | E_C | E_N | E_D |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2.92 | 2.62 | 11.7 | 9.55 | 8.58 | 3.77 | 4.82 | 0.774 | 0.694 | ≥0.071 | 0.359 | 18.1 | 17.2 | 8.6·10⁻³ | 0.299 | 0.068 | 2.03 |

and the matrix (√J₀ sinϑ−η_{60})1+𝔤(𝖡,𝖯,𝖠;r) is positive definite at every point of the path for r=r_{60} and for r=1 (3391 intervals of s; J₀=60·61). Its smallest eigenvalue is a concave function of r, so it is positive for all r∈[r_{60},1]. For n>60, √J is larger, r_n∈[r_{60},1), 𝖡,𝖯,𝖠,𝖢 do not depend on n, and η_n≤η_{60}: in every term the factors that depend on n decrease (in 𝖺₂₁ the factor is n(n+1)^{-3/2}J^{-1/2}=n^{1/2}(n+1)^{-2}), and the constants above were evaluated with n₀ where they decrease with n. So the matrix in (M15) is positive definite for all n≥60, and p=q̂=0. Hence v=0; by (M14) ρ₁=0, so D=0; and 𝖭=0 by the constraint. So 𝒰_n(g_c)=0 for n≥60, which completes the proof of (M10).

*Test of the formulas* (`thmM_tests.py energy`, double precision, not part of the proof): take random functions u with the parities (M7), smooth at x=1, that do not solve the equations. Then the right side of (M13) has the additional term Re∫(−i)κΣ_id_i²w_iv̄_i(left side of the i-th equation (M12))dτ, computed from (M5) in the original variables. The two sides agree with a relative error below 10⁻¹⁵ for n=1, 7, 60 (this tests all signs, weights and matrices and the absence of boundary terms); the bounds for the 𝖭- and D-terms and the estimate for ρ₁ are satisfied.

### M.6 End of the proof

Let n≥2. By (M10) there are ten of the linear conditions (M9) whose determinant is not zero at g=g_c. This determinant is analytic along chain A, so it does not vanish identically on any disc of this chain (identity theorem, from disc to disc), and then not on the discs of B and C. So its zeros in (0.277,0.354) have no accumulation point there. For all other g one has 𝒰_n(g)=0, and by M.2, Step 5, all odd modes of order n are gauge modes. Hence Z_n is contained in the set of these zeros.
For n=1 the same argument with nine conditions on the space {Hx(1)=0} shows that 𝒰₁(g)∩{Hx(1)=0}=0 outside a set without accumulation point; as (M8) has Hx(1)=−Γ(1)≠0, 𝒰₁(g) then consists of the multiples of (M8), and Step 5 applies again.
So Z_n has no accumulation point in the interval for every n≥1, and Z=∪Z_n is countable. For g∉Z all odd modes of all orders are gauge modes, and the last statement of (b) is Theorem F, part 1 (b), and Corollary F8. ∎

(The zeros of these determinants include the g with cos(nχ₁(g))=0, where only the gauge of Step 2 fails. Such a g need not belong to Z.)

### M.7 The four horizons of Theorem B2: orders n≤59 [Arb]

The computation of M.4 is also possible at real g (only M.5 needs a complex value of g). `thmM_members.py` certifies the solutions with g=0.28, 0.30, 0.32, 0.35 on 12 pieces in the same way as that at g_c (κ≤3·10⁻¹³), but with a precision of 10⁻⁶⁰, because the influence of this uncertainty on the matching matrices grows exponentially with n, at real g faster than at g_c. Their values at the nodes of the 7 pieces lie in the uniqueness boxes of the discs that contain these g (distance ≤5·10⁻¹³), so by M.3 they are the solutions of Theorem B2. The matching matrices of the orders n=1,…,59 satisfy ‖1−BM‖_∞≤2·10⁻⁸ in all 236 cases.
So (M5), (M7) have no solution but 0 (n=1: none with Hx(1)=0 but 0), and by M.2, Step 5, all odd modes of these orders are gauge modes. The second statement of (c) follows from Theorem F, part 1 (b). ∎

### M.8 Checks and remarks

*Independent check of M.2.* `thmM_tests.py exponents` computes the values of n for which (M5), (M7) have a solution smooth at x=1, for g=0.30 (floating point). In (0.4,5.6) there are 63. Seven of them are (m+½)π/χ₁ (transformations that preserve the conformal gauge, cos(nχ₁)=0), six are mπ/χ₁−1 (solutions that violate the constraints: for every solution of (M5) the functions r^{n+1}Q·(first constraint) and ½r^{n+1}√Q·(second constraint) are conjugate harmonic functions of ln r and χ), as many as predicted. The other 50 agree in all four printed decimals with the 50 odd exponents that `thmF_modes.py near zd 0.30 -1` finds from the linearised five-dimensional equations in Gaussian null coordinates, without the reduction of M.2 (F.5).

*The exceptional set (numerical).* The exponents move with g, and Z_n≠∅ for some n: `thmF_modes.py near zd g -1` gives the odd exponent 2.0000 for g=0.31847497 and 3.0000 for g=0.29443111; its direct tests at n=2, resp. n=3 (smallest singular value, divided by its value at n+0.05) give 2·10⁻⁷, resp. 1·10⁻⁶. For n≥2 a mode is never a gauge mode. The referees found two more values with programs of their own: n=1 at g≈0.3007, where a second solution appears besides the tilt, and n=2 at g≈0.3400 (`review_M_1.md`, `review_M_3.md`). For large n one has to expect many more, as for λ=0 (H.9); this is not proved here. At the four horizons of M.7 no odd exponent except that of the tilt is an integer n≤59, but some come close: 49.00006 for g=0.35 is the closest one (floating point, `review_M_3.md`).

*What is used.* From the literature only the software (Arb, arXiv:1611.02831, through python-flint) and standard facts on linear equations with a regular singular point. The theorem rests on Theorem F with Corollary F8, on Theorem B2, and on Steps 1, 2 and 5 of G.2, (G3), H.1 and H.3.
