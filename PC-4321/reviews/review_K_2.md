# Review K-2: Theorem K with (R1′), Corollaries K5, K6 (second referee)

Start: 2026-12-31 11:56 UTC. End: see the last line.
Subject: the frozen copy `scratch/k1/stage2/` (`solution/parts/K_magnetic_rings.md`; `solution.md` contains the same text), `code/thmK_*.py`, the quoted passages of parts C, D, F, J, and section 0, README.md, status.json. Fresh context; no network; no existing file changed. I opened `review_K_1.md` only after my own findings were written down (comparison: last section).
Own scripts: `scratch/k1/review_K2/own/`; the published programs were run on a copy in `scratch/k1/review_K2/run/`.

## Verdict

**Correct after minor fixes.** Theorem K is proved, also with (R1′) in place of a smooth horizon. The new section K.6 is complete: I found no gap in it, only two places where the reason given is too short. One formula in the proof of Corollary K6 is wrong (the conclusion is right). Several summary sentences say more than Theorem K, because they omit (R1′), (𝖠1), (𝖠2).

| Step | Decision |
|---|---|
| (R1′): clear and usable; N inherits (K1); implied by (R1) and by g∈C⁵, F∈C² | correct; wording: (b) 3 |
| K.1, (R2) for these rings; remark "the other sector" | correct |
| K.2, signs (K3), curvature (K4), identities (K5), (K6) | correct |
| K.3, (K7), conformal group, (K8), (K9), continuity of β and u on 𝖡̂, Lemma K1 | correct; needs no more at ℋ than (K7) |
| Lemma K2 | correct; no counterexample |
| Lemma K3 with (K11), (K12); "y≡0"; Lemma K4 | correct |
| K.6, (K14); Step 1, (K15), coefficient b₁, weight 𝖶 | correct; two reasons to be added: (b) 2 |
| K.6, Step 2 (contour shift for all ℓ, L² and sup estimate, c≠0, ℓ≥2) | correct |
| K.6, Step 3 (sign pattern, either sign of c) | correct |
| K.6, Step 4 (τ_j, lower bound for 𝗉_ℓ, absorption, j→∞, P≡0) | correct |
| K.7, Corollary K5 and the remark after it | correct |
| K.7, Corollary K6 | correct, one wrong formula: (a) 1 |
| K.7, table, h/(√3𝓑) rational, first and second bullet | correct, all numbers reproduced |
| K.7, third bullet (pairs (b) up to 1500) | statement true, published program not sufficient: (b) 1 |
| K.8 | correct; one detail: (b) 4 |
| F.7, end of J.6, section 0, README, status.json | several sentences too strong: (a) 2 |

## (a) Must fix

**1. K.7, proof of Corollary K6, last paragraph: "so ν₀=2ν and (ν−1)²=0, i.e. ν=1, ν₀=2".** Wrong. ν(ν²+1)=ν₀ν² and 8ν=4ν₀ give ν₀=2ν and ν²=1, not ν²+1=2ν. The value ν=−1 (ν₀=−2) does solve both equations: m_{−1,2}(h)=h=−ν₀h/2 identically. It is excluded only because ν∈{n,−(n+1)} with n≥1. *Correction:* "so ν₀=2ν and ν²=1; ν=−1 does not occur, because ν=n≥1 or ν=−(n+1)≤−2; hence ν=1, ν₀=2". The label of line E4 in `thmK_equations.py` has the same error: "iff nu_0=2nu, nu^2+1=2nu" → "iff nu_0=2nu, nu^2=1" (the identity tested there is right). The corollary is not affected.

**2. Sentences that claim more than Theorem K and Corollaries K5, K6.** Theorem K needs (𝖠1), (𝖠2) in addition to F.6, and (R1′). A purely magnetic ring without a near-horizon geometry is not excluded, and K.8 says that this is the case one should expect; so the summaries must not suggest that purely magnetic rings are settled whatever the horizon. (The paragraph "Theorem K" in section 0 is right.)
 * `00_header.md`, table, λ=0, right column: "for all parameters and even if the horizon is not smooth" → "for all parameters; the horizon need not be smooth, but the ring must approach a near-horizon geometry like a power of r".
 * `00_header.md`, legend below the table, add: "Theorem K and Corollaries K5, K6 assume in addition that the conformal boundary is that of AdS5 and that there are no closed timelike curves." (This also covers the λ≠0 entry on Corollary K6 and "by Corollary K5 a second condition must hold".)
 * `00_header.md`, "What is not settled", (2): "except for purely magnetic rings in global AdS5 (Theorem K)" → "except for purely magnetic rings in global AdS5 that satisfy (R1′) (Theorem K). Purely magnetic rings without a near-horizon geometry are not excluded; by K.8 this is what one should expect for extremal limits of dipole rings".
 * `status.json`, headline: "there is no purely magnetic extremal ring (…; all parameters)" → add "that has a near-horizon geometry, the conformal boundary of AdS5 and no closed timelike curves"; the same in the third entry of `open_issues`.
 * README.md, item 4: "it is enough that the ring has a near-horizon geometry" → add "which it approaches like a power of r"; Limitations: "(Theorem K excludes the purely magnetic ones)" → "(Theorem K excludes the purely magnetic ones that satisfy (R1′))", and name (R1′) in the bullet on Theorem K.
 * J.6, last sentence: "have no near-horizon geometry" → "that satisfy (𝖠1), (𝖠2) have no near-horizon geometry in the sense of (R1′)".
 * F.7 (a): Corollaries K5, K6 → add "with (𝖠1), (𝖠2) of K.1"; F.7 (c): "which Theorem K excludes altogether" → "which Theorem K excludes under the assumptions (𝖠1), (𝖠2)"; F.7 (e): "only if they are purely magnetic (Theorem K)" → "only if they are purely magnetic and satisfy (R1′) (Theorem K)".
 * Part K, first paragraph: "it is enough that the ring has a near-horizon geometry" → add "which it approaches like a power of r (condition (R1′))".

## (b) Should fix

**1. K.7, third bullet, and `thmK_rational_search.py pairs`.** The program looks for pairs of roots closer than 2·10⁻¹³, but its double-precision roots are less accurate than that. I compared a third of all roots (n≤1500, every third ℓ≤1500) with 80-bit values: the error is >2·10⁻¹³ for 4.1 % (|λ|=1) and 4.6 % (|λ|=½) of them, at most 1.5·10⁻¹⁰. So a true coincidence at large n, ℓ can be missed, and "there are no pairs (b)" does not follow from this program. The statement is true: my version (`own/pairs_ld.py`: Newton steps in 80-bit arithmetic, last step ≤10⁻¹⁴; nearly equal roots with 50 digits; tolerance 10⁻¹²; 50-digit comparison) finds 350 resp. 79 close pairs of different parity for |λ|=1 resp. ½, none of them equal (smallest distances 2.5·10⁻¹⁴ and 1.1·10⁻¹⁴); no root lies within 10⁻⁷ of the ends of the range except exactly at them. *Correction:* do the Newton steps and the coefficients in `np.longdouble` and use the tolerance 10⁻¹² (under 2 minutes), or raise the tolerance to 10⁻⁹.

**2. K.6, Step 1: two reasons are missing.**
 * F.2, Step 3 is written for a C^∞ metric. Add: "Only this is used: the coefficients 𝖺−1, 𝖿 are O(e^{εs}) together with one derivative and its Hölder norm, which follows from two derivatives of q on the doubled strip; Schauder estimates on squares of size 1 give θ−θ_N, s−s_N=O(e^{ε₁s}) with two derivatives. For r>0 q is C^∞, so (s,θ) are smooth."
 * "because |∂₁|/sinθ is positive and smooth at the poles" gives smoothness for each s, not the estimate for ω̂, ∇ω̂ uniformly in s. Add: "Near a pole, in Cartesian coordinates (x¹,x²) of the S², ∂₁=x¹∂_{x²}−x²∂_{x¹}; so on the ray x²=0 |∂₁|²/(x¹)² is the component g(∂_{x²},∂_{x²}), to which (R1′) applies. θ−θ_N is odd at the axes and controlled with two derivatives, so sinθ/sinθ_N=1+O(e^{ε₁s}) with one derivative; it is even at the axes, hence C¹ on the S²."
 With this |ω̂|+|∇ω̂|=O(e^{ε₁s}) is right (I checked it in both coordinate systems).

**3. (R1′), wording.** Say that the homeomorphism is 𝒢-equivariant, that (v,r,φ²,S²) are the coordinates in which g_N has the form (D1), and that (g_N,F_N) solves the field equations (this is part of "near-horizon geometry" in D.1, and is used in Lemmas K1 and K3).

**4. K.8, "Further tests by a referee": "(K12) for the extremal dipole ring with five values of μ".** `review_K_1.md`, section 4, reports (K12) for μ=½ only; the five values refer to Lemmas K1, K2. (My own test: Γ/Z∝(1+λx)², which is the solution of (K12) for l=0, for μ=1/10, 1/3, 3/4, 9/10.)

**5. Section 0, "Where to start":** Theorem K also uses Lemma F4 (K.6, Step 4), besides the definition, Lemma F6 and Step 3 of F.2.

## (c) Suggestions

 1. K.3–K.5 use only g−g_N=o(1) in the frame, without derivatives and without a rate. So for every N other than BTZ×S² Theorem K holds with o(1) in (R1′); the power law and the two derivatives are needed for the throat BTZ×S² only. Worth a sentence in K.1.
 2. K.1, "the other sector": both arguments hold for every λ, so "for λ=0" can be dropped.
 3. K.7, second bullet, −38√3/33: give the reason. (P1) means (19(2n−1))²−(2ℓ+1)²=360, (P2) the same with 2n+3 for 2n−1. If 360 is the difference of two squares, the larger root is 19, 21, 23, 33, 47 or 91; so only 19 is possible, i.e. n=1, ℓ=0 in (P1). (P3) has no solution either: it reads (209(2n+1))²−(ℓ(ℓ+1)−361n(n+1)−1)²=43680, which fails for all n≥1. So the two values of the table are the only ones for *all* of (P1)–(P3) within these denominators.
 4. F.7 (e), J.6: for H>12/5 the mode (P2) with ℓ=2 has −1<n<0, too (ℓ=3 for H>3, …); then these amplitudes must also vanish if the throat is BTZ×S².

## Answers to the points of the brief

1. *K.6.* (K14): P/r², Y/r, Z are frame components, so (R1′) gives them with two derivatives; U≡0 because y≡0. (K15): for invariant f the divergence ∇_μ(c∇^μf) is, up to a positive factor, ∂_i(c√(−det Gram)∂_if) in isothermal coordinates; with c=Y²/D this is 𝖶=(Y²/D)D^{1/2}|∂₁|, for (C1) 𝖶₀=c₂ha e^{b₁s}sinθ with b₁=a√H, and ∂ln𝖶₀ gives P₀=∂_s²+b₁∂_s+Δ_{S²}. Step 2: for Re n<a all ŵ_ℓ are holomorphic, so roots ν_ℓ<a and −b₁−ν_ℓ give no pole; on Re n=a′ |𝗉_ℓ|≥dist(a′,{ν_ℓ})·(a′+b₁+ν_ℓ), uniformly in ℓ; Plancherel for each ℓ, then the sum; a_*≥(1+ε)b₁ excludes ℓ=0 (m=0) and ℓ=1 (m₁(m₁+1)=(4−H)/H<2). Step 3: with three or more intervals of alternating sign the pattern (−,+) occurs in both orders. Step 4: |n+b₁+ν_ℓ|≥(|n|+b₁+ν_ℓ)/√2 for Re n>0; all norms are finite because u and ∇u decay faster than every power; the commutator term lives in s₂−1<s<s₂; multiplication with e^{τ_j(s₂−1)} and j→∞ give u=0.
2. *(R1′) in K.2–K.5.* η vanishes near ℋ̂ in all integrations by parts; continuity of β and u on 𝖡̂ needs only the uniform estimates (K7). Lemma F6 uses ℋ only through (T2), as K.1 says; F7 is not needed for (R1′). g∈C⁵: r^{-2}g_vv∈C³, r^{-1}g_va∈C⁴, so the differences are O(r) with two derivatives; F_va=O(r) because R(ξ,ξ)=0 on ℋ. N inherits (K1): the frame components of g(∂₁,·) and ι_ξF, ι_{∂₂}F vanish exactly and converge, so γ₁₂=0, k¹=0, Φ=0, a₂'=0.
3. *Known solutions.* The Λ=0 dipole ring passes every step that does not need Λ<0 and escapes only at ∫Γy=0; the Λ=0 discussion in K.8 is right, including x₀>x₊.
4. *K.7.* See the table and below.
5. *K.8.* I rederived (a), (b) for general conformal boundaries, both changes of the proof, the replacement of (𝖠2), and D=Y(Y+uZ)<0 for the mode ℓ=1. All correct. The quotation from arXiv:2611.26287 is in the local source (line 3247).
6. See (a) 2.

## What I checked, and how

 * *By hand:* every formula (K2)–(K16), the boundary terms, Lemma K1–K4, the expansion of m_{ν,L}, the factor (L−L′)(LL′+4−ρ²), a²−b for |λ|=1, the reduction of (P1)–(P3) to squares, the program `thmK_rational_search.py` line by line (int64 range: 3·LL·B<8.8·10¹⁸).
 * *(K6), own programs:* extremal dipole rings μ=1/10, 1/3, 3/4, 9/10, both equations exact; one sign change of |ξ|² at the horizon, in the allowed direction. Kerr–AdS5 with one rotation (Λ<0): residual <10⁻¹⁶⁰.
 * *Lemma K2:* 150 random model problems with strongly varying weights: no violation; with boundary data in another order the forbidden pattern occurs, so the test can see violations.
 * *Corollary K5:* own linearisation of the full 5D equations about BTZ×S², sector odd under σ, ℓ=0, 1, 2, 4, 5, 7: the kernel is non-trivial exactly at the roots of q(hn), q(−h(n+1)), resp. (CS0), with the same sign of μ; none at n=1. (The first referee had ℓ≤3.) The (P2) modes have g_zz, g_AB∼rⁿ, as F.7 (e) needs for "not C¹".
 * *Searches, own programs:* type (a), n≤60, odd ℓ≤81, n′≤300, and (b), all ≤40, λ=1, ½, 0, 6/5: the values of the table, and only h=−2λ/√3 for λ=6/5. |λ|=1, all g with denominators ≤40, |ν|≤120: the three values of the text; 333898 confirmed.
 * *Published programs:* `thmK_equations.py`, `thmK_tests.py flat`, `ads`, `thmK_coincidences.py` (three values of λ²), `thmF_double_cs.py`, `thmK_rational_search.py throats 31000 …`, `den 1500`, `pairs 1`, `pairs 1/2`, `deform_spectrum.py btz … -v`: all numbers as in the text.

## Not checked

Proofs of D.1, Theorem D, F2, F4, F6, F7 (only their statements, and Step 3 of F.2 with two derivatives); (P3) and (CS) beyond the stated ranges; the physical content of arXiv:2611.26287; novelty.

## Comparison with review_K_1.md (read afterwards)

No contradiction. That report proposed the extension to horizons that are not smooth as a sketch with one derivative; the present K.6 is a complete proof with two. Its issue 1 (mode ℓ=1) is settled correctly in K.8. It read the wrong formula of (a) 1 without noticing it. Its open point on ℓ≥4 in Corollary K5 is covered by my samples ℓ=4, 5, 7.

End: 2026-12-31 12:24 UTC
