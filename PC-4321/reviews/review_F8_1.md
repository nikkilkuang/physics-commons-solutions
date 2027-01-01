# Review F8_1: the newest passages (Theorem F part 1 (a); Corollary F1 (III); F.5 new numbers; F.6 with Lemmas F6, F7 and Corollary F8; F.7; section 0; README)

Start: Wed Dec 30 14:20:26 UTC 2026. End: Wed Dec 30 15:03:11 UTC 2026 (both from `date -u`).

**Version read:** `solution/solution.md`, md5 `172cc186298bc02a171f755038975f25`; `README.md`, md5 `23a456359265289da355bcbf22a87030` (both unchanged at the end). My copies: `scratch/review_F8/solution_copy.md`, `README_copy.md`. Line numbers refer to them.
Scripts: `scratch/review_F8/my/`, outputs: `scratch/review_F8/out/`. No existing file was changed. I wrote down my own opinion on F.6 at 14:44 (`scratch/review_F8/preliminary_opinion.md`) and read `review_F6_1.md` only after that.

## Verdict: correct after minor fixes

I tried to break every step of the new passages and found no wrong step and no gap. Theorem F part 1 (a), Corollary F1 (III), Lemma F6, Lemma F7 and Corollary F8 are proved as stated, given Proposition F2, Lemma F4, the form (D1) and the mode tables. What needs fixing:

* one printed number in F.5 is wrong (issue 1; no conclusion changes);
* the paragraph on topological censorship does not repeat two hypotheses of the theorem it quotes (issue 2);
* F.7 (d) lists a case as "not covered" and then says that it is "excluded", without the condition under which this is true (issue 3);
* the rest is wording and reproducibility.

## 1. Theorem F, part 1 (a): correct

* **Only (R1) and (R3) are used, and of (R3) only the sentence about c₋.** I traced the dependencies. Step (i) of the proof of part 2 uses the expansion (C7), the definition of 𝒦_n and Proposition F2: (R1). That ċ₋ is spacelike and that 𝒩₋>0 near ℋ uses C²>0: (R1), Λ<0. Lemma F4 is applied only at points of c₋ where 𝒩₋>0, and there span(ξ,∂₂) contains a timelike vector. So neither (R2) nor anything about c₊ enters.
* **Gram determinant.** By sympy (`axis_gram.py`), for every k²: −det Gram(∂_v,∂₂)=ΓC²γ₂₂r²; the terms with k² cancel. It does not change under ∂₂→∂₂+cξ, so it is the 𝒩₋ of (iii). The curve orthogonal to both fields has dσ=√Γ dr/(Cr) and is a geodesic of N. So 𝒩₋=ΓC²γ₂₂e^{2Cσ/√Γ}.
* **Analyticity along the axis: complete.** 𝒩₋>0 on (−∞,σ₋), so g and the Killing fields are analytic near every point c₋(σ), σ<σ₋. c₋ solves an equation with analytic coefficients, so 𝒩₋ is analytic on the whole interval and equal to the exponential function there. At σ₋ only continuity is used. The smallest zero σ₋ exists because 𝒩₋=0 where ∂₂=0. The covering does no harm, because the Gram matrix is 𝒢-invariant.
* C²>0: I checked the ODE behind it on the horizon of F.5 without reflection (`c2check.py`, deviation 2·10⁻¹²).
* (a) says nothing for the zero-dipole horizons and for type II with λ=0, because they have a non-gauge mode at n=1. The text uses (b) there, correctly.

## 2. Corollary F1 (III): correct, and C³ is really not needed

* The proof uses of A.0 only the frame condition on R_{abcd}. It uses no differentiability of ϱ²g at all.
* (C1) is a product g₃⊕a²dΩ² for both types. The characteristic polynomial of R^{ab}{}_{cd} on 2-forms is t⁶(t+h²/4)²(t−1/a²)(t+h²/4−F₀) (sympy, `curvop.py`), so 1/a² is an eigenvalue for both types. In the same convention AdS5 has the eigenvalue −1/L² on all 2-forms, so det(R−a^{−2})→(L^{−2}+a^{−2})^{10}≠0 at the end.
* M∖ℋ is connected and, by (R2) and Lemma F4, analytic; so the identity theorem applies.
* The mode statement it rests on: with my own linearisation of the 5D equations (`homog_modes.py`) type I with λ=0, 1/2, 1 and type II with λ=0.3, 0.5 (one value of 𝓑²/|Λ| each) have for n=1,…,6 only the tilt at n=1. Type II with λ=0 has one more mode at n=1, as it must because of Theorem A. At the exceptional value H=2, λ=1, there are extra modes exactly at n=1 and n=3, as (P2) and (P1) with ℓ=3 say.

## 3. Section F.6: correct

**(T3).** Right. d/ds Φ_{cs}(y(s))=(Φ_{cs})_*(cT+y'), timelike for large c because [0,1] is compact. Pushing off ℐ needs only continuity of ϱ²g. All points of the new curve lie in I⁺(ℐ)∩I⁻(ℐ).

**(T2) and topological censorship.** I read section 2 and 3 of gr-qc/9902061. The quotation is right: Theorem 2.2 gives the PTC if 𝒟∪ℐ is globally hyperbolic, ℐ has a compact spacelike cut, and ∫Ric(η',η')≥0 along future complete null geodesics that start near ℐ; Proposition 3.1 gives the surjection π₁(ℐ)→π₁(𝒟∪ℐ)≅π₁(𝒟). Neither the statements nor the proofs use the dimension.
The energy condition is right (ι_KF is orthogonal to K, so |ι_KF|²≥0). The deduction is right: both maps are surjective, and the composition factors through π₁ of an interval. But their 𝒟 is I⁺(ℐ)∩I⁻(ℐ) for *one* component of a *timelike* ℐ; the paragraph does not say this (issue 2). F(ξ,∂₂)=0 on ℋ is right.

**Lemma F6.** I re-derived all six steps.
* *Steps 1–3:* right. In Step 2 the three forms are independent at u=0, because X₁^♭, X₂^♭ are independent on the Lorentzian 𝒜 and the third is dφ+…. In Step 3 two leaf arcs that meet coincide, because both lie in the projection of one plaque.
* *Step 4, new parts:* right. π_*X is one continuous field that is transversal to every leaf near z, so the side ν cannot jump. For the deformation the product M'≅𝖡'×𝒢 is what is needed; Γ then has a corner at z₀, and both arcs lie strictly on their sides of s, so no cusp problem arises.
* *Step 5 (b):* right, also at corners of Γ₁ that lie on leaves.
* *Step 5 (c), new:* right. It needs three facts: 𝒵∩Δ is compact, the leaves have arcs of uniform length there, and the orientation is continuous. All three are proved in Steps 3 and 4. *Null set with interior:* nothing changes, because no step assumes that 𝒵∩Σ is thin. *Recurrent s⁺:* included, because then s⊂ω(s⁺) and s itself would be closed. *Leaves that run into an axis:* s may do so, but s⁺ cannot, because it stays in the compact set Δ⊂𝖡'; the leaves in ω(s⁺) lie in Δ, too.
* *Step 6, new:* right. The projected future cones lie in one half of the cone of the quotient metric because the fibre is connected, so each null line field of 𝖡'≅ℝ² has a transverse orientation. (It also agrees with the fact that a Lorentzian metric on the plane has no closed timelike curve.) The passage to the axis is right.
* *No circularity:* the lemma uses the field equations, (T1)–(T3) and nothing from F.1–F.5.

**Definition.** Not contradictory: in ingoing coordinates the extremal Reissner–Nordström–AdS5 black hole has exactly this structure with a ball in place of 𝒯. The assumptions are all visible: one horizon component, no bubble, ϱ 𝒢-invariant, some T∈𝔞 timelike on ℐ, M=I⁺(ℐ)∩I⁻(ℐ), C^∞ horizon.

**Lemma F7.** Right. The two added reasons are right: by homogeneity all geodesics orthogonal to an orbit exist for one common length, so c_± cannot stop before an orbit; and ∇ϱ is tangent to 𝒜₊ and orthogonal to 𝔞, hence parallel to ċ₊, so |dϱ/dσ|=ϱ|dϱ|_{ϱ²g}. c₋ reaches the centre because near the worldline z=0 it is one of its radial normal geodesics.

**Corollary F8 and last paragraph.** Follow as stated. I looked for a smooth solution that contradicts F8 and found none: BTZ×S² and AdS2×S²×S¹ have no closing axis, Theorem A has the boundary ℝ×S¹×S² and the extra mode at n=1, and the smooth rings with Λ=0 are outside the hypothesis Λ<0 (there (P1) has the integer solutions n=ℓ+1).

**Credit to Chruściel–Costa.** Fair. The lamination, the transverse orientation from time orientation and "a lamination version of the Poincaré–Bendixson theorem" are in their proof of Theorem 5.6. Three additions would make it complete (issue 5).

**Comparison with review_F6_1.md** (read afterwards): I agree with it, and all ten of its issues are worked into the final text.

## 4. F.7

* (d): the argument in the parenthesis is right: 𝒩₋→0 at the second horizon, because its generator is ξ+Ω₂∂₂ on 𝒜₋, and 𝒩₊→∞ like ϱ^{−4}, because 𝔞 contains a timelike vector at ℐ∩𝒜₊. But the wording is not (issue 3): (1) the same case stands under "not covered" and is then called "excluded"; what is shown is that the *conclusion of part 1 (b)* holds. (2) It needs that c₊ of *this* ring reaches ℐ; for the middle one of three concentric rings both ends are horizons and nothing follows.
  (3) For part (a) no condition on c₊ is needed: 𝒩₋=const·e^{2Cσ/√Γ}→∞ contradicts 𝒩₋→0. Part (a) also covers two finite axes.
* "Assumptions": right.
* (e): 0<n<1 for (P2) with ℓ=2 and 4/3<H<12/5: right.

## 5. F.5

All commands were run from `solution/code` and ended without error.

| command | result |
|---|---|
| `thmF_noreflection.py modes` | all numbers of the text reproduced: 46 values at both N; 1.0169, 1.9816, 3.1088, 3.9939, 4.8752; one-dimensional kernel at n=1. 5 min 23 s and 70 CPU minutes here (96 cores, load ≈50), 22 s with `OMP_NUM_THREADS=1` (issue 6) |
| `thmF_modes.py near zd 0.35 -1 12` | 106 values at both N, smallest distance 0.0014 at n=5: as in the text |
| `… near zd 0.33 -1 12` | 109 values at both N: as in the text |
| `… near zd 0.30 -1 12` | **114 values at N=56, 115 at N=64**; the text says 115 at both (issue 1) |
| `thmF_orthogonal.py` | True, True |
| `thmF_modes.py n1 zd` for 0.30, 0.33, 0.35 | one even and one odd mode each: as in the text |

* **Γ(0)=0.30.** The additional value 0.997999 at N=64 is spurious: the smallest singular value has a zero at 0.997951 only (`count030.py`, `ghosts.py`). All counts include n=1 itself (the tilt). So the numbers of odd exponents ≠1 are 113, 108, 105. I matched the lists for N=56 and N=64 one to one (`setcmp.py`): the largest difference is 4.5·10⁻⁴ (at n≈12.35), and 0.997999 is the only value without a partner. The option `near` does not show this, because it compares with the tolerance 10⁻³ and 0.997999 is 5·10⁻⁵ away from a true exponent; so it prints "found at both N (115)". The other entries are genuine: the ratio of smallest singular values is small, or falls quickly with N.
* **Horizon without reflection, independent check** (`indep_noref.py`): own code for the 5D equations, affine radial coordinate, Chebyshev nodes, least squares. Exponents 1.016898, 1.981609, 3.108784, 3.993926, 4.875188, the same for two discretisations; no zero at n=2,…,5.
* **n=1** (`n1_noref.py`). I built 𝖦(f) from the Lie derivative: it solves the linearised equations, and S₁[𝖦(f)]=−∇^a(Γ∇_af₀)+ck^{φ²} holds to 10⁻¹³. With w·S₁=const the kernel is one-dimensional for five different weights w, and the null vector is the tilt with a compensating f₀. The next singular value, 2.4·10⁻⁵ (N=28), is not a second mode: it is what the exponent 1.0169 gives at the distance 0.0169 (2.3·10⁻⁵, `second_sv.py`).
* **So the sentence "So it belongs to no regular extremal ring, unless …" follows from part 1 (a).** One link is missing in the text: every X∈𝒦₁(N) can be brought to Γ^{1/2}S₁=const by some 𝖦(f₀). This is true, because −∇^a(Γ∇_af₀)=κΓ^{−1/2}−S₁[X] is solvable for the right constant κ (issue 7).

## 6. Section 0 and README

They say what is proved. The table, "What is not settled", "Status of the claims", and the first paragraph, "Which open part it addresses" and "Limitations" of the README all say that rings in global AdS5 with exceptional parameters or with an inhomogeneous near-horizon geometry are open, and Theorem A is always called locally AdS5. (R2) stands where it is needed. "True … for all but countably many values" is Corollary F8, resp. Corollary F1 (III). Theorem F is claimed for C^∞ horizons only.
Two sentences can be misread by someone who reads only them (issues 8, 9).

## Issues

No issue is fatal, and none is a gap in a proof.

| # | severity | place | problem and proposed fix |
|---|---|---|---|
| 1 | minor (wrong number) | F.5, l. 984; l. 994–995; also l. 967 | "115, 109, 106 … the same at both resolutions" is false for Γ(0)=0.30 (114 and 115), and n=1 is counted. *Fix:* "besides n=1 (the tilt) there are 113, 108, 105 odd exponents in (0.4, 12.6), the same at both resolutions (N=56, 64; for Γ(0)=0.30 the routine returns at N=64 one more value, 0.997999, which is spurious: the smallest singular value has no zero there)". (The output line "found at both N (115)" is misleading, see item 5.) L. 994: "the same 46 numbers (n=1 included)". L. 967 still says "no spurious one" without the resolution; use the sentence proposed in `review_final_1.md`, issue 10. |
| 2 | minor (hypotheses not printed) | F.6, "When does (T2) hold?", l. 1012 | *Fix:* "The first condition holds if in addition M=I⁺(ℐ)∩I⁻(ℐ) for a connected timelike conformal boundary ℐ, as above, M∪ℐ is globally hyperbolic, …", and after "Proposition 3.1": "(stated and proved there without restriction on the dimension)". |
| 3 | minor (contradictory wording) | F.7, (d), l. 1088–1089, and "Covered", l. 1086 | *Fix:* "(d) For part (b): configurations in which both axes are infinite, or both finite (then the proof gives only that they have the same length and the same Gram matrices). Exception: if c₋ runs into another degenerate horizon and c₊ approaches a conformal boundary as in F.6, part (b) holds, because G₊=G₋ for all σ∈ℝ contradicts 𝒩₋→0, 𝒩₊→∞. If c₊ runs into another degenerate horizon, (R3) holds as it stands. Part (a) uses only c₋: it holds if 𝒩₋ vanishes at a finite distance or tends to 0 for σ→∞ (another degenerate horizon), whatever c₊ does." In "Covered": "The proof of part 1 *(b)* uses only …". |
| 4 | wording | Proof of part 1 (a), l. 914 | Say that only (R1) and the statement of (R3) about c₋ are used. |
| 5 | wording (credit) | F.6, first paragraph, l. 999–1001 | (i) Theorem 5.6 of arXiv:0806.0016 is about points off the axis; on the axis (R2) is their Theorem 5.24 (ergoset theorem). (ii) The closed curve that crosses a null hypersurface in one direction only is theirs, too (end of the proof of Theorem 5.4). (iii) (F12) is known for vacuum with Λ (Proposition 5.3 there); Step 1 extends it to F and the Chern–Simons term. *Fix:* one sentence. (I counted these numbers in the TeX source of the arXiv version; the published version may differ.) |
| 6 | minor (reproducibility) | `code/thmF_noreflection.py`, l. 7–9 | numpy is imported before `thmF_modes` sets the number of BLAS threads, so the setting has no effect: 70 CPU minutes instead of 22 s on a loaded machine. *Fix:* before `import numpy`: `import os` and `for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(k,'1')`. The same in `deform_typeII_check.py`, l. 4. |
| 7 | wording | F.5, l. 981–982 and 995 | After "fixes f₀ up to a constant" add: "and every element of 𝒦₁(N) can be brought to this form by a 𝖦(f₀)". L. 965 and 986: "Theorem F applies" → "Theorem F, part 1 (b), applies". |
| 8 | wording | README, l. 13 | "So *for all other values there is no such ring, minimal gauged supergravity included*" → "So *for all other values no such ring has a homogeneous near-horizon geometry, minimal gauged supergravity included*". Read alone, the present sentence sounds like nonexistence of all rings. |
| 9 | wording (optional) | Section 0, l. 37–38 and l. 22 | L. 37–38: the bullet on Theorem F does not state its consequence. Add: "So for all other values no smooth ring in global AdS5 has such a near-horizon geometry; exceptional values and inhomogeneous near-horizon geometries are not excluded." L. 22–23: name the "usual causal and topological properties": (T1)–(T3) of F.6 (they include a simply connected orbit space, a zero of ∂₁ and connected isotropy groups). |
| 10 | wording | F.6, Step 5 (c), last bracket, l. 1060 | "planar laminations without closed leaves exist" → "*compact* planar laminations …"; without compactness the remark is trivial (parallel lines). |

*Optional remark.* If all modes are gauge modes and c₊ reaches an asymptotically locally AdS5 end, then 𝒩₊=const·e^{2Cσ/√Γ} for all σ, but 𝒩₊~ϱ^{−4}~e^{4σ/L} at ℐ. So C²=|Λ|Γ at that pole. For homogeneous N this is false (C²/Γ=h² for type I, =1/a²+3|Λ| for type II). This gives a second, short proof of Corollary F1 (III) whenever an axis of ∂₁ reaches ℐ and 𝔞 contains a timelike vector there.

## What I verified, what I only read, what I took as given

* **Verified by my own derivation:** all arguments of items 1–4, the (T3) and (T2) paragraphs, Lemmas F6 and F7, the deduction from topological censorship, the solvability statement for n=1.
* **Verified by my own programs** (list below the table of item 5 and in items 1, 2)**:** Gram determinant and geodesic on the axis; spectrum of the curvature operator; exponents, integers and the n=1 kernel of the horizon without reflection; kernels at n=1,…,6 for six generic and one exceptional homogeneous horizon; which returned exponents are genuine, and the one-to-one comparison of the two resolutions; the ODE behind C²>0. (For the horizon without reflection I start from the background data of the authors' script; I tested these data with my own 5D equations, residual ≤6·10⁻⁹. `count030.py`, `ghosts.py`, `setcmp.py`, `n1_noref.py` and `second_sv.py` use the authors' discretised operator; `indep_noref.py` and `homog_modes.py` do not.)
* **Rerun:** the commands of the table in item 5 and `thmF_noreflection.py` without option.
* **Only read:** gr-qc/9902061, sections 1–3; arXiv:0806.0016, section 5 in part; arXiv:0812.3424, the theorem on the span of the Killing fields; the other reports, in part.
* **Taken as given:** Proposition F2, Lemma F4, Theorem F part 1 (b) and part 2, the form (D1), the tables in C.4 and Lemma F5 (apart from the spot checks above), Theorems A–E.
