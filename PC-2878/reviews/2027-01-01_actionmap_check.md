> **Header note (added for the submission).** This is the report of a checker of the action map of the run: a subagent
> of the run, of the same model as the author (Claude Opus 5.6), with a fresh context and a brief written by the run; it
> is not an independent review. The report is unchanged below the line, except that the container path of the run folder
> is removed (`../EDITS.md`). Line numbers and versions in it refer to the files as they were when it was written; what
> it asked for was done by the run afterwards, as `../log.md` records. Its working folder (`reviews/scratch_*/`) is not
> included; its session record is in `../trace/subagents/` (see `README.md` in this folder). Folders and files of the
> run that it names (for instance `archive/`, `sources/`, `next_rev/`, the top-level `independent/`,
> `reviews/scratch_*/` and `solution/novelty.md`) are not included (`../EDITS.md`, section 6).

---

# Check of the corrected action map and of the passages changed after `2027-01-01_credits4_check.md`

Reviewer: AI agent with a fresh context. Scope: only what changed between `solution/` (released) and `next_rev/` (working copy), and the drafts of README and `status.json`. Not in scope: the proof.

- Start: 2027-01-01 16:02:25 UTC. End: 16:40:25 UTC.
- My programs and outputs: `reviews/scratch_actionmap/own/` (own programs) and `reviews/scratch_actionmap/copy/` (copies of the package's programs, run or modified there). `own/out4` and four empty files in `own/out` are from runs that failed or that I stopped; they were repeated in `own/out5` and `own/out2`. I changed no existing file.
- SHA-256 of the files as I read them (16:02:45 UTC; the same at 16:40:25 UTC):

  - `next_rev/solution.md` `37f4de669443190a072cfd4326c126b70217b5a2ac0c0f193eda2038160df562`
  - `next_rev/novelty.md` `58a3242b0319c366881b8638ebfd5a8cafe81e5376376981e4f549082215ea2c`
  - `next_rev/solution.html` `608eef2ac4d3b82ab01dc665e97285ad37ce4b6cb0cb385c11f7ef01b01083da`
  - `next_rev/solution.pdf` `61513644444a5a7b89271a2e7391b61f2d3d46557bf2cd7fe1e9f1120f1126ad`
  - `next_rev/code/num/actionmap.py` `06b5986b168a28ff74a417eedb35d34dce382b4a9d288d1ca196426b93e8e091`
  - `next_rev/code/num/run_actionmap.sh` `cfa1af579815b606db02d4f5a599c9265fbed681afa8758acfdfdc7a251dc401`
  - `next_rev/code/num/kepler_check.py` `f2b60eff0796c733ad011fdcb6db897ec792e2985b8ed6617f13ba59f43d601e`
  - `next_rev/code/reproduce.sh` `a7bdcca6034a931a53b194459de202c6d7fa0cb83e6ae62b820342448a0f5edd`
  - `next_rev/data/actionmap_all.txt` `88b286606e8948b308a483da126cf558928d5ef5063d8b246446b540a0b2615e`
  - `next_rev/data/kepler_check.txt` `b48176d8c48c802614741e6f7d7e68cfd0d5c1b1b99d7d6a5eef4836e0ca54cf`
  - `next_rev/data/evidence.png` `5336a365b66a8bc0ba63d3ed9ec97f32dd0b57e532cf6fc80921c92f043b14a5`
  - `next_rev/data/SHA256SUMS` `bfdbb4003094051bfa4bb16a9760685c95e9eee4718aa28997b44a2041e9106f`
  - `solution/solution.md` `9a34aa5b1ad85498e8137dcd566db84a1d1e8dc047f7ce8b3ac9b42cc30886c2`
  - `solution/novelty.md` `9185849e7767f444609aa428ab606074edb4437b871c587986a3d6bfd7549799`
  - `reviews/scratch_actionmap/README_draft.md` `455620c8c5aae096716e08b713c18990abae337d9c8685a96a5b474d00dbb698`
  - `reviews/scratch_actionmap/status_draft.json` `4e5dc3951cedd9ba61f69d1b10c169ddb1f6c00e788fcca75284d444b46ea4b9`
  - `README.md` `2eeb0ff69787328bcd16dd46e53c0fd917a37e36959ecba9bd66f466e38f4be0`
  - `status.json` `e606a3c1ddaef7b072367e5630d143993b390a58e950d1e3b92fc40533e8b152`
  - `log.md` `52f338cc90818d01454e3a81a2ad1ea5092dd20198b8499d08b6f271fbe823f5`
  - `plan.md` `bdcafcf1d61b9f0ab0e54bce76222b34bfc42d9bb680e50b93bd4fca442f4b0a`

## Verdict

**The changes are right in substance.** I found no error in the mathematics, no false statement about a source, no wrong action or linking number in the table, and no formula, proof program or proof log that differs from the released version. A search with my own program at all 84 parameter points, which does not assume symmetry, confirms the statement of the theorem numerically: B is the lowest closed orbit everywhere, and no orbit has action <= lk\*action(B).

**Three things should be corrected before the release.** (1) The new table is silently cut after nine lines per parameter point; at two points near mu = 1 it lacks 14 orbits with action between 1.79 and 1.90 action(B), two of which the released table had. They contradict nothing. (2) `status_draft.json`, a comment in `run_actionmap.sh` and `plan.md` speak of two orbits that the old scan had missed; there are four. (3) `kepler_check.py` notices less than its docstring suggests; for example it accepts a false orbit below B, and it would have accepted the released table with its missing orbit. Two smaller corrections of wording (problems 4 and 5) should be made as well.

| no. | place | kind |
|---|---|---|
| 1 | `code/num/actionmap.py` l. 125, `data/actionmap_all.txt`, `solution.md` l. 333 | error (omission) in a table that is not part of the proof |
| 2 | `status_draft.json` l. 5, `run_actionmap.sh` l. 3, `plan.md` l. 72 | error: two instead of four |
| 3 | `code/num/kepler_check.py` l. 7, 43–49 | weak test, docstring too broad |
| 4 | `solution.md` l. 313 | small inexactness |
| 5 | `solution.md` l. 312, README draft l. 37 | update |
| 6 | several | taste only |

If the wordings and code changes below are used as they stand, no further check is needed, except that the new table has to be compared with the expected one named under problem 1.

## Problems, in order of importance

### 1. The table is cut after nine lines, and 14 orbits of low action are missing (error, numerics only)

**Place.** `next_rev/code/num/actionmap.py` l. 125, `for q in r['res'][:9]:`. The docstring says "the action of B and of every other low-action closed orbit found on L". Neither it nor the table nor §10 mentions the limit.

**What is missing.** At 82 of the 84 points the table contains exactly the orbits with lk = 1 and action < 2.05 action(B) that I found. At the other two these are missing (all have lk = 1; numbers are action/action(B)):

- mu = 0.999, k = 1.0001 k_c: 1.7933834. **The released table has this orbit**; in the new one it was pushed out by the newly found 1.7321148.
- mu = 0.9999, k = 1.0001 k_c: 1.8633883 (**also in the released table**), 1.8637283, 1.8751481, 1.8760571, 1.8827923, 1.8831522, 1.8874018, 1.8882669, 1.8903315, 1.8905235, 1.8915540, 1.8919919, 1.8920408 (the direct orbit).

Thirteen of them were found by the author's search and not printed (I ran the program without the limit). The fourteenth, 1.8760571, is not found with 6000 starting points on each circle, but it is found with 12,000. The double cover of B is cut off at both points, too.

At mu = 0.9999, k = 1.0001 k_c the complete list has 21 orbits. That is what the formulas of the rotating Kepler problem predict below 2.05 action(B): ten families gamma_{m,n}, namely (3,1), (2,1), (5,3), (3,2), (7,5), (4,3), (9,7), (5,4), (11,9), (6,5), with two orbits each, and the direct orbit. At mu = 0.999, k = 1.0001 k_c the complete list has nine orbits: the first four of these families with two orbits each, and the direct orbit (1.7933834). Nothing is left over on either side.

**Consequence.** None for the theorem or for the numbers in §10: B is the lowest, and the second lowest orbits do not change. But the new table, which was made to close a gap, has lost two orbits, and the log mentions only the gains.

**Proposal (a), preferred: make the table again.** In `actionmap.py` l. 125 write `for q in r['res']:`. In `run_actionmap.sh` l. 6 write `12000` instead of `6000`, and change the comment (see problem 2). In `solution.md` l. 333 write "12000 points" instead of "6000 points". I have run exactly this at all 84 points (about 7 minutes with 10 processes): the 14 orbits above and the double cover of B at the two points are added, the other 82 blocks keep the same orbits, and nothing is lost. With 20,000, 30,000 and 60,000 points there are no more at (0.9999, 1.0001). My result is `reviews/scratch_actionmap/copy/table_12000.txt` (SHA-256 `c53e41799835cff3684dd76e0e27b8fddf9a3d10d6ab23f47626ab3cbbddddb6`); the new table should be identical with it. It has 140 orbits other than B (126 with lk = 1, 14 with lk = 2) instead of 126, and the same second lowest orbits. The figure and part (2) of `kepler_check.txt` stay byte-identical (tested). The sentence "recomputed with the final files, 15:55 to 16:02 UTC" in README l. 88 and `status.json` l. 5 must then be renewed, and the running times in README l. 85 and `reproduce.sh` l. 6 should be checked.

**Proposal (b), without a new run.** Docstring of `actionmap.py`, after the first sentence: "At most the nine orbits of least action are printed (B and its double cover included)." `solution.md` l. 333, after "which need no symmetry": "; at most nine orbits are listed for each parameter point".

In both cases the next log entry should say that 1.7933834 and 1.8633883 had dropped out of the table, and that the scan with 6000 points still misses 1.8760571.

### 2. Four orbits had been missed, not two (error)

The new table has four orbits that the released one did not have, at three parameter points: 1.5458359 and 1.5462235 (mu = 0.999, k = 1.02 k_c), 1.7321148 (0.999, 1.0001) and 1.7545765 (0.9999, 1.0001). The log entry of 15:55 UTC says this correctly. Three other places do not:

- `status_draft.json` l. 5: replace "with a finer scan, which found two orbits that the old one had missed near mu=1," by "with a finer scan, which found four orbits that the old one had missed at three parameter points near mu=1 (all with action > 1.54*action(B)),".
- `run_actionmap.sh` l. 3: replace the sentence in brackets by "(With 600 points four orbits near mu = 1 were missed: mu = 0.999, k = 1.02 k_c, 1.5458 and 1.5462 times the action of B; mu = 0.999, k = 1.0001 k_c, 1.7321 times; mu = 0.9999, k = 1.0001 k_c, 1.7546 times.)" With proposal 1 (a) add: "With 6000 points one more is missed: mu = 0.9999, k = 1.0001 k_c, 1.8761 times."
- `plan.md` l. 72: "the scan missed two orbits near mu = 1" should be "the scan missed four orbits near mu = 1".

### 3. `kepler_check.py` notices less than it seems to (weak test, docstring too broad)

Part (1), the inequality at 400 energies, is right. Part (2) only looks whether each of the (at most five) lowest orbits of the formulas has at least one partner in the map, with the right linking number. I planted ten errors in the table and also tried the released table (`copy/code/num/plant3.py`):

| planted error (mu = 0.9999) | present script | with the change below |
|---|---|---|
| false orbit added, 1.3 action(B) | not noticed | noticed |
| false orbit added, 0.5 action(B), that is, below B | not noticed | noticed |
| k = 1.02 k_c: everything above B removed | not noticed | noticed |
| one orbit of a pair removed (1.7545765) | not noticed | noticed |
| the second orbit of all pairs removed | not noticed | noticed |
| action wrong by 0.0015 | not noticed (limit 2e-3) | noticed |
| action wrong by 0.0008 | not noticed | not noticed (the natural difference is up to 0.0007) |
| both orbits of a pair removed; direct orbit removed; wrong linking number | noticed | noticed |
| the released table (1.7545765 missing; its lines for B brought into the new format) | not noticed | noticed |
| no error: the present table; the table without the limit of nine lines | status 0 | status 0 |

The third error passes because `top` is the largest action in the block, so an empty block has nothing to compare with. Only the largest mu is tested, so the three orbits that the released table lacked at mu = 0.999 are outside the range of the script. The line before the last shows that the script, as it is, would not have found the fault in the released table at mu = 0.9999. Also, the exit status allows 2e-3, while `solution.md` l. 334 says "below 10^{-3}" (true: the largest difference is 0.00068).

The log entry of 15:55 UTC says that three planted errors, "an orbit missing, a wrong linking number, a wrong action", are noticed. That holds only if both orbits of a pair are missing and if the action is wrong by more than 0.002; the next entry should say so.

**Proposed code** (tested, `copy/code/num/kepler_check_new2.py`; the output for the present table does not change). Replace l. 43 by

```python
    print(f"k/k_c = {r}"); top = max(v for v, _ in M) if len(M) >= 9 else 2.049       # the map goes up to 2.05 action(B) and lists at most nine orbits
    F = [1.0, 2.0]+[float(j*q) for _, q, _ in orbits(k*k/8-2/k, 60, True) for j in (1, 2)]
    for v, l in M:                                              # nothing in the map that the formulas do not give
        if min(abs(v-q) for q in F) > 2e-3: worst = 9; print(f"    map: {v:.7f} lk={l}    not in the formulas")
```

after the line that ends with `default=9); worst = max(worst, d)` insert

```python
        if len(C) != (2 if name[0] == "g" else 1): worst = 9    # a torus of closed orbits breaks up into two orbits
```

and in the last line write `sys.exit(worst > 1e-3)`. If the limit of nine lines goes (proposal 1 (a)), write simply `top = 2.049` with the comment "the map goes up to 2.05 action(B)" (tested as well, with the complete table).

**Proposed docstring of (2):** "(2) comparison with the numerical action map at the largest mu: at each energy the (at most five) lowest orbits that the formulas give up to 2.05 action(B) must be in the map, with the same linking number, each gamma_{m,n} as two orbits; and every orbit of the map must be in the formulas." If the code is not changed: "(2) at each energy the (at most five) lowest orbits that the formulas give, up to the largest action in the map, must be in the map at least once, with the same linking number; orbits of the map that are not in the formulas are not noticed."

### 4. `solution.md` l. 313: "only its scripts are stored" (small inexactness)

`archive/cold_read/` now also holds outputs (`formulas_check.txt`, `theorem4_prec100.log`), and the same item names the second one. Write: "(not an independent check; only its scripts and their outputs are stored, in `../archive/cold_read/`)".

### 5. Updates on this report

- `solution.md` l. 312, end. The sentence on `2027-01-01_credits4_check.md` is true, but three statements came into §11 after that report, and the item on the action map was rewritten. Add: "Three statements that were added to §11 after that (the linking numbers in the rotating Kepler problem, Theorem 3.6 of arXiv:2407.19159 in this limit, Corollary 2.7 of arXiv:2606.12912) and the item on the action map were checked by another agent (`../reviews/2027-01-01_actionmap_check.md`: no error in them; an independent search for closed orbits at the 84 parameter points agrees with the theorem)."
- README draft l. 37. After "its scripts and the passages changed last" add: ": no error in the mathematics and no false credit; an independent search at all 84 parameter points found no closed orbit with action <= lk(gamma,B)\*action(B); the table lacked 14 orbits with action above 1.79 action(B) at two points near mu = 1, and the script that compares it with the Kepler problem was too weak (both corrected)". Keep "(both corrected)" only if it is so.
- `status_draft.json` l. 5: after "(2027-01-01_actionmap_check.md" add ": no error in the mathematics, no false credit; an independent search at the 84 points found no closed orbit with action <= lk*action(B); the table lacked 14 orbits above 1.79*action(B) and the script that tests it was too weak, both corrected". The field `updated` still has the time 15:13:20 and must be renewed.
- `solution.html`, `solution.pdf` and the list of checksums have to be made again after these changes.

### 6. Matters of taste (no error)

- `solution.md` l. 373: "In Lee's notation the energy is -a". Lee writes -c for the energy and k, l for the numbers of turns (c and k have other meanings in the text). "In Lee's notation, with a, m, n for his c, k, l, the energy is -a" would help a reader who compares. The docstring of `kepler_check.py` could say the same.
- `solution.md` l. 374 uses E for the eccentric anomaly; in §0 E is the energy. The text says so where it is used, so there is no error.
- `solution.md` l. 333: "6000 points on each of the two circles". The program takes 6000 points on one half of each circle; the other half is its image under (Z,w) -> (-Z,-w), so nothing is lost.
- An optional sentence for l. 333: "The search without symmetry is weak close to the critical energy: at k = 1.0001 k_c Newton's method met only 14 of the 50 listed orbits with lk = 1. Another agent therefore searched for the orbits with lk = 1 by the first return map to a page {arg W_\* = const}, which needs no symmetry, and found the same ones (`../reviews/2027-01-01_actionmap_check.md`)." (The numbers are those of the new table of proposal 1 (a); in the present table it is 14 of 36.)
- `novelty.md`, item "The limits": "that all indices are at least 3 there is in arXiv:2606.12912" holds for the contractible orbits (Corollary 2.7); on S^3 this is no restriction. Adding "(Corollary 2.7)" would be enough.

## What I checked without finding a problem

### A. Action map: my own search

Programs: `own/flow.py` (field, flow, B, W_\* and pages, written from (1.1) and §1 of the text only; order 8, fixed step), `own/search.py`, `own/search_nt2.py`, `own/page_fine.py`. The self test compares the field with numerical derivatives of K (differences about 1e-11); action(B) agrees with the table in all eight digits at all 84 points.

Method. The angle arg W_\* increases along the flow at every point that I computed (smallest speed 0.0206\*k/4 at the 84 points). So every closed orbit with lk(gamma,B) = n meets a page {arg W_\* = const} exactly n times, and the orbits with lk = 1, symmetric or not, are the fixed points of the first return map of a page, which is a disc. I searched this disc with a grid of cells, excluded cells by an estimated Lipschitz constant, and started Newton's method in every cell that was left. In addition I searched for symmetric orbits with lk = 1 and 2 as zeros of a function of one variable.

- **All 84 points, lk = 1, action < 2.05 action(B):** the same orbits as in the table at 82 points, with ratios equal in all seven digits and the same linking numbers; the 14 more of problem 1 at the other two. No non-symmetric orbit with lk = 1 in this range. Smallest value of action/action(B) - lk: 0.0103.
- **The two points of problem 1 with a finer grid** (0.004, divided once, instead of 0.01). Newton's method started in 4947 and 6722 cells and reached 8 of the 9 orbits at (0.999, 1.0001) and 16 of the 21 at (0.9999, 1.0001), and no other orbit. The rest was found by the symmetric search. So a non-symmetric orbit with a very small region of convergence cannot be excluded there by my search alone; but the number of orbits is the one that the formulas predict.
- **Five points still closer to the critical energy** (k/k_c - 1 = 1e-6 at mu = 0.003, 0.2, 0.5, 0.97; 1e-5 at mu = 1e-5): one or three orbits with lk = 1 each, the lowest at 1.2496 action(B).
- **lk = 2, action < 2.05 action(B), no symmetry assumed, at 12 points** (k = 1.0001 k_c with mu = 0, 0.01, 0.1, 0.5, 0.9, 0.99; (0.95, 1.02), (0.0001, 1.1), (0.5, 1.1), (0.9999, 1.3), (0.7, 1.7), (0.05, 2.5)): none except the double cover of the direct orbit at (0.05, 2.5), 2.0207552, which the table has.
- **Against Newton's equations.** Orbits at (0.999, 1.02), (0.99, 1.0001), (0.001, 1.0001), (0.5, 1.0001) were integrated in physical coordinates in the rotating frame with another integrator (`own/physical.py`): they close, and their actions are those of the table.

### B. Action map: the program and the statements about it

- **Can it list something that is no closed orbit on L?** No. Newton's results are accepted only if the orbit closes and K = 0 within 1e-9. Symmetric orbits are zeros found by bisection, and a zero of the crossing value gives a closed orbit by symmetry. R < R_L is tested along the orbit. Orbits whose actions agree within 1e-6 action(B) are listed once, for instance an orbit and its image under a symmetry; I found no case in which this hides an orbit with another action.
- **Is a true orbit dropped by `if Rm>=RL`?** No: on {K = 0} the set R = R_L is empty below the critical energy (Lemma 1(a)), so a closed orbit lies entirely inside or outside. At k = 1.0001 k_c the whole component L has R < 0.9893 R_L, so rounding cannot matter either.
- **The dropped orbits.** I repeated Newton's method with the author's random numbers at all 84 points and looked at what is dropped: seven orbits, at (0.05, 1.0001), (0.1, 1.02), (0.3, 1.0001), (0.3, 1.02), (0.5, 1.0001), (0.7, 1.0001), (0.999, 1.0001), with 5.8197, 3.3291, 1.1966, 1.1870, 0.6362, 0.3431, 0.0044 times action(B). All have R > R_L everywhere, linking number 0 and one turn around the other primary. Five are below 2.05 and three below 1, as the log says.
- **Action and linking number.** Compared with my values (A) and, at mu = 0.9999, with the formulas. Right.
- **What the search can miss:** non-symmetric orbits whose region of convergence is small (400 starts; near the critical energy Newton's method met only 14 of 36 known orbits with lk = 1, and only B at (0.99, 1.02), (0.999, 1.0001), (0.9999, 1.0001), (0.9999, 1.02)); pairs of symmetric orbits between two neighbouring starting points (1.8760571 is an example); and all orbits after the ninth. §10 speaks of a "numerical search" and of the second lowest orbit "that was found", so it does not claim too much.
- **Statements in §10 and in the log about the table.** True: 84 points; B lowest everywhere; 126 listed orbits other than B, 112 with lk = 1 and 14 with lk = 2, all with action > lk\*action(B); the second lowest is symmetric with lk = 1 and lies between 1.0103014 (mu = 0.1, k = 2.5 k_c) and 1.6169497 (mu = 0.9999, k = 1.0001 k_c); (ratio - 1)\*k^3 is between 16.33 and 16.53 at k = 2.5 k_c; the four values 1.6170, 1.7542, 1.8129, 1.8445 at mu = 0.9999; largest difference 0.00068.
- **Repeatability.** The blocks (0.5, 1.0001) and (0.01, 1.0001), computed again with another instruction set of OpenBLAS, are identical. With 12,000 instead of 6000 scan points and without the limit of nine lines, the program gives the same orbits at 82 points and only adds the 14 of problem 1 at the other two.
- **Figure.** `figure.py` run again with the new table: byte-identical with `next_rev/data/evidence.png`.
- **`kepler_check.py`.** Run again: output identical. Its formulas, the parity rule and the linking numbers are right. I confirmed part (1), 387,000 orbits, with a program of my own.
- **`reproduce.sh`.** Only the `tables` part and a comment differ from the released file; the logic is right (it fails if a table differs or a script returns an error).

### C. `solution.md` against the sources

Theorem numbers were counted from the LaTeX files. All statements are right:

- arXiv:1510.07248: §3 (formulas), Theorem D, Corollary 6.3 and the text after it, the end of §2 ("challenging problem"), the end of §6 (guess without evidence), Corollary 7.1.
- arXiv:1201.2032: Theorem 1.1, Corollary 7.2 and its proof (covering number and parity rule).
- arXiv:2407.19159, Theorem 3.6: on the Levi-Civita surface, symmetric orbits, mu from 0 to 1e-5, Jacobi energy c from 1.62 to 2.1. Its mu = 0 is the rotating Kepler problem, so the sentence on the energies between -2.1 and -1.62 is right.
- arXiv:2606.12912 (version 1), Corollary 2.7: title, authors and content right, critical energy included.
- arXiv:2005.12046, Remark 1.6; arXiv:1804.03844, Observation 11; the DOI of the book of Frauenfelder and van Koert, and that it cites Lee.

**The Kepler paragraph**, derived by hand: range of existence, actions, their limit, parity rule, 4 pi L_R, the direct orbit, the linking numbers (m-n)/2 and m-n, and the derivation in one sentence are right. In detail: along gamma_{m,n} the term alpha\*exp(i(E-t)/2) gains the argument pi(m-n) because E grows by 2 pi m and t by 2 pi n; on S^3 the orbit closes after one such turn if m-n is even and after two if it is odd; and alpha is a function of (Z,w) that vanishes exactly on B, with rank two. `own/kepler_own.py` confirms it for 240 explicit orbits at six energies: linking number from two different windings, action equal to Lee's within 6e-14, inequality true.

"Not checked", the list of references and "Named above, but not opened" agree with each other.

### D. `novelty.md`, README draft, `status_draft.json`

True and consistent with each other and with the text, except for problems 2 and 5: the five works that were not opened, the numbers of queries, the sizes of the folders, the times of the last run of the tables, and what is known in the two limits. `status_draft.json` is valid JSON.

### E. Nothing else has changed

- All 58 displayed formulas of `solution/solution.md` are in `next_rev/solution.md`, unchanged and in the same order. Only lines of §10, §11 and the references differ.
- Files that differ: `solution.md`, `.html`, `.pdf`, `novelty.md`, `actionmap.py`, `run_actionmap.sh`, `reproduce.sh`, `actionmap_all.txt`. New: `kepler_check.py`, `kepler_check.txt`. No proof program and no log of the proof differs. The 99 checksums of `solution/data/SHA256SUMS` are right for `solution/`.
- HTML and PDF contain the new passages.

## What I did not check

- The proof and its programs.
- Orbits with lk >= 3, and lk = 2 without symmetry at the other 72 points.
- My search is numerical as well: cells are excluded with an estimated, not a proved, Lipschitz constant.
- A complete run of `./reproduce.sh tables`; I rely on the author's run of 15:55–16:02 UTC and on the parts that I repeated.
- The layout of the PDF page by page, and literature outside the stored files (no network).
