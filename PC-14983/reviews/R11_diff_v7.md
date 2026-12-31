# Referee R11: changes from version 6 to version 7 (`solution_v7.md`)

Status of this file: FINAL (VERSION 5; all points, including the FINAL version of the new numerical item 5 of section 6.4 of 21:09 UTC), 30 December 2026, 21:11 UTC (`date -u`).
Line numbers refer to `reviews/v7/solution_v7.md`.

## Result in numbers

FATAL 0, GAP 0, MINOR 7: three in the changes from version 6 to version 7 (M1–M3), four in the new numerical item 5 of section 6.4 (M4–M7). None touches the proof. Statement of the Theorem: unchanged.

State of the repairs at 21:11 UTC: M4–M7 were found in version 1 of item 5 (20:40 UTC) and are repaired in its FINAL version (21:09 UTC); I checked the repaired text. M2 and M3 are repaired in `code/check_algebra.py` of 20:26 UTC: I read the new asserts (they are the right identities) and ran the program in a copy (7 s, 27 PASS, output identical to the log). M1 concerns the text of version 7, where it is open; in the working text `solution/solution.md` this sentence already has the proposed form (I looked only at this one line, see the end of this file).

## Issues

**M1 (MINOR, section 4.2, proof of Proposition 5, step (4), line 469, new example in reversed time).** The example speaks of the levels of w' and w'_2. These letters are defined only later, in the first
paragraph of the proof of Proposition 6 (line 479), and they are not in the index of notation. In Proposition 5 only w and w_2 are defined.
*Repair:* "(Example l=(3,1,4), reversed time, up to 𝓔: the incoming separatrix w' of I' along S_2→I' has the levels …; the other one, w'_2, along S_1→I', has the level η/2 …)".

**M2 (MINOR, section 6.4, item 1, line 588).** It is said that `check_algebra.py` checks the algebraic identities "in the proofs of Lemmas 4, 6, 8, 10, 11". For Lemma 4 the program checks only the first of the
two symmetries used under *Other cases*, (x,t)→(d−x,−t). The second one (y→−y: n_p(c), n_q(c) → −n_p(−c), −n_q(−c), h˙_i changes its sign) is not in the program (only the mirror symmetry of v* in 1.1 is).
The identity itself is correct (checked exactly in `scratch_J/j_lemma4.py`).
*Repair:* add these asserts to `check_algebra.py`, or write "Lemma 4 (first symmetry)".

**M3 (MINOR, not in the text: `code/check_algebra.py` line 185, `check_algebra.log` line 22).** The message for Lemma 8 still uses the old names of the saddles: "(J(A_3),J(A_2),J(A_1))".
*Repair:* V_3, V_2, V_1.

**M4 (MINOR, new item 5 of 6.4, sentence after the table: "and 1.9862 in (b)").** Wrong last digit. `sp_b.log` has phi = 1.986251 (and 1.9863 in the final table of the program); my own computation at an independently computed point gives 1.98625075. This rounds to 1.9863
(1.9862 results if the two logarithms rounded to six digits are divided).
*Repair:* 1.9863.

**M5 (MINOR, new item 5 of 6.4, sentence before the table: "In the approximation ln(1/𝒫(s))=λ ln(1/s)+const the differences … form a geometric progression").** This approximation alone does not give the claim: by (3) in the proof of
Proposition 6 the recursion is x_{j+1}=𝒫(x_j−ε), so ε has to be neglected against x_j, j<n, as well. The effect is visible in the table: it changes the second ratio of (a) by about +2.2·10^{−4}, which is the whole difference between 1.3238 and 1.3236.
*Repair:* "… +const, and neglecting ε against the earlier intersections x_j (j<n), the differences …".

**M6 (MINOR, new item 5 of 6.4, first sentence: "computes a point α_0 of Σ").** For α_0∈Σ the second parts of (S2) and (S3) are needed too (w_2, w'_2 tend to an antisaddle or to a closed orbit not surrounding I, I'). `run_sparkling.py` does not follow w_2 and w'_2 and the
item does not mention them (item 4 has the column "other separatrix"). The statement is true: I followed both in (a) and (b), they are trapped in f_23 and f_12 (`scratch_J/j_w2.py`).
*Repair:* add this test to the program and the words "w_2 and w'_2 are trapped as in item 4", or say that they were not followed.

**M7 (MINOR, new item 5 of 6.4, description of the computation).** Four imprecise places: (i) "The computation uses 620 and 800 bits": only α_0 and the walks at α_0 do; the single values use 211–595 bits in (a) and 287–800 bits in (b). Repair: "at most 620 and 800 bits".
(ii) "confirmed … the two exponents": the text calls λ(v) of a saddle exponent, there are six; meant are λ(γ), λ(γ'). (iii) For (b) it is not said which nine parameters are varied (not the nine monomials of item 4, but nine orthonormal directions in the space of the 15 coefficients β_k,
stored in `local_0.05_0.1_1.5_1_1.7.json`). (iv) The logs and data files are not named, and those of the second program exist only in `/tmp/vs/`. Repair: store them and name `sp_a.log`, `sp_b.log`, `sp_a.json`, `sp_b.json`, `verify_sparkling.log`.

## Verdict for every change

| no. | place (line) | change | verdict |
|---|---|---|---|
| 1 | 0, (E2)/(E3) (12, 14) | typography; derivation of (E3) moved to 6.2, reference "proof in 6.2" | CORRECT |
| 2 | 0, class (16) | f_i=y−c_ix² | CORRECT |
| 3 | 0, after the Theorem (39) | "In the words of the question …" | CORRECT; follows from (i)–(iii). "Not constant on any nonempty open subset": apply the proof of (ii) at (α_*,O_*): adding v*[c,l']−v*[c,l] in the coordinates of (A) at O_* keeps (α_*,O_*) and changes l to l' |
| 4 | 0, Idea (41) | "from inside (onto γ' in negative time)" | CORRECT, agrees with (S2), (S3) |
| 5 | index (62) | ξ_i, V_i, 𝔍_p, 𝔍_q | CORRECT; all entries of the index compared with the places named |
| 6 | 1.1 (71) | F'(c_i)=−2LG(c_i)/l_i | CORRECT |
| 7 | 1.2 (90) | O_*=g_*^{−1}(0) | CORRECT |
| 8 | Lemma 2 (104) | "through a point ≠O" | CORRECT and necessary for α=0 (ρ=0) |
| 9 | Lemma 3 (114, 116) | "the index is between −2 and 2" | CORRECT; same as the use in 3.2 (index ≤2) |
| 10 | 1.5 (120) | "used only in the proof of Lemma 9, for the case …" | CORRECT; all uses of "elliptic" and of 1.5 searched: only Lemma 9 (3), cases (β), (γ) |
| 11 | 2.1 (154) | plan of (2.4)/(2.9); two examples of coefficients | CORRECT; the orders were recomputed for all 15 monomials, x³ in P̃: −2da_1(0)+d²a_1'(0), x² in Q̃: d²s_2 |
| 12 | 2.2 (163–183) | E_i→ξ_i; "c stands for y/z …" | CORRECT; (2.5)–(2.7) and all equivalences ξ_i>0⇔… rederived |
| 13 | Figure 2 and caption (193) | ξ, "table" | CORRECT; figure compared with (2.8), the table and the orders at p, q; the program run in a copy gives the identical file |
| 14 | Lemma 4 (196–214) | table instead of lists, order of the sentences, ξ | CORRECT; table recomputed from 2.2 (3101 and 3130 random examples), case analysis repeated from the table (none survives) |
| 15 | Lemma 4, *Other cases* (216) | ξ | CORRECT; both symmetries checked exactly |
| 16 | end of 2.3, (2.9) (220–222), 2.4 (225, 239), 2.5 (252) | ξ, "we have", "the eigenvalues", comma | CORRECT; S_e(c_i)=S(c_i)/d and the eigenvalues recomputed |
| 17 | 3.2 (279) | reason for the index +1 | CORRECT; not circular (hyperbolicity is shown before, from Lemma 3); the formula is in the next subsection, which is said |
| 18 | Lemma 8 (285–299) | A_i→V_i | CORRECT, no old letter left |
| 19 | Lemma 9 (301–314) | A_i^k→V_i^k; "Plan of (4), (5)" | CORRECT; the plan agrees with (4), (5) |
| 20 | 3.5 (345, 347) | 𝔅_p→𝔍_p | CORRECT; dimension 2+2=4 |
| 21 | 3.5 (355) | 12=1+1+1+3+3+3; meaning of the coordinates | CORRECT; agrees with step (4) there (𝐓' is locally a graph over (d,ε_p,ε_q)) |
| 22 | Lemma 10 (359) | "cofactor", "Melnikov integral" | CORRECT |
| 23 | Prop. 4 (404) | wording | CORRECT |
| 24 | Prop. 5 (3) (467) | example of levels, l=(3,1,4) | CORRECT; recomputed from (a)–(c): η,η,η,5η/2,5η/2,3η/2,3η; w_2: η/2 three times |
| 25 | Prop. 5 (4) (469) | example in reversed time | numbers CORRECT (η,η,η,2η,2η,5η/4,7η/4; w'_2: η/2); CORRECT AFTER REPAIR M1 |
| 26 | Prop. 6, (F2) (483) | reason for ℛ_0(α)⊂int 𝒦 | CORRECT (𝒦 is near γ, so the annulus between 𝒦 and γ is in the basin of γ; a limit set cannot meet the transversal curve 𝒦) |
| 27 | Prop. 6 (1) (495) | meaning of the sign of ε | CORRECT; agrees with (2), (3), (5) there |
| 28 | Prop. 6 (3), (4) (504, 506) | wording | CORRECT |
| 29 | 5 (518) | N_1→N_* | CORRECT; removes a double meaning (N_1 is a monomial field) |
| 30 | end of 5 (526) | order of the choices | CORRECT; agrees with Lemma 12 and with *Smallness conditions* in 6.1 |
| 31 | 6.1 (537), 6.3 (581) | determinant ±2774 | CORRECT; recomputed: ∓2p_1(p_1²−4Lp_2) with p_1=−19, L=8, p_2=9; exchange of two rows changes the sign |
| 32 | 6.2 (573) | proof of (E3) | CORRECT (sentence by sentence, see below) |
| 33 | 6.3 (585) | the two antisaddles, "ten examples, including the position of the four antisaddles" | CORRECT; both recomputed by own programs |
| 34 | 6.4 item 1 (588) | exact description of the programs | CORRECT AFTER REPAIR M2 (made in the program, so the sentence of the text is now right); all other parts of the list compared with the programs |
| 35 | 6.4 item 3 (590) | "N_k runs through all 15 monomial fields …" | CORRECT; agrees with `check_double_eye.py` (12+3=15 unknowns) |
| 36 | 6.4 item 4, table (606) | 10^{−44.4} | CORRECT; agrees with `hp_c.log`; the other entries of the table also agree with the logs and the predictions were recomputed |
| 37 | 6.4 new item 5 | numerical illustration of Propositions 5, 6 | version 1: CORRECT AFTER REPAIR M4–M7; FINAL version: CORRECT; details in the last section |

## The proof of (E3) in 6.2, sentence by sentence

1. H_0(O)=Õ: from the definition; the remark in parentheses is right (H_0^{−1}(Õ) is a singular point of v_0 in the domain, hence O).
2. Statement on **H**^{−1}(𝒱): continuity of **H** at (0,O), **H**(0,O)=(0,Õ), **H** defined near (0,O). Right.
3. 𝒰_α=H_α(U) is open (invariance of domain). H_α^{−1}(Õ) exists, because the image of H_α is a neighbourhood of Õ, and tends to O by the continuity of **H**^{−1} at (0,Õ). So Õ∈𝒰_α for small α. Right.
4. For large n x̃_n∉𝒰_{α_n}: otherwise, along a subsequence, (α_n,H_{α_n}^{−1}(x̃_n))→(0,O) would be in 𝒱. Right.
5. Along the segment, up to the first point b_n outside the open set 𝒰_{α_n}, the preimage leaves every compact C⊂U: otherwise b_n∈H_{α_n}(C)⊂𝒰_{α_n}. Right.
6. y_n→Õ, but H_{α_n}^{−1}(y_n) stays outside a fixed compact neighbourhood of O: contradiction to the continuity of **H**^{−1} at (0,Õ). Right.
The result is (E3) for **H** restricted to U, which is the form used in section 5.

## Letters

Old letters: no contact number E_i, no saddle A_i, no 𝔅_p is left in the text (E_1,…,E_4 are the connections of 4.1, E_z the local algebra of 1.5, A_1, A_2 the numbers (0.2), 𝔅 only the box of 2.1).
New letters: ξ_i and 𝔍_p, 𝔍_q have one meaning. V_0 is a family (Theorem (i), 1.2), V_1, V_2, V_3 (V_i^k) are points only in Lemmas 8 and 9; there is no place where both occur, so I do not count this as an issue.
N_* occurs only in section 5. Figure 2 and the index agree with the text.

## Theorem and strength of the claims

The diff contains no change in the Theorem (lines 35–37); its statement is unchanged. No claim of the text is stronger than before: the new paragraph after the Theorem restates (i)–(iii);
"one in each bounded face" in 6.3 is more explicit and is verified; the description of the programs in 6.4 is now weaker and more exact.

## What I recomputed (scripts in `reviews/scratch_J/`)

* Copies of `check_algebra.py`, `check_example.py`, `check_three_parabolas.py`, `check_graph.py`, `check_T_combos.py`, `check_melnikov.py`, `check_dulac.py`: all pass (1–7 s), the output is identical to the logs.
  `make_figures2.py` in a copy: Figures 2 and 3 identical to the files of version 7.
* `j_lemma4.py`: table of Lemma 4 from 2.2, comparison with the table in the text, case analysis, both symmetries (exact), orders of the 15 coefficients in 2.1 (exact).
* `j_levels_example.py`: examples of levels (exact rational), reference levels in reversed time, determinant of (B), antisaddles, invariant parabolas and resultant of the example in 6.3 (exact).
* `j_doubleeye.py`: independent computation of the double eye: the table of item 3 in 6.4 (d=0.02, 0.05, 0.1) and the limit ratio 1.9865 for l=(3/2,1,17/10), d=0.05.
* `j_item5.py`, `j_model_a.py`, `j_model_b.py`, `j_ode.py`, `j_a1.py`–`j_a3.py`, `j_b0.py`–`j_b5.py`, `j_neg.py`, `j_last.py`, `j_w2.py`, `j_phi_b.py`, `j_m5.py`: item 5, see the last section.
* `j_antisaddles.py`: the ten examples of 6.3: nine arrows, exponents, ten singular points, one antisaddle in each of the four discs.

## Not verified

* That the list of changes is complete (version 6 was not to be read).
* The item numbers of the definition in [GI] (items 2, 3, 4), quoted in section 0 and 6.2 (unchanged from version 6; the source was not among my files).

## New item 5 of section 6.4

Checked: `reviews/v7/item5.md`, first VERSION 1 (preliminary, 20:40 UTC), then the FINAL version (21:09 UTC). Verdict for version 1: CORRECT AFTER REPAIR M4–M7. **Verdict for the FINAL version: CORRECT; no issue left.**

**Changes from version 1 to the FINAL version** (word by word comparison, each change checked)

* 1.9862→1.9863 (M4); "and if ε is neglected against the distances from E at the earlier turns" (M5); "a point α_0 at which the nine gaps have the values prescribed …" and later "it also shows that w_2 and w'_2 are trapped in f_23 and f_12, so that α_0∈Σ" (M6); "at most 620 and 800 bits", the nine orthonormal directions, "the numbers ln λ(γ), ln λ(γ')", names of the logs and data (M7). All right.
* Table: new eighth value 371.90 and sixth ratio 1.4214 in (b). All 27 values, 19 ratios, 4 limits, φ(α_0) and A_1/A_2 were compared with `sp_a.json`, `sp_b.json` by a program (`j_item5_final.py`): all roundings right.
* Second program: `verify_sparkling.log` contains exactly the runs named in the text (two of the new kind "sigma" for (a) and (b); ε_1, ε_2, ε_3, ε'_1, ε'_2, ε'_4 of (a); ε_1, ε'_1 of (b)), all with PASS. I read the new mode and ran it for (a) in a copy (160 bits, 15 s, PASS). Its positions of w_2 and w'_2 on I'→I agree with those of my own program in (a) and (b).
* `run_sparkling.py` was changed at 21:10 UTC; comparison with the version I had read: only the description at the top (w_2, w'_2 are not followed there but in `verify_sparkling.py`; running times 16 and 62 minutes, agreeing with the logs: 924.8 s, 3740.7 s). Right.
* The comment at the beginning of `item5.md` must not be copied into the text; the old item 5 becomes item 6.

That the item is not part of the proof is said in its title; the item is not used anywhere in sections 0–5 (they are complete without it). Moving the figures to item 6 breaks no cross-reference.

**Sentence by sentence (the last column refers to version 1; in the FINAL version every row is CORRECT)**

| statement | check | verdict |
|---|---|---|
| α_0 "as in item 4", w and w' followed | program read; same nine conditions (x_1, x_2, y_1, z_1) as in the proof of Prop. 5 | CORRECT AFTER REPAIR M6 |
| E_1,…,E_4 kept, gap ε of E on I→S_1, sign as in Prop. 6 | ε>0 puts the incoming separatrix of S_1 on the side of int γ, as in (1) of the proof of Prop. 6; the other eight conditions stay fixed | CORRECT |
| ε_n, ε'_n: w, w' is a connection after n turns | program: x_n(ε)=ε on I→S_1, resp. on S_2→I' converted to the gap on I→S_1 | CORRECT |
| (a), (b): data of the examples, η=30, 60, d=0.05 | equal to the json files; sides of the triangles in (b) between 0.096 and 0.192, so "size 0.1" is right as order of magnitude (as in item 3) | CORRECT |
| 620 and 800 bits; residuals 10^{−179}, 10^{−231} | logs: −179.4, −231.2 | residuals CORRECT; bits: M7 (i) |
| walks of w, w' are those of γ, γ' | logs; own integrator: (a) and (b), see below | CORRECT |
| different sides for ε_n(1±10^{−6}), ε'_n(1±10^{−6}) | "True" in the logs for all 15 values of (a) and all 12 values of (b) | CORRECT |
| ε=−ε_1: walks kept during four turns | logs of (a) and (b): True, True. Both also recomputed with my own integrator (`j_neg.py`; (b) before the log was complete): true for w and w' in (a) and in (b) | CORRECT |
| geometric progression | x_{j+1}=𝒫(x_j−ε) | CORRECT AFTER REPAIR M5 |
| table: 26 values, 18 ratios, 4 limits | recomputed from logs and json (`j_item5.py`); all roundings right | CORRECT |
| φ(α_0)=2.3395, A_1/A_2=2.3396, 1.9865 | 2.339490; 2.339589; 1.9865 (`j_doubleeye.py`) | CORRECT |
| φ(α_0)=1.9862 in (b) | 1.98625075, both from `sp_b.json` and from my own point; the program's own table prints 1.9863 | WRONG in the last digit, M4 |
| ν, ν' have the ratio φ only in the limit | (4.6), (4.7); e.g. ν=4, ν'=10 at ln(1/ε)=256.04 in (a) | CORRECT |
| second program confirmed α_0, …, ε_1, ε_2, ε_3, ε'_1, ε'_2, ε'_4 of (a) | program read; its six logs end with PASS for exactly these values, residuals at α_0 10^{−53} to 10^{−71} | CORRECT; wording M7 (ii), (iv) |

**Recomputed for item 5 (own integrator with Arb balls and Newton's method for the power series; own saddles, separatrices, Jacobians; other library and other algorithm than the programs of the author)**

* (a), at the stored α_0 (540 and 570 bits, `j_neg.py`, `j_last.py`): −ln(distance of w from E on I→S_1) at turns 0–5: 17.396, 26.511, 44.074, 77.914, 143.112, 268.731; of w' on S_2→I' at turns 0–10: 20.0, 24.969, 31.549, 40.258, 51.785, 67.041, 87.234, 113.961,
  149.335, 196.155, 258.124. All equal to `sp_a.log`; all walks are the cycles of γ, γ'. The ratios of the differences are 1.92672 and 1.32356 = λ(γ), 1/λ(γ').
* (a), values on *another* curve in 𝐃 through α_0 (only the coefficients of 1, x, x², y, xy vary; `j_a3.py`): −ln ε_1=26.511464, −ln ε_2=44.074486, −ln ε'_1=22.889111, −ln ε'_2=29.467765; table: 26.511598, 44.074486, 22.889115, 29.467770. The differences (≤1.4·10^{−4}) have the size to be expected for another curve.
* (b): field rebuilt from the formulas of item 3 (equal to the stored coefficients up to 2·10^{−16}); own point of Σ (residual 10^{−103}); ln λ(γ)=0.6984372, |ln λ(γ')|=0.3516360, φ=1.98625075; distances (400 bits) of w at turns 0–3: 32.056, 49.104, 83.382, 152.301; of w' at turns 0–4: 40.0, 48.934, 61.633, 79.683, 105.339;
  −ln ε_1=49.104101, −ln ε_2=83.382018, −ln ε'_1=48.791281, −ln ε'_2=61.490132 (on another curve in 𝐃). All agree with `sp_b.log`.
* (a) and (b), ε=−ε_1: point of 𝐃 with this gap, w and w' followed over four turns (25 sections each): both keep their walks.
* (a) and (b): w_2 stays in f_23, w'_2 in f_12, on the side of the separatrix of I (I') away from E, moving monotonically away from it.
* M5: the model x_{j+1}=C(x_j−ε)^λ gives for the first differences of ε'_n in (a) the second and third ratio 1.323783 and 1.323583 (table data: 1.323785, 1.323583; λ(γ')^{−1}=1.323560) (`j_m5.py`).
* Limit (3.2) for (b): residues (1.57813, 1, 1.789) at p, (1.61385, 1, 1.81958) at q, ratio 1.9865.
* (b), n=8: predicted by me from n=6, 7 and λ(γ')^{−1} before the value was in the log: 371.90; log: 371.900040.

**Not verified for item 5:** The values ε_n and ε'_n with n≥3 were not recomputed as roots, but only through the distances at α_0 listed above (from which they differ by a constant and by terms of the size shown in M5), in (b) for w' only up to n=4 and for w up to n=3;
the remaining values of (b) (w: n=4; w': n=5,…,8) were compared with the log and with the recursion only.

## Files read outside the list of the brief

* `/tmp/vs/*.log`: logs of the second program, at the place named in the header of version 1 of `item5.md` (they are now in `code/verify_sparkling.log`).
* One line of `solution/solution.md` (step (4) of the proof of Proposition 5), only to see whether M1 is still open. I did not check the working text; whether all repairs and item 5 were inserted correctly there has to be checked separately.
