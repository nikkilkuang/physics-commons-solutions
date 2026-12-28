# Review of the changed passages, stage C, round 2

Reviewed: the snapshot `/workspace/scratch/stage_C/solution/` and the diff `/workspace/scratch/stage_C/changes.diff`, items 1–8 of the brief only.
Reviewer: an agent (language model) with a fresh context, not a human. I did not read any other review, log or plan.
My scripts: `/workspace/scratch/review_changes_C/own/`. Line numbers are given for the part file and, in brackets, for `solution.md`.

## 1. Verdict

**PASSED AFTER MINOR FIXES.**

I tried to break the changed passages and found no error that touches the Main Theorem. The new proof of (S5) in §5.8 is complete and not circular, the code proves (i)–(iv), and a second proof that I wrote with a different method gives the same result. The most serious finding is a gap in wording: the Setting defines $t_*$ as the *first* bad parameter in $(0,1)$, but §5.8 proves this only on the last interval of length $0.57/4096$. One sentence repairs it. The other findings are a printed enclosure that is slightly too narrow, an outdated log file, one number that the script does not print, some unclear sentences and cosmetic points.

## 2. What was checked, and how

Methods: **[D]** re-derivation by hand. **[A]** exact computer algebra. **[B]** ball arithmetic with my own code. **[N]** numerics with my own code (30–60 digits unless stated). **[R]** reading and comparison. The metric was typed by me from hep-th/0612005.

### Item 1. The contact (§5.8)

**(a) Logic [D].** I followed every step. Result: complete.

* On $\mathcal B_0$: strict convexity from (iii) and the critical point with value 0 from (i) give $\mathsf P>0$ away from the contact. On $D\setminus\mathcal B_0$: (ii). Outside $D$: (iv). For $t<t'$ on $D$: (iii).
* The step from $\mathsf P$ to $P$ is right. The factor is positive, and $\mathsf P,\partial_x\mathsf P,\partial_j\mathsf P$ vanish at the contact. So Hessian and $t$-derivative are only multiplied by the factor.
* The identification $t'=t_*$ is right. It uses only the enclosure of $t_*$ in (S5).
* Circularity: (C1) is *stated* with $t_*$, but the *program* never uses $t_*$. It certifies the explicit interval $[0.945850540797048463205-\frac{0.57}{4096},\ 0.9458505407970484632075]$. By (i) this contains $T_0$. So there is no circle. The text does not say this (finding 6).

**(b) Code [R, B, N].** I read `evalF`, `tder`, `krawczyk`, `newton`, `unique_on_D`, `decreasing_on_D`, `Seed`, `ranges`, `Exterior`, `run_exterior.py` and the stage "contact" line by line. Here $D=[-0.34283,-0.18971]\times[0.59702,0.67293]$.

| Statement | Set in the text | Set in the code |
|---|---|---|
| (i) | radii $10^{-4},10^{-4},10^{-5}$ | the same box; the Krawczyk image lies strictly inside |
| (ii) | $(D\setminus\mathcal B_0)\times[\underline t,t']$ | $[-0.343,-0.189]\times[0.596,0.674]$ without the boxes that lie strictly inside $\mathcal B_0$; $t$ from $\underline t$ to $t'+10^{-25}$ |
| (iii), first part | $D\times T_0$ | the same larger rectangle, 144 boxes; $T_0$ enlarged by $10^{-25}$ at both ends, 2 overlapping pieces |
| (iii), second part | $\mathcal B_0\times\mathcal T$ | the same |
| (iv) | outside $D$, $t\in T_0$ | $[-1,1]\times[0,1]$ without the boxes that lie strictly inside $\{s_D<0.999999\}$; 16 overlapping pieces of the interval above |

* So the code proves (i)–(iv) on sets that contain the stated ones. There are no gaps between boxes or parameter pieces.
* Every comparison is a certain comparison of Arb balls. A `nan` counts as false. `fold` stops if an enclosure is not finite.
* Tests: 1080 containment tests of `evalF`/`tder` and 1644 tests of `Exterior`. No violation. In 3 boxes the enclosure was `nan`; the program rejects and divides such boxes.
* $\mathsf P$ agrees with $P$ from my own metric (relative $6\cdot10^{-59}$). My own Newton iteration, from the raw metric, gives the same contact to 40 digits.

**Independent proof of (S5) [B].** I used the separated form (6.2), $P=\text{positive}\cdot[\widetilde U(x)+\widetilde V(y)]$. This needs only one-dimensional interval arithmetic. The contact itself is taken from (i).

* On $T_0$: positivity, uniqueness of the zero, convexity and $\partial_t<0$ confirmed. Time 0.1 s (`t1_S5_1d.py`).
* For $0.00999\le t\le t'-\frac{0.57}{4096}$: $P_t>0$ at all free points. 131 parameter pieces, 8882 intervals, about 1 s (`t1_S5_all_t.py`).
* For $0<t\le0.011$: $P_t>0$ at all free points, because $\widetilde U+\widetilde V>0.894$. About 1 s (`t1_S5_small_t.py`).
* For $t'<t<1$: $P_t<0$ at the fixed free point $(x',y')$ (`t1_S5_large_t.py`).

So the *whole* statement (S5) is true for $0<t<1$. See finding 1.

**(c) Uses of (S5) [R].** All uses in Parts 1–5 that the Main Theorem needs lie in $T_0$. For large $N$ this is achieved by the new choice $t_0\in[t_*-\frac{0.57}{4096},t_*)$. Outside $T_0$ remain: the word "first" in the Setting, the general range $0<t<t_*$ in the statements of Theorems 1.3, 1.6, 1.7 and Proposition 1.5, and Proposition 1.4 (finding 1).

### Item 2. `_dec` in `arb/arbring.py`

[R, N] 240 024 random and special values were compared with exact rational arithmetic. No wrong direction, and the result is always the tightest $d$-digit bound. The old version was wrong: the default precision of 28 digits removed the outward push. The new version is right.

### Item 3. Part 4

[D] All correct: the paragraph "The fields $T$ and $Z$", the definitions of $M_{ext}$ and of the horizons, the proof of Corollary 4.8. The renaming $\mu\to\varpi$ in Lemma 4.2 is complete; no old $\mu$ is left there. One optional half-sentence: finding 15.

### Item 4. Part 1 and the credit to [AKW]

[D, R] The interval $I$ and the number $t_0$ are chosen consistently. There is no circle, because $t_0$ depends only on the family near $t_*$ and not on the choice of coordinates at the end. Lemma 1.7a is a full proof of $\omega_1^2+\omega_2^2=2a^2$; I followed it. The credit in §1.1, §3.2 and Section G was compared with `PaperV1.tex` (abstract, lines 72, 84–93, 355–370, 513–517, 804). It is fair and exact. One earlier source is missing (finding 9).

### Item 5. Table of symbols

[R] Every entry and every place in the table is right. Several double meanings are missing (finding 7).

### Item 6. Part 6

* [R] All quotations from arXiv:0812.0235 are exact. The statements about the paper are right, also the "Critical Case" and the sentence from its introduction.
* [A] The decompositions of $A$, $L$, the determinant identity, (6.2) and (6.3) hold as polynomial identities. The prefactor in (6.2) agrees with my own metric at 30 random points ($3\cdot10^{-45}$).
* [N] All numbers in 6.3(b), (6.4), (6.5) and in the example of 6.3(d) confirmed. The number of turning points in 6.3(b) is confirmed without a grid: the numerator of the derivative of $V_0/|G|$ has degree 6, and its only real root between $y_h$ and $-1$ is $y_*$.
* [N] **6.3(d), direct integration.** I integrated Hamilton's equations of the raw metric in double precision (relative tolerance $10^{-12}$). The separated equations were used for the initial data only. Affine length 3000, hundreds of oscillations in $x$ and in $y$, drift of $H$ below $10^{-11}$ (`t6_geodesic.py`, `.out`):

| $t$ | range of $x$ | range of $y$ | $y_h$ |
|---|---|---|---|
| 0.90 | $[-0.378274,-0.131688]$ | $[-3.281901,-2.598815]$ | $-3.738031$ |
| 0.86 | $[-0.344375,-0.161265]$ | $[-3.189947,-2.897597]$ | $-3.744307$ |
| 0.9457155 | $[-0.405343,-0.111167]$ | $[-3.210022,-2.472640]$ | $-3.733729$ |

  All three are trapped. For $t=0.90$ I also ran length 30 000 with the same ranges. A control geodesic with the same constants, started at $y=-3.70$ behind the barrier, falls into the hole.
* [N] **Onset.** My own refined search (double precision) gives $t=0.8431$ on the curve (excess $3.64\cdot10^{-3}$, $0.958$ times the co-rotating ratio) and $t=0.8232$ for $u=0.03$ ($4.74\cdot10^{-3}$, $0.945$ times). A wide scan of 800 ratios of both signs at $t=0.02,\dots,0.84$ on the curve finds nothing earlier. The text has a small mismatch (finding 4).

### Item 7. Front matter

[R, D, N] Section C, harmonic $j=0$: agrees with Lemmas 2.3–2.5 and the end of the proof of Theorem 2.1, but one step is left out (finding 14). Section G: the quotation from arXiv:1001.4527 is exact; the other summaries agree with the stored abstracts; the search description agrees with the stored queries. Section F: 1313 lines of code; $\kappa k_{PS}=0.01418$. Not exact: the definition of $t_*$ and one sentence in Section D (finding 1), and the description of the computer-assisted steps (finding 5).

### Item 8. Verification scripts

* **Clean copy.** No `*.pkl`, no `logs/`, no `arb/out/`. One full run of `run_all.py`: 22 of 22 passed, 98 s, exit code 0. It creates `logs/` and the three `*.pkl` files.
* **New assertions [R].** They test the quoted statements: (S1) divisibility, zeros on the axes and determinant; (S3) constants, ratio, null vector and closed form of $\kappa$; (S4) leading limits and the orders of $G_{0\phi},G_{0\psi}$; (2.9) equal to the formula in the text; Part 6.
* **The statements themselves [N].** (S1), (S3), (S4) agree with my own metric. (2.9) agrees with my own computation from the formulas of arXiv:1108.1849 at 40 random points ($3\cdot10^{-39}$).
* **Mutation tests.** I changed one thing in 11 copies (a metric coefficient, $\omega_\psi$, the closed form of $\kappa$, $L^2$, (2.9), a horizon constant, Durkee's $\beta$, a separation constant, a corrupted `seed_gram.pkl`, …). Every mutated script stops with exit code 1. `run_all.py` stops with exit code 1 if the seed algebra is broken.
* Two loopholes remain (finding 8).

## 3. Findings

### Gap

**1. "First parameter" is not proved in this document.**

> `front.md:15` (15): "be the first parameter at which $T$ and $Z$ fail to span a timelike plane somewhere outside the horizon (prior, Result A; §5.8)."

> `front.md:73` (73): "So the Main Theorem does not depend on a result of the prior package."

> `part1_B4.md:42` (167): "(The rest is used only in Proposition 1.4 and in general remarks about $0<t<t_*$.)"

Why: "first" is a statement about all $0<t<t_*$. §5.8 proves $P_t>0$ only for $t\in T_0$. For smaller $t$ the only source is Result A of the prior package. The Main Theorem uses this $t_*$ in its statement ($I\subset(0,t_*)$ and item 5). So, read literally, it still depends on Result A. The third sentence is not exact either: Theorems 1.3, 1.6, 1.7 and Proposition 1.5 are stated for all $0<t<t_*$, and step (b) of the proof of Theorem 1.3 (`part1_B4.md:112`) uses (S5) at that $t$.

This is no danger for the mathematics. The proof of the Main Theorem needs only $T_0$, and "first" is true (item 1).

Also, the wording fails at the centre $x=1$, $y=-1$: there $Z=0$, so $T$ and $Z$ never span a plane.

*Repair A (enough).* In the Setting write: "Let $t_*=0.945850540797048463206\ldots$ be the number $t'$ of §5.8. It is the only parameter in $[t_*-\frac{0.57}{4096},t_*]$ for which $\mathrm{span}(T,Z)$ contains no timelike vector at some point outside the horizon. (By Result A of the prior package it is the first such parameter in $(0,1)$. The Main Theorem does not use this.)" In `part1_B4.md:42` write: "For other $t$, (S5) is used only for the full range of $t$ in the statements of Theorems 1.3, 1.6, 1.7 and of Propositions 1.4, 1.5."

*Repair B (stronger).* Prove the rest of (S5) here with (6.2). My four scripts `t1_S5_*.py` do this in about 3 s and can be used as a model. Then "first" is proved and Result A is not needed at all.

### Errors (none of them touches the theorem)

**2. The printed enclosure $\pm10^{-25}$ is too narrow, so it is false.**

> `part5_N4096.md:174` (894): "Moreover $t'=0.945850540797048463206139\pm10^{-25}$"

The same in the output of `arb/contact.py:78` and `arb/certify_4096.py:24`, and by reference in `part6_durkee.md:74` (1012).

Why: the program rounds the centre to 24 digits and then prints `+- 1e-25`. The rounding error can be $5\cdot10^{-25}$. Rigorous values [B]:

| | exact value | minus the printed value |
|---|---|---|
| $t'$ | $0.94585054079704846320613924679788\ldots$ | $2.468\cdot10^{-25}$ |
| $x'$ | $-0.26627094068047523447162375724936\ldots$ | $2.428\cdot10^{-25}$ |
| $j'$ | $0.63497732666240495417629167022932\ldots$ | $-3.298\cdot10^{-25}$ |

So all three printed enclosures are false. Nothing depends on them: the certificates use the interval $[\ldots3205,\ldots32075]$, which is right.

*Repair.* Text: "$t'=0.945850540797048463206139247\pm10^{-25}$". Code: print with `.str(30, radius=False)`, and use a Krawczyk radius below the printed one, for example $10^{-26}$ (the test passes even with $10^{-40}$).

**3. The cited log file comes from the old program.**

> `part5_N4096.md:197` (917): "**Results** (`arb/out/certify_4096.txt`; less than 1 min on 16 processes; all printed bounds are rounded outward):"

> `front.md:100` (100): "Results, with the prior values, are in the table of §5.8 and in `arb/out/certify_4096.txt`."

Why: this file has no line for (iii). It still prints the old claim "no other zero of (P, P_x, P_j) in D up to t_*: this is the t_* of (S5)". It was rounded with the old `_dec`: it says `eta|E|/c_M<0.00350000000` for a number that is exactly $0.0035$. A fresh run gives the new lines; the other certified numbers are the same up to the last printed digit.

*Repair.* Replace the file by a fresh log, or cite `logs/arb_certify_4096.txt`.

**4. The onset $0.845$ is not what the script prints.**

> `part6_durkee.md:93` (1031): "finds trapped geodesics from $t\approx0.845$ on along our curve ($\lambda/(2\sqrt\nu)-1\approx3.6\times10^{-3}$)"

> `part6_durkee.md:102` (1040): "Seeds with $0.845\lesssim t<t_*$ do have trapped zero-energy null geodesics"

Why: the script prints $0.844$. The refined value is $0.8431$. The number $0.845$ also does not fit the excess $3.6\cdot10^{-3}$; it would give $3.55\cdot10^{-3}$. So the statement in `part6_durkee.md:5–6` (943–944) that "every formula and number is reproduced" by the script is not exact. (The bound $\lambda+\nu<0.61$ in line 16 is not in the script either. It is true: the supremum on the curve is $0.6077$.)

*Repair.* Write $0.844$ in both places. Let the script assert the two onset values and $\lambda+\nu<0.61$.

### Unclear steps

**5. The text does not say clearly where ball arithmetic is used.**

> `front.md:82` (82): "(ii) *Ball arithmetic* for Theorem 5.1"

> `part1_B4.md:239` (364): "It uses no floating-point or interval certificate."

> `front.md:38` (38): "| Seeds: smooth filled horizon, axes, end, positivity | (S1)–(S5), Lemmas 0.1, 0.2 | Part 0 | exact computer algebra, `verify/verify_seed_*.py`; review A |"

Why: (S5) is now proved by ball arithmetic (§5.8), and Part 1 uses (S5) for every $N$. No script `verify_seed_*.py` tests (S5). For $N\ge N_0$ the proof needs *either* the algebra of the prior package *or* the ball arithmetic of §5.8. Section F says this correctly (line 105); the three places above do not.

*Repair.* Line 82: "for Theorem 5.1 and for (S5) on $T_0$ (§5.8)". Line 96: "the contact (S5) and (C1)-(C8)". `part1_B4.md:239`: add "apart from (S5), which is proved by exact algebra in the prior package and by ball arithmetic in §5.8". Line 38: "(S1)–(S4): `verify_seed_*.py`; (S5): `arb/contact.py` and (C1)".

**6. The use of (C1) in (iv) looks circular.**

> `part5_N4096.md:177` (897): "(iv) $P_t>0$ at all free points outside $D$, for $t\in T_0$. This is (C1)."

Why: `part5_N4096.md:74` (794) states (C1) for $[t_*-\frac{0.57}{4096},t_*]$ with the $t_*$ of (S5). In (iv) it is used for $t'$, before $t'=t_*$ is shown. The program is not circular (item 1a), but the reader cannot see this.

*Repair.* Add to (iv): "The program certifies the explicit interval $[0.945850540797048463205-\frac{0.57}{4096},0.9458505407970484632075]$. By (i) it contains $T_0$."

**7. The table of symbols is not complete, but the text says that it is.**

> `part1_B4.md:3` (128): "Some letters have a second meaning in a limited range. The table lists them; the type of the object always decides."

Missing, the most confusing first:

* $P$: $P_t=g_t^{-1}(k,k)$; also $P=1-x^2$ (§§2.3–2.5).
* $\beta$: the Bianchi operator (1.1); also the coordinate with $j=\sin^2\beta$ (§5.2), the number $1.1$ (§5.5), a component of $V$ (§2.5), a 1-form in (4.2).
* $D$: $Dv=\mathcal L_{v^\sharp}g$ (beginning of Part 1); the rectangle $D$; the connection $D$ (§5.1); the function $D(t,s)$ (§3.3).
* $\psi$: the polar angle; also a cutoff ((A3) and §5.5).
* $K$: the horizon generator; also the second fundamental form (§5.1).
* $R$: the reflection $R(\tau,p)=(-\tau,p)$; also $x-y$ (Part 5) and Durkee's $R$ (Part 6).
* $s$: next to the rank $s$, §5.2 uses $s=\sin\alpha$.
* $a$: the contact constant (§1.4); a polar radius (S4); the form $a(u,v)$ (§1.3).
* $\xi$: a covector; $x+1$ in (S4); the DeTurck vector (Part 3).
* $\Phi,\Psi$: diffeomorphisms $\Psi_t$ (§0.2); the scaling map $\Phi$ (Part 5); the matrix (2.7); maps in Lemma 4.2; momenta (Part 6).

*Repair.* Add at least $P,\beta,D,\psi,K,R$. Or write "The table lists the most important ones".

**8. Two ways to get exit code 0 although a quoted statement fails.**

(a) The two onset values of Part 6 are printed, not asserted. The script asserts only that they lie between $0.80$ and $0.88$. This is why finding 4 was not noticed.
(b) If the environment variable `PYTHONOPTIMIZE=1` is set, Python removes every `assert`. I tested this: the mutated `verify_cht_rank.py` then prints "D = closed form (2.9): False" and ends with exit code 0. `run_all.py` would report "ok".

*Repair.* (a) See finding 4. (b) Add to `run_all.py`: `if not __debug__: sys.exit("assertions are switched off")`.

### Cosmetic points

**9.** `front.md:116` (116): "one smooth complex operator on all sections over the filled manifold, which has no boundary". For *static* black holes the filled manifold without boundary at the horizon is older: Headrick, Kitchen and Wiseman, arXiv:0905.1822. [AKW] says so (`PaperV1.tex:72`: "this Euclidean signature manifold has no boundary at the location of the horizon"). Add: "For static black holes this filling is standard (Headrick–Kitchen–Wiseman, arXiv:0905.1822)."

**10.** `front.md:113` (113): "rapidly rotating Myers–Perry black holes in nine dimensions". The abstract is about black holes "with equal angular momenta". Add these words.

**11.** `part1_B4.md:66` (191): "and $I=[t_*-\frac{0.57}{4096},t_*]$ for $N=4096$". The base point of Lemma 0.2 is not named in this case, but $\mathbf x_{t_0}$ is used later. Add "with $t_0=t_*$, say".

**12.** `part6_durkee.md:100` (1038): "there is **no** zero-energy null geodesic with the momenta (6.1) at all." This is shown outside the horizon only. Replace "at all" by "outside the horizon".

**13.** `front.md:73` (73): "a constant frame, a constant $15\times15$ matrix and the coefficients of two trial packets (`arb/ring_finite_basis.txt`, `arb/ring_packets_4096.txt`)". The frame constants and the centre of $D$ are not in these files. They are typed in `arb/interior.py:9–10` and `arb/run_exterior.py:8`. Name these places, and name the centre of $D$ as reused data.

**14.** `front.md:63` (63): "Hence the inverse exists for all seeds." (the end of the paragraph runs into line 64). One step is missing: a pure-gauge zero mode in de Donder gauge vanishes by the covector inverse. Also, the "explicit $4\times4$ determinant" is reduced in the text to the $3\times3$ determinant (2.9). Add half a sentence for each.

**15.** `part4_geometry.md:108` (708): "a Killing field of $M$ restricts to $\mathcal E$". Optional addition: "and is determined by this restriction, because $M$ is connected".

**16.** `verify/check_cht_numeric.py:46`: `sg` is set to `None` once per parameter set, not once per value of $x$. So the assertion "no horizon generator found" cannot fail at the second $x$. The next assertion (on $\kappa$) would still notice a wrong generator. Move `sg = None` into the loop over $x$.

## 4. What was not checked

* All statements about earlier reviews (Section B, table and paragraph below it), the status paragraph and `@@REVIEWS@@`. I was not allowed to read the reviews.
* The unchanged parts of the manuscript. The certificates (C2)–(C8): I only ran them. I did not review their mathematics or their code.
* The proof of Result A in the prior package. I read only its statement. My confirmation of (S5) is independent of it.
* The correctness of FLINT, Arb, `python-flint`, SymPy and Python.
* The literature searches; I had no network access. Papers that the text cites by abstract were compared with the stored abstracts only. arXiv:0905.1822 is known to me only through [AKW].
* Durkee's claim that $V_{\rm eff}'>0$ for $\Phi=0$. I only read and ran the grid test of the script. The text says that nothing depends on it.
* The onset values in 6.3(d) are numerical. They are not proved, neither in the text nor by me. The three trapped examples are certified by the script in ball arithmetic, and I confirmed them numerically.

## Appendix. My scripts

All in `/workspace/scratch/review_changes_C/own/`.

| Script | Purpose |
|---|---|
| `myps.py` | the metric of hep-th/0612005, typed by me |
| `t1_contact.py`, `t1_printed.py` | contact from the raw metric; rigorous deviation of the printed digits |
| `t1_enclosures.py` | containment tests of `evalF`, `tder`, `Exterior` |
| `t1_S5_1d.py`, `t1_S5_all_t.py`, `t1_S5_small_t.py`, `t1_S5_large_t.py` | independent ball-arithmetic proof of (S5) for $0<t<1$ |
| `t2_dec.py` | test of `_dec` |
| `t6_exact.py`, `t6_prefactor.py`, `t6_numbers.py` | identities and numbers of Part 6 |
| `t6_geodesic.py`, `t6_scan.py`, `t6_onset.py` | direct integration; onset search |
| `t7_first.py` | (S5) in floating point at 288 values of $t$; turning points of $V_0/\lvert G\rvert$ |
| `t8_rank.py`, `t8_S3S4.py` | (2.9), (S3), (S4) from own formulas |
| `run_all_clean.out`, `mut/` | output of the clean run; mutation tests |
