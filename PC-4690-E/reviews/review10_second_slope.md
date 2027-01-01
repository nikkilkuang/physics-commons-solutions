**Answer: yes, without a correction.** If the run ends with the line "VERIFIED BY THE SECOND PROGRAM", Proposition S.1 is proved, given `extension.md`, Lemma S.2, part (a) of Section S2 and the finished run for $c\le0.06$. I found no way in which this line can be printed although a cell, a strip or a part of the region was not verified.

**Which file this is about.** I was asked to check `own_slope.py`. During my check (14:46–14:47 UTC) its run was stopped and replaced by a run of `own_slope_new.py` (output `second_slope.*`). I compared the two files line by line and repeated the tests of the control flow and of real cells with the new one. The answer holds for both, but only for these files: the final line must end with `programs de759137be16515c` (new) or `bde8e639e6531b5a` (old). Line numbers below are old / new.

# Referee report: the driver of the second certificate for Proposition S.1

## 1. Findings

None is an "error that can make a false statement pass" or a "gap".

1. **Unclear (text, not program).** Section 3.2 of `extension.md` requires $N\ge n$; part B uses $N\approx0.8\,n$ (l. 92, 113, 114 / 100, 121, 122). This is correct (Section 2), but it is written nowhere. If the certificate is cited in the text, add: cutoff $N<n$, $J=N+\lceil n/2\rceil\ge n$, degrees 6 and 2, $12\times4$ boxes.
2. **Harmless, old version only.** l. 78–81: interpolated start values have $z_{\pm1}=1$ only up to rounding, and `Cert` refuses them (668 of 1200 sub-blocks in a test; new version: 0 of 1200). This can only refuse cells.
3. **Harmless.** `right_version` (new, l. 32–34) believes part A lines of the old version. This is justified: `job` for kind A, `strips_A`, `TABLE_A` and the three programs are identical. Part B lines of the old version are refused (tested with 11 kinds of mixed files). At 15:20 UTC the 82 old lines in `second_slope.jsonl` were, character by character, lines of `first_start/slope_second.jsonl`.
4. **Harmless.** That `alpha` contains only accepted cells follows from the flow of control alone (l. 129 / 139); nothing tests it afterwards, as `check_chain` does in `own_strip.py`. I read and simulated it; it is correct.
5. **Harmless, can only prevent the final line.** (a) If even a third of the width is too large, `longest` returns $10^{-9}$ three times, $k=1$ is chosen and the job fails with "no progress" (l. 75, 95, 123 / 80, 103, 132). (b) A failed job counts as done (l. 185 / 195), so continuing does not repeat it. Deleting the failed line and continuing is legitimate, because `covered` tests the region anew. (c) If the first cell is refused nine times, the sub-blocks start at the double `np.pi/2` instead of 0 (l. 98, 131–133 / 106, 141–143); `covered` refuses such lines (l. 166 / 176, tested).
6. **Harmless.** `version()` hashes the files on the disk, not the code in memory; a change directly after the start would be missed. Here all four files are older than the process (start 14:47:28). The versions of Python and FLINT are not recorded.

## 2. Checked by hand

* **`value`, `slope` (l. 32–49 / 37–54).** The pieces contain the closed boxes and cover $Q$. With degree 6 all 16 coefficients of the centre are kept. $|\tau-\bar\tau|\le E/16$ and $|\partial_T\tau-\partial_T\bar\tau|\le\varrho/16$ are used as independent balls, $\partial_T=d\,\partial_\alpha$, and $x=P'-4$ has the right sign and factor. All 48 boxes count. Comparisons are true only if certain. In the first cell $\alpha_0$ is a ball around $\pi/2$, and `Cert` gives $s>0$ for $T>-\frac12$; so Lemma S.2 applies on $(\frac\pi2,\alpha_1]$.
* **`own_cert.py` with $N<n$ and degrees (6, 2).** $N$ enters only through the splitting of the rows: $|k|\le N$ by $A_N$, all other rows of the full support by $1/(ik\tau_m)$ (l. 179–183, 238–253). The identity is subtracted in row $j$ for $j\le N$, and through $\tau-\tau_m$ for $N<j\le J$. For $|j|>J$ only $|k-j|>J-N$ occurs in the rows $|k|\le N$ (l. 255–260). Terms of degree above 2 go into remainders that are multiplied by $M$. Nothing uses $N\ge n$, and Lemma 3.2 needs only that $A$ is the direct sum. $J\ge n$ is needed; otherwise an `IndexError` follows and the job fails (tested).
* **`block`.** `par`, `pa`, `now`, `first`, `al` change only after `Cert` and `slope` have succeeded; neighbouring cells share the same double. `ArithmeticError` gives a shorter cell, every other exception a failed job. Breaks, time limit and blocks without a cell only produce follow-up blocks.
* **`job`, `main`, `covered`, `result`.** One failed line prevents the result. Coverage is tested on closed intervals with exact comparisons of doubles, from $\pi/2$ to $a_1$, between all end points in $c$. Missing jobs, duplicates and interrupted runs cannot produce a false result.
* **Part A.** `own_strip.run` with $a_1$ in place of $a_0$ proves (i)–(iii) of Proposition 3.3 with $a_*\ge a_1(c)$; then part (a) holds word for word. A strip that crosses $c=0.2$ gets the larger number.
* **Tables.** `TABLE_A`, `TABLE_B` equal (S1) (also compared by program); the double 0.8 is larger than $\frac45$.

## 3. Checked by calculation (own code, folder `ext_X/`)

| Test | Result |
|---|---|
| 63 real cells, 55 with $N<n$, 33 from the new version (also divided blocks); one orbit in each of the 48 boxes, by collocation for $x$ itself | $\alpha$, $\tau$, $\partial_T\tau$, $P'-4$ always in the balls; distance$/E\le0.076$, derivative$/\varrho\le0.060$ |
| same cells: $Y_0$, columns, far columns, $K$, $Z$, $\varrho$ against an evaluation in physical space | largest quotients 0.84, 0.999, 0.84, 0.30, 0.996, 0.077 (must be $\le1$) |
| 240 random coarse cells with $N<n$, degrees (6, 2) | bounds attained, never exceeded |
| four cells with $N=0.6n$ to $1.25n$, degree 2 and 3 | all accepted, $E$, $Z$, $\varrho$ consistent |
| `slope` with NaN, infinite or wide balls, with $\omega>\pi$, with $P'-4=-0.001$; cells containing $c=1$, where $P'=4$ | refused; only an exact $\partial_T\bar\tau=-\infty$ passes, and it cannot arise: `Cert` refused all 15 centres with a huge, infinite or NaN entry |
| 184 simulated complete runs per version (refusals, wrong exceptions, dying worker, interruption, cut-off file) | final line 129 / 131 times, always with full coverage by cells that were really accepted |
| `covered` against my own test on 60000 random sets of lines | no incomplete set accepted |
| real pipeline on a small region; strips [0.319102, 0.320506] and [0.196057, 0.200089] completely | verified; $a_*\ge a_1$ confirmed with own orbits |
| planted errors: 13 in `slope`/`value`, 12 in flow and coverage, 13 in `own_cert.py` | noticed: 13, 12, 10 |

The three planted errors that my tests did not notice (range of $l$ in the far columns, remainders of the phases in the columns, $1/\tau_m$ in $\|A\|$) are hidden by slack in the bounds; for these lines I rely on reading. After the run, `python3 ext_X/cover.py OUT.jsonl` repeats the coverage test independently, with (S1) copied from the text.

## 4. Not checked

The complete run and the numbers in its output; whether it will finish; FLINT, python-flint and NumPy; `own_cert.py` beyond its use here (taken from `review5_second_program.md`); `own.py` (proposals only); the texts that were given as proved.

## 5. Data

Start 13:43 UTC, end 15:49 UTC, 2027-01-01. My first tests (until 14:06) ran without `OMP_NUM_THREADS=1` and used up to 1.4 CPUs. SHA-256, first 16 digits (complete in `ext_X/SHA256SUMS_read_files.txt`): own_slope.py c701ca7690a9e93f, own_slope_new.py 3c2c7a63f0490f45, own.py 92521faca489fdae, own_cert.py 2611e6b4bb3c00c1, own_strip.py 36e6806a25d77408, own_all.py de2c8237881a523f, all_strips.jsonl c12620b83b0cdb89, strips.json 21760a4cb23f6611, slope_bound.md 40da63e8980b3932, extension.md a61379a0e7571799, review5_second_program.md 12fcba1c42fa39a9, certify_slope.py bfaa1da96040109f (read in part).
