# Review round 1, reviewer C: B5–B9, B.R, and the completeness of map.md

Started 2026-12-29 01:49:00 UTC, report written 2026-12-29 02:13:22 UTC (`date -u`).
Written by an AI review agent (Claude Opus 5.6) with a fresh context.

**What I judged.** `section11/carryover.md` (version of 01:47:15 UTC, md5 `b67c6eaa...`): B5, B6, B7, B8, B9 and B.R, with B0 and B1a as tools.
`section11/map.md` (01:18:28 UTC, md5 `daf5f9f3...`). Both against `prior/package/proof.md` (md5 `ae3f0386...`), which I read completely.
"l." is a line of proof.md. "[A §x]" and the names of the repairs are used as in the files.

**Order of work, and a limitation.** I read l. 1200–1707 before I opened map.md. My systematic list of the places that need one of A1–A7 (a grep index of
references and of regularity words, then a second line-by-line reading) was made after I had seen the map. So this list is not independent of the map, contrary to what the assignment asked.
I also saw README.md, plan.md, log.md, the maintainer's reply, and a grep listing of the labelled items in `prior/audit/report.md` (lines cut after 400 characters). I use none of them as an argument.

**Scripts.** My own `/tmp/refC_checks/refC_symbolic.py` (sympy; 12 output lines, all PASS; 6c only repeats 6a). From copies in /tmp I re-ran
`check_local.py` (13 of 13) and `check_constants.py` (9 of 9); the outputs are identical to the saved ones. I ran no other project script.

**Result.** No FATAL finding. One GAP, which one line closes (finding 1). Two MINOR findings (2, 3). The rest is cosmetic.
The statement "the map is complete" is not literally true: findings 1, 2 and 4 list seven omissions. None of them needs an argument that Appendix B lacks.

---

## 1. Findings

### Finding 1. GAP (one line closes it): the cut-off of (11.13) is not shown to be admissible, and the map says nothing is needed there

*Where.* [A §11.6], (11.13), l. 1378–1380. map.md, Table 1, row A4(ii); Table 2, row 11.6 ("A1 (first half); consequences of 11.3-11.5 only"). B4, "Used in".
Also the table of A8, l. 457.

*What is wrong.* Lemma 6.2(i) is applied with $\zeta=\zeta'(\bar\rho)\zeta''(r)$. The lemma, also in its corrected form (l. 441), requires that $\zeta$ is Lipschitz on $M$.
So $\bar\rho$ must be Lipschitz up to $\Gamma$, up to $\partial B_R$ from inside, and at the two points of $\Gamma\cap\partial B_R$.
This is the kind of regularity that A4(ii) supplies. It is not verified in [A §11.6]. The table of A8 checks only $0\le\zeta\le1$ and the support. B4 treats (6.3) for a *given* Lipschitz $\zeta$.
map.md lists 11.2 and 11.5 as uses of A4(ii) because they need the regularity of $\bar\rho$ up to $\sigma$ and $\Gamma$. By the same standard, 11.6 is a use of A4(ii).

*Fix.* Add to B4: "By Lemma B.7, $\bar\rho=bY$ with $Y\in C^\infty(\overline{B_R})$, and $b$ is Lipschitz; so $\bar\rho$ is Lipschitz on $\overline{B_R}$, and $\zeta'(\bar\rho)\zeta''(r)$ is admissible in Lemma 6.2(i)."
Nothing is needed outside $B_R$, since (6.3) is an integral over $B_R$. (On $r\ge R$, $\bar\rho$ is Lipschitz too, by transmission regularity and $\nabla(\bar\rho-\rho)=O(r^{-2})$.)
Add l. 1378–1380 to both tables of the map. The cut-off $\zeta'(\lvert\bar Z\rvert)\zeta''(r)$ of (6.9) in Part I has the same omission (l. 455), with the same remedy.

### Finding 2. MINOR: [A §11.4] uses the regularity of $U$ (A4(ii)), and this is not listed

*Where.* Lemma 11.3, l. 1299. map.md, Table 1, row A4(ii), and Table 2, row 11.4. B4, "Used in".

*What is wrong.* The step $t_2-t_1\le j_a+(t_2-t_1)^{1/2}\mathcal E_p^{1/2}$ needs $U$ to be absolutely continuous along almost every gradient line. This includes the lines that cross $\partial B_R$.
B1b uses exactly this ("$U$ is locally Lipschitz on $\mathcal O^*$ (B3, B4)"). So the argument exists, but neither the map nor the "Used in" paragraph of B4 mentions 11.4.

*Fix.* Add the place to both.

### Finding 3. MINOR: B6, Step 2 tests (B0.3) with a function that (B0.3) does not allow

*Where.* B6, Step 2, first sentence ("follows from (B0.3) for the two structures; verbatim").

*What is wrong.* (B0.3) is stated for $\varphi\in\mathsf H$ *with bounded support*. The step uses $\varphi=u'_n-u'$, whose support is unbounded.
A6 is not affected, because it refers to the bracket in [A §5.1], where the weak equation holds for all $\varphi$ in the Hilbert space.

*Fix.* Either cite that equation, or add: "Subtracting (B0.3) for the two structures gives
$\int\langle\mathbf a_n\nabla(u'_n-u'),\nabla\varphi\rangle=-\int_{B_R}\langle(\mathbf a_n-\mathbf a)\nabla\hat\rho,\nabla\varphi\rangle$ for $\varphi\in\mathsf H$ with bounded support. Both sides are continuous in $\varphi\in\mathsf H$, and such $\varphi$ are dense:
in the end $\int\varphi^2r^{-2}d\rho dz\le\int\lvert\nabla\varphi\rvert^2$, so $\eta(r/k)\varphi\to\varphi$ for a cut-off function $\eta$."

### Finding 4. COSMETIC: five further omissions in the map

All five are harmless. They matter only because the verdict is "complete".

| Place | Repair | Why it is harmless |
|---|---|---|
| 11.3, l. 1291, and 11.6, l. 1378–1380: $\zeta_1=e_1(\zeta)$ in Lemma 6.2, and the frame in (6.3), (6.5) | A4(i): $e_1$ does not exist where $\nabla f=0$ | All these terms carry $S/W$ or $1-k$. Put $\zeta_1=0$ where $\nabla f=0$. |
| 11.3, l. 1290: (S3) contains "$\mathcal E'\le\mathcal E<\infty$ (finite by (2.9))", (4.5), l. 809 | A2, through (2.9) | $\mathcal E'$ is an integral of a continuous function over the compact set $D_a$. |
| 12.4, Prop. 12.4(a), l. 1472: $\Psi'\in\mathcal W$ | A3 (complex structure at $\partial B_R$): the potentials are smooth in $Z$, but the coordinate on $\mathsf H$ is conformal for $\bar q$ | Treated in B3, item 6. But the map (row 12.4) says only "(2.9)", and "Used in" of B3 stops at 12.2. |
| 13.4, l. 1599, uses (F5). Its proof (l. 1086) invokes "the flux argument of Lemma 2.3". The map says "13: nothing". | A2 (paragraph "Infinity") | From (8.1), $U_0=-m_0/\mathsf r+O(\mathsf r^{-2})$ and $\alpha_0=-\frac{a_*^2\sin^2\theta}{2\mathsf r^2}+O(\mathsf r^{-3})$. So the flux is $16\pi m_0$ directly. (The expansions are checked in my script, the conclusion by hand.) |
| Table 2, rows 11.5 and 11.6 | A2, through (2.9) | Table 1 has these uses (l. 1307, 1338, 1386–1390). Table 2 contradicts it. |

### Finding 5. COSMETIC: the table in B8

1. The table does not mention the constants of Lemma 6.3 and Proposition 11.4, nor $C_{12}$, $T_0$, $R_*$, $C_{10}^{(n)}$, $\gamma_0$, $\varepsilon_1$. The verdict is about *all* constants of 11.6, so the reader has to reconstruct these.
   Section 2 below has the missing rows. I found no problem in them.
2. Row "constant in Lemma 11.3": the second column should say what 11.6 *allows*. That is dependence on everything chosen before $j_a$, not "absolute".
3. Row "constants in Lemma 6.2(ii), (6.4), (11.13)": the entry "as in Lemma 6.2, (6.4), (11.13)" says nothing. What matters is that the constant in Lemma 6.2(ii) does not depend on $\varepsilon_1$, and that $C_{10}$ does not depend on $R$ or $R_1$.
4. "$\gamma$ (B7)" is the Hölder exponent of A7. In the same section $\gamma$ is also the coupling exponent, one of the ordered parameters. Rename one of them.

### Finding 6. COSMETIC: B7 uses charts whose existence is not listed

*Where.* B7, last paragraph: isothermal charts of $q$ that are smooth up to $\sigma$ and make $\sigma$ straight.
[A §11.3] uses them too, but they are in none of A.R, B.R, [A §17].

*Fix.* List them. One proof: take $y$ with $\Delta_qy=0$ near the point and $y=0$ on $\sigma$, $y>0$ inside. It is smooth up to $\sigma$, and $dy\ne0$ there by the Hopf lemma; $x$ is its conjugate.
Or use Fermi coordinates based on $\sigma$ ($q_{12}=0$, $\sigma$ straight). They suffice for everything B7 says.

### Finding 7. COSMETIC: Rellich and trace theorem in B.R are quoted too generally

*Where.* B.R, "a compact surface with piecewise smooth boundary (B6)"; also the proof of (B6.1).

*What is wrong.* For a boundary with cusps the trace $W^{1,2}\to L^2(\partial)$ can fail. Example: $\{0<x<1,\ 0<y<x^3\}$ and $u=x^{-a}$ with $\frac12\le a<1$: here $u\in W^{1,2}$, but $\int u^2dx=\infty$ along the boundary.

*Fix.* Say "Lipschitz boundary". This is satisfied: all corners of $\mathcal O\cap B_R$ (the poles and the points of $\Gamma\cap\partial B_R$) have the angle $\pi/2$.

### Finding 8. COSMETIC: wording

* B5, Step 0: "Since $A\nabla\hat\rho$ is invariant" should be "equivariant". It is the pairing with $\nabla\varphi$ that can be averaged.
* B.R lists "a point has zero capacity" for Lemmas B.1, B.2 only. B5, Step 0 uses it too.

### Remark (no finding)

(B6.1), together with the inequality in the end, also shows that $\mathsf H$ in Lemma 11.1(i) is complete and embeds in $L^2_{loc}$ on a general orbit surface. [A §11.1] mentions only Hardy's inequality near infinity. A cross-reference would help.

---

## 2. The choice of the parameters in [A §11.6], line by line

$\mathsf h\le n^{-3}$ is the small number of 11.6.

| Constant | May depend on | What the repaired arguments contribute | Result |
|---|---|---|---|
| $\varepsilon_2^0,A_0,t_*,\Phi_0$ (Lemma 6.3) | data, $\delta,\mathcal M$ | Nothing. The proof uses (3.6), (2.7), 1.5(c),(d) and $\mathcal E'<2\mathcal E_1$, but no bound of $\bar\rho$. | ok |
| $C_{12}$ (l. 1374, 1388) | data | $\mathrm{err}_R$: data (A1). $\oint_\sigma\bar\rho H^+dl\le C\Lambda$: Lemma 11.1(iv). All other errors are $\le C\mathsf h(1+\mathcal E)$ by later choices. | ok |
| $T_0$ (Prop. 11.4), with $C_{13},C_{14}$ | data, $\delta,\mathcal M,C_{12},\mathsf h$ | A1–A4 enter only qualitatively: Lemma 11.1(iv), (2.9), Stokes' theorem. No bound of $\bar\rho$ on $B_R$ is used, and $R$, $j_a$, $\gamma$ do not enter. | ok |
| $R_*$ (Lemma 6.2) | $T,\mathcal M,\delta,\varepsilon_2$ | Nothing. It does not depend on $j_a$. | ok |
| $C_{10}^{(n)}$ (11.13) | data, $T,\mathcal M,n$ | $\bar\rho\le\rho+4R$ and Caccioppoli in $3R<r<6R$ give a term $CR$. It is absorbed by $R\le R_1^2\le R'^2$. So $C_{10}$ is independent of $R$ and $R_1$, and $R\le R_1^2$ can be reached. | ok |
| $j_a$ | all of the above, $R$ | Lemma 11.3 (absolute constant), $\oint_\sigma\bar\rho H^+dl\le CR$, the tube condition (data, $R$). The condition on $\varepsilon_1$ used in this step involves only $R,T,\mathcal M$, so there is no circle. | ok |
| $\gamma_0$ | $\mathcal M,\delta,Y_{max}=8Re^{2j_a}$ | the bound of $\bar\rho$ on $B_R$, for fixed points | ok |
| $\varepsilon_1$, $\kappa$ | $R,T,\mathcal M,\mathsf h$ | Lemma 6.2(ii), whose constant is independent of $\varepsilon_1$ | ok |
| $C(K_0),\alpha(K_0),C_R,C_*$, the exponent of A7; homotopy parameter | (not used) | They occur only in the proof of Theorem 4.1, at fixed parameters. 11.4–11.6 use only that a solution exists. (In 11.5, $X_j<\infty$ is used as finiteness only.) | ok |

---

## 3. Re-derived and found correct

**B0, B1a (tools).** Lemma B.1: $\lvert\lambda\rvert=1$ and the normalization for one reflection and for both, the choice of sign for the quarter plane, $w=F^p$ at $e_l$, the averaged test functions, the symmetry of $h$. Lemma B.2, including the points of $\sigma$ and the $e_l$.
The three steps of B1a. They use only (B0.3), ellipticity and $\bar q=q$ outside $B_R$, so they hold for inputs with $df\ne0$ on $\sigma$.

**B5.**
* The weak form at $\sigma$ is the definition in [A §5.1]: the test functions there vanish on $\Gamma$ only. At $e_l$ it follows by averaging over $\mathbb Z_{p_l}$. The atlas covers $D_a$ inside $\mathcal U$; $D_a$ meets neither $\Gamma$ nor a pole.
* $A$ is symmetric with $\det A=1$. Its $C^1$ norm and its ellipticity constant are bounded by $C(K_0)$ (which may depend on the parameters and on the atlas), also on the slices, uniformly in $e$ and in the homotopy parameter.
* Step 1: tangential difference quotients, then $\partial_1^2\hat\rho\in L^2$ from the equation. Step 2: the equation for $v$, the reflection identity, and the fact that $\tilde A$ may jump because only Meyers' *interior* estimate for measurable coefficients is used. Step 3.
* Near $e_l$ the bounds pass from the slice to $M$, since $M$ is locally $(D_l\times S^1)/\mathbb Z_{p_l}$ with a free action.

**B6.** The identity for the difference of two solutions and the resulting estimate (apart from finding 3). (B6.1): $\mathcal O\cap B_R$ is connected, the angles are $\pi/2$, and $\Gamma\cap B_R$ has positive length because $\Gamma_\pm$ enter $B_R$. Steps 1, 3 and 4.
The zero-order coefficient of (5.2) is $-C_{\hat S}\kappa/\hat N<0$. The degree at $\sigma=0$ does not depend on the topology.

**B7.**
* The region: tubes around arcs and circles; also an arc that runs from $\partial B_R$ to $\partial B_R$ without a pole. $2N_\Sigma$ caps. $\Sigma\cap\{r\ge\frac38R\}=\emptyset$, since $r\le R_0<R/4$ on $\Sigma$. No exceptional orbit in $\mathcal U_3$. $E_3$ and $\{b>\frac34e^{-2j_a},r<\frac R2\}$ cover $B_R$.
* Proposition 5.1, Cases A–D, on a general surface: all components $\Sigma_i$, exceptional orbits ($S=0$), zeros of $d\bar\rho$.
* The exponents of A7: $\alpha\beta-\alpha=1+\alpha-\beta=\alpha_1$, $\alpha_1/\beta=\alpha(1-1/\beta)=\gamma$, and $d_0$.
* The two-dimensional part of [A §5.5]: $\lvert I-t\mathbf a\rvert^2=1-2\det\mathbf a/\lvert\mathbf a\rvert^2$. The odd reflection of $f-T_\sigma$ needs only measurable coefficients. After the even reflection of $\bar\rho$ the coefficients are Hölder continuous exactly if $A^{12}=-\bar q_{12}/\sqrt{\det\bar q}=0$ on $\sigma$. This holds, because $\partial_2f=0$ on $\sigma$ and $q_{12}=0$ in the chart.

**Topological cases.** Several $\Sigma_i$, circles of the axis, genus, $e_l\in D_a$, poles, critical points on $\sigma$, at $e_l$ or on $\partial B_R$: I found none that B5–B8 leave out. B5, B7 and B8 are local. The only global facts are the connectedness of $\mathcal O^*$ (Lemma B.2) and of $\mathcal O\cap B_R$ (B6.1).

**B9.** Items 1–3 are correct. I also found no use of Lemma 6.2 in Sections 11–14 other than l. 1291, 1378–1380 and 1384.

**map.md and quotations.** The line numbers in the map and the quotations of proof.md in B5–B9 are correct. Apart from findings 1, 2 and 4, my list and the map agree; see the limitation stated at the top.

---

## 4. Not checked

* B1b, B2, B3 and Proposition B.6: read, not checked. B4: only Lemma B.7 (including $\Gamma\cap\partial B_R$) and what findings 1, 2 and 4 need.
* The proofs in Section 13. I read them only to look for uses of A1–A7.
* The standard theorems (Meyers, Krylov, Ladyzhenskaya–Uraltseva, Schauder, De Giorgi–Nash–Moser, measurable Riemann mapping theorem). I opened no source; I judged their statements from memory.
* The numerical experiments (`check_a1_random.py`, `cross_interface.py`, `check_b6_exterior.py`). None of the verdicts above rests on them.

---

## 5. Verdicts

* **A5 carries over with changes (B5):** NOT REFUTED.
* **A6 carries over with one change (B6):** NOT REFUTED BUT INCOMPLETE (one sentence in Step 2, finding 3).
* **A7 carries over verbatim (B7):** NOT REFUTED.
* **Constants of 11.6 and the order of the choices (B8):** NOT REFUTED.
* **The map is complete:** NOT REFUTED BUT INCOMPLETE. Read literally, "only at the listed places" is false (findings 1, 2, 4). Every omitted place is covered by an argument that Appendix B already contains, or by the one-line remarks above.
