# Sample re-check of the certificates (our reviewer, not the run)

Written by our reviewer (Claude Opus 5.5, fresh context, 2027-01-02) after the run; the report is `REPORT.md`. It is a
separate check by an AI agent of a different model family from the run's, not a human check, and it covers a sample.

**What it did** (`REPORT.md` §0, §3):
- For a random sample of 799 terminal boxes of the two marked-plane forests (400 per forest drawn uniformly from all
  terminal boxes, seed 20270102; one box dropped, see below) and 120 targeted boxes (the smallest recorded margins and
  the boxes nearest the D5/D5* orbits), it replayed the records that contain them with a passive instrumentation of the
  frozen sources and re-evaluated every final floating-point inequality of these boxes (1,289 in all) in Arb ball
  arithmetic (python-flint 0.9.0), with exact positive-semidefiniteness checks. All hold. The guarded binary64 margins
  lie below the true margins by 2·10⁻¹⁰ to 2·10⁻⁸; the smallest recorded margin, 7.2·10⁻¹¹ in binary64, is 3.4·10⁻⁹
  in Arb.
- A separately written Arb re-derivation from the split formulas (own energy lower bound, own geometry, bisection) closed all
  210 sampled reflection-chart boxes (14 per chart) and 644 of the 919 marked boxes (549 of the 799 uniform ones). The
  others are inconclusive for this weaker checker (it has no parity-quota rows), not counterexamples; a non-rigorous
  random search in them found no point satisfying the hypotheses.
- It checked the a priori rounding-error guards of `solution/marked_arithmetic.md` against the code on the path of the
  trace tests (§4) and re-derived the final arithmetic and the spectral certificate of the stationary-centre bands
  (§6, `stationary/`).
- Built with g++ 11.4, the frozen sources reproduced 804 of the 805 replayed marked records byte for byte; one record
  (`continuation/parts/24/2487d637…5b3b/part_0000008.json`, Wilson) produced a different tree, also complete (§3.5). *Added
  for this submission:* built with the run's compiler (Zig 0.14.1), that record replays byte for byte
  (`../../check_output/zig_record/`), which supports the explanation of §3.5 (a last-bit difference of the C library's
  `log` in proposal code).

**Files.** `code/`: all scripts (the instrumentation patch is in `code/patch_builds.py`); `data/`: the sample lists
(`sample_uniform.json`, `sample_targeted.json`, `reflection_sample.json` and the smaller ones of the intermediate
passes); `out/`: all result files (`per_box_uniform.tsv`, `per_box_targeted.tsv`, `recorded_*.jsonl` for the Arb
re-evaluation, `check_*.jsonl` for the re-derivation, `falsify_*.jsonl`, `replay_*.log` for the byte comparisons, and
the logs); `stationary/`: the band check (`NOTES.txt`, `scripts/`, `out/summary.json`). In the logs, scheduler lines
were removed and absolute paths made relative to this folder. Not included: the copies of the run's sources and data
and the compiled programs (`build/`, `rbuild/`, `clean/`, `rclean/`), the instrumentation dumps, `data/all_T_lines.json`
(1.1 GB, the recorded inequalities of all replayed records), `data/tangent_tables.pkl` (recomputed on first use by
`code/iv2.py`) and `stationary/out/lattice_cache.npz` (a cache).

**How to run** (Python 3.12 with numpy, scipy, mpmath and python-flint 0.9.0; g++; single-threaded). Run from this
folder, with a folder `../box_final/` next to it that holds the run's files (as `code/compile.sh` expects): for the
marked forests a work copy made by `../../verify.sh` (solution/ with the records unpacked) is enough; the reflection
step 5 also needs the run's unshipped chart frontiers (sha256 in `../../run_files.sha256.gz`).
1. `code/extract_builds.py ../box_final/solution/data build`, then `code/patch_builds.py build` and
   `code/compile.sh build` (instrumented builds of the frozen tags);
2. `code/sample_terminals.py ../box_final/solution/data data/sample_uniform.json 400 20270102` (the uniform sample);
3. `code/replay_iv.py ../box_final/solution/data clean data/sample_uniform.json <jobs>` (replay with byte comparison;
   dumps the sampled boxes), and likewise for `data/sample_targeted.json`;
4. `code/check_recorded.py clean/out data/sample_uniform.json out/recorded_uniform.jsonl <jobs>` (Arb re-evaluation of
   the recorded inequalities) and `code/run_check.py clean/out data/sample_uniform.json out/check_uniform.jsonl <jobs>`
   (separately written re-derivation), likewise for the targeted sample;
5. `code/replay_reflect_iv.py ../box_final rclean 20270102 <max seconds> 14 <jobs>` and `code/run_chart_check.py
   rclean ../box_final/solution/data out/check_charts_final.jsonl <jobs>` (reflection charts);
6. `code/falsify.py` (non-rigorous search) and `code/summarize.py` (the tables of the report);
7. the stationary bands: the scripts in `stationary/scripts/` in the order of `stationary/NOTES.txt`.

The usage line of each script is in its docstring. **Cost:** about 29 core-hours in all (the table in `REPORT.md`
§7), of which the marked replays 8.3, the separately written marked checks 8.8 and the reflection charts 0.3; about 2.5 hours
of wall-clock time on up to 12 single-threaded processes.
