> **Header added for the submission.** AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. This file is a review written by one of them, the run's file. The container path of the run folder was removed in 2 place(s), so that the paths are relative to the run folder, which is this materials folder; nothing else was changed. It refers to the text as it was at the time of the report (section, line and equation numbers may have changed since), and it may name files of the run folder that are not in these materials (`plan.md`, `log.md`, `status.json`, `scratch/`, `sources/`). The session of the subagent is in `trace/subagents/` (see `reviews/README.md`).

---

# Review of Proposition 4.4, Step 4, items (4d), (4e), (4f), (4g)

Fresh referee, 30 Dec 2026, 22:01 - 22:44 UTC. Text: `solution/parts/04_lower_b.md`, version of 22:36:35 (md5 647a25b5...); it is identical with Section 4 of `solution.md`, where line numbers are larger by 379.
I started with the version of 21:59 (md5 567bb7b5...). At 22:36 the author applied presentation changes suggested by the referee of part 1. I re-read lines 227-300 of the new version: in (4d)-(4g) one sentence is different (line 278),
in (4a)-(4c) explanations were added (D^b as interior of the closure, the wedge at dV, the parity of the density of m_f, the competitor u-v, the maximum principle on S_sigma); they are right, and nothing that I use has changed. Line numbers below refer to the new part file.
Scripts and outputs: `reviews/nosphere_checks_2/`.

## Verdict: **correct** (for the part (4d)-(4g))

I found no error of grade (A) and no gap of grade (B). The estimates (4.12), (*) and the contradiction 0.182 s < 0.2244 s are right. There is some room: with the text's bound for the integral, (4g) works for every rate
constant > 0.81 in (*) instead of 1.46 (> 0.71 with the exact integral of w^p). So a factor 2 in (4.12) or in the term 2 pi of q_i would just destroy the computation as it is written, and I tested exactly these factors: they are right
(equality in (4.12) in two explicit examples, one of them with m_i = 2; agreement to 3 digits or better with the exact quadratic form (4.7) for discs and for annuli in curved metrics). All remarks below are of grade (C).

## Findings

**(A)** none. **(B)** none.

**(C1), line 278:** "The formulas (4.6), (4.7) are sums of a term on W and of one term for each boundary curve; so they hold for each single sheet, with the angle that belongs to each curve." This is the only place in my part where a reviewed statement is used outside its literal hypotheses: Step 2 states (4.6), (4.7) for a
minimizer Omega with ONE constant angle gamma_S on S_sigma, while a sheet of Sigma_i is only locally the boundary of a minimizing set and can have two different angles. The use is legitimate. (The first version had no comment here; the new sentence settles the additivity.) One fact is still not said: for the second type the angle is measured on
the OTHER side of the same sheet. Add: "They use only that the sheet is minimal and obeys Young's law, and they do not change if the set is replaced by its complement (gamma -> pi - gamma, N -> -N, phi -> -phi; sin gamma, k_g and H_{S_sigma} stay the same)." Proof under Question 2.

**(C2), line 277:** "the integer-valued function, supported between Gamma_0 and psi_tau(Gamma_0), for which m_{f_tau} is the image of m_f". Existence is not explained. With the vector field xi of the flow,
M_t := psi_t(Gamma_0) and its transported unit normal N_t, it is h_tau := - int_0^tau <xi,N_t> H^2|_{M_t} dt, that is h_tau(x) = -(number of times t in (0,tau) at which M_t passes x, counted with the sign of <xi,N_t>)
for a.e. x (area formula); D h_tau = (psi_tau)_#(N_0 H^2|_{Gamma_0}) - N_0 H^2|_{Gamma_0} because Gamma_0 is closed. This needs a co-orientation of Gamma_0, not an orientation of X.

**(C3), line 272:** "for almost every (lambda,mu) in (0,1)^2 both of them have a second-order expansion". One line on measurability is missing: g is concave, hence continuous on (0,1)^2, so the exceptional set is Borel
(the difference quotients can be taken over rational h), and its sections are null sets; or quote Alexandrov's theorem for the jointly concave g.

**(C4), line 270:** "any two of the Delta_j are disjoint or nested". For disjoint closed curves on a sphere there is a third case, Delta_i u Delta_j = S_sigma. It is excluded by |Delta_i|+|Delta_j| < 1 < |S_sigma|. Say so.

**(C5), lines 288, 293-295:** "(*) gives s^+ <= ...". s^+ is only monotone; it can jump, and it does in the example `c8`/`c9`, where at some lambda < 1 the discs are replaced by a closed sphere. Say that for a nonincreasing function log s^+(b) - log s^+(a) <= int_a^b (log s^+)' dlambda,
so jumps and singular parts have the good sign, and that there is nothing to prove after the first zero of s^+.

**(C6), line 285:** "for almost every lambda" can be "for every lambda". It would help to say in which order mu is chosen: the set of mu for which (4.12) fails on a set of lambda of positive measure is a null set (Fubini);
the set of mu with int(-d^2g/dmu^2)dlambda <= mean value has positive measure (Tonelli); take mu in the second and not in the first set.

**(C7), line 300 and `checks/check_contact.py`:** The script checks the numbers of (4d)-(4g), all of them, in the right direction, and passes. It does not test (4.12), nor a surface with boundary curves of both types; the text does not claim this,
but a reader may think so. My scripts `c2`, `c3`, `c6`, `c7`, `c10` do it and can be cited.

## Own derivations

Facts of (4a)-(4c) that are used below, and that I read and re-derived where indicated: |𝒞| <= |𝒲| <= 2 eta s + delta_sigma; |D^#| < s/37; f_0 = 1_{F_0} gives m_{f_0} = N H^2|_𝒞, s^+(f_0) = |D^♭| <= 38s/37, s^-(f_0) = 0;
existence of minimizers for lambda, mu < 1; m_f = sum m_i N H^2|_{Sigma_i}; at a boundary point of Sigma_i all m_i sheets have the same type; the traces D_k = {f >= k} n S_sigma, k >= 1, are bounded exactly by the type + curves.
The third inequality of (4.11) I re-derived: with "+" = symmetric difference, Gamma^♭+Gamma^# = D+𝒲+(T' \ dOmega) = dOmega+T', dF_0 = Gamma^♭+Gamma_0, dY = S_sigma+T', so Gamma_0+dF+Gamma^# = S_sigma+d(Y+Omega+F_0+F), whose area is >= A_sigma;
|Gamma^#| <= (|T'|-t)+|𝒲|+|D^#| and t >= (1-2 eta)s give P_11 >= (1-4 eta_1-1/37)s-2 delta_sigma = 0.96797 s - 2 delta_sigma. This holds for every integer-valued f, with multiplicities, because an odd jump has modulus >= 1
(on Gamma_0 the density of |m_f| is |1+jump|, which is >= 1 when the jump is even).

### Question 1: (4d)

* s^+(f) = int f^+ = sum_{k>=1} |{f >= k} n S_sigma| = sum |D_k| (layer cake for integer values).
* Near a curve c of d^+Sigma_i the function f jumps from j to j+m_i with j >= 0 (if the jump passed 0, a sheet of type + and one of type - would have a common point on S_sigma, which (4c) excludes). So c is in dD_k for exactly the m_i values k = j+1,...,j+m_i:
  sum_k sum_{c in dD_k} l(c)^2 = sum_i m_i sum_{c in d^+Sigma_i} l(c)^2 <= sum_i m_i (l_i^+)^2.
* Long curves: one c with l(c) > 1/2 gives right side > 1/4 > 3 pi 1.5 A_0 = 1.42e-8. If the squares for one k add up to >= 1, the same.
* Otherwise let Delta_j be the side of c_j with the smaller area (this settles "curves whose disc contains most of S_sigma"): |Delta_j| <= l(c_j)^2/(3 pi), sum_j |Delta_j| < 1/(3 pi). Two such discs are disjoint, nested, or cover S_sigma; the last is impossible, 11.9 > 1 (C4).
  The maximal ones are disjoint closed discs, so the complement U in the sphere is connected, |U| > 10.9, U n dD_k = empty; so U is in D_k or disjoint from D_k, and |D_k| <= s^+ <= 1.5 A_0 excludes the first. Nested curves only make the estimate less sharp. If dD_k is empty, U = S_sigma and D_k = empty.
* Summing over k is harmless, all terms are nonnegative. Here S = S^2 is used; nothing about X is used. **(4d) is correct in every case.**

### Question 2: (4e)

*g.* For fixed f, P_{lambda,mu}(f) is affine in (lambda,mu) with coefficients s^+(f), s^-(f) >= 0. So g is jointly concave and nondecreasing, 0 <= g <= P(f_0) < infinity. A concave function of one variable has a second-order expansion at almost every point; g is continuous, so the set of bad (lambda,mu) is Borel and has null
sections, hence measure 0 (C3). If f is a minimizer at (lambda,mu), then g(lambda',mu') <= g(lambda,mu)+(lambda'-lambda)s^+(f)+(mu'-mu)s^-(f); where g(.,mu) is differentiable the supergradient is unique, so s^+(f) = d_lambda g for EVERY minimizer, and the same for mu.

*Competitor.* psi_tau is a diffeomorphism of X_σ, the identity outside a compact set, and maps S_sigma to itself. f_tau := f o psi_tau^{-1} + h_tau with h_tau from (C2) is integer-valued with bounded support, h_tau = 0 near S_sigma for small tau, and
N_0 H^2|_{Gamma_0}+Df_tau = (psi_tau)_# m_f. So P_{lambda,mu}(f_tau) = sum_i m_i|psi_tau(Sigma_i)| + lambda sum_{k>=1}|psi_tau(D_k)| + mu sum_{k<=0}|psi_tau({f<k} n S_sigma)|. This is smooth in tau. Gamma_0 does not occur in it.

*Second variation, both types on one surface.* Let E be the set whose trace is counted ({f>=k}, k>=1, or {f<k}, k<=0), N_E its outer normal, u the normal speed in direction N_E, n the outer conormal of Sigma_i, nu-bar the conormal of the trace out of E, theta the angle inside E, p the price (lambda or mu). Then
n = cos(theta) nu-bar + sin(theta) N-bar, the boundary moves in S_sigma with speed u/sin(theta), and
 d/dtau(|Sigma|+p|trace|) = int H u + sum over the curves of int (cos(theta)+p) u/sin(theta).
At tau = 0 we have H = 0 and cos(theta) = -p on every curve; so there is no dependence on the acceleration, and the second derivative is int u(-Delta u-(|A|^2+Ric(N,N))u) - sum over curves of int u dtheta/dtau
= int(|grad u|^2-(|A|^2+Ric(N,N))u^2) - sum over curves of int q u^2,  q = II(nu-bar,nu-bar)/sin(theta)+cot(theta)A(n,n).
If E is replaced by its complement, then N_E, nu-bar, A, u change sign and theta -> pi-theta; q and u^2 do not change. So one may use on each curve the set that belongs to its type. From n and N_E = sin(theta)nu-bar - cos(theta)N-bar one gets k_g = II(t,t)/sin(theta)+cot(theta)A(t,t), and A(t,t) = -A(n,n), so k_g+q = H_{dX_σ}/sin(theta),
where H_{dX_σ} is taken for the normal OUT of X_sigma, i.e. = -H_{S_sigma}. With Gauss' equation this is (4.7) with +(1/sin gamma) int_{d^+}H_{S_sigma}u^2 + (1/sin gamma_-) int_{d^-}H_{S_sigma}u^2: the positive sign is right for both types.
With |u| = |a_i| phi^i, phi^i <= 1, H_{S_sigma} < 3, R_g >= -kappa_sigma^2 on the support of phi^i, |A|^2 >= 0 and J(phi^i) <= 2 pi+8|Sigma_i|/rho_0^2:  second derivative <= a_i^2 q_i per sheet.  Tested numerically: `c2`, `c2b`, `c7`.

*First derivatives.* N points to the larger values. For type +, N_E = -N, so u = -a_i phi^i and ds^+/dtau = -sum m_i(a_i/sin gamma)int phi^i; for type -, N_E = N and ds^-/dtau = +sum m_i(a_i/sin gamma_-)int phi^i. As in the text.

*Test functions.* phi^i is Lipschitz; smooth phi^i_eps -> phi^i in H^1(Sigma_i) give Q(phi^i_eps) -> Q(phi^i) and convergence of the boundary integrals (Sigma_i is fixed and compact, so R_g is bounded on it although it is not controlled outside X_sigma(rho_0)). Lemma 4.5 applies with V = Sigma_i, f = d_sigma|_V (1-Lipschitz, 0 on dSigma_i),
d_1V = dSigma_i, d_2V = empty, if Sigma_i leaves X_sigma(rho_0); else phi^i = 1 and J = 2 pi chi <= 2 pi (compact, connected, nonempty boundary; also for non-orientable Sigma_i).

*(4.12).* First: a_i = l_i^+/(q_i sin gamma) gives sum m_i a_i^2 q_i = x and ds^+/dtau <= -(1-delta')x. With tau = h > 0: g(lambda+h,mu) <= P_{lambda,mu}(f_h)+h s^+(f_h) <= g+h s^+(f)+h^2 x(1/2-(1-delta'))+O(h^3), so (1/2)d^2g/dlambda^2 <= -(1/2-delta')x. Right, with the factor m_i. If l_i^+ = 0, then a_i = 0 and Sigma_i does not contribute.
Second: moving only Sigma_i gives even -d^2g/dmu^2 >= m_i(l_i^-/sin gamma_-)^2/q_i, which is >= the text's bound since m_i >= 1; for l_i^- = 0 it is trivial. The constant is sharp: planes outside a ball give equality, m = 2 gives equality (Question 6). **(4e) is correct**, with (C1)-(C3).

### Question 3: (4f)

* mu s^-(f) <= P_{lambda,mu}(f) = g <= 1.0296 s, so s^-(f) <= 1.0296s/0.98 = 1.0506 s for every lambda and every mu >= 0.98.
* For every lambda, d_mu g(lambda,.) is nonincreasing on (0.98,0.99) (defined off a countable set) with values in [0,1.051s]. The integral of its a.e. derivative is at most the total decrease (the singular part only helps): int_{0.98}^{0.99}(-d_mu^2 g)dmu <= 1.051s. Tonelli: the double integral is <= 0.29*1.051 s.
* So M(mu) := int_{0.7}^{0.99}(-d_mu^2 g)dlambda <= 0.29*1.051s/0.01 = 30.479s on a set of mu of positive measure. For almost every mu, both second-order expansions exist at (lambda,mu) for almost every lambda (Fubini). Take mu in both sets. Chebyshev: |I_0| <= 30.479/3.05e5 = 9.9932e-5. One mu suffices for all lambda.
* y_i^2 = 9(l_i^-/sin gamma_-)^2 <= 9 q_i(-d_mu^2 g) <= 9*3.05e5*1.003e-9 q_i = 0.0027533 q_i; sqrt(q) <= q/5+5/4 is (sqrt(q)-5/2)^2 >= 0.
* |Sigma_i| <= m_i|Sigma_i| <= P_{lambda,mu}(f) = g: correct (all terms of P are >= 0). Last term of q_i: <= (1/160)*1.0296*1.003 + o(1) = 0.006455+o(1); the o(1) (kappa_sigma^2 -> kappa^2, A_0 fixed) does not depend on eta, Omega, lambda, mu.
* q_i(1-0.0106) <= 2 pi+0.0066+0.0658+3u_i, so q_i <= 6.42368+3.03215 u_i.
* Cases: either all l_i^+ <= 5 sqrt(A_0), then u_i <= 5 sqrt(A_0)/0.14106 and q_i <= 6.42741, and -ds^+/dlambda >= sum m_i(l_i^+)^2/(6.428(1-lambda^2)) >= 3 pi s^+/(6.428(1-lambda^2)); or one l_i^+ is larger, then this i alone gives >= 25A_0/(6.428(1-lambda^2)) >= 4.5 pi A_0/(...) >= 3 pi s^+/(...).
  Exhaustive. s <= 1.003 A_0 and A_0 <= 1e-9 enter only through upper bounds that are monotone in A_0. (4d) may be used, since s^+ <= 1.0296*1.003/0.7 A_0 = 1.4753 A_0. **(4f) is correct.**

### Question 4: (4g) and the numbers

* s^+(lambda) <= lim_{t->0.7+} s^+(t) <= g(0.7,mu)/0.7 <= 1.0308 s (g(.,mu) is continuous at the interior point 0.7).
* Let L = log s^+ (as long as s^+ > 0). L is nonincreasing, so L(b)-L(a) <= int_a^b L' <= -int_{(a,b)\I_0} 1.46/(1-t^2)dt <= -0.73 log[((1+b)/(1-b))((1-a)/(1+a))] + 1.46*51*1e-4. Jumps and singular parts have the right sign. With a = 0.7 this is the bound of the text, (17/3)^{0.73} included in w.
* [0.99,1): s^+ <= s^+(0.99-) <= 1.031 e^{0.0075} w(0.99)^{0.73}s <= 0.0868 s. Integral: 1.031e^{0.0075}*0.3/1.73+0.0009 = 0.18103 <= 0.182.
* g(.,mu) is concave and bounded, hence locally absolutely continuous on (0,1), so int_{0.7}^1 s^+ = lim_{lambda->1}g-g(0.7,mu). For a minimizer f at (lambda,mu): P_11(f) = g+(1-lambda)s^+(f)+(1-mu)s^-(f), (1-mu)s^- <= 0.02*1.0506s = 0.02102 s. With lambda -> 1: lim g >= (0.967-0.0211)s; difference (0.9459-0.7215)s = 0.2244 s > 0.182 s.
* All constants recomputed in exact rational arithmetic with rational enclosures of pi, exp, log: `c1_constants.py`, 27 checks, all right. Required: delta_sigma <= 7.2e-5 s in (4.11); this is allowed because s >= s_0 > 0 uniformly by (3c).
* `check_contact.py` (md5 ebc573ac...): every number of (4d)-(4g) occurs there, with the right quantity, direction and worst case (lambda = 0.99 for sin gamma, A_0 = 1e-9); exit code 0. Not in the script: sqrt(q) <= q/5+5/4, (4.12) itself and the integration of (*) (C7). **(4g) is correct.**

### Question 5: hidden assumptions

(4d) uses S = S^2 and (h2) for S_sigma only. (4e): Sigma_i is co-oriented by N (jump direction), Gamma_0 by N_0 (2-spheres are always two-sided), the normal bundle is all that is needed; chi(Sigma_i) <= 1 and Gauss-Bonnet hold for non-orientable Sigma_i; h_tau needs only co-orientation. No homological statement on X is used: m_f runs through the
class of Gamma_0 relative to S_sigma by definition, whether or not it is trivial, and the lower bound is mod 2. The curvature enters only through int R_g(phi^i)^2 with phi^i = 0 on {d_sigma >= rho_0}, and through O(|tau|^3), whose constant is irrelevant. H_{S_sigma} < 3 is used, H_{S_sigma} > 0 is not. So no further assumption is hidden in (4d)-(4g).

### Question 6: tests and attempts to break the argument

| script | example | result |
|---|---|---|
| `c3`, E1 | R^2/lattice x R minus a ball of radius rho, Gamma_0 = flat torus; minimizers: planes at height lambda rho | s^+ = 2 pi rho^2(1-lambda), -d^2g/dlambda^2 = 2 pi rho^2 = u^2/(2 pi chi+H_S u) with chi = -1: **equality** in (4.12) |
| `c3`, E2 | (T^2 minus disc) x S^1, class 2[a], lambda < mu: double sheet, m = 2 | **equality** with the factor m_i = 2 |
| `c3`, E3 | same space, class [a]+[b]: two strips, each with one curve of type + and one of type - | contact angles -lambda, -mu; both inequalities (4.12) hold (ratios 1.5 - 1.9) |
| `c6` | global minimization over integer f (LP on a grid) for E3 | 4 price pairs, minimizer always integral, value within 8 % of the strips (error of the grid). In 3 pairs f = 1, 0, -1, 0 on the four arcs: surfaces with both types do occur as minimizers, the two prices are needed. For (0.2, 0.6) f has only the values 0, 1, because on a compact X a constant may be added to f |
| `c2`, `c2b` | annuli with one curve of each type in random curved axisymmetric metrics (54 surfaces, 11 stable) | (4.7) and the first derivatives agree with finite differences (rel. error < 1e-5 for the second, 1e-10 for the first derivatives); (4.12) holds in all stable cases, smallest ratios 1.004 and 1.02. Finite-difference tolerances were adjusted after a first run; the worst case (one surface near a fold) differs by 0.9 % from the exact form, and (4.12) holds there with a factor > 30 |
| `c10` | strips of E3 with normal speed depending on BOTH variables (no symmetry), 8 cases | second derivative = Q(phi) to 1e-6, first derivatives of s^+, s^- with the signs of the text |
| `c4`, `c7` | discs (chi = 1) near a neck in the scalar-flat metric psi^4 delta, wall with H_S >= 0 | (4.12) holds, ratio 1.23 - 2.9; -ds^+/dlambda equals the exact value L Q^{-1}L of the form (4.7) up to 3e-4: the term 2 pi is right |
| `c5` | discs over an intrinsically flat wall, H_S = 0, 0.5, 2, second rotation axis | (4.12) holds, ratio >= 1.9; also with the bounds from the hypotheses only |
| `c8`, `c9` | `c4` with two equal necks at height +-h, h -> 0; T = closed minimal sphere around one neck | tiny caps: \|Sigma\|/s = 0.008, g(0.7)/s = 0.707, \|T\|/s = 0.998 for h = 0.015 (s = \|D\| at lambda = 1/2), i.e. the three inequalities (4.11) hold, R = 0, H_S = 0; but l^2/(3 pi s) = 0.006, so (h2) fails, and s^+(0.9) = 0.98 s violates the consequence of (*) |

The last example is the closest I could get to a counterexample. It shows that Step 4 cannot be true without (h2) and that the proof uses (h2) in the right place, namely (4d); so the argument does not prove too much. I found no counterexample to (4.12), to (*) under (h1)-(h4), or to (4.9).

## What I did not check

Lemma 4.5, Steps 0-2 and (3a)-(3c) were taken as proved (as instructed). The regularity theorems quoted in Step 2 and (4c) were not checked against the papers. (4a)-(4c) and (3d)-(3g) I read and found no error, but I reviewed them only as far as they are used here (the three bounds (4.11) I re-derived). Non-symmetric deformations were tested only for flat strips (`c10`).
I formed my opinion and wrote the verdict and the findings before I opened any other report; afterwards I only looked at `review_nosphere_part1.md` (its C5 is my C1), and at the script `scratch/loc/apply_C_part1.py` that shows the changes of 22:36.
