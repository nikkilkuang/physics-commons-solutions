> AI review by a fresh-context subagent of the same model as the author (Claude Opus 5.6), written during the run; not independent, not human. (Header added by the submitter; the changes to this file are listed in `EDITS.md`.)

# Review 5a (analysis and logic) of PC-006469, frozen copy in scratch/review5

Start 2027-01-01 05:42:31 UTC, end 2027-01-01 06:14:54 UTC (both from `date -u`). Scripts: `reviews/review5a_scripts/`.
I drafted sections 1–4 before I opened the earlier reviews. Section 5 was written afterwards and says what changed because of them. The PDE solver and its tests were not my task.

## 1. Verdict

**"Partial result" is justified, once the eight MUST FIX items below are done.** There is no fatal error: nothing that I checked changes the sign of the conclusion. The analytic part (Secs. 1–5) is correct as far as I checked it, and its labels are honest. The problems are in Sec. 6, in the README and in one quotation. One sentence is false by the author's own output file (M1). One is contradicted by stored runs that the text does not mention (M7a). Half of the fits behind "≈ 0.8" at Ω₂=1.2 were dropped without saying so (M2). One quotation from the main source is cut in the middle of the sentence (M8).

**Claim field:** "Partial result: lemmas under stated gas assumptions, leading-order matched asymptotics, and numerics without rigorous error bounds. Not a proof."

**What may be claimed, exact wording:**

> At fixed G₅E, G₅J₁, G₅J₂ and for G₅ → 0, no ring and no black Saturn in thermal equilibrium treated here has more leading entropy than the Kerr–AdS₅/Grey Galaxy phase with the same charges, with or without gas. In detail:
>
> (a) *Gas.* Assume (G1)–(G4) of Sec. 2 and the first law. If all bare members of a family X satisfy S_X ≤ c S*_K at their own charges, the same bound holds after gas is added. A regular member in equilibrium with gas has one temperature, common Ω_i, and |Ω₁|, |Ω₂| ≤ 1.
>
> (b) *Thin rings and thin Saturns, leading order in the thickness.* A thin ring of any radius, with or without S² rotation, alone or around a non-extremal Kerr–AdS₅ hole, is never in equilibrium with |Ω₁|, |Ω₂| ≤ 1. The entropy of a thin ring is O(√thickness) times S*_K.
>
> (c) *Fat rings and Saturns, numerical.* 2552 solutions: rings with one spin (E = 0.014–412), rings with two spins (lines in a three-parameter family, E = 0.09–690), and black Saturns with common T and Ω_i (E = 0.023–42). Their entropy is at most 0.74 S*_K (Saturns: 0.52 S*_K). The ratio still rises at the largest energies; extrapolated to E → ∞ it is about 0.73 (0.71–0.76) for one spin and about 0.8 (0.75–0.85) for two spins. Ω₁ > 1 is an input of the code. For the rings, and for the Saturns with Ω₂=0, the charges grow like (Ω₁−1)⁻² as Ω₁ → 1 at fixed T and Ω₂, so these families do not lead to |Ω₁| ≤ 1 at finite charge and temperature.
>
> This is not a proof and not a statement about all ring configurations. Not excluded: families not connected to the computed ones (in particular with |Ω_i| ≤ 1); cold rings with two spins and nearly extremal S²; cold Saturns, and Saturns with E ≳ 40; fat helical, multi-ring or hairy configurations.

**What may not be claimed:** "No ring phase is added to the phase diagram" without a condition; that the numerical evidence is "complete"; that fat rings with |Ω_i| ≤ 1 are excluded; that the supremum over all Ω₂ is known to better than about 0.05.

## 2. Findings

### FATAL
None.

### MUST FIX

**M1. Sec. 6.5, Coverage (ii): a false statement.**
Text: "κ ≥ 2Ω₁: 295 solutions, S/S*_K ≤ 0.497, and the margin of Lemma 4 is positive for all of them (m ≥ 0.0118 for Ω₂=0)."
- 295 and 0.497 belong to another set: κ ≥ 2Ω₁ for Ω₂=0, but κ ≥ Ω₁ for Ω₂>0. In that set 7 of the 133 solutions with Ω₂>0 have m ≤ 0. The smallest is −0.0142 at (κ,Ω₁,Ω₂)=(2.0,1.40,1.70). The author's own `data/sec6_numbers.txt` prints −0.0142.
- With κ ≥ 2Ω₁ for all there are 198 solutions (162+36), S/S*_K ≤ 0.363, and m ≥ 0.0118 for all (`c6_margins.py`).
- *Fix:* "(ii) κ ≥ 2Ω₁: 198 solutions, S/S*_K ≤ 0.363, m ≥ 0.0118. For Ω₁ ≤ κ < 2Ω₁ and Ω₂>0 (97 solutions) m is not always positive (smallest −0.0142); there I rely on the direct comparison (S/S*_K ≤ 0.497)."

**M2. Sec. 6.6, merger at Ω₂=1.2, and the supremum "≈ 0.8", "≲ 0.8", "about 20 %"** (also Sec. 0 table, 6.7(1), 6.8, README table and limitations, arrow in the figure).
- *Dropped fits.* The text says "fits with an error above 1.5 % are dropped". The code (`limit_table.py`, `summary()`) also drops every fit with κ* < 0. At Ω₂=1.2 this removes 12 of 24 fits: all with p=2 and all with p free (best p=1.95). For each of the six data sets the dropped fits have *smaller* residuals than the kept ones (5·10⁻⁴ to 5·10⁻³ against 5·10⁻³ to 10⁻²; the advantage is a factor of ten for the four coldest strings and 10 % for the widest set; `c21_rms.py`). They give no merger at positive κ. A negative κ* is not physical, but it shows that the data do not fix a merger. `limit_table.txt` itself prints one of them: "p=1.95, kappa*=-1.145, S/S*=0.732". So a merger at Ω₂=1.2 is not established, and "The merger line ends at κ*=0 … near Ω₂ ≈ 1.22" is equally uncertain (`c8_merger_fits.py`).
- *Exponent.* "p between 1.6 and 1.9 if p is fitted" is wrong. I get 1.64–1.83 (Ω₂=0), 1.53–1.78 (0.5), 1.54–1.71 (1), 1.35–1.57 (1.1), 1.95 (1.2).
- *The step from 0.73 to 0.8 is extrapolation only.* The largest stored ratio is 0.733 at finite charge and 0.731 in the limit problem. At (κ,Ω₂)=(0.204,1.2) the ring with Ω₁=1.019 (0.733) lies above the limit string with the same κ (0.709) (`c15_limit_vs_finite.py`). As an independent estimate I extrapolated the maxima of the lines in (Ω₁−1)^{1/2}. This power reproduces the merger values for Ω₂=0 (0.72–0.73) and Ω₂=1 (0.76–0.77); for Ω₂=1.2 it gives 0.80–0.83. The power 1/3 gives 0.86–0.89 there, the power 1 gives 0.75–0.77 (`c7_sup_extrapolation.py`). The text itself mentions 0.83, in a parenthesis.
- *Disagreement with the literature.* "For the comparison this makes no difference" is true for the sign, not for the supremum. If rings became membranes for all κ<2, as arXiv:1412.5680 says, 2r/(1+r²) would tend to 1 for κ → 2. The value 0.73 rests on the author's finding of strings for κ*<κ<2. (The finite rings at Ω₁=1.02 support this finding.)
- *Fix:* state the dropping rule and its effect at Ω₂=1.2; give the exponents above; write "about 0.73 (0.71–0.76) for one spin and about 0.8 (0.75–0.85, extrapolated) for two spins" and "a margin of about 15–20 %" in all places; add one sentence on the disagreement.

**M3. Sec. 6.3, Coverage: "So the numerical evidence is complete for this family up to interpolation between solutions and the assumption that the family is connected."**
- Lemma 5 needs J₁ to grow away from the fold on both sides. "exactly one minimum … in 73 of 96 cases" hides where it fails: 22 of the 23 exceptions are at E ≥ 50. That is 22 of the 30 fits there, exactly where S/S*_K is largest. For E ≤ 20 only 1 of 66 fits fails.
- "by at most 0.1 % of its value" is not negligible by itself. At E=300 it is 1.7 % of δ=E−J₁, and by dS=−(Ω₁/T)dJ₁ about 6–9 % of S. This is harmless against a distance of 30 %, but the reader should see it.
- For E ≳ 100 few stored rings lie on the cold side, and none at Ω₁ ≤ 1.03 is colder than κ/Ω₁=0.756. There the growth of J₁ is an assumption. The text says so a few sentences earlier, but the summary sentence omits it. It also omits the thin end (leading order only) and the extrapolation Ω₁ → 1.
- *In the author's favour:* plain interpolation between the lines of constant Ω₁, without the global fit, gives J₁ growing monotonically down to κ/Ω₁ ≈ 0.56–0.62 for E=1–58 (`c9_monotone_J.py`). So the turn-down at E=50 is an artefact of the fit. And for one spin the cold end is, according to arXiv:1412.5680, the singular hole at κ=0 with zero area, where S/S*_K → 0.
- *Fix:* give the distribution of the exceptions, add this check, and write: "The evidence is complete up to: interpolation between solutions; growth of J₁ beyond the coldest rings (tested for E ≤ 58 only); the leading-order formulas at the thin end; the extrapolation Ω₁ → 1; and connectedness of the family."

**M4. Secs. 6.5 and 6.7(3e), README table: the coverage of Saturns is weaker than it reads.**
- In 13 of the 20 lines (6 of 9 with Ω₂=0, 7 of 11 with Ω₂>0) the largest S/S*_K sits at the *coldest computed* solution, also in the line with the quoted maximum 0.516 (`c5_saturn_lines.py`). Sec. 6.4 marks such values with "≥". Sec. 6.5 has only the word "coldest" in a column; Sec. 0 and the README say nothing.
- Coverage (i), "Lemma 5 and the fold, for the energies of the table": 5 of the 8 rows are marked as not surrounded by solutions, and the row E=0.5 was left out without a word ("not bracketed for 2 of 6 fits" in `foldsat.txt`). By interpolation I find the fold bracketed for 0.35 ≲ E ≲ 10 only, so the stars are wrong in both directions: E=0.2 is not bracketed, E=5 and 10 are (`c10_saturn_fold.py`). The cold side is computed only to κ/Ω₁ ≈ 0.85–1.0, just beyond the fold at 1.06–1.11. Growth of J₁ on the cold side is never discussed.
- Coverage (iii), "Thin rings around the hole: Prop. 5": Prop. 5 gives (A), not (B). Prop. 6 gives (B) only at *fixed* hole and radius, but in thermal equilibrium the hole shrinks together with the ring.
- *Fix:* mark the 13 values "≥"; mention the row E=0.5; say in (i) that growth of J₁ is assumed; replace (iii) by "κ → ∞ in equilibrium: the hole has size ~ r₀, so S_hole/S_ring=O(r₀/R), and the ratio tends to 0 as for the bare thin ring [M]"; add "cold Saturns" to 6.7(3) and to the README.

**M5. Sec. 6.4, "The cold ends": arXiv:1412.5680 is misreported, and the expectation built on it is not supported.**
Text: "the coldest rings have S and J_i within 4 % of a hole whose κ is 3–8 % lower … (arXiv:1412.5680 reports the same for one spin …) … I expect that the lines end there [A]."
- The source places the end elsewhere (Sec. 5.2): "the ring becomes fatter and the curve approaches that of the spherical black hole, before merging at the singular solution at κ̃ = 0". It also shows a ring at κ=0.5, Ω=1.0375 (Figs. 4(b), 6(d), 10(d)). That ring is colder than the author's coldest rings at the neighbouring Ω₁ (0.778 at 1.03, 0.620 at 1.05), and colder than the holes at which the lines are expected to end (κ=0.718 and 0.596 in `cold_ring_holes.txt`).
- "3–8 % lower" comes from matching S. At *equal* (κ,Ω₁) and Ω₂=0 the coldest rings (Ω₁=1.03–1.3) have J₁ within 0.5 % of the hole's value and S lower by 3–7 %. This gap shrinks like a power of κ (exponent about 2.3–3.5 for Ω₁ ≥ 1.05), with no sign of closing at a finite κ (`c14_cold_end_gap.py`).
- "so the lines must end or change their character before κ=0" is too strong. arXiv:1808.02727 excludes only a *regular* extreme ring. A singular end at κ=0 is allowed, and for one spin it is what the source finds.
- *Fix:* quote the source correctly; drop "I expect that the lines end there", or restrict it to two spins and say that the end is not known; write "there is no regular ring at κ=0".

**M6. README and Sec. 0: what a hurried reader takes away.**
- "No ring phase is added to the phase diagram." has no condition. Nothing in the result paragraph says "numerical", "leading order" or "not a proof".
- "every ring found here or in the literature has |Ω₁| > 1" contradicts Sec. 4.1, where a helical ring has Ω=(0.99678,−1.00650). Correct: "at least one |Ω_i| > 1".
- "Parts of the three-parameter families without own solutions are named in Sec. 6.7": the list must stand in the README itself: cold rings with two spins and nearly extremal S²; two-spin rings at E ≳ 200 away from the maxima; cold Saturns, and Saturns at E ≳ 30; the assumption that J₁ keeps growing beyond the coldest rings.
- "Here the comparison is made for all sizes" (also "for all sizes" in the novelty sentences of README and Sec. 7): it ends at E=42 for Saturns and at E=690 for rings with two spins. Write "for the sizes in the table".
- Sec. 0, "No ring and no equilibrium Saturn of these families is a microcanonical phase: each has less entropy …": shown for the computed members; for the families it is an inference by interpolation and extrapolation. Say so in this sentence.
- (G2) excludes hair (black resonators, hairy rings). The problem asks for "radiation-dressed" rings, so this exclusion must be visible in the README and in "What is not shown".
- *Fix:* use the wording of section 1. For example: "**Result (partial).** None of the configurations treated here has more leading entropy than … For thin rings and Saturns this is a leading-order result; for fat ones it is numerical and holds for the computed solutions and, by interpolation, between them. Families that are not connected to these are not excluded."

**M7. End of Sec. 6.6, "Rings held by a strut": formula (4.1a) is right, the conclusions are too strong.**
- (a) *Contradicted by stored data.* Text: "For κ<2 no ring reaches Ω₁=1 with finite J₁, whatever the strut: (Ω₁−1)²J₁ tends to the value f_K of the Kerr membrane". The runs STR4 and STR4b (κ=1.484, Ω₂=1) show the opposite. Inside the author's own data cut (Ω₁−1)²J₁ falls from 0.0725 (Ω₁=1.100, L=−0.05) to 0.0017 (Ω₁=1.0073, L=−1.51). Runs with Ω₂=0 at κ=2.05 and 2.6 behave in the same way, and at κ=2.6 Ω₁=1 *is* reached. There is also no Kerr membrane to tend to: for Ω₂=1 membranes have κ=r<1. The text does not mention these runs, and `strut_table.py` prints the lines with κ<2 only for Ω₂=0 (`c19_strut_two_spin.py`).
- (b) *For Ω₂=0 "tends to f_K" is not shown either.* At L=0 and κ=1.49 the author's own limit string has f=0.081, twice f_K=0.0386. So "at every L" in `strut_table.txt` is wrong for weak struts. In the runs L and Ω₁ change together. At the closest point inside the cut (Ω₁=1.025, L=−0.99) (Ω₁−1)²J₁ is 6 % above f_K, and (Ω₁−1)S=0.661 is still 19 % below the membrane value 0.816. What the data show is (Ω₁−1)²J₁ > f_K in all runs with Ω₂=0. "L down to −1.13" refers to a solution that fails the data cut (ξ²=3); inside the cut L ≥ −1.06.
- (c) "So no balanced ring with Ω₁ ≤ 1 is connected to these families at the values of κ tried." Rings with Ω₁ ≤ 1 were computed only for Ω₂=0, κ=2.24–2.6, Ω₁ ≥ 0.955, J₁=0.8–10. A few paths cannot carry a statement about connectedness.
- (d) "more than thin rings" is no independent information. At the R that belongs to J₁ I find Λ/Λ_thin(R)=1+cε with c=2.4–2.9 at κ=2.6, Ω₁=1 (ε=0.22–0.25), the usual finite-thickness correction. The hot strut rings that should show the approach to (4.1a) (STR8, κ=2.7–5.6) all fail the data cut, so the comparison table in `strut_table.txt` is empty. Say so. (They do follow the trend: c=1.5 at ε=0.145; `c2_strut_data.py`.)
- (e) Sec. 4.1, "the missing force is of order one and nowhere small": true in units of the ring's own tension. The excess angle itself is 2π·2Λ/(κ+√(κ²+Ω₂²)) and goes to zero for thin rings (1 % of 2π at κ=100).
- *Fix:* restrict (a) to Ω₂=0, κ=1.49, L ≥ −1.06 and write "stays above f_K"; report the run with Ω₂=1 (at Ω₁=1.0073 it needs Λ=1.85, so it supports the need for a strong strut); replace (c) by "In all runs with Ω₁ ≤ 1 (Ω₂=0, κ=2.24–2.6) a strut with Λ ≥ 1.5 was needed. I found no path to a balanced ring with Ω₁ ≤ 1. These are a few paths, not a search."; add (e).

**M8. Sec. 0 and README: the quotation from arXiv:2412.06904 is cut in the middle of the sentence, and the cut part states the authors' expectation.**
- Quoted: "the lack of solutions for these objects stops us from reaching a definite conclusion here". The full sentence (App. A, same in the published version): "**While we suspect that this conclusion also holds for large black rings,** the lack of solutions for these objects stops us from reaching a definite conclusion here." ("This conclusion" is ω > 1 and superradiant instability.) Sec. 1.6 adds: "Although our analysis of these points is not completely definitive, it appears that black rings … never appear as dominant phases." The write-up mentions neither. A reader gets the impression that the source had no view.
- "its remarks on rings (Sec. 1.6, App. A) are the same" is not exact: the published Sec. 1.6 adds that small black rings "are irrelevant to the phase diagram".
- *Fix:* quote the whole sentence and the one from Sec. 1.6, in Sec. 0, Sec. 7 and the README, and add: "The present result supports this expectation." Write "essentially the same".

### SHOULD FIX

**S1. Sec. 7 and README, novelty.** "the exclusion of |Ω_i| ≤ 1 for thin rings with S² spin" is an immediate corollary of arXiv:0806.1954: eqs. (2.17)–(2.18) together with the remark on p. 22 that rotation in transverse directions does not affect the equilibrium. Sec. 4.1 cites that remark itself. For thin rings, claim as new only the result around arbitrary Kerr–AdS₅ holes, the argument for strings of any shape, and the entropy comparison.

**S2. Sec. 6.5: two Saturn lines carry wrong labels.** The lines printed as Ω₁=1.05 and 1.07 are at 1.055 and 1.075 in the data (table, quoted maximum, Coverage (v)). The quoted values (Ω₁−1)²J₁=0.0828 and 0.0441 follow only with 1.055; with 1.05 a reader gets 0.0685 and 0.0365. Print three decimals.

**S3. Sec. 6.6, "On the other side of the merger the ring is a membrane with a hole around the axis … so there S/S*_K is exactly 2r/(1+r²)".** This has neither label nor evidence. For Ω₂=0 `limit.txt` has some: extrapolated 0.604±0.043 against 0.624 at κ=0.7, and 0.686±0.010 against 0.690 at κ=0.8. Cite it, and mark the other Ω₂ [A].

**S4. Sec. 6.2(10).** The agreement of extrapolated finite rings with the limit solutions is quoted for 1.05<κ<3.2 only. Outside that range `limit.txt` shows Se off by 22 % at κ=3.55 and by 48 % at κ=4.28. Say that the extrapolation fails there, and why. The same file gives 0.697 as the largest limit value for Ω₂=0, below the quoted range 0.71–0.74. A smooth fit probably misses the kink at the merger; say that too.

**S5. Stored outputs are out of step with the text.** Solutions with two spins: 1481 (text), 1478 (`sec6_numbers.txt`), 1475 (`tables6.txt`), 1474 (figure). Maxima at Ω₂=1.3 for Ω₁=1.05, 1.07, 1.1: 0.625, 0.645, 0.644 (text) against 0.624, 0.643, 0.642 (`tables6.txt`). Regenerate all outputs from the final data before the claim is changed.

**S6. Sec. 6.5, Saturns with unequal T or Ω_i, case (2).** "if both are extremal the hole has |Ω_i|>1 (as in the proof of Prop. 3)". That proof is for an isolated Kerr–AdS₅ hole; here the hole sits in the field of a ring. Mark it [A].

### MINOR
- m1. Sec. 6.4, "30 % in the worst case … far below the distance to 1": name the line. It is (Ω₁,Ω₂)=(2.0,1.3), where the ratio is 0.48, so the sentence holds. For Ω₁ ≤ 1.1, where the ratio is largest, the worst error is 9 %.
- m2. Sec. 6.4, Coverage (ii), "up to 0.599" is the largest stored value. Interpolated to κ=Ω₁ it is 0.609 at Ω₁=1.02, still rising for Ω₁ → 1.
- m3. Sec. 0, "about 2350 stationary solutions" counts different parameter values (I find 2362). Sec. 6.2 uses 2552 solutions. Say which is which.
- m4. README, "Sources (all opened)" contains arXiv:0712.2425 as "abstract only". Say "abstract only" also in Sec. 6.7(5), where it is used.
- m5. Secs. 5.2 and 7: hep-th/0702111 *argues* for the entropy bound in flat space; "is bounded" reads like a theorem.
- m6. "6.9e+02" in both tables should be 690. "([label removed])" in the headings of Secs. 4 and 5 is an internal tag.
- m7. Sec. 6.2(9): with E from infinity S/S*_K changes by up to 6.3 %. So the direct check of E supports the ratio only to a few per cent; "about 1 % or less" (Sec. 0) rests on the first law and the resolution tests. Say this in one clause.
- m8. Sec. 4.1, remark on several thin rings at smaller distance: no label. I can follow it at leading order; mark it [M].

### Steps I could not follow from the text (they count as not done)
- F1. Sec. 6.6, "There the cross-section of the string reaches the axis": only f−f_K → 0 is shown. Give the proper distance from the horizon to the axis against κ.
- F2. Sec. 6.6, Ω₂=1.2: "that the other side is again r<r* is taken over by continuity in Ω₂ [A]". For Ω₂=1.2 the membranes just below r* have κ > κ* (κ rises to 0.164 at r=0.39 before it falls; `c20_turning.py`). So the line would have to turn round in κ at κ*, and for κ*<κ<0.164 a string and two membranes would coexist. The text does not say this. If it is true, lines near Ω₂=1.2–1.3 cannot be followed or extrapolated in κ to κ=0, as 6.4 does, and another path parameter is needed. If it is not true, the bound on that side is 0.83, not 0.80.
- F3. Sec. 6.1, start value of Φ: "fitted corrections in 1/Ω², 1/Ω⁴". No numbers, no error and no script are named, although E of every solution depends on it.

## 3. What I verified, and how
By my own derivation or script unless stated otherwise. "Stored" means the author's `rows_*.json`, `*.jsonl` and `*.txt`.

1. **(4.1a).** Derived twice. First from the force balance T^{ab}Γ^r_ab = force of the disk, with the boosted-string stress tensor: the difference to (4.1a) is exactly 0 (sympy), including the factor ½(κ+√(κ²+Ω₂²)). Then from the effective action πR√(1+R²)|K|/(2(κ+√(κ²+Ω₂²)))+τπR²: agreement to 4·10⁻¹¹ at 1000 random points, including Ω₂. Λ_min=1 at Ω₁=1 (infimum for R → ∞), 1.166 at 0.955 (R=1.01), 1.268 at 0.9, 1.732 at 0. The numbers in the text are correct. (`c1`, `c2`)
2. **Sec. 1.** First law, the identity for Ω₁−1, (1.1), (1.2) (sympy). The remark on the missing 1/4 in eq. (2.35) of arXiv:2412.06904 is correct. (`c3`)
3. **Secs. 2 and 3.** Lemma 1 (all parts, also for J₂=0), Lemma 2 with the constant c, Prop. 3, (3.1), Lemmas 4 and 5: re-derived by hand, no error. I found no hidden assumption beyond (G1)–(G4), the first law and regularity, all of which are stated. The labels [P] are honest. My own code for S*_K agrees with the stored values to 3·10⁻¹⁴ for 2176 ring rows and 389 Saturns. (`sstar_own`, `c4`, `c6`)
4. **Secs. 4 and 5.** (4.1), the charges, the Jacobian, the dilation argument for strings of any shape; Prop. 4 with its bounds, the factor 1.22 and the table of suprema; the formula for δ and the range 1.55–1.67; the factors 1.14 and 1.30 of the flat ring; −det h and |K|² from the full Kerr–AdS₅ metric for 12121 random holes; Props. 5 and 6 and (5.1) by hand. All correct *at leading order*. Uniformity in R is a scaling argument and honestly marked [A]. Prop. 6 holds at fixed hole and radius only, as stated. (`c12`, `c13`)
5. **Secs. 6.3–6.5.** Counts, ratios and maxima from the stored data, margins of Lemma 4, and the folds by my own interpolation between lines: one spin, E=1–50: 0.532–0.648, as in the text to 0.002; Saturns, E=1–10: 0.432–0.496, as in the text to 0.002. (`c5`, `c6`, `c9`–`c11`, `c14`, `c16`)
6. **Sec. 6.6.** (6.3), all formulas for the Kerr membranes, S/S*_K=2r/(1+r²), the seed limit, the condition on J₁ (factor ≥ 2), 2r⁴=b²(1−r²) (sympy). The merger fits were repeated with the author's function, with and without the dropping rule. (`c3`, `c7`, `c8`, `c15`, `c17`–`c20`)
7. **Quotations.** Compared with the local sources: 2412.06904 and its published version, 1412.5680, 0806.1954, 1808.02727, hep-th/0702111, 1201.0463, 1512.02644, 1012.5081. Correct except for M5, M8 and m5. The criticism of |Ω_i|=n_iΩ in arXiv:1012.5081 is right.

## 4. Not checked
The PDE solver, local residuals and resolution tests; E at infinity; the digitised table of Sec. 1.5; the flat Saturn and the Pomeransky–Sen'kov comparisons; the folds of thin Saturns at fixed hole (Sec. 5.1); equation numbers in arXiv:2305.08922; the novelty searches; arXiv:0712.2425. My checks of Sec. 6 use the stored solutions. They do not test whether these solve the equations.

## 5. Earlier reviews (opened after sections 1–4 were drafted)
I read `review4a_analysis.md` and `review4b_numerics.md` and only the headings of reviews 1–3. Three things changed because of them. My draft of M8 was a SHOULD FIX about Sec. 1.6 only; the cut half-sentence I learned from 4a, checked it in both versions of the source, and raised the item to MUST FIX. I extended F2 by the remark on κ > κ*. I moved the value 0.599 (m2) to MINOR.

**Still open:**
| Old point | Now |
|---|---|
| 4a finding 3, 4b finding 7: merger at Ω₂=1.2 not established; 4b: "quote 0.77–0.83" | M2. The text now gives the narrower range 0.781–0.801, obtained by dropping half of the fits. |
| 4a finding 4: "No ring phase is added to the phase diagram" is unconditional | M6. Unchanged in the README. |
| 4a finding 4: "Here the comparison is made for all sizes" | M6. Unchanged in the README. |
| 4a finding 7: quote "While we suspect …" and say that the result supports it | M8. Not done. |
| 4b finding 8: the last sentence of 6.3 should name the assumption on J₁ | M3. Not done. |
| 4b finding 8: coverage of Saturns, test that J₁ grows away from the fold | M1, M4. A coverage paragraph was added; its item (ii) is false, and the test is missing. |
| 4a finding 1: "(as in the proof of Prop. 3)" | S6. Unchanged. |
| 4a finding 17, 4b finding 13: say which number of solutions is meant | m3. Not done. |

**Fixed, as far as I compared:** folds in the argument for Saturns out of equilibrium (4a-1); Ω₁ → 1 at fixed charges (4a-2); energy ranges, and Saturns that approach S*_K (4a-4, 4a-5); arXiv:1012.5081 (4a-6); the condition for (6.3) (4a-12); "regular" for equilibrium Saturns (4a-13); maxima with two spins (4b-1); the weaker data cut of the limit solutions (4b-2); tests in the region of the largest ratios (4b-3); all ten M=10 points (4b-6); the check of E (4b-12). On F3, review 4b confirmed the values of Φ by a different route (to 0.4 % or better), so only the description is missing.
