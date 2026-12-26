# Agent trajectory (PC-000981)

The session record of the autonomous 24-hour run (main agent and its subagents), in the Physics Commons trace
format pc-trace/1 (<https://openrsi.foundation/openrsi-physics/trace/TRACE_FORMAT.md>).

Files:
- `session.jsonl.gz`: the session record, gzip-compressed (`gzip -n -9`, 1,349,584 bytes) because the package keeps
  trace files over 1 MB compressed. Uncompressed, `session.jsonl` has 4,237,513 bytes and sha256
  a3df36edb376ec0fb3132318cff923ddf27edff556008322a939e85987ccef2d. It holds one event per line in time order, 4242
  events (2026-12-23 09:00 UTC to 2026-12-24 08:55 UTC); long tool outputs and inputs are cut (rule below). Each event
  has `seq, t, role, type, text`, and where they apply `tool`, `call_id` (links a tool call to its result), `agent`
  and `model`. Types: 1806 tool calls, 1807 tool results, 357 reasoning, 248
  messages, 24 notes. Subagent events carry `"agent": "subagent"` (433 events); the others are the main agent's.
- `manifest.json`: the format, problem, model, harness, times, event counts, what was left out and the counts of
  the converter's replacements.
- `run.json`: the run metadata (model, harness, effort, times, API cost).
- `README.md`: this file.

## Where to look
Key window, seq 302–348 (2026-12-23, 10:42–11:00 UTC, main agent). It runs from the decision to write the spectral
verification to its first successful run:
- seq 302: a background of resolution 208×352 has just been certified (residual ≤ 5.1·10⁻³⁹; the pipeline in
  `verify/` later uses 384×736), and the agent says it will write the spectral verification next; seq 303 logs the
  background results; seq 305–306 check the structure identities of the linearised equations (`verify_structure.py`);
- seq 311: the agent writes `spectrum.py` ("STEP D (rigorous)"), which bounds the spectrum of the half-echo map S_B
  from the finite-rank operator S_a computed by `evolve.py`, with |(S_B−S_a)f| ≤ ε|f| (the code is cut in the record;
  the final version is `verify/spectrum.py`);
- seq 314: the certified growth bound on the test resolution (exponent ≤ 8.9317);
- seq 316–341: the certified evolution `evolve.py` is run end to end on the test K-matrix, with fixes to the time
  panels and to the precision of the transport constants, then resource checks and the singular values of S_a;
- seq 343: the first run of `spectrum.py`. It certifies the count ("eigenvalues outside: 4; count certified for
  S_B: True") and isolates λ₁ ("exactly one eigenvalue of S_B within 9.12e-04" of −100.1534655640), then stops on an
  assertion in the verified inverse near a third eigenvalue;
- seq 344: the agent's summary, four eigenvalues with |z|>1/2, three gauge modes and one physical mode at
  |λ₁| = 100.1535 ± 0.0009;
- seq 345–347: the edge case is fixed and the script rerun to the end (the eigenvalue lines of its output are cut).
  seq 346 writes the log entry "END-TO-END TEST" (test background 136×400): exactly 4 eigenvalues of S_B with
  |z|>1/2, λ₁ in −100.15347 ± 9.1·10⁻⁴.

Two further pointers:
- seq 553 (2026-12-23 12:30 UTC): the log entry "PIPELINE COMPLETE". On the final background the pipeline gives the
  existence proof and an enclosure λ₁ = 100.1534656 ± 9.5·10⁻⁸ (Theorem 2 quotes the sharper one of `correction.py`,
  F9).
- seq 4231–4232 (2026-12-24 08:54 UTC): the last run of the run's `summary.py`, "ALL INEQUALITIES HOLD" (that
  version also checks F23 and F24, which this package leaves out); seq 4241 is the agent's final message, and
  seq 4242, the session's result event, repeats it.

## How it was made
From the redacted Claude Code `stream-json` export of the session (redactions below) in two steps, without editing by
hand:
1. A preparation step drops the 1502 Claude Code heartbeat events (`tool_progress`), marks the subagent events, and
   cuts long tool outputs and inputs (rule below).
2. The site's converter `trace/pc_trace.py` from the openrsi-physics repository (sha256
   45d3e3e4ac805aaddb0da9ba12e7ccae16e4960ad534d4e1bf2ee82167ed778c) writes `session.jsonl` and `manifest.json`;
   `session.jsonl` was then compressed to `session.jsonl.gz`, with no change to its content.

Cut rule, to keep the file small. A cut keeps the first and last halves of the allowed length and replaces the middle
by `[... N characters cut]`:
- tool outputs are cut to 1000 characters: 910 outputs, 6,468,982 characters cut;
- tool outputs that are mostly numbers (tables: over half of the non-space characters are digits or
  `. - + e , [ ] ( ) | : /`) are cut to 400 characters: 466 outputs, 803,415 characters cut;
- string fields of tool inputs (commands, code) are cut to 2000 characters: 297 inputs, 748,094 characters cut.

Messages and reasoning are not cut. The final code is in `verify/`. The full uncut record is available on request.

## Redactions
Removed to protect private data (automatic, then checked by a scan for keys, tokens, e-mail addresses, private
paths, user and host names). The counts of the first six items are those of the export; some of these places lie
in cut parts of `session.jsonl`.
- strings of the form of an e-mail address replaced by `<email>`: 141. According to the audit of this package, about 116 of them are not addresses but matrix products in quoted code, such as `A@B.T`, so code quoted in the record is changed at those places; the others are mostly authors' addresses in downloaded papers
- IP addresses replaced by `<ip>`: 12 (11 private, 1 public: the run's egress address in a block page)
- block-page identifiers replaced by `<omitted>`: 3
- the cluster file-system name in `df`/`mount` output replaced by `<fs>`: 11
- environment metadata of the session start event (plugin, skill and command lists) dropped: 9 fields
- keys, tokens, private paths, user names, host names: 0 found and replaced
- by the converter: the container's home-directory name replaced by `[removed]` (66, written `/home/[removed]`), and
  3 strings of the form of an e-mail address replaced by `[removed: email]`. All 3 are the numba decorator `@nb.njit`
  after a line break in quoted code (seq 3063, 3115), so the code is changed at those places, and the `text` of these
  two tool calls is no longer valid JSON.

Removed to keep the file small; none of it is readable content:
- base64 image and file contents (plots and pages of downloaded papers) replaced by a length note: 23
- encrypted `signature` fields of thinking blocks (opaque to anyone but the model provider): 1686; the readable
  thinking text is kept
- `tool_use_result` fields, a structured duplicate of the tool output: 1607
- `system`/`thinking_tokens` streaming events, which carry only token counts: 22357
- Claude Code heartbeat events (`tool_progress`): 1502

Not carried over by the converter. None of these is reasoning or tool output:
- 1494 Claude Code bookkeeping events: task_started 553, task_notification 553, task_progress 204, status 105,
  background_tasks_changed 44, task_updated 34, notification 1. Their descriptions repeat those of the tool calls,
  and they add status (completed or failed), durations and a stop-hook notice;
- per-message token usage and the cost fields (the cost is in `run.json`);
- the session-start metadata beyond model and version;
- the link from a subagent event to the Agent call that started it; only `"agent": "subagent"` is kept.

Inside the run the working directory was `/workspace` in a container.

## How to check it
With `pc_trace.py` from the openrsi-physics repository (Python 3.8+, no other packages), from the package root:

    gunzip -k trace/session.jsonl.gz && sha256sum trace/session.jsonl && python3 pc_trace.py check trace

The checksum should match the one above, and the check prints `OK` and the event counts by type.
To read the record without unpacking it: `zcat trace/session.jsonl.gz | head`.
