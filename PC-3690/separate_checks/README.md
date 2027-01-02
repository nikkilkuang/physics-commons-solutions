# Checks written after the run (not by the run)

- `iv_sample/`: a separate check by our reviewer (Claude Opus 5.5) of a random sample of the certificates: Arb
  re-evaluation of the final inequalities of 919 terminal boxes, a separately written Arb re-derivation, the rounding-error
  guards, the stationary-centre bands. See `iv_sample/README.md` and `iv_sample/REPORT.md`.
- `deep_review/`: the numerical checks of our deep review (anchor values, Hessians, tangent supports). See
  `deep_review/README.md`.

Both were done by AI agents. The join checks and replays written for this submission are in `../tools/`, with their
outputs in `../check_output/`.
