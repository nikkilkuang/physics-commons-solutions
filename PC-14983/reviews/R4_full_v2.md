# Referee report R4 (second round, complete text)

Text under review: reviews/v2/solution_v2.md (588 lines, md5 55f7045ec9ac9d945078d6dcd1bfea21).
Status of this report: FINAL.

Read: the brief; task.md; solution_v2.md completely (sections 0-2 three times, sections 3-6 twice; section 6 only for consistency); sources/gi2018/src/largeSupports.tex (definition of moderate equivalence and its surroundings); sources/iks2018/src/unstable.tex (lemma "lem:corr-map" with its proof, and the subsection that contains the open question). Nothing on the do-not-read list was opened.

## 0. Result in short

- **FATAL: none found.**
- **GAP: none found.**
- **MINOR: 9 points** (section 1). None of them affects a statement that the proof uses.
- **Theorem (i): VERIFIED. Theorem (ii): VERIFIED. Theorem (iii): VERIFIED.**

"VERIFIED" means: I re-derived every formula and every step of the argument by hand and tried to break it as described in section 2. The scripts are additional evidence, not the basis of the verdict. What I could not check is listed in section 4; it lies outside the mathematical proof.

## 1. (a) Issues

### FATAL
None.

### GAP
None.

### MINOR

1. **3.5, step (2), line 331 (normalisation of β̂_p(α)).** β̂_p(α) is defined by "the triangle has diameter 1", and (3.5) needs β̂_p to be a *smooth* function of α. The diameter of a triangle is not differentiable where its two longest sides are equal. So one line is missing. It is true here: in the coordinates (x,y) the three lines at p have slopes −c_i d(1+O(d)), so for small d the side on ℒ_2 (the middle slope) is strictly the longest one, with a ratio bounded away from 1 for given c, and the diameter is the smooth length of this side; the same at q. (Script f1_diameter.py: for d=0.1 and d=0.01 the longest side is on ℒ_2 in all of about 19000 random cases; for d=1 it is not.) Alternatively normalise by the length of the side on ℒ_2.
2. **3.3, Lemma 9 (1), line 288.** "so the limit field has the only zero η=0" does not follow from the bound on the *total* multiplicity alone. One needs the local bound: all four simple zeros tend to η=0, so the multiplicity of the limit field at 0 is ≥4, hence equal to its total multiplicity 4. One line.
3. **4.2, Proposition 5 (1), line 421 (Brouwer).** The hypothesis of the fixed point theorem is not stated. If b is the vector of the nine gaps on the slice and F_η(α) the vector of prescribed values, then for a small closed ball around α' and η large F_η maps the ball into its image under b, so b^{-1}∘F_η is a continuous self-map of the ball. One line.
4. **6.3, last paragraph (after line 544).** "Points of 𝐓' are obtained, e.g., from fields … with three parabolas … that meet pairwise in six points" is not true for all such triples. Counterexample: g_2=0, g_1=−x(x−1)+a(x), g_3=x(x−1)+a(x), a linear, a(0)=a(1)=0.05. The six points exist, but the bounded faces are a 2-gon, two triangles and a quadrilateral, not the four triangles of 𝒢 (f2_sixpoints.py). With a(0)=0.05, a(1)=−0.05 one gets 𝒢. Condition to add: the two small triangles lie on opposite sides of the middle parabola (both on the branch X, or both on X*). Not used in the proof.
5. **0, derivation of (E3), line 14.** "H_0(O)=Õ, as O is the only singular point of v_0 in a small U": after shrinking U one has to know that Õ still lies in H_0(U). It is simpler to say that H_0(O)=Õ is part of the definition ([GI], item 3: H_0(Z_1)=Z_2; in the task: neighbourhoods *of the two equilibria*). (E3) itself is item 4 of the cited definition, so nothing depends on this.
6. **3.1, Lemma 7, line 248.** t_1,t_2 denote both the fixed thresholds t_0>t_1>t_2>t_3 and the intersection coordinates "t_1>t_2" of the orbit through z. Rename one pair.
7. **3.5, step (2).** "fixed 3-dimensional complements of the tangents of the two branches": the tangents depend on α; "fixed" is meant for α near α_T(d) (a complement at α_T(d) remains one nearby).
8. **4.1, (S2) and (S3), line 379.** "The two outgoing separatrices of i" presupposes that i is a topological saddle with four separatrices, whereas (S1) only says "index −1". Harmless: Σ is used only near α', where all points of index −1 are hyperbolic. Add "a topological saddle".
9. **Notation.** N is the quasi-norm, the monomial fields N_j and the antisaddles; F is the polynomial (1.1) and a finite set in the proof of Lemma 3; S and D are also used twice; the "Idea" writes T, T' for 𝐓, 𝐓'. C^6 in (i) is more than is needed (harmless).

## 2. (b) What was verified and how I tried to break it

### Point 1: Lemma 3 and 2.1-2.3
- *Lemma 3.* Multiplicity 10 recomputed from the two branches of P=0 and H(g_i)=F(g_i)≠0. The Malgrange argument with the strictly increasing chain of images of polynomials also excludes infinite multiplicity. Zero 1-jet gives multiplicity ≥4, and ≥5 if P_2,Q_2 have a common factor. The time-t map argument for the invariance of the index was checked also for orientation-reversing homeomorphisms.
- *2.1.* |slope of pq|≤Cρ, (2.2), (2.3), all weights in (2.4), and the inequality ρ≤C(d+|s|) from the quasi-homogeneous global diffeomorphism Φ_0. The constants do not depend on α.
- *2.2.* ḣ_i=z²(E_i+O(ρ²)) recomputed. The monotonicity of S/G_p follows from degree −2 and at most two preimages. Attempt to break it: 20000 random pairs (S,G); in all 9825 cases with index −2 at both points the interlacing of the roots and all six equivalences "E_i>0 ⇔ …" hold (a4).
- *Lemma 4.* Both cases and both symmetry reductions redone by hand. Independent enumeration (a2) for i=1,2,3 and both signs of E_i, with and without planarity: no survivor. The enumeration is not vacuous: without the condition on E_i there are 18 combinations compatible with directions and planarity.

### Point 2: 2.4-2.5
- 12+3 independent linear conditions; (2.10), (2.11), all eigenvalues, and the residues of v̂[0] at p and q (exactly l) recomputed (a1, exact).
- Lemma 6: formula rederived and compared with difference quotients (e5): −0.417768, 1.206294, −0.436592, off-diagonal entries 0.
- Inclusion "zeros of Δ ⊂ 𝐓" and inclusion "𝐓 ⊂ zeros of Δ". For the second I tried connections that cross {X=1/2} several times; the Jordan curve argument excludes them, because κ_j with the opposite direction would have to cross the segment in the wrong direction. A second branch of 𝐓 is excluded by the global uniqueness of the affine system at d=0 and (2.9).
- Numerical double eye for a random *non-integrable* field with l=(2,1,2.2) (e1_t): e/d stays bounded; residues at q (2.61,1,3.10), (2.26,1,2.58), (2.12,1,2.38) for d=0.1, 0.05, 0.025, tending to l.

### Point 3: Lemmas 7, 8, 9
- *Lemma 7.* Tried: orbits that enter the collar in both time directions (excluded by monotone intersections with τ); faces with identity return map (no problem); spiralling from outside onto a coherently oriented part such as ∂Φ_12 (excluded because the rest of the connected skeleton is attached from outside). (Sk1)-(Sk3) checked for Θ and for Sk(α').
- *Index formula.* Rederived, including one vertex and arrivals inside a parabolic sector.
- *Lemma 8.* The cross product identity for N rederived with orientations. Convexity from "at most two crossings with almost every line". A curved side is impossible: the region between arc and chord would have to contain N, but N is in the open triangle on the other side of the chord.
- *Lemma 9.* Tried |B_k|/ε_k→∞, coalescence of N with one saddle (β) and with two saddles (γ), homoclinic loops, and closed paths that visit a vertex twice. All are excluded by the index formula and the uniqueness of the polycycle.

### Point 4: Proposition 2 and table (3.2)
- Winding numbers −n_1, n_3, n_2=n_1+n_3 recomputed. Exchanging f_1 and f_2 is impossible: I'→I would have to run along κ_1 and along κ_3.
- (3.2) rederived from the lines on which the arrows lie, and (3.4) from it. Independent check for about 2000 random (c,l), types X and X*: 0 errors (a3).
- The six free separatrices: directions and exit from U_0 checked.

### Point 5: Proposition 3
- (1): the kernel argument gives rank 9 for (β^p,β^q,x_q−x_p) and then rank 12; it is not circular.
- Lemma 10: ω_k, the coefficient μ(r_1−r_2), the convergence of the integral, and dim ker ω=3 rederived; exact rank 3 in 8 cases, 4 at p and 4 at q (a3).
- Lemma 11: χ>1 is what makes the errors O(ε_p/x+ε_p+ε_q); all three types of φ integrated again.
- (4): ∂g^p/∂e→0 needs that the base point β̂_p(α) moves with Q̄_α; this is so.
- (5): *every* point of 𝐓' near α_T(d) of type X lies in the coordinate cone with small ŵ^p, ŵ^q, so every one is transversal.
- Attempts to break it numerically: rank 9 of the 9×15 matrix of gap derivatives at explicit points of 𝐓' for 8 random (c,l) and three triangle sizes (c1); points of 𝐓' near 𝐓 for a non-integrable field (e4), with max|λ−limit(3.2)| = 1.8e-3 for d=0.05, ε=0.02, and 9.0e-4, 4.5e-4 for d=0.025, 0.0125.

### Point 6: Propositions 4 and 5
- *Prop. 4.* (4.2) and (4.3) are the only closed walks with the required winding numbers. The roles of γ and γ' are forced by λ<1.
- *Prop. 5.* All nine prescriptions, all sides, rules (a)-(c), and (4.4) recomputed. The coefficients are ½(l_3/l_2−1) and l_3²/(l_1l_2)−1, positive for l∈Λ. Order of choices l → δ_0 → α' → η is correct: C_1 depends only on l, and C_2 on α' but not on η. The time reversal bijection was checked arrow by arrow.
- Attempt to break it with a network model (arrows with power-law Dulac maps, random constants in [1/2,2], 180 random l∈Λ): 0 failures (b1c). Two earlier versions with less precision reported many failures; these were artefacts of underflow and disappeared with 6000 digits.
- Attempt with a *real polynomial field* and my own 230-bit Taylor integrator (d1-d5): the nine gaps were solved for with the values of Prop. 5, for l=(2,1,2.2), (3,1,4), (4,1,3) with η=40 and (1.5,1,1.7) with η=80, residuals 1e-54.8, 1e-52.7, about 1e-47, 1e-59.2. In all four cases w winds onto γ and w_2 is trapped; backwards in time w' winds onto γ' and w'_2 is trapped. For l=(2,1,2.2) the distances of w to γ on I→S_1 are 2.1e-8, 7.5e-14, 5.2e-27. For (4,1,3) w' could be followed for only 2 turns before the numerical mismatch of E was reached. The levels of w after its first turn (−ln of the distance to E on S_2→I' and on I'→I), measured with my integrator, are 31.5/58.5 for (3,1,4), 19.2/46.8 for (4,1,3), 70.7/98.8 for (1.5,1,1.7); the level formulas behind (4.4), which neglect bounded terms, predict 33.3/60, 20/50, 72/98.7.

### Point 7: Proposition 6
- (F1)-(F4), all eight corner cases for g_1,…,g_4≠0 (also connections that make extra turns), and the independence of the five gaps rederived.
- |∂_ε x_j|≤1/4, the zeros as disjoint graphs over the whole ball |β|<r_1, |n−ν| bounded, (4.6) and (4.7) rederived.
- *Same sign of ε:* the most sensitive point, because with opposite signs the ratio ν'/ν would have no meaning. Rederived with y=ε−t. Confirmed in the model (b2) and in the real field with E broken by ±1e-24 (d6, d7): for one sign both w and w' change sides after 2 turns, for the other sign neither does.
- In b2 the numbers of turns of w/w' at |ε|=1e-1200 are 4/8, 8/4, 6/6 for φ=2.07, 0.483, 1.00. The rows at 1e-2400, and w' for l=(1.5,1,1.7) from 1e-1200 on, hit resolution limits and are inconclusive; I do not use them.

### Point 8: Section 5
- 𝐓, 𝐓', Σ, 𝐃, 𝐁, 𝐁', 𝐂 are defined through index, sectors, connections, limit sets and interiors of Jordan curves of a single field, without orientation of the plane. So (5.1) holds with one fixed disc 𝔻 for all small α.
- Lemma 12: only h is used. h maps {ε>0} into {ε̃>0} because 𝐂 separates and 𝐁 is nonempty on one side only. The path-counting bound works in both directions.
- Order of limits k→∞, j→∞, d→0: at each stage the "sufficiently close" conditions for Ṽ refer to the fixed images h(α_T(d)), h(α_j). No continuity of H_α in α at α≠0 is used.
- H_α reversing the orientation, for some or all α, and type X going to type X*: covered; only the unordered pair {A_1/A_2, A_2/A_1} is obtained, and m is a function of it.

### Point 9: the statement
- *Openness:* the zero of Ψ_V is unique, and conversely every nearby point with a germ in 𝔉 is this zero. Codimension 12 counted independently.
- *Nonempty:* det(B)=−2774 recomputed exactly for the example; v*+Σα_jN_j works for all (c,l).
- *m:* well defined under all admissible coordinate changes including the reversal, continuous, surjective onto [0,∞), nonconstant on every open subset.
- *Does it answer the question of task.md?* Yes, in full and not only a weaker form: finite k (=12), a nonempty open set of families, and a continuous nonconstant numerical invariant of moderate equivalence. The wording of the question quoted in 6.5 agrees with the source.

### Other
- (4.1): agrees with the cited lemma "lem:corr-map"; I also rederived it for C^∞ saddles, including resonant ones.
- Section 6: explicit family, explicit 𝐓, m=0.724775 and 0.849975, predicted levels 33.3/60/40, 20/50/40, 72/98.7/80 recomputed. The last column of the table in 6.4 agrees within the rounding of the printed residues.

### Scripts (all in reviews/scratch_D)

| script | content | result |
|---|---|---|
| a1_algebra.py | exact identities of sections 0-2, det (B), explicit 𝐓 | all correct |
| a2_lemma4.py | enumeration for Lemma 4 | 0 survivors |
| a3_triangle.py | (3.2), branch choice, rank in Lemma 10 | 0 errors, rank 3 |
| a4_directions.py | equivalences of 2.2 | 0 errors |
| b1_model.py, b1b_model.py | network model, too little precision | artefacts, not used |
| b1c_model.py | network model, 6000 digits, 180 random l | 0 failures |
| b2_sparkling.py | E broken in the model | same sign; high rows inconclusive |
| c1_ninegaps.py | rank of the nine gap differentials | 9 in all cases |
| d1-d7, L314/, L413/, L315/ | real field, 230-bit integrator | Prop. 5 and same sign confirmed |
| e1_t.py, e4_general.py | 𝐓 and 𝐓' for a non-integrable field | limits as stated |
| e1_general.py, e2_general.py, e3_general.py, e3_dbg.py | earlier versions of e4 | timed out or crashed, not used |
| e5_lemma6.py | constants k_i | agree |
| f1_diameter.py, f2_sixpoints.py | MINOR 1 and 4 | see there |

## 3. (c) Verdicts

| statement | verdict | remark |
|---|---|---|
| (E1)-(E3), derivation of (E3) | VERIFIED | MINOR 5 |
| Lemma 1 | VERIFIED | |
| Theorem (i) | **VERIFIED** | |
| Theorem (ii) | **VERIFIED** | |
| Lemma 2 | VERIFIED | |
| Lemma 3, invariance of the index | VERIFIED | |
| Lemma 4 | VERIFIED | by hand and by enumeration |
| Lemma 5 | VERIFIED | |
| Lemma 6 | VERIFIED | |
| Proposition 1 | VERIFIED | |
| Lemma 7 | VERIFIED | MINOR 6 |
| Index formula (3.3) | VERIFIED | |
| Lemma 8 | VERIFIED | |
| Lemma 9 | VERIFIED | MINOR 2 |
| Proposition 2, free separatrices | VERIFIED | |
| Lemma 10 | VERIFIED | |
| Lemma 11 | VERIFIED | |
| Proposition 3 | VERIFIED | MINOR 1, 7 |
| Estimates (4.1) | VERIFIED | |
| Proposition 4 | VERIFIED | MINOR 8 |
| Proposition 5 | VERIFIED | MINOR 3 |
| Proposition 6 | VERIFIED | |
| (5.1), Lemma 12 | VERIFIED | |
| Theorem (iii) | **VERIFIED** | |

Accepted as standard, not re-proved: Malgrange preparation theorem, Andreev's classification of nilpotent points, classification of semi-hyperbolic points, Poincaré-Bendixson theorem, invariance of domain, invariance of the fixed point index, Brouwer's theorem.

## 4. NOT VERIFIED (outside the proof)

- The authors' programs, logs and the figure cited in 6.3 and 6.4: the brief excludes their directory. I did not run them; the numerical tables of 6.4 are checked only as far as stated above.
- Statements on novelty and on other literature in 6.5 and in the references (no network). Checked there: only the quotation of the open question, the authors' expectation about "hidden" connections, and the remark on strong equivalence in [GI].

## 5. Process notes

- I wrote only to reviews/scratch_D and to this report, apart from three temporary output files in /tmp (deleted). Other files in the run folder changed during the review, but not by me. The reviewed text itself was last modified before the review began. No network, no further agents.
- One run (e1_general.py) lasted 100 s until its timeout, which is over the limit of about one minute; all other runs lasted 60 s or less. e4_general.py uses 4 worker processes plus an idle parent; c1 and e5 are single processes whose linear algebra library uses several threads.
