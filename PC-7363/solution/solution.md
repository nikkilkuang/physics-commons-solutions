# PC-007363: maximizing the complexity does not maximize the clustering threshold (p-state models and a family of bounded functions)

Problem statement: Physics Commons PC-7363, https://openrsi.foundation/openrsi-physics/#commons/p/PC-7363 (`task.md` in these materials). Everything below refers to the zero-temperature continuous coloring problem on sparse Erdos-Renyi graphs in the rotationally invariant cavity description, theta = pi/10 unless stated otherwise.

## 0. Result

**Question.** Edges are weighted by an angular function f (symmetric, nonnegative, zero for angular distances below theta, fixed integral, discontinuous transition). alpha_d(f) is the clustering threshold and Sigma_d(f) the complexity at the threshold, on the clustered side.
Does a weight that maximizes Sigma_d(f) also maximize alpha_d(f)?

**Answer: no** (numerical; what is proved and what is numerical is stated below and in Sec. 8). The weights with the largest complexity have low thresholds, and the weights with the largest thresholds have a small complexity. This holds for the maximizers of explicit families (item 1), for a family of bounded functions on the circle, on grids of 800, 1600 and 3200 states and, by extrapolation, in the limit p -> infinity (item 2), and for all weights on five grids of p = 200, 400, 800, 1600 and 3200 states (item 3). It includes the p = 200 clock model, for which the source papers quote their optimum. For the class of *all* bounded functions of a continuous angle nothing is established: there Sigma_d is probably unbounded (Sec. 6.2, a conjecture), so that a maximizer of Sigma_d would not exist.

1. *Explicit families, p = 200* (the clock discretization used by the source papers). In the contact family (flat weight, its two contact bins at angular distance exactly theta multiplied by A) alpha_d is maximal at A = 2.52(3) and Sigma_d at A = 4.62(8). At A = 2.5 (f_1) and A = 4.6 (f_2):

       alpha_d(f_1) = 38.51(2)  >  alpha_d(f_2) = 32.63(2) ,        Sigma_d(f_1) = .198(2)  <  Sigma_d(f_2) = .449(2) .

   In a four-parameter family the fitted alpha_d-maximizer has alpha_d = 39.02(2), Sigma_d = .093(10), and the fitted Sigma_d-maximizer has Sigma_d = .449(34), alpha_d = 32.7(1.2). Weights simulated at these two points have (alpha_d, Sigma_d) = (39.01(2), .091(2)) and (32.64(2), .451(2)). A search over the whole parameter box of this family, with 615 of its members simulated, finds no value that is larger by more than about .1 in alpha_d or .01 in Sigma_d (Sec. 5.3).
2. *Bounded functions on the circle.* The weights of item 1 have a finite share of edges exactly at contact and no limit p -> infinity at fixed share (Sec. 6). *Bounded* functions on the circle do have a limit. In a four-parameter family (F) of such functions let g_1 and g_2 be the maximizers of alpha_d and of Sigma_d within its parameter box at p = 800 that were found with response surfaces. A search over the whole parameter box of (F), with 540 of its members simulated, finds no value that is larger by more than about .1 in alpha_d or .01 in Sigma_d; the largest Sigma_d found, .4245(9), is .004 above that of g_2, and the same weight stays .003 to .004 above it at p = 1600 and 3200. Twenty weights, g_1, g_2 and the candidates of this search, were run directly at p = 800 and 1600; they keep their order in alpha_d within the errors (Sec. 6.1). The values of g_1 and g_2, taken as two fixed functions and refined at p = 400, 800, 1600, 3200, converge to

       alpha_d(g_1) = 37.59(3)  >  alpha_d(g_2) = 31.76(3) ,        Sigma_d(g_1) = .048(3)  <  Sigma_d(g_2) = .424(3) .

   The maximizers on the finer grids need not be exactly g_1 and g_2. But the upper bound of Sec. 3, maximized numerically over the whole family, shows that every member of (F) with alpha_d >= 37.5 has Sigma_d <= .35 on the grids p = 800, 1600 and 3200, below Sigma_d(g_2) = .42 (Sec. 6.1). So on these grids no maximizer of Sigma_d in (F), within its parameter box, is a maximizer of alpha_d. The bound can be written without log p, and the maxima on which it rests hardly change from p = 800 to 3200; it then gives Sigma_d <= .37 for p -> infinity, so the same holds for the functions on the circle, with the same standing as the extrapolated values above.
   (The family has a parameter box, and g_1 lies on its boundary; a wider family may contain still larger thresholds.)

3. *All weights on a grid of p states.* Here nothing is assumed about the shape of f: all p/2-d+1 values are free and may vanish. By the theorem of Sec. 3 every weight satisfies Sigma_d(f) <= B_l(alpha_d(f);f), l = 0, 1, 2, ...: B_0 is an explicit functional without fixed point, and B_l is the same functional after l further iterations of the cavity recursion (it decreases with l to the complexity).
   We maximized B_0, and the deeper bounds B_3 (p >= 400) or B_1 to B_5 (p = 200), over the weights numerically and compare the result with one explicit weight on the same grid,
   the *diluted* flat weight h: constant on the allowed distances except for a random 15 % (p = 200) or 20 % (p >= 400) of them, where f = 0. The zeros are not essential: with f raised to .001 of its other values there, so that every allowed distance has a positive weight, the result is almost the same (last two rows).

   | p | 200 | 400 | 800 | 1600 | 3200 |
   |---|---|---|---|---|---|
   | every weight with alpha_d >= 37.5 has Sigma_d <= (from B_0) | 0.55 | 0.72 | 0.96 | 1.25 | 1.56 |
   | the same with deeper bounds | 0.35 | 0.41 | 0.50 | 0.71 | 0.96 |
   | the explicit weight h has Sigma_d = | 0.700(5) | 0.892(5) | 1.147(5) | 1.406(5) | 1.622(5) |
   | and alpha_d(h) = | 16.67(2) | 15.32(2) | 16.63(2) | 17.94(2) | 19.38(2) |
   | h with f > 0 at all allowed distances: Sigma_d = | 0.685(5) | 0.873(5) | 1.123(5) | 1.381(5) | 1.596(5) |
   | and alpha_d = | 16.80(2) | 15.47(2) | 16.79(2) | 18.12(2) | 19.58(2) |

   Weights with alpha_d > 37.5 exist on every grid (f_1 at p = 200, g_1 at p >= 400). **So a weight that maximizes Sigma_d, or comes close to the maximum, has alpha_d < 37.5 and is not a maximizer of alpha_d.**
   For p = 200 the bounds are sharper: every weight with alpha_d >= 38.9 has Sigma_d <= .425 (l = 0) or .24 (deeper bounds), and every maximizer of Sigma_d has alpha_d < 34.5, lower than the threshold 34.63(2) of the flat weight (every weight with alpha_d >= 34.5 has Sigma_d <= .54).
4. *Other angles.* The same at theta = 2 pi/16 and 2 pi/30 (p = 160 and 300, d = 10), both for the maximizers of the contact family and for all weights (Sec. 7).

The published "optimized" weight (alpha_d = 37.71) maximizes neither quantity. It maximizes Sigma at *fixed* alpha, and at such a point the gradients of Sigma_d and alpha_d are antiparallel (Sec. 3, (C)).

*Status.* Partial result, for two reasons: nothing is established for the class of all bounded functions of a continuous angle, and the statement for all weights on a grid (item 3) rests on maxima of the bounds that were found by numerical search, not certified. Fresh-context reviews during the run by AI agents of the same model (Claude Opus 5.6; not independent) exist of item 1, without the search over the whole parameter box, and of the bound B_0 at p = 200, with own code (reviews/review_M2.md [not included]); of the theory, the logic and the text (reviews/review_final_T.md), whose author also recomputed the complexity of h on all five grids and some values of B_3 with own code; and of the corrections made after the second one, by derivation and by re-analysis of the stored data, without new simulations (reviews/review_corrections.md, and two checks of the changes after that, reviews/review_last_changes.md and review_final_text.md). The searches over the two parameter boxes, the runs of the other candidates at p = 800, 1600 and 3200 and the planted runs (6.1) were checked last, in three steps: their stored data were analysed again with own code, without new runs (reviews/review_box_search.md, review_finer_grid.md, review_last_runs.md). The corrections asked for are included here (reviews/response_final.md [not included], response_corrections.md, response_last_changes.md, response_final_text.md, response_box_search.md, response_finer_grid.md, response_last_runs.md). The numerics are only partly reviewed: nobody else has repeated (a) the search for the maxima of the bounds over all weights, on which item 3 rests, except for B_0 at p = 200 and three densities (first review), (b) the threshold runs of g_1 and g_2 (item 2), those of the other candidates at p = 800, 1600 and 3200 and the planted runs (6.1), (c) the runs of item 4, (d) the folds of h for p >= 400 (item 3; the second reviewer computed its complexity at one density per grid, which is enough for the comparison), (e) runs and scripts made after the second review, among them the runs of the searches over the parameter boxes (list in Sec. 8). A planned numerical review of these points during the run did not complete. (Note added in the preparation of this submission: after the run, our deep review (a fresh-context AI agent, Claude Opus 5.5) recomputed with separately written code the folds of f_1 and f_2 at p = 200 and of g_1 and g_2 at p = 400, the maxima of B_0 at p = 200, the values of the stored best weights of B_0 at p = 400 to 3200 and their local stationarity at p = 400 to 1600, and it re-ran the pipeline of Sec. 10 from a clean copy; it did not repeat the searches for the maxima of B_3 at p >= 400, the runs at the other angles, or the folds at p >= 800; see the README of these materials.)

*What is proved and what is numerical.* The theorem and the inequalities derived from it are proved. The maxima of the bounds over the weights, the thresholds and the complexities are numerical. The errors of thresholds and complexities are given with the values. The bounds contain two standard errors and, for the deeper bounds, an allowance for the incomplete search (.01 for p < 400, .05 for p >= 400, Sec. 6.2); Sec. 8 lists what each conclusion rests on.

*Contents.* 1 Model, definitions, admissible class. 2 Exact identities. 3 The upper bound for every weight: theorem, proof, consequences (3) to (6'). 4 Numerical method, error control, table of checks. 5 Results at p = 200: explicit families (5.1 to 5.3), all weights (5.4), gradients (5.5). 6 Finer grids: bounded functions (6.1), all weights (6.2). 7 Other angles. 8 What is proved, what is numerical, what is open. 9 Relation to the sources. 10 Reproduction. *Short path:* for two explicit weights Secs. 1, 4 and 5.1 (one command, quick_check.py); for the maximizers of explicit families the tables of 5.2, 5.3 and 6.1; for all weights the theorem in Sec. 3, then 5.4 and 6.2. The other parts are checks and details.

![trade-off](tradeoff.png)

*Figure 1. Left: threshold and complexity at p = 200. Gray: members of the four-parameter family, those counted in Sec. 5.3 and those of two earlier scans (surf_a, surf2_a), without the ones with alpha_KS < 1.05 alpha_d: 658 members, 27 of them, from the earlier scans, outside the box. The blue curves are the largest values found for the bounds B_3 and B_0 over all weights; by the theorem no weight lies above the true maxima of these bounds. Right: all weights on grids of p states. Blue: largest Sigma_d allowed for a weight with alpha_d >= 37.5, with two standard errors and the allowance of Sec. 6.2 added. The deeper bounds are B_1 to B_5 for p = 200 and B_3 for p >= 400. Orange: Sigma_d of one explicit diluted weight, with its alpha_d.*

## 1. Model, definitions, admissible class

**Model** (arXiv:2109.13645, Sec. 2). N angles x_i in [0,2pi) on an Erdos-Renyi graph with M = alpha N edges (mean degree 2 alpha); the edge (ij) forbids
|x_i - x_j - omega_ij| < theta (circular distance). The omega_ij are quenched random shifts; at the level of the rotationally invariant cavity equations they are
equivalent to having no shifts and discarding the crystalline states. Every configuration that satisfies all constraints has weight prod_{(ij)} f(x_i - x_j - omega_ij).

**Admissible class** (task.md). f is symmetric, nonnegative, zero for |x| < theta, has a fixed integral (here int f dx/2pi = 1), and the clustering transition of the
f-measure is discontinuous. theta = pi/10 unless stated otherwise. This definition permits zeros of f at allowed distances. In 2109.13645 the bias is a soft term H_1 = O(1) that only reweights the acceptable configurations, so there f > 0 at every allowed distance.
The bounds of Sec. 3 are derived and maximized for the larger class and hold for the smaller one as well; the weights to which they are compared are given in both versions, with zeros and strictly positive (Secs. 5.4, 6.2). The weights f_1 and g_1, which show that thresholds above 37.5 exist, are strictly positive at all allowed distances anyway (smallest values 1.09 and .66, with mean 1 over the circle).

**Clock discretization** (as in 2109.13645). p states x = 2 pi a/p, n = 1/p, sum_a n f_a = 1, f_a = f_{-a}, f_a = 0 for |a| < d, with theta = 2 pi d/p, i.e. d = p/20.
p = 200 (d = 10) is the "supporting model" in which 2109.13645 and 2303.14879 quote alpha_d = 34.63(2) and 37.71(1).

**Cavity recursion at m = 1** (tree reconstruction; eq. (Reconstruction_BP_II) of 2109.13645). Let P be the law of the message nu (a probability vector on the p states)
conditioned on the planted value 0 of its variable:

    nu(a) = (1/Z) n prod_{k=1}^{D} H_k(a - b_k),   H_k(a) = sum_b f_{b-a} nu_k(b),
    Z = sum_a n prod_k H_k(a - b_k),   D ~ Poisson(2 alpha),  b_k ~ n f,  nu_k ~ P,  all independent.                      (R)

Write nu ~ F(P). The start nu = delta_0 ("planted start") corresponds to revealing all variables at distance t from the root of a Poisson tree; information about the
root decreases with t, so (R) started from delta_0 converges to the most informative fixed point P*(alpha,f) of F. The uninformative fixed point is nu = n (uniform).

* **alpha_d(f)** = inf{alpha : P*(alpha,f) is not the uninformative fixed point}. This is where the measure breaks into exponentially many dominant (m=1) clusters.
* e(P) = E log Z_ij,  Z_ij = sum_{r,s} nu_1(r) f_{s-r+b} nu_2(s),  b ~ n f,  nu_1, nu_2 ~ P independent.
* Bethe functional Phi(P) = E log Z - alpha E log Z_ij, zero at the uninformative fixed point with this normalization (the constant of 2109.13645 cancels in the difference below).
* **Complexity** (logarithm of the number of dominant clusters per vertex): Sigma(alpha;f) = Phi(uninformative) - Phi(P*) = alpha e(P*) - E log Z.
* **Sigma_d(f)** = lim_{alpha -> alpha_d(f)+} Sigma(alpha;f), i.e. at the transition, on the clustered side.

The uninformative fixed point is locally stable for alpha < alpha_KS(f) = 1/(2 max_{k>=1} lambda_k^2), lambda_k = sum_a n f_a cos(2 pi k a/p). The transition is
discontinuous if alpha_d(f) < alpha_KS(f), with a finite jump of the overlap q = E |sum_a nu(a) exp(2 pi i a/p)|^2. This is what we check for every weight.

## 2. Exact identities

Let G_a[P_1,P_2] = E log sum_{r,s} nu_1(r) f_{s-r+a} nu_2(s) with nu_1 ~ P_1, nu_2 ~ P_2, and G_a = G_a[P*,P*]. G_a = G_{-a} and e = sum_a n f_a G_a.
Derivatives with respect to f are taken along symmetric df with sum_a df_a = 0; formulas "modulo a constant" may be shifted by an a-independent term.

**Bayes symmetry.** (R) maps laws of posteriors to laws of posteriors: under the planted law, the data (b_k, nu_k)_k have density Z with respect to a reference measure rho that
does not depend on f (b_k uniform, nu_k from the unconditioned law of messages), and the planted value is distributed as nu given the data. Hence E g = int drho Z g for every
shift-invariant function g of the data, and int drho Z = 1. The same holds for an edge with Z_ij in place of Z.

**(I1) dSigma/dalpha = -e at fixed f.** For D ~ Poisson(c), (d/dc) E log Z = E log(Z_{D+1}/Z_D) = E log sum_c nu'(c) H(c-b) with nu' ~ F(P), which is e at a fixed point.
With c = 2 alpha the explicit derivative of alpha e - E log Z is e - 2e = -e. The implicit derivative, through P*, vanishes because Phi is stationary at fixed points: for a variation dP,
dE log Z = 2 alpha int dP(nu) E_{nu' ~ F(P)} log sum nu' H_nu, and d(alpha e) = 2 alpha int dP(nu) E_{nu' ~ P} log sum nu' H_nu; they are equal at P = F(P).

**(I2) dSigma/df_a = -(alpha/p) G_a at fixed alpha, modulo a constant.** By stationarity only the explicit dependence on f counts. For an edge, e = int drho Z_ij log Z_ij, so
de = int drho dZ_ij log Z_ij + d(int drho Z_ij) = sum_a n df_a G_a. For a vertex of degree D, E log Z = int drho Z log Z and dE log Z = int drho dZ log Z; dZ is a sum over the D edges, and
edge k contributes E[log Z] with the law n f of b_k replaced by n df. Writing Z = Z_(k) sum_c nu^(k)(c) H_k(c-b_k), where the cavity normalization Z_(k) does not depend on b_k
and drops out because sum df = 0, each edge gives sum_a n df_a G_a[F_{D-1}(P),P]. The Poisson average gives 2 alpha sum_a n df_a G_a at the fixed point. Together:
(alpha - 2 alpha) sum_a n df_a G_a. This is eq. (Gradient_Complexity) of 2109.13645. (Checked by exact enumeration, code/check_identity.py.)

**(I3) The curve of fixed points.** At fixed f the informative fixed points form a curve: an upper branch (stable under (R)) and a lower, unstable branch that meet at alpha_d.
By (I1), dSigma = -e dalpha along the whole curve. Parametrize it by e: alpha = alpha(e;f), and alpha_d(f) = min_e alpha(e;f).

**(I4) Gradient of the threshold.** Let S(e;f) be Sigma along the curve. Then d_e S = -e d_e alpha, and d_f S|_e = -(alpha/p) G_a - e d_f alpha|_e. Equating the mixed derivatives
d_f d_e S = d_e d_f S gives, at every point of the curve,

    d alpha/d f_a |_e = -(1/p) d(alpha G_a)/de .                                                                         (G1)

At the minimum d_e alpha = 0, so with ' = derivative along the curve at the fold,

    d alpha_d/d f_a = -(alpha_d/p) G'_a/e' ,        d Sigma_d/d f_a = -(alpha_d/p) G_a - e_d  d alpha_d/d f_a .              (G2)

**(I5) Area rule.** If the lower branch ends at the uninformative fixed point (e -> 0, at alpha_KS), integration by parts of dSigma = -e dalpha gives

    Sigma_d(f) = int_0^{e_d} [alpha(e;f) - alpha_d(f)] de .                                                              (A)

alpha_d is the *minimum* of the curve alpha(e;f); Sigma_d is the *area* between the unstable branch and that minimum. Nothing forces the two to be maximal together.

## 3. What a common maximizer would have to satisfy, and a bound for the whole class

**(N) Necessary condition.** Suppose f* maximizes both alpha_d and Sigma_d. Assume also that the minimum of alpha along the curve of fixed points is unique and non-degenerate at f*, so that (G2) applies, and that alpha_d(f*) < alpha_KS(f*), so that every direction inside the class is admissible. For such a direction delta, the derivatives of alpha_d and Sigma_d along delta are <= 0, and by (G2)
(alpha_d/p) sum_a delta_a G_a = -D_delta Sigma_d - e_d D_delta alpha_d >= 0. So f* minimizes the linear functional sum_a f_a G_a over the class: G_a = e_d on the support of f* and
G_a >= e_d elsewhere in |a| >= d. In words: f* must also be a stationary point of Sigma(alpha;.) at *fixed* alpha = alpha_d(f*). Conversely, at a maximizer of Sigma_d that lies in the interior
of the class, d alpha_d/d f_a = -(alpha_d/(p e_d)) (G_a - e_d) on the support, so alpha_d is stationary there only if G_a is constant. ((N) explains the mechanism; it is not used for the answer.)

**(C) Maximization of the complexity at fixed alpha.** The procedure of 2109.13645 ascends Sigma(alpha;.) at fixed alpha = alpha_d + 0.5 and updates alpha_d until it is stationary. To
leading order in the offset its end point has G_a = e_d on the support, and (G2) becomes

    d Sigma_d/d f_a = - e_d  d alpha_d/d f_a        (modulo a constant, on the support):                                    (C)

the gradients of Sigma_d and alpha_d are *antiparallel*. Unless both vanish, the end point maximizes neither: to first order every gain in one is paid for by a loss in the other, at the
rate dSigma_d/dalpha_d = -e_d. (For the published weight, with its finite offset, the measured gradients are antiparallel, at the rate .073 instead of e_d = .054; Sec. 5.5.)

**(T) Upper bound of the complexity after finitely many iterations.** For laws P_1, P_2 of messages let L(P_1,P_2) = E log Z_ij with nu_1 ~ P_1, nu_2 ~ P_2 (symmetric and bilinear), let E log Z[P] be the vertex term of (R) with incoming
messages drawn from P, and

    B(P) = alpha L(P,P) - E log Z[P] ,        so that  Sigma(alpha;f) = B(P*).

Let P_0 = delta_0 (planted start), P_{l+1} = F(P_l), and B_l(alpha;f) = B(P_l).

> **Theorem.** For every weight f >= 0 (symmetric, normalized) and every alpha > 0:   B_0 >= B_1 >= B_2 >= ... , and B_l(alpha;f) -> Sigma(alpha;f). In particular Sigma(alpha;f) <= B_l(alpha;f) for every l.

*Proof.* (a) *Laws of messages as experiments.* All laws that occur are laws of posteriors nu = P(x = . | Y) of a uniform variable x given an observation Y, seen from the true value of x. Write P >= P' if Y' can be generated from Y by a random map that does not use x
(P' is a degradation of P). Then: delta_0 >= P for every P (Y = x); if P >= P' then F(P) >= F(P') (degrade the observation behind every incoming message); hence P_0 >= P_1 implies P_l >= P_{l+1} for all l. If P >= P', the mixture P^s = (1-s)P + sP' (observation of type P or P', with
the type known) satisfies P >= P^s >= P'.

(b) *L is a mutual information.* Let x_1 be uniform, x_1 - x_2 ~ n f, and let Y_1, Y_2 be observations of x_1 and x_2 with posterior laws P_1, P_2. Since P(x_1,x_2) = n^2 f(x_1-x_2),
P(Y_1,Y_2)/(P(Y_1)P(Y_2)) = sum f(x_1-x_2) nu_1(x_1) nu_2(x_2) = Z_ij, so L(P_1,P_2) = I(Y_1;Y_2).

(c) *Second differences of L are nonnegative.* Let Q >= Q' and P >= P', with observations Y_1 -> Y_1' of x_1 and Y_2 -> Y_2' of x_2. Because Y_1' - Y_1 - Y_2 - Y_2' is a Markov chain, the chain rule gives
I(Y_1;Y_2) - I(Y_1';Y_2) = I(Y_1;Y_2|Y_1') and I(Y_1;Y_2') - I(Y_1';Y_2') = I(Y_1;Y_2'|Y_1'), and therefore

    L(Q,P) - L(Q,P') - L(Q',P) + L(Q',P') = I(Y_1;Y_2 | Y_1',Y_2') >= 0 .                                                 (1)

(d) *Derivative of B along a mixture.* With incoming messages from P^s the vertex has independent Poisson(2 alpha(1-s)) neighbours of type P and Poisson(2 alpha s) of type P'. The derivative of an expectation with respect to the intensity of a Poisson process is the mean effect of one more
point, and one more message multiplies Z by sum_c nu'(c) H(c-b) with nu' ~ F(P^s). So d/ds E log Z[P^s] = 2 alpha [L(F(P^s),P') - L(F(P^s),P)], while d/ds alpha L(P^s,P^s) = 2 alpha [L(P^s,P') - L(P^s,P)]. Together

    d/ds B(P^s) = -2 alpha [ L(P^s,P) - L(P^s,P') - L(F(P^s),P) + L(F(P^s),P') ] .                                      (2)

(e) *Monotonicity.* Take P = P_l and P' = P_{l+1}. By (a), P_l >= P^s >= P_{l+1}, hence F(P^s) <= F(P_l) = P_{l+1} <= P^s. So (1) applies with Q = P^s, Q' = F(P^s): the bracket in (2) is >= 0, and B(P_{l+1}) <= B(P_l).

(f) *Limit.* The observations of the neighbours of x are independent given x, so E log Z[P] = 2 alpha L(delta_0,P) - I(x; all observations), that is

    B(P) = log p - E H(nu') - alpha [ 2 L(delta_0,P) - L(P,P) ] ,        nu' ~ F(P) ,    H = Shannon entropy .                (2')

All terms are averages of bounded continuous functions of the messages: H is one, and L(P_1,P_2) = int drho Z log Z for an edge (averages over the data have the form int drho Z g, Sec. 2), where Z log Z is bounded and continuous also at Z = 0. Let Pbar_l be the law of the posterior nu in fixed coordinates, i.e. for a uniform true value x that is not used as origin (equivalently: the average of P_l over the p shifts of the origin); by Bayes, P_l(dnu) = p nu(0) Pbar_l(dnu). The laws decrease in the order of (a), so by Jensen E g(nu), nu ~ Pbar_l, does not increase with l for any convex g. Differences of convex functions are dense in the continuous functions on the simplex; therefore Pbar_l converges weakly, and so does P_l, because nu(0) is bounded and continuous.
By the same continuity of F the limit is a fixed point of F (for a given degree D the integrands Z g are bounded and continuous, and the sum over D is dominated by E (max f)^D < infinity). This is P*, because every fixed point P satisfies P = F^l(P) <= F^l(delta_0) = P_l for all l.
Hence B(P_l) -> B(P*). QED

*The explicit case l = 0.* For P_0 = delta_0 the observations are the exact positions of the neighbours, and L(delta_0,delta_0) = D(f) := sum_a n f_a log f_a (relative entropy of nf with respect to the uniform law). With mu(a) prop. to prod_{k=1}^D f(a - b_k), b_k ~ nf, D ~ Poisson(2 alpha), (2') becomes

    Sigma(alpha;f) <= B_0(alpha;f) = log p - alpha D(f) - E H(mu) .                                                        (3)

(In words: the entropy inside a cluster, log p - alpha D(f) - Sigma, is at least the entropy of a vertex whose neighbours are all fixed.) B_0 involves no fixed point; it is evaluated in a few lines of code.

*A lower bound.* (1) with Q = P = delta_0 and Q' = P' = P* gives 2 L(delta_0,P*) - L(P*,P*) <= L(delta_0,delta_0) = D(f). With (2') at the fixed point,

    Sigma(alpha;f) >= log p - alpha D(f) - E H(nu) ,        nu ~ P*(alpha,f) .                                            (3')

(3) and (3') enclose the complexity between two expressions of the same form. A weight has a large complexity when a vertex is almost frozen inside a cluster (E H(nu) small) although alpha D(f) is still well below log p.

*Dependence on the density.* For alpha < alpha',

    Sigma(alpha;f) <= Sigma(alpha';f) + (alpha'-alpha) e(alpha';f) <= Sigma(alpha';f) + (alpha'-alpha) D(f) ,        D(f) <= (log p - Sigma(alpha;f))/alpha .                (4)

*Proof.* Write F_a and B_a for F and B at density a, and P' = P*(alpha';f), e(alpha';f) = L(P',P'). Fewer neighbours give less information, so F_a(P') <= F_{alpha'}(P') = P' for a <= alpha'. (i) At fixed P', as in (d), d/da B_a(P') = L(P',P') - 2 L(F_a(P'),P').
By (c), L does not increase if one argument is degraded, so this derivative is >= -L(P',P'), and B_alpha(P') <= B_{alpha'}(P') + (alpha'-alpha) L(P',P') = Sigma(alpha';f) + (alpha'-alpha) e(alpha';f). (ii) Because F_alpha(P') <= P', steps (a)-(e) also apply to the iteration of F_alpha started from P': B_alpha
decreases along it. Its iterates lie between P*(alpha;f) and F_alpha^l(delta_0), hence converge to P*(alpha;f), and Sigma(alpha;f) = B_alpha(P*(alpha;f)) <= B_alpha(P'). The other two inequalities are L(P',P') <= L(delta_0,delta_0) = D(f) and (3). QED
*The value at the threshold.* For each l, P_l is continuous and nondecreasing in alpha (in the order of (a)). Its decreasing limit P*(alpha;f) is therefore continuous from the right in alpha: the limit alpha -> alpha_d(f)+ that defines Sigma_d(f) exists, and Sigma_d(f) = Sigma(alpha_d(f);f).

(1), (2), (2'), (3), the derivatives with respect to alpha used here and in (6) and their signs were checked by exact enumeration on small models (code/check_bound.py).

**(B) Bound for the whole class.** Let M(alpha) = sup_f Sigma(alpha;f) and M_l(alpha) = sup_f B_l(alpha;f), where f runs over *all* symmetric nonnegative normalized weights that vanish for |x| < theta, admissible or not. Since Sigma_d(f) = Sigma(alpha_d(f);f),

    Sigma_d(f) <= M(alpha_d(f)) <= ... <= M_1(alpha_d(f)) <= M_0(alpha_d(f)) .                                            (B)

Consequence: let h be an admissible weight and a a density with

    Sigma_d(h)  >  sup { inf_l M_l(alpha) : alpha >= a }                                                                   (5)

(a different l may be used at every alpha) and suppose that some admissible weight f_1 has alpha_d(f_1) >= a. Then every weight f with alpha_d(f) >= a has Sigma_d(f) < Sigma_d(h). So every maximizer of Sigma_d has alpha_d < a <= alpha_d(f_1) and does not maximize alpha_d; and if the inequality (5) holds with a margin, the same is true for every weight that comes within this margin of the largest complexity.

*A few values of alpha suffice.*

(i) *l = 0.* The start delta_0 does not depend on alpha, so as in (d) d/dalpha E log Z[delta_0] = 2 L(P_1(alpha),delta_0). This increases with alpha, because more neighbours give more information. Hence E log Z[delta_0] is convex and B_0(alpha;f) = alpha D(f) - E log Z[delta_0] is concave in alpha. It vanishes at alpha = 0,
so B_0(alpha;f)/alpha does not increase with alpha, and

    Sigma_d(f) <= (alpha_d(f)/a) M_0(a)        for every weight with alpha_d(f) >= a .                                     (6)

(ii) *l >= 1.* If alpha_d(f) lies in [a,a'], then (4), applied at alpha = alpha_d(f), gives Sigma_d(f) <= M_l(a') + (a'-a)(log p - Sigma_d(f))/a, that is

    Sigma_d(f) <= [ M_l(a') + r log p ]/(1+r) ,       r = (a'-a)/a ,        for every weight with alpha_d(f) in [a,a'] .             (6')

(iii) *The range of alpha is finite.* Below its threshold a weight has 0 = Sigma(alpha;f) <= B_l(alpha;f). B_l(alpha;f) is continuous in alpha, so B_l(alpha;f) >= 0 also at alpha = alpha_d(f). So if M_l(a) < 0 for some l, then *no* weight has alpha_d(f) >= a. (For l -> infinity the same argument gives Sigma_d(f) = lim B_l(alpha_d(f);f) >= 0 for every weight: the clusters that appear at alpha_d are never subdominant.)

(iv) *Subsets.* (4), (6), (6') and (iii) hold for each weight separately. So they remain true if M_l is replaced by the maximum of B_l over any set of weights and the statement is restricted to the members of this set. For a set on which D(f) is bounded, (4) gives directly Sigma_d(f) <= M_l(a') + (a'-a) max D for alpha_d(f) in [a,a'], without log p. This is used for the family (F) in Sec. 6.1.

So the comparison of two max-min problems is replaced by maximizations of an explicit functional at a few *fixed* values of alpha. Fixed-point computations enter only through alpha_d(f_1) and Sigma_d(h), two numbers for two explicit weights.

## 4. Numerical method and error control

**Population dynamics** (code/pd.c, driver code/pdlib.py). U messages of length p; one iteration replaces all of them by (R) with Poisson(2 alpha) degrees (stratified sampling of the degree).
e is measured as sum_a n f_a G_a, with G_a averaged over pairs of independent messages (all shifts a at once), and Sigma = alpha e - E log Z_i.

**Locating the threshold.** alpha_d is the lowest point of the curve of fixed points (I3). We hold the overlap q at a prescribed value Q by adapting alpha at every iteration (proportional-integral control,
code/qrun.py). This traces alpha(Q) through the fold, on both branches, without critical slowing down: alpha_d = min_Q alpha(Q), Sigma_d = Sigma at the minimizing Q_d. alpha(Q), Sigma(Q), e(Q) are fitted by cubics in Q over
the measured window (six overlaps, three seeds). The quoted statistical error is the larger of the propagated point errors and the delete-one-seed jackknife. For the ten weights of table 5.1 a quartic, a parabola or a cubic without the outer overlaps moves alpha_d by at most .014 and Sigma_d by at most .001 (.0026 for the three diluted weights). In all tables of Secs. 5 to 7 (103 weights and grids with six overlaps and three seeds) a quartic, or a cubic without the outer overlaps, moves alpha_d by at most .026 and Sigma_d by at most .0023 (.0074 for the diluted weights); a parabola, which is too stiff for these windows, by at most .036 and .0022 (.0063). (All these numbers: fitdeg.py.)

**Window bias.** For cache efficiency the messages of one vertex are drawn from a window of W population members. Drawing them *with* replacement repeats members inside one vertex and biases the result by +12/W in alpha_d and
-.6/W to -.9/W in Sigma_d (measured for W = 32,...,8192; a scan in U at fixed W does not reveal it). The production kernel draws *distinct* members; W = 128, 256, 512 and 2048 then agree within errors (runs/wtest.jsonl, runs/wtest3.jsonl). Runs that
only locate maximizers (response surfaces at p = 200, first ascents) were made before this correction, with W = 512, i.e. with a uniform offset of about +.02 in alpha_d (in the search of 5.3 over the whole box these older designs are used together with newer ones without this offset); all values in tables 5.1, 5.2, 5.4 and in Secs. 6 and 7 use the corrected kernel.

**Total numerical error** at p = 200: +-.02 in alpha_d and +-.002 in Sigma_d. For the diluted weights h of Secs. 5.4 and 6.2, and for h with small positive values instead of the zeros, it is +-.02 and +-.005 on all grids (spread between fits of degree 2, 3 and 4 included). For two other diluted weights of 6.2 this spread is larger in Sigma_d, up to .0073 for the step function and .0063 for the weight with a contact peak; their error is +-.01. (The comparison with all weights in 6.2 uses h and its strictly positive version, not these two.)

**The bounds B_l.** B_0 needs only independent Poisson counts of neighbours per bin and one Fourier transform per sample (code/bound0.py). For l >= 1 we use (blib.py, bl.c)

    B_l = log p - E H(nu_{l+1}) - alpha (2 I1_l - L_l),     I1_l = L(delta_0,P_l) = E n sum_r H(r) log H(r),    L_l = L(P_l,P_l) = E n sum_r Z(r) log Z(r),   Z(r) = sum_{a,a'} f(a-a'+r) nu(a) nu'(a'),

which is (2') with the average over the relative position of the two ends carried out exactly (Bayes symmetry of Sec. 2), and has a small variance (error .001 with 5 x 10^5 messages). Three separate codes agree (table below).
Maximization over f: multiplicative (mirror) ascent on all values f_d,...,f_{p/2} (bound0.py for l = 0, ubmax.py for l >= 1). For l = 0 the gradient is exact, p dB_0/df_a = alpha (log f_a - 2 E log sum_x mu(x) f(x-a) - 1). For l >= 1 the direction of the first ascents (ubmax.py) contains only the explicit f-dependence at fixed P_l; the missing part, through P_l, vanishes for l -> infinity.
So their end points lie somewhat below the true maxima. This gap was measured in two ways. (a) Newton steps in 9 to 12 smooth directions that resolve the contact peak, with derivatives from differences with common random numbers (localmax.py): at p = 200 and l = 3 the predicted gain is .0013 at alpha = 37.7 and .0010 at alpha = 39.0 (measured .300(1) -> .303(1) and .210(1) -> .212(1)); so the end points lie about .001-.003 below the nearest maximum (runs/localmax_200a.log, localmax_200b.log). On the finer grids the gap is larger, up to .032 (table in Sec. 6.2).
(b) Ascents over all occupied bins with the full derivative (ubfull.py): they raise the values at p = 200 by at most .002 (l = 3 at alpha = 37.7, 40, 43, l = 5 at alpha = 39, 42), and on the finer grids, where they were made after the Newton steps, by at most .009 (Sec. 6.2).

*The full derivative.* All terms of B_l are informations on trees: E H(nu_{l+1}) is the entropy of the root given the leaves at depth l+1. For an edge (x,y) let T_x and T_y be the leaves l generations below its two ends; then I1_l = I(x;T_y) and L_l = I(T_x;T_y). Change f to f (1+phi) with sum_a n f_a phi_a = 0. To first order the law of a tree then gets the factor 1 + sum_e phi(b_e), with the sum over all its edges and b_e their true displacements.
The change of the logarithms themselves averages to zero, because the messages are the exact posteriors. So every derivative is the mean of sum_e phi(b_e) times the log-likelihood ratio, and of this ratio only the terms that depend on b_e count.
In I1_l and L_l the end x takes the place of the root and y that of its child v_1. For an edge from the k-th vertex v_k below the root to its child (k >= 1) each of the probabilities in these ratios depends on b_e = b only through a factor sum_a U(a) H(a-b), where H is drawn from P_{l-k} and U is the posterior at v_k given everything except the branch below the edge. On average there are (2 alpha)^(k+1) such edges in E H(nu_{l+1}), and the weights of I1_l and L_l give the same number.
The factors with fixed root (from E H and I1_l) cancel, and so do those without information from above (from I1_l and L_l). What remains is the factor of L_l, in which the message of the root is drawn from P_l, minus the one of E H(nu_{l+1}), in which it is drawn from P_{l+1}:

    p dB_l/df_b = alpha { G_b[P_l,P_l] - 2 G_b[P_{l+1},P_l] + 2 sum_{k=1..l} (2 alpha)^k E[ log sum_a U_k(a) H(a-b) - log sum_a U'_k(a) H(a-b) ] } + const ,

with G_b[.,.] of Sec. 2 and with U_k and U'_k for the root message from P_l and from P_{l+1}. The first two terms are the explicit part (edges at the root). The k-th term of the sum is a linear response of the population. fullgrad.py computes it with two coupled populations on the same trees: every incoming message of v_k is replaced with probability eps by one from the perturbed population of v_{k-1}, the difference is divided by eps^k, and the value at eps = 0 is extrapolated from eps = .5 and .25. The responses grow with eps nearly exponentially, because a replaced message carries less information and leaves the vertex less well determined: for k = 1, 2, 3 like exp(.2 eps), exp(.8 eps), exp(2.1 eps) along the first implicit part (p = 1600, alpha = 40, eps = .25, .35, .5, .7; fullgrad_eps.py, full_eps_1600.log). Their amplitude is therefore extrapolated geometrically, and only the rest linearly (function combine). (The first version of the code extrapolated linearly, which gives only about half of the term k = 3. This was noticed in test (ii) below, and the ascents were repeated, see 6.2.)
Exact test of the formula (check_fullgrad.py): p = 5 states, every vertex has 0, 1 or 2 children, one weight and the only direction that exists for p = 5, all laws enumerated without sampling. In its version for a general degree law (stated in the script) the formula agrees with finite differences of B_l to nine decimals: .022298798 for l = 1 (explicit part alone .0072) and .001810400 for l = 2 (explicit part .0003, with the term k = 1 .0011). The last reviewer derived the formula again and tested it with own exact calculations (reviews/review_final_text.md): other degree laws for p = 5, 6, 7, l = 1, 2 and every direction, and the Poisson law order by order in 2 alpha for p = 4, 5, 6, l = 1, 2, 3; the agreement is 1e-15.
Tests of the population code (alpha = 40, l = 3, weights before the second stage of 6.2). (i) In 56 random directions (independent random signs on all occupied bins except those next to contact; rough3.py, full_dirs_P.log), with finite differences extrapolated to step zero from two steps: at p = 800 the correlation between formula and measurement is .85, where the noise of the measurement allows at most .86, and the slope of measured against predicted values is .91 (correlation with the explicit part alone: -.15); at p = 1600 they are .58 (at most .59) and .80 (.20). (With a single step of .05 this test fails on the finer grids, correlation .38 at p = 1600 and -.12 at p = 3200, because there the term of third order in the step is larger than the derivative, see 6.2.) (ii) Along the parts of the derivative themselves, normalized to sum_a n f_a v_a^2 = 1, with the direction v taken from other samples than the prediction (ubfull.py test, full_test_P.log; finite differences with steps .02 and .04, extrapolated to zero):

| direction | p = 800: predicted, measured | p = 1600: predicted, measured | p = 3200: predicted, measured |
|---|---|---|---|
| explicit part | -.30(7), -.27(2) | -.07(8), -.09(3) | -.20(13), -.17(4) |
| term k = 1 | .45(7), .44(2) | .32(8), .33(2) | .36(13), .40(4) |
| term k = 2 | .44(7), .44(2) | .30(8), .33(2) | .34(13), .33(4) |
| term k = 3 | .40(7), .40(2) | .24(8), .27(3) | .31(10), .27(4) |
| sum | .59(6), .58(2) | .59(4), .58(3) | .50(6), .60(3) |

(iii) In small models with p = 20 states, where all terms matter (fullgrad_small.py, full_small.log): for alpha = 12, l = 3 and a random weight and direction the explicit part is -.124, the sums up to k = 1, 2, 3 are -.099, -.082, -.073(4), and finite differences give -.070(2).
A multiplicative ascent cannot refill an empty bin and does not find patterns of empty bins by itself. Weights with such patterns are therefore searched separately (maskscan.py): k random pairs of bins are emptied and the others optimized, for k up to and beyond the best value (tables in 5.4 and 6.2); and "soft" starts, in which k random pairs are multiplied by random factors in (0,.5) and all bins stay free. On the finer grids the patterns were also improved by a directed search (maskevol.py) and by annealing (maskopt.py), and the ascents for l = 3 were started from the best of these weights (6.2).
(An interim version of this text used only starts without empty bins on the finer grids and gave a bound there that is wrong; it was withdrawn, see log.md, 2026-12-31 10:46 UTC.)

**Checks.**
| check | outcome |
|---|---|
| published thresholds (p = 200): flat 34.63(2), f^opt 37.71(1) | 34.628(7), 37.705(7) here |
| published complexity curves (figure of 2109.13645, read off the vector file, code/extract_sigma.py) | flat weight at alpha = 34.8, 35.0, 35.2, 35.4, 36.0: published .082, .070, .058, .055, .020, here .082, .074, .066, .054, .023 (+-.002; the published points scatter by about .005 around a smooth curve). f^opt at 37.8, 38.0, 38.2, 38.6, 39.0: published .283, .266, .259, .237, .201, here .285, .271, .260, .233, .204 (+-.002) |
| independent numpy implementation of (R) (indep.py: float64, i.i.d. Poisson degrees, FFT convolutions, no shared code) at fixed alpha | Means of one to three runs, error: the larger of their scatter and of the errors of the single runs. Sigma at (f_1, alpha = 39.0) .173(3) against .171(1); (f_2, 33.2) .401(4) against .400(1); (flat, 35.2) .059(9) against .066(2); (fa4, 39.3) .073(3) against .077(1); (fS, 31.4) .460(5) against .456(1). Below the thresholds the overlap decays to 0: f_1 at 38.2, f_2 at 32.3, flat at 34.2, fa4 at 38.7, fS at 30.8. Continuum weights at p = 800: Sigma at (g_1, 38.1) .049(9) against .037(2), (g_2, 32.2) .396(11) against .390(2); the overlap decays for g_1 at 37.4 and g_2 at 31.5. Diluted weights: (h_.85, 17.0) .641(4) against .633(1), (h_.75, 11.6) .633(5) against .628(1); h_.85 decays at 16.4. Finer grids and other angles: (h with 20 % emptied, p = 800, 17.0) 1.045(8) against 1.046(2), decay at 16.2; (theta = 2 pi/30, 10 % emptied, 28.0) .855(6) against .851(1). |
| admissibility of the explicit weights (all fold runs behind the tables of Secs. 5 to 7, p = 160 to 3200) | alpha_KS / alpha_d = 1.008 for one member of 5.3, 1.035 to 1.08 for g_1, for fa4 (1.05) and for seven other candidates of 5.3 and 6.1, 1.10 or more for all others, the overlap jumps from 0 to Q_d >= .76, and Sigma_d > 0, i.e. alpha_d lies below the condensation threshold |
| standard method: planted start at fixed alpha (decay2.py, U = 65536) just below and just above each threshold | decays / survives 500 iterations: flat 34.57 / 34.69; f_1 38.46 / 38.57; f_2 32.59 / 32.70; f^opt 37.67 / 37.79; fa4 38.95 / 39.13; fS4 32.58 / 32.74; fS 31.00 / 31.16; diluted weights: h_.75 11.20 / 11.50, h_.85 16.50 / 16.80, h_.90 21.70 / 22.05. Each threshold of table 5.1 lies inside its bracket |
| the same for g_1 and g_2 at p = 800, 1600 and 3200 (U = 65536, 32768, 16384) | table in 6.1; each threshold from a fold lies inside its bracket |
| window size W (runs/wtest.jsonl, wtest3.jsonl) and population size U (runs/uscan2.jsonl), corrected kernel | with distinct members, W = 128, 256, 512, 2048 at overlap .89: alpha = 38.518(3), 38.476(13), 38.492(7), 38.513(13) for f_1 and 32.628(6), 32.631(14), 32.649(5), 32.645(24) for f_2. U = 16384, 65536, 262144 against U = 1048576, mean over eight points (f_1 and f_2, four overlaps each): difference in alpha +.006(3), +.001(2), -.001(4), in Sigma -.0005(9), +.0007(7), +.0006(6). Diluted weights (runs/rough/final_h, final_hU, final_hfine.jsonl; six overlaps, cubic fits): h_.85 at p = 200 with U = 16384, 131072, 524288 and 3 seeds each: alpha_d = 16.676(10), 16.674(2), 16.675(2), Sigma_d = .699(3), .700(1), .699(1); h with 20 % emptied at p = 3200 with U = 16384 (3 seeds) and 65536 (1 seed): alpha_d = 19.378(7), 19.379(17), Sigma_d = 1.622(4), 1.622(6). No dependence on U within the errors |
| B_0, B_1, B_2, B_3 by three codes (bound_check.py) | at the B_0-maximizer for alpha = 39.0: B_0 = .4112(10) (bound0.py), .4097(8) (C kernel), .4112(7) (depth.py, numpy, sampled neighbours); at the l = 3 weight B_3 = .2091(8) (C kernel), .2093(31) (depth.py); on the finer grids at the end points for l = 3, alpha = 37.7 (bcheck_fine.py): B_3 = .288(1), .286(2), .287(2) (C kernel) and .290(2), .289(6), .298(7) (numpy) for p = 400, 800, 1600 |
| theorem and inequalities of Sec. 3 by exact enumeration on small models, p = 3, 4, 5 (check_bound.py) | (1) >= 0 in 400 random cases, and the ingredient of (3') in 400 others; (2) agrees with finite differences to 8 digits; the two forms (2') and (3) of the functional agree to 7 digits; B_0 >= B_1; derivatives with respect to alpha behind (4) and (6) agree with finite differences to 4-5 digits and have the stated signs. Step (f) of the proof with population dynamics for 5-colouring (check_convex.py): averages of a convex function decrease with l under the unconditioned law Pbar_l (from .100 to .008), although they rise and fall under P_l |
| theorem of Sec. 3 on the p = 200 weights: B_l for l = 0,...,40 against Sigma of the fixed point, obtained with a different estimator (bl_conv.py, 6 weights, 5 seeds each) | B_l decreases and levels off at Sigma, differences <= .0014; e.g. fS at alpha = 31.4: B_0,...,B_3 = .533, .474, .461, .458, plateau .4549(2), Sigma = .456(1) |
| memory safety of the kernels: array-bounds traps and guard pages, p = 160,...,3200 (t_bounds.py) | clean |
| review of a first version, own code of the reviewer (reviews/review_M2.md [not included]): bound (3) and its maximum; thresholds by own fold runs; planted decays | max_f B_0(39.0) = .407-.413, same maximizer; alpha_d = 38.46(2), 32.65(2), 37.70(2) for f_1, f_2, f^opt; decay/survival brackets 38.80/39.35 (fa4), 30.88/31.38 (fS) |
| second review (theory, logic, text), own code of the reviewer (reviews/review_final_T.md; the corrections it asked for are included here, see reviews/response_final.md [not included]) | (1) and L = I(Y_1;Y_2) by exact enumeration (4000 random cases, p = 2 to 7), (2), (2'), (3) by exact enumeration for p = 3 to 7, monotonicity, (4) and (6') by population dynamics on six small models: no violation. Sigma of h at (p, alpha) = (200, 17), (400, 15.5), (800, 17), (1600, 18): .630(2), .851(3), 1.051(5), 1.382(6) against .633(1), .846(1), 1.046(2), 1.388(2) here; Sigma(f_1, 39.0) = .173(1) against .171(1). B_3 of the best weights found until then, at alpha = 37.6: .393(7) at p = 800 and .815(12) at p = 3200 against .389(2), .817(2) |
| identities (I2) by exact enumeration, p = 6, degrees 1-3 (check_identity.py) | agreement to 10 digits |
| (G2) against the slopes of table 5.2 in the contact family (gradtest.py; A = 1.5, 2, 2.5, 3, 3.5, 4, 4.5) | dalpha_d/dA from (G2): 3.32(13), 2.06(3), .05(8), -2.94(7), -3.32(4), -3.20(5), -3.01(1); from local cubic fits: 3.37(4), 2.15(5), .05(6), -2.79(6), -3.40(3), -3.24(2), -3.00(2). dSigma_d/dA from (G2): .055(5), .085(1), .135(4), .207(4), .141(3), .067(3), .011(1); from the fits: .048(4), .086(5), .136(6), .199(6), .147(4), .070(3), .010(4) |
| dSigma = -e dalpha along the curves (python3 arearule.py ../runs/surf_a.jsonl ../runs/surf_s.jsonl ../runs/surf2_a.jsonl ../runs/surf2_s.jsonl ../runs/surf3_a.jsonl) | 2430 increments between neighbouring overlaps of 405 weights: slope 0.990(7), offset 0.0002(1) (bootstrap over the weights) |
| lower branch: alpha(q) followed below the fold (fullcurve.py); area rule (A) | two runs per weight, q lowered from .96 to .06 in steps of .03 (runs/fullcurve.jsonl, fullreport.py). alpha is lowest at the fold in all 14 runs. Where the branch is followed without a jump the area agrees with Sigma_d: flat .091, .093 (Sigma_d = .091), f_1 .198, .199 (.198), fa4 .092, .092 (.091), f^opt .287 (.290); the second run of f^opt jumps at q = .3 and gives .266. For f_2, fS4 and fS every run jumps or loses the unstable branch at q = .3 to .55, probably because q measures the first harmonic, while the critical mode at alpha_KS is a higher one there (k = 5, 6, 3); (A) is not tested for them. For fa4 alpha passes a maximum, 46.9 at q = .25, before the branch ends at alpha_KS = 41.0. (A) is not used for the answer |
| Monte Carlo on planted graphs, no cavity equation (mc.c, N = 5000) | at alpha = 34, between the two thresholds, the planted state of f_2 stays at q = .96 for 24000 sweeps, while that of f_1 decays to q = .40 and is still decreasing. At alpha = 35 and 36 the decay of f_1 is slow and not complete after 6000 sweeps (q = .77 and .86-.89; f_2: .97-.98).  At alpha = 33, just above the threshold of f_2 (two graphs, 24000 sweeps), f_2 stays at q = .94 and .93, while f_1 has decayed to q = .18 in both |

## 5. Results at p = 200 (d = 10)

Weights are given up to normalization by their values f_a, |a| >= d. In every row alpha_KS > alpha_d and the overlap jumps from 0 to Q_d = .82-.92: all transitions are discontinuous.

**5.1 Key weights** (U = 131072, 6 overlaps x 3 seeds; statistical errors in parentheses):

| weight | alpha_d | Sigma_d | Q_d | e_d | alpha_KS | S_tot | S_int |
|---|---|---|---|---|---|---|---|
| flat (no bias) | 34.628(7) | 0.0910(7) | 0.823 | 0.0372 | 46.7 | 1.842 | 1.751 |
| f^opt, published | 37.705(7) | 0.2897(7) | 0.914 | 0.0544 | 78.0 | 1.035 | 0.745 |
| f_1 (A = 2.5) | 38.505(9) | 0.1982(7) | 0.894 | 0.0468 | 67.2 | 1.129 | 0.931 |
| f_2 (A = 4.6) | 32.625(7) | 0.4489(9) | 0.892 | 0.0732 | 109.7 | 0.881 | 0.432 |
| fa4: at the fitted alpha_d-maximizer, 4 parameters | 39.010(6) | 0.0909(7) | 0.903 | 0.0453 | 41.0 | 0.981 | 0.890 |
| fS4: at the fitted Sigma_d-maximizer, 4 parameters | 32.637(6) | 0.4514(9) | 0.893 | 0.0730 | 116.0 | 0.893 | 0.441 |
| fS: end of a Sigma_d-ascent, 91 free bins | 31.059(6) | 0.4856(10) | 0.893 | 0.0795 | 112.5 | 0.832 | 0.346 |
| h_.75: diluted, 75% of the distances allowed | 11.339(1) | 0.7065(9) | 0.850 | 0.2600 | 21.3 | 0.842 | 0.135 |
| h_.85: diluted, 85% | 16.674(2) | 0.6999(11) | 0.897 | 0.1827 | 32.7 | 0.832 | 0.132 |
| h_.90: diluted, 90% | 21.851(4) | 0.7002(9) | 0.922 | 0.1425 | 42.4 | 0.828 | 0.128 |

* f_1, f_2: f_a = 1 for |a| > d and f_d = A.
* four-parameter family: f_d = A; f_a = max(0, 1 + B1 exp(-(|a|-d)/2) + B2 exp(-(|a|-d)/6) + C cos(2 pi a/p)) for |a| > d. fa4: (A,B1,B2,C) = (2.53,-.10,-.27,-.017); fS4: (4.53,.70,-.25,.007). These are the fitted maximizers of 5.3; the errors in the table are those of the two simulated weights, not of the position of the maximum.
* fS: 91 free values f_10..f_100, gradient ascent of Sigma_d (runs/fS_full.npy). f^opt: read off the vector figure of 2109.13645 (code/extract_fopt.py; its alpha_KS = 77.98 agrees with the published 77.97).

S_tot = log p - alpha_d D(f) is the total entropy per variable at the threshold and S_int = S_tot - Sigma_d the entropy inside one cluster.

* h_.75, h_.85, h_.90: diluted flat weights. f is constant on a random fraction .75, .85, .90 of the 91 allowed values of |a| and zero on the rest (holed.py). The weights are stored in runs/rough/h*_p200.npy. See 5.4.

Among the seven weights without empty bins the one with the largest complexity, fS, has a threshold 3.6 *below that of the flat weight*, and their order by Sigma_d is almost the reverse of their order by alpha_d (the flat weight excepted). The diluted weights have still larger complexities and much lower thresholds.

*What changes along the trade-off* (an interpretation of the last two columns, not a derivation). Sigma_d is what remains of the total entropy after the internal entropy of a cluster is subtracted. Among the biased weights S_tot varies little (.83 to 1.13), while S_int falls from .93 (f_1) to .35 (fS) and to .12-.14 for the diluted weights.
So a large complexity is reached by making the clusters small: by a strong enhancement of contacts (2.7% of the edges are in contact for f_1, 4.9% for f_2), or by forbidding a part of the distances at random. The same rigidity lets the clusters appear at lower density: alpha_d is largest for a moderate enhancement of contacts and falls below the value of the flat weight for strong constraints.

**5.2 Contact family** (one parameter A = f_d, everything else flat; U = 65536):

| A | alpha_d | Sigma_d | Q_d | alpha_KS |
|---|---|---|---|---|
| 1 | 34.618(17) | 0.0922(10) | 0.821 | 46.7 |
| 1.5 | 36.479(11) | 0.1144(11) | 0.843 | 52.5 |
| 2 | 37.898(14) | 0.1460(15) | 0.866 | 59.2 |
| 2.2 | 38.242(19) | 0.1653(17) | 0.877 | 62.2 |
| 2.35 | 38.415(16) | 0.1808(13) | 0.884 | 64.7 |
| 2.5 | 38.499(15) | 0.1978(13) | 0.890 | 67.2 |
| 2.65 | 38.441(19) | 0.2211(14) | 0.901 | 70.0 |
| 2.8 | 38.224(17) | 0.2473(20) | 0.910 | 72.8 |
| 3 | 37.717(17) | 0.2869(18) | 0.915 | 76.9 |
| 3.5 | 36.125(11) | 0.3756(17) | 0.913 | 88.7 |
| 4 | 34.475(12) | 0.4265(17) | 0.904 | 102.8 |
| 4.25 | 33.689(9) | 0.4434(16) | 0.898 | 107.3 |
| 4.5 | 32.918(8) | 0.4460(16) | 0.893 | 109.5 |
| 4.75 | 32.183(10) | 0.4485(15) | 0.888 | 110.0 |
| 5 | 31.479(11) | 0.4414(18) | 0.883 | 108.3 |
| 5.25 | 30.789(9) | 0.4325(24) | 0.875 | 106.3 |
| 6 | 28.831(7) | 0.3863(28) | 0.849 | 95.9 |

Positions of the two maxima (contactmax.py: polynomials of degree 2 to 4 in A on all windows of 5 to 9 neighbouring points; accepted if chi^2 per degree of freedom is at most 2): the accepted fits put the maximum of alpha_d at A = 2.50 to 2.54 and that of Sigma_d at A = 4.57 to 4.68. With half this range plus the statistical error we quote A = 2.52(3) and A = 4.62(8). The largest values are alpha_d = 38.50(2) and Sigma_d = .449(2); f_1 and f_2 have these values within the errors.

**5.3 Four-parameter family.** Response surfaces (cubic in the parameters, degree 4 in Q) were fitted to 105 designs around the alpha_d-maximum and to 150 designs around the Sigma_d-maximum, each design with seven overlaps (surf.py, surffit.py). "Maximizer" refers to the parameter region covered by the designs: A in [2.25,2.80], B1 in [-.24,.79], B2 in [-.60,.05], C in [-.05,.10] for the alpha_d-surface and A in [3.43,5.37], B1 in [-.20,1.59], B2 in [-.59,.29], C in [-.15,.15] for the Sigma_d-surface.
Leave-one-out errors of the surfaces: .105 and .162 in alpha at fixed overlap, .008 and .012 in Sigma. Admissibility was imposed as alpha_KS >= 1.05 alpha_d. Weights at both fitted maximizers were then simulated directly (table 5.1).

| | A | B1 | B2 | C | alpha_d (fit) | Sigma_d (fit) |
|---|---|---|---|---|---|---|
| alpha_d-maximizer | 2.53(3) | -.10(16) | -.27(11) | -.017(12) | 39.02(2) | .093(10) |
| Sigma_d-maximizer | 4.53(25) | .70(46) | -.25(21) | .007(41) | 32.7(1.2) | .449(34) |

(bootstrap over designs.) B1, B2 and C are poorly determined because both objectives are flat along them; the contact weight A, which controls both, differs by a factor 1.8 between the maximizers. The constraint alpha_KS >= 1.05 alpha_d is active at the
alpha_d-maximizer. Its strength hardly matters: with margins 1.05, 1.02 and 1.00 the maximum of alpha_d is 39.019(19), 39.022(21), 39.023(22), with Sigma_d = .093, .088, .085. (With margin 1.00 the maximum lies on the edge of the admissible class, so it is a supremum that need not be attained; the argument of 5.4 covers this case.)

*Search over the whole box.* The two designs cover only two parts of the parameter range. So 240 more weights were simulated, spread evenly over the whole box A in [2.25,5.4], B1 in [-.25,1.6], B2 in [-.6,.3], C in [-.15,.15] without a condition on alpha_KS, and then 60 + 60 weights from the parts of the box where a fit predicts alpha_d >= 38.5 or Sigma_d >= .44 (surf.py, boxtop.py; U = 32768; 65536 for one member that needs densities above 44 at the smallest overlaps, where the window of 128 messages is too small). With the designs of the two fits (made with the first kernel, which gives alpha_d about .02 too large, see Sec. 4) these are 615 members, 104 of them in neither of the two regions. For every member a cubic through its seven overlaps gives alpha_d and Sigma_d without any assumption about the dependence on the parameters. 577 of them have a fold inside the window of overlaps and alpha_d < alpha_KS. Among these there is no weight with a large threshold and a large complexity:

| members with alpha_d >= | 37 | 37.5 | 38 | 38.5 |
|---|---|---|---|---|
| number | 189 | 174 | 146 | 89 |
| largest Sigma_d among them | .33 | .29 | .26 | .22 |

| members with Sigma_d >= | .38 | .40 | .42 | .44 |
|---|---|---|---|---|
| number | 280 | 233 | 166 | 76 |
| largest alpha_d among them | 35.6 | 35.5 | 34.8 | 33.8 |

(The other 38 members: 7 have the lowest point of the cubic at the edge of the window (so alpha_d <= 38.5; Sigma <= .33 at this point, and less than .05 more at a fold that lies up to .5 lower, because e < .1 and dSigma = -e dalpha), and 31 have alpha_KS <= alpha_d and are not admissible (Sigma_d <= .35). One of the members at the edge, the one with the largest Sigma there, has in fact its fold inside the window, at alpha_d = 35.98 with Sigma_d = .34; the cubic is bad for it.)

*Errors of these single folds.* The typical error is .05 in alpha_d and .005 in Sigma_d (scatter around the surfaces described below). Neighbouring members share a further error, because a cubic does not follow the curve alpha(Q) exactly over the whole window: between -.03 and +.05 in alpha_d for the seven weights with stored complete curves (fullcurve.jsonl), up to +.08 by the estimate of the reviewer of this search. For the largest values, which are selected, the direct runs below show deviations of up to .15 and .010.

*Comparison with the bound of 5.4.* All 309 members with alpha_d >= 34, admissible or not, lie below the curve M_3(alpha_d) of 5.4, by at least .014. These members had no part in the search for M_3, so this is also a one-sided test of that maximum. Its reach is limited. It could only have shown a maximum found too low by more than .014 to .06, the distance of the closest members at the different densities. It contains only smooth weights without empty bins and only densities up to 39.0. And the best ascents for M_3 at these densities started from contact weights with A = 2.5, 3 or 4, which belong to the same family.

*Maximizers over the whole box.* New members inside the regions of the two older fits deviate from these fits by .07 (60 members, alpha_d fit) and .14 (196 members, Sigma_d fit) in alpha at fixed overlap, less than their leave-one-out errors. New surfaces through the data of all members (boxfit.py, written independently of surffit.py) give the maximizers over the whole box: polynomials of degree 3 and 4 through all members, and a local polynomial through the members with a large predicted value. Their leave-one-out errors in alpha at fixed overlap are .28, .22 and, for the two local ones, .15 (alpha_d) and .07 (Sigma_d). They predict a largest alpha_d of 39.15(7), 38.98(3), 38.99(1) and a largest Sigma_d of .453(1), .452(1), .450(1) (in this order; bootstrap errors, which do not contain the misfit of the polynomials). The three maximizers of each kind and the three best single members of each kind were then simulated with the accuracy of table 5.1. For alpha_d only members with alpha_KS >= 1.05 alpha_d were taken, as in the fits. This leaves out 11 admissible members; one of them has a single fold among the largest (39.01, with alpha_KS/alpha_d = 1.008). Two earlier scans (surf_a, surf2_a) contain 150 further members, 81 of them inside the box, which are not counted above; one of them has the largest single-fold alpha_d of all, 39.08. After the review of this search these two members were run directly as well. ("Predicted": by the surface, or for single members by the cubic through their own seven overlaps.)

| largest | found as | A, B1, B2, C | predicted alpha_d, Sigma_d | alpha_d | Sigma_d | Q_d | alpha_KS |
|---|---|---|---|---|---|---|---|
| alpha_d | fa4 (tables above) | 2.53, -.10, -.27, -.02 | 39.02, .093 | 39.010(6) | 0.0909(7) | 0.903 | 41.0 |
| alpha_d | maximum of the local surface | 2.52, -.07, -.31, 0.00 | 38.99, .095 | 39.010(5) | 0.0930(7) | 0.897 | 43.6 |
| alpha_d | single member with alpha_KS/alpha_d = 1.008 (added) | 2.54, .17, -.47, -.01 | 39.01, .072 | 39.002(5) | 0.0731(5) | 0.913 | 39.3 |
| alpha_d | single member, no. 1 | 2.53, -.17, -.17, -.03 | 39.01, .109 | 38.980(6) | 0.1088(4) | 0.899 | 42.0 |
| alpha_d | maximum of the surface of degree 4, whole box | 2.45, .09, -.39, -.01 | 38.98, .080 | 38.966(6) | 0.0789(5) | 0.887 | 40.9 |
| alpha_d | single member of an earlier scan (added) | 2.61, -.08, -.31, -.01 | 39.08, .095 | 38.931(6) | 0.1048(7) | 0.919 | 41.8 |
| alpha_d | single member, no. 3 | 2.59, .07, -.33, .01 | 38.98, .137 | 38.896(5) | 0.1415(6) | 0.912 | 51.2 |
| alpha_d | single member, no. 2 | 2.60, .10, -.49, .02 | 38.99, .094 | 38.859(4) | 0.0971(5) | 0.919 | 45.3 |
| alpha_d | maximum of the surface of degree 3, whole box | 2.29, .37, -.60, .02 | 39.15, .029 | 38.618(8) | 0.0475(12) | 0.851 | 41.4 |
| Sigma_d | fS4 (tables above) | 4.53, .70, -.25, .01 | 32.66, .449 | 32.637(6) | 0.4514(9) | 0.893 | 116.0 |
| Sigma_d | maximum of the surface of degree 4, whole box | 4.48, .69, -.27, .01 | 32.74, .452 | 32.763(4) | 0.4517(8) | 0.893 | 113.0 |
| Sigma_d | maximum of the local surface | 4.58, .67, -.25, .01 | 32.51, .450 | 32.500(4) | 0.4514(7) | 0.891 | 116.4 |
| Sigma_d | maximum of the surface of degree 3, whole box | 4.62, .79, -.35, .01 | 32.27, .453 | 32.310(3) | 0.4508(6) | 0.890 | 111.3 |
| Sigma_d | single member, no. 3 | 4.57, .53, -.23, .03 | 32.47, .454 | 32.515(4) | 0.4501(7) | 0.887 | 108.0 |
| Sigma_d | single member, no. 1 | 4.32, .80, -.31, .03 | 33.12, .457 | 33.156(3) | 0.4491(9) | 0.893 | 102.7 |
| Sigma_d | single member, no. 2 | 4.41, .56, -.31, .04 | 32.92, .456 | 32.935(4) | 0.4480(9) | 0.892 | 93.5 |

No candidate has a larger alpha_d than fa4 beyond the errors. Two others have nearly the same value: the maximum of the local surface, at nearly the same parameters, and the member with alpha_KS/alpha_d = 1.008. Their Sigma_d is small too (.093 and .073). The maximum of Sigma_d is flat: fS4 and the six candidates have .448 to .452, with alpha_d between 32.3 and 33.2. So over the whole box the largest threshold is that of fa4 and the largest complexity that of fS4, within about .1 in alpha_d and .01 in Sigma_d. (The rule written before the runs had set .05 in alpha_d; we state .1 because of the errors of single folds given above.) The reviewer's own surfaces (Gaussian processes through the same data, all faces and corners of the box included) give 38.98 to 39.01 and .451 to .456 (5 to 95 %). The directly simulated weights with the largest complexities have thresholds 5.9 to 6.7 below the largest one. (The surface of degree 3 is not reliable near the edge of the box: for its alpha_d-maximizer it predicts 39.15, the direct run gives 38.62.)

**5.4 All weights.** Here f runs over all symmetric weights on the grid: 91 independent values f_10,...,f_100 >= 0, zero allowed.

*Diluted weights.* The flat weights h_x of table 5.1, in which a random part of the allowed distances is forbidden, have Sigma_d = .706(5), .700(5), .700(5) at alpha_d = 11.34(2), 16.67(2), 21.85(2). The transitions are clearly discontinuous (Q_d = .85-.92, alpha_KS/alpha_d = 1.9-2.0).
The mechanism is that of a random code. Every neighbour excludes, besides the arc |x| < theta, a random part of the remaining positions. As soon as the 2 alpha neighbours together leave about one position, a vertex is frozen to a single bin inside its cluster, and by (3') the complexity is close to log p - alpha D(f). One random pattern was taken for each fraction; the patterns were not optimized. Multiplying the contact bins of h_.85 by 2.5 as in f_1 changes little: Sigma_d = .698(5), alpha_d = 16.09(2) (runs/rough/final_mix.jsonl).

*The zeros are not essential.* The weights h vanish at some allowed distances. The definition in task.md permits this, but the soft bias of 2109.13645 does not (Sec. 1). Two facts show that nothing depends on it. (i) If every zero of h_.85 at an allowed distance is replaced by eps times the value of the other bins, the result hardly changes: alpha_d = 16.80(2), 17.00(2), 17.52(2) and Sigma_d = .685(5), .669(5), .636(5) for eps = .001, .003, .01 (mkeps.py; folds with six overlaps x three seeds, runs/rough/final_eps.jsonl). (ii) f_2 and fS are strictly positive at all allowed distances (smallest values 1.06 and .08) and have Sigma_d = .449 and .486, above the bound .35 that the deeper bounds below give for every weight with alpha_d >= 37.5. So at p = 200 the conclusion does not need diluted weights at all.

*Maximum of the bound.* Largest values found for M_l(alpha) = max_f B_l(alpha;f) (statistical error .001-.004; the values for l >= 1 lie up to .003 below the true maxima, see Sec. 4; ">=": B_l was evaluated but not maximized at this alpha; an asterisk marks maxima reached by a weight with empty or suppressed bins), and M(alpha) = max_f Sigma(alpha;f) from ascents on the fixed point with the exact gradient (I2)
(runs/Mcurve.jsonl; computed only where an entry is given). Raw data: runs/ubmax*.jsonl, ubstart*.jsonl, runs/rough/mask*.jsonl, ub200.jsonl, ub3loc.jsonl (improved with the full derivative).

| alpha | M_0 | M_1 | M_2 | M_3 | M_5 | M (fixed point) | ascents of B_0, B_1, B_2, B_3, B_5 |
|---|---|---|---|---|---|---|---|
| 34 | 0.797(3)* | 0.592(1) | 0.548(2) | 0.523(2) | 0.488(1) |  | 25, 1, 1, 7, 1 |
| 34.5 | >= 0.753(2) | 0.561(1) | >= 0.520(2) | 0.498(2) | 0.472(1) |  | 0, 17, 0, 18, 1 |
| 35 | 0.721(1) | 0.529(1) | 0.491(2) | 0.471(1) | 0.451(1) |  | 25, 18, 1, 18, 1 |
| 35.25 | >= 0.661(1) | >= 0.509(1) | >= 0.473(1) | >= 0.457(1) | 0.439(1) |  | 0, 0, 0, 0, 1 |
| 35.5 | >= 0.669(1) | >= 0.496(1) | 0.458(1) | 0.442(1) | 0.427(1) |  | 0, 0, 1, 1, 1 |
| 36 | 0.649(4)* | 0.462(1) | 0.429(2) | 0.412(1) | 0.399(1) |  | 127, 18, 1, 18, 1 |
| 36.5 | >= 0.583(1) | >= 0.428(1) | >= 0.394(1) | 0.381(1) | 0.370(1) |  | 0, 0, 0, 1, 1 |
| 37 | 0.568(1) | 0.393(1) | 0.360(1) | 0.349(1) | 0.340(1) |  | 1, 1, 1, 1, 1 |
| 37.6 | 0.529(4) |  |  |  |  |  | 146, 0, 0, 0, 0 |
| 37.7 | 0.513(1) | 0.343(1) | 0.312(1) | 0.303(1) | 0.294(1) |  | 37, 1, 1, 9, 9 |
| 38.3 | 0.465(1) | 0.299(1) | 0.270(1) | 0.261(1) | 0.254(1) |  | 1, 1, 1, 1, 1 |
| 38.9 | 0.417(1) | >= 0.253(1) | >= 0.227(1) | >= 0.219(1) | 0.214(1) |  | 271, 0, 0, 0, 1 |
| 39 | 0.409(1) | 0.247(1) | 0.224(2) | 0.212(1) | 0.207(1) | 0.207(2) | 36, 26, 1, 19, 9 |
| 39.25 | 0.389(1) | >= 0.229(1) | >= 0.201(1) | 0.194(1) | 0.189(1) |  | 1, 0, 0, 1, 1 |
| 39.5 | 0.369(1) | >= 0.210(1) | >= 0.183(1) | 0.176(1) | 0.171(1) | 0.169(2) | 1, 0, 0, 1, 1 |
| 40 | 0.329(1) | 0.172(1) | 0.146(1) | 0.140(1) | 0.135(1) | 0.134(1) | 1, 1, 1, 9, 9 |
| 40.5 | 0.288(1) | >= 0.133(1) | >= 0.108(1) | 0.102(1) | 0.099(1) | 0.098(1) | 1, 0, 0, 1, 1 |
| 41 | 0.247(1) | 0.095(1) | 0.071(1) | 0.065(1) | 0.062(1) |  | 1, 1, 1, 1, 1 |
| 41.5 | >= 0.189(1) | >= 0.056(1) | >= 0.033(1) | 0.027(1) | 0.024(1) |  | 0, 0, 0, 1, 1 |
| 42 | 0.165(1) | 0.017(1) | -0.005(1) | -0.011(1) | -0.013(1) |  | 1, 1, 1, 1, 1 |
| 43 | 0.082(1) | -0.062(1) | -0.083(1) | -0.088(1) |  |  | 1, 1, 1, 1, 0 |
| 44 | -0.001(1) | -0.141(1) | -0.162(1) | -0.167(1) |  |  | 1, 1, 1, 1, 0 |
| 45.5 | -0.126(3) |  |  |  |  |  | 3, 0, 0, 0, 0 |

*Empty bins.* At these densities an empty bin costs more than it gains. Only near alpha = 36 and below does one empty pair give the same maximum as none. Largest B_0 with k empty pairs, the other bins optimized (maskscan.py; k = 1: all 90 pairs at alpha = 36 and 37.6, 12 or 24 random ones elsewhere; k >= 2: 12 or 24 random patterns):

| alpha | none | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| 34 | 0.795(1) | 0.797(3) | 0.702(3) |  |  |  |
| 35 | 0.721(1) | 0.712(3) | 0.611(3) |  |  |  |
| 36 | 0.645(1) | 0.649(4) | 0.515(3) | 0.290(2) |  |  |
| 37.6 | 0.529(4) | 0.519(3) | 0.355(2) |  |  |  |
| 38.9 | 0.417(1) | 0.383(3) | 0.316(3) | -0.047(2) | -0.219(1) | -0.619(1) |

For the deeper bounds empty bins are even less favourable at these densities: at alpha = 37.7 the largest B_3 is .303 without, .259 with one and .183 with two empty pairs, at alpha = 39 .212, .160 and .070 (runs/rough/ub200.jsonl). Runs of adjacent empty bins (at most .129 for two pairs) and regular combs (below -2.6) are worse, and 16 soft starts (5 or 15 random pairs multiplied by random factors below .5) all return to the maximum without empty bins (.514 to .529 at alpha = 37.6).

*Where the maximum of B_0 has to be searched.* By (3), B_0(alpha;f) >= s requires D(f) <= (log p - s)/alpha. The flat weight minimizes D, and D(f) - D(flat) is the relative entropy of f with respect to it. So a weight with B_0 >= .425 at some alpha >= 38.9 has relative entropy at most .0255 and total variation distance at most .113
to the flat weight. We started 140 ascents on the boundary of this small ball at alpha = 38.9 (ballsearch.py: white noise, smooth random functions with three correlation lengths, spikes, contact humps, empty bins; B_0 between -1.4 and +.2 at the start). All 120 starts without empty bins end at the same maximum, .418 with a spread of .003, equal to the statistical error of one evaluation.
The 20 starts with empty bins end at separate local maxima between -.05 and .380. Along the straight segments from the maximizer to these 140 weights (segball.py, 11 points each, common random numbers) B_0 falls from .418 to values between -1.4 and .24; on the 120 segments without empty bins all 1200 steps and all 1080 second differences are negative.
At alpha = 42 the 36 ascents without empty bins from the boundary of the corresponding ball (level B_0 >= .45, relative entropy at most .0156) all end at .166 (spread .003), six with empty bins at .100 to .169.
The same search was made at the two densities on which (7) below rests. alpha = 37.6, for the level B_0 >= .67, close to the value .655 at which the comparison with h_.85 would begin to fail (see below; relative entropy at most .0233): 48 ascents without empty bins from the boundary all end at .522 (spread .003, equal to the statistical error), eight with empty bins at .09 to .49. alpha = 45.5, level 0 (relative entropy at most .0166): 18 ascents without empty bins end at -.127 (spread .002), three with empty bins at -.13 to -.22. (These ascents are not part of the table above. The largest single values among them, .528(3), .425(3), .172(3), -.123(3) at alpha = 37.6, 38.9, 42, 45.5, are the upper end of the noise of 56, 140, 42 and 21 evaluations.)

*Further tests of the maximum.* At alpha = 39.0 the maximization was repeated from 35 other weights: flat, contact factors 4.6 and 9, the published optimum, fS, fa4, ten rough random functions, nine random functions with up to 30% nearly empty bins, and ten with strong spikes in the bulk (runs/ubstart.jsonl). All approach the maximizer
f = (2.61, 1.22, 1.14, 1.10, 1.09, 1.09, ...) at |a| = 10, 11, 12, 13, ...; the largest value is .409(1), the rough starts are still .001-.006 below it after 70 steps, and none is above. At the maximizer the gradient is small on all bins (rms .010, of which .007 is noise; largest value .054, at |a| = 11; kkt0.py). Emptying a single pair of bins other than the contact pair lowers B_0 by .04 to .26, emptying the contact pair by .68 (holetest.py, seven pairs tried).
The reviewer of a first version, who derived the same bound independently, found .407-.413 at alpha = 39.0 with own code from 5 starts. For l = 3 ten other starts at alpha = 39.0 end at B_3 = .199 to .209, none above the value of the table.

*Conclusion for alpha_d >= 37.5.* Two maximizations are enough. M_0(37.6) = .529(4) and M_0(45.5) = -.126(3) < 0. So no weight has alpha_d >= 45.5, and by (6) every weight with 37.6 <= alpha_d <= 45.5 has Sigma_d <= (45.5/37.6)(.537) = .65 (two standard errors added). With all densities of the table, and (6') for the interval [37.5,37.6], this becomes

    Sigma_d(f) <= .55     for every weight with alpha_d(f) >= 37.5 .                                                  (7)

But Sigma_d(h_.85) = .700(5), and the weights f^opt, f_1 and fa4 have alpha_d > 37.5. **So every weight that maximizes Sigma_d over the whole class, and every weight within .15 of the maximum, has a threshold below 37.5 and does not maximize alpha_d.** (interval.py. The two maxima have been searched for only by us; the first reviewer repeated the search at alpha = 39.0, see Sec. 8.)

*How wrong could the maxima be?* For a weight with threshold x in [37.6,45.5], (6) gives Sigma_d <= (x/37.6) M_0(37.6), and (6') with M_0(45.5) < 0 gives Sigma_d <= (1 - x/45.5) log p. The smaller of the two stays below .69, i.e. below Sigma_d(h_.85) minus two errors, for every x as long as M_0(37.6) < .655; the value found is .529(4). (With (6) alone the condition would be M_0(37.6) < .57.)
The end of the range is not critical either: by (3) no weight has a threshold above log p/D(flat) = 53.1, whatever the maxima are, and by (6) the comparison holds for all thresholds above 45.5 as long as M_0(45.5) < .59 (found: -.126(3)). Together: the comparison holds as long as no maximum of B_0 is too small by more than .15, or, with the deeper bounds, as long as no maximum of B_0 to B_5 is too small by more than .35; it can fail only if at least one of them is (function common in interval.py; Sec. 6.2 gives the same numbers for the finer grids).
For l >= 1 most entries of the table rest on a single ascent (last column). With only those maxima that rest on at least six ascents (those from the boundary of the balls included, see above) the bound for alpha_d >= 37.5 is .42 instead of .35. (Without the ascents from the balls no density with M_0 < 0 rests on six ascents; the range then ends by (3) only, and the bound is .51.)

*Sharper bounds.* (a) For every weight with alpha_d(f) >= 38.9, M_0(38.9) = .417(1) and the other densities give Sigma_d(f) <= .425, and the deeper bounds l <= 5 give Sigma_d(f) <= .24; no weight has alpha_d(f) >= 42.0. (The limit 42.0 uses M_5(42.0) = -.013(1), which is negative by little more than the allowance and the errors; M_3(43.0) = -.088(1) gives 43.0 with a wide margin. Nothing below depends on the difference.) Since fa4 has alpha_d = 39.01(2), the maximizers of alpha_d have thresholds between 39.0 and 42.0 and complexities below .24. (Here and below an allowance of .01 is added to every M_l with l >= 1, because their ascents end slightly below the maxima, Sec. 4.)
This also covers suprema that are not attained in the admissible class (for alpha_d this can happen where alpha_KS = alpha_d and the transition becomes continuous): the statements hold for every maximizing sequence.
(b) For every weight with alpha_d(f) >= 34.5 the deeper bounds give Sigma_d(f) <= .54, against Sigma_d(h_.85) = .700(5). So every maximizer of Sigma_d has a threshold below 34.5, lower than that of the flat weight, 34.63(2). (From B_0 alone the same argument excludes maximizers with alpha_d >= 35.7.) At lower densities weights with one to three empty pairs have a larger B_3 than those without: .600 against .588 at alpha = 32, .683 against .613 at 30. Therefore these bounds do not exclude maximizers of Sigma_d with thresholds somewhat below 32.

*Consistency with the fixed point.* M(alpha) from ascents on the fixed point lies below all M_l, as it must, and the M_l approach it: at alpha = 39.0, M_l = .409, .247, .224, .212, .208, .207 for l = 0,...,5 and M = .207(2). These ascents are not used in the argument. At alpha = 38.6 we made them from 33 starts: 18 converged to one maximizer with M(38.6) = .234(1);
five stalled at lower values, because the smoothing of the step in that script suppressed the shortest wavelength; continued with a larger step they reach .222 to .228. Ten further starts with that larger step end at .20 to .22 and are not converged (runs/fixa*.jsonl; both ranges are means of the last five recorded iterates, single iterates scatter by .01 to .02). M(38.6) is the value of the converged weight in two runs with a larger population. None converged to a larger value. The reviewer's 12 ascents without smoothing give .230 to .237. The published weight f^opt has Sigma(38.6;f^opt) = .233(2)
(runs/fixval.jsonl), equal to M(38.6) within errors: it maximizes the complexity at *fixed* alpha.

**5.5 First-order test.** Gradients of alpha_d and Sigma_d from (G2) at five weights (gradcheck.py, U = 65536, seven overlaps, runs/gradcheck_*.log). Notation: g_a = p d/df_a with the constant removed, |g|^2 = sum_a n f_a g_a^2, cos = angle between the two gradients in this norm; the last two columns are the contact components.

| weight | norm of grad alpha_d | norm of grad Sigma_d | cos | p dalpha_d/df_d | p dSigma_d/df_d |
|---|---|---|---|---|---|
| f_2 (maximizes Sigma_d in the contact family) | 63.6 | .21 | -.29 | -280 | .2 |
| fS (end of the Sigma_d-ascent) | 59.8 | .35 | -.26 | -249 | -.1 |
| f^opt (published) | 46.3 | 3.40 | -1.000 | -240 | 17.7 |
| f_1 (maximizes alpha_d in the contact family) | 15.7 | 2.62 | -.52 | 12 | 12.0 |
| fa4 (alpha_d-maximizer of 5.3, on the constraint) | 5.8 | 3.68 | .55 | 32 | 16.4 |

fS is stationary for Sigma_d within the noise. f_2 is stationary along the contact family (contact component .2); in the other directions a small slope remains (norm .21; the largest component, 1.1, is at |a| = 11), as expected for a maximizer within a one-parameter family. But alpha_d has a large slope at both weights: a small transfer of weight from the contact bins to larger distances raises alpha_d at first order and changes Sigma_d only at second order. *So a maximizer of Sigma_d of this kind is not even a local maximizer of alpha_d.*
At f^opt the two gradients are antiparallel, as (C) predicts. The exchange rate, the ratio of the two norms, is .073 instead of e_d = .054. The published weight is stationary at alpha_d + .5 and not at alpha_d; to first order the rate at such a point is e at the density of stationarity, .065, which explains about half of the difference.

## 6. Continuum limit and finer grids

**Which weights have a limit.** In the p = 200 weights the two contact bins |a| = d carry a finite share w of all edges: w = .027 (f_1), .049 (f_2), .028 (fa4), .044 (fS), .032 (published f^opt). At fixed w the limit p -> infinity is singular. The ends of an edge in contact are at distance exactly theta, so positions linked by contact edges agree
modulo theta to infinite precision, and in the limit no other positions do. If 2 alpha w > 1 the contact edges percolate; then with positive probability, at any depth of the tree, two branches below the root are linked to it by contact edges, and the root is known up to 2 pi/theta = 20 values. Hence

    alpha_d(p -> infinity, fixed w) <= 1/(2w) ,                                                                            (8)

that is 18 for f_1 and 10 for f_2, far below their values at p = 200. (This argument is due to the reviewer of a first version, whose runs up to p = 6400 show the slow downward drift; the percolation statement is checked by recursion and simulation in perc.py.) At fixed *height* of the contact bins, on the other hand, w vanishes and the weight becomes flat.
So the numbers of Sec. 5, like the published value 37.71, are statements about the clock model with p = 200 states.

**Bounded weights.** To reach the continuum in a controlled way we take a *bounded function* on the circle and refine its discretization:

    f(x) prop. to max(0, 1 + B exp(-u/l) + B1 exp(-u/.2) + B2 exp(-u/.6) + C cos x),   u = (|x|-theta)/theta,  |x| >= theta;   f = 0 for |x| < theta;   l = .05        (F)

(code/cfam.py): the continuum version of the four-parameter family of 5.3, with the contact bin replaced by a peak of width .05 theta. The parameter box is B in [3.2, 13], B1 in [-.3, 1.6], B2 in [-.6, .3], C in [-.1, .1]. Discretization: trapezoidal rule (the grid point at |x| = theta has weight 1/2) and, as a check, cell averages (every cell has its
exact mass). The peak covers l d = p/400 bins, i.e. 2, 4 and 8 bins on the grids p = 800, 1600, 3200 that are used for the limit. (In the convention of the source papers the contact bins carry full weight, which shifts alpha_d by O(1/p): the flat weight has 34.63 at p = 200. With half weight at contact it has 32.85(1) at p = 100 and 32.40(2) at p = 400 (runs/pscan.jsonl); 2109.13645 extrapolates to 32.37.)

**6.1 The family (F).** *Fits at p = 800.* Response surfaces from 90 weights each (csurf.py, csurffit.py; bootstrap errors). The two designs cover different parts of the box: B in [3.2, 6.8], B1 in [-.3, .8], B2 in [-.6, .1], C in [-.05, .08] for alpha_d, and B in [6.5, 13], B1 in [0, 1.6], B2 in [-.6, .3], C in [-.1, .1] for Sigma_d (with alpha_KS above 39.5 and 34). A part of the box (38 %, with the unrounded limits of the designs) lies in neither region. So g_1 and g_2 are the maximizers of two fits, each in its own region. The search over the whole box described below finds no larger maxima, within the errors stated there; the bound at the end of this section only uses that g_1 and g_2 are members of (F):

| | B | B1 | B2 | C | alpha_d (fit) | Sigma_d (fit) |
|---|---|---|---|---|---|---|
| g_1: maximum of the fit for alpha_d | 5.83(41) | -.29(21) | -.58(8) | .014(9) | 37.72(16) | .051(22) |
| g_2: maximum of the fit for Sigma_d | 9.80(55) | .30(37) | -.43(10) | .019(31) | 31.8(8) | .424(9) |

g_1 lies on the boundary of the box (B1, B2) and on the constraint alpha_KS >= 1.05 alpha_d that was imposed in the fit (for the rounded parameters alpha_KS/alpha_d is 1.046 at p = 800 and 1.037 at p = 3200; the transition stays discontinuous); g_2 is an interior maximum.

*Search over the whole box (p = 800).* Do the maxima over the whole box lie elsewhere? To test this, 240 more weights were simulated, spread evenly over the whole box without a condition on alpha_KS (csurf.py), and then 60 + 60 weights from the parts of the box where a fit predicts alpha_d >= 37.2 or Sigma_d >= .415 (boxtop.py; U = 16384 for all members). Together with the older ones these are 540 members of (F), 115 of them in neither of the two regions. For every member a cubic through its seven overlaps gives alpha_d and Sigma_d without any assumption about the dependence on the parameters (typical error .05 in alpha_d and .005 in Sigma_d; for the largest values, which are selected, the direct runs below show deviations of up to .08 and .014, and of .13 in alpha_d for one of the members run later; on errors shared by neighbouring members see 5.3). 517 of them have a fold inside the window of overlaps and alpha_d < alpha_KS. Among these there is no weight with a large threshold and a large complexity:

| members with alpha_d >= | 36 | 36.5 | 37 | 37.5 |
|---|---|---|---|---|
| number | 131 | 107 | 63 | 9 |
| largest Sigma_d among them | .30 | .28 | .22 | .13 |

| members with Sigma_d >= | .36 | .38 | .40 | .42 |
|---|---|---|---|---|
| number | 206 | 152 | 97 | 27 |
| largest alpha_d among them | 34.8 | 34.4 | 33.7 | 32.6 |

(The other 23 members: 13 have the lowest point of the cubic at the edge of the window (so alpha_d <= 36.4; Sigma <= .28 at this point, and less than .05 more at a fold that lies up to .5 lower, because e < .1 and dSigma = -e dalpha), and 10 have alpha_KS <= alpha_d and are not admissible (Sigma_d <= .31).)

*Test of the two older fits.* The older fit for Sigma_d predicts the new members inside its region within its leave-one-out error (162 members; rms deviation .07 in alpha at fixed overlap, leave-one-out error .09). The older fit for alpha_d does not (85 members; .17 against .13). The excess comes from 13 members with alpha_KS < 39.5, where that design had no points (.35); for the other 72 it is .11.

*Maximizers over the whole box.* New surfaces through the data of all members (boxfit.py, written independently of csurffit.py) give the maximizers over the whole box: polynomials of degree 3 and 4 through all members, and a local polynomial through the members with a large predicted value. Their leave-one-out errors in alpha at fixed overlap are .30, .15 and, for the two local ones, .10 (alpha_d) and .07 (Sigma_d). They predict a largest alpha_d of 37.55(14), 37.52(6), 37.67(3) and a largest Sigma_d of .423(2), .424(1), .423(1) (in this order; bootstrap errors, which do not contain the misfit of the polynomials). The three maximizers of each kind and the three best single members of each kind were then simulated with the accuracy of the table below for g_1 and g_2 (U = 65536, six overlaps x three seeds; nine overlaps for the maximum of the surface of degree 3 for alpha_d, whose minimum lies at the edge of the six). For alpha_d only members with alpha_KS >= 1.05 alpha_d were taken, as in the fits. This leaves out 7 admissible members, among them the one with the largest single-fold alpha_d of all, 37.71 (alpha_KS/alpha_d = 1.046, the same ratio as g_1). It was run directly after the review of this search.

| largest | found as | B, B1, B2, C | predicted alpha_d, Sigma_d | alpha_d | Sigma_d | Q_d | alpha_KS |
|---|---|---|---|---|---|---|---|
| alpha_d | g_1 | 5.83, -.29, -.58, .01 | 37.72, .051 | 37.722(5) | 0.0570(10) | 0.904 | 39.4 |
| alpha_d | maximum of the local surface | 5.80, -.28, -.53, .03 | 37.67, .097 | 37.686(7) | 0.1003(7) | 0.904 | 45.4 |
| alpha_d | single member with alpha_KS/alpha_d = 1.046 (added) | 5.68, -.30, -.39, -.01 | 37.71, .107 | 37.672(7) | 0.1106(7) | 0.909 | 39.4 |
| alpha_d | maximum of the surface of degree 4, whole box | 5.22, -.30, -.37, -.01 | 37.52, .093 | 37.652(6) | 0.0855(5) | 0.891 | 40.2 |
| alpha_d | single member, no. 2 | 5.23, -.07, -.53, .03 | 37.64, .107 | 37.628(6) | 0.1140(7) | 0.895 | 45.9 |
| alpha_d | single member, no. 1 | 4.98, .06, -.57, .02 | 37.68, .084 | 37.613(10) | 0.0890(8) | 0.896 | 43.3 |
| alpha_d | single member, no. 3 | 5.34, -.28, -.43, .05 | 37.63, .121 | 37.608(6) | 0.1243(6) | 0.886 | 44.7 |
| alpha_d | maximum of the surface of degree 3, whole box | 4.64, -.30, -.39, 0.00 | 37.55, .043 | 37.111(5) | 0.0542(6) | 0.846 | 39.4 |
| Sigma_d | g_2 | 9.80, .30, -.43, .02 | 31.81, .424 | 31.810(5) | 0.4208(8) | 0.887 | 103.0 |
| Sigma_d | maximum of the local surface | 10.58, -.26, -.26, .01 | 31.87, .423 | 31.872(6) | 0.4245(9) | 0.888 | 107.4 |
| Sigma_d | maximum of the surface of degree 3, whole box | 11.05, -.30, -.27, .01 | 31.44, .423 | 31.422(4) | 0.4238(11) | 0.883 | 110.3 |
| Sigma_d | single member, no. 2 | 9.90, -.07, -.35, .02 | 32.33, .430 | 32.339(5) | 0.4226(9) | 0.890 | 94.5 |
| Sigma_d | single member, no. 1 | 9.73, .29, -.45, .03 | 31.91, .435 | 31.908(5) | 0.4213(14) | 0.886 | 96.9 |
| Sigma_d | maximum of the surface of degree 4, whole box | 10.12, .22, -.42, .02 | 31.56, .424 | 31.601(5) | 0.4198(9) | 0.883 | 103.1 |
| Sigma_d | single member, no. 3 | 8.71, .39, -.37, .04 | 32.56, .428 | 32.639(7) | 0.4145(10) | 0.887 | 92.8 |

No candidate has a larger alpha_d than g_1; the next ones lie .04, .05 and .07 below it. The largest Sigma_d, .4245(9) at alpha_d = 31.87, is .004 above the value of g_2. This maximum is flat: six quite different weights, g_2 among them, have Sigma_d between .420 and .425, with alpha_d between 31.4 and 32.3. So over the whole box, at p = 800, the largest threshold is that of g_1 and the largest complexity that of g_2, within about .1 in alpha_d and .01 in Sigma_d. The reviewer's own surfaces (see 5.3) give 37.71 to 37.74 and .424 to .428 (5 to 95 %). The directly simulated weights with the largest complexities have thresholds 5.4 to 6.3 below the largest one. (These direct runs are more accurate than the fits: the maximizer of the surface of degree 3 for alpha_d has 37.11 instead of the predicted 37.55.)

*Refinement of two fixed functions.* From here on g_1 and g_2 are two fixed functions on the circle, and only the grid changes. Direct runs (six overlaps x three seeds each, runs/contfinal.jsonl; cell averages: runs/contcell.jsonl; other population sizes: runs/contU.jsonl):

| weight | p | U | alpha_d | Sigma_d | Q_d | alpha_KS |
|---|---|---|---|---|---|---|
| g_1 | 400 | 65536 | 37.968(6) | 0.0882(9) | 0.911 | 41.0 |
| g_1 | 800 | 65536 | 37.722(5) | 0.0570(10) | 0.904 | 39.4 |
| g_1 | 1600 | 32768 | 37.621(8) | 0.0503(8) | 0.898 | 39.1 |
| g_1 | 3200 | 16384 | 37.604(15) | 0.0481(15) | 0.898 | 39.0 |
| g_2 | 400 | 65536 | 31.692(5) | 0.4195(9) | 0.882 | 112.1 |
| g_2 | 800 | 65536 | 31.810(5) | 0.4208(8) | 0.887 | 103.0 |
| g_2 | 1600 | 32768 | 31.770(6) | 0.4220(11) | 0.888 | 100.8 |
| g_2 | 3200 | 16384 | 31.756(8) | 0.4242(15) | 0.887 | 100.3 |

Changes of the discretization and of the population size:

| weight | p | values | U | alpha_d | Sigma_d | Q_d |
|---|---|---|---|---|---|---|
| g_1 | 800 | cell averages | 65536 x 3 | 37.648(6) | 0.0459(8) | 0.895 |
| g_1 | 800 | point values | 16384 x 3 | 37.727(12) | 0.0569(15) | 0.903 |
| g_1 | 800 | point values | 65536 x 3 | 37.722(5) | 0.0570(10) | 0.904 |
| g_1 | 800 | point values | 262144 x 1 | 37.719(17) | 0.0578(15) | 0.901 |
| g_1 | 1600 | cell averages | 32768 x 3 | 37.602(8) | 0.0475(10) | 0.896 |
| g_1 | 1600 | point values | 32768 x 3 | 37.621(8) | 0.0503(8) | 0.898 |
| g_1 | 3200 | point values | 16384 x 3 | 37.604(15) | 0.0481(15) | 0.898 |
| g_1 | 3200 | point values | 65536 x 1 | 37.587(28) | 0.0513(24) | 0.897 |
| g_2 | 800 | cell averages | 65536 x 3 | 31.985(7) | 0.4192(10) | 0.889 |
| g_2 | 800 | point values | 16384 x 3 | 31.806(10) | 0.4224(19) | 0.884 |
| g_2 | 800 | point values | 65536 x 3 | 31.810(5) | 0.4208(8) | 0.887 |
| g_2 | 800 | point values | 262144 x 1 | 31.805(10) | 0.4208(12) | 0.885 |
| g_2 | 1600 | cell averages | 32768 x 3 | 31.811(6) | 0.4227(12) | 0.888 |
| g_2 | 1600 | point values | 32768 x 3 | 31.770(6) | 0.4220(11) | 0.888 |
| g_2 | 3200 | point values | 16384 x 3 | 31.756(8) | 0.4242(15) | 0.887 |
| g_2 | 3200 | point values | 65536 x 1 | 31.737(9) | 0.4244(35) | 0.890 |

The point values follow a + b/p^2 from p = 800 on (three grids; for the cell averages there are only two grids, so the law is assumed there), and both discretizations have the same limit: alpha_d(g_1) = 37.590(9) (point values) and 37.586(11) (cell averages), Sigma_d(g_1) = .048(1) for both; alpha_d(g_2) = 31.755(6) and 31.752(8), Sigma_d(g_2) = .423(1) and .424(2). At p = 1600 they still differ by .041(8) in alpha_d(g_2) and by less in the other values.
We quote alpha_d = 37.59(3), 31.76(3) and Sigma_d = .048(3), .424(3), which covers the change between p = 1600 and 3200, the difference of the discretizations after extrapolation and the errors of the fold fits.

*Thresholds by planted runs.* The thresholds of g_1 and g_2 were checked with the standard method, which does not control the overlap: a planted start at fixed alpha, .10 to .12 below and above the value from the fold (decay2.py, one seed, at most 600 iterations, 450 at p = 3200; runs/rough/decay_g.log; rule in plan.md, written before these 11 runs). Two facts were known before: g_1 decays at alpha = 37.50 on the three grids (runs/rough/decay_g1.log), and at p = 800 the independent numpy code had given the brackets 37.4 to 38.1 for g_1 and 31.5 to 32.2 for g_2 (Sec. 4).

| weight | p | U | decays at alpha = | keeps its overlap at alpha = | mean overlap of this run | overlap on the fold curve at the same alpha | alpha_d from the fold |
|---|---|---|---|---|---|---|---|
| g_1 | 800 | 65536 | 37.62 (after 208 iterations) | 37.82 (600 iterations) | 0.926 | 0.925 | 37.722(5) |
| g_1 | 1600 | 32768 | 37.52 (after 209 iterations) | 37.72 (600 iterations) | 0.923 | 0.922 | 37.621(8) |
| g_1 | 3200 | 16384 | 37.50 (after 214, 227 iterations) | 37.72 (450 iterations) | 0.927 | 0.924 | 37.604(15) |
| g_2 | 800 | 65536 | 31.70 (after 57 iterations) | 31.92 (600 iterations) | 0.911 | 0.911 | 31.810(5) |
| g_2 | 1600 | 32768 | 31.66 (after 57 iterations) | 31.88 (600 iterations) | 0.913 | 0.912 | 31.770(6) |
| g_2 | 3200 | 16384 | 31.64 (after 54 iterations) | 31.88 (450 iterations) | 0.914 | 0.913 | 31.756(8) |

(Mean overlap: of the printed values from iteration 90 on. Fold curve: stable branch of the cubic alpha(Q).) Every fold value lies inside its bracket. The brackets are .20 to .24 wide, so by themselves they confirm the fold values only to about .1. The overlaps say more: the surviving runs settle on the stable branch of the fold curve within .003 in the overlap, which corresponds to .011 in alpha (.033 for g_1 at p = 3200). These runs use the same code, grids and population sizes as the folds. They test the control of the overlap, not the discretization.

*The other candidates on a finer grid.* g_1 and g_2 were found at p = 800. To see whether other members take over when the grid is refined, the 13 other weights in the table of direct runs under *Maximizers over the whole box* were simulated at p = 1600 as well, with the settings of g_1 and g_2 (U = 32768, six overlaps x three seeds; runs/box/boxfold1600.jsonl; rule in plan.md, written before the runs). Five further members were run on both grids afterwards, because the linear model described below predicted large values for them (runs/box/boxpred.jsonl; rule also written before the runs). For the maximum of the surface of degree 3 for alpha_d the minimum of alpha(Q) lies at the edge of the six overlaps, so three lower overlaps were added on both grids.

| largest | weight | alpha_d, p = 800 | alpha_d, p = 1600 | change | Sigma_d, p = 800 | Sigma_d, p = 1600 | change | alpha_KS, p = 1600 |
|---|---|---|---|---|---|---|---|---|
| alpha_d | g_1 | 37.722(5) | 37.621(8) | -0.102 | 0.0570(10) | 0.0503(8) | -0.0068 | 39.1 |
| alpha_d | maximum of the local surface | 37.686(7) | 37.612(8) | -0.074 | 0.1003(7) | 0.0939(10) | -0.0064 | 45.0 |
| alpha_d | single member with alpha_KS/alpha_d = 1.046 | 37.672(7) | 37.585(7) | -0.087 | 0.1106(7) | 0.1057(12) | -0.0049 | 39.1 |
| alpha_d | maximum of the surface of degree 4 | 37.652(6) | 37.542(8) | -0.111 | 0.0855(5) | 0.0809(10) | -0.0045 | 39.9 |
| alpha_d | single member, no. 2 | 37.628(6) | 37.541(8) | -0.087 | 0.1140(7) | 0.1103(8) | -0.0037 | 45.5 |
| alpha_d | member with a large predicted value, no. 2 (added) | 37.651(5) | 37.540(9) | -0.110 | 0.1043(7) | 0.1020(9) | -0.0024 | 42.2 |
| alpha_d | single member, no. 1 | 37.613(10) | 37.507(8) | -0.106 | 0.0890(8) | 0.0854(9) | -0.0036 | 42.9 |
| alpha_d | single member, no. 3 | 37.608(6) | 37.502(9) | -0.106 | 0.1243(6) | 0.1220(11) | -0.0023 | 44.4 |
| alpha_d | member with a large predicted value, no. 1 (added) | 37.503(9) | 37.449(8) | -0.054 | 0.1137(8) | 0.1074(11) | -0.0063 | 41.5 |
| alpha_d | maximum of the surface of degree 3 | 37.111(5) | 36.956(7) | -0.155 | 0.0542(6) | 0.0520(8) | -0.0022 | 39.1 |
| Sigma_d | maximum of the local surface | 31.872(6) | 31.839(8) | -0.033 | 0.4245(9) | 0.4255(15) | +0.0010 | 105.0 |
| Sigma_d | maximum of the surface of degree 3 | 31.422(4) | 31.391(6) | -0.030 | 0.4238(11) | 0.4247(14) | +0.0009 | 107.7 |
| Sigma_d | single member, no. 2 | 32.339(5) | 32.304(8) | -0.035 | 0.4226(9) | 0.4236(13) | +0.0010 | 92.6 |
| Sigma_d | maximum of the surface of degree 4 | 31.601(5) | 31.568(6) | -0.034 | 0.4198(9) | 0.4229(11) | +0.0031 | 100.9 |
| Sigma_d | single member, no. 1 | 31.908(5) | 31.871(6) | -0.037 | 0.4213(14) | 0.4226(14) | +0.0013 | 94.9 |
| Sigma_d | g_2 | 31.810(5) | 31.770(6) | -0.040 | 0.4208(8) | 0.4220(11) | +0.0012 | 100.8 |
| Sigma_d | member with a large predicted value, no. 2 (added) | 31.264(6) | 31.222(8) | -0.041 | 0.4147(9) | 0.4189(12) | +0.0041 | 97.9 |
| Sigma_d | member with a large predicted value, no. 1 (added) | 32.019(5) | 31.967(6) | -0.051 | 0.4144(8) | 0.4171(15) | +0.0026 | 103.9 |
| Sigma_d | member with a large predicted value, no. 3 (added) | 32.554(5) | 32.505(5) | -0.049 | 0.4171(12) | 0.4168(13) | -0.0003 | 102.4 |
| Sigma_d | single member, no. 3 | 32.639(7) | 32.597(8) | -0.041 | 0.4145(10) | 0.4158(12) | +0.0014 | 91.2 |

*Weights run directly.* Within the errors the order of the weights is the same on both grids: in alpha_d in both lists, in Sigma_d in the second list. (In the first list, where Sigma_d is small, g_1 and the maximum of the surface of degree 3 change places in Sigma_d: the difference is .0028(12) at p = 800 and -.0017(11) at p = 1600.) g_1 has the largest alpha_d, but its lead over the maximum of the local surface falls from .036(9) at p = 800 to .009(11) at p = 1600, less than the error, and the law a + b/p^2 drawn through these two grids gives the limit 37.59 for both. Which of the two is larger for p -> infinity is not decided (see also the runs at p = 3200 below). The comparison does not depend on it, because the complexity of both is small (.050 and .094 at p = 1600). The largest Sigma_d belongs to the maximum of the local surface on both grids. This weight and g_2 were simulated with the same overlaps and seeds, hence with the same random numbers, and can be compared seed by seed: it lies .0037(4) above g_2 at p = 800 and .0033(9) at p = 1600. (Other weights that share their random numbers, so that their errors are not independent: single member no. 1 for alpha_d with these two; single member no. 3 for alpha_d with added member no. 2 for alpha_d; for Sigma_d the maxima of the surfaces of degree 3 and 4, and the single members no. 1 and 2.) No other weight lies more than .003 above g_2. All weights of the second list (Sigma_d from .416 to .426 at p = 1600) have thresholds 5.0 to 6.4 below that of g_1.

*Members not run directly.* A linear function of the four parameters was fitted to the changes from p = 800 to 1600 of the 15 weights that were run first (this model was not part of the rule; boxfiner.py). One of them does not follow it, the weight with the smallest B: its alpha_d falls by .047(11) more than a fit to the other 14 says. Without it the fit is good (chi^2/dof .9 in alpha_d and .5 in Sigma_d, rms residuals .010 and .001); with it the one for alpha_d is not (2.6, rms .015). The five members run afterwards test the model. Their changes agree with the fit to all 15 weights within 2.1 combined errors (largest deviations +.033(16) in alpha_d and -.0041(20) in Sigma_d) and with the fit to the 14 within 2.6 (+.035(13) in alpha_d). The largest deviation in alpha_d belongs to a near neighbour of g_1 (B = 6.13, B1 = -.24, B2 = -.57, C = .01), whose threshold falls by about .03 *less* than the model says. So near the maximum of alpha_d the predictions are good to about .03, not .01, and they can be too low. Their predicted values at p = 1600, 37.54 and 37.51 in alpha_d and .432, .429 and .429 in Sigma_d, were nevertheless too high in four of five cases: the runs give 37.449(8), 37.540(9) and .4171(15), .4189(12), .4168(13). The reason is the selection of large single folds at p = 800: in these four cases the single fold lies above the direct run on the same grid, by .13 in alpha_d and by .008 to .012 in Sigma_d (in the fifth it lies .05 below it). None of the five exceeds the values known before. The model extrapolates for nearly all members: of the 510 admissible members that had not been run, only 3 lie in the convex hull of the 15 weights. Added to the single folds at p = 800 (errors about .05 and .005, larger for values selected because they are large) it predicts at most 37.48 in alpha_d (37.51 with the deviation just named) and .429 in Sigma_d for the members that are still without a direct run, against 37.62 for g_1 and .422 for g_2. For these members the statement rests on this model alone.

So at p = 1600, as at p = 800, we find no value over the box that exceeds those of g_1 and g_2 by more than about .1 in alpha_d or .01 in Sigma_d. (The reader who checked this step before the last five members were run estimated the maxima at p = 1600 with own surfaces: 37.61 to 37.67 and .425 to .430; reviews/review_finer_grid.md.) This is a statement about the values of the maxima, not about their place. It follows the members known from p = 800 and is not a new search at p = 1600. At p = 3200 only four weights were run (next paragraph).

*The maxima of the two local surfaces at p = 3200.* At p = 1600 the maximum of the local surface for alpha_d equals g_1 within the errors, and the one for Sigma_d lies above g_2. Both were therefore run at p = 3200 too, with the settings of g_1 and g_2 (U = 16384; runs/box/boxfold3200.jsonl; rule in plan.md, written before the runs). The limits are those of a + b/p^2 fitted to p = 800, 1600 and 3200, with statistical errors (chi^2 for one degree of freedom):

| weight | alpha_d, p = 1600 | alpha_d, p = 3200 | alpha_d, p -> infinity | chi^2 | Sigma_d, p = 1600 | Sigma_d, p = 3200 | Sigma_d, p -> infinity | chi^2 |
|---|---|---|---|---|---|---|---|---|
| g_1 | 37.621(8) | 37.604(15) | 37.590(9) | 0.2 | 0.0503(8) | 0.0481(15) | 0.0478(9) | 0.1 |
| maximum of the local surface for alpha_d | 37.612(8) | 37.578(10) | 37.579(7) | 1.3 | 0.0939(10) | 0.0942(17) | 0.0925(11) | 0.8 |
| g_2 | 31.770(6) | 31.756(8) | 31.755(6) | 0.1 | 0.4220(11) | 0.4242(15) | 0.4233(11) | 0.9 |
| maximum of the local surface for Sigma_d | 31.839(8) | 31.814(9) | 31.818(7) | 1.5 | 0.4255(15) | 0.4281(18) | 0.4271(14) | 0.8 |

The values at p = 3200 agree with those expected from p = 800 and 1600 within 1.3 combined errors. (As for g_1 and g_2 above, the change from p = 1600 to 3200, here at most .035 in alpha_d and .003 in Sigma_d, is the safer error of a limit.) In alpha_d g_1 is ahead on all three grids, but at p = 3200 by .026(18) and in the limit by .011(11), so the runs do not decide which of the two thresholds is larger. The lead also depends on the fit (fitdeg.py): with a parabola, a quartic or a cubic without the outer overlaps it is .013 to .036 at p = 800, -.018 to .022 at p = 1600 and .003 to .030 at p = 3200; only the parabola makes it negative. In Sigma_d the maximum of the local surface is ahead of g_2 on all three grids, seed by seed by .0037(4), .0033(9) and .0039(7), and by .002 to .004 with each of the other fits. (The maximum of the surface of degree 3 for Sigma_d lies only .0008(21) below that of the local surface at p = 1600 and was not run at p = 3200. So the runs do not show which weight has the largest Sigma_d there.) The comparison of the two maximizers does not depend on these small differences: the two weights with the largest alpha_d have Sigma_d = .05 and .09; g_2 and the weight with the largest Sigma_d at p = 800 and 1600 have alpha_d = 31.8, and the maximum of the surface of degree 3 has 31.4.

*Bound for the whole family.* In these tables the values of four fixed functions change by at most .035 in alpha_d and .003 in Sigma_d from p = 1600 to 3200, which agrees with convergence, and within the errors the order of the 20 weights in alpha_d is the same at p = 800 and 1600. The tables do not show where the maximizers of (F) are on the finer grids. The theorem settles what is needed here. We maximized B_3(alpha;f) over the whole parameter box of (F), admissible or not (famb.py: 128 designs in the box, cubic surface with a leave-one-out error of .011 to .014, 64 further designs around its maximum; then the maximum of the refitted surface was evaluated with three seeds and the three best designs once more, all with six times as many samples. The largest of these six values is quoted; it is always one of the first three and lies up to .005 above their mean. runs/famb.jsonl, famb.log):

| p | alpha = 37.5 | alpha = 38 | alpha = 38.5 | alpha = 39 | alpha = 40 | alpha = 41 | alpha = 42 | every member with alpha_d >= 37.5: Sigma_d <= |
|---|---|---|---|---|---|---|---|---|
| 800 | 0.234(3) | 0.199(3) | 0.163(3) | 0.127(3) | 0.052(3) | -0.028(3) | -0.108(3) | 0.34 |
| 1600 | 0.227(3) | 0.191(3) | 0.155(3) | 0.119(3) | 0.043(3) | -0.036(3) | -0.117(3) | 0.35 |
| 3200 | 0.225(3) | 0.189(3) | 0.153(3) | 0.117(3) | 0.041(3) | -0.038(3) | -0.120(3) | 0.35 |

(Last column: from (6'), with two standard errors and the allowance .05 of Sec. 6.2 added to every maximum. The seeds are the same at all densities, so the errors in a row are correlated.) At each density the maxima on the three grids agree within .012. They all lie on the edge B1 = -.3 of the box, so the bound belongs to this box and not to a wider one.
No member of (F) has alpha_d >= 42, and every member with alpha_d >= 37.5, in particular every member that maximizes alpha_d or has a larger threshold than g_1, has Sigma_d <= .35, while Sigma_d(g_2) = .42. **So on these three grids no maximizer of Sigma_d in (F) (within this parameter box) is a maximizer of alpha_d.** (At p = 400, where the peak is only one bin wide, B_3 was not maximized over (F). There the bound for all weights (6.2), .402 before rounding, is also below Sigma_d(g_2) = .420(1), but only by .018.
The second reviewer found the same maxima with other designs and our kernel, .225, .189, .152, .115, .040, -.039 at p = 1600 for alpha = 37.5 to 41, and confirmed two of the values with own code; reviews/review_final_T.md, F2.)

*The limit p -> infinity.* The bound (6') contains log p and grows with p. With (iv) of Sec. 3 it can be written without log p. The largest D(f) in the box is found at a corner (famd.py; 1 + B exp(-u/l) + ... is positive on the whole box and linear in the parameters, and D is quasi-convex in this function): .217, .221, .224 for p = 800, 1600, 3200 and .227 for p -> infinity. With the largest maximum of the three grids at each density, Sigma_d(f) <= M_3(a') + (a'-a) max D gives Sigma_d <= .37 for every member with alpha_d >= 37.5 (two standard errors and the allowance .05 included).
From p = 1600 to 3200 the maxima of B_3 over (F) change by at most .003. (For the 128 designs in the box, one by one, B_3 changes by -.021 to -.003 from p = 800 to 1600 and by -.010 to .000 from 1600 to 3200, at alpha = 37.5 to 42; last lines of famb.py report. This concerns the bound only; it says nothing about the values of the maxima of alpha_d and Sigma_d.) If this convergence continues, no maximizer of Sigma_d in (F) (within this parameter box) is a maximizer of alpha_d for the functions on the circle either. This has the same standing as the extrapolated values 37.59 and .424: it is a numerical extrapolation from three grids.

**6.2 All weights on finer grids.** The theorem, (6) and (6') hold for every p, so the comparison of 5.4 can be repeated at p = 400, 800, 1600 and 3200 with all p/2-d+1 values free. Weights with empty bins matter more there, and both the bound and the largest complexity found grow with p.

*Maxima of B_0.* Largest values found (maskscan.py, runs/rough/mask*.jsonl: random patterns with k empty pairs, k scanned beyond the best value at every density, and soft starts; in brackets the number of ascents). At alpha = 37.6 they are reached with about 2, 9, 26 and 60 to 70 empty pairs. At the last densities only few ascents were made; these entries only serve to end the range of densities:

| p | M_0(37.6) | M_0(38) | M_0(38.5) | M_0(40) | M_0(42) | M_0(44) | M_0(48) | M_0(52) | M_0(56) | M_0(60) |
|---|---|---|---|---|---|---|---|---|---|---|
| 400 | 0.690(4) [268] | 0.653(4) [32] | 0.613(4) [36] | 0.483(4) [36] | 0.312(4) [40] | 0.129(3) [12] | -0.228(4) [14] |  |  |  |
| 800 | 0.935(4) [81] | 0.891(4) [24] | 0.846(4) [30] | 0.711(4) [30] | 0.536(4) [30] | 0.352(5) [9] |  | -0.386(5) [11] |  |  |
| 1600 | 1.220(4) [64] | 1.178(4) [22] | 1.129(4) [20] | 0.999(4) [20] | 0.805(4) [20] | 0.635(5) [6] |  |  | -0.495(5) [12] |  |
| 3200 | 1.527(7) [48] | 1.476(4) [14] | 1.430(4) [12] | 1.300(8) [14] | 1.115(4) [12] |  | 0.543(6) [8] |  |  | -0.572(7) [8] |

There are far too many patterns for an exhaustive search. Two tests indicate that for B_0 the random search is sufficient at the accuracy needed here (for B_3 it is not, see below):

* *Directed search* (maskevol.py). Starting from the best random patterns, single pairs were moved, added or removed, the other bins re-optimized, and the change kept if B_0 grew. After 30 to 60 trials from 8, 5 and 4 starts the values at alpha = 37.6 lie between .679 and .682 (p = 400), .925 and .929 (800), 1.202 and 1.208 (1600), not above the maxima of the random search.
* *Structured patterns* (maskopt.py). For a weight that is constant on its support S let N be the number of wrong positions compatible with all neighbours. Then B_0 = log p - alpha log(p/|S|) - E log(1+N), and N has the mean

       E N = sum_{t != 0} exp( -2 alpha (1 - |S cap (S+t)|/|S|) ) .

  So good patterns have few coincidences with their own translates. We minimized E N over the patterns by simulated annealing, for several numbers of empty pairs, and then optimized all other bins. The largest values, .684(4), .935(4), 1.220(4), 1.522(4) for p = 400, 800, 1600, 3200, exceed those of the random patterns by at most .012. They are included in the tables.

*Maxima of B_3.* B_0 overestimates the complexity of weights with many empty bins: for the pattern with the largest B_0 at p = 3200 the values B_0, B_1, ..., B_5 are 1.53, .62, .11, .02, .01, .01 (optscan.py). So B_3 was maximized as well (ubmax.py, all occupied bins free, explicit part of the gradient; starts without empty bins, with random and with annealed patterns; runs/rough/ub3.jsonl; further evaluations in rs.jsonl and rsopt.jsonl; Newton steps in ub3loc.jsonl):

| p | M_3(37.6) | M_3(38) | M_3(38.5) | M_3(40) | M_3(42) | M_3(43) | M_3(44) | M_3(46) | M_3(48) |
|---|---|---|---|---|---|---|---|---|---|
| 400 | 0.309(8) [14] | 0.274(3) [8] | 0.239(2) [13] | 0.129(2) [12] | -0.022(2) [8] | -0.101(2) [8] | -0.181(2) [7] |  |  |
| 800 | 0.402(1) [17] | 0.366(1) [9] | 0.320(1) [16] | 0.205(1) [15] | 0.038(1) [9] | -0.049(1) [5] | -0.139(1) [5] |  |  |
| 1600 | 0.599(1) [15] | 0.565(1) [6] | 0.518(1) [13] | 0.396(1) [13] | 0.224(1) [11] |  | 0.030(1) [7] | -0.128(1) [4] |  |
| 3200 | 0.821(2) [16] | 0.781(1) [6] | 0.747(1) [14] | 0.622(1) [14] | 0.415(1) [11] |  | 0.267(1) [8] | 0.054(1) [8] | -0.089(1) [8] |

For p = 400 these values are close to those of p = 200 (M_3 = .303 at 37.7 and .140 at 40) and are reached without empty bins (the entry at 37.6 is a single evaluation with a larger error; repeated with more samples it is .302(3)). For p = 800, 1600 and 3200 they are reached with about 16 to 18, 45 and 110 empty pairs at alpha = 37.6 and with fewer at higher density.
Annealed patterns were better than random ones by up to .05; blocks of two to four adjacent empty bins (blockscan.py) were worse. The number k of empty pairs was scanned beyond the best value at every density on every grid (kscan.py; the first scan had stopped too early for p = 400 and 800, and at single densities also later; it was extended twice, code/queue/done/7390_kscan.sh, runs/jobs/jmask7.txt, jmask8.txt, jrough6.txt, log.md, 2026-12-31 15:12 and 17:29 UTC). Two of the densities:

| p | alpha | largest B_3 with k empty pairs, as k: value (N: improved with Newton steps, and with the full derivative for the best k) |
|---|---|---|
| 400 | 37.6 | 0: .303 N, 2: .286, 3: .282, 6: .256, 7: .229, 8: .170 |
| 400 | 40 | 0: .129 N, 1: .116, 2: .108, 3: .100, 6: .049, 7: -.003, 8: -.103 |
| 800 | 37.6 | 0: .291, 7: .304, 9: .312, 12: .334, 14: .357, 15: .359, 16: .389 N, 18: .402 N, 19: .345, 20: .358, 22: .261 |
| 800 | 40 | 0: .119, 4: .120, 7: .127, 9: .135, 12: .158, 14: .175, 16: .205 N, 18: .167, 20: .079, 22: -.082 |
| 1600 | 37.6 | 0: .292, 20: .330, 34: .437, 39: .507, 42: .549, 44: .516, 45: .599 N, 47: .574, 50: .538 |
| 1600 | 40 | 0: .119, 20: .158, 34: .284, 39: .352, 41: .348, 42: .396 N, 45: .359, 47: .314, 50: .206 |
| 3200 | 37.6 | 0: .290, 50: .347, 80: .517, 90: .611, 100: .727, 105: .778, 110: .821 N, 115: .784, 117: .706, 120: .714, 123: .629 |
| 3200 | 40 | 0: .122, 50: .182, 80: .389, 90: .504, 97: .537, 100: .622 N, 105: .589, 106: .552, 110: .537, 115: .438, 120: .319 |

The values without N are end points of the first ascents. Only the best k was improved further (at p = 800, alpha = 37.6 the best two), so a value with N cannot be compared with its neighbours: at p = 3200, alpha = 40 the values for k = 100 and 105 were .590 and .589 before the improvement. (At fixed local average of the weight one empty pair more or less lowers B_3 at alpha = 40, see below.)

The best end points of the first search at alpha = 37.6 (before the extension in k and the Newton steps) were also evaluated with the separate numpy code (bcheck_fine.py, bcheck_more.py): B_3 = .281(4), .373(2), .573(3), .802(6) for p = 400, 800, 1600, 3200, against .284(1), .373(1), .573(2), .798(1) with the C kernel.

The first ascents follow only the explicit part of the gradient, so they stop below the maxima (Sec. 4). They were continued in two stages. First, Newton steps in 9 to 12 smooth directions that resolve the contact peak (localmax.py; two to five steps, the last two or three with a line search along the step, because the full step can overshoot: at p = 3200, alpha = 40 it lowered B_3 from .590 to .568). Second, ascents over all occupied bins with the full derivative of Sec. 4 and a line search on B_3 itself (ubfull.py; two to five steps, until no step gives a gain). (At all densities this was done with the linear extrapolation in eps, see Sec. 4, and at alpha = 40, the density that sets the bounds, again with the better one.) Best end point of the first ascents, evaluated again -> largest value after the Newton steps -> largest value after the ascents with the full derivative:

| p | 37.6 | 38 | 38.5 | 40 | 42 | 43 | 44 | 46 | 48 |
|---|---|---|---|---|---|---|---|---|---|
| 400 | .294 -> .303 -> .302 | .267 -> .274 -> .273 | .232 -> .239 -> .238 | .124 -> .129 -> .128 | -.029 -> -.023 -> -.024 | -.107 -> -.101 -> -.103 | -.185 -> -.181 -> -.182 |  |  |
| 800 | .386 -> .400 -> .402 | .350 -> .362 -> .366 | .307 -> .319 -> .320 | .186 -> .202 -> .205 | .015 -> .034 -> .038 | -.071 -> -.053 -> -.049 | -.157 -> -.140 -> -.139 |  |  |
| 1600 | .574 -> .595 -> .599 | .545 -> .562 -> .565 | .502 -> .512 -> .518 | .375 -> .390 -> .396 | .197 -> .218 -> .224 |  | .018 -> .027 -> .030 | -.156 -> -.133 -> -.128 |  |
| 3200 | .798 -> .821 -> .821 | .763 -> .779 -> .781 | .721 -> .746 -> .747 | .590 -> .621 -> .622 | .409 -> .413 -> .415 |  | .240 -> .264 -> .267 | .050 -> .050 -> .054 | -.113 -> -.094 -> -.089 |

(Every entry is the largest of several evaluations, with errors of about .002 to .003 after the Newton steps and .001 after the second stage; so the third value can lie slightly below the second one.) So the maxima found by the first ascents alone were too low by up to .032, and those after the Newton steps by at most .009 (-.0979 -> -.0891 at p = 3200, alpha = 48, counted from the start weight evaluated again); the improved values are included in the tables. In the second pass at alpha = 40 (full_c_P_40.log) five steps from the end points of the first pass left B_3 between .2043 and .2047 at p = 800 and between .3937 and .3960 at p = 1600, with an error of .0007 for every value. At p = 3200 the pass started again from the weight after the Newton steps: one step raised B_3 from .6137 to .620(1) (mean of 3 evaluations; the first pass had ended at .620), and no further step gave a gain. So to an accuracy of about .001 the weights at alpha = 40 are stationary with respect to the values of the occupied bins. At the other densities the first pass ended in the same way: the last line search along the derivative, as computed there, gave at most .0013(7) (logs full_P_ALPHA.log). The empty bins are wanted: if all of them get a small part of the mean weight of the occupied bins, B_3 falls (reopen.py; p = 800, 1600, 3200). With .001 of it the change is -.0044(2), -.0093(2), -.0144(5) at alpha = 37.6 and -.0045(2), -.0086(2), -.0136(5) at alpha = 40, with .01 it is -.029(1), -.073(1), -.142(2) and -.026(1), -.065(1), -.121(1). (The derivative at an empty bin is not used: it behaves like a multiple of log f there and says nothing about the pattern.)

*What is left in bin-to-bin directions?* rough3.py multiplies all occupied bins except the four next to contact by exp(+-s) with random signs (56 directions). The odd part of B_3 gives sum_a g_a^2 with g_a = dB_3/dlog f_a, the even part T = -tr H; if the n bins did not couple, n sum_a g_a^2/(2 T) could still be gained. With a finite step this estimate counts the term of third order in s as a derivative and can be much too large: after the Newton steps it is .021(4), .081(13), .120(21) for s = .1 and .005(1), .022(4), .027(6) for s = .05 (p = 800, 1600, 3200). The table separates the two (errors from the scatter between the directions):

| alpha = 40 | p = 800 | p = 1600 | p = 3200 |
|---|---|---|---|
| after the Newton steps: 10^4 sum_a g_a^2 from random signs, step .1 | 19.4(3.9) | 45.1(7.0) | 33.6(5.8) |
| after the Newton steps: 10^4 sum_a g_a^2 from random signs, step .05 | 3.2(0.8) | 8.4(1.7) | 4.7(1.1) |
| the same, extrapolated to step 0 from two steps | 5.7(1.3) | 1.7(1.3) |  |
| the same from the derivative | 4.7 | 1.7 | 0.4 |
| gain n sum_a g_a^2/(2 T) with the value from the derivative | .0083 | .0058 | .0023 |
| rise of B_3 found by the second stage | .0048 | .0067 | .0080 |
| after the second stage: 10^4 sum_a g_a^2 from random signs, step .05 | 1.6(0.5) | 2.0(0.8) | 4.8(1.5) |
| the same, extrapolated to step 0 from two steps | 0.3(0.4) | 0.5(0.5) |  |
| the same from the derivative | 0.3 | 0.2 | 0.2 |
| gain n sum_a g_a^2/(2 T) with the value from the derivative | .0006 | .0007 | .0010 |

The rises found by the second stage are of the size that the derivative lets expect (they also contain the four bins next to contact, which rough3.py leaves out). After it the measurement without the derivative finds nothing more: with two errors added at most .003 (p = 800) and .005 (p = 1600) are left in these directions. (At p = 3200 a smaller step would need too many samples.)

The weights after the Newton steps at two densities were evaluated with the separate numpy code as well (bcheck_more.py, runs/rough/bcheck_newton.jsonl): B_3 = .301(3), .398(2), .594(3), .817(2) at alpha = 37.6 and .125(3), .202(2), .392(4), .617(2) at alpha = 40 for p = 400, 800, 1600, 3200, against .301(2), .399(1), .593(1), .817(1) and .127(2), .200(1), .387(2), .613(2) with the C kernel.

What remains is the choice of the pattern of empty bins, which is not exhaustive. Its influence was tested at alpha = 40, the density that sets the bounds, in two ways (runs/rough/pat3.log, swap.log). (i) Patterns annealed for B_0 with different seeds got the same smooth profile (pat3.py); they were also annealed for the densities 20 and 80 instead of 40, i.e. with another weighting of the coincidences. (ii) In the best weight single empty pairs of bins were shifted, exchanged, added or removed, while the occupied bins nearby kept the local average of the weight (swapstat.py, 45 to 60 random changes of each kind, drawn with repetition; the errors of the mean changes, .001 to .002, are common to all changes on one grid). No pattern exceeds the value of the table for alpha = 40, but the profile of the best weight was adapted bin by bin. With the same smooth profile the best other pattern lies +.001(1), -.001(1), +.004(2) above the pattern of the best weight for p = 800, 1600, 3200. An ascent with the full derivative from this pattern at p = 3200 ends at .622(1), the same value as from the pattern used before, .622(1) (full_ann80_3200_40.log; the end point is included in the table). No single change raises B_3 by more than its error:

| B_3 at alpha = 40 | p = 800 | p = 1600 | p = 3200 |
|---|---|---|---|
| 28 annealed patterns, same smooth profile: smallest and largest value | .186, .190 | .388, .391 | .611, .616 |
| scatter between them after subtraction of the noise | .0010 | .0006 | .0002 |
| 14 patterns annealed for the density 20 instead of 40: change of the mean | -.0005 | -.0042 | -.0074 |
| 14 patterns annealed for the density 80 instead of 40: change of the mean | -.0007 | +.0010 | +.0007 |
| pattern of the best weight known before this test, with the same smooth profile | .190(1) | .393(1) | .613(1) |
| best of all these patterns, evaluated again with new seeds | .192(1) | .393(1) | .617(1) |
| best weight, one empty pair shifted by one to three bins: mean change | -.0011 | -.0002 | +.0009 |
| one empty pair exchanged with an occupied pair anywhere: mean change | -.0040 | -.0019 | +.0006 |
| one more empty pair: mean change | -.0289 | -.0130 | -.0011 |
| one empty pair less: mean change | -.0096 | -.0037 | -.0035 |
| largest single change, evaluated again with new seeds | +.0005(7) | +.0002(5) | -.0001(11) |

All bounds for p >= 400 in this document contain an allowance of .05 for every M_3, besides two standard errors (interval.py, function allowance); at p < 400 it is .01 for every M_l with l >= 1. It has to cover better patterns, further local maxima and the steps in k. It is not a proof. The real protection of the comparison is the size of the error that it tolerates, .54, .71, .67, .73 for p = 400 to 3200 (below), more than ten times the measured contributions.

*Comparison* with one diluted flat weight h per grid, 20 % of the bins emptied (p = 200: 15 %, h_.85 of table 5.1). The last column gives the same with a contact peak, i.e. the profile 1 + 2.5 exp(-u/.05), u = (|x|-theta)/theta, with 20 % of the bins emptied (p = 200: f_1 with 15 % emptied). On the finer grids its Sigma_d is larger than that of h by .01 to .05, with fits of degree 2, 3 and 4 alike; it is not used in the comparison.
(Fold runs, 6 overlaps x 3 seeds, runs/rough/final_h.jsonl, final_hfine.jsonl, final_mix.jsonl; bounds from interval.py, with two standard errors and the allowance for M_3 added.)

| p | every weight with alpha_d >= 37.5: Sigma_d <= (l = 0) | the same, l <= 3 | Sigma_d(h) | alpha_d(h) | Q_d(h) | alpha_KS(h) | margin, l = 0 | margin, l <= 3 | with contact peak: Sigma_d, alpha_d |
|---|---|---|---|---|---|---|---|---|---|
| 200 | 0.55 | 0.35 | 0.700(5) | 16.67(2) | 0.90 | 33 | 0.15 | 0.35 | 0.698(10), 16.09(2) |
| 400 | 0.72 | 0.41 | 0.892(5) | 15.32(2) | 0.90 | 25 | 0.17 | 0.48 | 0.936(10), 15.35(2) |
| 800 | 0.96 | 0.50 | 1.147(5) | 16.63(2) | 0.92 | 23 | 0.19 | 0.65 | 1.161(10), 16.39(2) |
| 1600 | 1.25 | 0.71 | 1.406(5) | 17.94(2) | 0.94 | 41 | 0.16 | 0.70 | 1.419(10), 17.68(2) |
| 3200 | 1.56 | 0.96 | 1.622(5) | 19.38(2) | 0.95 | 44 | 0.06 | 0.66 | 1.648(10), 19.00(2) |

(l = 0: from B_0 alone. l <= 3: from B_0 and B_3; for p = 200 from B_1 to B_5.) No weight has alpha_d >= 42, 43, 44, 46, 48 for p = 200, 400, 800, 1600, 3200. With only those maxima that rest on at least six ascents the bounds are .42, .41, .57, .83, .96 instead of .35, .41, .50, .71, .96.

*How wrong could the maxima be?* Suppose that all maxima of the tables, at all densities and also at the end of the range, are too small by the same amount. The range of densities then ends at the latest at log p/D(flat) = 53.1, 58.4, 64.3, 70.5, 76.9, because by (3) no weight has a larger threshold, whatever the maxima are. For a weight with threshold x, (6) from the densities below x, (6') from those above x and Sigma_d <= log p - x D(flat) can all be used. The comparison with h (Sigma_d lowered by two errors) then fails only if this amount exceeds .35, .54, .71, .67, .73 for p = 200, 400, 800, 1600, 3200; with B_0 alone .15, .17, .18, .15, .05, and with the strictly positive weights below instead of h .34, .52, .68, .64, .70 (function common in interval.py). The bounds grow with every maximum, so the comparison holds as long as no single maximum is too small by more than this; it can fail if only some of them are.

*Strictly positive weights.* The comparison does not depend on the zeros of h (Sec. 1). If every zero at an allowed distance is replaced by .001 times the value of the other bins, so that f > 0 at all allowed distances, the folds give (runs/rough/final_eps.jsonl, six overlaps x three seeds)

| p | 200 | 400 | 800 | 1600 | 3200 |
|---|---|---|---|---|---|
| alpha_d | 16.80(2) | 15.47(2) | 16.79(2) | 18.12(2) | 19.58(2) |
| Sigma_d | 0.685(5) | 0.873(5) | 1.123(5) | 1.381(5) | 1.596(5) |
| margin above the bound with B_3 | 0.34 | 0.46 | 0.62 | 0.67 | 0.64 |
| margin above the bound from B_0 alone | 0.14 | 0.15 | 0.16 | 0.13 | 0.04 |

On each of the finer grids g_1 has a threshold above 37.5 (table 6.1), at p = 200 f_1 has; both are strictly positive at all allowed distances. **So on every grid every weight that maximizes Sigma_d, or comes within the margin for l <= 3 of the comparison table (.35, .48, .65, .70, .66), has a threshold below 37.5 and does not maximize alpha_d.** This rests on maxima that only we have searched for (Sec. 8).
With B_0 alone the margin is between .15 and .19 for p <= 1600 and .06 at p = 3200; the maxima found from different patterns scatter by .01 to .02, so at p = 3200 the conclusion should be based on B_3, where the margin is between .48 and .70 for p = 400 to 3200.

*The same without folds.* Both facts about explicit weights can be read off planted runs at fixed alpha (runs/rough/decay_g1.log, holed.log). At alpha = 37.5 the planted start of g_1 decays to the uninformative fixed point on all four grids (after 96, 163, 206 and 214 iterations), so alpha_d(g_1) > 37.5. The planted start of h stays at a fixed point at alpha = 15.5, 17, 18, 20 for p = 400, 800, 1600, 3200, with Sigma = .846, 1.046, 1.388, 1.448; since Sigma decreases along the branch (I1), Sigma_d(h) is at least as large, which exceeds the bounds from B_3 on every grid.

*No bound independent of p.* An interim version claimed Sigma_d <= .34 for all weights with alpha_d >= 37.5 at p = 400 to 3200. That is wrong for the finest grids (at p = 3200 a flat weight with 9 % of its bins emptied at random has Sigma(37.7) = .43), because the ascents had not tried weights with empty bins. In fact the complexity of h grows by .19, .25, .26, .22 per doubling of p from p = 200 to 3200 (with a contact peak it is up to .05 larger on the finer grids, see the last column of the table); it is a lower bound of the largest complexity on the grid.
A heuristic reason: with a random code of the kind described in 5.4 a vertex is frozen once p exp(-2 alpha D) is small, so that to leading order for log p -> infinity log p - alpha D(f) would be (log p)/2 at the threshold. (On the present grids this limit is far away: at the thresholds of h, p exp(-2 alpha_d D) = .026, .019, .015, .013, .010 and log p - alpha_d D = .83, 1.01, 1.25, 1.50, 1.71.) The same growth must be expected for the largest complexity among the weights with alpha_d >= 37.5 (the largest B_3 at 37.6 also grows from p = 800 on). But there is no sign that the two become equal:
at alpha = 37.6 the hard exclusion |x| >= theta uses more than half of D(f) (83, 65, 61, 56 % for the weights with the largest B_3 at p = 400, 800, 1600, 3200), and it does not help to fix a position on the scale of one bin; for the diluted weights with alpha_d = 15 to 20 it uses one third. In the data the difference between Sigma_d(h) and the largest B_3 at alpha = 37.6 is .40, .58, .74, .81, .80 for p = 200, 400, 800, 1600, 3200.
For functions on the circle one needs the growth with the resolution p0 of the pattern at a fixed refinement k = p/p0 of the grid. The second reviewer tested this with own code (one random pattern per p0, 20 % emptied, k = 4): just above the threshold Sigma = .636(5) for p0 = 200 and 1.120(5) for p0 = 800 (reviews/review_final_T.md, F6); for p0 = 400 our fold gives .825(3) (table below, p = 1600). If this growth continues, Sigma_d is unbounded over all bounded functions on the circle and has no maximizer there. This is a conjecture, not a result. The question then has a meaning only on a finite grid (this section) or in families of limited roughness (6.1).

*A fixed pattern has a limit.* The growth comes from patterns that become finer with the grid. Keep the diluted weight of p = 400 as a step function on the circle and refine only the grid (folds, six overlaps x three seeds, runs/rough/final_step.jsonl; statistical errors, other fits move Sigma_d by up to .007, see Sec. 4):

| p | U | alpha_d | Sigma_d | Q_d | alpha_KS |
|---|---|---|---|---|---|
| 400 | 65536 | 15.32(1) | 0.892(2) | 0.904 | 24.8 |
| 800 | 32768 | 17.21(1) | 0.964(3) | 0.928 | 25.4 |
| 1600 | 32768 | 19.08(1) | 0.825(3) | 0.943 | 25.1 |
| 3200 | 16384 | 19.94(1) | 0.709(4) | 0.941 | 25.0 |

From p = 1600 to 3200 alpha_d still increases by .9 and Sigma_d decreases by .12, because the jumps of f (110 on the circle) fix a position more sharply than the grid: the 40 neighbours of a vertex have together about 4400 jumps on the circle, more than there are grid points. At fixed density the values converge: at alpha = 20.5 the planted start stays at a fixed point with Sigma = .453, .580, .595 (+-.002) for p = 1600, 3200, 6400, at alpha = 21 with .312, .457, .476 (two seeds each, runs/rough/plant6400.log).
Since Sigma decreases along the branch, this bounded function on the circle has alpha_d <= 20.5 and Sigma_d of at least about .59 in the limit: a larger complexity than g_2 (.42) at a much lower threshold (g_2: 31.76), while g_1 has alpha_d = 37.59 and Sigma_d = .048.

## 7. Other angles

The contact family (flat weight, contact bins multiplied by A) at two other angles with a discontinuous transition, d = 10 bins per theta (qang.py; six overlaps x three seeds at the two maximizers, one seed elsewhere).

theta = 2 pi/16, p = 160:

| A | U x seeds | alpha_d | Sigma_d | Q_d | alpha_KS |
|---|---|---|---|---|---|
| 1 | 32768 x 1 | 25.359(14) | 0.0454(27) | 0.762 | 28.8 |
| 1.5 | 32768 x 1 | 26.868(9) | 0.0643(21) | 0.812 | 32.4 |
| 2 | 32768 x 1 | 28.033(14) | 0.0967(30) | 0.841 | 36.6 |
| 2.25 | 32768 x 1 | 28.479(19) | 0.1076(25) | 0.856 | 39.0 |
| 2.5 | 32768 x 1 | 28.722(13) | 0.1295(22) | 0.867 | 41.6 |
| 2.6 | 65536 x 3 | 28.808(7) | 0.1368(9) | 0.876 | 42.7 |
| 2.75 | 32768 x 1 | 28.779(16) | 0.1603(18) | 0.884 | 44.4 |
| 3 | 32768 x 1 | 28.451(27) | 0.1987(30) | 0.900 | 47.6 |
| 3.5 | 32768 x 1 | 27.367(23) | 0.2819(47) | 0.902 | 54.8 |
| 4 | 32768 x 1 | 26.140(16) | 0.3405(35) | 0.893 | 63.5 |
| 4.5 | 32768 x 1 | 24.960(13) | 0.3624(37) | 0.880 | 67.8 |
| 4.8 | 65536 x 3 | 24.301(5) | 0.3679(17) | 0.877 | 68.4 |
| 5 | 32768 x 1 | 23.865(13) | 0.3659(55) | 0.872 | 67.5 |
| 6 | 32768 x 1 | 21.840(10) | 0.3275(40) | 0.831 | 60.3 |

theta = 2 pi/30, p = 300:

| A | U x seeds | alpha_d | Sigma_d | Q_d | alpha_KS |
|---|---|---|---|---|---|
| 1 | 32768 x 1 | 58.984(30) | 0.2006(25) | 0.870 | 110.8 |
| 1.5 | 32768 x 1 | 61.752(22) | 0.2312(33) | 0.875 | 124.1 |
| 2 | 32768 x 1 | 63.544(40) | 0.2800(22) | 0.893 | 139.9 |
| 2.25 | 32768 x 1 | 63.847(27) | 0.3176(27) | 0.909 | 148.9 |
| 2.35 | 65536 x 3 | 63.861(18) | 0.3319(9) | 0.914 | 152.7 |
| 2.5 | 32768 x 1 | 63.701(25) | 0.3571(34) | 0.919 | 158.7 |
| 3 | 32768 x 1 | 61.573(35) | 0.4721(30) | 0.926 | 181.4 |
| 3.5 | 32768 x 1 | 58.815(28) | 0.5612(33) | 0.922 | 209.1 |
| 4 | 32768 x 1 | 56.186(27) | 0.6025(35) | 0.916 | 241.9 |
| 4.25 | 32768 x 1 | 54.909(31) | 0.6101(29) | 0.916 | 252.3 |
| 4.4 | 65536 x 3 | 54.173(12) | 0.6089(16) | 0.909 | 255.7 |
| 4.5 | 32768 x 1 | 53.597(87) | 0.6153(64) | 0.904 | 256.9 |
| 5 | 32768 x 1 | 51.382(41) | 0.5886(44) | 0.895 | 253.2 |
| 6 | 32768 x 1 | 46.999(30) | 0.5083(64) | 0.863 | 222.9 |

Positions of the maxima (contactmax.py, spread over all acceptable fits included; at least +-.05 is quoted because the scan in A is coarser here): alpha_d at A = 2.65(5) and Sigma_d at A = 4.8(2) for theta = 2 pi/16; alpha_d at A = 2.31(5) and Sigma_d at A = 4.3(2) for theta = 2 pi/30. As at theta = pi/10, the contact factor that maximizes Sigma_d is 1.8 to 1.9 times the one that maximizes alpha_d.

*All weights.* The argument of 5.4 with two densities each (maskscan.py; runs/rough/mask160.jsonl, mask300.jsonl) and one diluted weight each (runs/rough/final_ang.jsonl):

| theta | p | alpha | M_0, no empty bin | one empty pair | two empty pairs | diluted weight: allowed fraction | alpha_d | Sigma_d | alpha_KS | with f > 0: alpha_d | with f > 0: Sigma_d |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 pi/16 | 160 | 28.7 | 0.410(2) | 0.385(3) | 0.259(2) | .75 | 10.22(2) | 0.628(5) | 19 | 10.31(2) | 0.616(5) |
| 2 pi/16 | 160 | 36 | -0.346(3) |  |  |  | | | | |  |
| 2 pi/30 | 300 | 63.7 | 0.579(4) | 0.521(3) | 0.338(2) | .90 | 27.36(2) | 0.940(5) | 59 | 27.60(2) | 0.922(5) |
| 2 pi/30 | 300 | 80 | -0.327(2) |  |  |  | | | | |  |

By (6), every weight with alpha_d >= 28.7 has Sigma_d <= (36/28.7)(.414) = .52 at theta = 2 pi/16, and every weight with alpha_d >= 63.7 has Sigma_d <= (80/63.7)(.587) = .74 at theta = 2 pi/30. (The second density only serves to end the range. With the end log p/D(flat) = 40.1 and 87.2, which follows from (3) alone, one maximization is enough and the bounds are .58 and .81.) The diluted weights have Sigma_d = .628(5) and .940(5). With .001 of the other values instead of zero at the distances emptied in the diluted weights (mkeps.py; runs/rough/final_epsang.jsonl; last two columns), so that f > 0 at every allowed distance, they have Sigma_d = 0.616(5) and 0.922(5) at alpha_d = 10.31(2) and 27.60(2), still above these bounds. The weights with A = 2.6 and A = 2.35 have thresholds 28.81(2) and 63.86(3).
So the maximizers of Sigma_d and of alpha_d differ at these angles as well. (The maximization of B_0 was made from fewer starts here than at theta = pi/10: 6 to 10 ascents for each number of empty pairs, two at the upper density. None of the runs of this section has been repeated by a reviewer, see Sec. 8.)

## 8. What is proved, what is numerical, what is open

* *Proved* for the m=1 cavity recursion (R) with p states: the theorem of Sec. 3, i.e. Sigma(alpha;f) <= B_l(alpha;f) for all weights, with the explicit form (3), the lower bound (3'), the density inequality (4) and the consequences (6) and (6'). The ingredients were also checked by exact enumeration.
* *Derived at the usual level of rigor of the cavity method* (differentiability of the fixed point in alpha and f is assumed): (I1), (I2), (G1), (G2), (A), (N), (C). They explain the mechanism and give search directions; the conclusion does not depend on them. (Only the variants "without folds" below and in 6.2, which are cross-checks, use (I1).)
* *Numerical, population dynamics:* alpha_d and Sigma_d of all explicit weights.
* *Numerical, explicit function:* the maxima of B_0 over all weights (and of B_l, l >= 1, by population dynamics). That the maximum found at p = 200 is the global one is supported by 294 ascents, 259 of them from the boundary of the small balls around the flat weight outside which B_0 is below the levels given in Sec. 5.4 (37 of these with empty bins), by more than 300 random patterns of empty bins, by the concavity of B_0 along the segments across the ball at alpha = 38.9,
  by the stationarity test and by the first reviewer's own code at alpha = 39.0; it is not proved. A one-sided test for l = 3 comes from weights that had no part in the search: all 309 members of the four-parameter family with alpha_d >= 34 lie below M_3(alpha_d), by at least .014 (5.3). It covers only smooth weights without empty bins at densities up to 39.0, and it could only have shown a maximum found too low by more than .014 to .06. On the finer grids and at the other angles the search is smaller (numbers of ascents in the tables of 6.2 and in Sec. 7).

What each conclusion rests on:

* *Item 1 of Sec. 0 and the values of g_1 and g_2 in item 2:* on fold runs of explicit weights only, not on the theorem. At p = 200 the values of the explicit weights were confirmed by planted runs at fixed alpha, by an independent code and by the first reviewer's own code; in the continuum family by two discretizations, three population sizes, grids up to p = 3200 and planted runs at fixed alpha on three grids (6.1). The values at p -> infinity are extrapolated from p = 800, 1600, 3200. The statements on the searches over the two parameter boxes rest on single folds of 615 and 540 members, on surfaces through them and on direct runs of the best candidates (5.3, 6.1). The statement on the maxima of (F) at p = 1600 rests on the direct runs of 20 weights and, for all other members, on a linear model of the change between the two grids (6.1). These statements have only the checks named below.
* *The statement about the maximizers of (F) in item 2:* in addition on the theorem and on the maxima of B_3 over the four-parameter box at p = 800, 1600 and 3200 (Sec. 6.1). For p -> infinity it also rests on the extrapolation of these maxima.
* *Item 3 at p = 200:* on the theorem, on alpha_d(f_1) > 37.5 (38.51(2)), on Sigma_d(h_.85) = .700(5), and on M_0(37.6) < .655 and M_0(45.5) < 0 (values found: .529(4) and -.126(3)). The limit .655 comes from (6) and (6') together (Sec. 5.4); with (6) alone it is .57. So the true maximum of B_0 at 37.6 would have to exceed the value found by more than .11 (with (6) alone by more than .03), with two standard errors of both numbers already deducted, to spoil the conclusion drawn from B_0. With the deeper bounds the comparison holds as long as no maximum is too small by more than .35.
* *Item 3 on the finer grids:* on the same facts for alpha_d(g_1) and Sigma_d(h), and on the maxima of B_0 or, better, of B_3, with the margins given in the table of 6.2. At p = 3200 the margin from B_0 alone is only .06, so there the statement rests on B_3. The comparison holds as long as no maximum, including those that end the range of densities, is too small by more than .54, .71, .67, .73 (p = 400, 800, 1600, 3200; Sec. 6.2); with the strictly positive weights .52, .68, .64, .70. It can fail only if at least one maximum is. For comparison: Newton steps raised the end points of the ascents by at most .032, the ascents with the full derivative by at most another .009 (densities in 6.2), other patterns of empty bins by at most .0005(7) for single changes and .004(2) for other patterns with the same smooth profile, and the extension of the search over the number of empty pairs raised no entry by more than .017.
* *Item 3 without folds (p = 200):* the two facts about explicit weights can also be read off planted runs at fixed alpha. At alpha = 38.46 the planted start of f_1 decays to the uninformative fixed point, so alpha_d(f_1) > 38.46. At alpha = 17.0 the planted start of h_.85 converges to an informative fixed point with Sigma = .633(1) (.641(4) with the independent numpy code). Sigma decreases with alpha along the branch (I1), so Sigma_d(h_.85) >= .63, above the bound .55.

Open points:

* *Review of the numerics by others:* incomplete. Reviewed during the run, by fresh-context AI agents of the same model (not independent), with own code: item 1 of Sec. 0 without the search over the parameter box, and the maximum of B_0 at p = 200 for three densities, .449(2), .407 to .413, .251(3) at alpha = 38.51, 39.0, 41.0 (reviews/review_M2.md [not included]; here .448 by interpolation, .409(1), .247(1)); the theorem and the inequalities, the complexity of h at one density on each of the five grids, its threshold at p = 200, B_3 of the best weights found until then at p = 800 and 3200, and B_3 at the best points of the family (F) for p = 1600 and 3200 (reviews/review_final_T.md; the search over (F) was repeated there with other designs on these two grids, but with our kernel for B_3).
  The third review (reviews/review_corrections.md) derived the theorem and all inequalities again, checked step (f) by exact enumeration, and recomputed the bounds, margins and tables from the stored data. Two further checks covered only what had changed after the third review: the corrections, (iv) of Sec. 3, the bound for (F) without log p, the tolerated errors and the agreement of all numbers with the tables (reviews/review_last_changes.md); then the full derivative of Sec. 4, whose formula was derived again and tested with own exact calculations, and the statements on the search in 6.2, compared with the stored data (reviews/review_final_text.md). Three last checks covered only the searches over the two parameter boxes (5.3, 6.1; reviews/review_box_search.md), then the runs of the other candidates at p = 1600 and the planted runs (6.1; reviews/review_finer_grid.md), and then the 225 runs made after that (five members with large predicted values at p = 800 and 1600, nine added points of one candidate at p = 800, two candidates at p = 3200) with the text on them (6.1, two places in Sec. 4; reviews/review_last_runs.md): the tables and the direct runs were recomputed from the stored data with own code; in the first two of these checks the selection rules were recomputed too, and own surfaces were fitted. None of these six made new simulations or a new search for the maxima of the bounds. Not repeated by anybody else:
  (a) the *search* for the maxima of B_0 to B_5 over all weights, apart from the three cases just named. This matters most, because an earlier search on the finer grids missed the weights with many empty bins (Sec. 6.2);
  (b) the threshold runs of g_1 and g_2 on the finer grids (the reviewers only checked that the tables and the extrapolation follow from the raw data), those of the other candidates of (F) at p = 800, 1600 and 3200, and the planted runs of g_1 and g_2 (6.1; here too only the evaluation was checked);
  (c) the runs at the other angles;
  (d) the folds of h for p >= 400, i.e. alpha_d(h) and Sigma_d(h) in item 3 of Sec. 0. (For the comparison the values of the second reviewer are enough: Sigma = .851(3), 1.051(5), 1.382(6), 1.584(6) at alpha = 15.5, 17, 18, 19.5 for p = 400, 800, 1600, 3200. Sigma decreases along the branch (I1), so these are lower bounds of Sigma_d(h), and they lie above the bounds of item 3.);
  (e) runs and scripts made after the second review: B_3 over (F) at p = 800 and at alpha = 42, the folds of the strictly positive weights, the extended search over the number of empty pairs, the Newton steps at the densities other than 37.6 and all those with a line search, the full derivative (Sec. 4) and the ascents with it, the tests of other patterns and of the empty bins (6.2), the runs of the searches over the whole parameter boxes of the two four-parameter families (5.3, 6.1), and the scripts blx.c, fullgrad.py, fullgrad_small.py, fullgrad_eps.py, check_fullgrad.py, ubfull.py, reopen.py, rough3.py, pat3.py, pattern.py, swapstat.py, famd.py, kscan.py, contactmax.py, mkstart5.py, bcheck_more.py, boxfit.py, boxtop.py, boxjobs.py, boxfiner.py, fitdeg.py, the functions common of interval.py and boxtab, finer, finest and brackets of soltables.py, and the changes of surf.py and figure.py made for these searches. (The check in review_final_text.md verified the formula of the full derivative and analysed the stored data of the ascents and of the pattern tests again; it did not repeat the runs. The extrapolation in eps was corrected, and the ascents at alpha = 40 repeated, only after this check.) (For the strictly positive weights on the finer grids there is an indirect check: the second reviewer found, with own kernel, Sigma = .868(4), 1.077(5), 1.267(5), 1.484(5) at alpha = 15.5, 17, 18.5, 20 for p = 400, 800, 1600, 3200. Together with the folds of Sec. 6.2 this gives slopes between .14 and .30 per unit of alpha, below D(f) = .32 to .33, as (4) requires.)
  A planned numerical review during the run did not complete. (Note added in the preparation of this submission: after the run, our deep review (a fresh-context AI agent, Claude Opus 5.5) recomputed with separately written code the folds of f_1 and f_2 at p = 200 and of g_1 and g_2 at p = 400, the maxima of B_0 at p = 200, the values of the stored best weights of B_0 at p = 400 to 3200 and their local stationarity at p = 400 to 1600, and it re-ran the pipeline of Sec. 10 from a clean copy; it did not repeat the searches for the maxima of B_3 at p >= 400, the runs at the other angles, or the folds at p >= 800; see the README of these materials.)
* *Not determined:* the exact maximizers over the whole class. fa4 is only the best alpha_d in a four-parameter family (on the constraint alpha_KS >= 1.05 alpha_d), and the diluted weights are single random patterns, not optimized. Better weights can only have larger alpha_d or larger Sigma_d, which strengthens the conclusion.
* *All bounded functions on the circle.* The growth with p of the largest complexity found (6.2) suggests that Sigma_d is unbounded in this class, so that it has no maximizer there; its supremum among the weights with alpha_d near the maximum may be infinite too. This is an extrapolation from p <= 3200 with a heuristic argument, not a proof. The continuum result is therefore stated for the family (F), and the result for all weights for finite grids. This is the second reason, besides the maxima of the bounds that were found by numerical search and are not certified, why only a partial result is claimed.
* *Not covered:* the singular limit of contact spikes with p -> infinity at fixed spike weight.
* The statements concern the rotationally invariant m = 1 cavity description, as asked. No statement is made about sampling algorithms or about crystalline states.

## 9. Relation to the sources

* arXiv:2109.13645 (Cavaliere, Lesieur, Ricci-Tersenghi) poses the question: "we lack a physical intuition (not to mention a rigorous proof) supporting the fact that the interaction f [...] for which alpha_d(f) has its maximum should coincide with the function f for which also Sigma(alpha_d(f);f) has its maximum."
  It calls its alpha_d^opt = 37.71(1) "a lower bound to the actual optimal threshold". We reproduce this value and find that the two maxima do not coincide.
* arXiv:2303.14879 estimates 37.71(1) "as the maximum for alpha_d in the space of functions f(x)". Within the same p = 200 model f_1 (alpha_d = 38.51(2), alpha_KS/alpha_d = 1.75) and fa4 (39.01(2), on the imposed constraint alpha_KS >= 1.05 alpha_d) have larger thresholds.
* The published weight is, within errors, the maximizer of Sigma at fixed alpha (at alpha = 38.6: .233(2) against the maximum .234(1), Sec. 5.4), as its construction intends. It maximizes neither Sigma_d nor alpha_d.
* The explicit bound (3) was found twice in this project: first by the fresh-context reviewer of a first version (from the chain rule of the entropy, reviews/review_M2.md [not included], finding 3), and shortly afterwards, independently, as the case l = 0 of the theorem.
* The monotonicity argument behind the theorem is known in coding theory for binary codes: arXiv:1309.7543 (Kumar, Young, Macris, Pfister) derives the same form of the directional derivative of the potential functional and uses degradation to fix its sign. The version for Z_p-valued variables
  with a general weight, and its use as a bound for all weights, were worked out here.
* Biases that raise alpha_d have been optimized in other models: bicoloring of random hypergraphs (arXiv:1811.01680 with one parameter, arXiv:2007.10303 with up to three) and hard spheres in infinite dimension (arXiv:1802.05349, over the interaction potential). These works maximize alpha_d only (relevant passages read, not the full papers).
  arXiv:1811.01680 also plots, for k = 5, the complexity against the bias at three fixed densities; it decreases while the bias grows towards the value with the largest alpha_d. This is a trade-off of the same kind, seen at fixed density; the maximizers of Sigma_d and of alpha_d are not compared there.
* arXiv:2504.11174 cites 2109.13645 only as evidence that reweighting moves alpha_d.
* Searches (arXiv; the citing papers listed by Semantic Scholar, 8 for 2109.13645 and 3 for 2303.14879, read as abstracts; last pass 2027-01-01 02:12 UTC) found no comparison of the two maximizers. (Note added in the preparation of this submission: our deep review read, on 2027-01-01, the abstracts of the 10 citing works of 2109.13645 and of the 7 of 2303.14879 that OpenAlex lists; none compares the two maximizers.)

## 10. Reproduction

Requirements: Python 3 with numpy and scipy (matplotlib for the figure) and a C compiler. Tested with Python 3.12.16, numpy 2.2.6, scipy 1.15.3, matplotlib 3.11.2, ziglang 0.17.1 on x86-64 Linux. All commands are run inside `solution/code`; raw data are in `solution/runs`, job lists of the larger campaigns in `solution/runs/jobs`. `solution/code/INDEX.md` says what each script is for, `solution/runs/INDEX.md` which data belong to which section.

    cc -O3 -ffast-math -march=native -shared -fPIC -o libpd.so pd.c -lm      # or: python3 -m ziglang cc ...  (pip install ziglang)
    cc -O3 -ffast-math -march=native -shared -fPIC -o libbl.so bl.c -lm
    cc -O3 -ffast-math -march=native -shared -fPIC -o libblx.so blx.c -lm
    cc -O3 -march=native -shared -fPIC -o libmc.so mc.c -lm
    python3 bound0.py 39.0 1 16384 60 0.4 1 out_bound0.jsonl    # < 1 minute, numpy only: maximum of B_0 over all weights at alpha = 39.0
    python3 quick_check.py 16384 8                       # about 1 minute on 8 cores: alpha_d and Sigma_d of the flat weight, f_1, f_2, fa4, fS and h_.85
    python3 soltables.py ../runs tables_out              # the tables of Secs. 0, 5, 6 and 7 from the stored raw data, row by row as printed here (one file per table)
    python3 surffit.py ../runs/surf3_a.jsonl alpha ; python3 surffit.py ../runs/surf_s_all.jsonl sigma    # < 1 minute each: the two rows of the table in 5.3
    python3 csurffit.py ../runs/csurf_a.jsonl alpha ; python3 csurffit.py ../runs/csurf_s.jsonl sigma     # the same for the first table of 6.1
    python3 contactmax.py ../runs                        # positions of the maxima in the contact family with the spread over all acceptable fits (5.2, 7)
    python3 tables.py ../runs                            # listing of all fold fits and stored maxima, with more digits
    python3 interval.py ../runs                          # bounds (6), (6') for all weights from the stored maxima, all grids and angles, the end of the range, and the bounds from well-searched densities only; one statement: interval.py ../runs 200 38.9 0
    python3 figure.py ../runs ../tradeoff                # the figure
    python3 check_bound.py ; python3 check_identity.py   # exact-enumeration checks
    python3 check_fullgrad.py                            # exact test of the full derivative of B_l (Sec. 4; < 1 minute)
    python3 check_convex.py                              # step (f) of the theorem: E g decreases under the law Pbar_l, not under P_l (10 s)
    python3 famb.py report ../runs/famb.jsonl            # bound for every member of the family (F) from the stored evaluations (6.1)
    python3 famd.py ../runs                              # the same bound without log p, for p -> infinity (6.1)
    python3 kscan.py ../runs                             # largest B_3 for every number of empty pairs (6.2)
    python3 fullreport.py ../runs                        # lower branch and area rule from the stored curves

Single measurements (all scripts print their usage in the first lines; they append to their output file, so use one file per command as here):

    python3 qrun.py f1 c=2.5 200 0.89 39 131072 14 24 1 out_f1.jsonl       # one overlap point of alpha(Q), Sigma(Q) for f_1
    python3 mkfinal.py 131072 24 out_fold.jsonl 1 | grep "^f1 " | xargs -P 6 -L 1 python3 qrun.py ; python3 qfit.py out_fold.jsonl    # the fold of f_1 from six overlaps and one seed; qfit.py fits parabolas, the tables use cubics and three seeds (soltables.py), so the last digit can differ
    python3 mkfinal.py 131072 24 out_table51.jsonl 3 | xargs -P 16 -L 1 python3 qrun.py                 # table 5.1
    python3 ubmax.py 200 39.0 3 2.5 32768 50 0.4 1 out_ubmax200.jsonl            # maximum of B_3 over all weights
    python3 blib.py c=2.5 200 39.0 4 131072 4                           # B_0..B_4 of one weight
    python3 maskscan.py 37.6 random 2 0 12 out_mask.jsonl                    # maximum of B_0 with 2 pairs of bins emptied (12 random patterns); "soft" instead of "random": all bins free; "... out_mask.jsonl 1600 4096 30": p = 1600
    python3 maskopt.py 1600 37.6 26 1 200000 4096 30 out_maskopt.jsonl          # annealed pattern with 26 empty pairs at p = 1600, then ascent of B_0 (6.2); optscan.py, mkstart5.py: B_3 of such weights and starts for the next line
    python3 ubmax.py 1600 37.6 3 ../runs/rough/so3_1600_0.npy 16384 35 0.4 1 out_ubmax1600.jsonl 32768 3   # ascent of B_3 from a weight with empty bins (mean degree above 90: set BW=256)
    python3 holed.py 200 .85 1 16384 40 16.5 17.0                       # diluted weight, planted start at fixed alpha: B_l and vertex entropy along the iteration
    python3 qrun.py h85 file:../runs/rough/h85_p200.npy 200 0.9 16.8 131072 16 24 1 out_h85.jsonl   # one overlap point of the fold of h_.85
    python3 ballsearch.py 38.9 .425 white 1 4096 40 out_ball.jsonl           # ascent of B_0 from one point on the boundary of the critical ball (5.4); segball.py: B_0 along the segment from there to the maximizer
    python3 localmax.py 200 39.0 3 0 32768 4 1 8 out_localmax.jsonl              # Newton step for B_3 in 9 smooth directions (4.)
    python3 fullgrad.py 800 40 3 16384 30 15 .5 ../runs/rough/rough3.jsonl ../runs/rough/ub3.jsonl ../runs/rough/ub3loc.jsonl    # full derivative of B_3 against finite differences in 56 random directions (Sec. 4, test (i), p = 800; half a minute on 15 cores)
    LABEL=localmax GM=4 python3 ubfull.py test 800 40 3 16384 15 15 .5 ../runs/rough/ub3.jsonl ../runs/rough/ub3loc.jsonl    # derivative of B_3 along its own parts, predicted and measured (table in Sec. 4; 2 minutes on 15 cores)
    python3 ubfull.py 400 40 3 8192 8 2 8 .5 3 out_full.jsonl ../runs/rough/ub3.jsonl ../runs/rough/ub3loc.jsonl    # ascent of B_3 over all bins with the full derivative (6.2)
    python3 fixa.py 38.6 wild:1 out_fixa.jsonl 16384 75 3 1 200 weak         # ascent of Sigma(38.6;.) on the fixed point from a structured random start
    python3 surf.py ...                                                 # designs of the response surfaces at p = 200 (5.3)
    python3 csurf.py ...                                                # the same for the continuum family (6.1)
    cat ../runs/box/csurf_box.jsonl ../runs/box/top_a.jsonl ../runs/box/top_s.jsonl > out_box.jsonl ; python3 boxfit.py out_box.jsonl ../runs/csurf_a.jsonl ../runs/csurf_s.jsonl out_boxfit.json    # maximizers over the whole box of (F) from all 540 members (6.1; about 2 minutes on one core)
    cat ../runs/box/surf_box.jsonl ../runs/box/top200_a.jsonl ../runs/box/top200_s.jsonl > out_box200.jsonl ; python3 boxfit.py out_box200.jsonl ../runs/surf3_a.jsonl ../runs/surf_s_all.jsonl out_boxfit200.json p200    # the same for the four-parameter family at p = 200 (5.3). queue/done/7394_box200.sh is the record of all steps of this search; it is not meant to be run again
    python3 csurf.py out_csurf.jsonl 15 16384 23 800 0.05 3.2 13.0 -0.3 1.6 -0.6 0.3 -0.1 0.1 0 34.0    # 15 members spread over the whole box (240 in the text; 1.5 minutes on 15 cores)
    python3 boxtop.py out_top.jsonl sigma .415 15 16384 32 ../runs/box/csurf_box.jsonl ../runs/csurf_a.jsonl ../runs/csurf_s.jsonl    # 15 members where a fit predicts Sigma_d >= .415 (60 in the text); alpha 37.2 60 16384 31: the same for alpha_d
    python3 boxjobs.py ../runs/box/boxfit2.json out_boxfold.jsonl 3 | grep "^s4 .* 65536 40 60 1 " | xargs -P 6 -L 1 python3 qrun.py ; python3 cont_report.py out_boxfold.jsonl    # direct run of one candidate, first seed (without grep: all 12 candidates, 40 minutes on 16 cores; the three members added after the review: runs/box/boxextra_jobs.txt)
    python3 boxfiner.py ../runs    # change of alpha_d and Sigma_d of the 20 weights of (F) run directly, from p = 800 to 1600, and the linear model (6.1; the runs: runs/box/boxfold1600_jobs.txt, boxpred_jobs.txt; at p = 3200: boxfold3200_jobs.txt)
    python3 fitdeg.py ../runs    # effect of the fit (parabola, quartic, cubic without the outer overlaps) on every threshold and complexity of the tables (Sec. 4) and on two small differences in 6.1 (1 second)
    python3 mkcont.py g1 "cont:5.827,-0.286,-0.581,0.014,0.05" 38.3 0.902 800 65536 3 40 60 out_g1.jsonl | xargs -P 16 -L 1 python3 qrun.py ; python3 cont_report.py out_g1.jsonl
    python3 famb.py 1600 39 3 16384 128 64 1 14 out_famb.jsonl ; python3 famb.py report out_famb.jsonl    # largest B_3 over the parameter box of (F) at one density (1.5 minutes on 14 cores)
    python3 mkeps.py ../runs/rough/h85_p200.npy .001 e001.npy ; python3 qrun.py e001 file:e001.npy 200 0.9 16.9 131072 16 24 1 out_e001.jsonl    # strictly positive version of h_.85, one overlap point
    python3 decay2.py fa4 file:../runs/fa4.npy 200 38.95 65536 900 31   # standard method: planted start at fixed alpha (for g_1 and g_2: runs/rough/decay_g_jobs.txt)
    python3 indep.py 2.5 39.0 20000 130 70 1                            # independent numpy implementation of (R)
    python3 mcrun.py c=2.5 34.0 5000 24000 11                           # Monte Carlo on a planted graph
