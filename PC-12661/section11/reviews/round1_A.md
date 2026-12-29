# Round 1, referee A: B0, B1a, B1b, B2 and the part of B.R that belongs to them

Written by a review agent (Claude Opus 5.6). Start 2026-12-29 01:48 UTC, end 2026-12-29 02:31 UTC (`date -u`).

Versions judged: `/workspace/section11/carryover.md` (sha256 34f90525..., 305 lines) and `/workspace/prior/package/proof.md` (sha256 0f383e66...). Line numbers refer to these files; "carryover" is the first one. Notation in ASCII: O_hat, O* = O minus Gamma, rho_bar, z_bar, z_hat, sigma, Gamma as in Appendix B.

**Result.** I tried to refute the verdicts on A1 (both halves) and A2 and did not succeed. I found no FATAL error and no GAP. There are four MINOR and four COSMETIC findings. None of them changes a verdict, a lemma or a constant. B2 needs two one-line additions (findings 1 and 4).

## 1. Findings

**1. MINOR. B2, "Used in" (carryover line 124): one use of (2.9) is missing.**
The second item of [A §11.3] takes over Section 4, and with it (S3) and (4.5): "E' = ... <= E = ... < infinity (finite by (2.9))" (proof.md lines 807-809). The list names only 11.4, 11.5, 11.6, 12.2(b) and 12.4.
The omission is harmless. zeta_a is supported in D_a, which is compact and does not meet Gamma, and Y is positive and C^1 there up to sigma (Lemma B.7; for inputs B5). So E' is finite without (2.9).
*Fix:* add "(4.5), through [A §11.3], second item", or say that (4.5) does not need (2.9).

**2. MINOR. B1a, Remark (1), last clause (line 94): the reason given is wrong.**
"... for inputs, the weak form (B0.3), because df != 0 on sigma and nothing is differentiable there." For inputs f is C^2 and N is C^1 [A §5.1], so q_bar is C^1 up to sigma, and B5 itself proves that rho_hat is C^{1,alpha} up to sigma on D_a. What df != 0 changes is that the conormal direction is oblique. The weak form is needed because the lemma is stated for every measurable q_bar. No proof uses this clause.
*Fix:* "... and the condition on sigma in the weak form (B0.3), because the lemma is stated for all measurable q_bar (for inputs, df != 0 on sigma makes the conormal direction oblique)."

**3. MINOR. B.R is not complete for B0-B2, and one label is wrong.** The introduction (line 21) says that every standard result not in A.R is listed. Missing or misplaced:
 - (a) Traces and gluing in W^{1,2}: the odd extension of a function with zero trace is in W^{1,2}, and an odd W^{1,2} function has zero trace. Both are used in Lemma B.1 (u_hat in W^{1,2}; phi_s belongs to H). B.R lists the trace theorem for B6 only.
 - (b) A quasiconformal map and its inverse preserve W^{1,2}_loc. Lemma B.1 uses this for psi∘F and u_hat∘F^{-1}. B.R has it only implicitly, in "conformal invariance of the Dirichlet form".
 - (c) Topology of surfaces: for a plane domain that is the interior of a compact surface with boundary, the components of the complement correspond to the boundary circles; a compact surface with boundary and simply connected interior is a disc. Used in B1b, paragraph "If O_hat is not a disc".
 - (d) The fixed point set of an isometric action is totally geodesic. Used in B0 ("Gamma is a geodesic of M").
 - Label (line 304): the degree argument is listed as used "only for the remark in B1b". It is the proof of the negative half of the verdict on A1, second half.

 All of these are true and standard. *Fix:* add them and change the label.

**4. MINOR. B2, last paragraph (line 136): the region r > R is not mentioned.**
(2.9) needs e^U R_bar dV to be integrable over all of M. B2 gives the reason on B_R only. In Part I the rest is "outside B_R it is Y R dV with Y bounded and R = ... in L^1 by (1.1)" (proof.md line 694). That Y is bounded for r >= R has to be said for the new rho_bar. It is true: there Y = (rho_bar/rho) e^{U_g} and rho_bar/rho = 1 + u'/rho. For large r, u'/rho = O(r^-2) by (B2.1). Near r = R, including the points of Gamma on the interface, u' is odd in rho and smooth up to the interface from outside (consequence 1 of Lemma B.5).
*Fix:* add this sentence.

**5. COSMETIC. B0, sentence after (B0.3) (line 41).** "That proof uses only (B0.3) and the region r > R": (B0.3) is stated for test functions with bounded support, but the proof of Lemma 11.1(i) tests with min(rho_bar, 0), whose support is not bounded a priori. One clause is missing: for large r, u' = O(rho/r^2), so rho_bar > 0 there and the support is bounded.

**6. COSMETIC. Outcome table (lines 11, 12).** (a) "|z_hat| < 4.2R on B_{2R}" should be "on O° ∩ B_{2R}"; z_hat is not defined on the finitely many exceptional lines. (b) "replaced by a local statement (Lemmas B.1, B.2)": Lemma B.2 is not local. It uses that O* is connected, as Remark (1) says.

**7. COSMETIC. Second proof of Lemma 11.3 (line 114).** "U is locally Lipschitz on O*" is true for q (on slices), but the proof uses it along lines parametrized by rho_bar, i.e. for |dZ_bar|^2. At an exceptional orbit of order p >= 3 that is not a critical point, |grad U| is only O(|w|^{2/p-1}) in this metric. The proof needs only that U is absolutely continuous along almost every line, and only finitely many lines meet an e_l. *Fix:* say "along all but finitely many lines".

**8. COSMETIC. Notation.** O* is the mirror copy of O in [A §12.1] (proof.md line 1399), but here it is O minus Gamma. The letter t is the distance to Gamma (B0), R/r (Lemma B.4) and log rho_bar (second proof of Lemma 11.3). omega is a root of unity in Lemma B.1 and the twist form elsewhere. The proof of Lemma B.3(b) lists the local images at sigma and at Gamma but not the quarter plane at the poles, which the last assertion of (b) uses.

## 2. Attempts to construct counterexamples

My scripts are in `/tmp/refA_round1` (`surf.py`, `t1.py` to `t8.py`, `t2b.py`; outputs in `logs/`). They share no code with `/workspace/section11/checks`. None of these computations is a proof.

| Claim attacked | Test | Result |
|---|---|---|
| Lemma B.3(c), (B0.4), Lemma B.4 | seven explicit surfaces H/G (Part I; discs with 2 and 3 components; annuli with and without a circle of Gamma; one-holed torus; genus 1 with a circle of Gamma and 2 components), 84000 random points each, lines followed numerically | area of {rho_bar < 1.1R, abs(z_hat) < 1.3R} agrees with the exact value within one standard error (about 2%) on all seven; largest abs(z_hat)/R on B_{2R} is 1.96 (bound 4.2) |
| Lemma B.3(b),(c) across handles | five surfaces (two annuli, two one-holed tori, genus 1 with a circle of Gamma); lines followed upwards from every piece of Gamma, circles included | the image intervals of z_hat tile the line once: no overlap, gaps below the grid resolution. 2, 2, 5, 4 and 12 pieces lie on lines that cross a handle |
| "z_bar is multivalued if O_hat is not a disc" | periods of dz_bar | not zero: -1.59 (annulus, sigma on the inner circle); -2.03, -2.30 and -2.89, -2.85 (two one-holed tori, one boundary circle) |
| "holds as stated if O_hat is a disc" | 40 random discs with 1-4 components, z_bar = 0 on each sigma_i in turn | every value on r <= 0.999R lies strictly between the extrema on r = R, and so does every z_bar(sigma_i) (distance at least 0.03R); largest abs(z_bar)/R = 1.96 (bound 8) |
| B1a, any interior | the interior of B_R replaced by an arbitrary resistor network (limit of any topology and any measurable coefficients): numerical ascent, and 24000 random networks in two discretizations, one of which does not use the kernel of the proof | largest max(rho_bar)/R = 2.03, the value without any interior on the same grid (exact value 2); largest max/(pi R sin^2 theta_*) = 0.89 at the maximum point theta_*. So pi R is safe and apparently not sharp |
| B2 | flux of X in the chart (rho_bar, z_bar) for a conformally flat g and three choices of the gamma_n | flux/(16 pi m) = 0.9999965 at L = 10^5 in all three cases, error of order 1/L |
| (B2.1) | Laurent coefficients of an explicit example | real for odd n, imaginary for even n |

Limits of these tests. In the first test only 0 to 15 of about 9000 lines per surface cross a handle; handles are tested by the second one. The explicit surfaces have no jump at r = R; rough coefficients are covered only by the network test. Exceptional orbits were not tested separately, since they are ordinary points of the conformal structure.

I re-ran copies of the authors' `check_constants.py` (9 of 9 pass) and `check_local.py` (13 of 13 pass). I only read the outputs of `check_a1_random.py` and `check_a1_refine.py`. For large f the discrete maximum principle is violated there on coarse grids. The excess decreases under refinement but is not yet 0 on the finest grid (e.g. 7.0e-2 for seed 304). This fits a discretization error, and max(rho_bar)/(pi R) stays below 0.45. These runs support B1a but do not by themselves establish it for strongly anisotropic structures; the proof does.

## 3. Re-derived by hand and found correct

- **B0.** The form of invariant symmetric tensors, (B0.1), (B0.2), G and Q; O* is connected; (B0.3) is the definition of rho_bar in [A §5.1] and [A §11.1], also for inputs that are not constant on sigma.
- **Lemma B.1.** r F r = lambda F with |lambda| = 1; the normalization with one and with two reflections (lambda = 1); the images of the half and quarter planes; F^p at exceptional orbits; the averaged test functions belong to H; Weyl's lemma; the normalization of h at sigma, at Gamma and at the poles.
- **Lemma B.2.** The open-closed argument, evenness at sigma, exceptional orbits.
- **Lemma B.3.** (a) k = 1 on Gamma and at the poles; (b) completeness of |dZ_bar|^2, ends of the lines, 2k+2 arcs; (c) O° is open, local form, injectivity, (B0.4), and the picture of the cut and re-glued half plane.
- **B1a.** Steps 1-3 for every measurable q_bar as in B0: the location of the maximum, the comparison function with its corners and infinity, both radial derivatives, m <= pi R sin^2 theta_*, and rho_bar <= rho + pi R outside.
- **B1b.** The degree argument (also with circles of Gamma, genus, exceptional orbits). The disc case with several components: the extrema of z_bar are not on any sigma_i, and the a_0 argument gives 8R. It needs Sigma to be non-empty, which [A §10.1] assumes. Lemma B.4: sign of the conjugate kernel, (2/pi) log((1+t)/(1-t)), 2 + 2 log 3 = 4.197. The second proof of Lemma 11.3 with its constant. The printed proof in [A §11.4], step by step: ends of the lines, measure on Gamma, flux balance, lines that enter from outside, Caccioppoli's inequality.
- **B2.** (B2.1) with parity; the paragraph "(A2.1) holds" with a_0 = 0; Steps 1-4 of A2 (transition map, antisymmetric divergence term, shell estimate) use only the end; the flux of X is 16 pi m; (2.9) follows, with finding 4 added.
- **Quotations and "Used in".** All quotations of proof.md in B0-B2 are accurate. I searched Sections 11-14 for uses of the bounds on rho_bar and z_bar and of (2.9). The lists in B1a and B1b are complete. The list in B2 lacks one item (finding 1).
- **B.R.** The results listed for B0-B2 are quoted correctly.

## 4. Not checked

- B3-B9 as such. I used Lemma B.5 with its consequences, Lemma B.7 and B5 only where B0-B2 (or findings 1, 2 and 4) refer to them.
- No source of a standard theorem was opened, and no network was used. The citations [Ch] and [CN] behind A2 and (1.2) were not checked.
- `check_a1_random.py`, `check_a1_refine.py`, `cross_interface.py`, `check_b6_exterior.py` and `check_crossing_value.py` were not re-run.
- Sections 12-14 of [A] were read only for uses of A1 and A2.
- `/workspace/reviews/round1_C.md` and `round1_response.md` appeared while I was working. I did not open them.

## 5. Verdicts

- **A1, first half** (0 <= rho_bar <= pi R on B_R; carries over with changes; also for all inputs): **NOT REFUTED**
- **A1, second half** (fails as stated if O_hat is not a disc; holds as stated if it is a disc; Lemma B.4 in general; second proof of Lemma 11.3; the printed proof of 11.4 is correct): **NOT REFUTED**
- **A2** (flux at infinity 16 pi m; carries over with one change): **NOT REFUTED BUT INCOMPLETE** (the verdict stands; the text needs the two one-line additions of findings 1 and 4)
