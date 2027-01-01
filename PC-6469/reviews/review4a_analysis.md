> AI review by a fresh-context subagent of the same model as the author (Claude Opus 5.6), written during the run; not independent, not human. (Header added by the submitter; the changes to this file are listed in `EDITS.md`.)

# Review 4a: analysis, claims, citations (PC-6469)

Start: Thu Dec 31 19:29:44 UTC 2026. End: Thu Dec 31 20:17:21 UTC 2026 (both from `date -u`).
Reviewed: `solution/solution.md` (618 lines, mtime 19:29:19 UTC, sha256 537a1740...79dca) and `README.md` (sha256 f51087cc...13f44). Both did not change during the review.
My scripts: `scratch/review4a/`. "Line n" is a line of `solution.md` unless README is named. G = 1, AdS radius 1.
The solver and the data of Sec. 6 are reviewed by referee 4b. I used the stored numbers and did not test them.

## Verdict on the five items

1. *Lemmas 1, 2, 4, 5, Prop. 3, (3.1).* All proofs hold; the use of Lemma 5 at the fold is legitimate, also with varying Ω₁; the gap is not in the lemmas but in 6.5, which uses Lemma 1(b) without its condition "regular member" (finding 1).
2. *Props. 4-6, corollary, strings of any shape.* All inequalities are correct and pass my own numerical tests; the status "leading order" is stated honestly.
3. *Limit problem 6.6.* (6.1)-(6.3), the membranes and 2r/(1+r²) are correct, but the step to "does not reach Ω₁=1 at finite charges" is incomplete (finding 2) and the statements about κ<κ* and about the supremum "≈ 0.8 for all Ω₂" are not supported for Ω₂=1.2 (finding 3).
4. *Logic and claims.* (B) and Lemma 2 support "no" for the equilibrium configurations that were computed; Sec. 0 and README contain some numbers and sentences that are stronger than Sec. 6, and README is stronger than `solution.md` in four places (findings 2-5).
5. *Citations.* The quoted equations are where the text says, with four exceptions: arXiv:1012.5081 (finding 6), the authors' own suspicion about large rings (7), arXiv:1808.02727 (9), a section number of arXiv:2305.08922 (10).

No fatal finding. The answer "no ring phase from the configurations treated" survives all my checks.

## Findings

### Must fix

**1. Sec. 6.5, last paragraph (line 561): folds are missing.**
Quote: "At fixed total charges a maximum of S over all Saturns plus gas is a critical point (equal T and Ω_i, Lemma 1(b)) or lies at the boundary of the family."
*Reason.* Lemma 1(b) needs a regular member. At a fold the S_I and J_I cannot be varied independently, so S can be stationary at fixed total charges with unequal T and Ω_i. Secs. 2 and 5.1 say themselves that the maxima sit at folds.
*Test.* I took the exact flat Saturn (four parameters, no equilibrium imposed) and searched all critical points of S_ring+S_hole at fixed (M,J) (`saturn_fold3.py`). I found 84. 37 have equal T and Ω. 47 have not; 46 of these are folds (smallest/largest singular value of the map to the component data < 10⁻⁶), one is numerically unreliable. Example: j=0.9141, a_H=0.852, T_ring/T_hole=1.40, Ω_ring/Ω_hole=0.877. So the dichotomy in the quote is false.
*Damage.* None of the 84 is a local maximum (32 minima, 52 saddles). In 2.99 million random flat Saturns S < S_static(M) always, and S ≤ 0.44 S_static(M) if the ring has more than 10 % of S (`satmax.py`). So the conclusion holds in the flat limit and is probably right in general. But for *fat, AdS-size Saturns with unequal T or Ω_i* the text has no valid argument for S<S*_K: Prop. 6 needs r₀ → 0, the table in 5.2 is, in your words, "not about actual Saturns of finite thickness", and the canonical-energy argument of Sec. 2 needs one K for all components (Sec. 2 says so). (B) of Sec. 2 asks for "all bare X". The gap is not listed in 6.7, in "What is not shown" (Sec. 0) or in README.
*Two smaller holes in the same paragraph.* "(as in the proof of Prop. 3)": that proof is for an isolated Kerr-AdS₅ hole, not for a hole inside a fat ring. The list of boundaries omits "ring touches hole" and "singular fat ring".
*Smallest fix.* (a) Write "is a critical point at a regular member (equal T, Ω_i), or sits at a fold, or lies at the boundary". (b) Quote the flat-space evidence. (c) Add to 6.7, to "What is not shown" and to README: "Fat Saturns with unequal T or Ω_i: S<S*_K is an argument [A], not computed; it was tested only for thin rings and in the exact flat family." (d) Optional, and better: the first law in arXiv:1201.0463 (Sec. 2.2, "First variation formulas": δM−ΣΩδJ−(κ/8π)δA=0) holds for every one-parameter family of solutions through the stationary one, not only along the stationary family. If such data exist with independent δA_I, δJ_I, a state with unequal T or Ω_i is not an entropy maximum, at a fold or not. Then the maximum over all states, if it exists, has common T and Ω_i, and the comparison for equilibrium configurations is enough. This is [A], but it needs neither a common K nor second-order perturbations. It would also shorten "Turning points [A]" in Sec. 2.

**2. Sec. 6.6 (line 573): "So J₁ and E grow like (Ω₁−1)⁻² at every (κ,Ω₂): the family does not reach Ω₁=1 at finite charges."** Used again in 6.4 (line 520), 6.7 item 2, 6.8 (A) and README line 3-4 ("because a ring always has |Ω₁| > 1").
*Reason.* The first half is right at each fixed κ. The second half does not follow, because f(κ) → 0 for κ → ∞. From (1.3): f = lim e²J₁ → π/(12√3 κ) = 0.151/κ. At fixed E this gives e = Ω₁−1 ≈ (0.151/(κE))^{1/2} → 0. Numbers from (1.3) at E=10:

| R | Ω₁−1 | J₁ | S | κ |
|---|---|---|---|---|
| 10 | 3.32e-3 | 9.9011 | 1.50e-4 | 1.38e3 |
| 100 | 3.33e-5 | 9.9990 | 1.54e-10 | 1.36e7 |
| 1000 | 3.33e-7 | 9.99999 | 1.54e-16 | 1.36e11 |

So Ω₁ → 1 *is* approached at finite charges, on the thin branch, with S → 0. The remark in 5.2 and arXiv:1412.5680 (abstract, Sec. 5.2) describe the same limit. What protects (A) there is (4.1), not the limit problem.
Three more points. (i) f>0 was computed only for Ω₂ ≤ 1.5 and for the listed κ. (ii) Ω₁>1 is built into the ansatz (6.1 says so), so 6.8 "(A) every ring and every equilibrium Saturn has Ω₁>1" is not a result of the runs. (iii) For Saturns the limit was not computed (6.7 item 3), and the text does not say what supports (A) for them. Your stored data contain the evidence: e²J₁ at κ=5.0 is 0.040, 0.031, 0.0286, 0.0280, 0.0277 for e=1.0, 0.4, 0.2, 0.126, 0.074, and at κ=3.0 it is 0.0525, 0.0469, 0.0449, 0.0443 for e=0.4, 0.2, 0.11, 0.075 (`sat_e2J_cut.py`, data cut of 6.2 applied). It levels off at a positive value, as for rings.
*Smallest fix.* "For κ in the computed range J₁ and E grow like (Ω₁−1)⁻². For κ → ∞ f → 0.151/κ; there (4.1) holds, and Ω₁ → 1 at fixed charges happens only with R → ∞, S → 0." In 6.8 (A): "The computed families have Ω₁>1 by ansatz and run to infinite charge at Ω₁ → 1; no ring or equilibrium Saturn with |Ω_i| ≤ 1 is known." Add the Saturn numbers. README: replace "because a ring always has |Ω₁| > 1" by "because every ring found here or in the literature has |Ω₁| > 1".

**3. Sec. 6.6 (line 592-594): "For κ<κ* only the membrane is left, with r<r* and therefore a smaller ratio"; "the extrapolated supremum is ≈ 0.73 for Ω₂=0 and ≈ 0.8 for all Ω₂". Not supported for Ω₂ above about 1.1.**
*Reason.* The first sentence is right for Ω₂=0, 0.5, 1 and, with your values, 1.1. For Ω₂=1.2 it fails (`merger.py`, `merger2.py`):
* For Ω₂>1 there are two membranes (two values of r) for each κ below a maximum. At Ω₂=1.2 the maximum is κ=0.164 at r=0.391. Your merger "by hand", κ*≈0.12 with r*≈0.487, is on the upper branch r>0.391. It cannot be on the lower one: there Se_K<1.08, and your strings already have Se=1.27 at κ=0.200.
* On the upper branch r *grows* when κ falls: κ=0.12, 0.10, 0.05, 0.02, 0 gives r=0.487, 0.500, 0.519, 0.526, 0.529 and ratio 0.787, 0.800, 0.818, 0.824, 0.827.
* The merger itself is not established at Ω₂=1.2. For Ω₂=0, 0.5, 1 both f−f_K and Se_K−Se are *positive* before the merger (your `limit_table.txt`). At Ω₂=1.2 both are *negative* where the membranes begin: I extrapolated your strings from κ=0.200 to κ=0.164 with nine polynomial fits and get f=0.1839-0.1841 against f_K=0.1858, and Se=1.36-1.41 against Se_K=1.08. On the upper branch f−f_K stays between −0.0021 and −0.0010 for κ=0.10-0.16, also where Se=Se_K (κ≈0.12-0.14). The error of f at the cold end is of the same size (direct and first-law f differ by 0.0029 at κ=0.200), so I cannot decide it. Without a merger the strings go on to κ → 0. There the fits give a ratio anywhere from 0.67 to 0.87.

*Consequence.* For Ω₂ between about 1.1 and 1.3 and κ<0.2 the supremum is not determined. 0.8 is the merger value for Ω₂ ≤ 1.1. Membranes in this range have up to 0.90 (Ω₂=1.1), 0.87 (1.15), 0.83 (1.2) at their T=0 end, r₀²=1−Ω₂²/2. All membranes, and my fits at Ω₂=1.2 and 1.3, stay below 1, so I see no sign of S>S*_K. But "≈ 0.8 for all Ω₂" (6.6), "≲ 0.8" (6.8), "extrapolated supremum about 0.8" (README line 14) and "margins of 20 % or more" (6.2 line 415, 6.7 item 1, README line 48) are not supported. Sec. 0 (line 20) gives ≈ 0.8 as the value at the merger, but it reads as the supremum. This is also the region where the margin is smallest, so it belongs into "What is not shown".
*Smallest fix.* "For Ω₂ ≤ 1.1 the largest ratio is the value at the merger, ≤ 0.79, and for κ<κ* it is smaller. For Ω₂ ≈ 1.1-1.3 and κ<0.2 the supremum was not determined: the coldest string has 0.712 (κ=0.200, Ω₂=1.2), and Kerr membranes in this range have up to 0.83-0.90." Use this in 6.6, 6.7, 6.8, Sec. 0 and README. Restrict "20 %" to the computed solutions.

**4. Sec. 0 and README: numbers and scope that Sec. 6 does not support.**
* README line 13: "S/S* ≤ 0.67 for E = 0.01–312". Your fold table has 0.672 at E=100 and 0.682±0.0035 at E=150. The two-spin fold has 0.680±0.004 at Ω₁=1.03. 0.67 is the largest value among *stored* solutions; the lines with Ω₁ ≤ 1.07 stop before their maximum ("coldest"). Write "computed solutions ≤ 0.67, fitted fold 0.68 at E=150". The same holds for README line 14.
* Sec. 0 item 4 (line 19): "with energies from 0.01 to 300". This is true for one spin only. Two spins: 0.069-67. Saturns: 0.023-30, with Ω₂>0 1.1-11.
* README line 15 and Sec. 0: Saturns "≤ 0.50". Neither place says that the limit Ω₁ → 1 was not computed for Saturns and that 6.5 expects about 0.6 there. Add it.
* README line 19: "Here the comparison is made for all sizes." Not for Saturns above E=30, and not for two spins above E=67 at finite charge. Write "for sizes up to and above the AdS radius (table)".
* README line 4: "No ring phase is added to the phase diagram." This is unconditional. Sec. 0 says "gets no ring phase from them". Use that.

**5. Sec. 0 item 3 and README "Result": for Saturns out of equilibrium the margin is zero. Only 5.2 says so.**
*Reason.* The remark in 5.2 says that S*_K is approached. I confirm it: hole a=0.4, b=0, Ω_c=1 plus a thin ring with J_r=1 at r=3.2, 10, 31.6, 100, 1000 gives (S_c+S_r)/S*_K = 0.907, 0.9888, 0.99885, 0.99989, 0.999999 (`satsup.py`). A reader of Sec. 0 or README sees "≤ 0.50" and "20 % or more" and will think that all Saturns are far below. An expert will ask exactly this, because such a Saturn is a natural competitor.
*Smallest fix.* One sentence in both places: "A Saturn out of equilibrium, with a hole at Ω=1 and a very light, very large ring in the role of the gas, approaches S*_K from below; it is not degenerate with it beyond leading order [A] (5.2)."

**6. Secs. 5.2 (line 361), 4.1, 4.2: "A light helical ring (arXiv:1012.5081)". The cited rings are different ones, and they do not balance in AdS₅.**
*Reason.* That paper sets |Ω_i|=n_iΩ and varies one scalar ("As a result one single equation is found"). With R₀²=1+R₁²+R₂² and R²=Σn_i²R_i² its action is ln I = ln R₀+ln R+(1/2)ln(R₀²−Ω²R²) for d=5. Both R₁ and R₂ must be stationary. For n₁≠n₂ this needs ∂/∂R₀²=0 and ∂/∂R²=0 separately, but ∂/∂R₀² = 1/(2R₀²)+1/(2(R₀²−Ω²R²)) > 0. So there is no equilibrium. Numerically d ln F/d ln R₁ = +180, d ln F/d ln R₂ = −180 at n=(1,2), R₁=R₂=10 (`heli1012.py`). Your own rings solve both equations with Ω₁/Ω₂ ≠ n₁/n₂, e.g. Ω=(0.99678, −1.00650); I confirm them.
*Smallest fix.* "Light helical rings (own solutions of both radial equations, `check_helical.py`; arXiv:1012.5081 imposes |Ω_i|=n_iΩ, which does not balance in AdS₅ for n₁≠n₂)."

### Minor

**7. Credit (Sec. 0, or Sec. 7, line 615: "leaves the large-ring case to future work").** arXiv:2412.06904, App. A, says more: "While we suspect that this conclusion also holds for large black rings, the lack of solutions for these objects stops us from reaching a definite conclusion here", and A.2 calls it possible "even that 'grey black ring' solutions exist at these energies". Quote both. Say that your result supports the suspicion, and answer the second point explicitly: no grey black ring among thin rings [M] and computed rings [N], because it would need |Ω_i| ≤ 1. At present this is undersold.

**8. The third source of `task.md`** (SciPost Phys. 20, 178 (2026), "restated as open") is not mentioned in `solution.md` or README. It is the journal version of arXiv:2412.06904: same title, authors and abstract (page stored by the project at 20:11 UTC today, `sources/scipost_20_178/page.html`). Say this and give the DOI 10.21468/SciPostPhys.20.6.178. Your section and equation numbers are those of the arXiv version; say so. If possible, check that the ring remarks (Sec. 1.6, App. A) are unchanged in the journal version.

**9. arXiv:1808.02727 (6.3, 6.4, README).** The theorem is for extreme rings "that admit biaxial symmetry". Add this. It also means that χ=1 has no regular AdS₅ ring behind it. So "every S² spin" (Sec. 0) and "all χ ∈ [0,1]" (4.1, 4.2) should read χ<1 for actual rings, with the remark that uniformity for χ → 1 is not shown.

**10. Sec. 1.3 (line 62): "(arXiv:2305.08922, Sec. 3)"** for the gas radius (1−ω)^{−1/2}. I find it in Sec. 1.3 (eqs. (1.8)-(1.9)), Secs. 4-5 and App. E, not in Sec. 3.

**11. Lemma 5 is about the difference, the tables are about the ratio (6.3, 6.4).** One line closes this. At fixed (E,J₂): d ln(S/S*_K)/dJ₁ ≤ −Ω₁/(TS)+1/(T₀S*_K) < 0 if S<S*_K and T<Ω₁T₀. So the ratio is also largest at the fold.

**12. (6.3) needs a condition that is not stated.** S*_K → π(D²−J₂²)/D holds only if J₁ is at least the value of the seed hole, J₁ ≥ (1−b²)³D²/(π(1+b²)), b=J₂/D. Below it the formula is too large, and S/S*_K would be underestimated. I checked it: all your limit strings satisfy it (quotient ≥ 2.08), and so do all membranes with T>0 (`seedcond.py`). State the condition and this result.

**13. "Regular" and equilibrium Saturns (Sec. 2, 6.8).** The computed equilibrium Saturns form a family with 2 or 3 parameters. Its map to the component data (S_I,J_I) has rank 2 or 3, never 4 or 6. So the components cannot be varied independently, no member is "regular" in the sense of Sec. 2, and Lemma 1(c) does not apply as written. Fix: for common T, Ω_i use the totals, dE=TdS+ΣΩ_idJ_i, and call a member regular if (S,J₁[,J₂]) are local coordinates.

**14. Sec. 2 (line 145): "If not, no ring horizon occurs in microcanonical equilibrium."** At folds this is [A], as 6.8 says. Add it here.

**15. Corollary in 4.2 (line 254).** Add ε₀ ≤ 1/3; (4.2) is proved only there.

**16. 6.4 (line 519): "it changes by less than 0.013 for Ω₁ ≤ 1.7".** This is the change relative to s=1. The full range in the table is 0.018 at Ω₁=1.03 and 0.017 at 1.07. Write "differs from its value at s=1 by less than 0.013".

**17. Sec. 0: "about 1950 stationary solutions".** 6.3-6.5 list 846+1118+252+63=2279 solutions. 1955 is the number of different parameter values (log). Say which.

**18. Undersold: moving rings.** Centre-of-mass motion (the "Revolving Black Holes" of arXiv:2305.08922) adds charges with ΔE ≥ |ΔJ₁|+|ΔJ₂| at no entropy. This is the same cone C. So Lemma 2 covers revolving rings and revolving Saturns without extra work. One sentence in Sec. 2.

**19. 6.4, "Coverage" (ii) (line 522-523): "κ → 0, Ω₂/Ω₁ ≈ 0.7, where regular extremal rings meet singular ones".** The number should be 1. For the flat Pomeransky-Sen'kov ring the extremal line (κ=0, S>0) has Ω₂/Ω₁=(1+ν)/(2√ν) ≥ 1, the singular line (κ → 0, S → 0) has Ω₂/Ω₁=2√ν/(1+ν) ≤ 1 (`pscorner.py`). They meet at 1, as the same paragraph says later ("κ → 0, Ω₂ → Ω₁"). The header of `folddbl.py` has the same 0.7.
Also, the argument "the fold is the worst case" assumes a fold at each (E,J₂). In flat space there is none for J₂ > 0.8 J₂,max, J₂,max=4π(M/6π)^{3/2}. J₁ then falls up to the end ν → 1, where the ring meets the extremal Myers-Perry hole (`psnofold.py`). The ratio there is (1/4)(1+√t)^{3/2}(1−√t)^{1/2} with t=1−J₂/J₂,max < 0.2, so at most 0.324. This is harmless in flat space. But 6.4 and 6.7 item 3 should name the region "no fold" next to "s<0.35 at the fold".

## Points of review 3

I compared the text with `reviews/review3.md`. The must-fix points are repaired: status of (5.1), rank-4 remark, status line of 4.3, close rings (now with the correct reason). The minor points are repaired as well: c=0.53 [P] and 0.257 [N], variation g−ε(...) in Lemma 1, label [A] at folds, helical value 0.215 [N], inputs of (3.4), conditions in "Use:" of Lemma 5, box edge in 5.2, Sec. 6 present, helical sentence in Sec. 7, case J₁=J₂=0. What is left over is the attribution to arXiv:1012.5081 (finding 6).

## Checked and found correct

| Statement | How | Result |
|---|---|---|
| Lemma 1 (a)-(c), Lemma 2, case J₂=0 | by hand | hold with the stated conditions |
| Prop. 3: coordinates (S,J₁,J₂), compactness, T=0, S=0, \|a\|→1 | by hand | every step holds |
| S*_K of `gg_entropy.py` | own code (`kerr.py`: minimum of E at fixed S), 60 random charges | largest relative difference 1.7e-9 |
| (3.1), Lemma 4, (3.2)-(3.4) | by hand; 200000 random points | ratio to bounds 1.000002 and 0.999996, 0 violations |
| Lemma 5 (a),(b), one-sided derivative, semicontinuity, J₂=0, T₀=1/π and 1/(2π) | by hand; finite steps of 2 % | T₀dS*/dJ₁ ≥ −0.99996 (J₂=0), ≥ −0.950 (J₂>0) |
| Lemma 5 in 6.3 and 6.4: direction of J₁, varying Ω₁ | by hand | T<Ω₁T₀ is a condition at each point, so varying Ω₁ is allowed; J₁ grows away from the fold on both sides, so "worst case at the fold" is right |
| (1.1)-(1.3), (4.1), charges with χ, Jacobian, first law | derived from the string stress tensor; sympy and numbers | equal to the text |
| Prop. 4: 2.76, 3, 2.29, 6.31, 1.22, discriminant | by hand; 400000 thin rings, R=1e-4..1e4, ε=1e-6..1/3 | S/S*_K ≤ 0.7697; ratio to bound (4.2) ≤ 0.919; table reproduced (0.0245, 0.0773, 0.1351, 0.2565, 0.4614, 0.7697) |
| Corollary | by hand, same sample | c(0.1)=0.529 proved, 0.257 numerical |
| Closed strings of any shape, \|Ω_i\| ≤ 1 | 6000 random curves | d ln F/d ln λ ≥ 0.78, 0 violations |
| Dominant energy step, δ ≥ c₁r₀ | same curves, every point, every timelike K | density of δ positive, δ/E ≥ 0.073 |
| 4.3: two terms of δ do not cancel | R=1e-4..1e4 | amplification 1.555-1.667 |
| 5.1: −det h, \|K\|² | own Kerr-Schild metric, 60 digits, 4000 cases | relative deviation 2e-41 |
| Prop. 5, order-one bound | 40357 cases | (x−x₊)d ln/dx ≥ 1.62 (text: ≥ 1) |
| Off-plane orbits [N] | own code, 9.7e5 orbits, critical ones with 80 digits | d ln/d ln r ≥ 1.07, 0 violations |
| Prop. 6 | by hand; 18600 light rings, both signs of Ω_r | (S*_K−S_c−S_r)/S_r ≥ 124, 0 violations |
| (5.1) | by hand | \|K\|²=(1−2λ)/3, M_r−J_r=πr₀X²(6−9λ)/(4(1−2λ)), minimum 3/(8r₀) at λ=1/3; gives 2.75, 0.88, 0.25 of the table |
| 5.2 remark, helical ratios | own code | 0.765, 0.941, 0.985; S*_K(11,5,5)=2.941; min E−J₁−J₂ at J₂=5 is 1.892 |
| (6.1) | full Riemann tensor of the printed metric (sympy) | constant curvature −1; ∂_z null |
| (6.2), membrane formulas, 2r/(1+r²) | exact Kerr-AdS₅ at 1−a=1e-25 | deviation 9e-25 |
| (6.3) | by hand; exact seeds | correct under the condition of finding 12 |
| Flat limits | exact formulas | ring cusp κ/Ω=0.866, 0.35355; two-spin fold falls to (1/4)(1+1/√5)^{3/2}(1−1/√5)^{1/2}=0.32361 (text: 0.324); equilibrium Saturn 0.288 |
| Citations | sources opened again | arXiv:2412.06904 (2.26), (2.32)-(2.35), (2.41), (4.1)-(4.6), missing 1/4 in (2.35), Sec. 1.6, App. A; 2305.08922 (3.11)-(3.15); 0806.1954 (2.8)-(2.24), (3.8), Sec. 5.2, p. 22; 1412.5680 (i)-(iv); 1512.02644 Theorem 1; 1201.0463 identity (flat vacuum); hep-th/0702111 first law, Sec. 5, 0.925 and 0.81: as quoted |

*Honesty of labels.* [P], [M], [N], [A] are used correctly in Secs. 2-5. The assumptions (G1)-(G4) and the first law with one term per component are stated where they are used. Condensates (black resonators, hairy rings) are excluded by (G2); this is said.
*Answer to `task.md`.* The question is answered for rings with one and two spins, for equilibrium Saturns and for gas-dressed versions. Saturns out of equilibrium are answered for thin rings and in the flat limit only (finding 1).

## Not checked

The solver, the data and the fits of Sec. 6 (referee 4b). The novelty searches of Sec. 7 (offline). Whether the merger exists for Ω₂=1.1 and 1.2: like the text I only extrapolate (for 1.1 my fits agree with your values: κ*=0.33-0.34, r*=0.47-0.49).
Process: I wrote only to `scratch/review4a/` and this file. My scripts imported `gg_entropy.py`, `limit_table.py` and `saturn_flat.py` read-only; no file in `solution/` was changed by this.
