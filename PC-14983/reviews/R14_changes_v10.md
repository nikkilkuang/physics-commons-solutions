# R14: changes v9→v10, short statements, changed places in the PDF

Referee: an AI agent with a fresh context (no human expert). Instructions: `v10/BRIEF_R14_changes.md`. Text: `v10/solution_v10.md` (read completely for the context; only the changed passages were judged). "L…" = line of `v10/solution_v10.md`, unless another file is named. Start 2026-12-30 22:52 UTC; time of this version: 23:04 UTC. Own programs: `reviews/scratch_M/`. I changed no existing file and did not use the network.

## 1. Verdict in numbers

| severity | number |
|---|---|
| FATAL | 0 |
| GAP | 0 |
| MINOR | 6 (2 in the text: one word in Lemma 2, one sentence on the literature search in 6.5; 4 in README / SUMMARY / status.json, all about the history of the reviews) |

- Changed mathematical passages: all CORRECT, reasons sufficient, no conflict with the text around them, no circularity.
- Three added sentences or entries on literature: NOT VERIFIED (no network).
- M1–M8 of R13: 8 of 8 answered sufficiently.
- README, SUMMARY, status.json: no statement about the mathematics is stronger than the text.
- PDF: agrees with v10 at every changed place.

Neither of the two issues in the text needs a new version for the sake of the proof.

## 2. Changed passages

| no. | place | verdict | reason |
|---|---|---|---|
| 1 | L38, Theorem (ii): "open" as in (i), C^6-topology, m at (α_\*,O_\*) | CORRECT | fits (i) and the paragraph L41; true by D5 |
| 2 | L43, "For suitable parameters near 𝐓" | CORRECT | no longer claims a splitting into triangles for all parameters |
| 3 | L43, "(This is the limit … γ' divided by … γ …)" | CORRECT | (4.6), (4.7): ln ln(1/ε)=ν ln λ(γ)+O(1)=ν'\|ln λ(γ')\|+O(1), so ν'/ν→ln λ(γ)/\|ln λ(γ')\|=φ; ν' counts 𝐁' (γ'), ν counts 𝐁 (γ), both for gaps >ε |
| 4 | L94, proof of (ii), perturbation in the coordinates of (A) at O_\* | CORRECT | D5 |
| 5 | L109, "small" arcs with (b/a)'<0 | CORRECT | (b/a)'(θ_i^±)=F'(c_i)/G(c_i)=−2L/l_i<0; possible for all six arcs; the arcs depend on v\* only, so the order of the constants is unchanged |
| 6 | L109, α=0: exactly one orbit in each arc, all others leave U_0 in both directions | CORRECT | D1; one word is weaker than what is used, see issue 1 |
| 7 | L248, "(d,e) small", N≥C_0ρ because ρ(α)=O(d) | CORRECT | D2 |
| 8 | L254, "near α=0, 𝐓 corresponds to the zeros (d,e), d>0, of Δ near (0,0)" | CORRECT | D2 |
| 9 | L268, Lemma 7, reason in brackets | CORRECT | D3 |
| 10 | L327, Prop. 2, semicontinuity of the multiplicity | CORRECT | D4 |
| 11 | L629, publications listed in Semantic Scholar | NOT VERIFIED | literature; wording see issue 2 |
| 12 | L629, content of arXiv:2410.11465 | NOT VERIFIED | literature |
| 13 | L635, "It is not claimed that m … is a complete invariant" | CORRECT | only a non-claim; the unordered pair {A_1/A_2, A_2/A_1} is what L528 proves |
| 14 | L645, reference Filimonov–Ilyashenko, arXiv:2410.11465v2 | NOT VERIFIED | literature |

All 11 excerpts of `diff_v9_v10.txt` occur in v10 in the new form and none in the old form. L41, L94, L156, L233, 6.1, 6.3 and Figures 1–3 (captions) are consistent with the changes; no leftover of the old wording was found.

## 3. The added arguments, derived independently

**D1 (Lemma 2, α=0).** With r=N in 1.3 and ρ(0)=0: N˙=N⁴(a+Nw_1), θ˙=N³(b+Nw_2), w_1, w_2 smooth in (θ,N) up to N=0. Put s=ln N, f=dθ/ds=(b+Nw_2)/(a+Nw_1). On a closed arc ∂_θf=(b/a)'+O(N)≤−κ<0 for small N. In both kinds of arcs f points into the arc for increasing s (J_out: a>0, b inwards; J_in: a<0, b outwards).
*At least one:* the images of the arc under the flow from s to s_0 are nested compact intervals for s→−∞; a point of the intersection stays. *At most one:* the distance δ of two orbits satisfies dδ/ds≤−κδ, so δ(s)≥δ(s_0)e^{κ(s_0−s)}, impossible in a bounded arc.
*All others:* outside the arcs θ moves monotonically to a J_out in positive and to a J_in in negative time. An orbit in J_out leaves U_0 in positive time; in negative time it is the exceptional one or it leaves J_out, reaches the neighbouring J_in (or N=N_0 before) and leaves U_0. The same for J_in with the time reversed. In- and out-points alternate, so there are six separatrices and six hyperbolic sectors.

**D2 (2.5).** (a) By Lemma 5 α̂ and ĝ are bounded for |e|≤1 and d≤d_1/2. So ρ(α)=dΣ|α̂_j|^{1/w_j}≤Md, and at |X|=X_0 the point has N≥d(X_0−C). Hence N≥C_0ρ if X_0≥C+C_0M; this fixes X_0 after d_1, as the list after Prop. 1 says, and it does not use |e|≤C_3d. The quotient y/x² tends to c_i for |X|→∞, so the direction is in the arc. The signs of G(c_i) give J_out for L_2, R_1^q, R_3^q and J_in for L_1, L_3, R_2^q, as (2.8) requires.
(b) *No circular use of (2.9).* "Δ(d,e)=0 ⇒ α∈𝐓" uses only that (d,e) is small. (2.9) is proved for α∈𝐓 (Lemma 4 and (2.4)) and is used in the converse and, after α_T(d)∈𝐓 is known, for "d is small if α_T(d) is". In the converse |e|≤C_3d and d≤Cρ(α), so (d,e)→(0,0) for α→0: this is exactly "near (0,0)". The two maps are inverse to each other, because p, q (the only points of index −2) determine d and e.

**D3 (Lemma 7).** Let ω be the limit curve (ω⊂Sk by (Sk3)) and suppose that Sk has a point z in the component of R²∖ω that contains σ. Take a short transversal segment at a regular point of ω with the successive points s_n of σ on it, and let J_n be the turn σ[s_n,s_{n+1}] closed by the segment. J_n surrounds ω and tends to ω, so z is outside J_n for large n. Sk is connected, hence meets J_n; it is disjoint from σ, so it meets the segment between s_n and s_{n+1}, for every large n. But each of the finitely many connections in Sk tends to singular points at both ends and crosses the segment only finitely often. Contradiction. So ω is the boundary of the unbounded component, against (Sk2).

**D4 (Prop. 2).** The proof of Lemma 3 works at (p,α_T(d)) word for word with 4 in place of 10: four generators by the preparation theorem, polynomials of degree ≤4, and the strictly increasing images 𝔄'_0⊊𝔄'_1⊊… would give dimension ≥5. With s−a=2 and s+a≤4 (s saddles, a antisaddles) near each of p and q, and six saddles and two antisaddles in both together, only (3,1),(3,1) is possible. Without the bound (2,0),(4,2) and (4,2),(2,0) would remain, so the added words are needed and sufficient.

**D5 (Theorem (ii)).** Let 𝒪 be a nonempty C^6-open set of families on B×B' with germs in 𝔉 at (α_\*,O_\*), and V∈𝒪. The added field v\*[c,l']−v\*[c,l] does not depend on α and is polynomial with coefficients O(|l'−l|), so the new family is C^6-close to V. (A) holds at the same point with l'∈Λ (Λ is open). In (B) the term ∂_αv is unchanged and the bracket term changes by O(|l'−l|), so the map stays an isomorphism. By the uniqueness in (i) this is the point (α_\*,O_\*) of the new family. A_1/A_2 takes an interval of values for l' near l and |ln| is at most two-to-one; so m is not constant on 𝒪.

## 4. The eight points of R13

| point | answer in v10 / README | sufficient? |
|---|---|---|
| M1 Lemma 2, α=0 | L109 | yes (D1) |
| M2 bound \|e\|≤C_3d used too early | L248, L254 | yes (D2); the bound is left only at L233, where it belongs |
| M3 multiplicity ≤4 for nearby fields | L327 | yes (D4) |
| M4 meaning of "open subset of 𝔉" | L38, L94 | yes (D5) |
| M5 "not a complete invariant" | L635 | yes |
| M6 "suitable" parameters | L43; README, Method 2 | yes, both places |
| M7 first round did find missing arguments | README, L5 | yes |
| M8 which number is divided by which | L43; README, Method 3 | yes, both places, correct direction |

The additional remark (part B, item 25) is answered at L268 (D3).

## 5. README, SUMMARY, status.json (state of 22:51:25, 22:52:09, 22:51:51 UTC)

- *Mathematics:* every sentence follows from the Theorem and is not stronger. Recomputed: the explicit family, det(B)=−2774 (the text says ±2774), m=0.724775…
- *R13:* 0/0/8, "three missing half-sentences", 62 places, four of them with a missing short argument, five attempts, 432 cases: agree with the report. Not exact: issue 3.
- *R4–R9, R11, R12:* the numbers of FATAL/GAP/MINOR agree between README, SUMMARY, status.json and the headings in `RESPONSE_round2.md`. The reports themselves were not among my files.
- *Versions, who read what:* consistent, except for issues 4–6. The PDF has 32 pages, as stated.

## 6. PDF

`solution/solution.pdf`, 22:49:27 UTC, sha256 7defe3c0132859a9…; this is the file that R13 compared with the previous one in its addendum. The glyph sequence of all 11 changed excerpts agrees with v10; the only differences are quotation marks, primes, the order of sub- and superscripts, the bullet of a list and one page number. The changed places were also looked at as images (pages 2, 5, 6, 11, 12, 13, 16, 31): formulas, primes, hats and indices are typeset correctly. For the rest of the text I compared only sequences of three words: no difference except from subscripts, hyphenation, contents, repeated table heads and the position of figures. No cut or overlapping text on small images of all 32 pages.

## 7. Issues

1. **MINOR, text L109 (Lemma 2).** "strictly decreasing in θ" is less than the next sentence uses ("would grow exponentially"). What holds and is needed is a derivative ≤−κ<0 with κ independent of N; it follows at once from (b/a)'<0 on the closed arcs. *Repair (optional):* "has a θ-derivative ≤−κ<0 for small N".
2. **MINOR, text L629 (6.5).** "The recent publications of these authors": the nearest antecedent is the list of four arXiv numbers, but status.json says "six authors", so the six names in the brackets above are meant. And "none of them is on this question" was judged from titles only. *Repair:* "The recent publications of the six authors named above … were looked through by title as well; no title points to this question."
3. **MINOR, SUMMARY L12.** "five concern wording, two of these only the README": only M7 does. M8 names also L43 of the text, and v10 was changed there. *Repair:* "one of these only the README".
4. **MINOR, SUMMARY L8.** "The changes of the text after v6 are … they were checked by R11, R12 (up to v8) and R13 (v9)": out of date since v10. The reasons added in Lemma 2, 2.5, Lemma 7 and Prop. 2 are not in this list. *Repair:* "The changes of the text from v6 to v9 are …".
5. **MINOR, README L98.** "they saw only the written files named in their instructions" is stronger than SUMMARY L3, which names an exception (R11). *Repair:* add "(small exceptions: see SUMMARY)"; for R14 see section 8.
6. **MINOR, README L93 (and "Files"), SUMMARY L12–14, status.json L5: description of v10.**
   - README and status.json omit the added sentence on the literature search (SUMMARY has it).
   - status.json counts three additions in the proof; there are four (Lemma 7 is missing). In the prose of SUMMARY Lemma 7 is missing, too; its table has it.
   - README does not say whether anybody checked the changes v9→v10. None of the three files mentions the addendum in the final version of R13 (22:51 UTC, not 22:48), which found the repairs correct in the PDF.
   - *Repair:* one sentence each, together with the result of this report.

## 8. Not verified, notes on the procedure

- Completeness of the diff: v9 was not among my files. The list of changes which R13 found by comparing the two PDFs contains the same places as the 11 excerpts.
- All sentences on literature, in the text and in the three short files, including the existence, version and content of arXiv:2410.11465v2. According to `RESPONSE_round2.md` the search for newer work was made by the author only; so nobody else has checked nos. 11, 12 and 14.
- The unchanged parts of the proof: read, not re-derived, except where a changed passage uses them.
- Reports R1–R12, programs, logs, `solution.md`, `solution.html`, `OVERVIEW.md`, `M1_candidate.md`; the sections "Reproduce" and "Who repeated these computations" of README. The author should check that the old wording of M6 and M8 is not left in `OVERVIEW.md`.
- When looking for the section "R13" in `RESPONSE_round2.md` I listed the headings of all its sections, so I saw the result numbers of R4–R12 there; these sections were not read. File names in `reviews/v10/` were seen, the pictures there were not opened.

## 9. Own programs (`scratch_M/`)

| program | what | result |
|---|---|---|
| diff_in_v10.py | excerpts of the diff against v10 | all made |
| t1_lemma2.py | five fields (four with random terms of degree 4, 5): (b/a)' at the six zeros, monotonicity on the arcs, 15 orbits per arc followed for N→0 | −2L/l_i in all 30 cases; one change of side, i.e. one orbit that stays |
| t3_sectors.py, t3b_sectors.py | random orbits of v_0 in both time directions | all leave U_0 in both directions. In t3 two of 300 orbits got equal labels for entry and exit; both start at 0.94N_0 and cross N=N_0 far from every arc, so "nearest zero" is a wrong label there. From deeper points (t3b, 240 orbits, three fields): exactly the six pairs (in, out) of neighbours |
| t2_small.py | det(B) for l' near l; ρ/d for six values of e, \|e_i\|≤1 (R_α=0); N/ρ at \|X\|=10, 50, 200; counts for D4; direction of the quotient | (B) persists, m changes; ρ/d bounded (7.2 to 14.0); N/ρ grows roughly in proportion to X_0; as in D4; ν'/ν→2.064 for l=(3,1,4) |
| pdf_extract.py, pdf_words.py, pdf_all.py, pdf_all_rest.py, render.py, sheet.py | PDF against v10 | section 6 |
