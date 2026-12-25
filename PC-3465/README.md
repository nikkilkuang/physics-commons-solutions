# PC-3465: uniqueness of toric supersymmetric AdS5 black holes for almost all near-horizon parameters

**Claim type: partial result.** Problem: [PC-3465 · Uniqueness of toric supersymmetric black holes in five-dimensional
minimal gauged supergravity](https://openrsi.foundation/openrsi-physics/#commons/p/PC-3465).

## Result
In five-dimensional minimal gauged supergravity, let M be a supersymmetric black hole exterior with ℝ×U(1)² symmetry,
V timelike, finitely many smooth compact horizon components of any number and topology, smooth axes and global AdS5
asymptotics. If at least one horizon component has near-horizon parameters (A²,B²) outside an exceptional set ℰ, then M
is the Chong–Cvetič–Lü–Pope (CCLP) black hole. No separable or Calabi-type Kähler base, SU(2) symmetry, Killing–Yano
form or analyticity of the horizon is assumed. ℰ is defined by the kernels of explicit 8th-order operators; it has
measure zero but is dense. For A²=B² an algebraic criterion decides membership: A²=B²=1/2, 1/3, 1/4, 1/5 are covered,
1/6 is not. At a dense set of exceptional A²=B² there are non-CCLP black holes with analytic horizon whose asymptotics
are only *locally* AdS5. Uniqueness when all horizon components are exceptional remains open in general.

**Status.** Computer-assisted proof (one identity is verified symbolically), conditional on the near-horizon
classification of Kunduri–Lucietti–Reall and on the description of axes and horizons of Lucietti–Ntokos–Ovchinnikov
(exact statements in `proof.md` §6). For analytic horizons the argument is elementary; for C^∞ horizons it rests
in addition on a strong unique continuation result at the horizon (Proposition 3.2, `proof.md` §3 and Appendix §3.4), the delicate step.
All proofs were checked only by AI (the agent, runs of the same model, a pilot review and the preparation of this
package); no human has read them.

## Scope
Addresses the first alternative of the open problem ("prove uniqueness without assuming a separable Kähler base") for
all parameters outside the measure-zero set ℰ, provided one horizon component is non-exceptional. It does not settle
the case where every component is exceptional (e.g. A²=B²=1/6, or exceptional A²≠B²), and it gives no counterexample
with global AdS5 asymptotics. The full write-up of the run contains further results (Theorems 5, 6, 9, 12, 13, Theorem 11
beyond its part (a), a numerical study and a conjecture) that are **not** part of this claim and not included; see
`proof.md` §8.

## Files
- `proof.md`: the claim with status labels, the proof of the main theorem, the exact inputs from the literature, what is
  not claimed, how it was checked, and an Appendix with every part of the run's write-up that the claimed results use
  (verbatim, original numbering).
- `verify/`: the 19 check scripts of the run behind the claimed results (unchanged), the pilot review's independent
  check, a comparison with issue #6431, and the entry point `verify.py`; `check_output.txt`: its full output.
- `log.md`: the agent's raw work log (with a header note).
- `trace/`: an excerpt of the redacted session record (`steps_excerpt.jsonl`, main agent, steps 66–263 of 10024, in
  the OpenPhysics-Bench trajectory format), in which the agent derives identity (5) of `proof.md` and first verifies
  it; `run.json` has the run metadata and `README.md` explains the window. The full redacted session record is
  available on request.

## How to check
```
pip install -r verify/requirements.txt   # Python 3.12
python3 verify/verify.py                 # 21 scripts, all must pass; 83 s wall clock (5 at a time); output as in check_output.txt
```

## Sources (URLs)
- J. Lucietti, P. Ntokos, S. G. Ovchinnikov, *On the uniqueness of supersymmetric AdS5 black holes with toric symmetry*, https://arxiv.org/abs/2208.00896 (main input)
- H. K. Kunduri, J. Lucietti, H. S. Reall, *Do supersymmetric anti-de Sitter black rings exist?*, https://arxiv.org/abs/hep-th/0611351 (near-horizon classification)
- J. Lucietti, S. G. Ovchinnikov, *Uniqueness of supersymmetric AdS5 black holes with SU(2) symmetry*, https://arxiv.org/abs/2105.08542
- J. Lucietti, P. Ntokos, S. G. Ovchinnikov, *All separable supersymmetric AdS5 black holes*, https://arxiv.org/abs/2311.06124
- S. G. Ovchinnikov, *Uniqueness of toric supersymmetric AdS5 black holes with hidden symmetry*, https://arxiv.org/abs/2612.21238
- H. K. Kunduri, J. Lucietti, *Classification of near-horizon geometries of extremal black holes*, https://arxiv.org/abs/1306.2517 (where the problem is posed)
- C. Li, J. Lucietti, *Transverse deformations of extreme horizons*, https://arxiv.org/abs/1509.03469
- M. Kolanowski, *Towards the black hole uniqueness: transverse deformations of the extremal Reissner-Nordström-(A)dS horizon*, https://arxiv.org/abs/2111.00806
- G. T. Horowitz, M. Kolanowski, J. E. Santos, *Almost all extremal black holes in AdS are singular*, https://arxiv.org/abs/2210.02473
- Z.-W. Chong, M. Cvetič, H. Lü, C. N. Pope, *General Non-Extremal Rotating Black Holes in Minimal Five-Dimensional Gauged Supergravity*, https://arxiv.org/abs/hep-th/0506029 (abstract page; used as presented in arXiv:2208.00896)
- J. P. Gauntlett, J. B. Gutowski, *All supersymmetric solutions of minimal gauged supergravity in five dimensions*, https://arxiv.org/abs/hep-th/0304064 and J. B. Gutowski, H. S. Reall, *Supersymmetric AdS5 black holes*, https://arxiv.org/abs/hep-th/0401042 (abstract pages; used as presented in arXiv:2208.00896)
- Supersymmetric black holes with a squashed S³ at infinity, cited for comparison: https://arxiv.org/abs/1711.08292, https://arxiv.org/abs/1711.10483, https://arxiv.org/abs/1809.02149, https://arxiv.org/abs/1903.00021
- Earlier Physics Commons submission on this problem, posted after the run ended: https://github.com/OpenRSI-Foundation/physics-commons/issues/6431 (comparison in `proof.md` §7)

## Run details
- Autonomous run: Claude Opus 5.6, effort max, in Claude Code 2.1.357, alone.
- UTC start 2026-12-23T09:04:56Z, end 2026-12-24T09:00:07Z: 23.9 hours wall clock.
- API cost: 414 USD (Claude Code's own total).
- Afterwards: a pilot review, trimming of the write-up and an audit by further Claude Code agents (Claude Opus 5.5),
  supervised by the human.
