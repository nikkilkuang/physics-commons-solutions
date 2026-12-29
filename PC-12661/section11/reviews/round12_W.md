# Round 12, reviewer W: the passages edited last (carryover.md B1a(2), B2, B4, B5, B8; map.md)

Counts: 0 FATAL, 0 GAP, 4 MINOR, 4 COSMETIC. No verdict in the two files is wrong. All findings concern the dependency lists or wording.

## Item 1 (B1a, Remark (2))
Re-derived. phi = (rho_bar - m')^+ on B_R, 0 outside: zero on r = R by the choice of m', zero on Gamma because m' >= 0, continuous (Lemma B.1), finite energy, bounded support, not required to vanish on sigma. So it is admissible in (B0.3), and (B0.3) gives int_{B_R}|grad phi|^2 = 0, hence phi = 0. m' = 0: 0 <= rho_bar <= 0 on B_R; Step 2 with m = 0, w_2 = 0 also gives rho_bar <= rho for r >= R. m' > 0: p has r = R > R_0 and is off the axis, not on sigma, not an e_l; a local maximum makes Re h, hence rho_bar, constant near p (Lemma B.1 only), against rho_bar <= Phi < m outside. Neither Lemma B.2 nor connectedness of O_{>0} enters. Correct, both cases complete.
- C1 (COSMETIC). m and m' are both used; "so m = m'" is not said. Also the connectedness of O (i.e. of M) is enough, because the extended phi has zero gradient on all of O; B6 is not needed. Fix: add "so m = m'"; optional: replace the reason.

## Item 2 (B2, "Used in")
Lemma 11.3 does not need (2.9): E stands on its right-hand side with a positive factor, so the inequality is trivial for E = infinity. Both absorptions in 11.6 are real uses (E/2: l. 1384 with l. 1006; C h E: l. 1387 and 1389). 12.2(b) (l. 1420) and 12.4 (l. 1481) are uses.
- M1 (MINOR). (2.9) is not used in 11.5. Proposition 11.4 (l. 1307) assumes E <= C' Lambda, which contains E < infinity; for E = infinity it is void, for the same reason as 11.4. The files treat 11.4 and 11.5 differently. Places: B2 "Used in"; B8 "The boundary term" ("E < infinity (B2)"); map.md, row "(2.9)" (l. 1307, 1338) and Table 2, row 11.5. Harmless (one use too many). Fix: "11.5 assumes it (E <= C' Lambda); 11.6 verifies this hypothesis with (2.9)".
- M2 (MINOR). B2 "Used in" omits a use of A2 that map.md lists as (V): U -> 0 at infinity, uniformly up to the axis ("u = 0 near infinity", l. 1312, hence also the bounded support of the test function in (11.8), l. 1318; and U' -> 0, l. 1481). The argument is in B2 (rho_bar = rho h, h - 1 = O(r^-2)), only the place is missing. It is also missing in Table 2, rows 11.5 and 12.4. Fix: add it in these three places.

## Item 3 (B4, "Used in")
True. (11.1) and (2.7): C_S = 1 where grad f = 0, any frame. (11.7) uses |grad f|^2 dx = Y f_1^2/C_S dV; (11.10), (11.11) carry S/W; the bound of D uses f_1^2/C_S and C_S <= 2 + 2S^2/W. All are trivial or frame independent where grad f = 0.
U Lipschitz: Lemma B.7 gives Y > 0 smooth on the compact manifold B_R-bar in M (Gamma, poles, e_l, Sigma included). For r >= R: q_bar = q is smooth, the first two cases of the proof apply for r > R, and at r = R the last case holds from outside. The two one-sided limits agree on r = R off the axis (rho_bar continuous, b smooth), and at Gamma by continuity of h_1/b_1. So Y is continuous and smooth up to r = R from both sides, and U = log Y is Lipschitz on M up to Gamma and across r = R; near infinity U -> 0 with bounded gradient. f is Lipschitz as well. (Less would do for Step 1, but the sentence is not wrong.)
- M3 (MINOR). Apparent circle between the files. map.md, (V) row of A4(ii), says that Lemma 11.1(iii) at the poles (l. 1269) uses A4(ii), "with changes (same)", i.e. Lemma B.7; the proof of Lemma B.7 at a pole cites Lemma 11.1(iii) for d rho_bar != 0. There is no real circle: the Hopf lemma needs only the smoothness part of B.7, which does not use Lemma 11.1(iii); only the positivity part (h_1 != 0) does. B4 "Used in" does not list l. 1269. Fix: in the map entry, "only the smoothness part of Lemma B.7; its positivity part uses this lemma"; add l. 1269 to B4 "Used in".

## Item 4 (B5, "Used in")
True. (11.8): zeta~^2 theta_0 rho_bar has bounded support, vanishes on Gamma, is free on sigma, and has finite energy since int rho_bar^2 |grad zeta~|^2 dA <= C Lambda eps_c; so (B0.3) is the displayed identity. l. 1399: for psi on the double use psi + psi o r in (B0.3).
The limit is right. With phi = chi(r) min(rho_bar, 2L'), (B0.3) gives int chi |grad min(rho_bar,2L')|^2 = - int min(rho_bar,2L') <grad chi, grad rho_bar>; since R'' > 4R > R, rho_bar is smooth near r = R'', and chi -> 1_{r<R''} gives int_{B_R''}|grad min(rho_bar,2L')|^2 = oint_{r=R''} min(rho_bar,2L') d_n rho_bar dl <= 2L' oint |grad rho_bar| dl, for every R''. (Numerical check with rho_bar = Re(Z + 1/Z), four cases: both sides agree to 1e-4, and the cut-off version converges to them.)
- C2 (COSMETIC). "The first step of A5" is called "Step 0" in A5 and in B5, and both also have a "Step 1". Fix: "Step 0 of A5" (also in map.md). A further use of the Neumann condition for rho_bar is the flux identity in l. 1301 (no flux through sigma); it is proved in B1b (d(Im h) vanishes along sigma) but not listed here or in the (V) row.

## Item 5 (B8)
"Not listed ...": true; each constant is absolute or depends on the data only, and Lemma 6.2(i) uses B1a only through f N <= 3TM. Crude bound: true; with j_a >= j_a(R, lambda_1), small h and eps_1 <= eps_1(R,T,M), (11.6) gives E <= 16 pi m + E/2 + C(1+R) with C = C(data), and Lemma 6.2(ii) has a constant without j_a, so the choice of j_a is not circular. eps_2^0: true; the proof of Lemma 6.3 needs N <= 3M in (6.7) and "w > 0 only if E' < 2E_1"; N >= delta, (4.4), "Y > delta where w > 0" need no bound, as B1a says.
Last paragraph: true. The tube condition depends on the data and R only and is available, because R is chosen before j_a. C(K_0), C_R, C_*, gamma' occur only in the existence proof.
- C3 (COSMETIC). The condition is not new and not specific to B5 and B7: [A 4.2], l. 798, already requires it for the set D_a ("always taken so large that ..."). New is only "without exceptional orbits" and d_t b for d_rho b. Fix: add "(already required in [A 4.2]; new is only: no exceptional orbits)".

## Item 6 (map.md)
All line numbers of the (V) entries, of the row "(2.9)" and of the changed rows were compared with proof.md: 1253, 1265, 1269, 1274, 1276, 1293, 1307, 1311-1313, 1318-1322, 1338, 1346, 1352-1353, 1363, 1380, 1382, 1384, 1386-1390, 1397, 1399, 1420, 1474-1481, 1670. All are right, and the contents are right apart from M1-M3. Rows 11.1, 11.4, 12.1 of Table 2 agree with Table 1.
- M4 (MINOR). Table 2, row 11.2, was not updated: Table 1 now has 11.2, l. 1276 ("(2.7) holds unchanged") under A4(i), but the row names only A2, A3, A4(ii). Fix: add "(2.7) where grad f = 0 (A4(i))".
- C4 (COSMETIC). Table 2, row 11.6, "otherwise consequences of 11.3-11.5 only": l. 1386 and 1388 also use Lemma 11.1(iv) (rho_bar <= Lambda on sigma), (11.2) and (11.4). Fix: "11.1-11.5".

## Verdicts
Item 1: NOT REFUTED
Item 2: NOT REFUTED BUT INCOMPLETE (11.4 is right; M1, M2)
Item 3: NOT REFUTED
Item 4: NOT REFUTED
Item 5: NOT REFUTED
Item 6: NOT REFUTED BUT INCOMPLETE (M1-M4, C4)

Not checked: the rest of the two files (in particular B1b, B3 with Propositions B.6 and B.6', B6, the map entries without (V)), the scripts in checks/, and the quoted regularity theorems, which I took as given.
END OF REPORT
