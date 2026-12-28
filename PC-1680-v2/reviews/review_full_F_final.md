# Referee report F (final)

**Verdict: PASSED**

I am a language model, not a human. I started with a fresh context. I had not seen this paper or an opinion about it before.
My context was compressed once during the work. After that I read the whole document a second time.

* Document: `/workspace/scratch/final_text/solution_for_referee.md` (1042 lines, SHA-256 starts with `9f52d81a4c9bf171`).
* Work started: Sun Dec 27 07:13 UTC 2026. Report finished: Sun Dec 27 08:29 UTC 2026.

I attacked the proof seriously and found **no error and no gap**. I found two unclear places and five cosmetic points (Section 4). No statement of the paper needs them to be true, so they are recommendations and not conditions.

The computer-assisted case N = 4096 rests on interval programs. I ran them and I compared their results with my own code. I did not check them line by line (Section 7).

---

## 1. What is proved, in my words

* For large N the proof uses exact algebra (partly by computer), functional analysis, and one interval computation, (S5)(a). I have a second, independent proof of (S5)(a).
* For N = 4096 the proof uses in addition the inequalities (C1)–(C8).
* Each case alone is enough for the existence statement in five dimensions.
* The Main Theorem says exactly what the parts prove. I compared items 1–5 with (3.3), Lemma 3.4, Propositions 3.5, 4.1, 4.3, 4.4, Theorem 4.7, Corollary 4.8 and §3.5. I found no overstatement.

## 2. Step B4: is the null-packet obstruction absent, or only hidden?

**It is really absent for t < t_\*.** At t ≥ t_\* it is present, and Proposition 1.4(2) says so correctly. I looked at each place where it could hide.

1. **Extension to non-invariant sections.** The extension is needed only to have an elliptic operator on a manifold without boundary. On invariant fields all local operators agree, so the partition of unity changes nothing there. The added term −L²_{∂τ} vanishes on invariant fields. The symbol is a scalar times the identity.
2. **Complex metric at the horizon.** Only Re ĝ > 0 near the horizon is used. This gives Re ĝ⁻¹ > 0. For a scalar symbol this is enough for the Gårding inequality with any fibre metric. K_t does not have to be timelike in a large region. It is not (see U1).
3. **Lower-order terms.** They are complex and not small. They cost a constant times the weighted L² norm. This is a compact perturbation. The index stays 0. The index alone gives no invertibility. Invertibility comes from the separate kernel statements, and these are proved.
4. **Constants for t close to t_\*.** The ellipticity constant is about γ_\*/N. It tends to 0 when N → ∞. But N is fixed before any nonlinear step. The estimate that must be uniform is Theorem 1.8. It is proved with the quadratic form near the contact and does not use the bad constant. I re-derived all three cases with all constants.
5. **Function spaces.** The spaces are ordinary weighted Sobolev spaces. There is no loss of derivatives. All operators act between fixed spaces for all t (Lemma 0.2).
6. **From one harmonic to all harmonics.** This is done correctly. The index is 0 for the whole operator on all characters jN together. With the lift in the characters ±N, the kernel is zero in each character. So the whole lifted operator is an isomorphism. High harmonics are more positive, not less, because near the contact the term ℓP_t is at least j(γ_\* − η). My own code gives the lowest local values 0.0002, 5.34, 10.68, 37.4 for j = 1, 2, 3, 8 at N = 4096, σ = 0.553 (tensors, scale k_PS = 1).

I also computed the zero mode itself with my own operator. It is transverse and traceless to about 1e-9 or better. By itself this does not exclude a gauge mode, but W_1 has no kernel in this character (Theorem 1.8(a), and item 1 of (H_N) for N = 4096), so it is not one. The crossing is at σ = 0.55298 for N = 4096. For N = 1024 … 262144 it tends to σ_\* = 0.552767, as the paper says.

## 3. Table of all numbered statements

How checked:
**[P]** re-derived by hand. **[A]** own computer algebra, exact. **[B]** own rigorous ball-arithmetic proof. **[N]** own numerical test with my own code (metric typed in by me). **[X]** I ran the authors' program in my own copy and it passed. **[R]** only read.

| Statement (line) | How checked | Result |
|---|---|---|
| Main Theorem (17–24), Corollary (26) | [P] compared with the parts | correct, given the parts |
| (S1) (167) | [A] determinant identity, symbolic; [N] positivity sampled; [X] | correct |
| (S2) (170) | [N]; [X] | correct |
| (S3) (171) | [N] at two values of t; [X] | correct |
| (S4) (172) | [P]; [N] r = 10², 10³, 10⁴; [X] | correct |
| (S5)(a) (174) | [A] separation identity (6.2), symbolic; [B] own proof from it; [N]; [X] | correct |
| (S5)(b) (175) | [N] sampled at four parameters below t_\* only | no contradiction; not used in the proof |
| (0.1) (183), Lemma 0.1 (190), Lemma 0.2 (196) | [P] | correct |
| (0.2)–(0.4) (207–213) | [P] | correct |
| (1.1) (221) | [P] | correct |
| Lemma 1.1 (226) | [P]; [N] a timelike T+bZ exists at all sampled points | correct |
| Lemma 1.2 (230) | [P] | correct |
| Theorem 1.3 (234) | [P] | correct; see U1, K1 |
| Proposition 1.4 (256) | [P] | correct |
| Proposition 1.5, (1.2) (270) | [P] | correct |
| Theorem 1.6 (279), Theorem 1.7 (285) | [P] | correct |
| (1.3) (296) | [P]; [N] my coefficients against brute force | correct |
| Lemma 1.7a (299), (1.4) (308) | [P]; [N] all numbers in line 303 reproduced | correct |
| Interval I_N (314) | [P] | correct |
| Theorem 1.8, (1.5), (1.6) (317) | [P] all constants; [N] local spectrum for N = 1024 … 262144 | correct |
| Corollary 1.9, (1.7) (357) | [P]; [N] | correct |
| Theorem 2.1 (393) | [P]; [N] own global finite-element test, see Section 6 | correct |
| Lemma 2.2 (399), §2.2 (403), Lemma 2.3 (421) | [P] | correct |
| (2.1)–(2.5) (433–455) | [P] | correct |
| Lemma 2.4, (2.6), (2.8) (461) | [P] | correct |
| (2.7) and its derivation (472–479) | [A] at exact rational points; [X] | correct |
| Lemma 2.5 (497) | [P]; [N] CHT metric typed in by me; [X] | correct |
| (2.9) (509) | [A] full symbolic identity; [N] derivative from the raw metric | correct |
| (H_N) (532), Proposition 3.1 (537) | [P] | correct |
| (3.1) (552), Lemma 3.2 (555), Lemma 3.3 (563) | [P] | correct |
| (3.2), (3.3) (568–572) | [P] | correct |
| Lemma 3.4 (576), Proposition 3.5 (590), (3.4) (599) | [P] | correct |
| Proposition 4.1, (4.1) (612) | [P]; [N] coefficients of the seed | correct |
| Lemma 4.2 (626) | [P] | correct |
| Proposition 4.3, (4.2)–(4.4) (638) | [P] | correct |
| Proposition 4.4 (656) | [P] | correct |
| Lemma 4.5, (4.5) (676), Lemma 4.6 (682) | [P]; [N] μ, c_φ, c_ψ | correct |
| Theorem 4.7, (4.6) (695), Corollary 4.8 (711) | [P] | correct |
| Theorem 5.1 and the change of scale (730–732) | [P] | correct, given (C1)–(C8) |
| Lemma 5.2: (5.1), (A1), (A3) (746) | [P]; [N] 8 tests of (5.1) and (A1), 16 tests of (A3) | correct |
| (5.2) (769) | [P]; [N] at 10 points | correct |
| Exact data (777–782) | [N] 40 random points, 48 digits | correct |
| (5.3)–(5.5) (785–795) | [P]; [N] the bound lies above the exact value at 10 points | correct |
| (C1) (797) | [N] exact loss at most 0.337 on my grid; [X] | consistent |
| (5.6)–(5.8) (806–814) | [P]; [X] point comparison | correct |
| (C2), (C3), (C4), (C5) (823–843) | [N]; [X] | consistent |
| Consequences of (C2), (C3) (826–837) | [P] | correct |
| Proposition 5.3, (5.9) (850) | [P]; [N] smallest quotient on D is 0.130, claimed is 0.05 | correct; see U2 |
| (C6) (862) | [N] minimum 0.00608; [X] | consistent |
| (5.10)–(5.12) (867–886), items 1–3 of (H_N) | [P]; [N] d_N computed directly | correct |
| (C7), (C8) (882–883) | [N] norm of E about 0.00045; [X] | consistent |
| §5.8 (893–934) | [R]; [X]; for the contact, (i)–(iv), I have my own proof [B] | consistent |
| (6.1)–(6.3) | (6.1) [P]; (6.2), (6.3) [A] symbolic | correct |
| (6.4), (6.5), example t = 0.90 | [N] | correct |
| Rest of Part 6 | [R]; [X] | not part of the proof |

"Consistent" means: my floating-point values satisfy the inequality with room, and the authors' program proves it. I did not certify it myself.

**Standard theorems.** I checked the hypotheses where the paper quotes Lax–Milgram, Rellich, elliptic regularity (scalar symbol with positive real part), the implicit function theorem (smooth and analytic), the harmonic oscillator, and Weyl's inequality. They hold in each case.

## 4. Findings

### 4.1 Errors that break the theorem

None found.

### 4.2 Gaps that need an argument

None found.

### 4.3 Unclear places

**U1. Size of the horizon collar (lines 186 and 244).**
Quotes: line 186: "Fix a cutoff $\zeta(j)$, $\zeta=1$ for $j\ge9/10$"; line 244: "Take $O_{\mathcal H}=\{j>1-\delta_0\}$, $\delta_0\le1/10$."
*Problem.* A reader may think that the complex metric has positive real part on the whole region j ≥ 9/10. This is false near t_b. At t = 0.9457158 I find points with j up to about 0.974 where K_t is not timelike. So δ_0 must be smaller than about 0.026. The proof is still right, because line 244 says "for small $\delta_0$", and construction (b) covers the strip 9/10 < j < 1−δ_0. But the text does not say that this strip exists and is not empty.
*Repair.* Add one sentence: "Near t_b the field K_t is spacelike at some points with j > 9/10. So δ_0 must be small. The points with 9/10 ≤ j ≤ 1−δ_0 are covered by (b), where J_p contains ζΩ_t."

**U2. The constant that is divided out (lines 841 and 847).**
Quotes: line 841: "(constant orbit volume divided out)"; line 847: "(with the constant orbit volume divided out of $d\mu_g$ everywhere)".
*Problem.* With μ from (5.7), taken in the frame of §5.3, the constant is not only the orbit volume (2π)². It is (2π)²/|det F_o|, where F_o is the 3×3 block of the frame constants and |det F_o| = 0.31166. If a reader divides out only (2π)², the eigenvalues of J_1 and J_2 in (C5) are wrong by a factor 3.21. The proof is right if the same constant is used on D and on its complement.
*Repair.* Write the constant in line 841, and say that the same constant is used in the integral over D^c.

### 4.4 Cosmetic points

**K1. Line 244.** Quote: "By compactness of $\{j\ge1-\delta_0/2\}$, Property 3 holds there." The set of the cover is {j > 1−δ_0}, but Property 3 is shown on the smaller set. *Repair:* use {j > 1−δ_0/2} as the set of the cover.

**K2. Line 803.** Quote: "$\mathsf L$ is the constant rational matrix of `ring_finite_basis.txt`." The file contains integers. They must be divided by 10⁹. Only the code (`slots.py`) says this. For the packets the divisors are given in line 877. *Repair:* add the divisor.

**K3. Line 85.** Quote: "the first script builds seed_gram.pkl, which others read". The script `verify_seed_positivity.py` also needs `ringadm.py` from the folder `arb/`. In a copy without that folder it stops with an import error. *Repair:* mention this dependency.

**K4. Line 254.** Quote: "The prior log entry 2026-12-24T12:24:45Z states that". Readers outside the project cannot see this log or the folder in line 3. *Repair:* remove or explain the internal references in a public version.

**K5. Suggestion for line 104.** Quote: "For $N\ge N_0$ only exact computer algebra is used, and (S5)(a), which has two proofs". There is a third and much shorter proof. By (6.2), P_t times a positive factor is f_t(x) + g_t(j). Each function depends on one variable of the rectangle. On the parameter interval each has its minimum in a short interval where it is strictly convex, and the sum of the two minima decreases in t. My program proves this in ball arithmetic in 0.5 s (14981 intervals). *Repair:* optional. Add this proof. Then the large-N theorem needs no two-dimensional interval computation. The program is `/workspace/scratch/review_full_F/code/s5_proof.py`.

## 5. Final questions

**Are the solutions trivial ones in disguise?** No.
* The solution has a nonzero component in the characters ±N, because ℓ_N(u(s)) = s ≠ 0. The Pomeransky–Sen'kov metrics have only j = 0. So it is not a change of parameters.
* It is not a gauge transform of a seed. The leading term h_\* satisfies the gauge condition. If h_\* were pure gauge, its vector field would be in the kernel of W_1. This kernel is zero.
* Theorem 4.7 proves directly that only T and Z are Killing fields. I followed the argument by contradiction and found it complete, also at the horizon.

**Could they fail to be regular, asymptotically flat or Lorentzian?** I found no such place.
* Horizon: smoothness on the filled manifold gives (4.4) with surface gravity 1.
* Axes and corners are interior points of the filled manifold.
* Infinity: the r⁻² term of g_ti is excluded, because Z fixes no vector of R⁴.
* Closed causal curves are excluded, because dx⁰ is timelike.

**Is there a theorem that contradicts the result?** I know none.
* The rigidity theorem asks for at least one axial Killing field. There is one, and its orbits close because Ω_ψ = 2Ω_φ.
* The uniqueness theorems for black rings assume two axial Killing fields.
* The zero mode has frequency 0 and co-rotates with the horizon. So it does not radiate.

## 6. My own tests

All files are in `/workspace/scratch/review_full_F/code/`. The metrics were typed in from the TeX sources.

* **Sign change, (H_N) item 3.** Direct computation with my operator at N = 4096: d_N = −0.0687 at σ = 0.54, 0.0000 at σ = 0.55298, +0.0777 at σ = 0.57. The values do not change between basis degrees 6, 9 and 11 (`e20_dN.py`).
* **Joined inequality (5.9)** on D, sine basis: smallest quotient 0.130 (σ = 0.54) and 0.151 (σ = 0.57) for the first tensor harmonic with lift, 0.367 for j = 2, 0.261 for covectors. Without the lift it is −0.009, as expected (`e21_join.py`).
* **Theorem 2.1, direct global test.** I discretised W_2 on all torus-invariant tensors with finite elements, from the horizon to infinity (`e26_fem.py`, `e28_run.py`). The form agrees with the strong operator to 1e-14. At t = 0.9457155 the eigenvalues nearest to 0 are −0.178 and +0.085 (scale k_PS = 1). For ten other values of t between 0.05 and 0.98 there is also none near 0. The smallest absolute value is about 0.055 to 0.059, at t = 0.98. I compared different meshes at t = 0.2, 0.5, 0.8, 0.9457155 and 0.98. *Caveat:* at t = 0.9457155 the unrefined meshes gave one extra eigenvalue, which moved with the degree (0.132 for degree 4, −0.069 for degree 5). It disappeared on all refined meshes. I regard it as an artefact of the indefinite form. This is numerical evidence, not a proof.
* **(S5)(a):** `e31_sep_symbolic.py`, `s5_identity.py`, `s5_proof.py`. Result: t_\* = 0.945850540797048463206139246798 ± 1e-27.
* **(2.9) and (6.3):** symbolic, `e17c.py`.
* **Authors' programs in my copy:** `certify_4096.py` passed with five processes in 77 s, with the numbers of the table in §5.8. All scripts listed in Section E passed. One of them passed only after I repaired my folder layout (K3).

## 7. What I did not check

* The interval programs line by line. I read part of them. (C1)–(C8) are certified only by the authors' code. My numbers are floating point.
* The size of N_0 and of s_2. The paper says that N_0 is not effective and that s_2 is not quantified.
* (S5)(b) and Result A of the prior package.
* Any nonlinear solution. I did not construct one numerically.
* Theorem 2.1 for all t by computer. My test uses eleven values of t. The proof for all t was checked by hand.
* The literature statements in Section G, except these, which I compared with the TeX sources: the conjecture of Reall (the quote is exact and it is in §2.1), the ellipticity remark of Adam–Kitchen–Wiseman, the criterion of Witten, and the operator convention of Santos–Way.
* The search for newer results in line 117. I had no network.
* The proofs of the standard theorems.

## 8. Disclosures

* I did not open the forbidden files or folders. I only listed the file names in `/workspace` and `/workspace/solution`.
* A list of running processes showed me one command line of another verifier. It contained target constants of their own program for (C5). I did not want to see it and I did not use it. My (C5) numbers are older.
* I changed only files in my own folder, and I wrote this report. In my copy of `certify_4096.py` I reduced the number of processes from 16 to 5.
* I published nothing.
