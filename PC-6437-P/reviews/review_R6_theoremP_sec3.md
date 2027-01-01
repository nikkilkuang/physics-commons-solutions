> **Header note (added for the submission).** It is a report of a reviewing subagent of the follow-up run: the same model as the author, with a fresh context and a brief written by the run, so it is not independent. It reviewed the statement of Theorem P and Section 3 of Part A, with Section 3 of the source [DS]. The run applied its repairs afterwards; the texts in `solution/` are the later ones. The input copies and scratch folders that it names (`reviews/input_*`, `reviews/scratch_*`) are not included; its session, with the brief, is in `trace/subagents/` (see `reviews/README.md`). Changes: container paths only (`EDITS.md`).

---

# Referee report R6: Theorem P, statement (Section 0) and Section 3

Object: `reviews/input_R6/theoremP.md`, Section 0 and Section 3 (3.1-3.5, Lemma 3).
Source checked: `reviews/input_R6/dong_song_2302.07414.tex`, Section 3.
Lemma 1 and Lemma 2 (with Lemma NT) are taken as given.

## 1. Verdict

**Proved by this text (given Lemmas 1, 2 and [DS]).**

I was asked to find the gap in this part. I looked for one and did not find it. There are five MINOR points, all of them one-sentence repairs; none changes a constant, an exponent or the logic. No example that I could construct contradicts the inequality. For small overlaps I can prove an upper bound of the same order `h²` (see 2.8), so the exponent of `h_r` is even optimal.

The verdict is conditional. If Lemma 2 fails, (3.3) fails, and with it the theorem.

## 2. What I checked and how

Scripts are in `reviews/scratch_R6/sec3/`.

**2.1 Section 0.** `dist_b(E(y,t),∂B) = t` for `t <= r` (a shortest path to `∂B` is a straight normal segment; then injectivity of `E`). Hence (0.1)-(0.3) hold, `N_r` is finite, and `h_r(F) > 0` iff `F` is not injective on the open ball. (S) ⇒ (E) and (U) ⇒ (E) are immediate.

**2.2 The quotation of [DS].** I re-derived the proof of [DS, Prop. 3.5] ("regular subregion"), taking the mass inequality of [BKKS] as known.
- `ε = 10^{-8}` gives `100√ε = 10^{-2}`. In fact the Gram defect `<= 6ε` gives `|du - O| <= √(6ε) = 2.5·10^{-4}` for some orthogonal `O`.
- The capacity argument, both cases, and the coarea step give `Area(S_{τ_0}) <= C m²/ε⁴` with a universal `C`. With `ε` fixed, `C_1` is absolute.
- The three "details" in the text are correct. The restriction to the regular set is harmless, since only `E` is used. `#u^{-1}` is locally constant off `u(S_{τ_0})` because `u` is proper on `Ω_{0,τ_0}`, and equals 1 on the unbounded component; small tubes around an immersed compact surface have volume `<= 2t(1+o(1))Area`, so the factor 3 is enough. The inverse of an AC strictly increasing function with positive derivative a.e. is AC.
- No hypothesis on topology is used beyond orientability, completeness and the AF end.
- Numerical check on Schwarzschild with the Neumann condition at the horizon (`ds_schwarzschild.py`): `∫|∇²u|²/|∇u| = 0.75·16πm`, and `Area(S_{6ε})` is about `46m²/ε`, below the quoted order `m²/ε⁴`.

**2.3 Good balls and (3.3).** The relative isoperimetric inequality gives `C_2 = (C C_1)^{3/2}`. The propagation is correct: one good and one bad ball would give `vol(D∩D') <= 2C_2η³s³ < s³/100`. Lemma 2 is applied correctly: `Z = W ∪ D_s(x_0)` is compact, of finite perimeter, contains `D_{r/2}(x_0)`, and `|∂Z| <= |∂E| + |∂D_s ∩ E|` for almost every `s`. `m_δ < 2ε_2r <= ηr/2 < η(3r/4)`, so the definition of "good" applies to `D_{3r/4}(x_0)`.

**2.4 Lemma 3.** All powers are right. Total variation of `χ_E p_{ja}`: `C m^{1/2}s^{3/2}`; Poincaré: one more factor `s`; `TV(f_j) <= C m^{1/2}s^{5/2} + λC_1m²`; exceptional set `<= C(1/C' + η²)s³ + C_2η³s³`. In (3.6) the exceptional sets of `D` and `D'` have total volume `<= 9·10^{-4}s³ < s³/100`, so a common good point exists.

**2.5 Circularity.** There is none. A non-circular order is: `C_1, C_2` → `C'` → `η(C_1,C_2)` → `C_3` → `ε_2(ε_1,C_1,C_2,η,C_3)` → `C_4, C_5` → `ε_* = min(ε_2, η/8, 10^{-4}C_5^{-2})`. `C_3` does not depend on `η`. `ledger.py` carries this out with explicit numbers.

**2.6 The chain.** `chain.py` builds the chain literally for 200000 random `(N_r, dist(p,∂B), h)`, with `h` down to about `10^{-14}r`. In all cases: balls inside `B^{h/4}`, radii `>= h/2`, ratios in `[1/2,1]`. `constants.py`: every type of step has intersection volume at least `50·s³/100`. The tail satisfies `Σ_{l>k}s_l <= 7s_k` in parts 3 and 4, so the unbounded number (`~log(r/h)`) of small balls costs only `C(m_δr)^{1/2}`. Parts 1 and 2 give `C N_r²(m_δr)^{1/2}`. Both cases `dist(p,∂B) >= r` and `< r` are covered. The claim is correct.

**2.7 End of the proof.**
- The case distinction (`m >= ε_2r`; `m >= ηh/8`; neither) is complete.
- `D_p ∩ D_q = ∅` and `F(D_p) = F(D_q)` are correct, and `T_0` is the same map for `p` and `q`, so `T_0(D_p) = T_0(D_q)`.
- Numbers: `1.04³ = 1.1249 < 1.13`; `0.96·0.99 = 0.9504`; `2·0.95 > 1.13`; `0.99³ = 0.970 >= 0.96`.
- `ε_*` is absolute. It depends only on `C_1`, on `ε_1` of Lemma 2, and on isoperimetric and Poincaré constants of the unit ball. `C_0`, `δ_0`, `δ_1(x_0)` enter only through "`δ` small", and `m_δ -> m` by Lemma 1(c).

**2.8 Scaling, examples, upper bounds.**
- *`F -> λF`:* `r, h_r, m` scale by `λ`, `N_r` is invariant; both sides scale by `λ`.
- *`h_r = 0`:* the bound is `m >= 0`. This is as it should be: bodies that only touch themselves at the boundary must not get a positive bound.
- *Tiny overlap of two round caps (rigorous upper bound).* Let a C-shaped body have round caps that penetrate each other by `d`; then `h_r = d/2`. Claim: there are exteriors with (S) and (U) and mass `<= C_F d²`.
  Embed the body in `R³` with a gap `d` instead. The flat metric of the immersed body is then `Φ^*δ`, where `Φ` is the identity before a cross-section and the translation by `2d·e` after it. It extends to a flat metric on a fixed solid torus `T` (body and gap), equal to `δ` except near the cross-section, where it is `δ + 2d·L_Xδ + O(d²)`.
  Cut off `L_Xδ` outside `T`. Its linearised scalar curvature `f` has compact support outside `T` and is orthogonal to `1, x_1, x_2, x_3`. Solving `div V = f` and then `div S = V` with compact support (Bogovskii) and taking `S - ½(tr S)δ` removes `f` without changing the metric on `T`. So `R = O(d²)`, with compact support away from `T`.
  A conformal factor `1 - Ad²ζ(ξ)`, equal to 1 near `T` and built as in Step 2 of Lemma 1, makes `R >= 0` and costs mass `O(d²)`. For small `d`, `|x|²` is strictly convex for this metric, so there are no closed minimal surfaces at all.
  The identities are checked in `upper_bound_identities.py`. So `c d² <= inf m <= C d²`: compatible, and the exponent 2 is optimal. (A bound linear in `h` would be false.)
- *Long tubes.* Round ring of `N` segments of size `r` with overlap `d`: distributing the bending (angle `~ d/(N²r)` per segment) in the same construction gives an exterior of mass `<= C d²/(N³r)` (sketch). This is compatible with `N_r^{-4}`; a bound with `N_r^{-2}` would be false.
- *Thin necks.* Ring of balls of radius `R` joined by necks of radius `~r`, overlap `D <= 2r`: bending one neck by an angle `~D/R` should cost mass `~D²r/R²` (heuristic). The theorem gives `~ε_*D²r³/R⁴`, which is smaller.
- I found no contradiction.

*Remark (not needed for the theorem; short argument, not written out in full).* `N_r⁴` can be improved to `N_r³`. In a minimal chain each point lies in at most 250 of the balls `D_{r/2}(x_i)` (`multiplicity.py`), so one can use Cauchy-Schwarz over the local energies instead of the full mass in every ball.

## 3. Issues

No FATAL issue. No MAJOR issue.

1. **MINOR (3.1, quotation).** The text says that the proposition in [DS] "has no smallness hypothesis". Its statement has none, but Section 3 of [DS] opens with the standing assumption "We always assume `0 < m(g) << 1`" (line 393 of the tex file). *Repair:* apply the proposition to `λ²ĝ_δ` with coordinates `λx` and map `λu`, `λ` small. `du`, injectivity and `Area/m²` do not change. (The proof in [DS] does not use the smallness either.)

2. **MINOR (3.1/3.2, `|∂W| = |∂E|`).** The bounds for `W = N \ E` use that the boundary of `E` in `N` is the surface whose area is estimated, so `Ē` must not touch `∂N_ext`. This is not said. *Repair:* by continuity `|du - Id| <= 10^{-2}` on `Ē`, so `du` is invertible there; on `∂N_ext` the Neumann condition gives `du(ν) = 0`. So `Ē ∩ ∂N_ext = ∅`. Also `E` in [DS] has to be read as `u^{-1}(Y) ∩ Ω_{0,τ_0}`.

3. **MINOR (3.2, 3.3, 3.5, order of constants).** The order is never stated, and 3.5 says "if `η`, `ε_2` are small enough" after `C_3` is fixed, which looks circular. It is not: since `m_δ < 2ε_2r`, only `ε_2` has to be reduced. *Repair:* state the order given in 2.5.

4. **MINOR (Lemma 3).** `T_D` is not determined by (3.4), (3.5), and (3.6) is proved with a larger constant than the one used in (3.5). *Repair:* let `T_D` be the map constructed in the proof (mean values, medians), prove (3.6) for these maps, and then let `C_3` be the maximum of the constants; (3.4), (3.5) remain true when `C_3` grows.

5. **MINOR (3.4 and notation).** The list of assumptions in 3.4 omits "`δ` so small, depending on `x_0`, that (3.3) holds". `C_0` is not absolute, although the section announces absolute constants (harmless: it occurs only in `C_0δ < h/4`). `C_1`, `C_3`, `η`, `m` have other meanings in Sections 1-2, and `E` denotes the normal exponential map (3.4), the region of [DS] (3.1-3.3, 3.5) and the condition (E), all within Section 3.

## 4. What I did not check

- Lemma 1, Lemma 2 and Lemma NT, including whether `ε_0`, `ε_1` are absolute. I used their statements only.
- The mass inequality of [BKKS], the existence of the exterior region and of the harmonic functions `u_j`, and the positive mass theorem: quoted results.
- The statements marked "sketch" or "heuristic" in 2.8 and the remark on `N_r³` are not proved in detail. The verdict does not depend on them, nor on the upper bound for small overlaps.
- The folder contains earlier reviews, one of them (R4) of Theorem P. I did not open them, so that this report is independent.
