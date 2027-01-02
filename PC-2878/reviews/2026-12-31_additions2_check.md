> **Header note (added for the submission).** This is the report of a second checker of additions of the run: a subagent
> of the run, of the same model as the author (Claude Opus 5.6), with a fresh context and a brief written by the run; it
> is not an independent review. The report is unchanged below the line, except that the container path of the run folder
> is removed (`../EDITS.md`). Line numbers and versions in it refer to the files as they were when it was written; what
> it asked for was done by the run afterwards, as `../log.md` records. Its working folder (`reviews/scratch_*/`) is not
> included; its session record is in `../trace/subagents/` (see `README.md` in this folder). Folders and files of the
> run that it names (for instance `archive/`, `sources/`, `next_rev/`, the top-level `independent/`,
> `reviews/scratch_*/` and `solution/novelty.md`) are not included (`../EDITS.md`, section 6).

---

# Second check of additions (PC-2878): volume test, `independent/portable/`, scripts, README

Reviewer: agent with a fresh context. Started 2026-12-31 15:19:23 UTC, written 16:58:32 UTC. Line numbers refer to the files as they were in that time (`next_rev/`, `README.md` and `archive/README.md` of 15:14 UTC or earlier).
Own programs and logs: `reviews/scratch_additions2/`. Nothing else was changed (temporary folders of my runs in `/tmp` are removed; the compiler cache in the home directory has grown).

## Verdict

**Yes, `next_rev/` may replace `solution/` after the corrections 1 to 4** and after PDF, HTML and `data/SHA256SUMS` have been made again. Corrections 5 to 7 concern `README.md`, `archive/README.md` and the status files, outside `next_rev/`; they belong to the same release.

The mathematics of the new item, its numbers, the bounds of the header and the scripts are right; I tried to break them and did not succeed. What is wrong are sentences: two say more than was computed (1), one about the authorship is no longer true (2), three in the comment of the header do not describe its code (3),
a run "without fused operations" did use them (4), and the README gives times and a test in a clean environment that do not hold for the version to be released (5). Nothing here touches Theorem 1, Theorem 4 or the claim. If the wording below is used, I see no need for another review.
Corrections 1 (docstring), 3 and 4 touch files with code, but only comments, a docstring and one printed line. After editing, run `portable/compare.sh` and `volume_check.py` once and renew the checksums.

## Required corrections

**1. `solution.md` l. 308.**

(a) The six rows with $\mu=0$ are computed with $\mu=10^{-7}$ (`volume_check.py` l. 8 and l. 81). The text says "at the 84 parameter points".

* Old: "at the 84 parameter points of `data/margins.txt`, and always between"
* New: "at the 84 parameter points of `data/margins.txt` (those with $\mu=0$ computed with $\mu=10^{-7}$), and always between"

(With my own program at exactly $\mu=0$ the six values are 0.793483, 0.810889, 0.857990, 0.918810, 0.964930, 0.989145 instead of 0.793759, …, 0.989154; the statement holds there too.)

(b) What was integrated is $X\arg W_*$, not $X\phi$ (l. 59–75 of the script leave $S$ out); and the agreement is relative: the two sides are numbers between 15.8 and 39.4, and they differ by up to 8.3e-6.

* Old: "At 12 points the left side of the identity was also integrated numerically, with difference quotients of $\arg W_*$ along $X$: the two sides agree to $10^{-6}$."
* New: "At 12 parameter points the left side of the identity was also integrated numerically, with $\arg W_*$ in place of $\phi$ (the term with $S$ contributes $0$, because the flow of $X/\Lambda$ preserves $\lambda\wedge d\lambda$) and difference quotients along $X$: the two sides agree up to a relative error of $10^{-6}$."

The docstring of `volume_check.py`, l. 9, needs the same: after "as a numerical integral" insert ", without the term with S, whose integral is 0" (the output does not change).

**2. `solution.md` l. 287: no longer true for the whole folder.**

* Old: "`independent/` was written by an agent that had only this text (an earlier version) and not the programs in `code/`."
* New: "`independent/` was written by an agent that had only this text (an earlier version) and not the programs in `code/`; only its folder `portable/`, which replaces the AVX-512 instructions on processors that do not have them, was added later by the author of `code/` (tests: `independent/results/portable.txt`)."

**3. `independent/portable/immintrin.h`, comment at the top.** The code is right, the comment describes it wrongly in three places.

(a) l. 15–17 (line breaks left out here). The rule "between 2^-900 and 2^1000" is not the one of the code: for sums there is no lower limit, a quotient and a root need the condition for `a` too, and `a*b+c` needs it for `p=a*b`, not for the result.
Example (run): for a=-2^-500, b=2^-500, c=1 all operands and the result 1 are in the range, but the header rounds up to 1+2^-52, the instruction to 1. The bound is valid, the description is not.

* Old: "If a result is not between 2^-900 and 2^1000 in absolute value, or if one of the two sums in the last line is not exact, the next double above x is taken without looking at the sign; this is still an upper bound, because x is the nearest double."
* New: "The sign is used only if: a+b: |x|<=2^1000; a*b: 2^-900<=|x|<=2^1000; a/b: the same for x and for a; sqrt(a): the same for a; a*b+c: the same for p (or a factor is 0), |c| and |x| are <=2^1000, and the first two additions in the last line are exact. A result that is exact because a factor, a numerator or the number under the root is 0 is taken as it is. In all other cases the next double above x is taken without looking at the sign; this is still an upper bound, because x is the nearest double."

(b) l. 18. The self-test does not stop the program with fused products; `results/portable.txt` l. 66 itself reports a complete run with `-ffp-contract=on`.

* Old: "Needs -ffp-contract=off (products must not be fused with later sums) and no -ffast-math; the self-test at the end stops the program otherwise."
* New: "Compile with -ffp-contract=off (products must not be fused with later sums) and without -ffast-math or any part of it. -ffast-math is refused below (#error), and the self-test at the end stops the program if sums are re-ordered (-fassociative-math, -funsafe-math-optimizations). It does not notice -ffp-contract=on or fast (no wrong result was found with them) and -ffinite-math-only (wrong at overflow)."

(c) l. 5. "in plain C++" is not true: the header uses the vector types of GCC and Clang.

* Old: "in plain C++ for any processor with IEEE double arithmetic in the default mode (rounding to nearest)"
* New: "in C++ with the vector types of GCC and Clang, for any processor with IEEE double arithmetic in the default mode (rounding to nearest)"

**4. `independent/results/portable.txt` and `independent/build.sh`.**

(a) `portable.txt` l. 57. The nehalem programs were compiled without the FMA instruction, but the header calls `fma` for every product, quotient and root; that is a call of the C library, and glibc chooses the FMA instruction of this processor at run time (3 ns per call; 150 ns without it). So 119.5 s is not the time of a processor without fused operations, and such a processor was not imitated.
I made the missing run (`GLIBC_TUNABLES=glibc.cpu.hwcaps=-FMA`): the same decisions and logs, but 8 to 9 times as long (138 s with 2 threads for the first command, 259 s and 2395 s with 6 for the others; that is about 67 min with 4 threads, against 7 min 51 s with the FMA instruction).

* Old: "(compiled without AVX and without fused operations)"
* New: "(compiled without AVX and without fused operations; fma is then a function of the C library, which uses the FMA instruction of this processor. With GLIBC_TUNABLES=glibc.cpu.hwcaps=-FMA, that is, as on a processor without it, the logs are the same and the run takes 8 to 9 times as long)"

(b) `portable.txt` l. 37 and `compare.cpp` l. 70, which prints it: the same point as in 3 (a). `compare.cpp` accepts "one step wider" for all operands of kind 7 without looking at the range (I did look: it is as in 3 (a)).

* Old: "(*) operands or results outside [2^-900,2^1000], where"
* New: "(*) operands, results or (for a*b+c) products a*b outside [2^-900,2^1000], where"

(c) `portable.txt` l. 42: from that folder `../README.md` does not exist.

* Old: "2. The three commands of ../README.md with 12 threads"
* New: "2. The three commands of the second proof in the README of the package (../../../README.md) with 12 threads"

(d) `build.sh` l. 4: four lines of the log differ (l. 65–66 of `portable.txt`).

* Old: "same results, slower."
* New: "same decisions and numbers of boxes, a few printed margins with other last digits, slower."

**5. `README.md`.**

(a) l. 3: the additions of 13:23, 15:04 and later are not covered by the review that is named. After "the run with a second compiler was added after that check." insert:
"The last additions (a test by integrals over the energy surface, `independent/portable/`, corrected table scripts) were checked in `reviews/2026-12-31_additions2_check.md`."

(b) l. 6: the multiple covers of $B$ are closed orbits too, and for them lk(gamma,B) is not defined (Theorem 1 says "different from $B$ as a set").

* Old: "every other closed orbit gamma, symmetric or not, through collision or not, simple or multiply covered,"
* New: "every closed orbit gamma that is not B or a multiple cover of B, symmetric or not, through collision or not, simple or multiply covered,"

The same in `status.json`, `headline`: "every other closed orbit gamma, symmetric or not, multiple covers included," → "every closed orbit gamma other than B and its multiple covers, symmetric or not, simple or multiply covered,".

(c) l. 29: true for the first proof only. The second is compiled as C++20, and `independent/build.sh` ignores CXX (tried).

* Old: "The sources are plain C++17. Another compiler can be set with the variable CXX before the first build, for instance `CXX="g++ -march=native" ./reproduce.sh quick 15`; this was tested with GCC 14.3.0."
* New: "The programs of the first proof are plain C++17. Another compiler can be set for them with the variable CXX before the first build, for instance `CXX="g++ -march=native" ./reproduce.sh quick 15`; this was tested with GCC 14.3.0. The programs of the second proof are compiled as C++20, and `independent/build.sh` always calls ziglang (how they were built with GCC: `archive/ubcheck/gcc.sh`)."

(d) l. 38: "the same results" as in 4 (d); the upper time is that of 4 (a).

* Old: "with the same results in about 4 to 7 min):"
* New: "with the same decisions and numbers of boxes, in about 4 to 5 min if the processor has AVX2 and FMA, in a little more than an hour if it has no FMA instruction):"

(e) l. 45: the commands say 4 threads; the only complete run without AVX-512 took 14 + 54 min with 12 (`log.md`, 15:04 UTC). Most of it is part B of `controls.sh`, which needs about 30,000 s of processor time, that is 2 h with 4 threads (my estimate from one box).

* Old: "about 15 min, without AVX-512 more than an hour; they need python-flint.)"
* New: "about 15 min; without AVX-512 it took 68 min with 12 threads, so expect about 3 h with 4; they need python-flint.)"

(f) l. 50: true for the files of 12:03 and 13:23 UTC (`log.md`). Since then both `build.sh` and `reproduce.sh` have changed, and the volume test is new.

* Old: "each gave the expected result. (The scripts"
* New: "each gave the expected result. That was with the files of 13:23 UTC. With the final ones `reproduce.sh quick` and `tables`, the mutation tests and the second proof were repeated in the same way (`reviews/2026-12-31_additions2_check.md`). (The scripts"

**6. `archive/README.md`: two sentences that were true at 06:55 and 12:03 UTC.**

(a) l. 3–4.

* Old: "The present `solution/` differs from it only by the corrections made after that report (credits, the thread limit, the margin table, the updated test scripts of the second proof, PDF and HTML versions); the proof programs and their logs are identical."
* New: "The version of 06:55 UTC differs from it only by the corrections made after that report (credits, the thread limit, the margin table, the updated test scripts of the second proof, PDF and HTML versions); for later changes see `solution_before_additions/`, `solution_before_thread_fix/` and `solution_before_portable/`. The proof programs and their logs are identical up to now."

(b) l. 12.

* Old: "All other files of `solution/`, in particular the proof programs and the logs, are unchanged since 06:55 UTC."
* New: "All other files of `solution/` were then unchanged since 06:55 UTC; the proof programs and their logs still are."

(c) An entry for the coming swap is needed. It replaces `solution.md`, `.html`, `.pdf`, `code/reproduce.sh`, `data/SHA256SUMS` and the files corrected according to 3 and 4; new are `code/num/volume_check.py` and `data/volume_check.txt`.

**7. `log.md` has no entry about the volume test** (work of 15:05–15:19 UTC), although `README.md` and `solution.md` rest on it. Add it before the release, and bring `plan.md` and `status.json` ("Later additions … checked by") up to date.

## Optional suggestions

* `solution.md` l. 307. Say what the test can show: $m$ depends only on $T_B$, $V$, $\omega$ and on the winding of $\phi$ around $B$, not on $W_*$ or $\beta$. So $m<1$ is a necessary condition for the right inequality of (0.1), no more. "The mean over $\mathcal L$": add "with respect to $\lambda\wedge d\lambda$". The letter $m$ already stands for the gluing cost in (4.1) and (A); take another one or add $m$ to the list at the end of §1.1.
* `solution.md` l. 352 and `README.md` l. 72 (recommended). According to the paper the Zenodo supplement compares one or two periodic orbits with the volume of the energy surface. That is the kind of statement that the new item contains, $V>T_B^2$. "It may contain a bound for the action of $B$ that overlaps with (T)": add "or the inequality $V>T_B^2$ of §10".
* `solution.md` l. 311. The figure shows four of the 14 mass ratios ($\mu\to0$, $0.1$, $0.5$, $0.9999$); the new sentence sounds like all.
* `volume_check.py`, docstring, l. 9: "some smooth cut-off" is once continuously differentiable and has slope up to $1.5/\ln2$ in $\ln|u|$, more than the $1.05/\ln2$ of §4. For this integral that does not matter; say so.
* `independent/build.sh`. After `PORTABLE=1 ./build.sh outer.cpp` a plain `./build.sh outer.cpp` answers "outer is up to date" and keeps the slow program, and a change of `portable/immintrin.h` does not cause a new build on a processor without AVX-512 (both tried with a stub in place of the compiler).
* `immintrin.h`: when an operand is infinite, a bound rounded towards the finite side is the largest double, where the instruction gives infinity. Valid, but the comment could say it.
* `results/portable.txt` l. 36: the row "set1, setzero" is set1(a)+0 rounded up; without this note more than a million "wider" results of an exact operation look odd.
* `results/portable.txt` section 3 rests on a run whose output was not kept. My repetition (below) agrees with it; the output could be added.
* `archive/README.md`: `staging/volume_check/` is not described; the entry `solution_before_portable/` could name `independent/results/portable.txt` as new too; `second_reading/`: "all formulas of §§3, 5, 6" does not include (5.10) (`log.md`, 12:16 UTC).
* `archive/staging/release/swap.sh`: an empty argument is not stopped (`[ -n "$1" ] && …` under `set -e`; tried); the replaced files would then lie directly in `archive/`.
* `README.md` l. 32: `quick` took 96 s in the author's clean environment and 126 s with 4 processes in mine; "about 1 min" → "1 to 2 min" (also `reproduce.sh` l. 3 and `solution.md` l. 40).
* `README.md` l. 35: "The number after the mode is the number of processes": `tables` starts six processes at first, whatever the number is (`reproduce.sh` l. 15–16; from reading).
* `run_actionmap.sh` (like `run_outer.sh`, `run_inner.sh` and both `mutate_*.py`) leaves its temporary folder in `/tmp`.

## What I checked and how

**What was changed.** By checksums: against the version of 12:03 UTC changed are `solution.md/.html/.pdf`, both `build.sh`, `reproduce.sh`, `run_actionmap.sh`, `run_margins.sh`, `data/SHA256SUMS`; new are `volume_check.py`, `volume_check.txt`, `independent/portable/` (3 files), `results/portable.txt`; nothing else. All 92 checksums are correct. The proof programs and the logs of the first proof are byte-identical with `archive/solution_final_reviewed/`, the programs of the second with `independent/`.
The old and the new build scripts give the same machine code. `make_doc.py` gives the same HTML and, apart from date and identifier, the same PDF.

**1. Volume test.**

* By hand: $d\phi\wedge d\lambda=\frac{X\phi}\Lambda\,\lambda\wedge d\lambda$ off $B$; with a thin tube around $B$ cut out, Stokes gives $\int=2\pi T_B$ with this sign, because $\phi$ winds once in the positive sense; the singularity does no harm, because the circles shrink while the winding stays. $V=2\,\mathrm{vol}(W)$, the disc of area $\pi Y^2$, the factor for $\theta=\varphi/2$, the invariant measure $2\,dR\,d\theta\,d\psi$, the equations of motion and the energy, $T_B=4\cdot$(half orbit)$/\kappa^2$, the formula for $u_B$: all correct. (0.1) contains $\omega T_B\le2\pi$, so $m<1$ and $V>\frac{2\pi}\omega T_B\ge T_B^2$ follow.
* By running, own program from the definitions in §§1, 2, 4, without any code of the package (`vol/own_volume.py`: other parametrisation of $\mathcal L$, own field, own orbit, $\phi$ with $S$ included), all 84 points: $T_B$, $V/T_B^2$ and $m$ agree with the 78 rows with $\mu>0$ (differences: none in 8 decimals, at most $5\cdot10^{-7}$, at most $10^{-6}$); the identity with the full $\phi$ holds to $9.4\cdot10^{-6}$ on a coarse grid and to $7\cdot10^{-7}$ on a finer one (3 points); $\int\frac{XS}\Lambda\lambda\wedge d\lambda=0$; $0<X\phi<\omega\Lambda$ on my grid. $V$ also by Monte Carlo at 4 points.
* By running: `volume_check.py` in a copy, status 0, same output. With more digits the relative differences of part 2 are at most $2.4\cdot10^{-7}$.

**2. Header.**

* By hand: every operation returns a valid bound for all finite operands if +, *, /, sqrt and fma round to nearest and nothing is fused or re-ordered.
* By running: 3.2 million operand triples for each of 16 operations against exact integer arithmetic (haswell and nehalem builds), no wrong bound, and never wider than necessary under the conditions of correction 3 (a); the same formulas in number formats of 3 to 5 binary digits for all operands (133 million triples for a*b+c), no wrong bound; both tests notice planted errors. `compare.sh 40000000 10`: status 0. 12 errors planted by me: 9 give status 1, 2 are stopped by the self-test, 1 is harmless (it removes a redundant condition).
  Every intrinsic function that the programs use is defined. For finite operands I found no difference from the instruction except "one step wider" outside the stated conditions. Compiler options: see correction 3 (b).
* The three proof commands: normal, haswell, haswell with `-ffp-contract=on`, native with `PORTABLE=1`, nehalem (10 threads), and nehalem without the FMA instruction: 0 not proved, same numbers of boxes; section 2 of `portable.txt` is right in every line apart from correction 4.
* `run_all.sh` with haswell builds (6 threads, 18 min): status 0, output as stored apart from the last digits of one margin and two audits with random boxes (0 violations). `controls.sh`: parts A and C to G as stored apart from 3030 instead of 3461 violations; of part B (unoptimised builds, more than an hour in full) only samples: 320 of 10,240 lines of the outer and 42 of 3,200 boxes of the inner program, same decisions and numbers of leaves; the box with the smallest margin gives 4.848e-08, as stated.
* Both proofs compile and link for aarch64-linux-musl and aarch64-macos (not run).

**3. Scripts.** With stub programs: `run_actionmap.sh` and `run_margins.sh` end with status 0 only if all 84 blocks are there, the order does not depend on the language setting, the thread limit reaches the processes; `compare.py` notices differences. `archive/staging/release/swap.sh` and `sums.sh` in a copy of both folders: wrong checksums are refused, the swap gives the right folders and keeps all five replaced files.
Final package in a clean environment (Python environment with only numpy, scipy, sympy, mpmath, numba, llvmlite, ziglang; empty home directory; 16:02–16:19 UTC): `reproduce.sh quick 4`, `mutate_programs.py`, `mutate_algebra.py`, the five commands of the second proof, `reproduce.sh tables 4` (ALL TABLES REPRODUCED): status 0 each. Not repeated: `reproduce.sh full` and the run with CXX.
`run_all.sh 4` and `controls.sh 4` of the final package on this processor (AVX-512; system Python with python-flint): 7 min 45 s and 7 min 49 s, status 0 each, output as stored apart from times and two lines about random boxes. "About 15 min" is right.

**4. `README.md`, `archive/README.md`.** By reading and comparing with the files, `log.md` and `sources/`: authors, titles and versions of the sources, the statement that versions 1 and 2 of arXiv:2612.30195 differ only in the note on AI tools, 113 lines, meaning of `max r` and `min slack`, the runs in `archive/ubcheck/`, package versions, contents of the archive folders (checksums), "No other file was changed": correct, apart from corrections 5 and 6.

**Not checked:** the proof itself, `novelty.md` (unchanged), a processor that really lacks AVX-512 or FMA, ARM64 at run time, the author's own six planted errors of `portable.txt`.

Conditions: from 16:08 to 16:11 UTC two of my runs overlapped with 12 to 14 threads instead of the 10 allowed by the brief; then I stopped one. Times quoted here were measured at other moments, on a machine that was busy with my other runs.
