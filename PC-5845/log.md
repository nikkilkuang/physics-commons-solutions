> **Note added for this submission (not part of the run's log).** This is the raw work log of the autonomous run (Claude Fable 5.2 in Claude Code 2.1.358, alone in a container), unchanged below the line. The run's wall-clock window was 2026-12-26T21:06:23Z to 2026-12-28T20:54:37Z. At about 02:28 UTC on 2026-12-28 an infrastructure error cut the session off, and the harness resumed it (entry of 02:32 UTC).
> The log records intermediate claims that were later corrected or dropped, and many results that are not part of this submission: Corollary A′, Corollary D, Appendix B, Remarks (vi)–(xii) after Corollary C with Propositions 12′–21′, Lemmas 13–20 and Corollaries B′–E‴, and the double-Kerr and other test beds. The claimed results are those of `proof.md` §I.1 and §I.3 only. Section, lemma and remark numbers in entries refer to the run's numbering at the time.
> Where the log says "independent" review or check, "referee" or "reviewer", it means one of the 42 subagents of the same model with a fresh context that the run started. These are not independent of the run, and their reports are not included. No human took part during the run. The harness's Stop hook refused 7 attempts to stop, once at 15:38 UTC on 2026-12-27 and six times from 20:37 UTC on 2026-12-28.
> Paths such as `/workspace/...`, `solution/...`, `sources/...` and `review_*/...` are inside the run's container. The scripts behind the claimed results are in `verify/code/`, and the final text on the critical path is Part II of `proof.md`.

---

# Work log for PC-005845 (rotating charged multi-black-hole equilibria)

All timestamps from `date -u`.

## 2026-12-26 21:06:54 UTC — start
- Read /workspace/task.md. Memory dir empty (fresh run).
- Plan: fetch the 4 listed sources (arXiv 1205.6112, 2609.11140, 2606.28232, 2611.02663), read them, then decide on attack.


## 2026-12-26 21:12:33 UTC — sources downloaded and read
- Downloaded PDFs (arxiv.org/pdf/<id>) into sources/<id>/paper.pdf and converted with scripts/pdf2txt.py (PyMuPDF):
  1205.6112 (Chruściel–Costa–Heusler Living Review), 2609.11140 (Han–Khuri–Weinstein–Xiong, "Electrovacuum Black Hole Uniqueness"),
  2606.28232 (Furugori–Sakamoto–Tomizawa, multi-BH in Bertotti–Robinson), 2611.02663 (HKWX first law).
- Read 2609.11140 fully. Main theorem (Thm 1.1): for "stationary electrovacuum singular harmonic maps with black hole rod data" (Def. 2.1, hypotheses A1–A4:
  axis analyticity, pole asymptotics of alpha, puncture tangent-map asymptotics incl. alpha profile, infinity decay), N>1 horizons => either all finite-rod
  log angle defects b_j<0, or Majumdar–Papapetrou. Key tools: Δ_{ρ,z}α + |∇α|/ρ ≥ 2T ≥ 0 (Prop 3.2), max principle α ≤ max b_j (Prop 3.4),
  analytic boundary rigidity Lemma 4.2, α_ρρ(0,z) = −f'^2 + 4e^{2f}(h^2+k^2) on axis.
  Hypotheses (A1)–(A4) are *assumed*; Remark 2.3 says a forthcoming work [19] will prove them for the Weinstein maps. 2611.02663 Sec II.B confirms
  "charged asymptotics, including those at poles adjoining conical struts ... remain to be verified in forthcoming work".
- Read 2606.28232 (only restates the question as open in Sec. I) and 2611.02663 (first law, conditional).
- First idea noted: Lemma 4.2 (analytic boundary rigidity) may be replaceable by a Hopf-type barrier argument (h = ε ρ^2 g, g = ρ − A z^2 + c0),
  which would remove the analyticity hypothesis. To be checked against the vacuum paper arXiv:2608.23325.

## 2026-12-26 21:29:41 UTC — literature pass 2, first verification, plan
- Downloaded + read: arXiv:2608.23325 (HKWX vacuum "Kerr black hole uniqueness": Sec. 5 uses Taylor expansions + unique continuation, no analyticity),
  1906.04847 & 2604.12134 (Hennig: axis data rational; 2-BH electrovac balance problem still open as of Apr 2026), 2608.24843 (Hirsch–Zhang),
  1002.1737 (Chruściel–Nguyen: degenerate horizons, Gaussian null coords, near-horizon data (3.12)-(3.17), orbit metric (3.20), rho,z asymptotics (3.23)-(3.24), Thm 3.3),
  0806.0016 (Chruściel–Costa: orbit space, Ergoset Thm 5.24, Sec. 6.2-6.5), 1205.6112 Sec. 3 (Thm 3.2; Sec. 3.4.3 "Many components?").
  Also fetched 0912.0834, 2212.14826, 1502.06290, 2501.15093, 2009.03992, 1306.2517, 0812.1576 (to be read as needed).
- arXiv API searches (scripts/arxiv_search.py; first batch hit HTTP 429 -> waited >60 s, added back-off):
  queries: au:Khuri AND au:Weinstein; ti:"black hole uniqueness"; "Majumdar-Papapetrou" AND rotating; "multi-black hole" equilibrium Einstein-Maxwell;
  "balance problem" black holes; "angle defect"; "singular harmonic map"; "Israel-Wilson-Perjes"; etc. (outputs in sources/arxiv_search/search*.txt)
  Result: newest relevant items are 2609.11140 (Sep 2026) and 2611.02663 (Nov 2026). The announced HKWX follow-up "[19]/[16] in progress"
  (asymptotics of harmonic maps into complex hyperbolic plane) is NOT on arXiv as of today. No paper found that removes the hypotheses (A1)-(A4).
- Verification script solution/verify_identity.py (sympy): integrability of quadratures and Laplace_{rho,z} alpha = -A+3T+E hold modulo field eqs (exact 0);
  one-sided inequality |grad alpha|/rho >= A - T - E checked on 20000 random jets (min normalised slack 2.45e-05 > 0).
  NOTE: my first version tested the two-sided |A-T-E| bound, which is FALSE in electrovacuum (min = -1.1e5); only the one-sided bound holds and is what is needed.
- Key ideas so far (to be proved carefully):
  (N1) Hopf-type boundary lemma for V=M-alpha>=0, Laplace V - |grad V|/rho <= 0: barrier h = eps*rho^2*(rho + c0 - A z^2) is a strict subsolution
       (M[h] >= eps*rho*(3 - 2A rho - 2A|z|) > 0), comparison needs only continuity up to the axis => V >= c rho^2. Replaces analyticity Lemma 4.2 of 2609.11140.
  (N2) alpha is a spacetime scalar: e^{-2 alpha} = X |grad rho|^2 / rho^2 = X |grad W|^2/(4 W^2), W = g(k,eta)^2 - g(k,k) g(eta,eta), X = g(eta,eta).
       => limsup alpha <= 0 at axis, horizons (Gaussian null coordinates), poles, degenerate horizons (near-horizon geometry: e^{alpha}|_H = (m0^2+a0^2 cos^2)/(m0^2+a0^2) <= 1), infinity,
       directly from spacetime regularity; no harmonic-map asymptotics needed.
  (N3) => I+-regular stationary axisymmetric electrovacuum spacetimes with >=2 horizon components have alpha == 0 => Theta == 0 => w == 0 => static => MP.
- Plan: (1) read remaining structural refs; (2) verification scripts (barrier, KN, GNC formula, double-RN); (3) write solution.md; (4) adversarial review.

## 2026-12-26 21:59:07 UTC — structural references read; barrier + Kerr-Newman checks pass
- Read (for exact statements to cite): Chruściel–Costa 0806.0016 Def 1.1, Thm 4.5 (structure thm), Thm 5.1/5.2, Cor 5.17/5.22, §5.3 (Lemma 5.23, Ergoset Thm 5.24 and its proof),
  §6.1–6.5 (orbit space, (6.5)-(6.14), corner analysis (6.35)-(6.38), Thm 6.1), §6.6; Costa 0912.0834 §1–5.1 (Def 1.2, Thm 1.3, Prop 3.1 circularity in electrovac,
  Thm 3.2 W>=0, (3.15)-(3.18) global Weyl coords "disallowing degenerate horizons", (4.1)-(4.7) potentials and quadratures, §5.1 axis);
  Chruściel–Nguyen 1002.1737 §2 (GNC, axis factorizations (2.9)-(2.18), Prop 2.1, Prop 2.2 metric form (2.23)), §3 (near-horizon data (3.12)-(3.17), orbit metric (3.20),
  rho,z (3.22)-(3.24), Prop 3.1, Remark 3.2, §3.4 multi-component remark, Thm 3.3); Living Review 1205.6112 Thm 3.2, §3.3.1 (rigidity), §3.4.2, §3.4.3;
  abstracts/main claims of Lewandowski–Pawlowski gr-qc/0208032 and Kunduri–Lucietti 0812.1576 (near-horizon uniqueness).
  Also downloaded gr-qc/9412036 (Weinstein), 0710.3680, 0712.4064 (not used yet).
- HKWX 2609.11140 abstract: result is "subject to the refined asymptotic analysis of the associated singular harmonic maps, which includes an analyticity hypothesis at the axes";
  Remark 2.3: (A1)-(A4) to be shown in forthcoming [19] "in progress".
- Conventions cross-checked by hand: Costa (4.5)-(4.7) vs HKWX quadratures agree (alpha = u_Costa + U; Theta = omega/2).
- solution/verify_barrier.py: PASSED. M[rho^k]=k(k-2)rho^(k-2); for h=eps rho^2 (rho+c0-A z^2): Lap h and |grad h|^2 formulas exact; on D (A=1,c0=delta=1/16)
  min M[h]/(eps rho) = 2.654873 > 0 (analytic lower bound 2.167893); scaling invariance exact.
  (first run failed an assert only because of catastrophic cancellation at rho=1e-12; replaced by an algebraically equivalent stable expression, checked symbolically.)
- solution/verify_kn.py: PASSED (output in solution/verify_kn.out; ~2 min). Six Kerr-Newman parameter sets incl. extreme (m=1,a=4/5,q=3/5), a=0 and q=0; 60 random exterior points each, 40 digits:
  geometric formula e^{-2alpha}=X|d rho|^2/rho^2 vs closed form: residual <= 3e-35; both alpha quadratures <= 1.2e-32; Lap alpha=-A+3T+E <= 3e-36;
  3D Laplace U = 2T+E <= 2e-36; dTheta=2 dchi^dpsi, chi- and psi-equations with exactly the signs of HKWX (2.1) <= 1e-27;
  min [Lap alpha+|grad alpha|/rho-2T]/(A+T+E) = -2.2e-38 (zero to rounding; equality can occur), max alpha = -1.1e-6 <= 0;
  pole: e^{-2alpha} cos^2(Theta/2) -> 1 (0.99999999 at R=1e-7); axis: alpha -> 0 like theta^2; extreme horizon: e^{alpha} = (m^2+a^2cos^2)/(m^2+a^2) to 1e-12.

## 2026-12-26 22:13:19 UTC — horizon formulas verified; first full draft of solution.md and README.md
- solution/verify_gnc.py: PASSED (output solution/verify_gnc.out). Part 1: exact identity
  e^{-2alpha} = X*Gt/(4r) + mu^{theta theta} X_theta^2/(4X) + Rem for a general metric in Gaussian null coordinates (sympy residual 0);
  20 random regular data sets near a pole: max|Rem|/X = 0.91, max|e^{-2alpha} - X Gt/(4r) - 1|/X = 0.73 (=> e^{-2alpha} >= 1 - C X).
  Part 2: for the Chrusciel-Nguyen form (2.23): W = r^2 F h_phiphi, orbit metric as in their (3.20), exact formula
  e^{-2alpha} = (s + r s_r)^2/psi^2 + h_phiphi s_theta^2/(F det h), s = sqrt(F h_phiphi) (residual 0); with near-horizon data (3.12)-(3.17):
  e^{-2alpha}|_H = (a0^2+m0^2)^2/(a0^2 cos^2 + m0^2)^2.  (First run tripped on sympy's Piecewise for d/dtheta sqrt(sin^2); replaced sqrt(F h) by sin(theta) after asserting F h = sin^2.)
- Wrote solution/solution.md (Theorem A, Lemma 4 = new Hopf-type lemma, Lemmas 5-10, Theorem B, Corollaries C, D, self-review) and README.md. Claim: partial result.
- Decision: degenerate horizons handled through the explicit near-horizon data (as Chrusciel-Nguyen do), not through a Harnack argument.
- TODO next: verify_kn_axis.py, verify_weyl.py (referenced in solution.md), clean-up pass of proofs, independent review, final arXiv sweep.

## 2026-12-26 22:23:46 UTC — auxiliary scripts, novelty sweep, independent reviews launched
- solution/verify_kn_axis.py: PASSED (solution/verify_kn_axis.out). Corollary D on Kerr-Newman: alpha_2 = lim alpha/rho^2 on the axis computed three ways
  (closed form at theta=1e-10; (1/2)[-f'^2 + 4e^{2f}(h^2+k^2)] from F and *F; hand formula -[a^2(r^2+a^2+2mr-q^2)/(r^2+a^2)^2 + (m^2-a^2-q^2)/Delta]/(2 Delta));
  agreement to >= 12 digits; alpha_2 < 0 for (m,a,q) = (1,3/5,1/2), (1,4/5,3/5) [extreme], (1,9/10,0), (1,0,4/5); identically 0 for extreme RN (1,0,1).
  (first run flagged failure only because the relative-error test divided by ~0 in the extreme-RN case; test fixed.)
- solution/verify_weyl.py: PASSED (solution/verify_weyl.out; 60 digits). Bach-Weyl rods [-3,-1],[1/2,2]: closed-form gamma satisfies both quadratures (res <= 1.3e-44);
  the same gamma satisfies the charged quadratures for the Weyl-class two-RN solution with q/m = 3/5 (res <= 1.3e-44), 3D-Laplace U = |grad Phi|^2/f (1.3e-43);
  Lap alpha + |grad alpha|/rho = 0 (equality case, 4.9e-44); max alpha = -1.3e-11 <= 0; alpha on middle rod = -0.336472236621 = ln[l(l+2s1+2s2)/((l+2s1)(l+2s2))] < 0;
  at the critical point z0 = -0.224972160322 of f on the middle rod (alpha - b)/rho^2 = 1.6e-5, 1.6e-7, 1.6e-9 at rho = 1e-2, 1e-3, 1e-4 (-> 0);
  outer axis: alpha/rho^2 = -f'^2/2 (z=3: -0.05836805556; z=-5: -0.01043731025); Lemma 4 bound around (0,4): min (V-h)/(eps rho^2) = 0.0309 >= 0.
  (first runs: a lambda arity bug; then tolerance failures caused by cancellation in the closed form at rho=1e-15 with 40 digits -> raised to 60 digits, rho=1e-12.)
- arXiv novelty sweep (2 batches, 5 s spacing, no 429): outputs sources/arxiv_search/search4.txt, search5.txt. Queries:
  all:"multi-black hole" AND all:electrovacuum; all:"Weyl conformal factor" AND all:"black hole"; all:"Majumdar-Papapetrou" AND all:uniqueness;
  au:Xiong AND au:Han AND all:"black hole"; all:"singular harmonic maps" AND all:"Einstein-Maxwell"; ti:electrovacuum AND all:uniqueness;
  all:"Hopf lemma" AND all:"black hole"; all:"multiple black holes" AND axisymmetric AND stationary AND nonexistence;
  cat:gr-qc AND all:"Majumdar-Papapetrou"; all:"black hole uniqueness" AND all:"harmonic map"; all:"Kerr-Newman" AND strut AND equilibrium;
  au:Khuri AND all:"harmonic maps"; stationary electrovacuum "degenerate horizons" axis.
  Newest hits: 2612.37551 (eikonal resonances, unrelated), 2611.24063 (QNM, unrelated), 2611.02663, 2609.11140, 2608.24843 (Hirsch-Zhang: rigidity of the
  mass-charge inequality => MP; read abstract + Thm 1.2; different statement), 2608.23325. Nothing verifying (A1)-(A4) of 2609.11140 or settling the regular case.
- Fixed two garbled sentences and the w -> 0 argument in solution.md; added the orientation remark for Gaussian null coordinates in Lemma 6.
- Launched two independent reviewer agents (fresh context, told to try to break the proofs): one on sections 2-4 (PDE), one on sections 1.3, 5, 6 (geometry + checking the
  citations against the source texts). Results pending.

## 2026-12-26 23:15:49 UTC — PDE review received; revision in progress (working copy solution/solution_v2.md)

**Independent review 1 (PDE part, §§2–4; fresh agent, instructed to break the proofs; scratch scripts in
`review_pde/`).** Verdict: nothing fatal, nothing serious. It re-derived Lemma 2 by hand (U-part
`−𝒰+2ρU_ρ(2𝒯+ℰ)`, Θ-part `3𝒯−4ρU_ρ𝒯−4ρe^{4u}Θ_zJ`, χψ-part `(1−2ρU_ρ)ℰ+4ρe^{4u}Θ_zJ`), re-implemented the
Kerr–Newman check (6 parameter sets, 40 digits; (R1) ≤ 2e-36, (R4) ≤ 2e-37, Δα identity ≤ 3e-38,
Lemma 1 ≤ 1e-39), checked Lemma 3 and Lemma 4 line by line, checked (3) in exact rational arithmetic
on 270,205 grid points, tried ~12 families of candidate counterexamples to Lemma 4 (none), tested the
quantitative bound of Lemma 4 on V = −α for KN/Kerr/RN/extreme KN/Schwarzschild over 28 half-discs
(min (V−h)/(cρ²) in [0.038, 0.158]), and cross-checked Israel–Khan rods (b₂ = −0.336472236621 for two
rods, matching my verify_weyl.py value). Minor findings, all now addressed in the working copy:
1. Theorem A proof: "V ≢ 0 on ℍ" vs "V ≡ 0 on B⁺" — one line missing. Fixed by restating Theorem A
   locally on a half-disc (plus propagation by Lemma 3).
2. After Corollary A′: "MP follows as in HKWX Props 5.1–5.2" was an overstatement (those use (A1)–(A4)).
   Reworded: Corollary A′ stops at α≡0, Θ≡0, S≡0, 𝒰=ℰ.
3./4. (h1) is used; (h2) also constrains non-radial approach to rod interiors. Reworded; proof expanded.
5. Notation clashes (M = sup α vs operator M[·] vs manifold M; h; e(ρ)). Renamed: operator 𝒫, sup Λ,
   e_z(ρ), V_K, χ₂, ψ₂.
6. M[ρ^k] = k(k−2)ρ^{k−2} only for k ≥ 0. Fixed.
7. Explicit constants: c = 8192 m/R², V(ρ,z₀) ≥ 512 m ρ²/R². Added (re-derived: ε = m/(δ²(δ+c₀)) = 2048 m,
   c = ε/λ², λ = R/2).
8. Hand proof of Lemma 2 added (I re-derived each of the three contributions myself before writing).
9. χ/ψ assignment differs from HKWX; orientation not stated. Added a remark (system invariant under
   (χ,ψ,Θ)→(ψ,χ,−Θ) and (χ,−ψ,−Θ); verify_kn.py uses ε_{trθφ} > 0).

**My own re-reading while waiting for review 2 — problems found and fixed in the working copy:**
* Proof of Theorem B, step "w constant ⇒ w = 0": the old bound |g(K,η)| ≤ C r⁻¹ X^{1/2} silently assumed
  U(1)-invariant asymptotic time slices. Replaced by: g(K,K) = X w² − ρ²/X (identity), X/ρ² → 1 at
  infinity ((S6)(b)), so w₀ ≠ 0 would make K spacelike far out.
* Corollary C: invariance of F under the axial Killing field delivered by rigidity was not addressed.
  Now an explicit hypothesis (Costa (2.11)), with a sketch (not used elsewhere) that L_ηF = k⋆F with k ≠ 0
  forces all horizon flux charges to vanish.
* (S2): Ergoset Theorem 5.24 of Chruściel–Costa is stated "under the conditions of Theorem 5.1"
  (vacuum, analytic or I⁺-regular via Thm 5.2). Re-read its proof (Lemma 5.23 + (5.42)–(5.44)): local,
  uses only W > 0 off the axis and dW∧w = W dw (Lemma 5.11). Wording in (S2) made precise.
  Costa's paper does not mention the ergoset (grep), it relies on [13] = Chruściel–Costa.
* Corollary C: better citations for rigidity found and read: Chruściel–Costa Thm 4.13/4.14 + Remark 4.15;
  Chruściel–Nguyen §2 first paragraph (electrovac incl. degenerate); Living Review §3.3.1.
* Last bullet of Theorem B: identification with MP now attributed to the static classification
  (Living Review Thm 3.1, re-read), plus the directly proved statement (metric in MP form, e^{−U} harmonic).

**New material (reduces dependence on cited theorems):**
* Appendix A: only (W1) Q connected, (W2) dρ ≠ 0, (W3) local Weyl form, (W4) half-disc chart at the axis
  are used from (S3). Direct proof of (W2): Proposition A.1 (level-set/tree counting for a positive
  harmonic function on a planar surface with two ends of each level set at infinity). Chruściel
  0710.3680 Remark 2.4 notes that such arguments are classical (Müller zum Hagen–Seifert, not opened).
* Appendix B: Lemma 7′ — limsup α ≤ 0 at a degenerate component from the form (DH) and F(0,·) > 0 only:
  scaling limit of the invariant inequality (2′) gives an ODE inequality for α₀(θ̃), α₀(0)=α₀(π)=0,
  1-D maximum principle. Check added to verify_gnc.py (Part 3): closed form of the ODE expression for the
  extreme-KN profile, 2a₀²(1−c)[(1+2c) − 2a₀²c²(1+c)/D]/D² (D = m₀²+a₀²c², c = |cos θ|), symbolic residual 0;
  ≥ 0 for a₀ ≤ m₀, negative near the pole for a₀ > m₀; and R²(Δα+|∇α|/ρ) at R = 1e-8 in the exact extreme
  KN exterior agrees with it to 9.5e-9. Command: `python3 solution/verify_gnc.py` (18 s), output saved
  to solution/verify_gnc.out.

Sources re-read for this pass: 0806.0016 (Thm 4.13–4.14, Rem 4.15, Thm 5.1–5.6, §5.3, §6.1–6.5),
0912.0834 (§2, §3, §5.1), 1002.1737 (§1, §2, §3.4), 0710.3680 (§2.3–2.4), 1205.6112 (Thm 3.1, §3.3.1),
2609.11140 (§3 proof of α ≤ M, Prop 4.1), 2611.02663 (Sec. II.B).

Review 2 (geometry + citations) still running at the time of this entry.

## 2026-12-26 23:32:35 UTC — correction to the previous entry; new general reduction check

* **Correction (my error, found on re-deriving the closed form):** in the previous entry and in the first
  version of verify_gnc.py Part 3 I wrote that the ODE expression for the extreme-KN profile is ≥ 0 "iff
  a₀ ≤ m₀". Wrong threshold. The bracket simplifies: (1+2c)(m₀²+a₀²c²) − 2a₀²c²(1+c) = m₀²(1+2c) − a₀²c², so
  ODE[α₀] = 2a₀²(1−c)[m₀²(1+2c) − a₀²c²]/D³ (for P₀=Q₀=D), which is ≥ 0 for all θ iff a₀² ≤ 3m₀² (worst case
  c = 1). Extreme KN has a₀ ≤ m₀, so the conclusion (inequality satisfied by the KN profile, and not
  vacuous) stands; the script's negative control (m₀ = 1/2, a₀ = 1) happened to lie beyond the true
  threshold, which is why the assertion passed. Script, .out and working copy corrected; added tests at
  a₀ = 1.7 m₀ (≥ 0) and a₀ = 1.8 m₀ (negative near the pole).
* **New script solution/verify_reduction.py (15 s):** sympy derivation of (R1)–(R4) from Ric = 2T_F, d⋆F = 0
  for the general Weyl–Papapetrou metric with A = A_t dt + A_φ dφ (five arbitrary functions of (ρ,z)):
  solve E_tt, E_tφ, Max^t, Max^φ, E_ρρ−E_zz, E_ρz for (U_ρρ, w_ρρ, A_t,ρρ, A_φ,ρρ, α_ρ, α_z), substitute into
  the eight residuals of (R) → all exactly 0. Also E_φφ, E_ρρ+E_zz and the integrability of the α-equations
  → 0 modulo the same six; E_tρ, E_tz, E_ρφ, E_zφ ≡ 0; W = ρ²; Lemma 1 residual 0. Orientation
  ε_{t z ρ φ} = +√(−g) (= ε_{t r θ φ} > 0 in Boyer–Lindquist); negative control with the opposite orientation
  gives non-zero residuals for (R2) curl and (R3) χ. So the reduced system used in the proofs is now
  derived from the 4D equations in general, not only cited and checked on Kerr–Newman. Output saved in
  solution/verify_reduction.out.

## 2026-12-27 00:10:28 UTC — review 2 received and incorporated; revised write-up promoted to solution/solution.md

**Review 2 (geometry + citations; independent agent, scripts in review_geo/; report received ≈23:43 UTC).**
Verdict: "nothing fatal"; no mathematical error found in §1.3, Lemma 1, §5, §6. Findings and what was done:

1. (serious, repairable) (S3) — the global Weyl chart is not a numbered theorem in the sources when a
   degenerate component is present together with others (Chruściel–Nguyen Thm 3.3 is "under the hypotheses
   of Theorem 1.1"; Costa and Chruściel–Costa §6.3 disallow degenerate horizons; Living Review §3.2 is a
   narrative sentence). → Remark after (S3) rewritten to say exactly this; proof of Theorem B no longer
   relies on (S3) as a citation (Appendix A; reviewer checked Prop. A.1 step by step: correct). New
   **Proposition A.2**: (ρ,z) is a global chart Q → ℍ for arbitrary configurations (level sets of ρ are
   connected lines, z is strictly monotone on each, z → ±∞ at the two ends by the Laurent expansion).
2. (minor) Ergoset theorem is stated in Chruściel–Costa for analytic vacuum ("under the conditions of
   Theorem 5.1"); its use in electrovacuum was my extension, not a citation. → New **Appendix D** writes out
   the proof (Step 0: K has no zeros in D, via a closed timelike curve; Step 1: K not spacelike on the axis
   from W = V_K ς² + O(ς³); Step 2: K not null, via the ODE (W/X)' = f·(W/X) along a geodesic normal to the
   axis, from dW∧ϖ = W dϖ). I re-derived every evaluation of the 3-form identity by hand.
3. (minor) (S4): electrovacuum references added (Costa §7 "Rotating horizons", Costa Thm 3.2; Chruściel–Costa
   Cor. 5.22 is stated for vacuum; constancy of κ: Living Review §2.5.3 (2.16)).
4. (minor) (S5): remark that only local statements of Chruściel–Nguyen are used; Lewandowski–Pawłowski Thm 1
   includes the non-rotating case and assumes zero magnetic charge (restored by duality rotation).
5. (minor) Lemma 8: direct argument from formula (1) added as a remark (e^{−2α} = 1 + O(r^{−δ₀}) uniformly up
   to the axis, in AF coordinates with K = ∂_t, η = x∂_y − y∂_x).
6. (minor) w → 0 step: already replaced by g(K,K) = Xw² − ρ²/X (previous entry).
7. (minor) MP identification was asserted, not proved; HKWX Prop. 5.2 uses (A2)/(A3); Living Review Thm 3.1
   needs a hypersurface-orthogonal Killing vector on M. → New **Appendix C**: direct proof. Steps: global
   coordinates (Prop. A.2 + flat connection); each degenerate component is one boundary point of ℍ
   (|∂_θ z| ≤ C r̂, |∂_r̂ z| ≤ C from dz = ⋆dρ in the (DH) coordinates); boundary of ℍ = axis values ⊔ {z_i};
   the z_i are distinct (count of axis components); Bôcher + Liouville ⇒ e^{−U} = 1 + Σ m_i/r_i, m_i > 0;
   Maxwell field = constant duality rotation of the MP field (constancy of the angle from (R2)–(R3) and
   ∇𝔥 ≠ 0). Extension of the isometry across the axis is stated as routine and omitted.
8. (minor) Corollary C: theorem-level references, explicit hypothesis L_η F = 0 (already done), and it is
   stated as conditional on (S1)–(S6).
9. (minor, overstatement) "derived from smoothness of the spacetime": Lemma 7 is false for general smooth
   metrics of the form (DH) (reviewer's example −r̂²dv² + 2(1+ε sin²θ)dv dr̂ + dθ² + sin²θ dφ² has
   e^{−2α} = (1+ε)^{−2} < 1 at r̂ = 0, θ = π/2; I re-checked this from formula (6)). → status line, §0.1,
   §0.3, §6.1, §7 item 9 reworded; example recorded in the remark after (S5).
10. (cosmetic) Lemma 6: justification that D is exactly one side of H; GNC neighbourhood of S′ only; bound
   (e) via √X = f(|y|), f odd, f′(0) = 1; (S2): η spacelike on D∖𝒜 because D has no closed causal curves.
Reviewer's own checks (not mine): identity (4) on 40 random data sets at 50 digits (residual 1.4e-50),
true Gaussian null coordinates on Kerr–Newman from integrated null geodesics (sup|Rem|/X ≤ 0.21),
direction-dependent limit of α at a Kerr–Newman pole, Lemma 2 inequality on Kerr–Newman. It also
confirmed that the wrong threshold "a₀ ≤ m₀" (already corrected in the previous entry) should be a₀² ≤ 3m₀².

**New script solution/verify_mp.py (6 s)**: for an arbitrary axisymmetric harmonic 𝔥 and constant γ, the pair
g = −𝔥⁻²dt² + 𝔥²(dρ²+dz²+ρ²dφ²), A = σ sin γ 𝔥⁻¹dt − cos γ C dφ (dC = ρ(𝔥_z dρ − 𝔥_ρ dz)) solves Ric = 2T_F,
d⋆F = 0 exactly (sympy; all components 0); (χ_ρ,χ_z) = cos γ ρ(𝔥_z,−𝔥_ρ), (Ψ_ρ,Ψ_z) = σ sin γ ρ(𝔥_z,−𝔥_ρ);
S = 0, 𝒰 = ℰ, J = 0; two-centre potentials explicit. Output: solution/verify_mp.out ("ALL MP CHECKS PASSED").

**Promotion**: solution/solution_v2.md → solution/solution.md at 00:09 UTC (the pre-review version is
superseded; no separate copy kept). README.md rewritten (eight scripts, appendices, limitations);
status.json updated 00:10 UTC.

**Not yet independently checked**: Proposition A.2, Appendices C and D (written after both reviews).
Next: a third fresh-eyes review of these parts and of the final document; rerun of all scripts.

## 2026-12-27 00:43:02 UTC — reruns after promotion; review 3 launched; rotating two-black-hole (double-Kerr) test

**Reruns (≈00:12–00:17 UTC).** All eight scripts in solution/ rerun after the promotion: exit code 0 for all,
outputs identical to the saved .out files except timing lines. (First attempt used /usr/bin/time, which does
not exist here → exit 127; rerun without it.) verify_weyl.out and verify_kn.out previously ended with shell
"time" lines; both replaced by the clean rerun outputs.

**Small edits to solution.md after promotion.** Appendix A title/intro (now also announces Prop. A.2);
Appendix C Step 1: added the parenthesis that no K-orbit in D is closed.

**Review 3 launched (≈00:11 UTC)**: fresh agent, text-only access, asked to break Proposition A.2,
Appendices B, C, D and the new remarks (Lemma 8 remark, Lemma 6 additions, (S5) example) and to look for
circularity. It writes to /workspace/review_app/. Report not yet received at the time of this entry.

**Double-Kerr test (new; numerical evidence only).** Motivation: none of the explicit solutions used so far
has two horizon components and rotation at the same time.
- Construction (solution/dk_core.py): Belinski–Zakharov 4-soliton transformation of flat space, poles
  (μ̄₁, μ₂, μ̄₃, μ₄), BZ vectors (mt_k, b_k); formulas in the file header. Nothing taken from the literature;
  validated numerically.
- Failure 1: my first version of the soliton matrix lacked the factor mt_k mt_l (static limit off, det ≠ −ρ²).
  Fixed: G_kl = (−mt_k mt_l + ρ² b_k b_l)/(ρ² + mt_k mt_l); then static limit = Israel–Khan to 1e-41,
  det g + ρ² ~ 1e-40.
- Failure 2: near-axis evaluation at ρ = 1e-13 with 40 digits gave garbage (ill-conditioned soliton matrix)
  → axis limits use 4–5× the working precision.
- Failure 3 (today, first run of verify_double_kerr.py): α on the axis came out non-constant (−0.0047, 0.035)
  and b = −0.3807. Cause: axis limits were taken at ρ = 1e-30 while the axis shift ω (η = ∂_φ + ω∂_t) is only
  known to 1e-30, and X = g_φφ + 2ωg_tφ + ω²g_tt changes by δω²|g_tt| ~ ρ². Fixed: axis limits at
  ρ = 10^(−dps/2). After the fix α = 0 on both unbounded rods to 2e-30 and b = −0.375925498869531 as in the
  exploratory runs.
- Axis conditions: ω := −g_tφ/g_tt must take the same value on the three axis rods (2 equations for b₁, b₄
  given b₂, b₃; mpmath findroot). Linear response at b = 0 for rods (−3,−1,1,3): ω_low ≈ 6b₁+2b₃,
  ω_mid ≈ −8b₂+8b₃, ω_up ≈ −2b₂−6b₄.
- Closed-form Weyl factor: e^{2α} = f ρ²/X, f = C ρ^{−8}(Π mt_k)³ Π_{k>l}(mt_k−mt_l)^{−2} det G; checked against
  (R4) (relative error ≤ 4e-31 at 12 random points per set), C fixed by α = 0 on the upper axis.
- solution/verify_double_kerr.py (83 s, exit 0, "ALL DOUBLE-KERR CHECKS PASSED"; output saved in
  verify_double_kerr.out). Numbers (30 digits working precision):
  set A rods (−3,−1,1,3.4), b₂ = 0.15, b₃ = −0.10 → b₁ = −0.34374467786385439062, b₄ = 0.31228919838560219053,
    ω = −2.62595436650272, M = 2.5321532, J = 2.6042095, Ω₁ = 0.0695815741484, Ω₂ = 0.0584064469866,
    b_strut = −0.375925498869531;
  set B rods (−3,−1,1,3), b₂ = b₃ = 0.1 → b₁ = b₄ = −0.033039326637116636466, ω = 0, M = 2.0132555, J = 0 (1e-27),
    Ω₁ = −Ω₂ = 0.0164108630768, b_strut = −0.292126431709975;
  set C rods (−2,−1,1.5,4), b₂ = 0.1, b₃ = 0.2 → b₁ = 0.087358200466276890446, b₄ = −0.18378910793824498755,
    ω = 1.04594019294745, M = 1.8455767, J = −0.83901102, Ω₁ = −0.00835459437026, Ω₂ = −0.0570725778094,
    b_strut = −0.163501316910359.
  For each set: det g + ρ² (rel.) ≤ 3.4e-25; (R1) rel. residual ≤ 8.3e-32, (R2) 0 at 30 digits (negative
  controls 0.07–0.09 and 0.011); Lemma 2 identity rel. error ≤ 8.1e-31; inequality (2) slack ≥ 0 at 150 points
  (min 3e-18…6e-16, i.e. near-equality occurs, as it must near the axis); α on the unbounded rods |α| ≤ 1.6e-30;
  α → 0 at infinity (1.5e-12…2.8e-12 at R = 1e6); max α over 2500 random points −1.3e-8…−5e-8 (< 0), min X/ρ²
  ≥ 1.28 (> 0); at each pole, max of α on semicircles of radius 1e-2, 1e-4 is below the value on the adjoining
  axis rod and reaches it to 1.3e-11 at angle 1e-5; Lemma 4 at z₀ = w₄+2, R = 1.5: m = 2.2e-5, 1.7e-5, 1.9e-5,
  min (V−barrier)/(cρ²) = 0.0445…0.0468 ≥ 0, min V(ρ,z₀)/(512mρ²/R²) = 2.778, 2.819, 2.824 ≥ 1; Corollary D
  (vacuum): α_ρρ(0,z) = −f′(z)² to 12 digits at 4 axis points per set.
  Scans from the static solution (s = 0) with (b₂,b₃) = s·(set values): family A s ≤ 1.75: b from −0.31845
  to −0.68049 (M 2.2 → 5.044, J → 21.18); family B s ≤ 9: b from −0.28768 to −0.62407; family C s ≤ 3.75:
  b from −0.15415 to −0.36826 (M → 6.253, J → −36.44, |J|/M² = 0.93). b < 0 and max α < 0 throughout, X > 0.
  Beyond s ≈ 1.9 (family A) findroot jumps to another branch (|b₁|,|b₄| large).
  Control (T11): rods (−3,−1,1,3.4), b = (−2.6641859, 0.7125, −0.475, 4.1391336): M = −5.29924, min X/ρ² =
  −2.26, 36 of 300 sample points with X ≤ 0 or complex α, b_strut = +0.28859725, max α = 1.19. So with a
  singular exterior the sign statements fail, as they may.
  Static control: b_k = 0, rods (−3,−1),(1,3): α on the bounded rod = −0.287682072451781 = ln(3/4).
- Write-up: §0.3 (one sentence), §7 item 11, §8 table row and run line; README reproduction list and a
  paragraph. Exploratory scripts (scratch_dk/) deleted; everything needed is in verify_double_kerr.py.

## 2026-12-27 01:12:01 UTC — Corollary C strengthened: Maxwell-field invariance derived from the charge condition (Lemma 11)

While review 3 (appendices) is still running:
- Re-read §§2–6 and the appendices myself after the promotion (step-by-step recomputation of the barrier
  inequality, Lemma 3 annulus computation, Lemma 5 Taylor orders, the inverse Gaussian-null metric, (6),
  Appendix B limit and 1-D maximum principle, Appendix C Steps 2–6, Appendix D 3-form evaluation). Found
  no error. Fixed one stale sentence after Corollary A′ (it still referred to the static classification
  theorem instead of Appendix C). Added Remark (3) after Theorem B: the charge condition is a consequence
  (𝒰 = ℰ forces F ≢ 0); in particular no vacuum configuration with N ≥ 2 (this is arXiv:2608.23325 in the
  vacuum case; I re-read its abstract/introduction to phrase this correctly).
- Re-read Costa (0912.0834) Prop. 3.1 and Thm 3.2 in sources/: statement of Thm 3.2 is as cited in (S2)
  (four-dimensional, I⁺-regular, AF, electrovacuum, R×U(1); W ≥ 0 on the d.o.c., vanishing precisely on the
  boundary and on {g(η,η) = 0}).
- **New Lemma 11** (before Corollary C): for an analytic connected electrovacuum (M,g,F) with a null
  hypersurface H generated by a Killing field ξ (no zeros on H) and a compact cross-section S with
  ∫_S(F + i⋆F) ≠ 0, every Killing field ζ of g satisfies L_ζF = 0. Proof: (a) T_F determines F up to a
  duality rotation (pointwise); (b) F is non-null somewhere, since a null field on a Killing horizon has the
  form ξ♭∧p♭ (Raychaudhuri ⇒ Ric(ξ,ξ) = 0 ⇒ i_ξF ∝ ξ♭) and pulls back to zero on S; (c) on the non-null set
  L_ζ(F+i⋆F) = ik(F+i⋆F) with k locally constant (dϑ∧F = 0 = dϑ∧⋆F ⇒ dϑ = 0); (d) analytic continuation;
  (e) the flux through φ_s(S) equals both e^{iks}𝒬 and 𝒬 ⇒ k = 0.
  Consequence: in Corollary C the hypothesis "F invariant under the Killing fields of g" is replaced by
  "L_KF = 0 and some component has a non-zero flux charge" (the hypothesis of the problem), with the old
  hypothesis kept as an alternative.
- Literature for this step: arXiv API, id_list=gr-qc/0611035 and query all:"non-inheriting" AND
  all:"Einstein-Maxwell" (output sources/arxiv_search/search6.txt; 2 requests, 4 s apart). Downloaded and read
  Tod, gr-qc/0611035 (sources/gr-qc_0611035/): §1 eqs. (5)–(8) give L_KF = −aF*, da∧F = 0 = da∧F*, a constant
  for non-null fields; Theorem 1.1 part 4: "If a is a non-zero constant, then the charge of any black hole
  vanishes" (proved there by a near-horizon analysis). So the ingredients of Lemma 11 are classical; cited.
- New script solution/verify_maxwell_invariance.py (sympy, exact; output saved): T_00 = ½|𝐅|²,
  T_ij = −Re(𝐅_i𝐅̄_j) + δ_ij T_00, T_0i = ½ε_ijk Im(𝐅_j𝐅̄_k), 𝐅 = E + iB; 𝐅𝐅† reconstructed from T; ⋆⋆ = −1;
  duality rotation = phase e^{+iθ} on 𝐅; det(AᵀA) = (E²+B²)²[(B²−E²)² + 4(E·B)²] for the 8×4 system
  θ∧F = 0 = θ∧⋆F; null example rank 3 with kernel ℓ♭; F and ⋆F vanish on ℓ^⊥ for F = ℓ♭∧p♭.
  First run failed two of my own assertions (sympy did not simplify e^{iθ} − cos θ − i sin θ; and I had
  tested the quotient det/(I1²+4I2²) for being a number, but it is (E²+B²)²) — assertions corrected, the
  mathematics was right. Final: "ALL MAXWELL-INVARIANCE CHECKS PASSED".
- solution.md: Lemma 11 + new Corollary C statement/proof/remark; §0.1 item 3, §0.3, §7 item 8, §8 table and
  run line, reference 12 (Tod), list of standard facts. README: Corollary C, limitations, reproduction,
  sources.

## 2026-12-27 01:30:56 UTC — Review 3 (appendices) reported; dependency gap at infinity repaired (new Lemma 8)

Review 3 (fresh agent, text only; scripts in review_app/) reported at about 01:17 UTC. Verdict: "no fatal
error and no mathematical error in Appendices A–D or in the new remarks"; it re-derived by hand Prop. A.1
(level-set counting), Prop. A.2 (monotonicity/surjectivity), Appendix B (Laurent expansion, limiting
inequality, 1-D maximum principle), Appendix C Steps 1–5, Appendix D; seven scripts (s1…s7, outputs s*.out).
Findings and what I did:
1. SERIOUS (repairable dependency gap). Lemma 8 and the step w ≡ 0 cited "X/ρ² → 1, α − U → 0 in Weyl
   coordinates" from Costa (3.15)–(3.18), §5.2.1 and Chruściel–Costa (6.8)–(6.11), i.e. from inside the
   global Weyl chart constructed for non-degenerate horizons — exactly the statement Appendix A was meant to
   avoid; and Appendix A never fixed the constant b in ρ = b x + ρ₁. The reviewer proposed a repair.
   → I re-read the sources (Costa (2.12)–(2.14): g = −V²(dt+θ)² + γ with V−1, θ_i = O(r⁻¹), γ_ij − δ_ij =
   O(r⁻¹) — his V is our V^{1/2}; Chruściel 0710.3680 Thm 2.7, Remark 2.8, Thm 2.9, Prop. 2.2 (2.35);
   Chruściel–Costa §6.1–6.3) and rewrote:
   (S6)(b) := the asymptotically flat form (AF) g = −V(dt+θ)² + γ; (S6)(c) := the normal form (N∞)
   q = e^{2u}(dx²+dy²), γ(η̂,η̂) = x²e^{−2U_∞}, u, U_∞ → 0 near infinity (Chruściel's theorem applied to a
   U(1)-invariant extension of γ to Σ̄ ∪ balls ≅ ℝ³);
   new Lemma 8 with full proof: μ := −g(K,η)/V = (dt+θ)(η); X = γ(η̂,η̂) − Vμ², W = Vγ(η̂,η̂);
   dμ = −i_η dθ and μ = 0 on the axis ⇒ |μ| ≤ C x/R₁ (integrating along a circular arc from the axis);
   hence X/W → 1, ρ = x(1+o(1)), ρ = x + ρ₁ with ρ₁ = O(R₁⁻¹) (odd reflection + Laurent; b = 1), α → 0,
   |w| ≤ C/(xR₁). Theorem B's step w ≡ 0 now uses Lemma 8 (iv); Appendix C Step 5 uses Lemma 8 (i);
   Appendix A's verification of hypothesis (c) uses Lemma 8 (ii). No Weyl-chart asymptotics are cited any more.
   I re-derived each line of the new proof by hand after writing it (algebra of (AF); arc estimate incl.
   1 − cos ϑ ≤ sin ϑ on [0, π/2]; Laurent/oddness; (1) ⇒ e^{−2α} = (X/W)e^{−2u}|∂ρ|²).
2. MINOR. Simple connectedness of Σ was used (Appendix A) but not listed in (S1) → added to (S1) with
   citations (Chruściel–Costa Thm 4.5, Cor. 2.4, (6.1); Costa (3.14)).
3. MINOR. Lemma 7′ needs F(0,·) > 0, which is itself an input from the near-horizon theory (Chruściel–Nguyen
   §3.3 after (3.19)) → said so in (S5) remark (ii), Appendix B, §0.3, §7 item 4, README. (Reviewer's remark
   that an ODE for the near-horizon data might give it directly: not pursued.)
4. COSMETIC. Remark (1) wording about (W1)–(W4); bound in A.1 Step 1; reuse of Steps 1, 3 of A.1 in A.2;
   ε > 0 in the counterexample after (S5); product structure D = ℝ × Σ in Appendix C Step 1 → all fixed.
Not checked by review 3 (it says so): proofs behind cited theorems; derivative-level details of its repair
sketch; extension of the MP isometry across the axis; material added while it ran (Lemma 11, double-Kerr
test, verify_maxwell_invariance.py).
solution.md §7 rewritten accordingly (items 4, 7, 9, 10); Lemma 11: the non-null set renamed 𝒩 (clash with
N = number of components). README limitations/method/sources updated. Stray backup
/workspace/solution_before_review3_fixes.md (made before these edits) deleted.
Next: rerun all ten scripts; final cold-read review by a fresh agent, focused on the parts not yet
independently reviewed (new Lemma 8 and its citations, Lemma 11/Corollary C, double-Kerr scripts).

## 2026-12-27 01:39:27 UTC — Rerun of all ten scripts after the review-3 edits; final review launched

- Command (from solution/): for each of verify_reduction, verify_identity, verify_barrier, verify_gnc, verify_kn,
  verify_kn_axis, verify_weyl, verify_double_kerr, verify_mp, verify_maxwell_invariance: `python3 <name>.py`,
  outputs to /workspace/rerun_tmp/ and diffed against the saved solution/<name>.out. All ten exit 0. Seven
  outputs identical byte for byte; the three that differ do so only in timing lines (verify_reduction,
  verify_double_kerr) and in the print order of a Python set (verify_maxwell_invariance). Finished 01:38:31 UTC.
- solution.md: one sentence added in the proof of Theorem B justifying X > 0 on H_i∖𝒜 (η tangent to the
  spacelike U(1)-invariant cross-section ∂Σ ∩ H_i; X invariant under the flow of ξ_i).
- Re-read against the saved source texts: Chruściel 0710.3680 Thm 2.7 / Remark 2.8 / Thm 2.9 and the proof of
  Prop. 2.3 (isothermal coordinates asymptotic to the flat ones; decay o(r^{-1/2}) or O(r^{-a}) carries over),
  Costa 0912.0834 (2.5)–(2.15) (O_∞(r⁻¹) decay of γ_ij − δ_ij, θ_i, V − 1). Consistent with (S6)(b),(c).
- Launched a fourth independent review (fresh agent, writes only to /workspace/review_final/): new Lemma 8 and
  (S6)(b),(c) with their citations; Lemma 11 / Corollary C; Remark (3); double-Kerr scripts (asked for an
  independent 4D Ricci-flatness check of the metric produced by dk_core.py); global consistency of the document.

## 2026-12-27 02:32:13 UTC — Review 4 (new material + consistency) reported; all points incorporated

Review 4 (fresh agent; scripts and outputs in review_final/; ran 01:33–02:21 UTC) — verdict: "I could not
break any of the new material … There is no FATAL or SERIOUS finding; the one must-fix item is an
overstatement in §6.1 for the analytic class".
Its own checks (numbers from its outputs, which I read):
- r1_dk_ricci4d.py: independent 4D Ricci tensor (60 digits, 5-point stencils) of the metric built from
  dk_core.py: validation Kerr 1.41e-37, Kerr–Newman max|Ric − 2T_F|/max|Ric| = 1.26e-35; double Kerr sets A, B, C,
  6 points each: worst relative residual 6.26e-35; controls 1.6e-3…2.3e-3 (α + ρ²/1000), 1.65e-6…1.49e-4
  (g(K,η) × 1.001), 0.25…0.41 (wrong conformal factor); axis invariant g⁻¹(dX,dX)/(4X) → 1 on the unbounded
  rods and 2.12092220772, 1.79365038308, 1.38680512977 on the bounded rods ⇒ b = −0.375925498869531,
  −0.292126431709975, −0.163501316910359 (= values of verify_double_kerr.py).
- r2_lemma8_numeric.py: Lemma 8 on five Kerr–Newman sets (identity W = Vγ(η̂,η̂) to 2.3e-41; sup r³|dθ|_γ bounded;
  sup|μ|ϱ/x, sup|X/W − 1| ≈ 2m/r, sup|w|xϱ → 0; sup|α| ≈ const/r²; arc bound lhs/rhs ≤ 0.99984) and on the
  double-Kerr sets (sup ϱ²|α| = 3.2059 for set A).
- r3_maxwell_algebra.py: numeric version of Lemma 11 (a) (2000 random fields, residuals ≤ 4e-13; rank of dT = 5;
  300 solutions of T_F′ = T_F on the duality orbit; null fields rank 3).
- r4_script_audit.py: "(R2) = 0.0" is exact cancellation (independent stencil −2e-39); slack of (2) near the axis
  is tiny and positive (6.9e-6 … 9.9e-18); pole profile α − α_rod = ln cos(t/2).
Findings and what I changed in solution/solution.md:
- M1 (§6.1 overstated the analytic class: only "no component rotates" is proved there) → §6.1 rewritten;
  README bullet for Corollary C and status headline made explicit.
- M2 (what the rigidity citations deliver) → proof of Corollary C rewritten in three steps; one rotating
  component and one η suffice; no zeros of K on non-rotating components from (S1) (Structure Theorem 4.5:
  "the flow of K(0) is a translation along the ℝ factor"); Lemma 11 applied on a simply connected neighbourhood
  𝒪 of D ∪ E⁺; remarks (i)–(iii) after Corollary C (domain of η: quoted statement of Chruściel–Nguyen
  "generating a U(1) action on M"; if only on ⟨⟨M_ext⟩⟩ ∪ H₀⁺, analytic continuation). Added the Living Review
  §3.4.3 quote "Analytic multi–black-hole solutions with at least one rotating component are necessarily
  axisymmetric" (re-read in sources/1205.6112).
- M3 (hypotheses of Lemma 8) → statement now lists (S1), (S2), (S6)(b),(c); Remark (1) and §0.3 reworded.
- M4 ((S6)(c) too compressed) → four numbered steps: manifold, metric (invariant cut-off between γ and an
  invariant metric), hypotheses (Chruściel's (2.9)–(2.11) from O_∞(r⁻¹) decay), conclusion; re-read (2.9)–(2.11)
  and the proof of Lemma 2.5/Prop. 2.3 in sources/0710.3680.
- M5 (Lemma 11) → "oriented" added; ξ only needed near H; step (b) now proves "F non-null at some point of S₀";
  remark on L_KF reworded; cross-section renamed S₀, covector renamed λ.
- M6 (double-Kerr script) → §7 item 11 reworded (controls for (R1), (R2); direction-dependent pole limit
  ln cos(t/2); α → −∞ on horizon rods); dk_core.normalise_alpha now raises if the axis conditions are violated
  at working precision; verify_double_kerr.py asserts α(1e-3) < −5 and α(1e-6) < α(1e-3) − 6 on the horizon rods.
  Rerun: exit 0, "ALL DOUBLE-KERR CHECKS PASSED", output identical to the previous one except timing lines;
  verify_double_kerr.out replaced.
- C1 ((S1): Costa (3.14) is \overline{⟨⟨M_ext⟩⟩} ∩ I⁺(M_ext) = ℝ × \overline{S}; I checked the rendered pages
  review_final/pdfpages/costa_p9.png and cc_p18.png myself) → fixed, and (S1) now states D ∪ E⁺ = ℝ × Σ̄.
- C2 (self-contradictory sentence in §7 item 9) → item 9 (iii),(iv) rewritten. C3 (notation) → u_∞, ϱ in
  (N∞)/Lemma 8, axis arc of Lemma 10 renamed 𝒜₀, warning on notation added to §1.2. C4–C6 → done (§0.3;
  remark on e^{±iϑ}; derivation of the charges in Remark (3)).
- §7 item 10 now describes the fourth review; §0.2 has a "logical structure" paragraph; proof of Theorem B
  has a sentence justifying X > 0 on H_i∖𝒜.
Not independently re-reviewed: these last corrections.

## 2026-12-27 02:35:23 UTC — Delta review launched; arXiv sweep (search7)

- Launched a fifth, narrow review (fresh agent, writes only to review_delta/): only the passages changed since the
  fourth review's snapshot (diff review_delta/diff_0143_to_current.txt, 242 added / 120 removed lines; frozen copy
  review_delta/snapshot_solution_current.md): (S1), (S6)(c), Lemma 8 renaming, X > 0 on H_i, Remark (3) charges,
  Lemma 11 restated, Corollary C proof and remarks, §6.1, §0.3, §7 items 8–11.
- arXiv API sweep, 8 queries, 5 s spacing, no HTTP error (output sources/arxiv_search/search7.txt, finished
  02:35:04 UTC): au:Khuri AND au:Weinstein; cat:gr-qc AND all:"Majumdar-Papapetrou"; ti:"black hole uniqueness";
  all:"multi-black hole" AND all:electrovacuum; all:"singular harmonic maps" AND all:"Einstein-Maxwell";
  all:"multi-black-hole" AND all:equilibrium AND all:rotating; all:"symmetry inheritance" AND all:"Maxwell";
  all:"double-Kerr" AND all:strut.
  Result: newest Khuri–Weinstein entry is still 2611.02663 (2026-11-02); entries dated Nov–Dec 2026 in the
  Majumdar–Papapetrou query are 2612.37551 (eikonal resonances of black-hole binaries), 2611.41386 (comment on
  "black atoms and molecules"), 2611.24063 (long-lived QNM for multiple black holes) — judged from titles to be
  unrelated to the existence question; I did not open them. No new paper verifying (A1)–(A4) of 2609.11140 or
  settling the regular case was found.

## 2026-12-27 02:51:33 UTC — New control (T12): an exactly balanced but singular double-Kerr solution; small bookkeeping

- While the delta review runs: explored the second branch of the axis conditions of the double-Kerr family
  (branch of control (T11); scratch scripts scratch_t12/explore.py, balanced.py, balanced2.py). Along
  (b2, b3) = s (0.15, -0.10), rods (-3,-1,1,3.4), the strut parameter b(s) on that branch is
  +0.2886 (s = 4.75), +0.00208 (4.5), -0.2722 (4.25), -0.5373 (4.0), ..., -2.661 (2.0), and +0.591 (5.0),
  +1.264 (5.5), +2.074 (6.0); total mass negative throughout (-4.33 ... -6.93); root finding failed at s = 7.
- Secant root of b(s) = 0: s = 4.4981405564655990123, b_k = (-2.8808343839698586008, 0.67472108346983985185,
  -0.44981405564655990123, 4.4628567500040826499). There: omega equal on all three axis rods (deviation 7.9e-31),
  alpha = 0 on all three axis rods (max 1.4e-29 at 6 points) => no strut; det g = -rho^2 and (R1), (R2) hold
  (rel. residuals <= 8.6e-27, 1.8e-27, 0.0); asymptotically flat with M = -5.1283133, J = -1.8466747;
  X/rho^2 > 0 at the axis points, X > 0 on both horizon rods, Omega_1 = 5.213034431, Omega_2 = 1.38234698
  (constant to 1e-24). But: X <= 0 at 184 of 3000 random points (min X/rho^2 = -12.33 at (1.845, 2.072)),
  alpha > 0 at 106 of the remaining points (max 1.20476 at (3.934, 1.324)). A coarse map (balanced2.py) shows
  one region X <= 0, roughly 1 < rho < 3.75, -3 < z < 4, surrounded by a fringe with alpha > 0.
  Interpretation: a strut-free two-horizon solution exists as a formula but is not a regular exterior
  (negative mass, closed timelike curves) - consistent with Theorem B (and with the vacuum theorem of
  arXiv:2608.23325); it is also a control showing that the sign tests can fail.
- Added as test (T12) to solution/verify_double_kerr.py (with assertions: |b| < 1e-22, axis conditions,
  field equations at 4 points, X > 0 on rods/axis, M < 0, some X <= 0, some alpha > 0). Full rerun:
  exit 0, "ALL DOUBLE-KERR CHECKS PASSED", 89 s; output identical to the previous verify_double_kerr.out
  except the four timing lines and the new (T12) block; verify_double_kerr.out replaced.
  solution.md §7 item 11 and the §8 table row, and README (numerical-evidence paragraph, reproduction line)
  updated accordingly.
- Bookkeeping not logged before: README novelty bullet and solution.md §9 literature-search bullet now give
  both search dates (2026-12-26 and 2026-12-27) and mention the symmetry-inheritance search.
- Delta review (launched 02:34 UTC) still running at the time of this entry.

## 2026-12-27 03:41:10 UTC — Delta (5th) review reported; charged rotating two-black-hole test bed (in progress)

- Small fix not logged before: in (S6)(c) step (2) of solution.md the set of points of Sigma where K is timelike
  was called by the same script letter as the twist density of §2; renamed to Sigma_K.
- Delta review (fresh agent, 02:34–03:32 UTC, files in review_delta/: d1_remark3_charges.py/.out,
  d2_lemma11_stepb.py/.out, d3_lemma8_algebra.py/.out). Verdict (its words): "I could not break any of the changed
  passages: there is no FATAL and no SERIOUS finding. (S1), (S6)(c), Lemma 8, the X > 0 step, Remark (3),
  Lemma 11 and the three-step proof of Corollary C are mathematically correct, and every quotation I compared
  with the sources is verbatim with marked elisions."
  Findings to incorporate (all MINOR or cosmetic):
  1. Remark (ii) after Corollary C says "(C1) requires eta on a neighbourhood of D u E+"; (C1) actually asks for
     an R x U(1) action on M; and "hence on M by analyticity" in Step 2 presupposes eta on M.
  2. Step 2 uses (S1) and smoothness of H_c before (C1) is known to hold (formal: those statements do not use
     invariance of F under eta).
  3. Lemma 11 asks xi "defined in a neighbourhood of H"; cite Chrusciel–Costa Thm 4.13 for that.
  4. "commuting with K" and "K + Omega_0 eta" are not in the Chrusciel–Nguyen quotation; they come from
     Chrusciel–Costa Thm 4.14 (vacuum; lists "strongly causal"); quote Costa §7 and Chrusciel–Costa §7.1.
  5. §7 item 8 should say that the 4th reviewer examined the earlier proof of Corollary C.
  6. Lemma 8 / Remark (1): mention that the spherical topology of the components of the boundary of Sigma is used
     in (S6)(c) step (1).
  Cosmetic: notation warning (gamma, O, Z), two names for the same radius in Appendix A, comparability of
  radii in (S6)(c)(4), lift Z only for theta' > 0, §0.3 placement of Lemma 11, §6.1 "harmonicity of rho",
  "validated on Kerr 1.4e-37" is the better of two points (other 1.84e-36), Remark (1) omits (S4) for Lemma 7,
  a "cf. the log" pointer.
  Reviewer's own checks: Lemma 8 algebra re-derived with sympy (exact); Remark (3) on a three-centre
  Majumdar–Papapetrou solution (jumps of C exactly 2 m_i, fluxes 4 pi m_i cos/sin gamma, Ric = 2 T_F to 1e-192,
  wrong sign fails by 17.9); Lemma 11 step (b) with 4000 random trials (1e-13) and a control.
- Before editing I re-opened the sources for the quotations the reviewer proposed and confirmed them:
  Costa 0912.0834 §7 "Rotating horizons" ("... So the Rigidity Theorem, as presented in [8, Theorem 5.1],
  applies and establishes the existence of a R x U(1) subgroup of the isometry group of (M, g)");
  Chrusciel–Costa 0806.0016 Thm 4.13 ("there exists a neighborhood U of E and a Killing vector defined on U
  which is null on E"), Thm 4.14 (hypotheses include "strongly causal"; conclusion "on <<Mext>> u H0+, N complete,
  commuting, linearly independent Killing vector fields ... with 2 pi-periodic orbits"), §7.1 ("Theorem 4.14
  shows that the isometry group of (M, g) contains R x U(1)"); Chrusciel–Nguyen 1002.1737 §2 first paragraph
  (rendered page: "there exists on \bar M_ext a Killing vector field xi ...", page image
  review_final/pdfpages/cn_p2.png).
- New numerical test bed (scratch_ckerr/, to be installed in solution/ when the script passes): a CHARGED and
  ROTATING two-black-hole solution with a strut, obtained from the double-Kerr solution by the charging
  (Harrison-type) transformation of the Ernst potentials,
     eps' = (eps0 - c^2)/(1 - c^2 eps0),  Phi' = c (eps0 - 1)/(1 - c^2 eps0),   0 < c < 1.
  Everything was written down from memory and then verified from scratch; no source was consulted for the
  formulas (so no citation is given for them; the verification is what counts):
  * seed Ernst potential eps0 = det[M - 1]/det[M + 1] (every entry of the 2x2 matrix shifted),
    M_pq = (a_p r_p - a_q r_q)/(K_p - K_q), p in {1,3}, q in {2,4}, r_k = sqrt(rho^2 + (z - K_k)^2),
    a_k = (-1)^k (1 + i b_k)/(1 - i b_k): solves the vacuum Ernst equation to 5e-31 and Re eps0 = -g_tt of the
    Belinski–Zakharov metric of dk_core.py to 8e-31 (first attempt shifted only the diagonal entries: Re eps0
    + g_tt = 0.17, found and fixed);
  * f' = (1-c^2)^2 f0/|1 - c^2 eps0|^2;  d om' = (rho/f'^2)(-tau_z d rho + tau_rho dz),
    tau = grad Im eps' + 2 Im(conj(Phi') grad Phi');  G' = g'_rhorho = const |1 - c^2 eps0|^2/(1-c^2)^2 f_BZ;
    A_t = Re Phi', B = Im Phi', grad A_phi = (rho B_z/f' - om' A_t,rho, -rho B_rho/f' - om' A_t,z);
    X' = rho^2/f' - f' om'^2, g(K,eta) = f' om', alpha' = (1/2) ln(G' rho^2/X').
  * om' is obtained by quadrature of d om' from the axis; it has a simple pole on the ergosurfaces f' = 0;
    points inside an ergoregion are reached along a complex detour in z (first version of the detour gave
    garbage, max |Im om'| = 7.7e4; fixed by a geometric parametrisation with 32 subintervals: three different
    detours then agree to 15 digits and |Im om'| ~ 1e-24).
  * the axis conditions must be re-solved after charging: with the vacuum values of (b1, b4) om' vanishes on the
    two unbounded rods but equals 0.0791 on the bounded rod; re-solved by continuation in c = 0.1, ..., 0.5.
  * 4D check (finite differences, 50 digits): rel. |Ric - 2 T_F| <= 3.2e-27, d*F = 0 to 1.0e-30 at 8 points
    (2 inside an ergoregion), |Ric|/scale 0.0055–0.077 (so the test is not vacuous); with the opposite sign in
    grad A_phi the residuals are 0.23, 0.22 (negative control).
  * solution used: rods (-3,-1,1,3.4), b2 = 0.15, b3 = -0.10, c = 0.5:
    b1 = -0.3371293398082975511322841, b4 = 0.3061340541204528675573124; alpha' = 0 on both unbounded rods
    (1e-31), alpha' = b' = -0.375191227304935 on the bounded rod; M = 4.2013 (R = 1e5 value), Q/M = 0.8,
    J = 4.247; Omega_1 = 0.03864643981, Omega_2 = 0.03238744278; electric charges of the components
    1.5577 (lower), 1.8035 (upper), magnetic charges -/+ 0.0582 (sum 7e-32).
  * first full run of verify_charged_double_kerr.py failed at one assertion: sum of the component charges
    3.361249964 vs. "asymptotic" Q = 3.361108743 (tolerance 1e-4). Not an error of the solution: -R Re Phi' at
    R = 1e5 equals Q - Q M/R + ... = Q - 1.412e-4, exactly the observed difference. Fixed by extrapolating in
    1/R with the two radii R, 2R (script copy before the change: scratch_ckerr/verify_charged_double_kerr.v1.py;
    its output scratch_ckerr/vcdk.out); rerun started 03:39 UTC (scratch_ckerr/vcdk2.out).
- status.json updated at 03:40:21 UTC.

## 2026-12-27 04:04:43 UTC — Delta-review fixes applied; charged double-Kerr test installed in solution/

- solution.md (copy before these edits: review_delta/solution_before_delta_fixes.md). Edits made in response
  to the fifth review:
  * Corollary C, Step 1 rewritten: the conclusion of the rigidity theorem is now stated in the form "Killing
    field eta of (M, g), 2 pi-periodic, generating with K an R x U(1) group of isometries", with four quoted
    statements (Costa §7 "Rotating horizons"; Chrusciel–Nguyen §2 first paragraph, now quoted in full with the
    formulas; Chrusciel–Costa Thm 4.14 and §7.1; Living Review §3.3.1, §3.4.3).
  * Step 2: sentence added that (S1) and the smoothness of the components involve neither eta nor L_eta F = 0;
    the horizon Killing field xi_c of the charged component is named and its source quoted (Chrusciel–Nguyen;
    Chrusciel–Costa Thm 4.13 "there exists a neighborhood U of E and a Killing vector defined on U which is null
    on E"); "hence on M" now justified by analyticity and connectedness of M.
  * Remark (i) rewritten with three caveats: (alpha) [K, eta] = 0 is implicit in the quoted statements (Carter's
    commutation theorem mentioned, not opened, not used); (beta) Chrusciel–Costa Thm 4.14 assumes strong causality
    of (M, g), which the cited authors do not restate when applying it to I+-regular spacetimes (quote of the
    first sentence of their §5); a reader may add strong causality to the hypotheses of Corollary C;
    (gamma) the electrovacuum rigidity theorem is "[8, Theorem 5.1]" of Costa's sentence = Chrusciel,
    gr-qc/9610010 (identified in Costa's reference list; not opened).
  * Remark (ii) rewritten: (C1) asks for an action on M and the electrovacuum citations provide that; the
    Chrusciel–Costa form (on <<M_ext>> u H0+) is discussed as a variant (M may be replaced by an invariant
    neighbourhood M' of D u E+: D and E+ unchanged since timelike curves from M_ext to points of D u E+ stay in D).
  * Remark (iii): Costa's standing assumption (2.11) ("invariant under the flow of the relevant Killing vectors")
    re-read in the source; for the existence of eta it can only mean invariance under K; sentence added.
  * Lemma 11: xi may be defined on one side of H only (the proof uses xi on H and antisymmetry of grad xi at H).
  * Lemma 8: parenthetical now mentions the spherical topology of the components of the boundary of Sigma
    (used in (S6)(c) step (1)); the lifted vector is called c_h and is defined for theta' > 0 only.
  * Remark (1) after Theorem B: (S4) is also used in Lemma 7 and in (S6)(c).
  * (S6)(c)(4): Chrusciel's Prop. 2.2 uses his adapted chart (2.14) (re-read: it differs from a rotation of the
    given chart by o(r^{1/2}) terms), so its radius is r(1 + o(1)).
  * §0.3: Lemma 11 moved out of the list "given (S1)–(S6)". Notation warning corrected (gamma, O-script).
    "cf. the log" replaced by a pointer to §7 item 1. §6.1: "harmonicity of rho" added. Appendix A,
    Proposition A.2: radius called varrho throughout. §7 item 8, item 9 (iii), item 10 (fifth review described;
    the Kerr validation figure of the fourth reviewer given as "<= 1.9e-36 at two points").
- New §7 item 12, §8 table row and run line, §0.3 bullet, and a paragraph in the list of facts not looked up:
  the charged double-Kerr test bed. README: evidence paragraph, reproduction line, reviewer directories,
  sources (sections used), limitations (rigidity citation; five reviews; what is author-checked only), novelty
  (the vacuum case of Theorem B is arXiv:2608.23325; the inequality is HKWX's).
- solution/cdk_core.py and solution/verify_charged_double_kerr.py installed (from scratch_ckerr/). Changes with
  respect to the first full run: M, Q, J extrapolated in 1/R from R = 1e5 and 2e5; charge signs fixed by the
  total charge; new check that om' inside the ergoregions does not depend on the complex path (three detours).
  A first attempt to time the run with /usr/bin/time failed (no such program; exit 127; nothing was run);
  rerun with shell timing: exit 0, wall 433 s, "ALL CHARGED DOUBLE-KERR CHECKS PASSED";
  output saved as solution/verify_charged_double_kerr.out. It is identical (apart from timing lines and the
  new path-independence lines) to the scratch run scratch_ckerr/vcdk2.out. Numbers:
    (C0) Ernst residual 5.32e-31; |Re eps0 + g_tt| <= 8.14e-31; om' vs Belinski–Zakharov 4.44e-29.
    (C1) b1 = -0.3371293398082975511322841, b4 = 0.3061340541204528675573124, residuals (0.0, -1.58e-30).
    (C2) 4D: rel. |Ric - 2 T_F| <= 3.2e-27, d*F <= 1.01e-30 at 8 points (2 in an ergoregion), |Ric|/scale
         0.00553–0.077; negative control 0.231, 0.222 / 0.136, 0.114.
    (C3) 36 points (6 in an ergoregion): R1 4e-22, R2 4.5e-20, R3 2.3e-25, dpsi 1.4e-25, dAphi 6.8e-26,
         R4 7e-26, L2 6.5e-23; min normalised slack of inequality (2) 2.86e-07; calU in [6.12e-4, 56.1],
         calT in [2.17e-7, 0.0674], calE in [3.02e-4, 0.742].
    (C4) alpha' = 0 on unbounded rods (<= 2.1e-31), b' = -0.375191227304935 on the bounded rod.
    (C5) M = 4.201562449, Q = 3.361249961 (Q/M = 0.8000000005), J = 4.247265717.
    (C6) Omega_1 = 0.03864643981, Omega_2 = 0.03238744278; component 1 (lower): Q_e = 1.557726648,
         Q_m = 0.05819990975; component 2 (upper): Q_e = 1.803523316, Q_m = -0.05819990975; sum of electric
         charges - Q = 2.26e-9; sum of magnetic charges -7.4e-32.
    (C7) 360 points, 54 in ergoregions: min X'/rho^2 = 1.73407, max alpha' = -4.1161e-07 at (0.02209, -8.309),
         max alpha' in ergoregions -0.785985, max |Im om'| = 1.59e-25; path independence 1.23e-31.
    (C8) z_m = -0.0123353365876; alpha'_rhorho(0,z) = -0.745115444503, +0.0178048272135, -0.390195166929
         (bounded rod, z = -0.6, z_m, 0.5) and -0.154572248235 (unbounded rod, z = 4.4), each equal to
         -f'^2 + 4 e^{2f}(chi_2^2 + psi_2^2) to the 12 digits printed.
  Observation recorded for completeness: on the axis e^{2 alpha'} = G' rho^2/X' = const * f_BZ * f0, the same
  expression as for the seed, so for fixed seed parameters the strut value is unchanged by the charging
  transformation; b' differs from the vacuum value -0.3759 of item 11 (same rods and b2, b3) only because
  (b1, b4) are re-solved. No scan in c was made (it would not be informative for this reason).

## 2026-12-27 04:08:24 UTC — Sixth review launched; consistency rerun started

- Sixth review (fresh agent, launched about 04:06 UTC, working directory review_six/): scope = every hunk of
  review_six/diff_before_delta_fixes_to_current.txt (the edits made after the fifth review, including the new
  §7 item 12), an independent audit of solution/cdk_core.py and verify_charged_double_kerr.py (own 4D
  Einstein–Maxwell check, strut value from the invariant g^{-1}(dX,dX)/(4X), angular velocities / charges by an
  independent method, search for vacuous tests), and the consistency of README.md and status.json with
  solution.md. Snapshot given to the reviewer: review_six/snapshot_solution_for_review6.md.
  solution.md is not edited while the review runs.
- Started a rerun of the ten older verification scripts (nice 10) into scratch_final/ to compare with the saved
  outputs.
- Re-read while waiting (sources/0806.0016): where strong causality enters in Chrusciel–Costa. Prop. 4.1,
  Prop. 4.3 and Thm 4.11 each assume "either [closure of] <<Mext>> n I+(Mext) is strongly causal, or there
  exists in <<Mext>> a spacelike hypersurface ... achronal ... whose boundary is the cross-section" — the second
  alternative is what I+-regularity provides (in the proof of Prop. 4.1 the other horizon components are removed
  from the manifold first). Thm 4.14 lists, in addition, "strongly causal" for (M, g) in its first line; I could
  not locate where the proof given there needs it. To be added to Remark (i)(beta) after the review.
- Re-read the abstracts of Hennig 1906.04847 ("Exact candidate solutions were constructed, but it is unclear
  whether they are physically acceptable") and 2604.12134 (April 2026: the balance problem for charged rotating
  configurations is stated as open). To be mentioned in §9: Theorem B excludes regular I+-regular candidates.

## 2026-12-27 04:15:46 UTC — Consistency rerun of the ten older scripts

- All ten scripts rerun from solution/ (nice 10; outputs in scratch_final/): exit 0 each; wall times
  verify_reduction 19 s, verify_identity 6 s, verify_barrier 2 s, verify_gnc 27 s, verify_kn 144 s,
  verify_kn_axis 29 s, verify_weyl 37 s, verify_double_kerr 81 s, verify_mp 6 s, verify_maxwell_invariance 16 s.
  Each output is identical to the saved solution/*.out except for timing lines; nothing on stderr.
  (verify_charged_double_kerr.py was run from solution/ at 03:54–04:02 UTC, see the previous entry.)

## 2026-12-27 04:48:37 UTC — Scan of further charged double-Kerr parameter sets (scratch), while the sixth review runs

- scratch_ckerr/scan_sets.py (reuses the worker functions of solution/verify_charged_double_kerr.py), 30 digits,
  6 processes, nice 10; output scratch_ckerr/scan_sets.out:
  S1 rods (-3,-1,1,3.4), b2,b3 = 0.15,-0.10, c = 0.8: b1 = -0.303837509584965129, b4 = 0.275190400147749344
     (axis residuals 7.9e-31, 4.7e-30); alpha' = 1.2e-31 on both unbounded rods, b' = -0.371192729015 on the
     bounded rod; M = 11.241559, Q = 10.9673747 (Q/M = 0.975609762 = 2c/(1+c^2)), J = 10.4030118;
     Omega = 0.00832251228, 0.00691456247; 4D residuals 2.3e-32, 3.1e-30 (Einstein), 4.8e-32, 1.9e-30 (Maxwell);
     120 points (17 in ergoregions): min X'/rho^2 = 1.70552, max alpha' = -1.30e-05.
  S2 rods (-3,-1,1,3), b2 = b3 = 0.1 (counter-rotating), c = 0.5: b1 = b4 = -0.0330393266371166365;
     b' = -0.29212643171; M = 3.35543256, Q = 2.68434605, J = 2.3e-28; Omega = +-0.00923047216;
     4D residuals 1.2e-33, 2.2e-30 / 2.8e-33, 6.4e-31; 120 points (3 in ergoregions): min X'/rho^2 = 1.55962,
     max alpha' = -9.27e-06.
  S3 rods (-2,-1,1.5,4), b2,b3 = 0.1,0.2, c = 0.3: b1 = 0.087009383760812081, b4 = -0.18359259431474834;
     b' = -0.163503097661; M = 2.21047882, Q = 1.21677733, J = -1.00438087; Omega = 1.15263803e-5, -0.047301069;
     4D residuals 1.7e-33, 6.9e-30 / 5.7e-33, 3.3e-30; 120 points (9 in ergoregions): min X'/rho^2 = 1.52469,
     max alpha' = -9.44e-06, max |Im om'| = 1.2e-17.
  In all three: b' < 0, alpha' <= 0 at every sampled point, X' > 0.
  S4 (faster rotation) FAILED twice and was dropped: with b2,b3 = 0.45,-0.30 the vacuum axis conditions were not
  solved by the root finder (the vacuum scan of family A in verify_double_kerr.py stops at 1.75 x (0.15,-0.10));
  with b2,b3 = 0.2625,-0.175 (continuation in the rotation parameters, 7 steps) the vacuum step succeeded but the
  continuation in c (steps of 0.15 up to c = 0.6) diverged ("Could not find root within given tolerance",
  residual 1e13). Not pursued (no conclusion drawn from it).
- A cleaned version without S4, with assertions and a comparison with the vacuum strut value, was written to
  solution/scan_charged_double_kerr.py and started at 04:48 UTC (output to be saved as
  solution/scan_charged_double_kerr.out if it passes).

## 2026-12-27 05:07:32 UTC — Scan installed; why the fast-rotation set failed

- solution/scan_charged_double_kerr.py run from solution/ (nice 5, while the reviewer's jobs were running):
  exit 0, wall 776 s, "ALL SCAN CHECKS PASSED"; output saved as solution/scan_charged_double_kerr.out. Same numbers
  as the scratch run for S1–S3, plus the vacuum strut values for the same rods and rotation parameters:
  S1: b' = -0.371192729015 (vacuum -0.37592549887); S2: b' = -0.29212643171 (vacuum -0.29212643171, and the
  vacuum (b1, b4) = (-0.0330393266371166365, -0.0330393266371166365) are unchanged); S3: b' = -0.163503097661
  (vacuum -0.16350131691).
- Diagnosis of the failed set S4 (scratch_ckerr/s4_diag.py): for rods (-3,-1,1,3.4), b2,b3 = 0.2625,-0.175 the
  vacuum solution (b1, b4) = (-0.857095503265, 0.802616035601) has f' < 0 on parts of BOTH legs of the
  quadrature path used for the axis residuals (on z = 0 for 0.4 <= rho <= ..., min f' = -0.093; on rho = 3,
  min f' = -0.052), and the same for c = 0.3, 0.6: the two ergoregions have merged into one that surrounds both
  holes, the real quadrature path of cdk_core.axis_residuals crosses the ergosurface (where d om' has a pole),
  and the residual function is meaningless there. So the failure is a limitation of the path used in
  axis_residuals (no complex detour there), not information about the solution. Not pursued.
- status.json updated at 04:56:57 UTC.

## 2026-12-27 05:40:07 UTC — Sixth review reported (05:24 UTC); detour quadrature found fragile, replaced

- The sixth review (fresh agent; brief: every passage changed after the fifth review + independent audit of the
  charged test bed with its own code; its scripts and outputs are in review_six/) reported at about 05:24 UTC:
  **no FATAL, no SERIOUS; 8 MINOR, 5 COSMETIC**. "I could not break the changed text or the charged test bed."
  Independent confirmations (reviewer's own code, not using my LocalFields): my script rerun with 6 workers gives
  identical output (527 s); 4D Einstein–Maxwell residuals <= 5.1e-48 at 9 points (4 in ergoregions), validated on
  Kerr–Newman to 1.5e-50, controls fail as they should; axis conditions re-solved with other paths (b1, b4 agree
  to 5e-27, 2.3e-26); conical-singularity invariant g^{-1}(dX,dX)/(4X) -> 1 on the unbounded rods (8.8e-42) and
  e^{-2b} = 2.117809827876278, b = -0.37519122730493506 on the bounded rod; c = 0 detours vs closed form <= 5.2e-25;
  closedness of d om' 5.4e-52; X at 108 grid points inside both ergoregions: min 2.11, |Im| <= 2.7e-26, agreement
  with my om' at 27 points to 5.9e-25; X continuous across the ergosurface on 6 rows (jump proportional to the
  distance; g_tphi -> -rho_e); Omega_1 = 0.0386464398120, Omega_2 = 0.0323874427773 (spread <= 8e-16); surface
  gravities kappa_1 = 0.06814467, kappa_2 = 0.06504592, constant to 2e-11 (both horizons non-degenerate); flux
  integrals Q_e = 1.80352331596, 1.55772664776, Q_m = -/+0.0581999097544 (sum = enclosing flux to 1.2e-26);
  M = 4.20156245464, Q = 3.36124996372, J = 4.24726572197 (three-radius extrapolation); Corollary D formula to
  13 digits at 3 points; min |det[M+1]| = 6.57 and min |1 - c^2 eps0| = 0.814 on 42202 grid points (no singularity
  of the potentials found); scan set S1 spot-checked (b' = -0.371192729014573, 4D residual 7e-51). All quotations
  verbatim; Corollary C Steps 1–3 complete given the citations; Lemma 11 and its application correct.
  Not checked by reviewer 6: proofs of the cited theorems; text outside the diff hunks; a re-implementation of
  (C3); scan sets S2, S3; the arXiv search.
- MINOR findings: (1) the 4D test (C2) cannot see an additive constant in om' (shifting om' by 1.2345 leaves the
  residuals <= 2.7e-48 while X changes sign), so it validates f', d om', G', A but not the complex-detour
  quadrature or the axis conditions; (2) cdk_core.py's header claimed a continuity check of X' across the
  ergosurface that the script did not contain; (3) "real to 2e-25" holds at the 54 random points only; at the (C6)
  near-horizon points |Im| was up to 4.02e-12 and my om' at (1e-6, -2.0) was off by 1.3e-11 (relative 5e-13), at
  (1e-6, 2.2) by 6.7e-14 (no printed digit affected); (4) "validated from scratch against the four-dimensional
  field equations" was not true of the vacuum family as far as the scripts in solution/ go; (5) Remark (1): Lemma 10
  also uses (S4) (K null at the poles) — or argue without it; (6) Remark (ii): the bridging argument needs an
  invariant neighbourhood that is not constructed — weaken to a sketch; (7) README: "<= 0 everywhere" is a
  sampled statement, and "no in the analytic class" drops qualifiers; (8) stale/misordered statements in
  status.json, README, section 7 item 9(iii); scan script not yet listed. COSMETIC: sign of om' = -g_tphi/g_tt;
  control residuals 0.23, 0.22 / 0.14, 0.11 rather than "0.2"; notation clashes (calO, D, f'); a third unopened
  result ([8, Thm 5.1]); printed-but-not-asserted quantities; "dependency gaps" wording.
- My own follow-up of (2), (3) (scratch_ckerr/xcont.py): with the OLD detour (real rho, imaginary offset in z
  only, 32 uniform subintervals) the value of X' at 1 % inside the ergosurface on the rows z = -2 and z = 2.2
  (middles of the horizon rods) had |Im om'| = 1.3e-5 / 3.0e-5, and at relative distance 1e-4, 1e-6 inside the
  values were garbage (X = -5603, 2.5e7), while the outside values (real path) converged. Cause: on those rows the
  ergosurface is nearly vertical (rho_E'(z) ~ 0), so the 2-plane of the detour (real rho, imaginary z-offset)
  nearly contains the complexified pole curve, and for end points close to the ergosurface the path passes at
  distance O(delta) from the pole with too coarse break points. The 54 random ergoregion points of (C7) and all
  printed digits were not affected (reviewer's independent values agree to 5.9e-25 at 27 points), but the method
  was fragile.
- Fix (scratch_ckerr/new/cdk_core.py, not yet installed): (a) the last leg is displaced by i e(s) d with a real
  unit vector d chosen among (0,1), (1,1)/sqrt2, (-1,1)/sqrt2, (1,0) as the most transversal one to the
  ergosurface at the crossing points of the real leg (|n.d| maximal; rank 1 = second best, used for the
  path-independence test); Re(rho^2 + (z-K)^2) stays > 0 for |amp| < 1, so no branch of the square roots is
  crossed; (b) break points graded geometrically towards the end point, depth from |f'| at the end point;
  (c) the detour quadrature is repeated with n = 16, 32, ... subintervals until two successive results agree to
  1e-22 (relative), otherwise an error is raised; (d) the detour is also used if f' < 0.05 somewhere on the real
  leg (near misses). First test (scratch_ckerr/new/xcont2.py; rows z = -2, 2.2, -1.4, 3.0; delta = 1e-2, 1e-4,
  1e-6): X' inside vs outside
      z = -2:   19.9818104315 / 20.0743947871 (jump -0.092584356), 20.0274562140 / 20.0283820645 (-9.2585053e-4),
                20.0279144916 / 20.0279237501 (-9.2585053e-6);  |Im om'| 4.0e-32, 9.2e-29, 1.8e-24
      z = 2.2:  jumps -0.09064412, -9.0644738e-4, -9.0644738e-6;  |Im om'| 2.1e-32, 2.4e-29, 5.3e-24
      z = -1.4: jumps -0.12500071, -1.2500202e-3, -1.2500202e-5;  |Im om'| 8.3e-29, 7.4e-27, 9.5e-26
      z = 3.0:  jumps -0.068867159, -6.8868009e-4, (third still running when this was written)
  i.e. X' is continuous across the ergosurface, the jump is proportional to delta, as the reviewer found.
- Script changes in progress (scratch copy): (C0) three ergoregion points added to the c = 0 comparison with the
  closed form; (C1) assertion that the fixed legs of the paths stay outside the ergoregions; (C2) the same 4D test
  for the vacuum seed (c = 0); (C5) three-radius extrapolation, dipole/J/X' assertions; (C6) |Im| asserted;
  (C7) path independence at 12 points with 3 paths (two displacement directions), max alpha' over ergoregion
  points asserted < 0; new (C9) continuity of X' and g(K,eta) across the ergosurfaces; (C8) z_m asserted to be
  the maximum of f on the rod. Full test run started at 05:39 UTC.
- status.json updated at 05:34:42 UTC (sixth review outcome; ordering of the control sentence fixed).

## 2026-12-27 06:05:07 UTC — Citation search finds new relevant literature (Nov–Dec 2026) that the keyword searches had missed

- While the charged scripts were rerunning I queried INSPIRE-HEP (allowed source; generic User-Agent; 4 s between
  requests) for papers citing the two HKWX papers. Files in sources/inspire_search/:
  record_2609.11140.json (INSPIRE recid 3202292, citation_count 3), record_2608.23325.json (recid 3195164,
  citation_count 8), citing_3202292.json, citing_3195164.json (queries q=refersto:recid:<n>; a first attempt with
  q=refersto:arxiv:<id> was not parsed as intended and returned 25505 unrelated hits — files refersto_*.json, ignore).
- Papers citing arXiv:2609.11140 (electrovacuum): 2612.05196 (Bahamonde, static three-black-hole equilibria in an
  external magnetic field, 2026-12-03), 2611.02663 (HKWX first law; already in task.md), 2611.03766 (below).
  Papers citing arXiv:2608.23325 (vacuum): 2612.32747, 2611.31019, 2611.16853, 2611.15637, 2611.03766, 2610.34555,
  2609.11140, 2501.15093.
- **None of 2612.32747, 2611.16853, 2611.03766, 2611.15637, 2612.05196 had been returned by my 29 arXiv keyword
  queries of 26–27 December** (checked with grep over sources/arxiv_search/search1-7.txt): the queries were built
  around "multi-black-hole / balance / Majumdar–Papapetrou / harmonic map" and did not contain "rigidity",
  "extension of symmetry" or "smooth stationary". Lesson: citation searches are needed in addition to keywords.
- Downloaded (each into its own directory under sources/, converted with scripts/pdf2txt.py, read with python3 -I):
  * **arXiv:2612.32747, S. Alexakis, "Extension of Symmetry and the Uniqueness of Black Holes" (v1, 20 Dec 2026,
    73 pp.)**. Theorem 1.2 there: a smooth, globally hyperbolic, asymptotically flat, stationary VACUUM spacetime
    whose bifurcate event-horizon components are ALL rotating and non-degenerate, with g^{-1}(dX,dX) != 0 on
    {X = 0} in the d.o.c. (X = g(T,T); condition (E)) and "no islands of ergoregion", "admits a rotational Killing
    field Z throughout the black hole exterior region". Corollary 1.2: with arXiv:2608.23325 (reference [24] there)
    "there is no stationary vacuum black hole with Lambda = 0 and more than one nondegenerate rotating bifurcate
    event horizon". Section 4 explains "in brief" how the extension argument carries over to Einstein–matter
    systems of wave type, Maxwell fields included, and states Theorem 4.1 for a CONNECTED horizon (Kerr or
    Kerr–Newman); the multi-component electrovacuum case is not stated as a theorem. The introduction describes
    the HKWX result as excluding "regular equilibrium configurations with several nondegenerate horizons, in the
    setting of electrovacuum spacetimes which have both Killing fields T and Z" (without mentioning that the
    electrovacuum HKWX theorem is conditional on the asymptotic/analyticity hypotheses). The paper states that AI
    was used in writing it and that one proof in Section 4 (Theorem 4.2, matter jets on the horizon) is
    "AI-generated ... without verifying all claims". I have NOT checked its proofs.
  * arXiv:2611.03766, Huang–Li–Zhu, "Nonexistence of Multiple Black Holes in Stationary Analytic Vacuum
    spacetimes" (2 Nov 2026): analytic vacuum, excludes non-rotating degenerate components; uses the vacuum HKWX
    theorem as a black box; Remark 1.8 says of the electrovacuum HKWX paper that its hypothesis on degenerate
    components (J_i != 0 or Q_i != 0) can be removed by I+-regularity through the relation
    (8 pi J_i)^2 + (4 pi Q_i^2)^2 = A_i^2 of Hennig–Cederbaum–Ansorg.
  * arXiv:2611.16853, Huang–Li–Li–Zhu, "The uniqueness of smooth stationary black holes" (12 Nov 2026): smooth
    vacuum, a single rotating non-degenerate black hole, via a Harrison transformation and an area–charge
    inequality. arXiv:2609.23872 and arXiv:2610.09729 (A. F. Radu; smooth vacuum, single black hole; nontrapping
    resp. small ADM angular momentum): first pages read only.
  * arXiv:2611.15637, D. Min, "Determinant Identities and Branch Selection in the Stationary Multi-Horizon
    Balance Problem" (11 Nov 2026; vacuum Hennig–Neugebauer candidate family); arXiv:2612.05196 (Bahamonde;
    not asymptotically flat): abstracts only so far.
- New arXiv keyword sweep with the missing vocabulary (sources/arxiv_search/search8.txt, 12 queries, finished
  06:02:42 UTC): returns the same papers (2612.32747, 2611.16853, 2610.09729, 2609.23872, 2611.03766,
  2611.15637) and nothing else relevant; still no paper verifying (A1)–(A4) of arXiv:2609.11140.
- **Consequences for this work.** (1) No overlap with Theorem B / Lemma 4 / Lemma 11: all of these papers use the
  HKWX theorems as black boxes; none verifies the hypotheses of the electrovacuum HKWX theorem or treats the
  boundary behaviour of alpha. Theorem B is exactly the axisymmetric electrovacuum input they presuppose.
  (2) My statements "rigidity without analyticity is open" are out of date and must be rewritten: for vacuum
  and all components rotating and non-degenerate there is now a (very recent, unrefereed) proof; for
  electrovacuum only a sketch for a connected horizon. (3) If the conclusion of Alexakis' Theorem 1.2 holds in
  electrovacuum with several components (rotational Killing field on the exterior, commuting with T, preserving
  F), then Theorem B excludes smooth, non-analytic configurations all of whose components are rotating and
  non-degenerate. I will record this as a conditional remark, not as a result of mine.
- Charged scripts: the new quadrature passed the full test (scratch_ckerr/new/, 711 s under load), was installed
  in solution/ at 05:53 UTC (backups of the previous versions and outputs in scratch_ckerr/old_installed/), and
  solution/verify_charged_double_kerr.py was rerun from solution/: exit 0, wall 608 s, "ALL CHARGED DOUBLE-KERR
  CHECKS PASSED", output identical to the scratch test up to timing lines; saved as
  solution/verify_charged_double_kerr.out. New numbers: (C0) 7 points, 3 inside an ergoregion, quadrature vs
  closed form 2.58e-25, |Im| 3.5e-31; (C1) min f' on the fixed legs 0.1556; (C2) unchanged (3.2e-27, 1.01e-30;
  controls 0.231, 0.222 / 0.136, 0.114) plus vacuum seed |Ric| <= 2.64e-30 at 5 points (2 in an ergoregion);
  (C5) three-radius extrapolation M = 4.201562455, Q = 3.361249964, J = 4.247265722 (reviewer 6: 4.20156245464,
  3.36124996372, 4.24726572197); (C6) |Im om'| <= 1.69e-31, 4.9e-31 (before: 4.02e-12, 7.96e-14), Omega
  unchanged, sum of electric charges - Q = 1.64e-14 (before 2.26e-9); (C7) 128 of 360 points now use the complex
  path (54 inside the ergoregions), max |Im om'| = 2.32e-28, min X'/rho^2 = 1.73407, max alpha' = -4.1161e-07
  (unchanged), path independence at 12 points x 3 paths (4 different directions): 9.05e-31; (C9) new:
  differences of X' across the ergosurface -0.092584356, -9.2585053e-4, -9.2585053e-6 (z = -2);
  -0.09064412, -9.0644738e-4, -9.0644738e-6 (z = 2.2); -0.12500071, -1.2500202e-3, -1.2500202e-5 (z = -1.4);
  -0.068867159, -6.8868009e-4, -6.8868009e-6 (z = 3.0); g(K,eta) -> -rho_E; |Im om'|/|om'| <= 6.9e-31;
  (C8) unchanged, z_m is the only local extremum on a 399-point grid.
- SUSPECTED ERROR in the first scan output (solution/scan_charged_double_kerr.out of 05:07 UTC, not yet used in
  solution.md): set S3 printed Omega_1 = 1.15263803e-5, while the vacuum seed has Omega_1 = -0.00835 and the
  charging transformation rescales Omega by about (1-c^2)^2 = 0.83; the value was computed with the old detour
  on the row through the middle of the lower horizon rod, exactly where that detour fails. The scan script now
  evaluates om' at three points of each horizon rod and asserts constancy and |Im| < 1e-20; rerun in progress
  (started after the main script, about 06:03 UTC).

## 2026-12-27 06:17:21 UTC — Old scan output withdrawn; further citation searches; scan relaunched

- Confirmed with the new quadrature (scratch_ckerr/new/s3_omega.py): for scan set S3, om' at rho = 1e-6 on three
  points of each horizon rod is -146.3907002, -146.3906993, -146.3907000 (lower rod) and -21.17552783 (upper rod, 3
  points agreeing to 1e-10), |Im| <= 2.2e-31, i.e. Omega_1 = -0.006831035, Omega_2 = -0.04722432. The first scan
  output (05:07 UTC, old detour) had printed Omega_1 = 1.15263803e-5 and Omega_2 = -0.047301069 for S3: BOTH WRONG
  (the first grossly, the second in the third digit). The strut values b', M, Q, J, the axis values and the 4D
  residuals of that output do not depend on the detour. The old file solution/scan_charged_double_kerr.out has been
  removed from solution/ (copy kept in scratch_ckerr/old_installed/); none of its numbers had been used in
  solution.md or README.md; status.json and the log entries of 04:48 and 05:07 UTC quote b' values only, plus the
  Omega values in the log, which are superseded by this entry.
- First rerun of the scan with the hardened script failed at once on my own new assertion "min f' on the fixed
  legs > 0.1" for S1 (c = 0.8): there f' is small but positive in the whole near zone (min 0.0630 on the leg
  z = z_start, 0.0465 on the leg rho = 3; S2: 0.255, 0.219; S3: 0.327, 0.299; scratch_ckerr/new/fleg_check.py).
  The legs do not enter an ergoregion; threshold changed to 0.02 (printed), scan relaunched at 06:12:42 UTC.
- More citation searches (INSPIRE, sources/inspire_search/): papers citing arXiv:2611.02663 (1: 2612.05196),
  arXiv:2606.28232 (8, all on Bertotti–Robinson/magnetised backgrounds or higher dimensions), arXiv:2611.03766 (2:
  2612.32747, 2611.16853), arXiv:2611.16853 (2: 2612.32747 and a paper on Love numbers), arXiv:2612.32747 (0), and
  the 50 most recent papers citing the Living Review arXiv:1205.6112 since July 2026: nothing else on the
  stationary multi-black-hole problem.
- solution.md: new Remark (iv) after Corollary C, new item 4 in section 0.1, rewritten "Not covered" bullet and
  last paragraph of section 6.1, new bullets in section 9, references 13–16, item 9 (v) of section 7; Lemma 10: the
  (S4)-free argument for g(K,K) = 0 at the poles now uses only that no two points of E+ are timelike related.
  README: new section "Newer literature"; status.json updated at 06:07:37 UTC (novelty, open issue on the smooth class).

## 2026-12-27 06:21:19 UTC — Two further reviews launched (seventh: whole proof chain; eighth: new literature and numerics)

- Seventh review (fresh agent, directory review_seven/): cold read of the complete proof chain (sections 0–6, Appendices
  A–D) in one pass, plus the passages changed today that nobody has reviewed (Lemma 10 parenthetical, Remark (1),
  Remark (ii), logic of Remark (iv), section 0.1 item 4, section 0.3, section 6.1, notation warning), and a hunt for
  overstatements in section 0, section 6.1 and README.
- Eighth review (fresh agent, directory review_lit/): (A) every statement about the newly found literature against
  the downloaded papers (in particular: does arXiv:2612.32747 contain a multi-component electrovacuum statement? any
  overlap with Theorem B, Lemma 4, Lemma 11, Corollary C? has (A1)–(A4) been verified anywhere?), plus an
  independent search for missed work (arXiv/INSPIRE only, rate-limited); (B) audit of the new complex-path
  quadrature and of the new tests, comparison of every number of section 7 item 12 with the .out file, spot checks
  with independent code; (C) consistency of README, status.json and solution.md.
- Meanwhile: scan rerun in progress (started 06:12:42 UTC).

### 2026-12-27 06:41 UTC — third scan run failed on a too tight assertion (genuine O(ρ²) effect, not a quadrature error); fourth run started; arXiv:1802.09915 read

* Scan run 3 (`scratch_ckerr/scan_solution_run3.{out,err,time}`, started 06:12:42 UTC from `solution/`):
  S1 and S2 passed (S1: b1 = -0.303837509584965129, b4 = 0.275190400147749344, b' = -0.371192729015,
  M = 11.2415591, Q = 10.9673747, J = 10.4030119, Omega = 0.00832251233, 0.00691456332, spread 5.5e-12,
  17 of 120 points in an ergoregion, max alpha' = -1.30e-05, min X'/rho^2 = 1.7055, 4D residuals 2.5e-32, 3.2e-30;
  S2: b1 = b4 = -0.0330393266371166365, b' = -0.29212643171 (= vacuum), M = 3.35543257, Q = 2.68434605,
  J = 5.4e-28, Omega = +-0.00923048073, spread 1.5e-10, 3 points in an ergoregion, max alpha' = -9.27e-06).
  S3 printed all its numbers (b' = -0.163503097661, M = 2.21047882, Q = 1.21677733, J = -1.00438087,
  Omega_1 = -0.00683103507, Omega_2 = -0.0472243246, 9 points in an ergoregion, max alpha' = -9.44e-06,
  min X'/rho^2 = 1.5247) and then failed: `assert om_spread < 1e-9` with relative spread 6.7e-9 of om' over the
  three points of the lower horizon rod. Exit 1, wall 1316 s.
* Diagnosis (`scratch_ckerr/new/s3_rho_scaling.py`, `.out`): on the lower horizon rod of S3, om'(rho, z) at
  rho = 1e-4, 1e-5, 1e-6, 1e-7, 1e-8:
    z = -1.8: -146.40638336759134, -146.39085550687346, -146.39070024488077, -146.3906986922625, -146.39069867673632
    z = -1.5: -146.39657204812186, -146.39075740796418, -146.3906992638931, -146.39069868245263, -146.39069867663822
    z = -1.2: -146.4036152423226, -146.39082783097189, -146.39069996812229, -146.39069868949492, -146.39069867670864
  Differences to the rho = 1e-8 value: -1.5685e-2, -1.5683e-4, -1.5681e-6, -1.5526e-8 (z = -1.8): exactly
  proportional to rho^2 (coefficient -1.57e6; -5.9e5 at z = -1.5; -1.29e6 at z = -1.2). So om' = 1/Omega + c(z) rho^2
  on a horizon rod and the "spread" at rho = 1e-6 is this genuine finite-rho term, not a quadrature error
  (expected: g(K + Omega eta, K + Omega eta) = -rho^2/X + X (w + Omega)^2 gives
  om' = (1/Omega)(1 + rho^2/(X^2 Omega^2) + (w + Omega)/Omega + ...), and 1/(X Omega)^2 is large for a small, slowly
  rotating component). At rho = 1e-8 the three values agree to 6.7e-13 relative. The value Omega_1 = -0.00683103507
  printed at rho = 1e-6 is therefore off by a relative 1e-8 (last printed digit); 1/146.390698677 = -0.006831035080.
* Change: `solution/scan_charged_double_kerr.py` now evaluates the horizon values at rho = 1e-8 (docstring
  explains why); the assertion (spread < 1e-9) is unchanged. Fourth run started 06:40:36 UTC from `solution/`
  (`scratch_ckerr/scan_solution_run4.*`). `verify_charged_double_kerr.py` (block C6) evaluates at rho = 1e-6 as
  well; there the spread is 1.2e-10 and its assertion passes, the printed Omega_i agree with the sixth reviewer's
  independent values to all 10 digits; not changed.
* arXiv:1802.09915 (Chruściel, Nguyen, Tod, Vasy, "Asymptotically flat Einstein-Maxwell fields are
  inheriting"; downloaded to `sources/1802.09915/`): read abstract, §§1–3, statements of Thm 3.1, Thm 4.1,
  Prop. 4.10, Thm 5.1, Remark 5.2. Content: on an asymptotically flat end (decay (5.0.1), V > 0) there is no
  non-zero Maxwell field with L_K F = -a *F, a a non-zero constant; non-constant a (null fields only, Thm 3.1)
  is set aside as "unlikely to be asymptotically flat". Added as a parenthetical remark to Remark (iii) after
  Corollary C and as reference 17 (context only; proofs not read; nothing depends on it).
* While waiting I also tried to derive L_eta F = 0 in the smooth axisymmetric class from the charge condition
  (so as to drop it from (C1)). Outcome: on each connected component of the set where F is non-null,
  L_eta F = -k *F with k an integer constant (periodicity of the flow), components with k != 0 carry no flux
  through invariant surfaces, and a non-null field at an axis point forces k = 0 near it; but passing from one
  component to another, or through null regions, needs unique continuation, which I could not get without
  analyticity or the ellipticity that presupposes the invariance. No result; the hypothesis stays in (C1)
  (as stated in §0.3 and at the end of Lemma 11).

### 2026-12-27 06:42 UTC — correction to the previous entry

* In the entry of 06:41 UTC the reciprocal was mistyped: 1/(-146.39069867673632) = -0.0068310350933 (computed
  with mpmath; the three rho = 1e-8 values give -0.006831035093344, -0.006831035093349, -0.006831035093346),
  not "-0.006831035080". The value printed by run 3 at rho = 1e-6, Omega_1 = -0.00683103507, differs from it by
  2 units of the ninth significant digit (relative 4e-9), as expected from the rho^2 term at z = -1.5.

* (Clock note, written 2026-12-27 06:41:20 UTC: the two entries above were appended at 06:40:58 and 06:41:12 UTC according to `date -u`; their headers "06:41" and "06:42" are each up to a minute late. From here on the entry headers are generated by `date -u` itself.)

### 2026-12-27 06:45:51 UTC — launch correction; Wong–Yu found; misplaced quotation in §9 repaired

* The "fourth scan run started 06:40:36 UTC" of the entry above did not start: the launch line used
  `/usr/bin/time`, which does not exist on this machine (noticed at 06:45:30 UTC, empty output files).
  Relaunched at 06:45:39 UTC with a bash wrapper (`scratch_ckerr/scan_solution_run4.{out,err,time}`), from
  `solution/`, script unchanged since the rho = 1e-8 edit.
* Older literature that my searches (aimed at 2024–2026) had not looked for, recalled from memory and then
  opened: W.W.-Y. Wong, P. Yu, "Non-existence of multiple-black-hole solutions close to Kerr-Newman",
  arXiv:1210.1379 (abs page fetched 06:43 UTC, PDF to `sources/1210.1379/`, 31 pages; read abstract, §1, §2.2).
  Theorem 2.2.7: under (TOP), (AF), (SBS), (KN) — bifurcate horizons, q^2 + a^2 < M^2, smallness (2.2.6) of
  the Kerr–Newman characterisation tensors — the number of horizon components is 1; "Axial symmetry is not
  assumed". Perturbative; independent of Theorem B. Added: §9 bullet, §6.1 sentence, reference 18, README
  ("Newer literature" last paragraph and Sources).
* Error of mine found while editing §9: when the Min/Bahamonde bullet was inserted (≈06:00 UTC) it split the
  bullet on arXiv:2606.28232/2611.02663, so that the sentence "The latter (Sec. II.B) summarises … 'The charged
  asymptotics, including those at poles adjoining conical struts, and the additional parameter estimates remain
  to be verified in forthcoming work'" appeared to be attributed to Bahamonde's paper. Checked with grep: the
  quotation is in `sources/2611.02663/paper_clean.txt` (line 445), not in 2612.05196. The sentence was moved
  back to the bullet on arXiv:2611.02663 (text as in `scratch_final/solution_before_review6_fixes.md`, l. 1418).
* status.json updated 06:42:57Z (scan and review status).

### 2026-12-27 07:10:02 UTC — seventh and eighth review reports received; a real bug in the scan script

Full reports saved verbatim: `review_seven/REPORT_seventh_review.md` (whole-proof cold read; arrived ≈07:08 UTC)
and `review_lit/REPORT_eighth_review.md` (literature accuracy, missed-work search, numerics audit; arrived
≈07:06 UTC). Scripts and raw search results of the reviewers are in those directories.

**Seventh review (cold read of the whole proof).** FATAL: none. SERIOUS: none. "I could not break the proof.
Given (C1)–(C3), (S1)–(S6) as stated in §1.3, and for Corollary C the cited rigidity theorem, the chain Lemma 1 →
Lemmas 5–8 → Appendix A → Proposition 9 → Lemma 10 → Theorem A → Theorem B → Corollary C is complete and
non-circular." Checked by hand line by line: Lemmas 2–8, 7′, 10, 11, Theorems A, B, Prop. 9, Cor. A′, C, D,
Appendices A, C, D; own scripts r7_identity.py, r7_kn.py (3200 points, 8 KN sets, min slack 9.7e-13),
r7_local_formulas.py; re-ran nine of the solution scripts (all pass, outputs match).
MINOR: M1 §0.1 item 1 understates hypothesis (ii) of Theorem A (needs e_z → 0, i.e. a critical point of U on
the axis, not just regularity); M2 Remark (1) "which hypotheses are used where" incomplete (orthogonal
integrability in (W3), App. C, App. D; W = 0 on ∂D ∪ 𝒜 in App. A; sphericity in Lemma 10 / App. A, C; (S5) in
App. C; (S6)(a) in Thm B and Cor. D; Costa (3.7)–(3.8) and Chruściel–Costa §6.1 are inputs outside the (S) list);
M3 Remark (iv): the conditional needs more than listed (L_K F = 0, Costa's asymptotics, (S1)–(S6), an invariant
domain; the pointer to Remark (ii) leads to a sketch using analytic continuation) — the reviewer supplies a
six-step construction of the invariant domain that needs no analyticity; M4 §0.3 "Not covered" omits
non-stationary Maxwell fields; M5 README overstatements (Theorem B bullet omits L_K F = L_η F = 0 and Costa's
asymptotic conditions; "(A1) removed" should be "replaced by (h1), (h3)"; paraphrase of Lemma 11 drops "Killing
horizon"). COSMETIC C1–C12 (Appendix B does not re-prove an (S) item; Corollary C statement should say it is
conditional; `w` in Theorem A; (h3); under-claim about arXiv:2608.23325; notation clashes; logical-structure
paragraph; App. C Step 1; dangling references to the scan; run time; "every algebraic identity"; Q₀/c in App. B).

**Eighth review (literature + numerics).** FATAL: none. SERIOUS: three.
S1. The conclusion of Corollary C is already asserted, without proof and as a consequence of the conditional HKWX
theorem, in arXiv:2611.03766 Remark 4.1 and in arXiv:2609.11140 p. 4 ("Its standard space-time consequence …
The horizon is therefore connected"); my texts said the new preprints "do not overlap". To repair in §9, item
9(v), README, status.json.
S2. One-sided account: Alexakis' introduction and Huang–Li–Zhu Remark 1.8 describe the electrovacuum HKWX
theorem as established; I quoted only Bahamonde's caveat. To report, with the reason why the theorem is still
treated as conditional (abstract of arXiv:2609.11140: "subject to the refined asymptotic analysis …").
S3. BUG: `verify_charged_double_kerr.py:62`, `def build(b1, b4, lnC='0', sg=1, c=C)` binds the default c = 0.5
at import; the scan sets `V.C` but the pool workers `w_sample` call `build` without c, so the 120-point samples
of S1 (c = 0.8) and S3 (c = 0.3) were evaluated with c = 0.5 — a configuration that is not even a solution of
the axis conditions. The printed sample lines of S1, S3 in ALL scan runs so far (min X'/rho^2, max alpha',
ergoregion counts) are therefore wrong. Reviewer's values with the correct c: S1 min X'/rho^2 = 3.2761,
max alpha' = -1.23385e-5; S3: 1.37196, -9.4948e-6; the sign statements hold. The main script (c = 0.5) and
item 12 are unaffected; b', M, Q, J, Omega_i and the 4D checks of the scan are computed in the main process /
with c passed explicitly and are unaffected. Run 4 (stopped by me at 07:07 UTC during S3) is not to be installed.
MINOR (literature): wording of the AI-use remark about arXiv:2612.32747; "they use the HKWX theorems as black
boxes" is true only for Alexakis, Huang–Li–Zhu, Huang–Li–Li–Zhu (vacuum theorem), not for Radu, Min, Bahamonde;
Lemma 4 needs a pointer to its analytic precursor (HKWX Lemma 4.2); Tod arXiv:0704.2508 (analyticity where K is
timelike) bears on (A1); README "open even then" incomplete; "checked by the author only" differs between files.
MINOR (numerics): the n vs 2n convergence test of the detour shares break points on the last 1/n of the path
(with a forced tangential direction the code accepted a wrong value with |Im| = 2.5e3; not reachable with
default settings); 74 of the 128 complex-path points of (C7) are near misses that use the fixed direction (0,1);
legs with two crossings untested; (C5) assertions weak; strut values of the charged family are the seed's values
at shifted (b1, b4) — say so; in the first scan output ALL six Omega were wrong at the printed precision.
Number mismatches: |Im om| "2e-28" should be 2.4e-28; "b1, b4 to 5e-27" should be 3e-26; README run time;
"Twelve scripts" (eleven have outputs); "(no quoted digit changed)" not literally true.
Independent confirmations (fork of the reviewer, `review_lit/partB/`): a quadrature-free closed form for om'
agrees with `cd.omega` at all 54 ergoregion points of (C7) to 1.2e-28; all 24 X' values of (C9) reproduced digit
for digit; S3: Omega_1 = -0.006831035093, Omega_2 = -0.047224324617 in the limit rho → 0.
New papers listed by the reviewer (not yet opened by me): Lai–Li–Yu arXiv:1911.10560; Tod arXiv:0704.2508;
Yu (AHP 11, 2010); Giorgi (AHP 20, 2019); Chen–Wu arXiv:2612.38738; Zou–Yuan–Wu–Cao arXiv:2611.40904;
Manko–Mejía–Ruiz (INSPIRE record, 2026-03-10); Zhou arXiv:2611.11495; Kamiński–Szereszewski arXiv:2608.30759;
McCormick arXiv:2612.13691; LeFloch–Rozoy arXiv:2610.34555, 2611.31019. "Nothing was found that proves the
regular electrovacuum case or verifies (A1)–(A4)."

Plan: (1) fix the bug and harden the quadrature as suggested (dev copies in `scratch_ckerr/new/`), test, install,
rerun `verify_charged_double_kerr.py` and the scan; (2) repair S1, S2 and the minor/cosmetic points in
solution.md, README.md, status.json; (3) open the papers I cite additionally.

### 2026-12-27 07:32:12 UTC — fixes after the seventh and eighth reviews (code, texts); runs in progress

**Code** (dev copies in `scratch_ckerr/new/`, previous installed versions saved in `scratch_ckerr/old_installed2/`;
installed in `solution/` at 07:31 UTC):
* `verify_charged_double_kerr.py`: `build(..., c=None)` reads the module-level `C` at call time (the bug S3 of the
  eighth review); `w_sample` returns the charge parameter it used, and (C7) asserts it; (C5) docstring corrected
  (radii R, 2R, 4R) and two assertions added (same M at three polar angles; extrapolation is a small correction);
  (C7) prints how many complex-path points are ergoregion points and how many near misses; the vacuous assertion
  `len(ndir) >= 2` replaced by `min |n.d| > 0.3` over the paths of the path-independence test.
* `scan_charged_double_kerr.py`: asserts that all sample workers used the set's c; horizon values at rho = 1e-8.
* `cdk_core.py`: (i) `_graded`: for n = 16, 32, … every piece of level n is now bisected at level 2n (also the
  geometric pieces near the end of the path), so the comparison of two levels tests the whole path (eighth
  review: the levels shared their break points on the last 1/n); for n = nsub = 4 (real legs) the break points
  are unchanged; (ii) convergence requires in addition that the error estimate returned by `mp.quad(...,
  error=True)`, summed over the pieces, is below the tolerance; (iii) `omega()` raises if the complex-path result
  is not real (|Im| > 10^-(dps-12) (1+|Re|)); (iv) near misses (no sign change of f' on the real leg but
  f' < 0.05 somewhere) now also get a displacement transversal to the level sets of f' at the closest approach
  (before: fixed direction (0,1)).
* Tests (`scratch_ckerr/new/test_core3.py`, `.out`): new vs previous core at 11 points (3 ergoregion points, 2
  horizon points at rho = 1e-6, 2 points at |f'| ~ 1e-4..3e-3 next to the ergosurface, near misses, exterior):
  differences exactly 0 at 30 digits, |Im| <= 8.5e-30, n = 32 everywhere. Adversarial case of the eighth review
  (row z = -1.88078717971, rho = rho_E (1 - 1e-3), rho_E = 0.667808906094, normal (1.0, 9.9e-13)): ranks 0, 1, 2
  give om' = 14645.697003539803444 (|Im| 3.3e-30, 2.1e-28, 2.0e-28); rank 3 (the tangential direction (0,1)) now
  raises "detour quadrature not converged" instead of returning a wrong value.
* Full run of the patched verify script from the dev directory: exit 0, 678 s, "ALL CHARGED DOUBLE-KERR CHECKS
  PASSED" (`scratch_ckerr/new/vcdk_new3.{out,err,time}`); all numbers identical to the installed output of
  06:03 UTC; new lines: (C7) "om' evaluated along a complex path at 128 points (these [54] and 74 near misses …);
  max |Im om'| = 2.32e-28"; "smallest |n . d| … over these paths: 0.731".
* Started 07:31:42 UTC from `solution/`: `verify_charged_double_kerr.py` (→ `scratch_ckerr/vcdk_solution_run3.*`)
  and `scan_charged_double_kerr.py` (→ `scratch_ckerr/scan_solution_run5.*`), concurrently.

**Texts** (snapshots before these edits: `scratch_final/solution_before_review78_fixes.md`,
`README_before_review78_fixes.md`, `status_before_review78_fixes.json`). All quotations added below were
checked against the local source texts with grep before insertion (2611.03766 Remark 4.1 and Remark 1.8;
2609.11140 abstract, p. 4 and Lemma 4.2; 2612.32747 introduction p. 4, AI statement pp. 13–14, note on p. 61,
reference [24] = arXiv:2608.23325 and no occurrence of 2609.11140).
* S1 of the eighth review: §0.1 item 3, §9 (new remarks (a)–(c) in the HKWX bullet; Remark 4.1 quoted in the
  Huang–Li–Zhu bullet), item 9(v), references; README (claim line, Corollary C bullet, "Newer literature",
  novelty bullet); status.json (headline, novelty, open_issues).
* S2: Remark (iv) now quotes the sentence of Alexakis' introduction and Remark 1.8 of Huang–Li–Zhu and says why
  the electrovacuum theorem is still treated as conditional; README "Newer literature".
* Minor (literature): AI-use statement of arXiv:2612.32747 quoted verbatim; "black boxes" wording corrected
  (only Alexakis and the two Huang et al. papers use the vacuum theorem; Radu's do not cite it); "found by a
  citation search" → "by following citations"; "the most general one" → "the only one that allows several
  components"; pointer to HKWX Lemma 4.2 after Lemma 4 and in §9; Tod arXiv:0704.2508 (abstract opened 07:21 UTC:
  "strictly static and strictly stationary solutions of the Einstein-Maxwell equations are analytic in harmonic
  coordinates") as a hedged remark on (A1); Lai–Li–Yu arXiv:1911.10560 (abstract opened 07:21 UTC) next to
  Wong–Yu; ellipsis in the Wong–Yu quotation; titles in reference 11 (checked in the local copies).
* Seventh review: M1 (§0.1 item 1), M2 (Remark (1) completed; §1.3 intro), M3 (Remark (iv): extra hypotheses
  listed; Remark (ii): the reviewer's construction of the invariant domain added as a third step, as a sketch;
  I went through its steps: [K,Z] = 0 on the connected neighbourhood, time-2π flow = identity on the component
  of its domain containing D ∪ E⁺, averaged defining function, pull-back to ℝ × Σ̃, d.o.c. of the pull-back),
  M4 (§0.3), M5 (README: Theorem B bullet, Lemma 4 bullet, Lemma 11 paraphrase), C1–C8, C11, C12.
* Still to do when the runs finish: item 12 (numbers of (b); new paragraph (e) on the scan), item 10 (seventh
  and eighth reviews), item 9(iii), §8 (scan row, run line, script count), README (reproduction, evidence),
  status.json.

## 2026-12-27 08:02:07 UTC — Corrected charged scripts rerun from solution/ and installed; item 12(e) written

- solution/verify_charged_double_kerr.py (patched build(), strengthened (C5)/(C7) assertions, hardened quadrature
  in cdk_core.py), run from solution/ 07:31:42–07:44:47 UTC: exit 0, wall 785 s, stderr empty, "ALL CHARGED
  DOUBLE-KERR CHECKS PASSED" (scratch_ckerr/vcdk_solution_run3.{out,err,time}). diff against the dev-directory run
  (scratch_ckerr/new/vcdk_new3.out): identical except elapsed times. diff against the previously installed output
  (06:03 UTC): the reworded (C7) lines, the new line "smallest |n . d| ... 0.731", and the noise-level values
  |Im om'|/|om'| of block (C9) (1e-35 … 3e-31); every physical number is unchanged. Installed as
  solution/verify_charged_double_kerr.out (old one kept in scratch_ckerr/old_installed2/).
- solution/scan_charged_double_kerr.py (corrected), run from solution/ 07:31:42–07:58:08 UTC (6 processes, machine
  load average 45–60): exit 0, wall 1586 s, stderr empty, "ALL SCAN CHECKS PASSED"
  (scratch_ckerr/scan_solution_run5.{out,err,time}); installed as solution/scan_charged_double_kerr.out. Numbers:
  S1 (rods (-3,-1,1,3.4), b2,b3 = 0.15,-0.10, c = 0.8): b1 = -0.303837509584965129, b4 = 0.275190400147749344,
     axis residuals 7.89e-31, 4.73e-30; alpha' on the axis 1.24e-31 / -0.371192729015 (twice) / 1.23e-31;
     M = 11.2415591, Q = 10.9673747 (Q/M = 0.975609756), J = 10.4030119; Omega = 0.00832251233, 0.00691456332
     (spread 5.53e-16 at rho = 1e-8); min f' on the fixed legs 0.04653; 4D residuals 2.48e-32, 3.2e-30 (d*F
     4.88e-32, 1.92e-30); 120 points, 17 in an ergoregion: min X'/rho^2 = 3.2761, max alpha' = -1.23385e-05,
     max |Im om'| = 6.05e-29; vacuum strut for the same rods and b2, b3: -0.37592549887.
  S2 (rods (-3,-1,1,3), b2,b3 = 0.1,0.1, c = 0.5): b1 = b4 = -0.0330393266371166365 (= vacuum values);
     alpha' on the axis -9.7e-32 / -0.29212643171 / -9.7e-32; M = 3.35543257, Q = 2.68434605, J = 5.4e-28;
     Omega = +-0.00923048073 (spread 1.47e-14); 4D residuals 1.24e-33, 2.2e-30 (d*F 2.82e-33, 6.35e-31);
     120 points, 3 in an ergoregion: min X'/rho^2 = 1.55962, max alpha' = -9.27195e-06, max |Im om'| = 1.01e-31.
  S3 (rods (-2,-1,1.5,4), b2,b3 = 0.1,0.2, c = 0.3): b1 = 0.087009383760812081, b4 = -0.18359259431474834,
     axis residuals -3.7e-32, -9.86e-32; alpha' on the axis 3.2e-31 / -0.163503097661 / 3.2e-31; M = 2.21047882,
     Q = 1.21677733 (Q/M = 0.550458716), J = -1.00438087; Omega = -0.00683103509, -0.0472243246 (spread 6.7e-13 at
     rho = 1e-8, i.e. the 6.7e-9 of run 3 at rho = 1e-6 scaled by 1e-4, as the rho^2 law predicts); min f' on the
     legs 0.2991; 4D residuals 1.61e-33, 6.81e-30 (d*F 5.71e-33, 3.2e-30); 120 points, 9 in an ergoregion:
     min X'/rho^2 = 1.37196, max alpha' = -9.4948e-06, max |Im om'| = 4.08e-30; vacuum strut -0.16350131691.
  The corrected sample statistics of S1 and S3 are exactly the values the eighth reviewer had computed
  independently with the right charge parameter (review_lit/REPORT_eighth_review.md lines 55-56: 3.2761,
  -1.23385e-5; 1.37196, -9.4948e-6); the wrong ones had been 1.70552, -1.30111e-05 and 1.52469, -9.436e-06.
- All saved outputs in solution/ are newer than their scripts and than dk_core.py / cdk_core.py (checked with
  date -r); twelve scripts now have saved outputs.
- solution.md: new paragraph (e) of §7 item 12 (three further configurations; statement that the strut values are
  not independent of the vacuum ones; history of the script's errors; abandoned fourth set); §8: table row for
  scan_charged_double_kerr.py, run line, runtimes (verify_charged: 11–13 min; scan: 26 min under load).
  Snapshot before these edits: scratch_final/solution_before_12e.md.
- README.md: reproduction line for the scan, runtime of verify_charged_double_kerr.py corrected ("11-13 min"),
  evidence paragraph on the three further configurations, list of reviewer directories extended by
  review_seven/ and review_lit/.
- status.json updated at 08:01:35 UTC (twelve scripts; scan results; snapshot of the previous file in
  scratch_final/status_before_scan_install.json).
- Next: ninth (delta) review of everything changed after the seventh and eighth reviews; final literature sweep
  after the next arXiv listing; final rerun of all scripts.

## 2026-12-27 08:25:03 UTC — Primary rigidity reference opened; the U(1) action is given on D only; Proposition 12 drafted

- Ninth (delta) review launched at 08:02 UTC (fresh agent; brief: every passage and every piece of code changed
  after the seventh/eighth reviews, quotations against sources/, numbers against the .out files; works in
  review_nine/). Still running; solution.md, README.md and status.json are NOT edited while it reads them
  (except the hourly status update).
- While it runs: opened the paper to which Costa refers for the rigidity theorem in electrovacuum, until now
  cited only through Costa ("[8, Theorem 5.1]") and listed as "not opened":
  P.T. Chruściel, "Uniqueness of stationary, electro-vacuum black holes revisited", arXiv:gr-qc/9610010
  (https://arxiv.org/abs/gr-qc/9610010 and /pdf/, HTTP 200 at 08:05 UTC, 5 s apart; saved in
  sources/gr-qc_9610010/{abs.html,paper.pdf,paper.txt}; text extracted with scratch_final/pdf2txt.py run with
  python3 -I). Read: §§1–5, §9–10, Appendix A. Costa's reference [8] is this paper (checked in his reference
  list: "Uniqueness of black holes revisited", Helv. Phys. Acta 69 (1996) 529–552, arXiv:gr-qc/9610010).
- FINDING. Its Theorem 5.1 (analytic stationary electro-vacuum; hypotheses: globally hyperbolic asymptotically
  flat d.o.c., an achronal asymptotically flat slice whose boundary meets the event horizon in a compact
  cross-section, a component E_1 of the horizon which is an analytic submanifold, X not tangent to its
  generators) concludes: "1. The isometry group of <<Mext>> contains R x U(1). 2. ... There exists a
  neighborhood of <<Mext>> in J+(Mext) on which a Killing vector field Z, tangent to the generators of E1, is
  defined." So the U(1) action is obtained on the DOMAIN OF OUTER COMMUNICATIONS, not on M; after Theorem 4.2
  the paper says "It should be emphasized that no claims about isometries of M \ <<Mext>> (with the obvious
  metric) are made", and §1 describes a counterexample to the original formulation (two copies of Kerr glued
  so that "the isometry group of the resulting space-time is only R: while there are still two linearly
  independent Killing vector fields globally defined, only one of them has complete orbits").
  Consequences for our text: (1) Costa's sentence "establishes the existence of a R x U(1) subgroup of the
  isometry group of (M, g)" (and Chruściel–Costa §7.1, Chruściel–Nguyen "generating a U(1) action on M"), on
  which Step 1 of the proof of Corollary C relied, says more than the primary theorem; (2) (C1) asks for an
  action on M, so the passage from "action on D" to (C1)–(C3) — until now a sketch in Remark (ii), labelled
  "not needed" — is a NECESSARY step of the proof of Corollary C. No statement of the document becomes false
  (the conclusion of Corollary C is unchanged), but its proof had a step that was only sketched.
- Repair drafted (not yet applied to solution.md; patch script scratch_final/patch_prop12.py, tested on a copy
  in scratch_final/patchtest/): new Proposition 12 with a complete proof — from an R x U(1) action on D
  (analytic case) to a spacetime M'' = R x Sigma' of the class (C1)–(C3) containing an isometric copy of
  D ∪ E+. Steps: slice of the R-structure theorem (Chruściel–Costa Thm 4.5 with s = 1) extended across the
  horizon; M_1 = R x Sigma~ with the metric pulled back by Phi(t,x) = phi_t(x) (flow of K; Phi need not be
  injective beyond the horizon, hence the abstract manifold); domain of outer communications and horizon of
  M' computed by lifting timelike curves; eta extended by Nomizu's theorem (cited as used in Chruściel–Costa
  Thm 4.14 and in Chruściel's Theorem 4.2; Nomizu's paper not opened); tangency to the horizon and periodicity
  there; invariant neighbourhood via "a local isometry equal to the identity on an open set is the identity";
  L_eta F by analyticity. The proof of Corollary C becomes: Step 1 citation (action on D) – Step 2
  Proposition 12 – Step 3 Lemma 11 in M'' – Step 4 Theorem B. Remark (i) updated ((gamma): primary source now
  read; (beta): strong causality is not among the hypotheses of the electrovacuum theorem), Remark (ii)
  replaced by an explanation of why the proposition is needed, Remark (iv), §0.1–§0.3, §1.2, Remark (1),
  §6.1, §7 items 8–10 and the reference list adjusted (reference 21 added).
- Also noted from the same paper: Theorem 3.1 there (Beig–Chruściel) classifies the identity component of the
  isometry group (R, U(1), R x U(1), SO(3), R x SO(3)) — used in Remark (i)(alpha) for the commutation of the
  U(1) with the flow of K; footnote 2: non-degeneracy "is only needed here to be able to infer staticity".
- Plan: apply the patch when the ninth review has reported; then a tenth review of Proposition 12 and of the new
  proof of Corollary C; update README/status accordingly.

## 2026-12-27 09:23:13 UTC — ninth review reported; Proposition 12 installed; code changes for the charged test bed (development runs started)

**Ninth review** (fresh agent; every change made after reviews 7 and 8; report
`review_nine/REPORT_ninth_review.md`, arrived ≈08:57 UTC). Verdict: no FATAL. One SERIOUS (S1):
the installed solution.md / README still called the bridging construction of Remark (ii) "not
needed", although the primary rigidity theorem gives the U(1) action on the domain of outer
communications only. This is exactly what I had found at 08:25 UTC by opening
arXiv:gr-qc/9610010 (previous entry); the reviewer checked the steps of the old sketch as
correct and listed what a written proof must contain ([K, η̃] = 0 for the continued field; an
invariant slice or a way around it; L_η F = 0 before M″ is declared in the class; (S1)–(S6)
invoked for M″; say where analyticity of the horizon component comes from). Everything else was
verified: the changed mathematics (Theorem A, Lemma 4, (h3), Remark (1), Theorem B), all 32
quotations verbatim (script `review_nine/litcheck_quotes.py`), every quoted number against the
saved outputs, the code repairs, the claim G′f′ = const·f_BZ·f₀. MINOR M1–M11 (wording: "no
printed digit changed"; last piece of the graded quadrature mesh not refined between levels;
scan workers get their parameters through fork-inherited module globals and only one worker
echoes c; "without proof" understates HKWX p. 4; gloss of Alexakis' Theorem 1.2; Alexakis'
abstract sentence on several rotating non-degenerate components should be reported;
Lai–Li–Yu mis-described as "single black hole"; two preprints describe the electrovacuum
theorem as established; "what is not new" should include the scheme of proof; two stale
summary sentences; legs with two ergosurface crossings untested) and a list of cosmetic points
(rounding directions, docstrings, counts).

**Proposition 12 installed** (09:21:34 UTC): snapshots
`scratch_final/solution_before_prop12.md`, `README_before_prop12.md`,
`status_before_prop12.json`; then `python3 scratch_final/patch_prop12.py` and
`python3 scratch_final/patch_readme_prop12.py` (both had been tested on copies in
`scratch_final/patchtest/`; the installed solution.md is byte-identical to the tested copy,
2441 lines). Before installing I re-read the proof of Proposition 12 line by line once more
(extension of t beyond the horizon, transversality, tubular neighbourhood, the two equalities
(12.1), transfer of I⁺-regularity, Nomizu, tangency on the horizon, invariant neighbourhood by
the "two local isometries agreeing on an open set" argument) and compared fact (1) with the
text of Chruściel–Costa Thm 4.5 in `sources/0806.0016/paper_clean.txt` (lines 1068–1081:
stated for ℝ × T^{s−1}, s ≥ 1; both diffeomorphisms (4.15); "smooth hypersurface with boundary
… acausal, spacelike up-to-boundary"). No gap found. It still has to be reviewed independently
(tenth review, to be launched when the text fixes are in).

**Code changes for the ninth review (development copies in `scratch_ckerr/new2/`; patch scripts
`scratch_ckerr/new2/tests/patch_core.py`, `patch_core2.py`, `patch_verify.py`,
`patch_scan.py`):**
1. M3: all workers of `verify_charged_double_kerr.py` now receive the parameters explicitly
   (`par = params(K, B2, B3, c)`) and return the `signature` of the object they evaluated (rods,
   b1..b4, c, sign, lnC); the main process asserts `same_solution` on every result (also in the
   scan, which got a `main()` with `if __name__ == '__main__'`, an assertion that the set filter
   is not empty, and assertions on the axis residuals and on the ergoregion counts).
2. M2: `_graded` — depth now grows by one per level (and the cap 60 became max(60, prec)), so that
   the last piece [1 − 2^(−depth)/16, 1] of level n is cut into 2m+1 pieces at level 2n; tested:
   meshes of levels 16…128 are nested and every piece of a level contains a break point of the
   next (`n=32: 54 points, n=64: 110, n=128: 226`). The mesh for n = 4 (real legs) is unchanged.
3. New negative control `w_negctl`: at the point of the lower ergosurface with radial normal,
   end point at relative distance 1e-3 inside, the tangential displacement d = (0,1) must be
   refused. Quick test (`tests/t_workers.py`, 76 s): refused after level 64 ("detour quadrature
   not converged at (0.6671411, -1.8807872)"), |n·d| = 9.5e-38; with d = (1,0): converged at
   level 32, om' = 14645.6970035381.
4. New independent check (C10): a QUADRATURE-FREE expression for om'. The eighth and ninth
   reviewers had used om' = [om_BZ(b) + c⁴ om_BZ(−1/b)]/(1 − c²)² + const numerically. I derived
   it: with D = 1 − c²ε₀, grad ε′ = (1 − c⁴) grad ε₀/D², grad Φ′ = c(1 − c²) grad ε₀/D², so
   τ = Im grad ε′ + 2 Im(conj(Φ′) grad Φ′) = (1 − c²)² Im[(1 − c⁴ conj(ε₀)²) grad ε₀]/|D|⁴ and
   τ/f′² = [Im grad ε₀ − c⁴ Im(conj(ε₀)² grad ε₀)]/((1 − c²)² f₀²); the second term is c⁴ times the
   corresponding expression of the vacuum solution with Ernst potential 1/ε₀, and 1/ε₀ is the
   double-Kerr potential with b_k → −1/b_k (a_k → −a_k, M → −M, 2×2 determinants). Test
   (`tests/t_closed.py`): at five points (three inside ergoregions) quadrature and closed
   expression agree to 1.2e-31 … 3.8e-31 (relative; 40 guard digits in the closed expression).
   In `t_workers.py`: at relative distance 1e-6 from the ergosurface (|om'| = 1.45e7) the
   differences are 1.0e-26 (complex path, inside) and 2.8e-25 (real path, outside).
   Added to the scripts: `ChargedDK.omega_closed`, `omega_closed_axis`; (C0) now also tests
   Re(1/ε₀) = −g_tt of the Belinski–Zakharov metric with −1/b_k; every worker returns the
   difference between its quadrature value and the closed expression.
Development runs of both scripts started at 09:17:26 UTC (`scratch_ckerr/new2/vcdk_dev4.out`,
`scan_dev6.out`). If they pass: install the code in solution/, rerun both from solution/, compare
every physical number with the installed outputs.

**status.json** updated 09:22:40Z (ninth review; Proposition 12 installed; work in progress;
wording fixes M4, M9 and three cosmetic points of the ninth review for this file).

## 2026-12-27 09:39:48 UTC — development runs of the revised charged scripts; code installed; final runs started; tenth review launched

* Development run of `verify_charged_double_kerr.py` (`scratch_ckerr/new2/vcdk_dev4.out`, 933 s): all checks
  (C0)–(C9) passed with every physical number unchanged (b′ = −0.375191227304935, M = 4.201562455,
  Q = 3.361249964, J = 4.247265722, Ω = 0.03864643981, 0.03238744278; 360 points, 54 in an
  ergoregion, max |Im ω′| = 2.32e-28, min X′/ρ² = 1.73407, max α′ = −4.1161e-07; path
  independence 9.05e-31; all (C9) values as before); new line of (C0):
  max |Re(1/ε₀) + g_tt(−1/b)| = 3.09e-28; (C10) first line: quadrature vs quadrature-free
  expression 1.33e-28 over the 360 points. Then it stopped with a TypeError in a new print
  statement of (C10) (six format fields, five arguments). Fixed; the (C10) block was then tested
  in isolation on a small data set (`tests/t_c10block.py`, 146 s: passes; negative control
  refused after level 64; inner/outer points at δ = 1e-6: 1.04e-26 / 2.76e-25 with |ω′| = 1.45e7).
* Development run of `scan_charged_double_kerr.py` (`scan_dev6.out`, 1042 s for S1 alone, machine
  under load): stopped at my new assertion `cd.c == c`. Cause: the last continuation step used
  c·k/nst with k = nst, which differs from c in the last bit at 30 digits (so all earlier scan
  runs used a charge parameter off by one unit in the 30th digit; immaterial for every quoted
  figure). Fixed (`c if k == nst else c*k/nst`). The workers' echo test (`same_solution`) had passed.
  Quick test of the closed-form comparison on the horizon rods (ρ = 1e-8) of S1 and S3
  (`tests/t_horizon_closed.py`): differences 3.1e-31, 1.7e-31, 6.0e-29, 4.3e-31.
* 09:39:21 UTC: `cdk_core.py`, `verify_charged_double_kerr.py`, `scan_charged_double_kerr.py` installed in
  `solution/` (previous versions with their outputs kept in `scratch_ckerr/old_installed3/`;
  `dk_core.py` unchanged) and both scripts started from `solution/` (outputs
  `scratch_ckerr/vcdk_solution_run4.out`, `scan_solution_run6.out`).
* Text (solution.md, README.md): ninth-review fixes M1 (pending, with item 12), M4–M10 and the
  cosmetic points of the text applied with `scratch_final/fix9_a.py`, `fix9_b.py`, `fix9_c.py`,
  `fix9_readme.py` (27 replacements); item 9(iii) and two new paragraphs of item 10 (ninth
  review; review status of what was written after it); Proposition 12 Step 7 and Corollary C
  Step 4 each got one clarifying sentence; Remark (1) now lists X > 0.
* 09:31 UTC: tenth review launched (fresh agent) on frozen copies
  `review_ten/solution_frozen.md`, `review_ten/README_frozen.md`: line-by-line check of
  Proposition 12, of the four-step proof of Corollary C with Remarks (i)–(iv), of all quotations
  in these passages against the local sources, and of the summaries.

## 2026-12-27 09:59:58 UTC — main charged script rerun from solution/ and installed; scan restarted

* `verify_charged_double_kerr.py` from `solution/` with the installed code: started 09:39:21, ended
  09:50:56 UTC, exit 0, 695 s, stderr empty, "ALL CHARGED DOUBLE-KERR CHECKS PASSED"
  (`scratch_ckerr/vcdk_solution_run4.out`). `diff` against the previously installed output
  (`scratch_ckerr/old_installed3/verify_charged_double_kerr.out`): only the elapsed times differ,
  plus the new lines — (C0) max |Re(1/ε₀) + g_tt(−1/b)| = 3.09e-28; (C7) "number of crossings of
  the real leg: [1]"; block (C10): quadrature vs quadrature-free expression 1.33e-28 over the
  360 points (and over the 128 complex-path points; largest |ω′| = 1.08e4), 1.33e-28 over the
  36 path variants, 1.56e-25 / 5.28e-25 over the 12 inner / 12 outer points of (C9) (largest
  |ω′| = 1.954e7); closed-form axis conditions 2.18e-31, −3.92e-32 (with the vacuum b1, b4:
  −1.03e-31, 0.079110493, the quadrature gave −6.9e-31, 0.079110493); negative control:
  tangential direction (0,1), |n·d| = 1.4e-37, REFUSED after level 64; direction (1,0):
  converged at level 32, ω′ = 14645.6970035381, difference to the closed form 6.72e-29.
  Installed as `solution/verify_charged_double_kerr.out` at 09:55:26 UTC.
* The first launch of the scan from `solution/` (09:39:21) failed after 599 s with "not enough
  values to unpack (expected 7, got 6)". Cause: my shell line — the copy of the new files and
  the start of the main run were chained with && and sent to the background as one job, and
  the scan was started by the next line before the copy had finished, so the OLD scan script
  ran with the NEW worker module. Not an error of the code. Outputs renamed
  `scan_solution_run6_failed_launch.*`. Scan restarted from `solution/` at 09:51:03 UTC
  (`scratch_ckerr/scan_solution_run7.out`).
* solution.md: item 12 updated (`scratch_final/fix9_d.py`: rounding directions; remark (b) points
  to (C10); remark (c) rewritten: history of the convergence test, last mesh piece, negative
  control, derivation of the quadrature-free expression, numbers of (C10), legs with two
  crossings; remark (d)); §8 rows of the two charged scripts (`fix9_e.py`). README: evidence
  paragraph mentions the quadrature-free check; "3.2·10⁻²⁷".
* New quotations added for the ninth review (HKWX p. 4 in full; abstract of arXiv:2612.32747;
  abstract of arXiv:1911.10560) verified against the local copies:
  `python3 -I scratch_final/check_quotes_new9.py` → 8/8 OK.
* Pending code cosmetic (to be applied before the final rerun of all scripts): the header of
  `cdk_core.py` attributes the first use of the quadrature-free expression to "review_delta/";
  it is `review_lit/partB/pb1_closed_form.py` (eighth review).

## 2026-12-27 10:18:50 UTC — scan rerun from solution/ and installed

* `scan_charged_double_kerr.py` from `solution/` with the installed code: started 09:51:03, ended
  10:14:27 UTC, exit 0, 1404 s, stderr empty, "ALL SCAN CHECKS PASSED (3 sets: S1, S2, S3)"
  (`scratch_ckerr/scan_solution_run7.out`; installed as `solution/scan_charged_double_kerr.out`).
  `diff` against the previous output: new lines only, elapsed times, and three noise-level
  figures (S1: α′ on the unbounded rods 1.239e-31 → 1.255e-31 and 1.225e-31 → 1.217e-31, the
  effect of the corrected thirtieth digit of c; S2: max |Im ω′| 1.01e-31 → 1e-31). Unchanged:
  b1, b4, b′ = −0.371192729015, −0.29212643171, −0.163503097661; M, Q, J, Ω; 4D residuals; sample
  statistics (min X′/ρ² = 3.2761, 1.55962, 1.37196; max α′ = −1.23385e-05, −9.27195e-06,
  −9.4948e-06; 17, 3, 9 ergoregion points).
  New lines: axis residuals without quadrature (5.63e-31, 1.33e-30), (3.7e-32, 1.85e-32),
  (−2.04e-32, −2.89e-32); quadrature vs quadrature-free expression: 3.1e-30 / 5.21e-31 (S1:
  random points / horizon rods), 1.48e-28 / 1.5e-30 (S2), 5.66e-29 / 3.36e-29 (S3).
* solution.md item 12(e), §8 runtimes and README runtimes updated (`scratch_final/fix9_f.py`).
* Check with `-nt`: no saved output in `solution/` is older than its script or core module.
* status.json updated.

## 2026-12-27 10:20:43 UTC — reflow; eleventh review launched

* `scratch_final/reflow_long.py solution/solution.md apply`: eleven over-long prose lines left by
  scripted edits were split (snapshot `scratch_final/solution_before_reflow.md`; the word-level
  diff is empty). solution.md now has 2567 lines.
* 10:20 UTC: eleventh review launched (fresh agent, working directory `review_eleven/`, frozen
  copies `solution_frozen.md`, `README_frozen.md`, `status_frozen.json`): the code delta between
  `scratch_ckerr/old_installed3/` and `solution/` (mesh refinement, quadrature-free expression and
  its derivation, parameter passing, negative control) and every statement and number about the
  charged test bed in item 12, §8, README and status.json against the installed outputs. The
  code in `solution/` stays frozen while it runs; the one known docstring slip
  ("review_delta/" for "review_lit/partB/") will be fixed afterwards, before the final rerun
  of all twelve scripts.
* The tenth review (Proposition 12, Corollary C) is still running.

## 2026-12-27 10:41:29 UTC — tenth review reported

* Report: `review_ten/REPORT_tenth_review.md` (fresh agent, frozen copies of solution.md with
  2504 lines and of README.md; it also wrote `check_quotes_tenth.py` and helpers in
  `review_ten/`). Scope: Proposition 12, Corollary C with Remarks (i)–(iv), the summary
  statements (§0, §6.1, §7 items 8–10, §9(b), README) and all quotations in these passages.
* Verdict: "I could not break Proposition 12", "I could not break the four-step proof of
  Corollary C"; no FATAL, no SERIOUS; three MINOR, fifteen COSMETIC. All 58 quotations are
  verbatim in the local sources (two Wong–Yu quotations differ only in nested quotation marks);
  the overbars claimed for three formulas were checked in the PDF page streams.
* M1 (the reviewer: "the author should treat the fix as mandatory"): Step 3 of Corollary C
  applies Lemma 11 to a rotating charged component with a horizon Killing field "without zeros";
  item 2 of Chruściel's Theorem 5.1 only says "tangent to the generators" (I re-read the
  statement and the proof at `sources/gr-qc_9610010/paper.txt:287-352`: correct), the property
  is stated only in the Chruściel–Nguyen summary sentence. Proposed fix A: weaken the hypothesis
  of Lemma 11 to a Killing field ≢ 0 tangent to the generators (zeros allowed) and prove in step
  (b) that the null second fundamental form of the hypersurface vanishes by a density argument.
  I went through the argument line by line (density of the non-zero set: a Killing field
  vanishing on an open subset of a hypersurface has ξ = 0 = ∇ξ at a point; symmetry and
  antisymmetry of g(∇_Yξ, Z) on TH; transfer to a nowhere-vanishing tangent n; Raychaudhuri;
  i_nF = c n♭; rest of (b) with n) and adopt it.
* M2: the lists of what Corollary C is conditional on (statement, §6.1, README) omit two facts
  used for the given spacetime: global cross-section for the flow of K alone and smoothness +
  analyticity of E⁺. M3: fact (2) of Proposition 12 needs the one-sidedness sentence
  (E⁺ = ∂I⁻(M_ext) ∩ I⁺(M_ext), achronal boundary, Lipschitz graph).
* C1–C15: wording, one non-verbatim quotation of a review report (C6), the count of the sentences
  in the HKWX paragraph (C7), a list that names ten of eleven points (C8), Costa (3.14) is the
  statement with the axial field (C9), T_F = O(r⁻⁴) in general (C10), orientation of M₁ (C12),
  name the extension theorem (C13), Costa's equations are for F = dA while §1.1 writes dF = 0
  (C15; I re-read Costa's (2.1)–(2.7) and (4.1) at `sources/0912.0834/paper_clean.txt:140-180,
  457`).
* status.json updated with the verdict (the text fixes follow).

## 2026-12-27 10:53:39 UTC — tenth-review fixes installed; twelfth review launched

* Snapshots before the fixes: `scratch_final/solution_before_review10_fixes.md`,
  `scratch_final/README_before_review10_fixes.md`.
* `scratch_final/fix10_a.py` (20 replacements in solution.md), `fix10_b.py` (1), `fix10_c.py`
  (2), `fix10_readme.py` (8 in README.md), `fix10_readme_wrap.py` (re-wrapping of four
  over-long README lines; the script asserts that the wording is unchanged).
  - M1: Lemma 11 now assumes a Killing field ξ ≢ 0 tangent to the generators (zeros allowed;
    connected domain, a neighbourhood of H or one side of H); step (b) rewritten with a
    nowhere-vanishing tangent field n (density of {f ≠ 0}; symmetric + antisymmetric ⇒
    g(∇_Yξ, Z) = 0; transfer to n; Raychaudhuri; i_nF = c n♭). Step 3 of Corollary C rewritten:
    item 2 of Chruściel's Theorem 5.1 is read as giving a Killing field Z ≢ 0 on a neighbourhood
    containing E₁. To support the reading I re-read the proof of Theorem 5.1
    (`sources/gr-qc_9610010/paper.txt:300-352`: the neighbourhood O of Lemma 5.2 meets E₁; "Our
    claims follow now by Theorem 4.2") and the statement of Theorem 1.1 of gr-qc/9610011
    (`paper.txt:82-91`: "a Killing vector field Y , which is not a constant multiple of X").
    End of Remark (i) rewritten; the alternative route (expansion zero from the proof of
    Chruściel–Costa Thm 4.11, `0806.0016/paper_clean.txt:1440-1447`, re-read) is mentioned, not
    used.
  - M2: conditional lists completed (statement of Corollary C, §6.1, README).
  - M3: fact (2) of Proposition 12 now contains the causal argument (P = I⁻(M_ext) is a past
    set; I⁺(q) ∩ P̄ = ∅ and I⁻(q) ⊂ P for q ∈ ∂P; coordinate box; ∂P is a graph with P below).
  - C1–C15: all addressed. C13: t̂ by local extension + partition of unity; 𝒲 := {K(t̂) > 0}
    needs no compactness; the collar's outer side is disjoint from D ∪ E⁺. C12: orientation of
    M₁ chosen through Φ₀ (M₁ simply connected). C15: new paragraph "On the Maxwell potential" in
    §1.1 (Costa: F = dA in (2.2), decay of A in (2.7), improved decay (2.15) A = O(r⁻¹); the
    computation before his (3.7) uses only dF = 0 although the text says "exact"; potentials
    (4.1) exist by simple connectedness) and a sentence in the README limitations. C10:
    T_F = O(r⁻⁴) in general, condition (3.3) of gr-qc/9610010 is G = O(r^{−3−ε}) (re-read at
    `paper.txt:204`). Side remark of the reviewer added to (S4): zeros of K + Ω_iη on E⁺ are
    excluded by (S1).
  - item 9(iii), item 10 (account of the tenth review; "review status" paragraph) and the
    README review paragraph updated. solution.md now has 2689 lines; no line over the reflow
    limit.
* Twelfth review launched (fresh agent, `review_twelve/`: frozen copies `solution_frozen.md`,
  `README_frozen.md` and the diffs `solution_changes.diff`, `README_changes.diff`): asked to
  break exactly the changed passages (Lemma 11 hypothesis and step (b), Step 3 and the
  reading of item 2, fact (2), Steps 1–2 of Proposition 12, the (S4) remark, the paragraph on
  the Maxwell potential, the summary statements) and to check the account of the tenth
  review against its report.
* The eleventh review (code delta, numbers of the charged test bed) is still running.
* status.json updated.

## 2026-12-27 11:51:39 UTC — twelfth review reported; fixes installed

* Report: `review_twelve/REPORT_twelfth_review.md` (written 11:46 UTC; scripts
  `check_quotes_twelfth.py`, `r12_step_b_checks.py`, `check_report_quotes.py` in the same
  directory). Scope: exactly the passages changed in response to the tenth review.
* Verdict: no FATAL, no SERIOUS; "I could not break the new Lemma 11 (weaker hypothesis,
  rewritten step (b)), the rewritten Step 3 of Corollary C, the causal argument added to fact
  (2), the changed Steps 1 and 2 of Proposition 12, the remark on zeros in (S4), or the
  paragraph on the Maxwell potential." All eighteen items of the tenth report are addressed.
  The reviewer's sympy tests: (A) Ric(n,n)|_H = κθ − ∂_vθ − |B|² in Gaussian null coordinates;
  (B) (L_ξ g)|_H = 2 f B for every continuation of ξ = f n; (C) the null case in 300 exact
  rational cases; (D) the linear algebra of the density argument. No counterexample to the
  Lemma as now stated (boost in Minkowski space with a test Coulomb field is not a solution of
  the coupled equations; Reissner–Nordström bifurcation sphere is consistent).
* Three MINOR findings, all incorporated (`scratch_final/fix12_a.py`, 21 replacements in
  solution.md; `fix12_b.py`; `fix12_readme.py`, 3 replacements in README.md; snapshots
  `scratch_final/solution_before_review12_fixes.md`, `README_before_review12_fixes.md`):
  - T12-M1: Step 3 now says where ξ_c lives (D ∪ H_c, smooth up to H_c) and where it is known
    to be non-trivial (on D: Theorem 1.1 of gr-qc/9610011 asks for a Killing field "which is
    not a constant multiple of X" on an open subset of D), and the pulled-back field is taken
    on D″ ∪ H_c″ (the set I had described — a component of a preimage — could contain points
    of other horizon components).
  - T12-M2: the conditional lists (statement of Corollary C, §6.1, §0.3, README) now agree and
    name a third cited fact about the given spacetime: the improved decay Costa (2.14)–(2.15)
    (re-read at `sources/0912.0834/paper_clean.txt:220-233`), which is what makes
    T_F = O(r⁻⁴) and hence condition (3.3) of the rigidity theorem hold when α ≤ 1/2.
  - T12-M3: the paragraph on the Maxwell potential now mentions that Costa's proof of (3.7)
    says "exact" where dF = 0 is what is used.
* Seventeen COSMETIC points, incorporated: stale pointers to "the last paragraph of item 10";
  "first clause of (S4)"; README attribution of the analyticity of the horizon; "almost
  everywhere" in the description of the proof of Chruściel–Costa Thm 4.11; an orientation of D
  is now fixed explicitly in §1.1; letters with two meanings (the point p in step (b) renamed
  x; a clause added to the warning on notation; a sentence on the two meanings of Z in Remark
  (i)(α)); the quotation in (S4) completed; "say the same or more" reworded; the table of
  scripts; the list of standard facts; cos γ = 0 under the potential requirement (Remark (3)
  and §1.1); the title of Proposition 12; item 9(iii); smoothness of the graph function in
  fact (2). The reviewer's observation on the weakest reading of item 2 (analyticity of H_c
  propagates the vanishing of the second fundamental form) is recorded at the end of Remark
  (i), not used.
* New quotations checked by script: `scratch_final/check_quotes_new10.py` (9 of 9),
  `check_quotes_new12.py` (8 of 8), run with python3 -I.
* Item 10 of §7 now contains the accounts of the tenth and twelfth reviews. The eleventh
  review (numerics) is still running; the code in solution/ is still frozen.
* status.json updated.

## 2026-12-27 12:17:39 UTC — eleventh review reported (numerics of the charged test bed)

* Report: `review_eleven/REPORT_eleventh_review.md` (first complete version 12:12 UTC; three
  of its paragraphs still contained placeholders for computations that were running, two of
  them when this entry was written: "E7_PLACEHOLDER" in MIN-5 and "B3_512_PLACEHOLDER" in §4;
  the reviewer agent had not yet terminated). Scope: the code delta
  `scratch_ckerr/old_installed3/` → `solution/` of `cdk_core.py`,
  `verify_charged_double_kerr.py`, `scan_charged_double_kerr.py` and every number quoted
  from them in solution.md (§7 item 12, §8), README.md, status.json. Reviewer's code and
  outputs: `review_eleven/code/`, `review_eleven/out/`.
* Verdict: no FATAL. Both scripts re-run in full from copies reproduce the saved outputs
  digit for digit except the elapsed times (872 s and 1566 s, run concurrently). ω′ confirmed
  with the reviewer's own code at 40 points of all four parameter sets; b₁, b₄, Ω₁, Ω₂, J
  re-derived from the quadrature-free expression; its algebra verified with sympy; nesting of
  the graded meshes verified (new version passes, old version fails at every level);
  parameter passing verified statically and under the `spawn` start method; the negative
  control is genuine (geometry re-derived, refusal specific to the tangential direction).
* SER-1 (false statement, no number affected): solution.md (remarks (b), (c), (e) of item 12,
  two rows of §8), README.md, status.json and the docstring of `cdk_core.py` say that EVERY
  quadrature value of ω′ is compared with the quadrature-free expression. Not compared: main
  script (C2) `w_4d` (15 evaluations), (C5) `asym` (5 values; J), (C6) (10 evaluations at
  8 points next to the horizon rods; Ω₁, Ω₂); scan: `asym` (3 per set), `V.w_4d` (2 per
  set). The reviewer made the missing comparisons (`review_eleven/code/e1_uncovered.py`):
  36 values, largest |Δ|/(1+|ω′|) = 1.44·10⁻³⁰. My error: I wrote the sentence from the
  intention, not from the list of call sites of `closed_diff`.
* SER-2 (false statement, no number affected): item 12(e) of solution.md says the
  continuation in c "had left the charge parameter of each set off by one unit in the
  thirtieth digit". **Correction of the entry of this log that says "so all earlier scan runs
  used a charge parameter off by one unit in the 30th digit" (2026-12-27, entry on the scan
  rerun after the ninth review): only S1 was affected** (c = 0.8, six continuation steps:
  0.8·6/6 − 0.8 = −9.86·10⁻³², one unit in the last binary place, i.e. in the 31st decimal;
  for S2 (c = 0.5, four steps) and S3 (c = 0.3, two steps) the last step was exact, since
  multiplication and division by 4 or 2 are exact in binary arithmetic). The one changed
  figure of S2 (max |Im ω′| 1.01·10⁻³¹ → 1·10⁻³¹) comes from the two additional break points
  of the level-32 mesh, not from c.
* MIN-1: the negative control `w_negctl` gives the same refusal with the OLD mesh (the
  unresolved peak is at the crossing of the real leg, not in the last piece), so it is not a
  regression test for the ninth reviewer's finding; and its assertion accepts any
  `ArithmeticError`. MIN-2: next to an ergosurface the accepted value differs from the true
  one by a relative (2…5)·10⁻³¹/δ (δ = relative distance): rounding error of the constants
  a_k and of the end point of the path, amplified by the condition number 1/δ — this is the
  5.3·10⁻²⁵ at δ = 10⁻⁶ in block (C10); at 40 digits it drops by ten or eleven orders.
  MIN-3: three interval ends of item 12 rounded inwards (𝒰 ≤ 56.1, 𝒯 ≤ 0.0674, ℰ ≤ 0.742
  in the output; text: 56, 0.067, 0.74). MIN-4: `signature`/`same_solution` compare 20
  digits with tolerance 10⁻¹⁸ (cannot see a last-place discrepancy). MIN-5: "relative
  difference" in the text is |Δ|/(1+|ω′|) in the scripts.
* COS-1..11: docstring slips (`review_delta/` → `review_lit/partB/`; nesting of the mesh
  literally true only for |f′| ≳ 10⁻²⁵ at 30 digits; "does not avoid the complexified
  ergosurface" → passes within 10⁻¹¹ of it), "2·10⁷" → 1.95·10⁷, "thirtieth digit", "|J| <
  10⁻²⁷" for S2 (a quantity that vanishes by symmetry), run-time wording, cache key of
  `_closed_setup`, unknown arguments of the scan ignored, "for 2 × 2 matrices", b_k = 0.
* Additional facts established by the reviewer (not findings): no leg of either script
  crosses an ergosurface twice (main: 54 inside / 74 near misses / 232 real; S1 17/60, S2
  3/32, S3 9/17); the displacement direction used has |n·d| ≥ 0.924 on every complex-path
  leg; unrounded (C2) residual 3.19524·10⁻²⁷.
* Plan: fix (a) of SER-1 in the code (make the missing comparisons and assert them), MIN-1
  (assert the message; add a regression test of the mesh nesting), MIN-4 (exact signatures),
  the docstrings; then rerun all twelve scripts from solution/ and correct the text. Previous
  installed versions saved in `scratch_ckerr/old_installed4/`; development copy in
  `scratch_ckerr/new3/`.
* status.json updated (12:17 UTC).

## 2026-12-27 12:50:30 UTC — eleventh-review fixes: code installed, text corrected; final rerun of all twelve scripts started

* Correction of a pointer in the previous entry: the log statement corrected there ("all
  earlier scan runs used a charge parameter off by one unit in the 30th digit") is in the
  entry of 2026-12-27 09:39:48 UTC.
* The report of the eleventh review was completed by the reviewer after the previous entry
  (MIN-5 filled in at 12:21 UTC: "relative difference" in the text is |Δ|/(1+|ω′|); with the
  usual meaning the stated bounds fail at a handful of points with |ω′| < 1 by a factor up to
  about 45, the absolute differences there being 8·10⁻³² and 6·10⁻²⁹; and, at 12:35–12:42, a
  run of the ninth reviewer's own scripts on the installed core: the contrived case is now
  "not converged"). One placeholder ("B3_512_PLACEHOLDER", a run with nmax = 512 still going)
  remained at 12:45 UTC; snapshot of the report as read:
  `scratch_final/eleventh_report_snapshot_1242.md`.
* Code changes (patch scripts `scratch_ckerr/patch11/patch_core.py`, `patch_verify.py`,
  `patch_verify2.py`, `patch_scan.py`, `patch_negctl.py`; development copies
  `scratch_ckerr/new3/`, `new4/`; previous installed versions and outputs in
  `scratch_ckerr/old_installed4/`):
  - `cdk_core.py`: the graded mesh is now a module-level function `graded_mesh(n, fe,
    refine_last=True)` with the same arithmetic (`patch11/test_mesh_refactor4.py`: break
    points identical to those of the installed version in 112 cases, and with
    `refine_last=False` identical to those of the pre-ninth-review version
    `old_installed3/` in 112 cases; |f′| from 0.9 to 0, levels 4…512); attribute
    `refine_last` of `ChargedDK` (negative control only); cache of `_closed_setup` keyed
    on precision, rods, b_k, z_start, with an assertion b_k ≠ 0; docstrings corrected (SER-1,
    COS-1, COS-2, COS-10, COS-11) and the comment on what the convergence test bounds
    extended (MIN-2). No change of the arithmetic of any quadrature.
  - `verify_charged_double_kerr.py`: `closed_diff` now also in `w_4d`, `w_eqs`,
    `asym()` of (C5) and both loops of (C6); maxima printed in (C10) and asserted < 1e-22
    (SER-1, fix (a)); `assert abs(om_ax) < 1e-20` in (C1) and (C8); exact
    `signature`/`same_solution` (35 digits, `mp.mpf(x) == y`; MIN-4); the negative control
    asserts 'not converged' in the message, is run a second time with the pre-ninth-review
    mesh and prints the result (MIN-1); new `mesh_defects` and a regression test of the
    mesh nesting in (C10) (7 values of |f′| × 5 levels, new mesh and old mesh); docstrings
    (COS-3, MIN-5).
  - `scan_charged_double_kerr.py`: `closed_diff` in `asym()`; the value returned by
    `V.w_4d` asserted; |ω′| by quadrature at the axis points asserted < 1e-20 (also for the
    vacuum solution of each set); unknown command-line arguments rejected (COS-9);
    docstring.
  - Call-site audit after the changes (grep of `omega(`, `omega_raw(`, `alpha_axis(`,
    `axis_residuals(` in both scripts): every value of ω′ obtained by the path quadrature
    is now compared — off the axis with the quadrature-free expression (at c = 0 in (C0):
    with the Belinski–Zakharov metric), on the axis with zero (the axis conditions are also
    re-evaluated with the quadrature-free expression) — except the deliberately refused
    evaluations of the negative control and the iterations inside the root finder.
* Development runs (from `scratch_ckerr/new3/`, started 12:23:23 UTC, both at once):
  - `verify_charged_double_kerr.py`: exit 0, 744 s, "ALL CHARGED DOUBLE-KERR CHECKS PASSED";
    diff against the installed output (timings masked): 9 added lines, no other change. New
    figures: 3.17e-31 over the 15 evaluations of (C2) (6 along complex paths, largest |ω′| =
    38.81), 1.33e-28 over the 36 points of (C3), 1.03e-31 over the 5 values of (C5), 4.95e-31
    over the 10 evaluations of (C6) (all along complex paths); mesh regression test: 0
    violations in 35 cases, old mesh: violations in 35 of 35 cases.
  - `scan_charged_double_kerr.py`: exit 0, 1519 s, "ALL SCAN CHECKS PASSED (3 sets: S1, S2,
    S3)"; diff: 6 added lines (two per set), no other change. New figures (S1, S2, S3): at
    the three radii 2.25e-31, 2.0e-32, 1.07e-32; at the two 4D points 2.62e-31, 1.71e-31,
    1.44e-30; max |ω′| by quadrature at five axis points 6.31e-30, 4.93e-32, 1.97e-31;
    vacuum solution at two axis points 3.94e-31, 0.0, 0.0.
  - Extended negative control alone (`patch11/test_negctl.py`, from `new4/`, 92 s): the
    tangential direction is refused with the present mesh and with the earlier mesh (both
    "detour quadrature not converged at (0.6671411, -1.8807872)", level 64) — the eleventh
    reviewer's observation, now shown by the script itself.
* Installed in solution/ at 12:39:52 UTC: `cdk_core.py`, `verify_charged_double_kerr.py`,
  `scan_charged_double_kerr.py` (sha256 equal to `scratch_ckerr/new4/`). Final rerun of all
  twelve scripts from solution/ started at the same time (`scratch_final/final_rerun.sh`,
  outputs in `scratch_final/final_run/`). At 12:46 UTC the ten scripts other than the two
  charged ones had finished: exit 0, empty stderr, outputs identical to the saved ones
  (`scratch_final/compare_final.sh`) except one line of `verify_maxwell_invariance.out`,
  where a Python set of three expressions is printed in an order that depends on the hash
  seed. That print now sorts the set (one-line change of `verify_maxwell_invariance.py`,
  12:48 UTC; previous version: `scratch_final/verify_maxwell_invariance_before_sort.py`);
  three runs give identical outputs; new output installed 12:49 UTC.
* Text: `scratch_final/fix11_a.py` (10 replacements in solution.md: MIN-3 intervals; remarks
  (b), (c), (e) of item 12 — what is compared, "difference divided by 1 + |ω|", the meaning
  of the figure 5.3·10⁻²⁵, the negative control and the mesh test, crossings, "first set"
  instead of "each set", J of the counter-rotating set; two rows of §8), `fix11_b.py`
  (account of the eleventh review in item 10, review-status paragraph, item 9(iii)),
  `fix11_readme.py` (6 replacements). Snapshots before these edits:
  `scratch_final/solution_before_review11_fixes.md`, `README_before_review11_fixes.md`,
  `status_before_review11_fixes.json`. solution.md has 2838 lines, none over the reflow
  limit.
* status.json updated (12:49 UTC).

## 2026-12-27 13:00:00 UTC — eleventh report final (12:57 UTC); text adjusted; main charged script rerun from solution/ and installed

* The eleventh reviewer agent terminated at about 12:58 UTC; final report
  `review_eleven/REPORT_eleventh_review.md` (12:57 UTC, 65 kB). Its §0 and §6 record
  accurately that I began to act on its complete draft of 12:12 UTC (status.json of 12:17 UTC
  cites that time), and that the review covers the code and outputs as installed until
  12:39:52 UTC (sha256 listed there; copies in `review_eleven/new/` and
  `scratch_ckerr/old_installed4/`) and the text as it stood until 12:49 UTC — NOT the code
  installed at 12:39:52, the corrected text or the rerun. "No finding was added, withdrawn
  or reclassified after 12:09." Additions of the final version that concern my text (diff
  against my snapshot `scratch_final/eleventh_report_snapshot_1242.md`):
  - the maximum over the 36 values compared by the reviewer is 1.44·10⁻³⁰; my new text had
    "largest difference 1.4·10⁻³⁰" (rounded to nearest; as a bound it would be 1.5·10⁻³⁰).
    Corrected to 1.44·10⁻³⁰ in solution.md (items 10, 12(c)) and README.md.
  - my sentence that the reviewer ran the ninth reviewer's case "with the present code"
    referred to the version it reviewed, not to the one installed since. Reworded (the
    later additions do not touch the quadrature); and the result is now stronger: with the
    default nmax = 512 the comparison of levels fails at every level 16…512 (5261 s of one
    process), and the ninth reviewer's own scripts, run on the reviewed core, end with "not
    converged" for δ = 10⁻¹⁹, 10⁻²², 10⁻²⁴.
  - MIN-2: the measured range is 1.65·10⁻³¹/δ … 4.85·10⁻³¹/δ (30 runs), "ten to eleven
    orders" better at 40 digits. Text of item 12(c) adjusted ("between 1.6·10⁻³¹/δ and
    4.9·10⁻³¹/δ").
  - §3 F, new: in the four parameter sets no line z = const meets an ergosurface twice
    (rows 0.00025 apart; `review_eleven/code/f1_two_crossings.py`), so legs with two
    crossings do not exist there; smallest |n·d| of the direction used: 0.924682, 0.924025,
    0.924990, 0.924105 in the four sets. Added to item 12(c) and to the account in item 10.
  - SER-1 detail: the reviewer now counts the values of (C2) that were not compared as 10
    evaluations at 8 points (the 5 vacuum-seed evaluations are at points of (C0)). My
    script compares all 15 evaluations of (C2), which is what the text says.
  Patch: `scratch_final/fix11_c.py` (7 replacements in solution.md, 1 in README.md); the
  account in item 10 now also says which version the eleventh review covers and that the
  corrections were begun from the 12:12 draft. Two README bullets re-wrapped
  (`scratch_final/rewrap_readme_bullets.py`, word sequence asserted unchanged).
* Final rerun, continued: `verify_charged_double_kerr.py` from solution/ with the installed
  code: 12:46:07–12:58:58 UTC, exit 0, 771 s, empty stderr, "ALL CHARGED DOUBLE-KERR CHECKS
  PASSED". Against the previous installed output (`scratch_ckerr/old_installed4/`, timings
  masked): 10 added lines, every earlier line identical. Against the development run of
  12:23: identical except the two lines of the extended negative control ("the tangential
  direction with the mesh used until the ninth review: REFUSED after level n = 64: 'detour
  quadrature not converged at (0.6671411, -1.8807872)'"). Installed as
  `solution/verify_charged_double_kerr.out` at 12:59:38 UTC.
  `scan_charged_double_kerr.py` started 12:58:58 UTC (last of the twelve).

## 2026-12-27 13:26:16 UTC — final rerun of all twelve scripts complete; outputs installed; status.json rewritten compactly

* `scratch_final/final_rerun.sh` (all twelve scripts, one after the other, from solution/ with
  the installed code): 12:39:52–13:24:07 UTC; every script exit 0 with empty stderr
  (`scratch_final/final_run/summary.txt`). Seconds: verify_reduction 20, verify_identity 6,
  verify_barrier 2, verify_gnc 22, verify_kn 148, verify_kn_axis 32, verify_weyl 38,
  verify_mp 7, verify_maxwell_invariance 14, verify_double_kerr 86,
  verify_charged_double_kerr 771, scan_charged_double_kerr 1509.
* Comparison with the previously saved outputs: seven byte-identical (identity, barrier, gnc,
  kn, kn_axis, weyl, mp); verify_reduction and verify_double_kerr differ in printed timings
  only; verify_maxwell_invariance as described in the entry of 12:50 (one set now printed
  sorted; re-run at 12:48); verify_charged_double_kerr: 10 added lines, every earlier line
  identical; scan_charged_double_kerr: 6 added lines (two per set), every earlier line
  identical, and identical to the development run of 12:23 (timings masked).
* Installed: all twelve outputs of the final rerun are now the saved outputs in solution/
  (cmp against `scratch_final/final_run/`: equal), each newer than its script and the
  modules it uses (dk_core.py for verify_double_kerr; dk_core.py, cdk_core.py for
  verify_charged_double_kerr; these and verify_charged_double_kerr.py for the scan).
* New figures quoted in the text, checked against the installed outputs: main script (C10)
  3.17e-31 → "3.2·10⁻³¹" (15 evaluations of (C2)), 1.03e-31 → "1.1·10⁻³¹" (5 values of (C5)),
  4.95e-31 → "5·10⁻³¹" (10 evaluations of (C6)); mesh test 0 violations in 35 cases, old mesh
  35 of 35; scan: max over the sets 2.25e-31 → "2.3·10⁻³¹" (three radii), 1.44e-30 →
  "1.5·10⁻³⁰" (two 4D points).
* Run-time statements: verify_kn "two to three minutes" (148 s under load; was "about two
  minutes") in solution.md §8 and README; the others unchanged and consistent with this run
  (771 s; 1509 s).
* status.json: field "verified" rewritten compactly (`scratch_final/status_compact.py`;
  13829 → 5526 characters; the chronological narrative is in this log and in solution.md §7
  item 10); open issue on Corollary C brought in line with the three cited facts.

## 2026-12-27 13:29:01 UTC — thirteenth review started (final audit)

* Frozen copies made at 13:28:30 UTC: `review_thirteen/solution_frozen.md` (2847 lines,
  sha256 2741b6cd…), `README_frozen.md` (352 lines, sha256 8efa6055…),
  `status_frozen.json` (sha256 2cad4ac0…) — identical to solution/solution.md, README.md,
  status.json at that time.
* One fresh agent launched with the brief `scratch_final/prompt_thirteen.txt` (no network;
  writes only inside review_thirteen/): A. consistency audit of README / status / solution
  (statements, conditions of Corollary C in all places, leftovers of earlier versions,
  cross-references); B. the changes made in response to the eleventh review (code delta
  `scratch_ckerr/old_installed4/` → `solution/`, every call site of the quadrature and how
  its value is checked, outputs, every quoted number, re-run of the main charged script from
  a private copy, verify_maxwell_invariance.py twice); C. cold read of Lemma 11,
  Proposition 12, Corollary C with Remark (i); D. twelve quotations against the local copies
  of the sources. Report: `review_thirteen/REPORT_thirteenth_review.md`.
* While it runs, the three documents are not edited except status.json (hourly update).

## 2026-12-27 14:25:56 UTC — thirteenth review reported (final report 14:15 UTC): no fatal, no serious finding; corrections made

* Report: `review_thirteen/REPORT_thirteenth_review.md` (431 lines; scripts in code/, outputs and diffs in
  out/, private runs in run/ and run_mi/). The agent finished at 14:15 UTC; this time nothing was changed
  before the final report existed (at 14:13 UTC solution.md and README.md were still identical to the frozen
  copies; status.json differed in the time stamp and in the sentence about this review, changed at 14:00:43).
* Verdict: no FATAL, no SERIOUS; MIN-1 and COS-1…COS-12.
  What it verified: verify_charged_double_kerr.py re-run in full from a private copy (13:29:32–13:42:22 UTC,
  exit 0, stderr empty) = saved output except the elapsed times; verify_maxwell_invariance.py twice,
  byte-identical to the saved output; all twelve outputs newer than their scripts/modules; code diff
  old_installed4 → solution: no arithmetic of an earlier output line changed; table of every call site of
  omega / omega_raw with the check applied to the value; every number quoted from the test bed in
  solution.md §7 item 12, §8, README, status.json agrees with the outputs, bounds rounded in the safe
  direction; account of the eleventh review complete; cold read of Lemma 11 (a)–(e), Proposition 12 (facts
  (1)–(3), Steps 1–7), Corollary C (Steps 1–4, Remark (i)): no error, none introduced by the edits made after
  the twelfth review; 30 groups of quotations (71 pieces) verbatim except one capital letter.
* Findings and what was done (snapshots before the edits: `scratch_final/solution_before_review13_fixes.md`,
  `README_before_review13_fixes.md`, `status_before_review13_fixes.json`; patch scripts
  `scratch_final/fix13_a.py` (12 replacements in solution.md), `fix13_b.py` (1 in solution.md, 10 in
  README.md), `fix13_c.py` (1 in solution.md), `status_fix13.py`; each replacement asserted to match
  exactly once):
  - MIN-1 status.json headline and open issue on Corollary C did not say that Corollary C inherits the
    dependence of Theorem B on (S1)–(S6) → sentence replaced as proposed; open issue completed; the same
    point added to the Limitations bullet of the README.
  - COS-1 item 12(c): "on the axis compared with zero" is not true of the value 0.0791 of test (C1) (vacuum
    b1, b4), which is compared with the axis value of the quadrature-free expression; and the seven
    off-axis values of (C0) (c = 0) are compared with the Belinski–Zakharov form (tolerance 1e-18, output
    2.58e-25) → sentence completed (the reviewer's "(b)" is remark (a) of item 12); README and status
    likewise.
  - COS-2 the list of groups compared in (C10) omitted the repeated comparison in (C3) (36 evaluations at
    the first 36 sample points) → added.
  - COS-3 "the same at all refinement levels" was presented as measured by the eleventh reviewer; its
    report argues it → reworded as proposed.
  - COS-4 README and status: the eleventh reviewer reproduced the outputs of the scripts "as they then
    stood" → reworded.
  - COS-5 quotation "[i]n a forthcoming work" (capital in the source).
  - COS-6 pointers "Steps 1, 3" in the statement of Corollary C and in reference 21.
  - COS-7 superseded sentence on the Maxwell potential in status.json → replaced.
  - COS-8 arXiv:2212.14826, mentioned in §9, was missing from the reference list → reference 23 (abstract
    read today in the local copy fetched on 26 Dec; not used); added to the README list (context only).
  - COS-9 notation: the denominator 1 − c²ε₀ of item 12(c) is now 𝔇; the Warning on notation now covers
    b, b_k, M, Q, J.
  - COS-10 mesh_defects sorts the level-2n mesh instead of testing that it is increasing (the reviewer
    tested it: increasing in 30 of 30 cases) → no code change (it would require re-running both charged
    scripts for a point that is not a defect of the test as described); recorded in the account of the
    review in §7 item 10.
  - COS-11 clause "up to which Z is smooth" added to the sentence stating the reading of item 2 (Step 3
    of the proof of Corollary C).
  - COS-12 stale statements: §7 item 9(iii), new paragraph on the thirteenth review and new review-status
    paragraph in item 10; README ("Thirteen independent reviewer agents…", new sentences, directory and
    report lists, "Checked by the author only (so far)"); status.json.
* No script and no output file was changed. `python3 scratch_final/reflow_long.py solution/solution.md
  check` → 0 lines split; solution.md now 2907 lines, README.md 373 lines.
* status.json updated 14:25:14 UTC.
* Still "checked by the author only": these textual corrections; and the last run of
  scan_charged_double_kerr.py in its present form (the thirteenth reviewer audited the code changes and
  the output but did not run it). Next: one last narrow check by a fresh agent of exactly these two points
  (re-run of the scan and of the ten small scripts from private copies; the thirteenth-review edits
  against the report).

## 2026-12-27 14:26:45 UTC — fourteenth (narrow) check started

* Frozen copies made at 14:26:08 UTC in `review_fourteen/` (solution_frozen.md sha256 d123d286…,
  README_frozen.md 894c1fc2…, status_frozen.json f907fe43…).
* One fresh agent (no network; writes only inside review_fourteen/), two tasks: (A) run
  scan_charged_double_kerr.py and the ten small scripts from private copies and compare the outputs
  with the saved ones (the thirteenth reviewer had re-run verify_charged_double_kerr.py and
  verify_maxwell_invariance.py only); (B) the corrections made in response to the thirteenth review,
  finding by finding, against the report, the scripts, the outputs and the sources; stale statements.
  Report: `review_fourteen/REPORT_fourteenth_check.md`.
* The three documents are not edited while it runs, except status.json (hourly).

## 2026-12-27 15:08:00 UTC — fourteenth (narrow) check reported: all eleven outputs reproduced; no fatal, no serious finding; corrections made

* Report: `review_fourteen/REPORT_fourteenth_check.md` (final version 14:59 UTC; scripts in code/, outputs in
  out/, private copies of the 14 .py files in run/, sha256 identical to solution/). Nothing was edited in
  the three documents while it ran (at 14:58 UTC they were byte-identical to the frozen copies).
* Task A (reproduction from private copies): verify_identity, verify_barrier, verify_gnc, verify_kn,
  verify_kn_axis, verify_weyl, verify_mp, verify_maxwell_invariance: exit 0, stderr empty, outputs
  byte-identical to the saved ones; verify_reduction: 3 lines differ (printed seconds); verify_double_kerr:
  5 lines differ ("(elapsed N s)"); scan_charged_double_kerr: 14:27:21–14:52:53 UTC (1532 s), exit 0, stderr
  empty, 3 of 40 lines differ ("(elapsed N s)": 863/837, 1189/1159, 1531/1509). With the thirteenth
  reviewer's run of verify_charged_double_kerr.py, each of the twelve scripts in its present form has now
  been run by a reviewer with the saved output as result.
* Task B (corrections made after the thirteenth review): all thirteen findings addressed; the new sentences
  of item 12(c), reference 23, the pointers "Steps 1, 3", the clause in Step 3 and the quotation agree
  with their evidence; replaying fix13_a/b/c.py reproduces the frozen files exactly.
* Findings: F14-M1 (the list of what the thirteenth review did not cover omitted the proof of Theorem B,
  which is in §6; and "ten small scripts other than …" are nine), F14-M2 (status.json: list of corrected
  places incomplete), F14-M3 (the "author only" sentences named the scan run only; verify_double_kerr.py
  in its present form had not been run by a reviewer either — closed by Task A); F14-C1 (additions to
  the Warning on notation: soliton constants are in items 10 and 12, not 11; b is also a complex number
  in the proof of Lemma 2; M[·] in §8; the wrong item number had been taken over from the thirteenth
  report's proposal), F14-C2 ("The last three groups" had become ambiguous after the insertions),
  F14-C3 (description of COS-9 too narrow), F14-C4 ("addressed" for COS-10 means "recorded"), F14-C5
  (six ragged source lines). Remark: "as a referee" is the wording of my instruction, not of the report.
* Corrections (snapshots `scratch_final/{solution,README,status}_before_check14_fixes.*`; scripts
  `scratch_final/fix14_a.py` (6 replacements in solution.md), `fix14_readme.py` (4 in README.md),
  `status_fix14.py`, and `rewrap_par.py` — re-wraps a run of lines and asserts that the word sequence
  is unchanged — applied to three passages of solution.md and to the reviews bullet of the README):
  all eight findings addressed with the proposed texts (adapted); new review-status paragraph in §7
  item 10; README: sentence on the reproduction by reviewers, review_fourteen/ in the directory list,
  account of the fourteenth check, "Checked by the author only: what was changed in response to that
  last check"; status.json likewise (updated 15:07:16 UTC).
* Own checks after the edits: word-level diff against the snapshots shows only the intended changes;
  reflow check 0 lines split; no doubled words; the five quotation-check scripts pass
  (python3 -I scratch_final/check_quotes_*.py); solution.md 2917 lines, README.md 383 lines.
* No further review is planned: what was changed after the fourteenth check (and what will be added
  for the final literature sweep) is checked by the author only, and the documents say so.

## 2026-12-27 15:34:45 UTC — remark on the Israel–Wilson–Perjés candidates added (author-checked only)

* Why: the Living Review (§3.2.2, "Candidate metrics") names three candidate families for multi-black-hole
  solutions; the write-up discussed the multi-soliton/double-Kerr family (test beds) and Weinstein's
  harmonic-map solutions (Theorem B) but did not mention the third, the Israel–Wilson–Perjés (IWP) metrics.
* Sources opened for this: arXiv:gr-qc/0512116 (Chruściel–Reall–Tod; abs page, PDF and TeX source fetched
  from arxiv.org at about 15:15–15:27 UTC, three requests several seconds apart; stored in
  sources/gr-qc_0512116/; abstract, §§1–2, Theorems 1.1–1.3 read; eq. (2.24) with its overbars read in the
  TeX source); arXiv:2608.24843 (Hirsch–Zhang, in sources/ since 26 Dec but not cited so far; abstract, §1,
  Definitions 2.1–2.3 read); Living Review §3.2.2, §6 eq. (6.1), §7.3 re-read.
* Observation: for a metric of IWP form g = −V(dt+θ)² + V⁻¹δ with K = ∂_t and η the rotation field of the
  flat base, W = x²+y², g⁻¹(dW,dW) = 4VW and formula (1) gives e^{−2α} = VX/W = 1 − g(K,η)²/W ≤ 1, i.e.
  α ≥ 0 — opposite to Proposition 9 (α ≤ 0 in a regular exterior of the class). Hence a regular exterior
  of the class which is of IWP form on an open set has α ≡ 0 and is Majumdar–Papapetrou (any N ≥ 1; the
  part of the proof of Theorem B after "α ≡ 0" and Appendix C do not use N ≥ 2).
* Status of this observation: NOT a new result (N ≥ 2: contained in Theorem B; in general a special case of
  Chruściel–Reall–Tod / Hirsch–Zhang where their hypotheses hold). Recorded as a consistency check and as
  context: IWP metrics can never contain a rotating component (Killing field causal everywhere).
* Idea considered and dropped: by inversion covariance of the operator 𝒫 (𝒫[V∘I] = |x|⁻⁴ 𝒫[V]∘I for the
  inversion I about an axis point) Lemma 4 has a version at infinity, and with the expansion
  α ≈ −(M² − Q² − P²) sin²ϑ/(2r²) (verified for Kerr–Newman only) this would give the mass–charge inequality
  with rigidity in the class. Not pursued: the expansion would have to be proved in the class, and the
  statement is known (Hirsch–Zhang 2026). Nothing about it is claimed in the documents.
* New script solution/verify_iwp.py (sympy, exact; 17 identities = 0; 37 finite sample values of α for
  Kerr–Newman with q = m, minimum 0; e^{2α} = 1 − (m²−q²) sin²ϑ/r² + O(r⁻³) for all Kerr–Newman); two
  slips in the first version of the script were fixed before any text was written (sample points with
  X ≤ 0 or with K null are now reported as such; the series check uses sin²ϑ as a symbol). Final run
  15:31:03–15:31:28 UTC, exit 0, empty stderr, output solution/verify_iwp.out.
* Documents: solution.md — new bullet in §9 (86 lines), row in the table of §8 and run line, references 24
  and 25, one sentence in the review-status paragraph of §7 item 10 ("the twelve scripts of that time";
  the new material is checked by ourselves only), one clause in the Warning on notation
  (scratch_final/fix15_iwp.py, 7 replacements; three passages re-wrapped with rewrap_par.py; snapshot
  scratch_final/solution_before_iwp.md; now 3011 lines, reflow check 0 lines split). README.md — line in
  the reproduction block, "first twelve scripts … the thirteenth … run by the author only", two sources,
  paragraph "A remark on a classical family of candidates", extended "Checked by the author only"
  (scratch_final/fix15_readme.py, 5 replacements; snapshot README_before_iwp.md). status.json — verified /
  novelty extended (scratch_final/status_fix15.py; snapshot status_before_iwp.json), claim and headline
  unchanged.
* Quotations: all 10 source quotations of the new bullet found verbatim in the three sources
  (python3 -I scratch_final/check_quotes_iwp_bullet.py; also check_quotes_new15.py, 13 of 13).

## 2026-12-27 15:37:10 UTC — narrow check of the new remark started (change of plan)

* Correction to the previous entry: solution.md has 3009 lines after the re-wrapping (not 3011).
* Change of plan: the 15:08 entry said that no further review was planned. Since new material with a
  (short) argument has been added, a fresh agent was asked for a narrow check of it: frozen copies of
  solution.md, README.md, status.json, verify_iwp.py and verify_iwp.out in review_fifteen/frozen/
  (15:36:15 UTC); tasks: re-derive the algebra of remark (iii) with its own script; decide whether the
  proof of Theorem B after "α ≡ 0" and Appendix C use N ≥ 2 anywhere; check all quotations and
  paraphrases against the three sources; run verify_iwp.py from a copy; check the consistency of the
  accompanying edits (script counts, references 24–25, notation, "checked by the author only").
  No network use. Report expected in review_fifteen/REPORT_fifteenth_check.md. Until it reports, the
  documents continue to say that the new material is checked by the author only.

## 2026-12-27 15:58:57 UTC — adversarial test of the weakest step (horizon poles, charged rotating case); a new line of attack on the analyticity hypothesis

* Instruction received (automatic, about 15:39 UTC): before stopping, review the result adversarially
  (find the weakest step and test it), then attack the main open part with an approach not tried yet.
* Weakest step chosen: Lemma 6 at the points where a non-degenerate horizon component meets the axis
  (the "poles"), in the charged rotating case. This is the step that replaces hypothesis (A2) of
  arXiv:2609.11140, and it is the one for which the literature says that the charged asymptotics
  "remain to be verified in forthcoming work" (arXiv:2611.02663). The earlier numerical checks of the
  charged test bed looked at the poles only through the quadrature for ω′.
* Test: new script solution/verify_charged_poles.py (run about 15:48 UTC, 2 s, exit 0, empty stderr,
  output solution/verify_charged_poles.out). It uses the closed-form ω′ (no quadrature), re-solves the
  two axis conditions of the MAIN charged solution from closed-form axis values (b1, b4 agree with the
  printed values to 5.1e-27 and 2.3e-26), and evaluates α′ on semicircles of radius s = 1e-2, 1e-4,
  1e-6, 1e-8 around each of the four poles (25 angles each, working precision 100 digits). Result:
  max|α′ − b_adj − ln cos(Θ/2)| = 3.3e-3, 3.2e-5, 3.2e-7, 3.2e-9 (pole z = −3), 7.0e-3 … 7.0e-9
  (z = −1, strut side, b_adj = b′ = −0.3751912273049351), 6.4e-3 … 6.4e-9 (z = 1, strut side),
  2.9e-3 … 2.9e-9 (z = 3.4): linear in s, as Lemma 6 predicts (Θ = Weyl polar angle at the pole,
  measured from the adjoining axis rod; b_adj = value of α′ on that rod). max(α′ − b_adj) = −1.25e-7
  < 0; X′ > 0 at all sample points; 8, 11, 10, 8 of the 25 points per semicircle lie in ergoregions.
  The step survives the test. This is numerical evidence on one explicit solution, not part of any
  proof. Not yet entered in solution.md / README.md / status.json (next).
* scripts/final_sweep.py (for the last literature sweep, not yet run): two arXiv queries added
  ("Israel-Wilson-Perjes"; "maximally charged" black hole, gr-qc) and one INSPIRE query (papers citing
  arXiv:2608.24843); now 24 arXiv and 9 INSPIRE queries.
* New line of attack on the open part (smooth spacetimes that are not assumed axisymmetric): weaken the
  analyticity hypothesis of Corollary C to analyticity near the set where K is not timelike (horizon
  and ergoset), using the classical fact that stationary Einstein–Maxwell fields are analytic where K
  is timelike. Source opened for this: Tod, arXiv:0704.2508 (PDF fetched about 15:50 UTC into
  sources/0704.2508/; until now only its abstract had been read; now read: §1, §2.1–2.2, §3.1–3.2 in
  full, §2.3 and §3.3 (non-inheriting fields) more quickly). §3.2 there: for inheriting fields "in
  harmonic coordinates the system is elliptic, Theorem 1.1 applies and solutions are analytic"
  (Theorem 1.1 = Morrey's theorem; the comoving coordinates are from a theorem of Müller zum Hagen;
  neither of these two older papers was opened). Also re-read: Living Review §3.1 ("analyticity of
  stationary electrovacuum metrics is a standard property [245, 243] when the Killing vector is
  timelike") and §3.4.2 ("Rigidity without analyticity").
  Plan of the argument: (1) two charts of the smooth atlas in which g is analytic are analytically
  related (a smooth isometry between analytic pseudo-Riemannian metrics is analytic: exponential
  maps); (2) hence the set P of points near which g and F are analytic in some chart is an open,
  K-invariant analytic manifold; (3) P contains the points where K is timelike (cited theorem) and, by
  hypothesis, the points of D ∪ E⁺ where it is not; (4) apply Corollary C to the component of P
  containing D ∪ E⁺ (its domain of outer communications and event horizon are those of M).
  Other approaches to the smooth case considered and dropped (nothing claimed): extending the horizon
  Killing field through the ergoregion needs unique continuation across timelike hypersurfaces
  (Living Review §3.4.2: "the general case remains open"); dropping L_η F = 0 in the smooth
  axisymmetric class fails because circularity (hence the whole structure theory) needs it.

## 2026-12-27 16:10:16 UTC — Corollary C′ (analyticity needed only near the horizon and the ergoset) and the pole test entered in the documents (author-checked only)

* Result of the new line of attack: **Corollary C′** (solution.md, Remark (v) after Corollary C). A
  smooth spacetime satisfying the hypotheses of Corollary C except analyticity, in which every point
  of Z = {p ∈ D ∪ E⁺ : g(K,K) ≥ 0} has a chart of the smooth atlas with analytic components of g and
  F, has no rotating horizon component. Proof in five steps: (a) two charts in which g is analytic are
  analytically related (a smooth isometry between analytic metrics is analytic: exponential maps,
  analytic inverse function theorem); (b) the set P of points with such charts for g and F is an
  open analytic manifold, invariant under the flow of K; (c) P ⊃ D ∪ E⁺: points where K is timelike
  by the cited theorem (T) (Tod arXiv:0704.2508 §§3.1–3.2, after Müller zum Hagen; Morrey), the
  others by hypothesis (K is not timelike on the null hypersurface E⁺); (d) the component M₀ of P
  containing D ∪ E⁺ is an analytic I⁺-regular spacetime with the same domain of outer
  communications, horizon, charges and asymptotics (uses the two causal facts of Step 3 of the proof
  of Proposition 12); (e) Corollary C applied to M₀.
  Status: an elementary observation, not claimed as a new idea (the analyticity where K is timelike is
  classical; Living Review §3.1: "a standard property"); not found stated in the sources opened. It
  enlarges the class in which the question is answered, but does not touch the open smooth case (the
  difficulty is at the horizon and in the ergoregion, where the reduced equations are not elliptic).
  Conditional on Corollary C and on (T); the elliptic system of Tod's paper was not re-derived, and
  the papers of Müller zum Hagen and Morrey were not opened (bibliographic data quoted from Tod).
  Weakest point of the new argument, examined: that the analytic (harmonic) charts of (T) belong to
  the smooth atlas. Besides the direct reason (flow-box coordinates, elliptic regularity) there is a
  robust one, now stated in the text: a chart of class C² relative to the smooth atlas in which g is
  smooth is smooth relative to it, by the exponential-map argument of step (a).
* solution.md (scratch_final/fix16_poles_cprime.py, 19 replacements; snapshot
  scratch_final/solution_before_fix16.md; now 3180 lines; reflow check 0 lines split after
  re-wrapping the timing paragraph of §8): Remark (v) (108 lines); remark (f) of §7 item 12 and one
  sentence in §7 item 3 (pole test); §8 (row for verify_charged_poles.py, run line, timing); §0.1
  item 3, §0.2, §0.3 (three places), §6.1 (two places); reference 20 (Tod 0704.2508: now "read …;
  used in Corollary C′"); §9 remark (c) on (A1) (the sentence "we read only the abstract" replaced);
  list of standard facts not looked up (five added); works not opened but used (Müller zum Hagen,
  Morrey); review-status paragraph of §7 item 10 (the new material is listed as checked by ourselves
  only). One wording fix afterwards ("where K is not timelike and … not elliptic").
* README.md (scratch_final/fix16_readme.py, 14 replacements; snapshot README_before_fix16.md; 443
  lines): head, new bullet "Corollary C′", answer paragraph, Method item 7, pole test in the
  numerical-evidence paragraph, reproduction line and "thirteenth and fourteenth … run by the author
  only", Tod's paper moved from "context only" to the sources used, Limitations (three places),
  Novelty. status.json (scratch_final/status_fix16.py; snapshot status_before_fix16.json; updated
  16:09:52Z): headline, verified ("fourteen scripts", pole test, "checked by the author only"),
  novelty, open issues 2 and 3. (A wrong time "about 16:30 UTC" in the novelty field was corrected to
  "about 16:10 UTC" a minute later.)
* Quotations of Remark (v): 8 of 8 found in the sources (python3 -I
  scratch_final/check_quotes_remark_v.py; Tod's paper and the Living Review).
* The fifteenth check (remark on the Israel–Wilson–Perjés metrics) has not reported yet.

## 2026-12-27 16:11:19 UTC — sixteenth narrow check started (Corollary C′ and the pole test)

* Frozen copies (16:10:29 UTC) of solution.md, README.md, status.json, verify_charged_poles.py/.out,
  cdk_core.py, dk_core.py and verify_charged_double_kerr.out in review_sixteen/frozen/. A fresh agent
  is asked (no network; writes only into review_sixteen/) to attack the five-step proof of
  Corollary C′ and the local form (T) of the cited analyticity theorem against Tod's paper, to check
  the eight quotations, to run and sabotage the pole test and spot-check it by an independent
  route, to compare all quoted numbers with the output, and to check the consistency of the
  accompanying edits. Report expected in review_sixteen/REPORT_sixteenth_check.md. Until it and the
  fifteenth check report, the documents say that this material is checked by the author only.

## 2026-12-27 16:21:18 UTC — correction: the mechanism of Corollary C′ is in the recent literature (found by a citation search)

* Search (16:15–16:20 UTC; scripts/sweep_cprime.py and scripts/inspire_recid.py; outputs
  sources/arxiv_search/searchcprime.txt with raw_cprime/, sources/inspire_search/recid_0704.2508.json,
  citing_0704.2508.json, recid_2608.24843.json, citing_2608.24843.json): four arXiv keyword queries
  about analyticity of stationary solutions (nothing new among the hits), and the list of the 6 papers
  citing Tod's paper arXiv:0704.2508 on INSPIRE (recid 748889). One of them is Radu, arXiv:2609.23872,
  already in sources/ (abstract and introduction read on 27 December).
  (A first INSPIRE query "refersto:arxiv:0704.2508" returned 25505 unrelated records: that syntax
  does not work; the record id has to be used. The same wrong syntax had been put into
  scripts/final_sweep.py for arXiv:2608.24843 and arXiv:0704.2508 — to be replaced by
  refersto:recid:3195592 and refersto:recid:748889 before the final sweep. The saved file
  sources/inspire_search/final_cprime_*.json of that first query is meaningless.)
* Finding. Radu's preprint contains the mechanism of steps (a), (b) of the proof of Corollary C′,
  for vacuum: §1 ("By elliptic regularity [43], a stationary vacuum metric is real analytic in the
  region where the stationary Killing vector-field T is timelike …") and the proof of Proposition
  5.2 ("… the theorem of Müller zum Hagen [43] (see also [50]) provides local real-analytic charts
  in which g is real analytic. Since any local isometry φ takes the normal-coordinate form … overlaps
  between such charts are real analytic, so (E, g) is a real-analytic vacuum space-time"; [50] is
  Tod's paper). Alexakis, arXiv:2612.32747 §1.4, uses the analyticity of the region where T is
  timelike with Nomizu's theorem. So the sentence written at 16:10 ("an elementary observation …
  not found stated in the sources opened") understated the overlap: the idea is not new, and both
  preprints were among the sources whose introductions we had read. Corrected everywhere:
  solution.md, Remark (v): the last sentence of the Comments replaced by a paragraph "Not new as
  an idea" with six quotations from the two preprints and a statement of what is added (only the
  statement of Corollary C′ for the electrovacuum multi-black-hole question); references 13 and
  15 updated (scratch_final/fix17_attribution.py, 3 replacements; snapshot
  solution_before_fix17.md; 3207 lines; reflow check 0 lines split). README (bullet "Corollary C′",
  Novelty) and status.json (headline, novelty; updated 16:21 UTC).
  Quotations of Remark (v): now 14, all found (python3 -I scratch_final/check_quotes_remark_v.py,
  extended to the two preprints, comparison with white space removed).
* By-product recorded in the same paragraph (not used): in the class (C1)–(C3), g and F are
  analytic near every point of D (Radu's observation that a constant-coefficient combination of two
  Killing fields spanning a timelike plane is timelike nearby, with (S2), Appendix D and Tod's
  theorem).
* The sixteenth check works from copies frozen at 16:10:29 UTC, i.e. before this correction; the
  corrected paragraph is therefore checked by the author only.

## 2026-12-27 17:02 UTC — fifteenth check (remark on the Israel–Wilson–Perjés metrics): report received, findings applied

* The fifteenth narrow check (one agent, frozen copies of 15:36:15 UTC in `review_fifteen/frozen/`,
  its own scripts in `review_fifteen/run/`) finished at 16:48 UTC. Report:
  `review_fifteen/REPORT_fifteenth_check.md`. **Result: no FATAL, no SERIOUS, 3 MINOR, 9 COSMETIC.**
  - Mathematics of remark (iii) and of the "Checks" re-derived by hand and with three scripts of
    its own (arbitrary non-axisymmetric `V`, `θ_i`; adapted form with general `θ`; Kerr–Newman from
    an orthonormal coframe; negative controls): correct. Logic valid for every `N ≥ 1`.
  - All 12 quotations verbatim; Chruściel–Reall–Tod eqs. (2.13), (2.24), (2.25) read in the TeX
    source and found correctly transcribed; references 24, 25 accurate.
  - `verify_iwp.py` run twice from a private copy: exit 0, empty stderr, output byte-identical
    to `solution/verify_iwp.out`. So thirteen of the fourteen scripts have now been run by a
    reviewer agent with the saved output as result.
  - MINOR M1: "α ≥ 0 for IWP metrics" was stated in four summary sentences (solution.md §9,
    README twice, status.json) without "where the rotation field is spacelike (X > 0)". The
    proof in (iii) was not affected (it works on a subset of D∖𝒜, where X > 0). M2: the lists of
    what had been added after the fourteenth check were incomplete. M3: the statement of the
    authors of arXiv:2608.24843 about the use of an AI system for their Theorem 1.2 (their §1,
    verified verbatim in `sources/2608.24843/paper_clean.txt`, lines 97–98) was not recorded.
  - COSMETIC C1–C9: wording of the heading of (iii) ("by Proposition 9 alone"), direction of an
    inclusion in the Checks, Appendix C being written for N ≥ 2, "the null orbit" (it is a
    ring), the "not new" sentence for N = 1, five small points on the sources, notation
    clashes, the notation note of the script, two README passages.
* All twelve points applied (text only; `verify_iwp.py` and its output unchanged):
  `scratch_final/fix18_iwp_review.py` (solution.md, 20 replacements in 8 paragraphs / 2 long
  lines, each matching exactly once, paragraphs re-wrapped; snapshot
  `scratch_final/solution_before_fix18.md`), `scratch_final/fix18_readme.py` (8 replacements;
  snapshot `README_before_fix18.md`), `scratch_final/status_fix18.py` (6 replacements; snapshot
  `status_before_fix18.json`). Deviations from the reviewer's proposed wordings: (C6b) the
  quotation now ends before the symbol ("…is timelike on" the domain of outer communications
  (`𝒟_oc` in their notation)) instead of reproducing the text extraction "Doc"; (C5) the
  Living Review's Theorem 3.2 is quoted in two pieces which avoid its symbol for the exterior,
  and the reason why only extreme Reissner–Nordström has α ≡ 0 among Kerr–Newman black holes
  is given (expansion at infinity: q² = m², then a = 0); (M3) "This is a preprint (v1 of
  25 August 2026)" instead of "unrefereed", which we cannot verify.
* Three clarifications of my own added to the bullet at the same time (checked by me only):
  `θ` is determined *up to a gradient* by the curl equation; in (iii) `θ` is "chosen invariant
  as well"; and a parenthesis in (iii) on the normalisation of `η`: for `η = λ(x∂_y − y∂_x)` the
  same computation gives `e^{−2α} = λ²(1 − g(K,η)²/W)` (by hand: X, W scale with λ², g⁻¹(dW,dW)
  with λ⁴; it agrees with the reviewer's script `review_fifteen/run/a3_eta_normalisation.py`),
  so the unit normalisation is used and is part of the hypothesis; we did not examine in which
  generality the class forces it. (Side computation, not entered in the documents: a Killing
  field η commuting with K projects to a Euclidean Killing field of the flat base; circularity
  (S2) forces its translational part along the rotation axis to vanish, and a patch touching
  the axis forces λ² = 1 by α = 0 there; for a patch away from the axis the question needs a
  continuation argument which I did not pursue — the remark is a consistency check, not a
  result.)
* Review-status statements updated in solution.md (§7 item 10, §8 row of `verify_iwp.py`, header
  of the bullet), README (IWP paragraph, reproduction block, list of reviewer directories,
  Limitations) and status.json (`verified`, `novelty`; also "8 quotations" → 14 for Remark (v)).
  One accidental markdown hazard created by the re-wrapping (a line beginning with "10.")
  removed by hand; all number-initial lines of solution.md were then listed and are intended
  list items.
* Checks after the edits: `python3 -I scratch_final/check_quotes_iwp_bullet.py` → 15 quotations
  (13 from sources, 2 marked as not source quotations), 0 not found;
  `python3 -I scratch_final/check_quotes_remark_v.py` → 14 quotations, 0 not found;
  `python3 scratch_final/reflow_long.py solution/solution.md check` → 0 lines split;
  `python3 scratch_final/consistency_check.py` → ALL CONSISTENCY CHECKS PASSED
  (solution.md 3246 lines, README.md 467 lines).
* Not logged before: (a) `scratch_final/consistency_check.py`, written about 16:25 UTC: checks
  that the 14 scripts have outputs with pass markers that are newer than the scripts, that the
  README block, the §8 table and the run line each list every script once, the fields of
  status.json, the consecutive numbering of the 25 references, that each of the 30 arXiv
  identifiers in the three documents has a directory under `sources/` and an entry in the
  reference list, and line lengths. (b) `scratch_final/check_EB_decomposition.py` (about
  16:00 UTC): numerical check, on random data, that F is recovered algebraically from
  (g, K, E, B) when K is not null (N·F = −K♭∧E + ⋆(K♭∧B), maximal error 7e-15); used for the
  local form of (T) in Remark (v). (c) The wrong INSPIRE query syntax noted at 16:21 UTC was
  corrected in `scripts/final_sweep.py` right afterwards (`refersto:recid:3195592` for
  arXiv:2608.24843, `refersto:recid:748889` for arXiv:0704.2508); that script has not been run
  yet (planned after the next arXiv listing).
* The sixteenth check (Corollary C′ and the pole test) is still running.

## 2026-12-27 17:12 UTC — fifteenth script: computer algebra for the two computations that had been checked by hand only

* While the sixteenth check runs: status.json said "Checked by hand only: the identities of
  Appendix D and the algebra of Lemma 8", and §0.3 of solution.md said that these two short
  computations "have no script". The task asks for algebra to be checked by computer algebra,
  so I wrote `solution/verify_appendix_d.py` (sympy, exact):
  - (D1) arbitrary metric invariant under K = ∂_t, η = ∂_φ (ten arbitrary functions of two
    variables, orthogonal integrability not assumed): `i_η ϖ = g(K,η)η♭ − X K♭`,
    `i_η dϖ = −d(g(K,η)η♭ − X K♭)` and its expansion (all components, symbolic);
    `dϖ(u,v,η) = (i_η dϖ)(u,v)` for arbitrary u, v; and, with u, v solving the constraints of
    γ̇ and T (`η♭(u) = η♭(v) = K♭(u) = 0`, `K♭(v) = 1`), the two evaluations of Step 2 in exact
    rational arithmetic at 20 random points (functions and first derivatives replaced by random
    rationals).
  - (D2) orthogonally integrable metric: `ϖ = −W dt∧dφ`, `dW∧ϖ = W dϖ`; control with
    `g_{t1} ≠ 0`: the identity fails, as it should.
  - (D3) the differential equation `(W/X)′ = f·(W/X)`.
  - (L8) metric (AF) with arbitrary V, θ, γ and an arbitrary t-independent vector field η:
    μ, X, W, X/W as in the paragraph "Algebra" of the proof of Lemma 8, and Cartan's formula for
    dt + θ.
* First run (to /tmp): exit 0, all identities exact 0, 12 s. I then added a non-vacuity count
  and a negative control (the term `g(K,η) dη♭(u,v)` dropped). My first criterion for that
  control was wrong — it demanded a non-zero difference at all 20 points, and the run ended
  with exit status 1 ("control … non-zero at 18 of them — UNEXPECTED"): at two of the random
  points the dropped term is itself zero (the random value of g(K,η) is 0 there). Criterion
  corrected (the control must be non-zero exactly at the points where the dropped term is
  non-zero, and at least at half of the points); the identities themselves never failed.
  Final run 17:10–17:11 UTC: exit 0, empty stderr, 18 s, 16 lines "0  (exact)", both controls
  as expected, "ALL CHECKS PASSED"; output saved as `solution/verify_appendix_d.out`.
* Entered in the documents by `scratch_final/fix19_appendix_d_script.py` (15 replacements, each
  matching exactly once; snapshots `scratch_final/{solution,README,status}_before_fix19.*`):
  solution.md §0.3 (the sentence about computations without a script), Lemma 8 (one sentence
  after the paragraph "Algebra"), Appendix D (a paragraph after the proof), §7 item 10 (review
  status: checked and run by ourselves only), §8 (new row, run line, timing); README
  (reproduction block, sentence on which scripts were run by reviewers, Limitations);
  status.json (`verified`: the sentence "Checked by hand only…" replaced, "all fifteen
  scripts", run time, author-only list; `updated` 17:12:14Z).
* Checks: `reflow_long.py check` → 0 lines split; `consistency_check.py` → ALL CONSISTENCY
  CHECKS PASSED (15 scripts in the README block, in the run line and in the §8 table; 25
  references; 30 arXiv identifiers; solution.md 3262 lines, README.md 471 lines).

## 2026-12-27 17:15 UTC — IWP remark (iii): the hypothesis on the normalisation of η is automatic on invariant sets

* The fifteenth check listed under "not checked": whether a spacetime of the class which is
  IWP with respect to K admits coordinates as in the hypothesis of (iii) (η the unit rotation
  field of the flat base). My first reaction (entry above) was a caveat in the text ("we did
  not examine in which generality the conditions of the class force it"). Worked it out
  instead; the caveat is replaced by a short argument (`scratch_final/fix20_iwp_normalisation.py`,
  snapshot `scratch_final/solution_before_fix20.md`): on a connected open set invariant under
  the flows of K and η, with K = ∂_t and g of the form (IWP), η = η^t ∂_t + η̄ with η̄ a Killing
  field of the flat base and W = |η̄|²; closed orbits and W > 0 exclude zero, translations and
  screw motions with a translation part; period 2π makes λ an integer; freeness of the
  ℝ × U(1) action on D∖𝒜 (Appendix C, Step 1; only (S1) and a cited fact) gives λ = ±1; and
  the component η^t ∂_t does not change W or e^{−2α} = VX/W = 1 − g(K,η)²/W (algebra of
  Lemma 8, now checked in block (L8) of `verify_appendix_d.py` for an arbitrary t-independent
  η).
* Scratch check `scratch_final/check_iwp_screw.py` (sympy; first version crashed on a
  non-existent `sp.Permutation`, replaced by `sp.LeviCivita`): for η = λ(x∂_y − y∂_x) + c∂_z
  + η^t(x,y,z)∂_t in the metric (IWP) with arbitrary V, θ: `K♭∧η♭∧dK♭ = V⟨curl θ, η̄⟩`,
  `K♭∧η♭∧dη♭ = μ·K♭∧η♭∧dK♭ − 2λc/V` (so orthogonal integrability alone already gives λc = 0;
  the text uses the closed orbits instead, which is shorter), and for c = 0:
  `W = λ²(x²+y²)`, `e^{−2α} = λ²(1 − g(K,η)²/W)` with η^t arbitrary. All four differences
  print 0.
* Status of this passage: checked by me only (it is covered by the sentence of §7 item 10 on the
  "three clarifications of our own"). Quote check of the bullet: 15 quotations, 0 not found;
  `consistency_check.py`: passed; `reflow_long.py check`: 0 lines split.

## 2026-12-27 17:28 UTC — sixteenth check (Corollary C′ and the pole test): report received, findings applied

* The sixteenth narrow check (frozen copies of 16:10:29 UTC; report
  `review_sixteen/REPORT_sixteenth_check.md`, scripts and outputs in `review_sixteen/run/`)
  finished about 17:20 UTC. **Verdict: no fatal finding, and no error in the mathematics or in
  the numerics** ("I could not break Corollary C′"; nor the pole test). One SERIOUS finding
  (account of the literature only), 3 MINOR, 8 COSMETIC.
  - Corollary C′: steps (a)–(e) re-derived; D and E⁺ unchanged in M₀ (both inclusions); every
    clause of I⁺-regularity and every hypothesis of Corollary C checked for M₀; (T) compared
    with Tod §§3.1–3.2 (principal symbol block-triangular with Laplacians on the diagonal, so
    Morrey's condition holds, his equations taken as given); all 8 quotations verbatim.
  - Pole test: script re-run from a private copy (exit 0, empty stderr, output identical except
    the elapsed time); 12 sabotaged variants all fail, the control passes; every quoted number
    agrees with the saved output; two independent recomputations of α′ at the four poles —
    Route A with the quadrature of `cdk_core.py` (72 points, max difference 1.8·10⁻²⁴), Route B
    with an implementation of its own of the Ernst potentials and the charging map, classical
    quadratures, independently solved axis conditions (all 400 points, max difference
    1.3·10⁻²⁸; all 16 semicircle maxima, deviations and ergoregion counts reproduced). So
    fourteen of the fifteen scripts have now been run by a reviewer agent with the saved output
    as result (the exception is today's `verify_appendix_d.py`).
  - S1 (serious): the frozen version said "we did not find Corollary C′ stated in the sources
    we opened" without saying that the observation, and its use for extending the Killing field
    outside the ergoregion, are in Alexakis arXiv:2612.32747 (§1.4, §1.6, §3.5), Radu
    arXiv:2609.23872 (§1; §5 has steps (T)+(a)+(b)) and arXiv:2610.09729 (§1), and that
    Chruściel gr-qc/9610010 comments on the analyticity hypothesis. This is the omission I
    had found myself at 16:16 UTC (six minutes after the freeze) for two of the passages and
    corrected at 16:20 (entry above); the reviewer found it independently and found three
    further passages (Alexakis §1.6 and §3.5 — the latter for several horizon components —
    and Radu's second preprint), which are now quoted too. The lesson is the same as after the
    eighth review: before writing "we did not find", re-read the opened sources for the
    specific claim. Recorded as a serious finding in all three documents.
  - M1: step (a) is the proof of Theorem A.1 (Nomizu, unpublished) in Appendix A of
    gr-qc/9610010, which I had listed as read and not cited → cited in step (a), in reference
    21 and in the closing paragraph of the reference list. M2: status.json still listed Tod's
    paper under "context only" → removed there. M3: remark (f) said that the tests of item 11
    "check only the one-sided statement" on the vacuum solutions; in fact
    `verify_double_kerr.py` asserts negativity on two semicircles and |α − α_rod| < 10⁻⁸ at
    angle 10⁻⁵, and the profile was observed by the fourth reviewer and is reported in item 11
    → sentence corrected; the header of `verify_charged_poles.py`, which has the same short
    sentence, is left as it was run (recorded in item 12(f)), so that the reviewer's run of the
    byte-identical script stays valid.
  - C1–C8: wording "needed only where K is not timelike" (title of Remark (v), §6.1, README
    Method 7, status headline) → "at the points of the exterior and of the horizon where…";
    three README items labelled "added last"; step (c) now uses the achronality argument of
    the proof of Lemma 10 instead of the cited smoothness of E⁺; Warning on notation extended;
    "classical theorem" → for Einstein–Maxwell, Tod's own words ("part of the folklore…");
    the C² parenthesis in (T) spelled out; the Living Review quotation completed; four
    wording points on the pole test (working precision is not accuracy; the parameter
    differences 5.1·10⁻²⁷ and 2.31·10⁻²⁶ are those printed; `b_adj` in §7 item 3; `nan` in the
    maxima).
* Applied with `scratch_final/fix21_sixteenth.py` (solution.md: 21 replacements in 14
  paragraphs / lines, each matching exactly once, paragraphs re-wrapped by the new helper
  `scratch_final/paredit.py`), one follow-up replacement (the account of who found which
  passage when: only the passages of arXiv:2609.23872 and of §1.4 of arXiv:2612.32747 were
  found by me at 16:16 UTC, the others come from the report), reference 21, and
  `scratch_final/fix21_readme_status.py` (README and status.json, 15 replacements). Snapshots:
  `scratch_final/{solution,README,status}_before_fix21.*`. No script and no output changed.
* `scratch_final/check_quotes_remark_v.py` extended (sources arXiv:2610.09729 and
  gr-qc/9610010 added; new start marker; `_` and `^` ignored): 19 quotations, 0 not found.
  All other quote checks, `reflow_long.py check` (0 lines split) and `consistency_check.py`
  pass. solution.md has 3342 lines, README.md 497.
* Review status now: thirteen reviews and three narrow checks (fourteenth to sixteenth) by
  automated agents; checked by me only: the changes made in response to the three narrow
  checks, the paragraph "Not new as an idea", three clarifications in the IWP remark, and
  `verify_appendix_d.py`.

## 2026-12-27 17:30 UTC — seventeenth narrow check started

* Frozen copies (17:29:55 UTC) of solution.md, README.md, status.json, the three snapshots taken
  before the corrections of the fifteenth and sixteenth checks (for `diff`), and the scripts
  `verify_appendix_d.py`, `verify_charged_poles.py`, `verify_double_kerr.py`, `verify_iwp.py`
  with outputs, in `review_seventeen/frozen/` (checksums in `review_seventeen/run/frozen_sha256.txt`).
* A fresh agent was asked for a narrow check of what has been checked by me only: (A) the new
  script `verify_appendix_d.py` and the statements about it; (B) the IWP bullet after the
  fifteenth check, in particular my own parenthesis on the normalisation of η; (C) Remark (v)
  after the sixteenth check (quotations, attribution, the account of who found what when, the
  new step (c), the citation of Theorem A.1); (D) remark (f) of §7 item 12; (E) the accounts of
  the fifteenth and sixteenth checks and the script/review counts in the three documents.
  Report expected at `review_seventeen/REPORT_seventeenth_check.md`.
* Small README addition before the freeze: the section "Newer literature" now says that
  arXiv:2612.32747 (§1.4, §1.6, §3.5) and Radu's preprints contain the mechanism of
  Corollary C′ (suggested in S1 of the sixteenth report).

## 2026-12-27 17:47 UTC — smooth variant of Proposition 12 written out (Remark (vi): Proposition 12′, Corollary B′)

While the seventeenth check runs (on copies frozen at 17:29:55 UTC), one more step on the open
(smooth, non-axisymmetric) part, of the modest kind that can be proved: the variant of
Proposition 12 which Remark (iv) only announced ("We did not write out this variant") is now
written out.

* **Proposition 12′** (solution.md, Remark (vi) after Corollary C): smooth spacetime, K as in
  Proposition 12, and a Killing field ζ on an open neighbourhood 𝒩 of D ∪ E⁺ with [K, ζ] = 0,
  L_ζ F = 0, complete 2π-periodic orbits in D, effective action on D. Then the spacetime
  (M″, g″, F″) of Proposition 12 exists in the smooth category and satisfies (C1) in full.
  Proof: Steps 1–3 unchanged; Step 4′ replaces Nomizu: Σ₁ := Σ̃ ∩ 𝒩, ζ^* := Φ^*ζ on
  G := Φ⁻¹(𝒩) ∩ (ℝ × Σ₁), [∂_t, ζ^*] = 0 there, so ζ^* is t-independent on the set G₀ of points
  joined to the slice t = 0 by a segment in G; η″ := the translation-invariant field equal to
  ζ^* on the slice; L_{η″}g″ and L_{η″}F″ are translation-invariant and vanish on G₀ ⊃ {0} × Σ₁,
  hence everywhere; η″ = Φ₀^*ζ on ℝ × Σ̄₀. Steps 5, 6 word for word (no analyticity). Step 7′.
* **Corollary B′**: under these hypotheses and N ≥ 2 the conclusions of Theorem B hold for
  (D ∪ E⁺, g, F) with K and ζ. Comments: what is gained (the axial field is needed only near
  D ∪ E⁺; no analyticity; the smooth question is reduced to the existence of such a field — a
  rigidity theorem delivering it would exclude rotating components next to components of any
  kind) and what is not (the field and L_ζF = 0 are needed slightly behind the horizon, because
  (S1)–(S6) are cited for spacetimes on which the group acts; whether a field on D alone, smooth
  up to E⁺, suffices was not examined; L_ζF = 0 is a hypothesis, Lemma 11 being analytic).
* Considered and not claimed while writing this: (a) deriving L_ζF = 0 from a charged component
  in the smooth case — steps (a)–(c) of Lemma 11 give L_ζ𝓕 = ik𝓕 with k an integer on each
  component of the set where F is non-null (period 2π), and k = 0 on components meeting the
  axis, but components with different k can be separated by null or zero sets of F, so no
  conclusion without analyticity or a density hypothesis; (b) extending a Killing field given on
  D only across E⁺ — for K-invariant fields the horizon is characteristic for the reduced
  equations on the rotating side, so no uniqueness; not pursued.
* Edits (scripts scratch_final/fix22_prop12prime.py, fix22_readme_status.py; snapshots
  scratch_final/solution_before_fix22.md, README_before_fix22.md, status_before_fix22.json):
  solution.md: Remark (vi) inserted before Corollary D (105 lines); Remark (iv) ("It is written
  out in Remark (vi)"); §0.1 item 4, §0.2 (two places), §0.3, Warning on notation (𝒩, ζ, Σ₁, G,
  G₀, a, b, τ_s), §6.1, §7 item 10 (status: checked by ourselves only). README.md: new bullet
  "Corollary B′", sentence in "So the answer…", Method item 8, Limitations (first bullet and the
  list "Checked by the author only"). status.json: headline, verified, open_issues[2], updated.
* Checks after the edits: reflow check "0 lines split"; consistency_check.py "ALL CONSISTENCY
  CHECKS PASSED" (3465 lines in solution.md, 522 in README.md); status.json parses.
* Status of the new text: author-checked only; to be put to a further narrow check together
  with whatever the seventeenth check finds.

## 2026-12-27 17:49 UTC — eighteenth narrow check started (Remark (vi))

Copies of solution.md, README.md and status.json frozen at 17:49:01 UTC in
review_eighteen/frozen/ (with the three versions before Remark (vi) for comparison; checksums
in review_eighteen/run/frozen_sha256.txt). Scope given to the agent: A. Proposition 12′ line by
line (hidden uses of analyticity or of the axial field in Steps 1–3; Step 4′ with a
non-injective Φ and a neighbourhood that is not K-invariant; "Steps 5 and 6 word for word";
every clause of (C1)–(C3) for M″; counterexamples); B. Corollary B′ against the statement of
Theorem B; C. the Comments; D. the sentences that refer to Remark (vi) in the three documents
(overstatement, consistency, claim type); E. whether the statement is in the opened sources
(in particular how arXiv:2612.32747, arXiv:2609.23872 and arXiv:2610.09729 pass from a Killing
field on the exterior to the axisymmetric theorems). The seventeenth check is still running.

## 2026-12-27 18:36 UTC — seventeenth check: report received, findings applied

* The seventeenth narrow check (one agent; copies frozen at 17:29:55 UTC in
  `review_seventeen/frozen/`; its scripts and outputs in `review_seventeen/run/`) finished at
  about 18:30 UTC. Report: `review_seventeen/REPORT_seventeenth_check.md`.
  **Result: no FATAL, no SERIOUS, 3 MINOR, 14 COSMETIC.**
  - A. `verify_appendix_d.py` run twice from a private copy: exit 0, empty stderr, output
    byte-identical to the saved one (22 s). All 230 lines read against Step 2 of Appendix D and
    the paragraph "Algebra" of Lemma 8 (same signs and factors); every identity proved with a
    formulation of its own (the 1-jet of the metric as free symbols); 25 of 25 single-edit
    sabotaged variants fail. So all fifteen scripts have now been run by a reviewer agent.
  - B. Bullet on the Israel–Wilson–Perjés metrics: all twelve findings of the fifteenth report
    addressed, none wrongly; the parenthesis on the normalisation of η checked step by step by
    hand and with its own script (projection to a flat Killing field, W = |η̄|², exclusion of
    zero/translation/screw, λ integer, λ = ±1 from freeness, irrelevance of η^t∂_t): correct;
    the two smaller clarifications correct; 15 quotations verbatim.
  - C. Remark (v): all twelve findings of the sixteenth report addressed (two leftovers, C3 and
    C4 below); 19 quotations verbatim in the stated source and section; step (c), the sentence
    on Theorem A.1, the C² parenthesis, the title and the introduction correct.
  - D. Remark (f) of §7 item 12 describes the assertions of `verify_double_kerr.py` exactly;
    every number agrees with the saved output and with the sixteenth report.
  - E. The accounts of the fifteenth and sixteenth checks agree with the two reports.
  - MINOR M1: "checked by hand only" (five places, and incomplete in §0.3) understated earlier
    checks: the fifth reviewer had checked the algebra of Lemma 8 by exact computer algebra
    (`review_delta/d3_lemma8_algebra.py`), the third had tested the identities of Step 2
    numerically on Kerr–Newman (`review_app/s3_ergoset_kn.py`); both facts are in §7 item 10.
    M2: README and status.json said that the passages of Radu and of Alexakis had been found
    "by listing the papers that cite Tod's paper"; arXiv:2612.32747 does not cite Tod and is
    not in that list. What happened (transcript of this session, command of 16:18:37 UTC): the
    citing list (16:16) led to Radu's arXiv:2609.23872; two minutes later I searched the text
    of the other recent preprints already in sources/ (2612.32747, 2611.16853, 2610.09729,
    2611.03766, 1210.1379, 1911.10560) for "real analytic", "is analytic", "Müller zum Hagen",
    "elliptic regularity", which gave §1.4 of arXiv:2612.32747; §1.6 and §3.5 of it and
    arXiv:2610.09729 §1 were pointed out by the sixteenth check. M3: the status line of the
    bullet on the Israel–Wilson–Perjés metrics did not mention my own three clarifications.
  - COSMETIC C1–C14: "This paragraph is checked" (only its identities are); what the 16 output
    lines of the script are (eleven symbolic identities, four lines true by construction, one
    line for two identities at 20 random points; control 1 is a sensitivity count); "added
    last" and "is classical" left over in status.json and README; "that last check"; "Last, a
    fifteenth script" (it was written while the sixteenth check was running); the list "Checked
    by the author only" of the README; the reason for repeating the argument of step (a); a
    cited fact in the parenthesis on η (spherical topology of ∂Σ is used as well); a letter in
    the Warning on notation; how a nan is handled in the pole script; the docstring of the new
    script ("a few seconds", "dict order"); "elsewhere" in the headline of status.json; "used"
    for arXiv:2610.09729, which only states the observation.
* All points applied, in the text only (no script, no output changed; the header of
  `verify_appendix_d.py` — "checked by hand only", "a few seconds" — is left as it was run and
  this is recorded in §7 item 10): `scratch_final/fix23_seventeenth.py` (solution.md, 13
  replacements: §0.3, Warning on notation, Lemma 8, Remark (v) step (a) and *Not new as an
  idea*, §7 item 10 — C5, the sentence on the three clarifications, the account of the
  seventeenth check, "each of the fifteen scripts … has been run by a reviewer" —, §7 item
  12(f), the §8 row of the script, the status line of the bullet in §9 and its parenthesis on
  η; snapshot `solution_before_fix23.md`; now 3501 lines), `scratch_final/fix23_readme_status.py`
  (README.md 7 replacements: bullet Corollary C′, reproduction block, who ran the scripts,
  reviewer directories, Limitations with the account of the seventeenth check and the new list
  "Checked by the author only", Novelty; status.json 8 replacements: headline, verified,
  novelty; snapshots `README_before_fix23.md`, `status_before_fix23.json`), and two long README
  lines re-wrapped by hand.
* Checks after the edits: reflow check "0 lines split"; consistency_check.py "ALL CONSISTENCY
  CHECKS PASSED" (3501 lines in solution.md, 541 in README.md); quotation checks: Remark (v) 19
  of 19, IWP bullet 15 of 15, the six older checks all pass; status.json parses (updated
  18:34:49Z).
* Author-checked only at this moment: the changes made in response to the fourteenth and to
  the seventeenth check, and Remark (vi) (eighteenth check running since 17:49 UTC).

## 2026-12-27 19:10 UTC — Eighteenth check (Remark (vi)): report received, findings applied

* The eighteenth agent (narrow check of Remark (vi) — Proposition 12′, Corollary B′, the
  comments — on frozen copies of 17:49:01 UTC, `review_eighteen/`) reported at about 18:50
  UTC. Report: `review_eighteen/REPORT_eighteenth_check.md`.
  **Result: FATAL 0, SERIOUS 1, MINOR 3, COSMETIC 5.** It could not break Proposition 12′ or
  Corollary B′; the serious finding concerns the account of the literature, not the
  mathematics; "partial result" remains the right claim type.
  - What it verified: Step 4′ re-derived sentence by sentence (pull-back along the local
    diffeomorphism Φ; [∂_t, ζ^*] = 0; a, b constant along segments in G; G₀ open, contains
    {0}×Σ₁ and ℝ×Σ̄₀; η″ τ_s-invariant and equal to ζ^* on G₀; the two Lie derivatives vanish
    by translation invariance); Steps 5 and 6 apply word for word; every clause of (C1)–(C3)
    for M″; a flat-space computer-algebra model of Step 4′ with negative controls
    (`review_eighteen/run/check_step4prime.py`) passes.
  - SERIOUS 1 (literature): the construction and the purpose of Propositions 12 and 12′
    already stand, for vacuum and one non-degenerate component, in Radu, arXiv:2609.23872,
    Lemma 2.6 with Appendix A ("Extension through the future event horizon"), used in the
    proof of its Theorem 1.1 to apply Carter–Robinson in the form of Chruściel–Costa; README
    and status.json listed Proposition 12 under "New here". I had read the abstract, the
    introduction and (for Remark (v)) the proof of Proposition 5.2 of that preprint, not this
    lemma. After the report I read in `sources/2609.23872/paper_clean.txt` the end of Lemma
    2.4, Lemma 2.6, the proof of Theorem 1.1 and Appendix A (eqs. (A.5)–(A.8), (A.16)–(A.18)),
    and in `sources/2610.09729/paper_clean.txt` the passage of Appendix A ("We extend Z by
    stationary translation on this product, …"): the finding is correct.
  - MINOR 2: the proof of Proposition 12′ uses ζ only on D and near the slice, so a
    neighbourhood of D and of one cross-section of each component suffices (the agent derived
    this for ∂Σ₀ and sketched it for a general cross-section). MINOR 3: Comment (2)
    overstated what is missing (the Living Review, §3.3.1, reports a second Killing field near
    non-degenerate horizons in electrovacuum as known). MINOR 4: the summaries (§0.1, §0.3,
    README, status.json) did not say that Corollary B′ is conditional and that it is a
    reduction, not a proof of axisymmetry. COSMETIC 5–9: letters in the Warning on notation;
    "Whitney/Seeley" clause in the statement of Corollary B′; wording.
* All points applied at 19:03–19:08 UTC, in the text only (no script of `solution/` and no
  saved output changed):
  - `scratch_final/fix24_eighteenth.py` (solution.md, 16 replacements; snapshot
    `solution_before_fix24.md`; now 3612 lines): new paragraph *A weaker hypothesis suffices*
    after the proof of Proposition 12′ (𝒩 ⊃ D ∪ ∂Σ₀ is enough; ∂Σ₀ may be replaced by any
    smooth compact cross-section C of E⁺ transverse to K, by tilting the slice); statement of
    Corollary B′; Comments (1)–(3), Comment (3) with the quotation of the Living Review and
    with what we did *not* check about the papers cited there; new paragraph *Not new as a
    construction* (seven quotations of the two preprints; what Propositions 12 and 12′ add:
    several components including degenerate ones, the Maxwell field, a Killing field given on
    D only or on a general domain with non-injective Φ, closedness of the orbits behind the
    horizon by the identity theorem); Remark (ii); §0.1 items 3 and 4; §0.3; Warning on
    notation; §6.1; §9; reference 15; §7 item 10 (account of the eighteenth check).
  - `scratch_final/fix24_readme_status.py` (README.md 10 replacements, status.json 7
    replacements; snapshots `README_before_fix24.md`, `status_before_fix24.json`): bullets
    Corollary C and Corollary B′, "So the answer…", Newer literature, Method item 8, reviewer
    directories, Limitations, Novelty ("Proposition 12 is not new as a construction"; Corollary
    B′ not found in the sources opened); status.json headline, verified, novelty, open_issues.
  - by hand: three dangling lines of the notation paragraph merged; one README line
    re-wrapped.
* New script `scratch_final/check_quotes_remark_vi.py` (the documents say that the quotations
  of Remark (vi) were compared with the sources by script; the comparison was made by eye and
  with grep when the paragraph was written at 19:03, and by this script at about 19:15): all 8
  quotations of Remark (vi) are found in the source to which the text attributes them (Living
  Review 1, arXiv:2609.23872 6, arXiv:2610.09729 1); seven match exactly after removal of
  white space; one ("By Lemma 2.6, (E, g) embeds …") matches after removal of hyphens,
  because the source breaks "non-degenerate" at the end of a line.
* Checks after the edits: reflow check "0 lines split"; consistency_check.py "ALL CONSISTENCY
  CHECKS PASSED" (3612 lines in solution.md, 591 in README.md); all nine quotation checks pass
  (Remark (v) 19 of 19, Remark (vi) 8 of 8, IWP bullet 15 of 15, new15 13 of 13, new12 8 of 8,
  new10 9 of 9, new9, 9610010, 9610011); status.json parses (updated 19:05:17Z).
* Author-checked only at this moment: the changes made in response to the fourteenth, the
  seventeenth and the eighteenth check; in particular the paragraph *A weaker hypothesis
  suffices* (its second half, on a general cross-section C, was only sketched by the agent),
  Comment (3) and the paragraph *Not new as a construction*.
* Next: an adversarial look of my own at the weakest new step (the tilted slice in *A weaker
  hypothesis suffices*), then a fresh attempt on the open part (smooth case without an assumed
  axial Killing field), the hourly status update, and the last literature sweep after the next
  arXiv listing.
* Correction to the entry above (written 19:10 UTC): the script
  `check_quotes_remark_vi.py` was written and run at about 19:09 UTC, not "about 19:15".

## 2026-12-27 19:33 UTC — Own review of the newest paragraph; an idea not claimed; Comment (3) made precise (Yu's theorem)

* **Adversarial look at the weakest new step** (second half of *A weaker hypothesis suffices*
  in Remark (vi): replacing ∂Σ₀ by a general cross-section C of E⁺). Went through every use of
  the slice in Steps 1–3 of Proposition 12 for the tilted hypersurface {Φ₀(ũ(x), x)}: (i) C is
  a graph over ∂Σ₀ with u smooth (the projection C → ∂Σ₀ along the orbits of K is a bijective
  local diffeomorphism because C is transverse to K and meets every orbit once); (ii) Step 1
  needs the function t − ũ with K(t − ũ) = 1, its extension, the transversality of the level
  set to K, and the fact that the level set crosses E⁺ transversally — which follows from
  K(t̂) ≠ 0 and K ∈ TE⁺, not from spacelikeness; (iii) Step 2 needs only transversality to K
  and that the flow map on the product is a diffeomorphism onto D ∪ E⁺ (composition of Φ₀
  with a shear in t); (iv) Step 3 never uses the slice of the product structure for
  I⁺-regularity — it uses the hypersurface 𝒮_reg of the given spacetime — so the tilted slice
  need not be spacelike; (v) ũ need not have compact support, since nothing about the
  behaviour of the slice at infinity is used (the asymptotic conditions are those of M_ext,
  which is carried over isometrically). No gap found.
* **Idea examined and not claimed: symmetry inheritance of the Maxwell field without
  analyticity.** Aim: derive L_ζF = 0 from the charge condition in the smooth class (to drop
  that hypothesis from (C1) and from Corollary B′). What works: with ψ_s the U(1) action and
  𝓕_k := (1/2π)∫e^{−iks}ψ_s^*𝓕 ds the Fourier modes of 𝓕 = F + i⋆F, each 𝓕_k is a stationary
  closed self-dual form with L_ζ𝓕_k = ik𝓕_k; invariance of T_F gives ψ_s^*𝓕 = e^{iϑ_s}𝓕
  pointwise, hence 𝓕_k = c_k𝓕 with functions c_k, and on each component of the non-null set
  𝓕 is a single mode (step (c) of Lemma 11). Where some combination of K and ζ with constant
  coefficients is timelike, the components of 𝓕_k satisfy an elliptic system with scalar
  principal part (the wave equation for closed and co-closed forms, with ∂_τ replaced by a
  constant), so that Aronszajn's unique continuation theorem would replace analyticity in
  step (d) on every connected open set of this kind which meets the non-null set; a mode
  number a ≠ 0 makes 𝓕 exact there (𝓕 = d(i_ζ𝓕)/(ia)), so charges of surfaces in such a set
  force a = 0. Where it stops: the set on which K and ζ span a timelike plane is known to be
  all of D∖𝒜 only through W > 0 (Costa Thm 3.2), and that theorem — like the Killing-horizon
  structure of the components and Appendix D — rests on orthogonal integrability, which is
  derived from L_ζF = 0; without it I could control neither the boundary of the "elliptic"
  set inside D nor its relation to a charged component (a mode number a ≠ 0 destroys
  Ricci-circularity; a flat-space test field with E + iB = −∇((x+iy)/r³) shows that
  non-inheriting stationary fields with axisymmetric energy-momentum tensor exist at the
  linear level). Re-proving the ergoset theory of Chruściel–Costa §5 relative to a region is
  beyond what can be checked here. Nothing of this is in the deliverables (the remark after
  Lemma 11 is unchanged).
* **Comment (3) of Remark (vi) made precise.** The passage of the Living Review quoted there
  cites [2, 174, 327] for the second Killing field near non-degenerate horizons; the text of
  19:03 said that we had opened none of them. At 19:24–19:25 UTC: small arXiv/INSPIRE search
  (`scripts/sweep_localrig.py`; outputs `sources/arxiv_search/searchlocalrig.txt`,
  `sources/inspire_search/final_localrig_*`; five arXiv queries, three INSPIRE title
  queries), then downloaded and read
  - P. Yu, arXiv:0903.4723 (= [327]; abstract and §1): Theorem 1.1 (Hawking field K in a full
    neighbourhood of a bifurcation sphere of a non-expanding bifurcate horizon in a smooth
    Einstein–Maxwell spacetime, L_K F = 0) and Theorem 1.2 (given a Killing field T tangent
    to the horizon and non-vanishing on S: a rotational Killing field Z with closed orbits
    near S, [Z,T] = 0, and L_Z F = 0 if L_T F = 0);
  - O.L. Petersen, arXiv:1903.09135 (abstract, start of §1, Def. 1.19–Remark 1.24): vacuum;
    Theorem 1.23 gives the Killing field tangent to the generators on a neighbourhood of the
    whole event horizon without a bifurcation surface when the surface gravity can be
    normalised to a non-zero constant.
  No electrovacuum version of the latter and no later electrovacuum paper was returned by
  the five queries (a statement about that search only).
  Changes (`scratch_final/fix25_comment3.py`, `scratch_final/fix25_readme_status.py`, run at
  19:31–19:32 UTC; snapshots `*_before_fix25.*`): second half of Comment (3) rewritten (Yu's
  Theorem 1.2 quoted; what it requires — a bifurcation sphere, a stationary field not
  vanishing identically on it — and what it gives; what we did not check: its proof, the
  passage from an I⁺-regular spacetime to its setting (Rácz–Wald, reported in the Living
  Review §2.5.3, not opened), the size of its neighbourhood; the missing parts: extension
  through D, degenerate components, non-rotating components); references 26 and 27; one
  sentence in §7 item 10; README (bullet Corollary B′, sources, author-only list);
  status.json (verified, novelty, open_issues[2]; updated 19:32:32Z).
* Checks after the edits: reflow "0 lines split"; consistency_check.py passes (3642 lines in
  solution.md, 600 in README.md, 27 references, 32 arXiv identifiers); all nine quotation
  checks pass (Remark (vi): 10 quotations, among them Yu's theorem and the two words quoted
  from the Living Review §2.5.3); status.json parses.
* Author-checked only: everything written since the eighteenth check (19:03 UTC and after).
  Next: a nineteenth, final narrow check of exactly that text and of the consistency of the
  three documents after the late additions.

## 2026-12-27 19:35 UTC — Nineteenth check started

* Frozen copies of solution.md (3642 lines), README.md (600 lines) and status.json as of
  19:33:58 UTC in `review_nineteen/frozen/`. A fresh agent (no access to my reasoning) checks
  (A) everything written after the eighteenth check — the paragraph *A weaker hypothesis
  suffices* (both halves), the statement of Corollary B′, Comments (1)–(3) including the
  statements about Yu's and Petersen's theorems against the source texts, the paragraph *Not
  new as a construction* with its quotations against Radu's two preprints, and the summary
  sentences that refer to them — and (B) the consistency of README.md and status.json with
  solution.md after the scripted patches made since the last full audit (13:28 UTC). Report
  expected in `review_nineteen/REPORT_nineteenth_check.md`. I will not act on drafts.

## 2026-12-27 19:43 UTC — Two precisions in Comment (3) (own reading; nineteenth check still running)

* Reading on in the sources while the nineteenth check works on the copies frozen at 19:33:58:
  (i) in Yu's proof of Theorem 1.2 the restriction of T to S "has two zeroes"
  (`sources/0903.4723/paper_clean.txt`, §5), so "non-vanishing on S" means "not identically
  zero" — the text now says so with this quotation instead of "we read"; (ii) the Living
  Review, §2.5.3, states the Rácz–Wald theorem for "such a non-degenerate Killing horizon",
  i.e. it presupposes the Killing field tangent to the generators, which without analyticity
  is part of what a local rigidity theorem constructs; so the bifurcation sphere required by
  Yu's theorem is an assumption on the spacetime, not something the Living Review's sentence
  provides for an I⁺-regular spacetime. Comment (3), the bullet Corollary B′ of the README
  and open_issues[2] of status.json now say "near the bifurcation sphere of a rotating
  component, when the spacetime contains one" instead of "of a rotating non-degenerate
  component".
* `scratch_final/fix26a_comment3.py` (19:42 UTC; solution.md 2, README.md 2, status.json 3
  replacements; snapshots `*_before_fix26a.*`; also corrects "19:32" to "19:31" for the time
  at which Comment (3) was rewritten) and `scratch_final/fix26b_wording.py` (one sentence
  made readable; the time of the precisions recorded in §7 item 10). The first run of
  fix26b stopped before saving because a marker line had been re-wrapped; corrected and
  re-run.
* Checks: Remark (vi) quotation check 12 of 12 (two new entries: "has two zeroes" in Yu,
  "non-degenerate Killing horizon" in the Living Review); the other eight quotation checks
  pass; reflow "0 lines split"; consistency_check.py passes (3645 lines in solution.md, 602
  in README.md); status.json parses (updated 19:42:29Z).
* These sentences were written after the freeze for the nineteenth check and are therefore
  not covered by it (author-checked only).

## 2026-12-27 20:00 UTC — A later electrovacuum paper found by following citations (Giorgi); Comment (3) corrected

* To test the sentence of 19:31 "the search returned no later paper on the electrovacuum
  case" I listed the papers citing Yu's paper, Petersen's and Alexakis–Ionescu–Klainerman's
  on INSPIRE (`scripts/sweep_localrig2.py`, 19:55 UTC; outputs
  `sources/inspire_search/final_localrig2_*`). A first version of that script used the query
  form refersto:arxiv:<id>, which INSPIRE did not interpret as intended (25505 unrelated
  records); its outputs were deleted and the queries now use record ids (816428, 1726126,
  812786; the first from `scripts/inspire_recid.py`). Result: 3, 16 and 20 citing papers.
  Among the three citing Yu: **E. Giorgi, arXiv:1703.07400** (2017), "On the local extension
  of Killing vector fields in electrovacuum spacetimes" — a later paper on the electrovacuum
  case which my five keyword queries had not returned. So that sentence was wrong as a
  description of the literature (it was explicitly limited to the search, but the search was
  too narrow). Downloaded and read: abstract, §1 (incl. §1.1), statement of Theorem 4.1 and
  the first lines of the overview of its proof.
  - Theorem 1.1: a Killing field Z which preserves F, given on a domain O that is strongly
    null convex at a boundary point p, extends to a neighbourhood of p, and the extension
    preserves F. §1.1: the condition holds at the bifurcation sphere; "in any other point of
    the horizon the result fails to be true".
  - Theorem 4.1 (after Ionescu–Klainerman's example for Kerr, not opened): in every open set
    meeting the horizon of Kerr–Newman (0 < a, |Q| < m) there is an open U meeting the
    horizon and a smooth stationary electrovacuum metric g̃ on U with g̃ = g, F̃ = F in U∖D
    such that Z does not extend to a Killing field of g̃ commuting with T. (The metric is
    modified on the side of the domain of outer communication, inside the ergoregion; the
    axial field is given on the black-hole side.)
  This is relevant to Comments (2) and (3) of Remark (vi): without analyticity a Killing
  field on one side of a horizon need not extend to the other side, at least in the direction
  of that example; I did not examine the opposite direction (field given on D), which is the
  one of Comment (2).
* Also opened and found not relevant (not cited): Ye Zhou, arXiv:2611.11495 (degenerate
  Killing horizons of Einstein metrics with cosmological constant; abstract and first page
  read).
* Changes (`scratch_final/fix27_giorgi.py` at 19:59 UTC, `fix27b_wording.py`; snapshots
  `*_before_fix27.*`): Comment (3) (sentence on the search corrected; Giorgi's two theorems
  described with six short quotations; the conclusion restricted to the direction of the
  example); reference 28; one sentence in §7 item 10; README (sources; author-only list);
  status.json (novelty, verified; updated 19:59:37Z).
* Checks: Remark (vi) quotation check 18 of 18; the other eight quotation checks pass; reflow
  "0 lines split"; consistency_check.py passes; status.json parses.
* All of this was written after the freeze for the nineteenth check (author-checked only).

## 2026-12-27 20:21 UTC — One more source for Comment (3): Chruściel's note of 2023

* The list of papers citing Alexakis–Ionescu–Klainerman (INSPIRE, 19:55 UTC) also contains
  P.T. Chruściel, "Remarks on stationary vacuum black holes", arXiv:2305.07329 (12 May 2023).
  Downloaded at 20:12 UTC, read §§1–3 (pages 1–6). Content relevant here: (i) §3: under
  I⁺-regularity the angular velocity and the surface gravity of a component can be defined
  in vacuum without a second Killing field; (ii) footnote 1: for κ ≠ 0 the axial field of the
  horizon "extends [1,26] to a Killing vector of the spacetime metric near H(i), but it
  remains open whether or not it extends to a Killing vector defined throughout the domain
  of outer communications except for near-Schwarzschild solutions [2,3]" — the state of the
  question in vacuum in 2023, before the preprints of autumn 2026 listed in Remark (iv);
  (iii) §2: in vacuum, if all components are non-rotating, a Komar-integral argument with the
  positive energy theorem shows that not all can be degenerate, and "the argument does not
  work for charged black holes" (consistent with the Majumdar–Papapetrou solutions).
* Change (`scratch_final/fix28a_chrusciel2023.py`; snapshots `*_before_fix28a.*`): one
  sentence with that quotation at the end of the parenthesis of Comment (3); reference 29;
  README sources. Checks: Remark (vi) quotation check 19 of 19; reflow "0 lines split";
  consistency_check.py passes (3677 lines, 29 references; README 608 lines). Author-checked
  only (written after the freeze for the nineteenth check).

## 2026-12-27 20:45 UTC — Nineteenth check: report received (0 fatal, 0 serious, 5 minor, 12 cosmetic); findings applied; Friedrich–Rácz–Wald opened

* The nineteenth agent (narrow check of the text written after the eighteenth check, frozen at
  19:33:58 UTC, and of the consistency of README.md and status.json with solution.md) finished
  at about 20:30 UTC. Report: `review_nineteen/REPORT_nineteenth_check.md` (read in full; its
  scripts and outputs in `review_nineteen/run/`). Verdict: the mathematics written after the
  eighteenth check is sound — it could break neither half of the paragraph *A weaker hypothesis
  suffices* (both re-derived; toy model `run/toy_tilted_slice.py`, 16 checks pass), nor the
  statement or proof of Corollary B′; all 10 quotations of the frozen Comment (3) and of *Not
  new as a construction* verbatim; README.md and status.json agree with solution.md; "partial
  result" is still the right claim type. FATAL 0, SERIOUS 0, MINOR 5, COSMETIC 12. In an
  addendum it looked at the live text as of 20:07:15 UTC (11 quotations of the new Comment (3)
  found; the statements about Giorgi's paper supported).
* Minor findings: (1) the sentence on the keyword search was true of the search, not of the
  literature (Giorgi, arXiv:1703.07400 — already corrected at 19:59 UTC); (2) Comment (3) was
  silent on Friedrich–Rácz–Wald, arXiv:gr-qc/9811021, which the search output lists
  (`sources/arxiv_search/searchlocalrig.txt`, lines 16–17) and which Yu's abstract names — an
  oversight of mine: I had read that abstract; (3) the sentence of §6.1 "What is known there is
  perturbative or recent" no longer matched Comment (3); (4) status.json did not name the two
  cited facts on which Corollary B′ depends besides (S1)–(S6); (5) the lists "checked by the
  author only" omitted my own additions of 19:31–19:32 UTC.
* For (2) I downloaded arXiv:gr-qc/9811021 at 20:33 UTC (`sources/gr-qc_9811021/`) and read the
  abstract, §§1–3, the statements of Proposition 4.1, Theorem 4.1, Remark 4.1 and Corollary 4.1,
  and the proof of Proposition 4.1 as far as needed to see which region is extended. Content:
  smooth electrovacuum spacetimes of "class A" (strongly causal, stationary, asymptotically
  flat, no white hole, event horizon N a smooth null hypersurface with a 2-sphere of generators
  — one component —, matter fields invariant); Proposition 2.1: some φ_{t0} maps each generator
  into itself; Theorem 3.1 (Moncrief–Isenberg, valid in the smooth case and for every κ◦): in
  Gaussian null coordinates all transverse derivatives of the metric and Maxwell components are
  u-independent on the horizon; Proposition 4.1 (κ◦ > 0): a neighbourhood O″ of an unwrapped
  piece of the horizon extends to a smooth electrovacuum spacetime with a bifurcate null
  surface (O″ is the part U > 0 of the extension — both sides of the horizon are kept; the part
  U < 0 is added by the wedge reflection); Corollary 4.1: a Killing field normal to N, with
  L_k F = 0, on J⁺[N] ∩ V, i.e. on the black-hole side only (domain of dependence of the
  bifurcate surface); Remark 4.1: no analogue of Proposition 4.1 in the degenerate case.
  Consequence for this work: nothing changes in a statement or a proof. It completes the
  account in Comment (3): behind a rotating non-degenerate horizon (single component, their
  class) a second Killing field exists without analyticity, but not on D; and it suggests
  that for Comment (2) (does a field on D alone suffice?) the black-hole side of a
  non-degenerate component is the "easy" side (characteristic initial-value problem). I did
  not work this out (it would need the data on the second null hypersurface of the extension
  and a global version of Proposition 4.1) and say so in Comment (2); at degenerate components
  no such method is available.
* Changes (`scratch_final/fix29_nineteenth.py` and `fix29_status.py` at 20:44 UTC,
  `fix29b_wording.py`; snapshots `scratch_final/*_before_fix29.*`):
  solution.md — Comment (2): one parenthesis on Friedrich–Rácz–Wald; Comment (3): end of the
  Living Review quotation "(compare [326])"; the Rácz–Wald theorem yields another spacetime,
  "locally isometric to the original one in a one-sided neighborhood of a subset of the
  horizon"; description of Friedrich–Rácz–Wald with four quotations; Petersen's Assumption
  1.20 and "on both of its sides"; the search "returned no electrovacuum version of it for a
  two-sided neighbourhood"; final sentence "as far as the sources we opened go … any statement
  which provides an axial Killing field at degenerate components and at non-rotating ones";
  *A weaker hypothesis suffices*: "cross-section … for the flow of K"; proof of Corollary B′:
  the second case mentioned; *Not new as a construction*: the clause on the non-injective map
  replaced (Radu's Appendix A also works with an abstract product; what Proposition 12′ adds
  is the arbitrary domain, not assumed K-invariant, and a slice not adapted to the field);
  §6.1: "What is known there is local, perturbative or recent: …"; Remark (ii): "§7 item 10";
  Warning on notation: letters of the quotations of Remark (vi) (among them N = event horizon
  in the corollary of Friedrich–Rácz–Wald); §7 item 9(v): how the older papers of Comment (3)
  were found; §7 item 10: account of the nineteenth check and of what remains author-checked;
  §9: new bullet "Older local results without analyticity (references 26–30)"; reference 30.
  README.md — bullet Corollary B′ ("are missing in the sources we opened"); reviewer
  directories (`review_nineteen/`); Sources (Friedrich–Rácz–Wald); Limitations (Corollary B′:
  "Whether a Killing field on the exterior alone would suffice was not examined"; account of
  the nineteenth check; new author-only list); Novelty bullet (how the older papers were
  found). status.json — headline (the two cited facts for Corollary B′), verified (nineteenth
  check; author-only list), novelty (Chruściel 2305.07329; Friedrich–Rácz–Wald), open issue 2;
  updated 20:45:08Z.
* Checks after the changes: quotation check of Remark (vi) extended to the new source — 25
  quotations, 0 problems; the other eight quotation checks pass; reflow "0 lines split";
  consistency_check.py passes (3755 lines in solution.md, 635 in README.md, 30 references, 35
  arXiv identifiers); status.json parses.
* Author-checked only: the sentence on Chruściel's note (20:21 UTC), everything on
  Friedrich–Rácz–Wald, and the corrections listed above.

## 2026-12-27 20:50 UTC — Twentieth check started

* Frozen copies of the three documents (20:50:19 UTC) in `review_twenty/frozen/`; diffs against
  the nineteenth freeze in `review_twenty/diff_*_19_to_20.txt`. An independent agent checks:
  (A) every statement about Friedrich–Rácz–Wald against the source; (B) the sentence on
  Chruściel's note of 2023; (C) the corrections made in response to the nineteenth report,
  finding by finding; (D) stale or inconsistent sentences in the three documents after the
  late patches; (E) whether any inference in Comments (2)–(3) is overstated and whether
  "partial result" is still right. No network; it writes only into `review_twenty/`.
* While it runs I do not touch the passages it examines. Planned next: final literature
  sweep after the next arXiv listing (about 01:30 UTC on 2026-12-28).

## 2026-12-27 20:58 UTC — Papers citing Friedrich–Rácz–Wald: what is known on the horizon itself (references 31–34)

* For the final sweep I looked up the INSPIRE record of arXiv:gr-qc/9811021 (recid 478944) and
  the records of the two preprints of Radu (3205412, 3212431) with `scripts/inspire_recid.py`
  at 20:52 UTC; the script also stores the list of the 100 most recent papers citing each
  (`sources/inspire_search/citing_gr-qc_9811021.json`). (I printed 68 lines of that list; too
  many — filter harder next time.) Four papers in it concern the question of Comment (3):
  - R.A. Hounnonkpe, E. Minguzzi, arXiv:2408.01252, "Regularity and temperature of stationary
    black hole event horizons": under the null energy condition the event horizon of a
    stationary black hole is totally geodesic and as regular as the metric; cross-sections
    exist; under the dominant energy condition there is a unique null tangent field n of
    constant surface gravity with [k, n] = 0, and for a rotating horizon ζ = (τ̌/2π)(k − n)
    gives an S¹-action of period 2π preserving the induced metric (Theorems 10, 11; stated for
    a connected horizon, "though they hold equally well for a connected component"). Read:
    abstract, first three pages of §1, statements of Theorems 10 and 11.
  - A. Colling, D. Katona, J. Lucietti, arXiv:2406.07128, "Rigidity of the extremal
    Kerr-Newman horizon": the data induced on a compact cross-section of an extremal horizon
    in 4D Einstein–Maxwell theory admit a Killing field or are static; hence extremal
    Kerr–Newman (Theorems 1.1, 1.2). Read: abstract and §1.
  - M. Dunajski, J. Lucietti, arXiv:2306.17512 (vacuum case; abstract read) and A. Colling,
    arXiv:2512.10200 (null energy condition, any dimension; abstract read).
  All four downloaded at 20:53 UTC (`sources/<id>/`); abstracts also fetched through the arXiv
  API (`sources/arxiv_search/raw_extremal/`; the first two curl calls returned empty files
  because the http URL redirects — repeated with https and -L).
* Why it matters: Comment (3) said that "any statement which provides an axial Killing field
  at degenerate components and at non-rotating ones" is missing (as far as the sources opened
  go). That stays true for a Killing field of the spacetime near the horizon, but on the
  horizon itself an axial symmetry is known without analyticity — for every rotating
  component, degenerate ones included. Comment (3) now says so. No statement or proof of this
  work changes; these results concern horizon data only and do not provide the field on D.
* Changes (`scratch_final/fix30_horizon_symmetry.py` at 20:58 UTC, `fix30b_wording.py`;
  snapshots `*_before_fix30.*`): solution.md — Comment (3): eight new sentences before the
  final one, five quotations; final sentence: "an axial Killing field of the spacetime, near a
  cross-section"; Warning on notation (letters of the Hounnonkpe–Minguzzi quotation); §7 items
  9(v) and 10; §9 bullet; references 31–34. README.md — Sources; author-only list.
  status.json — novelty, open issue 2, verified; updated 20:58:00Z.
* Checks: Remark (vi) quotation check extended to the four sources — 30 quotations, 0
  problems; the other eight quotation checks pass; reflow "0 lines split";
  consistency_check.py passes (34 references, 39 arXiv identifiers; 3796 lines in solution.md,
  646 in README.md). Author-checked only; written after the freeze for the twentieth check.
* (Added 21:00 UTC.) Two small follow-ups: `fix30b_wording.py` (the Maxwell data belong
  to reference 32 only) had been applied before the checks listed above, so that solution.md
  then had 3797 lines, not 3796; and `fix30c_sec61.py` adds to the sentence of §6.1 on what is
  known ("each rotating component, degenerate or not, carries a circle action which preserves
  its induced metric"). Reflow and consistency checks pass after both.

## 2026-12-27 22:03 UTC — twentieth check reported; corrections (fix31); final re-run of the 15 scripts

* **Twentieth narrow check** (independent agent, frozen copies of 20:50:19 UTC in
  `review_twenty/frozen/`, report `review_twenty/REPORT_twentieth_check.md`; completion
  notification about 21:53 UTC, report read in full): FATAL 0, SERIOUS 0, MINOR 3, COSMETIC 8.
  It read Friedrich–Rácz–Wald (gr-qc/9811021) and Chruściel's note (2305.07329) in full and
  found every statement made about them supported; it found all 25 quotations of Remark (vi)
  (frozen copy) with a script of its own; it confirmed that all 17 findings of the nineteenth
  check had been addressed (13 correctly, 4 with a small new problem); the three documents
  were consistent; "partial result" is still the right claim type. It did NOT see the text
  on references 31–34 (written after its freeze).
* Its three minor findings, all about my account of the literature, none about a statement
  or proof: (1) the invariance of the Maxwell field under the Killing field normal to the
  horizon is part of the classical horizon analysis (Friedrich–Rácz–Wald, Theorem 3.1 and
  Corollary 4.1; Yu 0903.4723, Theorem 1.1), so the novelty statements on Lemma 11 needed a
  proviso — an oversight of mine, I had read §3 of that paper; (2) Comment (3) said only what
  fails without analyticity and omitted what is known at the level of the horizon (jets
  independent of the parameter along generators — Theorem 3.1 of reference 30; Taylor series
  with two Killing vectors — §3 of reference 29); (3) three summary sentences had dropped
  "with one component" from the description of reference 30. Eight cosmetic findings
  (ambiguous "The neighbourhood is one-sided", an inexact account of when findings of the
  nineteenth check were met, wording). It also made an observation on Comment (2): at a
  rotating non-degenerate component a Killing field on the exterior might be continued across
  the horizon with Corollary 4.1 of reference 30. I did not verify this (it needs that
  result component by component, and gives nothing at non-rotating or degenerate components);
  it is recorded in Comment (2) as unverified, and nothing is claimed.
* **Corrections** (`scratch_final/fix31_twentieth.py` and `fix31_status.py` at stamp
  21:59 UTC; snapshots `scratch_final/*_before_fix31.*`; the first run of the script stopped
  on a marker before saving anything, the marker was replaced and the script re-run):
  solution.md — §0.1 items 3 and 4 (proviso on the Maxwell field; older results recalled
  in §9); Warning on notation (letters `u`, `r`, `Y` of quotations); Remark (iii) after
  Corollary C rewritten (what the cited rigidity theorem says, what references 26 and 30
  say about the Maxwell field, what was not checked, why Lemma 11 makes the question
  irrelevant here and what it adds: every Killing field of the metric, not only one coming
  from the horizon); Comment (2) (the observation above, as unverified); Comment (3) (what was
  read of reference 30; "the non-degenerate case"; which neighbourhood is one-sided; the
  horizon-level statements of references 29 and 30 with three quotations and credit to the
  twentieth check; a closing sentence that all these concern jets or induced data and give no
  Killing field on a neighbourhood without analyticity); *Not new as a construction*
  (wording); §6.1 (three provisos); §7 items 8 and 10; §9; reference 30. README.md —
  Corollary C and B′ bullets, Sources, Limitations (accounts of both checks, author-only
  list, final re-run), Novelty. status.json — headline unchanged in substance; verified,
  novelty, open issue 2; updated 22:00:28Z (before that, a timestamp-only update at
  21:46:29Z).
* **Checks after the corrections**: all nine quotation checks pass (Remark (vi): 33
  quotations, 0 problems); `reflow_long.py … check`: 0 lines split;
  `consistency_check.py`: ALL CONSISTENCY CHECKS PASSED (34 references, 39 distinct arXiv
  identifiers, 3866 lines in solution.md, 677 in README.md); status.json parses. README has 47
  lines longer than 100 characters; 45 of them were there before fix29 (reproduction commands
  and file lists), so they are not from these edits.
* **Final re-run of all 15 verification scripts** from a private copy
  (`scratch_final/rerun_final/`: copies of the scripts and of the two modules,
  `run_all.sh`, `run_all.log`, outputs, `compare.py`), 21:04:34–21:47:02 UTC under heavy
  machine load (load average about 30 on 16 CPUs): all 15 exit with status 0, all `.err`
  files are empty; `compare.py`: 11 outputs identical to the saved `solution/*.out`, 4
  identical up to the timing lines (scan_charged_double_kerr 1416 s,
  verify_charged_double_kerr 698 s, verify_double_kerr, verify_reduction); scripts with
  differences beyond timing: 0. The saved outputs in `solution/` were not replaced.
* `scripts/final_sweep.py` extended at about 21:02 UTC for the last literature sweep: 35
  arXiv queries (five on local rigidity without analyticity, one on extremal horizons, one on
  horizon regularity added) and 19 INSPIRE queries (citing lists of references 26, 27, 30–33,
  of Alexakis–Ionescu–Klainerman and of the two papers of Radu added; the record numbers
  were looked up 20:52–21:02 UTC, one request every few seconds). Not yet run; it will be
  run after the next arXiv listing (about 01:30 UTC on 2026-12-28).
* **Checked by the author only** (no independent reviewer has seen it): the fix31
  corrections above and the fix30 text on references 31–34. A small twenty-first check of
  exactly this text is planned after the sweep.
* State of the result: unchanged. No statement or proof was touched today since Remark (vi);
  everything since concerns the account of the literature. Claim type: partial result.

## 2026-12-27 22:46 UTC — new: Remark (vii) (Lemma 13, Proposition 14, Corollary B″): exterior-only version for rotating non-degenerate components

* Motive: the standing instruction to attack the open part with an approach not tried yet, and
  the point recorded as "not examined" in Comment (2) of Remark (vi) and in the README
  (whether a Killing field on the exterior alone suffices in Corollary B′). The twentieth check
  had pointed to the proof of Theorem 4.1 of Friedrich–Rácz–Wald (gr-qc/9811021).
* What I examined (about 22:05–22:40 UTC). (1) Re-read gr-qc/9811021: Definition 3.1 (class
  B: a spacetime containing a compact orientable smooth null hypersurface generated by closed
  null geodesics), Proposition 3.1 (quotient of a neighbourhood of the horizon by the isometry
  φ_{t0}), Theorem 3.1, the full proof of Proposition 4.1 (the extension O* with wedge
  reflection), Remark 4.1, Theorem 4.1 with proof, statement of Proposition B.1 and Remark
  B.1. Theorem 4.1 is stated for class B, so the restriction of "class A" to one component is
  not an obstacle: the quotient of the spacetime M₁ = ℝ × Σ̃ of Proposition 12 by a time
  translation contains one component as a compact null hypersurface with closed generators.
  (2) A Killing field on D extends smoothly to D ∪ E⁺ (transport of the 1-jet along straight
  segments in a half-ball). (3) Gluing: two Killing fields on the two closed sides of a
  hypersurface which agree on it have the same 1-jets there and form one smooth Killing field.
  (4) The field of Friedrich–Rácz–Wald behind the horizon and the field K + Ωζ on the exterior
  are both normal to the component, so they are proportional on it, with a factor λ; a
  computation with the Killing transport equations gives s(ξλ) = −κ s(λ) on the horizon;
  the factor is invariant under the time translation of the quotient, which forces ξλ = 0, and
  then κ ≠ 0 forces λ constant. Without the periodicity the factor need not be constant (null
  rotations at a Rindler horizon; special conformal Killing fields at the de Sitter horizon),
  so this step is needed. (5) What does not work: at non-rotating components the field of
  Theorem 4.1 is normal to the component like K and says nothing about ζ (a general
  characteristic Killing-data theorem for Einstein–Maxwell would be needed, with the Rácz–Wald
  reflection; not attempted); at degenerate components there is no bifurcate extension
  ("no analog of Proposition 4.1 holds") and I see no argument. An exterior-only version for
  all components would need the cited structure theory to be re-examined for manifolds with
  boundary; not attempted.
* Result written up as Remark (vii) after Corollary C: Lemma 13, Proposition 14, Corollary B″
  (a smooth I⁺-regular electrovacuum spacetime with N ≥ 2 whose domain of outer communications
  carries an axial Killing field, with F invariant, cannot have only components that rotate
  and are non-degenerate in the sense (a) K + Ω_i ζ tangent to the generators with Ω_i ≠ 0, (b)
  generators past incomplete), conditional on Theorem 4.1 of gr-qc/9811021 (cited, not
  re-derived) and on what Corollary B′ is conditional on. The converse of (a) (every rotating
  component satisfies it) is expected, not written out, not used. Claim type unchanged
  (partial result); the axial Killing field remains a hypothesis in the smooth case.
* New script `solution/verify_killing_gluing.py` (sympy, exact, about 5 s; output saved):
  the two formulas (13.1) and the identity (13.2) on two examples with non-constant factor —
  Minkowski (N = {t = x}, boost against null translation and null rotations, κ = 1) and de
  Sitter in conformally flat coordinates (cosmological horizon, dilation against special
  conformal Killing fields, κ = −1; the curvature term is non-zero there). All checks True.
* Files: `scratch_final/remark_vii_text.py` (text), `fix32_exterior.py` (insertion at stamp
  22:43 UTC and changes in §0.1–0.3, Remark (iv), Comment (2) of Remark (vi), §6.1, §7 item 10,
  §8, §9, notation, reference 30, standard facts), `fix32_readme_status.py` (README: new
  bullet, method item 8, commands, sources, limitations, novelty; status.json: headline,
  verified, novelty, open issue 2, a seventh open issue; updated 22:45:22Z); snapshots
  `*_before_fix32.*`. `check_quotes_remark_vi.py` now covers Remark (vii) (source
  arXiv:2612.32747 added).
* Checks after the change: nine quotation checks pass (Remarks (vi)+(vii): 39 quotations, 0
  problems); reflow: 0 lines split; consistency check passes (16 scripts in §8, run line and
  README; 34 references; 39 identifiers; 4199 lines in solution.md, 720 in README.md).
* Status of verification: author only. Next: an independent adversarial check of Remark
  (vii) (twenty-first check) and a separate narrow check of the literature text written after
  the twentieth freeze (references 31–34, corrections of fix31).

## 2026-12-27 23:10 UTC — two checks launched; a look at the non-rotating case; a lemma on condition (a) drafted

* **Checks launched at 22:47 UTC.** Frozen copies of `solution/solution.md`, `README.md`,
  `status.json` (and of `verify_killing_gluing.py` with its output) were made at 22:47:01 UTC in
  `review_twentyone/frozen/` and `review_twentytwo/frozen/`. Two independent agents were started:
  the *twenty-first check* (adversarial reading of Remark (vii): Lemma 13, Proposition 14,
  Corollary B″, the use of Theorem 4.1 of Friedrich–Rácz–Wald, the quotations, the new script
  with sabotaged variants) and the *twenty-second check* (the text on references 26–34 written
  after the twentieth freeze, compared with the sources, and the consistency of the three
  documents after the insertion). Neither has reported yet.
* **Non-rotating non-degenerate components (not pursued).** Proposition 14 gives nothing there:
  the Friedrich–Rácz–Wald field is normal to the horizon, like `K`. A route would be: extend a
  neighbourhood of the component to a bifurcate horizon (their Proposition 4.1), continue `ζ` to
  the reflected exterior, and solve a characteristic initial value problem for a Killing field
  which is tangent to the two null hypersurfaces but not to their generators. For this I looked
  for a theorem on Killing initial data: arXiv API (2 requests, 3 s apart) → I. Rácz,
  arXiv:gr-qc/9811031 ("On the existence of Killing vector fields") and arXiv:gr-qc/0111012
  ("Symmetries of spacetime and their relation to initial value problems"); both PDFs
  downloaded to `sources/gr-qc_9811031/` and `sources/gr-qc_0111012/` and converted to text.
  Read: the two abstracts and, in gr-qc/0111012, the statement of the theorem of §3 (a Killing
  field exists on the domain of dependence if data for the wave equation
  `∇^e∇_e K_a + R_a^d K_d = 0` exist for which the Lie derivatives of the matter fields and of
  the metric, and the first derivatives of the latter, vanish on the initial hypersurface; the
  two-null-hypersurface problem is named among the admissible initial value problems).
  Decision: **not used and not cited.** The chain (extension, reflection, verification of the
  hypotheses of that theorem from one-sided data, existence on a full neighbourhood of the
  horizon, form of the Maxwell variables) is long, each link would be a citation I cannot
  re-derive in the time left, and the gain is a narrow case (mixed configurations with
  non-rotating non-degenerate components). Recorded here only; the deliverables say that the
  question was not examined further.
* **Condition (a) of Proposition 14 (drafted, not yet inserted).** Comment (2) of Remark (vii)
  says that the converse "(a) ⇐ rotating" is expected but not written out. I wrote it out: if
  the generators of `H_i` have vanishing expansion, there is exactly one constant `Ω_i` with
  `K + Ω_i ζ` tangent to the generators, and `Ω_i ≠ 0` iff the component rotates. Proof: with a
  null tangent field `n` and `μ = 1/dt(n)`, the fields `K_C = ∂_t − μ n`, `ζ_C = ζ″ − hμ n` are
  commuting Killing fields of the sphere `C_i` (expansion zero ⇒ shear zero by Raychaudhuri ⇒
  `L_n g_H = 0`); `ζ_C ≢ 0`; at a zero of `ζ_C` both vanish and their derivatives are
  proportional, so `K_C = c₀ ζ_C`. The vanishing of the expansion I can point to only as a step
  of the proof of Chruściel–Costa Thm 4.11 and as part of the conclusion of
  Hounnonkpe–Minguzzi Thm 3 (statement read today: lines 483–499 of
  `sources/2408.01252/paper_clean.txt`), so it stays a hypothesis of the lemma. Also read today
  for this: Chruściel–Costa Cor. 2.5 (spherical topology; `sources/0806.0016/paper_clean.txt`
  lines 572–580). Draft text: `scratch_final/lemma15_text.py`. Example check written and run
  (Kerr–Newman horizon, tilted cross-section `t = v − f(θ, φ)` with arbitrary `f`; 17 checks,
  all True, 8 s): `scratch_final/verify_weak_rigidity_example.py`. Both will go into
  `solution/` only together with the corrections from the two running checks, and will then get
  a check of their own.

## 2026-12-27 23:54 UTC — twenty-second check reported (0 fatal, 0 serious, 8 minor, 10 cosmetic); corrections (fix33)

* **Report:** `review_twentytwo/REPORT_twentysecond_check.md` (completion notified at about 23:44 UTC;
  subject: the text on references 26–34 written after the twentieth freeze, and the consistency
  of the three documents after the insertion of Remark (vii); frozen copies of 22:47:01 UTC). All
  39 quotations of Remarks (vi) and (vii) found verbatim; every sentence about the eleven papers
  supported; the three documents consistent on results, conditions, claim type, 34 references, 16
  scripts, numbering of the checks and time stamps. It also ran `verify_killing_gluing.py` from a
  private copy (exit 0, output identical byte for byte).
* **Finding 1 (the important one; "minor, at the upper edge").** For *vacuum*, the continuation
  step of Proposition 14 is contained in a published theorem, in stronger form: Petersen,
  arXiv:1903.09135, Theorem 1.7 (compact Cauchy horizon with surface gravity normalisable to a
  non-zero constant; every vector field satisfying Killing's equation to infinite order at the
  horizon agrees there with a unique Killing field on a neighbourhood of the horizon and of the
  globally hyperbolic region). I had read other parts of that paper (it is reference 27) but not
  this theorem. Read now: `sources/1903.09135/paper_clean.txt` lines 218–358 (standing
  assumptions, Theorems 1.2, 1.4, 1.5, 1.7, Corollary 1.8) and 560–626 (Definition 1.22, Theorem
  1.23, Remark 1.24 and the paragraph after it). The theorem is for vacuum; "Maxwell" does not
  occur in the paper (grep: 0), and none of the 16 papers citing it in the INSPIRE list saved at
  19:55 UTC (`sources/inspire_search/final_localrig2_citing_1903.09135.json`) announces an
  Einstein–Maxwell version in its title. Consequence: the statement on what is new about
  Proposition 14 is narrowed in all three documents to "the electrovacuum case, at components
  which rotate, by an elementary route"; Comment (5) of Remark (vii) now describes Theorem 1.7
  with its provisos (the transfer to event horizons is stated in the paper only for the horizon
  Killing field; applying it to a field given on the exterior is the reviewer's and my reading).
  Note for the record: this also answers, for vacuum, the question I set aside at 23:10 UTC
  (non-rotating non-degenerate components); for electrovacuum nothing changes.
* **Other findings, all addressed:** (2) references 32 and 33 were retrieved by two title queries
  on arXiv (`sources/arxiv_search/raw_extremal/q1.xml`, `q2.xml`, 20:52:59 and 20:53:27 UTC), not
  from the list of papers citing reference 30, and that list is the 100 most recent of 197
  records — provenance corrected in solution.md (Comment (3), §7 item 10), README.md and
  status.json; (3) status.json still said "all fifteen scripts"; (4) the first Limitations bullet
  of the README lacked the Corollary B″ qualification; (5) summaries said "components which
  rotate" where the statement proved has condition (a) — "in the sense of conditions (a) and (b)
  of Proposition 14" inserted in six places and in the status headline; (6) the results of
  Hounnonkpe–Minguzzi and Colling–Katona–Lucietti were summarised without their hypotheses in
  three places; (7) the README listed Friedrich–Rácz–Wald under "context only" although its
  Theorem 4.1 is used (own entry now), and the list "not opened, but used" in solution.md lacked
  the works behind that theorem; (8) one "we did not examine" in Comment (3) had been overtaken
  by Remark (vii). Cosmetic 9–18: counts of quotations, what was read of references 30 and 31,
  date of reference 34 (24 August 2026), Remark (iii) as a place where Yu's paper is used, the
  wording "Nothing is assumed about ζ on or behind the horizon", "the first fifteen scripts",
  "Last"/"After that", "one component" for Theorem 3.1 of reference 30 (it is stated for a
  compact null hypersurface with closed generators), the note added in proof of reference 31
  (the later paper named there is mentioned without identifier, since it was not opened).
* **Cosmetic 17 (script newer than its output).** I had edited the docstring of
  `verify_killing_gluing.py` at 22:46 UTC, after the run of 22:35 UTC. Output regenerated at
  23:53 UTC from `solution/`: exit 0, empty stderr, identical to the saved file (`cmp`), saved
  again.
* **Scripts:** `scratch_final/fixlib.py` (new helper: replacement of a passage which must occur
  exactly once, re-wrapping only the lines concerned), `scratch_final/fix33_solution.py` (30
  replacements, 4199 → 4264 lines), `scratch_final/fix33_readme_status.py` (README 18
  replacements and one inserted line, 720 → 736 lines; status.json 14 replacements); snapshots
  `scratch_final/*_before_fix33.*`. `check_quotes_remark_vi.py` extended by the source
  arXiv:1903.09135 and one new quotation.
* **Checks after the corrections:** all nine quotation checks pass (Remarks (vi)+(vii): 40
  quotations, 0 problems); `reflow_long.py check`: 0 lines split; `consistency_check.py`: all
  passed (first run failed on the identifier of the unopened paper, which was then removed);
  status.json parses (7 open issues, updated 23:53:24Z).
* **Not yet done:** the account of the twenty-first and twenty-second checks in §7 item 10, in
  the README and in status.json (the twenty-first check, on the mathematics of Remark (vii), has
  not reported yet); Lemma 15 and its script are still drafts in `scratch_final/`.

## 2026-12-28 00:30 UTC — twenty-first check reported (0 fatal, 0 serious, 6 minor, 13 cosmetic); corrections (fix34); Lemma 15 and a seventeenth script

* The twenty-first check (independent agent; adversarial review of the mathematics of Remark (vii):
  Lemma 13, Proposition 14, Corollary B″, Comments (1)–(5); frozen copies of 22:47:01 UTC on 27 December;
  `review_twentyone/REPORT_twentyfirst_check.md`, scripts in `review_twentyone/work/`) reported at about
  23:55 UTC on 27 December: "I could not break the new piece." FATAL 0, SERIOUS 0, MINOR 6 (M1–M6),
  COSMETIC 13 (C1–C13). It re-derived Lemma 13 by hand, tested it with its own script on six examples
  (AdS₄ twice, Bertotti–Robinson, Minkowski twice, AdS₃) with four negative controls, confirmed that the
  quotient of Step B is of class B of Friedrich–Rácz–Wald and that no hypothesis is hidden, checked the
  periodicity argument of Step C, ran a Kerr–Newman sanity script, found the six quotations, reproduced
  `verify_killing_gluing.py` byte for byte and made ten sabotaged variants, which all fail.
  M1: "rotate and are non-degenerate" used as shorthand for (a), (b); "rotating ⇒ (a)" only expected.
  M2: "nothing is assumed on or behind the horizon" although (a), (b) are conditions on the horizon.
  M3: two properties of the FRW field (smooth up to the hypersurface, no zeros) taken from the proof of
  the theorem. M4: proof of Proposition 14 (iii) only a sketch. M5 (README source list) and M6 (overtaken
  sentence) had been met by fix33. It also observed that one sentence of FRW's proof of Theorem 4.1
  ("It follows immediately that ∇aϕ = 0") is not a valid inference for arbitrary pairs of Killing fields
  normal to a null hypersurface (boost / null translation) and holds in their situation by their
  Lemma B.3; I read the sentence (source l. 563–571) and the statement of Lemma B.3 (l. 807–811); my own
  example (A) of `verify_killing_gluing.py` is such a pair. Recorded in Comment (5); Step C does not
  depend on it.
* For M1 I did not only add the qualifier. While preparing the draft lemma on condition (a) (which had
  the hypothesis "vanishing expansion") I found that this hypothesis follows from (b):
  (i) past-incomplete generators ⇒ future complete. With n the generator field, dt(n) = 1, ∇_n n = ν n,
  K_C := ∂_t − n a vector field on the compact cross-section C_i, c_x the integral curves of −K_C and
  Λ_x(s) = ∫₀^s ν(c_x), the generator through x is past incomplete iff ∫_{−∞}^0 e^{Λ_x} < ∞ and future
  complete iff ∫₀^∞ e^{Λ_x} = ∞. If a generator were future incomplete, Λ_x would be unbounded below on
  [0, ∞); taking s_m a minimum point of Λ_x on [0, m] and a limit point y of c_x(s_m), the cocycle
  identity Λ_x(s + r) = Λ_x(s) + Λ_{c_x(s)}(r) gives Λ_y(r) ≥ 0 for all r ≤ 0, so the generator through
  y is past complete. (First version of the argument used invariant measures and a recurrence theorem;
  the "record minimum" argument replaces it and needs only compactness.)
  (ii) future complete ⇒ expansion ≥ 0 (Raychaudhuri, NEC from the Maxwell stress tensor), and
  div_{g_C} K_C = −tr B on a cross-section because ∂_t is Killing and tangent to the horizon, so the
  integral of the expansion over C_i is zero ⇒ expansion = 0 ⇒ shear = 0.
  (iii) (the draft) then K_C, ζ_C are commuting Killing fields of the sphere C_i ⇒ proportional ⇒ exactly
  one Ω_i with K + Ω_i ζ tangent to the generators; Ω_i ≠ 0 iff the component rotates.
  So (a) ∧ (b) ⟺ (rotating) ∧ (generators past incomplete), and Corollary B″ reads: with N ≥ 2 and ζ on D,
  the components cannot all rotate and have past-incomplete generators. Written as Lemma 15 (i)–(iii)
  (inserted at 00:28 UTC on 28 December after the proof of Corollary B″; text in
  `scratch_final/lemma15_text_v2.py`). Sources re-read for the remark after the statement: Chruściel–Costa
  Cor. 2.4/2.5 and the proof of Thm 4.11 (l. 556–580, 1417–1447); Hounnonkpe–Minguzzi Theorems 2–5,
  Remarks 1, 2, proof of Theorem 3, beginning of the proof of Theorem 10 (l. 440–600, 1120–1175) — their
  Remark 2 mentions the route "future complete ⇒ θ ≥ 0" and a dichotomy for smooth compact horizons from
  works I did not open; this is said in the text. Lemma 15 is not used in the proofs of Proposition 14
  and Corollary B″; it translates their conditions.
* Seventeenth script `solution/verify_weak_rigidity_example.py` (sympy, exact; about 10 s; exit 0, empty
  stderr; output saved): Kerr–Newman horizon in ingoing coordinates with the tilted time function
  t = v − f(θ, φ), f arbitrary: (K0)–(K8) as in the draft, with n normalised by dt(n) = 1; new (K9)
  B = ½ L_n g_H = 0, (K10) surface gravity (r₊² − a² − Q²)/(2r₊(r₊² + a²)) from ∇_ξ ξ = −½ grad g(ξ, ξ);
  light cone with boost and rotation: (L1)–(L4) as before, new (L5)–(L8): coordinates (R, ϑ, φ) on the
  cone, time function T = log(R(1 + cos ϑ)) = log(t + z), B = g_H, tr B = 2, div_{g_C} K_C = −2 on the
  level set T = 0, K_C not Killing there. A first version of (L7) failed only because sympy did not
  simplify log(exp(−artanh(cos ϑ))); the time function was rewritten as log(R(1 + cos ϑ)).
  All 28 lines print True.
* fix34 (`scratch_final/fix34_solution.py`, 37 replacements + Lemma 15, 4264 → 4593 lines;
  `fix34b_solution.py`, one wording fix and re-wrapping of six paragraphs, → 4588 lines;
  `fix34_readme_status.py`, 15 replacements in README.md, 9 in status.json; snapshots
  `scratch_final/*_before_fix34.*`): M1 (Lemma 15; §0.1, §0.2, §0.3, preamble of Remark (vii), §6.1,
  §9, README, status); M2 (Comment (1); README bullet); M3 (Step B now lists what is used of the
  statement of Theorem 4.1 — defined and continuous on J⁺[N] ∩ V, smooth Killing field with L_kF = 0 in
  the interior, normal to N, not identically zero near N — and obtains smoothness up to H″_i by the
  transport argument of Step A; Step C proves c_i ≠ 0); M4 (Step D written out for (iii): G_j, G′, Σ₁,
  reduction to the paragraph *A weaker hypothesis suffices*); C1 (what the sixteenth script tests), C2,
  C3 (standing assumptions of FRW on M̂), C6 (notation), C7, C8 (patching arguments [11, 12] of FRW),
  C9, C10 (hypothesis of Lemma 13 with charts), C11, C12, C13; account of the twenty-first and
  twenty-second checks in §7 item 10, README and status.json; §8: row for the sixteenth script
  corrected, row and run line for the seventeenth; references 30, 31 and the list of standard facts
  extended.
* Checks after the changes: nine quotation checks pass (Remarks (vi)+(vii): 41 quotations, the new one
  "It follows immediately that" from FRW); `reflow_long.py check`: 0 lines split;
  `consistency_check.py`: ALL CONSISTENCY CHECKS PASSED (17 scripts in the three lists, 34 references,
  39 arXiv identifiers); status.json parses (updated 00:28:39Z).
* Next: freeze and launch a twenty-third check (Lemma 15, the seventeenth script, the new wording of
  Steps B–D, consistency); final literature sweep after the next arXiv listing.

## 2026-12-28 00:36 UTC — twenty-third check launched (Lemma 15, seventeenth script, corrected Steps B–D, consistency)

- Frozen copies of `solution/solution.md` (4588 lines), `README.md`, `status.json`, the sixteenth and
  seventeenth scripts with outputs were placed in `review_twentythree/frozen/` at 00:31 UTC (read-only),
  with the diffs of the last two rounds of corrections (`review_twentythree/diff_*.txt`).
- A new independent agent was started at about 00:33 UTC with a narrow, adversarial brief: (1) Lemma 15
  — statement, the remark on (i) and (ii), every step of the proof, search for counterexamples, the
  pointers to the sources; (2) the seventeenth script (run from a private copy, sabotaged variants,
  what it tests against what the documents say); (3) the changed parts of the proof of Proposition 14
  (Step B: what is used of Theorem 4.1 of Friedrich–Rácz–Wald; Step C: `c_i ≠ 0`; Step D for part
  (iii); the hypothesis of Lemma 13); (4) Comments (1)–(5) of Remark (vii); (5) consistency of the three
  documents, including the accounts of the twenty-first and twenty-second checks against their
  reports. It writes only inside `review_twentythree/`, without network access.
- Until it reports, Lemma 15, the seventeenth script and the corrections of 00:28 UTC remain
  "checked by the author only", and the documents say so.
- Meanwhile: hourly status update; final literature sweep after the next arXiv listing.

## 2026-12-28 01:37 UTC — literature: the known dichotomy for compact horizons (arXiv:2108.04056) opened; ninth sweep (nothing new)

- While the twenty-third check runs: followed up the "dichotomy non-degenerate/degenerate" for compact
  horizons which Remark 2 of Hounnonkpe–Minguzzi (arXiv:2408.01252) mentions and which the remark after
  the statement of Lemma 15 quoted "from works which we did not open". Opened one of the four works
  cited there: Gurriaran–Minguzzi, *Surface gravity of compact non-degenerate horizons under the
  dominant energy condition*, arXiv:2108.04056 (v2; PDF and text in `sources/2108.04056/`, downloaded
  00:43 UTC). Read: abstract, §1 with Remark 1, Theorem 1 and the text around it, the standing
  assumptions (⋆) ("H is an embedded compact connected smooth totally geodesic null hypersurface") and
  (⋆⋆) (dominant energy condition, or `Ric(n,·)|_{TH} = 0`), Lemma 2, Lemmas 4 and 5, the statements of
  Propositions 1 and 2, Corollary 1, Theorem 3 and Corollary 2 with proofs, Definition 4, Proposition 3
  with proof ("For a future non-degenerate H all generators are complete in the past direction (and
  incomplete in the future direction)").
- **Consequence for the claims:** parts (i) and (ii) of Lemma 15 are *not new in substance*. With the
  time orientation reversed, Corollary 2 and Proposition 3 of that paper contain (i) — and more: one
  past-incomplete generator suffices — for a compact horizon which is already known to be totally
  geodesic (their standing assumption; in Lemma 15 (i) it is not assumed, all generators are assumed
  past incomplete instead, and the proof is a short compactness argument); and "complete generators ⇒
  totally geodesic" is their Theorem 1 (quoted from Minguzzi 2015 and Larsson 2015, not opened), of
  which (ii) is the smooth case with a Killing field. The mathematics of Lemma 15 is not affected; the
  remark after its statement, the reference list (new reference 35), the Sources and Novelty parts of
  README.md and status.json will say this (prepared: `scratch_final/fix35_gm.py`, dry run passes; to
  be applied together with the findings of the twenty-third check). status.json already carries an
  interim note (01:12 UTC).
- Targeted arXiv searches (`sources/arxiv_search/search_gm_petersen.txt`, `search_gm_petersen2.txt`;
  ten queries, one of them answered with HTTP 429 — waited 90 s, then repeated in another form):
  compact Cauchy horizons and Killing fields; Einstein–Maxwell versions; surface gravity of compact
  horizons; continuation of Killing fields at horizons in electrovacuum. Seen in the listings, abstracts
  read through the arXiv API, not opened and not cited: Hounnonkpe–Minguzzi arXiv:2506.20004 (constant
  surface gravity for totally geodesic compact null hypersurfaces under the null energy condition,
  degenerate case included), Rácz arXiv:gr-qc/9901029 (extension of the theorem of Friedrich–Rácz–Wald
  to other matter fields: again the Killing field normal to the horizon, one-sided), Rácz
  arXiv:gr-qc/0101102. **No Einstein–Maxwell version of Petersen's Theorem 1.7 was found**, and nothing
  on the continuation of a second (axial) Killing field across a horizon in electrovacuum.
- **Ninth sweep** (`python3 -I scripts/final_sweep.py 9`, 01:30–01:35 UTC, after the arXiv listing of
  the evening of 27 December (US time); 35 arXiv queries, 19 INSPIRE queries; outputs
  `sources/arxiv_search/search9.txt`, `sources/inspire_search/final_9_digest.txt`; one arXiv query
  returned an entry line containing "429" in its identifier only — no error). Entries published or
  updated since 10 December: arXiv:2612.32747 (Alexakis; known and discussed), arXiv:2612.37551,
  2612.29379, 2605.30411 (v2) and, on INSPIRE, 2612.41087, 2612.40902, 2612.39283, 2612.36016,
  2612.35207, 2612.29932, 2612.29207 — none of them on stationary multi-black-hole equilibria,
  rigidity or the hypotheses (A1)–(A4) (judged from titles; not opened). Papers citing arXiv:2609.11140:
  still the three known ones (2612.05196, 2611.02663, 2611.03766); nothing cites arXiv:2612.32747 yet.
  **Nothing found that changes the claims or the novelty statements**, apart from the item above.

## 2026-12-28 02:32 UTC — session interrupted (infrastructure error) and resumed; twenty-third check: report present (0 fatal, 0 serious, 3 minor, 12 cosmetic)

- At about 02:28 UTC the session was cut off by an infrastructure error and then resumed. The agent
  of the twenty-third check ended with the session: no completion message was received from it. Its
  report file, `review_twentythree/REPORT_twentythird_check.md` (427 lines, written 02:27 UTC), is
  complete — verdict, counts, findings, what was verified, what could not be checked, list of files,
  closing line — and is used as the report; this circumstance is stated in the documents.
- **Verdict of the report:** "I could not break Lemma 15, and I could not break the changed Steps B, C,
  D of the proof of Proposition 14 or the reworded hypothesis of Lemma 13." Every step of the proof of
  Lemma 15 re-derived by hand; two independent scripts of the referee and three of a forked copy
  (identities of the proof on a tilted cone with non-zero expansion and shear; a numerical search for a
  counterexample to (i): none; the Kerr–Newman horizon with the generator direction computed from the
  kernel); the seventeenth script reproduces its output byte for byte, 45 of 47 sabotaged variants fail.
- **Findings.** M1: the cited input of Lemma 15 (iii) — spherical topology of the cross-sections,
  Chruściel–Costa Cor. 2.5 — is missing from the dependency lists and from README/status. M2: "since
  examined by two independent checks" (Corollary B″) overstates: only the twenty-first check examined
  the mathematics, and both saw the version of 22:47 UTC. M3: six of the 28 lines of the seventeenth
  script hold by construction, among them (K5), (K6). C1–C12: relation of (iii) to (S4); the first
  sentence of the remark on (i), (ii); the light cone is outside the setting (no compact cross-section);
  "by Step B" in Comment (2); three paraphrases of sources; "in the reading of Step B"; untested labels
  of the script (outer root, (L3), a literal, …); stale "checked by the author only"; wording in README
  and status; "what was read" in several versions; lists (notation, standard facts); history.
- A full re-run of the seventeen scripts from a private copy (`scratch_final/rerun_final/`), started
  before the interruption and killed by it, was restarted at 02:30 UTC.
- Next: fix35 — the findings above; the seventeenth script revised (generator direction computed from
  the kernel of the horizon metric; sign of the surface gravity at the outer root; (L3) at a general
  point; `tr B` computed; `B` from the connection on the cone); the citation of arXiv:2108.04056
  (previous entry); the result of the ninth sweep; the account of the twenty-third check.

## 2026-12-28 02:50 UTC — fix35 applied: the findings of the twenty-third check, the revised seventeenth script, reference 35 (arXiv:2108.04056), the ninth sweep

- **Seventeenth script revised** (`solution/verify_weak_rigidity_example.py`, installed with a new
  `.out` at 02:35 UTC; old version: `scratch_final/verify_weak_rigidity_example_v1_backup.py`). 31
  output lines, all `True`, exit 0, empty stderr, 12 s. Changes: the generator direction on the
  Kerr–Newman horizon is computed as the kernel of the horizon metric (not typed in) and compared
  with `Ω_H`; the sign of the surface gravity is tested at both roots of `Δ` ((K10c), (K10d)); on
  the cone the independence of the two Killing fields and the generator direction is tested at a
  general point ((L3)), the generator field is tested ((L4)), `tr B` is computed, and `B` is compared
  with its definition through the flat connection for two extensions of `n` ((L9)); the docstring says
  which six lines hold by construction ((K3a), (K3b), (K5), (K6), (K7b), (K7d)), that (K4a), (K4b),
  (K9) vanish term by term, and that the cone is not an instance of the lemma.
- **Sabotage of the revised script** (author only; `scratch_final/sab17v2/`, 14 variants: wrong metric
  component, wrong `Ω_H`, roots of `Δ` exchanged, wrong generator field on the cone, wrong extension,
  sign in the Lie derivative, wrong vector in (L3), wrong trace, `n := K`, wrong `Δ`, …): **all 14
  fail with exit 1**. (One claim of a first docstring — that the Lie-derivative routine is tested by
  (L9) as well — was refuted by this test and removed.)
- **fix35** (`scratch_final/fix35_solution.py`, `fix35_gm.py`, `fix35_readme_status.py`; snapshots
  `scratch_final/*_before_fix35.*`): solution.md 30 replacements (4588 → 4708 lines), README.md 18
  (+1 comma by hand; 794 → 864 lines), status.json 12.
  - M1: the cited spherical topology of the cross-sections (Chruściel–Costa Cor. 2.5) is now named as
    an input of Lemma 15 (iii) in §0.1, §0.2, §0.3, the note of Proposition 14, the note of Corollary
    B″, Comment (1), §6.1, §7 item 9 (ii), and in README (Corollary B″ bullet, answer paragraph,
    method item 8, Sources, Limitations) and status (headline, verified, open issues).
  - M2: "examined by two independent checks" replaced by what the checks examined (first version of
    the mathematics: the twenty-first; sources and consistency: the twenty-second; the reworded steps
    and Lemma 15: the twenty-third); §8 row of the sixteenth script corrected.
  - M3: §8 row of the seventeenth script rewritten; the paragraph after the proof of Lemma 15 and §0.3
    now say that the script illustrates the lemma and does not test the two key steps of (iii).
  - C1–C12: relation of (iii) to (S4) (weak rigidity) stated; first sentence of the remark on (i),
    (ii) corrected; the light cone said to be outside the setting; Comment (2) refers to the first
    part of Step B; three paraphrases of sources corrected (standing assumptions of
    arXiv:gr-qc/9811021; the text before Chruściel–Costa Cor. 2.5; Theorem 3 of arXiv:2408.01252);
    "what was read" unified; notation and standard-fact lists completed; history completed.
  - **Reference 35** (Gurriaran–Minguzzi, arXiv:2108.04056) cited in the remark after the statement of
    Lemma 15: parts (i) and (ii) of the lemma are **not new in substance**; README (Sources, Novelty)
    and status (novelty) say the same. Checked again in the source: Remark 2 of arXiv:2408.01252
    cites four works for the dichotomy, "[30,53,54,63]", and [30] is this paper; its Section 4 is
    "Ribbon argument and future incompleteness".
  - The ninth sweep is recorded in §7 item 9 (v), README (Novelty) and status.
  - The account of the twenty-third check: end of §7 item 10, README (history bullet), status
    (verified).
- **Checks after fix35:** nine quotation scripts: 0 problems (Remarks (vi), (vii): 44 quotations, all
  found — three new ones from arXiv:2108.04056); `reflow_long.py … check`: 0 lines split;
  `consistency_check.py`: all passed (17 scripts in three lists, 35 references, 40 distinct arXiv
  identifiers, status.json parses, 7 open issues); search for stale statements ("28 lines", "two
  independent checks", "checked by the author only so far", "tests the constructions"): only the
  intended historical mentions remain. Proofread: the remark on (i), (ii), the paragraph after the
  proof of Lemma 15, the end of §7 item 10, the changed README passages.
- status.json updated 02:47:51Z (claim unchanged: partial result).
- The re-run of the seventeen scripts (`scratch_final/rerun_final/`) is still running: eleven
  finished so far, all with exit code 0.

## 2026-12-28 02:51 UTC — twenty-fourth check launched (narrow: the corrections of fix35)

- Frozen copies (after fix35, 02:47 UTC): `review_twentyfour/frozen/` (solution.md, README.md,
  status.json, the revised seventeenth script with its output, and its first form); diffs against the
  state before fix35 in `review_twentyfour/diff_*.txt`.
- Tasks given to the agent: (A) the revised seventeenth script — line by line, own sabotaged variants,
  independent recomputation, comparison with what the documents say about it; (B) the sentences on
  arXiv:2108.04056 against the paper (quotations, hypotheses, the claim that the quotient of a horizon
  component is an instance of its setting, fairness of "not new in substance"); (C) the accounts of the
  twenty-third check against its report, and whether each of its findings M1–M3, C1–C12 is addressed;
  (D) the other changed sentences (three paraphrases of sources, the dependency clauses) and the
  consistency of the three documents and the log. It writes only in `review_twentyfour/`, without
  network access.

## 2026-12-28 03:14 UTC — re-run of all seventeen scripts finished: all end normally, outputs reproduced

- `scratch_final/rerun_final/` (private copies of the scripts and of the two core modules; `ALL.log`
  with exit codes and run times; started 02:30:31 UTC, last line 03:14 UTC): **all seventeen scripts
  end with exit code 0 and empty stderr.** Outputs compared with `solution/*.out`: identical byte for
  byte for thirteen scripts; four (`verify_reduction`, `verify_double_kerr`,
  `verify_charged_double_kerr`, `scan_charged_double_kerr`) differ only in printed run times (4, 10,
  16 and 6 differing lines, all of the form "(elapsed … s)" or "total time … s").
- The private copy had been made before the seventeenth script was revised; so that script ran there
  in its first form (output identical to the one frozen for the twenty-third check; kept as
  `verify_weak_rigidity_example_FIRST_FORM.*`), and the revised form was run there separately at
  03:14 UTC (12 s, exit 0, empty stderr, output identical to `solution/verify_weak_rigidity_example.out`).
- Recorded in solution.md (§7 item 10), README.md and status.json (updated; fix35b,
  `scratch_final/fix35b_rerun.py`). Consistency check and line-length check pass.

## 2026-12-28 03:42 UTC — twenty-fourth check complete; a new attack on non-rotating components (in progress)

- **Twenty-fourth check** (independent agent; narrow check of fix35 on the documents frozen at
  02:47 UTC; report `review_twentyfour/REPORT_twentyfourth_check.md`, 377 lines, complete; the
  completion notification arrived at about 03:40 UTC). Verdict: FATAL 0, SERIOUS 0, MINOR 1,
  COSMETIC 9. Held: the revised seventeenth script reproduces its output byte for byte, its
  docstring is confirmed, 34 of the reviewer's 35 sabotaged variants fail (the one which passes
  types a wrong vector in (L3); the minor used there does not see the t- and z-components, the
  vector is certified by (L4) only); the three quotations from Gurriaran–Minguzzi are exact, the
  paraphrases accurate; the accounts of the twenty-third check agree with its report. The minor
  finding m1: "All are addressed" is not exactly true — (a) the clause "in the reading stated in
  Step B" is missing in README.md and in the status headline, (b) the wrong vector in (L3) still
  passes, (c) two summaries in the rotation form (opening of Remark (vii); §9) lack the cited
  spherical topology. Cosmetic c1–c9: "no compact cross-section" needs "transverse to the
  boosts" in the §8 row; "Proposition 4.4 of that paper" is Proposition 4.4 of Chruściel–Costa;
  Theorem 1 of Gurriaran–Minguzzi is, according to that paper, immediate from the proofs of two
  earlier works where the result is phrased for Cauchy horizons, and (ii) is its time dual;
  "closest known statements" is an unchecked superlative, and three related papers were judged
  from abstracts only; two versions of "what was read"; three imprecisions in the accounts of the
  twenty-third check; small points of the script (an IndexError instead of a False line; lines
  implied by others; a stale comment; run time 10 s / 12 s); my sabotage record (the variants were
  made from a pre-final file with identical code; **correction to my log entry of 02:50 UTC: no
  variant changed the vector of (L3)**; 23 of 31 labels exercised); the short forms omit the
  effectiveness of the action. To be corrected in "fix36" together with the following.
- **status.json updated** (interim: result of the twenty-fourth check; corrections pending).
- **New attack on an open part (stop-hook instruction): non-rotating components with
  past-incomplete generators.** Comment (4) of Remark (vii) had left open whether a Killing field
  ζ given on D only can be continued across a component to which K itself is tangent. Route (not
  tried before): (1) two-sided Gaussian null coordinates built with the Killing field K = ∂_t
  itself; zeroth law from the field equations (κ constant, i_K F ∝ dr on the horizon); (2) the
  Kruskal-type extension of Rácz–Wald (U = e^{κv}, V = −ϱ e^{−κv}), giving a spacetime M^* with a
  bifurcation surface and the reflection ι; (3) F and ζ (τ_s-invariant, ζ tangent to the horizon)
  extend smoothly to M^*, ζ̂ being a Killing field on the two outer wedges; (4) spacelike
  hypersurface U + V = 0 through the bifurcation surface, inside the closure of the outer wedges;
  linear Cauchy problem □Z + Ric(Z) = 0 with the data of ζ̂ (Bär–Ginoux–Pfäffle Thm 3.2.11);
  (5) propagation of symmetries: (L_Z g, ∇L_Z g, L_Z F) solves a homogeneous normally hyperbolic
  system with zero data, hence vanishes (their Cor. 3.2.4); (6) spread by the flow of K. Sources
  opened for this at 03:05 UTC: arXiv:0806.1036 (Bär–Ginoux–Pfäffle, `sources/0806.1036/`;
  read: Def. 1.3.4, 1.3.5, 1.3.8, Remarks 1.3.6, 1.3.9, §1.5 definition, Examples 1.5.1–1.5.2,
  statement of Lemma 1.5.5 and the sentence on the P-compatible connection, Cor. 3.2.4,
  Thm 3.2.11 with the beginning of its proof, Lemma A.5.9 with proof, statement of Lemma A.5.10)
  and arXiv:gr-qc/9507055 (Rácz–Wald, `sources/gr-qc_9507055/`; read: abstract, the passage with
  eqs. (12)–(16), Section 5 from Lemma 5.1 to Theorem 5.3); arXiv:gr-qc/9811031 (Rácz) had been
  opened on 27 December (abstract, introduction, Thm 3.1 with proof up to (3.5), Thm 4.1,
  Remark 4.1). Also read today: statement of Proposition B.1 of arXiv:gr-qc/9811021.
- **Computer algebra for it** (`scratch_final/kruskal/`): `partA_test.py` (Ricci tensor at r = 0
  of the Gaussian-null form: R_vv = 0, R_va = ½∂_a φ̂; 9 s), `partB_test.py` (pull-back to
  (U, V, x): g_VV = 0 = g_Va, g_UV = −r_ϱ/κ, κ²U²g_UU = rφ̂ + 2κϱ r_ϱ, κU g_Ua = ∂_a r + rβ_a;
  0.5 s), `partE_test.py` (the identity for □(L_Z g) on an explicit non-diagonal 4D metric, ten
  components, "ALL ZERO"; 109 s); then the full script `verify_killing_extension.py`: 29 lines,
  all True, exit 0, empty stderr, 118 s. Not yet in `solution/`.
- **Text**: Remark (viii) (Proposition 16, Corollary B‴, comments) drafted in
  `scratch_final/remark_viii.md`; proofread 03:30–03:45 UTC against the proofs of Proposition 14
  and Lemma 15 and against the source text of Bär–Ginoux–Pfäffle. Changes in the second draft
  (`scratch_final/fix36/remark_viii_draft2.md`): the map of the Gaussian null coordinates renamed
  (Ψ is the diffeomorphism of Proposition 12′), other letters renamed; ∂_t is future-directed on
  H″_i (needed for the side on which the exterior lies — taken from the proof of Lemma 15); the
  completeness of the flow of ζ is used through Step A (tangency of ζ″ to the horizon), so the
  first draft's sentence that the periodicity is not used was corrected; the connection in the
  quoted Cauchy theorem is the P-compatible one (Levi-Civita for our operator); Cauchy
  developments are connected (short argument added). Nothing of this is in the deliverables yet;
  it has been checked by myself only.

## 2026-12-28 04:20 UTC — fix36 applied: the findings of the twenty-fourth check; Remark (viii) (Proposition 16, Corollary B‴) installed with an eighteenth script and references 36–43; literature check for Proposition 16

**Seventeenth script, revised once more (finding m1 (b) and c7 of the twenty-fourth check).**
`solution/verify_weak_rigidity_example.py` (03:43 UTC): the test (L3) now compares the vector
which is claimed to be the normal with the position vector, entry by entry, besides the value of
the minor (before, a wrong vector typed there passed, the vector being certified by (L4) only); the
kernel computation exits cleanly with (K2a) False if the kernel is not one-dimensional or its first
entry vanishes (before: an IndexError); docstring corrected (which lines are implied by others; the
wording of (K7a); run time "about 12 seconds"); a stale comment corrected. Run: exit 0, 13 s, empty
stderr, output identical to the saved one (31 lines True). Saved output refreshed by a further run
at 04:13 UTC (exit 0, 12 s, identical). Four sabotaged variants of the lines changed
(`scratch_final/sab17v3/`): wrong vector typed in (L3) → (L3) False; wrong component of the
normal → (L3), (L4) False; trivial kernel → (K2a) False and a clean exit 1; wrong value of the
minor → (L3) False. All exit 1 with empty stderr.

**Eighteenth script.** `solution/verify_killing_extension.py` (copied from
`scratch_final/kruskal/`, docstring completed): run in `solution/` at 03:46 UTC: exit 0, 112 s,
empty stderr, 29 lines, all True, last line "ALL CHECKS FOR PROPOSITION 16 PASSED". Labels:
(A1)–(A4) Ricci tensor on the horizon in Gaussian null coordinates and the Maxwell constraint;
(B1)–(B12) the Kruskal-type form (16.5) of the metric, its determinant, inverse, the norm of
d(U+V), the pull-back by the reflection and by the boosts; (C1)–(C3) components of invariant
fields (Steps 3 and 4); (D1)–(D6) Reissner–Nordström; (E0)–(E3) the identity (16.7) on one explicit
four-dimensional metric and vector field. Sixteen sabotaged variants (`scratch_final/sab18/`,
k01–k16): all exit 1 with empty stderr; lines which turn False: k01 (A2); k02 (A2), (A3); k03
(B3)–(B6), (D3)–(D6); k04 (B4); k05 (B3), (B4), (B5), (D3), (D5); k06 (B8); k07 (B11); k08 (B12);
k09 (C1)–(C3); k10 (D5); k11 (D2); k12–k15 (E2); k16 (E0), (E2). So 19 of the 29 lines were made to
fail by some variant; never False in these variants: (A1), (A4), (B1), (B2), (B7), (B9), (B10), (D1),
(E1), (E3) — these were not tested by sabotage.

**Literature check for Proposition 16 (after the proof had been written).** arXiv API, generic
user agent. First attempt 03:46:40–03:47:05 UTC: the script used `http://`; six requests, all HTTP
301, nothing received (`sources/arxiv_search/prop16/failed_http301/`). Second attempt 03:47:24:
HTTP 429 on the first request (`failed_http429/`); waited 98 s. Third attempt, with a retry loop
(100 s after any answer other than 200): eight queries, all HTTP 200 at the first try,
03:49:02–03:50:30 UTC, at least 6 s apart; one more request at 03:53:46 (look-up of Rácz's paper
gr-qc/0111012 by author and title, HTTP 200). Queries (listings `q1`–`q9` in
`sources/arxiv_search/prop16/`; totals 11, 3, 8, 2, 4, 4, 1, 4, 1):
1. all:"Killing" AND all:"bifurcate" AND (all:"Einstein-Maxwell" OR all:electrovacuum OR all:electrovac)
2. ti:extension AND ti:Killing AND (abs:horizon OR abs:"black hole")
3. (abs:"propagation of symmetries" OR abs:"symmetries of the initial data" OR abs:"Killing initial data") AND (abs:horizon OR abs:"black hole")
4. abs:"Killing" AND abs:"black hole interior" AND (abs:extension OR abs:extend OR abs:continuation)
5. abs:"Killing vector" AND (abs:"beyond the horizon" OR abs:"across the horizon" OR abs:"through the horizon") AND (abs:extend OR abs:extension OR abs:extends)
6. abs:"Killing" AND (abs:electrovacuum OR abs:electrovac OR abs:"Einstein-Maxwell") AND abs:"non-rotating" AND abs:horizon
7. abs:rigidity AND abs:"non-rotating" AND abs:horizon AND abs:Killing
8. abs:"bifurcate Killing horizon" AND (abs:extension OR abs:extensions) AND abs:Killing
9. au:Racz AND ti:"Symmetries of spacetime"

Relevant entries: in q1 Rácz gr-qc/0701104 and arXiv:1307.1683 ("Stationary Black Holes as
Holographs" I, II), Yu arXiv:0903.4723, Giorgi arXiv:1703.07400 and Alexakis arXiv:2612.32747
(the last three already references 26, 28 and of Remark (iv)); in q2 Petersen arXiv:1903.09135
(reference 27), Giorgi again, and Ionescu–Klainerman arXiv:1108.3575 (title and abstract in the
listing only; **not opened**, not cited by identifier in the documents); in q3 Chruściel–Paetz
arXiv:1305.7468 ("KIDs like cones"); in q6 Varzugin–Chistyakov arXiv:gr-qc/0112003, "Charged
Rotating Black Holes in Equilibrium" — a paper on the problem itself which the earlier keyword
searches had not returned. The other entries are unrelated (thermodynamics, numerical relativity,
exact solutions of other theories).

Downloaded (arxiv.org/pdf, one request each): gr-qc/0701104 at 03:51:40, 1307.1683 at 03:51:46,
1305.7468 at 03:51:52, gr-qc/0112003 at 04:04:47 UTC; each in its own directory under `sources/`,
text extracted with `scripts/pdf2txt.py` (run with `-I`). Read: of arXiv:1305.7468 the abstract,
the introduction, the statement of Theorem 2.1 as far as needed, Theorem 3.3 with the paragraph
before it and Remarks 3.4; of gr-qc/0701104 the abstract, the introduction and the statements of
the theorems of Sections 6 and 7 (Theorem 7.2 in particular; the extraction of this file drops the
letter "c", read with care); of arXiv:1307.1683 the abstract, the introduction, Theorem 6.1 and the
remark on the absence of further symmetries; of gr-qc/0112003 the abstract and the first page of
the introduction (configurations with conical singularities; "the interaction force can be equal to
zero" for extreme black holes and this "is the only known case"; no existence or non-existence
statement for regular configurations in what we read). gr-qc/0111012 (opened on 27 December): the
theorem of its Section 3 re-read. No proof in these papers was checked.

**Assessment.** Proposition 16 is not new in substance: for vacuum, Theorem 3.3 of Chruściel–Paetz
gives the extension of a Killing vector of the bifurcation surface to the domain of dependence of
a bifurcate horizon if and only if the Lie derivative of the torsion one-form is exact, and
Petersen's Theorem 1.7 contains, in our reading, the vacuum case of the proposition; for
electrovacuum the black hole region is determined by data on the bifurcation surface (Rácz,
Theorem 7.2 of gr-qc/0701104). Proposition 16 itself — electrovacuum; a second Killing field given
on the exterior; a spacetime which contains no bifurcation surface — was not found stated. The
documents say this (Comment (4) of Remark (viii); README, Novelty; status.json, novelty). Also
checked against the non-extendibility example of Giorgi (reference 28, already discussed in Comment
(3) of Remark (vi)): no conflict — there the metric is modified on the exterior side near one point
of the horizon of a rotating solution and the field is given on the black-hole side; here K is
normal to the whole component and Killing on both sides, and the field behind the horizon comes
from a Cauchy problem with data in the two outer wedges of the extension. A cross-reference to
Remark (viii) was added to that comment.

**fix36, documents.** `solution/solution.md` at 04:02 UTC
(`scratch_final/fix36/fix36_solution.py`: 27 replacements and the insertion of Remark (viii), 408
lines, before Corollary D; `fix36b_solution.py`: three changes; later patches: one sentence in §7
item 10, the number of searches — "eight targeted searches and the look-up of one paper", after a
moment in which the text said "nine" —, the cross-reference just mentioned): findings m1 (c), c1–c4
and the script points of the twenty-fourth check; §0.1–§0.3, the notation warning, §6.1, §7 items 9
and 10, §8 (row and run line for the eighteenth script), §9; references 36–43 (36
Bär–Ginoux–Pfäffle arXiv:0806.1036, used; 37 Rácz–Wald gr-qc/9507055; 38, 39 Rácz gr-qc/9811031,
gr-qc/0111012; 40 Chruściel–Paetz; 41, 42 Rácz; 43 Varzugin–Chistyakov). Three identifiers of papers
which were judged from abstracts only (entry of 01:37 UTC) had been written into §7 item 9 (v) and
were taken out again (the documents cite only what was opened). Now 5287 lines, 43 references.
`README.md` and `status.json` at 04:14–04:16 UTC (`scratch_final/fix36/fix36_readme_status.py`: 21
and 14 replacements, then two small patches): findings m1 (a), c3–c6, c9; the bullet on Corollary
B‴; the answer paragraph; the command for the eighteenth script; the account of the twenty-fourth
check; the eight new sources; Limitations; Novelty; in `status.json` headline, verified, novelty
and open issues 3 and 7. Snapshots of the three documents before fix36 are in
`scratch_final/fix36/`.

**Checks after fix36.** `scratch_final/consistency_check.py`: all passed (18 scripts with newer
outputs, each once in the README block, the table of §8 and the run line; 43 references,
consecutive; 48 distinct arXiv identifiers, each with a non-empty directory under `sources/` and
in the reference list; line lengths). The nine quotation scripts: no quotation missing
(`check_quotes_remark_vi.py`, extended to Remark (viii): 49 quotations, 0 problems).
`reflow_long.py solution/solution.md check`: 0 lines.

**State.** Claim type unchanged (partial result). Remark (viii) and its script have been checked by
the author only — the first draft was proofread step by step against the proofs of Proposition 14
and Lemma 15 and against the text of Bär–Ginoux–Pfäffle (four corrections: the time orientation of
∂_t on the horizon, the role of the completeness of the flow of ζ, the connection in the quoted
Cauchy theorem, the connectedness of the Cauchy developments; and a set of renamings, since the
first draft reused letters of other proofs). Next: an independent adversarial check of Proposition
16 and Corollary B‴ (twenty-fifth check).

## 2026-12-28 04:20 UTC — correction to the previous entry (what was read of the new sources)

The paragraph "Downloaded … Read: …" of the previous entry was written from memory and is not
exact. The exact account is the one in the reference list of `solution/solution.md`, references
36–43, written when the papers were read: of arXiv:1305.7468 the abstract, the statement of Theorem
1.2, and §3.3 from its beginning to the first lines of the proof of Theorem 3.3 (Theorem 3.3 and
Remarks 3.4 included; re-read at 04:15 UTC); of gr-qc/0701104 the abstract, the last part of the
introduction and the statements of Theorems 6.1, 7.1, 7.2 and 7.3; of arXiv:1307.1683 the abstract,
the paragraph of the introduction on isometries, Theorem 6.1 with its proof, Corollary 6.1 and the
paragraph after it; of gr-qc/0112003 the abstract and the first page of the introduction (at 04:14
UTC also the first three paragraphs of its second page); of gr-qc/0111012 the abstract, the
introduction, the statement of the theorem of §3 and the paragraph after it. The text extractions
of gr-qc/0701104 and of gr-qc/0111012 both drop one letter throughout. Not read: the introduction
of arXiv:1305.7468 beyond the statement of Theorem 1.2, and its Theorem 2.1 (the previous entry
named them by mistake).

## 2026-12-28 04:26 UTC — twenty-fifth check launched (Proposition 16, Corollary B‴, eighteenth script, accounts)

An independent agent was given frozen copies (`review_twentyfive/frozen/`, frozen at 04:23:08 UTC:
solution.md, README.md, status.json, log.md, the seventeenth and eighteenth scripts with outputs)
and asked to break Remark (viii): every step of the proof of Proposition 16 (ten named targets,
among them the Kruskal-type extension, the smoothness of the extended fields at the bifurcation
surface, the hypotheses of the three statements quoted from Bär–Ginoux–Pfäffle against the text of
the book, the propagation of the Killing property in electrovacuum — Step 6, which we regard as
the technically weakest step —, the spreading by the boosts, the use of the proposition in
Proposition 14, and the proof of Corollary B‴), to look for a counterexample or a conflict with
the non-extendibility example of Giorgi, to compare Comments (1)–(4) with the sources, to run and
sabotage the eighteenth script (in particular the ten lines which our own sabotage did not make
fail), and to compare the accounts in the three documents with the remark. It writes only in
`review_twentyfive/`, has no network access, and reports in
`review_twentyfive/REPORT_twentyfifth_check.md`. Also since the last entry: the first paragraphs
of the introduction of arXiv:1305.7468 read (04:19 UTC); its sentence "Similar results can be
proved for Einstein equations with matter fields satisfying well-behaved evolution equations" is
now quoted in Comment (4) of Remark (viii) (it supports the assessment "not a new idea"), reference
40 says so, and the quotation script counts 50 quotations for Remarks (vi)–(viii), all found; the
count was corrected in README.md and status.json (04:22 UTC).

## 2026-12-28 04:40 UTC — after the launch of the twenty-fifth check: two stale sentences corrected; Comment (5) of Remark (viii) (components near which the fields are analytic)

Changes to the live documents made while the twenty-fifth check examines the copies frozen at
04:23 UTC (so that check has not seen them):
- 04:31 UTC, `solution/solution.md`, Remark (vi): Comment (2) said that for non-rotating
  components the question had not been examined, and Comment (3) that the paper of Rácz and Wald
  cited by the Living Review had not been opened; both sentences predate Remark (viii) and were
  corrected (the paper is reference 37, gr-qc/9507055 — it is reference [270] of the Living Review,
  checked in `sources/1205.6112/paper_clean.txt`). §0.1 item 4: "state of the literature on 27
  December" → 28 December (the last sweep was at 01:30–01:35 UTC on 28 December).
  `status.json` (04:33 UTC): one clause of open issue 3 restored to its wording about statements
  which *provide* a Killing field (Proposition 16 continues a given field, it does not provide one).
- 04:39 UTC, a further small step on the open part (degenerate components), by a route not used
  for them before: **Comment (5) of Remark (viii)**. If g and F are analytic near a component H_j
  (H_j contained in the set P of step (b) of the proof of Corollary C′), a Killing field ζ given on
  D continues to a neighbourhood 𝒲_j of the cross-section ∂Σ₀ ∩ H_j: 𝒲_j is the image of
  (−δ, δ) × C_j × (−δ, δ) under the map Θ(t, x, s) = φ_t((x, s)) built from the tubular
  neighbourhood of Step 1 of the proof of Proposition 12; it is connected, simply connected (C_j
  is a sphere, Chruściel–Costa Cor. 2.5), contained in P, and 𝒲_j ∩ D is connected; Nomizu's
  theorem (fact (3) of the proof of Proposition 12) gives the Killing field, which commutes with K
  (a Killing field vanishing on an open set) and leaves F invariant (analyticity). With the
  general statement of Corollary B‴ this gives: for N ≥ 2 and ζ on D only, if every component
  either has past-incomplete null generators or lies in P, the conclusions of Theorem B hold and
  no component has past-incomplete generators. This is the mechanism of Proposition 12 /
  Corollary C applied near one cross-section; it does not settle the degenerate components
  without analyticity. Considered and not pursued for those (no rigorous route found in the time
  available): unique continuation at a degenerate non-rotating horizon (the reduced equations are
  elliptic on both sides, the horizon being a cylindrical end of the orbit space; one would need
  unique continuation at infinity for a non-linear elliptic system); a one-sided re-derivation of
  the cited structure theory; replacing the region behind a degenerate component by another
  axisymmetric extension (existence is equivalent to the same continuation problem).
  Mentioned in README.md (bullet on Corollary B‴) and status.json (open issue 3), and in §7 item
  10 of solution.md as checked by the author only. Patch: `scratch_final/fix37/fix37a.py`;
  snapshots before it in `scratch_final/fix37/`.
- Checks after these changes: consistency check passed; quotation check for Remarks (vi)–(viii):
  50 quotations, 0 problems; reflow check 0 lines.

## 2026-12-28 05:12 UTC — correction (labels of the eighteenth script); small additions while the twenty-fifth check runs

- Correction to the entry "fix36 applied" above: the description of the labels of
  `verify_killing_extension.py` had two groups interchanged. Correct is, as in the docstring of
  the script and in the table of §8: (C1)–(C3) are the Reissner–Nordström example, (D1)–(D6) the
  components of invariant fields (a vector field and a 2-form) in the Kruskal-type coordinates.
  The list of which lines each sabotaged variant makes fail is unaffected (it names labels).
- In Comment (5) of Remark (viii) the symbols were renamed after the previous entry was written
  (the open set which is called P in the proof of Corollary C′ is M_an there, since P is an
  operator in Remark (viii); the neighbourhoods are 𝒵_j, the small number is d₀); the Warning on
  notation in §1.2 lists them.
- `README.md`, section Method (05:01 UTC): the method of Corollary B‴ added (Kruskal-type
  extension, Cauchy problem, propagation of the Killing property), with a pointer to Comment (5).
- Prepared, not yet installed (`scratch_final/fix37/fix37b.py`): an overview table for the top of
  README.md and a short form at the beginning of the headline of status.json; they will be
  installed with the outcome of the twenty-fifth check.
- Hygiene: no credential-like strings in the deliverables (grep over *.md, *.json, *.py, *.sh,
  *.txt, *.out outside `sources/`).

## 2026-12-28 06:04 UTC — twenty-fifth check complete (no fatal, no serious finding); its findings applied (fix38); the eighteenth script revised

- **Outcome of the twenty-fifth check** (independent agent; frozen copies of 04:23:08 UTC in
  `review_twentyfive/frozen/`; report `review_twentyfive/REPORT_twentyfifth_check.md`, 423
  lines; its scripts in `review_twentyfive/work/`; completion notice received at about 05:26
  UTC): FATAL 0 / SERIOUS 0 / MINOR 7 / COSMETIC 11. Proposition 16 and Corollary B‴ "survived
  the attack": every step re-derived by hand; (16.2), (16.5), (16.7) and the system of Step 6
  recomputed with computer algebra of its own (general metric (16.1); Step 6 on a generic
  metric, on Reissner–Nordström and on a two-centre Majumdar–Papapetrou solution, with a vector
  field which is not Killing, at rational points); the three quotations from Bär–Ginoux–Pfäffle
  verbatim, hypotheses met; no counterexample; the script reproduced (exit 0, 1 min 57 s,
  output identical); 24 sabotaged variants of its own (21 fail, m05 and m12 pass, m03 did not
  finish). Not checked by it: proofs of cited results; sources not in `sources/` (Coll 1977,
  Geroch, Wald); the arXiv searches; whether Proposition 16 follows from Chruściel–Paetz or
  whether Petersen's proof carries over to electrovacuum.
- **Findings** (all addressed, see below). M1: Comment (4) quoted Theorem 7.2 of Rácz
  gr-qc/0701104 without the correction in its sequel arXiv:1307.1683 (footnote 2: Lemma 5.2 of
  the first paper is erroneous; corrected statement Theorem 4.1 of the sequel). M2: closer
  antecedents not credited — Step 3 is the argument at the end of the proof of Proposition 4.1
  of Friedrich–Rácz–Wald gr-qc/9811021; the system of Step 6 for the field strength is in the
  proof of its Lemma B.6, eqs. (B.10)–(B.13); Rácz's two papers on symmetries cover the
  characteristic problem as well, and the first names B. Coll, J. Math. Phys. 18 (1977)
  1918–1922, for the Einstein–Maxwell case of the standard Cauchy problem; Petersen's Theorem
  1.11 is stated under the dominant energy condition. M3: this log misdescribed the labels of
  the script (corrected below). M4: short forms said "a component to which K is tangent" for
  hypothesis (a′), "K is tangent to the null generators". M5: status.json — "seventeen
  scripts"; the clause "this is the electrovacuum case of a statement known in vacuum" attached
  to the wrong statement and without the qualifiers; the account of the twenty-third check
  lacked what that check could not examine. M6: stale dependency statements (Corollary B‴
  missing where Theorem 4.1 of Friedrich–Rácz–Wald and the spherical topology are named),
  "references 39–42 … after that proposition had been written" (39 was opened on 27 December),
  and a wrong entry in the list of works not opened ([16] of Friedrich–Rácz–Wald is our
  reference 37, which was opened; [15] was called both used and not used). M7: the script — the
  reviewer's variants m05 (a term of the Ricci routine removed) and m12 (sign of V in part (D))
  passed; (B7) tested a substitution with a free symbol; (E1) blind to the sign of the Ricci
  tensor; (C3) follows from (C1), (C2); our sixteen variants made 19 of 29 labels fail.
  C1–C11: signature argument of g^* (determinant alone); letters missing in the notation list
  (Y; the letters F, u, r′ of Rácz–Wald); "29 lines" (29 labelled lines, the file has 30);
  log said 49 quotations and 5287 lines where the documents had 50 and 5289; "re-derived each
  step once more" against the log's "first draft proofread"; "settles it", "no theorem on
  horizons"; "extends across such a component" without "in M₁", and M₁ misdescribed in the
  README; "existence and uniqueness theorems"; stationarity and L_K F = 0 invisible in short
  forms; a `not zero(...)` control; the reading of "Within the setup of Theorem 2.1" in
  Theorem 3.3 of Chruściel–Paetz not marked.
- **Sources re-read by the author before using these findings** (text extractions in
  `sources/`): arXiv:1307.1683, footnote 2 (lines 138–145), abstract, Theorem 4.1 (lines
  892–902), reference [44] there; gr-qc/9811021, end of the proof of Proposition 4.1 (lines
  508–531) and Lemmas B.5, B.6 with the proof of B.6 up to (B.13) (lines 880–926), reference
  list entries [11], [12], [15], [16]; gr-qc/9811031, the passage of the introduction on
  "appropriate initial value problems" and on Coll's paper (lines 46–66) and entry [5];
  gr-qc/0111012, the sentences of §2 on the matter systems covered and on the initial value
  problems admitted (in the extraction which drops the letter c; found after removing all
  blanks); arXiv:1903.09135, Definition 1.10 and Theorem 1.11 (lines 377–394);
  arXiv:1305.7468, the paragraph of the introduction with equation (1.1) (lines 112–123), the
  heads of Theorems 2.1 and 3.1, and Theorem 3.3 with the lines before it (1526–1545). All
  passages are as the report says.
- **The eighteenth script, revised** (`scratch_final/fix38/patch_script18.py`, 8 replacements;
  installed 05:54 UTC; copy of the first form in
  `scratch_final/fix38/verify_killing_extension_before_fix38.py`, with its output): (A4) is no
  longer a control "≠ 0" but compares Ric(∂_r, ∂_r) at r = 0 with the value given by the
  Raychaudhuri equation, −½ μ^{ab} ∂_r² μ_ab + ¼ μ^{ac} μ^{bd} ∂_r μ_ab ∂_r μ_cd (the field ∂_r is
  null, geodesic, affinely parametrised, twist-free, since g(∂_r, ·) = dv); new line (C4):
  Ric = 2T_F, all ten components, for the Reissner–Nordström metric with F = (Q/R²) dv∧dR,
  Q² = r₊r₋, computed with the routine of part (A); (E1) now also compares the Ricci tensor of
  part (E) with that routine; new line (D0): the map (v, r, x) ↦ (U, V, x) of part (D) is the
  inverse of the map of part (B), with ϱ(R(w, x), x) = w substituted for every w; (B7) is now
  computed from the pull-back (g_Ua = −(V/κ) ĥ_a in the variables U, V); docstring rewritten
  (what each line tests; what is not tested: the three quoted statements, (16.3), the invariance
  under ι and τ^*_s, the logic). Run from `solution/` at 05:54–05:56 UTC: exit 0, 115 s, empty
  stderr, 32 lines = 31 labelled lines, all True, and "ALL CHECKS FOR PROPOSITION 16 PASSED";
  saved as `solution/verify_killing_extension.out`.
- **Sabotage of the revised script** (`scratch_final/sab18v2/`, generator `make_variants.py`,
  runner `run_all.sh`). First run (in `first_run/`, 33 variants of a first revision): 32 fail,
  the control n17 passes; but the variant k03 (ϱ = +UV in part (B)) did not make the new line
  (D0) fail, because (D0) substituted −UV for ϱ(R(·)) whatever the argument of R was. (D0) was
  rewritten to substitute the argument of R, and the run was repeated with the final script:
  the unchanged script passes (exit 0, 31 labelled lines); 36 sabotaged variants — k01–k16 (our
  sixteen of 03:50 UTC again), n01 and n02 (the reviewer's m05 and m12), n03–n16 and n18–n21
  (aimed at the new lines and at the labels which no variant had made fail before: (B1), (B2),
  (B9), (B10), (E3)) — all exit 1 with empty stderr; every one of the 31 labels is False in at
  least one variant; the control n17 (the new comparison of (E1) removed) exits 0, as it must.
  Run times 105–128 s each (n21: 14 s).
- **solution.md** (`scratch_final/fix38/fix38_solution.py`, 43 replacements at 05:56 UTC, two
  more for one sentence afterwards; now 5470 lines; snapshot before in `scratch_final/fix38/`):
  short forms of (a′) (M4); "in the spacetime M₁" (C7); dependency statements with Corollary B‴
  (M6); "answers it … given the cited results" and "no theorem on Killing fields at horizons"
  (C6); "three statements on the Cauchy problem … and on Cauchy developments" (C8); Step 1
  without the letter Y, Step 2 with the letters of Rácz–Wald explained and the signature
  argument completed (C1, C2); Step 3 and Step 6 credit Friedrich–Rácz–Wald (M2); Comment (1)
  names stationarity and L_K F = 0 (C9); Comment (3) says what the script does not test;
  Comment (4) rewritten for M1, M2 and C11 (four new quotations); notation list; §7 item 6 and
  item 10 (account of the twenty-fifth check, what is checked by ourselves only); §8 row of the
  script; entries of references 27, 30, 38–42; list of works not opened (Coll 1977 added;
  the first paper of Rácz–Wald is "not opened, used through reference 30").
- **README.md** (`fix38_readme.py`, 16 replacements at 06:02 UTC; now 1087 lines) and
  **status.json** (`fix38_status.py`, 10 replacements at 06:02 UTC): the same corrections in
  their short forms; account of the twenty-fifth check; "eighteen scripts" with the run of the
  eighteenth; the account of the twenty-third check now says what it could not examine; the
  sentence on the revised seventeenth script, which still said "run by the author only", now
  names the twenty-fourth check. An interim note on the outcome had been put into status.json
  at 05:46 UTC (first with a wrong clock time in its text, corrected at once).
- **Checks after these changes:** consistency check passed (18 scripts, 43 references, 48 arXiv
  identifiers); all nine quotation checks pass; for Remarks (vi)–(viii) now 54 quotations, 0
  problems (the script `scratch_final/check_quotes_remark_vi.py` now also reads the
  extractions of gr-qc/9811031 and arXiv:1307.1683); reflow check 0 lines.
- **Corrections to earlier entries of this log** (findings M3, C4, C5). (1) Entry "fix36
  applied" (04:20 UTC), labels of the first form of the eighteenth script — correct is:
  (A1)–(A3) the equations (16.2), (A4) a control; (B1)–(B6) the pull-back (16.5), (B7) a
  substitution, (B8), (B9) the equation (16.4), (B10)–(B12) determinant, inverse and the norm
  of d(U+V); (C1)–(C3) Reissner–Nordström; (D1)–(D6) components of invariant fields; (E0)–(E3)
  the identity (16.7) on an example. No line tested the Maxwell constraint (16.3) or the
  invariance under ι and τ^*_s; these are done by hand in Steps 1–3. (The entry of 05:12 UTC had
  corrected only the interchange of (C) and (D).) "29 lines" in that entry means 29 labelled
  lines; the output file had 30 lines. (2) The same entry gave "49 quotations" and "5287
  lines"; after the additions logged at 04:40 and 05:12 UTC the documents said 50 quotations
  and the file had 5289 lines when the copies for the twenty-fifth check were frozen (one
  quotation from Chruściel–Paetz and two lines had been added in between without a log line).
  (3) Not logged at the time: between about 04:45 and 04:55 UTC the installed Steps 1–7 of the
  proof of Proposition 16 were read once more by the author — (16.4), the pull-back (16.5), the
  surface gravity and the affine parameter, the zeroth-law argument, the scalings of Steps 3
  and 4, the closure argument, the Cauchy problem and the Taylor argument of Step 5, the
  structure of the system of Step 6 and the Killing-transport argument of Step 7 were
  recomputed by hand; no error found. The documents now say "proofread the first draft … read
  the installed Steps 1–7 once more" in the place of "re-derived each step once more".
- Next: install the overview table prepared in `scratch_final/fix37/fix37b.py`; then a narrow
  twenty-sixth check of the corrections, of Comment (5) of Remark (viii) and of the revised
  script.

## 2026-12-28 06:08 UTC — overview table installed; two sentences refined; one correction to the previous entry

- `README.md`: an "Overview" section with a table of the eight statements (setting, conclusion,
  cited results on which each rests, independent check) and a note on what is not covered was
  inserted before "Result (in a few lines)", and one sentence on the reductions for smooth
  spacetimes was added to the first paragraph; `status.json`: the headline now begins with a
  short form ("IN SHORT (partial result): … DETAILS: …"); installed at 06:07 UTC with
  `scratch_final/fix38/fix38_overview.py` (a revised form of `scratch_final/fix37/fix37b.py`:
  the last column names the checks in words, the row of Corollary C names the hypotheses of the
  rigidity theorem, the row of Corollary B‴ says "Cauchy problem … and Cauchy developments").
  README.md now has 1120 lines; consistency check passed.
- `solution/solution.md` (06:1x UTC, two replacements, now 5471 lines): in Step 3 of the proof
  of Proposition 16 the reference to Friedrich–Rácz–Wald now says which components vanish on
  the horizon (those corresponding to F″(∂_v, ∂_a), our (16.3)); in Comment (4) the hypotheses
  of Theorem 4.1 of arXiv:1307.1683 are given completely ("geodesically complete"). Quotation
  check: 54 quotations, 0 problems.
- Correction to the previous entry: the run times of the variants of the final run are 105–127 s
  (n21: 14 s); 128 s occurred in the first run only.
- (Same entry, time of the last change of `solution/solution.md`: 06:07 UTC — the text "06:1x" above
  is a slip of the pen.)

## 2026-12-28 06:12 UTC — twenty-sixth check launched (narrow: corrections after the twenty-fifth check, Comment (5), revised script, accounts)

- Frozen copies of the three documents, the log, the revised eighteenth script and its output:
  `review_twentysix/frozen/` (06:08:34 UTC). A new independent agent (no network; writes only in
  `review_twentysix/`) was asked to try to break Comment (5) of Remark (viii); to judge for each
  finding of the twenty-fifth check whether it is addressed correctly, comparing every new
  sentence about a source with the source; to run the revised script, derive the formulas of
  its new lines, make sabotaged variants of its own and verify our claims about ours from the
  files; and to compare the overview table, the short form of the headline and the accounts of
  the twenty-fifth check with the documents and the report. Result pending.

## 2026-12-28 06:26 UTC — audit of one-sidedness launched; approaches to the open case of degenerate components considered and not pursued

- Launched at about 06:15 UTC (not logged then): a second independent agent (no network; writes
  only in `review_onesided/`) audits whether the proof of Theorem B, with Lemmas 1–10,
  Theorem A and Appendices A, B, D, uses the spacetime only through `D ∪ E⁺`, the structure
  properties (S1)–(S6) as stated in §1.3, the further cited facts and the asymptotic end, or
  whether some step uses the spacetime or a Killing field behind the horizon. Purpose: decide
  whether a short Comment (6) can honestly be added to Remark (viii), saying that for
  degenerate components near which the fields are not analytic the axial Killing field is
  needed behind the horizon only to make the cited structure theory applicable as stated.
  Result pending; nothing in the documents depends on it so far.
- New attack on the open part (ii) (degenerate components, Killing field ζ given on D only,
  fields not analytic near the component), as thinking only — none of the following led to a
  statement we can prove in the remaining time, and none is claimed anywhere:
  1. Domain of dependence: for a component whose generators are past complete there is no
     bifurcation surface, and the region behind the horizon is not in the domain of dependence
     of data on the horizon and on a second null hypersurface inside D; Proposition 16 uses
     past incompleteness exactly to obtain the bifurcate horizon in M₁, so its method does
     not carry over.
  2. Extension of ζ across a degenerate horizon by solving the Killing-field wave equation
     with K-invariant data: for K-invariant fields the equations reduce to an elliptic system
     on the orbit space with a cylindrical end at the degenerate component; continuation
     across the end is a unique-continuation problem for a degenerate elliptic system and we
     know no citable theorem which covers it.
  3. Removing the degenerate components from the manifold (working in `D` plus the other
     components only): the cited structure theory (Chruściel–Costa, Costa, Chruściel–Nguyen)
     is stated for I⁺-regular spacetimes with Killing fields defined on the spacetime, and
     the degenerate component is then a cylindrical end rather than a boundary; the
     definitions are not satisfied as stated.
  4. Characteristic initial value problem with ζ-invariant data on the degenerate horizon and
     a transverse null hypersurface: the development is ζ-invariant but need not be
     K-invariant, and the transverse data are not given by the exterior alone.
  5. Analyticity near a degenerate component from ellipticity (to fall back on Comment (5)):
     the reduced system is elliptic in `D` but degenerates at the horizon in a Fuchsian way;
     analytic regularity up to such an end for the nonlinear system is not available as a
     citable statement, and Lemma 13 gives analyticity only where K is timelike or where the
     orbit-space metric is Riemannian — an open set which need not reach the component.
  6. A dichotomy "surface gravity constant on each component, hence either all generators
     past incomplete or the component degenerate" is already contained in Corollary B‴ (index
     set I) and adds nothing for degenerate components.
- Consequence: the open parts stay as stated in the documents ((i) rigidity without
  analyticity; (ii) degenerate components near which the fields are not analytic, when ζ is
  given on D only). The only addition under consideration is the Comment (6) above, and only
  if the audit confirms that the proof of Theorem B is one-sided.
- Corrections to the entry above (06:27 UTC): in item 5 "Lemma 13" is a slip — Lemma 13 is
  the gluing lemma; the analyticity statement meant is the cited fact (T) of Corollary C′
  (Tod, arXiv:0704.2508: analyticity where `K` is timelike), and the words "or where the
  orbit-space metric is Riemannian" are to be deleted (no such statement is in the documents).
  Item 6 should read: a dichotomy between components with past-incomplete generators and
  degenerate ones would only relabel the components; the general statement of Corollary B‴
  already treats an arbitrary set `I` of components with past-incomplete generators, so the
  dichotomy would add nothing for the remaining ones.

## 2026-12-28 06:58 UTC — twenty-sixth check complete (no fatal, no serious finding); its findings applied (fix39); audit of one-sidedness complete

- **Twenty-sixth check** (`review_twentysix/REPORT_twentysixth_check.md`, 370 lines; completion
  notification at about 06:41 UTC; on the copies frozen at 06:08:34 UTC): FATAL 0 / SERIOUS 0 /
  MINOR 4 / COSMETIC 11. Comment (5) of Remark (viii) was re-derived step by step and found
  correct ("No counterexample and no gap found"); all eighteen findings of the twenty-fifth check
  are judged addressed; the four new quotations are verbatim; the revised script reproduces
  (120 s, output byte-identical); the statements about our 36 variants are confirmed from the
  files. Of the reviewer's sixteen variants, thirteen sabotaged ones fail, two controls pass as
  they must, and one sabotaged variant (s13: `v = ln U/κ + 1` in the map of part (B)) passes.
- Findings. M1: line (D0) typed the `v`-component of the map of (B) in again instead of taking
  it from part (B) (hence s13 passes). M2: "(the degenerate ones)" for "(the degenerate ones
  among them)" in the first paragraph of README.md and in the short form of status.json. M3: that
  short form lacked the conditions ("given the cited results"; rigidity theorem and Nomizu's
  theorem for the analytic class) and the mark of Comment (5). M4: the lists of where cited
  results are used did not know Comment (5); §0 and §6.1 did not state it. C1–C11: wording on
  Lemma B.6 of Friedrich–Rácz–Wald (first-order system), on Petersen's Theorems 2.5/1.11, on a
  limitation stated by Rácz; letters missing in the notation list; three residues of the old C8;
  two places without the proviso of Comment (5); three short forms in README.md; omissions and
  incomplete times in the accounts of the twenty-fifth check; a reason and a condition missing
  in Comment (5); two controls of the form `not zero(...)` in line (C4).
- Sources re-read before the texts were changed: arXiv:1903.09135 (`sources/1903.09135/paper_clean.txt`),
  lines 359–364 ("The main ingredient in proving Theorem 1.4 and Theorem 1.7 is a new unique
  continuation theorem for wave equations coupled to transport equations. The precise
  formulation is postponed to Theorem 2.5"), 384–388 (Theorem 1.11 as "important special case",
  under the dominant energy condition), 1006–1011 (Assumption 2.1: compact lightlike
  hypersurface, surface gravity normalisable to a non-zero constant, `Ric(V, X) = 0` for all
  `X ∈ TN`), 260–267 (`V`: nowhere vanishing lightlike vector field tangent to the horizon);
  arXiv:1307.1683, lines 132–137 ("only in a sufficiently small neighborhood of the intersection
  Z = H1 ∩H2 our results … also have this limitation").
- **Script** `solution/verify_killing_extension.py` (second revision; patch
  `scratch_final/fix39/patch_script18b.py`, 4 replacements; installed 06:46:50 UTC, run from
  `solution/` 06:46:50–06:48:55 UTC: exit 0, 125 s, empty stderr, output identical to the
  previous one — 31 labelled lines, all True): (D0) now uses `old[0]`, `old[1]` of part (B);
  (C4) compares `(T_F)_vv = f Q²/(2R⁴)` and `(T_F)_θθ = Q²/(2R²)` with these closed forms
  instead of testing that they do not vanish; docstring adapted. Sabotage run
  (`scratch_final/sab18v3/`, generator `make_variants.py`, 06:46–06:55 UTC, eleven at a
  time): the unchanged script exit 0 (output identical to the installed one, script
  byte-identical to the installed one); 39 sabotaged variants (the 36 of `sab18v2/` again;
  n22 = the reviewer's s13; n23 = `Q = 0` in (C4); n24 = a wrong closed form in (C4)) all
  exit 1 with empty stderr; each of the 31 labels is False in at least one of them; control
  n17 exit 0; run times 105–148 s (n21: 12 s). n22 fails through (D0) alone; k05 now also has
  (D0) False.
- **Documents** (snapshots before the changes in `scratch_final/fix39/`):
  `solution/solution.md` — `fix39_solution.py`, 22 replacements, 06:56 UTC, now 5560 lines
  (§0.1 item 4, §0.2, §0.3 twice, Comment (2) of Remark (vi) — which still said "so far checked
  by ourselves only" of Proposition 16 —, Step 6 and Comments (4), (5) of Remark (viii), the
  notation list, §6.1, §7 item 9, the account of the twenty-fifth check and a new account of the
  twenty-sixth in §7 item 10, the row of the script in §8, reference 22, the list of works not
  opened); `README.md` — `fix39_readme.py`, 17 replacements, 06:57 UTC, now 1169 lines (first
  paragraph, rows 3 and 8 of the Overview, the bullet on Corollary B‴, Reproduction, Sources,
  Limitations, history, Novelty); `status.json` — `fix39_status.py`, 13 replacements,
  06:57:15Z (short form and details of the headline, `verified`, `novelty`, two open issues).
- Checks after the changes: `consistency_check.py` "ALL CONSISTENCY CHECKS PASSED"; all nine
  quotation scripts exit 0 (`check_quotes_remark_vi.py`, with two new expected quotations: 56
  quotations, 0 problems); `reflow_long.py solution/solution.md check`: 0 lines split;
  `status.json` parses, claim "partial result".
- **Audit of one-sidedness** (`review_onesided/REPORT_onesided_audit.md`, 362 lines;
  completion notification at about 06:37 UTC; `solution.md` in the state of 06:07:49 UTC):
  "In substance YES; as written there is exactly one passage that is two-sided, and it is
  removable" — the proof of Lemma 6 (then lines 868–883) sets up Gaussian null coordinates on
  a two-sided neighbourhood `{|r| < r₀}` and identifies the side of `D` by an argument with
  `I⁺(p)`; nothing computed at `r < 0` is used afterwards. Everything else in the proof of
  Theorem B (Lemmas 1–10, Theorem A, Appendices A–D) is inside `D`, one-sided at `E⁺`, or
  in the asymptotic end; (S1), (S3), (S5), (S6) are one-sided as stated, (S2) mentions
  `∂D ∖ E⁺` in its wording only. Not examined by the audit (by instruction): whether the
  sources prove (S1)–(S6) using the group action or the metric behind the horizon. Nothing in
  the documents has been changed on the basis of the audit yet.
- Own reading of the sources on that last question (06:30–06:45 UTC, not complete): the proof
  of the Structure Theorem 4.5 of Chruściel–Costa averages a vector field over the torus
  action ("Replacing T by its average over T^{s−1}", `sources/0806.0016/paper_clean.txt`
  1147–1148), and the proof of their Theorem 5.6 (area function, I⁺-regular case; lines
  2109–2303) works with the leaves `Ŝ_p` of Theorem 5.8, which are defined in the spacetime,
  and with accumulation of leaves at the boundary circles (Lemma 5.21); Costa's Theorem 3.2 is
  stated for Killing vectors of `(M, g)`. So the cited statements do not apply as stated
  when the axial field is given on `D` only; whether their proofs can be adapted is the
  question.

## 2026-12-28 07:51 UTC — new attack on the open case (ii): the structure theory made one-sided (Remark (ix), Proposition 17, Corollary E); twenty-seventh check launched

- Decision (07:15–07:35 UTC): instead of a short conditional comment, write the full one-sided
  statement. Reason: reading the sources showed a clean route, and almost 14 hours remained.
- Source passages re-read for this (plain-text extractions, line numbers of
  `sources/<id>/paper_clean.txt`): Chruściel–Costa 0806.0016 — proof of Thm 4.11 (1440–1447:
  the Aleksandrov divergence is non-negative by results of another paper and vanishes almost
  everywhere because isometries preserve area), Thm 5.4, Thm 5.6, (5.13), Thm 5.8 (1663–1772),
  proof of Thm 5.8 with Prop. 5.12, Cor. 5.13, Lemma 5.14, Cor. 5.15–5.16 (1781–2060), end of
  the proof of Thm 5.4 (2061–2098), proof of Thm 5.6 with Lemmas 5.18–5.21 and Cases I–III
  (2109–2303), §6.1 (2449–2510); Costa 0912.0834 — Prop. 3.1 with proof, Thm 3.2 (247–399);
  Chruściel–Nguyen 1002.1737 — §2 (100–440), §3.1–3.3 (468–830).
- What the reading gave. (1) Costa's Prop. 3.1 is a statement about an electrovacuum spacetime
  with commuting Killing fields one of which has a zero: it applies to `(D, g, F)` as stated.
  (2) Thm 5.8, Lemma 5.14, Cor. 5.15/5.16 of Chruściel–Costa are statements about Lorentzian
  manifolds with Killing fields (no completeness): they apply to `(D, g)`. (3) Their proof of
  Thm 5.6 (positivity of the area function) uses the horizon and what lies behind it only
  through orbits which pass through or accumulate at boundary circles of the orbit space
  (sentence before Lemma 5.21, the lemma, its uses in Case III). (4) An artificial invariant
  extension of the metric across a degenerate component (Gaussian null form with extended
  coefficients, averaged over the rotations) makes Chruściel–Nguyen Prop. 2.2 applicable as
  stated; an extension satisfying the orthogonal-integrability conditions behind the horizon
  (which would make Thm 5.6 applicable as stated) was considered and rejected — the conditions
  become a Fuchsian system at the horizon.
- New arguments (own): averaged time function gives a `U(1)`-invariant slice; under vanishing
  expansion Lemma 15 (iii) gives the Killing fields `ξ_i`; one-sided Gaussian null chart;
  constancy of `κ_i` from (16.2), (16.3); `κ_i ≥ 0` by a causal argument (if `κ_i < 0`,
  `dr` is timelike near the horizon and `r` decreases along future-directed causal curves,
  which then cannot reach the end); `W > 0` off the axis in a one-sided collar of every
  component (`W = r(−φ̂X + rβ(ζ)²)` if `κ_i > 0`; `W = r̂²F h_φφ` with (NH) if `κ_i = 0`).
  Hence the leaves of the Chruściel–Costa proof never come near the horizon, and their Lemma
  5.21 is not needed.
- A first idea that was wrong and was dropped before writing: "the horizon Killing field
  `ξ_i` is timelike in `D` near `H_i`". True for `κ_i > 0`; false for degenerate rotating
  components (with the near-horizon values of Chruściel–Nguyen (3.3)–(3.8), `g(∂_v, ∂_v)/r̂²`
  at the equator is `3/(2r₀²) > 0` for extreme Kerr). The positivity of `W` is used instead.
- Hypothesis (EXP) (vanishing expansion of the generators of every component) is kept as a
  hypothesis: proved here if the generators of each component are all future complete or all
  past complete (Lemma 15 (i), (ii) and its mirror image); asserted in general in the
  literature (proof of Thm 4.11 of Chruściel–Costa), not relied on.
- Written: `scratch_final/fix40/remark_ix_src.md` (one paragraph per line),
  `insert_remark_ix.py`; inserted into `solution/solution.md` before Corollary D at
  07:48 UTC (372 lines; the file now has 5932 lines). No double-quoted strings in the
  new remark. Checks after insertion: `consistency_check.py` passed; `reflow_long.py`: 0
  lines; `check_quotes_remark_vi.py`: 56 quotations, 0 problems. Snapshots of the three
  deliverables before the change: `scratch_final/fix40/*_before_fix40.*`.
- Status of the new part: checked by the author only. The claim type stays "partial result":
  Proposition 17 and Corollary E are conditional on a re-reading of a published proof (Step 6)
  which was not re-derived, and on (EXP).
- Twenty-seventh check launched at 07:50 UTC on a copy frozen at 07:49:40 UTC
  (`review_twentyseven/`): independent adversarial check of Remark (ix), with the source texts.
- Next: reflect the remark in §0, §6.1, §7 of `solution.md`, in `README.md` and `status.json`
  (cautiously worded until the check is back); then apply the findings of the check.

## 2026-12-28 08:01 UTC — Remark (ix) reflected in the summaries, README.md and status.json (fix40)

- `scratch_final/fix40/fix40_solution.py` applied at 07:54 UTC: 12 replacements in
  `solution/solution.md` (§0.1 item 4; §0.2, three places; §0.3, two places; Comment (2) of
  Remark (vi); Comment (1) of Corollary B‴; end of Comment (5) of Remark (viii); §6.1; §7 item
  9; §7 item 10 with the account of the audit of one-sidedness). The file has 6000 lines.
  Wording: Corollary E is called conditional on a re-reading, for the exterior, of the
  published proof that the area function is positive, which we did not re-derive; Remark (ix)
  is said to be checked by ourselves only.
- Correction of a time: Remark (ix) was inserted at 07:48 UTC (file time 07:48:56; the copy
  for the check was frozen at 07:49:40). §7 item 10 said 07:49; corrected to 07:48 at 08:00
  UTC. (The log entry above gives 07:48 in one place and 07:49 nowhere else; the heading of
  the remark says 07:48.)
- `scratch_final/fix40/fix40_readme.py` applied at 08:00 UTC: 13 changes in `README.md`
  (first paragraph; Overview: rows 2–9, new row for Corollary E, the paragraph on what is not
  covered; a new bullet on Corollary E in the Result section; closing paragraph of that
  section; Method; three source entries; Limitations: first bullet and a new bullet which
  calls Corollary E and Proposition 17 the least secure part, with the account of the audit;
  the history of checks). README.md has 1255 lines.
- `scratch_final/fix40/fix40_status.py` applied at 08:01 UTC: `status.json` (short form
  and details of the headline, `verified` with the audit and the state of Remark (ix),
  `novelty`, issue 6, a new issue 7 on Remark (ix); claim unchanged: partial result).
- Checks after these changes: `consistency_check.py`: all passed; `reflow_long.py` on
  solution.md: 0 lines; on README.md: the same 10 long lines as before (source entries and
  table rows, intended); the nine quotation checks: all exit 0 (run after fix40_solution).
- The twenty-seventh check is still running. While waiting: own adversarial re-reading of
  Step 6 of Proposition 17 (the published proof of positivity of the area function, read for
  the exterior), which is the step the remark is conditional on.

## 2026-12-28 08:31 UTC — own review of the weakest step (Step 6 of Proposition 17) → the step is replaced by a complete proof; twenty-eighth check launched

- Weakest step of Remark (ix): Step 6 (positivity of the area function `W` on `D ∖ 𝒜`), which took
  over the published proof of Theorem 5.6 of Chruściel–Costa for the exterior, not re-derived.
  Re-read that proof once more (`sources/0806.0016/paper_clean.txt`, lines 1690–2325 and
  2440–2500: Thm 5.8 with proof, Lemma 5.11, Prop. 5.12, Cor. 5.13, Lemma 5.14, Cor. 5.15,
  5.16, end of the proof of Thm 5.4, proof of Thm 5.6 with Lemmas 5.18–5.21, the construction
  of the transverse field `Z`, Case III; §6.1). Result of the re-reading: I found no place
  where the published proof needs the region behind the horizon other than those already
  named. But the test I set myself — can the step be written out in full? — led to a shorter
  route which does not need that proof at all:
  1. For two Killing fields the content of Lemma 5.11 and Prop. 5.12 there is two identities
     for vectors `Y` orthogonal to `K` and `ζ`: `dW(Y) = (α+δ)(Y) W`,
     `d(A/X)(Y) = −γ(Y) W/X²` (`A = g(K,ζ)`, `X = g(ζ,ζ)`; from
     `dK♭ = α∧K♭ + β∧ζ♭`, `dζ♭ = γ∧K♭ + δ∧ζ♭`). They give, through each zero of `W` off
     the axis, an invariant null hypersurface on which `W = 0` and `l₀ = K + c₀ζ` is the null
     normal (constant rank theorem).
  2. On a plane section `Y = Σ ∩ {x₂ = 0}` of the invariant slice (`Σ̂ ≅ ℝ³` with rotations,
     Step 2) the traces of these hypersurfaces are integral curves of a *smooth vector field*
     `V` spanning the kernel of `λ = g(l₀,·)|_{TY}`, which does not vanish on the closure `Λ_Y`
     of the zero set (also at axis points, where the curves are horizontal). So the closed set
     `Λ_Y`, compact by Step 5, is invariant under a smooth planar flow without fixed points
     on it, and the *classical* Poincaré–Bendixson theorem gives a periodic orbit. (The source
     needs a lamination version of that theorem and a transverse vector field built with a
     partition of unity; here the coherent orientation comes for free from the one-form
     `g(l₀,·)`.)
  3. The periodic orbit generates a torus or a sphere of revolution in `Σ ⊂ ℝ³` which
     separates `ℝ³` (Jordan curve theorem in the plane); the projection to `Σ` of a timelike
     curve from `M_ext` through a point of it to `M_ext` crosses it only in one direction
     (sign of `g(l₀, w)`): contradiction. No intersection theory, no use of Lemmas 5.18–5.21.
- New script `solution/verify_area_function.py` (19th): part A the algebra of the identities,
  part B the four relations from the contraction formulas, part C the Kerr–Newman metric in
  ingoing coordinates `(v, r, μ = cos θ, φ)`: integrability conditions, `W = Δ sin²θ`, frame
  `∂_μ`, `(r²+a²)∂_v + Δ∂_r + a∂_φ` regular at the horizon, `dW(Y)/W`, `d(A/X)(Y)/W` regular
  there, `A/X = −Ω_H` on the horizon. 17 labelled lines, all True, about 1 s. A first version
  of part C with trigonometric `simplify` ran 6 s once and then did not finish within 4
  minutes on a second run (hash-seed dependence of sympy); rewritten with rational arithmetic
  only (`cancel`, `together`, `expand`), tested with three hash seeds. 17 sabotaged variants
  all fail, control passes (`scratch_final/fix41/sab19/`).
- Sources opened for the two classical theorems (Wikipedia, raw text saved with fetch time in
  `sources/wikipedia_poincare_bendixson/` and `sources/wikipedia_jordan_curve/`; revisions
  1292132852 and 1391753921): references 44 and 45. No proofs read.
- `scratch_final/fix41/fix41_step6.py` applied at 08:30 UTC (snapshots of the three documents
  taken at 08:20 UTC in `scratch_final/fix41/`): Step 6 replaced (59 lines → 240), heading
  and introduction of Remark (ix), the parenthesis after Proposition 17, Comments (1)–(5), a
  row in §8 and the run line, references 44, 45, the list of standard facts; README
  reproduction block: the new script. solution.md has 6192 lines. Checks: consistency check
  passed (19 scripts, 45 references), reflow check 0 lines, nine quotation checks exit 0.
- Twenty-eighth check (independent agent) launched at 08:31 UTC on a copy frozen at 08:30:35
  UTC (`review_twentyeight/`), with the task of breaking the new Step 6. The twenty-seventh
  check (first version of Remark (ix), copy of 07:49:40 UTC) is still running.
- Still to do: §0, §6.1, §7 of solution.md, README.md and status.json still describe Step 6
  as conditional on the published proof; to be rewritten now (wording: proved here, checked by
  the author only until the check is back).

## 2026-12-28 08:34 UTC — summaries, README.md and status.json brought in line with the new Step 6 (fix41, parts 2–4)

- `fix41_summaries.py` (8 replacements in solution.md: §0.1 item 4, §0.2 twice, §0.3 twice,
  §6.1, §7 item 9, §7 item 10; 6205 lines), `fix41_readme.py` (14 changes; 1271 lines),
  `fix41_status.py` (9 changes; claim unchanged, partial result). The phrase that Corollary E
  is conditional on a published proof which was not re-derived is gone everywhere; in its place:
  proved by a complete argument with the classical Poincaré–Bendixson and Jordan curve
  theorems, checked by the author only, two independent checks under way. §7 item 9 and the
  README say that the first version of Step 6 was what we regarded as the weakest step.
- Consistency check passed after each part.

## 2026-12-28 09:05 UTC — twenty-eighth check received; plan: prove Hypothesis (EXP)

- Twenty-eighth check (independent agent, `review_twentyeight/REPORT_twentyeighth_check.md`, copy
  frozen at 08:30:35 UTC; the new Step 6 of Proposition 17 and `verify_area_function.py`):
  FATAL 0 / SERIOUS 0 / MINOR 2 / COSMETIC 6. It re-derived (a)–(h), reproduced the script, ran
  30 sabotaged variants of its own (28 detected; the other two do not concern what the step
  uses) and tried the method on Kerr–Newman across the horizon and on a flat example with
  `W ≡ 0`. Minor: (1) one sentence understates what Step 6 depends on (also Steps 1–5); (2) Step
  2 must state the *smooth* conjugacy of the circle action to rotations, as the source does.
  Cosmetic: wording on Part C of the script, docstring, an open–closed argument in (c), notation
  clashes, three missing pointers, standard-facts paragraph / Wikipedia as a reference.
  Not yet applied (fix42 will do it). status.json updated at 09:04:56Z (interim).
- Twenty-seventh check (first version of Remark (ix)) still running.
- New idea, now being written (snapshots in `scratch_final/fix42/`): Hypothesis (EXP) can be
  *proved* in the present setting. The horizon is smooth (cited fact (2)), so Hawking's argument
  for the area theorem takes a simple form: if the expansion were negative at a point of a
  cross-section, push the cross-section into `D` there; a first point of a distant orbit of
  `K` in the causal future of the resulting lens is reached by a null geodesic which starts
  orthogonally from the pushed piece in the outgoing direction (first-variation argument) and
  has no focal point (Galloway–Senovilla, arXiv:1005.1249, Prop. 1, opened today), so its affine
  length is bounded; conservation of `g(K, σ̇)` along it bounds the coordinate distance covered
  in the asymptotic region — contradiction for a sufficiently distant orbit. Closedness of the
  causal future of the lens (which touches the horizon) comes from a one-way estimate
  `da(u) ≤ C a dt(u)` near the horizon plus global hyperbolicity of `D`. With the vanishing
  integral of the expansion (already in the proof of Lemma 15 (ii)) this gives (EXP) without any
  hypothesis on the generators, and Corollary E without (EXP).

## 2026-12-28 09:26 UTC — fix42: Remark (x) (Lemma 18, Corollary E′) inserted; 28th-check corrections; summaries

- **Remark (x)** inserted in `solution/solution.md` at 09:12 UTC
  (`scratch_final/fix42/insert_remark_x.py`, source `remark_x_src.md`; 264 lines, before
  Corollary D): Lemma 18 (expansion and shear of the null generators of every horizon component
  vanish; no condition on the generators, no axial Killing field), proof in Steps 1–7 as
  planned in the previous entry; Corollary E′ (= Corollary E without (EXP)); Comments (1)–(4).
  Also: pointer at Hypothesis (EXP); reference 46 (Galloway–Senovilla, arXiv:1005.1249,
  downloaded to `sources/1005.1249/`, §§2–3 and Prop. 3 read); standard facts for Lemma 18;
  sentence in the notation paragraph of §1.2.
- **Twenty-ninth check** (independent agent) launched at about 09:14 UTC on a copy frozen at
  09:13:04 UTC (`review_twentynine/`), asked to break Lemma 18 (items 1–12, with model checks
  in Kerr–Newman/Schwarzschild and counter-example attempts: white-hole horizon,
  non-stationary horizon, flat space, cosmological/Rindler horizons).
- **Corrections after the twenty-eighth check** (`fix42_part2.py`, 09:19 UTC, 19 changes):
  Step 6 states its dependence on Steps 1–5 (incl. (NH) at degenerate components); Step 2 and
  the conditional list state the *smooth* conjugacy of the circle action (source: C–C §6.1,
  re-read) and no longer say that only the topology of the end is used; wording on part C of
  the script; open set for the one-forms in (c); three pointers in (g), (h); Comment (2),
  Comment (5); notation and standard-facts paragraphs; §8 row; §7 item 10 (account of the
  check). Docstring of `verify_area_function.py` corrected; script re-run (17 lines True,
  exit 0, output saved). Revision data of the two Wikipedia articles fetched from the
  Wikipedia API and saved in `sources/wikipedia_*/revision_info.json` (ids agree with
  references 44, 45).
- **Summaries** (`fix42_part3.py`, 11 changes in §0.1, §0.2, §0.3, §6.1, §7 item 9;
  `fix42_readme.py`, 17 changes: first paragraph, Overview with a new row for Corollary E′,
  new bullet on Lemma 18 / Corollary E′, Method, Reproduction, Sources, Limitations, history;
  `fix42_status_a.py`, `fix42_status_b.py`: headline, verified, novelty, open issue 7).
  The documents say everywhere that Lemma 18 / Corollary E′ are checked by the author only and
  that the 27th and 29th checks are under way.
- Checks after each part: `consistency_check.py` passed (46 references, 49 arXiv ids,
  6584 lines / 1342 lines); nine quotation checks exit 0; reflow check 0 lines.
  status.json updated at 09:26:18Z.

### 2026-12-28 09:39 UTC — small addition to Remark (x); waiting for the 27th and 29th checks

- `fix42_part4.py` (09:28 UTC, 1 change): one sentence added to Comment (3) of Remark (x):
  the proof of Lemma 18 shows, as a by-product, that `K_C` is a Killing field of the metric
  `g_C` of the cross-section and that it vanishes identically iff `K` is tangent to the
  generators (compare Theorem 11 of reference 31). Consistency check passed (6594 lines),
  reflow check 0 lines.
- The twenty-seventh check (first version of Remark (ix)) and the twenty-ninth check (Lemma 18,
  Corollary E′) are still running; no completion notification yet, so nothing has been taken
  from their directories. While waiting: examined (without changing any file) whether
  Corollary C could also be obtained from Corollary E′ without Proposition 12; decided against
  a variant with analyticity only near the rotating components, because the rigidity theorem
  quoted from arXiv:gr-qc/9610010 would have to be applied to a truncated spacetime, which
  cannot be verified here.

### 2026-12-28 10:07 UTC — twenty-seventh and twenty-ninth checks received; fix43

- **Twenty-seventh check** (first version of Remark (ix); `review_twentyseven/`) finished:
  FATAL 0 / SERIOUS 0 / MINOR 7 / COSMETIC 6. It could not break Proposition 17 or Corollary E
  (re-derivation of the remarks on (EXP), Steps 1–5, 7; comparison with the cited passages;
  two scripts of its own). All findings concern documentation. Applied at 09:57 UTC
  (`scratch_final/fix43/fix43_part1.py`, 14 changes): description of the audit in the proof of
  Corollary E (path with `../`, the audit's own answer, its limits, its two undecided points and
  where Proposition 17 settles them); three overtaken sentences in Remarks (vi)–(viii); the
  origin of (NH) in Step 4 (Lewandowski–Pawłowski Thm 1 is a statement about horizon data — I
  re-read the theorem and the constraints (9)–(12) in `sources/gr-qc_0208032/`; the scaling
  limit is Kunduri–Lucietti's setting; the text now says that the hypotheses of these theorems
  are not gone through one by one, and why nothing behind the horizon is involved); the reading
  of (S1) (the end of the slice means its part in `M_ext`; no asymptotic condition on the
  induced metric is claimed or used) and of (S3); Step 1; two equation numbers and the sign
  convention of Chruściel–Nguyen (checked in `sources/1002.1737/`: (2.1), (2.2) carry
  `−2 dv dr̃`, (2.23) with (3.13) the opposite sign); Comment (1); header of Corollary E.
  New helper `scratch_final/fix43/audited_text_vs_live.sh`: the sections which the one-sided
  audit read completely are unchanged in the live text (only the notation list of §1.2
  differs, which the audit did not read). Accounts of the check: Comment (5) of Remark (ix),
  §7 item 10 (`fix43_part2.py`).
- **Twenty-ninth check** (Lemma 18, Corollary E′; `review_twentynine/`) finished:
  FATAL 0 / SERIOUS 0 / MINOR 2 / COSMETIC 5. Asked to break Lemma 18, it could not; every step
  re-derived; five scripts of its own (Kerr–Newman one-way estimate in closed form; energy
  identity; first variation along a Schwarzschild null geodesic; expansions; focal bound);
  counter-example attempts fail at named steps. Minor: one clause of Comment (2) overstated
  the status (one focal-point statement is taken from a sentence in a proof of
  arXiv:1005.1249; (AF) is running text; Corollary E′ inherits Corollary E's conditions);
  stale pointers (mostly fixed before the report arrived). Applied at 10:04 UTC
  (`fix43_part3.py`, 18 changes): Comment (2) reworded; the time coordinate of (AF) is now
  `t_∞` in the proof (it was denoted `t` like the function of fact (1)); list of local
  letters completed; three tacit facts spelled out; connected component in Step 6 (iv);
  version of reference 46 (v2, 13 May 2010, as stamped on the saved text); paraphrase of the
  hypotheses; Comment (1), Comment (4); §7 items 9 and 10 (account of the check).
- README (`fix43_readme.py`, 8 changes: two Overview cells, two bullet headings, the last
  sentence of the Lemma 18 bullet, Limitations (a) and (e), history) and status.json
  (`fix43_status.py`, 10 changes; updated 10:07:02Z) brought into line. Every step of Remarks
  (ix) and (x) has now been examined by one independent check in the version that check saw;
  the corrections made in response to the 27th, 28th and 29th checks are checked by myself
  only, and the documents say so.
- Checks after each part: `consistency_check.py` passed (46 references, 49 arXiv ids,
  6781 / 1392 lines); nine quotation checks exit 0; reflow check 0 lines; no "under way"
  statement left in the three documents.
- Next: (1) try to source the three standard facts used in Lemma 18 (closedness of the causal
  relation in globally hyperbolic spacetimes; deformation of causal curves which are not null
  geodesics; null geodesics beyond a focal point) from texts that can be opened (arXiv,
  publisher pages), instead of "standard, not looked up"; (2) a further independent check of
  the corrections made after the 27th–29th checks.

### 2026-12-28 10:16 UTC — fix44: the causality results used in Lemma 18 are now cited from opened sources

- Opened two further sources (arXiv; one API query to confirm the id of the second, a failed
  attempt before that to fetch an open-access review from link.springer.com, HTTP 503, not
  retried): P.T. Chruściel, *Elements of causality theory*, arXiv:1110.6706v1 (fetched
  10:07:44Z; `sources/1110.6706/`) and J.M.M. Senovilla, *Singularity theorems and their
  consequences*, arXiv:1801.04912v1 (fetched 10:09:35Z; `sources/1801.04912/`; journal
  reference from the arXiv record: Gen. Rel. Grav. 30 (1998) 701–848).
- Read: in the first, Lemma 2.4.14 (push-up), Corollary 2.4.16, Proposition 2.4.18 (a causal
  curve from p to q which is not a null geodesic ⇒ a timelike curve from p to q), Definition
  2.6.3, §2.8 (definition of global hyperbolicity), Proposition 2.8.1 (causal curves
  accumulating at p and q in a globally hyperbolic spacetime ⇒ a causal curve through both),
  Corollary 2.8.4, with the proofs given there; in the second, Definition 2.12 (focal point of
  a spacelike surface: the expansion of the orthogonal null family becomes unbounded),
  Proposition 2.7, Proposition 2.13 with proof, Proposition 2.14 (no neighbourhood of a causal
  curve from S to q contains a timelike curve from S to q iff the curve is a null geodesic
  orthogonal to S without focal point between S and q; proof only indicated).
- `fix44_part1.py` (applied 10:14 UTC, 13 changes in solution.md): Step 1 (a), Step 4 (limit
  curve by Proposition 2.8.1; direction from the time function), Step 5, Step 6 (iv) (the two
  definitions of focal points, the Raychaudhuri bound in the second sense, Proposition 2.14),
  the conditional paragraph of Lemma 18 (with a note that the twenty-ninth check saw these
  results as standard facts), Comment (2), §0.2, §0.3, §7 item 9, the standard-facts
  paragraph, reference 46, new references 47 and 48. `fix44_readme.py` (6 changes),
  `fix44_status.py` (3 changes; status.json updated). Consistency check passed (48
  references, 51 arXiv ids; 6814 / 1412 lines).
- This change is checked by myself only. Next: a further independent check (thirtieth) of
  everything that was changed after the 27th–29th checks.

### 2026-12-28 10:17 UTC — thirtieth check launched

- A further independent agent was asked to examine everything that changed in
  `solution/solution.md` since the copy frozen at 09:13:04 UTC (the corrections after the
  27th, 28th and 29th checks and the citations from references 47, 48), on a copy frozen at
  2026-12-28T10:16:32Z (`review_thirty/frozen/`, with the unified diff `diff_since_0913.txt`,
  947 lines, 40 hunks), against the sources and the three reports, and the consistency of
  README.md and status.json with it. Report expected in
  `review_thirty/REPORT_thirtieth_check.md`.

### 2026-12-28 10:47 UTC — while the thirtieth check runs: three things looked at, no file of the result changed

- **The hypothesis `L_ζ F = 0` of the smooth class (open issue).** Examined once more whether it
  can be derived when `ζ` is given on `D` only. Not pursued, for the following reasons. (a)
  Steps (a), (c) of Lemma 11 give `L_ζ 𝓕 = i k 𝓕` with a locally constant integer `k` on the set
  where `F` is non-null; to make `k` one constant on `D` one needs unique continuation for
  stationary Maxwell fields across the set where `K` is not timelike, which is not available
  without knowing that the span of `K` and `ζ` is timelike off the axis — and that is derived in
  the cited structure theory from orthogonal integrability (Chruściel–Costa, Thm 5.4/5.6 with
  condition (5.8)), i.e. from circularity, which itself uses the invariance of `F`. (b) A
  non-invariant field can violate the condition behind circularity: for the flat-space test
  field `E = ∇(x/r³)`, `B = ∇(y/r³)` (so that `E + iB = ∇(e^{iφ} ρ/r³)` and
  `L_ζ(E + iB) = i(E + iB)`) the energy density and the Poynting vector are axisymmetric, but the
  Poynting vector is poloidal, `(3ρz, 0, z² − 2ρ²)/r⁸` in cylindrical components — so
  `T_F(K, X) ≠ 0` for vectors `X` orthogonal to `K` and `ζ`
  (`scratch_final/noninherit/poynting_test_field.py`, sympy; a test field in flat space, not a
  solution of the coupled equations). So the hypothesis stays, as stated in the open issues.
- **`K` timelike on `M_ext`** (the point which the twenty-ninth check left unverified): in
  Chruściel–Costa, §2.2, a spacetime is called stationary if it carries a complete Killing
  field which is timelike in the asymptotically flat region `S_ext`, and `M_ext` is the union of
  the images of `S_ext` under its flow (eq. (2.9) there); Costa, Sec. 2, defines `M_ext` by the
  same formula (his (2.8)) and calls `K` stationary if it is timelike at large distances. A
  note on this will go into §7 item 10 with the next set of corrections.
- **Final re-run of the scripts** started at 10:38 UTC from a private copy
  (`scratch_final/final_rerun/`, driver `scratch_final/final_rerun_driver.sh`): the seventeen
  light scripts finished with exit code 0 and outputs identical to the saved ones except for
  printed times (`verify_reduction`, `verify_double_kerr`, `verify_area_function`); the two
  charged double-Kerr scripts are still running.

### 2026-12-28 11:20 UTC — thirtieth check received; fix45; final re-run of the scripts finished

- **Thirtieth check** (`review_thirty/REPORT_thirtieth_check.md`, 378 lines; independent agent, copy
  frozen at 10:16:32 UTC with the differences from the copy of 09:13:04 UTC):
  **FATAL 0 / SERIOUS 0 / MINOR 6 / COSMETIC 5.** No error found in the mathematics of the changed
  passages. Lemma 18, Steps 1 (a), 4, 5, 6 (iv) with the citations from arXiv:1110.6706 and
  arXiv:1801.04912: sources quoted correctly and applied within their hypotheses; the (NH)
  passage of Step 4 of Proposition 17: accurate, scaling limit re-derived and tested by its
  script `t4_scaling_limit.py` (13 lines True); the claim that the audited sections are
  unchanged: confirmed by its script `t1_audited_sections.py`.
- Findings (all documentation): M1 solution.md did not mark the 10:14 change as checked by
  ourselves only; M2 the text said that Galloway–Senovilla define focal points through the
  index form — they give no definition (verified: the word occurs only in statements and in
  the proof of Prop. 1, which quotes a criterion from two books); M3 incomplete, mutually
  different summaries of what Lemma 18 rests on; M4 §6.1 gave the answer for Corollary E′
  without its conditions; M5 the account of the 27th check omitted one undecided point
  (classification of circle actions, rotations in the asymptotic region; verified in §4 item 1
  of that report); M6 a stale sentence in status.json. C1 letter `θ` with two meanings; C2 a
  broken sentence; C3 wording on the sign convention of Chruściel–Nguyen (verified: (2.1) has
  −2 dv dr̃, (2.23) has +2ψ dv dr̂, (3.13) gives ψ(0,·) > 0); C4 three points of wording in
  Lemma 18; C5 reading of hypothesis (6.1) of Chruściel–Costa in Step 2 (source re-read).
- **fix45** (`scratch_final/fix45/`; snapshots `*_before_fix45.*`): `fix45_part1.py` (11:13 UTC,
  13 changes in solution.md: M2, M3, M4, C1–C5), `fix45_part1b.py` (2 changes: a pointer in Step
  6 (iv) to the proof of Proposition 4.1 of Senovilla's review, which combines Propositions 2.7
  and 2.14 exactly as the step does — noted by the check, verified by me in the saved text,
  lines 3542–3552; and the entry of reference 48, for which I also read Definition 2.1 and the
  conventions on surfaces after it, lines 183–268), `fix45_part2.py` (11:16 UTC, 10 changes:
  Comments (5) and (4) of Remarks (ix), (x); §7 items 9 and 10 — accounts of the 27th, 28th,
  29th checks, the note on the definition of `M_ext`, the account of the thirtieth check),
  `fix45_readme.py` (11 changes), `fix45_status.py` (12 changes; status.json updated at
  11:19:48Z; an interim update had been made at 11:13:35Z).
- What the accounts now say is checked by myself only: the corrections of fix45, and the few
  lines added to Step 6 of the proof of Proposition 17 at 09:19 UTC (they were in the
  differences which the thirtieth check read, but its report does not name them among the
  passages examined and lists Step 6 among the steps read for context).
- **Final re-run of all 19 scripts** from a private copy (`scratch_final/final_rerun/`,
  10:38–11:16 UTC): every script exit code 0, empty error output, outputs identical to the
  saved ones except printed running times (in `verify_reduction`, `verify_double_kerr`,
  `verify_area_function`, `verify_charged_double_kerr`, `scan_charged_double_kerr`).
- After fix45: `consistency_check.py` passed (48 references, 51 arXiv ids; 6948 / 1458 lines);
  nine quotation checks passed; `reflow_long.py` 0 lines; `audited_text_vs_live.sh`: appendices
  identical, main part differs only in the two hunks of the §1.2 notation list.

### 2026-12-28 11:22 UTC — thirty-first check launched

- A further independent agent was asked to check the corrections of fix45 (hunk by hunk
  against the thirtieth report and the saved sources), the accounts of the thirtieth check in
  the three documents, the note on the definition of `M_ext`, the claim on the final re-run of
  the scripts, and to make a cold read of the summaries for contradictions and stale
  statements; on copies frozen at 2026-12-28T11:20:59Z (`review_thirtyone/frozen/`, with diffs
  against the copies of 10:16:32 UTC: 17 hunks in solution.md, 8 in README.md, a
  sentence-level diff of status.json). Report expected in
  `review_thirtyone/REPORT_thirtyfirst_check.md`.

### 2026-12-28 12:09 UTC — thirty-first check received; fix46

- **Thirty-first check** (`review_thirtyone/REPORT_thirtyfirst_check.md`, 338 lines; independent
  agent, copies frozen at 11:20:59 UTC): **FATAL 0 / SERIOUS 0 / MINOR 3 / COSMETIC 6.** All
  eleven findings of the thirtieth check corrected, every correction right in substance; Step 6
  (iv) of Lemma 18 complete in its new wording; statements about the sources agree with the
  saved texts with one exception (N3); the statement on the final re-run true in every part
  (it compared the outputs: 14 identical byte for byte, 5 differ in printed times only);
  nowhere is the answer stated more strongly than what is proved.
- Findings: N1 short forms (status headline and open issue, two README places, §7 item 9) did
  not carry the exception "checked by the author only" for the lines added to Step 6 of
  Proposition 17 at 09:19 UTC; N2 my account said the thirtieth check had examined the sentence
  added at 09:28 UTC — its report does not name it (verified by grep: no "09:28", no "Comment
  (1)", no "Step 3" in that report), plus the docstring of the script and "steps unchanged";
  N3 my pointer to the proof of Proposition 4.1 of Senovilla's review left out that this proof
  assumes null geodesic completeness and a future-trapped surface (verified in the saved text,
  lines 3542–3552). K1 wording in Step 6 (iv); K2 Proposition 1 of Galloway–Senovilla is now
  dispensable but still listed; K3 times; K4 the reading of `M_ext` (the remark after (2.10)
  of Chruściel–Costa on the independence of the choice of `S_ext`: read, lines 413–416); K5
  two shorter lists; K6 three inexactnesses in the account of the thirtieth check.
- **fix46** (`scratch_final/fix46/`; snapshots `*_before_fix46.*`): `fix46_part1.py` (12:05 UTC,
  9 changes in solution.md: N3, K1, K2, K4 pointer in Step 5, K5, entry of reference 48),
  `fix46_part2.py` (12:08 UTC, 9 changes: Comments (5), (4); §7 items 9, 10 — N1, N2, K3, K4,
  K6 and the account of the thirty-first check), `fix46_readme.py` (9 changes),
  `fix46_readme_brief.py` (a new section *In brief* of 38 lines at the top of README.md: a
  digest of the first paragraph, the Overview table and the Limitations; no new content),
  `fix46_status.py` (10 changes, among them the first part "IN SHORT" of the headline
  rearranged into: the three classes, what is open, what the statements are conditional on,
  the state of the checks, the earlier reductions; no new content), `fix46b.py` (wording "two
  standard classes and a third which widens the first" in the new summaries, to agree with the
  first paragraph of the README and the header of solution.md; one bullet re-wrapped by hand).
  status.json updated at 12:09:17Z.
- (C1) and (S6)(b) were deliberately not touched for K4: they lie in the sections which the
  audit of the proof of Theorem B read, and the proof of Corollary E states that these are
  unchanged; the pointer was put into Step 5 of the proof of Lemma 18 instead.
- After fix46: `consistency_check.py` passed (48 references, 51 arXiv ids; 7025 / 1538 lines);
  nine quotation checks passed; `reflow_long.py` 0 lines; `audited_text_vs_live.sh`: appendices
  identical, main part differs only in the two hunks of the §1.2 notation list; no statement
  about work under way in the three documents.
- Checked by myself only now: the corrections and additions of fix46; and four small passages
  which the thirtieth check read without naming them in its report (lines added to Step 6 of
  Proposition 17 at 09:19; the sentence of 09:28 in Comment (3) of Remark (x); a clause of
  Comment (1) of Remark (ix) reworded at 09:57; a parenthesis in Step 3 of Lemma 18 added at
  10:04), with the docstring of `verify_area_function.py`.

## 2026-12-28 12:13 UTC — thirty-second (narrow) check launched

- Correction to the entry above: README.md has 1539 lines (not 1538) after the one bullet of
  the new section *In brief* was re-wrapped by hand; `consistency_check.py` was run again
  after that (passed, 7025 / 1539 lines).
- Frozen copies of the three documents (12:10:03Z) and diffs against the copies which the
  thirty-first check read are in `review_thirtytwo/frozen/` (solution.md: 14 hunks, README.md:
  8 hunks, status.json: sentence-level diff).
- An independent agent was started at about 12:12 UTC with a narrow brief: (1) the corrections
  N1–N3, K1–K6 hunk by hunk, against the report of the thirty-first check and the saved texts
  (Senovilla's Proposition 4.1 with proof; Chruściel–Costa §2.2 with the remark after (2.10);
  Costa §2); Step 6 (iv) of the proof of Lemma 18 once more as a proof; (2) the new README
  section *In brief* against the precise statements (Theorem B, Corollaries C, C′, E, E′,
  §0.3, §6.1) — hypotheses omitted, anything stated more strongly than proved, whether class 1
  is contained in class 3; (3) the rearranged first part of the status headline, also against
  its previous version (lost caveats); (4) cross-file consistency of the top-level statements.
  It writes only in `review_thirtytwo/`. No network.
- While it runs I do not touch the three documents (so that its line numbers stay valid).

## 2026-12-28 12:48 UTC — thirty-second check received (no fatal, no serious finding); fix47; a new line of attack on open part (ii) found while it ran

- **Thirty-second check** (`review_thirtytwo/REPORT_thirtysecond_check.md`, 279 lines; FATAL 0 /
  SERIOUS 0 / MINOR 4 / COSMETIC 4). All nine findings of the thirty-first check corrected and
  right; Step 6 (iv) of Lemma 18 complete and free of circularity; pointer to Senovilla's
  Proposition 4.1 accurate; `M_ext` note agrees with both sources; accounts of the thirty-first
  check agree with its report; class of Corollary E′ contains that of Theorem B; no caveat lost,
  no claim strengthened. Minor: M1 my list of four author-only passages was not exhaustive (five
  further small changes of 09:19, 09:57, 10:04 UTC; one short form in status.json contradicted
  the list; headline lacked the docstring); M2 *In brief* gave no extra condition for class 3
  and neither summary named the analyticity theorem behind Corollary C′; M3 novelty sentence
  of *In brief* dropped the caveat that no literature search was made; M4 a stale sentence at
  the end of README "Result (in a few lines)" ("only one step … so far"). Cosmetic: C1 time
  12:08 (files changed 12:05–12:10); C2 wording of *In brief*; C3 four omissions in the accounts
  of the thirty-first check; C4 "without new content" (the statement "widens the first" stood
  nowhere else).
- **fix47** (`scratch_final/fix47/`, snapshots `*_before_fix47.*`; applied at 12:48 UTC):
  `fix47_solution.py` (6 changes: Comments (5) and (4), §6.1 [why class 3 contains class 1],
  §7 item 9, §7 item 10 [full list of author-only passages; account of the thirty-second
  check]), `fix47_readme.py` (14 changes: *In brief*, the stale sentence, Overview cells,
  bullet headers, Limitations (a), history, Novelty bullet), `fix47_status.py` (7 changes;
  `updated` 12:48:01Z). After it: `consistency_check.py` passed (48 references, 51 arXiv ids;
  7082 / 1583 lines), nine quotation checks passed, `reflow_long.py` 0 lines for solution.md,
  `audited_text_vs_live.sh`: appendices identical, main part differs only in the two hunks of
  the §1.2 notation list. Checked by myself only: fix47.
- **While the check ran (12:15–12:45 UTC): attack on open part (ii) — the hypothesis
  `L_ζF = 0` of Corollary E′ — by a route not tried before.** Earlier (≈10:47 entry) I had
  judged a bootstrap "too risky". The missing piece was found now:
  1. *Start.* If a component is charged, there is a non-empty open invariant subset of `D`
     next to it on which `L_ζF = 0`: on a component of the non-null set `ψ_θ^*𝓕 = e^{ikθ}𝓕`
     (Lemma 11 (a), (c)), and the average over a `ζ`-orbit of the pull-back of `𝓕` to the
     cross-section is non-zero somewhere, which forces `k = 0` there.
  2. *Unique continuation.* Fourier modes `F_m` of `F` with respect to the `U(1)` action solve
     Maxwell's equations, with `L_K F_m = 0`, `L_ζ F_m = i m F_m`. Where some `K + cζ` is
     timelike (off the axis: `W > 0`) the components of `F_m` in a flow-box chart of `K + cζ`
     satisfy an elliptic system with scalar principal part → Aronszajn's theorem (statement
     taken from arXiv:1808.09792, Theorem 2.1, opened now) → `F_m = 0` (`m ≠ 0`) on the whole
     connected component `𝒰′` of `{W > 0} ∖ 𝒜` → `L_ζF = 0` and (Costa Prop. 3.1) orthogonal
     integrability there.
  3. *The new lemma (one-sided).* On `𝒰′` the one-form `(X K♭ − A ζ♭)/W` is closed (it is
     `−dt` in adapted coordinates). In a chart `(a, b)` of the plane section `Y` in which the
     kernel of `l♭ = K♭ − (A/X)ζ♭` is spanned by `∂_a`, this gives `∂_a(W/(Xμ)) = 0` on `𝒰′`;
     since `W = 0` on `∂𝒰′`, the set `𝒰′ ∩ Y` is locally a union of full `a`-segments, so
     `∂𝒰′ ∩ Y` is locally a union of integral curves of that kernel — with no assumption on
     the other side and no non-degeneracy. With the circularity identities at boundary points
     (by continuity), `A/X` is constant along these curves.
  4. Then the Poincaré–Bendixson/Jordan argument of Step 6 of Proposition 17 runs with
     `Λ := closure of {boundary points with A/X = −c₀}` and gives `∂𝒰′ = ∅`, i.e.
     `𝒰′ = D ∖ 𝒜`, `L_ζF = 0` on `D`. Needed besides: `W > 0` near each horizon component
     (true at non-degenerate ones by the Gaussian null form; at degenerate ones the
     near-horizon values (NH) presuppose invariance of `F`, so there it stays a hypothesis).
  Checked so far: the identities by hand and by a script (`scratch_final/remark_xi/
  verify_inheritance.py`: frame algebra; a general circular metric in non-adapted coordinates;
  Kerr–Newman in ingoing coordinates; all lines True); Lemma 15 (iii), (16.2)–(16.3), Steps 3
  and 5 of Proposition 17 re-read: they do not use `L_ζF = 0`. Literature: Tod
  (gr-qc/0611035, §1 and the list of open cases at the end) quotes Michalski–Wainwright
  (inheritance for orthogonally transitive, non-null fields) and says that orthogonal
  transitivity "seems to be a definite restriction" in the non-inheriting case; arXiv searches
  (four queries at 12:36–12:39 UTC, outputs in `sources/arxiv_search/aronszajn/`) found nothing
  on the axial field in the smooth class. **Plan:** write this up as Remark (xi) (Proposition
  19, Corollary E″), install the script as the twentieth, and have it attacked by an
  independent check before it enters the summaries as a result.

## 2026-12-28 13:20 UTC — Remark (xi) installed (Proposition 19, Corollary E″); thirty-third check being launched

- **Re-read of the new argument before installing it** (author's own adversarial pass): went through
  (a) and (d)–(h) of Step 6 of the proof of Proposition 17 sub-step by sub-step with the new sets
  `Ω₀ = {q ∈ ℬ : c(q) = c₀}`, `Λ` in the place of the old ones, and listed the properties used
  (invariance, closedness in `D ∖ 𝒜`, `l₀` null, future-directed and orthogonal to `K`, `ζ` on
  `Ω₀`, `K` null on `Λ ∩ 𝒜`, compactness of `Λ ∩ Σ`, local invariance under the flow of `V`,
  non-emptiness): all hold. Small corrections of wording in the source text (the pointer to the last
  paragraph of (d); the two meanings of `λ`; `ℬ` does not meet the collars simply because `W > 0`
  there; the place of Tod's list of open cases — before the Appendix of gr-qc/0611035, text lines
  719–746 of the saved extraction; display (19.1) shortened).
- **fix48** (`scratch_final/fix48/`; snapshots of the three documents taken before):
  `insert_remark_xi.py` inserted Remark (xi) into `solution/solution.md` before Corollary D at
  13:14 UTC (383 lines), added reference 49 (Branding–Oniciuc, arXiv:1808.09792, for the statement
  of Aronszajn's theorem), a clause in the list of standard facts, and the twentieth script
  `solution/verify_inheritance.py` (run at 13:13 UTC, 18 labelled lines, all True, saved output
  `verify_inheritance.out`) in §8; `fix48_solution.py` (9 replacements: §0.2, the dependency chain,
  the list of results, the cited results, §6.1 twice, §7 items 9 and 10, a pointer at Corollary E′);
  `fix48_readme.py` (18 changes: preamble, In brief, Overview row, Result bullet, Reproduction,
  Sources, a new Limitations bullet, Novelty); `fix48_status.py` (headline, verified, novelty, a
  ninth open issue; updated 13:19:44Z). Everywhere the new statement is marked as checked by the
  author only at the time of writing.
- Checks after fix48: `consistency_check.py` passes (20 scripts, 49 references, 52 arXiv
  identifiers; solution.md 7516 lines, README.md 1673); the nine quotation checks pass;
  `reflow_long.py solution.md check` 0; audited sections unchanged (Appendices identical).
- **Thirty-third check** being launched on copies frozen now (`review_thirtythree/frozen/`):
  an independent agent asked to break Proposition 19 and Corollary E″ (Step 0: do the re-used
  parts really not use `L_ζF = 0`; Steps 1–5; the use of Aronszajn's theorem; the statements on
  the literature; the script).
- **Idea noted while re-reading (not yet in the documents; to be worked out while the check runs):**
  Hypothesis (W⁺) might be derivable. At a degenerate component the pull-backs of `F` and `⋆F` to
  the horizon are invariant under the flow of `ξ_i` (by (16.3)), hence under `ζ` if `Ω_i ≠ 0`; and
  the Maxwell equations at `r = 0` give `2∂_vF_{ra} = −(dΨ − Ψβ)_a + (⋆(db − bβ))_a` (hand
  computation; to be verified by computer algebra), a ∂̄-type equation for `Ψ + ib` when the left
  side vanishes, whose solutions on the sphere are fixed by one constant. If this holds up, the
  near-horizon data of the Maxwell field are invariant under `ζ` at every degenerate component, and
  the cited near-horizon uniqueness theorems give (NH), hence (W⁺), as in Step 4 of the proof of
  Proposition 17.

## 2026-12-28 14:06 UTC — thirty-third check (result), corrections (fix49); Lemma 20 and Proposition 21 derived (Remark (xii), not yet installed)

**Thirty-third check** (independent agent asked to break Proposition 19; copies frozen 13:20 UTC;
report `review_thirtythree/REPORT_thirtythird_check.md`): FATAL 0 / SERIOUS 1 / MINOR 5 /
COSMETIC 6. It did not break the proposition: Steps 1–6 re-derived by hand, the re-used parts
of earlier proofs (Step 0) contain no hidden use of `L_ζ F = 0`, the claim of Step 4 (iii) and
the properties used in Step 5 hold, Theorem 2.1 of arXiv:1808.09792 covers the use made of it,
script output identical, eleven sabotaged variants detected. The serious finding is an
overclaim in wording: four one-line descriptions of Proposition 19 omitted Hypothesis (W⁺).
Minor: three stale sentences (invariance of F "not derived" for smooth fields); CNTV's theorem
is for a constant rate; Tod's remark on non-null fields at fixed points of the rotation was
omitted in Comment (2); Costa's Prop. 3.1 is stated for exact F (its proof applies on 𝔖₁); a
README sentence said that a test field shows that orthogonal integrability fails. Cosmetic: six.

**fix49** (applied at 14:05 UTC; snapshots and scripts in `scratch_final/fix49/`): all twelve
findings corrected — solution.md 23 replacements (now 7604 lines), README.md 15 (now 1721
lines), status.json 9 substitutions (novelty with (W⁺); account of the check; `updated`). The
account of the check stands at the end of §7 item 10 of solution.md, in Comment (4) of Remark
(xi), in the README (Overview row, Result bullet, Limitations bullet, list of checks) and in
status.json. These corrections are checked by the author only. After fix49:
`consistency_check.py` ALL CONSISTENCY CHECKS PASSED (20 scripts, 49 references, 52 arXiv
identifiers); the nine quotation checks pass; `reflow_long.py` 0 lines split; Appendices A–D
identical to the audited text.

**New result, derived between about 13:25 and 13:55 UTC while the check ran (author only so
far; to be installed as Remark (xii)): Hypothesis (W⁺) can be derived.** Idea: (W⁺) was needed
because the near-horizon uniqueness theorems behind (NH) presuppose data invariant under the
rotations, and F was not known to be invariant. But the Maxwell equations at the points of a
Killing horizon, in the Gaussian null coordinates (17.1) with `ξ_i = K + Ω_i ζ = ∂_v`, give
(Lemma 20): (i) the charge densities 𝔢 = F(∂_v,∂_r) and 𝔟 (pull-back of F to the cross-section)
do not depend on v — this uses F(ξ_i,·) pulled back to the horizon = 0, i.e. (16.3), i.e. the
Einstein equations; (ii) the transversal component 𝔞 (pull-back of F(∂_r,·)) satisfies
`∂_v 𝔞 + κ_i 𝔞 = ½ 𝔈` with 𝔈 = −(d𝔢 − 𝔢β₀) + ⋆(d𝔟 − 𝔟β₀); (iii) if Ω_i ≠ 0, then L_K F = 0
with K = ∂_v − Ω_i ζ turns v-independence into invariance under the rotations for 𝔢, 𝔟, and a
Fourier decomposition of (ii) (modes satisfy (imΩ_i + κ_i) 𝔞_m = 0 for bounded solutions) gives
it for 𝔞: at a rotating component F is invariant under ζ at the points of the horizon; (iv) if
κ_i = 0 then 𝔈 = 0, which for Ω_i = 0 is a Cauchy–Riemann-type equation for 𝔮 = 𝔢 + i𝔟 on the
sphere whose bounded solutions have only the mode m = 0. Hence (Proposition 21) the data which
enter the theorems of Lewandowski–Pawłowski (Theorem 1 of gr-qc/0208032) and
Kunduri–Lucietti (0812.1576) are invariant, (W⁺) holds given those theorems, and (Corollary
E‴) for N ≥ 2 with a charged component an axial Killing field of the metric on D suffices.
Checks made: hand derivation of the Maxwell equations at r = 0; script
`scratch_final/remark_xii/verify_nh_maxwell.py` (17 labelled lines, all True, about 7 s; no
field equation assumed; general metric of the form (17.1) and general two-form with
F(∂_v,∂_a) = O(r)); 𝔈 = 0 compared with eq. (11) of Kunduri–Lucietti (conventions fixed by its
static case, eq. (14)) and with eq. (47) of Lewandowski–Pawłowski (rotation one-form
ω = −½β₀); re-read in the saved texts: Lewandowski–Pawłowski §2 eqs. (9)–(14), §2.3 eqs.
(45)–(49), Theorem 1 and the paragraph after it; Kunduri–Lucietti Results 1–2 and eqs.
(3)–(11); for Comment (2) of Remark (xi) also Tod gr-qc/0611035 (§1, list before the Appendix)
and CNTV 1802.09915 (assumption of a constant rate). Considered and rejected as an objection:
stationary non-axisymmetric test fields on a rotating background (for test fields (16.3) is
not available). Not attempted further: rigidity without analyticity (no ζ a priori).

## 2026-12-28 14:09 UTC — Remark (xii) installed (Lemma 20, Proposition 21, Corollary E‴; fix50); thirty-fourth check being launched

Before installing, the source of the remark was re-read and each step re-derived once more by
hand: (i) the components (v,x¹,x²) of dF and ν = r of the divergence at r = 0; (iii) the Lie
derivative of F along K = ∂_v − Ω_i ζ on the components 𝔢, 𝔟 dA, 𝔞 and the Fourier argument
((imΩ_i + κ_i) 𝔞_m = 0); (iv) ⋆(D𝔮) − iD𝔮 = −⋆𝔈 + i𝔈, the isothermal coordinate τ, the mode
equation 𝔮_m′ = (m + β_τ + iβ_φ) 𝔮_m and the bound |∫β_τ dτ| ≤ L sup|β₀|; the scaling limit
of F in the Kunduri–Lucietti paragraph (𝔢 dv∧dr + r dv∧d𝔢 + 𝔟 dA); the use of
Lewandowski–Pawłowski's Theorem 1 with 𝔞 replaced by its mean for Ω_i = 0. Nothing found.

**fix50** (applied at 14:09 UTC; snapshots and scripts in `scratch_final/fix50/`):
`solution/verify_nh_maxwell.py` installed as the twenty-first script and run in `solution/` at
14:08 UTC (17 labelled lines, all True, ALL CHECKS PASSED, 6 s; output saved as
`verify_nh_maxwell.out`); Remark (xii) inserted before Corollary D (225 lines) with pointers in
Remark (xi), reference entries 8 and 9 extended, the standard facts, the §8 row, run line and
timing; summaries of solution.md (§0.2, dependency chain, list of results, §6.1 twice, pointer at
Corollary E″, §7 items 9 and 10: 8 replacements; now 7868 lines); README.md (22 replacements,
now 1797 lines: preamble, In brief, Still open, What is new, Verification, Overview row,
Result bullet, Reproduction, Sources, Limitations bullet, Novelty, list of checks);
status.json (headline: LAST ADDITION; OPEN sentence; verified; novelty; last open issue;
`updated`). Everything on Remark (xii) is marked as checked by the author only. After fix50:
`consistency_check.py` ALL CONSISTENCY CHECKS PASSED (21 scripts in README block and run
line, 49 references, 52 arXiv identifiers); nine quotation checks pass; `reflow_long.py` 0
lines split; Appendices A–D identical to the audited text.

Copies frozen in `review_thirtyfour/frozen/` (with the differences of fix49 and fix50); the
thirty-fourth check (independent agent, asked to break Lemma 20, Proposition 21 and Corollary
E‴, and to examine the fix49 corrections and the summaries) is launched on them.

## 2026-12-28 14:19 UTC — Lemma 20 tested on Kerr–Newman (twenty-second script), while the thirty-fourth check runs

Adversarial test of the newest formula on an exact solution: `solution/verify_nh_kn.py`
(written from scratch; ingoing Kerr coordinates; horizon data defined covariantly, without
Gaussian null coordinates: 𝔢 = F(ξ,n), 𝔞 = F(n,·), β₀ = −2g(n,∇ξ), n null, orthogonal to the
cross-section {v = const}, g(ξ,n) = 1). Result: the Kerr–Newman metric and field are verified
first (Maxwell exactly; Ric = 2T_F in exact rational arithmetic at three points); then
κ𝔞 = ½𝔈 holds exactly for both components, with 𝔞 and 𝔈 not identically zero; it fails with
the other sign of ⋆ and without the factor ½; in the extreme case κ = 0 and 𝔈 = 0 while 𝔞 ≠ 0;
𝔢 + i𝔟 = ±Q/(r₊ ± ia cos θ)². 22 labelled lines, all True, ALL CHECKS PASSED, 94–96 s (run in
`solution/` at 14:16 UTC, output saved). So signs and factors of Lemma 20 (ii)–(iv) are
confirmed on a rotating charged horizon, independently of the identity script.
Documented at 14:19 UTC (`scratch_final/fix51/fix51_kn.py`): solution.md (Comment (4) of Remark
(xii), §8 row, run line, timing, end of §7 item 10), README.md (Twenty-two scripts,
Reproduction, Result bullet, Limitations bullet), status.json (verified; `updated`). The copies
frozen for the thirty-fourth check do not contain this script. Also re-read while waiting:
Chruściel–Nguyen arXiv:1002.1737 §3 (lines 440–466, 568–600, 655–668, 1545–1560 of the saved
text): the near-horizon geometry is taken from Lewandowski–Pawłowski as determined by area
and charges; the second-order coefficient of g(ξ,ξ) at the horizon is fixed by the Einstein
equations at r = 0, whose Maxwell stress involves 𝔢 and 𝔟 only (no 𝔞: F^{ra} = 0 at r = 0), so
(NH) needs the invariance of the Maxwell data at the points of the horizon only. And the
derivation of (16.3) (lines 3064–3081 of solution.md) uses Ric(∂_v,∂_v) = 0 for the metric form
and Ric = 2T_F at r = 0 only — no invariance of F under ζ.

## 2026-12-28 14:23 UTC — brief literature search for Lemma 20 / Corollary E‴ (while the thirty-fourth check runs)

Eight keyword queries of the arXiv API at 14:21–14:23 UTC (4 s apart; a first batch over http
returned redirects only and was repeated over https; results in
`sources/arxiv_search/nh_inheritance/q1.xml`–`q8.xml`): "symmetry inheritance" + horizon +
electromagnetic (1 hit); "Killing horizon" + Maxwell + inherit* (2); "isolated horizon" +
Maxwell + axisymmetr* (2); non-inheriting + "black hole" (25); "symmetry inheritance" +
"black hole" (7); "symmetry inheritance" + electromagnetic (3); noninheriting (5);
"symmetry inheritance" + "Killing horizon" (2). Relevant hits: Tod gr-qc/0611035 (already
used); Barjašić–Gulin–Smolić arXiv:1705.00628 (symmetry inheritance for nonlinear
electromagnetic fields); papers of Smolić and co-authors on scalar fields (1501.04967,
1609.04013, 1709.07456, 2101.05816; titles and abstracts only); Matejov–Podolský 2101.00038
(extremal isolated horizons, generalising Lewandowski–Pawłowski; abstract only). None states
Lemma 20 (iii) (a K-invariant Maxwell field is ζ-invariant at the points of a rotating Killing
horizon) or Corollary E‴. Opened: arXiv:1705.00628v2 (PDF saved in `sources/1705.00628/`,
text extracted; read: abstract, introduction up to eq. (4), end of Section IV on the
constancy of the potentials on Killing horizons for inheriting fields in circular spacetimes,
and the final remarks). Its final remarks say that it would be interesting to look for
further constraints on non-inheriting fields from the presence of black-hole horizons or from
asymptotic conditions; its introduction says that the inheritance assumed in uniqueness
theorems deserves a justification. To be cited as context (new reference 50) in fix51.

## 2026-12-28 14:27 UTC — documentation while the thirty-fourth check runs (fix51, parts 2 and 3)

`scratch_final/fix51/fix51_search.py` (applied 14:24 UTC): the literature search of 14:21–14:23 UTC
and reference 50 (arXiv:1705.00628) in Comment (3) of Remark (xii), in the reference list, in
the README (What is new, Sources, Limitations, Novelty) and in status.json (novelty); the
paraphrased passages are asserted to be in the saved text. `fix51_misc.py` (applied 14:27 UTC):
§0.1 item 4 of solution.md did not mention Corollaries E″ and E‴ — one sentence added; a
sentence in Comment (1) of Remark (xii) on what was not examined (whether Lemma 20 (iii) could
replace the charge condition: it would need unique continuation from the horizon); the README
sentence on why (W⁺) is needed now points to Remark (xii). Consistency check passes (22
scripts, 50 references, 53 arXiv identifiers). These changes are by the author only and were
not seen by the thirty-fourth check.

Thought about the main open part once more (existence of ζ on D without analyticity) with the
new tools: Lemma 20 needs ζ; without ζ the horizon is only known to be non-expanding (Lemma
18), its generator space carries the rotation induced by K if the component rotates, and the
extension of the corresponding field into the exterior is the open problem (ill-posed
characteristic problem; the cited local results extend only near the horizon). A possible
strengthening which was considered and not pursued: dropping the charge condition of
Proposition 19 when a component rotates (Lemma 20 (iii) gives L_ζF = 0 on the horizon; the
modes of F then vanish there, presumably to infinite order, but the passage into the exterior
needs a unique continuation theorem for an elliptic system which degenerates at the horizon,
which we do not have). Not needed for the problem, which assumes a charged component.

## 2026-12-28 15:04 UTC — thirty-fourth check (result) and corrections (fix51, parts 4–6); twenty-third script

**Thirty-fourth check** (independent agent asked to break Lemma 20, Proposition 21, Corollary
E‴; work 14:11–14:47 UTC on copies frozen 14:09 UTC; report
`review_thirtyfour/REPORT_thirtyfourth_check.md`): FATAL 0 / SERIOUS 0 / MINOR 10 / COSMETIC 7.
It did not break the lemma, the proposition or the corollary. Own re-derivation of Lemma 20
(i), (ii) by hand and with its own script (different method); own Kerr–Newman test of (ii),
(iii) (non-extreme, exact at three latitudes; wrong sign/factor fail); (16.3) available
without L_ζF = 0; (iii), (iv) by hand; no circularity in Proposition 21; sources compared;
script run, nine sabotaged copies detected. Weakest step (finding 1; "could count as SERIOUS
under a strict reading"): Step 5 needs F(0,·) > 0 in (DH), which is not a conclusion of
Lewandowski–Pawłowski's Theorem 1 but comes from the (v,r) Einstein equation at r = 0 inside
the passage of Chruściel–Nguyen which I had not re-derived; the check verified
Ric(∂_v,∂_r)|₀ = ∂_rφ̂ − ½|β₀|² + ½ div β₀ and T_F(∂_v,∂_r)|₀ = −½(𝔢² + 𝔟²), so only 𝔢, 𝔟 enter.
Other minor findings: justification of the replacement of 𝔞 by its mean too thin (and needed
only if 𝔮 ≡ 0, since T_F(∂_r,∂_a) = 𝔢𝔞 + 𝔟⋆𝔞); "every Maxwell field" false for test fields;
eq. (11) of Kunduri–Lucietti matches 𝔈 = 0 only for one convention of ⋆₂; §0.3 sentence
without "given the results cited for (NH)" (written at 14:05, before Remark (xii) was
installed at 14:09); no entry for Proposition 21 in "taken from the literature"; stale README
sentence on the last row; "all nineteen scripts" in status.json; self-contradictory open
issue; conditions of Corollary E‴ named only in part in the README Result bullet. Cosmetic:
seven.

**My own verification of the formulas of finding 1 and 2** before using them:
`solution/verify_nh_einstein.py` (twenty-third script; written from scratch): Part A — T_F at
r = 0 for an arbitrary two-form with F(∂_v,∂_a) = rZ_a: T(∂_v,∂_v) = 0, T(∂_v,∂_a) = 0,
T(∂_v,∂_r) = −½(𝔢²+𝔟²), T(∂_a,∂_b) = ½(𝔢²+𝔟²)μ_ab, T(∂_r,∂_a) = 𝔢𝔞_a + 𝔟(⋆𝔞)_a; Part B — Ricci at
r = 0 for (17.1) with coefficients expanded in r: (16.2) again, and for φ̂(0,·) = 0
Ric(∂_v,∂_r) = ∂_rφ̂ − ½|β₀|² + ½ div β₀, Ric(∂_a,∂_b) free of transversal coefficients; Part
C — new consequence: W = r²𝔴₀ + O(r³) at a degenerate component with
𝔴₀ = X₀(𝔢² + 𝔟² − ½|β₀|² + ½ div β₀) + β₀(ζ)², tested on extreme Kerr–Newman where it equals
(n^r)² sin²θ, n^r = (r₊²+a²)/Σ (W = Δ sin²θ). A first version of line (A0) failed because sympy
did not simplify square roots of unspecified functions; the convention check is now made for
a general positive definite matrix in Cholesky form. 18 labelled lines, all True, ALL CHECKS
PASSED, about 1 min; run in `solution/` at 15:01 UTC, output saved.

**fix51 parts 4–6** (applied at 15:03 UTC; `scratch_final/fix51/fix51_solution.py`, `fix51_readme.py`,
`fix51_status.py`; snapshots `*_before_fix51main.*`): all seventeen findings corrected.
solution.md (27 replacements, now 8052 lines): proof of Proposition 21 — "for one purpose" in
the text of Step 4; two cases for 𝔞 at Ω_i = 0 (𝔮 nowhere zero ⇒ 𝔞 invariant by the (r,a)
Einstein equation; 𝔮 ≡ 0 ⇒ theorem applied with the mean, constraints contain Φ₂ only through
its derivative along the null normal); new paragraph "The coefficient on which Step 5 rests"
with the formula for 𝔴₀; concluding paragraph says on which theorem the statement rests;
introduction of the remark ((16.3) needed); Comments (3), (4) (convention of ⋆₂); §0.3 (two
places); stale labels in §6.1; "run by ourselves once"; Costa pointer; reference 17; title of
Corollary E″; Comment (2) of Remark (xi) (factor two; non-null throughout the region); §8 row,
run line and timing for the twenty-third script; account of the check in Comment (4), §0.3,
§6.1, §7 items 9 and 10. README.md (20 replacements, now 1877 lines) and status.json (9
substitutions; open issue 8 rewritten; `updated`). After fix51: `consistency_check.py` ALL
CONSISTENCY CHECKS PASSED (23 scripts, 50 references, 53 arXiv identifiers); nine quotation
checks pass; 0 lines split; Appendices A–D identical to the audited text. These corrections
and additions are checked by the author only.

## 2026-12-28 15:06 UTC — thirty-fifth check launched (the changes since the copies of the thirty-fourth)

Copies frozen in `review_thirtyfive/frozen/` (solution.md 8052 lines, README.md 1877 lines,
status.json, the three scripts of Remark (xii) with the two new outputs, and the differences
against the copies which the thirty-fourth check saw). An independent agent is asked to
check: the two passages added to the proof of Proposition 21 (own re-derivation of the
formulas, own code), the scripts `verify_nh_kn.py` and `verify_nh_einstein.py` (run,
sabotage), the other corrections, the account of the thirty-fourth check against its report,
and the summaries (overclaims, stale statements, counts and times). About 30 minutes.

## 2026-12-28 15:36 UTC — thirty-fifth check received (0 fatal, 1 serious on wording, 11 minor, 7 cosmetic); a direct derivation of (W⁺) found while it ran

Report: `review_thirtyfive/REPORT_thirtyfifth_check.md` (work 15:06–15:33 UTC on the copies
frozen at 15:05 UTC; items 4 and 5 through two sub-checks). It did not break the two passages
added to the proof of Proposition 21 at 15:03 UTC (own sympy code on explicit metrics for
Ric(∂_v,∂_r) at r = 0, three sign variants fail; T_F components and the dichotomy for 𝔮 by
hand; comparison with eq. (10) of Kunduri–Lucietti and with (NH) on extreme Kerr–Newman); both
new scripts run as claimed, four sabotaged copies detected (a fifth had not finished).
SERIOUS (1, a strict-rubric call by its own account): README "In brief", preamble and one
later passage state Corollaries E″/E‴ without naming Aronszajn's theorem (named elsewhere in
the README and in status.json). MINOR (11): the residual condition of Proposition 21 (the
un-re-derived passage of Chruściel–Nguyen) stands in the proof but not in the statement — and
is removable; the (v,r) Einstein component is not among the constraints of
Lewandowski–Pawłowski; the remark "could count as serious" belongs to finding 5 of the
thirty-fourth check, not to finding 1; "found no gap" should be "did not break"; a stale
README passage on 𝔞; remnants in status.json; two places without the author-only caveat;
incomplete author-only lists; run time 97 s rather than "about one minute"; one-line
descriptions which credit Lemma 20 with what the proof of Proposition 21 shows. COSMETIC (7).

**While the check ran (own work, 15:20–15:34 UTC):** re-read the proofs of Proposition 19 and
of Proposition 21 looking for circular use of L_ζF = 0 (none found), and found that the
positivity needed for (W⁺) follows from the *conclusion* of Theorem 1 of Lewandowski–Pawłowski
directly, without (NH): 𝔴₀/X₀ is formed from μ₀, β₀ and ζ alone (𝔢² + 𝔟² = ½ μ₀^{ab}Ric(∂_a,∂_b)
at r = 0, which contains only μ₀, β₀); β₀ is −2 times the pull-back of the rotation one-form ω
of that paper (its eq. (2): Dℓ = ω ⊗ ℓ; g(∂_r, ∇_{∂_a}ξ) = −½β_a at r = 0); so 𝔴₀/X₀ has its
extreme Kerr–Newman value 1/(r₊² + a² cos²θ) ≥ 1/(r₊² + a²) > 0, up to the axis; and
W = r² X (𝔴₀/X₀ + O(r)) uniformly on C_i ∖ 𝒜 (|β(ζ)| ≤ |β| √X). The thirty-fifth check proposes
the same in its finding 2 (it checked the algebra, not the normalisation of ω against the
source). A copy of `verify_nh_einstein.py` with one more line, (C8) w0/X0 = 1/Σ, was tested in
`scratch_final/fix52/` (True). Plan: fix52 = the nineteen findings + this derivation as a new
last paragraph of the proof of Proposition 21 + the extended script; then a thirty-sixth
check of the new paragraph and of the corrections.

## 2026-12-28 15:56 UTC — fix52 applied (15:53 UTC): the nineteen findings of the thirty-fifth check; second derivation of (W⁺); thirty-sixth check launched

Snapshots `scratch_final/fix52/*_before_fix52.*`; scripts `fix52_solution.py` (31 replacements;
solution.md now 8219 lines), `fix52_readme.py` (19; README.md now 1954 lines), `fix52_status.py`
(15 substitutions; `updated` 2026-12-28T15:53:40Z); time of application in `time_main.txt`.

* **New last paragraph of the proof of Proposition 21** ("A second derivation, from the
  conclusion of the first theorem alone"): (a) 𝔴₀/X₀ is formed from μ₀, β₀, ζ alone
  (𝔢² + 𝔟² = ½ μ₀^{ab} Ric(∂_a,∂_b) at r = 0; lines (A4), (B4) of the script); (b) the pull-back
  of the rotation one-form ω of Lewandowski–Pawłowski (their eq. (2), Dℓ = ω ⊗ ℓ; read in the
  saved text, with eq. (3) κ = ℓ^a ω_a) is −½ β₀, since g(∂_r, ∇_{∂_a}∂_v) = −½ β_a at r = 0;
  (c) Theorem 1 of that paper identifies μ₀ and ω with those of an extreme Kerr–Newman horizon
  (read as: a diffeomorphism of cross-sections); ζ goes to ±∂_φ if a ≠ 0 (non-constant
  curvature ⇒ the Killing fields are the multiples of ∂_φ), any rotation field if a = 0
  (β₀ = 0, 𝔢² + 𝔟² = 1/r₊²); so 𝔴₀/X₀ = 1/(r₊² + a² cos²θ) ≥ 1/(r₊² + a²); (d) uniform
  remainder: |W − r²𝔴₀| ≤ C′ r³ X₀, hence W ≥ r² X₀ (c₀ − C′r) > 0 off the axis for small r.
  The statement of Proposition 21 and of Corollary E‴ now say that Theorem 1 of
  Lewandowski–Pawłowski suffices for (W⁺); the sentence on the residual condition now says
  that only the first derivation (through (NH)) depends on the passage of Chruściel–Nguyen.
  Corollary E′ — and so the final statement — still uses (NH), as Theorem B does; said so in
  the README and in status.json.
* **Script:** `solution/verify_nh_einstein.py` extended by three lines — (C8) 𝔴₀/X₀ = 1/Σ on the
  extreme Kerr–Newman horizon; (C9) g(ξ, ∂_r) = 1/n^r there (the relation r − r₊ = n^r r_GNC +
  O(r_GNC²), which stood only in the docstring: cosmetic finding 13); (C10) Gauss curvature of
  the cross-section (r₊²+a²)(r₊²−3a²cos²θ)/Σ³, not constant for a ≠ 0. Tested in
  `scratch_final/fix52/` first (all True), then installed and run in `solution/` at 15:44 UTC:
  21 labelled lines, all True, ALL CHECKS PASSED, 143 s (machine under load). A first attempt
  to run it with /usr/bin/time failed (no such program; the output file was empty for a
  minute) and was repeated with the shell's clock.
* **The nineteen findings:** (1, serious) README preamble, *In brief* and the later passage now
  name Aronszajn's theorem (secondary source); (2) see above; (3) constraints of
  Lewandowski–Pawłowski: components (v,v), (v,a), (a,b), with pointers to the sentence after
  their eq. (51) and to their Lemma 2 (both read in the saved text, lines 489–506); (4) the
  remark on a strict reading of the rubric removed from finding (1) of the account of the
  thirty-fourth check (three files); (5) "found no gap" → "reports that it could not break"
  for the thirty-fourth check; (6) README Limitations: corrected account of 𝔞; (7) status.json
  remnants (convention of Kunduri–Lucietti; label; two pointers between open issues); (8) §0.3
  and §6.1 now say which passages are later; (9) author-only lists; (10) run time; (11)
  one-line descriptions ("Lemma 20 and the proof of Proposition 21"), the account of the
  thirty-fourth check (script covers (i), (ii); seven cosmetic items listed; verify_inheritance.py
  among the things not examined; "respectively"); cosmetic 12–18.
* **Checks after fix52:** `consistency_check.py` ALL CONSISTENCY CHECKS PASSED (23 scripts, 50
  references, 53 arXiv identifiers); nine quotation checks pass; reflow check 0 lines split;
  Appendices A–D identical to the audited text.
* **Thirty-sixth check launched (15:56 UTC)** on copies frozen in `review_thirtysix/frozen/`
  (with the differences against the copies of the thirty-fifth): an independent agent is asked
  to break the new paragraph (own derivation of each step, own code for the Kerr–Newman value,
  the source read for eq. (2) and Theorem 1, the remainder estimate up to the axis) and to
  check the corrections and the account of the thirty-fifth check. Until it reports, the new
  paragraph, the three lines of the script and the corrections of 15:53 UTC are checked by the
  author only (said so in the three documents).

## 2026-12-28 16:46 UTC — thirty-sixth check received (0 fatal, 0 serious, 5 minor, 10 cosmetic); fix53 applied at 16:45 UTC

* **Thirty-sixth check** (`review_thirtysix/REPORT_thirtysixth_check.md`; independent agent, asked to break the
  second derivation of (W⁺) — the last paragraph of the proof of Proposition 21, added at 15:53 UTC — and to
  check the corrections of 15:53 UTC; work 15:56–16:23 UTC on copies frozen at 15:54 UTC). It did not break the
  paragraph: (a) with its own code `Ric(∂_a,∂_b) = Ric[μ₀]_ab − ½β₀_aβ₀_b + D_(aβ₀_b)` at r = 0, so that
  `𝔴₀/X₀ = K[μ₀] − ¾|β₀|² + div β₀ + β₀(ζ)²/X₀`; (b) the relation `ω|_C = −½β₀` confirmed against the source
  in three ways (eq. (24b); eq. (50) against eq. (9) of Kunduri–Lucietti; the explicit solution (143) against the
  one-form on the extreme Kerr–Newman horizon); (c) the solutions (143), (146) of Lewandowski–Pawłowski are the
  data of the extreme Kerr–Newman horizons; value `1/(r₊² + a²cos²θ)` and curvature confirmed with its own
  code; (d) the remainder estimate is uniform up to the axis. Weakest step by its account: (c), the dependence
  on a theorem whose proof and remaining hypotheses are unchecked. Its copy of `verify_nh_einstein.py`: 21
  lines True, identical output, 404 s on its machine.
* Its findings. Minor: (1) the second derivation did not say how the zero-magnetic-charge hypothesis of the
  theorem is met; (2) *first derivatives are bounded* does not give the bound on `φ̂` (second derivatives are
  needed); (3) *Theorem 1 suffices* was stated without saying that it rests on the paragraph of 15:53 UTC and on
  the reading (c); no clause in Proposition 21 on what Lemma 20 is conditional on; (4) one sentence of the
  headline of `status.json` stated Corollary E‴ without *given the cited results*; (5) short forms overstated
  what the thirty-fifth check had examined of the corrections of 15:03 UTC. Cosmetic (ten): expression of (a)
  not displayed / no script line for it; a reason in (c) not needed; pointers in (b); *added last* in
  `novelty`; *all seventeen corrected at 15:03* (one README passage only at 15:53); small inaccuracies in the
  account of the thirty-fifth check; where its serious finding is mentioned; its sub-checks; older wording on
  the thirty-third check and on the corrections of 14:05 UTC; *all nineteen* (the text of the thirty-fifth
  report numbers eighteen findings).
* **fix53** (`scratch_final/fix53/`; snapshots `*_before_fix53.*`; applied at 16:45 UTC):
  `fix53_solution.py` 30 replacements (solution.md 8219 → 8338 lines), `fix53_readme.py` 22 replacements and
  `rewrap_preamble.py` (README.md 1954 → 2033 lines), `fix53_status.py` 16 substitutions (`updated`
  2026-12-28T16:45:56Z). All fifteen findings corrected. In the second derivation: the explicit expression in
  (a); pointers to eqs. (24b), (25), (26) in (b); in (c) the magnetic charge (last sentence of the theorem;
  phase θ₀ of Φ₁, eqs. (147), (148) — re-read in the saved text; alternatively a constant duality rotation) and
  *a constant multiple of ∂_φ* in the place of the periodicity argument; in (d) derivatives up to the second
  order. Proposition 21, Corollary E‴ and §0.3 now say that *Theorem 1 suffices* rests on the second derivation.
  For finding 14 the wording *found no gap* for the thirty-third check was kept (its report says *I found no gap
  in Steps 0–6*), and `open_issues[8]` was aligned with it instead.
* **Script.** `solution/verify_nh_einstein.py` received two lines: (B5) `½ μ₀^{ab} Ric(∂_a,∂_b) = K[μ₀] −
  ¼|β₀|² + ½ div β₀` in the degenerate case (general coefficient functions), (C11) this expression equals
  `𝔢² + 𝔟²` on the extreme Kerr–Newman horizon. Test run in `scratch_final/fix53/` (16:26 UTC): exit 0, 214 s,
  23 lines True, the other 21 lines identical to the saved output. Installed and run in `solution/` at 16:33
  UTC: exit 0, 217 s, 23 labelled lines True, `ALL CHECKS PASSED`; `.out` replaced.
* **Two additions of my own, seen by no check.** (i) End of Comment (2) of Remark (xii): apart from the
  additional conclusion a₀ = 0, the proof of Theorem B uses the near-horizon theory at a degenerate component
  only through `F(0,·) > 0` for the coefficient of (DH) (remark (ii) after (S5); Lemma 7′; Appendix C, Step 2),
  and `F(0,·) = 𝔴₀/(X₀(∂r̂/∂r)²) ≥ c₀/(∂r̂/∂r)² > 0` by parts (a)–(c) of the second derivation; so these
  conclusions need only the conclusion of Theorem 1 of Lewandowski–Pawłowski, not the passage of
  Chruściel–Nguyen to (NH). Before writing it I re-read remark (ii) after (S5), Lemma 7′, the start of Appendix
  C, Steps 4–5 of the proof of Proposition 17 and, in the saved text of arXiv:1002.1737, the derivation of the
  form (2.23) (pp. 2–9: Gaussian null coordinates and changes of coordinates; no field equation). Recorded as
  a remark only; §1.3, Theorem B and the lists of conditions were not rewritten. (ii) A paragraph *Result in a
  few lines* at the top of README.md.
* Checks after fix53: `consistency_check.py` ALL CONSISTENCY CHECKS PASSED (23 scripts, 50 references, 53
  arXiv identifiers); the nine quotation checks pass; `reflow_long.py solution.md check`: 0 lines split;
  `audited_text_vs_live.sh`: Appendices A–D IDENTICAL, sections 1.1 to the remarks after Theorem B differ
  from the audited copy only in the two known hunks of the notation paragraph. Stale-statement grep: clean.
* The fix53 corrections, the two script lines and the two additions are checked by me only; a narrow
  thirty-seventh check of them is being launched on frozen copies.

## 2026-12-28 16:55 UTC — two checks running; the main open part looked at once more

* **Thirty-seventh check** launched at about 16:49 UTC on copies frozen at 16:48 UTC
  (`review_thirtyseven/frozen/`, with diffs against the copies of the thirty-sixth check): the fix53 changes —
  the corrected second derivation, the by-product on Theorem B, the lines (B5), (C11) of the script, the
  paragraph at the top of README.md, the account of the thirty-sixth check.
* **Thirty-eighth check** launched at about 16:53 UTC (`review_thirtyeight/`, same frozen copy): a fresh
  attempt to break Proposition 19 and Corollary E″ (Remark (xi)), which only the thirty-third check had
  examined as a whole — priorities: the global boundary argument of Steps 3–5, the unique continuation of
  Step 2 against the exact hypotheses of the quoted theorem, the duality phase of Step 1, hidden uses of the
  invariance of F, and a search for counterexamples. Reason: of the new results this proposition has the most
  delicate proof, and it carries Corollary E‴.
* **The main open part once more** (existence of the axial Killing field without analyticity). Two routes
  considered while the checks run; neither gives a result, and nothing was added to the write-up.
  (1) *Unique continuation with coefficients independent of the Killing time.* For wave operators whose
  coefficients do not depend on a time coordinate, unique continuation holds across every non-characteristic
  hypersurface when the time direction is timelike (results of Tataru type, recalled from memory, not looked
  up and not cited in the write-up). In the ergoregion the Killing direction K is spacelike, and the condition
  of those theorems becomes pseudoconvexity with respect to the null covectors which annihilate K — the
  condition of Ionescu–Klainerman, which was found earlier to fail at the ergosurface from outside
  (zero-energy null geodesics tangent to the ergosurface enter the ergoregion). So this is the obstruction
  already recorded, not a new route.
  (2) *From the horizon outwards.* For a non-degenerate rotating component the local theorems (vacuum:
  Alexakis–Ionescu–Klainerman; a version for Einstein–Maxwell is attributed to Yu — neither re-read now) give
  the Killing field in a neighbourhood of the bifurcation sphere, hence, moving it with the flow of K, in a
  collar of the component inside D; where K is timelike the fields are analytic, and a Killing field given
  near the ergoset would extend through that region by Nomizu's theorem, if the region {g(K,K) < 0} of D is
  simply connected and its intersection with the neighbourhood is connected (for two rotating components
  this intersection has two pieces, and the two extensions would have to be compared). What is missing is the
  part of the ergoregion outside the collar, whose width the local theorems do not control. A corollary of the
  form *an axial Killing field near the ergoset suffices* could be written under those topological conditions;
  it was not added: it would be one more reduction of the kind of Corollaries B′–E‴, with conditions on the
  topology of the region where K is timelike which are not known to hold, and there is no time left to have
  it checked independently.

## 2026-12-28 17:41 UTC — three checks received; Proposition 21′ (W⁺ without near-horizon uniqueness theorems); fix54 at 17:34, fix55 at 17:40 UTC

* **Thirty-seventh check** (`review_thirtyseven/REPORT_thirtyseventh_check.md`; work 16:49–17:08 UTC on the
  copies frozen at 16:48): FATAL 0 / SERIOUS 1 / MINOR 2 / COSMETIC 5. It did not break the by-product on
  Theorem B or the corrected second derivation (own code for the tensorial formula of Ric(∂_a, ∂_b), its
  half-trace and Ric(∂_v, ∂_r); every use of (NH), (S5), (DH), a₀ and Lemma 7 in the proof of Theorem B
  located and read). Serious finding (strict reading of its rubric, no theorem affected): the paragraph
  *Result in a few lines* at the top of README.md did not name the standing hypotheses (asymptotically flat,
  I⁺-regular, Maxwell field invariant under the stationary Killing field). Minor: the by-product said that
  (DH) is obtained without field equations although the source chooses the coordinates on the cross-section
  through the near-horizon uniqueness theorems; the account of the thirty-sixth check omitted four items.
* **Thirty-eighth check** (`review_thirtyeight/REPORT_thirtyeighth_check.md`; 16:53–17:17 UTC, same frozen
  copy): FATAL 0 / SERIOUS 0 / MINOR 1 / COSMETIC 6. A fresh attempt to break Proposition 19 and Corollary E″;
  it did not succeed. Verdicts: Steps 3–5 hold (claim of Step 4 re-derived), Step 2 holds (mode equation
  derived; one scalar elliptic operator on a ball of a local quotient), Step 1 holds; no hidden assumption; no
  counterexample. Minor: in Step 2 the chart should be the restriction of a larger one, so that the
  coefficients are smooth up to the boundary and the operator is uniformly elliptic.
* **A new result, found at about 17:00 UTC while re-reading the near-horizon equations for the by-product:
  Proposition 21′.** On the cross-section of a degenerate component, in coordinates (y, φ) with
  μ₀ = dy²/B + B dφ², B = X₀, β₀ = −(Γ′/Γ) dy + β_φ dφ, the components (a, b) of the Einstein equations at
  r = 0 and the Maxwell equation 𝔈 = 0 (with 𝔢, 𝔟 invariant by Lemma 20 (iv)) reduce to ordinary differential
  equations: β_φ = 𝔨B/Γ, 2ΓΓ″ − Γ′² = 𝔨², Γ‴ = 0, 𝔢² + 𝔟² = c_𝔮/Γ², Γ𝔴₀/X₀ = −½(ΓB)″, (ΓB)‴ = 0; so
  ΓB = 𝔲 y (y₂ − y) with a constant 𝔲 > 0 and 𝔴₀/X₀ = 𝔲/Γ ≥ 𝔲/sup Γ > 0. This is the positivity behind
  Hypothesis (W⁺), obtained by a direct computation: no near-horizon uniqueness theorem (Lewandowski–Pawłowski,
  Kunduri–Lucietti classification, Chruściel–Nguyen passage) and nothing about the transversal component 𝔞
  of the Maxwell field is used. The computation is known in substance (A = A₀Γ, A₀ < 0 in Kunduri–Lucietti
  arXiv:0812.1576 §4); what is added is its use with Lemma 20. Consequences recorded in the write-up:
  Proposition 21 is conditional only on what Lemma 20 is conditional on; and (by-product, as a remark only)
  the conclusions of Theorem B other than a₀ = 0 need no near-horizon uniqueness theorem. New script
  `solution/verify_nh_positivity.py` (the twenty-fourth; 10 labelled lines, all True; run in solution/ at
  17:34 UTC, exit 0, about 3 s).
* **Thirty-ninth check** (`review_thirtynine/REPORT_thirtyninth_check.md`; 17:09 to about 17:23 UTC on the
  draft of the proposition and of the script, before insertion): FATAL 0 / SERIOUS 0 / MINOR 3 / COSMETIC 4.
  It did not break Proposition 21′: every formula re-derived twice independently of the script (by hand and
  with its own code written before it opened the script, with general higher-order coefficients), the global
  arguments read, Comment (a) verified directly from the Kerr–Newman metric, an end-to-end test on two explicit
  local families. Minor: the conditional clause was incomplete (the polar description of a rotationally
  invariant metric is used for every degenerate component); Comment (b) inexact about Kunduri–Lucietti in two
  details; Comment (b) did not name the (v, r) equation. Cosmetic: script head; a shorter last step (adopted);
  freedom in Γ; the letter b (renamed β_φ).
* **fix54 applied at 17:34 UTC** (`scratch_final/fix54/`; snapshots `*_before_fix54.*`): solution.md 32
  replacements (now with Proposition 21′, the reworded by-product, eight edits in Remark (xi) for the
  thirty-eighth check, the accounts of the three checks, the row of the new script in §8), README.md 31
  (top paragraph corrected as the thirty-seventh check required; accounts; Proposition 21′), status.json 18
  substitutions (the interim note of 17:24 UTC removed again).
* **fix55 applied at 17:40 UTC** (`scratch_final/fix55/`): Comment (d) on Proposition 21′ — a proof of the
  description of a rotationally invariant metric on the sphere in polar coordinates, which Lemma 20 (iv) and
  Proposition 21′ use and which had been listed as *not looked up* (shortest geodesic between the two fixed
  points, moved by the rotations; orthogonality by the conserved quantity μ₀(γ′, ζ); injectivity by the
  distance from the fixed point and by the effectiveness of the action on D, through the coordinates of Step
  3 of the proof of Proposition 17; surjectivity by open-and-closed); and the places of README.md which still
  said that Remark (xi) had been examined by one check. solution.md 6 replacements, README.md 7, status.json 2.
* After both: `consistency_check.py` ALL CONSISTENCY CHECKS PASSED (24 scripts, 50 references, 53 arXiv
  identifiers; 8684 / 2178 lines); the nine quotation checks pass; `reflow_long.py` 0 lines split;
  `audited_text_vs_live.sh`: Appendices A–D identical, the two known hunks in the notation paragraph only.
* **Fortieth check** launched at about 17:41 UTC (`review_forty/`, copies frozen at 17:40): asked to break
  what was changed at 17:34 and 17:40 — Comment (d) first, then Proposition 21′ as inserted against the draft,
  the reworded by-product, the edits in Remark (xi), the top paragraph of README.md, the accounts of the three
  checks against the reports, and consistency.
* Checked by the author only at this moment: everything changed at 17:34 and 17:40 UTC, except that the
  thirty-ninth check saw the draft of Proposition 21′ and of its script.

## 2026-12-28 18:10 UTC — fortieth check received (0 fatal, 0 serious, 10 minor, 14 cosmetic); fix56 applied at 18:09 UTC

* **Fortieth check** (`review_forty/REPORT_fortieth_check.md`; work 17:41 to about 18:02 UTC on the copies
  frozen at 17:40; tasks A–C by the check itself, D–G through three sub-checks): FATAL 0 / SERIOUS 0 /
  MINOR 10 / COSMETIC 14. It could not break Comment (d) on Proposition 21′ (every step by hand),
  Proposition 21′ as inserted (rewritten last step verified with its own code; Comment (b) agrees with the
  saved Kunduri–Lucietti text), or the edits in Remark (xi); the top paragraph of README.md is accurate when
  read alone.
* Its weightiest finding (minor 1, in its words borderline serious on a strict reading): the sentence of the
  by-product that with Proposition 21′ the conclusions of Theorem B other than a₀ = 0 use *none* of the
  near-horizon uniqueness theorems rests on the assertion that the form (DH) of Chruściel–Nguyen holds in
  arbitrary coordinates of the cross-section adapted to the rotations, which nobody has verified in full (the
  check read the source's argument for (2.17), which supports it, not (2.18)–(2.23)); and it says nothing on
  whether the proofs of the cited (S1), (S2), (S4), (S6) use near-horizon theory. **Correction to the log
  entry of 17:41 UTC:** where that entry says that the conclusions of Theorem B other than a₀ = 0 *need no
  near-horizon uniqueness theorem*, read: with this proviso, and as a remark only. The proviso now stands in
  solution.md (by-product paragraph), README.md and status.json. Proposition 21′ itself (the positivity behind
  (W⁺), and with it Proposition 21 without the cited near-horizon results) is not affected.
* Other minor findings: the statement of Corollary E‴ and one README summary did not say that the conclusions
  of Corollary E′ still rest on the results cited for (NH); *no longer rests on a theorem whose proof we have
  not checked* claimed too much (Proposition 21′ remains conditional on what Lemma 20 is conditional on;
  Comment (d) uses Poincaré–Hopf, not looked up); the novelty field of status.json still attributed
  A = A₀Γ, A₀ < 0 to the earlier paper; omissions in the accounts of the thirty-seventh and thirty-ninth
  checks; the standard facts used in Comment (d) were not in the list of facts not looked up; lists which did
  not name the 17:40 material as author-only.
* **fix56 applied at 18:09 UTC** (`scratch_final/fix56/`; snapshots `*_before_fix56.*`): solution.md 31
  replacements, README.md 24, status.json 14 substitutions; all twenty-four findings corrected (for finding 13
  the sentence on the converse was moved and the proposed justification was not added). Afterwards:
  `consistency_check.py` ALL CONSISTENCY CHECKS PASSED (8797 / 2242 lines), the nine quotation checks pass,
  `reflow_long.py` 0 lines split, `audited_text_vs_live.sh`: Appendices A–D identical, the two known hunks
  only; no placeholders; no double-quoted strings in Remarks (xi), (xii).
* Checked by the author only at this moment: the corrections of 18:09 UTC and the account of the fortieth
  check (and, as before, the corrections of 12:48, of 14:05 — seen by sub-checks of the thirty-fourth — and
  those of 15:03 UTC which the thirty-fifth report does not name).

## 2026-12-28 18:15 UTC — fix57 (18:11 UTC); forty-first check launched; the main open part looked at once more

* **Own reading of the source for the proviso.** After the fortieth check's first finding I read the saved text
  of Chruściel–Nguyen (arXiv:1002.1737) from (2.1) to Proposition 2.2 again (`sources/1002.1737/paper_clean.txt`,
  lines 62–130 and 296–446) with the question whether the form (DH) needs the Boyer–Lindquist coordinates of
  the near-horizon geometry. As far as I can see it does not: the rewriting (2.2)–(2.4), the smoothness of
  α through their Proposition 2.1, (2.17), (2.18) and the change of the radial coordinate (2.19)–(2.22) use
  that (θ̃, φ) are spherical coordinates of the cross-section with the axial field equal to ∂_φ and the poles
  at its zeros; the Boyer–Lindquist choice is announced before (2.2) and used in their Section 3. This is a
  reading, not a re-derivation, and no check has verified it in full. **fix57 at 18:11 UTC**
  (`scratch_final/fix57/`): one sentence saying this was added to the proviso in solution.md, with matching
  words in README.md and status.json. Checks afterwards: consistency check passed, 0 lines split, Appendices
  A–D identical.
* **Forty-first check** launched at about 18:14 UTC (`review_fortyone/`, copies frozen at 18:13 UTC, with
  diffs against the copies of 17:40 UTC): were the twenty-four findings of the fortieth check corrected
  correctly; the account of the fortieth check against its report; the sentence of 18:11 UTC against the
  source; consistency. Asked to work without sub-checks, 20 minutes.
* **The main open part once more** (axial Killing field without analyticity). While the check runs I redid
  the computation behind the obstruction recorded earlier, to make sure of the direction. For a Killing field
  K and h := g(K, K): ∇h = −2 ∇_K K and K(h) = 0, hence ∇²h(K, K) = ½ |∇h|². For tensor fields invariant
  under K the relevant bicharacteristics are the null vectors orthogonal to K; where K is timelike there are
  none, and at the ergosurface {h = 0} the only one is K itself, which is tangent to the surface. So where
  the ergosurface is timelike, h is pseudoconvex in the conditional sense in the direction from the
  ergoregion {h > 0} towards the region {h < 0} where K is timelike — unique continuation is available
  outwards — and the condition fails with the opposite sign in the direction which would be needed: a
  Killing field known where K is timelike (by analyticity and Nomizu's theorem, starting from the collar of a
  non-degenerate rotating component, near its poles) cannot be continued into the ergoregion by this method.
  Passing to the quotient by the flow of K inside the ergoregion gives a Lorentzian three-manifold in which
  the directions transverse to the meridional surfaces are timelike; a domain-of-dependence argument would
  need data on a whole meridional surface, which is what is unknown. Nothing new comes out of this; it is
  the obstruction already recorded, and nothing was added to the write-up.

## 2026-12-28 18:34 UTC — forty-first check received (0 fatal, 0 serious, 3 minor, 1 cosmetic); fix58 applied at 18:34 UTC

* **Forty-first check** (`review_fortyone/REPORT_fortyfirst_check.md`; work 18:14–18:29 UTC on the copies
  frozen at 18:13, without sub-checks): FATAL 0 / SERIOUS 0 / MINOR 3 / COSMETIC 1. All twenty-four findings of
  the fortieth check are corrected in the three documents; no new mathematical error, no broken sentence; the
  new statement of Corollary E‴ is sound and says correctly what is conditional on the results cited for (NH)
  (it checked that neither the proof of Proposition 19 nor part (d) of the second derivation uses (DH), (NH) or
  (S5) other than through (W⁺)); Comment (d) with the added clause and the rewritten chart sentence of Step 2
  are correct. It read the saved text of Chruściel–Nguyen and confirms the reading recorded at 18:11 UTC:
  between (2.2) and (2.23) neither the Boyer–Lindquist choice nor a near-horizon uniqueness theorem is used
  (they occur only between (2.1) and (2.2)); it did not re-derive (2.9)–(2.16) or the smoothness argument for
  (2.21).
* Its findings: the proviso must name spherical coordinates which are regular at the poles (not *merely
  adapted to the rotations*), contradicted itself on whether the passage had been gone through, and gave its
  range differently in the three documents; the sentence of 18:11 UTC was in no author-only list; the README
  account of the fortieth check was inexact about what that check did not examine; five places still called
  the corrections made in response to the thirty-eighth check author-only.
* **fix58 applied at 18:34 UTC** (`scratch_final/fix58/`; snapshots `*_before_fix58.*`): solution.md 10
  replacements, README.md 15, status.json 7 substitutions; all four findings corrected with the wording the
  report proposes, and the account of the forty-first check added to the three documents. Afterwards:
  `consistency_check.py` ALL CONSISTENCY CHECKS PASSED (24 scripts, 50 references, 53 arXiv identifiers;
  8844 / 2284 lines), the nine quotation checks pass, `reflow_long.py` 0 lines split,
  `audited_text_vs_live.sh`: Appendices A–D identical, the two known hunks in the notation paragraph only; no
  placeholders; no double-quoted strings in Remarks (xi), (xii); status.json valid, `updated` 18:34:14Z.
* Checked by the author only at this moment: the corrections of 18:34 UTC and the account of the forty-first
  check (and, as before, the corrections of 12:48, of 14:05 — seen by sub-checks of the thirty-fourth — and
  those of 15:03 UTC which the thirty-fifth report does not name). I stop the cycle of checks here: each of the
  last three found no error in the mathematics, and the remaining corrections are rewordings taken from the
  reports.

## 2026-12-28 19:02 UTC — last re-run of all twenty-four scripts (18:35–18:59 UTC): all exit 0, outputs reproduced; fix59 at 19:01 UTC

* **Last re-run of the scripts.** Private copy of the 26 `.py` files of `solution/` (24 scripts and the two
  modules `dk_core.py`, `cdk_core.py`) in `scratch_final/final_rerun3/`, taken at 18:35 UTC, after the last
  change to any script (`verify_nh_positivity.py`, installed 17:34 UTC); driver `driver.sh` there (six scripts
  at a time). Start 18:35:33Z, end 18:58:39Z. Every script ended with **exit code 0** and **empty error
  output**; times in seconds (machine shared and loaded, load average 35–55): charged_poles 2, area_function 3,
  barrier 3, identity 8, inheritance 9, appendix_d 21, gnc 20, killing_gluing 5, iwp 22, kn_axis 30,
  maxwell_invariance 13, double_kerr 84, mp 6, killing_extension 127, nh_maxwell 6, nh_positivity 2, kn 135,
  weak_rigidity_example 12, reduction 20, nh_kn 98, weyl 41, nh_einstein 215, charged_double_kerr 764,
  scan_charged_double_kerr 1386 (`driver_log.txt`).
* **Comparison with the saved outputs** (`solution/<name>.out`), printed running times masked: **24 of 24
  identical**; byte for byte 19 are identical and 5 differ, in printed running times only. After the run the 26
  private copies were compared with the files in `solution/` again: identical.
* **fix59 at 19:01 UTC** (`scratch_final/fix59/fix59.py`; snapshots `*_before_fix59.*` there): one sentence on
  this run at the end of §8 of solution.md and after the list of commands in README.md; the two paragraphs which
  say what is checked by the author only now name these sentences and the time 19:01 UTC; status.json: one
  sentence at the end of `verified`, `updated` 19:01:58Z. Nothing else was changed. Afterwards:
  `consistency_check.py` ALL CONSISTENCY CHECKS PASSED (24 scripts, 50 references, 53 arXiv identifiers; 8850 /
  2290 lines); `reflow_long.py` on solution.md 0 lines split; `audited_text_vs_live.sh`: Appendices A–D
  identical, the two known hunks in the notation paragraph only.
* **The main open part, one more look** (axial Killing field without analyticity) while the last script ran;
  nothing came out of it and nothing was added to the write-up. For fields invariant under K, wave-type
  equations reduce on the space of orbits of K to equations whose principal part is the inverse metric
  restricted to the covectors annihilating K: positive definite where K is timelike, of signature (−,+,+) in
  the ergoregion, (0,+,+) on the ergosurface with the degenerate direction K♭ tangential — a change of type of
  Tricomi kind where the ergosurface is timelike (dh spacelike, h = g(K,K)). But in the hyperbolic region the
  time direction of the reduced equation is the direction around the hole, and the ergosurface is a timelike
  boundary for it: data from the elliptic side do not determine the solution there, except when the
  coefficients do not depend on that direction — then each Fourier mode satisfies an elliptic equation on both
  sides, which is exactly the mechanism of Step 2 of Proposition 19 and needs the axial Killing field to be
  given. So this is the obstruction recorded before (16:55, 18:15 UTC) in another form, not a new route.

## 2026-12-28 19:10 UTC — own re-reading of the proof of Proposition 19 (the most delicate of the new proofs): no gap found

* With the documents final, I went through the proof of Proposition 19 once more myself, line by line, as an
  adversarial reader (Steps 0–6, lines 4617–4902 of solution.md, and the sub-steps (a), (d)–(h) of Step 6 of the
  proof of Proposition 17, on which Step 5 leans). What I re-derived by hand: fact (1) of Step 1 (a null or
  vanishing field at a point of a non-expanding horizon has vanishing pull-backs of F and ⋆F to the
  cross-section: T_F(n, n) = 0 gives i_n F ∝ n♭, and for F = k♭ ∧ w♭ this forces k ∝ n); the character
  argument and the averaging which force k = 0; the properties of the Fourier modes F_m and the reduction, in
  a flow-box chart of the Killing field K + c(p)ζ, to an elliptic system with scalar principal part g^{ij}∂_i∂_j
  (the terms with ∂_τ become terms of lower order); the open-and-closed argument of Step 2; the identities
  dA = −i_K dζ♭, dX = −i_ζ dζ♭ and d(A/X)(u) = −γ(u) W/X² of Step 4 (i) and the dimension count for l(q)^⊥; the
  closedness of σ̂ = (X K♭ − A ζ♭)/W (σ̂(K) = −1, σ̂(ζ) = 0, and (19.1) on the orthogonal plane); the claim of
  Step 4 (iii) (the function W/(Xμ) is constant along the a-lines inside G and vanishes on ℬ, so the a-lines do
  not leave G); and, for Step 5, that each property of the sets Ω₀ and Λ which (d)–(h) of Step 6 use holds for
  the present sets (l₀ null, future-directed and orthogonal to K and ζ on Ω₀; invariance under both flows and
  under the reflection; K null on Λ ∩ 𝒜; compactness of Λ ∩ Σ; local invariance under the flow of V from the
  claim of Step 4 in place of the paragraph on the trace of S_s). I found no gap and no statement to change.
  This is a reading by the author, after the two independent checks (thirty-third, thirty-eighth) which had
  examined the proposition; it adds no independent evidence, and nothing was changed in the documents.
* The use of Aronszajn's theorem in Step 2 is the classical form for systems of differential inequalities with a
  common elliptic operator of second order (smooth coefficients, uniformly elliptic on a ball, vanishing on an
  open subset); its statement is still taken from the secondary source (reference 49), as the documents say.

## 2026-12-28 19:13 UTC — state of the deliverables near the end of the run

* **Claim type:** partial result. No rotating equilibrium of N ≥ 2 black holes with a charged component exists
  in three classes of asymptotically flat, I⁺-regular stationary electrovacuum spacetimes with L_K F = 0:
  (1) stationary–axisymmetric with a regular axis and invariant Maxwell field (Theorem B: Majumdar–Papapetrou);
  (2) analytic near the horizon and the ergoset (Corollaries C, C′: no component rotates); (3) smooth, with an
  axial Killing field of the metric given on the domain of outer communications only (Corollaries E′, E‴:
  Majumdar–Papapetrou; in E‴ nothing is assumed on the Maxwell field under that Killing field). Everything is
  conditional on the cited theorems listed in solution.md §1.3 and in the statements. **Open:** smooth
  non-analytic spacetimes for which no axial Killing field is given (rigidity without analyticity).
* **Files:** `solution/solution.md` (8850 lines), `README.md` (2290 lines), `status.json`, this log;
  `solution/` holds 24 scripts, the two modules `dk_core.py` and `cdk_core.py`, and 24 saved outputs. Last
  change of solution.md and README.md: 19:01 UTC (fix59, the sentences on the last re-run). Last change of a
  script: 17:34 UTC. All 24 scripts were re-run after that (18:35–18:59 UTC): exit code 0, outputs reproduced.
* **Checks after the last change:** `consistency_check.py` passed; nine quotation checks passed;
  `reflow_long.py` on solution.md: 0 lines split; Appendices A–D identical to the audited text, the two known
  hunks in the notation paragraph only; no placeholders in the three documents; status.json valid (six fields,
  nine open issues); search for credential-like strings outside `sources/`: no hit; /workspace is 116 MB.
* **Checked by the author only** (as the documents say): the sentences on the last re-run (19:01 UTC); the
  corrections of 18:34 UTC made in response to the forty-first check and the account of that check; the
  corrections of 12:48 UTC, those of 14:05 UTC (seen by sub-checks of the thirty-fourth check), those of 15:03
  UTC which the report of the thirty-fifth check does not name; nine small passages which the thirtieth check
  read; the docstring of `verify_area_function.py`. No human has checked any part of this work.
* **Not done / ideas left unexamined** (none of them claimed anywhere): (a) the main open part; (b) whether a
  rotating non-degenerate component could replace the charge condition of Proposition 19 — a possible route:
  by Lemma 20 (iii) the modes F_m with m ≠ 0 vanish at the points of such a component; transport equations
  along the generators should give vanishing to infinite order there (the factors i m Ω_i + n κ_i do not
  vanish); in the Kruskal-type extension of Proposition 16 the mode would then extend by zero across the
  bifurcate horizon, and a unique continuation theorem across bifurcate horizons (of Ionescu–Klainerman type,
  not opened for this purpose) would give F_m = 0 in a collar, after which Step 2 of Proposition 19 applies.
  This is a sketch which I have not worked out or checked; the problem assumes a charged component, so it is
  not needed for the question as posed; (c) a corollary of the form *an axial Killing field near the horizon
  and the ergoset suffices* (16:55 UTC entry), which needs topological conditions on the region where K is
  timelike.
* Correction to the entry above, appended 19:14 UTC: the nine small passages in the list of what is
  checked by the author only are those *which the thirtieth check read without naming them in its report*
  (wording of README.md and status.json).

## 2026-12-28 19:17 UTC — a by-hand cross-check of Comment (a) on Proposition 21′ (extreme Kerr–Newman)

* Independent of the scripts: for Kerr–Newman in Boyer–Lindquist coordinates the area function is
  W = Δ sin²θ, with Δ = (r_BL − r₊)² in the extreme case. In ingoing Kerr coordinates the null vector ∂_r has
  g(ξ, ∂_r) = 1 − Ω_H a sin²θ = (r₊² + a² cos²θ)/(r₊² + a²) = Γ/(r₊² + a²) on the horizon (ξ = ∂_v + Ω_H ∂_φ,
  Ω_H = a/(r₊² + a²)); the transversal null vector of the Gaussian null coordinates differs from a multiple of
  ∂_r by a vector tangent to the horizon, to which ξ is orthogonal, so the normalisation g(ξ, ∂_r^{GNC}) = 1
  gives dr_BL/dr_GNC = (r₊² + a²)/Γ at the horizon. Hence W = r_GNC² (r₊² + a²)² sin²θ/Γ² + O(r_GNC³), and with
  X₀ = (r₊² + a²)² sin²θ/Γ this is 𝔴₀/X₀ = 1/Γ, that is, 𝔲 = 1 with Γ = r₊² + a² cos²θ — the values stated in
  Comment (a) (and the positivity which Proposition 21′ asserts). The formula
  𝔴₀/X₀ = 𝔎 − ¾|β₀|² + div β₀ + β₀(ζ)²/X₀ also agrees with the trace of (21.1) and the (v, r) equation in the
  form φ̂₁ = ½|β₀|² − ½ div β₀ − (𝔢² + 𝔟²) (the equation for the coefficient of r² dv² in near-horizon geometries).
  Author's check only; nothing changed in the documents.

## 2026-12-28 19:18 UTC — an observation on condition (a) of Proposition 19 (log only; not in the documents, not checked independently)

* While waiting I looked at item (b) of the list above from another side. At a rotating component H_i the
  Maxwell field is invariant under ζ at the points of the horizon (Lemma 20 (iii)). If F is non-null at some
  point x of such a component — by fact (1) of Step 1 and its converse this means 𝔢 + i𝔟 ≠ 0 at the
  corresponding point of the cross-section —, then the connected component 𝒩₁ of the non-null set which
  contains x is invariant under the rotations, ψ_θ^*𝓕 = e^{ikθ}𝓕 on it (facts (2), (3) of Step 1), and at x
  itself ψ_θ^*𝓕 = 𝓕, because L_ζF vanishes along the orbit of x; so k = 0, and Steps 2–6 of the proof of
  Proposition 19 run with 𝔖₀ := (𝒩₁ ∩ 𝒱_i ∩ D) ∖ 𝒜. So condition (a) of Proposition 19 (a charged component)
  could be replaced by: *𝔢 + i𝔟 does not vanish identically on some rotating component*. If 𝔢 + i𝔟 ≡ 0 on a
  rotating non-degenerate component, then F vanishes at all points of that component (𝔈 = 0, and
  ∂_v 𝔞 + κ_i 𝔞 = 0 with 𝔞 bounded gives 𝔞 = 0), and only then would the unique continuation from the horizon
  of item (b) be needed. For the problem as posed nothing is gained — it assumes a charged component, so (a)
  holds —, and at this hour the observation cannot be checked independently; it is therefore recorded here
  only and not added to the write-up.

## 2026-12-28 19:40 UTC — the computation of Proposition 21′ redone by hand (author's check; nothing changed)

* While waiting for the end of the run I redid by hand, without the script, every step of the proof of
  Proposition 21′ from (21.1), 𝔈 = 0 and the formula for 𝔴₀/X₀. With μ₀ = dy²/B + B dφ²: Christoffel symbols
  Γ^φ_{yφ} = B′/(2B), Γ^y_{φφ} = −BB′/2, Γ^y_{yy} = −B′/(2B); Gauss curvature −B″/2; D_(y β_φ) = ½(β_φ′ − B′β_φ/B),
  D_y β_y = β_y′ + B′β_y/(2B), D_φ β_φ = ½BB′β_y; div β₀ = (Bβ_y)′; ⋆w = (w_φ/B) dy − B w_y dφ.
  (y, φ): β_φ′ = β_φ(β_y + B′/B), so β_φ = 𝔨B/Γ. B·(y, y) − (φ, φ)/B: −½Bβ_y² + Bβ_y′ + ½β_φ²/B = 0, that is
  2ΓΓ″ − Γ′² = 𝔨², whose derivative is 2ΓΓ‴ = 0. 𝔈 = 0: 𝔢′ = 𝔢β_y − 𝔟β_φ/B, 𝔟′ = 𝔟β_y + 𝔢β_φ/B, so
  (𝔢² + 𝔟²)′ = 2β_y(𝔢² + 𝔟²) and Γ²(𝔢² + 𝔟²) is constant. (φ, φ)/B: Γ²B″ + ΓΓ′B′ + 𝔨²B = −2c_𝔮; its derivative
  with 𝔨² inserted: Γ(ΓB‴ + 3Γ′B″ + 3Γ″B′) = 0, so (ΓB)‴ = Γ‴B = 0. Quotient:
  𝔴₀/X₀ = −B″/2 − ¾Bβ_y² + ¼β_φ²/B + B′β_y + Bβ_y′ = −(ΓB″ + 2Γ′B′ + Γ″B)/(2Γ) = −(ΓB)″/(2Γ). All as in the text.
* Also redone by hand (19:40 UTC): the mode argument of Lemma 20 (iv). 𝔈 = 0 is equivalent to
  (1 + i⋆)(d𝔮 − 𝔮β₀) = 0 (apply ⋆, with ⋆² = −1 on one-forms, and combine); in the coordinates (y, φ) this is the
  single equation 𝔮_y − 𝔮β_y + (i/B)(𝔮_φ − 𝔮β_φ) = 0; for a mode q_m(y) e^{imφ} it gives
  |q_m| = C Γ⁻¹ exp(m ∫ dy/B), and ∫ dy/B = ∫ ds/X₀^{1/2} tends to −∞ at one fixed point and to +∞ at the other
  (X₀ ≈ s² there), so a bounded mode with m ≠ 0 vanishes. As in the text.

## 2026-12-28 20:37 UTC — final state (end of the run)

* Final pass at 20:37 UTC: `consistency_check.py` ALL CONSISTENCY CHECKS PASSED (24 scripts, 50 references,
  53 arXiv identifiers; 8850 / 2290 lines); the nine quotation checks pass; `reflow_long.py` on solution.md:
  0 lines split; Appendices A–D identical to the audited text; no placeholders in the three documents. README.md
  and solution/solution.md are unchanged since 19:01 UTC, the scripts in `solution/` since 17:34 UTC (they are
  identical to the copies which were re-run at 18:35–18:59 UTC); `task.md` was never modified. After 19:01 UTC
  only this log received entries and status.json a new time stamp (19:13, 20:07 UTC and now).
* Result as delivered: **partial result** — no rotating equilibrium of N ≥ 2 black holes with a charged
  component in the three classes named in README.md (stationary–axisymmetric with a regular axis; analytic
  near the horizon and the ergoset; smooth with an axial Killing field of the metric on the domain of outer
  communications), conditional on the cited theorems; open: smooth non-analytic spacetimes without a given
  axial Killing field. Nothing was published, pushed or uploaded; all sources cited were opened; all checks were
  made by the author (an AI agent) and by AI agents started by it, none by a human.

## 2026-12-28 20:40 UTC — last adversarial test (Proposition 21′) and last look at the main open part (compact-horizon quotient)

* **Weakest step tested once more.** Of the newest results the one with the fewest independent looks is
  Proposition 21′. Test, independent of `verify_nh_positivity.py` and of the derivation in the text: *if* the
  structure which the proof derives is right — Γ a polynomial of degree at most two, ΓB = 𝔲 y (y₂ − y) —, then
  the (φ, φ) equation Γ²B″ + ΓΓ′B′ + 𝔨²B = −2c_𝔮 must close with a *constant* c_𝔮, for 𝔨² := 2ΓΓ″ − Γ′²; and
  on the extreme Kerr–Newman horizon the constants must come out as in Comment (a). Script
  `scratch_final/last_test/closure_test.py` (sympy; output `closure_test.out`, exit code 0, 2 s), six lines,
  all True: (T1) 𝔨² is the constant 4a₀a₂ − a₁² for Γ = a₀ + a₁y + a₂y²; (T2) the left-hand side of the (φ, φ)
  equation is constant in y; (T3) c_𝔮 = 𝔲(Γ(0) + y₂Γ′(0)/2); (T4) on extreme Kerr–Newman
  𝔨² = 4a²r₊²/(r₊² + a²)²; (T5) c_𝔮 = r₊² − a², the square of the charge; (T6) B = ΓB/Γ is g_φφ on the
  horizon, (r₊² + a²)² sin²θ/(r₊² + a² cos²θ). So the test did not break the proposition. (Scratch only: the
  script is not one of the twenty-four of `solution/` and is not referred to in the documents.)
* **The main open part, an approach not looked at before: the quotient by a time translation.** For a rotating
  component with angular velocity Ω_i, the flow of K by the time T = 2π/|Ω_i| maps each null generator of the
  component to itself; dividing a neighbourhood of the component by this isometry gives an electrovacuum
  spacetime in which the component becomes a *compact* null hypersurface with closed generators — the setting
  of the theorems on compact Cauchy horizons. On the side of the black hole (if the spacetime is given there)
  the quotient is globally hyperbolic near the horizon and those theorems give the Killing field; but this is
  precisely the construction of Friedrich–Rácz–Wald (reference opened earlier; used in Corollary B″), and it
  gives the field behind the horizon, not outside. On the side of the exterior the quotient is totally
  vicious (every point of D precedes its own image under a large multiple of the time translation, through
  the asymptotic region), so the compact horizon is not a Cauchy horizon for it, and what is known there is
  again only a continuation into a collar (results on the extension of Killing fields beyond compact Cauchy
  horizons, which I recall from the literature and did not open for this purpose; for bifurcate horizons the
  local theorems of Alexakis–Ionescu–Klainerman type). For degenerate components neither applies. So the
  approach leads back to known results near the horizon and does not reach the ergoregion away from it: the
  main open part stays open, and nothing was added to the write-up.
* README.md and solution/solution.md unchanged (last change 19:01 UTC); the result is unchanged.

## 2026-12-28 20:43 UTC — one more round: the passage from Proposition 21′ to (W⁺) re-derived; a perturbative look at the open part

* **Adversarial test of another step: from 𝔴₀/X₀ ≥ c₀ to Hypothesis (W⁺), uniformly up to the axis** (part (d) of
  the second derivation in the proof of Proposition 21, on which Proposition 21′ and with it Corollary E‴ rely).
  The danger there is the axis: 𝔴₀ and X₀ both vanish at the fixed points of the rotations, so the remainder
  must be small *relative to X₀*. I re-derived it without looking at the text and then compared. (1) The
  formula for W: with K = ∂_v − Ω_i ζ in the metric (17.1), g(K, ζ) = rβ(ζ) − Ω_i X and
  g(K, K) = rφ̂ − 2Ω_i rβ(ζ) + Ω_i² X, so W = g(K, ζ)² − g(K, K) X = r(−φ̂X + rβ(ζ)²): the terms with Ω_i cancel.
  (2) At a degenerate component φ̂ = rφ̂₁ with φ̂₁ smooth; since ζ = ζ^a(x)∂_a and the quadratic forms
  μ(r, ·) − μ(0, ·) are bounded by a multiple of r μ₀ on the compact cross-section, |X − X₀| ≤ C r X₀,
  |β(ζ)| ≤ C X₀^{1/2}, |β(ζ) − β₀(ζ)| ≤ C r X₀^{1/2}; hence |W − r²𝔴₀| ≤ C′ r³ X₀ with
  𝔴₀ = −φ̂₁(0, ·)X₀ + β₀(ζ)², and W ≥ r² X₀ (c₀ − C′r) > 0 off the axis for small r > 0, uniformly. This is,
  estimate for estimate, what lines 5339–5352 of solution.md say. The step holds; nothing changed.
* **The main open part, an approach not looked at before: perturbation theory around the Majumdar–Papapetrou
  solutions.** Question: is a rotating equilibrium excluded at least to first order around a
  Majumdar–Papapetrou solution, without any symmetry assumption? A first look says that first order is not
  enough. The Israel–Wilson–Perjés form of the metric with a complex harmonic function supplies candidate
  stationary perturbations: shifting a centre by a small imaginary vector i a adds to V = 1 + Σ m_j/|x − x_j|
  the imaginary dipole term i m a cos θ/ρ² near that centre, and solving ∇ × ω = ±2(V₀∇δ − δ∇V₀) for the
  one-centre case gives ω_φ = ∓ m² a sin²θ/ρ² + …, so that g_tφ = −|V|⁻² ω_φ → ± a sin²θ at the centre (computed
  by hand now) — the value of the Kerr–Newman metric with M = |Q| at r = M to first order in a, and extreme
  Kerr–Newman has M = |Q| + O(a²). So to first order a slowly rotating degenerate component looks regular, and
  an obstruction — which must exist in the axisymmetric case by Theorem B, and for the Israel–Wilson–Perjés
  metrics by the theorem of Chruściel–Reall–Tod quoted in §9 — can only appear at second order or through the
  conditions at the other centres (for several centres ω acquires monopole terms at the centres, which would
  have to be cancelled; not pursued). A second-order analysis with regularity at degenerate horizons, without
  axial symmetry, is far beyond the remaining minutes. This is a heuristic consideration, not checked by
  computer algebra or by anyone else; no claim is made, and nothing was added to the write-up.
* README.md and solution/solution.md unchanged (last change 19:01 UTC); result unchanged (partial result).

## 2026-12-28 20:44 UTC — a third round: the ellipticity behind Step 2 of Proposition 19 tested numerically; the Bogomolny-bound route to the open part

* **Adversarial test of another step.** Step 2 of the proof of Proposition 19 applies an *elliptic* unique
  continuation theorem; the ellipticity is the statement that the spatial block (g^{ij}) of the inverse metric
  in a flow-box chart of a Killing field is positive definite exactly when that field is timelike. If this
  failed, the step would fail. Test independent of `verify_inheritance.py` (which treats it symbolically):
  `scratch_final/last_test/spatial_block_test.py` (numpy; output `spatial_block_test.out`, exit code 0),
  200 000 random metrics of signature (−,+,+,+): in all 36 061 cases with ∂_τ timelike the block is positive
  definite, in all 163 834 cases with ∂_τ spacelike it has a negative eigenvalue; no violation. (This is also
  why the argument stops at the set where no combination K + cζ is timelike, and why Steps 3–5 are needed.)
  Scratch only; the documents are not changed.
* **The main open part, another route not looked at before: the Bogomolny bound.** For asymptotically flat
  initial data with black-hole boundaries the spinorial argument gives M ≥ |Q|, with equality only for fields
  which admit a supercovariantly constant spinor, hence of Israel–Wilson–Perjés form — and regular black holes
  of that form are Majumdar–Papapetrou (the theorem of Chruściel–Reall–Tod quoted in §9; the spinorial results
  are recalled from the literature and were not opened for this purpose). This route needs no axial symmetry
  and no analyticity. It would settle the question if an equilibrium of N ≥ 2 black holes had to saturate the
  bound. But nothing forces M = |Q|: the identity expresses M − |Q| as the squared norm of the supercovariant
  derivative of the spinor, which has no reason to vanish in a stationary configuration (a single
  Kerr–Newman black hole has M > |Q|), and a force-balance identity which would give saturation is known only
  in the static case, where it is the content of the static uniqueness theorems. So the route moves the
  difficulty to a statement — equilibrium of several components implies M = |Q| — which is as open as the
  problem itself. No progress; nothing added to the write-up.
* README.md and solution/solution.md unchanged (last change 19:01 UTC); result unchanged (partial result).

## 2026-12-28 20:44 UTC — a fourth round: fact (1) of Step 1 of Proposition 19 in a null frame; the horizon-inequality route

* **Adversarial test of another step.** Step 1 of the proof of Proposition 19 starts from fact (1): at a point
  of a horizon component at which F is null or zero, the pull-backs of F and ⋆F to the cross-section vanish —
  if this failed, the charged component would not yield a point at which F is non-null, and the proof would
  not start. Re-derived in a null frame (n tangent to the generator, ℓ the other null normal of the
  cross-section, g(n, ℓ) = 1, e₁, e₂ orthonormal and tangent to the cross-section): the condition i_n F ∝ n♭,
  which holds on the non-expanding horizon, says F(n, e₁) = 0 = F(n, e₂), so
  F = a n♭ ∧ ℓ♭ + b e₁♭ ∧ e₂♭ + n♭ ∧ (c₁ e₁♭ + c₂ e₂♭); the pull-back of F to the cross-section is b e₁♭ ∧ e₂♭, that
  of ⋆F is ±a e₁♭ ∧ e₂♭, and the two invariants are F_{μν}F^{μν} = 2(b² − a²) and F_{μν}(⋆F)^{μν} = ∓4ab (the last
  term of F does not contribute: n♭ ∧ e_i♭ is null and orthogonal to the other two terms). So F is null or
  zero exactly when a = b = 0, that is, exactly when both pull-backs vanish: fact (1) and its converse hold.
  (By hand; the same algebra is in `verify_maxwell_invariance.py` for Lemma 11.)
* **The main open part, another route not looked at before: inequalities at the horizon.** Without any
  symmetry of the exterior, the data on a rotating component are axially symmetric (Lemma 15), an angular
  momentum of the component is defined from them, and inequalities between area, angular momentum and charge
  are known for axially symmetric stable marginally trapped surfaces in spacetimes which need not be
  axisymmetric (recalled from the literature, not opened for this purpose). In vacuum such an inequality was
  the tool which excluded the two-black-hole equilibrium inside the explicit double-Kerr family. But there
  the contradiction comes from comparing the inequality with the explicit solution, which exists only in the
  axisymmetric class (inverse scattering); without an axial Killing field on the exterior there is nothing
  to compare with, and identities of Smarr type are identities, not obstructions. No progress; nothing added
  to the write-up.
* README.md and solution/solution.md unchanged (last change 19:01 UTC); result unchanged (partial result).

## 2026-12-28 20:45 UTC — a fifth round: the saved outputs scanned for failures; the route through a tensorial characterization

* **Adversarial test of the claim that all scripts pass.** The comparison of 18:59 UTC showed that the fresh
  outputs equal the saved ones; it did not by itself show that the saved ones contain no failed line. Scan of
  the 24 files `solution/*.out` for the words False, FAIL, Traceback, Error: no file contains any of them; the
  last line of every file is a line of the form ALL … PASSED (nine times ALL CHECKS PASSED, fifteen with the
  name of the part, among them ALL SCAN CHECKS PASSED (3 sets: S1, S2, S3)). Together with the exit codes 0 of
  the re-run this confirms the statement in README.md and status.json.
* **The main open part, another route not looked at before: a tensorial characterization of the
  Majumdar–Papapetrou solutions.** For a single black hole the proofs without analyticity which stay close to
  Kerr or Kerr–Newman show that a tensor which characterizes the solution locally (of Mars–Simon type; for
  Kerr–Newman a version due to Wong, used in the perturbative theorem quoted in the open issues) vanishes,
  by unique continuation from the horizon or from infinity. One could try the same with a local
  characterization of the Majumdar–Papapetrou or Israel–Wilson–Perjés metrics among stationary electrovacuum
  fields (existence of a null eigen-structure of the Ernst data, or of a supercovariantly constant spinor).
  Two obstacles, either of which is enough: the unique continuation for such a tensor is the same problem of
  wave equations with fields invariant under K, and fails to be available in the ergoregion for the reason
  recorded at 16:55 and 18:15 UTC (in the known theorems it is closed by smallness of the tensor, that is, by
  closeness to the model solution); and at the horizon of a hypothetical rotating equilibrium there is no
  reason for such a tensor to vanish, so that there is no place to start from. No progress; nothing added to
  the write-up.
* README.md and solution/solution.md unchanged (last change 19:01 UTC); result unchanged (partial result).

## 2026-12-28 20:47 UTC — a sixth round: the invariant formula for α tested on two more solutions; analytic Cauchy data on the ergosurface

* **Adversarial test of the formula on which Theorem B is built.** The proof of Theorem B computes the
  boundary behaviour of the Weyl factor from e^{−2α} = X g⁻¹(dW, dW)/(4W²); a wrong formula would invalidate
  all boundary estimates. Test on two solutions, independent of the scripts in `solution/` (which test it on
  Kerr–Newman, Weyl-class and double-Kerr metrics): `scratch_final/last_test/alpha_formula_test.py` (sympy;
  output `alpha_formula_test.out`, exit code 0), all lines True. (S1) Schwarzschild, computed in Schwarzschild
  coordinates without passing to Weyl coordinates: e^{2α} = Δ/(Δ + m² sin²θ) with Δ = r² − 2mr — the known
  conformal factor of the Weyl form —, hence (S2) α ≤ 0 outside the horizon, α = 0 on the axis, α → 0 at
  infinity and e^{2α} → 0 at the horizon off the axis, as Theorem B's estimates say. (M1) Majumdar–Papapetrou
  with two centres: W = ρ² and e^{−2α} = 1 identically, the case of equality in Theorem B. Scratch only.
* **The main open part, another route not looked at before: the ergosurface as an analytic Cauchy surface.**
  Where K is timelike the fields are analytic. If they were analytic *up to* the ergosurface, and the
  ergosurface an analytic hypersurface, the theorem of Cauchy and Kovalevskaya would give an analytic
  solution of the reduced (there hyperbolic) equations on the ergoregion side with the same Cauchy data, and
  one could hope to identify it with the given solution and continue the axial Killing field analytically.
  Three gaps, each fatal as far as I can see: (1) interior analyticity where K is timelike does not give
  analyticity up to the ergosurface, where the reduced equations degenerate; (2) uniqueness for the Cauchy
  problem on a non-characteristic *timelike* surface holds in the smooth class for linear equations with
  analytic coefficients (Holmgren), not for a quasilinear system whose second solution is only smooth — the
  equation for the difference has non-analytic coefficients; (3) for the Killing field itself the equations
  are linear, but their coefficients are the given smooth, non-analytic fields in the ergoregion. So this
  route would need exactly the analyticity in the ergoregion which Corollary C′ assumes. No progress;
  nothing added to the write-up.
* README.md and solution/solution.md unchanged (last change 19:01 UTC); result unchanged (partial result).

## 2026-12-28 20:49 UTC — a seventh round: the barrier of the Hopf-type lemma tested independently; the route from infinity

* **Adversarial test of the barrier of Lemma 4 (Theorem A),** the one new analytic ingredient of the proof of
  Theorem B. `scratch_final/last_test/barrier_test.py` (sympy and numpy; output `barrier_test.out`, exit code 0),
  independent of `verify_barrier.py`: (B1) 𝒫[ρ²] = 0 for 𝒫[V] = V_ρρ + V_zz − |∇V|/ρ; (B2), (B3) for h = ρ²g,
  g = ρ + c₀ − z², c₀ = δ = 1/16: 𝒫[h] > 0 at 400 000 random points of the set D = {0 < ρ < δ, z² < ρ + c₀} of
  the proof (minimum of 𝒫[h]/ρ: 2.65), and the bound (3), 𝒫[h] ≥ ρ(3 − 2ρ − 2|z|), holds and is positive at all
  of them; (B4) the same for three other pairs (c₀, δ) which satisfy the condition of Remark (iii). The
  bound (3) was also re-derived by hand (Δh = 2g + 4ρ − 2ρ², |∇h| ≤ ρ(2g + ρ + 2ρ|z|)). **Honest account of the
  test itself:** my first run sampled a much larger region (0 < ρ < 1, z² < c₀ ≤ 2), which is not the region of
  the lemma and violates the condition of Remark (iii); there 𝒫[h] is negative at some points (output kept as
  `barrier_test_first_run_region_too_large.out`), and a second run stopped at an assertion because one of my
  parameter pairs violated that condition. Both were errors of the test, not of the lemma: the lemma claims
  the subsolution property on D only, and there it holds. Scratch only; the documents are not changed.
* **The main open part, another route not looked at before: from infinity inwards.** Stationary
  asymptotically flat electrovacuum fields are analytic where K is timelike, and near spatial infinity they
  are determined by their multipole moments (results of Beig–Simon type, recalled from the literature and not
  opened for this purpose). So an axial Killing field on the region where K is timelike exists if and only if
  the moments are axially symmetric about a common axis. But nothing forces this from the side of infinity:
  the only source of axial symmetry in the problem is the horizon (Lemma 15), and to carry it from the
  horizon to the moments one has to cross the ergoregion — the same gap. Conversely, an axial Killing field
  on the region where K is timelike would still have to be continued *into* the ergoregion, which is the
  direction in which unique continuation is not available (18:15 UTC entry). No progress; nothing added to
  the write-up.
* README.md and solution/solution.md unchanged (last change 19:01 UTC); result unchanged (partial result).

## 2026-12-28 20:49 UTC — an eighth round: what α measures on the axis, by hand; quasi-analytic classes

* **Adversarial test of the mechanism of Theorem B.** The theorem turns *no strut* into *α = 0 on the axis* and
  derives a contradiction with α ≢ 0. If the invariant formula did not measure the conical defect, the link
  between the hypothesis of the problem (no struts) and the proof would be broken. By hand: (1) for the flat
  cone −dt² + dρ² + dz² + k²ρ²dφ² (φ of period 2π): X = k²ρ² = W, g⁻¹(dW, dW) = 4k⁴ρ², so
  e^{−2α} = X g⁻¹(dW, dW)/(4W²) = k², α = −ln k: zero exactly when there is no conical defect. (2) Near a point of
  a smooth axis: X = ρ̃² + O(ρ̃⁴) with ρ̃ the distance from the axis, g(K, ζ) = O(ρ̃²), so W = −g(K, K)X + O(ρ̃⁴)
  and g⁻¹(dW, dW) = g(K, K)² g⁻¹(dX, dX) + … = 4 g(K, K)² X + …, whence e^{−2α} → 1 (K is timelike on the axis).
  (3) 𝒫[ρ^k] = k(k − 1)ρ^{k−2} − kρ^{k−2} = k(k − 2)ρ^{k−2}, as Remark (i) after Lemma 4 says. All consistent with
  the text and with the sign of the strut found numerically for the charged double-Kerr solution.
* **The main open part, another route not looked at before: quasi-analytic classes.** The continuation of
  Killing fields needs less than analyticity in one respect: a Killing field is determined by its value and
  first derivatives at a point. What analyticity adds is the *existence* of the continuation along paths
  (Nomizu). One could ask whether fields in a quasi-analytic class of Denjoy–Carleman type would do. Two
  obstacles: I know of no version of Nomizu's theorem for such classes (its proof uses that analytic
  functions which vanish on an open set vanish identically, which quasi-analytic classes share, but also
  stability of the class under the operations of the proof, which I did not examine); and, decisively,
  nothing indicates that stationary solutions belong to such a class in the ergoregion — the reduced
  equations are not elliptic there, and regularity beyond smoothness is exactly what is not known. So this
  would only replace the hypothesis of Corollary C′ by a slightly weaker one of the same kind. No progress;
  nothing added to the write-up.
* README.md and solution/solution.md unchanged (last change 19:01 UTC); result unchanged (partial result).

## 2026-12-28 20:50 UTC — a ninth round: the charge integral of Lemma 20 (i) on Kerr–Newman; the three-dimensional sigma-model route

* **Adversarial test of another step.** Proposition 19 starts from the charge of a component written in
  horizon data, |𝒬(C_i)| = |∫ 𝔮 dA| (Lemma 20 (i)), with 𝔢 = F(ξ_i, ∂_r) for the transversal null vector
  normalised by g(ξ_i, ∂_r) = 1; a wrong normalisation would not affect the proof (only 𝒬 ≠ 0 matters) but
  would show an error in the horizon formalism. Test on the Kerr–Newman horizon, independent of
  `verify_nh_kn.py`: `scratch_final/last_test/charge_test.py` (sympy; output `charge_test.out`, exit code 0),
  all lines True: (Q1) g(ξ, ∂_r) = Σ₊/(r₊² + a²) in ingoing Kerr coordinates — the factor found by hand at
  19:17 UTC; (Q2) 𝔢 = −Q(r₊² − a² cos²θ)/Σ₊² (the contribution of the tangential part of the transversal vanishes
  by (16.3)); (Q3) ∫ 𝔢 dA = −4πQ over the cross-section with area element (r₊² + a²) sin θ dθ dφ: the charge,
  as the lemma says. Scratch only.
* **The main open part, another route not looked at before: the divergence identities of the sigma model
  after reduction by K alone.** Reduced by the stationary Killing field only, the Einstein–Maxwell equations
  are three-dimensional gravity coupled to a harmonic map into a symmetric space, and the uniqueness
  theorems in the axisymmetric class rest on a divergence identity for two such maps (Mazur, Bunting). Could
  that identity be used on the three-dimensional orbit space, without axial symmetry? Not as it stands: (1)
  in three dimensions the metric of the orbit space is itself an unknown coupled to the map, so two
  solutions live on different Riemannian manifolds and cannot be compared by a divergence identity — it is
  the second Killing field which reduces the base to a fixed flat half-plane; (2) where K is not timelike —
  the ergoregion, which a rotating component always has next to it — the orbit-space metric is Lorentzian and
  the target metric indefinite, and no sign is left in the identity. The first point is the reason why all
  known proofs pass through rigidity; the second is the ergoregion again. No progress; nothing added to the
  write-up.
* README.md and solution/solution.md unchanged (last change 19:01 UTC); result unchanged (partial result).

## 2026-12-28 20:51 UTC — a tenth round: the area function at a non-degenerate horizon on Kerr–Newman; an attack from the side of existence

* **Adversarial test of another step.** At non-degenerate components the proofs of Propositions 17 and 19 use
  W ≥ κ_i r X for small r (Step 5 of Proposition 17), from W = r(−φ̂X + rβ(ζ)²) with φ̂(0, ·) = −2κ_i. Check by
  hand on non-extreme Kerr–Newman, where W = Δ sin²θ exactly: near the horizon Δ ≈ (r₊ − r₋)(r_BL − r₊),
  r_BL − r₊ ≈ r_GNC (r₊² + a²)/Σ₊ (the normalisation tested in (Q1) of the ninth round), X = (r₊² + a²)² sin²θ/Σ₊ and
  κ = (r₊ − r₋)/(2(r₊² + a²)); hence W ≈ (r₊ − r₋)(r₊² + a²) sin²θ r_GNC/Σ₊ = 2κ r_GNC X, which is the leading term
  −φ̂(0)·r·X = 2κ r X of the formula. Consistent.
* **The main open part, attacked from the other side: can a candidate be constructed?** The
  Majumdar–Papapetrou solutions with centres in general position are regular static equilibria without any
  axial symmetry. The reduction by K alone has hidden symmetries (the group acting on the target of the
  three-dimensional sigma model), which map stationary solutions to stationary solutions without any need
  for axial symmetry; so one can ask whether they turn a Majumdar–Papapetrou solution into a rotating one.
  They do not give a regular asymptotically flat candidate: the transformations which preserve the
  asymptotic values are the duality rotation, which gives the dyonic Majumdar–Papapetrou family of Appendix
  C, and transformations which generate NUT charge, and the solutions with complex harmonic function which
  one reaches in this way are of Israel–Wilson–Perjés form, among which the regular black holes are the
  Majumdar–Papapetrou solutions (the theorem quoted in §9). So this construction produces no rotating
  equilibrium and no evidence against the expected answer; it also gives no proof, since a hypothetical
  rotating equilibrium need not be related to a static one by these transformations. (Recalled from the
  literature on the sigma-model formulation; not checked by computation now.) No progress; nothing added to
  the write-up.
* README.md and solution/solution.md unchanged (last change 19:01 UTC); result unchanged (partial result).

## 2026-12-28 20:52 UTC — an eleventh round: the closed one-form of Step 4 on Kerr–Newman by hand; the hypotheses on the ergoregion

* **Adversarial test of another step.** Step 4 (ii) of the proof of Proposition 19 rests on the closed one-form
  σ̂ = (X K♭ − A ζ♭)/W, and the text says that on Kerr–Newman in ingoing coordinates it is
  −dv + (r² + a²)/Δ dr. By hand, with f := (2Mr − Q²)/Σ: K♭ = −(1 − f) dv + dr − a sin²θ f dφ,
  ζ♭ = −a sin²θ f dv − a sin²θ dr + X dφ, A = −a sin²θ f, X = ((r² + a²)² − Δ a² sin²θ) sin²θ/Σ, W = Δ sin²θ. The dv
  component of X K♭ − A ζ♭ is X V₀ − A² = −W, the dφ component is XA − AX = 0, and the dr component is
  X − a² sin⁴θ f = sin²θ [(r² + a²)² − a² sin²θ (Δ + 2Mr − Q²)]/Σ = sin²θ (r² + a²)(r² + a² cos²θ)/Σ = (r² + a²) sin²θ.
  So σ̂ = −dv + (r² + a²)/Δ dr: closed, invariant, with σ̂(K) = −1 and σ̂(ζ) = 0, and singular exactly where W = 0, as
  the text says. Consistent with line (A3) of `verify_inheritance.py`.
* **The main open part, another route not looked at before: proving the extra hypotheses of the announced
  vacuum theorem.** The preprint discussed in Remark (iv) assumes that the ergosurface is non-degenerate and
  that there are no components of the ergoregion away from the horizon. If such hypotheses could be derived
  for equilibria, an electrovacuum version of that theorem (which is not available) would combine with
  Corollary E‴. I looked for a maximum principle for h = g(K, K): □h = 2|∇K|² − 2 Ric(K, K), and neither term has
  a sign where K is spacelike (|∇K|² is the norm of a two-form, Ric(K, K) = 2T_F(K, K) is not controlled by the
  energy conditions for spacelike K); so nothing excludes an isolated component of {h > 0} by this means, and
  nothing gives dh ≠ 0 on {h = 0}. In the axisymmetric class the corresponding statement is Appendix D, whose
  proof uses the second Killing field. No progress; nothing added to the write-up.
* README.md and solution/solution.md unchanged (last change 19:01 UTC); result unchanged (partial result).

## 2026-12-28 20:53 UTC — a twelfth round: correction of a label; the statements on the re-run compared with its log; thin ergoregions

* **Correction to the entry of the eleventh round:** the line of `verify_inheritance.py` which states
  σ̂ = −dv + (r² + a²)/Δ dr on Kerr–Newman is **(A3.3)**, in Part A3 of its output (with (A3.2): dσ̂ = 0, all six
  components) — not *(A3)*, as I wrote; I checked the label in `solution/verify_inheritance.out` after writing.
* **Adversarial test of the last sentences added to the documents (19:01 UTC).** They say that all twenty-four
  scripts were run *between 18:35 and 18:59 UTC* from a private copy, each with exit code 0 and empty error
  output, with outputs reproduced up to printed running times *in five of the outputs*. Compared once more
  with `scratch_final/final_rerun3/driver_log.txt`: start 18:35:33Z, end 18:58:39Z, 24 lines with exit 0; the
  24 files `.err` are empty; 19 outputs are identical byte for byte and 5 differ in running times only. The
  sentences are accurate.
* **The main open part, a route not looked at before — and the first which might lead somewhere: thin
  ergoregions.** The local rigidity theorems give the axial Killing field in a collar of a non-degenerate
  rotating component, without control of its width. A *quantitative* version — a collar {r < r_*} with r_*
  bounded below in terms of bounds on the geometry near the horizon — would cover the whole ergoregion of a
  component which rotates slowly enough (the ergoregion next to a component shrinks with its angular
  velocity: W ≥ κ_i r X shows that K + Ω_i ζ-type combinations are timelike off the horizon, and K itself is
  timelike where r is large compared with Ω_i² X/κ_i, roughly). The field would then be given near the horizon
  and the ergoset; where K is timelike the fields are analytic, and Nomizu's theorem would continue it
  (under the topological conditions noted at 16:55 UTC); Corollary E‴ would then exclude the configuration.
  The outcome would be a conditional theorem of perturbative type — no equilibrium of several black holes
  with a charged component in which the rotating components are non-degenerate and rotate slowly, in a sense
  to be made quantitative — for smooth spacetimes without any symmetry beyond stationarity. What is missing:
  the quantitative collar (the Carleman estimates of the local theorems would have to be redone with explicit
  constants, for Einstein–Maxwell), the comparison of the Killing fields obtained from different components,
  and the topological conditions. None of this can be done or checked in the minutes which remain; it is
  recorded as a possible continuation, not as a result, and nothing was added to the write-up.
* README.md and solution/solution.md unchanged (last change 19:01 UTC); result unchanged (partial result).

## 2026-12-28 20:54 UTC — end of the run

* Nothing further that could be carried out and checked in the remaining minutes. The one route found today
  which might lead somewhere (thin ergoregions with a quantitative local rigidity theorem, twelfth round) is
  recorded above as a possible continuation, not as a result. Final state: README.md and solution/solution.md
  as of 19:01 UTC; scripts in `solution/` as of 17:34 UTC, all 24 re-run at 18:35–18:59 UTC with exit code 0
  and reproduced outputs; status.json: claim *partial result*, time stamp refreshed now; consistency check,
  quotation checks, reflow check and audited-text comparison passed after the last change of the documents.
  The tests of the last hour are in `scratch_final/last_test/` (scratch; not referred to in the documents).
