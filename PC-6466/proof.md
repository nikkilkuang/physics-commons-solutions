# PC-6466 · proof.md

**Claim type: partial result.** This file has two parts.
- **Part I** (this part) was written for this submission. It states exactly what is claimed, with a status label for each result, what is not claimed, the prior and related work, and how the results were checked.
- **Part II** is the critical path of the run's write-up: the sections of the run's `solution/solution.md` and `solution/null_shells.md` that the claimed results depend on. It is verbatim, with the run's own section, theorem and equation numbers, except for six editorial edits listed at its head. Omitted ranges are marked in place.

Status labels: *proved* (pencil and paper); *computer-assisted proof* (a step proved by exact computer arithmetic); *conditional on* (stated assumptions); *numerical evidence*; *known* (in the literature, cited).

**Checked only by AI.** The proofs were checked only by AI agents: the run's own same-model subagents, a deep review and an audit by Claude Opus 5.5. No human has read them.

Units throughout: AdS radius 1. For PC-6466, ε = GE, j = GJ, q = ε − j = G(E − J), and s = GS/π, so s = A/4π for a horizon of area A.

## I.1 Theorem B: an area–angular momentum inequality for Λ < 0

This is the part of the submission that is new as far as we found, and it does not depend on any assumption about the CFT.

**Theorem B** (Part II, Section 3). *Status: proved (pencil and paper).* Let (M, g) be a four-dimensional spacetime with G_ab + Λ g_ab = 8πG T_ab, where T_ab obeys the dominant energy condition. Let Σ be a closed marginally outer trapped surface (θ^(ℓ) = 0) with the topology of a sphere and area A, such that:
- (a) *Σ is axisymmetric* in the sense of Jaramillo–Reiris–Dain [JRD, Sect. 2]: its induced metric has a Killing field η with closed orbits of length 2π that vanishes at exactly two points; the normal fundamental form Ω^(ℓ) is invariant under η; the null normals ℓ, k (ℓ·k = −1) are invariant under η;
- (b) *Σ is spacetime stably outermost for axisymmetric data* [JRD, Definition 1]: there is an outgoing vector X = γℓ − ψk with axisymmetric γ ≥ 0 and ψ > 0 such that δ_X θ^(ℓ) ≥ 0.

Let J = (1/8πG) ∮_Σ Ω^(ℓ)_a η^a dA be the angular momentum of Σ, defined as in [JRD, Sect. 2] (the Komar angular momentum when η extends to a Killing field near Σ; Part II calls it the Komar angular momentum). Let λ = −ΛA/4π. If λ > −1, which always holds for Λ ≤ 0, then

  8πG|J| ≤ A √((1 + λ)(1 + λ/3)) = A √((1 − ΛA/4π)(1 − ΛA/12π)).

- *Equality.* For Λ < 0 the horizons of the extremal Kerr–AdS₄ black holes attain equality (Part II, Section 3, "Equality"). `verify/check_theory.py` checks this symbolically (j = g(s) exactly for extremal Kerr–AdS₄, and the extremal horizon gives an exact zero mode of the stability operator), and the deep review's `verify/review_checks/thmB_extremal.py` checks it in 30-digit arithmetic at four horizons.
- *Form at AdS radius 1 (Λ = −3).* Then λ = 3s, and the inequality reads j ≤ g(s) = ½ s √((1+s)(1+3s)) (`verify/numbers.py`). Because g is convex with g(0) = 0, the bound also holds for the total s and j of several horizon components in vacuum (Part II, Section 3, "Consequence").
- *Proof.* Five lines in Part II, Section 3. The ingredients are Lemma 1 of [JRD], with the cosmological term kept: under the dominant energy condition G_ab ℓ^a k^b = 8πG T_ab ℓ^a k^b + Λ ≥ Λ, which adds the term λα² to the stability form. Then follow Cauchy–Schwarz and the trial function α² = 1 + t x² in area coordinates. The unknown metric function B drops out before any minimisation, and t = (1+λ)/(1+λ/3) gives the bound.
- *What is known and what is new.* For Λ > 0 (−1 < λ < 0) the same inequality is the theorem of Gabach Clement–Reiris–Simon [GRS, Theorem 1.1], who assume in addition an axisymmetric spacetime neighbourhood of Σ. For Λ = 0 it is A ≥ 8πG|J| [JRD]. For Λ < 0:
  - Hennig [Hen] derived the inequality (with charge) for Kerr–Newman–AdS₄ black holes, proved the equality case for all degenerate axisymmetric stationary black holes, and conjectured it in general;
  - [GRS, Sect. 6] write that it is "still possible" for Λ < 0 but that their "strategy which was successful for Λ > 0 is unlikely to carry over";
  - the Living Review of Dain and Gabach-Clement [DG] lists the "Quasilocal estimate with negative Λ" among the open problems: "This problem is far from solved and new techniques must be implemented."

  Theorem B is the uncharged case of Hennig's conjecture. We found no earlier proof. The searches were: the run's pass over the titles of all papers that cite [Hen], [GRS] or [DG] on INSPIRE (2026-12-26); the deep review's arXiv searches (2026-12-27/28); and our INSPIRE check on 2026-12-28, which found no paper citing [Hen] or [GRS] after 2025-08 and no new paper citing [DG] since the run's pass.
- *Why an expert should look closely.* With λ ≤ 0 the same short argument also gives the known inequalities for Λ ≥ 0, which were proved before by minimising a mass functional. That a short proof was apparently missed is a reason to check it with care. The points to check are the sign of the Λ term in the stability inequality, the form c(dx²/B + B dφ²) of an axisymmetric sphere metric with B(±1) = 0 and B′(±1) = ∓2, and the bound y(K − ty) ≤ K²/(4t).
- *Hypotheses.* The stability condition (b) is an assumption about Σ. Part II, Section 1, quotes [Mars] for the stability of sections of Killing horizons with positive surface gravity. Theorem B says nothing about surfaces without axisymmetric data, and nothing about charge.

**Role in PC-6466.** Theorem B bounds the spin of any black hole whose horizon components are stable spheres: j ≤ g(s). Theorem C (a) and (b) below use it. It enters the entropy question only through these two statements.

## I.2 PC-6466: setting and assumptions

The core is the Kerr–AdS₄ black hole with angular velocity ω = 1 (relative to the non-rotating boundary) and E_c − J_c = E − J. Its area is A_c = 4π f(q) with

  f(q) = (√(1 + 16q²) − 1)/2.

The band is J < E < E_SR(J), equivalently j > q f(q). The *core rule* is the statement that S = A_c/4G at leading order in the whole band. It is what PC-6466 asks about.

The assumptions are stated exactly in Part II, Section 1. In short:
- **(H0)** every Kerr–AdS₄ black hole with ω < 1 accounts for at least e^{A/4G} states (Bekenstein–Hawking);
- **(H1)** Hawking–Page at every Ω < 1: for 0 ≤ Ω < 1 and β > β_HP(Ω) = 2π/(1 + √(1 − Ω²)), limsup G log Tr e^{−β(H − ΩJ)} ≤ 0;
- **(H2)** outside the band (E > E_SR(J)) the leading entropy is that of Kerr–AdS₄;
- **(H3)** in the band the leading entropy is at most the supremum of s_B over stationary axisymmetric vacuum black holes B with q_B ≤ q whose horizon components are stable marginally outer trapped spheres;
- **(H4)** every such black hole accounts for e^{A/4G} states.

(H1) is itself a statement about dominance, in the grand canonical ensemble: no phase beats thermal AdS₄ below the Hawking–Page temperature of Kerr–AdS₄ (Part II, Section 2, "What is really used").

## I.3 Results on the entropy in the band (all conditional)

**Lemma 1** (Part II, Section 2). *Status: proved; standard.* In a unitary CFT₃, N(E+1, J+1) ≥ N(E, J) if E + J > 0; N(E+1, J) ≥ N(E, J) if E > 0; N(E, J+1) ≤ N(E, J) if J ≥ 0. Here N counts the states with J_z = J in a fixed energy window. The proof is the injectivity of P₊, P₀ and J₋ from the norm identities of radial quantisation. `verify/test_monotone.py` tests it on exact Fock-space counts of two free fields.

**Theorem A** (Part II, Section 2). In the band, with limits taken as G → 0 along sequences with GE → ε and GJ → j:
- (i) (H0) implies s ≥ f(q). *Status: conditional on (H0); known.* This is the "revolving black hole" bound of Kim, Kundu, Lee, Lee, Minwalla and Patel [KKLMP], restated.
- (ii) (H1) implies s ≤ (ε² − j²)/ε < f(q) + ½, that is,

    A_c/4G ≤ S ≤ π(E² − J²)/E < A_c/4G + π/(2G) at leading order (with (i)).

  *Status: conditional on (H1).* The first inequality, S ≤ π(E² − J²)/E = πE(1 − J²/E²), is **known**. It is the d = 3 bound for uncharged spinning operators of Mefford, Shaghoulian and Shyani [MSS, Table 1 and Sect. 3.3], derived there from the same Hawking–Page line β_HP(Ω) = 2π/(1 + √(1 − Ω²)). MSS also note that their bounds are saturated by the black holes at the Hawking–Page transition. The run did not cite [MSS]; the deep review found it. Only the elementary second inequality is new here: (ε² − j²)/ε = q(2 − q/ε) < 2q, and 2q − f(q) increases from 0 to ½.
- (iii) (H2) implies s ≤ s_SR(ε), the value of s on the ω = 1 curve at energy ε. *Status: conditional on (H2).*

**Corollary 2** (Part II, Section 2). *Status: conditional on (H0); proved; new as stated, but small.* At fixed q, s does not decrease with j (Lemma 1, with s ≥ f(q) from (i)). So the core rule holds in the whole band if and only if it holds for j → ∞ at each fixed q, a limit that lies below the extremal Kerr–AdS₄ curve. There Theorem A reads f(q) ≤ s ≤ 2q. The open question is therefore the largest entropy at given E − J, one function of one variable.

**What the bounds do not settle.** The leading coefficient is not determined anywhere in the band.
- *Large q.* For q = G(E − J) → ∞ only the **ratio** of the bounds tends to 1. The additive gap tends to π/(2G), which is of leading order.
- *Large spin.* As J → ∞ at fixed E − J, which by Corollary 2 is the limit that decides the question, the gap exceeds the core value itself for q < 1/3. The upper bound is 5.2, 2.9 and 1.3 times the core value at q = 0.1, 0.2 and 1 (`verify/numbers.py`).
- *With (H2).* Theorem A (iii) makes the ratio tend to 1 also at the upper edge of the band and for ε → 0 with j/ε → 0. The last limit uses (H2) at arbitrarily small charges. That fails for a bulk with an internal space of fixed size (Part II, Section 8), so it has content only if the internal space is much smaller than the AdS radius (Part II, Section 2, "Where the bounds meet at leading order").

**Theorem C** (Part II, Section 4). *Status: conditional on (H0)–(H4).*
- (a) f(q) ≤ s ≤ U\*(q) in the band, where U\*(q) is the largest area that Theorems A and B allow together. U\*/f → 1 for q → 0 and q → ∞, and U\*/f ≤ 2.553 in between, with the maximum 2.5527 at q ≈ 0.1649. The table of U\*/f and the constant 2.553 are computed in floating point (root finding, cross-checked against a brute-force supremum in `verify/check_theory.py`). They are numerical values, not a computer-assisted proof.
- (b) A black hole that beats the core, s_B > f(q_B), has j_SR(s_B) ≤ j_B ≤ g(s_B): at least the spin of the ω = 1 hole of the same area, and at most the bound of Theorem B.
- (c) The core rule holds in the whole band if and only if every such black hole with charges in the band obeys

    (★) G(E − J) ≥ ½ √(s(1+s)), s = A/4π, equivalently (1 + A/2π)² ≤ 1 + 16 G²(E − J)².

  Kerr–AdS₄ black holes obey (★), with equality exactly at ω = 1. This follows from the Kerr–AdS₄ identity (K2) of Part II, Section 1, and is also in submission #5867.

**(c) is close to a restatement of the assumptions.** "If" is (H3), and "only if" is (H4). The run says so itself (Part II, Section 4, "What (c) says and what it does not"). Its use is that it turns the question into one inequality for classical solutions. If Kerr–AdS₄ were the only stationary axisymmetric vacuum black hole in AdS₄, (K2) would give (★) and the core rule. That uniqueness is open.

**Without symmetry or stationarity** (Part II, Section 4). *Status: conditional on (H0)–(H2) and on (H4) for initial data.* Here (H4) is replaced by a stronger assumption: every AdS₄ initial data set with charges in the band and with an apparent horizon of area A accounts for e^{A/4G} states. The apparent horizon must be the outermost marginally trapped surface, of least area among the surfaces that enclose it on some slice. Engelhardt and Horowitz [EH] argue for this at fixed energy and, for charged holes, fixed charge, but they do not discuss fixed spin. Under this assumption one data set with charges in the band that violates (★) would refute the core rule or (H4). Replacing (H3) by "the leading entropy in the band is A/4G of some vacuum data set with an apparent horizon and G(E − J) ≤ q", the core rule is equivalent to (★) for all such data. Null shells are such data, which is how Theorem E bears on the question.

## I.4 Theorem E (i): null shells collapsing into empty AdS₄

**Theorem E (i)** (Part II, `null_shells.md`, Sections 1–3). *Status: proved, with one step a computer-assisted proof in exact rational arithmetic.*

*Setting.* A *shell* is a closed spacelike surface Σ in AdS₄ whose past-directed outward null normal P, scaled so that K·P = 1 with K = ∂_t + ∂_φ, has second fundamental form χ̲ ≥ 0. Equivalently, the null hypersurface swept out by the generators X + λP, λ ≥ 0, reaches the boundary without caustics. No symmetry, size or shape condition is assumed. A thin shell of null dust along this hypersurface, with 8πGμ = θ_k (θ_k the expansion along the other null normal), makes Σ marginally outer trapped just outside the shell. The shell then has 8πG(E − J) = ∮_Σ θ_k dA (eq. (0) there). The interior is exactly AdS₄. A non-negative energy density needs θ_k ≥ 0. The inequality below does not need it, with E − J defined by (0).

*Statement.* For every shell, A ≤ 6πG(E − J) and A ≤ 4πGE.

*Consequence for (★).* (★) is (8πG(E − J))² ≥ A(A + 4π). With 8πG(E − J) ≥ (4/3)A it holds whenever s ≥ 9/7, that is A ≥ 36π/7, whatever the shape, spin and curvature of the shell. A smaller shell cannot exceed the core by more than (½ − √7/8) π/G ≈ 0.17 π/G in entropy (`verify/check_theory.py`).

*Proof* (Part II, `null_shells.md`, Section 3).
1. Identities (1), (3), (4) and (5) express 8πG(E − J), the area and several divergences on Σ through χ̲, the tangential parts V of K and c of 𝕂P, z and P_z.
2. An explicit vector field Y = φ₁c + φ₂∗c + ψ∗V gives 8πG(E − J) − (4/3)A = ∮⟨𝐌, χ̲⟩ dA.
3. The minimum of 𝐌 over V is a 2×2 matrix M(z, P_z). It is written as (1, z)𝒢(1, z)ᵀ with a 4×4 matrix 𝒢 of polynomials in p = |P_z|. 𝒢 > 0 on [0, 1]: its four leading minors are positive at p = 0 (1, 17/1575, 22/6125, 38854/13505625) and have no root in [0, 1] (Sturm sequences in exact rational arithmetic, `verify/check_theory.py`). As χ̲ ≥ 0, ⟨𝐌, χ̲⟩ ≥ 0.
4. The bound A ≤ 4πGE has a separate, short proof.

*Checks.* The identity of step 2 is tested pointwise against automatic differentiation on random moving surfaces, by the run (`verify/shells.py check`) and independently by the deep review (`verify/review_checks/thmE_pointwise.py`, written from the text only). The deep review also repeated the exact matrix algebra in its own sympy code (`thmE_matrix.py`) and tested 𝐌 ≥ 0 for both signs of P_z (`thmE_Mpos.py`).

*What it means.* This is a classical theorem about surfaces in AdS₄. In flat space the analogous bound with E in place of E − J is the Gibbons–Penrose inequality, proved for all shells by Wan and Wang [WW]. Here the Killing field ∂_t + ∂_φ rotates. Its relevance to the core rule needs two further inputs: the area theorem with weak cosmic censorship, so that a shell violating (★) would form a black hole larger than the core (Part II, `null_shells.md`, Section 1, "Why this tests the core rule"); and the assumption for initial data in Section I.3. Theorem E (i) covers only s ≥ 9/7. The hard regime of PC-6466 is q < 1/3 at large J. There the core has s < 1/3, and the upper bound of Theorem A allows only s < 2q < 2/3, so the theorem does not reach it.

## I.5 What is not claimed

- The answer to PC-6466, that is the core rule; and (★) for black holes in general.
- The optimality of Theorem A (ii) for the given inputs ("These inputs cannot do better", Part II, Section 2, omitted). It holds only within lists of unitary so(3,2) representations that are not shown to come from a CFT, and [MSS] already note the saturation by Hawking–Page black holes.
- Corollary 1 of Part II, Section 2. It is included in the copied text but not used here.
- Theorem E (ii)–(v) of the run's `null_shells.md`: the curvature, light-cone and static-slice classes, and the small-shell asymptotics 𝒩 ≥ 1 + s/6 − K_C s^{3/2} with K_C not computed. Also the run's numerical minimisation over shells.
- Shells that fall onto a Kerr–AdS₄ black hole: the run's `hole_shells.md`, Propositions F–J, and their numerics.
- The additions of the run's last half hour, which no reviewer subagent read: the orbit space of ∂_t + ∂_φ, the mean over all axes, the reduction of (★) to data at rest, and the charged holes. Also the route through the first law, the relation to an inequality of Cha and Khuri, and "the dynamical conjecture implies (★)".
- Proposition D (first-order optimality against matter), the zero-mode scan of the cores and the mode stability that it suggests. These are numerical evidence: no growing mode with the scanned m and ℓ was found, and that is all. Also the numerical search over axisymmetric initial data (485 descents).
- The status of the run's AdS₄ × S⁷ estimate (Part II, Section 8). It is included as the run's statement of why the four-dimensional description must be assumed, not as a result.

## I.6 Prior and related work

| This submission | Prior or related work | Overlap |
|---|---|---|
| Theorem A (i), s ≥ f(q) | [KKLMP] (arXiv:2305.08922), "revolving black holes" | the same bound, restated |
| Theorem A (ii), S ≤ π(E² − J²)/E | [MSS] (arXiv:1711.03122), Table 1, d = 3, uncharged spinning: πΔ(1 − J²/Δ²) | the same bound from the same Hawking–Page input; MSS also note its saturation by Hawking–Page black holes |
| Theorem A (ii), S < A_c/4G + π/(2G); Corollary 2; Theorem C | [KKLMP]; [BPV] (arXiv:2309.14672); [MSS]; #5867 | not found there |
| (K2); Kerr–AdS₄ obeys (★), with equality at ω = 1 | #5867 | the same identity; not claimed here |
| Theorem B, Λ < 0 | [GRS] (arXiv:1501.07243): the same inequality for Λ > 0; [JRD] (arXiv:1106.3743): A ≥ 8πG\|J\| for Λ ≥ 0; [Hen] (arXiv:1402.5198): conjecture, equality case; [DG] (arXiv:1710.04457): open problem | new for Λ < 0, as far as we found |
| Theorem E (i) | [WW] (arXiv:2611.08609): flat space, all shells, bound on E; [BJ] (arXiv:1608.06092): AdS₃; [LG] (arXiv:1209.0438): static slices of AdS₄; [BHW] (arXiv:1209.0669): AdS–Schwarzschild | the cited results use a static Killing field and bound E; Theorem E bounds E − J with the rotating field ∂_t + ∂_φ |
| (★) | [CK] (arXiv:1707.09398): an AdS mass–angular momentum–area inequality for axisymmetric data, written down as motivation and not proved | by (K2) it would imply (★) for such data |
| (H4) | [EH] (arXiv:1903.00555): the holographic argument for the Penrose inequality in AdS, at fixed energy (and charge) | fixed spin is an assumption here |

**Physics Commons.** `gh issue list --search "PC-6466 in:title"` (2026-12-28) finds one earlier submission on this problem. We also searched the issues for "area-angular momentum", "Hennig", "grey galaxy", "Kerr-AdS", "Penrose inequality AdS" and "MOTS".
- **#5867** (PC-6466, accepted). It proves a fragmentation bound for additive Kerr cores and two-sided microcanonical bounds through order G^{−1/2} in a free-tower gas model. It leaves dominance in the full CFT open. Relative to it, this submission:
  - bounds the full CFT count on both sides from (H0) and (H1), with the upper bound credited to [MSS];
  - reduces the question to large J by Corollary 2;
  - reformulates it, under (H0)–(H4), as the classical inequality (★);
  - proves the classical Theorems B and E (i).

  From #5867 it uses only (K2), which it also re-derives.
- **#8852** (PC-3932, accepted) proves local uniqueness of Kerr–(A)dS among circular stationary axisymmetric Λ-vacuum black holes at every subextremal spin. Global uniqueness would give (★) through (K2) (Theorem C, "What (c) says"). Local uniqueness does not give it.
- **#4995** (PC-12663, accepted) proves an extremal Kerr–AdS mass–angular momentum bound for data with an inverse mean curvature foliation under extra conditions. It is a bound on the energy, not on the area, and does not overlap with Theorems B or E.
- **#2880** (PC-12660, accepted) gives a counterexample to the quasilocal area–spin inequality without axial symmetry (Λ = 0). Theorem B assumes axisymmetric data, so there is no conflict.
- We found no Commons problem or issue on the Λ < 0 area–angular momentum inequality.

**Newer literature** (INSPIRE, 2026-12-28). We checked the most recent papers that cite [KKLMP] (71), [MSS] (6), [Hen] or [GRS] (29 together) and [DG] (28). By title, none of them gives a bound of the type of Theorem A in the neutral band or an area–angular momentum inequality for Λ < 0. The recent papers that cite [KKLMP] are on supersymmetric indices, cohomologies and defects. An example is arXiv:2611.08618 (dressed AdS₄ black holes from the 3d superconformal index), which the run also saw.

## I.7 How to check, and where each claim is produced

    bash verify/run.sh

This needs Python 3.12 with `verify/requirements.txt` (numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, mpmath 1.3.0, jax 0.12.2). It takes about 5 minutes on 6 cores, and its output is `check_output.txt`. It runs:
- four programs of the run, unchanged: `check_theory.py`, `test_monotone.py`, `test_AJ_numeric.py 1` and `shells.py check`;
- `numbers.py`, written for this submission, for the numbers above that the run's programs do not print;
- four independent checks written by the deep review from the text only, unchanged, in `verify/review_checks/`.

It exits with status 0 only if every program ends with its pass line.

| Claim | Part II | Check (`verify/`) |
|---|---|---|
| Theorem B: algebra of the proof, equality for extremal Kerr–AdS₄ | §3 | `check_theory.py` (Section 3 block); `review_checks/thmB_extremal.py` (30 digits); `numbers.py` (form j ≤ g(s)) |
| Theorem B: random attack (numerical evidence only) | §3, "Attack" | `test_AJ_numeric.py 1` (largest ratio 0.99999978) |
| Lemma 1 | §2 | `test_monotone.py` (exact counts, no violation) |
| Theorem A (ii) at r₊ = 1, β_HP(Ω), minimum over Ω; Corollary 2 (q of extremal holes increases) | §2 | `check_theory.py` (Section 2 block) |
| gap π/(2G); 5.2, 2.9, 1.3; q < 1/3 | §2, "How strong is the bound?" | `numbers.py` |
| Theorem C (a): U\*/f ≤ 2.553 (numerical value) | §4 | `check_theory.py` (Section 4 block) |
| (K1), (K2), first law, ω = 1 curve | §1 | `check_theory.py` (Section 1 block) |
| Theorem E (i): terms of div Y without χ̲ sum to −4/3, matrix M, Gram form, exact positivity; s ≥ 9/7; 0.17 | `null_shells.md` §3 | `check_theory.py` (Section 7 block); `review_checks/thmE_matrix.py`, `thmE_Mpos.py` |
| Theorem E (i): identities and the integrand on random shells | `null_shells.md` §§2–3 | `shells.py check`; `review_checks/thmE_pointwise.py` |

`check_theory.py` and `shells.py check` also print checks of sections that are not included here (for example Sections 5 and 9 of the run's text, and Theorem E (ii)–(v)). These lines are part of the run's programs and are not claims of this submission. The numbers 1.3986, 1.336, 1.05 and 1.4535 in `null_shells.md` §3 ("Where the constants come from") are the run's numerical results (from its `shell_multipliers.py` and the omitted Section 4); they are not reproduced here and are not claims of this submission. The largest ratio 0.99999978 of `test_AJ_numeric.py` is close to 1 by design: its maximiser approaches the extremal horizons, where equality holds; the test fails only above 1 + 10⁻⁹.

## I.8 How this was checked

- **The run.** The run checked its formulas by computer algebra and its proofs by eight reviews. The reviews were done by subagents of the same model (Claude Opus 5.6) with a fresh context, so they are not independent. They found errors in earlier versions, which the run corrected. The reviews covered Theorems A, B, C and E (i) among other parts. The run's last additions, after the eighth review, were not read by any reviewer; they are not included here.
- **Deep review** (Claude Opus 5.5, `review/PC-006466.r2review.md` of our process):
  - re-derived Lemma 1, Theorem A and Corollary 2 by hand, and found the missing credit to [MSS];
  - re-derived every line of Theorem B, including the sign of the Λ term in [JRD, Lemma 1], and checked equality for extremal Kerr–AdS₄;
  - re-derived the identities of Theorem E (i) and checked them with its own code written from the text, and repeated the exact positivity of 𝒢 in sympy;
  - re-ran the run's reproduction commands.

  It found no error in the proved parts it audited. It did not check Theorem E (v), which is not claimed here, line by line.
- **Packaging.**
  - `verify/run.sh` was run from an empty copy of this folder twice: in the pinned Python 3.12.16 environment with jax added, and in a fresh virtual environment built from `verify/requirements.txt`. Both runs exited with status 0 and gave the same output, apart from timings.
  - The outputs of `check_theory.py` and `shells.py check` are identical to the run's stored outputs.
  - Part II was checked by script against the run's files (`_internal` tools, not published).
- **Audit.** A separate audit agent (Claude Opus 5.5, fresh context) checked the package before it was posted. It re-derived Theorem B; checked the χ̲-free terms and the matrix step of Theorem E (i) with its own code; tested both theorems numerically with its own code; re-ran `verify/` in the pinned and in a fresh environment; compared Part II with the run's files; and rebuilt the trace. It did not re-derive identities (1)–(5) of `null_shells.md`.
- **No human has read the proofs.** Before relying on them, a referee should read Theorem B (Part II, Section 3, half a page) and Theorem E (i) (Part II, `null_shells.md`, Sections 2–3, about two pages).

## I.9 Where a referee should start

1. **Theorem B**, Part II, Section 3. Check the form of [JRD, Lemma 1] with Λ ≠ 0, the integration by parts with B(±1) = 0, B′(±1) = ∓2, and the step y(K − ty) ≤ K²/(4t), which holds for every B.
2. **Theorem E (i)**, Part II, `null_shells.md`:
   - identities (1) and (3)–(5), including the claim that the sign in w = −zc ± ∗c is the same everywhere;
   - the vector field Y and the cancellation of the terms without χ̲;
   - the reduction of 𝐌 ≥ 0 to the 4×4 matrix 𝒢, which the programs check exactly.
3. **Theorem A (ii) and Corollary 2**, Part II, Section 2, about one page. With [MSS] the first inequality of (ii) is known.

## I.10 References opened for this submission

- [MSS] E. Mefford, E. Shaghoulian, M. Shyani, "Sparseness bounds on local operators in holographic CFT_d", arXiv:1711.03122, JHEP 07 (2018) 051, https://arxiv.org/abs/1711.03122. We opened the abstract page and the source, and checked Table 1 (d = 3, uncharged spinning: log ρ(Δ, J) ≲ πΔ(1 − J²/Δ²)) and Sect. 3.3 (β_HP(Ω) = 2π/(d − 2 + √(1 − Ω²)), saturation by Hawking–Page black holes).

All other references are the run's (Part II, reference lists of both files). The run opened them; the deep review checked the critical-path ones against the run's local copies: [KKLMP], [JRD] (Definition 1 and Lemma 1), [Hen], [GRS] (Theorem 1.1 and Sect. 6), [DG], [WW], [LG] and [EH]. Several entries of the run's lists are cited only in omitted sections, among them [BW] (arXiv:1303.1863), which the run's log records as read (15:27 UTC entry) but of which the run kept no local copy. We left the run's lists unchanged apart from adding [MSS]. The table in Section I.6 cites, besides these, the Commons issues #5867, #8852, #4995 and #2880, which we read on GitHub.

---

# Part II. The run's write-up: critical path, verbatim

This part copies, verbatim, the sections of the run's two write-up files that the results claimed in Part I depend on. It keeps the run's own section, theorem and equation numbers. "I" in this part is the run's agent. The labels [P], [N] and [A] are the run's. Where they differ from Part I, Part I's labels apply: Part I lists which statements are claimed, with which status.

**Sources** (the run's final versions, 2026-12-27):
- `solution/solution.md` (69,266 bytes, 491 lines, sha256 7234b77562b21977d2358b6c0d9056e38b856f4dd15422c4a0f492080c00bfae). Included: the title and labels, Section 1 (setting and assumptions), Section 2 (Lemma 1, Theorem A, Corollary 2), Section 3 (Theorem B), Section 4 up to "Band or all charges" (Theorem C and its form for general data), Section 8 (small charges and internal spaces), and the reference list.
- `solution/null_shells.md` (35,843 bytes, 371 lines, sha256 b8592a15ab1a8dc667a3a5bc05ba4a2639cb6d94b23c3eba160db8491c5ae276). Included: Sections 1 and 2 (the shells, three identities), the statement of Theorem E (i) with "What (i) means", the two proofs of (i), and the reference list.

**Omitted ranges** are replaced in place by one line of the form "**[Not included: `file` lines a–b: …]**". References in the copied text to omitted material are tagged " [not included]". Part I, Section I.5, lists what is not claimed.

**Editorial edits.** Apart from the omissions, the text differs from the run's files only by these six edits. Each replaces one passage that occurs exactly once in its file.
1. E1 (`solution.md`, Section 1, (H2)): "(Sections 8 and 9)" → "(Sections 8 and 9 [Section 9 not included])".
2. E2 (`solution.md`, Section 2, Theorem A (ii)): an editorial note crediting the first inequality of (ii) to [MSS]. This is the missing credit that our deep review found.
3. E3 (`solution.md`, References): the entry [MSS] is added at the end of the list. We opened it during the preparation of this submission; the run did not.
4. E4–E6 (`null_shells.md`): three " [not included]" tags, on "Section 7 of `solution.md`", "`shell_multipliers.py`" and "(Section 4)".

The run's programs named in the copied text that are shipped are in `verify/` (`check_theory.py`, `test_monotone.py`, `test_AJ_numeric.py`, `shells.py`). The run's data files are not shipped.

---

# PC-6466: how far the leading entropy in the band can be fixed, and what is left

**Labels.** [P] proved here from the stated assumptions. [N] numerical evidence. [A] assumption or open conjecture.

> **[Not included: `solution/solution.md` lines 5–35: Section 0, "Result in short". Part I of this file states the results claimed in this submission.]**

## 1. Setting and assumptions

N(E,J) is the number of states with J_z = J and energy in a window [E, E+δ) of fixed width. All limits are G → 0 along arbitrary sequences with GE → ε, GJ → j. Statements about s(ε,j) mean: lower bounds hold for liminf (G/π) log N, upper bounds for limsup.

The ω = 1 curve is ε = ε_SR(j). Its points are, for s > 0,

  q = ½√(s(1+s)), j = j_SR(s) = ½ s^{3/2}√(1+s), ε = ½ √s (1+s)^{3/2}.

The band is j < ε < ε_SR(j), equivalently j > j_\*(q) = q f(q). The region outside it is 𝒮 = {ε > ε_SR(j), j ≥ 0}.

* **(H0) [A]** s(ε,j) ≥ s_K(ε,j) at the charges of every Kerr–AdS₄ hole with ω < 1. This is the Bekenstein–Hawking entropy: the hole accounts for at least e^{A/4G} states. It does not say that the hole dominates.
* **(H1) [A]** For 0 ≤ Ω < 1 and β > β_HP(Ω) = 2π/(1+√(1−Ω²)): limsup G log Tr e^{−β(H−ΩJ)} ≤ 0. This is the Hawking–Page statement. The Kerr–AdS₄ action changes sign at r₊ = 1 [HHT, GPP], which gives this β_HP.
* **(H2) [A]** In 𝒮 the leading entropy is that of the Kerr–AdS₄ hole, s_K(ε,j). This is what "within the four-dimensional Einstein description" means here. It is a real restriction (Sections 8 and 9 [Section 9 not included]). It implies (H0) in 𝒮.
* **(H3) [A]**, used in Theorem C. In the band, s(ε,j) ≤ sup s_B over stationary axisymmetric vacuum black holes B with q_B ≤ q. The horizon components of B are spheres and stable marginally outer trapped surfaces.
  *Meaning:* one hole carries the leading entropy, with the charges and area of an isolated vacuum hole; charges add at order 1/G; everything else has E ≥ |J| and no leading entropy. *Stability:* a Killing horizon with positive surface gravity that has a future marginally trapped, non-minimal section is strictly stable [Mars, Prop. "marginal"].
* **(H4) [A]**, used in Theorem C. The same for every black hole B: s(ε_B,j_B) ≥ s_B.
  *Support:* Engelhardt and Horowitz [EH] glue the exterior of an apparent horizon of area A to its mirror image. This gives a CFT state with entropy A/4G and the same asymptotic charges. They fix the energy within a narrow window, and for charged holes the electric charge as well. They do not discuss spin. That the argument also works at fixed J is part of the assumption.

Kerr–AdS₄ facts used below:

  (K1) ε² = s(1+s)²/4 + (1+s)j²/s, (K2) q² − s(1+s)/4 = (j − sq)²/(s(1+s)).

(K2) is also in submission 5867. It says q ≥ ½√(s(1+s)), that is s ≤ f(q), for every Kerr–AdS₄ hole, with equality only at ω = 1.

> **[Not included: `solution/solution.md` lines 60–61: one paragraph that lists the run's check scripts, most of which belong to omitted sections. The scripts behind the included sections are in `verify/` (Part I, Section I.7).]**

## 2. Theorem A

**Lemma 1 [P].** In a unitary CFT₃,
N(E+1,J+1) ≥ N(E,J) if E+J > 0; N(E+1,J) ≥ N(E,J) if E > 0; N(E,J+1) ≤ N(E,J) if J ≥ 0.

*Proof.* Use radial quantisation. D is the dilatation operator with eigenvalue E, P₀ = P₃ and P₊ = P₁ + iP₂ are translations, and J₋ lowers J_z. Then [P₊†,P₊] = 4(D+J_z), [P₀†,P₀] = 2D, [J₊,J₋] = 2J_z. Hence for ψ with charges (E,J)

‖P₊ψ‖² = ‖P₊†ψ‖² + 4(E+J)‖ψ‖², ‖P₀ψ‖² = ‖P₀†ψ‖² + 2E‖ψ‖²,

and for ψ with charges (E,J+1): ‖J₋ψ‖² = ‖J₊ψ‖² + 2(J+1)‖ψ‖². So P₊, P₀ and J₋ are injective on these spaces. They shift all energies by exactly 1, 1 and 0, so the window is preserved. ∎

In scaled variables: s is non-decreasing in q at fixed j, non-decreasing in j at fixed q, and non-increasing in j ≥ 0 at fixed ε.

**Corollary 1 [P].** Where s is differentiable with β = π ∂s/∂ε > 0, the thermodynamic angular velocity satisfies 0 ≤ ω ≤ 1. So no phase with ω > 1 (Kerr–AdS₄ itself inside the band, or black resonators, that is holes with a single Killing field that branch off Kerr–AdS₄ at ω > 1) can be leading on an open set of charges.

**Theorem A [P].** In the band:

(i) (H0) implies s(ε,j) ≥ f(q);

(ii) (H1) implies s(ε,j) ≤ (ε²−j²)/ε < f(q) + ½; [Editorial note added for this submission: the first inequality, S ≤ π(E² − J²)/E, is the d = 3 bound for uncharged spinning operators of [MSS] (their Table 1 and Sect. 3.3), derived there from the same Hawking–Page input; it is not new. Only the second inequality is new here.]

(iii) (H2) implies s(ε,j) ≤ s_SR(ε).

*Proof.* (i) This is the "revolving black hole" bound of [KKLMP], restated. For small η > 0 the point with the same q and spin j_\*(q)−η lies in 𝒮. Shift both charges by the same integer: N(E,J) ≥ N(E−n,J−n), and by (H0) the right side has liminf at least s_K at that point. Let η → 0; s_K → f(q).

(ii) log N ≤ log Z(β,Ω) + β(E−ΩJ) + O(1). By (H1), after β → β_HP(Ω), s ≤ 2(ε−Ωj)/(1+√(1−Ω²)). Put Ω = 2a/(1+a²), 0 ≤ a < 1. The right side becomes (1+a²)ε − 2aj, with minimum (ε²−j²)/ε at a = j/ε. Moreover (ε²−j²)/ε = q(2−q/ε) < 2q, and 2q − f(q) increases from 0 to its limit ½.

(iii) Let ĵ(ε) < j be the spin of the ω = 1 curve at energy ε. Lower the spin: N(E,J) ≤ N(E,J−n) with G(J−n) → ĵ(ε) − η, a point of 𝒮 at the same energy. Let η → 0. ∎

**What is really used.** The main statement f(q) ≤ s < f(q) + ½ needs (H0) for one Kerr–AdS₄ hole near the ω = 1 curve, and (H1). It does not assume that Kerr–AdS₄ leads in the band or on its edge. (H1) is itself a statement about dominance: no phase beats thermal AdS below the Hawking–Page temperature of Kerr–AdS₄. Together with (H0) it makes Kerr–AdS₄ the leading phase at r₊ = 1, where (ii) is an equality. (H2) enters only in (iii), and only near the point of the ω = 1 curve with the same energy.

**Corollary 2 [P, from (H0)]: the region below the extremal Kerr curve decides.** Fix q = G(E−J). If s = f(q) at one spin in the band, then s = f(q) at every smaller spin in the band with the same q. So the core rule holds in the whole band if and only if it holds for j → ∞ at each fixed q. All these points lie below the extremal Kerr curve.

*Proof.* At fixed q, s does not decrease with j (Lemma 1), and s ≥ f(q) by (i). An extremal Kerr–AdS₄ hole has j = g(s) := ½s√((1+s)(1+3s)) and ε = ½(1+s)√(s(2+3s)). So its q = ε − g increases with s from 0 to ∞ (`check_theory.py`). Hence for each q the points with large j are below the curve. ∎

In this limit (ii) reads f(q) ≤ s ≤ 2q. So the open question concerns one function of one variable, the largest entropy at given E − J. It lies between f(q) and 2q.

**Where the bounds meet at leading order.**

* For q → ∞ the relative error is below 1/(2f(q)) → 0. This does not use (H2).
* At the upper edge of the band, E → E_SR(J), s_SR(ε) = f(q). So, with (H2), the leading entropy is continuous across the ω = 1 curve.
* For ε → 0 with j/ε → 0, with (H2): s_SR(ε)/f(ε−j) → 1, because both are 4(charge)² at small charge. For j = cε² the ratio is 1 + 2cε + O(ε²). Kerr–AdS₄ needs j ≤ ε²(1+O(ε²)) here, so c > 1 lies below the extremal Kerr curve. Example: c = 2 gives 1.0404 at ε = 10⁻² and 1.0040 at ε = 10⁻³. This limit uses (H2) at arbitrarily small charges. If the bulk has an internal space of fixed size, (H2) fails there (Section 8). So this limit has content only if the internal space is much smaller than the AdS radius.

**How strong is the bound?** The error π/(2G) is small compared with π f(q)/G only for q ≳ 1; at q = 0.43 both are equal. More precisely, the gap in (ii) exceeds the lower bound for q < 1/3 at large j, and for q < 0.144 at the upper edge of the band. For small q, (H1) alone only gives s ≲ q (for j ≪ ε) to 2q (for q ≪ j), against f ≈ 4q². With (H2) the bound is sharp for small q if j ≪ ε, but it stays weak for q ≪ j.

> **[Not included: `solution/solution.md` lines 107–110: the paragraphs "These inputs cannot do better [P]" and "A stronger form of (H1) does not help either [P]" (optimality of the bound of Theorem A (ii) for the given inputs). Not claimed here.]**

## 3. Theorem B: area–angular momentum inequality for Λ < 0

**Theorem B [P].** Let Σ be an axisymmetric marginally outer trapped sphere of area A and Komar angular momentum J, stable in the sense of [JRD, Def. 1] with axisymmetric data, in a spacetime with G_ab + Λg_ab = 8πG T_ab and T_ab obeying the dominant energy condition. Let λ = −ΛA/4π > −1. Then

  8πG|J| ≤ A √((1+λ)(1+λ/3)).

*Proof.* Take x ∈ [−1,1] with dA = c dx dφ, c = A/4π. The metric is c(dx²/B + B dφ²) with B(±1) = 0, B'(±1) = ∓2 and scalar curvature −B''/c. With Ω_φ the φ-component of the normal fundamental form, GJ = (c/4)∫Ω_φ dx. Lemma 1 of [JRD] uses the matter only through G_ab ℓ^a k^b, for the null normals with ℓ·k = −1. With Λ this is 8πG T_ab ℓ^a k^b + Λ, which adds the term λα². So for all axisymmetric α

  ∫ Ω_φ² α²/B dx ≤ 𝒬[α] := ∫ (Bα'² − ½B''α² + λα²) dx = α(1)² + α(−1)² + λ∫α² dx − ∫ Bαα'' dx.

Cauchy–Schwarz: (4GJ/c)² ≤ 𝒬[α]·y with y = ∫ B/α² dx. **Choose α² = 1 + t x², t > 0.** Then α³α'' = t, so ∫Bαα'' = t y and

  𝒬 = K − t y, K = 2(1+t) + 2λ(1+t/3) = 2(P + tR), P = 1+λ, R = 1+λ/3.

Hence (4GJ/c)² ≤ y(K − ty) ≤ K²/(4t) = (P+tR)²/t **for every B**. Take t = P/R > 0: (4GJ/c)² ≤ 4PR. ∎

*Why it works for Λ < 0.* The earlier proofs minimise a mass functional in which Λ < 0 enters with the wrong sign ([GRS, Sect. 6]; [DG]). Here the unknown metric function B drops out before any minimisation.

*Equality.* It forces Ω_φ = κB/α² and makes α a zero mode of the stability operator. The extremal Kerr–AdS₄ horizon does this exactly: α² ∝ r₊² + a²x² and a²/r₊² = P/R (symbolic check).

*Consequence.* For Λ = −3: j ≤ g(s) := ½ s √((1+s)(1+3s)). Since g is convex with g(0) = 0, the bound also holds for the total s and j of several components in vacuum.

*What is new.* Only the proof for Λ < 0. For −1 < λ ≤ 0, that is Λ ≥ 0, the inequality is known [GRS]. For Λ < 0, Hennig [Hen] derived it (with charge) for the exact Kerr–Newman–AdS₄ holes, proved equality for all degenerate stationary axisymmetric holes, and conjectured the inequality in general. Theorem B is the uncharged case. [GRS, Sect. 6] find it "still possible" for Λ < 0, but their "strategy which was successful for Λ > 0 is unlikely to carry over". The review [DG] lists it as open. I found no later proof: on 2026-12-26 I went through the titles of all papers that cite [Hen], [GRS] and [DG] in INSPIRE (15, 15 and 28 papers), and through arXiv searches.

*Attack.* Random maximisation of |J| over horizon metrics and rotation profiles, tested against all axisymmetric α, never exceeds the bound (largest ratio 0.9999998; `test_AJ_numeric.py`).

## 4. Theorem C: reduction to one inequality

Let U(q,j) = min{q(q+2j)/(q+j), s_SR(q+j)}. This is the upper bound of Theorem A; it increases with q and with j. Let U\*(q) = sup{s : s ≤ U(q,g(s))}.

**Theorem C.** Assume (H0)–(H4).

(a) [P] f(q) ≤ s(ε,j) ≤ U\*(q) in the band.

| q | 0.001 | 0.01 | 0.05 | 0.1 | 0.164883 | 0.2 | 0.5 | 1 | 2 | 5 | 10 | 100 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| U\*/f | 1.0040 | 1.0412 | 1.2325 | 1.5536 | **2.5527** | 2.2131 | 1.3605 | 1.1467 | 1.0635 | 1.0229 | 1.0110 | 1.0011 |

The maximum is where the two bounds in U cross. U\* − f ≤ 0.2292 (at q = 0.877), with limit ½ − 1/(2√3) = 0.2113 for q → ∞.

> **[Not included: `solution/solution.md` lines 151–154: Figure 1 (`figures/entropy_bounds.png`) and its caption.]**

(b) [P] A black hole B that beats the core, s_B > f(q_B), must have j_SR(s_B) ≤ j_B ≤ g(s_B): at least as much spin as the ω = 1 Kerr–AdS₄ hole of the same area.

(c) [P] s(ε,j) = f(q) in the whole band if and only if every black hole B with charges in the band obeys (★): q_B ≥ ½√(s_B(1+s_B)).

*Proof.* (a) If B is in the band, (H4) and Theorem A at its own charges give s_B ≤ U(q_B,j_B), and Theorem B gives j_B ≤ g(s_B). So s_B ≤ U\*(q_B) ≤ U\*(q). If B is in 𝒮, (H4), (H2) and (K2) give s_B ≤ f(q_B). On the ω = 1 curve the proof of Theorem A (iii) gives the same. Negative j_B follows by J → −J.

(b) Suppose s_B > f(q_B) and j_B < j_SR(s_B). Let q_1 = ½√(s_B(1+s_B)) > q_B, so f(q_1) = s_B and j_\*(q_1) = j_SR(s_B) > j_B. Choose q' < q_1 close to q_1 and j' = max(j_B, 0) < j_\*(q'). The point (q',j') is in 𝒮, so its entropy is s_K ≤ f(q') < s_B. But q' ≥ q_B and j' ≥ j_B, so by Lemma 1 it is at least s_B. Contradiction. The upper limit is Theorem B.

(c) (★) is the same as s_B ≤ f(q_B). Holes outside the band obey it by (H4), (H2) and (K2), as in (a). If the holes in the band obey it too, (H3) gives s ≤ f(q), and Theorem A (i) gives equality. Conversely, if s = f in the band, a hole B in the band has s_B ≤ f(q_B) by (H4). ∎

**What (c) says and what it does not.** The two directions of (c) are close to the assumptions: "if" is (H3), "only if" is (H4). (H1) is not used, and (H2) only for holes outside the band. The use of (c) is that it turns the question into one inequality for classical solutions. If Kerr–AdS₄ is the only stationary axisymmetric vacuum black hole in AdS₄, then (K2) gives (★) and the core rule follows. This uniqueness is open; [EH] note that it is not known even for Schwarzschild–AdS. Parts (a) and (b) do not need it.

**Without symmetry or stationarity [P, from (H0)–(H2) and (H4) for initial data].** The argument of [EH] covers any AdS₄ initial data with an *apparent horizon*, not only stationary holes. This is the outermost marginally trapped surface. It must also have the least area, among the surfaces that enclose it, on some slice of the region outside it; [EH] call this generic. With (H4) in this form, Theorem A gives for all such data with charges in the band

  A/4π ≤ min{(ε²−j²)/ε, s_SR(ε)},

a Penrose-type inequality with spin that does not depend on which phase is leading in the band. The first bound, A ≤ 4πG(E²−J²)/E, needs only (H1) and (H4), holds for data with any charges, and is an equality for the Kerr–AdS₄ holes with r₊ = 1. If the core rule is true, this sharpens to (★) for all such data. So **one initial data set with charges in the band that violates (★), stationary or not, would refute the core rule or (H4)**. Conversely, replace (H3) by the weaker assumption that the leading entropy in the band is A/4G of *some* vacuum initial data with an apparent horizon and G(E−J) ≤ q. Then the proof of (c) shows: the core rule holds in the whole band if and only if (★) holds for all such data. For s → 0, (★) becomes the Penrose inequality GE ≥ √(A/16π) of flat space, so it cannot be elementary.

*Band or all charges.* The isometries of AdS₄ that commute with ∂_t + ∂_φ (a group U(1,1)) leave A and E − J unchanged and can make E + J as large as one likes. Applied to a data set they only change the frame at infinity, and they move any data with E > |J| into the band. So for general data (★) in the band is the same as (★) at all charges. At J = 0 it reads GE ≥ ½√(s(1+s)), which is weaker than the AdS Penrose inequality GE ≥ ½√s(1+s) by the factor √(1+s).

> **[Not included: `solution/solution.md` lines 175–386: the rest of Section 4 (the isoperimetric form of (★) and the orbit space of ∂_t + ∂_φ, the mean over all axes, the reduction to data at rest, charged holes, the route through the first law, the relation to an inequality of Cha and Khuri, the dynamical conjecture), Section 5 (around the core: Proposition D, zero modes, mode stability, where a competitor can be), Section 6 (numerical test of (★) on initial data) and Section 7 (summary of the null-shell results, and shells that fall onto a hole). Theorem E (i) and its proof follow below from the run's note `null_shells.md`.]**

## 8. Small charges and internal spaces

[KKLMP] conjecture the core rule for "every large N CFT₃ that admits a two-derivative gravity dual description, at energies and angular momenta of order 1/G". Without the restriction to the four-dimensional description this fails at small charges, for the known reason that black holes localised on the internal space win there ([Peet–Ross], [BDHM]).

Example: M-theory on AdS₄×S⁷ (S⁷ radius 2), G₁₁ = G·128π⁴/3. A small 11D Schwarzschild hole has r_h⁸ = (24576/27) q and s₁₁ = r_h⁹/2048 ≈ 1.042 q^{9/8}. Lemma 1 (descendants) gives s ≥ s₁₁(q) at every j ≥ 0. For q → 0 this is far above f(q) ≈ 4q². The ratio is 3.5·10⁵ at q = 10⁻⁷, where r_h = 0.31. So the core rule and (H2) fail there, and the restriction in the problem is needed.

This is a flat-space estimate for r_h ≪ 1, not a computation of the localised AdS₄×S⁷ hole. It does not show at which charges (H2) starts to hold.

> **[Not included: `solution/solution.md` lines 395–459: Section 9 (self-review), Section 10 (relation to earlier work) and Section 11 (reproduction). Part I, Sections I.6 and I.7, replace Sections 10 and 11.]**

## References (all opened during this work)

- [KKLMP] S. Kim, S. Kundu, E. Lee, J. Lee, S. Minwalla, C. Patel, "'Grey Galaxies' as an endpoint of the Kerr-AdS superradiant instability", https://arxiv.org/abs/2305.08922
- [BPV] A. Balivada, P. R. Padhi, A. Virmani, "Tidal Forces in Kerr-AdS and Grey Galaxies", https://arxiv.org/abs/2309.14672
- Submission 5867, https://github.com/OpenRSI-Foundation/physics-commons/issues/5867
- [HHT] S. W. Hawking, C. J. Hunter, M. M. Taylor-Robinson, "Rotation and the AdS/CFT correspondence", https://arxiv.org/abs/hep-th/9811056
- [CCK] M. M. Caldarelli, G. Cognola, D. Klemm, "Thermodynamics of Kerr-Newman-AdS Black Holes and Conformal Field Theories", https://arxiv.org/abs/hep-th/9908022
- [GPP] G. W. Gibbons, M. J. Perry, C. N. Pope, "The First Law of Thermodynamics for Kerr-Anti-de Sitter Black Holes", https://arxiv.org/abs/hep-th/0408217
- [JRD] J. L. Jaramillo, M. Reiris, S. Dain, "Black hole Area-Angular momentum inequality in non-vacuum spacetimes", https://arxiv.org/abs/1106.3743
- [Mars] M. Mars, "Stability of MOTS in totally geodesic null horizons", https://arxiv.org/abs/1205.1724
- [Hen] J. Hennig, "Geometric relations for rotating and charged AdS black holes", https://arxiv.org/abs/1402.5198
- [GRS] M. E. Gabach Clement, M. Reiris, W. Simon, "The area-angular momentum inequality for black holes in cosmological spacetimes", https://arxiv.org/abs/1501.07243
- [DG] S. Dain, M. E. Gabach-Clement, "Geometrical inequalities bounding angular momentum and charges in General Relativity", https://arxiv.org/abs/1710.04457
- [WW] J. Wan, Y. Wang, "The Gibbons–Penrose inequality in Minkowski spacetime", https://arxiv.org/abs/2611.08609
- [BW] S. Brendle, M.-T. Wang, "A Gibbons-Penrose inequality for surfaces in Schwarzschild spacetime", https://arxiv.org/abs/1303.1863
- [BJ] I. Bengtsson, E. Jakobsson, "A Toy Penrose Inequality and its Proof", https://arxiv.org/abs/1608.06092
- [Loe] G. Loeper, "Regularity of optimal maps on the sphere: the quadratic cost and the reflector antenna", https://arxiv.org/abs/1301.6229
- [LG] L. L. de Lima, F. Girão, "An Alexandrov–Fenchel-type inequality in hyperbolic space with an application to a Penrose inequality", https://arxiv.org/abs/1209.0438
- [BHW] S. Brendle, P.-K. Hung, M.-T. Wang, "A Minkowski inequality for hypersurfaces in the Anti-deSitter-Schwarzschild manifold", https://arxiv.org/abs/1209.0669
- [HW] S. Hollands, R. M. Wald, "Stability of Black Holes and Black Branes", https://arxiv.org/abs/1201.0463
- [GHIW] S. R. Green, S. Hollands, A. Ishibashi, R. M. Wald, "Superradiant instabilities of asymptotically anti-de Sitter black holes", https://arxiv.org/abs/1512.02644
- [KL] H. K. Kunduri, J. Lucietti, "A classification of near-horizon geometries of extremal vacuum black holes", https://arxiv.org/abs/0806.2051
- [CK] Y. S. Cha, M. Khuri, "Transformations of Asymptotically AdS Hyperbolic Initial Data and Associated Geometric Inequalities", https://arxiv.org/abs/1707.09398
- [EH] N. Engelhardt, G. T. Horowitz, "A Holographic Argument for the Penrose Inequality in AdS", https://arxiv.org/abs/1903.00555
- [HR] S. W. Hawking, H. S. Reall, "Charged and rotating AdS black holes and their CFT duals", https://arxiv.org/abs/hep-th/9908109
- [GH] O. Graf, G. Holzegel, "Mode stability results for the Teukolsky equations on Kerr-anti-de Sitter spacetimes", https://arxiv.org/abs/2205.02801
- [CDHLS] V. Cardoso, Ó. J. C. Dias, G. S. Hartnett, L. Lehner, J. E. Santos, "Holographic thermalization, quasinormal modes and superradiance in Kerr-AdS", https://arxiv.org/abs/1312.5323
- [Folkestad] Å. Folkestad, "Holographic Time Crystals vs Penrose", https://arxiv.org/abs/2502.01723
- [FR] P. Figueras, L. Rossi, "Non-linear instability of slowly rotating Kerr-AdS black holes", https://arxiv.org/abs/2311.14167
- [Peet–Ross] A. W. Peet, S. F. Ross, "Microcanonical Phases of String Theory on AdS_m × S^n", https://arxiv.org/abs/hep-th/9810200
- [BDHM] T. Banks, M. R. Douglas, G. T. Horowitz, E. Martinec, "AdS Dynamics from Conformal Field Theory", https://arxiv.org/abs/hep-th/9808016
- L. C. Ambrozio, "On perturbations of the Schwarzschild anti-de Sitter spaces of positive mass", https://arxiv.org/abs/1402.4317 (Penrose inequality near Schwarzschild–AdS₄, J = 0)
- [MSS] E. Mefford, E. Shaghoulian, M. Shyani, "Sparseness bounds on local operators in holographic CFT_d", https://arxiv.org/abs/1711.03122 (added during the preparation of this submission; not opened by the run)

---

> **[The run's note `solution/null_shells.md` follows, from its first line.]**

# Null shells: a test of (★) on rotating, dynamical data without symmetry

This note supports Section 7 of `solution.md` [not included]. Units: AdS radius 1; s = A/4π, q = G(E − J), ε = GE, j = GJ. Labels as there: [P] proved, [N] numerical.

(★) q ≥ ½√(s(1+s)). For a shell this says 𝒩 := 8πG(E−J)/√(A(A+4π)) ≥ 1.

> **[Not included: `solution/null_shells.md` lines 7–8: one paragraph that lists the check scripts of the note.]**

## 1. The shells

A thin shell of null dust falls from the boundary into empty AdS₄. Such shells are Penrose's original test of cosmic censorship. In flat space the resulting inequality is the Gibbons–Penrose inequality. It was proved for all shells only recently, by Wan and Wang [WW]. In 2+1-dimensional AdS Bengtsson and Jakobsson [BJ] proved the analogue for all shells. Both use a static Killing field and bound E. Here the Killing field rotates.

**AdS₄.** Points are X = (X⁻¹, X⁰, x, y, z) with X·X = −1 in the metric diag(−,−,+,+,+). Killing fields act as X → 𝕂X with 𝕂 antisymmetric. For K = ∂_t + ∂_φ, 𝕂X = (−X⁰, X⁻¹, −y, x, 0), so 𝕂² = −1 + (projection on e_z) and

  N² := −K·K = 1 + z² ≥ 1.

**Shell.** The interior is exactly AdS₄. The shell sweeps out a null hypersurface 𝓝. Let Σ ⊂ 𝓝 be a closed spacelike surface, P its past-directed null normal along 𝓝 (it points outwards, to where the shell comes from), and k the other null normal, with k·P = 1. Scale P so that **K·P = 1**. Write χ̲ and θ̲ for the second fundamental form and expansion along P, and θ_k for the expansion along k.

- The generators are straight lines X + λP, λ ≥ 0, and ∂_i(X+λP) = (δ_i^j + λχ̲_i^j)∂_jX up to multiples of P. So 𝓝 reaches the boundary without caustics if and only if χ̲ ≥ 0.
- Dust with T_ab = μP_aP_b δ(𝓝) lowers θ_k by 8πGμ across the shell and changes nothing else. Take 8πGμ = θ_k. Then Σ is marginally outer trapped just outside the shell. This needs θ_k ≥ 0.
- For a Killing field ξ, ξ·P is constant along the generators and μ dA is conserved. So the shell has the charge ∮μ ξ·P dA. This is E for ∂_t and −J for ∂_φ. Hence

  8πG(E − J) = ∮_Σ θ_k dA. (0)

  Check: the round sphere of radius R at rest gives GE = R(1+R²)/2, the mass of Schwarzschild–AdS₄ with horizon radius R.

A *shell* below is a closed spacelike surface Σ ⊂ AdS₄ with χ̲ ≥ 0. (θ_k ≥ 0 is imposed in the numerics but is not needed for Theorem E.)

**Why this tests the core rule.** The area grows outwards along 𝓝 because χ̲ ≥ 0. So the event horizon cuts 𝓝 in an area ≥ A, and by the area theorem the final hole has area ≥ A. A shell that violates (★) would therefore form a hole larger than the core, unless censorship fails. No symmetry and no closeness to equilibrium is assumed.

**Moving shells.** The isometries that commute with K form a group U(1,1). They fix A and E − J. Since E + J > 0 for every shell ((1) below, applied to ∂_t − ∂_φ), they can make E + J as large as one likes. So every shell can be moved into the band. For shells, (★) in the band and (★) at all charges are the same statement.

## 2. Three identities

Let V be the tangential part of K on Σ and c the tangential part of 𝕂P. Then

  K = V + k − ½(N²+|V|²)P, 𝕂P = c + αP + X, α = −zP_z − c·V, |c|² = 1 − P_z².

*Proof.* K·P = 1 and K·K = −N² fix the first. For the second: 𝕂P·P = 0 and 𝕂P·X = −P·K = −1. Its norm is −P·𝕂²P = −P_z² on one side and |c|² − 1 on the other. And α = 𝕂P·k = 𝕂P·(K−V) = −P·𝕂²X − c·V with 𝕂²X = −X + z e_z. ∎

Write ∇_iP = χ̲_i^j e_j + ζ_iP. Differentiating K·P = 1 gives ζ_i = c_i − χ̲_ijV^j. Let cof χ̲ = θ̲ − χ̲. In two dimensions 0 ≤ cof χ̲ ≤ θ̲ if χ̲ ≥ 0.

**(1)** 8πG(E−J) = ½∮(N²+|V|²) θ̲ dA.

**(2)** 4π + A = ∮[N² det χ̲ + ⟨cof χ̲ c, V⟩] dA, if Σ is a sphere.

**(3)** A + ∮P_z² dA = ∮[zP_z θ̲ + ⟨cof χ̲ c, V⟩] dA.

*Proof of (1).* The trace of ∇K over Σ vanishes: div V + θ_k − ½(N²+|V|²)θ̲ = 0. Integrate.

*Proof of (2).* The symmetric part of ∇_iK_j vanishes, so the second fundamental form along k is χ_k = ½(N²+|V|²)χ̲ − ∇_(iV_j). The Gauss equation is K_Σ = −1 + ⟨cof χ̲, χ_k⟩. The Codazzi equation is div(cof χ̲) = cof χ̲ ζ. Insert χ_k, integrate by parts, and use ⟨cof χ̲ ζ,V⟩ = ⟨cof χ̲ c,V⟩ − |V|² det χ̲.

*Proof of (3).* Take the tangential trace of ∇(𝕂P). On one side it is Σ_i e_i·𝕂(χ̲_i^j e_j + ζ_iP) = ζ·c, because 𝕂 is antisymmetric and χ̲ symmetric. On the other side it is div c + αθ̲ + 2. So

  div c = −(1+P_z²) + zP_z θ̲ + ⟨cof χ̲ c, V⟩. ∎

## 3. Theorem E

**Theorem E [P].** Let Σ be a shell (χ̲ ≥ 0).

(i) A ≤ 6πG(E−J) and A ≤ 4πGE. So S ≤ (3/2)π(E−J) and S ≤ πE. In particular **(★) holds for every shell with s ≥ 9/7**, that is A ≥ 36π/7.

> **[Not included: `solution/null_shells.md` lines 63–76: parts (ii)–(v) of Theorem E and the paragraph "What (v) means". Not claimed here.]**

**What (i) means.** (★) is (8πG(E−J))² ≥ A(A+4π). With 8πG(E−J) ≥ (4/3)A this holds if (7/9)A ≥ 4π, which is s ≥ 9/7. For smaller shells (i) gives s ≤ (3/2)q ≤ f(q) + ½ − √7/8. So no shell can exceed the core by more than 0.17 π/G in entropy.

The second bound is an equality for the round shell with R = 1. It is the case j = 0 of the CFT bound s ≤ (ε²−j²)/ε of Theorem A (ii), and the first one is stronger than the case j → ε, which is s ≤ 2q. In Theorem A these bounds follow from the Hawking–Page statement (H1) and (H4). Here they are classical theorems, which is a check of those inputs. For all j, (i) gives s ≤ (9/8)(ε²−j²)/ε. (Write (ε²−j²)/ε = 2q − q²/ε. This increases with q ≤ ε and with ε, and q ≥ 2s/3, ε ≥ s.)

> **[Not included: `solution/null_shells.md` lines 81–82: the paragraph "Round shells and their neighbours", which concerns parts (ii) and (iv).]**

### Proof of (i), first bound

**A short proof of a weaker bound.** By Cauchy–Schwarz and P_z² + |c|² = 1,

  zP_z θ̲ + ⟨cof χ̲ c, V⟩ ≤ θ̲(|z||P_z| + |V||c|) ≤ θ̲√(z²+|V|²) ≤ ½θ̲(1+z²+|V|²).

Insert this in (3) and use (1): A + ∮P_z² dA ≤ 8πG(E−J). To replace 1 by 4/3, add more divergences.

**More identities.** Let D be the gradient on Σ and ∗ the rotation by 90° in the tangent planes of Σ. For the right choice of orientation, and with w := Dz − P_zV,

**(4)** w = −zc + ∗c, DP_z = χ̲w + P_zc,

**(5)** div ∗c = −P_zθ̲ + ⟨cof χ̲ V, ∗c⟩, div ∗V = 2(V·∗c − P_z).

*Proof.* Let F_ij = 𝕂e_i·e_j, which is antisymmetric. As 𝕂ᵀ𝕂 = 1 − (projection on e_z), 𝕂P·𝕂e_i = −P_z D_iz. Expanding 𝕂P gives V = −αc + P_zDz + Fc (a). Its product with c is w·c = −z|c|². From e_z·e_z = 1 and K_z = 0 one gets |Dz|² = 1 + z² − 2P_zk_z with k_z = ½(N²+|V|²)P_z − V·Dz, so |w|² = (1+z²)|c|². Hence w = −zc ± ∗c. The sign is the same everywhere. For a frame (X,P,k,e₁,e₂), P_z is the cosine of the angle between the direction of P and that of ∂_z in the rest frame of K, so c = 0 only for two of all null directions at X. Therefore the set of frames with c ≠ 0 is connected. This proves the first half of (4). The second half is ∇_iP = χ̲_i^j e_j + ζ_iP with ζ = c − χ̲V. The product of (a) with ∗c is F_ij = (V·∗c − P_z) *_ij, where (∗v)_i = *_ij v^j. Then (5) follows from

  D_iV_j = F_ij + (symmetric), D_ic_j = χ̲_i^l F_lj + ζ_ic_j − g_ij − αχ̲_ij. ∎

**The vector field.** Put p = |P_z|, a = 5/7, b = 8/15 and

  Y = φ₁c + φ₂ ∗c + ψ ∗V, φ₁ = (4/3 + bp)/(1+p), φ₂ = P_z(bP_zz − a)/(1+p)², ψ = −bP_zp/(1+p).

Y is Lipschitz, so ∮div Y dA = 0. Insert (3), (4), (5). The terms of div Y without χ̲ add up to −4/3 exactly; all terms with V cancel. So with (1)

  8πG(E−J) − (4/3)A = ∮[½(N²+|V|²)θ̲ − 4/3 − div Y] dA = ∮⟨𝐌, χ̲⟩ dA.

For a unit vector n, with ' = ∂/∂P_z,

  𝐌(n,n) = ½(1+z²+|V|²) − P_z(zφ₁−φ₂) − (∗V·n)[φ₁ ∗c·n − φ₂ c·n + ψ' w·n] − (w·n)[φ₁' c·n + φ₂' ∗c·n].

(In two dimensions ⟨cof χ̲ u,v⟩ = χ̲(∗u,∗v).)

**𝐌 ≥ 0.** The reflection z → −z allows us to take P_z = p ≥ 0. Minimise over V, and write n = (n₁c + n₂ ∗c)/|c|. The minimum, times 2(1+p)³, is the quadratic form in (n₁,n₂) of the matrix M(z,p) with, for k = 4/3 − b = 4/5 and B = (1+z²)(1+p)³ − (8/3)pz(1+p)² − 2p²(1+p)(a+bz),

  M₁₁ = B − 2k(1−p)(1+p)²z − (1−p)p²(a+2bz)²,
  M₂₂ = B + 2(1−p²)(a(1−p) − 2bpz) − (1−p)(4/3+kp)²,
  M₁₂ = k(1−p)(1+p)² − (1−p²)z(a(1−p) − 2bpz) − (1−p)p(4/3+kp)(a+2bz).

M = M₀ + M₁z + M₂z² is quadratic in z. Let 𝒢 be the 4×4 matrix with blocks M₀, ½M₁ + S, ½M₁ − S, M₂, where S = (3/10)(0 1; −1 0). Then M = (1,z)𝒢(1,z)ᵀ, because S cancels. The four leading minors of 𝒢 are polynomials in p of degree 3, 6, 9 and 12. At p = 0 they are 1, 17/1575, 22/6125 and 38854/13505625, and they have no zero for 0 ≤ p ≤ 1 (Sturm sequences in exact rational arithmetic, `check_theory.py`). So 𝒢 > 0, hence M > 0 for all real z, and 𝐌 ≥ 0. Since χ̲ ≥ 0, ⟨𝐌,χ̲⟩ ≥ 0. ∎

The identity for 8πG(E−J) − (4/3)A was also checked pointwise against automatic differentiation of Y on random moving surfaces (`shells.py check`).

*Where the constants come from, and the limit of the method.* For φ₁, φ₂, ψ that are arbitrary functions of (z, P_z) the best constant is the solution of a convex problem. Numerically it is 1.3986 (`shell_multipliers.py` [not included]; the solver reports "almost solved", so the last digits are not certain) [N]. The two-parameter form above gives at most about 1.336. So this method proves (★) at best for s ≥ 1.05. The smallest ratio 8πG(E−J)/A that I found on actual shells is 1.4535, for infinitely long bars (Section 4 [not included]).

### Proof of (i), second bound

Repeat Section 2 for ∂_t instead of K, with ∂_t·P = 1. Let p be the length of the spatial part (P_x,P_y,P_z) and β = xP_x + yP_y + zP_z. Now N² = 1 + r², (1) reads 8πGE = ½∮(N²+|V|²)θ̲ dA, and

  |c|² = 1 − p², div c = −(1+p²) + βθ̲ + ⟨cof χ̲ c,V⟩, N²p² = 1 + β², 0 < p ≤ 1.

(The third relation is X·P = 0 and ∂_t·P = 1 in the (X⁻¹,X⁰) plane.) In the same plane P_t = β 𝕂P − p² 𝕂X, whose tangential part is βc − p²V. Differentiating 𝕂P along c then gives

  c·∇p² = 2p²(1−p²) − 2β χ̲(c,c).

Let κ = 2/(1+p). Since ∮div(κc) dA = 0,

  8πGE − 2A = ∮[½(N²+|V|²)θ̲ − 2 − div(κc)] dA.

With dκ/dp² = −1/(p(1+p)²), the terms without χ̲ are −2 + 2(1+p²)/(1+p) + 2p(1−p)/(1+p) = 0. The rest is ⟨S,χ̲⟩. In the orthonormal frame (c/|c|, ⊥), with γ = |c| and V = (V₁,V₂),

  S₁₁ = ½(N²+|V|²) − 2β/(p(1+p)), S₂₂ = ½(N²+|V|²) − κβ − κγV₁, S₁₂ = ½κγV₂.

Insert N² = (1+β²)/p², complete the squares in β and V₁, and put d = 1/(2p²) − 2/(1+p)² = (1−p)(1+3p)/(2p²(1+p)²) ≥ 0:

  S₁₁ ≥ d + ½(V₁²+V₂²), S₂₂ ≥ d + ½((V₁−κγ)²+V₂²).

By Cauchy–Schwarz (V₁²+V₂²)((V₁−κγ)²+V₂²) ≥ (κγV₂)², so S₁₁S₂₂ ≥ S₁₂² and S ≥ 0. Since χ̲ ≥ 0, ⟨S,χ̲⟩ ≥ 0. ∎

> **[Not included: `solution/null_shells.md` lines 151–364: the proofs of (ii)–(v), "Wrinkled shells: 1/6 is optimal", Section 4 (numerical minimisation of 𝒩) and Section 5 (what this does not show).]**

## References (opened)

- [WW] J. Wan, Y. Wang, "The Gibbons–Penrose inequality in Minkowski spacetime", https://arxiv.org/abs/2611.08609
- [BJ] I. Bengtsson, E. Jakobsson, "A Toy Penrose Inequality and its Proof", https://arxiv.org/abs/1608.06092
- [LG] L. L. de Lima, F. Girão, "An Alexandrov–Fenchel-type inequality in hyperbolic space with an application to a Penrose inequality", https://arxiv.org/abs/1209.0438
- [DEKL] J. Dolbeault, M. J. Esteban, M. Kowalczyk, M. Loss, "Sharp interpolation inequalities on the sphere: new methods and consequences", https://arxiv.org/abs/1210.1853
- [Loe] G. Loeper, "Regularity of optimal maps on the sphere: the quadratic cost and the reflector antenna", https://arxiv.org/abs/1301.6229
