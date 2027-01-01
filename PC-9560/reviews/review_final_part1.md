> **Header added for the submission.** AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. This file is a review written by one of them, the run's file. The container path of the run folder was removed in 2 place(s), so that the paths are relative to the run folder, which is this materials folder; nothing else was changed. It refers to the text as it was at the time of the report (section, line and equation numbers may have changed since), and it may name files of the run folder that are not in these materials (`plan.md`, `log.md`, `status.json`, `scratch/`, `sources/`). The session of the subagent is in `trace/subagents/` (see `reviews/README.md`).

---

# Final review, part 1: Sections 0, 1, 2, 3 and Appendix A of `solution/solution.md`; README.md and status.json

Reviewer: AI agent with a fresh context. Started 2026-12-31 00:29 UTC. This is the final version; it replaces the short one of 00:46 UTC.
Text reviewed: `solution/solution.md`, 127292 bytes, sha256 `2ecd7ee3c102...` (identical to the concatenation of `solution/parts/`). Line numbers "l." refer to it.

## Verdict: correct after minor changes

* **(A) errors that affect a stated result: none.**
* **(B) gaps in a proof: none.**
* (C) presentation: C1-C8 below. None of them changes a statement, a constant or the logic. The most useful ones to fix are C3 (a theorem is used but not named) and C2 (check numbers without the name of the script).

Theorem 2.1, Theorem 3.1 and Corollary 3.2 follow from what is written, relative to the published theorems that are cited. The upper bound (Theorem 2.1) uses none of the imported modules.
The constants in Theorem 3.1 do not depend on the exterior X, and the order of choices is right (Section 2 below). README.md and status.json claim about the upper bound and about rule (a) exactly what is proved, and they say that the modules come from a solution that is only "AI-checked".

## 1. Findings

### (C) Presentation

**C1. Section 0, l. 9-10 and l. 15: three notions are used without a definition.**
(i) E and P in m(X) = sqrt(max(E² − |P|², 0)) are never defined or normalized; the normalization can only be inferred from l. 76 and l. 137. (ii) O_2 and O_1 are used in l. 9, but the notation O_k is explained only in l. 66. (iii) "Area outer-minimizing" is not defined, although Corollary 3.2 depends on which competitors are allowed.
*Repair:* add to Section 0:
"E = (1/16π) lim ∮_{|x|=ϱ} (∂_j g_ij − ∂_i g_jj) n^i, P_i = (1/8π) lim ∮_{|x|=ϱ} (K_ij − (tr K) g_ij) n^j. O_k(|x|^{-m}): the derivatives of order j ≤ k are O(|x|^{-m-j}). Outer-minimizing: every closed surface in X that separates ∂X from infinity (it may touch ∂X) has area ≥ |∂X|."
These are the normalizations of [HKK], and the proofs use them consistently.

**C2. l. 246 "check (9)", l. 253 "check (7)", l. 359 "check (8)", l. 942 "check (5)": the script is not named.**
The first three are items of `check_fillin.py`, the last one is an item of `check_modules.py`. Both scripts have items (5), (7) and (8), with different content, so a reader can end up at the wrong test.
*Repair:* write "`check_fillin.py`, item (9)", and so on.

**C3. A.4 Step 1, l. 871-876; also l. 172, l. 314-315, README l. 26-27: a theorem is used but neither named nor listed.**
The paragraph "Two copies of the end" is an additional application (in [HKK] it is only indicated in one sentence, for the two-fold covers) of an existence theorem that is cited only as "the theorem that [HKK] quote". It is Eichmair-Galloway-Pollack, Theorem 4.2 (outermost MOTS between an outer trapped and an outer untrapped boundary), in the version for non-strict barriers: Andersson-Metzger, "The area of horizons and the trapped region", Section 5, or Eichmair arXiv:0805.4454, Remark 4.1.
Two more facts come from the literature through the same proof: stable MOTS under the strict DEC are spheres, and the "connected-sum structure" is the result of the first step of the proof of [HKK, Prop. 2.1], which is there only an outline that refers to Andersson-Dahl-Galloway-Pollack, Theorem 1.2.
But l. 172 says that everything imported without proof is in the list at the end of 3.3, and these results are missing there.
I checked the hypotheses: for the normal towards the chosen end, the coordinate sphere of the chosen copy has θ_+ > 0 and that of the other copy θ_+ < 0; MOTS components of the boundary have θ_+ = 0 for the normal into the region, MITS components θ_+ = 0 for the normal out of it. So this is a matter of citation, not a gap.
*Repair:* name the theorem in l. 875, and add these references to the list in l. 314 and in the README.

**C4. l. 306-308, 872-889, 897-900: MOTS and MITS are not defined, and "tr" has two meanings.**
In "H_in ± tr K_* = 0" (l. 880), "H_out ∓ tr K' = 2η" (l. 889), "H + tr K'' = H" (l. 875) and "H_out − tr K' ≥ 2χ_0" (l. 897) the trace is taken over the surface. Everywhere else in the text tr K is the full trace, and with the full trace l. 880 and l. 889 would be wrong. ([B] writes tr_Σ here.)
*Repair:* at the first use (l. 306) say "a MOTS (MITS) is a closed surface Σ with H + tr_Σ K = 0 (H − tr_Σ K = 0) for the chosen normal", and write tr_Σ in the formulas above.

**C5. Two undefined symbols.**
l. 334: γ_2 is not defined; it should be γ_2 := (1−|v_2|²)^{-1/2} = E_2/m_2. l. 920: T_0 in t_n := T_0+n is not defined; say "T_0 so large that {|f| ≥ T_0} is the union of the cylindrical ends of (J2)".

**C6. Symbols with two meanings that the Notation paragraph (l. 174) does not mention.**
* X in 3.4: the exterior (l. 342, "X∩{|y| ≤ 9Λ/20}") and the coordinate L_v x (l. 320 and l. 343, "σ_R(X)dX"), in the consecutive items (b) and (c), and again in Step 5.
* s_1 in 3.4: s_1 = 2γ_2Λ in Step 2, and s_1 ∈ (t_1,2t_1) in Step 5(ii).
* C in the proof of Prop. 3.3: a constant (l. 192, (3.2)) and a vector function (l. 197).
* R in 3.4: the radius 1/ℓ and the scalar curvature.
* ρ_0, η_0: a radius and a cutoff in 3.1, a function and a number in A.2 (l. 826, 846). Also a, b in l. 846 are not μ(p), J(p).
* κ: K(n,n) in Section 2, a parameter in 3.1, the tangential part of K in A.1, a slope in A.4 Step 3.
* c_ε: one constant in Theorem 2.1, another one in Theorem 4.1.

*Repair:* rename s_1 in Step 5(ii) and the coordinate X in 3.4, and add one sentence for the rest to l. 174.

**C7. Two places need half a line.**
(i) l. 349, "If ∂W = ∅, then W = M_*, Z = ∅": add "because W is then open and closed in the connected M_*; so ∂M_* = ∅, and π is open and proper, hence onto". (ii) l. 916, "∫_{Σ_i}R > 0": say that R is here the scalar curvature of the surface Σ_i.

**C8. README l. 13-14 and the headline of status.json: "no condition on the topology", "any topology", "nothing else assumed".**
One end, decay rate q > 1/2 and μ, J ∈ L¹ are part of the definition of 𝒳_r (Section 0), and one-endedness is used in the proof (compactness of Z in Step 4, a single unbounded component in Step 5(iv)). The solution says "one-ended by definition" (l. 157); README and status.json do not say it, also not for rule (a).
*Repair:* one clause at the start of "Result so far": "exteriors are smooth, complete and asymptotically flat (rate q > 1/2, integrable μ and J), with one end".

### (D) Remarks

* **D1.** l. 333: the hypothesis of (I3) holds because E_2 > E_η and the momenta are equal; one could say this explicitly.
* **D2.** A.4 Step 1: a boundary component with H = tr_Σ K = 0 can be put into ∂_+ or into ∂_-. [B] says so, the text does not.
* **D3.** The thresholds in r are small already for moderate data. In my example (`c2`) the error of J in the zone 1 ≤ s ≤ 1+ε is about 17 r³; the DEC is strict at all test points for r = 0.0025, but not for r = 0.005. In the fill-in test of the earlier reviewer it is strict only from r = 10^-5 on. This agrees with "for small r" and with "purely asymptotic" (l. 172).
* **D4.** [HKK, Prop. 2.1] is used through its proof (the map π). The text says so openly. I compared the claims about π with that proof; they follow from it.
* **D5.** A blank line is missing before the headings "## 2", "## 3" and "## 4".
* **D6.** The entry "final fresh-context review ... is running" in status.json has to be updated.

## 2. What I checked by hand

I formed my opinion before I read the earlier reports. All formulas in my part were recomputed.

* **Sections 0 and 1:** scaling of all quantities, expansions of the four data, (1.1)-(1.4).
* **Theorem 2.1.** Step 1: heat equation, decay, mean value, E_ε. Step 2: (2.1)-(2.3), orthogonality to the conformal Killing fields, k', k'', Bowen-York tensor. Step 3: β_r, λ_r, θ_r give exactly H_r, P_r, ω_r; strict DEC in both zones; ADM limits. Step 4: no horizon, including surfaces that touch S_1; calibration.
* **3.1 and 3.2.** Prop. 3.3: (3.1)-(3.5), Einstein tensor and Gauss-Codazzi signs, parity, all fluxes and moments, smooth fit of the zones, (F1)-(F3). Lemma 3.4: algebra and transport of moments. (3.6). Lemma 3.5: barrier, boundedness of w_L, Hopf lemma, strict inequality, integrability. (3.7) with the rescaled chart. Prop. 3.6.
* **3.4.** Steps 1-5 with every constant, (3.8), (3.9), (a)-(c), Case 1, Case 2 (i)-(iv), C_ε = (12B_1+1)m_*².
* **Independence of X.** t_0, A_0, c_1, V_0 and C_ε depend only on |v|, ε, m_*; r_ε depends only on (g,K) near p and ε (through Prop. 3.3, Prop. 3.6 and (3.8)). η, v_2, A_2, Λ, η', R_3, t_1, ϱ_1, ϱ_2, R' depend on X, but they are chosen later and do not enter C_ε or r_ε. The constant in (I6) is universal.
* **Corollary 3.2,** including a = |b| and a = 0.
* **Appendix A.** A.1: jump term, bilinear identity, λ(1−λ) ≤ φ. A.2: (A.2)-(A.4), correction, 2q > 1. A.3. A.4: Step 1 with the doubled end, signs on ∂_±, b_Λ, sub- and supersolutions, sliding argument, all Mayer-Vietoris and duality arguments, Φ_±, energy decay on the cylinders, Schoen-Yau identity, absorption, Fatou. A.5: energy bound 24000π t m_3, isoperimetric inequality, final constant. A.6.
* **How Section 4.1 uses Section 3:** the units (C_ε r⁴ rescaled, C_ε r⁶ original) and the number 3·10^-14/m_* are right.

**Quotations compared with the sources on disk:** [HKK] Theorems 1.1 and 1.2, Prop. 2.1 and its proof; Eichmair arXiv:1206.2553, Props. 6, 7, 9; Eichmair arXiv:0711.4139, Section 3 and Theorem 3.1; Eichmair-Metzger, Appendix A; Costabel-McIntosh, Theorem 3.2, Cor. 3.3 and 3.4, Remark 3.5; Dong-Song (area ≤ C(m/ε²)²); Eichmair arXiv:0805.4454, Definition 1.1; McCormick's survey (definitions); all lemma numbers of [B]. All are quoted correctly.

**Earlier reports** (`review_upper_bound_1.md`, `review_lower_a_1.md`, `review_appendix_modules.md`), read afterwards: the changes they ask for that concern the mathematics or the status are in the text. What is left of their remarks on notation is in C6.

## 3. Scripts

Own scripts, in `reviews/final_checks_1/` (run them in that folder with OMP_NUM_THREADS=1). All pass in their final form.

| script (time) | what | result |
|---|---|---|
| `c1_upper_end_to_end.py` (5 s) | Section 2, Steps 1-3, random data without symmetry, own solver | E from the heat flow = (V+c_ε)a+8πε to 10 digits; D(k̃) = 8πζ_ε b to 1.4e-5 (finite differences); k̃ = Bowen-York at s = 2; mismatch of the four data O(r³) |
| `c2_upper_matching_dec.py` (26 s) | exact matching and nonlinear constraints | H: error 1.3e-3 before, 7e-14 after the correction; P, ω to 1e-16; μ/r² → η_ε and J/r² → ζ_ε b with errors O(r) |
| `c3_jang_mass_spherical.py` (12 s) | 13 spherically symmetric Jang graphs, 12 of them with K ≠ 0 | 16πm = ∫(\|D²u\|²/\|Du\| + R\|Du\|) to 1.3e-4 (normalization of [HKK, Theorem 1.2]); Schoen-Yau identity to 2e-6; the inequality of (I5) holds in all of them, also in the three with K ≠ 0 and ρ_* > 0 at all test points |
| `c4_fillin_moments.py` (62 s) | gluing zone of Prop. 3.3, data without symmetry | (3.4) and the sources of the outer zone to 3e-10; ten moments ≤ 5e-7 of the L¹ norm; a change of m_1 by 1 % is detected with the predicted size |
| `c5_constants_lemma35.py` (1 s) | constants of 3.4, A.2, A.4, A.5, C_ε; Lemma 3.5 and (3.7) on an example with q = 0.52 | all confirmed; \|c\| ≤ 6.81π in (A.4); (E_η,P_η) agrees with (3.7) to 2e-4 (finite radius) |

First versions of c2, c4 and c5 failed. The causes were in my scripts (a reused variable, finite differences across a cutoff, underflow, a grid too coarse for the tolerance), not in the text.

Scripts of the submission that I ran; all pass: `check_expansions`, `check_upper_linear`, `check_quadratic_form`, `check_fillin`, `check_modules` (each < 10 s). I also ran the earlier reviewer's `lower_a_checks/c4_fillin_end_to_end.py` (24 s, passes); it constructs (h',k') and tests (3.5) with the exact constraints.

## 4. What I did not check

* The proofs of the published theorems (only statements and hypotheses; of [HKK, Prop. 2.1] I read the proof, whose first step is an outline).
* Section 4 beyond 4.1, its scripts, and what README and status.json say about it.
* No numerical test of Steps 1-5 of Section 3.4 on an actual exterior, and none by me of (I5), (I6) without spherical symmetry or with cylindrical ends. These rest on the proof, which I checked by hand.
* The scripts are tests on examples. They support formulas and constants, not the analytic arguments.
* `solution/novelty.md`, `plan.md`, `log.md`.
