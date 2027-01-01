# Referee report M2: the programs of part M (thmM_*.py)

Start: 2026-12-31 18:24 UTC. End: see last line.
Object: ROOT = scratch/n25/frozen_M1; "M" = ROOT/M_zero_dipole_minimal.md; "code/" = ROOT/solution/code/.
My scripts are in scratch/n25/ref_M2/mine, all outputs in scratch/n25/ref_M2/out. I did not read the report of referee M1.

## Verdict: correct after minor fixes

The statements marked [Arb] and [cas] in part M are proved by the programs. I found no gap in a certificate, and no number on which a decision depends changes. The fixes concern one wrong remark about the set Z, wording, printed bounds that are rounded the wrong way, two wrong numbers in a docstring, and the README.

| program | decision |
|---|---|
| thmM_ball.py | set arithmetic sound; certificate at g_c valid (kappa 1.85e-13, box 1e-30) |
| thmM_family.py `discs`, `glue`, `link`, `members` | sound and valid (37 of 37 discs, all gluings, g_c, four real members); two wrong numbers in the docstring |
| thmM_orders.py | right matrix, sound tails, valid for n=1..59 (and 60..62) |
| thmM_large_n.py | the formulas of M.5, sound, valid for n>=60; nothing is evaluated only at sample points |
| thmM_equations.py | tests what it prints; `red` and the comparison in `lin` are exact tests at random points (I repeated both in a stronger form: true) |
| thmM_matrices.py | all 500 entries correct |
| thmM_tests.py | reproduced (not part of the proof) |

## (a) Must fix

None.

## (b) Should fix

1. **M:16** "We do not know whether Z is empty". This is wrong for the set Z that M.6 constructs. Z contains every g with cos(nχ₁(g))=0 for some n>=1 (M.6, second paragraph). χ₁ is analytic and not constant, so its values on any subinterval contain numbers (m+½)π/n; hence Z is not empty and even dense in (0.277,0.354). (Numerically χ₁ decreases from 3.94 to 3.40; examples: g≈0.2776, 0.3025, 0.3235 for n=2, 3, 4.) Theorem M is not affected. Write: "(1) the exceptional values g∈Z. The set Z constructed in M.6 is dense in the interval, because it contains all g with cos(nχ₁(g))=0 for some n. We cannot prove that there are g for which N_g has an odd mode of integer order that is not a gauge mode; numerically there are, e.g. n=2 at g≈0.3185 and n=3 at g≈0.2944. The theorem gives no information about a single given member, …" (the rest unchanged).
   (These two values: my program, two resolutions, g=0.318475 and 0.294431. `thmF_modes.py near zd 0.31847497 -1` and `near zd 0.29443111 -1` give the exponents 2.0000 and 3.0000, and their direct tests at n=2, 3 give 2e-7, 1e-6.)
2. **M:166** "for n=n₀=60 the suprema are". Wrong: the table contains bounds from interval arithmetic, not the suprema (true values, e.g.: sup‖C‖ about 8.8, table 18.1; inf s'' about 0.109, table 0.071). Write: "for n=n₀=60 the program obtains the following upper bounds for the suprema (for s'': a lower bound for the infimum)".
3. **M:170**, h_c = 17.1. As an upper bound this is rounded the wrong way: the program's bound is 17.1049. Write 17.2. All other entries of this table are rounded correctly, and E_D = 2.03 was computed with the unrounded h_c.
   The same in M.3: **M:85** "|p−p⁰|≤8.1·10⁻⁸": the program's bound is 8.107·10⁻⁸; write 8.2·10⁻⁸. **M:81–83** (max κ, max e): the bounds are A 0.04707 and 8.1009·10⁻⁸, B 1.708·10⁻⁸, C 6.817·10⁻⁸; write A 0.048 and 8.2·10⁻⁸, B 1.8·10⁻⁸, C 6.9·10⁻⁸. (Reason: thmM_large_n.py:151 and thmM_family.py:276 print to nearest. The decisions use the unrounded numbers.)
4. **code/thmM_family.py:3** "38 overlapping discs": there are 37. **code/thmM_family.py:7** "B from 0.30 to 0.3495": the last centre is 0.3490.
5. **M:53** "the program derives them from (M3) and compares" with **code/thmM_equations.py:158–168**: the comparison is made only at four random rational points. Replace lines 158–168 by this symbolic comparison (I ran `lin` with exactly these lines: True; the comparison takes less than a second, and changed entries are detected):

        V={k:sp.Symbol(k) for k in ('Q','Q1','G','iG','G1','F','iF','F1','c','Phi1','Phis','mu')}; T._r=lambda a,b: sp.Rational(a,b)
        red=lambda e: sp.expand(sp.expand(e).subs({V['iG']:1/V['G'],V['iF']:1/V['F']})); ok=True
        for Ms,f in zip(R,(T.L1,T.L0,T.C1,T.C2)):
            D=f(V); keys=set(D)
            for a,M in enumerate(Ms):
                for i in range(M.rows):
                    for j in range(M.cols): keys.discard((a,i,j)); ok&=(red(M[i,j]-D.get((a,i,j),0))==0)
            ok&=not keys
        print('   equal to thmM_matrices.py (symbolically, all entries):',ok,round(time.time()-t),'s',flush=True)

   or write in M:53 "and compares them at four random rational points in exact arithmetic".
6. **code/README_codes.md**: no entry for the programs and data of part M. Add after line 43:

        | `thmM_equations.py [red] [lin] [pole]`, `thmM_equations.py gen` (8 minutes; `gen` writes `thmM_matrices.py`) | exact checks of (M3), (M5), (M6), (M8), (M12), of the equation for rho_1 and of the divisions by Q | M.2, M.5 |
        | `thmM_ball.py [OUT]` (python-flint; needs `thmM_data.json`; 2 minutes) | certified solution at g_c=0.30-0.10i; writes `thmM_gc.json` | M.3 |
        | `thmM_family.py discs [NPROC]`, `glue`, `link`, `members` (python-flint; needs `thmB_lambda1_proof.py`, `thmM_data.json`, `thmM_gc.json`; `discs`: about 15 minutes with 13 processes, `members`: 4 minutes) | certificates on 37 discs (written to `thmM_discs.json`), gluing, identification of g_c and of the members of Theorem B2 | M.3 |
        | `thmM_orders.py NPROC n1 n2` (python-flint; needs `thmM_gc.json`, `thmM_matrices.py`; about 80 s for each order and process) | orders n<=59 at g_c | M.4 |
        | `thmM_large_n.py [n0] [M]` (python-flint; needs `thmM_gc.json`, `thmM_data.json`, `thmM_matrices.py`; 2 minutes) | energy estimate for n>=60 at g_c | M.5 |
        | `thmM_tests.py energy [n ..]`, `exponents` | numerical tests, not part of the proof | M.5, M.7 |

## (c) Suggestions

* M:189: mention here, too, that exponents pass through integers already for small n (the two values in (b) 1).
* code/thmM_equations.py: `red` uses 6 random jets with numbers of height 9. Use larger numbers (30 jets with height 10^6 take 3.5 s; all true). Line 150: import thmM_matrices after the `gen` branch, otherwise `gen` fails if the file is missing; line 148 writes to the current directory instead of the program's folder.
* M:74 "work in it without change": add that the program keeps a separate rest for every order i<=N in y and one for the tail; the argument is the same.
* code/thmM_family.py:295: the branch with the ad hoc radius 1e-30 leaves out the signs T.SG and is not needed. It is never taken for the four members (checked). Delete it and always use `u.at(t)`.
* Several rigorous conditions are `assert`s (thmM_ball.py:84, 205, thmM_family.py:130, 284, 294, thmM_orders.py:36, 53, thmM_large_n.py:19, 93, 124, 143, 149). `python -O` removes them. Raise errors instead, or say in the README that -O must not be used.
* Add the outputs of `link`, `members` and `thmM_tests.py` to ROOT/outputs.
* When part M is merged, solution.md:71 (exponents at |λ|=1 "known only numerically"), 79 (list of computer-assisted theorems), 103 ("The letters I and M are not used.") and 1520 (b) have to be changed.

## What I checked, and how

**1. Enclosures (thmM_ball.py, thmM_family.py).**
* I derived every operation line by line: product, inverse, integ, avg, mulx, division by y, evaluation (TS, SR, RG), derivatives with respect to p and g, conversion to floats (`up` rounds upwards and rejects nan and inf), weights, self-map, kappa, e, uniqueness for fixed gamma, `inside`, `glue`, `link`, `members`, and the signs at the pole. No tail is attributed to a wrong order, and no radius is lost.
* Random tests with exact members of the sets (fuzz.py, fuzz2.py): no violation for any operation; the bounds are nearly attained, so the tests are sharp.
* Negative test: a disc with twice the radius is rejected (e = 1.1e-5 > r).
* The contraction acts in the algebra of power series in gamma, so the zero is analytic in gamma; the estimates can be evaluated at each gamma, which gives pointwise uniqueness. The real discs cover (0.2770, 0.3540).

**2. thmM_orders.py.**
* Index order (row, column), powers of n, parity data at x=0, recursions, sign of y at the pole, (M11), value and derivative tails, scaling and the criterion |1−BM|<1 are right.
* Own matching matrix (Runge–Kutta and collocation, own background): the ratios smallest/largest singular value for n = 1, 2, 3, 7, 20, 40, 59, 60 are 1.166e-4, 5.12e-4, 6.14e-4, 6.55e-4, 3.52e-4, 3.46e-5, 3.17e-6, 2.79e-6, equal to the program's. For n=7 all matrix entries agree to 1e-12.
* Negative tests: for n=1 without Hx(1)=0 the certificate fails, and the ball matrix annihilates the tilt (M8). At my (complex) exponents the matrix is singular.
* The actual tails are always below (M11).
* All exponents at g_c with Re n<9: only the tilt is an integer; the distances from 2, …, 8 are 0.22, 0.40, 0.53, 0.65, 0.75, 0.85, 0.96. This agrees with (M10).

**3. thmM_large_n.py.**
* I derived (M12)–(M15), all constants and their dependence on n by hand and compared them with the program. The constant terms that are dropped before a division by Q are exactly zero by [cas] `pole`. The intervals cover 0<=s<=1 without gaps, and every matrix is evaluated on whole intervals.
* Second program written from the text of M.5: 17716 comparisons of matrix entries and scalars with the program's balls (points and intervals), no violation. (M13) holds to 1e-14 with my matrices; (M14) and the bounds E_N, E_D hold for random functions.
* Suprema on a grid of 203 points: β₁ 2.890, β₀ 2.588, a₁ 11.58, a₂₁ 9.525, a₂₀ 8.548, a₃S 3.755, a₃R 4.787, g₁ 0.768, g₀ 0.688, inf s'' 0.109, |Γ| 0.358, ‖C‖ 8.77, h_c 16.7, ζ 5.5e-3, E_C 0.145, E_N 0.067, E_D 1.30, sinϑ in [0.1273, 0.1332]: all inside the bounds of the text. The smallest eigenvalue of the matrix in (M15) is 1.7 with the program's η₆₀ and 2.6 with the true one, so the margin is large.
* With M=2400 the program gives the same decision with tighter bounds. It also succeeds with n₀=55 (5805 intervals), so the two methods overlap for n = 55, …, 62; with n₀=20 it answers NOT DECIDED, as it must.

**4. thmM_equations.py, thmM_matrices.py.**
* test5d evaluates the five-dimensional equations from the metric, independently of the reduction, with eps^{t r x φ¹ φ²}<0 as in the document. Negative tests: a wrong Chern–Simons sign, a wrong coefficient of AAᵀ and a wrong term in the first constraint are detected.
* Own linearisation of the five-dimensional equations (own Ricci tensor, 300 bits, 8 random points, n between 2 and 60, all columns, u, u', u''): L₁, L₀₀+nL₀₁+n² and both constraints agree to 1e-73.
* Symbolic comparison (item (b) 5): all 500 entries (181 non-zero) are equal. `gen` reproduces thmM_matrices.py except for comments.
* `pole`: all identities that are used for divisions, the structure of K, the row D and the tilt also hold in my own evaluation (1e-73).

**5. Background.** Own collocation in x² (36 digits): the 88 parameters at g_c agree to 8e-36; the members g = 0.28, 0.30, 0.32, 0.35 agree with Theorem B2 to 3e-15. All 37 discs, points on |γ|=1: my solution differs from p⁰(γ) by at most 0.006·e. Own matching map for two discs at random points of the box: |1−A·DG| <= 2.2e-4 (claimed 0.018 and 0.032), |A·G(p⁰)| below the claimed bound.

**6. Reruns.** All give the stored numbers: equations (all lines True), ball (same JSON), all 37 discs (same JSON), glue, link, members, orders n = 1, …, 62 (all lines equal; max |1−BM| for n<=59 is 6.9e-5), large_n, tests; `thmF_modes.py near zd 0.30 -1` gives the 50 exponents of M.7.

**7. Quotations.** B.4, B.1/B.3, D1, Theorem F part 1 (b), F8, G.2 (Steps 1, 2, 5), G3, H.1 and H.3 of solution.md say what part M takes from them.

## What I did not check

* The mathematics of M.2 (Steps 1, 2, 5) and M.6 beyond a reading; this is the task of referee M1.
* The proofs in solution.md (taken as given).
* The libraries (FLINT/Arb, python-flint, sympy) themselves. My independent numbers agree with their results wherever I compared them.

End: 2026-12-31 19:26 UTC
