# PC-004539 — Is there a finite-temperature trajectory critical point in thermal elastoplastic glass models?

**Claim type: partial result.**

## 0. Summary

**Setting.** The undriven scalar and tensorial elastoplastic models of arXiv:2305.00219 (§1) live on a periodic L×L lattice with N = L² sites. Units: τ₀ = 1 and yield stress σ_Y = 1; log is the natural logarithm. K is the number of rearrangements (yield events) in the observation time t. Histories get the weight e^{−sK}. ψ(s,T) = lim (1/(Nt)) log⟨e^{−sK}⟩ is the generating function and k(s,T) = −∂ψ/∂s the activity per site. r₀ = e^{−1/T} is the smallest yield rate, that of a site at zero stress.

**Question.** Does the (T,s) plane contain a line of first-order coexistence of active and inactive histories that ends at a critical point at a finite temperature T_c, as in softened kinetically constrained models (KCMs, arXiv:1003.3161)?

**Answer.** We find no critical point at finite temperature. The evidence is that the line continues to all T. It consists of statements of different strength:

1. **Proved: there is a singularity at every temperature.** For every T > 0 there is a finite s*(T) such that the scalar model is exactly frozen for s > s*(T), with k = 0 and ψ = −r₀, and active for s < s*(T), with k > 0. (The limits are taken in the order t → ∞, then N → ∞; for the other order see §2.) s*(T) is a continuous function of T. So no path in the (T,s) plane leads from active to inactive histories without crossing this line. (Tensorial model: proved at every finite N; for N → ∞ only if the stress released in one event is capped.)
2. **Numerical: k jumps at s*(T).** At every temperature studied (scalar model: T = 0.05 to 10 and T → ∞; tensorial model: T = 0.1 to 2 and T → ∞) k goes to a finite value for s → s*(T) from below and is 0 above. In the scalar model no decrease of this jump with L is seen. The same holds within the errors (about 5 %) for the tensorial model between L = 8 and 16 (at T = 0.15 k falls by 6 %; L = 24: less accurate runs at T ≥ 0.5; §6.3). The largest sizes are L = 16 for T ≤ 0.13, 24 for T = 0.15, 48 for T = 0.2–1, 2, 5 and ∞ (64 at T = 0.2 and 0.3), and 32 otherwise (scalar), and L = 24 (tensorial; 32 at T = 0.3, 16 for T ≤ 0.15). A slow decrease is not excluded, and the sizes are too small for active and quiet regions to separate in space. That rare bursts or isolated active droplets do not close the jump for N → ∞ rests on scaling arguments, not on data (§5.5). The jump is *proved* only in two limiting cases: for a mean-field version of the scalar model at every T, and for the two-dimensional scalar model at fixed L and T → 0.
3. **Not excluded by proof: the first-order line ends, the singularity does not.** In two dimensions, for N → ∞, the jump at s*(T) could disappear above some temperature, and freezing would be continuous there. The first-order line would then end in one of two ways: on s*(T), if the jump shrinks to zero; or at a critical point *inside the active phase*, if the active state is overtaken while its activity is still finite. A variant with another barrier exponent shows the second case in its mean-field version (§5.10). For the model itself we see no sign of either.

**Conjecture** (N → ∞, both models). For every T ∈ (0,∞) the transition at s*(T) is first order, k(s*⁻,T) > 0, and ψ(·,T) has no other singularity. The line starts at (T,s) = (0,0), where s* ≃ r₀/k(0), and continues to T → ∞ as s* = log T+O(1).

**What the answer depends on.** In these models the yield rate depends on the distance to the *nearer* of two yield thresholds, r(σ) = exp(−(1−|σ|)₊^{3/2}/T). It therefore has a cusp at zero stress, r−r₀ ∝ |σ|, and exact freezing (statement 1) needs this cusp. If the rates of the two yield directions are added, r is smooth at σ = 0, the inactive histories keep a small activity (for T < 1.44, §3.4), and the first-order line *does* end at a critical point, as in softened KCMs: at T_c between 0.27 and 0.28 in the mean-field version, between T = 0.3 and 0.4 on a lattice with L = 16 (§3.4, §5.10). So the absence of an end point is a property of the models as posed in arXiv:2305.00219, not of every elastoplastic model. The inactive phase is the stress-free state, in which every barrier is maximal; it is not a glass with frozen-in stresses.

**The line in numbers** (`code/summary_table.py`; T ≤ 0.05: s* = r₀/k(0), §5.1; at T = 0.015 and 0.02 the scalar values of s* are upper values, because k(0) still grows from L = 32 to 64 (§5.1); T = 0.1: integral (5.1) at L = 16; T ≥ 0.15: t_obs = ∞, N → ∞ by extrapolation in 1/N unless a size is given; k: mean of the two largest sizes; errors: §5.1, §6.3; tensorial model at T ≥ 0.5: corrected values of §6.3, means of L = 12 and 16):

| T | scalar: s*(T) | k(s*⁻)/k(0) | T·k(s*⁻)/r₀ | tensorial: s*(T) | k(s*⁻)/k(0) | T·k(s*⁻)/r₀ |
|---|---|---|---|---|---|---|
| 0.015 | 5.1·10⁻²⁵ | ≈ 1 |   | 1.9·10⁻¹⁷ | ≈ 1 |   |
| 0.02 | 6.9·10⁻¹⁹ | ≈ 1 |   | 2.9·10⁻¹³ | ≈ 1 |   |
| 0.03 | 9.5·10⁻¹³ | ≈ 1 |   | 4.4·10⁻⁹ | ≈ 1 |   |
| 0.05 | 8.3·10⁻⁸ | ≈ 1 |   | 8.8·10⁻⁶ | ≈ 1 |   |
| 0.1 | 4.2·10⁻⁴ | 0.94 | 229 | 0.0023(1) (L = 16) | 0.83 | 40 |
| 0.15 | 0.0066(2) | 0.86 | 20.7 | 0.0174(3) | 0.56 | 6.29 |
| 0.2 | 0.0274(1) | 0.73 | 6.16 | 0.0533(2) | 0.48 | 2.59 |
| 0.3 | 0.1164(2) | 0.45 | 1.58 | 0.1651(9) | 0.39 | 1.1 |
| 0.5 | 0.3588(1) | 0.30 | 0.64 | 0.4167(16) | 0.33 | 0.63 |
| 0.7 | 0.5818(3) | 0.25 | 0.48 |   |   |   |
| 1 | 0.8557(2) | 0.19 | 0.38 | 0.9077(14) | 0.21 | 0.42 |
| 1.3 | 1.0751(3) | 0.15 | 0.34 |   |   |   |
| 1.6 | 1.2566(4) | 0.13 | 0.33 |   |   |   |
| 2 | 1.4572(3) | 0.10 | 0.29 | 1.4983(26) | 0.13 | 0.36 |
| 3 | 1.8336(4) | 0.073 | 0.28 |   |   |   |
| 5 | 2.3213(4) | 0.045 | 0.26 |   |   |   |
| 10 | 2.9974(8) | 0.023 | 0.25 |   |   |   |
| → ∞ | log T+0.679(1) | → 0 | 0.24 | log T+0.707(2) | → 0 | 0.30 |

The columns with k have a systematic error of about 10 % (§5.1, §6.3). The jump is large at low T. In units of the unbiased activity k(0) it vanishes for T → ∞ like 0.24/T (scalar), because the activity next to the transition has the scale r₀/T. In units of this scale it tends to a finite limit.

![Figure 1](figures/fig1_phase_diagram.png)

*Figure 1. The transition line s*(T); symbols: values of the table, on the right also the low-temperature runs of §5.1 (L = 16). Left: linear scale. Right: low temperatures, including the range T = 0.015–0.05 of arXiv:2305.00219, where the unbiased dynamics (s = 0) is extremely close to the line.*

**Status of the statements**

| Statement | Status | Where |
|---|---|---|
| Exact freezing for s > s*(T), bounds on s*(T), continuity of the line. Scalar: uniformly in N. Tensorial: for every finite N, uniformly in N with a cap. | proved (kernel constants evaluated in double precision; error bounds for L ≥ 257 from sampled maxima) | §3.1 (Theorem 1, Corollary 2), §6.2 (Theorem 3, Proposition 3′) |
| k jumps at s*_N(T) for fixed L ≥ 6 and 0 < T < T₀(L) (scalar). T₀(L) is extremely small and tends to 0 for L → ∞. | proved (kernel constants as in the first row) | §3.5 (Theorem 6) |
| First-order transition at s*(T) for every T ∈ (0,∞) in a mean-field version (independent kicks, discrete time, bounded stress; N → ∞ before t → ∞). | proved; two inequalities certified with interval arithmetic (python-flint) | §5.9 (Theorem 5) |
| k jumps at s*(T) at every T studied, t_obs = ∞. Scalar L ≤ 48 (64 at T = 0.2 and 0.3), tensorial L ≤ 24 (32 at T = 0.3). | numerical | §5.1, §6.3 |
| The main competitor that could close the jump are histories in which all stresses stay close to zero. They can sustain activity only up to s_loc(T) = log T+c_loc, with c_loc independent of T, and s_loc(T) < s*(T) at every T ∈ (0,∞] (scalar). The distance s*−s_loc is smallest at T = ∞ and grows there with L, from 0.085 (L = 6) to 0.139 (L = 32). Two other mechanisms, rare bursts and isolated active droplets, are excluded by scaling arguments only. | exact inequalities plus simulated numbers | §5.5 |
| Finite t_obs: at long times the law of K has two peaks at all five T studied (0.3–5; L = 6, 8, 12). At fixed t_obs they merge at some temperature, which for N → ∞ is expected to be a critical point of the ensemble at fixed t_obs. It moves up when r₀t_obs grows. | numerical for T ≤ 5; that it moves up without limit is a scaling argument | §5.3 |
| No further singularity for s < s*(T). | numerical, on a grid of s | §5.2, §5.6 |
| Our methods find the end of a first-order line where there is one: models with a rounded cusp and with both yield directions (mean-field version and lattice), and with a different barrier exponent (mean-field version; on the lattice only the change from a jump to continuous freezing is seen). | numerical | §5.10 |

**How to read this text.** Main line: §2, 3.1, 3.4, 4.1, 4.2 (first three points), 5.1, 5.5, 5.8 (to the end of "Result"), 5.10, 6.3, 8. Proofs are in Appendices A–D, numerical details in Appendix E, and a list "table or figure → program → data" in Appendix F. "Reviewer 1" to "Reviewer 18" (and "Reviewer 15b") are internal checks: runs of an AI agent of the same model as the author, with a fresh context (not independent reviewers), that got only the written files and looked for errors, in part with own programs (reports not included). Only AI agents have checked these proofs; no human has read them.

Further notation: x_i = 1−|σ_i|, x₊ = max(x,0), m(x) = min(|x|,1). Three letters have more than one meaning. e^{…} is the exponential function; e alone is the distance to the transition, e = T(ψ/r₀+1), from §4.1 on. α is the barrier exponent in §1.1, α_Ψ the on-site element of the kernel, and α without index the exponent of the guide from §4.2 on. κ is a constant or variable defined where it is used.

## 1. Models (copied from the sources)

### 1.1 Scalar model (arXiv:2305.00219, Appendix A.1; same model as "EPM-Q" of arXiv:2209.08861)

State: one stress σ_i per site of an L×L periodic lattice, zero total stress.

* Rates. A site with |σ_i| ≥ σ_Y = 1 yields at rate 1/τ₀; a site with |σ_i| < 1 yields at rate e^{−E/T}/τ₀, E = (σ_Y−|σ_i|)^α = x_i^{3/2} (α = 3/2). So r(σ) = exp(−(1−|σ|)₊^{3/2}/T).
* Local stress drop (text above Eq. (A1)): σ_i → σ_i − δσ_i, δσ_i = (z+|σ_i|−σ_Y) sgn(σ_i), z > 0 with density e^{−z/z₀}/z₀, z₀ = 1. For σ_i = 0 we take sgn(0) = ±1 with probability ½ each. (With sgn(0) = 0 an event would do nothing and σ ≡ 0 would be a trap.)
* Redistribution, **Eq. (A1)**: σ_j → σ_j + G^{Ψ_i}_{r_ji} δσ_i for all j ≠ i, with Ψ_i uniform in [0,π/2) at every event. (The source writes ψ for the orientation angle. We write Ψ, because ψ is the generating function.)
* "Numerical implementation of G^Ψ_r is described in Ref. [Ozawa–Biroli]". That reference (arXiv:2209.08861, Supplementary Information) defines
  Ĝ^Ψ_q = −4(1−cos q_x^Ψ)(1−cos q_y^Ψ)/(2−cos q_x^Ψ−cos q_y^Ψ)², Ĝ_0 = 0, with q^Ψ the wave vector rotated by Ψ, evaluated on a 2L×2L fine grid and averaged over the 4 fine sites of a cell.
  Because the lattice wave vectors are rotated *before* the Laplacian correction is applied, G^Ψ is not exactly of the form cos4Ψ·A+sin4Ψ·B; we tabulate the exact kernel on 64 values of Ψ (16 and 256 values give the same results, §5).

**Which kernel normalisation?** The text leaves the on-site element ambiguous. Three readings were tested against the published τ_α(T) (§1.3):
(a) `OBc`: fine-grid kernel with G_fine(0) = −1 and a unit source on each of the 4 fine sites of a cell, applied to *all* sites including the yielding one. On-site element G^Ψ_0 = −α_Ψ with α_Ψ ∈ [0.858,1.012] (L = 64); every row sums to zero, so the total stress is exactly conserved. **Adopted: it reproduces the published data. All statements about "the scalar model" below refer to this reading.**
(b) `OB`: same off-site values, on-site element forced to −1 (the literal reading of "σ_i → σ_i−δσ_i"; total stress not conserved): fails. The ratio of τ_α to the published value falls from 0.86 at T = 0.1 to 0.33 at T = 0.013.
(c) `sym`: kernel rescaled so that G^Ψ_0 = −1 and total stress is conserved: fails. The same ratio falls from 0.61 to 0.020 (`code/validate_tau.py`, `data/validate_tau.json`).
The off-site coupling of (a), ½Σ_{j≠0}⟨G²⟩ = 0.11014, equals the value α = 0.110138 quoted in a comment of the LaTeX source of arXiv:2209.08861. Reviewer 1 confirmed the ranking of (a), (b), (c) with a separately written program.

**Clock.** The sources use random-sequential Monte Carlo (N attempts per τ₀, accepted with probability r); we use Poisson clocks. One attempt is the operator 1+𝓛_s/N, with 𝓛_s the tilted generator, so ψ_MC = log(1+ψ) and s*(T) is the same.

### 1.2 Tensorial model (arXiv:2305.00219, Appendix A.2)

State: (σ̃_xx,σ̃_xy)_i and an angle θ_{Y,i}. Yield surface: two parallel lines at angle θ_Y to the σ̃_xx axis, at distance σ_Y = 1 from the origin; x_i = distance to the nearest line. Rates as in 1.1 with E = x^{3/2}.
Stress drops, **Eqs. (A2)–(A3)**: δσ̃_xx = −(z−x) sinθ_Y sgn(σ̃_xx), δσ̃_xy = −(z−x) cosθ_Y sgn(σ̃_xy), z ~ Exp(1). After each event θ_Y is redrawn uniformly in [0,2π).
Propagator, **Eqs. (A4)–(A6)**: Ĝ_xx,xx = −(q_x²−q_y²)²/q⁴, Ĝ_xy,xy = −4q_x²q_y²/q⁴, Ĝ_xx,xy = Ĝ_xy,xx = −2q_xq_y(q_x²−q_y²)/q⁴, with q_α² = 2−2cos(2πn_α/L) and "q_xq_y = 2 sin(2πn_x/L) sin(2πn_y/L)". (See §6 for how the misprints are resolved.)

The question itself is posed in the Conclusion of 2305.00219: "It would also be interesting to study whether such a critical point exists in elastoplastic models."

### 1.3 Validation at s = 0

`code/validate_s0.py` (L = 64, 16 chains × 20 origins, 12 s; data `data/validate_s0.json`): τ_α from persistence = 1/2, against Fig. 1(b) of arXiv:2209.08861 (digitised from the vector figure).

| T | τ_α (this work) | published | ratio |
|---|---|---|---|
| 0.100 | 8.572(41) | 8.713 | 0.984(5) |
| 0.060 | 28.34(28) | 28.91 | 0.980(10) |
| 0.040 | 114.5(1.6) | 114.3 | 1.002(14) |
| 0.030 | 422.9(7.4) | 427.7 | 0.989(17) |
| 0.025 | 1209(33) | 1225 | 0.987(27) |
| 0.020 | 6142(237) | 5776 | 1.063(41) |
| 0.018 | 1.361(52)e4 | 1.448e4 | 0.940(36) |
| 0.015 | 8.26(45)e4 | 8.428e4 | 0.980(54) |
| 0.013 | 4.87(30)e5 | 4.413e5 | 1.103(68) |

Without elasticity (off-site G = 0) a one-dimensional quadrature (`code/validate_no_elasticity.py`) reproduces the published squares of the same figure within 1 % at 8 temperatures, which checks the local rule separately.

## 2. Biased ensemble and what has to be decided

K_t = number of events in [0,t]. The event at site j maps σ → σ+δ g_j^Ψ, where (g_j^Ψ)_m = G^Ψ_{m−j} (on-site element −α_Ψ, kernel reading (a) of §1.1), δ = (z+|σ_j|−1) sgn σ_j, z ~ Exp(1), and Ψ is uniform on [0,π/2). Ψ is a *continuous* random variable, as in the model definition (the simulations use 64 values, see the remark at the end of §3.3). For an initial configuration σ⁰ with Σσ⁰_i = 0,

 ψ_N(s,T) = limsup_{t→∞} (1/(Nt)) log E_{σ⁰}[e^{−sK_t}],  ψ = limsup_{N→∞} ψ_N,  k = −∂ψ/∂s,  χ_s = −∂k/∂s = lim Var_s(K_t)/(Nt).

There is no restriction on the trajectories. ψ_N is a limsup and could depend on σ⁰ for s < s*_N; all statements below hold for each admissible σ⁰. ψ_N is convex and non-increasing in s. Put r₀ = e^{−1/T} (the smallest rate; it is attained only at σ_i = 0).

* **(F1)** ψ_N(s) ≥ −r₀ for every σ⁰ and all s (for s < 0 this is trivial because ψ_N ≥ 0 there; let s ≥ 0). Uniform version: let Σ(σ⁰_i)² ≤ NS₀² with S₀ ≥ 1, and 0 < ε < 1. There are t₁, h < ∞, depending on ε, S₀, T, but not on N, such that for t ≥ t₁
  E_{σ⁰}[e^{−sK_t}; Σσ_i(t)² ≤ 4Nε²] ≥ exp{−N(r₀+3ε/T)(t−t₁)−N(2h+3st₁)−2}.  (2.1)
 *Proof.* Let Φ = Σσ_i² and let ℚ be the process on [0,t₁] in which every site yields at rate 1 with δ = σ_j+εu, u uniform on [−1,1], and Ψ uniform. Under ℚ, d⟨Φ⟩/dt = −2⟨α⟩Φ+⟨|g|²⟩Φ+2⟨σ,Ḡσ⟩+Nε²⟨|g|²⟩/3 ≤ −cΦ+Nε²⟨|g|²⟩/3, with Ḡ = off-site part of ⟨G^Ψ⟩_Ψ (norm on fields with zero sum) and c = 2⟨α⟩−⟨|g|²⟩−2‖Ḡ‖. For every L ≥ 6, c ≥ 0.50 and ⟨|g|²⟩ ≤ 1.12 (Lemma K in §3.1). With t₁ = 2 log(4S₀²/ε²) this gives ⟨Φ(t₁)⟩ ≤ Nε²/4+Nε²·1.12/1.50 ≤ Nε². So the event A = {Φ(t₁) ≤ 4Nε², K_{t₁} ≤ 3Nt₁} has ℚ(A) ≥ ½ (Markov's inequality for the first condition; for the second, K_{t₁} is Poisson with mean Nt₁, use Chebyshev's inequality). The true process has density r(σ_j)e^{−z} ≥ r₀e^{−2} for such a kick, because z = 1±εu. Hence the relative entropy is H(ℚ|ℙ) ≤ Nt₁(log(1/ε)+2+1/T) =: Nh, and ℙ(A) ≥ exp(−(H+log 2)/ℚ(A)) ≥ e^{−2Nh−2}. After t₁ let no event occur: this has probability exp(−(t−t₁)Σr(σ_i)), and Σ(r(σ_i)−r₀) ≤ (3/(2T))Σ|σ_i| ≤ 3Nε/T. This is (2.1). Now t → ∞, then ε → 0. ∎ (The proof bounds the liminf, so for s ≥ s₀(T), with the upper bound of Theorem 1, the limsup in the definition of ψ_N is a limit.)
* **(F2)** Let k₀ = liminf_{t→∞} E_{σ⁰}[K_t]/(Nt) ≤ 1 be the unbiased activity. Then ψ_N(s) ≥ e^{−sk₀}−1 for all s ≥ 0. In particular ψ_N(s) ≥ −(1−e^{−s}).
 *Proof.* All rates are ≤ 1, so the dynamics can be realised by attempts at rate 1 per site, each accepted with probability r(σ_j). Let ℙ_λ be the same process with attempts at rate λ ∈ (0,1], i.e. the unbiased dynamics slowed down by the factor λ, and A_t the number of attempts. Then dℙ₁/dℙ_λ = e^{−(1−λ)Nt}λ^{−A_t}, and Jensen's inequality gives
  log E[e^{−sK_t}] ≥ E_λ[−(1−λ)Nt−A_t log λ−sK_t] = Nt[−(1−λ)−λ log λ]−s E[K_{λt}].
 Divide by Nt, let t → ∞ along a sequence that realises k₀, and choose λ = e^{−sk₀}. ∎ (With k₀ replaced by 1 this is the comparison with a Poisson process.)

Let s*_N(T) = inf{s : ψ_N(s,T) = −r₀}, and s*(T) likewise for ψ. By convexity k > 0 for s < s* and k = 0 for s > s*. By (F2), s*_N ≥ −log(1−r₀)/k_N(0) ≥ −log(1−r₀) ≥ max(r₀, log T), where k_N(0) is the unbiased activity.

**Order of the limits.** The question involves two limits, t → ∞ and N → ∞.
* (a) *First t → ∞ at fixed N, then N → ∞.* This is the order in the definition of ψ_N above. It applies to Theorems 1, 3 and 6, to Corollary 2 and to all event-chain data (§4.1), which have t = ∞ built in. In this order ψ_N can be singular already at finite N, because the stress is a continuous variable: a history can come closer and closer to zero stress and lower its cost without reaching a last state. s*_N is the point where the active state disappears into this continuum, like the threshold at which a bound state disappears into a continuous spectrum. We say "jump" for a discontinuity of k_N at finite N, and "first order" for N → ∞.
* (b) *First N → ∞ at fixed t, then t → ∞.* Theorem 5 (mean-field version) is of this kind. At finite N and t, E[e^{−sK_t}] is analytic in s. The data of §5.3 show two peaks in the law of K, with a minimum whose depth grows in proportion to N. So for N → ∞ at fixed r₀t one expects a line of first-order transitions that ends at a genuine critical point, at a temperature T₂(r₀t). A simulation with a fixed observation time would find it. T₂ grows with r₀t, by the scaling argument of §5.3 without limit. So it is a critical point of the ensemble at fixed t, not of the phase diagram asked for, in which t → ∞.
* The problem takes both limits. That they can be exchanged is proved only for s > s₀(T), if the final stress is bounded as in (3.2) (Theorem 1). For s*(T) < s < s₀(T) the evidence is numerical: the bias s_eq at which the two peaks have equal weight differs from s*_N by an amount that changes by less than 20 % between L = 6 and 12, a factor of 4 in N; the change is within the errors. For L = 6, 8, 12 it is 0.031(7), 0.033(2), 0.036(3) at T = 0.3, r₀t = 20; 0.026(1), 0.029(1), 0.030(3) at T = 0.5, r₀t = 80; 0.019(1), 0.020(8), 0.021(3) at T = 1, r₀t = 320; 0.018(4), 0.020(1), 0.021(3) at T = 2, r₀t = 640 (§5.3).

**The question splits into three.**
* **(Q1)** Is s*(T) finite at every T? If so, a phase with k = 0 is separated from one with k > 0 at every temperature, and no path in the (T,s) plane connects them without crossing a singularity (ψ+r₀ vanishes on the open set {s > s₀(T)}; if ψ were jointly real-analytic along a path from an active point into this set, it would vanish on the whole path). If not, the two could be connected as in softened KCMs. *Answer: yes, at every T; a theorem (§3).*
* **(Q2)** Is k discontinuous at s*(T)? If this fails above some temperature, the first-order line leaves s*(T) there, although the singularity continues. It then ends on s*(T) or at a critical point inside the active phase (§5.5). *Answer: k jumps at every T studied, including T = ∞; numerical (§5). Proved only at fixed L for T → 0 (§3.5) and in the mean-field version (§5.9).*
* **(Q3)** Is there another singularity inside the active phase, s < s*(T)? *Answer: none found; numerical (§5.2, §5.6).*

## 3. Theorem: the inactive phase is exactly frozen beyond a finite s, at every temperature

### 3.1 Statement

Kernel properties used (α_Ψ = −G^Ψ_0):
(K0) c := 2⟨α⟩−⟨|g|²⟩−2‖Ḡ‖ > 0 (used in (F1); Ḡ = off-site part of ⟨G^Ψ⟩_Ψ, ‖·‖ = norm on fields with zero sum).
(K1) inf α_Ψ > 0.
(K2) There is a finite set B ∋ 0 of lattice vectors such that the closed curve γ(Ψ) = (G^Ψ_m)_{m∈B} obeys |γ∧γ'| ≥ κ > 0 and |γ|, |γ'|, |γ''| ≤ Γ (|γ∧γ'|² = |γ|²|γ'|²−(γ·γ')²).
(K3) E_Ψ|1−α_Ψ|^{−θ} < ∞ for every θ < 1.
(K4) For at least N/10 of the displacements m, the function Ψ ↦ G^Ψ_m is not constant. (It is real-analytic: a quotient T_m(Ψ)/S(Ψ) of finite sums of Ĝ(R_Ψq) with S > 0, see below, and Ĝ is analytic for 0 < |q| ≤ √2π.)

**Lemma K.** (K0)–(K4) hold for **every L ≥ 6**, with common constants: c ≥ 0.50, ⟨|g|²⟩ ≤ 1.12, α_Ψ ∈ [0.813,1.017], κ ≥ 0.296, |γ| ≤ 1.1, Γ ≤ 8.7; 1−α_Ψ has exactly two zeros in [0,π/2), both simple, with slope ≥ 0.20 (so E|1−α_Ψ|^{−θ} is bounded uniformly in L for each θ < 1); and G^Ψ_m is non-constant for at least 11 % of the displacements. Here B = {(0,0),(1,0),(0,1),(1,1),(1,−1),(2,1),(1,2)}. (L = 4 is too small: κ = 0 by symmetry.)

*Proof:* Appendix A.1. For each L from 6 to 256 and for L = 384, 512 the finite sums are evaluated directly in double precision; for L ≥ 257 the constants follow from those at L = 512 with explicit error bounds. This is not interval arithmetic, but the margins are large.

> **Theorem 1.** Let L ≥ 6, and let C be the constant defined in Step 1; it depends only on the kernel and is bounded uniformly in L. For every T > 0, every initial configuration with zero total stress, and every
>  s ≥ s₀(T) := 1/T + log T + log(|B|C),
>  lim_{t→∞} (1/(Nt)) log E_{σ⁰}[e^{−sK_t}] = −e^{−1/T}.  (3.1)
> So s₀(T) can be chosen independent of N. Put c₀ := sup_{L≥6} log(|B|C) < ∞. Computed values: 5.305 ≤ log(|B|C) ≤ 5.324 for every L from 6 to 256 and for L = 384, 512, with the maximum at L = 6 and 5.307 from L ≈ 20 on (§3.3).
> *Order of limits.* For s > s₀(T) there is a t₀(s,T), independent of N, such that for all N, all σ⁰, all S ≥ 1 and all t ≥ t₀
>  E_{σ⁰}[e^{−sK_t}; Σσ_i(t)² ≤ NS²] ≤ exp{−N[r₀t − ½log(t(S+1)) − const(T)]}.  (3.2)
> Together with (2.1): if the initial rms stress is ≤ S₀ and the final one is required to stay below some S(t) ≥ 2 with log S(t) = o(t), then (1/(Nt)) log E[e^{−sK_t}; …] → −r₀ **uniformly in N**. So for this ensemble (with the condition on the final stress) the value −r₀ is found in every order of the limits N → ∞, t → ∞. For t → ∞ at fixed N no condition on the final stress is needed; there the constants of Step 4 depend on N.

> **Corollary 2.** (a) For every T ∈ (0,∞) and every N = L² as in Theorem 1 there is s*_N(T) with
>  max(r₀, log T) ≤ −log(1−e^{−1/T}) ≤ −log(1−e^{−1/T})/k_N(0) ≤ s*_N(T) ≤ 1/T + log T + c₀,
> (k_N(0) = activity at s = 0; c₀ = 5.33 by the computed values), k_N > 0 for s < s*_N and k_N ≡ 0 for s > s*_N. The same holds for ψ = limsup_{N→∞} ψ_N and its threshold s*. So ψ(·,T) is non-analytic at s*(T) at **every** temperature, and s*(T) = log T + O(1) as T → ∞.
> (b) *The line is continuous.* For T₁ < T₂ and the same initial configuration at both temperatures
>  s*_N(T₁) − s*_N(T₂) ≤ 1/T₁ − 1/T₂ and s*_N(T₂) − s*_N(T₁) ≤ log[(e^{1/T₁}−1)/(e^{1/T₂}−1)],  (3.2a)
> i.e. s*_N−1/T is non-decreasing and s*_N+log(e^{1/T}−1) is non-increasing in T; the same holds for s*. So s*_N and s* are locally Lipschitz functions of T on (0,∞), with constants independent of N, and lim_{T→∞}(s*(T)−log T) exists and lies in [0,c₀].
> (That c₀ is finite follows from Lemma K. The value 5.33 is numerical: it is computed for the 253 sizes named above, not bounded for all L.)

*What this excludes.* In softened KCMs ψ(·,T) is analytic in s above T_c, and one can pass from active to inactive histories without a singularity. Here this is impossible at any T: the boundary of the inactive phase runs over the whole temperature axis and has no end point.
*What it does not say.* It does not say that k jumps at s*(T). At fixed L and extremely low T this follows from Theorem 6 (§3.5). For N → ∞, and at all temperatures of physical interest, two scenarios are compatible with the theorems and are addressed only numerically (§5): the jump vanishes at some finite T_t, and the line continues as a continuous freezing transition; or a separate first-order line ends inside the active phase. The theorem also does not prove that s*_N → s* (only s* ≤ limsup s*_N).
*Scope.* Exact freezing rests on the cusp of the rate at the least mobile state, r−r₀ ∝ |σ|, and holds for the models as defined. §3.4 discusses where the cusp comes from and what happens without it.

Proof of Corollary 2 from Theorem 1: ψ_N is convex, ψ_N ≥ −r₀ (F1), ψ_N = −r₀ on [s₀,∞), and ψ_N > −r₀ for s < −log(1−r₀)/k_N(0) (F2). A convex function that first reaches its minimum at s*_N is strictly decreasing before s*_N and constant after it, so it is not analytic at s*_N. −log(1−e^{−1/T}) ≥ log T because 1−e^{−u} ≤ u, and s₀(T) = log T+O(1). This is (a).
(b) Put β = 1/T and v_j = 1−(1−|σ_j|)₊^{3/2} ∈ [0,1], so that r_j/r₀ = e^{βv_j}. In units of r₀ the shifted tilted generator is
 𝓑(s,β) = 𝓛_s/r₀+N = Σ_j[e^{−s}e^{βv_j}P_j − (e^{βv_j}−1)],
and its growth rate per site from σ⁰ is g(s,β) = (ψ_N+r₀)/r₀ ≥ 0, which vanishes exactly for s ≥ s*_N. The kick law P_j does not depend on T. More gain and less loss can only increase the growth rate (all terms of the path expansion are positive).
 – Let β' > β. Then e^{β'v} ≤ e^{β'−β}e^{βv} and e^{β'v}−1 ≥ e^{βv}−1, so g(s,β') ≤ g(s−(β'−β),β), which is 0 for s ≥ s*_N(β)+β'−β. This is the first inequality.
 – Let β' < β. Then e^{β'v} ≤ e^{βv} and e^{β'v}−1 ≥ q(e^{βv}−1) with q = (e^{β'}−1)/(e^β−1) < 1, because ((1+u)^{β'/β}−1)/u decreases in u = e^{βv}−1 and v ≤ 1. So 𝓑(s,β') is dominated by q𝓑(s+log q,β), and g(s,β') ≤ q g(s+log q,β) = 0 for s ≥ s*_N(β)−log q. This is the second inequality.
Both inequalities for g survive limsup_{N→∞}, hence hold for s*. By the second one s*(T)+log(e^{1/T}−1) is non-increasing in T; it is ≥ 1/T by the lower bound in (a), so it has a limit ≥ 0 as T → ∞, and log(e^{1/T}−1)+log T → 0. ∎

### 3.2 How the proof works

Take the factor e^{−Nr₀t} out of the weight of a trajectory. What is left is a gain e^{−s} for each event and a loss Σ_i(r(σ_i)−r₀) ≥ (r₀/T)Σ_i min(|σ_i|,1) per unit of time. The key inequality bounds one event at site j, as a quadratic form on L²(dσ), by the loss in its neighbourhood: ⟨f,P_jf⟩ ≤ C⟨f,Σ_{b∈B}min(|σ_{j+b}|,1)f⟩ (Step 1). It holds because an event has two continuous random numbers, the release and the orientation: the probability to come back to within u of zero stress around j is of order u, and the singularity at u → 0 is integrable. Quadratic forms can be added over the sites (Step 2). So the gain is below the loss as soon as e^{−s}C|B| < r₀/T, i.e. s > 1/T+log T+log(|B|C), and this for all N at once. Steps 3 and 4 pass from L² to every starting point and show that large stresses do not help. The complete proof (Steps 1–5) is in Appendix A.2, the constants are discussed in §3.3 and Appendix A.3.

### 3.3 The constant c₀

For every L from 6 to 256 and for L = 384, 512, log(|B|C) lies between 5.305 and 5.324 (`code/theorem_constants.py`), so s₀(T) = 1/T+log T+5.33. This is far from sharp: the measured s*(T) is smaller by about 4.6 at high T, and at low T s*(T) → 0. Details, further checks and a remark on finite sets of orientations: Appendix A.3.

### 3.4 Why softened KCMs differ, and what the result depends on

*Softened KCMs.* In the softened FA and East models (arXiv:1003.3161, 1210.1614) the configuration space is discrete. A site can leave the least mobile configuration and return to it at a finite rate. So k(s) > 0 for every finite s, the inactive phase is not different in kind from the active one, and the two can be connected around a critical point.

*These elastoplastic models.* Three properties make the inactive side exactly frozen:
1. The stress is continuous. After an event, coming back to within u of zero stress costs phase space ~u for each continuous random number of the event.
2. The rate has a cusp at zero stress, r−r₀ ≃ (3/2)(r₀/T)|σ|. So at distance u from zero stress the weight of an event, e^{−s}r₀ divided by the cost Σ_i(r_i−r₀), grows like 1/u, and not faster.
3. The orientation of an event is continuous too, so an event has two random numbers, the release and the orientation. With the release alone the powers of 1 and 2 cancel, and the sum over all scales u still diverges like ∫du/u. The second random number makes it converge.

Hence for small e^{−s} the frozen state is strictly stable. If one of the three properties is missing, exact freezing fails. (With a finite set of orientations the remaining activity is invisibly small, see the remark at the end of Appendix A.3.)

*Where the cusp comes from.* The source measures the distance x = 1−|σ| to the *nearer* of the two yield thresholds ±1. At σ = 0 both are equally near, and r has a cusp there. Another natural choice is to give each yield direction its own rate:
 r₂(σ) = exp(−(1−σ)₊^{3/2}/T)+exp(−(1+σ)₊^{3/2}/T).  (3.2b)
It is smooth at σ = 0, r₂(σ)−r₂(0) ∝ σ²; the cusp is rounded over |σ| ≲ 2T/3. Then reducing all stresses by a factor λ reduces the phase space of an event by λ but its cost by λ². So sufficiently small stresses always win: a small but finite activity survives at every s, as in softened KCMs, Theorem 1 fails, and the first-order line can end. (This holds for T < 1/log 2 = 1.44. Above, the rate at zero stress, 2e^{−1/T}, exceeds that of a site far beyond yield, which is 1, and zero stress is no longer the least mobile state.) It does end: in the mean-field version at a T_c between 0.27 and 0.28, and on a lattice with L = 16 between T = 0.3 and 0.4 (§5.10). So our answer holds for the models as posed. For a material in which both yield directions contribute at zero stress the answer can be different.

*What the inactive phase is.* All stresses go to zero, so that every site has the largest barrier, 1. This is the stress-free state, not a glass with frozen-in stresses. In this respect it corresponds to the inactive phase of KCMs, which also consists of the least mobile configurations.

| Model | Rate near the least mobile state | Inactive histories | First-order line |
|---|---|---|---|
| hard KCMs (arXiv:cond-mat/0701757, 0810.5298) | 0 | k = 0 for s > 0 | at s* = 0, for every T |
| softened KCMs (arXiv:1003.3161, 1210.1614) | small, > 0; discrete states | k > 0 | ends at T_c > 0 |
| elastoplastic models as posed | r₀+c\|σ\|, r₀ > 0 | k = 0 exactly for s > s*(T) > 0 | no end found; the singularity has no end (theorem) |
| same, with both yield directions, (3.2b), T < 1.44 | r(0)+cσ² | k > 0 | ends at a T_c between 0.27 and 0.28 (mean-field version), between 0.3 and 0.4 (lattice, L = 16) |
| same as posed, but barrier exponent ¼ instead of 3/2 | r₀+c\|σ\| | k = 0 exactly | mean-field version: leaves s*(T) between T = 0.7 and 0.8 and ends at a critical point inside the active phase between T = 1 and 1.2; freezing at s*(T) is continuous above 0.8. Lattice: k jumps at T = 0.2 and 0.3 and freezes continuously at T = 1 and ∞ (L ≤ 16) |

The last two rows are our controls (§5.10). They show that in closely related models the first-order line can end at a critical point, without exact freezing (row 4) and with it (row 5).

### 3.5 Low temperature: the jump of k at finite N (Theorem 6)

Theorem 1 does not say how k vanishes at s*_N. At low temperature this can be settled for every fixed size.

> **Theorem 6.** For every L ≥ 6 there is T₀(L) > 0 such that for 0 < T < T₀(L):
> (i) s*_N(T) does not depend on the initial configuration;
> (ii) there is a_N(T) > 0, independent of the initial configuration, with ψ_N(s,T) ≥ −r₀+a_N(T)(s*_N−s) for all s < s*_N. So k_N(s*_N⁻) ≥ a_N > 0, while k_N = 0 for s > s*_N: **the transition is of first order.** One can take a_N = r₀/(N∫Y^{−1}dμ), where Y is the excess rate defined below and μ the stationary law of the biased chain of events; this is formula (4.3) of §4 at e = 0.
> So the Legendre transform of ψ_N (the convex hull of the rate function of K_t/(Nt), where one exists) is linear between 0 and k_N(s*_N⁻) > 0.

*Scope.* The theorem shows that the jump exists in the limit T → 0 at fixed L (with t → ∞ first). With the constants of the proof T₀(L) is astronomically small (a double exponential already for L = 6), and it tends to 0 as L → ∞, because the method needs NT ≪ 1. So the theorem says nothing about N → ∞ at fixed T, and it does not support the numerical results at the temperatures studied in §5. There the jump rests on the simulations (and on Theorem 5 for the mean-field version). As Theorem 1 it uses Lemma K, i.e. double-precision evaluations of explicit sums, not interval arithmetic.

**Idea.** Look at the chain of events instead of the process in time. At s = s*_N an event in a state with small excess rate Y near zero stress gets a weight ~ T/|σ|, which favours the frozen state, but the phase space for staying within |σ| is ~ |σ|. So near zero stress the gain per event is of order T and cannot compete with the gain of the active chain, which is ≥ 1. Then the chain at s*_N has a stationary state that stays away from σ = 0, and the slope of s(ψ) at ψ = −r₀ is finite. To make this rigorous one needs function spaces that control both small and large stresses. They are obtained by interpolation between L¹ with a weight (good for the second) and the L² estimate (3.4) of Appendix A.2 (good for the first).

The complete proof (§3.5.1–3.5.5) is in Appendix B.

## 4. Numerical method

### 4.1 Event-chain representation (t_obs = ∞ exactly)

The tilted generator is 𝓛_s = e^{−s}Σ_jr_jP_j−Σ_jr_j. Put E = N(ψ_N+r₀) and V = Σ_j(r_j−r₀), so that E+V is the total rate plus Nψ_N. For E > 0 the growth rate ψ_N is determined by
 e^{s} = ρ_N(E), ρ_N(E) = growth rate per event of ⟨Π_n R_n/(E+V_n)⟩, R = Σ_jr_j,  (4.1)
where the average is over the *unbiased* chain of events (site chosen with probability r_j/R). This is the x-ensemble (cf. arXiv:1311.1031) with one difference: we prescribe ψ, hence E, and measure s. Scaling out r₀ and T,
 X = TΣ_j(r_j/r₀−1), e = E T/(N r₀) = T(ψ_N/r₀+1),  s = log T + log ρ̃(e), ρ̃(e) = growth rate of ⟨Π_n (R_n/r₀)/(eN+X_n)⟩,  (4.2)
 k_N/r₀ = (1/T)/⟨N/(eN+X)⟩_e,  (4.3)
with ⟨·⟩_e the average in the bulk of the biased chain ((4.3) is −dψ/ds by the Hellmann–Feynman theorem). Consequences:
* e = T is ψ = 0, so s must come out as 0. (At e = T every weight equals 1/T, whatever the state is. So this tests the importance sampling, not the model.)
* **e → 0⁺ is the transition: s*_N(T) = log T+log ρ̃(0⁺)**, and k_N(s*⁻) follows from (4.3) at e → 0⁺. No extrapolation in t_obs is involved.
* 0 < e < T covers 0 < s < s*, e > T covers s < 0.
* For T → ∞ at fixed λ̃ = e^{s−log T}, the limit exists: X → Σ_j[1−(1−|σ_j|)₊^{3/2}], all sites yield with equal probability, and k/r₀ → κ/T with κ = 1/⟨N/(eN+X)⟩. We call this "T = ∞".

### 4.2 Guided cloning

ρ̃ is measured by population dynamics of M copies (Giardinà–Kurchan–Peliti; Lecomte–Tailleur). Without guiding it fails: see the obstruction below. We use importance sampling with the guide function X^{−a}, a = αN (in the spirit of Nemoto et al. 2016 and Ray–Chan–Limmer 2018): each copy generates 12 candidate events, chooses one with probability ∝ weight × (X'/X)^{−a}, and is reweighted exactly, so the guide changes the variance but not the mean. The jump lengths are proposed from a mixture of Exp(1) and a Cauchy law centred on the jump that brings the yielding site back to zero. Code: `code/epm.c` (`gchain`: event chain; `gtime`: real time, finite t_obs), `code/tens.c` (tensorial model).
* The finite-population error of log ρ̃ is negative (log of an average). So at the largest population the guide with the **largest** log ρ̃ is the best one, and the estimates of s* are lower bounds up to statistical errors. (Choosing the maximum of several noisy values adds about one standard error.)
* **Correction for the finite population** (used for the tensorial model, §6.3). For every M, population dynamics gives an unbiased estimate of the average product of weights: E[Π_t w̄_t] = ⟨Π_t w_t⟩, where w̄_t is the mean weight of the population at event t. Only the logarithm of this fluctuating quantity is biased, and the bias can be measured. Let S_n = Σ_{t≤n} log w̄_t, m = ⟨S_n⟩/n (the usual estimate) and D = lim Var(S_n)/n. The cumulant expansion gives log ρ̃ = m+D/2+…; D is obtained from block averages. Test on the scalar model at L = 8, T = ∞, where log ρ̃ = 0.692, with very small populations M = 25–800 (Appendix E.8): for α = 0.5, m rises from 0.670 to 0.690, while m+D/2 lies between 0.690 and 0.693 for all M. For the poor guide α = 0.35, m rises from 0.626 to 0.675 and m+D/2 reaches only 0.67–0.684. So the correction removes most of the bias; with a poor guide it is too small. It does not show the error of a guide that is too strong: at T = 0.2, L = 48, M = 4800 the exponent α = 0.05 gives a log ρ̃ that is too low by 0.001, while D/2 is only 0.0001 (§5.1). So guides have to be compared in any case. The correction is also uncertain itself, above all at L = 24 (§6.3). We count all of it as an error.
* **The error of k.** With a guide that is too weak, or a population that is too small, the population sits at too high a cost X, and k(s*⁻) comes out too *large*, i.e. in favour of a jump. Example (T = ∞, L = 16, M = 400): α = 0.35, 0.46, 0.50, 0.55, 0.58 give T k/r₀ = 0.40, 0.31, 0.28, 0.25, 0.23 with log ρ̃ = 0.622, 0.664, 0.671, 0.677, 0.678. A guide that is too strong errs in the other direction, and more so for large N/M: at T = 0.2, L = 48 α = 0.05 gives T k/r₀ = 4.9 with M = 4800, while the weaker guides α = 0.02 and 0.03 give 6.0 and a log ρ̃ that is larger by 0.001 (§5.1). For the scalar model we therefore quote k only for the guide with the largest log ρ̃. In the tensorial model the good guides give the same log ρ̃ within the errors, and we quote the mean of k over those guides that were used with the largest population at several sizes; at T ≥ 0.5 the final values come from the simple guide without one-body part (§6.3). We take 10 % as the systematic error of k (§5.1) and compare k with the slope of the s column (`code/consist.py`, `code/slope_k.py`).
* A guide that is too weak leaves the population at high stress; one that is too strong lets it collapse to X → 0. Both lower log ρ̃. We scan α and check the spread. The rule "take the largest" needs the guided average to exist: near X = 0 the function X^{−αN} grows by the factor Λ(αN) of §5.5, so α must stay below α₊, the larger solution of Λ(α₊N) = ρ̃(0⁺). α₊ ≈ 0.7 at T = ∞ and is larger at lower T; all guides whose values are quoted have α ≤ 0.6.
* **Improved proposals** (`code/guide2.c`, calls with nc < 0; used where stated). The 12 candidates are replaced by 6 better ones: the site is drawn with probability ∝ rate × (weight integrated over the jump length), and the jump length from a tabulated density that contains the cost of the yielding site and the linear response of all other sites. The guide is the same, so all averages are the same; the variance of the candidate weights is 3–20 times smaller. Example (T = ∞, L = 16, α = 0.56, `data/proposals_test.json`): M = 300 gives log ρ̃ = 0.6785(3) and T k/r₀ = 0.242 with the new proposals, 0.6760(3) and 0.255 with the old ones (means of six runs); the old ones reach 0.6806(4) and 0.237 at M = 2000.
* **Adapted one-body part of the guide** (`code/adapt_guide.py`, `data/guide_q.json`; used for the event chain only, where stated). Guide X^{−αN} exp(−Σ_i q(|σ_i|)), q piecewise linear with 17 nodes. For the exact left eigenfunction the local growth factor g(σ) = ⟨w U(σ′)/U(σ)⟩ is the same for every configuration σ. So q is chosen by regression such that the variance of log g over the population is as small as possible (in the spirit of the feedback of Nemoto et al. 2016), with the constraint that the mean response to a common rescaling of all stresses is unchanged, because this is the task of α. (Without the constraint the iteration drifts to a wrong state at high stress.) The fit is done once, at L = 16 with M = 900, for eight temperatures; the variance of log g falls by a factor 1.3–3.5. The same q is used at all L. It is a guide, so the averages are again unchanged for M → ∞. Checks and gain: see §5.1.
* **Guide for the tensorial model** (`code/tens3.c`, `code/adapt_tensor.py`, `data/guide_tensor.json`). Here X^{−αN} alone is a poor guide, for three reasons. (i) X contains only the component p_i of the stress along the present direction of a site, and the direction is redrawn at every event of the site. A site with small |p_i| and large |σ_i| is cheap now and expensive later. (ii) The tensorial kernel has soft modes: stress fields on which 𝒢 has small eigenvalues, so that they relax slowly. (In the scalar model the average over the orientation gives all modes nearly the same relaxation rate.) The elastic energy Φ = −⟨σ,𝒢⁺σ⟩ of §6.2 gives these modes the weight they need. (iii) A pure power of X and Φ is too flat at large stresses. Walkers that get there drift on towards the unbiased state, and a small population can be lost. So we use
 X^{−α₁N} Φ^{−α₂N/2} exp(−βΦ²/(2N)) exp(−Σ_i[q₁(|σ_i|)+q₂(|p_i|)+q₃(|c_i|)]),
 c_i = component of σ_i perpendicular to the direction of the site. At an event Φ changes by exactly (z−1)²−p_j² (§6.2), so the factors with Φ cost no computing time. q₁, q₂, q₃ are found by the same regression as q (L = 12, M = 1200, six temperatures), and (α₁,α₂,β) by scans at L = 12. Some of the runs have β = 0. The improved proposals contain q₁, q₂, q₃ and Φ. (The guided average near zero stress exists for α₁+α₂ < α₊, see above. In this model α₊ > 1.1, because log Λ(1.1N) = 0.54 (L = 8, §6.3) is below log ρ̃(0⁺) ≈ 0.7 or more. The quoted values have α₁+α₂ ≤ 0.75 for T ≤ 2 and 0.90–1.04 at T = ∞.) Most of the soft modes relax within 10–50 events per site (for the rest see Appendix E.7). So the scan runs are 60–90 and the production runs 45–60 events per site long, and the first third is dropped. Different guides at the same point start from different stresses. At finite observation time the same guide is used with time-dependent exponents (`code/finite_law.py`, `schedule3`). What these factors do to the numbers is shown in Appendix E.7.
* **Rules that turn runs into table entries:**

  | | scalar model (§5.1, §5.2) | tensorial model (§6.3) |
  |---|---|---|
  | length of a run, in events per site | 12–30 for L ≤ 32 (older runs at L = 6: 40–80), 12–16 for L = 48, 10–12 for L = 64 (Appendix E.5) | 45–60 (scans of guides 60–90) |
  | dropped part | first third; for k also the last eighth | first third; for k also the last ninth |
  | population | the largest | the largest |
  | guide | the one with the largest log ρ̃; a run with M ≥ 1200 and another exponent replaces it if its log ρ̃ is larger by more than two standard errors | mean over the guides that were used with the largest population at two or more sizes L ≥ 8 and are not more than 0.015 below the best; the final values at T ≥ 0.5 come from the simple guide (α₁, α₂ only) with the rule "largest log ρ̃ without the correction", §6.3 |
  | correction D/2 | not applied (small, Appendix E.8) | applied, and counted as an error |
  | error of log ρ̃ and s* (in brackets) | 1.5 × block error | 1.5 × block error, D/2, and half the difference between the guides (divided by the root of their number), added in quadrature |
  | k(s*⁻) (in brackets: error) | from the same runs (scatter between them) | from the same runs (5 % divided by the root of their number) |
  | rows with e > 0 | largest population, guide with the largest log ρ̃ | the same, without D/2 |

* Tests: ψ from cloning = brute-force reweighting (L = 8, T = 0.2, |s| ≤ 0.02, `data/clone_vs_brute.txt`); e = T returns s = 0; for α ≤ ½ a start at low and at high stress gives the same result (for α > ½ a start close to zero stress can stay in the localised state of §5.5, with a log ρ̃ that is lower by 0.08–0.12; the rule "largest log ρ̃" rejects it); 16, 64 or 256 orientations give the same log ρ̃; independent transition-path sampling (§5.4); the mean-field version of the model, for which log ρ̃(0⁺) and k(s*⁻) are known exactly (§5.8).

*Obstruction (plain cloning).* Without a guide the population stays on the metastable active branch. At T = 0.2, L = 8, s = 0.04 it returns ψ = −0.00843, below the exact bound −e^{−1/T} = −0.00674 (F1). A population of 10³ never finds the state with all |σ_i| ≲ T/(r₀t).

## 5. Numerical results, scalar model

All errors are one standard deviation, from the scatter between independent runs or between blocks of a run. In §5.1, §5.2 and §6.3 the block error of a run is multiplied by 1.5, because the blocks are short (about one event per site). For most scalar runs the block error alone is right: runs with equal parameters scatter by 1.0 times their block error at L ≤ 16 (M = 4800; 26 degrees of freedom) and in 42 runs that reviewer 16 made with our program at L = 24 (M = 600, T = 1 and ∞). For the runs at L ≥ 24 with M ≥ 1200 the factor is 1.7–1.9 (19 degrees of freedom), because of a few runs with strong guides. The errors do not contain the finite-population bias, which is shown separately.

### 5.1 The transition line s*(T) (e → 0⁺, t_obs = ∞)

s*(T) for each size. Rule for all tables of §5.1 and §5.2: we take the largest population and, among its guides, the one with the largest log ρ̃ (§4.2). If a run with another exponent and a smaller population (M ≥ 1200) gives a log ρ̃ that is larger by more than two standard errors, we take that run instead, because then the guide of the larger run was too weak or too strong.

| T | L = 6 | L = 8 | L = 12 | L = 16 | L = 20 | L = 24 | L = 32 | L = 48 | L = 64 |
|---|---|---|---|---|---|---|---|---|---|
| 0.15 |  | 0.0074(1) | 0.0069(1) | 0.0067(1) |  | 0.0067(1) |  |  |  |
| 0.2 | 0.0320(1) | 0.0295(1) | 0.0282(1) | 0.0278(1) | 0.0276(4) | 0.0276(1) | 0.0276(1) | 0.0275(1) | 0.0273(1) |
| 0.3 | 0.1266(2) | 0.1216(2) | 0.1185(1) | 0.1176(2) | 0.1174(3) | 0.1170(1) | 0.1168(1) | 0.1167(1) | 0.1164(1) |
| 0.5 | 0.3735(2) | 0.3669(5) | 0.3622(5) | 0.3609(2) | 0.3598(2) | 0.3599(2) | 0.3593(2) | 0.3590(1) |  |
| 0.7 |  | 0.5913(8) | 0.5857(2) | 0.5845(3) |  | 0.5827(3) | 0.5823(3) | 0.5806(4) |  |
| 1 | 0.8744(5) | 0.8658(3) | 0.8601(2) | 0.8582(3) | 0.8570(6) | 0.8569(4) | 0.8564(2) | 0.8554(5) |  |
| 1.3 |  | 1.0854(4) | 1.0796(3) | 1.0775(2) |  | 1.0765(2) | 1.0746(6) |  |  |
| 1.6 |  | 1.2669(4) | 1.2614(4) | 1.2590(3) |  | 1.2580(4) | 1.2559(9) |  |  |
| 2 | 1.4785(5) | 1.4681(2) | 1.4623(6) | 1.4599(3) | 1.4581(8) | 1.4585(4) | 1.4580(5) | 1.4550(5) |  |
| 3 |  | 1.8446(6) | 1.8389(7) | 1.8366(4) |  | 1.8345(2) | 1.8327(7) |  |  |
| 5 | 2.3449(4) | 2.3337(4) | 2.3267(4) | 2.3246(3) | 2.3210(6) | 2.3227(4) | 2.3216(4) | 2.3194(4) |  |
| 10 |  | 3.0105(8) | 3.0027(2) | 3.0011(4) |  | 2.9990(5) | 2.9969(11) |  |  |
| ∞: log ρ̃ | 0.7033(7) | 0.6925(8) | 0.6848(4) | 0.6826(5) | 0.6781(25) | 0.6802(4) | 0.6802(6) | 0.6772(7) |  |

(`code/make_tables.py sstar`. The last row is log ρ̃ = s*−log T in the limit T → ∞. For L ≥ 8 (except L = 20) all runs have improved proposals and the adapted guide (§4.2), with M = 4800 for L ≤ 24 and 600–19200 beyond: `data/guided_E0_q.json`. L = 6 and 20 are mostly older runs with M = 1200–2400: `data/guided_E0_*.json`, `guided_branch2.json`, `guided_branch3.json`. Appendix E.5 lists population, length of the runs and guide exponents for every entry.)

*Is the population large enough?* Runs at different M with the exponent used in the table above (±0.015); each cell is s* (or log ρ̃), T k(s*⁻)/r₀:

| T | L | M = 300 | M = 1200 | M = 4800 | M = 19200 |
|---|---|---|---|---|---|
| 0.15 | 16 |   | 0.0068(1), 20.235 | 0.0067(1), 20.581 |   |
| 0.15 | 24 |   | 0.0067(1), 20.633 | 0.0067(1), 20.851 |   |
| 0.2 | 24 |   | 0.0275(1), 5.974 | 0.0276(1), 5.928 |   |
| 0.2 | 32 | 0.0275(1), 6.107 | 0.0275(1), 6.103 | 0.0276(1), 6.018 |   |
| 0.2 | 48 | 0.0274(1), 5.938 | 0.0275(1), 6.016 |   |   |
| 0.3 | 32 |   | 0.1168(1), 1.581 | 0.1168(1), 1.565 |   |
| 0.3 | 48 |   | 0.1166(1), 1.550 | 0.1167(1), 1.613 |   |
| 0.5 | 32 |   | 0.3593(1), 0.646 | 0.3593(2), 0.632 |   |
| 0.5 | 48 |   | 0.3583(2), 0.657 | 0.3590(1), 0.638 |   |
| 0.7 | 32 |   | 0.5816(4), 0.461 | 0.5823(3), 0.480 |   |
| 1 | 32 | 0.8547(5), 0.395 | 0.8556(3), 0.376 | 0.8561(3), 0.392 | 0.8564(2), 0.388 |
| 1 | 48 |   | 0.8540(3), 0.381 | 0.8554(5), 0.381 |   |
| 1.3 | 24 |   | 1.0760(4), 0.364 | 1.0765(2), 0.339 |   |
| 1.6 | 24 |   | 1.2569(4), 0.323 | 1.2580(4), 0.324 |   |
| 2 | 24 |   | 1.4580(5), 0.309 | 1.4585(4), 0.298 |   |
| 2 | 32 |   | 1.4566(6), 0.289 | 1.4580(5), 0.296 |   |
| 3 | 24 |   | 1.8339(4), 0.274 | 1.8345(2), 0.273 |   |
| 5 | 24 |   | 2.3212(5), 0.260 | 2.3227(4), 0.243 |   |
| 5 | 32 |   | 2.3206(5), 0.259 | 2.3216(4), 0.261 |   |
| 10 | 24 |   | 2.9972(5), 0.250 | 2.9990(5), 0.239 |   |
| ∞: log ρ̃ | 24 |   | 0.6796(11), 0.232 | 0.6802(4), 0.241 |   |
| ∞: log ρ̃ | 32 | 0.6762(7), 0.236 | 0.6775(6), 0.230 | 0.6796(8), 0.235 | 0.6802(6), 0.237 |

At L = 24 and 32 a four times larger population (M = 1200 → 4800) raises log ρ̃ by less than 0.001 for T ≤ 1 and by up to 0.002 at higher T; the next factor of 4 (M = 19200) adds 0.0003(3) at T = 1 and 0.0005(10) at T = ∞. At L = 48 the step from M = 1200 to 4800 adds less than 0.001 for T ≤ 0.5 and 0.0013(6) at T = 1. The correction D/2 of §4.2 is not applied here, because it is small. Long runs with the same guide (Appendix E.8) give D/2 ≈ C·N/M with C between 0.00002 (T = 0.2) and 0.0018 (T = 5), i.e. less than 0.001 for all entries of the table with M ≥ 4800 and at most 0.0015 for those with M = 600 or 1200. The block errors of the runs themselves give rougher values of D/2, at most 0.003 (`population_correction.py scalar`). T k(s*⁻)/r₀ changes by up to 7 % between populations. With the older guide the population matters more: at T = ∞, L = 32 and the same α = 0.58 it gives log ρ̃ = 0.6715(10), 0.6741(9) for M = 300, 1200, against 0.6762(7), 0.6775(6) with the adapted guide; at T = 1 the two guides agree within 0.001.

*Is the guide good enough?* At L ≤ 16 (M = 4800) the result does not depend on the guide: where two or three exponents α were run (all temperatures except 1.3, 1.6, 3 and 10; up to a factor of 2.5 apart), they give the same log ρ̃ within two standard errors (at most 0.0007) and the same k within 7 %, mostly within 3 %. At larger N/M log ρ̃ has a maximum as a function of α, while k falls monotonically (Appendix E.5, second table). Example (L = 48, T = 0.3, M = 1200): α = 0.07, 0.10, 0.13 give log ρ̃ = 1.3196, 1.3205, 1.3176 and T k/r₀ = 1.78, 1.55, 1.27. So an error of the guide changes log ρ̃ in second order but k in first order, and k can err in both directions. At T = 0.2, L = 48 the exponent 0.05 is too strong: even with M = 4800 log ρ̃ is too low by 0.001, and T k/r₀ = 4.9 instead of 6.0 (M = 1200, α = 0.02 and 0.03). The best exponents for L ≥ 32 are α = 0.02–0.03, 0.10, 0.25, 0.32, 0.40, 0.42, 0.44, 0.50, 0.50, 0.54, 0.51–0.55, 0.57 at T = 0.2, 0.3, 0.5, 0.7, 1, 1.3, 1.6, 2, 3, 5, 10, ∞; both a smaller and a larger exponent give a smaller log ρ̃, except at T = 0.2 and 10, where the two smallest exponents (0.02 and 0.03; 0.51 and 0.55) agree within the errors.

*Extrapolation to infinite size* (`code/extrapolate.py scalar`): s*_N linear in 1/N, fitted to all sizes L ≥ 8 of the new runs. The error of each point contains half the change of log ρ̃ between M = 1200 and 4800, scaled with N/M. The comparison fits use only L ≤ 16 or only L ≥ 12, and half the largest difference to them is included in the quoted error. Because the population error grows with N/M, the largest sizes have little weight at high T: for T ≥ 0.7 L = 48 enters with 0–5 %, and the limit comes mainly from L = 8–24 (at T = 0.7, 1 and ∞ also from L = 32). There the value at the largest size lies below the fit at all nine temperatures, by 6–25·10⁻⁴. This is within the population error of these points (at most 1.7 times), but it has one sign: at T ≥ 0.7 our s* is too low by about 10⁻³ at L = 48, and at L = 32 where M is only 1200 (T = 1.3, 1.6, 3 and 10). The correction D/2 (at most 0.0015 there, see above) explains a part of this. The rest is probably the guide, whose one-body part was fitted at L = 16.

| T | sizes in the fit | s*(N → ∞) | log ρ̃ = s*−log T | slope in 1/N | χ²/dof | comparison fits minus main fit (10⁻⁴) | largest L: value minus fit (10⁻⁴) |
|---|---|---|---|---|---|---|---|
| 0.15 | 8, 12, 16, 24 | 0.0066(2) | 1.9037(2) | 0.05 | 0.1 | -1, +1 | L = 24: +1(2) |
| 0.2 | 8, 12, 16, 24, 32, 48, 64 | 0.0274(1) | 1.6368(1) | 0.14 | 0.2 | -1, +1 | L = 64: -1(6) |
| 0.3 | 8, 12, 16, 24, 32, 48, 64 | 0.1164(2) | 1.3204(2) | 0.33 | 0.3 | -2, +1 | L = 64: -1(4) |
| 0.5 | 8, 12, 16, 24, 32, 48 | 0.3588(1) | 1.0520(1) | 0.52 | 0.2 | +1, -0 | L = 48: -1(3) |
| 0.7 | 8, 12, 16, 24, 32, 48 | 0.5818(3) | 0.9385(3) | 0.58 | 0.6 | +2, +1 | L = 48: -14(34) |
| 1 | 8, 12, 16, 24, 32, 48 | 0.8557(2) | 0.8557(2) | 0.65 | 0.2 | -1, +1 | L = 48: -6(8) |
| 1.3 | 8, 12, 16, 24, 32 | 1.0751(3) | 0.8127(3) | 0.66 | 0.5 | -2, +1 | L = 32: -11(20) |
| 1.6 | 8, 12, 16, 24, 32 | 1.2566(4) | 0.7866(4) | 0.66 | 0.3 | -1, -2 | L = 32: -14(40) |
| 2 | 8, 12, 16, 24, 32, 48 | 1.4572(3) | 0.7640(3) | 0.70 | 0.8 | +1, -2 | L = 48: -25(15) |
| 3 | 8, 12, 16, 24, 32 | 1.8336(4) | 0.7350(4) | 0.72 | 0.5 | +4, -5 | L = 32: -16(26) |
| 5 | 8, 12, 16, 24, 32, 48 | 2.3213(4) | 0.7118(4) | 0.80 | 0.4 | +2, -0 | L = 48: -23(22) |
| 10 | 8, 12, 16, 24, 32 | 2.9974(8) | 0.6948(8) | 0.81 | 0.7 | -0, +9 | L = 32: -13(65) |
| ∞ | 8, 12, 16, 24, 32, 48 | — | 0.6790(4) | 0.86 | 0.5 | +1, +1 | L = 48: -21(19) |

**Does the jump survive N → ∞?** If k_N(s*_N⁻) ≥ κ > 0 for all large N, then ψ_N(s) ≥ −r₀+κ(s*_N−s) for s < s*_N by convexity; this survives N → ∞, so limsup s*_N = s* and k(s*⁻) ≥ κ. So the question is whether k_N(s*_N⁻) shrinks with N. T·k(s*⁻)/r₀ for each size:

| T | L = 6 | L = 8 | L = 12 | L = 16 | L = 20 | L = 24 | L = 32 | L = 48 | L = 64 |
|---|---|---|---|---|---|---|---|---|---|
| 0.15 |  | 18.4 | 20.0 | 20.6 |  | 20.9 |  |  |  |
| 0.2 | 4.804(142) | 5.341 | 5.756 | 5.750 | 5.388 | 5.928 | 6.018 | 6.016 | 6.308 |
| 0.3 | 1.363(12) | 1.464 | 1.487(14) | 1.548 | 1.536 | 1.547 | 1.565 | 1.613 | 1.537 |
| 0.5 | 0.606(3) | 0.592(12) | 0.631(2) | 0.628 | 0.675 | 0.652 | 0.632 | 0.638 |  |
| 0.7 |  | 0.456 | 0.463 | 0.475 |  | 0.467 | 0.480 | 0.482 |  |
| 1 | 0.357(9) | 0.360(1) | 0.377(2) | 0.378 | 0.384 | 0.377 | 0.388 | 0.381 |  |
| 1.3 |  | 0.335 | 0.325 | 0.335 |  | 0.339 | 0.349 |  |  |
| 1.6 |  | 0.300 | 0.300 | 0.303 |  | 0.324 | 0.339 |  |  |
| 2 | 0.266(2) | 0.284(1) | 0.295(5) | 0.297 | 0.302 | 0.298 | 0.296 | 0.287 |  |
| 3 |  | 0.254 | 0.260 | 0.273 |  | 0.273 | 0.279 |  |  |
| 5 | 0.231(4) | 0.243(1) | 0.246(3) | 0.251 | 0.252 | 0.243 | 0.261 | 0.259 |  |
| 10 |  | 0.225 | 0.238 | 0.235 |  | 0.239 | 0.265 |  |  |
| ∞ | 0.190(3) | 0.215(10) | 0.222(6) | 0.223 | 0.228 | 0.241 | 0.237 | 0.244 |  |

(`make_tables.py kstar`; bracket: scatter between runs with the same guide.)

![Figure 6](figures/fig6_jump_size.png)

*Figure 6. Left: jump of the activity at s*(T) at six of the temperatures of the table (logarithmic axis). Right: its dependence on the population M (runs with the guide exponent of the table, ±0.015).*

No decrease of the jump is seen. Between L = 8 and the largest size (24–64, a factor 9–64 in N) T k(s*⁻)/r₀ grows by 1–18 %. Fits k ∝ N^{−x} to the new runs with L ≥ 8 (`make_tables.py kexp`) give a negative x at all 13 temperatures, between −0.06 and 0.00, with statistical errors of 0.004–0.016. (Note added in the preparation of this submission: at L = 48 the guide matters more. Neighbouring guide exponents change T k/r₀ by 1–34 % of the quoted value, while log ρ̃, by which the exponent is chosen, changes by at most 0.04 (Appendix E.5, second table); so the slight growth of k with L, i.e. the negative x, is within the systematic error of k and is not evidence for a growing jump.) The systematic error of k is about 10 %: populations and guides change it by up to 7 %, and in the only test with a known answer, the mean-field version at N = 256 with the older guide (§5.8), it is off by −15 % at T = 0.3 and +14 % at T = ∞. A guide that is too weak, or a population that is too small, makes k too large, i.e. errs in favour of a jump; a guide that is too strong makes k too small. Both errors can grow with N/M. Over a factor 36 in N an error of 10 % shifts x by 0.03. So a decrease faster than about N^{−0.05} is excluded over this range of sizes. A slower decrease, or one that sets in only at larger sizes, is not excluded. In units of the unbiased activity the jump is k(s*⁻)/k(0) = 0.86 (T = 0.15), 0.73 (T = 0.2), 0.45 (T = 0.3), 0.30 (T = 0.5), 0.25 (T = 0.7), 0.19 (T = 1), 0.15 (T = 1.3), 0.13 (T = 1.6), 0.10 (T = 2), 0.07 (T = 3), 0.05 (T = 5), 0.02 (T = 10) (mean of the two largest sizes, 10 %).

*Second estimator.* The slope of the measured s(ψ) at ψ = −r₀ gives k(s*⁻) without (4.3) (`code/slope_k.py`, `data/slope_k.txt`; quadratic fit for ψ/r₀ ≤ −0.95): 0.614(16), 0.633(19), 0.629(14), 0.642(17) for L = 8, 12, 16, 32 at T = 0.5; 0.386(5), 0.389(6), 0.396(4), 0.399(7) for L = 8, 12, 16, 32 at T = 1; 0.316(5), 0.328(2), 0.331(2) for L = 8, 12, 16 at T = 2; 0.230(5), 0.244(4), 0.248(3), 0.250(3) for L = 8, 12, 16, 32 at T = ∞. This estimator does not decrease with L either. It agrees with (4.3) from runs of the same size within 3 % at T = 0.5 and 1. At T = 2 and ∞ it is larger by 4–18 %, because there k rises steeply just below s* (§5.2) and the fit smooths this.

*Length of the runs and initial state* (`stored_tables.py long`, `data/guided_E0_long.json`). At L = 32 we ran 48 instead of 16 events per site, from the usual start and from stresses about twice as large. At L = 48 the runs of the table of s* start below the stationary cost X/N at T = 0.2 (by 17 %) and above it at higher T (by 11–33 % at T = 0.3–0.7, by 2–11 % at T ≥ 1); here we started at about half of it:

| T | L | M | events per site | X/N at the start | log ρ̃ | T k(s*⁻)/r₀ | X/N at the end |
|---|---|---|---|---|---|---|---|
| 1 | 32 | 1200 | 48 | 0.42 | 0.8559(3) | 0.386 | 0.38 |
| 1 | 32 | 1200 | 48 | 1 | 0.8555(3) | 0.393 | 0.39 |
| ∞ | 32 | 1200 | 48 | 0.25 | 0.6783(4) | 0.229 | 0.23 |
| ∞ | 32 | 1200 | 48 | 0.6 | 0.6778(5) | 0.234 | 0.22 |
| 0.3 | 48 | 1200 | 14 | 0.8 | 1.3206(1) | 1.554 | 1.56 |
| 0.5 | 48 | 1200 | 14 | 0.35 | 1.0514(4) | 0.645 | 0.61 |
| 1 | 48 | 1200 | 14 | 0.2 | 0.8539(5) | 0.384 | 0.38 |

The values from the usual runs with the same population are log ρ̃ = 0.8556(3), T k/r₀ = 0.376 (T = 1) and 0.6775(6), 0.230 (T = ∞) at L = 32, and 1.3205(1), 1.550 (T = 0.3), 1.0515(2), 0.657 (T = 0.5) and 0.8540(3), 0.381 (T = 1) at L = 48. So length and start do not matter beyond the errors: they change log ρ̃ by at most 0.0008 and k by at most 5 %. Reviewer 16 found the same with our program for starts from half the stationary cost at L = 32 (T = 0.3, 1, 2), and no drift in runs of 72 events per site at L = 24 (T = 2, ∞). But the runs at L = 48 and 64 are only 10–16 events per site long. A change of the state that takes longer, such as a slow separation into active and quiet regions, would not be seen there.

* *Size.* From L = 8 to L = 32, s* decreases by 7, 4, 2, 1, 0.7 and 0.5 % at T = 0.2, 0.3, 0.5, 1, 2 and 5. At lower T the size dependence is stronger (9 % at T = 0.15 and 38 % at T = 0.08 between L = 8 and 16). For T ≤ 0.13 k(0) itself depends on L by the same factor.
* *Bounds.* All values lie inside the exact interval of Corollary 2. The lower bound −log(1−r₀)/k_N(0) reaches 94, 86, 75, 70, 71 and 74 % of s*_N at T = 0.15, 0.2, 0.3, 0.5, 1 and 2 (L = 16), so it becomes sharp at low T. This also limits how k can vanish: convexity and (F2) give k_N(s) ≥ (ψ_N(s)+r₀)/(s*_N−s) ≥ (e^{−s k_N(0)}−1+r₀)/(s*_N−s) for 0 < s < s*_N, which is positive up to s = −log(1−r₀)/k_N(0). So whatever happens at s*_N, k stays away from zero on the first 94, 86, 75, 70, 71 and 74 % of the interval (0,s*_N); at T = 0.2, for instance, k(0.5 s*_N) ≥ 0.72 k(0) and k(0.8 s*_N) ≥ 0.30 k(0). Also s*+log(e^{1/T}−1) decreases with T as (3.2a) requires (5.02 at T = 0.2, 2.21 at 0.5, 1.40 at 1, 0.81 at 5, 0.68 at ∞). For large T, s*−log T → 0.68, far below the upper bound c₀ = 5.33 of Corollary 2.
* *Checks with separately written programs.* Two internal AI reviewers (same model, fresh context; not independent) wrote own programs from the text. Reviewer 3 finds log ρ̃(0⁺) = 1.0667(2) (L = 6, T = 0.5), 0.7042(3) (L = 6, T = ∞), 0.8656(2) (L = 8, T = 1), 0.6922(3), 0.6848(6), 0.6820(5) (T = ∞, L = 8, 12, 16) and T k(s*⁻)/r₀ = 0.597, 0.201, 0.369, 0.217, 0.23, 0.234 for the same six cases (internal AI check, not included). Reviewer 6 finds log ρ̃(0⁺) = 0.8651(3), T k = 0.371 (L = 8, T = 1) and 0.7034(5), 0.6923(4), 0.6835(4), 0.6805(3), 0.6757(11) (T = ∞, L = 6, 8, 12, 16, 24), also from a localised start, and checks in **real time** that at s = s*_N the active state is stationary with ψ = −r₀: (ψ+r₀)/r₀ = 0.0000(8), 0.0003(5), −0.0003(3) and T k/r₀ = 0.650(21), 0.369(9), 0.273(8) at T = 0.5, 1, 2 (L = 8; internal AI check, not included).

**Low temperatures.** For T ≤ 0.1 the resolution of log ρ̃ (1–3·10⁻⁴) is not enough. There s* follows from integrating k instead:
 s* = ∫₀¹ dx r₀/k(x), x = ψ/r₀+1 (exact, since dψ = −k ds; it implies s*_N ≥ r₀/k_N(0)).  (5.1)

| T | L | s* from (5.1) | k(s*⁻)/r₀ | k(0)/r₀ (chain) | k(0)/r₀ (direct simulation, L = 16 / 32) | r₀/k(0) |
|---|---|---|---|---|---|---|
| 0.08 | 8 | 7.9(1)·10⁻⁵ | 12250 | 13120 | 19180 / 20300 | 4.93·10⁻⁵ |
| 0.08 | 16 | 4.9(2)·10⁻⁵ | 19870 | 20220 | 19180 / 20300 | 4.93·10⁻⁵ |
| 0.1 | 8 | 5.27(4)·10⁻⁴ | 1912 | 1960 | 2408 / 2487 | 4.02·10⁻⁴ |
| 0.1 | 16 | 4.2(1)·10⁻⁴ | 2287 | 2433 | 2408 / 2487 | 4.02·10⁻⁴ |
| 0.13 | 8 | 0.00318(5) | 296.1 | 331 | 362.1 / 367.8 | 0.00272 |
| 0.13 | 16 | 0.00284(3) | 329 | 363.6 | 362.1 / 367.8 | 0.00272 |
| 0.15 | 8 | 0.00748(5) | 120.3 | 151.2 | 157.9 / 159.7 | 0.00626 |
| 0.15 | 16 | 0.00674(6) | 136.9 | 153.2 | 157.9 / 159.7 | 0.00626 |

These runs need no guide. The best guide exponent decreases with T (see above), and at T = 0.15 it is close to 0: there α = 0.05 already lowers log ρ̃ by 0.013 (L = 16). The guide is needed at high T to represent histories with very small stresses. For T ≤ 0.093 histories of small events die out at s* (Proposition 4, §5.5), and the population has nothing to miss.

As T → 0, s* → r₀/k(0) and k(s*⁻) → k(0): the active phase hardly changes before the transition. Event-chain runs at e = 0 (L = 16, M = 600, three runs each; `data/lowT2_branch.json`) give k(s*⁻)/r₀ = 5.6(1)·10⁵ at T = 0.06 and 9.9(6)·10⁶ at T = 0.05, against k(0)/r₀ = 6.2(3)·10⁵ and 9.2(4)·10⁶. So at the temperatures of arXiv:2305.00219, T ≤ 0.05, the line is s* = r₀/k(0), and the unbiased activity k(0) is all one needs (`code/k0_lowT.py`, rejection-free runs; errors at L = 64: below 2 % for k(0), about 15 % for F):

| T | scalar: k(0), L = 16 / 32 / 64 | s* = r₀/k(0) | k(0)e^{E_c/T} | F | tensorial: k(0), L = 16 / 32 / 64 | s* = r₀/k(0) | k(0)e^{E_c/T} | F |
|---|---|---|---|---|---|---|---|---|
| 0.05 | 2.0·10⁻² / 2.4·10⁻² / 2.5·10⁻² | 8.3·10⁻⁸ | 0.49 | 320 | 2.3·10⁻⁴ / 2.4·10⁻⁴ / 2.3·10⁻⁴ | 8.8·10⁻⁶ | 1.02 | 250 |
| 0.04 | 7.3·10⁻³ / 1.2·10⁻² / 1.2·10⁻² | 1.2·10⁻⁹ | 0.50 | 760 | 2.5·10⁻⁵ / 2.7·10⁻⁵ / 2.7·10⁻⁵ | 5.2·10⁻⁷ | 0.95 | 540 |
| 0.03 | 1.2·10⁻³ / 3.0·10⁻³ / 3.5·10⁻³ | 9.5·10⁻¹³ | 0.50 | 1100 | 5.9·10⁻⁷ / 7.6·10⁻⁷ / 7.6·10⁻⁷ | 4.4·10⁻⁹ | 0.89 | 770 |
| 0.025 | 3.0·10⁻⁴ / 1.0·10⁻³ / 1.3·10⁻³ | 3.3·10⁻¹⁵ | 0.49 | 1800 | 2.8·10⁻⁸ / 4.3·10⁻⁸ / 4.5·10⁻⁸ | 9.4·10⁻¹¹ | 0.86 | 1500 |
| 0.02 | 2.6·10⁻⁵ / 1.9·10⁻⁴ / 2.8·10⁻⁴ | 6.9·10⁻¹⁹ | 0.48 | 2800 | 2.7·10⁻¹⁰ / 6.2·10⁻¹⁰ / 6.7·10⁻¹⁰ | 2.9·10⁻¹³ | 0.84 | 2800 |
| 0.018 | 5.3·10⁻⁶ / 7.4·10⁻⁵ / 1.2·10⁻⁴ | 6.2·10⁻²¹ | 0.47 | 4600 | 2.2·10⁻¹¹ / 5.7·10⁻¹¹ / 6.3·10⁻¹¹ | 1.2·10⁻¹⁴ | 0.81 | 3100 |
| 0.015 | 2.7·10⁻⁷ / 1.0·10⁻⁵ / 2.2·10⁻⁵ | 5.1·10⁻²⁵ | 0.45 | 5300 | 1.0·10⁻¹³ / 5.0·10⁻¹³ / 5.9·10⁻¹³ | 1.9·10⁻¹⁷ | 0.80 | 3700 |

(s*, k(0)e^{E_c/T} and F from L = 64. F = χ_s(0)/k(0) is the Fano factor of K. By linear response k changes by the relative amount s*F between s = 0 and s*; this is below 3·10⁻³ in the whole table.)

* *Distance to the line.* In this range s* lies between 10⁻⁵ and 5·10⁻²⁵. The unbiased dynamics sits extremely close to the transition line, as in hard KCMs, where the transition is at s = 0.
* *How the line leaves the origin.* Let E_c = x_c^{3/2} be the barrier at the threshold x_c of the zero-temperature critical point of arXiv:2305.00219, x_c = 0.281 (scalar) and 0.560 (tensorial). The product k(0)e^{E_c/T} is constant within 10 % (scalar) and 25 % (tensorial) while k(0) itself changes by a factor of 10³ and 4·10⁸. So
 s*(T) ≃ A⁻¹ e^{−(1−E_c)/T}, 1−E_c = 0.851 (scalar), 0.581 (tensorial), A = 0.45–0.50 and 0.80–1.02.  (5.1b)
 So, as far as the data go, the T = 0 critical point fixes how the line starts at (T,s) = (0,0): −T log s* → 1−E_c. (At T ≤ 0.02 the scalar k(0) still grows with L, by a factor of 2.2 from L = 32 to 64 at T = 0.015; the last rows are upper limits for s*.)

### 5.2 k(s) and χ_s on the active branch

k(s)/r₀ at given ψ (`make_tables.py branch` prints all sizes). L = 16, M = 4800 in the first row, 2000–2400 in the next three and 400 in the others:

| ψ/r₀ | s | k/r₀ | s | k/r₀ | s | k/r₀ | s | k/r₀ | s | k/r₀ | log ρ̃ | T k/r₀ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | **T = 0.2** |  | **T = 0.3** |  | **T = 0.5** |  | **T = 1** |  | **T = 2** |  | **T = ∞** |  |
| -1.00 | 0.0278(1) | 28.7 | 0.1176(2) | 5.16 | 0.3609(2) | 1.26 | 0.8582(3) | 0.378 | 1.4599(3) | 0.148 | 0.6826(5) | 0.223 |
| -0.99 | 0.0274(1) | 29.4 | 0.1156(1) | 5.44 | 0.3529(2) | 1.34 | 0.8332(2) | 0.422 | 1.3997(5) | 0.188 | 0.6419(3) | 0.282 |
| -0.98 | 0.0272(1) | 29.9 | 0.1137(1) | 5.36 | 0.3456(1) | 1.43 | 0.8107(3) | 0.456 | 1.3502(6) | 0.216 | 0.6067(7) | 0.309 |
| -0.95 | 0.0260(1) | 30.9 | 0.1081(1) | 5.61 | 0.3257(1) | 1.57 | 0.7522(1) | 0.563 | 1.2309(4) | 0.29 | 0.5199(6) | 0.38 |
| -0.90 | 0.0243(4) | 33.2 | 0.0999(3) | 6.28 | 0.2957(4) | 1.87 | 0.6732(3) | 0.694 | 1.0821(5) | 0.389 | 0.4054(10) | 0.47 |
| -0.80 | 0.0214(2) | 32.8 | 0.0846(3) | 7.06 | 0.2463(3) | 2.3 | 0.5493(3) | 0.911 | 0.8626(3) | 0.53 | 0.2289(4) | 0.647 |
| -0.65 | 0.0169(2) | 33.7 | 0.0655(2) | 8.06 | 0.1859(4) | 2.64 | 0.4062(3) | 1.19 | 0.6225(3) | 0.721 | 0.0300(6) | 0.854 |
| -0.50 | 0.0129(3) | 37.9 | 0.0481(3) | 9.23 | 0.1346(3) | 3.21 | 0.2901(3) | 1.42 | 0.4362(3) | 0.896 | -0.1278(3) | 1.04 |
| -0.25 | 0.0061(5) | 38.7 | 0.0223(4) | 10.8 | 0.0622(3) | 3.8 | 0.1320(2) | 1.75 | 0.1929(2) | 1.17 | -0.3388(5) | 1.34 |
| 0.00 | 0.0000(4) | 39.9 | 0.0001(2) | 11.1 | 0.0002(2) | 4.22 | -0.0001(2) | 2.04 | 0.0001(1) | 1.43 | -0.5094(4) | 1.62 |
| 0.50 | -0.0117(2) | 44.9 | -0.0404(3) | 13.2 | -0.1073(3) | 5.05 | -0.2151(2) | 2.61 | -0.2986(1) | 1.95 |  |  |
| 1.00 | -0.0217(4) | 46.5 | -0.0770(6) | 14.4 | -0.1995(6) | 5.72 | -0.3888(4) | 3.15 | -0.5268(2) | 2.45 |  |  |

![Figure 2](figures/fig2_activity.png)

*Figure 2. Biased activity k(s) of both models, in units of r₀/T, at T = 0.3, 1 and ∞. The vertical lines are the jumps at s*(T). Orange triangles at T = 0.3: tensorial model, L = 16.*

* The curves for L = 8, 12, 16 coincide within a few per cent for T ≥ 0.5, except close to s*, where they agree within the error of k (about 10 %, §5.1). At T = 0.2 and 0.3 they differ by up to 15 %.
* *Exact check at ψ = 0.* There s must be 0 and k must be k(0), whatever the guide. The table has k/r₀ = 39.9, 11.1, 4.22, 2.04, 1.43 at T = 0.2, 0.3, 0.5, 1, 2; a direct simulation gives 41.9, 11.5, 4.25, 2.05, 1.43 (`data/k0_table.json`, L = 16). So with M = 400 k is low by 5 and 4 % at the two lowest temperatures and right within 1 % at the others.
* *Consistency.* ψ is convex, so between two rows Δψ/Δs must lie between the two values of k (`code/consist.py`). For the rows ψ/r₀ = −1 (M = 4800), −0.99, −0.98 and −0.95 (M = 2000–2400) it does in 53 of the 54 intervals for T = 0.2, 0.3, 0.5, 1, 2, ∞, within two standard errors. The exception (T = 0.2, L = 16) involves a difference of s of 0.001.
* *Global check of k.* Because dψ = −k ds, the k of the table must satisfy s*_N = ∫₀¹dx r₀/k, x = ψ/r₀+1 (formula (5.1)), while the s*_N measured directly comes from log ρ̃ and does not use k. The ratio of the integral to s*_N is 0.97–1.03 at T = 0.2 and 0.3 and 0.99–1.005 at T = 0.5, 1, 2 and ∞ (L = 8, 12, 16; `consist.py integral scalar`; at T = ∞ the change of log ρ̃ between ψ = 0 and −r₀ takes the place of s*_N). So at T ≥ 0.5 k is right within 1 % on average over the branch. This test was proposed by reviewer 16.
* *How k approaches s*.* At high T k falls steeply just before s*: T k/r₀ = 0.38, 0.31, 0.28, 0.22 at e = 0.05, 0.02, 0.01, 0 (T = ∞, L = 16). Write κ = T k/r₀ and κ₀ for its value at e = 0⁺. The rows with ψ/r₀ ≤ −0.95 follow e ≈ c κ(κ−κ₀) with c = 0.44–0.56 at T = 1, 0.6–0.8 at T = 2 and 0.6–0.9 at T = ∞ (L = 8, 12, 16). So k is linear in e only for e ≪ κ₀², and for larger e it looks like the square-root law k ∝ (ψ+r₀)^{1/2} of a continuous freezing transition (§5.10, control (C)). This steep part is no sign that k(s*⁻) goes to zero. In the mean-field version of §5.8, where the jump is proved, the same law holds with c = 0.44–0.51 at T = 1 and 0.87–0.97 at T = ∞ (`code/meanfield_branch.py`, e ≤ 0.07).
* k(s) decreases smoothly from k(0) to a **finite** value k(s*⁻), and then k = 0 for s > s*. The jump is about 73 % of k(0) at T = 0.2 and 19 % at T = 1 (§5.1). It vanishes in units of k(0) for T → ∞ only because the natural scale of k near the transition is r₀/T there: T·k(s*⁻)/r₀ tends to a finite limit, about 0.24 for L ≥ 24.
* χ_s = −∂k/∂s inside the active phase, from a fit to the table, is finite and shows no size-dependent peak. So no second transition is seen for 0 < s < s* on this grid of s values and for L ≤ 16, nor for s < 0 down to ψ = +r₀ (for lower T and larger |s| see §5.6). The fits are good (χ²/dof ≤ 1) except at T = 2, where the statistical errors are very small and the polynomial is too stiff (χ²/dof up to 6).

| T | L | ψ/r₀ = -1.00 | ψ/r₀ = -0.95 | ψ/r₀ = -0.80 | ψ/r₀ = -0.50 | ψ/r₀ = 0.00 | s = 0, direct (L = 16) | χ²/dof |
|---|---|---|---|---|---|---|---|---|
| 0.2 | 8 | — | 600(200) | 520(90) | 420(30) | 390(40) |  | 0.5 |
| 0.2 | 12 | — | — | 470(90) | 450(30) | 440(40) |  | 0.4 |
| 0.2 | 16 | — | 1000(200) | 400(100) | 350(30) | 360(40) | 369(5) | 0.4 |
| 0.3 | 8 | — | 57(5) | 60(2) | 50.6(8) | 45(1) |  | 0.3 |
| 0.3 | 12 | — | 66(6) | 61(2) | 50.4(9) | 45(1) |  | 0.4 |
| 0.3 | 16 | — | 60(6) | 63(2) | 50.8(9) | 44(2) | 45.1(7) | 0.4 |
| 0.5 | 8 | 6(1) | 7.9(3) | 8.32(8) | 8.14(6) | 8.03(9) |  | 0.3 |
| 0.5 | 12 | — | 7.7(3) | 8.56(9) | 8.19(6) | 7.78(9) |  | 0.6 |
| 0.5 | 16 | 6(1) | 8.2(3) | 8.55(8) | 8.17(6) | 7.9(1) | 7.84(8) | 0.5 |
| 1 | 8 | 1.58(1) | 1.72(2) | 1.780(5) | 2.017(6) | 2.435(8) |  | 0.2 |
| 1 | 12 | 1.61(1) | 1.73(2) | 1.786(5) | 2.021(6) | 2.433(8) |  | 0.2 |
| 1 | 16 | 1.62(2) | 1.73(2) | 1.788(5) | 2.026(6) | 2.44(1) | 2.43(2) | 0.3 |
| 2 | 8 | 0.413(2) | 0.590(6) | 0.744(3) | 0.990(5) | 1.483(6) |  | 4.5 |
| 2 | 12 | 0.427(2) | 0.602(7) | 0.742(3) | 0.986(5) | 1.485(7) |  | 5.4 |
| 2 | 16 | 0.425(2) | 0.605(6) | 0.746(3) | 0.985(5) | 1.483(7) | 1.47(2) | 6.4 |
| ∞ | 8 | 0.778(8) | 0.93(2) | 0.966(7) | 1.234(6) | 1.82(5) |  | 0.9 |
| ∞ | 12 | 0.778(9) | 0.92(1) | 0.980(8) | 1.233(6) | 1.75(5) |  | 0.8 |
| ∞ | 16 | 0.793(8) | 0.93(1) | 0.973(7) | 1.242(6) | 1.81(4) |  | 1.0 |

### 5.3 Finite observation time: when does the law of K have two peaks?

**Method.** Trajectories start in the unbiased steady state, every walker from a different configuration. For every point (T, L, t) we combine 30 runs of guided cloning (66 for the longest times at L = 6) with three kinds of guides: for histories that stay active, for histories that freeze at once, and for histories that freeze after a prescribed fraction of the observation time. Each run gives an unbiased estimate of the whole law of K, so the runs are averaged bin by bin; no guide is selected. s_eq(N,t) is the bias at which the two sides of the deepest minimum of P_s(K) have equal weight. The estimates have heavy tails, and undersampling makes a minimum too deep. Therefore we quote a range a–b for the depth of the minimum: b uses the mean over the runs, a the largest single run at the minimum. A point is called "two peaks" only if a ≥ 3 in at least 95 % of the bootstrap samples, also without the runs of largest weight. It is put in brackets if one run carries more than half of the weight of one side. "One peak" means that at no s two maxima of equal weight are separated by a minimum deeper than 1.5. Everything else is "undecided". Runs, populations, exact criteria, errors, and checks against brute force and against a separately written program of an internal AI reviewer are in Appendix E.1.

| T | r₀t | L = 6: s_eq; depth | L = 8: s_eq; depth | L = 12: s_eq; depth | K_fr/N | K_act/N | T k_act/r₀ | U |
|---|---|---|---|---|---|---|---|---|
| 0.3 | 2.5 | one peak | undecided |   |  | | |  |
| 0.3 | 5 | undecided | undecided |   |  | | |  |
| 0.3 | 10 | undecided | [0.1802(188); 16–26] |   | 5.1(9) | 19.3(6) | 0.580(18) | 0.53 |
| 0.3 | 20 | [0.1573(67); 23–34] | [0.1542(24); 40–53] | [0.1545(30); 105–110] | 3.0(2) | 62.0(12) | 0.930(17) | 0.65 |
| 0.3 | 40 | [0.1443(10); 36–47] | [0.1401(10); 67–75] |   | 3.3(1) | 156.4(17) | 1.173(12) | 0.66 |
| 0.3 | ∞ (§5.1) | **0.1266** | **0.1216** | **0.1185** |  |  | **1.464** | 0.67 |
| 0.5 | 10 | one peak | undecided |   |  | 6.0 | 0.301 |  |
| 0.5 | 20 | undecided | undecided |   |  | | |  |
| 0.5 | 40 | [0.4229(10); 10–17] | [0.4171(19); 23–30] |   | 5.2(3) | 33.7(4) | 0.421(5) | 0.64 |
| 0.5 | 80 | [0.3998(13); 27–34] | [0.3955(12); 46–54] | [0.3924(30); 124–132] | 6.2(7) | 79.8(12) | 0.499(7) | 0.66 |
| 0.5 | 160 | [0.3889(10); 45–52] | 0.3833(10); 69–78 |   | 6.3(3) | 179.1(15) | 0.560(5) | 0.67 |
| 0.5 | ∞ (§5.1) | **0.3735** | **0.3669** | **0.3622** |  |  | **0.592** | 0.67 |
| 1 | 40 | undecided | one peak |   |  | 7.9 | 0.196 |  |
| 1 | 80 | undecided | undecided |   |  | | |  |
| 1 | 160 | [0.9060(41); 7–12] | [0.9011(11); 24–36] |   | 7.8(1) | 46.4(5) | 0.290(3) | 0.65 |
| 1 | 320 | [0.8937(10); 21–34] | [0.8855(78); 45–53] | [0.8809(30); 113–117] | 13.1(17) | 105.9(7) | 0.331(2) | 0.66 |
| 1 | 640 | [0.8854(10); 37–46] | [0.8768(10); 66–73] |   | 13.7(18) | 223.8(10) | 0.350(2) | 0.67 |
| 1 | ∞ (§5.1) | **0.8744** | **0.8658** | **0.8601** |  |  | **0.360** | 0.67 |
| 2 | 80 | one peak | one peak |   |  | 8.4 | 0.211 |  |
| 2 | 160 | undecided | undecided |   |  | | |  |
| 2 | 320 | undecided | [1.5040(15); 15–26] |   | 10.7(5) | 37.6(3) | 0.235(2) | 0.65 |
| 2 | 640 | [1.4965(44); 5–22] | [1.4881(12); 38–45] | [1.4831(32); 82–87] | 12.0(8) | 79.9(7) | 0.250(2) | 0.66 |
| 2 | 1280 | 1.4894(10); 21–34 | [1.4794(19); 52–61] |   | 15.8(11) | 170.7(11) | 0.267(2) | 0.67 |
| 2 | ∞ (§5.1) | **1.4785** | **1.4681** | **1.4623** |  |  | **0.284** | 0.67 |
| 5 | 160 | one peak | one peak |   |  | 8.4 | 0.264 |  |
| 5 | 320 | undecided | undecided |   |  | 10.1 | 0.159 |  |
| 5 | 640 | undecided | undecided |   |  | | |  |
| 5 | 1280 | undecided | [2.3570(10); 17–23] | [2.3516(107); 45–61] | 12.0(4) | 55.5(8) | 0.217(3) | 0.66 |
| 5 | 2560 | [2.3572(10); 12–23] | [2.3471(10); 38–45] |   | 14.2(15) | 115.2(6) | 0.225(1) | 0.66 |
| 5 | ∞ (§5.1) | **2.3449** | **2.3337** | **2.3267** |  |  | **0.243** | 0.67 |

![Figure 3](figures/fig3_law_of_K.png)

*Figure 3. Law of K at the bias of equal weight (one peak: at the maximum of χ_s) for increasing observation time, L = 8.*

("s_eq; a–b": a–b is the depth of the minimum in ln P. Brackets: one run carries more than half of one side. K_fr, K_act: mean K on the two sides at s_eq for the larger of the sizes 6, 8 that has an entry; if the peak is single, its position at the maximum of χ_s. U = 1−⟨d⁴⟩/(3⟨d²⟩²), d = K−⟨K⟩, is the Binder cumulant at s_eq; two sharp peaks of equal weight give 2/3. Last row for each T: the event chain, t = ∞.)

1. **One peak at short times, two peaks at long times, at every T.** At the shortest times of the table P(K) has a single peak (L = 6: T = 0.3, 0.5, 2, 5; L = 8: T = 1, 2, 5; the other cases are undecided). At the longest times, r₀t = 40, 160, 640, 1280, 2560, it has two peaks at all five temperatures and both sizes. At L = 12 we computed one long time for each T (r₀t = 20, 80, 320, 640, 1280), and there are two peaks at all five temperatures.
2. **When the second peak appears.** Depth of the minimum for equal r₀t at all temperatures (a–b as above; here a is also the smallest value obtained when the run with the largest weight on either side is left out):

L = 6

| r₀t | T = 0.3 | T = 0.5 | T = 1 | T = 2 | T = 5 |
|---|---|---|---|---|---|
| 2.5 | one peak |   |   |   |   |
| 5 | undecided |   |   |   |   |
| 10 | 0–4 | one peak |   |   |   |
| 20 | 23–34 | 0–4 |   |   |   |
| 40 | 35–47 | 10–17 | 0–3 |   |   |
| 80 |   | 26–34 | 0–2 | one peak |   |
| 160 |   | 45–52 | 6–12 | 0–4 | one peak |
| 320 |   |   | 21–34 | 1–10 | undecided |
| 640 |   |   | 37–46 | 5–22 | undecided |
| 1280 |   |   |   | 21–34 | 0–6 |
| 2560 |   |   |   |   | 12–23 |

L = 8

| r₀t | T = 0.3 | T = 0.5 | T = 1 | T = 2 | T = 5 |
|---|---|---|---|---|---|
| 2.5 | 0–7 |   |   |   |   |
| 5 | 2–7 |   |   |   |   |
| 10 | 12–26 | undecided |   |   |   |
| 20 | 40–53 | 3–10 |   |   |   |
| 40 | 67–75 | 23–30 | one peak |   |   |
| 80 |   | 46–54 | 2–8 | one peak |   |
| 160 |   | 69–78 | 24–36 | 0–2 | one peak |
| 320 |   |   | 45–53 | 15–26 | undecided |
| 640 |   |   | 66–73 | 36–45 | 0–9 |
| 1280 |   |   |   | 49–61 | 16–23 |
| 2560 |   |   |   |   | 37–45 |

 Freezing is not free of events. Before all stresses are small enough, a history that freezes at once has made K_fr/N ≈ 3–5 events per site at T = 0.3, 5–6 at T = 0.5, 8–14 at T = 1, 11–16 at T = 2 and 12–14 at T = 5 (L = 8). At T ≥ 0.5 this number grows slowly with t. An active history makes k_act·t events per site. The two kinds of histories can be told apart by K only when k_act·t is several times larger than K_fr/N, which defines a time t₂(T). At L = 8, r₀t₂ lies below 10, below 40, in 40–160, 80–320 and 160–1280 for T = 0.3, 0.5, 1, 2, 5; at L = 6 in 2.5–20, 10–40, below 160, 80–640 and 160–2560. At high T the biased dynamics depends on time only through r₀t/T (after the factor e^{−N r₀ t} is taken out, the generator divided by r₀/T has a limit for T → ∞ at fixed s−log T). So r₀t₂ ∝ T there; the intervals at T ≥ 1 agree with this, but they are wide.
3. **The temperature at which the two peaks merge is not a critical temperature of the model.** Read the table along a row. At r₀t = 40 and L = 8 there are two well separated peaks at T = 0.3 and 0.5 and one peak at T = 1. At r₀t = 160 they are well separated up to T = 1, at T = 2 it is undecided (depth 0–2), and at T = 5 there is one peak. At r₀t = 640 they are well separated at T = 2. So at a fixed observation time the criterion "bimodality disappears" returns a temperature T₂(t), defined by t₂(T₂) = t, and it moves up when t grows. By the scaling argument T₂ grows in proportion to r₀t and has no finite limit; the data cover T ≤ 5 only. After t → ∞, the limit in which the question is posed, two peaks remain at every T studied.
4. **The minimum gets deeper with N and with t.** For L = 6, 8, 12 it is 23–34, 40–53, 105–110 at T = 0.3, r₀t = 20; 27–34, 46–54, 124–132 at T = 0.5, r₀t = 80; 21–34, 45–53, 113–117 at T = 1, r₀t = 320; 5–22, 38–45, 82–87 at T = 2, r₀t = 640; 0–6 (undecided), 17–23, 45–61 at T = 5, r₀t = 1280. Divided by N these numbers hardly depend on the size (e.g. 0.7–0.9 per site at T = 0.5 and 0.6–0.9 at T = 1): the minimum gets deeper in proportion to N. (At T = 5 this time is too close to the one at which the peaks separate; there the depth per site still grows: 0–0.17, 0.27–0.36, 0.31–0.42.) These are upper values, but the trend is far larger than the uncertainty. Trajectories that are active during a part of the time are suppressed the more strongly, the larger N is. The heuristic argument below gives a depth N α₊[ℓ−1−log ℓ], ℓ = k_act(s_eq−s*_N)t/α₊, which is proportional to N and grows with log t; with the measured s_eq it gives 12, 25, 83 (T = 0.3, r₀t = 20) and 16, 34, 95 (T = 1, r₀t = 320) for L = 6, 8, 12 (`finite_law_tables.py heur`). So the formula has the right trend. It is too small, by a factor of 1.1–2.1 at L = 12 or T ≤ 1 and L = 8, and up to 2–4 at L = 6 and at high T (more only at the shortest time with two peaks, T = 0.3, r₀t = 10).
5. **Approach to t = ∞.** s_eq decreases with t towards the transition point s*_N of the event chain, from above, at every T and N, while the activity of the active side grows towards k(s*⁻). Extrapolated to t = ∞ with formula (5.1a) below (α₊ measured independently, s_∞ and τ_f fitted for each T and N; all entries of the table, also those in brackets, with their errors), the finite-time data alone give

| T | L | r₀t used | α₊ | s_∞ (fit) | χ²/dof | s*_N (event chain) |
|---|---|---|---|---|---|---|
| 0.3 | 6 | 20, 40 | 0.88 | 0.1262(60) | – | 0.1266 |
| 0.3 | 8 | 10, 20, 40 | 0.90 | 0.1219(25) | 0.0 | 0.1216 |
| 0.5 | 6 | 40, 80, 160 | 0.84 | 0.3703(12) | 1.7 | 0.3735 |
| 0.5 | 8 | 40, 80, 160 | 0.85 | 0.3654(13) | 0.2 | 0.3669 |
| 1 | 6 | 160, 320, 640 | 0.78 | 0.8726(18) | 0.0 | 0.8744 |
| 1 | 8 | 160, 320, 640 | 0.79 | 0.8633(13) | 0.0 | 0.8658 |
| 2 | 6 | 640, 1280 | 0.73 | 1.4764(48) | – | 1.4785 |
| 2 | 8 | 320, 640, 1280 | 0.74 | 1.4629(19) | 0.7 | 1.4681 |
| 5 | 8 | 1280, 2560 | 0.71 | 2.3295(22) | – | 2.3337 |

 At T = 0.3 this agrees with the event chain. At T ≥ 0.5 all extrapolated values lie below the event chain, by 0.0015–0.005, which is up to 2.7 standard errors. (5.1a) contains only the leading term in log t/t, so a small systematic deviation is no surprise; but it means that the finite-time data alone fix s*_N only to about 0.005.

**Why s_eq approaches s*_N slowly (heuristic).** At s = s*_N active histories have weight e^{−N r₀ t} up to a constant factor. Frozen histories have the same exponential factor, but they pay for the cooling: to survive a time t without being cut off by the factor e^{−r₀Xt/T}, the cost must fall as X ~ T/(r₀t). Near zero stress the event chain has no scale (§5.5), so the weight of the cooling is a power law, Z_fr·e^{N r₀ t} ~ t^{−α₊N}, where Λ(α₊N) = e^{s}/T, α₊ > ½ and Λ(αN) is the growth rate of the localised state (§5.5). From the measured Λ (`code/alpha_plus.py`, L = 8): α₊ = 0.90, 0.85, 0.79, 0.74, 0.68 at s = s*(T) for T = 0.3, 0.5, 1, 2, ∞. Equal weights then require

 s_eq(N,t)−s*_N ≈ α₊ log(t/τ_f)/(k(s*⁻) t),  (5.1a)

with a microscopic time τ_f. The exponent can be tested without any fit: runs with freezing guides at fixed s (`code/freeze_exponent.py`, `data/freeze_exponent.json`) give

| L | T | s | r₀t | ln(Z_fr e^{N r₀ t})/N | K_fr/N | slope/N (last three times) | −α₊ |
|---|---|---|---|---|---|---|---|
| 6 | 0.5 | 0.47 | 40, 80, 160, 320, 640 | -2.43(2), -3.04(2), -3.68(1), -4.13(7), -4.70(4) | 4.1, 4.5, 4.7, 5.0, 5.2 | -0.73(3) | −0.86 |
| 6 | 1 | 0.97 | 100, 200, 400, 800, 1600 | -2.22(2), -2.68(3), -2.95(10), -3.67(3), -4.10(8) | 6.1, 6.1, 6.7, 8.0, 8.8 | -0.80(9) | −0.81 |
| 6 | 2 | 1.56 | 250, 500, 1000, 2000, 4000 | -2.06(3), -2.53(1), -2.98(2), -3.42(1), -3.83(2) | 6.7, 7.6, 10.0, 9.3, 8.5 | -0.61(2) | −0.77 |
| 8 | 0.5 | 0.47 | 40, 80, 160, 320, 640 | -2.62(2), -3.21(5), -3.81(6), -4.41(3), -5.07(3) | 4.1, 4.9, 4.6, 5.4, 5.0 | -0.93(4) | −0.87 |
| 8 | 1 | 0.97 | 100, 200, 400, 800, 1600 | -2.38(1), -2.85(3), -3.43(4), -3.87(2), -4.43(3) | 6.0, 6.4, 8.2, 6.9, 7.6 | -0.73(3) | −0.83 |
| 8 | 2 | 1.56 | 250, 500, 1000, 2000, 4000 | -2.20(3), -2.72(1), -3.11(3), -3.62(5), -3.99(6) | 7.1, 7.1, 7.5, 8.8, 9.1 | -0.65(4) | −0.79 |

The slopes lie between −0.61 and −0.93, against −α₊ = −0.77 … −0.87. The size is right within about 20 %, but four of the six slopes differ from −α₊ by 3–8 of their errors, all on the side of a slower decay. Reviewer 8's own runs give −0.73 and −0.76 (L = 6, T = 1; expected −0.81). So the power law is not yet reached exactly at these times, and (5.1a) is a leading-order estimate, not a precise formula.

By the same argument a history that is active until t₁ and freezes then has the weight exp N{(s*_N−s)k t₁−α₊ log(1+(t−t₁)/τ_f)}. The exponent is a convex function of t₁, so only the ends t₁ = 0 and t₁ = t survive at large N. This is the reason for the two peaks and for a minimum whose depth grows with N.

**Population.** The scatter of ln Z between runs with the same guide is the main source of error. On the frozen side the variance of the ln-weights between runs with the same guide is between 4 and 90 (L = 8), on the active side mostly between 1 and 5. So one or a few runs carry the weight of a side, which is why most entries are in brackets. The error of s_eq stays small because the ln-weights are divided by N t Δk.

*χ_s.* For two narrow peaks of equal weight at distance Δk, χ_max = N t Δk²/4. So χ_max ∝ N t follows from the two peaks and is not separate evidence. In the data r₀χ_max and N r₀t Δk²/4 agree within 8 % or better (151 and 150, 433 and 431, 1100 and 1100 at T = 1, L = 8, r₀t = 160, 320, 640).

### 5.4 Independent check of the biased averages

At L = 4, T = 0.5, r₀t = 1, from the start σ = 0.2(−1)^{x+y}, three programs were compared at 11 values of s ∈ (0,1] (`code/crosscheck.py`, `code/tps.py`, `data/crosscheck_L4.txt`): brute-force reweighting of 3·10⁷ trajectories, transition-path sampling with replica exchange in s (own numba code; forward shooting), and guided cloning.

| s | log Z: brute force | TPS | guided cloning | k/r₀: brute force | TPS | guided cloning |
|---|---|---|---|---|---|---|
| 0.000 | 0.000(1) | 0.000(1) |  | 3.525(1) | 3.528(3) |  |
| 0.027 | -1.496(1) | -1.497(1) | -1.514(18) | 3.296(1) | 3.297(2) | 3.279(8) |
| 0.078 | -3.976(1) | -3.979(3) | -3.991(12) | 2.897(1) | 2.894(4) | 2.882(8) |
| 0.142 | -6.738(1) | -6.744(6) | -6.747(5) | 2.433(1) | 2.431(3) | 2.432(4) |
| 0.219 | -9.440(1) | -9.453(8) | -9.443(8) | 1.980(1) | 1.975(5) | 1.977(3) |
| 0.306 | -11.915(4) | -11.931(12) | -11.907(5) | 1.588(3) | 1.578(7) | 1.586(2) |
| 0.403 | -14.110(11) | -14.122(19) | -14.101(3) | 1.277(7) | 1.262(7) | 1.269(2) |
| 0.508 | -16.041(27) | -16.033(26) | -16.012(3) | 1.040(14) | 1.018(5) | 1.028(1) |
| 0.620 | -17.747(60) | -17.697(29) | -17.677(5) | 0.865(24) | 0.831(5) | 0.836(1) |
| 0.740 | -19.273(116) | -19.152(28) | -19.136(3) | 0.735(37) | 0.686(8) | 0.688(1) |
| 0.867 | -20.658(199) | -20.429(34) | -20.402(4) | 0.637(48) | 0.573(11) | 0.570(1) |
| 1.000 | -21.931(304) | -21.552(51) | -21.511(4) | 0.562(53) | 0.480(12) | 0.475(1) |

They agree. (Beyond s ≈ 0.6 brute force has fewer than 300 effective samples.) TPS does **not** converge for larger systems or times: at L = 6, T = 0.5, r₀t = 9.2 it returns log Z(0.51) = −599 (`data/tps_L6.json`), below the exact lower bound −587, which is the weight of the history without any event; at r₀t = 1–2 hot and cold starts differ. The early part of a trajectory cannot be repaired by forward shooting, and backward shooting does not exist for irreversible dynamics. So path sampling checks the code, not the thermodynamic limit.

### 5.5 What could close the jump, and why it stays open at the sizes studied

By Theorem 1 the singularity at s*(T) has no end. But the jump at s*(T) could still be absent above some temperature: then k(s) → 0 continuously as s → s*⁻. Suppose that this is so. Then close to s* the dominant histories have a small mean cost u = X/N, and almost all sites are quiet for times ~1/k and must have |σ_i| ≲ ε ~ Tk/r₀. What can such histories look like? (These are scaling arguments, not a proof.)

(i) *Rare bursts of large events.* A burst starts with an event of size δ ~ 1 in a quiet region and must end with all stresses in its neighbourhood within ε again. The last event has two continuous random numbers (δ,Ψ), and by (K2) they have to hit a target of area ~ε². So the weight of such bursts per site and time is ∝ r₀ε² ∝ k², much less than k: a dilute gas of them cannot sustain its own density. Returns through a cascade of smaller and smaller events are more frequent; whether they matter is decided by (ii).

(ii) *Localised trajectories*: all events are small, δ ~ ε. Near zero stress the chain is scale invariant (cost X = (3/2)Σ|σ_i|, constant density e^{−1} of kicks), so these trajectories have the same weight at every scale and evade the counting of (i). They are the critical competitor.

(iii) *Persistent active droplets* in a quiet background. A droplet that fills a finite fraction of the system is ordinary phase coexistence, as at any first-order transition. A continuous transition would need a *dilute gas* of droplets of fixed size whose density n → 0 as s → s*⁻ (as in directed percolation). The elastic kernel makes this expensive. A droplet whose plastic strain fluctuates by Q changes the stress at distance r by ~|Q|/r², and every quiet site there pays the extra escape rate (3r₀/2T)|σ|. The sum over the background is ∝ |Q|Σ_r r^{−2} ~ |Q| log(1/n) if the droplets have distance ~n^{−1/2}. The background cannot screen it, because it rarely yields. So the cost per droplet grows without bound as n → 0, if Q keeps fluctuating. A droplet could avoid the cost by events that compensate each other (Q ≈ 0). But Q has two components, so a compensating event must hit a target of area ~log(1/n)^{−2} within a time ~1/log(1/n) after the first event. The weight of such pairs, and with it the gain of a compensated droplet, vanishes like log(1/n)^{−3}. So neither kind can be sustained at arbitrarily small density.

**One T-independent calculation decides about (ii).** Let ρ̃_loc be the growth rate per event of the scale-invariant chain, and let log ρ̃(u) be the growth rate of trajectories confined at cost u = X/N.
* *Exact symmetry.* Functions X^{−a}φ(shape) are reproduced with a factor Λ(a). The chain operator is X^{−1}P with P symmetric with respect to Lebesgue measure on the (N−1)-dimensional space of zero total stress. Transposition gives Λ(a) = Λ(N−a). As log Λ is convex, log ρ̃_loc = min_a log Λ(a) = log Λ(N/2). This number does not depend on T.
* *Slope at u = 0.* To first order in u the weight of an event changes by (3/(2T)+1)|σ_j| − δ sgn σ_j − (3/(4T)−¼)Σσ²/Σ|σ| (expand r_j/r₀, e^{−z} and X in |σ|). Hence
 log ρ̃(u) = log ρ̃_loc + (2/3)(A+B/T)u + O(u²),  (5.2)
 A = ⟨|σ_j|−δ sgn σ_j⟩/m + ⟨Σσ²/Σ|σ|⟩/(4m), B = (3/2)⟨|σ_j|⟩/m − (3/4)⟨Σσ²/Σ|σ|⟩/m, m = mean |σ|,
 with averages in the localised biased chain (j = yielding site, δ = its kick). A and B do not depend on T either.

Measured values (`code/loc.c`, `code/localised_slope.py`: guide exponent N/2, every state rescaled to X = N after each event, no walls), with a population series:

| L | population M | log ρ̃_loc = log Λ(N/2) | A | B |
|---|---|---|---|---|
| 6 | 2000 | 0.6136(17) | 0.595(32) | 1.234(28) |
| 6 | 8000 | 0.6172(8) | 0.572(34) | 1.264(34) |
| 8 | 2000 | 0.5851(9) | 0.659(27) | 1.224(18) |
| 8 | 8000 | 0.5876(6) | 0.692(26) | 1.231(5) |
| 12 | 1500 | 0.5657(6) | 0.663(12) | 1.181(2) |
| 12 | 6000 | 0.5702(7) | 0.687(7) | 1.244(21) |
| 16 | 1000 | 0.5560(9) | 0.668(10) | 1.166(12) |
| 16 | 4000 | 0.5598(5) | 0.704(11) | 1.198(20) |
| 24 | 600 | 0.5441(11) | 0.686(21) | 1.094(15) |
| 24 | 2400 | 0.5489(9) | 0.722(10) | 1.130(15) |
| 32 | 300 | 0.5332(8) | 0.689(6) | 1.076(9) |
| 32 | 1200 | 0.5393(9) | 0.729(21) | 1.101(9) |

A separately written program (internal AI reviewer 3, who proposed this formulation) gave A = 0.6–0.7 and B = 1.2 for L = 6–16. A shows no decrease with L, B decreases slowly (1.26 → 1.10 from L = 6 to 32), and larger populations raise both for L ≥ 8. Both are far from zero.

*What follows.* A > 0 and B > 0, so log ρ̃(u) **increases from u = 0 at every T > 0**: the localised state is a local minimum of the growth rate, never the best one, and ρ̃(0⁺) > ρ̃_loc. For N → ∞ at fixed u this is what a first-order transition needs, apart from (iii). At finite N slightly more is needed. Near X = 0 the biased stationary measure behaves like X^{Δν−1}dX, where Δν is the length of the interval of exponents with Λ(ν) < ρ̃(0⁺), and k_N(s*⁻) > 0 requires ⟨N/X⟩ < ∞, i.e. Δν > 1. (There are one-variable chains with ρ̃_loc < ρ̃(0⁺) but Δν < 1, in which k vanishes continuously.) In our models one event changes log X by O(1/N), so Δν ∝ N; we find Δν ≈ 0.4N at T = ∞, where it is smallest (`code/local_exponent.py`; only exponents ν ≤ N/2 are used and the rest follows from the symmetry Λ(ν) = Λ(N−ν), because for stronger guides the population is too small: the measured values then lie below the symmetric ones).

*Every temperature from finitely many.* c(T) := log ρ̃(0⁺;T) = s*_N − log T need not be simulated at each T. The exact inequalities (F2) and (3.2a) read c(T) ≥ −log[T(1−e^{−1/T})], c(T) ≥ c(T₂)+log η(T₂)−log η(T) for T < T₂ with η = T(e^{1/T}−1), and c(T) ≥ c(T₁)−(1/T₁−1/T)−log(T/T₁) for T > T₁. With the measured values (minus two standard errors) they bound c(T) from below on the whole axis (`code/all_T.py`):

| L | simulated T | smallest lower bound of log ρ̃(0⁺;T) over all T > 0 | at T | log ρ̃_loc | margin |
|---|---|---|---|---|---|
| 8 | 0.3, 0.5, 0.7, 1, 1.3, 1.6, 2, 3, 5, 10, ∞ | 0.643 | 10.59 | 0.588(1) | 0.055 |
| 12 | 0.3, 0.5, 0.7, 1, 1.3, 1.6, 2, 3, 5, 10, ∞ | 0.636 | 10.60 | 0.572(1) | 0.065 |
| 16 | 0.3, 0.5, 0.7, 1, 1.3, 1.6, 2, 3, 5, 10, ∞ | 0.634 | 10.60 | 0.561(1) | 0.073 |
| 20 | 0.3, 0.5, 1, 2, 5, ∞ | 0.564 | 1.16 |  |  |
| 24 | 0.3, 0.5, 0.7, 1, 1.3, 1.6, 2, 3, 5, 10, ∞ | 0.632 | 10.60 | 0.550(1) | 0.081 |
| 32 | 0.3, 0.5, 0.7, 1, 1.3, 1.6, 2, 3, 5, 10, ∞ | 0.631 | 10.57 | 0.541(1) | 0.090 |

With 11 simulated temperatures the bound exceeds log ρ̃_loc at **every** T ∈ (0,∞], by 0.055 at L = 8 and by more at larger L, up to 0.090 at L = 32. No interpolation in T is involved: apart from the errors of the simulated numbers, ρ̃(0⁺;T) > ρ̃_loc holds for all temperatures. For T < 0.7 the active branch is not even needed, because (F2) alone gives c(T) > 0.63.

*Gap at T = ∞*, where it is smallest (log ρ̃(0⁺) decreases with T):

| L | log ρ̃_loc (largest M) | log ρ̃_loc (M → ∞) | log ρ̃(0⁺), T = ∞ | gap | log ρ̃(0⁺), T = 1 | gap |
|---|---|---|---|---|---|---|
| 6 | 0.6172(8) | 0.6185(12) | 0.7033(7) | **0.085(1)** | 0.8744(5) | **0.256(1)** |
| 8 | 0.5876(6) | 0.5884(9) | 0.6925(8) | **0.104(1)** | 0.8658(3) | **0.277(1)** |
| 12 | 0.5702(7) | 0.5717(9) | 0.6848(4) | **0.113(1)** | 0.8601(2) | **0.288(1)** |
| 16 | 0.5598(5) | 0.5611(7) | 0.6826(5) | **0.122(1)** | 0.8582(3) | **0.297(1)** |
| 24 | 0.5489(9) | 0.5505(12) | 0.6802(4) | **0.130(1)** | 0.8569(4) | **0.306(1)** |
| 32 | 0.5393(9) | 0.5414(12) | 0.6802(6) | **0.139(1)** | 0.8564(2) | **0.315(1)** |

*Direct check: growth rate at finite u.* Trajectories confined to a window ±12 % around the mean cost u (`code/windows_scalar.py`; the walls lower the maximum of log ρ̃ by 0.013–0.03 at L = 12 and 0.005–0.011 at L = 16; M = 600, 400 and 200 for L = 12, 16 and 24, which is too small at L = 24: there the values at u ≤ 0.36 lie below those of L = 16. So the growth of the gap with L is seen in the runs without walls only, tables above):

T = ∞

| u | log ρ̃(u), L = 12 | log ρ̃(u), L = 16 | log ρ̃(u), L = 24 |
|---|---|---|---|
| 0.7 | 0.4099(3) | 0.4228(3) | 0.4348(5) |
| 0.55 | 0.5398(2) | 0.5488(7) | 0.5563(4) |
| 0.45 | 0.6042(2) | 0.6112(7) | 0.6136(18) |
| 0.36 | 0.6472(3) | 0.6524(4) | 0.6510(5) |
| 0.3 | 0.6656(4) | 0.6687(4) | 0.6650(7) |
| 0.25 | 0.6723(6) | 0.6759(5) | 0.6684(10) |
| 0.2 | 0.6668(5) | 0.6713(10) | 0.6663(7) |
| 0.15 | 0.6466(6) | 0.6519(15) | 0.6467(15) |
| 0.1 | 0.6101(9) | 0.6131(14) | 0.6049(26) |
| 0.06 | 0.5737(8) | 0.5793(27) | 0.5638(16) |
| 0.03 | 0.5516(8) | 0.5578(15) | 0.5482(13) |
| 0.01 | 0.5388(7) | 0.5466(11) | 0.5348(9) |
| → 0 | 0.5358(6) | 0.5460(19) | 0.5366(13) |

T = 1

| u | log ρ̃(u), L = 12 | log ρ̃(u), L = 16 |
|---|---|---|
| 0.9 | 0.7411(1) | 0.7497(2) |
| 0.75 | 0.7870(2) | 0.7941(2) |
| 0.6 | 0.8234(2) | 0.8295(1) |
| 0.5 | 0.8404(1) | 0.8462(3) |
| 0.4 | 0.8462(4) | 0.8536(2) |
| 0.32 | 0.8385(4) | 0.8470(4) |
| 0.25 | 0.8149(6) | 0.8279(8) |
| 0.18 | 0.7668(6) | 0.7821(12) |
| 0.12 | 0.7001(9) | 0.7117(9) |
| 0.06 | 0.6101(8) | 0.6184(12) |
| 0.03 | 0.5659(13) | 0.5667(18) |
| 0.01 | 0.5424(9) | 0.5463(21) |

T = 0.3

| u | log ρ̃(u), L = 12 | log ρ̃(u), L = 16 |
|---|---|---|
| 2 | 1.2934(1) | 1.3100(1) |
| 1.6 | 1.2905(1) | 1.3103(3) |
| 1.3 | 1.2825(1) | 1.3061(4) |
| 1 | 1.2627(2) | 1.2933(3) |
| 0.75 | 1.2262(3) | 1.2641(6) |
| 0.5 | 1.1462(6) | 1.1941(11) |
| 0.3 | 1.0027(10) | 1.0600(28) |
| 0.18 | 0.8586(7) | 0.9117(25) |
| 0.1 | 0.7429(8) | 0.7745(16) |
| 0.05 | 0.6493(23) | 0.6554(18) |
| 0.02 | 0.5810(10) | 0.5880(12) |
| 0.007 | 0.5500(12) | 0.5594(11) |

![Figure 4](figures/fig4_gap.png)

*Figure 4. Growth rate of trajectories confined to the mean cost u. Left: T = ∞, three sizes. Right: L = 16, three temperatures. All curves approach the same localised value for u → 0 and have their maximum at finite u. The dashed line at 0.54 is the value measured at small u inside the windows; without walls log ρ̃_loc is 0.572, 0.561, 0.550 for L = 12, 16, 24.*

The maximum sits at finite u* at every T (u* ≈ 0.25, 0.4 and 1.6–2 at T = ∞, 1 and 0.3), and k(s*⁻) of §5.1 agrees with T k(s*⁻)/r₀ ≈ u*. For u → 0 all temperatures approach the same localised value. Starting from an active disc in a quiet background instead of a homogeneous state gives the same log ρ̃(u): at T = ∞ and u = 0.10, 0.06, 0.03, 0.01 discs give 0.615, 0.577, 0.557, 0.546 (L = 16) and 0.603, 0.562, 0.549, 0.534 (L = 24), homogeneous starts 0.613, 0.579, 0.558, 0.547 and 0.605, 0.564, 0.548, 0.535, with errors of 0.001–0.003 (`data/windows_scalar_droplet.json`). At T = 0.3, L = 16 (`data/windows_scalar_T03_droplet.json`) the two starts agree within 0.005 for u = 0.05–0.5. At u = 0.02 and 0.007 the disc runs give more than the table, 0.595 and 0.563, because they were also made with α = 0.42, which is better there than the exponent 0.5 of the table. So at these sizes no droplet state grows faster than the homogeneous one, and histories at intermediate u stay homogeneous (`code/snapshot.py`, L = 32, T = 0.3). 

*No growing length in the active phase.* If the jump shrank to zero (a tricritical point, u* → 0), one would expect a growing correlation length in the active state at s*(T). For T ≥ 1, where the gap is small, we see none. In the event chain at e = 0, L = 32, the costs T(r_i/r₀−1) of neighbouring sites have a correlation coefficient below 0.01 for T = 1 and ∞, and the structure factor of the cost at the smallest wave vectors is 1.0–1.3 times that of independent sites. At T = 0.2 and 0.3, where the gap is large, the correlations are stronger (coefficients 0.04 and 0.02). There the structure factor at the smallest wave vector is 2.1 and 1.4 for L = 16 and 2.7 and 1.8 for L = 32; but at equal wave vector the two sizes agree (2.1 and 2.1, 1.4 and 1.5; Appendix E.4), so this is a correlation of finite range. So where the gap is smallest, a lattice with L = 32 contains several hundred nearly independent regions. This explains why the finite-size corrections are so small, and why they go like 1/N. It argues against a tricritical point near the temperatures studied. It says nothing about a jump that disappears at finite u*, as in the variant (C) of §5.10. (One run per point; the differences between L = 16 and 32 show the size of the errors.)

*What these sizes do not show: phase separation.* For N → ∞ log ρ̃(u) must become flat for u < u*, because active and quiet regions can coexist side by side and an interface costs less than the bulk. We do not see this, and a simple estimate says why. An active region produces noise of intensity D(ℓ) ~ ℓ^{−2} at distance ℓ (the kernel falls like 1/r², summed over a half-plane of sources), and a quiet site pays ~D^{1/3} for it (§5.8). An interface of length L then costs ~L·Σ_ℓ ℓ^{−2/3} ~ L^{4/3}, and the corrections to the flat limit fall only like L^{−2/3}. At L = 16–48, L^{−2/3} = 0.16–0.08 is of the same order as the gap (0.12–0.14); the prefactor is not known. So the absence of a stable dilute gas of active droplets, mechanism (iii), rests on the argument above and on the growth of the gap with L, not on data in the regime of phase separation. This is listed as open in §8.

**What can be proved about (ii).**

> **Proposition 4.** Let L be as in Theorem 1 and 0 < ε ≤ 0.1. For every N the growth rate per event of the chain (4.2) at e = 0, restricted to trajectories on which |σ_i| ≤ ε for all i at all times and X stays above some x'N > 0, is at most
>  Θ·exp[(1.23+1.5/T)ε]/(1−0.26ε), Θ := (2/3)e^{−1}·C_J(w,a)·Σ_b w_b.
> Here C_J(w,a) is the constant C_J of Appendix A.2 for the weighted curve γ_w = (w_bG^Ψ_b)_b; the weights w_b ≥ 0 and a > 1 are free as long as it is finite. Numerically Θ decreases with L: 10.67 (L = 6), 10.49 (8), 10.27 (16), 10.20 (64), 10.19 (512) (`code/localised_bound.py`, `data/localised_bound.txt`: every L from 6 to 64 and 72, 80, 96, 112, 128, 160, 192, 224, 256, 384, 512; w = 1 on site, 0.047 on the four diagonal neighbours, a = 1.161).
> Since ρ̃(0⁺) = e^{s*_N}/T ≥ 1/T by (F2), such trajectories are subcritical at s*_N for 0.015 ≤ T ≤ 0.05 and ε = 0.018, and for ε → 0 whenever T < 1/Θ, i.e. T ≤ 0.093; both hold at every one of these sizes, with a bound that does not grow with N.

*Proof.* Step 1 (i) of Appendix A.2 with h = |τ|_w^{−a}, |τ|_w² = Σ_bw_b²σ²_{j+b}, gives ⟨f,P_jf⟩ ≤ p_max C_J(w,a)⟨f,|τ_j|_wf⟩, and Σ_j|τ_j|_w ≤ Σ_bw_b·Σ_i|σ_i|. If |σ_j| ≤ ε before and after the event, then z = 1+|σ_j|(1/α_Ψ−1)−σ'_j sgn σ_j/α_Ψ ≥ 1−1.23ε, because α_Ψ ≥ 0.813; so p_max ≤ e^{−1+1.23ε}. Moreover r_j/r₀ ≤ e^{1.5ε/T} and X ≥ (3/2)(1−0.26ε)Σ|σ_i|. So X^{−1/2}Σ_j(r_j/r₀)P_jX^{−1/2}, restricted to the window, has numerical radius and therefore spectral radius at most the stated bound on L². Step 3 (average over a small cube of starting points; for X ≥ x'N a small shift changes X by a factor close to 1) transfers this to every starting point. ∎
(For the weights used, (K2) fails: by mirror symmetry the curve γ_w turns back at Ψ = 0 and π/4. There |sin ϕ| vanishes quadratically, and C_J(w,a) is finite for a < 3/2 only. The supremum over directions sits at this turning point.)

What Proposition 4 gives: at low T persistent activity made of small events alone dies out exponentially at s = s*_N, so s*_N is not set by it. A Hölder interpolation between the exponents N/2 (factor ≤ Θ) and 3/2 (pointwise bound ≤ Θ₁(N) for |σ|₂^{−3/2}, same program) shows in addition that Λ(ν) < 1/T on an interval of length > 1, so that Δν > 1, if T ≤ 0.081 (same sizes; the limit is set by L = 6, and for L = 64 it is T ≤ 0.097). What it does not give: a proof that k_N(s*_N⁻) > 0, any statement on N → ∞ with rare large events, or anything about the tensorial model.

*What is missing for a proof of the jump at finite N up to T ≈ 0.08.* Let K_e = (eN+X)^{−1}Σ_j(r_j/r₀)P_j be the operator of the chain (4.2). It acts on functions with ‖f‖_a = sup |f|/(1+X^{−a}) < ∞, where a and a+1 both lie in the interval {ν: Λ(ν) < ρ̃(0⁺)}; such an a exists exactly if Δν > 1. Let φ_e be its leading eigenfunction (eigenvalue ρ̃(e)) and χ the leading left eigenmeasure of K₀. Since K₀ = (1+eN/X)K_e, applying χ to K₀φ_e gives the exact identity
 [ρ̃(0⁺)−ρ̃(e)]/(eρ̃(e)) = N χ(X^{−1}φ_e)/χ(φ_e).
So k_N(s*_N⁻) > 0 if and only if the right-hand side stays bounded as e → 0. Near X = 0 the integrand behaves like X^{Δν−2}dX, which is integrable for Δν > 1. What is needed in addition is a spectral gap of K_e that is uniform in e ∈ [0,e₀]: a simple leading eigenvalue, separated from the rest of the spectrum. This would give the existence of φ_e and χ and a bound φ_e ≤ C(1+X^{−a}) uniform in e. The region X → 0 is under control by the choice of a. States in which all stresses are large grow at most by 1/(T(1−r₀)) per event, which is strictly less than ρ̃(0⁺) = e^{s*_N}/T by (F2), because k_N(0) < 1. The non-trivial part is that event sequences in which some sites never yield must have a strictly smaller growth rate. For T < T₀(L), with an extremely small T₀(L) > 0, it is proved in §3.5 (Theorem 6): there small T makes the growth rate of such sequences smaller than that of the active chain. At higher T, up to 0.081, the jump at fixed N is reduced to this property, not proved.

*If the gap closed.* Where log ρ̃_loc = log ρ̃(u*) the first-order line would leave s*(T), and freezing at s*(T) would be continuous beyond this point. Theorem 1 allows this. If u* → 0 there, the first-order line ends on s*(T), at a tricritical point. If u* is still finite, it continues inside the active phase, at s < s*(T), as a transition between two active states, and ends there at an ordinary critical point. At the sizes studied the gap is open at every T, and it grows with L. With a different barrier exponent it does close, in the second way (§5.10). In the mean-field version of the model as posed it does not close at any T (§5.8, proof in §5.9).

### 5.6 The side s < 0 at low temperature

At low T the unbiased system is mostly quiescent with rare avalanches. A bias towards more activity (s < 0) might then cause a second first-order transition, quiescent → avalanching, whose line could end at a finite temperature. We looked for it with the event chain at prescribed ψ > 0, from two starts: the steady state, and a state with every site beyond yield (`code/scan_negative_s.py`; table in Appendix E.2).

k rises steeply for s < 0 but continuously, the two starts agree (the median difference of k is 1.3 %, the largest 21 %), and the curves do not sharpen with L. There is no second line. Population check (`code/neg_pop_table.py`; L = 16 with M = 75 … 4800, L = 32 with M = 150 … 2400): for |s| ≤ 0.026 the last step in M moves s at given ψ by at most 2 %, so the curves are converged there. For |s| ≥ 0.06 the bias is larger, 5–14 % over the whole range of M and still 1–7 % in the last step, always towards smaller |s| and larger k. The size dependence at |s| ≥ 0.06 is therefore not established; the smoothness is, at every M. The steepness at low T reflects the T = 0 critical point of arXiv:2305.00219, which sits at s = 0.

### 5.7 Robustness: the other readings of the kernel

The on-site normalisation of the scalar kernel is ambiguous in the sources (§1.1). Theorem 1 covers reading (a) only; numerically the two others behave in the same way (event chain at e = 0; readings (b) and (c): M = 1200, `data/guided_E0_variants.json`; reading (a): the values of §5.1):

| kernel | T | log ρ̃(0⁺), L = 8 | L = 12 | T·k(s*⁻)/r₀, L = 8 | L = 12 |
|---|---|---|---|---|---|
| (a) OBc, adopted | 0.3 | 1.3256(2) | 1.3225(1) | 1.46 | 1.49 |
| (a) OBc, adopted | 1 | 0.8658(3) | 0.8601(2) | 0.36 | 0.377 |
| (a) OBc, adopted | ∞ | 0.6925(8) | 0.6848(4) | 0.215 | 0.222 |
| (c) sym | 0.3 | 1.3069(5) | 1.3052(2) | 1.89 | 2 |
| (c) sym | 1 | 0.8150(9) | 0.8131(6) | 0.438 | 0.441 |
| (c) sym | ∞ | 0.6214(14) | 0.6194(5) | 0.248 | 0.284 |
| (b) OB | 0.3 | 1.3165(5) | 1.3143(2) | 1.68 | 1.74 |
| (b) OB | 1 | 0.8361(15) | 0.8320(5) | 0.418 | 0.415 |
| (b) OB | ∞ | 0.6439(11) | 0.6413(14) | 0.232 | 0.242 |

### 5.8 A solvable mean-field version

Replace the Eshelby kernel by uncorrelated kicks. An event at j with drop d = (z+|σ_j|−1) sgn σ_j sends σ_j → σ_j−d and σ_i → σ_i+dξ_i/√N for i ≠ j, with fresh independent ξ_i of mean zero and variance J² = Σ_{m≠0}⟨(G^Ψ_m)²⟩_Ψ = 0.2203, the value of the lattice kernel. Rates, law of z and bias are unchanged. This is the one place where the biased problem can be solved to any precision, so it tests both the picture of §5.5 and the cloning method. This section gives the solution by the usual saddle-point argument and compares it with the lattice and with simulations. §5.9 proves the main conclusion for a version with discrete time and bounded stress: with the same order of limits, but without the saddle-point argument and without assuming stationarity.

*Saddle point.* For given event times and drops the kicks on different sites are independent. For N → ∞ each site is then an independent diffusion with jumps, coupled to the others only through the noise intensity D = (J²/2)·(rate of Σd² per site). A Lagrange multiplier λ imposes this relation. In the variables of §4 (e = T(ψ/r₀+1), ρ̃ = e^s/T, time in units T/r₀) the stationary saddle point is

 e(ρ̃) = max_{D≥0} e_D(ρ̃), e_D(ρ̃) = min_{λ≥0}[Λ₁(D,λ)+2λD/J²],  (5.3)
 Λ₁ = largest eigenvalue of (𝒜f)(σ) = Df''(σ) − w(σ)f(σ) + ρ̃^{−1}(r/r₀)∫_{−∞}^1dy e^{−(1−y)}e^{−λ(|σ|−y)²}f(y) on even functions, w = T(r/r₀−1).

D = 0 is the frozen state, e = 0. The transition is at e(ρ̃) = 0. (λ < 0 is not allowed because e^{|λ|d²} has no mean. More noise than typical events produce costs nothing for N → ∞: a small fraction of events with 1 ≪ z ≪ √N supplies it at a cost o(N). This makes the model pathological for s < 0, where more noise is favourable. For s > 0 the optimum has λ > 0.) Assumed here: N → ∞ is taken before t → ∞, the saddle-point argument itself, and that the optimal state is stationary.

**Result (within (5.3)).** *The freezing transition is first order at every T ∈ (0,∞]; the line has no end point.*
1. *Small D.* With σ = εy, D = (3/2)ε³ and κ = λε² the operator becomes (3/2)ε[∂_y²−|y|+b∫dy'e^{−κ(y−y')²}f(y')]+O(ε²), b = (2/3)e^{−1}/ρ̃. So e_D = (3/2)εF(ρ̃)+O(ε²), F = min_κ[largest eigenvalue of the bracket + 2κ/J²]. F decreases with ρ̃ and does not depend on T. This is the localised state of §5.5. F = 0 at b = 0.157373, κ = 0.0195, i.e. log ρ̃_loc = 0.4437.
2. *Slope.* At ρ̃ = ρ̃_loc first-order perturbation theory gives e_D = (3/2)ε²(S₀+S₁/T)+O(ε³), S₀ = ¼⟨y²⟩+b⟨y'⟩ = 0.880, S₁ = −¾⟨y²⟩+(3/2)b⟨|y|⟩ = 1.084 (averages with the left and right eigenfunctions; y' = stress of the yielding site after the event, relative to its sign before; the explicit formulas are in §5.9). S₀ > 0 needs no numerics; S₁ > 0 is proved with interval arithmetic in §5.9. So at ρ̃_loc there is a state with D > 0 and e_D > 0, and therefore ρ̃(0⁺;T) > ρ̃_loc **for every T**.
3. *Jump.* Hence F < 0 at ρ̃(0⁺;T): near the transition e_D ≤ −cD^{1/3} for all small D. For D → ∞ e_D → e^{1/T}/ρ̃−T(e^{1/T}−1), which is negative because s* > −log(1−r₀). So the maximum is attained at some D* > 0 bounded away from zero, and k jumps from k(s*⁻) > 0 to 0.

(`code/meanfield.py`, spectral elements; direct evaluation of (5.3) at D = 10⁻⁷ reproduces the slopes S₀+S₁/T within 2 % at T = 0.3, 1 and ∞.) In the normalisation of (5.2) the mean-field slopes are A = 0.85, B = 1.05; on the lattice they are 0.73 and 1.10 (L = 32). The points 1–3 exclude an end point of this line, not a second first-order line inside the active phase, which would need two competing maxima of e_D. A scan of D at ten values of e for 11 temperatures from 0.05 to ∞ showed a single relevant maximum for s > 0 (reviewer 5; for T ≤ 0.1 the resolution is coarse).

| T | s*, mean field | s*, 2D (N → ∞) | T k(s*⁻)/r₀, mean field | T k(s*⁻)/r₀, 2D (L = 16) | k(s*⁻)/k(0), mean field | barrier −min e_D |
|---|---|---|---|---|---|---|
| 0.1 | 0.000272 | 4.2·10⁻⁴ (L = 16) | 366 |  | 0.99 | 2.141 |
| 0.15 | 0.0053 | 0.0066(2) | 27.3 | 20.6 | 0.93 | 0.312 |
| 0.2 | 0.0230 | 0.0274(1) | 7.8 | 5.75 | 0.82 | 0.133 |
| 0.3 | 0.1008 | 0.1164(2) | 2.12 | 1.55 | 0.57 | 0.066 |
| 0.5 | 0.3280 | 0.3588(1) | 0.793 | 0.628 | 0.36 | 0.037 |
| 0.7 | 0.5443 | 0.5818(3) | 0.565 | 0.475 | 0.28 | 0.027 |
| 1 | 0.8128 | 0.8557(2) | 0.449 | 0.378 | 0.22 | 0.021 |
| 2 | 1.4069 | 1.4572(3) | 0.35 | 0.297 | 0.12 | 0.015 |
| 3 | 1.7806 | 1.8336(4) | 0.323 | 0.273 | 0.08 | 0.013 |
| 5 | 2.2665 | 2.3213(4) | 0.303 | 0.251 | 0.05 | 0.012 |
| 10 | 2.9412 | 2.9974(8) | 0.289 | 0.235 | 0.03 | 0.010 |
| ∞ (log ρ̃) | 0.6206 | 0.6790(4) | 0.276 | 0.223 |  | 0.009 |

![Figure 5](figures/fig5_all_T.png)

*Figure 5. Left: the active state against the localised state at every temperature, 2D lattice (L = 16; the lower bound of §5.5, which holds at every T, is drawn up to T ≈ 25) and mean-field version. Right: mean-field version, growth rate e_D at the transition against the noise intensity D; the maximum at finite D is the active state.*

*Test by simulation.* The cloning program of §4 with random kicks (`code/mf.c`, `code/meanfield_sim.py`) must approach the saddle point as N grows:

| T | N | population M | guide exponent/N | log ρ̃(0⁺) | T k(s*⁻)/r₀ |
|---|---|---|---|---|---|
| 0.3 | 64 | 1200 | 0.10 | 1.3092(1) | 2.012(12) |
| 0.3 | 64 | 4800 | 0.16 | 1.3093(2) | 1.896(10) |
| 0.3 | 144 | 1200 | 0.10 | 1.3068(1) | 2.070(2) |
| 0.3 | 144 | 4800 | 0.16 | 1.3062(4) | 1.967(4) |
| 0.3 | 256 | 1200 | 0.10 | 1.3057(1) | 2.037(5) |
| 0.3 | 256 | 4800 | 0.16 | 1.3036(8) | 1.790(105) |
| 0.3 | ∞ (saddle point) | | | 1.3047 | 2.115 |
| 1 | 64 | 1200 | 0.30 | 0.8181(3) | 0.447(2) |
| 1 | 64 | 4800 | 0.38 | 0.8180(1) | 0.441(1) |
| 1 | 144 | 1200 | 0.38 | 0.8150(1) | 0.446(2) |
| 1 | 144 | 4800 | 0.38 | 0.8151(1) | 0.443(3) |
| 1 | 256 | 1200 | 0.38 | 0.8140(2) | 0.449(2) |
| 1 | 256 | 4800 | 0.38 | 0.8141(1) | 0.444(1) |
| 1 | ∞ (saddle point) | | | 0.8128 | 0.449 |
| ∞ | 64 | 1200 | 0.45 | 0.6260(7) | 0.271(2) |
| ∞ | 64 | 4800 | 0.45 | 0.6264(3) | 0.271(3) |
| ∞ | 144 | 1200 | 0.52 | 0.6225(4) | 0.278(7) |
| ∞ | 144 | 4800 | 0.45 | 0.6217(6) | 0.299(5) |
| ∞ | 256 | 1200 | 0.52 | 0.6193(5) | 0.290(3) |
| ∞ | 256 | 4800 | 0.45 | 0.6170(9) | 0.315(8) |
| ∞ | ∞ (saddle point) | | | 0.6206 | 0.276 |

The deviation of log ρ̃(0⁺) from the saddle point falls like 0.3/N (T = 1: 0.0052, 0.0023, 0.0013; T = 0.3: 0.0046, 0.0021, 0.0010 for N = 64, 144, 256). At N = 256 the runs at T = 0.3 and ∞ still show the finite-population error known from the lattice (log ρ̃ too low by 0.002–0.004, k too high or scattered, depending on the guide). So the method reproduces an independently solved case within 0.002–0.004 in log ρ̃, and the finite-N correction of the mean-field version has the same sign and form (1/N) as on the lattice.

*Test of the localised state.* The value log ρ̃_loc = 0.4437, on which "every T" rests, was tested in the same way: the scale-invariant chain with random kicks at its symmetric exponent (N+1)/2 (`code/meanfield_loc.py`), without any assumption on stationarity:

| N | population M | log Λ((N+1)/2) |
|---|---|---|
| 64 | 4000 | 0.4611(3) |
| 144 | 4000 | 0.4510(2) |
| 256 | 1000 | 0.4473(2) |
| 256 | 4000 | 0.4475(1) |
| 400 | 2000 | 0.4456(1) |

Linear in 1/N (largest M): N → ∞ 0.4428(3), slope 1.17

The limit 0.4428(3) agrees with the saddle point within 0.001 (three standard errors; the fit neglects terms of order 1/N²).

*What mean field misses.* It has no space, so it says nothing about interfaces and droplets (mechanism (iii)). At low T its unbiased activity is too high: k(0) = 0.081 against 0.024 on the lattice at T = 0.05 (L = 32), because the finite barrier of the two-dimensional avalanche dynamics is lost.

### 5.9 Proof for the mean-field version

The saddle point of §5.8 is a standard but non-rigorous argument. For a version with discrete time and bounded stress the conclusion can be proved.

**Model.** N sites, σ_i ∈ I = [−K,K] with K ≥ 2. One time step of length t_h ∈ (0,1) (in units τ₀):
(a) every site yields with probability r(σ_i)t_h, independently of the others; a yielding site gets the new stress y_i sgn σ_i, y = 1−z ∈ [−K,1] with density c_K e^{−(1−y)}, c_K = 1/(1−e^{−(1+K)}) (z ~ Exp(1), cut at 1+K); its stress drop is d_i = |σ_i|−y_i;
(b) then every site gets an independent Gaussian kick of variance V = (J²/N)Σ_{yielding}d_i², reflected at ±K. Here J² = 0.22028, the value of the two-dimensional kernel (§5.8).
The sites start independently with a bounded density ν. For t_h → 0, K → ∞ this is the model of §5.8 (up to the kick that a yielding site gives itself, which is irrelevant for N → ∞, and with Gaussian ξ). 𝒦_M is the number of yield events in M steps, and
 ψ(s) = lim_{M→∞} lim_{N→∞} (1/(NMt_h)) log E[e^{−s𝒦_M}] (first N → ∞, then t_obs → ∞).

*Normalisation.* Put h = (r₀t_h/T)/(1−r₀t_h), ρ = e^s/T, w = T(r/r₀−1). Divided by the factor 1−r₀t_h of a site that stays at σ = 0, "not yielding" has weight S(σ) = 1−hw(σ) > 0 and "yielding" has weight Y(σ) = (h/ρ)(1+w(σ)/T). So E[e^{−s𝒦_M}] = (1−r₀t_h)^{NM}Z_{N,M} and ψ(s) = t_h^{−1}log(1−r₀t_h)+(h/t_h)e(s), e(s) = lim (1/(NMh)) log Z_{N,M}. The frozen state has e = 0. Note h < (r₀/T)/(1−r₀) = 1/(T(e^{1/T}−1)) < 1.

*Localised threshold.* Let E(b,κ) be the largest eigenvalue of ∂_x²−|x|+b∫dx'e^{−κ(x−x')²} on L²(ℝ) and F(b) = inf_{κ>0}[E(b,κ)+2κ/J²]. F is continuous and increasing; F(b_loc) = 0 at b_loc = 0.157373, and the infimum is attained there, at κ_loc = 0.019462 (see the certificate below). Let ρ_loc = (2/3)e^{−1}c_K/b_loc; it does not depend on T or h. Let φ be the normalised ground state at (b_loc,κ_loc), 𝖪φ(x) = ∫e^{−κ(x−x')²}φ(x')dx', ⟨A⟩_K = ∬φ(x)A(x,x')e^{−κ(x−x')²}φ(x')dxdx', P = −E(b_loc,κ_loc) = 2κ_loc/J², and
 S₀ = ¼∫x²φ²+b⟨x' sgn x⟩_K = 0.879496, S₁ = −¾∫x²φ²+(3/2)b⟨|x|⟩_K = 1.084066.
The eigenvalue equation is b𝖪φ = (|x|−P)φ−φ''. Stationarity in κ gives b⟨(x−x')²⟩_K = 2/J², and stretching φ gives 3∫φ'² = P+4κ_loc/J², so ∫φ'² = P.
*Signs.* S₀ > 0 because φ is positive and even and e^{−κ(x−x')²} > e^{−κ(x+x')²} for xx' > 0. S₁ > 0 follows from κ_loc < 0.0210: with X² = ∫x²φ² the eigenvalue equation gives S₁ = (3/2)[X²/2+∫|x|φ'²−P∫|x|φ²−φ(0)²]; here ∫|x|φ² ≤ X, φ(0)² ≤ √P and X ≥ 1/(2√P) > P (Cauchy–Schwarz). X²/2−PX increases for X ≥ P, so S₁ ≥ (3/2)[1/(8P)−(3/2)√P] > 0 for P < 12^{−2/3} = 0.1908. The computed value is κ_loc = 0.019462, P = 0.1767. We also need γ < S₀, where γ = ¾(∫φ''²−P²) = 0.1076.
*Proof of the two inequalities by interval arithmetic* (`code/mf_certify.py`, Arb balls; output `data/mf_certify.txt`). J² = 0.22028 is taken as exact; the two inequalities are proved for this value only. (They are not delicate: numerically they hold for all J² from 0.06 to 0.32.) Let f(b,κ) = E(b,κ)+2κ/J². It increases with b and is convex in κ (E is a supremum over functions ≥ 0, for which e^{−κ(x−x')²} gives a convex function of κ). Take a sum u of 18 Gaussians (`data/mf_certify_trial.json`), for which all inner products are closed forms.
 – The Temple–Lehmann inequality E ≤ η+(‖Au‖²−η²)/(η−μ) at κ̃ = 0.019462, η = ⟨u,Au⟩, μ = −3.2481+b(π/κ̃)^{1/2} = −1.249 (second even eigenvalue of ∂²−|x|, a zero of Ai', plus the norm of the gain; by Weyl's inequality all other even eigenvalues are ≤ μ, and η = −0.1767 > μ as the inequality requires), gives f(b₋,κ̃) < −3·10⁻⁵ for b₋ = 0.157368. So F(b₋) < 0 and b_loc > b₋.
 – Rayleigh quotients with the same u give f(b₋,κ) > 3·10⁻⁵ at κ = 0.0188 and 0.0202. By convexity f(b₋,κ) > 0 outside this interval, and f(b_loc,κ) ≥ f(b₋,κ). So **0.0188 < κ_loc < 0.0202** and P < 0.1835 < 0.1908. Likewise f(b₊,κ) > 0 on this interval for b₊ = 0.157378, so b_loc < b₊.
 – ‖(A+P)u‖ ≤ 0.049 at (b_loc,κ_loc) and the gap below the top eigenvalue −P is ≥ 1.03, so ‖φ−u‖ ≤ 0.048. Put g = φ−u. Then (−∂²+|x|)g = (b𝖪+P)g+(A+P)u =: R_g with ‖R_g‖ ≤ 0.153, and partial integration gives ‖g''‖²+‖xg‖² = ‖R_g‖²−2∫|x|g'²+2g(0)² ≤ ‖R_g‖²+2‖g‖‖g'‖ with ‖g'‖² ≤ ‖g‖‖R_g‖. So ‖x(φ−u)‖ and ‖φ''−u''‖ are ≤ 0.178. Hence S₀ ≥ ¼∫x²φ² ≥ 0.391 and γ ≤ 0.244, so **γ < S₀**.
(The point values quoted in this section come from two discretisations, `code/mf_theorem_check.py consts`, which agree within 2·10⁻⁶, and were confirmed by reviewer 10 with two others, and the certificate with a separately written one (internal AI check, not included). The proof uses only the bounds just derived.)

> **Theorem 5.** Let T ∈ (0,∞), K ≥ 2 and t_h ∈ (0,1). There are s* ∈ ℝ and k_min > 0 with
>  e(s) = 0 for s ≥ s*, e(s) ≥ k_min·(s*−s) for s < s*.
> So the activity per site k = −∂ψ/∂s is 0 above s* and at least (h/t_h)k_min below it (e is convex). s*(T) is a continuous function of T. At every temperature the transition at s*(T) is first order, and the line s*(T) does not end at a critical point. Moreover e^{s*}/T > ρ_loc.

(J² = 0.22028 throughout. s* and k_min depend on T, t_h and K, not on ν. The proof is computer-assisted at one point: κ_loc < 0.0210 and γ < S₀ are proved with interval arithmetic, see above. Nothing is assumed about stationarity of the optimal histories. A further transition inside the active phase, s < s*, is not excluded by the theorem.)

*Idea.* For N → ∞ the sites are independent once the kick variances are given. Long quiet periods lose weight, because the localised state is subcritical at ρ > ρ_loc. They can be cut out and bridged at a bounded cost. So optimal histories have no long quiet periods, however close s is to s*.

The complete proof (Steps 1–6) is in Appendix C.

*What this proves and what not.* For this mean-field version Theorem 5 settles the question for the line s*(T): it is a continuous line of first-order transitions over the whole temperature axis and does not end at a critical point. Limits of the statement: (i) N → ∞ is taken before t → ∞. (ii) k_min depends on T, t_h and K, and the proof gives nothing uniform for T → 0, T → ∞, t_h → 0 or K → ∞; the continuous-time model with unbounded stress of §5.8 is not covered. (iii) The theorem gives the existence of the jump, not its size: v₀ is tiny, so the k_min of the proof is many orders of magnitude below the jump computed in §5.8. (iv) A further transition for s < s*(T) is not excluded. (v) The proof uses that kicks on different sites are independent. On the lattice one event kicks all sites in a fixed pattern, quiet and active regions can coexist in space, and Step 3 has no analogue for such mixed states. So it supports the picture of §5.5 but does not prove the lattice case.

### 5.10 Controls: do our methods find the end of a first-order line where there is one?

We changed the rate law r(σ), and nothing else, in three ways. In each variant the first-order line can end. Each was studied with the saddle point of the mean-field version (§5.8) and with the event chain on the lattice (§4, improved proposals).

| Variant | Rate law | Expected end of the first-order line |
|---|---|---|
| (A) cusp rounded over the width w | \|σ\| → (σ²+w²)^{1/2}−w in the barrier | critical point; inactive histories have k > 0 |
| (B) both yield directions (T < 1.44) | r₂(σ) of (3.2b) | the same, for a natural rate law |
| (C) barrier exponent ¼, cusp kept | E = (1−\|σ\|)₊^{1/4} | no jump at s*(T) above some T; inactive histories stay exactly frozen |

In (A) and (B) the cost of an event near zero stress is quadratic in σ. Theorem 1 then fails, and it must: a state of small but finite activity exists at every s (the scaling σ → λσ multiplies the gain by λ and the cost by λ²). The transition, if there is one, lies at some e* > 0, and both branches can be followed through it. In (C) Theorem 1 holds, because its proof needs only r−r₀ ≥ c·min(|σ|,1). The transition lies at e → 0⁺, as in the model itself. So (C) tests whether the event chain at e = 0 finds the localised state, k(s*⁻) = 0, where this is the best one.

**Mean-field version** (`code/control_rounded.py`, `code/control_variants.py`).
* *(A)* The line ends at a critical point: T_c ≈ 0.8 for w = 0.1, and T_c between 0.25 and 0.3 for w = 0.2. With less rounding the end moves up; for w ≤ 0.04 the line reaches T = ∞ (table in Appendix E.3). So for the jump, in contrast to exact freezing, the cusp need not be exact.
* *(B)* For each T we follow the maximum of the saddle point as s changes and bisect at its largest jump:

| T | s | e = T(ψ/r(0)+1) | T k/r(0), active side | T k/r(0), inactive side | |
|---|---|---|---|---|---|
| 0.2 | 0.0521 | 0.0061 | 2.181 | 0.015 | jump |
| 0.25 | 0.1873 | 0.0101 | 0.186 | 0.031 | jump |
| 0.27 | 0.2600 | 0.0114 | 0.104 | 0.044 | jump |
| 0.28 | 0.2982 | 0.0119 | 0.064 |  | no jump (steepest point) |
| 0.29 | 0.3364 | 0.0124 | 0.064 |  | no jump (steepest point) |
| 0.3 | 0.3742 | 0.0129 | 0.063 |  | no jump (steepest point) |
| 0.35 | 0.5573 | 0.0146 | 0.058 |  | no jump (steepest point) |
| 0.5 | 1.0670 | 0.0153 | 0.045 |  | no jump (steepest point) |

 The line ends at a critical point, T_c between 0.27 and 0.28.
* *(C)* For a barrier exponent p the slopes of §5.8 become S₀(p) = b⟨y'⟩−(1−p)⟨y²⟩/2 and S₁(p) = p(b⟨|y|⟩−⟨y²⟩/2). For p > 0.638 S₀ is positive, and the argument of §5.8 gives a jump at every T. The model, p = 3/2, is far on this side. For p = ¼, S₀ = −0.395 and S₁ = 0.181: above T = 0.457 the localised state is a local maximum of the growth rate, and k can vanish continuously. The saddle point gives

| T | 0.2 | 0.3 | 0.4 | 0.5 | 0.55 | 0.6 | 0.65 | 0.7 | 0.8 | 1 | 1.5 | ∞ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| log ρ̃(0⁺)−log ρ̃_loc | 0.102 | 0.047 | 0.024 | 0.012 | 0.008 | 0.005 | 0.0023 | 0.0002 | 0 | 0 | 0 | 0 |
| T k(s*⁻)/r₀ | 0.050 | 0.037 | 0.032 | 0.028 | 0.027 | 0.025 | 0.024 | 0.023 | 0 | 0 | 0 | 0 |

 The jump at s*(T) ends between T = 0.7 and 0.8 (at T = 0.7 the active state wins by only 2·10⁻⁴ in log ρ̃). Above, the freezing is continuous, with k ∝ (ψ+r₀)^{1/2} for ψ → −r₀. The first-order line does not end where it leaves the freezing line. It continues inside the active phase, at a very small e > 0, as a jump between two active states (T k/r₀ from 0.021 to 0.003 at T = 0.8, from 0.016 to 0.011 at T = 1), and ends at a critical point between T = 1 and 1.2; at higher T, up to ∞, k(s) is smooth for s < s* (`control_variants.py detached`, `data/control_p14_detached.json`). So a rate law with the same cusp can have a first-order line that ends. That it does not end for p = 3/2 is a quantitative property of this exponent, not a consequence of Theorem 1.

**Lattice** (`code/control_lattice.py`, `data/control_lattice_*.json`). The runs have smaller populations (M = 400–1200) than those of §5.1. Half of the runs, or those with a large guide exponent, start in a quiet state, the others in an active one. In (A) and (B) the criterion for a transition differs from that of §5.1: two branches, each with its own maximum of log ρ̃ over the guide exponent, cross at some e* > 0. The branch with the larger log ρ̃ is the dominant one.
* *(A), w = 0.1, L = 16 and 24:*

| T | L | transition at e* | s* | T k/r₀, active side | T k/r₀, quiet side |
|---|---|---|---|---|---|
| 0.3 | 16 | 0.0087 | 0.219 | 0.48 | 0.027 |
| 0.3 | 24 | 0.0086 | 0.211 | 0.50 | 0.025 |
| 0.5 | 16 | 0.0134 | 0.558 | 0.20 | 0.043 |
| 0.5 | 24 | 0.0137 | 0.540 | 0.21 | 0.046 |
| 0.7 | 16 | none: k changes smoothly | | 0.020 (e = 0.008), 0.033 (e = 0.012), 0.064 (e = 0.015), 0.102 (e = 0.016), 0.128 (e = 0.0175), 0.173 (e = 0.019), 0.211 (e = 0.025), 0.249 (e = 0.035), 0.341 (e = 0.06), 0.587 (e = 0.12) | |
| 0.7 | 24 | 0.0157 | 0.818 | 0.15 | 0.050 |
| 1 | 16 | none: k changes smoothly | | 0.024 (e = 0.009), 0.038 (e = 0.013), 0.056 (e = 0.015), 0.108 (e = 0.0175), 0.120 (e = 0.02), 0.153 (e = 0.022), 0.191 (e = 0.03), 0.244 (e = 0.045), 0.336 (e = 0.07), 0.542 (e = 0.14) | |
| 1 | 24 | none: k changes smoothly | | 0.037 (e = 0.013), 0.046 (e = 0.0155), 0.081 (e = 0.018), 0.102 (e = 0.021), 0.184 (e = 0.025) | |
| 2 | 16 | none: k changes smoothly | | 0.028 (e = 0.01), 0.037 (e = 0.0125), 0.049 (e = 0.015), 0.057 (e = 0.0175), 0.083 (e = 0.02), 0.129 (e = 0.026), 0.182 (e = 0.035), 0.226 (e = 0.05), 0.332 (e = 0.08), 0.501 (e = 0.16) | |

 At T = 0.3 and 0.5 there are two branches at both sizes. At their crossing the activity of the dominant one jumps by a factor of 18–20 (T = 0.3) and 5 (T = 0.5). At T = 1 and 2 there is a single maximum, and k changes smoothly with e. At T = 0.7 the case is not resolved: at L = 16 k runs through intermediate values; at L = 24 two branches seem to be present, but their values of s differ by less than their errors allow to decide (s = 0.816(1), 0.812(3), 0.813(2) for α = 0.30, 0.35, 0.40 at e = 0.016). So on the lattice the line of the rounded model ends between T = 0.5 and 1. The mean-field value is 0.8.
* *(B), L = 16:*

| T | L | transition at e* | s* | T k/r₀, active side | T k/r₀, quiet side |
|---|---|---|---|---|---|
| 0.2 | 16 | 0.0068 | 0.082 | 0.87 | 0.018 |
| 0.25 | 16 | 0.0107 | 0.225 | 0.31 | 0.031 |
| 0.3 | 16 | 0.0139 | 0.396 | 0.21 | 0.041 |
| 0.4 | 16 | none: k changes smoothly | | 0.021 (e = 0.008), 0.031 (e = 0.011), 0.043 (e = 0.014), 0.055 (e = 0.017), 0.119 (e = 0.021), 0.165 (e = 0.03) | |

 At T = 0.2, 0.25 and 0.3 two branches cross, and at the crossing the activity jumps by factors of about 50, 10 and 5. At T = 0.4 there is one branch: the maximum over the guide exponent is flat near e = 0.017, and k runs through the intermediate values. So on this lattice the line ends between T = 0.3 and 0.4. The mean-field value is 0.27–0.28.
* *(C), L = 8, 12, 16.* T k/r₀ of the dominant guide as e → 0, and at e = 0, the procedure of §5.1. The last column is the growth rate of the localised state. By the scale symmetry of §5.5 it follows from that of the model itself, log ρ̃_loc(p) = log ρ̃_loc(3/2)+log(3/(2p)) = log ρ̃_loc+log 6:

| exponent | T | L | e = 0.03 | e = 0.01 | e = 0.003 | e = 0.001 | e = 0.0003 | e = 0 | log ρ̃ at e = 0 | log ρ̃_loc |
|---|---|---|---|---|---|---|---|---|---|---|
| ¼ | 0.2 | 8 | 0.156 | 0.089 | 0.058 | 0.040 | 0.044 | 0.030 | 2.4115(16) | 2.380 |
| ¼ | 0.2 | 12 | 0.142 | 0.093 | 0.065 | 0.043 | 0.041 | 0.041 | 2.3848(29) | 2.363 |
| ¼ | 0.2 | 16 | 0.153 | 0.097 | 0.077 | 0.047 | 0.046 | 0.043 | 2.3694(17) | 2.353 |
| ¼ | 0.3 | 8 | 0.133 | 0.070 | 0.041 | 0.030 | 0.026 | 0.028 | 2.3870(32) | 2.380 |
| ¼ | 0.3 | 12 | 0.122 | 0.074 | 0.050 | 0.044 | 0.037 | 0.023 | 2.3596(10) | 2.363 |
| ¼ | 0.3 | 16 | 0.119 | 0.076 | 0.053 | 0.049 | 0.019 | 0.025 | 2.3506(16) | 2.353 |
| ¼ | 0.5 | 8 | 0.114 | 0.062 | 0.036 | 0.031 | 0.024 | → 0 | 2.3742(14) | 2.380 |
| ¼ | 0.5 | 12 | 0.114 | 0.063 | 0.040 | 0.030 | 0.024 | → 0 | 2.3535(18) | 2.363 |
| ¼ | 0.5 | 16 | 0.108 | 0.066 | 0.043 | 0.031 | 0.027 | 0.004 | 2.3416(12) | 2.353 |
| ¼ | 1 | 8 | 0.106 | 0.059 | 0.037 | 0.024 | 0.015 | → 0 | 2.3754(25) | 2.380 |
| ¼ | 1 | 12 |  |  |  |  |  | → 0 | 2.3559(10) | 2.363 |
| ¼ | 1 | 16 |  |  |  |  |  | → 0 | 2.3457(9) | 2.353 |
| ¼ | ∞ | 8 | 0.093 | 0.053 | 0.031 | 0.021 | 0.012 | → 0 | 2.3768(15) | 2.380 |
| ¼ | ∞ | 12 | 0.098 | 0.055 | 0.036 | 0.019 | 0.011 | → 0 | 2.3581(19) | 2.363 |
| ¼ | ∞ | 16 | 0.097 | 0.056 | 0.032 | 0.023 | 0.012 | → 0 | 2.3460(10) | 2.353 |
| 3/2 (model) | 0.3 | 8 | 1.766 | 1.561 | 1.468 | 1.497 | 1.469 | 1.466 | 1.3259(3) | 0.588 |
| 3/2 (model) | 0.3 | 12 |  |  |  |  |  | 1.482 | 1.3227(2) | 0.572 |
| 3/2 (model) | 0.3 | 16 | 1.841 | 1.618 | 1.523 | 1.563 | 1.536 | 1.574 | 1.3214(1) | 0.561 |
| 3/2 (model) | 1 | 8 | 0.494 | 0.414 | 0.377 | 0.389 | 0.378 | 0.368 | 0.8660(3) | 0.588 |
| 3/2 (model) | 1 | 12 | 0.502 | 0.427 | 0.410 | 0.347 | 0.374 | 0.373 | 0.8598(3) | 0.572 |
| 3/2 (model) | 1 | 16 | 0.509 | 0.414 | 0.406 | 0.392 | 0.393 | 0.383 | 0.8581(3) | 0.561 |
| 3/2 (model) | ∞ | 8 | 0.333 | 0.286 | 0.248 | 0.226 | 0.218 | 0.213 | 0.6913(12) | 0.588 |
| 3/2 (model) | ∞ | 12 | 0.332 | 0.280 | 0.259 | 0.217 | 0.250 | 0.247 | 0.6834(6) | 0.572 |
| 3/2 (model) | ∞ | 16 | 0.352 | 0.288 | 0.248 | 0.254 | 0.242 | 0.261 | 0.6786(11) | 0.561 |

 In the variant k goes to zero as e → 0 for T ≥ 0.5: between e = 0.03 and 0.0003 it falls by a factor of 4–5 (T = 0.5) to 8–9 (T = ∞), against 10 for k ∝ (ψ+r₀)^{1/2}. In the model itself it tends to a finite value. At e = 0 the walkers of the variant run to X = 0 for T ≥ 0.5 ("→ 0": T k/r₀ < 0.003; for L = 16, T = 0.5 they are still on the way at the end of the runs), i.e. the localised state wins, and log ρ̃ equals log ρ̃_loc within 0.003–0.011 (a finite population lowers it). At T = 0.2 k stays finite, and log ρ̃(0⁺) is larger than log ρ̃_loc by 0.032, 0.022 and 0.016 (L = 8, 12, 16), so there is a jump. At T = 0.3 the two growth rates agree within 0.007, and at T = 0.5 log ρ̃ lies 0.006–0.011 below log ρ̃_loc. This is as much as an active state could be ahead (0.012 in the mean-field version at T = 0.5), so here the event chain alone does not decide.

 The slopes of §5.5 decide the case T = 0.3. For a barrier exponent p they are A(p) = ⟨|σ_j|−δ sgn σ_j⟩/m+((p−1)/2)Q and B(p) = p(⟨|σ_j|⟩/m−Q/2), Q = ⟨Σσ²/Σ|σ|⟩/m, with the same averages for every p. From the data of §5.5, for p = ¼: A = −0.64, −0.55, −0.58, −0.55, −0.53, −0.52 and B = 0.21, 0.21, 0.21, 0.20, 0.19, 0.18 for L = 6, 8, 12, 16, 24, 32. So log ρ̃(u) increases from u = 0 for T < −B/A = 0.33–0.37. There the localised state is not the best one, and k jumps. At higher T it is a local maximum. In sum: in this variant k jumps at T = 0.2 and 0.3 and freezes continuously at T = 1 and ∞; T = 0.5 is open. (In the mean-field version the jump at s* ends between T = 0.7 and 0.8.) The same formula shows where the model itself stands: A(p) is positive, and the localised state cannot win at any T, for p > 0.91, 0.81, 0.82, 0.80, 0.78, 0.77 (L = 6 … 32). The model has p = 3/2.

![Figure 7](figures/fig7_control.png)

*Figure 7. Controls on the lattice. Left: rounded cusp (w = 0.1). At T = 0.3 and 0.5 the activity jumps, at T = 1 and 2 it changes smoothly. Middle: the model itself, which jumps to k = 0 at every T. Right: activity against the distance e to the transition at T = ∞. It tends to a finite value for the model and to zero, roughly like √e, for the barrier exponent ¼.*

*Strong guides for the model itself.* In (C) the collapse to X = 0 is seen only if the guide exponent α reaches about ½. The guides that give the largest log ρ̃ for the model at T ≤ 1.6 are weaker (α ≤ 0.45, §5.1). Could they have missed the localised state? Runs of the model at e = 0 with α up to 0.55, from an active and from a quiet start, say no (L = 8, 12, 16, T = 0.2–1.6; table in Appendix E.6). No guide with α ≥ ½ gives a larger log ρ̃ than the guides of §5.1. The best of them is lower by 0.6–1.05 at T ≤ 0.3, by 0.26–0.43 at T = 0.5 and by 0.007–0.03 at T = 1. At T = 1.6 it finds the same active state, lower by 0.001–0.003. From a quiet start α = 0.55 leads into the localised state, T k/r₀ ≈ 0.001 (at L = 8, T = 1 and 1.6 these runs end in the active state). Its log ρ̃ at L = 16 is 0.558–0.562 at all five temperatures: this is the value log ρ̃_loc = 0.561 of §5.5, and it shows directly that it does not depend on T. So at T ≤ 1.6 the localised state is excluded by this comparison and by that of §5.5 (log ρ̃(0⁺) > log Λ(N/2)), not by the limit e → 0 alone.

*Summary of the controls.* Mean-field version: the first-order line ends at a critical point in all three variants ((A): for w ≥ 0.1). Lattice: in (A) it ends between T = 0.5 and 1, in (B) between T = 0.3 and 0.4; in (C) on the lattice k jumps at T = 0.2 and 0.3 and freezes continuously at T = 1 and ∞. For the model as posed the same programs give a jump at every T up to ∞.

*What the controls do not test.* (i) Quiet states that are inhomogeneous in space, e.g. a dilute gas of active droplets: the mean-field version has no space, and the competitor in (C) is homogeneous. (ii) A better state behind a barrier: the population can stay in a worse state during a whole run (at T = ∞ a quiet start with α > ½ does so, §4.2). Starts from an active disc in a quiet background (§5.5) are the only test of this kind. (iii) A slow decrease of the jump with L, or a bias that grows with N/M. (iv) A transition between two active states at e below 3·10⁻⁴; the line in the mean-field version of (C) lies at e = 4·10⁻⁶ to 3·10⁻⁵.

## 6. Tensorial model

### 6.1 The model as implemented

State: σ_i = (σ̃_xx,σ̃_xy)_i ∈ ℝ² and an angle θ_i. With n(θ) = (−sin θ, cos θ), the unit normal of the two yield lines, p_i = n(θ_i)·σ_i and x_i = 1−|p_i|. Rates r(p_i) as in §1.1.
Event at j: D = (z+|p_j|−1) sgn p_j (sgn 0 = ±1 with probability ½ each), σ_i → σ_i + D 𝒢_{i−j} n(θ_j) for all i, then θ_j is redrawn uniformly.

How the ambiguities of Eqs. (A2)–(A6) are resolved:
* Read literally, (A2)–(A3) attach sgn σ̃_xx and sgn σ̃_xy to the two components separately. That vector is not normal to the yield lines, and for sin θ_Y > 0 it increases |σ̃_xx|. The stress has to move along the normal by z−x, which gives δσ̃ = D n.
* "σ̃ → σ̃−δσ̃" at the yielding site means a full local drop in both components. We therefore normalise every element of the printed kernel by its own on-site value: 𝒢_xx,xx = G_xx,xx/|G_xx,xx(0)|, 𝒢_xy,xy = G_xy,xy/|G_xy,xy(0)|, and the cross element by exactly ½ for every L (the mean of the two on-site values is (1−1/N)/2). The on-site block is −1 (minus the identity) and every row sums to zero, so total stress is conserved.
* q_x², q_y² = 2−2cos as printed. The printed "q_xq_y = 2 sin sin" would violate |Ĝ| ≤ 1 at small q; we read it as 2q_xq_y = 2 sin sin.
* Initial state: zero stress. (Stress components outside the range of 𝒢 are conserved by the dynamics; random initial stresses would leave a frozen-in field that changes τ_α.)

These choices were made by comparing τ_α(T) with Fig. 2(b) of arXiv:2305.00219 (digitised). About 25 combinations of kernel form and normalisation were tried (the run's work log, not included); most miss by one to several orders of magnitude. For the adopted one (`code/validate_tensor.py`, `data/validate_tensor_comp5_L64.json`, `…_L128.json`):

| T | τ_α, L = 128 (this work) | published | ratio, L = 128 | ratio, L = 64 |
|---|---|---|---|---|
| 0.050 | 7443(41) | 7.4e3 | 1.006(6) | 1.030(26) |
| 0.040 | 7.131(36)e4 | 6.95e4 | 1.026(5) | 0.990(22) |
| 0.030 | 2.788(25)e6 | 2.67e6 | 1.044(9) | 0.996(32) |
| 0.025 | 4.882(40)e7 | 4.7e7 | 1.039(9) | 1.066(29) |
| 0.020 | 3.523(38)e9 | 3.46e9 | 1.018(11) | 1.040(38) |
| 0.018 | 3.854(37)e10 | 3.67e10 | 1.050(10) | 1.060(54) |
| 0.015 | 4.284(63)e12 | 4.14e12 | 1.035(15) | 1.096(71) |

(Published values are read off the vector figure. At L = 128 there is a common offset of 1–5 %, whose origin we have not identified: reading of the figure, definition of τ_α, or a kernel detail.)

### 6.2 The freezing theorem carries over

Two changes are needed. (i) The pre-event orientation θ_j fixes the direction of the kick and is part of the state. This makes the L² form of §3 logarithmically divergent; L^q with q slightly above 2 cures it. (ii) The yielding site relaxes completely, whatever its overstress. This is the degenerate case of the Remark (on-site factor) in Appendix A.2: P_j is unbounded on L^q(dσ).

**Overstress cap.** Because of (ii) we fix S₁ ≥ 3 (think of 10³ yield stresses, or 10⁶) and let an event release D = (z+min(|p_j|,S₁)−1) sgn p_j. This is again a stress-conserving Markov process with rates ≤ 1. It is identical to the model until a site with |p| > S₁ yields. **Theorem 3 is proved for the capped model only; without the cap we have the weaker Proposition 3′ below (every finite N, threshold growing like ½ log N).** The constant C grows like S₁^{1/q}, so s₀ grows only like (1/q) log S₁. Because the two processes coincide until a site with |p| > S₁ yields, the theorem also says something about the *uncapped* model: for s ≥ s₀(T;S₁), trajectories in which no site with |p| > S₁ has yielded contribute at most e^{−Nr₀t+o(t)} to E[e^{−sK_t}].
*How restrictive is the cap?* The matrix 𝒢 is symmetric with on-site block −1, and negative semidefinite for every L (the mean on-site values a, b of the xx and xy elements obey a+b < 1, so ab < ¼; with sin² ≤ 2−2cos every Fourier block of −𝒢 has a non-negative determinant). From zero stress σ stays in its range, and the elastic energy Φ = −⟨σ,𝒢⁺σ⟩ ≥ 0 (𝒢⁺ = pseudo-inverse) changes at an event by −2Dp_j+D² = (z−1)²−p_j² exactly (`code/energy_identity.py`: to 10⁻¹³ over 4000 events). Hence Σ_kp_{j_k}² ≤ Σ_k(z_k−1)² along every trajectory of the uncapped model, and the number of events with |p_j| > S₁ is at most S₁^{−2}Σ_k(z_k−1)². For typical z this is a fraction S₁^{−2} of all events: 10⁻⁶ for S₁ = 10³, 10⁻¹² for S₁ = 10⁶. This does not remove the cap from the theorem: (z−1)² has no exponential moment, so the identity does not control rare trajectories on the exponential scale.

> **Theorem 3.** For the tensorial model with cap S₁ there is a constant C(S₁) < ∞, independent of N, t, s and T, such that for all L ≥ 6, all T > 0, every initial state and all s ≥ s₀(T) := 1/T+log T+log(2C(S₁))
>  lim_{t→∞} (1/(Nt)) log E[e^{−sK_t}] = −e^{−1/T}.
> More precisely, for s > s₀(T) there are constants t₀, c₁ (depending on s, T and S₁, but not on N or on the initial state) such that for t ≥ t₀
>  E[e^{−sK_t}] ≤ exp{−N[r₀t − c₁ log t − c₁]}.  (6.0)
> Hence Corollary 2 holds for the capped tensorial model, with s₀(T) in place of 1/T+log T+c₀. Numerically log(2C) ≈ 5.2 for S₁ = 10³ (q = 2.35; L = 8 and 64; local maximisation of the four integrals by reviewers 2 and 4; random sampling with `code/theorem_tensor.py` gives 5.05–5.10) and ≈ 7.8 for S₁ = 10⁶ (sampling, `data/theorem_tensor.txt`).

The proof is in Appendix D.1.

*Remarks.* (i) No condition on the final stress and no separate treatment of large stresses is needed, in contrast to the scalar model, where the release δ ~ |σ_j| is unbounded. (ii) (6.0) is uniform in N and in the initial state. With the lower bound, the value −r₀ is found in every order of the limits N → ∞, t → ∞ for all initial states with bounded mean |σ_i(0)|.

### 6.2a Without the cap: exact freezing at every finite N

For the model as implemented in §6.1, without any cap, the same statement holds at each finite N; only the uniformity in N is lost.

> **Proposition 3′.** Let L ≥ 6 and Λ_L = Σ_i‖𝒢_i‖. For the tensorial model *without cap*, every T > 0 and every initial state,
>  ψ_N(s) = −e^{−1/T} for all s ≥ s₀(T,N) := 1/T + log T + (1/q) log(NΛ_L) + c₄, q = 2.25,
> with c₄ < ∞ independent of N and T. So 0 < s*_N(T) < ∞ for every T and every N, k_N > 0 for s < s*_N(T), k_N ≡ 0 for s > s*_N(T), and (3.2a) holds for s*_N.
> (Λ_L = 7.1, 11.8, 15.1, 18.6, 28.8 for L = 6, 16, 32, 64, 512; it grows like 4.9 log L. So the bound on s*_N grows like 0.44 log N. Reviewer 5 estimated c₄ ≈ 5.6 from sampled suprema; at T = 1 the bound is then about 9.4 for L = 8 and 11.6 for L = 64, far above the measured s*_N ≈ 0.9, which converges with N, §6.3.)

The proof is in Appendix D.2. It replaces the L^q norm by a uniformly local one.

### 6.3 Numerical results, tensorial model

The method is that of §4. A candidate event consists of a site, a release and a new angle; the three are drawn from tabulated densities (`code/tens3.c`). The guide has more factors than in the scalar model (§4.2, "Guide for the tensorial model"), because the tensorial kernel has stress modes that relax slowly and because the guide must get steeper at large stresses. Runs have 45–90 events per site, of which the first third is dropped. Each point (T, L, M) has one to six guides, with starts below, at and above the stationary stresses (rescaled states of the unbiased dynamics; zero stress itself cannot be used at e = 0, because X = 0 there). What the factors of the guide do, tests of the guide and of the start, and all values for all populations are in Appendix E.7.

**Transition line**, s*(T) for each size, with the complete guide (at T ≥ 0.5 see also the correction below; `make_tables.py tsstar`; last row log ρ̃ = s*−log T for T → ∞):

| T | L = 6 | L = 8 | L = 12 | L = 16 | L = 24 | L = 32 |
|---|---|---|---|---|---|---|
| 0.1 |  | 0.0023(1) | 0.0023(1) | 0.0023(1) |  |  |
| 0.15 |  | 0.0172(1) | 0.0173(1) | 0.0174(1) |  |  |
| 0.2 |  | 0.0526(1) | 0.0529(1) | 0.0531(1) | 0.0532(2) |  |
| 0.3 | 0.1625(3) | 0.1635(3) | 0.1643(3) | 0.1653(14) | 0.1658(28) | 0.1619(9) |
| 0.5 | 0.4128(8) | 0.4155(12) | 0.4159(22) | 0.4149(26) | 0.4094(30) |  |
| 1 | 0.9042(21) | 0.9063(23) | 0.9034(32) | 0.9000(57) | 0.8880(100) |  |
| 2 |  | 1.4979(22) | 1.4964(30) | 1.4903(44) | 1.4773(80) |  |
| ∞: log ρ̃ |  | 0.7081(22) | 0.7058(48) | 0.6980(60) | 0.6960(185) |  |

(`data/tensor_E0_new.json`. Mean over the runs with the largest population, with the correction for the finite population of §4.2. Only guides that were used with the largest population at two or more sizes L ≥ 8 count, so that the sizes can be compared, and only if their log ρ̃ is not more than 0.015 below the best. The error contains 1.5 times the block error, which is the scatter between independent runs, the correction itself, and half the difference between the guides. Populations: L = 6: 19200 for T = 0.5 and 1; L = 8: 38400 for T = 1, 2 and ∞; L = 12: 19200 for T = 1, 2 and ∞; L = 16: 9600 for T ≥ 0.5; L = 24: 2400; L = 32: 1200; other points with T ≥ 0.2: 2400–4800. For T ≤ 0.15 no guide is needed.)

*Population and extrapolation.* At T ≥ 0.5 the uncorrected log ρ̃ still rises with M, by 0.001–0.008 for a factor of 4 (L = 12 and 16). We therefore use the correction D/2 of §4.2. At the largest populations it is at most 0.006 for L ≤ 16, but 0.003–0.018 for L = 24, where M is only 2400. The corrected values for different M agree within their errors, which contain the correction (Appendix E.7), but they still rise: by 0.0025 on average for a factor of 4 in M (T ≥ 0.5, L = 8–16, M ≥ 2400; 10 of 11 changes are positive), against 0.0044 without the correction. So the correction removes about half of the dependence on M, and s* at T ≥ 0.5 is probably still too low by a few 10⁻³ (in the limit N → ∞ by 0.004–0.010, see the correction below). A direct test: at L = 8 the corrected log ρ̃ from M = 4800 is 0.9041(27), 0.8020(36), 0.7089(69) for T = 1, 2, ∞, where the correction is 0.002–0.007; later runs with M = 38400, where it is below 0.002, gave 0.9063(23), 0.8047(22), 0.7081(22). For T ≤ 0.3 the correction is smaller than 0.003.

Further reasons for caution: (i) D comes from six blocks, so one run gives D/2 only within a factor of about two. (ii) The test of §4.2 covers variances of S_n up to about 20 within a correlation time. At L = 24 and T ≥ 1 the variance reaches 10–120, and it is not known whether the second order is enough there. (iii) At L = 8 D/2 falls only from 0.004 to 0.002 between M = 4800 and 38400, not in proportion to 1/M. So a part of it is not caused by the population; it may come from the slowest stress modes, which remember the 50 different configurations of the start. The point L = 32, T = 0.3 (one run, M = 1200, N/M = 0.85) shows the limits: its corrected value is 0.003 lower than the fit below, 3.6 of its errors. It is not used in the fit.

Main fit (`extrapolate.py tensor`): the values of the table, i.e. the largest M of each size L ≥ 8, linear in 1/N (M ≥ 2400, at T = 0.15 all M). Comparison fits: all points with M ≥ 2400; all M; and the uncorrected values with a fitted term −bN/M. Half of the largest difference is included in the error. At T ≥ 1 the points at L = 24 have a weight of only 9–19 % in the result, because of their large errors; so there the limit comes from L = 8–16.

| T | sizes | s*(N → ∞) | log ρ̃ = s*−log T | slope in 1/N | χ²/dof | comparison fits minus main fit (10⁻⁴): all M ≥ 2400 / all M / uncorrected, −bN/M |
|---|---|---|---|---|---|---|
| 0.15 | 8, 12, 16 | 0.0174(3) | 1.9146(3) | -0.02(3) | 0.0 | — / — / — |
| 0.2 | 8, 12, 16, 24 | 0.0533(2) | 1.6627(2) | -0.05(2) | 0.0 | — / -1 / +0 |
| 0.3 | 8, 12, 16, 24 | 0.1651(9) | 1.3690(9) | -0.10(6) | 0.2 | — / -12 / -2 |
| 0.5 | 8, 12, 16, 24 | 0.4128(26) | 1.1060(26) | 0.19(19) | 1.2 | +1 / -21 / +8 |
| 1 | 8, 12, 16, 24 | 0.8977(47) | 0.8977(47) | 0.57(36) | 0.7 | -10 / -17 / -29 |
| 2 | 8, 12, 16, 24 | 1.4887(61) | 0.7956(61) | 0.63(43) | 1.9 | -22 / -63 / -24 |
| ∞ | 8, 12, 16, 24 | — | 0.6985(66) | 0.62(42) | 0.3 | -15 / -20 / -66 |

**Jump**, T·k(s*⁻)/r₀ for each size, with the complete guide (at T ≥ 0.5 see also the correction below; `make_tables.py tkstar`):

| T | L = 6 | L = 8 | L = 12 | L = 16 | L = 24 | L = 32 |
|---|---|---|---|---|---|---|
| 0.1 |  | 40.3(1.4) | 38.9(1.4) | 41.0(1.5) |  |  |
| 0.15 |  | 6.610(234) | 6.370(225) | 6.214(220) |  |  |
| 0.2 |  | 2.545(90) | 2.454(87) | 2.594(92) | 2.577(91) |  |
| 0.3 | 1.081(38) | 1.065(38) | 1.096(39) | 1.060(37) | 1.108(39) | 1.091(55) |
| 0.5 | 0.601(30) | 0.606(17) | 0.588(17) | 0.571(29) | 0.581(17) |  |
| 1 | 0.420(15) | 0.393(14) | 0.385(14) | 0.383(14) | 0.362(10) |  |
| 2 |  | 0.323(11) | 0.321(16) | 0.310(11) | 0.313(9) |  |
| ∞ |  | 0.274(10) | 0.263(9) | 0.264(9) | 0.266(8) |  |

(Mean over the same runs as for s*. The error is 5 %, the scatter between runs, divided by the root of their number.) At T = 0.1, 0.2 and 0.3 no decrease with L is seen; at T = 0.15 k falls by 6 % from L = 8 to 16, within the errors. At T ≥ 0.5 k is smaller at L = 24 than at L = 8, by 3–8 %: fits k ∝ N^{−x} for L ≥ 8 (`make_tables.py tkexp`) give x = 0.021(12), 0.036(9), 0.017(9), 0.012(11) at T = 0.5, 1, 2, ∞. (If one takes at each size only the run with the largest log ρ̃, as in the scalar model, the decrease is 13 % at T = 1 and absent at T = 0.5, 2 and ∞.) This decrease is of the order of the systematic error of k, which is about 10 % (§5.1). Inside our own data nothing shows that it is an error: at fixed L there is no dependence on M beyond the errors (Appendix E.7), and at L = 24, T = 0.2, 0.3 and 0.5, guides with about half the exponents give no larger log ρ̃ beyond the errors (Appendix E.7, table "All populations"; these guides were used with the largest population at this size only and are not in the tables above). But up to L = 16 it is an error of the guide, as shown below ("Correction"): with a better guide k does not decrease between L = 8 and 16. At L = 24 there is no run with N/M small enough to decide. N varies there by a factor of 4 only (36 in the scalar model), and a slow decrease, like N^{−0.05}, is not excluded. In units of the unbiased activity k(s*⁻)/k(0) = 0.83 (T = 0.1), 0.56 (T = 0.15), 0.48 (T = 0.2), 0.39 (T = 0.3), 0.33 (T = 0.5), 0.21 (T = 1), 0.13 (T = 2).

**Check by a separately written program.** An internal AI reviewer (a fresh-context session of the same model, not independent) who was given only §1.1, §1.2, §2, §4.1 and §6.1, and none of our numbers, wrote a program from scratch, with other proposals, other guides and larger populations, and measured five points at e = 0 (internal AI check, not included; comparison: `make_tables.py tindep`):

| L | T | log ρ̃(0⁺): this work | separate program | T k(s*⁻)/r₀: this work | separate program | largest M: this work / separate program |
|---|---|---|---|---|---|---|
| 6 | 0.3 | 1.3664(3) | 1.3664(1) | 1.081(38) | 1.100(7) | 4800 / 64000 |
| 6 | 0.5 | 1.1060(8) | 1.1062(3) | 0.601(30) | 0.622(5) | 19200 / 64000 |
| 6 | 1 | 0.9042(21) | 0.9039(3) | 0.420(15) | 0.413(3) | 19200 / 64000 |
| 8 | 1 | 0.9063(23) | 0.9065(6) | 0.393(14) | 0.416(9) | 38400 / 40000 |
| 8 | ∞ | 0.7081(22) | 0.7067(10) | 0.274(10) | 0.288(4) | 38400 / 128000 |

log ρ̃ agrees within the errors at all five points. k agrees within 6 %; the value of the separately written program is larger at four of the five points, by 3 % on average.

**Correction of our values at T ≥ 0.5.** We ran the separately written program ourselves at L = 12, 16 and 24 (`code/independent/`, `data/independent_tensor_large.json`). Its guide has only the two factors X^{−α₁N}Φ^{−α₂N/2} ("simple guide"). At L = 12 and 16 its best guide gives a larger log ρ̃ than our best complete guide at the largest M: without the correction D/2 by 0.002–0.011, i.e. 2–7 standard errors, and with it by up to 0.009, about one standard error. Its k is larger than in our tables by 6–16 %. Our own program gives the same as the separately written one when it uses the simple guide (`data/tensor_simple_guide.json`): at L = 12, T = 1, M = 9600 we find log ρ̃ = 0.9055(14), 0.9104(18), 0.9065(13) and T k/r₀ = 0.428, 0.429, 0.422, while the complete guide with twice the population gives 0.9034(32) and 0.385. So the difference comes from the guide. The one-body part exp(−Σ(q₁+q₂+q₃)) was fitted at L = 12 with M = 1200. It makes the complete guide too strong at T ≥ 0.5 unless N/M is very small; log ρ̃ and k are then too small, and the error grows with L. A finite population lowers the uncorrected log ρ̃ on average, whatever the guide (§4.2), so the guide with the larger uncorrected log ρ̃ is the better one. Our own program shows this at L = 16 with half the population: simple guide 1.1080(8), 0.9042(13), 0.8015(6), 0.6997(15) at T = 0.5, 1, 2, ∞ (M = 4800), complete guide 1.1056(9), 0.8945(17), 0.7934(17), 0.6922(12) (M = 9600). Its results, from both programs (for every guide the mean over its runs with N/M ≤ 0.055, weights 1/error² for log ρ̃ and M for k; then the guide with the largest log ρ̃ before the correction D/2 counts, and its corrected value is given; `make_tables.py tsimple`, all runs in Appendix E.7):

| T | L = 6 | L = 8 | L = 12 | L = 16 | N → ∞: s* | T k(s*⁻)/r₀ | complete guide (tables above): s* | T k(s*⁻)/r₀, two largest sizes |
|---|---|---|---|---|---|---|---|---|
| 0.5 | 0.4131(3), 0.622 | 0.4151(4), 0.622 | 0.4164(6), 0.623 | 0.4171(12), 0.642 | **0.4167(16)** | **0.63(2)** | 0.4128(26) | 0.58 |
| 1 | 0.9039(3), 0.413 | 0.9065(7), 0.416 | 0.9078(5), 0.420 | 0.9075(28), 0.426 | **0.9077(14)** | **0.42(1)** | 0.8977(47) | 0.37 |
| 2 |  | 1.4983(13), 0.352 | 1.5008(29), 0.352 | 1.4957(12), 0.365 | **1.4983(26)** | **0.36(1)** | 1.4887(61) | 0.31 |
| ∞ |  | 0.7080(24), 0.299 | 0.7087(20), 0.297 | 0.7051(35), 0.306 | **log T+0.7069(20)** | **0.30(1)** | log T+0.6985(66) | 0.27 |

(Each cell: s*_N, or log ρ̃ for T = ∞, and T k(s*⁻)/r₀. L = 6, and L = 8 in part, are values of the reviewer. T = 2 was run with our program only. N → ∞: mean of L = 12 and 16; error of s*: the largest deviation of the three sizes L = 8, 12 and 16 from this mean, at least the error of the mean and 0.001; error of k: half the range of the three sizes, at least 3 %.)

* These values replace those of the tables above at T ≥ 0.5; the summary (§0) contains them. (Note added in the preparation of this submission: these corrected values were obtained in the last hour of the run; the internal AI reviewer 18 checked the correction, but this section was not reviewed again after its final wording.) s*(N → ∞) is larger than with the complete guide by 0.004–0.010, i.e. by one to two of its standard errors, and k is larger by 10–15 %. At L = 8 both guides give the same s*_N within the errors, and k differs by 3–9 %.
* Between L = 8 and 16 s*_N does not change by more than two standard errors, and k(s*⁻) does not decrease. The decrease of both up to L = 16 in the two tables above is an error of the complete guide. At L = 24 the population is too small as well. There are only runs with larger N/M: with the complete guide k is too small (0.36 at T = 1), with the simple guide and M = 3000 too large (0.47). Both show the jump.
* With the simple guide the remaining error of k has the other sign: if M is too small, k is too large (T = ∞, L = 12, guide (0.35, 0.45): 0.335 and 0.307 for M = 8000 and 32000). N/M grows from about 0.003 at L = 8 to 0.01–0.05 at L = 16, so the increase of k by 2–4 % can be due to this, and a small decrease could be hidden. At equal N/M none is seen (T = 1, guide (0.18, 0.42), N/M = 0.015–0.021: k = 0.417–0.429 at L = 12, 0.436 at L = 16).
* Choice of the exponents. At T = 0.5 and 2 the values come from one pair; other pairs at L = 12 give no larger uncorrected log ρ̃, and k = 0.611–0.631 at T = 0.5 and 0.347–0.364 at T = 2 (last table of E.7). At T = 1 and ∞ the best of the three pairs is the one with the largest α₂, and k falls towards it (L = 12: 0.435, 0.424, 0.420; L = 16: 0.446, 0.436, 0.426 at T = 1; 0.312, 0.300, 0.297 and 0.333, 0.326, 0.306 at T = ∞). Pairs beyond it (L = 12, M = 4800, same table) give no larger uncorrected log ρ̃ either: at most 0.905 at T = 1 and 0.704 at T = ∞, against 0.907 and 0.708; a part of the difference may come from the smaller M. Their k is 0.40–0.44 and 0.29–0.31, within 5 % of the values used. At L = 16 no such pairs were run. So k may still be too large by a few per cent, in favour of a jump.
* At T ≤ 0.3 nothing has to be corrected: at T = 0.2 and 0.3 (L = 12, and 16 at T = 0.3) the simple and the complete guide with the same M agree in log ρ̃ within the errors and in k within 8 % (last table of E.7), and at L = 6, T = 0.3 the two programs agree in k within 2 %.

**Active branch**, L = 12 (`make_tables.py tcompact`; `data/tensor_branch_new.json`). At T ≤ 0.3: complete guide, M = 1200. At T ≥ 0.5: simple guide for ψ = −r₀ (M = 9600); both guides for −r₀ < ψ < 0, the simple one with M = 3600 (`data/tensor_branch_simple.json`), the complete one with M = 4800 (1200 for ψ/r₀ = −0.25 at T = 0.5), where the run with the larger log ρ̃ counts; M = 1200 and no guide for ψ ≥ 0. The correction for the finite population is not applied. Larger populations and the correction raise s by 0.001–0.005 at ψ = −r₀ and T ≥ 0.5 (compare the table of the simple guide above); in the rows with ψ > −r₀ and the simple guide D/2 is below 0.0015, except 0.006 and 0.004 at T = ∞, ψ/r₀ = −0.99 and −0.95. For ψ > −r₀ the exponents of the guide are multiplied by (1−e/T)^p, with p = 3 for the simple guide and several p between 1 and 3.8 for the complete one; of these the run with the largest log ρ̃ counts:

| ψ/r₀ | s | k/r₀ | s | k/r₀ | s | k/r₀ | s | k/r₀ | s | k/r₀ | log ρ̃ | T k/r₀ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | **T = 0.2** |  | **T = 0.3** |  | **T = 0.5** |  | **T = 1** |  | **T = 2** |  | **T = ∞** |  |
| -1.00 | 0.0530(5) | 12.5 | 0.1646(12) | 3.67 | 0.4156(6) | 1.25 | 0.9069(12) | 0.428 | 1.4983(14) | 0.176 | 0.7033(9) | 0.306 |
| -0.99 | 0.0525(3) | 11.8 | 0.1620(4) | 3.64 | 0.4072(7) | 1.3 | 0.8819(9) | 0.466 | 1.4435(9) | 0.205 | 0.6710(17) | 0.329 |
| -0.98 | 0.0516(3) | 11.3 | 0.1591(3) | 3.77 | 0.4000(6) | 1.34 | 0.8612(9) | 0.479 | 1.3979(15) | 0.223 | 0.6421(9) | 0.354 |
| -0.95 | 0.0492(2) | 12.4 | 0.1520(5) | 3.78 | 0.3774(8) | 1.41 | 0.8018(4) | 0.546 | 1.2802(10) | 0.284 | 0.5629(15) | 0.408 |
| -0.90 | 0.0453(1) | 14.4 | 0.1390(5) | 4.26 | 0.3450(5) | 1.53 | 0.7208(5) | 0.651 | 1.1246(5) | 0.361 | 0.4524(8) | 0.495 |
| -0.80 | 0.0385(1) | 15.1 | 0.1170(6) | 4.62 | 0.2876(17) | 1.84 | 0.5881(2) | 0.833 | 0.8941(3) | 0.503 | 0.2744(5) | 0.642 |
| -0.65 | 0.0294(1) | 17.5 | 0.0880(2) | 5.74 | 0.2143(1) | 2.24 | 0.4322(1) | 1.09 | 0.6415(8) | 0.686 | 0.0696(6) | 0.839 |
| -0.50 | 0.0214(1) | 20.1 | 0.0634(1) | 6.59 | 0.1537(1) | 2.69 | 0.3070(1) | 1.31 | 0.4477(1) | 0.865 | -0.0940(3) | 1.02 |
| -0.25 | 0.0099(1) | 23.1 | 0.0290(1) | 8.02 | 0.0699(1) | 3.31 | 0.1380(1) | 1.66 | 0.1970(1) | 1.14 | -0.3111(7) | 1.31 |
| 0.00 | 0.0000(1) | 26.9 | 0.0000(1) | 9.33 | 0.0000(1) | 3.83 | 0.0000(1) | 1.97 | 0.0000(1) | 1.41 | -0.4874(8) | 1.58 |
| 0.50 | -0.0165(1) | 33.2 | -0.0480(1) | 11.3 | -0.1156(2) | 4.83 | -0.2218(1) | 2.55 | -0.3026(1) | 1.92 |  |  |
| 1.00 | -0.0305(1) | 38.5 | -0.0884(2) | 13.4 | -0.2120(3) | 5.63 | -0.3994(1) | 3.09 | -0.5331(1) | 2.43 |  |  |

* ψ = 0 returns s = 0 within 0.0001 at all T.
* k(s) decreases to a finite value at s*, as in the scalar model, smoothly within the scatter of k of 5–10 %. Near s* it falls steeply at high T, in the same way as there (§5.2).
* χ_s on the active branch is finite (`make_tables.py tchi`).
* The convexity test of §5.2 fails in 0 of the 21 intervals (`consist.py tensor`; L = 12 and 16). The rows with L = 16, T = 0.3 (M = 1200) are used only for this test and for Figure 2. The data file also contains L = 16 at T = 1 and ∞ (complete guide, M = 2400). These rows are not used: at ψ/r₀ = −0.8 runs with different guides scatter by 0.02 in s, and s is lower than at L = 12 by the same amount, so the population is too small.
* *Global check of k* (`consist.py integral tensor`). The exact relation s*_N = ∫₀¹ dx r₀/k(x), x = ψ/r₀+1, of §5.1 uses the k of all rows. The integral deviates from the directly measured s*_N by +1.1, +0.3, +0.7, +0.2, +0.2, −0.9 % at T = 0.2, 0.3, 0.5, 1, 2, ∞ (at T = ∞ the change of log ρ̃ between ψ = 0 and −r₀ takes the place of s*_N). On −1 < ψ/r₀ < −0.65 alone it deviates by +1.5, +1.4, +1.6, +0.6, +0.4 and −0.6 % at the same temperatures, so on average k is right within about 2 % on this part. (The same holds for the scalar model at T ≥ 0.5.) On −1 < ψ/r₀ < −0.95 the deviation is −2.5(25), −2.7(12), 0.0(8) and −0.7(13) % at T = 0.5, 1, 2, ∞ (error from s only): there k is rather too large, by up to 3 %. At T ≤ 0.3 the errors of s are too large for this part. The single value k(s*⁻) is not tested: an error of 10 % in it changes the integral over −1 … −0.65 by only 0.2 %. This check found two errors of earlier versions. (i) Our first runs at T ≥ 1 (M = 1200, p = 1 and 1.6) had guides that were too strong for ψ/r₀ between −0.95 and −0.5; the integral was too large by 5 % at T = 1 and 2. Larger populations and weaker guides (p up to 3.8) raised s by up to 0.03 and k by up to 9 %. (ii) With the complete guide in all rows (`consist.py integral tensor complete`) the integral was still too large, at T = 0.5, 1, 2 and ∞ by 2.7, 4.3, 4.0 and 0.6 % on −1 < ψ/r₀ < −0.65, and by 6.5(37), 6.9(29), 5.4(14) and 3.7(20) % on −1 < ψ/r₀ < −0.95. The simple guide raises s by up to 0.016 and k by up to 12 % in the rows −0.99 … −0.65, and these deviations become smaller, as given above (at T = ∞ only the second one). This supports the correction above without the use of a second program.

**The localised state.** As in §5.5, trajectories near zero stress form a scale-invariant chain that does not depend on T. Homogeneous functions of degree −αN of the stresses are reproduced with a factor Λ(αN), whatever their shape; log Λ is convex in α, and log ρ̃_loc = min_α log Λ(αN). There is no symmetry here that fixes the position of the minimum. We use X^{−α₁N}Φ^{−α₂N/2} times a shape factor of degree zero, exp(−0.98 b Σ_i|σ_i|/(X/N)), with α = α₁+α₂ (`code/localised_tensor.py`, `data/localised_tensor.json`, 60–90 events per site). Each entry: log Λ(αN), drift N⟨Δ log X⟩ per event:

| L | M | (α₁, α₂, b): log Λ(αN), drift |
|---|---|---|
| 8 | 1600 | (0.25, 0.25, 0.3) 0.623(2), 0.40; (0.50, 0.00, 0.3) 0.627(1), 0.37; (0.25, 0.45, 0.3) 0.568(2), 0.15; (0.25, 0.45, 0.6) 0.537(3), 0.12; (0.25, 0.45, 0.1) 0.569(2), 0.14; (0.45, 0.25, 0.3) 0.574(2), 0.15; (0.70, 0.00, 0.3) 0.554(3), 0.12; (0.30, 0.60, 0.3) 0.548(3), 0.02; (0.30, 0.60, 0.6) 0.520(3), -0.01; (0.50, 0.40, 0.3) 0.545(2), 0.03; (0.30, 0.70, 0.3) 0.541(3), -0.01; (0.40, 0.70, 0.3) 0.537(2), -0.02 |
| 8 | 6400 | (0.45, 0.25, 0.3) 0.573(1), 0.14; (0.50, 0.40, 0.3) 0.548(2), 0.03 |
| 12 | 1600 | (0.45, 0.25, 0.3) 0.567(2), 0.15; (0.50, 0.40, 0.3) 0.537(1), 0.03 |
| 12 | 6400 | (0.45, 0.25, 0.3) 0.573(1), 0.15; (0.50, 0.40, 0.3) 0.545(2), 0.06 |
| 16 | 1600 | (0.45, 0.25, 0.3) 0.563(1), 0.15; (0.50, 0.40, 0.3) 0.531(1), 0.05 |

(The true Λ does not depend on the shape, i.e. on b. So the differences between rows with the same exponents and different b, up to 0.03, are the bias of the population; the largest value counts.) The drift, which is the derivative of −log Λ with respect to α, vanishes near α = 0.95, so the minimum lies there. At α = 0.9 we find log Λ = 0.548(2) and 0.545(2) for L = 8 and 12 (M = 6400), and 0.531(1) for L = 16 with the smaller population M = 1600, which still lowers the value. So log ρ̃_loc ≈ 0.55. For every α log Λ(αN) is an upper bound of log ρ̃_loc; at α = 0.7, where the population matters less, it is 0.573, 0.573 and 0.563. The active state has log ρ̃(0⁺) ≈ 0.71 at T = ∞ and more at lower T. So the localised state loses by about 0.15, as in the scalar model. The slopes of §5.5 are A ≈ 0.55 and B ≈ 1.1 at all three sizes. Both are positive, so here too the localised state gains when its stresses grow.

**Finite observation time.** Law of K at L = 6 and 8, as in §5.3 but with fewer runs. The histories that stay active are sampled with the complete guide (β = 0), those that freeze with X^{−αN}. At L = 6 a second set of runs uses X^{−αN} for all histories (`data/finite_law_tensor.json`, `finite_law_tensor_X.json`; the table combines both):

| T | r₀t | L = 6: s_eq; depth | L = 8: s_eq; depth | K_fr/N | K_act/N | T k_act/r₀ | U |
|---|---|---|---|---|---|---|---|
| 0.3 | 5 | undecided |   |  | | |  |
| 0.3 | 10 | [0.2394(285); 7–19] |   | 5.3(11) | 18.8(21) | 0.564(63) | 0.60 |
| 0.3 | 20 | [0.2130(287); 29–34] | [0.2209(209); 37–55] | 1.8(1) | 47.9(12) | 0.718(18) | 0.66 |
| 0.3 | 40 | [0.1911(296); 58–70] |   | 1.9(2) | 124.8(15) | 0.936(11) | 0.66 |
| 0.3 | ∞ (§6.3) | **0.1625** | **0.1635** |  |  | **1.065** | 0.67 |
| 0.5 | 10 | undecided |   |  | | |  |
| 0.5 | 20 | undecided |   |  | | |  |
| 0.5 | 40 | [0.4860(263); 22–32] |   | 2.4(1) | 35.2(17) | 0.440(21) | 0.66 |
| 0.5 | 80 | [0.4575(183); 49–59] |   | 2.9(1) | 76.0(5) | 0.475(3) | 0.67 |
| 0.5 | ∞ (§6.3) | **0.4131** | **0.4151** |  |  | **0.622** | 0.67 |
| 1 | 20 | one peak |   |  | 4.1 | 0.204 |  |
| 1 | 40 | undecided |   |  | | |  |
| 1 | 80 | [1.0134(311); 44–53] |   | 3.1(13) | 24.4(8) | 0.305(10) | 0.66 |
| 1 | 160 | [0.9710(1144); 43–127] |   | 3.7(4) | 52.7(20) | 0.329(12) | 0.67 |
| 1 | ∞ (§6.3) | **0.9039** | **0.9065** |  |  | **0.416** | 0.67 |

At the longest times the law of K has two peaks at all three temperatures, and the minimum between them gets deeper with time. At shorter times there is one peak, or the runs do not decide. The bias of equal weight approaches s*_N from above: s_eq−s*_N = 0.050 and 0.029 at r₀t = 20 and 40 (T = 0.3), 0.073 and 0.044 at 40 and 80 (T = 0.5), 0.110 and 0.067 at 80 and 160 (T = 1). A doubling of t reduces it by a factor of 1.6–1.8; the leading term (log t)/t of (5.1a) gives 1.6–1.7. The sampling is worse than for the scalar model: one to three runs carry each peak (hence the brackets), and the formal population error is 0.02–0.1. However, the two sets of runs, with different guides for the active histories, each give two peaks at four points (T = 0.3 and 0.5, L = 6, the two longest times), and there their values of s_eq agree within 0.006.

**Conclusion for the tensorial model.** *Proved:* at every finite N and every T > 0 the model is exactly frozen above a finite s*_N(T) (Proposition 3′). The bound is uniform in N only with the cap of §6.2 (Theorem 3). So for N → ∞ the line of singularities is proved for the capped model; for the model as defined it rests on the numbers, in which s*_N changes little with N. *Numerical:* k jumps at s*(T) at every T studied; with the better guide the jump does not decrease between L = 8 and 16 at T = 0.5, 1, 2 and ∞; at L = 24 it is present as well, but k is known there only within about 20 %; at the three temperatures studied (T = 0.3, 0.5, 1; L = 6, and L = 8 at T = 0.3) the law of K has two peaks at long times; the state localised near zero stress loses by about as much as in the scalar model. So the tensorial model behaves like the scalar one: no end point at finite temperature is seen. The evidence is weaker than for the scalar model, because the sizes are smaller, the population matters more, and there are fewer finite-time data.

## 7. Relation to the sources and novelty

* **arXiv:2305.00219 (PRX 13, 031034)** defines both models, gives τ_α(T), χ₄ and finite-size scaling around its T = 0 critical point, and poses the question ("It would also be interesting to study whether such a critical point exists in elastoplastic models"). Nothing in it concerns biased trajectories. We use its definitions and τ_α(T) (via arXiv:2209.08861 for the scalar model) as validation.
* **arXiv:1003.3161 (Elmatad, Jack, Chandler, Garrahan)**: in softened FA models the first-order line in the (T,s) plane ends at a finite-temperature critical point. arXiv:1210.1614 finds the same in the softened East model. §3.4 explains what is different here.
* **arXiv:cond-mat/0701757 (PRL 98, 195702)** and **arXiv:0810.5298 (Garrahan et al.)**: first-order transition at s = 0 in hard KCMs. The low-temperature behaviour found here, s*(T) → r₀/k(0) → 0, is of this type.
* **arXiv:1603.06892 (Turci, Royall, Speck)**: an active/inactive transition in an atomistic model.
* **Methods**: cloning, arXiv:cond-mat/0511248 (Giardinà, Kurchan, Peliti), arXiv:cond-mat/0612561 (Lecomte, Tailleur); adaptive and guided versions, arXiv:1601.06648 (Nemoto et al.), arXiv:1708.00459, arXiv:1708.09482 (Ray, Chan, Limmer); fixed number of events, arXiv:1311.1031 (abstract opened).
* **Search for newer work** (2026-12-31, repeated 2027-01-01; the run's search notes are not included; arXiv phrase searches; Semantic Scholar lists of the 39 citers of 2305.00219, the 76 citers of 1003.3161 and the 48 citers of 2209.08861): no study of activity-biased ensembles, large deviations or trajectory phase transitions of elastoplastic models. Closest: arXiv:1611.08239, 1912.02465, 2002.00905, 2312.03627, 2602.22198, 2604.03573, 2612.39561, and, new in the second search, 2612.49611 (tensor networks for dynamical phase transitions in kinetically constrained models and exclusion processes) and 2612.40744 (an event-based elastoplastic model of the Kovacs effect). Titles and abstracts were read; none treats this question.

New here: the exact freezing theorem for the elastoplastic models at every temperature (Theorem 1, uniform in N; Theorem 3 and Proposition 3′ for the tensorial model); the resulting topology of the phase diagram (a continuous line of singularities over the whole temperature axis, Corollary 2); the proof that k jumps on this line at every fixed size in the limit T → 0 (Theorem 6); the numerical phase diagram s*(T), jump k(s*⁻), high- and low-temperature limits, for both models; the solution of a mean-field version, with a proof, for its discrete-time form with bounded stress, that the transition at s*(T) is first order at every temperature (Theorem 5).

## 8. What is proved, what is numerical, what is open

**Proved** (N = L²; every L ≥ 6 unless stated otherwise)
1. *Scalar model, every T > 0* (kernel constants evaluated in double precision; error bounds for L ≥ 257 from sampled maxima). k_N = 0 and ψ_N = −r₀ exactly for s > s*_N(T), k_N > 0 for s < s*_N(T), and −log(1−r₀)/k_N(0) ≤ s*_N(T) ≤ 1/T+log T+c₀ with c₀ < ∞ (computed value 5.33; t → ∞ at fixed N). The same holds for ψ = limsup_N ψ_N. s*(T) is locally Lipschitz in T, uniformly in N, and s*(T)−log T has a limit in [0,c₀] for T → ∞. So the line of singularities exists at all temperatures and has no end point (Theorem 1, Corollary 2).
2. *Tensorial model as implemented in §6.1.* The same at every finite N, with an upper bound that grows like 0.44 log N (Proposition 3′). The bound is uniform in N if the overstress released per event is capped at an arbitrary finite value (Theorem 3). The lower bound needs no cap.
3. *Scalar model, fixed L ≥ 6, T → 0.* There is T₀(L) > 0 such that k_N jumps at s*_N(T) for 0 < T < T₀(L) (Theorem 6; t → ∞ at fixed N). T₀(L) is extremely small and tends to 0 for L → ∞. So this says nothing about N → ∞ at fixed T, or about the temperatures of §5.
4. *Scalar model, 0.015 ≤ T ≤ 0.05, for the 70 sizes between L = 6 and 512 for which the constant Θ was computed.* Histories on which no stress ever exceeds 0.018, and on which the cost X stays above some positive multiple of N, grow more slowly than the active state, with a bound that does not grow with N; for vanishing stresses this holds up to T = 0.093 (Proposition 4). This excludes one of the ways in which the jump could close. It does not prove the jump.
5. *Mean-field version* (independent Gaussian kicks with the variance of the lattice kernel, discrete time with any step t_h < 1, stresses confined to |σ| ≤ K with K ≥ 2; N → ∞ before t → ∞): the transition at s*(T) is first order at every T ∈ (0,∞) (Theorem 5). The proof uses the independence of the kicks and does not carry over to the lattice. It does not exclude a further transition at s < s*(T).

*What the proofs use from the computer.* Items 1–4: constants of the elastic kernels, i.e. explicit finite sums evaluated in double precision, for L ≥ 257 with explicit error bounds (Lemma K). This is not interval arithmetic, but the margins are large. Proposition 4 uses a constant computed for every L from 6 to 64 and for eleven larger sizes up to 512. Item 5: two inequalities for a one-dimensional eigenvalue problem (κ_loc < 0.0210, γ < S₀), proved with interval arithmetic (`code/mf_certify.py`).

**Numerical**

6. *Jump of k at s*(T), t_obs = ∞.* Scalar: T = 0.05 … 10 and T → ∞; largest size L = 16 for T ≤ 0.13, 24 for T = 0.15, 48 for T = 0.2–1, 2, 5 and ∞ (64 at T = 0.2 and 0.3), 32 otherwise. Tensorial: T = 0.1 … 2 and T → ∞; largest size L = 24 (32 at T = 0.3), 16 for T ≤ 0.15. Scalar: no decrease of the jump with L is seen. Tensorial: no decrease beyond the errors (about 5 %) between L = 8 and 16; at T ≥ 0.5 k is known at L = 24 only within about 20 % (§6.3). The systematic error of k is otherwise about 10 %. A slow decrease is not excluded in either model. A population that is too small or a guide that is too weak makes k too large, i.e. errs in favour of a jump; a guide that is too strong makes k too small (§4.2, §5.1, §6.3).
7. *The localised state loses at every T* (scalar). Its growth rate does not depend on T and is a local minimum, because A+B/T > 0 with A, B > 0 (§5.5). At T ≤ 1.6, where the guide exponents of the event chain at e = 0 are smaller than ½, this comparison is what excludes a continuous freezing (§5.10). Two other mechanisms that could close the jump, rare bursts and isolated active droplets, are dismissed by scaling arguments only.
8. *Finite observation time* (scalar, T = 0.3–5, L = 6, 8, 12). At the longest times the law of K has two peaks at every T, and the minimum between them gets deeper in proportion to N. The sampling is the weak point: at 28 of the 30 points with two peaks a single run (of 30–66) carries more than half of the weight of one side, so the depths are ranges and upper values (§5.3). At fixed r₀t_obs the two peaks merge at some temperature (seen at L = 6 and 8), which moves up when r₀t_obs grows. That it has no finite limit is a scaling argument; the data cover T ≤ 5. Extrapolated to t_obs = ∞, the bias of equal weight agrees with s*_N at T = 0.3 and lies 0.0015–0.005 below it at T ≥ 0.5 (up to 2.7 standard errors); we attribute this to the extrapolation formula, which is only of leading order (§5.3).
9. *No second transition.* k(s) is smooth for 0 < s < s*(T) on the grid of §5.2 (L ≤ 16), and for s < 0 at low T (L ≤ 32, §5.6). The grid ends at e = 0.01·T; at T = 0.3, 1 and ∞ k was also followed down to e = 3·10⁻⁴ (§5.10). A transition between two active states still closer to s*(T), as in variant (C) of §5.10, would not be seen.
10. *Limits.* s*(T) ≃ r₀/k(0) → 0 for T → 0; s*(T) = log T+0.679(1) (scalar), log T+0.707(2) (tensorial) for T → ∞.
11. *Controls.* In three variants of the model the first-order line ends, and our methods find the end (§5.10; first number: mean-field version, second: lattice, L = 16): rounded cusp (w = 0.1), critical point at T ≈ 0.8, between 0.5 and 1; both yield directions, critical point between T = 0.27 and 0.28, between 0.3 and 0.4; barrier exponent ¼, the first-order line leaves s*(T) between 0.7 and 0.8 and ends inside the active phase between T = 1 and 1.2; on the lattice k jumps at T = 0.2 and 0.3 and freezes continuously at T = 1 and ∞. These controls do not test states that are inhomogeneous in space, metastable states behind a barrier, or sizes above L = 16 (24 for the rounded cusp).

**Open**
* *First order for N → ∞.* In two dimensions this is not proved at any T, and at fixed N only for T < T₀(L). A continuous freezing transition above some temperature is compatible with the theorems. For the tensorial model the jump is not proved at any T. This is the conjecture of §0.
* *Phase separation in space.* For N → ∞ active and quiet regions should coexist at intermediate activity. Our sizes do not reach this regime, the runs at L = 48 and 64 are only 10–16 events per site long (§5.1), and corrections should fall only like L^{−2/3} (§5.5). That no dilute gas of active droplets is stable is an argument, not a result.
* *Order of limits.* For s*(T) < s < s₀(T) the exchange of N → ∞ and t → ∞, and s*_N → s*, are supported by data only (§2).
* *Uniformity for the tensorial model.* Without the cap no upper bound on s*_N(T) uniform in N is known. So for N → ∞ the existence of the line is not proved for the tensorial model as defined.
* *Low T.* s*(T) → 0 for T → 0 is numerical (only the lower bound is proved).
* *Analyticity of ψ for s < s*(T)* is not proved.

**Answer to the problem.** No critical point at finite temperature is found; the evidence is that the line continues to all T, with the line of first-order transitions running from (T,s) = (0,0) to T = ∞ (numerical, at the sizes studied). Statements 1–3 of §0 say which part of this is proved.

## References

In the text, sources are cited by arXiv number (https://arxiv.org/abs/<number>). For [1]–[13] the full text was opened, for [14]–[21] the abstract. The titles and abstracts read in the novelty search are listed in the run's search notes, which are not included.

1. A. Tahaei, G. Biroli, M. Ozawa, M. Popović, M. Wyart, *Scaling description of dynamical heterogeneity and avalanches of relaxation in glass-forming liquids*, Phys. Rev. X 13, 031034 (2023), arXiv:2305.00219. (Models, question.)
2. M. Ozawa, G. Biroli, *Elasticity, facilitation and dynamic heterogeneity in glass-forming liquids*, Phys. Rev. Lett. 130, 138201 (2023), arXiv:2209.08861. (Scalar model, kernel, τ_α.)
3. Y. S. Elmatad, R. L. Jack, D. Chandler, J. P. Garrahan, *Finite-temperature critical point of a glass transition*, Proc. Natl. Acad. Sci. USA 107, 12793 (2010), arXiv:1003.3161.
4. Y. S. Elmatad, R. L. Jack, *Space-time phase transitions in the East model with a softened kinetic constraint*, doi:10.1063/1.4779110, arXiv:1210.1614.
5. J. P. Garrahan, R. L. Jack, V. Lecomte, E. Pitard, K. van Duijvendijk, F. van Wijland, *Dynamic first-order phase transition in kinetically constrained models of glasses*, Phys. Rev. Lett. 98, 195702 (2007), arXiv:cond-mat/0701757.
6. The same authors, *First-order dynamical phase transition in models of glasses: an approach based on ensembles of histories*, J. Phys. A 42, 075007 (2009), arXiv:0810.5298.
7. F. Turci, C. P. Royall, T. Speck, *Non-equilibrium phase transition in an atomistic glassformer: the connection to thermodynamics*, Phys. Rev. X 7, 031028 (2017), arXiv:1603.06892.
8. C. Giardinà, J. Kurchan, L. Peliti, *Direct evaluation of large-deviation functions*, doi:10.1103/PhysRevLett.96.120603, arXiv:cond-mat/0511248.
9. V. Lecomte, J. Tailleur, *A numerical approach to large deviations in continuous time*, J. Stat. Mech. (2007) P03004, arXiv:cond-mat/0612561.
10. T. Nemoto, F. Bouchet, R. L. Jack, V. Lecomte, *Population dynamics method with a multi-canonical feedback control*, Phys. Rev. E 93, 062123 (2016), arXiv:1601.06648.
11. U. Ray, G. K.-L. Chan, D. T. Limmer, *Importance sampling large deviations in nonequilibrium steady states. I*, doi:10.1063/1.5003151, arXiv:1708.00459; *Exact fluctuations of nonequilibrium steady states from approximate auxiliary dynamics*, Phys. Rev. Lett. 120, 210602 (2018), arXiv:1708.09482.
12. T. Nemoto, R. L. Jack, V. Lecomte, *Finite-size scaling of a first-order dynamical phase transition: adaptive population dynamics and an effective model*, Phys. Rev. Lett. 118, 115702 (2017), arXiv:1611.08239.
13. R. L. Jack, T. Nemoto, V. Lecomte, *Dynamical phase coexistence in the Fredrickson–Andersen model*, J. Stat. Mech. (2020) 053204, arXiv:1912.02465.
14. A. A. Budini, R. M. Turner, J. P. Garrahan, *Fluctuating observation time ensembles in the thermodynamics of trajectories*, doi:10.1088/1742-5468/2014/03/P03012, arXiv:1311.1031.
15. J. Guioth, R. L. Jack, *Dynamical phase transitions for the activity biased Ising model in a magnetic field*, doi:10.1088/1742-5468/ab8c34, arXiv:2002.00905.
16. J. W. Baron, G. Biroli, *Mean-field analysis of the glassy dynamics of an elastoplastic model of super-cooled liquids*, arXiv:2312.03627.
17. G. Rodriguez-Lopez, E. E. Ferrero, *Thermal activation drives a finite-size crossover from scale-free to runaway avalanches in amorphous solids*, Phys. Rev. E 114, 025426 (2026), arXiv:2602.22198.
18. N. Oyama, Y. Hara, T. Kawasaki, K. Kim, *Zero-temperature avalanche criticality governing dynamical heterogeneity in supercooled liquids*, arXiv:2604.03573.
19. M. Mungan, D. Vandembroucq, *Step-strain relaxation by thermal avalanches in a mesoscale model of an amorphous solid and the Kovacs effect*, arXiv:2612.39561.
20. Y. Zhao, Z. Lu, F. Yan, Y. Tang, P. Zhang, *Coupled tensor networks for dynamical phase transitions*, arXiv:2612.49611.
21. A. Faulconnier, J. Chamoy, N. Baup, N. Janke, M. Mungan, D. Vandembroucq, A. Steinberger, C. Crauste-Thibierge, *An event-based interpretation of the strain driven Kovacs effect in disordered materials*, arXiv:2612.40744.

---

## Appendix A. Proofs for Section 3.1–3.3 (scalar model)

### A.1 Proof of Lemma K (§3.1)

*Proof for 6 ≤ L ≤ 256:* direct evaluation of the finite sums for each of these L (and for L = 384, 512; `code/kernel_all_L.py`, `data/kernel_all_L.txt`). Result: c ≥ 0.575; κ increases from 0.2969 (L = 6) and 0.357 (L = 8) to 0.379; Γ ≤ 8.45; slopes 0.27–0.28; no G^Ψ_m is constant in Ψ.

*Proof for L ≥ 257* (`code/kernel_large_L.py`, `data/kernel_large_L.txt`). Put h = π/L and F(q) = (1+cos q_x)(1+cos q_y). By the definition in §1.1
 G^Ψ_m = T_m(Ψ)/S(Ψ), T_m = (1/4N)Σ_qĜ(R_Ψq)F(q)cos(2q·m), S = −(1/4N)Σ_qĜ(R_Ψq), q ∈ hℤ² ∩ (−π,π]².
 These are trapezoidal sums for integrals over the square [−π,π]² (F vanishes on its boundary; for S, opposite boundary points have equal values). In polar coordinates
 Ĝ = g(ρ,θ) = −4cos²θ sin²θ σ_xσ_y/(cos²θ σ_x+sin²θ σ_y)², σ_x = s(ρcosθ), σ_y = s(ρsinθ), s(a) = (sin(a/2)/(a/2))²,
 is smooth down to ρ = 0, and R_Ψ only shifts θ. So the integrands and their Ψ-derivatives have second derivatives ≤ const/ρ². For a C² function f the error of the trapezoidal rule on one cell of side h is at most h²(h²/12)(max|f_xx|+max|f_yy|), the two maxima over the cell taken separately. We bound them by box maxima and, near the origin, by an explicit lattice sum of ρ^{−2}; the four cells at the origin contribute at most 7h² sup|f|, and for S the corners of the square one more small term. We compare L with L = 512; both errors together are, for every L ≥ 257, at most 0.0023, 0.0083, 0.037 for T_m (m ∈ B), T_m', T_m'' and 0.0005, 0.0019, 0.011 for S, S', S''. (The true differences are about 90 times smaller.) With the values at L = 512 this gives |δγ| ≤ 0.011, |δγ'| ≤ 0.045, |δγ''| ≤ 0.26, hence κ ≥ 0.345, Γ ≤ 8.68, α_Ψ ∈ [0.855,1.017]; 1−α_Ψ can vanish only on two short arcs on which its slope is ≥ 0.20, and it changes sign on each. The same estimate for ⟨|g|²⟩ = (1/N)Σ_k⟨|ĝ_k|²⟩ gives ⟨|g|²⟩ ≤ 1.112, and ‖Ḡ‖ ≤ 0.103, where the norm is the maximum of an explicit function over the wave vectors (taken on a fine grid). So c ≥ 0.50.
 For (K4) let U_m = G^{Ψ=0}_m−G^{Ψ=π/4}_m, x = 2πm_x/L, y = 2πm_y/L, w = 4−2cos x−2cos y and φ = (cos x−cos y)²−4(1−cos x)(1−cos y). Then |φ| ≤ 2w (put u = 1−cos x, v = 1−cos y ∈ [0,2]: φ = (u−v)²−4uv, w = 2(u+v)). By Cauchy–Schwarz and Parseval
 |Σ_mφ_mU_m|² ≤ 4·#{m : U_m ≠ 0}·Σ_mw_m²U_m² = 4·#{m : U_m ≠ 0}·(1/N)Σ_n|(ΔÛ)_n|²,
 Δ = lattice Laplacian on the integer wave vectors n. The left side contains Û at the twelve wave vectors with |n| ≤ 2 only; it is ≥ 27.19². Û has a limit that depends only on the direction of n when n/L → 0, so the terms of the sum on the right fall like |n|^{−4}. The sum is ≤ 1620 for every L ≥ 257 (|n|_∞ ≤ 10 from the limit and its error, then a bound of the near zone that holds for all L, then a far zone that decreases like L^{−2}). So U_m ≠ 0 for more than 11 % of the displacements. ∎

None of this is interval arithmetic. For L ≤ 256 and L = 512 the numbers are double-precision evaluations of explicit finite sums (rounding errors < 10⁻⁹). In the error bounds for L ≥ 257 the box maxima are taken over sample points, with an allowance of 5 %. The margins are large. Reviewer 11 recomputed everything with separately written code: L = 6–256 directly, the error bounds with the second derivatives of the actual integrands (they come out 3 times smaller than ours), and true values up to L = 1024 (internal AI check, not included). Earlier reviewers had confirmed (K1)–(K3) for 6 ≤ L ≤ 150 and several larger L.

### A.2 Proof of Theorem 1 (§3.2)

**Notation.** v(x) = r(x)−r₀ ≥ 0, m(x) = min(|x|,1), c_T = r₀/T. Then v ≥ c_T m: for |x| ≤ 1, r/r₀−1 ≥ [1−(1−|x|)^{3/2}]/T ≥ |x|/T, and for |x| > 1, r/r₀−1 = e^{1/T}−1 ≥ 1/T. In particular 1−r₀ ≥ c_T.
Let C ⊂ {1,…,N} be a set of sites and H its complement. In the *C-system* only the sites in C yield, and only their stresses are followed; the sites in H are thought of as having |σ| ≥ 1 and not yielding. The state is σ ∈ ℝ^C, the reference measure is Lebesgue measure dσ on ℝ^C, and the weighted generator is
 A_C f = e^{−s}Σ_{j∈C} r(σ_j)P_jf − [Σ_{i∈C}v(σ_i)+|H|(1−r₀)]f,
 (P_jf)(σ) = E_Ψ∫dδ p(δ|σ_j) f(σ+δg_j^Ψ), p(δ|y) = e^{−z}1{z>0}, z = 1−|y|+δ sgn y. Note **p ≤ 1**.
For C = {1,…,N}, (e^{tA_C}1)(σ) = e^{Nr₀t}E_σ[e^{−sK_t}]. Let Γ_C(t) = sup_σ(e^{tA_C}1)(σ). We show that Γ_C with C = {1,…,N} grows more slowly than e^{ηt} for every η > 0. With (F1) this is (3.1). The other C are needed for trajectories at large stress (Step 4). (To avoid confusion: C with a set as argument is a set of sites; the constant C appears only in products such as C|B|.)

**Step 1 (one event; the key inequality).** There is a constant C such that for all sets C, all j ∈ C and all 0 ≤ f ∈ L²(ℝ^C)
 ⟨f,P_jf⟩ ≤ C⟨f,M_jf⟩, M_j = Σ_{b∈B}m̂_{j+b}, with m̂_i = m(σ_i) for i ∈ C and m̂_i = 1 for i ∈ H.  (3.3)
*Schur test.* Let K ≥ 0 be a kernel, K* its adjoint with respect to dσ, and h > 0 with Kh ≤ W₁h, K*h ≤ W₂h. From xy ≤ ½(λx²+y²/λ) one gets ⟨f,Kf⟩ ≤ ½∫(λW₁+W₂/λ)f²dσ. We apply it to K = P_j with a test function that depends on j. First let j+B ⊂ C. Take 1 < a < 2, τ = (σ_{j+b})_{b∈B} and
 h_j = φ(σ_j)+|τ|^{−a}1{|τ| ≤ 1}, φ(y) = (1+|y|)^{−(a−1)}.
Claim: P_jh_j ≤ C₁φ(σ_j)+C_J|τ|^{1−a} and P_j*h_j ≤ C₂φ(σ_j)+C_J|τ|^{1−a}.  (3.4)
The claim suffices. M_j ≥ min(|τ|,1). If |τ| ≤ 1, C_iφ+C_J|τ|^{1−a} ≤ (C_i+C_J)|τ||τ|^{−a} ≤ (C_i+C_J)M_jh_j. If |τ| > 1, then |τ| ≥ (1+|σ_j|)/2, so |τ|^{1−a} ≤ 2^{a−1}φ(σ_j), and the right-hand sides are ≤ (C_i+2^{a−1}C_J)M_jh_j. Optimising λ gives (3.3) with **C = [(C₁+2^{a−1}C_J)(C₂+2^{a−1}C_J)]^{1/2}**.
 (i) *The singular part.* For τ ≠ 0, J(τ) := E_Ψ∫dδ|τ+δγ(Ψ)|^{−a} ≤ C_J|τ|^{1−a}. Indeed |τ+δγ|² = |γ|²(δ−δ₀)²+|τ|²sin²ϕ with ϕ the angle between τ and γ(Ψ), so the δ-integral is B_a|τ|^{1−a}|sinϕ|^{1−a}/|γ|, B_a = ∫(1+y²)^{−a/2}dy. By (K2) the direction γ/|γ| moves on the unit sphere with speed |γ∧γ'|/|γ|² ≥ κ/Γ² and bounded acceleration, so on intervals of Ψ of fixed length it moves away from any point at least linearly, and {Ψ : |sinϕ(Ψ)| < u} has measure O(u) uniformly in the direction of τ. As 1−a > −1, C_J = B_a sup_τE_Ψ[|sinϕ|^{1−a}/|γ|] < ∞. (Both random numbers of an event, δ and Ψ, are needed: at fixed orientation |τ+δγ| vanishes along a ray.) Since p ≤ 1, the singular part of h_j contributes at most J(±τ) to P_jh_j and to
 (P_j*f)(σ') = E_Ψ∫dδ p(δ|σ'_j+α_Ψδ)f(σ'−δg_j^Ψ).
 (ii) *C₁.* After an event σ'_j = βσ_j+α(1−z)sgn σ_j, β = 1−α_Ψ, |β| < 1. From 1+|u+w| ≥ (1+|u|)/(1+|w|) and (1+|y|)/(1+|βy|) ≤ 1/|β|: P_jφ ≤ C₁φ with C₁ = E_Ψ|1−α_Ψ|^{−(a−1)}·∫e^{−z}(1+α_max|1−z|)^{a−1}dz, finite by (K3).
 (iii) *C₂* := sup_{y'}E_Ψ∫dδ p(δ|y'+αδ)φ(y'+αδ)/φ(y'). Substitute y = y'+αδ: dδ = dy/α, z = z₀+b|y|, b = 1/α−1, z₀ = 1−(y'/α)sgn y. For each sign of y: if b > 0, ∫φ(y)e^{−z}1{z>0}d|y| ≤ b^{a−2}∫_{max(0,z₀)}^∞e^{−z}(z−z₀)^{1−a}dz ≤ c_ab^{a−2}(1+|z₀|)^{1−a}; if b < 0, then 0 < z < z₀ and the integral is ≤ |b|^{a−2}∫₀^{z₀}e^{−z}(z₀−z)^{1−a}dz ≤ c_a|b|^{a−2}(1+|z₀|)^{1−a}. As (1+|1∓y'/α|)^{1−a} ≤ const·φ(y'), C₂ ≤ const·E_Ψ|1−α_Ψ|^{−(2−a)} < ∞ by (K3).
If some j+b lies in H, then M_j ≥ 1, and h = φ(σ_j) alone gives ⟨f,P_jf⟩ ≤ (C₁C₂)^{1/2}‖f‖² ≤ C⟨f,M_jf⟩.

**Step 2 (sum over sites).** The quadratic form is additive in j. Summing (3.3), ⟨f,Σ_{j∈C}P_jf⟩ ≤ C|B|⟨f,(Σ_{i∈C}m(σ_i)+|H|)f⟩. Let s > s₀(T), so that e^{−s}C|B| = (1−ζ)c_T with 0 < ζ < 1. Since r ≤ 1 and v ≥ c_Tm, e^{tA_C}f ≤ e^{tA'}f for f ≥ 0, with A' = e^{−s}Σ_{j∈C}P_j−c_T(Σ_{i∈C}m(σ_i)+|H|), and ⟨f,A'f⟩ ≤ −ζc_T|H|‖f‖² for all real f (for f of either sign use |⟨f,P_jf⟩| ≤ ⟨|f|,P_j|f|⟩). A' is a bounded operator on L²(ℝ^C) (by Step 1 and m ≤ 1), so
 ‖e^{tA'}‖_{L²→L²} ≤ e^{−ζc_T|H|t}.  (3.5)
*This is where uniformity in N comes from: each event j uses its own test function h_j. In a sup-norm (Lyapunov) argument one function would have to serve all j at once.*

**Step 3 (from L² to every starting point).** Two trajectories driven by the same events (t_k,j_k,Ψ_k,δ_k) keep their difference: σ̃(t)−σ(t) = σ̃(0)−σ(0). Let |σ̃_i−σ_i| ≤ ε for all i. The weight of the path from σ, with r ≤ 1 and v ≥ c_Tm, is at most the weight computed along σ̃ with m replaced by m−ε and p by p^ε(δ|y) = sup_{|y'−y|≤ε}p(δ|y'). So for f ≥ 0
 (e^{tA_C}f)(σ) ≤ e^{Nc_Tεt}(e^{tA'_ε}f^ε)(σ̃), f^ε(x) = sup{f(x') : |x'_i−x_i| ≤ ε ∀i},
where A'_ε is A' with p^ε. Again p^ε ≤ 1, so C_J is unchanged. For |y| > ε, p^ε(δ|y) ≤ e^{2ε}p(δ|y−ε sgn y); for |y| ≤ ε, p^ε(δ|y) ≤ e^{2ε}[p(δ|0⁺)+p(δ|0⁻)]. This changes C₁ and C₂ by O(ε) only (in C₁ the region |y| ≤ ε contributes at most 2e^{2ε}(1+ε)^{a−1} < C₁; in C₂ it is a δ-window of length 2ε/α). So (3.3) and (3.5) hold for A'_ε with constants C_ε → C, ζ_ε → ζ. Average over the cube |σ̃_i−σ_i| ≤ ε and use Cauchy–Schwarz: for bounded 𝒦 ⊂ ℝ^C and 𝒦^ε = its ε-neighbourhood in the sup norm,
 sup_σ (e^{tA_C}1_𝒦)(σ) ≤ (2ε)^{−|C|/2}|𝒦^ε|^{1/2} exp[(Nc_Tε−ζ_εc_T|H|)t].  (3.6)
For C = {1,…,N}, 𝒦 = {Σσ_i² ≤ NS²}, |𝒦^ε| ≤ (2πe)^{N/2}(S+1)^N and ε = 1/t this is (3.2).

**Step 4 (large stresses do not help).** Let ζ̄ = min(ζ,1/20). *Claim: for every set C and every κ < ζ̄c_T|H| there is a constant (depending on N) with Γ_C(t) ≤ const·e^{−κt}.* (For H = ∅ this means: for every κ < 0.) Induction on |C|. For C = ∅, Γ_C(t) = e^{−N(1−r₀)t}.
 Let |C| ≥ 1, 𝒦 = {σ : |σ_i| ≤ R ∀i∈C}. Decompose a trajectory at its last visit to 𝒦. With a(t) = sup_σ(e^{tA_C}1_𝒦)(σ) and o(t) = the supremum over σ ∉ 𝒦 of the total weight of trajectories that stay outside 𝒦 during [0,t],
 Γ_C(t) ≤ a(t)+o(t)+e^{−s}N∫₀^ta(t')o(t−t')dt'.
By (3.6) with small ε, a(t) ≤ const·e^{−κt} for every κ < ζc_T|H|. It remains to show: for every κ < ζ̄c_T(|H|+1) one can choose R such that o(t) ≤ const·e^{−κt}.  (3.7)
 Fix κ < κ' < ζ̄c_T(|H|+1). Start at σ ∉ 𝒦, say |σ_i| > R, and follow a block of duration τ_b. Let 𝒩 be the event that at most n₀ candidate events (rate 1 per site) occur in the block and Σz ≤ n₀. Call an event *big* if |σ_j| ≥ R^{1/2} before it.
 – *Before the first big event* all |δ| ≤ R^{1/2}+n₀. So on 𝒩, for R large, |σ_i| stays ≥ R^{1/2}: site i has v = 1−r₀ and has not yielded, and the other sites form the (C∖{i})-system. By the induction hypothesis the total weight up to time t₁ is ≤ const·e^{−κ't₁}.
 – *At a big event* at site j, |δ| ≥ R^{1/2}−1. Given j and δ, Ψ is uniform, so for every m with non-constant G_{m−j} the probability that |σ_m+δG^Ψ_{m−j}| ≤ R^{1/4} is at most ω(2R^{1/4}/(R^{1/2}−1)), ω(u) = max sup_xP_Ψ(|G_m^Ψ−x| ≤ u) over the m with non-constant G_m, which tends to 0 as R → ∞ (a non-constant analytic function has no atoms). So, except with probability ≤ Nω, at least N/10 sites (counting H) have |σ| ≥ R₁ := R^{1/4} afterwards, by (K4).
 – *Later events in the block.* If at least N/10 sites have |σ| ≥ R_n before an event, then at least N/10 sites have |σ| ≥ R_{n+1} := R_n^{1/4} after it, except with probability ≤ Nω(2R_n^{1/4}/(R_n^{1/2}−1)): if the yielding site has |σ_j| ≥ R_n^{1/2} this is the argument just given; otherwise the kick is ≤ R_n^{1/2}+n₀ and the same sites stay above R_{n+1}. As long as this succeeds, at least N/10 sites have |σ| ≥ 1, and the weight accumulated during a time u is ≤ exp[(e^{−s}N−Nc_T/10)u] ≤ e^{−κ'u}, since κ' < Nc_T/20 and e^{−s} ≤ c_T/(C|B|) ≤ c_T/20. (|B|C ≥ 20 because C ≥ 2^{a−1}C_J ≥ 2^{a−1}B_a/max|γ|, B_a ≥ π, |γ| ≤ 1.1, and we take a = 1.4; numerically |B|C ≈ 200.)
 – *Failures* (complement of 𝒩, or one of the ≤ n₀ exceptional Ψ-events) have probability ≤ P(𝒩^c)+n₀N max_{n≤n₀}ω(…) and weight ≤ e^{Nr₀τ_b}.
 Altogether the block weight is at most const·(1+e^{−s}Nτ_b)e^{−κ'τ_b}+e^{Nr₀τ_b}[P(𝒩^c)+o_R(1)]. Choose τ_b large, then n₀, then R: it is ≤ e^{−κτ_b}. A trajectory that stays outside 𝒦 can be cut into blocks, so o(nτ_b) ≤ e^{−κnτ_b}, which is (3.7). This proves the claim.

**Step 5 (end).** For C = {1,…,N} the claim says E_σ[e^{−sK_t}] ≤ const(η)·e^{−(Nr₀−η)t} for every η > 0, uniformly in σ. With (F1) this is (3.1) for s > s₀(T). For s = s₀(T) use that ψ_N is convex, hence continuous. ∎

*Remark (on-site factor).* (K3) is essential: α_Ψ passes through 1 only at isolated angles. For a kernel with α_Ψ ≡ 1 (the literal reading of "σ_i → σ_i−δσ_i", variants (b) and (c) of §1.1) P_j is unbounded on L²(dσ), because arbitrarily large |σ_j| are all mapped to |σ'_j| = O(1), and the proof does not apply. Those variants do not reproduce the published τ_α. The tensorial model has this feature; see §6.

### A.3 Constants of Theorem 1 and checks (§3.3)

`code/theorem_constants.py L …` (a = 1.4; 2 s per L). All L from 6 to 256 and L = 384, 512 are in `data/theorem_constants_all_L.txt`: log(|B|C) lies between 5.305 and 5.324, with the maximum at L = 6. Examples:

| L | C_J | C₁ | C₂ | C | \|B\|C | log(\|B\|C) |
|---|---|---|---|---|---|---|
| 6 | 15.50 | 4.30 | 14.28 | 29.3 | 205 | 5.32 |
| 8 | 15.02 | 4.37 | 14.49 | 28.8 | 202 | 5.31 |
| 16 | 14.85 | 4.46 | 14.89 | 28.8 | 202 | 5.31 |
| 32 | 14.82 | 4.48 | 15.02 | 28.8 | 202 | 5.31 |
| 64 | 14.81 | 4.49 | 15.06 | 28.8 | 202 | 5.31 |

Reviewer 1 obtained the same C_J and C₂ with a separately written program (internal AI check, not included). The constant is not sharp (numerically s* → log T+0.68, §5); only its finiteness matters for (Q1).
`code/schur_check.py` tests both inequalities (3.4) with the true density p by importance-sampled quadrature at 720 random and adversarial τ (|τ| from 10⁻³ to 10²), L = 8 and 32. The largest left/right ratio is 0.36 for P_jh_j and 0.73 for P_j*h_j (`data/schur_check.txt`; the reviewer's deterministic quadrature gives 0.36 and 0.58).

*Remark (64 orientations).* For a finite set of orientations (K2) and (K4) fail, and so does exact freezing: trajectories that yield repeatedly at one site with one orientation give ψ_N > −r₀ for every s. The excess is of order e^{−2000} for 64 orientations (reviewer 1, finding 4). It is invisible numerically, but exact freezing needs the continuous orientation of the model definition. The simulations determine the active branch and its crossing with −r₀; they do not test exact freezing.

## Appendix B. Proof of Theorem 6

#### 3.5.1 Event chain

Fix L ≥ 6. Constants c, c', C, C', … below may depend on L but not on T ≤ 1, unless a subscript says so; they can change from line to line. Ω = {σ ∈ ℝ^N : Σσ_i = 0} with Lebesgue measure dσ (dimension N−1 ≥ 35), |σ| = Euclidean norm, p(δ|y) = e^{−z}1{z>0}, z = 1−|y|+δ sgn y, as in Appendix A.2. Put
 R = Σ_jr(σ_j), Y = Σ_j(r(σ_j)/r₀−1) = R/r₀−N ≥ 0, p_j = r(σ_j)/R, V = N/Y.
For q ≥ 0 and bounded or non-negative f let
 (𝒦_qf)(σ) = Σ_j (r(σ_j)/r₀)/(Y(σ)+q) · (P_jf)(σ), 𝒦 := 𝒦₀, T_jf := p_j(1+V)P_jf, 𝒦 = Σ_jT_j = (1+V)P, P = Σ_jp_jP_j.
(Indeed (r_j/r₀)/Y = p_j(Y+N)/Y.) P is the Markov chain of successive configurations of the *unbiased* dynamics; the index j of an event is called its *letter*. Integrating over the waiting times gives for s ∈ ℝ, q > 0
 ∫₀^∞e^{(N−q)r₀t}E_{σ⁰}[e^{−sK_t}]dt = Σ_{n≥0}e^{−sn}(𝒦_q^n[1/(r₀(Y+q))])(σ⁰).  (3.8)
Y is bounded, so 1/(Y+q) lies between two positive constants. Let Λ_q(σ⁰) = limsup_n[(𝒦_q^n1)(σ⁰)]^{1/n}. It is non-increasing in q. By (3.8), for every real s,
 e^s < Λ_q(σ⁰) ⇒ ψ_N(s) ≥ −r₀+qr₀/N, and e^s > Λ_q(σ⁰) ⇒ ψ_N(s) ≤ −r₀+qr₀/N.  (3.9)
(First: if ψ_N(s) < −r₀+qr₀/N the integral is finite, and then the series converges. Second: the series converges, so the integral is finite; E[e^{−sK_{t+u}}] ≥ e^{−Nu}E[e^{−sK_t}], so the integrand tends to 0.)

**Proposition A.** There is T₀(L) > 0 such that for every T < T₀(L) there are λ ≥ 1 and measurable functions n_* > 0 and h > 0 (a.e.) on Ω with
 (a) n_*𝒦 = λn_* and 𝒦h = λh (n𝒦 is the density of ∫n(σ)𝒦(σ,·)dσ);
 (b) 0 < ∫n_*h(1+1/Y)dσ < ∞;
 (c) Λ_q(σ⁰) ≤ λ for every σ⁰ ∈ Ω and every q > 0.

*Theorem 6 follows from Proposition A.* By (c), (3.9) and (F1), ψ_N(s) = −r₀ for s > log λ. Let μ = n_*h/Z with Z = ∫n_*h, and C_T := ∫Y^{−1}dμ, which is finite by (b). We show
 Λ_q(σ⁰) ≥ λe^{−C_Tq} for 0 < q ≤ 1 and every σ⁰.  (3.10)
Then for s < log λ close to log λ take any q < (log λ−s)/C_T: (3.9) gives ψ_N(s) ≥ −r₀+(r₀/(NC_T))(log λ−s). Hence s*_N = log λ for every σ⁰, and (ii) holds near s*_N with a_N = r₀/(NC_T); by convexity it then holds for all s < s*_N.
 *Proof of (3.10).* The kernel Q(σ,dσ') = 𝒦(σ,dσ')h(σ')/(λh(σ)) is a Markov chain with stationary law μ. Let Q_μ be the law of its stationary path σ⁰, σ¹, …. By Lemma 5 below the chain can reach every set of positive measure from every state, and μ has a density that is positive a.e.; so Q_μ is ergodic. As 1/Y ∈ L¹(μ), the averages S_n = n^{−1}Σ_{i<n}1/Y(σ^i) converge to C_T in L¹(Q_μ).
 Now let σ⁰ be a given starting point. By Lemma 5 there are n₁, c₀ > 0 and a ball B₀ with 𝒦_q^{n₁}(σ⁰,dσ) ≥ c₀1_{B₀}(σ)dσ for all q ∈ (0,1]. Choose M with |B₁| > 0, B₁ = {σ ∈ B₀ : n_* ≤ M}. As 1 ≥ M'^{−1}h1{h ≤ M'} for every M' > 0,
  (𝒦_q^{n₁+n}1)(σ⁰) ≥ (c₀/(MM'))∫_{B₁}n_*𝒦_q^n(h1{h ≤ M'})dσ = (c₀Zλ^n/(MM')) E_{Q_μ}[1_𝒜∏_{i<n}Y(σ^i)/(Y(σ^i)+q)], 𝒜 = {σ⁰ ∈ B₁, h(σ^n) ≤ M'}
 (on the right σ^i is the stationary path). For M' large, Q_μ(𝒜) ≥ μ(B₁)−μ(h > M') ≥ μ(B₁)/2 =: a > 0 for every n. Jensen's inequality for the law conditioned on 𝒜 and log(1+q/Y) ≤ q/Y give
  E_{Q_μ}[1_𝒜∏…] ≥ a exp(−nq E[S_n|𝒜]), E[S_n|𝒜] ≤ C_T+a^{−1}E|S_n−C_T| → C_T.
 This is (3.10). ∎

The rest of this section proves Proposition A.

#### 3.5.2 Estimates with a weight in sup norm (L¹ for densities)

**Lemma 1.** (a) For 1 < θ < 2 there is C_θ with P_j|σ|^{−θ} ≤ C_θ|σ|^{1−θ} for all j and σ ≠ 0, and P_j|σ|^{−a'} ≤ C_{a'} for 0 < a' < 1.
(b) V ≤ NT/min(|σ|,1).
(c) Let P_S := Σ_{j∈S}p_jP_j for a set S of sites. There are c₁ ∈ (0,1) and C₂ ≥ 1 with P_S|σ|^κ ≤ (1−c₁)|σ|^κ+C₂ for κ = 1, 2, every S and every T ≤ 1. Moreover P_j|σ|⁴ ≤ C(1+|σ|⁴) for every j.
(d) There are m₀ ≥ 2 and c₄ ∈ (0,1) with P_S^{m₀}1 ≤ 1−c₄ for every S ≠ {1,…,N} and every T ≤ 1.

*Proof.* (a) p ≤ 1 and |σ+δg|² = |g|²(δ−δ₀)²+|σ|²sin²ϕ, ϕ = angle between σ and g = g_j^Ψ. So P_j|σ|^{−θ} ≤ B_θ|σ|^{1−θ}E_Ψ[|sin ϕ|^{1−θ}/|g|] with |g| ≥ α_Ψ ≥ 0.81. The unit vector g_j^Ψ/|g_j^Ψ| moves with speed |g∧∂_Ψg|/|g|² ≥ |γ∧γ'|/|g|² ≥ c by (K2) and with bounded acceleration (at fixed L, because g_j^Ψ is analytic in Ψ), so |{Ψ : |sin ϕ| < u}| ≤ Cu uniformly in σ, as in Step 1 (i), and E_Ψ|sin ϕ|^{1−θ} ≤ C because θ−1 < 1. For the second claim, |σ+δg| ≥ |g||δ−δ₀|, p ≤ 1 and ∫p dδ = 1.
(b) Y ≥ Σ_im(σ_i)/T (beginning of Appendix A.2) and Σm(σ_i) ≥ min(|σ|,1).
(c) *κ = 2.* For given j, E[δ] = σ_j, E[δ²] = σ_j²+1, δ and Ψ are independent, and ⟨σ,g_j^Ψ⟩ = −α_Ψσ_j+(G_off^Ψσ)_j. So
  P_j|σ|² = |σ|²−c₂σ_j²+2σ_j(Ḡσ)_j+⟨|g|²⟩, c₂ = 2⟨α⟩−⟨|g|²⟩ = c+2‖Ḡ‖ with c ≥ 0.5 from (K0).
 Note c₂ ≤ ⟨2α−α²⟩ ≤ 1, hence ‖Ḡ‖ ≤ ½ and ‖Ḡ‖²/c₂ ≤ ‖Ḡ‖/2 ≤ ¼. If all sites are stable, |σ|² < N and P_S|σ|² ≤ C. Otherwise 1 ≤ R ≤ N. In Σ_{j∈S}r_j(P_j|σ|²−|σ|²) replace r_j by 1 at the stable sites; this costs ≤ C(1+|σ|). Hence, with H = complement of S,
  P_S|σ|²−|σ|² ≤ −(Σ_{j∈H}p_j)|σ|²+R^{−1}[−c₂|σ_S|²+2‖Ḡ‖|σ_S||σ|+C(1+|σ|)].
 If |σ_H|² ≥ N, some site of H is unstable, Σ_Hp_j ≥ 1/R, and −|σ|²−c₂|σ_S|²+2‖Ḡ‖|σ_S||σ| ≤ −(1−‖Ḡ‖²/c₂)|σ|² ≤ −½|σ|². If |σ_H|² < N, then |σ| ≤ |σ_S|+N^{1/2} and −c₂|σ_S|²+2‖Ḡ‖|σ_S||σ| ≤ −c|σ_S|²+C|σ_S| ≤ −(c/2)|σ|²+C(1+|σ|). In both cases the claim for κ = 2 follows. *κ = 1:* P_S|σ| ≤ (P_S|σ|²)^{1/2}. *Fourth moment:* |σ+δg|⁴ ≤ 8(|σ|⁴+δ⁴|g|⁴) and E[δ⁴] ≤ 8(σ_j⁴+E(z−1)⁴).
(d) Let a = (1,0), b = (0,1). G^Ψ_a and G^Ψ_b are not constant in Ψ (oscillation ≥ 0.264 for every L from 6 to 256 and for L = 384, 512, `code/kernel_osc.py`, `data/kernel_osc.txt`; for L ≥ 257 the error bounds of Lemma K give ≥ 0.264−0.022). Let d ∈ {±a,±b}, let the current letter be j and m = j+d. With probability e^{−z₀} the event has z ≥ z₀, hence |δ| ≥ z₀−1, and for given δ the probability over Ψ that |σ_m+δG^Ψ_d| < 1 is ≤ ω(1/(z₀−1)) → 0 for z₀ → ∞ (a non-constant analytic function has no atoms; G_{−d} = G_d). Choose z₀ with ω ≤ ½. Then site m is unstable after the event with probability ≥ ½e^{−z₀}, and then the next letter is m with probability 1/R ≥ 1/N. So from any state, after a letter j the next letter is j+d with probability ≥ c₃ = e^{−z₀}/(2N). A site m ∉ S is reached from any first letter in ≤ L such steps. So within m₀ = L+2 letters a letter outside S occurs with probability ≥ c₄ := c₃^L. ∎

**The weight.** Let 1 < θ < 2, κ ∈ {1,2}, K ≥ 1, ρ₁ = KT and
 W(σ) = 1+(ρ₁/|σ|)^θ+b|σ|^κ, b = c₄c₁/(4C₂) ≤ ¼. ‖f‖_W = sup_{σ≠0}|f|/W; for a positive operator A, ‖A‖_W = sup_{σ≠0}(AW)/W. (From σ ≠ 0 an event leads to σ = 0 with probability 0. The start σ⁰ = 0 is treated at the end.)

**Lemma 2.** There are K₀, C_* and ϑ₂ < 1, which depend on L only, such that for every θ ∈ (1,2), K ≥ K₀ and T < T₁(L,θ,K):
(a) ‖P‖_W ≤ 2, ‖VP‖_W ≤ ε_V := 2N/K+(2+C_θ)NT;
(b) ‖𝒦_S^n‖_W ≤ C_*ϑ₂^n for every S ≠ {1,…,N}, 𝒦_S := Σ_{j∈S}T_j;
(c) limsup_{ε→0}sup_{|σ|<ε}(𝒦W)/W ≤ C_θNT.
*Proof.* By Lemma 1, PW ≤ 1+C_θρ₁^θ|σ|^{1−θ}+b|σ|^κ+bC₂ and ρ₁^θ|σ|^{1−θ} ≤ ρ₁W (distinguish |σ| ≷ ρ₁); so PW ≤ (1+C_θρ₁+bC₂)W ≤ 2W for small T. For |σ| ≥ 1, VPW ≤ 2NTW. For |σ| < 1, VPW ≤ (NT/|σ|)(1+b+bC₂)+C_θNTρ₁^θ|σ|^{−θ}; the first term is ≤ 2NT/|σ| = (2N/K)(ρ₁/|σ|) ≤ (2N/K)W because x ≤ 1+x^θ, the second is ≤ C_θNTW. This is (a). Dividing the same expression by W ≥ (ρ₁/|σ|)^θ and letting |σ| → 0 gives (c), since θ > 1 and 𝒦W = PW+VPW.
(b) By Lemma 1 (a), P²|σ|^{−θ} ≤ C_θC_{θ−1}, so P^{m}|σ|^{−θ} ≤ C_θ' for m ≥ 2. Hence for S ≠ {1,…,N}
  P_S^{m₀}W ≤ (1−c₄)+C_θ'ρ₁^θ+b(1−c₁)^{m₀}|σ|^κ+bC₂/c₁ ≤ (1−c₄/2)+(1−c₁)^{m₀}b|σ|^κ
 if C_θ'ρ₁^θ ≤ c₄/4. So ‖P_S^{m₀}‖_W ≤ ϑ₀ := max(1−c₄/2,(1−c₁)^{m₀}) < 1. Since ‖𝒦_S^{m₀}−P_S^{m₀}‖_W ≤ (2+ε_V)^{m₀}−2^{m₀}, we have ‖𝒦_S^{m₀}‖_W ≤ (1+ϑ₀)/2 if ε_V is small enough, i.e. if K ≥ K₀(L) and T is small. Put ϑ₂ = ((1+ϑ₀)/2)^{1/m₀} and C_* = 3^{m₀}/ϑ₂^{m₀}. ∎

#### 3.5.3 L² estimate and interpolation

For densities n ≥ 0 write nA for the density of ∫n(σ)A(σ,·)dσ. By duality, ∫(nA)W ≤ ‖A‖_W∫nW.

**Lemma 3.** Let ω₂ = (1+1/Y)^{1/2}. There is C₀, independent of T ≤ 1, with ‖(nT_j)ω₂‖_{L²} ≤ C₀‖nω₂‖_{L²} for every j.
*Proof.* Step 1 of Appendix A.2 holds on Ω with the same test functions h_j (they depend on σ through τ only). It gives P_jh_j ≤ C'm_jh_j and P_j*h_j ≤ C'm_jh_j with m_j = min(M_j,1). So ⟨f,P_jg⟩ ≤ ½C'∫m_j(f²+g²) for f, g ≥ 0, and after scaling f → λf, g → g/λ: ⟨f,P_jg⟩ ≤ C'‖m_j^{1/2}f‖‖m_j^{1/2}g‖. As Y ≥ M_j/T, ω₂²m_j ≤ 1+T ≤ 2. So ω₂P_j*ω₂ is bounded on L² by 2C'. Finally nT_j = P_j*(p_j(1+V)n) and p_j(1+V) = (r_j/r₀)/Y ≤ (1+Y)/Y = ω₂², so (nT_j)ω₂ ≤ ω₂P_j*ω₂(nω₂). ∎

*Interpolation.* For 1 < p < 2 let ϑ_p = 2(1−1/p) ∈ (0,1) and ω_p = W^{1−ϑ_p}ω₂^{ϑ_p}; X_p is the space of functions with ‖n‖_p := ‖nω_p‖_{L^p(Ω)} < ∞. *If a positive kernel operator n ↦ nA satisfies ∫(nA)W ≤ M₁∫nW and ‖(nA)ω₂‖_{L²} ≤ M₂‖nω₂‖_{L²} for n ≥ 0, then ‖nA‖_p ≤ M₁^{1−ϑ_p}M₂^{ϑ_p}‖n‖_p.* (Stein and Weiss; for positive operators it is elementary: let n ≥ 0, u = nω_p, n₁ = u^p/W, n₂ = u^{p/2}/ω₂. Then n = n₁^{1−ϑ_p}n₂^{ϑ_p}, because p(1−ϑ_p/2) = 1. By Hölder's inequality nA ≤ (n₁A)^{1−ϑ_p}(n₂A)^{ϑ_p} almost everywhere (apply it to the integral of nA over small balls, then differentiate), and by Hölder's inequality again, with 1/p = (1−ϑ_p)+ϑ_p/2, ‖nA‖_p ≤ (∫(n₁A)W)^{1−ϑ_p}‖(n₂A)ω₂‖_2^{ϑ_p} ≤ (M₁‖u‖_p^p)^{1−ϑ_p}(M₂‖u‖_p^{p/2})^{ϑ_p} = M₁^{1−ϑ_p}M₂^{ϑ_p}‖u‖_p.)

#### 3.5.4 Quasi-compactness

**Lemma 4.** There are k₀, ϑ̄ > 0 and K ≥ K₀, depending on L only, such that the following holds with this K in the weight W. Let 0 < ϑ_p ≤ ϑ̄, 1 < θ < 2, κ ∈ {1,2}. There is T₂(L,θ) > 0 such that for T < T₂ the operator n ↦ n𝒦^{k₀} on X_p is the sum of a compact operator and an operator of norm ≤ ½.

*Smoothing.* For almost every Ψ, the vectors g_1^Ψ,…,g_N^Ψ have Σ_jg_j^Ψ = 0 as their only linear relation. Indeed, with the formula in the proof of Lemma K the Fourier coefficient of G^Ψ at a coarse wave vector is −1/S(Ψ) times a sum of terms (1+cos q_x)(1+cos q_y)|Ĝ(R_Ψq)|/4 ≥ 0 over the fine wave vectors q that belong to it. For a non-zero wave vector one of these q has |q_x|,|q_y| ≤ π/2 and q ≠ 0, and Ĝ(R_Ψq) ≠ 0 unless R_Ψq lies on an axis, which happens for finitely many Ψ. So any N−1 of the N vectors form a basis of Ω. For Ψ_1,…,Ψ_{N−1} ∈ [0,π/2) let D(Ψ_1,…,Ψ_{N−1}) be the determinant of g_1^{Ψ_1},…,g_{N−1}^{Ψ_{N−1}} in an orthonormal basis of Ω. D is real-analytic and not identically zero, so |{|D| < ε}| → 0 for ε → 0.

*Proof of Lemma 4.* Write 𝒦^{k} = Σ_wT_w, T_w = T_{j₁}⋯T_{j_k}, over words w of k letters. A word is *full* if it contains all N letters.
 *Words that are not full.* Their sum is ≤ Σ_j𝒦_{S_j}^k, S_j = {1,…,N}∖{j}. By Lemma 2 (b), Lemma 3 and interpolation its norm on X_p is ≤ N(C_*ϑ₂^k)^{1−ϑ_p}(NC₀)^{kϑ_p}.
 *Full words.* For ε₁, R', ε₂ > 0 let T_w' be T_w restricted to the paths σ⁰ → σ¹ → … → σ^k with ε₁ ≤ |σ^i| for i < k, |σ^i| ≤ R' for i ≤ k, and |D| ≥ ε₂, where D is evaluated at the angles of the first occurrences of the letters 1,…,N−1 in w. *T_w' has a bounded kernel that vanishes for |σ⁰| or |σ^k| > R'*: all weights p_j(1+V) ≤ 1+NT/min(ε₁,1) and all |δ_i| ≤ 2R'/0.81 are bounded, p ≤ 1, and for fixed angles and fixed other δ's the map from the δ's of the N−1 first occurrences to σ^k is affine with Jacobian |D| ≥ ε₂. ω_p is bounded below by 1 and ω_p^p is locally integrable (near 0 it is ≤ C_T|σ|^{−2p}, and N−1 ≥ 35). So n ↦ nT_w' is a Hille–Tamarkin operator on L^p, 1 < p < ∞, hence compact on X_p.
 *The rest* 𝓡 = Σ_{w full}(T_w−T_w'). We bound sup(𝓡W)/W. The paths that are cut off belong to one of four classes.
  (1) |σ^i| < ε₁ for some i < k: at most Σ_{i<k}‖𝒦^i 1_{|σ|<ε₁}𝒦 𝒦^{k−i−1}‖_W ≤ k3^k·sup_{|σ|<ε₁}(𝒦W)/W ≤ 2k3^kC_θNT for small ε₁, by Lemma 2 (c).
  (2) |σ⁰| > R₀: by Lemma 2 (a) and Lemma 1 (c), 𝒦^kW ≤ P^kW+((2+ε_V)^k−2^k)W, and P^kW ≤ C+b(1−c₁)^k|σ|^κ as in the proof of Lemma 2 (b). Divided by W this is ≤ (1−c₁)^k+((2+ε_V)^k−2^k)+o(1) for R₀ → ∞.
  (3) |σ⁰| ≤ R₀, |σ^i| ≥ ε₁ for i < k, but |σ^i| > R' for some i ≥ 1. All factors 1+V are ≤ 1+NT/ε₁, so the contribution is ≤ C_{ε₁,T}E_{σ⁰}[W(σ^k)1{max_i|σ^i| > R'; |σ^{k−1}| ≥ ε₁}] for the Markov chain P. It tends to 0 for R' → ∞, uniformly in |σ⁰| ≤ R₀, because |σ^i|⁴ has bounded expectation (Lemma 1 (c)) and |σ^k|^{−θ'} with θ < θ' < 2 has a bounded expectation given |σ^{k−1}| ≥ ε₁ (Lemma 1 (a)).
  (4) none of these, but |D| < ε₂. Replace the letter probabilities p_j by 1 along the fixed word w; then the Ψ_i are independent and uniform, and the contribution is ≤ C_{ε₁,T}E^w[W(σ^k)1{|D| < ε₂, |σ^{k−1}| ≥ ε₁}] → 0 for ε₂ → 0 by the same integrability.
 Choose k = k₀ with NC_*ϑ₂^{k₀} ≤ 1/16 and (1−c₁)^{k₀} ≤ 1/16 (depends on L only). Then choose ϑ̄ such that the norm for words that are not full is ≤ 1/8 and (1/4)^{1−ϑ_p}(NC₀)^{k₀ϑ_p} ≤ 3/8 for ϑ_p ≤ ϑ̄ (depends on L only). Then choose K (depends on k₀ and N only) and T₂(L,θ) such that the terms with ε_V and C_θNT are ≤ 1/16 each, and for given T < T₂ finally R₀, ε₁, R', ε₂, in this order, such that sup(𝓡W)/W ≤ 1/4. On L²(ω₂²dσ) the norm of 𝓡 is ≤ (NC₀)^{k₀}. By interpolation ‖𝓡‖ ≤ 3/8 on X_p. ∎

#### 3.5.5 Eigenfunctions; end of the proof

**Lemma 5 (irreducibility).** Let T > 0, σ⁰ ∈ Ω and A ⊂ Ω with |A| > 0. There are n₁ ≥ 1, c₀ > 0 and a ball B₀ with |B₀∩A| > 0 and 𝒦_q^{n₁}(σ⁰,dσ) ≥ c₀1_{B₀}(σ)dσ for all q ∈ [0,1].
*Proof.* Let σ^A be a density point of A. For q ≤ 1 the weight of an event is ≥ (r_j/r₀)/(Y+1), which is continuous and positive. So it is enough to find a path of finitely many events from σ⁰ to σ^A, each with z > 0, and with |δ| < 1 if σ_j = 0 (then z > 0 for both signs), some part of which contains every letter j < N once with D ≠ 0. Along such a path all weights and densities are bounded below in a neighbourhood of the path, and varying the N−1 δ's of that part gives a density bounded below near σ^A.
 – *From σ⁰ to a small neighbourhood of 0.* The kick δ = σ_j (z = 1) is always possible. Averaged over j (uniform) and Ψ, |σ|² decreases by the factor 1−c/N (K0). So there is a sequence of sites and angles after which |σ| is as small as we like.
 – *From a small neighbourhood of 0 to σ^A.* The same argument backwards: if σ^− := σ+σ_jg_j^Ψ, then averaged over j and Ψ |σ^−|² ≤ (1−c/N)|σ|². We have to realise the net kick −σ_jg_j^Ψ that leads from σ^− to σ. Here σ^−_j = (1−α)σ_j, α = α_Ψ ≠ 1 without loss of generality. If α > 1, σ^−_j has the sign of the kick δ = −σ_j and |δ| > |σ^−_j|−1, so z > 0 and one event is enough. If α < 1, use two events at j with the same Ψ: δ₁ = D₁sgn σ_j with D₁ large (a release, z > 0) leads to the stress σ^−_j−αD₁sgn σ_j, which has the opposite sign and modulus αD₁−(1−α)|σ_j|; then δ₂ = −(|σ_j|+D₁)sgn σ_j is again a release, and z > 0 because |σ_j|+D₁ > αD₁−(1−α)|σ_j|−1. So σ^A can be reached from points σ' with |σ'| as small as we like.
 – *Between two points σ', σ'' close to 0.* Fix Ψ̂ such that g_1^{Ψ̂},…,g_{N−1}^{Ψ̂} is a basis of Ω. Then σ''−σ' = Σ_{j<N}δ_jg_j^{Ψ̂} with |δ_j| ≤ C|σ''−σ'|. If |σ'|,|σ''| are small enough, all intermediate stresses and all |δ_j| are < ½, and every kick with |δ| < ½ at a site with |σ_j| < ½ has z > 0. This part contains all letters j < N, and D ≠ 0. ∎

*Eigenfunctions.* Let T < T₂ and let n ↦ n𝒦 act on X_p as in Lemma 4, and in addition ϑ_p < 2/(N+1), so that ∫|n|dσ ≤ C‖n‖_p (near infinity ω_p ≥ c|σ|^{κ(1−ϑ_p)}, and κ(1−ϑ_p)p/(p−1) = κ(2/ϑ_p−2) > N−1). As 𝒦 ≥ P and P1 = 1, ∫n𝒦^k ≥ ∫n for n ≥ 0; so the spectral radius is λ ≥ 1. By Lemma 4 and the analytic Fredholm theorem the spectrum of 𝒦 in {|z| > 2^{−1/k₀}} consists of isolated poles of the resolvent R(z) = (z−𝒦)^{−1} = (Σ_{i<k₀}z^{k₀−1−i}𝒦^i)(z^{k₀}−𝒦^{k₀})^{−1}. Let z₀ be one of them with |z₀| = λ. By positivity |nR(tz₀)| ≤ |n|R(tλ) for t > 1, so ‖R(tλ)‖ → ∞ for t ↓ 1, and λ itself is a pole, of some order m. Π = lim_{z↓λ}(z−λ)^mR(z) is a positive operator, Π ≠ 0, 𝒦Π = Π𝒦 = λΠ. So there are 0 ≤ n_* ∈ X_p with n_*𝒦 = λn_*, n_* ≢ 0, and 0 ≤ h ∈ X_p* = {h : ‖h/ω_p‖_{L^{p'}} < ∞} with 𝒦h = λh, h ≢ 0 (p' = p/(p−1)). By Lemma 5 both are positive almost everywhere: for |A| > 0, ∫_An_*dσ = λ^{−n}∫n_*(𝒦^n1_A)dσ and h(σ) = λ^{−n}(𝒦^nh)(σ) for every n, and for each σ the functions 𝒦^n1_A(σ) and (𝒦^nh)(σ) are positive for some n.

*Two spaces.* We use this twice. Let 2η₀ = min(ϑ̄,1/(N+5)), and
 X⁽¹⁾: ϑ_{p₁} = η₀, θ₁ = 1+η₀, κ₁ = 1; X⁽²⁾: ϑ_{p₂} = 2η₀, θ₂ = 2−η₀, κ₂ = 2.
ϑ̄ does not depend on θ, so this choice is possible. Let T₀(L) be the smaller of T₂(L,θ₁) and T₂(L,θ₂), and T < T₀(L). Take h from X⁽¹⁾* (eigenvalue λ₁) and n_* from X⁽²⁾ (eigenvalue λ₂). By Hölder's inequality with 1/r = 1−1/p₂−1/p₁' = (ϑ_{p₂}−ϑ_{p₁})/2 = η₀/2,
 ∫n_*h(1+1/Y) ≤ ‖n_*ω⁽²⁾‖_{L^{p₂}}‖h/ω⁽¹⁾‖_{L^{p₁'}}‖(ω⁽¹⁾/ω⁽²⁾)(1+1/Y)‖_{L^r}.  (3.11)
 *Near 0* ω⁽ⁱ⁾ is of order |σ|^{−e_i}, e_i = θ_i(1−ϑ_{p_i})+ϑ_{p_i}/2, and 1/Y of order 1/|σ|. So the last function is ≤ C_T|σ|^{−x} with x = 1+e₁−e₂ = 4.5η₀−3η₀², and rx ≤ 9 < N−1. *At infinity* it is ≤ C|σ|^{−y} with y = 2(1−2η₀)−(1−η₀) = 1−3η₀, and ry = 2/η₀−6 > N−1 because η₀ ≤ 1/(2(N+5)). So (3.11) is finite. As n_*, h > 0 a.e., 0 < ∫n_*h < ∞, and λ₂∫n_*h = ∫(n_*𝒦)h = ∫n_*(𝒦h) = λ₁∫n_*h, hence λ₁ = λ₂ =: λ. This proves (a) and (b) of Proposition A.

*(c).* Let a_n = ‖𝒦^n1‖_W with the weight of X⁽¹⁾ and b_n = ‖(𝒦^n1)/ω⁽¹⁾‖_{L^{p₁'}}. The function 1 is in X⁽¹⁾*, so b_n ≤ C_ε(λ+ε)^n for every ε > 0. In the proof of Lemma 4, 𝒦^{k₀} is the sum of the operators T_w', which map X⁽¹⁾* into bounded functions (bounded kernels with bounded support), and of a rest with norm ≤ 1/16+1/4 in ‖·‖_W. So a_{n+k₀} ≤ C b_n+½a_n, hence a_n ≤ C_ε'(λ+ε)^n because λ ≥ 1. As 𝒦_q ≤ 𝒦, this gives Λ_q(σ⁰) ≤ λ for σ⁰ ≠ 0. For σ⁰ = 0 write 𝒦_q^{n+2}1(0) ≤ q^{−2}C_T P[P𝒦^n1](0) ≤ C_{T,q}a_nP[PW](0), and PW ≤ C(1+|σ|^{1−θ}+|σ|), so P[PW](0) < ∞ by Lemma 1 (a). ∎

*What the proof uses.* Low temperature enters twice: the gain near σ = 0 is O(NT) per event (Lemma 2 (a), (c)), and chains that avoid a site decay (Lemma 2 (b)); both are compared with λ ≥ 1. At higher T the corresponding statements are strict inequalities between growth rates, which we can only check numerically (§5.5).

## Appendix C. Proof of Theorem 5 (mean-field version)

**Step 1: N → ∞.** For v ∈ [0,4K²]^M, q ∈ [0,1]^M and λ,μ ∈ ℝ^M let
 T_m = (S+e^{−μ_m}ΓE_{λ_m})G_{J²v_m}, (ΓE_λf)(σ) = Y(σ)∫_{−K}^1dy c_Ke^{−(1−y)}e^{−λ(|σ|−y)²}f(y sgn σ),
 𝒫(v,q;λ,μ) = log∫ν(dσ)(T₁⋯T_M1)(σ)+Σ_m(λ_mv_m+μ_mq_m), 𝒲(v,q) = inf_{λ,μ}𝒫,
where G_V = e^{(V/2)∂²} on I with reflecting ends. (v_m stands for N^{−1}Σd_i² in step m, q_m for the fraction of yielding sites.) Then
 E_M(s) := lim_{N→∞}(1/N)log Z_{N,M} = sup_{v,q}𝒲(v,q). (5.4)
If the kick variances J²v_m are prescribed, the sites are independent; let Q_v be the weight of one-site histories. In the model the weight of a joint history is Q_v^{⊗N} evaluated at its own v[ω]_m = N^{−1}Σ_id²_{i,m}.
*Upper bound.* Divide the range of q into cells of side η and the range of v into cells in which every v_m varies by a factor 1+η at most, down to v_m = e^{−N²}; histories with 0 < v_m < e^{−N²} have weight e^{−cN²}, and v_m = 0 means no yield in step m. This makes e^{o(N)} cells. Let (v',q') be the upper corner of a cell. In it G_{J²v} ≤ (1+η)^{1/2}G_{J²v'}. The exponential Chebyshev inequality with any (λ,μ) bounds the weight of a cell by exp N[𝒫(v',q';λ,μ)+η Σ(|λ_m|v'_m+|μ_m|)+Mη]. Take the infimum over (λ,μ), then N → ∞, then η → 0. In the last limit the bounds decrease to 𝒲, and they are infima of continuous functions, hence upper semicontinuous on a compact set; so their suprema converge to sup 𝒲 (Dini). (𝒫 is continuous also at v_m = 0: T₁⋯T_M1 is an even continuous function, and G_V is strongly continuous on C(I).)
*Lower bound.* For every law Π of one-site histories with means E_Π[n_md_m²] = v_m > 0 (n_m = 1 if the site yields in step m, else 0) and finite relative entropy H(Π|Q_v),
 E_M ≥ −H(Π|Q_v), (5.5)
because under Π^{⊗N} the law of large numbers gives v[ω] → v, and G_{J²v[ω]}/G_{J²v} → 1 uniformly on I×I. If v_m = 0, then Π has no yields in step m and v[ω]_m = 0 exactly. The vector (n_md_m²,n_m)_m is bounded, so I(u) = min{H(Π|Q_v): E_Π(n_md_m²,n_m)_m = u} is convex and lower semicontinuous, and its Legendre transform is the logarithm of the exponential moment in 𝒫. Hence 𝒲(v,q) = −I(v,q) at every point (Fenchel–Moreau), also on the boundary of the set of possible means, and (5.5) gives E_M ≥ 𝒲(v,q). (Steps with v_m = q_m = 0 are steps without yield, T_m = S, μ_m → ∞; v_m = 0 < q_m has 𝒲 = −∞.) ∎(5.4)

**Step 2: bridging.** *Let q' = ½, v' = ½(K−½)². The kernel of e^{λv'+μq'}(S+e^{−μ}ΓE_λ)G_{J²v'} is ≥ c_B > 0 on I×I, with c_B independent of (λ,μ) ∈ ℝ².*
If λv'+μq' ≥ 0, use the sites that do not yield: S ≥ 1−h max w > 0. Otherwise −μ > λv'/q', and the exponent of a yielding site is λ(v'−d²)−μ(1−q') ≥ λ(v'/q'−d²) = λ((K−½)²−d²). For λ ≥ 0 use the yields with y ∈ [½,1], for which |d| ≤ K−½; for λ < 0 those with y ∈ [−K,−K+½], for which d ≥ K−½. Both sets have a probability bounded below for every σ ∈ I. (|d| ≤ K−½ needs K ≥ 3/2.) Afterwards G_{J²v'} spreads the site over I with a density bounded below. ∎
Joining two optimal sequences by one bridging step gives E_{M+M'+1} ≥ E_M+E_{M'}−C. So e(s)h = lim E_M/M exists and E_M ≤ e(s)hM+C. One bridging step followed by steps without yield gives E_M ≥ log(c_B∫_IS^{M−1}dσ) ≥ −C log M, so e ≥ 0.

**Step 3: quiet steps.** *Let ρ₁ > ρ_loc. There are v₀ > 0 and δ(ℓ) → 0 (ℓ → ∞), valid for all ρ ≥ ρ₁, such that the following holds. Call step m active if v_m ≥ v₀, otherwise quiet. For every sequence of ℓ quiet steps there are multipliers with*
 ‖T₁⋯T_ℓf‖_{L²(I)}·exp Σ_m(λ_mv_m+μ_mq_m) ≤ δ(ℓ)‖f‖_∞ for all f ≥ 0. (5.6)
(Since d² ≤ 4K², 𝒲(v,q) > −∞ only if v_m ≤ 4K²q_m. So an active step always has q_m ≥ q₀ := v₀/(4K²).)
Write g = G_{J²v}f. We use two general facts:
 (A) ‖g‖₂² ≤ ‖f‖₂²−J²v‖g'‖₂², since −(d/dV)‖G_Vf‖₂² = ‖(G_Vf)'‖₂² does not increase with V;
 (B) ∫|σ|g² ≥ ‖g‖₂⁴/(8‖g‖_∞²) (Nash type: ∫_{|σ|<η}g² ≤ 2η‖g‖_∞² and ∫_{|σ|≥η}g² ≤ η^{−1}∫|σ|g², η = ‖g‖₂²/(4‖g‖_∞²)).
Also w(σ) ≥ c_w|σ| on I and w = (3/2)|σ|+O(σ²).

*One step, 0 < v < v₀.* Let ε = (J²v/3h)^{1/3}, λ = κ/ε², μ = 0, with κ = κ_loc, and b₁ = (2/3)e^{−1}c_K/ρ₁ < b_loc. E increases with b, so E(b₁,κ)+2κ/J² =: −4c < 0. The factor of the multiplier is e^{λv} = e^{3hκε/J²}. Since f, g ≥ 0, S ≤ 1 and ‖ΓE_λ‖ ≤ C√(π/λ) = O(ε),
 ‖T f‖₂² ≤ ‖g‖₂²−2h∫w(1−hw/2)g²+2⟨g,ΓE_λg⟩+Cε²‖g‖₂² ≤ ‖f‖₂²−2h𝒬(g)+Cε²‖f‖₂²,
 𝒬(g) = (3/2)ε³‖g'‖₂²+∫w(1−hw/2)g²−h^{−1}⟨g,ΓE_λg⟩.
Split g with a smooth partition χ₁²+χ₂² = 1, χ₁ = 0 for |σ| ≥ 2σ₁ and χ₂ = 0 for |σ| ≤ σ₁. The cross terms are O(ε³)‖g‖₂², since the gain kernel has range ε. On the outer part the second term is ≥ ½c_wσ₁‖χ₂g‖₂² and the gain is O(ε). On the inner part w(1−hw/2) ≥ (3/2)(1−η)|σ|, and the gain kernel divided by h is ≤ (3/2)b₁(1+η)e^{−λ(σ−x)²}, with η → 0 for σ₁ → 0. In the variable x = σ/ε the inner part is therefore at least (3/2)ε[‖∂φ̃‖²+(1−η)⟨|x|⟩−(1+η)b₁⟨φ̃|e^{−κ(x−x')²}|φ̃⟩], φ̃ = χ₁g. By the choice of κ and continuity, with a small part of the potential kept aside,
 𝒬(g) ≥ (3/2)ε(2κ/J²+2c)‖g‖₂²+c'∫|σ|g² for ε ≤ ε₀.
If ‖g‖₂² ≥ (1−Bε)‖f‖₂², the term with 2κ/J² cancels the multiplier e^{2λv} up to O(ε²). If ‖g‖₂² < (1−Bε)‖f‖₂² with B large, ‖T f‖₂² ≤ (1+Cε)‖g‖₂²−h∫wg² is small enough by itself. So for v₀ small
 ‖T f‖₂²e^{2λv} ≤ (1−c₁ε)‖f‖₂²−c₂∫|σ|g², ‖T f‖_∞e^{λv} ≤ e^{C₃ε}‖f‖_∞. (5.7)
Also ‖T f‖₂e^{λv} ≤ C‖g‖₂. For v = q = 0 the step is S (μ → ∞) and (5.7) holds with ε = 0.

*Iteration.* Let f_j be the result of j steps including the multiplier factors, starting from ‖f₀‖_∞ = 1, and x_j = ‖f_j‖₂² ≤ 2K‖f_j‖_∞². Put Φ_j = Σ_{i≤j}ε_i. By (5.7), (B) with ‖g_j‖_∞ ≤ ‖f_{j−1}‖_∞, and x_j ≤ C²‖g_j‖₂²,
 ‖f_j‖_∞ ≤ e^{C₃Φ_j}, x_j ≤ (1−c₁ε_j)x_{j−1}−c₃x_j²e^{−2C₃Φ_{j−1}}.
Fix A > 0. If Φ_ℓ ≥ A, then x_ℓ ≤ 2Ke^{−c₁A}. If Φ_ℓ < A, then x_{j−1} ≥ x_j+c_Ax_j² with c_A = c₃e^{−2C₃A}, so 1/x_j ≥ 1/x_{j−1}+c_A/(1+2Kc_A) and x_ℓ ≤ (1+2Kc_A)/(c_Aℓ). Letting A → ∞ slowly with ℓ gives (5.6). A larger ρ only lowers the gain, so all constants can be kept. ∎

*s* is finite.* For ρ large enough every step contracts. For v < v₀ this is (5.7). For v ≥ v₀ take λ = μ = 0: then |g| ≤ g₊^{1/2}‖f‖₂ with g₊ = sup{G_V(x,x'): V ≥ J²v₀} < ∞, (B) gives ∫|σ|g² ≥ ‖g‖₂⁴/(8g₊‖f‖₂²), hence ‖Sg‖₂² ≤ (1−2c₀)‖f‖₂², and the gain is O(1/ρ). So 𝒲(v,q) ≤ C for all M, and e(s) = 0. Put s* = inf{s: e(s) = 0}.

**Step 4: cutting out quiet periods.** Let s < s* with ρ(s) ≥ ρ₁. (ρ stays in a bounded interval, so c_B is bounded below.) Consider in (v,q) a run of ℓ quiet steps between two active steps a and b, and let U ≥ 0 be the function T_{b+1}⋯T_M1. Take the multipliers of (5.6) in the run and λ_b = μ_b = 0. Then T_bU ≤ (1+max Y)g₊∫_IU, and G_{J²v_a}g ≤ g₊^{1/2}‖g‖₂, so
 G_{J²v_a}T_{run}T_bU·exp Σ_{run}(λv+μq) ≤ C δ(ℓ)∫_IU.
If the run and step b are replaced by one bridging step 𝓑, then G_{J²v_a}𝓑U ≥ c_B∫_IU for all values of its multipliers. All other factors are positive operators and are the same in both cases, for any choice of their multipliers. Hence, with (v̂,q̂) the shorter sequence,
 𝒲(v,q) ≤ 𝒲(v̂,q̂)+log(C₂δ(ℓ)). (5.8)
Fix ℓ₀ such that C₂δ(ℓ) ≤ 1 for all ℓ ≥ ℓ₀. The bridging step is itself active (we may take v₀ ≤ v'), so the procedure can be repeated for the next run. Quiet runs at the beginning or at the end can be cut in the same way at a bounded cost (the bounded density ν replaces G_{J²v_a}; the constant function 1 replaces T_bU).

Now let e(s) > 0, let M be large and 𝒲(v,q) = E_M. Cut all quiet runs of length ≥ ℓ₀; let R be the number of steps removed. By (5.8) and Step 2, E_M ≤ E_{M−R}+C ≤ e(s)h(M−R)+C', while E_M = e(s)hM−o(M). So R = o(M). All other quiet steps are in runs shorter than ℓ₀, and between two runs there is an active step. Hence at least (1−o(1))M/ℓ₀ steps are active and Σ_mq_m ≥ (1−o(1))(q₀/ℓ₀)M.
Lowering s to s' multiplies Y by e^{s−s'}, which is a shift of all μ_m: 𝒲_{s'}(v,q) = 𝒲_s(v,q)+(s−s')Σ_mq_m. Therefore
 e(s') ≥ e(s)+(s−s')k_min for all s' < s, k_min = q₀/(hℓ₀), (5.9)
for every s with e(s) > 0 and ρ(s) ≥ ρ₁. q₀ and ℓ₀ depend on ρ₁ but not on s.

**Step 5: e^{s*}/T > ρ_loc.** We show e(s) > 0 at ρ = ρ_loc. Then e > 0 also slightly above ρ_loc, because e is convex and hence continuous; so we can choose ρ₁ ∈ (ρ_loc,e^{s*}/T), and letting s → s* in (5.9) proves the theorem, except for the continuity of s*(T) (Step 6).
Use (5.5) with an explicit stationary one-site chain. Let f(σ) = c φ(σ/ε), λ = κ_loc/ε², b' = c_Ke^{−1}/ρ_loc = (3/2)b_loc, and choose: before a step the stress has the density p = f·(G_Vf) (c normalises it). The site yields from σ to y sgn σ =: x with joint density j(σ,x) = h b'e^{−λ(σ−x)²}f(σ)f(x) for |σ|,|x| ≤ ¼, otherwise it stays. j is symmetric, and a(σ) := ∫j(σ,x)dx ≤ ½p(σ) for small ε by (5.11). So this is possible, and the stress has the density p again. The kick takes x to σ' with the density G_V(x,σ')f(σ')/(G_Vf)(x), which is reversible with respect to p. So the chain is stationary. V is fixed by V = J²∬j(σ,x)(σ−x)² = 3hε³(1+βP+O(β²)), β := (3/2)hε, because b⟨(x−x')²⟩_K = 2/J² and c²ε = 1+βP+O(β²). (c depends on V, so this is an equation for V; it has a solution near 3hε³ by continuity.)
φ decreases faster than any power of |x|: φ = (−∂²+|x|)^{−1}(b𝖪+P)φ, each application gains a power of |x|, and 𝖪 preserves polynomial weights. So all moments of φ² are finite, and where |σ| is bounded below p is smaller than any power of ε.

*A pointwise bound.*
 b𝖪φ(x) ≤ (|x|+C₀)φ(x), C₀ = 1+√2+2κ_loc. (5.10)
Let χ = b𝖪φ > 0, so (−∂²+|x|−P)φ = χ. The gain is positive, so −P = E is larger than the largest eigenvalue −1.0188 of ∂²−|x|, and φ = ∫₀^∞dt e^{Pt}e^{−t(−∂²+|x|)}χ. e^{κx²}χ(x) is a Laplace transform of a positive function, so (log χ)'' ≥ −2κ. By the Feynman–Kac formula (Brownian motion B from x with E(B_t−x)² = 2t) and Jensen's inequality
 φ(x) ≥ ∫₀¹dt exp(−E∫₀^t|B_s|ds+E log χ(B_t)) ≥ χ(x)∫₀¹dt e^{−t(|x|+√2+2κ)} ≥ χ(x)/(1+|x|+√2+2κ).
From (5.10), φ'' = (|x|−P)φ−χ ≥ −(P+C₀)φ, hence e^{(τ/2)∂²}φ ≥ e^{−(P+C₀)τ/2}φ. The reflection at ±K changes this on |σ| ≤ ¼ by a relative amount that vanishes faster than any power of ε. So G_Vf ≥ (1−Chε)f there, and
 a/p ≤ (3/2)h(|σ|+C₀ε)(1+Chε) ≤ ½ for |σ| ≤ ¼ and small ε. (5.11)

*Growth per step.* By (5.5) it is at least
 ∫(p−a)log[S p/(p−a)]+∬j log[Γ p/j]+∫p log[(G_Vf)/f], Γ(σ,x) = Y(σ)c_Ke^{−1+x sgn σ}.
The three terms come from the sites that stay, from the yields, and from the kicks (post-yield stress and new stress both have density p). Put u = (G_Vf)/f = 1+δ. In the second term Γp/j = (1+w/T)e^{x sgn σ}e^{λ(σ−x)²}u(σ)f(σ)/f(x), and the factor f(σ)/f(x) drops out by the symmetry of j, so u contributes ∫a log u. The third integrand is f²u log u.
Now expand for ε → 0 at fixed h. In the first term log S = −hw−½h²w²+O(ε³) and −(p−a)log(1−a/p) ≥ a−a²/(2p)−O(a³/p²), by (5.11). In the other two we need δ to second order. A pointwise bound, δ ≥ −Chε, is known only for |σ| ≤ ¼, where the yields take place; L² convergence is enough. Let D(x) := [(G_Vf)(εx)−f(εx)]/(cβ). Since φ lies in the domain of ∂² and V/2ε² = β(1+O(β)), D → φ'' strongly in L²(dx) (the walls change this by less than any power of ε). So ∫f²δ² = ∫(G_Vf−f)²dσ = β²(∫φ''²+o(1)). Likewise ∫pw = ∫f²w+∫f²δw, and ∫f²δ|σ| = βε(∫|x|φφ''+o(1)) because |x|φ ∈ L².
 – *Third term.* For 0 < η < 1: u log u ≥ δ+½δ²−ηδ²/6 where |δ| ≤ η, and u log u ≥ δ for every u ≥ 0. So ∫f²u log u ≥ ∫f²δ+½(1−η/3)∫f²δ²−½∫_{|δ|>η}f²δ². At fixed x = σ/ε, δ → 0 for ε → 0 (almost everywhere, along subsequences), so the last integral is o(β²) by the strong convergence; then let η → 0. Here ∫f²δ = 1−∫f² exactly.
 – *Second term.* log u ≥ δ−δ² for δ ≥ −½. By (5.10) a ≤ (3/2)h(|σ|+C₀ε)f², and |σ|+C₀ε is bounded and tends to 0 at fixed x. So ∫aδ² ≤ (3/2)h∫(|σ|+C₀ε)(G_Vf−f)² = o(β²), again by strong convergence. And ∫aδ = h b'∬e^{−λ(σ−x)²}f(x)(G_Vf−f)(σ) = β²(b∫φ''𝖪φ+o(1)).
 *Order ε:* β{−∫|x|φ²+b⟨1⟩_K+2κ_loc/J²−∫φ'²} = β[E(b_loc,κ_loc)+2κ_loc/J²] = βF(b_loc) = 0.
 *Order ε², from w = (3/2)|σ|+(9/(8T)−3/8)σ²+… and from the factor e^{x sgn σ}:* (3/2)hε²{S₀+S₁/T}.
 *Order β², from the second-order terms* (c²ε is needed to this order too: 1+βP+β²(2P²−½∫φ''²)+o(β²), by the same expansion): β²{−P∫|x|φ²−∫|x|φφ''+b⟨|x|⟩_K−½∫x²φ²+Pb⟨1⟩_K−½b²∫(𝖪φ)²+b∫φ''𝖪φ−P²+∫φ''²}. Inserting b𝖪φ = (|x|−P)φ−φ'', everything cancels except −½β²(∫φ''²−P²).
Together the growth per step is at least
 (3/2)hε²{S₀+S₁/T−γh}−o(ε²), γ = ¾(∫φ''²−P²) = 0.1076. (5.12)
Since h < 1 and γ < S₀, S₁ > 0, the bracket is positive for every T and every t_h < 1. So e(s) > 0. (The first step, from ν to the density p, costs a finite amount: let a fixed fraction of the sites yield in it, so that v₁ > 0; then the density after the kick is bounded below and can be tilted to p.)

**Step 6: s*(T) is continuous.** T enters the weight of a history only through the rates, log r = −E/T with 0 ≤ E ≤ 1, and r t_h ≤ t_h < 1. So log Z_{N,M}/(NM) is Lipschitz in T on compact intervals, uniformly in s, N, M. Hence e(s,T) = lim log Z_{N,M}/(NMh(T)) is continuous in T, uniformly for s in compact sets, which is all we use. Hence {(s,T): e > 0} is open, and s* is lower semicontinuous. Let T_n → T₀. All constants of Steps 2–4 can be chosen uniformly for T near T₀, with one ρ₁ > ρ_loc (ρ_loc does not depend on T, e^{s*}/T > ρ₁ near T₀ by lower semicontinuity, and s* is locally bounded by the argument "*s* is finite*"). So (5.9) holds near T₀ with a common k_min > 0. If s*(T_n) ≥ s*(T₀)+2d with d > 0 for infinitely many n, then e(s*(T₀)+d,T_n) ≥ k_min d, but the left side tends to e(s*(T₀)+d,T₀) = 0. So s* is also upper semicontinuous. (The same argument bounds the jump of k from below on every compact interval of temperatures.) ∎

*Remark.* For T ≤ 0.919 Step 5 is not needed. Every yield probability is at most t_h, so E[e^{−s𝒦_M}] ≥ (1−t_h(1−e^{−s}))^{NM} for s ≥ 0. Hence e(s) > 0 for 0 ≤ s < −log(1−r₀), and e^{s*}/T ≥ 1/(T(1−e^{−1/T})), which exceeds ρ_loc for T ≤ 0.919 (K = 2).

*Numerical check of the ingredients* (`code/mf_theorem_check.py`, K = 3; `data/mf_theorem_check.txt`). At ρ = ρ_loc the largest eigenvalue of the one-step operator gives growth rates per unit of h, divided by (3/2)ε², of 0.882, 0.878, 0.862 for h = 0.01, 0.05, 0.2 at T = ∞; (5.12) predicts 0.878, 0.874, 0.858. For T = 1 (h = 0.01) and T = 0.3 (h = 0.005) they are 1.969 and 4.508, predicted 1.962 and 4.493. (Measured at ε = 9·10⁻⁴; the differences are of order ε, and for ε → 0 reviewer 10 finds agreement within 10⁻⁴.) At ρ = e^{0.05}ρ_loc the logarithm of the L² norm of a quiet step approaches (3/2)hεF(b₁), F = −0.050, for ε → 0, at T = 0.3, 1 and ∞. The threshold itself is log(e^{s*}/T) = 0.6365, 0.6384 (T = ∞, h = 0.2, 0.05), 0.8298, 0.8310 (T = 1, h = 0.1, 0.02) and 1.3190 (T = 0.3, h = 0.02) for K = 3, far above log ρ_loc = 0.462.

## Appendix D. Proofs for the tensorial model

### D.1 Proof of Theorem 3 (§6.2)

**Proof.** *Lower bound.* Let every site yield exactly once in [0,1] with z < 1, so that |D| ≤ S₁, and let the new angles satisfy |n(θ'_i)·σ_i(1)| ≤ ε for all i. The kicks involve the initial angles only, so σ(1) does not depend on the new angles. A site yields exactly once with probability ≥ r₀/e, z < 1 has probability 1−1/e, and the condition on θ'_i has probability ≥ (2/π)min(1,ε/|σ_i(1)|). After time 1 let no event occur; this costs ≤ N(r₀+3ε/(2T))(t−1). So E[e^{−sK_t}] ≥ c_N(ε)exp{−N(r₀+3ε/(2T))t} with c_N(ε) > 0. If the mean of |σ_i(0)| is bounded, c_N(ε) ≥ e^{−hN} with h independent of N, by Jensen's inequality and mean |σ_i(1)| ≤ mean |σ_i(0)|+‖𝒢‖S₁. Now t → ∞, then ε → 0. (F2) holds as in §2.

*Upper bound.* We follow Appendix A.2 and give the changes.
Notation: ℓ(y) = min(|y|,1); b₁ = (1,0); the 2×2 block 𝒢(b₁) is symmetric. *Kernel properties used:* the on-site block is −1, ‖𝒢‖ is bounded uniformly in L (≤ 2.77), and 0 < g₀ ≤ |𝒢(b₁)n| ≤ g₁ for all unit vectors n. They hold for every L ≥ 6 with g₀ = 0.138, g₁ = 0.265: direct evaluation for every L from 6 to 256 and for L = 384, 512 (singular values of 𝒢(b₁) between 0.1416 and 0.2647; `code/kernel_tensor_all_L.py`, `data/kernel_tensor_all_L.txt`), and for L ≥ 257 the error bound of the trapezoidal rule as in Lemma K (singular values in [0.1382,0.1450] and [0.2417,0.2545]; `code/kernel_tensor_large_L.py`, `data/kernel_tensor_large_L.txt`).

*Step 1 (one event).* Reference measure dμ = ∏dσ_i ∏dθ_i/(2π). Let 2 < q < 2.5. We show that for 0 ≤ f ∈ L^q(μ)
 ∫f^{q−1}P_jf dμ ≤ C∫[ℓ(p_j)+ℓ(p_{j+b₁})] f^q dμ.  (6.1)
Only the variables of j and τ = p_{j+b₁} matter. Let w = 𝒢(b₁)n(θ_{j+b₁}), κ(θ) = w·n(θ), X = (σ_j,τ) ∈ ℝ³, V = max(|p_j|,|τ|). The event moves X by D v(θ_j), v = (−n(θ_j),κ(θ_j)), and redraws θ_j; |v| ≥ 1.
Write x for the state before and y for the state after the event. For any H(x,y) > 0, Young's inequality gives f(x)^{q−1}f(y) ≤ (1/q')H f(x)^q+(1/q)H^{−(q−1)}f(y)^q. Translations preserve dσ, so (6.1) holds with C = C₁^{1/q'}C₂^{1/q} if W₁(x) ≤ C₁ℓ(V(x)) and W₂(y) ≤ C₂ℓ(V(y)), where
 W₁(x) = ∫dD p(D|p_j)∫dθ'/(2π) H(x,y), W₂(y) = ∫dθ/(2π)∫dD p(D|p_j(x)) H(x,y)^{−(q−1)} with x = (X_y−Dv(θ),θ).
The density of D satisfies p ≤ 1. Far events (|p_j(x)| > 2) and near events (|p_j(x)| ≤ 2) are treated separately and the two constants added. Put η = 1/(q−1) < 1, so η(q−1) = 1. For all (σ',τ')
 ∫dθ'/(2π) ℓ(max(|n(θ')·σ'|,|τ'|))^{−η} ≤ 1+C_η|(σ',τ')|^{−η}, C_η < ∞ because η < 1.  (6.2)
 *Far events:* H = ℓ(V(y))^{−η}. By (6.2) W₁ ≤ ∫dD p(1+C_η|X+Dv|^{−η}) ≤ const, and ℓ(V(x)) = 1. W₂(y) = ℓ(V(y))∫dθ/(2π)∫dD p 1{|p_j(x)| > 2} with p_j(x) = n(θ)·σ'+D. For |p_j(x)| ≤ S₁, D ranges over a set of length ≤ 2S₁; for |p_j(x)| > S₁ the density is e^{−z} with z = |D|+1−S₁. So W₂ ≤ (2S₁+2)ℓ(V(y)). (In Step 1 this is the only place where the cap is used.)
 *Near events:* fix 0 < e₃ small, b = 1−η+e₃, [u] = min(u,1), d = dist(0, X+ℝv(θ_j)) (the same line for x and y), and H = ℓ(V(y))^{−η}[|X_y|]^{−b}ℓ(V(x))[d]^{e₃}.
 W₁: by (6.2) W₁ ≤ ℓ(V(x))[d]^{e₃}∫dD p(1+C_η|X_y|^{−η})(1+|X_y|^{−b}). All powers of |X_y| are smaller than 1 except η+b = 1+e₃, and ∫dD|X+Dv|^{−1−e₃} ≤ const·d^{−e₃}. So W₁ ≤ const·ℓ(V(x)).
 W₂: use u = p_j(x) ∈ [−2,2] as integration variable. Then τ(x) = 𝒯(θ)−uκ(θ) with 𝒯(θ) = τ'+(n·σ')(n·w) = n(θ)ᵀQn(θ), Q = τ'·1+½(σ'wᵀ+wσ'ᵀ), so V(x) ≥ max(|u|,|𝒯|/(1+g₁)). Since q−1 > 1, ∫du ℓ(V(x))^{−(q−1)} ≤ 4+const·|𝒯(θ)|^{−(q−2)}, and
 W₂ ≤ ℓ(V(y))[|X_y|]^{b(q−1)}∫dθ/(2π)[d(θ)]^{−e₃(q−1)}(4+const·|𝒯(θ)|^{−(q−2)}).
 Write d = |X_y|δ(θ), 𝒯 = |X_y|𝒯̂(θ). For |X_y| ≤ 1 the powers of |X_y| add up to (b−e₃)(q−1)−(q−2) = 0 in the singular term and to q−2 > 0 in the other. For |X_y| > 1 the negative powers of d and 𝒯 are bounded by those of δ and 𝒯̂. It remains to bound, uniformly over unit vectors X̂ = (σ̂,τ̂) and g₀ ≤ |w| ≤ g₁,
 ∫dθ(1+δ(θ)^{−e₃(q−1)})(1+|𝒯̂(θ)|^{−(q−2)}) < ∞.  (6.3)
 (α) δ ≥ (1+g₁²)^{−1/2}max(|σ̂||sin∠(σ̂,n(θ))|, |τ̂|−g₁|σ̂|), so {δ < u} has measure O(u). (β) 𝒯̂ is the quadratic form of a symmetric matrix with eigenvalues τ̂+½(σ̂·w±|σ̂||w|). Their difference is |σ̂||w|, so the larger modulus is ≥ max(½|σ̂||w|,|τ̂|−|σ̂||w|) ≥ c₀ > 0, and {|𝒯̂| < u} has measure O(u^{1/2}). By Hölder (6.3) holds as soon as 2(q−2)+e₃(q−1) < 1, e.g. q = 2.25, e₃ = 0.15. This proves (6.1).
 Without the weight ℓ on the right, H = 1 gives ∫f^{q−1}P_jf ≤ C∫f^q.

*Step 2 (sum over sites).* Let s > s₀(T), so that 2Ce^{−s} < c_T. For f ≥ 0 and f_t = e^{tA'}f, A' = e^{−s}Σ_jP_j−c_TΣ_iℓ(p_i), summing (6.1) over j gives
 (d/dt)∫f_t^q dμ = q∫f_t^{q−1}(A'f_t)dμ ≤ q(2Ce^{−s}−c_T)Σ_i∫ℓ(p_i)f_t^q dμ ≤ 0.
(P_j is bounded on L^q(μ), by the line after (6.3).) So e^{tA'} is a contraction on L^q(μ).

*Step 3 (final states and initial states).* The function 1 is not in L^q(μ), but the cap confines the final state. Let Q_t = Σ_k|D_k|. By thinning, the number of events is at most a Poisson variable of mean Nt with independent z_k, and |D_k| ≤ S₁+z_k. So with S = 4.1S₁t
 P(Q_t > NS) ≤ exp{−NS/S₁+Nt[e/(1−1/S₁)−1]} ≤ e^{−Nt} ≤ e^{−Nr₀t}.
If Q_t ≤ NS, the final stress lies in 𝒦 = σ(0)+{𝒢E : E ∈ (ℝ²)^N, Σ_j|E_j| ≤ NS}. The ε-neighbourhood 𝒦^ε (sup norm) has volume ≤ [c(S+ε)²]^N with c depending on ‖𝒢‖ only: the set of E is covered by at most [2e(1+S/(√2ε))]^{2N} cubes of side ε, and the ε-neighbourhood of the image of each lies in a ball of radius (1+‖𝒢‖)ε√(2N) in ℝ^{2N}, of volume ≤ [2πe(1+‖𝒢‖)²ε²]^N.
 Two trajectories with the same events (t_k,j_k,D_k,θ'_k) and the same initial angles keep their stress difference. So the comparison of Appendix A.2, Step 3 applies, and one may average over the cube |σ̃_i−σ_i|_∞ ≤ ε of initial stresses at the price of a factor e^{√2Nc_Tεt} and of a change of C by O(ε). (As for C₁ in Appendix A.2, the enlarged density p^ε has a mass above 1+O(ε) for |p_j| ≤ ε, but there W₁ is below its supremum.)
 The initial angles are fixed: as long as a site has not yielded it is "stale", its angle is a parameter, not a variable. The bound for events at other sites is unaffected (the angle of the neighbour is a parameter there anyway). Expand in the first events of the stale sites. Between them the semigroup is a contraction on L^q(μ) (μ without the angles of the stale sites). The first event of a site is an operator with norm ≤ c' := e^{−s}(2(2S₁+4))^{1/q} (Jensen's inequality, p ≤ 1). There are N!/(N−k)! orders of k first events and a time simplex of volume t^k/k!, so the sum is ≤ Σ_k binom(N,k)(c't)^k = (1+c't)^N.
 Let F_t be this sum applied to 1_{𝒦^ε}; ‖F_t‖ ≤ (1+c't)^N|𝒦^ε|^{1/q}. By Hölder's inequality on the cube
 e^{Nr₀t}E_σ[e^{−sK_t}; Q_t ≤ NS] ≤ e^{√2Nc_Tεt}(2ε)^{−2N}∫_{cube}F_t dσ̃ ≤ e^{√2Nc_Tεt}(2ε)^{−2N/q}(1+c't)^N[c(S+ε)²]^{N/q}.
With ε = 1/t this is (6.0). For s = s₀ use the continuity of the convex function ψ_N. ∎

### D.2 Proof of Proposition 3′ (§6.2a)

**Proof.** The lower bound is that of Theorem 3: at fixed N and fixed initial state the stresses reached in the first unit of time by one event per site with z < 1 are bounded without a cap. For the upper bound we replace the norm of L^q(μ) by a *uniformly local* one. It sees neither how large the stresses are nor where in stress space the system is, and that repairs the two steps of the upper bound in which the cap was used (W₂ for far events, and the confinement of the final state in Step 3).

*Set-up.* κ := 1/(8 max(1,Λ_L)); ω_y(σ) := ∏_i e^{−κ|σ_i−y_i|} for y ∈ (ℝ²)^N; ⟦h⟧ := sup_y∫ω_yh dμ for h ≥ 0; V_ω := ∫ω_ydμ = (2π/κ²)^N. A kick D changes log ω_y by at most κ|D|Λ_L ≤ |D|/8. To prepare step (d) we define P_j with p̄(D|p) := sup{p(D|p') : |p'−p| ≤ 1/10} instead of p; then p̄ ≤ 1 and M := sup_p∫p̄ dD < ∞, and these are the properties of p used in Step 1 above. A' = e^{−s}Σ_jP_j−c_TX̂, X̂ = Σ_iℓ(p_i), ℓ_j := ℓ(p_j)+ℓ(p_{j+b₁}); note Σ_jℓ_j = 2X̂ and ℓ_j ≤ X̂.

*(a) One event.* There is C₃, independent of N, L, T, s, such that for all bounded f, g ≥ 0 and all y
 ∫ω_y f^{q−1}P_jg dμ ≤ C₃ (∫ω_yℓ_jf^q dμ)^{1/q'} (κ^{−1}⟦ℓ_jg^q⟧)^{1/q}.  (6.4)
Write x for the state before and x' = (σ',θ') for the state after the event, and use Young's inequality as in Step 1 with the same functions H. The first term is ∫ω_y(x)f(x)^qW₁(x)dμ, with the old bounds W₁ ≤ const·ℓ(V(x)) for near events and W₁ ≤ const = const·ℓ(V(x)) for far events.
 *Near events* (|p_j(x)| ≤ 2), second term: ω_y(σ) ≤ e^{|D|/8}ω_y(σ'), and p̄(D|p_j)e^{|D|/8} ≤ e because |D| ≤ z+1.1. In the bound of W₂ only p ≤ 1 and |p_j| ≤ 2 were used, so W₂ ≤ const·ℓ(V(x')) again, and the second term is ≤ const·∫ω_yℓ_jg^qdμ.
 *Far events* (|p_j(x)| > 2), second term: H^{−(q−1)} = ℓ(V(x')) ≤ ℓ_j(x'). Fix θ_j and D and put n = n(θ_j). The state before is σ = σ'−D𝒢n, so ω_y(σ) = ω_{y'}(σ') with y' = y+D𝒢n. We split the weight of site j into two halves.
  – First half: e^{−(κ/2)|σ_j−y_j|} ≤ e^{−(κ/2)|p_j−ȳ|}, ȳ = n·y_j. For a far event D has the sign of p_j, z = |D|+1−|p'| ≥ 0 and p̄ = sup e^{−z}. As κ/2 < 1, the exponent −z−(κ/2)|p'−ȳ| is largest at |p'| = |D|+1. Hence p̄(D|p_j)e^{−(κ/2)|p_j−ȳ|} ≤ 2e^{−(κ/2)|D+sgn D−ȳ|}, and the integral over D is ≤ 8/κ.
  – Second half: e^{−(κ/2)|u|} with u = σ_j−y_j = σ'_j−y'_j. For u ∈ ℝ², e^{−(κ/2)|u|} ≤ ∫ν(dw)e^{−κ|u−w|} with ν(dw) = (9κ²/8π)e^{−(κ/2)|w|}dw (use |w| ≤ |u|+|u−w|); ν has mass 9. So this half together with the other sites is a superposition, of total mass 9, of weights ω_{y''}.
 The second term is therefore ≤ 9·(8/κ)·⟦ℓ_jg^q⟧.
 In both cases replace f by λf and optimise λ. This gives (6.4).

*(b) Resolvent.* Let G > 0 and F = ∫₀^∞e^{−Gt}e^{tA'}1dt. F is the increasing limit of F₀ = 0, F_{n+1} = (G+c_TX̂)^{−1}(1+e^{−s}Σ_jP_jF_n) (paths with at most n events), and every F_n is bounded. Let a_n := ⟦(G+c_TX̂)F_n^q⟧^{1/q}. Multiply (G+c_TX̂)F_{n+1} = 1+e^{−s}ΣP_jF_n by ω_yF_{n+1}^{q−1}, integrate, use Hölder's inequality for the first term and (6.4) for the others, then Hölder's inequality for the sum over j together with Σ_j∫ω_yℓ_jF_{n+1}^q = 2∫ω_yX̂F_{n+1}^q and Σ_j⟦ℓ_jF_n^q⟧ ≤ N⟦X̂F_n^q⟧:
 a_{n+1} ≤ V_ω^{1/q}G^{−1/q'} + (2C₃e^{−s}/c_T)(N/κ)^{1/q}a_n.
(This is the only place where N enters: each j needs its own shift y'', so the supremum is taken N times.) With c₄ := log(4C₃)+(1/q)log 8 and s ≥ s₀(T,N) the last coefficient is ≤ ½. So a_n ≤ 2V_ω^{1/q}G^{−1/q'} for all n, and ∫ω_yF dμ ≤ V_ω^{1/q'}(∫ω_yF^qdμ)^{1/q} ≤ 2V_ω/G for every y.

*(c) Fixed initial angles.* A site that has not yielded yet keeps its initial angle θ⁰. Let S be the set of these sites, and F^{(S)} the resolvent as a function of σ and of the angles outside S (first events of the sites in S are followed by the resolvent F^{(S∖j)}). For j ∉ S, (6.4) holds as before, since the angle of j+b₁ is a parameter in it. For j ∈ S let B_j be the operator of its first event. By Jensen's inequality and the estimates in (a) without the factors ℓ, ⟦(B_jg)^q⟧ ≤ (C₅/κ)⟦g^q⟧. With a_S := ⟦(G+c_TX̂)(F^{(S)})^q⟧^{1/q} (first for the iterates F_n^{(S)}, then n → ∞)
 a_S ≤ V_ω^{1/q}G^{−1/q'}+½a_S+e^{−s}(C₅/κ)^{1/q}G^{−1}Σ_{j∈S}a_{S∖j}.
By induction on |S|, a_S ≤ 2V_ω^{1/q}G^{−1/q'}(1+c₆N/G)^N with c₆ = 2e^{−s}(C₅/κ)^{1/q}. Hence for S = all sites ∫ω_yF^{(S)}dσ ≤ 2V_ωG^{−1}(1+c₆N/G)^N.

*(d) Fixed time and fixed initial stress.* Let u(t) = ∫ω_{σ⁰}(σ)(e^{tA'}1)(σ,θ⁰)dσ. Since e^{τA'}1 ≥ e^{−c_TNτ}, u(t+τ) ≥ e^{−c_TN}u(t) for 0 ≤ τ ≤ 1. So e^{−G(t+1)−c_TN}u(t) ≤ ∫₀^∞e^{−Gt'}u(t')dt' = ∫ω_{σ⁰}F^{(S)}dσ, and G = 1/(t+1) gives u(t) ≤ const(N,T,s)·(t+1)^{N+1}. Finally, as in Appendix A.2, Step 3, two trajectories with the same events and the same initial angles keep their stress difference. Averaging over the cube |σ̃_i−σ⁰_i|_∞ ≤ ε = 1/(t+20) (then |p̃_i−p_i| ≤ √2ε < 1/10, so p ≤ p̄),
 e^{Nr₀t}E_{(σ⁰,θ⁰)}[e^{−sK_t}] ≤ e^{√2Nc_Tεt}(2ε)^{−2N}e^{√2κεN}u(t) ≤ const(N,T,s)·(t+20)^{3N+1}.
So ψ_N(s) ≤ −r₀. No constant here depends on σ⁰ or θ⁰, so this bound is uniform in the initial state. The statements on k_N follow from convexity as in Corollary 2(a), and (3.2a) as in Corollary 2(b): that proof compares generators and uses nothing else about the model. ∎

## Appendix E. Numerical details

### E.1 Finite observation time: runs, estimates and labels (§5.3)

**Method** (`code/finite_law.py`, `code/guide2.c`; analysis `code/finite_law_analysis.py`, `code/finite_law_tables.py`; data `data/finite_law.json`, `data/finite_law_hist.json`). Trajectories start in the unbiased steady state, every walker from a different configuration, and run for a time t. Each guided-cloning run gives an unbiased estimate of Z(s,t)·P_s(K) for *every* K. The guide (X+x₀)^{−αN}, x₀ = αNT/(r₀·time left), only decides which K are sampled well. For every point (T, L, t) we combine 30 runs with three kinds of guides:
* α = α_a or α_a+0.04 during the whole run (3 runs each): histories that stay active (α_a = 0.10, 0.26, 0.36, 0.44, 0.50 at T = 0.3, 0.5, 1, 2, 5; near these exponents log ρ̃ is largest at the transition);
* α = 0.62 or 0.70 during the whole run (5 runs each): histories that freeze at once;
* a change from α_a+0.04 to 0.62 at the time x t, x = 0.1, 0.2, 0.3, 0.45, 0.6, 0.75, 0.9 (2 runs each): histories that freeze later.

All runs use the improved proposals of §4.2. Populations: M = 4000, 3000, 1500 at L = 6, 8, 12 (16000, 16000, 8000 for the guides that freeze at once). At L = 6 the frozen side was often carried by one run; for the two longest times of each temperature we therefore added 36 runs: 4 active ones with M = 12000, 12 with a change at x = 0.05, 0.1, 0.2 and M = 16000, and 20 that freeze at once with M = 48000. Walkers are compared about every 5 events (blocks adapted to the event rate).

*Estimate and labels.* The weight of each K-bin is the mean over all runs of the point, weighted with their populations; no guide is selected and no branch structure is assumed. s_eq(N,t) is the bias at which the two sides of the deepest minimum of P(K) have equal weight. The estimates are unbiased but have heavy tails, and undersampling makes a minimum too deep. The labels are chosen with this in mind:
* The depth of the minimum, in units of ln P below the lower of the two peaks, is given as a range a–b. For b we use the mean over the runs. For a we replace the mean, at the minimum, by the largest value that any single run gives. Both are computed with 20, 30 and 45 bins; we quote the smallest a and the largest b.
* "Two peaks" (an entry with numbers): a ≥ 3, also when the run with the largest weight on either side, or both, are left out, and a minimum of this depth in ≥ 95 % of the bootstrap samples (over the runs of each guide). **In brackets**: a single run carries more than half of the weight of one side.
* "One peak": at no s of a wide scan (from s_run−0.08(T∨0.3)^{1/2} to s_run+0.3(T∨0.3)^{1/2}, where s_run is the bias at which the runs were made) are two maxima of equal weight separated by a minimum deeper than 1.5, in ≥ 85 % of the bootstrap samples.
* Everything else is "undecided".

The error of s_eq contains the bootstrap error, half the difference to a second estimate (for every bin the guide with the largest mean), the dependence on the bins, and the population error ½ max(v_fr,v_act)/(N t Δk), v = variance of the ln-weights between runs with the same guide. We never quote less than 0.001 (L = 6, 8) or 0.003 (L = 12), because separately written programs and earlier versions of our data agree only to this accuracy.

*Check against brute force* (4.8·10⁵ trajectories, L = 6, T = 1; `code/finite_law_check.py`, `data/finite_law_check.txt`): at r₀t = 0.5 all three kinds of guides agree with it. At r₀t = 2 they agree at s = 0.2; at s = 0.05 the freezing guide, which hardly samples such active histories, is low by 1.2(4) in ln Z; at s = 0.4 brute force has only 31 effective samples and is no test. *Separately written program*: reviewer 8 found with an own program the same change from one to two peaks at L = 6 (two points at L = 8) and the same s_eq within 0.004 (internal AI check, not included).

### E.2 The side s < 0 (§5.6)

Event chain at prescribed ψ > 0 from two starts (`code/scan_negative_s.py`, `code/neg_table.py`):

| T | ψ | s, L = 8 | k, L = 8 | s, L = 16 | k, L = 16 | s, L = 32 | k, L = 32 |
|---|---|---|---|---|---|---|---|
| 0.02 | 0 | 0.0000 | 2.24·10⁻⁸ | 0.0000 | 2.2·10⁻⁵ | 0.0000 | 0.000192 |
| 0.02 | 10⁻⁶ | -0.0089 | 0.000578 | -0.0024 | 0.00114 | -0.0013 | 0.0015 |
| 0.02 | 10⁻⁵ | -0.0137 | 0.00424 | -0.0053 | 0.00553 | -0.0036 | 0.00673 |
| 0.02 | 0.0001 | -0.0204 | 0.0294 | -0.0102 | 0.0319 | -0.0090 | 0.0279 |
| 0.02 | 0.0003 | -0.0248 | 0.0589 | -0.0147 | 0.0528 | -0.0141 | 0.0415 |
| 0.02 | 0.001 | -0.0324 | 0.113 | -0.0241 | 0.0907 | -0.0251 | 0.0658 |
| 0.02 | 0.01 | -0.0802 | 0.247 | -0.0781 | 0.205 | -0.0969 | 0.135 |
| 0.02 | 0.1 | -0.3070 | 0.512 | -0.3391 | 0.408 | -0.4382 | 0.302 |
| 0.02 | 0.5 | -0.8196 | 1.01 | -0.9368 | 0.87 | -1.1662 | 0.744 |
| 0.03 | 0 | 0.0000 | 3.25·10⁻⁵ | 0.0000 | 0.00127 | 0.0000 | 0.00304 |
| 0.03 | 10⁻⁶ | -0.0028 | 0.000804 | -0.0005 | 0.00253 | -0.0003 | 0.0042 |
| 0.03 | 10⁻⁵ | -0.0070 | 0.00445 | -0.0023 | 0.00772 | -0.0016 | 0.00951 |
| 0.03 | 0.0001 | -0.0139 | 0.0253 | -0.0069 | 0.0307 | -0.0062 | 0.0265 |
| 0.03 | 0.0003 | -0.0190 | 0.0545 | -0.0116 | 0.0548 | -0.0108 | 0.0485 |
| 0.03 | 0.001 | -0.0276 | 0.106 | -0.0206 | 0.0959 | -0.0211 | 0.0731 |
| 0.03 | 0.01 | -0.0761 | 0.239 | -0.0743 | 0.208 | -0.0886 | 0.145 |
| 0.03 | 0.1 | -0.2959 | 0.522 | -0.3312 | 0.415 | -0.4198 | 0.312 |
| 0.03 | 0.5 | -0.8080 | 1.02 | -0.9079 | 0.891 | -1.1212 | 0.76 |
| 0.05 | 0 | 0.0000 | 0.00493 | 0.0000 | 0.0197 | 0.0000 | 0.0241 |
| 0.05 | 10⁻⁶ | -0.0002 | 0.00591 | -0.0001 | 0.0199 | 0.0000 | 0.0246 |
| 0.05 | 10⁻⁵ | -0.0013 | 0.00975 | -0.0005 | 0.0231 | -0.0004 | 0.0265 |
| 0.05 | 0.0001 | -0.0060 | 0.0295 | -0.0032 | 0.0418 | -0.0029 | 0.0448 |
| 0.05 | 0.0003 | -0.0108 | 0.0594 | -0.0069 | 0.0664 | -0.0066 | 0.0647 |
| 0.05 | 0.001 | -0.0196 | 0.102 | -0.0152 | 0.106 | -0.0152 | 0.0914 |
| 0.05 | 0.01 | -0.0677 | 0.245 | -0.0653 | 0.228 | -0.0751 | 0.165 |
| 0.05 | 0.1 | -0.2808 | 0.533 | -0.3086 | 0.44 | -0.3795 | 0.339 |
| 0.05 | 0.5 | -0.7866 | 1.03 | -0.8759 | 0.909 | -1.0648 | 0.78 |
| 0.1 | 0 | 0.0000 | 0.0875 | 0.0000 | 0.109 | 0.0000 | 0.113 |
| 0.1 | 10⁻⁶ | 0.0000 | 0.0883 | 0.0000 | 0.11 | 0.0000 | 0.113 |
| 0.1 | 10⁻⁵ | -0.0001 | 0.0883 | -0.0001 | 0.11 | -0.0001 | 0.113 |
| 0.1 | 0.0001 | -0.0011 | 0.0941 | -0.0009 | 0.114 | -0.0009 | 0.117 |
| 0.1 | 0.0003 | -0.0031 | 0.106 | -0.0026 | 0.123 | -0.0025 | 0.126 |
| 0.1 | 0.001 | -0.0089 | 0.137 | -0.0078 | 0.146 | -0.0076 | 0.147 |
| 0.1 | 0.01 | -0.0514 | 0.272 | -0.0498 | 0.258 | -0.0521 | 0.229 |
| 0.1 | 0.1 | -0.2551 | 0.556 | -0.2709 | 0.482 | -0.3091 | 0.399 |
| 0.1 | 0.5 | -0.7424 | 1.07 | -0.8138 | 0.95 | -0.9366 | 0.84 |

Largest slope dk/d(−s) between neighbouring points with k < 0.15: T = 0.02: 7.1 (L = 8), 5.3 (L = 16), 4 (L = 32); T = 0.03: 6 (L = 8), 5.2 (L = 16), 4.7 (L = 32); T = 0.05: 6.1 (L = 8), 7.7 (L = 16), 7.3 (L = 32); T = 0.1: 6.1 (L = 8), 5.8 (L = 16), 5.6 (L = 32).
The two starts give k within 21 % of each other for ψ ≥ 10⁻⁵ (median 1.3 %).

### E.3 Control (A), mean-field version: cusp rounded over the width w (§5.10)

For each T the maximum of the saddle point (§5.8) is followed as s changes, and its largest jump is bisected (`code/control_rounded.py`, `code/control_table.py`; `data/control_rounded_[abcd].json`):

| w | T | s | e = T(ψ/r₀+1) | T k/r₀, active side | T k/r₀, inactive side | |
|---|---|---|---|---|---|---|
| 0.02 | ∞ | 0.6789 | 0.0084 | 0.210 | 0.030 | jump |
| 0.04 | ∞ | 0.7384 | 0.0147 | 0.152 | 0.057 | jump |
| 0.06 | 1 | 0.9522 | 0.0128 | 0.194 | 0.042 | jump |
| 0.06 | 2 | 1.5684 | 0.0157 | 0.142 | 0.059 | jump |
| 0.06 | ∞ | 0.8004 | 0.0191 | 0.092 |  | no jump (steepest point) |
| 0.1 | 0.3 | 0.1773 | 0.0080 | 0.433 | 0.021 | jump |
| 0.1 | 0.4 | 0.3455 | 0.0106 | 0.244 | 0.031 | jump |
| 0.1 | 0.5 | 0.4992 | 0.0126 | 0.178 | 0.041 | jump |
| 0.1 | 0.6 | 0.6362 | 0.0141 | 0.141 | 0.050 | jump |
| 0.1 | 0.7 | 0.7584 | 0.0153 | 0.116 | 0.060 | jump |
| 0.1 | 0.8 | 0.8683 | 0.0162 | 0.084 | 0.079 | end point within the resolution |
| 0.1 | 0.9 | 0.9677 | 0.0170 | 0.084 |  | no jump (steepest point) |
| 0.1 | 1 | 1.0582 | 0.0176 | 0.084 |  | no jump (steepest point) |
| 0.1 | ∞ | 0.9217 | 0.0234 | 0.085 |  | no jump (steepest point) |
| 0.2 | 0.2 | 0.1037 | 0.0084 | 0.199 | 0.026 | jump |
| 0.2 | 0.25 | 0.2291 | 0.0107 | 0.091 | 0.043 | jump |
| 0.2 | 0.3 | 0.3471 | 0.0125 | 0.063 |  | no jump (steepest point) |
| 0.2 | 0.4 | 0.5499 | 0.0151 | 0.064 |  | no jump (steepest point) |
| 0.2 | 0.5 | 0.7201 | 0.0167 | 0.064 |  | no jump (steepest point) |

### E.4 Spatial correlations of the active phase at the transition (§5.5)

Event chain at e = 0, M = 1200 (L = 16) and 600 (L = 32; `code/corr_length.py`, `data/corr_length.json`). c_i = T(r_i/r₀−1) is the cost of site i. C(x,y) is its correlation coefficient at the displacement (x,y). The averages are over the guided population, i.e. over the final states of the biased histories. The mean is subtracted in each configuration, so independent sites give C = −1/(N−1). S(q)/S₀ is the structure factor divided by its value for independent sites, at wave vectors 2π/L·(1,0), (2,0), (3,0):

| T | L | C(1,0) | C(1,1) | C(2,0) | C(3,0) | C(4,0) | −1/(N−1) | S(q)/S₀ at the three smallest q along the axis |
|---|---|---|---|---|---|---|---|---|
| 0.2 | 16 | 0.037 | 0.040 | 0.026 | 0.008 | -0.001 | -0.004 | 2.07, 1.34, 1.07 |
| 0.2 | 32 | 0.044 | 0.049 | 0.034 | 0.015 | 0.009 | -0.001 | 2.73, 2.05, 1.57 |
| 0.3 | 16 | 0.015 | 0.019 | 0.010 | 0.000 | -0.003 | -0.004 | 1.44, 1.20, 1.04 |
| 0.3 | 32 | 0.019 | 0.023 | 0.015 | 0.006 | 0.002 | -0.001 | 1.84, 1.50, 1.29 |
| 1 | 16 | 0.003 | 0.007 | 0.002 | -0.003 | -0.005 | -0.004 | 1.19, 1.08, 1.03 |
| 1 | 32 | 0.006 | 0.008 | 0.002 | 0.003 | 0.001 | -0.001 | 1.17, 1.27, 1.15 |
| ∞ | 16 | 0.005 | 0.001 | -0.000 | -0.003 | -0.007 | -0.004 | 1.11, 1.08, 0.96 |
| ∞ | 32 | 0.005 | 0.005 | 0.005 | 0.002 | -0.001 | -0.001 | 1.00, 1.07, 1.13 |

### E.5 Populations and guide exponents of the runs at e = 0 (§5.1)

Population M, length of the runs in events per site (in brackets: for the starred exponent, or for the longest run if no exponent at this M has a star; the first third is dropped, for k also the last eighth) and guide exponents α of the runs from which the table of s*(T) is taken. The star marks the exponent whose values are quoted (rule of §5.1). "o": older runs, with the old proposals and without the adapted one-body part of the guide (`make_tables.py runs`).

| T | L = 6 | L = 8 | L = 12 | L = 16 | L = 20 | L = 24 | L = 32 | L = 48 | L = 64 |
|---|---|---|---|---|---|---|---|---|---|
| 0.15 |  | 4800 (24): 0.01* | 4800 (24): 0.01* | 4800 (20): 0.01, 0.02* |  | 4800 (16): 0.01* |  |  |  |
| 0.2 | 2400 (80) o: 0.03*, 0.06 | 4800 (24): 0.02, 0.03*, 0.05 | 4800 (24): 0.02*, 0.03, 0.05 | 4800 (20): 0.02, 0.03, 0.05* | 1200 (20) o: 0.03, 0.05* | 4800 (16): 0.02, 0.03*, 0.05 | 4800 (16): 0.02*, 0.03, 0.05 | 4800 (12): 0.05; 1200 (12): 0.02*, 0.03 | 600 (10): 0.02* |
| 0.3 | 2400 (80) o: 0.08*, 0.12 | 4800 (24): 0.07*, 0.10, 0.13 | 4800 (24): 0.07, 0.10, 0.13* | 4800 (20): 0.07, 0.10, 0.13* | 1200 (20) o: 0.10*, 0.15 | 4800 (16): 0.07, 0.10*, 0.13 | 4800 (16): 0.10*, 0.13; 1200 (16): 0.07 | 4800 (12): 0.10*; 1200 (16): 0.07, 0.13 | 1200 (12): 0.10*, 0.13 |
| 0.5 | 2400 (80) o: 0.20*, 0.26 | 4800 (30): 0.20, 0.25, 0.29* | 4800 (24): 0.20, 0.25, 0.29* | 4800 (20): 0.20*, 0.25, 0.29 | 1200 (20) o: 0.20*, 0.25 | 4800 (16): 0.20, 0.25*, 0.29 | 4800 (16): 0.25*, 0.29; 1200 (16): 0.20 | 4800 (12): 0.25*; 1200 (16): 0.20, 0.29 |  |
| 0.7 |  | 4800 (24): 0.27*, 0.32 | 4800 (24): 0.27*, 0.32 | 4800 (20): 0.27*, 0.32 |  | 4800 (16): 0.27, 0.32* | 4800 (16): 0.32*; 1200 (16): 0.27, 0.37 | 1200 (16): 0.27, 0.32* |  |
| 1 | 2400 (80) o: 0.32*, 0.40 | 4800 (30): 0.36, 0.40* | 4800 (24): 0.36*, 0.40 | 4800 (20): 0.36*, 0.40 | 1200 (20) o: 0.35, 0.40* | 4800 (16): 0.36, 0.40* | 19200 (12): 0.40*; 4800 (16): 0.36, 0.44 | 4800 (12): 0.36, 0.40* |  |
| 1.3 |  | 4800 (24): 0.42* | 4800 (24): 0.42* | 4800 (20): 0.42* |  | 4800 (16): 0.42* | 1200 (16): 0.38, 0.42*, 0.46 |  |  |
| 1.6 |  | 4800 (24): 0.44* | 4800 (24): 0.44* | 4800 (20): 0.44* |  | 4800 (16): 0.44* | 1200 (16): 0.40, 0.44*, 0.48 |  |  |
| 2 | 2400 (80) o: 0.42*, 0.50 | 4800 (30): 0.46*, 0.50 | 4800 (24): 0.46*, 0.50 | 4800 (20): 0.46*, 0.50 | 1200 (20) o: 0.45*, 0.50 | 4800 (16): 0.46*, 0.50 | 4800 (16): 0.46, 0.50*; 1200 (16): 0.54 | 4800 (12): 0.46, 0.50*; 1200 (12): 0.54 |  |
| 3 |  | 4800 (24): 0.50* | 4800 (24): 0.50* | 4800 (20): 0.50* |  | 4800 (16): 0.50* | 1200 (16): 0.46, 0.50*, 0.54 |  |  |
| 5 | 4800 (40): 0.50, 0.54* | 4800 (30): 0.50, 0.54* | 4800 (24): 0.50*, 0.54 | 4800 (20): 0.50*, 0.54 | 1200 (20) o: 0.50, 0.55* | 4800 (16): 0.50, 0.54* | 4800 (16): 0.50, 0.54*; 1200 (16): 0.58 | 4800 (12): 0.54*; 1200 (12): 0.58 |  |
| 10 |  | 4800 (24): 0.55* | 4800 (24): 0.55* | 4800 (20): 0.55* |  | 4800 (16): 0.55* | 1200 (16): 0.51*, 0.55, 0.59 |  |  |
| ∞ | 2400 (80) o: 0.50*, 0.58 | 4800 (30): 0.54, 0.57* | 4800 (24): 0.54, 0.57* | 4800 (20): 0.54, 0.57* | 1200 (20) o: 0.55, 0.60* | 4800 (16): 0.54*, 0.57 | 19200 (12): 0.57*; 4800 (16): 0.54, 0.58, 0.62; 1200 (16): 0.60 | 4800 (12): 0.54, 0.57*; 1200 (12): 0.60 |  |

*Dependence on the guide exponent at the largest sizes* (new runs, every exponent with its largest population; `make_tables.py gscan`). Each entry: α (M): log ρ̃, T k/r₀; the star marks the value used.

| T | L = 32 | L = 48 |
|---|---|---|
| 0.2 | 0.02* (4800): 1.6370(1), 6.02; 0.03 (4800): 1.6370(1), 6.02; 0.05 (4800): 1.6369(1), 5.63 | 0.02* (1200): 1.6369(1), 6.02; 0.03 (1200): 1.6369(1), 6.07; 0.05 (4800): 1.6359(2), 4.93 |
| 0.3 | 0.07 (1200): 1.3203(2), 1.62; 0.10* (4800): 1.3208(1), 1.57; 0.13 (4800): 1.3200(2), 1.45 | 0.07 (1200): 1.3196(1), 1.78; 0.10* (4800): 1.3206(1), 1.61; 0.13 (1200): 1.3176(4), 1.27 |
| 0.5 | 0.20 (1200): 1.0498(10), 0.731; 0.25* (4800): 1.0524(2), 0.632; 0.29 (4800): 1.0505(4), 0.596 | 0.20 (1200): 1.0409(16), 0.854; 0.25* (4800): 1.0521(1), 0.638; 0.29 (1200): 1.0399(9), 0.496 |
| 0.7 | 0.27 (1200): 0.9366(5), 0.527; 0.32* (4800): 0.9390(3), 0.48; 0.37 (1200): 0.9306(13), 0.397 | 0.27 (1200): 0.9328(7), 0.566; 0.32* (1200): 0.9373(4), 0.482 |
| 1 | 0.36 (4800): 0.8558(2), 0.397; 0.40* (19200): 0.8564(2), 0.388; 0.44 (4800): 0.8542(8), 0.335 | 0.36 (4800): 0.8548(6), 0.419; 0.40* (4800): 0.8554(5), 0.381 |
| 1.3 | 0.38 (1200): 0.8080(9), 0.409; 0.42* (1200): 0.8123(6), 0.349; 0.46 (1200): 0.8116(6), 0.319 |  |
| 1.6 | 0.40 (1200): 0.7816(6), 0.372; 0.44* (1200): 0.7858(9), 0.339; 0.48 (1200): 0.7848(7), 0.298 |  |
| 2 | 0.46 (4800): 0.7644(4), 0.3; 0.50* (4800): 0.7649(5), 0.296; 0.54 (1200): 0.7520(19), 0.231 | 0.46 (4800): 0.7610(7), 0.324; 0.50* (4800): 0.7619(5), 0.287; 0.54 (1200): 0.7239(55), 0.189 |
| 3 | 0.46 (1200): 0.7300(6), 0.324; 0.50* (1200): 0.7341(7), 0.279; 0.54 (1200): 0.7322(7), 0.246 |  |
| 5 | 0.50 (4800): 0.7109(7), 0.28; 0.54* (4800): 0.7122(4), 0.261; 0.58 (1200): 0.7019(23), 0.202 | 0.54* (4800): 0.7099(4), 0.259; 0.58 (1200): 0.6948(23), 0.196 |
| 10 | 0.51* (1200): 0.6943(11), 0.265; 0.55 (1200): 0.6942(5), 0.256; 0.59 (1200): 0.6877(12), 0.2 |  |
| ∞ | 0.54 (4800): 0.6779(5), 0.253; 0.57* (19200): 0.6802(6), 0.237; 0.58 (4800): 0.6795(4), 0.237; 0.60 (1200): 0.6753(6), 0.208; 0.62 (4800): 0.6753(10), 0.201 | 0.54 (4800): 0.6744(6), 0.262; 0.57* (4800): 0.6772(7), 0.244; 0.60 (1200): 0.6696(13), 0.193 |

### E.6 The model itself with strong guides (§5.10)

Event chain at e = 0 with guide exponents up to α = 0.55, M = 800, 20 events per site (`CTL=none CTL_START=both control_lattice.py run`, `data/control_lattice_strong.json`). Each cell: log ρ̃, T k/r₀ from an active start / from a quiet start (random stresses of size 0.03). The first entry of each row is close to the guide exponent used in §5.1.

| T | L | α = 0.05 | α = 0.15 | α = 0.20 | α = 0.30 | α = 0.35 | α = 0.40 | α = 0.45 | α = 0.50 | α = 0.55 |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.2 | 8 | 1.639, 5.260 / 1.639, 5.481 |  | 1.457, 1.112 / 1.428, 0.932 |  | 0.916, 0.164 / 0.879, 0.147 |  |  | 0.658, 0.024 / 0.646, 0.021 | 0.616, 0.004 / 0.599, 0.001 |
| 0.2 | 12 | 1.638, 5.566 / 1.638, 5.913 |  | 1.238, 0.566 / 1.205, 0.450 |  | 0.806, 0.105 / 0.825, 0.116 |  |  | 0.601, 0.011 / 0.597, 0.010 | 0.575, 0.003 / 0.573, 0.001 |
| 0.2 | 16 | 1.637, 5.819 / 1.637, 5.452 |  | 1.141, 0.378 / 1.142, 0.381 |  | 0.785, 0.097 / 0.788, 0.103 |  |  | 0.586, 0.009 / 0.582, 0.007 | 0.565, 0.002 / 0.562, 0.001 |
| 0.3 | 8 |  | 1.328, 1.511 / 1.325, 1.532 |  | 1.253, 0.630 / 1.255, 0.759 |  | 0.903, 0.190 / 0.899, 0.221 |  | 0.683, 0.042 / 0.686, 0.046 | 0.621, 0.009 / 0.603, 0.001 |
| 0.3 | 12 |  | 1.321, 1.429 / 1.321, 1.429 |  | 1.090, 0.367 / 1.077, 0.324 |  | 0.805, 0.127 / 0.784, 0.110 |  | 0.622, 0.022 / 0.627, 0.029 | 0.581, 0.003 / 0.571, 0.000 |
| 0.3 | 16 |  | 1.320, 1.480 / 1.319, 1.396 |  | 1.003, 0.272 / 0.973, 0.248 |  | 0.752, 0.105 / 0.740, 0.087 |  | 0.596, 0.014 / 0.589, 0.015 | 0.568, 0.003 / 0.558, 0.001 |
| 0.5 | 8 |  |  |  | 1.060, 0.617 / 1.058, 0.610 |  | 1.041, 0.497 / 1.040, 0.489 |  | 0.789, 0.149 / 0.798, 0.134 | 0.625, 0.025 / 0.592, 0.000 |
| 0.5 | 12 |  |  |  | 1.056, 0.594 / 1.053, 0.641 |  | 0.991, 0.353 / 0.992, 0.330 |  | 0.712, 0.097 / 0.630, 0.036 | 0.586, 0.013 / 0.572, 0.004 |
| 0.5 | 16 |  |  |  | 1.051, 0.551 / 1.051, 0.600 |  | 0.932, 0.252 / 0.917, 0.247 |  | 0.623, 0.036 / 0.591, 0.018 | 0.590, 0.018 / 0.559, 0.002 |
| 1 | 8 |  |  |  |  |  | 0.867, 0.353 / 0.864, 0.379 | 0.864, 0.376 / 0.865, 0.379 | 0.860, 0.305 / 0.859, 0.319 | 0.860, 0.317 / 0.828, 0.262 |
| 1 | 12 |  |  |  |  |  | 0.859, 0.394 / 0.860, 0.382 | 0.859, 0.362 / 0.859, 0.368 | 0.852, 0.315 / 0.812, 0.212 | 0.700, 0.109 / 0.577, 0.005 |
| 1 | 16 |  |  |  |  |  | 0.858, 0.374 / 0.859, 0.373 | 0.857, 0.360 / 0.855, 0.342 | 0.828, 0.251 / 0.703, 0.110 | 0.638, 0.060 / 0.559, 0.001 |
| 1.6 | 8 |  |  |  |  |  |  | 0.797, 0.305 / 0.797, 0.297 | 0.795, 0.299 / 0.795, 0.298 | 0.794, 0.308 / 0.796, 0.326 |
| 1.6 | 12 |  |  |  |  |  |  | 0.789, 0.315 / 0.791, 0.331 | 0.790, 0.287 / 0.784, 0.278 | 0.780, 0.258 / 0.579, 0.014 |
| 1.6 | 16 |  |  |  |  |  |  | 0.788, 0.326 / 0.788, 0.317 | 0.786, 0.307 / 0.751, 0.182 | 0.773, 0.229 / 0.558, 0.001 |

### E.7 Tensorial model: guide, start and population of the runs at e = 0 (§6.3)

*Soft modes.* A Fourier component of the stress with the eigenvalue −λ of 𝒢 relaxes at the rate λ/2 per event and site. In the scalar model the average over the orientation gives all components nearly the same rate (0.82–0.96 at L = 32). Here 12–25 % of the non-zero modes have λ < 0.2 (L = 8 to 32), so they need more than 10 events per site, and λ goes down to 0.003 at L = 12 and 0.0002 at L = 24 (λ ∝ q⁴). The factor Φ^{−α₂N/2} weights the modes with 1/λ. For a cost that is quadratic in the stress this is the right weight for every λ, because the noise in a mode is ∝ λ² and its relaxation rate ∝ λ. Without this factor the selection has to keep the soft modes small, and for this the population is too small. Effect of the factors at L = 12, M = 1200, 60–90 events per site (`make_tables.py tguide`, `data/tensor_guide_test.json`):

| T | factors of the guide | (α₁, α₂): log ρ̃, T k(s*⁻)/r₀ |
|---|---|---|
| ∞ | cost X only | (0.45, 0.00) 0.6562(30), 0.360; (0.35, 0.00) 0.6589(20), 0.374 |
| ∞ | complete (cost, elastic energy, one-body part) | (0.45, 0.10, 4) 0.6787(32), 0.238; (0.35, 0.10, 4) 0.6939(15), 0.256; (0.35, 0.10, 2) 0.6926(20), 0.264; (0.35, 0.10, 8) 0.6793(20), 0.228; (0.35, 0.25, 2) 0.6923(14), 0.274; (0.35, 0.25, 1) 0.6919(28), 0.286; (0.35, 0.25, 4) 0.6834(28), 0.242; (0.35, 0.40) 0.6901(10), 0.275; (0.35, 0.40, 1) 0.6859(26), 0.241; (0.30, 0.50) 0.6894(25), 0.268; (0.30, 0.60) 0.6842(16), 0.257; (0.25, 0.25, 2) 0.6913(35), 0.280; (0.25, 0.25, 4) 0.6889(19), 0.262; (0.25, 0.50) 0.6921(10), 0.278; (0.20, 0.40, 2) 0.6917(30), 0.262; (0.20, 0.40) 0.6634(56), 0.339; (0.15, 0.60) 0.6884(21), 0.269 |
| 1 | cost X only | (0.32, 0.00) 0.8820(21), 0.463; (0.24, 0.00) 0.8908(24), 0.470 |
| 1 | complete (cost, elastic energy, one-body part) | (0.27, 0.30) 0.8927(14), 0.395; (0.25, 0.40) 0.8882(23), 0.364; (0.25, 0.50) 0.8805(20), 0.335; (0.20, 0.40) 0.8914(24), 0.377; (0.15, 0.30) 0.8800(31), 0.441; (0.13, 0.50) 0.8886(24), 0.396 |
| 0.3 | cost X only | (0.07, 0.00) 1.3663(6), 1.130 |
| 0.3 | complete (cost, elastic energy, one-body part) | (0.06, 0.10) 1.3685(7), 1.077; (0.05, 0.15) 1.3679(6), 1.062; (0.05, 0.20) 1.3665(6), 1.025; (0.03, 0.15) 1.3681(4), 1.142; (0.00, 0.10) 1.3676(4), 1.080; (0.00, 0.20) 1.3686(6), 1.100 |

Compared with the complete guide at the same M, with the cost alone log ρ̃ is too low by 0.035 (T = ∞) and by 0.002 (T = 1 and 0.3), and k is too large by about 35, 20 and 5 %. Compared with the final values of §6.3 (simple guide, L = 12) log ρ̃ is too low by 0.05 and 0.017, and k too large by about 26 and 12 %, at T = ∞ and 1. With all factors the exponents matter little, unless they are extreme. (The one-body part was fitted together with the factor Φ^{−α₂N/2}. Without this factor, at T ≥ 1, it lets the population run away to high stress, so this combination is not listed.)

*Why the factor with β.* For an ideal guide the guided dynamics alone, without selection, already has the distribution of the biased ensemble. We tested this: first 12–20 events per site with selection, then 24 events per site without (`code/guide_drift.py`, `data/guide_drift.json`, T = ∞, mean log-weight per event in blocks of 2 events per site).

| L | M | (α₁, α₂, β) | mean log-weight per event | Φ/N at the start and at the end |
|---|---|---|---|---|
| 12 | 1200 | (0.35, 0.40, 0) | 0.60, 0.59, 0.58, 0.56, 0.55, 0.53, 0.50, 0.48, 0.45, 0.42, 0.39, 0.37 | 0.17, 0.37 |
| 12 | 1200 | (0.35, 0.25, 2) | 0.60, 0.60, 0.60, 0.59, 0.60, 0.60, 0.60, 0.60, 0.60, 0.60, 0.60, 0.60 | 0.22, 0.22 |
| 24 | 300 | (0.35, 0.40, 0) | 0.61, 0.60, 0.59, 0.59, 0.57, 0.56, 0.54, 0.52, 0.49, 0.46, 0.43, 0.38 | 0.18, 0.40 |
| 24 | 300 | (0.35, 0.25, 2) | 0.61, 0.61, 0.60, 0.60, 0.60, 0.60, 0.60, 0.60, 0.60, 0.60, 0.60, 0.60 | 0.18, 0.23 |

With β = 0 the walkers drift to higher and higher stress, so the selection has to hold the population in the state. At large N/M this fails ("lost" in the table below). With β = 2 the distribution is stationary without selection. The results do not depend on this factor: at equal M the best guides with and without it give the same m within 0.005 and the same k within 7 % (11 % at T = 1, L = 8, M = 38400).

*Three warnings.* First, a comparison of populations alone does not show such an error: with the guide X^{−αN} at L = 32 four times as many walkers raise log ρ̃ by 0.002, 0.003, 0.006 and 0.010 at T = 0.3, 0.5, 1 and 2, which is less than what is missing (`make_tables.py tguide32`). We therefore compare guides as well as populations. Second, a guide that is good at one size and population can be too strong at a larger size: the one-body part was tested here at L = 12 with M = 1200 only, and it spoiled the results at T ≥ 0.5 by up to 0.01 in log ρ̃ and 15 % in k (§6.3, "Correction"). Third, short runs look better than they are: with the incomplete guide the first 10–20 events per site give log ρ̃ ≈ 0.71 at T = ∞, above the stationary value, because the soft modes are not yet excited. (In the scalar model runs of 48 events per site show no such drift, §5.1.)

*Modes that do not relax within a run* have λ < 0.04 or so. In the stationary state the variance of a mode is ∝ λ, so together they carry only 0.1 % of the stress variance. We tested their influence with starts in which every mode, also the softest, has its stationary relative amplitude (Gaussian stresses with covariance ∝ −𝒢; `make_tables.py tstart`):

| T | L | M | guide (α₁, α₂) | unbiased state, rescaled (runs): log ρ̃, T k/r₀ | all modes with stationary amplitude (runs): log ρ̃, T k/r₀ |
|---|---|---|---|---|---|
| ∞ | 12 | 1200 | (0.35, 0.40) | 0.6899(14), 0.273 (3) | 0.6891(17), 0.281 (3) |
| ∞ | 12 | 1200 | (0.25, 0.50) | 0.6920(12), 0.281 (3) | 0.6923(16), 0.273 (2) |
| ∞ | 16 | 2400 | (0.35, 0.40) | 0.6853(20), 0.273 (1) | 0.6794(18), 0.290 (1) |
| ∞ | 24 | 2400 | (0.35, 0.40) | 0.6800(13), 0.266 (1) | 0.6785(21), 0.273 (1) |
| 2 | 24 | 2400 | (0.30, 0.35) | 0.7784(17), 0.313 (1) | 0.7773(13), 0.323 (1) |
| 1 | 12 | 1200 | (0.27, 0.30) | 0.8929(17), 0.398 (1) | 0.8925(22), 0.393 (1) |
| 1 | 16 | 2400 | (0.27, 0.30) | 0.8890(21), 0.379 (1) | 0.8879(14), 0.383 (1) |
| 1 | 24 | 2400 | (0.27, 0.30) | 0.8776(14), 0.355 (1) | 0.8785(16), 0.371 (1) |

The two kinds of starts agree within the errors, so these modes do not matter at this accuracy.

*Exact test.* At e = T (ψ = 0) the exact result is s = 0 and k = k(0) for every guide. All nine runs with guides of moderate strength (L = 6, 30 events per site, `stored_tables.py unit`, `data/tensor_unit_test.json`):

| T | M | (α₁, α₂) | factor of the one-body part | s | k/k(0) |
|---|---|---|---|---|---|
| 0.5 | 2000 | (0.05, 0.07) | 0.35 | -0.0004(6) | 0.994 |
| 1 | 2000 | (0.00, 0.08) | 0 | -0.0002(1) | 1.001 |
| 1 | 2000 | (0.05, 0.06) | 0.2 | -0.0003(3) | 1.001 |
| 2 | 2000 | (0.06, 0.07) | 0.2 | -0.0009(3) | 0.999 |
| 1 | 2000 | (0.00, 0.00) | 0.1 | 0.0002(2) | 0.999 |
| 1 | 2000 | (0.00, 0.00) | 0.2 | -0.0009(8) | 1.001 |
| 1 | 500 | (0.00, 0.00) | 0.3 | -0.0038(28) | 1.022 |
| 1 | 2000 | (0.00, 0.00) | 0.3 | -0.0045(12) | 1.038 |
| 1 | 6000 | (0.00, 0.00) | 0.3 | 0.0000(10) | 1.007 |

Eight of them agree with the exact values within 2.8 standard errors. The exception, a one-body part of 0.3 without the other factors, gives s = −0.0045(12) and a k that is 4 % too large with M = 2000, but 0.0000(10) and 0.7 % with M = 6000. So this is the finite population, not an error of the program.

*All populations* (`make_tables.py tpop`). The guide is given as (α₁, α₂) or (α₁, α₂, β). m is the usual estimate of log ρ̃, its error 1.5 times the block error; "lost": the population left the state and ran away to high stresses. D/2 is the correction of §4.2. The last column is m+D/2. Both are means over the guides that count in §6.3: those that were used with the largest population at two or more sizes L ≥ 8 and are not more than 0.015 below the best. For the largest M the last column is the value in the tables of §6.3 for the complete guide.

| T | L | M | guide (α₁, α₂[, β]) m, T k/r₀ | D/2 | m+D/2 |
|---|---|---|---|---|---|
| 0.2 | 12 | 1200 | (0.02, 0.15) 1.6616(4), 2.43; (0.02, 0.10) 1.6620(3), 2.64; (0.02, 0.05) 1.6621(2), 2.53; (0.00, 0.15) 1.6624(3), 2.49; (0.00, 0.10) 1.6624(2), 2.52; (0.00, 0.05) 1.6623(2), 2.55 | 0.0001 | 1.6623(2) |
| 0.2 | 12 | 4800 | (0.02, 0.05) 1.6624(1), 2.39; (0.00, 0.10) 1.6623(1), 2.52 | 0.0000 | 1.6624(1) |
| 0.2 | 16 | 600 | (0.02, 0.05) 1.6626(3), 2.5; (0.00, 0.10) 1.6621(2), 2.68 | 0.0001 | 1.6625(3) |
| 0.2 | 16 | 2400 | (0.02, 0.05) 1.6625(1), 2.68; (0.00, 0.10) 1.6625(1), 2.51 | 0.0000 | 1.6625(1) |
| 0.2 | 24 | 600 | (0.02, 0.05) 1.6622(2), 2.6; (0.00, 0.10) 1.6622(1), 2.58 | 0.0001 | 1.6623(2) |
| 0.2 | 24 | 2400 | (0.02, 0.05) 1.6624(2), 2.63; (0.00, 0.10) 1.6626(1), 2.52; (0.00, 0.03) 1.6626(2), 2.56 | 0.0002 | 1.6627(2) |
| 0.3 | 12 | 1200 | (0.06, 0.10) 1.3685(7), 1.08; (0.05, 0.20) 1.3665(6), 1.02; (0.05, 0.15) 1.3679(6), 1.06; (0.03, 0.15) 1.3681(4), 1.14; (0.00, 0.20) 1.3686(6), 1.1; (0.00, 0.10) 1.3676(4), 1.08 | 0.0010 | 1.3696(11) |
| 0.3 | 12 | 4800 | (0.06, 0.10) 1.3684(3), 1.12; (0.00, 0.20) 1.3678(3), 1.07 | 0.0001 | 1.3682(3) |
| 0.3 | 16 | 600 | (0.06, 0.10) 1.3664(4), 1.11; (0.00, 0.20) 1.3671(10), 1.13 | 0.0011 | 1.3679(13) |
| 0.3 | 16 | 2400 | (0.06, 0.10) 1.3681(5), 1.05; (0.00, 0.20) 1.3679(12), 1.07 | 0.0013 | 1.3693(14) |
| 0.3 | 24 | 600 | (0.06, 0.10) 1.3660(6), 1.06; (0.00, 0.20) 1.3632(5), 1.17 | 0.0014 | 1.3660(18) |
| 0.3 | 24 | 2400 | (0.06, 0.10) 1.3680(9), 1.07; (0.04, 0.05) 1.3686(5), 1.1; (0.00, 0.20) 1.3661(5), 1.14; (0.00, 0.10) 1.3653(6), 1.21 | 0.0027 | 1.3698(28) |
| 0.5 | 12 | 1200 | (0.15, 0.20) 1.1055(10), 0.566; (0.14, 0.40) 1.0979(16), 0.562; (0.14, 0.30) 1.1023(12), 0.563; (0.10, 0.30) 1.1025(10), 0.589; (0.07, 0.20) 1.1037(13), 0.633; (0.05, 0.40) 1.1023(14), 0.606 | 0.0029 | 1.1084(31) |
| 0.5 | 12 | 4800 | (0.15, 0.20) 1.1064(11), 0.587; (0.10, 0.25) 1.1078(9), 0.597; (0.15, 0.12, 0.45) 1.1067(14), 0.579 | 0.0020 | 1.1090(22) |
| 0.5 | 16 | 600 | (0.15, 0.20) 1.1007(14), 0.584; (0.10, 0.25) 1.0999(13), 0.629 | 0.0021 | 1.1024(24) |
| 0.5 | 16 | 2400 | (0.15, 0.20) 1.1049(12), 0.594; (0.10, 0.25) 1.1047(6), 0.61; (0.15, 0.12, 0.45) 1.1035(12), 0.593 | 0.0027 | 1.1070(28) |
| 0.5 | 16 | 9600 | (0.15, 0.12, 0.45) 1.1056(9), 0.571 | 0.0024 | 1.1081(26) |
| 0.5 | 24 | 600 | (0.15, 0.20) 1.0937(10), 0.556; (0.10, 0.25) 1.0951(10), 0.635 | 0.0036 | 1.0980(37) |
| 0.5 | 24 | 2400 | (0.15, 0.20) 1.0991(12), 0.568; (0.10, 0.25) 1.1005(10), 0.601; (0.15, 0.12, 0.45) 1.0993(11), 0.573; (0.10, 0.10, 0.3) 1.0987(8), 0.636 | 0.0029 | 1.1026(30) |
| 1 | 8 | 4800 | (0.27, 0.30) 0.9013(17), 0.399; (0.20, 0.40) 0.9006(21), 0.394; (0.27, 0.18, 1) 0.9021(21), 0.392 | 0.0024 | 0.9041(27) |
| 1 | 8 | 38400 | (0.27, 0.30) 0.9045(26), 0.373; (0.27, 0.18, 1) 0.9046(18), 0.413 | 0.0017 | 0.9063(23) |
| 1 | 12 | 1200 | (0.27, 0.30) 0.8927(14), 0.395; (0.25, 0.50) 0.8805(20), 0.335; (0.25, 0.40) 0.8882(23), 0.364; (0.20, 0.40) 0.8914(24), 0.377; (0.15, 0.30) 0.8800(31), 0.441; (0.13, 0.50) 0.8886(24), 0.396 | 0.0082 | 0.9009(83) |
| 1 | 12 | 4800 | (0.27, 0.30) 0.8957(14), 0.375; (0.20, 0.40) 0.8952(14), 0.383; (0.27, 0.18, 1) 0.8965(14), 0.389; (0.27, 0.08, 1.8) 0.8950(11), 0.396 | 0.0030 | 0.8991(32) |
| 1 | 12 | 19200 | (0.27, 0.30) 0.9012(18), 0.383; (0.27, 0.18, 1) 0.8998(14), 0.388 | 0.0029 | 0.9034(32) |
| 1 | 16 | 600 | (0.27, 0.30) 0.8826(28), 0.374; (0.20, 0.40) 0.8817(24), 0.397 | 0.0087 | 0.8913(92) |
| 1 | 16 | 2400 | (0.27, 0.30) 0.8884(13), 0.381; (0.20, 0.40) 0.8862(21), 0.407; (0.27, 0.18, 1) 0.8896(19), 0.368 | 0.0094 | 0.8982(94) |
| 1 | 16 | 9600 | (0.27, 0.30) 0.8945(17), 0.387; (0.27, 0.18, 1) 0.8942(14), 0.378 | 0.0056 | 0.9000(57) |
| 1 | 24 | 600 | (0.27, 0.30) 0.8703(22), 0.357; (0.20, 0.40) lost | 0.0238 | 0.8942(239) |
| 1 | 24 | 2400 | (0.27, 0.30) 0.8780(11), 0.363; (0.20, 0.40) 0.8738(24), 0.411; (0.27, 0.18, 1) 0.8782(16), 0.36; (0.27, 0.08, 1.8) 0.8771(18), 0.358 | 0.0099 | 0.8880(100) |
| 2 | 8 | 4800 | (0.30, 0.35) 0.8002(26), 0.314; (0.22, 0.45) 0.8007(36), 0.346; (0.30, 0.21, 1.45) 0.7976(18), 0.322 | 0.0031 | 0.8020(36) |
| 2 | 8 | 38400 | (0.30, 0.35) 0.8041(19), 0.321; (0.30, 0.21, 1.45) 0.8020(14), 0.325 | 0.0017 | 0.8047(22) |
| 2 | 12 | 1200 | (0.30, 0.35) 0.7913(23), 0.319; (0.27, 0.55) 0.7762(31), 0.288; (0.27, 0.45) 0.7879(21), 0.311; (0.22, 0.45) 0.7892(15), 0.317; (0.17, 0.35) 0.7851(49), 0.351; (0.15, 0.55) 0.7843(23), 0.33 | 0.0039 | 0.7952(45) |
| 2 | 12 | 4800 | (0.30, 0.35) 0.7941(10), 0.322; (0.22, 0.45) 0.7928(15), 0.33; (0.30, 0.21, 1.45) 0.7942(18), 0.326 | 0.0021 | 0.7963(24) |
| 2 | 12 | 19200 | (0.30, 0.35) 0.8009(19), 0.321 | 0.0023 | 0.8032(30) |
| 2 | 16 | 600 | (0.30, 0.35) 0.7797(14), 0.312; (0.22, 0.45) 0.7743(29), 0.348 | 0.0103 | 0.7901(104) |
| 2 | 16 | 2400 | (0.30, 0.35) 0.7870(20), 0.321; (0.22, 0.45) 0.7849(23), 0.336; (0.30, 0.21, 1.45) 0.7854(18), 0.304 | 0.0085 | 0.7946(86) |
| 2 | 16 | 9600 | (0.30, 0.35) 0.7934(17), 0.312; (0.30, 0.21, 1.45) 0.7925(16), 0.308 | 0.0042 | 0.7971(44) |
| 2 | 24 | 600 | (0.30, 0.35) 0.7684(18), 0.312; (0.22, 0.45) 0.7622(28), 0.351 | 0.0055 | 0.7739(58) |
| 2 | 24 | 2400 | (0.30, 0.35) 0.7779(11), 0.318; (0.22, 0.45) 0.7645(29), 0.364; (0.30, 0.21, 1.45) 0.7734(10), 0.304 | 0.0078 | 0.7842(80) |
| ∞ | 8 | 4800 | (0.35, 0.40) 0.7019(19), 0.267; (0.25, 0.50) 0.7032(29), 0.266; (0.25, 0.30) 0.6970(29), 0.283; (0.35, 0.25, 2) 0.7031(30), 0.271 | 0.0067 | 0.7089(69) |
| ∞ | 8 | 19200 | (0.35, 0.40) 0.7041(20), 0.26; (0.25, 0.30) 0.7048(30), 0.278; (0.35, 0.25, 2) 0.7050(21), 0.271 | 0.0034 | 0.7080(37) |
| ∞ | 8 | 38400 | (0.35, 0.40) 0.7059(17), 0.28; (0.35, 0.25, 2) 0.7066(19), 0.269 | 0.0018 | 0.7081(22) |
| ∞ | 12 | 1200 | (0.35, 0.40) 0.6895(10), 0.277; (0.30, 0.60) 0.6842(16), 0.257; (0.30, 0.50) 0.6894(25), 0.268; (0.25, 0.50) 0.6921(10), 0.278; (0.20, 0.40) 0.6634(56), 0.339; (0.15, 0.60) 0.6884(21), 0.269 | 0.0130 | 0.7025(130) |
| ∞ | 12 | 4800 | (0.35, 0.40) 0.6950(28), 0.272; (0.25, 0.50) 0.6964(23), 0.267; (0.35, 0.25, 2) 0.6979(16), 0.263; (0.35, 0.10, 4) 0.6959(26), 0.256 | 0.0077 | 0.7042(79) |
| ∞ | 12 | 19200 | (0.35, 0.40) 0.7006(19), 0.265; (0.35, 0.25, 2) 0.7019(20), 0.261 | 0.0045 | 0.7058(48) |
| ∞ | 16 | 600 | (0.35, 0.40) 0.6812(24), 0.265; (0.25, 0.50) 0.6857(23), 0.284 | 0.0134 | 0.6946(136) |
| ∞ | 16 | 2400 | (0.35, 0.40) 0.6823(14), 0.281; (0.25, 0.50) 0.6767(27), 0.304; (0.35, 0.25, 2) 0.6873(19), 0.262 | 0.0088 | 0.6928(91) |
| ∞ | 16 | 9600 | (0.35, 0.40) 0.6922(12), 0.271; (0.35, 0.25, 2) 0.6920(16), 0.257 | 0.0059 | 0.6980(60) |
| ∞ | 24 | 600 | (0.35, 0.40) 0.6711(24), 0.262; (0.25, 0.50) lost; (0.35, 0.25, 2) 0.6687(23), 0.264 | 0.0249 | 0.6948(250) |
| ∞ | 24 | 2400 | (0.35, 0.40) 0.6793(13), 0.269; (0.25, 0.50) 0.6752(32), 0.285; (0.35, 0.25, 2) 0.6744(22), 0.26; (0.35, 0.10, 4) 0.6738(20), 0.254 | 0.0183 | 0.6960(185) |

*Runs with the simple guide* X^{−α₁N}Φ^{−α₂N/2} (`make_tables.py tsimpleruns`; log ρ̃ with the correction D/2, error: statistical and D/2; see the correction in §6.3):

| T | L | (α₁, α₂), M: log ρ̃, T k(s*⁻)/r₀; our program | the same, separately written program |
|---|---|---|---|
| 0.5 | 8 | (0.07, 0.29), 19200: 1.1082(4), 0.622 |  |
| 0.5 | 12 | (0.07, 0.29), 9600: 1.1091(7), 0.627 | (0.07, 0.29), 32000: 1.1105(10), 0.622 |
| 0.5 | 16 | (0.07, 0.29), 4800: 1.1097(19), 0.634 | (0.07, 0.29), 12000: 1.1105(16), 0.645 |
| 1 | 8 | (0.18, 0.42), 19200: 0.9056(5), 0.424 |  |
| 1 | 12 | (0.18, 0.42), 9600: 0.9055(14), 0.428; (0.18, 0.42), 9600: 0.9104(18), 0.429; (0.25, 0.25), 9600: 0.9065(13), 0.422 | (0.14, 0.54), 32000: 0.9077(5), 0.424; (0.14, 0.54), 64000: 0.9086(15), 0.419; (0.18, 0.42), 8000: 0.9065(12), 0.417; (0.18, 0.42), 32000: 0.9068(7), 0.438; (0.18, 0.42), 64000: 0.9082(8), 0.416; (0.25, 0.25), 8000: 0.9025(7), 0.447; (0.25, 0.25), 32000: 0.9099(48), 0.436 |
| 1 | 16 | (0.18, 0.42), 4800: 0.9089(50), 0.450 | (0.14, 0.54), 24000: 0.9075(25), 0.426; (0.18, 0.42), 3000: 0.9031(25), 0.455; (0.18, 0.42), 12000: 0.9051(8), 0.436; (0.18, 0.42), 24000: 0.9046(12), 0.433; (0.25, 0.25), 3000: 0.8950(17), 0.468; (0.25, 0.25), 12000: 0.8984(7), 0.446 |
| 1 | 24 | (0.18, 0.42), 1200: 0.9028(80), 0.462 | (0.14, 0.54), 3000: 0.8973(8), 0.474; (0.18, 0.42), 3000: 0.8980(17), 0.479 |
| 2 | 8 | (0.23, 0.52), 19200: 0.8051(13), 0.352 |  |
| 2 | 12 | (0.23, 0.52), 9600: 0.8077(29), 0.352 |  |
| 2 | 16 | (0.23, 0.52), 4800: 0.8026(12), 0.365 |  |
| ∞ | 8 | (0.28, 0.62), 19200: 0.7080(23), 0.299 |  |
| ∞ | 12 | (0.28, 0.62), 9600: 0.7037(10), 0.306 | (0.24, 0.80), 64000: 0.7087(8), 0.297; (0.28, 0.62), 32000: 0.7085(26), 0.300; (0.28, 0.62), 64000: 0.7060(12), 0.300; (0.35, 0.45), 8000: 0.6952(30), 0.335; (0.35, 0.45), 32000: 0.7052(19), 0.307 |
| ∞ | 16 | (0.28, 0.62), 4800: 0.7065(70), 0.315 | (0.24, 0.80), 24000: 0.7051(27), 0.306; (0.28, 0.62), 24000: 0.7003(17), 0.329; (0.35, 0.45), 3000: 0.6962(119), 0.332; (0.35, 0.45), 12000: 0.7114(180), 0.333 |
| ∞ | 24 |  | (0.24, 0.80), 3000: 0.6986(90), 0.337 |

*Checks of the simple guide* with runs that do not enter the values of §6.3 (`make_tables.py tcheck`, `data/tensor_simple_guide_check.json`): at T ≤ 0.3 against the complete guide with the same M, at T ≥ 0.5 with other exponents.

| T | L | check, simple guide (α₁, α₂), M: log ρ̃, T k(s*⁻)/r₀ | runs used in §6.3 |
|---|---|---|---|
| 0.2 | 12 | (0.02, 0.06), 4800: 1.6624(2), 2.593 | (0.00, 0.10), 4800: 1.6623(1), 2.518; (0.02, 0.05), 4800: 1.6624(1), 2.390 |
| 0.3 | 12 | (0.04, 0.16), 4800: 1.3682(4), 1.084 | (0.06, 0.10), 4800: 1.3686(4), 1.122; (0.00, 0.20), 4800: 1.3679(3), 1.070 |
| 0.3 | 16 | (0.04, 0.16), 2400: 1.3693(6), 1.070 | (0.06, 0.10), 2400: 1.3687(7), 1.053; (0.00, 0.20), 2400: 1.3700(24), 1.067 |
| 0.5 | 12 | (0.04, 0.36), 4800: 1.1082(7), 0.631 | (0.07, 0.29), 9600: 1.1091(7), 0.627 |
| 0.5 | 12 | (0.07, 0.40), 4800: 1.1082(11), 0.611 | (0.07, 0.29), 9600: 1.1091(7), 0.627 |
| 0.5 | 12 | (0.10, 0.20), 4800: 1.1095(13), 0.612 | (0.07, 0.29), 9600: 1.1091(7), 0.627 |
| 1 | 12 | (0.06, 0.70), 4800: 0.9035(15), 0.440 | (0.18, 0.42), 9600: 0.9055(14), 0.428; (0.25, 0.25), 9600: 0.9065(13), 0.422; (0.18, 0.42), 9600: 0.9104(18), 0.429 |
| 1 | 12 | (0.10, 0.66), 4800: 0.9053(17), 0.426 | (0.18, 0.42), 9600: 0.9055(14), 0.428; (0.25, 0.25), 9600: 0.9065(13), 0.422; (0.18, 0.42), 9600: 0.9104(18), 0.429 |
| 1 | 12 | (0.14, 0.70), 4800: 0.9041(24), 0.399 | (0.18, 0.42), 9600: 0.9055(14), 0.428; (0.25, 0.25), 9600: 0.9065(13), 0.422; (0.18, 0.42), 9600: 0.9104(18), 0.429 |
| 2 | 12 | (0.18, 0.62), 4800: 0.8051(13), 0.347 | (0.23, 0.52), 9600: 0.8077(29), 0.352 |
| 2 | 12 | (0.28, 0.42), 4800: 0.8002(10), 0.364 | (0.23, 0.52), 9600: 0.8077(29), 0.352 |
| 2 | 12 | (0.20, 0.60), 9600: 0.8056(15), 0.356 | (0.23, 0.52), 9600: 0.8077(29), 0.352 |
| ∞ | 12 | (0.10, 0.95), 4800: 0.7087(75), 0.287 | (0.28, 0.62), 9600: 0.7037(10), 0.306 |
| ∞ | 12 | (0.20, 0.85), 4800: 0.7022(16), 0.306 | (0.28, 0.62), 9600: 0.7037(10), 0.306 |
| ∞ | 12 | (0.28, 0.78), 4800: 0.7122(84), 0.298 | (0.28, 0.62), 9600: 0.7037(10), 0.306 |

### E.8 Test of the correction for the finite population (§4.2)

Scalar model, L = 8, T = ∞, simple guide X^{−αN}, 600 events per site (`population_correction.py table`, `data/population_correction.json`). The true value is log ρ̃ = 0.692, T k(s*⁻)/r₀ = 0.22 (§5.1). D(b) = b·Var(mean over b events) is given for growing b; "corrected" uses b = 16 events per site.

| T | L | α | M | uncorrected log ρ̃ | D/2 from blocks of 4, 8, 16, 32 events per site | corrected | T k/r₀ |
|---|---|---|---|---|---|---|---|
| ∞ | 8 | 0.35 | 25 | 0.6256(19) | 0.0357, 0.0473, 0.0561, 0.0475 | 0.6817(146) | 0.393 |
| ∞ | 8 | 0.35 | 50 | 0.6427(12) | 0.0207, 0.0200, 0.0238, 0.0185 | 0.6665(63) | 0.365 |
| ∞ | 8 | 0.35 | 100 | 0.6528(11) | 0.0208, 0.0225, 0.0195, 0.0292 | 0.6723(52) | 0.343 |
| ∞ | 8 | 0.35 | 200 | 0.6616(11) | 0.0157, 0.0175, 0.0197, 0.0249 | 0.6812(52) | 0.327 |
| ∞ | 8 | 0.35 | 400 | 0.6706(9) | 0.0100, 0.0099, 0.0131, 0.0141 | 0.6837(35) | 0.307 |
| ∞ | 8 | 0.35 | 800 | 0.6749(7) | 0.0083, 0.0088, 0.0087, 0.0098 | 0.6836(24) | 0.294 |
| ∞ | 8 | 0.50 | 25 | 0.6702(12) | 0.0191, 0.0239, 0.0221, 0.0111 | 0.6923(58) | 0.288 |
| ∞ | 8 | 0.50 | 50 | 0.6785(9) | 0.0087, 0.0117, 0.0144, 0.0240 | 0.6928(38) | 0.267 |
| ∞ | 8 | 0.50 | 100 | 0.6855(5) | 0.0056, 0.0060, 0.0041, 0.0044 | 0.6896(12) | 0.244 |
| ∞ | 8 | 0.50 | 200 | 0.6884(4) | 0.0029, 0.0030, 0.0025, 0.0031 | 0.6909(8) | 0.233 |
| ∞ | 8 | 0.50 | 400 | 0.6900(4) | 0.0021, 0.0028, 0.0032, 0.0034 | 0.6932(9) | 0.226 |
| ∞ | 8 | 0.50 | 800 | 0.6902(2) | 0.0011, 0.0010, 0.0009, 0.0012 | 0.6911(3) | 0.225 |

D(b) is stationary from about 8 events per site on. In the tensorial runs b is 5–10 events per site. With the poor guide (α = 0.35) the walkers spend most of the time at too high a cost; then the distribution of S_n is not Gaussian, and the correction removes only a half to two thirds of the bias. k(s*⁻) is not corrected: it stays too large as long as the guide or the population is poor.

*The guide of §5.1* (X^{−αN} with the adapted one-body part): long runs at L = 16 with M = 300 and 600 and 400 events per site, and two runs at L = 32 with M = 1200 and 64 events per site (`population_correction.py adapted`, `data/population_correction_adapted.json`).

| T | α | L | M | N/M | uncorrected log ρ̃ | D/2 from blocks of 1 / 2–8 / 16 events per site | corrected | log ρ̃ of §5.1 (same L) | C = (D/2)·M/N |
|---|---|---|---|---|---|---|---|---|---|
| 0.2 | 0.03 | 16 | 300 | 0.85 | 1.63725(2) | 0.00002 / 0.00002(1) / 0.00001 | 1.63727(2) | 1.63727(7) | 0.00002 |
| 0.2 | 0.03 | 16 | 600 | 0.43 | 1.63724(1) | 0.00001 / 0.00001(1) / 0.00001 | 1.63725(1) | 1.63727(7) | 0.00002 |
| 0.3 | 0.10 | 16 | 300 | 0.85 | 1.32150(3) | 0.00004 / 0.00005(1) / 0.00006 | 1.32155(3) | 1.32158(22) | 0.00006 |
| 0.3 | 0.10 | 16 | 600 | 0.43 | 1.32154(2) | 0.00002 / 0.00002(1) / 0.00001 | 1.32156(2) | 1.32158(22) | 0.00004 |
| 0.5 | 0.25 | 16 | 300 | 0.85 | 1.05364(8) | 0.00026 / 0.00030(4) / 0.00032 | 1.05395(9) | 1.05409(23) | 0.00036 |
| 0.5 | 0.25 | 16 | 600 | 0.43 | 1.05379(6) | 0.00017 / 0.00016(2) / 0.00017 | 1.05395(6) | 1.05409(23) | 0.00037 |
| 0.7 | 0.32 | 16 | 300 | 0.85 | 0.94020(10) | 0.00038 / 0.00049(7) / 0.00058 | 0.94069(12) | 0.94114(30) | 0.00057 |
| 0.7 | 0.32 | 16 | 600 | 0.43 | 0.94047(8) | 0.00027 / 0.00032(4) / 0.00035 | 0.94079(10) | 0.94114(30) | 0.00076 |
| 1 | 0.40 | 16 | 300 | 0.85 | 0.85770(10) | 0.00054 / 0.00047(7) / 0.00053 | 0.85817(12) | 0.85821(34) | 0.00055 |
| 1 | 0.40 | 16 | 600 | 0.43 | 0.85793(9) | 0.00034 / 0.00034(5) / 0.00044 | 0.85827(10) | 0.85821(34) | 0.00079 |
| 1 | 0.40 | 32 | 1200 | 0.85 | 0.85560(14) | 0.00047 / 0.00057(21) / – | 0.85617(25) | 0.85637(16) | 0.00067 |
| 2 | 0.50 | 16 | 300 | 0.85 | 0.76553(14) | 0.00088 / 0.00092(13) / 0.00069 | 0.76646(19) | 0.76677(32) | 0.00108 |
| 2 | 0.50 | 16 | 600 | 0.43 | 0.76627(12) | 0.00068 / 0.00068(9) / 0.00058 | 0.76695(15) | 0.76677(32) | 0.00160 |
| 5 | 0.54 | 16 | 300 | 0.85 | 0.71394(15) | 0.00096 / 0.00100(14) / 0.00093 | 0.71494(20) | 0.71519(30) | 0.00117 |
| 5 | 0.54 | 16 | 600 | 0.43 | 0.71410(13) | 0.00064 / 0.00076(11) / 0.00103 | 0.71486(17) | 0.71519(30) | 0.00178 |
| ∞ | 0.57 | 16 | 300 | 0.85 | 0.68084(15) | 0.00095 / 0.00106(15) / 0.00109 | 0.68190(21) | 0.68264(55) | 0.00125 |
| ∞ | 0.57 | 16 | 600 | 0.43 | 0.68148(12) | 0.00067 / 0.00063(9) / 0.00029 | 0.68210(15) | 0.68264(55) | 0.00147 |
| ∞ | 0.58 | 32 | 1200 | 0.85 | 0.67772(19) | 0.00098 / 0.00098(35) / – | 0.67870(40) | 0.68017(57) | 0.00115 |

| T | C | L = 16 | L = 24 | L = 32 | L = 48 | L = 64 |
|---|---|---|---|---|---|---|
| 0.2 | 0.00002 | 0.00000 (4800) | 0.00000 (4800) | 0.00000 (4800) | 0.00004 (1200) | 0.00015 (600) |
| 0.3 | 0.00004 | 0.00000 (4800) | 0.00000 (4800) | 0.00001 (4800) | 0.00002 (4800) | 0.00014 (1200) |
| 0.5 | 0.00037 | 0.00002 (4800) | 0.00004 (4800) | 0.00008 (4800) | 0.00018 (4800) |  |
| 0.7 | 0.00076 | 0.00004 (4800) | 0.00009 (4800) | 0.00016 (4800) | 0.00146 (1200) |  |
| 1 | 0.00079 | 0.00004 (4800) | 0.00009 (4800) | 0.00004 (19200) | 0.00038 (4800) |  |
| 2 | 0.00160 | 0.00009 (4800) | 0.00019 (4800) | 0.00034 (4800) | 0.00077 (4800) |  |
| 5 | 0.00178 | 0.00010 (4800) | 0.00021 (4800) | 0.00038 (4800) | 0.00086 (4800) |  |
| ∞ | 0.00147 | 0.00008 (4800) | 0.00018 (4800) | 0.00008 (19200) | 0.00070 (4800) |  |

First table: the runs. Second table: D/2 = C·N/M for the entries of the table of s* (M in brackets), with C from the run with the smallest N/M. With this guide D(b) is already stationary for blocks of one event per site (the relative error of D is 7 % for b = 1 and grows like √b). L = 16 and 32 give the same D/2 at the same N/M within the errors. From M = 300 to 600 D/2 falls to 0.5–0.8 of its value at T ≥ 0.5, so 1/M is a fair approximation. At L = 16 the corrected values agree with those of §5.1, which come from 8–16 times larger populations and 20 times shorter runs, within 0.0007 and within 1.5 standard errors. So there neither the population nor the length of the runs limits the accuracy of s*. At L = 32 the corrected value for M = 1200 agrees with that of M = 19200 at T = 1; at T = ∞ it is lower by 0.0015(7).

## Appendix F. Tables and figures, programs, data

All programs are in `code/`, all data in `data/`. The header of each program states its usage. `bash all_tables.sh` prints every table that is made from data, in the order of this text (20 s); `bash all_tables.sh 5.3` only those of §5.3. "Printed by" gives the single commands, to be run in `code/` after `D=../data`; "computed by" the program that made the data. The C libraries (`epm.c`, `guide2.c` scalar model; `tens.c`, `tens2.c`, `tens3.c` tensorial model; `loc.c`, `loct.c`, `mf.c`, `mfloc.c`) are called through `epm.py`, `guide2.py`, `tens.py` and the drivers below. The figures are made by `figures.py 1` … `figures.py 7`.

| Section, table | Printed by (`python3 …`) | Data | Computed by |
|---|---|---|---|
| 0, the line in numbers | `summary_table.py` | `guided_E0_*.json`, `tensor_E0_new.json`, `k0_lowT.json`, `k0_table.json` | `scan_guided.py`, `scan_tensor.py`, `k0_lowT.py`, `k0_table.py` |
| 1.3, τ_α | `stored_tables.py tau` | `validate_s0.json` | `validate_s0.py out.json 64 20`, `validate_no_elasticity.py`; published values read from the vector figure with `digitise_tau.py` |
| 1.1, rejected kernel readings | – | `validate_tau.json` | `validate_tau.py` |
| A.1, kernel properties | – | `kernel_all_L.txt`, `kernel_large_L.txt`, `kernel_osc.txt` | `kernel_all_L.py`, `kernel_large_L.py`, `kernel_osc.py` |
| A.3, constants of Theorem 1 | `stored_tables.py const` | `theorem_constants_all_L.txt`, `schur_check.txt` | `theorem_constants.py`, `schur_check.py` |
| 5.1, s*; T k(s*⁻)/r₀; population; E.5, list of runs, dependence on the guide exponent | `make_tables.py sstar`, `… kstar`, `… popq`, `… runs`, `… gscan` | `guided_E0_q.json` (new runs), `guided_E0_{a,b,L6,big,big2,moreT}.json`, `guided_branch{2,3}.json` (older runs) | `scan_guided.py`; guide `guide_q.json` by `adapt_guide.py` |
| 5.1, extrapolation in 1/N | `extrapolate.py scalar` | same | same |
| 5.1, slope of s(ψ); long runs, other starts; fits k ∝ N^{−x} | `slope_k.py scalar`; `stored_tables.py long`; `make_tables.py kexp` | `guided_E_slope.json`, `guided_E0_long.json` | `scan_guided.py` |
| 5.1, low T | `make_tables.py lowT`, `… k0low` | `lowT_branch.json`, `lowT2_branch.json`, `k0_lowT.json` | `scan_guided.py`, `k0_lowT.py` |
| 5.2, k(s), χ_s, convexity test; approach to e = 0 | `make_tables.py compact`, `… chi`; `consist.py scalar`, `consist.py integral scalar`; `meanfield_branch.py table $D/meanfield_branch.json` | `guided_branch{2,3}.json`, `guided_branch_new.json`, `chi0_direct.json`, `guided_E_slope.json`, `meanfield_branch.json` | `scan_guided.py`, `chi0_direct.py`, `meanfield_branch.py` |
| 5.3, law of K | `finite_law_tables.py main $D/finite_law_hist.json`, the same with `depth`, `extrap`, `heur` instead of `main`; `freeze_exponent.py table $D/freeze_exponent.json`; `alpha_plus.py table $D/alpha_plus.json` | `finite_law.json`, `finite_law_hist.json`, `alpha_plus.json`, `freeze_exponent.json`, `finite_law_check.txt` | `finite_law.py`, `finite_law_analysis.py`, `alpha_plus.py`, `freeze_exponent.py`, `finite_law_check.py` |
| 4.2, 5.4, event proposals, independent checks | `stored_tables.py prop`; `make_tables.py cc` | `clone_vs_brute.txt`, `proposals_test.json`, `crosscheck_L4.json`, `tps_L4.json`, `tps_L6.json`, `crosscheck_tensor_L6.txt` | `clone_vs_brute.py`, `scan_guided.py`, `crosscheck.py`, `tps.py`, `crosscheck_tensor.py` |
| 5.5, localised state | `localised_slope.py table $D/localised_slope.json`, `all_T.py`, `gap_table.py` | `localised_slope.json`, `local_exponent.json`, `localised_bound.txt` | `localised_slope.py`, `local_exponent.py`, `localised_bound.py` |
| 5.5, E.4, spatial correlations of the cost | `corr_length.py table $D/corr_length.json` | `corr_length.json` | `corr_length.py` |
| 5.5, growth rate at fixed cost | `windows_table.py $D/windows_scalar_[abc].json`; start from a disc: `windows_table.py $D/windows_scalar_*droplet.json` | `windows_scalar_*.json`, `snapshot_T0.3_L32.npz` | `windows_scalar.py`, `snapshot.py` |
| 5.6, E.2, s < 0 | `neg_table.py`, `neg_pop_table.py` | `negative_s_*.json` | `scan_negative_s.py` |
| 5.7, other kernels | `make_tables.py variants` | `guided_E0_variants.json` | `scan_guided.py` |
| 5.8, mean-field version | `mf_table.py compare`, `… sim`; `meanfield_loc.py table $D/meanfield_loc.json` | `meanfield.json`, `meanfield_profile.json`, `meanfield_sim.json`, `meanfield_loc.json` | `meanfield.py`, `meanfield_sim.py`, `meanfield_loc.py` |
| 5.9, C, interval arithmetic and checks | – | `mf_certify.txt`, `mf_certify_trial.json`, `mf_theorem_check.txt` | `mf_certify.py`, `mf_theorem_check.py` |
| 5.10, E.3, controls, mean field | `control_table.py`; `control_variants.py table two $D/control_two_meanfield.json`, `control_variants.py table p $D/control_p14_meanfield.json` | `control_rounded_*.json`, `control_two_meanfield.json`, `control_p14_meanfield.json`, `control_p14_detached.json` | `control_rounded.py`, `control_variants.py` |
| 5.10, controls on the lattice | (A) `control_lattice.py summary $D/control_lattice_L16.json $D/control_lattice_L24.json`; (B) `control_lattice.py summary $D/control_lattice_two.json`; (C) `control_lattice.py small $D/control_lattice_p14.json $D/control_lattice_none.json` | `control_lattice_*.json` | `control_lattice.py` |
| 5.10, E.6, strong guides | `control_lattice.py strong $D/control_lattice_strong.json` | `control_lattice_strong.json` | `control_lattice.py` |
| 6.1, τ_α of the tensorial model | `stored_tables.py ttau` | `validate_tensor_*.json` | `validate_tensor.py` |
| 6.1, 6.2, D, tensorial kernel and theorem | – | `energy_identity.txt`, `kernel_tensor_all_L.txt`, `kernel_tensor_large_L.txt`, `theorem_tensor.txt` | `energy_identity.py`, `kernel_tensor_all_L.py`, `kernel_tensor_large_L.py`, `theorem_tensor.py` |
| 6.3, tensorial model, t_obs = ∞ | `make_tables.py tsstar`, `… tkstar`, `… tkexp`, `… tindep`, `… tsimple`, `… tsimpleruns`, `… tcheck`, `… tcompact`, `… tchi`; `extrapolate.py tensor`; `consist.py tensor`, `consist.py integral tensor` | `tensor_E0_new.json`, `tensor_branch_new.json`, `tensor_branch_simple.json`, `independent_tensor.json` (values of review 15b), `independent_tensor_large.json`, `tensor_simple_guide.json`, `tensor_simple_guide_check.json` | `scan_tensor.py`; guide `guide_tensor.json` by `adapt_tensor.py`; separately written program (internal AI reviewer 15b): `independent/` (`popf.c`, `drvg.py`, `jobg.py`, `analyse.py`) |
| E.7, guide, start, exact test, population | `make_tables.py tguide`, `… tguide32`, `… tdrift`, `… tstart`, `… tpop`; `stored_tables.py unit` | `tensor_E0_new.json`, `tensor_guide_test.json`, `tensor_unit_test.json`, `guide_drift.json` | `scan_tensor.py`, `guide_drift.py` |
| 4.2, 5.1, E.8, correction for the finite population | `population_correction.py table`, `… scalar`, `… adapted` | `population_correction.json`, `population_correction_adapted.json`, `guided_E0_q.json` | `population_correction.py` |
| 6.3, localised state, law of K | `localised_tensor.py table $D/localised_tensor.json`, `finite_law_tables.py main $D/finite_law_hist_tensor.json tensor` | `localised_tensor.json`, `finite_law_tensor.json`, `finite_law_tensor_X.json`, `finite_law_hist_tensor.json` | `localised_tensor.py`, `finite_law.py`, `finite_law_analysis.py` |
