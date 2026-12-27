# Round 8, referee K: the horizon (Sections 1, 2.1, 2.2, 2.4, 7, 8, 9, 10)

Text reviewed: `reviews/solution_as_reviewed_round8.md` (942 lines; line numbers refer to it). Fresh context; I read only the files that I was allowed to read
(and `jets.py`, which `check_kerr.py` imports).

**Taken for granted, not checked here:** the data of Section 6 exist: smooth, vacuum, equal to the Kerr slice with M = 1 on M_- ∪ S ∪ {r <= r_a}, equal to the
Kerr slice (1 - eps, 0.6/(1 - eps)) for r >= 22, and within O(sqrt(eps)) of Kerr in every C^k on the shell. Everything below is conditional on this.

## Verdicts

| Part | Verdict |
|---|---|
| Item 1 of Theorem A, near S (Section 2.2) | **PASS** |
| Item 3 (outermost, strictly area-minimizing; Section 7) | **PASS** (F2 is a wording point) |
| Item 4 (no continuous symmetry; Section 8) | **PASS AFTER MINOR FIXES**: item 4 itself is proved; only the remark that item 5 survives the change needs F1 |
| Corollary (Sections 1 and 9) | **PASS** |
| Paragraph on exterior conditions (Section 9) | **PASS AFTER MINOR FIXES** (F1) |
| Corollary 10.1 (Section 10) | **PASS** (F3, F4 are wording points; its item 5 inherits F1) |

I looked for a gap and did not find one. No finding is FATAL or MAJOR. All findings are MINOR or TYPO; none changes a statement of the theorem.

## How it was checked

*By argument:* every step of 2.2, 2.4, Appendix B, 7, 8, 9, 10 was derived again; details under the tasks.
*Numerically, with my own code* (`reviews/scratch_k/`): `k1_slice.py`, `k1b_slice.py` (computer algebra), `kruskal.py` (Kerr in Kruskal-type coordinates T, X, theta, phi - Omega_H t, own derivation; Ricci tensor
< 5e-12 at five points, on and on both sides of the horizon), `k2_cut.py`, `k2b_effects.py` (Section 10), `k3_kid.py` (KIDs), `k4_norm.py` (weighted norm), `k5_competitors.py`, `k6_graph.py`, `k7_inv.py`.
*Author's scripts*, run from a private copy: `check_kerr.py`, `check_numbers.py`, `check_kid.py`, `check_future_cut.py`, `check_weyl.py`. All print `True`, and they test what Section 11 says. (Check 3 tests the formula for H
in (7.1) only; (7.2) and the positivity are proved in the text, not in the script.)

## Task 1. The data near S

Derived from the Carter form of the Kerr metric. With r = r_+ + s^2, Delta = s^2 (r - r_-):
g_ss = 4 Sigma/(r - r_-); (N/s)^2 = Sigma (r - r_-)/D, at s = 0 equal to (r_+ - r_-) Sigma_+/(r_+^2 + a^2)^2 > 0; K_{s phi} is even in s and regular; K_{z phi} = s times an even regular function; all other components of K are 0.
So s -> -s is an isometry of g and maps K to -K. Its fixed point set S is totally geodesic, and K restricted to TS is 0. So H = tr_S K = 0 and theta_+ = theta_- = 0.
Smoothness at the poles: beta - beta(r_+) = s^2 b(s^2, z) with b smooth, so d beta/N is a smooth 1-form, and K = -(D/(2 N Sigma))(d beta ⊗ eta° + eta° ⊗ d beta) is smooth. Area = 2 pi ∫ sqrt(D) dz = 4 pi (r_+^2 + a^2) = 72 pi/5.
*Tested:* the data induced on T = 0 by the Kruskal-type metric agree with (2.4)–(2.6) and with K_{s phi} of l. 114, sign included, for s > 0 and s < 0 (largest difference 5e-15).

*Is S future?* If "future MOTS" means theta_+ = 0 for the future outgoing null normal (the usual meaning in the literature on the Penrose inequality), yes. With the definition of l. 58 (theta_- <= 0 allowed), yes. If theta_- < 0 is required, no; then Corollary 10.1 is needed, and the text says so.

## Task 2. Section 7.1

H = div nu = (1/sqrt(A_1)) d_r ln sqrt(D): this is (7.1). d_r D - (4 r^3 + 2 a^2 r) = 2 a^2 r z^2 + 2 a^2 m (1 - z^2) >= 0 (so the bound holds for every r > 0). tr_{S_r} K = 0, since K_zz = K_phiphi = 0 and the metric of S_r is diagonal. With theta_± = tr K ± H (l. 86) theta_+(S_r) = H(S_r).

(7.3) is proved for all r > r_+ with one eps_0. For r <= r_a and for r >= r_b the data are exact Kerr slices, so the limits r -> r_+ and r -> infinity, where H -> 0, need no uniform bound. Only the closed shell needs smallness of eps.
There the minimum of H for Kerr is 0.0211 (at r = r_a, at the poles). What is used: closeness of g in C^1 and of K in C^0 on the closed shell. (6.4) and item 5 give more.

## Task 3. Section 7.2

The proof is correct. The closure of E ∩ M_+ in S ∪ {r_+ < r <= R} is compact, r has no local maximum on the open set E, so r-bar > r_+ is attained at a point of ∂E, E lies locally in {r < r-bar}, and the normals agree. With ∂E at height -u, u >= 0, u = 0 at the point, H_{∂E} = H_{S} + Delta u >= H_S.

*The definition of l. 52–56 is at least as strong as the usual ones.* (i) No weakly outer trapped surface other than S encloses S. (ii) M_- itself is admissible (theta_+(S) = 0), so the union of all E with theta_+(∂E) <= 0 is exactly M_-, and S is the boundary of the trapped region.
(iii) In fact H(S_r) > |tr_{S_r} K| for small eps, so the same proof excludes surfaces with H <= |tr K| and works for (g, -K). S is then also the outermost past and the outermost generalized horizon (optional remark).

| Competitor | Covered? | Does it matter? |
|---|---|---|
| several components | yes: E need not be connected. Also each component alone, because every closed embedded surface in M_K ≅ R^3 minus a point separates; take for E the side away from the designated end | – |
| crosses S, touches S, contains part of M_- | yes, only E ∩ M_+ ≠ ∅ is used. Test: 375 random surfaces that cross S or S_eta, none with max theta_+ <= 0 | – |
| E contains the other end | yes; ∂E is compact, and only E ∩ M_+ has to be bounded | – |
| surface that does not bound | does not occur among closed embedded surfaces in M_K | – |
| normal pointing towards S (E contains the designated end) | excluded by the definition | no, this is not "outer" |
| immersed only | excluded. If the chosen normal is +nu at the point where r is largest, the proof applies; if it is -nu there, the surface is not outer trapped in any usual sense | no |
| only C^{1,1}, theta_+ <= 0 almost everywhere | excluded by "smooth"; true all the same: at the minimum of u, Bony's maximum principle for W^{2,∞} functions contradicts a^{ij} u_ij <= -theta_+(S_r)/2 < 0 a.e. | no |

## Task 4. Section 7.3

*Field:* S ∪ {r_+ < r <= R} is compact, nu is smooth on a neighbourhood of it (near S it is ∂_s/|∂_s|); multiply by a cut-off with values in [0, 1]. *Gauss–Green:* V has compact support, so it can be used for E and for the unbounded set M_-; the outward normal of M_- is nu. *Strictness:* H > 0 on E∖M_-, which has positive volume.
*Infinite perimeter:* (7.4) is trivial. *Truncation:* for almost every rho, H^2(∂*E ∩ S_rho) = 0 and Per(E_rho) = Per(E; {r < rho}) + H^2(E ∩ S_rho). *Sequence:* the radii with H^2(E ∩ S_rho) < 1/j beyond any bound have positive measure, so rho_j can be chosen outside the null set; monotone convergence gives (7.4). The text does not say these three small things (F2).

*Other definitions of enclosure:* smooth regions; sets of finite perimeter; a closed set Z that separates S from the end (the part cut off is a set E with Per(E) <= H^2(Z)); integral currents T = S + ∂Q in S ∪ M_+ (the mass is the sum of Per{u >= k} for u = 1_{M_-} + theta_Q, and {u >= 1} is an enclosure in the sense of the text). In all cases the area is >= Area(S), with equality only for S.
A set of finite perimeter with |E∖M_-| = ∞ contains the end up to finite volume (isoperimetric inequality), so the condition of finite volume excludes nothing that encloses S. *Tested:* 1982 random enclosures of S and of S_eta, all with area > 72 pi/5.

## Task 5. Section 8

*Order of choices:* eps first, then eta = eta(eps). Correct. On 23 <= r <= 24 the minimum of H is positive, so (7.3) persists. *Tested:* on the graph with kappa normalized to maximum 1, H(S_r) in [0.0801, 0.0828] and theta_+ in [0.078, 0.085] for eta = 0.01. Items 1 and 2 (on r >= 24) and 3 hold. For item 5 see F1.

*Lemma 8.1:* L_X g = 0 and L_X K = 0 give D = -L_X g = 0 and A = L_X P = 0 in (2.7), (2.8), so (0, X) is a KID. The graph over {r > r_b} is a connected spacelike hypersurface in {r > r_+}, so Lemma 2.2 applies, and xi = X there. c_1 = 0 from r > 24; tangency gives c_2 ∂_phi f = 0, so c_2 = 0. A Killing field of g that vanishes on an open set of the connected M_K is 0. Correct.

*Lemma 2.2, own proof of (ii), (iii).* (ii) Psi_2 = -m/(r - i a z)^3 is preserved by the flow of xi, so xi(r + i a z) = 0, and xi^r = xi^z = 0 because a ≠ 0. (iii) The (a, B) equations give xi^A = xi^A(t, phi). On each orbit surface {r, z = const}, xi is a Killing field of the flat metric G(r, z), so xi^A = c^A + omega M^A_C x^C with M = sqrt|det G| G^{-1} epsilon.
M must not depend on (r, z); then G(r, z) is conformal to a fixed matrix, and G_{t phi}/G_{phi phi} = beta would be constant. It is not, so omega = 0. *Appendix B* is correct (I rederived the gauge identity, the equation for h, the first variation of the second fundamental form, and the four groups of initial data).
*Tested* with a method that uses neither (ii) nor Appendix B: the KID equations solved for Taylor jets, 50 digits. The solution space has dimension exactly 2 on the slice (r = 2.5 and r = 1.81), on a graph in the strong field, and on the graph of Section 8 at r = 23.4; with N = 0 it has dimension 0 on both graphs, which is Lemma 8.1. Control: Schwarzschild gives 4. (2.12) was confirmed from the Kruskal-type metric.

## Task 6. Section 9

*Corollary:* proved as stated. The data agree with Kerr on a full neighbourhood of S, so every J that is determined by fields or jets at S takes its Kerr value 3/5. 0.9 + 0.1 = 1 > (1 - eps)^2; A/(8 pi J) = 3 > 1.
*Not excluded:* J that depends on the exterior (or on m); J without the Kerr–Newman value on the bifurcation sphere (then Corollary 10.1); J without the Kerr–Newman value on horizon cross-sections. The text says this correctly in l. 66–70, 644, 652–653, 657 and 939.
It is also correct that |J| of the designated end is 3/5, so this exterior quantity fails with the same numbers.

*Exterior conditions:* the data are in the class. By scaling (put x = rho y with 1 < |y| < 2: the components are smooth in (y, 1/rho, eps) and do not depend on eps at 1/rho = 0; for K the leading term depends on m a only, so it cancels) the norm of the difference of the two Kerr slices is <= C_k eps. Tested with Cartesian derivatives at r = 22 … 1000 in six directions; largest weighted values divided by eps, all at r = 22: g: 2.4, 3.0, 7.8, 25, 122 for j = 0..4; K: 0.0042, 0.016, 0.061, 0.39 for j = 0..3, decaying like r^-2. The flux is -m_eps a_eps = -3/5 at every radius (tested).
Together with item 5 on the shell this is convergence in the stated topology, and the conclusion follows: a condition that holds on a neighbourhood of U_* in this class holds for small eps, where (1.1) fails. The text claims no more than that.

*First question of the problem:* answered correctly: negative if J must be computed from the fields on S; not decided if J may depend on the exterior.

## Task 7. Section 10

* *S_eta:* near S the horizon is U = 0; n + nu is proportional to ∂_V; Sigma_eta meets it at height eta v in the direction n + nu; s = eta sqrt(r_+ - r_-)/2 + O(eta^2). Zero expansion and zero shear give theta_+ = 0 and the area of S.
* *First effect:* speed |∂_s| = 2v/sqrt(r_+ - r_-) gives ∂_s H; so speed v gives h of l. 667. Correct.
* *Second effect:* with h_ij = 2 f K_ij, S totally geodesic and tr_{S_r} K = 0 for all r, the variation of H is -2 div_S(f K(nu, ·)) = -2 K(nu, ∇_S f). It is 0 for axisymmetric f. This confirms the symmetry argument of the text without using it.
* *Signs, tested:* first effect/(eta h) = 1.000000; second effect 0; both together 1.000000, theta_-/(-2 eta h) = 1.000000. For f that depends on phi the second effect is not 0 and equals -2 K(nu, ∇_S f) (tested to 6 digits), so the axial symmetry of f is needed; the text has it.
* *Taylor and compactness:* H >= c (s + eta) - C (s + eta)^2 near (0, 0); theta_+(eta, s) = s ∫ ∂_s theta_+(eta, ts) dt because theta_+(eta, 0) = 0; elsewhere the values at eta = 0 are bounded below. Correct.
* *Replacement:* the embedding is the identity for |s| >= s_c on both sides, and r_+ + s_c^2 < r_a, so the new data are smooth. The bounds on eps do not involve r <= r_a.
* *7.2 and 7.3 carry over:* they use only a proper function on S_eta ∪ M_+^eta with leaves that have theta_+ > 0 outside S_eta and H > 0, and a unit normal that extends smoothly across S_eta.

*Test at finite eta.* Sigma_eta: T = eta (c_0 + eta q(theta)) b(X), s_c = 0.03, with an arbitrary second-order term q, so that S_eta is not a coordinate sphere; leaves as in l. 671; 121 leaves, 61 latitudes.

| eta | max abs theta_+ on S_eta | theta_- on S_eta | H(S_eta)/(eta h) | area - 72 pi/5 | min H over leaves | min theta_+/s, s > 0 |
|---|---|---|---|---|---|---|
| 1e-4 | 3e-16 | -8.7e-5 … -8.4e-5 | 0.999 … 1.004 | 2e-13 | 4.2e-5 (at S_eta) | 0.661 |
| 1e-3 | 3e-14 | -8.7e-4 … -8.5e-4 | 0.986 … 1.035 | 2e-13 | 4.3e-4 (at S_eta) | 0.616 |
| 3e-3 | 3e-13 | -2.8e-3 … -2.5e-3 | 0.957 … 1.106 | 2e-13 | 1.2e-3 (at S_eta) | 0.527 |

At eta = 6e-3 my hypersurface is no longer spacelike where it is cut off. This is consistent with "for small eta".

## Task 8. The two changed passages

*Change 1* (l. 644): both new sentences are true and agree with the problem.

*Change 2* (l. 885, 888): I compared every number with the outputs. "Both maxima lie in 5 < r < 10": 2.79e-4 and 1.47e-9 there, equal to the maxima of the solver. "Mine at most 2e-8": 1.51e-8. "Rounding errors up to 3e-8" on the finer mesh: 2.83e-8. "Mine does not compute Psi there": true (`check_export.py` stops at 1.95 and 21.8).
Function with the properties of Section 3: factors 9.1e-2, 2.6e-3, 2.8e-4, 1.8e-5; error of the charge 5.3e-2, 1.8e-3, 1.8e-4, 4e-6; 0.6/0.05 = 12; largest error 1.2e-4 for 5 < r < 10 (on the finest mesh; on the coarsest one it is 1.3). All correct, and the function in the code has the properties of Section 3.
**Not verifiable from the files I was given:** "the reviewer's program finds at most 1.0e-9" and "the rounding errors of the other one reach 7e-7" (F7).

## Findings

**F1. MINOR. l. 628 (used in l. 648 and in item 5, l. 49–50).** The text says that the data of the graph are O(eta)-close *in C^2* and concludes that item 5 holds. The norm of Section 9 is stated for every k >= 2 and contains k derivatives of g and k - 1 of K; for k >= 3 closeness in C^2 is not enough. The conclusion is true, because the induced data are smooth functions of (eta, eps, r, z, phi) on a compact set.
*Effect:* none on items 1–4 or on the Corollary; the convergence claimed for the data of item 4 is proved as written only for k = 2.
*Repair, l. 628:* "They are $O_k(\eta)$-close to the old ones in every $C^k$, uniformly in $\varepsilon\in(0,\varepsilon_0)$, because the data of the graph depend smoothly on $(\eta,\varepsilon)$ and differ from the old ones only on a compact set. So for small $\eta$ (7.3) persists, and 7.2 and 7.3 apply word for word."

**F2. MINOR. l. 619.** Not said: the case Per(E) = ∞; that rho_j is chosen among the radii for which the perimeter inequality holds; how the limit is taken. *Effect:* none.
*Repair:* "If $\mathrm{Per}(E)=\infty$ there is nothing to prove. … so $\mathcal H^2(E\cap S_{\varrho_j})\to0$ for some $\varrho_j\to\infty$ outside the exceptional null set. Apply the first case to $E_{\varrho_j}$ and let $j\to\infty$; since $H>0$, the integrals over $E_{\varrho_j}\setminus M_-$ increase to the integral over $E\setminus M_-$."

**F3. TYPO (clarity). l. 668.** "It maps Sigma_0 and S to themselves and reverses n" is also true for the reflection s -> -s combined with time reversal, which reverses nu as well and gives the opposite sign. What is used is that nu is preserved; it can only be inferred from "iota: phi -> -phi".
*Repair:* "It maps $\Sigma_0$, $S$ and $M_+$ to themselves, so it preserves $\nu$, and it reverses $n$." One may add: "Directly, $\mathcal Bf=-2K(\nu,\nabla_Sf)$, which is $0$ for axisymmetric $f$."

**F4. TYPO. l. 662.** The future event horizon ends at S; the smooth hypersurface *through* S is its continuation. *Repair:* "The future horizon $\mathcal H^+$ of the designated side, continued smoothly through $S$, is a null hypersurface with tangent direction $n+\nu$ at $S$; for $\eta>0$, $S_\eta$ lies in its future half."

**F5. MINOR (self-containedness). l. 644.** "As described in the problem file": the reader does not have this file. *Repair:* quote the condition: "(issue #6270 asks for a $J$ that is computed only from the metric of $S$, the extrinsic curvature of the data along $S$ and the electromagnetic field on $S$, that is continuous in these fields, and that equals $|J_{\mathrm{KN}}|$ on every Kerr–Newman horizon cross-section)".

**F6. TYPO. l. 66–67.** $J_{\mathrm{KN}}$ and "the fields induced on S" are not defined. *Repair:* "… by the fields induced on $S$ (the metric of $S$, the values of $g$ and $K$ along $S$, the electromagnetic field on $S$) … equals $|J_{\mathrm{KN}}|=ma$ on cross-sections of the horizon of the Kerr–Newman solution with mass $m$ and rotation parameter $a$".

**F7. MINOR (evidence only, not part of the proof). l. 885.** The two numbers quoted for the reviewer's program (1.0e-9, 7e-7) are not in the folder that the passage names; say where they are. Also "largest value of |Psi| *on Omega* is … 3.6e-8 after the solver": the output gives this value for 1.95 < r < 21.8 only.
*Repair:* add the file name of the reviewer's report, and write "$3.6\cdot10^{-8}$ after the solver (for $1.95<r<21.8$)".

**F8. TYPO. l. 597.** Section 7 is announced for the data of Section 8 as well (l. 592), but "on {r >= r_b} Kerr with m = 1 - eps" is not true for them on 23 < r < 24. *Repair:* add "(for the modified data see Section 8)".

## Task 9. Cold read: where I stopped

1. l. 58: is theta_- = 0 "future"? Answered in the same sentence.
2. l. 66: J_KN, "fields induced on S" (F6).
3. l. 592/597: modified data (F8).
4. l. 595: the last inequality of (7.1) without a reason. It is 2 a^2 r z^2 + 2 a^2 m (1 - z^2) >= 0. (Could be added.)
5. l. 619: choice of rho_j (F2).
6. l. 628: C^2 against C^k (F1).
7. l. 632: "(0, X) is a KID" without a reason. One clause would help: "since $\mathcal D=-\mathcal L_Xg$ and $\mathcal A=\mathcal L_XP$".
8. l. 644: "problem file" (F5).
9. l. 648: $dS_i$ is not defined and P is a density. Say "that is, $\frac1{8\pi}\oint_rP^r{}_\phi\,dz\,d\phi$, as in Section 2.3".
10. l. 662: H^+ "through S" (F4).
11. l. 668: nu preserved (F3).
12. Double use of letters: E is the energy (l. 44) and a region (l. 52); J is the angular momentum and the momentum constraint (2.1); f occurs in Sections 6.1, 8 and 10 with different meanings. Not confusing in context.

I found no statement in Sections 1, 7, 8, 9, 10 that is stronger than what is proved, except the k >= 3 part of F1.

## What I did not check

* The existence of the data (Sections 3–6, Appendix A), and with it Theorem A as a whole.
* The numbers of the reviewer's program in l. 885; I did not run the solver again.
* Quotations from the literature (no network).
* Numerically: only axisymmetric competitors; Section 10 with my own family of hypersurfaces, which agrees with the one of the text to first order in eta; no estimate of eps_0 or eta_0.
