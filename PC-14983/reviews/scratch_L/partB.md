## Part B. Every "clearly / by continuity / by compactness / for small … / in the same way / mirror symmetry / time reversal"

"✓" = I formulated the full statement and proved it with the means of the text. "✓+" = true, but the proof needs a (short) argument that is not in the text; it is given here.

**Section 1**

1. L73 "because the roots c_i are simple": (c,l)→(P\*,Q\*)∈R⁶ is locally bijective; c_i=roots of H−2cG, L=lead(G), l_i=G(c_i)/Π_{j≠i}(c_i−c_j), conversely G by Lagrange interpolation, H=2cG+F. ✓
2. L75 independence of coordinates, L79 mirror symmetry: M_\*∂_x=a∂_X, M_\*(x∂_y)=(b/a)X∂_Y+(terms X∂_X,Y∂_X,Y∂_Y), M_\*∂_y=b∂_Y+e∂_X; brackets of the terms in parentheses with v_0 have degree ≥3. y→−y is the case b=−1, so it maps 𝔉 to 𝔉. ✓
3. L92 "(B) persists": dΨ_V at the zero is, after the chart g=h∘g_\*, the map in (B) for the germ at (α_\*,O_\*). "Exactly one zero near 0" holds in a fixed ball. ✓
4. L94 "are close to V and in 𝔉": (B) is an open condition on v_0 for fixed ∂_αv. ✓
5. L102 R̂ smooth at r=0. ✓
6. L109 "similarly for J_in", "the inequalities persist". ✓
7. L109 "For α=0 the same analysis gives six separatrices and six hyperbolic sectors": the analysis as written (η_i small in C⁰) gives at least one orbit tending to O in each arc. ✓+ : by 1.3 η_2=O(N) also in C¹, so d θ/d ln N=(b+η_2)/(a+η_1) is strictly monotone in θ on a small arc J, and two different orbits cannot both stay in J for N→0. (Only the index −2 is used later; it follows directly from the homotopy to v\*.) → issue M1.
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
21. L250/L254: the first implication is formulated for |e|≤C_3d, but it is applied to e=e_T(d) before this bound is known for e_T. ✓+ : the implication uses only that (d,e) is small; then α_T(d)∈𝐓, and (2.9) gives |e_T(d)|≤C_3d afterwards. → issue M2.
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
32. L327 "near p and near q points of … total multiplicity ≤4": not part of Prop. 1. ✓+ : semicontinuity of the multiplicity, proved as in Lemma 3 with 4 instead of 10. It is needed: without it 4 saddles + 2 antisaddles near p and 2 saddles near q would not be excluded. → issue M3.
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
44. L376 "it is enough … to consider points of type X, for families with arbitrary l∈Λ": a point of type X\* of V is a point of type X of the mirror family, which has l reversed; Λ is symmetric; Σ, 𝐃, 𝐁, 𝐁', 𝐂, φ are defined without orientation. ✓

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
