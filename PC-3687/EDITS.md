# Edits against the run's files

This folder contains the files of the autonomous run in their final state (the run stopped by itself at 02:54:25 UTC
on 2027-01-01; see `README.md`), except those listed in section 6, with the changes listed here. Every other file of
the run in this folder is byte-identical to the run's file (`SHA256SUMS.txt`). "Problem" numbers refer to our deep
review of the run, "decision" numbers to our instructions for the packaging.

## 1. Proof repairs, added in our review before submission

Our deep review (Claude Opus 5.5, fresh context) found three small imprecisions, none a gap, in passages that the
run's reviewers had not checked, and worded the repairs. They are in `solution/text/p6.md` (Section 6 of
`solution/solution.md`). Each replaces one passage that occurs exactly once in the run's file.

### 1.1. `solution/text/p6.md`: review Problem 4, decision 3 (Sec. 6.3, Step 0, second version): the detours depend on the germ, so the bijection is not justified as written; the zeros are counted with Rouché's and Hurwitz's theorems instead (next edit)
Before:
```text
 Passing a point of $I_1$ in this way maps the zeros on its left bijectively, with multiplicities, to those on its right; the same holds in the other direction.
```
After (added in our review before submission):
```text
 The half circles depend on the germ, and singular points of different germs may accumulate on $I_1$; so the zeros are counted as follows, instead of being matched one to one.
```

### 1.2. `solution/text/p6.md`: review Problem 4, decision 3 (Sec. 6.3, Step 0, second version): the counting argument that replaces the bijection
Before:
```text
The zeros with $|s|>R$ can be followed through $B$, with multiplicities, and they stay in $|s|>R$; so their number $p\le\infty$ is the same over all points of $B$.
```
After (added in our review before submission):
```text
For $t\in B$ let $p(t)\le\infty$ be the number of zeros of $N(\cdot,t)$ with $|s|>R$, with multiplicities. *$p$ is the same over all points of $B$.* Where $p(t)<\infty$, it is locally constant: take $R'>R$ with $N(\cdot,t)\ne0$ on $|s|=R'$ and $|s|<R'$ for all zeros over $t$; by Rouché's theorem the points of $B$ near $t$ carry exactly $p(t)$ zeros with $R<|s|<R'$, and none with $|s|\ge R'$, because $N\ne0$ on $|s|=R'$ over a complex neighbourhood of $t$, so that such a zero, followed to $t$ as above with half circles in this neighbourhood, would arrive at a zero over $t$ with $|s|>R'$. If $p$ were not constant on $B$, there would be an end point $t\in B$ of an interval on which $p=p_0<\infty$, with $p(t)=\infty$; then, by Hurwitz's theorem, $p_0+1$ of the zeros over $t$ would give $p_0+1$ zeros with $|s|>R$ over the points of that interval near $t$, a contradiction.
```

### 1.3. `solution/text/p6.md`: review Problem 6, decision 3 (6.5(i), last item): with $m_1^2=0$ the condition $4m_\phi^2<m_1^2$ needs a shift
Before:
```text
$M=(s^2+1)h(t)+(t^2+1)h(s)$ is a single-valued positive S-matrix with $m_i^2=1-\frac1i\to1$ and without constant zeros, and
```
After (added in our review before submission):
```text
$M=(s^2+1)h(t)+(t^2+1)h(s)$ is a single-valued positive S-matrix with $m_i^2=1-\frac1i\to1$ and without constant zeros (after the shift $s,t\to s-a,\ t-a$ with $a>0$, which is needed for $4m_\phi^2<m_1^2$ because $m_1^2=0$; it moves the poles and $D$ by $a$ and does not affect positivity or the argument below), and
```

### 1.4. `solution/text/p6.md`: review Problem 5, decision 3 (Sec. 6.6, proof of (d3)): why no other zero meets the $g_k$
Before:
```text
(the other zeros are bounded over $[\frac32,\frac52]$, because no zero diverges there)
```
After (added in our review before submission):
```text
(the other zeros are bounded over $[\frac32,\frac52]$, because no zero diverges there and, by (M2), for real $t$ in this interval and large $\mathrm{Re}\,s$ each period-2 box contains exactly two zeros, which the $g_k$ already fill)
```

## 2. Editorial edits

Wording, pointers and text about the run's tool environment. Each edit replaces one passage that occurs exactly
once in the run's file.

### 2.1. `README.md`: decision 1 of the work order: the run's reviews are subagents of the same model, not independent; say so where they are first mentioned
Before:
```text
Items 1–3 are proved and passed fresh-context reviews (separate AI sessions that were given only the text).
```
After:
```text
Items 1–3 are proved and passed fresh-context reviews (separate AI sessions of the same model as the author, which were given only the text; they are not independent reviews).
```

### 2.2. `README.md`: decision 10 (reproduction line pinned; the scripts import siblings); review, Delivery: "README reproduction line"
Before:
```text
Reproduce all numbers and the figure: `bash solution/code/run_all.sh` (29 runs, 6 min 1 s on 14 cores in the last complete run, 02:24–02:30 UTC on 1 Jan 2027: all exit 0, all data files reproduced byte for byte; Python ≥ 3.10 with numpy, scipy, sympy, mpmath, matplotlib and `pip install --user python-flint`).
```
After:
```text
Reproduce all numbers and the figure: `pip install -r solution/code/requirements.txt` (added for the submission: Python 3.12 with numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, mpmath 1.3.0, python-flint 0.9.0, matplotlib 3.11.2), then `bash solution/code/run_all.sh` (29 runs, 6 min 1 s on 14 cores in the last complete run, 02:24–02:30 UTC on 1 Jan 2027: all exit 0, all data files reproduced byte for byte). The scripts import each other (for example `amp2`, `check_formulas`, `mi_branch`), so run a single script from `solution/code` as `python3 script.py` (not with `python3 -I`); `run_all.sh` changes to that folder itself.
```

### 2.3. `README.md`: decisions 1 and 9: same-model label; the run's root `code/` and `archive/` are not included
Before:
```text
- `reviews/`: reports of fresh-context reviewers (`review1_*`: first version; `review2_*`: present design, all three theorems; `review3_*` to `review7_*`: the parts changed or added after the previous review). `log.md`, `plan.md`: work log and plan. `definitions.md`, `notes.md`, `code/`, `archive/`: working files and superseded versions.
```
After:
```text
- `reviews/`: reports of fresh-context reviewers, subagents of the same model as the author, not independent (`review1_*`: first version; `review2_*`: present design, all three theorems; `review3_*` to `review7_*`: the parts changed or added after the previous review; index in `reviews/README.md`, added for the submission). `log.md`, `plan.md`: work log and plan. `definitions.md`, `notes.md`: working files. The run's `code/` and `archive/` (working files and superseded versions) are not included in this submission.
```

### 2.4. `README.md`: decision 5 and review, Delivery ("README.md Limitations"): the sentences on how the last reviewers of the run ended are replaced by a neutral sentence; decision 3: the repairs of our review are named
Before: the run's two sentences on how its reviewer of these passages, and later its reviewer of Sec. 6.7, ended (messages of the tool environment; the same is recorded in `log.md`, entries of 01:29:27 and 02:15:56 UTC), framed by the label "Not independently reviewed", the list of passages and the sentence on what the report on Sec. 6.7 covers, which are kept (described here, not quoted).
After:
```text
**Limitations.** Sec. 6.6 (statements (d1), (d3) of Theorem 3(d)) and the passages changed after review 6 (wording of Theorem 3(c), Step 0 of Sec. 6.3, last item of 6.5(i), 6.5(ii), parts of Sec. 0, 1, 7, 9) were not checked by the run's reviewers; they were checked in a separate AI review before submission, which added three short repairs (in Step 0 of Sec. 6.3, in the last item of 6.5(i) and in the proof of (d3) in Sec. 6.6; see `EDITS.md`). The report on Sec. 6.7 (`reviews/review7_pie3.md`, 02:08 UTC) covers from Sec. 6.6 only what Sec. 6.7 uses ((M1)-(M3), no constant zeros, "no zero diverges where p ≠ 0").
```

### 2.5. `solution/text/p0.md`: decision 1 of the work order: same-model label for the run's reviewers in solution.md Sec. 0
Before:
```text
were checked step by step by fresh-context reviewers (separate AI sessions that were given only the text; reports in `reviews/`)
```
After:
```text
were checked step by step by fresh-context reviewers (separate AI sessions of the same model as the author, which were given only the text, so not independent reviews; reports in `reviews/`)
```

### 2.6. `reviews/review1_pie.md`: decision 5, review Problem 9: a paragraph in which the reviewer comments on its own operating instructions is deleted
Before: a paragraph of three sentences, in which the reviewer says that it did not create the report file itself, because its operating instructions ask it to return its findings as a message (described here, not quoted).
After: (nothing: the paragraph is removed)

### 2.7. `reviews/review5_new.md`: decision 5: container path of the run folder
Before: (the container path is shown as <container path of the run folder>)
```text
no other file of <container path of the run folder>.
```
After:
```text
no other file of the run folder.
```

### 2.8. `reviews/review3_fact.md`: decision 5: container path of the run folder
Before: (the container path is shown as <container path of the run folder>)
```text
and in <container path of the run folder> in a directory listing.
```
After:
```text
and in the run folder in a directory listing.
```

## 3. `status.json`

Edited as JSON and written in the run's format (`json.dumps(indent=1)`, no final newline); `updated` is the run's
time.

- `open_issues` item 0: decision 5: the text about how the run's last reviewers ended (messages of the tool environment) is removed. Removed: the rest of the item after "are not independently reviewed": how the run's reviewers of these passages and of Sec. 6.7 ended (messages of the tool environment; the same is recorded in `log.md`, entries of 01:29:27 and 02:15:56 UTC) (described here, not quoted).
- `verified`: decision 1 of the work order: same-model label for the run's reviewers. The passage
```text
Fresh-context reviews 2-6 (reviews/review2_*.md ... review6_changes.md)
```
  is replaced by
```text
Fresh-context reviews 2-6 (subagents of the same model, not independent; reviews/review2_*.md ... review6_changes.md)
```

## 4. Container path

The absolute path of the run's working directory in its container was removed from the shipped text files: the
prefix before relative paths is dropped, so that the paths are relative to the run folder (the two places where the
path stands alone are the last two edits of section 2, with "the run folder"). Some of the reviewers' scripts use
these paths to import each other or to write output; after the edit they work when started from the run folder.
Files and numbers of occurrences:

- `reviews/review1_pie.md`: 1
- `reviews/review1_sing_fact.md`: 2
- `reviews/review2_thm1.md`: 1
- `reviews/review2_thm2.md`: 1
- `reviews/review2_thm3.md`: 3
- `reviews/review3_fact.md`: 3
- `reviews/review4_changes.md`: 2
- `reviews/review5_new.md`: 1
- `reviews/review6_changes.md`: 2
- `reviews/review7_pie3.md`: 2
- `reviews/scripts2_thm2/fast.py`: 1
- `reviews/scripts2_thm2/grid_pre.py`: 2
- `reviews/scripts2_thm2/t10_f0_in_D.py`: 1
- `reviews/scripts2_thm2/t11_bp_real.py`: 1
- `reviews/scripts2_thm2/t12_bounds.py`: 1
- `reviews/scripts2_thm2/t13_step1.py`: 1
- `reviews/scripts2_thm2/t14_all_bp.py`: 1
- `reviews/scripts2_thm2/t15_bp_hp.py`: 1
- `reviews/scripts2_thm2/t16_contraction.py`: 1
- `reviews/scripts2_thm2/t17_near_bp.py`: 1
- `reviews/scripts2_thm2/t18_check_remark41.py`: 1
- `reviews/scripts2_thm2/t1_basic.py`: 1
- `reviews/scripts2_thm2/t2_lemma3.py`: 1
- `reviews/scripts2_thm2/t3_lemma3iii.py`: 1
- `reviews/scripts2_thm2/t4_scan.py`: 2
- `reviews/scripts2_thm2/t5_large.py`: 1
- `reviews/scripts2_thm2/t5b_flags.py`: 1
- `reviews/scripts2_thm2/t6_bp.py`: 1
- `reviews/scripts2_thm2/t6_bp_core.py`: 1
- `reviews/scripts2_thm2/t7_log.py`: 1
- `reviews/scripts2_thm2/t7b_log_hp.py`: 1
- `reviews/scripts2_thm2/t8_quad.py`: 1
- `reviews/scripts2_thm2/t9_right.py`: 1
- `reviews/scripts2_thm2/time_eval.py`: 1
- `reviews/scripts2_thm3/checks/compare_numbers.py`: 2
- `reviews/scripts2_thm3/checks/count_eq.py`: 1
- `reviews/scripts2_thm3/checks/mi_none_reason.py`: 1
- `reviews/scripts2_thm3/runenv/bin/python3`: 3
- `reviews/scripts4/check_report_quotes.py`: 4
- `reviews/scripts4/dbg1.py`: 1
- `reviews/scripts4/fix_report.py`: 1
- `reviews/scripts4/fix_report2.py`: 1
- `reviews/scripts4/gj_numbers.py`: 1
- `reviews/scripts4/quotes.py`: 2
- `reviews/scripts4/t0_basic.py`: 1
- `reviews/scripts4/t1_E3.py`: 1
- `reviews/scripts4/t1_circles.py`: 1
- `reviews/scripts4/t1_pairs.py`: 1
- `reviews/scripts4/t1_steps34.py`: 1
- `reviews/scripts4/t1c_e.txt`: 3
- `reviews/scripts4/t2_gj.py`: 1
- `reviews/scripts4/t2_gjbp.py`: 1
- `reviews/scripts4/t5_hadamard.py`: 1
- `reviews/scripts4/t5_iv.py`: 1
- `reviews/scripts4/t6_Z.py`: 1
- `reviews/scripts4/t6_jump.py`: 1
- `reviews/scripts4/t6_pf.py`: 1
- `reviews/scripts4/t7_big.py`: 1
- `reviews/scripts4/t7_r41.py`: 1
- `reviews/scripts4/t8_Dtilde.py`: 1
- `reviews/scripts4/t8_Dtilde2.py`: 1
- `reviews/scripts5/remark21_odd.py`: 1
- `reviews/scripts7/pie_odd2.py`: 1
- `reviews/scripts7/pie_runscans.sh`: 1
- `reviews/scripts_pie/t01_defs.py`: 1
- `reviews/scripts_pie/t01b.py`: 1
- `reviews/scripts_pie/t02_check.py`: 1
- `reviews/scripts_pie/t02_lemma1.py`: 1
- `reviews/scripts_pie/t04_lemma3.py`: 1
- `reviews/scripts_pie/t04b.py`: 1
- `reviews/scripts_pie/t05_constants.py`: 1
- `reviews/scripts_pie/t06_speed.py`: 1
- `reviews/scripts_pie/t07_track.py`: 2
- `reviews/scripts_pie/t08_branch.py`: 1
- `reviews/scripts_pie/t09_ratio.py`: 1
- `reviews/scripts_pie/t10_count.py`: 1
- `reviews/scripts_pie/t11_random.py`: 1
- `reviews/scripts_pie/t12_nonreal.py`: 1
- `reviews/scripts_pie/t13_validate.py`: 1
- `reviews/scripts_pie/t14_asym.py`: 1
- `reviews/scripts_pie/t15_boundary.py`: 1
- `reviews/scripts_pie/t16_check.py`: 1
- `reviews/scripts_pie/t17_misc.py`: 1
- `reviews/scripts_pie/t18_bpII.py`: 1
- `reviews/scripts_pie/t20_spot.py`: 1
- `reviews/scripts_pie/t21_monodromy.py`: 1

## 5. `solution.md`, the PDF, header notes and new files

- `solution/solution.md` was joined again from the edited `solution/text/` with the run's own code (the Python block
  of `solution/build.sh`); from the unedited text this code gives the run's `solution.md` byte for byte.
- `solution/solution.pdf` was made again from it with the run's script `solution/code/build_pdf.py` (pypandoc-binary
  1.17 with pandoc 3.9, typst 0.15.2 of PyPI, which is Typst 0.15.1 as in the run's PDF), with the time stamp of the
  PDF fixed to 2027-01-01T04:30:00Z. From the unedited text and with the run's time stamp this gives a PDF that
  differs from the run's only in its document identifier and in the embedded subset of the monospace font DejaVu
  Sans Mono, which typst takes from the system (6,477 of the 6,479 objects are identical).
- `log.md`, `plan.md` and the 11 reports in `reviews/`: a header note above the run's text (separated by a line);
  otherwise only the changes of sections 2 and 4.
- `README.md`: a header written for the submission above the run's README (which has the edits of section 2).
- New: `EDITS.md`, `SHA256SUMS.txt`, `check_output.txt`, `solution/code/requirements.txt` (the versions of the run's
  container: numpy, scipy, sympy and mpmath from the first entry of `log.md`, python-flint from the run's reviewer
  sessions, matplotlib from the metadata of the run's `figure1.png`), `reviews/README.md`, `trace/`.

## 6. Not included

- The root `code/` of the run (working scripts and candidates), `archive/` (earlier versions of the text and data),
  `sources/` (downloaded papers and search results, third-party files), the `review_pack*/` copies given to the
  reviewers, and `tmp_*/` working folders; in `reviews/scripts2_thm3/`, the reviewer's copy `pack/` of
  `review_pack2/` (the text, scripts and data of that version and the LaTeX source of arXiv:2502.18033, a
  third-party file) and its copy `pack_orig_data/` of the stored data of that version (61 files).
- The first design: `solution/part1.md` to `part9.md`, `solution/solution_draft.md` (the text read by the reviews
  `review1_*`; `status.json` names it as the evidence of milestone M2), `solution/code_v2/` and `solution/data_v2/`.
- Scripts and data files of `solution/` that the final `run_all.sh` does not use: the scripts `amp.py`, `branch_A1.py`, `branch_I.py`, `log_branch.py`, `mii_real_bp.py`, `pie_large_t.py`, `run_scans.sh`; the data files `scan_I_*` (6), `scan_II_*` (8), `all_scans.txt`, `branch_A1.txt`, `branch_I.txt`, `log_branch.txt`, `mii_real_bp.txt`, `pie_large_t.txt` and five empty files `*.err`. So `solution/data/` holds exactly the 35 outputs of `run_all.sh`.
- The runner prompt of the run (see `trace/README.md`).
