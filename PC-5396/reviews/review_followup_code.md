# Follow-up review of verifier, code and data (fresh-context referee)

Written 2026-12-31, 08:47-09:10 UTC. Reviewed version (md5): `solution.md` 330c16c6, `verify.py` da87534d, `second_proof.py` 1727aa27, `classification.json` dd2f2c63, `classification.csv` 67c15bfd, `inequalities.json` f5b5ea6e, `handproofs.json` 833ba25e, `violations.json` d2fc95ce, `README.md` 9ab9ff78. `solution/` did not change while I worked. My scripts and logs are in `work/review_followup_code/`.

## Verdict

**No error found: the data and the verifier support the claim "full solution".**

* All certificates, all counts in the tables and all 183 relations are correct by my own code.
* I could not make `verify.py` accept a false inequality, certificate, status, vector or orbit list.
* The list of extreme rays is complete by my own computation, without Normaliz.
* `second_proof.py` certifies exactly what section 5.5 displays.

The problems below do not touch the result. Five sentences are not true as written (problems 3-7). In some places a wrong *number or label* would not be noticed (problems 1, 2, 3, 8). All of these numbers and labels are correct at present; I compared them.

## Problems, by severity

### Places where something wrong would pass, and statements that are not true as written

1. **Type numbers in `classification.json` are not tied to anything.** Section 8 says that `enum/map_catalogue.py` checks the type numbers. That program checks only `enum/type_numbers.txt` against the catalogue. No program compares `classification.json` with `type_numbers.txt`.
   * Test: I swapped the numbers 277 and 1298 in the JSON and the CSV file. `verify.py` says "ALL CHECKS PASSED". `map_catalogue.py` and the six other scripts I ran on that copy also end without an error.
   * `verify.py` also accepts that the "modular" label moves to another orbit with h(N)=1, because it only asks for `max(h)==1`.
   * The present numbers are right: all 1,319 agree with the catalogue file (`own_types.py`). This matters because the new claim is stated through the numbers 333, 419, 612, 1313.
   * Fix (tested; it accepts the original and rejects the swapped copy), in `check_claim`:
     `num=[l.split() for l in open(os.path.join(HERE,'enum','type_numbers.txt')) if l[0]!='#']; need([(e['id'],e['bbs']) for e in cls]==[(int(a),None if b=='-' else int(b)) for a,b in num],'type numbers')`

2. **The list "It does not check" in section 8 is too short.** `verify.py` never compares the tables and lists printed in `solution.md` with the data. The following changes of the text all give "ALL CHECKS PASSED":
   * "1,181" to "1,180" and "139" to "140" in the table of section 1;
   * "(ii) it is entropic" to "(ii) it is not entropic" in the theorem;
   * F(5, 1, 4, 3, 2) to F(1, 5, 4, 3, 2) in the row of type 333;
   * the row of type 1313 deleted;
   * type 88 deleted from the GF(2) list in section 3;
   * a false formula in normal font (not code font) added to 5.3.

   The present text is right; I compared all of it. Fix: add to the list "the tables and numbers printed in this text, statements outside code font, and whether each step follows from the ones named". Better: let `verify.py` read the table of section 6 and the lists of section 3. My `own_data_check.py`, part 5, does this in about 20 lines.

3. **`extra_checks.sh`: "ok" does not mean that the number in the text was confirmed.** It only means "no exception". `dual_check.py` (672), `four_variables.py`, `rule_i2.py` (11 types, 5 types), `one_copy.py` (1,165 and 16) and `mmrv.py` (1,155, 1,156, type 729) only print their numbers. With the swapped copy of problem 1, `rule_i2.py` prints 10 types instead of 11 and still ends without an error. `adjacency_check.py` tests completeness, but only prints 383,289 and 74,779.
   * Also, section 8 says that the script "runs the remaining checks quoted in this text". It does not run `map_catalogue.py`.
   * Fix: assert the quoted numbers in these scripts. Say that `map_catalogue.py` needs the third-party file and is run by `reproduce.sh` with a third argument.

4. **Section 8: "Run on 2026-12-31, it gave the same files."** Not literally true. `enum/rays_dd.txt` has another row order in every run, because it depends on the threads. The four copies in the workspace (`solution/`, `work/repro`, `work/rebuild_n1`, my rebuild) have four different checksums. As a set of rows it is the same. All other data files are byte-identical in my run. `status.json` has the same sentence ("gives identical files"). Fix: "the same files, up to the order of the rows in `enum/rays_dd.txt`", or sort that file.

5. **Section 8, data formats: "labels 1..5 are the variables A..E in the inequalities, and copies get the next numbers".** Wrong for ZY, E1 and E2. They have four variables, so label 5 (and 6) is a copy there, not E. Fix: "labels 1..n are the original variables, n=`variables` (4 for ZY, E1, E2; 5 for J, F, C)".

6. **Section 8, data formats, other entries.**
   * `violations.json` is not "for each orbit and inequality". The 1,155 orbits excluded by ZY have only ZY. The stored instance is the simplest violated one; its `value` differs from the minimum in 78 entries. `S`=0,…,0 means that there is no violated instance.
   * `handproofs.json`: not said that `identity: true` marks an entry without certificate, and that for an equation the certificate is for right side minus left side.

7. **Docstring of `enum/adjacency_check.py`, item (2).** It says that double counting "would fail if a local computation had missed or invented a neighbour". A missed neighbour *outside the list* would not be noticed. That is the case that matters for completeness. It is covered by a second program for the local cones: the first-round reviewer's, and now mine (383,289 neighbours, none outside the list). Fix the docstring, and name the second program in section 2, not only in section 8.

8. **Small unchecked places.** Wrong entries here pass: the header line of the CSV file, the field `text` in `inequalities.json`, all of `violations.json`. `verify.py` takes the *first* formula of a subsection as the statement; it does not test that this is the formula after "**F.**" (another true statement could be displayed there). `second_proof.py` has the groups that define W and V built in; it does not read them from the text. All of this agrees at present.

### Matters of taste

9. "183 relations" counts relations with j, U or Y twice (j=1 and j=2). The text displays 133 different ones. Say so once.
10. README: "exact check of all certificates and proofs". Better: "of all certificates and of every relation displayed in the proofs".
11. Output line "no four-variable inequality excludes the types …". The program shows only that all Ingleton expressions are ≥ 0. The rest is a cited fact (section 6). Better: "… (given the fact cited in section 6)".
12. In the self test, changed formulas are rejected by comparing strings, so this says little about the mathematics. My stronger control changes the text and the certificate file together: 1,128 changes, 87 not readable, 926 rejected by the exact check, 115 accepted. All 115 are true statements ("=" replaced by "≤" or "≥", and one identity).
13. Running time of the self test: 10 s in the docstring, 15 s in the text, 11 s measured. The versions of the packages are not recorded. My identical rebuild used Python 3.12.16, numpy 2.2.6, scipy 1.15.3, highspy 1.16.1, PyNormaliz 2.24, ziglang 0.17.1.
14. Section 8 says that the reviewers checked "all displayed relations". That was the first version (184 relations). This report covers the present version.

## What "ALL CHECKS PASSED" shows

Assume Lemmas 1-3, the fact "rank function over GF(p) gives an entropic ray" (section 3), and completeness of the list. Then the output proves the theorem and the numbers 139 / 1,181 / 0:

* the 1,320 vectors span extreme rays, and their orbits are disjoint, have 117,983 elements and equal both ray files;
* 139 of them are rank functions of the stored subspaces;
* the other 1,181 violate an inequality that follows from Shannon's inequalities and the equalities of Lemma 3.

Lemma 4 is not needed for this; only the written proofs use it. For 5.2-5.4 the output shows that every displayed relation is true for the copies defined there. It does not show that a step follows for the reason given. It shows nothing about type numbers, section 5.5 or the printed tables. The output and section 8 claim no more than this, apart from problems 1, 2, 10 and 11.

## Problems of review_data.md: fixed?

| problem | state |
|---|---|
| 1 undecided orbits accepted | fixed (tested) |
| 2 "every displayed step" | fixed: every relation in code font is read and checked (tested) |
| 3 contraction sentence | fixed, removed |
| 4 missing second certificates | fixed, 21, all correct; the number 21 itself is not asserted |
| 5 completeness undersold | fixed, but see problem 7 |
| 6 type numbers | **partly**: see problem 1 |
| 7 CSV, list of statements, S_i and K | fixed; header line not compared |
| 8 third argument of `reproduce.sh` | fixed: relative path works, a missing file is reported at once, type numbers no longer need the catalogue |
| 9 formats | fixed, but see problems 5 and 6 |
| 10 binaries | fixed |
| 11 fields | fixed |
| 12 docstring, self-test wording | fixed (self test now covers both certificate files); time see problem 13 |
| 13 folder changed | not applicable now |

## What I checked and how

**1. `verify.py`, read completely.**

* *Copy rules.* For all six copy structures I compared its rules "iso" and "ind" with my own statement of Lemma 3, for all pairs of sets and all sets. They are the same, also for the nested step of C: independence is from all variables that exist before the step, exchange only inside G∪A₀…A_k. Every permitted equality holds on a random distribution built by my own code (`rules_fuzz.py`).
* *Reading of the proofs.* My own reader (tokens, named variables) gives the same 183 relations in the same order. I typed 18 long formulas by hand from the text (27 with j=1,2), among them (T), (C13), (C17), (F4), (F7), (J6); they agree. Mixed chains, "≥", nested brackets, `(j−1)`, `j` and U/Y were tested on examples. 25 malformed formulas were all refused. No definition is unused, so none is skipped.
* *Outside code font* in 5.2-5.4 I found only: (U,B,C)∼(A,B,C); (U,B,D,E)∼(C,B,D,E); mutual independence of A₁, A₂, ABC given DX; the choices of P and Q in Lemma 4; "the first bracket is at most (j−1)d₂" (this is (C11)); that ±I(D;BE|AY) cancel; that J is ZY for E=B (checked in part E); and closing phrases such as "(J6) and (J9) give J". All are correct.
* *Equations and identities.* Sound. For "=" the program demands a certificate without Shannon terms. It computes itself whether a relation is an identity; the mark in the file is not trusted.
* *Tampering.* 45 changed copies, each with the unmodified `verify.py`. Rejected: changed coefficients, swapped relations, deleted steps, changed definitions, illegal copy equalities, wrong status, wrong instances, a missing or repeated orbit, changed CSV rows. Accepted: the places named in problems 1, 2 and 8; step (C7) deleted together with its certificates (the statement of C keeps its own certificate); a false formula in 5.5 (`second_proof.py` rejects it); the second certificate of type 981 removed everywhere. In addition 35,357 random changes of single entries in the 128 certificates: none accepted.

**2. Own check of the data** (`own_data_check.py`, inequalities typed from the text; nothing imported). Everything is correct:

* six inequality certificates;
* 1,181 first and 21 second instances;
* 139 representations, by counting the values of the actual random variables;
* extremality, orbits, both ray files, all CSV rows, `orbits.json`, `type_numbers.txt`;
* the tables of sections 1, 2 and 6, the lists of section 3, both worked examples.

Exhaustive search with my own C program: all 2,145 minima in `violations.json` are right; no inequality is negative on a linear orbit. Exactly 1,172 orbits have a negative Ingleton expression, the same orbits that ZY, E1, E2 exclude; the other nine are the nine types of section 6. `handproofs.json`: 122 certificates and 61 identities are correct; the relations also hold on explicit copy distributions (4,575 evaluations).

**3. Section 5.5** (`own_55.py`, own reader and LP, exact arithmetic).

* `second_proof.py` certifies exactly the 29 displayed relations, "=" in both directions.
* The equations for W and V are exactly the three conclusions of the Fact. The premises are the right ones: δ₁, δ₂ for W in the first part; e₂, e₃ for W and I(A;D|X), I(A;X|D) for V in the second.
* Both premises for V are derived with the equations for W only. The equations for V are used from step 6 on.
* The conclusions fail without W or V, so the equations are really used. A false final line, a deleted step 3, or V used too early are rejected.

**4. The two scripts**, run from an identical copy, 96-core machine:

* `extra_checks.sh`: 08:47:25-08:47:54 UTC, 9 of 9 "ok". The printed numbers agree with the text.
* `reproduce.sh` with ziglang and the catalogue: 08:47:54-08:50:37 UTC, "ALL CHECKS PASSED". The five files in `data/`, `linear_reps.json`, `orbits.json`, `cone.txt` and `rays_normaliz.txt` are byte-identical; `rays_dd.txt` is the same set of rows.

I read all scripts named in the task. They compute what `solution.md` says, apart from problems 1, 3 and 7. The forms in `published_forms.py` agree with the TeX sources of the four papers. Rule (I:2), [3cI] and [4cI] agree with their sources. My own versions of duality (672 classes, the four pairs), (I:2), [3cI], [4cI] and the table of registered rays give the same results.

*Completeness*, twice with my own code: local cones by Normaliz, with a rank test for every neighbour (`own_adj.py`), and by my own double description (`own_adj2.py`). Both give 383,289 neighbours, none outside the list.

**5. Section 8 and README.** The counts, the tampering statistics (3,741 / 3,728 / 13) and the self-test bounds are reproduced exactly. The commands work. Nothing needed is missing, apart from the package versions and the third-party catalogue, which is named with its commit.

## What I did not check

* Whether each step of the proofs follows for the reason given, Lemmas 1-4, and the proof of the Fact. I only compared the wording of the Fact with Corollaries F and G of arXiv:2512.02767.
* Novelty, the literature searches, and quotations other than those named above.
* The type numbers against the original BBS website (only against the copy in the repository).
* The count 1,165, the MMRV result and the relation to Γ₄: only by reading and running the scripts of the author.
* A run with Python 3.9 (only the syntax) or with another compiler than ziglang.
