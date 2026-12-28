# Review 8: Proposition 6 and Lemma 4 (section 3.7), and the repairs R1-R8 in 3.6

Started Sun Dec 27 11:19 UTC 2026, written Sun Dec 27 11:33:04 UTC 2026 (`date -u`). Reviewer: AI agent, working alone, no network. Scripts: /workspace/reviews/work9/.

**Version reviewed.** solution.md, sha256 c6815835... (work9/solution_snapshot.md). The file was edited while I worked (1e94fc64..., solution_snapshot_B.md). The two versions differ only in Section 4 (R3: third branch; labels R8, R14, R15). Sections 1, 3.6 and 3.7 are the same in both.

## Verdict

**I found no gap in the proof of Lemma 4 or in the proof of Proposition 6.** Both statements are correct as formulated.
**The paragraph after Proposition 6 claims more than the proposition gives** and must be changed (P1). It drops the hypothesis on the distances and turns a statement about limits into "there is no smooth core". Section 3 below gives a repair: a version of the proposition without the hypothesis on the distances.
The repairs R1-R8 are written in correctly.

| Item | Verdict |
|---|---|
| (3.15) for general (g,u); T <= 0 | correct |
| Lemma 4: scaling (3.16), eps_i <= 4/Lambda_i^2, bound of Rm on the ball of radius 2 | correct |
| Lemma 4: pull-back, order of the elliptic estimates, Ric -> 0, contradiction | correct (a shorter ending exists, P3) |
| Lemma 4: C_0 universal | correct |
| Prop. 6: mu_i -> mu, normalisation | correct; one reason missing (P2) |
| Prop. 6: lower bound of u_i, choice of K, curvature bound | correct |
| Prop. 6: volume, injectivity radius, C^{1,alpha} limit, identification of the limit, tangent cone | correct |
| Prop. 6: hypotheses | sufficient; not all are needed (section 2) |
| Application to R3 | correct for every number k of wedges if K is not an integer; the reason is not in the text (P4) |
| Paragraph after Prop. 6 | **overclaims**, repair in P1 |
| Counterexample | none found; Lemma 4 excludes the suggested one |
| R1-R8 of review 6 | all written in correctly |

## 1. Lemma 4

**(3.15).** Derived by hand from Bochner's formula: with A = |du|^2 both sides equal 2|Hess u|^2 - 2A/u^2 + 2A^2/u^2 + lambda/2 - lambda^2u^2/2.
Independent test (jet315mod.py): raw Christoffel symbols and Ricci tensor of a general 3-metric in general coordinates, no symmetry, no Bochner formula; (E_2) at the point and mu = 1 with its first derivatives imposed on random jets. 215 points in exact arithmetic modulo 2^61-1, about a fifth of them with lambda = 0, i.e. (3.9): all residuals 0. A deliberately altered right-hand side fails at all 215.

**T <= 0.** The manifold is closed, so T has a maximum. If it were positive, then Delta T <= 0 there, but the right side is >= 2(T+T^2)/u^2 > 0. Correct. For constant u: lambda u^2 = 1, T = -3/4, and both sides of (3.15) vanish.

**Blow-up.** I recomputed every relation in (3.16). |Rm| of the rescaled metric at y is <= r_i^2 Lambda_i^2/u_i(y)^2 = w_i(y)^{-2}, and |w_i - 1| <= 2/Lambda_i on the ball of radius 2.
 - *Pull-back:* |sec| <= 2 gives conjugate radius >= pi/sqrt(2) > 2. The estimates are local on the pulled-back ball; they need only the injectivity radius of the pulled-back metric near 0, which the curvature bound controls. No injectivity radius of the manifold enters.
 - *Order of the estimates:* (a) bounded curvature gives harmonic coordinates with a C^{1,alpha} bound; (b) Delta w_i -> 0 and w_i -> 1 in C^0 give convergence in W^{2,p}, hence in C^{1,alpha}; (c) then the right side for Delta w_i tends to 0 in C^alpha, and Schauder gives C^{2,alpha}, with coefficients known only in C^{1,alpha}; (d) Hess w_i = d^2w_i - Gamma dw_i -> 0 in C^alpha. Each step uses only what is available at that moment.
 - *C_0* depends on nothing: lambda enters only through eps_i <= 4/Lambda_i^2, the manifold not at all. Constant u is included and gives |Rm|u^2 = sqrt(3).

**Numerical test** (lemma4_num.py). On the homogeneous solution and Boehm's solutions at the five depths of R3, mu = 1: sup |Rm|u^2 = 1.732, 2.336, 2.201, 2.212, 2.211, 2.211 and sup(|du|^2 + lambda u^2/4) <= 0.368.

## 2. Proof of Proposition 6

 - *Lower bound of u_i.* K can be a finite set: cover S^3 by g_0-balls of radius r/4 with centres off O. Then d_{g_0}(x,y') <= r + r/4 + o(1) < 2r, d_{g_i}(y,y') <= r/4 + o(1), u_i(y) >= 2c - r/2 >= 3c/2. "i large" does not depend on y, because the distances converge uniformly.
 - *Injectivity radius.* The small g_0-ball of the text, inside B_{g_0}(x, r/2), lies in B_{g_i}(x, 0.6r) for large i, so it also gives the volume bound for balls about points near x. The Cheeger-Gromov-Taylor estimate is local.
 - *Identification.* For balls of radius at most a quarter of the controlled one, d_{g_i} is realised inside the controlled ball. The identity of S^3 is an eps_i-isometry from d_{g_i} to d_{g_0}, so the C^{1,alpha} limit is isometric to the d_{g_0}-ball with x at the centre. The tangent cone of a continuous Riemannian metric is R^3. R x C(theta) differs from R^3, for example in the volume of the unit ball about the vertex, by the factor theta/(2 pi).
 - *Use of the hypotheses.* Of "embedded circle" only this is used: O is closed and nowhere dense, and its complement is connected (one constant mu, finite distances). Of the continuity of u_0 only a positive lower bound near x. lambda_0 > 0 is not used in the proof. mu > 0 follows from lambda_0 > 0 if a sequence exists, since Lemma 4 gives lambda_0u_0^2 <= 4 mu. Nothing is missing.
 - *Independent confirmation, from memory, not looked up:* g_i + u_i^2 dOmega^2 (mu_i = 1) are Einstein metrics on S^3 x S^2, not collapsed. Their limit would have the tangent cone R^3 x C(theta), a singularity of codimension 2, which the codimension 4 theorem of Cheeger and Naber excludes. If the authors claim novelty for Proposition 6, they should mention this.
 - *Not vacuous:* u_0 constant and g_0 = dr^2 + sin^2 r dpsi^2 + cos^2 r dtheta^2 with psi of period theta_0 != 2 pi satisfies all hypotheses exactly.

**Counterexamples.** A smooth family whose curvature concentrates at the circle violates |Rm| <= C_0/u^2 as soon as u is bounded below there. Concentration is possible only where u_i -> 0, and this is excluded by the hypothesis u_0 > 0 on O. I found no other candidate.

**Application to R3.** Let (r,chi) be polar coordinates at the centre of D, chi with period 2 pi/K per wedge. wedge.py expands the conformal factor and u in r^{(j+2i)K+2n}cos(jK chi), so near O the metric is e^{2 omega}(dr^2 + r^2 dchi^2) + N^2dtheta^2 with omega, N, u continuous up to r = 0 and N > 0. For k wedges chi has period 2 pi k/K, and rescaling gives the tangent cone R x C(2 pi k/K). Checked on the three stored states K = 1.69, 1.81, 2.05 (r3_at_O.py): the conformal factor, N and u converge to positive limits at O.

## 3. Required change

**P1 (Section 1, paragraph after Proposition 6).** "... they are not limits of smooth ones, so there is no smooth core that could replace a small neighbourhood of the circle" goes beyond the proposition in two ways.
 1. *The hypothesis on the distances is dropped.* A core could shorten the circle or have a diameter that does not tend to 0. Then (g_i,u_i) -> (g_0,u_0) in C^2 away from O, but d_{g_i} does not converge to d_{g_0}, and Proposition 6 as stated says nothing.
 2. *A statement on limits is read as a statement on one fixed neighbourhood.* The proposition excludes sequences. It gives no size for the neighbourhood and no lower bound for the distance to a smooth solution. This matters for the states with K close to 1 in R3: on the third branch |K-1| < 10^-3.

*Repair of 1 for K < 2 (one line).* The bounds of Lemma 4 are pointwise, so they pass to every C^2 limit on compact subsets of S^3\O, without any hypothesis on distances:

    |du_0|^2 + lambda_0 u_0^2/4 <= mu ,    |Rm_{g_0}| <= C_0 mu/u_0^2    on S^3\O.

If u_0 - u_0(O) has the leading term c r^K cos(K chi) with c != 0, the first bound fails for K < 1 and the second for 1 < K < 2. Seen numerically: from |zeta| = 3e-1 to 3e-5, u|Hess u|/mu at O grows from 0.28 to 1.31 for K = 1.69 and from 0.32 to 0.75 for K = 1.81; it stays near 0.34 for K = 2.05. For one state with two unequal tips (second branch, K = 1.0094, depths -3.35, -2.35) the leading coefficient is c = -0.0072 at a residual of 8.5e-5 (r3_unequal_at_O.py). This one-line argument does not cover the states with 2 < K <= 2.067.

*Repair of 1 in general.* **Proposition 6'.** Let O, g_0, u_0, lambda_0 > 0 be as in Proposition 6, and let O have zero 2-dimensional Hausdorff measure for d_{g_0} (true in R3, where O has finite length). Then there are no smooth solutions (g_i,u_i) with lambda_i > 0 on closed 3-manifolds M_i, and embeddings into M_i of open sets exhausting S^3\O, such that the pulled-back (g_i,u_i) converge to (g_0,u_0) in C^2 on compact subsets of S^3\O.

*Proof.* Normalise mu = mu_i = 1 as before; u_0 >= 3c on B(x,2r), r <= c, balls without index are for d_{g_0}.
 (a) Take y_0 not in O with d_{g_0}(x,y_0) < r/16. For large i, u_i(y_0) >= 2c, so u_i >= c and |Rm_{g_i}| <= C_0/c^2 on B_{g_i}(y_0,r); this uses only |du_i| <= 1. A fixed small g_0-ball about y_0 bounds the volume below. So a subsequence of the balls B_{g_i}(y_0,r/3) converges in C^{1,alpha} to a ball in a C^{1,alpha} Riemannian manifold (X,g_X), by diffeomorphisms F_i onto open sets.
 (b) Let V be the set of z in S^3\O with d_{g_0}(z,y_0) < r/4. On compact subsets of V the maps F_i^{-1} are defined for large i and subconverge to a map J: V -> X that is open and locally isometric. J is injective: if J(p) = J(q), p != q, then d_{g_i}(p,q) -> 0, but every curve from p to q leaves a fixed compact g_0-ball about p in S^3\O, so its g_i-length is bounded below. J preserves lengths, so it is locally 1-Lipschitz for d_{g_0} and extends to the closed ball W = B(x,r/8) in S^3.
 (c) E = J(O \cap W) is compact with zero 2-dimensional Hausdorff measure. E does not meet J(V): if J(o) = J(z), z in V, then points of V near o have images in J(neighbourhood of z), against injectivity. In a 3-manifold two points off E can be joined off E by curves whose length is as close to their distance as we like.
 (d) Let P = J(x), rho < r/100, z_1 in V close to x, q in B_X(P,rho)\E, and let gamma be a curve off E from J(z_1) to q of length < 3 rho. Its lift by J^{-1} from z_1 has the same length, so it stays in W. It cannot stop: where it stopped, it would converge to some z* in W with J(z*) not in E, so z* is not in O and J is a local homeomorphism there. So q lies in J(V). The same argument for two points shows that J^{-1} does not increase distances; J does not either. Hence J^{-1} extends to an isometry of a ball about P onto a d_{g_0}-ball about x, and the tangent cone at x is R^3. Contradiction. QED

*Repair of 2 (wording, needed in any case).* Proposed text, with Proposition 6' or with "in the sense of the proposition" added after "limits of smooth ones":

> If they are genuine solutions, they are not limits of smooth ones. So a construction that replaces smaller and smaller neighbourhoods of the circle by smooth cores, with errors that tend to 0 away from the circle, is impossible. This gives no bound for how close a smooth solution can be to a given one of them, in particular when K is close to an integer.

## 4. Recommended changes (the proof is right without them)

 - **P2.** "mu_i -> mu by the convergence away from O" needs lambda_i -> lambda_0. Add: "the trace of (E_2) gives lambda_i -> lambda_0, so mu_i -> mu".
 - **P3.** Shorter end of Lemma 4: in dimension 3, |Rm|^2 = 4|Ric|^2 - R^2 <= 4|Ric|^2. So Ric -> 0 at the centre already contradicts |Rm| = 1. The C^{2,alpha} bound for the metric and the C^2 limit are not needed.
 - **P4.** Say why R3 satisfies the hypotheses: one sentence with the form of g near O above and the angle 2 pi k/K for k wedges.
 - **P5.** The proof gives more than is stated. It works for any closed nowhere dense set O with connected complement, and it shows that (S^3,d_{g_0}) is a C^{1,alpha} Riemannian manifold near every point of O where u_0 has a positive lower bound. So, under the same convergence, singular points of a limit occur only where u_0 has no positive lower bound.

## 5. Repairs R1-R8 of review 6

| | Verdict |
|---|---|
| R1 | correct. "if the result is not LCF" and "small at every scale" are in, and both auxiliary facts are stated. With conical points the integral of Delta(u^2/2) is still 0, because the flux through small spheres is O(t^3). |
| R2 | correct. Determinant recomputed (pole.py): (k-1)(k+1)(k+2)^2. It is nonzero for k = 0 and k >= 2 (k = 0 gives a_2 = b_1 = 0). For k = 1 the two equations coincide and mu = 6b(0)^2 b_2/b(0) = 1 fixes b_2. |
| R3 | correct. For A = 0 the value is -(2-lambda u^2)(1-lambda u^2), positive exactly for 1 < lambda u^2 < 2. The restriction to nonconstant u is in. I did not recompute the formula itself (review 6 did). |
| R4 | correct (3.5, last parenthesis of part 4: "by nontrivial rotations") |
| R5, R6 | correct |
| R7 | correct: T in Step 1, heading of Section 3. (3.9) is (3.15) with lambda = 0. |
| R8 | correct: vacuous for complete pieces by Theorem 5 and with conical points by Proposition 4 |

3.6, Step 1: T -> -2/3 at the ends, so a positive supremum is attained; correct.

## 6. Not followed, not checked

 - There is no step of 3.7 that I could not follow.
 - The quoted theorems (harmonic coordinates under a curvature bound, Cheeger-Gromov-Taylor, C^{1,alpha} compactness, Cheeger-Naber) were used from memory, by the authors and by me. No source was opened.
 - Proposition 6' is my own argument. Nobody has reviewed it.
 - That the R3 states are genuine solutions; c != 0 for the other states with two unequal tips (I tested one of them, and three states with one tip per wedge), and the size of the error of c; the rest of Section 4, including the third branch added during the review.
 - Theorem 5 beyond the places named above, Theorems 1-3, Proposition 4, and the claims of novelty.
