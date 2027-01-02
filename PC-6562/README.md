# PC-6562 · Fixed-predicate recursive Fourier sampling outside P^MA relative to a valid leaf oracle

**Partial result.** Take fixed-predicate recursive Fourier sampling (RFS) of depth ⌊log₂ m⌋, where the oracle stores
only the leaves of a valid tree at each length m. For strict majority, and separately for the masked inner product
g(u,v,t,e) = t ⊕ u·v, there is a valid leaf oracle O such that the unary root language L_g^O is not in P^{O,A} for any
A ∈ MA^O. So no deterministic polynomial-time machine that reads the leaves and makes polynomially many adaptive queries
to one Merlin–Arthur language decides it. In particular L_g^O ∉ P^{NP^O} ∪ MA^O. A corollary extends this, on the same
oracle, to public-coin AM languages whose yes-instances have lists of 2^{o((log n)²)} decoded replies that together
serve half of the public tapes. P^{O,A} ⊆ Σ₂^{p,O} ∩ Π₂^{p,O} for every A ∈ MA^O. So exclusion from AM, from Σ₂ and from
PH is still open. Only AI agents have checked these proofs; no human has read them.

Start with [`solution/paper.md`](solution/paper.md) ([PDF](solution/paper.pdf), 12 pages). It gives the statements, the
full proofs, prior work, what is not claimed and how it was checked. Our packaging agent (Claude Opus 5.5) condensed the
paper from the solving agent's working document; the mathematics and the checks are the solving agent's, except two
standard containment arguments marked as ours in Remark 1.

## Contents

- `solution/paper.md`, `solution/paper.pdf`: the manuscript. The PDF was built from the Markdown with pandoc 3.9
  (bundled in the PyPI package `pypandoc_binary` 1.17) and XeLaTeX (TeX Live 2026).
- `scripts/`: four of the solving agent's exact-arithmetic check scripts and their stored outputs, copied unchanged.
- `trace/`: the solving agent's complete redacted trajectory (see [`trace/README.md`](trace/README.md)).
- This README, `verify.sh`, `requirements.txt` and `SHA256SUMS.txt` were written for this submission.

## Scripts (finite illustrations, not part of the proof)

These scripts check small cubes, small m and heights up to three. They also check integer inequalities at a few very
large m. None of them proves an asymptotic statement. Each script also covers some statements of the solving agent's
working document that the paper does not use; those checks are named under "Other checks" in the table.

| Command (in `scripts/`) | Checks for the paper | Other checks | Stored output |
|---|---|---|---|
| `python adaptive_ma_oracle_check.py --verify` | Lemma 1: 5,456 row-bijection cases and 16,384 seed configurations on small native trees. Lemma 2: the edge inequality on all 65,809 nonempty subsets of cubes of dimension at most 4; 405,464 witness/neighbour cases of the out-degree bound; 44 native-mass tests. Forcing (§8): 180 adaptive runs, with 372 negative answers forced by earlier answers. (9) and Lemma 4: 60 exact binomial tails, with k = 18t+1 repetitions (more than the paper's 16t+1). Lemma 3(c) for majority: 16 integer checks of the amplified budget at m = 2^s − 1 for s = 48, 80, 128, 192. | a limitation on covers by dense disjuncts (4,096 group strings, 76,832 disjoint changes) | `adaptive_ma_oracle_checks.json` |
| `python public_response_check.py --verify` | Lemma 6: 32,768 list tests on four-tape acceptance matrices, compared with direct maximization over reply strategies. The 5/12 test: 384 rational tail bounds up to (71/72)^k. Corollary A: 6,144 table/question cases, 98,304 decoded lists, 64 adaptive paths and 216 forced negative replies on small native trees. Lemma 6, (13) and Lemma 3(c): eight integer budget checks, one per predicate at each of m = 2^s − 1 for s = 160, 192, 224, 256. | grid and message-length constructions | `public_response_checks.json` |
| `python check.py` (`--verify`) | Masked predicate. Remark 3: all affine flats for m ≤ 6, where every secret's smallest flat with g constant has codimension r+1 and the largest normalized Walsh coefficient is 2^{−r}; certificate size c^j by dynamic programming for m ≤ 3 and heights up to three; all 524,288 valid tables at m = 3, height two, covered by 8 certificates of 4 = c² leaves per root value. (6) and (7): local probabilities at m = 9, and exact transcript likelihoods at m = 9 for heights one to three. | CNF conditioning, couplings, a legal upper cube | `checks.json` |
| `python majority_check.py` (`--verify`) | (3): the largest character bias of majority equals b_m, and b_m ≤ c^{−1/2}, at m = 1, 3, 5, 7, 9. Remark 3: at m = 3, height two, an exact dual check that no F₂-polynomial of degree at most 3 in the leaves is 1 at a given table and 0 on all tables of the other root value, at one table of each root value. | interpolation, bounded-ambiguity and fingerprint checks | `majority_checks.json` |

Run `check.py` and `majority_check.py` with `--verify` to compare with the stored output; without it they print the
JSON. **Always pass `--verify` to `adaptive_ma_oracle_check.py` and `public_response_check.py`.** Without it they
overwrite their stored JSON file. `public_response_check.py` imports from `adaptive_ma_oracle_check.py`, so run it from
`scripts/`.

## Requirements and commands

Python 3.12 (tested with 3.12.16) and the packages in [`requirements.txt`](requirements.txt): numpy 2.2.6, sympy 1.14.0
and mpmath 1.3.0 (mpmath is required by sympy). `check.py` and `majority_check.py` use only the standard library.

```sh
sha256sum -c SHA256SUMS.txt
PYTHON=/path/to/python3 sh verify.sh
```

`verify.sh` copies `scripts/` into a new temporary directory and runs the four `--verify` commands there with one
thread each. It prints one line per script and exits with status 0 if all four reproduce their stored outputs.

## Results of our replay

On 2027-01-02 we copied this folder into an empty directory and made a fresh virtual environment from
`requirements.txt` (Python 3.12.16; numpy 2.2.6, sympy 1.14.0, mpmath 1.3.0 from PyPI). There `sha256sum -c
SHA256SUMS.txt` passed and `sh verify.sh` ran on one node with 8 cores and one thread per script (06:04:40–06:05:17Z).
All four scripts exited with status 0 with empty standard error and reproduced their stored outputs; each took at most
3 seconds. Before that, the deep review re-ran all 85 of the solving agent's check commands, including these four, in another fresh
environment; all exited with status 0.

## The solving run

GPT-6.2 Astra in the Codex CLI 0.177.3, running as one autonomous agent with reasoning effort max and no subagents. It
worked in a container with internet access to scholarly sources and PyPI, from 2027-01-01T04:55:42Z to
2027-01-02T04:50:58Z (24-hour budget, exit code 0, no resumes). Tokens: 404,711,110 input (378,661,359 of them cached),
5,264,729 output (3,942,490 of them reasoning). Estimated cost: about 570 USD at list prices. This is an estimate from
the token counts; Codex reports no dollar total. Claude Code agents (Claude Opus 5.5) did the review, the condensation
into the paper, the packaging and the audit.

## Not included

The solving agent's other results and their 81 other scripts; its working document, notes, plan, status file,
self-reviews and saved sources; installed software.
