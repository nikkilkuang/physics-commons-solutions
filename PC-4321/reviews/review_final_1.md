# Review final_1: the passages rewritten in the last round

Start: Wed Dec 30 13:45:48 UTC 2026. End of the review and first version of this report: Wed Dec 30 14:13:12 UTC 2026. Corrected: Wed Dec 30 14:26:35 UTC 2026 (all from `date -u`).

**Read:** `solution/solution.md`, md5 `625b6553a835431fe1305defddb57059`; README.md `90a605a9…`; status.json `42fa3b05…` (dated 13:40:07Z); novelty.md `eacaaba8…`. The verdict, the answers and all line numbers refer to these versions (copies in `frozen/`).

**Not covered:** the version of solution.md installed at 14:19:58 (md5 `172cc186…`) with its new passages (Theorem F part 1 (a), F.6 with Lemmas F6, F7 and Corollary F8), and `code/thmF_orthogonal.py`. What became of my issues in that version is listed after the issues.

My scripts are in `scratch/review_final/` (outputs in `out/`; `run_all.sh` reruns those of the first version, `ghost_stats.py`, `table_sv.py` and `shallow.py` were started separately; `frozen/` is the version I read). I changed no existing file. Line numbers are those of solution.md unless a file is named.

## Corrections to the first version (14:13:12)

1. The header said that status.json was unchanged at the end. That was wrong. It had been replaced at 14:10:37, and issue 4 was already settled; I had last compared the checksums at 14:10:04.
2. An observation on the routine `exponents_eig` said that its spurious values lie within 0.0015 of a true exponent and are gone at N=42. Both were wrong, and the output of my own last run already contradicted them. I measured it again; the right statement is issue 10. The table in F.5 is not affected (see point 4).
3. The summary under "Verdict" described issues 3 and 5 wrongly. Issue 8 now states its conditions. The radii tried in the test of step 6 (point 2) are now given exactly.

The verdict is the same as before.

## Verdict: correct after minor fixes

I found no wrong step and no gap in the proofs of the rewritten passages. What needs fixing:

* one printed statement, Corollary F1 (III), is proved only under a hypothesis that it does not repeat (issue 1; the hypothesis can be removed in three lines);
* in the summary documents, two sentences say too little about |λ|>1 (issue 2), one quotes Corollary E2 for a larger range of λ than printed (issue 3), and two were out of date (issue 4, settled meanwhile);
* the rest is wording. Issue 5 concerns two headlines in which the word "locally" comes later than it should; everywhere else the distinction between locally and globally AdS5 is kept.

None of this touches Theorems A–F.

## 1. E.7, Corollary E2, definition in A.0: correct

* **Step 1.** Right. In −f dt²+dr²/f with f>0 there is a timelike curve through q from {r=r_i} to {r=r_j} for either time orientation. The whole orbits lie in M because M is 𝒢-invariant. So q∈I⁺(ℐ)∩I⁻(ℐ), if I^± are taken in the spacetime that contains the horizon (issue 6).
* **Step 2.** Right, by the slice theorem. If the normal space is one-dimensional, the isotropy group acts on it by +1 (interior point of J) or also by −1 (boundary point). If it has dimension ≥2, the quotient is [0,∞) (boundary point). J is not compact because limits in the Hausdorff space (M∪ℐ)/𝒢 are unique. J is connected because M is; this is not said, but it follows (issue 6).
* **Step 3.** Right. All future-directed timelike vectors at a point of a null hyperplane lie on one side of it, so no isotropy element can exchange the sides. Orbits are closed and connected, so M∖𝒩 has exactly two components, and one of them contains the collar of ℐ. The two curves stay in M and cross 𝒩 in opposite directions, but dν(X) has one sign on all of 𝒩.
* **Step 4.** Right. The isotropy type is constant along J°, so it is SO(2) as near the horizon. This gives the metric form without cross terms and F_vz=0. For a general G_AB(y) I solved the named components by computer algebra: they are affine in (G'',D'',𝒜''), the coefficient matrix is always invertible, and the solved second derivatives have only powers of det G and e^D in the denominators. So g_zz=0 does no harm.
  The one exceptional orbit is closed in M∪ℐ, so it stays away from every point of ℐ, and step 5 only needs a sequence of points that converges to ℐ.
* **Step 5.** Right, and it uses only A.0. For D=const the row and the column of R^{ab}_{cd} that belong to θφ have the single entry 1/a² (checked). Eigenvalues of a convergent sequence of matrices converge, and they do not depend on the frame.
* **Theorem A satisfies the assumptions for λ=0.** Yes. ℐ=R×S¹×S² is connected; a time translation times a compact group acts properly; M={r>0}=I⁺(ℐ)∩I⁻(ℐ) by A.6. I integrated five cases (a, L) with my own code: relative violation of (con) ≤3.4·10⁻¹², and max|L²K+1| over the seven sectional curvatures of A.5 (vi) falls to between 10⁻¹¹ and 8·10⁻⁸ at r=10⁵.

## 2. B.4: correct

* **K', (B5), (B6).** Re-derived with computer algebra from (B1)–(B4) as I typed them from the text. K' is right for every μ. K(±1)=0 because Q=𝑎=𝑏=0 and Φ=Φ* there, and the two Q' terms cancel. (B5) is the integral of (𝑎−(4/3)(Φ−Φ*)𝑚)'. The signs in (B6) are right.
  Numerical test with my own integrator, started from the table: both sides of (B5) and of (B6) agree to about 10⁻⁸ for all four members; (B6) is −0.1953130, −0.2312998, −0.2553435, −0.2760138.
* **Extra test of the μ-term.** On the branch of Theorem B, the integral of K' at order ε³ gives φ₃(1)=4/9−μ²/3. That is the value of B.3, which was obtained there from other equations.
* **Leading orders.** I₅/ε→4/3, J/ε→4/3, bracket =32/3+O(ε²)>0. So Φ*=0, hence Λ=0 for small ε, and by analyticity on the branch.
* **Step 5.** The remark is right: G does not depend on N, only the enclosures do. Both Cauchy bounds are right.
* **Step 6 and the code.**
  * `eqs` evaluates the function object `rhs()` of the proof (globals `acb`, `MU2`, `L` replaced by symbols). With one coefficient changed it prints False (two mutations tried). It retypes σ, τ, 𝑚 instead of taking them from `step()`. I closed this link: the program's values at the end of the centre piece (Γ(0)=0.30) agree with my own 40-digit integration to 4·10⁻³⁷.
  * `rig=2` puts complex balls on p, g and μ². They contain the exact 4/3 and the exact decimal g (tested with exact rational end points) and cover the discs of radius 10⁻¹². The check is not vacuous: of the radii I tried it passes for 10⁻¹² and 10⁻⁹ and fails (ValueError) for 10⁻⁶, 10⁻⁴, 10⁻³ and 10⁻².
  * `MU2` is set at the start of every job. In one worker, the results after a `rig=2` job are bit-identical to those of a fresh process. Balls sent between processes always enclose the original (20000 tests).
  * All four members: PROVED, with the N, 𝒴, κ, ‖A‖, M and the digits of the tables (pool reduced to 6 processes).

## 3. Remark after Theorem D: correct

From my own 5D computation in the frame ∂₁=k: (Γp(a₂'−ωa₁'))'=2μΦΦ' modulo Maxwell and (Γp²ω')'=−4(c+μΦ²)Φ' modulo Einstein, with the relative signs of the text. γ₁₁ and γ₁₂ are smooth functions of s² (s: distance to the pole) and γ₁₁~s², so ω is smooth and both left sides vanish at the poles. The algebra at the poles is right, and k=0 is excluded by part 2.
The last bracket is right: for λ=0 the conditions are c=0 and β=0 and contain no Φ.

## 4. Part F

* **(R3).** Well defined: the orbit in 𝒜_± near ℋ is a timelike surface, so the orthogonal geodesic is unique. The sentence "(R3) follows if …" is right.
* **Theorem F, part 2.** C³ is what the proof needs: the transport system for (ξ,∇ξ,φ,∇φ) contains one derivative of the Schouten tensor of ĝ. The rank argument is right.
* **Corollary F1 (I)** is exactly what is proved. I tested both parities numerically by splitting the full 5D linearisation by 𝓡₁ and by 𝓡₂, for λ=1, 1/2, 0, 1.3. Every exponent predicted in 0.45<n<3.05 is found in the predicted class, none is missing, and the (CS0) mode is 𝓡₂-odd and 𝓡₁-even.
* **Corollary F1 (III)** is what is proved, except for the class C³ (issue 1). Adding (CS0) is right.
* **The sentences after the corollary** are right. Double coincidences, by exact factorisation over ℚ for n,ℓ≤40: none for λ²=1 and λ²=1/4, exactly H=3/2 and H=2 for λ=0. Density with odd ℓ: by hand.
* **F.3 (iii), (iv)** are right. 𝒜_± is Lorentzian because the normal planes of a fixed-point set of a circle are definite. So (F11) holds, and (R2) is not needed.
* **F.4, proof of (III)**: right as a proof of non-gauge modes; see issue 1 for the last step.
* **F.5.** All 35 table entries are reproduced to within one or two units of the last digit. Also reproduced: 26 of 29 roots, the residuals, the ratio 0.02, the n=1 statements and the example without reflection. The formula for S₁[𝖦(f)] is right (by hand).
  Because the eigenvalue routine can return spurious values (issue 10), I also tested all 35 entries without it: next to each entry the smallest singular value of the full pencil has a local minimum, at the same place (to 10⁻⁵) at both resolutions and within one unit of the last printed digit. For 3.978 and 4.066 it lies at 3.97828 and 4.06598 for N=24, 28, 32 and 36. So 3.978, which the text marks as found at one resolution only, is a true exponent.
* **F.6.** The scope statements are right:
  * two finite axes: G₊=G₋ up to the first zero, so the zeros coincide;
  * c₊ into another degenerate horizon: infinite length, no zero of 𝒩₊, so (R3) holds;
  * central non-extremal black hole: 𝒩₋→0 at finite distance;
  * (P2) with ℓ=2: 0<n<1 exactly for 4/3<H<12/5.

## 5. Summary documents

Section 0, novelty.md and status.json keep the distinction: Theorem A is always called locally AdS5, and rings in global AdS5 are always called not settled in general. (R2), (R3) and "g∈C², F∈C¹" stand where the results are quoted. The quotations from 1808.02727, 1308.6461 and 0812.3424 agree with the TeX files. What is said about the nine reports is true. Exceptions: issues 2–5 and 7.

## Issues

No issue is fatal, and none is a gap in a proof of the main theorems.

1. **Minor (hypothesis not printed; removable). Corollary F1 (III), l. 798, and its proof, l. 953.** (III) speaks of an "asymptotically locally AdS5 end", which A.0 defines with C^{1,1}. The proof applies Theorem F, part 2, which assumes ϱ²g∈C³.
   *Fix A:* add "(ϱ²g of class C³, as in Theorem F, part 2)".
   *Fix B (better, makes (III) true as printed):* replace the last step by: "By step (i) of the proof of part 2 a neighbourhood of ℋ is locally isometric to N, which is locally a product g₃⊕a²dΩ². So 1/a² is an eigenvalue of the curvature operator R^{ab}_{cd} there. By (R2) and Lemma F4 M∖ℋ is analytic and connected, so det(R−a^{−2}·1)=0 on all of M∖ℋ. At an end as in A.0 all eigenvalues tend to −1/L², a contradiction."
   (Checked: for (C1) det(t−R)=t⁶(t+h²/4)²(t−1/a²)(t+h²/4−F₀).)

2. **Minor (wrong as worded, says too little). README.md l. 48: "Nothing is proved about locally AdS5 solutions for |λ|>1"; status.json l. 25: "not covered: … |lambda|>1".** Corollary F1 (III) and Corollary C2 hold for type I and *any* λ, and F1 (I) covers global rings for every λ, as the headline of status.json itself says.
   *Fix:* README: "For |λ|>1 Theorem E does not apply; locally AdS5 solutions are excluded only for BTZ×S² horizons with non-exceptional parameters, assuming (R2) (Corollary F1 (III))." status.json: "Theorem E and Corollary E2 do not apply for |lambda|>1".

3. **Minor (range of the quoted statement). novelty.md l. 9: "for |λ|≤1 and SO(3)×U(1) symmetry Corollary E2 answers it negatively".** Corollary E2 is stated for 0<|λ|≤1. The claim is true for λ=0 too, because a type I horizon with λ=0 has D≡ln a (E.6, y=0, case 1) and steps 1–5 of E.7 then apply, but this is not written anywhere.
   *Fix:* "for 0<|λ|≤1", or add to the complement in E.1: "So for λ=0 Corollary E2 holds for type I horizons".

4. **Minor (out of date; settled before the end of this review). status.json of 13:40:07Z, l. 5 and l. 22.** They said that the last fixes "are being worked in now" and that Corollary F1 (III) "must be weakened". Both sentences are gone since the version of 14:10:37Z.

5. **Wording. README.md l. 3: "a proved counterexample to the conjecture as stated"; status.json l. 4: "The conjecture as stated fails".** Whether the conjecture as stated includes locally AdS5 is a matter of reading; the footnote quoted in section 0 is about the vacuum theorem. In README the word "locally" comes only later. *Fix:* "a proved counterexample for λ=0 with locally AdS5 asymptotics"; "The conjecture fails if locally AdS5 asymptotics are admitted: …".

6. **Wording. E.7, standing assumptions, l. 356–358.** Say that (a) I^± are taken in a time-oriented spacetime that contains M, the horizon and ℐ (step 1 would be circular if they were taken in M∪ℐ); (b) the regularity assumption of (𝓢) is made on the side of the horizon on which M lies (needed after (v,r)→(−v,−r)); (c) M is connected, because every point of M is joined to ℐ inside M and ℐ has a connected collar (used in step 2).

7. **Wording. Section 0, "Status of the claims", l. 43.** Only Theorem B2 is called computer-assisted, and computer algebra is said to "check" identities. But the kernels in C.4, step 3, and in Lemma F5 are *proved* by exact elimination in a program. *Fix:* add "Theorem C, Lemma F5 and Corollaries C2, C4, F1 use an exact symbolic elimination done by computer".

8. **Optional (a stronger result, not an error). F.6 (d), l. 992, "or in which c₋ runs into another degenerate horizon".** In a space with the conformal boundary of global AdS5 the proof of Theorem F, part 1, covers this case too, under the same hypothesis on the modes of N. If ξ, ∂₂ become dependent at a finite point of c₋, step (iv) applies as it stands. Otherwise both axes are infinite and G₊=G₋ for all σ; but 𝒩₋→0 where c₋ approaches the other horizon, and 𝒩₊→∞ where c₊ reaches ℐ, because ξ, ∂₂ span a timelike plane there.

9. **Typo level. thmB_lambda1_proof.py l. 126, "exact transport of balls".** The radius can grow by a relative 2·10⁻⁹. Write "enclosing transport". This is harmless for the proof.

10. **Wording (transparency; new in the corrected version). F.5, l. 960: "a second reader found with it all 151 exactly known exponents of two backgrounds of type I and no spurious one".** The quotation is right, but that test was made at one resolution only (N=32, `scratch/review_F3/num/eig_*.txt`). At other resolutions, on one of the same two backgrounds as well, and on other backgrounds the routine `exponents_eig` does return spurious values. I ran it on four type I backgrounds with exactly known exponents ((λ, l/𝓑²) = (1, 0.7), (1/2, 0.35), (0, 0.9), (1.3, 1)), all parity classes, seven resolutions N=28,…,44 (`ghost_stats.py`). Of 2841 returned values 27 (1 %) are spurious; no exact exponent is missed. The spurious values occur at every N, lie up to 0.006 from a true exponent (0.01 in an earlier run), and depend on the number of BLAS threads. The rule "found at both resolutions" (tolerance 10⁻³) does not remove all of them: 10 of the 27 are closer than that to a true exponent. The smallest singular value does separate them: smin(n)/smin(n+10⁻³) is ≥0.025 at the spurious values and ≤2·10⁻⁸ at the exact ones.
    The conclusion of F.5 is not affected: no exponent was missed, the integers are tested directly, and all 35 entries pass the independent test of point 4.
    *Fix:* add "(at N=32; at other resolutions and on other backgrounds of type I about 1 % of the returned values are spurious, next to a true exponent, and none is missed. The entries of the table were confirmed with the smallest singular value.)"

**State of the issues in the version of 14:19:58** (`172cc186…`; README, status.json and novelty.md as of 14:21). Issues 1–9 are dealt with as proposed, issue 1 by fix B, issue 8 in the new F.7 (d). I compared these edits with my proposals and re-read the argument of fix B against F.1, Lemma F4 and A.0: they are right. Issue 10 is open. I did not check anything else in that version.

## What was checked how

* **By exact computation (own scripts):** K', (B5), φ₃(1), leading orders; first integrals of part D from the 5D equations; second derivatives and eigenvector in E.7; curvature operator of (C1); double coincidences over ℚ; containment of the balls. Author's code, rerun from a copy: `eqs`, four elimination cases for type I with `-v`, `thmB_perturbation.py`, `thmF_double_cs.py`, `thmE_series.py I-s`. solution.md is exactly the output of build.py.
* **By ball arithmetic (author's program):** the certificates of all four members.
* **By floating point:** (B5), (B6) and Γ(1), Φ(1) on the four members; the program's equations against mine (40 digits); Theorem A for five parameter pairs; the parities under 𝓡₁, 𝓡₂; all F.5 commands; after 14:13 the statistics of spurious values and the test of the F.5 table with the smallest singular value (`ghost_stats.py`, `table_sv.py`, `shallow.py`); `deform_typeII_check.py`; `thmB_lambda1_numerics.py`.
* **By hand:** all steps of E.7; (B6) from K'; Cauchy bounds; the pole conditions in part D; F.3 (iii), (iv) and part 2; the logic of F.4; S₁[𝖦(f)]; the reduced equations and the bifurcation condition in F.5; density; F.6. I also read E.3–E.6, on which E.7 rests, and found nothing wrong.
* **Not checked:** Proposition F2 and Lemmas F3–F5 beyond what is needed to follow the text; type II eliminations; parts A–D outside the listed passages; the type I elimination with my own symbolic code (only numerically); exponents n>5; whether (R2), (R3) hold for AdS asymptotics; literature beyond the local files.
