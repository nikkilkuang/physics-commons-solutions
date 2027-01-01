# Integration review 3: section 0, README.md, status.json, novelty.md, corrections of review_K_2, references, reproduction, additions to part N

Referee with a fresh context. Start: 2026-12-31 13:04 UTC. End: see the last line.
Subject: the frozen copy `scratch/final/v3/frozen/` (ROOT). Line numbers of section 0 are those of `parts/00_header.md` (= `solution.md`). Placeholders @…@ were ignored. Part L, Lemma K0 and K.9 are refereed by someone else; I read them only as the source of the summary sentences. No existing file was changed, no network. Own scripts and outputs: `scratch/final/v3/ref_int/`.

## Verdict: correct after minor fixes

No theorem is affected. The claim type is right ("negative result" in README.md, status.json and the title), and all three documents say plainly that rings in global AdS5 are not settled in general. But several summary sentences claim more than Theorem K, Theorem L and Corollary K7 prove: condition (R1′) is missing where horizons that are not smooth are included (review_K_2, (a) 2, had corrected this for Theorem K; the correction was lost when section 0, README and status were rewritten), and Corollary K7 is quoted without some of its hypotheses. One number in the table of N.4 is wrong.

| Step | Decision |
|---|---|
| 1. Theorems A, B, B2, C, D, E, F, G, H, J, Corollaries F8, F9, J4, J5 in section 0, README, headline | agree with the parts |
| 1. Theorems K, L, Corollaries K5, K7 in the summaries | paragraphs "Theorem K", "Corollaries K5, K6", "Theorem L" right; short versions too strong: (a) 1–3 |
| 1. novelty.md; status.json, novelty | two rows claim too much: (a) 4; wording: (b) 3 |
| 2. review_K_2 (a) 1; (b) 1–5; (c) 1–4 | worked in correctly |
| 2. review_K_2 (a) 2 | right in part K, F.7, J.6, "What is not settled", README Limitations, open_issues; lost in the answer list, README Result 3, headline: (a) 1 |
| 2. `thmK_rational_search.py pairs` | program right; result confirmed by an exact independent method |
| 3. Sections, labels, theorem numbers, files, quoted program lines, quoted issues of reviews | nothing missing; "Where to start" incomplete: (b) 6 |
| 3. Table of the reviews | all 22 reports listed, coverage as stated; some later passages have no report: (b) 7 |
| 4. Reproduction | all 11 commands exit 0, numbers as in the text; lists complete |
| 5. Part N, additions | right, except one entry of the table: (a) 5 |
| 6. Language | undefined terms: (b) 1 |

Which hypotheses are needed, and where the summaries omit them:

| Statement | needs | omitted in |
|---|---|---|
| Theorem K | (R1′), (𝖠1), (𝖠2) | (R1′): l. 25, README Result 3, headline; (𝖠1), (𝖠2): headline |
| K5, K6 | C^∞, (𝖠1), (𝖠2) | K5: l. 32 |
| K7 | topology of Theorem A, (𝖠2), (𝖠3), (R1′); for the countable set C^∞ | topology: l. 21, 67, README, open_issues; (𝖠2): l. 67, README, open_issues; (R1′): l. 54 |
| L, parts 1, 2 / 3 / 4 | (R1′) / (R1′), (𝖠1), (𝖠2) / C^∞, (𝖠1), (𝖠2) | (R1′): l. 26, README Result 3, headline; (𝖠1), (𝖠2): headline |
| F1 (III), G part 2 (locally AdS5 ends) | C^∞, (R2); G also ϱ²g∈C³ | nowhere |
| F8, G, H, J4 (rings in global AdS5) | C^∞ | nowhere; but see (b) 1 |

## (a) Must fix

**1. (R1′) is missing where horizons that are not smooth are included.** By K.8 rings without a near-horizon geometry are what one should expect for extremal limits of dipole rings; so "even if the horizon is not smooth" is wrong as it stands.
 * Section 0, l. 25: "F∧F=0, for all parameters, and even if the horizon is not smooth (**Theorem K**)" → "F∧F=0, for all parameters (**Theorem K**); the horizon need not be smooth, but the ring must approach a near-horizon geometry like a power of r (condition (R1′) in K.1; every smooth ring does)". Same line, end: "So every extremal ring in global AdS5 has F∧F≠0 somewhere" → "So every extremal ring in global AdS5 with (R1′), in particular every smooth one, has F∧F≠0 somewhere".
 * Section 0, l. 26: "(**Theorem L**; the field is arbitrary)" → "(**Theorem L**; the field is arbitrary; (R1′) is assumed, a smooth horizon only where it is said)"; "So an extremal ring in global AdS5 must rotate" → "So an extremal ring in global AdS5 with (R1′) must rotate".
 * README.md, Result 3, first bullet: "for all parameters and even if the horizon is not smooth" → "for all parameters; the horizon need not be smooth, but the ring must approach a near-horizon geometry like a power of the distance ((R1′), see Limitations)". Second bullet: "horizon not necessarily smooth" → "horizon not necessarily smooth, but with (R1′)".
 * status.json, headline: "but proved in these cases: F^F=0 (every lambda), static rings …" → "but proved in these cases, for rings that approach a near-horizon geometry like a power of the distance (every smooth ring does): F^F=0 (every lambda), static rings …", and after "smooth ones for |lambda|=1)": "(F^F=0 and the statement on the S2: for the conformal boundary of AdS5 and without closed timelike curves)".

**2. Corollary K7 is quoted without some of its hypotheses.** It is proved for the topology of Theorem A, without closed timelike curves, and with (R1′).
 * README.md, Result 2: "smooth solutions with F∧F=0 and the boundary ℝ×S¹×S² (product metric)" → "smooth solutions with F∧F=0, the topology of Theorem A, the boundary ℝ×S¹×S² (product metric) and no closed timelike curves".
 * status.json, open_issues, second entry: "(for F^F=0 and a product boundary only …" → "(for F^F=0, the topology of Theorem A, a product boundary and no closed timelike curves only …".
 * Section 0, l. 21: add "the topology is that of Theorem A"; l. 67: "If F∧F=0 and the boundary is a product" → "If F∧F=0, the topology is that of Theorem A, the boundary is a product and there are no closed timelike curves".
 * Section 0, l. 54: "let F∧F=0, and let there be no closed timelike curves" → "let F∧F=0, let (R1′) hold, and let there be no closed timelike curves"; last sentence: "such solutions exist" → "such solutions exist (constructed numerically)", as in K.9.

**3. Section 0, l. 32:** "Theorem K, Corollary K6 and the statements …" → "Theorem K, Corollaries K5, K6 and the statements …". K5 is used in l. 34 and l. 66 (README and open_issues are right).

**4. novelty.md, table.**
 * Row arXiv:0907.0410: "static data with sections S¹×S² exist for λ=0 only (Theorem D), and by Theorem L they do not belong to a ring in global AdS5". The second half is not proved: part 1 of Theorem L excludes static *rings*; a ring that is not static but has a static throat (k=0, λ=0) is not excluded by it. → "…, and by Theorem L no *static* ring in global AdS5 exists".
 * Row arXiv:hep-th/0402149: "no extremal ring with F∧F=0 at all" → "no extremal ring with F∧F=0 that satisfies (R1′), (𝖠1), (𝖠2)". Row arXiv:2611.26287: "a near-horizon geometry in the sense of (R1′) and the conformal boundary of AdS5" → add "and no closed timelike curves" (as in K.8).

**5. N.4, table, row "residual, r≤0.98 min r_∞ ; 0.5≤r/r_∞(x)≤0.995", column (a):** "2·10⁻⁵" → "5·10⁻⁵". `numN_eval.py outside L175a.pkl::224:1.9` prints 0.09, 1, 2, 3, 4, 4, 5 (·10⁻⁵) at r/r_∞=0.5, 0.8, 0.9, 0.95, 0.98, 0.99, 0.995, in the complete rerun and in my own run (2·10⁻⁵ is the value at 0.9). Columns (b), (c) and N.5 are right.

## (b) Should fix

1. **Terms that are not defined in section 0 and README.** Add before the answer list: "ξ: the Killing field that is null on the horizon; ∂₁, ∂₂: the rotations of the S² and of the S¹; *throat*: near-horizon geometry; *mode of order n*: a solution ∝rⁿ of the field equations linearised about the throat; *gauge mode*: one that comes from a change of the cross-section; *no rotation along a circle*: its Killing field is orthogonal to ξ and to the other rotation. Where nothing else is said, the horizon is C^∞." At present ∂₁ is used in l. 36 and explained in l. 52, "rotate" is explained in l. 55 only, "throat" and "gauge mode" nowhere. Also: v (l. 49, 56) → "the Killing field that vanishes at the poles"; f>0 (l. 44) → "∂_v timelike in the whole exterior"; h²/𝓑² (l. 57): add h²/𝓑²=4/3+2|Λ|/𝓑². README: explain "throat" and "rotation" at the first use, and say that K.1, C.5, … are sections of `solution/solution.md`.
2. **Section 0, "What is not settled"** omits one case. F.6 allows every metric on ℝ×S³ and closed timelike curves; so add: "rings with F∧F=0, or without rotation along the S², whose conformal boundary is not the standard one or that contain closed timelike curves (K.8 says what the proof of Theorem K needs)".
3. **Summaries of what is new.** novelty.md, Conclusion: "a proof that extremal rings in global AdS5 cannot be static or must rotate along the S² (Theorem L)" → "a proof that extremal rings in global AdS5 cannot be static, and must rotate along the S² for λ=0 and, if smooth, for √3/2≤|λ|≤1 (Theorem L)". status.json, novelty: "all-orders rigidity of S1xS2 horizons" → "… of the homogeneous S1xS2 horizons, outside a countable set of parameters"; "local uniqueness of BTZxS2 …, uniformly for Lambda -> 0" → add "(outside a discrete set of parameters; uniformly unless |lambda|=1/2, 4, 8, 13, …)".
4. **Section 0, l. 34:** "which leaves very few values" → "which leaves no value for |λ|≤1 outside a countable set of λ; for |λ|=1 two values are known". l. 52: "|ξ|² can change its sign along the horizon only once" → "|ξ|², taken near the horizon, can change its sign only once along the S²" (on the horizon |ξ|²=0).
5. **Section 0, l. 74, "Proved":** add Lemma K0. The list of results that rest on the kernels of Theorem C and Lemma F5 is incomplete: add Corollaries F9, J4 and parts 2, 3 of Theorem G.
6. **Section 0, l. 101, "Where to start":** Theorem K also uses C.1 (types, form (C1)); part E also uses the majorant argument of A.3 (existence for |λ|>1, E.1).
7. **Reviews (l. 80–95).** The last remark in D.1 (purely electric and static data) is new; it is quoted in l. 49 and README Result 4 and used in Lemma K0, but no report is named for it. I checked it by hand: it is right (F_N=Φdr∧dv with constant Φ, k^iΦ=0; k≠0 gives a vacuum horizon, k=0 contradicts part 2 of Theorem D). This report also covers, after the reports in the table: the final version of `pairs`; in part N the modes `report FILE::DEG:R` and `outside`, the second resolutions and the remark on stability. These can leave the list "Not refereed".
8. **status.json, "verified":** "Every published command was rerun on a fresh copy". The complete rerun (`rerun_K_1`) had older versions of `thmK_equations.py` and `thmK_rational_search.py` and did not contain `thmL_equations.py`. Say that these three were rerun separately in the final version. (I did this; numbers as in the text.)
9. **K.1, sentence after Theorem K:** "an extremal ring in global AdS5 with (𝖠1), (𝖠2) must have F∧F≠0 somewhere" → "… with (R1′), (𝖠1), (𝖠2) …".

## (c) Suggestions

1. l. 29: the two curves of Theorem G, part 2, are excluded for rings, too. l. 52: "while for Λ≠0 an identity" → "for Λ<0" (Lemma K3). l. 58: "exceptional parameter values" → add "for the reflection used in the proof" (H.9, last paragraph).
2. Part 2 of Theorem L holds for all asymptotics (L.1). This is a further result for locally AdS5 ends and could be added to answer 2.
3. README, Limitations: Theorem L also says nothing about rings with λ=0 that rotate along the S² only. status.json: explain B ("magnetic field on the S2").
4. README: "(40 s)" for the two programs; I measured 58 s on the busy machine. `pairs` prints "smallest distance 9.0e+00" if there is no close pair.
5. README_codes.md, `thmK_equations.py`: A6 checks (K1′), only A7 is about near-horizon data. L.3: "Let P, Y, Z, D be as in K.2" → "P, Y, Z, D and R". L.4, part 1 (iii): T and Z are the functions of D.3, not the Killing field T of part 1 and not Z=g(∂₂,∂₂) of L.3; q is the dipole charge in L.2 and the metric of K.2 in L.3. Say so.
6. l. 76, "Numerical only": the sentence in E.1 that the radius of the S² falls below 0.09a is numerical, too.

## What was checked, and how

* **Claims.** Parts A–G, J–L and N read; of part H: H.1, H.2, H.7–H.9. Every sentence of section 0, README, status.json and the conclusion of novelty.md compared with the theorem it quotes. Recomputed: 𝓑²/|Λ|=6/5 and 147/190; the excluded |λ|=½, 4, 8, 13, 19; the integers in (CS0) for Theorem L, part 4; h/𝓑=−√3, 8√3/7 in open_issues.
* **Corrections of review_K_2.** ν²=1 (K.7 and line E4); the two reasons in K.6, Step 1; the wording of (R1′); K.8; Lemma F4 in "Where to start"; 360 and 43680 (K.7); the modes ℓ=2 (H>12/5) and ℓ=3 (H>3) in F.7.
* **`pairs`.** Program read, coefficients of (CS) verified by hand. (i) Own certified count (Arb, `own_pairs.py`), |λ|=1, n, ℓ≤300: 358204 roots, the same number as the program, no common one. (ii) Full runs 1500/1500: 8991004 roots and 350 close pairs (|λ|=1), 8997000 and 79 (|λ|=½), as in K.7. (iii) Exact test without a numerical tolerance (`own_pairs_mod.py`): all 4.5 million polynomials (CS) with n, ℓ≤1500 factored modulo 2⁶¹−1. Common factors of an odd and an even ℓ occur only at H=4/3 (|λ|=1) and H=4, i.e. outside the range. Control λ=0, n, ℓ≤40: inside the range exactly H=2 and H=3/2, as in F.1.
* **References.** Scripts `check_refs.py`, `check_labels.py`, `check_names.py`, `check_files.py`: 448 section references, all equation labels, theorem names and file names. For parts K and L also whether each label means the right equation. Issue and section numbers quoted from reviews; quoted program lines (A1 … E5, B0 … C3). "Order of the parts" agrees with `build.py`; `solution.md` is the concatenation of the parts.
* **Reproduction.** On my copy: thmA_cas, thmA_flow, thmD_identities, thmE_planar, thmF_riccati, thmF_orthogonal, `thmF_finite_order 1 4`, thmK_equations, thmL_equations, `thmK_tests flat`, `ads`: exit 0, no False, numbers as in the text. In addition, because this program was changed after the complete rerun, all modes of `thmK_rational_search.py`: `throats` (57 values; two values of h for |λ|=1, one up to the sign for |λ|=½), `den 1500` (333898 values, three values of h), `pairs` (above). Every program in code/ is in the list of commands and in README_codes.md, and conversely.
* **Part N.** All entries of N.4 and N.5 compared with the rerun outputs, including the second resolutions (2·10⁻⁶, 8·10⁻⁴, 2·10⁻⁵) and the Padé sentence (0.05 in this rerun). Code of `report` and `outside` read: re-expansion, inverse map, grid (1540×189), |dz|², s, D², residual are what the text says. Independent summation (`own_outside.py`: own projection, Padé approximants at fixed latitude, own root search) for (a), (a) with N=440, and (c): the six minima printed by `outside` for (a), and s at the boundary (0.4746; 12.81 and 0.3680; 7.57), agree to 3 digits or better. The remark on stability is worded as a remark and claims nothing.

## What was not checked

Proofs of part L, Lemma K0, K.9 (other referee) and of the parts refereed before; H.3–H.6; the residual of the 5D equations in part N with own code (done in `review_N_1.md`); the scan of N.6; quotations from the literature and the searches of novelty.md (no network).

End: 2026-12-31 13:28 UTC.
