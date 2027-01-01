**Verdict: yes.** Question: "Is Theorem S proved by this text together with the outputs of its programs (given `extension.md`)?" I found no gap and no error that touches the proof. The findings below concern the README, labels, descriptions, one table of tests and typography; finding 1 must be settled before the release.

sha256 of `slope_bound.md`: `79629c6c5ce23247f5b82a5b9160b5e707937e1a27d28e7f6c873a46e08e9f05`

Start: Fri Jan 1 09:45:51 UTC 2027. End: Fri Jan 1 10:58:57 UTC 2027.

Referee: AI agent (Claude Opus 5.6) with a fresh context. Material: `reviews/material8/` (`MATERIAL_SHA256SUMS`: all OK). My programs and their outputs: `reviews/ext_V/`.

Other files reviewed (sha256, first 16 digits): `extension.md` fe1fe605a7e8f1ee, `README.md` 84b5a54d994e0846, `certify_slope.py` bfaa1da96040109f, `check_slope_tail.py` 90568fcb1b1c4f9c, `certify_near_one.py` 71124367c8d93dc7, `symmetric_fourier.py` 11e895c42b329f72, `check_near_one_tail.py` 116d298a581a74f0, `slope_blocks.jsonl` 7b1acfbbda367776, `near_blocks.jsonl` b524333b14f8181e.

"Yes" means: the steps by hand are correct as I derived them; the programs compute what the text says, in the safe direction; the outputs in `data_slope/` are complete and say VERIFIED; and the parts that I ran again reproduce them. It presupposes Theorem E and the lemmas of `extension.md`, and that Arb/python-flint and double-precision arithmetic work as specified.

## 1. Findings

**1. `README.md`, first paragraph (sentence "To the question whether ... all referees of the proofs answered 'yes' ... Their findings are worked in ..."). ERROR WITHOUT CONSEQUENCE for the proof, but to be corrected before the release.**
Reason: the sentence names `reviews/review8_supplement.md`, that is, this report, and states its verdict and the treatment of its findings. The README was frozen before this report existed, so the statement had no basis when it was written. It is also not complete for the earlier reports: nos. 7 and 8 of `review6_slope_moderate.md` were not worked in (finding 7 below), and the wrong factor in the function `large` of `check_near_one_tail.py` (`review7_tail.md`, no. 2, a program of the proof) is not in the list of the kinds of findings.
Repair: rewrite the sentence after this review, from the reports as they are. Say what was done with the findings below, and name the corrected line of `large`.

**2. `README.md`, "Reading order", *Supplement*: "Its two halves are independent of each other". UNCLEAR.**
Reason: not literally true. Lemma S.5 uses Lemma S.2 (Section S2); Section S6.1 uses the remark after Proposition S.3 that $a_*=a_0(c)$ for $c>0.34$ (Section S3); Lemma S.12(i) uses the function `numbers` of `check_slope_tail.py` (the program of Section S3). A reader who checks only S4 to S6 would miss these three places.
Repair: "independent of each other, except that S4 to S6 use Lemma S.2, the remark after Proposition S.3 and the function `numbers` of `check_slope_tail.py`".

**3. `slope_bound.md`, S7, row `recompute_near.py`: "second implementation of all numbers of Section S5 in 7 cells ... no contradiction". ERROR WITHOUT CONSEQUENCE (only a test).**
Reason: in `data_slope/tests/recompute_near.txt` the row `R6` is `nan` in all 7 cells and the row `T6` in 2 of them. The script prints `nan` if its own value is below 30 times its rounding error, so $R_6$ was never compared and $T_6$ only in 5 cells. Near $\alpha=7$ these two numbers are not negligible in $Y_0$ (S18).
I closed the hole for 8 cells with a calculation of my own in 400 bits (`sixth.py`; $H$ derived from the delay equation, Cauchy integrals, 9 points per cell): the bounds of the program are larger than the values by factors of at least 13 ($\alpha\approx1.6$) and up to $10^6$ ($\alpha\approx7$).
Repair: "all numbers of Section S5 (except $R_6$, and $T_6$ in two cells, which are below the rounding errors of the test)", or use more digits in the test.

**4. `slope_bound.md`, S1: it is not said there that the proof is computer-assisted. UNCLEAR.**
Reason: S2, S5, Lemma S.4 and Lemma S.12 carry the label "(computer-assisted)", and S7 is headed "Tests (not steps of the proof)", so the information is in the text. But Theorem S and Propositions S.3 and S.7, which need Lemmas S.4 and S.12, have no label, and in the table of the four parts the rows S3 and S6 look like proofs by hand. `extension.md` has an explicit statement ("What the proof uses") in its Section 1.
Repair: one sentence after the table, for example: "All four parts use a program: the cells of S2 and S5, and the scalar inequalities of Lemmas S.4 and S.12; everything else is proved in the text. The calculations of Section S7 and the sentence 'Numerically ...' in S4 are not used in the proof."

**5. `slope_bound.md`, S6.7, $a\ge40$, item 7. UNCLEAR, no consequence.**
Reason: the list bounds $|F|$ by (S43) and inserts this bound where Lemma S.11 and $\mathcal M_i$ have $\bar F$ of (S42). $\bar F$ itself is not bounded by the right-hand side of (S43) in every point: for large $m^+$, $g_1=8e^{-2m^+}$ is slightly larger than $2\operatorname{sech}^2m^+$. The step is allowed, because $\bar F$ occurs in the proofs of Lemma S.11 and of the bound for $\partial N_e$ only as a bound for $|F|$.
Repair: add "(here the right-hand side of (S43) takes the place of $\bar F$; the proofs use only $|F|\le\bar F$)".

**6. `slope_bound.md`, S8, and `data_slope/slope_output.txt`. UNCLEAR (bookkeeping), no consequence.**
Reason: `near_output.txt` begins with the check sums of the programs that were used. `slope_output.txt` has no such lines, so the files do not show which copies of `certify_slope.py` and `certify_family.py` the run of Proposition S.1 loaded; the text only says it. My evidence that it is true: 48 randomly chosen blocks from all 11 regions, calculated again with the final programs, agree with the records in all digits of all numbers (except the running time).
Repair: say in S8 that the output of the first run has no check sums, and that recalculated blocks agree in all digits.

**7. `certify_slope.py`, lines that print `P' - 4 >= %.4f` and `low %.4f`, and `slope_output.txt`. ERROR WITHOUT CONSEQUENCE (no. 7 of `review6_slope_moderate.md`, not repaired in the program).**
Reason: `%.4f` rounds to nearest. The log states "P' - 4 >= 0.1285" and ">= 0.0024", verified were 0.12849... and 0.0023877. The table in the text is right (0.12, 0.0023). No. 8 of the same report (no test in `alpha()` that the ball for $\tau$ is positive) is not worked in either; it has no consequence, because $\bar\tau-\frac E{16}>0$ is checked on the whole cell before.
Repair: a remark in S8 ("the summary lines of the log are rounded to nearest; the exact bounds are in `slope_blocks.jsonl`"), or `math.floor` as in `check_slope_tail.py`.

**8. `slope_bound.md`, title; `README.md`, heading of method 4 and row `solution/slope_bound.md` of the table of files. TYPO.**
Reason: "$d\mu/d\alpha>4k+1$ for $0\le c<1$" lacks "$k\ge1$". For $k=0$ we have $d\mu/d\alpha=1=4k+1$ for all $c$. The same holds for "equality occurs only for $c=1$" in the first bullet after Theorem S. The theorem itself is stated correctly.
Repair: add "$k\ge1$".

**9. `slope_bound.md`, (S35) in Lemma S.9. TYPO.** The displayed formula ends with a full stop, and the sentence continues after it ("for $0\le\sigma\le b$ and for $0\le v\le h-b$."). Repair: delete the full stop in the display.

## 2. Step 1: the whole

I read S1 to S6 completely and derived every numbered formula and every step again by hand before I opened the four earlier reports; Sections S4, S5, S6.1, S6.2, S6.6, Lemmas S.8 to S.11 and the sum (S12) I derived twice.

**The ranges fit together; there is no uncovered value of $(c,\alpha)$.**

| joint | result |
|---|---|
| $c=\frac45$ | in both halves. The double 0.8 is $>\frac45$; $\rho(\frac45)=\frac1{20}\le$ double 0.05; $T(\frac45)=\frac19\le$ `TOP_T` (compared exactly) |
| $\alpha=7$ | in the closed ranges of S5 and S6 |
| $\alpha=a_1(c)$ | in both ranges; the programs of S2 and S3 use the same doubles, equal to table (S1) (compared as literals) |
| end points of the $c$-intervals (0.06, 0.2, 0.28, 0.32, 0.34, 0.36, 0.5, 0.6, 0.7, 0.75) | "left part" is used consistently, also at 0.28, where (3.1) jumps |
| $c\le0.34$ | $(\frac\pi2,a_*]$ by S2(a), $[a_0(c),a_1(c)]$ by (c), (d), $\alpha\ge\max(a_1,a_*)$ by S.3; enough because $a_*\ge a_0(c)$ |
| $c>0.34$ | cells from $\frac\pi2$ to $a_1(c)$; $a_*=a_0(c)\le a_1(c)$. Checked in `strips.json`: in all 349 strips of the mode $\alpha$ the last number of `path` is $a_0(c)$ |
| $\alpha\to\frac\pi2$ | the first cells begin at a ball that contains $\frac\pi2$; (vii) gives $s=0$ there and $s>0$ after it |
| $\rho$ | $(0,\frac1{20}]$ is covered; $\rho=0$ is included in the cells, which does no harm |
| $T$ | $(0,\frac19]$ is covered; the boxes with $T=0$ use only the quantities divided by $T$ |

**No circularity.** Theorem E does not use Theorem S. In S3, $P'>0$ comes from Theorem E and $P'\le4$ is the assumption that is refuted; Steps 1 to 4 of Section 5.2, which are quoted, do not use $\Pi_1$. In S6, $\delta>0$ and (S47) are derived before and without $\chi>0$; the assumption $\chi>0$ enters only from (S38) on, and $\chi\le0<\delta$ is the trivial case.

**Quotations.** I read `extension.md` completely and compared every quoted statement with its use: (3.1) to (3.20), Lemmas 1.1, 2.3, 3.1, 3.2, Theorem 2.6, Proposition 3.3, Corollary 3.4, Sections 4.2 to 4.5 with the paragraph "Rounding", (5.1) to (5.23), Lemma 5.2, Propositions 6.1, Section 7 Steps 2 and 3. They say what they are used for, and the ranges are right ($a_1$ in place of $a_0$ in S3, $a_0=7$ for $c\in[\frac45,1]$ in Lemma S.12(i); the program checks the marked inequalities for these values).

**Statement.** Theorem S is precise and it is what is proved, apart from finding 8. The remark on $\alpha f'(0)$, $\mu f'(0)$ for general $f\in\mathcal S$ is right.

## 3. Step 2: the changes

**Findings of the four reports**

| report | state in the final version |
|---|---|
| `review7_tail.md` | 1 to 6 repaired, all correctly (see below) |
| `review7_cells.md` | 1 to 7 repaired, correctly. The check sums in `near_output.txt` belong to `run_programs/certify_near_one.py`, `certify_family.py`, `symmetric_fourier.py` |
| `review6_slope_moderate.md` | 1 to 6, 9, 11 repaired, correctly; 10 concerned a remark that was removed; 7 and 8 are open in the program (finding 7) |
| `review6_slope_large.md` | 1, 3, 4 repaired, correctly; 2 settled by the finished run; 5 to 8 concerned remarks that were removed |

**`diff old/slope_bound.md solution/slope_bound.md`.** I checked all changed passages. They are: the two tables of results with the remarks after them; $n\le134$ and $n\le133$; Lemma 3.1(b) for (S14); $A_{il}=D_{il}=0$ for $i+l>2$ and "at most four products" (I counted them); uniqueness at $T=-\frac12$; term-by-term differentiation in (viii); "rounded up" in S6.3; $y_->0$ in Lemma S.8(e); Lemma S.9; $\varphi_0$ and "nonincreasing"; $1.3784\cdot10^{-4}$ (the JSON value is $1.3783998\cdot10^{-4}$); the paragraph on upper bounds in S6.7; 0.473; "$4K_+\le h$"; S7; S8. All are correct except for findings 3 and 6.

**Lemma S.9.**
* The case $D(0)\ge0$ is treated correctly. From $D(0)\int_Ik=-Th+2T\int_Ik\sigma+2\int_Ik\int kD$ and $2K_+\le h$ one gets $0\le D(0)\le T\tau_*\mathfrak D/(2(1-\varepsilon_\kappa))$. The two formulas for $D(\sigma)$, $D(-v)$ then give the stated bounds, with the same $\mathfrak f$.
* $4K(-v)\le4K_+\le h\le d_0\le\mathfrak D_0$ is right, because $[h-b-v,h-b]\subset I^+\cap\{\sigma>0\}$.
* So $\mathfrak D\le\mathfrak D_0/(1-\mathfrak f)$ holds without any assumption on the unknown $\mathfrak D$ (finite, since $T>0$ is fixed). The last condition contains only this known number and gives $D(0)<0$. The argument is no longer circular.
* The program checks exactly the three conditions, with $\mathfrak D_0/(1-\mathfrak f)$ in place of $\mathfrak D$: `factor < 0.5` and `4 * K_p <= h and h - 2 * K_p - tau * Dmax / 2 > 0`.
* For $a\ge40$ the conditions follow from the list: $K_+\le1.35$, $h\ge79$, $b^3\tau_*<10^{-10}$.

**Paragraph on upper bounds in S6.7.** The claim of monotonicity is true for (S35) to (S49); the one exception (second entry of the maximum if $G<1$) is named and harmless. The bound for $\tau_*$ with $(j_++\varepsilon_j)\sup\hat g$ is what the program uses, and it is valid.

**Programs.** Comparison of the syntax trees without docstrings: `certify_near_one.py` has no change against `old/`; `check_near_one_tail.py` has exactly four (minimum in `phi0`; `4 * K_p <= h`; the arithmetic of item 4; the output format). All four are right.

## 4. Step 3: numbers against files

* **Check sums:** `MATERIAL_SHA256SUMS` and `data_slope/SHA256SUMS` (from `solution/`): all OK. Both logs, `slope_tail.txt` and `near_tail.txt` end with VERIFIED.
* **Own script with exact fractions (`blocks.py`, `tails_cover.py`):** all 2304 + 154 records have `ok`; every region is covered, no overlap, the sum of the areas is exact; the paths are increasing (decreasing in the mode $\omega$) chains with the right ends and the right number of cells (67447 and 1913). The 960 boxes cover $[0,\texttt{TOP\_T}]\times[7,40]$, the 798 intervals cover each of the ten windows, without gaps.
* **Tables:** every entry of the tables in S2, S3.1 and S5 agrees with the files and is rounded in the safe direction. Also right: "2150 of the 2192", "146 of the 154", $n\le134$, $n\le133$, $3(4n+1)u<2^{-40}$ for $n\le682$ (it fails for 683), 960 boxes, left-hand side of (S49) at most 0.4702, right-hand side at least 0.98311, $\Lambda_0,\Lambda_1,e_0$ (program 3.28796, 86.3577, $1.66211\cdot10^{-6}$; true 3.1063, 85.33, $1.5023\cdot10^{-6}$), 64 h and 16 h (63.5 and 16.4), "here at 3.339".
* **S7 against `data_slope/tests/`:** all numbers agree, including the two errors that were not noticed; exception: finding 3. I ran `recompute_slope.py` and `compare_slope.py` again: same output.
* **`run_programs/`:** syntax trees without docstrings: `certify_slope.py` differs from the final file in exactly three places, the error texts; `certify_near_one.py` in none.
* **Complete runs:** `check_slope_tail.py 1000 4` (798 intervals) and `check_near_one_tail.py 4` (960 boxes): VERIFIED; all result lines and both JSON files are identical to those in `data_slope/`.
* **Blocks of the two certificates, calculated again with the final programs:**
  * S2: 36 blocks drawn at random in all 11 regions (826 cells; in the regions 2 to 11 only from the blocks with a recorded time of at most 90 s, which are 56 % of all blocks), and 12 drawn at random from the 1024 blocks with more than 90 s (442 cells): all numbers of the records identical in all digits. 9 chosen blocks (one of them is also in the sample), among them the first blocks at $c=0.06$, $0.28$, $0.34$, the last ones at $c=0.28$, $0.32$, $0.36$, $0.5$, $0.8$, and the block with the smallest bound ($3.3\cdot10^{-5}$): same end point, cells, tries, and the same values of $Z,E,M,N,n$ and the lower bound in the printed digits.
  * S5: 13 blocks drawn at random from the 33 with a recorded time of at most 170 s (111 cells), 6 drawn at random from the other 121 (74 cells; one covers $\alpha$ from 5.80 to 6.84), and the block with the smallest bound ($\rho\in[0.006875,0.0075]$, $\alpha$ from 6.25 to 7, 20 cells, $1.0766\cdot10^{-4}$): all numbers of the records identical in all digits. 4 chosen blocks (one of them is also in the sample), among them $\rho\in[0,0.0003125]$ up to $\alpha=7$: same values in the printed digits. One more run from another starting point, $\rho\in[0.006875,0.0075]$ from $\alpha=6.8$, which has no record: verified.
  * The samples are therefore not uniform: blocks with a long running time, which are the difficult ones, are represented less than in proportion. 9 further blocks of the first samples were drawn but not started, because my time limit was over.

## 5. Step 4: to the outside

* **README:** the statements on the supplement are correct and not exaggerated, apart from findings 1, 2 and 8. "Best constant for the class" is right (equality for $c=1$).
* **`extension.md`, Sections 1.2 and 8:** correct. In particular: nothing there depends on the supplement; the text itself proves only $P'>0$ for $0<c<1$; the numerical remark ($P'-4>\frac12(1-c)^2$) is marked as an illustration.
* **Novelty note, Section 4:** consistent with the README and careful ("we count ... as new for $0<c<1$"; $c=0$ and $c=1$ are described as known). The search behind it is small (three queries for the supplement); the note says so. `solution.md` states $d\mu/d\alpha\ge4k+1$ as quoted.
* **By hand / by computer / only tested:** it can be seen from the labels and the title of S7, but S1 should say it in one sentence (finding 4).

## 6. Tests of my own (floating point, not a proof)

* **Theorem S as a whole** (`orbits_all.py`; own integrator of (S21), nothing from the programs of the proof): 500 random points in 500 blocks of S2, one point in each of the 154 blocks of S5, and 360 points with $\alpha\ge a_1(c)$ or $\alpha\ge7$, many of them at the joints. Everywhere $P'>4$, and $P'-4$ was above the lower bound of the block (smallest distance 0.0012 in S2; 0.092 for $(P'-4)/\rho$ in S5). $(P'-4)c/(1-c)^2$ was at least 0.68 for $\alpha\ge a_1$. Points with $c<0.03$ were not tested (the blocks of S2 begin at $c=0.06$ anyway).
* **S3, every intermediate claim** (`s3test.py`): 111 points, 23 values of $c$ from 0.03 to 0.8, $a=a_1$, $a_1+0.6$, $a_1+2.5$. With $\xi$ from difference quotients of my orbits, the recorded constants of `slope_tail.json`, and the true $P'$ wherever the text inserts the assumed bound 4, all claims are true: the facts of S3.1, (5.10) to (5.12), (5.16), the second bound of (5.17), $\gamma_2$, $\gamma_3\hat F$, $F_3$, (S6), (S9), (S10), (S11), the bounds for the parts of the integral, and $P'(1-F(-a))\ge F(a)B$. (S4) holds up to $2\cdot10^{-9}$.
* **S4, the identity** (`s17.py`): at 5 orbits the two sides of (S16) agree to 10 digits, and (S17) gives $(P'-4)/\rho$ up to $4\cdot10^{-7}$.
* **S6, own implementation of (S27) to (S49)** (`check6.py`, `boxes6.py`): at 5 computed orbits (S22), (S24) and all bounds of Lemmas S.8 to S.11 and Section S6.6 are true; at 14 points the program's 20 upper bounds are never smaller than mine and its right-hand side of (S49) is never larger.
* **S6.7, the list for $a\ge40$** (`large6.py`, `items237.py`): all eight items are true at the points that I tried: items 1, 4, 5, 6, 8 and most of 3 and 7 for 48 triples $(T,a,h)$, the pairs of item 2 and the tails of item 3 for 405, $|F|$ and $\zeta_e(0)$ in item 7 for 36.
* **(3.18):** the constants 33, 0.0104, 0.0371, which `certify_slope.py` uses again, are right (my values: 32.623, 0.01029, $\frac1{27}$).

## 7. What I did not check

* The proof of Theorem E and of the lemmas of `extension.md` (taken as proved); `solution.md` beyond the quoted statement.
* Arb/python-flint, numpy, OpenBLAS and the processor.
* The two long runs as a whole: I repeated 79 of the 2458 blocks (56 of S2, 23 of S5; 1696 of the 69360 cells). For the others I rely on the records, which the programs wrote.
* The derivation of the error bounds for matrix products in `certify_family.py` ((3.20) and the remarks in Section 3.6), beyond the constants that S5 changes.
* The planted-error scripts and `sample_*.py`, `recompute_near*.py`, `compare_near_tail.py`: I compared their outputs with the table, and read parts of them, but did not run them.
* My own orbits do not reach $c<0.03$ and, in the range of S5, $\rho<2\cdot10^{-4}$.
* All statements about the literature, and the files that the README mentions but that I was not given or not allowed to read (`plan.md`, `log.md`, `status.json`, `prior/`).

## 8. Deviations from my instructions

For short times (seconds, a few times up to a minute) a single-process script of mine ran while four other processes of mine were running, so there were five. All files were written into `reviews/ext_V/` and this report; nothing else was changed.
