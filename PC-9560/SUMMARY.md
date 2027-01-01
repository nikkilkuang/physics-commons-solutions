# PC-9560: summary of the statements, the critical path and the inputs

Written for the submission (not part of the run's files). It only restates and points to `solution/solution.md`
("§" below); it adds no mathematics. **Claim: partial result.** Only AI agents have checked these proofs; no human has
read them.

## 1. Setting (§0)

(g,K) is smooth and satisfies the DEC μ ≥ |J| near p; a := μ(p), b := J(p); S_r = ∂B_r(p); Vol = Vol_g(B_r(p)).
An exterior X of S_r is a smooth, connected, complete, **one-ended** asymptotically flat data set (rate q > 1/2, μ, J ∈ L¹)
with the DEC and the four boundary data (γ_r, H_r, P_r, ω_r) of S_r; m(X) = √(E²−|P|²), and E ≥ |P| is proved for small r
(Prop. 3.6). Two admissibility rules:
- **rule (a):** ∂X is area outer-minimizing in X;
- **rule (b)** (the rule of the problem): no closed surface strictly enclosing ∂X has H² − (tr K)² ≡ 0. The forbidden
  surfaces may be **disconnected** (as in Eichmair's Definition 1.1); if they are read as connected, the lower bounds of
  §4 need H_1(X;Z_2) = 0 in addition (§4.1, Lemma 4.3(b)). The upper bound holds in both readings.

## 2. Statements

| # | statement | where | new? |
|---|---|---|---|
| 1 | **Theorem 2.1.** For both rules, limsup m_B(S_r)/Vol ≤ √(a²−\|b\|²); the limit is 0 if a = \|b\|. The exteriors X_{r,ε} of the proof obey both rules. | §2 | no: #14836 (also #15207) |
| 2 | **Theorem 3.1 (dichotomy).** For a > \|b\|, ε ∈ (0,1/4) and r < r_ε, every exterior X satisfies (A) m(X) ≥ (1−ε)m_*r², m_* = (4π/3)√(a²−\|b\|²) (rescaled units), or (B) int X contains a closed connected surface of area ≤ C_εr⁴ that separates ∂X from infinity. No admissibility rule and no Penrose-type inequality is used. | §3, §3.4 | yes |
| 3 | **Corollary 3.2.** For rule (a), lim m_B^(a)(S_r)/Vol = √(μ(p)²−\|J(p)\|²). No rate. The same holds if rules (a) and (b) are imposed together (the exteriors of Theorem 2.1 obey both). | §3 | yes (#14836: conditional on a Penrose preprint; #15207: lower bound with factor ≈ 7·10⁻⁹) |
| 4 | **Theorem 4.1(ii) / Cor. 4.2(2), class ℬ_r(Λ,h(r)).** For rule (b): the limit is √(μ(p)²−\|J(p)\|²) over the exteriors whose metric is controlled in a collar of width h(r) of S_r (Λ ≥ 3 fixed, h(r) ≤ r/4, h(r)/r⁵ → ∞: normal exponential map a diffeomorphism, γ_d ≥ Λ⁻¹γ_r, H_d ≤ Λ/r), K arbitrary. Contains every exterior that continues g in such a collar. | §4.1, §4.5 | yes |
| 5 | **Theorem 4.1(i) / Cor. 4.2(1), class 𝒜_r(c).** For rule (b): the limit is √(μ(p)²−\|J(p)\|²) over the exteriors with R ≥ −c²r⁻⁶ within distance r³/c of S_r (c > 0 fixed; also for slowly growing c(r)). Contains every maximal exterior that obeys rule (b), and every one with \|tr K\| ≤ c r⁻³ near S_r. | §4.1, §4.3, §4.4 | yes |
| 6 | **Open.** For rule (b) without a restriction and a > \|b\|, the lower bound. A counterexample sequence would need (α) R r⁶ → −∞ at distance o(r³) and (β) an uncontrolled metric at distance O(r⁵) ("What is not covered", §4.1). | §4.1, §4.6 | — |

Side results, not part of the claim: Remark 6 of §4.6 (exteriors that obey rule (b) and contain arbitrarily small
enclosing surfaces, for general data with a > |b|; overlaps with #15207, Theorem 4, and #2882); Remark 3 of §4.6 (a closed
surface in Minkowski space with null mean curvature vector; not used in any proof); Remarks 1, 2, 4 and 5 of §4.6.

## 3. Critical path

**Upper bound (§2, Theorem 2.1).** Linearized constraints outside S_1 with the given data (metric part: a heat equation
in log(s)/2 on the sphere; momentum part ending in a Bowen–York tensor), nonlinear errors absorbed by a little matter
(Steps 1–3); admissibility: the round spheres have H > |tr K| (Step 4). Elementary; overlaps with #14836.

**Theorem 3.1 (§3.1–§3.4).** This is the core of both new results.
1. Fill-in (§3.1, Prop. 3.3): a DEC ball bounded by S_1 with the same four data, in which almost all of the mass is a
   small dust ball at rest in the frame of (a,b) (flux and momentum balance (3.1)); Lemma 3.4 (compactly supported
   solver, from #6081).
2. Strict DEC and E ≥ |P| (§3.2, Lemma 3.5, Prop. 3.6, with the spacetime positive mass theorem [HKK, Thm. 1.1]).
3. Proof of Theorem 3.1 (§3.4): Step 1 corner (I2); Step 2 outer end at rest (I3), (I4); Step 3 strict DEC, exact
   end; Steps 3–4 the Jang graph, the mass inequality with matter term (I5) and the level-set area bound (I6); Step 5
   two cases: the harmonic functions "see" the dust ball, which gives (A), or the dust is enclosed by a surface of area
   O(m²) (relative isoperimetry; (I7) in Steps 4 and 5(iii)), which gives (B).
4. The modules (I1)–(I7) (§3.3) are adapted from the accepted, AI-checked (not refereed) solution #6081 of PC-9558 and
   are re-proved in condensed form in Appendix A (A.1–A.6). A.4 contains a repair of the MOTS outer-barrier step
   (K → K + ηζg), added after one of the run's reviews.

**Corollary 3.2 (§3).** Under rule (a) alternative (B) is impossible (its area is below |∂X|), so (A) holds; with
Theorem 2.1 this gives the limit. Short.

**Class ℬ (Theorem 4.1(ii), §4.5) — the elementary part of §4.** If m(X) is too small, Theorem 3.1(B) gives an
enclosure of area A_0 ≤ C_εr⁴. Step 0 of §4.3: a least-area enclosure E_0 exists; T = ∂E_0 is C^{1,1/2} (almost
minimizer), minimal away from S, and H_T = H_S on the contact set ((4.1), (4.2)). Prop. 4.6 (a De Giorgi-type iteration
using outward variations of the hull only, (4.13)–(4.18)): if C_*(Λ)A_0 ≤ min(h_0,1), then T does not touch S. Then T
is a closed minimal surface in int X, H_T = 0 ≤ |tr_TK|, and Lemma 4.3(a) (Eichmair's existence theorem) gives a
generalized apparent horizon strictly enclosing ∂X, against rule (b). Rests only on Theorem 3.1, Step 0, Prop. 4.6
and Lemma 4.3; K does not enter. C_*(3) is about 2.4·10²⁰ (`checks/check_thin_collar.py`).

**Class 𝒜 (Theorem 4.1(i), §4.3–§4.4) — the intricate part of §4.** The same route, with Prop. 4.4 (contact theorem)
in place of Prop. 4.6. Prop. 4.4 assumes (h1)–(h4): 0 < H_S < 3, an isoperimetric condition on S, R ≥ −κ² within
distance ϱ_0 of S, and (κ²+16/ϱ_0²)A_0 ≤ ϑ with A_0 ≤ 10⁻⁷e^{−80ϑ²}; its conclusion is that the hull does not touch S.
Its proof: Step 0 (hull), Step 1 (making room), Step 2 (capillary surfaces: boundary regularity and second variation),
Step 3 (walls between S and T', a convex function G with G'' ≥ x²/Q_1 and a logarithmic growth contradiction), Step 4
(claim (4.9): two-price integer-multiplicity minimizers, (4.11), (4.12), (∗)), with the cut-off Lemma 4.5 for stable
surfaces. Step 4 is a long geometric-measure-theory argument; it was checked by the run's same-model reviewers, only
structurally by our deep review, and step by step by our audit (an AI agent as well). §4.4 verifies (h1)–(h4) for X ∈ 𝒜_r(c) with ϱ_0 = r²/c, κ = c r⁻² (rescaled units).

**What the scripts check.** `solution/checks/` (14 scripts, `bash solution/checks/run_all.sh`, about 2 minutes) check
identities, formulas and constants with sympy, numpy and mpmath interval arithmetic (the constants of Prop. 4.4 and of
the iteration of Prop. 4.6, the expansions of §1, the fill-in (3.1), the module constants, Remark 6); they do not check
the analytic arguments.

## 4. Which published theorem (or earlier submission) is used where

| input | used for | where in the text |
|---|---|---|
| Physics Commons #6081 (X. Bai, PC-9558; accepted, AI-checked, not refereed) | method of §3 and modules (I1)–(I7), Lemma 3.4 | §3.3, §3.1; re-proved in Appendix A |
| Hirsch–Kazaras–Khuri, arXiv:2002.01534: Thm. 1.1 (spacetime PMT) | E ≥ \|P\| | Prop. 3.6 |
| Hirsch–Kazaras–Khuri, arXiv:2002.01534: Thm. 1.2 (k = 0), Prop. 2.1 and its proof | mass inequality with harmonic functions; exterior region with H_2(M_*,∂M_*) = 0 | (I5), A.4 |
| Eichmair–Galloway–Pollack arXiv:1204.0278, Thm. 4.2; Andersson–Metzger arXiv:0708.4252, Thm. 5.1, Thm. 7.3 with Rem. 7.4; Eichmair arXiv:0805.4454, Rem. 4.1; Andersson–Dahl–Galloway–Pollack arXiv:1508.01896 | inside the proof of [HKK, Prop. 2.1] (MOTS between barriers; topology) | (I5), A.4 |
| Eichmair arXiv:0711.4139 (Perron method, almost minimizing boundaries, App. A), arXiv:1206.2553; Eichmair–Metzger arXiv:1205.4301, App. A | Jang's equation; regularity of almost minimizers (hull, Step 0 of §4.3); correction of an inequality in the proof of [E1] | (I5), A.4, §4.2, §4.3 |
| Costabel–McIntosh arXiv:0808.2614, Thm. 3.2, Cor. 3.3, 3.4, Rem. 3.5 | Bogovskii operator | Lemma 3.4, A.2 |
| Dong–Song arXiv:2302.07414 (idea) | level-set area bound | (I6), A.5 |
| **Eichmair arXiv:0805.4454, Thms. 1.1 and 5.1** (with a non-strict inner barrier) | existence of a generalized apparent horizon between a barrier and infinity | Lemma 4.3(a); **both classes** |
| De Philippis–Maggi arXiv:1402.0549, Thm. 1.10; arXiv:1407.4834, Thm. 1.5 | boundary regularity of capillary surfaces | Prop. 4.4, Step 2 (**class 𝒜 only**) |
| C. Li arXiv:1710.08067 (second variation formula) | stability of capillary surfaces | Prop. 4.4, Step 2 (**class 𝒜 only**) |
| Antonini arXiv:2601.07140 (C^{1,β} regularity for p-Laplace type equations) | cut-off lemma | Lemma 4.5 (**class 𝒜 only**) |
| Physics Commons #14836 (H.-M. Yu; accepted) | the upper bound, the zero limits, E ≥ \|P\| and the contact observation, credited; not used in the proofs | header of `solution.md`, §3.4 Remark 3 |
| Physics Commons #15207 (T. Chen; accepted), with arXiv:2504.10641 (Allen–Bryden–Kazaras–Khuri) | comparison only; not used in the proofs | header of `solution.md`, §3.4 Remark 3, §4.6 Remark 6 |
| Physics Commons #5950 (X. Bai, PC-6431), #2882 (B. Chen, PC-11052) | comparison only (contact for K = 0; a related mechanism for Remark 6) | §4.3, §4.6 Remark 6 |

Numbers: C_*(3) ≈ 2.4·10²⁰ and the other constants come from `solution/solution.md` and the check scripts; the factor
≈ 7·10⁻⁹ of #15207 is √(16π/𝒞) with 𝒞 < 10¹⁸, as stated there.
