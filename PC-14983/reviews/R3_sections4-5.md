# Referee report R3: sections 0, 4 and 5 of `solution_v1.md`

Scope: statement in section 0, section 4 (Σ, Propositions 4, 5, 6), section 5 (Lemma 12, end of the proof of (iii)).
Sections 1-3 were read for notation and taken as given; I only checked that they are used correctly.
I did not read the author's notes, plan, log or scripts. Scratch programs: `reviews/scratch_C/`.

**Outcome.** I found no false statement and no step that cannot be repaired in a few lines.
There is one real omission (issue 1: order of quantifiers for δ_0 in Prop. 5). It is repaired below. All other issues are MINOR.

---

## (a) Issues

### Issue 1. GAP (repaired here). Prop. 5, proof part (3), "Write 𝓔 for terms bounded by C(δ_0η_a+δ_0η+1)" and "Hence for small δ_0 (depending on l) and large η"

Prop. 5 claims that δ_0 depends **only on l**. This is indispensable: in "End of the proof" d and j are chosen so that the exponents at α_j are δ_0-close to l_i/l_j, so δ_0 has to be fixed *before* α_j=α'. In the proof one letter C covers two different things:

* the coefficient of the θ-terms;
* the O(1) coming from the Θ-constants in (4.1), which depend on α' and are not bounded as α'→α_T(d).

If C may depend on α', then δ_0 depends on α' and the statement is not proved. The paper never says that the first constant is independent of α'.

*Repair.* Put r=max l_i/l_j, Θ=max_v|θ_v|≤1/10, u=η_a−η≥0. Inserting (a)-(c) successively:

    η_b=(l_2/l_1)u+(1+θ_{I'})η+O(1),
    η_c=(l_3/l_1)u+(1+θ_I+(l_3/l_2)θ_{I'})η+O(1),
    η_d=(1+θ_{S_1})(1+θ_M)η_c+O(1),
    η_e=(l_3/l_2)(η_d−κη)+(1+θ_I)κη+O(1),
    η_g=(1+θ_{S_2})η_e+O(1).

Hence

    η_g−η_a=(1−κ)(l_3/l_2−1)η+(l_3²/(l_1l_2)−1)u+e_1+e_2,   |e_1|≤C_1(l)Θ(η+u),   |e_2|≤C_2(α'),

with C_1(l)=10(1+r)² (the direct estimate gives ≤4.64r(1+r)+2.1). Since |θ_v|≤rδ_0+o(1) as η→∞, it is enough to choose δ_0 with

    10 r(1+r)² δ_0 ≤ ¼ min{(1−κ)(l_3/l_2−1), l_3²/(l_1l_2)−1, (1−κ)(l_1/l_2−1), l_1²/(l_2l_3)−1},

and *afterwards* η≥η_*(α') to absorb C_2(α'). Remaining cases:

* If η_a<η but the orbit still passes between E and I, then |u|≤Θη+O(1), and the same inequality holds with u replaced by 0.
* For w after I, S_1, M and for w_2 after I, S_2, I' the relative error is at most (1+Θ)³−1≤3.31Θ. The choice of δ_0 gives Θ≤(1−κ)/160, so these levels stay on the correct side of κη and of η.
* In the reversed-time estimates (4) the references sit at levels η+𝓔, κη+𝓔 instead of exactly η, κη. This enlarges the constant, but 10(1+r)² still suffices. I checked this last point numerically, not by a written estimate.

Numerical check: over 3000 random l∈Λ the true constant is at most 0.164·10(1+r)² (`delta0.py`), and at most 0.395·10(1+r)² if errors in the reference levels are included (`delta0_rev.py`). For l=(3,1,4) it is 34.8 forward and, with reference errors, 36.1 in reversed time; |θ|≤0.01 is admissible there.

Request: write two constants C_1(l), C_2(α') instead of C, and say that the order of the choices is l, κ, δ_0, then α', then η.

### Issue 2. MINOR. Section 4, "Corners": orientation of the lists
"Their cyclic orders are ..." mixes orientations. With the plane oriented as in Prop. 1 (κ_1 above, κ_3 below), the lists for S_1, S_2, M, I' are clockwise and those for I, M' are counterclockwise. Nothing later depends on this, because only adjacency is used, but say "up to orientation". The corners at S_1, S_2, M, M' are used in Prop. 4 and in Prop. 6 (1) but are not listed. They are:

| vertex | corners |
|---|---|
| S_1 | f_1 (from I, to M); f_12 (from I, to I'); outer: (to M, free in), (free in, to I') |
| S_2 | f_23 (from I, to I'); f_2 (from M', to I'); outer: (from M', free out), (free out, from I) |
| M | f_1 (from S_1, to I); the other three are outer |
| M' | f_2 (from I', to S_2); the other three are outer |

### Issue 3. MINOR. Prop. 4, first paragraph
Two facts are used without being stated: for α near α' the field u_α has in U_0 exactly ten singular points, all simple (Lemma 3: total multiplicity ≤10, and the ten points of α' persist), so (i) "singular point of index −1" means one of the six hyperbolic saddles, and (ii) the antisaddles inside Γ are exactly the N_f with ν_f=1. Point (ii) is what turns "at least two antisaddles" into "{f: ν_f=1} has two elements". Add one sentence.

### Issue 4. MINOR. Definitions of Σ, 𝐃, 𝐁, 𝐁', 𝐂
* "in U_0" is missing in all of them (it is present in 𝐓, 𝐓').
* For general α∈𝐃 the quadruple (s_1,s_2,m,m') need not be unique, so "further point" is ambiguous. For example, at points of 𝐓' the quadruple (S_1,I,M,I') also satisfies the connection requirement. Write "for some choice of the quadruple". Near α_0 uniqueness is proved in Prop. 6 (1), and (5.1) holds with either reading.

### Issue 5. MINOR. Section 5, "The sets ... are defined in these terms"
This is asserted, not checked. It is true (see (b), item 8). Two half-sentences are missing:
* the half-orbits and limit sets in (S2), (S3) lie in the closures of int γ, int γ', hence in int D;
* the image under H_α of a complete orbit with closure in int D is a complete orbit of ũ_{h(α)}, not just an arc, because its closure is compact in the open set H_α(U).

### Issue 6. MINOR. Prop. 6 (2): "(including the passage at a positive distance from I)"
Between τ and its return the orbit passes I' and I along E, and I again along E_2, all at positive distance for fixed α_0. Write "from I' and I". Also say that t_0 and 𝒩_0 are chosen after α_0 and small compared with these distances.

### Issue 7. MINOR. Prop. 6 (3): choice of r
"r can be chosen for both": specify that r avoids both zero sets at β=0 (each is discrete in (0,r_0)), and that r_1 is decreased afterwards for both sequences simultaneously. The proof is then complete as written.

### Issue 8. MINOR. Lemma 12, "sufficiently close"
The smallness of |α'−α_T(d)| and |α_0−α'| has to be chosen for V **and**, through the continuity of h at α_T(d) and at α', for Ṽ. One clause suffices. In the final paragraph this means k≥k(j), j≥j(d), and it is why the limits must be taken in the order k→∞, j→∞, d→0. The constants C_2(α_j) of issue 1 are not uniform in j, but they are not needed after k→∞.

### Issue 9. MINOR. Section 0, (E2), (E3)
* State that U does not depend on α. This is so in [GI]; the wording of the problem leaves it open.
* The derivation of (E3) from joint continuity also uses H_0(O)=Õ. This holds because O is the only singular point of v_0 in a small U.
* "is near ∂U" should read "leaves every compact subset of U".

### Issue 10. MINOR. Definition of Λ
The inequalities l_2<l_1, l_2<l_3 follow from the other two: l_3⁴>l_1²l_2²>l_2³l_3 gives l_3>l_2, and symmetrically l_1>l_2. Harmless; worth saying, since it shows Λ={A_1>0, A_2>0}.

### Issue 11. MINOR. Notation
D denotes a Dulac map D_v, the return map (4.5), a disc (section 5), a ball (Theorem (i)) and a compact set (Lemma 7). ν denotes the winding indicators ν_f, an exponent (Lemma 11) and the counting functions.

---

## (b) What was verified, and how

**1. Cyclic orders, corners, exponents.** Derived by hand from the straight triangles and checked by program (`darboux.py`) on explicit fields with three invariant parabolas, which realise 𝒢. In 240 of 240 random samples the nine arrows, the line numbers 1, 2, 3, the cyclic orders and the exponents (3.2) agree with the paper. Of the four possible relative positions of the two triangles, exactly two give a graph isomorphic to 𝒢; they have the exponents of types X and X* (`graph_types.py`). So (3.2)-(3.4) are used correctly.

**2. Prop. 4.** Every step of the winding-number argument was rechecked. Independent brute force:
* `walks.py`: all 2144 cyclic closed walks of length ≤21 in the ribbon graph. The simple ones are the four triangles and the walks (4.2), (4.3), nothing else.
* `prop4_enum.py`: all 36 polycycles with three vertices on these walks; 8 have exactly one saddle inside. The only pairs satisfying (S0) and (S1) are (s_1,s_2,m,m',i,i')=(S_1,S_2,M,M',I,I') and the same with γ and γ' exchanged. The exchanged one is excluded by λ<1 and (S2), as in the paper.

**3. Prop. 5, rules (a)-(c) and (4.4).** Rederived; correct, including λ<1 and t close to x_0 in (c). Attempts to break it:
* *Honest maps x→K x^λ*, random K at every corner and random θ, with working precision adapted to η (`honest_run.py`, `honest_run2.py`). (S0), (S2), (S3) hold for all tested η beyond a threshold in 300/300 samples in the bulk of Λ and 180/180 samples with margins 0.02-0.06. With 4-8 turns the levels of w and w' increase in all 185 computed cases (105 further cases were skipped because the numbers get too large).
* *Extremely close to ∂Λ* (`logspace.py`): A_1, A_2 down to 10⁻⁴, 40 turns, exact formulas in logarithmic form. 3000/3000 correct in both time directions, for w, w_2 and the orbit at t_max.
* *Control outside Λ* (`logspace_control.py`): with A_1<0 the forward test fails in 150/150 cases, with A_2<0 the reversed test fails in 150/150. My first version of this control had no power (it only checked that levels increase) and was corrected.
* *Explicit polynomial vector fields* (`run1.py`, `run3.py`, `s1check.py`): points of Σ were computed in double precision for l=(2,1,2.2), (3,1,4), (1.5,1,1.7), (4,1,3), (2.2,1,2). For η large enough, w follows γ and w' (backwards) follows γ' until the distance falls below machine precision (at least 1.6 turns), w_2 stays near Φ_{f_23}, w'_2 near Φ_{f_12}. For the first three l I also computed winding numbers: int γ contains I, N_{f_1}, N_{f_23}; int γ' contains I', N_{f_12}, N_{f_2}. For small η some of these properties fail, as expected.
* *Smaller triangles* (size 0.05, η=30, 220 bits, `mpsolve.py`): residual 2·10⁻⁵⁹; levels of w 39.6, 64.9, 126.2 (recursion 39.0, 60.8, 113.5), of w' 44.3, 54.7, 73.7 (recursion 36.8, 49.2, 71.8). With the same triangles η=12 is not enough: the threshold depends on α', which is the point of issue 1.

**4. Brouwer argument.** The nine targets are continuous in α and bounded by a quantity tending to 0 with η, so a small closed ball is mapped into itself. Correct. Numerically the nine gaps have rank 9 at the points tested (smallest singular value 0.14-0.25).

**5. Time reversal (4).** `reversal.py`: the bijection maps 𝒢 to 𝒢 with reversed arrows, exchanges lines 1 and 3, f_1↔f_2, f_12↔f_23, (4.2)↔(4.3), and preserves all cyclic orders (it is a rotation by 180° in the explicit picture).

**6. Prop. 6 (i).** (F1)-(F4) rechecked, including nodes, weak foci and semistable cycles for ω(w_2). The case distinction for g_1,...,g_4 was tested in the model x→K x^λ on 12000 random perturbations of points of Σ in all nine gaps (`persist.py`): 0 violations. Independence: in explicit fields the 5×5 matrix of derivatives differs from the unit matrix by at most 0.048, 0.021, 0.011 for η=8, 10, 12, l=(2,1,2.2) (`indep.py`), consistent with the claimed limit.

**7. Prop. 6 (ii), (iii).** Induction on J_n, the bound |∂_εx_j|≤1/4, uniqueness, and (4.6), (4.7) rechecked by hand; correct. The sign claim is right: w meets W^s(S_1) at t=ε>0, and w' meets W^u(S_2) at y=ε>0. Numerically:
* model, 90 samples (`sparkle.py`): both counting functions are monotone in ln(1/ε); for ε<0 (three values per sample) w and w' stay on the inner side for all 8 turns followed;
* explicit field l=(2,1,2.2), η=9 (`eps_n.py`): 𝐁 at 5.68e−5, 2.99e−10; 𝐁' at 1.22e−5, 6.46e−7, 4.00e−9, 4.28e−13. Successive increments of ln(1/ε'_n) have ratios 1.73, 1.80 (expected limit 1.818);
* explicit field l=(1.5,1,1.7), η=8: 𝐁 at 3.66e−3, 1.54e−4, 3.13e−7, 1.26e−12, ratios 1.96, 2.00 (expected 1.927); first five values of 𝐁' found, ratios still in the transient (0.72, 0.91, 1.05; expected 1.324);
* for −10^{−2.5}<ε<−10^{−9} neither separatrix completes a turn in the respective direction.

  In double precision only these first terms are accessible, so this confirms the side and the rate, not the asymptotics. A higher-precision run for further terms was not completed and is not used.

**8. Section 5.** For each set I listed the defining properties: sectors, index, connections, interiors of Jordan curves, limit sets, "surrounds". All are invariant under a single H_α; continuity of H_α in α≠0 is never used. Localisation: D and D̃ exist by (E3), and both inclusions H_α(D)⊂Ũ_0, H_α^{−1}(D̃)⊂U_0 are needed and available.

**9. Lemma 12.** Tried: α on 𝐁, paths touching 𝐁̃ without crossing, different boxes for h and h^{−1}, h exchanging the sides of ε=0, h(α') of type X*, orientation-reversing H_α. None causes a problem. The sign of ε̃∘h is fixed by 𝐂 and 𝐁, and φ is defined through "attracting/repelling", hence independently of the type.

**10. Final limits.** For type X*, a_{S_1}+a_{S_2}+a_M→A_2 and a_{S_1}+a_{S_2}+a_{M'}→−A_1, so φ̃→Ã_2/Ã_1 as claimed. In explicit fields φ(α_η) approaches A_1/A_2: 1.672, 1.525, 1.489 for η=8, 11, 14 (limit 1.478) with l=(2,1,2.2); 2.239, 2.104, 2.073 for η=11, 15, 19 (limit 2.064) with l=(3,1,4) (`phi.py`).

**11. Does the Theorem answer the question?** Yes, if sections 1-3 hold: k=12 is finite; 𝔉 is nonempty and open in the sense of (i); m is continuous and nonconstant (2.064, 2.340, 1 at the three listed l, before taking |ln|); (iii) uses only (E1)-(E3), which are implied by the definition in the problem, so invariance holds for a weaker relation than required.

---

## (c) Verdicts (assuming sections 1-3)

| Item | Verdict |
|---|---|
| Section 0: use of (E1)-(E3); Theorem answers the question | CORRECT (wording: issues 9, 10) |
| Cyclic orders and corners | CORRECT (issue 2) |
| Proposition 4 | CORRECT (add the sentence of issue 3) |
| Proposition 5 | CORRECT AFTER REPAIR (issue 1; repair given above) |
| Proposition 6 | CORRECT (issues 4, 6, 7) |
| (5.1) and localisation | CORRECT (issue 5) |
| Lemma 12 | CORRECT (issue 8) |
| Theorem, part (iii) | CORRECT AFTER REPAIR (only through issue 1) |

Limits of this report: the numerical experiments are consistency checks on particular fields and models and prove nothing by themselves; the verdicts rest on the line-by-line check of the arguments. Sections 1-3 (existence and uniqueness of 𝐓, Lemma 9, Props. 1-3) were not refereed here, and (iii) depends on them entirely.
