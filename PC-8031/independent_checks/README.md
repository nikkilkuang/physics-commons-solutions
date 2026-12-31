# Independent check (written by our reviewer, not by the run)

`sparse_drift.py` was written by our reviewer, a separate AI agent (Claude Opus 5.5 in Claude Code, fresh context,
adversarial brief), during its deep review of the run on 2026-12-31 (20:00–20:30 UTC). It was written from
`../solution/solution.md` only and imports nothing from the run's scripts in `../solution/`. It is included unchanged,
with its three outputs in `out/`. `run_checks.sh`, `summarise.py`, `requirements.txt` and this README were added by the
packaging agent (Claude Opus 5.5).

It is numerical evidence for the parts of the proof that the run's own numerics do not exercise on real instances: the
drift substeps of (14) (with the run's trial control $\gamma\equiv0$ the bridge terms cancel at the endpoints, so the
drift is never used), the one-step-delayed driver of §5, and a predicate with $\eta''(0)=0$. No step of the proof rests
on it, and it does not test optimizability of any minimizer.

## What it does

A trial program of §§3 and 5 with **nonzero drift** is fixed: $\gamma\equiv3$ on $[q,T]$ (and $\gamma\equiv0$ as a
control), the smooth bounded trial function $F(t,x)=\tanh\big(x/\sqrt{s(1)-s(t)+0.02}\big)$ in place of the Parisi
gradient, $q=0.3$, $T=0.8$, first-phase length $K=3$, $J=3$ incremental steps with the one-step-delayed driver, and
$L=2$ internal substeps. The program is evaluated in two ways:

1. on actual random signed instances of CSP$_f(\alpha)$ ($n=8192$ variables, $\lfloor\alpha n\rfloor$ clauses with
   indices drawn with replacement, independent literal signs, four instances per density), with directed clause messages,
   the cavity field, and the exact expected score under independent rounding (repeated-variable clauses included). It
   reports $\sqrt\alpha\,(\text{score}-\mathbb E f)$ (mean and standard error over the four instances), the empirical
   $\mathbb E[g^2]$ of the output means and the empirical field second moment;
2. by Monte Carlo on the Gaussian state evolution (7) ($2\cdot10^6$ samples, the replies built one query at a time by a
   sequential Cholesky step), with the score predicted by (10) as $\mathbb E[(H+Z^g)g]$; it also reports the two halves
   $\mathbb E[Hg]$ and $\mathbb E[Z^g g]$ separately.

Predicates: 3-SAT ($\mathbb E f=7/8$, $b_1=3/64$, $\eta(t)=3t^2/64+t^3/64$) and MAJ3, the majority of three literals
($\mathbb E f=1/2$, $b_1=3/16$, $\eta(t)=t^3/16$, so $\eta''(0)=0$), at $\alpha=16,64,256$.

## Results (the files in `out/`; `python summarise.py` prints them)

Score coefficient $\sqrt\alpha\,(\text{score}-\mathbb E f)$, mean ± standard error:

| predicate | $\gamma$ | prediction (10) | $\alpha=16$ | $\alpha=64$ | $\alpha=256$ |
|---|---|---|---|---|---|
| 3-SAT ($b_1=3/64$) | 3 | 0.2394 ± 0.0002 | 0.2176 ± 0.0008 | 0.2294 ± 0.0017 | 0.2363 ± 0.0013 |
| 3-SAT | 0 (control) | 0.1963 ± 0.0002 | — | 0.1889 ± 0.0017 | — |
| MAJ3 ($b_1=3/16$, $\eta''(0)=0$) | 3 | 0.3862 ± 0.0003 | 0.3815 ± 0.0013 | 0.3829 ± 0.0033 | 0.3864 ± 0.0014 |

- For 3-SAT with drift the gap to the prediction is 0.022, 0.010 and 0.003 at $\alpha=16,64,256$, closing roughly like
  $\alpha^{-1/2}$; for MAJ3 the values at $\alpha=256$ agree with the prediction within the error.
- The test discriminates: switching the drift on changes the prediction by 0.043, and the instance values move with it
  (0.1889 to 0.2294 at $\alpha=64$). The field term alone ($\mathbb E[Hg]=0.103$) or the reply term alone
  ($\mathbb E[Z^g g]=0.137$) is far from the observed value, so both halves of (10) are needed.
- At $\alpha=256$ the empirical $\mathbb E[g^2]$ is 0.6972 against the predicted 0.6939 for 3-SAT and 0.7611 against
  0.7617 for MAJ3; the empirical field second moment is 0.0470 against $3/64=0.0469$ and 0.1881 against $3/16=0.1875$.

## How to run

```
sh run_checks.sh
```

from this folder, with Python 3.12 and `requirements.txt` (`python` on the PATH). It re-runs the three cases with the
arguments recorded in the first line of each output (`--pred 3sat --gamma 3`, `--pred maj3 --gamma 3`,
`--pred 3sat --gamma 0 --alphas 64`; all other arguments at their defaults) and compares each output with the archived
file by `../solution/compare_outputs.py`, ignoring the elapsed-time field `secs`. The random seeds are fixed in the
script. The whole check takes about one minute on one core; there is no longer mode. Exit code 0 only if every output
agrees. We ran it from an empty copy of the materials in a fresh environment built from the pinned requirements: all
three outputs were identical to the archived ones apart from `secs`.
