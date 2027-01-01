# Review J_1: Theorem J (near-horizon geometries close to BTZ×S²), Corollaries J4, J5, and Corollary F9, part 2

Start: Wed Dec 30 21:50:34 UTC 2026. End: Wed Dec 30 22:25:29 UTC 2026 (both from `date -u`).

**Versions read (md5):** `scratch/draft_J/J_local_rigidity.md` 3daf5243f708fd472da7337942f7d5bf; `scratch/draft_F9/F9_text.md` 03d71753c8a9b81c3460982bd2f1a83e; `scratch/n16/thmJ_local_rigidity.py` 8e877974e1bc0e7910ac5b3bf532720e; `scratch/n17/thmF_first_order.py` b92899e302a8abec01398e5d94bf17c1; `solution/solution.md` 4d331e99f97ca5e6f21c13caf2eb96ed. No existing file was changed. My scripts and outputs (`out_*.txt`): `scratch/referee_J/`. Line numbers refer to these versions.

## Verdict: correct after minor fixes

I found no gap and no error in Theorem J, Lemmas J1–J3, Corollaries J4, J5 and part 2 of Corollary F9. What must change is text around them: some sentences claim more than is proved, one hypothesis is missing, and (J8) is a known solution. The list |λ|∉{½,4,8,13,19,…} is right, and the exclusions are *necessary* (for the values (J−4)/2 shown for 3≤j≤40, i.e. |λ|=4, …, 818); the draft calls this unknown, see (a) 2.

## (a) Must fix

1. **J, opening paragraph (lines 3–5).** "nothing is lost" is more than is proved; the uniformity for |Λ|/𝓑²→0 needs the condition on λ; and J5 is about the strings (J12) with Λ=0, not about the candidate branches built from them. Proposal, from "Here we show" on:
   > Here we show that for near-horizon geometries close to BTZ×S² this is not a restriction: a near-horizon geometry with sections S¹×S² that is *close* to BTZ×S² is BTZ×S², except near a discrete set of values of 𝓑²/|Λ|. Unless |λ| is one of the numbers ½, 4, 8, 13, 19, …, the statement is uniform for |Λ|/𝓑²→0; this includes minimal gauged supergravity and λ=0. As a consequence, the extremal strings (Λ=0) from which the three remaining candidate branches of arXiv:2611.26287 are built are not limits, for Λ→0, of U(1)²-invariant solutions with Λ<0 and a C^∞ horizon S¹×S², if the convergence includes the first order at the horizon (Corollary J5).

2. **J, line 31, "Whether the values |λ|=4, 8, 13, … have to be excluded is not known."** Not an error, but settled by the following computation: they have to be excluded. Proposal:
   > For |λ|=(J−4)/2, j≥3, the statement is false near H=4/3, too (coefficients computed exactly for 3≤j≤40). Let σ=sign λ, l=ε², U−Π=εS₁x+O(ε²), Φ=(√3/2)εS₂P_j+O(ε²). At the order ε³ the solvability conditions are S₁(α_jS₂²−2)=0 (for U and for Π) and S₂(d_jS₁²−e_jS₂²−2(J−1))=0 (for Φ), with α_j=2(J−2)(J−6)/((2j+1)(4J−3)), d_j=2(J−2)(J−6)/(9(4J−3)) and a number e_j>0 (e_j=560/143, 3168/221, 143584/4199 for j=3, 4, 5). They have the nondegenerate solution S₂²=2/α_j, S₁²=(2(J−1)+2e_j/α_j)/d_j. The three components of g in J.4 are not independent: for all functions with Q''=−2+6lΓ
   >
   >     (Q𝒞)' = (2QU'+QΠ'−2Q')ρ_U + (QU'+2QΠ'−Q')ρ_Π + 8QΦ'ρ_Φ ,                 ρ_U:=(QU')'−𝓡_U, ρ_Π:=(QΠ')'−𝓡_Π, ρ_Φ:=(QΦ'/P)'−𝓡_Φ,
   >     𝒞 := Q(U'²+U'Π'+Π'²)−Q'(2U'+Π')+4QΦ'²/P+β̃²/(ΓP²)+4c̃²/(ΓP)+4Φ²/Γ+P/Γ+6lΓ−4 ,
   >
   > and Q𝒞=0 at both poles, so the integral of the right side is zero; near z_* the component for Π therefore vanishes if those for U and Φ do. By the implicit function theorem a curve of inhomogeneous near-horizon geometries with Λ=−ε²<0 tends to AdS3×S² for ε→0.

   Scripts: `branch_exact.py`, `branch_all_j.py` (exact coefficients), `constraint_test.py` (identity), `excl_lam3.py`. Confirmed on the full nonlinear equations: with my collocation code I followed this branch from l=5·10⁻⁴ to 8·10⁻⁹ for |λ|=4, 8, 13, 19. |s₁|/√l (s₁=εS₁) tends to 11.985, 10.3176, 9.8362, 9.6678; the formula gives 11.98491, 10.31764, 9.83624, 9.66776. For j=1, 2, i.e. |λ|=1, α_j=d_j=e_j=0, as it must be.

3. **J, lines 138–139.** (i) The first sentence needs the condition on λ. (ii) "uses only that N solves the field equations; so it holds for … every extremal ring" is too much: the theorem is about the class (D1), i.e. it uses the U(1)² symmetry. Proposal:
   > Let |λ|∉{½,4,8,13,19,…} be fixed. Part 1 and Corollary F9 together: if |Λ|γ₀ is small, … for |Λ|γ₀→0. Theorem J itself uses only the field equations and the form (D1), i.e. the U(1)² symmetry; so it holds for the near-horizon geometry of every U(1)²-invariant extremal ring whose horizon is regular enough to have one, whatever the asymptotics.

4. **J, line 141, "up to a boost along z".** For the purely magnetic null wave the paper has (dt+dz)² where (J12) with Q=0 has (dt−dz)²; no boost relates them. Write "up to a boost along z and, for the purely magnetic null wave (Q=0), the reflection z→−z".

5. **J, lines 89–91, 97, 162: attribution.**
   * (J8) is the near-horizon geometry of the extremal dipole ring. Add after line 91:
     > (With x→−x, (J8) is the near-horizon geometry of the extremal dipole ring of Emparan, hep-th/0402149, as given in arXiv:1104.2260, section 4.2, with λ_there=tanh3ε, q_there=tanhε. So for Λ=0 the statement of Theorem J is false. A footnote in the introduction of arXiv:2611.26287 points to this effect: finite-radius corrections can change the near-horizon geometry.)
   * Line 97: "from the classification of Kunduri and Lucietti, arXiv:1104.2260, section 5" → "from the general solution of Kunduri and Lucietti, arXiv:1104.2260, section 4.1" (section 5 is the summary).
   * Line 162: "who classify them for …" → "who determine the functional form of all near-horizon geometries of minimal ungauged supergravity with U(1)² symmetry" (they say that an explicit classification is not achieved).

6. **J, line 11, "Replacing v by a multiple".** Two lines earlier v was defined as the Killing field that vanishes at the poles. Write "Replacing the coordinate v of (D1) by C²v, which divides Γ, k and Φ by C², and x by an affine function of x …".

7. **F9, part 1 (line 3).** "If a solution satisfies (R1)" → "If a solution **with Λ<0** satisfies (R1)". For Λ=0 the statement is false (the strings (J12) with z compactified), and part 3 does speak about Λ=0.

8. **F9, "Small rings" (line 22), "By part 2 it is even enough that the first-order data converge".** After the preceding sentences this reads as if first-order convergence excluded every asymptotically flat limit; part 2 excludes only limits for which the mean of ψ is not zero. Proposal:
   > If only the first-order data converge, part 2 still gives a restriction: the mean of ψ is zero for the limit. The strings from which the candidates of arXiv:2611.26287 are built violate it (Corollary J5).

## (b) Optional

1. **𝖡_λ is sharp; "false in general" (line 30) can be strengthened.** At (J3) type II branches off, with (c) as its tangent. If at H₀, for one σ, only one of all the conditions (J1)–(J3) holds, and it is (J1) or (J2) with one j, a curve of inhomogeneous near-horizon geometries starts there: ker T has dimension 3, and by the identity in (a) 2 g=0 is *one* equation s·𝗁(a,l,s)=0. By the calculation (J10), ∂_l𝗁≠0 there, because d(Jθ₀−2)/db=2J, resp. d(ν−Jθ₀)/db=2−J−(J+2)/(4b)≠0. Numerically a branch starts in all 112 cases (H<3.62; λ=0, 0.3, 0.5, 0.8, 1, 1.5, 2.5; both σ) that I tested (`sharp_B.py`, `sharp_B_small.py`).
2. **F9, part 2, without elimination.** Only the ℓ=0 part matters, so take the metric e^{2D}dΩ² on the S², with D independent of θ, and p=𝓑a². With □ of the 3-metric the S² component of the Einstein equation reads □D+2|∇D|²=e^{−2D}+l−(4/3)p²e^{−4D}−(2/3)𝓔². Linearised at type I, D₁∝rⁿ: Hn(n+1)=H+4/3 (units 𝓑=1), so n=1 gives (3H−4)X₇=0. This also explains the exponent quoted after J5.
3. **Lemma J3.** State the differentials, so that the reader can check them. At (1,0,σ,0), λ=1: ring condition (i) gives 2β̂(1−3/ν), i.e. +β̂ for σ=1 (ν=6) and −β̂ for σ=−1 (ν=2); condition (ii) gives a multiple of q̂−3σĈ.
4. **Sentence after J5 (line 151).** Acceptable. Clearer: "… then, for |Λ|q²→0, their horizons are not C^∞ (U(1)² symmetry is assumed)". Only first-order data are used, so finitely many derivatives suffice in F9, part 2, and J5.
5. J.4: say that l may have either sign near 0 (otherwise 𝓩 has a boundary at z_*). J.6: say that x, too, depends continuously on τ. J4.2: closedness, one line (on S¹×S² the equations ∇h=0, ∇F=0, 𝓔=0 and the values of |h|², 𝓑² and the curvature pass to the limit).
6. Line 3: F1 and F8 also cover type II.
7. Docstring of `thmF_first_order.py`: "part 3" → "part 2".
8. J.7, literature: Chruściel, Szybka and Tod proved a local uniqueness theorem of this kind for vacuum near-horizon geometries near extremal Kerr (arXiv:1707.01118; from memory, please check).

## (c) What I checked, and how

By hand, line by line, all correct: the normal form; 𝓕 well defined and analytic, both ring conditions, "zero in 𝓩 ⟹ BTZ×S²", H, |Λ|γ, b, θ₀; Lemma J1; the index 6−5; Lemma J2 with all special cases (j=1, l=0; ν=0 gives no kernel vector); (J1)–(J3) and discreteness of 𝖡_λ; (J8)–(J11); J.5 (c converges by (D6), β by (D5)); J.6 (elliptic operator of index 0; C² on S² ⟹ C¹ in x); J4, J5; F9, part 2 (d(F²)=ψξ^♭, so ψ does not depend on the section).

| point | independent check | result |
|---|---|---|
| authors' scripts | rerun from copies | all OK, numbers in J.7 agree with the output |
| 3 | own linearisation (sympy); singular values of my own collocation (Chebyshev, Q an independent unknown, complex-step Jacobian) | 60 random points: kernel dimension 2. 154 exceptional points, including multiple coincidences: 2+multiplicity in all cases. l=0: 3; 4 for \|λ\|=1 (both σ), λσ=−½, 4, 8, 13. Values 2 and 2.3512… right |
| 4 | \|λ\|=1 solution: 12 random rational data exactly; 4 random points modulo 2⁶¹−1 as identities in y | series terminate at degrees 2, 2, 4; all three equations hold; first coefficients as printed |
| 5 | smallest singular values of D𝓕(z_l) divided by l; exact expansion to order ε³ for j=1,…,40 | 𝖶(0,0,0) injective; −6l and 2(J−1) reproduced |
| 5 | list of excluded \|λ\| | right, and necessary for ½ (type II, 𝓔²=(3/2)\|Λ\|) and for (J−4)/2, 3≤j≤40: (a) 2 |
| 7 | (J12) against the source of the paper; own check of the field equations | solutions with Λ=0, \|λ\|=1, one orientation (purely magnetic wave: both). S² radius q/2, F²=6/q², dF²/dr=−48Q/q⁴, −48/q³, (dr/ds)² as stated, horizon regular in r. The quotation is exact, the description is fair apart from (a) 1, 4, 5. Comparison with arXiv:2210.02473 is fair |
| 8 | own search, nothing held fixed (2400 starts each for λ=0, 1; 700 each for λ=0.3, 2.5) and with l and scale fixed (150–200 starts per H; λ=0, 0.3, ½, 1, 4) | consistent with Theorem J. λ=1: no other solution for H≤1.90; distance of the nearest one 9.5, 3.2, 1.10, 0.48 at H=2.1, 2.25, 2.33, 2.345, so it tends to 0 only at 2.3512. λ=0: none for H≤1.90. λ=½, 4: other solutions come closer and closer for H→4/3 (distance 0.010 at H=1.3335 for λ=½; for λ=4 down to 0.003 along the branch in (a) 2), as they must |
| 8 | 224 starts on the exact Λ=0 families, l=10⁻³, 10⁻² | 222 return to BTZ×S², 2 stall at a non-zero residual, no other solution |
| 9 | own elimination for n=1, ℓ=0 | one row is (3h²−4𝓑²)X₇=0; first-order part of F² is −4𝓑²X₇r/a² |
| F9 | the eight values of ε and the one for λ=0.99 | confirmed |

The numerical searches are not proofs; they only fail to find a counterexample.

## (d) Not checked

* The results used as input: D.1, D.2 (derivation of (D1)–(D6)), C.4, F1, F2, F4, F6, F8, Theorem G. Part 1 and part 3 of F9 were read for wording only (refereed in `review_F9_1.md`).
* e_j>0 and the closed forms of α_j, d_j for j>40 (they were read off from the exact values for j≤40); the exact smoothness needed in (b) 4.
* The authors' `order0` was rerun but not re-derived; my kernel test gives the same values of H.
* Novelty, beyond the papers in `papers/`.
