# Audit of code/cert_triples.py (computer-assisted proof of Proposition 3 in T3 = Proposition 5.1 of the consolidated text)

Auditor: separate AI agent instance, no previous involvement. Date: 2026-12-31. All scripts and outputs: reviews/scratch_cert/.
Line numbers refer to the version I received (md5 237bde52a64b024ab8574be4d7aa2dc0); they are the same up to line 153 in the current version (md5 e8c11e6683ed9f87bad170dd596d2a98).

## Overall verdict

**PASS WITH FIXES** for the version I received. Two fixes were required (findings 1 and 2). Both were carried out while I was working:
the current code (md5 e8c11e66...) contains fix 1, and data/cert_final/ is a complete run of exactly this code (560 + 560 index triples decided, none missing, no other lines; checked by g4).
**With this code and this output the certificate is valid (PASS).** Findings 3-9 do not affect validity.

Independently of the audited code I proved the same statement with my own Arb program (different method, section Q5): for each d there is exactly one matched triple for each of the 560 index triples,
and all conditions of Proposition 3 hold at it. The only input from the document is Lemma 3.3(ii) (lower bound of lambda) and Lemmas 2, 3 of M2.

## Findings

1. **[required, FIXED] Rigor gap in the root enclosure, l.55-57.** The sign change is tested at the floats `s0-w`, `s0+w`, but afterwards `sc=mr(s0,w)` is used. The floats are rounded and can lie up to 3.6e-15 outside `sc`
   (demonstrated in a1), so the sign change did not prove sigma_m in sc. Practically irrelevant (w is about 1e-11 s), but the enclosure was not proved. Fix: `sc=arb(s0-w).union(arb(s0+w))`. This is what the current version does; I re-ran it (M=7, both d: 35+35 decided).
2. **[required, FIXED] The archived outputs did not belong to the audited code.** data/cert/cert16_* was started before the last change of cert_triples.py (04:53:01; rounding slack 1e-16 instead of 4e-16 in l.127). Fix: new run, md5 of the code in each output file. Done: data/cert_final/.
   Still to do: mark data/cert/ and data/cert7/ as superseded or delete them. (cert7 comes from a still older version: 841,160 boxes against 781,712 with the audited code.)
3. **[documentation] l.21, d=3.** `LMIN` omits the factor (1-lambda) of Lemma 3.3(ii). This is covered by the 5% margin: if lambda<=LMIN<0.0066 then sqrt(1-lambda)>0.996>0.95. Fix: say so in the comment ("5% safety, which also covers the factor (1-lambda)^{1/2}>=0.996").
4. **[hardening] l.30, 31, 36, 72, 153: rigorous checks are `assert` statements**; `python -O` would remove them, including the whole zero check. Fix: `if not ...: raise ArithmeticError`, or `assert __debug__`-type guard at the start.
5. **[hardening] l.113-116: M is a free command line argument**, but the constants of Lemma 3.3(ii),(iii) are proved for r_3<z_16 only. Fix: `if M>16: raise ValueError`.
6. **[hardening] l.72 / l.96-105.** The tail uses u_n<=s^2/n for n>=N0-1, but the assertion checks 4s^2<=(2n+d)(2n+d+2) at n=NN only. It is trivially true at N0-1 (4*52^2=10816 < 1144^2). Fix: assert it with N0-1 instead of NN.
   l.27-37: check_zeros() accepts a list Z with a repeated entry (test e5). Harmless: that branch would be empty and give NOT CERTIFIED, and the printed list is strictly increasing. Fix: `all(b-a>1 for a,b in zip(Z,Z[1:]))`.
7. **[text] T3 l.133 "lists with enclosures"**: the files contain the centre of one box and the cluster spread, not enclosures. Fix: "lists with approximate values", or print the balls. Rigorous enclosures (radius < 1e-24) are in reviews/scratch_cert/g2_out_d*.jsonl.
8. **[observation] Wrong derivative formulas would not show in the output.** With a deliberately wrong sign in sigma_C, sigma_lambda, dA/dC or dA/dlambda the program still reports the same solution (test e4). So "the output looks right" is no evidence for ders()/Agrad(); their correctness rests on the derivation.
   I re-derived them and tested them against numerical differentiation (b1: relative error < 1e-26) and by containment tests (f1). Suggestion: add such a self-test to the program.
9. **[cosmetic]** l.28 "Z[1..7]" should be Z[1..M]; l.96 comment is garbled; l.4 and l.21 "Lemma 3.2" is Lemma 3.3 of T3 (already changed to the new numbering).
   In the consolidated text (solution/parts/s5.md, last paragraph) the "reader with a fresh context" should be described as what it is: a separate AI agent, not a human referee.

## Answers

**Q1. Is the logic complete? Yes.**
- Reduction: for lambda in (0,1), C>0 the function lambda d_1-w decreases strictly on each (z_{m-1},z_m) from +inf (m>=2) or lambda+d-1 (m=1) to -inf, so there is exactly one sigma_m there; b_1(r_j)!=0; so r_j=sigma_{m_j}, m_1<m_2<m_3<=16. Equal A means equal psi (d=2), equal H (d=3). Correct.
- Lemma 3.3: I re-derived (3.8), (i), (ii), (iii) and all constants; correct. Numerical confirmation without using the lemma: my exclusion program covers C in [0,infinity] and lambda in [0.0002,1] and finds no matched triple outside the stated range. Actual values: lambda r_3>=1.009, C/(bound (i) with r_1 in place of z_{m_1})<=0.982, C>=2.46 for m_1=1.
- Ranges in the code: lmax (l.114), Cm (l.115), C0 (l.116), LMIN (l.21) agree with the lemma, with margins 1e-4 (upper bounds) and 5% (LMIN, finding 3). m_1>=2: the range starts at C=0, where nothing is singular (w=1). m_1=1: C>=0.3.
- "out" test l.126: correct, because Cm increases with lambda and is evaluated at the right end lb.
- Covering: neighbouring boxes and halves share identical floats; the area of the terminal boxes, computed in exact rational arithmetic, equals the area of the full rectangle (e5, 5 index triples). Every box is contained in its ball mr(lc,hl) x mr(Cc,hC) (exact check on about 8,600 boxes, f1; slack 4e-16 > rounding error 1.1e-16).
- Every popped box is excluded, outside the range, verified or bisected; a failure ends the triple with NOT CERTIFIED, and a crash shows up as a missing triple in cert_summary.py.

**Q2. Is every step rigorous? Yes, after fix 1.**
- Float conversion is exact, `mr`, `union`, `contains_interior`, `upper/lower` behave as needed; comparisons with balls or NaN are False unless certain, and NaN "contains 0" (a1). All tests are used in the safe direction (`not f.contains(0)`, `if not gs<0`, `if not g2>r1*r1`, ...).
- Branch enclosure: the argument (solution path from the centre, derivative enclosed on S, N in int S) is a correct continuation argument; S lies between the verified zeros.
- ders(), Aval(), Agrad(): re-derived, correct. The replacement lambda d_1=w is legitimate on the solution set.
- udown(): recursion and starting enclosure correct (downward induction from n=infinity); "no denominator contains 0" together with s<NN gives b_n!=0 for all n. 2,700 values checked against mpmath, none outside (f2).
- Tail: m0, m1, Nn, Dn, v are mu_n/n, mu_{n-1}/n, numerator and denominator of U_n; correct; covers mu_n for n>=N0-1 and G_n for n>=N0-1; exact U_n lie in the enclosures up to n=10^6 (f2).
- Cross-multiplied U_n and D_2 comparisons and g: correct.
- Floats used as exact: only finding 1. The other float quantities (R, hl, hC, LMIN, lmax, Cm, step 0.9 v in check_zeros) are used consistently or have sufficient margins.

**Q3. check_zeros(): yes, it proves what it claims.** Exactly one zero within 1e-9 of each Z[m] (sign change; b_1'!=0 within 0.011), no other zero in (0,Z[M]+0.011]. Bounds: |J_1'|<=2/pi, |J_1''|<=1/2, |j_1'|<=1/3, |j_1''|<=1/4 from the integral representations; b_1>0 on (0,1].
Tampered lists (zero missing, shifted by 3e-9, spurious zero) are rejected; a repeated entry is not (finding 6).

**Q4. Formulas: agree.** mu_n, G_n, K_n^-, U_n, D_2, F, X, Y_0, Y_1, A, C against an own implementation from the definitions with Bessel functions: relative deviation <= 1.1e-49 (b1, 60 digits). g compared at all 1120 matched triples (c1).

**Q5. Independent verification.**
(a) Own solver (4 equations in r_1,r_2,r_3,lambda directly from the definitions, 45 digits) and own evaluation of all conditions at all 1120 triples: agrees with the output (|dlambda|<=6e-7, |dC|/(1+C)<=6e-5, |dr|<=5e-6, i.e. the box size). The certified lower bounds never exceed the true gaps.

| true extreme values (all 560 index triples) | d=2 | d=3 |
|---|---|---|
| min relative gap of U_n, n=1, 3<=n<=600 | 3.55e-4 at (6,12,13), n=5 (certified 3.23e-4) | 4.02e-4 at (6,8,14), n=26 (certified 3.67e-4) |
| min relative gap of D_2 | 0.179 at (1,3,4) | 0.0253 at (3,5,6) |
| min g/r_1 | 2.678 at (14,15,16) | 4.002 at (14,15,16) |
| closest to resonance: min abs(mu_n)/(n+1) | 1.5e-5 at (4,8,10) | 3.5e-5 at (6,13,14) |

(b) Exclusion with double arithmetic only, no Arb (d1-d4; safety inflation 1e-10): exactly one surviving neighbourhood per index triple, none for lambda in [0.0002, LMIN].
(c) **Own rigorous proof (Arb), structurally different** (no derivatives, no mean value form, no C-range):
 - g1: s_lo<sigma_m<s_hi on a box from signs of lambda d_1-w at two points (linear in lambda, monotone in C, s); Psi(s,lambda) is monotone in s for lambda<=1 (h1, sympy). Boxes given by their end points. lambda in [0.006,1] (d=2), [0.0035,1] (d=3), C in [0,infinity]: 2.5 and 0.9 million boxes; each exclusion confirmed in Arb.
 - g2: on the hull of the surviving boxes the interval Jacobian of (Psi_1-Psi_2,Psi_2-Psi_3) is regular, so there is at most one matched triple, enclosed to 1e-24; there all conditions are verified with b_n from Arb's Bessel functions, d_n from b_{n-1},b_{n+1}, tail n>=600 by the Mittag-Leffler bound for J_{nu+1}/J_nu. 1120 of 1120 proved.
 - g5: existence by a Krawczyk test, 1120 of 1120.
 Total about 20 CPU minutes. Limits: it also relies on Arb (part (b) does not) and on Lemma 3.3(ii) for smaller lambda. In a first version 15 triples (d=3) were undecided because Arb's half-integer Bessel functions are very wide for inexact arguments; I now evaluate at the exact midpoint and add the derivative bound. This concerned my program only.
(d) data/cert_final/: all 1120 lines agree with (a) and (c); same number of boxes per index triple as the superseded run.

**Q6. Attempts to break the code: all forced violations were reported.**
- n=2 included in the U_n test (U_2 is equal at every matched triple): FAILED U2. U_n made equal at n=1, 3, 40, N0: FAILED at that n; at n=700, 5000, 10^6: FAILED tailU. mu_30 shifted to 0 at r_1, r_2 or r_3, D_2 made equal, g>r_1 replaced by a false bound: FAILED. Root guess shifted by 1e-9: FAILED (branch).
- Unmodified conditions() at 253 parameter points where b_n=0, mu_n=0, G_n=0, U_n(r_2)=U_n(r_3) or D_2(r_2)=D_2(r_3) holds, also off-centre in boxes up to 3e-7: never accepted, always the right label (e3, e3b).
- Range of lambda or C cut below/above the solution: "no matched triple" (such an error would be visible, since every index triple has exactly one).
- Wrong signs in derivative formulas: not visible (finding 8).

## What I ran
a1 flint semantics; b1 formulas; c1 own solver + comparison; d1-d4 double-precision exclusion; e1-e5 mutation, true-zero, zero-list and cover tests; f1, f2 containment tests; g1, g2, g5 own rigorous proof (g1_out_*, g2_out_*); g3, g4 comparisons with data/cert and data/cert_final; h1 monotonicity (sympy);
h2 (outside the assignment): dPsi_m/dC=-1/U_1 resp. 1/(A^2U_1), and the ordering used in Step 1 of Lemma 5.3 of the consolidated text, hold numerically at all 1120 triples; re-run of the corrected code for M=7, both d (out7/). I did not re-run M=16 myself.
Reproduce the independent proof: `python3 g1_rigorous.py d k 4 80` (k=0..3, repeat until all are done; `g1_last.py` for the last triple of d=2), then `python3 g2_newton.py d k 4 80`, then `python3 g5_existence.py`.
