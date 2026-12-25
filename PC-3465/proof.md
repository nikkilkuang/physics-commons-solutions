# Uniqueness of toric supersymmetric AdS5 black holes for almost all near-horizon parameters (PC-3465)

*Claim type: partial result.* This is the primary document of the submission. §§0–10 are the agent's
`main_theorem.md` (Theorem 2 of the full write-up, with its proof in one piece), trimmed to the submitted claim and
corrected as the pilot review asked; the statements and proofs are copied from the run, not re-derived. The Appendix at
the end contains, verbatim, every part of the run's full write-up (`solution.md`) that the claimed results use, with
its original section, theorem and equation numbers; "appendix §…", "appendix Lemma …" etc. refer to it.

**Status labels used:** *proved (pencil and paper)*; *computer-assisted proof* (a proof in which identities or finite
checks are done by computer algebra, exact unless said otherwise); *conditional on* (an input quoted from the
literature, stated exactly in §6); *numerical evidence*. "Checked only by AI" means: checked by the agent itself, by
runs of the same model and by the pilot review (§9), and by no human.

## 0. The claim in brief

In five-dimensional minimal gauged supergravity, let M be the exterior of a supersymmetric black hole with an
ℝ×U(1)² symmetry, V timelike, finitely many smooth (C^∞) compact horizon components of any topology, smooth axes and
one end with global AdS5 asymptotics (assumptions 1–4 of §1). Every horizon component has near-horizon parameters
(a,b)=(A²,B²) in a domain D.

1. **Main Theorem (Theorem 2 of the appendix).** If at least one horizon component has (a,b)∉ℰ, then M is the exterior
   of the CCLP black hole. No separable or Calabi-type base, SU(2) symmetry, Killing–Yano form, analyticity of the
   horizon or horizon topology is assumed. ℰ⊂D is defined by the kernels of explicit 8th-order operators L_N, (1).
   *Status:* computer-assisted proof (one identity, (5), is verified symbolically), conditional on the near-horizon
   classification of Kunduri–Lucietti–Reall and on the description of axes and horizons in symplectic coordinates of
   Lucietti–Ntokos–Ovchinnikov (exact statements in §6). **For analytic horizons the remaining argument is elementary.
   For C^∞ horizons it rests in addition on a strong unique continuation result at the horizon (appendix
   Proposition 3.2, §3.4); this is the delicate step of the proof.** Checked only by AI.
2. **ℰ is small but dense.** ℰ has measure zero (*proved*, with the eigenvalue (6) checked by computer algebra); it is
   dense in D (appendix Proposition 3.6(b), *proved (pencil and paper)*, checked only by AI). So the theorem covers
   almost all parameters, but no open set of parameters completely.
3. **The diagonal A²=B² (Theorem 3 of the appendix).** (a,a)∈ℰ if and only if the algebraic equation (2) has an integer
   solution (n,k), n,k≥1. No transcendental a is exceptional, and no rational a unless 12(1+2a) is the square of a
   rational number; so the theorem applies to a=b=1/2, 1/3, 1/4, 1/5, but not to a=b=1/6. Among the rational a with
   denominator ≤1500 only 1/6, 1/96 and 1/361 are exceptional. *Status:* computer-assisted proof (exact); the
   statement that each a has only finitely many such (n,k) is conditional on Siegel's theorem on integral points.
4. **Explicit pairs A²≠B².** (a,b)=¼m(e)²(1+e,1-e), 0<|e|≤1/200, are not in ℰ (appendix Proposition 3.6(d)).
   *Status:* computer-assisted proof whose tail constants are evaluated in floating point (no interval arithmetic).
5. **The exceptional set is not an artefact (Theorems 4 and 8 of the appendix).** For a dense set of exceptional
   a=b, e.g. a=b=1/6, there are supersymmetric toric solutions with an analytic horizon, smooth axes and the
   near-horizon geometry of CCLP which are not CCLP; for small deformations they are complete black hole exteriors that
   are only *locally* asymptotically AdS5. *Status:* computer-assisted proofs, checked only by AI; the pilot review did
   not re-derive them.

Uniqueness when *all* horizon components have parameters in ℰ remains open in general; the agent's further results on
it are not part of this claim (§8).

## 1. Statement

**Setting.** Five-dimensional minimal gauged supergravity with AdS radius ℓ. M is the exterior region of a
supersymmetric solution, V its supersymmetric Killing field, and ℝ×U(1)² acts effectively on M by isometries, where ℝ
is the flow of V and U(1)² preserves V. We assume:

1. V is timelike in M, and the orbit space Q=M/(ℝ×U(1)²) is a connected surface with boundary (the axes) and corners
   (the fixed points of U(1)²);
2. there are finitely many horizon components, with compact cross-sections; metric and Maxwell field are C^∞ up to and
   including the horizon. In Q each component is a missing point, its *horizon point*;
3. there is one end, and it is asymptotic to global AdS5. We use only that V²→-1, that the moment maps x of §2 satisfy
   |x|→∞, and that the sections of the end are S³;
4. Q is the union of a compact set, punctured neighbourhoods of the horizon points, and the end.

Apart from this nothing is assumed about the number or topology of the horizon components, about fixed points outside
the horizon, or about a separable (Calabi-type) Kähler base, SU(2) symmetry, a Killing-Yano form or analyticity.

*CCLP* denotes the supersymmetric black hole of Chong, Cvetič, Lü and Pope (hep-th/0506029), i.e. the solution with the
potential g_s, s=4/ℓ², of (4).

**Parameters.** The near-horizon geometry of a component is locally isometric to that of a CCLP black hole, and the
section is S³ or a quotient S³/Γ (Kunduri, Lucietti, Reall; input Q1 of §6). It has two parameters (a,b), the squares
of the two parameters used in arXiv:2208.00896 (not the rotation parameters), in the domain
D={0<a,b<1, κ²(a,b)>0}, κ²=-9a²b²+6ab(a+b+1)²-(a+b+1)³(a+b-1/3). For -1≤η≤1 let

    G=(1-η²)((1+η)a+(1-η)b)/2 ,   T=1-G''=1+a+b+3(a-b)η ,   𝒜=(d/dη)G(d/dη) ,

and for N=2,3,…, with n=N-1 and Y=n²+𝒜,

    L_N = ½[ Y² - (d/dη)GG''(d/dη) - n² ]² - (2/3) n² (Y-1) T (Y-1) .                                        (1)

**Exceptional set.** ℰ is the set of all (a,b)∈D for which L_Nq=0 has a solution q∈C^∞([-1,1]), q≠0, for some N≥3,
or a non-constant solution for N=2. (L_2 annihilates the constants.) The pairs (a,b) and (b,a) describe the same
geometry, with η→-η; D and ℰ are symmetric.

> **Main Theorem.** (a) ℰ has measure zero. (b) If at least one horizon component of M has (a,b)∉ℰ, then M, with its
> Maxwell field, is isometric to the exterior of the CCLP black hole with the parameters (a,b).

In particular the horizon is then connected with section S³, and there are no bubbles, black lenses or multi-black
holes.

**On the diagonal a=b** everything is explicit: L_N is diagonal on the Legendre polynomials p_k(η), and (a,a)∈ℰ if and
only if there are integers n,k≥1 with

    [Y(Y+2a)-(1+2a)n²]² = (4/3)(1+2a) n² (Y-1)² ,   Y=n²-ak(k+1) .                                            (2)

So for a=b no transcendental a is exceptional, and no rational a unless 12(1+2a) is the square of a rational number.
For example the theorem applies to a=b=1/2, 1/3, 1/4, 1/5, but not to a=b=1/6 (n=1, k=2). The full statement for a=b
is Theorem 3 in §4.
For a≠b we have no criterion that decides whether a given pair lies in ℰ, but there are explicit pairs outside:
(a,b)=¼m(e)²(1+e,1-e) with 0<|e|≤1/200, m(e)=(1/π)∫_0^π(1-e cos φ)^{-1/2}dφ (§4).

## 2. Set-up

**The equation.** Where V=∂_t is timelike, ds²=-f²(dt+ω)²+f^{-1}h, f>0, with a Kähler metric h on the 4-dimensional
base, and the Maxwell field is an explicit expression in f, ω, h and the Kähler form (input Q2(i)). V and the metric
determine f, ω and h. The scalar curvature R of h is not zero, see below; so the Kähler form is, up to a constant
factor, the only parallel anti-self-dual 2-form of h, and U(1)² preserves it. (Hence the Maxwell field is invariant,
too; this need not be assumed.)
Let φ^i be angles on the orbits of U(1)² with period 2π, m_i=∂/∂φ^i, x_i the moment maps of m_i with respect to the
Kähler form, and ∂^i=∂/∂x_i. The Kähler form evaluated on (m_1,m_2) is constant and vanishes on an axis, so the orbits
are Lagrangian (LNO). Then h=G^{ij}dx_idx_j+G_ijdφ^idφ^j, where G^{ij}=∂^i∂^jg is the Hessian of the symplectic
potential g(x) and G_ij its inverse.
Let P_i=-½∂^jG_ij, R=2∂^iP_i, Ric_ij=G_jk∂^kP_i, λ₁=½∂^i(G_ij∂^jR)-(8/3)det(∂^iP_j). One has f^{-1}=-ℓ²R/24, and
locally h is the base of a supersymmetric solution with f>0 if and only if R<0 and

    E[g] := ∂^i[ G_ij∂^jλ₁ + Ric_ij∂^jR ] = 0 .                                                                (3)

(3) is the toric form of LNO eq. (9) (input Q2(i); appendix §2.1; `verify/check_setting.py` compares the two).
E[g]=0 is an analytic equation of order 8 for g, elliptic where the Hessian is positive. E is invariant under
g→g+affine and under affine changes of x, and homogeneous: E[cg]=c^{-3}E[g].

**Coordinates.** Put the horizon component at x=0, with m_1, m_2 the normalised (2π-periodic) fields that vanish on the
two adjacent axes, x_i≥0. Let ρ=(ax_1+bx_2)/2, ρη=(bx_2-ax_1)/2. The near-horizon geometry and CCLP have, up to affine
functions, the potentials

    g_NH=ρlog ρ+ρĝ(η) ,    g_s=ρlog ρ-(ρ+1/s)log(1+sρ)+ρĝ(η) ,    ĝ''=1/G ,    R(g_s)=-(6sρ+3-T)/ρ .            (4)

s>0 is CCLP on {ρ>0, |η|≤1}={x_1,x_2≥0}∖{0}; s is fixed by the normalisation of V, and f→1 at infinity means s=4/ℓ².
s=0 is the near-horizon geometry. g_s=g_NH-(s/2)ρ²+O(ρ³) up to affine functions. On D one has 1/3<T<3
(`verify/check_domain.py`).

**Smoothness.** *g-g_NH=ρ²w up to an affine function, with w a C^∞ function of (ρ,η)∈[0,ρ₀)×[-1,1].* In Gaussian null
coordinates (v,λ,η̂,φ^i) f, G_ij and the moment maps are λ times smooth functions of (λ,η̂), and
ρ=ℓκλ/(2(3-T))+O(λ²), η=η̂+O(λ) (input Q2(iv)); so (λ,η̂)→(ρ,η) is a diffeomorphism up to λ=0.
The singular terms of G^{ij} on the axes and at ρ=0 are those of g_NH, so ∂^i∂^j(g-g_NH) is smooth in (ρ,η); integrate
twice. (Smoothness in x itself does not follow and is not used.) Full proof: appendix Lemma 2.1 (§2.3).

## 3. Proof of the Main Theorem

**Step 1: the linearised equation.** Write g=g_NH+ρW and τ=log ρ. By homogeneity ρ³E[g_NH+ρW]=:F(W) contains ρ only
through ∂_τ=ρ∂_ρ. A direct computation from (3), done symbolically by `verify/check_main_symbolic.py`, gives

    F(0)=0 ,   F'(0)(ρ^{N-1}q(η))=ρ^{N-1}L_Nq .                                                                 (5)

(This is appendix Lemma 3.1. The pilot review recomputed (5) independently from the covariant form of the equation,
without using (3); §9.)

**Step 2: ℰ has measure zero.** As (1-η²)∂_η²-2η∂_η is the Laplacian of the sphere S² on axisymmetric functions, 𝒜 and
L_N are elliptic, symmetric operators with smooth coefficients on S², of order 2 and 8; L_N is self-adjoint with compact
resolvent and depends analytically on (a,b)∈D.
So near each point of D the set ℰ_N where L_N has a kernel is the zero set of a real-analytic function, the determinant
of L_N on the finite-dimensional sum of the eigenspaces with small eigenvalues. For N=2 take L_2 on the orthogonal
complement of the constants, which it maps to itself, because it is symmetric and L_2 1=0.
D is connected. If ℰ_N contained an open set, it would be all of D. But for a=b, 𝒜p_k=-ak(k+1)p_k and

    L_Np_k = c(n,k;a)p_k ,   c = ½[Y²+2aY-(1+2a)n²]²-(2/3)(1+2a)n²(Y-1)² ,   Y=n²-ak(k+1) .                        (6)

For each (n,k)≠(1,0) this is a polynomial in a that does not vanish identically: at a=0 it is n²(n²-1)²(3n²-4)/6>0 if
n≥2, and for n=1 it is a²K²[½(2+2a-aK)²-(2/3)(1+2a)], K=k(k+1). So for all but countably many a no c(n,k;a),
(n,k)≠(1,0), is zero. Hence every ℰ_N is a closed set of measure zero, and ℰ=∪ℰ_N has measure zero.
*Proof of (2) and of the statement on rational a.* c(n,0;a)=n²(n²-1)²(3n²-4-8a)/6>0 for n≥2, because a<1; so only k≥1
matters, and (6) is (2). If a is rational and Y≠1, (2) says 12(1+2a)=[3(Y(Y+2a)-(1+2a)n²)/(n(Y-1))]². If Y=1, (2) gives
n=1 and then k=0, which is excluded.
((6) and its values at a=0 and a=b=1/6: `verify/check_exceptional.py`; D connected and 1/3<T<3: `verify/check_domain.py`.
Longer version: appendix §3.2.)

**Step 3: near the component with (a,b)∉ℰ the solution is some g_s.** (This is appendix Theorem 1(ii).)
*(a) Taylor series.* Let g-g_NH~Σ_{N≥2}ρ^Nq_N(η), q_N∈C^∞([-1,1]). By (5) the coefficient of ρ^{N-1} in F(W)=0 is

    L_Nq_N = -F_N(q_2,…,q_{N-1}) ,   F_2=0 .                                                                    (7)

For N=2 this gives L_2q_2=0, so q_2 is a constant, because (a,b)∉ℰ. Call it -s/2. For N≥3 L_N is injective, so q_N is
determined by the previous ones. The potential g_s solves the same equations with the same q_2. So g and g_s have the
same Taylor series at ρ=0.
*(b) From the series to the solution.* **If the horizon is analytic, g=g_s near ρ=0, and Step 3 is complete.** If it is
only C^∞, let W₀, W₁ be the functions W of the two solutions and u=W₁-W₀. u vanishes to infinite order at ρ=0 and
satisfies a linear equation [L(∂_τ)+O(e^τ)]u=0, where L(∂_τ) is (1) with n replaced by ∂_τ (so L(n)=L_{n+1}).
Estimates for L(p)^{-1} on suitable lines Re p=const→∞ give |u|≤C exp(-c e^{-τ/4}) for real τ→-∞.
On the other hand W₀ and W₁ are O(e^τ), i.e. *small* solutions of F(W)=0 for τ→-∞, and F is autonomous, elliptic and
analytic. So each of them can be continued in Im τ by steps of a fixed width, as often as one likes if one starts at
sufficiently negative τ: for every Θ there is a τ_Θ such that W₀, W₁, and hence u, extend to bounded holomorphic
functions of τ in {Re τ<τ_Θ, |Im τ|<Θ}.
For Θ=3π (any Θ>2π would do) a bounded holomorphic function in this half-strip that satisfies the above bound for real
τ vanishes. So u=0.

> **The delicate step.** Part (b) for C^∞ horizons is appendix Proposition 3.2, proved in appendix §3.4 (a)–(e):
> resolvent bounds for L(p) on "good lines" Re p=τ' (Jensen's formula and Harnack's inequality for a determinant of
> bounded rank), the decay estimate (3.5), holomorphic extension of small solutions in Im τ by the analytic implicit
> function theorem, and a Phragmén–Lindelöf / harmonic-measure argument. The proof is written at the level of a
> detailed sketch, uses the standard facts listed in §6, and has been checked only by AI (the pilot review found the
> steps coherent, e.g. the exponent ¼ in (3.5) is what makes Θ>2π sufficient in (e), but did not verify every
> estimate). `verify/check_resolvent.py` gives numerical support for the resolvent bound (3.4) only (*numerical
> evidence*). If Proposition 3.2 failed, the Main Theorem would still hold for horizons that are real-analytic (in the
> coordinates (ρ,η) of §2).

**Step 4: the orbit space is a convex polygon.** (Appendix Lemma 2.2; in the run's write-up the same statement is also part (a)
of its Theorem 11, §8.) Let Q̄ be Q together with the horizon points. A priori the moment maps x are functions on the universal
covering Q̂ of Q̄ only, and |dx|² is defined on Q̄. Near every point of Q̄ the map x is a homeomorphism onto a
neighbourhood in a plane, a half-plane (axes, input Q2(ii)) or a convex sector with angle <π (fixed points, input
Q2(iii); horizon points, by the coordinates (ρ,η) and the proof of appendix Lemma 2.1). So the flat metric |dx|² makes Q̄ a length space that is locally isometric to convex planar sets.
It is complete: the end is simply connected, so x is single-valued on it, and a curve that runs in the end to a point q
has length ≥|x(q)|-const; so by assumptions 3 and 4 bounded sets are relatively compact.
In Q̂ two points p,q are joined by a shortest curve (Hopf-Rinow). As Q̂ is locally convex, x maps this curve to a
straight segment of the same length. So |x(p)-x(q)| is the distance: x is injective on Q̂ and its image 𝒫 is closed
and convex. A deck transformation shifts x by a constant c. Since 𝒫 has a vertex, c=0, so Q̂=Q̄ by injectivity.
*So x identifies Q̄ with a closed convex polygon 𝒫, the edges being the axes, the vertices the fixed points and the
horizon points.* g is a function on 𝒫, real-analytic in the interior, because E[g]=0 is an analytic elliptic equation;
and near an interior point of an edge g=½ξlog ξ+smooth, where ξ is the moment map of the normalised field that
vanishes there (input Q2(ii)).

**Step 5: 𝒫 is the quadrant and g=g_s.** Near the vertex 0, the component of Step 3, 𝒫 is the quadrant
{x_1,x_2≥0}. By convexity 𝒫 lies in this quadrant. By Step 3 and analyticity g=g_s (up to an affine function) in the
interior of 𝒫, as far as 1+sρ>0 (this set is convex, hence connected).
Suppose an edge of 𝒫 contains a point with x_1,x_2>0, 1+sρ>0. Near it second derivatives of g are unbounded, but those
of g_s are not: contradiction. So 𝒫⊃{x_1,x_2≥0, 1+sρ>0}.
*s<0:* by (4) and -3<T<3, R→0, i.e. f→∞, at points with x_1,x_2>0 and 0<ρ=(3-T)/(6|s|)<1/|s|, which are interior
points of 𝒫, where f is finite: contradiction. *s=0:* f^{-1}=ℓ²(3-T)/(24ρ)→0 for ρ→∞, while f→1: contradiction. So
s>0, 𝒫 is the quadrant and g=g_s.

**Step 6: the spacetime.** Both axes of the quadrant run to infinity, where the sections are S³. For an effective U(1)²
action on S³ the two normalised fields that vanish on the axes form a basis of the period lattice. So (m_1,m_2) is such
a basis, and M is the same ℝ×U(1)² space over the quadrant as the CCLP exterior; in particular the horizon section is
S³.
f is given by R. For ω=ω_idφ^i put J_i=G_ij∂^jλ₁+Ric_ij∂^jR. By (3) there is a function Λ with ∂^2Λ=J_1, ∂^1Λ=-J_2, and
the equation for dω (input Q2(i), LNO eq. (8)) becomes

    ∂^jω_i=(ℓ³/48)[ R∂^jP_i-(R²/4+λ₁)δ^j_i-Λε^j_i ] ,   ε^j_1=-G^{j2} ,  ε^j_2=G^{j1} .                              (8)

So g determines ω up to one constant in Λ and one in each ω_i. On the axis x_1=0 the field m_1 vanishes, so ω_1=0 and
P_1=-1 there; then (8) with i=1, j=2 gives ΛG^{22}=0, i.e. Λ=0. This and ω_i=0 on x_i=0 fix all constants. The Maxwell
field is determined by f, ω and h. So M is isometric to the CCLP exterior. ∎
((8) is appendix (7.4); `verify/check_setting.py` checks it against ω of CCLP.)

**Weakest points of the proof.** (i) It depends on hep-th/0611351 for the near-horizon classification (the domain D,
no ring or torus sections) and on arXiv:2208.00896 for the description of axes and horizons in symplectic coordinates
(inputs Q1, Q2). (ii) Step 3(b) is the only delicate analytic step; it is not needed if the horizon is assumed to be
analytic. (iii) ℰ has measure zero but is dense in D (§4). So the theorem holds for almost all parameters, but there is
no open set of parameters to all of which it applies.

## 4. The diagonal a=b, density of ℰ, and explicit pairs a≠b

**Theorem 3 (appendix §1, proof §7.1, §7.2).** For a=b the parameter is exceptional iff there are integers m≥1,k≥1 with

    [ Y(Y+2a) - (1+2a)m² ]² = (4/3)(1+2a) m² (Y-1)² ,     Y=m²-a k(k+1)                                           (2')

((2') is (2) with n renamed m.) For each a∈(0,1) there are at most finitely many such pairs ("resonances"). There is
none if a is transcendental, or if a is rational and 12(1+2a) is not the square of a rational number; so (a,a)∉ℰ and
the Main Theorem applies e.g. for a=b=1/2, 1/3, 1/4, 1/5. Among the rational a with denominator ≤1500 only 1/6, 1/96
and 1/361 are exceptional. The set ℰ_c of those a which have a resonance with a k²<m² is countable and dense in (0,1).
With m=1 it contains the numbers a_k, k≥2: a_2=1/6, a_3=0.0760582…, a_4=0.0441865…, …, where a_k is the smaller root of
3(K-2)²a²-(12K-16)a+8=0, K=k(k+1).

*Status:* computer-assisted proof. The equivalence with (2'), transcendental a, and the rational criterion are Step 2
above. The list for denominators ≤1500 is an exact computation (`verify/check_rational.py`, with the divisor
factorisation in the proof of appendix Lemma 7.1(a)). Density of ℰ_c is an elementary intermediate-value argument
(appendix §7.1, "Density"). Finiteness of the resonances for a given a uses the irreducibility of a plane curve
(`verify/check_resonance_curve.py`) and is **conditional on Siegel's theorem on integral points** (quoted, §6); for
a=1/6, for a=a_k with a_k irrational, and for k=17 it is replaced by an explicit elimination (appendix Lemma 7.1(a),
`verify/check_resonances_m1.py`). The Main Theorem itself does not use the finiteness.

**Density of ℰ in D (appendix Proposition 3.6(b), proof §3.7 Steps 1–4).** Every non-empty open subset of D meets ℰ_N
for all sufficiently large N. *Status:* proved (pencil and paper), with the identities of Step 3 there checked by
computer algebra (`verify/check_large_N.py`); checked only by AI. Not used in the proof of the Main Theorem.

**Explicit pairs a≠b (appendix Proposition 3.6(d), proof §3.7 Step 6).** (a,b)=¼m(e)²(1+e,1-e)∉ℰ for |e|≤1/200,
m(e)=(1/π)∫_0^π(1-e cos φ)^{-1/2}dφ. So the Main Theorem holds for these parameters, with a≠b if e≠0.
*Status:* computer-assisted proof, **with floating-point tail constants**: `verify/check_large_N.py` computes the series
in e to order e⁶ and the gap bounds (3.15) of the appendix in exact rational arithmetic, but the constants of the tail
estimate (Cauchy bound on |e|=1/20) are closed expressions evaluated in floating point, and three suprema over k in it
are checked on finite ranges of k. The final comparison has margins 0.0394<0.16 (n=1), 0.0198<0.0265 (n=2) and
0.0232<0.04 (n≥3). It is not a proof in interval arithmetic.

## 5. Non-CCLP solutions at a dense set of exceptional parameters

These two results show that ℰ cannot simply be removed from the Main Theorem by a better local argument: at these
parameters the smooth horizon does not determine the solution, and the global AdS5 condition has to be used.

**Theorem 4 (appendix §1, proof §7.3).** Let a=b∈ℰ_c. There is a two-parameter family g_{s,ε} of supersymmetric toric
solutions, given by a convergent series with polynomial coefficients in η, with an analytic horizon with S³ sections
and smooth axes, whose near-horizon geometry is that of CCLP with parameters (a,a), and which for ε≠0 is not isometric
to a CCLP solution near the horizon. (Scaling identifies (s,ε) with (λs,λ^mε), λ>0; so for s>0 the invariant parameter
is ε/s^m.)

**Theorem 8 (appendix §1, proof §8.1–§8.4).** Let a=b∈ℰ_c and s>0. For |ε|<ε₁(a,s) the solution g_{s,ε} of Theorem 4
extends to a complete exterior 0<ρ<∞: V is timelike, the axes are smooth, there are no closed causal curves, and the
only end besides the horizon is asymptotically *locally* AdS5 with boundary ℝ×S³. For ε≠0 it is not CCLP, f has no
constant limit at infinity, and the boundary metric is not conformally flat; so the boundary data are not those of
global AdS5. (No explicit value of ε₁ is given.)

*Status of both:* computer-assisted proofs, checked only by AI; the pilot review did not re-derive them. The
convergence proof (majorant series, appendix (7.3)) and the continuation to infinity (Proposition 8.2) are pencil and
paper; the regularity of the horizon (7.7), the comparison of invariants (7.8), (7.9), the first-order system (8.2)
(Lemma 8.1), the asymptotics (Proposition 8.3), the conformal-flatness criterion (Lemma 8.3a) and the causality check
use computer algebra (`verify/check_horizon_symbolic.py`, `check_horizon.py`, `check_notcclp.py`,
`check_twisted.py`, `check_fuchs.py`, `check_infinity.py`, `check_boundary.py`, `check_ctc.py`, `check_linear.py`);
`check_5d.py` checks with independent code, which uses only the five-dimensional metric and gauge potential, that the
residuals of the five-dimensional field equations decrease with the truncation order of the series. For general
a∈ℰ_c the choice of the resonance with the largest m uses the finiteness in Theorem 3, hence Siegel's theorem; for
a=a_k as in appendix Lemma 7.1 (e.g. a=1/6) it does not. These solutions are counterexamples only to local uniqueness
and to uniqueness with *locally* AdS5 asymptotics, not to the problem as posed.

## 6. Inputs from the literature (exact statements used) and standard facts

Equation, lemma and section numbers of LNO are those of its arXiv source (paperfinalv2.tex); those of KLR of its arXiv
source.

**Q1 (near-horizon classification; Kunduri, Lucietti, Reall, hep-th/0611351, Sec. 2, in particular Secs. 2.6–2.8, and
Sec. 3).** Consider a supersymmetric black hole of minimal gauged supergravity whose horizon has a compact cross-section
H, with two commuting rotational Killing fields m_1, m_2 that commute with the stationary Killing field and leave the
Maxwell field invariant. (KLR also use m_1^μm_2^νF_μν≡0, which they derive in their Sec. 2.1 from the asymptotically
AdS5 region; global AdS5 asymptotics are assumed here as well.) Then the near-horizon geometry is locally isometric to
that of the supersymmetric CCLP black hole; the covering space of H is S³ (H is S³ or a lens space, KLR Sec. 2.8 and its
footnote), and the Killing fields that vanish at the two ends of H are distinct. So there is no regular near-horizon geometry with
S¹×S² or T³ sections (the S¹×S² candidate of KLR Sec. 2.7 has a conical singularity). As quoted in LNO (proof of their Lemma 4): "cross-sections of any
component of the horizon must be topologically S³ (or quotients) and the geometry is locally isometric to that of the
CCLP black hole. In particular, the toric symmetry degenerates at two points on the sphere (the poles) where different
linear combinations of the axial Killing fields vanish." The parametrisation by (A²,B²)=(a,b) with 0<A²,B²<1 and
κ²(A²,B²)>0 is LNO Sec. 2.4, eqs. (52), (53) (explicit data (54)–(58); comparison with KLR in LNO App. C).
*Used for:* the domain D, the near-horizon potential g_NH, and that each horizon component is a corner where two axes
meet. Read by the agent (main statements) and, for this submission, the abstract, Sec. 2.1, 2.6–2.8 and 3 of the source.

**Q2 (Lucietti, Ntokos, Ovchinnikov, arXiv:2208.00896).**
- (i) Sec. 2.1, eqs. (1)–(9) (the local classification of Gauntlett–Gutowski, hep-th/0304064, in the conventions of
  Gutowski–Reall, hep-th/0401042): where V is timelike, g=-f²(dt+ω)²+f^{-1}h with h Kähler (1); the Maxwell field (2);
  f^{-1}=-ℓ²R/24 (3); dω=f^{-1}(G⁺+G⁻) (8) with G⁻ given by λ_1 (7); the base satisfies the PDE (9); conversely a Kähler
  metric satisfying (9) determines ω, the metric and the Maxwell field. Eq. (10): the rescaling of V (used for s<0).
- (ii) Lemma 1 (Sec. 2.3): for a solution that is timelike near an axis component on which v=v^im_i vanishes ((v^i)
  coprime integers), the axis is a straight line ℓ_v(x)=0 in symplectic coordinates, ℓ_v>0 away from it, and
  g=½ℓ_v log ℓ_v+g̃ with g̃ smooth at ℓ_v=0.
- (iii) Lemma 2 (Sec. 2.3): a fixed point where v and w vanish is the intersection point ℓ_v=ℓ_w=0, with
  g=½ℓ_v log ℓ_v+½ℓ_w log ℓ_w+g̃.
- (iv) Eq. (42) and Lemma 3 (Sec. 2.3): near a supersymmetric horizon the metric has the Gaussian null form (42) with
  data smooth at λ=0; a horizon component is a point in symplectic coordinates, x_i=λZ_i+O(λ²) (47) with smooth higher
  terms. Sec. 2.4: f=λΔ, ω_i=-h_i/(λΔ²), G_ij=λΔ(γ_ij+h_ih_j/Δ²) (50); the leading terms of x_i (62); the near-horizon
  symplectic potential (65). The run uses (65) only in the weaker form "g-g_NH is smooth in (ρ,η)" (Lemma 2.1; LNO state
  smoothness in x, which the run does not use).
- Not used: LNO's assumption that one symplectic chart covers all axes (Sec. 2.3, Lemma 4); Step 4 proves it.

**Standard facts quoted from memory, without a source that was opened** (appendix §2.4, §3.6, §7.1 and §3 above):
analytic perturbation theory; zero sets of real-analytic functions that do not vanish identically have measure zero;
smooth functions on [-1,1] are the smooth axisymmetric functions on S²; analytic regularity of solutions of analytic
elliptic equations; the Hopf-Rinow theorem for length spaces; effective U(1)² actions on S³; an ℝ×U(1)² space over a
contractible orbit space is determined by its isotropy data. For Proposition 3.2 in addition: Schauder theory of the
Dirichlet problem for strongly elliptic equations, the analytic implicit function theorem, the Phragmén-Lindelöf
principle, Jensen's formula, Harnack's inequality and the half-plane harmonic measure estimate. For Theorem 3
(finiteness) and Theorems 4, 8 for general a∈ℰ_c: Siegel's theorem on integral points of affine curves.

## 7. Relation to the literature

Uniqueness of the supersymmetric CCLP black hole was known under additional structure: Lucietti–Ovchinnikov
(arXiv:2105.08542) assume SU(2) symmetry and an analytic horizon; Lucietti–Ntokos–Ovchinnikov (arXiv:2208.00896) a base
of Calabi type and, for a=b, an analytic horizon; arXiv:2311.06124 (several charges) a separable base and, for a=b, an
analytic horizon; Ovchinnikov (arXiv:2612.21238) a conformal Killing-Yano 2-form on the base and, for a=b, an analytic
horizon, and says "Whether toric symmetry alone suffices for uniqueness remains open". The Main Theorem makes none of
these assumptions, at the price of the exceptional set ℰ. (Kunduri–Lucietti–Reall, hep-th/0611351, had asked for such a
result: "It is obviously desirable to [...] prove that the solution of [CCLP] is the only supersymmetric
asymptotically AdS black hole solution, even assuming two rotational symmetries.") LNO (Discussion) remark that for
supersymmetric black holes "with a smooth horizon the near-horizon geometry determines the full solution uniquely and
does not allow for more general conformal boundary metrics"; Theorems 4 and 8 show that this fails for general toric
solutions if a=b∈ℰ_c, while for (a,b)∉ℰ it remains true (Step 3). Supersymmetric black holes with a squashed S³ at
infinity were known (arXiv:1711.08292, 1711.10483, 1809.02149, 1903.00021); by LO their horizons are C¹ but not C².

*The mechanism has precedents (added at the pilot review's request).* The method, a formal expansion transverse to a
degenerate horizon, was used by C. Li and J. Lucietti (arXiv:1509.03469) for the vacuum Einstein equations at first
order. M. Kolanowski (arXiv:2111.00806) showed for the extremal Reissner–Nordström–(A)dS horizon of Einstein–Maxwell
theory that the first-order transverse deformations are spherically symmetric for generic charge but form a larger,
still finite-dimensional space for fine-tuned charges, which is the same generic-versus-resonant structure as ℰ here;
G. T. Horowitz, M. Kolanowski and J. E. Santos (arXiv:2210.02473) showed for four-dimensional extremal AdS black holes
that perturbations fall off like powers of the distance to the horizon with in general non-integer exponents, so that
almost all of them are not smooth at the horizon, which is the mechanism behind the C^k-but-not-C^∞ solutions of
Proposition 3.5 of the run's write-up (not claimed, §8), and remarked that supersymmetric solutions are special. Neither paper treats supersymmetric
solutions of five-dimensional gauged supergravity.

*Earlier Physics Commons submission (revised in round 1 of the audit).* Issue #6431 of the Physics Commons
repository (posted 2026-12-24 10:37 UTC, after this run had ended at 09:00 UTC, and accepted) is a separate,
independent solution of the same problem. We have read its issue text and its `proof.md`. We checked only two of its
formulas, with `verify/compare_issue6431.py` (added during preparation): its eq. (5.1), with α=n, L=k(k+1), A²=a, equals
6c(n,k;a) of (6) identically; and for a≠b the degrees and leading coefficients in η of its eq. (4.3) agree with
L_Nη^j for N=2,…,5, j=0,…,5. By its own statements (we have not checked its proofs) #6431 proves:
- for a=b and horizons smooth in (ρ,η) (its "Class II", which is what Lemma 2.1 gives here): the resonance set (5.2),
  which has the same index range n,k≥1 as (2) and so equals ℰ∩{a=b}; that outside it all jets are those of CCLP;
  local uniqueness for horizons analytic in Gaussian null coordinates; the sharp upper bound (16+√106)/75 for the
  resonant a with n=1 (its k=2); and a formal non-CCLP series at a=1/6 whose order-ρ³ term is not smooth in x (its eq. (5.6));
- for a≠b: that there is no exceptional set if the expansion of g-g_NH at the horizon has coefficients polynomial in
  η, in particular if g-g_NH is smooth in x (its "Class I", the form stated in LNO); and, if g-g_NH is real-analytic
  in x, local isometry with CCLP and, inside LNO's ansatz, no real-analytic non-CCLP black lenses or multi-black holes
  with an a≠b component. Smoothness in (ρ,η) is weaker than smoothness in x (appendix §2.3; #6431 §4);
- that for a=b the uniqueness theorems with SU(2) symmetry, a Calabi-type base or a separable base hold for C^∞
  horizons (its Theorem 1), and, by its Remark 3.3, also that of O26. The Corollary in §1 of the run's write-up (not
  claimed here, §8), for LO, LNO and O26, is contained in these statements;
- linear rigidity of the a=b black hole for all a, including the resonant ones (its Theorem 4). Theorem 5(a) of the
  run's write-up (not claimed here, §8) states linear rigidity of CCLP for all (a,b);
- it states that nonlinear global uniqueness for non-separable exteriors with Class II horizons remains open.

Within the claim of this submission, what is not in #6431 is: a≠b for horizons that are only smooth in (ρ,η),
at the price of the exceptional set ℰ; uniqueness near a non-exceptional horizon that is C^∞ but not analytic, through
Proposition 3.2, which is a detailed sketch (§3); the proof that one symplectic chart covers the orbit space (Step 4)
and the identification of the whole exterior with CCLP, including the period lattice, for any number and topology of
horizon components; for a=b the criterion for rational a, the statement on transcendental a and the list for
denominators ≤1500; and convergence of the non-CCLP series on the dense set ℰ_c, with complete exteriors that are
only locally AdS5 (Theorems 4, 8, checked only by AI). Local uniqueness near a non-exceptional analytic horizon with
a=b is in both works.

## 8. What is not claimed

The run's full write-up contains further results that are **not part of this submission's claim** and are not
included in this document. They were checked only by computer algebra and by runs of the same AI model (plus, for some,
a reading by the pilot review), and no human has checked them:

- Theorem 1(i) with Proposition 3.3 and Corollary 3.4 (every C^∞ horizon is analytic), and the Corollary in §1 (the a=b
  cases of the theorems of LO, LNO and O26 for C^∞ horizons; #6431 states this in its Theorem 1 and Remark 3.3, §7);
  Theorem 1(iii)–(v), Propositions 3.5 and 8.5 (horizons of finite differentiability); Proposition 3.6(a), (c);
- the extensions of Theorem 2 in the remarks of §4 of the write-up (V timelike only near one component; no
  asymptotically locally AdS5 black holes other than CCLP for (a,b)∉ℰ);
- Theorem 5 (linear rigidity and isolation of CCLP for all parameters; for a=b, #6431 states linear rigidity in its
  Theorem 4, §7), Theorem 6 (Calabi-type sector), Proposition 7 (variational structure);
- **Theorem 9** (global uniqueness at exceptional parameters with a maximal resonance), **Theorem 11** (convexity of
  the orbit space and reflection symmetry; its part (a) is Lemma 2.2, which *is* used in Step 4 above and is in the
  Appendix), **Theorem 12** (no rotational symmetry assumed), and **Theorem 13** (black holes with exactly one
  rotational symmetry and locally AdS5 asymptotics);
- Lemma 7.1(b), (c), Lemmas 7.2, 7.3, 8.4, 8.4a;
- **Numerical result 10** (numerical continuation at exceptional parameters, sign patterns at infinity, and a
  **conjecture** on a Stieltjes-type representation) and the other numerical observations of the write-up. These are
  *numerical evidence* at most; no result above uses them.

Uniqueness when all horizon components have parameters in ℰ (in particular a=b=1/6, and every exceptional a≠b) is
**not** claimed.

## 9. How this was checked

- **By the agent, during the run.** All identities used in the proofs above are checked by scripts in `verify/` (exact
  computer algebra or high-precision arithmetic): (5) symbolically for all a, b, N and every q (`check_main_symbolic.py`, about 1
  second) and independently in exact rational arithmetic (`check_linear.py`); (3) against the covariant equation LNO
  (9) and (8) against ω of CCLP (`check_setting.py`); D and 1/3<T<3 (`check_domain.py`); (6) (`check_exceptional.py`);
  Theorem 3 (`check_rational.py`, `check_resonance_curve.py`, `check_resonances_m1.py`); Proposition 3.6
  (`check_large_N.py`); (3.4) numerically (`check_resolvent.py`); Theorems 4 and 8 (§5).
- **Re-run for this submission.** `verify/verify.py` runs these 19 scripts of the run, unchanged, together with the
  pilot review's check below and the comparison with #6431. Run from an empty copy, with Python 3.12.16 and the versions
  of `verify/requirements.txt` (both in the pinned environment and in a fresh virtual environment), all 21 scripts
  pass; the full output is `check_output.txt` (83 s wall clock, 5 scripts at a time). The run itself had not re-run its
  full suite after its last change (log.md, closing note at 08:59:44 UTC); during preparation the full suite of the run
  was re-run as well and passed.
- **Same-model referees during the run (not independent).** Thirteen referee passes by separate runs of the same model,
  with their own code, read parts of the text (referees A–M in log.md); two of them (G and K) read `main_theorem.md`,
  the basis of §§1–3 here, line by line. They found gaps and some false secondary sentences, which were corrected, and
  no error in a theorem. According to the run's write-up, the corrections after the last two reports were not
  refereed.
- **Pilot review (a separate AI review after the run).** It recomputed the covariant operator
  ∇²(½∇²R+⅔R_abR^ab−⅓R²)+∇^a(R_ab∇^bR) directly from the four-dimensional toric metric, without the toric formula (3),
  and confirmed E[g_s]=0 and (5) for N=2,3,4 at three parameter pairs, including the kernel of L_2 at a=b=1/6
  (`verify/review_cov_check.py`, output in `check_output.txt`: |E[g_s]| below 3·10^{-52}, ratio 1.0 to 15 digits); it checked each step of the proof of §3 and found no gap; it checked the quotations from LO, LNO,
  O26 and KLR in their sources; and it asked for the corrections listed in §10. It did not re-derive Proposition 3.2 in
  full, nor Theorems 4 and 8.
- **Preparation of this submission** (further Claude Code agents, Claude Opus 5.5): trimming to the claim, the
  corrections of §10, opening the two added references, the comparison with #6431, and the re-run. An independent
  audit by another agent (Claude Opus 5.5) re-derived (5) and E[g_s]=0 from the covariant equation with its own code,
  re-ran the full suite, and asked for a more accurate comparison with #6431 (now in §7).
- **No human has read the proofs.**

## 10. Changes made in preparing this submission

- Restricted the claim to the Main Theorem with ℰ, Theorem 3, Proposition 3.6(b),(d) and Theorems 4, 8; everything
  else is listed in §8.
- §0, §3 (box), §4: the status of each result, the dependence on Proposition 3.2, Siegel's theorem and the floating-point
  tail constants of Proposition 3.6(d) are stated explicitly; §6 gives the exact statements of the quoted inputs, with
  equation and lemma numbers.
- §7: added arXiv:2111.00806 and arXiv:2210.02473 (both opened) and the comparison with Physics Commons issue #6431
  (rewritten after the first round of the audit; the check of its eq. (4.3) in `verify/compare_issue6431.py` was added
  then).
- The Appendix replaces the run's full write-up: it keeps, verbatim, only the parts that the claimed results use.
  The pilot review's corrections to the write-up concerned, apart from the two citations (§7), the floating-point
  constants (§4) and the re-run (§9), only text that is not included.
- No statement, hypothesis or formula of the Main Theorem or of Theorems 3, 4, 8 was changed; no new mathematics was
  added. Added during preparation are only `verify/verify.py` (adapted from the run's driver script, with fewer scripts),
  `verify/compare_issue6431.py` and the pilot review's script `verify/review_cov_check.py` (unchanged).

---

# Appendix: the parts of the run's write-up that the claimed results use

> **Note added during preparation of this submission.** Everything below is copied verbatim from the run's full
> write-up (`solution.md`), with its original section, theorem, lemma and equation numbers, so that log.md and the
> references above still match. "[…]" marks text that was left out because it serves only results that are not
> claimed (§8); omitted sections are named in brackets. Nothing else was changed. `check_….py` refers to `verify/`.
> Status labels of the write-up: **[P]** proved there (algebra checked by computer algebra), **[N]** numerically
> supported, **[O]** open; for the status of the claimed results see §0.

*Physics Commons PC-003465. Partial result. Status labels: **[P]** proved here (algebra checked by computer algebra), **[N]** numerically supported, **[O]** open.*

Notation for the sources: **LNO** = Lucietti, Ntokos, Ovchinnikov, arXiv:2208.00896; **LO** = Lucietti, Ovchinnikov, arXiv:2105.08542;
**O26** = Ovchinnikov, arXiv:2612.21238; **KLR** = Kunduri, Lucietti, Reall, hep-th/0611351; **CCLP** = Chong, Cvetic, Lu, Pope, hep-th/0506029.

---

## 1. Results

Let `a=A^2`, `b=B^2` be the two parameters of the near-horizon geometry of a horizon component (KLR; LNO eqs. (kappa2), (kappa-constraint)); they are determined up to the exchange (a,b)→(b,a), η→-η, under which D and ℰ below are invariant. Let
`D={0<a,b<1, κ²(a,b)>0}`, `κ²=-9a²b²+6ab(a+b+1)²-(a+b+1)³(a+b-1/3)`, the allowed domain, and

    G(η)=(1-η²)((1+η)a+(1-η)b)/2 ,   T(η)=1-G''(η)=1+a+b+3(a-b)η ,   𝒜 = d/dη G d/dη   on  -1≤η≤1 .

For an integer N≥2 put n=N-1, Y=n²+𝒜 and

    L_N = ½[ Y² - (d/dη)GG''(d/dη) - n² ]² - (2/3) n² (Y-1) T (Y-1) .                                        (1.1)

`L_N` is a symmetric elliptic 8th-order operator on the 2-sphere (acting on axisymmetric functions). `L_2` annihilates constants.
**Exceptional set:** `ℰ = ∪_N ℰ_N ⊂ D`, `ℰ_N={ker L_N≠0}` for N≥3, `ℰ_2={L_2 q=0 for some non-constant q}`.

**Theorem 1 (solutions near a smooth horizon) [P].** Each ℰ_N is closed and nowhere dense in D, locally a finite union of points and real-analytic arcs, so ℰ has measure zero; but ℰ is dense in D (Proposition 3.6). Let a supersymmetric toric solution be timelike on a
neighbourhood outside a smooth (C^∞) horizon component with compact cross-section and parameters (a,b)∈D.
[…]
(ii) *(a,b)∉ℰ:* near the component the solution is locally isometric to the CCLP black hole with the same (a,b), or to its near-horizon geometry, or to the region just behind the CCLP horizon.
[…]
("Locally" allows for finite quotients of the sections, S³/Γ.) *No separability, no Calabi type, no conformal Killing-Yano form, no analyticity and no global assumption is used.*


**Theorem 2 (global uniqueness for generic parameters) [P].** Let the exterior be regular in the sense of §2.4 (smooth compact horizon components of any
number and topology, smooth axes, global AdS5 asymptotics). If at least one horizon component has (a,b)∉ℰ, the exterior is isometric to that of a CCLP black hole. In particular the horizon is connected and is an S³:
supersymmetric toric black lenses and multi-black holes in AdS5 with C^∞ horizons can exist only if *every* horizon component has exceptional parameters. (Explicit parameters with (a,b)∉ℰ: a=b=1/2, 1/3, 1/4, 1/5, see Theorem 3; with a≠b (a,b)=¼m(e)²(1+e,1-e), 0<|e|≤1/200, m(e)=(1/π)∫_0^π(1-e cos φ)^{-1/2}dφ, Proposition 3.6(d).) […]

**Theorem 3 (the exceptional set for a=b) [P].** For a=b the parameter is exceptional iff there are integers m≥1,k≥1 with

    [ Y(Y+2a) - (1+2a)m² ]² = (4/3)(1+2a) m² (Y-1)² ,     Y=m²-a k(k+1) .                                         (1.2)

For each a∈(0,1) there are at most finitely many such pairs ("resonances"). There is none if a is transcendental, or *if a is rational and 12(1+2a) is not the square of a rational number*; so (a,a)∉ℰ and Theorem 2 applies e.g. for a=b=1/2, 1/3, 1/4, 1/5. Among the rational a with denominator ≤1500 only 1/6, 1/96 and 1/361 are exceptional. The set ℰ_c of those a which have a resonance with a k²<m² is countable and dense in (0,1). With m=1 it contains the numbers a_k, k≥2: a_2=1/6, a_3=0.0760582…, a_4=0.0441865…, …, where a_k is the smaller root of 3(K-2)²a²-(12K-16)a+8=0, K=k(k+1).

**Theorem 4 (local uniqueness fails on a dense set of parameters) [P].** Let a=b∈ℰ_c. There is a two-parameter family g_{s,ε} of supersymmetric toric solutions, given by a convergent series with polynomial coefficients in η,
with an analytic horizon with S³ sections and smooth axes, whose near-horizon geometry is that of CCLP with parameters (a,a), and which for ε≠0 is not isometric to a CCLP solution near the horizon. (Scaling identifies (s,ε) with (λs,λ^mε), λ>0; so for s>0 the invariant parameter is ε/s^m.)
So LNO's local classification ("no global assumptions are required") does not extend from Calabi type to toric symmetry: a uniqueness proof *must* use the asymptotics (or exclude ℰ).
[…]
**Theorem 8 (non-CCLP black holes with analytic horizon) [P].** Let a=b∈ℰ_c and s>0. For |ε|<ε₁(a,s) the solution g_{s,ε} of Theorem 4 extends to a complete exterior 0<ρ<∞: V is timelike, the axes are smooth, there are no closed causal curves,
and the only end besides the horizon is asymptotically *locally* AdS5 with boundary R×S³. For ε≠0 it is not CCLP, f has no constant limit at infinity, and the boundary metric is not conformally flat; so the boundary data are not those of global AdS5 (§8.4, Lemma 8.3a).
[…]

---

## 2. Setting

### 2.1 The equation
We use the conventions of LNO, Sec. 2 (ℓ is the AdS radius). Where V is timelike the solution is `-f²(dt+ω)²+f^{-1}h` with a toric Kähler base

    h = G^{ij}dx_i dx_j + G_ij dφ^i dφ^j ,   G^{ij}=∂^i∂^j g ,   ∂^i=∂/∂x_i ,

where x_i are the moment maps of the U(1)² generators m_i=∂_{φ^i} and g(x) is the symplectic potential. With `P_i=-½∂^jG_ij`, `R=2∂^iP_i=-∂^i∂^jG_ij`, `Ric_ij=G_jk∂^kP_i`, `λ₁=½∂^i(G_ij∂^jR)-(8/3)det(∂^iP_j)`,
one has f^{-1}=-ℓ²R/24, and locally h is the base of a supersymmetric solution with f>0 if and only if R<0 and (LNO eq. (PDE), written in toric form; `check_setting.py` compares the two)

    E[g] := ∂^i[ G_ij ∂^jλ₁ + Ric_ij ∂^jR ] = 0 .                                                             (2.1)

This is an 8th-order quasilinear equation for g. It is elliptic where G^{ij}>0 (principal part ½(G_ij∂^i∂^j)⁴), covariant under affine changes of x, invariant under g→g+affine, and homogeneous under g→cg.

### 2.2 Adapted coordinates
Let the horizon component sit at x=0, let m_1, m_2 be the 2π-periodic fields that vanish on the two adjacent axis components (for a quotient of S³ they need not form a Z-basis; this does not matter below). Define

    ρ=(a x_1+b x_2)/2 ,  η=(b x_2-a x_1)/(b x_2+a x_1) ,   x_1=ρ(1-η)/a , x_2=ρ(1+η)/b ,  t=log ρ .                 (2.2)

In the linear coordinates X_1=ρ, X_2=ρη the near-horizon potential of LNO (eq. (NHpot)) and the CCLP potential are, up to affine terms,

    g_NH = ρ log ρ + ρ ĝ(η) ,    g_s = ρ log ρ - (ρ+1/s) log(1+sρ) + ρ ĝ(η) ,     ĝ''=1/G ,                          (2.3)
    h|orbit space = (ρ/F)dρ² + (ρ/G)dη² ,   F=ρ²+sρ³   (s=0: near-horizon) ,   -R/24=(6sρ+3-T(η))/(24ρ) .             (2.4)

s>0 is CCLP (s scales with the normalisation of V; f→1 at infinity means s=4/ℓ²), s=0 its near-horizon geometry. s<0 is the region behind the CCLP horizon (map ρ→-ρ, (f,h)→(-f,-h), LNO eq. (time-resc)). `check_linear.py` verifies E[g_s]=0 exactly. In terms of x, up to affine functions,

    g_s = ½x_1log x_1+½x_2log x_2-½(x_1+x_2)log(x_1+x_2) + ρlog ρ-(ρ+1/s)log(1+sρ) ,   ρ=(ax_1+bx_2)/2 .                    (2.5)

On D: |a-b|<1/3 and 1/3<T<3 [`check_domain.py`]. (At fixed σ=a+b, κ² decreases if |a-b| grows. It is negative for |a-b|=1/3, σ>1/3, and equal to -(σ-2)²(σ+1)²/9<0 where max T=1+σ+3|a-b|=3; and min T=1+σ-3|a-b|>1-2|a-b|.) D is connected: at fixed a+b, κ² increases with ab, so every point is joined to the diagonal, where κ²=(1-a)³(3a+1)/3>0.

### 2.3 Regularity at the horizon
**Lemma 2.1 [P].** Let the horizon component be C^∞. Then, after subtracting an affine function, `w:=g-g_NH=ρ²W₂(ρ,η)` with W₂∈C^∞([0,ρ₀)×[-1,1]).

*Proof.* In Gaussian null coordinates (v,λ,y) LNO show f=λΔ, G_ij=λΔ(γ_ij+h_ih_j/Δ²), with Δ,h_i,γ_ij smooth and U(1)²-invariant, i.e. smooth functions of (λ,η̂)∈[0,λ₀)×[-1,1]. These are exact statements, from the invariants V·V, V·m_i, m_i·m_j.
The moment maps are smooth functions of (λ,η̂), x_1 vanishes on the axis η̂=1 and x_2 on η̂=-1 for all λ, so x_1=λ(1-η̂)ξ_1, x_2=λ(1+η̂)ξ_2 with ξ_i smooth, and ξ_1=ℓκ/(4aΔ₂), ξ_2=ℓκ/(4bΔ₂) at λ=0 (LNO eq. (xi-NH-expl)).
Hence ρ=λ r(λ,η̂), r>0, η=η̂+O(λ), and (λ,η̂)→(ρ,η) is a diffeomorphism near λ=0 which maps η̂=±1 to η=±1.
Consequently G_ij=ρ·(smooth in (ρ,η)). Near η=1: G_11 and G_12 vanish on x_1=0, and absence of conical singularities means G_11/(2x_1)→1 on x_1=0 (LNO Lemma lem:axis) for every ρ>0, hence for ρ=0 by continuity. So G_11=2x_1(1+(1-η)·smooth), G_12=ρ(1-η)·smooth, G_22=ρ·(smooth, positive).
Therefore G^{11}=(G_11-G_12²/G_22)^{-1}=1/(2x_1)+ρ^{-1}·smooth, G^{12}=ρ^{-1}·smooth, G^{22}=ρ^{-1}·smooth, and the same holds for g_NH. Similarly at η=-1. The leading coefficients at ρ=0 agree (same near-horizon geometry), so
∂^i∂^j w is a smooth function H^{ij}(ρ,η) on [0,ρ₀)×[-1,1]. Thus ∂^iw has a limit at x=0; subtract the affine function so that w and ∂w vanish there. With x_i=ρξ_i(η), w=ρ²∫₀¹(1-τ)ξ_iξ_jH^{ij}(τρ,η)dτ. ∎

(LNO state that the O(1) terms are smooth in (x_1,x_2). Horizon smoothness gives smoothness in (ρ,η), which is weaker: ρ²q(η) is allowed for every smooth q, while smoothness in x would allow only polynomials q of degree ≤2. We use only the weaker property.)

### 2.4 Regular exterior
"Regular toric supersymmetric AdS5 black hole" means a supersymmetric solution with an effective action of R×U(1)² by isometries, where R is the flow of the supersymmetric Killing field V and U(1)² preserves V, such that:

- (R1) V is timelike in the exterior M, and the orbit space Q=M/(R×U(1)²) is a connected 2-manifold with boundary (axes) and corners (fixed points);
- (R2) there are finitely many horizon components with compact cross-sections; metric and Maxwell field are C^∞ up to and including the horizon;
- (R3) there is one end, asymptotic to global AdS5: the conformal boundary is R×S³ with the round metric, and V tends to the standard supersymmetric Killing field, so f→1 and |x|→∞;
- (R4) Q is the union of a compact set, punctured neighbourhoods of the horizon points and the asymptotic end.

As usual (R3) includes that the fields have asymptotic (Fefferman-Graham) expansions in powers of a radial coordinate and its logarithm which can be differentiated term by term. […]
[…]
(The Maxwell field need not be assumed to be invariant under U(1)². V and the metric determine f, ω and h. As R≠0, h is not hyper-Kähler, so its Kähler form is, up to a constant factor, its only parallel anti-self-dual 2-form and is preserved by the connected group U(1)²; and the Maxwell field is an expression in f, ω, h and the Kähler form, LNO eq. (maxwell).)
These are the usual assumptions. LNO assume in addition that one symplectic chart covers all axes, and write: "We expect that it is possible to show that symplectic coordinates give a global chart" on the orbit space, "although this would presumably require making certain global assumptions". Here is a proof:

**Lemma 2.2 (the orbit space is a convex polygon) [P].** *Let Q̄ be Q together with one point for each horizon component. The moment maps x_i, which are a priori defined only on the universal covering, are functions on Q̄, and x is a homeomorphism of Q̄ onto a closed, unbounded convex polygon 𝒫⊂R². Its edges are the images of the axes, its vertices those of the fixed points and of the horizon components. In particular Q is simply connected.
Let m̃_1, m̃_2 be the normalised fields that vanish on the two unbounded edges and x̃_1, x̃_2 their moment maps, x̃_i=0 on the edge of m̃_i and x̃_i≥0 on 𝒫. Then 𝒫⊂{x̃_1,x̃_2≥0}, and (m̃_1,m̃_2) is a basis of the period lattice. For any other edge the normalised field that vanishes on it, with the sign for which its moment map is non-negative on 𝒫 if it is 0 on the edge, is μm̃_1+νm̃_2 with integers μ,ν≥1.*

*Proof.* Every point of Q̄ has a neighbourhood which x maps homeomorphically onto a neighbourhood in a disc, in a half-disc (ordinary axis points, LNO Lemma lem:axis) or in a convex sector of angle <π (fixed points; horizon components by (2.2) and the proof of Lemma 2.1). So |dx|² defines a flat length metric on Q̄, for which Q̄ is locally isometric to convex sets of the plane. Q̄ is complete: x is single-valued on the end, which is simply connected, so a curve from a point q_0 of the end to a point q of the end has at least the length |x(q)-x(q_0)|, and this tends to ∞ if q tends to infinity; so by (R4) bounded sets are relatively compact.
Let Q̂ be the universal covering of Q̄. It is complete and locally compact, so any two points p≠q of Q̂ are joined by a shortest curve (Hopf-Rinow theorem for length spaces; quoted). As Q̂ is locally isometric to convex sets, this curve is locally, hence globally, mapped by x to a straight segment of the same length. So |x(p)-x(q)| is the distance of p and q: x is injective on Q̂, and its image is convex and closed.
A deck transformation τ satisfies x∘τ=x+c with a constant c, and c≠0 if τ≠1, because x is injective. The image has a vertex X_0 (there is a horizon component). With X_0 it contains X_0±c, so X_0 would not be a vertex. Hence there is no τ≠1, Q̂=Q̄, and the first part is proved.
Two axes run to infinity, where the sections are S³, so (m̃_1,m̃_2) is a basis of the period lattice. The edge of m̃_i lies on a supporting line of 𝒫, so x̃_i≥0 on 𝒫. The directions d_1, d_2 of the unbounded edges satisfy x̃_1(d_1)=0, x̃_2(d_1)>0, x̃_2(d_2)=0, x̃_1(d_2)>0, and 𝒫+λd_1+λ'd_2⊂𝒫 for λ,λ'≥0. If μm̃_1+νm̃_2 vanishes on another edge and its moment map is bounded below on 𝒫, then μ,ν≥0. If ν=0, then μ=1, and this edge would have the same inward normal as that of m̃_1; two edges of a convex polygon cannot. So ν≥1, and in the same way μ≥1. ∎

(Of (R3) the lemma uses only that |x|→∞ and that the sections at infinity are S³; the first part needs only |x|→∞. With it the general form of the singular part of g in LNO, Theorem thm:gensymp, holds for every regular exterior, with a remainder that is smooth in x away from the horizon points and smooth in (ρ,η), but in general not in x, at these points; compare the end of §2.3. The method, a flat metric and shortest curves, is the usual one for convexity theorems for moment maps.)
[…]

---


## 3. Proof of Theorem 1

Write g=g_NH+w, w=ρW(t,η), and 𝓔[g]:=ρ³E[g]. By homogeneity and affine invariance of E, 𝓔[g_NH+ρW]=:F(W) contains no explicit t and only derivatives of W: it is an *autonomous* analytic nonlinear operator, F(0)=0.
Functions of (t,η) that are smooth up to η=±1 are the same as smooth U(1)²-invariant functions on R×S³, or smooth axisymmetric functions on R×S²=R×S³/U(1); the linearisation of E at a Kähler metric that is smooth on the axes is a smooth elliptic 8th-order operator on R×S²
(up to sign it is the linearisation in the Kähler potential of the 4D scalar in (2.1), acting on invariant functions, plus, where E≠0, the first-order term h(∇E,∇δg), which comes from keeping x fixed). ‖·‖ is the norm of 𝓗=L²([-1,1],dη) or L²(dt dη).

### 3.1 The linearised operator
**Lemma 3.1 [P, CAS].** `F'(0)W = L(∂_t)W`, `L(∂_t)=½𝒳₀²-(2/3)(𝒴₀-1)∂_t T ∂_t(𝒴₀-1)`, `𝒴₀=∂_t²+𝒜`, `𝒳₀=𝒴₀²-∂_ηGG''∂_η-∂_t²`. So on W=ρ^{N-1}q(η) (w=ρ^N q) it is ρ^{N-1}L_Nq with (1.1).
(This is the case s=0 of (5.1). `check_main_symbolic.py` proves both formulas symbolically from (2.1), for all a, b, s, N and arbitrary functions W, q; `check_linear.py` is independent code that verifies them in exact rational arithmetic at random points.)
For t-compactly supported (or decaying) W,

    ∬ W L(∂_t)W dtdη = ∬ { ½(𝒳₀W)² + (2/3) T (∂_t(𝒴₀-1)W)² } dtdη ,   T>0 .                                    (3.1)

### 3.2 The exceptional set
𝒜=div(Δ∇·) on S² for axisymmetric functions, with Δ=((1+η)a+(1-η)b)/2>0, and ∂_ηGG''∂_η=div(ΔG''∇·). So L_N is a symmetric elliptic operator with smooth coefficients on S², self-adjoint on H⁸ with compact resolvent, and depends analytically on (a,b)∈D. […]
Near any point of D, ℰ_N is the zero set of a real-analytic function (the determinant of L_N on the sum of the eigenspaces with small eigenvalue; for N=2 take the orthogonal complement of the constants). If this function vanished identically near one point, ker L_N≠0 would hold on an open and closed subset of the connected set D, hence everywhere.
But for a=b, with q=P_k(η), K=k(k+1), M=n², 𝒜P_k=-aK P_k, the eigenvalue of L_N is

    c(n,k;a)=½[Y(Y-1)-(1+2a)aK]² - (2/3)(1+2a)(Y-1)²M ,  Y=M-aK ,                                                 (3.2)

which is a polynomial in a, not identically zero: for M≥4 its value at a=0 is M(M-1)²(3M-4)/6>0, and for M=1, k≥1, c=a²K²[½(2+2a-aK)²-(2/3)(1+2a)] with bracket 4/3 at a=0. The union over k of the zeros is countable, so L_N is injective for most a (on constants^⊥ if N=2). Hence every ℰ_N is a proper analytic subset: closed, nowhere dense, of measure zero. Locally it is a finite union of points and real-analytic arcs, like the zero set of every real-analytic function of two variables that does not vanish identically. ∎

### 3.3 Formal solutions
By Lemma 2.1, w has a Taylor expansion w~Σ_{N≥2}ρ^Nq_N(η) with q_N∈C^∞[-1,1]. The coefficient of ρ^{N-1} in F(W)=0 is

    L_N q_N + F_N(q_2,…,q_{N-1}) = 0 ,   F_2=0 .                                                                      (3.3)

If two solutions W₀, W₁ have the same Taylor coefficients, `u:=W₁-W₀` vanishes to infinite order at ρ=0: all derivatives of u are O(e^{jt}) as t→-∞ for every j, uniformly in η.
For analytic horizons (W analytic in ρ at ρ=0) this gives u=0. In the C^∞ case we need strong unique continuation from the horizon:

**Proposition 3.2 [P].** Let (a,b)∈D be arbitrary and let W₀,W₁∈ρC^∞([0,ρ₀)×[-1,1]) be two solutions of F(W)=0 with the same Taylor coefficients at ρ=0. Then W₀=W₁ near ρ=0.

### 3.4 Proof of Proposition 3.2
**(a) Equation for u.** 0=F(W₁)-F(W₀)=𝓛u with 𝓛=∫₀¹F'(W₀+τu)dτ=L(∂_t)+e^tB, where B is an 8th-order operator whose coefficients are bounded with all derivatives on (-∞,t₀]×S², because W₀+τu=O(e^t) with all derivatives.

**(b) Resolvent on good lines.** Let L(p) be L with ∂_t→p∈C, Re p=τ≥1, Im p=y, Λ=|p|, Y=p²+𝒜; everything acts on axisymmetric functions. *Claim: there is C such that for all large τ there is τ'∈[τ,τ+1] with*

    ‖(Λ²-𝒜)⁴ v‖ ≤ C τ'⁴ ‖L(p)v‖   for all axisymmetric v and all p with Re p=τ' .                                     (3.4)

Let λ≥0 run through the spectrum of -𝒜. Elementary estimates: |p²-λ|≥c|y|Λ, and |p²-λ|≥(3/4)λ for λ≥4Λ². Hence (Λ²+λ)^{1/2}/|p²-λ|≤C/|y| for |y|≥1.
Call an operator Σp^iC_{j-i}, C_i a differential operator of order i on S² with smooth coefficients, "of order j". Then ‖K_jY^{-j}‖≤C|y|^{-j} for K_j of order j. Commuting Y to the right (each commutator with Y costs one order) L(p)=½Y⁴+K_2Y²+K_3Y+K_4 with K_j of order j. So

  (i) L(p)Y^{-4}=½+O(|y|^{-2}); for |y|≥H, H fixed and large, L(p)=(½+K')Y⁴ with ‖K'‖≤1/4, and ‖(Λ²-𝒜)⁴Y^{-4}‖≤C(1+Λ/|y|)⁴≤C'τ⁴ gives (3.4) for |y|≥H.

  (ii) |y|≤H. Fix p₀=τ+i(2H+1), Y₀=p₀²+𝒜, and let |p-p₀|≤R, R fixed. Since |p²-p₀²|≤C_Rτ and ‖Y₀^{-1}‖≤C/τ, L(p)Y₀^{-4}=½+K(p), K polynomial in p and ‖K(p)‖≤C uniformly in τ. Let Π be the spectral projection of -𝒜 onto |λ-τ²|≤M₀τ.
  On its complement |p₀²-λ|≥(M₀-C)τ, so ‖K(p)(1-Π)‖≤C/M₀≤1/4 for M₀ large. The rank of Π (on axisymmetric functions) is bounded independently of τ: with θ=∫dη/√G and u=G^{-1/4}v, -𝒜 becomes -∂_θ²+q(θ) on (0,J), and q differs by a bounded function from the potential obtained in the same way from the Legendre operator scaled to the interval (0,J). So λ_i=(π/J)²i(i+1)+O(1).
  Now ½+K=(½+K(1-Π))(1+Φ(p)Π), Φ=(½+K(1-Π))^{-1}K, which is invertible iff d(p)=det(1+ΠΦΠ)|_{RanΠ}≠0, with norm of the inverse bounded in terms of |d|^{-1}. d is holomorphic, |d|≤C, and |d(p₀)|≥c>0 because (i) applies at p₀.
  By Jensen's formula the number of zeros p_j of d in a slightly smaller disc is at most n₀, independent of τ; dividing by the Blaschke factors and applying Harnack's inequality to log|·| gives |d(p)|≥c'Π_j|p-p_j|. So |d|≥c''>0 for |y|≤H on every line Re p=τ' with |τ'-Re p_j|≥1/(4n₀) for all j, and there is such a τ'∈[τ,τ+1].
  There ‖Y₀⁴v‖≤C‖L(p)v‖ and ‖(Λ²-𝒜)⁴Y₀^{-4}‖≤Cτ⁴. This is (3.4). ∎

By Fourier transform in t, |||v|||:=‖(τ'²-∂_t²-𝒜)⁴v‖≤Cτ'⁴‖L(∂_t+τ')v‖ for v∈H⁸(R×S²).

**(c) First decay estimate.** Let χ_T(t)=χ(t-T), χ=1 for t≤-1, χ=0 for t≥0, and v=e^{-τ't}χ_Tu. Then L(∂_t+τ')v=-e^tB(∂_t+τ')v+(terms supported in T-1≤t≤T, of norm ≤Ce^{-τ'(T-1)}). The first term is ≤C₁e^T|||v|||. If C C₁τ'⁴e^T≤½ it can be absorbed: |||v|||≤C τ'⁴e^{-τ'(T-1)}, so ‖u‖_{L²(T-4<t<T-3)}≤Cτ'⁴e^{-2τ'}.
Take τ=c₀e^{-T/4} with c₀ small. With interior elliptic estimates,

    |u(t,η)| ≤ C exp(-c e^{-t/4})   (t→-∞) .                                                                           (3.5)

**(d) Holomorphic extension to wide strips.** *Let W be W₀ or W₁. For every Θ>0 there is T_Θ such that W extends to a bounded holomorphic function of t in {Re t<T_Θ, |Im t|<Θ} with values in C(S²).*
Let W be a (complex) solution of F(W)=0 on I=[t₀-1,t₀+1] with small C^{8,α} norm. Let χ∈C_c^∞(-1,1), χ=1 near 0, θ_σ(t)=t+σχ(t-t₀) and F_σ(V):=F(V∘θ_σ^{-1})∘θ_σ. The map F: C^{8,α}→C^{0,α} is analytic near 0: near an axis put x_1=|u|²/2, u∈R²; for an invariant function w, w_{x_1x_1}u_iu_j=∂_{u_i}∂_{u_j}w-δ_ijw_{x_1} and w_{x_1}=|u|^{-1}∂_{|u|}w, so in smooth coordinates the Kähler metric is C^{6,α} and analytic in w, and 𝓔 contains at most six derivatives of it.
The coefficients of F_σ are analytic in σ for |σ|sup|χ'|<1, F_σ(0)=0, and for real σ V=W∘θ_σ solves F_σ(V)=0 and agrees with W near the ends of I.
Consider (σ,z)↦F_σ(W+z), z∈X={z∈C^{8,α}(I×S²): ∂_t^jz=0 at the ends, j≤3}. At σ=0,W=0 its z-derivative is L(∂_t):X→C^{0,α}, the Dirichlet problem for a symmetric strongly elliptic operator, of index 0. It is injective: by (3.1) L(∂_t)z=0 gives ∂_t(𝒴₀-1)z=0; (𝒴₀-1)z vanishes at the ends, so (𝒴₀-1)z=0, and multiplying by z, ∬(z_t²+Gz_η²+z²)=0.
So by the analytic implicit function theorem there are δ,σ₀,C₂ (independent of t₀) such that for ‖W‖≤δ there is a unique small solution z(σ), analytic in |σ|<σ₀, ‖z(σ)‖≤C₂‖W‖. For real σ it equals W∘θ_σ-W. Hence W(t₀+σ,·)=(W+z(σ))(t₀,·) extends to |σ|<σ₀.
The extension solves F=0, and its restriction to the lines Im t=const is again a small solution, so the step can be repeated, starting from Im t=±σ₀/2, etc. (The norm on an interval of length 2 is controlled by those near finitely many points t₀, with constants independent of t₀ because F is autonomous.) After J=O(Θ/σ₀) steps the norm has grown at most by (C(1+C₂))^J and the t-range has shrunk by J. Since W=O(e^t), everything stays below δ for Re t<T_Θ. So u=W₁-W₀ extends.

**(e) Conclusion.** Take Θ=3π and ζ=exp(-(t-T_Θ)/6), which maps the half-strip to {Re ζ>0,|ζ|>1}. ψ(ζ)=u(t(ζ),η) is bounded and holomorphic there, and by (3.5) |ψ(ζ)|≤C exp(-c'ζ^{3/2}) for real ζ>1. log|ψ| is subharmonic; the harmonic measure of [R,2R] in the slit half-plane domain, seen from a fixed real ζ₁, is ≥c₁/R. So log|ψ(ζ₁)|≤log C-c₂R^{3/2-1}→-∞, i.e. ψ(ζ₁)=0. Hence u=0. ∎


[…] (§3.5 omitted)

### 3.6 Proof of Theorem 1
[…] f, ω and A follow from g (LNO Sec. 2; the remaining constants are fixed by regularity on the axes, see §7.3). Only the period lattice of the U(1)² is not fixed by g near the horizon; it contains the lattice of m_1, m_2 with finite index. This is the meaning of "locally isometric".
(ii) Let (a,b)∉ℰ. Then L_2q_2=0 gives q_2=const=:-s/2, and by (3.3) all q_N (N≥3) are uniquely determined. g_s solves the same equation with q_2=-s/2. So g and g_s have the same Taylor coefficients and g=g_s near the horizon.
[…]


Standard facts quoted from memory, without a source that we opened: Schauder theory of the Dirichlet problem for strongly elliptic equations, analytic regularity of solutions of nonlinear elliptic equations, analytic perturbation and implicit function theorems, the Phragmén-Lindelöf principle, Jensen's formula and Harnack's inequality, the half-plane harmonic measure estimate.

### 3.7 The exceptional set for large N, and explicit parameters outside ℰ
Only the density of ℰ stated in Theorem 1 and the examples with a≠b in Theorem 2 come from this section; the uniqueness proofs do not use it. On D let

    I_0=∫_{-1}^1 G^{-1/2}dη ,   I_1=c_0∫_{-1}^1 G^{-1/2}(3-T)^{-1}dη ,   c_0²=(4/3)(1+a+b)(1+a-2b)(1+b-2a) .                     (3.6)

3-T is positive on D and has the values 2(1+b-2a), 2(1+a-2b) at η=1, -1, so c_0²>0. I_0 and I_1 are real-analytic, and ∂_aI_0, ∂_bI_0<0. For a=b I_0=πa^{-1/2} and I_1=π((1+2a)/(3a))^{1/2}.

**Proposition 3.6 [P, CAS: `check_large_N.py`].** Let n=N-1.
(a) *If (a_i,b_i)∈ℰ_{N_i}, N_i→∞, converge to a point of D, then at these points*

    (cos 2nI_0+cos I_1)(cos 2nI_0+cos 3I_1) → 0 .                                                                                (3.7)

(b) *ℰ is dense in D: every non-empty open subset of D meets ℰ_N for all sufficiently large N.*
(c) *Let r>1 be rational and 3(r²+2) not the square of a rational number, e.g. r=2.* The set {a,b>0, I_0=πr} is the curve

    C_r:  (a,b)=(m(e)²/r²)(1+e,1-e) ,  -1<e<1 ,   m(e)=(1/π)∫_0^π(1-e cos φ)^{-1/2}dφ=1+(3/16)e²+… .                             (3.8)

*There is e_r>0 such that the points with |e|<e_r are not in ℰ. On the component of C_r∩D through e=0 at most countably many points are in ℰ.*
(d) *Explicit pairs: (a,b)=¼m(e)²(1+e,1-e)∉ℰ for |e|≤1/200.* So Theorem 2 holds for these parameters, with a≠b if e≠0.

*Proof. Step 1 (normal form).* Let s=∫_{-1}^ηG^{-1/2}dη and θ=πs/I_0∈(0,π). The unitary map q↦(I_0/π)^{1/2}G^{1/4}q from L²(dη) to L²(dθ) takes -𝒜 into (π/I_0)²H_0+β with H_0=-∂_θ²-1/(4sin²θ) and a function β that is bounded, uniformly on compact subsets of D (the potentials of both operators are -1/(4×distance²)+O(1) at the ends). H_0 is the Friedrichs extension, with the boundary condition u=O(distance^{1/2}) at both ends; this is the image of the condition that q is bounded, and since β is bounded, both operators have the same domain. H_0 has the eigenvalues (l+½)² and the normalised eigenfunctions φ_l⁰=((l+½)sin θ)^{1/2}P_l(cos θ), l≥0.
So the eigenvalues of -𝒜 are λ_l=(π/I_0)²(l+½)²+O(1), and its normalised eigenfunctions φ_l satisfy, with a suitable sign, φ_l=φ_l⁰+O(1/l) in L². Since φ_l⁰=(2/π)^{1/2}cos((l+½)θ-π/4)+o(1) in L², the Riemann-Lebesgue lemma gives for continuous F and fixed j

    ⟨φ_{l+j},Fφ_l⟩ → (1/π)∫_0^πF cos(jθ)dθ   (l→∞) ,                                                                             (3.9)

the j-th Fourier coefficient of the even 2π-periodic extension of F. The convergence is uniform for (a,b) in compact subsets of D, and the limit is the same for functions F_i that converge uniformly to F.

*Step 2 (limit operator).* Extend T as an even function of s to a function with period 2I_0. For ϑ∈R let 𝓛_ϑ be the self-adjoint operator

    𝓛_ϑ=½(4∂_s²+T)²+(8/3)∂_sT∂_s   on the functions with u(s+2I_0)=e^{iϑ}u(s) .                                                 (3.10)

*Claim. Let N_i→∞, (a_i,b_i)→(a,b)∈D and -exp(-2inI_0)→e^{iϑ} at (a_i,b_i). (i) If (a_i,b_i)∈ℰ_{N_i} for all i, then ker 𝓛_ϑ≠0 at (a,b). (ii) If ker 𝓛_ϑ=0, then L_{N_i} and 𝓛_ϑ have the same number n_- of negative eigenvalues for all large i.*
We drop the index i. Let ‖q‖=1 and let q be in ker L_N or in the span of the eigenfunctions with negative eigenvalues. Write L_N=½S²-(2/3)n²(Y-1)T(Y-1), S=Y²-∂_ηGG''∂_η-n². From ⟨L_Nq,q⟩≤0 and T<3 we get ‖Sq‖≤2n‖(Y-1)q‖. Since ∂_ηGG''∂_ηq=G''𝒜q+G'''Gq' and ‖G^{1/2}q'‖²=-⟨𝒜q,q⟩, this gives ‖Y²q‖≤C(n‖Yq‖+n²), and with ‖Yq‖²≤‖Y²q‖ it follows that ‖Yq‖≤Cn and ‖Y²q‖≤Cn².
Choose integers l_0(i) such that p_0=(π/I_0)(l_0+½)-n stays bounded, let p_j=p_0+πj/I_0, φ^{(j)}=φ_{l_0+j} and q=Σ_jq_jφ^{(j)}. Pass to a subsequence for which p_0 converges. As exp(2iI_0p_j)=-exp(-2inI_0), the functions e_j=(2I_0)^{-1/2}e^{ip_js}, with the limits of the p_j, are an orthonormal basis of the space of 𝓛_ϑ.
We have Yφ^{(j)}=y_jφ^{(j)} with y_j=-2np_j-p_j²+O(1), and |y_j|≥cn|j| for |j|≥j_0. So Σ_j(y_j/n)⁴|q_j|²≤C, and for a further subsequence q_j→u_j and (y_j/n)q_j→-2p_ju_j in ℓ². So u=Σu_je_j has norm 1.
For fixed j, Sφ^{(j)}/n²=(4p_j²-1+G'')φ^{(j)}+o(1)=(4p_j²-T)φ^{(j)}+o(1) in L². By (3.9) for T and T² the coefficients of Tφ^{(j)} in the basis φ^{(i)} converge to those of Te_j in the basis e_i, and ‖Tφ^{(j)}‖→‖Te_j‖; so the coefficient vectors of Tφ^{(j)}, and those of Sφ^{(j)}/n², converge strongly. Therefore n^{-2}⟨T(Y-1)q,(Y-1)q⟩→4⟨Tu',u'⟩, and Sq/n² is bounded and converges weakly (in the bases φ^{(j)} and e_j) to -(4u''+Tu).
(i) Pairing n^{-4}L_Nq=0 with φ^{(j)} gives in the limit that u≠0 is a weak, hence a classical solution of 𝓛_ϑu=0. (ii) The norm is weakly lower semicontinuous. So orthonormal q's in the negative space of L_N lead to orthonormal u's that span a space on which the form of 𝓛_ϑ is ≤0; if ker 𝓛_ϑ=0, n_-(L_N)≤n_-(𝓛_ϑ) for large i.
Conversely there are trigonometric polynomials u=Σu_je_j that span a space of dimension n_-(𝓛_ϑ) on which the form is negative, and for q=Σu_jφ^{(j)} n^{-4}⟨L_Nq,q⟩→⟨𝓛_ϑu,u⟩. (Every sequence has a subsequence for which this holds, so it holds for all large i.)

*Step 3 (the limit equation is solvable).* With '=d/ds

    𝓛_ϑu=8[u''''+(5/6)(Tu')'+(T²/16+T''/4)u] ,                                                                                    (3.11)

and for every function T(s) this is the third symmetric power of y''+(T/12)y=0: if y_1, y_2 is a basis of solutions of this equation, y_1³, y_1²y_2, y_1y_2², y_2³ is a basis of solutions of 𝓛_ϑu=0. In our case (dη/ds)²=G and T=1-G_ηη, and z=3-T>0 satisfies 2zz''-z'²+(T/3)z²=c_0². Hence

    y_±=(3-T)^{1/2}exp(±(ic_0/2)∫(3-T)^{-1}ds)                                                                                   (3.12)

solve y''+(T/12)y=0. Over the period 2I_0 they are multiplied by exp(±iI_1). So 𝓛_ϑu=0 has the Floquet multipliers exp(±iI_1), exp(±3iI_1), and ker 𝓛_ϑ≠0 if and only if cos ϑ=cos I_1 or cos ϑ=cos 3I_1. Since cos 2nI_0→-cos ϑ, (i) gives (a).

*Step 4 (proof of (b)).* Let U⊂D be open and not empty. sin 2I_1 is real-analytic and not identically zero on the connected set D, so there is p∈U with sin 2I_1(p)≠0. Then exp(iI_1) is different from the other three multipliers, so 0 is a simple eigenvalue of 𝓛_ϑ at p for ϑ=ϑ_0:=I_1(p), and there is one eigenvalue E(ϑ) near 0, analytic in ϑ, E(ϑ_0)=0.
Let μ(E) be the Floquet multiplier of 𝓛u=Eu near exp(iϑ_0); as a simple zero of the characteristic polynomial it is analytic in E. μ(E(ϑ))=e^{iϑ} gives E'(ϑ_0)≠0. So for small δ>0 the kernels of 𝓛_{ϑ_0±δ} are trivial, and n_- of these two operators differs by 1.
In the ball with radius n^{-1/2} around p the values of nI_0 fill an interval whose length tends to infinity, because ∂_aI_0(p)≠0. So for large n there are points p_± in this ball with -exp(-2inI_0(p_±))=exp(i(ϑ_0±δ)). By (ii) n_-(L_N) is different at p_+ and p_- for all large N. L_N depends analytically on (a,b), so on the segment from p_+ to p_-, which lies in U, an eigenvalue of L_N vanishes somewhere. This point is in ℰ_N. (By (i) ker L_N=0 near p_± for large N, so n_-(L_N) is constant there, and the same holds for all pairs of points close to p_+ and p_-. So ℰ_N∩U is not countable, and it contains an arc.)

*Step 5 (proof of (c)).* With η=-cos φ, e=(a-b)/(a+b) one has G=½(a+b)sin²φ(1-e cos φ), so I_0=π(2/(a+b))^{1/2}m(e); this is (3.8). […]
*Step 6 (proof of (d)).* Let r=2, so I_0=2π, and use the variable x=-cos θ∈[-1,1]. With J=dη/dx the unitary map q↦J^{1/2}q from L²(dη) to L²(dx) takes -𝒜 into ¼H+w, H=-(d/dx)(1-x²)(d/dx), w=-¼J^{-1/2}H(J^{1/2}); H has the eigenvalues l(l+1). Let Y_0=n²-¼H, P=Y_0²+n², S_0=Y_0²+½Y_0-(3/2)n².
For e=0 (η=x, w=0) L_N=M_0:=½S_0²-n²(Y_0-1)², with the eigenvalues c(n,l;¼). Let ε=a-b. From ∂_ηGG''∂_η=½(G''𝒜+𝒜G'')+(3/2)εG' one gets Y=Y_0-w and S=S_0+R,

    R=Y_0f+fY_0+k_0-n²h ,  h=T-3/2 ,  f=(3/2)εη-w+½(a+b-½) ,  k_0=w²-(a+b)w-3εηw-(3/2)εG' .                                      (3.13)

To first order in e, w=-ex/4, f=ex, h=3ex/2 and k_0=ex/2. For |e|≤1/200 the suprema of |w|, |f|, |Hf|, (1-x²)^{1/2}|f'|, |h|, |k_0| are at most 1/200 times 0.26, 1.02, 2.05, 1.02, 1.53, 0.52. (The script computes the terms up to e⁶ in exact arithmetic from (1-x²)(dη/dx)²=m(e)²(1-η²)(1+eη). The rest is estimated by Cauchy's formula on |e|=1/20, where all six functions are bounded by 16.5.
To see this let ‖Σc_ke^{ikθ}‖_ϱ=Σ|c_k|ϱ^{|k|}, so ‖Σc_kT_k(x)‖_ϱ=Σ|c_k|ϱ^k for the Chebyshev polynomials T_k. With η=-cos φ we have θ=φ+χ(φ), χ'=(1-e cos φ)^{-1/2}/m(e)-1 and ‖χ‖_4≤((4/5)^{-1/2}-1)/(2-(19/20)^{-1/2})≤0.1212. As 3e^{0.1212}<4, φ=θ+ψ(θ) with ‖ψ‖_3≤0.1212.
So ‖η-x‖_3≤3(e^{0.1212}-1), ‖J-1‖_2≤(32/27)‖η-x‖_3≤0.46, ‖J^{-1/2}‖_2≤0.54^{-1/2}, ‖J^{1/2}-1‖_2≤1-0.54^{1/2}, and with HT_k=k²T_k+xT_k' one gets ‖Hg‖_{5/4}≤5.54‖g‖_2, ‖w‖_{5/4}≤0.50, ‖f‖_{5/4}≤0.58 and |Hf|≤21.8‖f‖_{5/4}≤12.7. The other functions are smaller.)
Since [H,f]u=(Hf)u-2(1-x²)f'u' and ‖(1-x²)^{1/2}u'‖²=⟨Hu,u⟩,

    σ:=‖RP^{-1}‖ ≤ 2‖f‖sup|Y_0|/P+¼[‖Hf‖/n²+2‖(1-x²)^{1/2}f'‖sup(l(l+1))^{1/2}/P]+‖k_0‖/n²+‖h‖ ,
    ‖P^{-1}(L_N-M_0)P^{-1}‖ ≤ s_0σ+½σ²+(2/3)[(v_0+‖w‖/n)²‖h‖+(3/2)(2v_0‖w‖/n+‖w‖²/n²)] ,   s_0=sup|S_0|/P , v_0=sup n|Y_0-1|/P .      (3.14)

The suprema over l are elementary (those of |Y_0|/P, (l(l+1))^{1/2}/P and s_0, v_0 are 1/2, 1.96, 6/5, 6/5 for n=1 and 0.244, 0.895, 11/10, 4/5 for n=2; for n≥3 they are at most 1/(2n), 2.17/n, 8/5, 5/6), and the right side of (3.14) is at most 0.040 for n=1, 0.020 for n=2, 0.024 for n≥3. On the other hand

    |c(n,l;¼)| ≥ γ_nP² for (n,l)≠(1,0) ,   γ_1=0.16 ,  γ_2=0.0265 ,  γ_n=0.04 for n≥3 .                                          (3.15)

(With l=2n-½-y one has Y_0=ny-(y²-¼)/4, y∈½+Z. If |Y_0|≥5n, then c≥[½·0.80²-0.24²]P². If |Y_0|<5n and n≥3, then -9/2≤y≤19/2, and (3.15) is a polynomial inequality in n for each of these 15 values of y; the script checks them, and n=1, 2, exactly.)
So for n≥2 L_Nu=0 gives, with v=Pu, the inequality γ_n‖v‖≤‖P^{-1}M_0P^{-1}v‖=‖P^{-1}(L_N-M_0)P^{-1}v‖<γ_n‖v‖ unless v=0: ker L_N=0. For n=1 the kernel contains the image of the constants. If its dimension were ≥2, it would contain u≠0 orthogonal to the function 1 of x (l=0), and the same estimate would give a contradiction. Hence (a,b)∉ℰ. ∎

[…] (Remarks)

---

## 5. Rigidity of CCLP for all parameters (Theorem 5)

### 5.1 Linear rigidity
Let F̃=1+sρ, s>0, `𝒴=∂_tF̃∂_t+𝒜`, `𝒳=𝒴²-∂_ηGG''∂_η-∂_tF̃∂_t`.

**Lemma 5.1 [P, CAS: `check_main_symbolic.py`, `check_linear.py`].** For every W(t,η) and all a,b,s

    ρ³E'[g_s](ρW) = ½𝒳²W - (2/3)(𝒴-1)∂_t[ F̃ T ∂_t(𝒴-1)W ] =: 𝒫W .                                               (5.1)

[…] (rest of §5 and §6 omitted)

---

## 7. The exceptional set for a=b, and non-uniqueness near the horizon (Theorems 3 and 4)

### 7.1 Proof of Theorem 3
For a=b, L_N is diagonal in the Legendre basis with eigenvalue (3.2), and Y(Y-1)-(1+2a)aK=Y²+2aY-(1+2a)M because aK=M-Y. So c=0 is (1.2). For M≥4, k=0: c=M(M-1)²(3M-4(1+2a))/6>0 since 4(1+2a)<12; for M=1, k=0 is the constant, which does not count. This gives the first claim; for each (m,k) (3.2) is a non-zero polynomial in a with rational coefficients, so the set is countable and consists of algebraic numbers.
*Rational a.* Then Y is rational and (1.2) says that [m(Y-1)]²·12(1+2a)/9 is the square of a rational number. If 12(1+2a) is not, Y=1, and (1.2) becomes (1+2a)(1-m²)=0; so m=1 and ak(k+1)=m²-Y=0, in contradiction to k≥1. (Among the rational numbers with denominator ≤40 only 1/6, 1/25, 13/24, 11/27, 11/32 are not of this kind. For these β is rational, and the factorisation in the proof of Lemma 7.1 reduces (1.2) to a finite list of divisors: only 1/6 is exceptional, `check_rational.py`. The same computation gives only 1/6, 1/96 and 1/361 among all rational a with denominator ≤1500.)

*Finiteness of the resonances for given a.* Put β²=(4/3)(1+2a), κ=k+½. Then (1.2) says that for one of the signs `Q_±(m,Y):=Y²+2aY-(1+2a)m²∓βm(Y-1)=0` and `aκ²=m²-Y+a/4`.
The conic Q_±=0 is non-degenerate (determinant (1+2a)(3a+1)(a-1)/3≠0) and has two points at infinity, where the function m²-Y+a/4 has poles of order 2. Its zeros on the conic are the roots of the monic quartic p_±(m)=Q_±(m,m²+a/4). If it were a square on the conic, p_± would be the square of a quadratic polynomial, which happens only for a=1 (`check_resonance_curve.py`).
So for 0<a<1 the curve in the (m,κ)-plane is irreducible, and it has four points at infinity. A parameter with a resonance is algebraic, being a root of (3.2); so a transcendental a has none. For algebraic a the curve is defined over a number field, and by Siegel's theorem on integral points (an irreducible affine curve over a number field with at least three points at infinity has only finitely many integral points; quoted) there are finitely many (m,k).

*Density.* Fix (m,k), m≥2. At a_1=(M-1)/K (Y=1), c=½(1+2a)²(a_1K)²>0. At the point a_2 where Y²+2aY-(1+2a)M=0, i.e. Y=-a+√(a²+(1+2a)M)>0, c=-(2/3)(1+2a)M(Y-1)²<0. So there is a zero of c in a between them, |a_1-a_2|≤(1+√3 m)/K, and Y>0 there, so a k²<aK<m². For m→∞ with M/K→a_*∈(0,1) the zero tends to a_*, and the numbers m²/(k(k+1)) are dense. ∎

For m=1, (1.2) reduces to 3(K-2)²a²-(12K-16)a+8=0, K=k(k+1). For k≥2 its smaller root is a_k: a_2=1/6, a_3=0.07605826…, a_4=0.04418652…, a_5=0.02900979…; a_kk²<1 (a_kK→2-2/√3).

*Check against the literature.* For k=0 and real n (3.2) vanishes for n²=4(1+2a)/3. These are SU(2)×U(1)-invariant perturbations ρ^{1+n} which are not smooth at the horizon. n=3/2 for a=11/32 and n=2 for a=1 are exactly the two special cases V_0=1/a=32/11 and V_0=1 found by LO
(their eqs. (r2), (r3)); the first one is the known supersymmetric black hole with a squashed boundary.

### 7.2 All resonances at a given exceptional parameter
**Lemma 7.1 [P].** (a) Let k≥2 and let a_k be irrational, or k=2 (a_2=1/6), or k=17 (a_17=1/361). Then for a=a_k the only solutions (m,l) of c(m,l;a)=0 with m≥1, l≥0 are (1,0) and (1,k).
[…]

*Proof of (a)* (`check_resonances_m1.py`). Put β=√(4(1+2a)/3), κ=K-2, so a=(3β²-4)/8. The smaller root corresponds to β=2-κa, i.e.

    3κβ²+8β-4(κ+4)=0 .                                                                                                         (7.0)

By (1.2), (|m|,l) is a resonance iff Q:=Y²+2aY-¾β²m²-βm(Y-1)=0, Y=m²-aL, L=l(l+1), for m or -m; so let m∈Z∖{0} have either sign. Q is a polynomial of degree 4 in β with rational coefficients.
*a_k irrational.* Then β is a quadratic irrational and Q is divisible by the polynomial (7.0). The remainder gives two equations r_1=r_0=0 for (m,L); elimination of L gives

    m²(m+1)(m-1)² [ (K²-4)u(m)+4w(m) ] = 0 ,   u=3m³-9m²-4m+16 ,  w=(m-3)(m²-4) .

For every integer m, u(m)≠0 and u(m)w(m)≥0 (for m≥4 and m≤-2 both have the sign of m or w=0; the other values by inspection), so the bracket is not zero. So m=±1. For m=1, r_1=0 is L(3κ+2)(L-K)=0, i.e. l=0 or l=k. For m=-1 it is L((3κ+2)L-(4κ+4))=0, and (4κ+4)/(3κ+2) lies strictly between 1 and 2 (κ≥10), so l=0.
*a_k rational.* Then β∈Q, and Q=0 is equivalent to

    ( Y-(3/2)βm+(3a+1)/2 ) ( Y+½βm-(1-a)/2 ) = -(3a+1)(1-a)/4 .

After multiplication by the common denominator both factors are integers, so they are divisors of a fixed integer. For a=1/6 (β=4/3, Z=6Y) this is (24m-2Z-9)(8m+2Z-5)=45 up to the sign of m, and the finitely many divisors give only m=1, Z=6 (l=0) and Z=0 (l=2). For a=1/361 (β=22/19) the script lists the divisors. ∎
(3K²-8 is a perfect square, i.e. a_k is rational, for no other k with 2≤k≤10^6. `check_exceptional.py` repeats a=1/6 by brute force for m,l≤3000.)
[…]

### 7.3 Proof of Theorem 4
**Choice of the resonance.** Let a∈ℰ_c. Among the finitely many resonances with a k²<m² take one, (m,k), with the largest m. Then

    c(n,l;a)≠0  and  |c(n,l;a)|≥c₀n⁸   for all n>m and 0≤l≤kn/m .                                                           (7.1)

Indeed, if l≥1 and c(n,l)=0 then a l²≤a k²n²/m²<n², so (n,l) is a resonance of the same type with n>m, a contradiction; and c(n,0)>0 for n≥2. In the cone l≤kn/m, Y=n²-a l(l+1)≥(1-ak²/m²)n²-(ak/m)n, so c(n,l)=½Y⁴(1+O(n^{-2}))≥c₀n⁸ for large n.
For a=a_k as in Lemma 7.1, (m,k)=(1,k) and Siegel's theorem is not needed.

**Formal solution.** Look for W=Σ_{n≥1}ρ^nW_n(η), g=g_NH+ρW. For n<m let W_n be the coefficient of CCLP (scale s), and W_m=(CCLP coefficient)+εP_k: this solves the equations up to order m because L_{m+1}P_k=0. (For a=1/6: W_1=-s/2+εP_2.) For n>m we need L_{n+1}W_n=-[N(W)]_n with N=F-F'(0). In the (ρ,η) frame the Hessian of g is

    h_ρρ=(1+W_tt+W_t)/ρ, h_ρη=W_tη, h_ηη=ρ(1/G+W_ηη); inverse: with 𝒟=(1+W_tt+W_t)(1+GW_ηη)-GW_tη²,
    h^{ρρ}=ρ(1+GW_ηη)/𝒟, h^{ρη}=-GW_tη/𝒟, h^{ηη}=G(1+W_tt+W_t)/(ρ𝒟) .                                               (7.2)

So F(W) is a sum of products of at most three of the functions (7.2), with at most six further derivatives in total and polynomial coefficients. All W_n are therefore polynomials in η. Expand in ε: W_n=Σ_iε^iW_{n,i}; by construction W_{n,i}=0 for i>n/m.
*Claim: deg W_{n,i}≤ki.* E is a scalar, so F has degree 0 under η→Λη when G is replaced by its top part -aη², and the lower part of G only lowers the degree. So the coefficient of ε^i in [N(W)]_n has degree ≤ki if this holds for the W_j, j<n. L_{n+1} is diagonal in the P_l and by (7.1) invertible on l≤ki≤kn/m, which gives the claim for W_n. So all W_n, n>m, are uniquely determined.

**Convergence.** Fix R>1 and use the norm ‖Σc_lP_l‖=Σ|c_l|R^l on polynomials in η. Since P_kP_l=Σ_{j≤k+l}C_jP_j with C_j≥0, ΣC_j=1, it is submultiplicative. Since P_l'=Σ(2j+1)P_j over j=l-1,l-3,…, one has ‖P_l'‖≤C_Rl‖P_l‖: on polynomials of degree ≤kn/m each derivative costs at most a factor Cn.
By (7.1), ‖L_{n+1}^{-1}‖≤1/(c₀n⁸) on these polynomials, n>m. The functions (7.2) are power series in 𝒮=(W_tt+W_t,W_tη,W_ηη), and ‖𝒮_n‖≤Cn²‖W_n‖=:Cu_n. With at most six further derivatives, each costing ≤Cn,

    c₀n⁸‖W_n‖ ≤ C n⁶ Σ_{r≥2} C^r Σ_{n_1+…+n_r=n} u_{n_1}…u_{n_r} ,  i.e.  u_n ≤ C' Σ_{r≥2}C^rΣ u_{n_1}…u_{n_r}   (n>m).   (7.3)

So u_n is bounded by the Taylor coefficients of the solution U=O(x) of U=Σ_{n≤m}u_nx^n+C'(CU)²/(1-CU), which is analytic at x=0. The same estimate holds for Σ_i|ε|^i‖W_{n,i}‖. Hence W is an absolutely convergent power series in (ρ,ε) for small ρ, uniformly for η in a complex neighbourhood of [-1,1]; in particular W is analytic near {0}×[-1,1].

**Axes.** For ρ>0, (ρ,η) are analytic functions of (x_1,x_2), so g=½x_1log x_1+½x_2log x_2+analytic near each axis, which is the condition for a smooth Kähler metric (LNO Lemma lem:axis; the converse direction is immediate from their formula for h).
f^{-1}=-R/24=ρ^{-1}(positive+O(ρ))>0 for small ρ. ω: E=0 means that the current J_i=G_ij∂^jλ₁+Ric_ij∂^jR is divergence-free, so J has a potential Λ, and (ℓ=1)

    ∂^jω_i=(1/48)[R∂^jP_i-(R²/4+λ₁)δ^j_i-Λε̃^j_i] ,  ε̃^j_1=-G^{j2}, ε̃^j_2=G^{j1} .                                  (7.4)

ω is regular on the axes iff Λ=0 there. Λ is constant along each axis (G_1j=0 on x_1=0), and the difference of the two constants is the flux of J through ρ=const, which is independent of ρ, hence equal to its ρ⁰ part; this part is linear in W_1 and proportional to (a-b)∫Gq_2'dη=0. So both constants can be set to 0. On x_1=0, P_1=-1 is constant and Λ=0, so ∂^2ω_1=0, and the free constant in ω_1 is fixed by ω_1=0 there. Similarly for ω_2.
No log ρ occurs in Λ or ω_i: its coefficient would be independent of η (closedness) and it vanishes on an axis.

**Horizon.** f=ρ·(analytic), ω_i=ρ^{-1}·(analytic), G_ij=ρ·(analytic), h_ρη=ρ·(analytic). Define v and φ̂^i by

    dt=dv-c(1/ρ²+y_h/ρ)dρ ,   dφ^i=dφ̂^i-c(κ^i/ρ)dρ ,   c,y_h,κ^i constants.                                              (7.5)

In these coordinates the metric components can have only the following singular terms: g_ρi∼ρ^{-1}, g_ρρ∼ρ^{-2},ρ^{-1}; and A_ρ∼ρ^{-1}. For CCLP they cancel (A_ρ up to const/ρ, a pure gauge term) for suitable constants,

    c²=(1-a)³(3a+1)/6912 ,  (κ^1,κ^2)=(144/((1-a)(3a+1)),0) in the basis dual to (X_1,X_2) ,  y_h∝s .                       (7.6)

*m≥2:* g_{s,ε} differs from CCLP by relative corrections of order ρ^m in f, ρω_i, G_ij, h. With the same constants g_ρρ changes by O(ρ^{m-2}) and the other components by O(ρ^{m-1}) or less, so nothing singular appears.
*m=1:* the only new singular term is the ρ^{-1} term of g_ρρ, which is linear in ε. `check_horizon_symbolic.py` computes it for symbolic a and K=k(k+1); it equals

    -(3K²a²-12Ka(1+a)+12a²+16a+8)/(12(3a+1)) · εP_k(η)·(1/ρ) ,                                                             (7.7)

so *it vanishes exactly at the exceptional parameters*: the condition that a mode ρ²P_k is allowed by the field equation is the same as the condition that the horizon is smooth.
At ρ=0 g_vρ=576c/((1-a)²(3a+1))≠0, so v,ρ,η,φ̂^i are regular coordinates there.
(For a=1/6 all of this is verified exactly for numerical s,ε in `check_horizon.py`: c²=125/995328, κ^1=576/5, y_h=(41/15)s.)
So metric and field are analytic at ρ=0: a smooth degenerate horizon with S³ sections and the near-horizon geometry of CCLP with parameters (a,a).

**The solutions are not CCLP.** We compare scalar invariants. By the trace of the Einstein equation the scalar curvature is R_5=I/3-20/ℓ², I:=F_{μν}F^{μν}, so an isometry preserves I and J:=|∇I|². All statements about I are checked in `check_notcclp.py`; ℓ=1.
Suppose that a neighbourhood of a horizon point of g_{s,ε}, ε≠0, is isometric to one of a horizon point of a CCLP solution with parameters (a',b',s').
*(1) Horizon values.* On the horizon I depends only on the near-horizon geometry: I=48(c₁η+c₀)/(2-a-b-3(a-b)η)⁴, c₁=3(a-b)(a+b+1)(a-2b+1)(2a-b-1), and if c₁=0, a≠b, then c₀=81b²(1-b)² or 81a²(1-a)², not zero. So I is constant along the horizon only for a=b, where I=I₀(a)=-3(1+5a)/(1-a), a strictly monotonic function. Hence a'=b'=a.
*(2) CCLP with a'=b'.* The metric is invariant under R×SU(2)×U(1), which acts transitively on the surfaces ρ=const. So all scalar invariants are functions of ρ, and dI∧dJ=0.
*(3) The deformed solutions.* On the background with a=b the linear response of I to W=ρ^mP_k is SO(3)-equivariant, so it is αρ^mP_k with a number α. One finds

    α = 9(Y+m)[ 2Y²+(4a+2m-1)Y-10am²-8am-2a-2m²-3m ]/(1-a)² ,   Y=m²-ak(k+1) ,                                            (7.8)

and *α≠0 for every resonance with ak²<m²*: Y+m>0 because ak(k+1)<m²+m. The resultant of the bracket with c(m,k;a) with respect to Y is, up to the factor m²(1-a)²(m+1)², a polynomial which is positive for m=1 and negative for m≥3 if 0<a<1; for m=2 it has one zero in (0,1), a=0.5273, where k(k+1)=0.7324 is not of the right form.
The case m=1, k=0 of (7.8) gives the response to the CCLP term W=-sρ/2. Therefore

    I-I₀ = i₁ρ+…+i_mρ^m+εαρ^mP_k(η)+O(ρ^{m+1}) ,   i₁=18(1+8a)s/(1-a)² ,   i_n independent of η and ε.                          (7.9)

The inverse metric is g^{ρρ}=c̄ρ²(1+…), g^{ηη}=c̄G(1+…), g^{ρη}=O(ρ^{m+1}), c̄=12/(1-a), where the η-dependent corrections to g^{ρρ}/ρ² are O(ρ^m). Let {I,J}=∂_ρI∂_ηJ-∂_ηI∂_ρJ.
If s≠0 and m≥2, the lowest-order term of {I,J} is 2c̄i₁²ε α(m-1)P_k'ρ^{m+1}≠0.
If m=1, or s=0, I-I₀=ρ^mu(η)+… with u=i₁+εαP_k (m=1) or u=εαP_k, J=c̄ρ^{2m}(m²u²+Gu'²)+…, and {I,J}=0 at lowest order means (Gu'²/u²)'=0, so Gu'²=Cu². At η=±1 G=0. If C=0, u'=0. If C≠0, u(±1)=0, and comparing the orders of the zeros of both sides at η=1 gives a contradiction. So u'=0, which is wrong for k≥1, ε≠0.
Thus dI∧dJ≠0 near the horizon, and g_{s,ε} is not isometric to a CCLP solution (nor to the regions with s'≤0). ∎

For a=1/6, k=2: I=-33/5+ρ[(1512/25)s-108εP_2(η)]+O(ρ²); this is confirmed by a computation with the five-dimensional fields (`check_horizon.py`).

[…] (rest of §7.3 omitted)

---

## 8. Black holes with analytic horizon that are not CCLP (Theorem 8)

### 8.1 The field equation near the AdS5 end
Put ν=1/ρ, y=√ν, and g=g_s+ρW(ν,η) with s>0 (so W=0 is CCLP; a,b arbitrary in this subsection). A prime is d/dη. For a function V of (y,η) write V₁:=½∂_yV=y∂_νV. Consider the *even* variables W, χ, Ψ, Ω and the *odd* ones W₁, χ₁, Ψ₁, Ω₁, where with ĝ=g/ρ, H=(D²_{(ν,η)}ĝ)^{-1}, h_{12}=H_12/ν

    χ=H_11/ν ,  z=1-∂_νχ-h_{12}' ,  Z=ν∂_ν²χ+2ν∂_νh_{12}'+H_22''-G'' ,  Ψ=½Z-νz²/(3χ) ,                                     (8.1)

and Ω=ν(χ²m_11+χh_{12}m_12+h_{12}²Ψ'') with m_11=∂_ν²Ψ+∂_νΞ+∂L/∂χ, m_12=2∂_νΨ'+Ξ', Ξ=∂L/∂z, L=Z²/(4ν)-Zz²/(3χ)+νz⁴/(9χ²)+Tz²/(3χ)-νz³/(9χ²) […]. Let A=W'', q=W₁', k=1/χ, v=G/(1+GA), τ=T-2Ψ and

    ζ=y-χ₁+(vqχ)'  (=yz)
    R_1=k-1/(y²+s)+vq²
    R_2=2Ψ+G''-v''-2(vkχ')'+(2/3)kζ²-(v²q²χ)''+2[vχ(vq²)'-v²qq'χ+vqχ₁]'
    δ=-R_2+[vχR_1'-v²qq'χ+vqχ₁]' ,   X=(2/3)kτζ-(1/3)k²yζ²
    ξ=(2/3)kτδ-(2/3)k²τζχ₁-(4/3)kζΨ₁-(1/3)k²ζ²-(2/3)k²yζδ+(2/3)k³yζ²χ₁ ,   U=-(1/3)k²τζ²+(2/9)k³yζ³ ,   μ=2Ψ₁'+X'
    R_3=k²Ω-ξ-U+vqμ-v²q²Ψ''
    B=v²q²Ω-v²qχμ+(v²+2v³q²χ)Ψ''
    𝔟=v²qq'Ω-vR_1'Ω-vqΩ₁+½(vχ₁-v²χq')μ+½χv(2R_3'+ξ')+2v³qq'χΨ''-v²R_1'χΨ''-v²qχ₁Ψ''-v²qχΨ₁''
    R_4=-2𝔟'-B'' .

**Lemma 8.1 [P, CAS: `check_twisted.py`, `check_fuchs.py`].** For *every* W(ν,η) the variables (8.1) satisfy, with (V,i)=(W,1),(χ,2),(Ψ,3), and also (Ω,4) if and only if E[g]=0 (precisely E[g]=-ν³(ν∂_ν²Ω-R_4)),

    ∂_yV=2V₁ ,    ∂_yV₁=V₁/y+2R_i .                                                                                          (8.2)

CCLP is the exact solution W=0, χ=y²+s, χ₁=y, Ψ=Ψ₁=Ω=Ω₁=0. The R_i contain no negative power of y. Give A,q,χ the level 0, χ₁,Ψ,Ψ₁,Ω,Ω₁ the levels 1,2,3,4,5, and let each η-derivative raise the level by 1. Then every monomial of R_i has total level ≤2i-2.

(The identities are checked in exact rational arithmetic at random jets with a≠b; the last two statements can be read off the formulas and are also checked by machine.)
Equation (8.2) is singular at y=0, but harmlessly: for the odd variables it is equivalent to

    V₁(y)=(y/y₀)V₁(y₀)-2∫_y^{y₀}(y/y')R_i(y')dy' ,   0≤y/y'≤1 .                                                              (8.3)

### 8.2 Continuation to infinity for small ε
Let a=b∈ℰ_c, s>0, (m,k), g_{s,ε} as in §7.3. Expand W=Σ_{j≥1}ε^jW^{(j)}(ρ,η) (relative to g_s). By §7.3 this converges for 0<ρ≤2ρ₀, |ε|≤2ε₀, and W^{(j)} is a polynomial in η of degree ≤kj with coefficients analytic in ρ.
Order by order E[g]=0 is a linear equation 𝒫W^{(j)}=h_j with h_j determined by W^{(i)}, i<j. On each P_l it is an ordinary differential equation in t of order 8 with leading coefficient ½F̃⁴>0. So all W^{(j)} extend analytically to 0<ρ<∞, and W solves E=0 there as a formal power series in ε. It remains to prove convergence for large ρ.

**Proposition 8.2 [P].** Let y₀=ρ₀^{-1/2} and let ‖·‖ be the norm of §7.3 (R>1 fixed). There is ε₁>0 such that for each variable V∈{W,W₁,A,q,χ,χ₁,Ψ,Ψ₁,Ω,Ω₁} the series V=V_s+Σ_{j≥1}ε^jV^{(j)}(y,η) satisfies Σ_jε₁^j sup_{0<y≤y₀}‖V^{(j)}(y)‖<∞.

*Proof.* By §7.3 Σ|ε|^iρ^n‖W_{n,i}‖ converges for |ε|≤2ε₀, ρ≤2ρ₀. With Cauchy estimates in ρ the same holds for all derivatives at ρ=ρ₀. The variables V are quotients whose denominators are invertible CCLP values plus terms O(ε) in this Banach algebra; so their coefficients at y=y₀ are bounded by C₀^j.
Since (GA)^{(j)} has degree ≤kj and G, T and the CCLP values have bounded degree, all V^{(j)} are polynomials in η of degree ≤kj+const, so ‖∂_ηV^{(j)}‖≤Cj‖V^{(j)}‖. Let ℓ(V) be the level (W,W₁: level 0) and N_j(y)=max_V j^{-ℓ(V)}‖V^{(j)}(y)‖. Differentiating (8.2) for i=1 twice, resp. once, gives ∂_yA=2q', ∂_yq=q/y+2R_1'. So in each equation the right side has level ≤ℓ(V)+1.
Expand it in powers of the deviation from CCLP; the only non-polynomial dependence is through 1/χ=Σ(-1)^i(χ-χ_s)^i/χ_s^{i+1}, χ_s≥s, and v=GΣ(-GA)^i. There is no term of order 0 because CCLP is a solution. A monomial with r factors ∂_η^{p_1}V_1^{(j_1)},…,∂_η^{p_r}V_r^{(j_r)}, Σj_i=j, Σ(p_i+ℓ(V_i))≤ℓ(V)+1, is bounded by C^r j^{ℓ(V)+1}ΠN_{j_i}. With (8.3) and its trivial analogue for even V,

    N_j(y) ≤ N_j(y₀) + κ j ∫_y^{y₀} Σ_{r≥1} κ^r Σ_{j_1+…+j_r=j} N_{j_1}(y')…N_{j_r}(y') dy' ,   N_j(y₀)≤C₀^j .                 (8.4)

Let Θ(σ,x)=ΣΘ_j(σ)x^j solve ∂_σΘ=κ x∂_xφ(Θ), φ(Θ)=κΘ/(1-κΘ), Θ(0,x)=C₀x/(1-C₀x)=:Θ⁰(x). By induction on j (Gronwall for the linear term, all coefficients are non-negative) N_j(y₀-σ)≤Θ_j(σ).
Θ is constant along the characteristics of this scalar conservation law: Θ=Θ⁰(x e^{κφ'(Θ)σ}). For |x|≤x₁ small the right side is a contraction of the disc |Θ|≤1/(2κ), uniformly for 0≤σ≤y₀, so Θ is analytic in |x|<x₁ and ΣΘ_j(σ)x^j≤1/(2κ) for 0≤x<x₁. Take ε₁<x₁ and use j^{5}(ε₁/x)^j≤C. ∎

(The point is that y₀ is finite, i.e. in the variable y infinity is at finite distance, and that the growth e^{Cjy₀} of the j-th coefficient only shrinks the radius of convergence in ε.)

### 8.3 Every solution that reaches ν=0 is asymptotically locally AdS5
**Proposition 8.3 [P, CAS: `check_infinity.py`].** Let a,b be arbitrary. Let a solution of (8.2) on 0<y≤y₀ be bounded with all its η-derivatives, with limits χ_0(η)=χ(0,η)>0 and 1+GA>0 at y=0. Put 1/G_∞:=1/G+A(0,η). Then as ρ→∞ (ℓ=1)

    f^{-1}→χ_0/4 ,  λ₁→-6χ_0² ,  ω_i=(χ_0²/8)(1,η)ρ+O(log ρ) ,  g(m_i,m_j)=ρ(γ_ij(η)+o(1)) ,  A_i=O(1) ,
    ds²=y^{-2}[ dy² + (χ_0/(4G_∞))dη² - 4dt(dφ^1+ηdφ^2) + γ_ijdφ^idφ^j + o(1) ] ,   γ(e,e)=χ_0G_∞/4 for e=-ηm_1+m_2 ,           (8.5)

(φ^i, m_i in the basis dual to X_1,X_2). So the solution is asymptotically locally AdS5 with a non-degenerate boundary metric g_(0) for which V=∂_t is a null Killing field.

*Proof.* By (8.3) V₁=O(y log(1/y)), V=V(0)+O(y²log(1/y)); inserting this again gives asymptotic expansions of all variables in y^{2n}(log y)^p, with coefficients determined by eight free functions of η. `check_infinity.py` computes these expansions in exact arithmetic for arbitrary (random) data, and from them R, λ₁, Λ, ω_i and g(m_i,m_j)=f^{-1}G_ij-f²ω_iω_j.
The terms ρ² and ρ(log ρ)^p in g(m_i,m_j) and the terms ρ in A_i cancel identically. The remainders are uniform because (8.3) gives the expansions with remainder estimates. ∎
(The coordinates are not of Fefferman-Graham type; the corrections in (8.5) are O(y²log(1/y)).)

*Invariants of the boundary.* Consider g_(0) from (8.5) and rescalings g_(0)→Ω²g_(0). On the span of V,m_1,m_2 det g_(0)=-χ_0G_∞, and e=m_2-ηm_1 is orthogonal to V. So η=g_(0)(V,m_2)/g_(0)(V,m_1),
g_(0)(∂_η,∂_η)·g_(0)(V,m_1)²/|det|=1/G_∞² and γ(e,e)/|g_(0)(V,m_1)|=χ_0G_∞/8 do not change. For CCLP G_∞=G, χ_0=s. If g_(0) is conformal to the round R×S³, with m_1,m_2 (in the original basis) the standard rotation fields, then a conformal Killing field commuting with them is a combination of ∂_τ,m_1,m_2, τ the static time of R×S³, and V null with g_(0)(V,m_1), g_(0)(V,m_2) of the same sign forces V=c(∂_τ±(m_1+m_2)).
So (g_(0),V,m_i) is equivalent to the data of CCLP, where s is given by the normalisation of V, and

    G_∞=G ,  i.e. W''(ρ=∞,η)=0 ,   and   χ_0=s .                                                                               (8.6)

**Lemma 8.3a (null Killing fields and conformally flat boundary metrics) [P, CAS: `check_boundary.py`].** (a) *Let V be a null Killing field of a 4-dimensional metric with Weyl tensor C and Schouten tensor 𝖯=½(Ric-(R/6)g), and let A_abc=∇_a𝖯_bc-∇_b𝖯_ac. Then*

    3∇_a(𝖯(V,V)) = 2A_abcV^bV^c - C_bcadV^d∇^bV^c .                                                                             (8.5a)

*So 𝖯(V,V) is locally constant where the metric is conformally flat.*
(b) *For the boundary metrics (8.5) […] 𝖯(V,V)=16/χ_0²=lim f². So if such a metric is conformally flat on a connected open set, lim f is constant there.*
(c) *Put β=γ_12-ηγ_11. The metric (8.5) is conformally flat if and only if*

    χ_0'=0 ,    γ_11''=0 ,    β''=-2γ_11' ,    χ_0G_∞''=-(8γ_11+16β') .                                                         (8.5b)

*Then G_∞=G, and the γ_ij are those of CCLP with s=χ_0 up to a substitution t→t+c_1φ^1+c_2φ^2. So conformal flatness of the boundary metric alone implies (8.6) with s:=χ_0; that χ_0 has a prescribed value is the normalisation of V.*

*Proof.* (a) (Convention: R_abcd=g_acg_bd-g_adg_bc on the unit sphere.) V is null and Killing, so V^b∇_aV_b=V^b∇_bV_a=0, ∇_a∇_bV_c=-R_bcadV^d, and 2𝖯(V,V)=Ric(V,V)=∇_bV_c∇^bV^c. Differentiating the last equation and decomposing the curvature into C and 𝖯 one gets ∇_a(𝖯(V,V))=-C_bcadV^d∇^bV^c-2𝖯(V,∇_aV).
On the other hand L_V𝖯=0 gives ∇_a(𝖯(V,V))=A_abcV^bV^c+𝖯(V,∇_aV). Elimination of 𝖯(V,∇_aV) gives (8.5a). If the metric is conformally flat, C=0 and A=0.
(b) 𝖯(V,V)=⅛(dV♭)_μν(dV♭)^μν by the proof of (a). For (8.5) V♭=-2(dφ^1+ηdφ^2), and the contraction is 128/χ_0²; […]
(c) χ_0'=0 by (b). For constant χ_0 let E=χ_0G_∞''+8γ_11+16β'. Then C(V,m_1,V,m_1)=8E/(3χ_0²), and if E=0, then C(V,m_1,m_1,m_2)=-(2G_∞/χ_0)(β''+2γ_11') and C(∂_η,m_1,∂_η,m_1)=-¼γ_11''; if these three vanish, so do all components of C (computer algebra with arbitrary functions).
By (8.5b) γ_11 is linear, β quadratic and G_∞ a cubic polynomial. As A(0,η) is smooth on [-1,1], G_∞=0 and G_∞'=G' at η=±1; so G_∞=G. Then (8.5b) leaves only the constants γ_11(0) and β(0) free. The substitution t→t+c_iφ^i adds -4c_1 to γ_11 and 2c_1η-2c_2 to β, so it changes these two constants arbitrarily; and the boundary metric of CCLP is of this form, being conformally flat. γ_22 follows from γ(e,e)=χ_0G_∞/4. ∎

[…] (Lemmas 8.4 and 8.4a omitted)

### 8.4 Proof of Theorem 8
*Extension.* By §7.3 for ρ≤ρ₀ and Proposition 8.2 for ρ≥ρ₀, g_{s,ε} is defined and analytic on 0<ρ<∞, -1≤η≤1 for |ε|<ε₁, and all variables converge uniformly to those of CCLP as ε→0. In terms of (7.2) (g relative to g_NH), G^{ij}>0 is equivalent to 1+W_tt+W_t>0 and 𝒟>0. The functions F̃·(1+W_tt+W_t), F̃·𝒟 (both equal to 1 for CCLP) and
24ρf^{-1}/(1+ρ) are uniformly close to their positive CCLP values, after reducing ε₁. (At infinity: 24f^{-1}=6χ+ν(Z+4z-4+G'') with Z=2Ψ+(2/3)kζ², νz=yζ.) The axes are smooth by the argument of §7.3, which is local in ρ; the constants in ω are those fixed there.

*Causality.* The function 𝒬=(1+ρ)(1-f³|ω|²_h)=(1+ρ)det g(m_i,m_j)/(f^{-2}det G_ij) extends continuously to [0,∞]×[-1,1] (at ρ=0 by analyticity, at ρ=∞ by (8.5), on the axes because numerator and denominator have simple zeros there), uniformly in ε. For CCLP with a=b it is positive:
with a=1/(1+β̂), β̂>0, the numerator of g(∂_ψ,∂_ψ) is a polynomial in ρ,s,β̂ with positive coefficients, and g(∂_ψ,∂_ψ)/ρ→as/4 (`check_ctc.py`). So 𝒬>0 for small ε. Then g(m_i,m_j) is positive definite off the axes and g^{tt}=-f^{-2}(1-f³|ω|²_h)<0: t is a time function, so there are no closed causal curves.
The region ρ>0 is the domain of outer communication: V+small multiples of ±∂_ρ are timelike for finite ρ and the end ρ→∞ has a regular timelike conformal boundary, so every point is connected to infinity by timelike curves in both directions; and ρ=0 is a null surface with normal V, which future-directed causal curves can cross only towards ρ<0 (c>0 in (7.5)).

*Boundary data.* The first-order term W^{(1)} is explicit. The operator 𝒟_F:=∂_tF̃∂_t commutes with 𝒜 and T, so by (5.1) 𝒫 is L_N with n² replaced by 𝒟_F. Hence for any (a,b)∈ℰ_N and L_Nq=0, n=N-1,

    W=φ_n(ρ)q(η) ,   φ_n=ρ^n ₂F₁(n,n+1;2n+1;-sρ) ,   𝒟_Fφ_n=n²φ_n ,                                                            (8.7)

solves the linearised equation exactly on the whole CCLP background (`check_linear.py`; φ_1=(2/s)(1-log(1+sρ)/(sρ))). For g_{s,ε} this gives W^{(1)}=φ_mP_k. As ρ→∞

    φ_n = binom(2n,n) s^{-n} [ 1 - (n²/s)(log ρ)/ρ + O(1/ρ) ] ,   1/G_∞ = 1/G + ε binom(2m,m)s^{-m} P_k''(η) + O(ε²) .        (8.8)

By (8.2), i=1, the coefficient of (log ρ)/ρ in W is 1/s-1/χ_0(η). It is an analytic function of ε, and its first-order term -(m²/s)binom(2m,m)s^{-m}P_k(η) is not constant, because k≥1. So, reducing ε₁, for 0<|ε|<ε₁ χ_0 is not constant: f has no constant limit at infinity, and by Lemma 8.3a the boundary metric is not conformally flat. In particular the boundary data are not those of global AdS5.
[…]
(By scaling, ε₁(s)=s^m ε₁(1).)

[…] (Proposition 8.5, §8.5 and §§9–14 omitted)
