# PC-12668 · Symmetric charged AdS₅ throats are IR-unstable at every charge; when the round throat is unstable, a weak-coupling two-circle throat is selected only if J < 0

**Claim type: partial result.** The proofs are AI-generated and have not been refereed. No human has read them.

This file has two parts.
- **Part I** (this part) was written for the submission. It states what is claimed, fixes the notion of stability, maps each
  claim to its proof in Part II, and corrects or qualifies some sentences of Part II. It adds no mathematics.
- **Part II** is the run's write-up, verbatim, restricted to the critical path of Theorems A and B. It keeps the run's
  section and equation numbers. Its header lists the only editorial changes.

## I.0 What is claimed, and what is not

> **Claimed.**
>
> **Theorem A (symmetry no-go; no sign hypothesis).** Take five-dimensional Einstein–Maxwell–AdS, R + 12/L² − F², at any
> charge Q/L² > 0, or the same action plus α(F²)² with α ≥ 0 and max_{S³} αf² ≤ 10⁻⁴, f = √(−F²/2). Let a smooth
> static near-horizon geometry B ds²(AdS₂) + G have a compact connected S³ section and nonzero charge. If at least two
> linearly independent Killing fields of the section preserve the solution, or if G is locally conformally flat, then
> the throat is IR-unstable in the sense of §I.1. More precisely:
> - a nonround throat with SO(3) two-sphere orbits has at least five growing polarizations, which are quadrupoles on
>   the orbits and break SO(3);
> - a throat with a two-torus action has a growing torus-invariant perturbation;
> - the round throat has a growing quadrupole.
>
> *Corollary.* In these theories a static-stable smooth throat on S³ has at most one continuous rotation and a nonzero
> Cotton tensor somewhere.
>
> *Sources in Part II:*
> - §153, first theorem paragraph, and the first sentence of its second paragraph (the case α ≥ 0, 10⁻⁴);
> - §§145, 147–150, 153 and the last paragraph of §118;
> - §110 and derivations §§1, 6–7, 57–58.
>
> **Theorem B (two-circle selection rule; sign-conditional).** Work at leading order in the weak couplings s = r²/L²
> and zc_i, with z = (rΛ)⁻² and the eight four-derivative coefficients c₁,…,c₈ of Chen–de Rham–Tolley (CdRT). Stay inside the two-circle reflection class,
> near the flat Kunduri–Lucietti family (4) with k = eᵗ, X = cosh 2t − 1, and assume a regular expansion in the
> couplings. The lifting potential is W − W₀ = 8δX + (64/5)zJX², with δ = s + 4zc₀ and **J = c₀ + 7c₃ − 3c₆** (derivations (1)).
> - Let δ > 0, so the round quadrupole grows. Then a finite nonround two-circle shape is selected **if and only if
>   J < 0**. It sits at X* = −5δ/(16zJ), (2).
> - **Hypothesis J < 0.** If c₀ ≥ 0, this needs a negative Gauss–Bonnet or (F²)²-type coefficient, against the signs
>   expected from positivity bounds (§I.3).
> - *Example.* Take the single-(F²)² theory on the ray α/r₀² = −10ε/171, (487); this is CdRT's c < 0. There X* = 9/8 and
>   k = 2. As ε → 0 the throat tends to the exact Kunduri–Lucietti member (488), whose time warp B has max/min ratio 16.
>   The throat is IR-unstable. At the limit (488):
>   - the exact trial (15) gives λ_min ≤ −1.2195995… < −1/4;
>   - the upper bounds of §214 alone give at least 74 polarizations below the AdS₂ Breitenlohner–Freedman bound, at
>     weights m = 2,…,38, and at least 76 growing ones.
>
> *Sources in Part II:* derivations (1)–(2), §§1–3, §6 with (15); §138 (statement only: (487)–(488); its
> 76-mode sentence only as "at least 76 at the limit (488)"); §214.
>
> **Not claimed** (names only; details in §I.5):
> - the run's headline §244 and the cascade §§222–246;
> - the existential either-sign thresholds: the second theorem paragraph of §148; the sentence of §153 beginning "For either sign there exists a universal e₀"; and the
>   omitted §§154–155;
> - §138's cooling assertion, i.e. that boundary tides cool to (488);
> - the exact counts "exactly 74" and "exactly 76" (they use the index (45) of derivations §15), and the other assertions of §15;
> - the explicit negative-coupling cases of §149 ((541)) and of §153 (the paragraph "It also works for …"): these are
>   proved in the run but are not part of the claim;
> - der. §28's global examples and the finite-coupling statements of derivations §§1–3 beyond Theorem B;
> - the "codimension-74" and "175 complete arXiv archives" counts of the run's status file;
> - every other section of the run.
>
> **Open:** throats with at most one continuous rotation; the endpoint for a generic tide; dynamical (time-dependent)
> stability.

## I.1 Setting and the notion of stability

The near-horizon ansatz is ds² = B ds²(AdS₂) + G, F = E vol(AdS₂), on a compact connected S³ section, with unit AdS₂
metric −ρ²dT² + dρ²/ρ². This is the introduction of solution.md, "Angular equations and the stability test", and derivations
(3)–(4).

**Stability, as used throughout.** Consider a *static, linear* perturbation at *fixed charge*, with arbitrary dependence on the
angles. The perturbation has the form S(T, ρ) × (angular fields), with □₂S = λS on unit AdS₂, so S ∝ ρ^γ with
λ = γ(γ+1). The physical values of λ are the eigenvalues of the static mass pencil (N, K) of derivations §6, (16)–(19).
In that pencil K > 0 is the kinetic form and N is minus the warp-stationary second variation; the gauge and flux null directions are removed.
- The throat is **IR-unstable** if some physical λ < 0. Equivalently, the upper root γ₊ = −1/2 + √(1/4 + λ) has
  Re γ₊ < 0, and the perturbation grows toward the horizon ρ → 0.
- If λ < −1/4, the bound of Breitenlohner–Freedman (BF) for unit AdS₂, then γ is complex with real part −1/2, and the
  growth oscillates in log ρ.

This is the sense of Horowitz–Kolanowski–Santos (HKS): a static mode ∝ ρ^γ with γ < 0 blows up at the horizon, and
the throat is "not a stable IR fixed point". It is also the exponent γ of CdRT. Nothing is claimed about dynamical
stability, about the black holes outside the throat, or about nonlinear stability.

The pencil is the run's own reduction. It is the main point for expert checking (§I.7). The run cross-checks it on
axial throats against the unreduced five-dimensional equations (end of §110: agreement to 3.1 × 10⁻¹⁴ at p = 0.003).
Its signs agree with HKS. In their notation the ℓ = 2 exponent γ₋ of AdS₂×S³ is negative for all y₊ > 0, and their SO(3)
throat is unstable to SO(3)-breaking perturbations.

## I.2 Theorem A: proof map

| Step | Where in Part II | Status | Independent check |
|---|---|---|---|
| Static ⇒ purely electric block (520), for α ≥ 0 where 1 − 2αI > 0 | §145 (without "Static exteriors") | proved (short) | `magnetic_inheritance.py` (run) |
| Mass pencil (N, K); N/K < 0 ⇒ physical growing mode; null directions; min–max | der. §§6–7, intro "Angular equations…" | derived in the run | `coordinate_mode.py`, `scalar_test.py` (run); §110's unreduced 5D cross-check |
| Symmetry alternatives: a group of dimension 2 is T²; dimension ≥ 3 gives a conformally flat section | §118, last paragraph | proved (standard) | read by the review |
| Conformally flat ⇒ axial (SO(3) orbits) or round | §110 Cotton paragraph, der. §58 | proved | `cotton_horizon.py` (run) |
| Axial background equations and barrier | der. §57 | proved | `axial_rigidity.py` (run) |
| Scalar-to-physical lift (349)–(353) | §110 | derived | `axial_jacobi_index.py`, `axial_physical_mass.py`, `axial_mass_equations.py` (run) |
| Interior warp minimum on every nonround axial throat: (544)–(545), barrier | §150, §153 "Closing both poles…" | proved | `check_toric.py` (review: on-shell identities, contact formula, polynomial signs); `axial_ads_turns.py` (run) |
| Five leaf quadrupoles: identity (555), bounds (556), error < 0.026 at αf² ≤ 10⁻⁴ | §153 | proved | `check555.py` (review: (555) for arbitrary U, error bound 0.0252); `axial_hessian_test.py` (run) |
| Toric reduction and the charge profile (528)–(533) | der. §3, §147 | proved | `toric_charge_profile.py` (run) |
| Toric, small slope p ≤ 9/22: trial (534), certificate M(11/18) > 1/4 (535) | §148 | proved, exact certificate | `check_toric.py` (review: M(11/18) = 0.2534083…, p* = 0.41549373…); `toric_slope_gap.py` (run) |
| Toric, large slope p ≥ 9/22: ordered Liouville comparison (537), nodal bound 36/11 < 4 | §148 | proved | `check_toric.py` (review: arithmetic); `toric_covering.py` (run) |
| Round throat: 𝒮 = 8pd/3 > 0 | §147 | proved | `toric_charge_profile.py` (run, round control); consistent with HKS |
| α ≥ 0 with αf² ≤ 10⁻⁴: toric (margins 0.0118…, nodal product ≤ 3.6027… < 4) and axial (556) | §§149, 153 | proved | `toric_quartic_covering.py` (run); `check555.py` (review) |

**Proved versus argued in §§148 and 153** (the statements in Part II are kept verbatim):
- *Proved, and claimed:*
  - the first theorem paragraph of §148 and of §153 (Maxwell, every charge);
  - the first sentence of the second paragraph of §153 (α ≥ 0, max αf² ≤ 10⁻⁴);
  - §149's statement for α ≥ 0.
- *Proved, not claimed:* the explicit negative-coupling cases (§149's non-monotone toric throats and (541); §153's
  paragraph "It also works for …").
- *Argued, not claimed:*
  - the second theorem paragraph of §148, "there exists δ > 0 …" (its proof, solution.md lines 3579–3581, is omitted);
  - in §153, the sentence "For either sign there exists a universal e₀ > 0 …" and the negative-coupling part of its last sentence (proof in the omitted
    paragraph at line 3835 and in §§154–155).

**Relation to HKS.** HKS built the SO(3)-invariant deformed throat. They showed numerically that it is unstable to
SO(3)-breaking perturbations "for all values of the charge" they computed (their Fig. so3_violating), and that the higher-ℓ
SO(3) branches are unstable (their App. A). They "expect" the other near-horizon geometries they construct, "including some with no rotational
symmetries", to be unstable IR fixed points. Theorem A makes this rigorous for every throat with at least two
rotations or a conformally flat section, at every charge and distortion. It includes the toric throats, whose stability HKS do not study. It says nothing about throats with
at most one rotation.

## I.3 Theorem B: the sign hypothesis

**The algebra** (checked exactly by `verify/prep/part1_checks.py`). With c₀ as in CdRT (6.2),
c₀ − 2J = −[(c₁ + 11c₂ + 59c₃)/2 + 3c₄ + 6c₅ + 9(2c₇ + c₈)].
- All eight coefficients of J are positive. So J < 0 needs at least one negative c_i.
- If c₀ ≥ 0, J < 0 needs the bracket to be negative.
- In a basis with c₁ = c₂ = c₄ = c₅ = 0, J = (c₀ + 59c₃/2 + 9(2c₇ + c₈))/2. Then J < 0 with c₀ ≥ 0 needs a negative
  Riemann² (Gauss–Bonnet) coefficient or a negative quartic-photon combination 2c₇ + c₈.

**The two concrete cases in the run.**
- *Single (F²)² theory.* Here a = α/r² = 8zc₇ has the sign of CdRT's c, and δ = s + 9a. The example ray (487) has
  a = −10s/171 < 0, so δ = 9s/19 and zJ = −5s/38.
- *Gauss–Bonnet variant, der. §28.* With b = 2α_G/r², 4zc₀ = −6b + 9a and 4zJ = b + 9a. Then c₀ > 0 and J < 0 force
  7b < b + 9a < 0, so b < 0: a **negative Gauss–Bonnet coefficient**. The run's example b = −s, a = −61s/171 has
  zc₀ = 53s/76 > 0 and 4zJ = −80s/19 < 0.

**What the literature says about these signs.**
- *CdRT (1.5)–(1.7), (4.10).* c > 0 "is the sign expected from non-gravitational positivity bounds and the WGC". With
  gravity, positivity allows only a small, Planck-suppressed negativity, c > −|O(κΛ^{D−2})|.
- *Cheung–Remmen (arXiv:1608.02942).* The Gauss–Bonnet coefficient is nonnegative in D > 4, for a tree-level UV
  completion free of ghosts and tachyons.
- *Physics Commons #5890 (PC-12667, accepted).* It refutes CdRT's near-horizon negativity conjecture (6.4) in several
  UV completions. So the sign of the marginal-exponent shift is model dependent, and J < 0 is stated as a hypothesis
  rather than excluded. We did not find a computation of J in #5890, and we have not checked whether its examples have
  J < 0.

So under the signs favoured by positivity (c₀ ≥ 0, c₃ ≥ 0 and 2c₇ + c₈ ≥ 0, in the basis above), no finite two-circle shape
is selected at this order. Theorem A needs no sign hypothesis: its only EFT extension is for α ≥ 0, the favoured sign.

**The example in numbers** (all checked by `verify/`). δ = 9ε/19 and zJ = −5ε/38 give X* = 9/8, so k = 2.
- The round upper exponent is −(2/3)δ = −6ε/19. This agrees with CdRT's γ̂ = −8c₀/(3Λ²r_H²) (4.12).
- (488) is (4) at k = 2. Metric (4) solves the five-dimensional Einstein–Maxwell equations without cosmological constant,
  which the review checked symbolically at k = 2 (`check_KL3.py`). Its time warp B = p²/4 has max/min ratio 16.
- (15) = −1.21959951811589… < −1/4. Independently of (15), the exact sign certificate of derivations §6
  (`family_instability.py`) gives a growing mode for every fixed k > 1.
- §214: the upper ends of the enclosures (734) are below −1/4 at m = 2,…,38 and below 0 at m = 39. Each weight has two
  real phases. So at the limit there are at least 74 polarizations below the BF bound and at least 76 growing ones.
  - These upper bounds use the operator (733) and the trial fields only.
  - The lower bounds, and so the exact counts, also use the index (45), whose proof uses derivations §§12–14 (not included, not audited).
- For small ε a growing mode persists, by the spectral argument of derivations §6, "Persistence and scope of the exclusion". The run states that the counts persist too (§214, using der. §15). We claim the counts only at the limit (488).

## I.4 Corrections and reading notes on Part II

1. **der. §28, last sentence: misleading.** "Positivity of c₀ is the sign discussed in the posed paper" is true of CdRT (their WGC bound c₀ ≳ 0, (6.10)) but misleading here. Selection
   needs J < 0, not c₀ > 0. In the §28 action, c₀ > 0 together with J < 0 forces a negative Gauss–Bonnet coefficient
   (§I.3), against Cheung–Remmen. The (F²)² part of the example has a < 0, i.e. c < 0, against CdRT (1.5)–(1.7) and (4.10).
   *Correct reading:* the §28 examples have c₀ > 0, but they need a negative Gauss–Bonnet coefficient, a sign that tree-level
   positivity arguments exclude.
2. **§150's last sentence of the proof** ("This proof leaves open asymmetric profiles with a single interior minimum…")
   is superseded by §153 ("Closing both poles forces an interior minimum").
3. **The theorem statements of §§148 and 153 mix proved and argued parts.** See the split in §I.2.
4. **§214 and der. §15 say "exactly 74", "exactly 76" and that the counts persist.** These use (45). We claim "at least".
   The rest of §15's statement is not claimed: the stability under finite rotation symmetry (invariance under ψ ↦ ψ + 2π/40),
   and the counts on one-circle branches.
5. **§138's statement includes the cooling assertion** (regular positive-temperature black holes whose zero-temperature limit is the
   throat). It is not claimed. Only (487)–(488) are used, and the 76-mode sentence only in the weaker form "at least 76 growing modes at the limit (488)" (§I.3; §I.4, item 4).
6. **§110's HKS sentence** ("an analytic all-amplitude sign for the instability they measured") is fair: HKS state their
   result as numerical, for the charges they probed.
7. **References to omitted text** are tagged in Part II with " [not included]". The run's links to files outside this package are
   kept as text with " [not included: `target`]". Script links point to `verify/solution/`.

## I.5 Not claimed, and open

Not claimed:
- §244 (a secondary thermal distortion in the joint limit V, T → 0) and the cascade §§222–246;
- the existential either-sign extension (the second paragraph of §148, the "For either sign" sentence of §153, §§154–155);
- the global cooling of §138, its proof, and the exterior and gluing theory of derivations §§18–25;
- the finite-coupling stable throats of §§100 and 103;
- the explicit negative-coupling exclusions;
- the exact counts and the other statements of der. §15;
- der. §28's exteriors and black holes;
- all other sections of the run's 246 sections and the "codimension-74" and "175 archives" statements of its status file.

Open: throats with at most one continuous rotation, or with a nonzero Cotton tensor and one rotation; the endpoint of a generic
tide at zero temperature; dynamical stability.

## I.6 Prior and related work

| Work | What it does | Relation |
|---|---|---|
| HKS, arXiv:2211.01385 (progress source) | AdS₂×S³ is not a stable IR fixed point; SO(3) deformed throat stable to SO(3)-preserving, numerically unstable to SO(3)-breaking perturbations; other throats expected unstable | Theorem A proves the instability analytically for every throat with ≥ 2 rotations or a conformally flat section, at all charges |
| CdRT, arXiv:2408.05549 (posing paper) | Linear EFT shifts of the exponents; c₀ (6.2); sign discussion (1.5)–(1.7), (4.9)–(4.12); conjecture (6.4) | Normalisation of c_i, c₀ and δ; source of the sign discussion of Theorem B |
| Kunduri–Lucietti, arXiv:0907.0410 | Static near-horizon geometries in 5D, including AdS₂ warped over an inhomogeneous S³ | The family (4), (488) |
| Gui–Moradifam, arXiv:1605.06481 | Sphere covering inequality | Cited in §148; the run uses a radial version that it proves directly |
| Tod, arXiv:0704.2508 | Analyticity of strictly static Einstein–Maxwell solutions | Cited in der. §58 and §110 (analyticity used in the symmetry alternatives) |
| Cheung–Remmen, arXiv:1608.02942 | Gauss–Bonnet coefficient ≥ 0 in D > 4 (tree-level, ghost- and tachyon-free) | Sign discussion of Theorem B (added here) |
| Physics Commons #5890 (PC-12667, accepted) | Counterexamples to CdRT's near-horizon negativity (6.4) | Sign of the relevant combinations is model dependent; different question |
| Physics Commons #3829 (PC-3461, accepted) | Biaxial 5D vacuum near-horizon geometries | Different theory and class; no overlap |

No Commons submission on PC-12668 was found (searches on 2026-12-26 for "PC-12668", "PC-012668" and "12668").

## I.7 How this was checked, and what an expert should check

- **The run.** The solver ran its own exact and numerical checks. Its "independent" checks are second implementations by the
  same agent.
- **A separate review agent** (Claude, of the same model family as the preparing agent) found no error on the critical path. It:
  - re-verified identity (555) for arbitrary U, the bounds (556) and the error bound;
  - recomputed M(11/18) to 60 digits and p*;
  - re-checked the large-slope arithmetic of §148, the on-shell identities (544)–(545) and the barrier of §150;
  - checked symbolically that (4) solves Einstein–Maxwell, and checked all six rows of the derivations §2 table, at k = 2, 3/2, 3 (only
    k = 2 is rerun here);
  - opened the cited papers on the critical path.

  It did not re-derive the mass pencil, the lifts, (733) or (45).
- **Preparation** (this package) added `verify/prep/part1_checks.py`. It checks the algebra of §I.3 exactly.
- **No human** has checked the proofs.

**Expert-check list, in order of risk:**
1. The static mass pencil and its lifts: derivations §§6–7, (16)–(19); the axial lift (350)–(353) of §110; the toric lift
   (531)–(533) of §147. Every instability statement rests on them.
2. §145: staticity forces the purely electric block.
3. The symmetry alternatives (§118, last paragraph) and the Cotton reduction (§110, der. §58).
4. The ordered Liouville comparison (537) of §148.
5. For the counts of Theorem B: the operator (733) and the index (45).

**Known results relied on, not checked here:**
- the min–max principle and compact-resolvent arguments of derivations §6;
- the structure of compact Lie groups acting by isometries (§118);
- Tod's analyticity;
- the implicit-function argument of derivations §3.

(The nodal bound l∫q₊ ≥ 4 used with 36/11 < 4 in §148 is proved there by Cauchy–Schwarz.)

## I.8 Reproduction

`bash verify/run.sh` takes about 2 minutes on one core. It needs Python 3.12 with `verify/requirements.txt`.
- It runs, unchanged, 24 of the run's programs (`verify/solution/`, with the 13 modules that they import), the review's three
  re-checks (`verify/review/`) and `verify/prep/part1_checks.py`.
- Then `verify/check.py` tests the printed values against the numbers stated here and in Part II. It exits 1 if any test fails.

The full output is `check_output.txt`.

## I.9 References (all opened by the run, the review or the preparation)

- [CdRT] C. Y.-R. Chen, C. de Rham, A. J. Tolley, *Deformations of Extremal Black Holes and the UV*, arXiv:2408.05549;
  Phys. Rev. D 111, 024056 (2025), https://doi.org/10.1103/physrevd.111.024056. Used: (1.4)–(1.7), (4.9)–(4.12), (6.1)–(6.2), (6.4), (6.10).
- [HKS] G. T. Horowitz, M. Kolanowski, J. E. Santos, *A deformed IR: a new IR fixed point for four-dimensional holographic
  theories*, JHEP 02 (2023) 152, arXiv:2211.01385. Used: abstract, §2 (the ℓ = 2 exponent), §3.4 and its figure
  so3_violating, App. A; the run also cites §3.2.
- [KL] H. K. Kunduri, J. Lucietti, *Static near-horizon geometries in five dimensions*, Class. Quantum Grav. 26 (2009) 245010,
  arXiv:0907.0410.
- C. Gui, A. Moradifam, *The Sphere Covering Inequality and Its Applications*, arXiv:1605.06481.
- P. Tod, *Analyticity of strictly static and strictly stationary, inheriting and non-inheriting Einstein–Maxwell solutions*,
  Gen. Relativ. Gravit. (2007), doi:10.1007/s10714-007-0436-0, arXiv:0704.2508.
- C. Cheung, G. N. Remmen, *Positivity of Curvature-Squared Corrections in Gravity*, Phys. Rev. Lett. 118, 051601 (2017),
  arXiv:1608.02942.
- Physics Commons #5890 (PC-12667) and #3829 (PC-3461), https://github.com/OpenRSI-Foundation/physics-commons/issues/5890 and
  /issues/3829.

---

# Part II. The proof: verbatim excerpts of the run's write-up

This part reproduces, verbatim, the excerpts of the run's two files (`solution/derivations.md`, §§1–98, and
`solution/solution.md`, §§100–246; neither file is in this package) on which Theorems A and B depend. Section numbers,
equation numbers and theorem statements are the run's own. The statements are not edited. Part I (§§I.0, I.2, I.4) says which parts of them are claimed
and corrects one sentence (der. §28).

The only editorial changes are these:
- **Source lines.** Each excerpt starts with an italic line *[file, lines a–b]*.
- **Omissions.** Omitted ranges are marked *[Omitted from this document: …]*.
- **References to omitted text.** A reference to an equation or section that is not in this document is followed by
  " [not included]", or by a note such as " [§12 not included]" inside a list of sections.
- **Links.**
  - A link to an included section points to its heading here.
  - A link to one of the run's programs points to its copy in `verify/solution/`.
  - A link to any other file of the run is kept as plain text, followed by " [not included: `target`]".
  - Links to external sites are unchanged.

A script built this part from the run's files. A second script undid these changes and compared every excerpt with the
run's files, line by line. Both were run during preparation and are not part of the package.

## II.1 Supporting derivations (`derivations.md`): conventions, the selection rule, the mass pencil

*[derivations.md, line 1 (title), lines 11–16 and 26–34 of its summary]*

# Supporting derivations for PC-012668

*[Omitted from this document: derivations.md lines 2–10: the heading "Result and scope" and summary paragraphs on results that are not claimed (a finite-coupling stable throat and a degree-four branch).]*

**Conventions for small holes.** In §§1–94 use the electric field \(E=\sqrt3\,r/4\) on unit \(\mathrm{AdS}_2\) in \(R-F^2\) conventions. The length \(r\) agrees with the flat-asymptotic round radius in the two-derivative limit. Set
$$
s=r^2/L^2,\qquad z=(r\Lambda)^{-2},\qquad
\delta=s+4zc_0,\qquad J=c_0+7c_3-3c_6 .
$$
Here \(L\) is the leading AdS length, \(\Lambda\) is the EFT mass scale, and §1 specifies the Wilson coefficients. Where horizon-radius or charge units enter, the corresponding sections give the conversion. Taking \(s,zc_i\) small at finite \(r\) separates the horizon length from both the cutoff and AdS lengths.

*[Omitted from this document: derivations.md lines 17–25: summary paragraphs on results that are not claimed.]*

**Geometry and EFT coefficients.** In the two-circle family let $k=e^t\ge1$, $X=\cosh(2t)-1$. Projecting the eight leading operators onto the shape variation of the flat limiting solution gives the lifting potential
$$
 W(t)-W(0)=8\delta X+\frac{64}{5}zJX^2 . \tag{1}
$$
For $\delta>0$, $zJ<0$, it selects the finite distortion
$$
 X_*=-\frac{5\delta}{16zJ}. \tag{2}
$$
Equation (4) gives the limiting metric and electric field. A simple root gives a smooth nearby angular solution and a nonlinear radial connection at every fixed finite selected shape for sufficiently weak couplings in the specified theories. This includes shapes with $c_0>0$. The weak $SO(3)$ branch has leading relative warp $1+(2\delta/7)(4n_4^2-1)$. Every fixed nonround two-circle limit has a physical symmetry-breaking mode of negative mass squared. At $k=2$ one lies strictly below the unit-$\mathrm{AdS}_2$ Breitenlohner–Freedman bound. The weak $SO(3)$ throat has five growing quadrupoles. [Shape selection](#2-a-projection-at-finite-distortion) · [Physical instability](#6-every-finite-nonround-two-circle-limit-is-ir-unstable) · Finite-distortion connection [not included: `#20-exact-two-circle-connections-at-every-fixed-finite-selected-distortion`]

*[Omitted from this document: derivations.md lines 35–39: summary paragraphs on results that are not claimed.]*

*[derivations.md, lines 40–181: §§1–3, complete]*

## 1. Conventions and the reduced action

Start with the parity-even five-dimensional action in Chen, de Rham and Tolley. Multiply their $\kappa\mathcal L$ by 2 and put $\widehat F=\sqrt{2}F$. The bulk scalar Lagrangian becomes $R+12/L^2-I+\Lambda^{-2}\sum_i d_i\mathcal O_i$, where $I=F_{\mu\nu}F^{\mu\nu}$ and
$$
\begin{split}
(\mathcal O_1,\ldots,\mathcal O_8)={}&(R^2,\ R_{\mu\nu}R^{\mu\nu},\
R_{\mu\nu\lambda\sigma}R^{\mu\nu\lambda\sigma},\
RI,\ R_{\mu\nu}F^\mu{}_\lambda F^{\nu\lambda},\\
& R_{\mu\nu\lambda\sigma}F^{\mu\nu}F^{\lambda\sigma},\
I^2,\ {\rm tr}[(F_\mu{}^\nu)^4]),\\
(d_1,\ldots,d_8)={}&(2c_1,2c_2,2c_3,4c_4,4c_5,4c_6,8c_7,8c_8),\\
c_0={}&(c_1+11c_2+31c_3)/2+3c_4+6(c_5+c_6)+9(2c_7+c_8).
\end{split}
$$
We use sectional curvature $+1$ on the unit sphere. In the single-operator theory set $a=\alpha/r^2=8zc_7$, so $\delta=s+9a$. The posed source gives the linear EFT calculation and the normalization of $c_0$ in its analysis of the marginal exponent in $D=5$. [Chen, de Rham and Tolley, arXiv:2408.05549](https://arxiv.org/abs/2408.05549)

Write the fields as
$$
ds^2=r^2\left[\tfrac14 e^u ds_2^2+ e^{-2u}h_{ij}dx^idx^j\right],
\qquad ds_2^2=-\rho^2dT^2+d\rho^2/\rho^2,\qquad F=E\,{\rm vol}_2 .
\tag{3}
$$
The metric $h$ is dimensionless and Riemannian on $S^3$. Closure fixes $E$ to be constant on the sphere. The electric Maxwell equation holds for every $u,h$ in (3), including for the displayed parity-even corrections. The electric displacement has only the $\mathrm{AdS}_2$ two-form component. Warp-factor and angular variations give the independent Einstein equations in this ansatz. For the single-operator theory the reduced action per unit $\mathrm{AdS}_2$ volume, with the common $r^3/4$ suppressed, is
$$
\mathcal I=\int\sqrt h\left[R_h-\tfrac32|du|_h^2+U(u)\right],
\qquad U=-8e^{-3u}+6e^{-4u}+12s e^{-2u}+36a e^{-6u}.
$$
Indeed the five-volume contributes $r^5e^{-2u}\sqrt h/4$ and $I=-6r^{-2}e^{-2u}$. For the curvature, the warped-product formula before conformal rescaling contains $R_{e^{-2u}h}-8e^{-u}-2\Delta_{e^{-2u}h}u-\tfrac32|du|_{e^{-2u}h}^2$ in units $r^{-2}$. Integration by parts on the closed sphere gives the kinetic term above. The equations are
$$
{\rm Ric}_h=\tfrac32 du\otimes du-Uh,\qquad 3\Delta_h u+U'=0,
$$
with $\Delta=\nabla_i\nabla^i$. At $s=a=0$ one solution is $u=0,\ h=\sigma$, the unit round metric.

## 2. A projection at finite distortion

Use $k=e^t$, $x=\cos^2\theta$, $0\le\theta\le\pi/2$, and $p=kx+(1-x)/k$. The fixed-$E$ Kunduri–Lucietti solution in our variables is
$$
r^{-2}ds^2=\frac{p^2}{4}\,ds_2^2+p^2d\theta^2+
 \frac{k^{-3}\cos^2\theta}{p}\,d\phi^2+
 \frac{k^3\sin^2\theta}{p}\,d\psi^2,\qquad
F=\frac{\sqrt3\,r}{4}\,{\rm vol}_2 .
\tag{4}
$$
Both angles have period $2\pi$. Exchanging their planes sends $t$ to $-t$. In the notation of Kunduri–Lucietti, $r^2=\beta\sigma_1\sigma_2/C^2$ and $p=\sigma(\theta)/\sqrt{\sigma_1\sigma_2}$. The angular volume is $r^3\sin\theta\cos\theta\,d\theta\,d\phi\,d\psi$, independent of $t$. The Maxwell charge is proportional to $r^2\int_0^1p^{-2}dx=r^2$, so the shape deformation keeps both $E$ and charge fixed. [Kunduri and Lucietti, pure-electric solution and Appendix, arXiv:0907.0410](https://arxiv.org/abs/0907.0410)

Let $Y_t$ denote this family of fields and $I_0$ the leading reduced action at fixed $E$. Differentiating $D I_0(Y_t)=0$ shows that $\dot Y_t$ is in its Hessian kernel. If $Y_t+\epsilon Y_1+o(\epsilon)$ solves the perturbed equations, pair the first-order equation with $\dot Y_t$. The Hessian term vanishes by symmetry, so the derivative in $t$ of the perturbing action must vanish. The same argument at fixed charge uses the electric Legendre transform. Its mixed term due to an $O(\epsilon)$ change of $E$ pairs to zero since $\partial_t Q_0=0$. Allowing the overall scale a first-order displacement gives the same solvability condition.

Measure curvature and field strength in units of $r$. The electric value is $I=-6/p^4$, and the mixed Ricci eigenvalues are $-4/p^4$ on the two-dimensional factor and $2/p^4$ on the three angular directions. These solve $R_{\mu\nu}=2F_{\mu\lambda}F_\nu{}^\lambda-Ig_{\mu\nu}/3$ at every $p$. Put $C_2=\cosh(2t)$, $C_4=\cosh(4t)$, and $M=(1+2C_2+2C_4)/5$. If $\langle f\rangle=\int_0^1 f(x)dx$, then $\langle p^2\rangle=(1+2C_2)/3$, $\langle p^{-6}\rangle=M$, and the angular integrals are

| $i$ | $\langle p^2\,r^4\mathcal O_i\rangle$ |
|---|---|
| 1, 2 | $4M,\quad 44M$ |
| 3 | $44-40C_2+72C_4$ |
| 4, 5 | $12M,\quad 24M$ |
| 6 | $(72+144C_2+24C_4)/5$ |
| 7, 8 | $36M,\quad 18M$ |

To obtain the two Riemann rows, use proper length $\ell$ in the interval direction, with $(dp/d\ell)^2=4(k-p)(p-1/k)/p^2$ at $r=1$. The three fibre radii are $p/2$, a constant times $\sqrt{(p-1/k)/p}$, and a constant times $\sqrt{(k-p)/p}$. Their dimensions are $2,1,1$. The radial sectional curvatures are $-a_i''/a_i$, the mixed ones are $-a_i'a_j'/(a_i a_j)$, and the internal $\mathrm{AdS}_2$ section is $K_{01}=-4/p^2-(p'/p)^2$. Thus $\mathcal O_3=4\sum_{i<j}K_{ij}^2$ with individual orthonormal directions counted, and $\mathcal O_6=2K_{01}I$. Integrating over $dp/(k-1/k)$ gives the table and its continuous limit at $k=1$. For example the round values in radius units are $\mathcal O_3=76$ and $\mathcal O_6=48$.

In units $r^3{\rm Vol}(S^3)/4$ the perturbing action is $W=12s\langle p^2\rangle+z\sum d_i\langle p^2r^4\mathcal O_i\rangle$. Substitute $C_4=2C_2^2-1$ to get (1). Since $X'=2\sinh(2t)>0$ for $t>0$, its alternatives follow directly. If both lifting coefficients vanish, the projection gives no selection at this order. Necessity for corrections with arbitrary angular dependence assumes a regular expansion in the couplings. Bifurcations with additional zero modes and non-differentiable dependence on the couplings would require their own test.

## 3. Two circles, regular axes and sufficiency

### An exact identity in the quartic-Maxwell truncation

Use proper interval length $\lambda$ for $h$. Its torus metric $G$ can be diagonalized in a constant basis on solutions. In fact $H=\sqrt{\det G}$ and $K=G^{-1}G_\lambda/2$ obey $(HK_{\rm TF})_\lambda=0$ by the trace-free part of the two orbit Ricci equations. The constant matrix is self-adjoint for $G$, so its distinct eigenlines diagonalize $G$ throughout the interval. A zero matrix would give proportional orbit radii everywhere, incompatible with different circles shrinking at the two ends. Smooth $S^3$ axes fix the two angular periods. Cross terms with the interval coordinate can first be removed by angle shifts along the interval. This argument uses the isotropic orbit stress in §1 and allows any effective two-circle action with the two standard $S^3$ axes.

Write the radii as $b,c$ and let $\xi=\log(c/b)$ increase from $-\infty$ to $+\infty$. The difference of the orbit Ricci equations gives $w=bc_\lambda-cb_\lambda>0$ constant. Set $e^v=bc/w=d\lambda/d\xi$. Then
$$
h=e^{2v}d\xi^2+w e^v(e^{-\xi}d\phi^2+e^\xi d\psi^2).
\tag{5}
$$
The sum of the orbit equations is $(bc)_{\lambda\lambda}=2Ubc$. The scalar and interval equations give, with primes now $d/d\xi$,
$$
v''=2e^{2v}U,\qquad 3u''=-e^{2v}U',\qquad v'^2-3u'^2-2e^{2v}U=1 .
\tag{6}
$$
Here $U'$ in the middle equation denotes $dU/du$. Define $f=2v-3u,\ g=2v-4u$, $P=e^{2f-g},\ B=e^{3g-2f}$. This gives two coupled Liouville equations
$$
 f''=-8e^f+24sP-72aB,\qquad
 g''=-8e^g+16sP-144aB. \tag{7}
$$
Regular axes give $v'(-\infty)=1$, $v'(+\infty)=-1$, $u'(\pm\infty)=0$, and finite $u$. In particular $f',g'$ go from 2 to $-2$.

Integrate the first equation against $f'$. Its left side and the $e^f$ term integrate to zero. Integrating $P'$ and $B'$ gives $\int f'P=-\int u'P$ and $\int f'B=3\int u'B$, since $u=f-g$. Thus every such smooth throat satisfies
$$
\boxed{\displaystyle \int_{-\infty}^{+\infty} u' e^{2v}
                      \left(s e^{-2u}+9a e^{-6u}\right)d\xi=0.} \tag{8}
$$
For $s>0,\ a\ge0$ the weight is strictly positive. A varying warp must turn in the open interval. In particular this excludes every nonconstant monotone two-circle solution in this theory, including a smooth two-circle perturbation of a fixed $t>0$ geometry (4) that is sufficiently small in $C^2$. At the axes smooth invariant functions have vanishing first angular derivative, and the quadratic axis coefficients of the unperturbed warp are nonzero, so monotonicity persists under that notion of closeness.

### Solving the two-end boundary problem

At $s=a=0$ the solutions of (7) with regular limiting slopes are
$$
f=-2\log[2\cosh(\xi-\xi_f)],\qquad
g=-2\log[2\cosh(\xi-\xi_g)] . \tag{9}
$$
The difference $\xi_g-\xi_f=t$ in (4). One can translate both profiles before fixing the angle normalizations. If $v\sim \xi+d_-$ at the left axis and $v\sim-\xi+d_+$ at the right axis, elementary circumference-to-radius ratios in (5) require $w=e^{d_-}=e^{d_+}$. A common translation sets $d_-=d_+$ uniquely, and then $w$ is fixed. This removes the apparent second shape parameter.

Set $(s,a)=\epsilon(S,A)$ with $S>0$. For explicit shooting impose $f=2\xi+o(1)$, $g=2\xi-2t+o(1)$ at the left before the final translation. Let $l_f,l_g$ be the right limiting slopes. Near (9) these are negative. The constraint gives $l_f^2-3l_g^2/4=1$. Consequently it suffices to impose $l_f=-2$. Integrating (7) as above without fixing the right slopes gives
$$
l_f^2/2-2=-24\epsilon\,{\cal M}(t,\epsilon),\qquad
{\cal M}=\int u'(S P+9 A B)d\xi .
$$
At $\epsilon=0$ the integral can be evaluated without solving a perturbed equation. With $\xi_f=0$ one has $\xi=\log\tan\theta$, $u=2\log p$, $P=p^2\sin^2\theta\cos^2\theta$, $B=p^{-6}\sin^2\theta\cos^2\theta$. Thus $\int u'P$ and $\int u'B$ are the two integrals from $k$ to $1/k$ of $2(k-p)(p-1/k)p^j/(k-1/k)^2$, with $j=1,-7$. The result is
$$
{\cal M}(t,0)=-\tfrac13\sinh(2t)\left[S+9A\left(1+\tfrac45 X\right)\right]. \tag{10}
$$
For $A<0,\ S+9A>0$ there is a simple zero at $X_*=-5(S+9A)/(36A)>0$, in agreement with (2).

For completeness the shooting map is smooth near any fixed finite $t$ and zero coupling. At the left, integrating the exponentials in (7) twice from $-\infty$ with the specified intercepts is a contraction on a sufficiently far tail, because all four exponentials are $O(e^{2\xi})$. Continue by ordinary initial-value dependence on a compact interval. Choose its right endpoint so that all four exponentials of (9) are small there. In a fixed narrow cone about slopes $(-2,-2)$, their logarithmic slopes are bounded above by a negative constant. Their integrals to $+\infty$ are bounded by their endpoint sizes times a constant, so (7) keeps both slopes in the cone. This also gives convergence of parameter derivatives of the integrals (polynomial factors in $\xi$ times an exponential). The implicit function theorem now gives a unique nearby $t(\epsilon)=t_*+O(\epsilon)$ with $\mathcal M=0$. At this zero $f,g$ have slopes $-2$ at the right and finite intercepts. Inserting $e^{\mp2\xi}$ as the tail variable gives smooth power series after subtracting the linear asymptotes. The integrated exponential equations recursively divide the degree-$j$ source by $4j^2$, $j\ge1$, or equivalently have convergent tail Picard iterations for analytic data. The translation and $w$ condition above remove both cones. This constructs a smooth local near-horizon spacetime.

For example $(S,A)=(1,-10/171)$ gives $t_*=\log 2$. The shooting coordinate $t$ quoted below is half the left limiting $u$ in the normalization (3). Values are numerical illustrations of the exact truncation.

| $\epsilon$ | $e^{t(\epsilon)}$ |
|---|---|
| 0.004 | 2.00904480 |
| 0.002 | 2.00444720 |
| 0.001 | 2.00220530 |
| 0.0005 | 2.00109814 |

Shooting the integral using $(u,v)$ and the slope difference using $(f,g)$ changes $t$ by less than $8\times10^{-11}$ in these runs. Varying both the integration window and the tolerances in the first shooting changes it by less than $2\times10^{-13}$. These are convergence checks. The existence proof and the limiting value use (10). The case $(S,A)=(6/19,1/57)$ has precisely the same $S+9A=9/19$ and hence the same first-order round exponent. Equation (8) excludes a monotone throat in this second theory.

### The general leading operators

Here is why the single shape projection suffices at a simple zero in the two-circle class. Impose the two independent circle reflections as well. This is a consistent symmetry restriction of the parity-even equations. At fixed $E$ the only regular Jacobi field of (4) within this class, modulo diffeomorphisms, is $\partial_t$. To see this, linearize the two-derivative derivation of (5)–(9). The Wronskian has a constant variation and the use of $\xi=\log(c/b)$ fixes the interior coordinate. Each Liouville equation has bounded linearized solutions proportional to $\tanh(\xi-\xi_i)$, the shift of its center. The other solution $(\xi-\xi_i)\tanh(\xi-\xi_i)-1$ changes the asymptotic slopes and is excluded. The linearized axis conditions remove the common shift and determine $\delta w$. In particular rigidity here follows from the *linearized* equations as well as from the classification of exact solutions.

On a compact cross-section this kernel calculation is also a cokernel calculation. One way to see it is to vary the reduced action on a slice transverse to angular diffeomorphisms, with $\operatorname{div}_{h_0}\delta h=0$ at the base point. The vector gauge equation has elliptic operator $\operatorname{div}\operatorname{div}^*$, invertible off Killing vectors. Killing vectors are stabilizers, which can be kept as symmetries of the slice. The Hessian on the slice is self-adjoint and elliptic. For a nonzero covector in direction 1, the transverse metric symbol is proportional to $k_{AB}-h_{AB}\operatorname{tr}_{\perp}k$ on the two directions perpendicular to 1, an invertible map. The scalar symbol is a nonzero multiple of $|\xi|^2$ and mixed terms have lower order. The projected Hessian thus has a bounded inverse on the complement of its kernel in, for example, Hölder spaces with two derivatives of gain. One can restrict to the reflection and circle invariants by averaging. A stationary point on the slice and in the invariant fields is a full stationary point. Diffeomorphism variations annihilate the action when the scalar equation holds, and the variation against any test field equals that against its group average.

At first order this inverts the equation for the normal correction for **any** of the eight source terms in §1. More explicitly, with $L_\perp$ the restricted two-derivative Hessian and $\Pi_\perp$ its normal projection, the correction is $-L_\perp^{-1}\Pi_\perp D I_1(Y_{t_*})$, in units where the action is $I_0+\epsilon I_1$. For an ordinary implicit-function statement in the EFT one may choose a second-order representative on the warped ansatz. A convenient correction on electric fields is
$$
\Lambda^{-2}\left[2c_3 {\cal G}+4c_6\mathcal O_6+
               \tfrac49(c_0+6c_3-6c_6) I^2\right],
\qquad {\cal G}=\mathcal O_3-4\mathcal O_2+\mathcal O_1. \tag{11}
$$
Indeed, modulo the flat-cosmological-constant leading equations, the ratios of $\mathcal O_{1,2,4,5,8}$ to $I^2$ are $1/9,11/9,1/3,2/3,1/2$. Terms proportional to the leading Einstein equations are removed by an order-$\Lambda^{-2}$ metric redefinition, by the first variation of the leading action. Terms from the cosmological constant in this redefinition are $O(\epsilon^2)$ here. For general fields the two quartic electric invariants can be kept separately before restriction. The Gauss–Bonnet variation has at most second derivatives because the contracted covariant derivative of its antisymmetrized curvature coefficient vanishes by the differential Bianchi identity. In (3), $\mathcal O_6=2K_{01}I$ contains only first angular derivatives of the warp in addition to algebraic terms. Thus the restricted equations for (11) are second order. On the compact smooth background their linearization stays elliptic for sufficiently small couplings on the slice.

Solve the projected normal equations by the implicit function theorem, then vary the remaining one-variable action. The normal correction is $O(\epsilon)$ and stationarity of $I_0$ makes its contribution to the value start at $O(\epsilon^2)$. The remaining equation divided by $\epsilon$ has leading term $W'(t)/\epsilon$ with a smooth $O(\epsilon)$ error. At (2) its derivative in $t$ is nonzero. This proves the stated branch in the representative and the corresponding leading-order EFT construction. For instance a pure Gauss–Bonnet correction $c_1=c_3=b<0,\ c_2=-4b$, others zero, has $c_0=-6b>0$, $J=b<0$ and a finite selected shape for $s>0$. This example is already second order in the original theory. Any fixed finite $t_*$ allows a sufficiently small $\epsilon$ for perturbative control. The threshold is not uniform as $t_*\to\infty$.

The $O(\epsilon)$ displacement **along** a lifted flat direction involves the second-order reduced action. It can depend on the representative or on an unknown six-derivative term. Formula (2) determines its limiting position. No precision beyond this is assigned to the finite-shape location for a general EFT.


*[Omitted from this document: derivations.md lines 182–245: §4 (classification near the round marginal mode) and §5 (physical indicial exponents and the weakly nonlinear radial region).]*

*[derivations.md, lines 246–420: §6, complete, and §7 up to the end of its proof]*

## 6. Every finite nonround two-circle limit is IR unstable

**Theorem.** Every metric (4) with fixed $0<t<\infty$ has a physical perturbation of circle weight two with $\lambda=\gamma(\gamma+1)<0$. Its real and imaginary angular parts break one of the rotations. At $e^t=2$ there is the exact bound
$$
\lambda_{\min}\ \le\
\frac{77515739853-189687070720\log 2}
 {32\,(-2209994571+5183252480\log 2)}
<-1/4. \tag{15}
$$
Here $\lambda_{\min}$ is the bottom of the physical spectrum in the specified symmetry sector of unit $\mathrm{AdS}_2$. The sufficient sign test for all $t$ and the stronger bound at this particular $t$ use different trial fields.

In particular **none of the finite-shape simple-root branches (2) gives a generic stable IR endpoint sufficiently close to its two-derivative limit**. For each fixed nonround limiting shape the negative spectral value is separated from zero. The size of the allowed coupling perturbation can depend on the shape. Together with §4 [not included] this excludes stable two-circle throats along the specified rays with positive leading detuning that have a smooth, noncollapsed finite two-derivative limit at fixed electric scale. Equations (5)–(9) exhaust those two-circle limits. A stable throat with a different leading angular geometry remains possible.

### A constrained angular variational principle

Set $r=1$, use $G$ for the physical angular metric in (4), and write $B=v^2=p^2/4$, $e=\sqrt3/4$ and $b=e/B$. In this section $x=\sin^2\theta$ measures the radius of the **broken** $\psi$ circle, so $p=k(1-x)+x/k$ and $k=e^t>1$. With $d{\rm vol}_G=dx\,d\psi\,d\phi/2$, define $D_0=b\,d{\rm vol}_G$. This is the magnetic three-form dual to the electric two-form, with a choice of orientation. The dual Lagrangian is $R-D_{\mu\nu\sigma}D^{\mu\nu\sigma}/3$ at zero cosmological constant. For example the stress tensor of internal $D_0$ agrees with that of $F=e\,{\rm vol}_2$. The relative sign in the dual action follows from the Legendre transform at fixed flux. Its angular part, including the unit two-dimensional curvature, is
$$
{\cal V}=\int d{\rm vol}_G\,[v^2 R_G+2|dv|^2-2-2v^2 b^2]. \tag{16}
$$
At a critical point, $(-2\Delta_G+R_G-2b^2)v=0$, and $Bb$ is constant.

Use the following scalar perturbations of the five-dimensional fields, with an arbitrary two-dimensional amplitude $S$. Take $\delta g_{ab}=S P\,g_{ab}$, $\delta g_{ai}=0$, $\delta G_{ij}=S H_{ij}$ with $\operatorname{tr}_G H=0$, and $\delta D=d(S\,\iota_X d{\rm vol}_G)$. Thus the internal flux-density variation is $S\,{\rm div}\, X$ and its two-dimensional derivative is carried by the mixed three-form components. The warp variation is $\delta v=S vP/2$. One may keep $\det G$ fixed pointwise in computing the Hessian. All contractions below use $G$. For complex Fourier fields we take the Hermitian forms, equivalently adding the real and imaginary variations.

The kinetic part of the reduced quadratic action is $-K |dS|_2^2/2$, with
$$
K=\int d{\rm vol}_G\,\left[\tfrac12|H|^2+4|X|^2\right]>0 . \tag{17}
$$
Indeed the Einstein term at fixed angular determinant gives $-\tfrac14{\rm tr}[(G^{-1}\partial_a G)(G^{-1}\partial^a G)]$ after suppressing the external volume. The Einstein action of the two-dimensional conformal metric has no bulk warp kinetic term. The term from $D_{aij}$ gives $-2|X|^2|dS|_2^2$. These integrations can be done with compactly supported $S$ before using the separated equation $\Box_2 S=\lambda S$.

The warp has a constraint. Let $D_i^H=\nabla^j H_{ji}$. Linearization of the equation from varying $v$ in (16) gives
$$
{\rm div}\,[B(dP-D^H)^\sharp+4eX]=0 . \tag{18}
$$
For example $\delta R={\rm div}(D^H)^\sharp-{\rm Ric}:H$ and $\delta\Delta v=-H:\nabla^2v-D^H\cdot dv$. The $H:\nabla^2v$ terms cancel using $\operatorname{Ric}_G=2v^{-1}\nabla^2v+(2b^2/3)G$. Equation (18) has a unique scalar solution in the nonzero Fourier sector. The warp block of the Hessian is positive there, by $\int vf(-2\Delta_G+R_G-2b^2)(vf)=2\int v^2|df|^2$. In (16) the warp must therefore be made stationary for each $(H,X)$.

Denote minus this constrained second variation by $N$. The mass Rayleigh quotient is $N/K$. A convenient formula for its numerator is
$$
N=\int d{\rm vol}_G\, B
\left[\tfrac12|\nabla H|^2-
 {\rm Re}\big(\nabla_k\overline H_{ij}\nabla^i H^{kj}\big)
 -\tfrac23 b^2|H|^2+|dP|^2+4|{\rm div}\,X|^2\right]. \tag{19}
$$
To derive it, vary the angular trace-free Ricci equation, including $\delta B=BP$. The contraction with $\overline H^{ij}$ of its connection terms is $\overline H^{ij}\nabla_k(B\,\delta\Gamma^k_{ij})$. Integrating by parts gives the first two terms in brackets. Varying the trace-free projection gives $-2b^2|H|^2/3$. The terms containing derivatives of $P$ give $\int B\,{\rm Re}(\overline D^H\cdot dP)$. The flux terms give $4\int [B|{\rm div}\,X|^2+e\,{\rm Re}(\overline{{\rm div}\,X}P)]$. Integration by parts and (18) combine the mixed terms into $\int B|dP|^2$.

Two points connect a negative trial quotient to a physical indicial root.

* Null directions of the angular Hessian include $(0,Y)$ for $\operatorname{div}Y=0$, and $(\mathcal L_Z G,bZ)$ for $\operatorname{div}Z=0$. They follow from the dependence on internal $D$ and diffeomorphism invariance of the stationary action. They are in the kernel of the bilinear form against all variations. On their $K$-orthogonal complement $X^\flat$ is exact, and $D^H-4bX^\flat$ is exact. Equation (18) identifies this second exact form with $dP$. The form is bounded below and has discrete negative spectrum on the complement. To see the estimate directly, integrate the crossed derivative in (19) once in each index. Its difference from $\int B|D^H|^2$ is bounded by $C(\|H\|^2+\|H\|\,\|\nabla H\|)$ using the bounded curvature and $dB$. Since $D^H=dP+4bX^\flat$, the remaining difference $|dP|^2-|D^H|^2$ costs at most a lower-order cross term. The Bochner identity for closed $X^\flat$ bounds $\|\nabla X\|^2$ by $\|{\rm div}\,X\|^2+C\|X\|^2$. Thus $N+C'K$ controls the $H^1$ norm. The reverse bound follows by testing (18) against $P$. Compactness of $H^1\hookrightarrow L^2$ on the closed sphere gives a minimizer for negative infimum. The gauge projection preserves regular fields. Project $X-bZ$ onto exact forms by Hodge decomposition and determine $Z$ by the symmetric-gradient normal equation on divergence-free vectors, modulo the stabilizer. The latter has positive rough-Laplacian principal symbol, with coupling to $bX$ of lower order. At a unit covector in direction 1 the high-frequency complement has $H_{1A}=0,\ X^A=0$ for transverse $A$. The mass-form symbol there is $B|\xi|^2[(|H_{11}|^2+\sum_{A,C}|H_{AC}|^2)/2+4|X^1|^2]$, giving elliptic regularity of the minimizer. An arbitrary negative trial can be projected to this complement with the same $N$ and a smaller or equal $K$.
* Varying $X$ gives the linearized dual Maxwell equation. In particular its derivative enforces closure of $X^\flat$ at nonzero $\lambda$. The external trace Einstein equation is the warp constraint and the traceless external equation holds because $H$ is trace free. Variation of $H$ enforces the trace-free angular Einstein equations. To check the omitted equations, write the residuals of the **Einstein-tensor** equations as $E_{ij}=S\,s_1 G_{ij}$ and $E_{ai}=(\partial_a S)c_i$, with $E_{ab}=0$. Conservation with the matter equation imposed gives $\operatorname{div}(B c^\sharp)=0$ and $\lambda c_i+\partial_i(Bs_1)=0$. For $\lambda\ne0$, compactness forces $B s_1$ constant, hence zero in the weight-two sector. This yields $c_i=0$ as well. For $\lambda<0$ there is no residual static diffeomorphism in this gauge. Preserving equal fractional $TT,yy$ variations, with $y=\log\rho$, fixes the radial diffeomorphism for $\gamma\ne1$, and preserving the mixed components fixes the angular diffeomorphism for $\gamma\ne0$. Both roots have negative real part if $\lambda<0$. Thus this test addresses the physical growing solution even after discarding its companion.

### A growing mode at every fixed finite shape

Write $h=1-k^{-2}$, $A=1-hx$ in this calculation, and use the smooth function
$$
\zeta=\sqrt{x}\,e^{i\psi},\qquad w=\zeta^2 e^{-hx}.
$$
The real and imaginary parts of $\zeta$ are embedding coordinates on the differentiable $S^3$. Take
$$
Z=-\frac{3w}{2i}\partial_\psi,\quad
H=\mathcal L_ZG+2wG,\quad P=-w,\quad
l=2w-\frac{3}{4b^2}\Delta_Gw,\quad
X=\frac{b(l-3w)}{2i}\partial_\psi .
$$
Since $\operatorname{div}Z=-3w$, $H$ is trace free. All fields are smooth at both axes, and the integrated flux change vanishes.

To see the warp constraint and compute $N$, subtract the Lie derivative by $Z$ from the tangent to the *stationary angular* action. It acts trivially on $v$ and contributes $-3wD_0$ to the flux variation. The remaining tangent can be evaluated on the path
$$
G_\eta=e^{2\eta w}G,\qquad v_\eta=e^{-\eta w/2}v,\qquad
D_\eta=(1+\eta l)D_0 .
$$
Use real parts of the fields for this path and polarize the resulting quadratic form. Its flux is fixed since the angular average of $bl$ is zero. At a stationary point, changing the second derivative of a path has no effect on the Hessian. The linearized $v$ equation on this path reduces to $-3\Delta_G w+8b^2w-4b^2l=0$, which holds by construction. For example, the first-gradient terms from varying $\Delta v$ cancel between the metric and the warp. Angular diffeomorphism invariance then gives (18) for the original trace-free tangent. The kinetic norm (17) is evaluated **before** subtracting this angular Lie derivative.

The curvature and warp-gradient terms of (16) give $-3B|dw|^2$ in the Hessian, by the three-dimensional conformal transformation of $R_G$. The term $-2$ gives $-18|w|^2$. The flux term gives $32Bb^2|w|^2-4Bb^2|l-4w|^2$, by expansion of $(1+\eta l)^2e^{-4\eta w}$ for real fields. Insert $l$ and integrate the cross term $-12B\operatorname{Re}(\overline w\Delta_Gw)$. The background fibre equation $\Delta_G B=-2+(8/3)Bb^2$ gives
$$
-N=\int d{\rm vol}_G\left[9B|dw|^2-6|w|^2
           -\frac94\frac{B}{b^2}|\Delta_G w|^2\right]. \tag{20}
$$
In the $x,\psi,\phi$ coordinates the inverse coefficients needed here are $G^{xx}=4(1-h)x(1-x)/A^2$ and $G^{\psi\psi}=(1-h)A/x$. Direct differentiation with the constant volume density gives $\Delta_Gw=-4(1-h)^2(1+A^{-2})w$. Divide (20) by $\operatorname{Vol}(S^3,G)$. Its value is
$$
I(h)=\int_0^1 e^{-2hx}
\,3\left[3xA^2(1-x+A)-2x^2-(1-h)A^2(1+A^2)^2x^2\right]dx .
\tag{21}
$$

The sign can be certified with rational arithmetic on the entire interval $0<h<1$. Call the polynomial multiplying the exponential $T(x,h)$. Its absolute value is bounded by $3(6+2+4)=36$. Integrate the product of $T$ with the order-11 Taylor polynomial of $e^{-2hx}$ exactly in $x$. The constant term in $h$ vanishes. After division by $h$ the result is a degree-17 polynomial $\sum_j u_j h^j$. Its degree-17 Bernstein coefficients on $[0,1]$ are $\sum_{j=0}^i u_j\binom{i}{j}/\binom{17}{j}$, $0\le i\le17$. Their minimum is $394252/70945875$. The Bernstein basis is nonnegative and sums to one. Taylor's remainder for a negative real argument therefore gives
$$
\frac{I(h)}{h}\ \ge\ \frac{394252}{70945875}
           -\frac{36\cdot 2^{12}}{12!}
       =\frac{394252}{70945875}-\frac{16}{51975}>\frac1{200}.
$$
Here $(hx)^{12}/h\le1$. Thus $N<0$ at every finite $k>1$. The other ordering of the axes is related by a rotation. The proof approaches a zero bound at the round point, where the flat-space quadrupole is marginal. Every coefficient and the differential identities used in (21) can be verified offline. [Exact sign certificate](verify/solution/family_instability.py)

### The stronger bound at $k=2$

Choose $P=0$ and $H=\operatorname{TF}_G[(d\zeta-\zeta\,dx/2)^2]$, with the square denoting the symmetric tensor product, and set $X=B(D^H)^\sharp/(4e)$. This solves (18) pointwise. Before taking the trace-free part the independent nonzero entries, with $e^{2i\psi}$ stripped, are
$$
H^{\rm raw}_{xx}=(1-x)^2/(4x),\qquad
H^{\rm raw}_{x\psi}=i(1-x)/2,\qquad H^{\rm raw}_{\psi\psi}=-x .
$$
The expression in $\zeta$ proves axis smoothness. Insert the trace-free tensor and flux into (17) and (19). After changing from $x$ to $p=2-3x/2$, both densities are Laurent polynomials in $p$. Integrating monomials between $1/2$ and $2$ gives, in common volume-normalized units,
$$
N=\frac{77515739853-189687070720\log 2}{1083553873920},\qquad
K=\frac{-2209994571+5183252480\log 2}{33861058560}.
$$
The strictly positive norm is also evident from $H\ne0$. In the combination
$$
N+K/4=\frac{3989052219-9881403392\log2}{72236924928}
$$
the elementary inequality $\log2=\int_1^2 du/u>1/2$ already suffices. The quotient is $-1.2195995181158942$ to the digits shown. It bounds the bottom of the spectrum from above. This establishes (15) without an eigenvalue approximation. Below $-1/4$, the radial powers have real part $-1/2$, and a real static solution oscillates in $\log\rho$ with a growing envelope. [Exact tensor contraction and integrals](verify/solution/finite_bound.py)

### Test against the unreduced field equations

For a separate numerical calculation, let $q$ be the electric perturbation scalar normalized by $X^\flat=-e\,dq$ on an eigenmode. For $S=\rho^\gamma$ the electric potential variation is $\delta A_T=e\gamma\rho^{1+\gamma}q$ in the orientation $F_{\rho T}=e$. Maxwell's equation and the mixed Einstein equations reduce to
$$
 B\Delta_Gq+\lambda q-P=0,\qquad D^H-dP+\frac{4e^2}{B}\,dq=0 .
$$
Indeed variation of the flux in the dual action gives $d(B\,{\rm div}\,X+eP)=-\lambda X^\flat$. The constant of integration in a nonzero weight sector vanishes. In the original electric variables, the trace-reversed angular and fibre equations are
$$
\begin{split}
0={}&\delta{\rm Ric}_{ij}-\nabla_i\nabla_jP+
 \delta\Gamma^k_{ij}\partial_k\log B-\partial_{(i}P\,\partial_{j)}\log B
 -\tfrac23 b^2 H_{ij}
 +\tfrac43 b^2(P-\lambda q)G_{ij}-\frac{\lambda}{2B}H_{ij},\\
0={}&\Delta_G(BP)+\delta_H\Delta_G B+\frac{8e^2}{3B}P+
 \lambda\left(P-\frac{16e^2}{3B}q\right).
\end{split}
$$
Here $\delta\Gamma^k_{ij}=G^{km}(\nabla_iH_{jm}+\nabla_jH_{im}-\nabla_mH_{ij})/2$, $\delta{\rm Ric}_{ij}=\nabla_k\delta\Gamma^k_{ij}$ for trace-free $H$, and $\delta_H\Delta B=-H:\nabla^2B-D^H\cdot dB$. The common radial harmonic is suppressed.

For a Galerkin test in the sector even under $\phi\mapsto-\phi$, use shifted Legendre polynomials in $x$ multiplying the trace-free parts of $(d\zeta)^2$, $d\zeta\odot(\zeta\,dx)$ and $(\zeta\,dx)^2$. The two scalars use these polynomials times $\zeta^2$. The basis is smooth at both axes. Subtract a symmetrized derivative of the mixed residual from the angular equations to regularize the pencil. Test the resulting modes with the full unmodified angular equations, both scalar equations and the mixed constraint on a different quadrature grid. At $k=2$ a root near $-1.2973380864$ survives these tests. A symmetric stiffness and mass calculation gives $-1.2973380847$ using eight polynomials per component. At order 24, the normalized residuals of the mixed, angular and combined fibre/Maxwell equations are respectively $1.9\times10^{-12},2.7\times10^{-10},2.2\times10^{-11}$ (rounded). Some other roots of the regularized pencil have order-one mixed residuals and are discarded. An independent five-dimensional calculation differentiates the Christoffel and electric field tensors directly on arbitrary off-shell trials. It reproduces all displayed field-equation components, including at complex $\gamma$, to relative residuals below $2\times 10^{-14}$ in the tested cases. The relative norm uses $1+\max|E_{\rm expected}|$ in the denominator. This checks the signs and the mapping from $q$ to the electric potential. The rigorous bounds on $\lambda_{\min}$ follow from (15) and (21). [Five-dimensional component check](verify/solution/coordinate_mode.py) · [Field equations](verify/solution/toric_spectrum.py) · [Symmetric form](verify/solution/toric_energy.py) · Numerical checks [not included: `verification.txt`]

### Persistence and scope of the exclusion

For a smooth weak-coupling two-circle family approaching (4) at a fixed $t>0$, take an isolated negative angular eigenvalue cluster, with a contour a positive distance from zero. In the two-derivative Maxwell theory and its smooth, weak quartic-Maxwell deformation the constrained kinetic form is positive on the physical sector. In the quartic theory the electric Legendre transform and the warp constraint are smooth deformations of their Maxwell counterparts at fixed finite shape. The elliptic angular problem on the complement has compact resolvent. Small smooth changes of its coefficients give a continuous finite-dimensional spectral projection on the contour, by complement inversion, so a negative mode persists.

For the general EFT the statement concerns regular physical perturbations continued order by order from this finite-mass sector. Projecting the order-reduced equations onto the finite negative cluster gives its limiting eigenvalue plus perturbative corrections. After inversion on the gapped complement the characteristic equation on the cluster is finite dimensional and has the same limiting roots counted with multiplicity. A regular correction leaves an inward-growing mode for sufficiently small couplings at fixed $t$. If a two-circle sequence has a smooth noncollapsed two-derivative limit, the limit at fixed $e$ is round or is given by (4). The local classification in §4 [not included] covers the former along the specified rays with $\delta/\epsilon>0$, and (21) covers each fixed nonround member in the latter case. The coupling threshold can shrink as the limiting geometry degenerates. The generic endpoint outside these limits remains undetermined.

## 7. A test with no rotational symmetry and a higher-dimensional exclusion

There is an intrinsic form of the sign test that can be applied to a proposed smooth throat without finding its Killing fields or solving its tensor perturbation equations. It also bounds the number of growing modes. Here let $n=D-2\ge3$ and $G$ have compact connected angular section $S^n$. Take Einstein gravity with cosmological Lagrangian constant $C_\Lambda=n(n+1)/L^2$ and electric nonlinear electrodynamics depending only on $F^2$. Use the magnetic dual $n$-form and write its matter potential as $U(b)$, where $D_0=b\,d{\rm vol}_G$. Thus $U$ in **this section** denotes the matter energy alone. Choose the electric orientation $b>0$ and assume $U'(b)>0,\ U''(b)>0$ on the range in question. Maxwell has $U=2b^2$. The quartic model near Maxwell has $b=f+4\alpha f^3$, $U=2f^2+12\alpha f^4$ and $U'=4f$, where $f$ is the orthonormal electric field. These follow by Legendre transforming $2f^2+4\alpha f^4$ with displacement $b$.

**Criterion.** Set $B=v^2$ and, for a real smooth mean-zero scalar $w$, put
$$
\vartheta=\frac{-n\Delta_Gw+2(C_\Lambda-U)w}{U'}.
$$
Define
$$
\begin{split}
{\cal C}[w]=\int d{\rm vol}_G\ \big\{&
 -n(n-2)B|dw|^2+
 [-2n^2+B(4(C_\Lambda-U)+n^2 b U')]w^2\\
 &+2(n-2)B U'w\vartheta-B U''\vartheta^2\big\}.
\end{split} \tag{22}
$$
If this form is positive definite on a real $d$-dimensional space of such scalars, the static physical spectrum contains at least $d$ negative mass eigenvalues counted with multiplicity. For a complex trial use its real and imaginary parts. Only a sufficient condition for instability is asserted.

**Proof.** The angular functional in this dimension has density $v^2R_G+2|dv|^2-2+B(C_\Lambda-U)$, generalizing (16). Stationarity of the flux fixes $BU'=4e$ constant. The trace combination of the Einstein equations is
$$
\Delta_G B=-2+2B(C_\Lambda-U)/n+B bU'. \tag{23}
$$
It also follows by varying $G_\eta=e^{2\eta w}G$ and $v_\eta=e^{-(n-2)\eta w/2}v$ with fixed internal flux. Let the flux now take the path $D_\eta=(b+\eta d)d{\rm vol}_G$ with $d=nbw+\vartheta$. The first variation of its *physical* density is $\vartheta$, since the varying angular volume contributes $n w$. In the $v$ equation the first derivatives of $v$ cancel under the paired conformal changes. The remaining linear condition is $-n\Delta w+2(C_\Lambda-U)w-U'\vartheta=0$. Moreover
$$
 d=\frac{n}{4e}\big[(\Delta_GB+2)w-B\Delta_Gw\big],
 \qquad \int d\,d{\rm vol}_G=\frac{n}{2e}\int w\,d{\rm vol}_G=0.
$$
Two ordinary Poisson equations now enforce both physical constraints on any such sphere. Choose $Z=\nabla\Delta^{-1}(-n w)$ and $V=\nabla\Delta^{-1}d$, where the inverses act on mean-zero functions. Adding the infinitesimal angular diffeomorphism gives
$$
H=2wG+\mathcal L_ZG,\quad P=-(n-2)w+Z(\log B),\quad X=V+bZ .
$$
The tensor is trace free, the flux variation is exact, and the warp equation holds by covariance. These fields are smooth even if the background has no rotations. Here the warp block on mean-zero $P$ is invertible because $v>0$ obeys $(-2\Delta+R_G+C_\Lambda-U)v=0$ and its ground-state quadratic form is $2\int B|dP|^2$.

Diffeomorphism invariance allows the stationary Hessian to be evaluated on the conformal path. Its curvature and warp gradients give $-n(n-2)B|dw|^2$. For the other terms differentiate $-2e^{n\eta w}+Be^{2\eta w}[C_\Lambda-U(e^{-n\eta w}(b+\eta d))]$ twice. Their sum is (22). Thus $N=-{\cal C}$. The kinetic norm is (17) with the flux coefficient $4$ replaced by $U'/b$. This follows by expanding the dual norm of $D_0+d(S\iota_X d{\rm vol}_G)$ in the amplitude gradients. Both weights are strictly positive.

Here are the additional details needed in the absence of a circle weight. The warp constraint is still (18) since $B U'=4e$. Solve for $P$ modulo its constant. On the orthogonal complement of the same Hessian null directions, $(U'/b)X^\flat$ is exact and $D^H-dP=U' X^\flat$. In (19) the leading flux-divergence square has coefficient $BU''$, strictly positive. Angular curvature and algebraic stress contribute bounded zeroth-order terms. The crossed gradient estimate of §6 and the Bochner estimate for the closed form $(U'/b)X^\flat$ give the same coercive estimate after adding a multiple of $K$. At a nonzero covector the projected principal forms are strictly positive on the transverse tensor and longitudinal flux entries. This gives smooth physical eigenfields and the variational dimension bound by the min–max principle. The projection cannot reduce the dimension of a strictly negative subspace, since its kernel has $N=0$.

For completeness, conservation of the Einstein residual yields $\lambda c_i+\partial_i(Bs_1)=0$ and $\operatorname{div}(B c^\sharp)=0$ as in §6. Now $B s_1$ can be a nonzero *constant*. It is removed by the remaining constant in $P$. Indeed $\delta g_{ab}=p_0 Sg_{ab}$ alone changes the scalar curvature of the unit two-metric by $(2-\lambda)p_0 S$ and adds $(\lambda-2)p_0 S G_{ij}/(2B)$ to the angular Einstein-tensor residual. It solves the flux and projected equations by itself. Since $\lambda<0$, $p_0$ enforces the full angular trace equation. The nonconstant trial functions therefore produce full, physical growing modes. The constant correction was also checked directly with the five-dimensional Einstein tensor on an inhomogeneous background. [Algebra checks](verify/solution/scalar_test.py) · [Coordinate tensor check](verify/solution/coordinate_mode.py)

*[Omitted from this document: derivations.md lines 421–982: the end of §7 (consequences for asymmetric throats; an exclusion for round throats in other dimensions, (24)) and §§8–14.]*

*[derivations.md, lines 983–1011: §15 up to the end of the subsection "The starting index and its transport"]*

## 15. Exact number and symmetry of the growing modes

For the two-derivative geometry (4) at fixed charge, let $n_-(k;0)$ count the strictly negative physical angular masses in the static purely electric sector, with real angular multiplicity. Then for every $1<k<\infty$,
$$
 \boxed{\displaystyle n_-(k;0)=2+2\,\#\{m\ge3:K_m<k^2\}.} \tag{45}
$$
Each negative eigenspace can be decomposed into the individual torus weights. There is exactly one real cosine–sine pair in each of the pure $\psi$ weights counted, including weight two. There are no others. Thus at $k=2$ the number is **exactly 76**. At $k^2=K_m$ the marginal pair of weight $m$ is excluded from (45).

On a nonresonant selected root (2) with positive leading detuning, the exact weak quartic theory has the same count as (45) for all sufficiently small coupling on the given ray. In particular **finite rotation symmetry alone suffices for linear IR stability** at some of these endpoints. On the selected branch tending to $k=2$, invariance under $\psi\mapsto\psi+2\pi/40$ removes all the growing fields, even when arbitrary dependence on both angles is allowed. Without that condition there are 76 independent growing fields. On a one-circle branch (40) [not included] at weight $m$, for fixed $m$ and sufficiently small coupling the exact count is $2m-3$, of which precisely one is invariant under the whole residual group. These are local indicial statements. They do not impose an exterior or prove a nonlinear basin of attraction.

### The starting index and its transport

The fixed-charge stationary shape functional in §13 [not included] has negative Hessian $N$ on physical tangents. Its negative index in the convention for $N$ equals the count of negative masses, by §§6–7. To check completeness in this use of the variational principle, consider any static electric mode with $\lambda<0$, $y=\log\rho$, $S=e^{\gamma y}$. A radial change $S f\partial_y$ adjusts the difference of the fractional $TT$ and $yy$ components by $2(1-\gamma)Sf$. An angular shift $S Z^i\partial_i$ then adjusts the $yi$ component by $\gamma S G_{ij}Z^j$. Both gauges are available since $\gamma\ne 0,1$. The trace-free external Einstein equation forces $\operatorname{tr}_G H=0$ since $(\nabla_a\nabla_b S)_{\rm TF}\ne0$. The magnetic dual is spatial, and closure fixes its internal variation from its mixed two-form in precisely the form $d(S\iota_X d{\rm vol}_G)$ of §6. Thus every such mode occurs in this positive-kinetic sector. The angular index counts the BF-oscillatory case with the same angular multiplicity. At zero mass, elimination of the normalized warp and the two constant amplitudes in §13 [not included] identifies the shape Hessian kernel modulo diffeomorphisms with the stationary fixed-charge Jacobi kernel. Equivalently the charge-scale derivative is nonzero, and the $t$ tangent and all nonzero Fourier tangents in the fixed-$E$ kernel have zero total charge derivative.

At the round flat-coupling point $B=1/4$, $b=\sqrt3$, decompose $H$ on the unit $S^3$ into transverse trace-free tensors, symmetric gradients of divergence-free vectors, and trace-free scalar Hessians. This decomposition follows by solving the symmetric-gradient normal equation and then splitting the vector into its gradient and divergence-free parts. Modulo the null variations of §6 the middle group is removed and $X$ can be taken to be a gradient. Harmonic sectors are orthogonal. Integrating the crossed derivative term in (19) gives $\int |D^H|^2-3\int |H|^2$ before its minus sign, by the unit-curvature commutator. Hence on transverse trace-free tensors $N/B=\|\nabla H\|^2/2+\|H\|^2$.

For a unit scalar harmonic $Y$ of degree $\ell$, put $M=\ell(\ell+2)$, $H=h(\nabla^2Y)_{\rm TF}$, $X=c\nabla Y$. The same commutator gives $D^H=(2-2M/3)h\,dY$, $\|H\|^2=2M(M-3)h^2/3$ and $\nabla^*\nabla H=(M-6)H$. Writing $d=2-2M/3$ gives
$$
 \frac{N}{B}=(M/2-2)\|H\|^2-M d^2 h^2
              +M(dh-4bc)^2+4M^2 c^2,\qquad
 K=\|H\|^2/2+4Mc^2 .
$$
The two generalized eigenvalues at $\ell\ge2$ are $\ell(\ell-2)/4$ and $(\ell+2)(\ell+4)/4$. At $\ell=1$ only the positive flux value $15/4$ is present. The constants give no tangent of this fixed-charge shape functional. In particular there is a positive gap on the complement of exactly nine quadrupoles. These scalar values independently agree with the round field equations. [Round modes in HKS](https://arxiv.org/abs/2211.01385) · [Algebra and original-equation check](verify/solution/instability_index.py)

It matters that round has a larger stabilizer. One can follow the *index* on a fixed slice through round, before quotienting its residual $O(4)$. Fix the normalized volume form and represent its unimodular metric by its trace-free logarithm relative to the reference metric. For tangents impose orthogonality of this logarithm variation to the reference symmetric gradients of divergence-free fields. Treat the zero-integral flux-density variation as the other independent tangent, or use its gradient potential as in §7. Every nearby tangent can be put in this slice. On divergence-free vectors orthogonal to the reference Killing fields the gauge-fixing normal operator at the reference is elliptic and invertible. Its small coefficient perturbation remains invertible onto that same complement, which contains every gauge source by the definition of the orthogonality condition. The remaining infinitesimal rotations in the slice are exactly null for the Hessian on a solution. Quotienting them has no effect on its negative index. This reasoning works at any reference shape, including where the stabilizer of nearby *solutions* decreases. On this fixed slice the constrained quadratic forms vary continuously in the $H^1$ metric-tangent and $L^2$ flux-density-tangent norm. In particular solving (18) for $dP$ is a bounded operation in these norms, uniformly nearby. The coercivity estimate of §§6–7 at the reference, together with compactness in the kinetic norm, keeps the gapped positive complement positive after a small perturbation. Equivalently one can eliminate it by its bounded inverse and track the finite small Hessian.

For small $t>0$ the kernel coordinate of (4) has leading eigenvalues $(2t,2t,-2t,-2t)$. The two trace-free plane blocks in (12)–(13) [not included] give physical masses $+14t/3+O(t^2)$ and $-14t/3+O(t^2)$, each twice. The negative plane is the $\psi$ plane. Four tangent directions rotate the eigenplanes and are exactly null on the slice, and the $t$ tangent is exactly null. This accounts for all nine eigenvalues, so the initial negative index is two. The use of fixed charge preserves the leading splitting. At round the quadrupole derivative of charge is zero by symmetry, and at the flat coupling the angular quadratic coefficient on it vanishes for every electric scale. Alternatively (13) [not included] gives the same splitting from the nonzero-mass equations. An independent solution of the tensor and electric indicial equations at $t=\pm0.0005$ gives $-0.002330900436$ and $+0.002335770809$ in the $\psi$ weight, respectively. [Symmetric-step and gauge tests](verify/solution/instability_index.py)

For $k>1$ the unrestricted kernel of §14 [not included] allows changes only at the simple pairs $K_m$. Its shape tangent stays identically null. At each crossing $\sigma'(t_m)>0$ in the stationary action, so each phase crosses toward *negative* mass as $t$ increases, as shown in §13 [not included]. The fixed-slice estimate just given prevents contributions entering from unbounded frequency. Each finite interval has finitely many crossings, proving (45) with the indicated weights. On the selected nonresonant quartic branch the shape zero moves to the positive side by (34) [not included]. The strict signs on its complement persist. At a one-circle solution close to $K_m$, the nonzero index on the gapped complement is $2(m-2)$. In the three-dimensional remaining block the phase direction generates a rotation and is exactly null. The amplitude and modulus form the indefinite two-by-two block of §13 [not included]. They add one negative direction. The complement's negative directions come from weights $2,\ldots,m-1$, with no vector invariant under a shift by $2\pi/m$. Group-averaging the bounded spectral projection preserves that property under the deformation. This proves the one-circle count and its invariant multiplicity. The exact counts concern the two-derivative theory and its specified quartic deformation.

*[Omitted from this document: derivations.md lines 1012–1834: the large-distortion growth of the index (46) in §15, and §§16–27.]*

*[derivations.md, lines 1835–1846: the statement of §28 and (82)]*

## 28. Global examples with a curvature-squared correction and positive (c_0)

The thermal and finite-symmetry existence theorems of §§23–25 [not included] hold also for the five-dimensional second-order action
$$
 R+12/L^2-F^2+\alpha(F^2)^2+\alpha_G\mathcal G .
$$
With $a=\alpha/r^2$, $b=2\alpha_G/r^2$, we have $4zc_0=-6b+9a$, $4zJ=b+9a$. On a fixed ray with $s>0$, $\delta=s-6b+9a>0$ and $b+9a<0$ the selected shape satisfies $X_*=-5\delta/[4(b+9a)]$. For any fixed $0<X_*<\infty$ one can obtain this shape with **positive** $c_0$. Namely choose
$$
 a=\frac{(30-4X_*)b-5s}{45+36X_*},\qquad b<-\frac{5s}{28X_*}.
                                                               \tag{82}
$$
Indeed $4zc_0=(-45s-252X_*b)/(45+36X_*)>0$. For example $b=-s$, $a=-61s/171$ gives $zc_0=53s/76$ and $k_*=2$. A pure Gauss–Bonnet–Maxwell example, $a=0$, $b=-s$, has $X_*=35/4$. Take all the coefficients sufficiently small at the fixed ratios. Two-circle sources admit exact extremal exteriors and regular black holes at every sufficiently small temperature, also with the entire chemical potential prescribed. Sources in a neighborhood in a sufficiently high $D_n\times D_n$ symmetry class can break both rotations at the boundary while recovering the same two-circle geometry at the limiting horizon. For the example tending to $k=2$ there are physical symmetry-breaking modes with negative real indicial exponent. Positivity of $c_0$ is the sign discussed in the posed paper; the construction assumes the displayed action and does not supply a UV completion.

*[Omitted from this document: derivations.md lines 1847–3367: the rest of §28 (its exterior construction) and §§29–56.]*

*[derivations.md, lines 3368–3403: §57 without its last two paragraphs]*

## 57. Global axial rigidity of the limiting electric horizon

**Theorem.** In five-dimensional two-derivative Einstein–Maxwell theory at zero cosmological constant, let (3) have a smooth compact angular section with the standard cohomogeneity-one action of $SO(3)$ on $S^3$ (round two-sphere principal orbits and two point orbits). Suppose the fields are invariant and the constant electric parameter is nonzero. The only solution up to isometry, scale and electric sign is the round product. There is no bound on the distortion and no reflection hypothesis interchanging the poles. The statement is about the limiting theory $s=zc_i=0$. The two-circle solutions (4) have a different group action.

Choose $r$ as in §1, so $U=-8e^{-3u}+6e^{-4u}$. The conformal angular metric is $h=d\ell^2+b(\ell)^2 d\Omega_2^2$ with $b>0$ between the poles. A unit two-sphere has no invariant one-form, so this proper-distance gauge entails no orthogonality assumption. The radial Ricci component is $-2b''/b$ and the tangential one in an orthonormal frame is $(1-b'^2-bb'')/b^2$. Substitution in §1 gives
$$
 b''=b(U/2-3u'^2/4),\qquad u''+2(b'/b)u'=-U'/3,\qquad
 b'^2=1+b^2(U/2+3u'^2/4),                                      \tag{169}
$$
where $U'$ denotes the derivative in $u$. Define
$$
 \dot{}=b\,d/d\ell,\quad x=b',\quad t=bu'/2,\quad
 v=b^2 e^{-3u},\quad z=v-b^2 e^{-4u},\quad R_0=1-x^2+3t^2 .
$$
The constraint says $v=R_0-3z$. The three evolution equations and a weighted polynomial identity are
$$
\begin{split}
 \dot x&=x^2-1-6t^2,\qquad \dot t=-xt-4z,\qquad
 \dot z=2xz+2tR_0-14tz,\\
 J&=(4x^2-1)t+4xz-2t^3-7xt^2,\qquad
 \dot{(bJ)}=bt^2(7+42t^2-20xt).                                \tag{170}
\end{split}
$$
The first row follows by differentiating $v$ and $b^2e^{-4u}$ and eliminating them with the constraint. Applying the first row to each monomial in $J$ gives the second.

The sign needed in (170) holds even when $|b'|>1$. At the north pole, with $u_p=u(0)$, smoothness and (169) give $b=\ell+U(u_p)\ell^3/12+O(\ell^5)$ and $u=u_p-U'(u_p)\ell^2/18+O(\ell^4)$. Hence $x-1-9t/8=-e^{-3u_p}\ell^2/2+O(\ell^4)$. On the barrier $x=1+9t/8$, (170) gives exactly
$$
 \dot{(x-9t/8)}=-111t^2/128-3v/2<0.                              \tag{171}
$$
It follows by first contact that $x-9t/8<1$ in the interior. Reversing proper distance about the south pole reverses both $x$ and $t$, giving $|x-9t/8|<1$. Therefore
$$
 7+42t^2-20xt\ \ge\ 7-20|t|+39t^2/2\ \ge\ 73/39 .
$$
Both boundary values of $bJ$ vanish by pole regularity. Since $(bJ)'=t^2(7+42t^2-20xt)$, integration forces $t\equiv0$. The scalar equation then gives $U'(u)=0$, or $u=0$. The radial equation gives $b=\sin\ell$, with the second pole at $\pi$. This proves the theorem.

For a one-sided shot up to its first equator $x=0$, the north barrier still suffices. While $x\ge0$ and $t<0$ the bracket in (170) is at least seven, and at $t\ge0$ the north barrier gives the same completed-square bound. At the equator $bJ=-bt(1+2t^2)$. Integration thus forces $t<0$ for every nonconstant regular shot reaching an equator. The integral check in the independent proper-distance IVP at pole data $u_p=-3,-1,-0.45,-0.2,0.2,0.8,2.5$ has maximum relative residual below $4.5\times10^{-12}$ with denominator $1+|\int t^2(7+42t^2-20xt)d\ell|$. The first example attains $b'>1.33$. These numerical tests use (169) as their evolution equations. The analytic identity and barrier also have exact symbolic checks. [Symbolic proof checks and independent integration](verify/solution/axial_rigidity.py)

*[Omitted from this document: derivations.md lines 3404–3408: the paragraph "Consequence at weak coupling" of §57 and its literature search.]*

*[derivations.md, lines 3409–3437: §58 up to the end of the proof of its intrinsic theorem]*

## 58. Rigidity with no assumed isometry and inheritance at an inner end

**Intrinsic theorem.** Let a compact connected smooth three-manifold without boundary carry the angular fields of a purely electric warped unit-$\mathrm{AdS}_2$ solution in the five-dimensional limiting theory of §57. Assume its angular metric is locally conformally flat, or just that its Cotton tensor vanishes. Then $u=0$ in (3) and the angular space is a round spherical space form. The topology and the existence of any angular Killing field are free in the hypotheses.

The three-dimensional Cotton tensor used here is $C_{ijk}=\nabla_i S_{jk}-\nabla_j S_{ik}$ with $S=\operatorname{Ric}-R h/4$. Its vanishing is unchanged by angular conformal rescaling. Indeed for $\widehat h=e^{2f}h$ the Schouten tensor is $S-\nabla^2f+df\otimes df-|df|^2h/2$. Taking the skew covariant derivative with the transformed connection leaves only the original Cotton tensor and a Weyl contraction with $df$, the latter zero in dimension three by the algebraic curvature decomposition. Thus one may use $h$ or the physical cross-section metric $G=r^2 e^{-2u}h$. This condition genuinely restricts the data. In the nonround metric (4), the Cotton tensor can be nonzero. [Curvature and conformal checks](verify/solution/cotton_horizon.py)

Write $K=3/2$ and $P=(U+K|du|^2)/4$. The angular equations give $S=K\,du\otimes du-P h$. For tangent vectors $A,B,C$ to a regular level of $u$, the Cotton condition implies $P_A h_{BC}=P_B h_{AC}$. Tangential contraction gives $P_A=0$, hence $|du|$ is constant on each connected regular level component. Its normal $n=\nabla u/|du|$ is geodesic since $\nabla^2u(n,A)=A(|du|)=0$. With indices $n,A,B$ the same condition gives
$$
 \mathrm{II}_{AB}=\nabla^2u(A,B)/|du|=-P_n h_{AB}/(K|du|^2).
                                                                    \tag{172}
$$
The coefficient depends only on normal distance in a regular band around a connected component. If $u$ is nonconstant, take a regular value in its range and one component $\Sigma$ of its compact level. In a band the metric thus has the form $d\ell^2+b(\ell)^2 q$ and $u=u(\ell)$. The tangential Ricci equation forces the Gaussian curvature $\kappa$ of $q$ to be constant.

Here is a global continuation argument, including levels where the gradient vanishes. In harmonic coordinates the Ricci row for $h$ has diagonal Laplace principal part and first-order field terms. The scalar row has the same scalar Laplace principal part. The equations are analytic there for positive $h$. Analytic elliptic regularity makes $h,u$ real analytic in these charts, so normal geodesics and their variations are analytic in their affine parameter. We use Morrey's theorem in the form stated by Tod and check ellipticity for the present dimension. The conclusion used here is interior analyticity. [Tod, Theorem 1.1](https://arxiv.org/abs/0704.2508)

Let $F(\ell,p)=\exp_p(\ell n_p)$ for $p\in\Sigma$. Compactness gives all $\ell\in\mathbb R$. The identities $F^*u=u(\ell)$ and $F^*h=d\ell^2+B_0(\ell)q$ extend from the band to all $\ell$ by analyticity in this single variable. For example choose $B_0$ from the length squared of a single nonzero tangential variation at a fixed label, normalized by its $q$ length. All the other components then agree by the identity theorem. Let $I$ be the maximal interval about the band with $B_0>0$ and set $b=\sqrt{B_0}$. At a finite endpoint all tangential variations vanish, so $F$ maps the connected leaf to one point. Each tangential Jacobi field has nonzero derivative there if its starting vector is nonzero, by uniqueness for its Jacobi equation. The map from $\Sigma$ to the unit tangent sphere at this point given by the departing geodesic directions is consequently a local diffeomorphism. It is a covering by compactness and is a diffeomorphism because $S^2$ is simply connected. The metric pulled back from the unit tangent sphere is a positive constant times $q$, obtained by dividing $B_0 q$ by squared distance to the tip. Thus this is a smooth point cap with an ordinary round angular sphere. The exponential map on a small ball gives the smooth local isometry across it. Rescaling $q$ to unit curvature just rescales $b$.

An interval unbounded at both ends is impossible. If $\kappa>0$, the Ricci rows give
$$
    (\log b)''=-\kappa/b^2-3u'^2/2.                                \tag{173}
$$
Strict concavity forces $b$ to tend to zero at least exponentially in one direction: take any nonzero slope of $\log b$ and continue in its decreasing direction. On that end bounded sectional curvature of the compact target gives $|\kappa-b'^2|\le C b^2$. Eventually $b$ would decrease at speed at least $\sqrt{\kappa/2}$ and reach zero in finite distance. For $\kappa\le0$ use physical radial distance $s_p$, external warp $a_p$ and orbit radius $b_p$, so in $r=1$ units $ds_p=e^{-u}d\ell$, $a_p=e^{u/2}/2$, $b_p=e^{-u}b$. The five-dimensional tangential Einstein equation is
$$
   \frac{d}{ds_p}\left(a_p^2 b_p\frac{db_p}{ds_p}\right)
     =\kappa a_p^2-\frac{2E^2}{3}a_p^{-2} b_p^2 .                 \tag{174}
$$
For instance the tangential Ricci eigenvalue is $\kappa/b_p^2-b_p''/b_p-(b_p'/b_p)^2-2a_p'b_p'/(a_p b_p)$ and its electric source is $2E^2/(3a_p^4)$. On an entire line $u$ is bounded by compactness, so the parameter $d\zeta=ds_p/a_p^2$ also spans the line. Equation (174) makes $b_p^2$ strictly concave in $\zeta$, incompatible with positivity on all of $\mathbb R$.

If just one endpoint is finite, the once-capped warped product is complete, since its radial distance to the other end is infinite and the leaves are compact. Its local isometry to the original compact connected section is therefore a covering. To see the covering property one lifts short radial geodesics in a normal ball, extending them to full length by completeness. The once-capped domain is simply connected, since its regular leaves are the two-spheres of its point cap. Its cap is the only isolated critical point of the lifted nonconstant $u$. At the cap this follows from its nonconstant analytic radial profile; interior critical leaves are entire surfaces. Every deck isometry must fix the cap and hence be the identity. A one-sheeted covering from this noncompact domain onto the compact section is impossible. This leaves two finite caps. On their smooth closed warped product §57 applies, contradicting nonconstant $u$. Finally a constant solution has $u=0$ and $\operatorname{Ric}_h=2h$ by §1. In three dimensions this is constant sectional curvature $+1$, as asserted.

*[Omitted from this document: derivations.md lines 3438–5637: the subsection "Propagation from an axial open patch" of §58, and §§59–99.]*


## II.2 The main manuscript (`solution.md`): the stability test, the symmetry no-go, the order-one throat

*[solution.md, line 1 (title) and lines 82–107: the subsection "Angular equations and the stability test" of the introduction, up to its last two paragraphs]*

# Nonlinear endpoints of an inward-growing extremal AdS horizon distortion

*[Omitted from this document: solution.md lines 2–81: the run's summary of its results. Most of them are not claimed; the claimed statements are Theorems A and B of Part I.]*

### Angular equations and the stability test

Use signature \((-++++)\) and the action density \(R_{(5)}+12/L^2-I+\alpha I^2\), with \(I=F_{\mu\nu}F^{\mu\nu}\). The near-horizon ansatz is
\[
    ds^2=B\,ds_{2,1}^2+G,\qquad ds_{2,1}^2=-\rho^2dT^2+d\rho^2/\rho^2,
          \qquad F=E\,\mathrm{vol}_{2,1}.
\]
Closure makes \(E=Bf\) constant. Put \(v=\sqrt B\). After integrating the warp Laplacian by parts, the reduced action per unit external volume is
\[
 J=\int dV_G\,[B R_G+2|dv|_G^2-2+B(12/L^2+2f^2+4\alpha f^4)] .
\]
With an arbitrary length \(d\) and reference magnitude \(f_*\), let \(B_*=E/f_*,\ w=\log(B/B_*),\ G=d^2e^{-2w}\hat g\). The three-dimensional conformal formula for \(R_G\) gives
\[
 \begin{split}
 J&=B_*d\int dV_{\hat g}\,[R_{\hat g}-\tfrac32|dw|^2+S(w)],\\
 S(w)&=-2(d^2/B_*)e^{-3w}+2d^2 f_*^2e^{-4w}
                +12(d^2/L^2)e^{-2w}+4d^2\alpha f_*^4e^{-6w}.
 \end{split}
\]
Variation gives \(\operatorname{Ric}_{\hat g}=3dw\otimes dw/2-S\hat g\) and \(3\Delta_{\hat g}w+S'=0\), with \(\Delta=\operatorname{div}\nabla\). These are the independent warped-product field equations. On the reference round solution take \(d=R\). Then \(\hat g\) is the unit round metric, \(S(0)=-2,\ S'(0)=0\), giving (298) [not included]. The charge convention suppresses a common positive constant, \(Q=\int b_f\,dV_G,\ b_f=f(1+4\alpha f^2)\). Differentiation with respect to \(E\) at a stationary point gives \(\partial_EJ=4Q\). At fixed internal displacement density, Legendre transformation gives energy \(U(b_f)=2f^2+12\alpha f^4\), with \(U'=4f\). Multiplying the warp equation \((-2\Delta_G+R_G+12/L^2-U)v=0\) by \(v\) and integrating shows that the stationary value of \(J-4EQ\) is \(-2A_H\).

The static indicial problem follows from the same fixed-flux action with dependence on the two external coordinates restored. After equalizing the two external metric fractions and removing the mixed row, the external traceless equation fixes the angular trace to zero for powers other than 0 and 1. Let \(H\) be the resulting trace-free angular variation, \(P\) the common external fraction, and let \(X\) give the exact variation of the dual three-form as \(d(S_2\,\iota_X dV_G)\) with external amplitude \(S_2\). The kinetic form is
\[
       K=\int dV_G\left(\tfrac12 |H|^2+(U'/b_f)|X|^2\right).
\]
The warp constraint is \(\operatorname{div}[B(dP-\operatorname{div}H)^{\sharp}+BU'X]=0\). Extremizing the angular action over \(P\) gives the stationary quadratic form. Its **negative** is the mass numerator \(N\), and \(\gamma(\gamma+1)\) is an eigenvalue of \((N,K)\). Angular diffeomorphisms and the divergence-free flux potential are factored out. On their kinetic orthogonal complement the differentiated constraint controls \(\operatorname{div}H\) and \((U'/b_f)X^\flat\) is exact. Commuting the crossed derivatives bounds \(N+cK\) below by a positive \(H^1\) angular norm. This gives the compact physical resolvent. The mixed and angular trace rows follow from Bianchi, with a constant in the external warp chosen to annul the residual constant trace when the mass is different from 2. At a marginal mode one can instead pass to the smooth stationary slice and use the separated small cluster. Detailed constraint and kernel derivations are in the supporting calculations. [Constrained action and Bianchi rows](#6-every-finite-nonround-two-circle-limit-is-ir-unstable) · [General displacement and scalar test](#7-a-test-with-no-rotational-symmetry-and-a-higher-dimensional-exclusion) · Gauge quotient and kernel comparison [not included: `derivations.md#98-exact-instability-index-and-area-at-equal-charge`]

*[Omitted from this document: solution.md lines 108–899: the scalar test of §104 (line 109), a paragraph on the exterior proofs, the relation to the assigned papers, and §§100–109.]*

*[solution.md, lines 900–999: §110, complete]*

## 110. An all-amplitude symmetry-breaking instability on axial Maxwell throats

**Theorem.** Consider a smooth purely electric warped unit-\(\mathrm{AdS}_2\) in the five-dimensional Einstein–electric-quartic action of §1. Suppose the angular section is \(S^3\) with ordinary \(SO(3)\) two-sphere orbits and two point orbits. Use the convex electric branch \(b>0,\ db/df>0\), where \(b=f+4\alpha f^3\) is the displacement. Write the Einstein-frame fields of (3) as
\[
       d\ell^2+h(\ell)^2d\Omega_2^2,\qquad u=u(\ell),\qquad
       s=r^2/L^2,\quad a=\alpha/r^2,\quad r=4E/\sqrt3 .
\]
Choose the orientation \(E>0\). The following are sufficient conditions for a negative **physical** mass squared \(\lambda=\gamma(\gamma+1)\). Each condition refers to the nonlinear angular geometry.

- If \(h'u'\le0\) and \(s>0\), there are at least five growing real polarizations in pure Maxwell or for \(\alpha\ge0\). The same holds for \(\alpha<0\) and \(|\alpha|L^2 f_{\max}^4\le1\) when \(u\) is nonconstant. There is no small-distortion hypothesis.
- In particular the reflection-symmetric, fundamental axial Maxwell branch of Horowitz, Kolanowski and Santos has a growing leaf quadrupole **at every regular point of its connected nonround continuation**. This supplies an analytic all-amplitude sign for the instability they measured. It requires no upper bound on charge and makes no assumption that the regular continuation reaches infinite charge. [Assigned paper, §§3.2, 3.4](https://arxiv.org/abs/2211.01385)
- For \(a\ge0,\ s\ge7/32\), every such axial throat has a growing quadrupole, irrespective of the relative positions of the extrema of \(u\) and \(h\). For a nonconstant profile having \(m\ge2\) interior critical two-spheres, there are also at least \(3(m-1)\) growing **leaf dipoles** for either sign of \(a\) on the convex branch. This excludes every regular nonround continuation of a simple axial harmonic of degree \(l\ge3\) on the parent \(S^3\). The dipoles refer to its \(S^2\) leaves.

Strictly negative masses persist on nearby smooth solutions, including ones that break the axial symmetry, by the fixed-slice argument following (48) [not included]. These exclusions address local static infrared stability. The existence and shape of a generic strongly distorted endpoint without axial symmetry are still open.

### Lifting a scalar trial to the physical mass form

Put \(j=k(k+1)\) and let \(Y\) be a leaf harmonic of degree \(k\ge1\), with \(\int_{S^2}Y^2=1\). A prime on \(h,u,q,C\) below means proper-distance derivative. Denote derivatives of the §1 potential by \(U_u,U_{uu}\). Define
\[
 L_j q=-h^{-2}(h^2q')'+(j/h^2-U_{uu}/3+3u'^2)q,\qquad
 Q_j[q]=\int h^2 q L_jq\,d\ell .                                  \tag{349}
\]
For \(j>2\), the dimension of each strictly negative subspace of \(Q_j\) gives at least that many negative physical masses for *each* \(Y\). For \(j=2\) the same conclusion holds after imposing a single linear condition on that subspace.

To prove this statement, start with the stationary fixed-\(E\) angular action in §1, dropping its positive constant. Vary the radial and orbit line elements by the factors \(e^{tDY}\) and \(e^{tCY}\), leave the shift zero, and vary \(u\) by \(tqY\). For the lapse \(n=e^{tDY}\) and leaf metric \(g_2=h^2e^{2tCY}\sigma_2\), the gravitational integrand, up to a boundary term, is \(n\sqrt{g_2}(R_2+({\rm tr}K)^2-|K|^2)\), with \(K=(h'/h+tC'Y)g_2/n\). Also \(\sqrt{g_2}R_2=(2+2jtCY)\sqrt{\sigma_2}\). Set \(H=h'/h\). At \(D=0\), expansion and integration by parts give
\[
 I''[(0,C,q)] =4\int h^2(C'+3u'q/2)^2\,d\ell-3Q_j[q].             \tag{350}
\]
For example the mixed terms before integration are \(-12h^2Cu'q'+4h^2CU_uq\). Use \((h^2u')'=-h^2U_u/3\). The pure \(C^2\) terms cancel up to a boundary derivative since \((h^2H)'=1+h^2U\). These cancellations use the nonlinear background equations.

A physical trial must make the warp stationary. At fixed physical angular metric a variation of its logarithm \(\log B\) by \(zY\) has \((D,C,q)=(z,z,z)\). Pairing the Hessian with this variation demands
\[
\begin{split}
0=\int \big[&
  4h^2 C'z'+\{(6u'-4H)h^2 C'+2(j-2)C\}z-3h^2 q'z'\\
 &+\{-3h^2u'q'+h^2(3U_u+U_{uu})q-3jq\}z\big]d\ell .
\end{split}                                                        \tag{351}
\]
This determines \(C\) for a chosen \(q\). Write \(W=h^3 e^{-3u/2}\). The equation after division by \(4h^2\) is
\[
  -W^{-1}(W C')'+\frac{j-2}{2h^2} C = F_j(q),\qquad
  F_j(q)=-\frac{3(h^2 q')'-3h^2u'q'+h^2(3U_u+U_{uu})q-3jq}{4h^2}.  \tag{352}
\]
If \(j>2\), its weighted energy \(\int W[(C')^2+(j-2)C^2/(2h^2)]\) is coercive in its energy completion. For smooth compactly supported \(q\) the source is bounded there by Cauchy–Schwarz, so a unique weak solution exists. Near either pole it solves the homogeneous regular-singular equation. Its two powers in distance \(v\) to the pole are \(-1\pm\sqrt{1+(j-2)/2}\). Finite energy selects the positive power. In particular \(C\) and the induced metric and flux perturbations have the regularity required by the physical form. For \(j=2\), the condition is \(\int W F_2(q)\,d\ell=0\). Then \(C'=-W^{-1}\int_0^\ell WF_2(q)\) gives a solution constant near either pole. The additive constant drops out of the physical fields. Smooth polar-regular scalar trials can first be cut off near the poles in the \(Q_j\) form norm. For an index bound one first makes this approximation on a finite strictly negative space, and then imposes the one condition when needed.

To see explicitly which constraints (351) enforces, write \(U_b^{\rm mat}=4f,\ U_{bb}^{\rm mat}=4/(1+12\alpha f^2)\) for the derivatives of the **displacement energy**, distinct from \(U(u)\). At each point the stationary dual-flux equation is \(B U_b^{\rm mat}=4E\). Along the trial set \(\delta b=-U_b^{\rm mat}qY/U_{bb}^{\rm mat}\). The density variation integrates to zero on every leaf. Eliminating the displacement from the fixed-charge Hessian gives the fixed-\(E\) Hessian on this tangent since the linearized flux equation holds and \(\delta E=0\). Equivalently the difference of the two Hessians on general variations is the negative square \(-\int B U_{bb}^{\rm mat}(\delta b+U_b^{\rm mat}\,\delta\log B/U_{bb}^{\rm mat})^2dV_G\). Its polarization vanishes against every warp test on the specified trial. Thus (351) enforces precisely the dual warp equation, also for tests outside the selected harmonic by orthogonality.

In physical radial distance \(d\xi=r e^{-u}d\ell\), let \(R_c=r e^{-u}h\) be the physical orbit radius. The trial at \(D=0\) changes the physical angular volume fraction by \((2C-3q)Y\). Apply the angular diffeomorphism \(Z=\eta\nabla_{S^2}Y\), \(\eta=(2C-3q)/j\), to restore zero trace. Put \(Y_{AB}=\nabla_A\nabla_B Y+jY\sigma_{AB}/2\). The variables of (17)–(18) are now
\[
\begin{split}
 H_{\xi\xi}&=-2qY,\qquad H_{\xi A}=R_c^2\partial_\xi\eta\,\nabla_A Y,\qquad
 H_{AB}=R_c^2(qY\sigma_{AB}+2\eta Y_{AB}),\\
 P&=qY,\qquad X^\xi=0,\qquad
 X^A=\frac{U_b^{\rm mat}}{jU_{bb}^{\rm mat}}q\nabla^A_{S^2}Y .
\end{split}                                                        \tag{353}
\]
Their density change is \(\operatorname{div}_G X=\delta b\) in this gauge. The angular Hessian is invariant under the diffeomorphism. For the possible fractional pole power \(v^\nu\) of \(C\) with \(\nu>0\), the orthonormal tensor is \(O(v^\nu)\) near a cut-off trial's pole and its derivative is \(O(v^{\nu-1})\), square integrable in three dimensions. Pole cutoff and smoothing approximate the fields in the form domain. Re-solving the warp under this approximation is continuous by its positive gradient block in §6. For \(j=2\), \(Y_{AB}=0\), so (353) vanishes near a pole where \(q=0,C'=0\). These facts also justify the integrations by parts by density. If \(Q_j<0\), (350) is strictly positive. Consequently \(N<0\) in the constrained physical problem with \(K>0\). The min–max argument of §7 preserves the dimension under projection off its null gauge directions. Different real \(Y\)'s of the same degree are orthogonal copies.

### Signs at finite distortion

The nonlinear axial background obeys (169). In particular \(H'=-h^{-2}-3u'^2/2\). Substitution in (349), followed by one differentiation of the scalar row, gives two identities
\[
       L_6(h^2)=-h^2(4U+U_{uu}/3),\qquad L_2(u')=0.                \tag{354}
\]
Here the subscripts are the **leaf eigenvalues** \(j=6,2\). For the §1 potential,
\(4U+U_{uu}/3=8s e^{-2u}+72a e^{-6u}-7U_u/3\). Thus
\[
 Q_6[h^2]=-\int h^6(8s e^{-2u}+72a e^{-6u})\,d\ell
                         +28\int h^5 h'u'\,d\ell .                 \tag{355}
\]
At either pole \(h^2Y\) is a regular degree-two variation and the boundary terms vanish. The first assertion follows, including the negative-quartic case since \(9|a| e^{-4u}/s=|\alpha| L^2 f^4\). If the first integrand is only nonnegative and \(u\) is nonconstant, it is positive on a nonempty open set. Independently,
\[
 4U+U_{uu}/3=8e^{-4u}(7-7e^u+8s e^{2u})+576a e^{-6u}.
\]
At \(s\ge7/32\) the parenthesis is nonnegative by its discriminant. It is positive on an open set unless \(s=7/32\) and \(e^u=2\) everywhere. That constant fails the Maxwell scalar equation \(s e^{2u}-e^u+1=0\). For \(a>0\) the last term is already strictly positive.

For the fundamental branch, \(h'\) has one zero. In fact \(h=0\) at the two regular poles, and every interior zero of \(h'\) is a strict maximum since \(h''/h=-h^{-2}-3u'^2/2\) there. Reflection places it at the equator. The fundamental small-charge warp is larger at the poles and decreases to the equator, by the explicit \(\cos2\theta\) term of the assigned paper or the analytic expansion in §4 [not included]. For a nonconstant regular solution every interior zero of \(u'\) is simple. Otherwise \(U_u=0\) there and uniqueness for the scalar/background IVP forces a constant scalar. At a pole \(u=u_p-U_u(u_p)v^2/18+O(v^4)\); if \(U_u(u_p)=0\), the integral form of (169) again forces constancy. The number and orientation of the critical leaves are therefore locally constant among regular nonconstant solutions, including through a turn in their charge. This proves \(h'u'<0\) away from the equator and poles throughout the stated reflection-symmetric continuation.

For the dipole count, divide \(u'\) at its \(m\) interior zeros. Each of the \(m+1\) pieces, extended by zero, belongs to the scalar form domain and has \(Q_2=0\) by (354). Their span has identically zero quadratic form. The kernel of the full scalar operator has dimension one. Indeed near the pole \(u'\sim c v\) with \(c\ne0\), and the second solution obtained by reduction of order behaves as \(v^{-2}\), outside \(L^2(h^2d\ell)\). This radial form has compact resolvent, for example by restriction of the compact-sphere scalar gradient form to one leaf harmonic, with bounded added potential. The min–max principle gives at least \(m\) strictly negative radial scalar directions. The one linear condition in (352) costs at most one of these directions. Each surviving direction has three leaf polarizations. A round-parent simple axial harmonic \(\sin((l+1)\theta)/\sin\theta\) has \(l-1\) interior critical points, from the interlacing of the simple zeros of its degree-\(l\) polynomial in \(\cos\theta\). This count persists as above on any regular nonconstant connected continuation.

### An intrinsic consequence and independent physical checks

There is a version that assumes no Killing field initially. If the physical metric of a smooth \(S^3\) section is locally conformally flat, so is its Einstein-frame metric. A nonconstant \(u\) then implies precisely the axial warped form used here. To verify the global point for arbitrary \(s,a\), use the Cotton equation in §58. On a band of regular levels it makes \(|du|\) constant on each connected leaf, makes the leaves umbilic, and gives \(d\ell^2+h^2g_\Sigma\) for a compact regular leaf \(\Sigma\) of constant curvature. The analytic angular Einstein–scalar equations extend this identity for the normal exponential map up to the first zeros of \(h^2\), as in (172)–(173). A finite zero gives a point cap. The unit tangent map of the incident leaf is a local diffeomorphism to \(S^2\) by uniqueness for the Jacobi fields, hence a diffeomorphism since the compact connected leaf covers \(S^2\). A cap is therefore smooth. The interval with any such caps added is a complete warped product, with a local isometry to the original section. At an infinite endpoint completeness follows from the radial length coordinate. A complete local isometry onto a connected target is a covering, by lifting normal balls. Since the target is the simply connected compact \(S^3\), this product is itself compact and has two caps. A constant \(u\) instead gives a three-dimensional Einstein metric, hence a round sphere up to scale. In particular when \(a\ge0,\ s\ge7/32\), **every stable smooth throat on \(S^3\) must have nonzero Cotton tensor somewhere**, whatever symmetries were allowed in solving for it. Here stability means absence of a static growing perturbation. [Local Cotton equations and exponential-map argument](#58-rigidity-with-no-assumed-isometry-and-inheritance-at-an-inner-end) · [Analytic elliptic regularity in Tod, Theorem 1.1](https://arxiv.org/abs/0704.2508)

On three nonlinear fundamental Maxwell shots with pole values \(w=0.045,0.360,0.600\) in the round reference convention of (298) [not included], choosing the reference radius to match the unit-fibre electric parameter \(E\), the log electric contrasts were \(0.059978585,0.467858362,0.747387375\). The respective scalar quotients \(Q_6[h^2]/\int h^6\) were \(-0.896677672,-11.263926870,-24.544304837\). Pole shooting with an equator event and an independent collocation boundary problem with unknown reference radius and equator length agreed with direct integration of all three forms of the quotient to \(3.1\times10^{-12}\). On two degree-four-branch backgrounds the northern halves each had one interior critical point in addition to the equator. An odd dipole trial \(q=\sin\theta\cos\theta\), where \(\theta=\pi\ell/(2\ell_{\rm eq})\), automatically satisfies (352)'s compatibility condition. At \(w_p=0.045,0.165\), the **physical** quotients \(N/K\) of (353) were \(-0.0413303954,-0.0391407189\). Direct contraction of the covariant tensor Hessian in (19) and the warp row (18), with the cosmological term restored, agreed with (350) and (352) to \(3\times10^{-15}\) in the code's normalization. These numbers illustrate the analytic exclusions. [Symbolic identities and nonlinear boundary problems](verify/solution/axial_jacobi_index.py) · [Independent dipole tensor and constraint tests](verify/solution/axial_dipole_trial.py)

A separate calculation resolves the magnitude distinction in §103 [not included]. On its stable finite-quartic axial solution at \(p=0.003\), the direct physical leaf-quadrupole mass is \(\lambda=2.28480\times10^{-7}\), with the upper root \(\gamma=2\lambda/(1+\sqrt{1+4\lambda})\). Its stationary scalar eigenvalue is \(1.89307\times10^{-5}\). Their finite-\(p\) ratio is \(0.0120693\), compared with \(17/1408\) in the limit. In contrast the physical masses on the three fundamental Maxwell shots above were \(-0.0597436412,-0.1377130,-0.05021764\). These estimates use angular basis refinement. For the largest distortion the estimates at 12, 18 and 22 physical basis functions per variable were \(-0.0502168010,-0.0502176356,-0.0502176384\).

Here are the variational details for reproducing the physical masses independently of the scalar trial. Use the polar gauge with physical radial and leaf half-fractions \(dY,cY\) and independent displacement-density fraction \(mY\). In a degree-two harmonic the two angular diffeomorphisms remove the mixed metric component and the leaf trace-free component. Begin with the full \(I''[(d+p,c+p,p)]\), obtained directly from the lapse and curvature formula above, where \(p=\delta\log B\). Restore the positive overall normalization, subtract the displacement mismatch square following (352) with \(\delta b=b(m-d-2c)Y\), and minimize over \(p\). Its block is the positive integral \(\int B|d(pY)|_G^2 dV_G\). The negative of the resulting Schur complement is \(N\).

For \(K\) put \(F=\partial_\xi\log R_c\). Represent the volume-correcting vector by \(Z^\xi=\zeta Y,\ Z^A=\eta\nabla^A Y\), with \(j\eta=d+2c+\partial_\xi\zeta+2F\zeta\). A flux primitive before adding \(bZ\) has radial coefficient \(v\) and leaf coefficient \(\tau=(\partial_\xi v+2Fv-bm)/j\). Per unit leaf harmonic norm, minimize over \(\zeta,v\) the integral of
\[
\begin{split}
 R_c^2\big[&
 3(d+\partial_\xi\zeta)^2+j(\zeta/R_c+R_c\partial_\xi\eta)^2+j(j-2)\eta^2\\
 &+(U_b^{\rm mat}/b)\{(v+b\zeta)^2+jR_c^2(\tau+b\eta)^2\}\big]\,d\xi .
\end{split}
\]
This is (17) on representatives of the same stationary metric and flux tangent, projected onto the kinetic orthogonal complement. The two Schur complements give the physical pencil without a near-round mass conversion. As an independent calculation, enforce the original five-dimensional Einstein and electric equations at new angular collocation points using the spacetime components of the perturbations. At \(p=0.003\) the latter returned \(2.28479948\times10^{-7}\), within \(3.1\times10^{-14}\) of the 8/12 physical/auxiliary variational basis estimate. The maximum independently sampled field-equation residual was \(7.1\times10^{-13}\) at the stated unit warp normalization. At the mild Maxwell shot the five-dimensional result agreed within \(6.1\times10^{-11}\). These are numerical convergence checks, not interval enclosures. The post-December 13 arXiv query for extremal near-horizon quadrupoles, symmetry breaking, distorted horizons or Jacobi operators returned zero records. [Physical mass pencil](verify/solution/axial_physical_mass.py) · [Unreduced five-dimensional rows](verify/solution/axial_mass_equations.py) · Archived arXiv query [not included: `data/arxiv_axial_quadrupole_index.xml`]


*[Omitted from this document: solution.md lines 1000–1671: §§111–117 and §118 up to its last paragraph before "Numerical checks and literature".]*

*[solution.md, line 1672: the last paragraph of the proof in §118 (the symmetry alternatives)]*

Finally the symmetry alternatives cover every connected angular isometry group of dimension at least two preserving the fields. It is compact as a closed subgroup of the isometries of the compact cross-section. In dimension two its Lie algebra is abelian: averaging an inner product gives an invariant metric and the trilinear form \(\langle[X,Y],Z\rangle\) is alternating. Hence the connected effective group is a two-torus. In dimension three or higher consider a nonround solution on its open set of regular field values. An orbit is contained in a two-dimensional level. At a one-dimensional orbit the connected isotropy fixes both the gradient and the orbit tangent line pointwise, so its derivative is the identity and the isometry is trivial. At a zero-dimensional orbit the isotropy fixing a nonzero gradient has dimension at most one. Both cases contradict the assumed group dimension. Thus regular orbits are surfaces with continuous isotropy acting by all tangent-plane rotations. Their curvature is constant on each orbit, they are umbilic, and the gradient norm is constant there. In normal distance the metric is locally a warped product of an interval and a constant-curvature surface. It is conformally flat, as is seen by changing distance to make it conformal to a direct product with a constant-curvature surface, whose Schouten tensor is parallel. The regular set is dense by analyticity. The Cotton tensor therefore vanishes everywhere. Conversely the global conformally flat classification in §110 gives exactly the spherical-orbit case for nonconstant fields on \(S^3\). Constant field makes the metric round. This completes both small-charge assertions.

*[Omitted from this document: solution.md lines 1673–2853: the rest of §118 (numerical checks) and §§119–137.]*

*[solution.md, lines 2854–2872: §138, the statement only]*

## 138. Order-one distortion produced by a gravitational tide at uniform potential

Consider the five-dimensional action \(R+12/L^2-F^2+\alpha(F^2)^2\). Take \(Q=\int f(1+4\alpha f^2)\,dV\) on a purely electric horizon, \(f=\sqrt{-F^2/2}\), and measure lengths in the units
\[
 r_0^2=\frac{Q}{2\pi^2\sqrt3},\qquad
 \epsilon=\frac{r_0^2}{L^2},\qquad \frac{\alpha}{r_0^2}=-\frac{10}{171}\epsilon .
                                                                    \tag{487}
\]
For every sufficiently small positive \(\epsilon\), prescribe a sufficiently small nonzero gravitational quadrupole \(g=\mu(\cos^2\theta-\sin^2\theta)\) in (405) [not included], and an angularly uniform electric potential. The charge can be fixed throughout, letting the constant potential respond. One can instead fix that constant throughout cooling at the value for the chosen extremal exterior. Within the two-circle reflection class there are regular positive-temperature black holes whose zero-temperature inner limit is a smooth warped \(\mathrm{AdS}_2\) over \(S^3\). Relabel the two planes so the selected \(t\) is positive. As \(\epsilon\downarrow0\) its squared time-warp ratio tends to \(16\), and its metric and electric two-form in \(r_0\) units tend to
\[
 \begin{split}
 r_0^{-2}ds^2 &=\frac{p^2}{4}ds^2_{\mathrm{AdS}_2,1}
      +p^2 d\theta^2+\frac{\cos^2\theta}{8p}\,d\phi^2
                       +\frac{8\sin^2\theta}{p}\,d\psi^2,\\
 F/r_0&=\frac{\sqrt3}{4}\,{\rm vol}_{\mathrm{AdS}_2,1},\qquad
 p=2\cos^2\theta+\tfrac12\sin^2\theta .
 \end{split}                                                       \tag{488}
\]
For sufficiently weak couplings this throat has 76 independent inward-growing angular polarizations in the unrestricted static electric sector. Both the external tidal amplitude and the maximum local ratio of the retained quartic to the Maxwell term can be arbitrarily small in this example. The round upper exponent is \(-6\epsilon/19+O(\epsilon^2)\). The existence of the compact limiting shape and its lack of unrestricted stability are distinct conclusions.

*[Omitted from this document: solution.md lines 2873–3297: the proof of §138 (the cooling argument, which is not claimed) and §§139–144.]*

*[solution.md, lines 3298–3319 and 3343: §145 without the subsection "Static exteriors"]*

## 145. When staticity forces the throat to be purely electric

Consider a smooth static near-horizon metric on a closed connected section \(H\), with a time-independent two-form having a smooth near-horizon scaling limit. Suppose the static one-form of the metric is exact and the magnetic two-form has zero de Rham class. On \(S^n\), \(n\ge3\), both topological conditions are automatic. In the electric action with all eight parity-even operators of §1, sufficiently weak **local** corrections force the field on this geometry to be
\[
     g=B(x)(2\,dv\,d\rho+\kappa\rho^2dv^2)+G(x),
     \qquad F= E\,d\rho\wedge dv,\qquad dE=0 .                     \tag{520}
\]
Here \(\kappa\) is constant. With just the \(\alpha I^2\) correction, the conclusion holds at finite coupling wherever \(1-2\alpha I>0\). In particular the small- and large-charge Maxwell exclusions of §§118,130 [not included] apply to smooth static spherical throat limits with any regular electromagnetic near-horizon field.

### Two tests of the Maxwell equation on the section

In Gaussian null coordinates the leading static metric is \(2dv(dr+rh)+r^2K(x)dv^2+G\). Hypersurface orthogonality gives \(dh=0,\ dK=Kh\). With \(h=-d\log B\), put \(r=B\rho\) to obtain (520), including the case \(\kappa=0\). Scale invariance, closure and ingoing regularity give \(F=d(\rho E(x)dv)+D(x)\), \(dD=0\). In particular \(\rho\,dE\wedge dv\) is initially allowed. Kunduri and Lucietti give the static metric identities and, at zero Chern–Simons coupling in two-derivative five-dimensional Maxwell theory, the angular equation \(d(B\star_G D)=0\). [Kunduri and Lucietti, §2](https://arxiv.org/abs/0907.0410)

Use the null coframe \(\sqrt B\,dv,\sqrt B(d\rho+\kappa\rho^2dv/2)\) with an orthonormal internal frame. The field has blocks \(F_{+-},F_{+i},D_{ij}\), with \(F_{-i}=0\), \(|F_{+-}|=|E|/B\), \(F_{+i}=-\rho\,\partial_i E/\sqrt B\). The raised Maxwell equation is \(\partial_\mu(\sqrt{-g}\,\mathcal H^{\mu\nu})=0\), where \(\mathcal H=-\tfrac12\partial\mathcal L/\partial F\) with the output indices lowered. Its terms are scalar multiples of \(F\), the Ricci endomorphism acting on both indices, the Riemann endomorphism on two-forms, and \(F g^{-1}F g^{-1}F\). Ricci has a scalar external block and zero off-block entries. The mixed curvature is \(R_{aibj}=g_{ab}T_{ij}\). These actions preserve the null block pattern. Multiplication in the cubic gives a \(+i\) block linear in \(F_{+j}\), a zero \(-i\) block, and internal block \(D G^{-1}D G^{-1}D\). The scalar \(I\) is independent of \(F_{+i}\). Thus
\[
  \mathcal H_{\rho i}=0,\qquad \mathcal H_{vi}=-\rho(A\,dE)_i,\qquad
  \mathcal H_{ij}=\mathcal C(D)_{ij},\qquad
  {\rm div}_G[(A\,dE)^\sharp]=0 .                                   \tag{521}
\]
The divergence is the \(\nu=\rho\) equation, since \(\sqrt{-g}=B\sqrt G\). In a normalized adapted frame \(\|A-1\|\) and \(|\mathcal C(D)-D|/|D|\) are bounded by a dimension-dependent constant times the largest absolute four-derivative coefficient times \(|{\rm Rm}|_{\rm adapted}+E^2/B^2+|D|^2\). Here the curvature norm is the sum in quadrature of the warped-product curvature blocks. These bounds follow term by term from the block products. The internal response vanishes at \(D=0\).

Testing (521) against \(E\) gives \(dE=0\) whenever the symmetric part of \(A\) is positive. The angular equation is then \(\delta_G(B\mathcal C(D))=0\). Write \(D=da\) and integrate against \(a\). This gives \(\int_H B\langle D,\mathcal C(D)\rangle=0\), forcing \(D=0\) at weak local coupling. In the single-quartic theory both tests use just the positive scalar \(1-2\alpha I\). This proves (520) without assuming invariance of the field under all isometries of the two-dimensional factor.

*[Omitted from this document: solution.md lines 3320–3342: the subsection "Static exteriors" of §145.]*

The smooth scaling limit in the horizon argument is a hypothesis. In particular the result does not establish regularity of a generic extremal end. The post-cutoff arXiv query returned a result on static vacuum and electrostatic gluing. The all-date search also returned work on higher-form horizon fields and on uncharged magnetized black holes. [Symbolic and independent tensor checks](verify/solution/magnetic_inheritance.py) · Post-cutoff search [not included: `data/arxiv_static_electric_magnetic.xml`] · All-date magnetic search [not included: `data/arxiv_magnetic_static_exclusion.xml`]

*[Omitted from this document: solution.md lines 3344–3412: §146.]*

*[solution.md, lines 3413–3577 and 3583: §147 and §148 without the subsection "Uniform extension to a weak electric quartic"]*

## 147. A charge-coordinate test at every Maxwell charge

Consider a smooth five-dimensional static Maxwell–AdS throat on \(S^3\) with two commuting rotations. Write \(Q=\int f\,dV_G>0\), \(r_0^2=Q/(2\pi^2\sqrt3)\), \(s=r_0^2/L^2>0\). Use \(r_0\) as length unit in the proof. The regular torus action has two distinct shrinking circles, with primitive angles of period \(2\pi\). Let \(C\) be the fraction of the electric charge between the axis labelled \(a=1\) and the orbit in question and set \(a=1-2C\). Thus \(-1\le a\le1\). Write \(U(a)\) for the square of the product of the two angular radii in these units, equivalently the squared orbit area divided by \((4\pi^2 r_0^2)^2\). Define \(d(a)=3/(L^2 f_{\rm physical}^2)\). There are two exact geometric identities,
\[
      U''=d-\tfrac12,\qquad
      U(\pm1)=0,\qquad U'(-1)=-U'(1)=p=\tfrac12-\langle d\rangle>0 ,
      \qquad \langle d\rangle=\tfrac12\int_{-1}^1 d(a)\,da .        \tag{528}
\]
In particular \(U<(1-a^2)/4=C(1-C)\) on every interior orbit. Smooth candidates saturate the bound in the flat-cosmological-constant limit (4). For \(\Lambda<0\), measuring a single intrinsic profile, orbit area versus enclosed charge, determines the entire angular metric and the electric field as functions of that charge.

There is a physical, torus-preserving **growing** polarization if
\[
        \mathcal S=p(1-2p)+\int_{-1}^{1}a^2d(a)[1/2-d(a)]\,da>0 .
                                                                      \tag{529}
\]
Consequently stability, at **any** positive charge and any distortion, requires
\[
      d_{\max}>\tfrac12+p,\qquad
      f_{\min}<\frac{\sqrt6}{L\sqrt{1+2p}} .                        \tag{530}
\]
The field somewhere must dip below the planar extremal field by an amount measurable at the axes. The strict dip at arbitrary charge in this theorem uses the two rotations. Section 132 [not included] treats an unrestricted large-charge problem. The earlier turn and cap conditions in §§114–115 [not included] are independent additional requirements. Section 145 allows a general regular static near-horizon Maxwell field here.

### Reconstructing the torus orbits

Write \(B\) for the squared time warp, \(b=e/B\) for the positive electric magnitude in \(r_0\) units, and \(e=E/r_0\) for its constant unit-fibre parameter. In proper physical meridian distance \(\ell\), take \(a\) increasing from the opposite axis and use
\(G=d\ell^2+r_1^2d\phi^2+r_2^2d\psi^2\), with \(r_1\) shrinking at \(a=-1\). The principal circles can be put in this diagonal basis by the conserved shear as in §3. Set \(V=r_1 r_2=\sqrt U\), \(g=4e/\sqrt3\) and \(h_i=\partial_\ell\log r_i\). From the normalization of \(Q\) one has \(da/d\ell=gV/B\). Thus \(dV_G=\mu\,da\,d\phi d\psi\) with \(\mu=B/g=\sqrt3/(4b)\). The angular fibre Ricci rows of the *five-dimensional* metric are
\[
        (BVh_i)_\ell=(4s-2b^2/3)BV .
\]
Their difference gives the constant \(BV(h_1-h_2)\). Its two smooth cap limits are \(B\,\partial_\ell V\) and \(-B\,\partial_\ell V\), respectively. Since \(U'=2B\,\partial_\ell V/g\), it equals \(gp/2\) with the same \(p>0\) at both ends. Summing the rows gives \((B\partial_\ell V)_\ell=(8s-4b^2/3)BV\). Conversion to \(a\) gives (528), with \(d=3s/b^2\). Integration also gives \(\int a d\,da=0\). The difference \((1-a^2)/4-U\) has second derivative \(-d<0\) and two zero endpoints, proving the orbit-area inequality.

For reconstruction, \(b=\sqrt{3s/(U''+1/2)}\), \(d\ell=\mu\, da/\sqrt U\), and \(\partial_a\log(r_1/r_2)=p/(2U)\). The additive constant in the last integration is fixed by the unit slope of the shrinking radius at the left axis. These statements determine both radii and the angular metric at fixed \(Q,L\). Even \(B=e/b\) is recovered: the normal-fibre Einstein row is
\((V B_\ell)_\ell=V[-2+(8s+8b^2/3)B]\).
Its integral over the meridian fixes \(e>0\) uniquely once \(b,G\) are known, since \(V B_\ell\) vanishes at both axes. Reconstruction asserts uniqueness for a realized profile. The remaining field equations and the right cone condition still constrain which profiles occur.

### A constrained mass quotient from the charge profile

Use fractional components in the meridian, first-circle and second-circle orthonormal directions. Consider toric diagonal metric and electric perturbations
\[
 H^\ell{}_\ell=2h,\qquad H^\phi{}_\phi=-h-3j,\qquad
 H^\psi{}_\psi=-h+3j,\qquad X^a=\frac{\sqrt3}{2\mu}\,\xi .
\]
Here \(h,j,\xi\) are smooth functions of \(a\), with \(j(-1)=-h(-1),\ j(1)=h(1),\ \xi(\pm1)=0\). These conditions give a regular trace-free tensor, a smooth radial vector and a charge-preserving displacement \({\rm div}X=2b\,\xi'\). The linear warp row (18) in this sector has zero integration constant at a regular axis. It is \(dP={\rm div}H-4bX^\flat\), with \(P\) the external fractional perturbation. Putting \(P=2h+t\), one finds \(t'=3(U'h+pj-\xi)/(2U)\). The ratio extends smoothly at both endpoints.

For clarity, the corresponding mass numerator per unit angular coordinate area, with normalization (17), is
\[
 \frac{N}{3g}
  =\int_{-1}^1\left\{
    U(h')^2-(1+U'')h^2+3U(j')^2+(\xi'+h)^2
       +\frac{3}{4U}(U'h+pj-\xi)^2\right\}da .                      \tag{531}
\]
One derivation uses the covariant mass form (19) with the cosmological contribution, whose algebraic tensor term in the brackets is \(-(2b^2-12s)|H|^2/3\). This follows from \({\rm Ric}_G=2(\sqrt B)^{-1}\nabla^2\sqrt B+(2b^2/3-4s)G\) in the same variation. Directly, for fractional components \(H_0,H_1,H_2\) the two derivative contractions reduce to
\((-(\partial_\ell H_0)^2+(\partial_\ell H_1)^2+(\partial_\ell H_2)^2)/2-2\sum_{i=1,2}h_i(H_0-H_i)\partial_\ell H_i\).
Adding the warp and flux terms and transforming the measure gives the unintegrated expression in units \(3g\)
\[
 U[(h')^2+3(j')^2+4h't'/3+(t')^2/3]
 +h'(hU'+pj)+3j'(jU'+ph)+(\xi')^2+U''(h^2+3j^2)/2 .
\]
Substitution of \(t'\) gives (531) plus the derivative of
\(3U'(h^2+j^2)/2+3phj-2\xi h\). This primitive is zero at both caps by the indicated periods and slopes. All these trials are in the physical form domain; radial one-forms are exact in this sector. A negative numerator produces a genuine growing mode by §§6–7.

Take \(h=a,\ j=1,\ \xi=p+aU'\). Then \(P=2a\) up to a constant and \({\rm div}X=2b(U'+aU'')\). Integration of the uncompleted expression gives \(N=-3g\,\mathcal S\). For example \(\int(U+aU')=0\) and \(\int(U'+aU'')^2=2p^2+\int a^2(U'')^2\). The strictly positive kinetic norm for this trial is
\[
       K=\int_{-1}^1\mu
           \left[9+3a^2+3(p+aU')^2/U\right]da .                    \tag{532}
\]
This proves (529). If \(d_{\max}\le1/2\), both terms of (529) give a positive sum. Otherwise \(\int a^2d<\int d=1-2p\), since \(d>0\) and \(a^2<1\) in the interior. Thus \(d_{\max}\le1/2+p\) still implies \(\mathcal S>0\). The argument establishes (530) even at equality in the hypothesized upper bound. For the round sphere \(d\) is constant and \(\mathcal S=8pd/3>0\).

Four nonround Maxwell solutions were obtained by shooting and a separate full-interval Legendre solve. One asymmetric example, with initiating Legendre degree 3 and \(w_{\rm pole}=-0.2\) in (380) [not included], has \(p=0.041604331,\ d_{\max}=0.673280652\). Even there the moment test gives \(\mathcal S=0.040765549\) and \(N/K=-0.016494445\). The three other tested mass upper bounds were \(-0.040060570,-0.047220838,-0.013023087\). Re-evaluating the covariant mass form in the original angular coordinate agreed within \(2\times10^{-13}\) across the four cases. The code also checks (528) using the independently solved fields and the Dirichlet Green kernel. The proofs of (528)–(532) use exact identities. A post-cutoff arXiv search for toric charge and orbit geometry returned no records. [Reproduction and independent contraction](verify/solution/toric_charge_profile.py) · Search archive [not included: `data/arxiv_toric_flux_area.xml`]

### The electric quartic at finite distortion

In the theory \(R+12/L^2-I+\alpha I^2\), count the enclosed fraction of \(\int f\,dV_G\) and use \(r_f^2=(2\pi^2\sqrt3)^{-1}\int f\,dV_G\) as the unit of length. This choice defines a coordinate on the unperturbed throat. Conserved charge and its perturbation still use the displacement \(f(1+4\alpha f^2)\). Assume \(f>0,\ 1+4x>0,\ 1+12x>0\) everywhere, where \(x=\alpha f_{\rm physical}^2\), and put \(D=d-3x\). The identities for \(U,U'\) in (528) use \(D\) in place of \(d\). With \(e=E/r_f,\ g=4e/\sqrt3\), the trial in (532) gives
\[
 \begin{split}
  N&=-3g\,\mathcal S_\alpha,\qquad
  \mathcal S_\alpha=p(1-2p)+\int_{-1}^1
     \left[a^2D(1/2-D)+\frac{12x}{1+12x}(U'+aU'')^2\right]da,\\
  K&=\int_{-1}^1\mu\left[9+3a^2+
                \frac{3(p+aU')^2}{U(1+4x)}\right]da .
 \end{split}                                                       \tag{533}
\]
Thus \(\mathcal S_\alpha>0\) detects an invariant growing mode. Positivity of \(D\) was used for the strict Maxwell field bound (530).

To verify the replacement in the background orbit equation, write \(b=r_f f_{\rm physical}\), \(s=r_f^2/L^2\). The internal coefficient in the trace-reversed Einstein equations is \(c=2b^2(1+6x)/3-4s\). The summed circle equations give \(U''=-4B^2 c/g^2=D-1/2\). The warp constraint for the flux *displacement* vector \(X\) still uses \(4bX^\flat\), since the derivative of the electric Hamiltonian with respect to displacement is \(4b\). Its norm coefficient becomes \(4/(1+4x)\). The divergence square in the mass changes by \(4\mapsto4/(1+12x)\), the second derivative of the same Hamiltonian. The undifferentiated tensor term uses \(-c|H|^2\). Consequently the unintegrated expression above (532) changes only in its \((\xi')^2\) coefficient and in the background value of \(U''\). Substitution gives (533). In particular \(\int {\rm div}X\,dV_G=0\) follows from \(\xi(\pm1)=0\), including when the physical and bare flux fractions differ.

On a round throat \(D\) and \(x\) are constant, \(p=1/2-D>0\), and \(\mathcal S_\alpha=8p(d+3x)/[3(1+12x)]\). This test changes sign at the exact quadrupole onset. On the weak \(k=2\) branch (487), at zero coupling let \(v=2/[1+3(1-a)/2]\). The area-coordinate tangent to the flat shape family has precisely \(h=a,\ j=1\), since \(\partial_{\log k}\log v|_\theta=a\) there and the angular volume form is fixed. The electric-density variation divided by \(b\) is \(-2a\), as given by \(\xi=p+aU'\). Equivalently \(U=(1-a^2)/4,\ p=1/2,\ g=1,\ K=6\) at zero coupling. This is the simple physical invariant kernel at fixed charge in §§3,12 [§12 not included]. Its eigenvalue derivative is the derivative of its trial quotient because the unperturbed bilinear numerator annihilates the kernel against every vector. Changing from the bare flux unit to (487) changes \(s\) and \(\alpha/r_f^2\) only at second order. To first order \(d=s v^4,\ x=3(\alpha/r_f^2)v^{-4}\). Differentiating (533) requires no background correction besides \(p=1/2-\langle D\rangle\). The coefficients of \(s,\alpha/r_f^2\) in \(\mathcal S_\alpha\) are respectively
\[
 \frac12\int_{-1}^1(1+a^2)v^4\,da=\frac{17}{6},\qquad
 \frac92\int_{-1}^1(7a^2-1)v^{-4}\,da=\frac{411}{5}.
\]
The independent mass slope \(-[17/6-(10/171)(411/5)]/2=75/76\) agrees with differentiation of the radial drift at its selected zero. This restoring invariant direction coexists with the 76 growing directions outside the toric sector. Two nonround quartic checks in addition to the four Maxwell tests gave \(N/K=-0.035244047,-0.037235852\) with opposite signs of the coupling. The direct covariant discrepancies in these two cases were below \(4\times10^{-15}\). [Symbolic and two-resolution covariant checks](verify/solution/toric_charge_profile.py)

## 148. Every five-dimensional Maxwell throat with two rotations is unstable

**Theorem.** Let the near-horizon geometry of a static five-dimensional Einstein–Maxwell–AdS spacetime have a smooth connected \(S^3\) cross-section, nonzero charge, and two independent commuting angular Killing fields preserving the solution. Then there is an inward-growing *torus-invariant* physical static perturbation at fixed charge. This holds at every positive \(Q/L^2\) and at arbitrary field contrast. A smooth stable endpoint of a two-circle tidal deformation must break at least one of those rotations. The theorem does not impose any symmetry on the perturbations against which stability is required.

For the exact electric-quartic action there exists \(\delta>0\) such that **at every charge** every smooth *nonround* two-circle throat with \(|\alpha| f_{\max}^2<\delta\) has a growing physical static mode. This latter mode can break a circle. The weak-quartic threshold is existential. The purely electric form on the smooth sphere follows from §145. A nonround endpoint with only one circle, with an \(SO(3)\) action of rank one, or with no continuous isometry is outside the two-circle theorem. The earlier exclusions for those cases retain their stated ranges.

### A physical trial controlled by a single axis slope

Use the variables and the normalization of (528)–(532). Let \(y=1-|a|\) be the distance in enclosed-charge coordinate from the nearer axis. On either half let \(\nu\) have density proportional to \(\sqrt U\) in \(dy\). The full average \(\mathbb E_\nu\) below uses both halves, with their actual weights. For \(j=1\) choose
\[
 \xi=p+U'h+\tfrac23 U h',\qquad
 h(a)=\frac{3}{2U(a)^{3/2}}\int_{-1}^a\sqrt{U(t)}\,(\xi(t)-p)\,dt .
                                                                    \tag{534}
\]
One can prescribe any smooth \(\xi\) vanishing at the axes with \(\mathbb E_\nu\xi=p\). Then \(h(-1)=-1,\ h(1)=1\). Indeed \(U=p(a+1)+O((a+1)^2)\) on the left, and the zero integral supplies the analogous representation from the right. Division after stretching the endpoint integral to \([0,1]\) gives smoothness in \(a\). The warp equation in §147 now gives \(P'=h'\). Expanding (531), integrate the derivative of \(2h\xi-U'h^2-2ph\). Its endpoint difference is \(-2p\). The remainder besides \((\xi')^2\) is
\[
 \frac{3}{4U}\big(\xi-U'h-p-\tfrac23 Uh'\big)
                   \big(\xi-U'h-p-2Uh'\big).
\]
Consequently this genuine fixed-flux trial has \(N/(3g)=\int_{-1}^1(\xi')^2da-2p\). Piecewise continuously differentiable choices with strict negative value suffice by smooth approximation and renormalizing the mean. Its nonzero tensor gives positive kinetic norm.

On either half write \(U=py-y^2/4+g_1(y)\). Equation (528) gives \(g_1''=d>0,\ g_1(0)=g_1'(0)=0\). On \(0<y<c=\min(4p,1)\), \(g_1/y\) is increasing and \(p-y/4\) decreases. Thus \(\sqrt{U/(py-y^2/4)}\) is increasing. Against any nondecreasing \(\phi\), the \(\sqrt U\)-weighted mean on this part is at least the one with density proportional to \(\sqrt{y(4p-y)}\). This follows by integrating the product of the two differences \([\phi(x)-\phi(y)]\) and the corresponding density-ratio difference. The remainder of the half, if present, has \(\phi\) at least as large as every earlier value. This proves the comparison for \(\mathbb E_\nu\), even with unequal cap fields.

Let \(T(y)\) be the survival probability above \(y\) for that normalized comparison measure on \([0,c]\), extended by zero to \(1\). Choose \(\phi(y)=\int_0^y T(z)\,dz\) and \(\xi=p\phi/\mathbb E_\nu\phi\). Fubini gives the comparison mean \(\int_0^c T^2dy\). Since \(\int_{-1}^1 (\phi')^2 da=2\int_0^c T^2dy\), there is a strictly growing mode if \(\int_0^c T^2dy>p\). With \(z=\min(1,1/(4p))\) this is
\[
 {\cal M}(z)>\tfrac14,\qquad
 {\cal M}(z)=\int_0^z\left(1-\frac{F(t)}{F(z)}\right)^2 dt,\qquad
 F(z)=\int_0^z\sqrt{r(1-r)}\,dr .                                  \tag{535}
\]
The positive densities make \({\cal M}\) strictly increasing. If \(p\le 9/22\), then \(z\ge11/18\). For a short rational certificate at \(z=11/18\), set \(r=z u^2\), approximate \(\sqrt{1-zu^2}\) from above by its binomial series through degree 12 in \(zu^2\), and subtract \(|{1/2\choose12}|z^{13}u^{26}/(1-z)\) for a lower bound. Integrate these polynomials times \(u^2\) from each running \(u\) to 1 to bound the survival numerator. The same integrals starting at zero bound the denominator. The code checks that the lower value for (535) exceeds \(1/4\). With degree 51 the unique threshold \(p_*\) defined by \({\cal M}(1/(4p_*))=1/4\) lies in \((0.41549373045,0.41549373059)\). Only the weaker cutoff \(9/22\) is needed here.

### Two ordered Liouville equations rule out the remaining nonround profiles

Use the length unit \(4E/\sqrt3\) of (7), with its \(s>0\) and zero quartic. In this paragraph only, \(F_1=2v-3u,\ F_0=2v-4u\) denote the two log densities \(f,g\) of (7), \(P_0=e^{2F_1-F_0}\), and primes denote \(\xi\) derivatives in the logarithmic orbit-ratio coordinate. Both logs have slope \(2\) on the left and \(-2\) on the right. Define \(m=4s\int_{\mathbb R}P_0\,d\xi>0\). Let \(a,b,c\) run from \(-1\) to \(1\) with derivatives equal to twice the normalized densities \(e^{F_0},e^{F_1},P_0\), respectively. The first of these is the enclosed-charge coordinate, oriented from the left. In fact \(e^{F_0}\) is a constant times the squared physical orbit area \(U\), while \(d\xi=d\log(r_1/r_2)\) up to the choice of the angle ordering. Thus \(a'=2U/p\) by (528)'s shear identity. Integrating (7) gives
\[
 \begin{split}
 8\int e^{F_0}=4(1+m),\qquad &8\int e^{F_1}=4(1+3m/2),\\
 F_0'=-2(1+m)a+2mc,\qquad &F_1'=-2(1+3m/2)b+3mc,\qquad
                      m=\frac1{2p}-1 .                              \tag{536}
 \end{split}
\]
For the last equality, differentiate \(F_0'=2U_a/p\) with respect to \(a\), using (528). Since \(dc/da=d/\langle d\rangle\), comparison of the constant and \(d\) terms proves the formula when \(d\) varies. At round, direct substitution gives it too. An alternative normalization valid in both cases is to evaluate the \(e^{F_0}\) term of (7) in the \(a\) coordinate before including its \(P_0\) term.

Let \(r=e^{F_1-F_0}\). The difference equation is \((\log r)''=-8e^{F_0}(r-1-sr^2)\). At a maximum of a nonconstant \(r\) the polynomial is strictly positive. At a minimum it is strictly negative. This remains true at either smooth axis, by integrating from that end with zero limiting slope. A zero of the polynomial at an extremum would give the constant solution by uniqueness, including the cap integral equations of §3. Thus the polynomial has a smaller positive root \(\tau\) strictly between the field bounds and the upper root is above every attained value. Integrating the difference equation and using Jensen gives
\[
 \tau\le\bar r=\frac{1+3m/2}{1+m},\qquad
 \bar r-1=s\,\frac{\int e^{F_0}r^2}{\int e^{F_0}}\ge s\bar r^2 .
\]
By (8) the warp must turn in the interior. Its extrema alternate and the cap quadratic coefficients are nonzero. Hence \(w=\log(r/\tau)\) has at least two distinct zeros. Interior zeros are simple by uniqueness. There are finitely many, since the cap signs are fixed and interior accumulation would give \(w=w'=0\).

At the leftmost zero compare \(v_1=F_1+\log8,\ v_0=F_0+\log(8\tau)\) on the cap interval. Both satisfy \(v_i''+e^{v_i}=D_i\), with nonnegative \(D_i\). More precisely \(D_1=24sP_0,\ D_0=16sP_0+8(\tau-1)e^{F_0}\) and
\(D_1-D_0=8s e^{F_0}(r^2-\tau^2)\). Thus the larger \(v_i\) everywhere has the larger source. For any such row set \(A_i(x)=\int_{-\infty}^x e^{v_i}\), \(J_i(x)=\int_{-\infty}^x D_i\). Since \(v_i'=2-A_i+J_i\), integrating \((e^{v_i})'\) up to the common boundary value gives
\[
       e^{v_i(x)}=2A_i(x)-\tfrac12 A_i(x)^2+
                               \int_{-\infty}^x J_i e^{v_i}\,d\xi .  \tag{537}
\]
The last integral is larger for the larger solution. Subtraction gives \(A_1+A_0\ge4\) at the crossing. Reversing \(\xi\) gives the same lower bound beyond the rightmost zero. This radial form of the sphere covering inequality uses ordinary integration and regular cap slopes. Gui and Moradifam prove the general planar comparison for ordered sources. [Sphere covering theorem](https://arxiv.org/abs/1605.06481)

Set \(x=(a+b)/2\) and \(\delta=(3m/2)/(1+3m/2)\). By (536) and the bound on \(\tau\), the mass available on the left cap is at most \(4(1+3m/2)(1+x_{\rm left})\). On the right it is at most \(4(1+3m/2)(1-x_{\rm right})\). Thus \(|x|\le\delta\) throughout the interval between the outermost zeros. Choose any pair of successive zeros in it. At a point between them \(w'=0\), so (536) gives \((2+3m)(b-a)=m(c-a)\). There \(|a|,|b|\le\delta+m/(2+3m)\). Both \(a,b\) are increasing. Using their upper bounds at this point on its left and their lower bounds there on its right, together with \(a+b=2x\), gives throughout this nodal interval
\[
       |a|,|b|\le 3\delta+\frac{m}{2+3m}.                           \tag{538}
\]

Each signed cumulative coordinate \(y=a,b\) obeys \(y'=H(y)>0\), with \(H(\pm1)=0\) and
\(H_y=-2(1+\lambda)y+2\lambda c\), \(\lambda=m,3m/2\), respectively. Here \(H_y\) is \(F_0'\) or \(F_1'\). From both ends \(c\in[-1,1]\) gives
\[
       H(y)\ge (1+\lambda)(1-y^2)-2\lambda(1-|y|)
                  \ge(1-\lambda)(1-y^2).                           \tag{539}
\]
On the other hand, \(w''+q w=0\) on the nodal interval, where subtracting the two ordered rows gives \(q\le(e^{v_1}-e^{v_0})/(v_1-v_0)\). The log mean of two positive numbers is at most their arithmetic mean, by integrating their weighted geometric mean. Consequently \(q_+\le (e^{v_1}+e^{v_0})/2\le(1+3m/2)(a'+b')\).

If \(p\ge9/22\), then \(m\le2/9,\ \delta\le1/4\). Equation (538) bounds both coordinates by \(5/6\), and (539) gives \(x'\ge11/54\). The nodal interval has length at most \(27/11\), and \(\int q_+\,d\xi\le4/3\) there. A nontrivial real Dirichlet solution on an interval of length \(l\) requires \(l\int q_+\ge4\). Indeed \(\int w'^2=\int q w^2\) and Cauchy–Schwarz on the two sides of its maximum in absolute value gives \(\int w'^2\ge4\|w\|_\infty^2/l\). The putative interval would give at most \(36/11<4\). This proves that \(p\ge9/22\) forces the round Maxwell throat. The round throat has the strictly negative invariant trial (529) at every positive charge. Together with (534)–(535) this proves the all-charge theorem.

*[Omitted from this document: solution.md lines 3578–3582: the subsection "Uniform extension to a weak electric quartic" of §148 (the existential threshold for either sign, which is argued and not claimed).]*

The exact inequalities prove the exclusion. The independent tests below use the original meridian coordinates, nonround two-ended cap solutions, and the covariant mass and both original Liouville rows. On the asymmetric degree-three example the two actual cap mass sums were \(11.363750917,20.146421328\) and the smallest nodal product was \(9.045390310\). The three explicit smooth polynomial-displacement trials gave mass upper bounds \(-0.058802248,-0.029749174,-0.019413957\). The two angular resolutions agreed within the tolerances specified in the scripts. The post-cutoff query on toric horizons and the Liouville or sphere covering equations returned no matching work. [Rational comparison and physical contractions](verify/solution/toric_slope_gap.py) · [Cap equations, constants, and two-ended profiles](verify/solution/toric_covering.py) · Search archive [not included: `data/arxiv_toric_sphere_comparison.xml`]
*[solution.md, lines 3585–3637 and 3645–3676: §149 without its paragraph on monotone weak sequences, and §150]*

## 149. An explicit weak-coupling threshold inside the two-circle sector

In the exact five-dimensional electric-quartic theory suppose
\[
              e=\max_{S^3}|\alpha| f^2\le 10^{-4},\qquad Q>0 .        \tag{540}
\]
If \(\alpha\ge0\), **every smooth two-rotation throat at every AdS charge has a growing perturbation preserving both rotations**. In particular there is no static-attracting smooth two-circle endpoint even if the imposed tide retains the two circles. For either quartic sign, any nonconstant toric throat for which the warp has an interior critical orbit also has an invariant growing mode. For \(\alpha<0\), a nonround throat without such a growing mode must be strictly monotone on its open orbit interval. Its two axis fields satisfy
\[
     f_{\min}<(|\alpha|L^2)^{-1/4}<f_{\max}.
                                                                    \tag{541}
\]
This is a necessary condition at an explicitly bounded local coupling. Unrestricted static stability is excluded for all nonround two-circle throats at sufficiently weak coupling by §148 [the part of §148 meant here, its last subsection, is not included], including the monotone ones. These statements concern the two-derivative Einstein action with the indicated electromagnetic quartic retained. General curvature–field operators change the equations used here.

For this proof \(a\) denotes the bare electric flux coordinate of (533), and \(p\) its positive orbit-area slope. In (534) keep the same \(h,j,\xi\). The warp row is unchanged and the electric kinetic weight remains positive. The mass identity becomes
\[
             N/(3g)=-2p+\int_{-1}^1\frac{(\xi')^2}{1+12\alpha f^2}\,da .
\]
Indeed the only change in the unintegrated expression besides the value of \(U''\) is its displacement-divergence coefficient. Now \(U''\ge-(1+6e)/2\). The lower cap parabola uses \(py-(1+6e)y^2/4\). Its excess has nonnegative second derivative. Thus the comparison of (535) applies with \(z=\min(1,(1+6e)/(4p))\), and negativity follows if \(4(1-12e){\cal M}(z)>1+6e\). At \(p\le9/22\) the exact degree-12 bound at \(z=11/18\) gives a margin greater than \(0.0118\) even at \(e=10^{-4}\).

### Large slope with either sign of the additional source

Keep \(F_1,F_0,P_0\) from §148, and use \(\tilde\alpha=\alpha/(4E/\sqrt3)^2\) in the units of (7). Write \(r=\exp(F_1-F_0)\), \(X(r)=3\tilde\alpha/r^2=\alpha f^2\), \(P_1=e^{F_0}/r^2\). With \(m=4s\int P_0,\ n=36\tilde\alpha\int P_1\), the two area normalizations are
\[
 A_0=2\int e^{F_0}=1+m-n=\frac1{2p},\qquad
 A_1=2\int e^{F_1}=1+3m/2-n/2,\qquad |n|\le6e A_0.               \tag{542}
\]
For the slope formula divide the \(F_0''\) row of (7) by \(a'=2e^{F_0}/\int e^{F_0}\). Its right side is \(-2A_0(1+6X-2sr^2)\). On the other hand \(F_0'=2U_a/p\) and \(U_{aa}=sr^2-3X-1/2\) by (533), proving (542) even when \(X,r\) are constant since the factor cannot vanish identically. Let \(b,c,d\) be the analogous signed cumulatives for \(e^{F_1},P_0,P_1\). Integration gives
\[
 F_0'=-2A_0 a+2mc-2nd,\qquad F_1'=-2A_1 b+3mc-nd .               \tag{543}
\]

Suppose \(p\ge9/22\). Then \(1/(1+6e)\le A_0\le11/9\) and \(m\le2/9+6e(11/9)\). For averaging with \(e^{F_0}\), write \(\bar r=A_1/A_0=1+(m+n)/(2A_0)\). Thus \(1-3e\le\bar r<9/8\) and \(s=m/(2A_0\overline{r^2})<1/8\). The difference equation is \((\log r)''=-8e^{F_0}H(r)\) with \(H(r)=r-1-sr^2-3X(r)\). For a varying field, its minima have \(H<0\) and its maxima \(H>0\), with the same strict cap test as in §148. On the attained part of \(r\le0.99\) one has \(H<0\). In the entire interval \(0.99\le r\le2\), \(|X(r)|\le e(9/(8\cdot0.99))^2\), since \(r_{\min}\le\bar r\). Consequently \(H'\) is positive there, exceeding \(0.68\) up to \(1.25\), and \(H(0.99)<0<H(1.25)\). For \(r\ge2\) the derivative \((r^2H)'=r(-4sr^2+3r-2)\) starts positive and has just one sign change to negative. Thus every minimum lies below the first root \(\tau\in(0.99,1.25)\) just constructed and every maximum lies above it. The upper root is above the attained interval. In particular \(\tau\) is attained. Integration gives \(H(\bar r)=s(\overline{r^2}-\bar r^2)+3(\overline X-X(\bar r))\ge-6e\). Using the lower derivative bound on the intervening interval gives \(\tau\le(1+13e)\bar r\).

Put \(K_0=1+7e\) and take \(v_1=F_1+\log(8K_0),\ v_0=F_0+\log(8K_0\tau)\). Their sources \(D_i=v_i''+e^{v_i}\) are
\[
 \begin{split}
 D_1/(8e^{F_0})&=3sr^2+(K_0-1)r-3X,\\
 D_0/(8e^{F_0})&=2sr^2+K_0\tau-1-6X .
 \end{split}
\]
The source difference divided by \(8e^{F_0}(r-\tau)\) extends as \(K_0-1+s(r+\tau)-3X(r)(r+\tau)/\tau^2\). It is nonnegative. Indeed \(|X(r)|(r+\tau)\) decreases on the field interval and is at most \(2e\tau\) there, while \(\tau>0.99\). Also \(K_0\tau\ge(1+7e)(1-3e)\ge1\) because \(H(\tau)=0\). Either source has integrated negative part at most \(\sigma=24e A_0\). On a cap of one sign with a common boundary value, (537) still gives a combined mass of at least \(4-2\sigma\). To see this, label the ordered pair by \(v_+\ge v_-\). The negative contribution of the difference of the last terms is at worst \(-\sigma\int(e^{v_+}-e^{v_-})\), since \(J_+\ge J_-\ge-\sigma\) along the cap.

If the warp turns, there are at least two zeros of \(\log(r/\tau)\) as in §148. In (538) one can use the new constants
\[
 D=(1+7e)(1+13e)A_1,\quad \delta=1-(1-\sigma/2)/D,\quad
          \eta=(m+|n|)/(2A_1).
\]
Indeed the total left mass is at most \(4D(1+x)\) for \(x=(a+b)/2\), with the other sign on the right. At an extremum (543) gives \(2A_1(b-a)=m(c-a)+n(d-a)\). Both \(a,b\) therefore have magnitude at most \(R=3\delta+\eta\) throughout the intervening nodal interval. For either cumulative \(y=a,b\), its derivative \(H_y^{\rm vel}=dy/d\xi\), considered as a function of \(y\), is at least \((1-3m/2-3|n|)(1-y^2)\) by integration from both caps exactly as in (539). Its logarithmic density slope now uses \(1+m_i-n_i\), \(m_i=m,3m/2,\ n_i=n,n/2\), and the deficit term is at most \(2(m_i+|n_i|)(1-|y|)\). Thus \(x'\ge v_*=(1-3m/2-3|n|)(1-R^2)\). The ordered sources again give \(q_+\le D(a'+b')\) in the equation for their difference. The nodal length times \(\int q_+\) is at most \(8D\delta^2/v_*\).

For explicit margins take \(n_*=6e(11/9)\), \(m_*=2/9+n_*\), and \(A_{1*}=1+3m_*/2+n_*/2\). Bound \(\eta\) by \((m_*+n_*)/[2(1+3m_*/2-n_*/2)]\), since the latter expression increases in both nonnegative parameters on this range. Substituting these constants, \(A_0=11/9\) in \(\sigma\), and \(e=1/10000\) gives \(R<0.845,\ v_*>0.19\) and the upper product \(<3.61\) by rational arithmetic. This contradicts the necessary value four. No turning solution exists at these slopes.

For nonnegative \(\alpha\), (8) forces every nonconstant field to turn, and the round invariant mass test (533) is strictly negative in \(N\) since \(d+3X>0\). For negative \(\alpha\), the only remaining nonconstant profiles without a negative invariant mass have no interior critical point. Along a strictly monotone profile the weight \(s+9\tilde\alpha e^{-4u}\) in (8) must take both signs. Converting its ratio to the physical field gives (541), with the extrema at opposite axes.


*[Omitted from this document: solution.md lines 3638–3644: a paragraph of §149 on weak sequences of monotone candidates (negative coupling).]*

The independent test solves two turning geometries of opposite quartic sign using the original angular fields, and checks the modified sources and all four density equations. The exact rational estimates concern the whole interval (540). A separate two-formulation shooting of the selected monotone solution (487) checks (541) directly at the axes. [Exact margins and independent angular tests](verify/solution/toric_quartic_covering.py) · Recent two-circle search [not included: `data/arxiv_toric_sphere_comparison.xml`]

## 150. Which way an axial Maxwell throat bends from its poles

Let the five-dimensional static Einstein–Maxwell–AdS throat have a smooth compact \(S^3\) section, nonzero charge, and the \(SO(3)\) action with two point orbits. Use the Einstein-frame orbit radius \(h\) and log warp \(u\) of §110. Every nonround solution has a decreasing part of \(u\) on **each** of the two paths from a pole to the maximum of \(h\), oriented inward from that pole. Consequently the warp cannot be monotone between the two poles. If it has just one critical principal orbit, that orbit is a strict minimum. Every pole-exchange-symmetric throat in this class has an inward-growing static perturbation at every positive charge, including any branch disconnected from the round bifurcations.

For the proof, use \(s=(4E/(\sqrt3 L))^2>0\) and \(U=-8e^{-3u}+6e^{-4u}+12s e^{-2u}\) in (169). The notation in this section is \(x=h',\ t=hu'/2,\ v=h^2 e^{-3u},\ w=sh^2 e^{-2u},\ q=v-h^2 e^{-4u}-w,\ R_0=1-x^2+3t^2\) and \(\dot{}=h\,d/d\ell\). The constraint and evolution rows yield
\[
 \begin{split}
 v&=R_0-3q+3w,\qquad \dot x=x^2-1-6t^2,\qquad \dot t=-xt-4q,\\
 \dot q&=2xq+2tR_0-14tq+2tw,\qquad \dot w=2(x-2t)w .             \tag{544}
 \end{split}
\]
In particular \(x\) has exactly one interior zero, since it starts at \(+1\), ends at \(-1\), and at a zero \(\dot x<0\). Define
\[
 J=(4x^2-1)t+4xq-2t^3-7xt^2,\qquad
 (hJ)'=t^2(7+42t^2-20xt)+8wxt .                                   \tag{545}
\]
The second identity follows by the product rule in (544), using the ordinary proper-distance prime on the left.

Put \(Z=x-9t/8,\ B=\sqrt{1+4w}\). The north cap expansions in §57 give \(Z-B=-(e^{-3u_p}+s e^{-2u_p})\ell^2/2+O(\ell^4)\). Also \(\dot Z=(1-Z^2)/2-111t^2/128-3v/2+9w/2\). On \(Z=B\) it follows that
\[
 \dot Z-\dot B=-111t^2/128-3v/2-3w/2+7wt/(2B)<0 .
\]
Completing the square in \(t\) bounds its possible positive contribution by \((98/111)w\), since \(B^2\ge4w\). First contact gives \(Z<B\) in the open meridian. Reversing proper distance reverses \(x,t\) and gives \(|Z|<B\) on a smooth two-ended solution. The upper inequality alone suffices on the inward cap used below.

The right side of (545) is strictly positive when \(xt\ge0,\ t\ne0\). Indeed for \(w/t^2\ge5/2\) this follows directly. For \(d=w/t^2\in[0,5/2]\) put \(C=20-8d,\ A=39/2+9d\). The bound \(xt\le 9t^2/8+|t|B\) reduces the desired sign to \(7+At^2>C|t|\sqrt{1+4dt^2}\). After squaring, the difference is \(49+(14A-C^2)t^2+(A^2-4dC^2)t^4\). Its leading coefficient is positive on this interval. On \([0,1/2]\) the discriminant in \(t^2\) equals \(C^2(-146+212d+64d^2)<0\). On \([1/2,5/2]\) the middle coefficient is positive. The accompanying rational calculation verifies the leading and middle signs by converting their polynomials to Bernstein coefficients on these two intervals.

Orient either half from its pole to its first equator \(x=0\). Suppose \(t\ge0\) on the entire half. The analytic scalar row and uniqueness, or the cap integral equation if the scalar is initially constant, force \(t>0\) somewhere on a nonround solution. Then (545) integrates to \(hJ>0\) at the equator from its zero cap value. There \(J=-t(1+2t^2)\le0\). This proves the asserted decrease on both halves. All interior critical leaves are simple and the leading scalar coefficient at a pole is nonzero, as in §110. A warp with exactly one turn must therefore have a minimum. With pole exchange that minimum coincides with \(x=0\), so \(h'u'\le0\) everywhere and (355) supplies five growing leaf quadrupoles. With two or more turns the dipole index (354) supplies at least three growing modes without reflection. The round throat already has a growing quadrupole. This proof leaves open asymmetric profiles with a single interior minimum away from the equator, subject also to the separate exclusions in §§110,118,130 [§118 only in part; §130 not included].

Six one-sided integrations in the original Ricci and scalar equations check (545) on two tolerances. At \(s=0.218,\ u_p=-0.15\) the equatorial \(t\) was positive, \(0.108160499\), although \(t\) reached \(-0.159194124\) on the same half. The distinction between decrease somewhere and decrease all the way to the equator is necessary. [Exact identities and independent cap integrations](verify/solution/axial_ads_turns.py) · Post-cutoff axial search [not included: `data/arxiv_axial_recent.xml`]


*[Omitted from this document: solution.md lines 3677–3788: §§151–152 (four-dimensional results).]*

*[solution.md, lines 3789–3833 and 3837–3839: §153 without the paragraph "To remove the latter bound …"]*

## 153. Every five-dimensional Maxwell throat with two independent angular symmetries is unstable

**Theorem.** Consider a smooth static near-horizon scaling geometry of five-dimensional Einstein–Maxwell–AdS with compact connected \(S^3\) section and nonzero charge. If there are at least two linearly independent angular Killing fields preserving the solution, there is an inward-growing physical static perturbation at fixed charge. The Killing fields need not commute. There is also a growing perturbation if the angular metric is locally conformally flat, without a symmetry assumption. On a nonround throat with \(SO(3)\) two-sphere orbits there are at least **five** growing polarizations transforming as the quadrupole on the orbits. This includes unreflected solutions and components disconnected from the round bifurcations. The result holds at every positive charge and arbitrary distortion.

For the exact electric-quartic action \(R+12/L^2-F^2+\alpha(F^2)^2\), the same conclusions hold for \(\alpha\ge0,\ \max |\alpha| f^2\le10^{-4}\). For either sign there exists a universal \(e_0>0\) such that every *nonround* smooth static endpoint with \(\max|\alpha| f^2<e_0\) and either of these symmetry or curvature properties has a growing mode. At negative coupling a round solution itself is excluded when its upper quadrupole exponent is negative. A possible smooth stable distorted endpoint in the weak theory must therefore have at most **one** independent continuous rotation and nonzero Cotton tensor somewhere.

### A quadrupole test from the second derivative of the warp

Use the axial equations (169) on the open meridian, \(y=e^u,\ d=u',\ H=h'/h\), and the potential \(U=12s y^{-2}-8y^{-3}+6y^{-4}+36\tilde\alpha y^{-6}\), where \(\tilde\alpha=\alpha/(4E/\sqrt3)^2\). Set
\[
 A=\frac{10+13y}{4(1+y)},\qquad G=y^{5/2}(1+y)^{3/4},\qquad
 P=u''-Hu'+\tfrac34 A d^2,\qquad T=G P.                         \tag{554}
\]
Thus \((\log G)_u=A\). At any interior minimum \(P=u''>0\), since a degenerate critical leaf would force constant warp. The function \(T\) vanishes quadratically at the poles by their smooth even expansions. Its positive part \(T_+=\max(T,0)\) is a trial for the degree-two *leaf* operator \(L_6\) of (349).

The crucial point is that \(L_6T\) is negative wherever \(T>0\). Directly differentiating (554) gives
\[
 \frac{L_6T}{G}=-\frac{5A}{2}P^2+
   (3A^2/4-9-3A_u)d^2P+
   \frac34[A(A^2-12)/8-A_{uu}]d^4+\mathcal C d^2,                 \tag{555}
\]
where \(\mathcal C=9AU/4+11A U_{uu}/12+[2+7(A^2+A_u)/12] U_u+U_{uuu}/3\). To check the differentiation, use \(d'=-2Hd-U_u/3,\ H'=-h^{-2}-3d^2/2,\ h^{-2}=H^2-U/2-3d^2/4\). Conjugating \(L_6\) by \(G\) adds \(-2Ad\,\partial_\ell+A U_u/3-(A^2+A_u)d^2\). These identities produce (555) without division by \(d\), so the sign test includes turning points. We have \(A>0,\ A_u>0,\ A^2<12\), and
\[
 A(A^2-12)/8-A_{uu}=-\frac{299y^3+1458y^2+2820y+920}{512(1+y)^3}<0.
\]

For the potential term let \(C_j=[27A+11Aj^2-24j-7(A^2+A_u)j-4j^3]/12\). Then
\[
 y^4\mathcal C=12s y^2 C_2-8yC_3+6C_4+12X C_6,\qquad
                     X=3\tilde\alpha/y^2=\alpha f^2.               \tag{556}
\]
Here \(0<C_2<1\) and \(-18<C_6<0\). Let \(e=\max|X|\le10^{-4}\). At the global maximum \(y_m\) one has \(s y_m^2\le y_m-1+3e\) by the scalar equation. Hence \(s\le1/[4(1-3e)]\). For every attained \(y\ge2\), also \(s y^2\le y-1+3e\) since \((y-1+3e)/y^2\) decreases there. Without the two \(e\)-errors the respective upper estimates on (556) are
\[
 3y^2 C_2-8yC_3+6C_4=\frac{23y^4-82y^3+112y^2-284y-312}{32(1+y)^2},\qquad
 12(y-1)C_2-8yC_3+6C_4=-\frac{18y^2-85y+158}{8(1+y)} .
\]
The first is below \(-1\) on \([0,2]\) by substituting \(y=2z/(1+z)\) and checking coefficients. For the second, \(18y^2-93y+150>0\) by its discriminant. The combined upper error is at most \(36e/(1-3e)+216e<0.026\). This proves the required sign everywhere that \(P>0\), including where \(d=0\).

For a nonzero \(T_+\), integration by parts in the form domain gives \(Q_6[T_+]=\int h^2 T_+L_6T\,d\ell<0\). The derivative of the positive part equals \(T'\) on \(T>0\) and zero almost everywhere else. Smooth cutoff and approximation preserve the strict sign. For each of the five degree-two harmonics on the leaf the fixed-displacement lift (350)–(353) has negative physical numerator and positive norm. It includes the warp, trace, and flux constraints. Thus any axial throat with even one interior warp minimum has the claimed five instabilities, also for the weak negative quartic. More generally stability would require \(P\le0\) along the entire meridian. In the coordinate \(d\zeta=h\,d\ell\) this says that the function of \(u\) with derivative \(G^{3/4}\) must be concave in \(\zeta\).

### Closing both poles forces an interior minimum

Section 150 gives the minimum for Maxwell, since there is a decreasing interval on the north half and an increasing one on the south half in a common meridian orientation. For a signed quartic, put \(b=9\tilde\alpha h^2 y^{-6}\) and subtract \(b\) in the definition of \(q\) before (544). The changes are \(v=R_0-3q+3w-b\), the addition of \(2tb\) in \(\dot q\), and \(\dot b=(2x-12t)b\). Thus (545) gains \(8bxt\) and \(\dot Z\) in the barrier proof gains \(-3b/2\). The initial quadratic coefficient of \(Z-\sqrt{1+4w}\) gains \(-b/(2\ell^2)\) in the limit at the pole, as follows from \(h=\ell+U_p\ell^3/12+\cdots,\ u=u_p-U'_p\ell^2/18+\cdots\). For \(b\ge0\) both signs improve in the required region \(xt\ge0\). This proves interior decrease from both poles and the existence of a minimum for all positive quartics.

It also works for \(|b|/w=|\alpha|L^2 f^4\le1/32\). At barrier contact the additional term is at most \(3w/64\), within the strict margin in §150. In its integrand proof use \(d_0=(w+b)/t^2\) instead of \(w/t^2\). Now \(w\le(32/31)d_0t^2\). In the squared comparison replace \(4d_0C^2\) in the leading coefficient by \((128/31)d_0C^2\), retaining \(A_0=39/2+9d_0,\ C=20-8d_0\). This leading coefficient is positive on \([0,1/2],[1/2,1],[1,5/2]\) by positive rational Bernstein coefficients on each. The discriminant is negative up to \(1/2\) and the middle coefficient is positive above it up to \(5/2\), by the same exact check. Above \(5/2\) the original sign is immediate. Consequently there are five growing axial-symmetry-breaking modes for the negative quartic too when both explicit bounds \(e\le10^{-4}\) and \(|\alpha|L^2 f_{\max}^4\le1/32\) hold.

*[Omitted from this document: solution.md lines 3834–3836: the paragraph of §153 that begins "To remove the latter bound" (the existential threshold for either sign, which is argued and not claimed).]*

The angular group argument at the end of §118 exhausts the symmetry alternatives on \(S^3\). A two-dimensional effective connected isometry group is a torus. An effective group of dimension at least three on a nonconstant-warp solution acts transitively and isotropically on the two-dimensional regular leaves, so the metric is locally conformally flat. Conversely the Cotton and two-cap argument in §110 reduces any such conformally flat solution to the axial case. Apply §§148–149 in the toric case. A constant warp makes the angular metric round, with the growing round quadrupole in Maxwell and at nonnegative quartic. Section 145 supplies the block electric field for the regular static near-horizon limit. These arguments prove the theorem.

The sign in (555) is analytic. As a separate test, two independently shot smooth caps were matched on three unequal-pole geometries near the odd degree-three branch. The three static scalar quadratic forms on \(T_+\), divided by \(\int h^2 T_+^2\) in round reference units, were \(-2.479688535,-4.473917186,-4.097413919\) for zero, positive and negative quartic respectively. Independent differentiation of the trial and direct integration of (555) use quadrature split at every zero. Refining the cap solutions and the trial derivative changed the quotients by less than \(2\times10^{-9}\). These are scalar trial values whose signs lift to the physical problem. The targeted post-cutoff arXiv query returned one paper on accelerating Kerr–Newman–NUT equilibria in a Bertotti–Robinson background. Its abstract gives no such static AdS endpoint theorem. [Exact identity, sign certificates and unequal-pole checks](verify/solution/axial_hessian_test.py) · Archived search and abstract [not included: `data/arxiv_axial_hessian_recent.xml`]

*[Omitted from this document: solution.md lines 3840–6458: §§154–213.]*

*[solution.md, lines 6459–6497: §214, complete]*

## 214. Exactly which growing modes of the order-one throat oscillate

The warp-ratio-16 limit (488) has **74 real gravitoelectric polarizations below the unit-AdS₂ Breitenlohner–Freedman bound**. Their Fourier weights around the broken circle are \(m=2,\ldots,38\), with two phases at each weight. The other two growing polarizations, at \(m=39\), have distinct real exponents. The most negative mass occurs at \(m=15\). These counts and the strict ordering of the masses at \(20\le m\le38\) persist on sufficiently weak quartic branches with limiting shape sufficiently close to \(k=2\). Here and below this is the time-orthogonal, static electric problem on the unquotiented sphere.

The following intervals enclose physical masses at the limiting metric. They use rational tests and the index (45).

| \(m\) | Lower bound for \(\lambda_m\) | Upper bound for \(\lambda_m\) |
|---|---:|---:|
| 2 | \(-1.297338087\) | \(-1.297338086\) |
| 15 | \(-3.061603758\) | \(-3.061603757\) |
| 20 | \(-2.933643903\) | \(-2.933643902\) |
| 38 | \(-0.375866518\) | \(-0.375866496\) |
| 39 | \(-0.147862349\) | \(-0.147862285\) |

**Proof.** In a single complex weight, or equivalently one reflection-even real phase, (45) counts exactly one negative eigenvalue for \(2\le m\le39\). Extend the physical self-adjoint mass operator by zero on the null gauge and flux directions in §6. The remainder of its spectrum is nonnegative. We describe the test that bounds the negative eigenvalue from both sides despite those null directions.

Use \(x=\sin^2\theta,\ p=k(1-x)+x/k,\ B=p^2/4,\ e=\sqrt3/4\) in (16)–(19), with \(G\) from (488) at \(k=2\). For a trace-free angular tensor \(H\) and warp fraction \(P\), choose \(X^\flat=B(\operatorname{div}H-dP)/(4e)\). This satisfies the warp equation (18), so \(P\) is the stationary warp for this trial. Let \(I=\operatorname{div}X\), and define a symmetric tensor, modulo addition of a multiple of \(G\), by
\[
 \mathcal E_{ij}=\delta{\rm Ric}_{ij}[H]-\nabla_i\nabla_jP
 +\delta\Gamma^l_{ij}[H]\partial_l\log B
 -\partial_{(i}\log B\,\partial_{j)}P
 -\frac{2e^2}{3B^2}H_{ij}.
\]
With kinetic inner product (17), the action of the mass operator is
\[
       \mathcal L(H,X)=
       \left(2B\,\mathcal E_{\rm TF},\
                        -\nabla(BI+eP)\right).                       \tag{733}
\]
Indeed the trace-free variation of the mixed-index angular Einstein equation gives \(B\mathcal E_{\rm TF}\) paired with a test tensor. In physical covariant slots the term proportional to \(H\) includes the variation of the trace-free projection of the background isotropic equation. The flux test is \(4\int\operatorname{div}\overline X_{\rm test}(BI+eP)\), by twice varying the last term in (16) at fixed coordinate density and angular determinant. The terms from varying the already stationary warp vanish. Integration by parts and division by the two kinetic factors in (17) give (733). In particular it is legitimate to test the residual on the unprojected smooth field.

Put \(\zeta=\sqrt{x}e^{i\psi}\). Before taking its trace-free part, choose the tensor to be \(\zeta^{m-2}\) times a combination of \(d\zeta^2,\ d\zeta\mathbin{\odot}(\zeta\,dx),\ (\zeta\,dx)^2\), where \(\odot\) is the averaged symmetric product. Take \(P=\zeta^m d(x)\). The four coefficient functions are real polynomials of degree at most eleven. These fields are smooth at both axes. Floating point generalized Ritz vectors only select integer coefficients in the basis \(P_j^{(0,m-2)}(2x-1)\). All inequalities below are checked after rounding the coefficients. The exact kinetic norm \(K\), expectation \(N=\langle u,\mathcal Lu\rangle\) and squared residual \(W=\|(\mathcal L-c)u\|^2\), for \(u=(H,X)\) and a rational center \(c\), are three one-dimensional integrals. The constant sphere-volume factor cancels. Stripping \(x^{(m-2)/2}e^{im\psi}\) replaces the radial derivative on a mode coefficient by \(\partial_x+(m-2)/(2x)\). The background is differentiated ordinarily. Each contracted integrand, including the restored factor \(x^{m-2}\), has only a monomial denominator in \(p\). The program verifies this by exact polynomial cancellation. All moments are rational plus a rational multiple of \(\log k\), by integration from \(1/k\) to \(k\). Enclose the logarithm by integrating the first 300 terms of the geometric series for \(2/(1-z^2)\) up to \(z=(k-1)/(k+1)\), and bound the remainder by \(2z^{601}/[601(1-z^2)]\).

For \(r=N/K<0\), the spectral expectation of \((\mathcal L-\lambda_m)\mathcal L\) is nonnegative since there is just one negative eigenvalue. Thus the variance bounds \((-\!r)(r-\lambda_m)\), and the trial gives
\[
          r-\frac{W/K}{-r}\ \le\ \lambda_m\ \le\ r .                \tag{734}
\]
The ratio of two affine functions of the enclosed log with positive denominator attains its extrema at the two endpoints. The 38 resulting rational comparisons put weights 2 through 38 strictly below \(-1/4\), and 39 strictly above it. All interval widths are below \(10^{-7}\). An independent electric formulation solves the angular, mixed, Maxwell and fibre rows without using (733) or the variance bound. It gives, for example, \(-2.933643902516\) and \(-0.147862285702\) at 20 and 39. The finite-coupling persistence follows from the compact angular form, the gap off the symmetry kernel and the positive lifted toric root in §15. No extrapolation in a numerical angular cutoff enters (734). [Exact intervals and independent component solve](verify/solution/warped_bf_spectrum.py) · [Stationary index and gauge slice](#15-exact-number-and-symmetry-of-the-growing-modes)


*[Omitted from this document: solution.md lines 6498–7454: §§215–246 (among them the run's headline result §244), none of which is claimed.]*

