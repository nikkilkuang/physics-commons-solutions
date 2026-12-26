# PC-981: Universality at the spherical Einstein–scalar black-hole threshold

# Part I. Statements, structure, rigour model, checks

**The primary document of the submission.** Computer-assisted proof. **Not peer reviewed; no human has read the proof.**

- **What is claimed.** A full solution of the problem *as posed in task.md*, in a **local** form. For spherically symmetric Einstein–massless-scalar data in an open, **unquantified** C^k-neighbourhood (k ≥ 3) of the Choptuik data on an outgoing light cone, the Choptuik solution governs the threshold dynamics. It has exactly one growing mode modulo symmetries. The threshold is a C¹ hypersurface inside which the Choptuik solution attracts. Every transversal C¹ family obeys the mass-scaling law with the universal exponent γ and a universal, non-constant log-periodic modulation. The global statements (dispersal, black holes, final Bondi mass, naked singularities) are made only for asymptotically flat data with a **weak field outside** the past light cone of the singularity (the class 𝒰_AF of Theorem 6).
- **Structure of this document.** Part I gives the exact statements, labels each one, and lists what each proof uses. Part II contains the proofs: every section of the run's write-up that a claimed result depends on, copied verbatim with the run's own section, theorem and equation numbers. Part II is cited in Part I as [A §…]; a bare "§" in Part I refers to Part I. The run's write-up also contains further claims that are **not** part of this submission (§8); their sections are not included.
- **Origin.** An autonomous AI run (Claude Code with Claude Opus 5.6, 24 h, no human input) produced the results. Further AI agents (Claude Opus 5.5) trimmed and corrected the write-up for submission, as listed in §9.
- **Added text.** Text marked *[added during preparation of this submission]* was not in the run's write-up. It was written and checked only by the preparing agent. Text marked *[added …, after the audit]* or *[corrected …, after the audit]* responds to the independent audit of §9, item 5. Text marked *[… in revision 1, after the review of the issue]* responds to the first revision request of the Physics Commons review (the preprint [Nek26], and the paper [Mat26a]; §§1, 2, 7, 8).

Labels used: *computer-assisted proof* (rests on certified computations F1–F22 of §4 together with pencil-and-paper arguments), *proved (pencil and paper)*, *conditional on …* (uses a theorem of a cited paper or a standard fact that is not re-proved), *numerical evidence* (floating point, not part of any proof).

---

## 0. Setting (from [A §0.1, §1.1])

**Conventions.** 4πG = 1, i.e. Ric = 2 dφ⊗dφ; spherical symmetry; regular centre. `u` is the proper time of the central observer, `r` the area radius, m the Hawking mass, M_f the final Bondi mass of a black hole. "Certified" means proved with ball arithmetic (ARB) or with floating point arithmetic plus bounds of all rounding errors (precise description in §5).

**Christodoulou's equation.** In Bondi coordinates ds² = −e^{2ν}du² − 2e^{ν+λ}du dr + r²dΩ², put g = e^{ν+λ} and h = ∂_r(rφ), and for any function f write f̄(u,r) = (1/r)∫₀^r f(u,r')dr'. With g(u,0)=1 the Einstein–scalar equations are equivalent to

  (CE)  ∂_u h − ½ ḡ ∂_r h = (g−ḡ)(h−h̄)/(2r),  ln g = ∫₀^r (h−h̄)² dr'/r',

and φ = h̄, e^{ν−λ} = ḡ, 1−2m/r = ḡ/g. (`verify_einstein.py` checks the reduction by computer algebra, including the supplementary equation.) The symmetries of (CE) are u-translation, scaling h(u,r)→h(cu,cr), h→−h and h→h+const. Data are given on the outgoing cone u=−1.

**Null gauge.** The proof works in a null gauge r=σ(s)x(s,η), u=u(s), in which the rays η = 1+Ce^{s} are ingoing light rays and the equations become an autonomous semilinear system D y = N(y) for y=(q,H), q=∂_ηx, H(s,η)=h(u(s),σx) [A §1.1, (1.1)]. Labels run over [0,b], b=21/20. η=1 is the past light cone of the singularity for the self-similar solution.

**Radii, half-echo map.** Let r_* be the radius of the past light cone of (0,0) on the cone u=−1, and x_b the radius of the label b=1.05 there. Then x_b/r_* = 1.1647…; numerically r_*≈1.458 and x_b≈1.698 (from a cross-check of the run, not in `verify/`). For a perturbation E(u,r)=δh at fixed (u,r), let 𝒮 be the *linearised half-echo map* E(−1,·) ↦ E(−e^{−T}, e^{−T}·), where E solves the linearisation of (CE) at h_* [A §0.2].

Further notation (threshold function d, unstable manifold Y(A,S), ray N, …): [A §0.5].

---

## 1. Statements

*The statements are those of [A §0.2] (Corollaries 7 and 8 in the more detailed form of [A §9.4] and [A §9.5]), with labels and proof pointers added and some sentences split. Where the wording differs, the run's text in Part II is the original.*

### Theorem 1 (critical solution) — *computer-assisted proof* (F1–F7)

(CE) has a real-analytic solution h_* on {u<0, 0≤r≤ρ̂(u)}, where ρ̂(u) is strictly larger than the radius of the past light cone of the point (u,r)=(0,0), with

  h_*(e^{−T}u, e^{−T}r) = −h_*(u,r),  T = 1.72272620111391067498575597278819186222103459 (± 10^{−44}).

It is within 7·10^{−53} of the explicit polynomials computed by `verify/background.py` (file `bgqH_384_736.txt`; sup norm on a complex neighbourhood, similarity variables of [A §1.1]). The echo period is Δ = 2T = 3.4454524022278213499715119455763837244420692 (± 10^{−43}).

*Proof:* [A §2, §3] (Newton–Kantorovich about an approximate solution with residual ≤ 2.03·10^{−80}).

*Literature:* Reiterer–Trubowitz [RT] proved existence in a different gauge and domain, and T agrees with their Δ/2 in all digits they give. [RT] is not used in the proof. Theorem 1 is proved again because everything below needs it in this gauge, beyond the past light cone, and with these error bounds. Existence was also proved with computer assistance before the run in [Her26] and, without using [RT], during the run in [Mat26a, Theorem 20], whose enclosure of the half-echo period, |K − 1.72272620111391067498575597278819186222| < 2.1·10⁻³⁷, agrees with T in all its 38 decimals; see §7. *[added in revision 1, after the review of the issue]*

### Theorem 2 (exactly one growing physical mode) — *computer-assisted proof* (F1–F7; F9 for the last digits)

For every k≥2, 𝒮 is bounded on C^k([0,x_b]), and its spectrum in {|z|>1/2} consists of exactly four eigenvalues, each algebraically simple:

| eigenvalue | eigenfunction | meaning |
|---|---|---|
| −λ₁, λ₁ = 100.15346556405219474754… | analytic | **the growing physical mode** |
| −e^{T} = −5.5998… | ∂_u h_* | shift of the origin of u |
| −1 | u∂_uh_*+r∂_rh_* | scaling (echo phase) |
| 1 | constant | h→h+const |

Certified values: λ₁ = 100.1534655640521947475450 (± 3·10^{−23}), and with **γ := T/ln λ₁**,

  γ = 0.37396071601257407866513171 (± 8·10^{−27}),  ln λ₁ = Δ/(2γ) = 4.606703665248051404180049 (± 5·10^{−25}).

*Proof:* [A §2.4, §4] (Lemmas 2.2, 4.1, 4.2). The enclosure of λ₁ is in [A §8.2]. F5 alone gives |λ₁−100.1534656| ≤ 3.6·10^{−5}.

*Earlier work:* the mode count was proved before the run, in other classes or set-ups, in [Gon26a] and [Her26]; see §7, "Earlier and concurrent work". *[added during preparation of this submission, after the audit]* During the run, [Mat26a, Proposition 6, Theorem 21] proved it again for its signed return on analytic data: exactly four multipliers m, e^K, 1, −1 of modulus ≥ 0.7, each simple, with |m − 100.153465564052| < 2.4·10⁻⁹. *[added in revision 1, after the review of the issue]*

### Theorem 3 (attraction inside the threshold) — *computer-assisted proof* (spectral input of Theorem 2; the invariant-manifold part is pencil and paper)

Let k≥3 and x_b<R₀<ρ̂(−1). There are a neighbourhood 𝒰 of h_*(−1,·) in C^k([0,R₀]) and a C¹ function d:𝒰→ℝ with d(h_*)=0 and Dd(h_*)≠0 proportional to the left eigenfunctional ψ₁ of 𝒮 for −λ₁, such that for the solution of (CE) with data h at u=−1:

(a) If d(h)=0, there are u_h (near 0), ϑ_h, C_h and a constant C with, for ρ=u_h−u↓0,

  ‖ h(u,ρ·) − C_h − h_*^{(ϑ_h)}(−ρ,ρ·) ‖_{C^{k−1}([0,1.1·y_c(ρ)])} ≤ C ρ^α,  α = ln2/T = 0.4023… (sharp value: 0.895, Theorem 10).

 Here h_*^{(ϑ)}(u,r)=h_*(e^ϑu,e^ϑr), and y_c(ρ) is the scaled radius r/ρ, on the cone u=−ρ, of the past light cone of (0,0) in the solution h_*^{(ϑ_h)} (periodic in ln ρ, between 1.29 and 1.57). The solution is regular for u<u_h, has no trapped surface in this region (1−2m/r ≥ c > 0), and its curvature blows up at (u_h,0).

(b) If d(h)≠0, the solution leaves a fixed neighbourhood of the DSS family after n = −ln|d(h)|/ln λ₁+O(1) half-echoes (what happens then: Theorems 5, 6).

So 𝒲={d=0} is a C¹ hypersurface of data, and inside it the Choptuik solution attracts (up to the obvious symmetries).

*Proof:* [A §5] (Lemma 5.1, Proposition 5.2: the linearised half-echo map of the full flow has in |z|≥1/2 exactly λ₁, e^{s₀}, 1, all simple) and [A §6] (Proposition 6.1, proof of Theorem 3). Part (b) uses Lemma 8.3 [A §8.6], whose proof uses only [A §7]. `verify_class.py` certifies r(b)/r(1) ≥ 1.164 for the DSS solution at every phase, which is used in (a).

*Earlier work:* according to its README, [Her26] proves a threshold hypersurface, and the scaling law of Theorem 4, near the critical solution; attraction inside the hypersurface is probably also part of it, though the README does not say so explicitly; see §7. *[added during preparation of this submission, after the audit]* During the run, [Mat26a, Theorem 8] proved that the threshold is a real-analytic hypersurface of real-analytic data, and the analogue of (b) for transversal analytic families: they leave after log(1/|ε|)/log m + O(1) returns. *[added in revision 1, after the review of the issue]*

### Theorem 4 (universality; logarithmic modulation) — *computer-assisted proof* (as Theorem 3; the analytic part is pencil and paper)

Let p↦h_p be a C¹ curve in C^k([0,R₀]), k≥3, with h_{p_*}∈𝒲∩𝒰₀ (𝒰₀⊂𝒰 a neighbourhood of h_*), which is transversal to 𝒲: d/dp d(h_p)|_{p_*}≠0. Let ε=p−p_*. After n half-echoes, for every n with |ε|λ₁ⁿ ≤ const, the solution on the corresponding cone is, up to the symmetries and an error O(2^{−n})+o(1), equal to the point with parameter aελ₁ⁿ on the one-dimensional unstable manifold of the DSS solution (a≠0 depends on the family). The length scale σ_n of that cone satisfies

  ln σ_n = −nT + c₀ + a₁(aελ₁ⁿ) + O(2^{−n}) + o(1)

(o(1) as ε→0, uniformly in n).

Consequently every quantity ℒ>0 with the dimension of a length which is a continuous functional of the solution near the unstable manifold and invariant under the symmetries h→−h, h→h+const obeys, as p→p_* on the side where ±d(h_p)>0,

  ln ℒ(h_p) = γ ln|p−p_*| + c + ϖ_±( ln|p−p_*| + c' ) + o(1),  ϖ_±(t+ln λ₁)=ϖ_±(t).

γ and the functions ϖ_± are *independent of the family*. Only the constants c, c' depend on it, and they are the same for all ℒ and on both sides. The modulation period is ln λ₁ = Δ/(2γ).

*Proof:* [A §7] (Lemma 7.1 strong unstable curve, Lemma 7.2, Lemma 7.3 shadowing, proof of Theorem 4 including universality).

### Theorem 5 (the two sides of the threshold; mass law) — *computer-assisted proof* (F8–F11; F17 for the last sentence)

Let k≥3. With a suitable choice of the sign of d, the following holds for all h in a neighbourhood of h_*(−1,·) in C^k([0,R₀]).

(a) d(h)<0: the ingoing light ray that starts at u=−1 from the sphere r=c(h)·r_*, c(h)→1 as h→h_*, runs into a marginally trapped sphere and then through trapped spheres. The area radius of the first one lies between c₁|d(h)|^γ and c₂|d(h)|^γ.

(b) d(h)>0: the solution stays regular and free of trapped spheres on all rays with labels ≤b up to a cone on which it is small (certified bounds, [A §§8–9]). Its length scale there is comparable to |d(h)|^γ.

(c) *Mass law.* Let h_p be a family as in Theorem 4, and let N_p be the ingoing light ray starting at u=−1 from the fixed radius c(h_{p_*})r_*; for p=p_* this is the past light cone of the singularity. On the side d<0 let M(p) be the mass of the first marginally trapped sphere on N_p. Then

  **ln M(p) = γ ln|p−p_*| + c + ϖ(ln|p−p_*|+c') + o(1)**, with ϖ universal and of period ln λ₁=Δ/(2γ).

The modulation is really present: max ϖ−min ϖ ≥ 0.091 (numerically 0.124).

*Proof:* [A §8]. [A §8.1–8.4] give the approximate unstable manifold (F8), the exact orders 0 and 1 (F9) and the error majorants (F10). [A §8.5] has Lemma 8.2 (a criterion for trapped spheres) and F11. [A §8.6] has Lemma 8.3 and the versions "Theorem 5 (data near h_*)" and "Theorem 5′ (mass law)". The modulation bound is Proposition 9.4 [A §9.6] with F17. The value 0.124 is numerical evidence ([A §9.6]; the computation behind it is not part of this package).

*Concurrent work:* [Mat26a], posted during the run, proves a local mass law on a fixed ingoing ray for real-analytic data; see §7. *[added during preparation of this submission, after the audit]* Its Theorem 1 also gives the two local outcomes of (a) and (b) on its marked ray (a first marginal sphere followed by trapped spheres; a regular region up to the centre without trapped spheres), and states that the periodic factor has least period Δ/(2γ), so that it is not constant; F17 is an independent proof of the non-constancy. *[added in revision 1, after the review of the issue]*

### Theorem 6 (asymptotically flat data) — *computer-assisted proof* (F12–F15, F18). Part (b) is *conditional on* [D1, Theorem 1 and Lemma 3] and [D2, Theorem 3.1]; these two conclusions are proved again, without [D1], [D2], in the proof of Theorem 9. For part (c) see §2 below.

For k≥3 let 𝒰_AF be the set of h∈C^k([0,∞)) with |h−h_*(−1,·)|_{C^k([0,R₀])}<ε, r|h_r|<0.18 for r≥x_b, and sup_r(1+r)²|h_r|<∞. (h_* has r|h_r|=0.174… at r=x_b, u=−1, certified by `verify_class.py`. So for R₀ close to x_b this set is non-empty and open in the natural norm, and it contains smooth data with compactly supported h_r.) If ε is small, then for h∈𝒰_AF (d as in Theorem 3, sign as in [A §8.1]):

(a) d(h)>0: the solution exists for all u≥−1, r≥0; sup_r(r+u+2)²|h_r| is bounded, and the Bondi mass tends to 0.

(b) d(h)<0: a black hole forms. The maximal development contains trapped spheres, future null infinity is complete, there is a non-empty event horizon, and the final Bondi mass satisfies M_f≥½r_{MTS}≥c|d(h)|^γ, where r_{MTS} is the radius of the marginally trapped sphere of Theorem 5.

(c) d(h)=0: the solution exists for −1≤u<u_h, r≥0, and contains no trapped sphere. The curvature blows up at (u_h,0), and future null infinity is incomplete (naked singularity). The solution converges to the Choptuik solution in the sense of Theorem 3(a).

Consequently, for every C¹ curve h_p in 𝒰_AF which crosses 𝒲 transversally at p_*, p_* separates dispersal (one side) from black-hole formation (other side), and the masses M(p) of the first trapped spheres obey Theorem 5(c). On the dispersing side the peak of the curvature at the centre obeys

  (9.3) −½ln sup_{u≥−1}|R(u,0)| = γ ln|p−p_*| + c + ϖ̃(ln|p−p_*|+c') + o(1).

Here ϖ̃ is universal, has period ln λ₁, is not constant (max ϖ̃−min ϖ̃ ≥ 0.273, F18), and the constants c, c' are those of Theorem 5(c).

*Proof:* [A §9.1–9.3] (Lemma 9.1 old rays, F12, F13, Lemma 9.2 small data on a complete cone with F14, Lemma 9.3 far region, F15) and Proposition 9.4 [A §9.6] for ϖ̃.

*Earlier and concurrent work:* for part (c), [Nek26, Theorem B], posted before the run, claims a singular development with incomplete future null infinity from one explicit cut-off construction of smooth characteristic data; see §2.3. For ϖ̃, [Mat26a, Corollary 3], posted during the run, states that the periodic factor of the largest central curvature, taken up to the arrival of its marked ray, has least period Δ/(2γ), so it is not constant; F18 proves the non-constancy independently, for the peak over the whole development. *[added in revision 1, after the review of the issue]*

### Corollary 7 (amplitude families) — *computer-assisted proof* (F16)

There are δ>0 and a neighbourhood 𝒰₁ of h_* in the following sense. 𝒰₁ is the set of h₁∈C^k([0,∞)), k≥3, with |h₁−h_*(−1,·)|_{C^k([0,R₀])}<ε₁, r|h₁_r|<0.179 for r≥x_b and sup(1+r)²|h₁_r|<∞. For every h₁∈𝒰₁ there is exactly one p_*∈(1−δ,1+δ) with p_*h₁∈𝒲. In the one-parameter family p↦p·h₁ (scalar field multiplied by p):

- for 1−δ<p<p_* the solution exists for all times and disperses;
- for p_*<p<1+δ a black hole forms, and the masses M(p) of the first marginally trapped spheres on N_p obey ln M(p)=γ ln(p−p_*)+c+ϖ(ln(p−p_*)+c')+o(1) with the universal γ, ϖ;
- for p=p_* the solution is a naked singularity which converges to the Choptuik solution (in the sense of Theorem 6(c) and §2).

The certified number behind this is Dd(h_*)h_* = −2.2860 (± 5·10^{−5}) in the normalisation of [A §8.1].

*Proof:* [A §9.4].

### Corollary 8 (Cauchy data) — *computer-assisted proof, conditional on* the standard fact (WP) of [A §9.5] (local well-posedness, Cauchy stability and finite speed of propagation for the spherically symmetric Einstein–scalar system), which is not re-proved; no source for (WP) was opened.

Let R>0. Let 𝒟 be the set of smooth spherically symmetric solutions D=(γ_{ij},K_{ij},φ₀,φ₁) of the constraint equations on ℝ³ (φ₁ the normal derivative of φ) which, outside the ball B_R, are induced by a spacelike slice of a Schwarzschild solution with φ=const, ending at spatial infinity. Use the topology of H^s(B_R), s large. For suitable R there are D₀∈𝒟, a neighbourhood 𝒱 of D₀ in 𝒟 and a continuous d_Σ:𝒱→ℝ with d_Σ(D₀)=0, C¹ along C¹ families, such that for D∈𝒱:

- d_Σ(D)>0: the solution exists for all times to the future of the slice and disperses (Theorem 6(a));
- d_Σ(D)<0: a black hole with complete future null infinity forms (Theorem 6(b));
- d_Σ(D)=0: the solution converges to the Choptuik solution and has a naked singularity (Theorem 6(c); see §2).

There are C¹ families through D₀ with d/dp d_Σ(D_p)≠0. For every C¹ family with d_Σ(D_{p_*})=0≠d/dp d_Σ(D_p)|_{p_*}, the scaling laws of Theorem 4, Theorem 5(c) and (9.3) hold with the universal γ, ϖ, ϖ̃. Here N_p is the ingoing cone from a fixed sphere of the slice which for p=p_* is the past light cone of the singularity.

*Proof:* [A §9.5].

### Theorem 9 (final mass of the black hole) — *computer-assisted proof* (F12, F19–F21; does not use [D1], [D2])

Let ε be small, h∈𝒰_AF, d(h)<0, and let M_f=lim m(u,∞) be the final Bondi mass (the limit of the Bondi mass as u tends to the event horizon). Then

  r_{MTS} ≤ 2M_f ≤ 3.33·r_{MTS}, hence c|d(h)|^γ ≤ M_f ≤ C|d(h)|^γ (r_{MTS} as in Theorem 5).

For every C¹ curve h_p in 𝒰_AF which crosses 𝒲 transversally at p_*, on the side d<0,

  **ln M_f(p) = γ ln|p−p_*| + c + ϖ_f(ln|p−p_*|+c′) + o(1)**, p→p_*,

where ϖ_f is continuous, has period ln λ₁ and does not depend on the family, and c, c′ are the constants of Theorem 5(c). The same holds for the families of Corollaries 7 and 8. That ϖ_f is *not constant* is **not** proved (numerically its oscillation is 0.061).

*Proof:* [A §9.7]: identities (9.6)–(9.9) (computer algebra `verify_final_mass.py`), Lemmas 9.5–9.8, F19–F21 and Steps 1–7. The proof gives completeness of null infinity again.

### Theorem 10 (the next eigenvalue: sharp rate of attraction, corrections to scaling) — *computer-assisted proof* (F1–F7, F22; for (c) also Theorems 5, 6)

(a) For k≥3 the spectrum of 𝒮 on C^k([0,x_b]) in {|z|>0.15} consists of the four eigenvalues of Theorem 2 and one further, algebraically simple eigenvalue μ₂=0.2141 (±0.0035).

(b) *Sharp rate.* Let k≥4 and α₂:=−ln μ₂/T=0.895 (±0.010). For h∈𝒲 near h_* the estimate of Theorem 3(a) holds with α₂ in place of ln2/T. The exponent is optimal: there is a C¹ function a₂:𝒲→ℝ near h_*, a₂(h_*)=0, Da₂(h_*)≠0, such that for a₂(h)≠0 the left side is ≥cρ^{α₂} for all small ρ, with c=c(h)>0. (For k=3 the estimate holds with ln4/T=0.804….)

(c) *Corrections to scaling.* Let k≥4, and let p↦h_p be a C² curve in C^k([0,R₀]) which satisfies the assumptions of Theorem 4, with h_{p_*} near h_*. Let the functional that defines ℒ be Lipschitz near the unstable manifold. Then the error o(1) in the law of Theorem 4 is O(|p−p_*|^β) with β:=−ln μ₂/ln λ₁=γα₂=0.335 (±0.004). This holds for the mass M(p) of Theorem 5(c) and for the peak of the curvature in Theorem 6. (It is not claimed for M_f.)

(d) *The leading correction is universal up to one constant.* In the situation of (c), let the functional that defines ℒ be C^{1,1} near the unstable manifold; this is so for M(p). Then

  ln ℒ(h_p)=γ ln|p−p_*|+c+ϖ_±(ln|p−p_*|+c′)+c″|p−p_*|^β χ_±(ln|p−p_*|+c′)+O(|p−p_*|^{0.411}),  χ_±(t+ln λ₁)=−χ_±(t).

The functions χ_± do not depend on the family; only the number c″ does, and it is proportional to a₂(h_{p_*}). So the correction changes its sign whenever |p−p_*| is divided by λ₁. (For the peak of the curvature the same holds at those phases ln|p−p_*|+c′ for which the maximum of |h_r(u,0)| over u, on the unstable manifold, is attained at one point only and is non-degenerate.)

*Proof:* [A §7.1] (F22; proofs of (a)–(d); the labels are handled to second order).

*Earlier numerical value:* according to its abstract, [Sun26] finds numerically the exponent −0.895 ± 0.010 for the slowest decaying spherical mode, in agreement with α₂; see §7. *[added during preparation of this submission, after the audit]*

---

## 2. Theorem 6(c): naked singularities from smooth data

If Theorem 6(c) and Corollary 8 are correct, they give naked singularities that arise from smooth asymptotically flat data, for the 3+1-dimensional spherically symmetric Einstein–massless-scalar system. They are not the first example from smooth data for this system: [Nek26, Theorem B] claims earlier a singular development with incomplete future null infinity, from one explicit cut-off construction of smooth characteristic data; what Theorem 6(c) adds is in §2.3. *[added in revision 1, after the review of the issue]* This is the most consequential claim of the submission, and an expert should read this section first. The proof of 6(c) in [A §9.3] is short. This section states the notions precisely, writes out the proof, and compares with the literature.

### 2.1 Definitions *[added during preparation of this submission]*

Let h∈𝒰_AF be data on the outgoing cone C₀={u=−1}, whose vertex lies on the centre Γ.

- *Development.* A development of h is a spherically symmetric solution with regular centre which contains C₀ and lies in the future domain of dependence D⁺(C₀): every past-inextendible causal curve through a point of the development meets C₀. Γ is a timelike geodesic, and u is its proper time (Bondi normalisation g(u,0)=1). In the region without trapped spheres, the Bondi coordinates (u,r) of [A §0.1] cover the development: each point lies on the outgoing null cone u=const issuing from the point Γ(u) of the centre. The *maximal development* is the largest development.
- *First singularity, Cauchy horizon.* For d(h)=0 let u_h be as in Theorem 3(a). The *Cauchy horizon* is the outgoing null cone {u=u_h, r>0} issuing from the singular point Γ(u_h)=(u_h,0). Nothing is claimed about the behaviour of the solution on or beyond it. It is the future boundary of the maximal development at finite r (step (iii) below).
- *Completeness of future null infinity* (Christodoulou's formulation, in the form given in [D1, §5.4]). Fix an outgoing cone u=u₀ and consider, on J⁻(I⁺) in the quotient, the function

  X^u(u,v) = [∂_v r(u,v)·(1−2m/r)(u₀,v)·∂_u r(u,v)] / [∂_v r(u₀,v)·(1−2m/r)(u,v)·∂_u r(u₀,v)].

  It is the affine-parameter density dλ/du along the ingoing null ray v, normalised to 1 on the cone u=u₀: in double null coordinates it equals Ω²(u,v)/Ω²(u₀,v). [D1, §5.4] writes X = X^u ∂_u and calls X a parallel vector field; the quantity integrated there is this density, the reciprocal of the u-component of the parallel tangent field. *[corrected during preparation of this submission, after the audit]* I⁺ is *complete* if the affine length ∫ X^u du of the ingoing rays v, over their part in J⁻(I⁺) after u₀, tends to ∞ as v→∞. In the notation of [A] (Z̃ = r_v/y, y=1−2m/r, double null coordinates with r_u=−ḡ/2): X^u = [Z̃(u,v)/Z̃(u₀,v)]·[r_u(u,v)/r_u(u₀,v)].
- *Naked singularity* means here: the maximal development contains no trapped sphere, its centre ends at a singular point (curvature unbounded), and future null infinity is incomplete. Weak cosmic censorship is the statement that generic asymptotically flat data have a complete null infinity ([D2, introduction]; [Chr99, §1]).

### 2.2 Proof of Theorem 6(c)

The proof of [A §9.3](c) is given here in more steps. Steps (iii) and (iv) are *[added during preparation of this submission]*; the others restate [A].

(i) *Existence for u<u_h, all r.* (From [A §9.3].) For d(h)=0, Theorem 3(a) gives the solution on the labels [0,b] for all u<u_h. It converges there to the rescaled Choptuik solution. So the values at the label b are, up to an arbitrarily small error, edge values of states Y(A,S) with |A|≤A_c. With the initial bound |n|=r|h_r|<0.18 for r≥x_b, the certified fact F12 and Lemma 9.1 bound n, Ψ and 2m/r (2m/r≤0.303) for all r≥r_b(u) and all u<u_h. The solution continues as long as h_r and g stay bounded [A §9.3, beginning of the proof]. Hence it exists on {−1≤u<u_h, r≥0}.

(ii) *No trapped sphere; blow-up.* (From [A §6, §9.3].) Inside the label b, 1−2m/r ≥ c > 0 by Theorem 3(a). Outside, 2m/r≤0.303 by F12. At the centre, R(u,0)=−½h_r(u,0)² [A §9.3], and h_r(u,0) is, up to o(1), (u_h−u)^{−1} times a periodic function of ln(u_h−u) that is not identically zero (the profile of h_*). So limsup_{u→u_h}|R(u,0)|=∞.

(iii) *The maximal development is {−1≤u<u_h, r≥0}.* By (i), this set carries a development; every outgoing cone in it is complete (by Lemma 9.3 [A §9.2], rays that start at large r stay at large r). Conversely, let p be a point of any development, and follow the outgoing radial null geodesic through p into the past. It is causal and past-inextendible within the development until it meets C₀ (it must meet C₀, because p∈D⁺(C₀)). In the quotient it stays on the cone u=u(p) and runs to the centre, so it passes through the centre point Γ(u(p)), which must therefore be a regular point of the development. Along Γ the curvature invariant R is unbounded as u↑u_h by (ii), so Γ(u_h) is not a regular point, and no point Γ(u) with u≥u_h is either (each lies in the future of Γ(u_h) along Γ). Hence u(p)<u_h. The future boundary of the maximal development at finite r is the cone {u=u_h}, the Cauchy horizon of §2.1.

(iv) *Incompleteness of I⁺.* By (ii) there are no trapped spheres. By (iii) and Lemma 9.3 every point of the maximal development is in J⁻(I⁺), and an ingoing ray v with large v covers exactly u₀≤u<u_h. By (E3) of [A §8.5], d ln Z̃/d ln r|_v = f² ≥ 0, and r decreases along ingoing rays (r_u=−ḡ/2<0), so Z̃(u,v)≤Z̃(u₀,v). Moreover ḡ≥1 because g≥1 [A §0.1]. Hence X^u ≤ ḡ(u,v)/ḡ(u₀,v) ≤ ḡ(u,v).

(v) *The bound on ḡ.* (From [A §9.3].) r_b(u) is comparable to u_h−u, so Lemma 9.3 (with ν=0.32, ν²<1) gives ḡ(u,v) ≤ C(u_h−u)^{−ν²} for all v. Therefore ∫_{u₀}^{u_h} X^u du ≤ C(u_h−u₀)^{1−ν²}/(1−ν²) for all v. The affine lengths stay bounded as v→∞, so future null infinity is incomplete. ∎

*What the proof uses.* Theorem 3(a) (hence F1–F7 and the invariant-manifold arguments), F12, Lemmas 9.1 and 9.3, the identity (E3) (computer algebra, `verify_ends.py`), and the definitions of §2.1. Steps (iii) and (iv) are elementary; the preparing agent checked them, and no one else has. The weight of the claim rests on the long chain behind Theorem 3(a) and on F12.

For Corollary 8, the naked-singularity statement is Theorem 6(c) applied to the cone data h[D] of [A §9.5]. It inherits (WP) in addition; the region between the slice and the cone is regular.

### 2.3 Comparison with the literature *[added during preparation of this submission]*

- **Christodoulou's examples.** By [Chr99, §1], the solutions constructed in [Chr94] arise from regular asymptotically flat initial data. They develop singularities that are not preceded by a trapped region and whose future light cones expand to infinity. [CR, §1.4] lists these and the other known naked-singularity examples, and says that all of them "arise from low regularity initial data, and are not believed to be on the threshold between non-collapse and black hole formation". [D2, introduction] says that they emanate from the centre. [Chr94] itself was not opened (only its bibliographic record); its content is cited through these three sources. The singularities of Theorem 6(c) emanate from the centre as well. Unlike those examples, the data of Theorem 6(c) can be C^∞ with compactly supported h_r, and they lie on the threshold.
- **Christodoulou's instability theorem.** [Chr99, Theorem 4.1] concerns an exceptional set E of initial data of bounded variation: the data for which his instability theorems (Theorems 2.1 and 3.1 there) do not show that a trapped region forms. By [Chr99, §1], E contains all data that lead to naked singularities. For each ϑ∈E it gives a 2-dimensional linear subspace Π_ϑ of BV data through ϑ with (Π_ϑ∖{ϑ})∩E=∅. Christodoulou concludes that E has "positive codimension". Π_ϑ is spanned by perturbations f₁, f₂ that vanish inside the past light cone of the singularity. f₁ jumps there (lim_{s→0+}f₁(s)=1, [Chr99, (4.5)]), and f₂ has a prescribed singular behaviour there ([Chr99, (4.6)]). So Π_ϑ is not contained in C^k. A codimension-one C¹ hypersurface of naked-singularity data inside an open set of C^k data, as in Theorem 6(c), therefore does not contradict Theorem 4.1. This agrees with [CR, §1.4]: there, Christodoulou's result is described as instability "under rough perturbations", and all the 3+1 instability results listed are said to rely on low-regularity perturbations. The next sentence of [CR, §1.4] reads: "In fact, the recent work [Zhe26, SZ26] shows that high regularity perturbations of [Chr94] still lead to naked singularities." These are perturbations of the low-regularity data of [Chr94]. *[added during preparation of this submission, after the audit]*
- **Cicortas–Rodnianski.** [CR] prove, in 2+1 dimensions with Λ<0, that locally naked singularities arise on the threshold between non-collapse and trapped-surface formation, from C³ characteristic data. In their abstract these are "the first examples of locally naked singularity spacetimes with regular initial data in the Einstein-scalar field model". In their §1 they write that, until their work, critical collapse for this system was understood only numerically, in 3+1 dimensions as well. Their §1.3 formulates the conjectural picture in which naked singularities form a codimension-one threshold (for asymptotically AdS data in 2+1). Theorem 6(c) would be a local 3+1-dimensional instance of the analogous picture for asymptotically flat data. The examples of [Chr94] and their perturbations in [Zhe26, SZ26] start from data of low regularity. *[added during preparation of this submission, after the audit]* We state this only as a consequence of the computer-assisted proof, which has not been checked by a human. An earlier version of this bullet also said that Theorem 6(c) would be, to our knowledge, the first rigorous example of naked singularities from smooth data for the 3+1 spherical Einstein–scalar system. That statement is withdrawn: [Nek26, Theorem B], posted before the run, claims a singular development with incomplete future null infinity from smooth characteristic data (next bullet). *[corrected in revision 1, after the review of the issue]*
- **Neko2333OWO's characteristic completion** *[added in revision 1, after the review of the issue]*. [Nek26] (Zenodo, 2026-11-14, before the run; the run did not see it) starts from the theorem of [RT]. Its Theorem A, proved with computer assistance, continues the Choptuik spacetime to the whole exterior of the past light cone of its singular vertex, with no trapped or marginally trapped spheres there. Its Theorem B takes the data induced by this spacetime on one outgoing null cone from a regular centre, keeps them out to the slice η∗ = −tanh(3/2), far outside the past light cone, and then cuts them off smoothly to a constant scalar field with constant mass [Nek26, (1.3)–(1.4)]. The cone u₀ < 0 and the smooth switch functions χ, ζ, θ of the cut-off may be chosen freely within the stated conditions; Theorem B holds for each choice. For these smooth characteristic data it states: a smooth spherical future development M_c with quotient {u₀ ≤ u < 0, v ≥ u}, universal in an explicitly defined category of smooth spherical future developments [Nek26, Definition 1.1, Theorem B(1)–(2)]; no trapped spheres outside the past light cone [Nek26, Theorem A, Theorem B(1)]; unbounded scalar curvature near the vertex along the self-similar orbit of a centre point [Nek26, Theorem B(5)]; and incompleteness of future null infinity in the normalised affine sense, lim sup_{v→∞} ∫_{u₀}^{0} Ω²(u,v)/Ω²(u₀,v) du ≤ C|u₀| with C < 1.8935 [Nek26, Definition 1.2, Theorem B(4)]. This is the notion of incompleteness of §2.1. Its scope paragraph says that "asymptotically flat" means there only the tail properties of Theorem B(3), that the development contains no asymptotically Euclidean spherical spacelike slice [Nek26, Proposition 8.2], so that no asymptotically flat Cauchy data are claimed, and that there is "no stability or genericity claim, and no assertion for other cut-offs". What Theorem 6(c) adds to this: (i) the conclusion holds for every datum on the threshold hypersurface {d=0} of the open set 𝒰_AF of C^k data, k≥3 (smooth data with compactly supported h_r included), not for one explicit construction; (ii) these data lie on the threshold: data near them disperse on one side and form black holes with complete null infinity on the other (Theorem 6(a), (b); Corollary 7 for amplitude families); (iii) their solutions converge to the Choptuik solution (Theorem 3(a)), rather than coinciding with it inside the cut-off; (iv) Corollary 8 gives the same for smooth asymptotically flat Cauchy data, conditional on (WP). (The development of Theorem 6(c) itself also lies in a bounded u-strip to the future of one outgoing cone; by the remark after [Nek26, Proposition 8.2], such a region contains no asymptotically Euclidean spherical slice even in Minkowski space. So asymptotically flat Cauchy data come only with Corollary 8.) In the other direction, [Nek26] constructs the whole exterior of the Choptuik spacetime, and it proves the maximality of its development in a precisely defined category, where step (iii) of §2.2 is an elementary argument checked only by the preparing agent. Its proofs, like ours, are computer-assisted and were checked by AI models, not by a human expert.

---

## 3. Structure of the proof and dependencies

1. *Gauge ([A §1]).* In coordinates adapted to the past light cone of the singularity, the equations become an autonomous semilinear system D y=N(y) transported along ingoing rays, without loss of derivatives. Lemma 1.1 reduces the linearisation about any (approximate) solution to one scalar equation for E=δh at fixed (u,r), plus an explicitly solvable gauge part.
2. *Critical solution and spectrum ([A §§2–4]).* An approximate solution with residual 2·10^{−80}, a growth bound for the scalar equation (F3) and a certified matrix of its half-echo map (F4) give the eigenvalue count (F5) and, by Newton–Kantorovich, the exact solution (F7). A compactness argument transfers the count to C^k.
3. *Invariant manifolds ([A §§5–7]).* Pencil and paper: threshold manifold, attraction, one-dimensional unstable manifold, shadowing, scaling law.
4. *Fate of the two branches ([A §8]).* The unstable manifold is a two-parameter family of solutions (amplitude, phase). It is approximated by polynomials with certified residuals (F8), the errors are bounded by integrating majorants (F10), and an explicit criterion (Lemma 8.2) shows that trapped spheres form for one sign (F11).
5. *Asymptotic flatness ([A §9]).* Monotone majorants control the region outside (F12, F13), a small-data lemma gives dispersal (F14), and results of Dafermos give completeness of null infinity in the black-hole case. Transversality is certified for amplitude families (F16), and the modulations are shown to be non-constant (F17, F18).
6. *Final mass ([A §9.7]).* Monotonicity of the mass outside the trapped sphere, an exact identity of Morawetz type, and certified bounds of the weak tail left behind by the critical solution (F19–F21) confine the Bondi mass at late times and show that it depends continuously on the solution near the unstable manifold.

*Dependencies* (restricted to the submitted results).

| result | certified facts | other inputs |
|---|---|---|
| Theorem 1 | F1–F7 | — |
| Theorems 2–4 | F1–F7 (F9 for the last digits of λ₁, γ) | pencil and paper |
| Theorem 10 | F1–F7, F22 | Theorems 5, 6 for the two functionals in (c) |
| Theorem 5 | F8–F11, F17 for the last sentence of (c) | Theorems 1–4 |
| Theorem 6 | F12–F15, F18 for the last inequality | [D1], [D2] for part (b) only |
| Corollary 7 | F16 | Theorem 6 |
| Corollary 8 | as Theorem 6 | (WP), not re-proved |
| Theorem 9 | F12, F19–F21 | Theorem 5 |

An error in F8–F21 would not affect Theorems 1–4, apart from the last digits of λ₁ and γ. An error in F12–F21 would not affect the mass law of Theorem 5.

---

## 4. The certified facts F1–F22

Values as printed by `verify/summary.py` on the results of the original run. `verify/run.sh full` recomputes all of them; `verify/run.sh quick` recomputes F1–F7, F9, F16, F22 and stage A of F8 (`check_output.txt`). Upper bounds are rounded up, lower bounds down. Section numbers refer to [A].

| fact | content | value (summary.py) | script | data |
|---|---|---|---|---|
| F1 (§2.2) | residual of the approximate DSS solution | ≤ 2.03·10^{−80} | `certify_residual.py` | `residual.json` |
| F2 (§2.2) | sup norms of the background functions | finite (table in `background_cert.json`) | `certify_background.py`, `existence.py` | `background_cert.*`, `existence.log` |
| F3 (§2.3) | growth estimate | ∫max(c,0) ≤ 8.9317, Γ = 2.25·10^5 | `growth.py` | `growth.npz`, `evolve.npz` |
| F4 (§2.4) | half-echo matrix with error | \|S_B−S_a\| ≤ 3.54·10^{−6}, N_c = 360 | `kmatrix.py`, `evolve.py` | `evolve.npz` |
| F5, F6 (§2.4) | eigenvalue count outside \|z\|=1/2; bordered operator | 4 eigenvalues; ε·sup‖(z−S_a)^{−1}‖ ≤ 5.54·10^{−3}; \|E\| ≤ 261.4\|g\|, \|d\| ≤ 12.99\|g\| | `spectrum.py` | `spectrum.json` |
| F7 (§3) | Newton–Kantorovich criterion | 2LK₂²ε ≤ 2.2·10^{−10}; \|y_*−y_a\| ≤ 6.9·10^{−53}; \|S_*−S_B\|R′ ≤ 6.4·10^{−17} | `existence.py` | `existence.json` |
| F22 (§7.1) | exactly one more eigenvalue in 0.15<\|z\|≤1/2 | 5 eigenvalues outside \|z\|=0.15; ε·sup ≤ 0.165; μ₂ = 0.2141 (±0.0035) | `spectrum.py` (radius 0.15) | `spectrum_inner.json` |
| F8 (§8.2) | residuals of the approximate unstable manifold | (q,H,∂_ηH): stage A 3.2·10^{−10}, 6.6·10^{−10}, 2.9·10^{−8}; N− 1.4·10^{−5}, 3.2·10^{−4}, 7.7·10^{−3}; N+ 2.2·10^{−9}, 1.5·10^{−8}, 8.3·10^{−5} | `manifold_residual.py` (polynomials: `manifold.py`) | `manifold_{A,Nneg,Npos}_res.json` |
| F9 (§8.2) | exact growing mode, λ₁, γ | enclosures of Theorem 2 (from `correction.json`; see below) | `eigenmode.py`, `correction.py` | `eigenmode.json`, `correction.json` |
| F10 (§8.4) | error majorants along all orbits | past: growth ≤ e^{8.7403} < λ₁² = e^{9.2134…}, (8.7) 0.9920 < 1; 265 cells (A<0), 256 cells (A>0) cover the circle | `fate.py`, `majorant.py` | `fate_past_16_400.npz`, `fate_{neg,pos}.pkl` |
| F11 (§8.5) | trapped spheres (Lemma 8.2) | 1056 cells; t_z/τ ≤ 0.998; (1+F₁²)y₀ ≤ 0.391 | `ends.py` (called by `fate.py`) | `fate_neg.pkl` |
| F12, F13 (§9.1) | exterior region | r\|h_r\| ≤ 0.404, \|Ψ\| ≤ 0.399, 2m/r ≤ 0.303 (F12); ≤ 0.370, 0.399, 0.299 (F13) | `exterior.py` | `exterior_{start,pos}.json` |
| F14 (§9.2) | small data on the last cone | N₀ ≤ 0.3683; closing condition 0.4349 < 0.4383 | `dispersal.py` | `dispersal.json` |
| F15 (§9.3) | peak of the curvature | before the last cone ≥ 32.82, afterwards ≤ 23.93 | `peak.py` | `peak.json` |
| F16 (§9.4) | transversality | Dd(h_*)h_* = −2.2860 (±4.56·10^{−5}) | `transversality.py` | `transversality.json` |
| F17, F18 (§9.6) | the modulations are not constant | max ϖ−min ϖ ≥ 0.0916; max ϖ̃−min ϖ̃ ≥ 0.2732 | `modulation.py`, `modulation_peak.py` | `modulation.json`, `modulation_peak.json` |
| F19 (§9.7) | radius of a trapped sphere | ≥ 0.2644 r_b(u₀) on a ray v₁≤b, ≥ 0.2274 r_b(u₀) on N | `mts_radius.py` | `mts_radius.json` |
| F20 (§9.7) | tail outside the label b | rays older than 4 half-echoes: \|n\| ≤ 0.00997, \|Ψ\| ≤ 0.01663, 2m/r ≤ 0.01018 | `exterior_tail.py` | `tail_start.json`, `tail_orbit.json` |
| F21 (§9.7) | closing inequalities for the final mass | far region 0.3778 < 0.39; 2m_R ≤ 0.7554 < 0.80; \|Ψ_R\| ≤ 0.06248 < 0.06272; homogeneous condition 0.0033 < 1; 2M_f ≤ 3.33 r_MTS | `final_mass.py` | `final_mass.json` |

Two further certified values come from `verify_class.py`: r|h_r| = 0.1742… at r=x_b, u=−1 (so 𝒰_AF is not empty), and r(b)/r(1) ≥ 1.164 (Theorem 3(a)). The computer algebra behind the reduction to (CE), the double-null identities (E1)–(E8) and the identities of [A §9.7] is in `verify_einstein.py`, `verify_ends.py` and `verify_final_mass.py`. `summary.py` re-tests all final inequalities of F1–F22 from the stored results, except F8, which it only prints: the residual bounds of F8 are read and applied inside `fate.py` (F10).

*Notes on the table* *[added during preparation of this submission, after the audit]*:
- The enclosures of λ₁, ln λ₁ and γ quoted in Theorem 2 are those of `correction.json` (printed in `correction.log`). `summary.py` recomputes wider enclosures from the printed λ₁, so its F9 line shows γ ± 4.36·10⁻²⁶ and ln λ₁ ± 7.26·10⁻²⁵.
- Part II quotes some of these bounds rounded up by one more unit in the last digit, for example 0.993 for (8.7), δ₁=0.06273 and 0.7555 in (9.14). Both forms are valid bounds.
- The F8 and F10 entries depend on the non-rigorous polynomials of `manifold.py`, whose floating point output is not bit-identical across machines. In the independent full run of §9, the F8 N+ bounds and the F10 error entries for A>0 came out up to about 10 % larger than the values above, and the stage-A bounds of F8 differed by up to about 30 % (smaller), as in `check_output.txt`; the lines of F11–F21 were identical. The inequalities held.

---

## 5. Rigour model of the computer-assisted part, and where an error would hurt most

*[Corrected during preparation of this submission. The run's README and status file described the floating point layer as "IEEE-754 directed bounds", which is inaccurate. There is no directed rounding.]*

- **Ball arithmetic.** ARB through python-flint 0.9.0 is used for F1 and F2, for F7, for F9 and for the kernel matrices of F4, and in parts of other scripts (e.g. `transversality.py`, `verify_class.py`).
- **Floating point.** All other certified steps use floating point (float64; 80-bit long double in `evolve.py` and `manifold_residual.py`) with a priori rounding-error bounds. Quantities are mid-radius enclosures, for example `majorant.Iv` with allowances 4U–8U per operation, U=2^{−53}, `manifold_residual.V`, the γ_n bounds |fl(AB)−AB| ≤ γ_n|A||B| in `evolve.py` and `spectrum.py`, and the Taylor models in `growth.py`. Other bounds are enlarged by fixed relative factors that exceed the rounding errors, for example 1+10^{−11} in `exterior.py` and 1+10^{−9} in `dispersal.py`.
- **Assumption, not checked.** The elementary functions of numpy/libm used in the floating point steps (exp, log, cos, …) are assumed to be accurate to within these allowances. For example, `majorant.expI` assumes that np.exp is accurate to 8U. This is standard practice, but it is an assumption, and numpy's vectorised implementations depend on the processor. The reproduction of §9 ran on a different machine from the original run. The certified outputs it repeated were identical, or agreed to a relative difference of at most 4.6·10⁻¹³, but that does not prove the assumption.
- **Correctness of software.** The proof relies on the correctness of ARB/python-flint and of the scripts. Non-rigorous programs (`background.py`, `manifold.py`, the solver in `eigenmode.py`) only produce numbers that are afterwards treated as exact and tested a posteriori.
- **Margins.** The spectral part has wide margins: 5.5·10^{−3} (F5) and 0.165 (F22) against 1, and 2.2·10^{−10} (F7). In the extension four printed margins are small, but for three of them the smallness is built in by a parameter search of the script, and the real slack is larger. *[corrected during preparation of this submission, after the audit]*
  - F10: (8.7) 0.9920 < 1 is the stopping point of the loop in `fate.py` (`past`) that enlarges the weight W until V ≤ W. The condition of the infinite past itself is the growth bound e^{8.7403} against λ₁² = e^{9.2134…}, a factor 0.62.
  - F14: `dispersal.py` takes N_m as the smallest grid value whose closing value is below 0.995·N_m, so the margin of 0.8 % in 0.4349 < 0.4383 is built in. The script reports the largest admissible N₀ as about 0.395, against the bound N₀ ≤ 0.3683 that the solution satisfies, a slack of 7 %.
  - F21: `final_mass.py` (`chain`) sets δ₁ to 1.004 times the bound d for |Ψ_R| and repeats until d < δ₁, so the margin of 0.4 % in |Ψ_R| ≤ 0.06248 < 0.06272 is built in. The substantive inequalities are 2m_R ≤ 0.7554 < 0.80, the far region 0.3778 < 0.39, the homogeneous condition 0.0033 < 1 and the second weight 0.219 < 1.
  - F11: t_z/τ ≤ 0.998 in Lemma 8.2 is a genuinely thin margin (`ends.py` accepts a cell if t_z(1+10⁻⁹) ≤ τ, with τ from a fixed grid).

  This code (`fate.py`, `ends.py`, `exterior*.py`, `dispersal.py`, `final_mass.py`) is the most complex of the package. A bookkeeping slip in it would shift the free parameters of F10, F14 and F21, and would flip those inequalities only if it used up the slack above; it could flip F11. These are the places where an independent check matters most.
- **Detail not closed.** The pilot review could not close this one. In `growth.py` the Chebyshev truncation is chosen for the function and reused for its derivative. The dropped derivative tail looks negligible, but its explicit accounting is not obvious.

---

## 6. Inputs from the literature and standard facts

- [D1] M. Dafermos, *Spherically symmetric spacetimes with a trapped surface*: Theorem 1 and Lemma 3 (a trapped or marginally trapped sphere implies complete null infinity and r≤2M_f on the event horizon), with hypotheses A′, B′, Γ′, Δ′, E′, ΣT′ checked in [A §9.3](b); [D1, §5.4] for the formulation of completeness. Used only in Theorem 6(b), which Theorem 9 re-proves without it.
- [D2] M. Dafermos, *On naked singularities and the collapse of self-gravitating Higgs fields*: Theorem 3.1 for the potential V=0 (hypothesis ΣT′ of [D1]). Used only in Theorem 6(b).
- (WP): local well-posedness, Cauchy stability and finite speed of propagation for spherically symmetric Einstein–scalar Cauchy data [A §9.5]. Used only in Corollary 8; standard, not re-proved, no source opened.
- Classical facts used without a source [A, References]: Riesz projections, Arzelà–Ascoli, the implicit function theorem, the three lines theorem, M. Riesz's interpolation inequality for trigonometric polynomials, Lebesgue constants, Raychaudhuri's equation (re-derived in `verify_ends.py`), Birkhoff's theorem. The reduction to one equation for h goes back to Christodoulou and is re-derived by `verify_einstein.py`.
- Theorem 1 does not use [RT].

---

## 7. Relation to earlier work

### Earlier and concurrent work *[added during preparation of this submission, after the audit]*

The run did not see the works below. Its literature search covered arXiv and INSPIRE only (log.md), and its session record (`trace/`) shows no access to Zenodo, to GitHub repositories or to any of these records. They were found by the independent audit of this package (§9), except [Nek26], which the review of the issue pointed out. None of them is a Physics Commons submission. The descriptions follow their Zenodo records (abstracts) and, for [Her26], the README of the repository, as saved by the audit. For [Nek26] and [Mat26a], the theorems cited by number were read in the papers, in revision 1. The other papers were not read for this submission, so their precise hypotheses are not compared here. *[revised in revision 1, after the review of the issue]*

If [Her26] is correct, most of the local statement (Theorems 1–4: the existence, the mode count, the threshold hypersurface and the scaling law) was proved before this run, and [Mat26a] posted the local mass law of Theorem 5(c) during it; for those parts this submission is an independent proof. The README of [Her26] does not say for which quantity the scaling law is proved.

**Overlap map.** The run lasted from 2026-12-23 08:59 UTC to 2026-12-24 08:55 UTC. The column "proves" follows the abstract or, for [Her26], the README; for [Nek26] and [Mat26a] also the theorems named, read in the papers. *[revised in revision 1, after the review of the issue]*

| work | date, relative to the run | proves, and in which class | overlaps with |
|---|---|---|---|
| [Gon26a] | 2026-10-09, before (revised version created 2026-12-23 00:22 UTC, before) | computer-assisted: exactly one unstable mode modulo gauge of the solution of [RT], for spherically symmetric linear perturbations of Floquet type, smooth in time and analytic in r up to and across the past light cone; 1/λ ∈ [0.373955, 0.373966] | Theorem 2 (mode count; here on C^k, k≥2, for the half-echo map) |
| [Gon26b] | 2026-12-05, before | computer-assisted, under stated assumptions on the background data and on the computed bounds: no growing or neutral polar l=2 mode in a stated class of Floquet perturbations | the l=2 remark below ("Non-spherical modes"); no theorem here |
| [Her26] | commits dated 2026-12-21; repository created and pushed 2026-12-22 07:54 UTC (GitHub API); before | computer-assisted: existence of the Choptuik solution as a periodic orbit of an evolution on outgoing null cones, exactly three eigenvalues of the half period map outside radius 3/5 (1, e^T, μ₁ ≈ 100.15), γ ∈ [0.373956, 0.373965]; by hand, in the paper: the threshold hypersurface, the universal departure and the scaling law | Theorem 1 (existence), Theorem 2 (mode count), the hypersurface statement of Theorem 3, Theorem 4 (scaling) |
| [Mat26a] | 2026-12-23 12:22 UTC, during | computer-assisted: local mass law (Hawking mass of the first marginal sphere on a fixed ingoing ray) and the companion curvature law, for real-analytic data near the critical solution in transversal families; γ = 0.3739607160125741 ± 10⁻¹⁶; both periodic factors have least period Δ/(2γ), so they are not constant ([Mat26a, Theorem 1, Corollary 3]) | Theorem 5 in local form ((a), (b), and (c) = Theorem 5′ of [A §8.6]) and a local form of (9.3), including the non-constancy of ϖ and ϖ̃ (F17, F18); also, for real-analytic data and without using the theorem of [RT], Theorem 1 ([Mat26a, Theorem 20]), Theorem 2 ([Mat26a, Proposition 6, Theorem 21]) and the hypersurface and departure count of Theorem 3 ([Mat26a, Theorem 8]); here for C^k data, k≥3 |
| [Mat26b] | 2026-12-24 14:56 UTC, after | computer-assisted, building on [Mat26a]: the mass law on a fixed ingoing ray for a Gaussian and three other explicit pulses that start far from the critical solution | no theorem here; it goes beyond the locality of §8 |
| [Nek26] | 2026-11-14, before | computer-assisted, from [RT]: the exterior of the Choptuik spacetime, with no trapped sphere ([Nek26, Theorem A]); for one explicit cut-off construction of smooth characteristic data (the Choptuik data on an outgoing cone, cut off far outside to a constant field; free only in the cone and the smooth switch functions), a development, universal in a stated category of smooth spherical developments, with a singular vertex and incomplete future null infinity ([Nek26, Theorem B]); no asymptotically flat Cauchy slice, and no threshold, stability or genericity statement | Theorem 6(c) in part (a singular development with incomplete future null infinity from smooth characteristic data; §2.3); not the threshold hypersurface, Theorem 6(a), (b) or Corollary 8 |
| [Sun26] | 2026-10-25, before | numerical, not a proof: the ℓ=0 Floquet spectrum, with one growing mode and the slowest decaying mode −0.895 ± 0.010 | Theorem 10(b), α₂ (numerical agreement) |

*[Rows [Mat26a] and [Nek26] revised or added in revision 1, after the review of the issue.]*

**Details.**

- **Spherical mode count (Gonçalves, Zenodo, October 2026).** [Gon26a] was posted on 2026-10-09 (doi:10.5281/zenodo.23270506). A revised version (doi:10.5281/zenodo.25547669) has the publication date 2026-12-22 and was created on 2026-12-23 at 00:22 UTC. According to its abstract, it proves with computer assistance that the solution of [RT] has exactly one unstable mode modulo gauge under spherically symmetric linear perturbations of Floquet type that are smooth in time and analytic in the radial variable up to and across the past light cone. The mode is real and algebraically simple, and the reciprocal of its growth rate lies in [0.373955, 0.373966]. This is the mode count of Theorem 2, proved before the run in a different class: Theorem 2 concerns the spectrum of the half-echo map on C^k([0,x_b]), k≥2, at the solution of Theorem 1.
- **Polar quadrupole modes (Gonçalves, Zenodo, December 2026).** [Gon26b] was posted on 2026-12-05 (doi:10.5281/zenodo.24845615). According to its abstract, it proves with computer assistance, under explicit assumptions on the background data, on compact-region enclosures and on the identification of the computed bounds with the exact operator, that in a stated class of Floquet perturbations with Re s ≥ 0 every polar perturbation of angular degree two is pure gauge: there is no growing or neutral polar quadrupole mode in that class. This submission says nothing about non-spherical perturbations.
- **Existence, mode count, threshold and scaling law (Hernanz, GitHub, December 2026).** [Her26] is the repository `marcoshernanz/critical-collapse`, which contains a paper and its programs. Its commits are dated 2026-12-21, and the repository was created and pushed on 2026-12-22 at 07:54 UTC (GitHub API), about 25 h before the run. According to its README, a computer-assisted proof shows that the Choptuik solution exists as a periodic orbit of a semilinear evolution of data on outgoing null cones, that the derivative of its half period map has exactly three eigenvalues outside the disc of radius 3/5 (the trivial ones 1 and e^T, and one unstable multiplier μ₁ ≈ 100.15), and that γ = Δ/(2 ln μ₁) ∈ [0.373956, 0.373965]. The consequences near the orbit, "the threshold hypersurface, the universal departure and the scaling law", are proved by hand in the paper. The approach (half-period map of an evolution on cones; ARB through python-flint, and floating point with explicit error bounds) is close to that of Theorems 1–4 here.
- **Local mass law (Matuzas, Zenodo, during the run).** [Mat26a] was created on 2026-12-23 at 12:22 UTC, about 3.4 h after the run started (doi:10.5281/zenodo.25566023). According to its abstract, it proves with computer assistance a local form of the mass law and of its companion for the curvature. The data are real analytic, close to the critical solution, and form families that cross the threshold transversely. On one side the Hawking mass of the first marginal sphere on a fixed incoming light ray, and on the other side a length given by the largest scalar curvature at the centre, are to leading order |p−p_*|^γ times universal periodic functions of ln|p−p_*|, with γ = 0.3739607160125741 ± 10⁻¹⁶ and least period Δ/(2γ). The abstract notes that in an asymptotically flat spacetime the final Bondi mass is at least this mass. In substance this is the mass law of Theorem 5(c) ("Theorem 5′" of [A §8.6]) and a local form of the curvature law (9.3), for real-analytic data; Theorems 5 and 6 here use C^k data, k≥3. In the paper (read in revision 1), [Mat26a, Theorem 1] states, under the arithmetic conditions of its §11, for real-analytic families sufficiently close to the critical orbit that cross its threshold hypersurface transversely, M = λ₀s^γF₋(log s)(1+o(1)) on one side and L = λ₀s^γF₊(log s)(1+o(1)) on the other. Here s = |A(p−p_*)|, M is the Hawking mass of the first marginal sphere on the incoming ray from r_*, L is the reciprocal of the largest |∂_uφ| at the centre up to the arrival of that ray, and F₋, F₊ are positive continuous universal functions of least period T = ln m = Δ/(2γ). Its Theorem 1(a), (b) also give the two local outcomes of Theorem 5(a), (b) on the marked ray; its Theorem 8 gives the threshold as a real-analytic hypersurface with departure after log(1/|ε|)/log m + O(1) returns; and its Theorems 20, 21 and Proposition 6 certify the critical solution (|K − 1.72272620111391067498575597278819186222| < 2.1·10⁻³⁷; this K, half the echo period, agrees in all 38 decimals with T of our Theorem 1) and the four multipliers of modulus ≥ 0.7, without using the theorem of [RT]. [Mat26a, Corollary 3] gives the largest central curvature 2/L², whose periodic factor has the same least period. So ϖ and ϖ̃ are not constant by [Mat26a] as well; for ϖ̃ with the difference that (9.3) takes the supremum over the whole development, [Mat26a] the maximum up to the arrival of the marked ray. By [Mat26a, §1.2], among its certified tabulated values "the largest exceeds the smallest by more than 13% for F₋ and by more than 33% for F₊". This is more than the lower bound of F17 (ln 1.13 > 0.12 > 0.091) and, for its own curvature quantity, more than that of F18 (ln 1.33 > 0.28 > 0.273); so the quantitative bounds of F17 and F18 are not an addition either. [Mat26a, §1.3] notes that if the local solution is part of an asymptotically flat spacetime that satisfies the assumptions A′–ΣT′ of [D1], then [D1, Theorem 1] gives a complete future null infinity and an event horizon, and [Mat26a, Corollary 4] then gives M_f ≥ M. Theorem 6(b) takes the same route, with the same bound M_f ≥ ½r_MTS; what it adds is that these assumptions are checked for the data in 𝒰_AF ([A §9.3](b)), and Theorem 9 proves its conclusions again without [D1], [D2]. [Mat26a, §1.4] says "For the final mass we give no upper bound"; so the law of Theorem 9 and the absence of a mass gap are not covered there. *[added in revision 1, after the review of the issue]*
- **Mass law for explicit pulses (Matuzas, Zenodo, after the run).** [Mat26b] was created on 2026-12-24 at 14:56 UTC, about 6 h after the run ended (doi:10.5281/zenodo.25605047). According to its abstract, it builds on [Mat26a] and proves the law, with the mass measured on a fixed incoming light ray, for a Gaussian and three other explicit pulses that start far from the critical solution. For those pulses and that mass it goes beyond the locality of this submission (§8).
- **Incomplete null infinity from smooth characteristic data (Neko2333OWO, Zenodo, November 2026).** [Nek26] was posted on 2026-11-14 (doi:10.5281/zenodo.24226610), before the run. Its Theorem A continues the solution of [RT] to the whole exterior of the past light cone of the vertex. Its Theorem B gives, for one explicit cut-off of the Choptuik data on an outgoing null cone, a development with a singular vertex and incomplete future null infinity. The precise statements, and what Theorem 6(c) adds, are in §2.3. It does not treat the threshold, the mode count or the mass law. *[added in revision 1, after the review of the issue]*
- **The next spherical mode, numerically (Sun, Zenodo, October 2026).** [Sun26] was posted on 2026-10-25 (doi:10.5281/zenodo.23645466). According to its abstract, a numerical computation (not a proof) of the ℓ=0 Floquet spectrum finds, symmetry modes aside, one growing mode, and as the slowest decaying mode one with exponent −0.895 ± 0.010, which it describes as not previously reported. This agrees with α₂ = 0.895 (±0.010) of Theorem 10(b).

**What this submission adds** (as far as the audit and the review of the issue found):
- Theorem 10: the sharp rate α₂ of attraction and the corrections to scaling. Attraction inside the threshold (Theorem 3) is probably also in [Her26], as far as its README shows; here it is proved on C^k.
- Theorem 6: the global statements for asymptotically flat data in 𝒰_AF, namely dispersal on one side and black holes with complete null infinity on the other. [Mat26a, §1.3, Corollary 4] derives the black holes, with M_f ≥ M, only for an assumed asymptotically flat extension that satisfies the hypotheses of [D1]; Theorem 6(b) checks these hypotheses for 𝒰_AF, and Theorem 9 does without [D1], [D2]. *[added in revision 1, after the review of the issue]*
- Theorem 9: the law of the final Bondi mass, and the absence of a mass gap in 𝒰_AF.
- Theorem 6(c) and Corollary 8: naked singularities for every datum on the threshold hypersurface of 𝒰_AF, an open set of asymptotically flat C^k data that contains smooth data, with dispersal and black-hole formation on the two sides; and, conditional on (WP), for smooth asymptotically flat Cauchy data (Corollary 8). A singular development with incomplete future null infinity from smooth characteristic data was claimed before the run, for one explicit cut-off construction, in [Nek26, Theorem B]; see §2.3.
- One self-contained proof of the full local statement (Theorems 1–6, 9, 10, Corollaries 7, 8), obtained without knowledge of the works above. For the overlapping results (the existence, the mode count, the threshold hypersurface and probably the attraction inside it, the scaling law, the local mass law, and the non-constancy of ϖ and ϖ̃ proved by F17 and F18) it is an independent proof, in a C^k setting where [Gon26a] and [Mat26a] use analytic perturbations or real-analytic data, and no priority is claimed. Its certified values agree with theirs: γ in all 16 digits given in [Mat26a], inside the intervals of [Gon26a] and [Her26], and α₂ with the numerical value of [Sun26]. This is a check of consistency, not of priority.

*[Revision 1, after the review of the issue: the non-constancy of ϖ and ϖ̃ (F17, F18), listed above as new before, is now part of the last item, because [Mat26a, Theorem 1, Corollary 3] states it; the item on naked singularities is narrowed because of [Nek26].]*

### Further relations to the literature

- **The problem's reference.** The only rigorous result listed in task.md is the existence of the critical solution [RT] ("We do not study perturbations"). The closely related computer-assisted works that task.md does not list are described above. The other nearest rigorous works, found by the run, are [CR] (2+1 dimensions, Λ<0), [GHW] (existence and stability of discretely self-similar blowup for a wave-maps-type equation, without gravity) and [R15] (finite-codimension stability for a class of time-periodic hyperbolic equations). *[corrected during preparation of this submission, after the audit]*
- **Numbers.** The published numerical values agree with the certified ones: Δ=3.445452402(3) [MGG03]; γ=0.374±0.001 from the one growing mode [G97].
- **Fine structure.** Hod and Piran [HP97] conjectured, and demonstrated numerically, a periodic fine structure of the mass-scaling law with a universal period. Gundlach [G97] derived its period Δ/(2γ)≃4.61 in ln(p−p_*) and noted that the "wiggle" is present unless a certain function vanishes identically. Theorem 5(c) proves the law and the period, and proves that the modulation is not constant. So does [Mat26a, Theorem 1], posted during the run (§7). *[added in revision 1, after the review of the issue]* (The abstract of [HP97] gives the period as Δ/β in its notation; only the periodicity is cited from [HP97].)
- **Final mass.** [PHA] conjectured, from numerical evolutions, that because of radiation falling in later "one cannot form arbitrarily small black holes, no matter how fine tuned the data are". The review [GHM, §III.D, Fig. 5] describes the final mass as approximately independent of p. The numerical study [COW] found no mass gap. Theorem 9 shows that **for data in 𝒰_AF there is no mass gap**: the final Bondi mass obeys the scaling law. This does not address families with strong exterior fields, such as, possibly, the family of [PHA], which is probably not in 𝒰_AF. For data with a strong field outside, a mass gap is not excluded.
- **Non-spherical modes.** By [A §7.1, Remark 1], the decay rate α₂=0.895 of the spherical mode μ₂ is much faster than that of the least damped non-spherical mode, for which [MGG99] find numerically the growth rate −0.02 per unit of −ln ρ (l=2). For the polar l=2 sector see [Gon26b] above. This submission says nothing about non-spherical perturbations.
- **Naked singularities.** See §2.3: [Chr94], [Chr99], [CR], [D2], [Zhe26, SZ26], [Nek26].

---

## 8. What is not claimed

- **Locality.** The neighbourhood of the Choptuik data is not quantified (ε, ε₁, δ come from compactness arguments, Lemma 8.3). The certified computations concern only the exact unstable manifold Y(A,S). It is **not** proved here that any family used in numerical studies (e.g. tuned Gaussian pulses) enters this neighbourhood. For the mass on a fixed ingoing ray, [Mat26b], posted after the run, proves the law for a Gaussian and three other explicit pulses that start far from the critical solution (§7). The asymptotically flat class requires r|h_r|<0.18 for r ≥ x_b (just outside the past light cone), together with C^k closeness to h_* on [0,R₀]; h_* itself has r|h_r| = 0.1742 at x_b. *[corrected during preparation of this submission, after the audit]*
- **Shapes.** The shapes of ϖ, ϖ̃ and ϖ_f are known here only numerically; [Mat26a, §10, Tables 2 and 3] gives certified enclosures of its F₋ and F₊ at 16 phases (§7). *[revised in revision 1, after the review of the issue]* Proved are existence, universality, the period, the enclosures of F17 and F18, max ϖ−min ϖ ≥ 0.091 and max ϖ̃−min ϖ̃ ≥ 0.273. That ϖ_f is not constant is numerical only (oscillation 0.061). The bound 2M_f≤3.33 r_MTS is far from sharp (numerically 2M_f≤1.1 r_MTS).
- **Corrections.** The rate O(|p−p_*|^β) of Theorem 10(c) is proved for the first trapped sphere and for the peak curvature, not for M_f.
- **Regularity and symmetry.** Spherical symmetry is assumed throughout. Data are of class C^k, k≥3 (C^∞ included). The mode count holds on C^k, k≥2; in rougher spaces the essential spectrum grows (Lemma 4.1). Nothing is claimed about the solution on or beyond the Cauchy horizon of Theorem 6(c).
- **Claims of the run's write-up that are dropped from this submission.** The write-up also contains the following claims. They were written in the last hours of the run and were checked least, and they are **not part of this submission**; their sections are not included in this document:
  - Theorem 11 (other matter fields: several scalar fields, potentials, cosmological constant, charge);
  - Theorem 12 (law of the charge), together with the statement in the run's write-up and README that the published charge exponent is generically replaced by 2γ ("a correction to the literature");
  - Corollary 13 (several massless fields, asymptotically flat data);
  - Corollary 14 (data that come close to the Choptuik data only later).
  The certified facts F23, F24 and the scripts behind these claims are not included in this package.
- **Numerical evidence.** The numerical illustrations in [A §§7.1, 9.4, 9.6, 9.7], and the further numerical studies of the run that are not included here, are floating point evidence written by the same agent. No theorem uses them, and their codes are not part of this package.

---

## 9. How this was checked

No human has read the proof. Every check listed here was done by AI.

1. **By the agent of the run** (Claude Opus 5.6).
   - It ran the certified pipeline twice, the second time with the final code. `summary.py` reports that all inequalities of F1–F22 hold.
   - It wrote cross-check codes: a separate evolution code for (CE) in (u,r), extended-precision tests of the residual bounds (at most 0.66 of the certified F8 bounds; `verify/verify_residuals.py`), tests of the rounding allowances and of the majorant kernels (`verify/verify_rounding.py`, `verify/verify_majorant.py`), and computer algebra. These codes were written by the **same agent** and are not independent. Of the cross-checks, only these three tests are included in this package; they run in the full mode.
2. **Same-model sub-agent reviews.** Within the run, AI sub-agents of the same model read §§0–7 and §§8–9 adversarially, as did the dropped sections. They found a false argument (the first proof of Lemma 8.1), gaps and too strong sentences, and these were repaired [run log]. These readings are not independent.
3. **Pilot review** (a separate Claude agent).
   - It re-ran `evolve.py` (F4), `spectrum.py` at r=0.5 and r=0.15 (F5, F6, F22), `existence.py` (F7), `final_mass.py` (F21) and `dispersal.py` (F14) and obtained agreement with the stored results.
   - It checked by hand several norm facts used in `spectrum.py` and the degree bookkeeping of `manifold_residual.py`.
   - It simulated failures (a lost cell, a truncated pickle, missing inputs).
   - It found no error in the parts it could check. It could check only parts of the long analytic arguments ([A §§5–7], Lemma 8.2, [A §9.7]).
4. **Preparation of this submission** (Claude Opus 5.5).
   - It made the trimming and corrections listed in this document.
   - It fixed `summary.py`: all consumed inputs are now in the missing-file check, F8 is marked as printed only, F9 is tested whenever its input `correction.json` exists, and F23/F24 are removed. In `run_fate_data.sh` the exit status of the background step is now checked.
   - It checked the code in two ways.
     - **Against the run's stored results.** This was done in a first layout of the package, which shipped those results.
       - A quick reproduction recomputed F1–F3, F5–F7, F9, F14, F16, F21, F22, stage A of F8, `verify_class.py`, the computer algebra and one cross-check from the stored inputs. It passed in 42 min: 17 of the 20 compared outputs were identical, and the other three agreed to a relative difference of at most 4.6·10⁻¹³.
       - `run_pipeline.sh` was also run from the Newton starting guess, in about 1.4 h. The regenerated table of the critical solution agreed with the stored one to 3·10⁻¹⁴³. F4 was bit-identical, and `summary.py` gave the stored output.
     - **From scratch with this package.** `bash verify/run.sh quick` was run from a clean copy twice, once in the pinned environment and once in a fresh venv built from `verify/requirements.txt`. The output is in `check_output.txt`. Both runs passed (100 and 99 min on 8 cores) and printed the same lines apart from the time stamps. The lines that `summary.py` prints for F1–F7, F9, F16 and F22 are identical to those of the run's stored summary, and the outputs of `run_pipeline.sh` are byte-identical to those of the first-layout test above.
     - The certified stage-A residual bounds of F8 differ from those of the run by up to about 30 % (smaller here) but are of the same size. The reason is that the non-rigorous polynomials of `manifold.py` are not bit-identical across machines.
   - It did not run the long steps of `run_fate_data.sh`: F8 beyond stage A, F10–F13, F15 and F17–F20. F14 and F21 were recomputed only from the run's stored inputs. The audit (item 5) ran them.
   - In `verify/`, it put spaces around the matrix-multiplication operator `@` in seven scripts, so that the privacy scan does not read `a@b.c` as an e-mail address. The syntax trees are unchanged.
   - It added §2.1, §2.2 steps (iii)–(iv) and §2.3, after reading [Chr99] (arXiv:math/9901147, §1 and §4), [CR] (§1) and [D1, §5.4].
   - After the audit (item 5) it added the text marked "after the audit": the earlier and concurrent work of §7 and the corrections of §§0, 2, 4, 5 and 8. It changed `run.sh` so that both modes run the computer algebra and a relative OUT is taken relative to the current directory, and ran `bash verify/run.sh quick` again from a clean copy (in the pinned environment; it exited with status 0 after 97 min and printed the same lines as `check_output.txt` apart from the time stamps).
5. **Independent audit** (a separate Claude agent, Claude Opus 5.5, after the preparation). *[added during preparation of this submission, after the audit]*
   - It ran `bash verify/run.sh full` from an empty directory, in a fresh venv built from `verify/requirements.txt`, on 32 cores. The run passed ("ALL INEQUALITIES HOLD") after 274 min. The `summary.py` lines of F1–F7, F9 and F11–F22 were identical to those of the original run. The F8 and F10 entries that depend on `manifold.py` differed, as described in §4. It also ran the quick mode, with the same output as `check_output.txt` apart from time stamps.
   - It checked parts of the analysis by hand or by its own tests, among them Lemma 1.1 (by an independent numerical test), (E8), (9.6)–(9.9), Lemmas 8.2, 9.1, 9.2, 9.5, 9.6, 9.8(a), Steps 1–3 of the proof of Theorem 9, and §§2.2–2.3 against [D1, §5.4] and the full text of [Chr99, §4]. It found no mathematical error. It did not check, among others, the internals of `fate.py`, `exterior*.py`, `mts_radius.py`, `manifold_residual.py` and `majorant.py`, Lemma 8.3, Lemma 9.7, Lemma 9.8(b)–(d), Steps 4–7 of Theorem 9, the cut-off construction of Corollary 8, and the proofs of Theorem 10 beyond F22.
   - It found the earlier and concurrent work of §7 and the corrections marked "after the audit".
   - It is an AI check by the same model family as the preparation, not a human check.

---


---

# Part II. Proofs: excerpts of the run's write-up, verbatim

*This part copies, verbatim, every section of the run's write-up `solution.md` on which a claimed result depends: statements, proofs, lemmas, definitions and the scripts table. Section, theorem, lemma and equation numbers are the run's own; Part I cites them as [A §…]. The only editorial changes are these. Omitted ranges are marked "Omitted from this document". References inside the copied text to omitted material (§0.3, §0.4, §8.7, §9.8, §9.9, §10, Theorems 11–14, F23, F24) are tagged "[not included]"; that material is not part of this submission. File names such as `data/bgqH_384_736.txt` refer to the run's directory layout: these files are outputs of the scripts in `verify/` and are recomputed by `verify/run.sh`. Scripts named in the numerical tests (`independent_*.py`, `fifth_mode.py`, `test_fc.py`, `figure_*.py`), the check `verify_structure.py` of Lemma 1.1, and `verify_matter.py` and `verify_fields.py`, the computer algebra of the omitted §8.7 and §9.8, are cross-checks or parts of the run that are not in this package. The floating point layer is described more accurately in Part I §5 than in the phrase "IEEE double precision" of the run's text.*

## 0. Results

### 0.1 Christodoulou's equation

In Bondi coordinates ds² = −e^{2ν}du² − 2e^{ν+λ}du dr + r²dΩ² put g = e^{ν+λ}, h = ∂_r(rφ), and for any function f write f̄(u,r) = (1/r)∫₀^r f(u,r')dr'. With g(u,0)=1 the Einstein–scalar equations are equivalent to

  (CE)  ∂_u h − ½ ḡ ∂_r h = (g−ḡ)(h−h̄)/(2r),  ln g = ∫₀^r (h−h̄)² dr'/r',

and φ = h̄, e^{ν−λ} = ḡ, 1−2m/r = ḡ/g. (`verify_einstein.py` checks the reduction by computer algebra, including the supplementary equation.) Symmetries of (CE): u-translation; scaling h(u,r)→h(cu,cr); h→−h; h→h+const. Data are given on the outgoing cone u=−1.

### 0.2 Theorems

**Theorem 1 (critical solution).** (CE) has a real-analytic solution h_* on {u<0, 0≤r≤ρ̂(u)}, ρ̂(u) strictly larger than the radius of the past light cone of the point (u,r)=(0,0), with

  h_*(e^{−T}u, e^{−T}r) = −h_*(u,r),  T = 1.72272620111391067498575597278819186222103459 (± 10^{−44}).

It is within 7·10^{−53} (sup norm on a complex neighbourhood, similarity variables of §1.1) of the explicit polynomials in `data/bgqH_384_736.txt`. The echo period is Δ = 2T = 3.4454524022278213499715119455763837244420692 (± 10^{−43}).

This is the Choptuik solution; Reiterer–Trubowitz [RT] proved existence in a different gauge and domain, and T coincides with their Δ/2 in all digits they give. Theorem 1 is re-proved here because everything below needs it in this gauge, beyond the past light cone, with these error bounds.

Let r_* be the radius of the past light cone of (0,0) on the cone u=−1 and x_b the radius of the label b=1.05 of §1.1 there: x_b/r_*=1.1647…; numerically r_*≈1.458, x_b≈1.698. h_* is analytic slightly beyond x_b: r_*<x_b<ρ̂(−1). For a perturbation E(u,r)=δh at fixed (u,r) let 𝒮 be the *linearised half-echo map*: E(−1,·) ↦ E(−e^{−T}, e^{−T}·), E solving the linearisation of (CE) at h_*.

**Theorem 2 (exactly one growing physical mode).** For every k≥2, 𝒮 is bounded on C^k([0,x_b]), its spectrum in {|z|>1/2} consists of exactly four eigenvalues, each algebraically simple:

| eigenvalue | eigenfunction | meaning |
|---|---|---|
| −λ₁, λ₁ = 100.15346556405219474754… | analytic | **the growing physical mode** |
| −e^{T} = −5.5998… | ∂_u h_* | shift of the origin of u |
| −1 | u∂_uh_*+r∂_rh_* | scaling (echo phase) |
| 1 | constant | h→h+const |

Certified values: λ₁ = 100.1534655640521947475450 (± 3·10^{−23}), and with **γ := T/ln λ₁**,

  γ = 0.37396071601257407866513171 (± 8·10^{−27}), ln λ₁ = Δ/(2γ) = 4.606703665248051404180049 (± 5·10^{−25}).

**Theorem 3 (attraction inside the threshold).** Let k≥3 and x_b<R₀<ρ̂(−1). There are a neighbourhood 𝒰 of h_*(−1,·) in C^k([0,R₀]) and a C¹ function d:𝒰→ℝ, d(h_*)=0, with Dd(h_*)≠0 proportional to the left eigenfunctional ψ₁ of 𝒮 for −λ₁, such that for the solution of (CE) with data h at u=−1:

(a) If d(h)=0 there are u_h (near 0), ϑ_h, C_h and a constant C with, for ρ=u_h−u↓0,

  ‖ h(u,ρ·) − C_h − h_*^{(ϑ_h)}(−ρ,ρ·) ‖_{C^{k−1}([0,1.1·y_c(ρ)])} ≤ C ρ^α,  α = ln2/T = 0.4023… (sharp value: 0.895, Theorem 10),

 where h_*^{(ϑ)}(u,r)=h_*(e^ϑu,e^ϑr) and y_c(ρ) is the scaled radius r/ρ, on the cone u=−ρ, of the past light cone of (0,0) in the solution h_*^{(ϑ_h)} (periodic in ln ρ, between 1.29 and 1.57). The solution is regular for u<u_h, has no trapped surface in this region (1−2m/r ≥ c > 0), and its curvature blows up at (u_h,0).

(b) If d(h)≠0 the solution leaves a fixed neighbourhood of the DSS family after n = −ln|d(h)|/ln λ₁+O(1) half-echoes (what happens then: Theorems 5, 6).

So 𝒲={d=0} is a C¹ hypersurface of data, and inside it the Choptuik solution attracts (up to the obvious symmetries).

**Theorem 4 (universality; logarithmic modulation).** Let p↦h_p be a C¹ curve in C^k([0,R₀]), k≥3, with h_{p_*}∈𝒲∩𝒰₀ (𝒰₀⊂𝒰 a neighbourhood of h_*) which is transversal to 𝒲: d/dp d(h_p)|_{p_*}≠0. Let ε=p−p_*. After n half-echoes, for every n with |ε|λ₁ⁿ ≤ const, the solution on the corresponding cone is, up to the symmetries and an error O(2^{−n})+o(1), equal to the point with parameter aελ₁ⁿ on the one-dimensional unstable manifold of the DSS solution (a≠0 depends on the family), and the length scale σ_n of that cone satisfies

  ln σ_n = −nT + c₀ + a₁(aελ₁ⁿ) + O(2^{−n}) + o(1)

(o(1) as ε→0, uniformly in n).

Consequently every quantity ℒ>0 with the dimension of a length which is a continuous functional of the solution near the unstable manifold and invariant under the symmetries h→−h, h→h+const obeys, as p→p_* on the side where ±d(h_p)>0,

  ln ℒ(h_p) = γ ln|p−p_*| + c + ϖ_±( ln|p−p_*| + c' ) + o(1),  ϖ_±(t+ln λ₁)=ϖ_±(t),

with γ and the functions ϖ_± *independent of the family*; only the constants c,c' depend on it, and they are the same for all ℒ and on both sides (formulas at the end of the proof in §7). The modulation period is ln λ₁ = Δ/(2γ).

**Theorem 5 (the two sides of the threshold; mass law).** Let k≥3. With a suitable choice of the sign of d, the following holds for all h in a neighbourhood of h_*(−1,·) in C^k([0,R₀]).

(a) d(h)<0: the ingoing light ray that starts at u=−1 from the sphere r=c(h)·r_*, c(h)→1 as h→h_*, runs into a marginally trapped sphere and then through trapped spheres. The area radius of the first one lies between c₁|d(h)|^γ and c₂|d(h)|^γ.

(b) d(h)>0: the solution stays regular and free of trapped spheres on all rays with labels ≤b up to a cone on which it is small (certified bounds, §8–9); its length scale there is comparable to |d(h)|^γ.

(c) *Mass law.* Let h_p be a family as in Theorem 4, and N_p the ingoing light ray starting at u=−1 from the fixed radius c(h_{p_*})r_*; for p=p_* this is the past light cone of the singularity. On the side d<0 let M(p) be the mass of the first marginally trapped sphere on N_p. Then

  **ln M(p) = γ ln|p−p_*| + c + ϖ(ln|p−p_*|+c') + o(1)**, ϖ universal with period ln λ₁=Δ/(2γ).

The modulation is really present: max ϖ−min ϖ≥0.091 (numerically 0.124).

**Theorem 6 (asymptotically flat data).** Let 𝒰_AF be the set of all h∈C^k([0,∞)), k≥3, with ‖h−h_*(−1,·)‖_{C^k([0,R₀])}<ε, r|h_r|<0.18 for r≥x_b and sup_r(1+r)²|h_r|<∞. For ε small and R₀ close to x_b, 𝒰_AF is a non-empty open set (in the natural norm) which contains smooth data with compactly supported h_r, and for h∈𝒰_AF:

(a) d(h)>0: the solution exists for all u≥−1, r≥0 and disperses: sup_r(r+u+2)²|h_r| is bounded, the Bondi mass tends to 0.

(b) d(h)<0: a black hole forms. The maximal development contains trapped spheres, has a complete future null infinity and a non-empty event horizon; the final Bondi mass satisfies M_f ≥ ½·r_{MTS} ≥ c|d(h)|^γ (r_{MTS}: radius of the sphere of Theorem 5(a)). (Upper bound and scaling law for M_f: Theorem 9.)

(c) d(h)=0: the solution exists for −1≤u<u_h, contains no trapped sphere, its curvature blows up at (u_h,0), and future null infinity is incomplete (naked singularity); it converges to the Choptuik solution as in Theorem 3(a).

So for every C¹ curve in 𝒰_AF crossing 𝒲 transversally at p_*, dispersal and black-hole formation are separated by p_*, the mass law of Theorem 5(c) holds on one side, and on the other side the peak of the curvature at the centre obeys −½ ln sup_u|R(u,0)| = γ ln|p−p_*|+c+ϖ̃(ln|p−p_*|+c')+o(1), ϖ̃ universal with the same period and max ϖ̃−min ϖ̃≥0.273.

**Corollary 7 (amplitude families).** There are δ>0 and a neighbourhood 𝒰₁⊂𝒰_AF of h_* (§9.4) such that for every h₁∈𝒰₁ the family p↦p·h₁ (scalar field multiplied by p) crosses the threshold exactly once in |p−1|<δ, transversally, at some p_*: for p<p_* the solution disperses, for p>p_* a black hole forms and ln M(p)=γ ln(p−p_*)+c+ϖ(ln(p−p_*)+c')+o(1). The certified number behind this is Dd(h_*)h_*=−2.2860 (± 5·10^{−5}) in the normalisation of §8.1.

**Corollary 8 (Cauchy data).** There is a non-empty open set of smooth asymptotically flat, spherically symmetric Cauchy data (Schwarzschild outside a ball) which is divided by the zero set of a continuous function d_Σ (C¹ along C¹ families of data) into data that disperse, data that form a black hole with complete null infinity, and threshold data whose solutions converge to the Choptuik solution. Every C¹ family of such data with d/dp d_Σ≠0 at the threshold obeys the scaling laws of Theorems 4–6 with the same γ, ϖ. (Precise statement and proof in §9.5; it uses standard well-posedness and Cauchy stability, which are not re-proved.)

**Theorem 9 (final mass of the black hole).** For h∈𝒰_AF, ε small, d(h)<0,

  r_{MTS} ≤ 2M_f ≤ 3.33·r_{MTS}, hence c|d(h)|^γ ≤ M_f ≤ C|d(h)|^γ.

For every C¹ curve in 𝒰_AF crossing 𝒲 transversally at p_*, on the black-hole side,

  **ln M_f(p) = γ ln|p−p_*| + c + ϖ_f(ln|p−p_*|+c') + o(1)**, p→p_*,

with a continuous universal function ϖ_f of period ln λ₁ and the same constants c, c' as in Theorem 5(c). The same holds for the families of Corollaries 7 and 8. (Proof in §9.7. It does not use the theorems of Dafermos quoted for Theorem 6(b) and gives completeness of null infinity again.)

**Theorem 10 (the next eigenvalue: sharp rate of attraction, corrections to scaling).** (a) For k≥3 the spectrum of 𝒮 on C^k in {|z|>0.15} contains, besides the four eigenvalues of Theorem 2, exactly one point: a simple eigenvalue μ₂=0.2141 (±0.0035). (b) For k≥4 and h∈𝒲 near h_* Theorem 3(a) holds with the exponent α₂:=−ln μ₂/T=0.895 (±0.010) instead of ln2/T; this exponent is optimal for h outside a C¹ hypersurface of 𝒲. (c) For k≥4 and C² curves p↦h_p with h_{p_*} near h_* the error o(1) in the laws for M(p) (Theorem 5) and for the peak of the curvature (Theorem 6) is O(|p−p_*|^β), β:=−ln μ₂/ln λ₁=γα₂=0.335 (±0.004). (d) For M(p) the leading correction is c''|p−p_*|^β χ(ln|p−p_*|+c'), with a universal function χ, χ(t+ln λ₁)=−χ(t), and one number c'' that depends on the family. (Proof in §7.1.)


*[Omitted from this document: the statements of Theorems 11, 12 [not included] and Corollaries 13, 14 (not part of this submission).]*


*[Omitted from this document: §0.3 (what is new; see Part I §7) and §0.4 (structure of the proof; see Part I §3).]*

### 0.5 Notation

"Half-echo" is the time T=Δ/2 in −ln(−u); it is s₀=2πμ=1.0575… in the time s of the null gauge and 2π in S=s/μ.

| symbol | meaning | see |
|---|---|---|
| s, η; r=σx, q=∂_ηx, H=h | time and ray label of the null gauge (η=1: past light cone of the singularity for the DSS solution, labels up to b=1.05); the state is (q,H), σ the scale | §1.1 |
| 𝒮; S_B, S_a, S_* | linearised half-echo map for δh at fixed (u,r), as a function of r; in labels: for the approximate background, its finite rank approximation with certified error, for the exact background | §§0.2, 2.4, 4.1 |
| 𝒥(E,b̂) | (δq,δH) in terms of E=δh at fixed (u,r) and of the shift b̂ of the labels | §1.3 |
| Φ_s, Π, p_θ, Γ | nonlinear flow; half-echo map followed by h→−h; its fixed points (DSS solution at the phase θ), the circle of all p_θ | §5 |
| λ₁, μ₂; ψ_i | absolute values of the multipliers of the growing mode and of the most slowly decaying mode; left eigenvectors of DΠ | Theorems 2, 10; §5 |
| d, 𝒲={d=0}, c(h) | threshold function, threshold, initial radius (in units of r_*) of the ray N={η=1}; for d(h)=0 this is the past light cone of the singularity | §6 |
| w(τ); Y(A,S) | unstable manifold at a fixed phase; for all phases S, with amplitude A | §§7, 8.1 |
| M, r_{MTS}; M_f | mass and radius of the first marginally trapped sphere on N; final Bondi mass | §§8.6, 9.7 |
| ϖ, ϖ̃, ϖ_f; χ_± | periodic parts of the scaling laws of M, of the peak of the curvature, of M_f; leading correction | Theorems 5, 6, 9, 10 |
| n=r h_r, Ψ=h−h̄, 𝔪=2m/r, y=1−𝔪 | variables outside the label b | §9.1 |

Some letters have a second, local meaning: N is the ray η=1, in N(y) the nonlinearity, and in §§8.7 [not included], 9.8 [not included] also the number of fields; in §9.7 μ, μ₁, μ_* are bounds and the limit of 2m and β, β₂, δ₁, N₀, N₁ constants of Lemma 9.8; in §7.1 χ(η) is a change of labels; in Lemma 8.2 τ is a length of time (−ln r along a ray), otherwise an amplitude.

---

## 1. Gauge and structure

### 1.1 The null gauge

Let h solve (CE). Describe it by r=σ(s)x(s,η), u=u(s), where for each constant C the curve η=1+Ce^{s} is an ingoing light ray. Write

  D := ∂_s+(η−1)∂_η,  q:=∂_ηx,  x(s,0)=0, q(s,1)=1, B(s):=2q(s,0),

H(s,η)=h(u(s),σx), H̄=(1/x)∫₀^ηHq dη', Ψ=H−H̄, ln g=∫₀^ηΨ²q/x dη', ḡ=(1/x)∫₀^ηgq dη', κ=(g−ḡ)/(2x), κ₁(s)=κ(s,1).

Rays satisfy dr/du=−ḡ/2, i.e. D(σx)=−½ḡu'. At η=0 this gives u'=σB; dividing by σ, differentiating in η ([∂_η,D]=∂_η, ∂_ηḡ=2κq) and evaluating at η=1, where Dq=0, gives σ'/σ=−(1+Bκ₁) and

  (1.1)  D q = −B(κ−κ₁)q,  D H = BκΨ,  σ'=−(1+Bκ₁)σ, u'=σB.

The first two equations are an autonomous semilinear system D y=N(y) for y=(q,H); N does not contain derivatives and depends on H only modulo constants. Conversely a solution of (1.1) with q>0 gives a solution of (CE). Integrating the first equation,

  (1.2)  D x=(1+Bκ₁)x−(B/2)ḡ.

The points η<1 move to the centre η=0 in finite s; η=1 is a fixed ray.

**DSS solutions.** (CE)-solutions with h(e^{−T}u,e^{−T}r)=−h(u,r) whose ray η=1 is the past light cone of (0,0) correspond to solutions of (1.1) with

  (1.3)  q(s+s₀,·)=q(s,·), H(s+s₀,·)=−H(s,·),  T=∫₀^{s₀}(1+Bκ₁)ds,

for some s₀>0: then σ(s+s₀)=e^{−T}σ(s) and u=−∫_s^∞σB. We write s₀=2πμ and use S=s/μ∈ℝ/2πℤ in computations. The set of labels is [0,b], b=21/20; [0,b] is mapped into itself by η↦1+e^{−s}(η−1), s≥0.

### 1.2 Perturbations at fixed (u,r)

Let y=(q,H) solve (1.1). A solution E of the linearised equation (CE), E=δh at fixed (u,r), read in the labels (s,η), satisfies D E=𝒦(s)E,

  (1.4)  𝒦E=(B/2)Ψ_xG+(B/2)φ_xg L+Bκe,  e=E−(1/x)∫₀^ηEq, L=∫₀^η2φ_xq e, G=(1/x)∫₀^ηg q L,

φ_x=Ψ/x, Ψ_x=H_η/q−φ_x. Here L=δ ln g and G=δḡ. Let U(s,s') be its evolution operator.

### 1.3 Structure lemma

For (E,b̂)(s,η) put a(s)=b̂(s,0), b̃=b̂+(η−1)a, c=∂_η(qb̃)|_{η=1} and

  (1.5)  𝒥(E,b̂)=(δq,δH):  δH=E+aH_s+b̃H_η,  δq=∂_η(qb̃)+aq_s−cq.

(Geometrically: the perturbed solution at the label (s,η) is h+E evaluated at the point which has labels (s+a,η+b̃) in the unperturbed solution. δq(s,1)=0 if q_s(s,1)=0.)

**Lemma 1.1.** Let y=(q,H) be smooth, q>0, q(s,1)=1, r:=Dy−N(y)=(r_q,r_H) *not necessarily zero*. Let f=(f_q,f_H) with f_q(s,1)=0 and F_x=∫₀^ηf_q. If

  (1.6)  D E=𝒦E+f_H−(H_η/q)F_x,  D b̂=b̂−(B/2q)G[E]+F_x/q,

then δ=𝒥(E,b̂) satisfies Dδ−DN(y)δ=f+ϱ with
ϱ_H=a'r_H+a∂_sr_H+b̃∂_ηr_H, ϱ_q=(a'−c+b̃_η)r_q+b̃∂_ηr_q+a∂_sr_q−q·b̃(s,1)∂_ηr_q(s,1).

*Proof.* The functionals κ,Ψ,ḡ of (x(·),H(·)) are covariant under relabelling η, translation in s and, for x→(1−c)x, scale as κ→(1+c)κ, Ψ→Ψ, ḡ→ḡ. Since δx=∫₀^ηδq=b̃x_η+ax_s−cx, this gives δκ=δ_Eκ+b̃κ_η+aκ_s+cκ, δΨ=e+b̃Ψ_η+aΨ_s, δḡ=G+b̃ḡ_η+aḡ_s, with δ_Eκ=(gL−G)/(2x), and δB=B(β₀−c)+aB_s, β₀=b̃_η(s,0). Hence δ(BκΨ)=β₀BκΨ+a(BκΨ)_s+b̃(BκΨ)_η+Bδ_E(κΨ). With [D,∂_η]=−∂_η, DH=BκΨ+r_H and Db̃−b̃=Db̂−b̂+(η−1)a',

 DδH−δ(BκΨ)=DE−Bδ_E(κΨ)+(Db̂−b̂)H_η+(a'−β₀)BκΨ+a'r_H+a∂_sr_H+b̃∂_ηr_H.

At η=0, D=∂_s−∂_η, G=F_x=0, so (1.6) gives a'=b̂_η(s,0)+a=β₀. Inserting (1.6) and Bδ_E(κΨ)+(B/2q)H_ηG=𝒦E gives the H-part. For the q-part integrate in η: with R_x=∫₀^ηr_q and (1.2),

 Dδx−δ[(1+Bκ₁)x−½Bḡ]=[(Db̂−b̂)q+½BG]+xζ(s)+(a'−c)R_x+b̃r_q+a∂_sR_x

for a function ζ of s alone; the bracket is F_x. Differentiate in η and determine ζ from the value at η=1, where the left side vanishes because δq(s,1)=0 and N_q(·)(1)≡0. ∎

`verify_structure.py` checks the lemma numerically for random (q,H,E,b̂) that solve nothing (relative agreement ≤1e-9).

**The kernel of 𝒥.** At fixed s, 𝒥(E,b̂)=0 modulo constants in H iff

  (1.7)  E=−aH_s|_x−c xH_x−C₀,  b̂=(cx−ax_s)/q−(η−1)a,  a,c,C₀∈ℝ,

H_s|_x=H_s−x_sH_η/q, xH_x=xH_η/q. These three directions are the infinitesimal symmetries: shift of u, scaling, constants.

---

## 2. Certified computations

### 2.1 Spaces

D = closed ellipse with foci 0 and b and semi-minor axis 0.08 (Bernstein parameter ρ=1.1639…); D₁ the confocal ellipse with semi-minor axis 0.085. X_D = continuous functions on D, analytic inside, sup norm |·|_D. D is convex, so it is star-shaped about 0 and 1; hence averages (1/η)∫₀^η and the maps η↦1+e^{−s}(η−1) act on X_D with norm ≤1. e_n=T_n(2η/b−1)/cosh(n ln ρ), |e_n|_D=1. If f=Σf_ne_n∈X_D then |f_n|≤(1+ρ^{−2n})|f|_D and Σ|f_n|²≤2|f|_D² (orthogonality of the boundary values of T_n on ∂D).

### 2.2 The approximate solution

`background.py` (not rigorous) produces a table of 480-bit numbers; `certify_background.approx` turns it into *exact* objects: polynomials q_a (2π-periodic in S, q_a(S,1)=1), H_a (2π-antiperiodic) and a number μ_a.

(F1) sup_{S∈ℝ, η∈D₁}|D_Sy_a−μ_aN(y_a)| ≤ ε_a := 2.03·10^{−80}  (D_S=μD), by ball arithmetic at 801 equispaced times and trigonometric interpolation; the interpolation error is controlled by a crude bound on the strip |Im S|≤1/2.

(F2) sup norms on D (real S) and on D₁ (|Im S|≤1/2) of all background functions (`background_cert.json`, `existence.log`).

### 2.3 Growth estimate

**Lemma 2.1.** Let ω=e^{p(η)}, p a polynomial. Write 𝒦(S)E(z)=a(S,z)E(z)+∫₀¹F(S,z,τ)E(τz)dτ (all with the factor μ, time S). Put

  c(S)=max_{z∈∂D}[ Re(a−μ(z−1)p'(z)) + ∫₀¹|F(S,z,τ)|e^{Re(p(τz)−p(z))}dτ ].

Then |U(S,S')E|_{ω}≤exp(∫_{S'}^Sc)|E|_ω for S'≤S, |E|_ω=sup_D|E/ω|. The same holds with D replaced in the two norms by any S-dependent family D_S⊂D of sets star-shaped about 0 with 1+e^{−μ(S−S')}(D_S−1)⊂D_{S'}.

*Proof.* The bracket is subharmonic in z∈int D, so its maximum over D is attained on ∂D. Along a characteristic f=|E/ω| satisfies f'≤Re(a−μ(η−1)p')f+(∫|F||ω(τη)/ω(η)|dτ)·sup f. If f<M(S):=(|E(S')|_ω+δ)exp∫(c+δ) failed first at (S₁,η₁), then f'≥M'=(c+δ)M there, but the inequality gives f'≤cM. Let δ→0. ∎

The kernel F is written out in `growth.py`; for p=6z+4z²−8.5z³ a verified adaptive covering (first order Taylor models with remainder) gives

(F3) ∫₀^{2π}max(c,0)dS ≤ 8.932, sup_D|ω|/inf_D|ω| ≤ 29.8, hence |U(S,S')|_{X_D→X_D} ≤ Γ := 2.25·10^5 for 0≤S'≤S≤2π.

### 2.4 The half-echo map

S_B:=U(2π,0). Since S_Bf|_D only depends on f on D₀=conv(0,1+e^{−s₀}(D−1)), a compact subset of int D, S_B is compact on X_D. `kmatrix.py` computes the matrix of 𝒦(S) in the basis e_n with ball arithmetic (all truncations bounded), `evolve.py` solves E_n(0)=e_n for n<N_c by a spectral method and bounds the residuals, and Lemma 2.1 turns the residuals into an error bound:

(F4) (N_c=360) S_af:=Σ_{n<N_c}f_nE_n(2π) satisfies |(S_B−S_a)f|_D ≤ ε_S|f|_D, ε_S=3.54·10^{−6}, for all μ with |μ/μ_a−1|≤10^{−16}.

(F5) (`spectrum.py`) sup_{|z|=1/2}‖(z−S_a)^{−1}‖ ≤ 1567 and S_a has exactly 4 eigenvalues (with multiplicity) in |z|>1/2. On circles around −100.1534… of radius 3.6·10^{−5} the product ε_S·sup‖(z−S_a)^{−1}‖ is <1 as well, with one eigenvalue inside.

For a finite rank operator S_a=ιMπ the resolvent is (z−S_a)^{−1}=1/z+(1/z)ιM(z−M_c)^{−1}π (M_c=first N_c rows), so (F5) is a finite computation: inverses verified a posteriori at nodes on the circle, Neumann series between nodes, and a Schur form for the count.

**Lemma 2.2.** S_B has exactly 4 eigenvalues in |z|>1/2 counted with algebraic multiplicity.
*Proof.* ε_S sup_{|z|=1/2}‖(z−S_a)^{−1}‖<1, so |z|=1/2 lies in the resolvent set of S_a+t(S_B−S_a), 0≤t≤1; the Riesz projections for |z|>1/2 have finite, continuous, hence constant rank. ∎

(F6) The bordered operator (E,d)↦((1+S_B)E−d·Z, ψ(E)), Z=H_{a,s}|_x at S=0, ψ a fixed coefficient functional, is invertible on X_D×ℂ; if (E,d) solves it with right side (g,0) then |E|≤261.4|g|, |d|≤12.99|g|.

### 2.5 Scripts

All scripts are in `code/`, their results in `data/`. `summary.py` prints the facts from the stored results and re-tests the final inequalities in a few seconds.

| fact | content | script | data |
|---|---|---|---|
| F1 | residual of the approximate solution | `certify_residual.py` | `residual.json` |
| F2 | bounds of the background functions | `certify_background.py`, `existence.py` | `background_cert.*`, `existence.log` |
| F3 | growth estimate | `growth.py` | `growth.npz`, `growth.log` |
| F4 | half-echo matrix with error | `kmatrix.py`, `evolve.py` | `kmatrix.npz`, `evolve.npz`, logs |
| F5, F6 | eigenvalue count, bordered operator | `spectrum.py` | `spectrum.json`, `spectrum.log` |
| F7 (§3) | existence criterion | `existence.py` | `existence.json` |
| F22 (§7.1) | exactly one more eigenvalue in 0.15<\|z\|≤1/2 | `spectrum.py` (radius 0.15) | `spectrum_inner.json` |
| F8 (§8.2) | residuals of the approximate unstable manifold | `manifold_residual.py` (polynomials: `manifold.py`) | `manifold_{A,Nneg,Npos}_res.json` |
| F9 (§8.2) | exact growing mode, λ₁, γ | `eigenmode.py`, `correction.py` | `eigenmode.json`, `correction.json` |
| F10 (§8.4) | error majorants along all orbits | `fate.py`, `majorant.py` | `fate_past_16_400.npz`, `fate_{neg,pos}.{pkl,log}` |
| F11 (§8.5) | trapped spheres | `ends.py` (called by `fate.py`) | `fate_neg.{pkl,log}` |
| F23 [not included], F24 [not included] | *[rows omitted: not part of this submission]* | | |
| F12, F13 (§9.1) | exterior region | `exterior.py` | `exterior_{start,pos}.json` |
| F14 (§9.2) | small data on the last cone | `dispersal.py` | `dispersal.json` |
| F15 (§9.3) | peak of the curvature | `peak.py` | `peak.json` |
| F16 (§9.4) | transversality | `transversality.py` | `transversality.json` |
| F17, F18 (§9.6) | the modulations are not constant | `modulation.py`, `modulation_peak.py` | `modulation.json`, `modulation_peak.json` |
| F19 (§9.7) | radius of a trapped sphere on a ray v₁≤b | `mts_radius.py` | `mts_radius.json` |
| F20 (§9.7) | tail outside the label b | `exterior_tail.py` | `tail_start.json`, `tail_orbit.json` |
| F21 (§9.7) | constants and closing inequalities for the final mass | `final_mass.py` | `final_mass.json` |

`fc.py`, `slices.py`, `majorant.py` contain the arithmetic (Chebyshev–Fourier series with balls, interval matrices). `run_pipeline.sh` produces F1–F7, F22 and F23 [not included], `run_fate_data.sh` F8–F21 and F24 [not included]. Computer algebra used in the text: `verify_einstein.py`, `verify_ends.py`, `verify_final_mass.py`, `verify_matter.py`, `verify_fields.py`. `verify_class.py` gives two certified values that need no fact number: r|h_r|=0.1742… at r=x_b, u=−1 (the class 𝒰_AF is not empty, §9.3) and r(b)/r(1)≥1.164 (Theorem 3(a)). Checks that are not part of the proof: the other `verify_*.py`, `test_fc.py`, `independent_*.py` (§10.2 [not included]), `fifth_mode.py`; figures: `figure_*.py`.

---

## 3. Existence (Theorem 1)

Fix μ with |μ/μ_a−1|≤ϑ, where ϑ:=4K_eε=4.95·10^{−56} (K_e, ε below), s₀=2πμ, D=μ^{−1}∂_S+(η−1)∂_η. Let 𝒵 be the space of f=(f_q,f_H), continuous functions of S∈[0,2π] with values in X_D², extended to all S as 2π-periodic (f_q) and 2π-antiperiodic (f_H) functions — a jump at S∈2πℤ is allowed —, f_q(S,1)=0, real for real η, with the sup norm. Write y_s=μ^{−1}∂_Sy_a, r_a:=μ_a^{−1}(D_Sy_a−μ_aN(y_a)) (so ‖r_a‖≤ε:=ε_a/μ_a=1.21·10^{−79} by (F1)) and

  (3.1)  r:=Dy_a−N(y_a)=r_a+(1−μ/μ_a)y_s.

**Lemma 3.1 (right inverse).** There are bounded linear maps ℬ:𝒵→𝒵, ê:𝒵→ℝ with ‖ℬ‖≤K₂, ‖ê‖≤K_e and (D−DN(y_a))ℬf=f+ê[f]y_s.

*Proof (construction).* Let U be the evolution of (1.4) for y_a.
1. f_E=f_H−(H_η/q)F_x; g=∫₀^{s₀}U(s₀,s')f_E ds'. Solve (F6): (1+S_B)E₀−d·Z=−g, ψ(E₀)=0; E(s)=U(s,0)E₀+∫₀^sU(s,s')f_E.
2. F=−(B/2q)G[E]+F_x/q. ∂_ηF is bounded by |E|,|f| without loss of derivatives, because ∂_ηG=(q/x)(gL−G) and ∂_ηF_x=f_q. Put k(η)=∫₀^{s₀}e^{s₀−s'}F(s',1+e^{−(s₀−s')}(η−1))ds'.
3. With (𝒯f)(η)=f(1+e^{−s₀}(η−1)), the solution of D b̂=b̂+F has b̂(s₀)=e^{s₀}𝒯b̂(0)+k. Let v=−k−d·x_s/q+C(η−1) with C chosen such that v'(1)=0, and
 b̂₀=v(1)/(e^{s₀}−1)−Σ_{m≥0}(e^{s₀}𝒯)^m(v−v(1)), so that (e^{s₀}𝒯−1)b̂₀=v. By the Schwarz lemma at η=1 the series for b̂₀'=−Σ𝒯^mv' converges with norm ≤4.7|v'|.
4. δ⁰=𝒥(E,b̂). By construction E(s₀)+E(0)=d·H_s|_x and b̂(0)−b̂(s₀)−ês₀(1−η)=d x_s/q+(η−1)d with ês₀:=C+d; by (1.7) (a=−d, c=C₀=0) and 𝒥(0,1−η)=y_s this says precisely that δ:=δ⁰+ê s y_s has the right (anti)periodicity. 
5. By Lemma 1.1 (D−DN)δ=f+ê y_s+ϱ+ê s ∂_sr; the last two terms define an operator 𝓔 on 𝒵 (they may jump at S∈2πℤ, since E and b̂ close up only modulo the kernel of 𝒥; δ itself is continuous and (anti)periodic). They contain a factor r, ∂_ηr or ∂_sr; the part r_a is bounded by ε, its derivatives by Cauchy's estimate from D₁ to D and by the three lines theorem in S (F1, F2), the part (1−μ/μ_a)y_s by ϑ times sup norms of y_s, y_ss, y_sη. Result: ‖𝓔‖≤2.8·10^{−28}. Replace f by (1+𝓔)^{−1}f. ∎


(F7) `existence.py` evaluates the explicit chain of estimates: K₂=2.84·10^{26}, K_e=1.03·10^{23}; and on the complex ball of radius R=1.58·10^{−5} about y_a in X_D² the Cauchy estimate gives ‖D²N‖≤L=1.10·10^{16}. These give 2LK₂²ε=2.2·10^{−10}<1 and 2K₂ε<R/2.

**Proof of Theorem 1.** Put Q(δ)=N(y_a+δ)−N(y_a)−DN(y_a)δ. The map f↦−r_a+Q(ℬf) is a contraction of {‖f‖≤2ε} because 2LK₂²ε<1. Its fixed point f is continuous and (anti)periodic, because r_a and ℬf are, and δ=ℬf satisfies

 D(y_a+δ)−N(y_a+δ)=(1−μ/μ_a+ê[f])y_s.

f, hence ϵ(μ)=ê[f], depends continuously on μ (ℬ is strongly continuous in μ, contraction constant uniform) and |ϵ|≤2K_eε=ϑ/2. By the intermediate value theorem on |μ/μ_a−1|≤ϑ there is μ_* with μ_*/μ_a−1=ϵ(μ_*), and y_*=y_a+δ solves (1.1), (1.3), |y_*−y_a|_D≤2K₂ε=7·10^{−53}. Analyticity in S: y_* is a bounded solution, analytic in η, of an analytic semilinear equation; along characteristics it is analytic in s, uniformly on compact subsets. T_* is evaluated from ∫₀^{2π}(μ+μBκ₁)dS by the trapezoidal rule at y_a (error: aliasing bound of (F1)) (`certify_residual.py`), plus the effect of y_*−y_a and μ_*−μ_a (`existence.py`). On [0,b], q_a>0 and hence q_*>0 (1/q bounded in F2). ∎

---

## 4. The mode count (Theorem 2)

### 4.1 From y_a to y_*

Let D' be the confocal ellipse with semi-minor axis 0.06; D₀⊂D'⊂D. For y_*, the coefficient Ψ_x contains ∂_ηH_*, which is controlled on D' by Cauchy's estimate; `existence.py` finds ‖𝒦_*−𝒦_a‖≤6.2·10^{−43} on star-shaped subsets of D'. Let S_*,S_B be the half-echo maps on X_{D'}. Since S_B maps X_{D'} into X_D with norm ≤Γ (Lemma 2.1 and D₀⊂D'),

 (z−S_B)^{−1}|_{X_{D'}}=1/z+S_B/z²+z^{−2}S_B(z−S_B)^{−1}|_{X_D}S_B

is bounded by R'=3.2·10^{14} on |z|=1/2, and by Duhamel ‖S_*−S_B‖≤2πΓ²·1.01·‖𝒦_*−𝒦_a‖. The product with R' is 6.4·10^{−17}<1. S_B has the same nonzero spectrum with multiplicities on X_{D'} and on X_D (it maps X_{D'} into X_D). As in Lemma 2.2, S_* has exactly four eigenvalues in |z|>1/2 on X_{D'}, and exactly one in the disc of (F5) around −100.1534….

Three of them are known exactly. Differentiating h_*(e^{−T}u,e^{−T}r)=−h_*(u,r) shows that E=∂_uh_*, E=u∂_uh_*+r∂_rh_*, E=1 are solutions of (1.4) with multipliers −e^{T}, −1, 1; in labels they are analytic on D' and nonzero. These numbers are distinct and different from the fourth, −λ₁; so all four are simple and λ₁ is real; the enclosure of λ₁ in Theorem 2 is derived in §8.2.

### 4.2 From X_{D'} to C^k

**Lemma 4.1.** On C^k([0,b]), k≥0, r_ess(S_*)≤e^{T−(k+1)s₀}; for k≥2 this is ≤0.2347.

*Proof.* Let S_t be the evolution over s₀ with 𝒦 replaced by its multiplication part Bκ: S_tf(η)=m(η)f(1+e^{−s₀}(η−1)), m smooth, m(1)=exp∫Bκ₁=e^{T−s₀}. S_t^nf=m_n·f(1+e^{−ns₀}(η−1)) with ‖m_n‖_{C^k}≤Cm(1)^n. Subtracting from f its Taylor polynomial of degree k−1 at η=1 (finite rank) leaves a function whose image is bounded by C(m(1)e^{−ks₀})^n‖f‖_{C^k}: r_ess(S_t)≤e^{T−(k+1)s₀}. Next, S_*−S_t=∫₀^{s₀}U_t(s₀,s)𝒦_c(s)U_*(s,0)ds with 𝒦_c=𝒦−Bκ is compact: the terms with G and L are bounded C^k→C^{k+1}. The remaining one is Bκ·A₀[Eq]/A₀[q], A₀f=(1/η)∫₀^ηf, and |∂_η(A₀f)^{(k)}|≤(k+2)‖f‖_{C^k}/η. The characteristic ending at (s₀,η), η∈[0,b], is at time s at a label ≥c(s₀−s); so the k-th derivative of the integral has modulus of continuity ≤C∫min(1,|η−η'|/(s₀−s))ds≤C|η−η'|(1+|ln|η−η'||), and Arzelà–Ascoli applies. ∎

**Lemma 4.2.** For k≥2 the spectrum of S_* on C^k([0,b]) in |z|>1/2 is the same as on X_{D'}, with the same (algebraic) multiplicities; |z|=1/2 is in the resolvent set.

*Proof.* In |z|>0.24 the spectrum on C^k consists of isolated eigenvalues of finite multiplicity (Lemma 4.1), on X_{D'} too (compactness). For f∈X_{D'} the two resolvents agree for large |z|, hence on the connected complement of the two discrete sets. So the Riesz projections satisfy P_{C^k}f=P_{X}f for f∈X_{D'}. X_{D'} contains the polynomials, is dense in C^k, and P_X has finite rank: the ranges coincide. ∎

Transforming from labels to r=σx_*(η) (analytic diffeomorphism) gives Theorem 2 with x_b=σ_*(0)x_*(0,b). ∎

---

## 5. The nonlinear semiflow on C^k

**Lemma 5.1.** Let m≥1. On 𝒴^m={(q,[H]): q∈C^m([0,b]), q>0, q(1)=1, [H]∈C^m([0,b])/ℝ} the map N of (1.1) is real-analytic with values in C^m×C^m (and N_q(·)(1)=0).
*Proof.* A₀ is bounded on C^m and x=ηA₀q. If Ψ₁,Ψ₂∈C^m vanish at 0, Ψ₁Ψ₂/η∈C^m: with Ψ₂=ηθ, θ∈C^{m−1}, the only critical term in the m-th derivative is Ψ₁θ^{(m)}=(Ψ₁/η)(ηθ^{(m)}), and ηθ^{(m)}=Ψ₂^{(m)}−mθ^{(m−1)} is continuous and vanishes at 0. So m₁:=Ψ²/η, ln g=∫m₁q/A₀q and κ=(2(A₀q)²)^{−1}∫₀¹τ(g m₁q)(τη)dτ are C^m, and N is composed of bounded multilinear maps, inversion and exp. ∎

T_tr(s)f(η)=f(1+e^{−s}(η−1)) is a strongly continuous semigroup on C^m([0,b]). By the standard contraction argument, y(s)=T_tr(s)y₀+∫₀^sT_tr(s−s')N(y(s'))ds' has a unique maximal solution Φ_s(y₀), a continuous local semiflow; for fixed s, Φ_s is real-analytic in y₀ on its open domain. Φ_s commutes with ι(q,[H])=(q,[−H]).

Let p_θ=(q_*(θ,·),[H_*(θ,·)]), Π:=ι∘Φ_{s₀}. By (1.3) p_{θ+s₀}=ιp_θ, so **every p_θ is a fixed point of Π**; Γ={p_θ} is an analytic circle in 𝒴^m.

**Proposition 5.2.** For m≥2, DΠ(p_θ) on Z={(δq,[δH]): δq(1)=0} has in |z|≥1/2 exactly the eigenvalues λ₁, e^{s₀}, 1, all algebraically simple; the eigenvector for 1 is ∂_θp_θ.

*Proof.* The nonzero spectrum with multiplicities does not depend on θ (Π=ιΦ_{s₀−θ}∘Φ_θ and AB, BA have the same nonzero spectrum), so take θ=0. By Lemma 1.1 with r=f=0 (first for smooth data, then by density) DΦ_{s₀}(p_0)𝒥(E₀,b̂₀)=𝒥(E(s₀),b̂(s₀)), and since H changes sign after s₀, DΠ(p_0)𝒥=𝒥𝓜 with

 𝓜(E,b̂)=(−S_*E, e^{s₀}𝒯b̂+𝒢E) on C^m×C^{m+1}, 𝒢 bounded.

𝒥:C^m×C^{m+1}→Z is bounded and onto (given (δq,δH) take b̂=(∫₀^ηδq)/q, E=δH−b̂H_η), with the 3-dimensional kernel (1.7). So DΠ(p_0) is similar to the operator induced by 𝓜 on the quotient by ker𝒥. 𝓜 is block triangular. −S_* contributes λ₁, e^T, 1, −1 in |z|≥1/2 (Theorem 2). e^{s₀}𝒯 on C^{m+1} has the eigenvalues e^{(1−j)s₀}, j=0,…,m (eigenfunctions (η−1)^j) and essential radius ≤e^{−ms₀}; it contributes e^{s₀}=2.879…, 1 (the next one is e^{−s₀}=0.347…). On ker𝒥, spanned by the shift of u, scaling and constants, 𝓜 has the eigenvalues e^T, 1, −1. What remains is λ₁, e^{s₀}, 1. ∂_θp_θ is an eigenvector for 1 because Π(p_θ)=p_θ. ∎

The eigenvalue e^{s₀} is a gauge effect: it says that the ray with label 1 has to be chosen correctly. Let ψ₁,ψ₂ be the left eigenvectors for λ₁,e^{s₀}. From the triangular form: ψ₁𝒥(E,b̂) depends on E only and is the left eigenfunctional of −S_* for λ₁; for E=0, ψ₂𝒥(0,b̂)=const·b̂(1), const≠0.

---

## 6. The threshold manifold (Theorem 3)

Let m≥2. ϱ<1/2 denotes the radius of a disc containing the rest of the spectrum of DΠ(p_0).

**Proposition 6.1.** There is a C^∞ (even analytic) submanifold W⊂𝒴^m of codimension 2 through p_0 with T_{p_0}W=kerψ₁∩kerψ₂ such that (i) for z∈W there is θ(z) with |Πⁿ(z)−p_{θ(z)}|≤C2^{−n}; (ii) conversely there is δ>0 such that z near p_0 belongs to W if dist(Πⁿ(z),Γ)≤δ for all n≥0.

*Proof.* (i) In ℓ={(w_n)_{n≥0}: sup 2ⁿ|w_n|<∞} consider for θ near 0 and ξ∈E_s (spectral subspace of A=DΠ(p_0) for |z|≤ϱ) the equations w_{n+1}=Π(p_θ+w_n)−p_θ, P_sw₀=ξ. The left side minus right side is an analytic map of (θ,ξ,w), vanishing at 0, and its w-derivative at 0, w↦(w_{n+1}−Aw_n, P_sw₀), is an isomorphism because spec A has no point on |z|=1/2, only the stable part inside. The implicit function theorem gives w(θ,ξ); W:={p_θ+w₀(θ,ξ)}. Its derivative at 0 is (θ̇,ξ̇)↦θ̇∂_θp+ξ̇, onto kerψ₁∩kerψ₂; so W is a graph over this space.
(ii) Write Πⁿ(z)=p_{θ_n}+w_n with w_n annihilated by the left eigenvector for the eigenvalue 1 at p_{θ_n}. Then |θ_{n+1}−θ_n|≤C|w_n|², and in an adapted norm the unstable and stable parts satisfy |w^u_{n+1}|≥2|w^u_n|−Cδ|w_n|, |w^s_{n+1}|≤½|w^s_n|+Cδ|w_n|. If |w^u_n|≥|w^s_n|>0 or w^u_n≠0=w^s_n once, this persists and |w^u| grows geometrically, contradicting |w_n|≤Cδ. So |w^u_n|≤|w^s_n| for all n, w_n decays like (½+2Cδ)ⁿ and θ_n converges. The construction (i) works with any rate in (ϱ,1) and gives the same W by uniqueness; hence z∈W. ∎

**Proof of Theorem 3.** Let the phase s=0 of the DSS solution be at u=−1 and let r_*(η):=σ_*(0)x_*(0,η) be the radius of the label η on this cone; r_*:=r_*(1) (past light cone), x_b=r_*(b). For h∈C^k([0,R₀]) and c near 1 put Y(h,c)=(q_*(0,·),[h(c r_*(·))])∈𝒴^{k−1}: the same data with the ray r=c·r_* labelled η=1. Y is C¹ as a map C^k×ℝ→𝒴^{k−1}. Let W be the manifold of Prop. 6.1 for m=k−1≥2 and v=(v₁,v₂) a defining function of W near p_0, Dv_i(p_0)=ψ_i; we take the coordinates (α,β) of z=z̃+αe₁+βe₂, z̃∈W, where e₁,e₂ are the eigenvectors for λ₁,e^{s₀} and ψ_i(e_j)=δ_ij. Set F(h,c)=v(Y(h,c)).

∂_cY(h_*,1)=(0,x_*H_{*x})=𝒥(0,x_*/q_*). By the remark after Prop. 5.2, ∂_cF₁=0, ∂_cF₂=const·x_*(0,1)≠0 at (h_*,1). The implicit function theorem gives a C¹ function c(h) with F₂(h,c(h))=0; d(h):=F₁(h,c(h)). Then Dd(h_*)f=ψ₁𝒥(f∘r_*,0) (r_* as function of the label), which is the left eigenfunctional of −S_* for λ₁, nonzero.

(a) If d(h)=0, z=Y(h,c(h))∈W, so Φ_s(z)−p_{θ+s}→0 in C^{k−1} like 2^{−s/s₀} (between multiples of s₀ by continuity of Φ; both sides taken modulo constants). σ'/σ and u'/σ are Lipschitz functions of the state, so σ(s)=σ_∞·σ_*(s+θ)(1+O(2^{−s/s₀})), and u_h:=lim u(s) is finite with u_h−u(s)=σ_∞|u_*(s+θ)|(1+O(2^{−s/s₀})). The constant in H converges at the same rate, integrating DH=BκΨ along η=1. Since u_h−u is comparable to e^{−Ts/s₀}, 2^{−s/s₀} is comparable to (u_h−u)^{ln2/T}. Undoing the labels gives the estimate on the part of the cones covered by the labels [0,b). This part contains 0≤r≤1.1·y_cρ: label 1 is the past light cone of (u_h,0), for the DSS solution r(b)/r(1)≥1.164 at every phase (`verify_class.py`; numerically the scaled radius of the label b varies between 1.52 and 1.83), and the labels of the two solutions differ by O(2^{−s/s₀}), with a small constant for h near h_*. 1−2m/r=ḡ/g converges to its DSS value, which is bounded below on [0,b]. The invariant R=2∂^αφ∂_αφ, not identically zero for h_*, scales like (u_h−u)^{−2}. 
(b) If d(h)≠0 then Y(h,c)∉W for all c near 1 (F₂=0 forces c=c(h), where F₁≠0), so by Prop. 6.1(ii) the orbit leaves the δ-neighbourhood of Γ; the number of steps is given by Lemma 8.3, whose proof uses only §7. ∎

---

## 7. Universality and scaling (Theorem 4)

Let m=k≥2 in this section (labels are not varied, so no derivative is lost). The manifold W of Prop. 6.1 for 𝒴^k is, near p_0, the intersection of the one for 𝒴^{k−1} with 𝒴^k: it is contained in it by Prop. 6.1(ii), and both are graphs over kerψ₁∩kerψ₂. λ₁ is simple and the rest of spec DΠ(p) lies in |z|≤e^{s₀}<2.88.

**Lemma 7.1 (strong unstable curve).** For p∈Γ, with unit eigenvector e₁, there is a unique C¹ curve w:[−τ₀,τ₀]→𝒴^m, w(τ)=p+τe₁+O(τ²), Π(w(τ))=w(λ₁τ) for |λ₁τ|≤τ₀.
*Proof.* (𝒲w)(τ)=Π(w(τ/λ₁)) maps {|w−p−τe₁|≤Kτ²} into itself for K large, τ₀ small, and contracts sup|w−w̃|/τ² by (λ₁+ε)/λ₁²<1 (adapted norm); likewise for the derivative. ∎

Let z₀∈W be close to p_0, z_j=Π^j(z₀)→p, |z_j−p|≤C2^{−j}, A_j=DΠ(z_j).

**Lemma 7.2.** ℓ(ζ):=lim λ₁^{−n}ψ₁^{(p)}(A_{n−1}⋯A₀ζ) exists, |λ₁^{−n}A_{n−1}⋯A₀ζ−ℓ(ζ)e₁|≤C2^{−n}|ζ|. For k≥3 the same limit defines ℓ on the tangent space of 𝒴^{k−1}, and there kerℓ=T_{z₀}W⊕ℝ∂_cY.
*Proof.* A_j=A+O(2^{−j}), A=λ₁e₁ψ₁+A', ‖A'ⁿ‖≤C2.9ⁿ; the product λ₁^{−1}A_j is a summable perturbation of an operator converging to the rank-one projection e₁ψ₁; the rate is max(2^{−n},(2.9/λ₁)ⁿ). For the last statement let m=k−1, since ∂_cY is only of class C^{k−1}. Orbits of tangent vectors of W are bounded, so ℓ=0 there. ∂_cY=𝒥(0,b̂) with b̂=x_*/(c q_*) at the solution starting at z₀; Lemma 1.1 (valid along any solution) with E=0 gives D b̂=b̂, growth ≤Ce^{s₀n}, so ℓ(∂_cY)=0. ℓ≠0 for z₀ near p_0 since ℓ→ψ₁ uniformly. Codimensions match. ∎

In particular, for f∈C^k, Dd(h)f≠0 ⇔ ℓ(D_hY f)≠0: transversality to 𝒲 is ℓ≠0. The two functionals of f have the same kernel, depend continuously on h∈𝒲 and agree at h_*; so near h_* they differ by a positive factor, and in Lemma 7.3 below, for z^ε=Y(h_{p_*+ε},c), sgn(aε)=sgn d(h_{p_*+ε}) for small ε.

**Lemma 7.3 (shadowing).** Let z^ε=z₀+εζ+o(ε), a:=ℓ(ζ)≠0, and z^ε_j=Π^j(z^ε), w_j=w(aελ₁^j). Then

 sup_{n: |aε|λ₁ⁿ≤τ₀} Σ_{j=0}^{n}|z^ε_j−z_j−w_j+p| → 0 as ε→0.

*Proof.* X_j=z^ε_j−z_j satisfies X_{j+1}=A_jX_j+O(|X_j|²), so, while |ε|λ₁^j is small, |X_j|≤C|ε|λ₁^j and |X_j−A_{j−1}⋯A₀(εζ+o(ε))|≤Cε²λ₁^{2j}. With Lemma 7.2 and w_j−p=aελ₁^je₁+O(ε²λ₁^{2j}), the difference D_j=X_j−(w_j−p) obeys

 (7.1) |D_j|≤C|ε|λ₁^j(2^{−j}+|ε|λ₁^j+o(1)).

Fix δ₁>0 and let j₁ be maximal with |ε|λ₁^{j₁}≤δ₁. By (7.1) Σ_{j≤j₁}|D_j|≤Cδ₁(2^{−j₁}+δ₁+o(1)). For j₁≤j<n (a number of steps bounded in terms of δ₁),
D_{j+1}=[Π(z_j+w_j−p+D_j)−Π(z_j+w_j−p)]+[Π(z_j+w_j−p)−Π(z_j)−Π(w_j)+Π(p)], the second bracket is ≤C|z_j−p||w_j−p|≤C2^{−j}|ε|λ₁^j. So |D_{j+1}|≤λ₁(1+C(2^{−j}+|ε|λ₁^j+|D_j|))|D_j|+C2^{−j}|ε|λ₁^j in an adapted norm, and the products of the factors in brackets are bounded. Hence |D_j|≤Cλ₁^{j−j₁}(|D_{j₁}|+δ₁2^{−j₁})≤C|ε|λ₁^j(2^{−j₁}+δ₁+o(1)) and Σ_{j₁<j≤n}|D_j|≤C(2^{−j₁}+δ₁+o(1)). Let ε→0 (j₁→∞), then δ₁→0. ∎

**Proof of Theorem 4.** Let c_*=c(h_{p_*}), z₀=Y(h_{p_*},c_*)∈W, z^ε=Y(h_{p_*+ε},c_*), a C¹ curve in 𝒴^k with a≠0. Lemma 7.3 and |z_n−p|≤C2^{−n} give the first statement. Let 𝒯(z)=∫₀^{s₀}(1+Bκ₁)(Φ_sz)ds, a C¹ function near Γ, 𝒯(p_θ)=T; the scale after n half-echoes is ln σ_n=ln(c_*σ_*(0))−Σ_{j<n}𝒯(z^ε_j). With τ=aελ₁ⁿ, w_j=w(λ₁^{j−n}τ) and the second difference estimate for 𝒯,

 Σ_{j<n}(𝒯(z^ε_j)−T)=Σ_{j<n}(𝒯(z_j)−T)+Σ_{i=1}^{n}(𝒯(w(λ₁^{−i}τ))−T)+O(Σ|D_j|)+O(Σ2^{−j}|ε|λ₁^j).

The first two sums converge, with remainders O(2^{−n}) and O(λ₁^{−n}); the errors tend to 0. This is the formula for ln σ_n with c₀=ln(c_*σ_*(0))−Σ_{j≥0}(𝒯(z_j)−T) and a₁(τ)=−Σ_{i≥1}(𝒯(w(λ₁^{−i}τ))−T).

Let ℒ be as in the theorem; ℒ=σ_n·ℓ̂(state after n half-echoes) with ℓ̂ continuous near w. For given ε choose n with τ₀/λ₁<|τ|≤τ₀. Then ln ℒ=c₀−nT+a₁(τ)+ln ℓ̂(w(τ))+o(1)=:c₀+G_±(ln|aε|)+o(1), G_±(t)=−nT+(a₁+ln ℓ̂∘w)(±e^{t+n ln λ₁}), ± being the sign of aε, i.e. of d(h_p). By w(λ₁τ)=Π(w(τ)) this does not depend on n, so G_±(t+ln λ₁)=G_±(t)+T, i.e. G_±(t)=γt+ϖ_±(t), ϖ_± periodic with period ln λ₁=T/γ=Δ/(2γ).

*Universality.* a, c₀ and G_± were defined with the limit point p=p_ϑ of the critical member of the family; write G_±^{(ϑ)}, a₁^{(ϑ)}, w_ϑ. By the uniqueness in Lemma 7.1, w_ϑ(τ)=Φ_ϑ(w_0(c_ϑτ)) with a constant c_ϑ>0 (e₁ chosen continuously along Γ). Put I(z)=∫₀^ϑ(1+Bκ₁)(Φ_sz)ds. Then 𝒯∘Φ_ϑ=𝒯+I∘Π−I, so the series for a₁ telescopes: a₁^{(ϑ)}(τ)=a₁^{(0)}(c_ϑτ)−I(w_0(c_ϑτ))+I(p_0). Moreover ln ℓ̂(Φ_ϑz)=ln ℓ̂(z)+I(z), because z and Φ_ϑz are states of the same solution and the scale decreases by the factor e^{−I(z)} in between. Adding the two, G_±^{(ϑ)}(t)=G_±^{(0)}(t+ln c_ϑ)+I(p_0). Hence

  ln ℒ=γ ln|ε|+c+ϖ_±(ln|ε|+c')+o(1), c'=ln(c_ϑ|a|), c=c₀+I(p_0)+γc',

with the functions ϖ_± that belong to the phase 0; c, c' do not depend on ℒ or on the side. If h_{p_*} is close to h_*, then ϑ is close to 0, c_ϑ to 1, a to Dd(h_*)h'_{p_*} and c₀ to 0 (normalisation of the scale by σ_*(0)=1); §10.3 [not included] uses this for a test. ∎

The number of half-echoes after which |z^ε_n−p| reaches τ₀/λ₁…τ₀ is n=−ln|ε|/ln λ₁+O(1); the version uniform in h, which is needed for Theorem 3(b), is Lemma 8.3.

### 7.1 The next eigenvalue: sharp rate of attraction and corrections to scaling

(F22) (`spectrum.py`, radius 0.15) sup_{|z|=0.15}‖(z−S_a)^{−1}‖ ≤ 4.66·10⁴, so that ε_S·sup ≤ 0.165 < 1, and S_a has exactly five eigenvalues in |z|>0.15: those of (F5) and one near 0.2141; exactly one eigenvalue of S_B lies within 0.0035 of 0.2141.

**Theorem 10.** (a) For k≥3 the spectrum of 𝒮 on C^k([0,x_b]) in {|z|>0.15} consists of the four eigenvalues of Theorem 2 and one further, algebraically simple eigenvalue μ₂=0.2141 (±0.0035).

(b) *Sharp rate.* Let k≥4 and α₂:=−ln μ₂/T=0.895 (±0.010). For h∈𝒲 near h_* the estimate of Theorem 3(a) holds with α₂ in place of ln2/T. The exponent is optimal: there is a C¹ function a₂:𝒲→ℝ near h_*, a₂(h_*)=0, Da₂(h_*)≠0, such that for a₂(h)≠0 the left side is ≥cρ^{α₂} for all small ρ, c=c(h)>0. (For k=3 the estimate holds with ln4/T=0.804….)

(c) *Corrections to scaling.* Let k≥4, let p↦h_p be a C² curve in C^k([0,R₀]) which satisfies the assumptions of Theorem 4, h_{p_*} near h_*, and let the functional that defines ℒ be Lipschitz near the unstable manifold. Then the error o(1) in the law of Theorem 4 is O(|p−p_*|^β) with

  β:=−ln μ₂/ln λ₁=γα₂=0.335 (±0.004).

This holds for the mass M(p) of Theorem 5(c) and for the peak of the curvature in Theorem 6.

(d) *The leading correction is universal up to one constant.* In the situation of (c) let the functional that defines ℒ be C^{1,1} near the unstable manifold; this is so for M(p). Then

  ln ℒ(h_p)=γ ln|p−p_*|+c+ϖ_±(ln|p−p_*|+c′)+c″|p−p_*|^β χ_±(ln|p−p_*|+c′)+O(|p−p_*|^{0.411}), χ_±(t+ln λ₁)=−χ_±(t).

The functions χ_± do not depend on the family, only the number c″ does; it is proportional to a₂(h_{p_*}). So the correction changes its sign whenever |p−p_*| is divided by λ₁. (For the peak of the curvature the same holds at those phases ln|p−p_*|+c′ for which the maximum of |h_r(u,0)| over u, on the unstable manifold, is attained at one point only and is non-degenerate.)

*Proof of (a).* As in §4.1: on |z|=0.15 one has ‖(z−S_B)^{−1}|_{X_{D'}}‖≤1.3·10^{17}, and ‖S_*−S_B‖≤2·10^{−31} (`existence.py`), so S_* has exactly five eigenvalues in |z|>0.15 on X_{D'}, and one in the disc of (F22). By Lemma 4.1 r_ess(S_*)≤e^{T−4s₀}≤0.082 on C^k, k≥3, and the proof of Lemma 4.2 applies with |z|=0.15. The fifth eigenvalue is real, because S_* is real. ∎

*Labels up to second order.* Let m=k−1≥3. By the proof of Prop. 5.2 the spectrum of A=DΠ(p_0) in |z|>0.15 consists of the simple eigenvalues λ₁, e^{s₀}, 1, e^{−s₀}=0.3473…, −μ₂: −S_* contributes −μ₂, and e^{s₀}𝒯 on C^{m+1} contributes e^{(1−j)s₀}, j≤2 (the next one is e^{−2s₀}=0.1206…). Let ψ₃, ψ₅ be the left eigenvectors for e^{−s₀} and −μ₂. ψ₃𝒥(0,·) is a left eigenfunctional of e^{s₀}𝒯, and ≠0 since e^{−s₀} is not an eigenvalue of −S_*; so ψ₃𝒥(0,b̂)=const·b̂''(1), const≠0. In the same way ψ₅𝒥(0,·)=0. Like e^{s₀}, the eigenvalue e^{−s₀} is an effect of the labelling, now to second order at the light cone, and it is removed in the same way. For c₂ near 0 put χ(η)=η+c₂η(η−1)² and let

  Y(h,c,c₂)=(q_*(0,χ(·))χ', [h(c r_*(χ(·)))])

be the data h with the label η at r=c r_*(χ(η)) (R₀>x_b leaves room for this). Y(h,c,0)=Y(h,c), q(1)=1, and ∂_{c₂}Y(h_*,1,0)=𝒥(0,η(η−1)²).

The proof of Prop. 6.1(i) with κⁿ, κ:=1/4, in place of 2^{−n} gives a submanifold W_κ∋p_0 of codimension 3 with T_{p_0}W_κ=kerψ₁∩kerψ₂∩kerψ₃ and |Πⁿ(z)−p_{θ(z)}|≤Cκⁿ on W_κ; W_κ⊂W by Prop. 6.1(ii). Let v₁,v₂,v₃ be defining functions of W_κ with Dv_i(p_0)=ψ_i. At (h_*,1,0) the derivative of (v₂,v₃)∘Y with respect to (c,c₂) is triangular with non-zero diagonal (ψ₂𝒥(0,b̂)=const·b̂(1)), and the derivative of v₁∘Y with respect to (c,c₂) is 0. As in §6 this gives C¹ functions c̃(h), c̃₂(h) with v₂=v₃=0 at Y(h,c̃,c̃₂), and d̃(h):=v₁(Y(h,c̃,c̃₂)) satisfies Dd̃(h_*)=Dd(h_*).

If d̃(h)=0, the orbit of Y(h,c̃,c̃₂) stays near Γ. The orbit of Y(h,c̃,0) describes the same solution; the constants C, C̃ of a ray η=1+Ce^s in the two labellings are related by C=C̃+c̃₂(1+C̃)C̃², and at the time s only rays with |C̃|≤Ce^{−s} are present, so the times and the labels of the two descriptions differ by O(|c̃₂|e^{−s}) in C^{m+1}. Hence this orbit stays near Γ as well, and Prop. 6.1(ii) gives Y(h,c̃,0)∈W, i.e. d(h)=0 (and c̃(h)=c(h)). So the hypersurface {d̃=0} is contained in 𝒲={d=0}; both have the same tangent space at h_* and therefore coincide near h_*. In the rest of the proof h∈𝒲, c=c(h), c₂=c̃₂(h), z=Y(h,c,c₂)∈W_κ. (Where the relabelling needs labels slightly beyond b, use a slightly larger label interval; all statements hold for it.)

*Proof of (b).* Let p=p_{θ(z)}, A=DΠ(p), w_n=Πⁿ(z)−p; w_{n+1}=Aw_n+O(|w_n|²), |w_n|≤Cκⁿ. Split w_n by the spectral projections of A. The components for λ₁, e^{s₀}, 1, e^{−s₀} are obtained by summing the recursion backwards from n=∞ and are O(κ^{2n}) (κ²<e^{−s₀}); the component for −μ₂ is (−μ₂)ⁿ(a₂+O((κ²/μ₂)ⁿ)); the rest is O(0.15ⁿ). So

  (7.2) w_n=a₂(−μ₂)ⁿe₅+O(0.15ⁿ), Ae₅=−μ₂e₅, ψ₅(e₅)=1.

Hence |w_n|≤Cμ₂ⁿ, and the proof of Theorem 3(a) gives the estimate with μ₂^{s/s₀} in place of 2^{−s/s₀}; it is comparable to (u_h−u)^{α₂}. (For k=3, m=2 we have r_ess≤0.2347<κ, and |w_n|≤Cκⁿ remains.)

Optimality: a₂ is C¹ on 𝒲 (implicit function theorem in the weighted sequence spaces) and Da₂(h_*)f=ψ₅𝒥(f∘r_*,0)=:ψ̂₅(f∘r_*), the left eigenfunctional of −S_* for −μ₂; it is non-zero and not proportional to the one for λ₁. Let E_n be the difference h−C_h−h_*^{(ϑ_h)}(·−u_h,·) at fixed (u,r) on the cone after n half-echoes, as a function of the labels of the solution h itself (its radius function r(η) is of class C^{m+1}, so no derivative is lost). By the geometric meaning of (1.5) w_n=𝒥(E_n,b̂_n)+O(μ₂^{2n}), hence ψ₅(w_n)=ψ̂₅(E_n)+O(μ₂^{2n}). ψ̂₅ depends only on the labels [0,1]: the f∈C^m that vanish on [0,1] form a closed subspace invariant under S_*; there S_* has no eigenvalue in |z|>0.15 (the eigenfunctions are analytic) and r_ess≤0.082 (proof of Lemma 4.1), so |S_*ⁿf|≤C(0.16)ⁿ|f| and ψ̂₅(f)=(−μ₂)^{−n}ψ̂₅((−S_*)ⁿf)→0. So |a₂|μ₂ⁿ(1+o(1))≤C|E_n|_{C^m([0,1])}+Cμ₂^{2n}, which is the claim on the cones s=ns₀. Start at another phase: DΦ_s(p_θ) maps e₅ to a non-zero multiple of the eigenvector at p_{θ+s}, so the constant is uniform in the phase. ∎

*Proof of (c).* Let h=h_{p_*}, z₀=Y(h_{p_*},c,c₂)∈W_κ and z^ε=Y(h_{p_*+ε},c,c₂) *with the same c, c₂*. For fixed labels Y is affine and bounded in h, so z^ε=z₀+εζ+O(ε²). Let z_j=Π^j(z₀), |z_j−p|≤Cμ₂^j, A_j=DΠ(z_j)=A+O(μ₂^j). The functionals ℓ_j(ζ):=lim_nλ₁^{−n}ψ₁(A_{j+n−1}⋯A_jζ) (Lemma 7.2, ψ₁ taken at p) satisfy ℓ_{j+1}A_j=λ₁ℓ_j and |ℓ_j−ψ₁|≤Cμ₂^j. Put a=ℓ_0(ζ); a≠0 by transversality (as after Lemma 7.2; ℓ_0 vanishes on T_{z₀}W_κ and on changes of the labels). In the notation of Lemma 7.3 let X_j=z^ε_j−z_j, W_j=w(aελ₁^j)−p, D_j=X_j−W_j, ω_j=|ε|λ₁^j; |X_j|+|W_j|≤Cω_j as long as ω_j≤const. Claim:

  (7.3) |D_j|≤Cω_jμ₂^j as long as |a|ω_j≤τ₀.

Write Π(z_j+X)=z_{j+1}+A_jX+N_j(X), Π(p+W)=p+AW+N(W). Then |N_j(X)−N(X)|≤Cμ₂^j|X|² and |N(X)−N(W)|≤C(|X|+|W|)|X−W|. With K_j:=max_{i≤j}|D_i|/(ω_iμ₂^i):

- Δ_j:=ℓ_jX_j−ψ₁W_j satisfies Δ_0=O(ε²), Δ_{j+1}=λ₁Δ_j+O(ω_j²μ₂^j(1+K_j)). Since λ₁μ₂>21, summation gives |Δ_j|≤Cω_j²μ₂^j(1+K_j). Moreover ψ₁D_j=Δ_j−(ℓ_j−ψ₁)X_j=Δ_j+O(ω_jμ₂^j).
- D'_j:=D_j−ψ₁(D_j)e₁ satisfies D'_0=O(ε), D'_{j+1}=AD'_j+O(ω_jμ₂^j(1+ω_jK_j)), and ‖Aⁿ‖≤C·2.9ⁿ on kerψ₁. Since 2.9<λ₁μ₂, summation gives |D'_j|≤Cω_jμ₂^j(1+ω_jK_j).

So K_j≤C₁(1+ω_jK_j), i.e. K_j≤2C₁ as long as ω_j≤1/(2C₁). The number of the remaining steps is bounded, and in each of them |D_{j+1}|≤C(|D_j|+|z_j−p||W_j|). This proves (7.3).

Choose n with τ₀/λ₁<|τ|≤τ₀, τ=aελ₁ⁿ. By (7.3) the state after n half-echoes is w(τ)+O(μ₂ⁿ), and Σ_{j≤n}(|D_j|+|z_j−p||W_j|)≤Cμ₂ⁿ (geometric series with ratio λ₁μ₂>1). In the formula for ln σ_n in the proof of Theorem 4 the tails of the two convergent series are O(μ₂ⁿ) and O(λ₁^{−n}). So ln σ_n=−nT+c₀+a₁(τ)+O(μ₂ⁿ), and for a Lipschitz functional all errors in that proof are O(μ₂ⁿ); μ₂ⁿ is comparable to |ε|^β.

The two functionals. *Peak:* on the finite time interval that matters (proof of (9.3)) |h_r(u,0)|=|∂_ηH/q|(s,0)/σ is Lipschitz in the state, uniformly in s, and so is its supremum. *Mass:* the ray N is the same in both labellings (χ(1)=1, c̃=c). In double null coordinates (§8.5) the field equations are regular semilinear equations for r≥const>0; by the proof of Theorem 5 the solution is regular on v≤1 up to the first marginally trapped sphere on N, hence a little beyond, and there it depends, with its first derivatives, Lipschitz continuously on the state. As y_u≠0 at the sphere, its radius is a Lipschitz function of the state, and even C^{1,1}, because the solution is a C² function of the state. ∎

*Proof of (d).* Notation as in the proof of (c), τ_j:=aελ₁^j, w_j:=w(τ_j), a₂:=a₂(h_{p_*}); by (7.2) z_j=p+a₂(−μ₂)^je₅+O(0.15^j). Note that μ₂²<0.15 and 0.15·λ₁>2.9.

*The function V.* Let V₁ be the solution of (A+λ₁μ₂)V₁=−D²Π(p)(e₁,e₅) (−λ₁μ₂ is not in the spectrum of A). There is exactly one continuous function V on [−τ₀,τ₀] with V(τ)=e₅+τV₁+O(τ²) and

  (7.4) DΠ(w(τ))V(τ)=−μ₂V(λ₁τ) for |λ₁τ|≤τ₀,

because for the remainder this equation is a contraction in the norm sup|·|/τ² with a constant (λ₁+o(1))/(μ₂λ₁²)<1.

*Refinement of (7.3).* As long as |τ_j|≤τ₀,

  (7.5) D_j=a₂(−μ₂)^j(V(τ_j)−e₅)+O(ω_j·0.15^j).

Let R_j be the difference of D_j and the first term on the right, and K'_j:=max_{i≤j}|R_i|/(ω_i0.15^i). Expand Π(z_j+X_j)−Π(z_j) at w_j and at p; by (7.3), (7.2) and (7.4) R_{j+1}=DΠ(w_j)R_j+O(ω_j0.15^j). Forward summation on kerψ₁ gives |R_j−ψ₁(R_j)e₁|≤Cω_j0.15^j(1+ω_jK'_j). For ψ₁R_j let ℓ¹ be the solution of ℓ¹(λ₁+μ₂A)=ψ₁D²Π(p)(e₅,·); from ℓ_{j+1}A_j=λ₁ℓ_j one gets ℓ_j=ψ₁+a₂(−μ₂)^jℓ¹+O(0.15^j). The function g(τ):=ψ₁(V(τ)−e₅)+ℓ¹(w(τ)−p) is O(τ²), because ψ₁V₁=−ℓ¹e₁ by the equations for V₁ and ℓ¹. The numbers r_j:=Δ_j−a₂(−μ₂)^jg(τ_j) satisfy r_0=O(ε²) and r_{j+1}=λ₁r_j+O(ω_j²0.15^j(1+K'_j)): the terms of first order in z_j−p cancel by (7.4) and the equation for ℓ¹. So |r_j|≤Cω_j²0.15^j(1+K'_j), and ψ₁R_j=r_j+O(ω_j0.15^j) by ψ₁D_j=Δ_j−(ℓ_j−ψ₁)X_j. Hence K'_j≤C(1+ω_jK'_j), and (7.5) follows in the same way as (7.3).

*The scale.* Put b(τ):=D𝒯(w(τ))V(τ)−D𝒯(p)e₅=O(τ). By (7.5) 𝒯(z^ε_j)−𝒯(z_j)−𝒯(w_j)+T=a₂(−μ₂)^jb(τ_j)+O(ω_j0.15^j), and Σ_{j≥n}(𝒯(z_j)−T)=a₂(−μ₂)ⁿD𝒯(p)e₅/(1+μ₂)+O(0.15ⁿ). So the formula for ln σ_n in the proof of Theorem 4 becomes

  ln σ_n=−nT+c₀+a₁(τ)+a₂(−μ₂)ⁿs(τ)+O(0.15ⁿ), s(τ):=D𝒯(p)e₅/(1+μ₂)−Σ_{i≥1}(−μ₂)^{−i}b(λ₁^{−i}τ),

where the series converges because λ₁μ₂>1. With F:=s+D(ln ℓ̂)(w(·))V we get ln ℒ=c₀+G_±(ln|aε|)+a₂(−μ₂)ⁿF(τ)+O(0.15ⁿ). ℒ=σ_nℓ̂(z^ε_n) does not depend on n, i.e. ln ℓ̂∘Π=ln ℓ̂+𝒯; differentiating this at w(τ) in the direction V(τ) and using (7.4) one finds −μ₂F(λ₁τ)=F(τ). Since μ₂ⁿ=(|aε|/|τ|)^β, the third term is c″|ε|^βχ_±(ln|aε|) with c″:=a₂|a|^β and

  χ_±(t):=(−1)ⁿ|τ|^{−β}F(τ), τ=±e^{t+n ln λ₁}, τ₀/λ₁<|τ|≤τ₀,

and χ_±(t+ln λ₁)=−χ_±(t). The error is O(0.15ⁿ)=O(|ε|^{β₃}), β₃=−ln 0.15/ln λ₁=0.4118…. *Universality:* w, V were defined at the limit point p=p_ϑ of the critical member. By uniqueness Φ_ϑ maps the pair (w, V) at p_0 to the pair at p_ϑ, up to a constant factor in the argument τ and a constant factor of V; the first is absorbed in c′ (as in the proof of Theorem 4), the second in c″.

The proof is local in the phase: regularity of ℓ̂ is only used near w(τ). This gives the statement on the peak of the curvature, since the maximum value of a function f(u) that depends C² on parameters is C^{1,1} in the parameters as long as the maximum is unique and non-degenerate. ∎

*Remarks.* 1. By (7.2) the approach to the Choptuik solution inside the threshold alternates its sign relative to the echoes: Π has the eigenvalue −μ₂. The eigenvalue belongs to a spherically symmetric physical perturbation. It decays like ρ^{0.895}, much faster than the least damped non-spherical mode, for which [MGG99] find numerically the growth rate −0.02 per unit of −ln ρ (l=2); outside spherical symmetry the latter would dominate.
2. Numerical test (`independent_attraction.py`, not part of the proof): the *threshold* members p=p_* of the families A and B of §10.3 [not included] are evolved with the independent code for (CE); at each time phase, scale and additive constant are fitted, and the remaining difference D_n from the exact DSS profile inside the past light cone is compared at equal phases one half-echo apart. Least squares multipliers for the half-echoes 1→2, 2→3, 3→4: family B 0.236, 0.216, 0.213; family A 0.193, 0.192, 0.209.
3. Numerical test of (c), (d) (`independent_corrections.py`, not part of the proof): families h_p=p·h_*+δ·f₂ (r in units of σ_*(0), as in §10.3 [not included]) with f₂=E₅ (fifth eigenfunction, max|E₅|=1 for r≤r_*), exp(−4r²), cos 9r, evolved with the independent code for (CE); p_* is found by bisection, the ray N by a fit of the DSS profile to the threshold member. For ε₀>0, ε_j=±ε₀λ₁^{−j} let D_j:=ln X(ε_{j+1})−ln X(ε_j)+T, where X=M or X=1/sup_u|h_r(u,0)|. Theorem 4 says D_j→0; Theorem 10(d) says more, namely

  (7.6) D_j/(a₂(−μ₂)^j) → −(1+μ₂)|aε₀|^βχ_±(ln|aε₀|) for j→∞.

To leading order the right side is the same function of ε₀ for all these families, because they have the same direction ∂_ph_p=h_*, a≈Dd(h_*)h_*. The amplitude a₂ is not fitted: to first order it is ψ̂₅(h_{p_*}−h_*), and ψ̂₅ is computed from (CE) as well, as left eigenvector of the linearised half-echo map: ψ̂₅(f)=1, 1.771, −6.100, −0.286 for f=E₅, exp(−4r²), cos 9r, h_* (`fifth_mode.py` finds 1, 1.774, −6.160, −0.276 from the matrix S_c of §2.4). For example, D_j=1.19·10^{−2}, −2.56·10^{−3}, 5.46·10^{−4}, −1.19·10^{−4} (j=0,1,2,3) for X=M, f₂=E₅, δ=0.2, ε₀=4.74·10^{−3}. The table gives the normalised differences at this ε₀ for all families, and the least squares multipliers D₀→D₁, D₁→D₂, D₂→D₃ for 16 values of ε₀ between 0.02/λ₁ and 0.02 (predicted: −0.2141):

| f₂ | δ | a₂ | D_j/(a₂(−μ₂)^j), j=0,1,2,3, for M | multipliers for M | multipliers for the peak |
|---|---|---|---|---|---|
| E₅ | +0.2 | 0.2001 | 0.0593, 0.0597, 0.0596, 0.0607 | −0.225, −0.210, −0.218 | −0.244, −0.213, −0.217 |
| E₅ | −0.2 | −0.1999 | 0.0604, 0.0612, 0.0617, 0.0605 | −0.206, −0.219, −0.213 | −0.196, −0.219, −0.230 |
| exp(−4r²) | +0.1 | 0.1776 | 0.0594, 0.0597, 0.0595, 0.0585 | −0.223, −0.208, −0.211 | −0.308, −0.215, −0.234 |
| cos 9r | +0.03 | −0.1813 | −0.0001, 0.0441, 0.0521, 0.0541 | −0.439, −0.244, −0.227 | 0.011, −0.313, −0.220 |
| cos 9r | −0.03 | 0.1813 | 0.0064, 0.0571, 0.0659, 0.0681 | −0.795, −0.230, −0.214 | 0.034, −0.322, −0.247 |

For cos 9r the first half-echo is not asymptotic: the component of this f₂ along the sixth eigenfunction (eigenvalue 0.0501, same normalisation) is 9 times as large as the one along E₅ (0.17 times for exp(−4r²); `fifth_mode.py`), and relative to the leading term it dies out only by the factor 0.0501/0.2141=0.23 per half-echo. Afterwards the values approach those of the other families. The deviations which remain at j=3, −11 % for δ=0.03 and +12 % for δ=−0.03, have opposite signs, i.e. they are of second order in δ: half the difference of the two families gives 0.0611 at j=3, half the difference of the two E₅-families 0.0606.


*[Omitted from this document: a figure of the numerical test (not in this package).]*


---

## 8. The two sides of the threshold (Theorem 5)

By Theorem 4 the fate of data near 𝒲, d≠0, is decided by the one-dimensional unstable manifold of the DSS solution: two compact families of solutions (sign of the amplitude; phase circle). Their evolution is followed here with certified error bounds, until a trapped sphere forms (one sign) or the solution has become small (other sign).

### 8.1 The unstable manifold

Time is S=s/μ_*; ν:=ln λ₁/(2π); Φ_t is the flow of (1.1) for the time t in S; p(S)∈Γ the DSS state at S. The eigenvectors e(S) of DΠ(p(S)) for λ₁ are chosen with DΦ_t(p(S))e(S)=e^{νt}e(S+t); then e(S+2π)=ιe(S). Let Y(A,S) be the curve w(A) of Lemma 7.1 at p(S) with e₁=e(S). By uniqueness

  (8.1) Φ_tY(A,S)=Y(e^{νt}A,S+t), Y(A,S+2π)=ιY(A,S), |Y(A,S)−p(S)−Ae(S)|_{C^m}≤C_mA² for |A|≤τ₀,

and (8.1) defines Y(A,S) for larger |A| as long as the solution exists. The factor in e(S), including its sign, is fixed by the number `scale` in `manifold_A.npz`; the only amplitudes used below are |A|≤A₁:=2/5. The sign of d (§6) is fixed by this choice of e₁: **d>0 ⇔ A>0**. It turns out that A<0 collapses and A>0 disperses.

**Gauges.** If ℓ(s)>0, then (ℓq,H,σ/ℓ) describes the same solution of (CE); B,κ,x become ℓB,κ/ℓ,ℓx and Bκ, ḡ, g are unchanged, so D(ℓq)=−Bκ(ℓq)+(Bκ₁+ℓ'/ℓ)(ℓq). Hence instead of (1.1) one may use any gauge

  (8.2) D q=−Bκq+ϰ(s)q, D H=BκΨ, σ'=−(1+ϰ)σ, u'=σB

with a given function ϰ. The rays are still η=1+Ce^s. *Gauge N* means ϰ=0.

### 8.2 Explicit approximations

`manifold.py` (not rigorous) computes and stores, as polynomials with double precision coefficients (which are then exact objects),

- *stage A*: on each of 16 S-panels, y^A(A,S,η)=Σ_{m≤44}(A/A₁)^m y_m(S,η)≈Y(A,S), |A|≤A₁, gauge (1.1);
- *stage N*: for A=−A₁ (N−, 555 boxes in (S₀,t)) and A=+A₁ (N+, 281 boxes, t≤1.6·2π), y^N(t,S₀,η)≈ the solution in gauge N which starts from Y(±A₁,S₀) at t=0. On the side N− a branch ends when it is about to form a trapped sphere (t/2π between 0.110 and 0.139).

(F8) `manifold_residual.py` bounds the residuals (in S-time; components q, H, ∂_ηH), the jumps between panels and boxes, and the differences between the stored polynomials for φ_x, ln g, κ and the exact functionals of (q,H). The sup norms of the defect polynomials are obtained from their values on oversampled tensor grids, computed in double precision with a priori rounding error bounds, and the Riesz inequality: a trigonometric polynomial f of degree n satisfies |f|_∞≤max_{grid}|f|/cos(nh/2) for spacing h<π/n. (Chebyshev variables: η=b(1+cos ϑ)/2; amplitude: |A|=A₁ complex. Re q≥0.09 for all complex |A|≤A₁, checked in `fate.py`; so x/η has no zeros, the functionals are analytic in A there, and the maximum principle gives the bounds for |A|≤A₁.) Largest values for (q,H,∂_ηH): stage A (3.2·10^{−10}, 6.6·10^{−10}, 2.9·10^{−8}); N+ (2.2·10^{−9}, 1.5·10^{−8}, 8.3·10^{−5}); N− (1.4·10^{−5}, 3.2·10^{−4}, 7.7·10^{−3}) (attained in the last boxes; medians (2.0·10^{−7}, 1.6·10^{−6}, 4.9·10^{−5})).

**The orders 0 and 1.** Let ŷ^A be y^A with y₀,A₁^{−1}y₁ replaced by the exact y_*(S), e(S). `correction.py` bounds the change. Eigenvector: `eigenmode.py` gives a polynomial mode with residual ≤1.8·10^{−33}, so its value E₀ at S=0 satisfies S_BE₀=−λE₀+d₀, |d₀|≤2.5·10^{−25}. The disc |z+100.15|<60 contains exactly one eigenvalue of S_B and of S_*; applying the two Riesz projections to E₀ gives the exact mode. For the resolvent on X_{D'} one uses here, instead of §4.1,

  (8.3) (z−S_B)^{−1}|_{X_{D'}}=z^{−1}(1+(z−S_B)^{−1}|_{X_D}S_B), norm ≤(1+0.415Γ)/40.1 on the circle.

The result is |Ê_*−Ê_a|≤2.6·10^{−20} on D' for all S. The shift part b̂ of the mode solves the transport equation (1.6); a polynomial solution is verified a posteriori. Then e(S)=scale·𝒥(Ê_*,b̂_*). By-products:

  (F9) λ₁=100.1534655640521947475450(±3·10^{−23}), ln λ₁=4.606703665248051404180049(±5·10^{−25}), γ=0.37396071601257407866513171(±8·10^{−27}).

The replacement changes (q,H,H_η) by at most (2.3·10^{−13}, 8.1·10^{−15}, 2.4·10^{−11}). By definition the residual R̂ of ŷ^A has no terms of order 0 and 1 in A. If F(A) is analytic, |F|≤M for |A|=A₁, then F minus its orders 0,1 is ≤3M(|A|/A₁)² for |A|≤A₁. So

  (8.4) |R̂(A,S,·)|≤(|A|/A₁)²ε^A, ε^A=3·(residual of y^A)+(3·change of N by the replacement+jumps), the bracket being ≤(5.0·10^{−10}, 7.5·10^{−10}, 1.3·10^{−8}).

### 8.3 Error majorants

Let y be an exact solution, ŷ an approximation with residual R, both in the gauge (8.2) with the same ϰ; δ=(δ_q,δ_H)=y−ŷ, δ_Z=∂_ηδ_H. Then Dδ=[N^ϰ(y)−N^ϰ(ŷ)]−R and N(y)−N(ŷ)=∫₀¹DN(ŷ+τδ)δ dτ. Write p=φ_x, Z=H_η, R₁=∫_{η'}^η(2pq/x), R₂=∫_{η'}^η(2pqH̄/x−p²q), w₁=(1/x)∫₀^η2pqḡ, w₂=(1/x)∫₀^ηqḡp(2H̄−Ψ); a prime denotes the value at η'. Then

  (8.5) δκ(η)=x^{−1}∫₀^η[k_Hδ_H(η')+k_qδ_q(η')]dη',
   k_H=q'{xκ(2p'−R₁)+(x'/2x)(2p'ḡ'+w₁')−w₁/2},
   k_q=xκ(Ψ'p'−H'R₁+R₂)+(x'/2x)(Ψ'p'ḡ'+H'w₁'−w₂')−(H'w₁−w₂)/2−κ+(ḡ−g')/(2x),
  δ(Bκq)=Bκδ_q+2δ_q(0)κq+Bqδκ, δ(BκΨ)=Bκδ_H+2δ_q(0)κΨ−Bκδ_{H̄}+BΨδκ, δ_{H̄}=x^{−1}∫₀^η[q'δ_H+(H'−H̄)δ_q],
  D Z=(Bκ−1)Z+Bqp(xp²g/2−3κ).

(Derivation: insert δx=∫δ_q, δΨ=δ_H−δ_{H̄}, δln g=∫δ(xp²q), δḡ=x^{−1}∫(δg q+(g−ḡ)δ_q) into κ=(g−ḡ)/(2x) and exchange the order of integration.) These are net kernels: the large terms cancel before absolute values are taken. `verify_majorant.py` compares (8.5) with the complex-step derivative of an independent spectral implementation of N and tests the final bounds against the true change of the right hand sides for random finite perturbations.

*One step* (`majorant.py`, `fate.advance`). [0,b] is divided into cells moving with the characteristics. Let W=(W_q,W_H,W_Z) be bounds of |δ_q|,|δ_H|,|δ_Z| on the cells at time t, valid for all S₀ in a small S₀-cell. Choose tube radii 𝒯 on the cells. All functions in (8.5) are enclosed in interval arithmetic over (S₀-cell)×[t,t+h]×(label cell) and over all states within 𝒯 of ŷ. This gives upper bounds a of the diagonal coefficients and a bound X↦f(X) of the remaining terms for |δ|≤X, which is monotone and positively homogeneous (it is composed of matrices with non-negative entries, partial sums, maxima and minima). If X≤𝒯 and

  (8.6) e^{a₊h}(W+h(f(X)+|R|))≤X,

then |δ|≤X during the step and |δ|≤e^{ah}W+e^{a₊h}h(f(X)+|R|) at its end (integrate along characteristics; continuity argument; all factors are rounded up, so the inequalities are strict). The error of p follows from W by x²p=∫₀^ηxH_η and by xp=H−H̄; the smaller bound is used.

### 8.4 The infinite past

The phase circle is divided into 256 cells of length δ_S=2π/256. A_c:=A₁/λ₁.

**Lemma 8.1.** Let q̃ be the q-component of Y(e^{νt}A,S₀+t) in the gauge (8.2) with ϰ=B̂κ̂₁ computed from ŷ^A, normalised by q̃/q→1 for t→−∞. The vector W^{(j)} computed by `fate.past` satisfies |δ|≤(A/A_c)²W^{(j)} whenever |A|≤A_c, S in phase cell j; here δ=(q̃,H)−ŷ^A.

*Proof.* q̃=ℓq with (ln ℓ)'=B̂κ̂₁−Bκ₁=O(A²), because ŷ^A has the exact orders 0,1; so ℓ exists, ℓ−1=O(A²), and δ=O(A²) by (8.1) (in C^m, m≥2, so this includes δ_Z): |δ|≤K(A/A_c)²W^{(0)} for small |A| with some K. The program runs the steps of §8.3 over one half-echo with coefficient enclosures valid for all |A|≤A_c, constant tubes, and residual bounds proportional to A². Starting with λ₁^{−2}W^{(0)} and the residual at the scale A_c it finds in every step an X≤𝒯 with (8.6) and the bound V at the end, and checks

  (8.7) V≤ϰ₀W^{(0)} with a number ϰ₀<1.

Let 0<t≤1≤κ. If (8.6) holds for W, R, X, then it holds for tκW, tR, tκX, because f is monotone and homogeneous and t|R|≤tκ|R|. So the start tκλ₁^{−2}W^{(0)} with the residual at the amplitudes |A|≤t^{1/2}A_c leads to the end tκV, provided the tubes contain tκX, which is the case if tκ≤1. With t=(λ₁a/A_c)² this says: if |δ|≤κ(A/A_c)²W^{(0)} at phase cell 0 for |A|≤a, where a≤A_c/λ₁, κ≥1 and κ(λ₁a/A_c)²≤1, then after a half-echo |δ|≤max(1,ϰ₀κ)(A/A_c)²W^{(0)} for |A|≤λ₁a. Start with a=λ₁^{−J}A_c and κ=max(1,K). After i₀ half-echoes, i₀ depending only on K and ϰ₀, the factor κ has become 1. The condition κ(λ₁a/A_c)²≤1 holds during these i₀ half-echoes if J is large, because λ₁a/A_c≤λ₁^{i₀−J} there, and afterwards, with κ=1, because a≤A_c/λ₁. So |δ|≤(A/A_c)²W^{(0)} at phase cell 0 for |A|≤A_c. For the other phase cells the program records the rescaled bounds on the way. ∎

(The majorant grows by e^{8.74} per half-echo; λ₁²=e^{9.21}. That is why the orders 0 and 1 have to be exact: an error of order A or A⁰ would grow only by λ₁ or 1 in reality, but the majorant cannot see this.)

For every phase cell the bounds are then continued from |A|=A_c to |A|=A₁ (`fate.orbitA`) and through the boxes of stage N (`fate.stageN`); S₀-cells on which a step does not close are subdivided.

(F10) `fate.py`: all steps close.
- *Past.* The majorant grows by e^{8.7403} per half-echo; (8.7) holds with ϰ₀=0.993.
- *Side A<0.* 265 S₀-cells (248 full phase cells, 15 halves, 2 quarters) cover [0,2π]. The errors of (q,H,∂_ηH) are ≤(5.7·10^{−7}, 1.3·10^{−6}, 4.2·10^{−5}) at |A|=A₁ and ≤(2.7·10^{−3}, 8.8·10^{−2}, 7.3) on the last cone, where |∂_ηH| reaches 126.
- *Side A>0.* 256 S₀-cells cover [0,2π]. The errors are ≤(5.1·10^{−8}, 1.2·10^{−7}, 3.3·10^{−6}) at |A|=A₁ and ≤(3.3·10^{−7}, 5.1·10^{−7}, 9.1·10^{−5}) for all t≤1.6·2π.

Rounding errors in the evaluation of the polynomials (function `rnd`) and the jumps between neighbouring panels are included in the enclosures.

### 8.5 Trapped spheres

Double null coordinates (u,v), v constant on ingoing rays, ds²=−Ω²du dv+r²dΩ²: Ω²=2g r_v, r_u=−ḡ/2, y:=1−2m/r=ḡ/g; Z̃:=r_v/y, f:=rφ_u/r_u. `verify_ends.py` derives from the Einstein–scalar equations by computer algebra

  (E2) r dy/dr|_v=1−(1+f²)y; (E3) d ln Z̃/d ln r|_v=f²; (E4) ∂_v ln ḡ=(1−y)Z̃/r; (E5) ∂_u∂_v ln ḡ=(Z̃ḡ/2r²)(2(1−y)−f²); (E6) ∂_u(rφ_v)=r_vfḡ/(2r);
  (E8) (∂_u−½ḡ∂_r)h_r=((g−ḡ)/r)h_r+(Ψ/2r²)(gΨ²−3(g−ḡ)),

and r_uv=−(Ω²/4r)(1−y)≤0 for y≤1. Integrating ∂_v(rφ_u)=−r_uφ_v from the centre, f=−ḡ^{−1}∫₀^vḡφ_vdv'. A sphere is marginally trapped if r_v=0>r_u, trapped if r_v<0,r_u<0. By (E2), where y=0 on an ingoing ray, dy/d ln r=1: **y changes sign transversally** and the following spheres are trapped.

**Lemma 8.2.** Let v∈[0,v₁] label the rays on the cone u=u₀; there r₀(v)=r, q=r_v, y₀=y, r₁=r₀(v₁), λ₀(v)=ḡ(v)/ḡ(v₁). Let τ>0, 0<v_*<v₁, r_*=r₀(v_*), A₀=sup_{r≤r_*}|h_r|. Suppose there are functions λ̂,F̂>0 on [v_*,v₁] and Â>A₀ such that, with E:=1−e^{−τ}, r_m:=r₀−λ̂r₁E>0, θ:=λ̂r₁/r_m, o₋ from (8.8), o₊:=min(1,(1−y₀)r₀/r_m),

 K₁(v)=∫_v^{v₁}(r₁/r_m²)(q/y₀)min(λ̂,1)(F̂²−2o₋)₊dv', K₂(v)=∫_v^{v₁}(r₁/r_m²)(q/y₀)min(λ̂,1)max(2o₊,F̂²−2o₋)dv', κ̂=K₂+θ,
 φ̂=(r₀|φ_v|+qF̂θτ)/r_m, ĝ=exp(Â²r_*²/8), K₃=K₁(v_*)+¼Â²r₁r_*ĝ·min(1,λ̂(v_*)), Δu=2r₁E e^{K₃τ}/ḡ(v₁),

 (C1) λ₀e^{τK₁}<λ̂; (C2) (e^{τK₁(v_*)}/λ₀(v))[½λ₀(v_*)Âr_*+∫_{v_*}^vλ₀φ̂dv']<F̂(v); (C3) A₀^{−2}−0.2918ĝr_*Δu>Â^{−2};
 (C4) F₁:=|f(v₁)|_{u₀}+∫_{v_*}^{v₁}[λ₀|φ_v|(e^{κ̂τ}−1)+λ̂qF̂θτe^{κ̂τ}/r_m]dv+½r_*(λ̂(v_*)Â+λ₀(v_*)A₀) satisfies (1+F₁²)y₀(v₁)<1 and t_z:=−ln(1−(1+F₁²)y₀(v₁))/(1+F₁²)≤τ.

Then a marginally trapped sphere forms on the ray v₁, with area radius ≥r₁e^{−τ}, and before that time the solution is regular for v≤v₁ (in the domain of dependence).

*Proof.* Let r₁(u)=r(u,v₁), τ'=ln(r₁/r₁(u)), λ=ḡ(v)/ḡ(v₁)≤1 (E4). dτ'=ḡ(v₁)du/(2r₁(u)), so −∂_{τ'}ln r=λr₁(u)/r. As long as y>0 on v≤v₁, τ'≤τ, and

 (∗) λ≤λ̂, |f|≤F̂ on [v_*,v₁], |h_r|≤Â on v≤v_*,

we have r≥r_m, −∂_{τ'}ln r≤θ, r_v≤q (r_uv≤0), Z̃≤q/y₀ (E3); 2m decreases along ingoing rays, so 1−y≤o₊; and o=1−y satisfies, by (E2), do/d(−ln r)=(1+f²)o−f², hence with ō=F̂²/(1+F̂²), o₀=1−y₀

  (8.8) o≥o₋:=o₀ if o₀≥ō, and o≥o₋:=max(0,ō−(ō−o₀)(r₀/r_m)^{1+F̂²}) if o₀<ō.

By (E5) ∂_{τ'}ln(λ(v')/λ(v))=−∫_{v'}^v(r₁(u)/r²)Z̃λ(2(1−y)−f²)dv for v'<v. This gives λ≤λ₀e^{τK₁} and λ(v')/λ(v)≤(λ₀(v')/λ₀(v))e^{τK₁(v_*)}. (E6) gives |rφ_v|≤r₀|φ_v|_{u₀}+qF̂θτ, i.e. |φ_v|≤φ̂. On v≤v_* let a(u)=sup|h_r|≤Â: |Ψ|≤ar/2, |φ_r|≤a/2, |f|≤∫|φ_r|dr≤ar/2, g≤ĝ and g−ḡ=r^{−1}∫₀^rgΨ²dr'≤ĝa²r²/12, so (E8) gives |(∂_u−½ḡ∂_r)h_r|≤ĝa³r(1/12+1/16), i.e. a^{−2} decreases at most at the rate 0.2918ĝr_*. The elapsed time u is ≤Δu, because du=2r₁(u)dτ'/ḡ(v₁) and ∂_{τ'}ln ḡ(v₁)≥−K₃ (integrate (E5) from the centre, where ḡ=1; the part v≤v_* contributes at most ∫₀^{r_*}(r₁/r²)(λ/y)f²dr, where λ/y=λg/ḡ≤ĝ·min(1,λ̂(v_*)) because λ increases in v and ḡ≥1, and f²≤Â²r²/4). So under (∗) the left sides of (C1)–(C3) bound λ, |f|, |h_r|^{−2}: (∗) improves itself strictly and holds as long as y>0 and τ'≤τ. In this region the solution remains regular: near the centre |h_r|≤Â, away from it r, ḡ, rφ_u, rφ_v are bounded and g=ḡ/y. On the ray v₁, f=−∫₀^{v₁}λφ_vdv, and |∂_{τ'}(λφ_v)|≤λ|φ_v|κ̂+λ̂qF̂θ/r_m, hence |f|≤F₁. By (E2) dy/dτ'≤−1+(1+F₁²)y on v₁. So y reaches 0 on v₁ at some τ'≤t_z, or y=0 occurs before on some v<v₁; but then r_v/Ω² being non-increasing in v (Raychaudhuri), y(v₁)≤0 at the same time. ∎

(F11) `ends.py` (called by `fate.py`) verifies (C1)–(C4) with interval enclosures of the exact solutions, on one cone of every orbit that starts from Y(−A₁,S₀), S₀∈[0,2π], with v₁≤1 (label at the time of that cone): this succeeds on 1056 S₀-cells which cover the circle, at times t/2π∈[0.110,0.139], with τ∈[0.08,0.23], t_z/τ≤0.998, y₀(v₁)∈[0.057,0.172], F₁≤1.45 and (1+F₁²)y₀(v₁)≤0.391.

**Theorem 5 (unstable manifold).** (−) For every S₀ the solution starting from Y(−A₁,S₀) forms a marginally trapped sphere, and then trapped spheres, on the ingoing ray η=1; the area radius of the first one lies between two positive constants (in units of σ at the start). (+) For every S₀ the solution starting from Y(+A₁,S₀) is regular on the labels [0,b] up to t=1.6·2π; bounds are given in (F10), (F13), (F14).

*Proof.* (+) is (F10). (−): Let u₁ be the first time at which y=0 occurs on v≤1; it exists by (F11), and r(·,1)≥r(·,v₁)≥c>0 up to u₁. For v₁≤v≤1 and u<u₁ the linear system ∂_u(rφ_v)=−(r_v/r)(rφ_u), ∂_v(rφ_u)=−(r_u/r)(rφ_v) has coefficients with ∫|r_u|du≤C, ∫r_vdv≤C, r≥c; so rφ_u, rφ_v are bounded (Gronwall) and the solution is regular up to u₁. If y(u₁,v̂)=0 with v̂≤1, monotonicity of r_v/Ω² gives y(u₁,1)≤0, so y(u₁,1)=0. ∎

### 8.6 All data near h_*

**Lemma 8.3.** For every δ>0 there is ε>0 such that for |h−h_*|_{C^k([0,R₀])}<ε, d(h)≠0, there are a phase ϑ, |ϑ|<δ, a number n and τ with τ₀/λ₁≤|τ|≤τ₀, sgn τ=sgn d(h), such that the state z_j after j half-echoes, z_0=Y(h,c(h)), satisfies |z_j−w_{p_ϑ}(λ₁^{j−n}τ)|<δ, 0≤j≤n.

*Proof.* By the choice of v, z_0=z̃+d(h)e₁ with z̃∈W close to p_0. The proof of Lemma 7.3 applies with z₀:=z̃, ζ:=e₁, ε:=d(h) and no o(ε)-term; its constants are uniform for z̃∈W near p_0, and a=ℓ(e₁) is close to 1. Hence |z_j−z̃_j−w_p(aλ₁^jd(h))+p|≤ω(|d(h)|), ω(0+)=0, p=p_ϑ=lim z̃_j, and |z̃_j−p|≤C2^{−j}|z̃−p_ϑ| is small. ∎

The points w_{p_ϑ}(τ), τ₀/λ₁≤|τ|≤τ₀, form a compact set; from them the solutions reach the cones used in (F11), (F13), (F14) in bounded time; the flow in 𝒴^m (either gauge) is continuous; and the conditions verified there are strict inequalities between functionals which are continuous in q∈C⁰, H∈C¹. So they hold for all solutions with data h near h_*:

**Theorem 5 (data near h_*).** There is a neighbourhood 𝒰 of h_* in C^k([0,R₀]), k≥3, such that for h∈𝒰 with d(h)<0 the ingoing ray starting at u=−1, r=c(h)r_*, runs into a marginally trapped sphere, followed by trapped spheres; its area radius lies between c₁|d(h)|^γ and c₂|d(h)|^γ. For h∈𝒰 with d(h)=0 (d(h)>0) no trapped sphere forms on the labels [0,b] for u<u_h (up to a cone u=u₊ with r_b(u₊)≍|d(h)|^γ on which the bounds (F10), (F13) hold).

(For the radii: ln σ_n=−nT+O(1) and n=−ln|d(h)|/ln λ₁+O(1), as in §7.)

**Theorem 5′ (mass law).** Let p↦h_p be as in Theorem 4. Let N_p be the ingoing light ray which starts at u=−1 from the fixed radius c(h_{p_*})r_*; for p=p_* it is the past light cone of the singularity. On the side d<0 let M(p) be the mass (half the area radius) of the first marginally trapped sphere on N_p. Then

  ln M(p)=γ ln|p−p_*|+c+ϖ(ln|p−p_*|+c')+o(1), p→p_*,

with ϖ(t+ln λ₁)=ϖ(t) universal, not constant (Proposition 9.4), and constants c,c' depending on the family.

*Proof.* We have to show that 2M/σ_n is a continuous functional of the state after n half-echoes, near the compact set {w_p(τ): −τ₀≤τ≤−τ₀/λ₁, p∈Γ}; it is invariant under h→−h, h→h+const, and Theorem 4 applies. Given η'>0 follow the ray η=1 until y=η'. Nearby states give nearby solutions up to that time. Afterwards dy/dτ'≤−1+(1+F²)y with a uniform bound F of |f| on the remaining part (F₁ in (C4) if v₁=1; in general the Gronwall bound in the proof above), so y=0 is reached while ln r changes by at most Cη'. So the radii of the first marginally trapped spheres of neighbouring solutions differ by a factor e^{O(η')+o(1)}, η' arbitrary. ∎


*[Omitted from this document: §8.7 [not included] (other matter fields; Theorems 11, 12 [not included]; not part of this submission).]*

## 9. Asymptotically flat data (Theorem 6)

### 9.1 The exterior region

r_b(u) is the radius of the label b. On a cone put ℓ=ln(r/r_b)≥0, n=r h_r, 𝔪=2m/r, y=1−𝔪. From (CE), and with ρ=−ln r along ingoing rays from (E8),

  (9.1) Ψ_ℓ=n−Ψ, 𝔪_ℓ=−𝔪+(1−𝔪)Ψ², (ln ḡ)_ℓ=𝔪/y; dn/dρ=−(1−2𝔪/y)n+(Ψ/y)(Ψ²−3𝔪);
  (9.2) dρ/ds=βv, dℓ/ds=χ+β(1−v), v:=(ḡ/ḡ_b)(r_b/r)=exp(−∫₀^ℓ(1−𝔪/y)dℓ'), β=Bḡ_b/(2x_b), χ=(b−1)q_b/x_b.

(r_b moves on η=b, not on a ray: d ln r_b/ds=−β−χ.) Rays enter through ℓ=0 with the edge values (Ψ_b,n_b,𝔪_b) of the interior solution and move outwards; the distance Δ of two rays in ℓ grows like d ln Δ/ds=β·(mean of v(1−𝔪/y) between them). The system is triangular: a ray is influenced only by the edge and by *younger* rays (smaller ℓ).

**Lemma 9.1 (old rays).** Let ν²<1/6 and a≥0. Suppose that at time s₁ all rays older than a satisfy (B): |n|≤ν, |Ψ|≤ν, 𝔪≤ν²; and that at every time s≥s₁ the ray which then has age a satisfies (B). Then all rays older than a satisfy (B) for all s≥s₁.
*Proof.* On a cone, beyond the ray of age a, (9.1) gives |Ψ|≤max(ν,sup|n|) and 𝔪≤max(ν²,sup Ψ²). Where |n|=ν' (slightly above ν, all other |n|≤ν'): d|n|/dρ≤−(ν'/y)[1−3𝔪−max(ν'²,3𝔪)]<0 because 𝔪≤ν'²<1/6. So ν' is never exceeded. ∎

(F12) `exterior.py startup`. Let the edge values be those of Y(A,S), any |A|≤A_c, any starting phase, up to errors 10^{−6}(1+|value|) of Ψ_b, n_b, 𝔪_b and relative errors 10^{−6} of β, χ, and let |n|≤0.18 on ℓ≥0 at the start. Then r|h_r|≤0.404, |Ψ|≤0.399, 2m/r≤0.303 on ℓ≥0 at all later times, and |n|≤0.308, |Ψ|≤0.289, 2m/r≤0.087 on the rays older than five half-echoes. In particular Lemma 9.1 applies with a=five half-echoes, ν=0.32: because of the triangular structure and since the starting phase is arbitrary, a run over six half-echoes covers all later times. *Method:* rays are grouped by the time cell in which they enter (1024 cells per half-echo); for each group lower and upper bounds of its ℓ-width, of the bounds of Ψ and 𝔪 at its inner and outer edge (from (9.1), monotone), and of n (Duhamel for (9.1) with the enclosed range of ρ) are advanced; every cell of time is iterated until the assumed bound of n is reproduced.

(F13) `exterior.py orbit`. The same along the solutions Y(e^{νt}A₁,S₀+t), t≤0, continued by stage N+ up to the last cone, for all S₀: (1024 S₀-cells) r|h_r|≤0.370, |Ψ|≤0.399, 2m/r≤0.300 for r≥r_b at all times; |n|≤0.276, |Ψ|≤0.266, 2m/r≤0.075 on the rays older than five half-echoes (ν=0.32); r|h_r|≤0.3201 for r≥r_b on the last cone.

### 9.2 Small data on a complete cone

**Lemma 9.2.** Let h be given on the complete cone u=u₀, L₀>0, N₀:=sup_r(r+L₀)|h_r|≤0.3683. Then the solution of (CE) exists for all u≥u₀, r≥0, and sup_r(r+L(u))|h_r|≤N_m:=0.4383, L(u):=L₀+(u−u₀)/2. If moreover sup_r(r+L₀)²|h_r|<∞, then sup_r(r+L(u))²|h_r| stays bounded and the Bondi mass is O(1/L(u)).

*Proof.* Let z=r/L, N=sup(r+L)|h_r| at time u. Then |Ψ|=|r^{−1}∫₀^rr'h_rdr'|≤Nψ₁(z), ψ₁=1−ln(1+z)/z; 𝔪=r^{−1}∫₀^ryΨ²≤N²ψ₂(z), ψ₂=z^{−1}∫₀^zψ₁²; ḡ≤g≤G(z):=exp(N²∫₀^zψ₁²dz/z). Along ingoing rays r+L is non-increasing (ḡ≥1), d(−ln z)=(1+z/ḡ)dρ, and (E8) gives for n̂=(r+L)|h_r|

  dn̂/d(−ln z)≤an̂+s, a=(2𝔪/y)/(1+z/G), s=((1+z)/z)(|Ψ|/y)max(Ψ²,3𝔪)/(1+z/G).

So n̂≤N₀e^{A(∞)}+∫₀^∞s e^{A(z)}d ln z with A(z)=∫₀^za d ln z. If this is <N_m when N is replaced by N_m in a and s, the bound N_m persists and the solution, bounded in C¹ (hence in C^k), continues. `dispersal.py` evaluates the integrals by upper sums of monotone factors: for N₀=0.3683 and N_m=0.4383 the right side is ≤0.4349. With n₂=sup(r+L)²|h_r|: |Ψ|≤(n₂/(Lz))(ln(1+z)−z/(1+z)), and the same computation gives n₂(u)≤e^{A(∞)}n₂(u₀)+I sup_{≤u}n₂ with I≤0.233<1. Finally m(u,∞)=½∫₀^∞yΨ²dr≤Cn₂²/L. ∎

(F14) On the last cone of (F13), t=1.6·2π, with L₀=0.15r_b: N₀≤0.3683 for every S₀.

**Lemma 9.3 (far region).** Let sup_r(1+r)²|h_r(−1,r)|<∞ and let the solution exist for −1≤u<u_e on {v≤v'} for every ingoing ray v'. Suppose that g(u,r_b(u)) is bounded, that |Ψ|≤1/2, y≥1/2 for r≥r_b, that (B) with ν=0.32 holds on all rays older than five half-echoes (rays present at u=−1 count as such after five half-echoes), and that ∫_{−1}^{u_e}r_b^{−ν²}du<∞. Then there are R₁, C (depending on h) such that all rays starting at r≥2R₁ move by at most R₁/2 and satisfy r²|h_r|≤R₁, and ḡ(u,r)≤C r_b(u)^{−ν²} for all r≥0, −1≤u<u_e.

*Proof.* Let r₁(u) be the ray starting at 2R₁, N(u)=sup_{r≥r₁(u)}r²|h_r|, and let u₅ be the time after five half-echoes. ln g=∫Ψ²dr/r is bounded on r≤r_b by assumption. For u≥u₅ the ℓ-width of the rays younger than five half-echoes is bounded (F12, F13), so ln g(u,r₁)≤C+ν²ln(r₁/r_b). For u≤u₅ we have r_b≥c>0 and ln g(u,r₁)≤C+¼ln(r₁/r_b)≤C+¼ln R₁. As long as r₁≥R₁ and N≤R₁ we have for r≥r₁, with Λ=1+ln(r/r₁): r|Ψ|≤½r₁+N ln(r/r₁)≤2R₁Λ, hence ∫_{r₁}^∞Ψ²dr/r≤C, 2m=2m(r₁)+∫_{r₁}^ryΨ²dr≤CR₁ and ḡ≤g≤CR₁^{1/4}r_b(u)^{−ν²} (ν²<¼). So the rays starting at r≥2R₁ move by at most ½∫ḡdu≤CR₁^{1/4}, which is <R₁/2 for R₁ large, and Δρ=ln(r(−1)/r(u))≤CR₁^{−3/4} on them. By (9.1), w=r²h_r satisfies dw/dρ=−(2−2𝔪/y)w+(rΨ/y)(Ψ²−3𝔪), where 2𝔪/y≤2 and the last term is ≤CR₁Λ·R₁Λ²/r≤CR₁. So N(u)≤N(−1)+CR₁^{1/4}<R₁ for R₁ large: the assumptions r₁≥R₁, N≤R₁ are improved. For r≤r₁ use g(u,r)≤g(u,r₁). ∎

### 9.3 Theorem 6

For k≥3 let 𝒰_AF be the set of h∈C^k([0,∞)) with |h−h_*(−1,·)|_{C^k([0,R₀])}<ε, r|h_r|<0.18 for r≥x_b and sup_r(1+r)²|h_r|<∞. (h_* has r|h_r|=0.174… at r=x_b, u=−1; so for R₀ close to x_b this set is non-empty and open in the natural norm, and it contains smooth data with compactly supported h_r.)

**Theorem 6.** If ε is small, then for h∈𝒰_AF (d as in Theorem 3, sign as in §8.1):

(a) d(h)>0: the solution exists for all u≥−1, r≥0; sup_r(r+u+2)²|h_r| is bounded, and the Bondi mass tends to 0.
(b) d(h)<0: a black hole forms: the maximal development contains trapped spheres, future null infinity is complete, there is a non-empty event horizon, and the final Bondi mass satisfies M_f≥½r_{MTS}≥c|d(h)|^γ, where r_{MTS} is the radius of the marginally trapped sphere of Theorem 5.
(c) d(h)=0: the solution exists for −1≤u<u_h, r≥0, and contains no trapped sphere; the curvature blows up at (u_h,0) and future null infinity is incomplete (naked singularity). The solution converges to the Choptuik solution in the sense of Theorem 3(a).

Consequently, for every C¹ curve h_p in 𝒰_AF which crosses 𝒲 transversally at p_*, dispersal (one side) and black-hole formation (other side) are separated by p_*, the masses M(p) of the first trapped spheres obey Theorem 5′, and on the dispersing side the peak of the curvature at the centre obeys

  (9.3) −½ln sup_{u≥−1}|R(u,0)|=γ ln|p−p_*|+c+ϖ̃(ln|p−p_*|+c')+o(1), ϖ̃ universal with period ln λ₁, not constant (Proposition 9.4), and with the same constants c, c' as in Theorem 5′.

*Proof.* The solution on {v≤v'}, v' an ingoing ray, depends only on the data there, and §5 applies with [0,b] replaced by any label interval; the solution continues as long as h_r and g stay bounded (the equations for the higher derivatives are linear with coefficients controlled by the lower ones). By Lemma 8.3 the edge values at the label b are, up to an arbitrarily small error, those of Y(A(s),ϑ+S), and |A|≤A_c except for a bounded number of half-echoes at the end. At the start |n|<0.18 on ℓ≥0. So (F12), Lemma 9.1 bound n, Ψ, 𝔪 (<0.45) for all r≥r_b as long as |A|≤A_c. These bounds do not depend on v'.

(c) For d(h)=0 this holds for all u<u_h, so the solution exists there and y is bounded below. Null infinity: r_b(u) is comparable to u_h−u and ν²<1, so Lemma 9.3 gives ḡ(u,v)≤C(u_h−u)^{−ν²} for all v, and ∫ḡdu converges uniformly in v. In the normalisation of Christodoulou (see [D1, §5.4]) the affine length of the ingoing rays is ∫X^udu with X^u=Z̃(u,v)r_u(u,v)/(Z̃(u₀,v)r_u(u₀,v))≤ḡ(u,v)/ḡ(u₀,v), because Z̃ decreases along ingoing rays (E3); it is bounded uniformly in v. So null infinity is incomplete.

(a) By Lemma 8.3 and continuity the solution passes near an orbit Y(e^{νt}A₁,S₀+t) up to the last cone of (F13), and the bounds there and (F14) hold (they are strict). sup_r(1+r)²|h_r| is finite on this cone by Lemma 9.3. Lemma 9.2 gives the rest.

(b) Theorem 5 gives a marginally trapped sphere 𝓢. By [D1, Theorem 1 and Lemma 3], if there is a marginally trapped or trapped sphere, then null infinity is complete and r≤2M_f on the event horizon. The hypotheses A′,B′,Γ′,Δ′,E′,ΣT′ of [D1]: take as initial curve a spacelike curve u=−1+ε(v), ε(v)↓0 as v→∞, inside the region where the solution exists; the mass is bounded there by its supremum on u=−1; r_u=−½ḡ<0; the energy condition holds (T_uv=0); null infinity is non-empty, because by Lemma 9.3 the cones u∈[−1,−1+δ'] exist up to r=∞; ΣT′ is [D2, Theorem 3.1] for the potential V=0 (same normalisation R_{μν}−½Rg_{μν}=2T_{μν}). The ingoing ray through 𝓢 starts in the past of null infinity and 𝓢 is not in it; so the ray crosses the event horizon at a sphere of larger radius: r_{MTS}≤2M_f.

(9.3): R=2∂^αφ∂_αφ, and at the centre φ_u=φ_r=½h_r in Bondi coordinates, so R(u,0)=−½h_r(u,0)². (F15) (`peak.py`): for every S₀ the maximum of |h_r(u,0)| before the last cone is ≥32.8, and after it |h_r(u,0)|≤N_m/L₀≤23.93 (unit of length: σ=1 at Y(+A₁,S₀)). So near the unstable manifold the supremum of |h_r(u,0)| over all later times is attained before the last cone, where it is a continuous functional of the state on the labels [0,b]; the contribution of the past half-echoes to the supremum is smaller by the factors e^{−jT}, j→∞. Theorem 4 applies to ℒ=1/sup_u|h_r(u,0)|. ∎

### 9.4 Amplitude families; transversality in practice

(F16) `transversality.py`. Dd(h_*)F for explicit perturbations F of the data (normalisation of §8.1; ξ=r/σ_*(0), so ξ=x_*(0,η) on the cone u=−1 and the past light cone is at ξ=0.32918…):

| F | h_* | ξ | ξ² | ξ³ | 1 |
|---|---|---|---|---|---|
| Dd(h_*)F | **−2.2860 ± 5·10^{−5}** | 0.09004 ± 3·10^{−6} | 0.01131 ± 2·10^{−6} | 0.001037 ± 10^{−6} | 0 ± 5·10^{−6} |

*Method.* Dd(h_*)F=ψ_*(F∘r_*)/scale, where P_*f=ψ_*(f)Ê_* is the Riesz projection of S_* for −λ₁ (§6, §8.2). Let w be an approximate left eigenvector of the matrix S_c of §2.4 and ψ_a(f)=Σw_nf_n. If S_BE₁=−λE₁ then ψ_B−ψ_a/ψ_a(E₁) annihilates E₁ and equals −ψ_a(E₁)^{−1}[ψ_a∘(S_B+λ)]∘T, T the reduced resolvent of S_B at −λ; on the contour |z+100.15|=60 of §8.2 this gives |T|≤0.4144, and |ψ_a∘(S_B+λ)|≤5·10^{−6} by the residual of w and (F4). The last column is a test: constants are a symmetry direction. ∎

**Corollary 7 (amplitude families).** There are δ>0 and a neighbourhood 𝒰₁ of h_* in the following sense: 𝒰₁ is the set of h₁∈C^k([0,∞)), k≥3, with |h₁−h_*(−1,·)|_{C^k([0,R₀])}<ε₁, r|h₁_r|<0.179 for r≥x_b and sup(1+r)²|h₁_r|<∞. For every h₁∈𝒰₁ there is exactly one p_*∈(1−δ,1+δ) with p_*h₁∈𝒲. In the one-parameter family p↦p·h₁ (scalar field multiplied by p)

- for 1−δ<p<p_* the solution exists for all times and disperses;
- for p_*<p<1+δ a black hole forms, and the masses M(p) of the first marginally trapped spheres on N_p obey ln M(p)=γ ln(p−p_*)+c+ϖ(ln(p−p_*)+c')+o(1) with the universal γ, ϖ;
- for p=p_* the solution is a naked singularity which converges to the Choptuik solution.

*Proof.* d is C¹ and Dd(h_*)h_*≤−2.28 (F16). So for ε₁, δ small ∂_pd(p h₁)=Dd(p h₁)h₁≤−2 for |p−1|<δ, and |d(h₁)|<δ: there is exactly one zero p_*, d>0 for p<p_* and d<0 for p>p_*. For δ<1/200 all p h₁ belong to 𝒰_AF. Apply Theorem 6. ∎

The same proof works for h₁+(p−1)F with any F for which Dd(h_*)F≠0; this is an open dense set of directions F. Dd(h_*)F depends only on F on [0,r_*], the part of the cone inside the past light cone: if F∈C^k vanishes there, then ψ_*(f)=(−λ₁)^{−n}ψ_*(S_*ⁿf), and on [0,b] S_*ⁿf depends only on f on [0,1+e^{−ns₀}(b−1)], where |f|≤C e^{−kns₀}; since ψ_* and S_* extend to C⁰([0,b]) (Lemma 4.1 with k=0: r_ess≤e^{T−s₀}<2<λ₁), ψ_*(f)=0.

*Illustration (not rigorous).* `transversality.py` also tabulates a function W with Dd(h_*)F=∫₀^{r_*}W dF: it is positive for r<0.43r_*, with maximum 1.195 near 0.2r_*, and slightly negative (≥−0.13) between 0.43r_* and 0.74r_*. `independent_threshold.py` measures how the threshold moves in two-parameter data h_*+δf₂+pf₁ with an independent evolution code (bisection between collapse and dispersal) and compares with p_*(δ)=−δ·Dd(h_*)f₂/Dd(h_*)f₁:

| family | f₁ | f₂ | p_*′(0) predicted | p_*′(0) measured | relative difference |
|---|---|---|---|---|---|
| A | exp(−(ξ−½)²/0.05) | ξ²/(1+ξ⁴) | −0.336934 | −0.336934 | 9·10^{−7} |
| B | ξ sin 3ξ | exp(−4ξ²) | 1.329561 | 1.329561 | <10^{−6} |
| C | h_* | cos 9ξ | −0.193489 | −0.193489 | 2·10^{−6} |

In all three families the side on which trapped spheres form is the predicted one. (The measurement knows nothing about linearised equations, so this tests the growing mode, its left eigenfunctional and the sign convention at the same time.)

### 9.5 Cauchy data

Let R>0 and let 𝒟 be the set of smooth spherically symmetric solutions D=(γ_{ij},K_{ij},φ₀,φ₁) of the constraint equations on ℝ³ (φ₁: normal derivative of φ) which outside the ball B_R are induced by a spacelike slice, ending at spatial infinity, of a Schwarzschild solution with φ=const. We use the topology of H^s(B_R), s large, and the standard fact

(WP) (local well-posedness, Cauchy stability, finite speed of propagation) If the development of D₀∈𝒟 contains the compact cone piece {u=u₁, v≤v₁} with regular vertex, then so does, for a nearby u₁-cone, the development of every D near D₀; the cone data h[D]∈C^k are continuous in D, and C¹ in p for C¹ families D_p. They depend only on the part of D in the domain of dependence.

**Corollary 8.** For suitable R there are D₀∈𝒟, a neighbourhood 𝒱 of D₀ in 𝒟 and a continuous d_Σ:𝒱→ℝ, d_Σ(D₀)=0, C¹ along C¹ families, such that for D∈𝒱

- d_Σ(D)>0: the solution exists for all times to the future of the slice and disperses (Theorem 6(a));
- d_Σ(D)<0: a black hole with complete future null infinity forms (Theorem 6(b));
- d_Σ(D)=0: the solution converges to the Choptuik solution and has a naked singularity (Theorem 6(c)).

There are C¹ families through D₀ with d/dp d_Σ(D_p)≠0. For every C¹ family with d_Σ(D_{p_*})=0≠d/dp d_Σ(D_p)|_{p_*} the scaling laws of Theorem 4, Theorem 5′ and (9.3) hold with the universal γ, ϖ, ϖ̃, where N_p is the ingoing cone from a fixed sphere of the slice which for p=p_* is the past light cone of the singularity.

*Proof.* *Exterior.* Let D∈𝒟, let u_R, v_R be the values of u, v at ∂B_R on the slice, and let the slice lie in {u<u₁} with u_R close to u₁. For v≥v_R, u≤u_R the solution is Schwarzschild. For v≥v_R, u_R≤u≤u₁ it is determined by its values on the ray v_R; on u=u_R we have h_r=0, and (9.1) for w=r²h_r (as in the proof of Lemma 9.3) shows that the solution exists on this strip, if it exists on v≤v_R, and that r²|h_r| is bounded there, by a bound that is small if Ψ, 2m/r are small on v=v_R.

*Construction of D₀.* Take h₁∈𝒰₁ smooth with h₁_r of compact support, and p_*h₁∈𝒲 from Corollary 7. For p near p_* let X_p be the solution on u≥−1 with cone data p h₁. Choose a curve u=−1+ε(r), 0<ε(r)<ε', r≤2R₁, spacelike for all these p. Far out φ=φ_∞+O(1/r) and φ_u=O(1/r) with corresponding bounds for the derivatives. So between r=R₁ and r=2R₁ we can cut off φ−φ_∞ and the normal derivative of φ and solve the constraints (an ordinary differential equation for m) such that the data are unchanged for r≤R₁ and Schwarzschild for r≥2R₁; from there the slice is continued to spatial infinity. This gives D_p∈𝒟, R=2R₁, C¹ in p. On the cone 𝒞: u=u₁:=−1+2ε', the data h[D_p] agree with those of X_p up to the ray which starts at r=R₁; beyond it r|h_r|=O(1/R₁) by the first part and (WP) (all fields are O(1/R₁) in the scale of R₁ there). So for ε' small and R₁ large, h[D_p], translated in time by −2ε', lies in 𝒰_AF. Put D₀:=D_{p_*}.

*Trichotomy.* For D near D₀ the cone data h[D], translated in the same way, lie in 𝒰_AF, by (WP) and the first part. Put d_Σ(D):=d(h[D]) and apply Theorem 6; d_Σ(D₀)=0, because on r≤R₀ the data h[D₀] belong to the solution X_{p_*}, which stays near the DSS family also when it is followed from the cone 𝒞 (Prop. 6.1(ii)); the region between the slice and the cone is regular.

*Transversality of D_p.* Let ℓ_z be the functional of Lemma 7.2 at z∈W. Since DΠⁿ(Φ_sz)DΦ_s(z)ζ=DΦ_s(Πⁿz)DΠⁿ(z)ζ, we have ℓ_{Φ_sz}(DΦ_s(z)ζ)=a_sℓ_z(ζ) with a_s>0. ℓ vanishes on the generator N(z)−(η−1)∂_ηz of the flow (W is invariant under the flow) and on all vectors 𝒥(0,b̂) (proof of Lemma 7.2), i.e. on the changes caused by another parametrisation of the time or another labelling of the rays, including another choice of the ray η=1. Hence ℓ≠0 for the curve p↦p h₁ at u=−1, which holds by Corollary 7 and the remark after Lemma 7.2, implies ℓ≠0 for the curve of cone data at u=−1+2ε', i.e. d/dp d_Σ(D_p)|_{p_*}≠0.

*Scaling laws.* The ingoing ray from a fixed sphere of the slice meets the cone at r=c(p)r_* with c∈C¹ and c(p_*)=c(h_{p_*}). The proofs of Theorems 4 and 5′ apply to the curve z^ε=Y(h_{p_*+ε},c(p_*+ε)) in 𝒴^{k−1}, k−1≥2: its tangent vector differs from that for constant c by a multiple of ∂_cY, which is in kerℓ. ∎

### 9.6 The modulation is not constant

**Proposition 9.4.** The function ϖ of Theorem 5′ satisfies max ϖ−min ϖ≥0.091, the function ϖ̃ of (9.3) satisfies max ϖ̃−min ϖ̃≥0.273.

*Proof.* *Mass law.* By §7, up to the constants c, c', ϖ(t)=ln M−γt, where M is the mass of the first marginally trapped sphere on N={η=1} for the solution with the state Y(−e^t,0) at phase 0, the unit of length being fixed by σ/σ_*→1 in the infinite past, σ_*(0)=1. By (8.1) this solution passes through Y(−A₁,S₀) if t=ln A₁−νS₀. Hence, with r_N the radius of the sphere for σ=1 at Y(−A₁,S₀) and σ̃₀(S₀) the scale at which this state is reached,

  ϖ(ln A₁−νS₀)=ln(r_N/2)+ln σ̃₀(S₀)−γ ln A₁+γνS₀.

(i) *Scale.* In the gauge (8.2) with ϰ=B̂κ̂₁ (Lemma 8.1), ln σ̃₀=−∫₀^{S₀}μ(1+ϰ₀)dS−∫_{−∞}^0μ[ϰ(−A₁e^{νt},S₀+t)−ϰ₀(S₀+t)]dt, ϰ₀=ϰ(0,·). Computed from the stored polynomials ϰ is an explicit polynomial in A and S on each S-panel. Its error has two parts: at most 2.1·10^{−8} from the difference between the stored polynomial for κ and the functional κ of the polynomial state and from the change of the orders 0, 1; and the effect of the errors (F10) of q, x, ln g, which is bounded with 2x₁²κ₁=x₁g₁−∫₀^{x₁}g dx (index 1: η=1) and changes ln σ̃₀ by at most 1.5·10^{−5}. In ϰ(A,·)−ϰ₀ the first part is O(|A|) by Schwarz' lemma, the second O(A²) by Lemma 8.1, so both are integrable for t→−∞. Gauss–Legendre quadrature with 48 nodes per interval is exact for ϰ₀, and for the exponentials e^{mνt} its error is bounded by 8Mρ^{−96}/(1−ρ^{−1}), M a bound on the Bernstein ellipse ρ=4 (expand in Chebyshev polynomials); the part t<−6π is ≤1.9·10^{−5} because |ϰ(A,·)−ϰ₀|≤C|A|.
(ii) *Radius.* Consider the last cone of (F11), t=t_e, and the ray v₁≤1 of Lemma 8.2. In gauge N, σ̃=σ̃₀e^{−μt_e} there. Let u₁ be the time at which y=0 is first reached on N. Before u₁ we have y>0 on v≤1 (if y=0 at some v<1, then y≤0 at v=1 at the same time), so r_v>0 and r_N≥r(u₁,v₁)≥r(v₁)e^{−t_z}. On N, (E2) gives dy/dτ'≥−1+y, so y>0 as long as τ'<−ln(1−y(1)), i.e. r_N≤r(1)(1−y(1)), the quantities on the right being those of the cone t_e.

(F17) (`modulation.py`) Evaluating (i), (ii) with the error bounds of (F10) at the 256 phases S₀=2πk/256 gives ϖ≥−2.7699 at k=228 and ϖ≤−2.8615 at k=67.

*Peak curvature.* In the same way ϖ̃(ln A₁−νS₀)=−ln P+ln σ̃₀(S₀)−γ ln A₁+γνS₀, where now the state is Y(+A₁,S₀) and P=sup_u|h_r(u,0)| in the unit σ̃=1 at this state. `modulation_peak.py` follows the orbits of two phase cells once more as in (F10) and encloses |h_r(u,0)|=|∂_ηH/q|(t,0)/σ̃(t) in every time step. For t<0 one uses σ̃(t)≥e^{−μt} (κ≥0), for t<−2π also the tubes of Lemma 8.1, after the last cone |h_r(u,0)|≤N_m/L₀ (Lemma 9.2).

(F18) For S₀=2π·56/256: 33.14≤P≤33.73 and ϖ̃∈[−3.0898,−3.0722]; for S₀=2π·184/256: 46.32≤P≤47.26 and ϖ̃∈[−3.3829,−3.3629]. Hence max ϖ̃−min ϖ̃≥0.273. ∎

The largest and smallest values of ϖ in float evolutions differ by 0.124, those of ϖ̃ by 0.293 (§10.3 [not included]). So in the mass law the periodic term is really present: M(p)|p−p_*|^{−γ} oscillates by at least ±4.5 % for every family, with period ln λ₁=4.6067… in ln|p−p_*|.

### 9.7 The final mass of the black hole

Theorem 5′ is about the first trapped sphere on a given ray. The final Bondi mass obeys the same law.

**Theorem 9.** Let ε be small, h∈𝒰_AF, d(h)<0, and let M_f=lim m(u,∞) be the final Bondi mass (limit of the Bondi mass as u tends to the event horizon). Then

  (9.4) r_{MTS} ≤ 2M_f ≤ 3.33·r_{MTS}, hence c|d(h)|^γ ≤ M_f ≤ C|d(h)|^γ (r_{MTS} as in Theorem 5).

For every C¹ curve h_p in 𝒰_AF which crosses 𝒲 transversally at p_*, on the side d<0,

  (9.5) **ln M_f(p) = γ ln|p−p_*| + c + ϖ_f(ln|p−p_*|+c′) + o(1)**, p→p_*,

where ϖ_f is continuous, has the period ln λ₁ and does not depend on the family; c, c′ are the constants of Theorem 5′. (The proof is independent of [D1] and shows again that null infinity is complete.)

*Idea.* Outside the trapped sphere 2m can never fall below r_{MTS}. This monotonicity and an exact identity of Morawetz type, (9.8), bound the radiation through every sphere r=const, without any smallness assumption. (CE) transports the bound to r=R=200 r_b, where the coupling to the region outside is only O(r_b/R). What comes in from outside is small, because the critical solution leaves a very weak tail behind (|n|≤0.01, (F20)).

**Setting.** By Lemma 8.3 the state on some cone u=u₀ is, up to an arbitrarily small error, Y(−A₁,S₀). All conditions used below are strict inequalities, so it is enough to verify them for the exact states Y(−A₁,S₀), S₀∈[0,2π]. *In this section the unit of length is r_b(u₀)=1*; v_b is the ray through r=1 on this cone. Let ω:=yΨ=rφ_v/Z̃, e:=Ψ−f, ñ:=n+(𝔪/y)Ψ. The field equations in double null gauge are equivalent to (`verify_final_mass.py`, computer algebra)

  (9.6) r_v=yZ̃, y_v=(Z̃/r)(y(1−y)−ω²), φ_v=ωZ̃/r, f_v=−(Z̃/r)(ω+(1−y)f), r_{uv}=(Z̃/r)(1−y)r_u;
   y_u=(|r_u|/r)((1+f²)y−1), φ_u=−f|r_u|/r, Z̃_u=−(|r_u|/r)f²Z̃, ω_u=(|r_u|/r)(yf+f²ω),

and imply

  (9.7) (2m)_v=ω²Z̃, (2m)_u=−yf²|r_u|;
  (9.8) d[r^{−2}(ω²Z̃ dv+yf²|r_u| du)] = (2|r_u|Z̃/r³)[(ω+yf)²+f²ω²] du∧dv.

On a curve r=const in {y>0} we use the parameter t̂ with dt̂=Z̃dv=|r_u|du/y (increasing to the future). There

  (9.9) dh/dt̂=(y/r)ñ, dΨ/dt̂=(y/r)(ñ−e), d(2m)/dt̂=y²(Ψ²−f²), d(2m+ryΨ²)/dt̂=y²[−e²+2Ψñ−Ψ²(Ψ²−f²)].

‖F‖_r is the L²(dt̂)-norm of F over the part u₀≤u≤u₁ of the curve r=const. As long as y≥0, 2m is non-decreasing in v and non-increasing in u. Since r_v/Ω² is non-increasing in v (Raychaudhuri), y(u,v)>0 implies y>0 for all smaller v on the same cone.

**Lemma 9.5 (continuation).** Let the solution be smooth for u₀≤u<u₂, v₁≤v≤v₂, and on v=v₁ up to u₂ inclusive, with 0≤y≤1 and r≥const>0. Then it extends smoothly beyond u₂. If moreover ρ₀≤2m≤μ, then |f(u,v)|≤|f(u,v₁)|+(μ/2ρ₀)^{1/2}.

*Proof.* 2m is bounded by its supremum μ on u₀; Z̃ decreases in u; ∫ω²Z̃dv≤μ by (9.7). With D_v=(1−y)Z̃/r, (9.6) gives |f(u,v)|≤|f(u,v₁)|+∫(Z̃/r)|ω|e^{D(v′)−D(v)}dv′≤|f(u,v₁)|+μ^{1/2}(∫Z̃r^{−2}e^{2(D(v′)−D(v))}dv′)^{1/2}; the last integral is bounded, and ≤1/(2ρ₀) if 2m≥ρ₀, because Z̃r^{−2}=D_v/(2m). So f is bounded; then ln Z̃, r_u, ω are bounded by (9.6) (the coordinate u being regular on v₁). The right sides of (9.6) are polynomials in these bounded quantities and 1/r, the derivatives satisfy linear equations with bounded coefficients, and the solution extends. ∎

*The exterior.* By (F19) a marginally trapped sphere 𝓢, the first one on its ray v₁≤v_b, forms at some u=u_𝓢, with radius r_𝓢≥ρ₀. Let u_+ be the supremum of the u such that the solution exists on [u₀,u]×[v₁,∞) with y>0, and r→∞ as v→∞ on each of these cones. As r_v/Ω² is non-increasing in v, u_+≤u_𝓢. By the monotonicity of 2m and r

  (9.10) y>0, 2m≥r_𝓢≥ρ₀, r≥r_𝓢≥ρ₀ for u₀≤u<u_+, v≥v₁.

**Lemma 9.6 (energy).** Let u₀≤u′<u₁<u_+, let v′≥v₁ be the ray through (u′,r₁), and let 2m≥ρ, r≥ρ for u′≤u≤u₁, v≥v′. Then on the curve r=r₁

  ∫_{u′≤u≤u₁} y²(Ψ²+f²)dt̂ ≤ (r₁/ρ)²[2m(u′,r₁)+2m(u₁,r₁)−2ρ].

*Proof.* Integrate (9.8) over the region between the ray v′, the cone u₁ and the curve r=r₁, on which r≤r₁. The right side is ≥0, and on the curve ω²Z̃dv+yf²|r_u|du=y²(Ψ²+f²)dt̂. So r₁^{−2}∫y²(Ψ²+f²)dt̂≤∫_{v=v′}r^{−2}yf²|r_u|du+∫_{u=u₁}r^{−2}ω²Z̃dv≤ρ^{−2}{[2m(u′,v′)−2m(u₁,v′)]+[2m(u₁,r₁)−2m(u₁,v′)]}. ∎

*Comparison of parameters.* Let ρ₀≤2m≤μ<1 for 1≤r≤R, u₀≤u≤u₁, and κ(r):=(μ−ρ₀)/(r−μ). On a cone ∂_r ln g=Ψ²/r=∂_r(2m)/(r−2m), on a ray ∂_r ln Z̃=f²/r=∂_r(2m)/(r−2m) ((E3), (9.7)), and dt̂=½g du=Z̃dv. Hence for 1≤r≤r′≤R

  (9.11) on the same cone 1≤dt̂(r′)/dt̂(r)≤e^{κ(r)}; on the same ray e^{−κ(r)}≤dt̂(r)/dt̂(r′)≤1.

**Lemma 9.7 (middle region).** Let a(r)=‖Ψ‖_r, k(r)=μ/(r−μ), j(r)=∫_r^Rk a dr′/r′, |n(u₀,r)|≤n̄(r), X(r)=∫_{r₁}^rr′²dr′/(r′−μ), X₂(r)=∫_{r₁}^rr′³dr′/(r′−μ). Then for 1≤r₁<r≤R

  r a(r) ≤ e^{κ(r₁)/2}[ r₁a(r₁)+r₁j(r₁)+∫_{r₁}^rj dr′+∫_{r₁}^Rn̄(s)X₂(min(r,s))^{1/2}ds/s ] + r j(r) + e^{κ(r₁)}(X(r)/R)‖ñ‖_R.

*Proof.* rΨ(u,r)=r₁Ψ(u,r₁)+∫_{r₁}^rr′h_rdr′ by (9.1). Follow the ingoing ray through (u,r′) back to r=R or to u₀; let h_e be the value of h there. By (CE) h(u,r′)=h_e+J(u,r′), J=∫(𝔪/y)Ψdr″/r″ along this piece of the ray. So ∫_{r₁}^rr′h_rdr′=∫r′dh_e+rJ(u,r)−r₁J(u,r₁)−∫_{r₁}^rJ dr′. By Minkowski's inequality and (9.11) (same ray) ‖J(·,r′)‖_{r′}≤j(r′); replacing dt̂(r′) by dt̂(r) costs at most e^{κ(r₁)/2}. For the rays present on u₀, dh_e=n(u₀,s)ds/s, and for fixed s the function r′(u,s) restricted to r₁≤r′≤r has L²(dt̂(r))-norm ≤e^{κ(r₁)/2}X₂(min(r,s))^{1/2}, because dt̂(r)=(g(u,r)/g(u,r′))|dr′|/y(u,r′) along a ray. For the other rays dh_e=(y/R)ñdt̂ on r=R by (9.9); the integrals of the kernel r′/R over either variable are ≤e^{κ(r₁)}X(r)/R by (9.11), and Schur's test applies. ∎

**Lemma 9.8 (far region).** Let N₀,ν₁,δ₁,N₁,β>0, μ<R, L₀:=R(N₀/ν₁−1)>0, ψ₁,ψ₂ as in the proof of Lemma 9.2, and for x≥1, ζ:=xR/L₀,

 P=x^{−1}+(4β/3)x^{−1/4}, Q=2N₁δ₁ψ₁(ζ)P+δ₁²P², 𝔪₂=x^{−1}(μ/R+∫₁^xQdx′), 𝔪̂=N₁²ψ₂(ζ)+𝔪₂, ŷ=1−𝔪̂, Ŵ=N₁²max(ψ₁(ζ)²,3ψ₂(ζ))+max(Q,3𝔪₂),
 D₁=5/4−2𝔪̂/ŷ−(4/3)Ŵ/ŷ, D₂=D₁−½(N₁²ψ₁(ζ)²+Q).

Assume ŷ>0, D₁>0, D₂>0, x^{−3/4}Ŵ/ŷ<βD₁ for all x≥1, and (9.12) below; let β₂:=sup_x x^{−3/4}Ŵ/(ŷD₂). Let a solution satisfy, for u₀≤u≤u₁, y>0 on r≥R, 2m(u,R)≤μ, |Ψ(u,R)|≤δ₁, and |n(u₀,r)|≤N₀r/(r+L₀) for r≥R. Put L(u)=L₀+∫_{u₀}^u|r_u(u′,R)|du′, x=r/R. Split n=n₁+n₂, Ψ=Ψ₁+Ψ₂ on r≥R: both parts satisfy the linear equation (9.1), dn_i/dρ=−(1−2𝔪/y)n_i+(Ψ_i/y)(Ψ²−3𝔪), with the coefficients 𝔪,y,Ψ²−3𝔪 of the given solution, and

  rΨ₁=∫_R^rn₁dr′, n₁=n on u₀;  rΨ₂=RΨ(u,R)+∫_R^rn₂dr′, n₂=0 on u₀.

Then for r≥R:

(a) |n₁|<N₁r/(r+L), |n₂|<βδ₁x^{−1/4}, |Ψ₂|≤δ₁P(x), 𝔪≤𝔪̂(x), |Ψ²−3𝔪|≤Ŵ(x), ḡ(u,r)≤ḡ(u,R)x^{5/8};
(b) ‖n₂‖_R≤β₂‖Ψ‖_R;
(c) let n_a be a solution of the problem for n₁ with |n_a(u₀,r)|≤ν for r≥R instead; then ‖n_a‖_R≤Fν(R/y_R)^{1/2}, y_R:=1−μ/R, with the constant F of (F21); the part of the norm from L≥L₀+T is ≤Cν(1+T)^{−1/2}; and if n_a(u₀,r)=0 for r≤r_i, then ‖n_a‖_R≤Cνr_i^{−3/16};
(d) if sup_r r²|h_r(u₀,r)|<∞, then sup_r(r+L)²|n₁|/r is bounded by a constant which does not depend on u₁.

(9.12) is the closing condition of Lemma 9.2 with the additional terms: with 𝔪_m:=sup 𝔪₂, y(z):=1−N₁²ψ₂(z)−𝔪_m, y_m:=1−N₁²−𝔪_m, G(z):=y_R^{−1}exp(N₁²∫₀^zψ₁²dz′/z′+∫₁^∞Qdx/x), A(z):=∫₀^z2N₁²ψ₂/(y(1+z′/G))dz′/z′, ΔA:=(2/y_m)∫₁^∞𝔪₂dx/x, B:=(1/y_m)∫₁^∞max(Q,3𝔪₂)dx/x,

  (9.12) e^{ΔA}{ N₀e^{A(∞)}+∫₀^∞(1+1/z)N₁ψ₁N₁²max(ψ₁²,3ψ₂)/(y(1+z/G)) e^{A(z)}dz/z + N₁e^{A(∞)}B } < N₁.

*Proof.* (a) We argue on {v≤v′}, v′ arbitrary. The bounds hold near u₀; let them hold up to some u. ψ₁, ψ₂ are increasing and L≥L₀, so with z=r/L: |Ψ₁|≤r^{−1}∫₀^rN₁r′dr′/(r′+L)=N₁ψ₁(z), Ψ²≤N₁²ψ₁(z)²+Q(x), 𝔪=r^{−1}[2m(u,R)+∫_R^ryΨ²dr′]≤N₁²ψ₂(z)+𝔪₂(x)≤𝔪̂(x), |Ψ²−3𝔪|≤max(Ψ²,3𝔪)≤Ŵ(x), and 𝔪/y<5/8 by D₁>0, which gives the bound of ḡ.
 *n₁.* ḡ increases with r, so −dr/dL=ḡ(u,r)/ḡ(u,R)≥1 along ingoing rays: r+L is non-increasing; −d ln z=(1+zḡ(u,R)/ḡ(u,r))dρ, and ḡ(u,r)/ḡ(u,R)=(y/y(u,R))e^{∫Ψ²dr′/r′}≤G(z). So n̂=(1+1/z)|n₁| satisfies dn̂/dρ≤(2𝔪/y)n̂+(1+1/z)(|Ψ₁|/y)max(Ψ²,3𝔪), and ψ₁(z)≤z/(1+z). Integrating as in Lemma 9.2 (the terms with 𝔪₂ and max(Q,3𝔪₂) with respect to dρ=−dx/x) gives n̂≤ left side of (9.12) <N₁.
 *n₂.* Let K be the maximum of |n₂|x^{1/4}/δ₁ up to the time u. Then |Ψ₂|≤δ₁(x^{−1}+(4K/3)x^{−1/4}). Where the maximum is attained, |n₂|x^{1/4} does not decrease along the ray, i.e. (5/4−2𝔪/y)K≤(x^{−3/4}+4K/3)Ŵ/ŷ. So D₁K≤x^{−3/4}Ŵ/ŷ, K<β. All bounds are improved, hence they hold up to u₁.
 (b) Let c(r)=‖n₂‖_r. Along the rays Z̃ decreases, and rays enter from u₀ with n₂=0; so dc/dρ≤−(1−2𝔪̂/ŷ)c+(Ŵ/ŷ)‖Ψ₂‖_r. Put Γ(x)=∫₁^x(N₁²ψ₁(ζ)²+Q)dx′/x′; then dt̂(r)≤e^{Γ(x)−Γ(x′)}dt̂(r′) on a cone, r′≤r, and ‖Ψ₂‖_r≤x^{−1}e^{Γ(x)/2}‖Ψ‖_R+x^{−1}∫₁^xe^{(Γ(x)−Γ(x′))/2}c dx′. The function c x^{1/4}e^{−Γ/2} tends to 0 for x→∞: n₂x^{1/4} is bounded, Γ=N₁² ln x+O(1), and the length of the curve r=const, u≤u₁, is O(x^{κ₀}) with κ₀<N₁²: it grows like exp∫Ψ²dx/x, where Ψ₂→0 for x→∞, and |Ψ₁|≤F(∞)N₀<N₁ by (c) with ν=N₀ and (F21). At its maximum K′: (5/4−2𝔪̂/ŷ−½xΓ_x)K′≤(Ŵ/ŷ)(x^{−3/4}‖Ψ‖_R+(4/3)K′), i.e. K′≤β₂‖Ψ‖_R.
 (c) Let s=r+L−L₀ (non-increasing along rays, s=r on u₀), and let F(s_*) be the supremum of |n_a|s/(rν) on all rays which start at r≤s_*. With a point this set contains all points of the same cone with smaller r, so |Ψ_a|≤(Fν/r)∫₀^rr′dr′/(r′+L−L₀)≤Fνr/s and d(|n_a|s/r)/dρ≤(2𝔪/y)|n_a|s/r+Fνmax(Ψ²,3𝔪)/y. With w(s_*)=sup∫max(Ψ²,3𝔪)y^{−1}dρ over these rays, F≤e^{2w/3}(1+wF), i.e. F(s_*)≤e^{2w/3}/(1−we^{2w/3}). Here w(s_*)≤∫₁^{s_*/R}(Ŵ/ŷ)dx/x, and always w≤∫₀^∞N₁²max(ψ₁²,3ψ₂)/(y(1+z/G))dz/z+B. A ray which starts at r₀ arrives at r=R with s≥r₀/Ḡ(r₀), Ḡ(r₀)=sup_{r≤r₀}ḡ(u,r)/ḡ(u,R), and dt̂=dL/y there. So ‖n_a‖_R²≤(ν²R²/y_R)∫F²ds/s², which is evaluated in (F21) with a subdivision of the starting radii. The remaining statements follow from F≤F(∞)<∞, s=R+L−L₀ on r=R, and s≥c r_i^{3/8} for the rays starting outside r_i (ḡ(u,r)/ḡ(u,R)≤x^{5/8}).
 (d) As in Lemma 9.2: with ℓ(z)=ln(1+z)−z/(1+z) and n̂₂=(r+L)²|n₁|/r one has |Ψ₁|≤(sup n̂₂/r)ℓ(z), and sup n̂₂≤e^{A(∞)+ΔA}n̂₂(u₀)+I₂sup n̂₂, I₂<1 by (F21). ∎

**Certified data.** Same edge data and equations as in (F12), (F13), the same error bounds.

(F19) `mts_radius.py`. On the cones of (F11), Lemma 8.2 is applied on 8400 label cells to rays v₁≤b (labels at the time of that cone). For every S₀ a marginally trapped sphere with radius ≥ρ₀:=0.2644 (unit r_b(u₀)) forms on such a ray; for the first marginally trapped sphere on N={η=1} the radius is ≥0.2274.

(F20) `exterior_tail.py`. In (F12), (F13) only |n| and |Ψ| are bounded. Here lower and upper bounds of n, Ψ, 𝔪 are advanced for every group of rays, so that the sign of the source (Ψ/y)(Ψ²−3𝔪) is kept. (i) For |A|≤A₁/λ₁², all phases: |n|≤0.00997, |Ψ|≤0.01663, 2m/r≤0.01018 on the rays which entered through the label b at least four half-echoes before. (ii) For the orbits Y(−A₁e^{νt},S₀+t), t≤0, during the last six half-echoes (1024 S₀-cells): 0.00989, 0.01655, 0.01015 for such rays; r|h_r|≤0.2602, |Ψ|≤0.4287, 2m/r≤0.3661 on all rays which entered during these six half-echoes, at all times t≤0; and on the cone t=0, as functions of ℓ=ln(r/r_b):

| ℓ | 0 | 0.5 | 1 | 1.5 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|---|---|
| \|n\| ≤ | 0.2601 | 0.0755 | 0.0243 | 0.0114 | 0.0106 | 0.0103 | 0.0099 | 0.0098 | 0.0098 | 0.0097 |
| \|Ψ\| ≤ | 0.4287 | 0.2614 | 0.1684 | 0.1105 | 0.0721 | 0.0305 | 0.0167 | 0.0119 | 0.0076 | 0.0079 |
| 2m/r_b(u₀) ≤ | 0.3705 | 0.4165 | 0.4537 | 0.4819 | 0.5026 | 0.5269 | 0.5423 | 0.5642 | 0.5898 | 0.6558 |

By the argument of Lemma 9.1 the bounds in (i) persist: if ν≤ν′, ν′²≤𝔪̄ and 3ν′𝔪̄<ν(1−3𝔪̄), and if |n|≤ν, |Ψ|≤ν′, 𝔪≤𝔪̄ holds for every ray at the age of four half-echoes, it holds for all older rays: on a cone |Ψ|≤max(ν′,sup|n|)=ν′ and 𝔪≤max(𝔪̄,ν′²)=𝔪̄ there, and where |n|=ν, d|n|/dρ≤−y^{−1}[(1−3𝔪)ν−3ν′𝔪̄]<0. For the rays present at u=−1, (F12) and Lemma 9.1 with ν=0.308 give |n|≤0.308 after five half-echoes. Let r_i be the radius on u₀ of the ray which starts at r=r_b(−1) on the cone u=−1. By (9.2) Δρ=∫βv ds is bounded on this ray (v decays exponentially), so r_i is comparable to r_b(−1)/r_b(u₀), and r_i→∞ as d(h)→0. So for small ε, with R, ν₁ of (F21),

  (9.13) |n(u₀,r)|≤ν₁ for R≤r≤r_i, |n(u₀,r)|≤0.308 for r≥r_i; hence |n(u₀,r)|≤N₀r/(r+L₀) for r≥R, N₀=0.31.

The cone u₀ is complete: as long as |A|≤A_c, (F12) and Lemma 9.1 bound n, Ψ, 𝔪 on r≥r_b (proof of Theorem 6); during the last half-echo before u₀ (F20)(ii) bounds them on the rays which entered in the last six half-echoes, and Lemma 9.1 on the older ones. So Lemma 9.3 applies with u_e=u₀, and by continuity its bounds hold on the cone u₀ itself: the solution exists for −1≤u≤u₀ and all r≥0, sup_r r²|h_r(u₀,r)|<∞, and therefore 2m(u₀,∞)<∞ and ḡ(u₀,∞)<∞.

(F21) `final_mass.py`. R=e^{5.3}=200.3, μ=0.80, N₀=0.31, ν₁=0.00997, 2m(u₀,R)≤0.57151, |Ψ(u₀,R)|≤0.01663. *Far region* with N₁=0.39, β=0.012, δ₁=0.06273: left side of (9.12) 0.3778; sup x^{−3/4}Ŵ/(ŷD₁)≤0.0099, inf D₁≥0.173, inf D₂≥0.097, β₂=0.0099, F=1.021, F(∞)≤1.241 (so F(∞)N₀<N₁), I₂≤0.220. *Middle region:* start with a(r)≤(r/ρ₀)(2m(u₀,r)+μ−2ρ₀)^{1/2}/(1−μ/r) (Lemma 9.6, y≥1−μ/r) and iterate Lemma 9.7 (upper sums on 1060 cells, best r₁ for every r) together with ‖ñ‖_R≤Fν₁(R/y_R)^{1/2}+(β₂+k(R))a(R): this gives ‖Ψ‖_R≤a_R:=0.42560, ‖ñ‖_R≤n_R:=0.15013. Then

  (9.14) μ₁:=2m(u₀,R)+RΨ(u₀,R)²+2a_Rn_R+δ₁²a_R² ≤ 0.7555 < μ,
     Ψ(u₀,R)²+(2/R)a_R(n_R+D) ≤ 0.06248² < δ₁², D²:=(μ₁−ρ₀)/(1−2δ₁²).

*Homogeneous version:* if n=0 on the initial cone, n₁=0 and 2m(u₀,r)+μ−2ρ₀ is replaced by a constant 𝓔, the same iteration gives ‖Ψ‖_R≤c_E𝓔^{1/2}, c_E=0.3223, and

  (9.15) c_E²[2(β₂+k(R))+δ₁²] ≤ 0.0033 < 1.

**Proof of Theorem 9.** *Step 1 (uniform bounds).* For all u₀≤u<u_+

  (9.16) 2m(u,R)≤μ₁<μ, |Ψ(u,R)|<δ₁.

Let 2m(·,R)≤μ, |Ψ(·,R)|≤δ₁ on [u₀,u₁] (true for u₁ near u₀; that u_+>u₀ follows as in Step 2(i), applied at u₀). Write n₁=n_a+n_b on r≥R, n_b being the part from the rays r≥r_i of u₀. By Lemma 9.8, ‖ñ‖_R≤‖n_a‖_R+‖n_b‖_R+‖n₂‖_R+k(R)a(R), where ‖n_b‖_R→0 as r_i→∞. So for small d(h), all inequalities in (F21) being strict, ‖Ψ‖_R≤a_R, ‖ñ‖_R≤n_R. As |Ψ|≤δ₁ on r=R, −Ψ²(Ψ²−f²)=−2Ψ³e+Ψ²e²≤2δ₁²e²+δ₁²Ψ²; integrating the last equation of (9.9) gives

  2m(u₁,R)+(1−2δ₁²)∫y²e²dt̂ ≤ 2m(u₀,R)+RΨ(u₀,R)²+2a_Rn_R+δ₁²a_R² = μ₁.

So 2m(u₁,R)≤μ₁, and with 2m(u₁,R)≥ρ₀ also ∫y²e²dt̂≤D². From dΨ²/dt̂=(2y/R)Ψ(ñ−e): Ψ(u₁,R)²≤Ψ(u₀,R)²+(2/R)a_R(n_R+D)<δ₁². Both assumptions are improved; by continuity (9.16) holds up to u_+.

*Step 2 (completeness).* Let v_R(u) be the ray which is at r=R on the cone u; it increases with u. (i) v_R(u)→∞ as u→u_+. Suppose v_R→v_*<∞. By Lemma 9.5 the solution extends to a neighbourhood of {u_+}×[v₁,v_*+1]. There r(u_+,v_*)=R, 2m≤μ₁, so y(u_+,v_*)>0 and y>0 on the cone u_+ for v≤v_*. By continuity, for u in some interval beyond u_+ we still have y>0 for r≤R, 2m(u,R)<μ, |Ψ(u,R)|<δ₁; by Lemmas 9.8 and 9.5 the solution exists on these cones for all v, with y≥inf ŷ>0, and r→∞, since −dr/dL≤x^{5/8}. This contradicts the definition of u_+. (ii) L(u)→∞ as u→u_+: otherwise a ray starting at a large radius r₀ would stay at r≥r₀−C r₀^{5/8}>R for all u<u_+, contradicting (i). So the curve r=R has infinite length ∫dt̂≥∫dL. *Null infinity:* the affine length of the ray v up to u′<u_+ is ∫X^udu with X^u=Z̃(u,v)r_u(u,v)/(Z̃(u₀,v)r_u(u₀,v)) (as in the proof of Theorem 6(c)). For v→∞ Z̃(u,v)/Z̃(u₀,v)→1 uniformly for u₀≤u≤u′, because ∂_u ln Z̃=−f²|r_u|/r, f is bounded there (Lemma 9.5 with μ=2m(u₀,∞)) and |r_u|/r≤C x^{−3/8} (Lemma 9.8(a)); moreover |r_u(u,v)|≥|r_u(u,R)| and |r_u(u₀,v)|≤½ḡ(u₀,∞). So the lower limit of these lengths for v→∞ is at least 2(L(u′)−L₀)/ḡ(u₀,∞), which tends to ∞ for u′→u_+: future null infinity is complete, and u=u_+ is the event horizon.

*Step 3 (the final mass).* By Lemma 9.6 y²(Ψ²+f²) is integrable along r=R, so by (9.9) μ_*:=lim_{u→u_+}2m(u,R) exists; ρ₀≤μ_*≤μ₁. Ψ² and dΨ²/dt̂ are integrable along r=R, so Ψ(u,R)→0. We claim 2m(u,∞)−2m(u,R)=∫_R^∞yΨ²dr→0, i.e. 2M_f=μ_*. By Lemma 9.8(d) |Ψ₁|≤(C/r)ℓ(r/L), so ∫_R^∞Ψ₁²dr≤C/L→0. For Ψ₂ let q(r)=limsup|n₂(u,r′)| for u→u_+, r′→r, and K=sup_r q x^{1/4}≤βδ₁. Then limsup|Ψ₂(u,r′)|≤(4K/3)x^{−1/4}; integrating the equation of n₂ along the ray through (u,r) back to u₀, where r→∞ as u→u_+ (for fixed r′ the time at which the ray passes r′ tends to u_+ with u, since L changes by at most r′−r; dominated convergence), we get

  q x^{1/4} ≤ K∫_x^∞ exp(−∫_x^{x′}(5/4−2𝔪̂/ŷ)dx″/x″)·(4Ŵ/3ŷ)dx′/x′ ≤ K(1−(4/5)inf D₁),

because 4Ŵ/3ŷ=(5/4−2𝔪̂/ŷ)−D₁. So K=0: n₂→0 and Ψ₂→0, uniformly on compact r-intervals. Domination: for the given h, 2m≤2m(u₀,∞)<∞, so max(Ψ²,3𝔪)/y≤1/20 and 𝔪/y≤1/40 for r≥R′, all u; the maximum principle for |n₂|x^{3/4} as in the proof of (a), (7/4−1/20)K₂≤(1/20)(δ₁+4K₂) if the maximum is at r≥R′, gives |n₂|, |Ψ₂|≤Cx^{−3/4}. So ∫_R^∞Ψ₂²dr→0.

By (9.7), 2m(u,v)≥2m(u,v_N)≥r_{MTS} for u<u_+ and v beyond the ray N, so 2M_f≥r_{MTS}; and 2M_f≤μ₁≤(0.7555/0.2274)r_{MTS} by (F19). r_b(u₀) is comparable to |d(h)|^γ (§8.6). This is (9.4).

*Step 4 (limit solutions).* Let 𝒳_S, S∈ℝ/2πℤ, be the solution whose state on the labels [0,b] at the times t≤0 is Y(−A₁e^{νt},S+t), continued to r≥r_b by the rays which have entered; its cone u₀={t=0} extends to r=∞ because the rays which entered at time t have r→∞ as t→−∞. (F19)–(F21) and (9.13) with r_i=∞ hold for it, and Steps 1, 2 and the existence of μ_*=:μ_*(S)=lim_{u→u_+}2m(u,R), Ψ(u,R)→0, n₂(u,r)→0 apply (its total mass is infinite; Ψ₁ is not needed in the following).

*Step 5 (trapped spheres with radius close to μ_*).* Claim: for every η>0 there is a marginally trapped sphere of 𝒳_S with radius ≥μ_*−4η on some ray. Let r_+(v)=lim_{u→u_+}r(u,v)≤R and r_H=sup_v r_+(v).
 (i) r_H≤μ_*. Otherwise choose r₃∈(μ_*,r_H) and v′ with r_+(v′)>r₃, so large that 2m(u,R)≤½(μ_*+r₃) from the cone on which v′ meets r=R onwards. On all later cones 2m≤½(μ_*+r₃) for r≤R, so y≥c>0 for r₃≤r≤R, and Z̃(u,v)≥c′Z̃|_{r=R}(v) for v′≤v≤v_R(u) as in (9.11) (these rays stay at r>r₃). Hence R≥∫_{v′}^{v_R(u)}yZ̃dv≥cc′[t̂(v_R(u))−t̂(v′)]→∞ (t̂ on r=R), a contradiction.
 (ii) For every r₃∈(μ_*,R] lim_{u→u_+}2m(u,r₃)=μ_*. By (i) the curves r=const∈[r₃,R] exist for all late times, and y≥c>0 there as in (i). By Lemma 9.6 (from a late u′ on) ∫y²Ψ²dt̂≤C on each of them; integrating over r and using (9.11), ∫dt̂∫_{r₃}^RyΨ²dr<∞. So 2m(u,R)−2m(u,r₃)→0 along a sequence u→u_+; the limit of 2m(u,r₃) exists by (9.9).
 (iii) Let r₃=μ_*+η. Choose a late cone u₃ with 2m(u₃,r₃)≥μ_*−η and let v₃ be the ray through this sphere; there y≤2η/r₃. By Lemma 9.5 |f|≤C_f on v₃ as long as y≥0, C_f independent of the choice of u₃. So by (E2) dy/dρ≤−1+(1+C_f²)y, and y reaches 0 before ρ has increased by 4η/r₃ if η is small; the solution exists that long by Lemma 9.5 (y(u,v₃)>0 implies y>0 for v₁≤v≤v₃, so u<u_𝓢). The radius is ≥(μ_*+η)e^{−4η/r₃}≥μ_*−4η.

*Step 6 (continuity).* Let 𝒵_j be solutions as in Steps 1–3 or limit solutions, with S₀(𝒵_j)→S, r_i(𝒵_j)→∞, whose states on [0,b] at the times −2πi, i=0,1,2,…, converge to those of 𝒳_S. Then μ_*(𝒵_j)→μ_*(S)=:μ_*.
 On every compact part of the cone u₀ the data of 𝒵_j converge to those of 𝒳_S in C¹ (a bounded r is reached only by rays which entered during a bounded number of half-echoes), and so do the solutions on compact subsets of the domain of (9.6).
 *Lower bound.* The sphere of Step 5 is non-degenerate (y_u≠0 there). So for large j 𝒵_j has a marginally trapped sphere of radius ≥μ_*−5η on a ray v₃, and by (9.7) 2m≥μ_*−5η for u<u_+(𝒵_j), v≥v₃. So μ_*(𝒵_j)≥μ_*−5η.
 *Upper bound.* We start the estimates again on a late cone u_T of 𝒳_S. By Steps 3, 4 for 𝒳_S we have, as u_T→u_+: 2m(u_T,R)→μ_*, Ψ(u_T,R)→0; sup_{r≥R}|n₂(u_T,r)|→0 (|n₂|≤βδ₁x^{−1/4}, and n₂→0 uniformly on compact r-intervals); the part of ‖n₁‖_R from later times tends to 0 (Lemma 9.8(c)); and ∫₁^Rn(u_T,r)²dr/r→0 along a sequence: ω and hence Ψ are bounded on 1≤r≤R by (9.6) and Lemma 9.5, so (9.1) along the rays gives sup_{1≤r≤R}‖n‖_r≤C(1+‖n‖_R+∫₁^R‖Ψ‖_rdr/r)<∞. Fix such a u_T, with all these quantities ≤η and the ray through (u_T,r=1) beyond v₃. For large j the same holds for 𝒵_j with 2η, since these are statements about a compact region, apart from n₂ for large r, where |n₂|≤βδ₁x^{−1/4}, and from n_b, ‖n_b‖_R→0. Now apply Lemmas 9.6–9.8 to 𝒵_j on u≥u_T with the splitting of n on r≥R into the continuations of n_a, n_b, the solution of the homogeneous problem with the data n₂(u_T,·) (norm ≤C sup|n₂(u_T,·)|≤Cη by (c); sup|n|x^{1/4} does not increase, by the argument in (a)), and a rest with zero data on u_T (norm ≤β₂‖Ψ‖_R by (b)). Let ξ:=sup_{u≥u_T}2m(u,R)−2m(u_T,R)≥0. For 1≤r≤R, on u≥u_T, the energy 2m(u_T,r)+2m(u₁,r)−2ρ of Lemma 9.6 with ρ=μ_*−5η is ≤ξ+Cη, and 1/ρ≤(1+Cη)/ρ₀ since μ_*≥ρ₀; the values of n on the initial cone u_T enter Lemma 9.7 with at most C(∫₁^Rn²dr/r)^{1/2}≤Cη^{1/2}. In every pass of the iteration of (F21) and for every r we keep the choice (of r₁, or of the bound from the previous pass) made in the homogeneous version; with fixed choices the bound of Lemma 9.7 is linear in a, n̄, ‖ñ‖_R with non-negative coefficients, so the additional terms only add an error O(η^{1/2}). Hence ‖Ψ‖_R≤c_E(1+Cη)(ξ+Cη)^{1/2}+Cη^{1/2}, and as in Step 1

  ξ ≤ RΨ(u_T,R)²+[2(β₂+k(R))+δ₁²]‖Ψ‖_R²+Cη‖Ψ‖_R ≤ [0.0033+o(1)]ξ+Cη^{1/2}, η→0.

 So ξ≤C′η^{1/2} and μ_*(𝒵_j)≤2m(u_T,R)+ξ≤μ_*+C″η^{1/2}. Since η is arbitrary, the claim follows. In particular S↦μ_*(S) is continuous.

*Step 7 (the law).* Let h_p be as in the theorem. By Lemma 7.3 the assumption of Step 6 holds for every sequence p_j→p_*, d(h_{p_j})<0, for which S₀(h_{p_j}) converges. So 2M_f(p)/r_b(u₀)−μ_*(S₀(h_p))→0 as p→p_*. In the notation of the proof of Theorem 4, r_b(u₀)/σ_n and S₀ are, up to o(1), continuous functions of the state w(τ), τ∈[−τ₀,−τ₀/λ₁]. So ln(2M_f)=ln σ_n+ln ℓ̂(w(τ))+o(1) with a continuous function ℓ̂, and the rest of the proof of Theorem 4 applies word for word. ∎

*Remark 1.* Corollaries 7 and 8 hold for M_f in the same way. Numerically (§10.3 [not included]) 2M_f/r_b(u₀) lies between 0.286 and 0.311, M_f exceeds the mass of the first marginally trapped sphere on N by 1–10 %, and the oscillation of ϖ_f is 0.061.

*Remark 2 (no mass gap).* By (9.4) M_f→0 as p→p_*, although the data h_p tend to h_{p_*}≠const. Whether the *final* black hole can be made arbitrarily small by fine tuning has been judged differently on the basis of numerical evolutions. [PHA] left the question open and conjectured that it cannot, because radiation that is scattered back outside the past light cone of the near-singularity falls into the black hole later; the review [GHM, §III.D and Fig. 5] describes the situation in this way (final mass "approximately independent of p"). [COW] found no mass gap. Theorem 9 decides the question for the data in 𝒰_AF: there is no mass gap. The observation behind the conjecture, that at the formation of the horizon the mass outside is almost independent of p, is correct; but this energy is spread over all scales between r_b(u₀) and r_b(−1), it is the tail (F20), and Steps 1 and 3 show that it is radiated to infinity except for a part ≤C r_{MTS}. (Illustration in §10.3 [not included]. For data which do not satisfy r|h_r|<0.18 outside, e.g. with a second, strong ingoing pulse, a mass gap is of course not excluded.)


*[Omitted from this document: §9.8, §9.9 (Corollaries 13, 14), §10 (summary lists; see Part I §§5, 8, 9) and the References of the write-up (see the References of Part I, which contain every work cited in Part II).]*


---

## References

Opened (by the agent of the run, or during preparation of this submission where stated):

- [RT] M. Reiterer, E. Trubowitz, *Choptuik's critical spacetime exists*, https://arxiv.org/abs/1203.3766
- [GHM] C. Gundlach, D. Hilditch, J. M. Martín-García, *Critical phenomena in gravitational collapse*, https://arxiv.org/abs/2507.07636
- [G97] C. Gundlach, *Understanding critical collapse of a scalar field*, https://arxiv.org/abs/gr-qc/9604019
- [HP97] S. Hod, T. Piran, *Fine-structure of Choptuik's mass-scaling relation*, https://arxiv.org/abs/gr-qc/9606087 (abstract page, opened by the agent of the run)
- [MGG99] J. M. Martín-García, C. Gundlach, *All nonspherical perturbations of the Choptuik spacetime decay*, https://arxiv.org/abs/gr-qc/9809059
- [MGG03] J. M. Martín-García, C. Gundlach, *Global structure of Choptuik's critical solution in scalar field collapse*, https://arxiv.org/abs/gr-qc/0304070
- [PHA] M. Pürrer, S. Husa, P. C. Aichelburg, *News from critical collapse: Bondi mass, tails and quasinormal modes*, https://arxiv.org/abs/gr-qc/0411078
- [COW] J. A. Crespo, H. P. de Oliveira, J. Winicour, *The affine-null formulation of the gravitational equations: spherical case*, https://arxiv.org/abs/1910.03439
- [D1] M. Dafermos, *Spherically symmetric spacetimes with a trapped surface*, https://arxiv.org/abs/gr-qc/0403032
- [D2] M. Dafermos, *On naked singularities and the collapse of self-gravitating Higgs fields*, https://arxiv.org/abs/gr-qc/0403033
- [R15] M. Reiterer, *Finite codimension stability of some time-periodic hyperbolic equations (via compact resolvents)*, https://arxiv.org/abs/1510.05310
- [GHW] I. Glogić, D. Hilditch, D. Wallauch, *Existence and stability of discretely self-similar blowup for a wave maps type equation*, https://arxiv.org/abs/2512.16623
- [CR] S. Cicortas, I. Rodnianski, *On critical collapse in the (2+1)-dimensional Einstein-scalar field system*, https://arxiv.org/abs/2612.15843
- [Chr99] D. Christodoulou, *The instability of naked singularities in the gravitational collapse of a scalar field*, Ann. of Math. 149 (1999) 183–217, https://arxiv.org/abs/math/9901147 (opened during preparation of this submission: abstract page and full text)

Earlier and concurrent work (§7); their Zenodo records with abstracts, and the README of [Her26], were opened during the audit of this submission; the record and the PDF of [Nek26], and the PDF of [Mat26a], were opened in revision 1:

- [Gon26a] E. A. Gonçalves, *Exactly one unstable mode: a computer-assisted spectral count for Choptuik's critical spacetime under spherically symmetric perturbations*, Zenodo, https://doi.org/10.5281/zenodo.23270506 (2026-10-09); revised version https://doi.org/10.5281/zenodo.25547669 (2026-12-22)
- [Gon26b] E. A. Gonçalves, *No Unstable Polar Quadrupole Mode for Choptuik's Critical Spacetime*, Zenodo, https://doi.org/10.5281/zenodo.24845615 (2026-12-05)
- [Her26] M. Hernanz, *Critical collapse of a scalar field: the Choptuik solution, its unstable mode and the threshold hypersurface*, GitHub repository https://github.com/marcoshernanz/critical-collapse (README; commits dated 2026-12-21; repository created and pushed 2026-12-22 07:54 UTC, GitHub API)
- [Mat26a] J. Matuzas, *Choptuik's mass law at the threshold of black hole formation: a computer-assisted proof*, Zenodo, https://doi.org/10.5281/zenodo.25566023 (2026-12-23)
- [Mat26b] J. Matuzas, *Choptuik's mass law for a Gaussian pulse: a computer-assisted proof*, Zenodo, https://doi.org/10.5281/zenodo.25605047 (2026-12-24)
- [Nek26] Neko2333OWO, *The exterior of the Choptuik spacetime and a characteristic completion*, Zenodo, https://doi.org/10.5281/zenodo.24226610 (2026-11-14)
- [Sun26] X. Sun, *Choptuik critical solution as a fixed point of an evolution map, and its ℓ = 0 Floquet spectrum*, Zenodo, https://doi.org/10.5281/zenodo.23645466 (2026-10-25)

Abstracts read by the run in its arXiv search (log.md lists them among the nearest prior work); their content is cited through [CR, §1.4]:

- [Zhe26] W. Zheng, *Nonlinear stability of continuously self-similar naked singularities for the Einstein-scalar field equations I: main results*, https://arxiv.org/abs/2605.16235
- [SZ26] J. Singh, W. Zheng, *Nonlinear stability of continuously self-similar naked singularities for the Einstein-scalar field equations II: linearized stability*, https://arxiv.org/abs/2605.16095

Bibliographic record only (content cited through [Chr99, §1], [CR, §1, §1.4] and [D2]):

- [Chr94] D. Christodoulou, *Examples of naked singularity formation in the gravitational collapse of a scalar field*, Ann. of Math. 140 (1994) 607–653, doi:10.2307/2118619 (INSPIRE record 391017, opened during preparation of this submission; no abstract there)

Source of the problem statement, not opened (publisher page not accessible to the agent):

- M. W. Choptuik, *Universality and scaling in gravitational collapse of a massless scalar field*, Phys. Rev. Lett. 70, 9 (1993), https://doi.org/10.1103/physrevlett.70.9
