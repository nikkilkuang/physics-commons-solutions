> AI review by a fresh-context subagent of the same model as the author (Claude Opus 5.6), written during the run; not independent, not human. (Header added by the submitter; the changes to this file are listed in `EDITS.md`.)

# Review 6a (logic, analysis, wording, claims) of PC-006469, frozen copy in scratch/review6

Start 2027-01-01 09:03:50 UTC, end 2027-01-01 09:21:15 UTC (both from `date -u`).
Scripts: `scratch/r6a/` (`memb.py`, `memb2.py`, `cmp.py`, `fits.py`, `corner.py`, `m1.py`, `ric.py`, `scan.py`).
I formed my own view of Secs. 0–6 before I opened `review5a_final.md`. Numbers against data are the task of the second reviewer; I checked only those that carry an argument.

## 1. Verdict

**In substance the claim field is justified. For the text as it stands it is not yet: four passages must be corrected first (M1–M4).** All four are corrections of wording. None needs a new computation and none changes the sign of the conclusion. I found no fatal error.

After M1–M4 this claim field is right: "Partial result: lemmas under stated gas assumptions, leading-order matched asymptotics, and numerics without rigorous error bounds. Not a proof."

Answers to the special questions:
- **(6.4)** is correct, and so are all formulas around it (re-derived, Sec. 4 below). It bounds membranes only, not strings or rings.
- **Merger at Ω₂=1.15 but not at 1.2:** supported by E_in. It is *not* supported by the fits, which the text presents first (M1).
- **Supremum for two spins:** it is clear everywhere (Sec. 0, README, 6.6, 6.7, 6.8) that this is an extrapolation. The argument is fair in outline, but four conditions behind "0.85 (0.76–0.88)" are missing (S1).
- **Placeholders:** no text between @ signs. One temporary sentence is left in the README (m1).

## 2. Findings

### FATAL
None.

### MUST FIX

**M1. Sec. 6.6, "The cold end for Ω₂ ≤ 1.15: merger with the axis", and the entry "none" for Ω₂=1.2 in the table: the merger fits are misdescribed, and what they give at Ω₂=1.2 is not told.**
Text: "f−f_K, the distance of the string from the Kerr membrane with the same (κ,Ω₂), goes to zero at a finite κ*(Ω₂) like (κ−κ*)^p." Table, column "merger κ*: fits; E_in → 0", row 1.2: "none".
- For Ω₂=1.1 and 1.15 no computed string has a membrane with the same (κ,Ω₂) (0 of 18 and 0 of 17). By the text's own values κ_max=0.354 and 0.245, while the coldest strings have κ=0.370 and 0.277. So for no computed string at these Ω₂ can f−f_K be formed, let alone be seen to go to zero. On these two Ω₂ and on the two runs at fixed κ the estimate for two spins rests. The code (`limit_table.py`, `merger()`) fits f=f_K(r*)−Se_K(r*)(κ−κ*)/2π+C(κ−κ*)^p with (κ*,f_K,Se_K) on the curve of membranes. The merger is an assumption of the fit.
- For Ω₂=1.2 the code leaves the fits out by hand (`MERGE=1.15`). I ran them with the author's function and his rule (κ*>0, error below 1.5 %). All solutions: 12 of 24 fits are accepted, κ*=0.10–0.13, S/S*=0.78–0.80; the other 12 have κ*<0 and, for the four coldest strings, about seven times smaller residuals (7·10⁻⁴ against 5·10⁻³). Strings with κ error < 10⁻³ (coldest κ=0.198): 14 of 24 are accepted, κ*=0.11–0.14, although E_in of the colder strings (down to κ=0.157) shows no approach to the axis.
- So the same fits give a merger also where E_in shows none. What decides is E_in, and that evidence is good: E_in² falls with slope 2.2 per unit of κ at Ω₂=1.15 and levels off at 1.2. In the author's favour: at Ω₂=1.15 the best fit has a residual of 1.4·10⁻⁴, 35 times better than any fit with κ*>0 at 1.2.
- *Fix:* give the fitted formula. Say that for Ω₂=1.1 and 1.15 there is no membrane at the κ of the computed strings, so that the merger is assumed in the fit and supported by E_in. Replace "none" by "not used (see text)" and add: "At Ω₂=1.2 half of the same fits would give κ*=0.10–0.14, with larger residuals than fits without a merger; E_in levels off, so I see no sign of a merger down to κ=0.157."

**M2. Sec. 6.4, "Toward Ω₁=1 along the maximum": a false statement.**
Text: "At equal (κ,Ω₂) these rings lie above the limit strings of 6.6 (0.733 against 0.708 at κ=0.204, Ω₂=1.2), so the limit is approached from above".
- "These rings" are the maxima for Ω₂=0, 1 and 1.2. The statement holds for 1.2 only. From the stored data, ring against string at the same (κ,Ω₂):

| Ω₂ | κ | ring at the maximum (Ω₁) | limit string |
|---|---|---|---|
| 0 | 0.919 | 0.623 (1.1) | 0.671 |
| 1 | 0.571 | 0.633 (1.1) | 0.648 |
| 1.1 | 0.380 | 0.696 (1.03) | 0.720 |
| 1.15 | 0.314 | 0.702 (1.03) | 0.711 |
| 1.2 | 0.204 | 0.733 (1.019) | 0.709 |
| 1.25 | 0.163 | 0.695 (1.05) | 0.637 |

- It matters. If the limit were approached from above at Ω₂=0, the computed ring at κ=0.857 (0.679) would be an upper bound of the limit there, in contradiction to the estimate 0.73.
- *Fix:* "For Ω₂ ≤ 1.15 the rings at the maxima lie below the limit strings with the same (κ,Ω₂) (e.g. …), for Ω₂ ≥ 1.2 above them (0.733 against 0.709 …)." Then "For Ω₂ ≥ 1.25 it is different" must say what differs: the largest value lies at finite Ω₁.

**M3. Sec. 6.5, Coverage (i), and Sec. 6.3, "Does J₁ grow on both sides?": the test of the assumption of Lemma 5 is reported as more than it is.**
Text 6.5: "gives a minimum of J₁ inside the computed range for E=0.35–3.5, with J₁ growing on both sides down to κ/Ω₁=1.07".
- False at E=1: `check_monotone.txt` has "1.070 (end of the range)" there and lists only E=0.35, 0.5, 2, 3.5.
- At these four energies the minimum is at κ/Ω₁=1.103, 1.074, 1.077, 1.085 and the range ends at 1.070. The cold side is tested over 0.4–3 % in κ, which is no real test. At all other energies the cold side is not reached at all.
- Sec. 6.3, "growing monotonically on both sides of the fold for all 13 energies … 0.83 for E=200–300": the minimum is at 0.850 and 0.854, the range ends at 0.826. Above E=250 one stored ring lies below κ/Ω₁=0.84.
- *Fix 6.5:* "for E=0.35, 0.5, 2 and 3.5; at E=1 and E ≥ 5 the smallest J₁ is at the coldest solutions. The range ends 0.4–3 % below the minimum, so growth of J₁ on the cold side is an assumption for all Saturns." *Fix 6.3:* add "(the fold is at 0.83–0.85, so for E ≥ 200 the cold side is practically untested)".

**M4. README, result paragraph: a false sentence. It was part of the old M6 and is still open.**
Text: "In addition every ring found here has Ω₁ > 1".
- Sec. 4.1 reports the author's own helical ring with Ω=(0.99678,−1.00650), so Ω₁<1.
- *Fix:* "every ring in a rotation plane found here has Ω₁ > 1 (for fat rings this is an input of the code, see Limitations), and every helical one has at least one |Ω_i| > 1".

### SHOULD FIX

**S1. Sec. 6.6, "Supremum of the limit", 6.7(1), Sec. 0: what the value 0.85 (0.76–0.88) for two spins depends on.**
- (a) 6.7(1), "about 15 % (at least 12 %)", reads like a bound. (6.4) bounds membranes, not strings or rings, and the line of mergers is extrapolated. Write "about 15 % (12–24 %)". In 6.6 write "no *membrane* can have more than 1/Ω₂".
- (b) The upper end 0.88 assumes that beyond the merger the ring follows the membranes with r<r* at *every* Ω₂. The text discusses the other case at Ω₂=1.15 only ("not above 0.87"). At Ω₂=1.1 the membranes reach 0.91, and for Ω₂ ≤ 1 they come arbitrarily close to 1. Say that r<r* is supported by the finite rings at Ω₂=0 and carried over by continuity [A].
- (c) The strings behind the estimate are less accurate than the rings. With the cut used for the rings (κ error < 10⁻³, ξ² < 0.01) the largest ratio of a limit string is 0.677 (0.631 for one spin). With κ error < 10⁻³ alone it is 0.7225 (QT115, ξ²=0.15). The two 0.749 have ξ²=0.9 and 2.6, the 0.758 has ξ²=10. Give these numbers, so that the reader sees the length of the step to 0.85. (In the author's favour: QT115 repeats one string on a finer grid, and S/S* changes by less than 10⁻³.)
- (d) 0.85 is the supremum of the *limit*, not of the family. For Ω₂ ≥ 1.2 rings at finite Ω₁ lie above the strings with the same (κ,Ω₂), by up to 0.08. Say that you assume that no ring at finite Ω₁ exceeds the limit value, and cite the estimate "at most 0.75" of 6.4 (I get 0.744–0.746 for that line).
- (e) Sec. 0, "for Ω₂ up to about 1.17": this is the last extrapolated point (κ=0.16), not the end of the line. The author's three points continued linearly reach κ=0 at Ω₂ ≈ 1.20, where the membrane has 0.83. Write "up to some Ω₂ between 1.165 and 1.2".
- In the author's favour, and worth adding: the strings' own S/S* extrapolated in Ω₂ to the axis gives 0.80–0.81 at (κ,Ω₂)=(0.213,1.155) and 0.815–0.825 at (0.16,1.165), against 0.82 and 0.83 for the membranes there.

**S2. README ("at least 26 % for all computed solutions"), 6.7(1) ("26 % for the computed solutions"), Sec. 0 table.** Limit strings are computed solutions too, with 0.749 (0.758), i.e. a margin of 25 % (24 %). Write "for all computed rings and Saturns", and give 0.749 in Sec. 0 next to 0.733.

**S3. Sec. 6.6, "Kerr membranes [P] … (6.3) gives exactly S/S*_K=2r/(1+r²)": one step of the proof is missing.** (6.3) requires J₁ ≥ (1−b²)³D²/(π(1+b²)). The text checks this for the strings only. It is not automatic: for r=0.2, b=0.5 it fails (there κ<0).
*Fix:* "For a membrane J₁ divided by this bound is 4r²(1+b²)/((1+r²)²(r²+b²)). The condition is linear in b²; it holds at b=0, at κ=0 (b²=2r⁴/(1−r²), where 4(1−r²+2r⁴)−(1+r²)³=(1−r²)²(3−r²) ≥ 0) and, for r² ≥ 1/2, at b=1 (8r²−(1+r²)³=(1−r²)(r⁴+4r²−1) ≥ 0). So it holds for all membranes with κ ≥ 0."

**S4. Sec. 0 and README, Saturns for Ω₁ → 1: "about 0.6 expected".** This is 0.8·0.73, for Ω₂=0. The row covers two spins as well, and the same scaling gives 0.81·0.85 ≈ 0.69. (At Ω₂=1, Ω₁=1.12 the Saturn has 0.499, the ring about 0.62 by interpolation between Ω₁=1.1 and 1.15: factor 0.80.) Write "about 0.6 for Ω₂=0 (about 0.7 with two spins)".

**S5. Limitations that matter but are not visible in Sec. 0 or in the README.**
- Local residual (6.2(3)): 2–5 % of R_ab at the record ring, up to order one (79 %, 120 %) at some cold rings and Saturns. Missing in both.
- Disagreement with arXiv:1412.5680 on the limit Ω₁ → 1, on which the value 0.73 rests. It is in the README but not in Sec. 0.
- 6.2(6): the coldest published ring is not reproduced at its κ (0.50 against 0.6), "I cannot explain this difference". Missing in both.
- The first law with one term per horizon is assumed in AdS [A]. Sec. 0 item 1 and the README table name only the gas assumptions.
- Two spins: a line predicted from its neighbours is off by up to 11 % (6.4). This is harmless against 26 %, but Sec. 0 and the README claim the families between the lines "by interpolation" without a number.

**S6. Sec. 6.6, "Inner radius": the definition is not what is computed, and "grows again" is weak.**
- Text: "E_in := lim √(Ω₁−1) ρ_in, where ρ_in is the radius at which AdS₅ has the same proper distance from the centre". The text itself says A → 1.05–1.08 far inside. Then this limit is not finite, it grows like (Ω₁−1)^{−(√A−1)/2}. The code divides by A(Y=0). *Fix:* print the formula from the header of `limit_inner.py`.
- "a flat minimum of 0.48 at κ=0.19 … and grows again": two runs at the same κ=0.190 give 0.483 and 0.502, as large a difference as the whole rise. Write "levels off at 0.48–0.50 (different runs differ by 4 %)". This is enough for "no merger down to κ=0.157".

**S7. Sec. 6.4, corner of small κ: "So at Ω₁=1.05 the largest ratio over all Ω₂ and κ is about 0.70."** This rests on two solutions (Ω₂=1.246 and 1.24 at κ=0.187), and the ratio still rises at the last one. Along the ridge it also rises: 0.684, 0.692, 0.695 at Ω₂=1.2, 1.24, 1.25. Write "I estimate … about 0.70 [A]".

**S8. Sec. 6.4: "So S² rotation changes neither the sign of S*_K−S nor, much, its size."** True for the computed lines. In the limit the text's own estimates give a margin of 15 % instead of 27 %. Add "on the computed lines; in the limit Ω₁ → 1 the margin may be halved (6.6)".

**S9. Secs. 6.3, 6.4, 6.5: "the margin m of Lemma 4" is not defined in Lemma 4.** In `thermo.py` it is the bracket in (3.2) for κ ≥ 2 and in (3.3) for κ<2. Define it there; otherwise "m ≥ 0.0075" cannot be checked.

**S10. Sec. 6.6, other side of the merger: numbers out of step with the stored file.** Text: "`limit.txt`: 0.604 ± 0.043 … at κ=0.7, 0.686 ± 0.010 … at κ=0.8". The file has 0.622 ± 0.030 and 0.690 ± 0.013. (The new numbers support the text better.)

### MINOR
- m1. README, "Claim type. None yet: the final independent review of this text is running." Replace before submission.
- m2. 6.4 Coverage (iii), "or Ω₂ → ∞: thin rings, Prop. 4": at fixed κ the S² becomes extremal there, and 4.1 says that uniformity for χ → 1 is not shown. In the same way 6.6, "only together with κ → ∞", should be "κ²+Ω₂² → ∞" (f → π/(6√3(κ+√(κ²+Ω₂²))) for thin rings).
- m3. 6.5: "so it is never preferred in the grand-canonical ensemble" rests on 137 cases; "over the whole three-parameter family" is a random sample of 2·10⁶. Say so.
- m4. 4.2: the inputs of (3.4) also include "Ω₂ ≥ 1 or J₂=0", which is omitted there.
- m5. 6.6, strut: "so J₁ grows without bound there" is extrapolated; the runs inside the cut stop at Ω₁=1.025.
- m6. 6.2(4): on both finer grids the record ring has a κ error of 1.4–5·10⁻³, above the cut (i) of 10⁻³ that the stored solution (8·10⁻⁴) passes. Say this. The ring with Ω₁=1.02 (0.731, κ error 3·10⁻⁴) is safer.
- m7. 6.1: "Nine paths … Connected with each other by the first law": `check_seed.txt` says that two of them (L36, L45) are not connected.
- m8. Sec. 0 item 2, "uniformly in the radius": proved for the leading-order charges only. For real rings it is the scaling argument [A] of 4.3.
- m9. For a reader from outside: "runs made after 05:45 UTC, 2027-01-01" (which runs?); "κ error" and "rank 0" are not defined; z is an error measure and a coordinate; there are both a Lemma 4 and a Prop. 4, a Lemma 5 and a Prop. 5, but no Lemma 3.
- m10. Small numbers: 0.708 should be 0.709 (6.4); Ω₁=1.07, Ω₂=0 has 0.639 in 6.3 and 0.638 in 6.4; "22 %" at κ=3.55 is 23 %, and the 50 % at κ=4.28 is not mentioned (6.2(10)).
- m11. 6.6, "[P]" for the membranes also covers "two for each κ", which is checked numerically for six values of Ω₂.

## 3. Old items (review5a_final.md)

| Item | Status | Remark |
|---|---|---|
| M1 false statement in 6.5(ii) | resolved | recounted: 164, 0.363, 0.0118; 83 with 7 negative, −0.0143, 0.497 |
| M2 merger at Ω₂=1.2, "≈ 0.8" | partly | ranges, exponents, dropping rule and disagreement with the literature are in; the result of the fits at Ω₂=1.2 is again not told (M1); "at least 12 %" (S1a) |
| M3 "evidence is complete" | resolved | conditions are listed; remaining point at E ≥ 200 (M3) |
| M4 coverage of Saturns | partly | marks, row E=0.5, (iii), README done; the new sentence on the test of J₁ is false at E=1 (M3) |
| M5 cold ends, 1412.5680 | resolved | quotations agree with the source |
| M6 README and Sec. 0 | partly | all points done except "every ring found here has Ω₁ > 1" (M4) |
| M7 strut | resolved | rest: m5 |
| M8 cut quotation | resolved | |
| S1, S2, S6 | resolved | |
| S3 other side of the merger | resolved | but the quoted numbers are old (S10) |
| S4 range of the extrapolation | resolved | m10 |
| S5 stored outputs | partly | counts agree or are explained in `data/README.txt`; new mismatch in S10 |
| m1–m8 | resolved | |
| F1 distance to the axis | resolved | E_in added; its definition must be corrected (S6) |
| F2 turning of the line | resolved | no merger at 1.2; turning described at 1.15 and allowed for in 6.4 |
| F3 start value of Φ | resolved | script and numbers given; m7 |

## 4. What I checked

**Verified by my own derivation or script**
1. (6.1) solves R_ab=−4g_ab (exact rational arithmetic at three random points). (6.3), all membrane formulas, D̂=2f+κSe/2π+Ω₂Je, S/S*=2r/(1+r²), the seed limit S*_K → π(D²−J₂²)/D with its condition on J₁, and the identity behind (6.4).
2. κ_max for the six Ω₂, Ω₂<√2, two membranes for each κ (numerically), the values 0.86–0.83 at κ=0, membranes 0.82 and 0.83 at the two extrapolated points, condition on J₁ for all membranes with κ ≥ 0 and for the strings at fixed κ (factor ≥ 1.91).
3. Merger fits repeated with the author's function for Ω₂=1, 1.1, 1.15, 1.2. E_in → 0 recomputed from the stored E_in values (0.85, 0.43, 0.32, 0.23; 1.155, 1.165).
4. Rings against limit strings at equal (κ,Ω₂); cuts applied to the strings; counts and margins of 6.3–6.5; corner at Ω₁=1.05.
5. By hand: Lemma 1, 2, Prop. 3, (3.1)–(3.4), Lemma 5, (4.1), (4.1a), the step to (4.2), Prop. 5, Prop. 6, f → π/(12√3κ), size of the hole for κ → ∞ in 6.5(iii), (5.1) with its minimum 3/(8r₀), the exchange argument for thin Saturns in 5.1. No error found.
6. Quotations from arXiv:2412.06904 (App. A twice, Sec. 1.6), from its published version ("irrelevant to the phase diagram") and from 1412.5680 (cold end) against the local sources: correct. All scripts and data files named in the text exist (`plan.md` and `log.md`, named in the README, are not in the frozen copy). The cross-references I followed resolve.
7. The linear continuation to κ=0 of the lines marked ≥ in 6.4: at most 0.746, as the text says.

**Only read, not verified:** the PDE solver and all tests in 6.2 (I used their stored output); E_in itself (I did not recompute the integral); fits `foldline.py`, `folddbl.py`, `foldsat.py`; table of 1.5; table of 4.3; folds of the thin-ring family in 5.1; scan of 5.2; argument for Saturns out of equilibrium (plausible, honestly marked [A]); the remaining quotations; novelty searches.

**Labels.** [P], [M], [N], [A], [C] are used correctly, except the missing step in S3 and the points S7 and m11.
