# R7: check of the changes from version 3 to version 4

Read: `v4/BRIEF_R7_diff.md`, `v4/diff_v3_v4.txt`, `v4/solution_v4.md` (completely). Not read: v3, code, other reports, plan/log/status/notes.
Own scripts: `reviews/scratch_G/`. Every inserted chunk of the diff file is literally present in v4 (`diffcheck.py`).

**Result: no FATAL, no GAP. All changes are correct; a few MINOR remarks (M1–M7), all of them one-line edits.**

## 1. Change by change

1. **Section 0, derivation of (E3): CORRECT** (M3, M7). Re-derived.
   - H_0(O)=Õ: H_0^{-1}(Õ) is defined, is a singular point of v_0 in U, hence =O. The half on **H**^{-1}(𝒱) is then literally continuity of **H** at (0,O).
   - Other half: Õ∈Ũ_α for small α, since H_α^{-1}(Õ) is defined and tends to H_0^{-1}(Õ)=O∈U. If x̃_n∈Ũ_{α_n} for infinitely many n, continuity of **H**^{-1} puts (α̃_n,x̃_n) into **H**(𝒱); so x̃_n∉Ũ_{α_n}. Ũ_{α_n} is open, so there is a first point z_n∉Ũ_{α_n} on [Õ,x̃_n]; if preimages of points y→z_n stayed in a compact K⊂U, a limit w∈K would give H_{α_n}(w)=z_n∈Ũ_{α_n}. So the preimages leave a fixed compact neighbourhood K⊂U of O while y_n→Õ: contradiction. Complete; it also covers images Ũ_α whose boundary approaches Õ.
   - The use in section 5 (𝔻̃⊂H_α(U∩U_0) independent of α) is exactly this half.

2. **1.2, Lemma 1, "coordinates on the parameter space, again denoted by α": CORRECT** (wording).

3. **1.5, "No elliptic sectors": CORRECT** (M2). Re-derived completely.
   - *Cases.* Multiplicity 2 or 3 means J=0 with nonzero 1-jet, so either exactly one eigenvalue is 0 or the 1-jet is nilpotent. Complete.
   - *Semi-hyperbolic.* The centre manifold is C^r, so y˙=y·h with h continuous, h(0,0)<0; |y| is nonincreasing, so y≡0 on an orbit with α-limit z; the flow on {y=0} is one-dimensional with isolated zero. Independent of the choice of the (non-unique) centre manifold.
   - *Nilpotent normal form.* Y:=P is a coordinate together with x; trace=det=0 gives g(0)=0, f'(0)=0; dim E/(y,f+yg+y²h)=ord f=m. Index: homotopy to (y,ax^m) without new zeros; Jacobian of (y,ax) is −a; so 0 for m=2, −sgn a for m=3. Signs right (also checked numerically).
   - *At most one crossing.* m=2: all crossings have the same direction. m=3, a>0: the positive half-axis is crossed only upwards, afterwards x increases (before, in {y<0}, x was larger); so there is no other crossing; the negative half-axis is symmetric. For a<0 the claim would be false, but this is excluded by index −1.
   - *Quadrants.* y>0 ⇒ x increasing, so an orbit leaving z is in {x>0,y>0} or {x<0,y<0}, one arriving is in {x<0,y>0} or {x>0,y<0}. An orbit doing both must cross exactly once, {x>0} downwards or {x<0} upwards. Impossible for m=3, a>0.
   - *m=2.* (x,y)→(−x,−y) keeps x˙=y and changes f(x) to −f(−x), i.e. a to −a. With a<0 only the first alternative remains. φ'≤|g|+φ|h|≤C(x+φ) (f/φ<0 is dropped), φ(0+)=0 ⇒ φ≤C'x² ⇒ f/φ≤−|a|/(2C')<0 ⇒ φ'<0 near 0, against φ>0=φ(0+). Correct.
   - *Attack.* 1080 random starts for m=2 (both signs) and m=3, a>0: no orbit stays near z in both directions, no second crossing. For m=3, a<0 with a large yx-term homoclinic orbits do appear, so the hypothesis is needed and is the right one (`nilp.py`).

4. **2.1, Φ→Ψ, Φ_0→Ψ_0: CORRECT.** No old occurrence is left; Φ now denotes only faces/discs. The convergence, equivariance, and |Ψ_0|_w≥c argument are unaffected. The same three omitted monomials are complementary for v_0 and for v*: the matrix is block triangular with the same diagonal blocks (exact test: 0 exceptions, `ranks.py`). See M5.

5. **2.5, "the total index inside is 1 (index formula of 3.3)": CORRECT.** Vertices p,q have only hyperbolic sectors, h_v=1 because no orbit in the face tends to p or q; the formula of 3.3 does not use section 2, so there is no circularity.

6. **Lemma 9 (3), new hypotheses statement: CORRECT.** Re-derived. The rescaled set has diameter 1, so there are ≥2 different limits; total multiplicity 4 gives multiplicity = number m≤3 of converging points, so the 1-jet is ≠0 (Lemma 3) and the index is in {−1,0,1}. Of all partitions of {A_1,A_2,A_3,Ω} into ≥2 blocks only (α),(β),(γ) survive (two saddles in one block without Ω would have index −2). So a zero that is not a simple antisaddle is a hyperbolic saddle, or has (mult., index)=(2,0) or (3,−1): exactly the hypotheses of 1.5. All four degenerate types (double/triple × semi-hyperbolic/nilpotent) do occur for fields q̂ with l_i>0, so every branch of 1.5 is needed; in the examples no orbit stays in a small disc in both time directions (`limitfields.py`).

7. **Lemma 9 (4), isolated invariant set: CORRECT.** Re-derived. Let a full orbit ≠z lie in a closed disc N_δ with only zero z. If its ω-limit set has no zero it is a closed orbit bounding a disc in N_δ of total index 1, impossible as ind z≤0. If the ω-limit set is not {z} but contains z, Poincaré–Bendixson gives an orbit in N_δ tending to z in both directions, against 1.5. So ω={z}, likewise α={z}, again against 1.5. Hence the maximal invariant set is {z}. It is applied only to limits z_0 of A_1^k and to z_1,z_2,…, none of which is an antisaddle. In (5) the index formula needs "no elliptic sectors" at the vertices of C', which is what (3) gives; cusp, saddle-node and triple-saddle loops give index 1=1+½(h_v−1), h_v=1 (`indexloop.py`).

8. **3.5 (3), coordinates for Δ^ε: CORRECT.** g_α∈G₃ with p(α)→(0,0), q(α)→(d,0) is smooth in α (d=x_{q(α)}−x_{p(α)}≠0); on {X=½} Z=−¼ and c=−4Y, a regular coordinate although the 1-jets at p(α), q(α) are not 0 for ε≠0. For ε_p=ε_q=0 it is the coordinate of 2.4, so Δ^0=Δ(d,e) as Lemma 11 needs. The sign convention (near p minus near q) differs from that of b_{I'I} by a factor −1, which is covered by "nonzero factors" in 3.5.

9. **Lemma 11, "(there x˙≠0 …)": CORRECT.** x˙/x² on the line ℒ_1 is d²G_p(ϱ_1)≠0, since ϱ_1<g_1^p<ϱ_2<g_2^p<ϱ_3 (in terms of (2.1): l_1(m_1−m_2)(m_1−m_3)); it persists for x≥K_0ε_p, K_0 large, x small. Also Ξ'(ϑ_1)=−Σl/l_1 verified symbolically (`misc.py`).

10. **Section 4, "Proof of (4.1)": CORRECT** (M1). Re-derived completely.
    - *Coordinates.* λ+d ln Y/d ln X is as displayed (symbolically). On x=0: −g+λ·g/(λ(λ+g))·(λ+g)=0; on y=0: xA'−g(x,0)=0. A', B' are smooth because g(0,0,α)=0. The denominator is 1 at 0, so the numerator/denominator is xy·smooth=XY·smooth (Hadamard), giving X˙=X, Y˙=−Y(λ+XYk), k smooth in (X,Y,α). No non-resonance condition is needed (λ=1 tested).
    - *Scaling and sections.* k becomes s²k(sX,sY), so k,∂_Yk,∂_αk are small. For D̃=ψ_α∘D∘χ_α with ψ_α(0)=χ_α(0)=0 the extra terms in ∂_αD̃ are O(D)=O(x^λ) and D'(χ)·O(x)=O(x^λ); so (4.1) is not affected.
    - *Bound for u.* X≤1, Y≤e<3, XY≤e^{1−λt}, |u|≤e·max|k|/λ<1; closes by continuity up to t_1. D_v(x)=e^{u(t_1)−λt_1}.
    - *∂_xD_v.* det(V(p),e_X)=λ+xk(x,1,α) at the entry point, X˙=1 at the exit point, Liouville's formula: D_v'=(λ+xk)exp∫div; div=1−λ−2XYk−XY²∂_Yk. Exponent (1−λ)ln(1/x)+O(1), so Θ(x^{λ−1}). Verified on 300 random samples (`num_dulac_normal.py`).
    - *∂_αu.* X and t_1 do not depend on α, ∂_αY=Y(∂_αu−t∂_αλ), so |(∂_αu)˙|≤C·XY(|∂_αu|+t+1); Gronwall with ∫(1+t)XY≤C.
    - *Uniformity.* All constants depend on bounds of finitely many derivatives and on min λ over a compact neighbourhood of α'.
    - *Inverse maps.* True: the inverse is the correspondence map of the reversed field (exponent 1/λ). Verified numerically in original coordinates for λ=0.4, 1, 2.7 and x down to 1e−64 (`num_dulac2.py`). (In my first test `num_dulac.py` the block λ=0.4 has sections outside the saddle's neighbourhood; it is not evidence for or against (4.1).)
    - *Uses.* Levels (b),(c) in 4.2 use the ∂_x estimate integrated over [x_0,x_0+t]; (4.5) follows by composition; Prop. 6 (1) uses the ∂_α estimate for D_{I'}, D_I and for D_I^{−1}. All consistent.

11. **6.1, second table: CORRECT row by row** (M4–M6). Each row compared with the place given:
    - rank 3, codimension 12: CORRECT (1.2; exact).
    - omitted monomials complementary for v_0 and v*: CORRECT (M5).
    - roots of G, H(g_i)≠0: CORRECT.
    - angular equation, x=0 not characteristic: CORRECT (xQ*−2yP*=−2Ly³ on x=0).
    - ∂_y²P≥L: CORRECT (the value at O is 2L).
    - Ψ_0 global diffeomorphism: CORRECT.
    - quadratic parts at p,q: CORRECT (degree −2 of a rational function of degree 2 ⇒ all values have exactly two simple preimages).
    - 15 interpolation conditions: CORRECT (rank 15, exact).
    - hyperbolic saddles of (2.11): CORRECT (eigenvalues −G(c_i), LG(c_i)/l_i).
    - Δ_i, formula for k_i with sign, convergence: CORRECT (own difference quotients for c=(0,1,3), l=(3,1,4) agree with k=(−0.252709, 0.636519, −0.111111) to 1e−6, off-diagonal entries 0).
    - (Sk1)–(Sk3); simple saddles/antisaddles; noncollinear vertices and position of Ω; no elliptic sectors; straight sides and exponents: CORRECT.
    - coordinates of Prop. 3: CORRECT. r_1≠r_2, j_k≠0, χ>1: CORRECT (r_1−r_2=∓(Σl)(m_i−m_j)(m_i−m_k), symbolic).
    - nine gaps; free separatrices; six exponents; λ(γ)>1>λ(γ'); five gaps: CORRECT.
    - "multiplicity ≤3 and index ≤0" in the row on elliptic sectors is equivalent to the hypotheses of 1.5 for nonzero 1-jet.

12. **6.1, sentence on nodes/foci/centres and non-hyperbolic closed orbits: CORRECT** (all three types are treated in (F2); Lemmas 7, 8 use only the index; for a non-hyperbolic ζ the disc ℛ_0 is built from w_2 itself).

13. **6.1, "with r outside two discrete sets, Prop. 6 (3)": CORRECT**, agrees with Prop. 6 (3).

14. **6.3, first integral and exact exponents: CORRECT.** Exact test with 12 random examples (6 of type X, 6 of type X*): first integral, six hyperbolic saddles, exponents = right sides of (3.2) with l, resp. 1↔3, all nine arrows, criterion X/X* by the smallest root (`three_parabolas.py`).

15. **6.4 item 1 (`check_graph.py`): content CORRECT, script NOT VERIFIED** (I was not to read code). With my own scripts: the cyclic orders of section 4 and the six free separatrices for 186 random fields, triangle corners, outer corners at I, I', the eight corners used in Prop. 6 (1), uniqueness of the closed walks (4.2), (4.3), and the time-reversal symmetry are all right (`corners.py`, `three_parabolas.py`).

16. **6.4 item 3 (`check_dulac.py`): NOT VERIFIED** as a statement about the script; what it is said to test is true (item 10). Position of item 5: CORRECT.

17. **6.5, "(a short proof of (4.1) is included in section 4)": CORRECT.**

18. **References, list of standard facts: CORRECT, not complete** (M4). Removing the two classifications is right: they are now mentioned only in a parenthesis in 1.5.

## 2. MINOR remarks with repairs

- **M1 (4.1).** The proof does not mention the inverse maps, although Prop. 6 (1) uses ∂_αD_I^{−1}. Add: "The inverse of D_v is the correspondence map of the time-reversed field, whose exponent is λ^{−1}; so (4.1) holds for it as well."
- **M2 (1.5).** Read literally, "no orbit ≠z in a small neighbourhood of z" could include an orbit that leaves and returns (a large homoclinic loop); say "no orbit ≠z that stays in a small neighbourhood of z". After "crosses the axis at most once" add the half sentence: for m=2 all crossings have the same direction; for m=3 the half-axis {x>0} is crossed only upwards, {x<0} only downwards.
- **M3 (E3).** "O is the only singular point of v_0 in a small U" holds for the families of 𝔉 (Lemmas 2, 3), not for an arbitrary local family; add "for the families considered here". It also uses that the domain of H_0 may be taken small, which is legitimate for germs.
- **M4 (References).** Bézout's theorem is used (total multiplicity 4 of q̂ in Lemma 9 (1),(3); "no further singular points" in Lemma 8) but not listed.
- **M5 (2.1).** The reason why the omitted monomials are complementary also for v* (block triangular form) appears only in the table of 6.1; it belongs in 2.1.
- **M6 (6.1).** "In the order of the text" is not quite true (the rows for 3.4 stand after those for 3.5). The nondegeneracy of the critical points p(α), q(α) of P (Prop. 3 (1); from 2.2) is used but has no row.
- **M7 (notation).** Ũ_α:=H_α(U) in section 0 gives for α=0 a set Ũ_0, which in section 5 denotes the disc of the second family. Rename one of them.

## 3. What was re-derived, what was only read

*Re-derived by hand, with symbolic or numerical tests where noted:* (E3); 1.5 "No elliptic sectors"; Lemma 9 (3), (4) and the use of the index formula in (5); the whole proof of (4.1), its inverse version and its uses in 4.2 and Prop. 6 (1), (2); the choice of coordinates in 3.5 (3); the parenthesis in Lemma 11; the use of the index formula in 2.5; complementarity for v*; the formula for k_i; r_1≠r_2 and χ; determinant −2774; the remark in 6.3; the combinatorial data named in 6.4.

*Compared with the cited place, but proof there only read:* the rows of the table on (Sk1)–(Sk3), Lemma 8, coordinates of Prop. 3, nine gaps, free separatrices, five gaps; the sentence on antisaddle types.

*Only read:* wording of Lemma 1, the renaming Ψ, 6.5, the list of standard facts, position of item 5.

*NOT VERIFIED:* statements about what the project's scripts do; the quotation of the problem statement and of [GI] (condition 4) and [IKS] (sources not available to me; for (E3) I used the formulation given in the brief); that the diff file lists all changes (v3 was not to be read).

## 4. Verdict

All changes from version 3 to version 4 are correct and consistent with the rest of the text. The two new proofs stand: "No elliptic sectors" is complete (cases, signs, quadrants, the inequality for m=2), and its hypotheses are exactly what Lemma 9 (3) provides, so the isolated-invariant-set statement in (4) and the index formula in (5) are justified without Andreev's theorem. The proof of (4.1) is complete, uniform in the parameters and needs no non-resonance condition; the only omission is one sentence on the inverse maps, which are used in Prop. 6 (1). The derivation of (E3) is valid for the families of 𝔉. Every row of the second table in 6.1 describes something that is proved at the place given. I found no gap and no error that affects the theorem; M1–M7 are editorial.
