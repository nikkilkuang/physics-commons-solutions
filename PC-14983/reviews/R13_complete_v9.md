# R13: complete reading of version 9 (audit of hypotheses, quantifiers, dependencies)

Referee: an AI agent with a fresh context (no human expert). Text: `reviews/v9/solution_v9.md`, all 647 lines read twice, sections 0–5 line by line. "L…" = line of this file. Instructions: `v9/BRIEF_R13_complete.md`.
README, status.json and SUMMARY were opened at 22:32 UTC, after the analysis for A–C; A–C were written down (22:46 UTC) before any other report was opened, and of R1–R12 only results and headings of issues were looked at (for the numbers in SUMMARY). plan.md, log.md, notes/, the RESPONSE files and other briefs were not opened. Own scripts: `reviews/scratch_L/`. Nothing else was changed. Time of this version: 2026-12-30 22:51 UTC.

## 1. Result in numbers

| severity | number |
|---|---|
| FATAL | 0 |
| GAP | 0 |
| MINOR | 8 (M1–M3 one missing half-sentence each in sections 1–3; M4–M6 wording in the text; M7, M8 README) |

| claim | verdict |
|---|---|
| Theorem (i): 𝔉 open in the stated sense, nonempty, m continuous | correct, proof complete |
| Theorem (ii): m not constant on open subsets, all values in [0,∞) | correct, proof complete (M4: say what "open subset" means) |
| Theorem (iii): moderately equivalent ⇒ equal m | correct, proof complete (M1–M3 are repaired in one line each and change no statement) |
| Does this answer the question in `task.md`? | yes, affirmatively, with k=12 |
| Lemmas 1–12, Propositions 1–6, (4.1), index formula 3.3, "no elliptic sectors" 1.5 | every one correct; every use satisfies the hypotheses (part A) |

I assumed that a gap exists and looked for it at every place where a statement is used. I did not find one. All eight issues are local; no statement of a lemma, a proposition or the Theorem has to be changed.

## 2. Issues

**M1 (MINOR, L107/L109, Lemma 2, last sentence).** "For α=0 the same analysis gives six separatrices and six hyperbolic sectors." *Reason:* the analysis before uses only |η_1|+|η_2| small. This gives at least one orbit tending to O in each arc J_out, J_in, not exactly one; with more than one there would be parabolic sectors. *Repair:* add "by 1.3 also ∂_θη_1, ∂_θη_2 are O(N); so (b+η_2)/(a+η_1) is strictly monotone in θ on small arcs, the difference of two orbits in such an arc grows for N→0, and only one orbit stays in it". *Effect:* none, later only the index −2 of v_0 is used (Lemma 3), and this follows directly from the homotopy to v\*.

**M2 (MINOR, L248–254, section 2.5).** "Consider (d,e) small, |e|≤C_3d … If Δ(d,e)=0, then … α∈𝐓 … these are the points e=e_T(d)." *Reason:* C_3 comes from (2.9), i.e. from points that are already known to be in 𝐓. For the existence of the curve the implication Δ=0 ⇒ α∈𝐓 is applied to (d,e_T(d)), for which only |e_T(d)|≤C'd with some other C' is known at this moment. *Repair:* write "Consider (d,e) small" (the implication does not need |e|≤C_3d); then α_T(d)∈𝐓, and (2.9) gives |e_T(d)|≤C_3d afterwards.

**M3 (MINOR, L327, Proposition 2).** "By Proposition 1, u_{α_k} has … near p and near q points of … total multiplicity ≤4." *Reason:* Proposition 1 speaks of u_{α_T(d)} only. For u_{α_k} one needs that the multiplicity is semicontinuous. It is really needed: without it 4 saddles + 2 antisaddles near p and 2 saddles near q would be compatible with all other counts. *Repair:* add "(preparation theorem, as in the proof of Lemma 3)", as it is done at L305.

**M4 (MINOR, L38, Theorem (ii)).** "not constant on any nonempty open subset of 𝔉": 𝔉 is a set of germs, and no topology on it is defined; (i) defines openness only through representatives on B×B'. The paragraph L41 says what is meant. *Repair:* in (ii) add "(open in the sense of (i): for representatives on B×B', C^6-topology, m taken at (α_\*,O_\*))"; in the proof (L94) the perturbation v\*[c,l']−v\*[c,l] is then taken in the coordinates at O_\*.

**M5 (MINOR, L635, section 6.6).** "m=|ln(A_1/A_2)| is not a complete invariant." This is a mathematical statement without proof: the text exhibits no two inequivalent families with the same m. README says correctly "Not investigated: … completeness of the invariant". *Repair:* "it is not claimed that m is a complete invariant; …".

**M6 (MINOR, L43 "Idea"; README, "Method" 2, line 35).** "For parameters near 𝐓 the points p and q split into triangles of three saddles" / "Near 𝐓 both points split into triangles of saddles". Not true for all parameters near 𝐓: (d,β^p,β^q,e) are coordinates (Prop. 3 (1)), and for β^p=(0,b), b≠0, p splits into only two saddles (the other two zeros are complex; `t9_split.py`). The proof does not use the sentence. *Repair:* "can split".

**M7 (MINOR, README, line 5).** "All reviews so far … (none found an error or a gap that affects the proof …)". Not true for the first round: R2 lists six and R3 one missing argument, with severity GAP, as README itself says further below. *Repair:* as in SUMMARY: "none found an error that affects the proof; the seven arguments missing in version 1 were added in version 2".

**M8 (MINOR, README, "Method" 3, lines 38–40; also L43).** "The numbers of the two kinds of connections with gap >ε have … the quotient ln λ(γ)/|ln λ(γ')|." It is not said which number is divided by which, and the natural reading (γ first) gives the inverse: by (4.6), (4.7) it is (number for γ')/(number for γ). Harmless for m. *Repair:* add these words.

## Part A. Dependency table

Notation: "ok" = all hypotheses hold at this place and only the proved conclusion is used.

| statement | hypotheses (exact) | conclusion (exact) | used at | check |
|---|---|---|---|---|
| Lemma 1 (L82) | V satisfies (A),(B) | g_α∈G₃, parameter coordinates with (1.2); omitted monomials of degrees 1,2,2 | L96 (all later sections), L156 (Ψ_0), 5 | ok; at L156 the complement is needed for v* instead of v_0: the text gives the argument (block triangular 3×3 matrix) |
| (i) (L92) | V_0 has a germ in 𝔉; V C^6-close on B×B' | exactly one special point near (0,O), continuous dependence | question / 0 | ok; needs only C^5 |
| Lemma 2 (L106) | form (1.2), N_0 and 𝒜 small | orbits through C_0ρ≤N≤N_0 leave U_0; everything recurrent is in K_α; v_0 has 6 hyperbolic sectors | L111, L118, 2.1 (p,q∈K_α, d≤2C_0ρ), 2.3 (connections in 𝔅), L248, L306 (repeated for weights 1,1), 5 | ok; L118 needs only the index of v_0 |
| Lemma 3 (L116) | α∈𝒜 (N_0, 𝒜 decreased) for the total numbers; the statements on one singular point hold for every smooth field | total multiplicity ≤10, index −2; types of points | L143, L281, L305, L406; semicontinuity of the multiplicity also at L305 and (not cited) at L327 | ok; see M3 |
| index is topological (L120) | orbit-preserving homeomorphism | index invariant | 5 | ok |
| no elliptic sectors (L122) | hyperbolic saddle, or nonzero 1-jet and (mult 2, index 0) or (mult 3, index −1) | no orbit that stays near z tends to z in both time directions | L307, L313, L315 | ok: (α)–(γ) contain only such zeros and simple antisaddles |
| Prop. 1 (L135) | family in 𝔉, form (1.2) | curve α_T(d), 𝐓∩𝒜'⊂curve, (a)–(c) | L270, L327, L331 (l^p>0), 3.5, L528 | ok |
| Lemma 4 (L198) | α∈𝐓 (six-saddles, 3 connections, empty corners) | \|ξ_i\|<Kρ² | L222 → (2.9) | ok; K is chosen before 𝒜 |
| Lemma 5 (L233) | d<d_1, \|e\|≤1; converse: two points with zero 1-jet and (2.9) | chart (d,e), û smooth, û_{0,e}=v̂[e] | L252, L347 | ok |
| Lemma 6 (L243) | (d,e) near (0,0) | ∂Δ/∂e(0,0)=diag(k_i), k_i≠0 | L254, L373 (at (d,e_T(d)), d small) | ok |
| Lemma 7 (L264) | (Sk1)–(Sk3); 𝒲 with closure free of the antisaddles; α near α_0 depending on 𝒲 | connections between points in 𝒲 stay in 𝒲 | L327 (Sk=Θ), L340 (second half of the proof), L406 (Sk(α')) | ok; (Sk1)–(Sk3) for Θ: Prop. 1 (a),(b); for Sk(α'): 3.2 and L340 |
| index formula (L284) | Jordan curve, coherently oriented, vertices with finitely many sectors, none elliptic | index inside =1+½Σ(h_v−1)≥1 | L254 (vertices p,q), L281, L291, L315, L408 | ok at all five places |
| Lemma 8 (L287) | quadratic field, Q̄ as in (2.1) with l_i>0; 3 saddles, 1 antisaddle, simple; 3 connections forming a Jordan curve | straight sides, (3.1), exponents l_i/l_j | L316, L331 | ok |
| Lemma 9 (L303) | fields w_k→w_∞ (smooth family), zero 1-jet at 0 with Q̄ as in (2.1), l_i>0; 𝒩 small in terms of w_∞; exactly 4 simple points →0; triangle of connections in 𝒩 | subsequence: rescaled fields →q̂ of Lemma 8 | L331 (α_T(d) fixed, l^p(d),l^q(d)>0 for small d), L340, L375 | ok; 𝒩_p has to be chosen before k, this is possible |
| Prop. 2 (L319) | 0<d<d_0, α_k∈𝐓', α_k→α_T(d) | grouping, type X or X*, (3.2) along a subsequence | (3.4), L340, L375, L380, L528 | ok |
| free separatrices (L340) | α∈𝐓' close to α_T(d) | the six leave U_0; (Sk1)–(Sk3) for Sk(α) | L380, (F4) | ok; "for α near α'" is an open condition |
| Lemma 10 (L359) | ε_p=0 | ∂g^p/∂ŵ^p(0) invertible | L373 | ok (also checked numerically) |
| Lemma 11 (L365) | (ε_p,ε_q)→0, (ŵ,e) near (0,0,e_T(d)) | Δ^ε→Δ in C¹, uniformly | L373 | ok |
| Prop. 3 (L345) | d<d_0; 𝒱 small | points of type X near α_T(d); nine gaps independent at all points of 𝐓'∩𝒱 | L380, Prop. 5 (slice), L495, L528 | ok; type X* by the mirror family |
| (4.1) (L389) | hyperbolic saddle, parameters near α' | Θ, Θ, O estimates, also for the inverse | L449, L495, L501 | ok; constants depend on α', later on α_0 only |
| Prop. 4 (L404) | α' of type X near α_T(d); α∈Σ near α' | s_1=S_1,…; λ(γ)>1>λ(γ') | L441 (only the part "which saddles can be inside"), L481, L528 | ok |
| Prop. 5 (L425) | α' as at the beginning of 4; exponents at α' within δ_0(l) of l_i/l_j | α'∈closure of Σ | L528 (V only) | ok; δ_0 is chosen before d |
| Prop. 6 (L476) | α_0∈Σ near α' | (i)–(iii) | Lemma 12 (for V and for Ṽ) | ok |
| (5.1) (L522) | (E1)–(E3), Lemma 2 for both families | h respects the seven sets near 0 | Lemma 12, L528 | ok, see part C |
| Lemma 12 (L524) | α' near α_T(d), α_0 near α', and the same for the images | φ̃∘h=φ at α_0 | L528 | ok |

*Circularity.* None. Forward references: Lemma 3 → 2.2 (degree of P_2:Q_2, self-contained), Prop. 1 (a) → index formula of 3.3 (self-contained), Lemma 9 → 1.5, 3.3, Lemma 8. Lemma 7 uses Prop. 1 only for the application to Θ.

*Order of choices.* l ⇒ δ_0; family ⇒ N_0, C_0', C_0 ⇒ C_1, constants of (2.3),(2.4) ⇒ K ⇒ 𝒜, C_2, C_3 ⇒ d_1, X_0, d_0, 𝒜' ⇒ d (small also for δ_0) ⇒ 𝒩_p, 𝒩_q, 𝒲(Θ) ⇒ α' ⇒ 𝒲(α'), sections, constants of (4.1) ⇒ η ⇒ α_0 ⇒ 𝒦, ℛ_0, τ, t_0 ⇒ r ⇒ r_1. Every object depends only on earlier ones: possible.

## Part B. Every "clearly / by continuity / by compactness / for small … / in the same way / mirror symmetry / time reversal"

"✓" = I formulated the full statement and proved it with the means of the text. "✓+" = true, but the proof needs a (short) argument that is not in the text; it is given here.

**Section 1**

1. L73 "because the roots c_i are simple": (c,l)→(P\*,Q\*)∈R⁶ is locally bijective; c_i=roots of H−2cG, L=lead(G), l_i=G(c_i)/Π_{j≠i}(c_i−c_j), conversely G by Lagrange interpolation, H=2cG+F. ✓
2. L75 independence of coordinates, L79 mirror symmetry: M_\*∂_x=a∂_X, M_\*(x∂_y)=(b/a)X∂_Y+(terms X∂_X,Y∂_X,Y∂_Y), M_\*∂_y=b∂_Y+e∂_X; brackets of the terms in parentheses with v_0 have degree ≥3. y→−y is the case b=−1, so it maps 𝔉 to 𝔉. ✓
3. L92 "(B) persists": dΨ_V at the zero is, after the chart g=h∘g_\*, the map in (B) for the germ at (α_\*,O_\*). "Exactly one zero near 0" holds in a fixed ball. ✓
4. L94 "are close to V and in 𝔉": (B) is an open condition on v_0 for fixed ∂_αv. ✓
5. L102 R̂ smooth at r=0. ✓
6. L109 "similarly for J_in", "the inequalities persist". ✓
7. L109 "For α=0 the same analysis gives six separatrices and six hyperbolic sectors": the analysis as written (η_i small in C⁰) gives at least one orbit tending to O in each arc. ✓+ : by 1.3 η_1, η_2=O(N) also in C¹, so dθ/d ln N=(b+η_2)/(a+η_1) has θ-derivative ≤−c<0 on a small arc J; the distance of two orbits in J grows like N^{−c} for N→0, so only one orbit stays in J. (Only the index −2 is used later; it follows directly from the homotopy to v\*.) → M1.
8. L118 "the statements on J≠0 are clear"; semicontinuity by the preparation theorem and Nakayama's lemma. ✓
9. L120 "t small compared with the periods": on a fixed small circle the two time-t maps are joined by φ_{(1−s)τ(t,x)+st}(x), no fixed points as long as these times are below the minimal period. ✓
10. L122 "For a hyperbolic saddle this is clear": local stable and unstable manifold meet only in z. "Reverse time", "replace (x,y) by (−x,−y)": the statement is symmetric; the second map changes the sign of a for m=2 and keeps x˙=y. ✓

**Section 2**

11. L145 "for small N_0, 𝒜": U_0 is convex, so the segment between two points with x_p=x_q lies in U_0. ✓
12. L151 Hadamard, uniform for d→0: iterate f(x)=x∫f'(tx)dt, then with x−d. ✓
13. L152–154 comparison of Taylor coefficients (checked with sympy, also the orders O((d+|s|)^w) of all 15 coefficients). ✓
14. L156 "C¹ on compact sets", "global diffeomorphism", "Hence … near 0": quasi-homogeneity + compactness of the unit sphere. ✓
15. L175 degree −2 and ≤2 preimages ⇒ exactly two simple preimages ⇒ monotone; "same at q" with the opposite sign. ✓ (4000 random pairs (S,G) with index −2 at both points: always the order and the table of the text)
16. L218 "so the cases ξ_1<0, ξ_2<0 follow", "so the cases ξ_3≠0 follow": both maps preserve the definition of 𝐓, (2.8), and the equality of the signs of h˙_i, n_p(c_i), n_q(c_i). ✓ (own enumeration of all 6 sign cases × 72 theta graphs: none survives)
17. L222 "for small 𝒜". ✓
18. L235 "uniformly for |e|≤1", "by compactness": a sequence of solutions with d_n→0, |e_n|≤C_3d_n has only the solution for (0,0) as limit point. ✓
19. L241 smooth dependence of R_i, L_i^q; L245 bounded solutions (formula of Lemma 6 checked by integration). ✓
20. L248 "For small d they follow them", "with X_0 large": X_0 depends on C_0, C_2 only. ✓
21. L250/L254: the first implication is formulated for |e|≤C_3d, but it is applied to e=e_T(d) before this bound is known for e_T. ✓+ : the implication uses only that (d,e) is small; then α_T(d)∈𝐓, and (2.9) gives |e_T(d)|≤C_3d afterwards. → M2.
22. L252 Jordan curve argument, also for i=2 with reversed roles. ✓
23. L254 "By continuity l^p(d),l^q(d)→l". ✓

**Section 3**

24. L266 first part of Lemma 7: the return map of u_α is close to 𝒫 on τ∩(𝒞(t_0)∖𝒞(t')), which is compact in τ∖{0}; perturbed singular points near Sk are inside 𝒞(t') for α near α_0. ✓
25. L268 "no part of the connected set Sk is attached to it from outside". ✓+ : a path in Sk from outside to ω(σ) would have to cross every turn of the spiral, i.e. a transversal segment between consecutive points of σ, infinitely often; but Sk meets a short transversal segment only finitely often. (The sentence in the text is the short form of this.)
26. L268 "by compactness": leaving U_0 (reaching N>N_0) is an open condition; finite covering of 𝒴. ✓
27. L281 Euler, "A connection between saddles which meets Φ_f would be contained in Φ_f". ✓
28. L285 "otherwise reverse time": index and h_v do not change. ✓
29. L297 "for almost all lines": if D̄ is not convex, an open set of lines meets D, the complement of D̄, D in this order; such a line meets C at least 4 times. ✓
30. L299 "reversing time assume positively", "The same holds for the other pairs". ✓
31. L305–L316 limits along subsequences; (∗) passes to q̂ because a segment transversal to q̂ is transversal to w̃_k for large k. ✓
32. L327 "near p and near q points of … total multiplicity ≤4": not part of Prop. 1. ✓+ : semicontinuity of the multiplicity, proved as in Lemma 3 with 4 instead of 10. It is needed: without it 4 saddles + 2 antisaddles near p and 2 saddles near q would not be excluded. → M3.
33. L327 "Similarly for q"; L331 "In the same way", "Similarly at q"; checked against an explicit field with three invariant parabolas (own script): all six vertices, lines, positions, exponents as in the text. ✓
34. L331 "The second case is its mirror image": y→−y exchanges κ_1 and κ_3 and l_1 and l_3, 𝒢 is defined without orientation. ✓
35. L333 "as close as we like": otherwise a sequence α_k→α_T(d_k) contradicts Prop. 2 and Prop. 1 (c). ✓
36. L340 "The same holds at q"; the statement on single α follows by contradiction from the one on sequences. ✓
37. L347 "In the same way define q(α)", "By continuity the claim holds for small d": at the limit field v̂[0] the 12×12 Jacobian of (x_q−x_p,β^p,β^q,e) is invertible (proof in the text; also numerically for 4 random (c,l)); the rescaled families converge in C¹. ✓
38. L349 "At q the argument is the same": I' is the left vertex on ℒ_1 and ℒ_2, M' the right one on ℒ_2 and ℒ_3. ✓
39. L355–357 "for all α near α_T(d)", diffeomorphism onto a cone. ✓
40. L367 "the others are similar (incoming ones after time reversal)": the equation for dϑ/d ln|x| does not depend on the direction of time; χ=(Σl)/l_i>1 for all six directions; at q replace x by |x'|. ✓
41. L371 "In the same way ϑ itself", "From x_0 to X=½ everything is smooth". ✓
42. L373 "All this is uniform in a neighbourhood": g^p, g^q are C¹ up to ε=0, Δ^ε by Lemma 11. ✓
43. L375 "by continuity": the centre V_1^k and the scale ε_k of Lemma 9 differ from p(α_k) and ε_p by a translation and a factor that converge. "Type X\* follows by the mirror symmetry". ✓
44. L377 "it is enough … to consider points of type X, for families with arbitrary l∈Λ": a point of type X\* of V is a point of type X of the mirror family, which has l reversed; Λ is symmetric; Σ, 𝐃, 𝐁, 𝐁', 𝐂, φ are defined without orientation. ✓

**Section 4**

45. L380 "leave U_0 for α near α'": open condition. ✓
46. L382 cyclic orders: computed from the explicit field; all six agree (I', S_1, S_2 in the opposite orientation, as the text allows). Corners ✓
47. L393 "By scaling X and Y", "does not affect (4.1)": for D'=φ_2∘D∘φ_1 with φ_i(0,α)=0 the α-derivative is O(∂_xD·x)+O(∂_αD)+O(D). ✓
48. L406, L414 "In the same way", L420 "Similarly for (4.3)": the only closed walks with the given passages. ✓
49. L441 Brouwer; "In the same way I' is inside γ'". ✓
50. L453 T=Θ(t^λ) for t≥x_0 uses (x_0+t)^λ−x_0^λ≥(1−2^{−λ})(x_0+t)^λ. ✓
51. L465 "this choice depends only on l": the terms with θ are multiplied by ratios l_i/l_j only. ✓
52. L467 ω(w_2). ✓
53. L471 time reversal: the bijection is the only anti-automorphism of 𝒢 (𝒢 has no automorphism ≠id); it preserves the cyclic orders at all six vertices, exchanges lines 1 and 3, (4.2) and (4.3), and the corners as stated (own script). In a one-dimensional map model with the sides taken from the explicit field, random constants and random exponents near l_i/l_j, the separatrices E,…,E_4, w, w_2, w', w'_2 follow exactly the walks claimed in (1)–(4). ✓
54. L484 "It persists for α near α_0", L485 "similarly if Ω is a focus or has purely imaginary eigenvalues". ✓
55. L486 (F3), L491 "The same argument applies to E_3", "Similarly for E_4": corners checked. ✓
56. L495 "the matrix tends to the unit matrix": for every α_0∈Σ near α' the four arguments b_{S_2I'}, b_{IS_1}, b_{MI}, b_{S_1I'} are ≠0 and tend to 0. ✓
57. L503 both signs of ε. ✓ (map model: for one sign no change of side at all, for the other one both sequences)
58. L505–506 choice of r, then r_1. ✓
59. L512 "Reverse time … the situation is the same": (S_2,S_1,t,ε)→(S_1,S_2,ε−t,ε). ✓

**Section 5**

60. L520 "the same holds for half-orbits, and for H_α^{−1}". ✓
61. L524 "by the continuity of h", L526 "Applying this to h^{−1}", "likewise". ✓
62. L528 "continuity of the exponents"; the denominators stay away from 0 by (3.4). ✓

## Part C. From (E1)–(E3) to m(V)=m(Ṽ)

**C1. Are the sets in (5.1) defined by properties that survive in the localised situation?** Yes.

- *Domains (L520).* (E3) with 𝒱=𝒜̃×Ũ_0 gives H_α(𝔻)⊂Ũ_0; (E3) with 𝒱=𝒜×(U∩U_0) gives that H_α^{−1} is defined on 𝔻̃ and maps it into U_0. K_α and K̃_{h(α)} shrink to O, Õ, so they are in int 𝔻, int 𝔻̃ for small α.
- *Orbits.* An orbit (half-orbit) of u_α that stays in 𝔻 has its image in the compact subset H_α(𝔻) of the open set H_α(U); so the image is a complete orbit (half-orbit) of ũ_{h(α)}, and it stays in Ũ_0. The same for H_α^{−1}. So singular points, connections, polycycles and closed orbits in U_0 and in Ũ_0 correspond to each other bijectively, because by Lemma 2 all of them lie in K_α, K̃_{h(α)}, and K_α is convex, hence contains the bounded domains surrounded by them.
- *Single properties.* 𝐓: number and type of sectors at p, q, three connections, no orbit in the bounded faces tends to p or q. 𝐓': index −1, nine connections with their directions, one singular point in each disc Φ_f, no orbit in Φ_f tends to a vertex. Σ: index, connections, interior of a Jordan curve, "exactly four sectors, all hyperbolic", limit sets of separatrices that lie in int γ, int γ'. 𝐃, 𝐁, 𝐁', 𝐂: index and connections with their directions. All of this is invariant under a homeomorphism that carries oriented orbits to oriented orbits (index: L120).
- *Orbits that leave U_0 or U* are not mentioned in any of the definitions. The free separatrices are used only inside the proofs for one family (Lemma 7, Propositions 2, 4, 6), never transported by H_α. "Antisaddle or closed orbit that does not surround i" in (S2), (S3) and the condition "in U_0" in 𝐃, 𝐁, 𝐁', 𝐂 are unproblematic for the same reason.
- *Orientation.* H_α may reverse the orientation of the plane, also for some α and not for others: then type X can go to type X\*, and the limit of φ̃ is Ã_2/Ã_1; this is the reason for |ln| in (0.2). The labels are unique, because the directed graph 𝒢 has no automorphism except the identity (own check).

**C2. Attempts to break the invariance.**

1. *Two families with A_1/A_2≠Ã_1/Ã_2, Ã_2/Ã_1.* Suppose that h respects 𝐓, 𝐓', Σ, 𝐃, 𝐂 and 𝐁, i.e. maps each layer ε=ε_n(β) near α_0 to a layer ε̃=ε̃_n(β̃). In this I see no contradiction: two sequences of layers converging to {ε=0} can always be matched. In 𝐃∩{ε>0} the hypersurfaces of 𝐁 and 𝐁' are ordered layers; h has to respect also the positions of the layers of 𝐁' among those of 𝐁, and the number of layers of 𝐁' per layer of 𝐁 tends to φ(α_0), for the other family to φ̃(α̃_0). The attempt fails at L526, "Its image in 𝒩̃^+ meets 𝐁̃ equally often … likewise ν̃'∘h−ν'".
2. *h exchanges the two sequences or the sides.* {ε>0} cannot be mapped to {ε̃<0}, because 𝐁∩𝒩^+≠∅ and 𝐁̃ lies in {ε̃>0} (L526). 𝐁 (connection *to* s_1) cannot be mapped to 𝐁̃' (connection *from* s_2), because time orientation is preserved. (Even then one would only get φ̃=1/φ, i.e. the same m.)
3. *φ is not constant along 𝐓.* The limit r(d) of φ at α_T(d) can vary with d (see the table in 6.4, item 3), and nothing is known about d̃(d) except continuity. This does not help: h(0)=0 and continuity force d̃→0 for d→0 (L528), and only the limits d→0, d̃→0 are compared.
4. *Without (E3)* H_α could map K_α to a part of the phase space outside Ũ_0, about which Lemmas 2, 3 say nothing; the proof would stop at L520, "By (E3) there are closed discs …". This is the only place where (E3) is used, and there it is available.
5. *h only bijective.* The path argument in L526 and the choice of α', α_0 in L524 need the continuity of h and h^{−1} at α≠0; it is part of (E1).

**C3. Does part (i) give a nonempty open set in the sense of the question?** Yes. For V_0 on B×B' the set of all V that are C^6-close to V_0 is an open set of 12-parameter families; each V in it has exactly one point (α_\*,O_\*) near (0,O) with germ in 𝔉; O_\* is an isolated equilibrium of the central field v_{α_\*} (Lemma 2 for α=0); m of this local family depends continuously on V, is not constant on any nonempty open subset (perturb V by v\*[c,l']−v\*[c,l] in the coordinates at O_\*), and is equal for V, V' whose local families are moderately equivalent. (Taylor coefficients of order ≤5 are used, so C^5 would be enough.) The derivation of (E3) from the formulation in the task (6.2) is correct: H_0(O)=Õ; the first exit point of the segment from H_α(U); contradiction to the continuity of **H**^{−1} at (0,Õ).

## Part D. Changes v8→v9, figures, short statements

**Changes (diff_v8_v9.txt).** All correct.

| change | check |
|---|---|
| sentence after (B) (L31) | correct: (B) = transversality to the set of fields with an equilibrium as in (A) near O (12 derivatives + shift + shear span the 15-dimensional space) |
| additions in "Idea" (L43) | correct, except the wording M6, M8 (M6 is older than v9) |
| captions of Figures 1–3 | correct, see below |
| [GI, Definition 2.11] | correct (own count of the numbered environments in `largeSupports.tex`) |
| [IKS, Lemma 5] | NOT VERIFIED (source not among my files) |
| "bound η/l_2" (L602, L604) | correct: the level η_b=l_2 ln(1/t) has to be >η, i.e. ln(1/t)>η/l_2 |
| 6.4, item 5: list of confirmed values | NOT VERIFIED (log not among my files) |
| 6.6, second item (L633) | correct and careful ("suggests", "not investigated") |

**Figures.** Compared with the text on the source images and in the PDF.

- *Figure 1.* (a) κ_1 above, κ_3 below, both to the right, κ_2 to the left; two antisaddles; free separatrices at p in the order L_3 (in), L_2 (out), L_1 (in), at q R_3^q (out), R_2^q (in), R_1^q (out). (b) graph 𝒢, type X, all nine directions, six free separatrices as in 3.4. (c) E from S_2 to S_1, γ below/left, γ' above/right, I in int γ, I' in int γ', two antisaddles in each interior, w winding onto γ from inside. All correct.
- *Figure 2.* Positions and arrows equal (2.8) and both rows of the table of Lemma 4; counterclockwise orders as in L191. Correct.
- *Figure 3.* Compared with steps (1)–(3) of Proposition 5: E passes I' in the corner f_23 (from S_2, to I) at distance x_1, then I in the corner f_12 at distance x_2 from the incoming separatrix; E_2 passes I in the outer corner (from M, to S_2) at distance y_1; E_3 passes I' in the outer corner (from S_1, to M') at distance z_1. w(1) on I→S_1 is on the f_1 side of E; w(2) between I and E_2; w(3) on the f_23 side of E and, on I'→I, between E and I; w_2 comes back on the f_23 side of the incoming separatrix of I and stays in ℛ. Order on the section S_2→I' from I' to the left: E, w(3), w_2; this agrees with the levels (distance from E): w(3) ≥η+½(l_3/l_2−1)η, w_2 η/2. All correct.

**PDF (of 22:01 UTC).** 32 pages; no cut, overlapping or missing text seen on any page. The word sequence and all decimal numbers of the PDF agree with v9 (own comparison; differences only from sub- and superscripts, contents, repeated table heads, position of the figures). `solution.md` differs from v9 in some bytes (first at l. 8); I did not open it, the PDF shows no difference in words there.

**README.** "Claim": true. "Result in a few lines": every sentence follows from the Theorem and is not stronger; formulas and the example recomputed (m=0.724775…, det (B)=±2774). "Method": true apart from M6, M8. "Proved, …": true; "Conjectured: nothing", "Not investigated: …": true (and better than L635, see M5). "Known before", "Not known, as far as I found": NOT VERIFIED. Line 5: see M7.

**status.json.** "headline": true, not stronger than the Theorem (positivity of the residues, sense of "open", transversality are mentioned). "verified": no statement about the mathematics is stronger than the text; the numbers FATAL/GAP/MINOR of R4–R9, R11, R12 agree with the result paragraphs of the reports; "no change of a statement or a proof" in v9 agrees with the diff. "novelty": NOT VERIFIED.

**SUMMARY.** The numbers for R4–R12 and "7 missing arguments" (R2: 6, R3: 1) agree with the reports. "No referee found an error that affects the proof": agrees (R2, R3: no false statement, missing arguments only). The single ticks of the table were not compared.
The entries on R13 ("in progress") have to be brought up to date.

## Addendum: state of 22:49 UTC

After the first complete form of this report (22:48 UTC) the README (22:49:43) and `solution/solution.pdf` (22:49:27, sha256 7defe3c0132859a9…) were changed. The verdicts above refer to v9 and to the README of 22:32 UTC. I compared the text of the new PDF with that of the old one (`pdf_new.py`); `reviews/v10/` was not opened. The new PDF differs from v9 only in the following points (and in page breaks and the place of the figures):

| point | new text | check |
|---|---|---|
| M1 | Lemma 2: arcs with (b/a)'<0; exactly one orbit stays in each arc for N→0 (at least one by the direction of b at the end points, at most one because the distance of two would grow) | correct |
| M2 | 2.5: "(d,e) small"; N≥C_0ρ because ρ(α)=O(d) by Lemma 5; "near α=0, 𝐓 corresponds to the zeros of Δ near (0,0)" | correct |
| M3 | Prop. 2: "(the multiplicity is semicontinuous; proof as in Lemma 3 with 4 in place of 10)" | correct |
| M4 | (ii): "open" as in (i), C^6-topology, m at (α_\*,O_\*); proof with the perturbation in the coordinates at O_\* | correct |
| M5 | 6.6: "It is not claimed that m … is a complete invariant" | correct |
| M6, M8 | "Idea": "For suitable parameters"; number for γ' divided by number for γ | correct |
| part B, no. 25 | Lemma 7: reason why nothing of Sk is attached from outside | correct |
| 6.5, References | two sentences on further publications and arXiv:2410.11465 | NOT VERIFIED (literature) |

README: M6, M7, M8 are repaired, the new sentences are correct. So no issue of section 2 is left in the new state, as far as these two files are concerned.

## What I could not verify

- The numbers of 6.4 (items 3–5) as output of the programs of the author; I only checked that the tables are consistent with the formulas (predicted levels, ratios of differences, limits from the residues). They are not part of the proof.
- Quotations from [IKS], the numbering "Lemma 5", the abstracts of [I], [DI], [GI2], the literature search and every sentence on novelty.
- The programs, logs and the section "Reproduce" of README; the byte differences between `solution.md` and v9; `solution.html`.
- The standard theorems listed at the end of the text were used as known.

## Own checks (scripts in `reviews/scratch_L/`)

| script | what | result |
|---|---|---|
| t1_algebra.py, t1b.py | (0.1), (1.1), first integral, brackets, (2.4)–(2.7), (2.10), (2.11) with sympy | correct |
| t2_lemma4.py | 4000 random pairs (S,G) with index −2 at p and q: order and table of Lemma 4; own enumeration, 6 sign cases × 72 theta graphs | always as in the text; none survives |
| t3_graph.py | explicit field with three invariant parabolas: 𝒢, type X, lines, cyclic orders, corners; automorphisms of 𝒢 | as in the text; one anti-automorphism, no automorphism ≠id |
| t4_model.py | map model with random constants and exponents, four l∈Λ: E, E_1–E_4, w, w_2, w', w'_2 | walks (4.2), (4.3), traps as claimed |
| t5b.py | sparkling connections in this model, both signs of ε | both sequences for one sign only; spacing in ln ln(1/ε) as in (4.6), (4.7) |
| t6_example.py | example 6.3, exact | correct |
| t7_ranks.py | Lemma 6 against integration, rank in Lemma 10, coordinates in Prop. 3 (1) | correct |
| t8_exponents.py | (3.2), (3.4) in the explicit field | correct |
| t9_split.py | splitting of a six-saddle for A=0, b≠0 | two saddles only (M6) |
| pdf_vs_source.py, pdf_vs_source_numbers.py | PDF of 22:01 UTC against v9 | no difference in words and decimals |
| pdf_new.py | PDF of 22:49 UTC against the PDF of 22:01 UTC | see the addendum |

(t5_sparkling_model.py was stopped by its time limit and is replaced by t5b.py.)
