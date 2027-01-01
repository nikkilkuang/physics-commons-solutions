# Referee report: claims of the summary documents, E.7 / Corollary E2, converse of Theorem D, citations, reproduction

Start 2026-12-30 12:49:52 UTC, end 2026-12-30 13:25:31 UTC (both `date -u`).

Reviewed versions (md5): solution.md `ca9c3512…`, README.md `12eb87ef…`, novelty.md `d525e0f0…`, status.json `f30ff3b0…` (12:48:47Z) **and** `e1a22126…` (13:04:12Z). status.json was changed while I was working; only the last open issue differs (issue A6). All other files were unchanged at the end. solution.md is exactly the output of build.py. Line numbers are those of solution.md unless a file is named.

My files: `scratch/review_repro/` (`code/` = copy of the codes, `out/` = all outputs, `out/times.tsv` = wall times, `my/` = my own checks). I changed no existing file.

## Verdicts

* **Task A: correct after minor fixes.** I found no fatal error and no gap that needs a new idea. The theorems in the body support the main claims. Several summary sentences are wider than the theorem behind them (A1–A10), one of them is a novelty claim that is false as worded (A4). E.7 is complete once its standing assumptions are written down (A11). The converse of Theorem D is correct (A12).
* **Task B: correct after minor fixes.** All 70 commands run with exit code 0 and give what is promised. Every number in the tables, and every number in the text for which a command exists, is reproduced (two entries of the table in F.5 differ by one unit in the last digit, one was found at one resolution only). A few statements have no command (B1).

## 1. Claims against the body

"Negative result" is justified. task.md defines a ring by the horizon topology S¹×S², and the footnote of arXiv:1808.02727 includes locally AdS spacetimes. With that reading Theorem A is a counterexample for λ=0. Two things are said clearly enough, in section 0 (table, Theorem A, "What is not settled"), README lines 3, 8, 17–18, 44–46 and the status.json headline: Theorem A is a wrapped black string with *locally* AdS5 asymptotics, and rings in *global* AdS5 are not settled. Only the field `"claim": "negative result"` in status.json has no qualifier; I would write `"negative result (counterexample for lambda=0, locally AdS5)"`.

| Claim (place) | Support | Result of the comparison |
|---|---|---|
| λ=0, locally AdS5: false (l. 18, 29; README 8) | Theorem A | hypotheses agree (every Λ<0, a>0, R_z>0; analytic horizon; f>0). "Explicit": A7 |
| 0<\|λ\|≤1, SO(3)×U(1): true (l. 19, 31; README 9; status headline) | Theorem E **and** Cor. E2 | regularity and theorem number wrong in l. 19 and README: A1; conclusion in l. 31: A2 |
| 0<\|λ\|≤1, U(1)², homogeneous (l. 19) | Cor. F1 (III) | correct; needs (R1), (R2), not said there: A5 |
| global AdS5, homogeneous, all λ (l. 18, 19, 35; README 12–13, 17; status headline) | Theorem F part 1, Cor. F1 (I), (II) | correct; needs (R1), (R3): A5 |
| near-horizon route fails (l. 23–24; README 10) | C.1, Theorems B, B2 | correct |
| Theorems B, B2 (l. 33) | B, B2 | correct (every Λ<0 by scaling; \|λ\|<1 and \|λ\|=1) |
| Theorem D and converse (l. 34) | D and the remark after it | correct (section 3 below) |
| Theorem C (l. 37; README 14) | Theorem C + Prop. F2 | correct; "explicitly known": A7 |
| \|λ\|≤1 sharp for the radius (l. 32) | E.1, l. 251 | true; convergence of the series is not stated: A8 |
| "the countable set is dense" (l. 21; README 45; status 23) | C.2, F.1 | shown for type I only: A9 |
| not settled (l. 39–40; README 18, 45–46) | F.6, E.1 | "no odd integer exponent" is wrong as worded: A3; \|λ\|>1 is missing: A10 |
| status of the claims (l. 42; README 47–49; status 5) | — | A13, A14 |
| novelty (novelty.md 24; status 6) | — | A4, A15 |

The only understatement I found is A17. The statement that the earlier reviews (A, BD, C, E, F_1, F_2) all ended with "correct after minor fixes" is true, and the fixes I spot-checked are in the text.

## 2. Section E.7 and Corollary E2

**The argument is right.** What I checked:

* *Continuation of D.* For g=ε dρ²+G_{AB}(ρ)dx^Adx^B+e^{2D}dΩ² the components R_{vv},R_{vz},R_{zz},R_{θθ} contain the second derivatives of G_{11},G_{12},G_{22},D with the diagonal matrix (−1/2ε,−1/2ε,−1/2ε,−e^{2D}/ε), and the two Maxwell equations contain 𝒜_A'' with √|g|G^{AB}/ε (sympy, `my/e7_a_checks.py`). The Chern–Simons term has no second derivatives. So D is analytic as long as det G≠0, also where g_zz=0.
* *One-way crossing.* True. Let ν be a defining function of 𝒩. grad ν is null and non-zero on the connected 𝒩, so it is future-directed everywhere on 𝒩 or past-directed everywhere on 𝒩, and dν(X)=g(grad ν,X) has a fixed sign for all future-directed timelike X. The curves from q to ℐ and from ℐ to q stay in M, because each of their points lies in I⁺(ℐ)∩I⁻(ℐ).
* *Orbits of dimension <4, circle, more than two ends.* If the action is proper, M/𝒢 is a connected Hausdorff 1-manifold with boundary. The two ends "horizon" and "ℐ" exclude a circle, boundary points and a third end. Boundary points can also be exceptional 4-dimensional orbits, not only lower-dimensional ones as the text says; the same argument excludes them.
* *Contradiction at ℐ.* Correct, but the footnote in C.5 needs ĝ∈C³, while A.0 defines the asymptotics with C^{1,1}. The sentence in brackets is the better proof and can be made complete in two lines (below).

**What has to be stated** (all natural, none is in the text now):

1. ℐ is *connected* (one end), and M=I⁺(ℐ)∩I⁻(ℐ) is defined with this ℐ. With several components M can be disconnected, and curves from and to different components would not give the contradiction.
2. M is time-oriented, and 𝒢 acts on M∪ℐ, *properly* (for example M≅ℝ×Σ with ξ=∂_t). Without this M/𝒢 need not be Hausdorff. With it ℐ/𝒢 is a point, so ℐ is one 4-dimensional orbit with a collar.
3. The region 0<r<δ′ lies in M. Reason: "horizon in the boundary of M" gives orbits {r=r_i}⊂M with r_i→0 (choose the sign of r). For small r the orbits are timelike, so any point with r between r_i and r_j lies on a future-directed timelike curve from {r=r_i} to {r=r_j}, hence in M.
4. Nothing else is assumed about the horizon or the region outside: g and F are C² and C¹ in M. Completeness is not needed.

Proposed text for the end of E.7: *"On M the metric is g₃⊕a²dΩ². So e^θ∧e^φ is an eigenvector of the curvature operator R^{ab}{}_{cd} on 2-forms with the eigenvalue 1/a² at every point of M. In the frame of A.0 the matrix of this operator tends to −L^{−2}·1 at ℐ, so all its eigenvalues, which do not depend on the frame, tend to −1/L²: a contradiction."* (Eigenvector statement checked with sympy.) This uses only the definition in A.0, with "some orthonormal frame" instead of "a static orthonormal frame", because the solutions of E2 need not be static.

## 3. Remark after Theorem D (converse for λ≠0)

**Correct.** Own derivation from the 5D equations in the frame ∂₁=k=v (`my/d_remark.py`):

* M^{φ²} = (1/Γ)[(Γp(a₂'−ωa₁'))'−2μΦa₁'] and E^{φ²}{}_{φ¹} = −(1/2Γ)[(Γp²ω')'+4a₁'Γp(a₂'−ωa₁')]. With a₁'=Φ' this gives exactly the two first integrals of the text, with the right signs.
* The four pole conditions have the only solution Φ(x₊)=Φ(x₋), c=−μΦ*², β=(8/3)μΦ*³. In the case Φ(x₊)=−Φ(x₋) the sum and the difference of the last two are 2β and −(16/3)μΦ*³, so both vanish.
* Two clauses are missing. (i) The left sides vanish at the poles because p→0 *and* a₁, a₂, ω=γ₁₂/γ₁₁ are smooth functions of x there (said in D.3, not here). (ii) k=0 is parallel to v in the trivial sense; for λ≠0 it does not occur (Theorem D, part 2). So "if and only if" is right for λ≠0 without the extra hypothesis k≠0.
* "(For λ=0 this fails.)" is true but has no proof or reference. I found examples numerically (`my/lam0_converse.py`): λ=0, Λ=−1, C²=1, Γ(0)=0.15, F(0)=1, k=κv with κ=0.025, 0.05, 0.075, 0.1 and q=2.753681631, 2.796435180, 2.635886735, 2.228813072 (equal periods at the poles; constraint, not imposed, ≤3·10⁻¹⁴; same digits for N=20, 28, 36).

## 4. Citations

All five verbatim quotes agree with the TeX sources (script `my/quotes.py`): 1808.02727 main.tex l. 173 and the footnote on global assumptions, 1308.6461 l. 445, 0812.3424 ergoset8.tex l. 745–748, title of 2210.02473. The descriptions of 2606.26263, 2611.26287 (footnote on the leading approximation), 2403.08467 (generic values of the horizon area), 0708.2402 (exponent γ, formula for α₂) and 2612.21390 (author, theory) also agree. Every paper in README/novelty has an arXiv id. Without identifier: see A16. "INSPIRE lists 4 citing papers" cannot be checked offline (it is in log.md, 08:17 UTC).

## 5. Reproduction

Python 3.12.16, numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, mpmath 1.3.0, python-flint 0.9.0; 16 CPUs, shared with other referees (load 30–55), so the wall times are upper values. On the first, less loaded pass the scripts reported 2.9 s (reduction), 5.4 s (suff), 7.9 s (D+). `thmB_lambda1_proof.py` was run alone, case by case. The regenerated `deform_rows.pkl` and all six `chiII_*.pkl` are byte-identical to the shipped files.

| # | command | wall time (s) | result |
|---|---|---|---|
| 1 | `nh_reduction_check.py` | 24.4 | ALL OK |
| 2 | `nh_vframe_check.py suff` | 44.3 | True (all) |
| 3 | `nh_vframe_check.py nec` | 21.8 | True (all); determinant −Q⁵/(16Γ⁶) as in D.1 |
| 4 | `m1_known_solutions.py A` | 5.4 | PASS |
| 5 | `m1_known_solutions.py B` | 1.8 | PASS |
| 6 | `m1_known_solutions.py C0` | 4.3 | PASS |
| 7 | `m1_known_solutions.py C1` | 10.2 | PASS (λ=−1); prints a False pattern for λ=+1 (other orientation) |
| 8 | `m1_known_solutions.py D+` | 55.7 | PASS (λ=+1); False pattern for λ=−1 |
| 9 | `m1_known_solutions.py D-` | 54.1 | PASS (λ=+1); False pattern for λ=−1 |
| 10 | `m1_known_solutions.py E` | 5.9 | PASS |
| 11 | `thmA_cas.py` | 32.6 | True (all) |
| 12 | `thmA_flow.py` | 8.3 | True; constraint ≤9.3e-13, deviations ≤7.7e-6 at r=1e4 |
| 13 | `thmE_cas.py 1` | 34.8 | True (all) |
| 14 | `thmE_cas.py 3` | 13.3 | True (all) |
| 15 | `thmE_cas.py 4` | 18.9 | True (all) |
| 16 | `thmE_series.py II-a` | 15.6 | D-coefficients 0 |
| 17 | `thmE_series.py II-b` | 10.5 | D-coefficients 0 |
| 18 | `thmE_series.py II-0` | 8.9 | D≠0 (as expected at λ=0) |
| 19 | `thmE_series.py I-ex` | 6.3 | D-coefficients 0 |
| 20 | `thmE_series.py I-1` | 2.2 | D-coefficients 0 |
| 21 | `thmE_series.py I-2` | 2.1 | D-coefficients 0 |
| 22 | `thmE_series.py I-s` | 8.6 | −(54/119)A₁² at order 2, as quoted |
| 23 | `thmD_identities.py` | 1.1 | True (all) |
| 24 | `thmB_perturbation.py` | 3.4 | True (all); φ₃(1)=4/9−μ²/3, l=ε⁴(1−λ²)/9 |
| 25 | `thmB_lambda1_proof.py eqs` | 0.9 | True |
| 26 | `thmB_lambda1_proof.py 0.28` | 21.2 | PROVED |
| 27 | `thmB_lambda1_proof.py 0.30` | 21.9 | PROVED |
| 28 | `thmB_lambda1_proof.py 0.32` | 75.3 | PROVED |
| 28 | `thmB_lambda1_proof.py 0.32` | 50.4 | PROVED (second run, same numbers) |
| 29 | `thmB_lambda1_proof.py 0.35` | 32.7 | PROVED |
| 30 | `thmB_lambda1_numerics.py` | 12.1 | 4 members × 3 resolutions; agrees with the table of B.4 |
| 31 | `deform_lin.py` | 4.6 | writes deform_rows.pkl, byte-identical to the shipped file |
| 32 | `deform_spectrum.py btz 0 1` | 0.8 | True; polynomials as in C.4 |
| 33 | `deform_spectrum.py btz 0 gen` | 1.5 | as in C.4 |
| 34 | `deform_spectrum.py btz 1 1` | 1.4 | gauge mode True; as in C.4 |
| 35 | `deform_spectrum.py btz 1 gen` | 3.3 | as in C.4 |
| 36 | `deform_spectrum.py btz gen 1` | 2.7 | gauge mode True; as in C.4 |
| 37 | `deform_spectrum.py btz gen gen` | 7.3 | as in C.4 |
| 38 | `deform_spectrum.py dyon 0 1` | 0.8 | True, True; as in C.4 |
| 39 | `deform_spectrum.py dyon 0 gen` | 0.9 | as in C.4 |
| 40 | `deform_spectrum.py dyon 1 1` | 1.1 | gauge mode True; as in C.4 |
| 41 | `deform_spectrum.py dyon 1 gen` | 2.8 | as in C.4 |
| 42 | `deform_spectrum.py dyon gen 1` | 2.1 | gauge mode True; as in C.4 |
| 43 | `deform_spectrum.py dyon gen gen` | 4.9 | as in C.4 |
| 44 | `deform_checks.py` | 2.6 | True (all) |
| 45 | `deform_typeII.py 0 1` | 1.0 | True, True; factor −48/μ² |
| 46 | `deform_typeII.py 0 gen` | 1.0 | True; factor −48 |
| 47 | `deform_typeII.py 1 1` | 1.1 | True, True; degree E⁸, −μ²/36 |
| 48 | `deform_typeII.py 1 gen` | 1.3 | True; E¹², coefficient as in F.4 |
| 49 | `deform_typeII.py gen 1` | 1.3 | True, True; E¹², −28μ²/3 |
| 50 | `deform_typeII.py gen gen` | 1.6 | True; E¹⁶, coefficient as in F.4 |
| 51 | `deform_typeII_check.py 1` | 23.5 | largest distance 1.6e-12 |
| 52 | `deform_typeII_check.py -1` | 23.9 | largest distance 5.6e-12 |
| 53 | `thmF_riccati.py` | 1.1 | True |
| 54 | `thmF_modes.py test 0.6 2.3` | 27.1 | max distance 1.9e-8; 3 of 29 exact roots not resolved |
| 55 | `thmF_noreflection.py` | 1.3 | numbers as in F.5; 5D residual ≤4e-10 |
| 56 | `thmF_double_cs.py 1 40 40` | 1.3 | 0 common values |
| 57 | `thmF_double_cs.py 1/4 40 40` | 1.3 | 0 common values |
| 58 | `thmF_double_cs.py 0 40 40` | 3.3 | H=2 and H=3/2, as quoted |
| 59 | `thmF_modes.py near zd 0.30 -1` | 39.5 | row 1 of F.5 |
| 60 | `thmF_modes.py n1 zd 0.30` | 3.0 | one even (const ≠0), one odd (tilt) |
| 61 | `thmF_modes.py near zd 0.33 -1` | 43.3 | row 2 of F.5 |
| 62 | `thmF_modes.py n1 zd 0.33` | 3.7 | same |
| 63 | `thmF_modes.py near zd 0.35 -1` | 40.9 | row 3 of F.5; ratio 0.02 at n=5 |
| 64 | `thmF_modes.py n1 zd 0.35` | 3.8 | same |
| 65 | `thmF_modes.py near sq -0.4 1 1` | 9.2 | row 5 of F.5 (3.9695/3.9785, one N only) |
| 66 | `thmF_modes.py near sq -0.4 1 -1` | 9.0 | row 4 of F.5 (1.9389 for 1.9390) |
| 67 | `thmF_modes.py n1 sq -0.4 1` | 1.3 | one even, no odd |
| 68 | `thmF_modes.py near sq 0.4 0.5 1` | 8.4 | row 7 of F.5 (3.0118 for 3.0119) |
| 69 | `thmF_modes.py near sq 0.4 0.5 -1` | 9.5 | row 6 of F.5 (4.0663) |
| 70 | `thmF_modes.py n1 sq 0.4 0.5` | 1.3 | one even, no odd |

**Comparison of the numbers.** A.7: all agree. B.4: both tables agree in every digit (including N, 𝒴, κ, ‖A‖, M); the independent check agrees (F(0) is printed with 10 decimals, the other numbers with 12). C.4: all polynomials agree. E.1: −54/119 agrees. F.1: double coincidences agree (0, 0, H=2 and 3/2). F.4: degrees and leading coefficients agree. F.5: all 35 table entries agree within one unit of the last digit, except that 3.978 needs a remark (B4). D.1: determinant −Q⁵/(16Γ⁶) agrees. In addition I searched all numbers with two or more decimals of parts A–F in the outputs by script (`my/nums.py`; a weak test for short numbers): only 1.9390, 3.0119 (B4) and Γ(0)=0.0782 are not found, and the last one is an input of `thmF_noreflection.py`.

**Statements that no listed command reproduces, with my own check:**

| Statement | My check |
|---|---|
| A.0 (i): C²=4/(3d₀⁴) | true (sympy) |
| A.3: spectrum of J | true (sympy, characteristic polynomial) |
| A.5 (vi): list of sectional curvatures, curvature operator diagonal | true (sympy) |
| (E2) tilt, w̃₁, Ẽ₀ | true (sympy) |
| B.4, l. 550: "numerically Λ=0 along this whole branch" (\|λ\|=1) | true: own collocation code gives \|Λ\|g<3·10⁻¹⁶ for ε=0.02,…,0.9 (`my/lam1_branch.py`; for λ=1/2 the same code gives ε⁴(1−λ²)/9 to leading order and (B5) to 7 digits) |
| B.4, l. 550: identity 2Λ∫Γ(Φ−Φ*)=Φ*(…) at \|λ\|=1 (only tested numerically by the author) | true: exact total derivative found (`my/b4_identity.py`) |
| B.4, l. 594–595: small radius of convergence for Γ(0)=0.25, 0.40 | root test: 0.10 at the pole for 0.25; for 0.40 it is 0.45 at the centre and 0.35 at the pole, so "resp. at the centre" is not the worst place |
| C.4 (l. 686), F.4 (l. 903): one minor = non-vanishing factor × polynomial | true; needs the option `-v`, which is not in the list. I ran all 12 cases (`out/spectrum_v.txt`) |
| F.5, l. 947: S₁[𝖦(f)]=−∇^a(Γ∇_af₀)+c k^{φ²} | true (sympy, `my/s1_gauge.py`) |
| F.6: 0<n<1 for (P2), ℓ=2, H<12/5 | true (by hand) |

## Issues

Severity: no "fatal", no "gap".

**Task A**

* **A1 [minor, wrong hypothesis] l. 19 and README 9: "assuming only a C² metric at the horizon: Theorem E".** The setting (l. 238) assumes g∈C² **and F∈C¹**. This is not automatic: review_E_1, issue 3, gives exact solutions with g∈C² and F∉C¹. And the nonexistence of locally AdS5 solutions is Corollary E2. *Fix:* "assuming g∈C² and F∈C¹ at the horizon: Theorem E and Corollary E2" in both places.
* **A2 [minor] l. 31: "the radius of the S² orbits is constant. So it is not asymptotically locally AdS5."** Theorem E gives this on the null patch [0,R) only. The second sentence needs E.7. *Fix:* "…is constant on the null patch next to the horizon. Hence (Corollary E2) the horizon does not bound the domain of outer communication of an invariant asymptotically locally AdS5 end."
* **A3 [minor, wrong as worded] l. 39: "no odd integer exponent n≤5".** n=1 does occur among the odd modes (tilt and change of section, l. 947). *Fix:* "no odd mode of integer order n≤5 other than gauge modes".
* **A4 [minor, but fix before release: novelty claim false as worded] novelty.md 24 and status.json 6: no paper found with "a nonexistence theorem for charged rings in global AdS5".** Such a theorem is known for supersymmetric rings, which are charged and extremal. The source of the conjecture says so in its introduction (1808.02727, main.tex l. 65, citing hep-th/0611351 and arXiv:1306.0017), and so does task.md. The manuscript never mentions it. *Fix:* write "for non-supersymmetric charged rings"; add a row with these two papers "as quoted in 1808.02727". Also add one sentence that the solution of Theorem A is not supersymmetric (λ=0 is not the supergravity value and F∧F≠0), because the conjecture is about non-supersymmetric rings.
* **A5 [minor] assumptions missing where the claim is made:** l. 18–19 (table), README 17 ("nonexistence proved, all λ"), status.json headline, l. 775 ("in particular it does not occur in a ring in global AdS5"). (R3) is an assumption for global AdS5, (R2) for the U(1)² statement about locally AdS5 ends; both are said only later. *Fix:* add "(assuming (R3))" and "(assuming (R2))" there; in l. 775 write "in a ring in global AdS5 that satisfies (R3)".
* **A6 [minor, inconsistency] status.json 26, changed at 13:04:12Z.** It now reports numerical indications (λ=0.05, 0.1: AdS5-like end; |λ|=1: none found) that are in no document of `solution/` and have no code there. README 26 says that `scratch/` is not needed for the results. *Fix:* mark this entry "unreviewed, scratch only" or remove it until it is documented. The table ("Otherwise open") is compatible with either outcome.
* **A7 [minor] l. 18 "Explicit family", l. 37 "explicitly known solution".** Theorem A and G_{α,τ} are given by a convergent series and an existence proof, not by a formula. *Fix:* "Family of counterexamples (constructed by a convergent series and a global existence argument)"; "that of extremal BTZ×S², resp. of the solution of Theorem A".
* **A8 [minor] l. 251: "there are smooth solutions".** The script gives Taylor coefficients to order 5 only. *Fix:* add "(the series converges as in A.3, because J has no positive eigenvalue: σ∈{0,−3} for the two eigenvalues m=2h₀, Re σ<0 for the others)".
* **A9 [minor] l. 21, README 45, status.json 23: "dense".** Shown for type I only (l. 644, 777). For type II with λ≠0 it seems true: the leading part of χ for n~t, L~t² is −(1/1024)((w+2μ²)n²−(1−μ²)L)⁸ (exact), and for λ=1/2 the largest gap in 0.2<w<2.2 is 0.108, 0.034, 0.019 for ℓ≤10, 20, 40 (`my/typeII_density.py`). *Fix:* "dense for type I", or add this argument to F.4.
* **A10 [minor] |λ|>1 is missing** in the table and in "What is not settled", although l. 251–252 says that the case is open. *Fix:* add item (4): "|λ|>1: the proof of Theorem E does not apply, and for 1<|λ|<√3 its statement is false; whether locally AdS5 solutions with SO(3)×U(1) symmetry exist is open."
* **A11 [minor] E.7, l. 350–363: standing assumptions.** See the four points and the proposed text in section 2.
* **A12 [minor] l. 401–402: two clauses and the λ=0 example.** See section 3. *Fix:* add "(a₁, a₂, ω are smooth at the poles as in D.3)", "k=0 does not occur for λ≠0 by part 2", and "numerically" or an example for the last bracket.
* **A13 [minor] l. 42: "every algebraic identity is checked by exact computer algebra"; "Numerical only: A.7, F.5".** Not every one: see the table above; and (F5) is tested at one rational point of one random metric. B.4 also contains numerical statements (Λ=0 on the branch, Γ(0)=0.25 and 0.40). *Fix:* "the field equations and the main identities are checked…"; add "remarks in B.4".
* **A14 [minor] lists of parts without a second reading differ:** l. 42 names the remark after Theorem D, README 49 and status.json 5, 22 do not.
* **A15 [minor] novelty.md rows.** l. 8: "Theorem E answers it negatively without exceptions" needs |λ|≤1. l. 11: "a horizon with throat BTZ×S² is not C^∞ for all but countably many parameters" is false in general (extremal BTZ×S² is analytic for all parameters); add "of a ring with (R3), or of a solution with a locally AdS5 end". l. 12: "this is unavoidable": Theorem E only excludes g∈C², F∈C¹. (review_E_1, issue 3, asked to remove this wording from E.1, where it was done; novelty.md still has it.)
* **A16 [minor] identifiers and hypotheses of quoted theorems.** No URL/arXiv/DOI: Müller zum Hagen (l. 865), Nomizu (l. 721; declared as not consulted), Arb/python-flint (B.4). l. 755: Chruściel's theorem also assumes the orthogonal integrability condition (ergoset8.tex l. 742–750); "under regularity conditions" is not enough.
* **A17 [typo] l. 398: "at least for |λ|<1"** → "for |λ|≤1 (Theorems B and B2)".
* **A18 [minor] two definitions of "asymptotically locally AdS5":** C^{1,1} plus curvature in A.0 (l. 60), ĝ∈C³ in C4, F.3 part 2 and the footnote in C.5. A.0 also asks for a *static* frame, which does not fit solutions with w≠0. The "if and only if" (l. 31, 249) needs one definition. The proposed end of E.7 repairs this for Corollary E2; for F.3 part 2 say "class C³" in the statement of Theorem F, part 2.
* **A19 [typo] E.7 uses ρ for the proper distance (l. 353) and for the conformal factor (l. 361).** Use ϱ for the latter, as in F.3.

**Task B**

* **B1 [minor] commands missing in "Reproduction":** the `-v` runs of `deform_spectrum.py`, and something for l. 550. *Fix:* add `-v` to line 15 of 99_reproduce.md; add a small script for the branch at |λ|=1 (mine may be used) or call the sentence a remark without code.
* **B2 [minor] l. 934–935: "For type I it reproduces the roots of (C3)".** The test finds 26 of 29 roots; 0.646348, 0.710010, 1.098249 are not resolved (closer than the scan step to another root). It also tests the routine `exponents`, while the table is made with `exponents_eig` (tested by `deform_typeII_check.py`). *Fix:* say both.
* **B3 [minor] l. 595: "residual 4·10⁻⁸"** holds for Γ(0)=0.30. For the two other backgrounds of the table in F.5 the script prints 4·10⁻⁶ (0.33) and 5·10⁻⁵ (0.35). *Fix:* give all three.
* **B4 [typo] table F.5:** 1.9390 → 1.9389, 3.0119 → 3.0118 (this run). 3.978: found at one resolution only (3.9695 at N=28, 3.9785 at N=32); mark it as less certain.
* **B5 [typo] l. 992: "Every check must report True / OK / PASS / PROVED".** `m1_known_solutions.py C1`, `D+`, `D-` also print a line with "False" for the wrong orientation sign of λ before PASS. *Fix:* say that this is expected.
* **B6 [typo] `thmF_noreflection.py` l. 2: "part F.6"** → F.5.
* **B7 [typo] run times:** "less than about 30 s" holds on a free machine only; under load I saw up to 55 s, and 50–75 s for `thmB_lambda1_proof.py 0.32`. README ("less than about a minute") is fine.

## What I did not check

The soundness of the ball-arithmetic proof of Theorem B2 and the proofs in part F (other referees), the originals of Nomizu's and Müller zum Hagen's theorems, and the literature beyond the downloaded files (no network used). One slip of my own: the first version of `my/lam1_branch.py` had a wrong factor and gave Λ≠0; the identity of B.4 exposed it. The wrong outputs are kept with "WRONG" in the file name.
