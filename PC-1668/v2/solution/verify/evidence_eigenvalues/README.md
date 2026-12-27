# Numerical evidence for Lemma A.2 (not part of the proof)

`galerkin.py` (with `ts.py`) computes the smallest eigenvalues of L_0 = T_0* T_0 in L^2_psi on the annulus 1801/1000 < r < 22 with
the weights phi = x^2, psi = e^(-1/x) of Section 3, for a fixed azimuthal number m. Both files were written by an AI reviewer
(reviewer A of round 1; the originals are `reviews/scratch_a/a8_chunk.py` and `ts.py`) and are copied here without change.
I read the code against (CD 2.4) and ran it again on finer meshes. The outputs are in `out_*.txt`.

    python3 galerkin.py <lmax> <cut-off x_min> <mesh h> <m>      # 1 to 3 minutes for each m

* Trial functions vanish for x < x_min (B-splines of degree 6 in sigma, dr = x^2 d sigma; polynomials of degree <= lmax in z).
  They lie in the form domain, so every value is an upper bound (up to quadrature and rounding errors) for the corresponding eigenvalue. That is why this
  is evidence and not a proof: a Galerkin value cannot exclude a further small eigenvalue that the trial space does not see.
* Changing lmax from 4 to 6 and 8 does not change the first six values, and the seventh by less than 0.1% (h = 0.25). The mesh h = 0.25 is too coarse for the small values.
  Apart from the two values that tend to 0, h = 0.125 and h = 0.0625 agree within 1% at x_min = 0.06 and within 8% at x_min = 0.09.
* The file names contain the exact mesh sizes; the printed lines round them (0.12 is 0.125, 0.06 is 0.0625).

This folder is not run by `run.sh`, because the runs take longer.
