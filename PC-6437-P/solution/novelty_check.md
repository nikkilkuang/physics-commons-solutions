> **Header note (added for the submission).** The follow-up run's novelty re-check (2027-01-01, about 08:45 to 09:30 UTC), with two edits (`EDITS.md`). The saved answers, the search scripts and their results (`sources/`, `code/`) are not included. Our later searches are in the Notes of the submission.

---

# Novelty re-check (2027-01-01)

## Physics Commons (GitHub API, about 08:45 UTC)
- Issues that mention "PC-6437": #16152 (accepted 2026-12-31), its review issue #16837 ("Confirmed correct"), and #16188 (on PC-14125, mentions the problem only). "PC-006437": no issue.
- Issues that mention "Bartnik": 43. Opened because of their subject: #2882 (PC-11052), #5950 and #5767 (PC-6431), #13401 (PC-8410), #16398, #16188, #15856, #6910.
  None of them decides whether the infimum is positive, or attained, for an immersion `F` that is not injective on the open ball. So Theorem P (positivity with a quantitative bound, whose absolute constant is not computed, readings (S) and (U)), Theorem Q (two-sided bound for small overlaps) and the dichotomy for `H > 0` are not contained in them.
- Closest results:
  - #16152, Theorem 2: lower bound for the mass with overlap under the additional hypothesis that `B ∪ M` is `Λ`-bi-Lipschitz to `R^3`.
  - #5950, Theorem 1: `m >= c(η) > 0` for round data with `H <= η < 2`, exterior no-horizon condition. Its Theorem 2.1 excludes that a tiny horizon touches the filling. It does not treat data that come from an immersion into `R^3`.
  - #2882: a body can be hidden behind a tiny neck if a thin part of it passes through the neck.
Saved answers: `sources/commons/`.

## arXiv (API, 09:20-09:30 UTC, scripts `code/run_arxiv_search.sh`, `code/run_arxiv_search2.sh`, results in `sources/arxiv_2027-01-01/`)
Eighteen queries (Bartnik mass, static vacuum extension, quasi-local mass, stability of the positive mass theorem, minimal surfaces in AF manifolds, fill-ins, Penrose inequality, harmonic coordinates and mass, immersions and Bartnik, drawstrings).
- Nothing submitted after 2026-12-05 treats the Bartnik mass of data that come from an immersion, static extensions of nonembedded data, or horizons touching a body.
- Papers after 2026-12-05 whose abstracts were read because of their subject: 2612.15231 and 2612.19023 (quasilocal mass and total mean curvature for spin initial data), 2612.33388 (approximation by scalar-flat metrics, ADM mass), 2612.33096 (isoperimetric mass in higher dimension), 2612.44606 (rigidity of spherical caps), 2612.50655 (Hawking mass near infinity). Not related to the question. Several papers of December 2026 on "Bartnik" concern his cosmological splitting conjecture.
- Most recent paper on static extensions: An-Huang 2609.28101 (September 2026), already used by the prior run: near given static data.
Limits: only arXiv metadata was searched; MathSciNet was not available.

## Related statement in the literature
[DS, Theorem 1.4] (arXiv 2302.07414): the Bartnik capacity of an admissible domain is positive unless the domain embeds isometrically in `R^3`. There the extensions are smooth across the boundary of the domain and contain no closed minimal surface except possibly their boundary; the statement is qualitative. Theorem P allows exact data `(γ,H)` with a corner, excludes only minimal surfaces that enclose `∂M`, and gives a quantitative bound (with an absolute constant that is not computed).
[A19, Section 4] (arXiv 1903.03822) suggests that the mass of every body arising from a nonembedded immersion "should still be defined and be zero"; Theorem P shows that this fails in the readings (S) and (U) for every overlap in the interior.
