> **Header note (added for the submission).** This is the report of a reviewing subagent of the run: the same model as
> the author (Claude Opus 5.6), with a fresh context, given only a copy of the text (a `review_pack*/` folder of the
> run, not included) and a brief written by the run; it is not an independent review. It checked Section 6.7 (proof of
> (d2): M_III is PIE), with what it uses from 6.6, in the version of 01:29 UTC (1 Jan) of the text; line and section
> numbers refer to that version. The report is unchanged below the line, except that the container path of the run
> folder is removed (paths are now relative to the run folder) or replaced by "the run folder" (2 places;
> `../EDITS.md`). The reviewer's own scripts are in `scripts7/` (same path edits). Its session record is
> `../trace/subagents/review7_pie3-a89a40e06910f80a7/`. See `README.md` in this folder.

---

# Referee report on Section 6.7 of solution.md ("Proof of (d2): M_III is PIE")

Target: review_pack7/solution.md, Section 6.7 (lines 603-780 of the file); line numbers below refer to this file.
Started 2027-01-01 01:28 UTC; finished: see the last line (`date -u`).
Also read and checked because 6.7 uses them: Lemma 4 (3.4), the definition of (PIE) and the conventions of Section 1, (M1)-(M3) and the paragraph "No zero diverges where p != 0" of 6.6, non-existence of constant zeros (d1). Not refereed: (d3) and everything else.

## (A) Verdict

1. **I found no gap. Statement (d2) is proved as written**: M_III satisfies (PIE), with some C and some kappa<1, on the simply connected domain D_III containing [1,infinity), and all singularities of zero functions at distance < eta_0 from D_III are isolated and of finite order.
2. I re-derived every step (Lemmas 4-8, (M5)-(M23), Cases 1, 2, 3, 3a, 3b, (ND), types (N) and (L), Step 3). All displayed formulas are correct, including signs and factors. A few sentences need one more line (findings 3-6); none of them affects the result.
3. The one statement that I consider wrong is not part of the proof: the words "no growth" in the table of Section 8 about the numerical support of (d2) (finding 1). The quantity does grow, from about 4 to about 20, and then saturates; this agrees with the theorem.
4. The proof is purely qualitative: the threshold T_1 is larger than 2*10^90 (finding 2), so no computation can test Step 2 in its proved range. My numerics test identities, asymptotics, the mechanism, and the bound itself at accessible t; everything agrees with the text.

## (B) Step by step

| Step | Verdict |
|---|---|
| Lemma 4 | correct as written |
| Lemma 5 (scaling limits) | correct as written; r is used correctly |
| Lemma 6 (a)-(d), (M5)-(M10) | correct as written |
| Lemma 7, (M11) | correct; one line missing for H at small \|z\| and for the parts \|v\|>=1 (finding 6) |
| (M12), (M13) | correct as written; the sentence on zeros should also cover -1<Re s<=0 (finding 4) |
| Step 1, (M14), (M15), Cases 1, 2 | correct as written |
| Step 1, Case 3, (M16), (M17), (ND), 3a, 3b | correct as written |
| "m <= m_1, absolute constant" | correct; say why m_1 does not depend on epsilon (finding 5) |
| Lemma 8 (Phragmen-Lindeloef, axis, arc) | correct as written; T_0 > 2*10^90 (finding 2) |
| Claim: dichotomy (N)/(L); (N) position; (N) speed, (M20)-(M23); y S_2 <= (18/5) S_1; (L) | correct as written |
| Step 3: domain, singularities, (i)-(iii), uniform C and kappa<1 | correct; one reference missing for Re s<=0 (finding 3) |

**Lemma 5.** N_inf(0,0)=0 as a limit of zeros. The m roots in |omega|<omega_1 have elementary symmetric functions that are holomorphic for |theta|<2 theta_1 and bounded by constants depending on omega_1 only. Since sigma_j, r_j<=1, r_j' = min(r_j/sigma_j, theta_1) >= min(1,theta_1) r_j. The chain rule gives |f_j'| = (rho_j/sigma_j)|omega'(0)| <= |omega'(0)|, which is where rho_j<=sigma_j is needed. N is entire, so discs that leave S or D_III do no harm, and one may take r_j equal to the r of (PIE).

**Lemma 6.** (a) On v=i theta, coth = cot(theta/2) e^{-i pi/2}; inserting b(z)-e^{-+ i pi t} b(-z) into n gives n = (1/pi)[sin pi(t-z) b(z)+sin(pi z) b(-z)]; then H = sin(pi z) b(-z,t)/pi, and the two forms of (M6) differ by sin pi(t+s) sin pi(t-s) = sin^2 pi t - sin^2 pi s. (b) With N(t)=n/t the integration by parts reads (1+t)N(t+1)+(1-t)N(t-1)=2zN(t), which is (M7); W(t)-W(t-1)=0 for the left side W of (M8); for t->infinity W -> z+z. (c) b(z,t) e^{i pi t/2} and b(-z,t) e^{-i pi t/2} satisfy the same recurrence, hence m does; the phase is odd in vartheta, so m is real. (d) dv=-dX/sinh X; on the rotated rays Re(zX) >= -|X|/2 while 1/|sinh X| <= C e^{-0.7|X|}, so the rotation is allowed for Re z>=-1/2; the division by t is allowed since n(z,0)=0=1/Gamma(0).

**Lemma 7.** Psi(u)=Re(u-e^{i phi} log u); d/dw Psi = 1-Re[1/(1+w e^{-i phi})] >= 0 on the horizontal part. Absolute integrals are <= C|z|(2T/|z|)^{+-Re z} e^{+-|z|Psi_0}, i.e. C sqrt|z| times the main term. The exponent C|z|^3|u|^2/T^2 is <= |z|w/8 on |v|<=2 for large T. Result O(|z|^{3.5}/T^2). The true error is |z|^3/(12 T^2) (test 2). Uniform for |Im t|<=1 and all arguments of z up to +-pi/2.

**(M12), (M13).** Re-derived from the reflection formula; 2 sin pi(s+t/2) cos(pi t/2) = sin pi(s+t)+sin pi s and 2 sin pi(s/2+t) cos(pi s/2) = sin pi(s+t)+sin pi t.

**Step 1.** After passing to a subsequence x_j has a limit in [-inf,inf]; limit 0 is Case 3, all others are Cases 1, 2. So no zero escapes between the cases, and |s_j| up to 3T^0.55 is covered because the polydiscs stay in |s|<=4T^0.55, where the neglected term s^3/tau^2 is O(T^-0.35).
* Case 1. Zeros of P (s=3/2, 5/2) do no harm: the equation is multiplied by P(s), and P(s)rho=Q(s)(1+o(1)). (1a) is not identically 0 for any complex t. (1b) has the form 1+c 4^{-omega}, which has only simple zeros and is never identically 0. Integers s or t are harmless, since the factors between N and the right sides have no zeros or poles there.
* Case 2. |u_1/H| and |u_2/H| as stated; the right side of (M12) is H(1+o(1)), uniformly also for x_j -> -infinity.
* Case 3. The factor relating (M16) to N is 2 pi i e^{i pi s} Gamma(1-s)/(Gamma(t)P(s)P(t)b(-s,t)), holomorphic without zeros for |Re s|<1/2, so s_j->0 is included. |w_1| = C (y/T)^{x/2} e^{-pi y/4-y^2/8T} gives w_1/W_j -> 0 for y_j->infinity.
* (ND). Re-derived. With F=sin pi(s+t)+g sin pi s: F=F'=0 gives g' sin^2 pi s = pi sin pi t; |R|<=2 gives u^2-7.5u-13.94>=0, i.e. u>=9.0415; Re R'/R>=0.578 there, against 2pi/sinh(2pi y)=7.8*10^-8. Compactness in t is legitimate because the first item holds for all complex t.
* 3a, 3b. beta+max|alpha_i|=1 by the definition of delta_j, and every C_i is bounded, so delta_j->0. In 3b an index i with |w_i^|=1 has C_i->0, so gamma_i != 0 by (ND) (i=1 occurs only for bounded y_j). The exponents 0, l/2, 2l are distinct because l>=0.45. Multiplicities <=2 and <=5. Independent check of the 3b formula in its hardest corner (s=0, t=m even): it predicts f'(m) -> -(227/225)/(227/225+1/450-1) = -90.8, which is also the exact value from the residues (test 8).

**Lemma 8.** Re-derived completely: gd a_* = arccos(T/y) gives beta' = -pi/2+arccos_+(T/y); the Laplace bound holds also between 0 and a_*; E_{2,4} has the integrand arcsin x - (1/2)arctan 2x >= 0 with x=T/eta. The products are bounded for fixed t because |z|^{T/2}, |z|^T are compensated by |z|^{-T}. On the arc the four bounds are correct. Lemma 8 is applied only for |Im t|<=1/8.

**Claim.** 6 eps and 9 eps are right (I get 6 and 8.32). (N): sum over tau of (M7) times conj n(tau) gives 2 Re z sum|n|^2/tau exactly; with (M20) this forces |Re s|<=eps^{1/5} and |z|<t-1. Both signs of Re s are treated consistently: (M12) is used only to get |n|B small for Re s<=0, and F comes from (M13) for |Re s|<=1/2 in both cases. Speed: D(tau)=mu'(tau)mu(tau-1)-mu'(tau-1)mu(tau) telescopes with the increments 2mu^2/tau and -2y mu^2/tau^2, so f' = +i y S_2/S_1+o(1), purely imaginary in the limit. The geometric sum (4/9)/(1-4/9)=4/5 and y/(tau_*+1)<2 give 18/5. (My WKB estimate: y S_2/S_1 = arccos(y/t)/arccosh(t/y)+o(1) < 1, so 18/5 is generous.) (L): y<=C eps', Re q>=|s'/tau| by induction, |n|B>=2|s'|/(1+|q|)>=1.

**Step 3.** The thin domain is legitimate. D_III only has to be open, connected, and to contain all segments; (PIE) is required only at points of D_III; the constants do not depend on the width of D_III: |f'|<=5 for |s|>=2t_0^0.55, Step 1 on the whole strip S for |s|<=3T^0.55, compactness for T<=T_2. D_III does not depend on T_2. Regions overlap since 3T^0.55>=2t_0^0.55. The condition "all singularities at dist(t,D)<delta have finite order" holds with delta=eta_0, because p != 0 in {Re t>=1/2, |Im t|<=2 eta_0}, and the statement of 6.6 depends only on the end point of the path. kappa=1-1/max(m_1,m_2,2)<1 and C are uniform: C comes from two contradiction arguments, (i) and (iii), which both allow all sheets because they concern arbitrary zeros of N(.,t).

## (C) Findings, most serious first (none is a gap)

1. **Section 8, line 833, table row `miii_pie.py`: "no growth" is wrong.** The statistic max|f'|*min(1,distance to the next zero) is sampled on coarse t-grids that miss its maxima. At odd integers t=n the zero s=2 has the exact speed |f'(n)|=R_2(n)/R_n(2), and the statistic is 4.22, 6.01, 8.16, 10.2, 11.0, 13.6, 15.9, 18.0, 19.8 for n=7, 15, 41, 81, 101, 201, 401, 1001, 10001, with limit 40.0625/2=20.03. (For comparison, the text gives 5.8 for [40.6,41.6] and 3.6 for [20.1,21.1]; I find 8.26 near n=41 and 7.12 near n=21.) At even t=m the zero s=0 has |f'(m)| -> 90.8, with a branch point only about 10^-6 away. This is consistent with (PIE): |f'|r^{1/2}=2.58 in the limit at s=2, and it decreases at s=0. *Repair:* replace "no growth" by these values, or tabulate |f'|r^{1/2}.
2. **Lemma 8 and the Claim of Step 2 (lines 707-729): the thresholds are astronomically large; this should be said.** Near z=iX the bound for u_1 b, u_3 b is X e^{-X^2/2T} or X e^{-X^2/T}, so "<= epsilon_T" needs about T^0.1/8 >= T^0.09+0.55 log T, i.e. T >= 8^100 = 2.04*10^90. Numerically log(|u_1|B) on the arc is +3.0, 4.1, 5.2, 6.3 at T=10^3, ..., 10^6, not negative. This is no error, since only existence of T_1 is claimed, but the numerics of Section 8 (t<=80, t<=160) test the mechanism, not the Claim in its proved range. *Repair:* one sentence in Section 8 or 9 (line 869 says only that T_1 is not computed).
3. **Line 764 ("The domain").** "By (M2) ... this is true for the zeros with |s|>=R(t_0)": (M2) covers only Re s>=0. *Repair:* add "and by the formula after (M2) there are no such zeros with Re s<=0", as in (iii).
4. **Line 655 versus line 744 and Case 3.** The equivalence of zeros for (M13) is stated for Re s>0, but (M22) uses it for |Re s|<=1/2. *Repair:* for Re s>-1 the factor 1/Gamma(s) vanishes only at s=0, so the zeros agree for Re s>-1, s != 0 (Case 3 removes s=0 by dividing by sin pi s).
5. **Lines 659, 673, 772: m_1.** State that the compactness in (1a) is on the closed set {Re s_inf>=0, |s_inf|<=R} x {t mod 2, |Im t|<=eta_0}; so m_1 does not depend on epsilon. In (i) the passage from m to m_1 uses r_j<=1.
6. **Lemma 7, lines 644, 648.** For |z|<=1 a *relative* error for H near z=0 is claimed, where 1/Gamma(z)->0: use H=sin(pi z)b(-z,t)/pi for |z|<=1/2. "The parts |v|>=1 are O(e^{-T/2})" is meant relative to the main term, which for b can be as small as exp(-C T^0.55 log T); this is harmless, but it should be said.
7. **Remark on the reading of PIE (lines 766-778).** For large Re t the domain D_III may be much thinner than the distance of near-real, non-real branch points from the real axis. Such points exist: I found t*=18.9528-0.0412i, t*=39.0161-0.0375i, and, at T=10^6, t*=T+97.4463+0.0033i. Near them |f'| is large inside D_III although t* may lie outside D_III. Section 1 handles this correctly, because r and "distance from the singularities of f_n" count singularities outside D. *Repair:* repeat this in one sentence in Step 3, since a reader who removes only the branch points inside D_III would not get a uniform bound.
8. **N_III is used (lines 598, 605) but never defined**; Section 1 defines N only for M_I and M_II. Add N_III=M_III/(Gamma(1-s)Gamma(1-t)).

## (D) Numerical tests (own scripts, reviews/scripts7/pie_*.py; outputs out_*.txt, pie_scan_out.txt)

Independence: N is evaluated from the definition of M_III (entire form, ball arithmetic); b, n, m from the integrals (M5) by quadrature in test 1; for large T from my own series b = Gamma(1+z)Gamma(1+t)/Gamma(1+z+t) 2^-z 2F1(z,z+1;1+z+t;1/2), compared with quadrature. The author's scripts were read, not run.

1. `pie_ident.py seed 4` (seeds 1-5; 20 random points, complex z, s, t, |Im t|<=0.8). Largest relative errors: (M6) 2.1e-15 / 1.6e-12 / 1.6e-12 (three forms); H=sin(pi z)b(-z)/pi 4.1e-14; (M7) 1.8e-15, 3.2e-15; (M8) 5.4e-15; (M9) 1.7e-12 and 2.0e-14; (M12) 9.5e-16; (M13) 2.0e-12 (both forms); (M16) 3.2e-14. The errors come from the end-point singularities of the quadrature for Re z near -0.7.
2. `pie_m11.py T`: (M11), T=1e3...1e7, Im t=0, +-1, 0.37, |z| from 0.05 to 4T^0.55, 17 directions in |arg z|<=pi/2. Largest relative error 0.614, 0.237, 0.0995, 0.0433, 0.0191; the same for all Im t; error/(|z|^3/T^2) -> 1/12.
3. `pie_axis.py t`, t=25.3, 29, 33.7, 44, 50.5, 61 (integers included): N has 6, 8, 9, 13, 15, 19 zeros in -t-3<Re s<1/2 above the first zero of mu, exactly as many as the recurrence solution mu, and none with 1/2<Re s<k_max. For y>t/2: |s-iy|<=7.4e-4 (t=25.3) ... 3.1e-13 (t=61), ||f'|-yS_2/S_1|<=7.7e-4 ... 2.8e-7, f'=+i yS_2/S_1. For small y near t^0.55 the deviations are still 0.001-0.08 (positions) and up to 0.11 (speeds), as expected from finding 2. max yS_2/S_1=0.926...0.959. All 9 lattice zeros next to t^0.55 found, |f'+1|<=2.3e-3.
   `pie_wkb.py 300.7`: 119 zeros of mu, yS_2/S_1 in [0.460,0.986], equal to arccos(y/t)/arccosh(t/y) up to 2.1e-5. (t=1000.3 and 3000.9 did not finish in my time limit.)
4. `pie_m23.py`: both formulas (M23) and the identity of line 737, 12 random cases, with derivatives computed independently: relative defects <=7.7e-55.
5. `pie_lem8.py axis|arc|typeL|m22 T`: constants needed in (M18) 1.20...0.19 (T=30...1000), (M19) 0.35 and 0.62, (M21) 1.0-1.4, (M22) 9-12: no growth. Type (L), 60 random points of the complex polydiscs for each of T=50, 300, 1000, 3000: min Re q(tau)/|s'/tau|=1.99 (claimed >=1), min |n|B=5.5, 14.8, 25.8, 47.2 (claimed >=1), |n|B(1+|q|)/(2|s'|)>=1.005 (claimed >=1).
6. `pie_m2.py`: (M2) and the formula for Re s<=0, 20<=|s|<=600, complex t: |s|^c*(relative error)<=9.0 and <=10.9, not growing. `pie_m3.py`: p has no zero in [1/2,60]x[-1/4,1/4]; nearest zeros 0.979+-0.592i.
7. `pie_step1.py T seed sec [col]` (exact equation (M16)), T=1e4, 1e6, 1e8: (M14), (M17) hold (largest deviation 0.41, 0.14, 0.010); |w_1|e^{pi y/4}/max(1,|w_2|)^{1/4}<=0.70; 16 branch points near the imaginary axis (T=1e4, 1e6) with lim|f'|r^{1/2}=0.16...0.28; at T=1e8 none was found in the time used. `pie_limit.py`, `pie_odd.py`: limit function of (1a): lim|f'|r^{1/2}<=1.78 at its branch points, and 2.58 at t odd, s=2. (ND): min(|C_0|+|dC_0/ds|)=0.975 (real t), 0.606 (Im t=-1/8).
8. `pie_integer.py a|b`, `pie_odd3.py`: exact speeds at integer t. Lattice zeros s=k>=n^0.55, n=50...401: |f'| in [0.99994,1.00006]. Zero s=0 at even t=m=6, 16, 50, 1e3, 1e4: |f'|=13.3, 47.3, 74.2, 89.9, 90.7; nearest branch point at t*-m=2.2e-4, 1.4e-5, 4.4e-6, 1.9e-6, 1.5e-6; |f'|r^{1/2}=0.197, 0.175, 0.155, 0.124, 0.109.
9. `pie_scan.py T0 T1 n Imt 5`: all zeros in -5<Re s<5.3, |Im s|<1.2T+4, counts confirmed by the argument principle for every t; `pie_outside.py`: no zeros in (-60,-5)x(-60,60) and none above the box up to |Im s|=60, for 9 values of t. r is measured by continuation round circles (closure and mean value test) for the fastest zeros of each run.

| t | values | zeros | max \|f'\|min(1,d) | max \|f'\| | max \|f'\|r^{1/2} |
|---|---|---|---|---|---|
| [5,9] real | 170 | 1891 | 4.86 | 4.86 | 1.82 |
| [14,18] real | 110 | 1724 | 5.79 | 6.12 | 1.50 |
| [5,7], Im t=0.02 / 0.05 / 0.1 | 25 each | 373 each | 5.24 / 6.44 / 10.5 | same | 1.85 / 1.97 / 2.32 |
| [7,9], Im t=0.05 | 22 | 370 | 5.46 | 5.46 | 1.48 |
| [14,15], Im t=0.02 / 0.05 | 12 each | 280 each | 4.18 / 4.62 | 4.87 / 9.58 | 1.03 / 1.12 |
| [15,16], Im t=0.05 / 0.1 | 11 / 12 | 268 / 292 | 2.99 / 4.30 | 4.82 / 6.67 | 0.85 / 1.21 |
| [1,1.8] and [2.5,3.5] real | 40 and 30 | 356 and 289 | 40.1 and 91.4 | 93.3 and 224.7 | 4.24 and 6.12 |

   For |s|>=T^0.55 and t in [14,18] max|f'|=1.08. The author's two extreme values have a branch point nearby or a moderate constant: t=1.375: r=0.006, |f'|r^{1/2}=2.6; t=3.1: r=0.14, |f'|r^{1/2}=6.7 (the largest ratio I found anywhere). No sign of a violation of (PIE) with kappa=1/2. These grids do not hit integer t, where |f'| has narrow peaks; test 8 covers those.

Limits of this review: the last column is computed only for the 5-10 fastest zeros of each run; r is a numerical estimate (bisection, up to a factor of about 1.1); the Claim of Step 2 cannot be tested in its proved range (finding 2); there I rely on my own derivation.
Finished: Fri Jan  1 02:08:17 UTC 2027
