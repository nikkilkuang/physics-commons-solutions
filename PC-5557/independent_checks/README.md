# Independent check (written by our reviewer, not by the run)

`check_upper.py` was written by our reviewer, a separate AI agent (Claude Opus 5.5 in Claude Code, fresh context,
adversarial brief), during its deep review of the run on 2027-01-01 (04:56–05:26 UTC). It was written from the run's
text only, imports nothing from the run's scripts in `../solution/` and uses only the Python standard library
(`fractions`, `itertools`, `random`). It is included unchanged, with its stored output `check_upper.out`. This README
was added by the packaging agent (Claude Opus 5.5).

## What it checks

The two one-batch classical-witness verifiers that give the upper bounds of the fixed-language section of
`../solution/solution.md` ("Classical-witness verifiers at the two ends of the bound" and "Matching the all-gap lower
bound in total queries"), in exact rational arithmetic, on 26 random small instances (K ≤ 3 symbol rows, Q ≤ 8,
m ≤ 4 columns; fixed seed 20270101):

- the random-subset sign of one sampled column slot, with its pairs of bits read by one coherent XOR call each (the
  two-address parity call is simulated as an explicit state vector): its mean equals the product of the slot bits, and
  it uses at most ⌈(K+1)/2⌉ = ⌈R₀/2⌉ calls;
- the one-sample estimator has mean H/U and the two-sample (paired-readout) estimator mean H²/U², with U = mQ^K;
- for every even witness claim v ≤ m, the four-way mixture of the general-threshold verifier accepts with probability
  exactly 1/2 − (H−v)²/(8U²), equation (178);
- the perfect-completeness verifier rejects with probability exactly (H−v)²/(4U²).

It checks these identities on small instances by exhaustive enumeration of the random choices; it does not check the
lower bounds or any asymptotic statement, and no step of the proof rests on it.

## How to run it

From the materials folder (any Python 3; no packages needed):

```sh
set -o pipefail; python3 -I -B independent_checks/check_upper.py | diff - independent_checks/check_upper.out && echo identical
```

The stored output is one line: "independent upper-bound checks passed on 26 random instances: (178) acceptance, (C) rejection, max calls per sign = ceil((K+1)/2) = ceil(R0/2)"
