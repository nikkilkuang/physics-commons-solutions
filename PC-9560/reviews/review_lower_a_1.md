> **Header added for the submission.** AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. This file is a review written by one of them, the run's file. The container path of the run folder was removed in 6 place(s), so that the paths are relative to the run folder, which is this materials folder; nothing else was changed. It refers to the text as it was at the time of the report (section, line and equation numbers may have changed since), and it may name files of the run folder that are not in these materials (`plan.md`, `log.md`, `status.json`, `scratch/`, `sources/`). The session of the subagent is in `trace/subagents/` (see `reviews/README.md`).

---

# Referee report 1 on Section 3, "Lower bound for rule (a)"

Text reviewed: `solution/parts/03_lower_a.md` (26118 bytes, 2026-12-30 12:33, sha256 `b3fc20c5...`). Line numbers `l.` refer to this file.
Section 3 of the merged `solution/solution.md` (13:20) is identical; add 149 to the line numbers there.
[B] is `sources/gh/pc9558/proof.md`, [HKK] is Hirsch-Kazaras-Khuri, arXiv:2002.01534.

## 1. Verdict

**Correct after minor fixes. I looked for a gap and did not find one.**

This verdict is relative to two things that the text itself names as inputs: the modules (I1)-(I7) taken from [B], and the published theorems behind them.
I worked through the proofs of all seven modules, re-derived their main computations, and find them convincing. But as far as I can see no human has refereed [B] (finding 1), and the
Jang-equation theorems of Eichmair were not available to me (Section 5).

None of the findings below changes a constant, a hypothesis or a conclusion of Theorem 3.1, Corollary 3.2, Propositions 3.3 and 3.6, or Lemmas 3.4 and 3.5.

## 2. Findings, by severity

### Should be fixed before submission

**1. The status of [B] is described too favourably (l.1, l.19, l.22-23, l.132).**
The heading says "unconditional", and [B] is called "accepted". The acceptance comment in issue #6081 (2026-12-24T08:50:51Z) reads: "accepted for PC-9558 with the status AI-checked".
The AI tool listed in the issue is Gemini. The text says "not refereed by a journal", but not that the check was done by an AI.
Everything in 3.4 rests on (I1)-(I7), so the reader has to know this. (The label "partial result" of [B] concerns its no-horizon rule, not the parts used here.)
*Fix:* (a) write "accepted with the status AI-checked"; (b) cite the pinned version,
https://github.com/wwwbxy123/physics-commons-solutions/tree/38639f5d5bebcfd1addcda90af5788a62f5844fe/pc-9558 which is the version linked in the issue (the local copy of `proof.md` that I read has sha256 `fc0fb10c6badc74a...`);
(c) reproduce the proofs of the modules in an appendix, at least of (I5) and (I6), which carry the main step; (d) l.22, "I have read their proofs in full", is not evidence for a reader.
Replace it by the lemma numbers and the appendix. The modules are also not used "verbatim": they are shortened and renormalised.

**2. (I5) uses the proof of [HKK, Prop. 2.1], not only its statement (l.146, l.153).**
The parenthesis on l.153 admits this but does not say what is taken from the proof. The statement gives only: one end isometric to the given one, orientable, H_2(M_ext,∂M_ext) = 0, boundary made of MOTS and MITS.
Step 4 needs more: a proper map π: M_* → M̃ that is a finite-to-one local isometry in the interior (used for ∂Z ⊂ π(∂W), for lifting geodesics and for (3.9)) and that respects the chart Y on the end (used for the compactness of Z).
The proof of (I5) in [B] also uses that the boundary components are spheres.
I read the proof in the source. It only cuts along MOTS/MITS and passes to two-fold covers, and under strict DEC no approximating sequence is needed, so these facts do follow.
*Fix:* one sentence in (I5) that lists the extra facts and says where in that proof they come from.

**3. (I4) is quoted without its domain, and Step 2 does not mention the resulting conditions (l.142-143, l.178-179).**
[B, Lemma 4.1] states the vacuum property of the bent slice and the bound ≥ ¾(1−|v'|)|dX|² on {|X| ≥ 10m_0} only. Step 2 therefore needs 2γ_2Λ ≥ 10m_2 and 0.9Λ ≥ 10m_2, which are not in the list of conditions on Λ.
This is harmless: m_2 < 1 in mass units and Λ ≥ (40/3)A_2^{3/2} already imply both.
*Fix:* add the domain to (I4), and "(then also 0.9Λ ≥ 10m_2, since m_2 < 1)" to Step 2.

### Minor: one clause each

**4. Step 4, "for small t" (l.194).** Lifting geodesics needs t < dist_{g_*}(∂W,∂M_*). This distance is positive because ∂W is a compact subset of U_0 ⊂ int M_*; say so.
Also mention the case ∂W = ∅: then W = M_*, π is a covering, Z = Z_0 = ∅, and Case 1 applies.

**5. The chart in (3.7) (l.121-122, l.178).** u_η tends to (1+ηw|_{∂X})^{-1}, not to 1. So the decay and the formula for (E_η,P_η) refer to the rescaled chart (1+ηw|_{∂X})^{-2}y, and "the end chart y of X_η" in Step 2 must be this one. The factor (1+ηw|_{∂X})^{-2} in the formula is correct.

**6. Lemma 3.5 (l.110-113).** |y| exists only in the end, so "{|y| < L}" should be "the complement of {|y| ≥ L}". The limit of the w_L exists because w_L increases with L (comparison); only boundedness is mentioned.

**7. Prop. 3.6 (l.126-127).** The constant c from (I1), and hence the modified ball, depends on η and on X. This is allowed, because the threshold for r uses only H_r > 0 and the DEC on B_r(p). Since uniformity in X is the point of the whole section, say it explicitly.

**8. What the check script covers (l.88).** `check_fillin.py` never constructs the correction (h',k') of Lemma 3.4, so (3.5) is supported there only through the vanishing moments. My script `c4` builds (h',k') and tests the exact nonlinear constraints in the gluing zone (Section 4). You may copy or cite it.

**9. One end (l.8).** "Any topology" can be misread as including several ends. One-endedness is part of the definition of 𝒳_r and it is used: Z is compact in Step 4, and there is a single unbounded component in Step 5(iv). Add "(one-ended by definition)".

**10. Remark 1 (l.223).** Not only C_ε but also r_ε is extreme. By (3.8), 1/(m_*r²) ≥ 4V_0, and V_0 is about 10^31 C_iso^{3/2} even for ε close to 1/4 and v = 0. The theorem is purely asymptotic; say so, so that nobody tries to test it at moderate r.

### Cosmetic

**11. Symbols with two meanings.** γ: Lorentz factor, and induced metric in (I1), (I2), Step 1. D: the region in (F3), and the operator D(k). R: ball radius and scalar curvature, side by side in 3.4. S: the sphere, and the index in g_S, K_S. U: the potential, and an open set in (I1). c and η occur in several roles. The first two are the ones that made me stop.

## 3. What I checked, following the points of the brief

**Prop. 3.3 (fill-in).** I re-derived every formula: signs and factors of u, B, C, k''; the Einstein tensor 8πr²ρ dT²; 16πμ = 2G(n,n) and 8πJ = +G(n,·) with K = 𝐠(𝐃n,·); (3.1)-(3.5); |∇τ| ≤ (1+|v|)/2; the parity argument;
all fluxes; ∫F_1 = ½v∫F_0; the smooth fit at s = 0.55, 0.59, 0.66, 0.7 and 1−λ/2; (F2); (F3) from R dV = 16πr²ρψ dX; and m_1 → m_* as λ,κ → 0. All correct. The thresholds for r depend only on (g,K) near p and on ε.

**Lemmas 3.4, 3.5, formulas (3.6), (3.7), Prop. 3.6.** The algebra and the moment transport in Lemma 3.4 are correct. In Lemma 3.5 the barrier (3/16 > 1/8, and 2+2q_1 ≥ 11/4), the bound for w_L, the Hopf argument, the strict inequality from ρ_2 − |K|²/(4Θ) > 0, and the integrability are correct.
(3.6), (3.7) and Prop. 3.6 are correct, also for non-orientable X.

**Modules (I1)-(I7).** I compared them with [B] Lemma 5.1(2), Lemma 5.2, Prop. 3.3 (Mode B), Lemma 4.1, Prop. 6.1, Prop. 7.1 and Lemma 8.1. They are quoted correctly, including the change of normalisation, except for finding 3. The hypotheses hold at each application:
- (I2) in Step 1: strict DEC on both sides, equal (γ,P,ω), and H_- = H_r > H_η. No sign of H_± is required.
- (I3) in Step 2: E_2 > E_η with equal momenta, rate q_1 ∈ (½,¾]. In Step 3: energy < m_3 and both momenta zero.
- (I5) in Step 4: K'' = 0 for |Y| ≥ 7R_3/10, mean-convex spheres, strict DEC everywhere.
- (I6): t_0 ≤ 1/5120 < 1/80.

*Hidden dependence on r or X.* None. The constant in (I6) is universal: I re-derived ∫|∇̄F|² ≤ 24000πt m_3 and Area ≤ 162√3 (24000π)² t^{-2}m_3² ≈ 1.6·10^12 t^{-2}m_3². The threshold for Λ in (I3) depends on the two ends, hence on X. It only affects the choice of Λ and R_3, never C_ε or r_ε. The number η_m = πε/2 in (I5) depends on ε only.

**Section 3.4.** Order of constants: t_0, A_0, c_1, V_0 and r_ε come first; then X; then η, v_2, A_2, Λ, η', R_3; then t_1, ϱ_1, ϱ_2, R', s_1. No later constant enters C_ε or r_ε. I checked:
- (a): m_3 < 1−5ε/8. (b): the factors are 0.81, 0.675(1−|v|), 1.331 and 1.21. (c).
- Step 4: Z is compact, ∂Z ⊂ π(∂W), the tube volume is ≤ (5/2)tA_0, and multiplicity ≥ 1 is all that (3.9) needs.
- Case 1: the bound equals 1 − 11ε/32 + 9ε²/256 − ε³/1024 > 1−5ε/8.
- Case 2(i)-(iv): the divergence-theorem estimates, the Fubini interval of length 3Λ/20, 3V_0/R' ≤ 0.84, B_1, the topology of N_1 and the tubes. The surface lies in int X.
- Scaling back: C_ε = (12B_1+1)m_*², as stated.

**Corollary 3.2.** Correct, including a = |b| (Theorem 2.1 and m(X) ≥ 0) and a = 0. A connected closed surface that separates ∂X from infinity bounds a compact region together with ∂X, so the comparison with |∂X| is legitimate for the usual definition of outer-minimizing.

**Coverage.** Theorem 3.1 covers the whole class of `01_setup.md`: every q > ½ (through q_1 = min(q,¾)), every topology, orientable or not, no assumption on horizons.

**Citations.** The descriptions of Dong-Song (area ≤ C(m/t²)²) and of #14836 (conditional on a Penrose-inequality preprint) agree with the local copies.

### Are the proofs in [B] convincing?

Yes, at each of the key steps.
- *Lemma 5.2 (corner).* The estimate λ(1−λ) ≤ φ controls all quadratic errors by σφ_σ, against the gain 2(H_-−H_+)φ_σ. J has no delta term because P and ω are continuous across Σ.
- *Prop. 6.1 (Jang graph).* I re-derived the outer barrier (Q'/Q ≥ 3/(20ρ)), the sign conventions of the boundary barriers, H_2 = 0 for the capped graphs, the barrier for u^i, the uniform energy decay along the ends, the sum-of-squares identity, and the limit by Fatou.
  [HKK, Theorem 1.2] assumes no energy condition, so its use with k = 0 and scalar curvature of either sign is legitimate. The proof relies on Eichmair's existence and regularity theory as a black box.
- *Prop. 7.1 (level sets).* Complete and elementary; every constant checked.

I found nothing suspicious.

## 4. Independent numerical and symbolic checks

The scripts are in `reviews/lower_a_checks/` and share no code with the authors' script. Run each with `cd reviews/lower_a_checks && python3 -I -B <script>`. All pass in their final form.

| Script (time) | What is tested | Result |
|---|---|---|
| `c1_static_slice.py` (5 s) | Einstein tensor, Gauss-Codazzi signs, (3.3), (3.4); 50 digits, non-radial U | G error O(r⁴); 16πμ = 2G(n,n) and 8πJ = +G(n,·) to 1e-15; (3.4) to 1e-21 |
| `c2_outer_and_moments.py` (38 s) | (3.2) with exact constraints, 600 points; the ten moments by 3D quadrature; m_1/m_* | error O(r³); moments ≤ 1.2e-10, but 6e-3 to 2e-2 if m_1 is changed by 1%; m_1/m_* = 0.9747, 0.99745, 0.999745, 0.999974 |
| `c3_modules.py` (2-9 s) | formulas behind (I1), (I2), (I4), (I5) | corner formula with the claimed error; (E,P) = γm(1,v) to 1e-6; Schoen-Yau identity to 5e-15 (fails with the other sign of J); 16πm formula to 2e-4 |
| `c4_fillin_end_to_end.py` (21 s) | whole fill-in with an explicit compactly supported (h',k'), axisymmetric data, exact constraints for 0.5 ≤ s ≤ 1 | errors O(r⁴) in the gluing and inner zones, O(r³) outside; (μ−\|J\|)/(r²e) → 0.5500 = 1−\|v\| |
| `c5_conformal_solver_arithmetic.py` (2 s) | (3.6) on random jets; Lemma 3.4 exactly; Lemma 3.5 and (3.7) on a radial exterior with q = 0.55; arithmetic of 3.4 in rationals | (3.6) to 2e-15; strict inequality holds; energy agrees with (3.7) to 1e-9 |

Remarks.
- In the example of `c4` the r⁴-term is about 6.5·10^7, and strict DEC holds only for r of about 10^-5 or less (the margin is negative at 10^-4 and positive at 10^-5). This agrees with "for all small r" and illustrates finding 10.
- During development some of my scripts failed at first. In every case the cause was in my script (a transposed index, a flux evaluated at too small a radius, a wrong step function, round-off or too tight tolerances), not in the text.
- The authors' script `solution/checks/check_fillin.py` runs in 9 s; all 19 checks pass.

## 5. What I could not verify

1. **Eichmair arXiv:0711.4139 and arXiv:1206.2553, Eichmair-Metzger arXiv:1205.4301, Costabel-McIntosh arXiv:0808.2614.** No local copies. I checked only that [B] uses them in a consistent and standard way. (I5) depends on the first three.
2. **[HKK] Theorems 1.1 and 1.2.** I read the statements, the proof of Prop. 2.1 and parts of the proof of Theorem 1.2, not the complete proofs.
3. **`verify.py` of [B].** Not executed, as instructed. My own scripts replace the parts that matter here.
4. **Steps 1-5 on an actual exterior.** Checked by reading and re-derivation only; there is no numerical test.
5. **The bend zone ρ_0 ≤ |X| ≤ ½ inside the end-to-end test.** `c4` covers s ≥ 0.5 only. The bend is tested pointwise in `c1`.
6. **Theorem 2.1**, which Corollary 3.2 uses for the upper bound, was not re-reviewed here (see `review_upper_bound_1.md`).
