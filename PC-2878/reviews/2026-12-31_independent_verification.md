> **Header note (added for the submission).** This is the report of an author of the second proof of the run: a subagent
> of the run, of the same model as the author (Claude Opus 5.6), with a fresh context and a brief written by the run; it
> is not an independent review. The report is unchanged below the line, except that the container path of the run folder
> is removed (`../EDITS.md`). Line numbers and versions in it refer to the files as they were when it was written; what
> it asked for was done by the run afterwards, as `../log.md` records. Its working folder (`reviews/scratch_*/`) is not
> included; its session record is in `../trace/subagents/` (see `README.md` in this folder). Folders and files of the
> run that it names (for instance `archive/`, `sources/`, `next_rev/`, the top-level `independent/`,
> `reviews/scratch_*/` and `solution/novelty.md`) are not included (`../EDITS.md`, section 6).

---

# Independent verification of Theorem 4 (2026-12-31)

**Result.** My programs prove (E), (T), (O), (I) and (A) on the complete parameter domain: all D in [0,1] (all mu in (0,1)), all p=1/k in (0,1/4] with
Gamma>Gamma_L. No parameter box was left over, so no sampling was needed. I found no wrong formula in sections 1-7 of the text; section 6 below lists one
incomplete argument, one inaccurate (harmless) sentence and some ambiguities.

Basis: only `solution/solution.md`. I did not open anything in the excluded places; I saw file names from one `ls` of the run folder and of `solution`, and the
size of `data/inner_v2.time`. After the proofs were finished, a process listing also showed me the command line of a running program of the author (name and parameters, no
results). Code: `independent/`, logs: `independent/results/`.

## 1. What was implemented, and how it differs from the text

| | text | here |
|---|---|---|
| arithmetic | doubles, each result widened | directed rounding: AVX-512 instructions with the rounding direction inside the instruction (`rnd.hpp`); intervals and **first order affine forms** (6 noise symbols + error term) |
| evaluation | interval evaluation, intersected formulas | affine forms: linear dependence on all box variables is kept, overestimation is quadratic in the box size |
| orbit u_B | Picard integration in 640 steps, sign change of f(alpha) | Fourier collocation (16 modes) as approximation, then an a-posteriori proof (below) |
| parameters of (E),(T),(I),(A) | (D,p) | (kappa,p), kappa=mu^(1/3), c=1-kappa^3 |
| difference quotients near B | average of (5.8) over 4 parts | mean over the segment through a noise symbol whose linear term averages to 0 (1 or 2 parts); direct quotient for t>0.12 |
| near L_1 | variables (x,...) | R=xi^2 R_L(D) as variable, so L_1 is at xi=1 for all D; proved a second time with x |
| (O), direction psi | fifth box variable | list of unproved psi-intervals handed down in a 4-dimensional subdivision (D,p,x,phi) |

**Orbit.** With u_B=kPb the equation is b'=i nu b+P g(b,s), nu=2/(1+8P). Let b~=i[beta e^(2is)+P sum_{n!=1} gamma_n e^(2ins)] with real coefficients that are linear in
(kappa,p) on the box: b~ is pi-periodic and symmetric for free. Let d=(b~'-i nu b~)/P-g(b~,s) be its defect, w a polynomial with w(0)=0 and z~=e^(i nu s)(i+Pw)
(approximate solution of the linearised equation). For |sigma|<=sigma0 let b_sigma be the solution with b_sigma(0)=b~(0)+i sigma. If Lambda bounds the norm of D_b g on the tube
|b-b~|<=sigma0|z~|+Z, if Delta>=|d|+sigma0|e^(i nu s)w'-D_b g z~|, and E=(pi/2)Delta exp(P Lambda pi/2) satisfies PE<Z, then Gronwall gives |b_sigma-b~-sigma z~|<=PE on [0,pi/2].
If also sigma0(sin(eta)/P+w_1(pi/2)cos(eta)+w_2(pi/2)sin(eta))>E, then Re b_sigma(pi/2) has opposite signs at sigma=+-sigma0, so some b_sigma satisfies the closing condition of
section 7. Hence |b_B-b~|<=sigma0 sup|z~|+PE. Everything is regular at P=0.

**(O)** uses (5.1)-(5.3), the neck criterion of section 6 with the signs of sin(psi), cos(psi) kept, Y^2<8+4R^3(1-2a)-4R Gamma_L (from Gamma>Gamma_L), the bounds |a|<=c/(1-r),
|b|,|e|<=c/(1-r)+c/(1-r)^2 with 1-r>=D, and for D->0 a bound of Q_2 different from the text (section 6, item 1).
**(I),(A)** use (5.5)-(5.8); for |u|>=0.3k all of F_W, F_g, G_W, G_g must exceed the gluing cost.

## 2. Tests

Arithmetic (`test_arith`, `test_funs`, against Arb with 200-300 bits): 63002 + 12000 results, 0 violations; 27 + 317 of them are invalid
forms, which claim nothing. Directed rounding is effective for constants visible to the optimiser and for volatile
values. Control: with round-to-nearest in place of directed rounding a smaller sample of the same test (400 instead of 3000 per operation) reports 3461 violations; with directed rounding
it reports none. An -O0 build of `outer` (p in [0.2,0.25]) and an -O1 build of `inner` reproduce the -O3 logs line by line.

Formulas:
* `raw.py`: (1.1) against the physical Hamiltonian, 200 points, relative difference 7e-40.
* `algebra_check.py` (sympy, exact, from (1.1) with an arbitrary function h): (1.3), (3.1)-(3.5), (5.1)-(5.3), (6.1), (6.2), and the forms of F_W, G_W, Re Xu/(ku) in (5.7) that the programs use.
* `check_derivatives.py` (50 digits): (5.9), Q_2, E_2 and (5.8), differences at most 1.2e-16.
* Compiled code against the raw vector field (numerical differentiation of (1.1), 40 digits): inner F_W, G_W, Re Xu/(ku) 6e-16, F_g, G_g 7e-16 (direct quotient), b_B' 7e-15; outer F_W, G_W 4e-12;
  (6.1), (6.2) 4e-11; c, kappa, Gamma_L of (1.5) against the raw L_1 condition 1.4e-15.
* Raw values at random points of random boxes lie in the enclosures: 0 violations (400 inner boxes, 1400 outer boxes).
* `orbit_raw.py`: orbit from integration in (Z,w) at 12 parameter points: u_B and T_B lie in the enclosures; this also confirms (7.3).

End to end:
* Coverage: the parameter boxes of (I),(A) tile [0,1]x[0,1/4] exactly, and all tasks of (O) are present and proved (`check_tiling.py`, rational arithmetic, from the logs). Inside, the accepted and
  discarded boxes fill the search domain (volume check, relative error 4e-13 or less for (O), 1e-9 required for each inner box).
* Random leaves compared with raw values: 1819 of (O) (1787 accepted, 32 discarded; 8014 admissible raw points) and 1000 of (I),(A) (2847 raw points with |u|<=0.6k). All certified lower bounds are
  respected and no discarded box contains a point. The 370 discarded parameter boxes were tested with the raw critical value at 3 values of kappa each: no admissible parameter.
* `end_to_end.py`: 0<X phi<omega lambda(X) for the glued W_* at 4150 random points in the final run, ratio between 0.505 and 0.9977.

## 3. Results (final run, `results/summary.txt`)

| statement | region | parameter boxes | work | outcome |
|---|---|---|---|---|
| (O) | D in [0,1], p in [0,0.2], x in [0,4] | 512 | 15111 accepted + 2261 discarded 4-dim. boxes, 1.04e6 psi-evaluations | all proved |
| (O) | D in [0,1], p in [0.2,0.25], R in [0,R_L] | 640 | 46984 + 7827 boxes, 4.38e6 psi-evaluations; F by the neck criterion in 46033 of them | all proved |
| (E),(T),(I),(A) | kappa in [0,1], p in [0,0.25] | 3200 = 2830 proved + 370 with Gamma<=Gamma_L throughout | 5.03e6 evaluations, 2.92e6 accepted (0.78e6 core, 2.15e6 annulus or mixed) | all proved, no box had to be halved |

Repeated with other subdivisions or variables, also complete: (O) for p in [0.2,0.25] in the variable x (1035 boxes), (O) for p in [0.12,0.25] in xi (1517), (E),(T),(I),(A) on a 90 x 70 grid (6300).

Margins. A box is accepted as soon as the bound is positive, so the smallest accepted bounds (down to 8e-9) say nothing about the true margin. Separate runs prove:
* (E): |u_B|<=0.0178k (needed 0.03k). (T): the mean in (7.3) is >=-16.03 (needed -24), i.e. T_B<=(8 pi/k)(1+16.03/k^6).
* (I),(A), gluing cost subtracted: F/(8p^2)>=0.17 and (4/k)G>=0.35. (0.20 and 0.45 could not be proved near kappa=0, p=0.2175 with one halving of the boxes. The
  true minima are at most 0.2252 for F and 0.6262 for G: `min_margin.py`, floating-point minimisation at admissible parameters.)
* (O), p<=0.2: F_W/(8p^2)>=0.2 and (4/k)G_W>=0.5, proved without the neck criterion, which is not needed there. (Runs with 0.25/0.6 and 0.28/0.63 were stopped after 60 s without a result.)
* (O), p in [0.2,0.25]: each of the two is >=0.1 or positive by the neck criterion. F_W and G_W tend to 0 at L_1, so no uniform bound exists there.
* The neck criterion still suffices if the bound of Lemma 5 is multiplied by 0.7. The limit is 0.6598 (`neck_factor.py`): for a smaller factor the criterion for G is false in the limit D=0, k=4, R=1, psi=pi/2.
* For section 9: |u_B|/k+|u_B'|/(2k)<=0.0442 (needed <1), and (5.5), (5.6) are positive also at t=0.

Controls that must fail, and do (`results/controls.txt`):
* F_W/(8p^2)>0.3751 near p=0; the infimum is 3/8, and 0.374 is proved;
* no neck criterion for p in [0.2,0.25] (the open boxes I looked at are near L_1);
* factor 0.65 or 0.6 in Lemma 5 at D=0, k=4 (limit 0.6598), while 0.68 is proved there; factor 0.59 for D in [0.80,0.82] (limit 0.5998, at L_1 for F), while 0.61 is proved there;
* margins 0.24/0.65 in (I),(A), which are above the raw values 0.2252/0.6262.

## 4. Commands

    cd independent
    ./run_all.sh 4           # builds one after the other, tests, proofs, margins, audits; 7 to 10 minutes with 4 or 2 threads
    ./controls.sh 4          # negative controls, -O0/-O1 comparison; about 6 minutes with 2 threads
    python3 min_margin.py 4  # raw minima of the margins of (I),(A); 3 minutes

The proofs alone (3 s and 30 s with 4 threads; about 2 CPU minutes in total):

    ./outer 1 0 1 32 0 0.2 16 4 results/outer_p0-0.2.log 40 8 2
    ./outer 2 0 1 32 0.2 0.25 20 4 results/outer_p0.2-0.25.log 40 8 2
    ./inner 0 1 64 0 0.25 50 4 results/inner.log 5

Compiler: `python3 -m ziglang c++` (clang 22.1.8), `-O3 -march=cascadelake -std=c++20 -frounding-math`; a CPU with AVX-512 is required. Exit code 0 and "0 NOT proved" mean success. I used 2 threads during
development (compilations briefly more) and 2 to 4 for the final runs. The proofs are deterministic: the runs of 04:28 and 05:05 UTC gave identical results.

## 5. Errors in my own work that were found and fixed

* Code review after the first complete run found two soundness gaps: my bound of Q_2 was also applied for r<10^-3, where it is not valid, and a NaN could have been lost in a `std::max`. After the fixes
  all proofs were repeated and complete again, with the same box counts.
* Early "violations" in two test scripts came from the scripts (radii printed with 3 digits; sample points with p<0). A first audit of the inner leaves was stopped by the time limit, because my reference
  integrator suffered from cancellation for small kappa; it was repeated completely after the repair.
* Before the first complete run, boxes stayed open near the critical energy (linear extrapolation of sqrt(Y^2)), for D near 1 (a formula with 1/r) and in the orbit when D was the parameter. In each case
  the enclosure was too wide, and I improved the enclosure or changed the parameter. The inequalities to be proved were never changed.
* After the final run I read all proof sources a second time against the text and found no further gap. (Two harmless spots: halving a subnormal number is not directed, an error below 1e-323; the two
  halves of a D-interval shorter than 1e-9 would not be initialised, but the shortest one possible in these runs is 1e-7.) The same reading found three mistakes outside the proofs, corrected here:
  the margins for p<=0.2 came from a run that also allowed the neck criterion (repeated without it, same margins); the factor 0.6 was called a control that must fail without a reason;
  the audit of (I),(A) counted points with |u|>0.6k, which it does not compare.

## 6. Remarks on the text

1. **Incomplete (sections 5, 6): the lower bound of Q_2 for D->0.** The neck criterion needs min g_phi over [R,R_L]. For Q_2=c(C Pi+Delta^(-3/2)(1-3S^2/Delta)) the text bounds only the second part (by -0.35g).
   The first part contains -cC Delta^(-3/2)/r, which is of size g, not small, near the other primary. With an absolute-value bound m_g>0 fails at D=0 (1/R+2R^2=3, g=3). One needs its sign: it is >=0 for C<=0.
   What I used: Q_2>=cC/r+c Delta^(-3/2)[1-C/r-3(1-tau)/r] with c Delta^(-3/2)<=g tau^(3/2), tau=(1-r)^2/Delta. The text should say what the program does here.
2. **Inaccurate, harmless (section 1.4):** "All quantities below are continuous functions of (D,p) on the closed box". Q_2 and E_2 have no limit at D=0, R=1, phi=pi: along L_1 Q_2 tends to 2g=6, but for
   phi!=pi it tends to 0. Only the uniform bounds are needed. In (I),(A) this point is not met, because r<=0.46 for |u|<=0.6k (floating-point scan); the text could say so.
3. **Incomplete:** the result table of section 8 is empty, and section 6 refers to it for (O).
4. **Ambiguous notation:** psi is the cut-off in section 4 and the direction of u-i kbar in sections 5-6; b is b(R), ch_R/R and u/(kP); C is -2H and cos(phi); P is the momentum and p^3; T is -h, T_B and a label.
   The meaning was always clear from the context.
5. **Possible improvement:** |b|,|e|<=gD(1+D) instead of 2gD.
6. **Worth a sentence in section 6:** for D->0 (mu->1) F_W and G_W tend to 0 not only at L_1 but on the whole circle R=1, y=0 with k=4. The neck criterion is then needed for all phi, not only near phi=pi.

Otherwise the text was sufficient to write the programs. By hand I also checked (1.5), (1.6), Lemma 1, (4.1), Lemma 5, the neck criterion, (5.4)-(5.6), (7.1)-(7.3) and the formulas for du(Jp) and d lambda in section 9; all are correct.

## 7. Final statement

For every mu in (0,1) and every C>C_L1(mu) there is a solution u_B as in (E), and with this u_B the statements (T), (O), (I) and (A) hold, with t_1=0.3, t_2=0.6, beta=2/k^2, omega=(k/4)(1-24/k^6) and cut-off
slope 1.5149. This is a complete computer-assisted proof of Theorem 4. It is independent of the author's programs and numerical results, but not of the author's mathematics: the coordinates, the function W_*, the
difference quotients and the neck criterion are those of the text. It relies on

* Lemma 1 (uniqueness of the point over (theta,u), R<R_L, x<4), the symmetry in section 4 and Lemma 5, whose proofs I read and found correct;
* the hand derivation from (3.5) to (5.5), (5.6) and from section 7 to my form of the orbit equation, confirmed numerically as described in section 2;
* the correctness of the compiler, of the AVX-512 rounding, and of about 600 lines of C++.

Not covered: Proposition 2 and section 9 were read but not machine-checked, and section 10 and the quoted literature were not checked.
