# Outputs of our runs of the checks (written for this submission)

All runs were made on 2 January 2027 from an empty copy of these materials, in a fresh virtual environment built from
`../requirements.txt` (Python 3.12.16), single-threaded, on one compute node. Absolute paths of the work folders are
shown as `<work>` and `<materials>`.

- `verify/`: `bash verify.sh <folder>`; `verify/out/summary.txt` lists every step with its exit code and every
  comparison with the shipped file; `verify/out/join_Wilson.json` and `join_E3.json` are the results of our join check.
- `replay_sample/`: `bash replay.sh sample <folder> 7`: 41 records of each marked forest (40 random, seed 20270102, and
  the root) and 43 reflection records (the 15 chart roots, 10 random records and their ancestors), rebuilt with Zig
  0.14.1 and compared byte for byte with the stored records. `summary.json` of each part gives the numbers;
  `records.jsonl` has one line per record.
- `zig_record/`: the one record of the reviewer's sample check (`../separate_checks/iv_sample/REPORT.md` §3.5) that
  gave a different, also complete, tree when built with g++ 11.4: replayed with Zig 0.14.1 (`zig_*`: byte for byte)
  and with g++ 11.4.0 (`gxx_*`: report and summary differ, as in the sample check).
- `full_replay_Wilson.txt`, `full_replay_E3.txt`, `full_replay_reflection.txt` and `full_replay/`: `bash replay.sh
  marked-Wilson`, `marked-E3` and `reflection-all` (all records of both forests and of the fifteen reflection charts,
  rebuilt with Zig 0.14.1 and compared byte for byte), each run once from a new empty copy with many single-threaded
  jobs. Each `.txt` file gives the exit code, the number of matched records, the visits, the core time and the wall
  time; `full_replay/<part>/` has the per-record results (`records.jsonl`), `summary.json` and the output of
  `replay.sh`.
