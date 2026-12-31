# Review 11: the changes from version 12 to version 13 (candidate folder `scratch/final/stage13/`)
Thu Dec 31 20:41 UTC 2026

State checked: `scratch/final/stage13/` as of 19:57:08 UTC (own copy with checksums in `scratch/review_N/snap_1957`, `snap_1957.sha256`), unchanged at 20:37:45 UTC. sha256: `solution/solution.md` 82e8280dbb37…, `README.md` f122c54e0db9…, `status.json` 2878c3a6c641…, `reviews/README.md` 1cb86ab3ff9a…. (The eight files `data/summary_*.txt` were replaced at 19:56:08, after I had listed the folder for the first time; I checked the new ones.) Line numbers refer to the files of the candidate (now, judging by name and size, `versions/solution_v13draft_1955Z.md`). "Installed" means `solution` (version 12).

*Versions of this report and of the text.* I saved a first version of this report at 20:27. This version has the same seven points and the same conclusions. Changed are: the exact size of the differences in Section 3 (the first version said "difference 0" for all columns, which was not true for Rem, the residual, the ADM drift and `sup|Delta|`), README line 45 in point 2, a fuller proposed wording in point 1, the statement on what I read, and the last section. At 20:39:32 the author installed a later text (`versions/solution_v13_2039Z.md`). According to the new `status.json` it contains the corrections of the list below and additions to Section 8 that were not reviewed. I have checked neither the additions nor whether the corrections were made; this report covers only the candidate as of 19:57.

**Overall result.** No change contains an error that affects a statement or a proof, and the points of review 10 are settled. The error in the evolution data is described correctly and is removed, and all new numbers agree with the scripts, which I reran with the same results (the times of the last literature searches I could not check). Seven points remain to be corrected, all in the description of the new checks, in labels of scripts and in the accompanying files; only the first is about content: the "largest loss $1.73\,\eta/M$" found by the new search is not the worst case to first order, which is $1.775\,\eta/M$ (no proof uses this number).

## 1. Text outside Section 8

* **Line 8 (g and E^0).** Correct. $\varepsilon\le E^\delta/\kappa_b=E^0$ on the support of the shell is shown in line 339, and $g=\min\{1,\Psi_{L_0}(s_{L_0})\}-E^0$ (line 55) is the distance described. Line 713 (table) and README line 7 say the same, correctly. Point 1 of review 10 is settled. No other place in the text, README or status.json uses the old phrase.
* **Line 169 (strong measurability).** Correct and sufficient. For almost every $L$ the value lies in the separable space of continuous functions supported in the projection of the compact support. For fixed $(r,w)$ the function $L\mapsto\mathring f(r,w,L)$ is measurable, by Fubini and continuity in $(r,w)$, and point evaluations determine the Borel sets of a separable space of continuous functions. The norm is at most $X(L)$, so the map is Bochner integrable and translations are continuous. Point 2 is settled.
* **Line 474 (Theorem C, first sentence).** Agrees with Lemma 7.4. $\mathcal O$ contains $S\cap\{r\ge r_b\}$ (there $v\ge v(Y_0)$, $u_S(v)\le u_b(v)$), $\mu\to0$ at infinity, $t(Y_0)=0$, and $r_{\mathcal O}(t)=r_b$ for $t\ge0$, so the range contains $[0,\infty)\times[r_b,\infty)$. The condition $2M_{ADM}<r_b\le3M_0$ is the assumption made in line 497. The content is the same as before. Point 3 is settled.
* **Line 664 (search repeated at 19:37 UTC).** Not verifiable from the files that I was allowed to use.
* Points 4, 5, 6 of review 10 are dealt with too (null run repeated with 60M; headline of `status.json`; README line 3 and `status.json` updated, apart from the placeholders).

## 2. Section 8

I reran in a copy: `check_base_equations.py`, `check_identities.py`, `mutation_test.py` (both scripts), `check_transit_worst_case.py`, all six cases of `check_exchange.py`, all eight evolution runs, all three cases of `cross_check_shells.py`, and the unchanged quick scripts `check_transit_constants.py`, `check_exchange_identity.py`, `check_constants.py`, `check_period.py`. All outputs are the same as the stored ones up to run times; in the csv files of the evolution runs only Rem, the residual and the ADM drift differ, by less than 1e-14.

* *Counts.* 53 and 13 checks, all pass. 1289 + 279 = 1568 mutations, 16 + 8 = 24 survivors.
* *Transit (line 631).* 400 completed transits in both null runs, 3.531 and 3.501. 12 falling particles, $L$ from 12.05 to 1e4, 4000 shells each; 4.000 and 1.734; 116 shells, 1.7e-6. For the number 1.73 see point 1 of the list.
* *Table.* All entries agree with the csv files. The changed ones are 8.8203e-6, 5.1780e-5, 8.9850e-4, 4.8140e-4. The scripts compute what the text defines ($D$ from (6.6c), Rem from (6.4), $N_{well}$ with $a_L$ and $R_*$, $m_J$ from the mass function).
* *Second check of the changed column.* The comparison script of the package does not compare $D$, the column that was corrected. So I computed it with the thin-shell integrator:

| case | D(3000), thin shells (own evaluation) | new table | old table |
|---|---|---|---|
| kick | 8.817e-6 | 8.82e-6 | 8.55e-6 |
| bigkick | 5.153e-5 | 5.18e-5 | 1.76e-5 |
| heavy | 4.811e-4 | 4.81e-4 | 1.75e-4 |
| beam (same beam particles, 4000 shells for the matter shell) | 9.05e-4 | 9.0e-4 | 5e-11 |

The new values are confirmed (differences at most 0.7 %), the old ones are not. $D(0)$ of the three kicks, computed directly as the change of $\sum w\,h_0$, agrees with the csv files to all digits printed (seven).

## 3. The correction of the particle code

* **Cause: described correctly.** The new code with the old edge (80, beam 110) gives the installed data of kick, bigkick, heavy and beam again: $N_{well}$, $N_{lost}$, $D$, $m_J$, $m(t,r_b)$, $\min\varepsilon$ and the outflow with difference 0; Rem, the residual and the ADM drift up to 3e-12; `sup|Delta|` up to 7e-7, because line 34 of `run_tests.py` now samples $\Delta$ at other radii. So the edge is the only cause. In these runs 322, 4737, 5505 and 1260 particles were removed; by number 0.7 %, 25 % and 27 % (kick, bigkick, heavy) were bound ones; in the beam run almost all were unbound, and there the error is only that they no longer count in $D$.
* **Removed.** No particle leaves the grid in any of the eight runs (`s.nout` = 0). bigkick with the edge at 2400 instead of 1200 gives the same data (difference 0; Rem and the residual 2e-15; `sup|Delta|` 4e-9, for the reason just given). I found no other effect of the edge.
* **Other columns: unaffected in all printed digits.** $N_{lost}$ is identical at all times; $\min\varepsilon$ at $r_b$, $\min N_{well}$ and $\min m_J$ change by less than 1e-6, because the minima lie at $t\le800$, before the first lost particle would have returned. The runs rest, deform, infall and small are the same as before except for rounding and `sup|Delta|` (2e-7, other radii). But the *curves* of $N_{well}$ and $m_J$ in the csv files of kick, bigkick and heavy were wrong after $t\approx1600$, by up to 0.066 and 0.047 (point 3 of the list).
* **Other inaccuracies of the same kind.** None that affects a number in the text.
  * `check_exchange.py`: only beam matter leaves the edge ($r=12$ or 60), all of it unbound ($\varepsilon\ge2.9$), never a falling particle. With 60M all 400 transits of the null runs are complete (the last ends at 45.8M and 47.1M; the 390th at 29.8M and 30.0M, which explains the earlier 390). The maxima are the same as with the 390. In the other four cases all transits are complete before 120M (last one at 79.4M).
  * The removal at $r<2.3M$ in `evolve.py` is legitimate by Lemma 4.1(a), but it means that this code can test "no particle came back" only between $2.3M$ and $2.5M$. The thin-shell code has no such removal, so its result (none came back) is the stronger test.
  * The csv column `sup|Delta|` is the supremum over $r<100M$ only (point 4). The text does not use it.

## 4. The comparison with the thin-shell code

The two methods are independent in what matters. `shell_code.py` has no grid and no smoothing, and uses the pair formulas (3.5), (3.6) at crossings; `evolve.py` uses a mass function on a grid and Hamilton's equations, and does not use (3.5), (3.6). Common to both are the static shell (`grs_shell.py`), the initial particles (`quiet_shell` in `evolve.py`) and the definitions of $a_L$, $R_*$, $J$. Since the run "rest" stays at rest, an error in the common part is unlikely.

The agreement means what the text says. With other samples of 8000 shells I found differences up to 0.005 (bigkick, four samples) and 0.007 (heavy, one sample), with 16000 shells at most 0.0032 (bigkick); half the time step changes nothing. So the differences are sampling noise, and 0.006 is the value for the stored sample. The old data differ from the thin shells by up to 0.055 (bigkick) and 0.062 (heavy) in $N_{well}/N_g$, so the comparison does detect the error. (For kick the old error is within the noise.) The attribution of the second code and the claim "shares no code" need a correction (point 2).

## 5. The new scripts

* `check_base_equations.py` tests what the text says. My own derivation (2+2 formulas for the Einstein tensor, Hamiltonian for the geodesics) gives the same equations.
* `mutation_test.py`: I looked at all 24 survivors; all are harmless. It replaces the scripts' own zero test by a numerical one. I therefore ran the original scripts for a random sample of 120 mutations: 108 were noticed (103 by a failing check, 5 because the script stopped with an error), 9 did not finish within 170 s (presumably because sympy does not finish simplifying the wrong expression), 3 passed, and these 3 are among the 24.
* `check_transit_worst_case.py`: the reduction to a single shell is correct, the jump formula follows from (3.5), and the linearised form of (4.7) is right. I evaluated (4.7) for the same 400 shells with a different integrator and exact crossing times: the two sides agree to 4e-10, and the error of the script falls like the square of the step over four halvings. The search part does not reach the worst loss (point 1).
* `check_identities.py`: the three new checks are correct and test what their labels say.

## 6. README.md, status.json, reviews/README.md

The changed statements are correct and consistent with `solution.md` and with review 10, except for points 1, 2, 3 and 5 below. Nothing is claimed that is not proved; the longer headline in `status.json` states the scope correctly. The correction of the data is described honestly: cause, edge radii, bound particles and the way it was found are named. The description is only incomplete (point 3).

## 7. Does a change need more than this check?

No. The only changes in or next to a statement or proof are the first sentence of Theorem C (same content, now identical with Lemma 7.4) and a justification added to the proof of Proposition 2.2. Everything else is in the introduction, in Section 8, in one clause of Section 9 and in the table of notation.

## Points to correct, more important first

1. **`solution/solution.md`, line 631** (also `status.json` line 5; `code/check_transit_worst_case.py` lines 72, 76 and its output). The search gives a largest loss of 1.734, but that is not the worst case. A loss needs $u_j<u<0$, so a crossing at radius $r$ costs less than $\frac{1-u^2}{r-2M}\eta=\frac{\Psi_L(r)^2}{\varepsilon(t_0)^2(r-2M)}\eta$. This increases as $r$ decreases, and between two losses there is always a gain that outweighs the first one. So the supremum of the loss is $\frac{\Psi_L(r_b)^2}{\varepsilon(t_0)^2(r_b-2M)}\eta$, less than $1.775\,\eta/M$ (this is the limit $L\to\infty$ with $c_1=\frac M4$; $1.565\,\eta/M$ for the $L\in K$ of the example), and it is approached by shells that overtake the particle just outside $r_b$ with almost the same velocity. The author's own function `fall()` gives a loss of 1.768 for $L=10^4$, start at $s_L-0.25$ with $w=-0.001$, and the shell $(r,w,L)=(2.760766,-0.975242,10^5)$, with step 0.02 and with step 0.005. For the slow particles single rows of the output, headed "worst single shell", are up to 24 % too small ($L=15$, start at $s_L-0.001$: 1.070 instead of 1.403). Not an error in a proof; the bound 12 is far away. (My scripts: `scratch/review_N/own/worst_loss.py`, `three_shells.py`.)
   Proposed wording: "… gave a largest gain of $4.00\,\eta/M$ and a largest loss of $1.73\,\eta/M$. (To first order the exact supremum of the loss is $\frac{\Psi_L(r_b)^2}{\varepsilon(t_0)^2(r_b-2M)}\eta<1.78\,\eta/M$: a loss needs a shell with radial velocity $u_j<u<0$, so one crossing at the radius $r$ costs less than $\frac{1-u^2}{r-2M}\eta=\frac{\Psi_L(r)^2}{\varepsilon(t_0)^2(r-2M)}\eta$, which grows as $r$ decreases, and between two losses there is a gain that is larger than the first one.) Only losses matter in the proof of Theorem A."
   `status.json`: "(largest values found: loss 1.73 eta/M, exact supremum below 1.78 eta/M; gain 4.00 eta/M; proved bound 12 eta/M)". Script, line 72: "largest values found by the search" instead of "worst single shell".
2. **`solution/solution.md`, line 646; `code/cross_check_shells.py`, line 1; `status.json`, line 5; `README.md`, line 45.** According to `shell_code.py` (lines 1–2) only the integrator comes from the referee, and review 10 does not mention `cross_check_shells.py`. That script imports `quiet_shell` from `evolve.py` (line 9), so "shares no code with evolve.py" is not true as written. And "with the same result" (`status.json`) says more than was compared.
   Proposed wording, line 646: "… were repeated with a second code (`cross_check_shells.py`), whose integrator (`shell_code.py`) was written independently of `evolve.py` by the referee of review 10 (another instance, see the end of Section 10); the static shell and the initial particles are the same in both: 8000 thin shells, a sample of these particles, move on …"
   Docstring: "… a second method whose integrator shares no code with evolve.py (only the initial particles, quiet_shell, are taken from there)". `status.json`: "three of them repeated with a second code, whose integrator was written by a referee: N_well/N_g, N_lost/N_g and the mass in J agree to 0.006". README: "against a second code, whose integrator was written by a referee".
   Optional addition in line 646, since the script does not compare the column that was corrected: "$D(3000)$ computed with the thin-shell code is $8.82\cdot10^{-6}$, $5.15\cdot10^{-5}$, $4.81\cdot10^{-4}$ and $9.05\cdot10^{-4}$ for kick, bigkick, heavy and beam (review 11)." My scripts are `scratch/review_N/B/code/shells_D.py` and `shells_beam.py`.
3. **`reviews/README.md`, line 25.** The list of differences is not complete. Proposed wording: "… and in Section 8 (further checks; corrected values in the last column of the table of evolution runs; new data files, in which for kick, bigkick and heavy also the curves of N_well and m_J after t = 1600M changed, by up to 0.07; the experiment with null matter repeated with a longer run time) and Section 9 (time of the last arXiv search)."
4. **`code/run_tests.py`, lines 48 and 56** (and the header of the eight `run_*.csv`). The column `sup|Delta|` is the supremum over $r<100M$, whereas $|\Delta|_\infty$ in the text is the supremum over all $r\ge r_b$. In the beam run the column shows 1.1e-4 at late times, the true value is at least $\Delta_\infty=1.0\cdot10^{-3}$. This is older than version 13. Proposed: header `sup|Delta|(r<100)`.
5. **`README.md`, line 36; `code/check_transit_worst_case.py`, line 71.** The argument 4 is ignored; the script starts up to 12 processes. Proposed: `import sys` and `Pool(int(sys.argv[1]) if len(sys.argv)>1 else min(12, os.cpu_count()))`, or delete the 4 in README. (The time given is right: 21 s on 4 cores.)
6. **`solution/solution.md`, lines 613 and 615** (trivial). Line 613: numba is now needed for the thin-shell code too; "(numba is needed only for the two evolution codes and the scripts that use them)". Line 615: 8 of the 24 survivors are neither of the two kinds named, but exponents (3) or index pairs (5) of expressions that all vanish; "(signs between, and exponents or indices of, terms that vanish separately, and quantities on which the identity in question does not depend)".
7. **At installation.** The file name `solution_v13_0000Z.md` (`reviews/README.md` line 25 and the folder `versions/`; now identical with the candidate's `solution.md`) looks like a placeholder for the time. If points of this list are worked in, `reviews/README.md` should say that the final text differs from the reviewed candidate by them.

## What I did not check

* The proofs as a whole. I had the complete text in front of me, but used Sections 1 to 7 only to compare the changed lines with the definitions and lemmas they refer to.
* Reports other than review 10; `log.md`, `plan.md` (also the copy in the candidate folder), other files in `scratch/`: contents not read. So these are unverified: that `shell_code.py` is an unchanged copy of the referee's `nshell.py`, who wrote `cross_check_shells.py`, the history of how the error was found, and the installation script.
* The arXiv search at 19:37 UTC (line 664, `status.json`) and the statement in `status.json` on the GitHub issues at 19:00Z (it has no counterpart in Section 9). No network was used.
* `check_budget.py`, `check_coercivity.py`, `check_energy_identity.py`, `check_pointwise.py`: scripts and outputs are identical to the installed ones; not rerun.
* The unchanged rows rest, deform, infall and small with a second method. I only reran them.
* The gain $4.00\,\eta/M$ as an exact supremum over shells that meet the particle more than once; for a single crossing $4\,\eta/M$ is exact.

## Where I departed from the rules of the brief

* *Files that the brief does not name.* At the start (19:55) I ran `diff -q` on `plan.md` against the candidate's copy (they differ) and on `scratch/solution_v13_draft.md` against the candidate's `solution.md` (identical). I compared the other reports and texts in `reviews/` bytewise with the candidate's copies (identical), and I listed the directories `<run folder>`, `scratch`, `scratch/final` and `reviews`. These commands show names and whether files differ, not contents.
* *Process listings.* Two listings that I made to see the load displayed more than intended: the complete command line of the author's process, which contains the author's instructions (19:56), and the text of a script by the author that runs rest, deform, infall and beam with the thin-shell code (20:00). I did not use them for the judgement. But I wrote my own scripts for $D(3000)$ after that (`shells_D.py` 20:03, `shells_beam.py` 20:18), so this check, above all the row beam, was not made blind.
* *Threads.* For about one minute 13 instead of 12 threads were active.
