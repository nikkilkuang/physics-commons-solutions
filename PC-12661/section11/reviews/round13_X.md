# Round 13, reviewer X

Read: carryover.md l. 30-152, 238-275, 340-362; proof.md l. 584-588, 688, 779-812, 1249-1390, 1470-1481 and, in part, 937-975, 1001-1012, 1397-1436; map.md completely.
Counts: FATAL 0, GAP 0, MINOR 1, COSMETIC 3.

## Findings

**F1 (MINOR; items 4 and 6).** carryover.md l. 267 lists where the condition "test functions free on sigma" (conormal derivative of rho_bar zero on sigma) is used for rho_bar itself, and map.md (Table 1, row A5) lists the same places. The list has l. 1301 but not the other uses of the same fact: l. 1271 (Lemma 11.1(iv): the maximum of rho_bar on sigma_i "is a critical point because the conormal derivative is 0") l. 1281 (Lemma 11.2: the flux at Sigma is taken from the proof of Lemma 2.3, whose paragraph "Sigma", l. 688, starts with d_n rho_bar = 0) and l. 1299 (Lemma 11.3: a gradient line "does not end on sigma, because grad rho_bar is tangential there"). Accordingly row 11.2 of Table 2 does not name it. No mathematical gap: these uses follow from Lemma B.1 (h(conj w) = conj h(w) on sigma), hence from (B0.3), and from Lemma B.3(b). Fix: add the three places to both lists and "conormal derivative zero on sigma (A5, Step 0)" to row 11.2, or say "for example".

**F2 (COSMETIC; item 5).** carryover.md l. 352: "The proposition uses the bound of rho_bar on B_R only through Lemma 6.3 and through N <= 3M". It is also used qualitatively through Lemma 11.1(iv), which the same paragraph names (map.md, Table 1, second row: "boundedness on B_R is enough"). The conclusion that R, j_a, gamma, eps_1 do not enter the constants is right. Fix: "The constants of the proposition depend on the bound only through ...".

**F3 (COSMETIC; item 6).** map.md, Table 2, row 11.5 does not list "A5-A7 through Theorem 4.1 (X_j finite for the given solution, l. 1346)", which the last row of Table 1 lists for 11.5. Fix: add it.

**F4 (COSMETIC; items 2 and 6).** carryover.md l. 131 and map.md (Table 1, row A2) say that "U -> 0 at infinity" "is the step rho_bar = rho h, h - 1 = O(r^-2)". This is one half: U = log(rho/b) + log h also needs b = rho e^(-U_g) with U_g = o(r^(-1/2)) from (1.2), which is an input for general M (carryover.md l. 149). The assertion is right. Fix: add "and b = rho e^(-U_g), U_g = o(r^(-1/2)), from (1.2)".

## Checks per item

1. m' >= 0 since rho_bar = 0 on Gamma. (rho_bar - m')^+ is continuous, 0 on r = R and on Gamma, so its extension by 0 is in H with bounded support and may be nonzero on sigma: admissible in (B0.3). This gives the integral 0. O is connected and the extension is 0 for r > R, so it is 0. m >= m' is trivial. The case m' = 0 and the use in Step 3 are right.
2. Lambda is finite (finitely many critical points), so E <= C' Lambda contains E < infinity. In 11.5, E occurs only in (11.7), l. 1338 and (11.9), always bounded by the hypothesis; Lemma 6.3 uses only E' < 2 E_1 (N4). In 11.6 the absorptions (crude bound as in 6.6, "E <= 16 pi m + E/2 + C(1+R)"; l. 1387-1388) need (2.9). U -> 0 is used at l. 1312 (both terms of u vanish near infinity) and at l. 1481. It follows: U = U_g + log h with U_g = o(r^(-1/2)) uniformly (F4); at l. 1481 also l -> 0 near infinity by (12.4).
3. The smoothness part at a pole uses (B0.2), reflection in t, the weak form with test functions free on d = 0, and Neumann regularity; not Lemma 11.1(iii). Only "h_1 != 0" uses it. The proof of Lemma 11.1(iii) (Hopf lemma) uses rho_bar > 0 off Gamma, not Y > 0. N is constant near Gamma by definition. No circle.
4. l. 1301 is the divergence theorem on B_R' with parts of sigma in the boundary; the flux through sigma is 0 by (B0.3). carryover l. 127 says the same with d(Im h), which vanishes along sigma. Consistent.
5. The parenthesis on E is right (see 2). N <= 3M is used in (11.11) (S^2/W <= 3M S^2/(NW)) and for C_S <= 2 + 2 S^2/W in the bound of D; the other steps use N >= delta, w <= 2, c <= 11/10. proof.md l. 798 requires the tube with d_rho b > 0 "always", in 4.2; the absence of exceptional orbits is new. (d_rho b has to be read as d_t b where r <= R_0; the table of B8 says so.)
6. The three (W) entries agree with items 2, 3, 4 and with the line numbers in proof.md (1301, 1307, 1312, 1338, 1384-1390, 1481 checked). Rows 11.2, 11.4, 11.5, 11.6, 12.4 of Table 2 agree with items 1-5 and with Table 1, except F1 (row 11.2) and F3 (row 11.5).

## Verdicts

1. NOT REFUTED
2. NOT REFUTED (F4 is wording)
3. NOT REFUTED
4. NOT REFUTED BUT INCOMPLETE (F1)
5. NOT REFUTED (F2 is wording)
6. NOT REFUTED BUT INCOMPLETE (F1, F3)

Not checked: the proofs of Lemmas B.1-B.3 and B.5 (used as stated), all of the proof of Lemma 6.3 line by line, the scripts, and all other passages of the two files.

END OF REPORT
