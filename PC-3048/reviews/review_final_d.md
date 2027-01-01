# Review d: the rewritten passages on the law of motion F_s = Λ v (Sec. 9(vii)) and the passages that quote it

Referee with a fresh context, started 2027-01-01 02:44 UTC. Basis: `scratch/v5/brief_d.txt`. Own scripts and printed output: `scratch/review_d2/`. `log.md`, `plan.md` and the older reports were not read; only after my findings were fixed I searched `review_final_b.md`/`_c.md` for the numbers quoted in Test 3 (b). M2 and m3 were refined after that (matched comparison, second graph), from stored data and own runs only. Limits: for a moment at 03:03 four own processes ran instead of three; I stopped one of mine at once.

**Result: no FATAL, 2 MAJOR, 12 MINOR findings.** All tables of Tests 2 and 3 agree with the stored outputs, the stored analyses reproduce line by line, and the numbers survive my own solvers. The derivation is right. The two major points are one wrong definition and one comparison that is not like with like; both are repaired by a few sentences and do not touch the answer of Part (b).

---

## MAJOR

**M1. Sec. 9(vii), Test 3 (a), second sentence: "v is c divided by the slope of the static branch".**
This is not what `friction_rate.py` does and not what the table contains. The script uses the measured speed: the window is cut into 8 intervals of ⟨g⟩, v is the mean over them of (width)/(time spent in the interval, averaged over the samples). From the stored files (own code):

| r = −0.5, c | 3·10⁻³ | 10⁻³ | 3·10⁻⁴ | 10⁻⁴ | 3·10⁻⁵ |
|---|---|---|---|---|---|
| v measured (used in the table; the text quotes 0.086 and 0.0037) | 0.0863 | 0.0445 | 0.0205 | 0.0096 | 0.0037 |
| c / slope of the static branch, 8 intervals | 0.378 | 0.126 | 0.038 | 0.0126 | 0.0038 |

With the definition in the text F_s/v at r = −0.5 would rise from 0.07 to 0.28, i.e. the claim "constant from v = 0.086 to 0.0037" would be false. With the measured v, which is the right one for (9.5), it is true. (At r = −0.4 the two agree within 4 % for c ≤ 3·10⁻⁴ only.)
*Fix:* "v is the measured speed: the width of an interval of ⟨g⟩ divided by the time spent in it (mean over 8 intervals of width 0.1)."

**M2. Test 3 at r = −0.5: the window average hides a strong variation of Λ along the branch, and the comparison of (b) with (a) is not like with like.**
Own analysis of `rate_r050_L64.npz`, F_s/v in separate parts of the branch (lines: part of ⟨g⟩; columns: c from 3·10⁻³ to 3·10⁻⁵; v averaged over sub-intervals of 0.025; jackknife errors):

| ⟨g⟩ | 3·10⁻³ | 10⁻³ | 3·10⁻⁴ | 10⁻⁴ | 3·10⁻⁵ |
|---|---|---|---|---|---|
| −0.65…−0.55 | 0.72(2) | 0.79(4) | 0.89(10) | 0.97(19) | 0.67(29) |
| −0.60…−0.50 | 0.61(1) | 0.66(2) | 0.68(6) | 0.72(13) | 0.46(16) |
| −0.50…−0.40 | 0.45(1) | 0.45(1) | 0.45(2) | 0.44(4) | 0.32(6) |
| −0.20…0.20 | 0.31(1) | 0.30(1) | 0.29(2) | 0.28(3) | 0.25(5) |
| 0.20…0.40 | 0.35(1) | 0.34(1) | 0.35(2) | 0.37(4) | 0.40(6) |
| 0.40…0.50 | 0.43(1) | 0.43(2) | 0.48(3) | 0.52(3) | 0.73(11) |
| 0.50…0.60 | 0.48(3) | 0.54(3) | 0.60(6) | 0.74(13) | 1.07(23) |

So "Λ ≈ 0.31" is the value of the middle of the branch. At |⟨g⟩| ≈ 0.55–0.6 Λ is 2 to 4 times larger. The run for L = 128, which was finished during this review (`rate_r050_L128.npz`, 7 samples), shows it with smaller errors (windows ±0.025): ⟨g⟩ = −0.595: 0.76(1), 0.92(2), 1.28(4), 1.23(8) for v = 0.047, 0.017, 3·10⁻³, 6·10⁻⁴; −0.45: 0.45, 0.47(1), 0.49(1), 0.52(3); 0: 0.30, 0.30, 0.30, 0.32(1); 0.45: 0.45, 0.48(1), 0.53(2), 0.59(5); 0.55: 0.45(1), 0.50(2), 0.56(2), 0.61(3). The text states the variation along the branch for r = −0.4 only (0.15–0.20, correct) and lets the reader assume the same at −0.5. Consequences:
* (b), second bullet: "But it is larger than Λ in (a)". The relaxation at r = −0.5, h = −0.02 ends at ⟨g⟩ = −0.61, outside the window of (a). I compared F_s/v at the same ⟨g⟩ (that with h_s(⟨g⟩) = h + F_s, window ±0.025) and the same v (`last_cmp4.py`, `last_cmp6.py`):

  | r = −0.5, h = −0.02, v | 10⁻² | 5.6·10⁻³ | 3.2·10⁻³ | 1.8·10⁻³ | 10⁻³ |
  |---|---|---|---|---|---|
  | fixed h, L = 128 | 0.75(3) | 0.99(4) | 1.23(5) | 1.29(9) | 1.34(17) |
  | fixed h, L = 64 | 0.71(5) | 0.78(11) | 0.81(12) | 0.75(10) | 0.72(13) |
  | constant rate, L = 128, same ⟨g⟩ as for fixed h, L = 128 | 0.80(2) | 0.97(3) | 1.14(4) | 1.28(5) | 1.28(6) |
  | constant rate, L = 64, same ⟨g⟩ as for fixed h, L = 128 | 0.62(6) | 0.90(10) | 1.13(12) | 1.28(17) | 1.38(22) |

  So for L = 128 the relaxation and the constant rate agree within 10 % for all v from 0.03 to 10⁻³ (ratio 0.90–1.08), while F_s/v itself changes by a factor of 3.5. This is good evidence for (9.5) in d = 3; the text presents it as a deviation. (For L = 64 the relaxation lies lower, by 1.5 to 3 standard errors for v < 6·10⁻³.) Also the growth of F_s/v at r = −0.5, h = 0.05 (end at 0.67) has a counterpart at constant rate (last line of the first table), so the fast fall of v need not be its only cause.
* At r = −0.4 a real difference remains. In the same matched comparison (`last_cmp3.py`), L = 128, fixed h = 0.01 gives 0.294(7), 0.281(11), 0.286(22) and the constant rate 0.196(3), 0.187(9), 0.188(11) for v = 10⁻², 3.2·10⁻³, 10⁻³: 1.5 times larger at each v, by 4 to 12 standard errors. I repeated fixed h on six of the samples of Test 3 (a) (L = 64, seeds 200–205): 0.27(3) and 0.29(2) at v = 10⁻² and 3·10⁻³ against 0.18(1) and 0.12(2) at constant rate in the same samples. The text says why F_s/v can lie above Λ at fixed h: v changes while avalanches last, and the slowest ones decide the last stage. That applies to both fields, and less favourably to the one where the values agree (`last_cond.py`, L = 128, v = 10⁻² to 10⁻³): at r = −0.4 v falls by a factor e within 5–6 ℓ₀ and the mean lag χΛ is about 3 ℓ₀; at r = −0.5, h = −0.02 it is 4–5.5 ℓ₀ against 5–10 ℓ₀. So this argument alone does not explain the factor 1.5 at r = −0.4; its cause is open.
* Sec. 15 (and `status.json`): "Relaxations at fixed h are a less clean test and scatter more." They do not only scatter: at r = −0.4 they lie systematically above Λ, by a factor 1.5 (L = 128), and at r = −0.5, h = −0.02, L = 128 they agree with Λ at the same ⟨g⟩.

*Fix:* say in (a) that Λ depends on the place on the branch (r = −0.5: 0.28 in the middle, 0.45–0.6 at |⟨g⟩| = 0.45–0.55, there growing by about 0.05 per unit of ln(1/v), 1.2–1.3 at −0.6); compare (b) with Λ at the same ⟨g⟩ and v; in Sec. 15 replace "scatter more" by "at r = −0.5, h = −0.02 they agree with Λ at the same ⟨g⟩ (L = 128), at r = −0.4 F_s/v is 1.5 times larger; that v changes while avalanches last does not explain this alone".

---

## MINOR

**m1. Test 2, first paragraph: "nearly all motion is by jumps".** It contradicts the share 0.57 given two paragraphs later. On the graph I count 0.58–0.59 of the change of ⟨g⟩ in jumps at r = −2.1 (1.0·10⁵ sites, −0.4 < ⟨g⟩ < 0.4, c = 10⁻³ to 10⁻⁵). *Fix:* "about 60 % of the change of ⟨g⟩ is made by jumps, most of the rest is the smooth response to jumps of neighbours".

**m2. Test 2 (a): basis of the errors is not stated.** All rates use one graph and one noise sample (seed 51); the error is the scatter of 10 parts of the same run. *Fix:* say so. (The errors are fair: two other graphs of 10⁵ sites gave me τ₁ = 1.395, 1.423, 1.433, 1.431 for c = 10⁻³, 10⁻⁴, 3·10⁻⁵, 10⁻⁵ against 1.398(8), 1.426(3), 1.432(2), 1.434(1).)

**m3. Tests 2 (a) and 3 (a): the falling field is itself a smooth drive, and τ₁ does not see all of the delay.** By the argument of the text, the first region of every avalanche, which the field and not a jump brings over its threshold, has a delay with ln(1/c). At constant rate this adds to Λ a term of order (1/χ)·ln(1/v)/(2√(3g_c)) ≈ 0.4 (1/χ) ln(1/v). It is negligible in the windows used (1/χ ≤ 0.04), so the conclusions drawn there stand, but it is visible where avalanches are short. Own runs on two random graphs (r = −2.1, 10⁵ sites, 0.8 < ⟨g⟩ < 1.1, 1/χ = 0.35 and 0.37), F_s/v from the differences of successive rates: 2.25, 2.49, 2.68, 2.84 and 2.28, 2.52, 2.68 for v ≈ 5·10⁻³, 1.6·10⁻³, 5·10⁻⁴, 2·10⁻⁴, a growth of 0.14–0.21 per unit of ln(1/v) (expected 0.14), while τ₁ = 1.351, 1.389, 1.407, 1.416 and 1.346, 1.382, 1.401 saturates; the first form of (9.5) with this τ₁ and 1/χ₁ = 6J + dh_s/d⟨g⟩ gives 2.2 there. In the middle of the branch (|⟨g⟩| < 0.4, 1/χ = 0.03) the same code gives 1.58, 1.68, 1.66 for v ≈ 1.2·10⁻², 4.8·10⁻³, 2.1·10⁻³: no growth below v = 5·10⁻³, as the text says. In d = 3 the ends of the branch at r = −0.5 (table in M2) show a slow growth of 0.05–0.08 per unit. So "τ₁ tends to a constant. So there is no logarithm" is not a complete argument: τ₁, the lag behind the present neighbours, misses the slow start of a site together with its neighbours. At fixed field, the case that matters, there is no smooth drive, and there (b) shows directly that F_s/v does not grow. *Fix:* say after "So there is no logarithm" that this holds where most jumps are caused by other jumps, that the field adds the term above at constant rate, and that the direct evidence for fixed field is (b).

**m4. Test 2 (b): "gives 1.84 to 1.76 … 6 % above the measured values".** No script or stored output contains these numbers. 1.84 uses the delay at the slowest rate (1.457) for all times; with the delay of (a) at the actual v at ℓ = 32 (1.438) it is 1.81. I measured the delay in the relaxation itself (own code, one graph of 2·10⁵ sites, r = −2.2, h ≈ h_i): τ₁ = 1.36, 1.42, 1.43, 1.47 at ℓ = 32, 64, 128, 256, smaller than at constant rate at early times. With it the first form of (9.5) gives 1.72, 1.75, 1.75, 1.77 against the measured 1.728(9), 1.701(9), 1.703(20), 1.655(27): agreement within 3 % up to ℓ = 128 and 7 % at 256. *Fix:* quote τ₁ of the relaxation or say "5–7 %", and store the calculation.

**m5. Test 2 (b): "The time step of 0.1 makes τ₁ and F_s/v about 1.7 % too large, at all v".** Shown in the output for τ₁ only. For F_s/v halving the step gives −1.0 % at ℓ = 32 and −1.4 to −1.6 % at ℓ ≥ 64 in my run (same graph, two fields), i.e. an error of 2 to 3 %. *Fix:* "τ₁ about 1.7 %, F_s/v 2–3 %".

**m6. Test 2 (b), (c): finite size is not mentioned.** At r = −2.24 the static branch of 7 of the 8 graphs has a jump of 0.25–0.50 in ⟨g⟩ within one field step of 2.5·10⁻⁴ at its steepest point (expected for 10⁶ sites at the critical point, ∝ N^(−1/6)). So ℓ = 256 and 512 in (c), where ⟨g⟩−m_i = 0.29 and 0.19, lie inside it, and not only "the distances of the fields from the critical point" are felt there. The stored output also has values that the text leaves out without a word: F_s/v = 1.44(10) and 1.39(7) at ℓ = 512 (h₁−0.001), 1.53(4) and 1.34(12) at ⟨g⟩ = m_i, r = −2.24, δσ = −0.003 and −0.001. *Fix:* one sentence: why the table of (b) ends at ℓ = 256, and that the last two columns of (c) are affected by the finite size.

**m7. Test 3 (a): the evidence is stronger than the text shows, and one statement is slightly wrong.** The quoted errors at small c come from the static branch: its fields are 0.002 apart, F_s is 5·10⁻⁵ to 5·10⁻⁴, and the same branch is used for all rates, so the errors of a row are strongly correlated. The difference between two rates does not contain this error. r = −0.4, L = 64: [F_s(c)−F_s(c′)]/(v−v′) = 0.172(1), 0.162(5), 0.163(6) for (3·10⁻⁴,10⁻⁴), (10⁻⁴,10⁻⁵), (3·10⁻⁵,10⁻⁵), instead of 0.163(7), 0.17(2), 0.17(8). All rates together obey F_s = Λv + c₁v² with Λ = 0.161(2), c₁ = 1.1(1) for L = 64, Λ = 0.173(2), c₁ = 0.95(2) for L = 128, and Λ = 0.316(13), c₁ = 0.15(12) for r = −0.5 (middle of the branch). "It does not change within the errors from v = 0.009" holds for L = 64; for L = 128 the change from v = 0.0095 to 0.0032 is 0.0063(22), which is the term c₁v². *Fix:* add the fit or the differences.

**m8. Test 3 (a): "0.15 to 0.20 in bins of ⟨g⟩ of width 0.1" has no stored output.** I find 0.153–0.195 for L = 128, c = 10⁻⁴ (0.137–0.183 for L = 64), so it is right. *Fix:* store it (`ana` with one bin).

**m9. Test 3 (a): time step and tolerance are not discussed.** I checked them: see below, the effect is ≤ 1 %. *Fix:* half a sentence.

**m10. Test 3 (b), second bullet.** "By less than 10 % … from 3·10⁻³ to 3·10⁻⁴ at r = −0.5, h = −0.02, L = 128": the stored values are 1.23, 1.29, 1.34, 1.44, 1.25, a range of 17 %, with errors of 4–19 %. "1.7 times larger for L = 128": 1.5, 1.7, 1.9, 3.0, 2.9 for v from 3·10⁻³ to 3·10⁻⁴. *Fix:* "constant within the errors of 4–19 %", "1.5 to 1.9 times larger for v ≥ 10⁻³, 3 times at 3·10⁻⁴".

**m11. Test 3 (b), third bullet.** "v falls by a factor e within 0.3–0.7 ℓ₀, in the end about as ℓ⁻⁷": in `velocity_time.out` the first holds for ℓ = 4–6, later it is 0.9–1.5 ℓ₀; the local exponent is 7–8 for ℓ = 6–12 and 9.8 and 13 in the last two entries (L = 256). *Fix:* "for ℓ = 6 to 12 about as ℓ⁻⁷ to ℓ⁻⁸". (Sec. 12, "Away from the singularity", "up to ℓ = 16 is still less steep" than ℓ⁻¹² for the remainder, i.e. ℓ⁻¹³ for v: the last entry is not less steep.)

**m12. Random graph as a stand-in for d > 6.** The text names one difference (5ⁿ neighbours, unfavourable for the argument). A second one should be added: on the graph every site is bistable and the noise is strong, so there is no L1 regime; the local exponent comes from below (0.38) and the crossover from ℓ⁻² to ℓ^(−1/2) is seen only with infinite range (Test 1). This matters for the sentences in Secs. 8 and 13 that the late law "is seen" on the graph: the late law yes, the replacement of L1 by it no. Also "the exponent rises to θ = ½": it passes through ½ (0.45, 0.52, 0.6) without a plateau; the evidence is the agreement with the solution of (9.5), which the text gives.

---

## What I verified myself

* **Derivation of (9.5).** At a slowly changing field the lag of ⟨g⟩ behind the static branch is v⟨Sτ⟩/⟨S⟩, and F_s = lag/χ gives the second form; with ⟨g⟩ = f(h+J₀⟨g⟩)+τ₁v the first form follows with 1/χ₁ = J₀+dh_s/d⟨g⟩; n = J₀χ₁ makes them equal. 1/χ(ω) = 1/χ + iωΛ for a small oscillation on a steady fall (g cannot rise in (U), so a steady fall is needed). What is argued and what is assumed is clear: (9.5) and the statements on Λ carry [argument], the conditions on v are stated, and the use near d = 6 is labelled.
* **Logarithm.** u̇² = δ + 3g_c u² gives a delay ln(1/δ)/(2√(3g_c)). Overshoot density N(δ)/∫N and the condition ψ < 1 are right. The quotation from cond-mat/9711179 is literal (local copy, note on the velocity exponent).
* **Coefficient 0.224** is right: growth of the delay of one site by direct integration 0.38–0.40 per unit of ln(1/rate) (theory 0.390), share of jumps 0.575 by own quadrature, product 0.2243. My own simulation of the infinite-range model gives τ₁ = 1.665, 1.840, 2.028, 2.267 for c = 10⁻³ … 3·10⁻⁵ (text: 1.66, 1.84, 2.03, 2.27).
* **Exponents.** z−γ/ν = 0.44(23), 0.26(31), −0.06(40) follow from the two tables of cond-mat/9807336 (local copy) with errors as quoted. The laws (ln t)^(−1/2), slope |δσ|, width |δσ|^(−2/3) and the ε-terms in Sec. 8 are consistent with (9.5) and Sec. 13.
* **Test 2 (b), (c) from the stored files, own code.** F_s/v reproduced to the last digit; with linear instead of monotone cubic interpolation changes ≤ 0.4 % for ℓ ≥ 16; with every second field of the static branch ≤ 1.2 % for ℓ ≤ 256. So the static branch is sampled finely enough, and the 9 and 8 graphs are independent (separate seeds for graph and noise). Solution of (9.5) minus measured: −0.004, −0.002, −0.001, +0.002 up to ℓ = 256; with Λ = 1.6 or 1.8 it is −0.013 or +0.008, so Λ = 1.7 is fixed within ±0.05. Own procedure for the straight part at r = −2.24: slope 0.642(2), 0.615(7), 0.65(2), width 4.66(6), 4.85(16), 4.7(4), height 2.99(4), 2.99(11), 3.0(2) for δσ = −0.03, −0.01, −0.003; with the real static branch instead of the cubic (9.5) gives width 5.5, 5.3, 5.0.
* **Same law in both protocols on a graph** (own code, r = −2.2, 2·10⁵ sites, the same graph): at constant rate F_s/v = 1.83, 1.69, 1.64, 1.61 for ⟨g⟩ = 0.4, 0.2, 0, −0.2, at fixed field 1.68, 1.60, 1.61, 1.66 at ⟨g⟩ = 0.45, 0.27, 0.11, −0.05. So with mean-field avalanches only the single jump matters for the condition on v, as the text says; in d = 3 this is not so (M2).
* **Test 3 (a), own evaluation of the files:** the table is reproduced. With 1, 2, 4, 8, 16, 32 intervals F_s/v (r = −0.4, L = 64, c = 10⁻⁴) is 0.187, 0.187, 0.168, 0.163, 0.162, 0.162: eight are enough.
* **Time step and tolerance in Test 3 (a):** with a copy of the authors' code on sample 200 (L = 64, r = −0.4) F_s/v = 0.1906, 0.1912, 0.1916 (c = 10⁻³) and 0.1691, 0.1696, 0.1698 (3·10⁻⁴) for steps 0.1, 0.05, 0.025; tolerance 10⁻⁵ instead of 10⁻⁴: no change. An own solver (implicit, second order, double precision) on a 32³ sample gives for the differences between rates 0.2465 and 0.2005, the authors' code 0.2437, 0.1986 (step 0.1) and 0.2451, 0.1995 (0.05).
* **Control r = 0:** F_s/v² = 1.25, 1.25, 1.27, 1.47; the last value is at the limit of the tolerance (F_s = 1.5·10⁻⁶). It shows what is claimed: without jumps F_s ∝ v², and the numerical error of F_s is ~2·10⁻⁷, far below the F_s of the runs with jumps.
* **Stored analyses** of `graph_jumps.py ana` (both r) and `friction_rate.py ana` rerun: identical with the `.out` files.
* **Agreement between the passages.** Secs. 8 (first table, item 3), 12 ("Position", "Time scale", "Height"), 13 ("Late times…"), 14 (widest window: (E) 1.79 and (U) 1.49 at h = −0.5, 2.7 and 2.3 decades; row h = −0.5), 15, Summary, README and `status.json` agree with each other, with Sec. 9(vii) and with `phi_shift.out`, `window_rc.out`, `full_e.out`, except for M2 (Sec. 15, `status.json`). r_c from the pairs of sizes: −0.639, −0.641, −0.669 (recomputed from the table of J). One remark: for the same runs of (U) at r = −0.65, h = −0.2 and −0.12 Sec. 12 gives the widths 1.7 and 2.5, Sec. 14 2.1 and 2.9, because "within 20 %" refers to the largest slope in one and to the slope at ⟨g⟩ = 0 in the other; a word in Sec. 14 would help.

## Read only, not checked independently
Test 1 (unchanged); the runs behind `friction_*.npz` for r = −0.5 and −0.65 (only their evaluation); the simulations behind Secs. 12 and 14; the claims on the literature except the two local copies named above.

## Not checked
The simulation of the run L = 128, r = −0.5 (finished during this review; I only evaluated the stored file for M2) and any text written about it; d ≥ 5 on a lattice, App. A.5, all other sections. The findings refer to `solution.md` of 02:43 and `friction_rate.py`/`.out` of 02:38/02:44; the script and its output were changed by the author during this review.
