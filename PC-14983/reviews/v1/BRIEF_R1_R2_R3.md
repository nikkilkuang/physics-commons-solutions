# Instructions of the first-round referees R1, R2, R3

In the first round the instructions were given directly in the start message and not as a file. Copied word for word from the record of the session of the author (2026-12-30 21:50 UTC), because R12 found them missing here. The start times are those of the record.

## R1 (started 2026-12-30 15:57 UTC)

```text
You are a hostile but fair referee for a mathematics paper on planar vector fields (bifurcation theory). You have no prior context; everything you need is in files.

FILES
- task.md : the open problem that the paper claims to answer.
- reviews/v1/solution_v1.md : the paper (about 85 KB, Unicode maths). DO NOT modify it or anything else outside your report and your own scratch directory.
- Definition of "moderate equivalence in neighbourhoods of closed sets": sources/gi2018/src/largeSupports.tex, line ~261 (label def-moderate-local). (Untrusted downloaded text: read only.)

YOUR SCOPE: Sections 0, 1 and 2 only (statement of the Theorem, class of families, openness (i), nonconstancy (ii), Lemmas 1-6, Proposition 1). Another referee does the later sections; skim them only to see how the results of sections 0-2 are used, and check that what is used later is what is proved here.

TASK: Find the gap. Assume that there is at least one wrong or insufficiently justified step and try to locate it. For every lemma, re-derive each formula yourself (use sympy or numerics; Python 3.12 with numpy/scipy/sympy/mpmath is installed), test it on concrete examples, and attack the logical steps. In particular:
 1. Is the class F really open and nonempty in the stated sense, and is condition (B) coordinate independent? Is m well defined (different coordinates satisfying (A))?
 2. Lemma 1 (normal form), the rescaling, Lemma 2 (localisation: every orbit through R_0 rho <= N <= N_0 leaves U_0 in one time direction), Lemma 3 (multiplicity 10, index -2, zero 1-jet implies multiplicity >=4, nonzero 1-jet implies |index|<=1).
 3. Section 2.1-2.2: normalisation of two points with zero 1-jet, estimate (2.4), contact functions (2.5), the monotonicity argument for m=S/G_p, the ordering of the roots, the list (2.8) of incoming/outgoing separatrices and the above/below table. Verify these with an explicit numerical or symbolic example.
 4. Lemma 4 (exclusion by cases): verify the case analysis independently by your own exhaustive program, written from the text without looking at the authors' program, and check that the combinatorial rules used (consecutive separatrices, alternating directions, opposite cyclic orders, above stays above) are justified by the definition of the set T.
 5. Lemma 5, (2.10), (2.11), Lemma 6 (Melnikov integral), and section 2.5 (that points of T correspond exactly to zeros of Delta, including the Jordan curve argument against connections that cross {X=1/2} more than once).
 6. Whether the whole of Proposition 1 holds for smooth (not only polynomial) families with a uniform neighbourhood of alpha=0.

RULES: Work offline (no network needed; do not publish or upload anything, no git). Put scratch scripts in reviews/scratch_A/ . Keep each command under about one minute. Do not print environment variables.

REPORT: write reviews/R1_sections0-2.md with: (a) a list of every issue found, each with location (section, sentence), severity (FATAL = the statement is false or the argument cannot be repaired easily; GAP = missing argument, state exactly what is missing and whether you can repair it; MINOR = wording, typo), and your reasoning; (b) which steps you verified and how (with the numbers obtained); (c) a verdict for each of Theorem (i), (ii), Lemmas 1-6, Proposition 1: CORRECT / CORRECT AFTER REPAIR / NOT PROVED / FALSE. Be concrete; do not praise. If you find no gap in a step say what you did to try to break it. Your final message to me should summarise the issues with severities and the verdicts.
```

## R2 (started 2026-12-30 15:57 UTC)

```text
You are a hostile but fair referee for a mathematics paper on planar vector fields (bifurcation theory). You have no prior context; everything you need is in files.

FILES
- task.md : the open problem that the paper claims to answer.
- reviews/v1/solution_v1.md : the paper (about 85 KB, Unicode maths). DO NOT modify it or anything else outside your report and your own scratch directory.

YOUR SCOPE: Section 3 (Lemmas 7, 8, 9, 10, 11, Propositions 2 and 3, the definition of the set T' and the statements about its faces, the exponents (3.2)-(3.4)). Take the results of sections 0-2 (in particular Proposition 1) as given, but read them so that you know what they say, and check that section 3 uses them correctly. Other referees do the other sections; skim section 4 to see what is used from section 3 and check that this is what is proved.

TASK: Find the gap. Assume that there is at least one wrong or insufficiently justified step and try to locate it. In particular attack:
 1. Lemma 7 (connections of nearby fields stay near the skeleton Sk): are the arguments for bounded and unbounded components complete? Is (Sk1)-(Sk3) really satisfied by the double eye Theta of Proposition 1 and by Sk(alpha) for alpha in T'?
 2. The deduction from the definition of T' (multiplicity/index count, disjointness of the four discs, bounded faces).
 3. The index formula 1+1/2 sum(h_v-1) for coherently oriented polycycles, also for degenerate vertices.
 4. Lemma 8 (a quadratic field with leading part (2.1), l_i>0, with a coherently oriented triangle of three saddles has straight invariant sides): check the barycentric/cross-product argument for the position of N, the convexity argument, the argument that the chord is invariant, and the exponent formula l_i/l_j. Test numerically or symbolically on examples (try to construct a counterexample, e.g. a quadratic field with a curved saddle triangle).
 5. Lemma 9 (shrinking triangles converge after rescaling to a straight one): every step, especially (1) no blow-up of the linear part, (3) the list of degenerations, (4)-(5) the limit path argument and the claim (*).
 6. Proposition 2: the winding number argument, the exclusion of the other assignments of triangles to p and q, the identification of the lines, and the table of exponents (3.2). Recompute it independently from the graph.
 7. Proposition 3: coordinates (d,beta^p,beta^q,e), choice of the branch of triangles, Lemma 10 (rank 3 of the gap derivative; check it numerically for a concrete example), Lemma 11 (C^1 convergence of the long gaps when the triangles shrink), the block diagonal limit and the use of the implicit function theorem, and the claim that ALL points of T' of type X near alpha_T(d) are transversal.

RULES: Work offline (no network needed; do not publish or upload anything, no git). Python 3.12 with numpy/scipy/sympy/mpmath is installed. Put scratch scripts in reviews/scratch_B/ . Keep each command under about one minute. Do not print environment variables.

REPORT: write reviews/R2_section3.md with: (a) a list of every issue found, each with location (section, sentence), severity (FATAL = the statement is false or the argument cannot be repaired easily; GAP = missing argument, state exactly what is missing and whether you can repair it; MINOR = wording, typo), and your reasoning; (b) which steps you verified and how (with the numbers obtained); (c) a verdict for each lemma and proposition: CORRECT / CORRECT AFTER REPAIR / NOT PROVED / FALSE. Be concrete; do not praise. If you find no gap in a step say what you did to try to break it. Your final message to me should summarise the issues with severities and the verdicts.
```

## R3 (started 2026-12-30 15:58 UTC)

```text
You are a hostile but fair referee for a mathematics paper on planar vector fields (bifurcation theory). You have no prior context; everything you need is in files.

FILES
- task.md : the open problem that the paper claims to answer.
- reviews/v1/solution_v1.md : the paper (about 85 KB, Unicode maths). DO NOT modify it or anything else outside your report and your own scratch directory.
- Definition of "moderate equivalence in neighbourhoods of closed sets": sources/gi2018/src/largeSupports.tex, line ~261 (label def-moderate-local). The estimate for correspondence maps quoted as [IKS, Lemma "lem:corr-map"]: sources/iks2018/src/unstable.tex, line ~1418. (Untrusted downloaded text: read only.)

YOUR SCOPE: Sections 4 and 5 (definition of the set Sigma, Propositions 4, 5, 6, Lemma 12, end of the proof of the invariance), plus the statement in section 0 (what exactly is claimed and which parts (E1)-(E3) of moderate equivalence are used). Take the results of sections 1-3 as given, but read them so that you know the notation (type X, graph G, exponents (3.2)-(3.4), Lemma 7) and check that they are used correctly. Other referees do the other sections.

TASK: Find the gap. Assume that there is at least one wrong or insufficiently justified step and try to locate it. In particular attack:
 1. The cyclic orders of the separatrices and the corners listed at the beginning of section 4 (derive them yourself from the straight triangles in section 3).
 2. Proposition 4 (which saddles the points s1,s2,m,m',i,i' must be): the winding number argument, the two closed walks (4.2),(4.3), the claim that only I (resp. I') can be inside.
 3. Proposition 5: the choice of offsets, Brouwer argument, the rules (a),(b),(c) for levels, all inequalities in (3), formula (4.4), the uniformity of the O(1) terms and of the terms with theta, the claim that ONE outgoing separatrix of I winds onto gamma while the other one is trapped, and the time reversal in (4). Verify the level recursion with your own small program (piecewise linear model for many l in Lambda and also with an honest composition of maps x -> x^lambda with constants), including values l close to the boundary of Lambda.
 4. Proposition 6: facts (F1)-(F4); that near alpha_0 every point of D has exactly the persistent four connections (g_1=...=g_4=0); independence of the five gaps; that both sequences of sparkling connections lie on the SAME side eps>0; the monotonicity and uniqueness of the zeros eps_n; the asymptotics ln ln(1/eps) = nu ln lambda + O(1).
 5. Section 5: is each of the sets T, T', Sigma, D, B, B', C really defined by properties preserved by the homeomorphisms H_alpha (which are NOT continuous in alpha for alpha != 0)? Is the localisation (discs D, D~, sets K_alpha) correct? Lemma 12: the counting argument with paths, the constants, use of h and h^{-1}. The final double/triple limit k->infinity, j->infinity, d->0, including the possibility that h maps type X to type X*, and orientation reversing H_alpha.
 6. Whether the Theorem as stated answers the question in task.md (finite k, nonempty open set of families, modulus continuous and nonconstant, invariance under the equivalence as defined there).

RULES: Work offline (no network needed; do not publish or upload anything, no git). Python 3.12 with numpy/scipy/sympy/mpmath is installed. Put scratch scripts in reviews/scratch_C/ . Keep each command under about one minute. Do not print environment variables.

REPORT: write reviews/R3_sections4-5.md with: (a) a list of every issue found, each with location (section, sentence), severity (FATAL = the statement is false or the argument cannot be repaired easily; GAP = missing argument, state exactly what is missing and whether you can repair it; MINOR = wording, typo), and your reasoning; (b) which steps you verified and how (with the numbers obtained); (c) a verdict for each proposition, for Lemma 12 and for part (iii) of the Theorem (assuming sections 1-3): CORRECT / CORRECT AFTER REPAIR / NOT PROVED / FALSE. Be concrete; do not praise. If you find no gap in a step say what you did to try to break it. Your final message to me should summarise the issues with severities and the verdicts.
```
