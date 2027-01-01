> **Header added for the submission.** AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. This file is a review written by one of them, the run's file. It is unchanged. It refers to the text as it was at the time of the report (section, line and equation numbers may have changed since), and it may name files of the run folder that are not in these materials (`plan.md`, `log.md`, `status.json`, `scratch/`, `sources/`). The session of the subagent is in `trace/subagents/` (see `reviews/README.md`).

---

# Review of the strengthened Theorem 4.1(i) / Proposition 4.4 (hypothesis (h4) with theta)

Start: 2026-12-31 06:22:51 UTC. End: 2026-12-31 06:57:50 UTC.
Object: `solution/solution.md`, Section 4 (line numbers below refer to the version of 06:21:54 UTC), `solution/checks/check_contact.py`.
Reviewer scripts: `reviews/strengthened_checks/s1 ... s7` (each under one minute, all pass).
I did not read the earlier review reports. Theorem 3.1 is taken as given. th = theta.

## Verdict

**Overall: correct.** I found no gap and no wrong inequality in the changed parts, for any th >= 1 and any A_0 allowed by (h4). The unchanged parts are used correctly with the new parameters.
There are no required changes. Section "Problems" lists five points of presentation and one optional strengthening.

| item | verdict |
|---|---|
| (a) second variation bound Q <= Q_1, (4.10), order of limits | correct |
| (b) integration in (3g) | correct (factor 1.23 claimed; the extremal solution gives s(eta_1)/A_0 >= 2.44 > 1.003) |
| (c) (4.11) with errors O(1/th) | correct |
| (d) choice of mu, exceptional set I_0 | correct |
| (e) q_i <= 6.8 th and (*), both cases | correct |
| (f) bounds of the integral of s^+ and the contradiction | correct |
| (g) Section 4.4, r_1(eps,c), functions c(r) | correct |
| (h) Corollary 4.2(2), lower and upper bound | correct |
| (i) "What is not covered" | correct negation (quantifiers checked) |
| check_contact.py | passes; tests the inequalities used; treatment of th correct (remarks below) |

## What I re-derived

**(a) Lines 600-612.** From F_eta(Omega) <= 0 and (4.5): |W| <= 2 eta s + delta_sigma. With phi = phi_V on W_J, 0 elsewhere, (4.7) gives
Q <= 8|W_J|/rho_0^2 + kappa_sigma^2|W_J|/2 + 3x + (2/sqrt3) sigma^2 l_T, i.e. the stated line; the first two terms are (kappa_*^2+o(1))(eta s + delta_sigma/2) <= (th/A_0) eta s + o(1).
* l_T: <Z_0,n> >= sqrt3/2 - 1/5 > 1/2, supp(zeta) does not meet S_sigma because dist(S_sigma,T') >= sigma/2, so sigma^2 l_T <= C sigma |W_J|, C independent of sigma, eta, Omega.
* s_0 = c_0/(2 eta_1) with c_0 chosen from T, q, rho and eta_0 only; none of these depends on sigma. So 0.03 eps_1 sqrt(s_0) is a fixed positive number and all o(1) terms (uniform in eta, Omega) are below it for small sigma. Everything after that happens at ONE fixed small sigma; no further limit is needed.
* tau = h x'/Q_1: h tau x' - Q_1 tau^2/2 = h^2x'^2/(2Q_1), so G'' >= x'^2/Q_1. Q_1 does not contain delta' (J_V(phi_V) <= 8|V|/rho_0^2 for every delta'), so delta' -> 0 after h -> 0 is legitimate for fixed (eta, Omega).
* x^2/(3x+b), b >= 0, is increasing in x > 0 (derivative (3x^2+2bx)/(3x+b)^2). Hence (4.10).

**(b) Lines 614-625.** y^2 = G' >= s_0 > 0. For the nondecreasing function y the integral of the a.e. derivative is <= the increment, which is the needed direction. The antiderivative is
(eps_1^2/(2.02c)) log(3 eps_1 + c eta), c = th y_*/A_0. The bracket is >= sqrt(th)/(1161.6 sqrt(A_0)) >= 2.63 sqrt(th) e^{40 th^2}, and eps_1^2 A_0/(2.02 th y_*) * 40 th^2 = 40 y_*/(16*2.02*1.003) = 1.234 y_*. The powers of th cancel exactly, which is why the exponent is th^2.

**(c) Lines 627-655.** 2 eta_1+beta_1 = 0.009132/th and 4 eta_1+beta_1 = 0.011632/th; the rest (6.8e-5/th) is the reserve for delta_sigma/s, resp. 2 delta_sigma/s. Upper bound: m_{f_0} = N H^2|C, trace of f_0 = D^b. Lower bound: the identity
Gamma_0+dF+Gamma^# = S_sigma+d(Y+Omega+F_0+F) and the parity argument are correct (also tested on 4000 random discrete configurations, s6: never violated, attained with equality).

**(d) Lines 686-689.** (mu_1,lambda_1) has length 0.01/th. The double integral is <= 0.3*1.03 s = 0.309 s, whereas "integral > 31 th s for a.e. mu" would give >= 0.31 s. Chebyshev with 3.1e5 th^3 s gives |I_0| <= 1e-4/th^2. Fubini for (4.12) is used correctly; the a.e. derivative of the monotone function mu -> d_mu g is the Alexandrov derivative at almost every point.

**(e) Lines 690-693.** y_i^2 <= 9*3.1e5*1.003e-7 th^3 e^{-80th^2} q_i = 0.2799 th^3 e^{-80th^2} q_i. Curvature term: (th/2)*1.0092*1.003 = 0.50611 th plus o(1). Constant term 2pi+0.507 th <= 6.791 th for all th >= 1, because 2pi <= 6.284. 1-lambda^2 >= (0.01/th)(2-0.01/th).
 Case 1 (all l_i^+ <= 5 sqrt(A_0)): 3.01u_i <= 0.009 th, q_i <= 6.8 th, 3pi/6.8 = 1.3860. Case 2: with u_0 = 5 sqrt(A_0)/sin(gamma), u^2/(6.791th+3.01u) >= u_0^2/(6.8 th) by monotonicity, and 25 >= 3pi*1.5 = 14.14. Both give (*).

**(f) Lines 694-705.** int dlambda/(1-lambda^2) gives w^p, p = 0.6925/th; log s^+ is nonincreasing, so increments are <= the integral of the derivative (right direction; jumps help). Cost of I_0: exp(0.00696/th^2). Convexity in v = 1/th is true for both functions, end values 1.02032 and 0.17725.
 Upper bound (0.3-0.106 v)s, lower bound (1-0.0117v-0.0206v)s-(0.7+0.0092v)s = (0.3-0.0415v)s. With the position of I_0 optimized numerically, th*(lower-upper)/s >= 0.086 for all th (s2), so the contradiction is not marginal.

**(g) Lines 709-713.** Original units: kappa = c r^-3, rho_0 = r^3/c, area C_eps r^6; divided by r: kappa = c r^-2, rho_0 = r^2/c, A_0 <= C_eps r^4, kappa_*^2 A_0 <= 17c^2C_eps. r_1 is monotone and depends on (g,K), eps, c only. C_eps r^4 <= 1e-7e^{-80th^2} gives r <= 10^{-7/4}C_eps^{-1/4}e^{-20th^2}, as said in line 411.
 For c(r) = o(L^{1/4}), L = log(1/r): 80*17^2 c^4 C_eps^2 = o(L), so e^{-80th^2} >= r and 1e-7 r >= C_eps r^4 for small r. "o" (not "O") is needed because C_eps -> infinity as eps -> 0; the text has "o".
 T = dE_0 is minimal, so H = 0 <= |tr K| and Lemma 4.3(a) applies. [E1, Theorem 1.1] does allow H <= |tr K| on the inner boundary; I checked the wording in the TeX source, also of Theorem 5.1.

**(h)** Lower bound: thresholds are uniform over the class for each fixed eps, then eps -> 0. Upper bound: X_{r,eps} obeys rule (b) by Theorem 2.1 and has |Rm| <= C in original units, so R >= -C >= -c(r)^2r^-6 once c(r)^2r^-6 >= C, which is exactly r^-3c(r) -> infinity. Case a = |b|: only the upper bound and m >= 0 are used.

**(i)** Not in A_r(c) and rule (b) means: there is x with dist < r^3/c and R(x) < -c^2r^-6; then |tr K| > sqrt(3/2) c r^-3. A diagonal choice c_n -> infinity gives the "in other words" sentence. (alpha) is the negation of the definition of B_r(Lambda). A pair (X_n) with these properties needs a > |b|, otherwise the mass condition is impossible.

**Silent use of old parameters: none found.** (3a)-(3d) use only eta_1 <= 1/800 and eta_0 > 0. Steps 0-2 and Lemma 4.5 contain neither kappa nor eta_1. (4c), (4e) need only 0 < lambda, mu < 1 for one fixed pair; no constant there has to be uniform as lambda, mu -> 1. (4d) needs only 3pi*1.5A_0 < 1/4 and (h2). Smallness of A_0, not of kappa_*^2A_0, makes 3u_i small in (4f).

**Also re-derived:** (4.1), (4.5), the identity k_g+q = H/sin(gamma) and the signs in (4.7), (L3), (L4) and the constant 8 in Lemma 4.5, (4.12) with multiplicities, the equation in Remark 2.

## check_contact.py
Runs in 0.6 s, ALL PASS. The reductions to th = 1 are right: every such line is homogeneous, or (left side)/(right side) is monotone in th; th^3e^{-80th^2} and sqrt(A_0/th) decrease. The convexity claims are true (stated in the script, not computed), and the last [all th] line proves the final inequality of (4g) without them, by a correct splitting at v = 0.
Not covered by the script, verified by me: 1/2 <= sqrt3/2-1/5 in (3f); mu_1 >= 0.98; the antiderivatives in (3g) and (4g); beta_1 = eps_1^2/(3pi) is typed in as 1/(48pi). Part 3 is floating point for th = 1, 1.5, 2 only.
Independent: s1 evaluates 34 inequalities directly for 3098 pairs (th up to 1e8, log A_0 down to about -1e18), no reduction to th = 1: no failure. s2: extremal solution of (4.10) for th up to 1e4.

## Tests of the mechanism in models
* s3: metric dd^2+h(d)^2(flat), R = -kappa^2 exactly, a minimal surface T that does touch S, exact capillary walls. G' = s (error <= 2e-3), G''Q(1)/x^2 >= 1.001, tending to 1, so the second variation bound is sharp there.
* s4: prices on discs around a neck in a conformally flat metric with R < 0, curvature term up to 23 (compare 2pi): (4.12) holds for all 496 discs, smallest quotient 1.18.
* s5: for families of capillary discs, Q(phi*) from (4.7) equals -lambda's' with NON-constant phi* and R <= 0: relative error <= 4e-7 (15 cases).

## Search for a counterexample
None found, and there is no contradiction with Remark 2. In the model of Remark 2, contact at one point forces T to follow S up to distance sqrt2 kappa^-1 log(kappa), so theta >= kappa^2A_0 is about 2 pi log^2(kappa), about (pi/2) log^2(1/A_0) for tiny A_0. (h4) demands th <= (log(1/A_0)/80)^{1/2}.
Numbers from s3: contact needs th = 9.5 at A_0 = 1e-8 and th = 563 at A_0 = 6e-17, while (h4) would require log(1/A_0) >= 7.2e3 and 2.5e7. The range between the two is open; the proposition does not claim it.

## Problems (none affects correctness)
1. **Optional strengthening: exponent linear in th** (lines 460, 582, 600-625, 713). (4.8) loses something: F_eta(Omega) = -G(eta) and (4.5) give |W| <= 2(eta s-G)+delta_sigma. Put p = s-G/eta, tau = log(eta). Then
   1/(eta y') <= (2.02/eps_1^2)(3eps_1/eta+(th/A_0)p^+/y) a.e.; as measures dp = -p dtau+d(y^2) and p <= y^2 at the start, so int p^+/y dtau <= 2y_*. By Cauchy-Schwarz (log(eta_1/eta_0))^2 <= y_*(2.02/eps_1^2)(3eps_1/eta_0+2th y_*/A_0) = 99.6 th^2.
   So "A_0 <= 3e-6 e^{-20th}" can replace "A_0 <= 1e-7 e^{-80th^2}"; all other constants of Steps 3 and 4 survive unchanged (s7). Corollary 4.2(2) would then hold for c(r) = o((log(1/r))^{1/2}). This is my own suggestion and has not been reviewed.
2. **Remark 2, line 774:** "needs R_g >= -kappa^2 with kappa^2r^6 bounded" is no longer exact, since Corollary 4.2(2) allows kappa r^3 = o((log(1/r))^{1/4}). Suggest: "bounded, or growing slowly (Section 4.4)", and mention that between (log(1/r))^{1/4} and log(1/r) nothing is claimed.
3. **Step 1, lines 486-487:** "uniformly in the parameters eta, lambda and the sets Omega, E" is a leftover. Step 4 uses eta, lambda, mu and Omega, f. The uniformity itself is true (in Step 4, o(1) enters only through delta_sigma, kappa_sigma, |T'| and the geometry of S_sigma).
4. **(beta), line 425,** could be quantitative at no cost: for large n one may take c = c_1(eps)(log(1/r_n))^{1/4}.
5. **Case 2 of (*), line 692:** the step to 25A_0/(6.8th(1-lambda^2)) uses u_0 <= 0.002 from case 1; one clause would help.
6. **check_contact.py:** add the four items listed above as not covered.

## Overclaiming
None in Section 4. Theorem 4.1(i), Corollary 4.2(2), the text after Proposition 4.4, line 411 and Remark 1 state what is proved. README.md and novelty.md agree with it (read at the end, for consistency only).

## Read only, or not checked
* Read, found plausible, not re-proved: regularity of T, (4.4), lower semicontinuity in Step 2, the maximum principle and Hopf arguments in (4c), Lemma 4.5(b),(d), Lemma 4.3 for non-orientable X.
* Quoted theorems: wording checked for [E1, Theorems 1.1, 5.1] and arXiv:1407.4834, Theorem 1.5. Not checked: arXiv:1402.0549 (exact statement and numbering), arXiv:2601.07140, arXiv:1710.08067.
* My model tests cover rotationally symmetric cases with boundary curves of one type only; curves of both types on one surface I checked by hand (symmetry under complements), not numerically.
* Out of scope: Theorem 3.1, Theorem 4.1(ii), Remarks 3-5.
