# Referee report: Section 3 of `extension.md` and `certify_family.py`

Scope: (3.1)–(3.20), Lemmas 3.1 and 3.2, Proposition 3.3, Corollary 3.4, Sections 3.4–3.6, `certify_family.py` (read completely), and what these use from `solution.md` ([S, Lemmas 4.2, 4.3, 4.4], Step 1 of [S, Proposition 6.1]). Other parts of the text were not refereed. I did not run or rely on the author's tests (I looked at the first lines of `tests/plant_curve.py`, after I had fixed my own list of planted changes). Work time: 2027-01-01, 01:19 – 03:14 UTC. My scripts and outputs are in `reviews/ext_B/`.

## 1. Verdict

* **Proposition 3.3: proved: yes**, for every $c\in[0,1]$, provided that Arb/python-flint and double-precision arithmetic (numpy, OpenBLAS) work correctly within the stated error bounds. One condition that the proof needs (exactly symmetric, normalised centres) is not checked by the program. I checked that it holds, see finding 1.
* **Corollary 3.4: proved: yes.**

I found no error of severity A. I tried to break the formulas, the constants, the rounding analysis and the control flow, and did not succeed.

## 2. Findings

**1 (B, easy to fill). The symmetry and the normalisation of the centres are needed, but the program does not check them.**
Places: Section 3.2, "the program chooses 16 finite *symmetric* elements $\bar x_{ab}\in\mathcal X$"; docstring, "to propose the centres …, which need no trust"; Section 9, "`family_fourier.py` … needs no trust"; Section 3.6, "verifies all conditions of Sections 3.2 to 3.5".
The contraction runs in the real space $\mathcal X$ and needs $\bar x\in\mathcal X$. The equality of the norms of the columns $j$ and $-j$ in (ii) and the real part in `margin` use $\bar z_{-k}=\overline{\bar z_k}$ exactly, and the equation needs $\bar z_{\pm1}=1$, $\bar z_0=0$. The program takes all this from `full`, `resize` and `symmetrise` in `family_fourier.py`; there is no `need` for it. Only the self-test of $D_xH$, "not a step of the proof", reacts to a large asymmetry. Experiment (6 cells, $c\approx0.5$): if $10^{-11}$ is added to $\bar z_2$ but not to $\bar z_{-2}$ in all nodes, the program accepts the cells; with $\bar z_{\pm1}=1+10^{-6}$ it accepts them too; $10^{-7}$ on $\bar z_2$ is caught by the self-test.
*The result is not affected.* `symmetrise` returns $(a+\bar b)/2$ and $(b+\bar a)/2$, which are exact conjugates in IEEE arithmetic, and `hopf`, `full`, `cut`, `resize` preserve this. In 375 of the strips that I ran again I also compared all nodes of all cells exactly: all are symmetric and normalised.
*How to fill:* one `need(...)` in `Cell.__init__` (exact comparison of `z[k]` with the conjugate of `z[-k]`, `z[0] == 0`, `z[1] == 1`), or a sentence that these functions belong to the trusted code, with the reason above.

**2 (C). The description of what is computed in double precision is incomplete.**
Places: Section 3.6, "All numbers except the products of matrices are computed in ball arithmetic"; docstring, "(b) for products of matrices … Everything else is ball arithmetic".
Also in double precision are the entries $D_{kj}$, $j\ge2$ (said later in the text), the row sums over $|k|>N$, all column norms, $M$ and $\|Au\|$. For the row sums the stated rule (sums of nonnegative numbers are multiplied by $1+2^{-30}$) is not sufficient, because the program forms *differences*: `high[n_] -= abs(x) * (1 - 2.0**-40)` (order 0, the diagonal entry is taken out) and `(cum[-1] - cum[hi] + cum[lo]) * UP + cum[-1] * 2.0**-40` (order 1). The text does not mention or justify the constant $2^{-40}$.
*The constant is large enough.* A full sum $C$ has $m=2L+1\le413$ terms ($L\le2n$, $n\le103$). So the error of the difference of cumulative sums is at most about $3m\,2^{-53}C<1.5\cdot10^{-13}C$, and $2^{-40}=9.1\cdot10^{-13}$. For order 0 the error is at most $m2^{-53}C<5\cdot10^{-14}C$, and the slack is at least $2^{-40}|x|+2^{-30}(C-|x|)\ge2^{-40}C$. Two sentences in Section 3.6 would close this.

**3 (C). Assumption on the BLAS library.**
Place: before (3.20), "In a sum of $n'=2N$ products that is computed in any order". The bound holds for every order of summation, but not for fast (Strassen-type) matrix multiplication. To my knowledge OpenBLAS does not use such algorithms. In my comparison with exact products the true error was at most 1.3 % of the bound (3.20). The assumption should be stated.

**4 (C). $\sigma_e>0$ is claimed but not listed among the checks.**
Place: Proposition 3.3, "the end points $\frac\pi2$ and $\sigma_e>0$"; Lemma 3.1(a) needs $\omega>0$. In the mode $\omega$ the program does not test $\omega>0$ directly. It follows from the other checks: $\bar a-\Delta_a\ge a_0>0$ in (3.19) and $\bar\tau>0$ give $\sigma_e=\bar a\bar\tau>0$, and $\omega\ge\sigma_e$ on the path. One sentence in (v) or in Section 3.5 is enough.

**5 (C). Corollary 3.4, regularity of the profile.**
Place: "that proof uses only that $y(\cdot)$ is a $C^1$ function of the parameter in $C^1$ and lies in $C^2$, and that its zeros are simple". Step 1 of [S, Proposition 6.1] also uses that $y$ depends *continuously on the parameter in $C^2$*, so that $y'$ is continuous with values in $C^1$. As in [S], this follows from the differential equation in (3.2) and $\tau>0$; the clause should be added.

**6 (C). The recorded output is a log, not a certificate.**
`strips.json` contains only maxima per strip. The $\sigma_i$, the centres and the radii $E$ of the 35031 cells are not stored. So the table can be confirmed only by running the program again, and on other hardware the mesh may differ. Any run that ends with "VERIFIED" (without "part") is a proof. The text should say this. I reran 440 of the 479 strips; all agree with the record in every digit.

**7 (D).** (a) The letter $p$ is both $1+c$ and the sequence $p_j$; $T_4,R_4$ are bounds while $T,R$ are variables. (b) In Lemma 3.1, $1/c$ should be read as $\infty$ for $c=0$, as in Lemma 2.1. (c) In (vi), "For a scalar function" should be "For a real-valued function" (Rolle's theorem); for the vector-valued $h$ one applies it to real parts of functionals. (d) Section 9 still contains the entry "(running)".

**Remark (no defect).** The self-test in the program sees only errors in $H$ and $D_xH$. Wrong interpolation constants, a dropped derivative in (ii), a missing bound for $|k|>N$ or wrong increments in (3.16) are *not* noticed by the program (see the planted changes at the end of Section 3). For these lines the proof rests on reading them. I read them and compared each with my own values.

## 3. What was checked

| Item | Result | How |
|---|---|---|
| (3.1) against `LEVELS`; end points | correct; both programs use the same double-precision numbers, so nothing is lost between Section 3 and Section 4 | by hand, script |
| (3.2), (3.3), $c_{jl}$, $d_{jlm}$, division by $\sqrt s$, $s$ | correct | by hand; sympy with symbolic modes $\lvert k\rvert\le4$, starting from the differential equation; own code against FFT of (3.2) |
| (3.5), (3.6), both modes, $\omega=\alpha\tau$ | correct | by hand; sympy; own matrices against finite differences that are exact for cubic polynomials |
| (3.7) | correct | by hand, sympy |
| Lemma 3.1 (a), (b) | correct, also for $c=0$ and $c=1$ | by hand |
| Lemma 3.2 and [S, 4.2–4.4], for centres that are not affine and for the mode $\alpha$ | correct. Gluing inside a strip works because the two balls on the common edge have the same centre. No gluing between strips is needed: all statements are for one fixed $c$, which lies in one strip; continuity in $c$ is neither claimed nor used | by hand |
| (3.8) | correct | by hand, own interpolation |
| (3.9), (3.10): logic of the criterion | correct | by hand |
| (3.13) | correct; the fixed $z_{\pm1}$ enter the change of $p$, $p^1$ through $O_1$, $O_2$ | by hand |
| (3.14): $\frac1{24\cdot81}$, $1.6312$, $2.69$, $1.64$ | correct | by hand, numerically; $T_4,R_4$ against own fourth differences (24 cells; 3 cells with 250 bits) |
| (ii), (iii), (3.15): all columns, all rows | complete: $\tau,s,2..J$, mirror images, $\lvert j\rvert>J$; rows $\lvert k\rvert\le N$ and $\lvert k\rvert>N$. The even columns need $S\le1$, which is checked | by hand; own matrices with $\lvert j\rvert\le J+2n+6$ |
| (3.16), (3.17) | correct; the changes of $\tau$, $\omega$, $e^{-ij\omega}$, $s$, $z$ are all bounded, for all columns and rows | by hand; an independent mechanical majorant agrees with the program to $10^{-7}$ for every type of column and for $K_T$; sampling in the ball, also with $E$ enlarged 100 and 3000 times: largest quotient 1.0000 (column $\tau$, mode $\omega$, where the bound is exact) |
| (3.18): $\frac29$, $20$, $0.0371$, $33$, $0.0104$ | correct | by hand, numerically |
| Sign conditions (v), (vi), both modes | correct | by hand |
| (vii) first cell, $s=0$ | correct; (3.7) is affine in $c$; $s>0$ for $T>-\frac12$ follows from $\partial_Ts>0$ | by hand; own certificate |
| (3.11), (3.12), (3.19), $1.1$, $0.04$, $\Delta_y$, $\Delta_a$ | correct | by hand, sympy; own zeros at the ends of **all 479 strips**: own margin minus recorded lower bound lies between $2.5\cdot10^{-5}$ and $4.9\cdot10^{-4}$; smallest own margin 0.01675 |
| (3.20) | correct | by hand; against exact products (`acb_mat`) in 8 cells |
| Program: `Jet`, `phase`, `cubic`, `at`, `Columns`, `norms`, `times_A`, `inverse`, `Increments` | agree with the text; index ranges correct; $T^2,R^2\in[0,\frac14]$ correct; no supremum is taken only at sample points (the 16 nodes are justified by interpolation, one angle $\theta_*$ suffices for a lower bound of a maximum) | line by line; entries of $D$, $\partial_TD$, $\partial_RD$ and the sums over $\lvert k\rvert>N$ at sample points of 8 cells lie in the enclosures of the program |
| Program: truncated series in `margin`, `log_quotient` | correct; remainder and its derivative are bounded | by hand |
| python-flint semantics | a comparison is true only for all points; NaN makes it false; `arb.max` keeps NaN; radii are rounded up; midpoints are rounded to the nearest double, as `doubles` needs | tests |
| NaN, infinity, exceptions | cannot be taken for success (16 injections, all rejected) | tests |
| False statements | rejected: (3.12) at $\alpha=2$ for $c\approx1$ and $c\approx0.34$ | runs of the program |
| Cells cover the path | yes: start at $\frac\pi2$, no gaps, identical nodes on common edges, end at $a_0$ | by hand; all cells of 20 strips |
| Strips cover $[0,1]$; table of Section 3.6 | yes; all entries reproduced; `strips.json` and `strips_output.txt` agree | own script |
| Corollary 3.4 | correct (with finding 5) | by hand |

**Own numerics.**

* *Sampling* (`check_cells.py`, own matrices): 130 cells of 20 strips between $c=0$ and $c=1$, both modes, with first and last cells; 13 points $(T,R)$ each, including the corners. Checked: $Y_0$, every column, the far columns, $Z$ at extreme points of the ball, (3.10), the distance to the true zero, $\partial_Tx$. No bound is violated; the largest quotients (own value)/(bound) are 0.64 for $Y_0$, 0.9994 for the columns, 0.97 for $Z$.
* *Own rigorous certificate* (`own_cert.py`, `own_strip.py`). It uses bivariate Taylor polynomials with remainders, ball arithmetic for all matrix products (no BLAS), an own mesh, an own Newton iteration and mechanically derived increments. It proves the statement of Proposition 3.3 independently for the following 14 complete strips, at least one in each part of the table:

  | $c$ from – to | mode | own cells | max $Z$ | max $E$ | (3.12): margin in $x$ at least |
  |---|---|---|---|---|---|
  | 0.0 – 0.0011 | $\omega$ | 184 | 0.860 | 7.4e-04 | 0.0129 |
  | 0.018289 – 0.020121 | $\omega$ | 146 | 0.858 | 7.5e-04 | 0.0169 |
  | 0.09941 – 0.103398 | $\omega$ | 70 | 0.857 | 8.9e-04 | 0.0192 |
  | 0.16691 – 0.171175 | $\omega$ | 51 | 0.857 | 5.7e-04 | 0.0205 |
  | 0.248493 – 0.251911 | $\omega$ | 43 | 0.880 | 4.1e-04 | 0.0220 |
  | 0.28 – 0.2816 | $\omega$ | 44 | 0.887 | 3.6e-04 | 0.0241 |
  | 0.339448 – 0.34 | $\omega$ | 46 | 0.855 | 2.2e-04 | 0.0255 |
  | 0.343636 – 0.344872 | $\alpha$ | 29 | 0.826 | 1.4e-03 | 0.0257 |
  | 0.4 – 0.4019 | $\alpha$ | 23 | 0.818 | 1.6e-03 | 0.0256 |
  | 0.498933 – 0.502214 | $\alpha$ | 19 | 0.853 | 1.7e-03 | 0.0253 |
  | 0.7961 – 0.8 | $\alpha$ | 24 | 0.895 | 2.2e-03 | 0.0189 |
  | 0.8495 – 0.851 | $\alpha$ | 35 | 0.895 | 1.9e-03 | 0.0192 |
  | 0.9 – 0.9008 | $\alpha$ | 56 | 0.896 | 1.6e-03 | 0.0154 |
  | 0.999243 – 1.0 | $\alpha$ | 48 | 0.906 | 1.2e-03 | 0.0096 |

  It also confirms 26 of the author's own cells with the author's nodes, including the last cells at $c\approx0$ ($N=240$) and $c\approx0.02$ ($N=239$).
* *Time integration of the delay equation* (own code, method of steps): for 38 pairs $(c,\alpha)$ the period and the maximum agree with the zeros of $H$ up to $2\cdot10^{-12}$ and $9\cdot10^{-11}$.
* *Rerun of the program:* 440 of 479 strips (8.0 h of 10.3 h CPU time): all strips with $c\ge0.28$, and 49 of 88 with $c\le0.28$. All numbers of cells, tries, $N$, $n$ and all values $Z$, $E$, $\|A\|$, $\varrho$, margins are identical to the record. One strip with 160 bits and one strip with another BLAS kernel also succeed.
* *Changes planted in a copy of the program* (21 changes, 9 cells each).
  * Stopped by the program itself: wrong factors in $H$ or $D_xH$, exchanged parity of the columns, missing $e^{-ij\omega}$ on the diagonal, missing $\alpha\,\partial_\omega H$ in the mode $\alpha$.
  * Accepted by the program, noticed by my sampling: $T$- or $R$-derivative dropped in (ii); derivative only at the centre of the cell; rows $|k|>N$ ignored; (3.15) divided by 4; wrong or missing terms in (3.14); $\varrho/20$.
  * Accepted by the program, not noticed by my sampling because the slack is larger than the effect: $E/3,E/2\to0$ and $\delta\to0$ in (3.16); $T^2\in[0,\frac1{16}]$. The first two are excluded by the separate comparison of the increments, the third by reading.
  * Harmless, because the bounds only become worse: $J=N$ (the program then stops at $Z_0<1$); factor $1/m$ missing in `phase`.

## 4. What was not checked

* Sections 0–2 and 4–9, except where Section 3 uses them; the parts of `solution.md` not named above; `check_tail_family.py` (only its end points were compared).
* 39 of the 479 strips were not rerun, all of them with $c\le0.28$. For them I checked only the recorded numbers and, with my own code, the end condition (3.12).
* My own certificate covers the strips listed above, not all of $[0,1]$.
* The correctness of Arb, python-flint, numpy, OpenBLAS and of the hardware.
* The author's tests and the running times.
