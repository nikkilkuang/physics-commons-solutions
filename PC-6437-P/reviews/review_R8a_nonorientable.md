> **Header note (added for the submission).** It is a report of a reviewing subagent of the follow-up run: the same model as the author, with a fresh context and a brief written by the run, so it is not independent. It reviewed Section 4 of Part A (exteriors that are not orientable) and Lemma NT′ (Part B, Section 8). The run applied its repairs afterwards; the texts in `solution/` are the later ones. The input copies and scratch folders that it names (`reviews/input_*`, `reviews/scratch_*`) are not included; its session, with the brief, is in `trace/subagents/` (see `reviews/README.md`). Changes: container paths only (`EDITS.md`).

---

# Review R8a: non-orientable exteriors (theoremP.md, Section 4) and Lemma NT' (lemmaNT.md, Section 8)

Time stamp: Fri Jan  1 14:00:20 UTC 2027
Files read: theoremP.md, lemmaNT.md, dong_song_2302.07414.tex (Sections 2.2 and 3), issue5950_proof.md (Lemmas 4.3-4.6). No other review was read.
Input hashes (sha256, first 12 digits): theoremP ff45e2d3754e, lemmaNT 67ee440856d6, dong_song 6b3407484469, issue5950 48c84cf84900.

## Overall verdict

I tried to break Section 4 and Lemma NT' and did not succeed. **No FATAL and no MAJOR finding. 4 MINOR findings, each repaired by one or two sentences.** The extension of Theorem P to non-orientable M under (U) is proved by the text, relative to the cited standard results listed at the end.

| item | verdict |
|---|---|
| Q1 negation in Lemma 2' | proved by this text |
| Q2 minimiser, truncation, connectedness | proved by this text (MINOR 1, 2: one line each) |
| Q3 Lemma NT on both sides | proved by this text |
| Q4 Step 2 for the second copy | proved by this text |
| Q5 Steps 3-5, symmetry | proved by this text (complement case written out below) |
| Q6 Conclusion, contradiction to (U) | proved by this text (MINOR 4: reading of (U)) |
| Q7 final proof, [DS] with two ends, constants | proved by this text |
| Lemma NT' Step 1 | proved by this text |
| Lemma NT' Step 2 | proved by this text (MINOR 3) |

## Findings

**FATAL:** none. **MAJOR:** none.

**MINOR 1** (theoremP.md, Section 4, Step 1, line 203: "by Lemma 1(c) and the divergence argument of Step 1 in Section 2"). The argument in Section 2 (line 83) is for *bounded* sets. Here sets may be unbounded in E_2. On {rho_0<|x|<R} the divergence theorem gives |Omega cap {|x|=rho_0}| <= |dOmega cap {rho_0<|x|<R}| + |Omega cap {|x|=R}|; the last term has the wrong sign and is not mentioned. *Repair:* vol(Omega cap E_2) < infinity, so by the coarea formula |Omega cap {|x|=R_k}| -> 0 for some R_k -> infinity. Same for the complement.

**MINOR 2** (theoremP.md, Section 4, Steps 3-5, line 209: "As in Section 2, Omega_i -> Omega"). In Section 2 this is L^1 convergence in a fixed compact set. Here Omega_i can contain the whole end E_2, so convergence is only in L^1_loc, and it has to be said why the limit is in the class and no perimeter is lost. *Repair:* after Step 1, Omega_i cap {|x|>rho_0} is empty in E_1 and is empty or everything in E_2; take a subsequence with a fixed alternative; all S_i lie in the compact set {|x|<=rho_0}.

**MINOR 3** (lemmaNT.md, Section 8, Step 2, line 336: "By the curvature estimates for stable surfaces these cycles converge"). Interior estimates in int Omega only give |A| <= C/dist(.,dOmega), and the g_n-least cycles do approach dOmega (e.g. when a minimal S_j belongs to the g-least cycle). Also, after the first cut the manifold is no longer a domain in N, although Step 2 is applied to it again. *Repair:* say that g_n is extended smoothly to an open manifold containing the (cut) manifold, obtained with collars (N itself near dOmega and near T_j); the cycles are closed surfaces, minimal and stable there, so the estimate holds up to dOmega. State the cutting step for abstract compact manifolds with boundary. (Cancellation of sheets in the limit is harmless: the limit current stays in the class, is g-least by lower semicontinuity, and is supported on those limit surfaces that keep a non-zero multiplicity.)

**MINOR 4** (theoremP.md, line 9 (U) and line 211, Conclusion). If a component of S^(j) is invariant under the deck transformation, pi_o maps it 2:1 onto an embedded minimal RP^2 in M. Example of the topology: M = ((RP^2 x S^1) # R^3) minus a ball, where the enclosing surface found by the minimisation can be two two-sided RP^2. The contradiction to (U) then needs that "immersed minimal sphere" means "minimal immersion S^2 -> M, not necessarily injective off a small set". This is the usual meaning and (U) as stated contains it, so there is no gap. *Repair:* add these words to (U).

Cosmetic: lemmaNT.md Section 9 describes only Lemma NT; for NT' "S connected" becomes "S_1 connected", and H >= 0 is used on all components.

## Part A. Lemma NT' (lemmaNT.md, Section 8)

Checked line by line; the estimates of Sections 1-7 that Step 1 re-uses were re-derived by hand (not only the new bullets).

**Step 1 (b_1 = 0; several components; Neumann on S').**
- Lemma 1: needs only that {w=1} is connected (S_1 or dB_1), not that S is connected. A component P' of {w>=t} without points of {w=1} has zero energy also with Neumann parts. Mayer-Vietoris with b_1(Omega)=0 as before. Correct.
- Lemma 2: for P_1 with outer normal v, kappa = II(tau,tau) = H_{P_1} - II(nu,nu), and the boundary term of (1.2) is int_{P_1} w d_v(phi). Dropping it needs exactly H_{P_1} >= 0. Independent numerical test (flat ball with H=2/R>0 as P_1, two excised balls; scratch_R8a/check_lemma2_neumann.py): with the H_{P_1} terms kept, (1.1) and (1.2) become identities and hold to ~6 digits in three geometries; without them they are inequalities in the direction used.
- Lemma 4: u <= 1 = h on dD even where dD touches S'; flux through S' is 0, so C(rho)^2 <= |S_1| int_{S_1} v^2, and only |S_1| enters (2.4). Hadamard by Green's formula, no term on S'. (1.1) gives 4pi + (2/(1-rho))C(rho) < 14. Correct.
- Lemma 6: X_u is tangent to S', so S' is invariant; curves from Sigma_0 end on S_1. Correct.
- Lemmas 7, 8: (1.1) for w_i with P_1 = S needs H >= 0 on ALL components (given). (5.5) uses d_v w_i = 0 at the end point on S_1 (given). Correct.
- Section 6: at a point of Sigma_{t_0} cap S' the vectors grad u, grad w_1, grad w_2 lie in the plane T S', so grad^T w_1 || grad^T w_2; this contradicts d^4|grad^T w_1 ^ grad^T w_2|^2 >= (9/100)a_0^4 on closure(U). So closure(U) stays away from S'. Correct.
- Constants: none depends on k, on the area of S', or on H. epsilon_0 is unchanged.

**Step 2 (b_1 > 0).**
- Class: H_1(dOmega;Z)=0 (spheres), so H_2(Omega) -> H_2(Omega,dOmega) = H^1(Omega) =/= 0 is onto. Correct.
- Strictly mean convex approximation: H_{g_n} = H + 4/n on dOmega (checked symbolically). A g_n-least cycle therefore lies in int Omega. Correct.
- Limit g_n -> g: M_g(lim T_n) <= liminf M_{g_n}(T_n) <= lim M_{g_n}(T') = M_g(T') for every T' in the class, so the limit is g-least. Correct (see MINOR 3 for one omitted word on the curvature estimate at dOmega).
- Maximum principle: for the graph at inward distance f over S_j, the equation is Lap f + b.Df + cf = -H_{S_j} (checked symbolically). Since f >= 0 vanishes at a point and the right side is <= 0, f = 0 by the strong maximum principle for non-negative supersolutions (the sign of c is irrelevant). So T = S_j and H_{S_j} = 0. The sign in the text is right; a component with H_{S_j} not identically 0 is never touched.
- T_1: not null-homologous rel dOmega, so it is not a boundary component, lies in int Omega, is non-separating, is stable as part of a least cycle, and is a sphere by (H4). Correct.
- Cutting: T_1^{+-} have H = 0; int(Omega cut) is contained in int Omega, so (H4), second alternative, is inherited; b_1 drops by 1. Correct.
- Covering: free-group gluing is a tree, b_1(K_n)=0, all boundary components of K_n have H >= 0, D~ lies in the interior of K_n relative to pi^{-1}(Omega), all other lifts of S_1 are Neumann components. Step 1 applies to K_n; the limit has energy <= 1/4. Correct.

Verdict: **proved by this text.**

## Part B. theoremP.md, Section 4: the seven questions

**Q1. Negation in Lemma 2'.** The lemma says: ex. eps_1, for all (M,g),x_0, ex. j, ex. delta_i -> 0, for all i, for all Z: |dZ| >= eps_1^2 r^2. For a fixed eps_1 the negation is: for j=1 AND j=2, for every sequence delta_i -> 0 there is i and a bad Z. This is equivalent to "for each j there is a bad Z for all small delta" (otherwise the exceptional deltas accumulate at 0 and form a good sequence). That is what the text uses. The sequences for j=1 and j=2 may differ; the Conclusion only uses the two limit surfaces for the fixed metric g. Verdict: **proved by this text.**

**Q2. Minimiser, truncation, connectedness.** Relative isoperimetric inequality in {|x|>rho_0} of E_2: Omega or its complement has finite volume there (finite perimeter). Flux argument with div n > 0: removing / adding this region does not increase the perimeter (one limit is not mentioned, MINOR 1). After this reduction all boundaries lie in a compact set and the class is closed in L^1_loc, so a minimiser exists; it minimises in the full class, so it is free, smooth and inside {|x|<=rho_0}. Non-activity of the obstacle: the competitor Omega_i u D_t is in the class. Connectedness: removing a component of Omega_i without the ball keeps the class (also if it contains the end E_2); adding a component of the complement without the end E_1 keeps the class (also if it contains E_2 or the other copy of the body). Both remove a non-empty part of S_i. Verdict: **proved by this text.**

**Q3. Lemma NT for both sides.** N^ orientable; Omega_i^1, Omega_i^2 compact, connected, R >= 0. Every component of S_i bounds both sides (H=0). Coordinate spheres occur with the normal to infinity = outer normal of the truncated domain, H > 0 (this is why Lemma NT' with H >= 0 is needed; an only-minimal version would not suffice). A connected stable orientable closed minimal surface of g^_i in N^ is a sphere or a torus with R=0; R > 0 off the lifts of K_delta inside {|x|<=2rho_0}; a torus would lie in one lift of K_delta, where F|_T is harmonic, hence constant. So (H4), second alternative, holds. Flat balls: D(sigma) in B^^{a_i} with s < dist. |S_i| < eps_1^2 r^2 <= 16 eps_1^2 s^2 <= eps_0^2 s^2. Verdict: **proved by this text.**

**Q4. Step 2 for the second copy.** Start: if q in S_i cap D_{r/4}(x^_l), then B_{r/4}(q) lies in the flat ball D_{r/2}(x^_l) and |S_i| >= pi r^2/16, excluded by eps_1^2 < pi/16. So the closed ball D_{r/4}(x^_l) lies on one side of S_i; the side need not be known, because Lemma NT(a) is available on both sides. At the first contact the closed ball is still in the closed side, its interior misses S_i, radius s in [r/4, r), and NT(a) for each touched component gives a contradiction. Side for l != j: constant along a subsequence. Verdict: **proved by this text.**

**Q5. Steps 3-5, the copy B^ := B^_l (l != j) in the complement.** Written out; G^c := N^ \ G.
 1. p in S cap dB^. Take U small with U cap D_{r/2}(x^_j) = empty. Every local modification of Omega in U is in the class, so Omega^c minimises the g-bar-perimeter in U without any constraint.
 2. For G containing B^ cap U the perimeter is carried by {t>=0}, where g-bar = g^+. So Omega^c minimises P^+ among these G, and for arbitrary G: P^+(Omega^c) <= P^+(G u B^) <= P^+(G) + P^+(B^) - P^+(G cap B^) <= P^+(G) + Lambda vol(B^\G), with B^\G contained in Omega^c Delta G. So Omega^c is a Lambda-minimiser for the smooth metric g^+; S is C^{1,alpha} near p, tangent to dB^ at p, Omega^c = {t < w(y)}, w >= 0, w(p)=0, dw(p)=0.
 3. First variation: test functions of both signs are allowed (step 1). On {w=0} grad w = 0 and a_t^- = a_t^+ = H sqrt(det gamma_0). So w solves the minimal surface equation of g. Here only "t<0 is the body" is used, not which side is called Omega.
 4. c = Phi(p,r), s_i = r-a_i, D_i = D_{s_i}(c) lies in {dist >= a_i} of B^, hence in Omega_i^2, interior disjoint from S_i (Step 2).
 5. The t-line through y starts on dD_{(1-rho)s_i}(c) at height -(rho r + (1-rho)a_i) - O(|y-p|^2), inside Omega_i^2. At height w(y)+C rho r it is at distance >= rho r from S on the Omega-side, hence in Omega_i (two-sided density bounds). So it has a first point z_y in S_i; length <= A(rho r+|y-p|^2) once a_i <= rho r.
 6. NT(b) for (N^, Omega_i^2, D_i, S_{i,1}), |S_{i,1}| < eps_1^2 r^2 <= eps_0^2 s_i^2: pigeonhole over at most C_3 sheets and Cauchy-Schwarz give r/4 >= (c/(A C_3)) int dA/(rho r+|y-p|^2) -> infinity. Contradiction.
 7. So S lies in int M^, S_i -> S smoothly with multiplicity one, components are spheres; B^_j (closed) is in int Omega, the end E_1 is in the complement, so S separates them.
 The only asymmetries (obstacle ball, conditions at the ends) are away from dB^. Verdict: **proved by this text.**

**Q6. Conclusion.** S^(1), S^(2) are compact in int M^; pi_o is a local isometry, so pi_o composed with the inclusions is an immersion of finitely many spheres, minimal for g. The lift of c that runs to E_1 exists (the deck transformation swaps the ends) and starts on dB^_1 or dB^_2; it crosses S^(1) or S^(2). S^(1) and S^(2) may intersect each other and their deck images; (U) as stated (immersed, finite unions) covers this. One reading of (U) is used: MINOR 4. Verdict: **proved by this text.**

**Q7. Final proof on the double cover.**
 - [DS]: Section 2.2 of the source defines "asymptotically flat" as smooth, orientable, connected, complete, with FINITELY MANY ends, R integrable; the exterior region M_ext is attached to EACH end; Prop. "regular subregion" is stated "for a given end". The proof lives on M_ext only, which is R^3 minus finitely many balls and has exactly one end: compactness of {F >= t}, t>0; S_t cap dM_ext = empty (there the Gram matrix has rank <= 2, so F >= 1); isoperimetric and capacity arguments in R^3; injectivity near infinity. The other end never enters. (N^, g^_delta) satisfies the definition. C is universal. So the claim in Section 4 is right.
 - m_delta > 0 by rigidity (N^ has two ends).
 - W = N^ \ E is not compact (it contains the end E_2), but W cap E_1 is bounded, and |dW| = |dE|. Compactness of W was used in Section 3 only to put Z = W u D_s into the class of Lemma 2; Lemma 2' has the matching class.
 - (3.3) is needed for ONE point x_0 only, the same for p and q; Lemma 2' gives j and delta_i for this x_0. All balls of the chains lie in B^_j; p, q are lifted to the same copy; N_r, C_0, r are unchanged. (3.1) bounds the integral over all of N^_ext, so restriction to B^_j is harmless.
 - Orientability: in Section 1 nowhere (collar of dB is two-sided; the equation for xi, Hopf lemma, R-formula are orientation free). In Section 3 only through [DS]. In Lemma 3, 3.4, 3.5 only |det du| occurs.
 - Constants: eps_1 := min of sqrt(c_4), < sqrt(pi)/4, eps_0/4; eps_2, C_4, C_5, eps_* as before. Absolute.
 Verdict: **proved by this text.**

## Checks made, and what was not checked

- scratch_R8a/check_lemma2_neumann.py: (1.1), (1.2) with a Neumann component of positive mean curvature, three geometries, agreement ~1e-6 relative.
- scratch_R8a/check_signs.py: sign of -H_{S_j} in the graph equation; H_{g_n} = H + 4/n.
- By hand: Lemmas 1-9 and Section 7 of lemmaNT.md as far as Step 1 of NT' re-uses them (exponents, constants 1/16, 112, 60, 9/100, 171/200 etc.); Lemma 1, Lemma 2, Sections 3.1-3.5 of theoremP.md as far as Section 4 re-uses them. No discrepancy found.
- Not checked, taken as cited: mass inequality of Bray-Kazaras-Khuri-Stern and existence/topology of the exterior region (quoted in [DS] for each end of a manifold with finitely many ends; I had no access to the original papers), rigidity of the positive mass theorem, Schoen-Yau / Fischer-Colbrie-Schoen, Allard, curvature estimates, White's maximum principle.
