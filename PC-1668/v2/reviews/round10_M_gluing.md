# Round 10, referee M: the gluing theorem

Text: `/workspace/reviews/solution_as_reviewed_round10.md`; line numbers refer to it. Source: Chruściel–Delay, gr-qc/0301073v2 ("CD"), PDF pages and TeX. Scope: Sections 3, 4, 6.4, Appendices A and B, and the ten passages of `changes_after_round9.md`. My scripts and outputs are in `/workspace/reviews/scratch_m/`.

## 1. Result

I assumed that there is a gap and redid every step. **In the second proof (Appendix A) I found no gap.** The first proof rests on a theorem of the source, CD Theorem 3.6, and one step in the printed proof of that theorem is wrong for base data different from Kerr. The theorem itself remains true and a short remark repairs the step, but this point belongs in the text's list of things that the source leaves open (O1–O3), and it is not there (F1). Everything else concerns wording and completeness of the table. No finding is FATAL or MAJOR.

**Is Proposition 4.2 proved unconditionally? Yes, by Appendix A.** That proof uses Lemma 4.1 (with Lemma 2.2 and Appendix B) for the kernel, and the textbook facts listed in A.6 and Section 11. It uses nothing from the source. The first proof uses parts of Appendix A and, in place of Lemmas A.2 and A.3, CD Theorem 3.6; with the repair F1 it is complete too.

| Part | Verdict |
|---|---|
| Quotation, 4.1 | PASS |
| Table, 4.2 | PASS AFTER MINOR FIXES (F2, F3, F4: row H14) |
| Lemma 4.1 with Lemma 2.2 and Appendix B | PASS |
| First proof, 4.4 | PASS AFTER MINOR FIXES (F1; wording F5, F6, F7) |
| Second proof, Appendix A | PASS (F8, F9, F10 are wording only) |
| Lemma 4.3 | PASS |
| Section 6.4 | PASS |
| Ten changed passages | PASS |

## 2. Findings

None of them affects Theorem A.

**F1. MINOR. Line 336 (and 309–318). The theorem quoted for the linear isomorphism has a slip in its printed proof when $b\ne b_*$.**
The source gives no separate proof of CD Theorem 3.6 (p. 13); it refers to CD Theorem 3.4 and its proof (p. 12). There a functional is minimized over $\mathcal K_0^{\perp_g}$, and the weak equation (CD 3.7) is then written for *all* $(\delta Y,\delta N)\in\mathring H^1\times\mathring H^2$. A minimizer over $\mathcal K_0^{\perp_g}$ satisfies it only for test elements in $\mathcal K_0^{\perp_g}$. For $b=b_*$ the rest is automatic, because $P_0^*e_a=0$. For $b\ne b_*$ it is not, because $\mathcal K_0$ is not the kernel of $P_b^*$ (test 6: $|P_b^*e_a|$ grows linearly with $|b-b_*|$). The first proof, and CD Theorem 5.9 itself, use exactly the case $b\ne b_*$.
*Why it is harmless.* Let $e_a'$ be an $L^2_\psi(g_b)$-orthonormal basis of $\mathcal K_0$, with all inner products in $L^2_\psi(g_b)$. The minimizer solves $L_{\phi,\psi}y=f+k$, $k=\sum_a\langle\Phi P_b^*y,\Phi P_b^*e_a'\rangle e_a'$. So $k\in\mathcal K_0$, $|k|\le C\|y\|$, and $k$ is smooth on $\overline\Omega$. The regularity argument and the uniform bound are unchanged, and $\pi_bL_{\phi,\psi}y=f$.
*The second proof is not affected:* it solves the linear equation only at $b_*$, and there the step is correct and is justified (lines 751–752, "since both sides vanish on $\mathcal K_0$").
*Repair.* Line 336, after "see H14.)", add:
> (In the printed proof, p. 12, the weak equation (CD 3.7) is stated for all test elements. For $b\ne b_*$ it holds only for test elements in $\mathcal K_0^{\perp_{g_b}}$, because $\mathcal K_0$ is the kernel of $P_0^*$ and not of $P_b^*$. So the minimizer solves $L_{\phi,\psi}y=f+k$ with $k\in\mathcal K_0$ and $|k|\le C\|y\|$. The elements of $\mathcal K_0$ are smooth on $\overline\Omega$, so the regularity argument is unchanged and the theorem holds as stated. It also follows from Lemma A.3: $\pi_b:\mathcal Y\to\mathcal Y_b$ and $\pi:\mathcal Z_b\to\mathcal Z$ are isomorphisms with inverses $\pi$ and $\pi_b$, and $\pi L_{\phi,\psi}\pi_b:\mathcal Y\to\mathcal Z$, with $L_{\phi,\psi}$ taken at $b$, depends continuously on $b\in C^6(\overline\Omega)$ in operator norm and equals $L_0$ at $b_*$.)

In line 309 write "Four points", and add after (O3): "(O4) the weak equation (CD 3.7) for $(K,g)\ne(K_0,g_0)$; see the first fact in Section 4.4."

**F2. TYPO. Line 289 (H14).** "the example $\varphi=e^{-s/x}$, $\phi=x^2$" is the notation of the source, but here $\varphi$ is $x^2$. *Repair:* "the example $\upsilon=e^{-s/x}$ (their $\varphi$), $\phi=x^2$".

**F3. TYPO. Line 289 (H14).** "verified in the source in the proof of CD Thm 5.9 (p. 26)" is true only for the inequality (CD 3.4) and the asymptotic condition. *Repair:* "consequences of H4–H8, not separate assumptions: ellipticity is CD Cor. 2.4; the scaling property is stated on p. 25 before CD Thm 5.9 and shown at the end of App. B; (CD 3.4) and the asymptotic condition are verified in the proof of CD Thm 5.9 (p. 26)".

**F4. MINOR. Line 289 (H14). Two hypotheses of the abstract theorems have no row.** Both hold. They are the condition on $\mathrm{Ric}(g_0)$ in CD Theorem 3.6 and the differentiability of (CD 3.13) in CD Theorem 3.9. *Repair:* add to H14: "CD Thm 3.6 (p. 13) also asks for $\mathrm{Ric}(g_0)\in\phi^{-2}W^{k+2,\infty}_\phi$; this holds because $g_*$ is smooth on $\overline\Omega$. CD Thm 3.9 (p. 14) also assumes that the map (CD 3.13) is differentiable near zero; this is (O2), proved in Lemma A.4."

**F5. TYPO. Lines 331–333.** $P_b^*$ is used without a definition, and it is not said which metric defines the norms of $\mathcal Y_b$, $\mathcal Z_b$. *Repair:* after the display in line 332 add: "Here $P_b^*$ is $P^*$ at $b=(K,g)$, the adjoint with respect to $g_b=g$. The norms formed with $g_b$ and with $g_*$ are equivalent, uniformly for $b$ near $b_*$ in $C^6(\overline\Omega)$; I use those of $g_*$."

**F6. MINOR. Lines 349–350. The sentence on independence is correct but not complete.** The first proof also uses the density statement of A.1 (line 333 says so), and through A.5 the inequalities (A.9), (A.10) and the multiplication rule of A.6. *Repair:* "The first proof is not independent of it: it uses the density statement of A.1, Lemma A.4, (A.12) and Section A.5 (and with it (A.9), (A.10) and the rule in A.6). What it takes from the source is the linear isomorphism, CD Theorem 3.6, in place of Lemmas A.2 and A.3."

**F7. TYPO. Lines 311–312.** "Its applications (… p. 37; … p. 50; … pp. 55 and 57)" is not exact. CD Lemma 3.18 is applied on p. 37 (through CD Theorem 3.19), on p. 44 (proof of CD Theorem 8.9, not mentioned in the text; there "it should be clear" that the map is differentiable) and, in similar form, in the second case of p. 50. In the first case of p. 50 and on pp. 55 and 57 the source uses the intermediate value theorem in one parameter. The point that continuity is used without proof is right in all of these places. *Repair:* "Its applications (proofs of CD Theorems 8.1 and 8.9, pp. 37 and 44; CD Section 8.6, p. 50) and the similar arguments with one parameter (CD Section 8.6, p. 50; CD Section 8.9, pp. 55 and 57) check the limit or the sign of these maps and use their continuity without proof;".

**F8. TYPO. Line 743.** $\alpha\big(g_{*k(i}\partial_{\zeta_{j)}}\hat Y^k\cdot2\big)$. *Repair:* $\alpha\big(2g_{*k(i}\partial_{\zeta_{j)}}\hat Y^k\big)$.

**F9. TYPO. Line 802.** The coefficients $c$ are bounded for $|u|\le1$ only if $\hat g+\mu_pu_2$ stays uniformly positive definite, and "$\mu_p\le1$" does not give this. It is true in ordinary charts, because $\mu_p\le\frac12e^{-2}<0.07$, while the smallest eigenvalue of $g_*$ in the charts ($r$, stereographic coordinates with $|\xi|\le1$) is at least $1.09$ (test 7). *Repair:* replace "for $|u|\le1$, uniformly in $p$ (because $\mu_p\le1$ and" by "for $|u|\le u_0$ with a small $u_0>0$, uniformly in $p$ (because $\mu_p\le1$, $\hat g+\mu_pu_2$ stays uniformly positive definite, and", and add "$|u|\le CR\le u_0$ if $R$ is small."

**F10. TYPO. Line 825.** "smooth functions act on it" is unclear. *Repair:* "that composition with a smooth function maps bounded sets of $H^m(B)$, $m\ge2$, to bounded sets and is a smooth map".

## 3. Answers to the ten tasks

**Task 1 (quotation).** CD Theorem 5.9 and CD Corollary 5.11 agree with the TeX word for word (one stray parenthesis of the source is dropped, and the one insertion is in brackets). The hypotheses of CD Proposition 5.10 are summarized correctly; its conclusion is not quoted, and the text does not use it. The definitions of $H^k_{\phi,\psi}$, $W^{k,\infty}_\phi$, of the Hölder norm (p. 58) and of $C^\infty_{\phi,\upsilon}$ (p. 27) are correct. The remark on the weight is right: CD Theorem 5.9 is CD Theorem 3.9 with $\psi=e^{-s/x}$. The remark on the Hölder statements is right: $\psi^2e^{t/x}x^{-n}\le C\psi$ holds for $\psi=e^{-s/x}$ if and only if $t<s$, with equality of the two sides for $\psi=x^ne^{-t/x}$; and (CD 3.25) needs $t\ge s/2$.

**Task 2 (table).** Every row has the right content, and the pages are right except for the wording in H14 (F3). In the other direction, these are all hypotheses and conventions that I found in force in CD Theorems 5.9 and 3.6:

| In the source | In the table |
|---|---|
| $M$ smooth, $\overline M$ compact with boundary; no other condition on $M$ (footnote 4, p. 11), so none on connectedness or completeness | H1 |
| $n\ge2$ (p. 4); weights smooth and positive (p. 58) | no row; trivial here |
| $s>0$, $k>n/2$ | H2 |
| $(K_0,g_0)$ vacuum, no cosmological constant, normalization (CD 2.1) | H3, (2.1) |
| behavior of $g_0$ at $\partial M$; $g_0\in W^{k+4,\infty}_{\rm loc}$ | H4, H5 (H4 contains the local condition) |
| (CD 5.10a)–(CD 5.10c) | H6–H8 |
| $\mathrm{Ric}(g_0)\in\phi^{-2}W^{k+2,\infty}_\phi$ (Thm 3.6) | **no row** (F4); holds |
| $K_0\in\phi^{-1}W^{k+3,\infty}_\phi$ (Thm 3.6) | H8 |
| (CD A.2) for $i\le k+4$; scaling property | H17, H14 |
| inequality (CD 3.4) outside a compact set; asymptotic condition b) | H14; also Lemma A.2, Step 1 |
| closeness of $(K,g)$, smallness of the source | H9–H11 |
| differentiability of (CD 3.13) (hypothesis of Thm 3.9) | **no row** (F4); (O2), Lemma A.4 |
| $\mathring H$ as closure of compactly supported fields | A.1 (density) |
| identification of vectors and covectors by $g$ | $\hat g$ in (4.1) |
| kernel $\mathcal K_0$ in $\mathring H^1\times\mathring H^2$, projection in $L^2_\psi(g)$ | H13, 4.1 |

**Task 3 (kernel).** The kernel is exactly $\mathrm{span}\{e_1,e_2\}$. An element is in $H^1_{\rm loc}\times H^2_{\rm loc}$, hence smooth by the bootstrap in lines 300–301, hence a KID, hence by Appendix B and Lemma 2.2 a combination of the two. Growing elements need no separate treatment: *all* local solutions on $\Omega$ form a 2-dimensional space, whatever their growth. Conversely $e_1,e_2$ are smooth on $\overline\Omega$ and lie in $\mathring H^1\times\mathring H^2$. I rederived Lemma 2.2 (i)–(iii) and all steps of Appendix B (gauge condition, reduced equation, $\frac12(\nabla_nh)_{ij}$, $\mathcal E=0$, remaining components, uniqueness, time functions). Test 8 confirms (2.12). Test 3 confirms the dimension 2 without Weyl invariants and without Appendix B.

**Task 4 (first proof).** CD Theorem 3.6 states an isomorphism $\mathcal K_0^{\perp_g}\cap(\mathring H^{k+3}\times\mathring H^{k+4})\to\mathcal K_0^{\perp_g}\cap(\mathring H^{k+1}\times\mathring H^k)$ for all $(K,g)$ close to $(K_0,g_0)$, with a bound for the inverse that does not depend on $(K,g)$. For $k=2$ these are $\mathcal Y_b$ and $\mathcal Z_b$. This is what the text uses; see F1 for its proof. The contraction, the self-map, the bound with $2C_1$, (4.2), uniqueness in the ball, and the continuity argument with $y_j'=\pi_by_j$ are correct. CD Theorem 5.9 is not really needed here: the contraction gives existence again. Smoothness and item 4 follow from A.5; the required derivatives of $b$ are covered. On the independence sentence see F6.

**Task 5 (Appendix A).** I redid it line by line. Correct are in particular: Lemma A.1 (a)–(c); the absorption in Lemma A.2; the commutator with $\theta$ (only $Y,N,\nabla N$); compactness; (A.5)–(A.7); the mapping property by transposition; (A.8) (the factor $\lambda^3$ cancels); (A.9) and (A.10) with constants independent of $p$; the four difference-quotient steps; the exponents in Lemma A.4 (both components carry the same $\mu_p$, the prefactor is $\mu_p^{-1}$); the $\ell^2$ sums; the contraction; (A.12); (A.13a); the closeness of $c_q$ in $C^{2-q}$; $[\theta,\mathcal L_{p,u}]:L^2\times H^1\to H^{-1}\times H^{-2}$; $f\in H^{m-1}\times H^{m-2}$; all products in the bootstrap and the rule in A.6; (A.14). The rule has room: $s+t+\sigma\ge3$ against the critical value $\frac32$. Regularity count: (A.14) for $|\alpha|$ derivatives needs $b\in C^{|\alpha|+2}$ in the second proof and $C^{|\alpha|+4}$ in the first, so $|\alpha|+6$ is enough.

**Task 6 (Proposition 4.2, Lemma 4.3).** Both proofs give items 1–4 with constants that depend only on what is stated (and on the fixed choices of $\Omega$, $b_*$, $x$, charts, $\lambda$ and cut-offs). Lemma 4.3 is correct; it only needs that $g'$ is a metric.

**Task 7 (Section 6.4).** Correct. $\mathcal G=\psi^{-2}\Psi(b_{\tau,\xi})+F(b_{\tau,\xi},\tau^2y)$, where $b_{\tau,\xi}$ is smooth in $(\tau,\xi)$ with values in $C^4(\overline\Omega)$ and $\Psi(b_{\tau,\xi})$ is supported in $\mathcal C$. So Lemma A.4 applies. I rederived (6.7), (6.8) and the block-triangular derivative. Besides what line 574 lists, it uses Lemma 4.1 (inside Lemma A.3), the computation of Lemma 4.3 (cited in line 583) and the disjoint supports of $V_1,V_2$ (no cross term in $D^2\Phi_*$; part of (5.18)). It does not use item 3 of Proposition 4.2 or a degree.

**Task 8 (tests).** See Section 5.

**Task 9 (ten passages).** Lines 72–74, 190, 366–368, 437–438, 503, 516, 522–525, 557, 626–629, 666–669. Every new sentence is true and fits. The only one that needs a computation is change 10: for $h=2fK$ and totally geodesic $S$, $\delta H=\frac12\nu(\mathrm{tr}_Sh)-\mathrm{div}_S(h(\nu,\cdot)^T)$. With $\mathrm{tr}_{S_r}K=0$ this is $-2\,\mathrm{div}_S(fK(\nu,\cdot))=-2K(\nu,\nabla_Sf)$, because $K(\nu,\cdot)$ has only a $\phi$-component that does not depend on $\phi$ and is therefore divergence-free on $S$.

**Task 10.** See Section 4.

## 4. Cold read: where a reader stops

(a) *Something is missing or misleading there (repairs above or here).*
* 289: F2, F3, F4. 309–318: F1 (O4). 311: F7. 331–333: F5. 336: F1. 349–350: F6. 743: F8. 802: F9. 825: F10.
* 253: the hypotheses of CD Proposition 5.10 are given, but not its conclusion. Add "Its conclusion, weighted Hölder regularity of the solution, is not used here."
* 343: why (A.12) holds for $\Phi_\varphi P_b^*$. Add "(the coefficients of the scaled operators are bounded in $C^4(B_1)$ for $b$ bounded in $C^6$)".
* 682: "$C$ … depend only on $b_*$, $\Omega$, $x$ and $\mathcal C$". Add "and on the charts, $\lambda$ and the cut-offs, which are fixed once".
* 724: the constants of Lemma A.1 must not grow when $x_0$ is decreased. Add "(Lemma A.1 remains true with the same $C$ for smaller $x_0$)".
* 790: the closed ball $\{\|y\|\le R\}$ against the open ball in Lemma A.4. Add "after making $R$ smaller".
* 800: why $\mathsf k$ is bounded. Add "(by the bound for $y(b)$ and Lemma A.4, since $\mathsf k=(1-\pi)[\psi^{-2}\Psi(b)+F(b,y(b))]$)".

(b) *Correct, but the reader has to compute or to open the source.*
* 209: monotonicity of the horizon radius in $\varepsilon$ (clear from $m_\varepsilon$ decreasing, $a_\varepsilon$ increasing).
* 217: $r_1-\ell\ge1.8026>1.8015$.
* 264–267: the remark on $t$ and $s$; not readable without pp. 14–18, 26, 61 of the source.
* 284: the weighted norm of $K-K_*$ is bounded by a $C^5$ norm.
* 292: row H17, the densest row; every item needs the source.
* 301: $\nabla\nabla Y$ from $\nabla\mathcal L_Yg$ and curvature.
* 345: $\pi_{b_j}\to\pi_b$ (finite rank).
* 347: A.5 has to be read a second time with $\Phi_\varphi P_b^*$ and $g_b$.
* 692: no $\nabla N$ in the second row of (A.1) (I checked it in (CD 2.4)).
* 726: the commutator $[T_0,\theta]$.
* 736: (A.5) for $|\alpha|\ge1$.
* 738: the covering.
* 745: "by transposition".
* 766: the orders of the commutator.
* 780: the powers of $\psi(p)$, $\varphi(p)$, $\lambda$ in (A.11).
* 806: closeness of $c_q$ in $C^{2-q}$.
* 808–812: the bootstrap; the place where I needed most time. A small table of the possible $(\sigma,s,t)$ for $m=4$ would help: $\sigma=1$: $(-1,3),(0,2),(1,1),(2,0),(3,-1)$; $\sigma=2$: $(-2,3),(-1,2),(0,1),(1,0),(2,-1),(3,-2)$.
* 837–839: the reduction to acausal $U$; correct, but Theorem A does not need it.
* 846–847: the derivative of the second fundamental form as an evolution equation.

## 5. How each statement was checked

*By an argument:* everything called correct in Section 3, that is, by redoing the derivation by hand.

*Numerically, with my own code* (Taylor arithmetic, geometry and (CD 2.4) written by me; support, not proof):

| Test | Result |
|---|---|
| 1. (A.11) end to end, both boundaries, Kerr and perturbed base data (`t1b`, `t1c`) | relative difference at most $2\cdot10^{-56}$ at $x(p)=0.2$, $0.05$ (60 digits) and $2\cdot10^{-122}$ at $0.01$, $0.002$ (330 digits; 60 digits do not resolve $x(p)=0.002$, where $\mu_p\approx10^{-220}$) |
| 1c. Uniformity in $p$: $\widehat F_p$ for a fixed $\hat y$, $x(p)$ down to $10^{-7}$ | finite limit at both boundaries. At $r_b$ it is reached within $0.6\%$ at $x(p)=10^{-2}$. At $r_a$ the first component still grows from $3.6$ at $x(p)=10^{-2}$ to its limit $39.6$, because $g_{rr}=\Sigma/\Delta$ grows to $2047$ at $r_a$. So the constants are uniform, but large at $r_a$ |
| 2. Lemma A.1 (b) on the Kerr slice, $m=0,1,2,5$: smallest quotient for supports that approach the boundary | $2.61$, $2.12$, $1.95$ at $r_b$ and $0.019$, $0.0095$, $0.0050$ at $r_a$; always above the value $2\lvert\nabla x\rvert^2$ at the boundary, which is $1.82$ and $8.9\cdot10^{-4}$ (small, because $r_a$ is close to $r_+$, but positive) |
| 3. Kernel dimension from (CD 2.4) alone, by parallel transport of the rank-10 connection around five loops | common fixed space of dimension exactly 2 (singular values $2\cdot10^{-12}$, $4\cdot10^{-14}$, then $0.115$); it contains $e_1,e_2$ |
| 4. (CD 2.4) is the adjoint of the derivative of (2.1); (A.2), (A.3) integrated | equal up to $8\cdot10^{-15}$; equal in all 12 printed digits |
| 5. Smallest eigenvalues of $\lVert T_0y\rVert^2/\lVert y\rVert^2$ on $\Omega$, with a $C^\infty$ $x(r)$ as in Section 3 | azimuthal number 0, $\{N,Y^\phi\}$: two values tending to $0$ ($3\cdot10^{-14}$, $6\cdot10^{-10}$), then $7.5\cdot10^{-8}$; $\{Y^r,Y^z\}$: $4.8\cdot10^{-5}$; number 1: $4.063\cdot10^{-9}$ (stable under refinement); number 2: $6.4\cdot10^{-7}$ (still decreasing slowly with $x_{\min}$). No sign of a third kernel element; the numbers in Section 11 of the text ($5.9\cdot10^{-8}$, $4.1\cdot10^{-9}$, $5.5\cdot10^{-7}$ for 0, 1, 2) have the same size; the function $x(r)$ need not be the same. Galerkin values are upper bounds |
| 6. Orders in the bootstrap (570 products, $4\le m\le15$) and in Lemma A.3; $P_b^*e_a$ for $b\ne b_*$ | no violation; $\lvert P_b^*e_a\rvert$ linear in $\lvert b-b_*\rvert$ (F1) |
| 7. Positivity of $\hat g+\mu_pu_2$ (F9) | holds for $\lvert u\rvert\le1$ in stereographic charts |
| 8. The Weyl invariant (2.12), from $E_{ij}$ and $B_{ij}$ of the 3-dimensional data, 12 random points with random $m$, $a$ | relative error at most $8\cdot10^{-60}$ |
| The author's check 10, run from a private copy after my own tests | all True, residuals at most $3\cdot10^{-60}$ |

The files `t5_gap.py` and `t5_m0.txt` are a first version of test 5 with an unsuitable trial space (lowest value $3\cdot10^{-6}$ instead of nearly $0$). That was a defect of my code, not of the text; `t5b` and `t5c` replace it.

*Not checked:* Sections 5.1–5.6, 7, 9 and 10 beyond the changed sentences; (2.12) as an exact identity (I tested it numerically; I did not run the author's check 11); the flux formula (2.9) by my own code (I rederived it by hand); the books and papers on which CD rely (Morrey; their [26]); the printed version of CD; the nonlinear solver as a whole (no run of my own); eigenvalues for azimuthal numbers $\ge3$ (Lemma A.2 covers them by its proof); the sizes of $\delta$, $R$, $\varepsilon_0$. The author's evidence folders and the earlier reviews were closed to me.

*Run rules.* Three scripts took 84, 92 and 114 seconds instead of about one minute, and for about 7 seconds three scripts ran at the same time instead of two. Nothing was deleted, and nothing was changed outside the scratch folder and this report.
