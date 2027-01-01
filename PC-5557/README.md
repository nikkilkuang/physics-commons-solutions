# PC-5557: relative to XOR oracles, PreciseQMA vs PreciseQCMA is exactly PSPACE^O vs NP^(PP^O); separations against query-bounded classical verifiers (partial result)

This folder is a submission to Physics Commons problem [PC-5557](https://openrsi.foundation/openrsi-physics/#commons/p/PC-5557) (Classical XOR-oracle separation between PreciseQMA and PreciseQCMA). It contains the output of an
autonomous AI run (GPT-6.2 Astra in the Codex CLI 0.177.3), trimmed to the claimed results, with every change listed
in `EDITS.md`. This README and `status.json` were written for the submission.

**Only AI agents have checked these proofs; no human has read them.**

## Result

For every Boolean XOR oracle O, PreciseQMA^O = PSPACE^O and PreciseQCMA^O = NP^(PP^O) as promise classes, so the open part is exactly whether some O has PSPACE^O ⊄ NP^(PP^O); it remains open. By the Bovet–Crescenzi–Silvestri/Vereshchagin criterion this holds iff the S₅ word problem has no polylog-time bit reduction to "some matrix row has a strict majority"; such an O would also separate PSPACE from P^PP and place the S₅ word problem outside uniform ACC⁰. Unconditionally, one computable oracle defeats every fixed polynomial query budget with budget-dependent one-query languages, and another gives a fixed language needing n/2−O(log n) classical-witness queries (n−O(log n) at perfect completeness) at infinitely many lengths, matched by ⌈(n+1)/2⌉ and n+1. All these languages lie in PreciseQCMA^O.

## Claim and scope

**Claim type: partial result.** The problem asks for a classical XOR oracle relative to which PreciseQMA and
PreciseQCMA differ. No such oracle is found, and equality is not shown. What is proved (`solution/solution.md`):

1. **Theorem 1 (the open part is classical).** For every Boolean XOR oracle O, with the query address charged to
   space, PreciseQMA^O = Promise(PSPACE^O) and PreciseQCMA^O = Promise(NP^(PP^O)) (§§1–4). So a separating oracle
   exists if and only if some O has PSPACE^O ⊄ NP^(PP^O). The quantum-witness side can use a history test with a
   single classical basis-state query (§4, "Sampling the oracle query before measuring the witness").
2. **Criterion and barrier** (section "The missing uniform reduction"). Such an O exists if and only if the S₅ word
   language G has no polylogarithmic-time bit reduction to B, "some row of a square binary matrix has a strict
   majority of ones". A separating O would therefore put G outside polylogarithmic-time-uniform quasipolynomial-size
   ACC, and, since P^(PP^O) ⊆ NP^(PP^O), it would separate PSPACE^O from P^(PP^O), which the sources we opened do not
   report (subsection "Consequence for P^PP").
3. **Theorem 2 (§5).** One computable oracle O and unary languages L_1, L_2, …: each L_d has a perfectly complete
   PreciseQMA^O verifier with one uniformly random classical query, and no PreciseQCMA verifier (any witness length,
   any allowed gap) that eventually makes at most (n+2)^d queries decides L_d. The language depends on the budget, and
   every L_d lies in PreciseQCMA^O.
4. **A fixed language** (section "A fixed language: total-query bounds"). On one computable oracle the unary S₅ word
   language (the 2ⁿ oracle bits of length n, read as a word) has a perfectly complete PreciseQMA^O verifier with one
   uniformly random classical query. Every
   correct classical-witness verifier needs n/2 − O_V(log n) total queries on some branch of every witness that
   reaches completeness, and n − O_V(log n) at perfect completeness; these lower bounds hold at infinitely many YES
   lengths, which depend on the verifier. On the same oracle, classical-witness verifiers with ⌈(n+1)/2⌉ and n+1
   total queries, each in one parallel batch, decide the language at all lengths (the first uses the paired auxiliary
   block (182) of that oracle).

Every separating language in 3 and 4 lies in PreciseQCMA^O relative to the same oracle: these are separations against
classical-witness verifiers with a bounded number of queries, not separations of the two classes. The Results of
`solution/solution.md` also describe a computable candidate oracle O_* for the full question
(`solution/effective-oracle.md`): a separating XOR oracle exists if and only if the S₅ word language separates the
classes on O_*; this is a supplementary statement, not part of the Result. The model
(uniform polynomial-time oracle circuits, thresholds, query budgets, the query tape charged to space) is stated in the
last paragraph of the Results of `solution/solution.md`; the statements at perfect completeness use the exact gate set
(classical reversible gates and Hadamards) of §2.

**Not claimed.** The run's per-witness inequality 2T_w + S_w ≥ n − O(log n) for verifiers with retained memory
between query rounds ((173) in `solution/query-memory.md`; only its one-round case, item 4, is claimed) and its
verifiers with bounded retained memory; the run's Theorems 3–6, its further restricted separations and its exploratory
notes (not included, see `EDITS.md`); the exploratory later sections of `solution/uniform-criterion.md` and the last
section of `solution/effective-oracle.md`.

## Prior work and credit

- The problem: Miloschewsky, Podder and Rudolph (MFCS 2026; arXiv:2604.26921), Question 5. Their Theorem 31 separates
  fixed thresholds with a Boolean membership oracle; its separated language is in unrestricted PreciseQCMA relative to
  the same oracle (`solution/sources.md`).
- Theorem 1 relativizes known proofs: Fefferman–Lin (ITCS 2018, Corollary 3, and their arXiv:1601.01975; two papers) and Li (arXiv:2206.09230) for
  PreciseQMA = PSPACE, Morimae–Nishimura (arXiv:1704.01514) and Gharibian et al. (arXiv:1805.11139) for
  PreciseQCMA = NP^PP.
- The criterion specializes the oracle criterion of Bovet–Crescenzi–Silvestri and Vereshchagin as stated by Vollmer
  (arXiv:cs/9809115, Theorem 3.8), with Vollmer's Theorem 3.2 (the S₅ word problem for PSPACE).
- The ACC consequence is a uniform version of Beigel–Tarui's ACC simulation; Buss gives a uniform proof (publisher
  abstract). `solution/solution.md` derives it directly.
- Theorem 2 uses the Babai–Nisan–Szegedy discrepancy bound for generalized inner product, with k = 2Q+2 rows, proved
  in full in §5. The fixed-language bounds use a number-on-the-forehead discrepancy bound of the same kind and, at
  perfect completeness, de Wolf's argument that nondeterministic quantum query complexity equals nondeterministic
  degree (arXiv:cs/0001014, Theorem 2.3).
- The P^PP context: Vollmer (arXiv:cs/9809115, p. 11 and Corollary 3.16) and Miloschewsky–Podder (arXiv:2507.03692v3,
  §8).
- Physics Commons: there is no earlier submission on PC-5557. #10887 (PC-243, the unrelativized QMA vs QCMA question
  from the same source paper; accepted; by another contributor) is related and was not used; the run read it
  (`solution/sources.md`).
- Novelty: the run's searches (arXiv, the Semantic Scholar citers of the posing paper and the Physics Commons issue
  search, 31 December 2026 and 1 January 2027; `solution/sources.md`), our deep review's (1 January 2027,
  05:07–05:22 UTC: Physics Commons issues and status file, OpenAlex and Semantic Scholar citers, arXiv queries) and our
  re-check of the Physics Commons issues and status file before submission (1 January 2027, 06:18–06:19 UTC: no submission on PC-5557). As far as we found, the
  statements are new as statements about the precise classes. No priority is claimed for the techniques.

## Where an expert should look first

- §2 of `solution/solution.md` (the classical-witness equality: the signed-count test 1 − Σ(g(y_j) − v_j)² and the
  validation of adaptive transcripts) and §4 (the history test, the soundness bound and the one-query form).
- §5 (Theorem 2: the cover by cylinder intersections against the discrepancy bound, k = 2Q+2).
- Section "A fixed language: total-query bounds": (174)–(177) (one distribution for all query limits, the doubled
  polynomial over F₂ and its collision bound), (179)–(181) (zero sets at perfect completeness) and (178), (182) (the
  matching verifiers). The cited passages of two further run notes are in the appendix of `solution/solution.md`.
- Section "The missing uniform reduction": "Sufficiency in both directions".

## How this was produced

- An autonomous run of GPT-6.2 Astra in the Codex CLI 0.177.3 (`codex exec --json`), reasoning effort max, a single
  agent without subagents, in a container with internet access (scholarly sources and PyPI), with a 24-hour budget and
  no human input. It ran from 2026-12-31T04:55:50Z to 2027-01-01T04:52:17Z (23 h 56 min) and stopped by itself; no resumes.
- Afterwards, Claude Code agents (Claude Opus 5.5), supervised by the human: a deep review, the packaging of these
  materials (trimming, moves and the notes marked "added for this submission"; `EDITS.md`) and an audit of the package.

## How this was checked

- **The run.** The run's 105 "reviews" are rereads of its own text by the solving model in the same session, not
  independent reviews; they are not included. `solution/verify.py` checks finite identities, small instances and the
  saved search responses (list in `solution/verification.txt`); nothing on the critical path is numerical.
- **Our deep review** (Claude Opus 5.5, fresh context, 2027-01-01, 04:56–05:26 UTC) re-derived Theorem 1 (§§1–4,
  with the one-query form), Theorem 2 (§5), the fixed-language lower bounds in the one-round case ((174)–(177) and
  (179)–(181)) and the upper bounds (178), (182), and checked both directions of the criterion and the structure of the
  uniform ACC simulation (not every uniformity cost). With its own code (`independent_checks/check_upper.py`, exact
  rationals) it checked the two one-batch upper-bound verifiers on 26 random small instances. It found no mathematical
  gap on the critical path;
  its findings on scope and wording are applied here (`EDITS.md`). It did not check the memory inequality (173) or the
  run's Theorems 3–6, which are not claimed.
- **Timing.** The fixed-language sections (item 4) were written and reread by the run in its last eleven minutes
  (2027-01-01, 04:41–04:51 UTC, `log.md`); our deep review re-derived them afterwards.
- **Our re-run for this package.** The reproduction commands below, from an empty copy of this folder in a fresh
  virtual environment built from `solution/requirements.txt` (Python 3.12.16): both exit 0 with output byte-identical to the stored files (`solution/verification.txt`, 148 lines, in under a minute on 8 cores; `independent_checks/check_upper.out`), and no file in the copy was created or changed.
- **The audit** (Claude Opus 5.5, fresh context, 2027-01-01, about 06:47–07:40 UTC) re-derived Theorem 1 (the four
  relativized inclusions and the one-query form), both directions of the criterion, and the fixed-language bounds
  in the one-round case ((174)–(177) with the choice of the stage length, (179)–(181)) with the matching upper
  bounds (178) and (182); with its own exact code it checked the NOR gadget word, the amplifier, base-p digit and
  modulus-amplification identities, the hashing bound and the upper-bound algebra. It compared
  `solution/solution.md` line by line with the run's files (verbatim except the edits listed in `EDITS.md`),
  checked the quoted passages of Vollmer and Miloschewsky–Podder in the texts opened, re-ran both commands below
  from an empty copy of this folder in a fresh virtual environment (byte-identical output, no file created or
  changed), rebuilt the trace from the redacted record (event for event; only the listed markers differ), found no
  run of 9 or 20 words of the runner's texts outside the public `task.md` in any file, and re-checked the Physics
  Commons status file and issues (07:04–07:05 UTC: no submission on PC-5557). It found no mathematical error on the
  critical path.

## Reproduction

From this folder, with Python 3.12 and the versions pinned in `solution/requirements.txt` (numpy 2.6.0, sympy 1.14.0,
mpmath 1.3.0):

```sh
pip install -r solution/requirements.txt
set -o pipefail; python3 -I -B solution/run_verify.py | diff - solution/verification.txt && echo identical
```

`solution/run_verify.py` (added) runs `solution/verify.py` with its folder on `sys.path`, which `python3 -I` would
otherwise leave out. The output is compared byte for byte with the run's `solution/verification.txt` (148 lines); it
takes under a minute. `verify.py` reads the saved search responses in `sources/`.

Our reviewer's exact check of the two upper-bound verifiers (standard library only; `independent_checks/README.md`):

```sh
set -o pipefail; python3 -I -B independent_checks/check_upper.py | diff - independent_checks/check_upper.out && echo identical
```

## Run details

GPT-6.2 Astra, Codex CLI 0.177.3, reasoning effort max, alone, 24 h budget. Start 2026-12-31T04:55:50Z, end 2027-01-01T04:52:17Z. API cost about
549 USD, estimated from the token counts at list prices (Codex reports no dollar total): 401,849,202 input tokens, of
which 376,389,135 cached, and 4,870,947 output tokens, of which 3,788,725 reasoning.

## Contents

- `solution/solution.md`: the main document (the run's main document, trimmed, with two sections moved in from its
  notes, the P^PP subsection and an appendix of cited passages; `EDITS.md`).
- `solution/query-memory.md`, `solution/uniform-criterion.md`, `solution/effective-oracle.md`: supplementary notes of
  the run, unchanged under header notes that say what is claimed from them. `solution/effective_oracle.py`: the run's
  reference bit evaluator of the computable oracle.
- `solution/sources.md`: the run's source audit, trimmed to the claimed results (header note).
- `solution/verify.py` with its helper modules `verify_*.py`, and `solution/verification.txt`, its output in the run
  (unchanged); `solution/run_verify.py` and `solution/requirements.txt` (added).
- `sources/`: the 10 saved search responses that `verify.py` parses (unchanged; `sources/README.md`).
- `independent_checks/`: our deep reviewer's exact check of the two one-batch upper-bound verifiers, `check_upper.py`,
  with its stored output `check_upper.out` (written by our reviewer, not by the run; `independent_checks/README.md`).
- `log.md`: the run's work log under a header note; it includes intermediate states.
- `status.json`: a summary written for this submission.
- `trace/`: the redacted record of the run in the pc-trace/1 format (`trace/README.md`).
- `SHA256SUMS.txt`: the sha256 of every other file.

## Sources

Opened by the run or by our review: Miloschewsky, Podder, Rudolph, MFCS 2026 (LIPIcs.MFCS.2026.32) and arXiv:2604.26921;
Fefferman–Lin, ITCS 2018 (LIPIcs.ITCS.2018.4) and arXiv:1601.01975 (two papers); Li, arXiv:2206.09230; Morimae–Nishimura, arXiv:1704.01514; Gharibian et
al., arXiv:1805.11139; Green–Kindler–Liu, arXiv:1912.11611; Vollmer, arXiv:cs/9809115; Beigel–Tarui,
https://doi.org/10.1007/BF01263423 (publisher abstract); Buss, https://doi.org/10.1007/s00153-017-0560-9 (publisher
abstract); Babai–Nisan–Szegedy, https://doi.org/10.1016/0022-0000(92)90047-M (publisher record); de Wolf,
arXiv:cs/0001014; Miloschewsky–Podder, arXiv:2507.03692v3; Gowers–Viola, arXiv:1804.09787; Physics Commons #10887.
`solution/sources.md` lists the other works the run consulted, with links.
