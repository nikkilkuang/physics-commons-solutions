# The projected solver of Appendix A in a spherically symmetric model (illustration, not part of the proof)

`model_solver.py` runs the solver of Appendix A from beginning to end in a model with one KID and K ≠ 0. It was written by an AI reviewer
(reviewer D of round 2; the original is `reviews/scratch_d/c7_toy_solver.py`), without any code or formula of the author, and is copied here
without change. I ran it again with the parameters below and got the same digits.

    python3 model_solver.py 0.09 0.8  > out_coarse.txt     # about 1 minute
    python3 model_solver.py 0.05 0.5  > out_fine.txt       # about 2.5 minutes

*Model.* Spherically symmetric data near the Painlevé–Gullstrand slice of Schwarzschild (mass 1) on the shell 3 < r < 6, with the weights
(3.1) for x = (r-3)(6-r)/4.5. The only KID is the static Killing field. The base data interpolate between the slices of mass 1 and
mass 1 - ε, ε = 0.001 and 0.0011. Splines of degree 9, 60-digit arithmetic; trial functions vanish for x < x_min (first argument).

*What the output shows.*
* The iteration of Section A.4 contracts: successive corrections have norms 3.4e-2, 4.8e-6, 9.9e-10, 2.0e-13.
* (4.1) holds pointwise: ψ^(-2)Ψ(b+w) is a multiple of the KID. The deviation comes from the discretisation: at the printed points with
  x > 0.28 it is between 3e-3 and 0.16 on the coarse mesh and between 1e-5 and 4.3e-3 on the fine mesh. Near the boundary, where the splines
  end at x_min, it is not resolved.
* The remaining charge is -4ε(1 + 7.9e-5). This is the analogue of Lemma 6.1 (-16πε, divided by 4π). As it must be: in spherical symmetry the
  mass cannot be changed, so the charge does not vanish.
* The correction decays towards the boundary at least as fast as (A.14) says, and it depends on ε in a Lipschitz way.

This folder is not run by `run.sh`.
