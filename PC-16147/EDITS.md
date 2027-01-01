# Changes to the run's files

These materials are made from a copy of the run's final folder, taken after the run had ended (2027-01-01 06:27:17 UTC). Every file from the run is unchanged except for the edits below (made by us, the submitter, with `build_pkg.py`; each marker occurs exactly once in the run's file, unless a number of places is given). Where the removed text restates the instructions of the run, it is described instead of quoted.

## Edits

### 1. `README.md`: same model; files not in the materials
Why: the run's reviewers are subagents of the same model as the author, not independent; the run's `reviews/` is not part of these materials.

Before:

````
**Reviews** (`reviews/`). These are internal checks, not external referee reports: separate AI agents, started by the author with a fresh context,
````

After:

````
**Reviews** (the run's `reviews/`, not part of these materials; each reviewer's session, ending with its report, is in `trace/subagents/`). These are internal checks, not external referee reports: separate AI agents of the same model as the author (Claude Opus 5.6), not independent, started by the author with a fresh context,
````

### 2. `solution/solution.md`: same model; files not in the materials
Why: the run's reviewers are subagents of the same model as the author, not independent; the run's `reviews/` is not part of these materials.

Before:

````
"Review 1" to "review 14" are internal checks (folder `reviews/`). Separate AI agents, started by the author with a fresh context,
````

After:

````
"Review 1" to "review 14" are internal checks (folder `reviews/` of the run, not part of these materials; each reviewer's session, ending with its report, is in `trace/subagents/`). Separate AI agents of the same model as the author (Claude Opus 5.6), not independent, started by the author with a fresh context,
````

### 3. `solution/solution.md`: files not in the materials
Why: it refers to files of the run that are not part of these materials.

Before:

````
(reviews/review1_dimension.md)
````

After:

````
(its session: `trace/subagents/review1_dimension-a57743b4ab2161411/`)
````

### 4. `solution/code/README.md`: files not in the materials
Why: it refers to files of the run that are not part of these materials.

Before:

````
(needs the folder `reviews/review13_code`)
````

After:

````
(needs the folder `reviews/review13_code` of the run, which is not part of these materials; the stored outputs are `data/out/s4_k1000_complete_*.txt`)
````

### 5. `log.md`: header note
Why: header note for the submission.

Before:

````
# Work log, PC-016147 (append-only; all timestamps from `date -u`)

````

After:

````
> **Header note (added for the submission).** This is the run's work log (append-only, times from `date -u`), from the
> start of the run (2026-12-31 06:41 UTC) to its last entry (2027-01-01 06:27:02 UTC); the run ended by itself at
> 06:27:17 UTC. It is shipped as the run wrote it, except for the edits listed in `EDITS.md`: two paths of the run's
> container are rewritten, and the two entries that record the run's milestones, one quotation of a reminder of the
> run's time limit and the run's statements that it published nothing are replaced by markers in square brackets (they
> restate the run's instructions, which are not published). It records intermediate states and claims that were later
> changed; the submitted claims are those of `README.md` and Section 0 of `solution/solution.md`. "Stop hook" entries
> answer the reminders of the time limit that the tool environment gave when the agent tried to stop. Reviews 1 to 14
> are fresh-context subagents of the same model as the author, not independent; their reports (`reviews/`) are not
> included, and their sessions are in `trace/subagents/`. Also not included: the run's `plan.md`, `work/` (scratch
> files and earlier lists), `sources/` (downloads) and `solution/data/second/` (see `README.md`).

---

# Work log, PC-016147 (append-only; all timestamps from `date -u`)

````

### 6. `log.md`: milestone label
Why: the milestones of the run are set by its instructions, which are not published.

Before: (not quoted) the entry recorded the first milestone of the run as reached, in the words of the run's instructions.

After:

````
[entry on a milestone of the run removed: it restates the run's instructions]
````

### 7. `log.md`: milestone label
Why: the milestones of the run are set by its instructions, which are not published.

Before: (not quoted) the sentence recorded the second milestone of the run as reached, in the words of the run's instructions.

After:

````
[entry on a milestone of the run removed: it restates the run's instructions] Review 2 PASS WITH FIXES and all its fixes made (12:12). 
````

### 8. `log.md`: container path
Why: absolute path of the run's container.

Before: (not quoted) the absolute path of the run's working folder in its container, in quotation marks.

After:

````
(no absolute path of the run's container left)
````

### 9. `log.md`: container path
Why: absolute path of the run's container.

Before: (not quoted) "the empty folder <absolute path of the run's working folder>/data (rmdir)".

After:

````
the empty folder `data/` at the top level of the run's folder (rmdir)
````

### 10. `log.md`: quotation of the runner
Why: wording of the run's instructions, which are not published.

Before: (not quoted) a quotation of the note that the reminder of the time limit carried (part of the run's instructions).

After:

````
2 h 48 min left, [quotation of the reminder removed: it is part of the run's instructions]. 
````

### 11. `log.md`: statement on publication
Why: the statements answer a rule of the run's instructions, which are not published.

Before: (not quoted) eight times the run's statement that it had published, pushed and uploaded nothing (it answers a rule of the run's instructions).

After:

````
[statement on publication removed]
````

### 12. `log.md`: cadence of status.json
Why: the remark answers a rule of the run's instructions, which are not published.

Before: (not quoted) a remark on the age of the previous update of status.json, which answers a rule of the run's instructions.

After:

````
status.json refreshed.
````

### 13. `status.json`: field `verified`
Why: the run's reviewers are subagents of the same model as the author, not independent.

Before:

````
confirmed by two further independent codes (reviews 1 and 3)
````

After:

````
confirmed by two further codes, written separately by reviews 1 and 3 (fresh-context agents of the same model, not independent)
````

### 14. `status.json`: field `verified`
Why: the run's reviewers are subagents of the same model as the author, not independent; the run's `reviews/` is not part of these materials.

Before:

````
Fourteen internal reviews (reviews/; separate AI agents with a fresh context, no external referees)
````

After:

````
Fourteen internal reviews (the run's reviews/, not part of these materials; their sessions are in trace/subagents/; separate AI agents of the same model as the author, with a fresh context, not independent, no external referees)
````

### 15. `status.json`: field `milestones` removed
Why: the milestones of the run are set by its instructions, which are not published.

Before: (not quoted) the two milestones of the run's instructions, with their due times, done flags and evidence.

After: (removed)

## Files left out

`solution/data/second/`: the second determination of 35 lists with other windows, used only for the search for lost zeros (Section 3.2 of `solution/solution.md`); 85,995,870 bytes. It is regenerated by the commands of Section 9, step 2, of `solution/solution.md` (see `README.md`). The files:

| file | bytes | sha256 |
|---|---|---|
| `solution/data/second/d10_A2_full_1e4.npz` | 2,245,078 | 8279359953c3fb90c70045d9f04e824762aece237a3178b33e92ed5df15237a1 |
| `solution/data/second/d10_A2_log_4_5.npz` | 791,950 | 45595c6d75646e6d307f966c26ca6eabd2d2708716579ef22a2d88da5bbc97a8 |
| `solution/data/second/d10_A2_log_5_6.npz` | 719,526 | 8c8e043c74d016f7211a1ec889e66a47de95716c9eb476dd3a9c9c58497103ac |
| `solution/data/second/d10_E_full_1e4.npz` | 4,784,850 | 4b544607e7ebef313fa152fe01bb47f99c0acc816dedf566d05663e386e7ab14 |
| `solution/data/second/d10_E_log_4_5.npz` | 827,130 | fce37b4fff9bc7936710515ea1c07355cd1608dfccf8f28aab7c8f4e40e76225 |
| `solution/data/second/d10_E_log_5_6.npz` | 765,626 | 456d71836aa59e4e9dfbc1bb35c6b3b3452f41c08235edc3e3b471db43212b69 |
| `solution/data/second/d10_T1_full_1e4.npz` | 7,026,694 | bc97bb68353c890c74794c452838536eb5958f4faf60ea70edde3819211e2920 |
| `solution/data/second/d10_T1_log_4_5.npz` | 827,302 | 69d8859bb2cbc0e2166fa9aa96fd5e4c242847e21dc044fa0001a362c7949e17 |
| `solution/data/second/d10_T1_log_5_6.npz` | 800,862 | 38704be2cdc601ce3fa45aba018ef596f565c4df49ab10dc32da4d34e6a9c332 |
| `solution/data/second/d10_T2_full_1e4.npz` | 7,265,374 | 57a215854ff45c1e1b7afe3dd799655d5cedc17aa3903bb2ce88480df62f69c4 |
| `solution/data/second/d10_T2_log_4_5.npz` | 845,182 | d1a3d2a1e4a551293ba76838f63d029c4e11d5f2394cf17175858a847f2cd95c |
| `solution/data/second/d10_T2_log_5_6.npz` | 809,670 | f94f4d99ada696a33753c1cbd9e37d8f7a578a43158982b6e727594aa9685df1 |
| `solution/data/second/d6_A2_full_1e4.npz` | 1,864,654 | 4ffdf5ea7498e3a81a1249a7666a48c6580e2023a28e9c5ba83f3480da079ff0 |
| `solution/data/second/d6_A2_log_4_6.npz` | 2,446,054 | f0db82a1f6802a13629ea36fc30d308310707eb93fac425aec2134d7c84adc76 |
| `solution/data/second/d6_E_full_1e4.npz` | 3,885,042 | af094b6472fc0cf76547266cf955d4c58bfaf465986f36d7212b783a95b6b8e9 |
| `solution/data/second/d6_E_log_4_6.npz` | 2,528,586 | 58a2ed0605db3363b41f384080ccfc1c0503cd5908edbab96e98a6dc69fc9f62 |
| `solution/data/second/d6_T1_full_1e4.npz` | 5,738,758 | 2c4615d89733eb8f0cd59121cdee06e9a10008396cfac5d478ff339e2eae2d37 |
| `solution/data/second/d6_T1_log_4_6.npz` | 2,588,734 | 3947c0ca7adb79bd8459434956eab9e0cbce4bc8733f147a706308f47268ca94 |
| `solution/data/second/d6_T2_full_1e4.npz` | 5,893,006 | 5bf2ae1e0b0122ca7f3e34ebc268e0d88997052d69b41e9e7598cf0cb56d9775 |
| `solution/data/second/d6_T2_log_4_6.npz` | 2,605,774 | ec4fdf36bed5fefba5d5ddee2cfc9b9e2263873bca09ad12762dc2539a926bb2 |
| `solution/data/second/d8_A2_ext_6_7.npz` | 770,166 | c3140a0a98437c736f0fda694e0f3a1c0f71a5b0a36d5a7ada7e929ce7855a23 |
| `solution/data/second/d8_A2_full_1e4.npz` | 2,297,374 | 82722389bc47d6df3f2e24c351acbf1677e9428875b4f64a4cbb529cb20c35f9 |
| `solution/data/second/d8_A2_log_4_5.npz` | 861,646 | 3b6e8cd50b23da3649ac7ec47cf7423434afb5c6582ed70b706a0a8e08d163ee |
| `solution/data/second/d8_A2_log_5_6.npz` | 747,702 | 8dc16b10fb22f0d51b21df099279a56071daaf98bb683a7c0f1f9d62810db499 |
| `solution/data/second/d8_E_ext_6_7.npz` | 772,058 | 173d3438c712aafb5fcdd032040f2378bf64f1bab876eac3e37c7b2e32f1841e |
| `solution/data/second/d8_E_full_1e4.npz` | 4,835,298 | c89b6412fdfbf5917a7d94121170a857007ec53644835f594ad784f56284a8dc |
| `solution/data/second/d8_E_log_4_5.npz` | 896,442 | 80737e9991df4432cf18f631c640efd4cf0f69f3d1686e5a1cbe8beb643a5bd8 |
| `solution/data/second/d8_E_log_5_6.npz` | 798,074 | 17161d81d9a080ed08f743fe92eb9093b6a6b346b42b478fa96be2067ee01f91 |
| `solution/data/second/d8_T1_ext_6_7.npz` | 786,534 | c7b09a0728083d86f23a96b6dc9a3d3f99d15a8563cada25b3e7f6aded84d9d6 |
| `solution/data/second/d8_T1_full_1e4.npz` | 7,127,278 | e35b86981ac56022ed7d4003e43192014a4ffd2a17913fbf7cad7a4d744decd6 |
| `solution/data/second/d8_T1_log_4_5.npz` | 903,118 | e71c17a9661704a3c95830d7bae893c2fe6c92e5be6fc6d857cad2a0559738b9 |
| `solution/data/second/d8_T1_log_5_6.npz` | 845,886 | 156160cc0e5c691184ba4e7f34f8c7c7cc16d6a8ecff81b1eb726c1ca36c9a67 |
| `solution/data/second/d8_T2_full_1e4.npz` | 7,325,158 | 2437503759f8d8d94fc1f16bca84cfb961d9ca4b2d75e914980f396504ad7da4 |
| `solution/data/second/d8_T2_log_4_5.npz` | 916,582 | c56ddcb76fbc684c9a386d281604a1787a22b6724450430ce3964130e5801092 |
| `solution/data/second/d8_T2_log_5_6.npz` | 852,702 | 554e89febc6c2ea6159b6d4ff1b804300fd39bcacf7558b517c09157801ee00c |

Not included at all: the run's `reviews/` (the 14 reports and the reviewers' code), `plan.md`, `work/` (scratch files and earlier lists) and `sources/` (downloads). The reviewers' sessions, each ending with its report, are in `trace/subagents/`.

## Files added

- `README.md`: our header above the run's README (the run's README, edited as above, follows the line).
- `solution/code/requirements.txt`: pinned versions for the reproduction of the fits.
- `check_output.txt`: our re-run; `EDITS.md` (this file); `SHA256SUMS.txt`; `trace/`.
