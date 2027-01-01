> **Header added for the submission.** AI reviews by fresh-context subagents of the same model (Claude Opus 5.6) during the run; not independent, not human. This file is a review written by one of them, the run's file. The container path of the run folder was removed in 3 place(s), so that the paths are relative to the run folder, which is this materials folder; nothing else was changed. It refers to the text as it was at the time of the report (section, line and equation numbers may have changed since), and it may name files of the run folder that are not in these materials (`plan.md`, `log.md`, `status.json`, `scratch/`, `sources/`). The session of the subagent is in `trace/subagents/` (see `reviews/README.md`).

---

# Referee report: the localised contact theorem (Sections 4.1, 4.3, 4.4)

* Started Wed Dec 30 20:02:29 UTC 2026, report written Wed Dec 30 20:27:00 UTC 2026 (both from `date -u`).
* Object: `solution/parts/04_lower_b.md`, 345 lines, sha256 `32d43a220343559419e984abc8be1e8b8a5dbb60d4f55e24464d9fc42e252853` (unchanged during the review; Section 4 of `solution/solution.md` is the same text). "L198" = line 198 of this file.
* Taken as proved, as instructed: Theorem 3.1, Lemma 4.3, Lemma 4.5, (4.6), (4.7). (I tested the last three anyway, see Section 3.)
* I derived the proof on my own first and read the earlier reviews only afterwards.

## 1. Verdict

**Correct.** Proposition 4.4 is proved under the new, local hypotheses (h3), (h4), (h5), and Theorem 4.1(i) follows from it for the class 𝒜_r(c_ε) as now defined.

* Findings of grade (A): none. Findings of grade (B): none.
* Grade (C): eight points of presentation (Section 4). C1 and C2 are the ones I would fix before submission.
* I found no counterexample. The attempts are in Section 5.

"Correct" is relative to the inputs above and to published regularity theory (almost-minimizers; De Philippis-Maggi for capillary surfaces), whose statements I compared with the sources but did not re-prove.

## 2. What I checked by hand

### Step 0
* Existence, (4.1), 0 ≤ H_T ≤ C_1, W^{2,p}, (4.2): re-derived, correct. A_0 does not depend on the extension of g to N.
* Connectedness (L93): correct with no topological assumption. Removing a component of E_0 that misses N, or adding a bounded component of the complement, gives an admissible bounded set and lowers the area by the area of that component's boundary, which is > 0 because X^+ is connected.
  Exactly one component of the complement is unbounded, because X has one end.
* I listed every occurrence of H_1, (h1)-(h5), κ, χ, "connected", "separates" in L66-L258. **Nothing later uses that T is connected, that H_1 = 0, or a curvature bound outside X(ϱ_0).** What is used is that X^+∖E' is connected (L199).
* X may be non-orientable: T and W are two-sided because they bound sets, and an embedded sphere is two-sided because it is simply connected.

### Step 1
* X_σ(ϱ_0) ⊂ {−σ ≤ d ≤ 0} ∪ X(ϱ_0): take a path of length < ϱ_0 to S_σ and stop at its first point on S.
* (h4) passes to X_σ by continuity across S. (h3) passes by the diffeomorphism of L99: the part of a sphere in {d ≥ √σ} does not move, the rest goes to {0 ≤ d ≤ √σ} ⊂ X(ϱ_0) as soon as √σ < ϱ_0.
* T' is a small C¹ graph over T, so X^+∖E' is connected like X^+∖E_0, and each component of T' has E' on one side and the complement on the other.
* (4.3)-(4.5): correct, δ_σ ≥ 0. The commutator is ≤ Cϵ^{1−4/p}, which needs p > 4, as assumed.

### Steps (3a)-(3c)
* F_η ≥ ½|𝒲| − ηs − ½δ_σ, (4.8), convexity of G, G(0) ≤ ½δ_σ, s = subgradient: correct.
* limsup F_{η_0}(Ω) ≤ Cϱ^{5/2} − η_0|D_ϱ|. Order of choices: X, E_0, q, then ϱ, c_0, s_0, and only then σ → 0. So s_0 does not depend on σ and there is no circularity.

### Step (3d), the new part
* *A cap separates.* V∪Δ, pushed inwards, lies in int X_σ∩X_σ(ϱ_0). By (h3) it separates, so V meets every loop an even number of times, so X_σ∖V has exactly two components (wording: C2). Either choice of Δ works.
* *Pockets.* (X_σ∖Y)∪T' = closure of X^+∖E' is connected and misses V. So U_V ⊂ Y and U_V does not reach T'. Deleting U_V from Ω keeps t, does not raise s and removes area. The argument also covers the case that U_V contains almost all of S_σ (V a cap around T'); then |D̂| ≥ |D| puts (3e) in the right case.
* *∂D̂ = W_J∩S_σ.* U_V∩S_σ is exactly one of the two discs of S_σ∖∂V, Ω lies on the other side of V, and W does not enter U_V. So filling removes exactly the circles ∂V. Correct.
* *Every component of W_J has a test function.* The cases you named:

| component V of W | treatment | correct? |
|---|---|---|
| closed, or boundary only on T' (including discs) | does not meet S_σ, so not in W_J; φ = 0 | yes |
| disc, ∂V ⊂ S_σ, V ⊂ X_σ(ϱ_0) | cap, not in W_J; φ = 0 | yes |
| disc, ∂V ⊂ S_σ, V leaves X_σ(ϱ_0) | in W_J; Lemma 4.5 with ∂_2V = ∅ | yes, and separation is not needed |
| not a disc, meets S_σ, leaves X_σ(ϱ_0) | in W_J; Lemma 4.5 with ∂_2V = V∩T' | yes |
| not a disc, meets S_σ, inside X_σ(ϱ_0): several circles on S_σ, or circles on S_σ and T', or genus | φ = 1, χ ≤ 0 | yes |
| non-orientable (Möbius band etc.) | χ = 2−k−b ≤ 0 for k, b ≥ 1 | yes |

* Lemma 4.5 applies: d_σ|_V is 1-Lipschitz for the inner distance of V, vanishes on V∩S_σ, and max d_σ ≥ ϱ_0 because V ⊄ X_σ(ϱ_0). V∩∂Y = ∂V by the cited theorem, so ∂V = (V∩S_σ)⊔(V∩T').

### Steps (3e)-(3g)
* (3e): correct. 12π = 37.70 > 37; the two uses of (4.5) add up to |T'| ≤ (1+1/37+4η_1)s+4δ_σ.
* (3f): 8|V|/ϱ_0² = ½(16/ϱ_0²)|V| explains κ_*². On the support of φ we have R_g ≥ −κ_σ². The far part of W enters only through its area. 48√2/80 = 0.84853, sum 3+0.8485+o(1) ≤ 4.
* Role of δ': for fixed δ' the function φ is fixed, then h → 0, then δ' → 0. This gives ½G'' ≥ (1/8−δ'/4)x for every δ', so G'' ≥ x/4. The bound Q ≤ 4x is an upper bound only, which is the direction needed.
* (3g): a monotone function grows at least by the integral of its a.e. derivative, so jumps of G' help. 23/16 > √0.95.

### Step 4
* No topology is used: only χ ≤ 1 for components with boundary, and (h2) on the sphere S_σ.
* (4a)-(4d): all inequalities have the right direction. (4c): −(1−δ')xh²+½xh² = −(½−δ')xh², so −g'' ≥ (1−2δ')x for every δ' > 0. (h5) enters as ½κ_*²A_0 ≤ 1/160.
* Final numbers: ∫s ≤ 0.1802A_0 against ≥ 0.274A_0. The margin is comfortable.

### Section 4.4
* Scaling: R' = r²R and dist' = dist/r give κ = c_εr^{-2}, ϱ_0 = r²/c_ε. So κ_*²A_0 ≤ 17c_ε²C_ε = 17/1360 = 1/80, and ϱ_0/√A_0 ≥ √1360 = 36.9.
* (h1), (h2) depend only on the prescribed data, so the threshold for r is uniform in X.
* Disconnected T: [E1, Theorem 1.1] asks only for a bounded open Ω with embedded C² boundary ∂_1Ω ⊔ ∂_2Ω; it does not ask that ∂_2Ω be connected (checked in the source). So Lemma 4.3(a) applies to U = X∖E_0, and rule (b) of Section 0 forbids disconnected horizons too.

### Section 4.1
* The definition of 𝒜_r(c) is exactly what 4.4 uses.
* The exteriors of Theorem 2.1 lie in 𝒜_r(c(r)): K = O(1) in the original units on the whole exterior, so the DEC gives R ≥ −(2/3)(tr K)² ≥ −C ≥ −c(r)²r^{-6}. Spheres separate in R³∖B. Correct.
* **"What is not covered" is the exact complement, as a statement about sequences.** Suppose m(X_r) < (1−ε)m_*r³ along a sequence, for some ε ∈ (0,1/4). By (ii) only finitely many members lie in ℬ_r(Λ), for each fixed Λ: this is (α). By (i) only finitely many lie in 𝒜_r(c_ε): this is (β) with c = c_ε.
  Conversely, (β) says that X_r ∉ 𝒜_r(c_ε) for every ε with c_ε ≤ c, and such ε exist since c_ε → 0.
* I found no statement there that is stronger than what is proved, for the reading of rule (b) adopted in Section 0. For the other reading see C3.

## 3. What I checked by computer

My scripts are in `reviews/local_checks_prop/`. They use none of the author's code. Each ran on one core in under 10 s, exit code 0.

| script | what it tests | result |
|---|---|---|
| `p1_constants_exact.py` | all constants of Steps 3, 4 and 4.4 in exact rational arithmetic | all hold; c_ε = 2.88·10^{-14}/m_* for ε = 0.1, J = 0, as L22 says |
| `p2_second_variation_cutoff.py` | (4.6), (4.7) for non-constant φ on walls of prescribed shape, in a metric built around the wall | 6 cases, relative error < 1e-7. Three use the cut-off on thin walls; in two of these the wall leaves X(ϱ_0) and R goes down to −5·10⁴ and −1.6·10⁴ beyond ϱ_0, with no effect on F'' |
| `p3_cutoff_by_distance.py` | the statement of Lemma 4.5 by another proof (C7) | 400 surfaces of revolution: max J ϱ_0²/|V| = 4.46; 14 metrics without symmetry: 0.47 (the lemma allows 8) |
| `p4_contact_attempts.py` | search for contact | Section 5 |

The author's `check_contact.py`, `check_second_variation.py`, `check_cutoff.py` also exit with 0.

## 4. Findings

### (A) none
### (B) none

### (C) presentation

**C1. The Proposition states less than 4.4 uses.** L74: "Then A_0 is the area of a smooth closed minimal surface in int X that separates S from infinity." L258 uses "T = ∂E_0" and "U = X∖E_0", which exist only inside the proof. Replace L74 by:
> Then A_0 = |∂E_0| for a compact set E_0 ⊂ X that contains a neighbourhood of S; X∖E_0 is connected, and T = ∂E_0 is a smooth closed minimal surface in int X, possibly disconnected.

**C2. Order of choices in the parity argument.** L198: "So every loop in int X_σ meets it, and hence also V, an even number of times." For a fixed push this is not literally true: a loop can pass between S_σ and the pushed copy of Δ and meet the sphere there without meeting V. Replace by:
> Given a loop in int X_σ transversal to V, push Δ so little that the loop meets the sphere only in V (the loop has positive distance from S_σ). As the sphere separates X_σ, the number of intersection points is even.

**C3. Scope for the second reading of rule (b).** L22 treats the reading "connected surfaces only" by adding H_1(X;Z_2) = 0 to both classes. L34-L38 do not mention this. For that reading exteriors with H_1(X;Z_2) ≠ 0 are not covered either, so the lists in (α), (β) are incomplete, and the uncovered set is no longer described by the geometry at distance O(r³) alone, as L38 says. Add after L38:
> If rule (b) is read for connected surfaces only, exteriors with H_1(X;Z_2) ≠ 0 are not covered either, wherever this topology is located.

The same clause belongs in Remark 1 of Section 4.6.

**C4. Monotonicity of the classes is used but not said.** L29 "(in (2) c(r) ≤ c_ε for small r)" needs 𝒜_r(c) ⊂ 𝒜_r(c') for c ≤ c'. The exactness of (β) needs it too. Add after L12: "Both classes grow with their parameter."

**C5. Where the bound on R is needed in Corollary 4.2(2).** The set {dist < r³/c(r)} has rescaled width r²/c(r), which can tend to infinity (for example c(r) = r^{5/2}). So L31 needs the bound on all of X_{r,ε}, not only on {1 ≤ s ≤ 2}. The text has this in the words "with decay for s ≥ 3/2"; clearer: "on all of X_{r,ε}".

**C6. Small wording.** L98-L99: "for small σ" includes √σ < min(σ_0,ϱ_0), which is what makes the diffeomorphism argument work; say so, and write "smoothly embedded". L224: "on all of (η_0,η_1)" should be "at every point of (η_0,η_1) where G is differentiable".

**C7. Optional: a shorter proof of Lemma 4.5 with a better constant.** Let ϱ be the inner distance to ∂_1V (so f ≤ ϱ) and φ := cos(πϱ/(2ϱ_0)) for ϱ < ϱ_0, φ := 0 elsewhere. Then φ = 1 on ∂_1V, so δ' is not needed. For B_t := {ϱ < t} and L(t) := length{ϱ = t}, the classical inequality of Fiala and Hartman reads
L' ≤ 2πχ(B_t) − ∫_{B_t}K − ∮_{∂_1V}k_g, with downward jumps only. For t < max ϱ every component of B_t meets both ∂_1V and {ϱ = t}, so χ(B_t) ≤ 0. Two integrations by parts give J_V(φ) ≤ (π²/4ϱ_0²)∫(2cos²−sin²)(πt/2ϱ_0)L(t)dt ≤ (π²/2)|V|/ϱ_0².
For ∂_2V ≠ ∅ double V across ∂_2V and approximate the metric. This would allow κ_*² = κ²+π²/ϱ_0² and c_ε = (870C_ε)^{-1/2}. *Status:* sketch, tested in `p3`; I quote the length inequality from memory and did not open a source for it. I mention it mainly because it confirms the lemma independently.

**C8. Optional: (h3) is needed for fewer spheres.** By (4.8) a cap has area ≤ 2ηs+δ_σ ≤ A_0/200+o(1). So (h3) is used only for spheres that consist, up to a small push, of a disc of S and a disc of area ≤ A_0/100 in X(ϱ_0). The class 𝒜_r(c) could be enlarged accordingly.

*Outside my object:* `README.md`, `status.json` and `solution/novelty.md` still describe the old class A (H_1 = 0 and a global bound on tr K). They should be brought in line with L11 and L34-L38.

## 5. Attempts at a counterexample

None succeeded. In each case I can say why.

1. **Very negative R just outside X(ϱ_0).** S and T have to separate somewhere near the contact set, and while they are close, every point between them is at tiny distance from S. In the model `p4`(ii) (R ≥ 0 up to distance 36√A_0, then curvature −m² with m up to 10⁴/√A_0) the separation of S and T over a disc of area A_0 is 7.6·10^{-6}√A_0, so the far region is never felt.
   In the proof it enters only through areas (Lemma 4.5 and (4.5)).
2. **Very negative R next to S.** Here contact does occur in a local model, `p4`(i): T calibrated and minimal, S below it, touching at one point, (h1) and (h2) satisfied (ratio 0.875). It needs κ²A_0 ≈ 2·10³, about 1.7·10⁵ times the bound in (h5). So some bound as in (h4) near S is needed, but the constant is far from critical. (I did not complete the model to an asymptotically flat manifold.)
3. **A non-separating sphere just outside X(ϱ_0).** Then T can have a second component, for example the mouth of a handle, reached from S only through walls that leave X(ϱ_0). Such a wall V may be a disc with V∪Δ non-separating. It is not a cap, it needs no pocket argument, and its test function has no 2π. The growth estimate (4.9) holds for it, so contact is still excluded.
4. **A tiny component T_2 of T inside X(ϱ_0) that touches S.** If a sphere V∪Δ in X(ϱ_0) encloses T_2 but not all of T, it does not separate X, which (h3) forbids. I know no contact example with (h3) violated near S either, so I cannot say whether (h3) is necessary.
5. **Curved T.** With R ≥ −κ² the separation w satisfies Δw ≤ (K_T+½κ²)w+H_S to first order. K_T > 0 could make w grow, but (h2) limits it: over 3000 admissible profiles and the extremal cone, w ≤ 1.0·10^{-5}√A_0 (`p4`(iii)).
6. **Does the proof prove too much?** No. It breaks down at the right places in the known contact examples: a balloon behind a neck of S at (3e) and (4.11), where (h2) is used; large H_S√A_0 at (3g), where the interval of η becomes too short; strongly negative R near S at the second term of (3f).

## 6. Limits of this review

* Not reviewed: Lemma 4.3, the proof of Lemma 4.5 as printed, Theorem 4.1(ii), Section 4.5, Remarks 2 and 4 of Section 4.6.
* `p2` is axisymmetric. `p4` consists of models and a linearisation; it is evidence, not proof.
* Rules: I wrote only in `reviews/`, with one exception: two text files with the output of the author's scripts in `/tmp`, which I deleted. No internet access was used.
