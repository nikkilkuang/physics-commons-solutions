# Review round 3, reviewer H

Scope: B5, B6, B7, B8, B9, B.R of `section11/carryover.md`; `section11/map.md`; `section11/short_version.md`; `README.md`; scripts and
outputs in `section11/checks/`; the package as a whole. (B0-B4 belong to the other reviewer. I read them too, as part of "the package".)

Start 2026-12-29 04:19:52 UTC, end 04:46 UTC (`date -u`).

**Result: no verdict refuted. FATAL 0, GAP 0, MINOR 3, COSMETIC 9.**
The one point that should be corrected before anyone else reads the package is H1: a wrong sentence in the short version.

---

## 1. Findings

### MINOR

**H1. `short_version.md`, l. 19 (paragraph A3).** "A critical point of order k on dB_R contributes $-8\pi^2k\,\bar\rho$ to the mass formula, as in
the interior." Wrong object, and with it the wrong sign. $-8\pi^2k\bar\rho(x_i)$ is the contribution to $\int\mathrm{div}X\,dx$ ([A 11.2], proof of
Lemma 11.2; carryover.md, B3 item 5, says it correctly). In the mass formula the term is **plus** $8\pi^2k\bar\rho(x_i)$ (part of $2\mathsf P$ in
(11.4); compare (9.1)). The positive sign is essential for Section 11 ([A 11.2], Remark: "The sign of the new terms is the favourable one"), so a
reader of the short version would be misled about a main point. The maintainer asked for "a short written version", so this file is the one most
likely to be read by others.
*Fix:* "contributes $-8\pi^2k\,\bar\rho$ to $\int\mathrm{div}X\,dx$, i.e. the positive term $8\pi^2k\,\bar\rho$ to the right-hand side of the mass
formula (11.4), as in the interior."

**H2. `carryover.md`, l. 204 (Checks after Proposition B.6).** "it crosses dB_R between T=0.745 and T=0.75" stands in the sentence about the real
functions $f_n$, n=640, and before the sentence that introduces the averaged coefficients. According to `check_b6_direct_out.txt` the two runs with
T=0.745 and T=0.75 are `hom`, i.e. averaged coefficients. For the real $f_n$ only T=0.5 (0.972R), 0.8 (1.004R) and 1 (1.016R) were computed, so
the crossing is bracketed by 0.5 and 0.8 only.
*Fix:* "it crosses dB_R between T=0.5 and T=0.8; with coefficients averaged over one oscillation, which reproduce the position for T=1 to 1e-3,
between T=0.745 and T=0.75." (No proof uses this.)

**H3. `carryover.md`, l. 357 (B.R, [Ki]).** Theorem 1.8 of Kim is quoted without one of its hypotheses. The paper assumes (1.15): $u$ and $F$ are
already $C^{m,\gamma}$ on each side, up to the interface (also Remark 1.4: "With the assumption that a_ij, u, F_i in C^{m,gamma} ... we will prove
that u in C^{m+1,gamma}"). The statement in B.R is true, but it is a consequence: start with $u\in C^{0,\gamma}$ for a small $\gamma$ (De Giorgi-Nash)
and use induction on m.
*Fix:* add "the theorem assumes in addition that u is $C^{m,\gamma}$ on each side; for scalar equations this follows by induction on m, starting
from the De Giorgi-Nash estimate."

### COSMETIC

**H4. `short_version.md`, l. 13.** "Steps 2 and 3 of A1 use only the region r > R." True for Step 2 only. Step 3 also uses $\bar\rho\le\mathsf m$
inside $B_R$ near p, and Lemma B.2 a second time (B1a says it correctly). *Fix:* "Step 2 of A1 uses only the region r > R, and Step 3 uses
Lemma B.2 once more."

**H5. `carryover.md`, l. 311-319 and 328 (tables of B8).** Conditions of [A 11.6]/[A 6.6] that the tables do not list. None of them can spoil the
order of the choices. (a) $j_a\ge j_a(R,\lambda_1)$, which the crude bound of $\mathcal E$ itself needs ([A 6.6], paragraph "$j_a$"); the
corresponding condition on $\varepsilon_1$ is listed. (b) $j_{a,n}\to\infty$ (Proposition 11.5, used in 14.2 for the weights). (c) $\mathsf h=\mathsf h_n\le
n^{-3}$, which is fixed before T. (d) The row for $R_*$ omits "data" (see A8: supp chi_Sigma in B_{R_*}).

**H6. `carryover.md`, l. 82 (B1a, "Used in").** "(N1)-(N5), which Lemma 6.3 and (11.11) use" should be (N1)-(N4), as in B8 and in the map. (N5) is used
only for the weights (14.2, l. 1697) and rests on no bound of rho_bar beyond its own hypothesis Y <= M.

**H7. `carryover.md`, l. 359 (B.R, Wikipedia).** "They state these results in the form used here" is slightly too strong for Rellich-Kondrachov. The
article has p < n for Lipschitz domains, and k - n/p > l - n/q for compact manifolds with C^1 boundary. B6 needs $W^{1,2}\to L^2$ in dimension 2 on
a surface with corners. This follows at once (W^{1,2} in W^{1,p}, p < 2). One clause is enough.

**H8. `carryover.md`, l. 284 (B6, Step 2).** "(The support of $u'_n-u'$ is not bounded, as (B0.3) requires. But ...)" can be read as "(B0.3) requires that
it is not bounded". *Fix:* "(B0.3) requires test functions with bounded support, and $u'_n-u'$ need not have bounded support. But ..."

**H9. `README.md`, l. 15.** "Section 11 uses neither the bound ... nor ... in its literal form, **so** every step of Sections 11-14 that rests on A1-A7 has
a written proof." The second statement does not follow from the first. *Fix:* two sentences; the second one: "Every step ... has a written proof
in `carryover.md`."

**H10. `README.md`, l. 10, and the row A3 of the table "Outcome" in `carryover.md`.** "false as stated in general, also for data that satisfy all hypotheses of
Theorem 3" can be read as a statement about the solutions that Section 11 constructs from such data. *Fix:* add "(for a suitable f as in (2.5) and
N = 1, not for a solution of the coupled system)", as the short version does.

**H11. `status.json`, field "verified".** Old numbers of the random test: 490 different cases, 237 resolved, 253 not. README and the saved outputs give 560,
305 and 255 (the run with amplitude 1 was added later). Update it when the result is recorded.

**H12. `map.md`, l. 4-5 and 10.** The column "First verdict" and the marks (*), (**), (***) are working history. A reader can take the column for the final
verdict (for A2 it says "verbatim after replacing (F3)", the write-up "with one change"). *Fix:* rename it "First verdict (final: carryover.md)",
or bring the entries in line, and drop the marks.

---

## 2. What was checked, item by item

### Item 1: B5, B6, B7 (re-derived from A5-A7, [A 5.1], [A 5.5], [A 11.3])

* **B5.** Step 0: a function with compact support in a chart of type (a) or (b), extended by 0, lies in H and is free on sigma, so (B0.3) applies; on the
  slices the average over Z_p does not change the integral. Step 1: difference quotients along sigma, then $A^{11}\ge\Lambda_0^{-1}$, give
  $W^{2,2}$. Step 2: with $P^2=I$, $\tilde A\nabla\tilde v+\tilde F=P((A\nabla v+F)\circ\iota)$; test with $\psi+\psi\circ\iota$; $F\in L^p$ for all
  $p<\infty$; Meyers in the interior of the full square, where $\tilde A$ may jump. Step 3: $W^{2,p}\subset C^{1,\alpha}$. An isothermal chart is indeed not
  needed. The atlas depends on the data, j_a and R only. D_a meets sigma away from the poles. $2\pi Re^{2j_a}\le Y_{max}$. The free action of Z_p on
  D_l x S^1 gives the statement on M. No hidden global chart.
* **B6.** The difference of the two weak equations is continuous on H, and functions with bounded support are dense (angular inequality), so the test
  function $u'_n-u'$ is allowed. (B6.1): Rellich, connectedness of $\mathcal O\cap B_R$ (a path can be pushed off the connected sphere dB_R), zero trace on
  $\Gamma\cap B_R\neq\emptyset$. No simple connectivity is used. Steps 1, 3, 4 and the degree do not see the topology.
* **B7.** The region is the tube around $\Gamma\cap B_R$ and {r > R/4}; both contain no exceptional orbit; 2 N_Sigma caps; around circles of Gamma only the
  interior estimate. (a)-(e) of A7 are local in M. E_3 and $\{b>\frac34e^{-2j_a},r<\frac R2\}$ cover B_R. Two-dimensional part: the odd reflection of
  $f-T_\sigma$ works in every chart with sigma straight (matrix PaP); the even reflection of rho_bar has a continuous matrix exactly if
  $\bar q_{12}=q_{12}=0$ on sigma. Fermi and isothermal charts have this property, as B7 says.

### Item 2: B8 against [A 11.6], [A 6.6], [A 11.5], Lemma 6.2, Lemma 6.3, (3.8)

Compared line by line, twice. Conditions on R_1, R_3, R: all there ($R_1\ge2R_*$, $R\le R_1^2$, the two powers of R_1, the factor in (6.4), R_3 and R as
defined). $R\le R_1^2$ can be satisfied, because $C_{10}^{(n)}$ does not involve R_1 or R. (11.13) re-derived: Caccioppoli in 3R < r < 6R with
$\bar\rho\le\rho+4R$ gives $\int_{\partial B_{R''}}|\nabla\bar\rho|\le CR$, and the term CR is absorbed by $R\le R_1^2\le R'^2$. Lemma 11.3: I get
$\mathcal A_{ax}\le32(\lambda_1/j_a)^2(33.6\pi j_aR+2\mathcal E)$, so the constant is absolute. Lemma 6.3: rho_bar enters only through (N1)-(N4). err_R:
only $\bar\rho\le4R$ on dB_R. No circle: the crude bound of $\mathcal E$ uses conditions on j_a and epsilon_1 that depend on R, T, M (and lambda_1) only; then
j_a, gamma, epsilon_1 are chosen in this order. Proposition 11.4: no quantitative use of a repair besides (N1)-(N4). Only omissions: H5.

### Item 3: map.md against my own list

I made my list from proof.md (l. 1249-1709) before I opened the map. The table is its final form, after a second reading.

| Place (l.) | Repair needed | In the map |
|---|---|---|
| 1257/1267; 1269; 1271 | A1; A3 for w, poles; A1 (boundedness), A3 for w | yes |
| 1276, 1281, 1283 | A4(ii); A2, A4(ii), A3; critical point on the interface | yes |
| 1288; 1290; 1291; 1293 | A1 (err_R), A2, A4(i), (ii); A1, A2 via (4.5), A4(ii), A5, A6, A7; A1, A4(i), (ii), A8; A2 | yes |
| 1297-1301 | A1, both halves; A3 (lines crossing dB_R); A4(ii) (U absolutely continuous); (2.9) | yes |
| 1307, 1316, 1328-1334, 1338, 1346-1351 | (2.9); A3 (Lipschitz functions); A4(i), A4(ii), N <= 3M; Stokes | yes |
| 1377-1380, 1384, 1386-1390 | A1, A4(i), A4(ii), A8; A1, A8; (2.9) | yes |
| 1397-1401, 1420, 1429-1435, 1472, 1474-1481 | complex structure at dB_R; (2.9) | yes |
| 1599 (with 1086); 13.6(b), 14.2 | flux at infinity in (F5); A9 | yes |

I reread 12.2-12.4, 13.1 and 14 for hidden uses (smoothness of rho_bar or of the charts across dB_R, bounds of z_bar, membership in the class W, which asks only
for $W^{1,1}_{loc}$ and finite energy). None is missing. Three places look like uses but rest on no repair: l. 1265 (completeness of H; B6 mentions it), l. 1318-1322
(Caccioppoli; needs only the weak form) and l. 1697 ((N5)). Line numbers checked by a script against the \tag lines: right; some point to the first line of the
paragraph instead of the displayed formula. **The map is complete.**

### Item 4: B9 and B.R

B9.1-B9.4 are right (K_k with k > L_1+1 in 14.2; 13.6(b) refers to 7.2; the table of A8 has no row for "j_a, gamma, epsilon_1: as in Proposition 6.5"; Appendix A
mentions 9.2(a) only in A8). Every standard result that I found used in B0-B7 is in A.R, in B.R or in [A 17].

Sources opened (statements only):

| Source | Attribution in the write-up |
|---|---|
| Alessandrini-Nesi, arXiv:1810.03003, Sect. 2, (2.1)-(2.7) | right |
| Kim, arXiv:2206.07884, Thm 1.8 with (1.2), (1.15), Remark 1.4 | right in substance, one hypothesis missing (H3) |
| Wang, arXiv:1111.5888, Thm 1.1 | right |
| Chrusciel, arXiv:0710.3680, Thm 2.7, (2.46) | right (k >= 5, loses derivatives) |
| Wikipedia: Weyl's lemma, Schwarz lemma, Measurable Riemann mapping theorem, Quasiconformal mapping, Area theorem, Hurwitz's theorem | right |
| Wikipedia: Rellich-Kondrachov theorem | H7 |

### Item 5: short version, README, scripts

*Sentence by sentence:* `short_version.md` agrees with `carryover.md` except for H1 and H4 and makes no stronger claim. `README.md` agrees; H9 and H10 are about wording.
All numbers in README and carryover.md were compared with the saved outputs. They agree (H2 is about the attribution of one of them).

*Scripts run from a private copy, at most 4 processes:*

| Script | Result compared with the saved output |
|---|---|
| check_constants, check_local, check_f5_flux, check_large_R, check_b6_exterior | identical, all pass |
| check_crossing_value | identical up to the last two printed digits (1e-14) |
| check_b2_bound (4 instead of 8 processes), check_mass_formula_annulus, check_wormhole, cross_interface A | identical except for the times |
| check_disc_case, complete (seeds 0-95 in four pieces, 4 instead of 12 processes) | all counts, maxima and minima agree: 96 surfaces, 69 resolved, no violation |
| check_a1_refine, seeds 38, 410, 338, 404 with the factors 2 and 4 | identical |
| check_a1_random, only q+df^2, seeds 280-418, grid 3 (own driver) | the 8 printed cases agree; the ninth is seed 414 with 1.1 percent |

The last row was needed because the script prints only the 8 worst unresolved cases, so README's "all 14 cases in which the violation ... is 1.5 percent or more"
cannot be read off the saved output. **The statement is correct** (3 + 3 + 8 cases; seed 404 has 1.54 percent).

### Item 6: clarity

Sentences that a reader can misread: H1, H2, H8, H9, H10, H12. The rest of B5-B9 is clear to someone who knows proof.md. All labels, equation numbers, lemma numbers and
section numbers in carryover.md exist (checked by script), and all files under `checks/` that it names are there. A script found no broken table
and no unbalanced formula delimiter in README.md, carryover.md, map.md and short_version.md.

### The package as a whole (in addition to my part)

I also worked through B0-B4: Lemmas B.1-B.7 with proofs, the multivaluedness argument, (B2.1), (B2.2), (B3.1), Proposition B.6 (wormhole, collapse of the ring, crossing)
and Proposition B.6' (scaling of (3.5), barrier, radii of the balls, 16/21, limit). I found no error there except H2 and H6.

---

## 3. What was not checked

* The proofs in the cited sources, and the standard results that are quoted from memory.
* Sections 1-9 and the proofs of Sections 12-14 themselves; I looked at them only for uses of A1-A7.
* Not rerun: check_b6_direct, cross_interface B, the factor 8 of check_a1_refine, and the complete check_a1_random. For these I only compared the saved outputs
  with the text.
* The finite element code `orbit_fem.py` was read in part, not verified.
* `reviews/`, `log.md`, `plan.md`, `scratch/` were not read, as instructed. I did read `status.json`, which README lists. It summarizes the outcome of the earlier
  reviews. H1-H3 were found before I read it.

Two background runs took longer than the one minute asked for: my driver for check_a1_random (2 min 23 s, 4 processes) and cross_interface A (81 s).

---

## 4. Verdicts

| Item | Verdict |
|---|---|
| B5 (A5 with changes) | NOT REFUTED |
| B6 (A6 with one change) | NOT REFUTED |
| B7 (A7 verbatim) | NOT REFUTED |
| B8 (no uniform constant spoiled, order of the choices unaffected) | NOT REFUTED (tables: add H5) |
| map.md (complete) | NOT REFUTED |
| B9 | NOT REFUTED |
| B.R | NOT REFUTED (H3, H7) |
| short_version.md | NOT REFUTED as to the verdicts; one sentence is wrong and must be corrected (H1) |
| README.md | NOT REFUTED |
| Scripts and outputs | reproduced where rerun; NOT REFUTED |
| "section 11: repairs carry over with changes" | NOT REFUTED |

END OF REPORT
