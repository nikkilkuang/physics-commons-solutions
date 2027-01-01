# Review F_3: part F after the rewrite (F.1-F.6, Proposition F2, Lemmas F3-F5, Theorem F, Corollary F1)

Time: started 2026-12-30 12:49 UTC, first version 13:22 UTC, this version 2026-12-30 13:31 UTC (all from `date -u`). Text reviewed: `solution/parts/F_global_rings.md`, md5 d872a63d… (unchanged during the review). Part C was used as given, as instructed; D.1 and E.5 were used only for notation and for the quadratic in Lemma F5.
My scripts and outputs are in `scratch/review_F3/` (`mylin.py` = my own exact linearisation; `num/` = outputs). The author's codes were run from a copy. No existing file was changed.

## Verdict

**Correct after minor fixes.** I found no gap in the proofs of Theorem F (both parts), Proposition F2, Lemmas F3, F4, F5 and Corollary F1 (I), (II).
One printed statement is stronger than what is proved: **Corollary F1 (III), type I, omits the exceptional condition (CS0)** (issue 1). The repair is one line, and the sentence "for all but countably many values" is not affected.
The other issues are wording, scope and provenance.

## Answers

### 1. (R1)-(R3); does part 1 need only (R1) and (R3)? Yes.

F.3 (i), (ii) use only (R1) (smoothness, C²>0). F.3 (iii), (iv) use Lemma F4 only at points of c_± where 𝒩_±>0. There span(ξ,∂₂) is a Lorentzian plane, so some K=αξ+β∂₂ is timelike at the point, and (R2) is not needed. Loopholes I tried:

* *Null orbits.* c_± is a geodesic, spacelike at its start, and stays in the totally geodesic Lorentzian 3-manifold 𝒜_±. ξ and ∂₂ stay in ċ^⊥∩T𝒜_±, of signature (−,+). If they are independent, they span it and det G<0. So c_± cannot meet a null or spacelike 2-dimensional orbit at finite length. (F11) is right.
* *Leaving the regular set.* 𝒜_± is closed, so c_± stays in it. Existence of c₋ up to the centre and of c₊ for all σ is part of (R3). Only the first zero σ₋ of 𝒩₋ is used, so an earlier zero of another combination of ξ and ∂₂ does no harm.
* *Defined only near ℋ?* No, (R3) is a statement about the whole geodesics. Towards ℋ one has σ→−∞ and v→−∞ along c_±; this is harmless because ρ̂ is defined for all v.
* *Regularity of the zero set.* It is the fixed point set of a circle group: a closed submanifold with spacelike normal planes, 3-dimensional near ℋ and hence on the whole component.
* *Other axes.* Excluded on c₊ by (R3); on c₋ they can only be its end. 𝒜₋=𝒜₊ contradicts (R3).
* *ξ not timelike.* Irrelevant; only the plane span(ξ,∂₂) matters.

Wording: issue 3.

### 2. F.3 (iv) and Lemma F4. Every step is right.

ρ̂_*ξ=ξ, and ρ̂_*∂₂=±∂₂+bξ on 𝒜₊, so G₊=Gram(ξ,∂̃₂)=G₋ near σ=−∞. Both are real-analytic in the affine parameter where 𝒩>0 (geodesic equation and Killing fields in the analytic charts). The identity theorem for functions of one variable is enough, and continuity at σ₋ gives the contradiction.
Lemma F4 is proved well enough. The Chern-Simons term is algebraic in ∂A and analytic in g (through √−g), so it does not touch the principal part. In harmonic coordinates and Lorenz gauge the system is block diagonal with symbol g^{ij}p_ip_j.
The compatibility argument (□+βK′K′, K′ analytic in the first chart) is correct. The version of Morrey's theorem quoted in arXiv:0704.2508 applies.

### 3. F.3 (i), parity by induction. Correct.

* The first-order data change exactly linearly under a change of section (it enters as εf after rescaling), so D^{(1)}→𝖦(f)−½𝖦(f)+½𝖦(f∘𝓡)=0 with the signs as printed.
* f∘𝓡 is again of the form f₀+cφ² because 𝓡_*∂₁=±∂₁. For c≠0 one needs φ²∘𝓡=−φ². The section is helical, but it is invariant under ∂₁ and ∂₂−½cξ, so (C6), (C7) and F2 apply on H̃.
* (C7) has the same right-hand side for X and 𝓡X once D^{(k)}=0 for k<n. The shift of A^{[0]} by a constant combination of dφ^i does not enter.
* For n≥2 the section, the Gaussian null coordinates and A_r=0 are fixed, so there is no gauge freedom.

### 4. F.2, changed places. Correct (re-derived by hand).

* *Step 0.* Bracket [e₀,e₁]=e₀, the values 𝗀₀₁=1, 𝗀₀₀=𝖥, 𝗀₀ₐ=h_a, 𝗀₁₁=𝗀₁ₐ=0, and the r-independence for N are right. C²>0: the identity used agrees with (D6), (D9) and (B3) in the respective frames, and its integral gives C²>0.
* *Step 3.* θ=θ_N+η: coercive for ε₁<1, right-hand side in L² for ε₁<ε. The odd/even extension to the doubled strip is legitimate.
  Σ: an invariant smooth tensor with Σ(ds,ds)=Σ(ds,dθ)=Σ(dθ,dθ)=0 has the normal form 2b∂_s⊙R+cE⊙R−eR⊗R near a pole (R rotation, E Euler field; b, c, e smooth). So Z is even smooth, and Z−Z_N inherits O(e^{ε₁s}).
  Equivariance turns Σ^{ij}∂_i∂_jW exactly into first-order terms; no term e^{ε₁s}∂²W is left. This matters in step 6.
* *Lemma F3.* The order b₀, η₀, R, Y₀, (M, c, m₁, δ), j₀ is consistent and nothing depends on j. The segment |η|≤η₀ lies in |n−n₀|<R. Jensen (radii 2R, 4R), the maximum principle, the Harnack factor 3, the total length <½ of the excluded projections, and the adjugate step are correct. So is the multiplicity ≤dim V, which needs equivariance.
* *Step 6.* The y-terms contribute C𝒳/τ. The term e^{ε₁s}(|W|+|∂W|) is absorbed by small r₂, using that the first line of (F8) has no loss. The order "r₂, then j" is right. y=0 follows from (F7) on a smaller set r<r₁.

### 5. Part 2 of Theorem F. Correct.

(i) 𝒮_n=0 if all lower orders vanish. (ii) A field with a ξ-component cannot vanish outside ℋ (recurrence of the flow), so M° is connected.
For the continuation of ψ: finite length bounds ln ρ, 𝒲≥const>0 on the compact curve bounds Q from below, the image stays in a compact set, and the exponential map continues ψ past t_*. The Gram matrices agree by analyticity, so |G_ij|≤max|γ_ij|. Path dependence of ψ is irrelevant.
(iii) Null and orthogonal implies dependent; the rank argument gives dκ=0; the footnote in C.5 works on an open subset of ℐ. All steps hold.

### 6. Corollary F1 and F.4

* *Invariance of the equations* (`jets_cov.py`, generic off-shell 2-jets): the map with F→−F and reversed orientation is a symmetry including the CS term. Of the sign choices, only 𝗌=+1 (orientation kept) and 𝗌=−1 (reversed) work.
* *Amplitudes.* The stated parities are right: with my own exact matrix the rows at x and −x are related exactly by (−1)^ℓ on all 14 amplitudes (𝓡₁), and by (−1)^ℓ on {X₀,X₁,X₂,X₄,X₅,X₇,X₈,X₁₃}, −(−1)^ℓ on {X₃,X₆,X₉,…,X₁₂} (𝓡₂).
* *Splitting.* `deform_spectrum.py btz gen gen -v` prints these two sectors with (P1)(P2)(P3) and q(hn)q(−h(n+1)). My matrix gives rank(M)=rank(S₁)+rank(S₂) at generic points. At exact rational zeros of (CS), (CS0) the extra kernel vector lies in the second sector, at zeros of (P1)-(P3) in the first.
* *Statement (I)* is a correct consequence: 𝓡₁ gives an odd ℓ in one of the two sectors, 𝓡₂ gives an odd ℓ in the first or an even ℓ (or ℓ=0) in the second. The printed sentence is ambiguous (issue 4).
* *Double coincidence.* Confirmed exactly, by factorisation over ℚ (`dcs_exact.py`, n,ℓ≤40): none in 4/3<H<4 for λ²=1 and λ²=1/4; exactly H=2 and H=3/2 for λ=0.
* *Statement (III)*: issue 1.

### 7. Lemma F5. Confirmed.

* All six runs print the degrees and leading coefficients of the table (8, 6, 6, 4 in w) and the factors −48, −48/μ² for ℓ=0.
* *Pivots.* I logged every one (`pivots_run.py`, `num/log_pivots_run_*.txt`). Only n, n+1, n+2, L, μ, 𝓔, 1±μ, w+2μ² occur; the denominators are constants times 1−μ². None vanishes in the stated range.
* *Independent check* (`mylin.py`, `chi_check.py`): full nonlinear equations in dual-number arithmetic, explicit P_ℓ, 14-column matrix at rational points.
  In 64 cases (nine values of μ, n≤7, ℓ≤9, including ℓ=0 and 1; `num/chi_*.txt`) the rank at random rational 𝓔 is 14, 12, 6 for n≥2 and one less for n=1 (ℓ≥2, ℓ=1, ℓ=0).
  The gcd of two maximal minors, each formed from random combinations of the rows, equals the author's χ as a polynomial in 𝓔, up to a constant and (for n=1) one factor 𝓔. This proves the statement of the Lemma in these cases (χ≠0 implies no further kernel). It also indicates that χ is sharp: a proper divisor would be possible only if the random combinations had produced the same accidental common factor in every case.
* "χ not identically zero in w for fixed (n,ℓ,μ)" follows, since no leading coefficient vanishes for 0<μ²<1.
* *ℓ=0:* the quadratic at n=1 equals 16μ²l>0 and 2h₀>Σ/2, so it is positive for all n≥1. The gauge and tilt vectors of the text solve my equations.
* `deform_typeII_check.py ±1`: agreement to 6·10⁻¹², as claimed.

### 8. F.5, F.6 and the claims in F.1

* *Table.* All 35 entries reproduced, and confirmed to about 10⁻⁴ at higher resolution. The routine behind the table finds all 151 exactly known exponents of two type I backgrounds in 0.4<n<5.6 and, apart from the gauge mode at n=1, no other value. The row Γ(0)=0.33 is also confirmed with the earlier referee's independent discretisation.
* *Close case.* For Γ(0)=0.35 the exponent next to 5 is 4.99856, stable when the background and the mode resolution are raised. So n=5 is really missed.
* The n=1 statements, the formula for S₁[𝖦(f)] (by hand), the reduced equations, the bifurcation condition and the example without reflection symmetry (three resolutions) are right. Numerical statements are labelled as numerical.
* *Claims that go beyond the proof:* issues 1 and 2. Scope of F.6: issue 5.

## Issues

1. **Gap in a printed statement (not in the method). F.1, Corollary F1 (III), "then (C3) holds (type I)", and its proof in F.4.**
   (C3) is the line (P1), (P2), (P3), (CS) of C.2; (CS0) is listed there separately. At a (CS0) value 𝒦_n(N) contains an ℓ=0 mode in {X₁₀,X₁₁}. It is not a gauge mode, because for 𝓔=0 gauge modes have X₁₀=X₁₁=0. So the hypothesis of part 2 fails and nothing is proved.
   *Exact examples:* λ²=147/400, h=−2μ=7/5, and λ²=48/25, h=μ=8/5. For n=1, ℓ=0 my exact matrix has a 2-dimensional kernel (tilt mode, and X₁₁ alone for h=−2μ, resp. X₁₀=(12/5)X₁₁ for h=μ=8/5); for neighbouring h it is 1-dimensional. No condition of (C3) holds for n,ℓ≤200. Along h=−2μ (1/4<λ²<3/4) and along h=μ (1<λ²<3) no condition of (C3) is an identity in H, so the same is true for all but countably many λ in these ranges (`num/cs0_final.txt`).
   For h=μ the printed claim would, for solutions with (R2), settle the question that E.1 leaves open ("We do not know whether any of them is asymptotically locally AdS5").
   *Fix:* "then h∈𝓗_λ, i.e. (C3) or (CS0) holds". The countability statement is unchanged.
   *Optional, keeps (III) as printed for |λ|≤1:* there (CS0) is possible only for n=1, h=−2μ𝓑. If (C3) fails, the kernels contain only gauge modes and the first-order part of (E6), so by F2 the solution is locally a tilt of (E6) or of N. There F²=2𝓑², so R=5Λ+(2/3)𝓑² everywhere by Lemma F4, and there is no AdS5 end.

2. **Minor (overstatement). F.1, last sentence of the corollary: "in particular it does not occur in a ring in global AdS5".**
   Proved only for U(1)²-symmetric rings with a C^∞ horizon and (R3), which is an assumption for AdS. F.6 (e) itself says that rings with this throat that are not C^∞ are not excluded.
   *Fix:* "in particular not in a ring in global AdS5 that satisfies (R1) and (R3)". Add (R3) also to the sentence "In a family of extremal rings … a C^∞ horizon is possible only for countably many values".

3. **Minor (wording). F.1, (R3).**
   (a) Define c_± as the *geodesic* that starts orthogonally to the orbit. "The curve orthogonal to the orbits" has no meaning where an orbit is null or lower-dimensional, and F.3 (iii) uses only the geodesic.
   (b) "(R3) follows if the orbits are timelike": that infinity is at infinite distance is an additional, harmless property of the asymptotics, not a consequence of timelike orbits.
   (c) The theorem quoted from arXiv:0812.3424 also assumes the orthogonal integrability condition; add this to "under regularity conditions".

4. **Minor (ambiguous). F.1, Corollary F1 (I).** The final "or (CS0)" can be read as a third alternative. *Fix:* "(CS) with an odd ℓ **and** [(CS) with an even ℓ′≥2 **or** (CS0)], at the same h".

5. **Minor (scope). F.6.**
   (a) First bullet: the proof also needs that the other axis is infinite, or at least extends beyond σ₋.
   (b) Item (d): if c₊ runs into another degenerate horizon and c₋ ends at a centre, (R3) holds as written, so this case *is* covered. Only "c₋ runs into a degenerate horizon" is not.
   (c) If both axes are finite, the proof still gives σ₋=σ₊ and equal Gram matrices; this could be said.

6. **Minor (provenance, last digits). F.5.** "A referee recomputed the table": review F_2 covers six of the seven rows; Γ(0)=0.33 was added later. It is now confirmed here (0.9503, 1.9677, 3.0631, 3.9795, 5.0567), so cite both reviews. 4.9985 should be 4.9986 (4.99856) and 1.9890 should be 1.9889 (1.98892).

7. **Typo-level. F.4, "(only 𝓡₁ is available)" for type II, λ=0.** For h=0, λ=0 the map (x,φ,z)→(−x,−φ,−z) with 𝗌=+1 is also a reflection. It gives no new condition, because the polynomial D1·D2 of the z-odd sector divides that of the other one. Write "(𝓡₁ is enough)".

8. **Typo.** Docstring of `thmF_noreflection.py`: "part F.6" should be F.5.

## What was checked how

* *By computation (exact):* all runs of `deform_lin.py`, `deform_spectrum.py` (12 cases), `deform_typeII.py` (6 cases, pivots logged); my own linearisation for type II (64 cases), type I (sectors, parities, zeros of (CS), (CS0)) and type II with λ=0; the double coincidences; the (CS0) examples of issue 1.
* *By computation (floating point):* zeros of (P1)-(P3) with my matrix (smallest singular value of the first sector ≤4·10⁻¹⁶; the second sector stays non-singular, its smallest value 1·10⁻⁴ is explained by a zero of (CS) at H=3.0005 next to the zero H=3 of (P1)); covariance under the reflections; `deform_typeII_check.py`; all F.5 commands; higher-resolution refinement of the table; completeness test of the eigenvalue routine; `thmF_riccati.py` (exact) and `thmF_double_cs.py`.
* *By hand:* F.2 (all steps), Lemmas F3, F4, F.3 (both parts), the logic of F.4, S₁[𝖦(f)], the identity behind C²>0, countability, F.6 (e).
* *Only read or taken as given:* part C, D.1, E.5; Morrey's theorem as quoted in arXiv:0704.2508; the theorem in arXiv:0812.3424 (statement and quotation compared with the local TeX source, proof not checked). I made no new numerical test of Lemma F3 or of the isothermal coordinates (review F_1 has such tests).
* *Not checked:* exponents n>5 of the inhomogeneous horizons; whether (R2), (R3) hold for AdS asymptotics (assumed in the text); the tests with known Λ=0 rings in review F_2 (only read); novelty.
