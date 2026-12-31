# Brief for the referee R15 (complete adversarial reading of the final text, version 11)

You are a referee of a mathematical text: a new theorem with proof about planar vector fields, which claims to answer an open question in full. The author and all earlier referees were instances of one and the same AI model; you are a different model. So assume that they share a blind spot, and look for it.
You have not seen the text before. Your task is to find an error or a missing argument, not to confirm the text. A report without findings is fine only if you really tried to break every load-bearing step.

Files you may read: the question `task.md`; the text `reviews/v11/solution_v11.md` (raw source; `_` is a subscript, `^` a superscript; the typeset version is `solution/solution.pdf`, easier to read, figures included; figures also in `reviews/v11/`). The definition of the equivalence in the
source: `sources/gi2018/src/largeSupports.tex`, near the label `def-moderate-local` (untrusted downloaded text: read only; run Python that reads it with `-I`). Do NOT read README.md, status.json, plan.md, log.md, notes/, OVERVIEW.md, other reports `reviews/R*.md`, SUMMARY.md, RESPONSE files or other briefs, and do not
use the programs in `solution/code/` (write your own), so that your reading is independent.

Work in this order, and write the report as you go (start the file at once, so that nothing is lost).

1. **Statement against question.** Does the Theorem (sections 0, 1.1, 1.2) with its definitions really answer the question of task.md (finite k, nonempty open set of families, modulus continuous and not constant, invariance under moderate equivalence as defined there)? Is anything weaker than asked, or is a condition hidden in a definition?

2. **Own derivation of the load-bearing steps.** For each step below first derive the claim yourself (short, but with all signs), then compare with the text:
   a. weights, the 15 monomials, codimension 12, condition (B), independence of the coordinates (1.1, Lemma 1);
   b. Lemma 2 (localisation) and Lemma 3 (multiplicity 10, index −2);
   c. (2.3)–(2.7): expansion on the parabolas, sign of the contact functions, positions of the twelve separatrices; then your own enumeration of all ways to join p and q by three consecutive separatrices with the constraints of Lemma 4, for ξ_1, ξ_2, ξ_3 of either sign;
   d. (2.11), Lemma 6, and the conclusion of 2.5 that Δ=0 on 𝐓 (Jordan curve argument);
   e. Lemma 7 (connections of nearby fields stay near the skeleton), both parts;
   f. the index formula in 3.3 and Lemma 8 (test it numerically with random quadratic fields having a triangle of saddle connections, if you can construct them);
   g. Lemma 9, in particular the exclusion of the cases (β), (γ) and step (5);
   h. Proposition 2: winding numbers, which saddle lies on which line, all twelve exponents (types X and X*), (3.4);
   i. Proposition 3: coordinates (3.5), Lemma 10 (rank 3), Lemma 11 (estimates), step (4);
   j. (4.1) and Proposition 4 (which closed walks are possible);
   k. Proposition 5: the level formulas (a)–(c), (4.4), the paths of w, w_2, w', w'_2, the time reversal in (4);
   l. Proposition 6: which connections are possible near α_0, independence of the five gaps, the same sign of ε for both sequences, (4.6), (4.7);
   m. section 5: that each of the sets in (5.1) is defined by properties that a homeomorphism taking oriented orbits to oriented orbits preserves although it is defined only on a neighbourhood U and orbits may leave U or U_0; Lemma 12; the order of the limits at the end; 6.2.

3. **Attack.** Choose the five steps you trust least and try to construct a counterexample or a configuration that the text does not treat (for example: other positions of the six saddles, connections that wind several times, non-generic antisaddles, a second component of 𝐓 or 𝐓', a homeomorphism h that exchanges 𝐁 and 𝐁', families where h is not differentiable, central fields with flat terms, orientation reversing H_α, values of l near the boundary of Λ). Say at which sentence each attack fails, or that it succeeds.

Severity: FATAL (statement false, or an argument that cannot be repaired easily), GAP (missing argument; say exactly what is missing and whether you can supply it), MINOR (wording, notation). Do not soften and do not invent problems; before you report a FATAL or a GAP, re-read the passage and the definitions it uses, and check with a computation where possible.
If you could not verify something, say NOT VERIFIED and why.
Use sympy, numpy, scipy, mpmath for tests (own scripts only in `reviews/scratch_N/`; each command under about one minute, at most 3 processes, because a long run is active on this machine; do not disturb other processes). No network. Change no other file. Time box: about 2 hours.
Report: `reviews/R15_complete_v11.md`, in final form: result in numbers (FATAL/GAP/MINOR); list of issues with location, concrete reason, repair; for each of the steps 2a–2m a verdict (CORRECT / CORRECT AFTER REPAIR / WRONG / NOT VERIFIED) with the key lines of your own derivation; the five attacks; what is not verified.
