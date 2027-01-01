# PC-6469: ring horizons and the AdS₅ Grey Galaxy phase diagram

Conventions. AdS radius 1, reflecting boundary, G = G₅ → 0 at fixed q = (G E, G J₁, G J₂). E, J_i, S below always mean
G E, G J_i, G S (the leading, order-1/G parts multiplied by G). "Bare" = horizon without gas. sgn is the sign function.
Labels: **[P]** proved here, **[C]** taken from a cited construction, **[N]** numerical, **[M]** matched-asymptotics (blackfold)
result, i.e. exact at leading order in the ring thickness, **[A]** physical argument whose assumptions are listed but not proved. Everything that uses the gas is
conditional on the assumptions (G1)–(G4) of Sec. 2, and everything that uses several horizons on the first law with one term per component; [P] means "proved from these".

## 1. Inputs

### 1.1 Kerr–AdS₅ (arXiv:2412.06904, eq. (2.26)) [C]
Ξ_a = 1−a², Ξ_b = 1−b², m = (r²+a²)(r²+b²)(1+r²)/(2r²), r the horizon radius:

    E  = π m (2Ξ_a+2Ξ_b−Ξ_aΞ_b)/(4 Ξ_a²Ξ_b²),   J₁ = π a m/(2Ξ_a²Ξ_b),   J₂ = π b m/(2Ξ_aΞ_b²),
    S  = π² (r²+a²)(r²+b²)/(2 r Ξ_aΞ_b),
    T  = r(1+r²)/(2π) · [1/(r²+a²)+1/(r²+b²)] − 1/(2πr),   Ω₁ = a(1+r²)/(r²+a²),  Ω₂ = b(1+r²)/(r²+b²).

Checked with sympy: dE = T dS + Ω₁dJ₁ + Ω₂dJ₂ holds identically.
For a>0: Ω₁−1 = (a−r²)(1−a)/(r²+a²), so Ω₁>1 ⇔ r²<a<1, and Ω₁=1 ⇔ r²=a.

### 1.2 The Ω=1 holes that seed Grey Galaxies (arXiv:2412.06904, eqs. (2.32)–(2.35), Sec. 3) [C]
Rank 2 (Ω₁=1, r²=a, m=(1+a)²(a+b²)/2). For b=0:

    J₁ = πa²/(4(1−a)²) =: Ĵ,   E−J₁ = πa(3+a)/(8(1−a)) =: δ,   S = π²a^{3/2}/(2(1−a)),   T = (1+a)/(2π√a) ≥ 1/π.     (1.1)

Rank 4 (Ω₁=Ω₂=1, r²=a=b):

    J₁=J₂ = πa²/(4(1−a)³),   E−J₁−J₂ = πa(3−a)/(8(1−a)²),   S = π²a^{3/2}/(2(1−a)²),   T = 1/(2π√a).                (1.2)

Remark: eq. (2.35) of arXiv:2412.06904 prints J without the factor 1/4. Their own (2.41) and the Kerr–AdS₅ appendix of
arXiv:2305.08922 agree with (1.2), which I checked with sympy.

### 1.3 The gas [C]
* Spectrum. For one scalar field dual to a primary of dimension Δ, one-particle states have energy Δ+2n+j and |m₁|+|m₂| ≤ j
  (arXiv:2412.06904, eqs. (4.1)–(4.2)). For gravitons (the only gas of pure gravity) the unitarity bound of the stress-tensor multiplet gives
  E−|J₁|−|J₂| ≥ 2. So E ≥ |J₁|+|J₂| for every state of the gas, and E/(|J₁|+|J₂|) → 1 for j → ∞ at fixed n.
* Both ω_i → 1: ln Z ≈ 4h(β)/((1−ω₁²)(1−ω₂²)) (eq. (4.5)); E, J₁, J₂ ~ (1−ω)⁻³, S ~ (1−ω)⁻² (eq. (4.6)). Charges of order 1/G need
  1−ω ~ G^{1/3}, so S_gas ~ G^{−2/3} ≪ 1/G.
* One ω_i → 1: E ≈ J_i ~ (1−ω)⁻², S ~ (1−ω)⁻¹ (derived for AdS₄ in arXiv:2305.08922, eq. (3.11), with the entropy argument (3.12)–(3.15);
  used for rank 2 in AdS₅ in arXiv:2412.06904, Secs. 1.1 and 1.3). Charges of order 1/G need 1−ω ~ G^{1/2}, so S_gas ~ G^{−1/2} ≪ 1/G.
* For every point of the gas cone: at high temperature ln Z of a gas in global AdS₅ grows like β⁻⁴, so a gas of energy E_g has S_gas ≲ const·E_g^{4/5}, and rotation only
  lowers this maximum. For E_g ~ 1/G this is G^{−4/5} ≪ 1/G.
* The gas sits at radius ~ (1−ω)^{−1/2} → ∞, so its interaction with a horizon of fixed size is subleading
  (arXiv:2305.08922, Sec. 3).

### 1.4 Thin singly spinning rings (arXiv:0806.1954, eqs. (2.8)–(2.24) at d=5) [M]
Ring radius R (circumference 2πR), S² radius r₀ ≪ min(R,1), µ = r₀/2:

    sinh²α = 1+3R²,   M = 3πµR(1+R²)^{3/2},   J = πµR²√((1+3R²)(2+3R²)),   S = 8π²µ²R√(2+3R²),
    T = √((1+R²)/(2+3R²))/(4πr₀),   Ω² = (1+R²)(1+3R²)/(R²(2+3R²)) > 1 (their (2.17)–(2.18)),   M−TS−ΩJ = TS.            (1.3)

They note |J| → M as R → ∞ (their (2.23)); for d=5 the Kerr–AdS₅ hole has J_max(M) < M (their (3.8) and Fig. 1), so rings exist beyond its range. They
construct thin Saturns only around a static hole and leave the rotating central hole open (Sec. 5.2). They already say that these rings should
suffer the superradiant instability because Ω>1 (text below their (2.18)), and arXiv:1412.5680 repeats this for its rings (Sec. 1). What
Lemma 1 below adds is the entropy statement with the gas cone, i.e. the comparison at fixed charges.

### 1.5 Fat singly spinning rings (arXiv:1412.5680) [C, numerical input]
Two-parameter family labelled by κ = 2πT and Ω. Statements taken from the paper:
(i) every ring found has Ω>1 and |J|<M; (ii) Ω → 1⁺ is approached by thin, arbitrarily long rings for κ>2 and by
membrane-like rings, close to the small Kerr–AdS₅ hole, for κ<2; (iii) Φ = M−TS−ΩJ > 0 and rings never dominate the
grand-canonical ensemble (shown for κ=5; other temperatures are called qualitatively the same); (iv) microcanonical data are given at M=10 only, for 0.6 ≤ κ ≤ 2.0, with a cusp at κ ≈ 0.93.

I digitised the vector graphics of the M=10 figure (`code/digitize_1412.py`; on the exact Kerr–AdS₅ curve of the same figure the
reading error is ≤ 0.002 in area). A_H is the horizon area (S = A_H/4) and S_GG the Grey Galaxy entropy at the same (E,J):

| branch | J | A_H | S/S_GG |   | branch | J | A_H | S/S_GG |
|---|---|---|---|---|---|---|---|---|
| fat | 7.4119 | 17.412 | 0.608 | | thin | 7.4181 | 17.247 | 0.604 |
| fat | 7.4324 | 16.713 | 0.589 | | thin | 7.4984 | 15.227 | 0.552 |
| fat | 7.4472 | 16.240 | 0.576 | | thin | 7.6116 | 12.801 | 0.489 |
| fat | 7.4673 | 15.338 | 0.548 | | thin | 7.7541 | 10.247 | 0.419 |
| fat | 7.5424 | 11.692 | 0.432 | | thin | 7.9054 | 8.167 | 0.361 |

So every published M=10 ring has at most 0.61 of the Grey Galaxy entropy. This is one mass only; Sec. 6 treats the full family.

## 2. Transfer lemma [P, given (G1)–(G4) and the first law]

**Assumptions on the gas.**
(G1) The charges (E_g,J_g) carried by the gas at order 1/G are exactly the points of the closed convex cone
C = {E_g ≥ |J_g1|+|J_g2|}. (⊂ is the unitarity bound of 1.3. ⊃: a macroscopic number of quanta with one large |m_i| has
E_g/|J_gi| → 1; energy without angular momentum is carried by pairs (m,−m) with large |m|. All these quanta sit at large radius.)
(G2) The interaction energy between horizons and gas is o(1/G). This excludes macroscopic condensates at finite radius (black resonators, hairy
rings), which are not weakly interacting gas. (G3) The gas entropy is o(1/G).
(G4) Equilibrium at fixed charges means maximal total entropy; a local equilibrium is a local maximum.
Order of limits: the horizon (all radii) is fixed while G → 0; the gas then sits at r ~ G^{−1/4} (one ω_i → 1) or G^{−1/6} (both).

**Horizon families.** X is a smooth family of stationary horizons with components I=1…N and energy E_X(S_I,J_I) with
∂E_X/∂S_I = T_I > 0, ∂E_X/∂J_{I,i} = Ω_{I,i}. This is the first law. For several components it is derived in hep-th/0702111 for vacuum gravity in flat
space; the Hamiltonian derivation (variation of the Noether charge, one boundary term T_IdS_I+Ω_{I,i}dJ_{I,i} per horizon component) is local at each horizon and
is assumed here for AdS [A]. S_X(q) is the largest total horizon entropy among members with charges q (−∞ if there is none) and D_X the set of
charges that occur. A member is *regular* if all T_I>0 and the map from the family parameters to the component data (S_I,J_{I,1},J_{I,2})_I has full rank (for families with
J₂=0 the J_{I,2} are left out), so that the entropy and the angular momenta of every component can be varied independently. Otherwise it is a *fold* (turning point) or extremal.

**Lemma 1.** (a) The largest leading entropy of "horizon in X plus gas" at total charges q is
S*_X(q) = sup{ S_X(q−g) : g ∈ C, q−g ∈ D_X }. It is C-monotone: S*_X(q+c) ≥ S*_X(q) for c ∈ C.
(b) If the sup is attained at a regular member, with charges q_h = q−g, then all components have the same T and the same Ω_i,
|Ω_i| ≤ 1 for i=1,2, E_g = |J_g1|+|J_g2|, and J_gi ≠ 0 only if Ω_i = sgn J_gi.
(c) If a component of a regular member has |Ω_{I,i}| > 1, then moving ε(1, sgnΩ_{I,i} e_i) from it to the gas changes the total leading entropy by
+ε(|Ω_{I,i}|−1)/T_I + O(ε²) > 0. The configuration is not a local maximum.
(For families with J₂=0 the statements for i=2 are void.)

Proof. (a) By (G2) charges add, by (G3) the total leading entropy is S_X(q_h), and by (G1) g ranges over C. Monotonicity: C+C ⊂ C.
(c) First law with dE_I = −ε, dJ_{I,i} = −ε sgnΩ_{I,i}.
(b) Moving dE (or dJ_i) between two components at fixed totals changes S by dE(1/T_I−1/T_K) (or −dJ_i(Ω_{I,i}/T_I−Ω_{K,i}/T_K)); both
signs are allowed, so T and then Ω_i agree. For c ∈ C the gas charges g+εc are allowed, so
0 ≥ −(ε/T)(c_E−Ω₁c₁−Ω₂c₂) for all c ∈ C; c=(1,±e_i) gives |Ω_i| ≤ 1. The gas charges (1−ε)g are also allowed, which gives
g_E−Ω₁g₁−Ω₂g₂ ≤ 0. But g_E−Ω·g = (g_E−|g₁|−|g₂|) + Σ|g_i|(1−Ω_i sgn g_i) is a sum of non-negative terms, so each vanishes. For families with J₂=0 the gas
charge J_g2 is fixed, and (1−ε)g is replaced by g−ε(g−(|g₂|,0,g₂)), which lies in C and gives E_g=|J_g1|+|J_g2| in the same way. ∎

*Extremal components.* If T_I=0 and |Ω_{I,i}|>1, the same transfer raises the entropy by O(√ε), because the energy above extremality grows by
ε(|Ω|−1) at first order and S−S_ext ∝ √(energy above extremality) for positive heat capacity.

*Turning points [A].* At a fold the direction −ε(1,sgnΩ e_i) may point out of the image of the family, and then (c) does not apply. For one ring with Ω>1 everywhere on the family,
the largest entropy of "member plus gas" at fixed q sits at a fold or at the edge of the family, so this case matters. There one has to leave the stationary family.
Green, Hollands, Ishibashi and Wald (arXiv:1512.02644, Theorem 1) prove: if the horizon Killing field K of an asymptotically AdS black hole (d ≥ 4; no assumption on the horizon
topology) is spacelike at some point outside, there is a perturbation with compactly supported initial data near that point and canonical energy 𝓔_K<0. |Ω_i|>1 makes K spacelike near
infinity. For this perturbation δE=δJ_i=δA=0, and the identity 𝓔_K = δ²E−ΣΩ_iδ²J_i−(κ/8πG)δ²A (Hollands–Wald, arXiv:1201.0463, "Second variations and canonical energy") gives δ²A>0 when
δ²E=δ²J_i=0: the horizon area is not a local maximum at fixed charges among all initial data, at a fold or elsewhere. Neither a final state nor cosmic censorship enters. What is not proved here: the
identity is derived in arXiv:1201.0463 for asymptotically flat vacuum black holes and I take it over to AdS; the second-order perturbation with δ²E=δ²J_i=0 is assumed to exist;
and K must be the same for all components. So "a horizon component with |Ω_i|>1 is never a local entropy maximum" is [P] for regular members and [A] at folds (for thin Saturns
see also 5.1). The entropy comparison (B) below does not use this at all.

**Lemma 2 (comparison principle).** If S_X(q) ≤ S*_K(q) for every bare configuration in X (S*_K: Kerr–AdS₅ family), then
S*_X(q) ≤ S*_K(q) for all q. Proof: S_X(q−g) ≤ S*_K(q−g) ≤ S*_K(q). ∎ In the same way S_X ≤ c S*_K for all bare members with a constant c gives S*_X ≤ c S*_K.
So gas-dressed rings and Saturns need no separate treatment: it is enough to compare bare ones.

**What has to be decided.** (A) Is there a ring, or a Saturn with common T and Ω_i, with |Ω₁|,|Ω₂| ≤ 1? If not, no ring horizon
occurs in microcanonical equilibrium. (B) Is S_X(q) < S*_K(q) for all bare X? (B) alone decides the question of the phase diagram.

## 3. S*_Kerr is the entropy of the phases of arXiv:2412.06904

**Proposition 3.** For δ := E−|J₁|−|J₂| > 0 the sup defining S*_K(q) is attained, at (0) the bare hole with |Ω₁|,|Ω₂| ≤ 1,
or (1) a hole with one |Ω_i|=1 plus gas with E_g=|J_gi| (rank 2), or (2) a hole with |Ω₁|=|Ω₂|=1 plus gas (rank 4).

Proof [P]. (S,J₁,J₂) are global coordinates on the family: with A=(r²+a²)/Ξ_a and k=2πJ₁/S one has A²−(r²−1)A=r²(1+k²) and A ≥ r², so ∂ln A/∂ln r|_k = 2(A+1)/(2A+1−r²) > 1, the same holds
for b, and S=π²A_aA_b/(2r) gives ∂ln S/∂ln r > 1 at fixed J_i/S. So every member with T>0 is regular. Every hole obeys E>|J₁|+|J₂|, so {g} = C ∩ (q−C) is compact, and charges are bounded; since m ≥ a²/2 for all r, E → ∞ as
|a| → 1 or |b| → 1, so the limits |a|,|b| → 1 are excluded. The sup is therefore attained on the closure of the family (S>0, T ≥ 0) or at
S=0. S=0 is excluded since (1.1) or (1.2) with small a gives S>0. T=0 is excluded: T=0 means
a²b² = r⁴(1+2r²+a²+b²) > r⁴, so |a|>r² and |b|>r² and both |Ω_i|>1. Let S₀, E₀ belong to such a hole and J'=J−ε sgnΩ₁e₁. Then E(S₀,J')=E₀−ε|Ω₁|+O(ε²) < E₀−ε, and E(S,J') → ∞ for S → ∞,
so there is a smallest S'>S₀ with E(S',J')=E₀−ε; there ∂E/∂S ≥ 0, i.e. T ≥ 0. This hole has the charges q_h−ε(1,sgnΩ₁e₁) and a larger entropy. At an interior point Lemma 1(b) gives the three cases. ∎
[C] That exactly one of these phases exists at each q is shown in Sec. 3 of arXiv:2412.06904. It is not needed below, where only
lower bounds S*_K ≥ S(some allowed configuration) are used, except to evaluate S*_K numerically (`code/gg_entropy.py`; there I checked
2670 holes with |Ω_i| ≤ 1 reproduced to 2·10⁻¹³, 250 holes with Ω₁>1, all with S*_K > S_K, and a random search over 3·10⁵ holes for each of 150 charges,
never above S*_K; best ratio found 0.9989).

**Lower bound used below [P].** Let 𝒮(δ) be the function S(δ) of (1.1). If |J₁| ≥ Ĵ(δ) with δ=E−|J₁|−|J₂|, then S*_K(q) ≥ 𝒮(δ):
take the b=0 seed of (1.1) and gas with J_g = (J₁−sgnJ₁Ĵ, J₂), E_g=|J_g1|+|J_g2|. With y=a/(1−a): δ=(π/8)y(3+a) ≤ πy/2 and
𝒮=(π²/2)y^{3/2}/(1+y)^{1/2}, which increases with y, so

    𝒮(δ) ≥ πδ √(2δ/(π+2δ)),     Ĵ(δ) ≤ 16δ²/(9π)  (from δ ≥ 3πy/8).                                                         (3.1)

d𝒮/dδ = 1/T with T decreasing in a, so 𝒮 is convex with 𝒮(0)=0 and hence superadditive.

**Lemma 4 (absolute margin) [P].** Let X be any configuration with one temperature T=κ/2π and angular velocities Ω_i, charges J₁ ≥ Ĵ(δ), J₂ ≥ 0,
δ=E−J₁−J₂ > 0, and grand potential Φ=E−TS−Ω₁J₁−Ω₂J₂. Put W := Φ+(Ω₁−1)J₁+(Ω₂−1)J₂ = δ−TS. Then

    κ ≥ 2:   S*_K(q)−S ≥ [W − (π/8) a_T]/T,   a_T ∈ (0,1] the root of (1+a)/√a = κ  (a_T ≤ 4/κ²);                                 (3.2)
    κ < 2:   S*_K(q)−S ≥ π[W − (1/π−T)S − π/8].                                                                          (3.3)

Proof. A convex function lies above its tangents. The tangent of 𝒮 at the seed hole of temperature T ≥ 1/π is (δ'−Φ_T)/T with Φ_T = δ−T𝒮 at that seed, and (1.1)
gives Φ_T = πa(3+a)/(8(1−a)) − πa(1+a)/(4(1−a)) = πa/8. So S*_K ≥ 𝒮(δ) ≥ (δ−πa_T/8)/T, and S = (δ−W)/T. For κ<2 use the limit a → 1:
𝒮(δ) ≥ πδ−π²/8. Finally κ=(1+a)/√a gives √a ≤ 2/κ. ∎
In particular, if Φ>0, Ω₁>1, J₁ ≥ Ĵ(δ), and Ω₂ ≥ 1 or J₂=0, then S<δ/T, and for κ>2 (3.1) gives S/S*_K < (2/κ)√(1+π/(2δ)).                      (3.4)

**Lemma 5 (cold branches) [P].** (a) A Kerr–AdS₅ hole with |Ω₁|,|Ω₂| ≤ 1 has κ* = 2πT* ≥ 1, and κ* ≥ 2 if a=0 or b=0. (b) Put T₀ = 1/π if J₂=0 and T₀ = 1/(2π) otherwise. Let a curve of configurations,
each with one temperature T and angular velocities Ω_i, have fixed E and J₂ and increasing J₁>0. If T < Ω₁T₀ on the curve, then S−S*_K(E,J₁,J₂) strictly decreases along it.

Proof. (a) Let a,b ≥ 0. κ* = r(1+r²)[1/(r²+a²)+1/(r²+b²)]−1/r decreases with a and b, and Ω_i ≤ 1 means a,b ≤ min(r²,1) (1.1). For r ≤ 1 insert a=b=r²: κ* ≥ 1/r ≥ 1; with b=0: κ* ≥ r+1/r ≥ 2. For r ≥ 1
insert a=b=1: κ* ≥ 2r−1/r ≥ 1; with b=0: κ* ≥ 2r ≥ 2. (b) The first law with dE=dJ₂=0 gives dS/dJ₁ = −Ω₁/T. By Prop. 3 S*_K(q) is attained by a hole with |Ω*_i| ≤ 1 and gas g, and T* ≥ T₀: if J₂=0, the hole has
b=0, because by Lemma 1(b) J_g2 ≠ 0 needs Ω*₂=sgn J_g2, and J_h2 has the sign of Ω*₂, so J_h2+J_g2=0 forces both to vanish. Keep g and add h>0 to J₁ of the hole: S*_K(E,J₁+h,J₂) ≥ S*_K−Ω*₁h/T*−O(h²) ≥ S*_K−h/T₀−O(h²).
So the upper right derivative of S−S*_K is at most −Ω₁/T+1/T₀ < 0. S*_K is upper semicontinuous (maximum over a compact set that varies continuously with q), so S−S*_K has no upward jumps from the left and is strictly decreasing. ∎
(`code/check_cold_lemma.py`.) Use: suppose that at fixed (E,J₂) a family of rings has a fold at the smallest J₁ and that J₁ grows monotonically away from it. On each side S*_K−S is then larger than at the fold as long as κ < 2Ω₁ (J₂=0) or κ < Ω₁
(J₂≠0) holds along the way.

## 4. Thin rings, singly and doubly spinning (M2)

### 4.1 No thin ring in a rotation plane has |Ω₁| ≤ 1 [M; algebra P]
A thin ring is a boosted black string bent into a circle of radius R; with S² rotation it is a boosted Kerr string (mass per
length µ, spin parameter χ ∈ [0,1], i.e. rotation parameter µχ of the S²). At leading order the string enters only through its effective stress tensor
(ρ = µ, P = −µ/2), which does not depend on χ (arXiv:0806.1954, p. 22, notes that S² rotation does not affect the equilibrium). At
fixed T and χ the free energy is F ∝ √(−det h)·|K|, with h the induced metric on (t,φ₁) and K = ∂_t+Ω₁∂_φ₁. Equilibrium: dF/dR=0.
In AdS₅ −det h = R²(1+R²) and |K|² = 1+(1−Ω₁²)R². If |Ω₁| ≤ 1 both increase with R (the first strictly), so dF/dR>0: there
is no equilibrium. Solving dF/dR=0 gives, for all R and all χ,

    Ω₁² − 1 = (1+2R²)/(R²(2+3R²)) > 0.                                                                               (4.1)

Charges with χ (`code/check_thin_ring.py`, first law verified symbolically, dE=TdS+Ω₁dJ₁+Ω₂dJ₂):

    M, J₁ as in (1.3);   J₂ = 2πRµ²χ√(2+3R²);   S = 4π²µ²R√(2+3R²)(1+√(1−χ²));   Ω₂ = √((1+R²)/(2+3R²)) χ/(2µ(1+√(1−χ²))).

So S² rotation cannot bring Ω₁ below 1 in the thin regime. The family has no fold: with x=R²,

    d ln(M/J₁)/dx = −(1+7x+9x²)/[x(1+x)(1+3x)(2+3x)] < 0,   ∂(M,J₁,J₂)/∂(R,µ,χ) = −12π³µ³R³√(1+R²)(1+7R²+9R⁴)/√(1+3R²) ≠ 0

(`code/check_folds.py`), so every thin ring with χ<1 is a regular member and by Lemma 1(c) none is a local entropy maximum (χ=1: extremal remark of Sec. 2).
Several thin rings at mutual distances d ≫ √(r₀R) do not influence each other's equilibrium at leading order, so (4.1) holds for each of them. (At smaller d the attraction r₀/d² competes with the leading force ~1/R.
If all rings have the same K with |Ω₁|,|Ω₂| ≤ 1, the dilation argument below still excludes equilibrium, because the attraction also weakens under dilation.) Beyond these remarks multi-ring configurations are not treated.

*Finite thickness does not spoil Ω₁>1 [A].* Ω₁−1 ≈ 1/(3R²) becomes small for R → ∞, so one must check that relative corrections O(ε) cannot flip its sign. For |Ω₁| ≤ 1 the
force is not small but of order one: d ln[(−det h)|K|²]/d ln R² = 1 + R²/(1+R²) + (1−Ω₁²)R²/|K|² ≥ 1, and corrections of relative size O(ε) cannot balance it.
Equivalently (Ω₁²−1)R² = (1+2R²)/(2+3R²) lies in [1/2,2/3] and changes by a relative O(ε). This is an order-of-magnitude argument; see 4.3 for the uniformity in R and Sec. 6 for solutions.

*Strings of any shape.* The result is not special to circles in a rotation plane. Let a closed string with profile z(σ) ∈ C² (|z|²=r², embedding coordinates) rotate rigidly with
K=∂_t+Ω_i∂_φ_i, |Ω_i| ≤ 1. Its free energy is F ∝ ∫dσ √(−det h)|K| with −det h = |K|² z'·z' + (K·z')², |K|² = 1+Σ(1−Ω_i²)|z_i|² and
z'·z' = |z'|²−(z·z')²/(1+|z|²). Under the dilation z → λz, λ>1, each of |K|², z'·z' and (K·z')² does not decrease and z'·z' strictly increases (`code/check_thin_ring.py`), so
dF/dλ>0 and there is no equilibrium. Helical, tilted or non-circular thin rings with |Ω₁|,|Ω₂| ≤ 1 are therefore excluded too, at leading order.
(Helical rings with one |Ω_i| < 1 do exist, e.g. winding (1,2) at R₁=R₂=10 has Ω=(0.99678,−1.00650); at least one |Ω_i| exceeds 1 in all 400 cases of `code/check_helical.py`.) (The order-one lower bound on the
imbalance was shown for circles only; for a folded radial string of length r with Ω₁=Ω₂=1, d ln F/d ln λ = r/(√(1+r²) arcsinh r) falls like 1/ln r.)

### 4.2 Thin rings lose to the Grey Galaxy [M; inequality P]
**Proposition 4.** Let ε = r₀√(1+R²)/R (≈ r₀/R for R ≪ 1, ≈ r₀ for R ≫ 1). For all R>0, all χ ∈ [0,1] and all ε ≤ 1/3 the
*leading-order* thin-ring charges satisfy S_ring < S*_K(M,J₁,J₂). More precisely, for χ=0

    (S_ring/S*_K)² ≤ [2.29 ε + 6.31 ε²R²]/(1+R²),                                                                    (4.2)

so the ratio tends to 0 as √ε for thin rings; the S² spin multiplies the bound by at most 1.22.

Proof. Put δ₀ = M−J₁ = πµR h, h = 3(1+R²)^{3/2} − R√((1+3R²)(2+3R²)). (i) 2.76√(1+R²) ≤ h ≤ 3√(1+R²): with u=R² and c=0.92, h ≥ 3c√(1+u)
is equivalent to 9(1+u)(1+u−c)² ≥ u(1+3u)(2+3u), i.e. (36/25)u²−(314/625)u+36/625 ≥ 0, whose discriminant is negative; h ≤ 3√(1+u) is
equivalent to 2u ≥ 0. (ii) Take χ=0. J₁ ≥ Ĵ(δ₀): by (3.1) it suffices that πµR²√((1+3u)(2+3u)) ≥ (16/9)πµ²R²h²; with h² ≤ 9(1+u) and
µ = εR/(2√(1+u)) ≤ R/(6√(1+u)) this follows from 2+(17/9)u+(17/9)u² ≥ 0. Hence S*_K ≥ 𝒮(δ₀), and (3.1) gives
(S_ring/S*_K)² ≤ 64π⁴µ⁴u(2+3u)(π+2δ₀)/(2π²δ₀³) = 32µ(2+3u)(1+2µRh)/(R h³). Insert µ, h ≥ 2.76√(1+u) and 2+3u ≤ 3(1+u): (4.2).
At ε=1/3 the right side is ≤ 0.77. (iii) For χ>0 replace δ₀ by δ = δ₀−|J₂| < δ₀ (Ĵ increases, so (ii) still applies);
|J₂|/δ₀ = 2µχ√(2+3u)/h ≤ (√3/2.76)εχ. S_ring² gains the factor ((1+√(1−χ²))/2)² and the bound the factor (1−(√3/2.76)εχ)⁻³; the product is
≤ 1.22 for ε ≤ 1/3, so the right side stays ≤ 0.94 < 1. ∎ (`code/check_thin_bounds.py` checks each step.)

Exact evaluation of the leading-order formulas against S*_K (same script, R from 10⁻³ to 10³, five values of χ):

| ε | 0.001 | 0.01 | 0.03 | 0.1 | 0.2 | 1/3 |
|---|---|---|---|---|---|---|
| sup over R, χ of S_ring/S*_K | 0.025 | 0.078 | 0.135 | 0.257 | 0.462 | 0.770 |

(For ε = 0.2 and 1/3 the supremum is the limit R → ∞, where the ratio is 4r₀/√3.)

**Corollary (dressed thin rings).** Let S*_ring(q) be the largest leading entropy of a thin ring in a rotation plane with ε ≤ ε₀ plus gas at total charges q. By Lemma 2 S*_ring(q) ≤ c(ε₀) S*_K(q) with c(ε₀)² = 1.22·max(2.29ε₀, 6.31ε₀²) from (4.2) (c = 0.53 for ε₀=0.1) [P for the
leading-order charges]; numerically c is the number in the table, c = 0.257 for ε₀ = 0.1 (the ratio grows with ε at fixed R and χ) [N]. So no "ring Grey Galaxy" wins in the thin regime.

*Thin rings of any shape, r₀ → 0 [M].* Take any closed string (helical, several rings, …) of fixed shape and let r₀ → 0, so that all charges are O(r₀) and S=O(r₀²). E−|J₁|−|J₂| is the charge of L=∂_t±∂_φ₁±∂_φ₂, which has L²=−1 everywhere in AdS₅, and the string stress tensor
(ρ=µ, P=−µ/2) obeys the dominant energy condition strictly, so δ ≥ c₁r₀ with c₁>0. If J₁ ≠ 0 at order r₀, then |J₁| ≥ Ĵ(δ)=O(r₀²) for small r₀, and (3.1) gives S*_K ≥ 𝒮(δ) ≥ c₂r₀^{3/2}, hence S_ring/S*_K = O(√r₀) → 0. For helical rings I evaluated the
leading-order formulas at thickness 0.1: S/S*_K ≤ 0.215 in 400 random cases (`code/check_helical.py`) [N]. Fat helical rings are not treated.
[M]: the charges are those of leading order; the size of the corrections for actual rings is the subject of 4.3. Beyond ε ≈ 0.1 the table only describes the leading-order
formulas (in flat space no ring exists for ε = 1/(8j²) > 4/27 at given (M,J)); there the numerical solutions of Sec. 6 replace them.
For long rings with κ>2, (3.4) gives S/S*_K < (2/κ)√(1+π/(2δ)) without any expansion in the thickness, which is below 1 for κ > 2√(1+π/(2δ)); its inputs are Φ>0, Ω₁>1 and J₁ ≥ Ĵ(δ), which I checked on the numerical rings of Sec. 6
(J₁ ≥ 2.8 Ĵ(δ), Φ>0 and Ω₁>1 for all of them).

### 4.3 Error control
The formulas of 4.1 are the leading terms of an expansion in ε. Two points matter.

*Uniformity in R.* δ = M−J₁ is a small difference of large numbers when R → ∞ (δ/M ~ 1/R²), so one must exclude corrections of relative
size ε in M that become ε R² in δ. They do not occur, because δ is itself a local charge: it is the charge of L = ∂_t+∂_φ₁, and in the
rest frame (u,z) of the string L has bounded components, ℓ_u=−L·u and ℓ_z=−L·z. Explicitly

    δ = 2πD(ρ ℓ_u u^t − |P| ℓ_z z^t),   D = R√(1+R²),   u^t = 1/|K|,   z^t = Ω₁R²/(D|K|),   |K|² = (1+R²)/(2+3R²),

and the two terms never nearly cancel: (sum of moduli)/(difference) lies in [1.55, 1.67] for all R (checked on 10⁻⁴ ≤ R ≤ 10⁴; the value at
both ends is 5/3). So relative corrections O(ε) to ρ, P and to the embedding change δ by a relative O(ε), uniformly in R; the same is true
for S = 2πD u^t s. This is consistent with the existence of a regular limit problem at R=∞: with M' = ∂_φ₁/R² the Killing vectors L and M'
have finite inner products (L²=−(1+y²), L·M' = x²/R², M'² → 0 at finite x/R), so the limit is an infinite string in AdS₅ in null-type coordinates in which the
extrinsic curvature and the background curvature are O(1) in the string rest frame, and r₀ is the only small parameter.

This is a scaling argument [A], not a proof with explicit remainders. The table below supports it for R ≤ 5.9, and in 6.6 the limit problem R=∞ is solved numerically.

*Size of the corrections.* To reverse Proposition 4 at ε = 0.1 the exact S_ring/S*_K would have to exceed its leading value by a factor 3.9. The actual corrections are
much smaller:
(i) R → 0, exact: the Emparan–Reall ring (hep-th/0608012, Sec. 3) has j² = (1+ν)³/(8ν), a_H = 2√(ν(1−ν)); at equal (M,J) ε = ν/(1+ν)³ and
the area is (1+ν)√(1−ν²) times its leading value: 1.14 at ε = 0.1 and 1.30 at the cusp ε = 4/27.
(ii) Published M=10 rings (table in 1.5, R = 1.66–1.91): between 1.24 at ε = 0.12 and 1.34 at ε = 0.21 on the thin branch (`code/check_text_numbers.py`).
(iii) Own numerical rings (Sec. 6) with ε ≤ 0.1, compared with the leading-order formulas at the same (E,J) (`code/thin_own.py`) [N]:

| R | rings | ε | S/S_lead | (S/S_lead−1)/ε | largest S/S*_K |
|---|---|---|---|---|---|
| 0.200–0.489 | 19 | 0.069–0.100 | 1.086–1.142 | 1.25–1.42 | 0.293 |
| 0.503–0.967 | 13 | 0.071–0.100 | 1.097–1.154 | 1.36–1.54 | 0.291 |
| 1.017–1.891 | 29 | 0.065–0.100 | 1.111–1.162 | 1.54–1.72 | 0.288 |
| 2.023–2.875 | 19 | 0.059–0.099 | 1.107–1.171 | 1.72–1.82 | 0.280 |
| 3.027–3.978 | 11 | 0.057–0.094 | 1.106–1.167 | 1.78–1.87 | 0.260 |
| 4.101–5.909 | 21 | 0.055–0.057 | 1.103–1.106 | 1.87–1.89 | 0.152 |

So S/S_lead = 1+cε with c between 1.25 and 1.9, slowly increasing with R and levelling off, and S/S*_K ≤ 0.293 for all of them.
Status of "S_ring < S*_K for actual thin rings with ε ≤ 0.1" (J₂=0): [M] for ε → 0 at any R; exact for R → 0; [N] at the sampled points, which cover 0.055 ≤ ε ≤ 0.1 for 0.2 ≤ R ≤ 4 and ε ≈ 0.056 for 4 ≤ R ≤ 5.9, and for R → ∞ (the limit solutions of 6.6, 0.05 ≤ ε); between these points and for
smaller ε it is interpolation with the [M] limit S/S_lead = 1+cε [A]. The solver, the data and their tests are described in Sec. 6. Rings with S² rotation at finite thickness are treated in 6.4.

## 5. Thin black Saturns (M2)

### 5.1 Equilibrium conditions around an arbitrary Kerr–AdS₅ hole [M; algebra P]
Take any non-extremal Kerr–AdS₅ hole (r₊,a,b), no assumption on its T or Ω_i, and a thin ring (with or without S² rotation) in the
plane θ=π/2 at Boyer–Lindquist radius r²=x>x₊=r₊². (The other plane is the same with a↔b.) On this plane, with
Ω the ring's angular velocity in the frame non-rotating at infinity,

    −det h = (x−x₊) q(x)/Ξ_a²,   q = x+1+a²+x₊ − b²(x₊+a²)(1+x₊)/(x₊(x+b²)),
    |K|² = 1 + (1−Ω²)(x+a²)/Ξ_a − 2m(1−aΩ)²/(Ξ_a²(x+b²)).

(Verified in `code/check_kerr_ads_ring_potential.py`, where the metric itself is checked to satisfy R_ab=−4g_ab.) q is increasing, and q(x₊)>0 is
the condition T>0, so −det h is positive and strictly increasing outside the horizon. For |Ω| ≤ 1 both x-dependent terms of |K|² are non-decreasing. Equilibrium requires d[(−det h)|K|²]/dx = 0 with |K|²>0, impossible for |Ω| ≤ 1:

**Proposition 5.** A thin ring in equilibrium in a rotation plane around any Kerr–AdS₅ hole has |Ω_ring|>1. In particular the conditions "common T, common Ω_i"
and "|Ω_i| ≤ 1" cannot be met together by a thin black Saturn, so no thin Saturn is in thermal equilibrium with |Ω_i| ≤ 1. ∎

The force imbalance is again of order one, (x−x₊) d ln[(−det h)|K|²]/dx ≥ 1 for |Ω| ≤ 1, so O(ε) corrections cannot restore equilibrium (the coupling of the S² spin to the frame
dragging is one of these O(ε) corrections). Off-plane and helical orbits c₁∂_φ₁+c₂∂_φ₂ at any (r,θ): d ln[(−det h)|K|²]/d ln r > 0 for |Ω_i| ≤ 1 in 2.4·10⁵ random
cases [N] (`code/check_folds.py`).

*Local maxima.* At a regular member Lemma 1(c) applies and no thin Saturn is a local entropy maximum (with the first law for several components, [A] in Sec. 2). At fixed hole the thin-ring family does have folds (extrema of M_r/J_r, e.g. at
x/r₊² = 4.03 for r₊=0.1, a=b=0). There exchange with the *hole* helps, as long as the ring is light. If some |Ω_{c,i}|>1, the hole itself sheds J_i to the gas. If |Ω_{c,i}| ≤ 1, change r₀ → (1−e)r₀ at fixed x and give the charges to the hole; both signs of e are allowed, and
dS/de = (M_r−Ω_{c,1}J_r)/T_c + O(r₀²) with M_r−Ω_{c,1}J_r ≥ M_r−Ω_rJ_r = 2F_r > 0 of order r₀. So for r₀ → 0 at fixed hole and radius (M_r ≪ E_c) no thin Saturn is a local maximum [M]. For a ring that is not light compared with the hole the O(r₀²) terms matter, and at a fold only the argument [A] of
Sec. 2 remains. The entropy comparison (B) does not depend on this.

The physical reason is simple: for |Ω| ≤ 1 the centrifugal force never exceeds the AdS attraction, and tension and the attraction of the
central hole act in the same inward direction.

### 5.2 Entropy
**Proposition 6 [M; inequality P].** Fix the hole (T_c>0) and the ring radius and let r₀ → 0. Then S_c+S_r < S*_K(q_c+q_r) for r₀ below a bound that depends on hole and radius.
Proof. The reaction of the hole changes the total charges at fixed (S_c,J_c) only at order r₀², below the terms of order r₀ used here. To leading order q_r = O(r₀), S_r = O(r₀²), with F_r = D|K|/(8T_r) = T_rS_r and M_r = 2F_r+Ω_rJ_r, J_r = D(K·∂_φ)/(8T_r|K|). If some
|Ω_{c,i}|>1, then by Lemma 1(c) there is g ∈ C with S_K(q_c−g) > S_c, and S*_K(q_c+q_r) ≥ S_K(q_c+q_r−g) → S_K(q_c−g) as r₀ → 0. If |Ω_{c,i}| ≤ 1, the frame dragging
ω_d(x) = −g_tφ/g_φφ decreases in modulus from |Ω_{c,1}| ≤ 1, so K·∂_φ = g_φφ(Ω_r−ω_d) has the sign of Ω_r, and
M_r−|J_r| = 2F_r+(|Ω_r|−1)|J_r| > 0 is of order r₀. By the first law of the central hole
S*_K(q_c+q_r) ≥ S_K(q_c+q_r) = S_c + (M_r−Ω_{c,1}J_r−Ω_{c,2}J_{2r})/T_c + O(r₀²) ≥ S_c + (M_r−|J_r|)/T_c + O(r₀²), which exceeds S_c+S_r. ∎

*Finite thickness: only the test-ring formulas [N].* I evaluated the leading-order formulas (no reaction of the hole) at finite ε = r₀/min(R/√(1+R²), 1, distance to the hole)
(`code/scan_thin_saturn.py`; r₊ from 10⁻³ to 10², 1−|a| and 1−|b| down to 10⁻⁵, x/r₊²−1 from 10⁻³ to 10⁸, co- and counter-rotating rings, χ ∈ [0,1], ε ≤ 0.3).
All sampled equilibria have Ω_ring>1 and S_c+S_r < S*_K:

| ε | 0.03 | 0.1 | 0.2 | 0.3 |
|---|---|---|---|---|
| worst case of (S*_K−S_c−S_r)/S_r (differential evolution over r₊,a,b,x) | 6.4 | 2.75 | 0.88 | 0.25 |

The worst cases for ε ≥ 0.1 lie at the edge of the sampled box, a → −1 and x → ∞. There, with λ=2m/(x(1+a)²) fixed and X²=x/(2(1+a)) → ∞, one has −det h → X⁴, |K|² → 1−λ−2(Ω−1)X² with λ ∝ X⁻², so equilibrium gives
|K|²=(1−2λ)/3, and with 𝒮(δ) → πδ

    S*_K/S_r → (√3/16)(3s+1/s)/r₀,  s=√(1−2λ),   smallest value 3/(8r₀) at λ=1/3                                       (5.1)

(`code/check_text_numbers.py`). In this corner the ring carries almost all the energy (E_c/M_r → 0), but the hole still changes |K|² at the ring at order one (from 1/3 to 1/9). The
back-reaction on such a hole is not controlled by a small parameter, so this table is a statement about the formulas and **not** about actual Saturns of finite thickness. For actual thin Saturns I claim Proposition 5
and Proposition 6 (r₀ → 0 at fixed hole and radius); finite thickness is treated with full numerical solutions in Sec. 6.
(Scan details: `scan_thin_saturn.py 240000 12`; 87334 equilibria, none lost to rounding; the evolution search has χ=0; "distance to the hole" is (√x−r₊)/√(1+x).)

*Remark.* In the regions of rank 0 and rank 2 (J₂ carried by the hole) the bound S*_K is approached but not attained by thin Saturns: with an Ω_c=1 hole and r₀ → 0, R → ∞ at fixed ring
charge J_r, the ring has M_r−J_r ~ J_r/R² → 0 and S_r → 0, i.e. it acts like the J₁ gas, and S_c+S_r → S*_K from below. The two are not degenerate beyond leading order [A]: a classical ring needs
r₀ ≳ G^{1/3}, and G J_r ~ r₀R⁴ fixed then gives R ≲ G^{−1/12}, so M_r−J_r ≳ G^{−5/6}, much more than the ~G^{−1/2} of the gas with the same J (1.3). In the rank-4 region a single thin
ring in a rotation plane cannot carry both gas charges: for (E,J₁,J₂)=(11,5,5), S*_K=2.94 (rank 4), while every hole with J₂=5 has E−|J₁|−|J₂| ≥ 1.89 > 1 (`code/check_text_numbers.py`). A light helical ring (arXiv:1012.5081) or two rings in orthogonal planes can, and then S*_K is approached from below there
as well: with a hole at Ω_c1=Ω_c2=1 and a ring of winding (1,2) and radius 5, 10, 20 the ratio at these charges is 0.765, 0.941, 0.985 (`code/check_helical.py`).

## 6. Fat rings and fat black Saturns
(in progress)

## 7. Novelty check
First pass on 2026-12-31 (repeat before any claim of novelty): 14 arXiv API queries ("grey galaxy/galaxies", black rings/Saturns in AdS, blackfolds in AdS, …)
and the INSPIRE citation lists of arXiv:2412.06904 (30), 1412.5680 (25), 2305.08922 (71), 0806.1954 (126). By title and abstract none compares ring or
Saturn horizons with Grey Galaxies. The closest items were opened and read: arXiv:1012.5081 (blackfolds in (A)dS; helical rings, no gas; its AdS₅ helical rings are not used here),
2611.20701 (doubly spinning black Saturns in flat space), 2307.03011 and 2512.07825 (thermodynamic-volume inequalities tested on thin AdS rings),
2606.30794 and 2606.30797 (black holes with radiation, no rings). arXiv:2412.06904 itself discusses rings only at small size (Sec. 1.6, App. A) and
leaves the large-ring case to future work.
