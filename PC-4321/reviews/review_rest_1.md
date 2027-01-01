# Review "rest": short passages of parts E, F, J, K that had not been refereed (brief C)

Referee with a fresh context. Document: `scratch/final/v3/frozen/`. Own scripts: `scratch/final/v3/ref_rest/`, outputs in `ref_rest/out/`; the authors' programs were run on the copy `ref_rest/code/`.
Start: Thu Dec 31 13:04:10 UTC 2026. End: see the last line.

## Verdict

**Correct.** I found no error in any of the passages, and no gap in a proof. Nothing must be fixed; four small changes are recommended in (b). One of them (b3) concerns a sentence next to the passages of the brief and contains a small new result for λ=0.

## Table

| Step | Decision |
|---|---|
| E.1, "The second case occurs for every abs(λ)>1" (choice of ν, series, convergence, D'<0) | correct; own derivation, also of the leading coefficient of D for every ν |
| E.6, Lemma E3, case (β) | correct |
| E.6, "(β) implies abs(λ)>1" | correct |
| Theorem E, complete for every λ≠0? | yes: types I and II exhaust the horizons of (𝓢); type II is E.5, type I is Lemmas E2 and E3 |
| E.1, planar comparison with arXiv:0911.4518, `thmE_planar.py` | our side and the arithmetic are correct (paper not opened) |
| F.6, "Families" after Corollary F8 | correct; the sense of "tend to" should be stated (b1) |
| F.5, eigenvalue routine and its tests | correct; the program prints what the text says |
| F.5, table (7 rows), orders up to 12, horizon without reflection, kernel at n=1 | all numbers reproduced, with the authors' and with an independent program |
| F.5, "the same at both resolutions to 10⁻⁵" | true, but the output does not show it (b2) |
| K.7, third bullet, mode `pairs` | output as in the text; the program is reliable; the statement is confirmed by exact factorisation, in the full range and for both values of abs(λ) |
| J.6, last sentence, against K.1 and K.8 | consistent |

## (a) Must fix

None.

## (b) Should fix

1. **F.6, "Families", last sentence** (`parts/F_global_rings.md`, line 323). "Cannot tend to" has no stated meaning. The claim is true in a rather strong sense, which can be said in one more sentence. Proposed: "In particular, for Λ→0 such a family cannot tend to an extremal ring of the theory with Λ=0 whose near-horizon geometry is AdS3×S². It is enough that the dipole charge converges, so convergence away from the horizon suffices: the flux 4π𝓑a² is the same for all spheres around the ring, and for a constant value of 𝓑²/|Λ| it grows like |Λ|^{−1/2}, because 𝓑a²=1/(𝓑(4/3−|Λ|/𝓑²)) for type I and 1/(2(1−μ²)𝓑) for type II."
2. **F.5, orders up to 12** (line 225): "the same at both resolutions (N=56, 64) to 10⁻⁵". `thmF_modes.py near zd … 12` prints four decimals and compares with the tolerance 10⁻³, so a reader cannot see this. The statement is true: I find largest differences 8·10⁻⁷, 6·10⁻⁷, 1.5·10⁻⁶ for Γ(0)=0.30, 0.33, 0.35 (`two_res.py`). Correction: print the number in `near`, e.g. add to the line "found at both N" the value `max(min(abs(x-y) for y in S[0]) for x in both)`; or write "(four decimals)".
3. **F.1, lines 45–46, and K.7, line 251, case λ=0** (found with a control run for item 3). "For λ=0 it occurs at H=2 and H=3/2" is complete only for n,n′,ℓ,ℓ′≤40. In fact there are infinitely many values. For λ=0 and ℓ=n+1 (CS) reduces to n(n−1)ρ²−2n(n+2)ρ+(n+2)(n+3)=0 with ρ=H/(2−H/2); it has rational roots if N=n+1 solves N²−3m²=1, and the next solution N′=2N+3m, m′=N+2m has the root ρ=3m′(m′+1)/((N′−1)(N′−2)) in common with N, while N and N′ have different parity. So the alternative (b) of Corollary F1 (I), i.e. a pair (b) of K.7, occurs at H=4ρ/(2+ρ)=2, 3/2, 84/61, 308/229, 143/107, …→4/3, with (n,ℓ)=(1,2), (6,7), (25,26), (96,97), (361,362), (1350,1351), … (two neighbours for each H; exact, `pell_lambda0.py`). Corrections: in F.1 "for λ=0 it occurs for infinitely many values of H, for n,n′,ℓ,ℓ′≤40 at H=2 and H=3/2 only"; in K.7, line 251, "Whether 𝒟_λ contains further values for |λ|=1 and ½ is not known. 𝒟_0 is infinite and contains values with 𝓑²/|Λ|→∞" (H=308/229 is the first one of the sequence that is not in the table). No theorem is affected.
4. **Section 0, "Not refereed"** (`parts/00_header.md`, line 95): after this report the following items can be deleted there: the eigenvalue routine of F.5, the planar comparison, the remark on families, the existence statement in E.1 and the two arguments in E.6.

## (c) Suggestions

* E.1: the leading coefficient for general ν gives D'<0 without a reference to the end of E.6. With H=h₀/𝓑₀²: D−ln a = −(2/3)(2ν−1)H α² r^{2ν−2}/[(2ν−2)(2ν−1)H−H−4/3]+…; the bracket is positive for all ν≥2. ν=2, 3, 4 with the data of `thmE_series.py` give −54/119, −90/497, −126/1091, as printed there.
* E.1: "because (m) is linear and homogeneous in a_z": w' contains a_z², so better "because every term of (m) contains a_z or a_z' (Q=0) and the lower coefficients of a_z are zero".
* E.1: one of the eight horizons of `thmE_monotone.py` has y=−3.5, so a_z~r^{5/2}; this solution is in (𝓢) (g∈C², F∈C¹) but not smooth. One could say so.
* F.1 (I): for λ²=1 and ¼ "≤40" can be replaced by "≤1500" with a reference to K.7 (not for λ=0, see b3).
* F.5: "A referee recomputed all rows except that of Γ(0)=0.33 with an independent discretisation": this row was confirmed in the same way in `reviews/review_F_3.md` (line 77) and now here, so one can say "all rows". The orders up to 12.6 are confirmed here by an independent program for the first time (`review_F8_1.md` used the authors' program).
* K.7, third bullet: the exact test described below can be mentioned; it needs no numerical roots.
* `code/README_codes.md`, line 39: "where h/(sqrt3 B) must be rational" is true for `throats` and `den` (pairs (a)), not for `pairs`, which treats all real roots.

## What I checked and how

**1. Part E.** (By hand; exact checks with sympy in `partE_check.py`, own derivation of N from (b), (c), (m), (i).)
* *Horizons.* From β̂(0)=γ̂(0)=0 and E₀(w₁+2μ𝓑₀)=0: type I and type II are the only cases; 𝓑₀≠0 in both. Type II: (E5)=16μ²𝓑₀²l>0 and 2h₀>Σ/2, so 2h₀ is simple with the eigenvector (w₁,0,E₀), and Lemma E1 applies.
* *Second case.* ν/2<|λ|<√3ν/2 ⇔ H=16λ²/(3ν²)∈(4/3,4); the intervals with ν≥2 overlap and cover (1,∞). N is upper triangular and N₁₃=N₂₃=0; so the only orders without a unique solution are n=1 (B) and n=ν−1 (a_z), and both right sides vanish (for ν=2 both at n=1). After subtracting the terms up to n=ν−1 the matrix n−𝖩 is invertible for all later orders and the argument of A.3 applies. con=0 follows as in E.2. By Lemma E2 and the end of E.6, α≠0 excludes D≡ln a, so D'<0.
* *Lemma E2, (E9)–(E14′).* Rederived from (a)–(i), because Lemma E3 and the last step of the proof of Theorem E use them. The case distinction for δ=D−ln a (r₀=0, r₀>0 with either sign of δ'(r₀)) is complete.
* *Lemma E3 (β).* κJ<0 and (E14′) give ∂_sa_v≠0 as long as a_v≠0, so |a_v| increases. At a first zero s* of X: Y≠0 (det G<0), (E11) gives κY<0, (E12) gives Y∂_sX of the sign of κ, so ∂_sX<0, against ∂_sX≥0. Then q<0 by (E13), and by (E14) V∂_sD decreases while D<ln a. The chart (E1) is not used, so the interval may contain orbits with G_zz≤0.
* *(β) ⇒ |λ|>1.* |ra_v'−|y|a_v|≤Cr|a_v| gives |a_v|≥c₀r^{|y|}; a_v=O(r²) gives |y|≥2; y²=4μ²/H<3μ²=4λ².
* *Planar case.* With l=4, 1/a²=0. Both fields (μ²=1): E₀²=6−2𝓑₀², h₀=12, n(n+1)=Σ/h₀=2−2𝓑₀²/9, so n=−½+√(81−8𝓑₀²)/6=α with b=𝓑₀. Only magnetic field (any μ, b²=3): n(n+1)=4/3, again α. Only electric field: n=1, again α. μ=±1 ⇔ λ²=3/4, because 𝓑 and E₀ both ≠0 and 1/a²=2(1−μ²)𝓑₀²=0. α<1 unless b=0.
* *Programs.* `thmE_planar.py`, `thmE_series.py` (nine cases), `thmE_monotone.py`, `thmE_cas.py 5`: all True or satisfied; the numbers in the text (0.09a; eight horizons; |λ| from 1.02 to 4.11) agree. `reviews/review_E2_1.md` contains the Supplement that is quoted.

**2a. "Families".** The set of values in Corollary F8 is countable for fixed λ, and a countable connected subset of ℝ is a point. 𝓑²/|Λ|→∞ if the near-horizon data converge; the stronger statement with the flux is in (b1).

**2b. F.5.**
* *Authors' routine.* `exact`: 43+30+55+65=193 exponents at N=28, 36, 44, none missed, none spurious, largest deviation 4·10⁻⁹. `test 0.6 2.3`: 26 of 29, deviation 1.9·10⁻⁸, the three missing ones as in the text. `near` for all seven rows, `near zd … 12`, `n1`, `deform_typeII_check.py`, `thmF_noreflection.py modes`: as in the text (counts 113, 108, 105 without n=1; smallest ratio 0.02 at Γ(0)=0.35, n=5; 46 exponents without reflection).
* *Independent program* (`modes_iso.py`): block-diagonal metric with isothermal coordinates on the orbit space (10 functions instead of 14), own reduced equations, Chebyshev nodes, square quadratic eigenvalue problem from the evolution equations, the two constraints as a test. For the horizons with dipole charge I also solved for the background myself. The zero-dipole and the asymmetric background come from the authors' solver; they solve my equations with residuals from 4·10⁻¹⁰ to 10⁻⁶.
* *Results.* BTZ×S², four backgrounds, against (C3): every exact exponent found, nothing else, deviation ≤4·10⁻¹³. Inhomogeneous horizons: the complete lists in (0.4,5.6) agree for all rows within the rounding (5·10⁻⁵; in one nearly degenerate pair 8·10⁻⁵). Example, Γ(0)=0.33, next to n=1,…,5: 0.95031, 1.96775, 3.06309, 3.97953, 5.05666. Orders up to 12.6: 113, 108, 105 exponents, the same lists; nearest to an integer 2..12: 4.99856. Horizon without reflection: the same 46 numbers.
* *Kernel at n=1.* One even and one odd vector (zero dipole), one even vector, the tilt (with dipole), as in the text; none for n=2,…,5. The formula S₁[𝖦(f)]=−∇^a(Γ∇_af₀)+c k^{φ²} is correct (change of section v→v+f, y^a→y^a−rΓ∇^af).

**3. K.7, `pairs`.**
* *Program.* Output: |λ|=1: 8991004 roots, last Newton step ≤8·10⁻¹⁵, 350 pairs closer than 10⁻¹², no common value; |λ|=½: 8997000 roots, ≤7·10⁻¹⁵, 79 pairs, none. I rederived the polynomial and read the code line by line. The coefficients are integers below 1.1·10¹⁴<2⁵³, so they are exact in double precision; close pairs of all distances in the sorted list are examined (loop over `span`); the parity test and the exact gcd are correct; (CS0) has no solution in the range (H=16λ²/(3m²)).
* *Can a common root be missed?* No. *Double roots* do not exist in the range (exact, below). *Nearly equal roots of one polynomial* (distance <10⁻⁵) are computed with 50 digits. *Ends of the range:* roots at H=4/3 and H=4 exactly are excluded rightly, and the nearest other roots are at a distance ≥4·10⁻⁷ in g, far more than the margin 10⁻⁹. *Nearly equal roots of two polynomials:* the errors (about 10⁻¹⁴) are far below the tolerance 10⁻¹².
* *Is it a proof?* Strictly speaking the accuracy of the roots is inferred from the last Newton step, not enclosed. So I made an exact test (`pairs_exact.py`, python-flint): every polynomial 4P_{ν,ℓ}(g), ν=n or −(n+1), is factorised over ℚ. A common root of two of them has a minimal polynomial that divides both; so one only has to look for irreducible factors with a root in 2/3<|g|<2/√3 that occur for odd ℓ and for even ℓ. The real roots are counted with ball arithmetic.
  * |λ|=1, n,ℓ≤1500: 4500000 polynomials, 8991004 roots in the range (the same number as the program), 2252999 different irreducible factors, **none for both parities**; no multiple factor; smallest distance of a root from |g|=2/3: 3.0·10⁻⁴, from 2/√3: 4.3·10⁻⁷; of two roots of the same polynomial: 1.8·10⁻⁶.
  * |λ|=½: the same range: 4500000 polynomials, 8997000 roots (again the number of the program), 2253002 different irreducible factors, **none for both parities**; no multiple factor; distances 4.5·10⁻⁵, 7.3·10⁻⁷ and 1.8·10⁻⁶. (27 minutes with two processes for each λ.) So K.7, third bullet, is now proved by exact computation.
  * *Control, λ=0:* both programs do find common roots where they exist: for orders ≤40 exactly H=2 and 3/2, for ≤150 also 84/61, for ≤600 (exact program) also 308/229. This led to (b3).

**4. J.6.** The last sentence and "An application" in K.8 are logically equivalent and follow from Theorem K as stated in K.1 (R1′, 𝖠1, 𝖠2, F∧F=0, all λ). The second string of (J12) with Q=0 is purely magnetic: with F=±(√3q/4)dx∧dφ it solves the field equations with Λ=0 for every λ, |∂_t+∂_z|²=0, F²=6/q² at r=0 (`nullwave.py`). The statement on (P2) with ℓ=1 is correct: (n+1)(n+2)=(4−H)/H, so n=0 for H=4/3 and −1<n<0 for 4/3<H<4. That such a completion has no near-horizon geometry "in the sense of (R1′)" leaves open a slower approach than a power of r; the text says this correctly by naming (R1′).

`solution.md` contains the reviewed parts word for word.

## What I did not check

* The content of arXiv:0911.4518 and arXiv:2611.26287 (no network); only our side of the comparison.
* Corollary F8, Theorem F and Theorem K themselves; the first two bullets of K.7; part N; E.7; H.9 and the end of J.4 (excluded by the brief).
* The numerical results of F.5 are not a proof for the inhomogeneous horizons; the text says so.

End: Thu Dec 31 13:52:19 UTC 2026
