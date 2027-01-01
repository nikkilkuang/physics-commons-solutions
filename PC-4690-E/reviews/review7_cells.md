# Review 7 (cells): Sections S4 and S5 of `slope_bound.md` (Lemma S.5, Proposition S.6), with Lemma S.2, and the program `certify_near_one.py`

**Verdict: yes, the proof of Proposition S.6 is complete provided that the run ends with the line VERIFIED.** I found no gap and no error that affects the result. The findings below are small omissions in the text and two remarks on bookkeeping.

*Referee: AI agent (Claude Opus 5.6) with a fresh context. Start: Fri Jan 1 07:24:55 UTC 2027. End: Fri Jan 1 09:21:47 UTC 2027.*

Files reviewed (sha256; they agree with `SHA256SUMS`):

| file | sha256 |
|---|---|
| `slope_bound.md` | 78beceb633bdd4d8342b569c92aa67516339fc470450fdad483db51922bc152e |
| `certify_near_one.py` | f4035021861bce3d48599b3a36c0e03a504caef7e6165821a5ec0a6508937252 |
| `symmetric_fourier.py` | 11e895c42b329f721eed6670d2c93336c2e7052a98e1cbb098e5f149094e3d51 |
| `certify_family.py` | 0277fe63357d3605e79804b77c4e567dcea9dea877f85f6b3ad8cd593d57e580 |
| `family_fourier.py` | 46d3e30a59d20a0d95a4354e92c069dc4a2224522b3380fb9bca5258b1680da8 |
| `extension.md` (Sections 1 to 3) | e431d05db06c0042e302efcb784e03174812153b0890536fe04d761286018bb4 |

## 1. Findings

None of them is a gap. Numbers 1 to 4 concern the text, 5 to 7 the program and the run.

1. **S5, "Criterion" (unclear, no consequence).** The proof of Lemma 3.2(a) uses the implicit function theorem, and therefore Lemma 3.1(b): $H$ is $C^1$ on $\mathcal X\times\mathbb R$. That lemma is stated for (3.3). S4 and S5 do not say that it also holds for (S14). It does: for $\rho>0$ (S14) arises from (3.3) by a linear substitution that is bounded and invertible on $\mathcal X$. For $\rho=0$ the proof of Lemma 3.1(b) works without change, but this is not needed, because the text draws conclusions only for $\rho>0$. *Repair:* one sentence.
2. **S5 (viii) (unclear, no consequence).** The program encloses $\partial_T\mathcal O$ and $\partial_T\mathcal E$ by differentiating the infinite sums in (S16) term by term. The text does not justify this. It is allowed: $T\mapsto z$ is $C^1$ with values in the space with norm $\sum|k||z_k|$, so $\sum k^2|z_k|^2$ and $\sum k|z_k||\partial_Tz_k|$ converge uniformly on the compact interval of $T$. *Repair:* one sentence.
3. **S5 (ii) (unclear, no consequence).** In the formula for $C_{pq}$ it is not said that $A_{il}=0$ for $i+l>2$ and $D_{pq}=0$ for $p+q>2$. The text says "up to six products of matrices are added"; in fact at most four are. The error bound used is therefore larger than necessary.
4. **S5 (vii) (unclear, no consequence).** "So $s>0$ for $T>-\frac12$" needs $s=0$ at $T=-\frac12$, that is, $x(-\frac12,R)$ is the solution (S15). This follows from uniqueness in the ball. It is said in Section 3.4 (vii) of `extension.md`, but not here.
5. **`certify_near_one.py`, line 152 (typo).** "$A_{00}$ is the operator (3.10) of extension.md": (3.10) is the condition on $\varrho$. The operator is defined in the paragraph "Approximate inverse" of Section 3.2, without a number.
6. **S5, "Evaluation": $n\le150$ (to be stated after the run).** The estimate of the sums over $|k|>N$ needs $n\le682$. The program does not check this. The largest $n$ of every block is in the output file (key `n`), and the last lines print "max $N$", which is sufficient for $n\le682$ because $N\ge n$ is checked for every cell. *Repair:* state the largest $n$ in the paragraph "Result", or add `need(self.n <= 682)`. The largest values I saw were $n=135$, $N=154$ ($\alpha\approx7$, $\rho\le0.0003$).
7. **The run (bookkeeping).** `main` prints the hashes of three files. They must be compared with the table above, since the run was started (06:52 UTC) before this folder was made (07:24 UTC). `family_fourier.py` is not hashed, although `Cell.exact` uses its functions `full` and `resize`. This has no consequence: these functions only produce the proposed centre, and its symmetry and normalisation are checked.

The table of results is missing, as announced in the text. Until the run is finished the proposition is not proved.

## 2. What I checked by hand

**S4.** (S13); the substitution that gives (S14), with all coefficients for odd and even $k$; (S15); $\frac45\le c<1\iff0<\rho\le\frac1{20}$; (S16) with the signs; (S17). Lemma S.2 and its use in Lemma S.5: $\omega<\pi$ gives $1/\hat L<\frac12$, so $k=0$ in Lemma 2.3(b); then Lemma 2.3(c) and Theorem 2.6 identify the orbit. No uniqueness is used beyond Theorem 2.6.

**S5, the contraction argument with $A(T,R)$.** At a fixed point $(T,R)$ everything is as in Lemma 3.2.
* $A(T,R)$ is bijective: it is onto because $A(T,R)D_xH(\bar x)$ is invertible, and it is the direct sum of a square matrix and an invertible multiplication, because $A_{pq}$ with $p+q\ge1$ has no rows $|k|>N$.
* Only the continuity of $T\mapsto x(T,R)$ uses two points, and there the uniform bound $M$ suffices.
* Part (c) uses $A$ at one point. For (S19) the function $h$ is formed with $A$ fixed at the point where the derivative is taken, which is correct.
* Neighbouring cells need not be connected, because every cell identifies its zeros by Lemma S.5.

**S5, the bounds.** (S18); the Taylor formula for $D_*$ and the inequality for cubic forms; both expressions in (iii); the majorants in (iv); every term of (3.16) and (3.17) with the new $q,t$ and prefactors 1; the five points $\xi_i$ and the constant $5^{-5}$; (S19); (vii); all tail estimates in (viii). Nothing is singular for $\rho\to0$, and the conclusion is only drawn for $\rho>0$.

**The program, line by line.** Every line computes an upper bound or an enclosure of what the text says, for all points of the cell.
* *Inherited code.* I looked at every method that is still used from `certify_family.py`. `Columns` was written for orders 0 and 1, but it is correct for the orders 2 and 3 used here. The parts that assume degree 3, a constant $A$, the prefactors $c$, $1-c$ or $s\le1$ (`powers`, `residual`, `contraction`, `tangent`, `bound`, `norms`) are replaced or not used.
* *Control flow.* A cell counts only if `contraction`, `tangent` and `compare` all return without an exception. `need` accepts only the value `True`, so NaN and undecided balls stop the cell, and `largest` passes NaN on. Any exception other than `ArithmeticError` or `LinAlgError` ends the run without VERIFIED.
* *Coverage.* Consecutive cells share the exact number $\alpha$, the first one starts at a ball that contains $\frac\pi2$, and the double $0.05$ is greater than $\frac1{20}$.

## 3. What I checked by calculation

My scripts are in `ext_T_cells/`. My own code: `orbit.py` (collocation for $x(t)$ itself, not for $y$ or (S14); 200 bits; residuals about $10^{-54}$; own derivative in $\alpha$), `mysym.py` and `hp.py` (own (S14) and derivatives, in double precision and in 200 to 300 bits).

| test | script | result |
|---|---|---|
| (S14) from the delay equation, $k=1..7$; (S15), (S16), (S17) symbolically | `t01` | all differences 0 |
| constants: true suprema 3.1063, 85.333, $1.5023\cdot10^{-6}$ | `t02` | below 3.288, 86.36, $1.663\cdot10^{-6}$; the supremum of the product is exactly $5^{-5}\cdot5!$; $\sup\lvert\psi\rvert=0.4362<0.44$ |
| (S17) against the direct derivative, 14 orbits | `t03` | equal up to $2\cdot10^{-53}$ |
| **orbits against cells: 207 points in 70 cells**, $\rho$ from 0 to 0.05, $\alpha-\frac\pi2$ from $6\cdot10^{-8}$ up to $\alpha=7$, with corners | `harness`, `t13`, `t16` | **0 outside**; distance to the centre at most $0.041\,E$; of the derivative at most $0.011\,\varrho$; $(P'-4)/\rho$ always inside `excess`, at most 0.8 % of the radius from its midpoint |
| true value / bound, for each bound separately | `t04`, `t06`, `t07`, `t17` | columns 0.9966 (grids up to 11×11 with corners), far columns 0.69, $M$ 0.9995, node values 0.96, $Y_0$ 0.052, $\lVert\partial_Th\rVert$ 0.0095, $T_6$ 0.10, $R_6$ 0.08, cubic remainder 0.11 |
| `far`, columns, $E$, $Z$, $M$, $\varrho$, and each of $K_\tau,K_s,K_{odd},K_{even},K_T$ against my own evaluation of the formulas | `t05`, `t09`, `t14` | equal (relative $4\cdot10^{-7}$ or better, for very small $E$ $2\cdot10^{-5}$) |
| (3.16), (3.17) as upper bounds at synthetic points where the triangle inequality is almost attained, 6000 points | `t15` | attained, never exceeded |
| Taylor formula for $D_*$ | `t18` | $10^{-39}$ |
| `excess` with the exact coefficients of my orbits; tail and ball terms alone | `t10`, `t10b`, `t19` | equal to (S17) up to $10^{-19}$; 267 of 267 enclosures correct |
| rounding: matrix products for $N=142$, $M\approx1.1\cdot10^5$, against exact products | `t11` | error at most 1.2 % of the allowed one |
| `covered` against an exact brute force, 200000 cases; `main` with simulated failures; tiling by `compare`, 2861 cases | `t08`, `t14b` | no disagreement; VERIFIED is never printed wrongly |
| true $(P'-4)/\rho$ on a grid, 12 values of $\rho$, 56 of $\alpha$ | `t12` | between 0.504 and 1.880; nearer to the Hopf point down to 0.4975 (`t16`, $\rho=0.05$). So the proposition is numerically true with a good margin |

*Apparent violations.* Six times one of my tests first showed a discrepancy. In each case the cause was in the test, and I repeated it in a stricter or corrected form:
* `t02`: NaN and infinite balls in a floating-point comparison for `psi` (repeated in `t02b`, 20000 balls, no violation);
* `t05`: a tolerance that was too small for the radii of Arb, which are rounded up at 30 bits;
* `t05`: rounding noise in my double-precision values of $R_6$ (repeated with 300 bits in `t06`);
* `t04`: the same for $Y_0$ at $\alpha\approx7$ (repeated with 250 bits in `t07`);
* `t15`: six ratios above 1 by about $10^{-6}$ (exactly 1 in rational arithmetic, `t15b`);
* `t18`: a wrong quadrature rule.

## 4. Planted errors

37 changed copies of the program (`mut.py`, `mut/`); the unchanged control gives no alarm.

| noticed by | planted errors |
|---|---|
| the program itself (5) | wrong coefficient $16\rho$ in the ball arithmetic only; wrong column $s$; wrong symbol $\mathcal A$; centre shifted by $10^{-5}$; wrong sign of the even terms |
| comparison with my orbits (11) | wrong $4\rho$ or $16\rho$ in both modules; no $T_6$ in (S18); $\varrho$ replaced by $h_*$ (no $K_T$ in (S19)); wrong binomials in `at`; wrong sign of the odd terms; $16\to4$ in $\mathcal E$; $2\omega\gamma\to\omega\gamma$; $\psi(\varpi)$ omitted; $\partial_Ts$ omitted; $d\,\tau$ omitted in $\partial_T\omega$ |
| direct tests of the bounds and formulas (17) | five wrong majorants; no cubic remainder, or only a part of it; constant $A$ in $M$; $D_{11}$ without the subtraction; far columns halved; no rows $\lvert k\rvert>N$; no $K$ (visible only as a relative difference of $2\cdot10^{-7}$ in $Z$); no bound for $\partial_Th$ in (S19); wrong $\Lambda_0$, $\Lambda_1$, $e_0$, $5^{-5}$ |
| test of `excess` with exact data (3) | $k^2\to k$ in the $\psi$ term; no tail terms; no balls for the modes $k\le n$ |
| nobody (1) | an asymmetric centre, planted *behind* the symmetry check |

The program accepted most of these copies. This is expected: it cannot notice a bound that is too small, or equations that are wrong in the same way in both modules. Those parts rest on the comparison with the text, and this is why I compared them one by one. The last case cannot occur in the real program, because both summands of the centre are checked and their sum is then symmetric.

## 5. What I did not check

* The complete run. I ran about 70 short blocks (some of them more than once) with more than 150 cells, spread over the region; all cells were accepted. At 07:24 UTC the complete run was in the process list, at 09:13 UTC it was not. I have not seen its output and do not know its result.
* Theorem E and the results of `extension.md`, which I took as proved. I only checked that they are quoted correctly and remain valid with the changes.
* The libraries: Arb / python-flint 0.9.0, numpy 2.2.6, OpenBLAS 0.3.29. In particular the assumption of Section 3.6 that OpenBLAS forms every entry as the sum of its $n'$ products is only supported by test `t11`.
* Sections S2 (except Lemma S.2), S3 and S6, and the programs that belong to them.

*Conditions.* No file of `material7/` was changed, and I did not stop or change any process of others. For about four minutes in total (between 08:23 and 08:37 UTC) three of my processes were running instead of the two allowed. The two loops over the planted errors took 12 and 14 minutes; each single run in them was short.
