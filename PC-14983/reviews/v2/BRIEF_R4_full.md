# Brief for the second-round referee R4 (complete text)

Text under review: reviews/v2/solution_v2.md (a proof that generic 12-parameter local families of planar vector fields have a numerical modulus of moderate topological equivalence). The question it answers: task.md. The definition of moderate equivalence it uses: sources/gi2018/src/largeSupports.tex, lines 255-285.

Do not read: notes, plan.md, log.md, status.json, README.md, solution/, other files in reviews/. You are to judge the written text only, unanchored.

Task: assume that the proof contains a real gap or error, and find it. Read the whole text line by line, sections 0 to 5 (section 6 only for consistency with the rest). Re-derive every formula. For each lemma and proposition try to construct a counterexample or a configuration the argument overlooks. Points at which a hidden error would be most damaging:
 1. Lemma 3 and 2.1-2.3: the case analysis of Lemma 4, the degree/monotonicity argument for the invariant directions, uniformity of the constants.
 2. 2.4-2.5: that near alpha=0 the set T is exactly one curve (both inclusions), and that its residues tend to l.
 3. Lemma 7 (connections stay near the skeleton), Lemma 8 (straightness), Lemma 9 (limit of small triangles; excluded cases beta, gamma).
 4. Proposition 2: which triangle sits at p and which at q; the table (3.2).
 5. Proposition 3: the coordinates (3.5), Lemmas 10 and 11, the uniform implicit function theorem, and that *every* point of T' near T is transversal.
 6. Proposition 4 (winding numbers) and Proposition 5 (existence of points of Sigma; signs and sides of all passages; rules (a)-(c); order of the choices l, delta_0, alpha', eta; time reversal).
 7. Proposition 6 (which connections are possible, independence of the five gaps, counting functions, asymptotics (4.6), (4.7), same sign of epsilon for both sequences).
 8. Section 5: that the sets are defined by topological properties of single fields and are therefore respected by h; localisation; Lemma 12; the order of the three limits; orientation-reversing H_alpha; type X against type X*.
 9. The statement: is the class open and nonempty in the claimed sense, is m a well defined continuous nonconstant function, does the theorem really answer the question in task.md (or only a weaker question)?

Severity scale: FATAL (statement false or argument cannot be repaired as far as you see), GAP (missing argument, say whether and how repairable), MINOR (wording, typo, missing one-line reason).
Report to reviews/R4_full_v2.md: (a) all issues with location, severity, and a concrete reason or counterexample; (b) what you verified and how you tried to break it; (c) a verdict for every numbered statement and for the Theorem (i), (ii), (iii). Do not soften: if you could not verify a step, say NOT VERIFIED.
Scripts only in reviews/scratch_D (each run under about one minute, at most 4 processes). No network access. Change no other file.
