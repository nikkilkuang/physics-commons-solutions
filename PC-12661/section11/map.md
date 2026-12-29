# Map of the places in Sections 11-14 where A1-A7 are used (milestone M1)

Line numbers are those of `../proof.md`. "l." = line. "Cons." = the place only uses the conclusion of the repair.
The last column says what the single use needs. The verdict per repair is in `carryover.md`.
The map was made by reading l. 1249-1707 completely and by a search for every phrase that refers to Sections 2-7, to the conjugate
function, to the bounds 4R and 8R, and to the interface r = R. The rows marked (V) were added on 2026-12-29 after a reviewer had made a
list of their own from proof.md alone (round 11). They need no argument that `carryover.md` did not already contain.
(W) and (X) mark corrections after rounds 12 and 13.

## 1. Table by repair

| Repair | Place | How it is used there | Verdict for this use |
|---|---|---|---|
| A1, first half: rho_bar <= pi R < 4R on B_R, for every measurable qbar as in A0 | Lemma 11.1(ii), l. 1257, 1267 | the text says "is the proof of the first part of Lemma 2.2(ii), which uses only the region r > R and the maximum principle"; (F2) is not available (no global map) | with changes: (F2) replaced by a local statement |
| | Lemma 11.1(iv), l. 1271 | "For large s', the level set is contained in {r > R}" (cons.; boundedness on B_R is enough) | verbatim |
| | 11.3, l. 1290 (Section 4, Theorem 4.1) | Y <= Y_max = 8R exp(2 j_a) on D_a, for fixed points; sup bound for all *inputs* in A5 | with changes (same proof as Lemma 11.1(ii); for inputs f need not be constant on sigma) |
| | 11.3, l. 1288 | err_R <= C R^(3-2 vartheta) in (11.5), from (3.8), step (d) (cons.) | verbatim |
| | 11.3, l. 1291 | Lemma 6.2(ii): boundary term and the integral of Y; (6.4): integral of Y over R_3/2 <= r <= R_3 (cons.) | verbatim |
| | 11.3, l. 1290 (Section 5), l. 1291 (Lemma 6.2: f N <= 3TM in (6.3) and in the boundary term, hence (6.4); Lemma 6.3: (6.7)); 11.5, l. 1332-1333 ((11.11)) and l. 1352-1353 (bound of D after (11.12)); 11.6, l. 1380 ((11.13), through Lemma 6.2(i)) | N <= 3M (upper half of (N1)), proved for Y <= 2 Y_max; the constant does not depend on R (cons.) | verbatim |
| | 11.1, l. 1252 (conditions of 2.3 on N, which solutions must satisfy in Lemma 11.2 and (11.5)); 11.3, l. 1290 (Section 5), l. 1291 (Lemma 6.3: w > 0 only where b > e^(-2 j_a), r < R/4, and only if E' < 2 E_1); 11.4, l. 1299 (Omega_a in B_{R/4}) | N = delta, w = 0 where lambda >= lambda_1 ((N2), (N4)), proved for Y <= 2 Y_max (cons.) | verbatim |
| | 11.4, l. 1301 | rho_bar <= 8R for r <= 4R (cons.) | verbatim |
| | 11.6, l. 1380, 1384 | (11.13): Caccioppoli in 3R < r < 6R; crude bound of the sigma-integral by CR (cons.) | verbatim |
| | 11.6, l. 1382 (V) | err_R and the factor in (6.4) when R_1, R_3 are chosen (cons.) | verbatim |
| | (11.6), l. 1293; (11.10), l. 1338; Prop. 11.5(b), l. 1390; 14.2, l. 1697 | (4.4), and (N5) in 14.2 | not a use of A1: N >= delta, (4.4), "Y > delta where w > 0" and (N5) follow from the definition (4.3) for every Y > 0 (checks/check_coupling.py) |
| A1, second half: abs(z_bar) < 8R on B_R | in Part I only in Lemma 6.1 (and in the choice of the cut-off of (6.9), where only abs(Z_bar) <= L is used) | z_bar is multivalued if O-hat is not a disc | if O-hat is not a disc, the statement has no meaning as it stands (if it is a disc, it holds, with z_bar = 0 on one of the sigma_i); with changes: conjugate function carried down the gradient lines |
| | 11.4, Lemma 11.3, l. 1297-1301 | replaces Lemma 6.1; uses m(Gamma') <= CR instead of the bound of z_bar | the printed proof is correct; second proof from the changed A1 (B1b) |
| | 11.6, (11.13), l. 1377 | replaces (6.9): rho_bar <= L' instead of abs(Z_bar) <= L | no bound of z_bar used |
| | 12.3, 12.4, 14.1, 14.2 | coordinates of the universal cover; bounded sets there are controlled by Lemma 12.3 and (14.2) | not used |
| A2: flux at infinity = 16 pi m | Lemma 11.2, l. 1281 "including the fluxes at infinity" | (F3) and the expansion Z_bar = Z + i a_0 + sum gamma_n Z^-n | with one change: (B2.1) replaces (F3) |
| | (11.5), (11.6), l. 1288, 1293 | through Lemma 11.2 (cons.) | verbatim |
| | E < infinity, i.e. (2.9): used in 11.6 (absorption, l. 1384 (V) and l. 1386-1390; this gives the hypothesis E <= C' Lambda of Prop. 11.4, so 11.5, l. 1307 and 1338, does not need (2.9) (W)), Prop. 12.2(b), l. 1420, Prop. 12.4, l. 1474-1481 | needs the finite limit of the flux at infinity (cons.) | verbatim |
| | 11.5, l. 1311-1312 ("u = 0 near infinity"); 12.4, l. 1481 (U' tends to 0) (V) | U tends to 0 at infinity, uniformly up to the axis; it follows from rho_bar = rho h, h - 1 = O(r^-2) (A2) and b = rho exp(-U_g), U_g = o(r^(-1/2)), (1.2) | (B2.1) |
| | 11.3, l. 1290: (S3) contains E' <= E < infinity with the words "(finite by (2.9))", (4.5), l. 809 | only finiteness of E', which is an integral of a continuous function over the compact set D_a | harmless |
| | 13.4, l. 1599, uses (F5); its proof, l. 1086, uses "the flux argument of Lemma 2.3" | flux at infinity of the explicit map Psi_0; U_0 = -m_0/r + O(r^-2) by (8.1), alpha_0 = O(r^-2) by the orbit metric of the extreme Kerr-Newman slice, so the flux is 16 pi m_0 directly | harmless; no general orbit surface occurs |
| A3: d Z_bar != 0 on the interface | Lemma 11.1(iii), l. 1269 (points of Gamma on the interface) | the bracket uses a conformal coordinate w, "dw != 0" | with changes: A3 for w, not for Z_bar |
| | Lemma 11.1(iv), l. 1271 | "Z_bar is a local coordinate on {rho_bar > Lambda}, also at the interface" | with changes (same) |
| | Lemma 11.2, l. 1281 (flux at the interface) and l. 1283 (critical point on the interface) | the text already allows x_i on the interface; the literal A3 would exclude it | literal statement fails (Prop. B.6; it can be restored for solutions with large R and kappa R^2 <= 1, Prop. B.6'); with changes: A3 for w, flux computed in w |
| | Lemma 11.3, l. 1299-1301 | gradient lines and the closed form d z_bar across the interface | with changes (local isothermal homeomorphism is enough) |
| | 11.5, Step 1, l. 1316: Sobolev inequality on {rho_bar > Lambda} = {rho > Lambda} in R^3 for a function that is Lipschitz on M | Z_bar must be bi-Lipschitz, or at least quasiconformal, across the interface where there are no critical points | with changes: B3, item 3 |
| | 12.1, l. 1397-1401; 12.2, l. 1429-1435 | Riemann surface structure of the double across the interface; orders of critical points on the interface | only local isothermal homeomorphisms are needed |
| | 12.4, Prop. 12.4(a), l. 1472 (Psi' in the class W) | the potentials are smooth in Z, the coordinate on the cover is conformal for qbar; regularity of the charts at the interface | local isothermal charts in W^{1,2} are enough (B3, item 6) |
| A4(i): points with grad f = 0 | 11.3, l. 1288 "The computation is pointwise" -> (11.5) | the frame e_1 does not exist there | verbatim |
| | 11.5, (11.10), (11.11), l. 1328-1334 | same frame; the terms carry the factor S/W or (1-k) | verbatim |
| | 11.3, l. 1291, and 11.6, l. 1378-1380: zeta_1 = e_1(zeta) in Lemma 6.2 and (11.13); n_1 and K_11 in (6.5) (Lemma 6.3) | same frame; the terms carry the factor S/W or (1-k) | verbatim (put zeta_1 = 0 where grad f = 0) |
| | 11.1, l. 1253 ((11.1)); 11.2, l. 1276 ("(2.7) holds unchanged"); 11.5, l. 1311-1313 ((11.7)), l. 1352-1353 (f_1^2/C_S in the bound of D) (V) | the frame and (2.7) at points with grad f = 0 | verbatim (C_S = 1 there, so any frame can be used; (2.7) is an identity of densities) |
| A4(ii): divergence theorem for X = (Y/N)(P(xi) + kappa f xi) | 11.3, l. 1288 "the boundary terms are the same" -> (11.5) | regularity of Y near the axis, at the poles, at the interface; A4 uses the doubled picture | with changes: local charts |
| | 11.3, l. 1290: "Y = rho_bar/b is smooth and positive there" (at the zeros of d rho_bar) | regularity of Y | with changes (same) |
| | 11.3, l. 1291 -> (6.3) in Lemma 6.2 | integration by parts with the weight zeta^2 f Y N | with changes (same) |
| | 11.2, l. 1276 (alpha = 0 on Gamma), l. 1281 (poles); 11.5, (11.10), (11.12), l. 1328, 1349 | regularity of rho_bar up to sigma and Gamma | with changes (same) |
| | 11.4, l. 1299: "the argument of Lemma 6.1 applies" on the gradient lines | U absolutely continuous along almost every gradient line, also across the interface | with changes (same) |
| | 11.6, l. 1378-1380: Lemma 6.2(i) with zeta'(rho_bar) zeta''(r) | the cut-off must be Lipschitz on M, so rho_bar must be Lipschitz up to Gamma and the interface | with changes (same): rho_bar = b Y with Y smooth |
| | 11.1, l. 1269 (regularity at the poles, for the Hopf lemma); 11.2, l. 1274 (definition of Y and U); 11.5, l. 1311-1313 (the function u in (11.7) must be Lipschitz on M, so U up to Gamma and across the interface) (V) | regularity of rho_bar and Y | with changes (same; for l. 1269 only the smoothness part of Lemma B.7, because its positivity part at a pole uses Lemma 11.1(iii) (W)) |
| A5: C^{1,alpha}(D_a) bounds for inputs | 11.3, l. 1290 "regularity at Sigma" | chart (log r, theta) and (F1) are not available; cone points in D_a | with changes: finite atlas, weak form as definition, slices |
| | 11.1, l. 1265 ("as in 5.1"); 11.1, l. 1271, 11.2, l. 1281 (flux at Sigma, from l. 688; expansion at the y_j on sigma; reflection at the poles) and 11.4, l. 1299 (conormal derivative of rho_bar zero on sigma) (X); 11.4, l. 1301 (no flux of rho_bar through sigma in the divergence theorem) (W); 11.5, l. 1318-1322 (second half of (11.8)); 11.6, l. 1380 (test function min(rho_bar, 2L')); 12.1, l. 1399 (rho_bar is harmonic on the double) (V) | weak form of the rho_bar equation with test functions that are free on sigma (Step 0 of A5; in Part I it comes from (F1)) | with changes: it is the definition of rho_bar, (B0.3) |
| A6: continuity and compactness of T | 11.3, l. 1290 "with the continuity in the energy norm given in 5.1" | angular Poincare inequality in Step 2 | with changes: Poincare inequality on B_R for functions vanishing on Gamma |
| A7: C^{2,gamma} in the 3D region | 11.3, l. 1290 "All other arguments of Section 5 are local" | two caps -> 2 N_Sigma caps, circles of the axis | verbatim, with another count |
| A5-A7 through Theorem 4.1 | 11.3, l. 1293; 11.5, l. 1346 (X_j finite for the given solution); 11.6, l. 1363; 12, l. 1397; 14.1, l. 1670 (V) | existence of solutions of (S1)-(S3) (cons.) | verbatim |

## 2. Table by section (what each section needs)

| Section | Needs |
|---|---|
| 11.1 | A1 (first half), A3 (for w), regularity at the poles (A4(ii)), the frame in (11.1) (A4(i)), the weak form (A5, Step 0) |
| 11.2 | A2, A3 (for w), (2.7) where grad f = 0 (A4(i)), regularity of Y (A4(ii)), conormal derivative of rho_bar zero on sigma (A5, Step 0) |
| 11.3 | A1 (first half, also for inputs), A2 (through Lemma 11.2), A4(i), A4(ii), A5, A6, A7; A8 (checked in the package) |
| 11.4 | replaces the only use of A1 (second half); A1 (first half), A3 (for w), A4(ii) (regularity of U), no flux of rho_bar through sigma (A5, Step 0). (2.9) is not needed: Lemma 11.3 is trivial if E is infinite |
| 11.5 | A1 (first half, through Lemma 6.3 and through N <= 3M in (11.11) and after (11.12)); A4(i), A4(ii) (regularity up to sigma, Stokes), A3 (for w; Lemma 11.1(iv) and the Sobolev inequality in Step 1), U tends to 0 at infinity (A2; (2.9) is not needed, since E <= C' Lambda is a hypothesis), the weak form in (11.8) (A5, Step 0); A5-A7 through Theorem 4.1 (X_j finite, l. 1346) |
| 11.6 | A1 (first half); A4(i), A4(ii) for the cut-off in (11.13); the weak form in (11.13) (A5, Step 0); (2.9) (A2); otherwise consequences of 11.1-11.5 only |
| 12.1, 12.2 | complex structure of qbar across the interface; the weak form at sigma (rho_bar is harmonic on the double); (2.9) in Prop. 12.2(b) |
| 12.3 | nothing |
| 12.4 | (2.9), and U' tends to 0 at infinity (A2); complex structure of qbar across the interface (A3 for w) |
| 13 | nothing on the orbit surface (l. 1485: maps on R^3 only); (F5) in 13.4 uses the flux at infinity of the explicit map Psi_0; 13.6(b) refers to 7.2 (A9, outside the target) |
| 14 | only through Propositions 11.5 and 12.4; 14.2 refers to 7.2 and repeats the sentence corrected by A9 |

## 3. Uses of Lemma 6.2 (A8)

11.3 (Lemma 6.2 itself, (6.4)), 11.6 (11.13) are listed in A8. 11.6, l. 1384, "j_a, gamma, eps_1: as in Proposition 6.5" uses Lemma 6.2(ii);
the table of A8 does not list this place, but (ii) contains no cut-off. No other use was found in Sections 11-14.
