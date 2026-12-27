# Numerical illustration of formula (1) in the two tubes of Section 5.7 (not part of the proof)

`exact_wave.py` builds the exact linearized wave V_n of (5.12), with the algebraic right inverse of Lemma 5.2, and computes its quadratic
charge q(V_n) at finite n. It was written by an AI reviewer (reviewer E of round 2; the original is `reviews/scratch_e/c10_exactwave.py`),
without any code of the author, and is copied here without change. I ran it again; the outputs are `T1.txt` and `T2.txt`.

    python3 exact_wave.py T1      # r_1 = 496/275, s = +1; about 1 minute
    python3 exact_wave.py T2      # r_2 = 485/24,  s = -1; about 1 minute
    python3 common_n.py 1         # tube 1 with n = 1.6e6; about half a minute (output common_n_tube1.txt)
    python3 common_n.py 2         # tube 2 with the same n (output common_n_tube2.txt)

* The profile b is a product of tenth powers of cosines on a square of half-width 1/1000, so it is nine times differentiable, not smooth.
* The tubes are thin, so the wave is resolved only for large n (the wavelength in phi has to be much shorter than the tube is wide). For
  small n the correction is larger than the wave itself; the printed deviations show the convergence.
* `common_n.py` is the reviewer's `c10b_common_n.py` with the module name adapted. The proof fixes one n for both tubes. Normalized charges at
  n = 1.6e6: q(V_n) / |second entry| = (-0.146799, 1) in tube 1 and (0.047139, -1) in tube 2; the sum is (-0.0997, 0).
* Check 5 (`check_wave_numeric.py`) is the author's own test, in thicker tubes and for smaller n.

This folder is not run by `run.sh`.
