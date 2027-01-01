# Review final_2: last reading of the whole document (integration review)

Start: Wed Dec 30 22:36:35 UTC 2026. End: Wed Dec 30 23:08:47 UTC 2026 (both from `date -u`).

**Version read** (md5 checked at the start and at the end): `solution/solution.md`, 1953 lines, 4457f2982e37188e3cdb0cb31253d6b6 (= output of `build.py` on the current parts, rebuilt in a copy); `README.md`, 19edef5516f22bc4b8b7e5bbc8c1ca3e; `status.json` of 22:35:43Z. Line numbers refer to these versions.
Own scripts and outputs: `scratch/referee_final2/`. I changed no existing file.

## Verdict: correct after minor fixes

I found no wrong theorem, no gap, no wrong sign and no wrong quotation of an older part. The four passages that nobody had refereed (point 6) are correct; I checked each of them by hand and with code of my own. What must change are three sentences in the text around the theorems (one of them also in README.md) and one outdated sentence in status.json.

## (a) Must fix

1. **solution.md, line 1203 (F.7, "Not covered" (a)); the same conclusion in README.md, line 53.**
   Words: "At the values (P1), which are dense for type I, smooth solutions with this throat and an odd mode do exist near the horizon (remark at the end of C.5); so these exceptions are not an artefact of the method."
   *Wrong as stated:* the mode of (C8) has the parity (−1)^ℓ under both reflections, so it is odd only for odd ℓ (C.5 and line 892 say so). At H=72/19 (P1) holds only for n=2, ℓ=8, and by G.4, Step 3, there is no odd mode at all for λ=0 and rational λ: this throat is excluded. The conclusion is too strong as well: the solutions (C8) are not rings, so they only show that a local argument is not enough.
   *Correction:* "At the values (P1) with odd ℓ, which are dense for type I, too, smooth solutions with this throat and an odd mode do exist near the horizon (remark at the end of C.5; they are not rings); so an argument at the horizon alone cannot remove these exceptions."
   *README, line 53:* replace "so this is not an artefact of the method" by "so an argument at the horizon alone cannot remove them" (status.json already has this wording). The heading in C.5 (line 840) can stay: it is about Theorem C, whose conclusion does fail there.

2. **solution.md, line 1467 (H.1, "Not covered" (a)), and line 1744 (H.9, last paragraph).**
   Words: "So with this method no interval of ε can be excluded completely." and "This does not remove all exceptional values either."
   *More than is proved:* H.9 proves density for the sector (+,−). Its modes are odd under 𝓡 but even under P_x, and for λ=0 the method (Theorem F, part 1 (b), for both reflections) also needs a mode that is odd under P_x. That such values remain is only seen numerically, at one value of ε on the continuation of the branch. The statement of H.9 itself (line 1735, "as long as only the odd modes of 𝓡 are used") is right.
   *Correction, line 1467:* "So with the odd modes of 𝓡 alone no interval of ε can be excluded completely. (For λ=0 there is a second reflection; whether it helps is known only numerically, see the end of H.9.)"
   *Correction, line 1744:* "Whether exceptional values remain in every interval if both reflections are used is not proved. Numerically some remain along the continuation of the branch (`code/thmH_numerics.py exc 40`, full linearised 5D equations): in the sector (−,+), which is odd under both reflections, an exponent passes through n=4 at ε=0.93984. In the sector (+,−) one passes through n=3 at ε=0.99409."

3. **status.json, "verified", last sentence.** "All published commands were rerun at 15:04-15:12 UTC …; the commands of part E … at 16:48-16:50 UTC" is outdated: the commands for parts G, H, J, for Corollary F9 and for (C8) were written later. Replace it by the rerun of 22:18 UTC and later (`scratch/final/rerun_HFJ_1`, `rerun_HFJ_2`); its result is under point 3 below.

## (b) Optional

1. Line 1775, "The values of |λ| that are excluded for 4/3∈𝖨 cannot be admitted either", and the title in line 1865: proved for ½ and for (J−4)/2 with 3≤j≤40. The restriction stands in the next lines; better put it into the sentence and add "for j>40 not checked".
2. The labels (D1), (D2), (D3) have two meanings: conditions for type II in (C4) (lines 741–747) and formulas of part D. In line 892, inside part F, (D1) has the first meaning, everywhere else in part F the second. Rename those of (C4), or write "(D1) of (C4)" in line 892. (J12) is printed after (J13), (J14).
3. C.5, lines 844–845: there is a shorter and stronger reason. ∇F=0 for (C5), but ∇_rF_{rφ}=½𝓑 sinθ ∂_θΨ≠0 for (C8) with c≠0. So (C8) is not even locally isometric to (C5), whatever the isometry does to the group action.
4. Line 1953, "last digits can differ by one or two units": in the table of H.8 the largest difference from the rerun is 4 units (n=8, M1: −1.77643 in the table, −1.77639 in the output). Say "by a few units".
5. Line 1427, "with one exception": in the rerun there are two (σ=−1: s=0.08 odd, s=0.10 even). With one thread I get none for s=0.08, so the count depends on the machine. Say "with one or two exceptions".
6. Running times contradict each other: `README_codes.md` line 1 ("Every command runs in less than about 30 s") against its lines 28–33; `thmF_modes.py near zd … 12`: "about a minute" (line 1932), "a few minutes" (`README_codes.md`, line 23), "several minutes" (README, line 33).
7. Line 42 (section 0, Corollary J5): add |λ|=1, as in the corollary.
8. Line 1776: for |λ|=½ the type II horizons have H=4/3 exactly, not "near H=4/3" (h=2μ𝓑).
9. `thmF_first_order.py`, line 22, prints "for every h != 0", but the denominators contain h²−4 (H=4, outside the range).

## (c) What I checked, point by point

**1. Claims against proofs.** I compared every sentence of section 0 (table, main statements, "What is not settled", "Status of the claims"), README.md and status.json with the theorem behind it: hypotheses (regularity, (R2), C³ for locally AdS5 ends), quantifiers in λ and in the parameter, exceptional sets, |λ|∉{½, 4, 8, 13, …}, and "global" against "locally AdS5". Apart from (a) 1–3 they say what is proved. In particular the table distinguishes correctly what Theorems G and H give for rings and for locally AdS5 ends.

**2. How H, J and F9 use the older parts.** Each quotation was looked up and compared by hand, with the meaning of the symbols:
* *Part H.* ∂₁=k=v and the odd tilt agree with F.1; the formulas for γ, h, 𝖥 and the field strength follow from (D1)–(D3) and B.2, B.3; G.2, Steps 1–3 and 5, do not use k∦v or a fixed Λ, as claimed; (G6) with k^{φ²}=0; Theorem F, part 1 (b), and F8 are applied within their hypotheses (Λ<0, i.e. ε≠0). At λ=0 one has ω≡a₂≡0, so P_x is a reflection.
* *Part J.* v→C²v gives C²=1 with the stated change of Γ, k, Φ; |Λ|γ=(3H−4)/(6H); (J1)–(J3) are (P2), q(−h(n+1))=0 and (CS0) at n=0 with h/𝓑=−σ√H; (J2) with j=3 is (G11), (J1) with j=8 is H=72/19; 𝖵 and R^∘ as in G.3; smallest elements 2 and 2.3512 of 𝖡_λ; C²>0 from F.2 is used for Λ<0 only; J.6 uses the Gauss radius Γr, not the r of (D1), and does so consistently.
* *Corollary F9.* C.4, Steps 4 and 5, use at order n only the conditions of that order; Proposition F2 and Lemma F4 are used for Λ=0 only where the sign of Λ does not enter; the row ℓ=0, n=1 of the table in C.4 agrees with part 2.

**3. Numbers and commands.** The folder `rerun_HFJ_1/code` contains exactly the published scripts, apart from the three that `rerun_HFJ_2` replaces. All commands: exit 0, no False/FAIL except the three lines in `m1_known_solutions.py` that line 1953 announces, nothing on stderr.
F.5 (the table, 193=43+30+55+65, 113/108/105 besides n=1, 0.0014, the horizon without reflection), F9 (nine values of ε), H.7, H.9 (0.9940915, 0.9398350), J.7 (all numbers) and B.4 agree with the outputs. H.8 agrees up to (b) 4.
G.5: all 16 rows of the two tables (160 exponents) agree to the last digit, and so do the ranges of Γ and |k|²/Γ, the residuals, "35 to 78", "115 to 125" and "3 to 11" (`cmp_G5.py`); 0.0795, 0.0016 and −0.048s follow from the table. The only point is (b) 5.
The arithmetic of G.4, Step 3, which was rewritten after the last report on part G, is right (`g4_arith.py`: both end-point values and minima, all factorisations, and a search for n<4000 that finds only n=28, ℓ=174).

**4. References.** Own script (`refs.py`): all section numbers, equation labels, theorem names and file names exist, no label is defined twice within one part (across parts see (b) 2), every script is in "Reproduction" and in `README_codes.md`. arXiv numbers agree between README, novelty.md and solution.md. The two quotations from arXiv:2611.26287, the footnote mentioned in J.4 and the section numbers of arXiv:1104.2260 agree with the local copies of the sources.

**5. Reviews.** There are 18 reports; the grouping 6+3+3+6 in section 0 is right, and all of them say "correct after minor fixes" (G2_1 for some of its items, "correct" for the others). I compared the versions that the referees read (still in `scratch/`) with the present text, word by word: A–F against F8_1, E against E2_1, G against G2_1, H against H_1, J and F9 against J_1. Every new piece of mathematics is either in the list "Not refereed" or was proposed by the referee.
The must-fix items of H_1, J_1, F9_1, G2_1 and E2_1 are all worked in; for the older reports I checked samples. One extension that a referee proposed and nobody had read again, the last statement of Theorem H for every λ∉𝒮, is correct. After this report the last sentence of "Status of the claims" (line 48) can say that the four passages of point 6 have been refereed, too.

**6. The four unrefereed passages.**

*(i) Remark at the end of C.5: correct.* Own 5D code: for g₀+Ψ(r,θ)ξ^♭⊗ξ^♭ only E_rr, E_rz, E_zz are non-zero and all are multiples of [(4𝓑²−h²)Δ_{S²}+2h²(r²∂_r²+4r∂_r+2)]Ψ; the Maxwell equation holds and F∧F=0, so every λ is allowed. For Ψ=r^{n−2}P_ℓ this is (P1).
|∂_z|²=1+ch²rⁿP_ℓ and −det Gram=h²r², against 1+2cy and h²y² for (C5); the argument also covers isometries that only normalise the algebra. The mode has order n and parity (−1)^ℓ under 𝓡₁ and 𝓡₂, and is not a gauge mode, because ∇F changes. (P2) at the order n−2 is (P1) at the order n. The values are dense, also with odd ℓ.

*(ii) H.9: correct.* By hand: the terms in 𝖪−𝖪⁰ have relative form bound 0; orders 1 and 0 of the Bessel singularities; parity halves the count, three components give 3√J L/(2π); L=π(1+5ε⁴/24+…); continuity by min-max; exponents {0,1} and {0,0} at the poles without logarithms, so the eigenfunction is smooth; it is no gauge mode for n≥2.
Own Galerkin code: L/π=1.000331 at ε=0.2 (formula: 1.000333), counting function within 1.3 % of the law. Own linearised 5D code, tested on BTZ×S² (1.92935, 1.98138, 2.03693): sector (+,−), ε=0.99409: 3.000005; sector (−,+), ε=0.93984: 3.99998. So the two crossings are right. The remark on the two reflections is right as to the symmetries; for its wording see (a) 2.

*(iii) Remark at the end of J.4: correct.* (J13) is an identity (sympy). (J14): own expansion to third order with symbolic S₁, S₂, l for j=3, 4, 5 gives the stated α, d, e; own collocation of the nonlinear equations gives S₁=11.98497, 10.31767, 9.83626 at l=2.5·10⁻⁷. By hand: the image of T_*, the choice of Pr, 2κ_U+κ_Π=o(|κ|), nondegeneracy, implicit function theorem.
(ii): codimension 2, one relation from (J13), ∂_l𝗁≠0 by the two derivatives given. Own nonlinear test (`p6iii_part_ii.py`): for 9 choices of (λ, condition, j, σ) with H₀∈(4/3,4), three amplitudes each, the inhomogeneous solution exists (residual ≤2·10⁻¹⁴) and its H tends to H₀.

*(iv) Equation for X₇ in Corollary F9, part 2: correct.* By hand: S² part of the Ricci tensor of g₃+e^{2D}dΩ², sources, linearisation 𝓑²(H+4/3), □rⁿ=h²n(n+1)rⁿ, hence (3H−4)X₇=0 at n=1; mean of ψ=−4𝓑²X₇/a². Part (1b) of the script checks the same four steps.

**Not checked:** the proofs inside the older parts (as instructed), the content of papers that are not in `papers`, and (J14) for j>5 other than through the output of `excl`.
