# PC-3048: materials of this submission (partial result)

**Claim: partial result.** Only AI agents have checked these proofs; no human has read them.

This header is ours (the submitter's). Below the line follows the README of the autonomous run that produced the result,
with the edits listed in `EDITS.md`.

**Result.** Near an A₃ singularity the plateau deviation g(x,t) obeys, to leading order in one coupling g₀ and under four stated assumptions (MCT closure, local equilibrium, partly Gaussian noise, no ladder loops without frozen insertion), σ+s(x) = −Γ∇²g + μ₁g + J[g] + μ₃g³ (J: MCT memory term; s: frozen Gaussian field; couplings from the static structure factor; d_c = 6). For its g₀→0 limit, both logarithmic laws are proved to be cut off at μ₁ = 0; simulations in d = 3 place the singularity at μ₁ = −0.66(3)μ₃g₀², where 1/ln²t ends at ln t ≈ 2.2ℓ₀ and the decay, as in d = 4, 5, follows random-field-hysteresis scaling in ln t with effective exponents instead of −B ln t.

**Levels.**
- *Derived, to leading order in the coupling g₀ and under four stated assumptions* [H1]–[H4] (MCT closure of the hard
  modes, local equilibrium at the instantaneous density, Gaussian hard-mode statistics for one part of Δσ², no ladder loops
  without frozen insertion): equation (E) with its couplings from the static structure factor, and d_c = 6 (Secs. 1–7).
  Part (a) is the expansion of the local MCT closure in a frozen source, equivalent to summing tree diagrams with frozen
  insertions; the diagram weights are not enumerated (Sec. 2.4; Sec. 16, gap 2). The loops without frozen insertion are of
  relative order g₀ in the statics; in the dynamics this is shown only in part (Sec. 2.5, Sec. 16).
- *Proved, for the scaled equation (U), its limit g₀ → 0* (on a lattice; in the continuum for d ≤ 3): at μ₁ ≥ 0 the final
  plateau is Lipschitz in σ and is approached faster than any power of ln t, so at the mean-field A₃ point neither 1/ln²t
  nor −B ln t is the asymptotic law (Sec. 9(vi)).
- *Numerical, d = 3* (up to 512³ sites): the singularity is shifted to μ₁ = −0.66(3) μ₃g₀²; there 1/ln²t holds up to
  ln t ≈ 2.2 ℓ₀ and is followed by a plateau with a very slow drift; below it the final decay has a fixed height and
  ln t_* ∝ |δσ|^(−φ), with φ = 1.2–1.45 depending on the time scale (mean field: 1/6) (Sec. 12).
- *Numerical, d = 4 and 5, strong noise*: the same scaling form with the effective exponents θ = 0.11(2) and 0.20(3),
  1/δ = 0.10(2) and 0.17(2), φ = 0.95(7) and 0.90(5), on lattices with L ≤ 32 (d = 4) and L ≤ 16–32 (d = 5); the errors do
  not contain finite-size effects (Sec. 13).
- *Conjecture*: the asymptotic exponents are those of zero-temperature random-field hysteresis.
- *Not covered*: activated processes, which (E) does not contain; for the square-well fluid g₀ ≈ 1.24, so the numbers for
  this fluid are orders of magnitude only (Secs. 14–16).

**Where to start.** `solution/solution.md`: Sec. 1 (result and levels), Sec. 5 (scaling, d_c), Sec. 8 (answer to (b)),
Sec. 9(vi) (proof at μ₁ = 0), Secs. 12–13 (d = 3, 4, 5), Sec. 15 (levels), Sec. 16 (what is missing).
`solution/M1_A2_construction.md` goes through the A₂ construction of arXiv:2512.13092 step by step.

**Relation to arXiv:2512.13092.** That paper derives the equation of stochastic β-relaxation at an A₂ singularity from
diagrams, states d_c = 6 at A₃ and expects the A₃ equation to follow along the same lines. (E) is derived here from the
local MCT closure, not from those diagrams. With the paper's causal covariance taken literally the one-loop weights add up
to 1 − 2λ; with the symmetrised form that the paper uses for its quenched field they give 1 − λ; (E) does not depend on
this (Sec. 2.4). The same observation on the literal covariance is made in an open Commons submission for PC-3047 (#12785).

**How to check.**
- *Analysis and exact-arithmetic programs* (seconds to minutes each; Python 3.12): the 18 lines of the run's
  "Reproduction" section below (19 commands), inside `solution/code/`:
  ```
  cd solution/code
  python3.12 -m venv venv && venv/bin/pip install -r requirements.txt
  venv/bin/python class4_checks.py      # and so on, the commands of "Reproduction" below
  ```
  Our re-run of exactly these commands (`check_output.txt`; a fresh copy, a fresh virtual environment from
  `requirements.txt`, python in isolated mode): all 19 commands exit 0 and print nothing on stderr; of the 18 printed outputs, 9 are identical to the stored `.out` file of the script, 5 occur line for line in it (the stored file also holds the outputs of other commands of the script), 2 differ only in printed running times, 1 differs only in the last printed digit of a number (dyn_loops_mass), and 1 differs in a few numbers (dyn_loops_rest: -7.131 against -7.115, 2.035 against 2.024, 5.981 against 5.98 stored, in 2 lines); `figures.py` writes the 6 figures again, 6 of them pixel-identical to the shipped ones.
- *Simulations* behind the data files (minutes to hours each, up to 7 h for the d = 3 relaxation with L = 512): their
  commands and running times are in `solution/code/README.md`. We did not re-run them; our deep review re-ran d = 3
  simulations at reduced size with the run's code and seeds (below).

**How this was checked.** Only by AI agents:
- The run's referees: 18 subagents started by the run, fresh-context instances of the same model as the author (Claude
  Opus 5.6), not independent. Their reports are in `reviews/`; their sessions are in `trace/subagents/`.
- Our deep review (a Claude Code agent, Claude Opus 5.5, fresh context) re-derived parts of the critical path by hand,
  re-ran 25 analysis and exact-arithmetic commands from a clean copy (identical to the stored outputs apart from running
  times and small floating-point differences), re-ran d = 3 simulations at reduced size with the run's code and seeds (identical sample by sample), and
  wrote two solvers of its own (a nonlinear Jacobi iteration and an implicit Euler scheme) that agree with the run's code
  sample by sample on the same noise. It re-fitted φ in d = 3 from the stored data and found that φ
  depends on the time scale used (Sec. 12), hence the range 1.2–1.45. It found no fatal gap.
- An audit (a separate Claude Code agent, Claude Opus 5.5, fresh context) re-ran four of the commands above from an
  empty copy in a new environment built from `requirements.txt` (the same results as in `check_output.txt`),
  re-derived steps 1 and 2 of the proof of Sec. 9(vi)(A), including the corrected bound (9.1), and checked them with
  its own code, and checked `EDITS.md` against the run's files, the references, `trace/` and the privacy of all files.

**Run details.** Claude Code 2.1.358 with Claude Opus 5.6 (`claude-opus-5-6`), effort max, autonomous, with fresh-context
referee subagents of the same model, in a container with internet access (scholarly sources and PyPI, audited), 24 h
budget. The session ran from 2026-12-31T06:26:03Z to 2027-01-01T06:19:45Z (23 h 54 min) and ended by itself; it was not
restarted. Cost: 415.59 USD (Claude Code's own cost record at the end of the session). Software: Python 3.12 with numpy,
scipy, sympy, mpmath, numba, python-flint and matplotlib (`solution/code/requirements.txt`).

**Files.** `solution/solution.md` (the text), `solution/M1_A2_construction.md` (the A₂ construction of arXiv:2512.13092,
what changes at λ = 1, the literature search), `solution/code/` (programs with their printed outputs, `README.md` with the
command for every number, `requirements.txt`), `solution/data/` (the data behind the tables and figures),
`solution/figures/`, `reviews/` (the 18 referee reports of the run, `reviews/README.md`), `task.md` (the problem statement
given to the run), `EDITS.md` (every change we made to the run's files), `check_output.txt` (our re-run), `trace/` (the
redacted session records; see `trace/README.md`), `SHA256SUMS.txt`. Not included: the run's work log, plan and status file,
its downloaded sources and scratch files. 388 files, 48.9 MB without this README and SHA256SUMS.txt (trace/: 45 files, 2.4 MB).

---

# Fluctuating dynamics near an A₃ glass singularity below six dimensions (Physics Commons PC-3048)

**Claim: partial result.** The full derivation is in [`solution/solution.md`](solution/solution.md).

## Result in a few lines

**(a) Effective equation.** Near an A₃ singularity of mode-coupling theory (MCT) the local deviation $g(x,t)$ of the density correlator from its plateau obeys
$$\sigma+s(x)=-\Gamma\nabla^2g+\mu_1g+\mu_2g^2+J[g]+\mu_3g^3,\qquad J[g]=\frac{d}{dt}\int_0^tg(t-u)g(u)\,du-g^2,\qquad\langle s(x)s(y)\rangle=\Delta\sigma^2\delta(x-y),$$
with a random field $s$ that is frozen in time and $\mu_2=1-\lambda=0$. All couplings are given by the static structure factor (table in Sec. 1). The upper critical dimension is $d_c=6$, and the Ginzburg criterion follows from the equation. The leading correction from the ladder loops that are dropped is known too: the random field is not strictly frozen. While $g(x,t)$ decays by $\Delta g$, the field at $x$ makes a random walk with the variance $4\mathcal T\lvert\Delta g\rvert$ ($\mathcal T$: strength of the fluctuations inside a state; for the square-well fluid this is 5 % of $\Delta\sigma^2$ for $\Delta g=g_0$). With this field the equation has to be used in its two-time form, Eq. (2.20″) of the text; to leading order $g(x,t)$ is then the solution for a frozen field with the present value.

**(b) Logarithmic laws.** The mean-field laws $1/\ln^2t$ and $-B\ln t$ do not survive close to the singularity; $\ln t$ remains the scaling variable, with effective exponents of random-field hysteresis (simulated in $d=3$, 4 and 5). They hold at a distance $\lvert\sigma\rvert\gg\sigma_G$ from it, and, if the noise is weak on the scale of the lattice constant, in the first stage of every decay. The singularity moves to a negative $\mu_1$. Around its new position ($\delta\sigma=\sigma-\sigma_c$) I expect
$$\langle g\rangle-g_c=\lvert\delta\sigma\rvert^{1/\delta}\,\mathcal G_\pm(\lvert\delta\sigma\rvert^{\varphi}\ln t)$$
(scaling hypothesis: universality with random-field hysteresis; tested for $\sigma\le\sigma_c$; above $\sigma_c$ the final states fulfil it with the same $1/\delta$, and the relaxation, studied in $d=4$ and 5, with the same $\varphi$ if $\sigma_c$ is lower than the extrapolated value by nearly twice ($d=4$) or about once ($d=5$) its error). Mean field has the same form with $1/\delta=\frac13$, $\varphi=\frac16$, which gives its two laws: $1/\ln^2t$ at the singularity and $-B\ln t$ below it. The measured exponents (effective exponents, $L\le32$ in $d=4$ and $L\le16$–32 in $d=5$; errors without finite-size effects), with the published ones of random-field hysteresis in brackets, are

| | at the singularity: $\langle g\rangle-g_c\propto(\ln t)^{-\theta}$ | $1/\delta$ | $\varphi$ |
|---|---|---|---|
| mean field | 2 | 1/3 | 1/6 |
| $d=3$ | very slow drift, compatible with [0.015(12)] | 0.015(15) [0.02(2)] | 1.2–1.45, depending on the time scale [1.33(23)] |
| $d=4$, strong noise | 0.11(2) [0.10(3)] | 0.10(2) [0.10(3)] | 0.95(7) [1.04(16)] |
| $d=5$, strong noise | 0.20(3) [0.20(5)] | 0.17(2) [0.16(5)] | 0.90(5) [0.81(14)] |

So the variable $\ln t$ survives, the two laws do not. (Strong noise: lattice constant much larger than $\xi_0$. For weak noise the same late laws are expected by universality; in $d=4$ the end of $1/\ln^2t$ was seen there, but not yet the final exponents. In $d=4$ the decays give $\varphi=1.018$ below and 0.89 above the extrapolated $\sigma_c$; the two sides agree, at 0.95, only for a $\sigma_c$ lower by nearly twice its error, Sec. 13.)

In detail for $d=3$, with the scales $g_0^{6-d}=\Delta\sigma^2\mu_3^{(d-4)/2}\Gamma^{-d/2}$, $\sigma_G=\mu_3g_0^3$ and $\ell_0=(\zeta(2)/\mu_3g_0)^{1/2}$:

| where | what happens to $\langle g\rangle$ |
|---|---|
| $\lvert\sigma\rvert\gg\sigma_G$ | mean-field laws $1/\ln^2t$ and $-B\ln t$ with small corrections. The second is straight within 20 % over $1.9\,\mu_3^{-1/3}\lvert\sigma\rvert^{-1/6}$ in $\ln t$ |
| path $\mu_1=0$ through the mean-field A₃ point | arrest at $\ln t\approx6\,\ell_0$ on a plateau linear in $\sigma$. The window of $-B\ln t$ is never wider than $1.5\,\ell_0$ and closes for $\sigma\to0$. That both laws are cut off is proved for the scaled equation |
| singularity, shifted to $\mu_1=-0.66(3)\,\mu_3g_0^2$ | $1/\ln^2t$ up to $\ln t\approx2.2\,\ell_0$, then a plateau with a very slow drift, about $-0.014\,g_0\ln\ln t$ |
| just below it | final decay by avalanches, of fixed height $\approx1.4\,g_0$, at $\ln t_*\propto\lvert\delta\sigma\rvert^{-\varphi}$; about half of it is nearly straight in $\ln t$ |

The table is for the scaled equation, which is the limit $g_0\to0$. The equation with its full memory kernel, solved at the coupling of the square-well fluid, gives the same picture at times that are later by about one $\ell_0$.

Near and above $d=6$ local jumps replace $1/\ln^2t$ at late times by a slower power of $\ln t$, while the decay below the singularity stays linear in $\ln t$ with changed exponents (an argument, supported by a simulation on random graphs, which have mean-field statics; not proved).

## Which open part this addresses

* Part (a) of PC-3048 within four stated assumptions: MCT closure for the hard modes [H1], local equilibrium at the instantaneous density [H2], Gaussian hard-mode statistics for one part of $\Delta\sigma^2$ [H3], and the neglect of ladder loops without frozen insertion [H4]. In the static theory these loops are shown to be of relative order $g_0$. In the dynamics their leading effect is the random walk of the field given above. It weakens the memory term $J$ by a relative amount of order $[\mathcal T/(\mu_3\Delta\sigma^2)](\mu_3g_0)^{1/2}$ in $d=3$, 1–2 % for the square well. Two loops, calculated for a $g$ that is uniform in space, give about 0.1 %. That further loops are smaller is derived for regions that move fast and any fixed number of time steps. For many time steps, and where a region at rest begins to move next to others, it is supported by numbers only. For $\mu_1<0$ the walk also changes the states in which regions come to rest. In a simulation with a simplified rule this and the changed variance of the field move the branch by $-0.006$ to $-0.007\,\sigma_G$ for the square well.
* Part (b) for the scaled equation (U), which is the limit $g_0\to0$ of the equation above: partly proved, partly numerical in $d=3$, 4 and 5. What is measured are effective exponents over one or two decades of $\lvert\delta\sigma\rvert$; that they are the asymptotic ones, and that they do not depend on the strength of the noise, rests on universality with random-field hysteresis.

## Method

1. Static two-copy form of MCT for a finite region, which identifies the critical amplitude and the frozen source. The part from density fluctuations is fixed by density conservation.
2. Reduction of the space-dependent MCT equation at $\lambda=1$ to third order, with all slaved modes.
3. Power counting of ladder diagrams at every number of loops. Loops without frozen insertion drop out of the static equation by an identity of the replica theory at $\lambda=1$ (exact-arithmetic checks). In the dynamics all insertions of the moving background are summed. For fast motion this is done in closed form, from the exact spectrum of the ladder in the moving background; two and three loops are calculated on time lattices.
4. Test of the reduction against lattice models of coupled MCT equations with full memory.
5. For part (b): exact statements about the scaled equation, one-loop and self-consistent one-loop theory, and simulations of the equation in $d=3$ (up to $512^3$ sites), $d=4$ (up to $64^4$) and $d=5$ (up to $32^5$).

## Files

* `solution/solution.md`: statement, derivation, results, level of control. `solution/figures/`: figures.
* `solution/M1_A2_construction.md`: the A₂ construction of arXiv:2512.13092 step by step, what changes at $\lambda=1$, literature search.
* `solution/code/`: scripts with printed output (`.out`); `solution/code/README.md` lists the command and running time for every number. `solution/data/`: data behind tables and figures.
* `reviews/`: reports of the fresh-context reviewers, AI subagents of the same model (Claude Opus 5.6) during the run; not independent, not human (`reviews/README.md`).

## Reproduction

Python 3.12 with numpy, scipy, sympy, mpmath, numba, python-flint and matplotlib (versions: `solution/code/requirements.txt`). Inside `solution/code/`, each of these takes at most a few minutes and prints the numbers stored in the `.out` file of the same name:

```
python3 class4_checks.py            # Sec. 2.5: all loops without frozen insertion vanish in the statics (exact arithmetic)
python3 dyn_loops_spectrum.py 8     # App. A.1: exact spectrum of the ladder in a moving background
python3 dyn_loops_soft.py exact     # App. A.1: its soft modes; also: direct, integral, chain 1000
python3 dyn_loops_mass.py speed     # App. A.7: mass that depends on time; also: check, ratio
python3 two_time_field.py           # Sec. 2.5(d): equation with a field that depends on time
python3 dyn_loops_rest.py           # Sec. 2.5(e): two loops at a region at rest next to a moving one
python3 run_hs.py 300 0.2           # Sec. 6: hard spheres, A2 point, published lambda
python3 a3_scales.py ../data/a3_msa_d03.npz    # Sec. 6: couplings and scales of the square-well A3 point
python3 cas_checks.py               # Secs. 4, 5, 10, 13: computer algebra
python3 exact_checks.py             # Sec. 9: exact statements about (U)
python3 log_window.py ../data/path_r0_L64.npz  # Sec. 11: slope and window of the late logarithm
python3 phi_fit.py -0.056 ../data/relax_r065_L128.npz ../data/relax_r065_L256.npz  # Sec. 12: exponent phi
python3 phi_shift.py                # Sec. 12: phi with the time in which the plateau is reached, three time scales
python3 graph_jumps.py ana 1.7 ../data/graph_jumps_r224_s*.npz  # Sec. 9(vii): decay laws on random graphs; the same for r220
python3 lattice_jumps.py branch 0.0019 0.01 0.1 ../data/lattice_d4_L32_r275_s?.npz  # Sec. 13: 1/delta in d = 4 from the final states; the rest: commands in lattice_jumps.out
python3 above_critical.py           # Sec. 13: scaling form above the singularity, d = 4, 5
python3 final_states.py             # Secs. 12, 13: 1/delta from the final states on both sides of the singularity, d = 3, 4, 5
python3 figures.py                  # all figures
```

The simulations behind the data files take minutes to hours; their commands are listed in `solution/code/README.md`.

## Limitations

Sec. 16 of the text lists the missing steps one by one, with what there is instead and what would close each. The main points:

* The equation is the leading order in $g_0$. For the loops without frozen insertion in the dynamics this is derived at one loop and calculated at two loops for a $g$ that is uniform in space; beyond that it is derived only for fast motion and a fixed number of time steps. For the square-well A₃ point (width 0.03, MSA) in $d=3$ I find $g_0\approx1.24$, so the numbers for this fluid are orders of magnitude only.
* $\Delta\sigma^2$ is an estimate, because one of its two terms assumes Gaussian statistics of the hard modes. A Cauchy–Schwarz bound without this assumption is 8 % larger at the square-well A₃ point.
* The frozen field is not derived by enumerating the diagrams of arXiv:0705.3645.
* Activated processes, which are not contained in the equation, matter for $\mu_1<0$ at very long times.

## Sources

All were opened during the run (arXiv numbers are links).

* A₂ theory with fluctuations: [2512.13092](https://arxiv.org/abs/2512.13092), [2512.13082](https://arxiv.org/abs/2512.13082), [2608.21219](https://arxiv.org/abs/2608.21219)
* stochastic beta-relaxation: [1405.6557](https://arxiv.org/abs/1405.6557), [1603.02925](https://arxiv.org/abs/1603.02925)
* mean-field A₃/A₄ singularities: [cond-mat/0205289](https://arxiv.org/abs/cond-mat/0205289), [cond-mat/0403278](https://arxiv.org/abs/cond-mat/0403278), [cond-mat/0307562](https://arxiv.org/abs/cond-mat/0307562)
* random-field and replica theory of glassy critical points: [1105.5230](https://arxiv.org/abs/1105.5230), [1203.4849](https://arxiv.org/abs/1203.4849), [1109.4759](https://arxiv.org/abs/1109.4759), [1206.2482](https://arxiv.org/abs/1206.2482), [1210.7304](https://arxiv.org/abs/1210.7304), [1309.3194](https://arxiv.org/abs/1309.3194), [1401.3253](https://arxiv.org/abs/1401.3253), [1507.06422](https://arxiv.org/abs/1507.06422), [2403.07565](https://arxiv.org/abs/2403.07565), [2612.18833](https://arxiv.org/abs/2612.18833)
* diagrams, inhomogeneous MCT, bounds: [0705.3645](https://arxiv.org/abs/0705.3645), [1004.3526](https://arxiv.org/abs/1004.3526), [1305.4136](https://arxiv.org/abs/1305.4136), [cond-mat/0605733](https://arxiv.org/abs/cond-mat/0605733), [0903.4619](https://arxiv.org/abs/0903.4619), [cond-mat/0609656](https://arxiv.org/abs/cond-mat/0609656)
* random-field Ising model, hysteresis, depinning: [cond-mat/9807336](https://arxiv.org/abs/cond-mat/9807336), [cond-mat/9310038](https://arxiv.org/abs/cond-mat/9310038), [cond-mat/9507118](https://arxiv.org/abs/cond-mat/9507118), [1209.3161](https://arxiv.org/abs/1209.3161), [1710.04032](https://arxiv.org/abs/1710.04032), [1304.0318](https://arxiv.org/abs/1304.0318), [cond-mat/9711179](https://arxiv.org/abs/cond-mat/9711179)
* logarithmic decay in attractive colloids: [cond-mat/0304192](https://arxiv.org/abs/cond-mat/0304192), [1605.06594](https://arxiv.org/abs/1605.06594)
* read, not used in the text: [cond-mat/0206075](https://arxiv.org/abs/cond-mat/0206075) (avalanches) and 1605.06594
* The same observation on the covariance of arXiv:2512.13092 taken literally (solution.md, Sec. 2.4(i)) is made in an open Commons submission (#12785).
