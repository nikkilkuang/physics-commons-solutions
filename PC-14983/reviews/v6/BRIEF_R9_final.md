# Brief for the referee R9 (complete final text, version 6)

You are an expert in planar vector fields and bifurcation theory (level of an author of papers on sparkling saddle connections and equivalence of families of vector fields) and you referee the text for a
journal. You have not seen it before. Text: `reviews/v6/solution_v6.md` (raw source; `_` is a subscript, `^` a superscript), Figures 1-3: `geometry.png`, `lemma4.png`, `prop5.png` in the same folder.
The question that it claims to answer: `task.md`. Definition of moderate equivalence: `sources/gi2018/src/largeSupports.tex`, lines 255-289. Origin of the question and of the mechanism:
`sources/iks2018/src/unstable.tex` (search "singular point", "sparkling", "lem:corr-map"). Read nothing else in the run folder: not plan.md, log.md, status.json, README.md, notes/, code/, and no other
file in reviews/. (Other people have read earlier versions. Do not ask what they found; assume that they were too lenient.)

If the claim is false, you are the last person who can notice it. Work in this order:

1. **Before reading the proofs** of Proposition 2, Proposition 5, Proposition 6 and Lemma 12, try for each of them to find your own proof or a counterexample from the statement and the definitions alone.
   Write down what you believe the exponents, the sides, the signs and the limits should be. Then read the proof and compare.
2. **Read sections 0-5 completely**, line by line. For each lemma and proposition: is every hypothesis that is used available at that point? Is every object well defined? Is each "small/close/large" allowed to
   depend on what it depends on? Is each case distinction complete? Is each standard theorem applicable in the form in which it is quoted (smoothness, isolatedness, finiteness)?
3. **The whole argument from a distance.** Suppose V and V~ in the class are moderately equivalent by some H, h with no regularity except (E1)-(E3). Follow one point alpha_0 of Sigma through h and back and
   check that nothing used is a property that h or H_alpha need not preserve (smoothness, transversality, coordinates, order of tangency, exponents, orientation, neighbourhoods U_0, limits along special
   curves). Is m really forced? Try to construct an equivalence that changes m.
4. **Statement against question**: does the Theorem answer the question in task.md completely (finite k, nonempty open set of k-parameter families, modulus: continuous, nonconstant, equal on equivalent local
   families)? Is the meaning of "open" acceptable to an expert? Is the relation used really implied by the moderate equivalence of the question?
5. **Changes from version 5 to 6**: `reviews/v6/diff_v5_v6.txt`. Each one correct and consistent?
6. **Readability for a human expert**: list the (at most ten) places where a competent reader would get stuck longest, with a concrete suggestion (one or two sentences to add) for each.

Severity: FATAL (statement false or argument not repairable as far as you see), GAP (missing argument; say whether and how repairable), MINOR (wording, typo, missing one-line reason). Do not soften and do not
invent problems: for every issue give location, a concrete reason (if possible a configuration or numbers), and the repair. If you could not verify a step, say NOT VERIFIED.
Report: `reviews/R9_final_v6.md`, written once at the end in final form: result in numbers; list of issues; a verdict for every numbered statement and for Theorem (i), (ii), (iii); what you derived
independently (point 1) and how it compares; the readability list; what you did not verify.
Scripts only in `reviews/scratch_I/` (each single command under about one minute, at most 4 processes). No network access. Change no other file.
