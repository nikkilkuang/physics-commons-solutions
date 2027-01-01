# PC-6469: ring horizons and the AdS₅ Grey Galaxy phase diagram

Conventions. AdS radius 1, reflecting boundary, G = G₅ → 0 at fixed q = (G E, G J₁, G J₂). E, J_i, S below always mean
G E, G J_i, G S (the leading, order-1/G parts multiplied by G). "Bare" = horizon without gas. sgn is the sign function.
Labels: **[P]** proved here, **[C]** taken from a cited construction, **[N]** numerical, **[M]** matched-asymptotics (blackfold)
result, i.e. exact at leading order in the ring thickness, **[A]** physical argument whose assumptions are listed but not proved. Everything that uses the gas is
conditional on the assumptions (G1)–(G4) of Sec. 2, and everything that uses several horizons on the first law with one term per component, which I assume in AdS₅ [A]; [P] means "proved from these".
Lemmas (1, 2, 4, 5) and propositions (3–6) have separate numbers; "(6.4)" is an equation, "Sec. 6.4" or "6.4" without own parentheses a section.
Section and equation numbers of papers are those of the arXiv versions. arXiv:2412.06904 is published as SciPost Phys. 20, 178 (2026), doi:10.21468/SciPostPhys.20.6.178; I opened that version too, and its remarks on rings (Sec. 1.6, App. A) are essentially the same (the published Sec. 1.6 adds that small black rings "are irrelevant to the phase diagram").

## 0. Result

**Question** (the problem statement of PC-6469, quoted; this sentence was changed in the preparation of this submission). "Hold the scaled energy G₅E and the two scaled angular momenta G₅J₁ and G₅J₂ fixed as Newton’s constant G₅ tends to zero. The candidate spherical-horizon phases are Kerr–AdS₅ and Grey Galaxies, in which a central hole is surrounded by gas carrying angular momentum in one or both rotation planes. Beyond the limit of horizons small compared with the AdS radius, do any equilibrium configurations with a ring horizon, a ring surrounding a spherical hole, or a radiation-dressed version of either have larger leading entropy at the same charges?"

**Answer (partial result): no, for the configurations treated here.** None of them has more leading entropy than the Kerr–AdS₅/Grey Galaxy phase with the same charges, with or without gas. This is not a proof: the thin regime is a leading-order result, the fat regime is numerical, without rigorous error bounds. Let S*_K(q) be the entropy of the
Kerr–AdS₅/Grey Galaxy phase at charges q.

1. *Gas* [P, given the gas assumptions (G1)–(G4) and, for several horizons, the first law with one term for each]. The best entropy of a horizon family X with gas is S*_X(q)=sup_g S_X(q−g) over the gas cone E_g ≥ |J_g1|+|J_g2|. A maximum at a regular member has common T, Ω_i and |Ω_i| ≤ 1 for all components (for Ω_i: those whose J_i varies in the family). If S_X ≤ c S*_K for all bare members, then also S*_X ≤ c S*_K. So gas-dressed
rings and Saturns need no separate treatment (Lemmas 1, 2).
2. *Thin circular rings in a rotation plane* [M: leading order of the matched expansion; algebra P]. For every radius and every S² spin, Ω₁²−1=(1+2R²)/(R²(2+3R²))>0: S² rotation cannot bring Ω₁ below 1. S_ring/S*_K → 0 like the square root of the thickness, uniformly in the radius for the leading-order charges (for the true charges the uniformity is a scaling argument, Sec. 4.3), and is <1 for the leading-order formulas up to thickness 1/3 (Prop. 4). Thin rings of other shapes have at least one |Ω_i|>1 (a helical one can have the other |Ω_i| below 1), and S_ring/S*_K → 0 when the thickness goes to zero at fixed shape (Secs. 4.1, 4.2). [Note added in the preparation of this submission: the comparison of thin circular rings with S*_K at every radius (Prop. 4 with its Corollary) and the seed bound (3.1) are proved in the accepted Physics Commons submission #16532 (https://github.com/OpenRSI-Foundation/physics-commons/issues/16532); they are not claimed as new here (see Sec. 4.2).]
3. *Thin Saturns* [M; algebra P]. A thin circular ring in a rotation plane around any non-extremal Kerr–AdS₅ hole has |Ω_ring|>1, so the conditions "common T, Ω_i" and "|Ω_i| ≤ 1" cannot be met together (Prop. 5). S_c+S_r<S*_K for a thin enough ring around a fixed hole at fixed radius (Prop. 6). A very light and very large ring around a hole with Ω=1 acts like gas; such a Saturn is not in
equilibrium and approaches S*_K from below (Sec. 5.2).
4. *Fat rings and Saturns* [N]. I solved the Einstein equations numerically for stationary solutions with common T, Ω_i; 2359 solutions (2179 different parameter values) pass the accuracy cut of 6.2. None reaches S*_K:

| family | energies G₅E | largest S/S*_K computed | limit Ω₁ → 1 (infinite charge), extrapolated |
|---|---|---|---|
| rings with one spin | 0.0137–353 | 0.679 (at E=346) | ≈ 0.73 (0.70–0.76); computed strings up to 0.684 |
| rings with two spins (lines in a three-parameter family) | 0.0922–662 | 0.733 (at E=509) | ≈ 0.85 (0.76–0.87); computed strings up to 0.749 |
| black Saturns in thermal equilibrium | 0.0227–41.9 | 0.507 (at E=22.2); about 0.52 just outside the cut | not computed; about 0.6 expected for one spin, 0.7 for two |

   In the limit Ω₁ → 1 rings become infinitely long strings. On cooling they merge (by extrapolation, for Ω₂ up to some value between 1.165 and 1.2) with "Kerr membranes", for which S/S*_K=2r/(1+r²)<1 holds exactly. The estimated error of the ratio is about 1 % or less for the solutions that carry the conclusion (from tests of resolution and of the first law; no bound).

**Consequence.** None of the computed rings and equilibrium Saturns is a microcanonical phase: each has less entropy than the Kerr–AdS₅/Grey Galaxy phase with the same charges, with or without gas. For the members of these families between the computed ones this is an inference by interpolation (for two spins off by up to 11 % where I tested it at fixed κ, and by up to 20 % where a global fit predicts a line left out of it, against a margin of 26 %), beyond them by extrapolation. In particular I find no "grey black
ring".

**Relation to arXiv:2412.06904.** That paper compares small rings only. On large ones it says (App. A): "While we suspect that this conclusion also holds for large black rings, the lack of solutions for these objects stops us from reaching a definite conclusion here." (The conclusion meant is Ω>1, i.e. superradiant instability.) And: "It is possible that black ring
solutions play a key role in the phase diagram at these energies, and even that 'grey black ring' solutions exist at these energies. We leave clarification of this point to future work." Sec. 1.6: "Although our analysis of these points is not completely definitive, it appears that black rings - or black holes at the edge of a Gregory Laflamme instability - never
appear as dominant phases." The present result supports this expectation.

**What is not shown.** The fat regime rests on numerics without rigorous error bounds, on interpolation between solutions, and on the families connected to the thin rings; Ω₁>1 is an input of the code. Not covered (details in 6.7):
- a family with |Ω_i| ≤ 1 that is not connected to the computed ones;
- cold rings with two spins and nearly extremal S²; rings with two spins at E ≳ 200 away from the maxima; for one spin the growth of J₁ beyond the coldest rings is assumed;
- Saturns colder than the computed lines or with E ≳ 40; fat Saturns with unequal T or Ω_i (not equilibria; that they stay below S*_K is an argument, not computed);
- fat helical rings, fat multi-ring configurations, and horizons with hair (excluded by the gas assumption (G2)).

Known weak points of the numerics: at the ring with the largest ratio the Einstein equations hold locally to 2–5 % of R_ab only, and at some cold rings and around some Saturns the local error is of the order of R_ab itself (Sec. 6.2(3)); S and J are much less affected according to the other tests. My description of the limit Ω₁ → 1 differs from that of
arXiv:1412.5680 (Sec. 6.6), and I do not find the coldest ring of its M=10 plot at the κ given there (Sec. 6.2(6)).

Arguments marked [A] are physical arguments.

![S/S* against E for all computed solutions](fig_ratio.png)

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
  (arXiv:2305.08922, Sec. 1.3, around eqs. (1.8)–(1.9)).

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
∂E_X/∂S_I = T_I > 0, ∂E_X/∂J_{I,i} = Ω_{I,i}. This is the first law. For several components it is derived in hep-th/0702111 (with one rotation; two work the same way) for vacuum gravity in flat
space; the Hamiltonian derivation (variation of the Noether charge, one boundary term T_IdS_I+Ω_{I,i}dJ_{I,i} per horizon component) is local at each horizon and
is assumed here for AdS [A]. S_X(q) is the largest total horizon entropy among members with charges q (−∞ if there is none) and D_X the set of
charges that occur. A member is *regular* if all T_I>0 and the map from the family parameters to the component data (S_I,J_{I,1},J_{I,2})_I has full rank (a J_{I,i}
that vanishes on the whole family is left out), so that the entropy and the angular momenta of every component can be varied independently. Otherwise it is a *fold* (turning point) or extremal.
If all members of X have one common T and common Ω_i (the equilibrium Saturns of 6.5), only totals are needed, dE=TdS+Σ_iΩ_idJ_i, and *regular* means that the map to the totals (S,J₁,J₂) has full rank (a J_i that vanishes on the whole family is again left out); part (c) below then holds for the configuration as a whole.

**Lemma 1.** (a) The supremum of the leading entropy of "horizon in X plus gas" at total charges q is
S*_X(q) = sup{ S_X(q−g) : g ∈ C, q−g ∈ D_X }. It is C-monotone: S*_X(q+c) ≥ S*_X(q) for c ∈ C.
(b) If the sup is attained at a regular member, with charges q_h = q−g, then all components have the same T and the same Ω_i,
|Ω_i| ≤ 1 for i=1,2, E_g = |J_g1|+|J_g2|, and J_gi ≠ 0 only if Ω_i = sgn J_gi.
(c) If a component of a regular member has |Ω_{I,i}| > 1, then moving ε(1, sgnΩ_{I,i} e_i) from it to the gas changes the total leading entropy by
+ε(|Ω_{I,i}|−1)/T_I + O(ε²) > 0. The configuration is not a local maximum.
(The statements for a given i hold for the components whose J_{I,i} varies, and are void if there is none.)

Proof. (a) By (G2) charges add, by (G3) the total leading entropy is S_X(q_h), and by (G1) g ranges over C. Monotonicity: C+C ⊂ C.
(c) First law with dE_I = −ε, dJ_{I,i} = −ε sgnΩ_{I,i}.
(b) Moving dE (or dJ_i) between two components at fixed totals changes S by dE(1/T_I−1/T_K) (or −dJ_i(Ω_{I,i}/T_I−Ω_{K,i}/T_K)); both
signs are allowed, so T and then Ω_i agree. For c ∈ C the gas charges g+εc are allowed, so
0 ≥ −(ε/T)(c_E−Ω₁c₁−Ω₂c₂) for all c ∈ C; c=(1,±e_i) gives |Ω_i| ≤ 1. The gas charges (1−ε)g are also allowed, which gives
g_E−Ω₁g₁−Ω₂g₂ ≤ 0. But g_E−Ω·g = (g_E−|g₁|−|g₂|) + Σ|g_i|(1−Ω_i sgn g_i) is a sum of non-negative terms, so each vanishes. For families with J₂=0 the gas
charge J_g2 is fixed, and (1−ε)g is replaced by g−ε(g−(|g₂|,0,g₂)), which lies in C and gives E_g=|J_g1|+|J_g2| in the same way. ∎

*Extremal components.* If T_I=0 and |Ω_{I,i}|>1, the same transfer raises the entropy by O(√ε), because the energy above extremality grows by
ε(|Ω|−1) at first order and S−S_ext ∝ √(energy above extremality) for positive heat capacity.

*Turning points [A].* At a fold the direction −ε(1,sgnΩ e_i) may point out of the image of the family, and then (b) and (c) do not apply. For one ring with Ω>1 everywhere on the family,
the largest entropy of "member plus gas" at fixed q sits at a fold or at the edge of the family, so this case matters. There one has to leave the stationary family. Two arguments:

(i) *First law for arbitrary perturbations.* The relation δE=Σ_I(T_IδS_I+Σ_iΩ_{I,i}δJ_{I,i}) is not restricted to neighbouring stationary solutions. Hollands and Wald (arXiv:1201.0463, Sec. 2) derive 0=δM−ΣΩ_AδJ_A−(κ/8π)δA for every
one-parameter family of metrics through the stationary one. If there are initial data near the configuration for which all δS_I and δJ_{I,i} can be chosen freely, the proofs of (b) and (c) go through at folds as well: a configuration with unequal T or Ω_i, or with some |Ω_{I,i}|>1, is not a local
maximum of the total horizon area among data with the same total charges, and by the area theorem the evolution of the better data does not lose the gain. Assumed here: the existence of such data, and the identity for AdS boundary conditions and several horizons (it is derived in arXiv:1201.0463 for one horizon in asymptotically flat vacuum gravity).

(ii) *Canonical energy.* Green, Hollands, Ishibashi and Wald (arXiv:1512.02644, Theorem 1) prove: if the horizon Killing field K of an asymptotically AdS black hole (d ≥ 4; no assumption on the horizon
topology) is spacelike at some point outside, there is a perturbation with compactly supported initial data near that point and canonical energy 𝓔_K<0. |Ω_i|>1 makes K spacelike near
infinity. For this perturbation δE=δJ_i=δA=0, and the identity 𝓔_K = δ²E−ΣΩ_iδ²J_i−(κ/8πG)δ²A (arXiv:1201.0463, "Second variations and canonical energy") gives δ²A>0 when
δ²E=δ²J_i=0: the horizon area is not a local maximum at fixed charges among all initial data, at a fold or elsewhere. Assumed here: the identity in AdS, the existence of a second-order perturbation with δ²E=δ²J_i=0, and one K for all components.

So "a horizon component with |Ω_i|>1 is never a local entropy maximum" is [P] for regular members and components whose J_{I,i} varies in the family, and [A] at folds (for thin Saturns see also 5.1). The entropy comparison (B) below does not use this at all.

**Lemma 2 (comparison principle).** If S_X(q) ≤ S*_K(q) for every bare configuration in X (S*_K: Kerr–AdS₅ family), then
S*_X(q) ≤ S*_K(q) for all q. Proof: S_X(q−g) ≤ S*_K(q−g) ≤ S*_K(q). ∎ In the same way S_X ≤ c S*_K for all bare members with a constant c gives S*_X ≤ c S*_K.
If S_X < S*_K for every bare member, the sup may still equal S*_K, but then it is not attained, so no configuration of X plus gas reaches S*_K.
So gas-dressed rings and Saturns need no separate treatment: it is enough to compare bare ones. The same is true for rings, Saturns and holes whose centre of mass moves (the "revolving black holes" of arXiv:2305.08922, Sec. 1):
the motion adds charges with ΔE ≥ |ΔJ₁|+|ΔJ₂|, a vector of C, and no leading entropy.

**What has to be decided.** (A) Is there a ring, or a Saturn with common T and Ω_i, with |Ω₁|,|Ω₂| ≤ 1? If not, no ring horizon
occurs in microcanonical equilibrium ([P] for regular members, [A] at folds). (B) Is S_X(q) < S*_K(q) for all bare X in equilibrium, i.e. with common T and Ω_i? If yes, no such X adds a phase, whether or not (A) holds. Saturns with unequal T or Ω_i are
stationary but not in equilibrium; by Lemma 1(b) (at folds [A]) they are not entropy maxima. They are discussed in 5.2 and 6.5.

## 3. S*_Kerr is the entropy of the phases of arXiv:2412.06904

**Proposition 3.** For δ := E−|J₁|−|J₂| > 0 the sup defining S*_K(q) is attained, at (0) the bare hole with |Ω₁|,|Ω₂| ≤ 1,
or (1) a hole with one |Ω_i|=1 plus gas with E_g=|J_gi| (rank 2), or (2) a hole with |Ω₁|=|Ω₂|=1 plus gas (rank 4).

Proof [P]. (S,J₁,J₂) are global coordinates on the family: with A=(r²+a²)/Ξ_a and k=2πJ₁/S one has A²−(r²−1)A=r²(1+k²) and A ≥ r², so ∂ln A/∂ln r|_k = 2(A+1)/(2A+1−r²) > 1, the same holds
for b, and S=π²A_aA_b/(2r) gives ∂ln S/∂ln r > 1 at fixed J_i/S. So every member with T>0 is regular. Every hole obeys E>|J₁|+|J₂|, so {g} = C ∩ (q−C) is compact, and charges are bounded; since m ≥ a²/2 for all r, E → ∞ as
|a| → 1 or |b| → 1, so the limits |a|,|b| → 1 are excluded. At the edge r → 0 T ≥ 0 means a²b² ≤ r⁴(1+2r²+a²+b²), so S → 0 there. The sup is therefore attained on the closure of the family (S>0, T ≥ 0) or at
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

d𝒮/dδ = 1/T with T decreasing in a, so 𝒮 is convex with 𝒮(0)=0 and hence superadditive. [Note added in the preparation of this submission: this lower bound by the b=0 seed with gas is the same seed bound as in the accepted Physics Commons submission #16532 (https://github.com/OpenRSI-Foundation/physics-commons/issues/16532) (there stated for J₁ ≥ 4D²/π with D = E−J₁−J₂); it is not claimed as new here.]

**Lemma 4 (absolute margin) [P].** Let X be any configuration with one temperature T=κ/2π and angular velocities Ω_i, charges J₁ ≥ Ĵ(δ), J₂ ≥ 0,
δ=E−J₁−J₂ > 0, and grand potential Φ=E−TS−Ω₁J₁−Ω₂J₂. Put W := Φ+(Ω₁−1)J₁+(Ω₂−1)J₂ = δ−TS. Then

    κ ≥ 2:   S*_K(q)−S ≥ [W − (π/8) a_T]/T,   a_T ∈ (0,1] the root of (1+a)/√a = κ  (a_T ≤ 4/κ²);                                 (3.2)
    κ < 2:   S*_K(q)−S ≥ π[W − (1/π−T)S − π/8].                                                                          (3.3)

The *margin* m of X is the bracket in (3.2) for κ ≥ 2 and the bracket in (3.3) for κ < 2. So m > 0 implies S < S*_K.

Proof. A convex function lies above its tangents. The tangent of 𝒮 at the seed hole of temperature T ≥ 1/π is (δ'−Φ_T)/T with Φ_T = δ−T𝒮 at that seed, and (1.1)
gives Φ_T = πa(3+a)/(8(1−a)) − πa(1+a)/(4(1−a)) = πa/8. So S*_K ≥ 𝒮(δ) ≥ (δ−πa_T/8)/T, and S = (δ−W)/T. For κ<2 use the limit a → 1:
𝒮(δ) ≥ πδ−π²/8. Finally κ=(1+a)/√a gives √a ≤ 2/κ. ∎
In particular, if Φ>0, Ω₁>1, J₁ ≥ Ĵ(δ), and Ω₂ ≥ 1 or J₂=0, then S<δ/T, and for κ>2 (3.1) gives S/S*_K < (2/κ)√(1+π/(2δ)).                      (3.4)

**Lemma 5 (cold branches) [P].** (a) A Kerr–AdS₅ hole with |Ω₁|,|Ω₂| ≤ 1 has κ* = 2πT* ≥ 1, and κ* ≥ 2 if a=0 or b=0. (b) Put T₀ = 1/π if J₂=0 and T₀ = 1/(2π) otherwise. Let a curve of configurations,
each with one temperature T and angular velocities Ω_i, have fixed E and J₂ and increasing J₁>0. If T < Ω₁T₀ on the curve, then S−S*_K(E,J₁,J₂) strictly decreases along it.

Proof. (a) Let a,b ≥ 0. κ* = r(1+r²)[1/(r²+a²)+1/(r²+b²)]−1/r decreases with a and b, and Ω_i ≤ 1 means a,b ≤ min(r²,1) (Sec. 1.1). For r ≤ 1 insert a=b=r²: κ* ≥ 1/r ≥ 1; with b=0: κ* ≥ r+1/r ≥ 2. For r ≥ 1
insert a=b=1: κ* ≥ 2r−1/r ≥ 1; with b=0: κ* ≥ 2r ≥ 2. (b) The first law with dE=dJ₂=0 gives dS/dJ₁ = −Ω₁/T. By Prop. 3 S*_K(q) is attained by a hole with |Ω*_i| ≤ 1 and gas g, and T* ≥ T₀: if J₂=0, the hole has
b=0, because by Lemma 1(b) J_g2 ≠ 0 needs Ω*₂=sgn J_g2, and J_h2 has the sign of Ω*₂, so J_h2+J_g2=0 forces both to vanish. Keep g and add h>0 to J₁ of the hole: S*_K(E,J₁+h,J₂) ≥ S*_K−Ω*₁h/T*−O(h²) ≥ S*_K−h/T₀−O(h²).
So the upper right derivative of S−S*_K is at most −Ω₁/T+1/T₀ < 0. S*_K is upper semicontinuous (maximum over a compact set that varies continuously with q), so S−S*_K has no upward jumps from the left and is strictly decreasing. ∎
The ratio falls too as long as S<S*_K: d ln(S/S*_K)/dJ₁ ≤ −Ω₁/(TS)+1/(T₀S*_K) < 0.
(`code/check_cold_lemma.py`.) Use: suppose that at fixed (E,J₂) a family of rings has a fold at the smallest J₁ and that J₁ grows monotonically away from it. On each side S*_K−S is then larger than at the fold as long as κ < 2Ω₁ (J₂=0) or κ < Ω₁
(J₂≠0) holds along the way.

## 4. Thin rings, singly and doubly spinning

### 4.1 No thin ring in a rotation plane has |Ω₁| ≤ 1 [M; algebra P]
A thin ring is a boosted black string bent into a circle of radius R; with S² rotation it is a boosted Kerr string (mass per
length µ, spin parameter χ ∈ [0,1), i.e. rotation parameter µχ of the S²). At leading order the string enters only through its effective stress tensor
(ρ = µ, P = −µ/2), which does not depend on χ (arXiv:0806.1954, p. 22, notes that S² rotation does not affect the equilibrium). At
fixed T and χ the free energy is F ∝ √(−det h)·|K|, with h the induced metric on (t,φ₁) and K = ∂_t+Ω₁∂_φ₁. Equilibrium: dF/dR=0 (at fixed T and Ω₂, which is the same as fixed T and χ, because Ω₂/T depends on χ only).
In AdS₅ −det h = R²(1+R²) and |K|² = 1+(1−Ω₁²)R². If |Ω₁| ≤ 1 both increase with R (the first strictly), so dF/dR>0: there
is no equilibrium. Solving dF/dR=0 gives, for all R and all χ,

    Ω₁² − 1 = (1+2R²)/(R²(2+3R²)) > 0.                                                                               (4.1)

Charges with χ (`code/check_thin_ring.py`, first law verified symbolically, dE=TdS+Ω₁dJ₁+Ω₂dJ₂):

    M, J₁ as in (1.3);   J₂ = 2πRµ²χ√(2+3R²);   S = 4π²µ²R√(2+3R²)(1+√(1−χ²));   Ω₂ = √((1+R²)/(2+3R²)) χ/(2µ(1+√(1−χ²))).

So S² rotation cannot bring Ω₁ below 1 in the thin regime. The family has no fold: with x=R²,

    d ln(M/J₁)/dx = −(1+7x+9x²)/[x(1+x)(1+3x)(2+3x)] < 0,   ∂(M,J₁,J₂)/∂(R,µ,χ) = −12π³µ³R³√(1+R²)(1+7R²+9R⁴)/√(1+3R²) ≠ 0

(`code/check_folds.py`), so every thin ring is a regular member (for T>0 the maps to (M,J₁,J₂) and to (S,J₁,J₂) have full rank together, by the first law) and by Lemma 1(c) none is a local entropy maximum. (At χ=1 the formulas still hold and the extremal remark of Sec. 2 applies, but there is no regular extreme AdS₅ ring with two rotation symmetries, arXiv:1808.02727; that the
expansion is uniform for χ → 1 is not shown.)
Several thin rings at mutual distances d ≫ √(r₀R) do not influence each other's equilibrium at leading order, so (4.1) holds for each of them [M]. (At smaller d the attraction ~r₀/d² competes with the leading force per unit length, ~√(1+R²)/R.
If all rings are circles in rotation planes and have the same K with |Ω₁|,|Ω₂| ≤ 1, equilibrium is still excluded for all d ≫ r₀: the mutual attraction is an internal force and changes d ln F/d ln λ under a common
dilation only by a relative O(r₀/d), while d ln F_i/d ln λ ≥ 1 for each ring.) Beyond these remarks multi-ring configurations are not treated.

*Finite thickness does not spoil Ω₁>1 [A].* Ω₁−1 ≈ 1/(3R²) becomes small for R → ∞, so one must check that relative corrections O(ε) cannot flip its sign. For |Ω₁| ≤ 1 the
force is not small but of order one: d ln[(−det h)|K|²]/d ln R² = 1 + R²/(1+R²) + (1−Ω₁²)R²/|K|² ≥ 1, and corrections of relative size O(ε) cannot balance it.
Equivalently (Ω₁²−1)R² = (1+2R²)/(2+3R²) lies in [1/2,2/3] and changes by a relative O(ε). This is an order-of-magnitude argument; see 4.3 for the uniformity in R and Sec. 6 for solutions.

*How much support is missing [M; algebra P].* A ring with |Ω₁| ≤ 1 can exist if something holds it, e.g. a strut: let the angle around the axis of the S² rotation, on the disk inside the ring, be 2πe^{−L/2} with L<0 (an angle excess). The disk is then a membrane of
tension −(e^{−L/2}−1)/4 (G=1) with free energy −(e^{−L/2}−1)πR²/4 for every Ω₁, Ω₂, and dF/dR=0 becomes (`code/check_thin_ring.py`)

    Λ := ½(κ+√(κ²+Ω₂²)) (e^{−L/2}−1) = (1/2R) d/dR[R√(1+R²)|K|],   |K|² = 1+(1−Ω₁²)R².                                (4.1a)

For Ω₁=1 the right side is (1+2R²)/(2R√(1+R²)) > 1, and for |Ω₁|<1 it is larger (smallest value over R: 1.27 for Ω₁=0.9, 1.73 for Ω₁=0). So in the whole range |Ω₁| ≤ 1 the missing force, in units of the ring's own tension, is of order one and nowhere small. (The excess angle itself, 4πΛ/(κ+√(κ²+Ω₂²)), goes to zero for thin rings, κ → ∞.) In 6.6 this is continued to fat rings.

*Strings of any shape.* The result is not special to circles in a rotation plane. Let a closed string with profile z(σ) ∈ C² (|z|²=r², embedding coordinates) rotate rigidly with
K=∂_t+Ω_i∂_φ_i, |Ω_i| ≤ 1. Its free energy is F ∝ ∫dσ √(−det h)|K| with −det h = |K|² z'·z' + (K·z')², |K|² = 1+Σ(1−Ω_i²)|z_i|² and
z'·z' = |z'|²−(z·z')²/(1+|z|²). Under the dilation z → λz, λ>1, each of |K|², z'·z' and (K·z')² does not decrease and z'·z' strictly increases (`code/check_thin_ring.py`), so
dF/dλ>0 and there is no equilibrium. Helical, tilted or non-circular thin rings with |Ω₁|,|Ω₂| ≤ 1 are therefore excluded too, at leading order.
(Helical rings with one |Ω_i| < 1 do exist, e.g. winding (1,2) at R₁=R₂=10 has Ω=(0.99678,−1.00650); at least one |Ω_i| exceeds 1 in all 400 cases of `code/check_helical.py`. These are my own solutions of both radial equations. arXiv:1012.5081, where helical blackfolds in (A)dS were introduced, sets |Ω_i|=n_iΩ; with this restriction
the two radial equations have no common solution in AdS₅ for windings n₁≠n₂, same script.) (The order-one lower bound on the
imbalance was shown for circles only; for a folded radial string of length r with Ω₁=Ω₂=1, d ln F/d ln λ = r/(√(1+r²) arcsinh r) falls like 1/ln r.)

### 4.2 Thin rings lose to the Grey Galaxy [M; inequality P]
**Proposition 4.** Let ε = r₀√(1+R²)/R (≈ r₀/R for R ≪ 1, ≈ r₀ for R ≫ 1). For all R>0, all χ ∈ [0,1] (actual rings: χ<1) and all ε ≤ 1/3 the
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

**Corollary (dressed thin rings).** Let S*_ring(q) be the supremum of the leading entropy of a thin ring in a rotation plane with ε ≤ ε₀ ≤ 1/3 plus gas at total charges q. By Lemma 2 S*_ring(q) ≤ c(ε₀) S*_K(q) with c(ε₀)² = 1.22·max(2.29ε₀, 6.31ε₀²) from (4.2) (c = 0.53 for ε₀=0.1) [P for the
leading-order charges]; numerically c is the number in the table, c = 0.257 for ε₀ = 0.1 (the ratio grows with ε at fixed R and χ) [N]. So no "ring Grey Galaxy" wins in the thin regime.
[Note added in the preparation of this submission: Prop. 4 with this Corollary is the thin-ring comparison of the accepted Physics Commons submission #16532 (https://github.com/OpenRSI-Foundation/physics-commons/issues/16532). That submission proves, within the leading Grey Galaxy thermodynamics and for the leading-order thin-ring charges with S² spin, that thin circular rings lie strictly below the Grey Galaxy entropy at every radius when µ < 1/30 and µ/R < 1/200 (µ as in Sec. 4.1, r₀ = 2µ), with co-rotating gas allowed on the ring. Prop. 4 and the Corollary are not claimed as new here; they are kept as a cross-check, with a wider formal range (ε ≤ 1/3) and an explicit rate O(√ε).]

*Thin rings of any shape, r₀ → 0 [M].* Take any closed string (helical, several rings, …) of fixed shape and let r₀ → 0, so that all charges are O(r₀) and S=O(r₀²). E−|J₁|−|J₂| is the charge of L=∂_t±∂_φ₁±∂_φ₂, which has L²=−1 everywhere in AdS₅, and the string stress tensor
(ρ=µ, P=−µ/2) obeys the dominant energy condition strictly, so δ ≥ c₁r₀ with c₁>0. If |J₁| or |J₂| is at least Ĵ(δ)=O(r₀²), (3.1) gives S*_K ≥ 𝒮(δ) ≥ c₂r₀^{3/2}; otherwise
both are O(r₀²), so J_i²/E³ → 0, and a slowly rotating small hole with the same charges has S ≥ c₂r₀^{3/2}. In both cases S_ring/S*_K = O(√r₀) → 0. For helical rings I evaluated the
leading-order formulas at thickness 0.1: S/S*_K ≤ 0.215 in 400 random cases (`code/check_helical.py`) [N]. Fat helical rings are not treated.
[M]: the charges are those of leading order; the size of the corrections for actual rings is the subject of 4.3. Beyond ε ≈ 0.1 the table only describes the leading-order
formulas (in flat space no ring exists for ε = 1/(8j²) > 4/27 at given (M,J)); there the numerical solutions of Sec. 6 replace them.
For long rings with κ>2, (3.4) gives S/S*_K < (2/κ)√(1+π/(2δ)) without any expansion in the thickness, which is below 1 for κ > 2√(1+π/(2δ)); its inputs are Φ>0, Ω₁>1, J₁ ≥ Ĵ(δ), and Ω₂ ≥ 1 or J₂=0. The first three hold for all numerical rings of Sec. 6
(J₁ ≥ 2.7 Ĵ(δ)).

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

This is a scaling argument [A], not a proof with explicit remainders. The table below supports it for R ≤ 5.8, and in 6.6 the limit problem R=∞ is solved numerically.

*Size of the corrections.* To reverse Proposition 4 at ε = 0.1 the exact S_ring/S*_K would have to exceed its leading value by a factor 3.9. The actual corrections are
much smaller:
(i) R → 0, exact: the Emparan–Reall ring (hep-th/0608012, Sec. 3) has j² = (1+ν)³/(8ν), a_H = 2√(ν(1−ν)); at equal (M,J) ε = ν/(1+ν)³ and
the area is (1+ν)√(1−ν²) times its leading value: 1.14 at ε = 0.1 and 1.30 at the cusp ε = 4/27.
(ii) Published M=10 rings (table in 1.5, R = 1.66–1.91): 1.24 to 1.34 for ε = 0.12 to 0.21 on the thin branch (`code/check_text_numbers.py`). At the thinnest point (ε = 0.12) the area of my own ring with the same (E,J) is 2.2 % smaller than the one
read off the plot (6.2, test 6), which gives 1.21 instead of 1.24.
(iii) Own numerical rings (Sec. 6) with ε ≤ 0.1, compared with the leading-order formulas at the same (E,J) (`code/thin_own.py`) [N]:

| R | rings | ε | S/S_lead | (S/S_lead−1)/ε | largest S/S*_K |
|---|---|---|---|---|---|
| 0.200–0.489 | 19 | 0.069–0.100 | 1.086–1.142 | 1.25–1.42 | 0.293 |
| 0.503–0.967 | 10 | 0.071–0.100 | 1.097–1.154 | 1.36–1.54 | 0.291 |
| 1.017–1.929 | 25 | 0.065–0.100 | 1.111–1.162 | 1.54–1.72 | 0.288 |
| 2.055–2.993 | 26 | 0.059–0.100 | 1.107–1.171 | 1.72–1.83 | 0.281 |
| 3.012–3.941 | 13 | 0.057–0.097 | 1.106–1.173 | 1.78–1.87 | 0.268 |
| 4.070–5.827 | 11 | 0.056–0.091 | 1.106–1.166 | 1.82–1.90 | 0.250 |
| ∞ (limit solutions, 6.6) | 7 | 0.055–0.092 | 1.105–1.170 | 1.86–1.92 | 0.248 |

So S/S_lead = 1+cε with c between 1.25 and 1.9, slowly increasing with R and levelling off, and S/S*_K ≤ 0.293 for all of them.
Status of "S_ring < S*_K for actual thin rings with ε ≤ 0.1" (J₂=0): [M] for ε → 0 at any R; exact for R → 0; [N] at the sampled points, whose ranges are those of the table (they do not fill the rectangle 0.2 ≤ R ≤ 5.8, ε ≤ 0.1: no own ring has ε < 0.055), and for R → ∞ at the limit solutions of 6.6; between these points, for
smaller ε and for 0 < R < 0.2 it is interpolation with the [M] limit S/S_lead = 1+cε and the exact flat limit [A]. The solver, the data and their tests are described in Sec. 6. Rings with S² rotation at finite thickness are treated in 6.4.

## 5. Thin black Saturns

### 5.1 Equilibrium conditions around an arbitrary Kerr–AdS₅ hole [M; algebra P]
Take any non-extremal Kerr–AdS₅ hole (r₊,a,b), no assumption on its T or Ω_i, and a thin ring (with or without S² rotation) in the
plane θ=π/2 at Boyer–Lindquist radius r²=x>x₊=r₊². (The other plane is the same with a↔b.) On this plane, with
Ω the ring's angular velocity in the frame non-rotating at infinity,

    −det h = (x−x₊) q(x)/Ξ_a²,   q = x+1+a²+x₊ − b²(x₊+a²)(1+x₊)/(x₊(x+b²)),
    |K|² = 1 + (1−Ω²)(x+a²)/Ξ_a − 2m(1−aΩ)²/(Ξ_a²(x+b²)).

(Verified in `code/check_kerr_ads_ring_potential.py`, where the metric itself is checked to satisfy R_ab=−4g_ab.) q is increasing, and q(x₊)>0 is
the condition T>0, so −det h is positive and strictly increasing outside the horizon. For |Ω| ≤ 1 both x-dependent terms of |K|² are non-decreasing. Equilibrium requires d[(−det h)|K|²]/dx = 0 with |K|²>0, impossible for |Ω| ≤ 1:

**Proposition 5.** A thin circular ring in equilibrium in a rotation plane around any non-extremal Kerr–AdS₅ hole has |Ω_ring|>1. In particular the conditions "common T, common Ω_i"
and "|Ω_i| ≤ 1" cannot be met together by a thin black Saturn of this kind, so no such Saturn is in thermal equilibrium with |Ω_i| ≤ 1. ∎

The force imbalance is again of order one, (x−x₊) d ln[(−det h)|K|²]/dx ≥ 1 for |Ω| ≤ 1, so O(ε) corrections cannot restore equilibrium (the coupling of the S² spin to the frame
dragging is one of these O(ε) corrections). Off-plane and helical orbits c₁∂_φ₁+c₂∂_φ₂ at any (r,θ): d ln[(−det h)|K|²]/d ln r > 0 for |Ω_i| ≤ 1 in 2.4·10⁵ random
cases [N] (`code/check_folds.py`).

*Local maxima.* (Thin Saturns as in Prop. 5.) At a regular member Lemma 1(c) applies and no thin Saturn is a local entropy maximum (with the first law for several components, [A] in Sec. 2). At fixed hole the thin-ring family does have folds (extrema of M_r/J_r, e.g. at
x/r₊² = 4.03 for r₊=0.1, a=b=0). There exchange with the *hole* helps, as long as the ring is light. If some |Ω_{c,i}|>1, the hole itself sheds J_i to the gas. If |Ω_{c,i}| ≤ 1, change r₀ → (1−e)r₀ at fixed x and give the charges to the hole; both signs of e are allowed, and
dS/de = (M_r−Ω_{c,1}J_r)/T_c + O(r₀²) with M_r−Ω_{c,1}J_r ≥ M_r−Ω_rJ_r = 2F_r > 0 of order r₀. So for r₀ → 0 at fixed hole and radius (M_r ≪ E_c) no thin Saturn is a local maximum [M]. For a ring that is not light compared with the hole the O(r₀²) terms matter, and at a fold only the argument [A] of
Sec. 2 remains. The entropy comparison (B) does not depend on this.

The physical reason is simple: for |Ω| ≤ 1 the centrifugal force never exceeds the AdS attraction, and tension and the attraction of the
central hole act in the same inward direction.

### 5.2 Entropy
**Proposition 6 [M; inequality P].** Fix the hole (T_c>0) and the ring radius and let r₀ → 0. Then S_c+S_r < S*_K(q_c+q_r) for r₀ below a bound that depends on hole and radius.
Proof. The reaction of the hole changes the total charges at fixed (S_c,J_c) only at order r₀², below the terms of order r₀ used here. To leading order the free energy of the ring is, with κ_r=2πT_r, D=√(−det h) and Ω_{r,2} the angular velocity of the S² relative to the local frame,

    F_r = πD|K|/(2(κ_r+√(κ_r²+Ω_{r,2}²))) = T_rS_r+Ω_{r,2}J_{2r},   M_r = 2F_r+Ω_rJ_r,   J_r = −∂F_r/∂Ω_r = F_r (K·∂_φ)/|K|²

(F_r is homogeneous of degree −1 in (T_r,Ω_{r,2}); without S² spin F_r = D|K|/(8T_r) = T_rS_r; the dragging of the S² by the hole adds a term O(r₀²) to M_r, which does not matter below). So F_r, M_r, J_r = O(r₀), and with µ, χ as in 4.1 S_r/F_r = 4πµ(1+√(1−χ²))/|K| = O(r₀), |J_{2r}|/F_r = 2µχ/|K| = O(r₀). If some
|Ω_{c,i}|>1, then by Lemma 1(c) there is g ∈ C with S_K(q_c−g) > S_c, and S*_K(q_c+q_r) ≥ S_K(q_c+q_r−g) → S_K(q_c−g) as r₀ → 0, while S_r → 0. If |Ω_{c,i}| ≤ 1, the frame dragging
ω_d(x) = −g_tφ/g_φφ decreases in modulus from |Ω_{c,1}| ≤ 1, so K·∂_φ = g_φφ(Ω_r−ω_d) has the sign of Ω_r, and M_r−|J_r| = 2F_r+(|Ω_r|−1)|J_r| ≥ 2F_r. Let the gas carry (|J_r|+|J_{2r}|, J_r, J_{2r}) and give the rest,
δ_r = M_r−|J_r|−|J_{2r}| ≥ 2F_r−|J_{2r}| > 0, to the hole: S*_K(q_c+q_r) ≥ S_K(E_c+δ_r,J_c) ≥ S_c+δ_r/T', where T' is the largest temperature of the holes (E,J_c) with E_c ≤ E ≤ E_c+δ_r. Since S_r/F_r and |J_{2r}|/F_r are O(r₀), this exceeds S_c+S_r for small r₀. ∎
(For |Ω_{c,i}| ≤ 1 the argument needs δ_r to be small, not J_r. So it also holds for r₀ → 0, R → ∞ at fixed J_r [M; that the reaction of the hole is small uniformly in R is a scaling argument as in 4.3, A]. `code/check_prop6.py` checks the formulas in pure AdS and, for |Ω_{c,i}| ≤ 1 and both signs of J_{2r}, the inequality S_c+S_r<S*_K at µ=10⁻⁴ of the smallest length: no violation in 285265 equilibria, half of them around holes with r₊<0.7. Holes with |Ω_{c,i}|>1 and R → ∞ at fixed J_r were tested in review 9c with its own code, also without a violation, `reviews/review9c_final.md`.)

*Finite thickness: only the test-ring formulas [N].* I evaluated the leading-order formulas (no reaction of the hole) at finite ε = r₀/min(R/√(1+R²), 1, distance to the hole)
(`code/scan_thin_saturn.py`; r₊ from 10⁻³ to 10², 1−|a| and 1−|b| down to 10⁻⁵, x/r₊²−1 from 10⁻³ to 10⁸, co- and counter-rotating rings, χ ∈ [0,1], ε ≤ 0.3).
All sampled equilibria have Ω_ring>1 and S_c+S_r < S*_K:

| ε | 0.03 | 0.1 | 0.2 | 0.3 |
|---|---|---|---|---|
| worst case of (S*_K−S_c−S_r)/S_r (differential evolution over r₊,a,b,x) | 6.4 | 2.75 | 0.88 | 0.25 |

For ε=0.03 the worst case is r₊ → 0, i.e. a bare ring (1/0.135−1=6.4). The worst cases for ε ≥ 0.1 also lie at the edge of the sampled box, a → −1 and x → ∞. There, with λ=2m/(x(1+a)²) fixed and X²=x/(2(1+a)) → ∞, one has −det h → X⁴, |K|² → 1−λ−2(Ω−1)X² with λ ∝ X⁻², so equilibrium gives
|K|²=(1−2λ)/3, and with 𝒮(δ) → πδ

    S*_K/S_r → (√3/16)(3s+1/s)/r₀,  s=√(1−2λ),   smallest value 3/(8r₀) at λ=1/3                                       (5.1)

(`code/check_text_numbers.py`). In this corner the ring carries almost all the energy (E_c/M_r → 0), but the hole still changes |K|² at the ring at order one (from 1/3 to 1/9). The
back-reaction on such a hole is not controlled by a small parameter, so this table is a statement about the formulas and **not** about actual Saturns of finite thickness. For actual thin Saturns I claim Proposition 5
and Proposition 6 (r₀ → 0 at fixed hole and radius); finite thickness is treated with full numerical solutions in Sec. 6.
(Scan details: `scan_thin_saturn.py 240000 12`; 87334 equilibria, none lost to rounding; the evolution search has χ=0; "distance to the hole" is (√x−r₊)/√(1+x).)

*Remark [M; uniformity in R: A].* In the region of the rank-2 Grey Galaxies (J₂ carried by the hole) the bound S*_K is approached but not attained by thin Saturns (in that of the bare Kerr–AdS₅ holes, too, trivially, when the charges of the ring go to zero): with an Ω_c=1 hole and r₀ → 0, R → ∞ at fixed ring
charge J_r, the ring has M_r−J_r ~ J_r/R² → 0 and S_r → 0, i.e. it acts like the J₁ gas, and S_c+S_r → S*_K from below (see the end of the proof of Prop. 6). This is the AdS version of what hep-th/0702111 argues in flat space (the entropy at fixed (M,J) is bounded by that of the static hole and approached by Saturns with
a nearly static hole and a very thin, light ring that carries J). Such a Saturn is not in equilibrium: the ring has Ω_r>1 and T_r → ∞, the hole Ω_c=1. The two are not degenerate beyond leading order [A]: a classical ring needs
r₀ ≳ G^{1/3}, and G J_r ~ r₀R⁴ fixed then gives R ≲ G^{−1/12}, so M_r−J_r ≳ G^{−5/6}, much more than the ~G^{−1/2} of the gas with the same J (Sec. 1.3). In the rank-4 region a single thin
ring in a rotation plane cannot carry both gas charges: for (E,J₁,J₂)=(11,5,5), S*_K=2.94 (rank 4), while every hole with J₂=5 has E−|J₁|−|J₂| ≥ 1.89 > 1 (`code/check_text_numbers.py`). A light helical ring (Sec. 4.1) or two rings in orthogonal planes can, and then S*_K is approached from below there
as well: with a hole at Ω_c1=Ω_c2=1 and a ring of winding (1,2) and radius 5, 10, 20 the ratio at these charges is 0.765, 0.941, 0.985 (`code/check_helical.py`).

## 6. Fat rings and fat black Saturns [N]

Everything in this section is numerical unless a line carries another label. For doubly spinning rings and for black Saturns in AdS₅ whose size is comparable with the AdS radius I found no published
construction, so I computed them. For singly spinning rings the solutions of arXiv:1412.5680 serve as an external check.

### 6.1 Method
*Equations.* R_ab + 4g_ab − ∇_(aξ_b) = 0 with ξ^a = g^{bc}(Γ^a_bc − Γ̄^a_bc) (Einstein–DeTurck; Γ̄: reference metric), as in arXiv:1412.5680. A solution solves the vacuum equations
if ξ=0, which is monitored.

*Ansatz.* All solutions are stationary with two rotation symmetries and one horizon Killing field K=∂_t+Ω₁∂_ψ+Ω₂∂_φ for all horizon components, i.e. common T and Ω_i. The reflections ψ → −ψ and φ → −φ (with the signs of Ω_i, J_i) allow Ω₁>0, Ω₂ ≥ 0. I use ring coordinates of
global AdS₅, in which horizons, axes and infinity are coordinate lines:

    ds² = W⁻²{ −V²H T dt² + 4a²[ (y²−1)P₁e₁² + (1−x²)P₂e₂² + A dy²/((y²−1)H) + B dx²/(1−x²) + 2F dx dy ] },
    W = x(1+a²)−y(1−a²),  V = x(1−a²)−y(1+a²),  e₁ = dψ−H W₁dt,  e₂ = dφ−H W₂dt+(y²−1)Q e₁,

with nine functions (T,P₁,A,B,P₂,F,W₁,W₂,Q) of (x,y) (seven for Ω₂=0). H=1−b(x,y) vanishes at the ring horizon y=y_h: b=(W/W_h)⁴[(W_h+ca²)/(W+ca²)]³ with W_h=W(x,y_h) and c=4, so b=O(W⁴) at infinity W=0. T=P₁=A=B=P₂=1, F=Q=0, H=1 is AdS₅. For a Saturn H has a second zero at the hole horizon
u=u_c, u=−a²(x+y)/(x−y), and a fourth patch in polar coordinates (u, cos²θ) covers the neighbourhood of the hole. For rings the unknowns are the logarithms of T,P₁,A,B,P₂ and the other functions themselves.

*Discretisation.* Two patches (ring) or four patches (Saturn), Chebyshev collocation in x and y, C⁰ and C¹ matching; horizons and axes are regular singular lines without boundary conditions; Dirichlet conditions at infinity.
The grids are graded: τ=t/(t+p(1−t)) in the radial direction between horizon and axis or infinity, with p adapted to the size of the ring, and the same type of map in x (`graded`, `graded_out`, `rad` in `ringsolve.py`; the parameters of every run are in `data/runs.txt`, those of every stored
metric in its file). Newton's method with exact Jacobians from automatic differentiation; 8000–24000 unknowns, 3–10 iterations. κ=2πT and Ω_i are input. S and J_i come from horizon integrals.
Ω₁>1 is built into the parametrisation (log(Ω₁−1) is the path variable), so the runs by themselves do not test whether rings with Ω₁ ≤ 1 exist; see 6.6 and 6.7.

*Reference metric.* The first rings (small and hot) use an analytic one: a boosted flat ring blended into AdS₅, with exact κ. On each further step the reference metric is the previous solution, transported to the new κ, Ω_i and grid; where ξ² then exceeds 10⁻³, the step is solved again with its own result as reference (option POL in `data/runs.txt`). Transport is
needed for cold and for long rings. It has a trap: interpolation leaves small conical defects on the axes of the reference metric. The solution inherits them, they add up along a path, and neither ξ² nor the surface gravity shows them
(in my first data set, now discarded, they reached 13 % at the cold ends). Here every transported reference metric is made exactly regular on all axes before use, and the conical defects are measured and restricted (6.2(2)). (The earliest runs, 296 solutions of 31 runs, were stored without this number. Measured afterwards for the last solution of each run it is at most 3·10⁻⁴, except for one Saturn with 6·10⁻³, which is not used (`check_axes.py`).)

*Energy.* Φ=E−TS−Ω₁J₁−Ω₂J₂ is obtained by integrating dΦ=−S dT−J₁dΩ₁−J₂dΩ₂ along the paths, as in arXiv:1412.5680. The start value is taken at a small ring (Saturn), where Φ=∫_Ω^∞(κS/2πΩ'+J)dΩ' along a ray of fixed κ/Ω
is evaluated with the exact flat solution and fitted corrections in 1/Ω², 1/Ω⁴ (`phi_net.py`, `seed_ray`). Nine paths of small rings have independent start values at 1/Ω₁²=0.06–0.12, where S and J₁ exceed the flat values by 5–16 % and 15–31 %. Seven of them are connected with each other by the first law; there the start values agree within 0.5 %, which is at most 1·10⁻⁴ of Φ at the end of these paths. The Saturns have one start value (Ω₁=3.99); start values computed in the same way at other Saturns with Ω₁>3.5 agree with it within 0.13 % (`check_seed.py`). So E is not read off at infinity; checks of E are 6.2(5) (only the consistency of S and J_i), (6) and (9). S*_K is computed as in Sec. 3, for the exact (E,J₁,J₂) of each solution; for the solutions with the largest ratios it was recomputed by an independent maximisation over all Kerr–AdS₅ seeds and gas charges (`check_sstar_max.py`), with the same result to 10⁻⁵.

### 6.2 Tests and accuracy
1. *Coded equations.* AdS₅ solves them to 2·10⁻¹¹, the exact flat ring is Ricci-flat to 8·10⁻¹³; the two coordinate systems of the Saturn code agree to 10⁻¹³ (`test_ringgeom.py`, `test_saturngeom.py`).
2. *Data cut.* A solution is used only if (i) the surface gravity recomputed from it deviates from the input by less than 10⁻³ ("κ error"), (ii) z := max(ξ²)·s² < 0.01, s=min(1,S^{1/3}) (the largest value over all grid points, in units of the horizon size),
   (iii) the conical defects on all axes are below 5·10⁻³. A path is followed up to the first solution that violates (i), (iii) or z<0.1. This gives 2691 of the 3018 stored solutions; the 2359 with z<0.01 are used in all tables and fits. Among them the median of z is 3·10⁻⁵, 90 % have z<3·10⁻³, and the median conical defect is 1·10⁻⁵. Not used are 320 solutions with 0.01<z<0.1, most of them at the cold ends of runs, the others at their start or from less accurate runs; they also have S<S*_K, and with them the largest ratios would be 0.679 (one spin), 0.733 (two spins) and 0.516 (Saturns). (The remaining 12 are start points with Ω₂=0 of runs with two spins, which are not counted in the tables.)
3. *Local residual* (`check_local.py`). |R_ab+4g_ab| without the gauge term, in an orthonormal frame at random points that are not grid points: Let Δ be its largest component and K the largest component of the Riemann tensor at the same point; the terms of the equation are of size 4 to 4K. Median over 400 points in each patch (Δ is called E in `data/checks/check_local.txt`):

| solutions | number | Δ/4K, all patches | Δ/4 (relative to R_ab), by patch |
|---|---|---|---|
| rings at the maxima of the lines, Ω₁ ≥ 1.02 | 16 | 5·10⁻⁶–9·10⁻³ | 0.002 %–22 % |
| **record ring**, (κ,Ω₁,Ω₂)=(0.204,1.019,1.2) | 1 | 1·10⁻² | 2 %–5 % |
| rings at cold ends | 3 | 2·10⁻⁴–2·10⁻² | 0.06 %–79 % |
| Saturns, around the ring | 7 | 5·10⁻⁵–7·10⁻³ | 0.03 %–120 % |
| Saturns, around the hole | 7 |  | 0.3 %–31 % |

   So the equations hold well at most maxima, but at the record ring, at the coldest rings with S² spin and around the hole of some Saturns only to several per cent of R_ab and more, and not only at single points. [Note added in the preparation of this submission: the table gives medians; at the record ring `data/checks/check_local.txt` also gives the 90th percentile of Δ/4K, 0.051, and its largest value, 0.52.] S and J react much less: see test 4, and the reviewer's Komar integrals on surfaces outside the horizon, which agree with the horizon values within 0.7 % for 13 solutions (`reviews/review5b_final.md`).
4. *Resolution and gauge* (`resolution.py`). Solutions with the same (κ,Ω₁,Ω₂) from different runs, with different grids or reference metrics; median and maximum of the relative difference:

| family | z | pairs of solutions (of runs) | S | J₁ | J₂ |
|---|---|---|---|---|---|
| rings, one spin | 0–10⁻⁴ | 297 (104) | <0.01 %; 0.04 % | <0.01 %; 0.06 % | – |
| rings, one spin | 10⁻⁴–10⁻³ | 61 (36) | 0.03 %; 0.3 % | 0.02 %; 0.5 % | – |
| rings, one spin | 10⁻³–0.01 | 26 (19) | 0.1 %; 0.7 % | 0.1 %; 1 % | – |
| rings, one spin | 0.01–0.1 (not used) | 18 (16) | 0.3 %; 1 % | 0.3 %; 2 % | – |
| rings, one spin | **maxima of the lines**, finer grid | 13 (13) | 0.01 %; 0.1 % | <0.01 %; 0.3 % | – |
| rings, one spin | **cold part**, z<0.01 | 104 (46) | 0.02 %; 0.7 % | 0.01 %; 1 % | – |
| rings, two spins | 0–10⁻⁴ | 77 (77) | <0.01 %; 0.1 % | <0.01 %; 0.04 % | <0.01 %; 0.4 % |
| rings, two spins | 10⁻⁴–10⁻³ | 29 (27) | 0.02 %; 0.1 % | 0.02 %; 0.1 % | 0.02 %; 1 % |
| rings, two spins | 10⁻³–0.01 | 17 (17) | 0.08 %; 0.3 % | 0.07 %; 0.5 % | 0.1 %; 0.8 % |
| rings, two spins | 0.01–0.1 (not used) | 18 (18) | 0.2 %; 1 % | 0.2 %; 2 % | 0.3 %; 4 % |
| rings, two spins | **maxima of the lines**, finer grid | 25 (25) | 0.01 %; 0.3 % | <0.01 %; 0.5 % | 0.02 %; 0.8 % |
| rings, two spins | **cold part**, z<0.01 | 69 (67) | 0.01 %; 0.3 % | <0.01 %; 0.5 % | 0.02 %; 1 % |
| Saturns | 0–10⁻⁴ | 2 (2) | <0.01 %; 0.01 % | <0.01 %; <0.01 % | 0.02 %; 0.03 % |
| Saturns | 10⁻⁴–10⁻³ | 13 (13) | 0.03 %; 0.1 % | 0.01 %; 0.04 % | 0; 0.3 % |
| Saturns | 10⁻³–0.01 | 16 (16) | 0.08 %; 0.4 % | 0.02 %; 0.2 % | 0; 0.2 % |
| Saturns | 0.01–0.1 (not used) | 15 (15) | 0.2 %; 2 % | 0.1 %; 0.6 % | 0; 0.05 % |
| Saturns | **cold part**, z<0.01 | 4 (4) | 0.09 %; 0.4 % | 0.05 %; 0.2 % | 0; 0.2 % |

   z is only a rough measure of the error, which is why the last lines list the pairs of the region with the largest S/S*_K separately. For Saturns ξ² does not always fall on a finer grid, because the reference metric is carried along; the table shows what this means for S and J. Three repeats fail the cut themselves and are not in the table: Qc110_100 (conical defect), Qm140_150 and Qm170_190 (κ error); they repeat solutions with z ≈ 0.08–0.09, which are not used either. The ring with the largest ratio, (κ,Ω₁,Ω₂)=(0.204,1.019,1.2), stored on the grid 20-24-52 (κ error 8·10⁻⁴), was solved again on 20-26-56 and, by the second reviewer, on 22-26-58: S changes by +0.3 %, J₁ by ±0.1 % and J₂ by +1.2 %, and S/S*_K stays between 0.7329 and 0.7332. But the κ error does not fall on these grids (1.4–5·10⁻³, outside the cut (i)), so this ring is less well resolved than the others; I quote 0.733 ± 0.005. Its neighbour on the same line with Ω₁=1.020 is safer (0.731, κ error 3·10⁻⁴).
5. *First law* (`tables6.py`, `check_lines.py`, `check_phi.py`). The paths form a net with closed loops. Relative defect of Φ around the loops: rings with one spin 111 loops, median 8.9·10⁻⁶, 95 % below 8.8·10⁻⁴, largest 2.5·10⁻³; rings with two spins 98 loops, median 8.9·10⁻⁶, 95 % below 8.3·10⁻⁵, largest 1.9·10⁻⁴; Saturns 32 loops, median 3.7·10⁻⁶, 95 % below 1.3·10⁻³, largest 1.3·10⁻³. Not every loop is a full test. In 53 of the 111 loops with one spin, 67 of the 98 with two spins and all 32 of the Saturns the two runs follow the same line where they meet; beyond their first common point this tests only the function that is integrated along the line (S if κ varies, J_i if Ω_i varies).
   Loops over different lines test S, J₁, J₂ and the interpolation together. They reach only part of the lines in the tables of 6.3–6.5: with one spin they go down to the κ of the largest S/S*_K on 4 of 15 lines, end at larger κ on 9 and miss 2; with Ω₂>0 they go down to it on 5 of 56 lines, end at larger κ on 12 and miss 39; no line of Saturns is in such a loop. (Solutions on the paths that connect these lines are not counted here.)

   A second test covers most of the rest: at fixed κ the difference of Φ between neighbouring lines is compared with −∫J₁dΩ₁ or −∫J₂dΩ₂, with J_i interpolated between the lines. Relative to Φ it closes, for rings with the same Ω₂ (514 tests), to 1.6·10⁻⁵ in the median, 3.2·10⁻⁴ for nine tenths and 5.6·10⁻³ at worst (between the distant lines Ω₁=1.2 and 2.8); for the cold lines with Ω₁ ≤ 1.1, Ω₂ ≥ 1.1 (90 tests; the limit strings of 6.6 serve as values at Ω₁=1) to 3.3·10⁻⁴ at worst; for rings with the same Ω₁ (370 tests) to 7.8·10⁻³ at worst, where the interpolation across the gaps in Ω₂ dominates; for Saturns (63 tests) to 1.6·10⁻³ at worst. Comparisons with an estimated interpolation error above 2·10⁻³ are not counted (34 for rings, 11 for Saturns; the defects there reach 3.5·10⁻² and 2.2·10⁻³). This test goes down to the largest S/S*_K on all 15 lines with one spin, on 41 of the 56 lines with Ω₂>0 (on (2.8, 1) by a single comparison) and on 5 of the 7 lines of Saturns with Ω₂=0, but on none of the 8 with Ω₂>0.

   For the other 15 lines of rings and 10 of Saturns only a cruder version is possible: each line is compared with its nearest neighbours (Ω₁−1 within a factor 3, Ω₂ within 0.6), J_i is interpolated between two lines only, and the error of this is not estimated. At the coldest κ it reaches it closes to 4.3·10⁻³ or better, at larger κ to 1.4·10⁻². It follows 10 of the 15 and 5 of the 10 lines to within 3 % in κ of the largest S/S*_K. It ends earlier on the rings (Ω₁,Ω₂)=(1.07, 1.3) (κ=0.169 instead of 0.150), (1.2, 1.4) (κ=0.266 instead of 0.251), (1.4, 1.5) (κ=0.695 instead of 0.642), (1.7, 1.9) (κ=0.967 instead of 0.857), (2, 1.8) (κ=0.946 instead of 0.865) and on the Saturns (1.12, 1) (κ=0.825 instead of 0.777), (1.12, 1.25) (κ=1.333 instead of 0.600), and there is no such partner for the Saturns (1.4, 0.7), (2, 1), (2, 1.8) (but see the next paragraph). From these end points on Φ is the integral of S along the line, without a check of its own. `data/checks/check_lines.txt` gives the range of each test for every line.

   The second test leaves out the step from Ω₂=0 to the lines with Ω₂>0. This step lies on closed loops for Ω₁=1.05, 1.07, 1.1, 1.15, 1.2, 1.4 and 1.7, but not for Ω₁=1.03, 1.3, 2, 2.8 and not for the Saturns. In a separate comparison (161 values of κ per line) J₂/Ω₂ is a polynomial in Ω₂² through the two or three lowest lines with Ω₂>0, continued to Ω₂=0. Relative to Φ it closes to 1.1·10⁻³ for the rings (11 values of Ω₁) and to 1.6·10⁻³ for the Saturns. Where there is only one line with Ω₂>0, J₂/Ω₂ is taken as constant, and the defect measures mostly this assumption: 1.9·10⁻⁴ for the rings (2.8, 1) at κ<1.91, 6.9·10⁻⁴ for the Saturns (1.4, 0.7) and 5.2·10⁻³ for the Saturns (2, 1.8) at κ<2.18. For the Saturns the comparison goes down to κ=1.33 (Ω₁=1.12), 1.28 (Ω₁=1.2), 1.545 (1.4, 0.7), 2.184 (2, 1) and 1.983 (2, 1.8); the largest S/S*_K lies in this range only for (1.4, 0.7) and (2, 1).

   The rings along the maximum for Ω₁ → 1 (Ω₁<1.03), among them those with the largest ratios (S/S*_K > 0.712, up to 0.733), are on none of the lines and in no loop over different lines. At fixed κ the difference of Φ between them and the line (1.03,Ω₂) agrees with −∫J₁dΩ₁, relative to Φ, to 2.8·10⁻⁴ for Ω₂=1 (15 solutions) and to 2.2·10⁻⁵ for Ω₂=1.2 (5 solutions). For the 13 coldest solutions (Ω₂=1.2, κ=0.204–0.216, among them the ring with the largest ratio) the line (1.03,1.2) has to be continued in κ, by up to 6 %; there the defect is at most 2.5·10⁻⁴. This is also the resolution of the test there: other ways to continue the line change the defect at the ring with the largest ratio by up to 3·10⁻⁴ (`reviews/review9a_additions.md`), and the solutions on two grids at κ=0.2087 differ by 4·10⁻⁴.

   *How wrong would Φ have to be?* A defect is no bound for the error of Φ, because errors common to neighbouring lines cancel in it. But for the sign of S*_K−S a crude bound is enough: at fixed S, J₁, J₂ the ring with the largest ratio would reach S*_K only if the true Φ were 0.27 of the value used here, every other ring only if it were still smaller, and every Saturn only if it were negative. At this ring Φ is 1.8 % of E, so this would be a change of E by 1.3 %, or of E−J₁−J₂ by 30 %; the direct test of E in (9) does not cover this ring (with two spins it ends at E=75). Small errors matter little as well: a relative error ε of Φ changes S*_K by between 0.35 ε and 0.55 ε (relative, first order), so an error of 1 % changes S/S*_K by at most 0.0027. (Reviews 8 and 9a checked this item: loops, overlaps and the tests of the last three paragraphs with own scripts, the second and the cruder test by reading the code and rerunning it; `reviews/review8_firstlaw.md`, `reviews/review9a_additions.md`. The present wording includes their corrections.)
6. *Published rings* (`m10.py`). At M=10 (interpolated between my lines of constant Ω₁) I compare with all ten points of the published plot (arXiv:1412.5680, digitised): at the published J the horizon area agrees within 0.16 % for 7 points; for the other two it differs by -2.2 and -0.5 %, which corresponds to only -0.17 and -0.03 % in J at the published area (the area falls steeply there). The tenth, coldest point, (J,A_H)=(7.542, 11.69), is not reached. arXiv:1412.5680 gives 0.6 ≤ κ ≤ 2.0 for its ten solutions; at κ=0.6 I find (7.505, 13.70). The published point lies close to the continuation of my curve A_H(J) to κ ≈ 0.50. I cannot explain this difference in κ. [Note added in the preparation of this submission, from our deep review (an AI agent): arXiv:1412.5680 fixed its mass calibration only down to κ̃ = 0.68 ("we were able to fix the mass at Ω̃_H/κ̃ = 1.5 for temperatures down to κ̃ = 0.68", its Sec. 3), while its ten M = 10 solutions span 0.6 ≤ κ̃ ≤ 2.0; so the coldest point may rest on a mass outside the calibrated range (an inference, not shown). The other nine points are compared at fixed (M, J), which does not test the κ labels.]
7. *Flat limit of rings* (`ring_flatcheck.py`, `ps_flat.py`). At equal κ/Ω₁ the ratios S/S_flat and J/J_flat to the exact Emparan–Reall ring are 1+c/Ω₁² with nearly constant c (in the sample of the script, 1/Ω₁²=0.06–0.16, 0.9–1.4 for S and 2.4–2.8 for J₁; over all stored rings with 1/Ω₁² ≤ 0.16 0.9–1.6 and 2.4–2.9).
   For two spins the same holds against the exact Pomeransky–Sen'kov ring at equal (κ,Ω₁,Ω₂): at Ω₁=1.7, 2, 2.8 and Ω₂ up to 2.9 the coefficients are 1.4–2.1 for S, 2.7–4.6 for J₁ and 1.2–2.3 for J₂, and they change smoothly along the lines.
8. *Flat limit of Saturns* (`saturn_flatcheck.py`). The same with the exact Elvang–Figueras Saturn (arXiv:hep-th/0701035) in thermal equilibrium, for four independent quantities: S_ring, S_hole, J_ring, J_hole, down to 1/Ω₁²=0.07. My
   implementation of the flat solution reproduces the extrema quoted in arXiv:hep-th/0702111 (min J̃ ≈ 0.925, max Ã ≈ 0.81).
9. *Energy at infinity* (`check_energy.py`). The Weyl tensor at infinity gives E and J_i directly. The extrapolation to infinity loses many digits on most grids, so 20 different extrapolations are made for each of 2233 stored rings and their spread is the error estimate. Where it is below 1 %, E agrees with the first-law value as follows: one spin: 98 solutions (E=0.84–34), difference 0.19 % in the median, 0.51 % for nine tenths, at most 0.93 %; two spins: 93 solutions (E=1.6–75.4), difference 0.37 % in the median, 1.1 % for nine tenths, at most 1.4 %. (J₁, known from the horizon, is reproduced with errors of the same size.) The comparison depends on E−J₁−J₂, which is smaller than E. With E from infinity, i.e. without any use of the first law, S/S*_K changes by 0.63 % in the median, at most 2.8 % (one spin) and 1.3 % in the median, at most 7.5 % (two spins), and it stays below 0.71 for all these solutions. The spread is not a safe error estimate: among the solutions with a spread of 1–2 % one is off by 27 % in E. So this direct test supports the ratio to a few per cent only; the error estimate at the end of 6.2 rests on the first law and on the tests of resolution.
10. *Limit Ω₁ → 1* (`limit_table.py`, `limit.py`). For the solutions of the limit problem of 6.6, e²J₁ → f measured directly and f integrated from df=−Se dκ/2π−Je dΩ₂ agree to 2·10⁻⁴ (median) and 2·10⁻³ (max) where the κ error is below 10⁻³, and to 3.3 % for the worst of the other solutions. A fit to the finite rings with Ω₁−1<0.35, extrapolated to Ω₁=1,
   reproduces the independently computed limit solutions: for 1.05<κ<3.2 f to 6·10⁻⁴ and Se to 0.9 % (median), 1·10⁻³ and 4.7 % at worst. Outside this range the extrapolation fails (Se is off by 23 % at κ=3.55 and 50 % at κ=4.28): for larger κ the thickness changes too fast between the lines, and below κ ≈ 1 a smooth fit cannot follow the merger of 6.6.

*Effect on S/S*_K.* S/S*_K depends on S and J_i directly and on E through S*_K. At the maxima of the lines a finer grid changes it by less than 0.002; at the coldest ends of the lines the uncertainty is about 0.01. The distance to 1 is 0.26 or more for all rings and Saturns.

### 6.3 Singly spinning rings
The family has two parameters, (κ,Ω₁). 646 solutions (593 different parameter values) pass the cut: κ=0.55–21.45, Ω₁=1.010–3.980, E=0.0137–353. All have S<S*_K; the largest ratio is 0.679 at (κ,Ω₁)=(0.857, 1.02), E=346. All have J₁ ≥ 2.8 Ĵ(δ), so S*_K is the rank-2 Grey Galaxy entropy 𝒮(δ) of (1.1).

Lines of constant Ω₁, from hot (thin branch) to cold (fat branch). Marks: "≥": the largest value is that of the coldest solution used, so it is only a lower bound for the line; "~": from the maximum to the coldest solution used the ratio falls by less than 1 %; without mark: the maximum lies inside the line. Solutions slightly off a line are not in the table (at Ω₁=1.06994, for example, the ratio reaches 0.639 at κ=0.895).

| Ω₁ | Ω₂ | κ on the line | κ at the maximum | E there | largest S/S*_K |
|---|---|---|---|---|---|
| 3.5 | 0 | 1.70–5.60 | 2.733 | 0.0779 | 0.429 |
| 2.8 | 0 | 1.47–5.60 | 2.150 | 0.134 | 0.448 |
| 2.4 | 0 | 1.26–3.60 | 1.757 | 0.205 | 0.463 |
| 2 | 0 | 1.11–3.60 | 1.558 | 0.34 | 0.486 |
| 1.7 | 0 | 0.96–3.60 | 1.382 | 0.585 | 0.510 |
| 1.5 | 0 | 0.77–2.00 | 1.100 | 1.07 | 0.532 |
| 1.4 | 0 | 0.58–2.30 | 1.122 | 1.46 | 0.547 |
| 1.3 | 0 | 0.57–4.50 | 0.995 | 2.43 | 0.565 |
| 1.2 | 0 | 0.58–3.00 | 0.972 | 4.71 | 0.588 |
| 1.15 | 0 | 0.55–1.90 | 0.923 | 7.89 | 0.603 |
| 1.1 | 0 | 0.59–2.60 | 0.919 | 16 | 0.623 |
| 1.07 | 0 | 0.60–2.10 | 0.904 | 30.8 | 0.638 |
| 1.05 | 0 | 0.62–4.50 | 0.870 | 59.3 | 0.651 |
| 1.03 | 0 | 0.71–2.60 | 0.863 | 157 | 0.668 |
| 1.02 | 0 | 0.84–3.00 | 0.857 | 346 | ~ 0.679 |

*The fold.* At fixed E the rings start at a smallest J₁ (the cusp of arXiv:1412.5680). By Lemma 5 this is where S−S*_K, and also S/S*_K, is largest on the whole part κ<2Ω₁ of the family, provided J₁ grows monotonically on both sides. `foldline.py` determines the fold from a fit of Φ(Ω₁²−1) as a
polynomial in log(κ/Ω₁) and 1/Ω₁² to all solutions with 0.66<κ/Ω₁<2 (406 solutions), to the exact flat rings (1/Ω₁²=0) and to the limit solutions of 6.6 (1/Ω₁²=1); S and J₁ are derivatives of the same polynomial. Six polynomial degrees give the spread. If a line of constant Ω₁ is left out of the
fit, it is predicted to within 0.1 % in Φ and J₁ and 0.4 % in S for half of the lines, and within 0.3 % and 4 % for all. A row is marked with * if stored solutions do not surround it.

| E | κ | Ω₁ | J₁ | S | S/S*_K | spread of S/S*_K |
|---|---|---|---|---|---|---|
| 0.01 | 7.881 ± 0.123 | 8.909 | 0.0005621 | 0.001345 | 0.383* | 0.0002 |
| 0.02 | 5.679 ± 0.147 | 6.347 | 0.001584 | 0.003752 | 0.395* | 0.0003 |
| 0.05 | 3.694 ± 0.122 | 4.136 | 0.006197 | 0.01423 | 0.417* | 0.0006 |
| 0.1 | 2.659 ± 0.061 | 3.081 | 0.01724 | 0.03773 | 0.438 | 0.0006 |
| 0.2 | 1.943 ± 0.013 | 2.375 | 0.04728 | 0.09553 | 0.465 | 0.0004 |
| 0.5 | 1.433 ± 0.020 | 1.775 | 0.1727 | 0.2929 | 0.503 | 0.0003 |
| 1 | 1.226 ± 0.018 | 1.501 | 0.4412 | 0.6206 | 0.532 | 0.0007 |
| 2 | 1.080 ± 0.006 | 1.329 | 1.08 | 1.211 | 0.559 | 0.0004 |
| 5 | 0.972 ± 0.005 | 1.193 | 3.312 | 2.614 | 0.591 | 0.0008 |
| 10 | 0.935 ± 0.005 | 1.130 | 7.409 | 4.376 | 0.610 | 0.0005 |
| 20 | 0.911 ± 0.003 | 1.089 | 16.1 | 7.038 | 0.628 | 0.0004 |
| 50 | 0.883 ± 0.004 | 1.054 | 43.46 | 12.62 | 0.649 | 0.0006 |
| 100 | 0.867 ± 0.005 | 1.038 | 90.46 | 19.09 | 0.662 | 0.0006 |
| 150 | 0.860 ± 0.006 | 1.031 | 138.2 | 24.12 | 0.669 | 0.0005 |
| 200 | 0.855 ± 0.007 | 1.027 | 186.2 | 28.39 | 0.673 | 0.0005 |
| 300 | 0.850 ± 0.008 | 1.022 | 282.9 | 35.6 | 0.678 | 0.0006 |

For E → 0 the exact flat ring gives κ/Ω₁=0.866, S/S*_K=0.354; for E → ∞ the fold moves to the merger point of 6.6 with S/S*_K ≈ 0.73.

*Does J₁ grow on both sides?* In the fits J₁ at fixed E has exactly one minimum in 0.68<κ/Ω₁<1.94 in 78 of 96 cases (degrees × energies); in the others it turns down again at κ/Ω₁ ≤ 0.71, by at most 0.071 % of its value. 10 of these 18 exceptions lie at E ≥ 50 (of 30 fits there), where J₁ is so close to E that 0.071 % of J₁ is several per cent of S. This turn is an artefact of the fits: plain interpolation between the lines of constant Ω₁ (`check_monotone.py`, no global fit) gives J₁ growing monotonically on both sides of the fold for all 13 energies tested between 0.1 and 300, down to κ/Ω₁ = 0.49–0.59 for E ≤ 50, 0.69 for E=100–150 and 0.83 for E=200–300 (the fold is at κ/Ω₁=0.85 there, so for E ≥ 200 the cold side is practically untested). Colder rings of the same E are not computed; there the growth of J₁ is an
assumption. The coldest rings are already close to Kerr–AdS₅ holes with the same Ω₁>1 (Sec. 6.4), and according to arXiv:1412.5680 the family ends at κ=0 in a singular solution with zero area, where S/S*_K → 0.

*Coverage.* (i) κ<2Ω₁: Lemma 5 reduces the comparison to the fold, a one-parameter family with S/S*_K increasing from 0.354 (E → 0, exact) through the values of the table to ≈ 0.73 (E → ∞, 6.6). The stored solutions contain both sides of the fold, and on them the ratio decreases away from it as the lemma says; in the fits S/S*_K at fixed E
is nowhere larger than at the fold. (ii) κ ≥ 2Ω₁: 175 solutions, S/S*_K ≤ 0.367, and the margin m of Lemma 4 is positive for all of them (m ≥ 0.0075). (iii) κ → ∞: Prop. 4. (iv) Ω₁ → ∞ at fixed κ/Ω₁: exact flat rings, S/S*_K ≤ 0.354. (v) Ω₁ → 1: 6.6. (vi) κ → 0: covered by (i) under the assumption above;
there is no regular ring with two rotation symmetries at κ=0 (arXiv:1808.02727). At fixed κ/Ω₁ the energy falls monotonically with Ω₁ in all fits, so each E is met once.
For one spin the numerical evidence is thus complete up to: interpolation between solutions; growth of J₁ beyond the coldest rings; the leading-order formulas at the thin end; the extrapolation Ω₁ → 1; and connectedness of the family.

### 6.4 Doubly spinning rings
Three parameters, (κ,Ω₁,Ω₂). 1405 solutions with Ω₂>0 (1311 different parameter values) pass the cut: κ=0.15–3.47, Ω₁=1.02–2.80, Ω₂ up to 3.1, E=0.0922–662. All have S<S*_K; the largest ratio is 0.733 at (κ,Ω₁,Ω₂)=(0.204, 1.019, 1.2), E=509.

*Maxima.* Each line has constant (Ω₁,Ω₂) and runs from hot, thin rings to cold, fat ones. Marks as in 6.3: "≥": largest value at the coldest solution used, a lower bound for the line; "~": flat at the cold end (the numerical error there can be as large as the fall); all other lines have passed their maximum.

| Ω₁ | Ω₂: largest S/S*_K on the line (κ there) | E at these maxima |
|---|---|---|
| 1.03 | 0: 0.668 (0.86); 0.4: 0.671 (0.82); 0.7: ≥ 0.676 (0.70); 1: 0.688 (0.50); 1.1: 0.696 (0.38); 1.15: ~ 0.702 (0.31); 1.2: 0.712 (0.23); 1.25: ≥ 0.677 (0.17) | 157–214 |
| 1.05 | 0: 0.651 (0.87); 0.4: 0.653 (0.83); 0.7: 0.656 (0.74); 1: 0.667 (0.50); 1.1: 0.673 (0.41); 1.2: 0.684 (0.27); 1.25: ~ 0.695 (0.16); 1.3: ≥ 0.625 (0.16); 1.5: ~ 0.469 (0.26) | 59.3–82.7 |
| 1.07 | 0: 0.638 (0.90); 0.4: 0.640 (0.84); 0.7: 0.643 (0.74); 1: 0.651 (0.54); 1.2: 0.664 (0.30); 1.3: ≥ 0.645 (0.15) | 30.8–43.1 |
| 1.1 | 0: 0.623 (0.92); 0.4: 0.624 (0.85); 0.7: 0.627 (0.74); 1: 0.633 (0.57); 1.2: 0.642 (0.34); 1.3: ≥ 0.649 (0.19); 1.6: ~ 0.450 (0.30) | 16–22.1 |
| 1.15 | 0: 0.603 (0.92); 0.4: 0.603 (0.92); 0.7: 0.606 (0.78); 1: 0.610 (0.60); 1.2: 0.617 (0.40) | 7.73–9.56 |
| 1.2 | 0: 0.588 (0.97); 0.4: 0.589 (0.91); 0.7: 0.590 (0.81); 1: 0.593 (0.64); 1.2: 0.597 (0.44); 1.3: ~ 0.601 (0.31); 1.4: ≥ 0.588 (0.25); 1.8: ≥ 0.423 (0.44) | 4.37–6.09 |
| 1.3 | 0: 0.565 (1.00); 0.45: 0.565 (1.00); 0.85: 0.566 (0.78); 1.15: ≥ 0.569 (0.62); 1.4: ≥ 0.572 (0.38) | 2.38–2.93 |
| 1.4 | 0: 0.547 (1.12); 0.5: 0.547 (1.00); 0.9: 0.548 (0.89); 1.25: ≥ 0.549 (0.68); 1.5: ≥ 0.524 (0.64); 2: ≥ 0.423 (0.68) | 1.32–1.63 |
| 1.7 | 0: 0.510 (1.38); 0.6: ~ 0.510 (1.23); 1.1: ≥ 0.509 (0.97); 1.5: ≥ 0.503 (0.90); 1.9: ≥ 0.468 (0.86) | 0.585–0.658 |
| 2 | 0: 0.486 (1.56); 0.7: 0.485 (1.39); 1.3: ~ 0.484 (1.23); 1.8: ≥ 0.482 (0.86); 2.2: ≥ 0.452 (0.91) | 0.34–0.384 |
| 2.8 | 0: 0.448 (2.15); 1: 0.447 (2.15); 1.8: ≥ 0.443 (1.91) | 0.132–0.135 |

For Ω₁ ≥ 1.4 the maximum hardly depends on the S² spin up to Ω₂ ≈ Ω₁ and falls beyond. For Ω₁ → 1 it grows with Ω₂ up to Ω₂ ≈ 1.2–1.3, by 4.2 % at Ω₁=1.1, 6.7 % at Ω₁=1.05, 6.5 % at Ω₁=1.03 compared with Ω₂=0, and falls quickly beyond. So on the computed lines S² rotation changes neither the sign of S*_K−S nor, much, its size; in the limit Ω₁ → 1 it may halve the margin (6.6). It does not bring Ω₁ below 1 either: for every (κ,Ω₂)
computed the charges diverge as Ω₁ → 1 (6.6).

*The corner of small κ and fast S² spin.* At Ω₁=1.05, Ω₂=1.25 S/S*_K is largest at κ=0.163 (0.6948) and falls again on further cooling (0.6902 at κ=0.158). If instead Ω₂ is lowered at fixed κ=0.187, it changes like 0.686, 0.690, 0.692 at Ω₂=1.25, 1.246, 1.24, and the ring comes close to the axis. From these few solutions I estimate the largest ratio at Ω₁=1.05 over all Ω₂ and κ as about 0.70 [A].

*Toward Ω₁=1 along the maximum.* Largest S/S*_K for Ω₁ → 1, from the lines of constant Ω₁ and from lines that follow the maximum: Ω₂=0: 0.623 (Ω₁=1.1), 0.651 (Ω₁=1.05), 0.668 (Ω₁=1.03), 0.679 (Ω₁=1.02); Ω₂=1: 0.633 (Ω₁=1.1), 0.667 (Ω₁=1.05), 0.688 (Ω₁=1.03), 0.702 (Ω₁=1.0201), 0.709 (Ω₁=1.0155); Ω₂=1.2: 0.642 (Ω₁=1.1), 0.684 (Ω₁=1.05), 0.712 (Ω₁=1.03), 0.731 (Ω₁=1.02). The increase toward Ω₁=1 is slow. At the same (κ,Ω₂) the rings at the maxima lie below the limit strings of 6.6 for Ω₂ ≤ 1.15, as far as both exist and Ω₁ ≤ 1.3 (0.623 against 0.671 at κ=0.919, Ω₂=0, Ω₁=1.1; 0.696 against 0.720 at κ=0.380, Ω₂=1.1, Ω₁=1.03; 0.702 against 0.711 at κ=0.314, Ω₂=1.15, Ω₁=1.03) and above them for Ω₂ ≥ 1.2 (0.733 against 0.709 at κ=0.204, Ω₂=1.2, Ω₁=1.019; 0.695 against 0.637 at κ=0.163, Ω₂=1.25, Ω₁=1.05). So for Ω₂ ≤ 1.15 the largest ratio goes on growing up to the limit, and I expect it at the mergers of 6.6.
For Ω₂ ≥ 1.25 the largest values lie at finite Ω₁ and at the coldest rings: at equal κ S/S*_K falls toward Ω₁=1 (κ=0.26, Ω₂=1.25: 0.654 at Ω₁=1.05, 0.641 at Ω₁=1.03, 0.611 in the limit). At Ω₂=1.2 both are close: 0.733 at Ω₁=1.019 and 0.732 for the coldest string.

*The cold ends.* On cooling, the lines approach Kerr–AdS₅ holes with the same Ω_i. At equal (κ,Ω₁) and Ω₂=0 the coldest rings with Ω₁=1.03–1.3 have the J₁ of the hole within 0.4 % and an S that is 3–7 % smaller; the gap in S shrinks like κ^p, p=2.3–3.9 for Ω₁ ≥ 1.05, without a sign of closing at κ>0 (`cold_ring_holes.py`). With S² spin: for 1.05 ≤ Ω₁ ≤ 1.2 and Ω₂ ≤ 1.2 the coldest rings have S and J_i within 6 % of a hole whose κ is 4–19 % lower (26 lines, `cold_ring_holes.py`). These holes have Ω₁>1, so S<S*_K for them (Lemma 1(c), Prop. 3). For one spin arXiv:1412.5680 finds the same approach ("As κ̃ decreases beyond κ̃*, the ring becomes fatter and the curve approaches that of the spherical black hole") and places the end at κ=0 ("before merging at the singular
solution at κ̃ = 0"); it shows a ring at κ=0.5, Ω₁=1.0375, colder than mine at this Ω₁. For two spins I do not know where the lines end. The lines marked ≥ may stop before S/S*_K has reached its maximum; the S² of these rings is mostly close to extremal. On 14 of the 18 lines marked ≥ less accurate solutions (0.01<z<0.1, error of the surface gravity below 10⁻³; `cold_weak.py`) continue to κ lower by 2–20 %. There S/S*_K exceeds the value in the table by at most 0.013, for (1.4, 1.5). On 6 of these lines, (1.03, 0.7), (1.2, 1.4), (1.3, 1.15), (1.4, 1.25), (1.7, 1.1), (2, 1.8), it falls again at the end, but only for (1.03, 0.7) by more than its uncertainty at cold ends of about 0.01. For (1.03, 1.25), (1.1, 1.3), (1.2, 1.8), (2.8, 1.8) there are no such solutions. Where the ratio still rises at the cold end (judged with the less accurate solutions, too), it does so slowly: continued linearly in κ to κ=0 these lines would reach at most 0.74 (Ω₁=1.03, Ω₂=1.25). The holes
with the same (Ω₁,Ω₂), the same J₂ and similar S and J₁ (within a factor 1.7) have S/S*_K ≤ 0.75; on the lines (1.05,1.5), (1.1,1.6), (1.2,1.8) and (1.4,2), where S/S*_K of the rings is below 0.47, there is no such hole. Both numbers are estimates [A]; the first presumes that the lines can be followed in κ to κ=0, without turning back. A third estimate continues ln S, ln J₁ and ln J₂ of the coldest solutions by polynomials in κ of degree 1, 2 and 3 and computes S/S*_K along the continued line (`cold_extrap.py`). For the 17 lines marked ≥ with Ω₂>1 it gives at most 0.709, 0.702 and 0.695 down to κ_c/2 (κ_c: coldest solution used) and 0.741, 0.719 and 0.696 down to κ=0, each time for (1.03, 1.25). Back tests: with the solutions colder than κ_c/0.7 left out (16 lines) or colder than κ_c/0.5 (5 lines, all with Ω₁ ≥ 1.2), the ratio predicted at κ_c is too large by at most 0.032 and never too small by more than 0.0002. They test a continuation by a factor 0.5–0.7 in κ, not one to κ=0. For slow S² spin the method fails, because S and J₂ pass a maximum near that of the ratio (J₁ keeps growing) and low degrees overshoot: for (1.03, 0.7), the only such line marked ≥, it gives 0.906, 0.826, 0.679 down to κ_c/2 and 1.275, 0.933, 0.679 down to κ=0. But there three colder solutions of run K103b outside the cut (ξ²=0.01–0.09; the third has an error of the surface gravity of 2.6·10⁻³ and is therefore not listed by `cold_weak.py`) show that the ratio falls again: S/S*_K=0.670, 0.656, 0.641 at κ=0.666, 0.629, 0.600, against 0.676 at κ=0.70 [N, outside the cut].

*Between the lines.* `folddbl.py` fits Φ(Ω₁²−1) of all rings near the fold, singly and doubly spinning (1518 rings, 1071 of them with Ω₂>0), by a polynomial in log(ρ/Ω₁), κ/ρ and 1/Ω₁², ρ=√(κ²+Ω₂²); at 1/Ω₁²=0 the exact Pomeransky–Sen'kov rings (arXiv:hep-th/0612005) and at 1/Ω₁²=1 the limit solutions of 6.6 are included. Only rings with κ/Ω₁>0.30 and 0.66<ρ/Ω₁<2.2 are fitted;
this leaves out 334 of the 1405 rings with Ω₂>0, among them 41 of the 50 with the largest S/S*_K. If all solutions of one line are left out, the largest relative error of the predicted S/S*_K on this line is at most 2 % for half of the 49 lines, 10 % for nine tenths of them, and 20 % in the worst case (Ω₁=1.4, Ω₂=0.5, a line with S/S*_K ≤ 0.55). At the fold (smallest J₁ at fixed E, J₂, the worst case by Lemma 5 for κ<Ω₁) the fit gives the same picture as the table above (`data/folddbl.txt`). On the cold side it is not accurate enough to test the growth of J₁ that Lemma 5 requires (in the fit J₁ grows monotonically in only 48 of 60 cases, and at the cold edge of its range S/S*_K of the fit exceeds the value at the fold by up to 39 %, at Ω₁=1.2, where the solutions themselves reach at most 0.601).
So for two spins I rely on the direct comparison and not on Lemma 5.
The corner that the fit leaves out (Ω₁ ≤ 1.1, 1 ≤ Ω₂ ≤ 1.3, small κ) was tested separately (`check_corner.py`): a line left out is predicted from its two neighbours. At fixed κ linear interpolation is off by up to 11 % (between lines with different Ω₂), but the largest value on the line, which is what matters, is predicted within 0.7 % (10 lines).

*Coverage.* (i) κ<Ω₁: the lines above. (ii) κ ≥ Ω₁: 453 solutions, S/S*_K ≤ 0.574 (the margin of Lemma 4 is not always positive here). This is the largest value in the sample, not a maximum over the region: the supremum there contains the rings with Ω₂ → 0, which have up to 0.599 among the stored ones (Sec. 6.3). (iii) κ → ∞ at fixed Ω₂/κ: thin rings, Prop. 4
(for Ω₂ → ∞ at fixed κ the rings are thin too, but their S² becomes extremal, and there the uniformity of the expansion is not shown, 4.1). (iv) Ω₁ → ∞: exact Pomeransky–Sen'kov rings, S/S*_K ≤ 0.354 (`ps_flat.py`; there (κ/Ω₁,Ω₂/Ω₁) are good coordinates on the family, the Jacobian has one sign). (v) Ω₁ → 1: 6.6. (vi) Rings colder than the ends of the lines: only the less accurate solutions and the three estimates above [A]; none of this is a bound. (For (1.03, 0.7) less accurate solutions show the maximum, see above.)

### 6.5 Black Saturns in thermal equilibrium
Ring and hole have the same (T,Ω₁,Ω₂), so there are two parameters for Ω₂=0 and three in general. 188 solutions with Ω₂=0 (κ=1.19–15.00, Ω₁=1.05–3.99, E=0.0227–41.9) and 120 with Ω₂>0 (κ=0.60–6.00, Ω₁=1.12–2.80, Ω₂ up to 1.80, E=0.0766–12.7) pass the cut. All have S<S*_K; the largest ratios are 0.507 at (κ,Ω₁)=(1.357, 1.075), E=22.2, and 0.499 at (κ,Ω₁,Ω₂)=(0.777, 1.12, 1), E=12.4. Marks as in 6.3: on most lines the largest value is at the coldest solution used, so it is only a lower bound for the line.

| Ω₁ | Ω₂ | κ on the line | κ at the maximum | E there | largest S/S*_K | S_hole/S |
|---|---|---|---|---|---|---|
| 2.8 | 0 | 3.82–10.00 | 3.823 | 0.108 | ≥ 0.354 | 0.37 |
| 2 | 0 | 1.98–8.00 | 1.983 | 0.328 | ≥ 0.392 | 0.42 |
| 1.6 | 0 | 1.52–7.00 | 1.521 | 0.754 | ≥ 0.420 | 0.44 |
| 1.4 | 0 | 1.19–8.00 | 1.396 | 1.41 | 0.442 | 0.45 |
| 1.2 | 0 | 1.28–5.00 | 1.282 | 4.36 | ≥ 0.476 | 0.48 |
| 1.075 | 0 | 1.36–3.00 | 1.357 | 22.2 | ≥ 0.507 | 0.50 |
| 1.055 | 0 | 1.44–3.00 | 1.441 | 36.5 | ≥ 0.506 | 0.48 |
| 1.2 | 0.5 | 1.09–2.00 | 1.092 | 4.73 | ≥ 0.474 | 0.49 |
| 1.12 | 0.5 | 1.14–2.08 | 1.136 | 10.9 | ≥ 0.497 | 0.50 |
| 1.4 | 0.7 | 1.55–2.00 | 1.545 | 1.28 | ≥ 0.434 | 0.41 |
| 2 | 1 | 2.18–4.00 | 2.184 | 0.303 | ≥ 0.386 | 0.38 |
| 1.2 | 1 | 0.79–2.00 | 0.931 | 4.79 | ~ 0.474 | 0.44 |
| 1.12 | 1 | 0.78–2.08 | 0.777 | 12.4 | ≥ 0.499 | 0.49 |
| 1.12 | 1.25 | 0.60–2.08 | 0.600 | 12.7 | ≥ 0.492 | 0.37 |
| 2 | 1.8 | 1.86–4.00 | 1.861 | 0.311 | ≥ 0.375 | 0.35 |

(One more line, Ω₁=1.1198–1.1200 and Ω₂=0, κ=1.33–3.00, is not in the table because Ω₁ is not constant on it to five digits; its largest ratio is 0.494, at the coldest solution, κ=1.334, E=9.88, S_hole/S=0.49.)

Less accurate solutions show where the maxima lie: at Ω₁=1.075 the ratio is 0.512 at κ=1.25 and 1.21 (z=0.04, 0.3) and 0.510 at κ=1.19; at Ω₁=1.055 it is 0.516 at κ=1.36 (z=0.013) and 0.514 at κ=1.26 (z=0.6). So the maxima on these lines are about 0.51–0.52. In all, on 10 of the 14 lines whose largest value is at the coldest solution used (the line Ω₁ ≈ 1.12, Ω₂=0 that is not in the table included) solutions with 0.01<z<0.1 continue to κ lower by 6–35 % (`cold_weak.py`). There S/S*_K exceeds the largest value used by at most 0.010. On 5 of them, (1.12, 0), (1.12, 0.5), (1.12, 1), (1.2, 0), (1.4, 0.7), it falls again at the end, by 0.002–0.008, which is less than the uncertainty of about 0.01. For (1.12, 1.25), (1.2, 0.5), (1.6, 0), (2, 0) there are no such solutions.

The fold at fixed E from a fit as in 6.3 (`foldsat.py`; exact flat Saturns at 1/Ω₁²=0, no information at Ω₁=1; *: not surrounded by stored solutions):

| E | κ | Ω₁ | J₁ | S | S/S*_K | spread of S/S*_K |
|---|---|---|---|---|---|---|
| 0.02 | 7.566 ± 0.346 | 6.130 | 0.001595 | 0.003046 | 0.321* | 0.0002 |
| 0.05 | 4.977 ± 0.256 | 3.984 | 0.00624 | 0.01156 | 0.339* | 0.0004 |
| 0.1 | 3.650 ± 0.197 | 2.960 | 0.01737 | 0.03065 | 0.357* | 0.0005 |
| 0.2 | 2.712 ± 0.092 | 2.284 | 0.04767 | 0.07724 | 0.377* | 0.0008 |
| 0.5 | 1.877 ± 0.035 | 1.743 | 0.1741 | 0.2359 | 0.407 | 0.0006 |
| 1 | 1.558 ± 0.047 | 1.486 | 0.4445 | 0.5004 | 0.432 | 0.0007 |
| 2 | 1.409 ± 0.032 | 1.316 | 1.088 | 0.9742 | 0.454 | 0.0011 |
| 5 | 1.339 ± 0.038 | 1.180 | 3.329 | 2.096 | 0.479* | 0.0005 |
| 10 | 1.312 ± 0.022 | 1.120 | 7.441 | 3.498 | 0.495* | 0.0016 |

*Coverage.* (i) κ<2Ω₁, Ω₂=0: Lemma 5 and the fold, for the energies of the table. The lemma needs growth of J₁ on both sides of the fold. Plain interpolation between the lines (`check_monotone.py`) gives a minimum of J₁ inside the computed range only for E=0.35, 0.5, 2 and 3.5; at E=1 and for E ≤ 0.2 and E ≥ 5 the smallest J₁ is at the coldest solutions used. Where there is a minimum, the range ends 0.4–3 % below it in κ, which is no real test. So for all Saturns the growth of J₁ on the cold side is an assumption. (ii) κ ≥ 2Ω₁: 164 solutions, S/S*_K ≤ 0.363, and the margin of Lemma 4 is positive for all of them (m ≥ 0.0118). For Ω₂>0 and Ω₁ ≤ κ < 2Ω₁ (83 solutions) m is negative for 7 (smallest -0.0143 at (κ,Ω₁,Ω₂)=(2,1.4,1.7)); there I rely on the direct comparison, S/S*_K ≤ 0.497. (iii) κ → ∞ in equilibrium: the hole has the size of the ring's
thickness r₀, so S_hole/S_ring=O(r₀/R), and the ratio tends to 0 as for the bare thin ring [M]. (iv) Ω₁ → ∞: exact flat Saturns in equilibrium, S/S*_K ≤ 0.288. (v) Ω₁ → 1 at fixed κ: not computed directly; (Ω₁−1)²J₁ stays finite
along the lines (κ=1.6: 0.0997, 0.0912, 0.0868, 0.0841, 0.0828 at Ω₁=1.4, 1.2, 1.12, 1.075, 1.055; κ=3: 0.0525, 0.0469, 0.0453, 0.0444, 0.0441 at Ω₁=1.4, 1.2, 1.12, 1.075, 1.055), so these Saturns run to infinite charge like the rings. (vi) Ω₂>0: single lines only. (vii) Saturns colder than the ends of the lines are covered only as far as the less accurate solutions above go. The continuation used for rings in 6.4 says little here: in back tests on 4 lines the predicted ratio is too large by up to 0.053. Down to half the κ of the coldest solutions it gives at most 0.77 (degree 1) and 0.71 (degree 2), both at Ω₁=1.055; down to κ=0 the two degrees give 1.33 and 0.97 there. (12 of 14 lines are long enough for this, and none of the back tests is on a line with Ω₁<1.12.) So nothing can be concluded.

At equal (κ,Ω₁) the Saturn has a larger potential than the ring (by a factor 1.042–1.152 in 137 cases), so in all these cases it is not preferred in the grand-canonical ensemble either. At the folds S/S*_K of the Saturn is 0.810–0.814 times that of the ring with the same E (0.814 in flat space), so for Ω₁ → 1 I expect a supremum of about 0.8·0.73 ≈ 0.6 for Ω₂=0 and, if the same factor holds, about 0.8·0.85 ≈ 0.7 for two spins (extrapolation [A]).

*Saturns that are not in equilibrium.* If T or Ω_i of ring and hole differ, the configuration is stationary but not an equilibrium of the full system: charges can be exchanged through the gas, and by Lemma 1(b) S can be raised at first order. So such Saturns are no equilibrium phases, and they matter only for the supremum in Lemma 1. Nothing suggests that they
exceed S*_K: at fixed charges a maximum of S over all Saturns plus gas is a regular critical point (equal T and Ω_i: the solutions above), or a fold of the family, or lies at its boundary. At the boundary (1) a component shrinks to zero, which leaves a ring or a hole alone, covered by (B) for rings and by Prop. 3; or (2) a component becomes extremal; then energy taken
from the other component raises S like √ε, and if both are extremal one expects |Ω_i|>1 for the hole, as for an isolated extremal hole (proof of Prop. 3; here the hole sits in the field of the ring, so this is [A]), which then sheds J_i to the gas with the same effect; or (3) the ring goes to infinity and acts like gas (remark in 5.2), where S*_K is approached from below; or (4) ring and hole touch or the ring becomes singular.
Folds and case (4) are not excluded by this argument. For small Saturns the exact flat solution decides (`check_flat_saturns.py`): in a random sample of 2·10⁶ members of the three-parameter family S_ring+S_hole is below the entropy of the static hole of the same mass, with ratio up to 1 only for very light rings (share of the ring in S: below 1 %: ratio up to 1.000; 1–5 %: 0.707, 5–10 %: 0.523, 10–20 %: 0.440, 20–40 %: 0.366, 40–60 %: 0.308, 60–100 %: 0.353); no critical point at fixed (M,J) that I found is a maximum (11 values of j from 0.93 to 3: 14 with equal T and Ω, 5 with unequal T or Ω at folds of the family, 0 others; 18 saddles, 1 minimum; largest ratio at one of them 0.30; Newton's method from 20000 random starts for each j, which need not find all of them).
For fat Saturns with unequal T or Ω_i in AdS₅ the statement S<S*_K is an argument [A], not computed.

### 6.6 The limit Ω₁ → 1
*Limit problem.* Let e=Ω₁−1 → 0 at fixed κ, Ω₂. With ζ=R²ψ (co-rotating), Y ∝ −y and eR²=w fixed, AdS₅ in ring coordinates becomes

    ds² = W⁻²[ −(1+2xY+Y²−2wY²)dt² + 2Y²dt dζ + dY²/Y² + dx²/(1−x²) + (1−x²)(dφ+Ω₂dt)² ],   W = x+Y,                    (6.1)

again AdS₅ (w is a gauge parameter), and the ring becomes an infinitely long string along the null direction ∂_ζ with a horizon at Y=Y_h. `nullgeom.py`, `nullsolve.py`, `nullpath.py` solve the Einstein–DeTurck equations for this string; it is regular, with finite

    Se = lim eS,   f = lim e²J₁ = lim eΦ,   Je = lim eJ₂,   df = −Se dκ/2π − Je dΩ₂,   D̂ := lim e(E−J₁) = 2f + κSe/2π + Ω₂Je.    (6.2)

So at every fixed (κ,Ω₂) J₁ and E grow like (Ω₁−1)⁻². f falls with κ; for thin rings f → π/(6√3(κ+√(κ²+Ω₂²))) (from the charges in 4.1), which is π/(12√3κ) for Ω₂=0. So at fixed charges Ω₁ → 1 is possible only together with κ²+Ω₂² → ∞: infinitely large and thin rings with S → 0, covered by Prop. 4 (for Ω₂ → ∞ at fixed κ with the reservation made in 4.1). Hence these families do not reach Ω₁=1 at finite charges and finite temperature.
For D=E−J₁ → ∞ with J₂/D → b fixed and J₁ ≥ (1−b²)³D²/(π(1+b²)) one has S*_K → π(D²−J₂²)/D (exact for the seed holes Ω₁=1, a → 1; deviation 8·10⁻⁵ at D=10⁵, `check_limit_background.py`). All limit strings below satisfy the condition on J₁ with a factor of at least 1.9. Hence

    S/S*_K → Se D̂/(π(D̂²−Je²)).                                                                                      (6.3)

*Kerr membranes [P].* The holes with a → 1 at fixed r, b have the same kind of limit: κ=r+r(1+r²)/(r²+b²)−1/r, Ω₂=b(1+r²)/(r²+b²), f_K=π(r²+b²)(1−r²)²/(16r²(1−b²)), Se_K=π²(r²+b²)(1−r²)/(4r(1−b²)), Je_K=πb(1+r²)(r²+b²)(1−r²)/(8r²(1−b²)²), and (6.3) gives exactly
S/S*_K=2r/(1+r²)<1 (sympy, same script). The condition on J₁ under which (6.3) holds is satisfied by every membrane with κ ≥ 0: J₁ divided by its bound is 4r²(1+b²)/((1+r²)²(r²+b²)), and 4r²(1+b²)−(1+r²)²(r²+b²) is linear in b² and equals r²(1−r²)(3+r²) at b=0, r²(1−r²)(3−r²) at κ=0 and, for r² ≥ 1/2, (1−r²)(r⁴+4r²−1) at b=1, all ≥ 0. These are the "membrane-like" configurations of arXiv:1412.5680. For Ω₂>1 they exist only up to Ω₂<√2 and only below a largest κ_max(Ω₂), two for each κ
(numerically: κ_max=0.517, 0.354, 0.245, 0.164, 0.103, 0.056 for Ω₂=1.05, 1.1, 1.15, 1.2, 1.25, 1.3), and because (1+r²)/(2r)−Ω₂=(1+r²)(r−b)²/(2r(r²+b²)) ≥ 0 they obey

    S/S*_K = 2r/(1+r²) ≤ 1/Ω₂      (Ω₂>1).                                                                             (6.4)

*Results* (`limit_table.py`; f is taken from the first law). The strings satisfy a weaker condition than the rings: κ error < 4·10⁻³, no condition on ξ². The number in brackets counts those with κ error < 10⁻³.

| Ω₂ | solutions (κ error <10⁻³) | κ | S/S*_K (hot → cold) | coldest: κ error, ξ² | inner radius E_in, coldest or smallest | merger κ*: fits; E_in → 0 | S/S*_K at the merger: fits; stricter fits |
|---|---|---|---|---|---|---|---|
| 0 | 31 (26) | 0.903–4.50 | 0.140 → 0.684 | 2·10⁻³, 1 | 0.29 (κ=0.903), falling | 0.837–0.888; 0.85 | 0.712–0.742; 0.700–0.746 |
| 0.5 | 15 (8) | 0.837–1.20 | 0.472 → 0.670 | 4·10⁻³, 6 | – | 0.750–0.806 | 0.716–0.750; 0.700–0.752 |
| 1 | 18 (12) | 0.525–1.20 | 0.401 → 0.687 | 4·10⁻³, 3 | 0.41 (κ=0.534), falling | 0.436–0.479; 0.43 | 0.733–0.779; 0.716–0.781 |
| 1.1 | 18 (3) | 0.370–0.47 | 0.647 → 0.731 | 4·10⁻³, 2 | 0.33 (κ=0.374), falling | 0.329–0.346; 0.32 | 0.763–0.808; – |
| 1.15 | 17 (9) | 0.277–0.47 | 0.605 → 0.749 | 2·10⁻³, 3 | 0.32 (κ=0.277), falling | 0.212–0.244; 0.23 | 0.778–0.836; 0.754–0.832 |
| 1.2 | 61 (18) | 0.157–1.20 | 0.370 → 0.732 | 3·10⁻³, 2 | 0.47 (κ=0.19), then 0.50 | none down to κ=0.157 (fits: see text) | – |
| 1.25 | 16 (9) | 0.148–0.33 | 0.587 → 0.638 (κ=0.150) → 0.638 | 3·10⁻³, 9·10⁻¹ | 0.67 (κ=0.31), then 0.73 | none down to κ=0.148 | – |
| 1.3 | 12 (6) | 0.159–0.40 | 0.527 → 0.572 (κ=0.185) → 0.571 | 3·10⁻³, 4·10⁻¹ | 0.74 (κ=0.40), then 0.84 | none down to κ=0.159 | – |
| 1.5 | 12 (12) | 0.200–0.59 | 0.407 → 0.436 (κ=0.256) → 0.434 | 6·10⁻⁴, 3·10⁻³ | 0.79 (κ=0.59), then 0.97 | none down to κ=0.200 | – |

*Inner radius.* On the axis x=1, inside the ring, the proper distance from the horizon to the point Y → 0 (far inside) grows logarithmically. Compared with AdS₅ in the same coordinates it defines an effective inner radius (`limit_inner.py`)

    E_in = √w Y_h exp ∫₀^{Y_h} [ √(A/(A₀H))/(1+Y) − 1 ] dY/Y,     A₀ = A(Y=0),                                            (6.5)

which is √(Ω₁−1) times the radius at which the same proper distance from the centre would be reached in a space that has everywhere the form which the solution has for Y → 0. E_in=0 means that the horizon touches the axis. (This form is not exactly AdS₅: A₀=1.06–1.09 and T=0.83–0.89, like a slightly deformed AdS₃ × S² fibration.)

*The cold end for Ω₂ ≤ 1.15: merger with the axis.* The evidence for a merger is the inner radius: E_in² falls almost linearly in κ and, continued, reaches zero at the κ given last in the merger column. There the horizon reaches the axis, and I take the string to end on a Kerr membrane with the same κ and Ω₂. A second estimate assumes such an end: I fit f=f_K−Se_K(κ−κ*)/2π+C(κ−κ*)^p and Se=−2π∂f/∂κ, with (κ*,f_K,Se_K) on the curve of membranes (parameter r*), to f and Se of the coldest strings. (For Ω₂=0, 0.5 and 1 membranes exist at the κ of the strings, and f−f_K is seen to fall toward zero. For Ω₂=1.1 and 1.15 they exist only below κ_max=0.354 and 0.245, where I have no strings; there the merger is put into the fit, not seen in f and Se.) The table gives the range of up to 24 fits: the 4, 6 or 8 coldest solutions, taken from all or only from those at least 2 % apart in κ; p=1.5, 1.75, 2 or free (free p: 1.35–1.83); once for all solutions and once only for those with κ error < 10⁻³. Fits with κ*<0 or with an error above 1.5 % are dropped; for these Ω₂ they are 0 and 5 of 212. Both estimates of κ* agree to about 3 %. (In this fit f_K is replaced by its tangent at κ*. With the exact curve, where the membranes exist at the κ of the strings, the second reviewer finds S/S*_K=0.729–0.735, 0.735–0.761 and 0.765–0.770 at the merger for Ω₂=0, 0.5 and 1, `reviews/review6b_recheck.md`.) At Ω₂=1.15 the coldest string still has κ=0.28, so the extrapolation is longer there, and the string ends on the second kind of membrane (the one with the larger r of the two with this κ).

On the other side of the merger the ring is a membrane with a hole around the axis whose size goes to zero in the limit; there S/S*_K is exactly 2r/(1+r²). I take r<r* there, so that it is less than at the merger, for every Ω₂ [A]. For Ω₂=0 the finite rings extrapolated to Ω₁=1 support this (S/S*_K against the membranes: 0.622 ± 0.030 against 0.624 at κ=0.7, 0.690 ± 0.013 against 0.690 at κ=0.8, `limit.txt`). (At Ω₂=1.15 the membranes with r just below r* have κ>κ*, so there the line turns round at κ*.) If the ring went to r>r* instead, the ratio would rise further, for Ω₂>1 to at most 1/Ω₂ by (6.4) and for Ω₂ ≤ 1 toward 1, but it would stay below 1.

*The cold end for Ω₂ ≥ 1.2.* For Ω₂=1.2 E_in levels off at 0.47–0.50 below κ ≈ 0.2 (different runs differ by up to 5 %, as much as E_in changes there), and down to κ=0.157 there is no sign of a merger. (The fits alone would not show this: at Ω₂=1.2 12 of 24 fits to all strings and 14 of 24 to those with κ error < 10⁻³ give κ*=0.10–0.14 with S/S*_K=0.76–0.80, while the other 12 fits to all strings give κ*<0 with smaller residuals, 7·10⁻⁴ against 5·10⁻³ at best. I do not use them.) S/S*_K has reached 0.732 at the coldest string and still rises slowly; continued linearly in κ it would be about 0.79 at κ=0. For Ω₂=1.25, 1.3 and 1.5 the smallest E_in is larger and lies at higher κ. There S/S*_K levels off at the cold end, at about 0.64 for Ω₂=1.25 and 0.57–0.58 for Ω₂=1.3 (the two ways to get f, 6.2(10), differ by up to 3 % there), and has a flat maximum of 0.436 for Ω₂=1.5. So mergers with the axis end at some Ω₂ between 1.15 and 1.2; the next paragraph narrows this to 1.165–1.2. If Ω₂ is lowered from 1.2 at fixed κ, the string moves back to the axis. κ=0.21: E_in falls from 0.51 at Ω₂=1.2 to 0.38 at Ω₂=1.178, and E_in² extrapolates to zero at Ω₂ ≈ 1.155; S/S*_K rises from 0.704 to 0.749. κ=0.16: E_in falls from 0.50 at Ω₂=1.2 to 0.41 at Ω₂=1.188, and E_in² extrapolates to zero at Ω₂ ≈ 1.165; S/S*_K rises from 0.730 to 0.758 (κ error of the last solution 5·10⁻³, above the limit of the table).

*Supremum of the limit.* One spin: S/S*_K grows on cooling and is largest at the merger, ≈ 0.73 (0.70–0.76). Two spins: the value at the merger grows along the line of mergers, to 0.778–0.836 at Ω₂=1.15. Beyond that the line runs steeply to smaller κ: Ω₂ ≈ 1.155 at κ=0.21 and Ω₂ ≈ 1.165 at κ=0.16 (preceding paragraph); continued, it reaches κ=0 at some Ω₂ up to 1.2. At these two points the Kerr membranes have S/S*_K=0.82 and 0.83, and the ratio of the strings themselves, extrapolated to E_in=0, is 0.80–0.81 and 0.82. For κ → 0 and Ω₂=1.16–1.20 the membranes have 0.86–0.83, and by (6.4) no membrane can have more than 1/Ω₂. The strings that do not end on a membrane have up to 0.732 at Ω₂=1.2, and about 0.79 if continued linearly to κ=0. So I expect the supremum of the limit for two spins at the cold end of the line of mergers and estimate it as ≈ 0.85 (0.76–0.87). (Origin of the ranges. Two spins: the lower end is the largest ratio computed on a string, 0.758 (next paragraph); the upper end is 1/Ω₂ at Ω₂=1.15, by (6.4) the bound for all membranes with Ω₂ ≥ 1.15. One spin: the fits give 0.700–0.746; the upper end is raised by about 0.01 for the error of the ratio.)

Both numbers are extrapolations [A], and the step is long. The computed strings go up to 0.684 for one spin and 0.749 for two (0.758 with the last solution at κ=0.16, whose κ error is 5·10⁻³). They are less accurate than the rings: with the cut used for the rings (κ error < 10⁻³, ξ² < 0.01) the largest ratio of a string is 0.677 (0.631 for one spin), with κ error < 10⁻³ alone 0.723 (0.657). (One string, κ=0.302, Ω₂=1.15, was repeated on a finer grid: Se changes by 4·10⁻⁴, S/S*_K from 0.7224 to 0.7225, E_in from 0.390 to 0.393.) And these are suprema of the limit, not of the family: for Ω₂ ≥ 1.25 all 193 computed rings that can be compared lie above the strings with the same (κ,Ω₂), by 0.03–0.08 (at most 0.649 against 0.572, at κ=0.187, Ω₁=1.1, Ω₂=1.3), and for Ω₂=1.2 the rings at the maxima do so as well (Sec. 6.4). That none of them exceeds the value of the limit is an assumption; the estimate of at most 0.74 (Ω₁=1.03, Ω₂=1.25) in 6.4 supports it.

*Comparison with arXiv:1412.5680.* That paper describes the limit Ω₁ → 1 for κ<2 as membrane-like throughout. I find a string of finite thickness for κ*<κ<2 and a membrane only for κ<κ*. For the sign of S*_K−S this makes no difference, but the supremum depends on it: for membranes up to κ=2 the ratio 2r/(1+r²) would tend to 1. So ≈ 0.73 for one spin
rests on my strings. The finite rings support them: at Ω₁=1.02 and κ=1.04, 1.26, 1.60 the ratio is 0.599, 0.493, 0.392; the strings have 0.585, 0.477, 0.377, the membranes 0.817, 0.903, 0.976.

*Rings held by a strut.* In the runs above Ω₁>1 is built in. To see what happens at Ω₁ ≤ 1 I gave up the balance condition: in `ringstrut.py` the disk inside the ring carries a conical defect (proper period 2πe^{−L/2} of φ around it; L<0 is an angle excess, a strut that pushes the ring outward), and Ω₁ itself is the path variable. Thin rings with Ω₁ ≤ 1 need
Λ := ½(κ+√(κ²+Ω₂²))(e^{−L/2}−1) ≥ Λ_min(Ω₁) by (4.1a), with Λ_min=1 at Ω₁=1 (for R → ∞) and 1.17 at Ω₁=0.955. (Λ is the force in units of the ring's own tension. The excess angle itself, 4πΛ/(κ+√(κ²+Ω₂²)), goes to zero for thin rings.) Fat rings (`strut_table.py`, cut of 6.2 with z<0.1): in all runs with Ω₁ ≤ 1 (Ω₂=0, κ=2.24–2.6, Ω₁=0.955–1,
J₁=0.8–10) a strut with Λ ≥ 1.5 was needed: 1.5–1.8 at Ω₁=1, 2.2 at Ω₁=0.955. At fixed κ=2.6, Ω₁=1 the excess falls while the ring grows, but J₁ then increases steeply, apparently without bound at L ≈ −0.9, before the strut disappears. On the way to Ω₁=1 at smaller κ: for κ=1.49, Ω₂=0 and L ≥ −1.06, (Ω₁−1)²J₁ stays above the value f_K of the Kerr
membrane (ratio ≥ 1.06), so J₁ seems to grow without bound there (the runs inside the cut stop at Ω₁=1.025). For κ=1.484, Ω₂=1 it falls from 0.073 at Ω₁=1.100 to 0.0017 at Ω₁=1.007, so there Ω₁=1 may be reached at finite J₁, but only with a strong strut (L=−1.51, Λ=1.85 at the last solution). The hot strut rings (κ=2.7–5.6) that should show the approach to (4.1a) all fail the data cut. I found no path to a balanced ring with Ω₁ ≤ 1. These are a few
paths, not a search.

*R=∞ in 4.3.* The thin limit strings (ε=0.055–0.092) give S/S_lead=1.105–1.170, i.e. c=1.92–1.86, continuing the last row of the table in 4.3.

### 6.7 What is not covered
1. The numbers have no rigorous error bounds, and values between the solutions are interpolated. The errors estimated in 6.2 are about 1 % in S/S*_K at most for the solutions that matter. The margin is 26 % for the computed rings and Saturns and 25 % for the computed limit strings. In the limit of infinite charge it is about 27 % (24–30 %) for one spin and about 15 % (13–24 %) for two, by extrapolation; these ranges are no bounds.
2. Existence of rings with |Ω₁|,|Ω₂| ≤ 1: excluded at leading order for thin rings (Sec. 4.1) and for thin circular rings in a rotation plane around a hole (Sec. 5.1). For fat ones Ω₁>1 is an input of my code. What the numerics shows is that the computed families run to infinite charge at Ω₁ → 1 (6.6), in agreement with arXiv:1412.5680, which found Ω₁>1 for all its rings, and that the few unbalanced
rings computed at Ω₁ ≤ 1 need a strut of order one (end of 6.6). A family with |Ω_i| ≤ 1 that is not connected to these is not excluded; there is no uniqueness theorem.
3. Parts of parameter space without solutions of my own: (a) rings with two spins at E ≳ 200, except for the lines along the maximum and the limit itself; (b) cold rings with two spins whose S² is close to extremal, beyond the ends of the lines in 6.4; (c) rings with one spin colder than the coldest solutions of each line, where Lemma 5 is used with the
assumption that J₁ keeps growing; (d) limit strings with Ω₂ between the computed values and above 1.5, and below the coldest κ of each Ω₂; (e) Saturns colder than the ends of the lines in 6.5, with E ≳ 40, or with Ω₂>0 away from the computed lines, and their limit Ω₁ → 1.
4. Fat Saturns with unequal T or Ω_i: not equilibria; that they do not exceed S*_K is an argument [A], not computed (Sec. 6.5).
5. Fat helical rings, fat configurations with several rings, and solutions with fewer symmetries. (Two thin rings in the same rotation plane with the same T, Ω_i have the same R, r₀, χ by (4.1) and (1.3), so they would coincide; this is the argument of hep-th/0702111, Sec. 5, against multi-ring equilibria in flat space. Rings in orthogonal planes, which
exist in flat space (arXiv:0712.2425, abstract only), are not excluded by it; thin ones of fixed shape lose by 4.2.)
6. Horizons with hair: assumption (G2) excludes condensates of the gas modes and of the metric itself (black resonators, hairy rings) at leading order. "Radiation-dressed" means here: with thermal or rotating gas in the sense of (G1)–(G4).

### 6.8 Conclusion of the numerical part
In the range covered: (A) the computed families have Ω₁>1 throughout (an input of the code) and run to infinite charge at Ω₁ → 1, for the Saturns as far as the lines of 6.5 show; no ring and no equilibrium Saturn with |Ω₁|,|Ω₂| ≤ 1 is known. So by Lemma 1 none of the computed ones is a microcanonical equilibrium in the presence of gas (at folds: [A]).
(B) S<S*_K for every computed ring and every computed equilibrium Saturn, with S/S*_K ≤ 0.74; in the limit of infinite charge the extrapolated supremum is ≈ 0.73 (0.70–0.76) for one spin and ≈ 0.85 (0.76–0.87) for two. By Lemma 2 the same bounds hold with gas added. (B) alone already decides the question for these solutions, and by interpolation for the
families between them: whatever the gas does, they do not win.

## 7. Relation to the literature and novelty check
*What was known.* arXiv:2412.06904 compares rings with the Kerr–AdS₅ and Grey Galaxy phases at small size only (Sec. 1.6, App. A); it suspects that large rings have Ω>1 as well and never dominate, and leaves them to future work (full quotations in Sec. 0). arXiv:0806.1954 gives the thin rings and thin Saturns around a static hole; its equations (2.17)–(2.18)
together with the remark on p. 22, that rotation in transverse directions does not affect the equilibrium, already imply Ω₁>1 for thin circular rings with S² spin. arXiv:1412.5680 gives the fat rings with one spin and their comparison with Kerr–AdS₅ holes in the grand-canonical ensemble and at M=10. Both remark that Ω>1 makes them unstable to superradiance. In flat
space hep-th/0702111 argues that the entropy at fixed (M,J) is bounded by that of the static hole and approached by Saturns with a light, very large ring. That paper also asks for the configuration of maximal entropy in equilibrium with Hawking radiation and suggests "an MP black hole surrounded by spinning radiation"; in AdS this is the Grey Galaxy.

*What is new here,* as far as my searches show: the comparison at fixed charges for rings and Saturns up to and above the AdS size, with gas (Lemmas 1, 2, 4, 5); for thin circular rings the result |Ω_ring|>1 around arbitrary non-extremal Kerr–AdS₅ holes (Prop. 5) and the argument for strings of any shape (Secs. 4.1, 4.2); the
numerical doubly spinning rings and black Saturns in AdS₅; and the limit Ω₁ → 1 as a string. [Note added in the preparation of this submission: not new here are the entropy comparison for thin circular rings uniform in the radius (Prop. 4 with its Corollary) and the seed bound (3.1); both are in the accepted Physics Commons submission #16532 (https://github.com/OpenRSI-Foundation/physics-commons/issues/16532) (see Sec. 4.2).]

*First pass* (2026-12-31, 11:57 UTC): 14 arXiv API queries ("grey galaxy/galaxies", black rings/Saturns in AdS, blackfolds in AdS, …)
and the INSPIRE citation lists of arXiv:2412.06904 (30), 1412.5680 (25), 2305.08922 (71), 0806.1954 (126). By title and abstract none compares ring or
Saturn horizons with Grey Galaxies. The closest items were opened and read: arXiv:1012.5081 (blackfolds in (A)dS; helical rings, no gas; helical rings enter only the side remarks in 4.1, 4.2 and 5.2),
2611.20701 (doubly spinning black Saturns in flat space), 2307.03011 and 2512.07825 (thermodynamic-volume inequalities tested on thin AdS rings),
2606.30794 and 2606.30797 (black holes with radiation, no rings).

*Second pass* (2026-12-31, 16:10 UTC): 13 further arXiv queries, sorted by date, and the same four citation lists (unchanged). The abstracts of the newest items that could be related (arXiv:2612.21390, 2611.26287, 2611.08618) were read; none compares ring or Saturn horizons with Grey Galaxies.
*Third pass* (2027-01-01, 04:13 UTC): 15 arXiv queries sorted by date (the earlier ones and "ring horizon", "non-spherical horizon", "grey" with "black ring") and the same four citation lists (30, 25, 71, 126: unchanged). No new item compares ring or Saturn horizons with Grey Galaxies.

*Fourth pass* (2027-01-01, 08:36 UTC): six arXiv queries sorted by date ("grey galaxy", black rings in AdS, "black Saturn" as before; new: "superradiant" with "Kerr-AdS", "rotating black holes" with "microcanonical"). Judged by title, no new item compares ring or Saturn horizons with Grey Galaxies.
