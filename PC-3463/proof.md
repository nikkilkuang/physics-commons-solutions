# Charged rotating black holes of five-dimensional pure Einstein–Maxwell theory: the four-parameter family exists, and it has no closed form of two precisely defined kinds

Physics Commons problem PC-3463 (*Exact charged rotating Myers–Perry black hole in five-dimensional pure Einstein–Maxwell theory*). **Claim type: negative result.**

This document is the primary text of the submission. Part I (§§1–9) was written for this submission from the write-up of an autonomous AI run (Claude Opus 5.6, 24 h, alone). Part II reproduces, verbatim, the passages of that write-up on which the claimed results depend. It keeps the agent's own numbers of sections, theorems, lemmas and equations, and it is cited here as **App. §n**. Inside the statements quoted from Part II, "§n" also means App. §n. Part II begins with a note that lists the editorial changes and two corrections (E1, E2).

Conventions (those of the agent's write-up, App. §0.1 and §1). Pure Einstein–Maxwell theory in five dimensions, `S=(1/16πG)∫√−g(R−F_{μν}F^{μν})`, Λ=0, no Chern–Simons term. RNT is the Reissner–Nordström–Tangherlini black hole. `M, Q, J₁, J₂` are mass, charge and the angular momenta in the two rotation planes. The parameters of RNT are written `x_± = r_±²`, `s=x_++x_-`, `q=√(x_+x_-)`. For Myers–Perry, and for small charge, `m, a₁, a₂` are the Myers–Perry parameters with the same `M, J₁, J₂` (App. §9.23, *Notation*). There `q` is a constant multiple of `Q`. "Non-extremal" means a non-degenerate horizon.

---

## 1. Claim

**Result.** For 5D Einstein–Maxwell theory (Λ=0, no Chern–Simons term) we give proofs, not yet refereed, with computer-algebra steps and numerical checks, that: (1) asymptotically flat stationary U(1)²-symmetric black holes with regular non-extremal S³ horizon and independent M, Q, J₁, J₂ exist as a real-analytic family on an open connected region containing all non-extremal Reissner–Nordström–Tangherlini and Myers–Perry black holes; (2) a finite formula built from differentially algebraic functions (elementary, hypergeometric, Heun, Painlevé, …) with finitely many adjustable constants gives the metric, in any coordinates, only on a proper analytic subset of this region; (3) the magnetic moments are not algebraic in M, Q, J₁, J₂, so no coordinates and parameters make all Killing-field scalar products and potentials algebraic.

The problem asks for the family in closed analytic form. The answer here is negative: the family exists, but it cannot be written in closed form within the classes stated in §2. The problem does not define "closed analytic form", so the negative answer holds only for these classes (§4). No metric of the family is given beyond low orders of perturbation theory.

---

## 2. Claimed results

*Status labels.* **Proved** means that the agent wrote a complete argument by hand. These arguments have not been refereed, and no human has checked them (§7). **Computer-assisted** means that one step of the proof is an exact symbolic computation by a script in `verify/code/`. The step is named in each case. Numerical computations are never part of a proof here; they serve as independent checks.

### Result 1 (existence and local uniqueness): Theorem 2 of App. §0.2

**Theorem 2 (existence).** (i) *Equal angular momenta.* For every non-extremal charged RNT there is `J₀>0` such that for `|J|<J₀` pure Einstein–Maxwell theory has an asymptotically flat black hole with `J₁=J₂`, regular S³ horizon and regular exterior. It is unique near RNT in the U(2)-symmetric class and real-analytic in `(x_+,q,J)`, equivalently in `(M,Q,J)`.
(ii) *Independent angular momenta.* Every non-extremal charged RNT has a neighbourhood in the space of parameters `(M,Q,J₁,J₂)` on which there is a real-analytic four-parameter family of stationary, `U(1)²`-symmetric, asymptotically flat black holes with exactly these charges, a regular (bifurcate, non-extremal) horizon with cross-section S³ and a regular exterior. It reduces to RNT for `J₁=J₂=0` and to the family (i) for `J₁=J₂`.
(iii) *A region containing both limits.* Let `𝒫` be the set of the parameters `(M,Q,J₁,J₂)` of all non-extremal RNT black holes (`J₁=J₂=0`, `Q=0` included) and of all non-extremal Myers–Perry black holes (`Q=0`, arbitrary `J₁,J₂`). There are a connected open set `𝒰⊃𝒫` and a real-analytic family of black holes with the properties in (ii), parametrised by `𝒰`, that consists of the RNT solutions for `J₁=J₂=0` and of the Myers–Perry solutions for `Q=0`. Its members with `J₁=J₂` are U(2)-symmetric. The slices `{(Q,J₁,J₂) : (M,Q,J₁,J₂)∈𝒰}` are connected for all `M`.
(iv) *Local uniqueness.* Consider stationary asymptotically flat black holes with a connected regular bifurcate horizon with cross-section S³ which is a Killing horizon of a symmetry `∂_t+Ω`, `Ω∈so(4)`. (For analytic black holes the existence of this symmetry is part of the rigidity theorem [HIW].) Every such black hole that is sufficiently close to a non-extremal charged RNT black hole, in a norm that includes the horizon and infinity, is isometric to a member of the family (ii). No rotational symmetry other than `Ω` is assumed. (Precise statement: Proposition Q in §7.5.)

*Status.* **Proved.** It is computer-assisted at three steps: the reduced field equations of App. §1 (scripts 01, 08), the linearised equations (7.1), (7.2) in Proposition P (script 16) and the identities of App. §7.7 (script 25). The theory of Lockhart and McOwen and Kodama's theorem are quoted, not proved (§3). Part (iv) is local. It assumes that the horizon is a Killing horizon, and it measures closeness in a norm that includes the horizon and infinity. Global uniqueness is not claimed.

### Result 2 (no differentially algebraic formula for `J₁²≠J₂²`): Theorem 7 of App. §9.12

Definitions (App. §9.12):

**Differentially algebraic functions.** A meromorphic function `f(y₁,…,y_m)` on a polydisc is *differentially algebraic* if for every `a=1,…,m` it satisfies an equation `P_a(y,f,∂_af,∂_a²f,…,∂_a^rf)=0`, where `∂_a=∂/∂y_a` and `P_a≠0` is a polynomial with complex coefficients. The order `r` is arbitrary. For `m=1` a function without this property is called *hypertranscendental*.

**Notation.** Let `{i,k}={1,2}`. On the axis where `∂_{φ_k}=0` put `X_i=g(∂_{φ_i},∂_{φ_i})`, `𝔞_i=𝒜(∂_{φ_i})`, `𝔴_i=g(∂_t,∂_{φ_i})`. These are functions on a curve that are defined without reference to coordinates; `𝔞_i` and `𝔴_i` can be regarded as functions of `X_i`.

**Theorem 7.** (i) Let `j₁²≠j₂²` (`j₂=0` is allowed), and let `|Q|/M` have an arbitrary value in the non-extremal range `Q≠0` of RNT. The black holes with parameters `(M,Q,αj₁,αj₂)`, `0<α<α₀`, of Theorem 2(ii) have for all `α` outside an at most countable set the following properties.
 (A) There is an `i∈{1,2}`, independent of `α`, such that the functions `𝔞_i(X_i)` and `𝔴_i(X_i)` are hypertranscendental: they do not satisfy any algebraic differential equation, of whatever order, with coefficients in `ℂ(X_i)`. If `j₂=0`, this is true for `i=1`. *[One sentence on Theorem 8(iv) omitted here; see Note E2 in Part II.]*
 (B) There are no coordinates `y₁,…,y₅` on any open subset of the exterior region in which all components `g_ab(y)` of the metric are differentially algebraic functions.
(ii) Let `𝒰` be the region of Theorem 2(iii). For all `(M,Q,J₁,J₂)∈𝒰` outside a countable union of proper real-analytic subsets, (A) holds for `i=1` and for `i=2`, and (B) holds. For a single spin, let `𝒰^s=𝒰∩{J₂=0}`; this is a connected set that contains the RNT and the Myers–Perry black holes with `J₂=0` (§7.7). For all `(M,Q,J₁,0)∈𝒰^s` outside a countable union of proper real-analytic subsets of `𝒰^s`, (A) holds for `i=1`, and (B) holds.
(iii) *A single formula: no exceptions for slow rotation.* Let `F_ab(y;c)` be analytic functions of `y=(y₁,…,y₅)` and of finitely many constants `c=(c₁,…,c_L)` on a connected domain (or, if they are multivalued, on a connected covering of one; branches that are not connected by continuation in `(y,c)` count as different formulas, and finitely many formulas may be admitted at once), which for every fixed `c` are differentially algebraic functions of `y`; for example a finite formula with elementary, elliptic, hypergeometric or Heun functions, in which `c` comprises all constants, moduli and indices. Consider the set of all parameters `p∈𝒰` for which there is a value of `c` such that the `F_ab(·;c)` are the components of the metric in some coordinates on some open subset of the exterior region. It is contained in *one* proper real-analytic subset of `𝒰`. For the black holes in (i) only finitely many values of `α` in every interval `(0,α₁]`, `α₁<α₀`, are possible. So there is an `α_F>0`, which depends on the formula and on `M,Q,j₁,j₂`, such that *no* black hole with `0<α<α_F` is given by this formula, whatever the values of its constants are.

In words: for almost all parameters (ii), and for the slowly rotating black holes of (i) outside a countable set of `α`, the metric components are not all differentially algebraic, in any coordinates. A single formula of this kind, with any finite number of constants, covers at most one proper real-analytic subset of the parameters and no black hole with `0<α<α_F` (iii). For `J₁=±J₂` the hypothesis fails, and Theorem 7 says nothing (Result 3 covers that case for algebraic functions).

*Status.* **Proved.** It is computer-assisted at one step, the residues (9.27) (script 28 C). The other equations of App. §9.13 are derived in the text and checked by scripts 28, 29 and 32. Only part (A) "for some `i`" is claimed. The sentence in (A) that extends it to every `i` relies on Theorem 8, which is not claimed (Note E2). Part (ii) does not need it. Statements about a single black hole hold for parameters outside an exceptional set (a countable union of proper analytic subsets, or a countable set of `α`). That set is not described further and may be dense.

### Result 3 (equal angular momenta: no algebraic solution): Theorem 13 of App. §9.19

**Theorem 13.** Consider solutions (1.1) of the field equations of pure Einstein–Maxwell theory with `J₁=±J₂`, `Q≠0`, `J≠0`, i.e. `q≠0` and `J≠0` in (1.2), for which `A` is not constant.
(i) No other restriction on the constants is made; neither a horizon nor regularity nor asymptotic flatness is assumed. *If `A,B,F,G` are algebraic functions of some radial coordinate, then `B` and `b` are constant.* For real fields with `A>0` and `B>0` these solutions are, with a suitable coordinate `ρ` and a suitable unit of time,

`A=ρ² ,   F=1/G=1−2μ/ρ+A₀/ρ²`   with a constant `μ` and

* (I) `B=|q|/4`, `b=−J/(2q)`, `A₀=|q|/4+J²/q²`, or
* (II) `b=±q/(8√B)`, `J=∓(B^{3/2}+3q²/(16√B))`, `A₀=B/2+3q²/(32B)`.

*In particular the functions `A,B,F,G` of an asymptotically flat solution with `J₁=±J₂≠0`, `Q≠0` are not all algebraic functions of any radial coordinate, for any values of `M,Q,J`.*
(ii) *If the solution is asymptotically flat and non-extremal, like every asymptotically flat black hole of the form (1.1) with a non-degenerate horizon, then `B` is not an algebraic function of `A`.* So for every non-extremal asymptotically flat black hole (1.1) with `Q≠0`, `J≠0`, whatever the values of `M,Q,J` are, already the relation between the squared radii of the base and of the fibres of the squashed three-spheres, a geometric invariant of the solution, is transcendental.

*Status.* **Proved.** Part (i) is proved by hand from the reduced equations of App. §1. The case analysis at a pole of `b` is repeated by exact elimination (script 36 B), and the solutions with constant `B, b` are checked in the five-dimensional equations (script 36 C). The equations (9.56)–(9.58) that both parts use are checked by script 36 A. Part (ii) is **computer-assisted**: the coefficients of the Jacobian (9.59), and the fact that they have no common zero, come from exact series and Gröbner bases (script 36 D). Theorem 13 holds for all values of `M, Q≠0, J≠0`, without exceptional parameters. It excludes only *algebraic* functions of a radial coordinate. Theorem 7 does not apply to `J₁=±J₂`.

### Result 4 (magnetic moments, and no algebraic form for the Killing-field data): Theorem 17(i) and parts (i)–(iii) of its corollary, App. §9.23

*Notation.* `m,a₁,a₂`: parameters of the Myers–Perry black hole with the given `M,J₁,J₂` (`m=8G_NM/(3π)`, `4G_N|J_i|/π=m|a_i|`); `x_±` are the zeros of `Δ=(x+a₁²)(x+a₂²)−mx`, `δ=x_+−x_-`, `x_+x_-=a₁²a₂²`, `x_++x_-=m−a₁²−a₂²`; `c_i=x_++a_i²`, so `c₁c₂=mx_+`. The charge parameter `q`, a constant multiple of `Q`, is defined by `𝒜_t=±√3q/(2x)+…` at infinity, `𝒜→0`, where `x` is the square of the asymptotic radius. `ξ_H=∂_t+Ω₁∂_{φ₁}+Ω₂∂_{φ₂}` is the generator of the horizon, `κ_H` the surface gravity, `Â=(area of the horizon)/(2π²)`, and `g_i` are the gyromagnetic ratios defined in §7.6.

**Theorem 17.** Let `(M,J₁,J₂)` be the parameters of a non-extremal Myers–Perry black hole. For the black holes of Theorem 2(iii) with the parameters `(M,Q,J₁,J₂)` the following holds for `Q→0`.
(i) For `J_i≠0`, `{i,k}={1,2}`,

`g_i = 3 + q² { 3/m² + 2(a₁²+a₂²−x_-)/(m²x_+) − 4/(mc_k) + (2/(c_i−c_k)²)[ (c_i−c_k)/c_k − ln(c_i/c_k) ] } + O(q⁴)` ;         (9.70)

for `a₁²=a₂²` the last term is to be replaced by its limit `1/c_k²`.

**Corollary (global quantities).** Let `μ_i` be the magnetic moments (§7.6) of the black holes of Theorem 2(iii).
(i) `μ_i`, `i=1,2`, is on no open subset of `𝒰` an algebraic function of `M,Q,J₁,J₂`: if `P` is a polynomial and `P(M,Q,J₁,J₂,μ_i)=0` for all black holes with parameters in a non-empty open subset of `𝒰`, then `P=0`. For the black holes with a single spin, `J₂=0`, the same holds for `μ₁` and polynomials in `M,Q,J₁,μ₁`.
(ii) So there is no parametrisation of the family, or of an open part of it, by parameters that vary in an open set of `ℝⁿ` (`n` arbitrary), for which `M,Q,J₁,J₂` and `μ₁` are algebraic functions of the parameters.
(iii) Let `ξ₀=∂_t`, `ξ_i=∂_{φ_i}`. There are no parameters `s=(s₁,…,s_n)`, varying in an open set of `ℝⁿ`, for an open part of the family and no coordinates `u,v` on an open part of the space of orbits – they may depend on `s` in any way – for which all `g(ξ_j,ξ_k)` and `𝒜(ξ_j)` (`𝒜→0` at infinity) are algebraic functions of `u,v,s`.

*Status.* **Proved.** It is computer-assisted at four steps:
- the comparison with the supergravity solution [CCLP] in App. §9.22, part (1), including (9.67) and the third-order source (script 39 A);
- the field equations (9.40) (script 33 A);
- the equation `P[z]=0` for the three test fields, the fluxes and the integrals (9.74) (script 40 A);
- the boundary term in step (1) of the proof of the corollary (script 40 A).

Script 40 B–E tests (9.70)–(9.72) numerically, among other things against nonlinear black holes with two different spins (App. §9.23, Remark 2). The corollary uses only Theorem 2(iii), with the analyticity proved in App. §§7.5, 7.7, and formula (9.70). It does not use Theorem 7. Theorem 17(ii), (iii) are in Part II, but they are not claimed; (iii) uses the first law, which is quoted. Part (iv) of the corollary (equal spins) is not part of this submission.

*Prior work.* The leading value `g_i=3` is due to Aliev and Frolov [AF]. For `J₁=±J₂` the `q²` term of (9.72) is in Navarro-Lérida [NL]: under the identifications of Note E1 it agrees with formula (12) there (extremal case) and with formula (13) up to a factor 1/3. In [NL]'s own symbols, its formulas (12) and (13) differ by this factor at extremality (Note E1). We do not claim an error in [NL]. For two different spins, and for `J₂=0`, the run found no earlier formula. The logarithm in (9.70) appears only for `J₁²≠J₂²`, and it is what the corollary uses.

*Timing.* Theorem 17 and its corollary were written in the last hour of the 24-hour run (§6).

---

## 3. Proofs: where they are, what they use, and what to check first

| Result | Proof in Part II | Uses |
|---|---|---|
| Thm 2(i) | App. §5 | the reduced equations of §1; the operator `L₀` of (0.2); analytic implicit function theorem |
| Thm 2(ii) | App. §7.5 | Proposition P and Corollary P (§§7.1, 7.2); slow-rotation solution §7.3; Lockhart–McOwen theory via [Kar]; analytic implicit function theorem; elliptic regularity |
| Thm 2(iii) | App. §7.7 | Proposition P′ (non-degeneracy of Myers–Perry), with the same linear theory as §7.5 |
| Thm 2(iv) | Proposition Q in App. §7.5 | Proposition P (whose even part quotes Kodama [K]) |
| Thm 7 | App. §§9.12, 9.13 (Lemma W, Steps 0–7, Lemmas G1–G3) | Thm 2(ii), (iii); Proposition P; the slow-rotation solution of §§2, 7.3, in particular (7.3)–(7.6); Lemma B (§3); differential Galois theory [Si] |
| Thm 13 | App. §9.19 | only the reduced equations of §1 |
| Thm 17(i), corollary (i)–(iii) | App. §9.23 | Thm 2(iii); Proposition P′; part (1) of the proof in App. §9.22; the coordinates of §9.21; (9.40) of §9.16; [CCLP] |

**Quoted, not proved.**
- *Lockhart–McOwen theory* of elliptic operators between weighted Sobolev spaces on an asymptotically conical end: Fredholm property and critical rates (App. §7.5). The run quotes it only through the exposition in Karigiannis [Kar], which is a paper on G₂ manifolds. The original papers were not opened. Theorem 2(ii)–(iv), and through them Theorems 7 and 17, depend on it.
- *Kodama's theorem* [K, Theorem 1]: a regular static perturbation of the vacuum Schwarzschild–Tangherlini black hole is a variation of the mass, up to gauge. It is used in the even part of Proposition P. By the Remark at the end of App. §7.1, perturbations invariant under `∂_{φ₁}, ∂_{φ₂}` can be treated without it. Those are sufficient for Theorems 2(ii) and 7. Theorem 2(iv), which assumes no rotational symmetry, uses it.
- *Textbook results*: the analytic implicit function theorem, elliptic regularity, Picard–Vessiot theory and Schlesinger's theorem (as stated in [Si]), Sard's theorem, Stokes' theorem.
- *Motivation only*: the rigidity theorem of Hollands, Ishibashi and Wald [HIW] (why a Killing horizon is assumed in Theorem 2(iv)); the method of Chruściel, Delay and Klinger [CDK] (complex fields and the implicit function theorem, for Λ<0), whose idea §7.5 follows.
- *Not used by the claimed results*: the first law [Wa, GMT] (only for Theorem 17(iii)); Khovanskii's theorem [Kh] (only for the unclaimed Theorems 1(i) and 3); [BP, Lemma 3.4] and Hölder's theorem [Hö] (examples in App. §9.12).

**Steps that experts should check first.**
1. *App. §7.5*, the existence proof for independent `J₁, J₂`. This is the analytic implicit function argument for complex-valued fields on the Wick-rotated exterior in weighted spaces: the gauge fixing, the claim that the linearised operator `P` is an isomorphism (non-degeneracy from Proposition P), and the return to Lorentzian signature. Everything else rests on it, and it was checked only by AI agents.
2. *Lemmas G2 and G3 in App. §9.13.* The logarithm in the second-order metric (7.4) couples each level of odd harmonics to the next one, and this coupling makes infinitely many inequivalent sectors active. It rests on the residues (9.27) (computer algebra, script 28 C). The pilot review checked these steps only at the level of the argument and did not recompute the residues.
3. *Lemma G1 (9.37)*, the monodromy traces that make the sectors inequivalent. The pilot reviewer recomputed it with its own code (§7).

---

## 4. What is not claimed

- **Other theorems of the run.** Theorems 1, 3, 4, 5 (Chern–Simons coupling), 6, 8–12 and 14–16, Corollary U (to Theorem 6), Corollary Q (App. §9.15), the corollary to Theorems 15, 16, and the second proof in the run's appendix file. These use less standard methods (nonlinear holonomy; functions of at most four variables; integrals along coordinates; Weyl-coordinate statements). They are not in this package and are not part of this submission.
- **Within the claimed sections:** Theorem 7(A) for *every* `i` (Note E2); Theorem 17(ii), (iii); part (iv) of the corollary to Theorem 17; formula (7.11) for the gyromagnetic ratio at slow rotation and its comparison with the numerical results of [KNP] (App. §7.6, not included).
- **No closed form in a wider sense.** Theorem 7 excludes formulas built from differentially algebraic functions with finitely many constants. It does not exclude functions that are not differentially algebraic, such as `Γ` of a coordinate. The corollary to Theorem 17 excludes only expressions that are algebraic in the coordinates *and* the parameters; it does not exclude, for example, formulas with the logarithm of (9.70). Theorem 13 excludes only algebraic functions of a radial coordinate.
- **Single black holes.** For a single black hole, Theorem 7 gives no statement for parameters in its exceptional set, which is not described further. Theorem 13 has no exceptions, but it concerns only `J₁=±J₂`.
- **Extremal black holes and global uniqueness.** They are not treated. The family is constructed only on the region `𝒰` of Theorem 2(iii), not for all non-extremal parameters.
- **[NL].** No error in the letter [NL] is claimed (Note E1).

---

## 5. Prior and related work

*Status of the problem.* The problem's sources say that the family is not known in closed form: Kunduri and Lucietti [KL, §6.3.2] and Colling and Liu [CL, §1]. Gambino, Riccioni and Sanz Sanchis [GRS] write that these black holes "remain unknown in closed form". Horowitz and Santos [HS] find non-integer scaling dimensions at extremality, which "likely explains" this. Mao and Lü [ML] find that general analytic solutions "are unlikely to exist". None of these gives a proof.

*Restricted forms.* Fröb, Khavkine, Málek and Pravda [FKMP] show for equal spins that the Weyl tensor is algebraically general, which excludes a Kerr–Schild form with a geodesic Kerr–Schild vector. Ortaggio and Srinivasan [OS] extend the no-go result for charged Kerr–Schild metrics. Fan, Liang and Mei [FLM] reduce the problem to two functions and expand them in series. These works exclude particular forms of the metric; the results here exclude classes of functions. Matsuno, Ishihara, Kimura and Tatsuoka [MIKT] found exact charged rotating black holes of pure 5D Einstein–Maxwell theory with a compact extra dimension. Those are not asymptotically flat and do not conflict with the results here.

*Perturbative and numerical solutions.* Navarro-Lérida [NL] and Allahverdizadeh, Kunz and Navarro-Lérida [AKN] solved the expansion in the charge about Myers–Perry for equal spins. They give the fields of third and fourth order for extremal black holes and a formula for the gyromagnetic ratio; see Result 4 and Note E1. Aliev [A] treats first order in the rotation, and Aliev and Frolov [AF] first order in the charge (`g_i=3`). Kunz, Navarro-Lérida and Petersen [KNP] (one spin and two equal spins) and Kunz, Navarro-Lérida and Viebahn [KNV] (equal spins, all odd dimensions) computed these black holes numerically. That is strong evidence that the family exists; Theorem 2 gives a proof near the two limits. The run compared its slow-rotation formula (7.11) with the published curves of [KNP] (App. §7.6, not included and not claimed). It found agreement within a few per cent. The largest deviation, for one spin, it attributed to an offset of the published curves at zero rotation, which [KNP] themselves attribute to numerical inaccuracy.

*Methods.* The implicit-function construction with complex fields is that of Chruściel, Delay and Klinger [CDK], who treat Λ<0. In the vacuum, uniqueness of Myers–Perry follows from the harmonic-map structure of the reduced equations [MI]; Proposition P′ uses this structure only for the linearised equations (App. §7.7). Hypertranscendence theorems are classically about functions with functional equations, such as `Γ` [Hö]. The run knows no earlier use of differential Galois groups of the radial equations, acting on a perturbation series, to prove hypertranscendence of a family of solutions of the Einstein equations.

*Physics Commons.* On 2026-12-26 there were no earlier submissions on PC-3463.

*Searches at drafting time (2026-12-26).* The run searched INSPIRE and arXiv up to 2026-12-24 (App. §11, not included). During the preparation of this submission, INSPIRE was searched again for titles since December 2026 (Einstein–Maxwell and rotating; five-dimensional or Myers–Perry together with charged or Einstein–Maxwell; Myers–Perry; charged rotating), and the arXiv API for abstracts containing Einstein–Maxwell, rotating and five-dimensional. No closed form, no existence proof and no no-go theorem for asymptotically flat black holes of this theory was found. The nearest items concern other theories (supergravity), other asymptotics or other questions, among them [C] (a magnetic Bertotti–Robinson background) and [LR] (solutions with a compact direction). Two queries for papers citing [NL] and [CL] were malformed and returned unrelated results, so citations were not searched again.

---

## 6. How the text came about

The run was autonomous. Claude Opus 5.6 worked alone in Claude Code for 24 hours (2026-12-23T09:01:56Z to 2026-12-24T08:56:24Z), with subagents of the same model, and with no human input. Its log is `log.md`. A window of its session record, the one in which the mechanism of Theorem 7 was found, is `trace/`.

- Theorem 2(i)–(iii) and a first form of Theorem 7 were written by 18:30 UTC on 2026-12-23, and Proposition Q (Theorem 2(iv)) at 22:17 UTC. The final Theorem 7 was found after 19:03 UTC (`trace/`), installed at 20:23 UTC and corrected after reviews at 21:49 UTC (log.md).
- Theorem 13 was written between 04:26 and 05:30 UTC on 2026-12-24.
- **Theorem 17 and its corollary were written in the last hour of the run.** The idea dates from 08:08 UTC on 2026-12-24; the theorem was installed at 08:31 and the corollary at 08:41; part (iv) of the corollary followed at 08:45, and the final installation at 08:49. The log ends at 08:55. Each part was reviewed within minutes, only by subagents of the same model (reviews 27–31 of the run).
- After the run, the write-up of 632 KB with 17 theorems and 40 scripts was cut down for this submission to the four results of §2. Part II consists of excerpts of it.

---

## 7. How this was checked

- **By the agent**, during the run: the scripts in `verify/code/`. They include exact checks of the reduced equations against the full five-dimensional equations, exact checks of the perturbative solutions in the full equations, the computer-algebra steps named in §2, and numerical solutions of the nonlinear equations (ODEs for equal spins, PDEs for two spins) that are compared with the perturbative formulas.
- **By 31 automated reviews by subagents of the same model**, during the run. They are **not independent**, and no human referee was involved. They found and corrected real errors, among them a false sentence about the order at which the theory first differs from minimal supergravity, in §9.23 (log.md, 08:31 UTC). In the run's own files they were called "independent adversarial reviews"; that wording is not used here.
- **By the pilot review** (a separate Claude session, 2026-12-24; not independent of the solver's model family). It reran the run's whole suite in a clean copy with Python 3.10.12; no check failed, and the outputs were identical to the stored ones apart from run times and numerical noise. It also checked several things with its own code:
  - Lemma G1, formula (9.37), by integrating the radial equations along loops in ℂ for one charge and three sectors; the traces agreed with the formula to about four digits;
  - Lemma B, by a search for Laurent-polynomial solutions of bounded degree;
  - the agreement of (9.72) with [NL] (12) and, with the factor of Note E1, with [NL] (13).

  Its own code is not part of this package. It read the argument of §§9.12–9.13, Theorem 13 and the proof of the corollary to Theorem 17, and found no gap. It asked for the changes made in this package. - **During the preparation of this submission** (Claude Code, Claude Opus 5.5): `verify/run.sh` was run from empty copies, in the pinned environment and in a fresh virtual environment made from `verify/requirements.txt` (§8). The statements in §2 were compared with the run's text, and the literature search of §5 was repeated. Before posting, the package is audited by a separate Claude Code agent.
- **No human has read the proofs or the code.** All checks so far were made by AI models of the same family as the solver, so their independence is limited.

---

## 8. Reproduction

`bash verify/run.sh` (Python 3.12 with the versions in `verify/requirements.txt`; about 3 minutes with 4 parallel jobs) runs the 46 script invocations behind §2 and Part II. It writes `verify/results/`, prints all results, and ends with `verify/code/check_results.py`, which compares each result file with the statements of the text and prints `46 result files, 0 failed`. `check_output.txt` is the output of this command. The scripts are the run's own, unchanged. The one exception is a one-line change in `check_results.py`: the minimum number of result files is now set by `verify/run.sh`, because the package contains only a subset of the run's scripts. See `README.md` for details.

---

## 9. References

Every work cited in Part I or Part II. arXiv identifiers link to the abstract pages. "Abstract only" marks works of which the run read only the abstract; none of them is used in a proof.

- [KL] H. K. Kunduri, J. Lucietti, arXiv:1306.2517, <https://arxiv.org/abs/1306.2517>
- [CL] A. Colling, J. Liu, arXiv:2606.26263, <https://arxiv.org/abs/2606.26263>
- [HS] G. T. Horowitz, J. E. Santos, arXiv:2411.07295, <https://arxiv.org/abs/2411.07295>
- [ML] Q.-Y. Mao, H. Lü, arXiv:2512.14829, <https://arxiv.org/abs/2512.14829>
- [NL] F. Navarro-Lérida, arXiv:0706.0591, <https://arxiv.org/abs/0706.0591>
- [AKN] M. Allahverdizadeh, J. Kunz, F. Navarro-Lérida, *Extremal charged rotating black holes in odd dimensions*, arXiv:1004.5050, <https://arxiv.org/abs/1004.5050>
- [GMT] J. P. Gauntlett, R. C. Myers, P. K. Townsend, *Black holes of D=5 supergravity*, arXiv:hep-th/9810204, <https://arxiv.org/abs/hep-th/9810204> (§2: first law and Smarr formula for the Einstein–Maxwell theory in `D` dimensions)
- [Wa] R. M. Wald, *Black hole entropy is Noether charge*, arXiv:gr-qc/9307038, <https://arxiv.org/abs/gr-qc/9307038> (first law)
- [FKMP] M. B. Fröb, I. Khavkine, T. Málek, V. Pravda, arXiv:2112.13266, <https://arxiv.org/abs/2112.13266>
- [OS] M. Ortaggio, A. Srinivasan, arXiv:2309.02900, <https://arxiv.org/abs/2309.02900>
- [FLM] H.-M. Fan, Z.-C. Liang, J. Mei, arXiv:1512.07066, <https://arxiv.org/abs/1512.07066>
- [GRS] C. Gambino, F. Riccioni, V. Sanz Sanchis, arXiv:2509.08456, <https://arxiv.org/abs/2509.08456>
- [MIKT] K. Matsuno, H. Ishihara, M. Kimura, T. Tatsuoka, arXiv:1208.5536, <https://arxiv.org/abs/1208.5536>
- [A] A. N. Aliev, hep-th/0604207, <https://arxiv.org/abs/hep-th/0604207>
- [AF] A. N. Aliev, V. P. Frolov, *Five dimensional rotating black hole in a uniform magnetic field. The gyromagnetic ratio*, hep-th/0401095, <https://arxiv.org/abs/hep-th/0401095>
- [KNP] J. Kunz, F. Navarro-Lérida, A. K. Petersen, gr-qc/0503010, <https://arxiv.org/abs/gr-qc/0503010>
- [KNV] J. Kunz, F. Navarro-Lérida, J. Viebahn, hep-th/0605075, <https://arxiv.org/abs/hep-th/0605075>
- [CCLP] Z.-W. Chong, M. Cvetič, H. Lü, C. N. Pope, hep-th/0506029, <https://arxiv.org/abs/hep-th/0506029>
- [CDK] P. T. Chruściel, E. Delay, P. Klinger, arXiv:1708.04947, <https://arxiv.org/abs/1708.04947>
- [Kar] S. Karigiannis, arXiv:0807.3346, <https://arxiv.org/abs/0807.3346> (exposition of the Lockhart–McOwen theory)
- [HIW] S. Hollands, A. Ishibashi, R. M. Wald, gr-qc/0605106, <https://arxiv.org/abs/gr-qc/0605106> (rigidity theorem; quoted in §7.2 and §7.5 only to motivate the assumption that the horizon is a Killing horizon)
- [EEF] H. Elvang, R. Emparan, P. Figueras, hep-th/0702111, <https://arxiv.org/abs/hep-th/0702111> (abstract only)
- [K] H. Kodama, hep-th/0403239, <https://arxiv.org/abs/hep-th/0403239>
- [KI] H. Kodama, A. Ishibashi, hep-th/0308128, <https://arxiv.org/abs/hep-th/0308128>
- [Kh] A. Khovanskii, arXiv:1904.03341, <https://arxiv.org/abs/1904.03341>
- [Si] M. F. Singer, "Introduction to the Galois Theory of Linear Differential Equations", arXiv:0712.4124, <https://arxiv.org/abs/0712.4124>
- [Hö] Wikipedia, "Hölder's theorem (differential algebra)" (the original paper was not opened), <https://en.wikipedia.org/wiki/H%C3%B6lder%27s_theorem_(differential_algebra)>
- [MI] Y. Morisawa, D. Ida, gr-qc/0401100, <https://arxiv.org/abs/gr-qc/0401100> (abstract only)
- [BP] D. Bertrand, A. Pillay, arXiv:0810.0383, <https://arxiv.org/abs/0810.0383> (Lemma 3.4 and the parts of the text needed for it)
- [KM] D. Korotkin, V. Matveev, gr-qc/9810041, <https://arxiv.org/abs/gr-qc/9810041> (abstract only)
- [C] A. Cisterna, arXiv:2612.20663, <https://arxiv.org/abs/2612.20663> (abstract only)
- [LR] F. S. N. Lobo, M. E. Rodrigues, "Exact Charged Black Holes in Compactified Einstein-Maxwell-Chern-Simons Gravity", arXiv:2612.38969, <https://arxiv.org/abs/2612.38969> (abstract only)

---

# Part II. The proofs, in the agent's words (excerpts of the run's write-up)

> **Note for this submission (not part of the agent's text).** Below are verbatim excerpts of the write-up (`solution.md`) of the autonomous run: every passage on which the claimed results of Part I depend, recursively, and nothing else except short connecting passages of the same sections. Sections, theorems, lemmas, equations, steps and remarks keep the agent's numbers, so the numbering has gaps. Inside Part II, "§n" means a section of the agent's text, not of Part I. The only editorial changes are:
> - omitted passages, marked *[Omitted from this document: …]* with a short description;
> - the tag " [not included]" after a reference to a theorem, section, remark, equation or file that is not reproduced, and " [partly not included]" after a reference to a list or range of theorems of which only some are reproduced;
> - the markers **[Note E1]** and **[Note E2]**, explained below.
>
> Part II was built by a script from the run's `solution.md`, by line ranges, with exactly these changes. The script and the full `solution.md` are kept with the records of this submission and are available on request.
>
> *What is claimed.* Part I, §2 says which statements are claimed. Part II also contains statements that are not claimed: the head of Theorem 1 (its formulas (0.1), (0.2) define `L₀` and `g_*`, which §§2, 3, 7.3 and 9.13 use), Lemma W(c), Theorem 17(ii), (iii) and the remarks after Theorems 7, 13 and 17. They are reproduced because they stand inside the claimed sections or are used by their proofs; they are not part of the claim. Where this note or Part I conflicts with the agent's text, the note and Part I take precedence.
>
> *Paths.* The agent's `code/` is `verify/code/` and its `results/` is `verify/results/`, written by `bash verify/run.sh`. Every script named below is in `verify/code/` and is run by `verify/run.sh`, except: scripts 12 (§5, a check of the continuation of the exact solution), 31 (examples for Lemma W(c)) and 38 A (§9.21, a check of `−det G` for Myers–Perry and [CCLP] in Weyl coordinates). They serve statements that are not claimed. In script 40 part B, the checks of the monodromy of `γ` belong to part (iv) of the corollary, which is not claimed. Script 20 is run only in its mode `nearmp`, whose solutions the test (D) after Theorem 17 uses.
>
> *Corrections.*
> - **E1** (§9.23, the remark *Known before* after (9.72)). This sentence says that a factor `1/3` "is missing in the arXiv version" of [NL], formula (13). The facts, in [NL]'s own symbols: [NL] parametrises the extremal Myers–Perry black holes by `M̂=2ν²`, `Ĵ=2ν³`, so that `η=√(M̂(M̂³−2Ĵ²))=0`. There its formula (13), `g=3+(M̂²−η)(M̂²+3η)q²/(M̂²(M̂²+η)²)+O(q⁴)`, gives `g=3+q²/(4ν⁴)`, and its formula (12) gives `g=3+q²/(12ν⁴)`, although [NL] states that (13) reduces to (12) for extremal solutions. Script 40 A checks that (9.72) for `J₁=±J₂` agrees with (12), and with (13) multiplied by `1/3`, if one sets `M̂=m/2`, `Ĵ=ma/2` and takes the charge of [NL] to be `(√3/2)q`. Only the arXiv version of [NL] was read; the published version was not checked. We do not claim an error in [NL], and we make no claim about which of its two formulas is misprinted. The credit to [NL] for the case `J₁=±J₂` stands.
> - **E2** (§9.12, Theorem 7(i)(A)). Only the statement for *some* `i` (for `i=1` if `j₂=0`) is claimed. The parenthetical sentence "By Theorem 8(iv) in §9.14 it is true for every `i` with `j_i≠0`" rests on Theorem 8, which is not part of this submission. Part (ii) of Theorem 7 (for almost all parameters, both `i`) does not use it: its proof applies part (i) to a single spin in each plane.

## 0. Results

### 0.1 Setting

Theory: `S = (1/16πG) ∫ √−g (R − F_{μν}F^{μν})` in five dimensions, Λ=0, no Chern–Simons term.
RNT is the Reissner–Nordström–Tangherlini solution. Its horizons are `r_±`, and we use `x = r²`, `x_± = r_±²`, `s = x_+ + x_-` (∝ mass), `q = √(x_+x_-) > 0` (∝ charge), `Δ = (x−x_+)(x−x_-)`. "Non-extremal charged RNT" means `0 < x_- < x_+`. `φ₁,φ₂` are the angles of the two rotation planes.

The problem asks for a closed-form family with independent `M, J₁, J₂, Q` that tends to RNT when `J₁, J₂ → 0` and to Myers–Perry when `Q→0`. Theorem 2 says that the family exists, Theorems 7–10 and 12 [partly not included] that it has no closed form.

For `J₁=±J₂` the situation is different, and Theorems 7–10 and 12 [partly not included] do not apply: the angular dependence is explicit, and the field equations are ordinary differential equations in the *areal coordinate* `x` (`x/4` is the coefficient of the round S² in the metric (1.1)), so that all metric functions satisfy algebraic differential equations. This case is treated in Theorems 6, 11, 13 and 14 [partly not included]. There `J = αs` is the rescaled angular momentum (`J₁=J₂=−πJ/G`), `B = g_ψψ` the squashing function and `√3 b = A_ψ` the magnetic potential. `x/4` and `B` are the squared radii of the base and the fibre of the squashed S³. So the relation between `x` and `B`, i.e. the function `B(x;J)`, is an invariant of the solution, independent of the choice of a radial coordinate.

### 0.2 Main results

**Theorem 2 (existence).** (i) *Equal angular momenta.* For every non-extremal charged RNT there is `J₀>0` such that for `|J|<J₀` pure Einstein–Maxwell theory has an asymptotically flat black hole with `J₁=J₂`, regular S³ horizon and regular exterior. It is unique near RNT in the U(2)-symmetric class and real-analytic in `(x_+,q,J)`, equivalently in `(M,Q,J)`.
(ii) *Independent angular momenta.* Every non-extremal charged RNT has a neighbourhood in the space of parameters `(M,Q,J₁,J₂)` on which there is a real-analytic four-parameter family of stationary, `U(1)²`-symmetric, asymptotically flat black holes with exactly these charges, a regular (bifurcate, non-extremal) horizon with cross-section S³ and a regular exterior. It reduces to RNT for `J₁=J₂=0` and to the family (i) for `J₁=J₂`.
(iii) *A region containing both limits.* Let `𝒫` be the set of the parameters `(M,Q,J₁,J₂)` of all non-extremal RNT black holes (`J₁=J₂=0`, `Q=0` included) and of all non-extremal Myers–Perry black holes (`Q=0`, arbitrary `J₁,J₂`). There are a connected open set `𝒰⊃𝒫` and a real-analytic family of black holes with the properties in (ii), parametrised by `𝒰`, that consists of the RNT solutions for `J₁=J₂=0` and of the Myers–Perry solutions for `Q=0`. Its members with `J₁=J₂` are U(2)-symmetric. The slices `{(Q,J₁,J₂) : (M,Q,J₁,J₂)∈𝒰}` are connected for all `M`.
(iv) *Local uniqueness.* Consider stationary asymptotically flat black holes with a connected regular bifurcate horizon with cross-section S³ which is a Killing horizon of a symmetry `∂_t+Ω`, `Ω∈so(4)`. (For analytic black holes the existence of this symmetry is part of the rigidity theorem [HIW].) Every such black hole that is sufficiently close to a non-extremal charged RNT black hole, in a norm that includes the horizon and infinity, is isometric to a member of the family (ii). No rotational symmetry other than `Ω` is assumed. (Precise statement: Proposition Q in §7.5.)

*[Omitted from this document: the definition of differentially algebraic functions and the summary statements of Theorems 7–16 in §0.2 (Theorem 7 is stated in §9.12 and Theorem 13 in §9.19 below), and §0.3.]*

### 0.4 Further results

**Theorem 1 (explicit solution through O(J³)).** For every non-extremal charged RNT background the regular asymptotically flat perturbation series with `J₁=J₂` is explicit through O(J³). Through O(J²) it involves only rational functions of `x` and `ln(1−x_-/x)` (formulas (2.3)–(2.6)). At O(J³), `b = αb₁ + α³b₃ + O(α⁵)` with `b₁ = −q/x` and

```
b₃ = ( −64/q + 32(s²+8q²)/(3 q s x) ) ln(1−x_-/x) + 32q/(3x²) + c₁/x − (1024 q³/(3s)) g_*(x),          (0.1)
L₀ g_* = 1/x⁴ ,     L₀ y := (Δ y'/x)' − (1/x + 3q²/x³) y        (a Heun operator).                       (0.2)
```

Here `g_*` is regular at `x_+` and vanishes at infinity; the constant `c₁` is given after (2.8).

*[Omitted from this document: parts (i), (ii) of Theorem 1, the statements of Theorems 3, 4, 5 and 17 in §0.4 (Theorem 17 is stated in §9.23 below), and §0.5 (a reading guide).]*

## 1. Reduction to ordinary differential equations

Field equations: `R_{μν} = 2(F_{μρ}F_ν{}^ρ − g_{μν}F²/6)`, `d⋆F = 0`.

After removal of the cross terms `dt dx`, `dx σ₃` and of `A_x` by coordinate and gauge transformations, the stationary U(2)-invariant fields are

```
ds² = −F dt² + G dx² + A(σ₁²+σ₂²) + B(σ₃ − ω dt)² ,    𝒜 = φ dt + √3 b σ₃ ,                             (1.1)
σ₁²+σ₂² = dθ²+sin²θ dφ² ,  σ₃ = dψ + cosθ dφ ,  ψ ~ ψ+4π ,
```

with functions of `x` only; `(σ₁²+σ₂²+σ₃²)/4` is the unit S³. The coordinate is fixed by `A = x/4`. RNT is

```
A = B = x/4,  F = Δ/x²,  G = x/(4Δ),  ω = b = 0,  φ = −√3 q/(2x) + const,   M = 3πs/(8G_N).
```

Put `P := A√(FB/G)`. The Maxwell equation for `φ` and the Einstein equation for `ω` integrate to

```
(P/F)(φ' + √3 ω b') = √3 q/8 ,     (P/F) B ω' = J + (3/2) q b .                                          (1.2)
```

`q` and `J` are the constants of integration (`J₁ = J₂ = −πJ/G_N`; normalisation and sign follow from the comparison with the known solution at λ=1 and from the first law, scripts 04 and 07). Define `h = ln(B/A)`, `V = P²/F`, `g = (3+xh')/2`, `B = (x/4)e^h` and

```
w   = −(x²/16)(2e^h − ½e^{2h}) + (J+(3/2)qb)²/(2B) + 3q²/32 + 6Bb² ,
S_h = (x²/8)(e^{2h}−e^h) − (J+(3/2)qb)²/B + 12Bb² ,
S_P = 2w + S_h = (3/16)[ x²(e^{2h}−2e^h) + q² + 32 x e^h b² ] ,
R_b = (q/8)(J+(3/2)qb) + B²b .
```

The remaining field equations are equivalent to

```
(h)  V h'' + [ V/x − xS_P/3 + 4xVb'²/B ] h' = S_h − 12Vb'²/B
(b)  V b'' + [ −xS_P/3 + 4xVb'²/B − Vh' ] b' = R_b
(U)  U := Vg²/x²  satisfies  U' = (U/g)[ h' + 3/(2x) − 6xb'²/B ] − (g/x) w
(P)  (ln P)' = 1/x − xS_P/(3V) + 4xb'²/B ,     F = P²/V ,   G = A²B/V .
```

*Derivation and check.* Inserting (1.1) in the action gives a one-dimensional Lagrangian. Eliminating `φ, ω` with (1.2) gives `L_eff = P·K − F w/P`, `K = F'B'/(2FB)+F'A'/(FA)+A'B'/(AB)+A'²/(2A²)−6b'²/B`, with the constraint `P²K+Fw=0`. Script 01 compares all Euler–Lagrange equations of the reduced Lagrangian with the directly computed 5D Einstein–Maxwell equations (agreement to 38 digits for random functions). Script 08 verifies in exact rational arithmetic that (h),(b),(U),(P) imply all Euler–Lagrange equations of `L_eff`. On RNT, `V = V₀ = x²Δ/16`, `U = 9Δ/64`.

---

## 2. Slow rotation through third order (hand derivation)

`(J,b)→(−J,−b)` is a symmetry, so with `J = αs`: `b = αb₁+α³b₃+…`, `h = α²h₂+…`, `V = V₀+α²V₂+…`. The background `(x_+,q)` is kept fixed. For any power,

```
L₀(xⁿ) = (n²−1) x^{n−1} − s n(n−1) x^{n−2} + q²(n−3)(n+1) x^{n−3} .                                      (2.1)
```

**O(α).** (b) gives `L₀b₁ = 2qs/x³`; by (2.1) `L₀(1/x) = −2s/x³`, so `b₁ = −q/x`. Also `ω₁ = −8s/x²+8q²/x³`. (To this order the solution, for two independent angular momenta, was found by Aliev [A].)

**O(α²).** With `J+(3/2)qb₁ → s − 3q²/(2x)` equation (h) becomes

```
(Δh₂')' − 2h₂ = −(64/x⁵)[ s²x² − (15/4)q²s x + 3q⁴ ] .                                                  (2.2)
```

The solution that is regular at `x_+` and vanishes at infinity is, with `ℓ := ln(1−x_-/x)`,

```
h₂ = −(64/q²)[ (x−s/2)ℓ + x_- ] + 32/x + 16s/x² − 16q²/x³ .                                             (2.3)
```

(Use `(Δh')'−2h = (n−1)(n+2)xⁿ − sn²x^{n−1} + q²n(n−1)x^{n−2}` for `h=xⁿ`, and `= −q²/x − sq²/(2x²)` for `h=(x−s/2)ℓ+x_-`.) It is regular at the outer horizon but has a logarithm at the *inner* one:

```
K := lim_{x→x_-} (x−x_-) h₂'(x) = 32(x_+−x_-)/(x_+x_-) ≠ 0 .                                            (2.4)
```

Equation (U) at O(α²) integrates in closed form because `(2x−s)h₂'+2h₂ = ((2x−s)h₂)'`:

```
V₂/x³ = (2x−s)h₂/48 − Δh₂'/24 + (2s²/3+q²)/x² − 5q²s/(3x³) + q⁴/x⁴ + C₁ ,                               (2.5)
C₁ = [ 2(x_+−x_-)² ln(1−x_-/x_+) − q² − 3x_-² ]/(3q²)      (from V₂(x_+)=0; it enters (2.6), (2.7), c₁ and (7.3), but not (2.8)).
```

For completeness, with `l_p = ln(1−x_-/x_+)`, `F = (Δ/x²)(1+α²F₂)`, `P = (Δ/4)(1+α²P₂)`:

```
P₂ = { 16[ 2l_p(x_+−x_-)²x² − 2q⁴ + q²(3x_++7x_-)x − (3q²+5x_-²)x² ]/x − 32( sx² − 4q²x + q²s )ℓ } / (3q²Δ) ,
F₂ = { 16[ 2l_p(x_+−x_-)²x⁴ + 3q⁶ − 6q⁴s x + 3q²(s²−q²)x² + 2q²(x_++5x_-)x³ − (5q²+7x_-²)x⁴ ]/x³
       − 32(2x−s)(sx−2q²)ℓ } / (3q²Δ) .                                                                 (2.6)
```

So through O(J²) the family *is* in closed form.

**O(α³).** In (b), `−xS_P/3` has no term linear in `h`. One finds `L₀b₃ = S₃` with

```
S₃ = (q/x³){ −Δh₂'/3 − (2/3)(x+s)h₂ + (64s²/3+48q²)/x² − 112q²s/(3x³) + 16q⁴/x⁴ + 32C₁ }                 (2.7)
   = S₃₁ ℓ + S₃₀ ,
S₃₁ = 64(3x²−s²+q²)/(3q x³) ,
S₃₀ = 160q³/(3x⁵) − 64qs/(3x⁴) + 32q(C₁+x_-²/q²)/x³ + 64x_-/(q x²) .
```

**Splitting off the elementary part.** By (2.1) the rational function `y₁ = −64/q + 32(s²+8q²)/(3qs x)` satisfies `L₀y₁ = S₃₁`. Since `(Δ/x)ℓ' = x_-/x − q²/x²`,

```
L₀(y₁ℓ) = S₃₁ℓ + T ,   T = [(Δ/x)ℓ'y₁]' + (Δ/x)ℓ'y₁' ,
S₃₀ − T = σ₅/x⁵ + σ₄/x⁴ + σ₃/x³ ,   σ₅ = 160q³/3 ,   σ₄ = −(64/3)qs − (128/3)q(s²+8q²)/s ,
```

(the `x⁻²` terms cancel). By (2.1) `L₀(x⁻²) = 3x⁻³ − 6s x⁻⁴ + 5q²x⁻⁵` and `L₀(x⁻¹) = −2s x⁻³`. Subtracting `(32q/3)x⁻² + c₁x⁻¹` removes `x⁻⁵` and `x⁻³` and leaves the `x⁻⁴` coefficient

```
Ob = σ₄ + 6s·(32q/3) = −1024 q³/(3s)  ≠ 0 .                                                              (2.8)
```

This is (0.1) with `c₁ = −(16q/s²)[ sC₁ + 4x_+ + 14x_- + 2x_-²/x_+ ]`, where `g_*` is the solution of `L₀g_* = x⁻⁴` that is regular at `x_+` and vanishes at infinity. It exists, is unique and is negative (§5(a)). ∎ (first part of Theorem 1)

*Heun form.* With `y = u/x`, `L₀y=0` is `u'' + (−3/x + 1/(x−x_-) + 1/(x−x_+))u' − 2s u/(x(x−x_-)(x−x_+)) = 0`, a Heun equation. So `b₃` is explicit in terms of integrals of Heun functions.

*Checks.* Script 10 confirms every line of this section symbolically. Script 02 derives the same `S₃` by an independent route from `L_eff`. Script 03 inserts the result, with arbitrary values of `b₃, b₃'` at a point, in the full 5D equations: the residuals scale as α⁴ (Einstein) and α⁵ (Maxwell), whereas a 1 % error in `S₃` produces an α³ residual. Script 09 solves the *nonlinear* equations by shooting and reproduces `h₂` and (0.1).

---

## 3. Two lemmas on `L₀`

`L₀` is Fuchsian with singular points `0, x_-, x_+, ∞`. Exponents: `(0,0)` at `x_±` (coefficient `n²Δ'(x_±)/x_±`), `(−1,3)` at `0`, and `y ~ x^{±1}` at infinity, all from (2.1). `Sol` denotes its two-dimensional solution space near a base point. `(Δ/x)(y₁y₂'−y₁'y₂)` is constant for `y₁,y₂∈Sol`.

**Lemma A.** If `L₀y=0`, `y≠0`, then `y'/y` is not algebraic over `ℂ(x)`.

*Proof.* Suppose it is. Then the line `⟨y⟩ ⊂ Sol` has a finite orbit under the monodromy group. Because the exponents at `x_+` are `(0,0)`, a local basis is `y_+` (holomorphic, `y_+(x_+)=1`) and `y_+ ln(x−x_+)+`holomorphic. So the monodromy `T_+` around `x_+` is unipotent and ≠1, and so are its powers `T_+^m`; each fixes only the line `⟨y_+⟩`. Some power fixes every line of the finite orbit, so the orbit is `{⟨y_+⟩}`. Hence `y'/y` is single-valued, i.e. rational, and since the singular points are regular, `y = x^ρ × polynomial` with `ρ∈{−1,3}` (exponent 0 at `x_±`; ordinary points contribute exponents 0 or 1). At infinity `ρ+deg = ±1`, so `ρ=−1` and `y = c₁x + c₀ + c₋₁/x`, `c₋₁≠0`. By (2.1)
`L₀y = −4q²c₁/x² − c₀(1/x+3q²/x³) − 2s c₋₁/x³ = 0` gives `c₁=c₀=c₋₁=0`, a contradiction. ∎

**Lemma B.** There is no rational function `R` with `L₀R = x⁻⁴`.

*Proof.* A pole of order `n≥1` at `x_±` would give `L₀R` a pole of order `n+1` with coefficient `n²Δ'(x_±)/x_± ≠0`, and at other points `≠0` the leading coefficient is `n(n+1)Δ/x≠0`. So `R` is a Laurent polynomial. If its lowest power is `x^{−M}`, `M≥2`, then `L₀R` has a pole at 0 of order `M+3≥5` with coefficient `q²(M+3)(M−1)≠0`: contradiction. If all powers are `≥−1`, (2.1) shows that `L₀R` contains no power below `x⁻³`. ∎

For `q=0` both lemmas fail (`y=x` solves `L₀y=0`) and (2.8) vanishes, as they must, since the Myers–Perry solution is elementary.

---

*[Omitted from this document: §4 (proof of Theorem 1).]*

## 5. Theorem 2(i): existence of the exact black holes with `J₁=J₂`

(Theorem 2(ii) is proved in §7.5.)

Fix `0<x_-<x_+`; `I=[x_+,∞)`, `t=x−x_+`, `0<μ<1`, a closed disc `D={|t|≤r₁}` with `0<r₁<x_+−x_-`, and `Ω=D∪I`. Let

```
𝓒_ν = { R∈C⁰(Ω) : R holomorphic in the interior of D ,  sup_Ω |x|^ν|R| < ∞ } ,
𝓑   = { f∈C⁰(Ω) : f holomorphic in the interior of D, C² on (x_+,∞); f, f', t f'' extend continuously to Ω ;
        ‖f‖ = sup_Ω( |x|^μ|f| + |x|^{μ+1}|f'| + |t||x|^{μ+1}|f''| ) < ∞ } .
```

(Holomorphy in `D` builds in analyticity at the horizon. The same argument with `D=∅` and `t f''→0` at `x_+`, i.e. mere C¹-regularity at the horizon, gives uniqueness in the larger class.)

**(a) The linear operators are isomorphisms.** `𝓗h := (Δh')'−2h : 𝓑→𝓒_μ` and `L₀:𝓑→𝓒_{μ+1}`.
For `𝓗` use `z=x−s/2>0` and `z₂ = z∫_x^∞ dξ/(Δz²)`, which decays like `x⁻²` and has a logarithm at `x_+`; `Δ(zz₂'−z'z₂)=−1`. The inverse is `h = −z₂∫_{x_+}^x zR − z∫_x^∞ z₂R`. The bounds at infinity are immediate. At `x_+`, `h` is bounded; since the exponents there are `(0,0)`, a bounded solution of `𝓗h=R` with holomorphic `R` has no logarithm and is holomorphic in `D` (Frobenius). `h'` and `t h''` are continuous up to the boundary by `Δh'=∫_{x_+}^x(R+2h)`. No non-zero combination of `z,z₂` lies in `𝓑`.
For `L₀` let `y_r` be the solution holomorphic at `x_+` with `y_r(x_+)=1`. From `(Δ/x)y_r' = ∫_{x_+}^x(1/ξ+3q²/ξ³)y_r>0` it is increasing on `I`, so `y_r~const·x`. With `y_d = y_r∫_x^∞ ξdξ/(Δy_r²)>0` (`~1/x`, logarithmic at `x_+`), `(Δ/x)(y_ry_d'−y_r'y_d)=−1`, and the inverse is `b=−y_d∫_{x_+}^x y_rR − y_r∫_x^∞ y_dR`. In particular `R>0` implies `b<0`, so `g_*<0`.

**(b) The nonlinear map.** For small `(h,b)∈𝓑²` and small complex `J` define `V[h,b;J]` by (U) with `U(x_+)=0`:
`U = 𝓔∫_{x_+}^x (−gw/(ξ𝓔))dξ`, `𝓔=exp∫_{x_+}^x[h'+3/(2ξ)−6ξb'²/B]dξ/g`. On `I` the integrand in `𝓔` is `1/ξ+O(ξ^{−1−μ})` and `−w=(3/32)(x²−q²)+O(x^{2−μ})`. So `V/(t x³)` is a bounded continuous function on `Ω`, holomorphic in the interior of `D`, and it depends analytically on `(h,b,J)`. Set

```
𝓝_h = (16/x²){ LHS−RHS of (h) } ,    𝓝_b = (16/x³){ LHS−RHS of (b) } .
```

Counting powers (`V~x⁴, B~x, S_P~x²`), `𝓝=(𝓝_h,𝓝_b)` maps a neighbourhood of 0 in `𝓑²×ℂ` analytically into `𝓒_μ×𝓒_{μ+1}`; e.g. `16J²/(x²B)=O(x⁻³)`, `16·12Vb'²/(x²B)=O(x^{−1−2μ})`, `(q/8)J·16/x³=O(x⁻³)`. `𝓝(0,0;0)=0` and `D_{(h,b)}𝓝(0,0;0)=𝓗⊕L₀` (variations of `V` multiply `h''=h'=b''=b'=0`; script 08). By the analytic implicit function theorem there are `J₀>0` and unique small `(h,b)(J)∈𝓑²`, analytic in `|J|<J₀`; rescaling `x=x_+x̂` one also gets analyticity in `x_+,q`. By uniqueness `h` is even and `b` is odd in `J`, and the Taylor coefficients are the functions of §2.

**(c) Exterior.** For real `J`, `−w≥const·x²>0` on `I` because `x²−q²≥x²(1−x_-/x_+)`; so `V>0` for `x>x_+`, with a simple zero at `x_+`. (P) gives `P=t·x·`(positive), normalised so that `F=P²/V→1`; hence `F>0`, `G=A²B/V>0` for `x>x_+`. The metric is Lorentzian and smooth, `t=const` slices are spacelike, the U(2) orbits contain no closed timelike curves (`A,B>0`), and the σ_i are globally defined on S³.

**(d) Horizon.** `h,b,V,P,ω,φ` are holomorphic near `x_+` (for `ω,φ` by (1.2), where `F/P=P/V` is holomorphic and non-zero), `F` has a simple zero and `G` a simple pole. With `dt=du−(A√B/P)dx`, `ψ̃=ψ−ω_Ht`, `ω_H=ω(x_+)`, the metric becomes

```
−F du² + 2(FA√B/P) du dx + A(σ₁²+σ₂²) + B( σ̃₃ − (ω−ω_H)du + (ω−ω_H)(A√B/P)dx )² ,
```

(note `G=F A²B/P²`), whose coefficients are analytic at `x_+` with `F/P≠0`; the gauge field is regular after subtracting the constant `φ+√3ω_Hb` at `x_+`. So `x=x_+` is a regular non-extremal Killing horizon with cross-section S³ carrying the metric `A(σ₁²+σ₂²)+Bσ₃²`.

**(e) Infinity and charges.** The solution for different `μ` is the same by uniqueness; using `μ` close to 1 and once more the Green's functions of (a) for the quadratically small nonlinear terms gives `h=O(x^{−3/2})`, `b=β/x+O(x^{−3/2})`, `F=1−c/x+O(x^{−3/2})`, `ω=−8J/x²+O(x^{-3})`. So the metric is asymptotically flat with finite `M=3πc/(8G_N)`, `J`, `Q`. At `J=0`, `c=x_++q²/x_+` and `∂c/∂x_+=1−x_-/x_+>0`, so `(x_+,q,J)↦(M,Q,J)` is a local analytic diffeomorphism. ∎

**(f) Continuation in `x`.** The system (h),(b),(U) is a first-order system for `Y=(e^h,h',b,b',V)` with rational right-hand side. On RNT (`Y=(1,0,0,0,V₀)`) its denominators vanish only at `0,x_±`. By analytic dependence on initial data and parameters, for every compact path `c⊂ℂ∖{0,x_±}` there is `ε_c>0` such that for complex `|α|<ε_c` the solution continues along `c` and in a neighbourhood of it, jointly analytically in `(x,α)`, and `h=α²h₂+O(α⁴)`, `V=V₀+α²V₂+O(α⁴)`, `b=αb₁+α³b₃+O(α⁵)` hold uniformly there, together with derivatives, with coefficients continued along `c`. (Script 12 checks this for the exact solution.)

---

*[Omitted from this document: §6 (proof of Theorem 3).]*

## 7. Theorem 4 [not included]: arbitrary `J₁, J₂`

Let `φ₁,φ₂` be the 2π-periodic angles of the two rotation planes, `ψ=φ₁+φ₂`, `φ=φ₂−φ₁`, `f=Δ/x²`, `r²=x`.

### 7.1 Perturbative uniqueness of RNT₅

*Regular* stationary perturbation `(h_{μν},a_μ)` of RNT₅ means: components independent of `t`; smooth for `x>x_+`; and there are constants `c₀,c₁` and a Killing field `k` of S³ such that, after the gauge transformation generated by the vector field `t(c₀∂_t+k)` and the function `c₁t` (`a→a+c₁dt`), the perturbation extends smoothly to the bifurcate horizon in Kruskal coordinates. (This is what a family of black holes looks like whose surface gravity, angular velocity and electric potential change with the parameter.) *Falling off* means that for some `ε>0` the components in an orthonormal frame and their derivatives of order `k` are `O(r^{−ε−k})` at infinity, `k=0,1,2,…`.

**Proposition P.** Let `0<x_-<x_+`. Every regular stationary perturbation of RNT₅ that falls off is, up to gauge, a linear combination of the variations of `M` and `Q` and of the six variations of the angular momentum `J_{ij}`.

*Proof.* The reflection `(t,𝒜)→(−t,−𝒜)` is a symmetry of RNT and of its Kruskal extension. So the parts that are odd, `(h_{ti},a_i)`, and even, `(h_{tt},h_{ij},a_t)`, can be treated separately.

*Odd part.* One-forms on S³ are sums of exact forms `dS` and co-exact forms `V` with `⋆dV=±(ℓ+1)V`, `ℓ≥1`. For `h_{ti}dxⁱ=−f(w_rS dr+w_s dS)`, `a_idxⁱ=a_rS dr+a_s dS` the `r`-component of the Maxwell and the `tr`-component of the Einstein equations are algebraic and give `a_s'−a_r=φ'w_s`, `w_s'=w_r` (script 16, part B): pure gauge (for `S=const` this is obvious). For `h_{ti}=−r²Ω(r)V_i`, `a_i=a(r)V_i` put `m=ℓ(ℓ+2)−3`, `Q̂=r³φ'=√3q`, `Ψ=r⁵Ω'−4Q̂a`. The linearised equations are (script 16, part A; `'=d/dr`)

```
Ψ' = (m r³/f) Ω ,      (r f a')' = (ℓ+1)²a/r + Q̂(Ψ+4Q̂a)/r⁵ .                                          (7.1)
```

They imply `(ΩΨ+4r f a a')' = (Ψ+4Q̂a)²/r⁵ + 4(ℓ+1)²a²/r + fΨ'²/(m r³) + 4r f a'²` for `m>0`, and the same without the third term for `m=0`, `Ψ=0`.
For `ℓ≥2`, `m>0`, regularity requires `Ω(r_+)=0`, since only Killing fields (`ℓ=1`) can be compensated by `k`, and `h_{ti}dt` is smooth at the bifurcation sphere only if `h_{ti}=O(f)`. At infinity falling off leaves `Ω=O(r^{−ℓ−3})`, `a=O(r^{−ℓ−1})`. So the integral of the left-hand side vanishes, all squares vanish, and `Ω=a=0`.
For `ℓ=1`, `m=0`, `Ψ=j` is constant. The difference of two solutions with the same `j` has `Ψ=0`, hence `a=0` by the identity and `Ω=const=0`. So there is one solution for each `j` and each of the six Killing fields `V`: the variations of `J_{ij}` (§2 at O(α)).

*Even part.* This is a static perturbation. For a static field `−N²dt²+g_{ij}dxⁱdxʲ`, `𝒜=(√3/2)u dt` put `g̃=N g` and `χ_±=u±N`. The five-dimensional Einstein–Maxwell equations are equivalent to (script 16, part C)

```
Ric(g̃) = (3/2)(dN²−du²)/N² = −6 dχ_+dχ_-/(χ_+−χ_-)² ,   □̃ ln N = |du|²_{g̃}/N² ,   div_{g̃}(du/N²)=0 .    (7.2)
```

The last two are the harmonic-map equations for the target metric in the first one. So `χ_±→𝔐(χ_±)` with a real Möbius transformation `𝔐` and fixed `g̃` maps solutions to solutions (a five-dimensional Harrison transformation). With `u=−q/x` on RNT, `χ_±=−q/x±√f` lies in `[−1,1]`. The transformation

`𝔐(χ)=√(x_+/x_-)·(qχ+x_-)/(qχ+x_+)` , with `𝔐(±1)=±1` and its pole at `−x_+/q<−1`,

maps RNT to `N_S²=(x−x_+)/(x−x_-)`, `u_S=0`, i.e. to the *vacuum* Schwarzschild–Tangherlini black hole with radial variable `x−x_-` (script 16, part D). Moreover `N_S=N·𝔪` with `𝔪>0`, and `𝔪` and `u_S` are smooth functions of `(N²,u)`, because `𝔐(u+N)∓𝔐(u−N)` is odd resp. even in `N`. Hence the linearised map takes regular static perturbations that fall off to such perturbations: `g_S=g/𝔪` stays smooth, and `κ_S=𝔪^{3/2}κ` is constant on the horizon because the electrostatic potential is (`∂_t=0` on the bifurcation sphere).
On the image `u_S=0`, so by (7.2) `δu_S` decouples from `(δN_S,δg_S)`. The latter is a regular static perturbation of a vacuum black hole; by Kodama's theorem [K, Theorem 1] it is a variation of the mass up to gauge. For `δu_S` one has `∇(N_S^{-1}∇δu_S)=0`, `δu_S→0` at infinity and `δu_S=const` on the horizon. For the part with `ℓ≥1` this constant is 0, and `∫N_S^{-1}|∇δu_S|²=0` gives `δu_S=0`; the part with `ℓ=0` is `const/(x−x_-)`. So the even perturbations form an at most two-dimensional space modulo gauge, and the variations of `M` and `Q` span a two-dimensional one. ∎

(Independent support: the static potentials in the decoupled equations of Kodama and Ishibashi [KI, §§4–6] are positive for `n=3`, `K=1`, `Λ=0` and `ℓ≥2`; script 15.)

*Remark (perturbations invariant under `∂_{φ₁},∂_{φ₂}`).* For these, which are sufficient for Theorems 2(ii), 4, 7 and 8 [partly not included], the quotation of [K] can be avoided. In the gauge of Step 0 in §9.13 the even solutions are given explicitly there: (9.20) for the scalar harmonics `S_m`, `m≥1`, and Legendre functions of `ξ=(2x−s)/δ` for the tensor harmonics. Those that contain `P_m(ξ)` do not fall off. Among those with `Q_m(ξ)` the first solution in (9.20) has a pole of `𝖼` at `x_+`, the second one a non-zero value of `𝗉` at `x_+`, that is a potential which is not constant on the horizon, and the tensor modes have a logarithm at `x_+`; so none of them is regular. For `m=0` only the variations of `M,Q` and gauge transformations remain. Finally, even perturbations with components `h_{xi},h_{ij}` built from `V_n^±` can be brought to the form `h_{ij}=0`, `h_{xi}=c(x)V_i`; the `(x,φ_i)` equation then reads `(4n²−4)c/(2x)=0`, so `c=0` for `n≥2`, and for `n=1` a rotation `φ_i→φ_i+f_i(x)` removes `c`.

### 7.2 Families of black holes

**Definition.** An *admissible family* consists of black holes `(g_J,𝒜_J)`, `J=(J₁,J₂)` near 0, with fixed non-extremal `(M,Q)`, `Q≠0`, invariant under `∂_t,∂_{φ₁},∂_{φ₂}`, equal to RNT at `J=0` and depending C³ on `J`: there are C³ functions `κ(J), Ω_i(J), c(J)` such that in terms of `t̂=κ(J)t/κ(0)`, `φ̂_i=φ_i−Ω_i(J)t` the fields `(g_J,𝒜_J+c(J)dt)` are C³ in `J` with values in the smooth fields on the exterior of RNT including its bifurcate horizon, and the Taylor coefficients of `(g_J,𝒜_J)` in terms of `(t,φ_i)` fall off at infinity.

The black holes of Theorem 2(i) form an admissible family for `J₁=J₂`: by §5(d) all metric functions are analytic in `x` at `x_+` and `(ω−ω_H)/F` is regular there, and `−c(J)` is the value of the co-rotating electric potential on the horizon.

**Corollary P.** The Taylor coefficients through third order of an admissible family are unique up to gauge. Hence (i) they respect, up to gauge, the reflections `φ_i→−φ_i, J_i→−J_i` and the exchange of the two planes; (ii) for `J₁=J₂` they are those of the U(2)-symmetric black holes of Theorem 2(i).

*Proof.* Consider two admissible families with the same `(M,Q)` (for (ii): on the line `J₁=J₂`), and assume that after gauge transformations their coefficients agree below order `n`. The difference of the coefficients of order `n` then satisfies the linearised equations, is regular, falls off, and does not change `M,Q,J_{ij}`. By Proposition P it is a pure gauge `𝓛_ξg₀`. The field `ξ` is smooth up to the bifurcation sphere 𝒮. For, by the definition of regularity `𝓛_Wg₀` is smooth there for `W=ξ+t(c₀∂_t+k)` with suitable constants, hence so is `W`, because it satisfies a linear ODE along every curve with `𝓛_Wg₀` and its derivatives as source. Let `K` be the Killing field that vanishes on 𝒮 (here `K=∂_t`; in general `K=∂_t+Ω_i∂_{φ_i}`). As `ξ` does not depend on `t`, `[K,W]=c₀∂_t+k`. On 𝒮 the left-hand side is `−∇_WK`, which is normal to 𝒮, and the right-hand side is tangent to 𝒮; so both vanish, `k=c₀(K−∂_t)` and `[K,W]=c₀K`. In null coordinates `K=κ(𝖵∂_𝖵−𝖴∂_𝖴)+…`, and on the horizon `𝖴=0` this gives `𝖵∂_𝖵W^𝖵−W^𝖵=c₀𝖵`, `W^𝖵=c₀𝖵 ln𝖵+const·𝖵`, which is smooth only for `c₀=0`. So `c₀=k=0` and `ξ=W`. It can be averaged over the two rotations, and by the fall-off of `𝓛_ξg₀` it is `O(r^{1−ε})` up to a combination of `∂_t,∂_{φ₁},∂_{φ₂}`, which can be subtracted. So the difference can be removed by a transformation generated by `Jⁿξ` without affecting regularity and fall-off. For (i) apply this to a family and its image under the symmetry. ∎

**Remark (the rotational symmetries need not be assumed).** Let a family be given that has the properties in the Definition with the exception of the invariance under `∂_{φ₁},∂_{φ₂}`: the fields are invariant under `∂_t`, and the horizon is a Killing horizon of a symmetry `K=∂_t+Ω(J)`, `Ω(J)∈so(4)`; `φ̂_i` is replaced by `ŷ=exp(−tΩ(J))y`, `y∈S³`; the asymptotic frame is chosen such that the angular momentum tensor has the entries `J₁,J₂` in the planes of `φ₁,φ₂` and no others. (For analytic black holes with a non-degenerate horizon the existence of `K` is the rigidity theorem of Hollands, Ishibashi and Wald [HIW, Theorems 1 and 2; §4 for Maxwell fields]. It gives at least one rotational Killing field, not two. A stronger statement, which does not need differentiability in `J`, is Proposition Q in §7.5; the following proof is independent of the existence theorem.) *Then the family is invariant under `∂_{φ₁}` and `∂_{φ₂}`, hence admissible.*
*Proof.* With `K` and `∂_t` also `Ω(J)=K−∂_t` is a symmetry. It generates the rotations `y↦exp(uΩ(J))y`, `u∈ℝ`, which therefore leave the angular momentum tensor invariant. So for `J₁²≠J₂²` one has `Ω(J)=Ω₁(J)∂_{φ₁}+Ω₂(J)∂_{φ₂}`. By Proposition P, which does not assume any rotational symmetry, the coefficient of first order of the family is, up to gauge, the variation of the angular momentum, and as in the proof of Corollary P the gauge part does not contribute to `Ω`; so `Ω_i(J)=cJ_i+o(J)`, `c=4G_N/(πsx_+)≠0` (§7.5). Hence `(J₁,J₂)↦(Ω₁,Ω₂)` is a diffeomorphism near 0, and `Ω₁/Ω₂` is irrational for a dense set of `J`. For these `J` the rotations `exp(uΩ(J))` are dense in the group of all rotations in the two planes, so the fields are invariant under this group. By continuity this is true for all `J` near 0. ∎

### 7.3 Slow rotation with independent `J₁, J₂`

Write the unit S³ as `dz²/(4z(1−z)) + z dφ₁² + (1−z)dφ₂²`, `z=sin²θ`, and put `S=1−2z`, `V_±=z dφ₁±(1−z)dφ₂` (`⋆dV_±=±2V_±`, `|V_±|=1`, `σ₃=2V_+`), `Ω₁=−4s/x²+4q²/x³`,

`J_i = −(π/G_N)·αs·j_i ,  j_L=(j₁+j₂)/2 ,  j_R=(j₁−j₂)/2` .

**Second order.** At fixed `(x_+,q)` the regular, asymptotically flat solution through O(α²) is

```
ds² = −f[1+α²((j_L²+j_R²)F₂+j_Lj_RN₂S)]dt² + (1/(4xf))[1+α²((j_L²+j_R²)(h₂+F₂−2P₂)+j_Lj_RG₂S)]dx²
      + x[1+α²j_Lj_RE₂S][dz²/(4z(1−z))+z Dφ₁²+(1−z)Dφ₂²] + α²x h₂[j_L²V_+²+j_R²V_-²] ,   Dφ_i=dφ_i−αj_iΩ₁dt ,
𝒜/√3 = [−q/(2x)+α²((j_L²+j_R²)φ₂+j_Lj_RΦ₂S)]dt − (2αq/x)(j_LV_++j_RV_-) ,                              (7.3)
```

with `h₂,P₂,F₂` from (2.3), (2.6) and

```
E₂ = (64/(3q²))(x+s+q²/x)ℓ + 64/(3x_+) + 32(2x_++3x_-)/(3x_+x) − 32s/x² − 16(2s²+q²)/x³ + 80q²s/x⁴ − 48q⁴/x⁵ ,
N₂ = −(64/(3q²))(2x−s+2q²/x)ℓ − 128/(3x_+) + 32(3x_+²+2q²−3x_-²)/(3q²x) + 96s/x² + 32(s²−q²)/x³ − 112q²s/x⁴
     + 96q⁴/x⁵ − 32(x_+²−x_-²)/(q²(x−x_-)) ,
G₂ = (64/(3q²))(x−2s+q²/x)ℓ + 64/(3x_+) − 32(3x_++4x_-)/(3x_-x) − 64s/x² + 16(8s²+15q²)/x³ − 448q²s/x⁴
     + 336q⁴/x⁵ + 32(x_+²−x_-²)/(q²(x−x_-)) ,
Φ₂ = (32Δ/(3qx²))ℓ + 32q/(3x_+x) + 16q(4x_++3x_-)/(3x_+x²) − 8q(2s²+3q²)/x⁴ + 40q³s/x⁵ − 24q⁵/x⁶ ,
φ₂ = (16/(3q))(s/x−2)ℓ + 16q/(3x²) − 32x_-/(3qx) + const .                                              (7.4)
```

So through O(J²) the family with independent `M,Q,J₁,J₂` *is* in closed form. The terms with `j_L²` and `j_R²` are those of §2 (for `j₁=j₂` and `j₁=−j₂`). The new terms, proportional to `j_Lj_R=(j₁²−j₂²)/4`, are a static perturbation with the ℓ=2 harmonic `S`. They are regular at `x_+`: there `N₂=G₂` and `Φ₂=4b₁Ω₁`, which means constant surface gravity and constant electric potential in the co-rotating frame. At infinity `E₂,N₂,G₂,Φ₂=O(x⁻²)`. Script 17 verifies that (7.3) solves all components of the 5D equations at this order exactly, and these regularity properties. By Corollary P it is unique up to gauge and a change of `(M,Q)`.

**Third order.** The reflection `(t,𝒜)→(−t,−𝒜)` leaves only `(h_{ti},a_i)`, and the sources, cubic in the ℓ=1 harmonics `V_±`, contain co-exact harmonics with `ℓ=1` and `ℓ=3` (invariance under `∂_{φ₁},∂_{φ₂}` excludes `ℓ=2`). Hence

```
𝒜^{(3)} = 2√3( b_+V_+ + b_-V_- ) + (ℓ=3) ,   b_+ = j_L³b₃+j_Lj_R²b_C ,   b_- = j_R³b₃+j_Rj_L²b_C ,       (7.5)
b_C = y_C ℓ + y_D + c/x + (1024q³/(9s)) g_*(x) ,       y_C = −(32/(9q))( 8+(s²+8q²)/(sx)+2q²/x² ) ,
y_D = −(16q/9)[ 2(1+3x_-/x_+)/x² − 6s/x³ − 3(2s²+q²)/x⁴ + 15q²s/x⁵ − 9q⁴/x⁶ ] ,
```

with `b₃` from (0.1). The two ℓ=3 amplitudes satisfy (7.1) with `ℓ=3`, `m=12` and additional source terms in `ℂ(x)[ℓ]`. On the axis where `∂_{φ₂}=0` one has `V_±(∂_{φ₁})=1`, on the other one `V_±(∂_{φ₂})=±1`. So `g_*` enters `𝒜(∂_{φ_i})/(2√3)` there with the coefficient `Ob_i`,

```
Ob₁ = −(1024q³/(3s))[ j_L³+j_R³ − (1/3)j_Lj_R(j_L+j_R) ] ,    Ob_i = −(512q³/(9s)) j_i( j_i²+5j_k² ) .      (7.6)
```

*Checks.* Script 17 derives the sources from the exact stationary equations `∂_μJ_M^{μa}=0`, `∂_μJ_E^{μa}=12J_M^{μa}∂_μ(𝒜_t/√3)` (`J_M,J_E` the Kaluza–Klein currents of `𝒜_a` and of the shift), projects them on `V_±` and verifies (7.5) exactly; for `j_R=0` it reproduces (2.8). Script 18 inserts the solution, with *both* harmonics `ℓ=1,3` at third order and arbitrary values of the amplitudes at a point, in the full nonlinear 5D equations, for `(j₁,j₂)=(1,0),(1,1),(2,−1),(0,1)`: the residuals scale as α⁴ and α⁵, and as α³ if the source of `b_±` is changed by 1 %.

*[Omitted from this document: §7.4 (Theorem 4: formulas that are C³ in the angular momenta).]*

### 7.5 Existence for independent `J₁, J₂` (proof of Theorem 2(ii))

The idea of solving an elliptic system for *complex-valued* fields on the Wick-rotated exterior by the implicit function theorem is that of Chruściel, Delay and Klinger [CDK], who treat `Λ<0` and assume that the static background is non-degenerate. Here Proposition P supplies the non-degeneracy; the gauge fixing and the asymptotically flat end are treated differently.

**Setting.** Fix `0<x_-<x_+`. With `t=−iτ` RNT becomes `ḡ=f dτ²+dr²/f+r²dΩ₃²`, `Ā=−iϕ(r)dτ` (`ϕ` real, `ϕ(r_+)=0`) on `𝖬=ℝ²×S³`, where `τ` is the angle in `ℝ²` with period `2π/κ`. `ḡ` is a smooth complete Riemannian metric and `Ā` is smooth and imaginary. All fields below are complex-valued and invariant under the torus `T³` generated by `∂_τ,∂_{φ₁},∂_{φ₂}`; `v=(h,a)` denotes a symmetric 2-tensor and a 1-form. Let `𝖤(g,A)` be the Euler–Lagrange expression of `∫√g(R−F²)` (a contravariant tensor density, i.e. a linear form on the pairs `v`), which makes sense for complex `(g,A)` near `(ḡ,Ā)`, and `𝒢_{(g,A)}(ξ,μ)=(𝓛_ξg, i_ξF+dμ)` the infinitesimal gauge transformations. Formal transposes `^T` (no complex conjugation) are taken with respect to `ḡ`. Gauge invariance of the action gives the Bianchi identity

```
𝒢_{(g,A)}^T 𝖤(g,A) = 0     for all (g,A) .                                                               (7.8)
```

With `𝒢=𝒢_{(ḡ,Ā)}` and `𝖫=D𝖤(ḡ,Ā)` one has `𝖫^T=𝖫`, `𝖫𝒢=0`, `𝒢^T𝖫=0`. Let `𝒢^♯=\bar𝒢^T` be the Hermitian adjoint and

```
P = 𝖫 + \bar𝒢𝒢^♯  (= P^T) ,       Q = 𝒢^T\bar𝒢  (Q^T = \bar Q) .                                            (7.9)
```

**Linear theory.** *`P` and `Q` are elliptic.* The principal symbol of `𝒢` is `σ:(ξ,μ)↦(ζ⊗ξ+ξ⊗ζ, ζμ)`, which is injective for `ζ≠0`, and the symbol of `𝖫` (flat linearised Einstein tensor and `a↦div da`) has kernel `im σ` and satisfies `σ^Tσ_𝖫=0`. If `(σ_𝖫+σσ^T)v=0`, then `σ^Tσσ^Tv=0`, so `σ^Tv=0`, `σ_𝖫v=0`, `v=σy`, `σ^Tσy=0`, `v=0`. For `Q` the symbol is `σ^Tσ`.
*Fredholm property.* Let `W^{k,p}_δ` be the weighted Sobolev spaces of `T³`-invariant fields that fall off like `r^{−δ}` (derivatives of order `j` like `r^{−δ−j}`), `p>5`. Near infinity these fields are functions on `ℝ⁴∖(ball)`, and `P,Q` approach homogeneous second-order elliptic operators with constant coefficients on `ℝ⁴`, whose critical rates are `0,1,2,…` and `−2,−3,…`. By the theory of Lockhart and McOwen (see the exposition in [Kar, section on asymptotically conical manifolds]; it is applied to the end `ℝ⁴∖(ball)`, since the fields do not depend on `τ`, and combined with an interior parametrix in the usual way) the maps `P,Q: W^{2,p}_δ→W^{0,p}_{δ+2}` are Fredholm for `0<δ<2`; the kernel does not depend on `δ∈(0,2)` and `p` and consists of smooth fields that are `O(r^{−2})` with derivatives `O(r^{−3})`; the range is the annihilator of the kernel of the transposed operator in the weight `2−δ`. So `P`, `Q` are isomorphisms for all `0<δ<2` as soon as their kernels vanish (for `Q` note `ker Q^T=\overline{ker Q}`).

(a) *`ker Q=0`.* If `Qw=0`, `w=O(r^{−2})`, then `0=∫\bar w·Qw=∫|𝒢\bar w|²`. So the vector part of `\bar w` is a Killing field of `ḡ` that tends to 0 at infinity, hence 0, and the function part is constant, hence 0.

(b) *`ker P=0`.* Let `Pv=0`, `v=O(r^{−2})`. Applying `𝒢^T` gives `Q𝒢^♯v=0`, so `𝒢^♯v=0` by (a), and `𝖫v=0`. Continued back to real `t`, the real and imaginary parts of `v` are stationary perturbations of RNT which solve the linearised field equations and fall off. They are smooth at the bifurcate horizon: a smooth `T³`-invariant tensor on `ℝ²×S³` is built with coefficients depending on `ρ²=X²+Y²` from `dX²+dY²`, `XdX+YdY`, `XdY−YdX` and forms on S³, and `Y=iT` turns these into smooth tensors in Kruskal-type coordinates `(X,T)`. By Proposition P, `v=𝒢(ξ,μ)+` a variation of `(M,Q,J₁,J₂)`. For `v` the generator `∂_τ` of the horizon and its period are unchanged and `a(∂_τ)=0` on the horizon; so the variations of the surface gravity, of the horizon angular velocities and of the electric potential difference between horizon and infinity vanish. But `(x_+,q/x_+)` can be recovered from `κ=(1−x_-/x_+)/√x_+` and `ϕ(∞)∝q/x_+=√(x_-/x_+)`, and at first order in the spin `Ω_i(x_+)∝J_i/(x_+s)≠0`. So the variation of `(M,Q,J₁,J₂)` is zero and `v=𝒢(ξ,μ)`. As in the proof of Corollary P, `(ξ,μ)` is smooth; a part `t(c∂_t+k)` of `ξ`, `k` a Killing field of S³, is excluded by the fall-off of `v`; averaging over `T³` we may take `(ξ,μ)` invariant. From `𝓛_ξḡ=O(r^{−2})` it follows that `ξ` is, up to `O(r^{−1})`, an infinitesimal isometry of flat space; being `T³`-invariant this is a combination of `∂_τ,∂_{φ₁},∂_{φ₂}`, which can be subtracted (with `μ` adjusted: these fields belong to `ker 𝒢`); likewise `μ=const+O(r^{−1})`. So `(ξ,μ)=O(r^{−1})` and `𝒢^♯𝒢(ξ,μ)=\bar Q(ξ,μ)=0`, hence `(ξ,μ)=0` by (a). ∎

**The nonlinear problem.** Let `χ=1−x_+²/x²`. This function vanishes on the horizon, where `x−x_+` is a real-analytic function of `X²+Y²` with a simple zero; so `χdτ` is a real-analytic 1-form on `𝖬`. For `Ω=(Ω₁,Ω₂)∈ℂ²` let `Ψ_Ω` be the substitution `dφ_i→dφ_i−iχΩ_i dτ` in `T³`-invariant fields (and the dual one in vector fields). If `χ` were a constant, it would be a linear change of the coordinates `(τ,φ₁,φ₂)` with constant coefficients and would commute with the expressions `𝖤` and `𝒢`. (For real coefficients this is covariance; since everything is rational in the coefficients, it holds for complex ones.) Substitutions with different functions `χ` compose additively. Comparing at each point with the constant substitution that has the same value there, one sees that `Ψ_Ω^{-1}𝖤Ψ_Ω−𝖤` and `Ψ_Ω^{-1}𝒢Ψ_Ω−𝒢` contain only derivatives of `χ`, not `χ` itself. Put, for `0<δ<1` and with `⟨Ψ_Ω^{−1}𝖤,v⟩=⟨𝖤,Ψ_Ωv⟩`,

```
𝓕(Ω,v) = Ψ_Ω^{−1}𝖤( Ψ_Ω((ḡ,Ā)+v) ) + \bar𝒢𝒢^♯ v .                                                        (7.10)
```

By the preceding remark every term of `𝓕(Ω,v)−𝓕(0,v)` contains one of the factors `rχ'=O(r^{−4})`, `(rχ')'=O(r^{−5})` (these are the components in an orthonormal frame); hence `𝓕(Ω,v)−𝓕(0,v)=O(r^{−5})+O(r^{−4})(|∂v|+|v|/r)`. So `𝓕` is an analytic map from a neighbourhood of 0 in `ℂ²×W^{2,p}_δ` to `W^{0,p}_{δ+2}`, `𝓕(0,0)=0`, and `D_v𝓕(0,0)=P` is an isomorphism. The analytic implicit function theorem gives a unique small solution `v(Ω)` of `𝓕(Ω,v)=0`, analytic in `Ω`. It is a solution of an elliptic system whose coefficients are real-analytic on `𝖬`. So it is real-analytic on `𝖬`, jointly with `Ω` (the holomorphic extensions to complex points exist on a common neighbourhood for all `Ω` in a small polydisc, and they are holomorphic in `Ω`).

*The gauge term vanishes.* Let `w=𝒢^♯v(Ω)`. By elliptic regularity in weighted spaces `v(Ω)∈W^{3,p}_δ`, so `w∈W^{2,p}_{δ+1}`. By (7.8), `\tilde𝒢^T\bar𝒢w=0` with `\tilde𝒢=Ψ_Ω^{−1}𝒢_{(g,A)}Ψ_Ω`, `(g,A)=Ψ_Ω((ḡ,Ā)+v)`. For small `Ω` the operator `\tilde𝒢^T\bar𝒢: W^{2,p}_{δ+1}→W^{0,p}_{δ+3}` is close to `Q`, which is an isomorphism because `δ+1<2`. Hence `w=0`, and `(g,A)` solves the Einstein–Maxwell equations.

*Return to Lorentzian signature.* Let `Ω` be real. Complex conjugation combined with `τ→−τ` leaves `(ḡ,Ā)`, `Ψ_Ω`, `\bar𝒢𝒢^♯` and the equations invariant, so by uniqueness it leaves `v(Ω)` invariant. Therefore with `τ=it` all components of `(g,A)` with respect to `(t,r,z,φ₁,φ₂)` are real. In the same way, `(τ,φ_i,A)→(−τ,−φ_i,−A)` shows that there are no cross terms between `(dt,dφ_i)` and `(dr,dz)`, and `A_r=A_z=0`. Near the horizon the metric is smooth in Kruskal-type coordinates, as explained in (b), and close to RNT; so `{ρ=0}` is the bifurcation sphere S³ of a regular Killing horizon with surface gravity `κ`, generated by `∂_t|_φ`. (Since `v` is analytic near `ρ=0` by elliptic regularity, the functions of `ρ²` extend to `ρ²<0`, i.e. beyond the horizon.) For large `r` the metric is `ḡ+h` in terms of `t` and `φ_i+Ω_it`. So it is asymptotically flat (`r(1−χ)=O(r^{−3})`), with `h,a=O(r^{−2})` (iterate the equation `Pv=O(|v||∂²v|+|∂v|²)+O(r^{−5})`), and the horizon rotates with angular velocities `Ω_i` relative to infinity. Outside the horizon the metric is a small perturbation of RNT: it is Lorentzian and `t` is a time function.

*Parameters.* `(ḡ,Ā)` depends analytically on `(x_+,q)` in the coordinates `κτ` and `x/x_+`. Keeping the gauge-fixing term in (7.10) fixed at one value of `(x_+,q)`, the same argument gives a solution that is analytic in `(x_+,q,Ω₁,Ω₂)`. `Q` and `J_i` are analytic functions of these parameters, because they are given by conserved flux integrals over a fixed sphere; so is `M`, which is expressed by them and by quantities on the horizon through the Smarr relation. At `Ω=0` the map to `(M,Q,J₁,J₂)` has a block-diagonal invertible derivative: `(x_+,q)↦(M,Q)` by §5(e), and `J_i=(πs x_+/(4G_N))Ω_i+O(Ω³)` by (7.3) (`αj_iΩ₁(x_+)=−4αj_i/x_+`, `J_i=−(π/G_N)αs j_i`). So `(M,Q,J₁,J₂)` can be used as independent parameters. The solutions form an admissible family in the sense of §7.2 which is analytic in `J`.

*The members with `J₁=J₂`.* For `Ω₁=Ω₂` the substitution `Ψ_Ω` is given by the endomorphism `1−iχΩ₁dτ⊗(∂_{φ₁}+∂_{φ₂})` of the tangent bundle, which commutes with the action of U(2) on S³. So (7.10) can be restricted to `U(2)`-invariant fields. There `P` is again an isomorphism (average over U(2)), and the implicit function theorem gives a U(2)-invariant solution. By uniqueness it is `v(Ω)`. Hence the black holes with `Ω₁=Ω₂`, equivalently `J₁=J₂`, are U(2)-symmetric, and by the uniqueness statement in Theorem 2(i) they are those of Theorem 2(i). ∎

**Local uniqueness.** The construction also shows that near RNT there are no other black holes with a connected horizon, and that the two rotational symmetries are automatic there. Let `(g,𝒜)` be an asymptotically flat solution of the field equations that is invariant under `∂_t` and has a connected regular bifurcate horizon with cross-section S³, which is a Killing horizon of a symmetry `K=∂_t+Ω`, `Ω∈so(4)`. (For analytic black holes with a non-degenerate horizon the existence of `K` is part of the rigidity theorem [HIW, Theorems 1 and 2; §4 for Maxwell fields].) Let `φ₁,φ₂` be chosen such that `Ω=Ω₁∂_{φ₁}+Ω₂∂_{φ₂}`. *No rotational symmetry other than `Ω` is assumed.* We say that `(g,𝒜)` *is `η`-close* to the RNT black hole with the parameters `(x_+⁰,q⁰)` if its surface gravity and its potential difference between horizon and infinity are those of an RNT black hole with parameters `(x_+,q)`, `|x_+−x_+⁰|+|q−q⁰|+|Ω|<η`, and if there are co-rotating coordinates in which the Wick-rotated fields are of the form `Ψ_Ω((ḡ,Ā)+v)` with `‖v‖<η` in `W^{2,p}_δ`. Here `(ḡ,Ā)` belongs to `(x_+,q)`, `p>5` and `0<δ<1` are fixed, and *co-rotating* means that `K` is the derivative with respect to `t`, that the flow of `Ω` is the rotation with the angular velocities `Ω₁,Ω₂` in the planes of `φ₁,φ₂`, and that `𝒜` is invariant under both and `𝒜(K)=0` on the horizon.

The norm refers to the whole closed exterior region, including the horizon and infinity. *Criterion:* a family `v_ν`, `ν→0`, tends to 0 in `W^{2,p}_δ` if `v_ν→0` in C² on compact subsets of `𝖬` (these can contain the bifurcation sphere) and if in an orthonormal frame `|∂^jv_ν|≤Cr^{−ε−j}`, `j≤2`, with constants `C` and `ε>δ` that do not depend on `ν`; for the contribution of the region `r>R` to `‖v_ν‖^p` is then `O(R^{−(ε−δ)p})`. Since `δ` can be chosen arbitrarily small, every `ε>0` is sufficient. (Uniformity at infinity and connectedness of the horizon are essential parts of the assumptions: in the vacuum there are black Saturns, which consist of a central black hole that is close to static and a very thin black ring around it [EEF].)

**Proposition Q.** For every non-extremal RNT black hole with `Q≠0` there is `η>0` such that every black hole of this kind which is `η`-close to it is isometric to the member of the family of Theorem 2(ii) with the same `κ`, the same potential difference and the same `Ω₁,Ω₂`. In particular it is invariant under `∂_{φ₁}` and `∂_{φ₂}`.

*Consequently, if black holes with the parameters `(M,Q,J₁,J₂)` tend to RNT for `J₁,J₂→0` (i.e. are `η`-close with `η→0`), then for small `J` they are the black holes of Theorem 2(ii), in whatever way they depend on `J`.* For `M,Q,J₁,J₂` are invariants, and they are coordinates on the family. (`J₁,J₂` are determined only up to their order and their signs; members of the family whose parameters differ in this way are isometric.)

*Proof.* In the following `𝒢`, `P`, `π`, `𝖪`, `𝖳` and the gauge-fixing term in (7.10) belong to the fixed RNT black hole `(x_+⁰,q⁰)`, whereas `(ḡ,Ā)` in `Ψ_Ω((ḡ,Ā)+v)` belongs to `(x_+,q)`, in the coordinates `κτ` and `x/x_+` (see *Parameters* above). The operators that belong to the two black holes differ by `O(η)` in the operator norms.
(1) *Spaces.* With `∂_t` and `K` also `Ω=K−∂_t` is a symmetry. Let `𝖷_Ω` be the space of all `v∈W^{2,p}_δ` that are invariant under `∂_τ` and under the flow of `Ω`, and that are real after `τ=it`. On fields with these symmetries, too, the substitution `Ψ_Ω` with a constant `χ` is the effect of a change of coordinates `φ_i→φ_i−iχΩ_iτ` (for imaginary `χ`, hence for all `χ` by rationality). So (7.10) defines an analytic map on a neighbourhood of 0 in `𝖷_Ω` with the same estimates as before, uniformly in `Ω`.
(2) *Linear theory for fields that are invariant under `∂_τ` only.* Ellipticity, the Fredholm property and (a) remain true with the same proofs. In (b) Proposition P, which does not assume rotational symmetry, again gives `v=𝒢(ξ,μ)`; but now `ξ` can tend to a translation of `ℝ⁴`: after subtraction of rotations, of `∂_τ` and of a constant from `μ` one has `ξ=c^a∂_{y^a}+O(r^{−1})`, `μ=O(r^{−1})`, `𝒢^♯𝒢(ξ,μ)=0`. So `𝖪:=ker P` (weights `0<δ<2`) is finite-dimensional and consists of such fields `𝒢(ξ,μ)`. Let `π` be a continuous projection of `W^{2,p}_δ` onto `𝖪` that commutes with `SO(4)` and respects the reality condition. As `P` has closed range, `‖Pu‖≥c₀‖u‖` for all `u` with `πu=0`.
The operator `𝒢^♯𝒢=\bar Q: W^{3,p}_{δ−1}→W^{1,p}_{δ+1}` is onto, because its cokernel is dual to a kernel of the kind considered in (a), in the weight `3−δ>2`. If `𝒢^♯𝒢(ξ,μ)=0`, then `P𝒢(ξ,μ)=0`, so `𝒢(ξ,μ)∈𝖪`; and all elements of `𝖪` are obtained in this way, since translations belong to `W^{3,p}_{δ−1}`. Hence

`𝖳 : W^{3,p}_{δ−1} → W^{1,p}_{δ+1}×𝖪 ,   (ξ,μ) ↦ ( 𝒢^♯𝒢(ξ,μ) , π𝒢(ξ,μ) )`

is onto and has a bounded right inverse; its kernel is `ker𝒢∩W^{3,p}_{δ−1}`, spanned by `∂_τ` and `μ=const`. All these maps commute with `SO(4)`. By averaging over the closure of the flow of `Ω`, which is a torus, the same statements hold, with the same constants, on the subspaces of `Ω`-invariant elements.
(3) *Gauge.* Let `m=Ψ_Ω((ḡ,Ā)+v_m)` be the member of the family with the parameters `(x_+,q,Ω₁,Ω₂)`. It is `Ω`-invariant and smooth. By elliptic regularity `v_m` depends analytically on `(x_+,q,Ω)` with values in `W^{k,p}_δ` for every `k`, and it vanishes for `Ω=0`; so it is small in `W^{3,p}_δ` for small `η`. For small `Ω`-invariant `(ξ,μ)∈W^{3,p}_{δ−1}`, real after `τ=it`, we apply to `m=(g_m,A_m)` the diffeomorphism generated by the vector field `Ψ_Ω(ξ)` and the gauge transformation generated by the function `μ−A_m(Ψ_Ω(ξ))` (note `𝓛_ξA+dμ=i_ξF+d(μ+i_ξA)`). In Lorentzian terms this is a real change of coordinates `t→t+ζ(y)`, `y→ψ(y)`, where `y` are the four spatial co-rotating coordinates. The result is of the form `Ψ_Ω((ḡ,Ā)+v')`, `v'∈𝖷_Ω`; `v'` depends differentiably on `(ξ,μ)`, because `m` is smooth, and the derivative at 0, as a map from `W^{3,p}_{δ−1}` to `W^{2,p}_δ`, is close to `𝒢` for small `η`. (As in §7.5 the conjugation with `Ψ_Ω` contributes only terms with derivatives of `χ`.) By (2) and the implicit function theorem for maps whose derivative has a bounded right inverse there is for sufficiently small `v,v_m` a small `(ξ,μ)` such that

`u := v−v'   satisfies   𝒢^♯u=0 ,  πu=0 .`

(4) *Conclusion.* `Ψ_Ω((ḡ,Ā)+v)` and `Ψ_Ω((ḡ,Ā)+v')` solve the field equations. So `𝓕(Ω,v)−𝓕(Ω,v')=\bar𝒢𝒢^♯u=0`. The left-hand side is `P'u` with a linear operator `P'` on `𝖷_Ω` whose distance from `P` in the norm of the bounded maps `𝖷_Ω→W^{0,p}_{δ+2}` tends to 0 with `η`. For small `η` it follows from `πu=0` that `0=‖P'u‖≥½c₀‖u‖`, so `u=0`: `(g,𝒜)` and `m` differ by a diffeomorphism and a gauge transformation. ∎

(On `T³`-invariant fields `𝖪=0`, because no translation of `ℝ⁴` is invariant under both rotations, and `π` is not needed.)

### 7.6 Numerical solutions for independent spins, the gyromagnetic ratio, and a comparison with published data

This subsection contains independent tests of §§2, 7.3–7.5. No theorem depends on it.

*Conventions.* `m̂=8G_NM/(3π)`, `Ĵ_i=4G_N|J_i|/π`, `Â=(horizon area)/(2π²)`; `q̂` is defined by `𝒜_t=const−√3q̂/(2x)+…` at infinity, and `μ_i=lim x|𝒜(∂_{φ_i})|/√3` on the axis where the other rotational field vanishes. For slow rotation `m̂=s, q̂=q, Ĵ_i=4αs|j_i|, μ_i=2αq|j_i|` to lowest order. The gyromagnetic ratio, defined by (magnetic moment)`_i=g_i·QJ_i/(2M)` as in [A, KNP], is `g_i=6m̂μ_i/(Ĵ_iq̂)`; to lowest order `g_i=3` [A].

*[Omitted from this document: items (1)–(3) of §7.6: numerical solutions of the full equations, the slow-rotation formula (7.11) for the gyromagnetic ratio, and the comparison with the published curves of [KNP] (see Part I, §5).]*

### 7.7 A region that contains all Reissner–Nordström–Tangherlini and all Myers–Perry black holes (proof of Theorem 2(iii))

The construction of §7.5 also works around every non-extremal Myers–Perry black hole. The new ingredient is the perturbative uniqueness of these black holes (Proposition P′). In this subsection `x_±` are the zeros of the function `Δ` in (7.12), and "invariant" means invariant under `∂_t,∂_{φ₁},∂_{φ₂}`.

**The background.** Let `x=r²`, `ζ=sin²θ`, `m>(|a₁|+|a₂|)²`. The Myers–Perry black hole with mass parameter `m` and rotation parameters `a₁,a₂` is

```
ds² = −dt² + (m/Σ)(dt−a₁ζdφ₁−a₂(1−ζ)dφ₂)² + (x+a₁²)ζdφ₁² + (x+a₂²)(1−ζ)dφ₂² + Σ( dx²/(4Δ) + dζ²/(4ζ(1−ζ)) ) ,
Σ = x+a₁²(1−ζ)+a₂²ζ ,    Π = (x+a₁²)(x+a₂²) ,    Δ = Π−mx = (x−x_+)(x−x_-) .                              (7.12)
```

`M=3πm/(8G_N)`, `|J_i|=πm|a_i|/(4G_N)`, `Ω_i=a_i/(x_++a_i²)`, `κ=(x_+−x_-)/(m√x_+)`. With `ω_i(x)=a_i/(x+a_i²)` and `θ_i=dφ_i−ω_i dt` one finds

```
ds² = −(xΣΔ/Π²)dt² + (2Δ/Π)dt(a₁ζθ₁+a₂(1−ζ)θ₂) + (m/Σ)(a₁ζθ₁+a₂(1−ζ)θ₂)² + (x+a₁²)ζθ₁² + (x+a₂²)(1−ζ)θ₂² + Σ(…) .   (7.13)
```

On the horizon `ω_i=Ω_i`. Since the metric is Ricci-flat, `𝖺:=g(∂_t,·)/m=−dt/m+(dt−a₁ζdφ₁−a₂(1−ζ)dφ₂)/Σ` solves the Maxwell equations. Its charge is not zero, and `𝖺(∂_t+ω_i∂_{φ_i})=−Δ/(mΠ)` vanishes on the horizon. (All this: script 25, parts B, C.)

**Reduced equations.** Let `𝖬` be the exterior including the bifurcation sphere and `B=[x_+,∞)×[0,1]∋(x,ζ)`. Smooth invariant functions on `𝖬` are the smooth functions on `B`. Let `g` be an invariant metric without cross terms between the orbits and `B`, `(γ_{AB})` its restriction to the orbits (`A,B∈{t,φ₁,φ₂}`), `g_B` the metric on `B`, `⋆` the Hodge operator of `g_B` on 1-forms, `G_ij=g(∂_{φ_i},∂_{φ_j})`, `D=det G`, and

```
ρ² = −det γ ,     γ = −(ρ²/D)dt² + G_ij(dφ_i+w_idt)(dφ_j+w_jdt) ,     dY_i = (D/ρ)G_ij⋆dw_j ,
Φ = ⎡ 1/D     Y_j/D          ⎤
    ⎣ Y_i/D   G_ij+Y_iY_j/D ⎦ ,       det Φ = 1 .                                                         (7.14)
```

Up to sign `dY_i=⋆₅(∂_{φ₁}∧∂_{φ₂}∧d∂_{φ_i})` (Killing fields read as 1-forms). So `Y_i` is smooth on `B` and constant on each of the two axes `ζ=0,1`; the difference of the two constants is proportional to `J_i` (it is `ma_i` for (7.12)). We put `Y_i=0` on `ζ=0`. The vacuum equations are

```
d⋆dρ = 0 ,       d(ρ⋆Φ^{-1}dΦ) = 0 ,                                                                      (7.15)
```

together with first-order equations that determine the conformal factor of `g_B` from `ρ,Φ` up to a constant; for (7.12) `ρ²=Δζ(1−ζ)`. An invariant Maxwell test field `a` on such a background with vanishing component of `F` along `B` is described by `a_i=a(∂_{φ_i})` and `E`, `dE=(D/ρ)⋆(da_t−w_ida_i)` (up to sign `dE=⋆₅(∂_{φ₁}∧∂_{φ₂}∧F)`), and its field equations are

```
d(ρ⋆Φ dW) = 0 ,      W = (E−Y_iu_i, u₁, u₂) ,      u_i = (G^{-1})_{ij}a_j .                               (7.16)
```

((7.15) and (7.16) are the field equations reduced on the three Killing fields; the algebra leading to this form is verified, for arbitrary fields, by script 25 A.) `⋆` on 1-forms depends only on the conformal class of `g_B`. If `z` is defined by `dz=−⋆dρ`, then `(ρ,z)` are conformal coordinates, and `ρ^{-1}div(ρ∇·)` is the Laplace operator of ℝ³ on axisymmetric functions (`ρ,z` cylindrical coordinates).

**Two inequalities.** Let `Φ>0` satisfy (7.15). (a) If `W` satisfies (7.16), then

```
u := WᵀΦW = (G^{-1})_{ij}a_ia_j + E²/D     satisfies     ρ^{-1}div(ρ∇u) = |∇W|²_Φ + |∇W+Φ^{-1}(∇Φ)W|²_Φ ≥ 0 .   (7.17)
```

(Expand and use both equations.) (b) If `δΦ` satisfies the linearisation of the second equation (7.15) at fixed `ρ` and `⋆`, then `S:=Φ^{-1}δΦ` satisfies

```
u := tr S² = tr(G^{-1}δG)² + (tr G^{-1}δG)² + (2/D)(G^{-1})_{ij}δY_iδY_j ,        ρ^{-1}div(ρ∇u) ≥ 0 .       (7.18)
```

Proof of (b). Write `Φ=𝒱ᵀ𝒱`, `(∇𝒱)𝒱^{-1}=𝖯+𝖠` with `𝖯` symmetric and `𝖠` antisymmetric, `S=𝒱^{-1}𝗌𝒱` with `𝗌` symmetric, and `∇'𝗌=∇𝗌+[𝗌,𝖠]`. Then `Φ^{-1}∇Φ=2𝒱^{-1}𝖯𝒱`, `∇S=𝒱^{-1}(∇'𝗌−[𝖯,𝗌])𝒱` and `𝖢:=δ(Φ^{-1}∇Φ)=∇S+[Φ^{-1}∇Φ,S]=𝒱^{-1}(∇'𝗌+[𝖯,𝗌])𝒱`. As `div(ρ𝖢)=0` and `tr(S∇S)=tr(S𝖢)`, one gets `ρ^{-1}div(ρ∇tr S²)=2tr(∇S·𝖢)=2tr(∇'𝗌)²−2tr[𝖯,𝗌]²`, and `[𝖯,𝗌]` is antisymmetric. ∎

(This is the infinitesimal form of Mazur's identity: `Φ` is a harmonic map to `SL(3,ℝ)/SO(3)`, and test fields are Jacobi fields normal to it in `G₂₍₂₎/SO(4)`. The nonlinear uniqueness theorem for the vacuum is due to Morisawa and Ida [MI]. For the full equations of Einstein–Maxwell theory no such structure exists, see §11 [not included]; it is needed here only for the linearised equations at a vacuum solution.)

**Maximum principle.** A bounded function `u≥0` on `{ρ>0}` with `ρ^{-1}div(ρ∇u)≥0` that tends to 0 at infinity vanishes. For, given `η>0`, let `u≤η` for `ρ²+z²≥R²`. In the half disc `ρ²+z²<R²` the function `η−ε ln(ρ/R)`, `ε>0`, is harmonic, `≥η` on the circle and tends to `+∞` for `ρ→0`; so `u≤η−ε ln(ρ/R)`. Let `ε→0`, then `η→0`. No boundary condition on the axis or on the horizon is needed except boundedness.

**Proposition P′.** Every regular invariant perturbation `(h,a)` of a non-extremal Myers–Perry black hole that satisfies the linearised Einstein–Maxwell equations and falls off (both notions as in §7.1, with `k` a combination of `∂_{φ₁},∂_{φ₂}`) is, up to gauge, a linear combination of the variations of `m,a₁,a₂` and of the Maxwell field `𝖺+dt/m`.

*Proof.* The background has `F=0`. So `a` is a Maxwell test field, and `h` satisfies the linearised vacuum equations.

*Maxwell field.* By invariance `√|g|F^{xζ}` is constant; it vanishes on the axes. So `F` has no component along `B`, and `a_xdx+a_ζdζ` is pure gauge. The function `a_i` is smooth on `B` and vanishes on the axis where `∂_{φ_i}=0`. `E` is smooth on `B` and constant on each axis, and the difference of the two constants is proportional to the charge. Subtract a multiple of `𝖺` so that `E=0` on both axes. Then `u=(G^{-1})_{ij}a_ia_j+E²/D` is bounded near the axes and the horizon, including the points where they meet: near `ζ=0`, for example, `a₁=O(ζ)`, `E=O(ζ)`, `(G^{-1})_{11}=O(1/ζ)`, `1/D=O(1/ζ)`, and all other components are `O(1)`. At infinity `a_i=O(r^{1−ε})` in such a way that `(G^{-1})_{ij}a_ia_j=O(r^{−2ε})`; and `|dE|≤|∂_{φ₁}∧∂_{φ₂}||F|` gives `E=O(r^{2−ε}ζ(1−ζ))`, so `E²/D=O(r^{−2ε})`. By (7.17) and the maximum principle `u=0`. So `a_i=E=0`, hence `da_t=0` and `a_t=0`.

*Metric, step 1: components of `h` between the orbits and `B`.* The functions `⋆₅(∂_t∧∂_{φ₁}∧∂_{φ₂}∧d∂_A)`, `A∈{t,φ₁,φ₂}`, are constant for invariant vacuum metrics and vanish on the axes. If one writes these components of `h` as `γ_{AB}dy^A η^B` with 1-forms `η^B` on `B`, the linearised statement is `dη^B=0`. So `η^B=dξ^B`, and this part of `h` equals `𝓛_Vg` with `V=ξ^B∂_B`. It does not influence the functions `h(∂_A,∂_B)`.

*Step 2: Weyl coordinates.* Let `f=δ ln ρ=½γ^{AB}h_{AB}`. It is smooth on `B`. By (7.15) the 1-form `⋆dρ` stays closed to first order; for (7.12) `⋆dρ=−dz` with `z=½(x−½(x_++x_-))(1−2ζ)`. So `δ(⋆dρ)=−dδz` with a function `δz`, which is smooth on `B`: `δ(⋆dρ)=f⋆dρ+ρ⋆df+(δ⋆)dρ`, where `ρ⋆dx=Δdζ`, `ρ⋆dζ=−ζ(1−ζ)dx`, and `(δ⋆)dρ` has smooth coefficients because `h|_B=p₁dx²/(4Δ)+p₂dζ²/(4ζ(1−ζ))+p₃dxdζ` with smooth `p_i` (script 25, C6).

*Step 3: normalisation.* The horizon corresponds to the segment `ρ=0`, `|z|≤σ`, `σ=(x_+−x_-)/4`, whose end points are the corners `(x_+,0),(x_+,1)` of `B`. The map `(m,a₁,a₂)↦(σ,ma₁,ma₂)` is a local diffeomorphism, because at fixed `ma_i`

`16∂σ²/∂m = 2(m−a₁²−a₂²)(1+2(a₁²+a₂²)/m)+16a₁²a₂²/m > 0 .`

So, after subtracting a variation of `(m,a₁,a₂)` and adding a constant to `δz`, we may assume that `δz=0` at both corners and `δY_i=0` on both axes.

*Step 4: gauge.* There is a vector field `X` on `B` with `X(ln ρ²)=−2f`, `X(z)=−δz`, namely `X=pΔ∂_x+qζ(1−ζ)∂_ζ` with `𝗑=x−½(x_++x_-)`, `𝗒=1−2ζ`,

```
p = −2[ 2ζ(1−ζ)𝗑f + 𝗒δz ]/N ,     q = 2[ 2𝗑δz − 𝗒Δf ]/N ,     N = 𝗑²−4σ²𝗒² = Δ+16σ²ζ(1−ζ) .               (7.19)
```

`N` vanishes only at the corners. There the numerators vanish too, so they are `O(|x−x_+|+ζ(1−ζ))=O(N)`. Hence `p,q` are bounded near the horizon and the axes, and smooth except at the corners. Moreover `Δ∂_x` and `ζ(1−ζ)∂_ζ` are smooth vector fields on `𝖬`. At infinity `δz=O(r^{2−ε})`, `p=O(r^{−2−ε})`, `q=O(r^{−ε})`.
Let `h'=h+𝓛_Xg` and denote the variations that belong to `h'` by `δ'`. Then `δ'ρ=0`, `δ'z=0`. So `⋆dρ` and `⋆dz` do not change, and `δ'⋆=0`. Therefore `δ'Φ` satisfies the linearisation of the second equation (7.15) at fixed `ρ,⋆`.

*Step 5: `δ'Φ=0`.* We show that `u=tr S²`, `S=Φ^{-1}δ'Φ`, is bounded and tends to 0 at infinity; then (7.18) and the maximum principle give `S=0`. `δ'G_ij=h(∂_{φ_i},∂_{φ_j})+p(Δ∂_x)G_ij+q(ζ(1−ζ)∂_ζ)G_ij` is a combination with bounded coefficients of the values of three smooth symmetric tensors on the vectors `∂_{φ_i},∂_{φ_j}`. These vectors span a space on which `g` is positive definite, up to and including the horizon. So `G^{-1}δ'G` is bounded. `δ'Y_i=δY_i+pΔ∂_xY_i+qζ(1−ζ)∂_ζY_i`, where `δY_i`, `Δ∂_xY_i`, `ζ(1−ζ)∂_ζY_i` are smooth on `B` and vanish on both axes, i.e. are `O(ζ(1−ζ))`. As `1/D` and `(G^{-1})_{ij}` are `O(1/(ζ(1−ζ)))`, the last term in (7.18) is bounded. At infinity `G^{-1}δ'G=O(r^{−ε})`; and `δY_i=O(r^{3−ε}ζ(1−ζ))` from the formula for `dY_i`, `pΔ∂_xY_i+qζ(1−ζ)∂_ζY_i=O(ζ(1−ζ))`, so the last term in (7.18) is `O(r^{−2ε})`.

*Step 6.* So `δ'G_ij=0`, `δ'Y_i=0`, `δ'(ρ²/D)=0`. By (7.14) `dδ'w_i=0`, and `δ'w_i→0` at infinity; so `δ'γ=0`. The conformal factor of `g_B` can change only by a constant factor, which is 1 because `h'|_B` tends to 0 at infinity. Altogether `h'=𝓛_Vg`, i.e. `h=𝓛_{V−X}g`. That the vector field `V−X` is smooth on `𝖬` follows as in the proof of Corollary P, with `K=∂_t+Ω_i∂_{φ_i}`. ∎

**Existence near a Myers–Perry black hole.** Fix `(m⁰,a₁⁰,a₂⁰)` with `m⁰>(|a₁⁰|+|a₂⁰|)²` and consider parameters `𝗉=(m,a₁,a₂,ε)` near `𝗉⁰=(m⁰,a₁⁰,a₂⁰,0)`. With the coordinates `(x−x_+)/(x_+−x_-)`, `ζ`, `φ_i` and `κτ`, `t=−iτ`, all fields live on the same manifold `ℝ²×S³` with the action of `T³`. Let `g̃_𝗉` and `𝖺̃_𝗉` be the invariant tensor fields that arise from (7.13) and from `𝖺=−(Δ/(mΠ))dt−Σ^{-1}(a₁ζθ₁+a₂(1−ζ)θ₂)` by `dt→−idτ`, `θ_i→dφ_i`, and let `Ψ_𝗉` be the substitution `dφ_i→dφ_i+iϖ_i dτ`, `ϖ_i=ω_i(x)−Ω_i`. As `ϖ_i(x_+)=0`, the 1-forms `ϖ_idτ` are real-analytic on `ℝ²×S³`. In terms of the co-rotating angles `φ_i−Ω_it`, which we again denote by `φ_i`, the complexified Myers–Perry metric is `Ψ_𝗉(g̃_𝗉)`. `g̃_𝗉` is a real-analytic complex-valued symmetric tensor on `ℝ²×S³`: the terms with `dτ` in (7.13) contain the factor `Δ`, which is an analytic function there and vanishes to second order at the origin of `ℝ²`. The cross terms `dτdφ_i` are imaginary, everything else is real, and `Re g̃_𝗉` is positive definite.

The proof of Theorem 2(ii) in §7.5 now applies with `(ḡ,Ā)` replaced by `(g̃_{𝗉⁰},0)`, and with `𝖤` and `𝒢` replaced by `𝖤̃=Ψ_𝗉^{-1}𝖤Ψ_𝗉` and `𝒢̃=Ψ_𝗉^{-1}𝒢Ψ_𝗉`, for the following reasons.
1. *Form of the operators.* As in §7.5, on invariant fields `𝖤̃(g,A)` differs from `𝖤(g,A)` by terms that contain at most first derivatives of `(g,A)` and only derivatives of `ϖ_i`. They are contractions of `(g,A)`, its first derivatives, the tensor field `Σdω_i∧dτ⊗∂_{φ_i}` and its first derivatives; this tensor field is real-analytic on `ℝ²×S³`, also at the horizon and on the axes. We use this tensorial expression for arbitrary fields on `ℝ²×S³`; so its principal part is that of `𝖤` everywhere. `𝖤̃` is the Euler–Lagrange expression of a gauge-invariant functional of invariant fields; so on invariant fields (7.8) holds, `𝖫^T=𝖫`, `𝖫𝒢=0`, `𝒢^T𝖫=0`, where the transposes refer to an auxiliary invariant Riemannian metric, for instance `Re g̃_{𝗉⁰}`.
2. *Ellipticity.* As `Re g̃>0`, also `Re g̃^{-1}>0`, and `g̃^{-1}(η,η)≠0` for real covectors `η≠0`. For every complex metric with this property the kernel of the symbol `σ_𝖫(η)` is the image of `σ(η)`. The symbol of `P` is `σ_𝖫+\barσ\barσ^T`. If it annihilates `v`, then `σ^T\barσ\barσ^Tv=0`; `σ^T\barσ` is a positive Hermitian matrix, so `\barσ^Tv=0`, `σ_𝖫v=0`, `v=σy`, `\barσ^Tσy=0`, `v=0`. Similarly for `Q`.
3. *Infinity.* In Cartesian coordinates `g̃` differs from the flat metric by terms `O(r^{−1})` (the cross terms with `dτ`), with derivatives of order `k` of size `O(r^{−1−k})`; and `ω_i'=O(r^{−3})`. So `P,Q` approach the same constant-coefficient operators as in §7.5, and the statements on the Fredholm property and on the decay `O(r^{−2})` of the kernels remain true.
4. *`ker Q=0`.* As in (a): `𝒢̃\bar w=0` for `w=O(r^{−2})`. So `\bar w` consists of a Killing field of the complexified Myers–Perry metric that tends to 0 at infinity and of a constant function that tends to 0; both vanish. (A Killing field satisfies `∇∇ξ=Riem·ξ` along the radial curves, with `Riem=O(r^{−4})`.)
5. *`ker P=0`.* As in (b), `Pv=0` implies `𝒢̃^♯v=0`, `𝖫v=0`, and `Ψv`, continued to real `t`, is a complex combination of regular invariant perturbations of the Myers–Perry black hole that fall off. By Proposition P′ it is, up to gauge, a variation of `(m,a₁,a₂)` plus a multiple of `𝖺`. As `v` is smooth on `ℝ²×S³` and vanishes at infinity, `κ`, `Ω_i` and the potential difference between horizon and infinity do not change. The potential difference of `𝖺` is `1/m≠0`. And `(m,a₁,a₂)↦(κ,Ω₁,Ω₂)` is a local diffeomorphism: with `α_i=a_i/√x_+`

   `κ√x_+ = (1−α₁²α₂²)/((1+α₁²)(1+α₂²)) ,  Ω₁/κ = α₁(1+α₂²)/(1−α₁²α₂²) ,  Ω₂/κ = α₂(1+α₁²)/(1−α₁²α₂²) ,`

   `∂(Ω₁/κ,Ω₂/κ)/∂(α₁,α₂) = (1+α₁²)(1+α₂²)/(1−α₁²α₂²)² ,`

   and `|α₁α₂|<1` for non-extremal black holes. So `v` is pure gauge, `v=𝒢̃(ξ,μ)`, and `v=0` follows as in (b).
6. *Nonlinear problem.* Put `𝓕(𝗉,v)=𝖤̃_𝗉((g̃_𝗉,ε𝖺̃_𝗉)+v)+\bar{𝒢̃}𝒢̃^♯v`, with the last term taken at `𝗉⁰`. `𝓕(𝗉,0)` is the energy-momentum tensor of `ε𝖺`, which is `O(r^{−6})`; so `𝓕` is an analytic map from a neighbourhood of `(𝗉⁰,0)` in `ℂ⁴×W^{2,p}_δ` to `W^{0,p}_{δ+2}`, `𝓕(𝗉⁰,0)=0`, `D_v𝓕(𝗉⁰,0)=P`. We get a solution `v(𝗉)`, analytic in `𝗉`, with `v=0` for `ε=0`. The gauge term vanishes, and for real `𝗉` the fields are real after `τ=it`, by the arguments of §7.5; the symmetries used there, complex conjugation with `τ→−τ`, and `(τ,φ_i,A)→(−τ,−φ_i,−A)`, leave `(g̃_𝗉,𝖺̃_𝗉)` and `Ψ_𝗉` invariant. Regularity of the horizon and of the exterior and asymptotic flatness follow as there.
7. *Parameters.* At `ε=0`: `(m,a₁,a₂)↦(M,J₁,J₂)` is a local diffeomorphism, `M` and `J_i` are even in `ε`, and `Q` is odd with `∂Q/∂ε≠0`. So `(M,Q,J₁,J₂)` are analytic coordinates on the space of parameters `𝗉` near `𝗉⁰`. (`Q,J_i` are flux integrals and `M` follows from the Smarr relation, as in §7.5.)
8. *Equal angular momenta.* For `a₁=a₂` the fields `g̃_𝗉,𝖺̃_𝗉` and the substitution `Ψ_𝗉` are U(2)-invariant. As in §7.5 it follows that the members with `a₁=a₂` are U(2)-symmetric. If `a₁⁰=a₂⁰`, these are the members with `J₁=J₂`: the exchange of the two planes maps the member `(m,a₁,a₂,ε)` to the member `(m,a₂,a₁,ε)` and exchanges `J₁` and `J₂`, and `(M,Q,J₁,J₂)` are coordinates. So they are described by the equations of §1.

**The region `𝒰`.** *Local uniqueness.* Let `𝗉⁰` be a black hole in `𝒫` (RNT with `Q≠0`, or Myers–Perry). Every black hole that is invariant under `∂_t,∂_{φ₁},∂_{φ₂}` and sufficiently close to `𝗉⁰` is isometric to the member `𝗉` of the family constructed around `𝗉⁰` that has the same `κ,Ω_i` and the same potential difference. For RNT this is contained in Proposition Q. For Myers–Perry black holes "close" means that the Wick-rotated fields are of the form `Ψ_𝗉((g̃_𝗉,ε𝖺̃_𝗉)+v)` with this `𝗉` near `𝗉⁰` and `v` small in `W^{2,p}_δ`; the proof is the same, with `𝒢̃,P` of this subsection and without `π`. (The gauge is reached by the implicit function theorem for `(ξ,μ)∈W^{3,p}_{δ−1}`, with the diffeomorphism applied to the member `𝗉`, which is a smooth field. As `δ−1∈(−1,0)`, only the critical rate 0 separates this case from the weights in §7.5: the operator `𝒢̃^♯𝒢̃: W^{3,p}_{δ−1}→W^{1,p}_{δ+1}` is onto, and its kernel is spanned by `∂_τ+iΣω_i(x)∂_{φ_i}`, which is `Ψ_𝗉^{−1}` of the Killing field `−i∂_t` normalised at infinity, and by `μ=const`. Both belong to `ker𝒢̃` and can be divided out.)
*Gluing.* A change of the unit of length, `g→λ²g`, `𝒜→λ𝒜`, maps black holes with the parameters `(M,Q,J_i)` to black holes with the parameters `(λ²M,λ²Q,λ³J_i)`. So it is sufficient to construct the family for `M=1`. Let `𝒫_1` be the set of all `(Q,J₁,J₂)` with `(1,Q,J₁,J₂)∈𝒫`. It is connected: along `Q→0`, respectively `(a₁,a₂)→0`, every element can be joined to the Schwarzschild–Tangherlini black hole with `M=1`. For `𝗉∈𝒫_1` choose `r(𝗉)>0` so small that in the space of the parameters `(Q,J₁,J₂)` the local family exists on the ball `B(𝗉,3r(𝗉))`, with an invertible linearisation `P` at each of its members (so that local uniqueness holds there), that `J=0` or `Q=0` holds in this ball only at points of `𝒫_1`, that its members at these points are the RNT and Myers–Perry black holes, and that the ball does not meet the plane `J₁=J₂`, respectively `J₁=−J₂`, if `𝗉` does not lie in it. Let `𝒰_1` be the union of the balls `B(𝗉,r(𝗉))`; it is open, connected, and contains `𝒫_1`. If two of them, with `r(𝗉₁)≤r(𝗉₂)`, intersect, then `B(𝗉₁,r(𝗉₁))⊂B(𝗉₂,3r(𝗉₂))`. The set of the parameters in `B(𝗉₁,r(𝗉₁))` for which the members of the two families are isometric contains `𝗉₁`, is open by local uniqueness, and closed by continuity; so it is the whole ball. Hence the local families define one family of black holes on `𝒰_1`, unique up to isometries, and analytic in the following sense: near every parameter it is represented by fields that are jointly real-analytic in the parameters and in the point of the exterior region. (One can also use global coordinates: the trace of the field equations over the orbits gives `d⋆dρ=0` for `ρ²=−det γ` in Einstein–Maxwell theory, too, so that `ρ` and its harmonic conjugate `z`, with `z=0` in the middle of the horizon segment, are coordinates determined by the metric.) By a change of the unit of length it is extended to `𝒰={(λ²,λ²Q,λ³J₁,λ³J₂) : (Q,J₁,J₂)∈𝒰_1, λ>0}`, a connected open set that contains `𝒫`.
*Slices.* For every `M>0` the set `𝒰_M={(Q,J₁,J₂) : (M,Q,J₁,J₂)∈𝒰}` is connected, because it is the image of `𝒰_1` under a linear map. The same is true for its intersection with every plane `Π` that contains the `Q`-axis `J=0`, for example with `J₂=0`: if a ball `B(𝗉,r(𝗉))` meets `Π`, it contains the orthogonal projection `𝗉'` of `𝗉` to `Π`; at `𝗉'` one has `J=0` or `Q=0`, as at `𝗉`, so `𝗉'∈𝒫_1`. Hence `𝒰_1∩Π` is a union of discs each of which contains a point of `𝒫_1∩Π`, and `𝒫_1∩Π` is connected. We use this in Theorems 7–10 [partly not included].
*Members with `J₁=J₂`.* By the choice of the radii they belong to the local families around RNT black holes or around Myers–Perry black holes with `J₁=J₂`. So they are U(2)-symmetric by §7.5 and item 8. ∎

**Numerical test.** `code/20_… nearmp` starts from Myers–Perry black holes with two different large angular momenta, `(Ω₁,Ω₂)/κ=(0.5,0.3)` and `(0.7,0.2)` (`Ĵ₁²/m̂³=0.168, 0.311`). At `Q=0` the solver reproduces them to `2·10⁻⁶` and `9·10⁻⁶`. Then it follows solutions with increasing charge up to `(q̂/m̂)²=0.036`. In agreement with `v=O(ε²)`, i.e. with the test field `𝖺`, for which `g_i=3` exactly, one finds `g_i/3−1=O(Q²)`: for `(q̂/m̂)²` between 0.01 and 0.036 the quantity `(g_i/3−1)(m̂/q̂)²` is nearly constant, `+0.003, +0.17` in the first and `−0.08, +0.38` in the second case, with variations of a few per cent of the larger value (for smaller charges the discretisation error dominates).

---

*[Omitted from this document: §8 (Theorem 5, Chern–Simons coupling), the introduction to §9 and §§9.1–9.11 (Theorem 6).]*

### 9.12 Independent angular momenta: Theorem 7

§§9.12 and 9.13 do not depend on §§9.1–9.11 [not included].

**Differentially algebraic functions.** A meromorphic function `f(y₁,…,y_m)` on a polydisc is *differentially algebraic* if for every `a=1,…,m` it satisfies an equation `P_a(y,f,∂_af,∂_a²f,…,∂_a^rf)=0`, where `∂_a=∂/∂y_a` and `P_a≠0` is a polynomial with complex coefficients. The order `r` is arbitrary. For `m=1` a function without this property is called *hypertranscendental*.

**Lemma W.** (a) Finitely many functions are differentially algebraic if and only if they lie in a field of meromorphic functions that is closed under `∂₁,…,∂_m` and has finite transcendence degree over `ℂ`.
(b) The differentially algebraic functions form a field that is closed under `∂₁,…,∂_m`, under composition – if `h₁,…,h_l` and `f(w₁,…,w_l)` are differentially algebraic, so is `f(h₁(y),…,h_l(y))`, provided that `h(y)` does not lie in the polar set of `f` for all `y` – and under the solution of equations: if `f(y,u)` is differentially algebraic, `f(y,h(y))=0` and `(∂_uf)(y,h(y))≠0`, then `h` is differentially algebraic. If `∂_aφ_i=ρ_{ai}(y,φ₁,…,φ_r)` for all `a=1,…,m` and `i=1,…,r` with differentially algebraic functions `ρ_{ai}(y,u)`, then the `φ_i` are differentially algebraic.
(c) *Integrals with parameters.* Let `K(s,y₁,…,y_m)` be *holonomic*, that is, let all its partial derivatives span a finite-dimensional vector space over `ℂ(s,y)`. Then `F(y)=∫K(s,y)ds` is differentially algebraic in each of the following cases.
 (c1) The path is closed, and `K` returns to its initial value after continuation along it.
 (c2) `K` is analytic along the path including the end points, and these are fixed or differentially algebraic functions of `y`.
 (c3) The integral extends over `0<s<1`, `K` is analytic there, and all functions `(w∂_s)^j∂_y^βK`, `w=s(1−s)`, are `O(w^{ε−1})` with some `ε=ε(j,β)>0`, locally uniformly in `y`. This is the case if near each of the points `s=0,1` either `K` is a finite sum of products of a power of the distance (with a constant exponent of real part `>−1`), a power of its logarithm, and an analytic function of `(s,y)`, or `K` and its derivatives decay faster than every power. Integrals with other end points, which may be infinite or depend algebraically on `y`, are brought to this form by a substitution (and, if the integrand oscillates at infinity, a rotation of the path).

*Proof.* (a) In a field of transcendence degree `d`, `d+1` of the functions `f,∂_af,∂_a²f,…` are always algebraically dependent. Conversely, let `r_a` be the minimal order of an equation `P_a=0` for `f`, and let the degree of `P_a` in `∂_a^{r_a}f` be minimal. Then differentiation with respect to `y_a` expresses `∂_a^{r_a+1}f` as a rational function of `y,f,…,∂_a^{r_a}f`. Let `𝖥` be the field generated by `y` and all `∂^βf` with `β_a≤r_a` for all `a`. If `β_a=r_a`, then `∂_a∂^βf=∂^{β'}(∂_a^{r_a+1}f)`, where `β'` arises from `β` by omitting the `a`-th component; so it is a rational function of elements of `𝖥`. Hence `𝖥` is closed under all `∂_a`. For several functions take the field generated by the corresponding fields.
(b) The first statement follows from (a). Let `f` and all its derivatives lie in a field of transcendence degree `d`. For every finite set of indices `β` the image of `y↦(h(y),(∂^βf)(h(y)))` is contained in the Zariski closure of the image of `w↦(w,∂^βf(w))`, whose dimension is `≤d`. So the functions `h_i,(∂^βf)(h)` generate a field of transcendence degree `≤d`; together with a field as in (a) that contains the `h_i` they generate a field closed under `∂_a`. In the same way `y`, `h` and all `(∂^βf)(y,h(y))` generate a field of finite transcendence degree; it is closed under `∂_a` because `∂_ah=−(∂_af)/(∂_uf)`. For the last statement take the field generated by `y`, the `φ_i` and all `(∂^βρ_{ai})(y,φ(y))`.
(c) Let `b₁,…,b_r` be a basis of the space spanned by the derivatives of `K`. There is a polynomial `q(s,y)` such that the first derivatives of the `b_i` are combinations of the `b_j` with coefficients in `q^{−1}ℂ[s,y]`. So all derivatives of `K` of order `≤N` are of the form `q^{−N}Σ_jp_jb_j`, where the `p_j` are polynomials in `s` of degree `≤cN` with coefficients in `ℂ(y)`, and `c` does not depend on `N`. These expressions form a space of dimension `≤r(cN+1)` over `ℂ(y)`. For given `a` there are `(N+1)(N+2)/2` derivatives `∂_s^j∂_a^kK`, `j+k≤N`; so for large `N` there is a relation `Σ_{j,k}A_{jk}(y)∂_s^j∂_a^kK=0` in which not all `A_{jk}∈ℂ(y)` vanish. Let `l` be the smallest `j` that occurs in it. Multiply it by `s^l` and integrate by parts: `s^l∂_s^jG` is equal to `(−1)^l l!∂_s^{j−l}G` up to a derivative `∂_s(…)`. The result is

`P_aK=∂_sR_a ,   P_a=Σ_kA_{lk}(y)∂_a^k≠0 ,`

where `R_a` is a linear combination of derivatives of `K` with coefficients in `ℂ(y)[s]`. Hence `P_aF` consists of terms from the end points: it is a polynomial in the derivatives of the end points and in the values of derivatives of `K` and of powers of `s` there, with coefficients in `ℂ(y)`, and zero for a closed path. By (b) `g_a:=P_aF` is differentially algebraic. Let `𝖥` be a field as in (a) that contains `y` and `g₁,…,g_m`. The equations `P_aF=g_a` show, as in (a), that the finitely many derivatives `∂^βF` whose orders `β_a` are smaller than the order of `P_a` for all `a` (if one of the `P_a` has order 0: no derivatives) generate over `𝖥` a field that contains `F` and is closed under `∂₁,…,∂_m`.
In the case (c3) we use the operator `T`, `TG:=∂_s(wG)`, in place of `∂_s`. Since `w` is a polynomial, the functions `T^j∂_a^kK`, `j+k≤N`, again span a space of dimension `O(N)` over `ℂ(y)`, and for large `N` there is a relation `Σ_{j,k}A_{jk}(y)T^j∂_a^kK=0`. Let `l` be the smallest `j` that occurs in it, `P_a=Σ_kA_{lk}(y)∂_a^k≠0`, and `H=Σ_{j>l,k}A_{jk}T^{j−l−1}∂_a^kK`. Then `T^l(P_aK+TH)=0`. The solutions `G` of `T^lG=0` are the functions `w^{−1}Σ_{i<l}g_i(y)(ln(s/(1−s)))^i`; but `P_aK+TH=O(w^{ε−1})` by assumption, so it vanishes. Hence `P_aK=−∂_s(wH)`, where `wH=O(w^ε)` vanishes at both end points, and `P_aF=0`; the differentiation under the integral sign is allowed by the assumption. ∎ (Script 31 carries out these constructions for several kernels, among them the Pearcey integral and Euler's integral for `₂F₁`.)

So the following functions are differentially algebraic: all solutions of algebraic differential equations of any order in one variable, linear or not (elementary functions, elliptic functions, hypergeometric and Heun functions, Painlevé transcendents and the solutions of their higher-order analogues, modular functions, …); holonomic functions of several variables, for instance algebraic functions, exponentials and powers `g^c` of algebraic functions `g`, Bessel functions and hypergeometric functions of one or several variables (with constant indices) of algebraic functions, and sums and products of such functions; integrals of holonomic functions with parameters (Lemma W(c)), thus the usual integral representations of Euler, Laplace and Fourier type, whose integrands are products of powers and exponentials of algebraic functions (the exponents of the powers being constants; `s^{y−1}e^{−s}`, the integrand of `Γ(y)`, is not holonomic in `(s,y)`; also with several integrations, if in each step the hypotheses of one of the three cases are satisfied, as in the usual representations: in the cases (c1) and (c3) `F` is again holonomic); abelian functions and quotients of theta functions of any genus even if the moduli depend on the variables (the derivations extend to the universal vector extension of the abelian variety, or of an extension of it by a torus [BP, Lemma 3.4]; so such functions generate fields of finite transcendence degree), for instance the constituents of the algebro-geometric solutions of the Ernst equation [KM]; and all functions that arise from these by finitely many algebraic operations, differentiations and compositions. In one variable, solutions of algebraic differential equations *with differentially algebraic coefficients* are again differentially algebraic, so integrals are included. In several variables a function is differentially algebraic if all its partial derivatives are, but for an integral over one variable that contains the others as parameters this is in general not the case if the integrand is not holonomic: for `F(y₁,y₂)=∫₀^{y₁}ds/(s+eˢ+y₂)` the functions `F,∂₂F,∂₂²F,…` are algebraically independent. (At a zero `s` of `s+eˢ+y₂` the residue of `∂₂ⁿ(s+eˢ+y₂)^{−1}` has, as a function of `1+eˢ`, a pole of order exactly `2n+1` at 0; so no linear combination of these functions with coefficients depending on `y₂` has vanishing residues, and Ostrowski's theorem applies.) Another function that is not differentially algebraic is `Γ` (Hölder's theorem [Hö]).

**Notation.** Let `{i,k}={1,2}`. On the axis where `∂_{φ_k}=0` put `X_i=g(∂_{φ_i},∂_{φ_i})`, `𝔞_i=𝒜(∂_{φ_i})`, `𝔴_i=g(∂_t,∂_{φ_i})`. These are functions on a curve that are defined without reference to coordinates; `𝔞_i` and `𝔴_i` can be regarded as functions of `X_i`.

**Theorem 7.** (i) Let `j₁²≠j₂²` (`j₂=0` is allowed), and let `|Q|/M` have an arbitrary value in the non-extremal range `Q≠0` of RNT. The black holes with parameters `(M,Q,αj₁,αj₂)`, `0<α<α₀`, of Theorem 2(ii) have for all `α` outside an at most countable set the following properties.
 (A) There is an `i∈{1,2}`, independent of `α`, such that the functions `𝔞_i(X_i)` and `𝔴_i(X_i)` are hypertranscendental: they do not satisfy any algebraic differential equation, of whatever order, with coefficients in `ℂ(X_i)`. If `j₂=0`, this is true for `i=1`. (By Theorem 8(iv) in §9.14 [not included] it is true for every `i` with `j_i≠0`.) **[Note E2]**
 (B) There are no coordinates `y₁,…,y₅` on any open subset of the exterior region in which all components `g_ab(y)` of the metric are differentially algebraic functions.
(ii) Let `𝒰` be the region of Theorem 2(iii). For all `(M,Q,J₁,J₂)∈𝒰` outside a countable union of proper real-analytic subsets, (A) holds for `i=1` and for `i=2`, and (B) holds. For a single spin, let `𝒰^s=𝒰∩{J₂=0}`; this is a connected set that contains the RNT and the Myers–Perry black holes with `J₂=0` (§7.7). For all `(M,Q,J₁,0)∈𝒰^s` outside a countable union of proper real-analytic subsets of `𝒰^s`, (A) holds for `i=1`, and (B) holds.
(iii) *A single formula: no exceptions for slow rotation.* Let `F_ab(y;c)` be analytic functions of `y=(y₁,…,y₅)` and of finitely many constants `c=(c₁,…,c_L)` on a connected domain (or, if they are multivalued, on a connected covering of one; branches that are not connected by continuation in `(y,c)` count as different formulas, and finitely many formulas may be admitted at once), which for every fixed `c` are differentially algebraic functions of `y`; for example a finite formula with elementary, elliptic, hypergeometric or Heun functions, in which `c` comprises all constants, moduli and indices. Consider the set of all parameters `p∈𝒰` for which there is a value of `c` such that the `F_ab(·;c)` are the components of the metric in some coordinates on some open subset of the exterior region. It is contained in *one* proper real-analytic subset of `𝒰`. For the black holes in (i) only finitely many values of `α` in every interval `(0,α₁]`, `α₁<α₀`, are possible. So there is an `α_F>0`, which depends on the formula and on `M,Q,j₁,j₂`, such that *no* black hole with `0<α<α_F` is given by this formula, whatever the values of its constants are.

So for almost all parameters in `𝒰` no formula of the kind described above exists, in whatever coordinates, on whatever part of the exterior, and however its constants depend on `M,Q,J₁,J₂`. (Formulas that contain the parameters as variables are the subject of Theorem 8 in §9.14 [not included], formulas for individual black holes with further special functions that of Theorem 9 in §9.15 [not included].) The hypothesis `J₁²≠J₂²` is necessary: for `J₁=±J₂` all metric functions of (1.1) are differentially algebraic, `B(x)` satisfies an algebraic differential equation of order 5 (Theorem 6) [not included].

*Idea of the proof.* We use the Taylor expansion of the black holes in `α` to all orders. All its coefficients are finite sums of harmonics on `S³` with radial functions that satisfy linear differential equations over `ℂ(x)`; so a differential Galois group acts on them. If `𝔞_i(X_i)` satisfied an algebraic differential equation of order `r`, then the variations of `𝔞_i` under the Lie algebra of this group would satisfy a *linear* equation of order `r`, and there could be at most `r` independent ones. But the homogeneous radial equations in the odd harmonics, which have levels `n=1,2,3,…`, are Heun-type equations with the Galois group `SL₂(ℂ)`, among which there are infinitely many inequivalent ones; and for `J₁²≠J₂²` the logarithm in the second-order metric (7.4) couples each level to the next one in such a way that infinitely many inequivalent ones appear. So there are infinitely many independent variations.

A different proof of a weaker statement – for almost all parameters there is no formula of type (O,G) – which uses the results of §§9.1–9.11 [not included] instead of the expansion in `α`, is given in the separate file `appendix_second_proof.md` [not included]. It is not needed here.

### 9.13 Proof of Theorem 7

**Step 0: gauge and harmonics.** Fix `(x_+,q)` and `(j₁,j₂)` with `j_Lj_R=(j₁²−j₂²)/4≠0`, and consider the black holes with the mass and charge of RNT with these parameters and `J_i=−(π/G_N)αsj_i`, `|α|<α₀`. By §7.5 their metric has no terms that mix `dx,dθ` with `dt,dφ₁,dφ₂`. So we can write

```
ds² = −N²(dt+ω)² + g ,   𝒜 = φ(dt+ω)+a ,   β := φω+a ,   H := dβ − dφ∧ω ,                                (9.16)
```

where `N,φ` are functions, `ω,a,β` 1-forms with components along `dφ₁,dφ₂` only, and `g` is a Riemannian metric on the four-dimensional space with coordinates `(x,θ,φ₁,φ₂)`; everything depends on `x,θ,α` only. `β` has the components `𝒜(∂_{φ_i})`. The Maxwell equations and the components of the Einstein equations that are odd under `(t,𝒜)→−(t,𝒜)` are

```
d(N⋆H) = 0 ,       d(N³⋆dω) = 4N dφ∧⋆H ,                                                                 (9.17)
```

with the Hodge operator `⋆` of `g` on 2-forms, which depends only on the conformal class of `g`. They are *linear in `(ω,β)`*. The reflection `φ_i→−φ_i` maps the black hole with parameter `α` to the one with `−α` (uniqueness in §7.5). So `N,φ,g` are even and `ω,β` odd in `α`. Let `Φ_n` be the coefficient of `αⁿ` in `(N,φ,g;ω,β)`: it consists of `(ω_n,β_n)` for odd `n` and of `(N_n,φ_n,g_n)` for even `n`.

*Harmonics.* Let `γ=dz²/(4z(1−z))+z dφ₁²+(1−z)dφ₂²`, `z=sin²θ`, be the metric of the unit S³. Denote by `(a,b)` the irreducible representation of SO(4) with spins `a,b`. It contains a non-zero vector that is invariant under the two rotations only if `a,b` are integers, and then exactly one up to factors, on which `(φ₁,φ₂)→(−φ₁,−φ₂)` acts by `(−1)^{a+b}`. Let `⋆₃` be the Hodge operator of `γ`. The invariant fields that can occur are series in the following harmonics, with coefficients depending on `x`:
* functions `S_m` of type `(m,m)`, `m≥0`, `∇²S_m=−4m(m+1)S_m`; `S_1=S=1−2z`;
* 1-forms `V_n^±` of type `(n,n−1)`, `(n−1,n)`, `n≥1`, with `⋆₃dV_n^±=±2nV_n^±` and components along `dφ₁,dφ₂` only; `V_1^±=V_±=z dφ₁±(1−z)dφ₂`;
* symmetric tensors `S_mγ`; the trace-free part of `∇∇S_m`, `m≥1`; and transverse trace-free tensors of type `(m+2,m)`, `(m,m+2)`, `m≥0`. (The tensors `𝓛_Vγ`, `V=V_n^±`, are excluded by their parity.)

We call `n` the *level* of `V_n^±`. For `V=f dφ₁+k dφ₂` one has `⋆₃dV=−2zk'dφ₁+2(1−z)f'dφ₂`. So the components `f,k` of `V_n^±` are polynomials of degree `n` in `z`, and their coefficients of `zⁿ` are in the ratio `1:∓1`. Hence the projection of a 1-form with polynomial components of degree `≤n+1` to the level `n+1` is determined by the coefficients of `z^{n+1}`. We normalise `V_{n+1}^±` as the projection `[SV_n^±]_{n+1}` of `SV_n^±` to the level `n+1`. Then the coefficients of `zⁿ` in `V_n^±` are `(−2)^{n−1}(1,∓1)`, and since `⟨V_±,f dφ₁+k dφ₂⟩=f±k`,

```
[ S V_n^± ]_{n+1} = V_{n+1}^± ,       [ V_±⟨V_±,V_n^∓⟩ ]_{n+1} = −V_{n+1}^± .                              (9.28)
```

The reflection `φ₂→−φ₂` exchanges `V_n^+` and `V_n^-`. So `V_n^-(∂_{φ₁})=V_n^+(∂_{φ₁})` and `V_n^-(∂_{φ₂})=−V_n^+(∂_{φ₂})`. On the axis `z=1` the value of `V_n^±(∂_{φ₁})` is not 0, because `f` satisfies `z((1−z)f')'+n²f=0` and the only regular solution with `f(1)=0` is 0; in the same way `V_n^±(∂_{φ₂})≠0` at `z=0`. (Script 28 D checks these statements for `n≤8`.)

*Gauge.* The coordinates `x,θ` can still be changed by a formal power series in `α²` of transformations generated by invariant vector fields `X∂_x+grad_γL`. For `g₀=(x/(4Δ))dx²+xγ`

`𝓛g₀ = 2x∇∇L + Xγ + 2dx·d_{S³}( x∂_xL+(x/(4Δ))X ) + (…)dx² .`

So at each order `n` there is exactly one such field (up to functions `L(x)`, which generate nothing) after whose application `g_n` contains no trace-free part of `∇∇S_m` (this fixes the components of `L` of type `(m,m)`, `m≥1`), no terms `dx·dS_m` (this fixes the same components of `X`), and no term `S_0γ` (this fixes the component of `X` of type `(0,0)`). *In the following `Φ_n` denotes the coefficients in this gauge.*

*Every `Φ_n` contains only finitely many harmonics.* To see this we first use a slightly different gauge: the same three conditions, imposed on the restriction `h=g−N²ω²` of the five-dimensional metric to the surfaces `t=const` instead of `g`. (`h` has the same zeroth order `g₀`, so again there is exactly one field at each order. Its component `X` of type `(0,0)` changes `x` only and influences neither the other conditions nor the present statement; we leave it out.) *In this gauge the five-dimensional fields `(g_{μν},𝒜_μ)` contain finitely many harmonics at each order.* We use induction. `h` is the same tensor in the coordinates `(t,φ_i)` and in the co-rotating coordinates `(t̂,φ̂_i)` of §7.2, in which the fields are smooth at the horizon. Therefore `L` is smooth on `x≥x_+` and `O(r^{−ε})`, and `X` is `Δ` times a smooth function and `O(r^{2−ε})`; so the gauge transformations preserve the regularity at the horizon and the fall-off. Assume that the statement is true for the orders `1,…,n−1`, and apply only the transformations of order `<n`. The sources in the linear equations for the coefficient of order `n` contain finitely many harmonics. Its components with respect to all other types satisfy the homogeneous linearised equations. They are regular in the sense of §7.1, since the terms by which the coefficients in terms of `(t,φ_i)` and of `(t̂,φ̂_i)` differ contain, by the induction hypothesis, only finitely many harmonics; and they fall off. By Proposition P they are pure gauge, apart from the types `(0,0),(1,0),(0,1)`. So they vanish after the transformation of order `n`, since the gauge is unique.
The coefficients of `(N,φ,g;ω,β)` are obtained from those of the five-dimensional fields by multiplications and by divisions by powers of `N_0²=Δ/x²`. So they contain finitely many harmonics, too, and so do the generators of the transformations that lead to the gauge defined above. (These are singular at `x=x_+`: for instance `g_2` contains the term `N_0²ω_1²`, which is proportional to `1/Δ`. This does no harm, because from now on all functions are considered near a point `x₀>x_+` only.)

**Step 1: the radial equations.** In this step and in Step 3 a field is given by its deviation from RNT, `ε` is a parameter with `ε²=0`, and `S_m,V_n^±` are as above.

*Odd modes.* Let `ω=w(x)V`, `β=√3b(x)V` with `⋆₃dV=κV`. As `⋆(dx∧V)=2√Δ⋆₃V` and `⋆(⋆₃V)=dx∧V/(2√Δ)` for the metric `g₀/x=dx²/(4Δ)+γ`, (9.17) on the background `N=√Δ/x`, `φ=−√3q/(2x)` is

```
[(2Δ/x)h]' = (κ²/(2x)) b ,     [(2Δ²/x³)w']' − (κ²Δ/(2x³)) w = (12qΔ/x³) h ,     h := b' − qw/(2x²) .     (9.18)
```

For `κ=±2n` it is solved by

```
b = 2qY ,   w = (12q²/(σ+2s)) (xY)' ,    L_{n,σ}Y := (ΔY'/x)' − ( n²/x + σ/x² + 3q²/x³ )Y = 0 ,
σ = σ_±(n) := −s ± √( s²+3(n²−1)q² ) ,      so that  σ(σ+2s) = 3(n²−1)q² .                                 (9.19)
```

(To verify this, note that `(Δ/x³)(xY)'` has the derivative `[(n²−1)/x²+(σ+2s)/x³]Y`.) For `n≥2` this gives two two-dimensional spaces `M_{n,+}`, `M_{n,−}` of pairs `(w,b)`, which together span the four-dimensional space of solutions. For `n=1` only `σ=0` is allowed; `L_{1,0}=L₀`, and we denote this space of solutions by `M_{1,+}`; the other two solutions, `(w,b)=(x³/Δ,0)` and `((2q²−2sx)/Δ,−q/x)`, are rational. The pairs `(n,+)`, `n≥1`, and `(n,−)`, `n≥2`, are called *sectors*. For `Y` in the space of solutions of `L_{n,σ}` we write `u(Y)` for the pair `(w,b)` in (9.19).

*Even modes.* Let `ξ=(2x−s)/δ`, `δ=x_+−x_-`, `Λ=ln((x−x_-)/(x−x_+))`. The even homogeneous solutions of type `(m,m)`, `m≥1`, have the form

`N=(√Δ/x)(1+ε𝗇S_m) ,  φ/√3=−q/(2x)+ε𝗉S_m ,  g=(x/(4Δ))(1+ε(ζ+𝖼)S_m)dx²+x(1+εζS_m)γ .`

The linearised equations imply `ζ=−𝗇−𝖼/2` and express `𝗇'',𝗉'',𝖼,𝖼'` linearly in terms of `𝗇,𝗇',𝗉,𝗉'`, with coefficients in `ℂ(x)`. So there are at most four independent solutions. They are given by the solutions `y(ξ)` of Legendre's equation `((ξ²−1)y')'=m(m+1)y` (here `'=d/dξ`):

```
𝖼=2y' ,  𝗇=η(sx−2q²)/(xδ) ,  𝗉=qΔη/(x²δ) ,  η=(2/3)(ξ²−1)y''+(1/3)ξy' ;       
𝖼=0 ,   𝗇=2qΔy'/x ,          𝗉=Δ(sx−2q²)y'/(2x²) .                                                        (9.20)
```

*Derivation.* The transformation `𝔐` of §7.1 maps RNT to the vacuum solution with `N_S²=(x−x_+)/(x−x_-)=(ξ−1)/(ξ+1)`, `u_S=0`, and leaves `g̃=Ng`, hence also `𝖼`, unchanged. Let `𝗇_S,υ_S` be the amplitudes of `N` and `u` there. The trace-free part of (7.2) on the sphere gives `ζ=−𝗇−𝖼/2`, and with `μ=m(m+1)` the components `(x,θ)` and `(x,x)` for the vacuum solution are `3𝗇_S=(ξ²−1)𝖼'+½ξ𝖼`, `6𝗇_S'=−3ξ𝖼'+(2μ−3)𝖼`. So `(ξ²−1)𝖼''+4ξ𝖼'+(2−μ)𝖼=0`, i.e. `𝖼=2y'` and `𝗇_S=η`. The function `υ_S` decouples: `((ξ+1)²υ_S')'=μ(ξ+1)υ_S/(ξ−1)`, so `υ_S` is a multiple of `(ξ−1)y'`. The inverse transformation gives (9.20); in particular the number of independent solutions is exactly four.

The amplitude of a tensor mode, `g=g₀+εxτ𝖳`, `𝖳` of type `(m+2,m)` or `(m,m+2)`, satisfies `(Δτ')'=(m+1)(m+2)τ`, which is Legendre's equation of degree `m+1` in `ξ`. For type `(0,0)` the solutions are the variations of `M`, `Q`, of the scale of `t` and of an additive constant in `φ`; they are rational. Since the solutions of Legendre's equation lie in `ℂ(x,Λ)`, *all even homogeneous solutions lie in `ℂ(x,Λ)`.* (Script 28 A verifies (9.18), (9.20), the equation for `τ` and the statements on the number of solutions in the full linearised five-dimensional equations, for arbitrary `n` and `m`.)

*The field of coefficient functions.* We consider functions of `x` near a point `x₀>x_+`. At every order the coefficients of the harmonics in `Φ_n` satisfy one of the systems just described with an additional inhomogeneity, a polynomial over `ℂ(x)` in the coefficient functions of lower order and their derivatives. So by induction each of them is a solution of a homogeneous linear differential equation over `ℂ(x)`: functions with this property are closed under sums, products, derivatives, and under the solution of inhomogeneous linear systems over `ℂ(x)`. (For `N` we take the coefficient functions of `N/N_0`, `N_0=√Δ/x`; only `N²` and `N'/N` occur in the equations.) For `N=1,2,…` let `𝖥_N` be Picard–Vessiot extensions of `ℂ(x)` with `𝖥_1⊂𝖥_2⊂…`, such that `𝖥_N` contains the coefficient functions of `Φ_1,…,Φ_N`, the functions `ℓ` and `Λ`, and all solutions `Y` of `L_{n,σ}Y=0` for all levels `n≤N` and all levels that occur in `Φ_1,…,Φ_N`. Let `𝖦_N` be the differential Galois group of `𝖥_N` over `ℂ(x)`. Its Lie algebra `𝔤_N` consists of the derivations of `𝖥_N` that commute with `d/dx` and vanish on `ℂ(x)`. We use the following standard facts [Si, Thm 1.3.9, Cor. 1.3.10]: for every Picard–Vessiot extension `𝖥'⊂𝖥_N` of `ℂ(x)` the restriction from `𝔤_N` to the corresponding Lie algebra is onto; the elements of `𝖥_N` that are annihilated by `𝔤_N` are those that are algebraic over `ℂ(x)`. Let `𝔤=lim 𝔤_N` (inverse limit); the maps `𝔤→𝔤_N` are onto.

*An element `v∈𝔤_N` acts on `Φ_1,…,Φ_N` through the coefficient functions. As it is a derivation that commutes with `d/dx`, `vΦ=Σ_{i≤N}αⁱvΦ_i` satisfies, up to order `N`, the equations obtained by linearising the field equations at the black hole `Φ`.* In particular, if `vΦ_i=0` for `i<j`, then `vΦ_j` is a homogeneous solution: a combination of the solutions of (9.18) if `j` is odd, and an element of `ℂ(x,Λ)⊗`(harmonics) if `j` is even.

**Step 2: the Galois groups of the homogeneous equations.** `L_{n,σ}` is Fuchsian with the exponents `(−1,3)` at 0 and `(0,0)` at `x_±`, and `Y~x^{±n}` at infinity. For a solution `Y` we put `P=ΔY'/x`; with `V_{n,ε}=n²/x+σ/x²+3q²/x³`, `σ=σ_ε(n)`, one has `Y'=xP/Δ`, `P'=V_{n,ε}Y`, and for two solutions `⟨Y,Z⟩:=(Δ/x)(YZ'−Y'Z)` is constant. Let `T_0,T_-,T_+` be the monodromy matrices for loops around `0,x_-,x_+` that start at a point of the interval `(0,x_-)` (the loop around `x_+` avoids `x_-`); these loops generate the fundamental group of `ℂ∖{0,x_-,x_+}`. The matrices have determinant 1, and they are unipotent because the exponents are integers. By Schlesinger's theorem [Si, Prop. 1.3.27] the differential Galois group of finitely many of these equations is the Zariski closure of the monodromy group. Two sectors are called *equivalent* if their spaces of solutions are isomorphic as modules over the monodromy group.

Let `Y_{[0]}=x³(1+O(x))` and `Y_{[−]}=1+O(x−x_-)` be the solutions that are regular at 0 and at `x_-`, and let `P_*(n,ε)` be the limit of `P=ΔY_{[0]}'/x` for `x→x_-`, `x<x_-`.

**Lemma G1.** Let `0<x_-<x_+` be arbitrary.
(a) In every sector `V_{n,ε}>0` on `(0,x_-]`, `P_*(n,ε)>0`, and

```
tr( T_0T_- ) = 2 + (π²x_-/(36q⁸δ))·[ n(σ+2s)P_*(n,ε) ]²  > 2 .                                            (9.37)
```

(b) The differential Galois group of every sector is `SL₂(ℂ)`, and in every sector there is a basis of solutions of the form

`Y_dec = x^{−n}(1+O(1/x)) ,    Y_gr = xⁿ(1+O(1/x)) + λ_{n,ε} ln x·Y_dec      with λ_{n,ε}≠0 .`

(c) If two different sectors `(n,ε)`, `(n',ε')` are equivalent, then `|n'−n|≥3`; and if `ε=+`, then `ε'=−` and `n'≥n+3`. So a class of equivalent sectors contains at most one sector with `ε=+`, and all other sectors of such a class have a higher level.
(d) Let `𝖧` be generated over `ℂ(x)` by `Λ` and by the solutions of `L_{n,σ}Y=0` and their derivatives for finitely many sectors. Then the differential Galois group of `𝖧` is the product of the additive group, which acts by `Λ→Λ+const`, and of one factor `SL₂(ℂ)` for each class of equivalent sectors that occurs. This factor acts on the solutions of every sector of the class by the standard representation, and trivially on those of the other sectors.
(e) Let `𝖹` be the set of the values of `x_-/x_+∈(0,1)` for which there are two different equivalent sectors. `𝖹` is at most countable.

*Proof.* (a) `V_{n,+}>0` because `σ_+(n)≥0`. Let `ε=−`, `n≥2`, `N=n²−1`, `R=√(s²+3Nq²)`; so `σ=−s−R`. The polynomial `x³V_{n,−}=n²x²−(s+R)x+3q²` is positive at `x=0` and at `x=x_-`, where its value is `x_-(2x_++Nx_-−R)`, since `(2x_++Nx_-)²−R²=3x_+²+(N−2)x_+x_-+(N²−1)x_-²>0`. If it had a zero in `(0,x_-)`, both its zeros would lie there. Then their product would be `3q²/n²<x_-²`, i.e. `X:=√3nq>3x_+`, and `(s+R)²≥12n²q²=4X²`, i.e. `R≥2X−s>0`. With `R²=s²+X²−3q²` the last inequality gives `3X²−4sX+3q²≤0`, hence `X<4s/3<8x_+/3`, a contradiction.
Near `x=0` one has `Y_{[0]}~x³`, `P~3q²x`. As long as `Y_{[0]}` is positive, `P'=V_{n,ε}Y_{[0]}>0`, so `P>0` and `Y_{[0]}'=xP/Δ>0`. Hence `Y_{[0]}` and `P` are positive and increasing on `(0,x_-)`. Since `Y_{[0]}` has at most a logarithmic singularity at `x_-`, `P_*(n,ε)=∫_0^{x_-}V_{n,ε}Y_{[0]}dx` is finite and positive.
Because of `σ(σ+2s)=3(n²−1)q²` the recursion at `x=0` gives a second solution

`Ỹ = x^{−1} − (σ+2s)/(3q²) + 0·x + n²(σ+2s)x²/(9q⁴) + … + μ ln x·Y_{[0]} ,     μ = n²(σ+2s)²/(36q⁶) ,`

and at `x_-` there is a solution `Y_{[−]}ln(x−x_-)+`(analytic function). Since `⟨Y_{[0]},Ỹ⟩=−4q²` and `⟨Y_{[−]},Y_{[−]}ln(x−x_-)+…⟩=−δ/x_-`,

`T_0Z = Z − (2πiμ/(4q²))⟨Y_{[0]},Z⟩Y_{[0]} ,     T_-Z = Z − (2πix_-/δ)⟨Y_{[−]},Z⟩Y_{[−]} ,`

and `⟨Y_{[0]},Y_{[−]}⟩=−P_*(n,ε)`, the value at `x_-`. This gives (9.37). (`σ+2s=s±R` is not 0, because `R>s` for `n≥2`.)
(b) By (a) `T_0` and `T_-` are unipotent and `≠1`, and their eigenvectors `Y_{[0]},Y_{[−]}` are linearly independent. So the closure of the group generated by them contains two different unipotent one-parameter groups and is equal to `SL₂`. If there were no logarithm at infinity, the monodromy around infinity would be trivial. Then `T_0T_-T_+=1` for a suitable choice of the loop around `x_+`, and `tr(T_0T_-)=tr T_+^{−1}=2`, in contradiction to (9.37).
(c) By (9.37) the number `n|σ+2s|P_*(n,ε)` is the same for equivalent sectors. Let `(n,ε)`, `(n̂,ε̂)` be two sectors with `V_{n̂,ε̂}≥V_{n,ε}`, `≢`, on `(0,x_-]`, and let `Ŷ_{[0]},P̂` belong to the second one. Then `(Y_{[0]}P̂−PŶ_{[0]})'=(V_{n̂,ε̂}−V_{n,ε})Y_{[0]}Ŷ_{[0]}≥0`, and `Y_{[0]}P̂−PŶ_{[0]}→0` for `x→0`; so `(Ŷ_{[0]}/Y_{[0]})'=x(Y_{[0]}P̂−PŶ_{[0]})/(ΔY_{[0]}²)≥0`, `Ŷ_{[0]}≥Y_{[0]}`, and `P_*(n̂,ε̂)=∫V_{n̂,ε̂}Ŷ_{[0]}dx>∫V_{n,ε}Y_{[0]}dx=P_*(n,ε)`. Since `σ_+(n)` is non-decreasing in `n`, `n(σ_+(n)+2s)P_*(n,+)` is strictly increasing in `n`. Since `σ_-(n)<σ_+(n)` and `|σ_-(n)+2s|=R−s<R+s=σ_+(n)+2s`, this number is for `(n,−)` smaller than for `(n,+)`. So `(n,+)` is not equivalent to `(n',+)`, `n'≠n`, and if it is equivalent to `(n',−)`, then `n(σ_+(n)+2s)P_*(n,+)<n'(σ_+(n')+2s)P_*(n',+)`, i.e. `n<n'`.
It remains to show that the levels of two different equivalent sectors `(n,ε)`, `(n',ε')` cannot differ by 0, 1 or 2; here the signs are arbitrary, and we may assume `n≤n'`. Let `V=V_{n,ε}`, `V̂=V_{n',ε'}`. An isomorphism of the two spaces of solutions has the form `Ŷ=AY+BP`, `P̂=CY+DP`. By Cramer's rule `A,B,C,D` are single-valued functions of moderate growth at the singular points, so they are rational; and `AD−BC` is a constant `c≠0`, because `⟨·,·⟩` is constant in both sectors. The isomorphism maps the regular solutions at `x_±`, `Y_{[0]}` and `Y_dec` to multiples of the corresponding solutions of the second sector, and the exponents at `0` and `x_±` are the same in both sectors. So Cramer's rule shows that `A,B` are analytic at `x_±` and at `0`, that `B=O(x²)` for `x→0`, and that `A,B=O(x^{n'−n})` for `x→∞`. Hence `A,B` are polynomials of degree `≤n'−n`, and `B` is divisible by `x²`. If `B=0`, then `Ŷ=AY`, so `A²` is constant and `V̂=V`, a contradiction. This excludes `n'=n` and `n'=n+1`. Let `n'=n+2` and `B=bx²`, `b≠0`. Put `a=n+1`, `R=ε√(s²+3(n²−1)q²)`, `R̂=−ε'√(s²+3((n+2)²−1)q²)`, `ς=R+R̂`, `κ=(R̂−R)/2`; so `V=n²/x+(R−s)/x²+3q²/x³` and `V̂=(n+2)²/x−(R̂+s)/x²+3q²/x³`. The equations `Ŷ'=xP̂/Δ`, `P̂'=V̂Ŷ` give

```
C = (Δ/x)(A'+BV) ,    D−A = ΔB'/x = 2bΔ ,    (A+D)' = (V̂−V)B = b(4ax−ς) ,
hence   A' = b(2nx+s−ς/2) ,    C = bΔ( a²−1−κ/x+3q²/x² ) ,
(A+D)² − 4c = (D−A)² + 4BC = 4b²Δ( a²x² − (s+κ)x + 4q² ) .                                                (9.39)
```

With `A+D=b(2ax²−ςx+c₀)` the coefficients of `x³,x²,x` in (9.39) are

`aς=(a²+1)s+κ ,    ς²+4ac₀=4( (a²+4)q²+s(s+κ) ) ,    ςc₀=2q²(5s+κ) ,`

and `κς=(R̂²−R²)/2=6aq²`; in particular `ς≠0`. Elimination of `c₀,κ,q²` yields `(ς−2as)( a(2a²−5)ς−2(a⁴−4)s )=0`. So `q²=(a²−1)s²/3` or `q²=(a⁴−4)(a²−1)s²/(a²(2a²−5)²)`. Both values are larger than `s²/4`, whereas `q²=x_+x_-<s²/4`.
(d) Let two sectors be given and suppose that the Lie algebra of the closure for both together is not `sl₂⊕sl₂`. As it is mapped onto both factors, it is then the graph of an isomorphism, which is given by conjugation with a matrix `C`; so the monodromy matrices of the second sector are `χCT_γC^{−1}` with `χ=±1` depending on the loop `γ`. For the loops around `0,x_-,x_+` the matrices are unipotent in both sectors, so `χ=1`, and the sectors are equivalent. A subalgebra of a direct sum of simple Lie algebras that is mapped onto every sum of two of them is the whole sum. So for pairwise inequivalent sectors the group is the product of the groups `SL₂`. The solutions of equivalent sectors are mapped to each other by an isomorphism that commutes with the monodromy group, hence with its closure. Finally `∏SL₂` has no non-trivial homomorphism to the additive group.
(e) Put `x_+=1`, `s=1+x_-`, `q²=x_-`. *For `x_-→0`*

```
n(σ+2s)P_*(n,+) = 24n x_-²(1+O(x_-)) ,       n|σ+2s|P_*(n,−) = 6n(n²−1)x_-³(1+O(x_-)) .                    (9.38)
```

Indeed, with `x=x_-y` the equation `L_{n,σ}Y=0` becomes `((1−x_-y)(1−y)Y_y/y)_y=((n²x_-y²+σy+3)/y³)Y`. It depends analytically on `x_-` near `x_-=0`, as do its solutions `Y_{[0]}/x_-³=y³+…` and `Y_{[−]}` and thus `P_*/x_-²=−⟨Y_{[0]},Y_{[−]}⟩/x_-²`. At `x_-=0` one has `σ=0` for `ε=+` and `σ=−2` for `ε=−`; the solution `y³+…` is `y³·₂F₁(2,3;5;y)`, respectively `4y^{−1}∫_0^yt³(1−t)^{−1}dt`, and `(1−y)Y_y/y→12`, respectively 4, for `y→1`. Moreover `σ_++2s=2+O(x_-)` and `|σ_-+2s|=(3/2)(n²−1)x_-+O(x_-²)`.
The leading terms in (9.38) are different for different sectors. So for two different sectors the right-hand sides of (9.37) are two different analytic functions of `x_-∈(0,1)`, which are equal only on a countable set. Hence `𝖹` is countable. ∎

(Script 32 checks the formulas in (a), (c) and (e), and (9.37) with numerical monodromy matrices. It also examines numerically, for levels up to 24 and `10⁻⁴≤x_-/x_+≤0.99`, whether there are equivalent sectors. For pairs `(n,−)`, `(m,−)` the traces of `T_0T_-` are different, since `n|σ+2s|P_*(n,−)` increases with `n`. For pairs `(n,+)`, `(m,−)` they coincide for certain values of `x_-/x_+`, but there the traces of `T_-T_+` are different. So no element of `𝖹` is known. The set `𝖹` is used only in Lemma G4 [not included], that is for Theorem 8(i)–(iii) [not included], where the charge is a variable, and in Remark 6 of §9.14 [not included]; the proofs of Theorem 7 and of Theorem 8(iv) [not included] take equivalent sectors into account.)

*Consequences.* (a) By Levi's theorem and Lemma G1, for each class `𝔠` of equivalent sectors that occurs in `𝖥_N` there is a subalgebra `𝔰_𝔠⊂𝔤_N` which is isomorphic to `sl₂`, acts on the solutions of every sector of `𝔠` by the standard representation, and annihilates the solutions of all sectors that do not belong to `𝔠`, `Λ` and `ℓ`; for different classes these subalgebras commute. (A Levi subalgebra of `𝔤_N` is mapped onto the sum of the factors `sl₂` in Lemma G1(d). Take those of its simple ideals whose image is not zero; each of them is mapped isomorphically onto one factor. `v(ℓ)` is a constant for every `v∈𝔤_N`, and `v↦v(ℓ)` vanishes on semisimple subalgebras.) They also annihilate all even homogeneous solutions, which lie in `ℂ(x,Λ)`.
(b) `ℓ` is transcendental over the field `𝖧` of all homogeneous solutions in `𝖥_N`. For otherwise `ℓ` would lie in `𝖧`: the average of its conjugates over `𝖧` has the same derivative as `ℓ` and differs from it by a constant. Then `v↦v(ℓ)` would be a character of the Lie algebra of `𝖧`, hence equal to `c·v(Λ)` with a constant `c`, and `ℓ−cΛ` would be algebraic over `ℂ(x)`, hence, by the same argument, rational. This is impossible because the residues of `ℓ'−cΛ'`, `ℓ'=1/(x−x_-)−1/x`, `Λ'=1/(x−x_-)−1/(x−x_+)`, do not vanish. So there is `𝗀∈𝔤_N` with `𝗀(ℓ)=1` and `𝗀=0` on all homogeneous solutions: extend the derivation `∂/∂ℓ` of `𝖧(ℓ)`.

**Step 3: coupling of neighbouring levels.** Let an even mode `(𝗇,𝗉,𝖼)S`, `ζ=−𝗇−𝖼/2`, of type `(1,1)` be given, and an odd mode `ω=w₁V₁`, `β=√3b₁V₁` with `⋆₃dV₁=κ₁V₁`, `V₁=V_n^±`. In the order in which both are linear, let `(w,b)` be the amplitude of the odd field with respect to `V=[SV₁]_{n+1}`, `⋆₃dV=κV`. Put `M=κ−κ₁`, `h₁=b₁'−qw₁/(2x²)`, and

`t = (𝗇−𝖼/2)h₁ − 𝗉'w₁ .`

The part of level `n+1` of (9.17) is

```
[(2Δ/x)(h+t)]' = (κ/(2x)) [ κb − M𝗉w₁ + κ₁(𝗇+𝖼/2)b₁ ] ,                                                    (9.23)
[(2Δ²/x³)(w'+(3𝗇−𝖼/2)w₁')]' = (κΔ/(2x³)) [ κw + κ₁(3𝗇+𝖼/2)w₁ ] + (12qΔ/x³)(h+t) + (24Δ/x)𝗉'h₁ − (6Mκ₁/x)𝗉b₁ .   (9.24)
```

*Derivation.* The projection to the level `n+1` commutes with `⋆₃d`. So `S⋆₃dV₁` contributes `κ₁V`, `⋆₃d(SV₁)` contributes `κV`, and `⋆₃(dS∧V₁)=⋆₃d(SV₁)−S⋆₃dV₁` contributes `MV`. As `⋆` depends only on the ratio of `g_xx` to the metric on the sphere, `⋆(dx∧V₁)` is multiplied by `1−ε𝖼S/2` and `⋆(⋆₃V₁)` by `1+ε𝖼S/2`. The part of level `n+1` of `H` is `√3[(h−𝗉'w₁)dx∧V+(κb−M𝗉w₁)⋆₃V]`, that of `N⋆H` is therefore

`√3{ (2Δ/x)(h+t)⋆₃V + (1/(2x))[κb−M𝗉w₁+κ₁(𝗇+𝖼/2)b₁]dx∧V } ,`

which gives (9.23), and that of `N³⋆dω` is `(2Δ²/x³)(w'+(3𝗇−𝖼/2)w₁')⋆₃V+(Δ/(2x³))[κw+κ₁(3𝗇+𝖼/2)w₁]dx∧V`. In `4N dφ∧⋆H` the variation of `φ` contributes `12[𝗉'(2Δ/x)h₁−M𝗉κ₁b₁/(2x)]dx∧⋆₃V`; note `dS∧⋆₃V₁=0`. This gives (9.24).

*Tensor modes.* For an even mode `g=g₀+εxτV_±⊗V_±` the operator `W↦⋆(dx∧W)=2√Δ⋆₃W` is changed by `−ετ·2√Δ⋆₃(V_±⟨V_±,W⟩)` and a multiple of `⋆₃W`, and `W↦⋆(⋆₃W)=dx∧W/(2√Δ)` by `+ετdx∧V_±⟨V_±,W⟩/(2√Δ)` and a multiple of `dx∧W`. By (9.28) the coupling of `V₁=V_n^∓` to `V=V_{n+1}^±` is therefore given by (9.23), (9.24) with `𝗇=𝗉=0`, `𝖼=−2τ`, `κ₁=∓2n`, `κ=±(2n+2)`. (Script 28 B verifies (9.23), (9.24) for scalar and tensor modes in the full five-dimensional equations, for arbitrary levels.) An even mode of type `(1,1)` does not couple `V_n^±` to `V_{n+1}^∓`, a tensor mode `V_±⊗V_±` does not couple `V_n^±` to the level `n+1`, and modes of type `(0,0)` do not change the level.

*A bilinear identity.* Let `(w*,b*)` be a solution of (9.18) for the same `κ`, `h*=b*'−qw*/(2x²)`, and let `P_w=(2Δ²/x³)(w'+(3𝗇−𝖼/2)w₁')`, `P_b=(2Δ/x)(h+t)`. Then (9.23), (9.24) and (9.18) imply

```
𝖦' = 𝖡(w₁,b₁;w*,b*)   for   𝖦 := P_w w* − 12P_b b* − (2Δ²/x³)w*'w + (24Δ/x)h*b ,                          (9.25)
𝖡 := (2Δ²/x³)(3𝗇−𝖼/2)w₁'w*' + (κκ₁Δ/(2x³))(3𝗇+𝖼/2)w₁w* − (24Δ/x)[ (𝗇−𝖼/2)h₁h* − 𝗉'(w₁h*+h₁w*) ]
      − (6κκ₁/x)(𝗇+𝖼/2)b₁b* + (6M𝗉/x)(κw₁b*−κ₁b₁w*) ,
```

since all terms with `w,b` cancel. `𝖡` depends only on the given modes.

*The logarithm in the second-order solution.* By (7.3), (7.4) and (2.3) `Φ_2=ℓΦ_2*+`(rational terms). As `Φ_1` is rational, `Φ_2*=𝗀Φ_2` is an even homogeneous solution. It consists of the mode of type `(1,1)` with

```
(𝗇,𝗉,𝖼) = j_Lj_R(𝗇*,𝗉*,𝖼*) ,   𝗇*=−(32/(3q²))(2x−s+2q²/x) ,   𝗉*=32Δ/(3qx²) ,   𝖼*=−64s/q² ,
and of the tensor modes  xτ*( j_L²V_+⊗V_+ + j_R²V_-⊗V_- ) ,   τ*=−(32/q²)(2x−s) ,                         (9.26)
```

up to a part of type `(0,0)`. (The transition from (7.3) to the form (9.16), to the gauge of Step 0 and to fixed `M,Q` changes only the rational part of `Φ_2` and the part of type `(0,0)`.)

*Residues.* Let `Y∈{Y_dec,Y_gr}` in the sector `(n,ε)` and `Z∈{Z_dec,Z_gr}` in a sector `(n+1,ε')`, and insert `(w₁,b₁)=u(Y)`, `(w*,b*)=u(Z)` in `𝖡`. At infinity `𝖡` is a power series in `1/x` with finitely many positive powers, plus terms with `ln x`. The coefficient of `x^{−1}` in the part without logarithms is

```
                                                        on (Y_dec,Z_gr)        on (Y_gr,Z_dec)
(𝗇,𝗉,𝖼)=(𝗇*,𝗉*,𝖼*) ,   κ₁=±2n , κ=±(2n+2) :              −4096 q²                 0
(𝗇,𝗉,𝖼)=(0,0,−2τ*) ,    κ₁=∓2n , κ=±(2n+2) :             −12288 q²                 0                        (9.27)
```

for all `n≥1` and all choices of `ε,ε'`. This is a computation with the first three terms of the series `Y=x^N(1+c₁/x+c₂/x²+…)`, `N=±n`, where `c₁=−(sN(N−1)+σ)/(n²−(N−1)²)`, … (script 28 C, with `n,s,q` as symbols). Terms in which the derivative falls on the logarithm in `Z_gr` or `Y_gr` do not contribute, because they are `O(x^{−2n−1})`.

**Step 4: the coupling cannot be removed by a rational transformation.** Let `Y` be a solution in the sector `(n,ε)`, `Z` a solution in the sector `(n+1,+)`, and `(η,η̃)∈ℂ²`. `𝖡^±(Y,Z)` denotes the function `𝖡` in (9.25) for the coupling to `V=V_{n+1}^±`, with the odd mode `u(Y)(ηV_n^++η̃V_n^-)` (the sum of the contributions of `V_n^+` and `V_n^-`), the even mode `Φ_2*`, and `(w*,b*)=u(Z)`.

**Lemma G2.** Let `(n,ε)` be a sector and `(η,η̃)≠0`. There are no two bilinear forms `𝖦^±(Y,Z)` in `(Y,Y')` and `(Z,Z')` with coefficients in `ℂ(x)` such that `𝖦^±(Y,Z)'=𝖡^±(Y,Z)` for *all* solutions `Y` of the sector `(n,ε)` and all solutions `Z` of the sector `(n+1,+)`.

*Proof.* Suppose there are. With `λ₁=λ_{n,ε}`, `λ=λ_{n+1,+}` consider the element

`I = λ₁ Y_dec⊗Z_gr − λ Y_gr⊗Z_dec`

of the tensor product of the two spaces of solutions. Continuation around infinity changes `Y_gr` by `2πiλ₁Y_dec` and `Z_gr` by `2πiλZ_dec`, so it leaves `I` invariant. Hence `𝖦^±(I)` is single-valued near infinity. It is a Laurent series in `1/x` with finitely many positive powers, and the coefficient of `x^{−1}` in its derivative `𝖡^±(I)` is 0. On the other hand, by (9.26), (9.27) this coefficient is

`−4096q²λ₁( j_Lj_Rη + 3j_L²η̃ )` for `𝖡^+` ,    `−4096q²λ₁( 3j_R²η + j_Lj_Rη̃ )` for `𝖡^-` .

The determinant of this linear system for `(η,η̃)` is `j_L²j_R²−9j_L²j_R²=−8j_L²j_R²≠0`, and `λ₁≠0` by Lemma G1(b). So at least one of the two coefficients is not 0, a contradiction. ∎

(Script 29 confirms this numerically without using (9.25)–(9.27): for the levels `1→2`, `2→3`, `3→4`, all signs, and two values of `x_-/x_+` the monodromy matrices of the coupled system do not split, and the obstructions for the scalar and the tensor mode have the ratio 1/3.)

**Step 5: infinitely many sectors are active.** We say that *the sector `(n,ε)` is active* if there are `N`, `j≤N` and `v∈𝔤_N` such that `vΦ_i=0` for `i<j` and the homogeneous solution `vΦ_j` has a non-zero component in this sector, that is in `M_{n,ε}⊗ℂ²`, where `ℂ²` is spanned by `V_n^+,V_n^-`. Here `j` is odd. Since elements of `𝔤_N` can be restricted to `𝖥_{N'}`, `N'<N`, and lifted to `𝖥_{N'}`, `N'>N`, every `N≥j` can be used.

*The sector `(1,+)` is active, with `j=3`.* By (7.5) the components of `β_3/(2√3)` with respect to `V_±` are `c_±g_*` plus an element of `ℂ(x)[ℓ]`, where

`c_+ = −(1024q³/(3s))( j_L³−j_Lj_R²/3 ) ,    c_- = −(1024q³/(3s))( j_R³−j_Rj_L²/3 ) .`

(The changes of gauge and of notation that lead from §7.3 to Step 0 add only elements of `ℂ(x)[ℓ]`.) As `j_Lj_R≠0`, `(c_+,c_-)≠0`. Let `𝔤'={v∈𝔤_3 : v(ℓ)=0}`, an ideal of `𝔤_3`. It annihilates `Φ_1` and `Φ_2` and contains `𝔰_𝔠` for the class `𝔠` of `(1,+)`. For `v∈𝔤_3` we have `L₀(vg_*)=v(x⁻⁴)=0`. Suppose `vg_*=0` for all `v∈𝔤'`. Then for `v∈𝔤_3`, `v'∈𝔤'`: `v'(vg_*)=v(v'g_*)−[v,v']g_*=0`; so `vg_*` is a solution of `L₀y=0` that is annihilated by `𝔰_𝔠`, i.e. `vg_*=0`. So `g_*` is algebraic over `ℂ(x)`, and the average of its conjugates is a rational solution of `L₀y=x⁻⁴`, in contradiction to Lemma B. Hence there is `v∈𝔤'` with `vg_*≠0`. The component of `vΦ_3` in the sector `(1,+)` is `u(Y)(c_+V_++c_-V_-)` with `qY=vg_*`.

**Lemma G3.** If the sector `(n₀,ε₀)` is active, then there is an active sector `(k,ε')` with `k>n₀`.

*Proof.* Choose `v,j` for the sector `(n₀,ε₀)` as in the definition. Let `𝔠` be its class, and let `(n,ε)` be the sector of the highest level among the sectors of `𝔠` in which `vΦ_j` has a non-zero component. (It is unique, since two sectors of the same level are not equivalent by Lemma G1(c).) So `n≥n₀`. Let `𝔠*` be the class of the sector `(n+1,+)`. By Lemma G1(c) all sectors of `𝔠*` have a level `≥n+1`; in particular `𝔠*≠𝔠`. It is therefore sufficient to show that `𝔠*` contains an active sector. *Suppose that no sector of `𝔠*` is active.* Let `N≥j+2`, `N≥n+1`, and `𝔰=𝔰_{𝔠*}⊂𝔤_N`.

(1) *`𝔰` annihilates `Φ_1,…,Φ_N`.* Suppose this is true for `Φ_i`, `i<k`. Then `σΦ_k`, `σ∈𝔰`, belongs to the finite-dimensional space `𝖶` of homogeneous solutions with the harmonics that occur in `Φ_k`, on which `𝔤_N` acts, and `σ↦σΦ_k` is a 1-cocycle. By Whitehead's lemma there is `h∈𝖶` with `σΦ_k=σh` for all `σ∈𝔰`. `𝔰` acts non-trivially only on the sectors of `𝔠*`. So `σh` lies in these sectors; as none of them is active, `σh=0`.

(2) *`𝔤_N=𝔤_N^𝔰⊕𝖱`, where `𝖱=[𝔰,𝔤_N]` is the sum of the non-trivial irreducible `𝔰`-submodules of `𝔤_N`; all elements of `𝖱` annihilate `Φ_1,…,Φ_N`.* Let `𝖱₁⊂𝔤_N` be a non-trivial irreducible submodule, and suppose that it annihilates `Φ_i` for `i<k` but not `Φ_k`. By (1), `[σ,ϱ]Φ_k=σ(ϱΦ_k)` for `σ∈𝔰`, `ϱ∈𝖱₁`. So `ϱ↦ϱΦ_k` is a homomorphism of `𝔰`-modules from `𝖱₁` to `𝖶`, and it is injective. The image is a non-trivial irreducible submodule, so it lies in the sectors of `𝔠*`, and one of them would be active.

(3) *`𝔦=𝖱+[𝖱,𝖱]` is an ideal of `𝔤_N`, contains `𝔰`, and annihilates `Φ_1,…,Φ_N`.* `[𝔤_N^𝔰,𝖱]⊂𝖱`, and therefore `[𝔤_N^𝔰,[𝖱,𝖱]]⊂[𝖱,𝖱]`; as `[𝖱,𝖱]⊂𝔤_N^𝔰⊕𝖱`, also `[𝖱,[𝖱,𝖱]]⊂𝖱+[𝖱,𝖱]`. Derivations that annihilate the `Φ_i` form a Lie algebra.

(4) Let `𝖪={f∈𝖥_N : 𝔦f=0}`. This is a field that is closed under `d/dx` and stable under `𝔤_N`, because `𝔦` is an ideal. By (3) it contains the coefficient functions of `Φ_1,…,Φ_N`, and since `𝔰⊂𝔦` it *does not contain any solution `≠0` of the sector `(n+1,+)`.*

(5) Let `u_i=vΦ_{j+i}`, `i=0,1,2`; so `u_0` is an odd homogeneous solution with a non-zero component in the sector `(n,ε)`. The equations of order `j+1` and `j+2` for `vΦ` have the form

`𝖫'u_1 + 2𝖰(Φ_1,u_0) = 0 ,      𝖫u_2 + 𝖡₂(Φ_2;u_0) + 𝖡₂(u_1;Φ_1) = 0 .`

Here `𝖫',𝖫` are the homogeneous linear operators for even and odd fields, `𝖰` is bilinear, and `𝖡₂(e;o)` is bilinear in an even and an odd field; the even equations are quadratic and (9.17) is linear in the odd fields, and all other terms are of higher order in `α`. Let `𝗀` be as in consequence (b) of Lemma G1. `𝗀u_0=0`, `𝗀Φ_1=0`, `𝗀Φ_2=Φ_2*`. So `𝗀u_1` is a homogeneous even solution, and `𝖫(𝗀u_2)+𝖡₂(Φ_2*;u_0)+𝖡₂(𝗀u_1;Φ_1)=0`.
Now let `Y₁,Y₂` be a basis of the solutions of the sector `(n,ε)`, and write the component of `u_0` in this sector as `Σ_au(Y_a)(η_aV_n^++η̃_aV_n^-)`, say with `(η₁,η̃₁)≠0`. For every solution `Y` of this sector there is an element `ϑ` of the enveloping algebra of `𝔰_𝔠`, *without constant term*, that acts on the sector by `Y₁↦Y`, `Y₂↦0` (the products of elements of `sl₂⊂gl₂` span `gl₂`). `ϑ` annihilates the sectors that do not belong to `𝔠`, the rational solutions, `Φ_2*`, `Φ_1` and `𝗀u_1`. So `y_Y:=ϑ𝗀u_2` satisfies `𝖫y_Y+𝖡₂(Φ_2*;ϑu_0)=0`, and

`ϑu_0 = u(Y)(η₁V_n^++η̃₁V_n^-) + (components in sectors of 𝔠 with a level <n)`

by the choice of `(n,ε)`. The even modes in `Φ_2*` change the level by at most one. So only the first term contributes to the part of level `n+1` of `𝖡₂(Φ_2*;ϑu_0)`.

(6) Hence the part `z_Y` of level `n+1` of `y_Y` is a solution of (9.23), (9.24) with the odd mode `u(Y)(η₁V_n^++η̃₁V_n^-)` and the even mode `Φ_2*`. Its coefficients and `Y` are in `𝖪`, because the coefficients of `u_2` and `u_0` are and `𝖪` is stable under `𝔤_N`. For a solution `Z` of the sector `(n+1,+)` let `𝖦^±(Y,Z)` be the function `𝖦` in (9.25), formed with the amplitudes of `z_Y` with respect to `V_{n+1}^±` and with `(w*,b*)=u(Z)`. By (9.25)

`𝖦^±(Y,Z) = A_Y^±Z + B_Y^±Z'   with A_Y^±,B_Y^±∈𝖪 ,       𝖦^±(Y,Z)' = 𝖡^±(Y,Z)   for all Z .`

*`A_Y^±,B_Y^±` are the only elements of `𝖪` with this property.* For if `A,B∈𝖪` and `(AZ+BZ')'=0` for all `Z`, let `Z₁,Z₂` be a basis and `AZ_i+BZ_i'=k_i∈ℂ`. Then `B(Z₁Z₂'−Z₁'Z₂)=k₂Z₁−k₁Z₂`. As `Z₁Z₂'−Z₁'Z₂` is a multiple of `x/Δ`, the right-hand side is a solution of the sector `(n+1,+)` that lies in `𝖪`. By (4) it is zero; so `k₁=k₂=0`, `B=0` and `A=0`. It follows that `A_Y^±,B_Y^±` depend linearly on `Y`, and that `v'(A_Y^±)=A_{v'Y}^±`, `v'(B_Y^±)=B_{v'Y}^±` for all `v'∈𝔤_N` (apply `v'` to the equations `𝖦^±(Y,Z)'=𝖡^±(Y,Z)` and subtract those for `(Y,v'Z)`). If we write `A_Y^±=A₀^±Y+A₁^±Y'` for `Y=Y₁,Y₂`, hence for all `Y`, then `v'A₀^±=v'A₁^±=0` for all `v'∈𝔤_N`; so `A₀^±,A₁^±` are algebraic over `ℂ(x)`, and likewise the coefficients of `B_Y^±`. For every `τ` in the Galois group `𝖦_N` the conjugates of these coefficients have the same property (apply `τ` to the equations for `τ^{−1}Y`, `τ^{−1}Z`), and so have their averages, because the equations are affine linear. The averages are rational. This contradicts Lemma G2. ∎

So there are infinitely many active sectors `(k_1,ε_1),(k_2,ε_2),…` with `k_1<k_2<…`: there are `v_m∈𝔤` and odd `j_m` such that `v_mΦ_l=0` for `l<j_m` and `U_m:=v_mΦ_{j_m}` has a non-zero component in the sector `(k_m,ε_m)`.

**Step 6: proof of (A) in part (i).** Let `f_i` be one of the functions `𝔞_i`, `𝔴_i`, considered as a function of `X=X_i`. On the axis `X_i=x+O(α²)`, and `X_i/x→1` for `x→∞`. Let `|α|≤α₁<α₀`; we choose `x₀` so large that for all these `α` the function `f_i` is analytic in `(X,α)` for `X` near `x₀`. (`α₁` is arbitrary.) Let `f_i=Σ_nαⁿ𝔣_{i,n}(X)`. The coefficients `𝔣_{i,n}` are polynomials over `ℂ(X)` in the coefficient functions of `Φ_1,…,Φ_n` and their derivatives. So (denoting the variable `x` by `X`) they lie in `𝖥=∪𝖥_N`, and `𝔤` acts on `f_i` coefficient by coefficient. Let `v∈𝔤` and `vΦ_l=0` for `l<j`, `j` odd. Then `vX_i=O(α^{j+1})`, since `X_i` is even in `α`, `f_i=O(α)`, and `(vf_i)∘X_i=v(f_i∘X_i)−(f_i'∘X_i)·vX_i`. So `vf_i=α^j·`(value of the corresponding component of `vΦ_j` on the axis)`+O(α^{j+2})`. We apply this to `v_m` and `U_m`. The odd homogeneous solution `U_m` is the sum of a rational solution and of components `Σ_au(Y_a)(η_aV_n^++η̃_aV_n^-)` in finitely many sectors `(n,ε)`, with a basis `Y₁,Y₂` of `M_{n,ε}` for each of them. By Step 0 the value of such a component on the axis `i` is `Σ_au(Y_a)(η_a±η̃_a)V_n^+(∂_{φ_i})`, with the upper sign for `i=1` and the lower one for `i=2`, and `V_n^+(∂_{φ_i})≠0`. For `𝔞_i` the component of `u(Y)` in question is `𝗎(Y)=√3·2qY`, for `𝔴_i` it is `𝗎(Y)=−(Δ/x²)(12q²/(σ+2s))(xY)'`; both maps are injective on `M_{n,ε}`, because they commute with `𝔤` and do not vanish. So for every `m` the value on the axis `i` of the component of `U_m` in the sector `(k_m,ε_m)` is not zero for at least one `i`. We choose `i∈{1,2}` such that this is the case for infinitely many `m`; if `j₂=0`, then `i=1`, because `𝔞_2` and `𝔴_2` vanish identically by the symmetry `φ_2→−φ_2`.

*The sum of `ℂ(X)` and of the spaces `𝗎(M_{n,ε})⊂𝖥` for all sectors is direct.* For the families `(Y_{n,ε})∈⊕M_{n,ε}` with `Σ𝗎(Y_{n,ε})∈ℂ(X)` form a `𝔤`-module. If it were not zero, it would contain an irreducible submodule. This consists of families `(φ_{n,ε}(y))`, `y∈ℂ²`, where the `φ_{n,ε}` are isomorphisms for some sectors, which belong to one class, and zero for all others. The map `y↦Σ𝗎(φ_{n,ε}(y))` from this non-trivial irreducible module to `ℂ(X)` commutes with `𝔤`, so it is zero. By Lemma G1(c) the levels of the sectors in one class are different. Let `n*` be the highest one that occurs. For a suitable `y` one has `φ_{n*,ε}(y)=Y_gr`, and then `𝗎(Y_gr)` grows like `X^{n*}` for `X→∞`, while all other terms are `O(X^{n*−1})`. This is a contradiction.

So the leading coefficients of these `v_mf_i` span a space of infinite dimension over `ℂ`: they lie in the direct sum just described, and for infinitely many different sectors `(k_m,ε_m)` the component of one of them in `𝗎(M_{k_m,ε_m})` is not zero. Hence there are infinitely many `v_mf_i` with linearly independent leading coefficients. These `v_mf_i` are linearly independent over the field `ℂ((α))`.

Suppose now that for uncountably many `α` the function `f_i` satisfies an algebraic differential equation over `ℂ(X)`. Then for fixed `r,d` this is true for uncountably many `α` with an equation of order `≤r` and degree `≤d` in all variables. This means that the monomials of degree `≤d` in `X,f_i,f_i',…,f_i^{(r)}` are linearly dependent functions of `X`, i.e. that the maximal minors of the matrix of their Taylor coefficients at `X=x₀` vanish. The minors are analytic functions of `α∈[−α₁,α₁]`. So they vanish identically, and there is a non-trivial linear relation between the monomials over the field of fractions of the ring of convergent power series in `α`. Hence there is a polynomial `P≠0` in `r+2` variables over `ℂ((α))` with

`P(X,f_i,f_i',…,f_i^{(r)}) = 0   in 𝖥((α)) .`

We may assume that `r` is minimal and that `P` has minimal degree in the last variable; then `∂P/∂f^{(r)}(X,f_i,…)≠0`. Apply `v∈𝔤`:

`Σ_{l=0}^{r} (∂P/∂f^{(l)})(X,f_i,…,f_i^{(r)})·(vf_i)^{(l)} = 0 .`

This is one and the same homogeneous linear differential equation of order `r` for all `vf_i`. The constants of `𝖥((α))` are `ℂ((α))`, so at most `r` of the `vf_i` are linearly independent over `ℂ((α))`. This is a contradiction. So for the chosen `i` the function `f_i` is hypertranscendental for all but countably many `α`. The choice of `i` does not depend on whether `f_i` is `𝔞_i` or `𝔴_i`. ∎

**Step 7: proof of (B) and of parts (ii), (iii).** *(A) for one `i` implies (B).* Suppose that in some coordinates `y` on an open subset of the exterior region all `g_ab(y)` are differentially algebraic. By Lemma W they lie in a field `K` of finite transcendence degree over `ℂ` that is closed under `∂₁,…,∂₅`.
For a Killing field `ξ` the second derivatives `∇∇ξ` are linear in `ξ`, with the curvature tensor as coefficient. So the 15 independent components of `ξ` and `∇ξ` satisfy linear equations `∂_a(ξ,∇ξ)=Γ_a(ξ,∇ξ)`, whose coefficients are rational functions of `g_ab,∂_cg_ab,∂_c∂_dg_ab` and therefore lie in `K`. If we adjoin to `K` the components of `ξ` and `∇ξ` for `ξ=∂_t,∂_{φ_1},∂_{φ_2}`, we obtain a field that is again closed under all `∂_a` and has finite transcendence degree. We denote it again by `K`. It contains the functions `X=g(∂_{φ_i},∂_{φ_i})`, `Z=g(∂_{φ_k},∂_{φ_k})`, `F=g(∂_t,∂_{φ_i})`.
These are functions on the two-dimensional orbit space with coordinates `(x,z)`. As `Z` vanishes on the axis `∂_{φ_k}=0` exactly to first order in `z` (or `1−z`), and `X_i` is not constant on the axis, `dX∧dZ≠0` in a dense open set and at almost all points of the axis. Let `D` be the derivative with respect to `X` at fixed `Z`. There are `η_1,…,η_5∈K` with `Ση_a∂_aX=1`, `Ση_a∂_aZ=0`; so `DF=Ση_a∂_aF`, and all functions `F,DF,D²F,…` lie in `K`. Therefore they satisfy a relation `P(F,DF,…,D^rF)=0` with a polynomial `P≠0` with constant coefficients. By analyticity it holds on the whole orbit space, and also on the axis, where `Z=0` and `D` is the derivative with respect to `X_i` along the axis. So `𝔴_i(X_i)` would satisfy an algebraic differential equation, in contradiction to (A).

*Part (ii).* Let `f_i∈{𝔞_i,𝔴_i}`, and let `𝖤_{i,r,d}⊂𝒰` be the set of all parameters `p` for which `X_i` is constant on the axis or `f_i` satisfies a non-trivial algebraic differential equation of order `≤r` and degree `≤d` in all variables. By §7.7 the fields are, locally in `𝒰` and up to isometries, which do not matter here, jointly analytic in `p` and in the point of the exterior region. With a coordinate `o` on the axis and `D=(dX_i/do)^{−1}d/do` the monomials of degree `≤d` in `X_i,f_i,Df_i,…,D^rf_i`, multiplied by a sufficiently high power of `dX_i/do`, are analytic functions of `(o,p)`. As in Step 6, `p∈𝖤_{i,r,d}` means that certain minors of the matrix of their Taylor coefficients vanish. So `𝖤_{i,r,d}` is an analytic subset of `𝒰`: locally the common zero set of infinitely many analytic functions is the one of finitely many of them, and the condition does not depend on the point of the axis at which the Taylor coefficients are taken. (The gauge of `𝒜` is fixed by `𝒜(∂_{φ_i})=0` where `∂_{φ_i}=0`.) Since `𝒰` is connected, it is either a proper subset with empty interior or equal to `𝒰`. By part (i), applied to a single spin in the plane `i`, it is not equal to `𝒰`. For `p` outside the union of all `𝖤_{i,r,d}`, `i=1,2`, (A) holds for `i=1` and `i=2`, and then (B). For `𝒰^s` the proof is the same with `i=1`.

*Part (iii).* (1) *There are `r,d` such that for all `c` every `F_ab(·;c)` satisfies with respect to every variable `y_a` an algebraic differential equation of order `≤r` and of degree `≤d` in all variables.* For given `r,d` the points `(y*,c)` near which this is true for `F_ab(·;c)` are the common zeros of certain analytic functions of `(y*,c)`: the maximal minors of the matrix of the Taylor coefficients, with respect to `y` at `y*`, of the monomials of degree `≤d` in `y,F_ab,∂_aF_ab,…,∂_a^rF_ab`. The domain is the union of these countably many sets of zeros. So one of them has positive measure, and it is the whole domain.
(2) *If in some coordinates on an open subset of the exterior region every `g_ab` satisfies with respect to every `y_a` an equation of order `≤r` and degree `≤d`, then `𝔴_i(X_i)` satisfies an algebraic differential equation whose order and degree do not exceed certain numbers `n,d'` that depend only on `r` and `d`.* For `f=g_ab` and every `a` choose among the equations of order `≤r` and degree `≤d` for `f` with respect to `y_a` those of minimal order `r_a`, and among them one, `P_a=0`, of minimal degree in `∂_a^{r_a}f`. Then `∂P_a/∂(∂_a^{r_a}f)` does not vanish along `f`. As in the proof of Lemma W(a) it follows that the first derivatives of the finitely many functions `y_a` and `∂^βg_ab`, `β_a≤r_a` for all `a`, are rational functions of these functions, whose degrees are bounded in terms of `r,d`. By the argument for the Killing fields given above this remains true if the components of `ξ,∇ξ`, `ξ=∂_t,∂_{φ_1},∂_{φ_2}`, are added. Let `𝗎=(𝗎_1,…,𝗎_n)` be all these functions; so `n≤5+15(r+1)⁵+45`. (If there are fewer of them, add constants.) `X,Z,F` are polynomials in `𝗎`, and the coefficients `η_a` of `D` are rational functions of `𝗎`. Hence `D^lF=R_l(𝗎)`, `l=0,…,n`, with rational functions `R_l` of `n` variables whose degrees are bounded in terms of `r,d`. For large `d'` the number of monomials of degree `≤d'` in `R_0,…,R_n`, which grows like `d'^{n+1}`, is larger than the dimension of the space of rational functions that contains them (common denominator, numerators of degree `≤const·d'` in `n` variables), which grows like `d'^n`. So for a `d'` that depends only on `r,d` there is a polynomial `P≠0` of degree `≤d'` with `P(R_0,…,R_n)=0`, hence `P(F,DF,…,DⁿF)=0`. As in the proof of (B) it follows that `P(f,f',…,f^{(n)})=0` for `f=𝔴_i(X_i)`.
(3) By (1) and (2) every `p∈𝒰` for which the formula represents the metric for some `c` lies in the set `𝖤_{1,n,d'}` of the proof of (ii), formed with `f_1=𝔴_1`; this is a proper analytic subset of `𝒰`. For the black holes in (i), and `i` as in (A), `α` is a common zero of the minors in Step 6 that belong to `n,d'`. They are analytic functions of `α∈[−α₁,α₁]`, and it was shown there that they do not all vanish identically. So they have finitely many common zeros. ∎

**Remarks.** 1. *Exceptional parameters.* Except for (iii), where the formula is fixed first, the theorem says nothing about individual parameters. The exceptional set in (ii) contains the hypersurfaces `Q=0` and `J₁=±J₂`, where the metric functions are algebraic or at least differentially algebraic, and, for the statement (A) with `i=1,2`, the hypersurface `J_i=0`, where `𝔞_i=𝔴_i=0`; other elements are not known. In (i) and (iii) there are no exceptional values of the charge. The same argument as in Step 7 shows: *every connected real-analytic submanifold of `𝒰` that contains one black hole for which (A) is true for some `i` has this property outside a countable union of proper analytic subsets;* so do, for instance, the families with a fixed ratio `J₁/J₂≠±1` and a fixed value of `|Q|/M≠0`, as far as they are connected with RNT in `𝒰`, and for every fixed pair `(M,Q)`, `Q≠0`, the family with variable `(J₁,J₂)` in the connected component of `{(J₁,J₂) : (M,Q,J₁,J₂)∈𝒰}` that contains `J=0`. So for *every* mass and every charge `Q≠0` in the non-extremal range of RNT, (A) for `i=1,2` and (B) hold for almost all `(J₁,J₂)` in this component.
2. *Other families.* The proof of (i) uses only the analyticity in `α` and the Taylor coefficients at `α=0`. By the proof of Corollary P these are, up to gauge, the same for every admissible family in the sense of §7.2 that is analytic in `J`. So (i) holds for all such families: with fixed `M,Q`, the symmetries `∂_t,∂_{φ_1},∂_{φ_2}`, and analytic dependence on `J` one cannot obtain a formula by choosing another family that tends to RNT. (For families with the two parameters `J₁,J₂` the rotational symmetries need not be assumed, see the remark in §7.2.) The number of independent parameters does not matter: not even for a family with the single parameter `α` can a formula be given. (By Proposition Q in §7.5 the assumption of analyticity can be dropped: black holes that tend to RNT for `α→0`, in the sense explained there, are for small `α` those of Theorem 2(ii).)
3. *Where the argument stops when it must.* If `j_R=0` (`J₁=J₂`), then `Φ_n` contains only `V_+` and U(2)-invariant even harmonics, the coupling of `V_1^+` to level 2 vanishes (`j_Lj_R=j_R²=0` in Lemma G2), and only the sector `(1,+)` is active; this agrees with Theorem 6(iv) [not included]. For `Q=0` (Myers–Perry) and for minimal supergravity [CCLP] the metric is rational in suitable coordinates, so there are no logarithms in `Φ_2`, and the coupling of the levels disappears.
4. *Which functions remain.* By Theorem 7 a formula for these black holes must contain functions that are not differentially algebraic. A formula with an infinite series or product is not excluded, nor is one with integrals `∫K(s,y)ds` with the coordinates as parameters whose integrand is not holonomic (Lemma W(c)), or with functions like `Γ` whose arguments depend on the coordinates. For `J₁=J₂` functions of the last kind are excluded, too (steps of type (F) in Theorem 6 [not included]). For the functions `𝔞_i,𝔴_i` of an individual black hole with `J₁²≠J₂²` a statement like that must refer to a list of functions that is fixed in advance, since they are themselves of type (F). Theorem 9 in §9.15 [not included] is such a statement: for every countable list of analytic functions of at most three variables it excludes, for almost all parameters, formulas with the functions of this list. For formulas that are valid for the *family* all functions of at most three variables are excluded in §9.14 [not included]. For the metric Theorem 10 in §9.16 [not included] says more: arbitrary functions of one variable are of no help for almost all individual black holes, and arbitrary functions of four variables are of no help for the family; and by Theorem 12 in §9.18 [not included] integrals over a coordinate do not change this.
5. *Methods of construction.* The theorem also shows that two of the usual ways of finding exact solutions cannot succeed here. No black hole with the property (B), hence for almost all parameters no black hole of the family, can be obtained in one of the following ways, whatever coordinates are used:
 (a) from an ansatz in which the components of the metric are differentially algebraic expressions in the coordinates and in finitely many functions of one variable each (and their derivatives), if the field equations, after a suitable choice of the coordinates, reduce to algebraic ordinary differential equations that determine these functions up to finitely many constants, as for metrics with separated variables. For then each of the functions satisfies an algebraic differential equation, and by Lemma W(b) (composition) the components would be differentially algebraic. (By Theorem 10(i) [not included] the assumption on the field equations can be omitted for almost all parameters, see Remark 2 in §9.16 [not included].)
 (b) from a seed solution with differentially algebraic components by finitely many steps of a solution-generating technique, where each step consists of algebraic operations (for instance the finite-dimensional hidden symmetry group of a theory reduced to three dimensions), line integrals of closed 1-forms (dualisation to scalar potentials – with three commuting Killing fields all potentials are of this kind –, conformal factors), and the integration of linear systems `∂_aΨ=A_a(y)Ψ` for all coordinates `y_a`, whose coefficients have been constructed before. The linear systems of integrable field equations are of this form for each constant value of the spectral parameter, and also if the spectral parameter is an algebraic function of functions constructed before, for example of Weyl coordinates, and of a constant (derivatives with respect to the spectral parameter satisfy the differentiated systems, which are of the same form); soliton (Bäcklund, Darboux) transformations use finitely many of these values. By the last statement in Lemma W(b) all functions that are obtained are differentially algebraic.
 So even if the reduced field equations were integrable, or could be made so by a clever choice of variables, the constructions (a) and (b) would not lead to these black holes. Not covered are other constructions: infinitely many steps; ansätze that reduce the field equations to linear partial differential equations; integrals over the spectral parameter and the solution of integral equations or Riemann–Hilbert problems, even with elementary data; and constructions into which a function enters that is not differentially algebraic. (For all parameters outside a set of measure zero that depends on the list, Theorem 9 [not included] extends the statement to seeds and expressions that contain functions of a prescribed countable list of analytic functions of at most three variables, Theorem 8 [not included] to constructions of the whole family that start from arbitrary functions of at most three variables: the operations in (b) are among those admitted there.)

*[Omitted from this document: §§9.14, 9.15 (Theorems 8, 9).]*

### 9.16 The metric cannot be reduced to functions of fewer variables: Theorem 10 [not included]

*[Omitted from this document: the introduction to §9.16, Theorem 10 and the idea of its proof; only the paragraph that states the field equations (9.40) in Weyl coordinates is reproduced, because §§9.21–9.23 use it.]*

**The field equations in Weyl coordinates.** Let `ξ_0=∂_t`, `ξ_i=∂_{φ_i}`, and `G=(G_jk)`, `G_jk=g(ξ_j,ξ_k)`, `𝒜_j=𝒜(ξ_j)`, `j,k=0,1,2`. These are functions on the two-dimensional space `𝖮` of the orbits in the exterior region (without the axes; coordinates `x,z`). For the black holes of `𝒰` the metric is `g=G_jkdx^jdx^k+g_𝖮`, `x^j=(t,φ₁,φ₂)`, with a Riemannian metric `g_𝖮` on `𝖮`, and `𝒜=𝒜_jdx^j` (§§7.5, 7.7). In this section `⋆` is the Hodge operator of `g_𝖮`. Put `ϱ=√(−det G)>0`. In conformal coordinates of `𝖮` (summation over the two of them is indicated by the index `a`) the Maxwell equations and the components of the Einstein equations along the Killing fields are

```
ϱ⁻¹∂_a(ϱ∂_aG) − ∂_aG G⁻¹∂_aG = −4 ∂_a𝒜 ∂_a𝒜ᵀ + (4/3)(∂_a𝒜ᵀ G⁻¹ ∂_a𝒜) G ,       ∂_a( ϱ G⁻¹∂_a𝒜 ) = 0 ,        (9.40)
```

where `𝒜` stands for the column `(𝒜_j)` (script 33 A). The trace of `G⁻¹·`(first equation) says that `ϱ` is a harmonic function. It is not constant. Let `𝗓` be the harmonic function with `d𝗓=−⋆dϱ` that vanishes in the middle of the horizon segment, that is, with opposite values at the two points in which the horizon meets the axes. Where `dϱ≠0`, `ϱ` and `𝗓` are conformal coordinates of `𝖮`, and with `𝗐=𝗓+iϱ`, `𝗏=𝗓−iϱ`, `∂_ϱ²+∂_𝗓²=4∂_𝗐∂_𝗏`, (9.40) takes the form

*[Omitted from this document: the rest of §9.16 (from (9.41) on), §9.17 (Theorem 11) and §9.18 (Theorem 12).]*

### 9.19 Equal angular momenta: the algebraic solutions, for all values of the parameters. Theorem 13

The statements of Theorems 6–12 [partly not included] about individual black holes hold for almost all parameters, so individual black holes might be exceptions, and for `J₁=±J₂` only slow rotation is considered. For the simplest kind of closed form there is an elementary argument without exceptions and without a restriction on `M,Q,J`. It uses only the reduced field equations of §1, neither the expansion in `J` nor the existence theorem.

RNT, the Myers–Perry black holes with `J₁=±J₂` and the solution [CCLP] of minimal supergravity with equal rotation parameters are of the same simple form: all metric components in (1.1) are rational functions of the areal coordinate `x=4A`.

**Theorem 13.** Consider solutions (1.1) of the field equations of pure Einstein–Maxwell theory with `J₁=±J₂`, `Q≠0`, `J≠0`, i.e. `q≠0` and `J≠0` in (1.2), for which `A` is not constant.
(i) No other restriction on the constants is made; neither a horizon nor regularity nor asymptotic flatness is assumed. *If `A,B,F,G` are algebraic functions of some radial coordinate, then `B` and `b` are constant.* For real fields with `A>0` and `B>0` these solutions are, with a suitable coordinate `ρ` and a suitable unit of time,

`A=ρ² ,   F=1/G=1−2μ/ρ+A₀/ρ²`   with a constant `μ` and

* (I) `B=|q|/4`, `b=−J/(2q)`, `A₀=|q|/4+J²/q²`, or
* (II) `b=±q/(8√B)`, `J=∓(B^{3/2}+3q²/(16√B))`, `A₀=B/2+3q²/(32B)`.

*In particular the functions `A,B,F,G` of an asymptotically flat solution with `J₁=±J₂≠0`, `Q≠0` are not all algebraic functions of any radial coordinate, for any values of `M,Q,J`.*
(ii) *If the solution is asymptotically flat and non-extremal, like every asymptotically flat black hole of the form (1.1) with a non-degenerate horizon, then `B` is not an algebraic function of `A`.* So for every non-extremal asymptotically flat black hole (1.1) with `Q≠0`, `J≠0`, whatever the values of `M,Q,J` are, already the relation between the squared radii of the base and of the fibres of the squashed three-spheres, a geometric invariant of the solution, is transcendental.

The solutions (I), (II) are four-dimensional Reissner–Nordström metrics (black holes for `μ≥√A₀`) with a fibre of constant size; they are not asymptotically flat, since `B` would have to grow like `A`. "Algebraic functions of some radial coordinate" includes rational functions of `x`, of `√x` or of a Weyl coordinate, rational functions of `e^ρ` or of trigonometric functions of `ρ`, and elliptic functions of `ρ` with common periods (they are algebraic functions of `e^ρ`, `e^{iρ}` or `℘(ρ)`). In other words: for an asymptotically flat solution with `qJ≠0` the functions `x,B,F,V` are not pairwise algebraically dependent.

(In (ii) "asymptotically flat" means `4B/x→1`, `16V/x⁴→1` and `b,Dh,Db→0` for `x→∞`. The constant in `b` is not a gauge freedom, because `dσ₃≠0`; `b→0` says that the component `F_{θφ}=−√3 b sinθ` of the field strength falls off, and then `J` is the angular momentum at infinity. `A` and `B` are real-analytic functions of a radial coordinate in the whole exterior region, so an algebraic relation between them on some interval holds up to infinity, where `x=4A` is a coordinate; `A` need not be monotone elsewhere. By (H) below, `f=√(FAB)` satisfies `d²f/dR²=f` with `dR=√(G/A)dx`, so `f=c₊e^R+c₋e^{−R}`; "non-extremal" means `c₊c₋≠0`. At a non-degenerate horizon `F=0` at a finite value of `R`, so `c₊c₋<0`.)

*Proof of (i).* We use `x=4A` as a local coordinate and write `'=d/dx`, `D=x d/dx`, `G=g_xx`; so `V=A²B/G` and `P²=FV`. By assumption `B,F,V` are algebraic over `ℂ(x)`: if `ρ` is the given coordinate, `x` is a non-constant algebraic function of `ρ`, hence `ρ` is algebraic over `ℂ(x)`, and `g_xx=g_ρρ(dρ/dx)²`. The field `𝖪=ℂ(x,B,F,V)` is a finite extension of `ℂ(x)` and closed under `D`; it is the field of the meromorphic functions on a compact connected Riemann surface `ℛ`.

Let `η=Dh=DB/B−1`, `a=D ln P`, `m=D ln F`, `k=D ln V`, `y=(Db)²/B`, so `2a=m+k` and `η,a,m,k∈𝖪`. We use the equations (P), (h), (b) of §1, the constraint `P²K+Fw=0`, called (C), and the equation (H) which says that the Weyl radius, `√(FAB)·sinθ` up to a constant factor, is harmonic on the two-dimensional orbit space with the metric `G dx²+A dθ²` (§9.16):

```
(P)  x²S_P/(3V) = 1 − a + 4y ,                      (h)  x²S_h/V = Dη + (a−1)η + 12y ,
(C)  −x²w/V = ½m(η+3) + η + 3/2 − 6y ,              (b)  x²R_b/V = D²b + (a−2−η)Db ,
(H)  x³B/(2V) = D(m+η) + (a−1)(m+η+2) .                                                                     (9.56)
```

((H) is `(√(A/G)·d/dx)²√(FAB)=√(FAB)`, with `√(A/G)=P/√(FAB)` and `D ln √(FAB)=½(m+η+2)`. It also follows from the other equations and their first derivatives.) As `S_P=2w+S_h`, the first three give

`12y = 3(1−a) − Dη − (a−1)η + m(η+3) + 2η + 3 .`                                                         (9.57)

With `j=J+(3/2)qb` the functions on the left of (9.56) are

`S_P=3B²−(3/2)xB+24Bb²+(3/16)q² ,   S_h=2B²−½xB+12Bb²−j²/B ,   w=½B²−½xB+6Bb²+j²/(2B)+(3/32)q² ,   R_b=(q/8)j+B²b .`

(Script 36 A.)

(1) *`b` belongs to `𝖪`, and `b` is not identically zero.* By (9.57) `y∈𝖪`. By (P) `S_P∈𝖪`, so `b²∈𝖪`; by (h) `S_h∈𝖪`, so `j²=J²+3qJb+(9/4)q²b²∈𝖪`. As `qJ≠0`, `b∈𝖪`. If `b=0`, (b) would read `qJ/8=0`.

(2) *`b` has no pole at points of `ℛ` with `x=x₀≠0,∞`.* At such a point all functions are Laurent series in some root of `t=x−x₀`. Let `b~ct^p`, `B~βt^n`, `P~t^l`, `F~t^{m₀}` up to constant factors in the last two cases, with rational exponents, and suppose that `p<0`. The functions `ta,tη,tm,t²Dη` are finite at the point; so by (9.57) `t²b'²/B` is finite. As `b'²~p²b²/t²`, the function `b²/B` has a finite value `r`. So `n≤2p<0`, and `n=2p` if and only if `r≠0`. We multiply (9.56) by `t²/x²` and go to the limit. The left-hand side of (b), divided by `b`, becomes `X=lim t²B²/V`; so `X` is finite. In (H) the left-hand side tends to 0, because `B→∞`. The result is

`X=p(p−1+l−n) ,  X(1+8r)=4p²r ,  2X(1+6r)=n(l−1)+12p²r ,  −½X(1+12r)=½m₀n−6p²r ,  (l−1)(m₀+n)=0 .`

If `r=0`, then `X=0`, `n(l−1)=0`, so `l=1`, and the first equation gives `n=p`, a contradiction. So `r≠0`, `n=2p`, and `X≠0` by the second equation; therefore `V` has the order `2+2n=2+4p`, which is equal to `2l−m₀`. If `l=1`, then `X=−p²`, `r=−1/12`, `m₀=−4p`, and the fourth equation reads `0=−4p²+½p²`, a contradiction. If `l≠1`, then `m₀=−2p`, `l=1+p`, and the first equation gives `X=0`, a contradiction.

(3) *`b` has no pole at points of `ℛ` with `x=0` or `x=∞`.* Here all functions are Laurent series in some root of `x` or of `1/x`. Let `b~cx^λ`, `B~βx^ν`, and denote the values of `a,m,k` at the point by the same letters; `η` has the value `ν−1`, and `Dη,Dm` vanish at the point. Suppose that `b` has a pole. By (9.57) `y` is finite, and `y~λ²b²/B`; so `b²/B` has a finite value `r`, and `B` has a pole, too: `λ` and `ν` are negative if `x=0` and positive if `x=∞`, `|ν|≥2|λ|`, and `ν=2λ` if and only if `r≠0`. Let `u=a−1`. By (b), divided by `b`, and by (H) the limits `X` of `x²B²/V` and `Z` of `x³B/V` are finite, and (9.56) becomes

```
X = λ(λ+u−ν) ,                                      ½Z = u(m+ν+1) ,
X(1+8r) − ½Z = −u + 4λ²r ,                          2X(1+6r) − ½Z = u(ν−1) + 12λ²r ,
½Z − ½X(1+12r) = ½m(ν+2) + ν + ½ − 6λ²r .                                                                  (9.58)
```

Moreover `m+k=2+2u`; `k=2+2ν` if `X≠0`; `k=3+ν` if `Z≠0`.
* *`Z=0`, `u=0`.* If `r=0`, then `X=0` and `ν=λ`, a contradiction. If `r≠0`, then `ν=2λ`, `X=−λ²`, so `r=−1/12`, `k=2+4λ`, `m=−4λ`, and the last equation is `7λ²+4λ−1=0`, which has no rational solution.
* *`Z=0`, `u≠0`.* Then `m=−ν−1`, `k=2u+3+ν`, and the last equation is `X(1+12r)=ν²+ν+1+12λ²r`. If `r=0`, then `X=−u` and `2X=u(ν−1)`, so `ν=−1`, `X=1`, `u=−1`, `λ²=1`, in contradiction to `|ν|≥2|λ|`. If `r≠0`, then `ν=2λ` and `X=λ(u−λ)`. For `X≠0` it follows that `k=2+4λ`, `u=λ−½`, `X=−½λ`, and the difference of the last two equations is `X=2(λ−½)²−(4λ²+2λ+1)`, i.e. `4λ²+7λ+1=0`, which has no rational solution. For `X=0` it follows that `u=λ`, `4λr=1`, `λ(2λ−1)+3λ=0`, so `λ=−1`, `ν=−2`, `k=−1`; so `x=0` at the point, and `x²B²/V~x^{−1}` is not finite, a contradiction.
* *`Z≠0`.* Then `k=3+ν`, and `x²B²/V~x^{ν−1}`; as this is finite, `x=∞` and `0<ν≤1`. We have `m=2u−1−ν`, so `½Z=2u²` and `u≠0`. If `ν<1`, then `X=0`, `u=ν−λ`, `4λ²r=u−2u²`, `12λ²r=−2u²−u(ν−1)`; hence `4u=ν+2`. For `r=0` this gives `u=½`, `ν=0`, and for `r≠0`, where `ν=2λ`, `u=λ`, it gives `λ=1`, `ν=2`; both are contradictions. If `ν=1` and `r=0`, then `X−2u²=−u` and `X=u²`, so `u=X=1`, `λ²=1`, in contradiction to `2λ≤1`. If `ν=1` and `r≠0`, then `λ=½`, `X=½(u−½)`, `4r(4u−3)=8u²−6u+1`, `12r(u−1)=4u²−2u+1`; elimination of `r` gives `u(8u²−22u+11)=0`, which has no rational solution `u≠0`.

(Script 36 B eliminates all variables in every case.)

(4) *Conclusion.* `b` is a holomorphic function on the compact connected Riemann surface `ℛ`; so it is constant, and `b≠0` by (1). By (b) `R_b=0`, so `B²=−qj/(8b)`, and `B` is constant, too. This proves the first statement. Now `η=−1`, `y=0`, and (P) and (h) give `S_P=3S_h`, hence `w=S_h`. With `j=−8B²b/q` this is the equation `(B²−q²/16)(1−64Bb²/q²)=0`, and `J=j−(3/2)qb` yields the two cases (I) and (II). By (h) and (C) `k=2a−m=5/2−x²w/V`; so `V` satisfies the linear equation `DV=(5/2)V−x²w`, where `w+½xB=2A₀B` is constant, with the solutions `V=Bx²(x+c√x+4A₀)`. As `D ln F=m=−½−x²w/V=k−3`, `F` is a constant multiple of `V/x³`. With `x=4ρ²`, which is possible because `A>0`, one obtains the form given in the theorem. (These fields satisfy all field equations; script 36 C checks this also directly in five dimensions.) For an asymptotically flat solution `4B/x→1` at infinity, so `B` is not constant. ∎

*Proof of (ii).* (5) *The solutions near infinity.* With `ξ=1/x`, `c=Db`, `V̂=16V/x⁴` the equations (9.56) are an autonomous system in the variable `ln x` for the functions `ξ,h,η,b,c,V̂`; its right-hand sides are analytic near the point `ξ=h=η=b=c=0`, `V̂=1` (there `x²S_P/V`, `x²S_h/V`, `x²w/V`, `x²R_b/V` and `y=4ξc²e^{−h}` are analytic functions of these variables), and this point is a fixed point. The eigenvalues of the linear part are `−1` (`ξ`), `1,−2` (`h,η`), `1,−1` (`b,c`) and `−1` (`V̂`). The asymptotically flat solutions form the stable manifold, on which the eigenvalues are `−1,−1,−1,−2`. The only possible resonant terms are quadratic terms in the equation that belongs to the last one; they would produce terms `x^{−2}ln x` in `h`. But for all values of three constants `b₁,β₁,v₁` there is a formal solution in powers of `1/x`,

`B=x/4+β₁/x+… ,   b=b₁/x+… ,   V=(x⁴/16)(1+v₁/x+…) ;`

in the recursion the coefficients of the order `n≥2` in `B,b,V̂` are multiplied by `4(n−1)(n+2)`, `n²−1` and `−(n−1)`. The linear part on the stable manifold is diagonalisable. In the normal form `Dz_i=−z_i` (`i≤3`), `Dz₄=−2z₄+Q(z₁,z₂,z₃)` with a quadratic form `Q` (Poincaré–Dulac) a formal power series solution with `z_i=c_i/x+…` exists only if `Q(c₁,c₂,c₃)=0`; as this holds for an open set of `(c₁,c₂,c₃)`, `Q=0`. So the flow on the stable manifold is linearised by an analytic change of variables, and all asymptotically flat solutions are convergent power series of this form.

(6) *`b,Db,V` are determined algebraically by `B` and its derivatives.* Put `v=x²/V`. By (P), (h), (C), (b) and `Dv=(2−k)v`, `D` maps polynomials in `x,B,1/B,η,1/(η+3),b,c,v` to such polynomials; in particular `D^kη=Ψ_k(x,B,η,b,c,v)` for `k=1,2,3`. Let `𝒥` be the determinant of the derivatives of `Ψ₁,Ψ₂,Ψ₃` with respect to `b,c,v`. *Along an asymptotically flat solution with `qJ≠0`, `𝒥` is not identically zero.* By (5) it is a power series in `1/x`, whose coefficients are polynomials in `b₁,β₁,v₁,q,J`:

```
𝒥 = 18432 b₁β₁(8qJ−b₁v₁) x^{−5} + 9216 b₁β₁(128b₁β₁+64b₁q²+11b₁v₁²−40qJv₁) x^{−6} + … .                         (9.59)
```

Suppose that all of them vanish. If `b₁=0`, the coefficient of `x^{−8}` is `−65536q⁴J²β₁`, so `β₁=0`; then the one of `x^{−9}` is `(534528/5)q²J⁴v₁²`, so `v₁=0`; then the one of `x^{−11}` is `(1310720/3)q⁶J⁴`, a contradiction. If `b₁≠0` and `β₁≠0`, then `v₁=8qJ/b₁` and `β₁=−q²(6J²+b₁²)/(2b₁²)`, and the coefficients of `x^{−7},x^{−8},x^{−9}` have no common zero with `qJb₁≠0`. If `b₁≠0` and `β₁=0`, the same is true for the coefficients of `x^{−7},…,x^{−10}`. (The coefficients were computed exactly, and the last two statements are established with Gröbner bases: script 36 D, which also compares `𝒥` with an independent numerical computation.)
A derivation of the field of the functions that are meromorphic for `|x|>r` including `x=∞`, with a suitable `r`, that vanishes on `𝕃=ℂ(x,B,η,Dη,D²η,D³η)` annihilates `b,c,v` too, because `𝒥≠0`; so `b,Db,V` are algebraic over `𝕃`.

(7) *Conclusion.* Suppose that `B` is an algebraic function of `x`. Then the elements of `𝕃` are algebraic functions of `x`, by (6) so are `b,Db,V`, and by (P) and (C) also `a` and `m`. Let `κ=dR/d ln x`; `κ²=x²G/A=x³B/(4V)` is algebraic, and so is the square of `T=D ln f/κ=(m+η+2)/(2κ)`. As `T=(c₊e^R−c₋e^{−R})/f`, `f²(1−T²)=4c₊c₋≠0`; so `f²=FAB` and `F` are algebraic. This contradicts (i). ∎

**Remarks.** 1. *Where the argument stops for supergravity.* With a Chern–Simons term of strength `λ_CS` (§8) [not included] one has `j=J+(3/2)qb−8λ_CS b³`, and at a pole of `b` with `b²/B→r` the leading coefficients of `S_P,S_h,w,R_b` are, with `ℓ=λ_CS²`, `3(1+8r+16ℓr²)`, `2+12r−64ℓr³`, `½+6r+24ℓr²+32ℓr³` and `1+8ℓr+16ℓr²`. For `ℓ=1` all four vanish at `r=−1/4`, so that (b) does not imply that `X` is finite. Exactly this value occurs in the solution [CCLP] with equal rotation parameters, `b=b₁/x`, `B=x/4+β₁/x−4b₁²/x²`, `qβ₁=∓4b₁²−4Jb₁`, where `x²B²/V~x^{−1}` at `x=0` (script 36 A, B). So the theorem is false for minimal supergravity, and its proof shows the place where the Chern–Simons term makes the closed form possible.
2. *What is not excluded.* Transcendental functions. For these Theorem 6 [not included] is much stronger, but it is restricted to slow rotation and admits a countable set of exceptional values of `J`. Nothing is said here about `J₁≠±J₂`. (If `A` is constant, there are further algebraic solutions with constant `A,B,b`, for example near-horizon geometries.) The assumption `qJ≠0` is used in (i) only to exclude `b=0`: by (P) `b²∈𝖪` for all `q,J`, so that the steps (2)–(4) can be applied to `𝖪(b)`. So every algebraic solution with non-constant `A` has constant `b`, and constant `B` if `b≠0`.
3. *Unequal angular momenta near equal ones.* For every `N` there is an open set `𝒰_N⊂𝒰` that contains all `(M,Q,J₁,J₂)∈𝒰` with `J₁=±J₂`, `QJ₁≠0`, such that for no parameters in `𝒰_N` all functions `G_jk=g(ξ_j,ξ_k)`, `ξ=(∂_t,∂_{φ₁},∂_{φ₂})`, satisfy non-trivial polynomial equations `P(ϱ,𝗓,G_jk)=0` of degree `≤N` in the Weyl coordinates `ϱ,𝗓`. *Proof.* Let `J₁=±J₂` and `QJ₁≠0`. If all `G_jk` were algebraic functions of `(ϱ,𝗓)`, they would be algebraic functions of `f=√(FAB)` and `cosθ`, because `ϱ` and `𝗓` are constant multiples of `f sinθ` and `(df/dR) cosθ`, and `(df/dR)²−f²` is constant. `A` and `B` are rational functions of the `G_jk` and of `cosθ`; so for a fixed general value of `θ` one sees that `A,B`, and then `F=f²/(AB)` and `G=A(dR/df)²` with `f` as radial coordinate, are algebraic functions of `f`, in contradiction to (i). So for one of the `G_jk` the monomials of degree `≤N` in `ϱ,𝗓,G_jk` are linearly independent functions. As `G_jk(ϱ,𝗓)` depends continuously on the parameters, this remains true in a neighbourhood. ∎


*[Omitted from this document: §9.20 (Theorem 14).]*

### 9.21 Slow rotation with arbitrary `J₁,J₂`, without exceptional parameters. Theorem 15 [not included]

*[Omitted from this document: the introduction to §9.21; only the definition of the coordinates X, Y is reproduced, because §§9.22, 9.23 use it.]*

*The coordinates.* Let `ϱ,𝗓` be the Weyl coordinates of §9.16, and let `±κ`, `κ>0`, be the values of `𝗓` at the two points in which the horizon meets the axes. By

`ϱ=κ√((X²−1)(1−Y²))` ,   `𝗓=κXY` ,   `X=cosh R>1` ,   `Y=cosϑ∈(−1,1)`

functions `X,Y` are defined in the exterior region (prolate spheroidal coordinates); the metric of the space of orbits is conformal to `dR²+dϑ²`, the horizon is `X=1`, the axes are `Y=±1`. (`R,ϑ` are coordinates on the whole space of orbits `𝖮`: for a suitable orientation `𝗓+iϱ` is a holomorphic function on the simply connected surface `𝖮`; it has `ϱ>0` in `𝖮`, `ϱ=0` on the horizon and on the axes, and it is asymptotic to `½r²e^{2iθ}` at infinity. So it is a proper map of `𝖮` to the upper half-plane of degree 1, hence one-to-one.) For `J₁=±J₂` the function `X` is the coordinate `X` of §9.20 [not included]. For RNT `X=(2x−s)/δ`, `δ=x_+−x_-`, and `Y=1−2z`. For Myers–Perry with two arbitrary rotation parameters and for the solution [CCLP] of minimal supergravity `X` is a linear function of `r²`, `Y=cos2θ`, and all `G_jk` are rational functions of `X,Y` (script 38 A checks `−det G`; the metric of the space of orbits is conformal to `dr²/Δ_r+dθ²`).

*[Omitted from this document: the rest of §9.21 (the field 𝔐₂, Theorem 15 and its proof).]*

### 9.22 Small charge with arbitrary `J₁,J₂`, without exceptional parameters. Theorem 16 [not included]

*[Omitted from this document: the introduction to §9.22, Theorem 16 and the idea of its proof; only the notation and part (1) of the proof are reproduced, because the proof of Theorem 17 uses them.]*

*Proof.* We use the notation of (7.12), and `Y=1−2ζ`, `Υ=1−Y²`, `h=½(a₁²−a₂²)`, `δ=x_+−x_-`,

`p=(1,−a₁ζ,−a₂(1−ζ))ᵀ` ,   `H=diag(−1,(x+a₁²)ζ,(x+a₂²)(1−ζ))` ,   `r=H^{−1}p=−(1,a₁/(x+a₁²),a₂/(x+a₂²))ᵀ` ,   `p_Y=∂_Yp=½(0,a₁,−a₂)ᵀ` .

For Myers–Perry

`G⁰=H+(m/Σ)ppᵀ` ,   `X=(2x−x_+−x_-)/δ` ,   `2Σ=m+δX+2hY` .                                                         (9.65)

For a matrix function `G(X,Y)` let `P_G[w]=∂_X((X²−1)G^{−1}∂_Xw)+∂_Y((1−Y²)G^{−1}∂_Yw)`. By (9.40) and `ϱ=κsinhR sinϑ` the Maxwell equations are `P_G[𝒜]=0`. On the Myers–Perry background

`P[w]:=P_{G⁰}[w]=∂_x(ΔG⁰^{−1}∂_xw)+∂_Y(ΥG⁰^{−1}∂_Yw)` ,     `G⁰^{−1}=H^{−1}−(mΠ/(ΔΣ))rrᵀ` .                            (9.66)

(1) *Comparison with supergravity.* The solution [CCLP] without cosmological constant, with the mass parameter `m`, the rotation parameters `b₁,b₂` and the charge parameter `q`, has

`G^S=H+(m/Σ−q²/Σ²)ppᵀ−(q/Σ)(νpᵀ+pνᵀ)` ,   `𝒜^S=(√3/2)(q/Σ)p` ,   `ν=(0,b₂ζ,b₁(1−ζ))ᵀ` ,

where `a_i` is to be replaced by `b_i` in `H,p,Σ`; `−det G^S=Δ^Sζ(1−ζ)` with `Δ^S=(x+b₁²)(x+b₂²)+q²+2b₁b₂q−mx`, and `X` is a linear function of `x`. These fields satisfy the first equation (9.40), but instead of the second one

`P_{G^S}[𝒜^S]=−√3q²(b₁b₂,b₂,b₁)ᵀ/Σ³` .                                                                         (9.67)

(Script 39 A, exact.) `M` is proportional to `m`, and `J₁,J₂` to `mb₁+qb₂`, `mb₂+qb₁`, as one reads off from `g_{tφ_i}` at infinity. For given `(m,a₁,a₂)` we put `b₁=(a₁−qa₂/m)/(1−q²/m²)`, `b₂=(a₂−qa₁/m)/(1−q²/m²)`. Then `M,J₁,J₂` do not depend on `q`, and at fixed `(X,Y)` one finds (script 39 A)

`G^S=G⁰+O(q²)` ,     `𝒜^S=(√3/2)( q p/Σ+q²(0,a₂ζ,a₁(1−ζ))ᵀ/(mΣ)+q³A₃^S+O(q⁴) )` ,

with a rational function `A₃^S` of `X,Y` whose denominator is a power of `Σ`.
Now let `G,𝒜` belong to the black hole of Theorem 2(iii) with the same `M,J₁,J₂` and the same charge, `𝒜_j→0` at infinity. *`G=G^S+O(q³)` and `𝒜=(√3/2)(q p/Σ+q³A₃+O(q⁴))` at fixed `(X,Y)`.* For, both families consist of regular black holes for small `q` and depend analytically on `q`. The difference of their terms of first order is a regular perturbation of the Myers–Perry black hole that satisfies the linearised equations, falls off, and does not change `M,J₁,J₂,Q`. By Proposition P′ it is pure gauge. So we may assume that the terms of first order agree. Then the terms of second order of the two metrics have the same source, the energy-momentum tensor of the first-order Maxwell field; their difference is again a regular solution of the linearised equations that does not change `M,J₁,J₂`, thus pure gauge, and the functions `G_jk(X,Y)` do not depend on the gauge. The second-order term of `𝒜` is a regular Maxwell test field without charge, hence zero by Proposition P′.
Let `P_G=P+q²P₂+O(q³)`; `P₂` is the same for both families. The terms of order `q³` of `P_G[𝒜]=0` and of (9.67) are `P[A₃]+P₂[p/Σ]=0` and `P[A₃^S]+P₂[p/Σ]=S`, and so (script 39 A)

`w:=A₃^S−A₃` satisfies `P[w]=S` ,     `S=(2/(mΣ³))(a₁²+a₂²,a₁,a₂)ᵀ` .

*[Omitted from this document: parts (2)–(5) of the proof of Theorem 16, the corollary in §9.22 and the remarks of §9.22.]*

### 9.23 What is explicit for small charge and arbitrary `J₁,J₂`. Theorem 17

By Theorem 16 [not included] the metric functions of weakly charged black holes are not rational in Weyl coordinates, and by Remark 3 in §9.22 [not included] the first terms that are not rational are the ones of order `Q³` in the potential and of order `Q⁴` in the metric. The gyromagnetic ratios, the potential of the horizon and its area are nevertheless elementary functions of the parameters in these orders, for all non-extremal `M,J₁,J₂`.

*Notation.* `m,a₁,a₂`: parameters of the Myers–Perry black hole with the given `M,J₁,J₂` (`m=8G_NM/(3π)`, `4G_N|J_i|/π=m|a_i|`); `x_±` are the zeros of `Δ=(x+a₁²)(x+a₂²)−mx`, `δ=x_+−x_-`, `x_+x_-=a₁²a₂²`, `x_++x_-=m−a₁²−a₂²`; `c_i=x_++a_i²`, so `c₁c₂=mx_+`. The charge parameter `q`, a constant multiple of `Q`, is defined by `𝒜_t=±√3q/(2x)+…` at infinity, `𝒜→0`, where `x` is the square of the asymptotic radius. `ξ_H=∂_t+Ω₁∂_{φ₁}+Ω₂∂_{φ₂}` is the generator of the horizon, `κ_H` the surface gravity, `Â=(area of the horizon)/(2π²)`, and `g_i` are the gyromagnetic ratios defined in §7.6.

**Theorem 17.** Let `(M,J₁,J₂)` be the parameters of a non-extremal Myers–Perry black hole. For the black holes of Theorem 2(iii) with the parameters `(M,Q,J₁,J₂)` the following holds for `Q→0`.
(i) For `J_i≠0`, `{i,k}={1,2}`,

`g_i = 3 + q² { 3/m² + 2(a₁²+a₂²−x_-)/(m²x_+) − 4/(mc_k) + (2/(c_i−c_k)²)[ (c_i−c_k)/c_k − ln(c_i/c_k) ] } + O(q⁴)` ;         (9.70)

for `a₁²=a₂²` the last term is to be replaced by its limit `1/c_k²`.
(ii) `(2/√3)|𝒜(ξ_H)|` at the horizon is `|q/m + (q³/m³)[ 1 + 2(a₁²+a₂²−x_-)/(3x_+) ]| + O(q⁵)` .
(iii) `Ω₁,Ω₂,κ_H` agree up to `O(q⁴)` with the terms of order `q⁰` and `q²` of the solution [CCLP] with the same `M,Q,J₁,J₂`; in particular `κ_H=(δ/(m√x_+))(1−κ̂q²+O(q⁴))`, `κ̂=[x_+²+16x_+x_-+7x_-²+3(x_++3x_-)(a₁²+a₂²)]/(2m²δ²)`. From the first law of black hole mechanics, which is quoted, one obtains the area, and with it the entropy:

`Â = m√x_+ − (3√x_+/(2δ))q² − (3√x_+/(4δ)) { [1+2(a₁²+a₂²−x_-)/(3x_+)]/m² + κ̂ } q⁴ + O(q⁶)` .                         (9.71)

*Special cases of (i).* For `J₁=±J₂`, `a=|a₁|`, let `ϱ₀=(x_-+a²)/(x_++a²)`; numerator and denominator are the values of the coordinate `x` of §1 at the two horizons, i.e. the zeros of `x²−mx+ma²`. For one spin, `a₂=0`, let `y=a₁²/m`. Then

`g = 3+(q²/m²)ϱ₀(2−ϱ₀)+O(q⁴)`   (`J₁=±J₂`) ,       `g₁ = 3+(q²/m²)[1+2/y+(2/y²)ln(1−y)]+O(q⁴)`   (`J₂=0`) .          (9.72)

The first correction is positive for all `ϱ₀∈(0,1)`, the second one is `−2(q²/m²)(y/3+y²/4+y³/5+…)`, negative for all `y∈(0,1)`. So the signs of `g−3` that were observed numerically in [KNP] (§7.6 (3) [not included]) hold for every non-extremal value of the angular momentum, if the charge is sufficiently small (how small depends on `M,J`). (*Known before.* The leading value `g_i=3`, for arbitrary `J₁,J₂`, is due to Aliev and Frolov [AF, §V], who obtain the field of first order in the charge from the Killing fields of the Myers–Perry metric. The formula for `J₁=±J₂` is not new: up to a factor `1/3`, which is missing in the arXiv version, it is formula (13) in [NL], found there by solving the perturbation equations with equal spins; with this factor (13) reduces for extremal black holes to (12) in [NL], as it is stated there. **[Note E1]** For two different spins, and for `J₂=0`, I found no such formula in the literature.) For slow rotation (9.70) becomes `g_i=3+(q²/m³)(−(2/3)a_i²+(8/3)a_k²)+…`, which is the leading term of (7.11) [not included] for `q→0`.

*Proof.* `P,S,p,r,Υ,Π` and `w=A₃^S−A₃` are as in §9.22; part (1) of the proof there holds for all `(a₁,a₂)`. So `w` is a solution of `P[w]=S` that is regular at the horizon and on the axes and tends to zero at infinity. In particular `w(ξ_H)` is a constant `W` for `x=x_+`, because `𝒜(ξ_H)` is constant on the horizon of every black hole of the two families (in `w(ξ_H)` the field `ξ_H` is the one of Myers–Perry; its changes are of order `q²` and equal for both families up to `O(q³)`), and `w_{φ_i}=0` where `∂_{φ_i}=0`. As both families have the same charge, and as at fixed `(X,Y)` the square of the asymptotic radius is the same for both up to `O(q³)` (see (3)), `w` has no charge. Since `S=O(x^{−3})`, and since `w` is invariant under `∂_{φ₁},∂_{φ₂}`, which excludes electric dipoles, the leading multipoles at infinity are

`w_t=O(x^{−2})` ,   `w_{φ₁}=ω₁ζ/x+O(x^{−2})` ,   `w_{φ₂}=ω₂(1−ζ)/x+O(x^{−2})` .

(1) *Green's identity.* If `P[z]=0`, then

`z·S = ∂_x( z·ΔG⁰^{−1}∂_xw − w·ΔG⁰^{−1}∂_xz ) + ∂_Y( z·ΥG⁰^{−1}∂_Yw − w·ΥG⁰^{−1}∂_Yz )` .

We use three regular solutions `z`: the field `p/Σ` of a charge, and `z=G⁰e_i`, i.e. `z_j=g(ξ_j,∂_{φ_i})`, `i=1,2`; for in vacuum every Killing field is the potential of a Maxwell field (used for the Myers–Perry metric in [AF], where a combination of these fields describes a black hole in an external magnetic field). (`P[z]=0`: script 40 A, exact; for `G⁰e_i` it is the first equation (9.40) for `𝒜=0`, multiplied by `G⁰^{−1}`.) We integrate over `x>x_+`, `−1<Y<1`. The boundary terms at `Y=±1` vanish: there `ΥG⁰^{−1}→0` except for the component `φ_iφ_i` on the axis of `∂_{φ_i}`, which stays bounded, and `z_{φ_i}=w_{φ_i}=0` there. For `x=x_+` one has `ΔG⁰^{−1}=−(mΠ/Σ)rrᵀ` and `r=−ξ_H`; so the boundary term contains only `r·w=−W`, `r·z`, and the integrals of `(mΠ/Σ)r·∂_xw`, `(mΠ/Σ)r·∂_xz` over `Y`. As `r_t=−1`, these are the values at `x_+` of the fluxes `ℱ[w],ℱ[z]`, `ℱ[f]=∫_{−1}^{1}(ΔG⁰^{−1}∂_xf)_tdY`. By the `t`-component of the equations `dℱ[z]/dx=0`, `dℱ[w]/dx=∫S_tdY`; and `ℱ[w]→0` for `x→∞`. From the behaviour at infinity, and from `p·r=−xΣ/Π`, `rᵀG⁰=(Δ/Π)pᵀ`,

`ℱ[p/Σ]=2` ,   `ℱ[G⁰e_i]=−2ma_i` ,       `r·(p/Σ)=−1/m` ,   `r·G⁰e_i=0`   for `x=x_+` .

The boundary terms at infinity vanish for `z=p/Σ`. For `z=G⁰e_i` one has `G⁰^{−1}z=e_i`, and they are `∫(Δ∂_xw_{φ_i}−Δw·G⁰^{−1}∂_xz)dY→−2ω_i`. So, with `⟨f⟩=∫_{x_+}^∞∫_{−1}^1f dYdx`,

`⟨p·S/Σ⟩ = 2W+⟨S_t⟩/m` ,       `⟨(G⁰S)_{φ_i}⟩ = −2ω_i−2ma_iW` .                                              (9.73)

(2) *The integrals.* They are elementary (script 40 A, exact): `⟨S_t⟩=2(a₁²+a₂²)/(m²x_+)`, `⟨p·S/Σ⟩=2(m−δ)/(3m³x_+)`, thus

`W=−2(a₁²+a₂²−x_-)/(3m³x_+)` ,     `⟨(G⁰S)_{φ_i}⟩=(4a_i/3){ 2/(mc_k)−(c_i−c_k)^{−2}[(c_i−c_k)/c_k−ln(c_i/c_k)] }` .         (9.74)

(3) *Conclusion.* (i) With `b_i=a_i−qa_k/m+q²a_i/m²+O(q³)` in `𝒜^S=(√3/2)(q/Σ)p` the coefficients of `−(√3/2)ζ/x`, `−(√3/2)(1−ζ)/x` in `𝒜_{φ_i}` are, for the black holes of Einstein–Maxwell theory, `qa_i+q³(a_i/m²+ω_i)+O(q⁵)`; the term of order `q²` is absent there by part (1) in §9.22. (`x` is here the square of the asymptotic radius; at fixed `(X,Y)` it is the same for both families up to terms of order `q³`, because the metrics agree through order `q²`.) At fixed `M,J_i` this gives `g_i=3+3q²(1/m²+ω_i/a_i)+O(q⁴)`, and (9.73), (9.74) yield (9.70). (ii) For [CCLP] `(2/√3)𝒜^S(ξ_H)=qx_+^S/((x_+^S+b₁²)(x_+^S+b₂²)+b₁b₂q)` at the horizon, and at fixed `M,J₁,J₂` this is `q/m+q²a₁a₂/(m²x_+)+q³/m³+O(q⁴)` (script 40 A). In Einstein–Maxwell theory the even terms are absent, and the coefficient of `q³` is `1/m³−W`, because `A₃=A₃^S−w`. (iii) By part (1) in §9.22 the metrics of the two families agree up to gauge through order `q²`, not only the functions `G_jk` but also the metric on the space of orbits, which enters in `κ_H`; and in Einstein–Maxwell theory `Ω_i,κ_H` are even functions of `q`. This is the first statement; `κ̂` is computed from [CCLP] (script 40 A). For the area we use the first law of black hole mechanics, which in our notation reads

`dm=(2κ_H/3)dÂ+(2/3)(Ω₁dĴ₁+Ω₂dĴ₂)+2φ_Hdq` ,     `Ĵ_i=ma_i` ,   `φ_H=(2/√3)𝒜(ξ_H)|_{x_+}` .

(This is quoted: [Wa] proves the first law for stationary black holes with a bifurcate horizon in every diffeomorphism-invariant theory; with the electric term it is stated for the Einstein–Maxwell theory in `D` dimensions in [GMT, (1)]. For [CCLP] script 40 A verifies it exactly, which also fixes the constants. (i) and (ii) do not depend on it.) So `∂Â/∂q=−3φ_H/κ_H` at fixed `M,J₁,J₂`, and integration gives (9.71). (Conversely, `1/κ_H=(2/3)∂Â/∂m` and `Ω_i=−κ_H∂Â/∂Ĵ_i` for `Â=Â(m,Ĵ₁,Ĵ₂,q)`; so (9.71) also determines the terms of order `q⁴` of `κ_H` and `Ω_i`, as algebraic functions of `m,a₁,a₂`.) ∎

**Corollary (global quantities).** Let `μ_i` be the magnetic moments (§7.6) of the black holes of Theorem 2(iii).
(i) `μ_i`, `i=1,2`, is on no open subset of `𝒰` an algebraic function of `M,Q,J₁,J₂`: if `P` is a polynomial and `P(M,Q,J₁,J₂,μ_i)=0` for all black holes with parameters in a non-empty open subset of `𝒰`, then `P=0`. For the black holes with a single spin, `J₂=0`, the same holds for `μ₁` and polynomials in `M,Q,J₁,μ₁`.
(ii) So there is no parametrisation of the family, or of an open part of it, by parameters that vary in an open set of `ℝⁿ` (`n` arbitrary), for which `M,Q,J₁,J₂` and `μ₁` are algebraic functions of the parameters.
(iii) Let `ξ₀=∂_t`, `ξ_i=∂_{φ_i}`. There are no parameters `s=(s₁,…,s_n)`, varying in an open set of `ℝⁿ`, for an open part of the family and no coordinates `u,v` on an open part of the space of orbits – they may depend on `s` in any way – for which all `g(ξ_j,ξ_k)` and `𝒜(ξ_j)` (`𝒜→0` at infinity) are algebraic functions of `u,v,s`.
*[Omitted from this document: part (iv) of the corollary (equal spins), which is not part of this submission.]*


For the black holes of Myers and Perry, for the Kerr–Newman black holes in four dimensions and for [CCLP] all these functions are algebraic, even rational in `r`, `cosθ` and the usual parameters. The proof of (iii) is a short proof that the family has no closed form in this sense, i.e. none that is algebraic in coordinates and parameters. (Formulas with other functions of the parameters, for example with the logarithm in (9.70), are not excluded by (iii).) It does not need Theorems 6–16 [partly not included], only Theorem 2(iii) (with its proof in §§7.5, 7.7) and formula (9.70), whose proof uses part (1) in §9.22. (It says nothing on a single black hole; for almost all of them Theorem 7 says much more.) For (iv) [not included], where (9.72) is algebraic, the proof uses the limit RNT and formula (7.11) [not included] instead of (9.70).

*Proof.* (1) *`μ_i` is a real-analytic function on `𝒰`* (with the sign for which it is the coefficient of `1/x` in `𝒜_{φ_i}`, up to a constant factor). Let `ψ` be the 1-form that belongs to the Killing field `∂_{φ_i}` of flat space; `dψ` has constant components in Cartesian coordinates. As `d⋆F=0`, `d(ψ∧⋆F−𝒜∧⋆dψ)=𝒜∧d⋆dψ`. We contract with `∂_t`, which leaves all fields invariant, and apply Stokes' theorem on a slice `t=const` outside a fixed large sphere. This expresses the limit of the boundary terms for `r→∞` by the values of the fields on this sphere and an integral of `𝒜∧d⋆dψ`. The limit is `μ_i` times a constant different from 0 (for `𝒜=μ ψ/r⁴`: `−4π²μ`, up to orientation, script 40 A); `𝒜_t` and the deviation of the metric from the flat one, which are `O(r^{−2})`, contribute only terms that tend to zero. By §7.7 the deviation of `g` from the flat metric and `𝒜`, normalised by `𝒜→0` at infinity, depend analytically on the parameters as elements of `W^{2,p}_δ` for every `δ<2`. (They are constructed there for a weight `δ∈(0,1)`; as the linear operator called `P` there is an isomorphism for all weights in `(0,2)`, and the other terms in the equation for `v` are quadratic in `v` or `O(r^{−5})`, the iteration at the end of §7.5 gives all `δ<2`. The value of `𝒜_t` at infinity, which is subtracted, is an analytic function of the parameters.) So the integrand is `O(r^{−2δ−1})` in a region with volume element `r³dr`; for `δ>3/2` the integral converges and is analytic.
(2) Suppose `P≠0` and `P(M,Q,J₁,J₂,μ_i)=0` on an open subset. As `𝒰` is connected, this holds on `𝒰`. Near a Myers–Perry black hole with `J_i≠0` the function `g_i`, a constant multiple of `Mμ_i/(QJ_i)`, is analytic, because `μ_i` is an odd function of `Q` (`(g,𝒜)→(g,−𝒜)` maps the family to itself), and it is an algebraic function of `M,Q,J₁,J₂`. Derivatives of algebraic functions are algebraic, and so is the restriction to `Q=0` of an algebraic function that is analytic there. Hence the coefficient of `q²` in (9.70) is an algebraic function of `M,J₁,J₂`, i.e. of `m,a₁,a₂`. Since `x_±,c₁,c₂` are algebraic functions of `m,a₁,a₂`, `ln(c_i/c_k)` would be one, too. But `c_i/c_k` is not constant (for `a_k=0` it is `1/(1−a_i²/m)`), and the logarithm of a non-constant algebraic function `h` is not algebraic: on a curve on which `h` is not constant `dh/h` would be the differential of a meromorphic function on a compact Riemann surface; but `dh/h` has simple poles at the zeros and poles of `h`. For a single spin the argument is the same with `a₂=0`; the part `J₂=0` of `𝒰` is connected, too (*Slices* in §7.7).
(3) In (ii) the values of `(M,Q,J₁,J₂)` fill an open set, so by Sard's theorem there is a point at which these algebraic functions are analytic and the derivative of the map from the parameters to `(M,Q,J₁,J₂)` has rank 4. We fix all parameters except four for which it is invertible. Then these four are algebraic functions of `M,Q,J₁,J₂`, and so would be `μ₁`, in contradiction to (i).
(4) Suppose that in (iii) there are such `s,u,v`; write `g_jk=g(ξ_j,ξ_k)`, `𝒜_j=𝒜(ξ_j)`. As `𝒜₁,g₁₁,g₂₂` are algebraic functions of the two variables `u,v` and of `s`, they are algebraically dependent over `ℂ(s)`, i.e. there is a polynomial `R≠0` with `R(𝒜₁,g₁₁,g₂₂,s)=0`. For every given `s` outside a proper algebraic subset, which we remove, this holds first on an open set of orbits, and then in the whole exterior region, because its space of orbits is connected and the three functions are analytic there (§7.7). For `x→∞` at fixed `ζ` one has `g₁₁/x→ζ`, `g₂₂/x→1−ζ`, and `x𝒜₁→c₀μ₁ζ` with a constant `c₀≠0`. Let `R₀(τ,y₁,y₂,s)≠0` be the coefficient of the highest power `λ^N` of `λ` in `R(τ/λ,λy₁,λy₂,s)`; it is a polynomial. With `λ=x`, division by `x^N` and `x→∞` yield `R₀(c₀μ₁ζ,ζ,1−ζ,s)=0` for all `ζ∈(0,1)`. As `R₀(τ/λ,λy₁,λy₂,s)=λ^NR₀(τ,y₁,y₂,s)`, `R₀` does not vanish identically for `y₁+y₂=1`; so there is a number `ζ∈(0,1)`, independent of `s`, for which `R₀(c₀ζμ,ζ,1−ζ,s)` is a polynomial `≠0` in `μ,s`. It vanishes for `μ=μ₁(s)`; so it contains `μ`, because the `s` fill an open set, and `μ₁` is an algebraic function of `s`. In the same way one obtains `M,Q,J₁,J₂` from `1+g₀₀`, `𝒜₀`, `g₀₁`, `g₀₂`: multiplied by `x` they tend to `m` and, up to constant factors, to `q`, `J₁ζ`, `J₂(1−ζ)`. This contradicts (ii).

*[Omitted from this document: step (5) of the proof, which proves part (iv) (equal spins), with the closing ∎ of the proof.]*

*[Omitted from this document: the heading "Remarks." and Remark 1 (comparison with minimal supergravity).]*

2. *Tests* (script 40 B–E). (B) The linear equation `P[w]=S` was solved numerically with regularity at the horizon and on the axes for `m=1`, `(a₁,a₂)=(0.5,0.2),(0.4,−0.3),(0.6,0),(0.45,0.45)`; the coefficients of `1/x` at infinity agree with the ones that follow from (9.74) to `10^{−13}`. (C) For nonlinear black holes with equal spins, `m=1`, `a=0.3` and `0.45`, at fixed `M,J`, `(g−3)/q²` and the coefficient of `q⁴` in `Â`, extrapolated to `q=0`, agree with (9.72), (9.71) up to relative deviations of `7·10^{−6}`, `8·10^{−5}` and `1·10^{−5}`, `4·10^{−4}`. (D) The nonlinear black holes near two Myers–Perry black holes with two different large spins that were computed for §7.7, before (9.70) was known, give, extrapolated linearly in `q²` to `q=0`, `(g_i/3−1)/(q/m)²=(0.0028,0.1740)` and `(−0.0812,0.3953)`; (9.70) gives `(0.0024,0.1732)` and `(−0.0794,0.3956)`. (E) For nonlinear black holes near the first of these two the potential of the horizon and `κ_H` are boundary data of the numerical problem and thus known exactly; the terms of order `q³` in `(2/√3)𝒜(ξ_H)`, of order `q²` in `κ_H` and of order `q⁴` in `Â`, divided by the ones in (ii), (iii) and extrapolated to `q=0`, linearly in `q²` from the three charges with `(q/m)²≥0.0098`, are `0.997`, `0.994`, `0.992`. (A fourth solution, `(q/m)²=0.0025`, is not used, because there the term of order `q⁴` in `Â` has the size of the numerical error; its ratio is `0.93`.) *Published results:* for extremal black holes with `J₁=±J₂` the expansion `g/3=1+(1/16)(Q/M)²+…` in [AKN, (61)], in units in which `|Q|/M=2/√3` for extremal RNT, i.e. `(Q/M)²=(16/3)(q/m)²`, agrees with (9.72) for `ϱ₀=1`; and the potential `q/(4ν²)+q³/(72ν⁶)` in [NL, (10)] follows from (ii), if the relation of `M,J` and the charge of these black holes [NL, (6)] is inserted (script 40 A).
*[Omitted from this document: Remark 3 (equal spins: every order by quadratures).]*

4. *Limits of the method.* For `J₁²≠J₂²` the next orders require the fields themselves in third and fourth order, i.e. solutions of partial differential equations, for which I have no explicit formula. The expansion is not uniform near extremality, where `δ→0`.

---

*[Omitted from this document: §10 (verification summary), §11 (relation to the literature) and §12 (limitations and self-review); Part I, §§4–8 replace them, and the References of Part I contain every work cited in Part II.]*
