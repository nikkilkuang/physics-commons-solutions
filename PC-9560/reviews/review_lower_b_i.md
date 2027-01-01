> **Header added for the submission.** AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. This file is a review written by one of them, the run's file. The container path of the run folder was removed in 4 place(s), so that the paths are relative to the run folder, which is this materials folder; nothing else was changed. It refers to the text as it was at the time of the report (section, line and equation numbers may have changed since), and it may name files of the run folder that are not in these materials (`plan.md`, `log.md`, `status.json`, `scratch/`, `sources/`). The session of the subagent is in `trace/subagents/` (see `reviews/README.md`).

---

# Referee report: the contact theorem and Theorem 4.1(i)

* Time stamp (`date -u`): Wed Dec 30 16:28:44 UTC 2026
* Reviewed version: `solution/solution.md`, 629 lines, 71774 bytes, sha256 `c2a40078f671e383032677ff5f760414241811808d598cc47fabe92567bc6ddc`
* Companion script: `solution/checks/check_contact.py`, sha256 `b00c6b5b0eef5ff02a394408851213408f40a79f59ca1c66684eaa39ac1d7920`
* Scope: Section 4.1 (definitions, Theorem 4.1(i)), Lemma 4.3(a),(c), Section 4.3 (Proposition 4.4, Steps 0-4), Section 4.4. Theorem 3.1 is taken as given. Not reviewed: Theorem 4.1(ii), Lemma 4.3(b), Section 4.5.
* "L463" means line 463 of `solution.md`.

## 0. Result in short

I tried to break this proof and did not succeed. There is no step that I could not follow.

* **Proposition 4.4 is proved** after three small repairs: a wrong theorem number in a citation, a threshold (1 should be 1/2), and one missing line on lower semicontinuity. No constant and no part of the strategy changes.
* **Theorem 4.1(i) is proved, given Theorem 3.1.**
* The most serious finding is not in the proof. Line 409, which tells the reader what remains open, is wrong: it leaves out several classes of exteriors that are not covered (finding 1).

## 1. Verdict for each item

| Item | Verdict |
|---|---|
| 1. Step 0 (hull) | correct |
| 2. Step 1 (surfaces T', (4.3)-(4.5)) | correct after a stated fix (finding 3) |
| 3. Step 2 (capillary theory, (4.6), (4.7)) | formulas and signs correct; citation and one justification need a fix (findings 2, 4) |
| 4. Step 3, (3a)-(3g) | correct |
| 5. Step 4, (4a)-(4d) | correct, apart from the threshold in (4b) (finding 3) |
| 6. Section 4.4 and Lemma 4.3(a),(c) | correct (for Lemma 4.3 see finding 5) |
| 7. Hidden assumptions | none that breaks the proof; line 409 is wrong about the scope (finding 1) |
| 8. Plausibility | plausible; every counterexample I tried violates a hypothesis |

### Item 1. Step 0: correct

* L449, "(4.1)  |∂E_0| ≤ |∂F| + C_1|N∖F|". Re-derived. The divergence theorem for Z on N∖F gives |S∖F| ≤ |∂F∩int N| + C_1|N∖F|, that is |∂N| ≤ |∂(N∩F)| + C_1|N∖F|. Add submodularity for N and F, and |∂E_0| ≤ |∂(N∪F)|, which holds because N∪F is admissible.
* L451, "[E2, Theorem A.1 and Remark A.3]". Both exist with these numbers. They say that boundaries with the C-almost minimizing property have a singular set of dimension ≤ n−7 (n = dimension of the surface, here 2, so there are no singular points), that this localizes, and that it holds in Riemannian manifolds. (They are stated for integer currents and (4.1) is for sets. That is enough, by decomposition into level sets.)
* L455, "(4.2)". Pushing T outwards and inwards gives 0 ≤ H_T ≤ C_1, hence W^{2,p}. D²u = 0 a.e. on {u = 0}, hence H_T = H_S a.e. on T∩S. Correct.
* L457-458 (separation, connectedness). H_1(X;Z_2) = 0 gives zero mod-2 intersection of V with every loop, so V is two-sided with exactly two complementary components. The conclusion that T, E_0 and X^+∖E_0 are connected is complete.

### Item 2. Step 1: correct after a stated fix

* L472, "is ≤ Cϵ^{1−2/p}ϵ^{−2/p}‖D²w‖_{L^p} → 0 uniformly". The bound is Cϵ^{1−4/p}, which tends to 0 exactly for p > 4, as assumed. Terms with derivatives of the ψ_i tend to 0 because Σψ_i = 1. So H_{T'} ≥ −σ² is available.
* L465, (4.3): A_0 ≤ A_σ + C_1|{−σ < d ≤ 0}|. Correct.
* L480, "t(Ω) ≤ s(Ω) + |𝒲| + δ_σ". Signs correct: E'∖Ω is admissible for A_σ and has boundary area |𝒲| + (|T'|−t) + s. Also δ_σ ≥ 0, because E' is admissible.
* L463, "X_σ has the properties (h1), (h3), (h2) with 3π in place of 3.5π": not justified for ℓ(∂D) just below 1. See finding 3.

### Item 3. Step 2: formulas correct, citation needs a fix

**Regularity.** L484, "arXiv:1402.0549, Theorem 1.2 and Corollary 1.4": these are the wrong theorems (finding 2). The right ones exist and apply. The constants are admissible because the only condition is |cosγ| < 1: here cosγ_T = ½, |cosγ_S| = ½−η in Step 3, and cosγ_S = λ < 1 in Step 4. In charts, take Φ(x,ν) = the g-area density and adhesion −cosγ·Φ(x,ν_H).

**Tangential contact** of W with ∂G is excluded by the same theorem: it states M∩∂H = ∂_{∂H}(∂E∩∂H), and every such point is a regular boundary point.

**(4.7), my derivation.** Let N be the normal of W out of Ω, n̄ the normal out of G, ν the outer conormal of W, and ν̄ the normal of ∂W in ∂G out of the trace of Ω. With the angle γ measured inside Ω:

    ν̄ = cosγ ν + sinγ N,   n̄ = sinγ ν − cosγ N,   cosθ = −⟨N,n̄⟩.

1. For every τ: 𝓕' = ∫Hφ + ∮(φ/sinθ)(cosθ − cosγ). At τ = 0, H = 0 and θ = γ, so 𝓕'' = −∫φ(Δφ + (|A|²+Ric(N,N))φ) − ∮φ ∂_τθ.
2. On ∂W the velocity is (φ/sinγ)ν̄. Differentiating cosθ gives ∂_τθ = −∂_νφ + qφ with q = II(ν̄,ν̄)/sinγ + cotγ A(ν,ν). This is Li's formula and L493.
3. Minimality gives II(t,t) = sinγ k_g + cosγ A(ν,ν), so k_g + q = H^{out}/sinγ.
4. For constant φ, the Gauss equation and Gauss-Bonnet give Q = φ²[2πχ − ½∫(R+|A|²) − ∮H^{out}/sinγ].

On S_σ, H^{out} = −H_{S_σ}; on T', H^{out} = +H_{T'}. This is (4.7) with exactly the stated signs. (4.6) is right: the contact line moves with speed φ/sinγ. Independent numerical tests are in Section 3.

### Item 4. Step 3: correct

* **(3a)** L500-502. Correct. In fact t ≥ (1−2η)s + 2|𝒲|.
* **(3b)** Correct. G(0) ≤ ½δ_σ follows from (3a) at η = 0.
* **(3c)** L507, "G(η_0) ≥ c_0 with c_0 > 0 independent of σ". Correct. F_{η_0} ≤ Cϱ^{5/2} − η_0|D_ϱ| in the limit, and |D_ϱ| ~ πϱ² wins. ϱ depends only on T, S near q and on η_0. The bound s ≥ s_0 follows from convexity.
* **(3d)** L511-516. Correct, also when V is closed or surrounds S_σ. Removing U_V creates no new boundary, keeps t, and does not increase s. The disjointness of different pockets is proved.
* **(3e)** L518-519. Correct. 12π = 37.70 > 37 and 1/(1+1/37+1/200) = 0.96897 ≥ 0.96. The case "D̂ is almost all of S_σ" is the one treated, and rightly so.
* **(3f)** L524. Correct.
  * Second term: 48√2/80 = 0.84853 ≤ 0.85.
  * Trace estimate for ℓ_T: ⟨Z_0,n⟩ ≥ √3/2 − 1/5 = 0.666 ≥ ½, and ζ vanishes near S_σ, so σ²ℓ_T ≤ Cσ|W_J|.
  * Sum: 3 + 0.85 + 0.1 ≤ 4. With τ = h/4 the gain is (1/4 − 2/16)x h² = xh²/8, so G'' ≥ x/4.
  * Second-order expansion: valid a.e. for a convex function; the constant in C|h|³ may depend on η, which is harmless.
* **(3g)** L534. Correct. 23/16 = 1.4375 > √0.95 = 0.9747, and η_1 = 24√A_0 ≤ 7.59·10⁻⁴ ≤ 1/800. A monotone function grows at least by the integral of its a.e. derivative, so jumps do no harm.
* **Order of constants.** X, E_0, q are fixed first, then ϱ, c_0, s_0, and only then σ → 0. All o(1) terms are uniform in η and Ω, and x ≥ ½√s_0 does not depend on σ. No circularity.

### Item 5. Step 4: correct

* **(4a)** L540. g(0.7) ≤ 0.71975A_0 + o(1) (0.725 is used); 0.725/0.7 = 1.0357 ≤ 1.036. The competitor Y∖Ω_* and its price are right. Continuity of g at λ = 1 is proved (L538), so (4.10) holds.
* **(4b)** L546, "Σ_iℓ_i² ≥ 3πs". Correct for nested curves, for several curves on one component, and for D = ∅, with the threshold fix of finding 3. The case that D is the large side is excluded by area > 10.
* **(4c)** L551-556. Correct. The speeds φ_i = ℓ_i/(q_i sinγ) give Q ≤ x and slope x, so −g'' ≥ x. χ ≤ 1 is used only for components with boundary. Numbers: sinγ ≥ 0.04471, q_i − 2π ≤ 0.01704 (0.11 is used), 3π·1.036 = 9.764 ≤ 25, 3π/(2π+0.11) = 1.47419 ≥ 1.47.
* **(4d)** L558. Correct; the integration is valid for a monotone s with jumps. ∫s ≤ 0.18018A_0, against ≥ 0.274A_0 from (4.10).
* **Slack.** The contradiction is robust: with only Σℓ_i² ≥ πs instead of 3πs one still gets 0.2505 < 0.274.

### Item 6. Section 4.4 and Lemma 4.3(a),(c): correct

* (h1), (h2): γ_r and H_S are part of the prescribed boundary data, so these hold uniformly in X. For ℓ ≤ 1 on the round sphere the smaller area is ≤ 0.0801 < 0.2, and 4π − 0.2 = 12.366 > 3.5π = 10.996.
* L567, "κ²A_0 ≤ c_ε²C_ε = 1/80". Correct. tr K scales by one factor r, so |tr K| ≤ c_ε r^{-3} becomes c_ε r^{-2}; then κ²A_0 ≤ c_ε²r^{-4}·C_εr⁴.
* All thresholds for r depend only on (g,K) near p and on ε.
* Lemma 4.3(a): [E1, Theorem 1.1] is quoted correctly, with the non-strict inequality on ∂_2Ω, a C² boundary, and a C^{2,α} result. It is applied correctly with U = X∖E_0, because H_T = 0 ≤ |tr_TK|.
* Lemma 4.3(c): correct.

### Item 7. Hidden assumptions: none that breaks the proof

* *Orientability:* H_1(X;Z_2) = 0 implies it. *Euler characteristic:* walls in W_J have at least two boundary curves, so χ ≤ 0; all other components get speed 0 in Step 3. *Null sets and traces:* harmless.
* *Interior:* T ⊂ {d ≥ 0} is compact and T∩S = ∅, so T ⊂ int X.
* *Is 𝒜_r(c) honest?* Yes: the conditions are explicit and not circular, and all maximal exteriors with H_1(X;Z_2) = 0 are included. But c_ε is tiny (finding 8), and line 409 misreports what is left out (finding 1).

### Item 8. Plausibility: attempted counterexamples

* **S has a balloon behind a neck.** Contact with small H_S√A_0 really occurs, even with R = 0 (table in Section 3). It violates (h2), which the proof uses exactly in (3e) and (4.11). So in these local models (h2) cannot be dropped, and the proof uses it where it should.
* **Large H_S, S intrinsically flat.** Here (h2) holds, and contact occurs at H_S√A_0 = 24. Ring-shaped bubbles or a second hole nearby do not lower this value (24.1 to 27.0). (h1) and (h5) force H_S√A_0 < 10⁻⁴.
* **T with a long thin tentacle reaching S.** Cutting it off saves area, which contradicts (4.5).
* **Strongly negative R.** Contact should then be possible, so some bound on κ²A_0 should be needed. This is a heuristic; I did not compute an example.
* **Handles, H_1(X;Z_2) ≠ 0.** The pocket argument (3d) fails. I know neither a proof nor a counterexample. A possible way to remove (h3) when K = 0: PC-6431 reduces b_1 > 0 to b_1 = 0 by cutting along minimal spheres (its README, line 19). I did not check whether that carries over.

## 2. Findings, ordered by severity

None of them breaks the proof.

**1. Line 409 misstates what is not covered. (Wrong statement about the result.)**
"What is not covered: exteriors with |tr K| ≫ r^{-3} somewhere whose metric also has curvature ≫ r^{-6} within distance r³ of S_r (4.6)."
An exterior is uncovered if it is in neither class. So the sentence omits, among exteriors outside ℬ_r(Λ):
   * those with H_1(X;Z_2) ≠ 0, even if K = 0;
   * those with |tr K| merely above c_ε r^{-3}, where c_ε is tiny (about 10⁻¹³/m_* for ε = 0.1).

   It also omits two ways to be outside ℬ_r(Λ): no normal collar of width r³/Λ, and a large ∇Rm. Section 4.6, item 1 (L620) is right about all of this except ∇Rm, which it omits too.
   *Why it matters:* the problem statement puts no condition on topology or on tr K, so Theorem 4.1 does not determine the limit for rule (b).
   *Fix:* replace L409 by the wording of L620, and add the ∇Rm condition in both places.

**2. Wrong theorems cited for capillary regularity (L484).**
Theorem 1.2 of arXiv:1402.0549 is about the problem inf{F(E) : |E| = m}, with a volume constraint, in a bounded container in Rⁿ. Corollary 1.4 is the same for the Euclidean integrand |ν| only, and it is the statement with "no singular points for n = 3". The proof has no volume constraint and needs a local statement that can be used in charts of a Riemannian manifold.
   *Fix:* cite Theorem 1.10 of 1402.0549 (local almost-minimizers of (Φ,σ) in a half-space, no volume constraint; the paper says after it that it applies in Riemannian manifolds), Lemma 6.1 there (removes σ), and Theorem 1.5 of arXiv:1407.4834 (singular set of H^{n−3}-measure 0, hence empty for n = 3).

**3. (h2) is used on S_σ slightly outside its range (L463, L548).**
A curve on S_σ of length ≤ 1 can correspond to a curve on S of length slightly above 1, where (h2) says nothing.
   *Fix:* claim (h2) on S_σ only for ℓ(∂D) ≤ ½, and in (4b) replace "If some L_j > 1" by "If some L_j > ½". Then Σℓ_i² ≥ ¼, still far above 3π·1.036·10⁻⁹. (3e) needs only ℓ_J < ½√s, which is far below ½.

**4. Lower semicontinuity is asserted, not shown (L483, "because |cosγ| < 1").**
   *Fix, one line:* let Z be smooth with |Z| ≤ 1 and Z = outward normal on the wall. Then |𝒲| − cosγ·s = ∫_𝒲(1 + cosγ⟨Z,ν⟩) − cosγ∫_Ω div Z. The first integrand is convex in ν and ≥ 1−|cosγ| > 0, so Reshetnyak's theorem applies; the second term is continuous in L¹. S_σ and T' have positive distance, so both walls can be treated at once.

**5. Lemma 4.3 does not assume orientability (L415), but [E1] does.**
[E1] works with "a complete oriented Riemannian manifold". For part (i) this is harmless, because (h3) implies orientability. For part (ii), where any topology is allowed, it needs a sentence. I expect that orientation is not really used, since all surfaces are boundaries, but I did not check this in [E1]. The referee of Section 4.5 should.

**6. The companion script is oversold (L560, "The numerical constants are verified in exact arithmetic").**
The script does not check 24√A_0 ≤ 1/800, sinγ ≥ 0.044, q_i ≤ 2π+0.11, 3π·1.036·10⁻⁹ < 1, or any number of Section 4.4. Its test of (4.7) is in flat space only, so the R-term is never tested. Its labels "Step 1/2" mean Steps 3/4.
   *Fix:* my `t1` and `t4` close these holes and may be used.

**7. Units (L383).** "area ≤ C_ε r⁴" is in rescaled units, while Section 4.1 switches to original units, where it is C_ε r⁶. Say so.

**8. State the size of c_ε.** For ε = 0.1 and J = 0, line 376 gives C_ε ≈ 8.8·10²³ m_*², so c_ε ≈ 1.2·10⁻¹³/m_*. The reader should see this next to the definition. (Using |K|² ≥ (tr K)²/3 would improve c_ε by a factor √(3/2).)

**9. Small points.**
   * (h1): the assumption H_S > 0 is not needed; the proof uses only H_T ≥ 0, which follows from minimality.
   * L534: say that η_* is a point of differentiability of G.
   * L409: "(4.6)" reads as equation (4.6); write "Section 4.6".
   * A_0 denotes a constant in Section 3 (L322, used in C_ε at L376) and the least area in Section 4 (L444). Rename one.

## 3. What I verified independently

**By hand:** (4.1)-(4.12), including the derivation of (4.7) above, and every constant.

**In the stored TeX sources:** the statements quoted from arXiv:0805.4454, 0711.4139, 1402.0549, 1407.4834 and 1710.08067. Theorem numbers were counted from the TeX counters, not compared with the PDFs. The two claims about earlier work also hold: PC-9558 lists the touching hull as still open, and PC-6431 treats round S with H < 2.

**By computer.** My scripts are in `reviews/lower_b_checks_i/`. None uses the author's code. The author's script also runs and reports ALL PASS.

| Script | What it tests | Result |
|---|---|---|
| `t1_second_variation_curved.py` | (4.6), (4.7) in curved metrics: 4 annuli (∫R from −17.8 to +18.5) and 2 discs | numerical 𝓕'' and formula agree to 7 digits, e.g. −8.8946287 / −8.8946287, 2.6473168 / 2.6473169, 3.4638311 / 3.4638311, −1.6943664 / −1.6943664; ds/dτ = ℓ/sinγ to 6 decimals |
| `t9_nonaxisymmetric.py` | (4.7) without symmetry: flat W, arbitrary curves, curved walls | 3 discs and 2 annuli agree to about 1e-8, e.g. −3.55674916 / −3.55674916 |
| `t4_constants.py` | every constant of Sections 4.3 and 4.4, interval arithmetic | all hold; values quoted above |
| `t2_growth_step3.py` | (3f) along families of walls at a contact point, flat and conformal metric | G'/s = 1.00000; G''/(x²/Q) = 1.06 to 1.08 (≥ 1 needed); G''/x = 0.67 to 0.92 (≥ ¼); d√s/dη = 1.27 to 1.77 (≥ 1/16) |
| `t3_step4_drops.py` | Step 4 for capillary drops in a scalar-flat metric, 4 geometries | −s'/(x²/Q) ≥ 1.388, 1.471, 1.643, 2.518 (≥ 1 needed) |
| `t8_growth_real_hull.py` | Step 3 on actual hulls that touch S (4 metrics, η = 0.01 to 0.4) | (4.5) holds; G'/s = 1.000000; G''/(x²/Q) = 1.015 to 1.082 (≥ 1 needed). For c = 0.9 only η ≤ 0.1 could be tested: for η ≥ 0.2 there is no annular wall below the equator of T |
| `t5_contact_search.py`, `t6_contact_flat_S.py`, `t7_hull_check.py` | search for contact | next table; `t6`: H_S√A_0 = 24.06 to 27.01; `t7`: the touching T has least area among the competitors tried |

**Contact in scalar-flat metrics** (`t5`): ψ⁴δ on {z > 0} with S = {z = 0}, ψ = 1 + 1/(2|x−p|) + c/(2|x−p'|), and p, p' at heights ±h. As h decreases, the hull T around p first touches S at h = h*. The last column is max 3.5π|D|/ℓ(∂D)²; (h2) requires it to be ≤ 1, and a flat disc has 0.875.

| c | h* | A_0 | max H_S·√A_0 | (h2) ratio |
|---|---|---|---|---|
| −1 | 0.927793 | 26.813 | 24.062 | 0.875 |
| 0 | 0.500000 | 50.265 | 7.0898 | 1.507 |
| 0.4 | 0.315733 | 87.125 | 3.3747 | 2.388 |
| 0.8 | 0.115384 | 375.079 | 0.8538 | 8.309 |
| 0.95 | 0.030926 | 3783.905 | 0.1869 | 70.489 |
| 0.99 | 0.006337 | 80635.459 | 0.0358 | 1420.197 |

In this family H_S√A_0 becomes small only when (h2) fails badly. This is consistent with Proposition 4.4.

**Limits of these checks.**
* I did not re-prove the quoted regularity theory; I checked that the theorems say what is needed.
* The contact examples are local models: S is a plane, and everything is axisymmetric. In `t5`-`t8` the hull property was tested only against axisymmetric competitors.
* `t9` has no symmetry but a flat W; I have no test with a curved W and no symmetry.
* Every script ran in under a minute. Final runs used one core per script, at most four at once. Before I pinned the thread count, two sub-second runs (`t9` and the author's script) used roughly 7 to 11 cores, above the limit of 4 that I was given.

## 4. Overall verdict

* **Is Proposition 4.4 proved? Yes**, once findings 2, 3 and 4 are repaired. The repairs are given above and take a few lines. The proof relies on published regularity theory for almost-minimizers and capillary surfaces.
* **Is Theorem 4.1(i) proved, given Theorem 3.1? Yes**, for X ∈ 𝒜_r(c_ε): rule (b), H_1(X;Z_2) = 0 and |tr K| ≤ c_ε r^{-3}.
* **What it does not show.** It does not settle rule (b) in general. Exteriors with handles, or with |tr K| above c_ε r^{-3}, are outside part (i). Line 409 must say this correctly before the text is submitted.
* **Why the argument works where earlier attempts stalled.** The walls join S to T', so χ ≤ 0 and no term 2π enters. That removes the logarithm that stopped earlier capillary attempts at exponentially small contact scales (`sources/gh/pc6431/log.md`, line 29).
