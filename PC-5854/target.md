*Header note for this submission.* This is the run's file `solution/target.md`, unchanged below the line: the transcription of Conjecture 5.6 of [BT] at |a| = M with the equation numbers of [BT] (§§1–2, including the two reading conventions in §2), the map of which estimates of #8644 carry over to the horizon (§3), and the run's novelty search (§4). For this submission:
- "PC-980" means Physics Commons #8644; `prior/PC-980/proof.md` is `PC-980/proof.md` in the #8644 materials, https://github.com/nikkilkuang/physics-commons-solutions/tree/3eda6b307c861807c5951249bed67955c319abc6/PC-980; `solution/code/` is `verify/code/`; `scratch/` and `sources/` are not included.
- The papers listed in §4 were read at abstract level when §4 was written, as it says. Of these, arXiv:1208.1437 and 1801.05830 were read further by the run (`proof.md` §I.6, opened works); the others are listed there as queried.
- §4 says that the run did not open Physics Commons #2643, #2672 and #7661. They were opened for this submission and are described in `proof.md` §I.4. #7661 is a challenge to PC-30 that was partly upheld; the transcription in §2 uses the operators 𝔗 and 𝔗̲ of (3.38), as the corrected statement does.

---

# M1 — The target, the PC-980 map, and the novelty check

Source of the statement: G. Benomio, R. Teixeira da Costa, *The Maxwell equations on full sub-extremal and extremal Kerr
spacetimes*, arXiv:2512.08917 (v1, 9 Dec 2025; the only version on the arXiv abstract page when opened on 2026-12-30).
Equation numbers are those of the arXiv HTML rendering of v1. "unnumbered" means the paper gives no number.

Origin: Conjecture 1 (p. 2094) in the contribution of R. Teixeira da Costa (joint work with G. Benomio) to Oberwolfach Report 36/2024, https://doi.org/10.4171/owr/2024/36, pp. 2093–2096
(opened on 2026-12-30). For data on a fixed azimuthal mode m and |a| ≤ M it asks for energy boundedness and energy decay of α and ᾱ with constants that depend only on m, the data and M, consistent with
pointwise decay away from H+, decay of α along H+ and, for generic m, growth of ᾱ along H+. For m = 0 it says that ᾱ is expected to decay along H+ and its transverse derivatives are not. Conjecture 5.6
is the version of it with energies.

## 1. Setting, with equation numbers

- Kerr-star coordinates (2.5), hyperboloidal coordinates (t̃∗, r, θ, φ̃∗), T = ∂\_{t̃∗}, Z = ∂_{φ̃∗}, X̃ = ∂_r|\_(t̃∗,θ,φ̃∗) (2.8).
  Leaves Σ_τ = { t̃∗ = τ } (2.9), with t̃∗ = t∗ − f(r), f = ζ̃(r)(r + 2M log r − 3M²/r), ζ̃ = 0 for r ≤ 3M and 1 for r ≥ 4M.
  For r ≤ 17M/8 the cut-off ι in (2.4) equals 1, so there t̃∗ = t∗ = v − r + const, v the ingoing time.
- Algebraically special frame (2.10)–(2.11), Σ = r² + a²cos²θ, Δ = (r−r₊)(r−r₋):
  e4 = [(r²+a²)∂_t + Δ∂_r + a∂_φ]/Σ,  e3 = [(r²+a²)/Δ]∂_t − ∂_r + (a/Δ)∂_φ;  horizontal legs e1, e2 in (2.13).
  On H+ (|a| = M): e4 is tangent, ω̂ = 0 by (2.19), and tr χ = 2rΔ/Σ², ε̸·χ = 2aΔcosθ/Σ² vanish.
- Extreme components: one-forms α, ᾱ on the horizontal distribution; Teukolsky equations (3.25)–(3.26), spin form (3.27).
  Isomorphism (3.28), κ = r − ia cosθ:
  Δα^{[+1]} = −(Σ/√2)[α(e1) + iα(e2)],  Δ^{−1}α^{[−1]} = (κ²/(√2 Σ))[ᾱ(e1) − iᾱ(e2)].
- Modified Maxwell system (3.32)–(3.37); transformed components (3.38):
  𝔗(α) = ½Σ(∇̸₃α + χ̲^{♯2}·α),  𝔗̲(ᾱ) = ½Σ(∇̸₄ᾱ + χ^{♯2}·ᾱ + ω̂ᾱ).
- Seed data: Definition 3.7, (3.46)–(3.49); fixed azimuthal number m: Remark 3.9 (seeds with Z(·) = im(·)); well-posedness:
  Proposition 3.11 (for "suitable" seeds; not used in `solution.md`, see the remark in its Section 1.2).
- Energies (Section 4.1, unnumbered displays; p = 0 and E^J := E^J_0). With dr dΩ on Σ_τ:

      E^1[r²α] = ∫ ( |∇̸²(r²α)|² + |∇̸∇̸₄(r²α)|² + |∇̸₄²(r²α)|² )
      + ∫ ( r²|∇̸₄∇̸₃(r²α)|² + (Δ/r²)|∇̸₃²(r²α)|² + r²|∇̸∇̸₃(r²α)|² + |∇̸₃(r²α)|² )
      + ∫ ( |∇̸₄(r²α)|² + |∇̸(r²α)|² + r^{−2}|r²α|² );

      E^1[rᾱ] = ∫ (Δ/r²)( |∇̸²(rᾱ)|² + r^{−2}(r−M)²|∇̸₃∇̸(rᾱ)|² + r^{−6}(r−M)⁴|∇̸₃²(rᾱ)|² )
      + ∫ ( |∇̸₄𝔗̲(rᾱ)|² + (Δ/r⁴)|∇̸₃𝔗̲(rᾱ)|² + |∇̸𝔗̲(rᾱ)|² + r^{−2}|𝔗̲(rᾱ)|² )
      + ∫ ( r^{−6}(r−M)²Δ|∇̸₃(rᾱ)|² + r^{−2}(r−M)²( |∇̸(rᾱ)|² + r^{−2}|rᾱ|² ) );

      E^{J+1}[ς] = Σ_{J1+J2+J3 ≤ J} E^1[ ((1−M/r)∇̸₃)^{J1} ∇̸₄^{J2} ∇̸^{J3} ς ],  J ≥ 0;

      E_{H+}[r²α](τ1,τ2) = ∫_{τ1}^{τ2}∫_{S²_{t̃∗,r₊}} ( |r²α|² + |∇̸(r²α)|² + |∇̸₄(r²α)|² ) dΩ dt̃∗.

## 2. Conjecture 5.6, case |a| = M (transcribed)

Fix M > 0, η ∈ (0,1), m ∈ ℤ. Then there exist J2, J3 ≥ J1 ≥ J_min ≥ 1 and C = C(m, M, J1, J2, J3, η) > 0 such that, for any
solution of (3.32)–(3.37) arising from seed initial data on Σ_0 supported on the fixed azimuthal mode m, for all τ ≥ 0:

- (T1) degenerate energy boundedness:
  E^{J1}[r²α]\(τ) ≤ C D_bdd^{J2}[r²α]\(0),   E^{J1}[rᾱ]\(τ) ≤ C D_bdd^{J2}[rᾱ]\(0);
- (T2) degenerate energy decay:
  E^{J1}[r²α]\(τ) ≤ C(1+τ)^{−1+η} D_dec^{J3}[r²α]\(0),   E^{J1}[rᾱ]\(τ) ≤ C(1+τ)^{−1+η} D_dec^{J3}[rᾱ]\(0);
- decay at the event horizon:
  (T3) E_{H+}[r²α]\(τ,∞) ≤ C(1+τ)^{−2+η} D_dec^{J3}[r²α]\(0);
  (T4) ∫\_{S²_{τ,r₊}} ( |∇̸𝔗(r²α)|² + |𝔗(r²α)|² ) dΩ ≤ C(1+τ)^{−1+η} D_dec^{J3}[r²α]\(0);
  (T5) ∫\_{S²_{τ,r₊}} ( |∇̸𝔗̲(rᾱ)|² + |𝔗̲(rᾱ)|² ) dΩ ≤ C(1+τ)^{−1+η} D_dec^{J3}[rᾱ]\(0).

The paper specifies the right sides only by this sentence: "D_bdd^J and D_dec^J are J-th order energy quantities depending
only on the seed initial data." In its Theorem 5.1 (|a| < M) the data norms are the energies Ē^J_{2−η}[·]\(0) of the same
component at τ = 0, that is r^p-weighted energies that include the ∂_τ-derivative determined by the equations.
Remark 5.7: the energies are degenerate at H+. The paper states the conjecture uniformly in |a| ≤ M; the problem PC-5854 asks
only for |a| = M.

task.md asks in addition for (T6) the behaviour on H+ in this frame: for m ≠ 0, α decays and ᾱ can grow, with heuristic rate
τ^{1/2} for a principal mode (Section 7.2 of the paper; Casals–Zimmerman, arXiv:1801.05830, Table 1); for m = 0, ᾱ is
expected to decay while suitable transverse derivatives may fail to decay.

Two reading conventions, fixed here once (checked in solution/code/check_D_frame.py):
- A complex one-form with Z-eigenvalue im is the same as a pair of spin-(+1) scalars, one with azimuthal number m and one,
  after complex conjugation, with −m. All constants below depend on |m| only through finitely many cases, so every estimate is
  used for both signs.
- In E^1[rᾱ] the symbol 𝔗̲(rᾱ) means r𝔗̲(ᾱ), that is r times the operator (3.38) applied to ᾱ, and likewise for the commuted
  tensors: 𝔗̲(ς) := r𝔗̲(r^{−1}ς). This is what (4.2) and the relation |Φ^{[−1]}|² ∼ |𝔗̲(rᾱ)|² + (Δ/r⁴)|rᾱ|² in Section 4.1.1 of the
  paper use. Applying (3.38) literally to rᾱ would add ½Δᾱ, so that r^{−2}|𝔗̲(rᾱ)|² would not be integrable in dr for any field
  with a non-zero radiation field, and E^1[rᾱ] would be infinite. On H+ (estimate T5) the two readings agree, because Δ = 0
  there. For 𝔗(r²α) in (T4) the two readings differ by −rΣα, which is covered by the same estimate.

## 3. Which PC-980 estimates carry over, and which fail at H+

Reference: `prior/PC-980/proof.md` (Physics Commons result #8644 on PC-980). x = r − 1, y = log x, M = a = 1,
d = 2ω − m, N = 1 + ℓ + |ω|, T = C₂N².

| PC-980 item | Statement | Status here |
|---|---|---|
| (R2), §1 | separated equation u″ + Vu = g, angular pencil A(ω) | carries over; used as is |
| (R3) = Lemmas A7, A8, A9, B5 | \|K\| + T^{−1}\|K_y\| + T^{−1}\|K_{y'}\| + T^{−2}\|K_{yy'}\| ≤ C N w(y)w(y') on [log(\|d\|/T), log(T/\|ω\|)]², all real ω ≠ 0, m/2 | carries over; the constant contains no δ. It stops at x = \|d\|/T, so it says nothing on H+ itself |
| (R4)–(R8), §4 | two ω-derivatives of the kernel on the same square, cost σ^{−1} each, σ = min(1,\|ω\|,\|d\|) | stated there (argued, not audited), only for x ≥ \|d\|/T; not needed here (replaced by a commutation argument) |
| (R9), (R13), (R14), (R18), (R22) | kernel and its ω-derivatives for physical observers | FAIL as x → 0: constants C_δ; each ω-derivative costs 1/x because the phase e^{id/x} is differentiated |
| (R10) | normal form in ingoing time | stated there (argued, not audited); derived again here, Section 3 of `solution.md` |
| (R11) | source after subtracting a two-term polynomial, r ≥ M+δ observers | the subtraction idea carries over; the estimate has C_δ and is not used |
| §3, Lemma C3, (R54), (R56) | real-axis synthesis = forward solution for smooth compactly supported sources | carries over; used as is |
| §3, Lemmas B1–B4 | Whittaker columns and Wronskian at the two thresholds | carries over; used for the growth of ᾱ, m ≠ 0 |
| §6 (frame relations) | F(E,e4) and F(Ē,e3) in terms of U_±, same null legs as here | carries over |
| (R16)–(R17), §7 | kernel decay e^{−(4/3)d_ω(y,y')} through the forbidden interval at small \|ω\| | carries over, but PC-980 marks it as not audited; so a version of it, also for m = 0, is proved again from (R3) in Section 2 of `solution.md`, (I3). Used on H+: Sections 10 and 12 |
| (R1), (R15) | bounded energy and (1+τ)^{−1} decay on r ≥ M+δ | accepted result, for fixed δ, constant C_{M,δ} → ∞; gives nothing uniform up to H+, and only flux ~ τ^{−1} on H+, short of (T3) |

What is genuinely missing for Conjecture 5.6: estimates uniform for x ∈ [0, |d|/T] (the "arm") including x = 0; frequency
regularity that is uniform as x → 0; the subtraction at spin +1 uniformly at the threshold; the representation of solutions
whose data reach H+; the degenerate energies and their commuted versions; the behaviour on H+.

## 4. Novelty check (arXiv, 2026-12-30)

task.md gives 2026-12-05 as the date of the last literature search. On 2026-12-30, 08:21–08:34 UTC, 16 arXiv API queries were
run (scripts scratch/arxiv_search.sh and scratch/arxiv_search2.sh, raw answers in sources/search/; three queries first
returned HTTP 429 and were repeated later with success; the author query "Gajic_D" returned nothing and was replaced by
"Gajic"). Queries: "extremal Kerr" with Maxwell / Teukolsky / decay / instability / "wave equation" / "electromagnetic
perturbations" or "horizon instability"; "extreme Kerr" with Maxwell, Teukolsky or Aretakis; Aretakis with Kerr or extremal;
authors Teixeira da Costa, Gajic, Benomio; "extremal black hole" with "late-time". At most 40 newest hits were read per query
(titles for all; abstracts, as returned by the API, for the papers named below; I did not read these papers in full).

Closest results found:
- arXiv:2606.29956 (Fang, Giorgi, Wan, June 2026): boundedness, decay and horizon instability for the **scalar** wave equation
  on **slowly rotating, strongly charged** extremal Kerr–Newman. Not extremal Kerr (|a| = M), not Maxwell or Teukolsky.
- arXiv:2302.06636 (Gajic, 2023): precise late-time asymptotics for the **scalar** wave equation on extremal Kerr, bounded
  azimuthal modes. The posing paper says (its footnote 13) that this is conditional on a global integrability assumption.
- arXiv:2603.28861 and 2603.28874 (Gajic, March 2026): **charged scalar** fields on Reissner–Nordström, including the extremal
  case.
- arXiv:2608.23878 (Gralla, Salamat, August 2026): scaling exponents of gravito-electromagnetic perturbations of extremal
  Kerr–Newman; numerical exponents and predicted rates, no theorem on the Cauchy problem.
- arXiv:2407.06926, 2005.07294, 2304.06210 (numerical horizon hair on extremal Kerr); arXiv:1208.1437 (Lucietti–Reall:
  conservation laws for axisymmetric electromagnetic and gravitational perturbations); arXiv:1606.08505, 1711.00855,
  1801.05830 (heuristic rates).

PC-980 (its Section I.4) also names two Physics Commons submissions on **scalar** waves on extremal Kerr, #2643 and #2672, the second one up to the horizon. I did not open them; they do not concern
Maxwell or Teukolsky fields. It also names #7661, which it describes as an open challenge to PC-30 about the statement of Conjecture 5.6 itself. I did not open it either
(the network rules of this run allow GitHub for public code only), so a reader should compare it with the transcription in Section 2.

Outcome: no paper found that proves Conjecture 5.6, or any uniform-up-to-the-horizon boundedness or decay statement for Maxwell
or Teukolsky fields with s = ±1 on exactly extremal Kerr, for m = 0 or for m ≠ 0. This is a statement about what these queries
return, not a proof that nothing exists.

Second check, 2026-12-30, 10:36–10:37 UTC: 7 more arXiv API queries, newest first, 15 hits each (script scratch/arxiv_search3.sh, raw answers in
sources/search2/): "extremal Kerr" with Maxwell / Teukolsky / decay or asymptotics; Aretakis with Maxwell, electromagnetic or Teukolsky; "extreme Kerr"
with decay, instability or Maxwell; authors Benomio, Teixeira da Costa (the last returned nothing in this form). Same outcome. Newer nearby papers (abstracts read, as returned by the API):
- arXiv:2612.31487 (Saha, Silva, Zenginoğlu, 18 December 2026): numerical time evolution of spin-weighted perturbations of extremal **Reissner–Nordström**
  and the duality between horizon and null infinity.
- arXiv:2611.18922 (Cárdenas et al., 13 November 2026): stability of axisymmetric gravitational perturbations of the **near-horizon geometry** of extremal
  Kerr and deformations of it.
- arXiv:2612.45525 (Alipour, 28 December 2026): Aretakis-type growth for Einstein–ModMax–de Sitter black holes (charged, not rotating).
