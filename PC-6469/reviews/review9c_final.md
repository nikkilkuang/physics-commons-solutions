> AI review by a fresh-context subagent of the same model as the author (Claude Opus 5.6), written during the run; not independent, not human. (Header added by the submitter; the changes to this file are listed in `EDITS.md`.)

# Review 9c (fresh context): Prop. 6, Sec. 2, cold ends, Sec. 6.2(5)

Date 2027-01-01. Start 11:17:52 UTC, end: see last line. Own scripts: `scratch/r9c/` (`p6.py`, `p6b.py`, `p6c.py`, `cold.py`).

**Verdict.** No fatal error. The proof of Prop. 6 is correct at the order claimed, Lemmas 1 and 2 with the new wording are correct, and all numbers quoted from `cold_extrap.txt` and `check_phi.txt` agree with the files. To correct: one claim in the README that the text itself contradicts, the description of the back tests in 6.4, and the range of `check_prop6.py`.

## FATAL
None found.

## MUST FIX
**M1. README, "Claim type", second bullet (also the table row "Thin rings of any radius", and Sec. 0 item 2).** "abs(Ω₁) > 1 for every thin ring" is false as written. Sec. 4.1 gives a thin helical ring with Ω=(0.99678, −1.00650). The result is |Ω₁|>1 for circles in a rotation plane, and "not both |Ω_i| ≤ 1" for other shapes. "S < S* for thin rings of any radius" (Prop. 4) is likewise for circles in a rotation plane; for other shapes only r₀ → 0 at fixed shape is treated.
Replacement: "At leading order in the ring thickness: abs(Ω₁) > 1 for every thin circular ring in a rotation plane, with or without S² rotation, also around any non-extremal Kerr–AdS₅ hole (thin rings of other shapes in AdS₅: at least one abs(Ω_i) > 1); S < S* for thin circular rings of any radius, for rings of any fixed shape in the limit of zero thickness, and for a thin enough ring around a fixed hole at fixed radius (Props. 4–6, Sec. 4)." In Sec. 0 item 2 and in the table insert "in a rotation plane".

## SHOULD FIX
**S1. Sec. 6.4, "The cold ends", back tests: overstated.** (a) "with the solutions colder than κ_c/0.7 or κ_c/0.5 left out" suggests both tests on 16 lines. The κ_c/0.5 test exists on 5 lines only: (1.2,1.4), (1.2,1.8), (1.3,1.15), (1.3,1.4), (2,1.8). On no line with Ω₁<1.2, so not on (1.03,1.25), which sets the quoted maximum. (b) The tests bridge a factor 0.7 (or 0.5) in κ. The quoted 0.741, 0.719, 0.696 are for κ → 0, which no back test probes. The numbers that correspond to the range tested, those down to κ_c/2, are in the output but not in the text.
Replacement: "For the 17 lines marked ≥ with Ω₂>1 it gives at most 0.709, 0.702 and 0.695 down to κ_c/2 (κ_c: coldest solution) and 0.741, 0.719 and 0.696 down to κ=0, each time for (1.03, 1.25). Back tests: with the solutions colder than κ_c/0.7 left out (16 lines) or colder than κ_c/0.5 (5 lines, all with Ω₁ ≥ 1.2), the ratio predicted at κ_c is too large by at most 0.032 and never too small by more than 0.0002. They test a continuation by a factor 0.5–0.7 in κ, not one to κ=0."

**S2. Same paragraph, line (1.03, 0.7).** (a) The failure is stated without its numbers, although 6.5(vii) gives them for the Saturns: 0.906, 0.826, 0.679 down to κ_c/2 and 1.275, 0.933, 0.679 down to κ=0 (degree 1, 2, 3); degree 1 exceeds 1. (b) "the lines with the same Ω₂ at Ω₁=1.05, 1.07 and 1.1 have their maximum at κ=0.74, so I expect it close by" does not follow: this line has already been followed to κ=0.70, below 0.74, and its largest accepted value is still at the coldest solution. The package has better evidence: run K103b contains colder solutions on this line that fail the cut (ξ²=0.010, 0.043, 0.086 at κ=0.666, 0.629, 0.600). With Φ continued by the first law (trapezoidal rule) I get for them S/S*_K = 0.6702, 0.6558, 0.6406, against 0.6758 at κ=0.699.
Replacement: "The only such line marked ≥ is (1.03, 0.7), which ends at κ=0.70; there the continuation gives 0.91, 0.83 and 0.68 down to κ_c/2 and 1.28, 0.93 and 0.68 down to κ=0, so it decides nothing. Three colder, less accurate solutions of this line have S/S*_K = 0.6702, 0.6558, 0.6406 at κ=0.666, 0.629, 0.600, so the maximum lies close to the end of the line [N, outside the cut]."

**S3. `check_prop6.py` and the sentence "Formulas and inequality are checked in `code/check_prop6.py`".** Part (b) covers much less than "random holes with |Omega_ci|<=1":
- a and b are drawn log-uniformly close to 1, and |Ω_ci| ≤ 1 needs |a|,|b| ≤ r₊². So small holes drop out: of the 172099 holes that pass, the smallest has r₊=0.20, 58 have r₊<0.7 and 0.4 % have r₊<1.
- The case |Ω_ci|>1 (first half of the proof) is not tested.
- T' is never computed. Printed is (S*−S_c)T_c/δ_r, with minimum 0.924 and 0.972, i.e. below 1. So the step S*_K−S_c ≥ δ_r/T' is not tested, only T' → T_c is made plausible.
- J_{2r} always has the sign of the hole's J₂, and R → ∞ at fixed J_r is not tested.
The statements themselves hold in my tests (see below). Replacement: "The formulas and, for |Ω_{c,i}| ≤ 1 and mostly r₊ ≥ 1, the inequality S_c+S_r<S*_K are checked in `code/check_prop6.py`." Better: draw a, b ≤ r₊² for r₊<1, add the other cases, and correct the docstring.

**S4. Sec. 6.4, Coverage (vi).** "only the two estimates above" is left over from the old text; there are three now. Replacement: "(vi) Rings colder than the ends of the lines: only the three estimates above [A]; for (1.03, 0.7) the third one fails."

## MINOR
1. **Prop. 6, M_r = 2F_r+Ω_rJ_r.** Ω_{r,2} is relative to the local frame, so M_r also contains ω₂J_{2r}, ω₂ being the dragging of the S² by the hole. It is O(r₀²), like the |J_{2r}| that is kept in δ_r. Harmless. Add: "(the dragging of the S² by the hole adds ω₂J_{2r}=O(r₀²) to M_r, which does not matter below)".
2. **Sec. 2, "regular".** Only J_{I,2} may vanish identically. A Saturn whose hole has J_{c,1} ≡ 0 is then never regular. Write "a J_{I,i} that vanishes on the whole family" and, after Lemma 1, "The statements for a given i hold for the components whose J_{I,i} varies".
3. **Sec. 4.2, Corollary.** "Let S*_ring(q) be the largest leading entropy" should be "the supremum of the leading entropy", as now in Lemma 1(a).
4. **Sec. 6.2(5), last paragraph.** "the direct test of E in (9) does not reach this size" can be read as an accuracy better than 1.3 %, but the differences in (9) go up to 1.4 %. Write: "the direct test of E in (9) does not cover this ring (with two spins it ends at E=75)".
5. **Sec. 6.5(vii).** The script counts 14 lines marked ≥, the table in 6.5 has 13; (1.12, 0) with ratio 0.494 at κ=1.334 is missing there. The maxima 0.77 and 0.71 are over 12 lines, and the line that gives them, (1.055, 0), has no back test. Add: "(12 of 14 lines; none of the back tests is on a line with Ω₁<1.12)".

## Checked
- **Prop. 6 by hand:** F_r from the Kerr string (free energy per length µ/2, κ+√(κ²+Ω²)=1/(2µ) locally), homogeneity, M_r, J_r=F_r K·∂_φ/|K|², S_r/F_r, J_{2r}/F_r, orders in r₀; ω_d=2ma/(Ξ_a(x+a²)(x+b²)+2ma²), monotonic, equal to Ω_{c,1} at the horizon; sign of J_r; gas charges on the boundary of C; S_K(E_c+δ_r,J_c) ≥ S_c+δ_r/T'; the case |Ω_{c,i}|>1. All correct. That the reaction of the hole is O(r₀²) I accept as a matched-asymptotics statement.
- **Prop. 6 numerically, own root finder, `gg_entropy.py` for S*:** |Ω_ci| ≤ 1, r₊=10⁻³–32, both signs of J_{2r}: no violation in 122618 equilibria at µ=10⁻⁴ (in units of the smallest length) and 122883 at 10⁻²; smallest (S*−S_c−S_r)/S_r 92 and 8.1. Some |Ω_ci|>1, r₊=0.01–1: no violation in 26805 (10⁻⁵) and 26550 (10⁻³). Cases with δ_r<10⁻⁸E are left out because of rounding. Smallest (M_r−|J_r|)/2F_r: about 1.38 (one run prints 1.32, which I attribute to rounding at very large R), not 1.50 as in the stored output; the difference is the missing small holes.
- **R → ∞ at fixed J_r** (4 holes, J_r=0.1, 1, 10, R²-parameter 30–10⁴): S_c+S_r<S*_K always, and the ratio tends to 1 for the holes with Ω_c=1, as the remark says. The G-scalings in the remark are right.
- **Sec. 2:** proofs of (b) for J₂ ≡ 0 and for mixed families, and the sentence on the unattained sup after Lemma 2: correct.
- **Sec. 6.4, 6.5(vii), 6.2(5):** every number of the passages against the two output files, except those quoted from review 9a.

## Not checked
`cold.py` prints the data of the lines used in S2. Not checked are the numerical solutions, the loops themselves (only the stored list), the numbers taken from `reviews/review9a_additions.md`, the reruns of `cold_extrap.py` and `check_phi.py`, and the literature.

End: 11:26:44 UTC.
