# Round 9, reviewer R: the constants (Section B8 of `carryover.md`)

Started 11:12 UTC. Scope: only the verdict of B8, "No constant that [A 11.6] needs to be uniform changes, and the order of the choices in [A 11.6] is not affected."
Line numbers "l. ..." are those of `/workspace/prior/package/proof.md`. "Data" = $(M,g,K,E,B)$ with the fixed choices of $r$, $R_0$, $\chi_\Sigma$, $W_\sigma$.

## Part 1. My own list, made BEFORE reading B8

Read for it: l. 223-487 (Appendix A), 488-1015 (0-6), 1153-1181 (9.2(a)), 1200-1390 (10, 11).
Notation: (S) = "depends on the solution", (Q) = only the finiteness is used.

| Constant | Proof (line) and what it uses | Depends on | General orbit surface, with A1-A7 only in the changed form |
|---|---|---|---|
| $C$ in 1.5(a),(b),(d) (l. 607-610) | $\lvert\nabla\log r\rvert\le C/r$, area/volume growth, $H_{R'}$, $\mathrm{tr}K$, $\int_\Omega r^{-2}\le C\lvert\Omega\rvert^{1/3}$: fall-off (1.1) in the end; the compact part enters by its area and volume only | data | yes: 10.3 (l. 1233), $r$ is a positive smooth function, $\le R_0$ on the compact part |
| $c_I$ (l. 609, 1173) | $BV$ Sobolev inequality outside a ball + Poincare inequality in $BV$ on the compact CONNECTED manifold $\{r\le2R_0\}$; three-dimensional, no orbit surface | data | yes, l. 1173 is written for every connected $M$ of this kind |
| $C$ in $\lvert\mu^\varepsilon-\mu\rvert+\lvert J^\varepsilon-J\rvert\le C\varepsilon_1$ (l. 707) | $\chi_\Sigma,\nu,K$ in a collar; $\varepsilon_1\le1$ | data | yes (disjoint collars) |
| $C$ in $\mathrm{err}_R$ (l. 752-754) | 1.5(b), $\bar\rho\le\pi R$ on $\partial B_R$, length of $\partial B_R$ | data | yes: B1a is enough; $R\ge C$ |
| $C$ in $\mathrm{err}_{\varepsilon_1}$ (l. 746) | previous line; $e^\Xi V=YC_S$ pointwise | data | yes |
| factor $\frac c4$, $\frac{3S^2}8$, and the 5, 5 in (6.2)/(11.6) | pointwise algebra, (4.4) | absolute | yes |
| $\mathcal E_1,\lambda_1$ (l. 776) | definitions | data; $\delta,\mathcal M$ | yes |
| $C$ in $\lvert\nabla\lambda_r\rvert\le C\lambda_1\varepsilon_2/r$ (l. 781) | 1.5(a), $r\ge R_3$ | data | yes if $R_3\ge R_0$ |
| $Y_{max}$, $\gamma_0$ (l. 787) | $\bar\rho\le4R$ on $B_R$, $b\ge\frac12e^{-2j_a}$ on $D_a$ | $\mathcal M,\delta,R,j_a$ | yes: B1a |
| thin-neighbourhood threshold for $j_a$ (l. 798) | $\lvert\nabla b\rvert=1$ on $\Gamma\cap B_R$, compactness | data, $R$ | yes with "$\partial_\rho b>0$" read as $\nabla b\ne0$ |
| $R\ge C$ in Theorem 4.1 | 1.5(b) (Case B), $R>4R_0$, $\mathrm{supp}\chi_\Sigma\subset B_R$ | data | yes |
| $C_*$ (Section 5), $C(K_0)$ (A5), $C_R$, atlas | all | all parameters | not uniform, and not used in 11.6; existence for fixed parameters only |
| $C_1$ (6.5) | $\sqrt c\lvert\Sigma\rvert$ | data | yes, all components |
| $C_2$ (6.5) | $\lVert K^\varepsilon\rVert_{L^2(M)}$, $\varepsilon_1\le1$; $\mathcal E'<2\mathcal E_1$ where $\mathsf w>0$ (N4); $Y>\delta$ there; $\mathcal A_{ax}\le1$; (2.7) | data, $\delta$ | yes; no global chart, no bound for $\bar\rho$ |
| $C_3$, $\theta_1=C_3\lambda_1\varepsilon_2$ | 1.5(d), $\lvert\nabla\lambda_r\rvert$ | data; $\theta_1$: also $\delta,\mathcal M,\varepsilon_2$ | yes |
| $\varepsilon_2^0,A_0,c_5,C_4,t_*,\Phi_0$ (l. 956-965) | ODE for $A(t)$ from (6.5)-(6.7) and $c_I$ | data, $\delta,\mathcal M$ | yes. Needs $A(t)<\infty$, $\hat y$ continuous (Q) |
| $R_*$ (l. 926-928, A8 l. 447) | $CT\mathcal M\lambda_1\varepsilon_2/R_3\le\frac18$; $3T\mathcal M\sup_{r\ge R_*}\lvert K\rvert\le\frac18$; $\mathrm{supp}\chi_\Sigma\subset B_{R_*}$, $2r_1<R_*$ | data, $T,\mathcal M,\delta,\varepsilon_2$ | yes; one adds $R_*\ge R_0$ |
| $C$ in Lemma 6.2(i) | (3.6) tested with $\zeta^2fYN$, $N\le3\mathcal M$, (2.7), $0\le\zeta\le1$ | absolute | yes; the test needs $Y$ bounded and $\nabla Y\in L^1$ (Q) (A4(ii) changed) |
| $C(R,T,\mathcal M)$ in 6.2(ii) | the same, $\bar\rho\le4R$ on $B_R$, $\lvert\sigma\rvert$, area of $B_{2r_1}$, $\sup\lvert K^\varepsilon\rvert$ | data, $R,T,\mathcal M$; not $j_a,\gamma,\varepsilon_1$ | yes: B1a |
| $C$ in (6.4) | (i), $\bar\rho\le4R$ on $\{R_3/2\le r\le R_3\}$, 1.5(a), (6.1) | data | yes: B1a |
| $C$ in Lemma 11.3 (l. 1297-1301) | gradient lines; $\mathsf m(\Gamma')\le CR$ from the divergence theorem + Caccioppoli in $\{R<r<4R\}$ with $\bar\rho\le8R$ | absolute | yes: only $r>R$, where the structure is standard. The number of critical points / exceptional lines (S) enters only as "null set" |
| $C_{10}$, $C_{10}^{(n)}$ (l. 1376-1382) | Lemma 6.2(i), test function $\min(\bar\rho,2L')$ on $B_{R''}$, Caccioppoli in $\{r>R\}$, $R\le R_1^2$ | data, $T,\mathcal M,L'=L_n,m$ (after (a)); not $R_1,R_3,R$ | yes |
| (11.7) (l. 1313) | coarea, $\Phi\le\Phi_0$ for $t>t_*$, (2.7) | $\mathcal M',\Phi_0,\delta,t_*,T$ and $\mathcal E$ (S) | yes |
| $C$ in (11.8) | Lemma 11.1(iv) ($\{\bar\rho>\Lambda\}$ is a half-plane), Sobolev in $\mathbb R^3$, Caccioppoli with a test function that vanishes on $\Gamma$ | absolute | yes; nothing is used about level sets below $\Lambda$ |
| $\mathsf k_1$, $C_{13}$ (11.9) | $\lvert\sigma\rvert$; $A_0$; $\lambda_1$; area of $\{b<1,r\le C\}$; $\int r^{-\vartheta}dr$; $\varepsilon_2\log(R/R_3)\le C$; $N\le3\mathcal M$; iteration uses $\sup_jX_j<\infty$ (Q) | data, $\delta,\mathcal M$ | yes, with $R_3\ge C$ |
| $C$ in (11.12), $\mathsf D$ | $W_\sigma$ (primitive of $H^+$ on the ARCS $\sigma_i$), Stokes | data | yes, $\sigma_i$ are arcs by 10.2 |
| $\eta$, $\mathsf h'$, $\mathcal M'$, $C_{14}$, $T_0$ (l. 1355-1357) | order $\eta(\text{data},\mathsf h)$; $C_{14}(\text{data},\delta,\mathcal M,C',\eta)$; $\mathsf h'$; $\mathcal M'$; $T_0$ | data, $\delta,\mathcal M,C',\mathsf h$ | yes |
| $C_{12}$ (l. 1386-1388) | (11.6), (6.4), $\max_\sigma\bar\rho\le\Lambda$, $\lvert\sigma\rvert\max H^+$, $\mathsf h_n$ small ($n\ge n_0(\text{data})$) | data | yes |
| $\Lambda\le1+\mathsf P/2\pi^2$ | (11.2), (11.4): each $k\ge1$ | absolute | yes, also if $x_i\in\partial B_R$ |
| $R_1$ | $\ge2R_*$; $R\le R_1^2$; $C_{10}^{(n)}R_1^{2-2\vartheta}\le\mathsf h$; $CR_1^{3-2\vartheta}\le\mathsf h$; (6.4) | data, $n,T,\mathcal M,\delta,\varepsilon_2,\mathsf h$ | yes |
| $j_a$ | crude bound $\mathcal E\le C(1+R)$ [(11.6), $\oint\bar\rho H^+\le CR$, (6.4), 11.3, 6.2(ii)], then $C(\lambda_1/j_a)^2(j_aR+R+1)\le\mathsf h$; thin neighbourhood | data, $R,\lambda_1,\mathsf h$ | yes |
| $\varepsilon_1$ | $C\varepsilon_1C(R,T,\mathcal M)\le\mathsf h$ | data, $R,T,\mathcal M,\mathsf h$; NOT $j_a,\gamma$ | yes; so the crude bound can be used before $j_a$ is fixed |

Order found: $\delta,\mathcal M$; $(\varepsilon_2^0,A_0,t_*,\Phi_0)$; $\varepsilon_2$; $\mathsf h$; $C_{12}$ (data); $T\ge T_0$; $R_*,C_{10}^{(n)}$; $R_1$; $R_3$; $R$; $j_a$; $\gamma_0$, $\gamma$; $\varepsilon_1$, $\kappa$. No circle seen in this list.

(Part 1 saved 11:16 UTC, before B8 was opened. Not changed afterwards.)

## Part 2. Comparison with B8

I compared every row of both tables with the proofs, not only with 6.6 and 11.6.

**Table 1 (parameters).** Complete. Every condition of l. 989-1008 and l. 1374-1384 is there, and also $R\ge C$, $R_3\ge C$, $R\le R_1^2$ and the tube condition for $j_a$. Section 14 (l. 1669-1712) adds no condition on the parameters; it uses only (N5), $\gamma_n\to\infty$, $j_{a,n}\to\infty$ and Proposition 11.5. The only threshold that comes from the changed forms B1-B7 is the tube condition for $j_a$ (B5, B7); it is that of l. 798 with the addition 'without exceptional orbits'. It depends on the data and $R$, and $j_a$ is chosen after $R$. ($R\ge R_5$ and $\varepsilon_1\le2T/R^2$ are optional.)

**Table 2 (constants).** No dependence is stated wrongly. Row by row, against the proof:

| Row of B8 | Result |
|---|---|
| bound of $\bar\rho$ | agrees. I re-derived B1a, and independently (B2.3) (energy identity on $B_{R'}$), which gives $2.245R$; so $\bar\rho\le4R$ on $B_R$ has two proofs |
| $\mathrm{err}_R$ | agrees (l. 752-754: 1.5(b), $\bar\rho\le4R$ on $\partial B_R$, length of $\partial B_R$) |
| $\varepsilon_2^0,A_0,t_*,\Phi_0$ | agrees. $\bar\rho$ does not occur in the proof l. 941-965. Explicitly, with $\lvert\nabla\lambda_r\rvert\le C_r\lambda_1\varepsilon_2/r$ and $C_d$ from 1.5(d): $C_1=\sqrt{1.1}\,\lvert\Sigma\rvert$, $C_2=1.1\sup_{\varepsilon_1\le1}\lVert K^\varepsilon\rVert_{L^2}+2.2(2.2\,\mathcal E_1/\delta)^{1/2}+1.1(1.1/\delta)^{1/2}$, $\theta_1=2.2\,C_rC_d^{1/2}\lambda_1\varepsilon_2$, and $\varepsilon_2^0$ is given by $\theta_1\le\min\big(\frac{c_I}8,(\frac{\delta c_I^2}{3456\mathcal M})^{1/2}\big)$. Only $c_I$ sees the global geometry of $M$; of the topology its proof (l. 1173) uses only that $\{r\le2R_0\}$ is connected |
| $C_{12}$ | agrees. For $\mathsf h\le\frac1{12}$ one can take $C_{12}=2\big(16\pi m^++2+4\pi\oint_\sigma H^+dl\big)$: data only |
| $T_0,C_{13},C_{14}$ | agrees. All inputs of l. 1310-1357 are absolute constants, data, $A_0,\Phi_0,t_*$, $\lambda_1$, $N\le3\mathcal M$, $N\ge\delta$, $\mathcal A_{ax}\le1$, $\mathcal E\le C'\Lambda$. Order inside the proof: $\eta(\text{data},\mathsf h)$; $C_{14}$; $\mathsf h'$; $\mathcal M'$; $T_0$ |
| $R_*$, factor in (6.4), $C_{10}^{(n)}$, constant in 6.2(ii) | agrees. $C_{10}^{(n)}$ is defined with the number $16\pi m^++4$, not with the energy of the solution. The constant in 6.2(ii) depends neither on $\varepsilon_1$ nor on $j_a,\gamma$ ($\lambda_r=0$ on $B_{2r_1}$, and $\mathcal A_{ax}$ stands on the right-hand side) |
| constant in Lemma 11.3 | agrees: $\mathcal A_{ax}\le32(\lambda_1/j_a)^2(33.6\pi\,j_aR+2\mathcal E)$ from B1b. $\lvert\hat z\rvert\le4.198R$ re-derived |
| $R_5$ | agrees: in the proof by contradiction (B.6′) only $\delta T/R\to0$, $\kappa R^2\le1$ and the fall-off enter; $\mathcal M,\varepsilon_2,R_3,j_a,\gamma$ may vary along the sequence |
| tube for $j_a$; $\gamma_0$ | agrees |
| $C(K_0),\alpha,C_R,C_*,\gamma'$ | agrees: they do not occur in l. 1296-1390 |

**"Unchanged" constants whose proof uses something repaired.** $A_0,t_*,\Phi_0,R_*$, Lemma 6.2, (6.4), $C_{10}$, $C_{13},C_{14}$ use $N\le3\mathcal M$, which rests on B1a through $\gamma\ge\gamma_0$; Lemma 6.3 also uses (N4). B1a supplies this for every measurable structure, and the constants contain only $\mathcal M$. So "unchanged" is correct.

**The paragraph on the boundary term** is correct. I went through l. 1310-1357 looking for a use of the bound of $\bar\rho$, of (N2), (N4), of a bound for derivatives of $Y$, or of the level sets of $\bar\rho$ below $\Lambda$, and found none except those that B8 names.

## Part 3. Attempts to construct a circle

1. *$T\leftarrow\Phi_0\leftarrow(\mathcal A_{ax}\le1)\leftarrow j_a\leftarrow R\leftarrow T$.* No circle. $\mathcal A_{ax}\le1$ is a hypothesis of Lemma 6.3 and of Proposition 11.4, not an input for the size of their constants. It is verified from (11.6), (6.4), Lemma 11.3, Lemma 6.2(ii) and $\oint_\sigma\bar\rho H^+dl\le CR$. None of these uses Lemma 6.3 or Proposition 11.4.
2. *Crude bound $\leftarrow\varepsilon_1$ small, before $j_a$ is fixed.* No circle, since the threshold $\varepsilon_1(R,T,\mathcal M)$ does not contain $j_a$ or $\gamma$. If it did, there would be one (control in `graph.py`).
3. *$N\le3\mathcal M$ and (N4) need $\gamma\ge\gamma_0(R,j_a)$, but are used for $A_0,\Phi_0,T_0,R_*,C_{10}$, which are fixed earlier.* No circle: only the validity depends on $\gamma\ge\gamma_0$, the values do not.
4. *$\mathsf w>0$ only if $\mathcal E'<2\mathcal E_1$.* $\mathcal E_1$ is data. If $\mathcal E'\ge2\mathcal E_1$, then $\mathsf w\equiv0$, and all estimates hold a fortiori.
5. *$C_{12}$ is used for $T_0$, but $\mathcal E\le C_{12}\Lambda$ holds only after $j_a,\varepsilon_1$ are chosen.* No circle: its value is the number above.
6. *$\Lambda$ may be of the size of $R$ (critical points on or outside $\partial B_R$).* Harmless: $\delta''=\eta\Lambda$, and $T_0$ does not see $\Lambda$. Tested with sample constants for $1\le\Lambda\le10^{14}$, $\mathcal E\le C'\Lambda$: the bound stays below $0.65\,\mathsf h\Lambda$.
7. *Number of critical points and of exceptional lines.* It enters only through "null set" and "finite sum"; $\Lambda\le1+\mathsf P/2\pi^2$ needs only $k_i,k_j'\ge1$. (By (B3.1) it is bounded by the topology anyway.)
8. *Qualitative statements used quantitatively.* None found. $\mathcal E<\infty$: absorption only. $X_j\le\int_{B_R}\frac{S^2}{NW}dA_q<\infty$: only $8^{-j}X_j\to0$. $Y$ smooth, $U$ absolutely continuous, $u$ Lipschitz with bounded support: only to justify integrations by parts, Caccioppoli and Sobolev, whose constants are absolute.
9. *$C_{10}^{(n)}/\mathsf h$ in $R_3$, and $R\le R_1^2$.* $C_{10}^{(n)},\mathsf h,\varepsilon_2$ are fixed before $R_1$.
10. *Optional condition $R\ge R_5(\text{data},\delta,T)$, $\varepsilon_1\le2T/R^2$.* Fits the order.

The dependences of Part 1, entered as a directed graph (47 nodes, 124 edges), have no cycle, and no parameter depends on a later one.

## Findings

FATAL: none. GAP: none. MINOR: none.

COSMETIC:

1. B8, tables, rows for $T$ and for $\varepsilon_2^0,A_0,t_*,\Phi_0$ / $T_0$: the hypothesis $\mathcal A_{ax}\le1$ of Lemma 6.3 and Proposition 11.4 is not mentioned. It links a later parameter ($j_a$) back to constants that are fixed earlier, as $\gamma\ge\gamma_0$ does, which the row does mention; and it is verified with a repaired lemma (11.3). [A 6.6], l. 999, has the sentence for Part I, and all ingredients are in the row for $j_a$. Suggested addition: "Lemma 6.3 and Proposition 11.4 assume $\mathcal A_{ax}\le1$. This is not circular, as in [A 6.6]: $\mathcal A_{ax}\le\mathsf h$ follows from Lemma 11.3 and the crude bound, which use neither of them."
2. B8, table 2, row "$\gamma_0$ (Theorem 4.1, (N5))": (N5) does not need $\gamma_0$, only $\gamma\ge n$, as B1a itself says. Read "(Theorem 4.1; (N1), (N2), (N4))".
3. B8, wording of two sentences that claim completeness. (i) Before table 1, "lists the constants used there": the constants that no repair touches are missing, namely $c_I$ and the other constants of 1.5, $C$ in $\mathrm{err}_{\varepsilon_1}$ (3.8), $C$ in $\lvert\nabla\lambda_r\rvert$ (l. 781), and the constants in Lemma 6.2(i), (11.8) and (11.12). All are absolute or depend on the data only, also on a general orbit surface (l. 1233, 1173); one sentence would do. (ii) At the end, "A2, A3 and A4 contain no constants": what is needed is the statement for B2-B4. B2 and B3 do contain constants ((B2.2), (B2.3), $R_5$), but 11.6 uses none of them, except optionally $R_5$, as table 2 says.

## What was checked, and what was not

Read completely: A1, A8, 1.5, 2.3, 2.4, Section 3, Section 4, 6.1-6.6, 9.2(a), 10.1-10.3, Section 11, 14.1-14.3; of Appendix B: B0, B1a, B1b, B2, B3, B4-B8. For every entry of the list in Part 1, except those of Section 5, I re-derived the estimates in which the constant arises. In Appendix B I re-derived Steps 2 and 3 of B1a, Lemma B.4, the second proof of Lemma 11.3, (B2.3) and (B3.1), given Lemmas B.1-B.3, which I read but did not referee.
Taken as given: the algebra of Lemma 2.1 and of 3.3(b) (except the bounds of $\ell(S)$), the mass formula and the fluxes in Lemma 11.2, and existence (Theorem 4.1).

Scripts in `/tmp/refR_round9` (no conclusion rests on them alone): `consts.py` ((6.1) and the factors in (3.8), (11.6), (11.9), for $c\in[1,1.1]$), `consts2.py` (kernel of Lemma B.4, $\gamma_0$, (N1), (N2), conditions in Lemma 6.3), `explicit.py` ($C_{12}$, crude bound, final absorption), `t0.py` ($T_0$ uniform in $\Lambda$), `graph.py` (order).

Read only for the question on which parameters their constants depend, and whether these constants are used in 11.4-11.6: Section 5, B5-B7, Proposition B.6′.

Not checked: the proofs in the rest of B2 and B3, in particular Proposition B.6; Sections 12-14 except for conditions on the parameters; the scripts in `checks/`; the results quoted from the literature; the verdicts on A1-A7 as such.

## Verdict

B8 ("No constant that [A 11.6] needs to be uniform changes, and the order of the choices in [A 11.6] is not affected"): **NOT REFUTED**.

Finished 11:29 UTC.

END OF REPORT
