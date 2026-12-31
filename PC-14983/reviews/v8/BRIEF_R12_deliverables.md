# Brief for the referee R12 (final audit of the deliverables)

A mathematical text (new theorem with proof about planar vector fields) has been refereed several times. You do not referee the proof again as a whole. You check the final state of the deliverables as a human
expert would see them who has to decide about a submission: is everything that is said there true, consistent, understandable, and honest?

Files: the question `task.md`; `README.md`; `status.json`; `solution/solution.pdf` (final text; the same text as raw source: `reviews/v8/solution_v8.md`, `_` is a subscript, `^` a
superscript); `solution/OVERVIEW.md`; `reviews/SUMMARY.md`; `reviews/RESPONSE_round2.md`; the review reports `reviews/R*.md`; programs and logs in `solution/code/`.
Do not read plan.md, log.md, notes/.

1. README.md, status.json, OVERVIEW.md, SUMMARY.md: check every factual sentence against the files. In particular: is the short statement of the result (headline, "Result in a few lines") exactly what the Theorem in section 0 of the
   solution says, not more? Are the statements about the reviews (which version, complete or not, numbers of FATAL/GAP/MINOR, what was found) equal to what the reports say? Is anything claimed as proved or verified that is only numerical, or the other
   way round? Do all files and commands named there exist? (Do not run the long commands; the quick ones may be run in a copy in `reviews/scratch_K/`.)
2. `reviews/v8/diff_v7_v8.txt`: the changes after the last referee. Are they correct, and are the numbers in the new item 5 of section 6.4 equal to those in `sp_a.log`, `sp_b.log`, `sp_a.json`, `sp_b.json`, `verify_sparkling.log`?
3. The PDF: look at all 31 pages as images (render them with pymupdf at 80-100 dpi). Report every layout error: overlapping or cut text, wrong or missing symbols, a table that runs out of the page, a heading or a caption separated from its content,
   figures that cannot be read, broken references.
4. Theorem against question: read section 0, section 5 and section 6.2 of the solution carefully (use the other sections as proved). Does the Theorem answer the question of task.md with the equivalence that is meant there? Try to find a gap in the last steps: is every
   condition of moderate equivalence that is used really part of the definition, and is every step from "h maps the sets 𝐓, 𝐓', Σ, 𝐁, 𝐁' to the corresponding sets" to "m(V)=m(Ṽ)" justified by a quoted statement?
5. Readability: name at most ten places in README, OVERVIEW and in sections 0 and 6 that a mathematician who has not seen the text before will misunderstand or cannot decode, with a concrete better wording.

Severity: FATAL, GAP (missing argument), MINOR (wording, number, layout). Do not soften and do not invent problems; for each issue give the location, a concrete reason and the repair. If you could not verify something, say NOT VERIFIED.
Report: `reviews/R12_deliverables.md`: result in numbers, list of issues, for each of the five points what you checked. Time: about 40 minutes. Scripts and images only in `reviews/scratch_K/` (each command under about one minute, at most 4 processes).
No network. Change no other file.
