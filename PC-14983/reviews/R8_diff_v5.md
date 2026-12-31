# Referee report R8: changes between version 4 and version 5

Material read: `solution_v5.md` (complete), `diff_v4_v5.txt`, `lemma4.png`, `prop5.png`, the brief. Nothing else was opened.
Verdicts: CORRECT / MINOR (wording, drawing or a missing clause; no effect on the theorem) / GAP / FATAL.
Entries in part A follow the order of the diff; the two new figures are in part B.

## A. Mathematical and textual changes

**1. Section 0, (E3), "First, H_0(O)=Õ …": MINOR (wording).**
The implication is correct. The image of H_0 contains Õ, H_0^{-1}(Õ) is a one-point orbit, so it is a singular point of v_0 in the domain of H_0, hence O.
The parenthesis "this can be assumed … since only germs matter" holds only if a small representative of the germ V is chosen *before* **H** is given. It cannot be obtained by restricting a given H_0: if H_0(O)≠Õ, the restriction to a small neighbourhood of O no longer has Õ in its image.
Also, "O is the only singular point of v_0 in U_0" is the statement of Lemma 2 for α=0 (K_0={O}). The statement of Lemma 3 does not contain it, only its proof does (multiplicity 10 at O).
There is no consequence for the theorem: (E3) is taken as a condition of the cited definition, and (E3) by itself implies H_0(O)=Õ, because H_0^{-1}(Õ) lies in every neighbourhood of O. For the same reason 6.2 may list only items 2 and 4.
NOT VERIFIED: that H_0(O)=Õ is "item 3" and (E3) "condition 4" of [GI] (source not available to me).
*Repair:* "(a local family is a germ; take its representative on a neighbourhood of O in which O is the only singular point of v_0, Lemma 2 for α=0)".

**2. Section 0, (E3), Ũ_α → 𝒰_α: CORRECT.**
I re-derived the paragraph (openness of 𝒰_α, Õ∈𝒰_α for small α, the first exit point on the segment, the contradiction). The renaming is complete, and the clash with Ũ_0 of section 5 is gone.

**3. 1.4, proof of Lemma 2, "S={N=1}" → "{N=1}": CORRECT.** S is not used later in that proof.

**4. 1.5, proof of Lemma 3, F → 𝒵: CORRECT.** Both occurrences are replaced; the clash with F(c) of (1.1) is gone.

**5. 1.5, "No elliptic sectors", new statement ("that stays in it"): CORRECT.**
The new statement is what the proof shows, and the restriction is needed: a global homoclinic orbit of a saddle tends to z in both directions but leaves the neighbourhood. I re-derived the three cases (hyperbolic, semi-hyperbolic, nilpotent with m=2 and m=3).
Lemma 9 (3) quotes the statement in this form. Lemma 9 (4) uses exactly this form: for a full orbit in the closed δ-neighbourhood of z, Poincaré–Bendixson leaves z, a closed orbit (excluded because the index of z is ≤0), or z with homoclinic orbits inside the δ-neighbourhood (excluded by 1.5).
Optional: in Lemma 9 (4), unchanged text, "no orbit tends to it in both time directions" should also get "staying near it".

**6. 1.5, reason for "at most once": CORRECT.**
On {y=0}, x≠0, we have x˙=0 and y˙=f(x)≠0, so all intersections are crossings. For m=2, f has one sign, so two consecutive crossings are impossible. For m=3, a>0: after an upward crossing at x_0>0, x increases while y>0, so the next crossing would be downward at some x>x_0>0, where f>0; symmetrically for x_0<0. The rest of the proof uses only this.

**7. 1.5, exit distance "between two positive constants times x^λ (see (4.1))": CORRECT.** This is D_v(x)=Θ(x^λ).

**8. 2.1, the omitted monomials are complementary also for v\*: CORRECT.**
[∂_x,·] and [x∂_y,·] lower the degree by 1, so modulo degree ≥3 they see only v\*. [∂_y,·] lowers it by 2, so its degree 1 part comes from v\* and its degree 2 part only from the degree 4 terms of v_0. The first two columns have no degree 1 component, so the 3×3 matrix is block triangular with diagonal blocks (degree 1 entry of the third vector) and (2×2 block of the first two vectors), both the same for v_0 and v\*.
Checked symbolically with general terms of degree 4 and 5: for all 40 choices of monomials of degrees 1,2,2 the determinants for v_0 and v\* are identical. This is the matrix needed for dΨ_0(0).

**9. 3.3, Lemma 8, exit distance in words: CORRECT.** |ℒ_i|^{l_i}|ℒ_j|^{l_j}·(nonzero smooth function) = const gives x^{l_i/l_j} up to constant factors.

**10. 3.3, Lemma 9, step (1), local multiplicity at η=0: CORRECT.** Re-derived:
- β_k^{−2}w̃_k(β_kη) = |B_k|^{−2}w_k(A_1^k+|B_k|η) = B̂_kη+Σ η_iη_jR_{ij}(|B_k|η), R_{ij} smooth. This is a smooth family in finitely many parameters (B̂, |B_k|, A_1^k and the original ones), so the preparation theorem applies as in Lemma 3 and the multiplicity of the limit field at 0 is at least the number (four) of simple zeros tending to 0.
- By Bézout the total multiplicity of B̂η+Q̄ is ≤4. So it is 4 at η=0 and there is no other zero.
- The total index is −2 (Q̄ dominates on large circles), so η=0 has index −2. By Lemma 3 a point with nonzero 1-jet has index in {−1,0,1}. So B̂=0, against |B̂|=1.

The index is really needed: for residues of mixed sign (index of Q̄ equal to 0) there are real B̂≠0 with multiplicity 4 at 0; for l=(3,1,4) and (1,1,1) there are none (computed exactly).
Remark: "total multiplicity 4" is the number over C; at this point only "≤4" is known for the real zeros, and only this is used.

**11. 3.3, Lemma 9, step (3), "that stays": CORRECT.** Agrees with entry 5.

**12. 3.5 (2), fixed complements: CORRECT.**
𝔅_p is a fixed 4-dimensional space. The tangent (Â,2b̂) of the branch at β̂_p(α) is nonzero and continuous in α, so a complement at α_T(d) remains one nearby. Being fixed, it adds no α-dependence to the right side of (3.5), so (3.6) and the smoothness at ε_p=0 follow as stated.
Lemma 10 remains applicable: in exact arithmetic, in four examples, ω restricted to 𝔅_p has rank 3 and its kernel is exactly this tangent, so ∂g^p/∂ŵ^p is invertible on every complement.

**13. 3.5, Lemma 10, ~ → ∼: CORRECT** (typography; the asymptotics and signs were re-derived and are right).

**14. Section 4, proof of (4.1), last sentence (inverse maps): CORRECT.**
Under time reversal the two separatrices of the corner exchange roles, so the Dulac map of the reversed field is D_v^{−1}; the eigenvalues become −μ_+, μ_−, so the exponent is λ^{−1}. In the normal form, reversal, exchange of X and Y and division by λ+XYk give the same form with λ^{−1}. The proof covers every saddle and corner, uniformly in α. Direct differentiation of the inverse gives the same bound O(y^{1/λ}|ln y|) for ∂_αD_v^{−1}. This is what Proposition 6 (1) uses for D_I^{−1}.

**15. 4.1, (S1), four hyperbolic sectors: the condition is CORRECT; one dependent sentence is MINOR.**
- It is a property of a single field and is preserved by H_α and H_α^{−1}: i and i' lie in the interiors of γ and γ', inside 𝔻, and section 5 already lists "number and type of sectors" among the preserved data. So h(Σ)=Σ̃ in (5.1) still follows.
- It makes "the two outgoing (incoming) separatrices" in (S2), (S3) meaningful, and agrees with index −1 (1−4/2).
- Proposition 4 uses from (S1) only the index and the number of points. Proposition 6 and Lemma 12 work near α', where all points of index −1 are hyperbolic saddles. No conflict.
- MINOR: Proposition 5 (1) concludes "so (S1) holds" from the position of the saddles only; the new condition is not mentioned. It is immediate, because the six points of index −1 near α' are hyperbolic saddles (3.2, first lines of the proof of Proposition 4).

*Repair:* in Proposition 5 (1) add "I and I' are hyperbolic saddles, so they have four hyperbolic sectors".

**16. 4.2, Proposition 5 (1), Brouwer's theorem: CORRECT.** Re-derived:
- Map: b^{−1}∘F_η, where b is the gap map on the 9-dimensional slice, a local diffeomorphism at α' with b(α')=0 (independence of the nine differentials).
- Ball: any closed ball 𝔹 around α' in the slice on which b is a diffeomorphism onto its image.
- Self-map: b(𝔹) contains a neighbourhood of 0, and F_η→0 uniformly on 𝔹, because its components are 0, ±x_1, ±y_1, ±z_1, ±D_I(x_2), ±D_I(y_1), ±D_{I'}(z_1), ±(x_2+D_{I'}(x_1)) and (4.1) is uniform in α. So F_η(𝔹)⊂b(𝔹) for large η. Continuity in α is clear.
- A fixed point satisfies b(α_η)=F_η(α_η), i.e. the nine prescriptions, and |b(α_η)|≤sup|F_η|→0 gives α_η→α'.

**17. 6.1 ("roughly", new row, moved row): CORRECT.** The new row (p(α), q(α) nondegenerate) states what Proposition 3 (1) uses. 2.2 gives two different real roots for G_p and also for G_q (g_1^q, g_2^q separate the σ_j). The moved row now stands in the order of the text.

**18. 6.4, item 3, ~ε → ∼ε: CORRECT** (typography).

**19. 6.4, item 5 (programs for the figures): CORRECT as text**, consistent with the captions. NOT VERIFIED: the programs were not available to me.

**20. 6.6, added remark on a possible functional invariant: CORRECT** (informal, no claim). Wording: at the end of section 5 only points of type X are taken for V; type X\* occurs only for the images in Ṽ. The curve d↦(limit at X, limit at X\*) needs the same argument for points of type X\* of V as well.

**21. References, facts "compared with the Wikipedia article": the facts are CORRECT and are used as described.** The affine Bézout theorem in general gives only "≤4"; this is all that Lemmas 8 and 9 need. NOT VERIFIED: that the articles were opened and contain these formulations (no network).

**22. References, facts used without an opened source: CORRECT.** The restriction of the sector decomposition to polynomial fields is sufficient. Existence of such a decomposition is needed only for the zeros of the quadratic field q̂ in Lemma 9. At all other places the sectors are known directly (Lemma 2, six-saddles, hyperbolic saddles) or are part of a definition.

## B. Figures

**23. Figure 2 (`lemma4.png`): MINOR (two separatrices drawn on the wrong side).**
*Correct:* all 24 arrow heads agree with (2.8); all 24 colours agree with the tables of Lemma 4; the four cyclic orders agree with 2.2; the crossing arrows point upwards, as they must for E_i>0; the two header lines are right. The measured slopes satisfy Π(c−ϱ_j)+Π(c−σ_j)=2Π(c−c_j) (which follows from (1.1), (2.6), (2.7)) with an error below 0.01 in every coefficient, so they are compatible with an explicit pair S, G.
*Wrong:* in panel (a) the segments L_1 and L_1^q cross Π_1. They are below it only in roughly the half next to p, q (by about 1 pixel, less than the line width). In the outer half they are visibly above it, by up to 8 and 10 pixels. As both are incoming, the picture shows two orbits crossing Π_1 downwards, against the thin arrows; and the visible part lies above Π_1, while the colour and the table say below (L_1(b), L_1^q(b)). It also suggests the connection R_1→L_1^q above Π_1, which is exactly what Lemma 4 excludes for E_1>0. The true separatrices stay below Π_1 (by (2.5); confirmed by integration in six examples). The cause is that straight tangent segments were drawn next to a curved parabola.
The proof does not use the figure.
*Repair:* bend L_1 and L_1^q so that they stay below Π_1, or shorten them and take a larger E_1; or say in the caption that the segments are only the tangent half-lines at p and q.

**24. Figure 3 (`prop5.png`): MINOR (one distance).**
*Correct:* the corners at I and I' and their cyclic orders; E in f_23 at I' and in f_12 at I; E_2 in the outer corner at I; E_3 in the outer corner at I'; the sides of x_1, x_2, y_1, z_1; the levels η, η, η/2, η/2; all directions; the return rule in the caption; the trapped w_2. I reproduced the order of all curves on the seven sections in a planar model with six linear saddles and the nine prescriptions, for three choices of l. The gaps of E_1 and E_4 are 0 and are not visible in the picture.
*Not to scale:* on the section S_2→I' the arc w³ is drawn at 40 pixels from E, while x_1 is 32 pixels. By step (3) the level of w there is ≥η+½(l_3/l_2−1)η−𝓔>η, so w³ must be closer to E than x_1; by rule (b) a level below η there would give, up to the error terms, a level below η on I'→I, i.e. no passage between E and I. The figure is called schematic, so this is only cosmetic.
*Repair:* draw w³ at less than x_1 from E.

## C. What was re-derived and what was only read

*Re-derived by hand:* entries 1, 2, 5–16; the position rules, (2.8), the tables and cyclic orders behind Figure 2; the order of the curves in Figure 3.

*Checked by my own scripts* (`reviews/scratch_H/`):
- `check_diff.py`: every added passage of the diff occurs in v5.
- `lemma4_tables2.py`: (2.8), position rules, tables and cyclic orders in 6673 random cases without contradiction; no surviving triple of connections for E_1>0 or E_2>0.
- `fig2_measure.py`, `fig3_measure.py`, `slopes.py`: pixel measurements; `trueL1b.py`: the true L_1, L_1^q.
- `blocktri.py` (entry 8), `lemma9_step1.py` (entry 10), `complement.py` (entry 12).
- `brouwer.py` (toy version of entry 16), `prop5_model.py` (Figure 3 and the walks (4.2), (4.3)).
- `noelliptic.py`: numerical test of entry 5, with a positive control that does have an elliptic sector.

One run (`trueL1.py`) exceeded the one-minute limit; it was stopped after about two minutes and replaced by `trueL1b.py`.

*Only read:* the unchanged parts of the proof, except where a change depends on them.

*NOT VERIFIED:* the numbering and content of the definition in [GI]; the comparison with the Wikipedia articles; the programs named in the text; that the diff is complete (version 4 was not available to me).

## D. Verdict

All mathematical changes from version 4 to version 5 are correct; I found no GAP and no FATAL error. The new condition in (S1) is a topological property of a single field, so (5.1) is unaffected, and it is compatible with Propositions 4, 5, 6 and Lemma 12. The new arguments in Lemma 9 (1) and Proposition 5 (1) are complete, and the additions in 1.5, 2.1, 3.5 (2) and the proof of (4.1) are right. Four MINOR points remain, none of which affects the theorem: in Figure 2(a) the separatrices L_1 and L_1^q are drawn partly on the wrong side of Π_1, which contradicts the table it illustrates and should be redrawn; in Figure 3 the arc w³ is too far from E on the section S_2→I'; Proposition 5 (1) should say that I and I' have four hyperbolic sectors; and the parenthesis on H_0(O)=Õ in section 0 should say that the representative of the germ is chosen small before **H** is given.
