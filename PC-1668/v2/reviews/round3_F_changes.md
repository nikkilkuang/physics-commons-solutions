# Round 3, reviewer F: check of the changed passages

Text: `/workspace/reviews/solution_as_reviewed_round3.md` (914 lines); all line numbers refer to it. "CD" is arXiv:gr-qc/0301073v2. "E n" and "D n" are the changes in the lists `changes_after_round2_E.md` and `changes_after_round2_D.md`.

## 1. Verdict

| Statement | Verdict |
|---|---|
| Theorem A, items 1, 2, 3 and 5 | **PASS** |
| Theorem A, item 4 | **PASS**. The proof is complete, but as written it uses two standard facts that are not in the author's list of textbook facts; one sentence repairs this (F1) |
| Corollary (Section 1) | **PASS** |
| Corollary 10.1 (optional) | **PASS** |
| The document as it stands | **PASS AFTER MINOR FIXES**. No FATAL and no MAJOR finding; 5 MINOR, 13 TYPO |

**Is Theorem A proved unconditionally? Yes.** Appendix A proves the projected solver from textbook facts, so neither the quoted theorem of Chruściel and Delay nor any "standard extension" of it is needed. The first proof in Section 4.4 does use the source, but only CD Theorems 3.6 and 5.9 as they are printed; the Hölder statements of the source, whose weights are not clearly stated, are no longer used anywhere. The other inputs are exact: rational arithmetic for the ring values, and computer algebra for $\mathrm{Ric}=0$ and the Weyl invariants of Kerr.

**Was one of the changes wrong?** I tried to break each mathematical change (Section 3) and found no false step in a proof. But four changes do not fit the text around them: the reduction to acausal $U$ uses facts that the new list of textbook facts does not contain (F1); the rewritten treatment of the Hölder statements left behind a sentence of the old version that is now false (F2); one new sentence on the numerical evidence says more than the output shows (F3); the new sentence in item 5 needs a condition that is stated only much later (F5). The typographical replacement broke one formula (F7).

## 2. All changes

"True" means: I redid the argument or the computation, not only that I read it.

| Change | Lines | What changed | Check and result | Leftovers, fit |
|---|---|---|---|---|
| E1 | 7–9 | pointer to "table H1–H17 in Section 4.2" | True; rows H1–H17 are there (270–286) | none |
| E2, E6, E10, E13, E17–E22 | 31, 151–153, 204, 293–294, 375–378, 411, 451–453, 458–460, 465–468, 479 | `\rm` replaced by `\mathrm` | formulas unchanged | none |
| (not listed) | everywhere | `\operatorname` replaced by `\mathrm` | one formula broken | F7 (595) |
| E3, D1 | 41–42, 47–48 | item 2: same product $ma=3/5$; item 5: convergence on the end | True. $\mathsf j=-ma$ recomputed from (2.6); $m_\varepsilon a_\varepsilon=3/5$; on the end both slices are explicit and differ by $O(\varepsilon)$ in the norm of line 634 | for item 4 data one needs $\eta(\varepsilon)\to0$, said only in line 635: F5 |
| E4, D2 | 59–68 | the inequality (1.1), the branch condition; Corollary reworded | True. (1.1) is an equality for Kerr–Newman (symbolic difference 0), and $(A/4\pi)^2-(q^4+4J^2)=(r_+^2+a^2)(r_+^2-a^2-q^2)(r_+^2+a^2+q^2)/r_+^2>0$. $\frac9{10}+\frac1{10}=1$, slack $\frac{12}5$. The data satisfy all hypotheses in line 61 (vacuum, connected, and item 3) | F8 |
| E5, D3 | 102–106 | Kerr 4-metric; vacuum by check 11 | True. By hand $-N^2+\beta^2X^2=-1+2mr/\Sigma$ and $\beta X^2=-2mar(1-z^2)/\Sigma$; check 11 run again | line 16 still says "checks 1–3": F6 |
| E7, D4 | 160, 167 | flow preserves the orientation; the axis consists of curves | True; the first is needed for the imaginary part of $W_1$ | none |
| E8, D5 | 187–189 | longer list of local symbols | each entry agrees with its use | incomplete: F12 |
| E9 | 193–199 | diagram | True: $r_1=1.8036$, $r_2=20.208$, signs, $\chi$ and the radii agree with 201–214 and 492–493 | none |
| E11, D6 | 258–261 | "The Hölder statements" | True, see 3.2 | none |
| E12, D7 | 265, 271–272, 280–281, 286 | $t=\frac12$; rows H2, H3, H11, H12, H17 | True, see 3.2 | F18 |
| E14, D8 | 305–310 | (O1): two more places in the source; (O3): new explanation | True. CD Lemma 3.18 (p. 19) assumes continuous functions; p. 37 applies it without mentioning continuity, and pp. 50, 55, 57 assert continuity without proof; the quotations are exact | line 312 was not adapted: F2 |
| E15, D9 | 324–331 | first proof of Prop. 4.2: what the source gives, two facts | True, see 3.1 | F9 |
| E16, D10 | 333–344 | contraction, bound, uniqueness, continuity, smoothness | True, see 3.1 | none |
| E23, D11 | 558, 561 | reason for $P=0$; the end in item 5 | True: in an orthonormal frame $K_{r\phi}=O(r^{-3})$ and $K_{z\phi}=O(r^{-5})$ | none |
| E24 | 579 | the correction in 6.4 is $\psi^2\Phi_\varphi T_0(\varepsilon y(\tau))$ | True, see 3.4 | F14 (565) |
| E25, D12 | 616 | the graph data are vacuum and complete | True | F5 |
| E26, D13 | 629 | branch condition in (1.1) holds strictly | True: $\frac{18}5-\frac65=\frac{12}5$ | none |
| E27, D14, D15 | 639–656 | Corollary 10.1 restated; hypersurfaces $\Sigma_\eta$; $H(S_\eta)>0$ | True, by argument and by an independent computation, see 3.5 | F10 |
| E28, D16 | 661–662 | conclusion with the function $\hat s$ | True, see 3.5 | none |
| E29 | 668–671 | identification by $g_*$; plan of Appendix A | True: the plan describes A.1–A.6 correctly, and the identification is needed for (A.13) | none |
| E30, D17 | 802–807 | A.5 applied to $\varepsilon y(\tau)$; remark on the source | True, see 3.3; quotations from pp. 14, 15, 18 exact | none |
| E31, D18 | 811 | longer list of textbook facts | True and used, see 3.3 | none |
| E32 | 823–825 | reduction to acausal $U$ | True, see 3.6 | facts used are not in the list of Section 11: F1 |
| E33, D19 | 854–865 | row of check 11; three paragraphs of numerical evidence | all numbers agree with the stored outputs, see 3.7 | F3, F15, F17 |
| E34, D20 | 869–883 | textbook facts by section | complete up to the entry F1, see 3.7 | F1 |
| E35, D21 | 891–896 | earlier package; arXiv data of CD | True as far as visible: v2 is the latest version, Mém. SMF 94 (2003), no erratum on the stored arXiv page; the description of Corvino–Schoen agrees with its source file | "including the points that Chruściel and Delay leave to the reader" (892): F2 |

A script found no dangling and no duplicated equation, lemma, section or check number.

## 3. The changes that carry mathematics

**3.1 First proof of Proposition 4.2 (324–344).**
* *Fact 1.* CD Theorem 3.6 (p. 13) with $k=2$ says exactly what is claimed: $\pi_bL_{\phi,\psi}$ is an isomorphism $\mathcal Y_b\to\mathcal Z_b$, and the norm of the inverse is bounded independently of $(K,g)$ near $(K_0,g_0)$ in $\phi^{-1}W^{5,\infty}_\phi\times W^{6,\infty}_\phi$, which $\delta$ in $C^6$ controls. Page 26 verifies its hypotheses.
* *Fact 2.* Lemma A.4 for $F_b$: $P_b^*$ contains two derivatives of $g$ and one of $K$; four further derivatives are needed; so $C^6$ is right.
* *Contraction.* $\|D(\cdot)\|\le C_1C_2R_1\le\frac12$. The ball is mapped into itself if $\|\pi_b\psi^{-2}\Psi(b)\|\le R_1/(2C_1)$, which holds for small $\delta$. This gives $\|y(b)\|\le2C_1\|\cdot\|$. (4.2): $\frac1{C_1}-C_2R_1\ge\frac1{2C_1}$. All constants are right.
* *Continuity.* The space $\mathcal Y_b$ depends on $b$; the text handles this with $y_j'=\pi_by_j$. $y_j'$ lies in the ball where (4.2) holds, because $\|y_j\|\le C\delta$. The chain of $o(1)$ terms is correct.
* *CD Proposition G.1* gives a bound for $(\delta K,\delta g)$ only (p. 14: $\delta x=(\delta K,\delta g)$). The remark in line 335 is correct. The old text cited it for a bound on $y(b)$, which it does not give; the contraction closes this gap.
* *Smoothness.* A.5 works with $\Phi_\varphi P_b^*$. For $|\alpha|\le m$ one needs at most $m+4$ derivatives of $b$; $m+6$ is enough.

**3.2 Hölder statements (258–261, H11, H12, H17).** Checked with pp. 14–17, 25–27, 58, 60–61 and symbolically. For $\psi=x^ne^{-t/x}$: $\psi^2e^{t/x}x^{-n}=\psi$ exactly. For $\psi=e^{-s/x}$ the quotient is $x^{-n}e^{(t-s)/x}$, bounded if and only if $t<s$. The integrand of (CD 3.25) is $x^8e^{(2s-4t)/x}$, integrable if and only if $t\ge s/2$. For $s=1$, $t=\frac12$: weight $e^{-3/(2x)}$, (CD 3.20) is $x^4e^{-1/(2x)}$, (CD 3.25) is $x^8$, Def. 3.12 needs $x^{-3}e^{-1/(2x)}$ bounded. All as in row H17.

**3.3 Appendix A.5, A.6, remark, plan.** I redid the equation (A.13), the list (A.15), the perturbation of the energy inequality, and the bootstrap. The orders $s=m-q-|\alpha|$, $t=|\alpha|-1-i$, $s+t=m-1-\sigma$ are right. I enumerated all products for $4\le m<40$: each is covered by the rule of A.6, and for $m=3$ the rule fails, so the condition $m\ge4$ in the text is needed and is satisfied. The proof of the rule (three negative cases) is correct. The smallness condition is used once, in $C^4$ (or $C^6$) and $H^5\times H^6$, and does not depend on $m$. The remark describes the source fairly.

**3.4 Section 6.4, last paragraph (579).** $y(\tau)$ is bounded near $y_0$, so $\varepsilon y(\tau)$ is small and A.5 applies with $\mathsf k=0$. I also redid (6.6)–(6.8) and the block-triangular derivative. Correct.

**3.5 Section 10.** Every step was redone. Independent test: I wrote Kerr in coordinates $(T,X)$ with $X^2-T^2=e^{2\kappa r_*}$, which are regular on the bifurcation sphere, took $\Sigma_\eta=\{T=\eta c_0\chi(X)\}$ with normal speed $\eta\sqrt{\Sigma(r_+,z)}$ at $S$, and computed $H$ and $\theta_\pm$ from the 4-metric with 50 digits, for three values of $\eta$ and two latitudes. Result: $\theta_+(S_\eta)=0$ to $10^{-37}$; $\theta_-(S_\eta)<0$; area element $\frac{18}5\sin\theta$, so the area is $72\pi/5$; $H(S_\eta)/\eta$ agrees with the author's formula for $\mathsf h$ to at least 6 digits, with a difference that falls like $\eta^2$ ($0.42439$ at $\theta=0.5$, $0.43416$ at $\theta=1.4$); on all 24 leaves tested in each case $H>0$ and $\theta_+>0$. The second effect ($\mathcal Bf=0$) is correct, since $f$ is axisymmetric. The definitions of Section 1 transfer, with $\hat s$ in place of $r$.

**3.6 Reduction to acausal $U$ (823–825).** Correct. If the normal exponential map is injective on the tube, the tubes over $U_i'$ and $U_j'$ meet exactly in the tube over $U_i'\cap U_j'$; each component of it contains a piece of $U$; there both extensions have the same $\xi$, $\nabla\xi$. The rest of Lemma B.1 was redone and is correct.

**3.7 Section 11.**
* *Checks.* I ran all eleven checks from a private copy: every statement is `True`, the numbers equal the stored ones.
* *Evidence.* I ran again: the Galerkin code with mesh $0.125$ ($x_{\min}=0.06$ for azimuthal numbers 0 to 3; $x_{\min}=0.09$ for 0), both tubes, the common $n$ in both tubes, and the coarse model run. All outputs were reproduced digit for digit (except the running times). The numbers in lines 856–865 agree with the stored outputs. The author says clearly that this is not part of the proof and that Galerkin values are upper bounds. One sentence is too strong (F3).
* *List of textbook facts.* I compared it with every unproved fact in Sections 2–10 and in the Appendices. One entry (two facts) is missing (F1). The paragraph "Not needed" (885) is correct.

**3.8 The two signs that decide the theorem.** These passages did not change, but everything depends on them. With my own spectral code, which uses only (2.2), (2.4)–(2.6) and (2.11): $\mathcal P(\Phi(I_\varepsilon))/\varepsilon=(-0.99999,\,-2\cdot10^{-11})$ at $\varepsilon=10^{-4}$ (Lemma 6.1: $(-1,0)$). For the raw wave with $n=400$, normalized: $(-0.050624,1)$ at $r=1.9$, $s=+1$, formula (1): $(-0.050623,1)$; $(0.239925,-1)$ at $r=1.9$, $s=-1$, formula (1): the same; $(0.047141,-1)$ at $r=20.2$, $s=-1$, formula (1): $(0.047142,-1)$. The ring values and their sum $-81379095/816291593<-\frac1{11}$ were recomputed in exact arithmetic.

## 4. Findings

None of the findings changes a statement of Theorem A or of the Corollary.

**MINOR**

* **F1. Lines 880–881 with 823–824 and 621. The list "What the proof rests on" is not complete.** The new reduction uses two standard facts that are not listed: each point of a spacelike hypersurface has a spacetime neighbourhood in which a piece of the hypersurface is acausal; the normal exponential map of $U$ is injective on a tube whose radius is a positive continuous function on $U$. *Effect:* item 4 only. Lemma 8.1 applies Lemma 2.2, hence Lemma B.1, to the graph $t=\eta f$, and line 823 exempts only the slice $t_{\mathrm{BL}}=0$. *Repair:* add the two facts to the list, and write in line 823: "(Not needed for the slice $t_{\mathrm{BL}}=0$, nor for the graph of Section 8: $t_{\mathrm{BL}}$ and, for small $\eta$, $t-\eta f$ are time functions.)" I checked the second claim: $\mathbf g^{-1}(dt-\eta\,df,dt-\eta\,df)=-N^{-2}+O(\eta)$ on the compact support of $f$. With this sentence Theorem A does not use the reduction at all.
* **F2. Line 312 (and 892). Leftover of the old version.** "All three are proved below: … (O3) in Section A.5." (O3) is the proof of CD Proposition 5.10, a statement on Hölder spaces. A.5 does not prove it; since the changes D6–D10 it is not used either (lines 261, 281). *Effect:* none. *Repair:* "(O1) is proved in Section 4.4 and (O2) in Lemma A.4, in our setting. (O3) is not needed: Section A.5 proves smoothness and the extension by zero without Hölder spaces." In line 892 write "including what is needed in place of the points that Chruściel and Delay leave to the reader".
* **F3. Lines 864–865. Too strong.** "(4.1) holds pointwise up to an error that falls when the mesh is refined." The author's own README says that the error is not resolved near the cut-off $x_{\min}$. In the stored fine run it reaches $71$ (relative to a KID of size 1) at $x=0.051$; in the coarse run $413$ at $x=0.109$. The two runs also differ in $x_{\min}$ ($0.09$ and $0.05$), not only in the mesh. *Effect:* none (illustration). *Repair:* "… at the printed points with $x>0.28$ the error falls from $3\cdot10^{-3}$–$0.16$ to $10^{-5}$–$4\cdot10^{-3}$ when the mesh is refined and $x_{\min}$ is lowered; next to $x_{\min}$ it is not resolved."
* **F4. Line 5. Outdated status.** "The second round is pending" contradicts line 858, which quotes a result of round 2. *Repair:* update the sentence.
* **F5. Lines 47–48 with 45 and 616. Condition stated too late.** The new sentence in item 5 (convergence on the end) holds for the data of item 4 only if $\eta=\eta(\varepsilon)\to0$. Section 8 says only "for small $\eta$"; the condition is in line 635. *Effect:* none, since $\eta$ is free. *Repair:* in line 616 "Choose $\eta=\eta(\varepsilon)>0$ small, with $\eta(\varepsilon)\to0$ as $\varepsilon\to0$."

**TYPO and small points of clarity**

* **F6.** Line 16: "checks 1–3" should be "checks 1–3, 11"; the vacuum property now rests on check 11 (106, 272, 883).
* **F7.** Line 595: `\mathrm{tr}\,_{S_{\bar r}}K` has the thin space before the subscript; it should be `\mathrm{tr}_{S_{\bar r}}\,K`. This is an error of the automatic replacement; I found no other.
* **F8.** Lines 10–11 ("not used elsewhere") and 640 ("Nothing else depends on it"): line 68 now sends the reader to Corollary 10.1. Write "Theorem A does not use it".
* **F9.** Line 327: the source has the spaces $\mathring H$ (closure of $C_c^\infty$), the text has $H$. They agree by the density shown in A.1 (681); say so here.
* **F10.** Line 648 uses $v$ for $\sqrt{\Sigma(r_+,z)}$, line 664 for the ingoing Kerr coordinate.
* **F11.** Line 305: "Section 8.6", "Section 8.9" are sections of the source; add the prefix CD, because the text has its own Section 8.
* **F12.** Lines 187–189: the list omits $\eta$ ($\partial_\phi$ in 2–6, small parameter in 8–10), $t$ (time in 2, 8, 10; weight parameter in 4.1; Sobolev exponent in A.5, A.6), the step $h$ of a difference quotient (A.3, A.5) and $c_q$ (A.5).
* **F13.** (A.15) (789) comes before (A.14) (801).
* **F14.** Line 565: the version in 6.4 also uses (A.12), for $\|w\|_{C^2}=O(\varepsilon)$.
* **F15.** Lines 858 and 913 refer to files in `reviews/`, which a reader of the document alone does not have.
* **F16.** Lines 39, 51, 595: sets such as $\{r>R\}$ are meant in $M_+$ (line 33), but line 110 uses $r=r_++s^2$ on both sides of $S$. Add once: "sets defined by $r$ are subsets of $M_+$".
* **F17.** Lines 861–862: the profile in this evidence is only nine times differentiable, and the wave is resolved only for large $n$ (README). Half a sentence would do.
* **F18.** Row H17 (286) lists (CD B.1), but the last column does not say why it holds. It is the inclusion $\kappa_p(B_1)\subset\Omega$ of line 721, with footnote 15 on p. 60 of the source for the factor $\lambda$.

## 5. Where I stopped when reading the text from beginning to end

Lines 5 (F4); 10–11 and 68 (F8); 16 (F6); 47–48 (F5); 51 (F16); 187–189 (F12); 258–261 (the author's reading of CD Proposition 5.10 is an interpretation, and the text says so; it is not used); 305 (F11); 312 (F2); 327 (F9); 565 (F14); 595 (F7); 642 ($S_\eta\subset\{r_+<r<r_a\}$ although $S_\eta$ lies on the horizon, where the Boyer–Lindquist radius is $r_+$; the reason, that $r$ is a function on $M_K$ carried over to $\Sigma_\eta$, comes only in 649); 648 and 664 (F10); 658 (the surfaces $S_{\eta,s}$ are only said to be possible; a formula, for example $s'=s+(1-\chi_1(s))\,\sigma_\eta(z)$ with $S_\eta=\{s'=\sigma_\eta(z)\}$, would help); 789 (F13); 823 (F1); 858 (F15); 862 (F17); 864–865 (F3); 880–881 (F1); 904 (the statement on Hirsch–Huang is not in the abstract; give the number of the theorem).

I found no step that I could not follow in the end, and no statement of a theorem, lemma or proposition that is stronger than what is proved.

## 6. What was checked, and how

*By argument (redone by hand):* all changed passages; (2.3), (2.7)–(2.12); Lemmas 2.1, 2.2, 4.1, 4.3; both proofs of Proposition 4.2; R1–R6 and Lemma 5.2; Section 5.7; Lemma 6.1; 6.2–6.4; Sections 7–10; Appendices A and B. The quotations from CD and the page numbers given in the text (I read pp. 4–27, 34–38, 49–68, 77–78).

*Numerically or by computer algebra (scripts in `/workspace/reviews/scratch_f/`):* the author's eleven checks and part of the evidence (3.7); own tests: `t/sec10_kruskal.py` (3.5), `t/charges_own.py` (3.8), `t/small_checks.py` (exponents, exact numbers, Kerr–Newman identity; the matrix $\mathbf M_\infty$ of Lemma 5.2 is injective for 200 random metrics), `t/a5_cases.py` (3.3), `t/xref.py` (cross-references).

*Not checked:*
* whether (1.1) and the hypotheses in line 61 are literally those of the original problem (the problem file was closed to me);
* the numbers quoted from `reviews/round2_D_solver.md` in line 858 (closed to me; my run of the author's code gives compatible values);
* the longer evidence runs (Galerkin code with mesh $0.0625$ or with $l_{\max}=6,8$; the fine model run): I compared the text with the stored outputs only;
* the proofs inside CD (elliptic regularity, scaling) behind CD Theorems 3.6 and 5.9; this concerns only the first proof of Proposition 4.2;
* the printed version of CD, the full texts of the related papers in lines 904–906, and the statement on issue #8757 in line 891;
* the author's statements on who wrote and who ran which code.
