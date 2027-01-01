**Answer: yes, after one formal correction (finding 1, one line of `own_cert.py`).**

Without this correction the line "ALL STRIPS VERIFIED BY THE SECOND PROGRAM" proves Proposition 3.3 for every $c\in[0,1]$ except for the possibility that one selected maximum is too small by a relative amount of $2^{-52}$. This did not happen in any cell that I recomputed, and it is numerically irrelevant, but the output of the run does not exclude it. Apart from this, no error was found that lets a false statement pass in the run as it is being made (without `python -O`, with the files named below, with the present strips.json). Findings 2 to 5 describe situations in which the driver or the strip program would report something that was not checked; none of them occurs in the present run.

# Referee report: does the second program prove Proposition 3.3?

Programs checked (SHA-256, first 16 digits): own.py 92521faca489fdae, own_cert.py 61d833317b9247d3, own_strip.py 250d865bbd779ee4, own_all.py a1d2f59e90d29cb8, strips.json 21760a4cb23f6611. The files in `ext_B_all/` are identical (compared at 03:57, 04:47 and 05:03 UTC). python-flint 0.9.0, FLINT 3.6.0, numpy 2.2.6, Python 3.12.16. My programs and their outputs are in `ext_H/second/`.

"Proved" means: derived by me from the text and the code. "Tested" means: compared with numbers computed by my own code. "Read" means: read and found in order, without a separate derivation or test.

## 1. Findings

**1. `own_cert.py`, line 256 (Z0) — formal gap, needs a repair.** `max(cb + far, key=lambda x: float(x.mid()))` compares the 80-bit numbers after rounding to double precision. If two bounds agree in double precision, the first one is returned, which can be the smaller one (demonstrated with $x$ and $x+2^{-60}$). So Z0 can be too small by a relative amount of $2^{-52}$. In the same selections for $\|A\|$ (line 173) and $K$ (line 311) the results are multiplied by $1+2^{-40}$ and $1+2^{-30}$, for Z0 nothing is added. The factor of $K$ covers the error whenever $MK\ge2^{-22}Z_0$; the program does not test this, and its output does not show it. Can it make a false statement pass? Only if a tie meets a cell whose inequality $Y_0+ZE<E$ holds with a relative margin below $2^{-52}$. In 210 cells that I recomputed (among them the complete strips 129, 130, 238, 478) the smallest margin was 0.005, the smallest quotient $MK/Z_0$ was $1.4\cdot10^{-5}$ (needed: $2.4\cdot10^{-7}$), and no column bound was larger than the chosen Z0. The selection also loses NaN entries that are not the first (`max([2, nan], key=...)` returns 2); I see no way in which a single column could become NaN, and all bounds were finite in these cells. *Repair:* `s.Z0 = cb[0]`, then `for x in cb + far: s.Z0 = s.Z0.max(x)` (`arb.max` is rigorous and keeps NaN; tested, same result), or multiply Z0 by $1+2^{-40}$ and require all entries to be finite. The strips computed with the present line have to be repeated (27 of 479 at 05:00 UTC); nothing that is stored in all_strips.jsonl allows to test $MK\ge2^{-22}Z_0$ afterwards. (The `max` in line 137 is harmless: this term is not needed, because $|e^{-ij\omega}|=1$.)

**2. `own_all.py`, lines 25, 26.** "Every strip exactly once, with the data of strips.json" and "the strips cover $[0,1]$" are `assert` statements. With `python -O` they disappear. Tested with a stub for own_strip: a list with a missing strip, or a last strip that ends at 0.999, then gives the line ALL STRIPS VERIFIED. The present run was not started with `-O` and the variable PYTHONOPTIMIZE is not set (checked in /proc). *Repair:* ordinary `if ...: sys.exit(...)`, and stop if `not __debug__`.

**3. `own_all.py`, line 17.** The mode and $a_0$ are believed as they stand in strips.json. They are never compared with the table (3.1). Tested: a file with $a_0=2$ or with the wrong path parameter for one strip gives ALL STRIPS VERIFIED. For the present file I compared all 479 strips with (3.1): end points, modes and $a_0$ agree exactly (as doubles), every strip lies in one part of the table, and a common end point belongs also to the left part. *Repair:* write the table into own_all.py and compare.

**4. `own_all.py`, lines 18, 24: provenance.** A line that is already in the output file is believed, whatever program wrote it (tested). Every strip is computed in a new process that imports own_cert.py again, so a change of the files during the run would not be noticed. The present run started with an empty file. *Repair:* store the SHA-256 of the three programs in every line and require them to be equal.

**5. `own_strip.py`, line 48.** If the last argument (`start`) is used, the program begins in the middle of the curve, tests neither the Hopf point nor the first part of the path, and still prints "OWN CERTIFICATE ... : VERIFIED" without "(part)" (seen: strip [0, 0.0011], start 0.6012, one cell). own_all.py never uses this argument. *Repair:* print "(part)" if `start is not None`.

**6. `own_strip.py`: the chain of cells is not checked by the program.** That there is no gap in $\sigma$, that neighbouring cells have the same nodes, and that the first cell starts at $\pi/2$ follows only from the flow of control (I read it: it is correct). Errors planted there (skip a failed cell, gap, other nodes on the common edge, start at the double $\pi/2$) are not noticed by the program. *Recommendation:* keep the list of accepted cells and test it at the end with `need`.

**7. Asserts in `own_cert.py` (lines 96, 170).** Symmetry and normalisation of the centres and the exact symmetry of $A$ are `assert`s. With `-O` a centre with $z_{\pm1}=1.00001$ or $z_0=10^{-6}$ is accepted (tested). own_strip.py does not produce such centres. *Repair:* `need`.

**8. Unclear, harmless.** (a) own_strip.py, line 36: `C.finish` without parentheses does nothing; the conditions are tested because the constructor calls `finish()`. (b) own_cert.py uses $J\ge n$ without testing it; for smaller $J$ an IndexError follows (tested). (c) own_all.py looks for strips.json in `../../solution/data_extension/`; the copy in the review material cannot be started in its folder. (d) Nowhere is it written down which bounds the second program evaluates: Section 3.4 is the description of the other program. If the second program is to be cited as a proof, Section 2 of this report (or something similar) should be added to the text.

## 2. Mathematics of `own_cert.py` (proved, by hand, line by line)

Notation of the text. All statements are for every $(T,R)\in Q$, the closed square.

* *Class F (lines 14–51).* An object stands for $\sum_{p,q}T^pR^qc_{pq}+\rho(T,R)$ with $\|\rho(T,R)\|_{\ell^1}\le r$ on $Q$. `mul`: $ab$ has the remainder $\rho_ab+a_{\rm pol}\rho_b$ and the truncated products; the code adds $r_a\|b\|+\|a_{\rm pol}\|r_b$ and $\|a_{pq}\|\|b_{p'q'}\|2^{-(p+q+p'+q')}$ for every product of degree $>\deg$. `add`, `pad`, `scal`, `sel`, `num`: correct. `modes_r` multiplies the remainder by $L$, which bounds $|k|$ on the support. `rng` encloses the real values. `modes` is not used.
* *Centres (52–108).* Doubles are converted exactly. The bicubic coefficients are balls around the exact coefficients of (3.8) with the nodes $\pm\frac12,\pm\frac16$. The coefficients of degree $>\deg$ go into the remainder. Two neighbouring cells get the same Python object as nodes on the common edge, so the two centres, which at $T=\pm\frac12$ depend only on these nodes, are equal. The cutoffs of the nodes may differ; the program pads with zeros and never cuts.
* *Phases (114–131).* $\omega=o_0+\delta$, $|\delta|\le m$. $e^{-ij\omega}=e^{-ijo_0}\sum_{m\le14}(-ij)^m\delta^m/m!+$ tail, tail $\le u^{15}e^u/15!$, $u=|j|m$; the remainders of the powers $\delta^m$ (also all terms of degree $>\deg$) are multiplied by $|j|^m/m!$. `entry`: $r\ge\sum_j{\rm rem}_j\sup|a_j|+r_a$ plus the truncated products; complete.
* *H (145–163).* Expansion of $y_d(1+y)(1-cy)$ in $\varepsilon=\sqrt s$, the parity of the power of $\varepsilon$ is the parity of the index, so the skipped cases in `collect` are zero (also in the remainders). The result is (3.3). $H_0$ is left out in `normA`, as in the text.
* *Derivative along the curve (157–165).* $w=\partial_T\omega=d$ or $d\tau+\alpha\bar v_\tau$, $g_k=e^{-ik\omega}(\bar v_k-ikw z_k)$; HT is the expression in (3.10) at $\bar x$.
* *A, M (166–173).* $A_N$ is exactly symmetric, so the columns $k$ and $-k$ have the same norm and half of them suffice; $M\ge\max(\|A_N\|,1/\tau_m)$.
* *Columns (189–248).* $D_{kj}=\delta_{kj}ij\tau+e^{-ij\omega}S^1_{k-j}+S^2_{k-j}$ with $S^1$ from $(1+y)(1-cy)$, $S^2$ from $y_d(1-c-2cy)$; this is (3.6). Remainder of column $j$: $r_1+r_2+{\rm rem}_j\|S^1\|+jr_\tau$ plus truncated products, times $M$. Degrees 0 and 1 are multiplied by $A$ in ball arithmetic, degrees 2 and 3 are estimated by $M$; rows $|k|>N$ with $1/\tau_m$; the identity is subtracted at the right place for $j\le N$ (row $j$) and for $N<j\le J$ (as $ij(\tau-\tau_m)$). The columns $-j$ follow by symmetry.
* *Columns $|j|>J$ (249–256).* Rows $|k|>N$: $\frac1{\tau_m}(|\tau-\tau_m|+\frac{\|S^1\|+\|S^2\|}{|j|})$; rows $|k|\le N$: only $|k-j|\ge J+1-N$ occurs; both decrease in $|j|$. This is (3.15) for each parity.
* *Changes in the ball (266–313).* The graded majorants are (3.13), (3.16), (3.17). Products of changes are contained, because the difference "value at the increased arguments minus value at the centre" of a polynomial with nonnegative coefficients bounds all mixed terms. The phase of a changed coefficient causes no extra term: $p_j-\bar p_j=e^{-ij\omega}u_j+(e^{-ij\omega}-e^{-ij\bar\omega})\bar z_j$. The change of $\omega=\alpha\tau$ is at most $\sup\alpha\cdot E/16$. In the column $\tau$ in the mode $\alpha$ the terms $E$, $\alpha(E+\delta\sum k^2|\bar z_k|)$ and $\alpha\,$Inc are all there.
* *$\varrho$ and signs (314–320).* (3.10) is used with the supremum of $\|A\,H_T\|$ over $Q$ and $MK_T$. $\omega\tau'(\omega)>\tau$ is $d\tau-\omega\partial_T\tau>0$ for $d<0$; $\tau'(\alpha)<0$ is $\partial_T\tau<0$ for $d>0$; tested for all $\tau\in\bar\tau\pm E/16$, $\partial_T\tau\in\bar v_\tau\pm\varrho/16$ on $Q$.
* *First cell (180–188, 319).* $\bar x(-\frac12,R)-x^*(c)$ is a polynomial in $R$ of degree 3; its norm is bounded by the norms of the coefficients, for all $|R|\le\frac12$, that is, for every $c$ of the strip. $\sigma_0=\pi/2$ is a ball. $\partial_Ts>0$ on the cell gives $s>0$ for $T>-\frac12$.
* *End (321–338).* The 300 pieces cover $|R|\le\frac12$. $\tau\pm E/16$, $s\pm E/8$, odd sum $\pm E/3$, even sum $\pm E/2$; $a_*=\omega/\tau$ or $\alpha$; then (3.12) literally, with $\max y\ge y(\theta_*)$. For balls of $c$ that are not certainly $>0.001$ the series $u-\frac{cu^2}2+\frac{c^2u^3}3(1-\vartheta)$, $0\le\vartheta\le\frac34cu\le0.0008$, is used; the program allows $0.01$. $\sigma_e>0$ follows from $a_*\ge a_0$ and $\tau>0$.
* *Conclusion.* With finding 1 repaired, (3.9) and (3.10) hold on every accepted cell, and Lemma 3.2 gives (i), (ii), (iii); `end` gives (iv).

## 3. Semantics

| Question | How | Result |
|---|---|---|
| float → arb, acb exact | tested, 20000 doubles, also subnormal ones, against fractions | exact |
| `<, >, <=, >=` of balls | tested: overlapping, touching, equal exact numbers, NaN, infinity | True only if certain; a `bool`, so `is True` works; NaN gives False |
| `arb(mid, rad)`, `.upper()`, `.lower()`, decimal strings | tested with fractions | enclosures; `upper`/`lower` are exact numbers on the right side |
| products of acb_poly, acb_mat | tested against exact fractions (230 products) | always contained |
| powers, `0**0`, `abs`, `sqrt` of a ball with negative part | tested | 1, enclosure, NaN (then the conditions fail) |
| rounding errors are really in the balls | tested: cells computed with 40, 34, 30, 26, 24, 20, 16 bits | the bounds grow and stay correct; with too few bits (from 34 down to 20, depending on the cell) the cell is refused |
| 80 against 160 bits, other degrees in $(T,R)$ | tested, 2 cells | the same 14 digits; higher degrees give slightly smaller bounds, lower degrees larger ones |
| NaN, infinity, non-symmetric nodes | tested | refused |
| exceptions | read, tested with the stub | `ArithmeticError` → shorter cell; every other exception, also `SystemExit`, → strip not verified |


## 4. Driver and mesh

* `own_strip.py` (read): `par`, `pa`, `now` change only after a cell was accepted; a failed cell is repeated with 0.6 times the length, and after `step` $\le10^{-6}$ the strip fails. VERIFIED is printed only after `end()` has returned, `end()` raises if (3.12) or $a_*\ge a_0$ is not certain. Mode $\alpha$: the last end point is exactly the double $a_0$.
* Tested on the recorded cells of the complete strips 129 (46 cells), 130 (29), 238 (18), 478 (48) and the beginning of 0 and 128 (26 and 30 cells): first cell at $\pi/2$, no gap (exact comparison), same nodes on the common edges (exact), symmetric nodes, right direction, last end point.
* Strips: contiguous as doubles, from 0.0 to 1.0, 479 strips (tested; also an assertion of the driver).
* `own_all.py` with a stub, 19 situations: exceptions, `False`, `None`, "(part)", no output, `SystemExit`, missing strip, wrong end, duplicate lines, old lines with other data: refused, except for the cases in findings 2, 3, 4.
* State of the complete run at 05:03 UTC: 28 of 479 strips finished, all verified, none failed; end points, mode and $a_0$ in the output agree with strips.json. The answer above concerns what the final line will mean, it does not say that the run will succeed.

## 5. Independent tests

My reference code (`ref.py`) evaluates (3.3) with $c_{jl}$, $d_{jlm}$ as written in the text, derivatives by dual numbers, columns by (3.6). It was tested against a literal double loop over (3.3), against the equation in physical space by FFT, and against difference quotients ($10^{-15}$, $10^{-15}$, $10^{-9}$).

| What | Cells and points | Largest quotient (sample / bound); must be $\le1$ |
|---|---|---|
| $H(\bar x)$, $H_T$ minus the polynomials, against the remainders | 45 cells of the strips with $c\approx0,\,0.019,\,0.27,\,0.3,\,0.339,\,0.34,\,0.6,\,1$, both modes, first, middle and last cells; 4 to 30 points each | 0.52 and 0.39 in double precision; where the remainder is below the rounding error of double precision: 6 cells with 200 bits, 0.26 |
| $\|AH(\bar x)\|$ against $Y_0$; $\|AH_T\|$ | same | 0.89; 0.40 |
| columns $\tau,s,2..J$; $-2,-3,-7$; 7 columns $\lvert j\rvert>J$ | same | 0.999; 0.991; 0.92 |
| change of $D_xH$ and of $H_T$ for 14 points on the sphere $\|x-\bar x\|=E$, against $K$, $K_T$; $\|I-AD_xH(x)\|$ against $Z$ | same | 0.53; 0.43; 0.991 |
| distance of the true zero (own Newton iteration) from $\bar x$ against $Y_0/(1-Z)$; $\|\partial_Tx-\bar v\|$ against $\varrho$; sign conditions | same | 0.46; 0.09; true |
| the same bounds for random coarse centres that solve nothing (so that remainders and increments dominate), degrees 2 to 6 | 452 random cells | remainders 0.99 and 0.97; $\|AH\|$ 0.999; $\|AH_T\|$ 0.46; column $\tau$ 1.000, $s$ 0.998, $2..J$ 0.993, $\lvert j\rvert>J$ 0.81; changes 0.65 ($K$), 0.23 ($K_T$) |
| $K$, $K_T$ of the program against my evaluation of (3.16), (3.17) with 200 bits | 6 cells | equal up to $5\cdot10^{-10}$ (the program is larger) |
| are (3.16), (3.17) complete? one-sided sequences for which all terms have the same argument; one direction ($\tau$, $s$, even, odd mode) at a time | 400 random cases | the majorants are attained: quotient 1.000000 for the columns $\tau$, $s$, $j$ odd, $j$ even and for $H_T$ (0.97 to 0.99 where a change of the phase enters), never larger |
| Hopf point: $\|\bar x(-\frac12,R)-x^*(c)\|$ in exact fractions | 7 first cells, 23 values of $R$ | 0.55; the bound is below $10^{-15}$, $E\ge1.8\cdot10^{-7}$ |
| coefficients of (3.8) in exact fractions | 2 cells | all contained in the balls |
| (3.12), $a_*$: true orbits at $T=\frac12$ | ends of the strips 0, 84, 129, 238, 478, 9 values of $c$ each | true margins 0.0167, 0.0243, 0.0263, 0.0277, 0.0278; bounds of the program 0.0129, 0.0225, 0.0256, 0.0246, 0.0096; the true $a_*$ is $\ge a_0$ in all of them |
| series for $\ell(u)$ | 4000 pairs $(c,u)$ and all 300 pieces of the first strip | contained |

**False statements are refused** (tested): (3.12) with $\eta$ below the true value (0.0016 for $c\approx0.6$, 0.0134 for $c=0$); $a_0$ larger by $10^{-15}$ than the end point; mode $\omega$ for $c=1$, where $\omega$ is constant; nodes that belong to another $\sigma$ or $c$; nodes in the reverse order of $T$ or $R$; an inner cell declared as first cell and conversely; a cell run through backwards.

## 6. Planted errors

43 errors in copies of the program. Six test cells (three in each mode) for own_cert.py, then whole strips or random cells where necessary.

*Noticed by the program itself (the cells or the strip are refused):* sign of the cubic term; $1-c$ replaced by 1; $\partial_sH\,\bar v_s$ forgotten; $w$ without $\alpha\bar v_\tau$; column $\tau$ without $\alpha\partial_\omega H$; cell only half as long in $\sigma$; strip only half as wide in $c$ (5 of 6 cells; the first cell is accepted); wrong $z_2$ at the Hopf point; factor 2 in $-2cy$ missing and factor $q$ in $\partial_s s^q$ missing (3 and 2 of 6 cells refused; the whole strip 238 gets no certificate); flag `first` always false.

*Not noticed by the program, noticed by comparison with independent values* (quotient in brackets): truncated products in `mul` dropped (52); remainders in `mul` dropped (570, random cells only); remainders of the phases dropped (6.9, random cells only); coefficients of high degree of the centre dropped (2.0, random cells only); rows $|k|\le N$ of the far columns (3.9, random cells only); $|\tau-\tau_m|$ in the far columns (1.01, one cell); rows $|k|>N$ of the columns (930) and in $\|Au\|$ (1.9, random cells only); terms of degree 1 halved (1.8); terms of degree $\ge2$ and remainders of the columns (1.1); change of $\omega=\alpha\tau$ (1.4); change of $s$ (1.5); $E/16$ on the diagonal (1.08); $E/6,E/4$ for $E/3,E/2$ (1.6); phase change in $p$ (1.12); $p^1$ without $E$ (1.12); $K_T$ forgotten; supremum only at the centre of the cell (890); $\|A\|$ without weights (9); far columns with a too small range (1.3, random cells only).

*Not noticed by the program, noticed by special tests:* uncertain comparisons accepted (three cells that must be refused are accepted); in `end` $a_0$ not tested, or $\pm E/16$ of $\tau$ forgotten (with an enlarged $E$ an $a_0$ that is too large is accepted); skipped failed cell, gap between cells, other nodes on the common edge, start at the double $\pi/2$ (only by a test of the chain of cells, finding 6).

*Found only by reading:* $Z=Z_0$ (change in the ball forgotten; comparison of $Z$ with $Z_0+MK$ shows it); in `end`: $\pm E/3,\pm E/2$ or $\pm E/8$ forgotten, half of the pieces, sign of $\ell(e^{-pa})$ — the margin lost in the ball arithmetic is larger than the effect in the cells that I used.

So the program protects itself against errors in the equation and its derivatives, but not against a bound that is too small. For the bounds the argument is the line-by-line derivation in Section 2 and the tests in Section 5, not the fact that the run succeeds.

## 7. Not checked

* The complete run: I did not repeat it. I ran the strips 129, 130, 238, 478 completely (all certified) and parts of the strips 0, 13, 84, 100, 128.
* The correctness of FLINT/Arb, python-flint and CPython beyond the tests in Section 3. numpy is used only for quantities that need no proof (nodes, $A$, step lengths) and for copying and padding arrays.
* own.py beyond `pad` and `ks`: the other functions only propose nodes and $A$; an error there can only lead to a refusal.
* The author's program `certify_family.py` and Sections 3.4, 3.6 of the text, except the formulas (3.13), (3.16), (3.17), which I derived again.
* Sections 2 and 4 to 7 of the text. Lemma 3.1 and Corollary 3.4 were only read; the proof of Lemma 3.2 was read line by line, I have no objection.

## 8. Files in `ext_H/second/`

`prog/` unchanged copy of the program; `ref.py` reference code; `capture.py` records the arguments of accepted cells (`cells_*.pkl`, logs `cap*.txt`); `compare.py`, `batch.py` comparison of all bounds (`b1.txt` to `b7.txt`); `hp.py` 200-bit version; `stress.py` random coarse cells; `formula_test.py` completeness of (3.16), (3.17); `hopf_exact.py`, `small_c.py` exact fractions, series, tie in `max`; `endcheck.py`, `endball.py`, `false_end.py` end of the curve; `false_run.py`, `prec_nan.py`, `prec2.py`, `prec3.py` false statements, NaN, precision; `slack.py` margins and ties (`slack1.txt` to `slack3.txt`); `chain.py` chain of cells; `t_semantics.py`, `t_strips.py` python-flint, table (3.1); `drvtest.py` driver with a stub; `mutate.py`, `mutstress.py`, `mutrun.py`, `mutstrip.py`, `mustrefuse.py` planted errors (`mut0.txt`, `mut1.txt`, `ms0.txt`, `ms1.txt`, `mutstrip.txt`). Outputs of the other programs are in `out/`.
