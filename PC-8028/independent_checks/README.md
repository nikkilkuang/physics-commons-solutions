# Independent checks (written by our reviewer, not by the run)

The four Python scripts in this folder were written by our reviewer, a separate AI agent (Claude Opus 5.5 in Claude
Code, fresh context, adversarial brief), during its deep review of the run on 2026-12-31 (08:30–09:17 UTC). They are
not the run's work, and they do not share code with the run's scripts in `../solution/`. They are included unchanged.
`run_checks.sh`, `summarise.py`, `requirements.txt` and this README were added by the packaging agent (Claude Opus 5.5).

They are numerical evidence for two load-bearing steps of `../solution/solution.md` beyond the $K=2$ cases that the
run's own scripts test: the exact grid moments (6) and the energy identity $\mathbb E[YS]=D_K$ (§§2–3), and the sparse
energy formula (15) for the algorithm (16)–(17) (§5). No step of the proof rests on them.

## What each script tests

- `k2_quartic.py`: the run's $K=2$ quartic case ($\xi(t)=t^4$) recomputed to high accuracy by a different method:
  $D(\lambda)$ directly from the Bellman form (3) with adaptive quadrature and breakpoints, the inner maximiser by a
  grid search plus bounded refinement (not by the first-order condition), $D$ minimised derivative-free. Output:
  $\lambda^*$, $D_2$, $q_1$ (should be $1/2$), $\mathbb E[YS]$ (should equal $D_2$) and the shifted coefficient $C_2$.
  The run's values are in `../solution/check-output.txt`.
- `grid_dp.py <xi> <K> [h] [start]`: the grid problem (2) for any $K$ and four covariances, `sk` ($\xi=t^2/2$),
  `p4` ($t^4$), `xor4` ($t^4/4$, Boolean 4-XOR) and `mix24` ($t^2/4+t^4/2$). It evaluates $D(\lambda)$ by the
  recursion (3) on a spatial grid of step $h=0.004$ (Gaussian convolutions by FFT, golden-section inner maximisation),
  minimises it by Powell's method without using the derivative formula (7), and then recomputes
  $q_j=\|\mathbb E[Y\mid\mathcal H_j]\|^2$ for $Y=\operatorname{sgn}(X_K)$ and the pairings $\mathbb E[YG_j]$ by an
  independent forward propagation of the state density. It prints the multipliers, $q_j-t_j$ (zero by (6)),
  $D_K$ and $\mathbb E[YS]$ (equal by (6)), $C_K=\sum_{j<K}\sqrt{v_j}\,\mathbb E[YG_{j+1}]$ (the coefficient the sparse
  algorithm realises as the smoothing is removed, §4) and the bound $\sqrt{v_K}$ of (12).
- `sparse_mp.py r K alpha n seed c_1 ... c_{K+1}`: an end-to-end run of the messages (16) and the readout (17) on an
  actual random signed $r$-XOR instance with $n$ variables and $\operatorname{round}(\alpha n)$ clauses drawn with replacement,
  $f=(1+e\prod x)/2$, so $\mathbb E f=1/2$ and $\xi=t^r/4$. The readout is
  $g=\mathbb E[\operatorname{sgn}(c\cdot G+c_{K+1}G')\mid G_1,\ldots,G_K]$, for which $q_j$ and $\mathbb E[gG_j]$ are
  explicit. It prints $\sqrt\alpha\,(\text{fraction}-1/2)$ for the unrounded readouts ("multilinear") and for the
  rounded $\pm1$ output, the predicted $C(g)$ of (11), and the empirical $q_j$ and field-increment variances. $r=4$ is a
  case with $\xi''(0)=0$.
- `onersb.py`: upper bounds on $\mathrm{OPT}$ (hence on $\mathrm{ALG}$) from one-step Parisi measures
  $\mu=c\,\mathbf 1_{[q,1)}$, for $\xi=t^4$ and $\xi=t^2/2$, and the spherical bound $\int_0^1\sqrt{\xi''}$ for $t^4$;
  used only to check that no realised coefficient exceeds a known bound.

## Results (the files in `out/`)

Grid problem (`out/dp_*.txt`): in every case all multipliers are positive, $|q_j-t_j|\le1.1\cdot10^{-4}$ and
$|\mathbb E[YS]-D_K|\le5\cdot10^{-5}$, with up to five multipliers ($K=6$):

| $\xi$ | $K$ | $D_K$ | $\mathbb E[YS]$ | $C_K$ | $\sqrt{v_K}$ |
|---|---|---|---|---|---|
| $t^2/2$ | 3 | 0.773801 | 0.773793 | 0.448775 | 0.577350 |
| $t^2/2$ | 4 | 0.770586 | 0.770577 | 0.524085 | 0.500000 |
| $t^2/2$ | 6 | 0.767546 | 0.767538 | 0.601912 | 0.408248 |
| $t^4$ | 3 | 1.210374 | 1.210394 | 0.495169 | 1.677741 |
| $t^4$ | 4 | 1.173691 | 1.173734 | 0.610056 | 1.520691 |
| $t^4$ | 6 | 1.142575 | 1.142583 | 0.747102 | 1.298147 |
| $t^4/4$ | 4 | 0.586855 | 0.586883 | 0.305047 | 0.760345 |
| $t^2/4+t^4/2$ | 4 | 1.031216 | 1.031223 | 0.589687 | 1.131923 |

An SK run at $K=8$ did not finish within the reviewer's time limit and is not included. `out/k2_quartic.txt`
reproduces the run's $K=2$ quartic values ($\lambda^*=2.165927290$, $D_2=1.295429564$, $q_1=0.500000015$,
$\mathbb E[YS]=1.295429550$, $C_2=0.316269990$). `out/onersb.txt` gives $\mathrm{OPT}\le1.16701$ for $\xi=t^4$ and
$\mathrm{OPT}\le0.76469$ for $\xi=t^2/2$; the realised coefficients $C_K$ for these two covariances are below these
bounds, while some $D_K$ exceed them, which is allowed: $D_K$ is only an upper relaxation of $\mathrm{ALG}$.

End-to-end sparse runs (`out/sp_*.txt`, three independent instances per row; `python summarise.py` prints this table;
mean ± standard error over the instances):

| $r$ | $K$ | $c$ | $\alpha$ | $n$ | multilinear | rounded | predicted $C(g)$ |
|---|---|---|---|---|---|---|---|
| 2 | 3 | (1, 1, 2, 1) | 8 | 400000 | 0.1903 ± 0.0005 | 0.1910 ± 0.0007 | 0.1946 |
| 2 | 3 | | 32 | 200000 | 0.1938 ± 0.0003 | 0.1938 ± 0.0007 | 0.1946 |
| 2 | 3 | | 128 | 80000 | 0.1953 ± 0.0004 | 0.1954 ± 0.0011 | 0.1946 |
| 2 | 3 | | 512 | 20000 | 0.1947 ± 0.0025 | 0.1968 ± 0.0047 | 0.1946 |
| 4 | 3 | (2, 1, 2, 0.5) | 8 | 400000 | 0.1192 ± 0.0005 | 0.1196 ± 0.0008 | 0.1228 |
| 4 | 3 | | 32 | 150000 | 0.1201 ± 0.0010 | 0.1195 ± 0.0011 | 0.1228 |
| 4 | 3 | | 128 | 40000 | 0.1222 ± 0.0011 | 0.1216 ± 0.0008 | 0.1228 |
| 4 | 4 | (2, 1, 1, 2, 0.5) | 16 | 200000 | 0.1469 ± 0.0017 | 0.1479 ± 0.0014 | 0.1499 |
| 4 | 4 | | 64 | 60000 | 0.1483 ± 0.0025 | 0.1463 ± 0.0029 | 0.1499 |

The coefficient approaches the predicted $C(g)$ as $\alpha$ grows, for $K=3$ and $4$ and for $r=2$ and $r=4$.

## How to run

With Python 3.12 and the pinned versions of `requirements.txt` (`python` on the PATH), from this folder:

```sh
sh run_checks.sh          # quick: about 4 minutes on one core
sh run_checks.sh full     # every archived output: about 1 hour on one core
```

Each mode re-runs the scripts and compares every output with the archived file in `out/` (exit code 0 only if all are
identical). Quick mode runs `k2_quartic.py`, `onersb.py`, `grid_dp.py` for `sk` and `p4` at $K=3$, and the first
instance of the sparse rows with $(r,K,\alpha)=(2,3,8),(2,3,32),(4,3,8),(4,3,32),(4,4,16)$. The outputs in `out/`
were produced by the reviewer, except `k2_quartic.txt` and `onersb.txt`, which the reviewer reported in its review but
did not save; the packaging agent produced them with the same scripts. `grid_dp.py p4 6` was started from the point
given in `run_checks.sh`; the other cases from the default start.
