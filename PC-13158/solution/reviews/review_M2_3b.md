# Check of the corrections after report M2-3 (PC-013158)

## (a) Verdict

**Corrections confirmed except: finding 1 (one level-2 runaway at ξ = 3.2 is not flagged), finding 2 (level-1 errors at ξ = 3.4, 3.5 are still too small, though declared useless) and finding 6 (Section 6.4 still uses the runaway's x_p at ξ = 3.5).**

These remainders are MINOR: in the tables of Section 1 they affect only level-1 errors already marked "no useful result". **Verdict: passed, claim type "partial result (numerical evidence, no proof)".** Section (c) should be worked in.

## (b) Findings

|#|status|recomputed|
|---|---|---|
|1|partly|ξ = 3.4 refitted: x_t/4x_p 1.006(15), 4x_p·x_plaq .952(29), −1.7 errors. T8 "row only": 1.046(51), 1.083(48), pull +1.8; none above 2.5. Flags at 3.4, 3.5 right; one flag missing at 3.2, see C1|
|2|partly|rerun at .02, 3.2, 3.4, 3.5: x_t/4x_p .91(37), 1.03(39), 1.10(19), 1.11(20); c 1.01(9), .55(62), .87(19), .86(34), as printed; see C2|
|3|corrected|rerun, 8 starts. 7×: χ² 2.4/37, x_σ .124(5), .981(22), 1.000(15), c 1.006(17). 1×: χ² 8.6, ln E −3.8, .949(11), 1.030(3). Imposed: 3.8/37, runaway after 15 e-folds. Conclusion drawn in Sections 1, 6.5, 7.2, README|
|4|corrected|list complete|
|5|corrected|all eight ratios below 1 (−.2 to −1.6 errors); best prior inside the grid everywhere|
|6|partly|Section 1: .997(11) with x_p(20) = .1270; see C3|
|7|corrected|χ² 5.1 against 10.0, shift +.0129|
|8|corrected|.0001–.0038|
|9|corrected|priors agree with `at5.py`; files present|
|"18"|corrected|Sections 1, 10, README|

The deviation counts (2/54, 7/68, 0/72) are right. `build_solution.py` returns both documents byte-identical.

## (c) Remaining errors, all MINOR

**C1. T3, ξ = 3.2, "+", ℓ ≥ 14.** After 80 e-folds this flow is beyond the separatrix (w = .0060 < .0111); it runs away after about 310. `checks5.py minfree 3.2` flags it and gives 1.0225(43), .9557(40); T3 prints 1.023(4), .957(4) without flag, because ξ = 3.2 was not refitted. So "every runaway is marked" is wrong. The quoted 1.014(12) does not change. *Fix:* refit; add "and one version at ξ = 3.2" in Section 1; explain † in T8.

**C2. Sections 1, 3, T2.** At ξ = 3.4, 3.5 the prior (.1; 4; 3) has ln E lower by only 1.2 and .3 and gives x_t/4x_p = 1.09(45), 1.11(47), c = .59(47), .56(47). The error rule ignores the widths of such alternatives: the printed errors are up to 2.4 times too small, and smaller than at 3.2. *Fix:* print "–" or these errors.

**C3. Section 6.4, T12, ξ = 3.5.** "Level x_t" .4883, "+3.4 errors" and .9856 use x_p = .1224 after 80 e-folds; Section 1 says that no such x_t exists. With x_p(20): .5066, +1.8, 1.0110. T6 also prints an error for this x_p; use "–".

**C4. Sections 1, 6.5, README.** That ξ = 3.5 and 4.0 lie beyond the end point is stated as a fact. It follows only from the AT analysis: 3.5 is 1.3 errors beyond ξ*, and T* = .29(2) of Alet et al. does not exclude T_c(4.0) = .297. *Write:* "which lies beyond the end point if the AT description holds".

**C5. Section 6.5.** "Larger errors because the largest sizes are missing": ξ = 3.4 cut to the same sizes gives .998(10), a factor 1.8 of the observed 4. "The last three points of the line" includes 3.5. Add that the second minimum violates (B) and (C) by 4.7 and 8.5 posterior errors.

**C6. Section 1.** "– = no version … converged" is wrong at ξ = 3.5 (T3: four did); write "version "+", ℓ ≥ 16 did not converge". "See the last item below" should name "Potts end". README: level 1 is useless at ξ = .02 too (Section 9).

**C7. Section 8.** x_p differs by ".001–.045": it is .0002 at μ₁ = .26. Write "up to .045".

## (d) Not checked

E5 and item 14 (d); other coefficients; spectra; literature values. All refits used the author's programs. At ξ = 3.4, 3.5 only the reference and four variations were refitted (they agree). Figure: by eye only.
