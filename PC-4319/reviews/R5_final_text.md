# R5: independent referee report on `solution_v5.md`

- **Read and checked:** 30 December 2026, 10:57 UTC to 12:37 UTC (times from `date -u`).
- **File:** `reviews/solution_v5.md`, 605 lines, sha256 `ea938e758869b0547b58fb434b6d333e8bf4879d77d058d2d9b9d48f3e3dcf3f` (hash taken at the start and again at the end; unchanged).
- **Independence:** I read only this file. I did not open any other review, log, plan, README or the code directory. All computations below are my own (`reviews/scratch_R5/`).

## Verdict

**Yes. In my judgement Theorem 1.2 and Corollary 1.3 are proved as stated, up to standard textbook facts.** I found no fatal and no major gap. I found four minor omissions (each repaired by a sentence or two) and three wording points. The list of textbook facts in Section 12 is slightly incomplete (finding 2), so "given the textbook facts 1–5" is not literally correct.

This is one reader's judgement. The weakest support is for the items under "What I did not check", above all the textbook theorems (taken as stated) and the multi-hole estimate (checked by hand; tested numerically only for one hole).

## Findings

**FATAL:** none. **MAJOR:** none.

1. **MINOR – Lemma 3.4, line 119: self-adjointness is used for non-static tensors, but was proved only for static ones.**
   Quote: "∫⟨φ,𝒫v⟩=0 for every smooth tensor v with compact support in a chart, where v is static in the interior charts and *arbitrary in the horizon charts* … So φ is a weak solution of 𝒫φ=0 in every chart".
   From ∫⟨φ,𝒫v⟩=0 for arbitrary v one gets 𝒫\*φ=0 with the 4-dimensional adjoint 𝒫\*. To replace 𝒫\* by 𝒫 one needs formal self-adjointness on non-static tensors in the horizon chart. Lemma 3.3 is stated for "regular" tensors, and 2.1 says "All tensors below are static".
   *Repair (either one):* (a) add that the proof of Lemma 3.3 applies word for word to C² tensors with compact support in an open subset of S⁴ or X_S, integrating over the chart; or (b) 𝒫\* is elliptic, so φ is smooth; then Lemma 3.3 for static tensors gives ∫⟨𝒫φ,u⟩=0 for all smooth u∈H²_G, hence 𝒫φ=0.
   I tested the identity numerically for non-static k₁,k₂ on a non-Einstein background: residual 3·10⁻¹⁸. The conclusion of the lemma is correct.

2. **MINOR – Section 12 (list of facts) with lines 5 and 501: the list is not complete.**
   Quotes: "self-contained up to the textbook facts that are listed in Section 12"; "proved here, given the textbook facts 1–5".
   Used, but not listed: (a) a tempered distribution supported at one point is a finite sum of derivatives of δ, so its inverse Fourier transform is a polynomial (Proposition 4.2, Lemma 4.5); (b) a homeomorphism of a manifold with boundary preserves the interior (invariance of domain), and the isometry group of a compact metric space is compact (Section 10, *Finiteness*); (c) smooth and continuous dependence for linear ODEs (Lemma 10.1, (10.4)). All are standard. *Repair:* add them to the list.

3. **MINOR – (10.3), line 403: the reason given covers only part of the ball.**
   Quote: "inside the ϱ-ball about p_a the metric ĥ_j is at most C|dy|², because 1+μH_a≤2".
   This bounds g_in, that is the region ρ_a≤r₁. In the rest of the ϱ-ball the metric is g_out or an interpolation. *Repair:* add "and ψ≤2, Φ≥1 for ρ_a≥r₁, and |u|→0". The claim is true.

4. **MINOR – 2.4 and Section 6, Step 1, lines 83 and 289: Hölder seminorm.**
   (a) It is not said how [∇ʲu]_{α;B(x)} compares tensors at different points (parallel transport, or components in the chart). (b) The interior estimate on B(x)⊂2B(x) needs [𝓛u]_α on 2B(x), while ‖𝓛u‖_{0,α;ν−2} controls it only on the balls B(x′). *Repair:* one sentence: for points of 2B(x) at distance ≥c·w use the sup bound, for closer points a ball B(x′).

5. **TYPO/wording – Section 9, line 373.** "(Cf. [McC, …], with Brouwer's fixed point theorem in place of the intermediate value theorem.)" reads as if Brouwer's theorem were used *here*; the table in Section 12 says the opposite. Write "where Brouwer's theorem is used instead".

6. **TYPO/wording – Lemma 5.1(c), line 247.** "where D≤C(|x|+w) if χ_a≠0" has no reason. Add: then |x|≥R−2r₁≥D/2−βD/2≥3D/8.

7. **TYPO/wording – Section 12, fact 1, line 456.** "depending only on bounds for the coefficients" should say in which norm (C^{0,α} for the Schauder estimate; for the L² estimate a modulus of continuity of the leading coefficients). In the text all C^j bounds are available, so nothing is affected.

*Remark, not an error (Section 11, line 448).* The text calls its control run without λ inconclusive. In my one-hole model (below) it is conclusive: with increasing resolution the smallest singular value without λ drops to about 3·10⁻⁵ at m=10⁻³ (converged) and to at most 4·10⁻⁹ at m=10⁻⁵ (still falling), only in the sector ℓ=1 even. With λ and the orthogonality condition it is 0.73 for ν=−½ (0.70 for ν=−1/10) for all m tested. The text's explanation (insufficient resolution) agrees with what I see.

## Table

"Hand" means that I redid the argument or computation myself. "Code" means my own scripts.

| Statement | Followed completely? | Correct? | How checked |
|---|---|---|---|
| Section 1, (1.1), scaling, σ, (A1), (A2), Lemma 1.1 | yes | yes | hand |
| 2.1, 2.2, 2.3, (2.1), (2.2) | yes | yes | hand |
| 2.4 norms | yes, see finding 4 | yes | hand |
| (3.1), (3.2), DRic, DR | yes | yes | hand; code (finite differences of the nonlinear operators, s9, s16) |
| Lemma 3.1 and the eigenvalues | yes | yes | hand |
| Lemma 3.2 | yes | yes | hand |
| Lemma 3.3 | yes | yes | hand; code (periodic metric, residual 4·10⁻¹⁷, s9) |
| Lemma 3.4 | yes, after finding 1 | yes | hand |
| Lemma 4.1, Proposition 4.2 | yes | yes | hand; code: no indicial root in (−1,0) for ℓ≤3 (s8) |
| Proposition 4.3, (4.1), div k=0, Bochner step | yes | yes | hand; code: (4.1) at a random point, and the kernel of 𝓛₀ computed directly for ℓ≤3 is zero (s11) |
| (4.2), Lemma 4.4 | yes | yes | hand; code (s12) |
| Lemma 4.5 | yes | yes | hand; code: fundamental solution including the δ-normalisation (s12); kernel for ℓ≤3 is only dφ_v (s15) |
| (4.3), projection, completeness, (4.4) | yes | yes | hand |
| (4.5), (4.6), (4.7) | yes | yes | hand; code: brute-force linearised Einstein tensor for (ℓ,m) = (0,0), (1,0), (1,1), (2,0), (2,1), (2,2), (3,2), (3,3), (4,3), (5,2), exact (s1) |
| Proposition 4.6, five cases, regularity and growth of ξ_ℓ, Step 3 | yes | yes | hand; code: kernel of the full 𝓛_S without any gauge argument for ℓ≤4: only T^(v), in ℓ=1 even (s7) |
| 5.1, 5.2, (5.1)–(5.4), bound 8·10⁻⁹ | yes | yes | hand; code (s6) |
| Lemma 5.1 (a), (b), (c) | yes, see finding 6 | yes | hand; code for j≤2, m=10⁻¹⁰ to 10⁻¹⁵, three configurations (s4) |
| Lemma 5.2 (a)–(d) | yes | yes | hand; code for j≤2 (s4, s17) |
| (5.5), (5.6), Θ, c_\* | yes | yes | hand; tr T_a=0 also by code (s6) |
| Proposition 6.1, Steps 1–4, cases A, B1–B3, C, use of (A2) | yes, see finding 4 | yes | hand; code in a one-hole model only (s13) |
| Lemma 7.1 | yes | yes | hand; scaling invariance by code (s16) |
| Proposition 7.2 with continuity in s | yes | yes | hand |
| Lemma 8.1 | yes | yes | hand; code: all 28 affine tensors, two fields Ψ, error 3·10⁻¹⁰ (s10b) |
| Proposition 8.2 | yes | yes | hand; code: J₁ for five configurations (s5); sign and constant of λ in a one-hole model (s14) |
| Section 9, parts 1–3 and 5 | yes | yes | hand |
| Lemma 10.1, (10.1) | yes | yes | hand; Gauss-equation step also by code (s12) |
| (10.2), (10.3), (10.4), conclusion | yes, see finding 3 | yes | hand |
| *Finiteness*, *The spacetime* | yes | yes | hand |
| Appendix A, (A.1)–(A.7), independence, eliminations | yes | yes | hand; code: (A.2)–(A.5) for arbitrary N,u,ρ of (r,ϑ,φ), eliminations for symbolic L (s2) |
| Appendix B | yes | yes | hand; code: full 4-dimensional Ricci tensor (s3) |
| Section 11 | – | not judged | not checked |
| Section 12, facts 1–5 | yes | correctly stated, but incomplete (findings 2, 7) | from my own knowledge |
| Section 12, comparison with [McC] and other sources | – | not judged | not checked |

### Comments on the places named in the assignment

- **Appendix A.** All signs and conventions are consistent. For this ansatz the exact coefficients are polynomials in L of degree at most 2 (only two angular derivatives occur), so exact agreement for ℓ=0,…,5 confirms (4.6) and (4.7) for every ℓ, independently of the derivation by hand. The components that are not derived (the trace on TS²) are never used.
- **Proposition 4.6.** Condition (4.4) is needed and used exactly twice: for B̄(2)=0 if ℓ≥2, and to exclude the change of mass if ℓ=0. In the cases ℓ=1 even and ℓ=0 the field ξ is at first defined only on r>2; its smoothness at r=2 is really proved.
- **Proposition 4.3.** The argument for div k=0 is correct: ω is a Killing form and at the same time a divergence, so it is orthogonal to itself.
- **Section 10.** The Myers–Steenrod theorem is used correctly: it is applied to the connected manifold without boundary M° (not complete, which is allowed), and compactness comes from the compact metric space M. K_S>3 is available from part 5, which does not use Section 10.
- **Error terms in Proposition 8.2.** Main term m^{4/3}. Errors: J₃ and the 𝒵-term m^{47/30}; the rest of J₂ m^{91/60}; J₁ at most m^{3/2}. All are smaller. The bound for J₂ is only slightly better than m^{3/2}, but correct.
- **Order of proof and constants.** I found no circularity. The choice of C₁, C₂ and m₀ in Proposition 7.2 is in the right order, and the three smallness conditions of 5.1 are consistent with all later uses.
- **Claims.** The introduction, Theorem 1.2, Corollary 1.3 and the last paragraphs of Section 12 claim no more than is proved, apart from finding 2.

### Main numerical results

- **J₁ (s5).** For m=10⁻⁹, 10⁻¹¹, 10⁻¹³ and s=½, 0.8, 2 (triangle, square, tetrahedron, octahedron, icosahedron), J₁ divided by −16π𝖡M_\*γ/𝖠 differs from 1 by at most 2·10⁻⁵; |J₁+16π𝖡M_\*γ/𝖠|/m^{3/2}≤0.12 and decreasing.
- **One hole at the origin, glued as in Section 5 (s13, s13d, s18).** Weighted L² lower bound of 𝓛. With λ, sector ℓ=1 even: 0.7297 (ν=−½) and 0.6987 (ν=−1/10) at m=10⁻⁵ and 10⁻⁷ (0.7295 and 0.6983 at 10⁻³), converged under refinement. ℓ=1 odd: 1.80 and 1.79. ℓ=0 and ℓ=2 even decrease slowly with m towards positive limits, 0.134 and 0.144 for ν=−½, 0.048 and 0.051 for ν=−1/10. ℓ=2 odd and ℓ=3 stay above 1 (computed on one grid only).
- **One hole displaced by R (s14, s14b).** Solving the constrained linear problem gives c_\*λ/(16πR)=1.00278 at m=10⁻³ and 1.00003 at m=10⁻⁵ (relative residuals 5·10⁻⁴ and 6·10⁻³). This confirms sign and constant of the cosmological term in Proposition 8.2.

*Problems in my own runs, for the record.* Two scripts first contained errors of mine and were corrected (s8: a wrong symbolic limit; s18: the term 3k was not removed). A symbolic version of the Lemma 8.1 test was too slow and was replaced by quadrature. The indicial roots for ℓ=4 were not obtained (time limit), and the finest grids of s14b were not completed for m≤10⁻⁵. In s4 the column "inner E-3g" is pure rounding error; the inner metric was checked separately in s6.

## What I did not check

- [McC] itself, and therefore every "cf. [McC, …]", the comparison table in Section 12, and what is called new.
- All of Section 11: I neither read nor ran the scripts, and I did not verify the numbers or running times given there. The verdict does not rest on them.
- The literature statements in Section 12 (no network access).
- The proofs of the textbook facts. I only checked that they are stated correctly, to my knowledge, and suffice (with finding 2).
- Proposition 6.1 numerically for several holes: my test has one hole and ℓ≤3. For several holes I rely on the written proof, which I followed.
- The full nonlinear problem numerically. J₂, J₃ and the contraction argument were checked by hand only (the linear one-hole test covers part of J₂).
- The numerical kernel computations cover ℓ≤4 (Schwarzschild) and ℓ≤3 (de Sitter, 1-forms); for larger ℓ I rely on the written proof.
