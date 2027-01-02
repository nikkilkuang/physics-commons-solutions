# Separate checks by our reviewer

The code in this folder was written from scratch by our reviewer, a Claude Code agent (Claude Opus 5.5), during the
deep review of the run on 2 January 2027. It shares no code with the run. This README was written for the package;
the code and the stored outputs are the reviewer's, unchanged, except that the three fixed paths of `compare.py`
became arguments and that the first comment line of `chk.c` calls it a separate checker (the reviewer had written
"Independent"). It is a separate check by our reviewer, not a check by a human, and it covers samples, not the
whole census.

## What each file tests

| File | What it does |
|---|---|
| `chk.c` | Reads graph6 lines. For each graph it computes the chromatic polynomial by a frontier dynamic programme that counts partitions into k independent classes (P = Σ a_k (q)_k), converts exactly to monomial coefficients with 128-bit integers, and checks the coefficients 1 and −m. It then tests both disks, \|q\| < 25/6 and \|q − 1\| < 25/7, by exact integer root squaring (GMP) with strict leading-term dominance on the unit circle (Rouché), up to 7 squarings. Graphs it cannot certify are printed as `H` lines for `stage2.py`; the summary lines `S n m count pass hard` give the counts per order and edge count. `-p` prints every polynomial. |
| `stage2.py` | For the undecided graphs: certified root isolation with python-flint (Arb); for graphs with roots outside the disks, it finds the K₄,₄ components by its own code, divides out P_{K₄,₄} to full multiplicity and certifies the rest strictly inside both disks. Writes one JSON summary per input (`FAILS` lists any graph it could not certify). |
| `test_chk.py` | Validates `chk` on 403 graphs (400 random graphs of maximum degree at most 4 on at most 9 vertices, K₄,₄, K₅, C₉) against brute-force colouring counts at q = 0, …, 5. |
| `my_burnside.py` | Burnside count of unlabeled simple graphs on n vertices with all degrees in [dmin, dmax] (default [2, 4]), by number of edges. |
| `my_burnside_h.py` | The same, also by the number of vertices of degree 3 or 4 (keys (edges, branch vertices)). |
| `compare.py` | Compares the `stage2.py` outputs with the run's receipts (count, edge buckets and K₄,₄ cases per residue; full orders for n ≤ 13). |
| `run_checks.sh` | Written for the package: builds `chk`, runs `test_chk.py`, one replay and the Burnside count of the same order. |
| `out/` | The reviewer's outputs: `json/` (one summary per replayed order or residue), `compare.txt` (the comparison with the receipts), `burnside_13.txt` to `burnside_16.txt`. |

## What the reviewer found (`out/compare.txt`)

- Every core of orders 3 to 13 (38,588,139 graphs, order 13 in 8 residues): the count, every edge bucket and the
  exceptional graph6 strings agree exactly with the run's census; every other graph is strictly inside both disks.
- Order 14, residues 84, 94, 105, 114 and 117 of 128 (16,430,997 graphs); order 15, residues 19 and 92 of 128
  (83,414,746 graphs); order 16, residues 22, 117, 320, 1481, 1502, 1944, 1978 and 1997 of 2048 (122,108,495 graphs,
  covering every production kernel); 4-regular order 19, residue 933 of 1024 (11,652,232 graphs). The residue
  counts, edge buckets and K₄,₄ cases agree with the receipts (at order 14, which has no residue receipts, the 4 K₄,₄
  cases are among the archived 39).
- 272.2 million graphs in all, no failure: the only graphs that the root squaring left undecided were the unions
  with K₄,₄.
- The Burnside counts agree with the run's inventory at every order and edge count (`burnside_16.txt`:
  59,552,897,285 cores at order 16, 16 to 32 edges). `my_burnside_h.py 16` gives 399,666,407 cores with at most nine
  vertices of degree 3 or 4 (the run's low-branch replay), and `my_burnside.py 19 4 4` gives 11,946,592,242.

## How to run

From the folder above this one, after `sh verify.sh` (which builds `geng` into `work/portable-reference/`), with a C
compiler, the GMP library (`libgmp.so.10`; `chk.c` declares the few GMP functions it uses itself, so no header is
needed) and, for `stage2.py`, python-flint 0.9.0 (`requirements.txt` of the folder above):

```sh
sh separate_checks/run_checks.sh                 # all of order 12: 3,371,683 graphs, a few minutes
sh separate_checks/run_checks.sh 16 1103 2048    # one order-16 residue, 14,921,760 graphs
```

Set `PYTHON` to an interpreter with python-flint and `CC` to the compiler. Outputs go to
`separate_checks/work/`. The first argument is the order, the other two the residue and the modulus of `geng`.

## Cost

`test_chk.py` takes about 15 s; each Burnside count through order 16, and the 4-regular count at 19, under 10 s.
With `stage2.py`, the checker took 132 µs per order-16 graph on one core in the reviewer's eight order-16 replays
(122,108,495 graphs in 16,165 s), so about 35 minutes for residue 1103 and about 2,200 core-hours for all of order
16; the whole of order 12 takes under 3 minutes.
