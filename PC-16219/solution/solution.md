# Complete, asymptotically flat, spherically symmetric Einstein–scalar solutions scatter; critical solutions of uniformly asymptotically flat families are naked singularities

Sources: **LO** = Luk–Oh, arXiv:1402.2984. **KU** = Kehle–Unger, arXiv:2402.10190. **ACH** = An–Chen–He, arXiv:2612.33501. **C86a** = Christodoulou, Commun. Math. Phys. 105 (1986) 337, doi:10.1007/BF01205930. **C87** = Christodoulou, Commun. Math. Phys. 109 (1987) 613, doi:10.1007/BF01208960. **Kommemi** = arXiv:1107.0949. **LOY** = Luk–Oh–Yang, arXiv:1605.03893.  
Section 10 lists what is proved, what is quoted, who deserves credit, and what is not covered. For characteristic data the proofs of Theorems A and B are self-contained; the local theory is in Appendix A. For Cauchy data only the existence and uniqueness of the maximal development is quoted; lean/LOCAL_FACTS.md contains a proof that it has the global null coordinates of section 8, and Appendix B the rest of the local theory. Two supplements treat data of finite total variation without a decay rate: supplement_finite_variation.md for C¹ data, supplement_bv.md for solutions of bounded variation. Nothing here depends on them. The main statements also have machine-checked proofs (Lean 4, folder lean/); section 10 says which ones, and lean/PROBLEM.md explains the two Lean theorems that answer the problem.

**The question.** KU Remark 1.4: a critical solution cannot be a black hole (Christodoulou) and cannot scatter in BV (LO). Two possibilities remain. The problem statement calls them (a) a first singularity at the centre that is not hidden behind an event horizon, and (b) a future complete solution that blows up at infinity in LO's sense. The problem is to rule out (b) or to find an example.

**Answer.** A future complete solution with asymptotically flat C¹ data never blows up at infinity, so (b) cannot occur. As a consequence, the critical solution of every interpolating family of asymptotically flat data, continuous on compact sets and with uniform decay at infinity, is a naked singularity: after finite proper time the centre ends in a singularity with unbounded curvature, there is no black hole region, and future null infinity is incomplete. "Asymptotically flat" is read here as fall-off of an order larger than ½ (sections 0 and 8); the problem does not fix it. Without such a condition, complete solutions that blow up at infinity do exist (Proposition 11).

## 0. Results

**Characteristic data.** Let Ψ be C¹ data on an outgoing cone C_1 from a regular centre Γ={r=0}={u=v}, normalised by ∂\_v r(1,v)=½ (LO Defs 2.2, 2.9). For ω'>½ put  
‖Ψ‖\_{ω'} = sup_{C_1}(1+r)^{ω'}|∂\_v(rφ)| + sup_{C_1}(1+r)^{ω'+1}|∂\_v²(rφ)|.  
We call the data *asymptotically flat of order ω'* if this is finite. LO Def. 2.9 is the same with ω'>1; the weaker condition ω'>½ is what makes the mass finite. Then φ(1,v)→0, and the initial Bondi mass is finite: M_i≤½∫\_{C_1}(r∂\_rφ)²dr≤C(ω')‖Ψ‖\_{ω'}². Cauchy data are treated in section 8.

**Development.** For v≥u≥1 let 𝒬(u,v)={(u',v'): 1≤u'≤u, u'≤v'≤v}. A C¹ solution on 𝒬(u,v) is meant as in LO Def. 2.2: r is continuous with r=0 on Γ, and ∂\_v r, ∂\_u r, ∂\_v(rφ), ∂\_u(rφ) are C¹ up to Γ, with ∂\_v r>0, ∂\_u r<0 and 1-2m/r>0. 𝒫⊂{v≥u≥1} is the union of all 𝒬(u,v) that carry a C¹ solution with data Ψ. (A C¹ solution on 𝒫 is one that is a C¹ solution on each of these sets.) By Proposition A, 𝒫 is relatively open and carries exactly one solution. Put u_+=sup{u:(u,u)∈𝒫}∈(1,∞]. "Future complete" means that this spacetime is future causally geodesically complete. Spheres with ∂\_v r≤0 are not part of 𝒫. In section 1 we show, for smooth data, that nothing is lost: in the cases considered in Theorem A, 𝒫 is the whole maximal development in the usual sense.

**Hypothesis (i)** is condition (1) of LO Def. 2.4: every ingoing radial null geodesic ends on Γ, every outgoing one is future complete, and 𝒫={1≤u<∞, v≥u}. LO define blow-up at infinity (Def. 3.12) only for solutions with (i). Future completeness implies (i) (section 1).

**Hypothesis (G_g)**, for a constant g∈(0,1): f:=1-2m/r≥g on 𝒫.

**Null infinity.** Under (G_g), γ:=-∂\_u r/f is nondecreasing in v with a finite limit γ_∞(u) (Lemma 2; this uses M_i<∞). Put 𝒯(u)=∫\_u^{u_+}γ_∞du'∈(0,∞]. Then 2∫γ_∞du is the retarded time normalised at infinity, and 2𝒯(1) is the total Bondi time of 𝓘⁺ after C_1. "𝓘⁺ is complete" means 𝒯(1)=∞. This is Christodoulou's condition (as stated in Kommemi, Theorem 1.1): transport ∂\_u in parallel along a cone C_{u_1} and consider the affine length of the ingoing null geodesics that it generates. On the ray v this length is ∫\_{u_1}Ω²(u,v)/Ω²(u_1,v)du, where Ω²=4λγ and λ=∂\_v r is nonincreasing in u. If 𝒯(1)<∞, it is at most 𝒯(u_1)/γ(u_1,v), which stays bounded as v→∞. If 𝒯(1)=∞, it tends to ∞ by Fatou's lemma: for fixed u, λ(u,v)/λ(u_1,v)→1 and γ(u,v)/γ(u_1,v)→γ_∞(u)/γ_∞(u_1) as v→∞, and 𝒯(u_1)=∞, because γ_∞ is bounded on [1,u_1].

> **Theorem A.** There is a universal constant g_∗∈(0,1) with the following property. Let Ψ be asymptotically flat of order ω'>½.  
> (a) If (i) holds, in particular if the development is future causally geodesically complete, then (G_{g_∗}) and alternative (S) hold.  
> (b) If (G_g) holds for some g>0, then exactly one of (S), (N) holds. We then say that Ψ is *of type (S)* or *of type (N)*.
>
> **(S) Scattering.** u_+=∞, 𝓘⁺ is complete, (i) holds, and the development is future causally geodesically complete. LO Def. 2.4 (2), (3) hold with R=∞ (global BV scattering). None of (1), (2), (3) of LO Def. 3.12 occurs: the solution does not blow up at infinity.
>
> **(N) Naked singularity.** u_+<∞ and 𝒯(1)<∞. Every cone C_u, u<u_+, is complete and r→∞ along it, so there is no black hole region. 𝓘⁺ is incomplete. The light cone u=u_+ reaches infinity: lim_{u→u_+}r(u,v) is positive for large v and tends to ∞ as v→∞. The centre has proper length at most 2𝒯(1) after C_1 and ends in a first singularity (u_+,u_+) where the curvature blows up: 2m/r³ (for r>0), and so the Kretschmann scalar, which is at least 4(2m/r³)², is unbounded in every neighbourhood of (u_+,u_+) in 𝒫. Moreover, for every u<u_+ there is an r≤2𝒯(u) with r|∂\_rα|(u,r)>1/50, where α=∂\_v(rφ)/∂\_v r and ∂\_r=(∂\_v r)^{-1}∂\_v. So sup_{C_u}|∂\_r²(rφ)|≥1/(100𝒯(u))→∞ as u→u_+.

So no asymptotically flat C¹ solution blows up at infinity. **Alternative (b) cannot occur for such data** (or for the Cauchy data of section 8, Corollary D), whatever topology is used for the family, because a critical solution of this kind would itself be such a solution.

> **Theorem B (critical solutions).** Let (Ψ_τ)\_{τ∈[0,1]} be data that depend continuously on τ in C¹ on compact sets, with sup_τ‖Ψ_τ‖\_{ω'}<∞ for one ω'>½. (Continuity in the norm ‖·‖\_{ω'} implies this.) Suppose that the development of Ψ_0 is future causally geodesically complete and that of Ψ_1 is not, for instance because it contains a black hole. Let τ_∗=sup{τ: Ψ_τ has a future complete development} (KU write λ_∗). Then the development of the critical data Ψ_{τ_∗} is of type (N).  
> The same holds for families of smooth Cauchy data on R³ with a regular centre that depend continuously on τ on compact sets and are asymptotically flat uniformly in τ (condition (C) of section 8; type (N) and the continuity on compact sets are defined there for Cauchy data). Trapped and antitrapped spheres on the initial hypersurface are allowed.

> **Corollary C.** For every Φ∈C_c^∞((1,∞)), Φ≢0, there is an a_∗∈(0,∞) such that the data ∂\_v(rφ)(1,v)=a_∗Φ(v) are of type (N). There are also smooth, asymptotically flat Cauchy data on R³ with compactly supported scalar field whose development is of type (N).

**On the topology.** The bound on the norm in Theorem B cannot be dropped. Let ∂\_v(rφ)(1,v)=Φ(v), Φ∈C_c^∞((1,∞)), be data whose development is not future complete (such Φ exist, see the proof of Corollary C), for instance because it contains a black hole. Put Ψ_τ=0 for τ≤½, and let Ψ_τ be given by Φ(1+(v-1)(τ-½)) for τ>½. These are rescalings of Φ, so their developments are not future complete either. They leave every compact set as τ↓½, so the family is continuous in C^∞ on compact sets. Its critical solution is Minkowski space, which is of type (S). In such topologies (b) is excluded too, but (a) need not occur. KU (Remark 1.1) leave the topology open; they call C^∞ convergence on compact sets "inadequate for addressing asymptotic stability questions" and think of a topology that "respects asymptotic flatness". The uniform bound is our form of this requirement.

**Idea of the proof.** (1) *Gap.* If all ingoing rays reach the centre, then f≥g_∗ everywhere (Lemma 1, due to ACH). (2) *Mass cannot sit still.* Under such a gap, a sphere r=ρ_0 cannot carry mass for a long time without flux through it (Lemma 3), because a regular centre would then have to support a static configuration. (3) *Halving.* So a solution that has mass ≤ℓ inside r=2Aℓ, and a small scale invariant derivative Z=r|∂\_rα| outside r=Aℓ, has the same property with ℓ/2 after a time ≤K_0A²ℓ (Proposition 4). (4) *Iteration.* In each step an ingoing ray moves inwards. Measured in r^{1/2}, the displacements are bounded by multiples of ℓ^{1/2}, (ℓ/2)^{1/2}, (ℓ/4)^{1/2}, …, so their sum is finite, and a ray that starts far enough outside stays far outside during the whole iteration. Along this ray Bondi time is comparable with the decrease of r. So the iteration takes only a finite Bondi time. If the total Bondi time is infinite, the iteration therefore ends on a regular cone, with Z≤1/50 for all r (Lemma 5), and a barrier argument gives decay and scattering (Lemma 7, section 6). If it is finite, the same barrier argument shows that the centre ends in a singularity. (5) *Critical solutions.* The gap f≥g_∗ passes to limits of complete solutions. Scattering is stable. So a critical solution has the gap and does not scatter: it is of type (N).

**Where to look first.** The new steps are Lemma 3, Proposition 4 (above all its Step 3) and the iteration in Lemma 5. Lemma 1 is due to ACH. Lemmas 6 and 7, section 6 and Appendix A are barrier arguments, integrations along characteristics and standard local theory. Section 7 is short: it combines Theorem A with continuous dependence. Section 8 transfers the result to Cauchy data and contains no new idea.

## 1. Notation, equations, local theory

λ=∂\_v r, ν=∂\_u r, f=1-2m/r, μ=2m/r=1-f, κ=λ/f, γ=-ν/f, Ω²=-4λν/f (metric -Ω²du dv+r²dS²),  
α=∂\_v(rφ)/λ, β=∂\_u(rφ)/ν, θ=α-φ=r∂\_vφ/λ, ζ=β-φ=r∂\_uφ/ν.  
On a cone C_u={u=const} we use r as coordinate; α'=∂\_rα|\_u=λ^{-1}∂\_vα and **Z=r|α'|**. "(u,r=ρ)" is the point of C_u with area radius ρ.  
On an ingoing ray (v fixed) s=-log r increases to the future. On a curve {r=ρ} the time element is dt_ρ=γdu=κdv.

Letters that are introduced inside a proof keep their meaning only in that proof.

r, m, φ, α, β, θ, ζ, f, Z and dt do not depend on the labels u, v. Everything scales under (r,m)→a(r,m) with φ fixed, and everything except α, β, φ themselves is invariant under φ→φ+c.

**Metric form.** The field equations are R_{μν}=2∂\_μφ∂\_νφ and □φ=0 (the normalisation of LO). Without any sign assumption, with m defined by 1-2m/r=-4λν/Ω²,  
∂\_u(rλ)=∂\_v(rν)=-Ω²/4, ∂\_u(ν/Ω²)=-r(∂\_uφ)²/Ω², ∂\_v(λ/Ω²)=-r(∂\_vφ)²/Ω²,  
∂\_u m=-2r²λ(∂\_uφ)²/Ω², ∂\_v m=-2r²ν(∂\_vφ)²/Ω². (1.1)

**Completeness implies (i)** (LO Remark 2.6). On an ingoing ray in 𝒫, dσ=Ω²du is an affine parameter, and dr/dσ=ν/Ω²<0 is nonincreasing by (1.1). So r decreases to 0 within a finite σ, unless the ray ends before. If 𝒫 is future complete, every ingoing ray therefore reaches Γ: (v,v)∈𝒫 for all v≥1. So 𝒫={1≤u<∞, v≥u}. The outgoing rays are complete by assumption.

**The usual maximal development.** Let the data be smooth, and let ℳ be the quotient of the usual maximal globally hyperbolic development. With a point, ℳ contains the past of the point in {u≥1}. By Proposition A (4) the solution on 𝒫 is smooth, also at the centre, so 𝒫⊂ℳ.  
(1) *If ℳ is future causally geodesically complete, then 𝒫=ℳ.* On Γ, rν=0, and every cone starts on Γ, so (1.1) gives ν<0 off Γ. As above, every ingoing ray reaches Γ, where rλ=0. So (1.1) gives λ>0, and f=-4λν/Ω²>0 off Γ.  
(2) *If (G_g) holds, then 𝒫=ℳ.* By Lemma 2 (1), 𝒫={1≤u<u_+, v≥u}. If ℳ were larger, it would contain a point with u≥u_+, and so the point (u_+,u_+) of the centre. At a regular point of the centre λ=-ν>0 and f=1. So 𝒬(u_+,u_+) would carry a C¹ solution as in section 0, and u_+ would not be the supremum, because 𝒫 is open.  
So "future complete", "no black hole region" and "first singularity" have their usual meaning in Theorems A and B. (This paragraph only compares 𝒫 with the usual notions. The proofs for characteristic data do not use it.)

**Equations** for λ>0, ν<0, f>0. They were checked with sympy in three steps: (1.1) from the field equations (code/check_cauchy_local.py), (E1) and (E2) from (1.1) (code/check_section6.py), and (E3)–(E8) from (E1), (E2) and the wave equation (code/check_solution_identities.py).
- (E1) ∂\_uλ=∂\_vν=(μ/(fr))λν. So -ν is nondecreasing in v and λ is nonincreasing in u (when m≥0).
- (E2) ∂\_v m=½fλθ², ∂\_u m=½fνζ². So m is nondecreasing in v and nonincreasing in u. If the cones start on Γ, where m=0, then m≥0. On C_u: ∂\_r m=½fθ².
- (E3) ∂\_v log γ=λθ²/r ≥ 0, ∂\_u log κ=νζ²/r ≤ 0.
- (E4) On C_u: r∂\_rφ=θ, ∂\_r(rφ)=α, r∂\_rβ=-(μ/f)ζ, and rθ=∫\_0^r r'α'dr'. On ingoing rays: dα/ds=(μ/f)θ.
- (E5) On ingoing rays, r>0: d(rα')/ds=-(1-2μ/f)rα'+S with S=f^{-1}θ(θ²-3μ).
- (E6) ∂\_u(λθ)=-(λ/r)νζ, ∂\_v(νζ)=-(ν/r)λθ.
- (E7) ∂\_u(r²∂\_vφ)+∂\_v(r²∂\_uφ)=0: the 1-form r²∂\_vφ dv - r²∂\_uφ du is closed.
- (E8) ∂\_u∂\_v log λ=(λν/(r²f))(θ²-2μ).

*Regularity.* For a C¹ solution λ, ν, ∂\_v(rφ), ∂\_u(rφ), m are C¹ for r>0, so (E1)–(E4), (E6), (E7) hold classically. In (E5) and (E8) one differentiates ∂\_vα and ∂\_v log λ in u. By (E4) and (E1), ∂\_uα=-(μν/(fr))θ and ∂\_u log λ=μν/(fr) have continuous v-derivatives for r>0. So ∂\_vα and ∂\_v log λ are C¹ in u, the mixed derivatives commute, and (E5), (E8) hold classically too. α' is continuous up to Γ, so Z≤Cr and |θ|≤Cr near Γ on compact subsets of 𝒫. There also |ζ|≤Cr, because (E4) gives ∂\_rζ=-(μ/(fr))ζ-θ/r on C_u, and ζ=0 on Γ.

We often use |θ²-3μ|≤max(θ²,3μ) for μ≥0.

**Local theory.** Appendix A contains, with proofs, what we need for C¹ data: existence and uniqueness on 𝒫, a continuation criterion, and continuous dependence on compact subsets of 𝒫 (Proposition A (1)–(3)). Smooth data give smooth solutions (Proposition A (4)).

## 2. The gap bound, and developments with a gap

In sections 2–7 the data are asymptotically flat of some order ω'>½. Sections 2–4 use only that they are C¹ and that M_i<∞.

For 0<d≤0.18 put g(d)=½e^{-4/d}(1-d/2)log(1/(1-d/2)), and g_∗=g(0.18)≈9.6·10⁻¹².

**Lemma 1 (gap bound; ACH Prop. 3.3 in the neutral case).** Let P=(u_0,v_2) be a point with r(P)=ϱ>0, let 0<d≤0.18, and let v_1<v_2 with r(u_0,v_1)=(1-d)ϱ. Suppose that the ingoing rays v∈[v_1,v_2] starting on C_{u_0} reach Γ, and that λ>0, ν<0, f>0, m≥0 on them. Then f(P)≥g(d).  
In particular **(i) implies (G_{g_∗})**, since then every cone starts on Γ and v_1 exists for d=0.18.

This is due to An–Chen–He. The proof is repeated, specialised to zero charge, so that nothing here depends on a recent preprint.

*Proof.* Write r_i(u)=r(u,v_i), and likewise f_i, m_i, ν_i, γ_i. As -ν is nondecreasing in v, r_2 decreases at least as fast as r_1, so r_2-r_1≤dϱ for u≥u_0. When r_1 reaches 0, r_2≤dϱ<(1-d/2)ϱ. So there is a first u_1>u_0 with r_2(u_1)=(1-d/2)ϱ, and r_1>0 on [u_0,u_1]. There r_2≥(1-d/2)ϱ and r_1≤(1-d)ϱ, so r_2-r_1≥dϱ/2; and  
L:=log(r_2/r_1)≤log(r_2/(r_2-dϱ))≤log((1-d/2)/(1-3d/2))<1/4.

(a) By (E1), ∂\_r(r(-ν))=γ on C_u, and γ is nondecreasing in r. So r_2(-ν_2)≥γ_1(r_2-r_1), whence γ_1≤(2/d)(-ν_2)=(2/d)f_2γ_2.  
(b) By (E6), W=νζ satisfies ∂\_rW=((-ν)/r)θ on C_u. So W_2=W_1+I with, using (-ν)²/γ=f(-ν), ∂\_rγ=γθ²/r and Cauchy–Schwarz,  
I²≤[∫γθ²dr/r]·[∫f(-ν)dr/r]≤γ_2(-ν_2)L.  
(c) 𝖥_i:=-∂\_u m_i=W_i²/(2γ_i). So 𝖥_2≤(W_1²+I²)/γ_2≤(2γ_1/γ_2)𝖥_1+L(-ν_2)≤(4/d)f_2𝖥_1+L(-ν_2).  
(d) ∂\_u f_2=[2𝖥_2-(1-f_2)(-ν_2)]/r_2≤f_2[(8/d)𝖥_1+(-ν_2)]/r_2-(1-2L)(-ν_2)/r_2, and 1-2L≥1/2.  
Since ∫𝖥_1du≤m_1(u_0)<(1-d)ϱ/2 and r_2≥(1-d/2)ϱ, the integral over [u_0,u_1] of the coefficient of f_2 is at most 4/d+log(1/(1-d/2)). As f_2(u_1)>0, Gronwall gives f(P)≥½e^{-4/d}(1-d/2)log(1/(1-d/2)). ∎

**Lemma 2 (developments with a gap).** Assume (G_g).  
(1) 0≤m≤M_i on 𝒫, and 𝒫={1≤u<u_+, v≥u}. More generally, if u_1<u_+ and f is bounded below by a positive constant on 𝒫∩{u≤u_1}, then {1≤u≤u_1, v≥u}⊂𝒫.  
(2) For u_1<u_+, γ is bounded on {u≤u_1}, and r(u,v)→∞ as v→∞, uniformly for u≤u_1. Every cone C_u, u<u_+, has infinite affine length.  
(3) γ_∞(u)=lim_{v→∞}γ(u,v) is finite, and γ(u,v)≤γ_∞(u)≤γ(u,v)exp(2M_i/(g r(u,v))).  
(4) r(1,v)-r(u,v)≤∫\_1^uγ_∞du'. If 𝒯(1)<∞, then u_+<∞, and the centre has proper length at most 2𝒯(1) after C_1.  
(5) Suppose only that f≥g on 𝒫∩{u<u'} for some u'≤u_+. Then (1)–(3) hold there. If u'<u_+, then C_{u'}⊂𝒫, and for every g'<min(0.9, inf_{C_{u'}}f) there is ε>0 with f≥g' on 𝒫∩{u'≤u<u'+ε}.

*Proof.* (1) (E2) and m=0 on Γ give 0≤m≤M_i. Let 1<u_1<u_+ and f≥g on 𝒫∩{u≤u_1}. (For u_1=1 the claim is C_1⊂𝒫, which holds by Proposition A.) The set {(u,u):u≤u_1} is a compact subset of the open set 𝒫, so for some ε>0 the strip {u≤v≤u+ε, u≤u_1} lies in 𝒫. Suppose that {u≤u_1, v≥u} is not contained in 𝒫. Then V:=sup{v:(u_1,v)∈𝒫}<∞, (u_1,V)∉𝒫 because 𝒫 is open, and 𝒬°:={1≤u≤u_1, u≤v<V}⊂𝒫. On the segment {u=1, v≤V} and on the curve {v=u+ε, u≤u_1}, which are compact subsets of 𝒫, all functions are bounded. These are the starting values for what follows. On 𝒬°∩{v≥u+ε}, r is bounded below, since λ>0. By (E3), κ≤κ(1,v)≤1/(2g), so λ≤1/(2g). By (E1), ∂\_v log(-ν)=μκ/r is bounded, hence |ν|^{±1} is, and then ∂\_u log λ=μν/(fr) and λ^{-1} are bounded. (E6) is a linear system for (λθ,νζ) with bounded coefficients, so θ and ζ are bounded there. So (E5) is a linear equation for rα' with bounded coefficients, and α' is bounded there. On the strip α' is bounded by compactness. By Proposition A (2), (u_1,V)∈𝒫, a contradiction. (This part of the proof does not use M_i<∞.)  
(2) Put v_a=u_1+1. For v≥v_a and u≤u_1, (E3) and ∫θ²dr=2∫f^{-1}dm≤2M_i/g on C_u give γ(u,v)≤γ(u,v_a)exp(2M_i/(g r(u,v_a))), which is bounded, because (u,v_a) ranges over a compact set. For v≤v_a use monotonicity. As -ν≤γ, r(u,v)≥r(1,v)-C(u_1). The affine length of C_u is ∫Ω²dv=4∫γdr=∞.  
(3) The same computation from (u,v) to infinity.  
(4) -ν≤γ≤γ_∞. If 𝒯(1)<∞, choose v with r(1,v)>𝒯(1). The ray v never reaches Γ, so u_+≤v. On Γ, f=1 and λ=-ν, so Ω=2(-ν), and the proper length ∫Ωdu is at most 2𝒯(1).  
(5) The first claim is clear from the proofs. Let u'<u_+. By continuity f≥g on 𝒫∩{u≤u'}, so C_{u'}⊂𝒫 by (1), and r→∞ along it as in (2). (For u'=1 this is clear without the hypothesis: C_1⊂𝒫, λ=½ on C_1, and inf_{C_1}f>0, because f>0 is continuous and tends to 1 at both ends.) Choose V with r(u',V)≥40M_i+1. By compactness there is ε>0 such that {u'≤u<u'+ε, u≤v≤V}⊂𝒫, with f≥g' and r(u,V)≥20M_i there. On 𝒫∩{u'≤u<u'+ε, v≥V} we have r≥20M_i and m≤M_i, so f≥0.9. ∎

## 3. No long window with mass but almost no flux

**Lemma 3.** For every g∈(0,1), ρ_0≥1 and κ_1∈(0,1] there are T_1,ε_3>0 depending only on (g,ρ_0,κ_1) such that the following is impossible under (G_g): a segment 𝒞={r=ρ_0, u_a≤u≤u_b}⊂𝒫 with ∫\_𝒞dt≥T_1, with m≥κ_1 at its initial point p_a, and with ∫\_𝒞(θ²+ζ²)dt≤ε_3 (here dt=dt_{ρ_0}).

*Proof.* Put T_1=eρ_0/g, v_a=v(p_a), m_0=m(p_a). Since f(p_a)>0, 2κ_1≤2m_0<ρ_0.  
Let 𝒟={r≤ρ_0, v≥v_a, u≤u_b}. For x=(u,v)∈𝒟 the ingoing ray through x, followed to the past, and the cone C_u, followed outward, both meet 𝒞 and stay in 𝒟 until then, because λ>0>ν. So u_a≤u≤u_b and v_a≤v≤v(p_b) on 𝒟, where p_b is the end point of 𝒞, and 𝒟 is compact. Let F_v(x)=∫ζ²|dr|/r along the ray from 𝒞 to x and F_u(x)=∫θ²dr/r along C_u from x to 𝒞. By (E3)  
p(x):=κ(x)/κ_𝒞(v)=e^{-F_v(x)}, q(x):=γ(x)/γ_𝒞(u)=e^{-F_u(x)},  
where κ_𝒞(v), γ_𝒞(u) are the values on 𝒞 on the same ray, respectively the same cone.

*Energy estimate towards the centre.* Let y=(u_y,v_y)∈𝒟 with r(y)≥2κ_1. Let Δ(y)={v≥v_y, u≤u_y, r≤ρ_0} be the region bounded by 𝒞, the ray through y and the cone through y. Since r≥r(y) on it, Δ(y)⊂𝒟∩{r≥r(y)}. Suppose F_v,F_u≤1 on Δ(y), so p,q∈[1/e,1]. Put a=λθ, b=νζ and  
ω=a²dv/κ_𝒞(v)+b²du/γ_𝒞(u).  
On level sets of r, ω=f²(pθ²+qζ²)dt; on ingoing rays ω=fqζ²|dr|; on cones ω=fpθ²dr. By (E6), and with λ(-ν)du dv=f dt dr,  
|dω|≤(2f/r)|ab|(p+q)du dv=(2f²/r)|θζ|(p+q)dt dr≤(2e/r)f²(pθ²+qζ²)dt dr,  
because p+q≤2 and p,q≥1/e. Let E(ρ) be the integral of ω over Δ(y)∩{r=ρ} and Ê(ρ) its integral over the parts of the two null sides in {r≥ρ}. Stokes on Δ(y)∩{r≥ρ} gives  
E(ρ)+Ê(ρ)≤E(ρ_0)+2e∫\_ρ^{ρ_0}E(ρ')dρ'/ρ',  
and E(ρ_0)≤ε_3. By Gronwall Ê(r(y))≤ε_3(ρ_0/r(y))^{2e}. With f≥g and p,q≥1/e,  
F_v(y),F_u(y)≤(e/(g r(y)))Ê(r(y))≤C_∗ε_3, C_∗:=(e/(2κ_1g))(ρ_0/(2κ_1))^{2e}.  
*Continuity.* Let ε_3 satisfy C_∗ε_3≤1/2. The maximum of F_v and F_u over 𝒟∩{r≥ρ} is continuous in ρ∈[2κ_1,ρ_0] (F_v, F_u are uniformly continuous there, and a point with r slightly below ρ is joined to {r=ρ} in 𝒟 by a short piece of its ingoing ray). It vanishes at ρ=ρ_0, and where it is ≤1 it is ≤1/2 by the estimate just proved. So it is ≤C_∗ε_3 for all ρ∈[2κ_1,ρ_0].

*Conclusion.* Follow the ray v=v_a inward from p_a. While it is in 𝒟 and r≥2m_0, the time on 𝒞 swept by its cones is ∫γ_𝒞du=∫|dr|/(fq)≤(e/g)(ρ_0-2m_0)<T_1. So it stays in {u<u_b} and reaches a point p_f with r(p_f)=2m_0. By (E2), m(p_f)≥m_0-½∫fζ²|dr|≥m_0-½ρ_0C_∗ε_3. Hence  
f(p_f)=1-m(p_f)/m_0≤ρ_0C_∗ε_3/(2κ_1).  
If ε_3 is also so small that the right side is <g, this contradicts (G_g). ∎

**A shorter second proof of Lemma 3.** (Not used below. The agent of review 28, who had seen only the statement, found it.) By (E1) and (E6), for every real k,  
∂\_u(r^kλθ²)+∂\_v(r^kνζ²)=λνr^{k-1}[(k-μ/f)(θ²+ζ²)-4θζ]. (3.1)  
Take k=3+1/g. Since μ/f=1/f-1≤1/g-1 and 4|θζ|≤2(θ²+ζ²), the right side is ≤-2λ(-ν)r^{k-1}(θ²+ζ²). Integrate over {u_a≤u≤u_b, r≤ρ_0}, a compact subset of 𝒫. On Γ, r^kλθ² and r^kνζ² vanish, and the right side of (3.1) is bounded near Γ, because |θ|,|ζ|≤Cr there and k>4. So we can integrate up to Γ. The boundary term on C_{u_b} has the good sign. On C_{u_a}∩{r≤ρ_0}, ∫θ²dr≤2m/g≤ρ_0/g by (E2), and on 𝒞, λdv=(-ν)du=f dt with f≤1. So  
2∬λ(-ν)r^{k-1}θ²du dv≤ρ_0^{k+1}/g+ρ_0^k∫\_𝒞(θ²+ζ²)dt. (3.2)  
Suppose that ∫\_𝒞(θ²+ζ²)dt≤κ_1. On 𝒞, dm/dt=½f²(θ²-ζ²)≥-½ζ², and m≥κ_1 at p_a. So m≥κ_1/2 on 𝒞. Put ρ_1=κ_1/2<ρ_0. As 2m<r, m(u,ρ_1)<κ_1/4. So ∫\_{ρ_1}^{ρ_0}θ²dr≥∫\_{ρ_1}^{ρ_0}fθ²dr≥κ_1/2 on every cone C_u, u_a≤u≤u_b. By (E1), ∂\_r log(-ν)=μ/(fr)≤1/(gr) on C_u, so -ν≥(ρ_1/ρ_0)^{1/g}(-ν)(u,ρ_0) for ρ_1≤r≤ρ_0. And (-ν)(u,ρ_0)du=f dt≥g dt on 𝒞. So the left side of (3.2) is at least gκ_1ρ_1^{k-1}(ρ_1/ρ_0)^{1/g}∫\_𝒞dt, and ∫\_𝒞dt is bounded by a constant that depends only on (g,ρ_0,κ_1). This proves Lemma 3 with ε_3=κ_1 and any T_1 larger than this constant. (M_i<∞ is not used.) ∎

## 4. Halving the scale

Fix g∈(0,1). For A≥1 put δ=10⁴A^{-3/2}. For ℓ>0 we say that **(H_ℓ) holds at u** if  
m(u,r=2Aℓ)≤ℓ and Z(u,r)≤δ for all r≥Aℓ.

**Proposition 4.** There are A,K,K_0≥1 depending only on g such that under (G_g) the following holds. If (H_ℓ) holds at u_0 and ∫\_{u_0}^{u_+}γ(u,r=2Aℓ)du>K_0A²ℓ, then there is u_1∈(u_0,u_+) such that (H_{ℓ/2}) holds at u_1, and  
v>u_1 and r(u_1,v)^{1/2}≥r(u_0,v)^{1/2}-Kℓ^{1/2} for every v with r(u_0,v)^{1/2}≥(2Aℓ)^{1/2}+Kℓ^{1/2}. (4.0)

By scaling we take ℓ=1 (divide r, m, u-1 and v-1 by ℓ; this preserves Γ={u=v} and λ=½ on C_1), and we write **R=2A**.

*Order of the constants.* ρ_0=10⁴ and κ_1=1/4; then T_1,ε_3 from Lemma 3; then ε_4=min(1,ε_3/(2T_1)) and e_4=ε_4^{1/2}; then K_0=64/ε_4; and last A, large depending on all the others. Every "o(1)" is a quantity that tends to 0 as A→∞ with the other constants fixed, uniformly in the solution and in the point; in particular no o(1) depends on M_i. "A large" always means larger than a number depending only on g. We also require A^{1/2}≥ρ_0 and δ≤1/50. For g=g_∗, code/check_constants.py exhibits an explicit admissible A.

*Exterior time.* t(u)=∫\_{u_0}^uγ(u',r=R)du' and t_max=K_0A². By hypothesis there is u_max∈(u_0,u_+) with t(u_max)=t_max. Unless stated otherwise u_0≤u≤u_max, so 0≤t≤t_max.  
*Gauge.* c=α(u_0,r=R) is a constant; ᾱ=α-c, β̄=β-c, φ̄=φ-c. So θ=ᾱ-φ̄, ζ=β̄-φ̄. Let v_0=v(u_0,r=R).  
*Ledger.* G(u)=(R/2)(1-f e^{-φ̄²}) evaluated at (u,r=R). Along r=R,  
dG/dt=½e^{-φ̄²}f²(ᾱ²-β̄²), d(Rφ̄)/dt=f(ᾱ-β̄), (4.1)  
and m(u,R)≤G≤m(u,R)+½Rφ̄(u,R)², since 1-f≤1-fe^{-φ̄²}≤(1-f)+φ̄².

### Step 1: the region r≥A

**Claim 1.** For u_0≤u≤u_max: m(u,R)≤G(u)≤4, and Z≤δ for r≥A. Moreover |ᾱ(u,R)|≤η:=4δlog A, and on every ray  
-dr/dt≤2(r/R)^{1/2} as long as r≥R. (4.2)

*Initial cone.* On [A,2A], f≥1-2/A, so ∫\_A^{2A}θ²dr≤2.1. From ∂\_r(rθ)=rα' and |rα'|≤δ, |rθ(r)|≥R|θ(R)|-δ(R-r). With (x-y)\_+²≥½x²-y²,  
2.1≥½θ(R)²∫\_A^{2A}(R/r)²dr-δ²∫\_A^{2A}((R-r)/r)²dr≥Aθ(R)²-0.23δ²A.  
As φ̄(u_0,R)=-θ(u_0,R), this gives G(u_0)≤1+Aθ(R)²≤3.1+o(1).

*Bootstrap.* Fix V>v(u_max,R), and work on the compact set {u_0≤u≤u_max, v≤V, r≥A}. Assume there, up to some u, m(u,R)≤12 and Z≤2δ. (At u_0 the stronger bounds m≤1, Z≤δ hold.) We show m(u,R)≤4 and Z≤δ, which closes the argument; then V→∞, since no constant depends on V.

(1a) On [A,2A], m≤12 and f≥1-24/A, so ∫\_A^{2A}θ²dr≤25. As above, |rθ(r)|≥A|θ(A)|-2δ(r-A), so  
25≥½θ(A)²∫\_A^{2A}(A/r)²dr-4δ²∫\_A^{2A}((r-A)/r)²dr≥¼Aθ(A)²-½δ²A, i.e. |θ(A)|≤10A^{-1/2}+1.5δ.  
Then for r≥A, |θ(r)|≤(A/r)|θ(A)|+2δ(1-A/r)≤**10A^{1/2}/r+2δ**.  
(1b) For r≥R, m≤12+½∫\_R^r θ²≤12+∫\_{2A}^r(100A/r'²+4δ²)dr'≤62+4δ²r. So for all r≥A: **μ≤124/r+8δ²**, and for A large f≥0.99 and 1-2μ/f≥0.99.  
(1c) |S|≤1.02(10A^{-1/2}+2δ)(372/A+24δ²)≤4000A^{-3/2} for A large.  
By (E5), dZ/ds≤-0.99Z+4000A^{-3/2} on ingoing rays, and the right side is negative when Z≥δ=10⁴A^{-3/2}. All rays in the region start on C_{u_0} with r≥A, where Z≤δ. Hence Z≤δ.  
(1d) *Rays.* On a ray, -dr/dt=fγ(u,r)/γ(u,R). For r≥R, (E3) and (1a) give  
log(γ(u,r)/γ(u,R))≤∫\_R^r(200A/r'²+8δ²)dr'/r'≤25/A+8δ²log(r/R),  
which implies (4.2) for A large. So r^{1/2} decreases at rate at most R^{-1/2} while r≥R. A ray that meets r=R at time t≤t_max therefore started at r(u_0,v)≤R(1+t_max/R)²≤A⁴, for A large.  
(1e) *ᾱ on r=R.* Let the ray through (u,R) start at r_0=r(u_0,v)∈[R,A⁴]. On C_{u_0}, |α(u_0,r_0)-c|≤∫\_R^{r_0}Zdr/r≤δlog(r_0/R). Along the ray, by (E4), (1a), (1b), α changes by at most  
1.02∫\_R^{r_0}(124/r+8δ²)(10A^{1/2}/r+2δ)dr/r≤200A^{-3/2}+20δ³log(r_0/R).  
As log(r_0/R)≤3log A, |ᾱ(u,R)|≤η for A large.  
(1f) By (4.1), G(u)≤G(u_0)+½t_maxη²=3.1+o(1)≤4, because t_maxη²=16·10⁸K_0A^{-1}(log A)². So m(u,R)≤4. The bootstrap is closed. ∎

**Proof of (4.0).** While r≥R, r^{1/2} decreases by at most t_max/R^{1/2}=K_0A²/(2A)^{1/2}=:K in the time interval [0,t_max]. If r(u_0,v)^{1/2}≥R^{1/2}+K, then r≥R is maintained, so the ray v does not reach Γ for u≤u_max, and (4.0) follows for every u_1≤u_max. ∎

### Step 2: the region ρ_0≤r≤R

Let 𝓡={u_0≤u≤u_max, v≥v_0, ρ_0≤r≤R}. Rays through points of 𝓡 cross r=R at a time in [0,t_max].

(2a) For r≤R: m≤4, so for ρ_0≤r≤R: μ/f≤8.1/r, f≥0.999, ∫\_r^Rθ²dr'≤8.1.  
(2b) G≤4 gives 1-e^{-φ̄²}≤8/R at r=R, so |φ̄(u,R)|≤2.9R^{-1/2}. For ρ_0≤r≤R,  
|φ̄(u,r)|≤|φ̄(u,R)|+∫\_r^R|θ|dr'/r'≤2.9R^{-1/2}+(8.1/r)^{1/2}≤**6r^{-1/2}**.  
(2c) In 𝓡, d|ᾱ|/ds≤(μ/f)(|ᾱ|+|φ̄|) and ∫\_r^R8.1dr'/r'²≤0.001, so  
**|ᾱ|≤1.002(η+∫\_r^R(8.1/r')·6r'^{-1/2}dr'/r')≤2η+33r^{-3/2}**.  
(2d) So in 𝓡, |θ|≤6.1r^{-1/2} for A large (as ηA^{1/2}→0).  
(2e) *Crossing times.* For ρ_0≤r≤R, γ(u,r)/γ(u,R)∈[e^{-8.1/ρ_0},1], so 0.998≤-dr/dt≤1 on rays, and 0.998≤dt_r/dt≤1 for the time elements on r=const. A ray needs time at most 1.003(r'-r'') from r' to r''. Hence for t≥t_w:=5A the whole segment {ρ_0≤r≤R} of C_u lies in 𝓡.  
(2f) For t≥t_w put N(u,r)=rφ̄(u,r). Since ∂\_rN=ᾱ,  
|N(u,r)|≤6ρ_0^{1/2}+66ρ_0^{-1/2}+2ηR≤**N_1:=601** on ρ_0≤r≤R (as ηR→0).  
(2g) *Z≤δ for r≥A/2 when t≥t_w.* On 𝓡∩{A/2≤r≤A}, |θ|≤8.7A^{-1/2}, so θ²≤76/A, and 3μ≤48/A; so |S|≤700A^{-3/2}. Also Z≤δ when the ray crosses r=A, by Claim 1. As in (1c), Z≤δ persists.

**If G(u_1)≤1/2 for some u_1 with t(u_1)∈[t_w,t_max]**, then m(u_1,r=A)≤m(u_1,R)≤G(u_1)≤1/2 and Z(u_1,r)≤δ for r≥A/2. This is (H_{1/2}), and the Proposition is proved.

### Step 3: G>1/2 on all of [t_w,t_max] is impossible

Suppose G>1/2 for all t∈[t_w,t_max].

**Choice of a window.** [t_w,t_max] contains at least K_0A/16 disjoint consecutive intervals of length 15A. The drops of G over them add up to less than 4. So there is J=[t_1,t_1+15A]⊂[t_w,t_max] with G(t_1)-G(t_1+15A)<64/(K_0A)=ε_4/A. By (4.1), with e^{-φ̄²}f²≥0.9 at r=R and 15Aη²=o(1)/A,  
∫\_Jβ̄(u,R)²dt≤5ε_4/A, so ∫\_J|β̄(u,R)|dt≤9e_4. (4.3)  
Let N_R(t)=Rφ̄(u,R) and N_0=N_R(t_1). By (4.1), (4.3) and 15Aη=o(1): |N_R-N_0|≤10e_4 on J.

**(3a) |N_0|≤12e_4, so |N_R|≤22e_4 on J.** Let r_2=A^{1/2}≥ρ_0 and J'=[t_1+5A,t_1+15A]. For t∈J, by (2c), |N(u,r_2)-N_R|≤∫\_{r_2}^R|ᾱ|dr≤2ηR+66r_2^{-1/2}=o(1).  
For t∈J' the ray through (u,r_2) has been in {r≤R} only at times ≥t_1≥t_w, where |φ̄|≤N_1/r. As in (2c), |ᾱ(u,r_2)|≤2η+5N_1/r_2²=2η+5N_1/A. On C_u, (E4) gives |∂\_rβ̄|≤(8.1/r²)(|β̄|+N_1/r) for ρ_0≤r≤R, so |β̄(u,r_2)|≤1.002|β̄(u,R)|+5N_1/A.  
Integrate the closed form (E7) over the boundary of {r≤r_2} between the cones at the two ends of J'. It vanishes on Γ, equals rθdr on cones and rf(θ+ζ)dt_r on r=const. With θ+ζ=ᾱ+β̄-2φ̄,  
∫\_{J'}2fN(u,r_2)dt_{r_2}=∫\_{J'}r_2f(ᾱ+β̄)dt_{r_2}-[∫\_0^{r_2}rθdr]\_{start}^{end}. (4.4)  
The first term on the right is at most A^{1/2}(10A(2η+10N_1/A)+10e_4)=o(A). By (E2) and (G_g), ∫\_0^{r_2}θ²dr≤2m(u,r_2)/g≤8/g, so the bracket is at most 2(8/g)^{1/2}(r_2³/3)^{1/2}=O(A^{3/4})=o(A). If |N_0|>11e_4, then N(u,r_2) has a fixed sign on J' and |N(u,r_2)|≥|N_0|-10e_4-o(1), so the left side is at least 19.9A(|N_0|-10e_4-o(1)) in absolute value. Hence |N_0|≤10e_4+o(1)≤12e_4.

**(3b) |N|≤30e_4 on ρ_0≤r≤R for t∈[t_1+6A,t_1+15A].** Let M(t)=sup{|N(u,r)|: ρ_0≤r≤R} at time t; M≤N_1. Let t∈[t_1+5A,t_1+15A] and ρ_0≤r'≤R. The ray through (u,r') has been in {r≤R} only at times ≥t_1, and in {r≤r_2} only at times ≥t-2r_2. With M̂=sup_{[t-2r_2,t]}M, and |φ̄(·,r'')|≤N_1/r'' for r''≥r_2, ≤M̂/r'' for r''≤r_2, the argument of (2c) gives  
|ᾱ(u,r')|≤1.002η+5N_1/max(r',r_2)²+5M̂/r'². (4.5)  
Integrating N(u,r)=N_R-∫\_r^Rᾱdr' we get M(t)≤22e_4+o(1)+5M̂/ρ_0≤22e_4+o(1)+¼M̂. For j≥0 let S_j be the supremum of M over [t_1+5A+2jr_2, t_1+15A]. Then S_0≤N_1 and S_{j+1}≤22e_4+o(1)+¼S_j. After j=⌈log A⌉ steps the time used is 2r_2⌈log A⌉≤A, for A large. So M(t)≤(4/3)(22e_4+o(1))+4^{-log A}N_1≤30e_4 for t∈[t_1+6A,t_1+15A].

**(3c) Contradiction on r=ρ_0.** Let t∈[t_1+7A,t_1+15A]. By (3b), (4.5) and the β̄-equation: at r=ρ_0, |φ̄|≤30e_4/ρ_0, |ᾱ|≤o(1)+150e_4/ρ_0², |β̄|≤1.002|β̄(u,R)|+150e_4/ρ_0². So there  
θ²+ζ²≤ε_4+2.1β̄(u,R)²+o(1).  
Choose an interval J''⊂[t_1+7A,t_1+15A] with ∫\_{J''}dt_{ρ_0}=T_1, possible for A large. By (4.3),  
∫\_{J''}(θ²+ζ²)dt_{ρ_0}≤T_1(ε_4+o(1))+11ε_4/A≤2T_1ε_4≤ε_3 for A large.  
*Mass.* m(u,R)≥G-½Rφ̄(u,R)²>½-N_R²/(2R)=½-o(1). By (3b) and (4.5), ∫\_{ρ_0}^Rθ²dr≤2∫(φ̄²+ᾱ²)dr≤2(900ε_4/ρ_0+o(1)+0.01ε_4)≤0.2+o(1). So m(u,ρ_0)=m(u,R)-½∫\_{ρ_0}^Rfθ²dr≥¼.  
So the segment of {r=ρ_0} over J'' has the three properties that Lemma 3 excludes for (ρ_0,κ_1)=(10⁴,¼). This contradiction proves Proposition 4. ∎

## 5. From halving to decay

δ=10⁴A^{-3/2}≤1/50 is the number from section 4 (for the given g). In sections 5–7 we put  
**p:=min(7/8,(2ω'+1)/4)**, so ½<p≤7/8 and p<ω'.  
For ω'≥5/4 this is p=7/8. It is the rate of decay that we shall prove; nothing better is needed.

**Lemma 5 (a cone with small Z).** Let Ψ be asymptotically flat of order ω'>½, assume (G_g) and 𝒯(1)=∞. Then there is u_∗∈[1,u_+) with Z(u_∗,r)≤δ for all r>0.

*Proof.* On C_1, λ=½, so α=2∂\_v(rφ), α'=4∂\_v²(rφ) and Z(1,r)≤C(1+r)^{-ω'}→0. So (H_{ℓ_0}) holds at u=1 if ℓ_0≥M_i is large enough. By Lemma 2 (2), γ_∞ is bounded on [1,u] for every u<u_+. So 𝒯(1)=∞ gives 𝒯(u)=∞, and ∫\_u^{u_+}γ(u',r=ρ)du'=∞ for all u<u_+ and ρ>0 by Lemma 2 (3). So Proposition 4 applies repeatedly: there are 1=U_0<U_1<U_2<…<u_+ such that (H_{ℓ_k}) holds at U_k, ℓ_k=2^{-k}ℓ_0. Choose v with  
r(1,v)^{1/2}≥(20M_i)^{1/2}+(2Aℓ_0)^{1/2}+4Kℓ_0^{1/2}.  
As Σ_{i<k}ℓ_i^{1/2}+ℓ_k^{1/2}<4ℓ_0^{1/2} for all k, (4.0) and induction give v>U_k and r(U_k,v)≥20M_i for all k. Put u_∗:=lim U_k≤u_+. Then r(u,v)≥20M_i for u<u_∗.  
Suppose u_∗=u_+. Then for all u<u_+, f(u,v)≥0.9, and Lemma 2 (3) gives γ_∞(u)≤e^{1/(10g)}γ(u,v)≤2e^{1/(10g)}(-ν(u,v)). Integrating, 𝒯(1)≤2e^{1/(10g)}r(1,v)<∞, a contradiction. (If M_i=0, then φ≡0 and there is nothing to prove.) So u_∗<u_+.  
For fixed r>0, r≥Aℓ_k for large k, so Z(U_k,r)≤δ; by continuity Z(u_∗,r)≤δ. ∎

**Lemma 6 (exterior decay).** Let u'≤u_+ and let f be bounded below by a positive constant on 𝒫∩{u<u'}. There is R_b≥1, depending only on ω' and on upper bounds for M_i and ‖Ψ‖\_{ω'}, with  
Z(u,r)≤r^{-p} and |θ(u,r)|≤C(1+M_i^{1/2})r^{-1/2} for all u<u', r≥R_b.

*Proof.* Let R_b≥max(1,8M_i). For r≥R_b, f≥¾ and the integral of θ² over any part of C_u∩{r≥R_b} is at most 3M_i. Fix u''<u' and V with r(u'',V)≥2R_b, and bootstrap Z≤2r^{-p} on the compact set {u≤u'', v≤V, r≥R_b}. For a point (u,r) of this set let I=[r/2,r] if r≥2R_b and I=[R_b,2R_b] if r<2R_b. Then I lies in the set, |I|≥r/2, and r/2≤r'≤2r on I. By (E4), |r'θ(r')-rθ(r)|≤2(r/2)^{-p}·r≤4r^{1-p} for r'∈I, so |θ(r')|≥½|θ(r)|-8r^{-p} and  
3M_i≥∫\_Iθ²≥(r/2)(θ(r)²/8-64r^{-2p}). As 2p>1, |θ(u,r)|≤C(1+M_i^{1/2})r^{-1/2}. With μ≤2M_i/r this gives |S|≤C'r^{-3/2}, C' depending on M_i. Along ingoing rays d(r^{-p})/ds=p r^{-p}, so where Z=r^{-p},  
d(Z-r^{-p})/ds≤-(1-2μ/f+p)r^{-p}+C'r^{-3/2}<0 for r≥R_b, if R_b is large.  
On C_1, Z≤C‖Ψ‖\_{ω'}r^{-ω'}≤r^{-p} for r≥R_b, because p<ω'. Every point with r≥R_b lies on a ray that starts on C_1 with r≥R_b. ∎

**Lemma 7 (small Z on one cone: decay and global existence).** Let a=3/4, b=a+p, δ_1=1/50. Let Ψ be asymptotically flat of order ω'>½, u_∗∈[1,u_+), and suppose that f is bounded below by a positive constant on 𝒫∩{u≤u_∗} and that Z(u_∗,r)≤δ_1 for all r>0. Then u_+=∞, (i) holds, f≥0.99 for u≥u_∗, and for some B  
Z≤min(δ_1,h) for u≥u_∗, h(u,r)=B r^a(1+r+D(u))^{-b}, D(u)=∫\_{u_∗}^u(-ν_Γ)du', ν_Γ(u)=ν(u,u).

*Proof.* On C_{u_∗}, (E4) and (E2) give |θ|≤δ_1 and μ≤δ_1², so f≥0.99. Let u_♯≤u_+ be the supremum of all u' such that f≥½ on 𝒫∩{u_∗≤u<u'}. By Lemma 2 (5), u_♯>u_∗, and Lemma 2 (1)–(3) and Lemma 6 hold on {u<u_♯}. By Z=O(r) near Γ, Lemma 6, and a-b=-p, we can choose B with Z(u_∗,r)≤h(u_∗,r) for all r.  
*Barrier on {u_∗≤u<u_♯}.* All rays in this region start on C_{u_∗}. As Z=O(r) near Γ, only r bounded away from 0 matters in the continuity arguments (on compact sets {u≤u', v≤V}, as before).  
Z≤δ_1: Suppose Z≤2δ_1. By (E4), |θ|≤(1/r)∫\_0^rZ≤2δ_1; by (E2), μ≤4δ_1². So 1-2μ/f≥0.99 and |S|≤1.01·2δ_1·12δ_1²≤0.01δ_1, and dZ/ds<0 where Z=δ_1.  
Z≤h: (α) r+D(u) is nonincreasing along ingoing rays, because -ν(u,v)≥-ν_Γ(u) by (E1). As d(log r)/ds=-1, dh/ds≥-ah.  
(β) (1/r)∫\_0^rh dr'≤C_qh with C_q=2^b/(1-p)<25. Indeed, for r≤1+D the left side is ≤Br^a(1+D)^{-b}/(1+a) and h≥2^{-b}Br^a(1+D)^{-b}; for r≥1+D it is ≤Br^{-p}/(1-p) and h≥2^{-b}Br^{-p}.  
Suppose Z≤2h (and Z≤δ_1). Then |θ|≤2C_qh, |θ|≤δ_1, μ≤δ_1², so |S|≤1.01·2C_qh·3δ_1²≤0.07h. Where Z=h, d(Z-h)/ds≤(-0.99+0.07+0.75)h<0.  
So Z≤min(δ_1,h) and f≥1-δ_1²≥0.99 on {u_∗≤u<u_♯}. If u_♯<u_+, then f≥0.99 on C_{u_♯} by continuity, and Lemma 2 (5) gives f≥½ slightly beyond u_♯, a contradiction. So u_♯=u_+.  
*Global existence.* Suppose u_+<∞. We claim that α' is bounded on 𝒬°={1≤u<u_+, u≤v<u_++1}. The part {u≤u_∗} is contained in a compact subset of 𝒫. For u≥u_∗ and r≥1, |α'|≤Z≤δ_1. For u≥u_∗ and r≤1 we have |θ|≤C_qh≤Cr^{3/4}, μ≤(1/r)∫\_0^rθ²dr'≤Cr^{3/2}, f≥0.99, with C independent of the point. With ds=|dr|/r, (E5) says dα'/ds=(2μ/f)α'+S/r, so along an ingoing ray  
|dα'|≤C(r^{1/2}|α'|+r^{1/4})|dr|. (5.1)  
A ray enters {u≥u_∗, r≤1} at r=1, where |α'|≤δ_1, or on C_{u_∗}, where α' is bounded for r≤1. So α' is bounded there by Gronwall. This proves the claim. By Lemma 2 (1), 𝒬°⊂𝒫. By Proposition A (2), (u_+,u_++1)∈𝒫. Since 𝒫 is open, this contradicts the definition of u_+. So u_+=∞.  
By Lemma 2 (1), (2), 𝒫={1≤u<∞, v≥u} and all cones are complete; every ingoing ray v reaches Γ at u=v. This is (i). ∎

## 6. Proof of Theorem A

**6.1 Case 𝒯(1)=∞: pointwise bounds.** Assume (G_g) and 𝒯(1)=∞. By Lemma 5 there is u_∗<u_+ with Z(u_∗,·)≤δ≤δ_1. By Lemma 7, u_+=∞, (i) holds, and for u≥u_∗ we have f≥0.99 and Z≤h=Br^{3/4}(r+L)^{-3/4-p}, where **L=L(u)=1+D(u)** and ½<p≤7/8.  
In 6.1–6.3 C denotes constants that depend on the solution, but not on the point, and L means L(u) at the point considered. All integrals below are of the form  
∫\_0^∞r^j(r+L)^{-k}dr=c_{j,k}L^{j+1-k}, j>-1, k>j+1. (6.1)  
(The exponents are checked for all p∈(½,7/8] in code/check_direct_decay.py.) For u≥u_∗:

(a) |θ|≤Cr^{3/4}(r+L)^{-3/4-p}, by (β) in the proof of Lemma 7.  
(b) m≤½∫\_0^∞θ²dr≤CL^{1-2p} on C_u, and μ≤Cr^{3/2}L^{1-2p}(r+L)^{-5/2}. For r≤L use μ≤(1/r)∫\_0^rθ²≤Cr^{3/2}L^{-3/2-2p}, for r≥L use μ=2m/r.  
(c) ∫\_0^∞θ²dr/r≤C, so γ≤Cγ_Γ on C_u by (E3), and -ν≤γ≤C(-ν_Γ). So **(-ν)du≤C dD** along every ingoing ray.  
(d) **D(u)→∞.** For v≥u_∗, r(u_∗,v)=∫\_{u_∗}^v(-ν)(u,v)du≤CD(v), and r(u_∗,v)→∞ as v→∞. In particular the centre has infinite proper length 2∫(-ν_Γ)du.  
(e) r+D is nonincreasing along ingoing rays, because -ν≥-ν_Γ. So at an earlier point (u',v) of the ray through (u,v), with r'=r(u',v), D'=D(u'), L'=L(u'): r'+L'≥r+L and r'≥D-D'.  
(f) |ζ|≤∫\_0^r|θ|dr'/r'≤Cr^{3/4}L^{-p}(r+L)^{-3/4}. Indeed (E4) gives ∂\_rζ=-(μ/(fr))ζ-θ/r on C_u, and ζ=0 on Γ.  
(g) **λ≥Λ^{-1} and -ν≥Λ^{-1} on 𝒫**, for some Λ≥1. By (E1), ∂\_u log λ=-(μ/(fr))(-ν). For u≥u_∗, μ/r≤CL^{-1-2p} by (b), so ∫(μ/(fr))(-ν)du≤C∫(1+D)^{-1-2p}dD≤C. For u≤u_∗, -ν is bounded by Lemma 2 (2), and μ/r is bounded, because μ<1 and {u≤u_∗, r≤1} is compact. So log(1/(2λ))≤C. Finally -ν≥-ν_Γ=λ_Γ.  
(h) |∂\_v log λ|≤C(r+L)^{-5/2}L^{3/2-2p}. By (E8), and since ∂\_v log λ=0 on C_1,  
|∂\_v log λ(u,v)|≤∫\_1^uλ(-ν)(θ²+2μ)/(r²f)|\_{(u',v)}du'.  
For u'≥u_∗, (a), (b) and (e) give (θ²+2μ)/r'²≤Cr'^{-1/2}L'^{1-2p}(r'+L')^{-5/2}≤C(r+L)^{-5/2}(D-D')^{-1/2}(1+D')^{1-2p}, and ∫\_0^D(D-D')^{-1/2}(1+D')^{1-2p}dD'≤C(1+D)^{3/2-2p} (split at D/2 and use 0<2p-1<1). For u'≤u_∗, (θ²+2μ)/r'²≤C(1+r')^{-3}, by compactness for r'≤R_b and by Lemma 6 for r'≥R_b; and r'≥r(u_∗,v)≥r+D. So this part is ≤C(r+L)^{-3}≤C(r+L)^{-5/2}L^{-1/2}, and -1/2≤3/2-2p.  
(i) |α'|≤C(r+L)^{-1-p}. For r≥L this is Z/r≤h/r. Let r≤L at a point x. Follow the ray through x into the past to the first point y with r_y=L_y, or to C_{u_∗} if there is no such point. In the first case |α'(y)|≤CL_y^{-1-p}, and (e) gives 2L_y=r_y+L_y≥L, while L_y≤L. In the second case r+D≤1 at x, so L≤2, and |α'(y)|≤C. Between y and x we have r'≤L' and L/2≤L'≤L, so by (E5) in the form dα'/ds=(2μ/f)α'+S/r, with ds=|dr|/r,  
|dα'|≤C(r'^{1/2}L^{-3/2-2p}|α'|+r'^{1/4}L^{-9/4-3p})|dr'|.  
As r'≤L, Gronwall gives |α'(x)|≤C(|α'(y)|+L^{-1-3p})≤CL^{-1-p}.  
(j) β':=ν^{-1}∂\_uβ satisfies |β'|≤CL^{-1-p}. The mirror image of (E5) under u↔v is  
∂\_rβ'=-(2μ/(fr))β'-(r²f)^{-1}ζ(ζ²-3μ) on C_u.  
On Γ, α=β=φ and ∂\_uα=∂\_vβ=0, so ∂\_vα=∂\_uβ and |β'|=|α'|≤CL^{-1-p}. So |β'(u,r)|≤CL^{-1-p}+C∫\_0^r(|ζ|³+μ|ζ|)r'^{-2}dr'. By (b), (f) the integrand is ≤Cr'^{1/4}L^{-9/4-3p} for r'≤L and ≤C(L^{-3p}r'^{-2}+L^{1-3p}r'^{-3}) for r'≥L, so the integral is ≤CL^{-1-3p}.

**6.2 LO Def. 2.4 (2),(3) with R=∞.** (2) is M(u)→0, which follows from (b), (d).  
By (h) and dv≤Λdr, **∫\_{C_u}|∂\_v log λ|dv≤CL^{-2p}→0**.  
α(u,v)→0 as v→∞ for each u: this is true on C_1, and ∂\_uα=(-ν/r)(μ/f)θ=O(r^{-5/2}) for u'∈[1,u] by Lemma 6 and Lemma 2 (2). So |α|≤∫\_0^∞|α'|dr≤CL^{-p} on C_u, by (i) or directly from Z≤h. As ∂\_v(rφ)=λα and λ≤½,  
**∫\_{C_u}|∂\_v²(rφ)|dv**≤½∫\_0^∞|α'|dr+½sup_{C_u}|α|∫\_{C_u}|∂\_v log λ|dv→0.  
So the solution is globally BV scattering. (For ω'>1, LO Theorems 3.1 and 3.2 then apply and give their pointwise decay rates. We do not need them.)

**6.3 LO Def. 3.12 (1), (2), (3) all fail.** (1) says sup 1/λ_Γ=∞, which contradicts (g). For (2) and (3) we show that  
𝔍:=∬(|∂\_vλ∂\_uφ|+|∂\_uλ∂\_vφ|+|∂\_uφ∂\_vβ|+|∂\_vφ∂\_uβ|)du dv<∞; here β=ν^{-1}∂\_u(rφ) is the quantity in LO Def. 3.12 (3).  
By (E1), (E4) the four integrands are λ(-ν) times  
|∂\_v log λ||ζ|/r, (μ/(fr))λ|θ|/r, (μ/(fr))|ζ|²/r, |θ||β'|/r.  
On {u≥u_∗} write λdv=dr and (-ν)du≤C dD. By (a), (b), (f), (h), (j) and (6.1), the integrals of the four expressions over C_u with respect to dr are at most  
CL^{3/2-3p}∫r^{-1/4}(r+L)^{-13/4}dr≤CL^{-1-3p}, CL^{1-2p}∫r^{1/4}(r+L)^{-13/4-p}dr≤CL^{-1-3p},  
CL^{1-4p}∫r(r+L)^{-4}dr≤CL^{-1-4p}, CL^{-1-p}∫r^{-1/4}(r+L)^{-3/4-p}dr≤CL^{-1-2p}.  
All are integrable in D∈[0,∞).  
On {u≤u_∗, v≤u_∗+1}, a compact set, the integrands are bounded, since θ,ζ,μ=O(r) near Γ. On {u≤u_∗, v≥u_∗+1}: r≥c>0, -ν≤C, |θ|≤Cr^{-1/2} (Lemma 6), so |ζ|≤C by the formula in (f), |∂\_v log λ|≤Cr^{-3} as in (h), and |β'|≤C as in (j). So the four expressions are O(r^{-3/2}), and their integrals are finite. So 𝔍<∞, and neither (2) nor (3) holds.

**Lemma 8 (geodesics).** In the situation of 6.1 every future directed causal geodesic is future complete.

*Proof.* Let E=λv̇-νu̇ along an affinely parametrised future directed causal geodesic. As u̇,v̇≥0 are not both zero, E>0. Then  
Ė=-r v̇²(∂\_vφ)²+r u̇²(∂\_uφ)² (6.2)  
(code/check_section6.py; the angular momentum terms cancel). Since -νu̇≤E and ∂\_uφ=νζ/r, (log E)˙≤(ζ²/r)(-ν)u̇. For u≥u_∗, ζ²/r≤CL^{-1-2p} by (f), and (-ν)u̇≤C dD/dσ (σ the affine parameter), so this is integrable. For u≤u_∗ it is ≤Cu̇, since ζ=O(r) near Γ and |ζ|≤C. So E is bounded, and by (g) so are u̇≤ΛE and v̇≤ΛE. On a finite parameter interval the geodesic therefore stays in a set {u≤U, v≤V}, which is a compact subset of the spacetime. So it can be continued. (As u is nondecreasing, its end point has u>1, unless it stays on C_1. Then it is a generator of C_1, and C_1 has infinite affine length, because Ω²dv=4γdr and γ is nondecreasing in v.) (If the angular momentum is not zero, r stays away from 0 on finite intervals, because it is conserved and Ω²u̇v̇ is bounded. If it is zero, the geodesic may cross Γ. The metric is C¹ there in the coordinates ½(u+v) and ½(v-u)ω, ω∈S², because ∂\_uλ=0 and ∂\_vλ+∂\_uν=0 on Γ. In the crossing u̇ and v̇ are exchanged, and λ=-ν, so E is continuous. For C¹ solutions the Christoffel symbols are only continuous, and a geodesic need not be determined by its initial data; the estimate holds for every solution of the geodesic equation.) ∎

This proves that 𝒯(1)=∞ implies (S).

**6.4 Case 𝒯(1)<∞.** By Lemma 2, u_+<∞, every cone C_u, u<u_+, is complete with r→∞ along it, and the centre has proper length ≤2𝒯(1). Every point of 𝒫 lies on such a cone, hence in the causal past of 𝓘⁺. As -ν≤γ_∞, r(u,v)≥r(u_0,v)-𝒯(u_0) for u_0≤u<u_+, and r(u_0,v)→∞ as v→∞. This gives the statement on the light cone u=u_+.

*Lower bound for Z.* We show that **sup_{0<r≤2𝒯(u)}Z(u,r)>δ_1=1/50 for every u<u_+**. Suppose instead that Z(u_0,r)≤δ_1 for all r≤ρ:=2𝒯(u_0), for some u_0<u_+. Let v_ρ be the ray through (u_0,ρ). Since -ν≤γ_∞, r(u,v_ρ)≥ρ-𝒯(u_0)=𝒯(u_0)>0 for u_0≤u<u_+, so v_ρ≥u_+. In the region {u_0≤u<u_+, v≤v_ρ} all rays start on C_{u_0} with r≤ρ, and each step of the barrier argument of Lemma 7 at a point (u,r) uses only smaller radii on the same cone. So it applies there with the simpler barrier h=Br^{3/4} (now dh/ds=-ah, and (1/r)∫\_0^rh=h/(1+a)), and gives Z≤min(δ_1,Br^{3/4}). As in the last step of Lemma 7, (5.1) holds for r≤1, and |α'|≤Z/r≤δ_1 for r≥1, so α' is bounded in this region. On {u≤u_0, v≤v_ρ} it is bounded by compactness. By Proposition A (2), (u_+,v_ρ)∈𝒫. This contradicts the definition of u_+, because 𝒫 is open.  
As Z=r|∂\_rα|, α=∂\_r(rφ) and 𝒯(u)→0, the statement about ∂\_r²(rφ) in (N) follows.

*Curvature blow-up.* 2m/r³=μ/r² is the sectional curvature of the tangent planes of the symmetry spheres. By (1.1), the Kretschmann scalar is 4(2m/r³)² plus nonnegative terms (code/check_curvature.py):  
R_{abcd}R^{abcd}=4(2m/r³)²+64(r²Ω⁴)^{-1}[(∂\_u∂\_vr)²+r²(∂\_uφ)²(∂\_vφ)²]+4K_Q², K_Q the Gauss curvature of -Ω²du dv. (6.3)  
(K_Q contains ∂\_u∂\_v log Ω. For C¹ data, too, this derivative exists and is continuous for r>0, by Ω²=4λγ and (E1), (E3), (E6), (E8).)  
Let u'<u_+<v_1 and suppose that μ/r² is bounded on {u'≤u<u_+, v≤v_1}. Then it is bounded on 𝒲={1≤u<u_+, v≤v_1}, because μ=O(r²) near Γ on compact subsets of 𝒫. C denotes constants that do not depend on the point of 𝒲. By (E2) and (G_g), ∫\_0^rθ²dr'≤Crμ≤Cr³ on every C_u. So ∫\_0^rθ²dr'/r'≤Cr² (integrate by parts), and with the notation of Appendix A, γ/γ_Γ≤C and 0≤q≤C. Let X(t) be the maximum of |α'| on 𝒲∩C_u, where t is the proper time of the centre, and w=θ/r. Since ∂\_r(r²w)=rα', we have |w|≤X/2, and |r'²w(r')-r²w(r)|≤r(r-r')X for r'<r. So r'|w(r')|≥½r|w(r)| for r-r'≤r|w(r)|/(2X), a length ≤r/4. Hence  
Cr³≥∫\_0^rθ²dr'≥(r|w(r)|/(2X))·¼r²w(r)², that is |w|³≤CX.  
So (A.4) gives |dα'/dt|≤C(1+X(t)) along the rays. All rays start on C_1, and t is bounded on 𝒲. By Gronwall X is bounded, so α' is bounded on 𝒲, and Proposition A (2) gives (u_+,v_1)∈𝒫, a contradiction as before. As r(u,v)≤½(v-u), these sets shrink to the point (u_+,u_+) as u'↑u_+, v_1↓u_+.

(S) and (N) exclude each other, because u_+=∞ in (S). This proves Theorem A (b).

**6.5 Theorem A (a).** Future causal geodesic completeness implies (i) by section 1. Under (i), Lemma 1 gives (G_{g_∗}), and u_+=∞ excludes (N). So (S) holds. ∎

In particular, for asymptotically flat C¹ data the conditions "(i)", "future complete" and "(S)" are equivalent.

## 7. Limits, stability, and critical solutions (characteristic data)

**Convergence.** Ψ_j→Ψ *boundedly* if ∂\_v(rφ_j)(1,·)→∂\_v(rφ)(1,·) in C¹([1,V]) for every V, and sup_j‖Ψ_j‖\_{ω'}<∞ for one ω'>½. Then ‖Ψ‖\_{ω'}<∞, and M̄:=sup_jM_i(Ψ_j)<∞ by the bound in section 0. For a family as in Theorem B, τ_j→τ implies Ψ_{τ_j}→Ψ_τ boundedly.

**Proposition 9.** Let Ψ_j→Ψ boundedly.  
(a) If every Ψ_j satisfies (i), then Ψ satisfies (G_{g_∗}).  
(b) If Ψ is of type (S), then Ψ_j is of type (S) for all large j.

*Proof.* (a) Let P∈𝒫(Ψ). By Proposition A (3), P∈𝒫(Ψ_j) for j large, and f_j(P)→f(P). By Lemma 1, f_j(P)≥g_∗.  
(b) By Lemma 6 there is one R_b≥max(1,8M̄) that works for Ψ and for all Ψ_j. By 6.1, Z≤h≤BL^{-p} and L(u)→∞ for Ψ. So we can fix u_1 with sup_rZ(u_1,r)≤δ_1/2. Fix ρ_1≥2R_b with ρ_1^{-p}≤δ_1, and V>u_1 with r(u_1,V)≥2ρ_1 for Ψ.  
The set 𝒬(u_1,V) is a compact subset of 𝒫(Ψ), and f≥c>0 on it. By Proposition A (3), for j large it lies in 𝒫(Ψ_j), f_j≥c/2 on it, r_j(u_1,V)≥ρ_1, and Z_j(u_1,r)≤δ_1 for 0<r≤r_j(u_1,V).  
On 𝒫(Ψ_j)∩{u≤u_1, v≥V} we have r_j≥r_j(u_1,V)≥ρ_1≥8M̄ and m_j≤M̄, so f_j≥¾. So f_j is bounded below by a positive constant on 𝒫(Ψ_j)∩{u≤u_1}. By Lemma 2 (1), (2), {1≤u≤u_1, v≥u}⊂𝒫(Ψ_j), and r_j→∞ along the cones.  
By Lemma 6 and continuity in u, Z_j(u_1,r)≤r^{-p}≤δ_1 for r≥ρ_1. So Z_j(u_1,r)≤δ_1 for all r>0, and Lemma 7 with u_∗=u_1 shows that Ψ_j satisfies (i). By Theorem A (a) it is of type (S). ∎

**Proof of Theorem B for characteristic data.** Put Ψ_∗=Ψ_{τ_∗}. There are τ_j→τ_∗ such that Ψ_{τ_j} is future complete, hence satisfies (i). By Proposition 9 (a), Ψ_∗ satisfies (G_{g_∗}), so by Theorem A (b) it is of type (S) or (N). Suppose it is of type (S). By Proposition 9 (b), Ψ_τ is of type (S), hence future complete, for all τ∈[0,1] near τ_∗. As Ψ_1 is not future complete, τ_∗<1, and there are τ>τ_∗ with Ψ_τ future complete. This contradicts the definition of τ_∗. So Ψ_∗ is of type (N). ∎

**Remark (the boundary of the set of complete solutions).** The argument shows more. Let ℭ be the set of asymptotically flat data (of some order ω'>½) with future complete development. (KU write ℭ for the set of all data with this property.) By Theorem A, ℭ consists of the data of type (S). By Proposition 9 (b), ℭ is open with respect to bounded convergence. If Ψ∉ℭ is the bounded limit of elements of ℭ, then Ψ is of type (N), by Proposition 9 (a) and Theorem A (b). So every boundary point of ℭ develops into a naked singularity, not only the critical data of a family. By Lemma 10 and Lemma 8 for Cauchy data, the same holds for Cauchy data as in section 8.

No information about black holes was used. If the development of Ψ_1 contains a black hole region or a trapped sphere, it is not future complete, because under (i) all cones reach infinity, and 𝒫 is the whole maximal development, with λ>0.

**Proof of Corollary C for characteristic data.** Let Ψ_a be the data ∂\_v(rφ)(1,v)=aΦ(v). For a=0 the development is Minkowski space, of type (S). For large a it is not future complete: on C_1, d(rf)/dr=1-fθ² and θ=aθ_1 with θ_1=r∂\_rφ for a=1, so  
r f(r)=∫\_0^r exp(-a²∫\_{r'}^rθ_1(ϱ)²dϱ/ϱ)dr'.  
As Φ≢0, θ_1≢0. Take r with θ_1(r)≠0. Then the right side tends to 0 as a→∞, so f<g_∗ at a point of C_1 for a≥a_1, and by Lemma 1 the development does not satisfy (i). Theorem B applies to τ↦Ψ_{τa_1}: the data for a_∗=τ_∗a_1 are of type (N), and a_∗>0, because Ψ_0 is of type (S). ∎  
Since Φ is smooth, the solution is smooth on 𝒫, by Proposition A (4).

## 8. Cauchy data on R³

**Data.** Let Ψ be smooth, spherically symmetric data on Σ≅R³ with a regular centre that satisfy the constraints, and let s∈[0,∞) be the proper distance from the centre (so Σ is complete). (In this section s is not -log r, and p, q are points, not exponents.) Let D⁺(Σ) be the quotient by SO(3) of the future part of the maximal globally hyperbolic development. That this development exists and is unique is the only fact about Cauchy data that we quote: Kommemi, Proposition 2.1 (after Choquet-Bruhat and Geroch). The other facts in this paragraph follow from it: SO(3) acts on the development, and the quotient has one centre Γ and global null coordinates with the properties below. (The proof is in lean/LOCAL_FACTS.md; except for the special choice of the coordinates these facts are also in Kommemi's Proposition 2.1 and section 2.1.) *Maximal* means: every globally hyperbolic development of the same data is isometric to a part of this one, by an isometry that fixes Σ. We choose the null coordinates so that u=-s, v=s on Σ={u+v=0} and u=v on Γ. So D⁺(Σ) is a relatively open subset of {u+v≥0, v≥u}. Because Σ is a Cauchy surface, D⁺(Σ) contains with a point p also J⁻(p), the set of all (u',v') with u'≤u(p), v'≤v(p), u'+v'≥0, v'≥u'. The functions r, φ, Ω² are smooth in (u,v), also up to Γ. (The rotations about one axis fix a smooth surface in the spacetime. It consists of two copies of the quotient, joined along the centre. The slice in it is a line, on which s extends to a smooth coordinate, negative on the second copy, and u=-s, v=s on this line define smooth null coordinates on the surface. The reflection in the centre exchanges them, so u=v on Γ. The functions ±r, φ, Ω² are smooth on the surface.) We write O=(0,0) for the centre of Σ. Moreover Ω=1 on Σ, the unit normal is ∂\_u+∂\_v, and on Σ  
λ-ν=dr/ds, λ+ν=normal derivative of r, λν=-f/4, ∂\_vφ-∂\_uφ=dφ/ds, ∂\_vφ+∂\_uφ=normal derivative of φ.  
So λ, ν, ∂\_uφ, ∂\_vφ on Σ are given by the data, and λ=-ν=½ at O. Also given by the data is **k:=∂\_t log Ω**, ∂\_t=∂\_u+∂\_v, the radial component of the second fundamental form. By (1.1), with '=d/ds,  
λ'=kλ-r(∂\_vφ)²+(1+4λν)/(4r), ν'=-kν+r(∂\_uφ)²-(1+4λν)/(4r) on Σ.  
So k is determined by the other functions where λ≠0 or ν≠0, but not where λ=ν=0. We do not restrict the signs of λ and ν: Σ may contain trapped spheres (λ≤0) and antitrapped spheres (ν≥0). We only assume asymptotic flatness:

- **(C)** There are ω'∈(½,2], ω'≠1, and K_1,s_0≥1 such that, with ω_1:=min(ω',1), for s≥s_0:  
λ,-ν∈[K_1^{-1},K_1], s^{ω_1}|φ|≤K_1, s^{ω'}(|α|+|β|)≤K_1, s^{ω'+1}|∂\_sα|≤K_1.

(C) contains the usual asymptotically flat data, for every fall-off exponent ω'∈(½,1). Suppose that φ and the deviation of the metric on Σ from the flat one are O(s^{-ω'}), that the normal derivative of φ and the second fundamental form (the full tensor, not only k) are O(s^{-1-ω'}), and that each derivative along Σ gains a factor 1/s. Then dr/ds=1+O(s^{-ω'}), the normal derivative of r is O(s^{-ω'}), and the s-derivatives of these two functions are O(s^{-1-ω'}). So λ,-ν=½+O(s^{-ω'}), α,β=O(s^{-ω'}) and ∂\_sα=O(s^{-1-ω'}), with constants that depend only on those assumed. (The bounds are meant in terms of the proper distance s, for s≥s_0. If they are given for x≥x_0 in another asymptotically flat coordinate x, then s_0 depends also on s(x_0). Fall-off 1/x for φ and the metric and x⁻² for the other two gives them for every ω'<1, because s=x+O(log x). More generally, the usual asymptotic flatness of an order ω'∈(½,1) in any coordinates x∈R³ near infinity, also if they are not adapted to the rotations, gives these bounds: lean/LOCAL_FACTS.md. In terms of s itself the metric cannot have the order 1 if the mass M is positive, because r/s-1 is then about -M log s/s.) If the scalar field data have compact support and λ,-ν→½, then (C) holds with ω'=2. (Excluding ω'=1 is no loss, since one can take a smaller exponent.) *Remark.* LO Remark 3.10 asks for more, among other things for (1+r)^{ω'}(|λ-½|+|ν+½|)≤C with the same ω'>1, and for (1+r)^{ω'+1}|∂\_v log λ|≤C. These two bounds force the mass to vanish, because ∂\_uλ=-(m/(2r²))(1+o(1)) by (E1). So we do not use that remark.

**Convergence.** Ψ_j→Ψ *boundedly* if the data r, λ, ν, k, φ, ∂\_uφ, ∂\_vφ, as functions of s, converge in C¹ on compact sets, and (C) holds for all Ψ_j with the same ω',K_1,s_0; then it holds for Ψ. (For data that are given as tensors on R³ the first condition holds if on compact sets the metric and φ converge in C², and the second fundamental form and the normal derivative of φ in C¹: lean/LOCAL_FACTS.md, "Cauchy data: the two properties of a family".) For Cauchy data, Theorem B is about families (Ψ_τ)\_{τ∈[0,1]} for which τ_j→τ implies Ψ_{τ_j}→Ψ_τ boundedly. This includes every family that is continuous in a weighted norm that controls the fall-off assumed after (C) and the C¹ norms of r, λ, ν, k, φ, ∂\_uφ, ∂\_vφ on compact sets. Such a norm is bounded along the family, because [0,1] is compact, so (C) holds with constants that do not depend on τ.

**Continuous dependence.** Let 𝓔={u≤0, v≥-u}, the region between Σ and the outgoing cone C_0 from O. We need continuous dependence on the data (Cauchy stability) only there. Appendix B contains a proof from the equations.

**Proposition B.** *Let the data r, λ, ν, k, φ, ∂\_uφ, ∂\_vφ of Ψ_j converge to those of Ψ in C¹ on compact subsets of Σ. Let 𝒦⊂D⁺(Σ)∩𝓔 be compact, where D⁺(Σ) belongs to Ψ. Then 𝒦 lies in the development of Ψ_j for j large, and r, φ, Ω, m and the first derivatives of r and φ converge uniformly on 𝒦 to those of Ψ. If 𝓔∩{v≤V}⊂D⁺(Σ) and λ>0 there, then for j large λ_j>0 there, and ∂\_rα converges uniformly on C_0∩{0<v≤V} too.*

**Consequences of (1.1), without sign assumptions.** rλ is strictly decreasing in u, and rν is strictly decreasing in v. ν/Ω² is nonincreasing in u, and λ/Ω² is nonincreasing in v. m is nonincreasing in u where λ≥0, and nondecreasing in v where ν≤0.

(F1) *On D⁺(Σ)∖Γ we have ν<0 wherever u≥0, or u≤-s_0, or v≥s_0.* If u≥0, the cone C_u starts on Γ, where rν=0. If u≤-s_0, it starts on Σ with ν<0, by (C). In both cases use that rν is strictly decreasing in v. If v≥s_0, the ingoing ray v starts on Σ with ν<0, by (C). Use that ν/Ω² is nonincreasing in u.

(F2) *Let p=(u_p,v_p), v_p>u_p, u_p+v_p≥0, J⁻(p)∖{p}⊂D⁺(Σ) and λ≥0 on J⁻(p)∖{p}. Then p∈D⁺(Σ).* The proof is in Appendix B.2. It uses λ≥0 only to get, near p, r≥c>0 and 0≤rλ≤C, and ∫Ω²du≤C along ingoing rays. (The statement is also a special case of the extension principle of Kommemi, Theorem 1.8.)

(F3) *If D⁺(Σ) is future causally geodesically complete, then λ>0 on D⁺(Σ)∖Γ, and D⁺(Σ)={u+v≥0, v≥u}. In particular every ingoing ray ends on Γ.* Suppose first that λ<0 at a point of D⁺(Σ)∖Γ. On the cone C_u through it, dσ=Ω²dv is an affine parameter, and dr/dσ=λ/Ω² is nonincreasing. So r reaches 0 at a finite σ. By completeness this happens at a point of D⁺(Σ), with the same u and a larger v. But r>0 off Γ={u=v}, a contradiction. So λ≥0. If λ=0 at a point off Γ, then λ<0 at the points with the same v and slightly larger u, because rλ is strictly decreasing in u. This is excluded, so λ>0.  
Let V_∗=sup{v>0: (v,v)∈D⁺(Σ)}. V_∗>0, because D⁺(Σ) is open and contains the centre of Σ. Suppose V_∗<∞. Then {v<V_∗}⊂D⁺(Σ) and (V_∗,V_∗)∉D⁺(Σ). Let û be the supremum of all u with (u,V_∗)∈D⁺(Σ). If û<V_∗, then (F2) applies to p=(û,V_∗), so p∈D⁺(Σ), and û is not the supremum, because D⁺(Σ) is open. So û=V_∗. On the ray v=V_∗, for 0≤u<V_∗, ν/Ω² is negative and nonincreasing in u. So r>0 decreases at least linearly in the affine parameter, and the ray has finite affine length. By completeness it has an end point in D⁺(Σ), and this can only be (V_∗,V_∗), a contradiction. So V_∗=∞.

(F4) *If Ψ_j→Ψ boundedly and all Ψ_j have complete developments, then λ>0 on D⁺(Σ)∩𝓔 for Ψ.* At O, λ=½. By Proposition B and (F3), λ≥0 on D⁺(Σ)∩𝓔. If λ=0 at a point of D⁺(Σ)∩𝓔 with u<0, then λ<0 at the points with the same v and slightly larger u, because rλ is strictly decreasing in u; this is excluded. Now let x=(0,v)∈D⁺(Σ), v>0. In the development of Ψ_j, C_0 starts on Γ, and by (F3) all ingoing rays end on Γ and λ_j>0. By (F1), ν_j<0 on {u≥0}∖Γ, so f_j>0; and m_j≥0, because m_j=0 on Γ and m_j is nonincreasing in u. So Lemma 1 gives f_j(x)≥g_∗. By Proposition B, f(x)≥g_∗ for Ψ. So λ(x)≠0, since f=-4λν/Ω².

(F5) *If λ≥0 on D⁺(Σ)∩𝓔, then 𝓔⊂D⁺(Σ).* Otherwise let p_0∈𝓔∖D⁺(Σ), and let p be a point of the compact set J⁻(p_0)∖D⁺(Σ) at which u+v is minimal. Then J⁻(p)∖{p}⊂D⁺(Σ), and p∉Γ, because 𝓔∩Γ={O}. By (F2) p∈D⁺(Σ), a contradiction. The same holds for {u≤-s_1, v≥-u}, s_1>0, in place of 𝓔.

**The data on C_0.** Suppose that C_0⊂D⁺(Σ), λ>0 on C_0 and r→∞ along C_0. (In all cases considered below this follows from Lemma 10.) Then f>0 on C_0 by (F1). Relabel u and v on {u≥0} by the same function, so that λ=½ on C_0. Then Ψ induces on C_0 smooth data in the sense of section 0 (with C_0 in the role of C_1). By Proposition A (4) the solution on the set 𝒫 of these data is smooth. It agrees with the solution on D⁺(Σ) at all common points: with (u,v) both sets contain 𝒬(u,v). If the two solutions agree on 𝒬(u,v)∩{u'≤u_1} for some u_1∈[0,u), then λ,f>0 on C_{u_1}∩𝒬(u,v). By continuity λ,f>0 also for the solution on D⁺(Σ) slightly beyond u_1, and by uniqueness (Proposition A (1)) the two agree there. So the two can be glued. As C_0⊂D⁺(Σ), every past directed inextendible causal curve from a point of 𝒫 reaches C_0 and then Σ. So the result is a globally hyperbolic development, and 𝒫⊂D⁺(Σ)∩{u≥0}, because D⁺(Σ) is maximal. **𝒫 and D⁺(Σ)∩{u≥0} are equal** if D⁺(Σ) is future complete, or if the data on C_0 satisfy (G_g) for some g>0, by the arguments (1) and (2) of section 1. If they are asymptotically flat of some order ω'>½, we say that Ψ is of type (S) or (N) if the data on C_0 are.

**Lemma 10 (from Σ to C_0).** Let Ψ_j→Ψ boundedly, and assume  
(α) that every Ψ_j has a future complete development, or (β) that Ψ has one.  
Then for Ψ, and for Ψ_j with j large, the following holds, with v_a>s_0 and c,C>0 that do not depend on j. 𝓔⊂D⁺(Σ), and λ>0 on 𝓔. On 𝓔^a:=𝓔∩{v≥v_a}: f,λ,-ν∈[c,C], |β|≤C, |φ|≤Cr^{-ω_1} and cr_0≤r≤r_0, where r_0 is the value of r at the point of Σ on the same ingoing ray. The data induced on C_0 are asymptotically flat of order ω', and those of Ψ_j converge boundedly to those of Ψ.

*Proof.* C, c denote positive constants independent of j. "Ψ_j" includes Ψ itself, and j is large. We fix first M_0, then s_1, then c and C, then V, then j.

*Step 0 (Σ).* By (F3), (F4) and (F5), 𝓔⊂D⁺(Σ) and λ>0 on 𝓔 hold for Ψ, and in case (α) also for all Ψ_j. On Σ, dm/ds=-2λν(λθ²-νζ²) where λν≠0. For s≥s_0, dr/ds≥2/K_1, so r≥cs, and θ,ζ=O(s^{-ω_1}) by (C). As 2ω_1>1, and by convergence on {s≤s_0}, |m|≤M_0 on Σ with M_0≥1 independent of j. So m≤M_0 at every point of 𝓔 such that λ≥0 on its ingoing ray down from Σ.

*Step 1 (the far region 𝓔_1={u≤-s_1, v≥-u}).* Let r_Σ(u)=r(u,-u), and let s_1≥s_0 be so large that r_Σ(u)≥R_1:=100K_1²(M_0+1) for u≤-s_1. By (F1), ν<0 on 𝓔_1∩D⁺(Σ). We claim that λ>0 and f≥0.9 there. On Σ∩𝓔_1, λ>0 by (C). If λ(P_0)≤0 for some P_0, let P be a point of the compact set {λ≤0}∩J⁻(P_0) at which u+v is minimal. Then P∉Σ, and λ>0 on J⁻(P)∖{P}. So on this set r≥r_Σ≥20M_0 and m≤M_0, hence f≥0.9, and by continuity f(P)≥0.9. But f=-4λν/Ω²≤0 at P, a contradiction. So λ>0, and the same estimate gives f≥0.9. Hence 𝓔_1⊂D⁺(Σ) by (F5). As m is nondecreasing in v and nonincreasing in u, |m|≤M_0 on 𝓔_1.  
By (E3), and since ∫\_{C_u∩𝓔_1}θ²dr/r≤(2/(0.9R_1))·2M_0≤0.05, γ(u,v)≤1.1γ(u,-u). So -ν≤1.3K_1. By (E1), |ν(u,-u)-ν(u,v)|≤∫(|μ|/(fr))(-ν)dr≤1.3K_1∫\_{R_1}^∞2M_0dr/(0.9r²)≤3K_1M_0/R_1≤1/(2K_1). So -ν≥1/(2K_1).  
Let the ray v start on Σ at u_a=-v≤-s_1 with r_0=r_Σ(u_a). As r_Σ'=(ν-λ)|\_Σ,  
∂\_u[r(u,v)-r_Σ(u)]=λ|\_Σ(u)-[ν(u,-u)-ν(u,v)]≥1/(2K_1).  
Also r_Σ'≥-2K_1. So r(u,v)≥r_Σ(u)≥r_0/2 for u-u_a≤r_0/(4K_1), and r(u,v)≥(u-u_a)/(2K_1)≥r_0/(8K_1²) for u-u_a≥r_0/(4K_1). Hence **r_0/(8K_1²)≤r≤r_0 on 𝓔_1**. In particular r(-s_1,v)→∞ as v→∞, uniformly in j.

*Step 2 (the region 𝓔_2={-s_1≤u≤0, v≥-u}).* Put v_a=s_1+1. **Claim:** 𝓔_2⊂D⁺(Σ), λ>0 on 𝓔_2, and on 𝓔_2∩{v≥s_1}: f≥c, γ≤C, |m|≤C, r≥c, and r(u,v)≥r(-s_1,v)-C.  
(2a) *Compact part.* For Ψ, 𝓔_2∩{v≤v_a} is a compact subset of D⁺(Σ), λ>0 on it (λ=½ at the centre), and ν<0 on its part {v≥s_1}, by (F1). By Proposition B it lies in D⁺(Σ) for Ψ_j, with λ_j≥c. For s_1≤v≤v_a we have f_j≥c, γ_j≤C, |m_j|≤C, r_j≥c.  
(2b) *Lower bound for f where v≥v_a.* Let Ψ^♭ denote Ψ_j (here without Ψ itself) in case (α), and Ψ in case (β). Its development is complete, so (F3) applies. Let P=(u,v)∈𝓔_2 with v≥v_a, and put ϱ=r(P). If ϱ≥20M_0, then f(P)≥0.9. Otherwise, since r(u,v_a)-r(u,s_1)≥c by (2a), the choice d:=min(0.18,c/(20M_0)) gives (1-d)ϱ≥ϱ-c≥r(u,s_1). So C_u contains a point with r=(1-d)ϱ at some v_1∈[s_1,v). The rays v'∈[v_1,v] end on Γ. On them λ>0, and ν<0 by (F1), so f>0. Also m≥0, because m=0 on Γ and m is nonincreasing in u. So Lemma 1 gives f(P)≥g(d)>0. (Its proof uses only the points (u',v') with u'≥u, v_1≤v'≤v, so it does not matter that C_u starts on Σ.) Hence f≥c on 𝓔_2∩{v≥s_1} for Ψ^♭. In case (α) this passes to the limit. So it holds for Ψ in both cases.  
(2c) *Ψ, and Ψ_j in case (α).* For v≥s_1, ∫θ²dr=2∫f^{-1}dm≤C on the part of C_u between s_1 and v. So, as in Lemma 2 (2), γ(u,v)≤γ(u,s_1)exp(C/r(u,s_1))≤C. As -ν=fγ≤C, the claim follows.  
(2d) *Ψ_j in case (β).* By (2c) and Step 1 we can fix V>v_a with r(0,V)≥40M_0 for Ψ. By Proposition B, for j large 𝓔_2∩{v≤V} lies in D⁺(Σ) for Ψ_j, with λ_j>0, r_j(0,V)≥20M_0, and f_j≥c/2, γ_j≤2C, |m_j|≤2C where v≥s_1. For v≥V, ν_j<0 by (F1). As long as λ_j>0, r_j(u,v)≥r_j(u,V)≥r_j(0,V)≥20M_0, so f_j≥0.9. So λ_j>0 and f_j≥0.9 hold there by the argument of Step 1, 𝓔⊂D⁺(Σ) by (F5), and γ_j(u,v)≤Cγ_j(u,V)≤C. This proves the claim.

*Step 3.* By Steps 1 and 2, cr_0≤r≤r_0 on 𝓔^a (if r_0 is bounded, use r≥c). On Σ, κ=λ/f=1/(-4ν)≤K_1 for s≥s_0, and κ is nonincreasing in u. So λ=κf≤C. By (E1), |∂\_u log λ|=|μ|(-ν)/(fr) and |∂\_v log(-ν)|=|μ|λ/(fr). As |μ|≤C/r, the integrals of these quantities along ingoing rays and along cones in 𝓔^a are at most C∫r^{-2}dr≤C. So λ≥c, starting from Σ. And -ν≥c, by Step 1 or starting from v=v_a, where it holds by compactness and Proposition B.

*Step 4 (|φ|≤Cr^{-ω_1} and |β|≤C on 𝓔^a).* On 𝓔_1 let X be the supremum of r^{ω_1}|φ| over the compact set 𝓔_1∩{v≤V'}. By (E4), ∂\_rβ=-(μ/(fr))(β-φ) on C_u, so |β(u,v)|≤2|β(u,-u)|+CX∫\_{r_Σ(u)}^∞r^{-2-ω_1}dr≤C(|u|^{-ω'}+X|u|^{-1-ω_1}). On rays ∂\_u(rφ)=νβ, and ∫\_{-v}^{-s_1}|u|^{-ω'}du≤Cr_0^{1-ω_1}, because ω'≠1. So  
r|φ|≤Cr_0^{1-ω_1}+CXs_1^{-ω_1} on 𝓔_1∩{v≤V'}.  
Divide by r^{1-ω_1}≥1 and use r≥cr_0: X≤C+CXs_1^{-ω_1}. The constants C in this inequality do not depend on s_1. So we can assume that s_1 was chosen so large that X≤2C, uniformly in V'. On 𝓔_2∩{v≥v_a} let X(u)=sup{r^{ω_1}|φ|(u,v): v_a≤v≤V'}. By (E4) and Step 2, |β(u,v)|≤C(|β(u,v_a)|+X(u))≤C(1+X(u)) for v_a≤v≤V'. Here |β(u,v_a)|≤C by compactness and Proposition B, since β=φ+r∂\_uφ/ν. The rays v≥v_a enter 𝓔_2 at u=-s_1. As r(u,v) and r(-s_1,v) are comparable and ≥c, X(u)≤C+C∫\_{-s_1}^u(1+X(u'))du', so X(u)≤C. Then |β|≤C on 𝓔^a.

*Step 5 (decay on C_0).* Consider a ray with large r_0. On it r∈[cr_0,r_0], |μ|≤C/r_0, |φ|≤Cr_0^{-ω_1}, and its length in u is at most Cr_0. By (E4), ∂\_uα=-(μν/(fr))θ, so |∂\_uα|≤Cr_0^{-2}(|α|+r_0^{-ω_1}). On Σ, |α|≤Cr_0^{-ω'}. So |α|≤C(r_0^{-ω'}+r_0^{-1-ω_1})≤Cr_0^{-ω'} on the ray, since ω'≤1+ω_1. On Σ, ∂\_vα=∂\_sα+∂\_uα, so Z≤C(r_0^{-ω'}+r_0^{-1-ω_1})≤Cr_0^{-ω'} there. On the ray |θ|≤Cr_0^{-ω_1}, so |S|≤C(r_0^{-3ω_1}+r_0^{-1-ω_1})≤Cr_0^{-ω'}, and (E5) with ∫|dr|/r≤C gives Z≤Cr_0^{-ω'} on C_0.  
As r and r_0 are comparable, |α|≤Cr^{-ω'} and |∂\_rα|≤Cr^{-ω'-1} on C_0∩{r≥C}. With λ=½ on C_0, ∂\_v(rφ)=½α and ∂\_v²(rφ)=¼∂\_rα. By Proposition B, r, α and ∂\_rα converge uniformly on C_0∩{0<v≤V} for every V, and λ_j≥c. So the data on C_0, as functions of r, converge in C¹ on bounded sets, and they converge boundedly. ∎

**Lemma 8 for Cauchy data.** Let Ψ be one of the data in Lemma 10 for which its conclusions hold, and let Ψ be of type (S). Then D⁺(Σ) is future causally geodesically complete.  
*Proof.* Along a future directed causal geodesic u and v are nondecreasing. If it is inextendible, it leaves the compact set 𝓔∩{v≤v_a}, because D⁺(Σ) is globally hyperbolic, and it does not return. On 𝓔^a, λ,-ν∈[c,C], r≥c, and |ζ|≤|β|+|φ|≤C. So, with E=λv̇-νu̇ as in the proof of Lemma 8, (6.2) gives (log E)˙≤(ζ²/r)(-ν)u̇≤Cu̇ there. So E, u̇ and v̇ are bounded as long as the geodesic is in 𝓔^a, and on a finite parameter interval it stays in a compact set. So it is complete, or it enters {u≥0}, where Lemma 8 applies. ∎

**Corollary D (alternative (b) for Cauchy data).** If data with (C) have a future causally geodesically complete development, then they are of type (S). So the solution scatters and does not blow up at infinity. (LO Def. 3.12 is read on {u≥0} in the normalisation of section 0. It does not matter which outgoing cone from the centre, in the future of Σ, one takes: on every later cone |∂\_rα|≤r^{-3/2-ε} for large r with some ε>0, and α→0, by Lemma 6 and 6.2. So the data there are again asymptotically flat of an order >½, and Theorem A (a) applies to them, too.)  
*Proof.* Apply Lemma 10 to the constant sequence. By (F3), every ingoing ray ends on Γ, so (i) holds on {u≥0}. Use Theorem A (a). ∎

**Proof of Theorem B for Cauchy data.** Put Ψ_∗=Ψ_{τ_∗} and let τ_j→τ_∗ with Ψ_{τ_j} future complete. By Lemma 10 (α) the data of Ψ_{τ_j} on C_0 converge boundedly to those of Ψ_∗. They satisfy (i), by (F3). By Proposition 9 (a) and Theorem A (b), Ψ_∗ is of type (S) or (N). If it is of type (S), then Ψ_∗ is future complete by Lemma 8 for Cauchy data. For any sequence τ'\_j→τ_∗, Lemma 10 (β), Proposition 9 (b) and Lemma 8 for Cauchy data then show that Ψ_{τ'\_j} is future complete for j large. So Ψ_τ is future complete for all τ near τ_∗, and this contradicts the definition of τ_∗ as in section 7. So Ψ_∗ is of type (N). ∎

By Lemma 10 (α), all cones C_u, u≤0, of the critical solution lie in D⁺(Σ), and r→∞ along them. So its maximal development has no black hole region, the total Bondi time to the future of any cone is finite, and the centre ends after finite proper time in a first singularity, where the curvature blows up.

**Interpolating families of smooth Cauchy data.** They are well known to exist (KU, section 1; Christodoulou's results on trapped surfaces). Here is a simple example, which completes the proof of Corollary C. Let ψ∈C_c^∞((x_1,x_2)), ψ≢0, 0<x_1<x_2. For a≥0 prescribe on {s≤x_2}: ∂\_uφ=0, ∂\_vφ=aψ, k=0. Then the constraints are  
λ'=-a²rψ²+(1+4λν)/(4r), ν'=-(1+4λν)/(4r), r'=λ-ν, λ(0)=½, ν(0)=-½, r(0)=0, (8.1)  
For s≤x_1 the solution is λ=½, ν=-½, r=s. As long as λ>0: with f=-4λν and m=r(1-f)/2, (8.1) gives m'=-2νr²a²ψ²≥0. So 0<f≤1, -ν≥½, r'≥½, and λ'≤-a²x_1ψ²+1/(4x_1). So λ has a zero in (x_1,x_2] if a is large. Let a_1 be the smallest a for which λ has a zero there. At a=a_1, λ≥0 on [0,x_2] by continuity, and λ(x_2)>0: otherwise f(x_2)=0 and λ'(x_2)=1/(4r)>0, so λ<0 just before x_2. Near s=x_2 and beyond, the data are data for a sphere in the exterior of the Schwarzschild metric of mass m(x_2), and we continue Σ smoothly there so that it coincides with a slice of constant Schwarzschild time for s≥x_3>x_2: put σ:=λ+ν=χσ̃, where σ̃ is given by (8.1) with ψ=0, χ is a cutoff with χ=1 near x_2 and χ=0 for s≥x_3, and r'=(1-2m(x_2)/r+σ²)^{1/2}. Then λ=½(r'+σ)>0 and ν=½(σ-r')<0 for s≥x_2. (Here k is given by λ', because λ>0.) Put φ(s)=-a∫\_s^∞ψ, so φ=0 for s≥x_2.  
For a∈[0,a_1] these are smooth data with (C), ω'=2, uniform constants, and smooth dependence on a. For a=0 they are Minkowski data. For a=a_1 they contain a sphere with λ=0, so the development is not future complete, by (F3). By Theorem B there is a critical a_∗∈(0,a_1] with data of type (N). In fact a_∗<a_1, by (F4). ∎

## 9. Asymptotic flatness cannot be dropped

LOY Theorem 1.1: for every 0<σ<1 there is ε>0 such that smooth data 2∂\_v(rφ)(u_0,v)=Φ(v), λ(u_0,v)=½, with ∫\_u^v|Φ|≤ε(v-u)^{1-σ} and |Φ|+|Φ'|≤ε for all v≥u≥u_0 have a future causally geodesically complete development, with ⅓<λ, ⅙<-ν<⅔, μ<½ and |φ|, |∂\_v(rφ)|, |∂\_u(rφ)|, |∂\_v²(rφ)|, |∂\_v²r|, |∂\_u²(rφ)|, |∂\_u²r|≤Cε. If also |Φ''|≤H and ε is small, then (λ^{-1}∂\_v)³(rφ), (λ^{-1}∂\_v)²log λ, (ν^{-1}∂\_u)³(rφ), (ν^{-1}∂\_u)²log(-ν) are bounded in terms of H and ε (LOY Proposition 3.18). These data may have infinite mass and infinite total variation (LOY Corollary 1.4).

**Proposition 11.** Let u_0=1, χ∈C_c^∞((1,6)), 0≤χ≤1, χ=1 on [3,4], and Φ(v)=ε'Σ_{k≥3}χ(v-u_0-2^k). For ε'>0 small the development is smooth, future causally geodesically complete, satisfies (i), and blows up at infinity in the sense of LO Def. 3.12. The mass and the total variation of these data are infinite.  
These are LOY's data (their section 5, proof of Corollary 1.4). The completeness of the solution and the infinite mass and total variation, also on every later cone C_u, are due to them. What we add is that LO's integrals in Def. 3.12 (2), (3) are not both finite.

*Proof.* The bumps have disjoint supports, and an interval of length L≥1 meets at most C(1+log(1+L)) of them. So ∫\_u^v|Φ|≤C_σε'(v-u)^{1-σ}, and LOY Theorem 1.1 and Proposition 3.18 apply for ε' small. Completeness gives (i), as in section 1.  
Put F_1=∂\_v²(rφ)-(∂\_vλ)φ and F_3=∂\_uφ∂\_vβ-∂\_vφ∂\_uβ. From ∂\_u∂\_v(rφ)=(∂\_uλ)φ,  
∂\_uF_1=∂\_uλ∂\_vφ-∂\_vλ∂\_uφ,  
so |∂\_uF_1| and |F_3| are the integrands of LO Def. 3.12 (2) and (3). Suppose that both integrals are finite.  
Let v_k=u_0+2^k and T_k={v_k+1≤u≤v≤v_k+6}. The strips {v_k+1≤v≤v_k+6} are disjoint, and F_1(u_0,v)=½ε'χ'(v-v_k) on them. So, as k→∞,  
∬\_{T_k}|F_3|du dv→0 and ∫\_{v_k+1}^{v_k+6}sup_{u_0≤u≤v}|F_1(u,v)-½ε'χ'(v-v_k)|dv→0.  
Translate T_k to T={1≤u≤v≤6}. By the bounds above, (E1), (E4), (E8) and the averaging formulas θ/r=r^{-2}∫\_0^rr'α'dr', μ/r²=r^{-3}∫\_0^rfθ²dr' (and their mirror images along ingoing rays, for ζ/r), the functions λ, ν, α, β and their first derivatives are bounded and equi-Lipschitz on T, uniformly in k. So a subsequence converges in C¹(T). By the averaging formulas θ/r and ζ/r, hence ∂\_vφ=λθ/r and ∂\_uφ=νζ/r, converge uniformly too. The limit satisfies F_3=0 and F_1(u,v)=½ε'χ'(v) on T.  
On Γ let ψ(u)=φ(u,u) for the limit. From |∂\_vβ|+|∂\_uα|≤Cr² we get ∂\_vβ=∂\_uα=0 on Γ. As α=β=φ on Γ, ∂\_vα=∂\_uβ=ψ' there. From ∂\_vφ=λθ/r and θ/r→½∂\_rα we get ∂\_vφ=½ψ'. So F_3=-½ψ'² on Γ, hence ψ'=0. And F_1=(∂\_vλ)(α-φ)+λ∂\_vα=λψ'=0 on Γ. So χ'(v)=0 for 1≤v≤6, which is false. ∎  
(The identities on Γ were also checked by Taylor expansion, code/check_centre_identities.py. On C_{u_0}, θ=Φ-φ with φ→0, so each bump adds at least a fixed amount to the mass, and M_i=∞. Definition 3.12 applies to every BV solution with (i); it does not ask for finite total variation of the data on the whole cone. LO's dichotomy, Theorem 3.14, does.)

So the literal question whether complete solutions that blow up at infinity exist has the answer: **no for asymptotically flat C¹ data (Theorem A), yes for data of infinite mass and infinite total variation (Proposition 11).** Only the first case is relevant for Kehle–Unger's problem.  
Between these cases lie the C¹ data of finite total variation with φ→0 but without a decay rate, possibly with infinite mass. These are the C¹ data in the class of LO's dichotomy (LO Theorem 3.14). They are treated in the supplement (supplement_finite_variation.md), which continues this text: there too, no complete solution blows up at infinity (Theorem E there). For the solutions in this class that are not C¹ but only of bounded variation, supplement_bv.md shows the same (Theorem G there). But finite mass and φ=O(1/r) alone do not suffice (Proposition 17 in supplement_finite_variation.md). Nothing in the present text depends on the supplements.

## 10. What is proved, what is quoted, what is not covered

**Proved above:** Theorem A, Theorem B and Corollary C for characteristic data, from the equations of section 1 alone. All ingredients are proved here, including the local theory (Appendix A) and the gap bound (Lemma 1). The definitions and LO Remarks 2.5, 2.6 are quoted, but their content is proved where it is used. Theorem B, Corollary C and Corollary D for smooth Cauchy data are proved from this, from Appendix B, and from one quoted fact, the existence and uniqueness of the maximal development. (That it has the global null coordinates of section 8 is proved from this in lean/LOCAL_FACTS.md.)

**Quoted; the sources were opened.**
- For Cauchy data (section 8): the existence and uniqueness of the maximal development, Kommemi, arXiv:1107.0949, Proposition 2.1. (The proposition also says that the rotations act on it and that the quotient has one centre and can be embedded conformally in the plane. These facts need not be quoted: lean/LOCAL_FACTS.md.) It is stated there for the Einstein–Maxwell–Klein–Gordon system, which contains our case (no charge, no Maxwell field, no mass, φ real; Kommemi's φ is φ/(4π)^{1/2} here), as "an easy generalization of a theorem of Choquet-Bruhat and Geroch". Kommemi's Theorem 1.8 (extension principle) is mentioned, but not used.
- For Proposition 11 (section 9): LOY Theorem 1.1, Proposition 3.18, Corollary 1.4 and its proof.
- KU for the problem and for the definition of interpolating families and of the critical parameter. Kommemi, Theorem 1.1, for the form of Christodoulou's definition of complete null infinity.
- For comparison only: ACH Prop. 3.3 and Cor. 4.2, C87 Theorem 2, LO Defs 2.2, 2.4, 2.9, 3.12, Remarks 2.5, 2.6, 3.10 and Theorems 3.1, 3.2, 3.14; Christodoulou, Ann. of Math. 149 (1999), introduction, Theorem 2.1, Lemma 2 and section 4.

**Used as standard, without a precise reference:** the existence and uniqueness of the maximal development for smooth characteristic data, only in section 1, where 𝒫 is compared with it, and in the remark on black holes in section 7. No proof depends on this comparison. (Section 8 uses the arguments (1) and (2) of section 1, but for the development of the Cauchy data, whose existence is quoted above.)

**Checked by machine.** The folder lean/ next to this file contains proofs in Lean 4 (with the library Mathlib) that use only Lean's three standard axioms. The exact statements with all definitions are in lean/STATEMENTS.md. For the problem as posed two of them are enough; lean/PROBLEM.md contains these two with the definitions that they need, and explains them. They speak of future causal geodesic completeness, like the problem. So does a third one, the first of them for functions that satisfy Einstein's equations. In the other theorems "complete" means that the radial null geodesics are complete; this follows from causal geodesic completeness. lean/README.md says which file belongs to which step. Covered are
- for characteristic data: Theorem A (a), with the gap bound, LO Def. 2.4 (2), (3) for R=∞, the exclusion of LO Def. 3.12 (1)–(3), and the completeness of 𝓘⁺, but without the completeness of all causal geodesics; Proposition A (1), (2) and the part of (3) that is used (for r, m, ∂\_rα); Theorem B, also with trapped spheres allowed in all developments; and the first part of Corollary C, also for all C¹ profiles Φ≢0 with fall-off of an order ω'>½ (these in the class without trapped spheres);
- for Cauchy data: that the usual fall-off implies condition (C), with constants that depend only on the given ones (section 8, after (C)); and for data with condition (C), for developments that are given in global null coordinates, Corollary D (scattering in BV, no blow-up at infinity, completeness of 𝓘⁺) and a part of (F3) (no trapped spheres), if the radial null geodesics are complete; then also the completeness of all causal geodesics (Lemma 8 for Cauchy data), and its converse; and Theorem B, under two hypotheses on the maximal developments, extension principles and continuous dependence on compact sets, which follow from (F2) and Propositions A and B (lean/LOCAL_FACTS.md);
- in both cases the remark on black holes in section 7: a development of asymptotically flat data that contains a black hole region is not complete (for characteristic data: if the maximal development contains one, the data have no complete development). So Theorem B is also proved with the assumption that KU make for the last member of the family, for Cauchy data under the two hypotheses just named, and then τ_∗<1;
- in both cases these properties in type (N): u_+<∞, completeness of the cones and r→∞ along them, the finite Bondi time, no black hole region, the incompleteness of 𝓘⁺ (for characteristic data also with the affine lengths of section 0), the last cone that reaches infinity, the bound 2𝒯(1) for the proper length of the centre, and that 2m/r³ is unbounded near its end; in addition the gap g_∗ (for Cauchy data on {u≥0}), and that the solution cannot be extended to this point (as a solution of the same kind). The last two sentences of (N), with the bounds for r|∂\_rα| and ∂\_r²(rφ), are not covered;
- for C² functions r, φ, Ω² on an open set, with r>0 and Ω²>0, in the coordinates (u,v,θ,χ) and off their axis sin θ=0: the three equations in the first line of (1.1) and the wave equation □φ=0 are together equivalent to Einstein's equations R\_{μν}-½Rg\_{μν}=2T\_{μν}, □φ=0 for the metric -Ω²du dv+r²dS², and for their solutions the formula (6.3) holds; and the curves by which Lean describes the causal geodesics in the development of Cauchy data are, off the centre, the future directed causal geodesics of this metric, up to rotations.

Not covered are above all Theorem A (b), Lemma 8 (geodesic completeness) for characteristic data, the lower bound for -ν in Lemma 10 (only the proof of Lemma 8 for Cauchy data in section 8 uses it, the Lean proof does not), that the causal geodesics that meet the centre are described correctly (lean/LOCAL_FACTS.md, last section), Proposition A (4), Appendix B and lean/LOCAL_FACTS.md, Corollary C for Cauchy data, section 9, the quoted facts, the null coordinates in section 8 and the step from the usual asymptotic flatness to the bounds in terms of s (both in lean/LOCAL_FACTS.md), and that the usual maximal development of smooth characteristic data is a solution in the sense of the Lean definition DevOm, in which trapped spheres are allowed (used as standard, see above; that the equations of this definition follow from those of section 1 is checked by computer algebra). The list in lean/README.md is meant to be complete.

**Credit.**
- Lemma 1 is the neutral case of ACH Prop. 3.3.
- That the final Bondi mass vanishes for complete solutions was known: C87 Theorem 2 shows that M_f>0 forces the lines r=r_1<2M_f, including the centre, to have finite proper length, and that ingoing rays then approach such radii asymptotically. LO Remark 2.6 draws the conclusion for complete solutions.
- LO proved that solutions with (i) and finite total variation either scatter in BV or blow up at infinity (LO Thm 3.14), and decay rates in the first case (LO Thms 3.1, 3.2). Neither is used here. If scattering is known, those rates are stronger than the bounds of 6.1.
- ACH Cor. 4.2 is closely related to Proposition 4. It says: for a sequence of neutral solutions with uniformly bounded mass and 1-2m/r≥g>0 on time windows of length tending to infinity, the mass inside any fixed radius becomes arbitrarily small at some time in the middle part of the window. Its proof is by compactness and rigidity. Proposition 4 was found and is proved without it, and it also controls what the iteration needs: the exterior quantity Z at the halved scale and the displacement of ingoing rays. One could probably replace Step 3 of its proof by ACH Cor. 4.2; this was not checked. ACH apply their result to a possible first singular point at finite time.
- The strategy of section 7 is KU's. Their Remark 1.4 says that a critical solution is no black hole, by work of Christodoulou, and does not scatter in BV, by work of LO. The additions here are that complete solutions scatter, and that the gap bound passes to limits, which gives the structure (N) without any theorem on black holes.
- Appendix A follows C86a, sections 7 and 8. Part (4) of Proposition A (smooth data) is stated there without proof.
- The data of Proposition 11, the completeness of their development, and the infinite mass and total variation are due to LOY.
- A one-cone dispersion criterion of the same kind as Lemma 7 (sup r|∂\_r²(rψ)|<1/√8 on one complete cone, with ψ=φ/√2) is Theorem S5.1.1 of Tunguz (https://doi.org/10.83249/cmmy-xs58).

**Relation to known naked singularities.**
- Christodoulou's examples of naked singularities for this system arise from data that are not smooth (as stated in KU and in Christodoulou, Ann. of Math. 149 (1999), p. 184). There Christodoulou describes them as singularities "which are not preceeded by a trapped region but have future light cones expanding to infinity". Type (N) has both properties.
- Reiterer and Trubowitz proved, with computer assistance, the existence of an analytic, discretely self-similar solution from the regular centre to a short distance beyond the past light cone of its singular point, the spacetime that Choptuik's numerics suggest (as described in Neko2333OWO, §1.1, and Tunguz, §1.1). Naked singularities from smooth data were obtained before, with computer assistance and close to this solution. Neko2333OWO (Zenodo, https://doi.org/10.5281/zenodo.24226610, Theorem B) cuts it off on one outgoing cone from a regular centre; the development of this smooth characteristic datum has no trapped spheres, an incomplete 𝓘⁺ and unbounded curvature at the vertex. Tunguz (alphaXiv, https://doi.org/10.83249/cmmy-xs58, Theorem 1.1 and Proposition 6.4) constructs one smooth, asymptotically flat family of Cauchy data on R³ whose critical member has unbounded central curvature after finite central proper time, while all earlier outgoing cones reach infinity in finite total Bondi time. Our earlier submission #8444 (PC-981, Theorem 6(c) and Corollary 8) states this, also with computer assistance, for every datum on the threshold hypersurface in a neighbourhood of Choptuik's solution. New here is that the critical data of every family as in Theorem B, and every boundary point of the set of data with complete developments (Remark in section 7), are of type (N), in particular the data a_∗Φ of Corollary C for every profile Φ, however far from Choptuik's solution; the proof uses no computer assistance and no information about Choptuik's solution.
- Cicortas–Kehle, arXiv:2412.09540 (abstract), construct discretely self-similar regions outside the past light cone of a singularity that are smooth on this cone. They write that it "remains an open problem" to attach a regular interior smoothly, which would give naked singularities from smooth initial data. Corollary C gives naked singularities from smooth data, but no information on self-similarity.
- Cicortas–Rodnianski, arXiv:2612.15843, give the first rigorous proof that locally naked singularities arise in critical collapse, in 2+1 dimensions with negative cosmological constant. They construct one-parameter families of regular data whose critical solutions are such singularities. About 3+1 dimensions they say that critical collapse is understood only numerically.
- Angelopoulos–Kehle–Unger, arXiv:2603.10378 (the survey named in the problem), write that in 3+1 dimensions "the critical collapse picture remains completely open". Theorem B is about 3+1 dimensions and about every family that satisfies its hypotheses, but it gives no information about the form of the critical solution.

**Relation to the instability of naked singularities.** Christodoulou, Ann. of Math. 149 (1999) 183, arXiv:math/9901147, considers the set ℰ of data of bounded variation that lead to a singular boundary, with a function γ (the logarithm of the blueshift along ingoing rays) that is unbounded along the past light cone of its first point O, but for which the conclusion of Theorem 2.1 there fails. (The conclusion says that there is an apparent horizon and that it issues from O.) Theorem 4.1 there says: through every ϑ∈ℰ there is a two-dimensional plane Π_ϑ in the space of data that meets ℰ only in ϑ, and Π_ϑ, Π_{ϑ'} are disjoint for ϑ≠ϑ'. In this sense ℰ "has positive codimension". Data of type (N) are of this kind: there is no apparent horizon, because f≥g on 𝒫, and the function γ is unbounded by Lemma 2 and the extension criterion of that paper. By Theorem B every family as in that theorem meets them. This is no contradiction. The plane Π_ϑ is spanned by two functions that vanish inside the past light cone of the singular point. The first one jumps at this cone. The second one is not Lipschitz there: by condition (4.6) of that paper its quadratic mean over [0,s] is not O(g(s)), where s is the logarithmic distance from the cone and s/g(s)→0. So the planes leave the class of C¹ data, and Theorem B says nothing about them.

**Not covered.**
1. Data of bounded variation that are not C¹. (LO Def. 3.12 and Thm 3.14 include them.) For them supplement_bv.md, Theorem G, shows that solutions with (i) do not blow up at infinity; solutions with a mere gap and families of such data are not covered. C¹ data of finite total variation without a decay rate, in particular data of order ω'∈(0,½], are not covered by Theorem A, but by the supplement (supplement_finite_variation.md; for infinite mass only by Theorem E (a) there). For data of infinite mass and infinite total variation Theorem A is false (section 9).
2. Topologies that do not control the weighted norm. There (b) is still excluded, but the critical solution may be of type (S) (section 0).
3. Sharp decay rates. For ω'>1 they follow from LO in case (S). For Cauchy data Lemma 10 only gives data of order ω'≤2 on C_0, also when the scalar field has compact support. This has no influence on the exclusion of (b).
4. The constants A, K are astronomically large, and no effort was made to improve them.
5. Self-similarity, universality and mass scaling of critical solutions; behaviour at and beyond the cone u=u_+; other matter models.

## Appendix A. Local theory for C¹ data

The facts collected here are classical: for data with α=O(r⁻³) they are C86a, Theorems 1 and 2. (That C^k data give C^k solutions is stated there without proof, at the end of section 7.) The proof is included because we need all constants to depend on the data only through sup|∂\_rα| on bounded ranges of r. It follows the iteration of C86a; the proof of (4) below is separate.

**A.1 One equation.** On a C¹ solution let t=2∫\_1^uγ_Γdu' be the proper time of the centre, and use (t,r) as coordinates. Put g=γ/γ_Γ and ḡ=fg. (This is the notation of C86a. In this appendix g is not the constant of (G_g).) By (E3) and ∂\_r(rf)=1-fθ²,  
g=exp∫\_0^rθ²dr'/r', ḡ=(1/r)∫\_0^rg dr'. (A.1)  
Ingoing rays are the solutions of dr/dt=-½ḡ, and (E4) says that along them  
dα/dt=P:=(g-ḡ)θ/(2r), with θ=α-φ, φ=(1/r)∫\_0^rα dr'. (A.2)  
So the system becomes one equation for α(t,r): Christodoulou's equation (C86a, (3.13)), with the time normalised at the centre. Put w=θ/r and q=(g-ḡ)/r². Then r²w=∫\_0^rr'∂\_rα dr', r³q=∫\_0^rgθ²dr', and  
r∂\_rw=∂\_rα-2w, r∂\_rq=gw²-3q, ∂\_rḡ=rq, ∂\_r²ḡ=gw²-2q, P=½r²qw, ∂\_rP=½r(q∂\_rα+gw³-3qw) (A.3)  
(code/check_direct_decay.py). Differentiating (A.2) in r gives, along ingoing rays,  
d(∂\_rα)/dt=½r(2q∂\_rα+gw³-3qw), (A.4)  
which is (E5) in these variables. If ∂\_rα is continuous, all these functions are continuous up to r=0. On {r≤R} they are bounded in terms of R and sup_{r≤R}|∂\_rα|.

*Converse.* Let χ be an ingoing ray, χ(0)=R, and let α, ∂\_rα be continuous and satisfy (A.2) on {0≤t≤t_1, 0≤r≤χ(t)}. Give the ray that starts at radius r_0 the label v=1+2r_0, and put u(t)=v for the ray that reaches the centre at time t. Then r, φ and m=½r(1-ḡ/g) form a C¹ solution with λ=½ on {t=0} and u=v on Γ. Indeed, the following functions are continuous up to r=0: ∂\_rḡ and ∂\_r²ḡ, by (A.3); ∂\_tα=P+½ḡ∂\_rα; ∂\_tθ=∂\_tα-(1/r)∫\_0^r∂\_tα dr', which vanishes at r=0; ∂\_tg=2g∫\_0^rw∂\_tθ dr' and ∂\_tḡ=(1/r)∫\_0^r∂\_tg dr'; and ∂\_t∂\_rḡ=r^{-2}∫\_0^r(θ²∂\_tg+2gθ∂\_tθ)dr', because θ=O(r). So the flow r=χ(t;r_0) of dr/dt=-½ḡ and its derivative ∂\_{r_0}χ>0 are C¹, and so is u'(t)=1/∂\_{r_0}χ, taken on the ray that reaches the centre at time t. Hence λ=½∂\_{r_0}χ>0, ν=-½ḡ/u'(t)<0 and ∂\_v(rφ)=λα are C¹ up to Γ. Integrating (A.2) in r, we find ∂\_u(rφ)=-(2u'(t))^{-1}[α(t,0)+∫\_0^r∂\_rḡφ dr'], which is C¹ as well. The equations (E1), the wave equation and ∂\_vm=½fλθ² are direct consequences of (A.1), (A.2). Finally X:=∂\_um-½fνζ² satisfies ∂\_vX=-(λθ²/r)X by the other equations, and X→0 at Γ, so X=0.

**Lemma A.** For Y,R>0 there is T=T(Y,R)>0 with the following property. Let α_0∈C¹([0,R]) with |α_0'|≤Y. Then (A.2) has a solution α with α(0,·)=α_0 and |∂\_rα|≤2Y on the domain of dependence {0≤t≤T, 0≤r≤χ(t)} of [0,R]. It is the only solution there with |∂\_rα|≤2Y. T is nonincreasing in R. The modulus of continuity of ∂\_rα in (t,r) is bounded in terms of Y, R and the modulus of continuity of α_0'.

*Proof.* C denotes constants depending on Y,R only. Extend α_0 to [0,R_1], R_1=R+1, by α_0'(r)=α_0'(R) for r≥R. If |∂\_rα|≤2Y on [0,R_1], then |w|≤Y, 1≤g≤2k:=exp(½Y²R_1²), ½ḡ≤k, 0≤q≤C. Let T≤1/k, 𝒵={0≤t≤T, 0≤r≤R_1-kt}, and let 𝒜 be the set of all continuous α on 𝒵 with continuous ∂\_rα and |∂\_rα|≤2Y. For α∈𝒜 let χ(·;t,r) be the ray through (t,r). Followed backward from a point of 𝒵 it stays in 𝒵. Put  
Π(α)(t,r)=α_0(χ(0;t,r))+∫\_0^tP(t',χ(t';t,r))dt'.  
Since ∂\_rχ(t';t,r)=exp(½∫\_{t'}^t∂\_rḡ)≤e^{CT} and |∂\_rP|≤C, we get |∂\_rΠ(α)|≤e^{CT}(Y+CT)≤2Y for T small. So Π maps 𝒜 into 𝒜.  
*Contraction.* Let d=sup|α_1-α_2|. Then |θ_1-θ_2|≤2d and |θ_1²-θ_2²|≤4Yrd, so |g_1-g_2|+|ḡ_1-ḡ_2|≤Cd. As (g-ḡ)/r=r^{-2}∫\_0^rgθ²dr', also |P_1-P_2|≤Cd. So the rays differ by at most CTd, and |Π(α_1)-Π(α_2)|≤CTd≤½d for T small.  
*Modulus of continuity.* Let ω_0 be a concave modulus for α_0', ω(ε)=ω_0(ε)+ε. By (A.3), rq, rqw and rgw³ are Lipschitz in r with constant C, and so is ∂\_rχ. If ∂\_rα(t,·) has the modulus Wω for all t, then ∂\_rΠ(α)(t,·) has the modulus (C+CTW)ω. For T small this is ≤Wω if W is large. Along rays ∂\_rΠ(α) changes at a rate ≤C, which gives the modulus in t.  
So the iterates of Π, starting from α(t,r)=α_0(r), converge uniformly together with their r-derivatives (Arzelà–Ascoli) to the fixed point of Π in 𝒜, which solves (A.2). As kT≤1, 𝒵 contains the domain of dependence of [0,R].  
*Uniqueness.* Let α̃ be a solution with |∂\_rα̃|≤2Y on the domain of dependence of [0,R] for t≤T. Let 𝒜' be the set of α∈𝒜 that agree with α̃ there. It is not empty: extend α̃ to 𝒵 linearly in r, with the value and the slope at the ray from R, and, if this ray reaches r=0 at a time t_c<T, by α̃(t,r)=α̃(t_c,r) for t≥t_c. It is closed under uniform limits in 𝒜, and Π maps it into itself, because the rays and P at a point depend only on α at smaller or equal radii. So the fixed point agrees with α̃. ∎

**Proposition A.** Let Ψ be C¹ data on C_1.  
(1) C_1⊂𝒫, 𝒫 is relatively open in {v≥u≥1}, and there is exactly one C¹ solution on 𝒫.  
(2) (Continuation) Let 1<u_1≤v_1<∞ and {1≤u<u_1, u≤v<v_1}⊂𝒫. If ∂\_rα is bounded on this set, then (u_1,v_1)∈𝒫.  
(3) (Continuous dependence) Let Ψ_j→Ψ in C¹ on compact subsets of C_1, and let 𝒦⊂𝒫(Ψ) be compact. Then 𝒦⊂𝒫(Ψ_j) for j large, and r, λ, ν, m, f, φ, α, β, ∂\_rα of Ψ_j converge uniformly on 𝒦 to those of Ψ.  
(4) (Smooth data) If ∂\_v(rφ)(1,·) is smooth on [1,∞), then r, φ, m, Ω² are smooth on 𝒫, up to Γ. In the coordinates y=½(v-u), z=½(u+v), the Taylor series of r at y=0 contains only odd powers of y, and those of φ and Ω² only even powers. So the metric and φ are smooth on the four-dimensional spacetime, including the centre.

*Proof.* On a set 𝒬(u,v) the coordinate t is finite, since γ_Γ=λ_Γ≤½. In the coordinates (t,r) the set is the domain of dependence of [0,(v-1)/2] up to the time t(u).  
(1), (2) Uniqueness follows from Lemma A, applied successively on time intervals of a fixed length. So the solutions on the sets 𝒬(u,v) fit together. Now suppose that a solution exists on 𝒬°={1≤u<u_1, u≤v<v_1} and |∂\_rα|≤Y_0 there. (If (u_1,v_1)∈𝒫, this holds by compactness. If u_1=1, then 𝒬° is empty, and we start below with t_1=0.) We show that (u_1+ε,v_1+ε)∈𝒫 for some ε>0. This proves (2) and the openness, and for u_1=1 it shows that C_1⊂𝒫.  
Let t_1=lim_{u→u_1}t(u), R_0=(v_1-1)/2, let α_0 be the data, Y=Y_0+1+sup_{[0,R_0+1]}|α_0'|, and T=T(Y,R_0+1). For t_0<t_1 let S(t_0) be the statement: for some ε∈(0,1) the solution exists on the domain of dependence of [0,R_0+ε] up to the time t_0. S(0) is true. If S(t_0) is true, then |∂\_rα(t_0,·)|≤Y_0 inside the ray from R_0, hence ≤Y inside the ray from R_0+ε' for some ε'∈(0,ε]. By Lemma A, whose T is nonincreasing in R, and the converse in A.1, the solution exists for t_0≤t≤t_0+T inside the ray from R_0+ε'. So after finitely many steps, the last one starting at some t_0>t_1-T, the solution exists on the domain of dependence of some [0,R_0+ε] up to a time larger than t_1. This set contains 𝒬(u_1+ε',v_1+ε') for some ε'>0.  
(3) By compactness and (1), 𝒦 is covered by finitely many sets 𝒬(u,v) with 𝒬(u+ε,v+ε)⊂𝒫(Ψ). Consider one of them. Let Y=1+sup|∂\_rα| over 𝒬(u+ε,v+ε), R=(v+ε-1)/2, T=T(Y,R). For j large |α_{0,j}'|≤Y on [0,R], so Lemma A gives solutions α_j for t≤T with |∂\_rα_j|≤2Y and a common modulus of continuity. By Arzelà–Ascoli and uniqueness, α_j→α and ∂\_rα_j→∂\_rα, uniformly inside the ray from R-η, for every η>0. At t=T we again have |∂\_rα_j|≤Y there for j large, and we can repeat the argument. After finitely many steps, with η small, we have covered 𝒬(u,v). The labels u, v and the other quantities are given by the flow of ḡ_j and by integrals of α_j, and f=ḡ/g, so they converge as well.  
(4) We work on a set 𝒬(u,v)⊂𝒫 in the coordinates (t,r). A function is *of class j* if its r-derivatives up to order j exist and are continuous in (t,r), up to r=0. The identities below are checked in code/check_persistence.py.  
*Averages.* Let (A_nF)(t,r)=∫\_0^1x^nF(t,xr)dx. Then ∂\_r^jA_nF=A_{n+j}(∂\_r^jF), so A_nF is of class j if F is. By A.1, w=A_1(∂\_rα), q=A_2(gw²), ḡ=A_0g, g=exp(r²A_1(w²)) and ∂\_rg=rgw². So if α is of class j≥1, then w and q are of class j-1, and g is of class j. For every polynomial Q in r, g, w, q the function rQ is then of class j, because by (A.3) ∂\_r(rQ) is a polynomial in r, g, w, q, ∂\_rα.  
*Derivatives in r.* We claim that for every j≥1, α is of class j and, along ingoing rays,  
d(∂\_r^jα)/dt=½(j+1)rq∂\_r^jα+E_j with E_j=½∂\_r^{j-1}(rgw³-3rqw)+Σ_{i=1}^{j-1}c_{ij}∂\_r^i(rq)∂\_r^{j-i}α (A.5)  
and constants c_{ij}. For j=1 this is (A.4). Suppose that it holds for j. Then rq and E_j are of class 1, because rq and rgw³-3rqw are of class j. Let χ(t;r_0) be the ray that starts at the radius r_0 for t=0. It is C¹ in r_0, and d(∂\_{r_0}χ)/dt=-½rq∂\_{r_0}χ, so ∂\_{r_0}χ>0. Along the rays, (A.5) is a linear ordinary differential equation for ∂\_r^jα(t,χ(t;r_0)), and its coefficients and initial values are C¹ in the parameter r_0. So the solution is C¹ in r_0, and α is of class j+1. We differentiate (A.5) in r_0 and divide by ∂\_{r_0}χ. This gives d(∂\_r^{j+1}α)/dt=∂\_r[½(j+1)rq∂\_r^jα+E_j]+½rq∂\_r^{j+1}α, which is (A.5) for j+1.  
*Derivatives in t.* So all r-derivatives of α, w, q, g, ḡ are continuous. By (A.2), ∂\_tα=½ḡ∂\_rα+½r²qw, and ∂\_t commutes with A_n. By induction on the number of t-derivatives, α, w, q, g, ḡ are smooth in (t,r) up to r=0.  
*Labels.* Let 𝒳(t,r) be the radius at t=0 of the ray through (t,r). Followed backward, rays move away from r=0 and solve an equation with a smooth right side. So 𝒳 is smooth up to r=0, ∂\_r𝒳>0 and ∂\_t𝒳=½ḡ∂\_r𝒳>0. As v=1+2𝒳(t,r) and u=1+2𝒳(t,0), t and r are smooth functions of (u,v), up to Γ. So are φ=α-rw, m=½r(1-ḡ/g) and Ω²=-4λνg/ḡ.  
*Parity.* By (1.1) and (E7),  
(∂\_y²-∂\_z²)(r²)=2Ω², ∂\_y(r²∂\_yφ)=∂\_z(r²∂\_zφ), (∂\_y²+∂\_z²)r=2∂\_yr∂\_y log Ω+2∂\_zr∂\_z log Ω-r((∂\_yφ)²+(∂\_zφ)²). (A.6)  
For y=0 we have r=0 and, by the first equation and r>0 for y>0, ∂\_yr=Ω=:ϱ(z)>0. Let r_n(z), φ_n(z), e_n(z) be the coefficients of y^n in the Taylor series of r, φ, log Ω. Suppose that for some odd n one of r_{n+1}, φ_n, e_n does not vanish identically, and take the smallest such n. The coefficients of y^n, y^n and y^{n-1} in (A.6) give (n+1)(n+2)r_{n+1}=2ϱe_n, n(n+1)ϱ²φ_n=0 and (n+1)r_{n+1}=2ϱe_n. So all three vanish, a contradiction. Hence r=yr̂, and r̂=∫\_0^1∂\_yr(z,ty)dt, φ, Ω are smooth up to y=0 with only even powers of y in their Taylor series. Such a function F is a smooth function of z and y²: y^{-1}∂\_yF=∫\_0^1∂\_y²F(z,ty)dt is of the same kind, and ∂F/∂(y²)=½y^{-1}∂\_yF, so one can iterate. Moreover r̂=Ω for y=0. The metric is -Ω²dz²+Ω²dy²+r²dS². In Cartesian coordinates X with |X|=y, its spatial part is r̂²|dX|²+y^{-2}(Ω²-r̂²)(X·dX)², which is smooth. ∎

## Appendix B. Cauchy data: extension and continuous dependence

This appendix proves (F2) and Proposition B of section 8, in the notation of that section. O=(0,0) is the centre of Σ. Subscripts u, v denote derivatives, ϖ=log Ω, H=¼Ω²+λν and U=(r,φ,ϖ). All identities are checked in code/check_cauchy_local.py.

**B.1 Away from the centre.** The Einstein–scalar equations for the metric -Ω²du dv+r²dS² are  
r_{uv}=-H/r, φ_{uv}=-(λφ_u+νφ_v)/r, ϖ_{uv}=H/r²-φ_uφ_v (B.1)  
and the constraints ν_u-2νϖ_u+rφ_u²=0, λ_v-2λϖ_v+rφ_v²=0. They imply (1.1) and (E7). (B.1) alone implies that the left sides Q_1, Q_2 of the constraints satisfy ∂\_vQ_1=-(λ/r)Q_1 and ∂\_uQ_2=-(ν/r)Q_2. So the constraints hold on a rectangle [u_1,u_2]×[v_1,v_2] if they hold on its past sides u=u_1 and v=v_1. (B.1) has the form U_{uv}=F(U,U_u,U_v), where F is smooth for r>0.

(1) *Goursat problem.* For N≥1 there is τ(N)>0 with the following property. On the past sides of a rectangle with sides of length ≤τ(N) let smooth U be given, with |U|≤N, r≥1/N, |U_v|≤N on the side u=u_1 and |U_u|≤N on the side v=v_1. Then (B.1) has a smooth solution on the rectangle with these data. Indeed, the integral equations  
U_v(u,v)=U_v(u_1,v)+∫\_{u_1}^uF du', U_u(u,v)=U_u(u,v_1)+∫\_{v_1}^vF dv', U(u,v)=U(u,v_1)+∫\_{v_1}^vU_vdv'  
for the triple (U,U_u,U_v) can be solved by iteration in C⁰. If one differentiates (B.1), one gets linear ordinary differential equations for U_{uu} (in v) and for U_{vv} (in u), and in the same way for all higher derivatives.

(2) *Differences.* Suppose that two solutions satisfy |U|,|U_u|,|U_v|≤N and r≥1/N at a point. Then their difference satisfies |δU_{uv}|≤C(N)(|δU|+|δU_u|+|δU_v|) there. By Gronwall's inequality the solution in (1) is unique.

(3) *Extension.* Let p=(u_p,v_p) with v_p>u_p, u_p+v_p>0 and J⁻(p)∖{p}⊂D⁺(Σ). Let q=(u_q,v_q)∈J⁻(p) with u_q<u_p<v_q<v_p, and suppose that U, U_u, U_v and 1/r are bounded on [u_q,u_p]×[v_q,v_p]∖{p}. *Then p∈D⁺(Σ).* Let N-1≥1 be a bound. Choose u_1∈(u_q,u_p) and v_1∈(v_q,v_p) with u_p-u_1, v_p-v_1<½τ(N). The segments {u_1}×[v_1,v_p] and [u_1,u_p]×{v_1} are compact subsets of D⁺(Σ), which is relatively open. So for some η∈(0,½τ(N)) with u_p+η<v_1 the longer segments {u_1}×[v_1,v_p+η] and [u_1,u_p+η]×{v_1} lie in D⁺(Σ) too, with the bound N. By (1) there is a smooth solution on the rectangle with these past sides, and it satisfies the constraints. With a point, D⁺(Σ) contains the past of the point. So by (2) the new solution agrees with the old one at all common points. Hence D⁺(Σ) together with the rectangle (without its future sides) is the quotient of the future part of a globally hyperbolic development of the same data, because every past directed causal curve leaves the rectangle through its past sides, which lie in D⁺(Σ). This development is isometric to a part of the maximal one, by an isometry that fixes Σ and therefore preserves the labels u, v. So p∈D⁺(Σ). (The details of this argument are in lean/LOCAL_FACTS.md, "Maximality in these coordinates".)

**B.2 Proof of (F2).** We may assume u_p+v_p>0, since Σ⊂D⁺(Σ). Choose q as in B.1 (3). We show that U, U_u, U_v and 1/r are bounded on 𝑅:=[u_q,u_p]×[v_q,v_p]∖{p}. C, c>0 are constants that may depend on everything except the point (u,v)∈𝑅. The segments {u_q}×[v_q,v_p] and [u_q,u_p]×{v_q} are compact subsets of D⁺(Σ)∖Γ. So all quantities are bounded by C on them, and r≥c.

- *r and rλ.* As λ≥0, r(u,v)≥r(u,v_q)≥c. By (1.1), ∂\_u(rλ)=-¼Ω²<0, so 0≤rλ(u,v)≤rλ(u_q,v)≤C and ∫\_{u_q}^uΩ²(u',v)du'≤4rλ(u_q,v)≤C. In particular λ≤C.
- *∫|ν|du.* By (1.1), rν(u,v)≤rν(u,v_q)≤C. So r²(u,v)≤r²(u_q,v)+C≤C, and since ½r²(u,v)-½r²(u_q,v)=∫\_{u_q}^urν du' is bounded and rν≤C, also ∫\_{u_q}^u|rν|(u',v)du'≤C. With (B.1) and λ≤C we get ∫\_{u_q}^u|r_{uv}|(u',v)du'≤C.
- *φ and φ_v.* By (B.1), (rφ)\_{uv}=φr_{uv}. For v<v_p let Φ(v)=max{|φ(u,v)|: u_q≤u≤u_p}. Then |(rφ)\_v(u,v)|≤C+CΦ(v), and integrating in v from v_q, Φ(v)≤C+C∫\_{v_q}^vΦ dv'. By Gronwall Φ≤C, and by continuity |φ|≤C on 𝑅. So |(rφ)\_v|≤C, and |φ_v|≤C.
- *∫|φ_u|du.* By (B.1), (rφ_u)\_v=-νφ_v. So |φ_u(u,v)|≤C+C∫\_{v_q}^v|ν(u,v')|dv', and by Fubini ∫\_{u_q}^u|φ_u|(u',v)du'≤C.
- *ϖ_v and ϖ.* By (B.1) and the preceding bounds, ∫\_{u_q}^u|ϖ_{uv}|(u',v)du'≤C. So |ϖ_v|≤C, and integrating in v, |ϖ|≤C.
- *ν, φ_u, ϖ_u.* Now ∂\_v(rν)=-¼Ω² is bounded, so |ν|≤C. Then (rφ_u)\_v=-νφ_v is bounded, so |φ_u|≤C. Then ϖ_{uv} is bounded, so |ϖ_u|≤C.

By B.1 (3), p∈D⁺(Σ). ∎

**B.3 Near the centre of Σ.** For ε>0 let Δ_ε={(u,v): 0<v≤ε, -v≤u≤0}.

*Claim.* Let Y≥1, and suppose that on Σ∩{0<s≤s_1}, 0<s_1≤1,  
|λ-½|+|ν+½|≤Ys, |k|+|φ_u|+|φ_v|≤Y. (B.2)  
Then there are ε∈(0,s_1] and C, depending only on Y and s_1, such that Δ_ε⊂D⁺(Σ) and on Δ_ε  
v/4≤r≤2v, |λ-½|+|ν+½|≤Cv, |m|≤Cv³, |φ_u|+|φ_v|≤C, |λ²α'(u,v)-λ²α'(-v,v)|≤Cv². (B.3)  
(All smooth data satisfy (B.2) for some Y, because λ=-ν=½ at O.)

*Proof.* C denotes constants that depend only on Y. We take ε≤min(s_1,1/(16Y)); it will be made smaller below. On Σ, dr/ds=λ-ν, so ½s≤r≤2s for s≤ε. As m=0 at O and, by (1.1), dm/ds=2r²(λφ_u²-νφ_v²), we have |m|≤Cs³ on Σ. The inequalities  
¼<λ<1, ¼<-ν<1, ½<f<2, r>v/8 (B.4)  
hold on Σ∩{0<s≤ε}, where f=-4λν, and at the points of Δ_ε near O, because λ=-ν=½, Ω=1, r=0 at O and the solution is smooth. So for small T>0 the set Δ_ε∩{u+v<T} lies in D⁺(Σ), and (B.4) holds on it. Let T_∗ be the supremum of all such T≤2ε. In (i) and (ii) we consider points of Δ°:=Δ_ε∩{u+v<T_∗}. With a point (u,v), Δ° contains all (u',v')≠O with u'≤u, v'≤v, u'+v'≥0. So we can integrate from Σ, and for u=0 along C_0 from O. As ν<0, r(u,v)≤r(-v,v)≤2v.

(i) *φ_u and φ_v.* By (B.1), (rφ_v)\_u=-λφ_u and (rφ_u)\_v=-νφ_v. We integrate and divide by r>v/8:  
|φ_v(u,v)|≤16Y+(8/v)∫\_{-v}^u|φ_u(u',v)|du', |φ_u(u,v)|≤16Y+(8/v)∫\_{-u}^v|φ_v(u,v')|dv'. (B.5)  
Fix T<T_∗, and for y∈[0,1] let 𝒶(y) be the supremum of |φ_v| over all points of Δ_ε∩{u+v≤T} with -u≥yv. It is finite, because the solution is smooth up to O, and it is nonincreasing in y. If u'=-xv, then all points (u',v') with -u'≤v'≤v satisfy -u'≥xv'. So |φ_u(u',v)|≤16Y+8𝒶(x) by the second inequality. The first one gives |φ_v(u,v)|≤144Y+64∫\_y^1𝒶(x)dx if -u≥yv. So 𝒶(y)≤144Y+64∫\_y^1𝒶(x)dx, and by Gronwall 𝒶≤144e^{64}Y. So |φ_u|+|φ_v|≤C.

(ii) *m, λ, ν, r.* By (1.1), ∂\_um=r²φ_u²f/(2ν), so |∂\_um|≤Cv² and |m|≤Cv³. Hence |f-1|≤Cv², and by (E1) |λ_u|=|ν_v|=|2mλν/(r²f)|≤Cv. So λ and ν differ by at most Cv² from their values at (-v,v) and at (u,-u), and |λ-½|+|ν+½|≤Cv by (B.2). Then r(u,v)=r(-v,v)+∫\_{-v}^uν du' gives |r(u,v)-½(v-u)|≤Cv². If ε is small enough, it follows that λ,-ν∈[3/8,5/8], f∈[3/4,5/4] and r≥v/4 on Δ°.

(iii) *Δ_ε⊂D⁺(Σ).* Suppose T_∗≤ε. Let p be a point of the compact segment Δ_ε∩{u+v=T_∗}. Then J⁻(p)∖{p}⊂Δ°∪{O}, and λ>0 there. By (F2), p∈D⁺(Σ). By continuity the bounds of (ii) hold on this segment. As D⁺(Σ) is relatively open, (B.4) holds on Δ_ε∩{u+v<T} for some T>T_∗, a contradiction. So T_∗>ε, and Δ°=Δ_ε.

(iv) *α'.* For λ>0 and any sign of ν, with γ=Ω²/(4λ),  
∂\_uα=μγθ/r, ∂\_u(λ²α')=λ²γθ(θ²-3μ)/r². (B.6)  
On Δ_ε, θ=rφ_v/λ=O(v), μ=O(v²) and γ=-ν/f≤1, so |∂\_u(λ²α')|≤Cv. Integrate over [-v,u]. ∎

**B.4 Proof of Proposition B.** Let X_j be the value of a quantity X for Ψ_j, and δX=X_j-X at the same point (u,v). We may assume that 𝒦=J⁻(p) for a point p=(u_p,v_p)∈D⁺(Σ)∩𝓔 with u_p+v_p>0. Indeed, D⁺(Σ)∩𝓔 is relatively open in 𝓔, so every compact subset is covered by finitely many sets of this kind.

(1) *Near O.* By assumption (B.2) holds for Ψ and for all Ψ_j, j large, with the same Y and s_1. So B.3 applies to all of them, with the same ε and C. Let 0<ε'≤ε, and let D be the supremum over Δ_{ε'} of  
|δφ_u|+|δφ_v|+(|δλ|+|δν|)/v+|δr|/v²+|δm|/v³.  
It is finite by (B.3) and B.3 (ii). Let d_j be the supremum of |δφ|+|δφ_u|+|δφ_v|+|δk|+(|δλ|+|δν|)/s over Σ∩{0<s≤ε}. Then d_j→0, because λ_j=λ and ν_j=ν at O and the derivatives converge. We claim that D≤C(d_j+ε'D), where C does not depend on j or ε'.  
On Σ, |δr|≤Cd_js² and |δm|≤Cd_js³, by the equations for dr/ds and dm/ds. In 2mλν/(r²f)=v·2(m/v³)λν/((r/v)²f), the quantities m/v³, r/v, λ, ν, 1/f are bounded, and r/v≥¼. So |δ(2mλν/(r²f))|≤CvD, and by (E1) |δλ|+|δν|≤Cv(d_j+vD). Integrating ν along the rays, |δr|≤Cv²(d_j+vD). Now take differences in (rφ_v)\_u=-λφ_u and (rφ_u)\_v=-νφ_v. As in (B.5),  
|δφ_v(u,v)|≤C(d_j+vD)+(C/v)∫\_{-v}^u|δφ_u(u',v)|du', |δφ_u(u,v)|≤C(d_j+vD)+(C/v)∫\_{-u}^v|δφ_v(u,v')|dv',  
and the argument of B.3 (i) gives |δφ_u|+|δφ_v|≤C(d_j+ε'D) on Δ_{ε'}. Finally ∂\_um=r²φ_u²f/(2ν) gives |δm|≤Cv³(d_j+ε'D). This proves the claim.  
Now fix ε' with Cε'≤½. Then D≤2Cd_j→0. So r, λ, ν, m, φ_u, φ_v converge uniformly on Δ_{ε'}, and so does φ, by integration from Σ. On Σ, ϖ=0 and ϖ_u=ϖ_v=½k. On Δ_{ε'}, ϖ_{uv}=-2mλν/(r³f)-φ_uφ_v is bounded and converges uniformly. So ϖ, ϖ_u, ϖ_v converge uniformly there.

(2) *Away from O.* If v_p≤ε', nothing remains to be shown. Otherwise let 𝒦'=J⁻(p)∩{v≥ε'}. It is compact and does not meet Γ. So there is N≥2 such that |U|,|U_u|,|U_v|≤N/2 and r≥2/N on 𝒦' for Ψ. Let w=|δU|+|δU_u|+|δU_v|, and let e_j be the supremum of w over the past boundary 𝒦'∩(Σ∪{v=ε'}). By assumption and by (1), e_j→0. Let T_j be the supremum of all T≤u_p+v_p+1 such that 𝒦'∩{u+v<T} lies in the development of Ψ_j and w≤1/N there. For j large T_j>0. For T<T_j let w_T be the supremum of w over 𝒦'∩{u+v≤T}. The ingoing ray and the outgoing cone through a point of 𝒦', followed into the past, stay in 𝒦' until they reach the past boundary. So we can integrate δU_{uv} along both, and δU_u along the ray, and B.1 (2) gives w_T≤3e_j+C∫\_0^Tw_{T'}dT'. Hence w_T≤Ce_j≤1/(2N) for j large.  
Suppose T_j≤u_p+v_p. Let x be a point of 𝒦'∩{u+v=T_j}. If v(x)=ε', then x lies in the development of Ψ_j by (1). If v(x)>ε', the same follows from B.1 (3): the part {v≥ε'} of J⁻(x)∖{x} lies in 𝒦'∩{u+v<T_j}, the part {v<ε'} lies in Δ_{ε'}∪{O}, and we choose q with v_q≥ε'. By continuity w≤1/(2N) on 𝒦'∩{u+v≤T_j}, and T_j is not the supremum, a contradiction. So 𝒦' lies in the development of Ψ_j, and w≤Ce_j→0 on 𝒦'. As m=½r(1+4λν/Ω²), m converges too.

(3) *∂\_rα on C_0.* Let λ>0 on 𝓔∩{v≤V}⊂D⁺(Σ). This set is compact. So λ≥c>0 on it, and λ_j≥c/2 for j large. On Σ, ∂\_vα=∂\_sα+∂\_uα. By (B.6),  
λ²α'(0,v)=(λ∂\_sα+λμγθ/r)|\_{(-v,v)}+∫\_{-v}^0λ²γθ(θ²-3μ)r^{-2}du,  
with the integral along the ray v. As α=φ+rφ_v/λ, ∂\_sα_j→∂\_sα uniformly on Σ∩{s≤V} by assumption. The other terms are O(v²) for v≤ε, uniformly in j, and for every η>0 they converge uniformly on {η≤v≤V}, by (1) and (2). So λ²α' converges uniformly on C_0∩{0<v≤V}, and so does α'. ∎
