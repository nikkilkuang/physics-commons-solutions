# Review, round 8, part Q: last changes, coupled-system test, headline claims

Start 10:47 UTC, 29 Dec 2026 (all times from `date -u`). Object: `/workspace/section11/carryover.md`, sha256 722c4122ac18… (the version at the start). proof.md: sha256 0f383e66ba6b…. No network was used; no source outside the workspace was opened.

**The object was changed during this review** (after a first version of this report was in place, 11:05): `carryover.md` at 11:06:45 and 11:09:24 (now f2f0e7e7f5ef…), `check_coupled_system.py` at 11:05:59, its output file at 11:09:24. I compared the versions of `carryover.md`: they differ in four paragraphs only (B2 "Check"; B5 "Setting" and "Step 0"; B7 "Check of B5–B7"). M1, C1 and C2 below refer to the first version; they are corrected in the present one, see "The changed text". C3 refers to the present version.

**Counts: FATAL 0, GAP 0, MINOR 1, COSMETIC 3** (open in the present version: C3 only). No verdict is refuted.

"B0", "B2", … are the sections of carryover.md; "l." are lines of proof.md.

## Findings

**M1 (MINOR). B2, last paragraph "Check".** Text: "The formula holds nevertheless, because all densities in it are bounded near the circle and $\alpha=O(t)$, so that the fluxes through thin tubes tend to $0$." The conclusion is true (derivation in 1c), but the reason is not correct as written.
* "Densities bounded" is true only with respect to the area $dA_q$ of $\mathcal O$. With respect to $dV$, which is the sense of "density" in the paragraph immediately before ("The density of $e^U\bar R\,dV_{\bar g}$ is bounded on $B_R$", "Outside $B_R$ it is $YR\,dV$"), the density $Y\bar R$ is unbounded: it is of exact order $1/t$. For the data of the script $t\cdot R(g)\to-11.4\ldots-12.3$ along the circle (computed).
* $\alpha=O(t)$ alone does not control the flux of $X=4\nabla U-2\nabla\alpha+2\alpha\nabla\log\bar\rho$. One needs in addition that $\bar\rho\nabla U$ and $\bar\rho\nabla\alpha$ tend to 0; this is true because $U$ and $\alpha$ are smooth up to the circle.
* Fix: "because $dV$ contains the factor $b=O(t)$, so that with respect to the area of $\mathcal O$ all densities in it are bounded near the circle, and because $U$ and $\alpha$ are smooth up to the circle and $\alpha=0$ on it; so the fluxes through thin tubes are $O(t)$."
* The paragraph is not part of a proof. No verdict is affected.

**C1 (COSMETIC). B7, last paragraph.** "Here $\mathcal E'\approx570$" is the value of the program on its finest meshes (561, 568). It still grows under refinement there (435, 512, 561), because `solve.py` (`Eprime`) differentiates the P1 interpolant of $\log(\bar\rho/b)$; I checked that the selection of the elements is not the reason. My evaluation of the same solutions with the exact $d\log b$ gives 609, 588, 586 on the three meshes of the first run, with the same sharp cut-offs $\{b\ge\frac12e^{-2j_a},\,r<\frac R2,\,Y>\frac\delta2\}$, and 604, 583, 581 with the smallest cut-offs that (4.5) allows. So $\mathcal E'$ is between 580 and 586, and "$\approx580$" would be right. $\lambda_E=0$ holds with a large margin: $\chi_0(t)=0$ for $t\le1$, and $\mathcal E_1$ was replaced by 1000.

**C2 (COSMETIC). B5, "Setting".** "finitely many sets of the following kinds, all contained in $\mathcal U$" should read "with closures contained in $\mathcal U$" (A5 has $\overline Q\subset\mathcal U\cup\Sigma_{\mathcal U}$). Step 0 states the $W^{1,2}$ bound only "near $D_a$", while Step 1 needs it on the full chart sets. With compact closures one takes $\eta=1$ on their union. The atlas can be chosen in this way, so nothing is missing in substance.

**C3 (COSMETIC). B7, last sentence of the present version.** "Another reviewer solved the same discrete problem with an assembly of their own; the solutions agree up to an error that decreases under refinement." This refers to the test (ii) in Section 2 below, and it says slightly too much. The discrete problems are not the same (another quadrature, exact $b$ and conformal factor); otherwise the solutions would agree up to the tolerance of the iteration. The test used two of the meshes of the script and its geometry module, and the iteration was started from the solution of the script. So it confirms the assembly in `solve.py`; it is not an independent test of the meshes, of the homotopy, or of uniqueness. Fix: "Another reviewer solved the same system on two of these meshes with an assembly of their own, starting from these solutions; the results agree up to an error that decreases under refinement."

**The changed text** (version f2f0e7e7f5ef…), checked:
* B2, "Check": now correct. $dV$ contains $b=O(t)$ and $\bar R=O(1/t)$, so all integrands have bounded densities with respect to the area of $\mathcal O$; $U,\alpha$ smooth up to the circle and $\alpha=0$ on it make $X$ bounded and the fluxes $O(t)$. This is the derivation in 1c.
* B5, "Setting" and "Step 0": now correct and complete. The closures of the sets are compact in $\mathcal U$, so a cut-off function $\eta$ that is 1 on them and has its support in $\mathcal U$ exists. $\eta^2\hat\rho$ is admissible (it vanishes near $\Gamma$ and is free on $\sigma$), and $\int\eta^2A\nabla\hat\rho\cdot\nabla\hat\rho\le C\sup\hat\rho^2\int A\nabla\eta\cdot\nabla\eta$ gives the bound on all of them.
* B7: "$\mathcal E'\approx586$" agrees with the new output (585.7 and 586.0 on the finest meshes) and with my own value 585.9 on the finest mesh of the first run. (It is the value with sharp cut-offs, hence an upper bound for (4.5); the lower one is 581. The difference does not matter.) The new function `energy` in the script evaluates $2\pi\int\bar\rho\,\langle A\nabla U,\nabla U\rangle$ correctly. The script as it is now gives the same results as before in the quick run (11:09), apart from the new entry. The new output file differs from the old one only in the entries for $\mathcal E'$ and in the run times.

## 1. The passages

**a. B0, "$\chi_c=0$ for $r\le R_0$, because $\rho$ exists only for $r>R_0$": true, clear.** [A §5.1] only has $\chi_c=0$ near $\Sigma$; on a general $\mathcal O$ the coordinates exist only for $r>R_0$ ([A §10.3]), so this additional condition is needed. $\chi_c\rho$, extended by 0, is in $W^{1,2}_{loc}$, vanishes on $\Gamma$, has finite Dirichlet integral on bounded sets, and equals $\rho$ for large $r$. This is all that Lemma 11.1(i) and (B0.3) use.

**b. B2, paragraph ending with "So (2.9) holds": true, complete.** Outside $B_R$ $f=0$, so $\bar g=g$, and the density is $Y$ times the scalar curvature of $g$. That one is in $L^1$ by the constraints and the fall-off ($2\vartheta>3$). $Y$ is bounded: $\bar\rho=\rho h$ with $h\to1$ at infinity; near $\Gamma\cap\{r\ge R\}$ $\bar\rho$ is harmonic and odd for $r>R$, and smooth up to $r=R$ from outside also at $\Gamma\cap\partial B_R$ (B3, item 1), so $\bar\rho\le C\rho$. In the divergence theorem on an exhaustion the first term is integrable, the other two have a sign, and all fluxes have finite limits; so (2.9) follows. The double meaning of $R$ is resolved by the clause itself.

**c. B2, "Check": the conclusion is true; the stated reason needs the correction M1.** Derivation. The circle is a smooth curve in the interior of the half plane, away from $\partial B_R$; $q$ and $f$ are smooth up to it, and $\partial_nf=0$ on it (checked for the $f$ of the script; it vanishes to higher order at the edge of its support, and there is no $\Sigma$). In Fermi coordinates $\bar q=dt^2+G^2ds^2$, $G=g_0(1+k_0t+\ldots)$, where $k_0\ne0$ is allowed; $b=t(1+b_1t+\ldots)$; $\bar\rho=t(r_1+r_2t+\ldots)$ with $r_1>0$ by the Hopf lemma. Harmonicity gives $r_2=-\frac12k_0r_1$. Then (also done with sympy)
* $\alpha=0$ at $t=0$, $\partial_t\alpha=\frac12k_0-b_1$, $\partial_tU=-\frac12k_0-b_1$. So $U$ and $\alpha$ are smooth up to $t=0$, $\alpha/t$ is bounded, $X$ is bounded, and the flux $2\pi\oint\bar\rho X(n)dl$ through $\{t=\epsilon\}$ is $O(\epsilon)$.
* $t\bar R\to-4b_1-2k_0$, so $\bar R=O(1/t)$, and $e^U\bar R\,dV_{\bar g}=2\pi\bar\rho\bar R\,dA_{\bar q}$ has a bounded density with respect to $dA_{\bar q}$. $|\nabla U|^2dx=2\pi\bar\rho|dU|^2dA$ is $O(t)\,dA$.

The other parts of the proof of Lemma 11.2 do not see the circle: the flux at infinity is $16\pi m$ (here $m=0.3$, $16\pi m=15.0796$), and the critical point gives $2\mathsf P$. So (2.8) with (11.4) holds for these data. Computed for the data of the script: $|db|_q=1$ on the circle, $\Delta_qb$ on it between 5.69 and 6.17, geodesic curvature between 3.585 and 3.617. So the circle is not a geodesic and $R(g)$ is of exact order $1/t$, as the text says. The quoted numbers (1.1e-6, 1.3e-5, 15.0796, 1.772, 0.312) agree with the output file.

**d. B5, "Setting", quarter-size sets: true.** $D_a$ is compact in $\mathcal U$, does not meet $\Gamma$ or the poles (there $b=0$), and the $e_l$ are interior points of it ($b(e_l)>e^{-j_a}$, $r\le R_0<R/4$). A quarter is what the steps of A5 need (full set, half, quarter). Wording: C2.

**e. B7, fourth bullet, Case D near $e_l$: true and sufficient.** Case D uses the maximum point of a function on $M$, at one point, with constants that contain only $K_q$, $\nabla\beta$, $\nabla^2\beta$, $\lambda$ and its derivatives, $K^\varepsilon$, $\nabla K^\varepsilon$ and the ranges of $N$ and $f$. On the slice $D_l$ the lifted $q$, $\beta=\log b$ and $\lambda$ are smooth up to the centre ($b>0$; $\lambda_r=0$ there since $r\le R_0<R_3$; $\lambda_{ax}$ is a function of $b$; $\lambda_E$ is a number), and $D_l\setminus\{0\}\to\mathcal O\setminus\{e_l\}$ is a local isometry. So the constants are bounded in a punctured neighbourhood of $e_l$. At $e_l$ itself $S=0$. Cases A–C are not affected.

**f. B7, last paragraph: agrees with the output.** $\max S=2.131,\,2.128$; $\bar\rho/R\le0.9895$; $N=Y=0.6397$ at $e$; flux around $e$ $3.4\cdot10^{-4}$, $1.9\cdot10^{-4}$ (the two finest meshes with $T=2$; the finest $T=4$ mesh has $5.4\cdot10^{-4}$); up to 53018 nodes; every run ends with an increment below $10^{-8}$. The remarks on the constraint equations and on $\mathcal E_1$ are correct: $\mathcal E_1$ enters Section 5 only through $\lambda_E$. For $\mathcal E'$ see C1.

**g. B.R, second introductory paragraph: complete.** I compared the list A.R entry by entry with the uses in B0–B7. I found no result of A.R that is used in B0–B7 without a source and is not named in the paragraph or in the lists that follow it.

## 2. `check_coupled_system.py`

**Quick run** (10:49, about 15 s, and again at 11:09 with the changed script): identical with the saved output in all digits except the run time. The run with one refinement (11930 nodes) is also identical.

**The discretization is the stated system.** Read line by line:
* $A=C_S I-\frac{N^2e^{-2\mu}}{C_S}\nabla f\otimes\nabla f=\sqrt{\det\bar q}\,\bar q^{-1}$ in the isothermal coordinates of $q$. $\bar\rho=0$ on $\Gamma$, natural condition on $\sigma$, a Robin condition at $r=60$ that is exact for the first harmonic.
* (4.1)–(4.3) with $\lambda_{ax},\lambda_r,\lambda_E$ and the shift of the homotopy are as in [A §4.1, 5.1]. The equation for $f$ is the weak form of (3.6) with the weight $b\,e^{2\mu}$; $f=T$ on $\sigma$, $f=0$ for $r\ge R$.
* Harmless differences: $\tilde c$ and $\varpi$ are only $C^{1,1}$; (3.6) is iterated instead of (5.2) (same fixed points); the homotopy is followed only on the coarsest mesh; the domain ends at $r=60$; $\mathcal E'$ has sharp cut-offs.

**Independent test.** (i) Own residuals of both weak equations at the program's solutions (7-point rule, metric inverted directly, exact $b$ and conformal factor, $N$ recomputed from (4.3)). They decrease under refinement; 99% quantile, relative to the sum of the absolute element terms:

| nodes | (S2) | (S1) |
|---|---|---|
| 3031 | 2.6e-2 | 6.9e-2 |
| 11930 | 7.0e-3 | 2.9e-2 |
| 47332 | 1.1e-3 | 1.1e-2 |

(ii) Own solution of the coupled system with this assembly, on the same meshes and with the geometry module of the script (checked separately, see below), started from the program's solution. Largest difference to the program's solution: $f$ 3.1e-2 and 1.3e-2, $\bar\rho/R$ 4.1e-4 and 1.0e-4 on 3031 and 11930 nodes; $Y(e)=0.6381$ and $0.6395$ (program 0.6390, 0.6396). The differences decrease under refinement, so both discretizations approximate the same system.

**The data are admissible as stated.** Checked by formula and numerically:
* axis: $q=|dZ|^2$, $b=\rho$ exactly for $\rho<0.8$; circle: $q$ is a flat cylinder and $b=t$ for $t\le0.1$; so the metric of $M$ is smooth at both;
* exceptional orbit: $q=|dw|^2$ with $Z-e=w^3$, $b=\mathrm{Re}\,Z$ is smooth and $\mathbb Z_3$-invariant in $w$;
* $\Sigma_i$: $g$ is flat near both spheres, $K=\psi(3n\otimes n-g)$ is trace-free, $\theta_+=\frac2a-\frac2a=0$, and $\theta_+=-\varepsilon_1$ for $K^\varepsilon$;
* parameters: $R=21.1>4R_0=12$, $R_3=3.2>R_0$; $\{b\le e^{-j_a},r\le R\}$ is a tube with $\partial_tb\ge0.5$ and without exceptional orbit; $(4\gamma Y_{max}/\mathcal M)^{1/\gamma}=1.231\le\frac54$; $\kappa T=\frac12\varepsilon_1$, $c=1+\frac1\gamma$, $2\delta<\mathcal M$.

An $M$ over this $(\mathcal O,q,b)$ exists even with $F=0$ (flat connection with holonomy $\frac{2\pi}3$ around $e$, compensated around the circle of the axis), and $F$ does not enter (S1)–(S3).

**README row**: agrees with the output (three meshes, refinements, times, "data that do not satisfy the constraint equations").

## 3. Headline claims

**"Section 11 uses neither of them in that form": not refuted.** I read l. 1249–1390 twice and l. 1392–1709 for this question, and searched Sections 1–14 for all occurrences of $\bar z$, $\bar Z$, $8R$, Lemma 2.2 and "injective". The candidates:

| place | what it uses | literal use? |
|---|---|---|
| l. 915–917, Lemma 6.1 | $\lvert\bar z\rvert\le8R$, the only use of this bound in Parts I and II | yes, but Section 11 replaces it by Lemma 11.3 |
| l. 1259 (Lemma 11.1(iii)), l. 1269 | local $\bar Z$; at $\Gamma\cap\partial B_R$ a local isothermal $w$, $dw\ne0$ | no |
| l. 1271 (Lemma 11.1(iv)) | $\bar Z$ is "a local coordinate …, also at $\partial B_R$", but only on $\{\bar\rho>\Lambda\}$, where there are no critical points by (11.2), also none on $\partial B_R$; this set is a half plane, so $\bar z$ is single-valued on it | no |
| l. 1276, 1281 (Lemma 11.2) | $\lvert d\bar Z\rvert^2=\lvert\nabla\bar\rho\rvert^2\bar q$ is globally defined; "valid there … at $\partial B_R$" refers to $\mathcal O$ without the critical points | no |
| l. 1283 | critical points $x_i\in\partial B_R$ are treated explicitly, with $w$ | no; the text expects $d\bar Z=0$ there |
| l. 1281 with (9.1), l. 1175 | (9.1) treats a non-critical $e_l$; l. 1281 also covers a critical one | no |
| l. 1290–1291 (11.3) | only $\bar\rho\le4R$; no division by $\lvert\nabla\bar\rho\rvert$ | no |
| l. 1297–1301 (Lemma 11.3) | curves $\bar z=const$ as gradient lines; $\bar\rho\le8R$ for $r\le4R$ is a bound of $\bar\rho$, not of $\bar z$ | no |
| (11.7)–(11.12) | $\bar\rho$, $U$, $\lvert\nabla\bar\rho\rvert^2dA$; Lemma 11.1(iv) | no |
| l. 1377–1390 ((11.13), Prop. 11.5(c)), "proved as there" | Part I uses the global sets $\{\lvert\bar Z\rvert\le L\}$ here (l. 985, 1002–1003, 1013); 11.6 replaces them by $\{\bar\rho\le L'\}$ explicitly, and the rest of the proof of 6.5(c) is the sum over $R'=2^jR_1$. B1b and map.md say this | no |
| 12.1–12.4 | uniformizing coordinate of the universal cover; local $\bar Z$ (l. 1429) | no |
| 14.1–14.2 | the place where a bound of $\bar z$ would be natural (does $\{r\le R_1\}$ stay in a bounded window of $w$?); the text does not need it: that $\hat u_n\to1$ comes from (c) of Prop. 11.5 and $c_{j-1}\ne c_j$ | no |

proof.md itself says that $\bar z$ is multivalued and that $\bar\rho$ has critical points in general (l. 1193, 1213); the new steps of Part II are written for this case. I found no place where "a repair fails" would be the correct verdict.

**"$\bar z$ is multivalued whenever $\hat{\mathcal O}$ is not a disc" (B1b): not refuted.** Own derivation of the contrapositive. If $\bar z$ is single-valued, $\bar Z$ maps $\mathcal O$ to the closed right half plane, $\Gamma$ to $i\mathbb R$, each $\sigma_i$ to a horizontal segment, and it is proper with degree 1 near infinity. The complement of finitely many horizontal segments is connected, so the degree is 1 there, and by openness $\bar Z$ is injective in the interior. So the interior is a plane domain (genus 0). Every boundary circle of $\hat{\mathcal O}$ meets $\Gamma\cup\{\infty\}$, hence belongs to the component of the complement that contains $i\mathbb R\cup\{\infty\}$; so there is one circle, and $\hat{\mathcal O}$ is a disc. The $e_l$ carry no flux and do not matter. The converse is clear, because $\mathcal O$ is then simply connected.

**Proposition B.6: not refuted.** (b): the conformal factor satisfies the equation of the conformal Laplacian (sympy: 0), so $R(g)=0$ and the data are vacuum with $K=0$. The sphere in the second end has $H<0$ with respect to the normal into $M$ ($-0.240$ at radius 20, $-0.0721$ at radius 100), so $\theta_+\le0$. $M$ has one end, $\Sigma\ne\emptyset$, the fall-off holds, $\hat{\mathcal O}$ is an annulus, and by the reflection symmetry the critical point is an interior point. So the hypotheses of Theorem 3 hold. (a): I re-derived Steps 1–5 (exterior expansion, area theorem, collapse, normalization, Hurwitz, crossing argument) and found no error; the functions $f_n$ with $N=1$ satisfy the conditions of [A §2.3].

## What I did not check

The small perturbation theorem quoted in Proposition B.6', part (b), was taken as stated there; the rest of that proof was re-derived (scaling of the equation, barrier, the balls in (b), limit of $\bar\rho$, the numbers $\sqrt5$, $\frac{16}{21}$, $\frac5{21}$). B8 was compared with l. 988–1015 and l. 1369–1390 (order, and what each constant depends on), without following every constant back to its lemma. The other scripts in `/workspace/section11/checks/` were not run or read, apart from the two named above; `check_mass_formula_annulus.py` was read, not run. The internal arguments of Section 13 were not checked (maps on $\mathbb R^3$, no use of Section 11). I did not judge whether the external sources of B.R say what is claimed.

## Verdicts

| item | verdict | basis in this round |
|---|---|---|
| A1, first half (B1a) | NOT REFUTED | all uses in Section 11 located; numerically $\bar\rho\le0.99R$ |
| A1, second half (B1b): true for a disc, fails otherwise, with changes in general | NOT REFUTED | multivaluedness re-derived; no literal use found |
| A2 (B2) | NOT REFUTED | passages b, c; M1 concerns a remark only |
| A3 (B3): true for a disc; fails in general (Prop. B.6); with changes | NOT REFUTED | B.6 re-derived; no literal use found |
| A3, complement for solutions (Prop. B.6') | NOT REFUTED | proof re-derived, except the quoted theorem |
| A4(i), A4(ii) (B4) | NOT REFUTED | compared with A4, Lemma B.7 (all four cases) and (6.3) |
| A5 (B5) | NOT REFUTED | Setting and Step 0 checked; C2 is wording |
| A6 (B6) | NOT REFUTED | (B6.1) and the density remark in Step 2 checked |
| A7 (B7) | NOT REFUTED | fourth bullet and "Check" examined |
| constants and order of choices (B8) | NOT REFUTED | compared with l. 988–1015 and 1369–1390 |
| the map is complete | NOT REFUTED | searched for $\bar z$, $\bar Z$, $8R$, Lemma 2.2; no missing place found |
| overall: "repairs carry over with changes" | NOT REFUTED | |

END OF REPORT
