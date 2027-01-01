> **Header added for the submission.** AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. This file is a review written by one of them, the run's file. It is unchanged. It refers to the text as it was at the time of the report (section, line and equation numbers may have changed since), and it may name files of the run folder that are not in these materials (`plan.md`, `log.md`, `status.json`, `scratch/`, `sources/`). The session of the subagent is in `trace/subagents/` (see `reviews/README.md`).

---

# Referee report: the repaired step in Appendix A.4 and the accompanying wording changes

* Written Thu Dec 31 14:02:51 UTC 2026 (`date -u`).
* Version (md5): `solution/solution.md` 7b9256a0…, `README.md` a355575f…, `solution/novelty.md` 98576050…, `status.json` 87a139d8…. "l. n" is line n of `solution.md`, which is the concatenation of `solution/parts/`.
* The reviewer is an AI agent. After doing the signs by hand I also saw the first 80 lines of `review_appendix_modules.md` and the script `k4_weak_barriers.py`.

**Result.** The repair closes finding 1 of `review_final_complete.md`. There is no gap, and no statement of the document changes. One phrase in the new paragraph gives the wrong sign in a case that the text itself allows (item 1), and one sentence about [HKK] is not accurate (item 2). A few words repair both.

| Question | Verdict |
|---|---|
| 1. Hypotheses of the MOTS theorems at every application | **correct after minor changes** (items 1, 2) |
| 2. Number of steps, error integral, properties of K_* | **correct** (item 3 recommended) |
| 3. Sufficient for the rest of A.4, for (I5), 3.3 and 3.4 | **correct** |
| 4. Other changes | **correct after minor changes** (item 4); findings 2–6 are settled |

## 1. What should be changed

1. **l. 927, "the MITS components".** By l. 312 a component with H = tr_ΣK = 0 is a MOTS and also a MITS, and l. 924 allows it to be put into the inner boundary. If K is changed near it too, then H_in + tr_ΣK = +2η > 0: the hypothesis on the inner boundary fails, and so does "H_in + tr_ΣK_* ≤ 0 on ∂_+" (l. 933). The case is not exotic: where K = 0, every MOTS is a minimal surface.
   *Repair:* l. 927 "the components that were put into the outer boundary" instead of "the MITS components"; l. 924 "components that are MOTS (MITS) for the normal into the region". Since a component can be changed in several steps, write "≥ 2η" and "≤ −2η" in l. 927–928.
2. **l. 926, "(The same happens for the two-fold covers in [HKK], where it is not mentioned.)"** Not accurate: [HKK] write θ_+ ≥ 0 on the outer boundary and refer to "a slight generalization … to allow for nonstrict inequalities". What they do not say is that the sources quoted for it treat the inner boundary only.
   *Repair:* "(The same happens for the two-fold covers in [HKK]; the sources quoted there for non-strict inequalities treat the inner boundary only.)"
3. **l. 920 and 928, the side that is kept** (recommended). The count in l. 928 is right for the side chosen in [HKK], but not always for the outer side: for M' = R³ # (S¹×S²) the topology allows b_1 = 1 outside and b_1 = 0 inside. The appendix only says "keep one copy of the end".
   *Repair:* "keep the side with the smaller first Betti number; if this is the inner side, the new MOTS is a MITS for the normal into it and belongs to the outer boundary in the next step".
4. **l. 823 (Remark 5), "only e_1, e_2 and t depend on X".** The scale of the mollification, which l. 820 now lists as the last choice, also depends on X. *Repair:* "only t, e_1, e_2 and this scale depend on X".

Optional: l. 923 "Theorem 7.3 with Remark 7.4" for "Section 7" (7.3 alone asks for a strict inner barrier); l. 936 "the current tensor K is 0 there" for "K'' = 0 there"; README l. 13 "for all maximal, in particular all time-symmetric, exteriors that obey rule (b)".

## 2. Question 1: hypotheses and signs

D is the compact region between large coordinate spheres; H_in and H_out = −H_in belong to the normals into and out of D. [AM, Theorem 5.1] needs H_in + tr_ΣK ≤ 0 on the inner and H_out + tr_ΣK > 0 on the outer boundary.

| Component | Boundary | before | after the change |
|---|---|---|---|
| coordinate sphere in the chosen / other copy | outer / inner | > 0 / < 0 | the same (K = 0 there) |
| MOTS: H_in + tr_ΣK = 0 | inner | 0 | 0, allowed |
| MITS: H_in − tr_ΣK = 0 | outer | 0 | 2η > 0 |
| new MOTS, outer side kept | inner in the next step | 0 | 0, allowed |
| new MOTS, inner side kept (the normal flips: H_in − tr_ΣK = 0) | outer in the next step | 0 | 2η > 0 |
| H = tr_ΣK = 0 | inner (K unchanged) / outer | 0 / 0 | 0 / 2η > 0 |

* The coordinate spheres make both boundaries non-empty. So the hypotheses hold for the additional cut and for every two-fold cover. The changed data have strict DEC, so the new (stable) components are spheres.
* "Outermost" is covered by [AM, Theorem 7.3 with Remark 7.4]. A.4 does not need this property: stability is already part of [AM, 5.1].

## 3. Question 2: bookkeeping

* *Number.* b_1(cover) = 2b−1, and the two sides have b_1's with sum ≤ 2b−1, so one side has b_1 ≤ b−1. The additional cut does not increase b_1. Hence there are at most 1+b applications, and b is fixed before K is changed for the first time.
* *Error.* A cover doubles the integral, a cut does not increase it, the i-th change adds e_i. The final value is ≤ Σ 2^{N−i}e_i with N ≤ 1+b, so e_i ≤ ϵ2^{−(1+b)} suffices. With φ = ηζ, 16πμ changes by 4φ tr K + 6φ² and 8πJ by −2dφ; this is O(η) on the compact collar, so strict DEC is kept.
* *K_* = π^*K''.* The exceptional set lies in the lifted collars: compact, disjoint from {|Y| ≥ 4R_3/5}, of small volume by the same count. It need not lie near ∂M_* (a new MOTS can cross an older collar), and the text does not claim this. Smoothness is clear.

## 4. Question 3: use of the result

* On ∂_±, H_out ∓ tr_ΣK' = −(H_in ± tr_ΣK_*) + 2η ≥ 2η. Step 3 uses the boundary only through this strict inequality (χ_0 ≤ η/2; I recomputed the subsolution), and otherwise sup|K'| < ∞ and K' = 0 for |Y| ≥ R_3. Steps 4–6 use g_*, K', ρ_* > 0 and H_2(M_*,∂M_*;Z) = 0.
* (I5) says nothing about K_*, and Section 3.4 uses only (3.9), π and g_*. I went through all places with K_*, K'', MOTS, MITS, ∂_±: none uses the old equalities or K_* = π^*K'' everywhere. l. 314 and 322 agree with A.4.

## 5. Question 4: the other changes

* *Finding 2* (l. 430, README l. 31): settled. The statement holds for every DEC smoothing in a collar of width < δ_n/2.
* *Finding 3* (l. 414, README l. 19): settled; C(ε,Λ) = C_*(Λ)C_ε, and C_ε contains m_*² and |v|.
* *Finding 4* (l. 819–820, l. 292): settled up to item 4. The order is right: t with 2 min H − Ct² > 0 in the collar of X; e_1 for the DEC in the ball (it could even be chosen independently of t); e_2 < e_1; then the mollification. The reason why (I1) cannot be quoted for X is right, and the list of uses of (I1)–(I7) is complete.
* *Finding 5* (novelty.md l. 39, status.json l. 4) and *finding 6* (l. 712): settled; every listed letter is defined where it appears.
* Outside the question (finding 7): README does not mention `review_final_complete.md`, and its l. 26 still reports the review of the former version of Remark 5. `status.json` says that the present check "is running".

## 6. Not checked, and scripts

* Not checked: the proofs of the quoted theorems (I read [AM, 5.1] and [HKK, Prop. 2.1] with their proofs; the first step of the latter is taken as quoted); the rest of A.4, 3.4 and 4.3–4.6 beyond its use of the changed statements. No example with non-trivial topology was computed.
* `reviews/A4_repair_checks/` (each under 2 s, all pass, output in `runs/`): `a1_change_of_K.py`, the two formulas in Section 3 for 25 random metrics, exact; `a2_signs_two_stages.py`, the table in Section 2 on explicit spherically symmetric data with strict DEC, two consecutive steps, both kept sides, and the wrong sign of item 1; `a3_bookkeeping.py`, b_1 = 2b−1, all splittings for b ≤ 8, random runs of the error recursion.
* `solution/checks/check_modules.py` passes. I changed no other file.
