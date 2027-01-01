# Supplement: C¹ data of finite total variation

*Additional material, not needed for the headline statements:* Theorems A and B and Corollaries C and D of the main text (`solution.md`) do not depend on this text. The scripts `code/check_finite_variation.py`, `code/evolve_small_variation.py` and `code/check_log_tail.py` named below are not part of these materials.

This text continues solution.md, called MT ("main text") below. It uses the notation of MT, the abbreviations LO, KU, ACH, LOY for the sources, and the following parts of MT: section 1 with the equations (E1)–(E8), Lemmas 1–3, Proposition 4, the end of the proof of Lemma 5, (5.1), 6.1 (j), section 6.4, Lemma 8, Proposition 9 (a) and Proposition A. MT assumes a decay rate in its sections 5–7, but the passages quoted from there do not use it. MT does not depend on this text.

**Purpose.** LO's dichotomy (LO Theorem 3.14) is about data of finite total variation with φ→0 at infinity, without any decay rate. MT Theorem A needs a rate (order ω'>½). Here the rate is removed. So LO's question (remark after LO Def. 3.12) whether solutions that blow up at infinity exist is answered for C¹ data in the class of LO Theorem 3.14: there are none. We also show that finite total variation cannot be dropped, even if the mass is finite.

## 0. Results

Ψ always denotes C¹ data on C_1 as in MT section 0, with λ(1,v)=½. The condition is  
**(V)** Var(Ψ):=∫\_0^∞|∂\_rα(1,r)|dr<∞, and φ(1,r)→0 as r→∞.  
On C_1 we have ∂\_rα=4∂\_v²(rφ) and dr=½dv, so Var(Ψ)=2∫\_{C_1}|∂\_v²(rφ)|dv. Thus (V) is the hypothesis of LO Theorem 3.14 for C¹ data. (LO also ask that |∂\_v²(rφ)| is bounded on C_1 when they speak of C¹ data. We do not need this.) By (V), α(1,r) has a limit as r→∞. φ(1,r) is the mean of α(1,·) over [0,r] and has the same limit. So α(1,r)→0 and |α(1,r)|≤Var(Ψ). The mass M_i may be infinite, for instance if α(1,r)=1/log(e+r). Data of order ω'>½ satisfy (V) and M_i<∞.

> **Theorem E (complete solutions of finite total variation do not blow up at infinity).** Let Ψ satisfy (V).  
> (a) If (i) holds, in particular if the development is future causally geodesically complete, then (G_{g_∗}) holds, every future directed causal geodesic is future complete, and as u→∞  
> ∫\_{C_u}|∂\_rα|dr→0, ∫\_{C_u}|∂\_v²(rφ)|dv→0, ∫\_{C_u}|∂\_v log λ|dv→0, sup_{C_u}(|φ|+|∂\_v(rφ)|)→0. (0.1)  
> None of (1), (2), (3) of LO Def. 3.12 occurs: **the solution does not blow up at infinity.** Here M_i=∞ is allowed. If M_i<∞, then also M(u)→0, so the solution is globally BV scattering (LO Def. 2.4 with R=∞).  
> (b) Suppose that M_i<∞ and that (G_g) holds for some g>0. Then exactly one of the following holds.  
> **(S)** u_+=∞, 𝓘⁺ is complete, (i) holds, and so do all conclusions of (a).  
> **(N)** The development is a naked singularity, with all properties listed under (N) in MT Theorem A.

> **Theorem F (critical solutions).** Let (Ψ_τ)\_{τ∈[0,1]} be C¹ data with φ_τ(1,r)→0 as r→∞ that depend continuously on τ in C¹ on compact sets, and suppose that  
> sup_τM_i(Ψ_τ)<∞ and sup_τ∫\_R^∞|∂\_rα_τ(1,r)|dr→0 as R→∞. (0.2)  
> Suppose that the development of Ψ_0 is future causally geodesically complete and that of Ψ_1 is not. Then the development of the critical data Ψ_{τ_∗} (τ_∗ as in MT Theorem B) is of type (N), as in Theorem E (b).

A uniform bound on ‖Ψ_τ‖\_{ω'}, ω'>½, implies (0.2). So for characteristic data Theorem F contains MT Theorem B.

> **Proposition 17 (finite variation cannot be dropped).** There are smooth data with M_i<∞ and φ(1,r)=O(1/r) whose development is future causally geodesically complete and blows up at infinity in the sense of LO Def. 3.12. Their total variation is infinite.

**Idea of the proof.** (1) Along ingoing rays the variation |∂\_rα|dr is transported up to cubic errors. If one cone carries only a small variation on *every* dyadic shell, then so does every later cone, and the solution is global (Proposition 12). This replaces MT Lemma 7. (2) In the halving argument MT Proposition 4, the condition Z≤δ is replaced by two conditions: ∂\_rα=P+Q, where P is the transported part, small in L¹ on dyadic shells, and rQ is small pointwise (Proposition 13). (3) When the iteration meets a shell on which P is not small, the scale is set back to a larger one. Each set-back uses up some of the total variation of the data. The amount is bounded below in terms of the ratio of the new scale to the earlier ones, and no ray is used twice. So the scales remain summable, and the iteration ends on a regular cone to which Proposition 12 applies (Proposition 14).

## 1. Null structure

For a C¹ solution put β'=ν^{-1}∂\_uβ (the derivative in r along ingoing rays) and  
W=rα'-θ³, W̃=rβ'-ζ³, 𝓔=μ+fθζ, X=(r/λ)∂\_v log λ+θ².  
For r>0,  
(N1) ∂\_u(λ²W/r)=3λ²νθ𝓔/(fr²),  
(N2) ∂\_r(r𝓔)=fζW on C_u,  
(N3) ∂\_v(ν²W̃/r)=3λν²ζ𝓔/(fr²),  
(N4) ∂\_u(λX/r)=-2λν𝓔/(fr²),  
(N5) ∂\_vλ∂\_uφ-∂\_uλ∂\_vφ=(λ²ν/r²)(Xζ-θ𝓔/f), ∂\_uφ∂\_vβ-∂\_vφ∂\_uβ=-(λν/r²)(θW̃+ζ²𝓔/f).  
These identities follow by differentiation from (E1), (E2), (E4), (E5), (E8) and the mirror image of (E5) under u↔v (code/check_finite_variation.py). For their regularity see "Regularity" in MT section 1. The left sides of (N5) are the integrands of LO Def. 3.12 (2), (3).  
The structure behind these identities is LO's: in the notation of the proof of LO Prop. 7.6, F_1=λ²(W+θX)/r and F_2=λ(X-𝓔/f)/r. The point of the present form is that the right sides contain only 𝓔, and that 𝓔 is itself an integral of ζW.

We also use the following facts on a cone C_u that starts on Γ. Here a(u,v):=∫\_0^{r(u,v)}|α'|dr' is the variation of α on C_u up to (u,v).

(1.1) rθ=∫\_0^rr'α'dr' by (E4). So |θ|≤(1/r)∫\_0^rr'|α'|dr', and by Fubini ∫\_0^r|θ|dr'/r'≤∫\_0^r|α'|dr'.  
(1.2) |θ(u,v)| and |ζ(u,v)| are at most the oscillation of α on C_u∩{v'≤v}, hence ≤a(u,v). Indeed φ(u,v) is a mean of these values of α. β solves ∂\_rβ=-(μ/(fr))(β-φ) with β=φ on Γ, by (E4), so β(u,v) is a mean of values of φ on C_u∩{v'≤v}, because μ≥0 and f>0. And θ=α-φ, ζ=β-φ.  
(1.3) On an ingoing ray that ends on Γ, ∂\_r(rφ)=β, so rζ=∫\_0^rr'β'dr', and as in (1.1) ∫\_0^r|ζ|dr'/r'≤∫\_0^r|β'|dr'. On Γ, |β'|=|α'| (MT 6.1 (j)).  
(1.4) μ=(1/r)∫\_0^rfθ²dr' and ∂\_rμ=(fθ²-μ)/r, by (E2). By Fubini ∫\_0^rμdr'/r'≤∫\_0^rθ²dr'/r'.

**Infinite mass.** In MT, M_i<∞ is a standing assumption of sections 2–4. It is used there only in Lemma 2. The proof of Lemma 1 uses the mass inside one radius and that the rays in question reach Γ. The proofs of Lemma 3, of MT (4.1) and of Steps 2 and 3 of Proposition 4 use (G_g) and quantities at finite r. So these results hold for M_i=∞ too, and we use them in this case. Lemma 2 is used below only for M_i<∞.

## 2. Small variation on every dyadic shell

**Proposition 12.** Let Ψ be C¹ data, u_∗≥1, {1≤u≤u_∗, v≥u}⊂𝒫, r→∞ along C_{u_∗}, and suppose that for some ε∈(0,1/100]  
∫\_{C_{u_∗}∩{ρ≤r≤2ρ}}|∂\_rα|dr≤ε for every ρ>0. (2.1)  
Then u_+=∞ and (i) holds. For u≥u_∗: |θ|≤3ε, f≥0.99, ∫\_{u_∗}^u(μ/(fr))(-ν)du'≤31ε² on every ingoing ray, hence λ(u,v)≥0.99λ(u_∗,v); and for fixed u, (r(u_∗,v)-r(u,v))/r(u_∗,v)→0 as v→∞.  
If moreover Var_0:=∫\_{C_{u_∗}}|∂\_rα|dr<∞, then ∫\_{C_u}|∂\_rα|dr≤1.15Var_0 for u≥u_∗, and this integral tends to 0 as u→∞. Later sections also use three bounds from the proof: Y≤5.6𝔪 in step (5), and (2.8), (2.9) in step (8).

*Proof. Labels.* In this proof we use r(u_∗,v) and r(u_∗,u) as new labels for v≥u_∗ and u≥u_∗, and call them v and u. So C_{u_∗} is {u=0}, and on it λ=1 and v=r. On Γ, u=v and -ν=λ. By (E1), λ≤1. The measures λdv and (-ν)du do not depend on the labels, nor do r, θ, ζ, μ, α', W, W̃, 𝓔.

For V>0 let 𝒬_V={0≤u≤v≤V}. If 𝒬_V⊂𝒫, put for 0<v≤V  
ω(v)=max_{0≤u≤v}λ²|W|/r (u,v), 𝔪=sup_{0<ρ<V}∫\_ρ^{min(2ρ,V)}ω dv, Y(v)=∫\_0^v((-ν)|ζ|/r)(u,v)du.  
W/r is continuous on 𝒬_V up to Γ, where it equals α'. So ω is continuous, and 𝔪=𝔪(V) is continuous in V and tends to 0 as V→0. Y is bounded on [0,V], because ζ=O(r) near Γ on 𝒬_V.  
*Dyadic sums.* We use ∫\_0^v(v'/v)ω(v')dv'≤2𝔪 and, with κ_0:=0.003, ∫\_0^v(v'/v)^{2-κ_0}ω(v')dv'≤1.34𝔪 (split [0,v] into the intervals [2^{-k-1}v,2^{-k}v]).

*Bootstrap assumption* on 𝒬_V⊂𝒫: 𝔪≤2ε, λ≥0.9, |θ|≤0.1. In (1)–(7) we derive from it that 𝔪≤1.1ε, λ≥0.99, |θ|≤0.05. Numbers are checked in code/check_finite_variation.py.

(1) *θ and μ.* For u≤v'≤v we have r(u,v')≤v'-u and r(u,v)≥0.9(v-u), hence r(u,v')/r(u,v)≤v'/(0.9v). On C_u, |rα'|≤|W|+|θ|³ and (|W|/r)dr≤(ω/0.9)dv. So by (1.1), with Θ=max_{𝒬_V}|θ|≤0.1,  
Θ≤(1/0.81)·2𝔪+Θ³≤2.47𝔪+0.01Θ. So **|θ|≤2.5𝔪**, by (1.4) **μ≤6.25𝔪²**, f≥0.9975, and **μ/f≤κ_0**.  
(2) *ζ.* By (1.1) and |α'|≤|W|/r+Θ²|θ|/r, a(u,v)≤∫\_u^v(ω/0.9)dv'+Θ²a(u,v). So **a(u,v)≤1.12∫\_u^vω dv'**, and by (1.2) |ζ|≤a. Hence |ζ|≤1.12𝔪 for v≤2u, and |ζ|≤1.12𝔪(1+log_2(v/u)) for all v≥u>0.  
(3) *ν.* By (E1), 0≤∂\_r log(-ν)=μ/(fr)≤κ_0/r on C_u. So for u<v''≤v, with r''=r(u,v''),  
(-ν)(u,v)≤(-ν)(u,v'')(r/r'')^{κ_0}. (2.2)  
For v≤2u, (1.4), (1), (1.1) and (2) give log((-ν)(u,v)/λ_Γ(u))≤1.01∫\_0^rθ²dr'/r'≤1.01·2.5𝔪·1.12𝔪≤0.002. With (2.2) and r(u,v)/r(u,2u)≤v/(0.9u) for v≥2u we get **-ν≤1.01(v/u)^{κ_0}** for all v≥u>0.  
From (2.2) we also get, for v''≤v_1≤V, r_1=r(u,v_1),  
∫\_{v_1}^V(λ(-ν)/r³)(u,v)dv≤0.51((-ν)/r²)(u,v_1)≤0.51((-ν)/r²)(u,v'')·(r''/r_1)^{2-κ_0}. (2.3)  
(4) *𝓔.* By (N2), |𝓔(u,v)|≤(1/r)∫\_u^vf|ζW|λdv''≤(1.12/r)∫\_u^v(|ζ|r)(u,v'')ω(v'')dv''. (2.4)

(5) *Y≤5.6𝔪.* *The part u≥v/2.* Let Y_1(v)=∫\_{v/2}^v((-ν)|ζ|/r)(u,v)du and Y_1^∗=sup_{v≤V}Y_1(v). By definition |β'|≤|W̃|/r+ζ²|ζ|/r, and ζ²≤0.001 for v≤2u. So by (1.3)  
Y_1(v)≤∫\_{v/2}^v(-ν)|β'|du≤∫\_{v/2}^v((-ν)|W̃|/r)(u,v)du+0.001Y_1(v).  
On Γ, ν²|W̃|/r=ν²|β'|=λ²|α'|≤ω(u). So (N3) gives (ν²|W̃|/r)(u,v)≤ω(u)+3.01∫\_u^v(λν²|ζ𝓔|/r²)(u,v')dv'. We divide by (-ν)(u,v), which is ≥(-ν)(u,v') and ≥λ_Γ(u)≥0.9:  
((-ν)|W̃|/r)(u,v)≤1.12ω(u)+3.01∫\_u^v(λ(-ν)|ζ𝓔|/r²)(u,v')dv'. (2.5)  
We integrate this over u∈[v/2,v]. In the last term |ζ|≤1.12𝔪; we insert (2.4) and integrate in v' first, using (2.3) with v_1=v'':  
∫\_{v/2}^vdu∫\_u^vdv'λ(-ν)|ζ𝓔|/r²≤1.12𝔪·1.12·0.51∫\_{v/2}^vω(v'')Y_1(v'')dv''≤0.65𝔪²Y_1^∗.  
So Y_1^∗≤1.002(1.12𝔪+1.96𝔪²Y_1^∗), and Y_1^∗≤1.2𝔪.  
*The part u≤v/2.* There r≥0.9(v-u)≥0.45v, so by (2), (3) it is at most  
(1/(0.45v))·1.01·1.12𝔪∫\_0^{v/2}(v/u)^{κ_0}(1+log_2(v/u))du=2.52𝔪∫\_0^{1/2}x^{-κ_0}(1+log_2(1/x))dx≤4.4𝔪.

(6) *𝔪.* For an interval I=[ρ_1,ρ_2]⊂[0,V] put J_I=∫\_Idv∫\_0^vdu(λ(-ν)|𝓔|/r²)(u,v). We insert (2.4) and integrate in v first, using (2.3) with v_1=max(v'',ρ_1). For v''<ρ_1 we have r(u,v'')/r(u,ρ_1)≤v''/(0.9ρ_1). So  
J_I≤0.58∫\_0^{ρ_2}ω(v'')Y(v'')c(v'')dv'', c=1 for v''≥ρ_1, c=1.24(v''/ρ_1)^{2-κ_0} for v''<ρ_1. (2.6)  
For ρ_2≤2ρ_1 this gives J_I≤0.58·5.6𝔪·(1+1.24·1.34)𝔪≤8.7𝔪².  
By (N1) and (1), ω(v)≤(|W|/r)(0,v)+7.6𝔪∫\_0^v(λ(-ν)|𝓔|/r²)(u,v)du. (2.7)  
On C_{u_∗}, |θ|≤2ε by (1.1) and (2.1), so ∫\_ρ^{2ρ}(|W|/r)(0,v)dv≤ε+∫\_ρ^{2ρ}|θ|³dv/v≤ε+6ε³. So  
𝔪≤ε+6ε³+7.6𝔪·8.7𝔪²≤ε+6ε³+67(2ε)³≤**1.1ε**.  
(7) *λ.* By (E1), log(1/λ(u,v))=∫\_0^u(μ/(fr))(-ν)du', and μ≤|𝓔|+|θζ|. By (2.4), (2.2) and r(u,v'')/r(u,v)≤v''/(0.9v),  
∫\_0^v((-ν)|𝓔|/r)(u,v)du≤1.12·1.24∫\_0^v(v''/v)^{2-κ_0}ω(v'')Y(v'')dv''≤1.12·1.24·1.34·5.6𝔪²≤10.5𝔪²,  
and ∫\_0^v(-ν)|θζ|/r du≤2.5𝔪·5.6𝔪=14𝔪². So log(1/λ)≤**25𝔪²≤31ε²**, and λ≥0.99.

*Global existence.* The bootstrap assumption holds on 𝒬_V for small V>0. Let V_∗ be the supremum of all V>0 such that 𝒬_V⊂𝒫 and the assumption holds on 𝒬_V. Suppose V_∗<∞. On 𝒬°={0≤u≤v<V_∗} the bounds of (1)–(7) hold. *We claim that α' is bounded on 𝒬°.* Choose B with Z(0,r)≤½Br^{3/4} for 0<r≤V_∗, put h=Br^{3/4}, and let V<V_∗. Suppose Z≥h at some point of 𝒬_V with r>0. As Z=O(r) near Γ on 𝒬_V, there is such a point x with smallest possible u, and u>0. Then Z≤h on the part of the cone through x below x, Z=h at x, and d(Z-h)/ds≥0 at x. But at x, |θ|≤h/1.75 by (1.1), so |S|≤1.01|θ|max(θ²,3μ)≤0.01h, and (E5) gives d(Z-h)/ds≤-(1-2μ/f)h+0.01h+0.75h<0. So Z<h on 𝒬°. As in MT (5.1), |θ|≤Cr^{3/4}, μ≤Cr^{3/2} and |dα'|≤C(r^{1/2}|α'|+r^{1/4})|dr| along ingoing rays, on which r≤V_∗. On C_{u_∗}∩{r≤V_∗}, α' is bounded. This proves the claim. On {1≤u≤u_∗} (old labels) and v bounded, α' is bounded by compactness. So by Proposition A (2) the point (V_∗,V_∗) lies in 𝒫. Since 𝒫 is open, 𝒬_V⊂𝒫 for some V>V_∗, and since the bounds obtained are strictly better than the assumption, the assumption holds on 𝒬_V for V slightly larger than V_∗. This is a contradiction. So V_∗=∞, and u_+=∞.  
Every ingoing ray reaches Γ. For u≥u_∗ (new labels), r(u,v)≥0.9(v-u)→∞ as v→∞; for u≤u_∗, r(u,v)≥r(u_∗,v)→∞. By (E3) γ is nondecreasing in v, so ∫Ω²dv=4∫γdr=∞ on every cone. This is (i). For fixed u, (3) gives r(0,v)-r(u,v)=∫\_0^u(-ν)du'≤2v^{κ_0}u^{1-κ_0}=o(v), and v=r(0,v).

(8) *Finite variation.* Let Var_0<∞. By (2.7) and (2.6) with ρ_1=0, ρ_2=V, ∫\_0^Vω dv≤∫\_0^V(|W|/r)(0,v)dv+7.6𝔪·0.58·5.6𝔪∫\_0^Vω dv, and 7.6·0.58·5.6𝔪²≤0.004. Also ∫|θ|³dr/r≤4ε²∫|θ|dr/r≤4ε²Var_0 on C_{u_∗}. So  
**∫\_0^∞ω dv≤1.02Var_0, and J_∞:=∬\_{u≥0}(λ(-ν)|𝓔|/r²)du dv≤3.3𝔪∫\_0^∞ω dv<∞.** (2.8)  
By (2), ∫\_{C_u}|α'|dr≤1.12∫\_u^∞ω dv. This is ≤1.15Var_0, and it tends to 0 as u→∞.  
In (2.5), |ζ|≤1.15Var_0. So η(u):=sup_{v≥u}((-ν)|W̃|/r)(u,v) satisfies ∫\_0^∞η du≤1.12·1.02Var_0+3.5Var_0J_∞<∞. (2.9) ∎

## 3. Halving for data of finite variation

Fix g∈(0,1). ρ_0=10⁴, T_1, ε_3, ε_4, e_4, K_0, A, K=K_0A²(2A)^{-1/2} and δ=10⁴A^{-3/2} are as in MT section 4. "A large" now also covers finitely many further conditions, which again depend on g only. Put **δ'=δ/100** and **K_1=K+(2A)^{1/2}**.

**Decomposition.** On 𝒫 let P(u,v)=α'(1,v)/(4λ(u,v)²) and Q=α'-P. As λ(1,v)=½, Q=0 on C_1. By (E1), (E5), ∂\_u(λ²α')=-λ²νS/r². Since λ²P does not depend on u,  
d(rQ)/ds=-(1-2μ/f)rQ+S on ingoing rays, rQ=0 on C_1. (3.1)  
For a set 𝒮 of ingoing rays, dr=λdv on C_u and dr=½dv on C_1 give  
∫\_{C_u∩𝒮}|P|dr=∫\_𝒮|α'(1,v)|(2λ(u,v))^{-1}dr(1,v), and ∫\_{C_u∩𝒮}|P|dr=∫\_{C_{u_0}∩𝒮}|P|(λ(u_0,v)/λ(u,v))dr for u_0≤u. (3.2)

**(H'\_ℓ) holds at u** if m(u,r=2Aℓ)≤ℓ, and for every r≥Aℓ  
r|Q|(u,r)≤δ and ∫\_{C_u∩[r,2r]}|P|dr≤δ'.

**Proposition 13.** For A large (depending on g only) the following holds. Assume (G_g) and 𝒫={1≤u<u_+, v≥u}. Let (H'\_ℓ) hold at u_0, let r→∞ along C_{u_0}, and assume  
(α) M_i<∞ and ∫\_{u_0}^{u_+}γ(u,r=2Aℓ)du>K_0A²ℓ, or (β) hypothesis (i).  
Then there is u_1∈(u_0,u_+) such that  
(a) m(u_1,r=Aℓ)≤ℓ/2, r|Q|(u_1,r)≤δ for r≥Aℓ/2, and m(u_1,r)≤62ℓ+7δ²r for r≥2Aℓ;  
(b) μ≤130/A at all points with u_0≤u≤u_1 and r≥Aℓ/2;  
(c) r(u_0,v)^{1/2}≤r(u,v)^{1/2}+K_1ℓ^{1/2} for u_0≤u≤u_1 and v≥u; in particular r→∞ along C_u for u_0≤u≤u_1;  
(d) if v≥u_1 and r(u_0,v)≤2Aℓ, then r(u_1,v)≤10⁴ℓ.

*Proof.* Let ℓ=1 and R=2A. We follow the proof of MT Proposition 4. There the hypothesis Z≤δ enters only in Step 1 and in (2g). We state what changes.

*A sum over shells.* If r≥r_1≥A and ∫\_{C_u∩[r',2r']}|P|dr≤3δ' for all r'≥A, then (1/r)∫\_{r_1}^rr'|P|dr'≤6δ' (split [r_1,r] at r/2, r/4, …). (3.3)

*Exterior time.* t(u)=∫\_{u_0}^uγ(u',r=R)du', t_max=K_0A², as long as r=R is attained on the cones.

**Claim 1'.** As long as t≤t_max: m(u,R)≤G(u)≤4; r|Q|≤δ and ∫\_{C_u∩[r,2r]}|P|dr≤3δ' for r≥A; |ᾱ(u,R)|≤η=4δlog A; and -dr/dt≤2(r/R)^{1/2} on ingoing rays while r≥R (this is MT (4.2)).

*Initial cone.* On [A,2A], |rθ(r)|≥R|θ(R)|-∫\_r^Rr'|α'|dr'≥R|θ(R)|-δ(R-r)-Rδ'. Here δ(R-r)/r+Rδ'/r≤1.02δ. So with (x-y)\_+²≥½x²-y², 2.1≥∫\_A^{2A}θ²dr≥Aθ(R)²-1.1δ²A, and G(u_0)≤1+Aθ(R)²≤3.1+o(1).

*Bootstrap.* As in MT we work on {v≤V} and let V→∞ at the end. Assume up to some u that m(u,R)≤12, and for r≥A that r|Q|≤2δ and the shell integrals of |P| are ≤3δ' (over [r,2r]∩{v≤V}).  
(1a) On [A,2A], ∫θ²dr≤25 and |rθ(r)|≥A|θ(A)|-2δ(r-A)-6Aδ'. Here 2δ(r-A)/r+6Aδ'/r≤1.06δ. So 25≥¼Aθ(A)²-1.2δ²A and |θ(A)|≤10A^{-1/2}+2.2δ. By (1.1) and (3.3), for r≥A,  
|θ(r)|≤(A/r)|θ(A)|+2δ(1-A/r)+6δ'≤**10A^{1/2}/r+2.5δ**.  
(1b) For r≥R, m≤12+½∫\_R^rθ²≤**62+6.3δ²r**. So **μ≤124/r+13δ²** for r≥A, and f≥0.99, 1-2μ/f≥0.99.  
(1c) |S|≤1.02|θ|max(θ²,3μ)≤1.02(10A^{-1/2}+2.5δ)(372/A+39δ²)≤4000A^{-3/2}. By (3.1), d(r|Q|)/ds≤-0.99r|Q|+4000A^{-3/2}, which is <0 where r|Q|=δ=10⁴A^{-3/2}. All rays in the region start on C_{u_0} with r≥A, where r|Q|≤δ. So r|Q|≤δ.  
(1d) log(γ(u,r)/γ(u,R))≤∫\_R^r(200A/r'²+13δ²)dr'/r'≤25/A+13δ²log(r/R), which gives MT (4.2). So, while r≥R, r^{1/2} decreases by at most t_max/R^{1/2}=K. Hence for every ray and every u as considered,  
r(u_0,v)^{1/2}≤max(r(u,v)^{1/2},R^{1/2})+K. (3.4)  
On a ray in r≥A that starts at r_0=r(u_0,v), (3.4) gives r_0/r≤A⁵, so log(λ(u_0,v)/λ(u,v))=∫(μ/f)|dr'|/r'≤1.02(124/A+13δ²log(r_0/r))=o(1).  
*Shells.* Let r≥A, and let v_1<v_2 be the rays through the points r and 2r of C_u. As ∂r(u_0,v)/∂r(u,v)=λ(u_0,v)/λ(u,v)=1+o(1) between them, r(u_0,v_2)-r(u_0,v_1)≤1.01r≤1.01r(u_0,v_1). So on C_{u_0} these rays occupy at most two intervals of the form [r',2r'] with r'≥A. By (3.2) ∫\_{C_u∩[r,2r]}|P|dr≤(1+o(1))·2δ'<3δ'. (So the bound δ' in (H'\_ℓ) can get lost, also on shells with r≥Aℓ. Such shells are taken care of by the set 𝒳 in "The new scale" below.)  
(1e) Let the ray through (u,R) start at r_0∈[R,A⁴]. On C_{u_0}, |α(u_0,r_0)-α(u_0,R)|≤δlog(r_0/R)+δ'(1+log_2(r_0/R)). The change of α along the ray is estimated as in MT (1e). As log(r_0/R)≤3log A, |ᾱ(u,R)|≤3.1δlog A+o(δlog A)≤η.  
(1f) As in MT, G(u)≤G(u_0)+½t_maxη²≤4. The bootstrap is closed.

*The time t_max is reached.* In case (α) r→∞ along all cones by Lemma 2 (2), and t(u_max)=t_max for some u_max<u_+. In case (β) let [u_0,u') be the largest interval on which r=R is attained on every cone and t<t_max. Suppose u'<∞. By (3.4) and continuity r(u',v)→∞ as v→∞. So r=R is attained on C_{u'} and on C_u for u slightly larger than u', t is continuous there, and hence t(u')=t_max. If u'=∞, then by (3.4) a ray with r(u_0,v)^{1/2}>R^{1/2}+K never reaches r=R. This contradicts (i). So in both cases t(u_max)=t_max for some u_max<u_+, and Claim 1' holds on [u_0,u_max].

*Step 2.* MT (2a)–(2f) use only m(u,R)≤G≤4, |ᾱ(u,R)|≤η, and that the rays through the region 𝓡 considered there cross r=R at a time in [0,t_max]. They hold without change. (2g) becomes: r|Q|≤δ for A/2≤r≤A if t≥5A. The proof is the same, with (3.1) in place of (E5).  
*Step 3.* Besides these facts it uses (G_g), MT (4.1), (E7) and Lemma 3, but nothing about Z. So G>½ on all of [5A,t_max] is impossible.  
Let u_1 be such that 5A≤t(u_1)≤t_max and G(u_1)≤½. (a) follows from m(u_1,A)≤m(u_1,R)≤G(u_1), Claim 1', (2g) and (1b). (b) For r≥A use (1b). For A/2≤r≤A, m≤4 and μ≤16/A. (c) is (3.4). (d) By MT (2e) a ray moves inward with -dr/dt≥0.998 while ρ_0≤r≤R. As t(u_1)≥5A, a ray with r(u_0,v)≤R has reached r=ρ_0 before u_1. ∎

**The new scale.** Let u_1 be as in Proposition 13, and let 𝒳 be the set of all r≥Aℓ/2 with ∫\_{C_{u_1}∩[r,2r]}|P|dr>δ'.  
- If 𝒳=∅, then (H'\_{ℓ/2}) holds at u_1. We call this a *halving*.  
- If 𝒳≠∅ and ϱ:=sup𝒳<∞, then (H'\_{ℓ'}) holds at u_1 with **ℓ'=126ϱ/A≥63ℓ**. We call this a *set-back* with the shell [ϱ,2ϱ] on C_{u_1}. Indeed Aℓ'=126ϱ>ϱ, so the conditions on P and Q hold for r≥Aℓ'. By (a) m(u_1,2Aℓ')≤62ℓ+14δ²Aℓ'≤(62/63+14δ²A)ℓ'≤ℓ', as δ²A=10⁸A^{-2}. By continuity, ∫\_{C_{u_1}∩[ϱ,2ϱ]}|P|dr≥δ'.
- The remaining case sup𝒳=∞ does not occur in the iteration. This is shown in section 4.

## 4. The iteration ends on a regular cone

**Proposition 14.** Let Var(Ψ)<∞, let (G_g) hold and 𝒫={1≤u<u_+, v≥u}, and suppose that either (i) holds, or M_i<∞ and 𝒯(1)=∞. Then there are u_∗∈[1,u_+) and C_∗<∞ such that  
r(u,v)^{1/2}≥r(1,v)^{1/2}-C_∗ for 1≤u≤u_∗, v≥u, (4.1)  
and (2.1) holds with ε=δ. We take A so large that δ≤1/100.

*Proof. Start.* On C_1, |θ|≤(1/r)∫\_0^rr'|α'|dr'→0 as r→∞, because α'(1,·) is integrable. So μ(1,r)→0 by (1.4), and m(1,r=2Aℓ)=Aℓμ(1,2Aℓ)≤ℓ for large ℓ. Also Q=0 on C_1, and ∫\_{r≥Aℓ}|α'(1,r)|dr≤δ' for large ℓ. So (H'\_{ℓ_0}) holds at U_0:=1 for some ℓ_0.

*Iteration.* Suppose that U_0<…<U_k<u_+ and ℓ_0,…,ℓ_k have been constructed such that (H'\_{ℓ_i}) holds at U_i and U_{i+1} is obtained from U_i by Proposition 13 and "The new scale". By (c), r→∞ along C_{U_k}. Proposition 13 applies at U_k: in the first case (β) holds; in the second case (α) holds, because 𝒯(1)=∞ and Lemma 2 (3) give ∫\_{U_k}^{u_+}γ(u,r=2Aℓ_k)du=∞. It gives U_{k+1}. We must check that ϱ<∞ if there is a set-back at U_{k+1}. By (c), r(1,v)^{1/2}≤r(U_{k+1},v)^{1/2}+K_1Σ_{i≤k}ℓ_i^{1/2}, so r(1,v)≤4r(U_{k+1},v) for large v. By (E1) and μ/f≤1/g, (2λ(U_{k+1},v))^{-1}=exp∫(μ/f)|dr|/r≤4^{1/g} for these v. So by (3.2) ∫\_{C_{U_{k+1}}∩{r≥ρ}}|P|dr≤4^{1/g}∫\_ρ^∞|α'(1,r)|dr→0 as ρ→∞, and 𝒳 is bounded. So the iteration never stops. Let k_1<k_2<… be the indices for which there is a set-back at U_{k_n}, with the shell [ϱ_n,2ϱ_n], and let 𝒮_n be the set of rays through this shell. So ℓ_{k_n}=126ϱ_n/A, ϱ_n≥Aℓ_{k_n-1}/2, and ℓ_k=ℓ_{k-1}/2 for all other k≥1. In all cases ℓ_k≥ℓ_{k-1}/2.

*Rays inside stay inside.* If i<k, v≥U_k and r(U_i,v)≤2Aℓ_i, then r(U_k,v)≤10⁴ℓ_{k-1}. (4.2)  
For k=i+1 this is (d). If it holds for k, then r(U_k,v)≤2·10⁴ℓ_k≤2Aℓ_k, and (d) gives it for k+1.

*Consequences for 𝒮_n.* On 𝒮_n, r(U_{k_n},v)≥ϱ_n≥Aℓ_{k_n-1}/2>10⁴ℓ_{k_n-1}. So by (4.2), r(U_i,v)>2Aℓ_i for all v∈𝒮_n and i<k_n. (4.3)  
(1) *The sets 𝒮_n are pairwise disjoint.* For n'<n and v∈𝒮_{n'}, r(U_{k_{n'}},v)≤2ϱ_{n'}<2Aℓ_{k_{n'}}, so v∉𝒮_n.  
(2) *Lower bound for λ.* Let v∈𝒮_n. For i≤k_n-2 and U_i≤u≤U_{i+1}, r(u,v)≥r(U_{i+1},v)>2Aℓ_{i+1}≥Aℓ_i. For U_{k_n-1}≤u≤U_{k_n}, r(u,v)≥ϱ_n≥Aℓ_{k_n-1}/2. So by (b), μ≤130/A on the whole ray from C_1 to C_{U_{k_n}}, and by (E1)  
(2λ(U_{k_n},v))^{-1}≤(r(1,v)/r(U_{k_n},v))^{κ_A}≤(R_n/ϱ_n)^{κ_A}, κ_A:=150/A, R_n:=max_{v∈𝒮_n}r(1,v).  
(3) *Cost of a set-back.* By (3.2), δ'≤∫\_{C_{U_{k_n}}∩𝒮_n}|P|dr≤(R_n/ϱ_n)^{κ_A}c_n with c_n:=∫\_{𝒮_n}|α'(1,v)|dr(1,v). By (1), Σ_nc_n≤Var(Ψ).

*The scales are summable.* Put y_0=ℓ_0^{1/2}, y_n=ϱ_n^{1/2} for n≥1, Y_n=y_0+y_1+…+y_n, and x_n=y_n/Y_n∈(0,1) for n≥1. Between set-backs the scales are halved, Σ_{j≥0}2^{-j/2}<3.5, and ℓ_{k_n}^{1/2}=(126/A)^{1/2}y_n≤y_n. So  
Σ_{i<k_n}ℓ_i^{1/2}≤3.5Y_{n-1}, and by (c) R_n^{1/2}≤(2ϱ_n)^{1/2}+3.5K_1Y_{n-1}≤C_1Y_n, C_1:=3.5K_1. (4.4)  
So (R_n/ϱ_n)^{1/2}≤C_1/x_n and c_n≥δ'(x_n/C_1)^{2κ_A}. As 2κ_A≤1 and x_n≤1, x_n≤x_n^{2κ_A}. Hence  
Σ_nx_n≤C_1Var(Ψ)/δ'=:N_∗.  
*If x_n>½*, then c_n≥δ'/(2C_1). Fix 𝔐>0 with ∫\_𝔐^∞|α'(1,r)|dr<δ'/(2C_1). On 𝒮_n, r(1,v)≥r(U_{k_n},v)≥ϱ_n. So ϱ_n<𝔐, and Y_n=y_n/x_n<2𝔐^{1/2}.  
*If x_n≤½*, then Y_n=Y_{n-1}/(1-x_n)≤e^{1.4x_n}Y_{n-1}.  
Starting from the last index ≤n with x>½, or from Y_0=y_0 if there is none, we get  
Y_n≤e^{1.4N_∗}max(y_0,2𝔐^{1/2}) for all n.  
So S_∞:=Σ_{k≥0}ℓ_k^{1/2}≤3.5sup_nY_n<∞. In particular ℓ_k→0. Put C_∗=K_1S_∞.

*The limit cone.* Let u_∗=lim U_k≤u_+. By (c), r(1,v)^{1/2}≤r(u,v)^{1/2}+C_∗ for 1≤u<u_∗, v≥u. (4.5)  
*u_∗<u_+*: Suppose first that (i) holds. Choose v with r(1,v)^{1/2}>C_∗. If v<u_∗, then u=v in (4.5), where r=0, gives a contradiction. So u_∗≤v<∞=u_+. In the second case we argue as in MT Lemma 5: choose v with r(1,v)^{1/2}≥(20M_i)^{1/2}+C_∗+1. As before u_∗≤v, and r(u,v)≥20M_i for u<u_∗. If u_∗=u_+, then f(u,v)≥0.9 for all u<u_+, so Lemma 2 (3) gives γ_∞(u)≤C(-ν(u,v)), and 𝒯(1)≤Cr(1,v)<∞, a contradiction.  
By continuity (4.5) holds for u=u_∗ too. This is (4.1).  
*(2.1) at u_∗.* Let ρ>0. For large k, Aℓ_k≤ρ, so r|Q|≤δ on C_{U_k}∩{ρ≤r≤2ρ} and ∫\_{C_{U_k}∩[ρ,2ρ]}|P|dr≤δ'. C_{u_∗}⊂𝒫, and α' and λ are continuous on 𝒫. So for k→∞ we get ∫\_{C_{u_∗}∩[ρ,2ρ]}|α'|dr≤δ'+δlog 2≤δ. ∎

## 5. A finite range of u

**Lemma 15.** Let Ψ satisfy (V), let U<u_+, {1≤u≤U, v≥u}⊂𝒫, f≥g>0 there, and r(U,v)≥½r(1,v) for all large v. Then, with a constant C that depends on the solution and on U, for all 1≤u≤U:  
(1) |θ|,|ζ|≤C, C^{-1}≤λ≤½, C^{-1}≤-ν≤C, and sup_{u≤U}μ(u,v)→0 as v→∞;  
(2) ∫\_{C_u}|∂\_rα|dr≤C, ∫\_{C_u}|∂\_v log λ|dv≤C, and α(u,v)→0 as v→∞;  
(3) the integrals of |∂\_vλ∂\_uφ-∂\_uλ∂\_vφ| and |∂\_uφ∂\_vβ-∂\_vφ∂\_uβ| over {1≤u≤U, v≥u} are finite.

*Proof.* C denotes constants as in the statement. On compact subsets of 𝒫 all quantities are bounded, λ and -ν are bounded below, and θ,ζ=O(r), μ=O(r²) near Γ. Put r_0=r(1,v), and let v_b>U+1 be such that r(U,v)≥max(1,½r_0) for v≥v_b. So ½r_0≤r≤r_0 for u≤U, v≥v_b.  
*μ and a first bound for ν.* As m is nonincreasing in u, μ(u,v)≤2m(1,v)/r(u,v)≤2μ(1,v) for v≥v_b, and μ(1,v)→0 as in the start of the proof of Proposition 14. Choose v_c≥v_b with μ/f≤¼ for v≥v_c. By (E1), -ν≤Cr^{1/4} for v≥v_c. So μ(-ν)/(fr)≤C on {u≤U}.  
*θ, ζ, λ.* For V'≥U let O(u) be the oscillation of α on C_u∩{v≤V'}. By (E4), |∂\_uα|=(μ(-ν)/(fr))|θ|, and by (1.2) |θ|,|ζ|≤O(u) for v≤V'. So O(u)≤Var(Ψ)+C∫\_1^uO(u')du', and by Gronwall O(u)≤C, with C independent of V'. By (E1), log(1/(2λ))=∫\_1^u(μ(-ν)/(fr))du'≤C.  
*Variation of α.* As |S|≤C, ∂\_u(λ²α')=-λ²νS/r² gives |α'(u,v)|≤C(|α'(1,v)|+r_0^{-7/4}) for v≥v_c. So for V'≥v_c  
∫\_{C_u∩{v≥V'}}|α'|dr≤C(∫\_{r(1,V')}^∞|α'(1,r)|dr+r(1,V')^{-3/4}),  
and ∫\_{C_u}|α'|dr≤C.  
*-ν≤C.* By (E1), (1.4) and (1.1), log((-ν)(u,v)/(-ν)(u,v_b))=∫(μ/f)dr/r≤C∫μdr/r≤C(1+∫θ²dr/r)≤C(1+sup|θ|∫\_{C_u}|α'|dr)≤C. The lower bound for -ν follows by monotonicity in v.  
*∂\_v log λ.* It vanishes on C_1. By (E8), |∂\_u∂\_v log λ|≤C for v≤v_b, and ≤Cr_0^{-2} for v≥v_b. The same bounds hold for |∂\_v log λ|, and its integral over C_u is ≤C.  
*α→0.* |α(u,v)-α(1,v)|≤C/r_0 for v≥v_b, and α(1,v)→0.  
*(3).* On {v≤v_b} the integrands are bounded. For v≥v_b, ∂\_uφ=νζ/r, ∂\_vφ=λθ/r, ∂\_uλ=μλν/(fr) and ∂\_vβ=-μλζ/(fr) are O(1/r_0), and |∂\_vλ|≤Cr_0^{-2}. So the first integrand and ∂\_uφ∂\_vβ are O(r_0^{-2}). For ∂\_uβ=νβ', the mirror image of (E5) reads ∂\_rβ'=-(2μ/(fr))β'-(r²f)^{-1}ζ(ζ²-3μ). The first term on the right only decreases |β'|, so |β'|≤C for v≥v_b. Hence |∂\_vφ∂\_uβ|≤Cλ|θ|/r, and ∫\_{C_u∩{v≥v_b}}|θ|dr/r≤C by (1.1) and (2). ∎

## 6. Causal geodesics

**Lemma 16.** Suppose that 𝒫={1≤u<∞, v≥u}, that for every U the functions ζ²(-ν)/r, 1/λ and 1/(-ν) are bounded on {u≤U}, and that there are u_b,c>0 with  
|θ|,|ζ|≤1/10, μ≤1/100, λ≥c and -ν≥c for u≥u_b.  
Then every future directed causal geodesic is future complete.

*Proof.* As in MT Lemma 8, for C¹ solutions the argument applies to every solution of the geodesic equation. Let J be the angular momentum, m_0∈{0,1} (m_0=0 for null, 1 for timelike geodesics), and p=λv̇, q=-νu̇, E=p+q>0, so ṙ=p-q. The normalisation gives 4pq/f=m_0²+J²/r². The geodesic equation gives, for r>0 (code/check_finite_variation.py),  
Ė=(q²ζ²-p²θ²)/r, and for y:=rṙ  
ẏ=E²-m_0²(1-μ/2)-μJ²/(2r²)-p²θ²-q²ζ². (6.1)  
E and y are continuous also where the geodesic meets Γ (then J=0 and y=0; at a crossing u̇ and v̇ are exchanged). Both are locally Lipschitz: where r>0 their derivatives are locally bounded, because θ,ζ=O(r); y=0 where r=0; and at an accumulation point of {r=0} we have ṙ=0, so p=q and E²=4pq=m_0². So inequalities for Ė and ẏ that hold almost everywhere can be integrated.  
Suppose that a geodesic is inextendible and ends at a finite parameter value σ_∗. As long as u≤U, (log E)˙≤(ζ²/r)q≤C(U)u̇, so E, u̇ and v̇ stay bounded. If u stayed ≤U up to σ_∗, the geodesic would stay in a compact subset of the spacetime and could be continued. So **u→∞ as σ→σ_∗**, and we may assume u≥u_b on [σ_0,σ_∗).  
As E²≥4pq=f(m_0²+J²/r²), (6.1) gives  
ẏ≥(1-μ/(2f)-max(θ²,ζ²))E²-m_0²≥0.98E²-m_0². (6.2)  
This holds for almost every σ: on the set where r=0 we have y=0, and at almost every point of this set ṙ=0, p=q, E²=4pq=m_0² and ẏ=0.  
*Case 1: y is bounded above on [σ_0,σ_∗).* Then (6.2) gives ∫E²dσ<∞, so ∫E dσ<∞. As u̇≤E/c, u is bounded, a contradiction.  
*Case 2: y is not bounded above.* As ẏ≥-m_0², there is σ_1 with y≥1 on [σ_1,σ_∗). There r>0, ṙ>0, and y≤rE. So  
(log E)˙≤ζ²E/r≤0.01E²/y≤0.0103(ẏ+m_0²)/y≤0.0103((log y)˙+m_0²).  
Hence E≤Cy^{0.0103}≤C(rE)^{0.0103}, so ṙ≤E≤C(1+r)^{1/2} on [σ_1,σ_∗). So r is bounded there, then E is bounded, and u is bounded, a contradiction. ∎

## 7. Proof of Theorem E

**(a)** Completeness implies (i) (MT section 1), and (i) implies (G_{g_∗}) (Lemma 1). Under (i), 𝒫={1≤u<∞, v≥u}. Proposition 14 gives u_∗<∞ with (4.1) and (2.1), ε=δ. By (4.1), r(u_∗,v)/r(1,v)→1 as v→∞. So **Lemma 15 applies with U=u_∗**, and Var_0=∫\_{C_{u_∗}}|∂\_rα|dr<∞. **Proposition 12 applies at C_{u_∗}, including the part on finite variation.** For every U>u_∗ the last assertion of its first part gives r(U,v)/r(1,v)→1, so Lemma 15 applies with any U.

*(0.1).* ∫\_{C_u}|∂\_rα|dr→0 by Proposition 12. By Lemma 15 (2), α(u,v)→0 as v→∞, so sup_{C_u}|α|≤∫\_{C_u}|∂\_rα|dr→0. φ is a mean of values of α, and ∂\_v(rφ)=λα with λ≤½. So sup_{C_u}(|φ|+|∂\_v(rφ)|)→0.  
From here on u, v are the labels of section 0 (λ(1,v)=½). The functions Y and the numbers J_∞, ∫η du from section 2 (with C_{u_∗} as base cone) do not depend on the labels, so (2.8) and (2.9) can be used. Let ξ(v)=sup_{u_∗≤u≤v}λ|X|/r (u,v). By (N4), where |2λν𝓔/(fr²)|≤2.03λ(-ν)|𝓔|/r², and by Lemma 15 (2),  
∫\_{u_∗}^∞ξ dv≤∫\_{C_{u_∗}}(|∂\_v log λ|dv+θ²dr/r)+2.03J_∞<∞. (7.1)  
So for u≥u_∗, ∫\_{C_u}|∂\_v log λ|dv≤∫\_u^∞ξ dv+∫\_{C_u}θ²dr/r→0, since ∫θ²dr/r≤(∫\_{C_u}|∂\_rα|dr)² by (1.1), (1.2). Finally ∂\_v²(rφ)=∂\_v(λα)=λ²∂\_rα+αλ∂\_v log λ, so ∫\_{C_u}|∂\_v²(rφ)|dv→0.

*LO Def. 3.12.* (1) λ≥0.99λ(u_∗,v)≥c for u≥u_∗, and λ≥c for u≤u_∗, by Proposition 12 and Lemma 15 (1). So sup λ_Γ^{-1}<∞.  
(2), (3): by Lemma 15 (3) only {u≥u_∗} matters. There |θ| and |ζ| are bounded, λ≤½, and by (N5)  
∬|∂\_vλ∂\_uφ-∂\_uλ∂\_vφ|du dv≤½∫\_{u_∗}^∞ξ(v)Y(v)dv+C∬(λ(-ν)|𝓔|/r²)du dv≤C∫ξ dv+CJ_∞<∞,  
because Y≤5.6𝔪 by (5) in section 2; and  
∬|∂\_uφ∂\_vβ-∂\_vφ∂\_uβ|du dv≤∫η(u)(∫\_{C_u}|θ|dr/r)du+C∬(λ(-ν)|𝓔|/r²)du dv≤C∫η du+CJ_∞<∞  
by (1.1) and (2.9). So neither (2) nor (3) holds.

*The mass.* Let M_i<∞. On every cone C_u, ∂\_r(rφ²)=α²-θ², so ∫\_0^rθ²dr'≤∫\_0^rα²dr'. Fix u_1≥u_∗ so large that ε_1:=∫\_{C_{u_1}}|∂\_rα|dr≤1/100. This is possible by (0.1). ∫\_{C_{u_1}}θ²dr≤2M_i/g<∞, and φ(u_1,r)=-∫\_r^∞θdr'/r', because φ→0. So φ∈L²(dr) by Hardy's inequality, and α=θ+φ∈L²(dr) on C_{u_1}. We apply Proposition 12 at C_{u_1} with ε=ε_1. For u≥u_1, by (E4), |θ|≤3ε_1 and μ≤2M_i/r,  
|α(u,v)-α(u_1,v)|≤3ε_1∫\_{u_1}^u(μ/(fr))(-ν)du'≤C min(ε_1³,ε_1M_i/r(u,v)).  
As λ is nonincreasing in u, it follows that  
2M(u)≤∫\_{C_u}α²dr≤2∫\_{C_{u_1}∩{v≥u}}α²dr+C∫\_0^∞min(ε_1³,ε_1M_i/r)²dr≤o(1)+Cε_1⁴M_i as u→∞.  
Since ε_1→0 as u_1→∞, M(u)→0.

*Geodesics.* By Lemma 15 (1) for each U, by ζ=O(r) near Γ, by (1.2) and by the bounds of Proposition 12 for u≥u_∗, the hypotheses of Lemma 16 hold; note that -ν≥λ_Γ≥c. So the development is future causally geodesically complete. This proves (a).

**(b)** By Lemma 2 (1), 𝒫={1≤u<u_+, v≥u}. If 𝒯(1)=∞, Proposition 14 gives u_∗, and Proposition 12 gives u_+=∞ and (i). So (a) applies, and (S) holds. If 𝒯(1)<∞, then (N) holds by MT section 6.4, which uses only (G_g), M_i<∞, Lemma 2 and local arguments, but no decay rate. The two cases exclude each other, since u_+=∞ in the first one and u_+<∞ in the second one. ∎

## 8. Proof of Theorem F

Let Ψ_j→Ψ in C¹ on compact sets, let M̄:=sup_jM_i(Ψ_j)<∞ and T(R):=sup_j∫\_R^∞|∂\_rα_j(1,r)|dr→0 as R→∞, and φ_j(1,r)→0 as r→∞ for every j. Then |α_j(1,R)|≤T(R), so |α(1,R)|≤T(R)→0, and by Fatou Ψ satisfies (V) and M_i(Ψ)≤M̄. Also sup_jVar(Ψ_j)<∞.

(a) *If every Ψ_j satisfies (i), then Ψ satisfies (G_{g_∗}).* The proof of MT Proposition 9 (a) applies without change.  
(b) *If Ψ is of type (S), then Ψ_j is of type (S) for all large j.*

*Proof of (b).* By (0.1) we can fix u_1 with ∫\_{C_{u_1}}|∂\_rα|dr≤1/400 for Ψ. Ψ satisfies (G_{g_∗}), and Lemma 15 applies to Ψ with U=u_1 (section 7). Let C denote constants that depend on Ψ, u_1, M̄, T, but not on V below and not on j. Let V>u_1+1 with r(u_1,V)≥16M̄+4 for Ψ. 𝒬(u_1,V) is a compact subset of 𝒫(Ψ). By Proposition A (3), for j≥j(V) it lies in 𝒫(Ψ_j), and there f_j≥g_∗/2, r_j(u_1,V)≥8M̄+2, |ζ_j(u,V)|≤C for u≤u_1, and γ_j(u,v_a)≤C for u≤u_1, v_a:=u_1+1.  
On 𝒫(Ψ_j)∩{u≤u_1, v≥V} we have r_j≥8M̄+2, so f_j≥¾. By Lemma 2 (1), (2), {1≤u≤u_1, v≥u}⊂𝒫(Ψ_j), and r_j→∞ along these cones. The proof of Lemma 2 (2) gives γ_j≤C for u≤u_1, v≥v_a. For u≤u_1, v≥V we get, with constants independent of j and V:  
- log(1/(2λ_j))=∫(μ_j/f_j)|dr|/r≤∫\_{8M̄}^∞(8M̄/3)r^{-2}dr≤⅓ (if M̄>0; otherwise φ_j=0);  
- by (E4) and ∫θ_j²dr≤2M̄/¾ on {r≥8M̄+2}, |ζ_j(u,v)|≤|ζ_j(u,V)|+∫|θ_j|dr/r≤C;  
- by (E6), |λ_jθ_j|(u,v)≤½|θ_j(1,v)|+∫\_1^u(λ_j(-ν_j)|ζ_j|/r_j)du'≤C;  
- so |S_j|≤C, and ∂\_u(λ²α')=-λ²νS/r² gives |∂\_rα_j|(u_1,v)≤C(|∂\_rα_j(1,v)|+r_j(u_1,v)^{-2}).  

Hence ∫\_{C_{u_1}∩{v≥V}}|∂\_rα_j|dr≤C(T(r(1,V))+1/r(u_1,V)). Choose V such that this is ≤1/400. On C_{u_1}∩{v≤V}, ∂\_rα_j→∂\_rα uniformly, so for j large the integral over C_{u_1} is at most 1/100. By Proposition 12 with u_∗=u_1, Ψ_j satisfies (i), hence (G_{g_∗}) by Lemma 1. In case (N) (i) is false, so by Theorem E (b) Ψ_j is of type (S). ∎

*Proof of Theorem F.* As for MT Theorem B: Ψ_{τ_∗} is a limit of data with complete developments, so it satisfies (G_{g_∗}) by (a) and is of type (S) or (N) by Theorem E (b). If it were of type (S), then by (b) all Ψ_τ with τ near τ_∗ would have complete developments, which contradicts the definition of τ_∗. ∎

## 9. Infinite variation, finite mass

*Proof of Proposition 17.* Let χ∈C_c^∞((0,1)), χ≥0, χ≢0, and for ε'>0  
α(1,r)=ε'Σ_{k≥1}χ(2^k(r-2^k)).  
The k-th bump lies in I_k=[2^k,2^k+2^{-k}]. These data are smooth, ∫α dr<∞, so φ(1,r)=O(1/r), and M_i≤½∫θ²dr≤∫(α²+φ²)dr<∞. An interval [ρ,2ρ] meets at most two of the I_k. So (2.1) holds on C_1 with ε=2ε'∫|χ'|dx, and Proposition 12 applies with u_∗=1 if ε' is small. In particular (i) holds. (Var(Ψ)=∞.)

*Geodesics.* By Proposition 12 and (E4), α changes along ingoing rays by at most 3ε·31ε². So by (1.2) |ζ|≤ε'‖χ‖\_∞+200ε³. Moreover |θ|≤3ε, μ≤9ε², λ≥0.99/2, -ν≥λ_Γ. On {u≤U}, -ν≤γ is bounded for r≥1 by Lemma 2 (2), because f≥0.99 and M_i<∞, and ζ=O(r) near Γ. So Lemma 16 applies if ε' is small.

*LO's third integral diverges.* We use the labels of the proof of Proposition 12, so v=r on C_1, and put a(v)=α(0,v). C denotes constants that depend on χ only. Note 𝔪≤1.1ε and ε≤Cε'. Let T_k={u≤v, u,v∈I_k}. On T_k, v≤2u, so |ζ|≤1.12𝔪≤Cε', 0.99≤-ν≤1.02, 1-Cε'²≤λ≤1 and (1-Cε'²)(v-u)≤r≤v-u.  
(1) By (N1) and (6) in section 2, λ²W/r(u,v)=a'(v)+e(u,v) with ∫\_{I_k}sup_{0≤u≤v}|e(u,v)|dv≤∫\_{I_k}|θ(0,v)|³dv/v+7.6𝔪J_{I_k}≤Cε'³.  
(2) On Γ, |ν²W̃/r|=λ²|α'|=|λ²W/r|. So by (N3), ν²|W̃|/r(u,v)≥|a'(u)|-ẽ(u) on T_k with ẽ(u)=|e(u,u)|+Cε'∫\_{I_k∩{v≥u}}(λ(-ν)|𝓔|/r²)dv, and ∫\_{I_k}ẽ du≤Cε'³+Cε'J_{I_k}≤Cε'³.  
(3) By (1.1), rθ(u,v)=∫\_u^vr(u,v')λα'dv' with λα'=λ^{-1}(a'(v')+e)+λθ³/r. As r(u,v')/λ=(1+O(ε'²))(v'-u) and ∫\_{I_k}|a'|dv≤ε,  
rθ(u,v)=∫\_u^v(v'-u)a'(v')dv'+O(ε'³)(v-u)=(v-u)[a(v)-ā(u,v)]+O(ε'³)(v-u), ā(u,v):=(v-u)^{-1}∫\_u^va dv'.  
So |θ(u,v)-(a(v)-ā(u,v))|≤Cε'³ on T_k.  
(4) Let x_2 be the first point where χ attains its maximum. For x<x_2 the mean of χ over [x,x_2] is less than χ(x_2). Choose x_1<x_2 with χ'(x_1)≠0. By continuity there are c_0,h>0 such that the intervals I'=[x_1-h,x_1+h] and I''=[x_2-h,x_2+h] in (0,1) have distance ≥c_0, ∫\_{I'}|χ'|dx≥c_0, and χ(z)-mean_{[x,z]}χ≥c_0 for x∈I', z∈I''. Let D_k⊂T_k be the set of (u,v) with 2^k(u-2^k)∈I', 2^k(v-2^k)∈I''. On D_k, |θ|≥c_0ε'-Cε'³≥½c_0ε' for ε' small, and r≤2^{-k}. So by (2)  
∬\_{D_k}(λ(-ν)/r²)|θW̃|du dv=∬\_{D_k}(λ/(-ν))(|θ|/r)(ν²|W̃|/r)du dv≥0.9·½c_0ε'·2^k·(2h2^{-k})·(c_0ε'-Cε'³)≥c_1ε'²,  
with c_1>0 independent of k and ε'.  
(5) ∬\_{T_k}(λ(-ν)/r²)ζ²|𝓔|/f du dv≤Cε'²J_{I_k}≤Cε'⁴.  
By (N5), ∬\_{T_k}|∂\_uφ∂\_vβ-∂\_vφ∂\_uβ|du dv≥c_1ε'²-Cε'⁴≥½c_1ε'² for all k, if ε' is small. This integral does not depend on the labels, and the T_k are disjoint. So the integral (3) of LO Def. 3.12 is infinite. ∎

(To leading order in ε' the integral over T_k is c(χ)ε'², whatever the width of the bump, with c(χ)=∬\_{0<x<z<1}|χ(z)-mean_{[x,z]}χ||χ'(x)|(z-x)^{-1}dxdz. code/evolve_small_variation.py computes the integral on numerical evolutions of five bumps of width 1. For the bump used there c(χ)=0.8805, and the evolution with N=4000 rays gives 0.880 to 0.881 for each of the five; its error is about 0.3 %.)

## 10. Remarks

1. *Relation to LO Theorem 3.14.* For C¹ data, Theorem E (a) shows that the first alternative of the dichotomy, blow-up at infinity, never occurs. The second one contains M_f=0. This needs M_i<∞, which is not among the hypotheses of LO Theorem 3.14: if M_i=∞ then M(u)=∞ for all u, because -ν and ζ are bounded on {u≤U} (Lemma 15), so ∂\_um is bounded there. An example is α(1,r)=a_0/log(e+r) with 0<a_0≤1/100: Proposition 12 gives (i), the solution does not blow up at infinity by Theorem E, and M(u)=∞ for all u. So neither of the two alternatives of LO Theorem 3.14, as it is printed, holds for this example. (LO evidently have M_i<∞ in mind: their proof uses a bound for m in terms of the data. Their decay theorems are about asymptotically flat data, for which M_i<∞ by LO Lemma 4.5, so these theorems are not affected.) In the last display of LO's proof (arXiv version) a factor r seems to be missing: their equation for ∂\_vm contains r². With it the argument gives sup_{C_u}2m/r→0, and M(u)→0 for M_i<∞ follows from "The mass" in section 7.
2. *What decides.* For M_i<∞ and φ→0, finite total variation excludes blow-up at infinity, and finite mass alone does not (Proposition 17). The solutions of Proposition 17 are not relevant for critical phenomena in any topology that controls sup_ρ∫\_ρ^{2ρ}|∂\_rα(1,r)|dr: by Proposition 12 all data near them have developments with (i).
3. *Credit.* The null structure is LO's. Global existence for data of small total variation is due to Christodoulou (1993, as quoted in LO). Proposition 12 asks for smallness only on each dyadic shell. LOY Theorem 1.1 is also about data that may have infinite total variation; its hypotheses are of a different kind (|Φ|+|Φ'|≤ε and ∫\_u^v|Φ|≤ε(v-u)^{1-σ}), and they exclude the narrow bumps of Proposition 17. The halving argument, the gap bound (ACH) and section 6.4 are taken from MT.
4. *Not covered.* The case M_i=∞ beyond Theorem E (a), that is, solutions with a gap that do not satisfy (i), and critical solutions of families with unbounded mass. Data of bounded variation that are not C¹: solutions with (i) are treated in supplement_bv.md, solutions with a mere gap and families of such data are not covered. Cauchy data under conditions weaker than (C) of MT section 8.
5. *Numerical test (not part of the proof).* code/check_log_tail.py evolves α(1,r)=a_1·(bump)+b_1/log(e+r) with b_1=0.1, 0.5, 1. These data have finite variation and infinite mass. The amplitude a_1 goes up to the largest value below collapse (found by bisection). The solutions are followed up to ∫\_1^u(-ν_Γ)du' of order 10⁴. For large a_1 the variation of α on C_u can first increase, at the threshold by up to 38 %. After this strong-field phase it decreases, and at late times it agrees with the variation of the data on the remaining rays up to 0.04 %. 2λ on Γ returns to 1. The partial sums of LO's integrals (2), (3), computed from (N5) and also as areas, level off. This is consistent with Theorem E.
