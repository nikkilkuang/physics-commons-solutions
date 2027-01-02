# Edits against the run's files

This folder contains files of the autonomous run as they were when the run ended (2027-01-02, 04:43 UTC; see
`README.md`), with the changes listed here; the run's files that are not included are listed in section 4. Every
included file of the run that is not named in sections 1 and 2 is byte-identical to the run's file (`SHA256SUMS.txt`).

## 1. Text edits

Each edit replaces one passage (or one span, from a given beginning to a given end) that occurs exactly once in the
run's file. "F" numbers refer to the fixes of our final review of the run ("F3(a)" to "F3(f)" are the parts of
its fix 3), "decision" numbers to our instructions for the packaging. Line numbers are those of the run's file.
Replaced passages are quoted where this is useful; otherwise they are described (working notes of the run, the
former Appendix C, and bibliographic data of works that were not opened).

### 1. `solution/solution.md`: F3(c), decision 4: table line 4 of §0, l.57 (Proposition 8 gives "some metrics", not every such metric)
Before:
```text
| no, not even for asymptotically Euclidean ends, if the metric is only smooth and not analytic at infinity |
```
After:
```text
| no: for some metrics on ℝ×S¹ whose ends are exponentially close to Euclidean with all derivatives but not analytic at infinity (and not Euclidean outside any compact set), h^dN_h(γ) → ∞ along a sequence h → 0 |
```

### 2. `solution/solution.md`: F3(b), decision 4: "(A2) cannot be omitted", §0, l.69
Before:
```text
* (A2) cannot be omitted. If "effectively continued"
```
After:
```text
* (A2) cannot simply be dropped: (A1) together with an identification of the resonances with eigenvalues of Fredholm operators for each
fixed h does not suffice (Proposition 8). If "effectively continued"
```

### 3. `solution/solution.md`: decision 3: Appendix C is replaced by a remark; its description in §0 ("Structure of the proof"), l.81-83
Before (described, not quoted): a description of the former Appendix C (the better exponent of [Vac23] if its Theorem 3 is granted, the verification of its hypotheses and the changes of its proof).
After:
```text
Appendix C: a remark on the exponent of [Vac23]. Appendix D:
```

### 4. `solution/solution.md`: decision 3: cross-reference to the former Appendix C, §0, l.90-91
Before (described, not quoted): a sentence saying for which operators the former Appendix C was written.
After: removed.

### 5. `solution/solution.md`: decision 3: cross-reference to the former Appendix C in [Q5](b), l.166
Before:
```text
Lemma 3.7, Appendix C); for compact metric spaces
```
After:
```text
Lemma 3.7); for compact metric spaces
```

### 6. `solution/solution.md`: decision 3: cross-reference to the former Appendix C, remark after Lemma 2.2, l.302
Before:
```text
only for the partitions of §3.6, in Lemma 3.7 and in Appendix C.)
```
After:
```text
only for the partitions of §3.6 and in Lemma 3.7.)
```

### 7. `solution/solution.md`: F3(a): the statement on (5.37) of [NSZ11], §4.1, l.562-563 (wording of the final review, [B])
Before:
```text
(5.37) does not follow from (5.10) alone; it is proved under *Flow boxes*
in (a).
```
After:
```text
(5.37) needs, besides (5.10), that the neighbourhoods of K̂_δ there be thin and the flow boxes narrower than the parts of
length 2ε cut off from the tubes; with our flow boxes it is proved directly under *Flow boxes* in (a).
```

### 8. `solution/solution.md`: decision 3: cross-reference to the former Appendix C, §7, l.917
Before (described, not quoted): a parenthesis pointing to comments on the proof of [Vac23] in the former Appendix C.
After: removed.

### 9. `solution/solution.md`: decision 3 ("no critique of Vacossin's proof anywhere"): a description of the length and detail of [Vac23, §6.2] replaced by a neutral pointer, §7, l.921-923 (drafter's reading of decision 3)
Before (described, not quoted): a sentence describing how briefly [Vac23, §6.2] treats the amplitude and the remainder.
After:
```text
Theorem 4 is deduced from the abstract Theorem 3 in Section 6.2 of [Vac23]. Here the amplitude of the operator of [NSZ11] is
  computed (Lemma 4.2)
```

### 10. `solution/solution.md`: decision 3: the use of Theorem 3 of [Vac23] through the former Appendix C, with its critique of that proof, §7, l.924-927
Before (described, not quoted): two sentences: Theorem 3 of [Vac23] could be used in place of Theorem 5; the former Appendix C checks its hypotheses and describes changes of its proof, with a critique of two bounds used there.
After: removed.

### 11. `solution/solution.md`: decision 3: the exponent of [Vac23] through the former Appendix C, §7, l.970-971
Before (described, not quoted): a clause saying that by the former Appendix C the gain of [Vac23] is available for Theorem 1 if Theorem 3 of [Vac23] is granted, or its proof with the changes (a)-(e) described there.
After:
```text
and it is larger than ours (see the remark in Appendix C). Our gain is very small:
```

### 12. `solution/solution.md`: F3(f): one explicit sentence on the h-uniform reading of the outgoing clause of [Vas13, Theorem 4.3] and on the bicharacteristics on X₀° (type (H) in the proof of Lemma 8.1, after l.1086); added during the preparation of the submission, from the source arXiv:1012.4391 (Theorem 4.3, §2.8, and the end of the proof of Theorem 4.3)
Before:
```text
which is (ii) for α in the characteristic set and f_h ∈
H^{s−1}\_h. (If WF_h^s
```
After:
```text
which is (ii) for α in the characteristic set and f_h ∈
H^{s−1}\_h. (We read the theorem with the spectral parameter z' = hσ = (1+z−h²/4)^{1/2} = 1+O(h), so that R₀(z) = h^{−2}𝓡(h^{−1}z'). Here z' depends
on h, with Im z' = O(h) and Re z' → 1, which is the situation of the theorem; we use its estimates and its outgoing property uniformly for
z ∈ D, as the semiclassical estimates of §2.8 there are stated for spectral parameters in a compact set that does not contain 0, with
imaginary part ≥ −Ch. In the proof of the theorem the function φ of the conjugation by e^{−iσφ} may be taken constant on a given compact
subset of X₀°, see the end of that proof; over such a set this conjugation is multiplication by a constant, so it changes neither WF_h
nor the characteristic set and the bicharacteristics there, which are p₀^{−1}(0) and the orbits of Φ₀, up to a positive change of
parameter, and for Re z' > 0 singularities propagate forward along them, as is said at the end of that proof. This remark was added when the
text was prepared for submission.) (If WF_h^s
```

### 13. `solution/solution.md`: F3(b), decision 4: "(A2) cannot be omitted", §8.9, l.1305
Before:
```text
By Proposition 8 it cannot be omitted.
```
After:
```text
It cannot simply be dropped: by Proposition 8, (A1) together with an identification of the resonances with eigenvalues of
Fredholm operators for each fixed h does not suffice.
```

### 14. `solution/solution.md`: F3(d): "uniformly hyperbolic" in the description of #2525, §8.10, l.1351-1352 (checked in the text of the issue)
Before:
```text
the trapped set is one closed
geodesic with its two orientations, so d = 0;
```
After:
```text
the trapped set is uniformly
hyperbolic and consists of one closed geodesic with its two orientations, so d = 0;
```

### 15. `solution/solution.md`: F3(a): the statement on (5.37) of [NSZ11], Appendix B, (a), *Flow boxes*, l.1716 (wording of the final review, [B])
Before:
```text
(It does not follow from (5.10) alone.)
```
After:
```text
(Besides (5.10) it needs that the neighbourhoods of K̂_δ in [NSZ11] be thin and the flow boxes narrower than the parts of
length 2ε cut off from the tubes there; with our flow boxes Ω_j'' we prove it directly.)
```

### 16. `solution/solution.md`: decision 3: Appendix C (l.1931-2061) replaced by one short remark that makes no claim; no critique of the proof of [Vac23] remains
Before (described, not quoted): the former Appendix C: the hypotheses of Theorem 3 of [Vac23] verified for the operators of Proposition 4.3 (in a stated reading), the conditional better exponent (C.1)-(C.4), and changes (a)-(e) which the proof of that theorem in version 1 of the preprint would need for these operators, with a critique of that proof.
After:
```text
## Appendix C. A remark on the exponent of [Vac23]

The gain σ(γ) of [Vac23, (6.5)] is larger than the gain ε₀ obtained here (§7). It is expected to hold for Theorem 1 as well, via Theorem 3 of [Vac23] applied to the operators 𝐌(ζ) of Proposition 4.3, but this is not written out here, and nothing in this text depends on it.
```

### 17. `solution/solution.md`: F3(e), departure: the normal form of [NSZ11] is (4.1) (p∘κ̃ = ξ_n) and (4.3) (U^∗PU ≡ hD_{x_n}) of the arXiv version; the final review's "(4.1)–(4.2)" would drop (4.3) and cite (4.2), a notation; [Q4], l.152
Before:
```text
(§3.3 and (4.1)–(4.5)
  there;
```
After:
```text
(§3.3 and (4.1), (4.3)
  there;
```

### 18. `solution/solution.md`: F3(e), departure as above: the import list of Appendix D, l.2085
Before:
```text
type ((4.1)–(4.5) there)
```
After:
```text
type ((4.1) and (4.3) there)
```

### 19. `solution/solution.md`: F3(e), departure as above: the same citation in D.5, l.2243
Before:
```text
[NSZ11, §3.3 and (4.1)–(4.5)]
```
After:
```text
[NSZ11, §3.3, (4.1) and (4.3)]
```

### 20. `solution/solution.md`: decision 10 (only opened works have bibliographic data): a work that was not opened, credited through arXiv:1609.03550, §8.1, l.998
Before (described, not quoted): the same credit with the journal reference of the work, which was not opened.
After:
```text
due to Wunsch and Zworski, as quoted on pp. 41, 45 of arXiv:1609.03550;
```

### 21. `solution/solution.md`: decision 10: a work that was not opened, credited through arXiv:1001.0853, §8.10, l.1343
Before (described, not quoted): the same credit with the journal reference of the work, which was not opened.
After:
```text
a theorem of Donnelly and Li, which we quote from arXiv:1001.0853,
```

### 22. `solution/solution.md`: decision 10: the paragraph of the References that lists works which were not opened, with bibliographic data (the text credits each of them through an opened source), l.2528-2534
Before (described, not quoted): a paragraph "Works that are only named in the text" with bibliographic data of works that were not opened.
After: removed.

### 23. `solution/tools/make_html.py`: decision 7 (full-solution label rule): the note at the top of the reading copies (HTML, and through it the PDFs) loses its sentence on the review status
Before (described, not quoted): one more sentence on the review status, dated 2 January 2027.
After:
```text
{main}</p>\n'
```

### 24. `README.md`: F1 (final review §8): the question is named by the problem, not by the run's copy of the statement (not included), l.20
Before (described, not quoted): the same phrase with the file name of the run's copy of the problem statement.
After:
```text
The literal question of PC-9143 ("every such scattering operator")
```

### 25. `README.md`: F1: draft number removed; decision 6: page ranges of the rebuilt short_proof.pdf, l.24-26
Before (described, not quoted): the same sentences with the internal draft number of solution.md and the page ranges of the run's PDF.
After:
```text
It is written in full in `solution/solution.md`. **Shortest way to check Theorem 1:** `solution/short_proof.pdf`, an extract
made by a program. Its Part I, pages 1 to 23, contains the complete proof without the theorems of arXiv:1004.3361; Part II, pages 23 to 28, contains what is
needed in addition for Theorem 6; the references are on pages 28 and 29.
```

### 26. `README.md`: F1, decision 7: the run's account of its reviews (l.28-69) replaced by one neutral paragraph
Before (described, not quoted): the run's account of its reviews: a note on what the harness showed to the reviewers, report and draft numbers, a table of the main readings with their results, the history of the later changes and of the gaps found, and references to files that are not included (reviews, log, scratch folders, status file).
After:
```text
The proof was written by an AI agent. It relies on quoted theorems (see Limitations). During the run it had 53 fresh-context readings by referee agents of the same model as the author (Claude), among them complete readings of the manuscript and of the short version, a check of every quoted fact used in the short version in the form in which it is used, and a check, one by one, of the steps of arXiv:1004.3361 that are quoted in §4.1. Earlier drafts had seven gaps, found by these readings and repaired. The reports are not included; what our own review re-derived and re-ran is described in the header of this file ("How this was checked").
```

### 27. `README.md`: decision 3: the conditional exponent of the former Appendix C, l.71-75
Before (described, not quoted): a description of the former Appendix C as a conditional result (hypotheses verified in a stated reading, changes of the proof of Theorem 3 of arXiv:2301.11077 described).
After:
```text
Not written out: the better exponent of arXiv:2301.11077 for Theorem 1, which is expected via Theorem 3 of that paper (remark in
Appendix C). Numerical:
```

### 28. `README.md`: F3(c), decision 4: table line 4, l.85 (Proposition 8 gives some metrics, not every such metric)
Before:
```text
no. Proposition 8: for given γ a metric on ℝ×S¹ with two asymptotically Euclidean ends, smooth but not analytic at infinity, V = 0, d = 0, γ < \|𝒫_E(1)\|/2 and N_h(γ) ≥ h^{−1/4}/(5π) along a sequence h → 0.
```
After:
```text
no. Proposition 8: for given γ, some metrics on ℝ×S¹ whose two ends are exponentially close to Euclidean with all derivatives but not analytic at infinity (and not Euclidean outside any compact set), with V = 0, d = 0, γ < \|𝒫_E(1)\|/2 and N_h(γ) ≥ h^{−1/4}/(5π) along a sequence h → 0.
```

### 29. `README.md`: F1 and decision 3: "What can be skipped", l.92-93
Before (described, not quoted): the same sentences with the file name of the run's copy of the problem statement and the former description of Appendix C.
After:
```text
the question of PC-9143 ("every such scattering operator") has a positive or a negative answer. Appendix C (a remark on the exponent of
arXiv:2301.11077) is not used either.
```

### 30. `README.md`: F3(b), decision 4: "(A2) cannot be omitted", l.111
Before:
```text
So (A2) cannot be omitted.
```
After:
```text
So (A2) cannot simply be dropped: (A1) together with an identification of the resonances with eigenvalues of Fredholm operators for each fixed h does not suffice.
```

### 31. `README.md`: F1: reference to the run's status file (not included), l.125
Before (described, not quoted): a parenthesis pointing to a field of the run's status file.
After:
```text
New here, as far as our searches show: the topological
```

### 32. `README.md`: F3(a): the statement on (5.37) of arXiv:1004.3361, Method 3, l.147
Before:
```text
proves (5.37), which does not follow from (5.10) alone, corrects
```
After:
```text
proves (5.37), which needs, besides (5.10), thin neighbourhoods of the trapped set and flow boxes narrower than the parts cut off
   from the tubes there, corrects
```

### 33. `README.md`: decision 3: Method 4, the former Appendix C, l.152-154
Before (described, not quoted): a parenthesis describing the former Appendix C and the better exponent obtained if Theorem 3 of arXiv:2301.11077 is granted.
After:
```text
 Theorem 3 of arXiv:2301.11077 is
   not used.
```

### 34. `README.md`: decision 3: Files, description of Appendix C, l.176
Before:
```text
Appendix C the last step by Theorem 3 of arXiv:2301.11077, Appendix D is
```
After:
```text
Appendix C a remark on the exponent of arXiv:2301.11077, Appendix D is
```

### 35. `README.md`: F1: Files, the history of the first PDF version and of its checks by reviewers, l.180-184
Before (described, not quoted): the history of the first version of the PDF, with times, report numbers and the draft number.
After:
```text
`solution/tools/make_route.py`. The PDF files are made by the run's formatting tools, which stop unless the PDF contains exactly as
  many visible characters as its source, formulas included; the present files were made in this way from the edited `solution.md` (`EDITS.md`).
```

### 36. `README.md`: F1, decision 9: Files, descriptions of files that are not included, l.186-197
Before (described, not quoted): descriptions of the reviews and the reviewers' programs, the formatting tools other than make_route.py, the literature search scripts, the drafts, plan, log and status file, the scratch folders and the downloaded sources.
After:
```text
* `solution/tools/make_route.py`: the program that extracts `short_proof.md` from `solution.md`. `solution/requirements.txt`: the versions of
  the Python packages.
```

### 37. `README.md`: F1: the section "Reviews", l.199-202 (see the new paragraph under "Status of the proof")
Before (described, not quoted): a section on the reviews and on a field of the run's status file.
After: removed.

### 38. `README.md`: F1: Reproduction, reference to a scratch folder (not included), l.206-207
Before (described, not quoted): a pointer to the run's own clean re-run in a scratch folder.
After:
```text
its output is in
`solution/checks/all_checks.txt`; our re-run from an empty copy, in a new Python environment with these versions, is in `check_output.txt`):
```

### 39. `README.md`: F1: Sources, the run's copy of the problem statement, l.238-239
Before (described, not quoted): the same note with the file name of the run's copy of the problem statement.
After:
```text
(version 1 of 26 January 2023, the only one that arXiv
  listed on 1 January 2027; the author's PDF to which the problem page links could not be reached)
```

### 40. `README.md`: F1: the run's account of its issue searches and a note on its request rates, l.274-280
Before (described, not quoted): the run's account of its searches of the Physics Commons issues (with a note on a search it did not make) and a note on requests it sent to outside services after rate-limit answers.
After:
```text
16139 and 16354. None of these issues is on PC-9143; our searches for competing results are described in the header of this file.
```

### 41. `README.md`: decision 10 (bibliographic data only for opened works): the list of works that were only named, l.282-291
Before (described, not quoted): a list of the works that are only named in the text, with bibliographic data, and the opened sources that quote them.
After:
```text
Works that are only named in the text were not opened; each is credited there through the opened source that quotes it. Of these works
the proof uses only the textbook facts and the unique continuation theorem; §1.3 of `solution/solution.md` names for each of these facts an
opened source in which its statement was checked.
```

### 42. `README.md`: decision 7 (full-solution label rule): Limitations, l.305
Before (described, not quoted): a sentence on who wrote and who reviewed the proof, with a sentence on its review status.
After:
```text
* The proof was written by an AI agent; the readings during the run were made by referee agents of the same model, each with a fresh context.
```

### 43. `README.md`: F3(b), decision 4: "(A2) cannot be omitted", Limitations, l.311
Before:
```text
and for
  conic ends it cannot be omitted (Proposition 8).
```
After:
```text
and for
  conic ends it cannot simply be dropped: (A1) together with an identification of the resonances with eigenvalues of Fredholm operators for each fixed h does not suffice (Proposition 8).
```

### 44. `solution/solution.md`: audit: λ_max, used in §7 and in the quotation of [Vac23, Theorem 3] in Appendix A, was defined only in the former Appendix C; the definition and the reason for "larger than ours" are added, §7, l.970 (the passage as changed by edit 11)
Before:
```text
σ(γ) = max(0,−Pr_γ/(6λ_max)), see (6.5) there, and it is larger than ours (see the remark in Appendix C).
```
After:
```text
σ(γ) = max(0,−Pr_γ/(6λ_max)), see (6.5) there, with λ_max the supremum over 𝒯 of limsup_n n^{−1}log J_n; it is larger than ours, since ϑ log Λ ≤ 1/8 (§5.4), λ_max ≤ log Λ and |Pr_β| < |Pr_γ| give ε₀ < |Pr_γ|/(6λ_max).
```

### 45. `solution/solution.md`: decision 10: the "(opened)" tags of the References are dropped, since the first sentence of the list says that the papers were opened, l.2474-2515
Before (described, not quoted): after 24 of the arXiv numbers, "(opened)", or "opened" before a note ("opened; cited in §8.9", "opened: version 1 of …", "both opened; …").
After: the arXiv number alone, or with the note, for instance
```text
arXiv:1004.3361 (numbering of the arXiv version).
arXiv:1105.3128.
arXiv:2609.14914 (cited in §8.9).
```
The heading "Sources for the facts of §1.3 (all opened):" is kept, since that list also contains encyclopedia articles.

## 2. Formatting and rebuilt files

After the edits, `solution/solution.md` was formatted by the run's own tools, as its `tools/finalize.sh` does
(`md_safe.py`, `rewrap.py` with width 150, `md_safe.py` again, which changed nothing): this re-breaks the lines of
the paragraphs that contain an edit; the sequence of words is that of the edited text, and every other line is
the run's line. Then `solution/solution.html`, `solution/solution.pdf`, `solution/short_proof.md` and
`solution/short_proof.pdf` were made again from it with the run's tools `make_html.py` (with edit 23), `make_pdf.py` (PyMuPDF 2.3) and `make_route.py`, in a new virtual environment with the versions of `solution/requirements.txt`. From the unedited text these tools give the run's `solution.html` and `short_proof.md`
byte for byte and PDFs with the same text as the run's. `short_proof.md` is therefore the run's extract of the
edited text; of its lines, all but the same 34 as in the run's version (the introduction, headings, bracketed notes and a
few fragments of lines) are lines of
`solution.md`. Only `make_route.py` of these tools is included (`short_proof.md` names it).

## 3. Header and new files

- `README.md`: a header written for the submission above the run's README (which has the edits of section 1).
- New: `EDITS.md`, `SHA256SUMS.txt`, `check_output.txt` (our re-run of the checks), `trace/`.

## 4. Not included

- `reviews/`: the reports of the run's 53 reviewing subagents, the drafts they read, and their working folders
  (some with extracts of third-party papers).
- `log.md`, `plan.md`, `status.json`: the run's work log, plan and status file (working notes).
- `task.md`: the run's copy of the problem statement (the statement is on the problem page).
- `scratch16/` to `scratch23/`: helper scripts, notes and small tests of the run.
- `sources/`: the downloaded papers and search results (third-party files).
- `solution/drafts/`: earlier versions of the README (`README_before_*` backups) and of parts of the text, and a note that
  is not part of the result.
- `solution/tools/` except `make_route.py` (the formatting tools, among them `make_html.py` and `make_pdf.py`), and the
  run's literature search scripts in `solution/`.
- The runner prompt of the run (see `trace/README.md`).
