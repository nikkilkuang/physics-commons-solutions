# Review G: the changes after version 4, README.md, target.md, and the paragraphs P1, P2

Start Wed Dec 30 12:04:54 UTC 2026, end 12:32:21 UTC (`date -u`). sha256, the same at the start and at the end:
- solution/solution.md `949cf11896ee97548b895e5c8c33ea9a9b02de46d9a1ee0a826449ca3eee745b`
- scratch/v3/solution_v4.md `677f7a71c1f24d647c30cef33be75e7346b56fa0f634604210f53eae6e738647`
- README.md `2257f42a263b034a4fa93569712158fb71e97d1efabc074788286e487d31f0fa`
- solution/target.md `be5376345afe78152c544ab8ed2ef735ad5cebfa8b58a831ca54afbd22fdc26b`

`make_html.py`, run in my copy, reproduces solution/solution.html byte for byte from this solution.md. "[BT]" is arXiv:2512.08917.

## 1. Changed lines of solution.md (line numbers of the new text)

| Line | Change | Verdict and reason |
|---|---|---|
| 56 | υ "normalized as in 11.4" | CORRECT |
| 89–90 | J_min = 1, J₁ = J+1, J₂ = J₃ = J+K₁, 𝔻_bdd = 𝔻_dec = 𝔻 | CORRECT. (T1), (T2) follow from (1.3), (T3)–(T5) from (1.4)–(1.6) with 𝔻^{K₁} ≤ 𝔻^{J+K₁}. J₂ ≥ J₁ needs K₁ ≥ 1, which costs nothing. The seeds of Definition 3.7 are smooth, so "every smooth solution" is the class of the conjecture |
| 110, 114 | "(see (11.6))"; constant in O(·) depends on the data | CORRECT |
| 141 | how PC-980 is cited, list in Section 13 | CORRECT. I searched every mention of PC-980 and its labels in the text: the list is complete |
| 172 | (I3) "proved here from (I1)" | CORRECT, only (I1) is used |
| 178–181 | m ≠ 0: lower bound for λ_ℓ−k² on J_ω | CORRECT. λ_ℓ ≥ (ℓ+½)²−2(\|m\|+1)\|ω\| and \|k\| ≤ 1/16+2\|ω\|+(ℓ+2\|ω\|)/64 for both signs of ω; increasing in ℓ, decreasing in \|ω\|; 2.23968 at ℓ = 1, \|ω\| = 1/1024. Own scan (7 values of m, both s, both signs of ω): never below the bound |
| 183 | end points renamed y₁, y₂ | CORRECT |
| 185–189 | G₁, G₂, one-sided limits, count of powers | CORRECT. Sign of G₁G₂′−G₁′G₂ right; N·N from (I1), N from Taylor, (1+log N)² from w at the ends of J_ω; so N³(1+log N)²w³w′³e^{−γL} ≤ CN⁴w³w′³e^{−γL} |
| 723–724 | smaller δ₀ allowed; H_R "with −s in place of s" | CORRECT, agrees with Lemma B2 |
| 737 | I₀ independent of χ | CORRECT, by the Stokes formula in 11.4 |
| 752 | sign choice ⟨S_∗,S_{ℓ₀}(ω)⟩ > 0 | CORRECT |
| 773 | error τ^{−3} | CORRECT: three integrations by parts, factor (1+n)³ |
| 783 | ρ_ν and (1+4(m−ν)²)^{1/2} decrease on (0,m) | CORRECT; 0.273 ≤ 0.28 for m = 1, 0.0064 < 0.01 for m = 2 |
| 789 | differences at most (log τ)/τ | CORRECT against the logs and my own run |
| 796 | 𝓕 and (3.40)–(3.43), dictionary | CORRECT |
| 797 | υ is one half of −ρ̂+iσ̂ | CORRECT. Own computation with random first jets of F (dF = d∗F = 0, definitions (3.1)–(3.4), (3.28)–(3.30), frame (2.10)–(2.13), also a ≠ M): with υ = −ρ̂+iσ̂ the right sides of all four equations are exactly ½ of the left sides |
| 826–827 | four near-horizon rates as upper bounds | CORRECT. Section 7.2 of [BT] is quoted exactly. xW and KW ≤ τ^{−1/2}, x^{1/2}W ≤ 1 up to logs, from (8.2), (8.3), (9.5). Own time evolution (m = 1, 2) shows the same |
| 839, 850 | "written for F_ℓ = 1"; "τ ≥ 1" | CORRECT |
| 885–886 | tests of (I3) and (7.2) | CORRECT; largest error in the logs 1.5·10^{−7} |
| 890–893 | `test_all_data.py` | CORRECT. The script computes what is said; my independent code gives the same ratios to 3–4 digits (with odd N, see Section 4). 0.10 % ≤ 0.2 %; steps 1261 to 1271 per doubling |
| 895–897 | what is used from PC-980 | CORRECT |
| 899–900 | how PC-980 rates it | CORRECT against its Section I.0 |
| 902 | not claimed: growth for data that reach H⁺ | CORRECT, agrees with Theorem B(b) |

## 2. Problems found (none in the proof)

| No. | Place | What is wrong | Repair |
|---|---|---|---|
| 1 | P2 | "alphabar grows for generic data with m!=0": Theorem B(b) proves this only for smooth data compactly supported in r > r₊, and line 902 says that no lower bound is claimed for data that reach H⁺ | See the text in Section 3 |
| 2 | README 37 | "arXiv:1801.05830 derives" the rates: the caption of its Table 1 says that the rates at ω = m/2 (these are −3/2 and +1/2) "have been computed elsewhere" | "lists (Table 1) late-time rates on H⁺; those at ω = m/2 are taken there from earlier papers, among them arXiv:1606.08505 and 1711.00855" |
| 3 | README 24–25, 34; also Section 12 of solution.md | The conservation law behind 𝒬 is not new and no source is given. Lucietti–Reall, arXiv:1208.1437, found it for axisymmetric fields; [BT], Section 6.5, says so | Add this reference. New here: the decay of ᾱ, the limit −(√2/4)𝒬, the explicit data |
| 4 | target.md 116 | Section I.4 of PC-980 also names #7661, "an open challenge to PC-30 about the statement of … Conjecture 5.6". That concerns the target itself and is not mentioned | Mention it; open it, or say that it was not opened |
| 5 | README 33 | For α, ᾱ the case \|a\| < M is, in the words of [BT], "a direct translation of the results obtained in" two papers of Shlapentokh-Rothman and Teixeira da Costa (arXiv:2007.07211, 2302.08916) | Add this attribution |
| 6 | README 98–99, target.md 79, 81 | Wording. The leaves are (2.9), f stands before (2.8). "None of them changes the conjecture": the reading of 𝔗̲(rᾱ) is needed, else the left sides of (T1), (T2) for rᾱ are infinite. (R4)–(R8), (R10) are called "true" and "the starting point", but PC-980 marks them "not audited" | "(2.9)"; "none of them changes the intended statement"; "stated there, not audited, not needed"; "derived again in Section 3" |

All other statements of README.md and target.md that I could check are right: energies, conjecture, equation numbers, corrections to [BT] (the Cauchy–Riemann statement holds for all a ≠ 0, own symbolic check), arXiv records, script arguments, versions, numba.

## 3. P1 and P2

**P1** is justified, given the lemmas of PC-980. The conjecture fixes m, lets C depend on m, and leaves J₂, J₃, 𝔻_bdd, 𝔻_dec open; Theorem A gives all its estimates at |a| = M with a better energy rate, Theorem B the behaviour on H⁺. "Limitations" contains every item of "Not claimed". Two words to improve: "listed in *its* Section 13" can be read as Section 13 of PC-980, write "in Section 13 of that file"; and say that the audits of PC-980 were also made by AI agents.

**P2** needs problem 1 repaired. Proposed: "Conjecture 5.6 at |a|=M is proved, using lemmas of the accepted result PC-980, for every fixed azimuthal number m, up to and on the horizon: the degenerate energies are bounded and decay at least like tau^-2 up to logarithms, the horizon-flux and transformed-component estimates hold, and on H+ alpha decays; for m!=0 alphabar grows at most like tau^(1/2) times a power of log(tau), and at least like tau^(1/2) for generic smooth data that are compactly supported away from the horizon; for m=0 alphabar decays and, for data with non-zero conserved charge, a transverse derivative does not."
Optional: the data with ‖rᾱ‖ = o(τ^{1/2}) form a linear subspace, proper by (1.7). So limsup τ^{−1/2}‖rᾱ‖ > 0 for all other data, also those that reach H⁺. This one line would give a (weaker) statement for all data.

## 4. What I ran (copy in /workspace/scratch/revG/code)

- `run_all.sh checks 4`: 9 scripts, all exit code 0, no FAIL, 13 s, logs identical to the stored ones.
- Own arguments: `test_all_data.py` (−1 3), (1 −1) PASS; `test_forbidden.py 3` constant steady for |ω| from 10^{−4} to 10^{−10}; `test_representation.py −1 −1` error 1.5·10^{−8}; `test_growth.py 2 160 3 gauss 9` gives I₀ to 2.4·10^{−4}; `test_growth_maxwell.py` (m = 1, 2; N = 140) both formulas for I₀ agree to 3·10^{−5}; `test_charge_data.py 160 3 8 0.2` 𝒬 = 32π/3 to 4·10^{−6}; `test_kernel_bound.py 3` no growth down to distance 10^{−10}.
- (1.3) for s = −1, m = 2: the local exponent is still −1.76 at τ = 2048. The profile of the integrand levels off, so this is one logarithm that sets in late, not a different power.
- Remarks on the scripts, without effect on the text: for even N, `test_all_data.py` counts the node X = ½, where the weight jumps, on one side only, which shifts the E¹ ratio by 1–5 %. In `test_energies.py` the E³ column is not reliable at τ ≥ 512 (round-off: at τ = 512 it is 46, 204, 4982 for N = 140, 180, 240).

## 5. Not verified

The lemmas of PC-980 (taken as proved); unchanged lines of solution.md beyond what the changed lines need; statements about the reviewers; the long numerical runs with the author's arguments (logs only); everything that needs the network (current arXiv page, status of #8644, content of #7661, #2643, #2672).

## 6. Verdicts

The changes after version 4 introduce no error: **yes**.
README.md and target.md make no claim beyond the proof and the sources: **yes, with one exception**, the sentence on arXiv:1801.05830 in README line 37 (problem 2); problems 3 to 6 are missing references and wording.
P1 and P2 are justified: **P1 yes; P2 no as it stands**, yes with the qualifier of problem 1.
