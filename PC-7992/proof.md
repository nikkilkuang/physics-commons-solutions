# PC-7992: Gauge-invariant master evolution for generically rotating Myers–Perry black holes. Partial result in D=5 (ab≠0, a²≠b²): a closed, non-hyperbolic 5×5 equation of least order five for the extreme Weyl components, and an inverse of order at most eight

# Part I. Statements, limits, related work, checks

**Claim type: partial result, five dimensions only.** The equation for the five extreme Weyl components is **not hyperbolic**, so it is not a wave-type evolution. Nothing is claimed in D≥6.

**The proofs are AI-written and unrefereed.** They were written by GPT-6.2 Astra in a single autonomous 24-hour run in the Codex CLI. No human has read them. They were checked only by AI agents (§I.7).

Part I was written for this submission by the preparing agent (Claude Opus 5.5 in Claude Code). Part II copies the run's write-up verbatim (see its header). The notation is the run's.

## I.0 What is claimed and what is not

| | |
|---|---|
| **Setting** | The five-dimensional Myers–Perry metric with mass parameter μ>0 and rotation parameters a, b with **ab≠0 and a²≠b²**, on the exterior r>r₊. Extremal parameters are included. h is any smooth solution of the linearized vacuum equations on an open subset of the exterior. W[h] denotes the five real extreme (boost weight +2) components of the linearized Weyl tensor along either principal null direction (§I.1). |
| **What is claimed** | **R1.** W[h] is gauge invariant and satisfies an explicit closed real 5×5 linear system (448) of total order five, for every h. <br> **R2.** No nonzero linear differential equation of total order ≤4 holds for W[h]. So five is the least possible order. <br> **R3.** (448) is **not hyperbolic**: it has nonreal characteristic roots. It is not a wave-type evolution. Five time traces give **local** uniqueness only. <br> **R4.** A linear differential operator of order ≤8 recovers the rank-25 gauge-invariant curvature quotient T[h] from W[h]. <br> **R5.** On a coordinate ball, W[h]=0 if and only if h is pure gauge plus a change of mass and spins. |
| **What is not claimed** (names only; none of it is in this document) | A wave-type system as asked for by the adopted wording of the problem (#6271). Every statement in D≥6, including the all-dimension bound Σe_i ≥ 2N (Corollary 121.1) and the all-D obstructions of §1. The constructions of §§77 and 80. The rank-10, rank-20, rank-21 and rank-25 wave systems, including Theorem 8 and the rank-14 Lichnerowicz system of §22. The order-ten equation (466) of §109 and the rest of §§105–121. The "requested rank" no-go theorems aimed at the strict wording that #6271 did not adopt. The Hertz, frequency-completeness, trapping and axis-sharpness material (§119). The time-degree bound (order ≥13 for equations of second order in Boyer–Lindquist time) and the order-three corollary in Theorem 102. The global five-trace uniqueness and the imports from §§4 and 16 in Theorem 103. The single global gauge generator in (450) and Theorem 8.4. Existence, well-posedness, stability, decay, quasinormal modes and mode completeness. |

Each claimed result below carries a status line. "Proof" always means an AI-written, unrefereed proof in Part II.

## I.1 The claimed results

**Notation** (Part II §§102–103 and §5). Use Carter coordinates (T, r, y, P, w) with S=a²+b², c=ab, X(r)=r²+S+c²/r²−μ and Y(y)=S−y²−c²/y². The exterior is X>0, r>r₊, and |b|<y<|a| (or the reverse) away from the two rotation axes. Let L be the measured principal null vector of §102 and q_g=g⁻¹(k,k). W[h] has the five components (++, −−, +3, −3, 33) in the null frame of Zhao–Lyu [ZL], with the variation of the frame included [ZL, (S3)] and with the real phases of §104. Five is D(D−3)/2 for D=5, the number of physical polarizations. F and J₁ are the commuting angular operators of [ZL, (S6)–(S11)], acting on the angular tensor bundle. T[h] is the rank-25 corrected curvature quotient defined in §8 (Part II.4). It vanishes on pure gauge and on the variations of μ, a and b.

Part II cites the Supplemental Material of two preprints by equation numbers (S1), (S2), …. The run calls [ZL] (arXiv:2611.21591) the "November" source and [LZ] (arXiv:2612.37609) the "December" source. The same number can occur in both, so the paper is named each time below.

**R1 (closed equation of total order five; Part II §103, (448)).** W[h] vanishes for every pure gauge h=ℒ_ξg. Put U=YW/2, where Y in §103 is X(r)>0, and substitute ν=F, λ=J₁+μω², ω=iℒ_{∂_T}, k_P=−iℒ_{∂_P} and k=−iℒ_{∂_w} into the coefficients of §103. Then
  [G(D_x−B₁)−G′]P₃U − G²AU = 0,   with G = ν − 3k/x + 12c/x²,   (448)
is a real 5×5 linear system of total order five on W, with coefficients analytic on the exterior including both axes, and it holds for every smooth vacuum perturbation h.

*Status: AI-written, unrefereed, computer-assisted proof (§103 with Theorem 9.2), conditional on [LZ] (S35)–(S39) and [ZL] (S25)–(S28) (unrefereed preprints, not re-derived), which enter through the finite-jet spanning Theorem 9.2 (§I.2). It also uses the angular operators of [ZL] (S6)–(S11). The run checked the radial identity symbolically and on 60 Taylor germs at the primes 1009 and 1013. The review confirmed (448) directly on metric jets, without separated data and without [LZ], at six parameter and label points; this is a check at sample points only.*

**R2 (least order; Theorem 102, first part).** At every point of a dense open subset of the exterior, the four-jet of W[h] is freely prescribable by vacuum perturbations h with spacelike-compact support. It has dimension 5·C(9,4)=630. Consequently no nonzero linear differential operator of total order at most four, even with smooth nonstationary coefficients and any target rank, annihilates W[h] for all vacuum h on any open set. With R1, total order five is the least possible order of any nonzero closed linear equation for W.

*Status: AI-written, unrefereed, computer-assisted proof (§102 with Lemma 1.4). The certificates are exact full-rank computations modulo a prime: 630/630 for flat plane waves at prime 1013 and a direct metric-jet rank 630 of 630 at (a,b,μ,r,y)=(2,1,12,4,3/2) at prime 1009. An openness and homothety argument carries them to every spin pair. It does not use [LZ]. The review read the argument and found it sound, but did not re-run or re-implement it. `verify/run.sh` re-runs the run's three programs.*

**R3 (not hyperbolic; local uniqueness only; §103 "Principal symbol and uniqueness", (449)).** The principal symbol of (448) on W is a nowhere-zero multiple of
  q_g · k(L)² · [σ₁(F)(k) + 3d·I/r],   d = k(∂_w).   (449)
Its real characteristic set is {q_g=0} ∪ {k(L)=0} ∪ {d=0}. The Boyer–Lindquist slices t=const are noncharacteristic. At an ordinary point and for the covector k=dy+τ·dt, the last factor has determinant of degree five in τ, with a simple root τ=0 and **four nonreal roots**. So (448) is not hyperbolic with respect to t, and it is not a wave-type system. By the Lax–Mizohata theorem (a known result, which is not checked here), nonreal roots exclude a C^∞-well-posed Cauchy problem on the t-slices. What remains is local uniqueness: if a smooth solution U of (448) has ∂_t^jU=0 for j=0,…,4 on an open subset Σ₀ of a slice t=t₀, then U=0 in a neighbourhood of Σ₀. This is Holmgren's theorem for the square analytic system across a noncharacteristic analytic hypersurface, as argued in §103 and Theorem 1.8.

*Status: the symbol and the nonreal roots are argued in §103 (AI-written, unrefereed). The review confirmed the nonreal roots numerically at two points. At (a,b,μ,r,y)=(3,1,20,5,2) they are τ=0, ±0.6371i, ±0.7421i, and at (2,1,12,4,3/2) they are τ=0, ±0.4410i, ±0.5418i, far from the real axis (mpmath at 40 digits). A mixed covector also has nonreal roots. The local uniqueness is an application of Holmgren's theorem (a known result). The review accepts it locally; the run's global sweep over the exterior was not checked and is not claimed.*

**R4 (inverse of order at most eight; Theorem 104 and (451)–(452)).** There is a real linear differential operator 𝓡 of order at most eight, with coefficients smooth on the exterior including both axes, such that T[h]=𝓡(W[h]) for every smooth vacuum perturbation h. In the other direction W[h] is an algebraic (pointwise linear) function of T[h]. The construction divides by c=ab, through the identity G″+2G′/x=24c/x⁴, so ab≠0 is essential.

*Status: AI-written, unrefereed, computer-assisted proof (§104 with Theorem 9.2, §72, §8 and Lemma 1.4), conditional on [LZ] (S35)–(S39) and [ZL] (S25)–(S28) (unrefereed preprints, not re-derived), through Theorem 9.2. It also uses [ZL] (S9)–(S11). The run checked the recovery of the five radial slots on Taylor germs at the primes 1009 and 1013, and the 25 product evaluations exactly. The review re-derived G″+2G′/x=24c/x⁴ by hand. On metric jets of order K=10 at the single point (3,1,20,5,2) and five label sets, it found all five slots of (451)–(452) of order two modulo Ricci and zero on gauge, the structural zeros of (452), orbit rank 10, T span 25, graph rank 25 and SW span 25. This is a check at one point only.*

**R5 (kernel; (450) with Theorem 8.4, local form).** Let B be a coordinate ball in the exterior and h a smooth vacuum perturbation on B. Then W[h]=0 on B if and only if
  h = ℒ_ξg + δμ ∂_μg + δa ∂_ag + δb ∂_bg   on B   (450)
for a smooth vector field ξ on B and three real constants δμ, δa, δb. The "if" direction holds because W vanishes on gauge and on parameter variations. The "only if" direction follows from R4 and the kernel of T (Theorem 8.4).

*Status: AI-written, unrefereed proof, conditional through R4 on [LZ] (S35)–(S39) and [ZL] (S25)–(S28) (unrefereed preprints, not re-derived). It combines R4 with Theorem 8.4, which is argued with exact modular rank checks of the run (rank 630 of the gauge-plus-parameter jets, homogeneous rank 420, the Bianchi minors) and does not use [LZ]. The review checked the statement on jets at the single point (3,1,20,5,2) with K=12. Projected to 2- to 5-jets, the kernel of the Ricci and W rows equals the gauge jets at nonzero labels. At zero labels it equals the gauge jets, the three parameter jets and the nine linear-cyclic gauges (excess 0). Analogous statements are known for the nonlinear problem in five dimensions [BGR] and for static backgrounds [DR] (§I.5).*

Theorems 103 and 104 are copied verbatim in Part II. Their statements say more than R1–R5: global uniqueness from five traces, "the two traces and the decay and kernel conclusions of §§4 and 16", and a single global vector field in (450). Those parts are not claimed.

## I.2 How the proof depends on the preprint of Lyu and Zhao

[LZ] (arXiv:2612.37609) appeared on 22 December 2026, three days before the run ended. It has not been refereed. The run uses the following from it, as cited in Part II:
- the separated scalar equation (54) and the reconstruction h[Z] of a metric perturbation from a separated scalar potential, with the curvature formula (55) and Ω₊₊=Y𝒯_x𝒯_yZ/4 ([LZ, Supplemental Material §V]);
- the relations (60) from the polarization matrix (S36), the spectral quintic (S38) used in Theorem 9.2, and the eigen-relation FΩ=νΩ ((S35));
- the factorization Ω_ij=R(r)A_ij of the five components of a separated product ((S39)).

From the earlier preprint [ZL] (arXiv:2611.21591) it uses the metric and frame, (S3), the angular operators (S6)–(S11), the Carter interchange (S25)–(S28), the axis frames (S1), (S5), (S34)–(S37) and Table S1.

Through these, R1 and R4 rest on [LZ]: §103 proves (448) on separated products and then transfers it to every vacuum perturbation by Theorem 9.2, and §104 does the same for (451)–(452). Theorem 9.2 is itself computer-assisted. R5 inherits the dependence through R4. R2 and Theorem 8.4 do not use [LZ].

The review's own checks avoid [LZ]. Its program builds the Myers–Perry metric, the frame and W from [ZL] (1) and (S3), and F, J₁ from [ZL] (S6)–(S11). It then tests the final identities on Fourier-reduced metric jets over a prime field, against the span of the linearized Ricci rows, with no separated data. These are checks at a few sample points of a rational identity in (a, b, μ, r, y) and the labels. They are evidence for R1, R4 and R5, not a proof that avoids [LZ].

## I.3 Relation to the problem and to challenge #6271

**The problem's remark on extreme components.** The problem says that "the extreme boost-weight Weyl components cannot serve, because their equation decouples only on Kundt spacetimes". That refers to the result of Durkee and Reall [DuR, §5]. In d>4 the extreme component Ω_ij satisfies their decoupled equation (5.33), a **second-order** equation of Teukolsky type, only when the background is Kundt, and black-hole spacetimes are not Kundt. They also note that a decoupled equation of higher order can exist (fourth order for a Maxwell field on Schwarzschild, their (4.21)) and ask when one can be obtained. R1 does not contradict their result: (448) has order five. R2 makes the obstruction sharp in D=5, because no equation of order ≤4 exists at all.

**The adopted wording.** Challenge #6271 was partly upheld and closed on 2026-12-26. The problem statement on the site now says: "The variables should be obtained from h by a linear differential operator of finite order, be comparable in number to the D(D−3)/2 physical polarizations, and obey a decoupled (or lower-order-coupled) wave-type system whose principal part is the background wave operator up to a nonvanishing factor. A complete set of local gauge invariants (Khavkine's compatibility operator) together with the linearized Einstein equations and its compatibility conditions does not by itself answer the question." The maintainers' decision in #6271 says that they did not adopt the exact identity principal symbol, the strict rank bound or the decay condition proposed in the challenge. The run's task file predates this decision. The run worked on the stricter proposed wording (rank at most D(D−3)/2, principal symbol a function times the wave operator times the identity, and a decay condition). Against the current statement:
- *Finite order and number.* W is obtained from h by an operator of order two and has five real components, the number of physical polarizations in D=5. W is gauge invariant and, by R5, detects locally exactly gauge plus parameter changes.
- *Closed, but not a decoupled wave-type system.* (448) is a closed system in W alone; it involves no other metric components. It is not "a decoupled (or lower-order-coupled) wave-type system whose principal part is the background wave operator": its order is five, its principal part (449) couples the five components, and it has nonreal characteristic roots (R3), so it is not hyperbolic and gives no evolution.

**What remains open.** A decoupled wave-type system for gauge-invariant variables comparable in number to the polarizations, in D=5 and in every D≥6. Also open: spins with ab=0 or a²=b², and the Cauchy problem for any equation on W.

## I.4 What Part II contains and the proof map

Part II reproduces, verbatim, §§102–104 of the run's `solution/solution.md` and the parts of §§1, 5, 8, 9, 10 and 72 that they use. Each excerpt is preceded by its line range; omitted ranges are marked. References to omitted material are tagged " [not included]". Links to the run's programs and outputs point to their byte-identical copies in `verify/solution/`.

| Step | Where in Part II | Used for | Arithmetic and checks |
|---|---|---|---|
| Myers–Perry metric, frame, gauge invariance of W | §102; §1 (1); §1.6 (II.2); §5 (II.3); [ZL] (1), (S3) | all | standard; review: Ricci-flat background, normalized frame, W gauge invariant |
| Angular pencil F, J₁, Carter interchange and the axis-regular angular frame | §103; §10 lines 4379–4381 (II.6); [ZL] (S6)–(S11), (S25)–(S28) | R1, R4 | cited preprint; the review rebuilt them from the source, and (448) passes only with the correct reading |
| Separated products, Ω_ij=R(r)A_ij | §9 (54), (55), (60) (II.5); [LZ] (S35)–(S39) | R1, R4 | unrefereed preprint, not re-derived (§I.2) |
| Finite-jet spanning by separated products | Theorem 9.2 (II.5), Lemma 1.4 (II.2) | R1, R4 | computer-assisted (`check_separated_helicities.py`); not re-derived by the review |
| (448) from three component equations | §103 | R1 | symbolic and Taylor-germ checks (`check_weyl_fifth_equation.py`); review: metric jets at six points |
| Free four-jet, no equation of order ≤4 | Theorem 102; Lemma 1.4 | R2 | exact modular ranks (`check_weyl_plane_jets.py`, `check_weyl_mode_jets.py`, `check_weyl_spacetime_jets.py`, `check_weyl_wave_transforms.py`) |
| Symbol (449) and nonreal roots | §103 "Principal symbol and uniqueness" | R3 | argued; review: roots at two points |
| Local uniqueness from five traces | §103; Theorem 1.8 (II.2) | R3 | Holmgren (known) |
| (451)–(452), orders ≤8, order-two reduction, map C | §104; §72 (II.7); §8 (II.4) | R4 | `check_extreme_reconstruction.py`, `check_curvature_gauge_orbits.py`; review: one point, five label sets |
| Kernel of T | Theorem 8.4 (II.4); Theorem 1.8 | R5 | `check_local_rigidity.py`, `check_square_bianchi.py`, `check_curvature_closure.py`, `check_cartesian_axis.py`, `check_kernel.py`; review: jet kernel at one point |

In five dimensions the last paragraph of §104 cites §82 [not included] for the kernel of T. This package uses Theorem 8.4, which is the five-dimensional statement of that kernel and is included.

## I.5 Prior and related work

| Work | What it gives | Relation to R1–R5 |
|---|---|---|
| Zhao–Lyu [ZL], arXiv:2611.21591 | Separation of the linearized perturbations of nonextremal 5D Myers–Perry with two nonzero spins of unequal magnitude: commuting angular operators on the five gauge-invariant curvature components, a common radial amplitude, decoupled second-order equations for the angular and radial factors of 2Ω₊₊/Y at fixed labels ((S23), (S28)), ten fourth-order relations among the five components at fixed labels ((S29)), angular completeness at real frequency, and local metric reconstruction at fixed labels ((S30)–(S31)). | R1–R5 use its frame and operators. Its fixed-label equations (S23), (S28), (S29) and reconstruction (S30)–(S31) anticipate R1 and R4–R5 mode by mode; their coefficients are rational in the labels. New here: an equation polynomial in the labels, valid for all perturbations, its least order, and a label-free inverse. |
| Lyu–Zhao [LZ], arXiv:2612.37609 (22 Dec 2026, unrefereed) | Separation for Myers–Perry–(A)dS in all dimensions via a single scalar potential and a covariant second-order reconstruction operator; D(D−3)/2 branches. | R1 and R4 rest on it (§I.2). It is a separation, not a closed equation on W. |
| Bernardi de Freitas–Godazgar–Reall [BGR], arXiv:1501.02837 | Nonlinear: a 5D vacuum solution (with Λ) of Weyl type II or more special with nondegenerate optical matrix is locally Kerr–de Sitter, or related to it by analytic continuation or a limit. | R5 is a linearized analogue on Myers–Perry: if the extreme components stay zero, only the three parameters can change. |
| Dias–Reall [DR], arXiv:1301.7068 | For higher-dimensional Schwarzschild–Tangherlini, "the only regular algebraically special perturbations are those corresponding to deformations within the Myers-Perry family". | The analogous statement on a static background, proved by harmonic decomposition. R5 concerns rotating backgrounds and is local. |
| Durkee–Reall [DuR], arXiv:1009.0015 | In d>4 the extreme component obeys their decoupled second-order equation (5.33) only on Kundt spacetimes; black holes are not Kundt. They ask when a decoupled equation of higher order exists. | R1 is such an equation of order five in D=5, and R2 shows that no lower order is possible (§I.3). |
| Santos, arXiv:2612.23119 (14 Dec 2026) | Separation of the coupled metric and Maxwell perturbations of the charged rotating black hole of 5D minimal gauged supergravity. | Does not cover the neutral case (below). |
| Santos, arXiv:2610.18956 | Separation of the sector of scalar perturbations invariant under rotations of the transverse sphere of singly spinning Myers–Perry. | A symmetric sector with a vanishing spin; the problem excludes both. |
| Zhou, arXiv:2612.20461 | Separation of the coupled gravitational, vector and scalar perturbations of rotating three-charge black holes in 5D supergravity (sixteen polarizations). | Charged supergravity setting; [LZ] refers to it for the neutral quintic (Zhou's Eq. (S45), which [LZ] compares with its quintic (S38)). No closed equation on the extreme Weyl components. |
| Khavkine–Matejov, arXiv:2608.30448 | Algebraic and differential structure of the Riemann tensor of higher-dimensional Kerr–NUT–(A)dS, towards an IDEAL characterization, and a no-go for 2-forms built covariantly from the undifferentiated Riemann tensor. | Background geometry, not perturbations. Related in spirit to the curvature quotient T. |

**Santos 2612.23119 in detail** (the review opened the abstract and the PDF). It assumes nonzero charge: "The separation is local and assumes nonzero charge, distinct squared rotation param[eters] …", and its identities (3.9) hold "with qm≠0". Its variables (4.1) divide by q, and the paper says that "the pole in u_l makes the neutral limit of S_2 singular in the normalisation used here". Its flat limit (App. E) is λ→0 at generic charge, not q→0. It states that "four numbers at an ordinary point determine the local solution modulo gauge". It gives no closed spacetime equation for all perturbations and no global completeness statement. So it neither covers neutral Myers–Perry nor gives a label-independent equation.

**Physics Commons.** The only issue on PC-7992 is the challenge #6271 (§I.3), as of 2026-12-26. There are no solution or partial-result issues on this problem. The review saw nothing in five-dimensional submissions on other problems that this one must cite.

**What is new, if the proofs are correct:** a closed, label-independent, gauge-invariant 5×5 spacetime equation (448) for the extreme Weyl components of D=5 Myers–Perry with generic spins, valid for every vacuum perturbation, whose order five is provably least (R1–R2); and an explicit label-free differential inverse of order ≤8 from W to the full gauge-invariant curvature quotient (R4). The separation itself is due to [ZL] and [LZ]. At fixed labels [ZL] also gives decoupled second-order equations for the angular and radial factors of 2Ω₊₊/Y ((S23), (S28)) and ten fourth-order relations among the five components ((S29)), with label-rational coefficients; (448) is the label-polynomial counterpart. The injectivity R5 has the nonlinear and static analogues [BGR] and [DR], and [ZL] has a fixed-label version.

## I.6 Limits

1. *Not wave-type.* (448) has nonreal characteristic roots. It gives uniqueness but no evolution, existence or stability (R3).
2. *Five dimensions, generic spins.* Only D=5 with ab≠0 and a²≠b². The inverse divides by ab. Nothing is claimed for D≥6, equal spins or a vanishing spin.
3. *Conditional on an unrefereed preprint.* R1, R4 and R5 rest on [LZ] (§I.2). The independent checks avoid it only at sample points.
4. *Computer assistance.* The lower bounds (R2 and Theorem 9.2) are exact full-rank computations modulo a prime, which certify a nonzero minor over ℚ when the denominators are invertible modulo that prime; the programs check this. The run's identity checks are symbolic or on Taylor germs at two primes. No floating-point enclosure is used on the claimed path.
5. *Locality.* Uniqueness from five traces and the kernel statement are claimed locally.
6. *Known results relied on but not checked here:* the Lax–Mizohata theorem (R3); the Holmgren–John uniqueness theorem (R3, Theorem 1.8), which Part II cites from Laurent–Léautaud (arXiv:2307.02155, Theorem 1.6, stated there for scalar operators; Theorem 1.8 sketches the standard extension to square analytic systems); and the analytic Cauchy–Kovalevskaya theorem used in the proof of Theorem 1.8.

## I.7 How this was checked

- **By the solver.** By the end of the run all 227 program outputs had been matched with their recorded captures (a completed 221-program comparison by the run's driver and six further matches; `log.md`, last entry). The run's "independent" checks are second implementations by the same agent.
- **By a deep review.** A separate review agent (Claude, of the same model family as the preparing agent and a different model from the solver) read §§102–104, §9.2, Lemma 1.4 and Theorem 8.4. It wrote its own metric-jet code (`verify/review/jetcheck.py`), which imports and reads nothing from the run. The code works with Fourier-reduced metric jets of order K at a point over GF(p) with p = 20029, 20089 or 20129. It computes the linearized Ricci and Riemann tensors from the Myers–Perry metric, and a pass means that the tested rows lie in the span of the linearized Ricci rows (rank gain 0). It confirmed:
  - (448) at (a,b,μ,r,y) = (3,1,20,5,2) with K=7 and K=9, also with zero labels; (2,1,12,4,3/2); (7/2,3/2,31,6,5/2); (5,2,60,7,3) with K=8; and the extremal (3,1,16,5,2). Two deliberately wrong variants (11c in place of 12c in G, and the other reading of d₃₃) fail with rank gain 5, so the test discriminates;
  - the nonreal roots of (449) at two points (`verify/review/symbol449.py`);
  - Theorem 104 at (3,1,20,5,2), K=10, five label sets (`verify/review/combine104.py` combines them);
  - the kernel (450) at (3,1,20,5,2), K=12.

  It also re-derived G″+2G′/x=24c/x⁴ by hand. It did not re-run Theorem 102 or re-derive Theorem 9.2. An offline replay of the run's checks reproduced all 227 outputs. The review's three programs are copied into `verify/review/` unchanged.
- **Reproduction for this submission.** `bash verify/run.sh` runs 13 of the run's programs, the ones behind R1–R5, and requires their standard output to be byte-identical to the outputs recorded by the run. It also makes 17 runs of the review's programs. `verify/check.py` then makes 115 tests on the printed values. The full output is `check_output.txt`. It was produced from an empty copy of `verify/`, in the pinned environment of the run and the review (Python 3.12.16) and in a fresh virtual environment from `verify/requirements.txt`. All tests passed in both, and the outputs agree except for timings.
- **No human** has checked the proofs.

## I.8 References

Opened by the run (local copies in its `sources/`), by the review, or by the preparing agent; marked accordingly.
- [ZL] J.-K. Zhao, H.-D. Lyu, *Separation of gravitational perturbations of Myers–Perry black holes*, arXiv:2611.21591 (2026). Run (full text, Supplemental Material); review.
- [LZ] H.-D. Lyu, J.-K. Zhao, *Separation of Gravitational Perturbations of Myers–Perry–(A)dS Black Holes in Arbitrary Dimensions via a Single Scalar Potential*, arXiv:2612.37609 (2026). Run (full text, Supplemental Material); review (abstract and local copy).
- [BGR] G. Bernardi de Freitas, M. Godazgar, H. S. Reall, *Uniqueness of the Kerr–de Sitter spacetime as an algebraically special solution in five dimensions*, Commun. Math. Phys. 340 (2015) 291, arXiv:1501.02837. Run (full text); review; preparing agent (abstract).
- [DR] Ó. J. C. Dias, H. S. Reall, *Algebraically special perturbations of the Schwarzschild solution in higher dimensions*, arXiv:1301.7068. Run (full text); review; preparing agent (abstract).
- [DuR] M. Durkee, H. S. Reall, *Perturbations of higher-dimensional spacetimes*, arXiv:1009.0015. Run (full text); preparing agent (introduction, §4.3 and §5, from the run's local copy).
- J. E. Santos, *Separation of gravito-electromagnetic perturbations of rotating black holes in five-dimensional supergravity*, arXiv:2612.23119 (2026). Review (abstract and PDF).
- J. E. Santos, *Separation of gravitational perturbations of singly spinning Myers–Perry black holes*, arXiv:2610.18956 (2026). Review (INSPIRE record and abstract).
- Y. Zhou, *Separability of Coupled Black Hole Perturbations in Five-Dimensional Supergravity*, arXiv:2612.20461 (2026). Review (INSPIRE abstract).
- I. Khavkine, D. Matejov, *Structure of the Riemann tensor in higher-dimensional Kerr–NUT–(A)dS spaces*, arXiv:2608.30448 (2026). Review (INSPIRE abstract).
- Physics Commons issue #6271 (challenge to the statement of PC-7992), https://github.com/OpenRSI-Foundation/physics-commons/issues/6271. Review; preparing agent.

The Lax–Mizohata theorem and the Cauchy–Kovalevskaya theorem are standard results; no source for them was opened for this submission. Part II links further sources, all opened by the run (local copies in its `sources/`): arXiv:0806.1036, 1009.0015, 1301.7068, 1507.03635, 1704.03061, 1705.05482, 1805.03751, 2209.09275, 2307.02155 (Holmgren–John uniqueness), 2611.21591, 2612.37609 and hep-th/0611285. The review's citation check confirmed [ZL], [LZ], [BGR], [DR], 1704.03061, 1507.03635, 2307.02155, 0806.1036 and hep-th/0611285 against the local copies or the abstracts, and found no reference that looks invented.

---

# Part II. The run's proof: verbatim excerpts of `solution.md`

*This part was assembled by a script (`build_proof.py`, kept with the submission's working files) from the run's `solution/solution.md` (10,470 lines, 2.3 MB, 121 numbered sections). It contains every passage that R1–R5 of Part I depend on, followed recursively through the run's cross-references, and nothing else.*

**What is included.** §§102–104 complete (II.1), and from the rest of `solution.md` only what they use: from §1, Theorem 1 with (1), the geometric-optics probes used in Lemma 1.4, Lemma 1.4, the definition of the corrected curvature S[h] of §1.6, and Theorem 1.8 (II.2); from §5, the Weyl doubling identity and the Carter coframe (II.3); from §8, the definition of T, its gauge behavior, the constant-rank jet map with (36), and Theorem 8.4 (II.4); from §9, (54), (55), (60) and Theorem 9.2 (II.5); from §10, the axis-regular angular frame (II.6); and §72 without its part 3 (II.7). So §§1, 5, 8, 9, 10 and 72 are only partly included. Each excerpt is preceded by an italic line with its line range in `solution.md`, and each omitted range is marked *[Omitted from this document: …]*.

**Editorial changes.** Apart from those italic lines and the II.x headings, the excerpts are verbatim, with only these changes:
- the tag " [not included]" after a reference (section, theorem, lemma, corollary, equation, or a program named in backticks) to material that is neither in this document nor in `verify/`;
- a link whose target is not in the package is unlinked: `[TEXT](TARGET)` becomes `TEXT [not included: TARGET]`;
- a link to a program or recorded output of the run gets the prefix `verify/solution/`, where the byte-identical copy is.

Links to anchors inside this document (`#…`) and to external sources are kept as the run wrote them.

**Reading notes.**
- Numbers such as (S3) or (S35) refer to the Supplemental Material of two preprints, which number their equations independently. The run calls Zhao–Lyu, arXiv:2611.21591, the "November" source and Lyu–Zhao, arXiv:2612.37609, the "December" source. The link next to a citation names the paper. Part I, §I.2 lists what is taken from each.
- In §9 (II.5), "the source" is Lyu–Zhao, arXiv:2612.37609; its Supplemental Material is linked there. In §10 (II.6), "the November source" and "the paired frame in the source" refer to Zhao–Lyu, arXiv:2611.21591, Supplemental Material, the section "Commuting angular operators for Myers–Perry black holes in arbitrary dimensions" (the run's link calls it §VI; in the run's copy the section headings carry no numbers, and this is the eighth). Elsewhere "the source" and "the review" mean the reference linked at the end of the same paragraph; "the review" is the Living Review of Frolov, Krtouš and Kubizňák, arXiv:1705.05482.
- In §8, "as in §5" refers to the common-vector argument of omitted §5 lines 3351 and 3355, and "Theorem 8" in Theorem 8.4 refers to the rank statement proved in the included paragraph "A constant-rank jet map". In §102, the Carter coordinates (T,r,y,P,w) are the (τ,r,y,P,Q) of the §5 coframe.
- Theorem statements are copied as the run wrote them, including those of Theorems 102, 103, 104 and 8.4. Some of them say more than is claimed. The claimed statements are R1–R5 in Part I, §I.1.
- In five dimensions, the last paragraph of §104 cites §82 [not included] for the kernel of T. Theorem 8.4 (II.4) gives that kernel in five dimensions, and Part I uses it.
- "The question" and "the problem" mean the task statement of PC-7992 as given to the run, before the decision on challenge #6271 (Part I, §I.3).

## II.1 The five-dimensional core: §§102–104


*[Omitted from this document: solution.md lines 1–25: the run's title, summary and reading guide. They state results that are not claimed here (see Part I, §I.0).]*

*[solution.md, lines 26–210: §§102, 103 and 104, complete]*

## 102. Free Weyl jets in five dimensions

**Theorem 102.** On each five-dimensional Myers–Perry exterior of the question, including each extremal one, the spacetime four-jet of either single extreme $W$ is freely prescribable at every point of a dense open ordinary set by smooth spacelike-compact vacuum perturbations. Its dimension is $5\binom94=630$. No nonzero local linear differential equation of total order at most four can hold for that field on any open set, even with smooth nonstationary coefficients and arbitrary target rank. There is a stronger assertion in Boyer–Lindquist time. All derivatives through total order **twelve** with at most two time derivatives are independent on such a set. Thus an equation exactly second order in this time needs total order at least thirteen. The estimate applies even to a single row of an equation. Section 103 constructs an equation of total order five when higher time derivatives are allowed.

A further 25 independent fifth-order coordinates, modulo the full four-jet, are the five-component rows with symbols $q_g^2 k_a$, $a=0,\ldots,4$, where $q_g=g^{-1}(k,k)$. Consequently no nonzero differential operator of order at most **three on $W$** can produce an ordinary normally hyperbolic system on vacuum perturbations. Indeed for an operator of order three Theorem 1 gives its leading symbol as $q_g c_1$. Its target wave would give an identity on $W$ with symbol $q_g^2 c_1$. The stated independence forces $c_1=0$ on the dense open set, hence everywhere. The lower orders follow directly from the unrestricted four-jet, since the leading symbol of a nonzero differential operator survives multiplication by $q_g$. This strengthens the two-derivative obstruction of Corollary 1.1 [not included] specifically in five dimensions.

### A flat specialization retaining the moving principal frame

Use the Carter coordinates $(T,r,y,P,w)$ of §5, with $S=a^2+b^2$, $c=ab$, $X=r^2+S+c^2/r^2-\mu$, $Y=S-y^2-c^2/y^2$. All metric and inverse entries in this frame are rational in $(r,y,S,c,\mu)$. A rational normalization of the measured null vector and three screen directions is
$$
 L=(r^2/X,-1,0,1/X,c/(r^2 X)),\quad
 m_0=-y^2\partial_T+\partial_P-c\partial_w/y^2,\quad
 m_1=\partial_y,\quad m_2=\partial_w .
$$
The three screen directions are orthogonal with nonzero norms on the ordinary patch. Take the five pairs $00,01,02,11,12$. Their trace relation determines $22$. Positive or complex orthonormalization is unnecessary. Use the corrected covariant Riemann on the four legs as in §1.6. For the time-degree restriction the spatial cyclic basis is $\partial_P-S\partial_T,\partial_w-c\partial_T$. Their Fourier momenta are $k_P+S\omega,k_w+c\omega$. For the allowed unequal magnitudes they span the same plane as the two Boyer–Lindquist angular derivatives. This basis, $\partial_r,\partial_y$ and $\partial_T=\partial_t$ remain regular algebraic directions at the specialization below. [Coordinate and Fourier conventions](https://arxiv.org/pdf/2611.21591)

Specialize $S=c=\mu=0$ at $(r,y)=(4,3/2)$. This is a test of a rational identity **outside the physical latitude interval**. With $u=ry$, $v=(r/y-y/r)/2$ the metric is
$$
 -dT^2+2\,du\,dv+u^2(dw^2-dP^2).
$$
Indeed $U=u$, $V=v-u(w^2-P^2)/2$, $Z= uP$, $X_1=uw$ put it in constant form $-dT^2+2dU\,dV+dX_1^2-dZ^2$. Its complexification is sufficient. For arbitrary parameters $t,\lambda,j,z,e$ with $\lambda\ne0$ set $c_T=1-e^2,c_X=1+e^2,c_Z=2e$ and take the constant covectors
$$
 \begin{split}
 K &=t\,dT+\lambda dV+j\,dX_1+z\,dZ+
                (t^2-j^2+z^2)dU/(2\lambda),\\
 H &=\lambda(c_T\,dT-c_X\,dX_1+c_Z\,dZ)
                  +(c_T t+c_Xj+c_Zz)\,dU .
 \end{split}
$$
They satisfy $K^2=K\cdot H=H^2=0$. Thus $H\otimes H\exp(K\cdot x)$ solves the flat vacuum equations. After dropping a common constant exponential and curvature normalization, its five outputs are
$$
 [K(L)H(m_i)-K(m_i)H(L)]\,[K(L)H(m_j)-K(m_j)H(L)]\,\exp(K\cdot x).
$$
The program substitutes the Cartesian coordinate change, pulls back these covectors and differentiates only this expression. Each spatial homogeneous jet of order $j_0$ is evaluated along $(1,d,p,w')$ for nonnegative integers $d+p+w'\le j_0$. Polynomial interpolation on that simplex is invertible: the products of falling factorials in the three parameters have triangular evaluation with diagonal $d!p!w'!$. The time derivative multiplies by $t$. All entries arise from rational Taylor coefficients with denominators invertible at the verification prime. Each finite-field label lifts to ordinary integers with the displayed rational definitions of $K,H$. Full row rank modulo a prime certifies a nonzero characteristic-zero minor of actual solution columns. It requires neither a random-matrix probability bound nor completeness of these plane waves.

The unrestricted four-jet gives $630/630$. With temporal degree at most two the number of rows at total order $o$ is
$$
                5\sum_{i=0}^2\binom{o-i+4}{4}.
$$
At $o=11,12$ the Cartesian matrices have ranks **15405/15405** and **20930/20930** at prime 1013. The independent computation at prime 1009 integrates the five angular equations and the Carter-interchanged ODE to the required finite orders, using two independent angular and two independent radial data per generic spectral label. It obtains the same ranks. In this cross-check the cyclic derivatives act by their Fourier multipliers, and the two uncoupled Taylor recursions give the other derivatives. The plane-wave calculation alone proves the flat lower bound. At both the flat specialization and the ordinary sample the independent $q_g^2 k_a$ test gives ranks 630 and 655. In the Cartesian calculation the directional interpolation is undone before contracting with the actual metric quadratic. [Cartesian program](verify/solution/check_weyl_plane_jets.py) · [Cartesian output](verify/solution/weyl-plane-jets-check.txt) · [Separated program](verify/solution/check_weyl_mode_jets.py) · [Separated output](verify/solution/weyl-mode-jets-check.txt) · [Wave transform test](verify/solution/check_weyl_wave_transforms.py) · [Output](verify/solution/weyl-wave-transforms-check.txt)

### Why the same minors apply to each physical spin pair

For any vacuum metric, the rank of the rows of linearized Ricci and all spacetime derivatives through order $o$ on metric $(o+2)$-jets is
$$
        15\binom{o+5}{5}-5\binom{o+4}{5}.
$$
One proof works equally in the split-signature specialization. Use the trace-reversed Einstein rows. At homogeneous derivative degree $j$ each polynomial relation of their principal symbol is a contracted Bianchi relation. Off the null cone the self-adjoint Einstein symbol has kernel exactly $k^{(a}v^{b)}$. For a polynomial kernel row its unique rational $v$ is polynomial: using either of two distinct coordinate components of $k$ as denominator gives expressions with relatively prime squared denominators, as in Lemma 1.4 before quotienting by the null polynomial. The Bianchi symbol on vector coefficients has zero polynomial kernel. Subtract the matching derivative of the exact linearized contracted Bianchi identity and descend in order. This accounts for all relations and gives the formula. Trace reversal and triangular product rules preserve rank. [Einstein symbol and compact realization](#from-a-local-jet-to-compact-cauchy-data)

Append the specified Weyl rows to this Ricci matrix. At the flat point the combined matrix has a minor of size the Ricci rank plus the full number of specified rows, by the plane-wave test. The entries of this **metric-jet** matrix are rational functions of all five Carter parameters and coordinates. Openness of this one nonvanishing minor applies to *all* sufficiently small $(S,c,\mu)$ at the same $(4,3/2)$. For each fixed admissible black hole take the homothety
$$
 (T,r,y,P,w)=(R T',R r',R y',P'/R,w'/R).
$$
Dividing the pullback metric by $R^2$ gives the same metric formula with $(S,c,\mu)$ replaced by $(S,c,\mu)/R^2$. The distinguished frame, the spatial cyclic plane, $\partial_t$ and the listed homogeneous wave-symbol tests are taken to the corresponding ones up to invertible scale and lower-jet terms. Hence on each fixed parameter slice the matrix has the required rank at some $(4R,3R/2)$. That evaluation can again be outside the physical latitude range. A rational function in $(r,y)$ nonzero there cannot vanish on an open physical $(r,y)$ rectangle. Some full minor is therefore nonzero on a dense open subset of the true exterior. There the contracted-Bianchi rank formula gives the asserted surjectivity on **real** formal vacuum jets. Lemma 1.4 realizes these jets by real spacelike-compact perturbations. The result for smooth-coefficient equations follows by continuity of their coefficients through all remaining points and regular axis frames. The time–azimuth reversal exchanges the two extremes.

A third check starts directly at the physical point $(a,b,\mu,r,y)=(2,1,12,4,3/2)$. It constructs the full metric-jet rows from Christoffel symbols and corrected coordinate curvature, without separated data. The Ricci ranks at $o=3,4$ are $735,1610$ at prime 1009. Adjoining the five curvature components increases them by $280,630$ respectively. The November ten relations (S29) fix all three cyclic Fourier labels and count only $r,y$ derivatives. The present rank is for arbitrary spacetime dependence. [Metric-jet test](verify/solution/check_weyl_spacetime_jets.py) · [Output](verify/solution/weyl-spacetime-jets-check.txt) · [Fixed-label comparison, Table S1](https://arxiv.org/pdf/2611.21591)

## 103. An explicit least-order equation for the five-dimensional extreme

**Theorem 103.** On every five-dimensional black hole in the question, either one extreme Weyl tensor satisfies a closed real system of **total order five** with five equations and five gauge-invariant components. The coefficients are analytic on the open exterior, including the rotation axes. Five consecutive Boyer–Lindquist time traces give uniqueness even among arbitrary smooth solutions of this equation. For physical solutions, the two traces and the decay and kernel conclusions of §§4 and 16 [not included] continue to apply. Total order five is the **least possible order of any nonzero differential equation on this readout**, by §102. The principal symbol has extra factors in addition to the light cone. The five-trace statement is uniqueness. No free-data existence or Sobolev stability is claimed for this fifth-order system.

Here are the differential coefficients. Use the round angular bundle identified with the normalized November screen, and its commuting Carter operators $F,J_1$ from (S6)–(S11), transported by (S35) if using the round tensor frame. In the formula below take
$$
 x=ir,\quad D_x=-i\partial_r,\quad S_*=a^2+b^2-\mu,\quad c=ab,\quad
 Y=S_*-x^2-c^2/x^2,\quad B=-\omega x^2-k_P+ck/x^2 .
$$
Thus $Y=X(r)>0$ in the open exterior. For a scalar Fourier/ODE calculation use ordinary differentiation in $x$ with all spectral labels held fixed. To obtain the spacetime equation make the commuting substitutions
$$
 \nu=F,\quad \lambda=J_1+\mu\omega^2,\quad
 \omega=i\mathcal L_{\partial_T},\quad
 k_P=-i\mathcal L_{\partial_P},\quad k=-i\mathcal L_{\partial_w}.
$$
The derivatives in cyclic directions here are their lifted actions on the angular tensor. All these operators commute with radial coefficients and $D_x$ in this identification. A prime means differentiation of the displayed radial coefficient. Use
$$
\begin{split}
 f_0&=-2c/x^2+2k/x,\qquad A=(\nu-f_0)/Y,\qquad B_1=-2/x-B/Y,\\
 z&=\tfrac43(4c/x-k),\qquad G=\nu-3k/x+12c/x^2,\\
 b_0&=-S_*\omega^2-2k_P\omega-(B-Y')^2/Y
       +(2Y-k^2-3S_*)/x^2-3c^2/x^4+4ck/x^3+8\omega x,\\
 P_2 U&=\frac{2x^2}{3Y}\left[Y D_x^2 U+(Y'+Y/x)D_x U+
                (b_0-\lambda-2c(\nu-f_0)/x^2)U\right],\\
 P_3 U&=-D_xU+\tfrac32 D_x(P_2U)
       +(1/x-Y'/Y+B/Y+\tfrac32 z A)U
                       +\tfrac32(1/x+B/Y)P_2U .
\end{split}
$$
Set $U=YW/2$ for the observed field in the radial-independent angular bundle, then the promised equation is
$$
          \boxed{\big[G(D_x-B_1)-G'\big]P_3 U-G^2 A U=0.}                 \tag{448}
$$
In particular the formula never divides by the spectral expression $G$. Multiplication by $Y/2$ is invertible on the open exterior. Under the substitutions $A,G,P_2$ are real operators, and $D_x,B_1,P_3$ are purely imaginary in the real geometric frame. Equation (448) is real. The coefficients use only radial scalars, the angular operators and globally defined Killing directions. The smooth analytic bundle identification through both rotation axes is described in (S35)–(S37) and §10. The normalization extends to $r>r_+$ for extremal parameters as well. [Angular operators and change of frame](https://arxiv.org/pdf/2611.21591) · [Geometric angular realization](#10-global-angular-completeness-in-arbitrary-dimension)

### Elimination from three component equations

Before Carter interchange let $x$ denote the angular variable, $Y=S_*-x^2-c^2/x^2$. Consider a joint eigenfunction of the five-component $F,J_1$ pencil with labels $\nu,\lambda$. Change its two odd-helicity slots by writing the original angular vector as
$\operatorname{diag}(1,1,\sqrt{Y/2},\sqrt{Y/2},1)\,\widehat A$. Write $u=\widehat A_{++}$, $v=\widehat A_{+3}$ and $Z=\widehat A_{33}$. The coefficient of $\partial_x$ in the rationalized $F$ has entries $M_{02}=Y$, $M_{20}=-1$, $M_{24}=3/2$ in zero-based order $(++,--,+3,-3,33)$. Its undifferentiated entries at these rows are
$$
 f_{00}=f_0,\quad f_{02}=2Y/x+B,\quad
 f_{20}=1/x-Y'/Y+B/Y,\quad f_{22}=4c/x^2+k/x,\quad
 f_{24}=\tfrac32(1/x+B/Y).
$$
Consequently the $++$ row of $F\widehat A=\nu\widehat A$ is $v'=Au+B_1v$. The $++$ row of $J_1\widehat A=\lambda\widehat A$ has derivative terms $Yu''+(Y'+Y/x)u'-2cYv'/x^2$. The undifferentiated coefficients on $u,v,Z$ are $b_0$, $Y(4c/x-2cB/Y-2k)/x^2$ and $-3Y/(2x^2)$. Substitution of $v'$ gives
$$
                              Z=P_2u+zv .
$$
The $+3$ row of $F\widehat A=\nu\widehat A$ is $-u'+3Z'/2+f_{20}u+(f_{22}-\nu)v+f_{24}Z=0$. Substituting the two previous relations, the coefficient of $v$ becomes
$$
 \tfrac32(z'+z B_1)+f_{22}-\nu+f_{24}z=-G .
$$
Thus $Gv=P_3u$. Differentiate, use $v'=Au+B_1v$, and clear $G$ to obtain (448) on $u$. Every step up to this point is an identity of the five-component angular pencil. The scalar relation has radial derivative order at most four and weighted spacetime order at most five when the second-order spectral label has weight two.

For a regular separated vacuum product, $2\widetilde A_{++}/Y$ evaluated at $x=ir$ is the common radial amplitude of *all five components*. This is (S27)–(S28) of Zhao–Lyu, or the factorization (S39) of Lyu–Zhao. The interchange takes $S$ to $S-\mu$, preserves $c,\omega,k_P,k,\nu$, and sends the Carter label to $\lambda+\mu\omega^2$. Thus (448) applies to every one of the five entries after the stated angular substitutions. Theorem 9.2 gives finite-jet spanning of arbitrary vacuum metrics by these regular products and gauges at every ordinary point. The composed identity uses only the metric seven-jet and kills pure gauge. Hence it holds for every smooth vacuum perturbation and extends through the axes by continuity. This argument has no global separated-mode completeness assumption. [Interchange, (S25)–(S28)](https://arxiv.org/pdf/2611.21591) · [Scalar reconstruction, (S39)](https://arxiv.org/pdf/2612.37609) · [Finite-jet spanning](#9-a-differential-inverse-for-the-separated-scalar-potential)

### Principal symbol and uniqueness

Use the real symbol convention $\partial_a\mapsto k_a$. With $L$ as in §102, $q_g=g^{-1}(k,k)$, $d=k(\partial_w)$, the order-five principal matrix of (448) on $W$ is a nowhere-zero base multiple of
$$
                  q_g\, k(L)^2\left[\sigma_1(F)(k)+3d I/r\right].         \tag{449}
$$
Indeed $D_x+B/Y$ has symbol $i k(L)$. The leading bracket in $P_2$ equals $-(r^2+y^2)q_g$. This follows directly from the Carter inverse metric after subtracting the leading angular label $\lambda+(S-\mu)\omega^2+2k_P\omega$. Terms of order three in $P_3$ are precisely the leading terms of $\tfrac32(D_x+B/Y)P_2$. Finally $G$ has leading matrix $\sigma_1(F)+3dI/r$. These facts also verify that the total order is exactly five.

The principal matrix of $F$ on a real covector is skew-adjoint for the positive screen metric, as follows from formal self-adjointness of the real-frequency angular pencil in the round metric, including its frequency-linear multiplication term. Equivalently (S37) writes its derivative coefficients as the infinitesimal action of spatial rotations on real trace-free symmetric tensors, including the time coefficient after undoing the Fourier transform. In odd real dimension five a skew-adjoint matrix always has a kernel. Thus the real characteristic set is exactly the union $q_g=0$, $k(L)=0$ and $d=0$. In particular $dt$ is noncharacteristic: it is timelike, and $dt(\partial_w)=ab\ne0$. The system does have nonreal time roots. At an ordinary latitude take a nonzero covector in the latitude direction. It annihilates $\partial_w$, and the matrix $M$ above has rank four with a simple zero eigenvalue, as is seen from its two independent helicity chains or from the rotation representation. On the real pencil adding $\tau dt$, the last factor in (449) is invertible whenever $\tau\ne0$. Its determinant has a simple root at zero because the scalar shift has nonzero derivative $3ab/r$ and the remaining derivative is skew-adjoint on the real kernel line. It is of degree five in $\tau$. The other four roots of that factor are nonreal. Existence from unrestricted smooth Cauchy data has not been used.

For global uniqueness extend a solution with zero initial five traces by zero to the past of the initial BL slice. The first four derivatives match, so (448) holds distributionally at that slice. For any specified target radius choose $\chi(r)=\epsilon[r+\log(r-r_+)]$ with $\epsilon>0$ sufficiently small and $b(r)=\sqrt{1+(\chi(r)-\chi(r_*))^2}-1$. The conormals $dt+db$ are timelike: $g^{tr}=0$, and $\sqrt{-g^{tt}/g^{rr}}$ is bounded below at infinity and grows at least as $(r-r_+)^{-1}$ near either a simple or a double outer horizon, uniformly in latitude. This also follows from the explicit Carter inverse in §102 with $dt=dT+S\,dP+c\,dw$. Moreover $(dt+db)(\partial_w)=c$. All levels of $t+b$ are therefore analytic noncharacteristic hypersurfaces. A nonempty future support would have a first such level because $b$ is proper at the two radial ends and the angular sphere is compact. Holmgren uniqueness for the square analytic system across that level gives a contradiction. Reverse the time direction for the past. The proof covers all smooth solutions on the open exterior. [Analytic system uniqueness argument](#what-a-single-extreme-curvature-determines-in-the-time-domain) 

The symbolic check starts again with (S7)–(S11) and performs the rational change of frame, checking all three rows. The independent Taylor test integrates the full ten-data angular pencil at two primes and three continued radial geometries. Both independent radial data satisfy (448) and three derivatives of it in each example. A separate calculation compares (449) to the coordinate inverse metric. The exact-order lower bound uses the metric and flat-plane tests in §102. [Program](verify/solution/check_weyl_fifth_equation.py) · [Output](verify/solution/weyl-fifth-equation-check.txt)

## 104. Differential reconstruction of the five-dimensional curvature quotient from one extreme

**Theorem 104.** Fix either principal extreme $W$ on any five-dimensional exterior of the question. There is a real differential operator of order at most **eight on $W$**, smooth through both axes, recovering the full rank-25 corrected curvature quotient $T[h]$ of §8 for every smooth linearized vacuum metric $h$. The inverse direction $T[h]\mapsto W[h]$ is algebraic. In particular
$$
 W[h]=0\quad\Longleftrightarrow\quad
 h=\mathcal L_\xi g+\delta\mu\,\partial_\mu g+
             \delta a\,\partial_a g+\delta b\,\partial_b g,                 \tag{450}
$$
with a smooth global vector field and three real constants. The implication holds locally on balls as well. There are no support, falloff, stationarity or frequency assumptions. The result includes extremality. With (448) this gives five axis-regular components detecting exactly the permitted spacetime classes in this dimension. Their local evolution equation has the sharp order five. The order-eight upper bound concerns the reconstruction.

### An inverse without division by a separation constant

Use the notation and the angular substitutions of (448). Apply the following rows to the entire five-component section $u=YW/2$. Along a separated solution $u$ has radial slot $\widehat A_{++}(x)$ multiplied by its angular vector $A(y)$ and cyclic phase. Set
$$
 H_1=(D_x-B_1)P_3u-GAu,\qquad
 v=\frac{x^4}{24c}\left[(D_x-B_1+2/x)H_1-G'Au\right],\qquad
 Z=P_2u+zv.                                                                \tag{451}
$$
Here $A$ without an argument denotes the differential coefficient of §103. In the three radial identities there, $v'=Au+B_1v$ and $Gv=P_3u$ imply $G'v=H_1$. Differentiation once more in the indicated combination gives $(G''+2G'/x)v=24c\,v/x^4$. Thus (451) recovers the $+3$ and $33$ slots. It remains valid at a double zero of the pencil divisor. The assumption $ab=c\ne0$ enters exactly at this division.

For clarity define $\mathcal J f=Y D_x^2 f+\widehat\beta_1D_x f+(\widehat\beta_0-\lambda I)f$ on five radial slots, with entries operators acting on angular sections. The matrices are (S9)–(S11) conjugated as differential operators by $D_0=\mathrm{diag}(1,1,\sqrt{Y/2},\sqrt{Y/2},1)$, so $\mathcal J=D_0^{-1}(J_x-\lambda)D_0$. Here $J_x$ is the continued radial Carter operator before the odd-slot change, and $\lambda$ means $J_1+\mu\omega^2$ on the angular section. In slot order $(++,--,+3,-3,33)$, set
$$
 v_-=-\frac{2x^2}{3Y}[\mathcal J(u,0,v,0,Z)]_{+3},\qquad
 u_- =\frac{x^2}{Y}[\mathcal J(u,0,v,v_-,Z)]_{33}.                        \tag{452}
$$
The $+3$ equation has no $--$ term, has no derivative of $-3$, and its coefficient on $-3$ is $3Y/(2x^2)$. The $33$ equation has no derivative of $--$ and its coefficient on $--$ is $-Y/x^2$. These entries give (452) directly. Equations (451)–(452) and $u$ produce the five vectors
$$
                   \mathcal S W=(u,u_-,v,v_-,Z).
$$
Multiply the two odd slots by $i$ when using real angular tensors. Indeed $x,D_x,B,B_1,z,\omega,k_P,k$ are purely imaginary and $Y,A,G,P_2$ are real. In (452), the $+3$ residual is imaginary and the $33$ residual is real, by the coefficients just specified or their expanded form in the verification program. With these phases the target is five copies of the real rank-five angular bundle. All operators use radial scalars smooth for $r>r_+$, the angular pencil on the round tensor bundle, radial derivatives and cyclic Lie derivatives. This description is regular at the axes. Their respective orders in the sequence $u,v,Z,v_-,u_-$ are at most $0,5,6,7,8$. For the last two bounds the off-diagonal coefficients and derivatives are at most first order in spacetime, as is explicit in (S9)–(S11). On the regular separated products their values, before the real phases, are exactly $\widehat A_i(x) A_j(y)$ with the cyclic exponential. [Original pencil and interchange](https://arxiv.org/pdf/2611.21591) · [Separated metric products, (S39)](https://arxiv.org/pdf/2612.37609)

### Why these are quadratic metric observables

On every ordinary patch $\mathcal S W[h]$ is equal on vacuum to an order-two metric operator. To prove the order reduction, test its highest metric order $m>2$ on the five formal single-phase families of §9.2, made into exact finite-jet tests there. On the sheet with index $d$ in (64) the first physical metric amplitude has order $\tau^{2-2d}$ and the measured $++$ entry has order $\tau^{4-2d}$. The recovered array has a finite upper order since (451)–(452) are differential. Its first nonzero coefficient must be a simultaneous eigenvector of $M_x\otimes I$ and $I\otimes M_y$, both with eigenvalue $z_*$, by the two first-order equations for the separated product. Here $M_b$ is (66) in each coordinate, conjugated by the radial odd-slot change if appropriate. The five roots are simple and the first coordinate is cyclic for both matrices when $b_{+,x}b_{+,y}\ne0$. Hence this joint eigenspace is a line whose $++,++$ entry is nonzero. That entry equals $YW_{++}/2$. The whole array therefore has precisely its order $\tau^{4-2d}$. This reasoning takes place on a generic open null patch, so it also applies to the local amplitude expansions used in differentiating the operators.

At order $\tau^{m+2-2d}$ the five physical metric amplitudes span the physical null fiber by (66) and the invertible curvature symbol away from alignment. The top row of the operator vanishes on that fiber. It kills the off-cone gauge symbol as well, by exact gauge invariance. The polynomial Einstein-symbol division of Lemma 1.4 subtracts smooth multiples of differentiated linearized Einstein and lowers its metric order by one. The subtracted terms vanish on the tested vacuum metrics. Iteration reaches order two. The division holds in regular frames through both axes: at each step vanishing on the physical cone extends there by continuity from ordinary points, and the linear symbol splitting in a Lorentz frame has constant rank. Equivalently one can choose a smooth splitting on a ball before descending to the next order. [Five-sheet and finite-jet proof](#the-five-dimensional-separated-products-span-vacuum-jets-of-every-finite-order) · [Polynomial division and jet realization](#from-a-local-jet-to-compact-cauchy-data)

Every such quadratic metric row factors through $T$ on vacuum at ordinary points. In normal coordinates the value and first metric derivatives can be removed by a gauge jet. The curvature symbol of the remaining Hessian surjects onto algebraic curvatures, with kernel the cubic pure-gauge vector symbol by the homogeneous curvature primitive. Vacuum removes the Ricci part. The residual action of the gauge vector and its skew first derivative is the curvature orbit. In five dimensions its ordinary dimension is ten by §72, and it lies inside the ten-dimensional $\operatorname{im}\Phi_F$ of §8 by Weyl doubling. The two spaces coincide. Thus on that set $\mathcal S W=C(x)T[h]$ for a unique linear bundle map $C$ (with the real phases understood). It extends smoothly and uniquely across the axes. Indeed $j^2 h\mapsto(\delta\mathrm{Ric},T)$ has constant rank $15+25$ even there, by surjectivity of the curvature Hessian symbol and the uniform rank of $\Phi_F$. Compose any smooth right inverse with the reduced order-two rows to obtain $C$ on the $T$ summand. Vanishing on the kernel of the stacked map holds everywhere by continuity and constant rank. This also specifies $C$ by finite linear algebra on the given metric jets. [Corrected curvature quotient](#8-an-explicit-rank-25-normally-hyperbolic-system-in-five-dimensions) · [Orbit dimension](#72-curvature-gauge-orbits-and-the-order-of-a-cyclic-gauge-correction-in-every-dimension)

### Invertibility, including at an axis

Complexify the symbols and work in unreordered angular frames first. For $b=x,y$ put $e_b=k_{w0}/b$, $h=-\ell=s^2$ and consider the eigenvalue $z_*=2s$. In the order $(++,+3,33,-3,--)$ the eigenvector with first entry one is
$$
          V_b=(1,t_b,t_b^2,-t_b^3/2,t_b^4/4)^t,\qquad
          t_b=\frac{s-e_b}{b_{+,b}} .                                     \tag{453}
$$
Inserting $b_{-,b}=(e_b^2-s^2)/(2b_{+,b})$ in (66) verifies all five rows. On this sheet the output of $C$ on the physical symbol has the line of $V_x\otimes V_y$, up to the invertible frame changes already stated. Its first entry has the nonzero value fixed by $u=YW/2$. Fix generic $s,k_{w0}$ with $s^2\ne e_b^2$. The two nonzero $b_{+,b}$ may vary independently. Their partners are fixed by the product just used. Their sums prescribe $ip_b$ and their differences prescribe $B_b=-\omega_0 b^2-k_{P0}+c k_{w0}/b^2$, each with the explicit factors $\sqrt{Y_b/2}$ in (66). The determinant for the two cyclic unknowns $\omega_0,k_{P0}$ is $x^2-y^2\ne0$. The product relation is precisely the null equation (65), so these are genuine complex null-symbol tests. One can either take complex local ODE data from the outset or continue the algebraic symbol equality from the generic real null patch. Independent variation in (453) gives all 25 Laurent monomials with degrees $0,\ldots,4$ in the two variables. Their evaluation spans the target. This proves the isomorphism at ordinary points.

For the limit at $y=|a|$ or $|b|$, fix an azimuthal meridian, $r>r_+$ and $s,k_{w0}$ still avoiding $s^2=e_b^2$ at the limit. Keep any prescribed nonzero $t_x,t_y$ fixed and obtain the same momenta as above for each nearby ordinary point. The radial quantities have finite limits. In the latitude variable $\sqrt{Y_y}p_y$ and $B_y/\sqrt{Y_y}$ have finite limits, so $B_y=O(\sqrt{Y_y})$. Solving the two cyclic equations leaves $\omega_0,k_{P0}$ bounded. Near the $\phi$ axis (S5) now gives $m_\phi=O(\sqrt{Y_y})$; near the other it gives the same for $m_\psi$. The coefficients divided by $\sqrt{Y_y}$ have limits, since the formulas are analytic in the meridional distance. These are exactly the bounded covector components in the regular meridional orthonormal frame, including the rescaled shrinking rotation. The polar frames themselves have nonsingular limiting frames along this fixed meridian, as also follows from (S1), (S34)–(S35). Moreover
$$
       k(L)=-B_x/Y_x-ip_x=-b_{+,x}/\sqrt{Y_x/2}\ne0
$$
in the phase convention of (65). The physical metric amplitude giving any prescribed bounded angular $W$-symbol can therefore be chosen bounded with a limit. Explicitly in a principal screen, use the symmetric products of $E_i^\flat-[k(E_i)/k(L)]L^\flat$ with trace-free coefficients, and divide the desired extreme tensor by the nonzero curvature factor proportional to $k(L)^2$. These tensors are transverse to $k$ and have the desired physical curvature. Set the angular tensor equal to the vector in (453), with its first coordinate scaled to give $u_{++}=1$. It is the same normalized polarization as the one on the ordinary highest sheet because the curvature symbol there is invertible.

Taking the limit of the **order-two** symbol identity therefore puts all the same products (453) in the range of $C$ at the axis. The limiting frame changes are invertible and independent of the two free parameters. Choosing five distinct nonzero values of each gives a product of two nonsingular Vandermonde evaluations. This proves rank 25 through both axes. Undoing complexification gives an isomorphism of the real bundles since the map with the indicated phases is real. Thus $C^{-1}\mathcal S$ gives the smooth differential recovery in the theorem. Finally, §82 [not included] identifies the unrestricted kernel of $T$; the extreme is an algebraic projection of $T$. This proves (450), and time–azimuth reversal gives the other principal direction. Kernel proof [not included: #82-the-kernel-of-all-quadratic-curvature-measurements-in-every-dimension]

The independent ten-data ODE test at two primes recovers all five radial slots and their first four derivatives, including at $G=G'=0$ and at zero frequency. It also checks all coefficients in the last two equations against the original pencil, and the highest-sheet eigenvector and 25 product evaluations by symbolic or exact rational arithmetic. The December 25 targeted arXiv query returned no records. [Verification program](verify/solution/check_extreme_reconstruction.py) · [Recorded output](verify/solution/extreme-reconstruction-check.txt) · Search record [not included: ../sources/single-extreme-reconstruction-search.xml]


*[Omitted from this document: solution.md lines 211–1171: §§105–121 (not claimed; see Part I, §I.0).]*


## II.2 Supporting results of §1 used by the core

*[solution.md, lines 1172–1217: the introduction of §1, the statement of Theorem 1 and its subsection "The screen symbol and its norm", which contains (1)]*

## 1. Obstructions to master wave equations from curvature

Let $g$ be an asymptotically flat Myers–Perry exterior with the spins in the question, $d=D-2\ge3$, and $\ell$ either principal null direction, smoothly scaled on a patch. Write $W_\ell h=\delta C_{\ell i\ell j}$, with the variation of the frame included, as a section of the symmetric trace-free screen bundle $S_\ell$. Fixing a scale for $\ell$ trivializes its boost weight on the patch. This is the gauge-invariant extreme curvature used by Durkee and Reall. [arXiv:1009.0015, §§3, 5–6](https://arxiv.org/pdf/1009.0015)

**Theorem 1.** Let $P:S_\ell\to E$ be any smooth linear differential operator of order $m$, where $E$ is any finite-rank real or complex vector bundle. Suppose $P W_\ell h$ satisfies a homogeneous second-order system with principal symbol $c(x)g^{-1}(k,k)I_E$, $c(x)\ne0$, for vacuum perturbations. Then, componentwise,

$$
             \sigma_m(P)(x,k)=g^{-1}(k,k)\,b_{m-2}(x,k).
$$

For $m<2$ this says that the symbol is zero. The conclusion holds on the exterior, including the axes in regular frames. It is local and requires no symmetry of the coefficients of $P$ or the system.

In particular there is no nonzero operator of order at most **two** on $W_\ell h$ giving such a system. There is also no nonzero operator of **any** order on $W_\ell h$ tangential to any fixed smooth foliation of positive codimension. This includes differentiation along $r=\mathrm{const}$, such as time and all azimuthal directions. More generally, the symbol obstruction applies to a variable made directly from $h$ whose leading symbol on physical null polarizations factors as $\sigma_m(P)\sigma_2(W_\ell)$, even with additional lower-order metric terms.

The theorem extends the obstruction for $W_\ell h$ itself to differential transforms, including rectangular or singular projections of the curvature. Its hypothesis on the symbol in the conclusion matters. If the top symbol of $P$ already contains the wave symbol, lower physical orders can carry information. Other components of the curvature can also enter the leading symbol of a different variable.

### The screen symbol and its norm

Use metric duality between null covectors $k$ and null vectors $k^\sharp$. The physical polarization space is

$$
 S_k=\operatorname{Sym}^2_0(k^\perp/\langle k^\sharp\rangle)^* .
$$

For real $k\ne0$ this has a positive metric and real dimension $d(d+1)/2-1=D(D-3)/2$. Indeed the harmonic-gauge amplitude satisfies $k^a(h_{ab}-g_{ab}\operatorname{tr}h/2)=0$. Modulo $k_{(a}v_{b)}$ it has a unique representative supported on a chosen Euclidean screen and trace-free there. This follows in a null frame by using the gauge freedom to set the components containing the *supplementary* null vector to zero. The harmonic constraint then removes the $k^\sharp$ components and the screen trace. Parallel transport along a null geodesic preserves the quotient and its metric.

Let $e_i$ be an orthonormal screen for $\ell$. In the second-derivative part of the linearized Riemann tensor put

$$
 B_i=k(\ell)e_i-k(e_i)\ell .
$$

Then $B_i\in k^\perp$, $g(B_i,B_j)=k(\ell)^2\delta_{ij}$, and on $A\in S_k$

$$
       w(k)A:=\sigma_2(W_\ell)(k)A=-\tfrac12 A(B_i,B_j).
$$

An overall curvature-convention sign is immaterial. The Ricci symbol is zero on the physical amplitudes, and the variation of the frame has differential order zero. For $k(\ell)\ne0$, the $B_i/k(\ell)$ project to an orthonormal basis of the input screen. Thus $w(k)$ is invertible there and, writing the adjoint with the two screen metrics,

$$
                      w(k)w(k)^*=\tfrac14 k(\ell)^4 I_{S_\ell}. \tag{1}
$$

Both the positivity for real rays and the polynomial factor in (1) will be used.

*[solution.md, lines 1218–1241: the first part of the subsection "A necessary transport equation on real rays", which constructs the exact geometric-optics probes used in the proof of Lemma 1.4]*

### A necessary transport equation on real rays

Divide the proposed system by $c(x)$. Its first-order terms define a connection $\nabla^E$ by completing the normally hyperbolic operator to a connection wave operator plus an endomorphism. In a frame the correction to a given connection is one half the coefficient of the first-order difference, with the derivative index lowered by $g$. No metric compatibility of $\nabla^E$ is required.

For a real eikonal $\phi$ let $k=d\phi$, $v=k^\sharp$. In trace-reversed harmonic gauge the reduced vacuum equation has the connection wave operator of the background plus a zeroth-order curvature action. Inserting $e^{i\phi/\epsilon}(A+O(\epsilon))$ gives

$$
        2\nabla_v A+(\operatorname{div}v) A=0
$$

on the physical screen. The same expansion for the output has leading amplitude $t(x,k)A$, where $t=pw$ and $p=\sigma_m(P)$, up to a constant power of $i$. Its transport equation uses $\nabla^E$ and the same scalar divergence. Lower-order amplitudes do not enter at this order because $g^{-1}(k,k)=0$. Subtraction gives covariant constancy of $t$ as a map from the transported screen to $E$ along the null geodesic flow $H$ (Hamiltonian $g^{-1}(k,k)/2$).

Here this test can use **exact vacuum perturbations** with arbitrary physical leading polarization. For detail, let $K\xi=\mathcal L_\xi g$. Gauge invariance gives $W_\ell K=0$, so $K^*W_\ell^*=0$. Use the spacetime volume and the metric pairing on symmetric tensors to take formal adjoints. The source $s_\epsilon=\epsilon W_\ell^*(f e^{i\phi/\epsilon})$, with $f$ compactly supported in a small tube upstream of the test point, is divergence-free. Apply the retarded propagator of the reduced tensor wave operator to $s_\epsilon$ in the *trace-reversed* variable. On a Ricci-flat background the divergence of this reduced operator is the vector wave operator applied to the divergence, by the linearized Bianchi identity. The retarded solution therefore satisfies the harmonic constraint exactly. In the source-free test region its inverse trace reversal solves the vacuum equations. Using retarded minus advanced on a globally hyperbolic domain gives a homogeneous, spacelike-compact perturbation with the same field just to the future of the source.

To see freedom of the polarization, choose a caustic-free eikonal tube about any test ray with $k(\ell)\ne0$. The order $\epsilon^{-1}$ source drives the first transport equation. Pair its amplitude with any screen TT test tensor. Trace reversal acts trivially in this pairing, and the result, up to a nonzero constant, is the pairing of $f$ with $w(k)$ of the test tensor. By (1) this map surjects onto the physical amplitudes. One can prescribe the transported integrand along the ray to be any parallel polarization times a bump of nonzero integral, including the scalar integrating factor. A smooth transverse cutoff gives the stated compact source. The expansion for the retarded solution follows by solving successive inhomogeneous transport equations with zero past data. On a shorter tube before a caustic this gives a residual arbitrarily small in any prescribed $C^s$ norm by taking sufficiently many terms (each derivative of the phase costs at most one power of $\epsilon^{-1}$). The zero-data wave estimate or continuous dependence on the source bounds the error on compact time slabs. One may carry the amplitudes on a tube with transverse compact support and cut them off in time *after* the test slab. Thus only ordinary real phases and finite-order error estimates enter this transport test. The wave Cauchy and Green operator results used here are in Bär, Ginoux and Pfäffle. [arXiv:0806.1036, §§3.2–3.4](https://arxiv.org/pdf/0806.1036)

For clarity, these probes are available on the open Myers–Perry exterior itself. In the Boyer–Lindquist notation $U,V,M$ of (E.7)–(E.13) in the review, a rank-one inverse of the time–azimuth block gives $g^{tt}=-1-2MV/[U(V-2M)]<0$ and $g_{rr}=U/(V-2M)$. The radial shift vanishes. For a causal curve parametrized by $t$ this gives

$$
 \left|\frac{dr}{dt}\right|\le
 \frac{V-2M}{\sqrt{U(V-2M)+2MV}}.
$$

The right side is bounded at infinity and is $O(r-r_+)$ at the horizon, also for a multiple root. A curve cannot reach either end in finite $t$. On a compact radial annulus its spatial speed relative to a smooth spatial metric is bounded by the lapse and shift, uniformly on the compact angular sphere. A finite-$t$ endpoint there is extendible. Thus the $t$-slices are Cauchy and the spacelike-compact propagator construction applies. [Frolov–Krtouš–Kubizňák, App. E.2](https://arxiv.org/pdf/1705.05482)

*[Omitted from this document: solution.md lines 1242–1460: the rest of the proof of Theorem 1 (equation (2) onwards) and Theorems 1.1a–1.3. Theorem 1 is stated above for its equation (1); its order-three consequence in §102 is not claimed.]*

*[solution.md, lines 1461–1486: the subsection "From a local jet to compact Cauchy data" (Lemma 1.4), complete]*

### From a local jet to compact Cauchy data

**Lemma 1.4.** At any point of the open exterior in the question, the finite metric jet of any local linearized vacuum solution can be realized by a smooth global linearized vacuum solution with spacelike-compact support. More strongly, an order-$m$ jet is so realizable if and only if the linearized Ricci tensor and all its derivatives through order $m-2$ vanish on it. This assertion imposes no frequency or gauge condition on the global realization.

Here is the required polynomial exactness argument. In a Lorentz frame at a point let $S^{ab}(k)$ be a homogeneous symmetric degree-$m$ symbol row which kills the pure-gauge symbol and all physical amplitudes on real null covectors. Thus $S^{ab}k_a=0$ identically. Write $v=k^\sharp$, $Q=g(v,v)$, and
$$
           B=S-\frac{\operatorname{tr}S}{D-2}g^{-1}.
$$
For a nonzero real null $v$, $S$ belongs to $\operatorname{Sym}^2 v^\perp$. Its screen part is a multiple of the identity, since the row kills the physical trace-free amplitudes. Its trace fixes that multiple to $\operatorname{tr}S/(D-2)$. Hence $B=v\otimes w+w\otimes v$ on the cone for a unique vector $w$ there. The trace subtraction is needed even though $S$ is divergence-free.

A polynomial $w$ modulo $Q$ can be chosen with degree $m-1$. To see this, work in $\mathbb C[v^0,\ldots,v^{D-1}]/(Q)$. In the chart $v^j\ne0$ the formula is
$$
              w^i=\frac{2v^j B^{ij}-v^i B^{jj}}{2(v^j)^2}.
$$
Use first $j=0$, then $j=1$, with $v^0$ timelike and $v^1$ spacelike. The expressions agree on their common real null patch, hence in the fraction field of the quadric. Indeed a polynomial vanishing on this real patch vanishes on the real cone by analyticity in a real null chart and homogeneity on the other time sheet, and division by $Q$ in $v^0$ gives zero remainder at both real roots. In the quadric ring $(v^0)$ is prime because its quotient is the polynomial ring in $D-1$ variables modulo their irreducible sum of squares. Also $v^1\notin(v^0)$. If the two expressions are $A/(v^0)^2=A'/(v^1)^2$, this prime property twice gives $(v^0)^2\mid A$. This proves polynomiality. Lifting from the homogeneous quotient gives
$$
              B=Q b+v\otimes w+w\otimes v
$$
as an ambient polynomial identity, with $b$ of degree $m-2$. Terms of negative polynomial degree are zero.

Let $G(k)$ be the principal symbol of the linearized Einstein tensor, using the metric pairing on symmetric tensors. It is self-adjoint, kills $v\otimes w+w\otimes v$, and satisfies $2G(k) B=-Q S$. These identities follow by substituting in $2\delta\operatorname{Ric}(k)h=k\otimes d+d\otimes k-Qh$ with $d_b=k^a h_{ab}-k_b\operatorname{tr}(h)/2$, followed by trace reversal. Thus $S=-2G(k)b$. The row is a polynomial combination of the Einstein equations, equivalently of the linearized Ricci equations. This works at any differential order. In a smooth local orthonormal frame the polynomial maps involved are fixed maps of finite-dimensional coefficient spaces, so a fixed linear right inverse on the image preserves smooth base dependence when needed.

Now take a linear functional on order-$m$ metric jets at a fixed point which kills every global spacelike-compact vacuum solution. Compactly supported gauge transformations give the pure-gauge principal test. The exact geometric-optics probes constructed for (1) give the physical null test by evaluating the highest jet at this point. The omitted principal direction follows by continuity. Subtract from the functional the combination of order $m-2$ derivatives of the linearized Ricci tensor just obtained. The remainder has lower order and still kills all global spacelike-compact vacuum solutions. Induction gives a linear combination of evaluations of the Ricci equations and their derivatives for the original functional. It therefore also kills every local vacuum jet. The annihilator of the global jets is precisely the span of these Ricci equation rows. Finite-dimensional duality therefore identifies the global jets with the entire kernel of those rows, including all local solution jets. Complexification or restriction to real data gives the corresponding statement in either case.

This supplies an exact pointwise test for any specified order-$m$ candidate $T_0$. Fix a smooth reference connection on its output. On metric jets of order $m+2$, form the matrix with rows $T_0,\nabla T_0$ and all derivatives of $\delta\operatorname{Ric}$ through order $m$. Appending $\Box T_0$ preserves its rank if and only if first- and zeroth-order output coefficients can give the desired wave identity at the point on every spacelike-compact perturbation. Constant rank on a patch makes pointwise solvability smooth, by a nonvanishing minor and the usual local vector bundle splittings. Gauge invariance, the number of rows and the global kernel condition on $T_0$ are independent requirements. This test is used below with four solution columns which already exhibit a rank increase.


*[Omitted from this document: solution.md lines 1487–1544: Theorem 1.4a and Proposition 1.5.]*

*[solution.md, line 1545 and lines 1549–1554: the heading of the subsection containing Theorem 1.6 and its paragraph "Algebraic gauge conditions", which defines the corrected curvature S[h] that §102 calls "the corrected covariant Riemann ... as in §1.6"]*

### Which curvature weights a five-dimensional master system must mix

*[Omitted from this document: solution.md lines 1546–1548: the statement of Theorem 1.6 (not used).]*

**Algebraic gauge conditions.** Write $S[h]$ for the corrected curvature in (20) [not included], before the contraction with a coefficient,
$$
 S_{abcd}=\delta R_{abcd}-\tfrac12
  (h_a{}^eR_{ebcd}+h_b{}^eR_{aecd}+h_c{}^eR_{abed}+h_d{}^eR_{abce}).
$$
Its Ricci trace is exactly $\delta\operatorname{Ric}_{bd}$ on the Ricci-flat background. On a pure gauge it equals $\nabla_\xi R+f\cdot R$, where $f_{ab}=\nabla_{[a}\xi_{b]}$ acts on the four slots as in (20) [not included]. An invariant of order at most two whose principal rows use a weight set $B$ must equal a smooth coefficient times those components of $S$, modulo a linearized Ricci contraction. For detail, first represent its principal symbol this way by the second-jet factorization and null sectional-curvature argument in Theorem 1.2 [not included]. A residual of order at most one could still occur. On gauges with $h=\nabla h=0$ at the point, arbitrary $(\xi,f)$ are available by the Killing-jet prescription following (20) [not included]. Thus the coefficients must already annihilate the projected orbit $(\nabla_\xi R+f\cdot R)_B$. The resulting combination of $S$ is exactly gauge invariant. The residual of order at most one is then gauge invariant and vanishes by Theorem 1.2 [not included].

*[Omitted from this document: solution.md lines 1555–1622: the rest of the proof of Theorem 1.6 and Theorem 1.7.]*

*[solution.md, lines 1623–1655: the subsection "What a single extreme curvature determines in the time domain" (Theorem 1.8), complete]*

### What a single extreme curvature determines in the time domain

**Theorem 1.8.** Let $h$ be a smooth solution of the linearized vacuum equations on a Myers–Perry exterior in the question, in any $D\ge5$. Fix either principal null direction. If $W_\ell h=0$ throughout the exterior and $h$ is pure gauge on a nonempty open subset, then $h=\mathcal L_\xi g$ on the entire exterior for one smooth vector field $\xi$. In particular the single extreme, with exactly $D(D-3)/2$ real components, is injective modulo gauge on spacelike-compact vacuum perturbations. More generally, two vacuum perturbations with the same extreme which are gauge-equivalent on any open set are globally gauge-equivalent. This establishes a kernel property for the specified class. The wave obstruction in Theorem 1 still applies, and decay alone need not supply an open set of agreement.

**Local gauges.** The metric and the principal null line are real analytic in regular exterior charts, including at the axes, by the Cartesian Kerr–Schild formula above [not included]. An analytic nonzero section of the line and an analytic screen frame suffice locally. On a connected simply connected subregion, any smooth tensor that is locally a Lie derivative everywhere is a single Lie derivative. Indeed the sheaf of local Killing fields there is the constant sheaf of global Killing fields. Each Killing germ extends uniquely on a connected simply connected analytic semi-Riemannian manifold by the monodromy theorem for finite-type analytic metric structures. Differences of local gauge generators on overlaps are thus locally constant in one vector space. Continuing the local choices along a path by subtracting these differences is independent of a deformation of that path with fixed endpoints, by subdividing the deformation into small coordinate patches. Simple connectivity glues the choices to a global generator. This argument applies to a coordinate ball and also to the whole exterior, whose topology is $\mathbb R^2\times S^{D-2}$. [Herrera, Javaloyes and Piccione, Theorem 3.8 and its finite-type application](https://arxiv.org/pdf/1507.03635) · [Frolov, Krtouš and Kubizňák, App. E.2–E.3](https://arxiv.org/pdf/1705.05482)

Let $F$ be the relatively closed set of points at which $h$ is not locally pure gauge. In an analytic coordinate chart, suppose an open Euclidean ball disjoint from $F$ touches $F$ at an interior chart point $x$. Write $k$ for its nonzero normal covector at $x$, identified using the chart Euclidean metric. We show that $k$ is proportional to $\ell^\flat(x)$.

Choose an analytic Gaussian time coordinate with timelike geodesic vector $X=\partial_s$ transverse to the sphere at $x$. This can be done by taking a small analytic spacelike slice with normal $X(x)$, where $k(X)\ne0$, and applying the normal exponential map. The choice of time orientation can put the ball on the side $s<\psi(z)$ locally. Obtain a generator of $h$ on the ball by the preceding gluing argument. In a cylinder crossing the sphere impose synchronous gauge $u_{s\mu}=0$ on $u=h-\mathcal L_\xi g$. On a slice $s=s_0$ wholly inside the ball in this cylinder, use the existing generator as initial data. In Gaussian coordinates the equations for the covariant components of $\xi$ are
$$
  2\partial_s\xi_s=h_{ss},\qquad
  \partial_s\xi_j=h_{sj}-\partial_j\xi_s+2\Gamma^i_{sj}\xi_i .
$$
First integrate the scalar equation, then the tangential linear ODE. The result is smooth for smooth $h$. ODE uniqueness makes it agree with the generator up to the sphere on the ball side, so $u$ is zero there. Both $\delta\mathrm{Ric}(u)$ and $W_\ell u$ are zero everywhere in the cylinder.

**Noncharacteristic normals.** On the remaining symmetric components $u_{ij}$ consider the analytic second-order system $P=(\delta\mathrm{Ric},W_\ell)$. For $g^{-1}(k,k)\ne0$ the Ricci symbol kernel consists of $k\otimes v+v\otimes k$, directly from the symbol in Lemma 1.4. For real null $k$ the Ricci kernel modulo these gauges is the physical screen. Unless $k$ is proportional to $\ell^\flat$, $k(\ell)\ne0$ and (1) is invertible on that screen. In both cases the synchronous condition removes all residual symbol gauge. Indeed $(k\otimes v+v\otimes k)(X,\cdot)=0$ with $k(X)\ne0$ first gives $v(X)=0$ and then $v=0$. Thus $P(k)$ is injective at every such normal. Take the formal transpose with positive identity matrices in these analytic component frames. The square system $P^tP$ has invertible order-four symbol at $k$. Holmgren uniqueness across the analytic sphere makes $u$ zero on a neighborhood of $x$, contradicting $x\in F$.

For precision, the classical noncharacteristic uniqueness argument applies here to a square **system**. Flatten the analytic sphere to $t=0$ with the solution zero at $t<0$. Set $s=t+|z|^2$; the conormal at the touching point is unchanged. In a sufficiently small cylinder solve the square equation for its highest pure $s$ derivative. All jets through order three of the unknown then form a system $\partial_s U=A^j\partial_j U+B U$ with analytic coefficients, since every order-four jet other than that pure derivative contains a tangential derivative. For small $s\ge0$, the support in each horizontal slice is in $|z|\le\sqrt{s}$. The adjoint first-order system has analytic local solutions with terminal data $e^{\lambda\cdot z}e_i$ at $s=\sigma$, by the analytic Cauchy–Kowalevski theorem. Treating $\sigma,\lambda$ near zero as analytic parameters gives a common neighborhood, by first replacing $s$ by $s-\sigma$. Integration by parts in $z$ makes the pairing with $U$ constant in $s$, with value zero at $s=0$. Thus all exponential moments of each component of $U(\sigma,\cdot)$ vanish near $\lambda=0$. A compactly supported smooth function with all moments zero vanishes, by polynomial approximation on a compact box. This proves the needed uniqueness for smooth solutions with analytic coefficients. [Laurent and Léautaud, §1.2.4 on Holmgren–John uniqueness](https://arxiv.org/pdf/2307.02155)

**Propagation of the closed set.** Let $Y$ be any smooth local vector field in $\ker\ell^\flat$. Its flow in both directions preserves $F$. To see this, restrict to a small coordinate neighborhood around a point of $F$. Along an integral curve $x(t)$ starting there, let $d(t)$ be its Euclidean distance to $F$ in a larger closed coordinate ball. For small times each nearest point $y$ is interior. At $d>0$ the ball centered at $x(t)$ of radius $d$ is disjoint from $F$ and tangent at $y$, so $(x(t)-y)\cdot Y(y)=0$ by the normal test above. Holding $y$ as a trial nearest point at $t+\delta$ gives
$$
 D^+ d^2(t)\le 2(x(t)-y)\cdot Y(x(t))\le 2\operatorname{Lip}(Y)d^2(t).
$$
This also holds at $d=0$ by taking $y=x(t)$. The squared distance along the curve is locally Lipschitz, so Grönwall gives $d=0$. Apply the same argument to $-Y$. This uses no regular-boundary assumption on $F$.

The hyperplanes $\ker\ell^\flat$ and their first brackets span the tangent space at **every** exterior point. In the Kerr–Schild coordinates $X=(rI+A)N$, put $\alpha=d\tau+N\cdot dX$. On two lifts of $w,z\in N^\perp$ with $dr=0$, choose $d\tau$ so that each lift lies in $\ker\alpha$. Their pairing with $d\alpha$ is
$$
          w\cdot(rI+A)z-z\cdot(rI+A)w=2w\cdot A z .
$$
This cannot vanish for all $w,z\in N^\perp$. Otherwise $A(N^\perp)\subset\langle N\rangle$ and $\operatorname{rank} A\le2$, whereas the spins give at least two nonzero rotation planes. This proof includes the axes. Time–azimuth reversal gives the other principal line. Choose horizontal fields $Y,Z$ with $\alpha([Y,Z])=-d\alpha(Y,Z)\ne0$ at the point. The flow of $(\Phi^Y_s)_*Z$ preserves $F$ as it is a conjugate of horizontal flows. For some arbitrarily small $s$ this field is transverse to $\ker\alpha$ at the point, since its derivative at zero is $\pm[Y,Z]$. Together with a horizontal frame its successive flows map a neighborhood of zero onto a neighborhood of the point by the inverse function theorem. Every point of $F$ is therefore interior. The exterior is connected, and the given open set of pure gauge makes $F$ proper; hence $F$ is empty. The global gluing argument finishes the proof. A spacelike-compact support has nonempty open complement since an exterior Cauchy slice is noncompact.

The analytic assumption concerns the background and the measured operator; the perturbation and its gauge need only be smooth. The twist hypothesis has content. In flat space with constant $\ell=\partial_t+\partial_z$, a transverse trace-free plane wave with profile $f(t-z)$ has $W_\ell=0$ and opposite extreme proportional to $f''$. A smooth nonzero bump gives an open set of vanishing and a perturbation with nonzero curvature elsewhere. The exact symbol checks in `check_kernel.py` independently form the Ricci and extreme components and check both the transverse and aligned ranks in dimensions five through nine. Dias and Reall treat the kernel for generalized Schwarzschild backgrounds by harmonic decomposition. The proof here uses the twist of the rotating congruence and open-set agreement. [Dias and Reall, §§1, 3–5](https://arxiv.org/pdf/1301.7068)


*[Omitted from this document: solution.md lines 1656–3311: the rest of §1 and §§2–4.]*


## II.3 The Carter coframe and the Weyl doubling identity of §5

*[solution.md, line 3312 (heading of §5), line 3353, lines 3357–3361 and the first sentence of line 3362]*

## 5. A full-rank five-dimensional curvature symbol and its transport obstruction

*[Omitted from this document: solution.md lines 3313–3352: Theorem 5 and the first part of its proof (not used).]*

Use the five-dimensional Weyl doubling identity. In a real Carter orthonormal coframe the Weyl tensor is a nonzero scalar times the Weyl projection of $F\otimes F$, for a real two-form with Lorentzian and spatial blocks of magnitudes $r$ and $y$. Explicitly one can take $F=r\,dr\wedge A+y\,dy\wedge B$, with $A,B$ below. This follows by differentiating the aligned potential $A/(r^2+y^2)$ and using the tensor doubling formula. Pairwise antisymmetrization of its first two terms gives a nonzero multiple of $F_{ab}F_{cd}-F_{[ab}F_{cd]}$; the rest are traces. [Chawla and Keeler, (2.3), (3.22)–(3.24)](https://arxiv.org/pdf/2209.09275)

*[Omitted from this document: solution.md lines 3354–3356: a paragraph of the proof of Theorem 5 on observer chirality (not used).]*

Put $\Sigma=r^2+y^2$, $c=ab$, $s_0=a^2+b^2$, $X=r^2+s_0+c^2/r^2-\mu$, $Y=s_0-y^2-c^2/y^2$, $f=\sqrt{X/\Sigma}$ and $h_0=\sqrt{Y/\Sigma}$. Work in the interior Carter chart, choosing $y>0$ between the two spin magnitudes. With $A=d\tau+y^2dP$, $B=d\tau-r^2dP$, the orthonormal coframe in order $0,1,2,3,4$ is
$$
 fA,\quad dr/f,\quad dy/h_0,\quad h_0 B,\quad
 ry\,[dQ-c(A/r^2+B/y^2)/\Sigma].
$$
Denote its dual by $e_i$.

*[Omitted from this document: the rest of solution.md line 3362 and lines 3363–3490: the rest of the proof of Theorem 5 and §§6–7 (not used).]*


## II.4 The corrected curvature quotient T of §8, and Theorem 8.4

*[solution.md, line 3491 (heading of §8) and lines 3495–3545: the definition of T, its gauge behavior and the constant-rank jet map with (36)]*

## 8. An explicit rank-25 normally hyperbolic system in five dimensions

*[Omitted from this document: solution.md lines 3492–3494: the statement of Theorem 8 (a rank-25 normally hyperbolic system for T). It is not claimed here; only the definition of T and the rank statements below are used.]*

**The variable.** Use the Weyl doubling identity of §5 and define $\mathcal W(F)$ to be the Weyl projection of $F\otimes F$. Write $\Phi_F(B)=\left.\partial_e\mathcal W(F+eB)\right|_{e=0}$. Locally $C=\lambda\mathcal W(F)$ with $\lambda\ne0$ and $F=r\,dr\wedge A+y\,dy\wedge B_{\rm Carter}$. The line of $F$ extends through the axes, since the aligned field is a nowhere zero multiple of the exterior derivative of the stationary Killing one-form. Its nonzero block magnitudes are proportional to $r$ and $y$. Define
$$
       E=\{\text{algebraic Weyl tensors}\}/\operatorname{im}\Phi_F,qquad
       T[h]=[\operatorname{Weyl}(S[h])],
$$
where $S$ is the corrected covariant curvature of Theorem 1.6. The quotient depends only on the line of $F$. To check its rank, use the timelike Carter observer $e_0$. The spatial two-form $F$ has nonzero projections in both chiralities, since its spatial part is a nonzero simple two-form. For a chiral projection $b$ of this spatial part, the spatial trace-free chiral block of $\Phi_F(B)$ is a nonzero constant times $(b\odot b_B)_0$. The four-form and metric traces in the Weyl projection give only scalar diagonal blocks. For the metric traces this follows by diagonalizing the spatial symmetric trace tensor: each self-dual pair of complementary two-planes then has the same total trace. If $\Phi_F(B)=0$, the rank-at-most-two matrix $b\odot b_B$ cannot be a nonzero scalar matrix, and $b\ne0$ forces $b_B=0$. Using both signs kills the spatial $B$. The time–space block now gives columns $(\iota_{e_0}B)^\sharp b_j$ up to a common-vector trace $J_jz$ as in §5. It forces the electric $B$ to vanish as well. Hence $\Phi_F$ embeds the ten-dimensional space of two-forms and $\operatorname{rank}E=35-10=25$. The Carter timelike vector and rotation planes have regular local orthonormal representatives at the axes; equivalently the two block magnitudes have strictly positive continuous limits. A positive analytic ambient bundle metric identifies the quotient with an analytic complement.

Under a pure gauge, $S$ is the covariant derivative of $C$ along $\xi$ plus a Lorentz action on $C$. Differentiating $C=\lambda\mathcal W(F)$ shows that the result lies in $\operatorname{im}\Phi_F$, including the derivative of $\lambda$. The same argument in a varied orthonormal frame applies to all variations of the three Myers–Perry parameters. Thus all these perturbations give $T=0$. Conversely the extreme projection vanishes on every $\Phi_F(B)$: $F(\ell,e_i)=0$ for the aligned field, the four-form term vanishes, and the metric traces have zero trace-free extreme projection. Both extremes can be read algebraically from $T$. Theorems 4 [not included] and 1.8 prove the claimed kernels.

**A constant-rank jet map.** Fix analytic connections and define
$$
 \mathcal L:J^3(\operatorname{Sym}^2T^*M)\longrightarrow
     J^1(\operatorname{Sym}^2T^*M)\oplus J^1 E,qquad
 h\longmapsto(\delta\mathrm{Ric},\nabla\delta\mathrm{Ric},T,\nabla^E T).
$$
The notation on the right evaluates the four listed tensors at a point. We prove that $\mathcal L$ has rank **210 at every exterior point**. Its input dimension is $15\binom{8}{3}=840$.

First a uniform lower bound is needed, since a generic upper bound alone would not give regular coefficients at the axes. In normal coordinates, for a metric perturbation with lower jets through degree two zero, the cubic homogeneous jet gives curvature derivative and Ricci derivative spaces of dimensions 175 and 70. The rank 175 is bounded above by subtracting the 350 independent homogeneous quartic gauge jets from the 525 cubic metric jets. No nonzero homogeneous quartic vector is a flat Killing field. The Ricci derivative has 75 entries and the five independent contracted Bianchi identities. The integer leading-symbol matrices in `check_square_bianchi.py` attain both bounds; they have nonzero minors modulo 1009. These are the same orthonormal-frame matrices at every point. The vacuum curvature-derivative image thus has dimension $175-70=105$. Quadratic metric jets attain arbitrary algebraic curvature, for example by the quadratic term of the normal coordinate formula $h_{ab}=-R_{acbd}x^cx^d/3$ with this curvature convention. Its cubic jet can be zero at a normal-coordinate point with $h=dh=0$. This gives arbitrary Ricci values and, on vacuum jets, arbitrary values of $T$. In particular the Ricci first-jet part has rank $15+70=85$.

In this 105-dimensional homogeneous vacuum derivative space, a jet invisible to the derivative of $T$ has $\delta\nabla_i C=\Phi_F(B_i)$ for five two-forms $B_i$. The differential Bianchi identity imposes
$$
     \Phi_F(B_i)_{jk lm}+\Phi_F(B_j)_{ki lm}+\Phi_F(B_k)_{ij lm}=0
       \qquad(i<j<k,\ l<m). \tag{36}
$$
In a real canonical frame scale $F$ to $e^1\wedge e^0+t e^2\wedge e^3$, $t=y/r>0$, with orientation conventions absorbed in the basis. The $100\times50$ matrix of (36) has rank at least 45 for **all** $t>0$. Here are details of a short symbolic certificate. With $S=F^t\eta B+B^t\eta F$, $R=\operatorname{tr}(\eta S)$ and $\eta=\mathrm{diag}(-1,1,1,1,1)$ the rows use
$$
\begin{split}
 12\Phi_F(B)_{abcd}={}&4[2(F_{ab}B_{cd}+B_{ab}F_{cd})+
 F_{ac}B_{bd}+B_{ac}F_{bd}-F_{ad}B_{bc}-B_{ad}F_{bc}]\\
 &-4(\eta_{ac}S_{bd}-\eta_{ad}S_{bc}-\eta_{bc}S_{ad}+\eta_{bd}S_{ac})
 +R(\eta_{ac}\eta_{bd}-\eta_{ad}\eta_{bc}).
\end{split}
$$
In lexicographic triple/pair rows and derivative/pair columns the nonzero pattern has eight disjoint column blocks. Their row/column sizes and selected determinants, up to nonzero real constants, are
$$
\begin{array}{c|c|l}
 (12,7)&6&t(t^2+1)(t^2+4)\\
 (12,7)&6&t(t^2+1)\\
 (12,7)&6&t^2(t^2+1)(4t^2+7)\\
 (12,4)&3&t\\
 (16,6)&6&t(t^2+1)^2\\
 (12,6)&6&t(t^2+1)^2\\
 (12,6)&6&t(t^2+1)^2\\
 (12,7)&6&(t^2+1)(t^2+2)(t^2+4).
\end{array}
$$
The middle column is the minor size. The script finds the blocks by connected support, selects rows and columns at $t=2$, then evaluates the chosen determinants over $\mathbb Z[t]$. Thus the unmeasured subspace in the 105-dimensional image is at most five-dimensional. Together with the 25 value rows and the Ricci first jets this gives $\operatorname{rank}\mathcal L\ge85+25+100=210$.

For the upper bound and the equation, in a Carter chart take the map $G_3$ sending the vector-field jet through order four and three parameter variations to the metric jet through order three. Its image is contained in $\ker\mathcal L$. All entries of $G_3$ are rational in $r,y,S=a^2+b^2,c=ab,\mu$. The parameter columns differentiate the Carter metric at fixed coordinates in $S,c,\mu$, which are independent parameters for unequal nonzero spin magnitudes. At $(a,b,\mu,r,y)=(2,1,12,4,3/2)$ the $840\times633$ matrix has a verified minor of order **630** modulo 1009. The 630 pure-gauge columns alone have rank 627, and the three parameter columns increase this by three. Indeed the gauge columns are just the Taylor coefficients of $\xi^i\partial_i g_{ab}+g_{ib}\partial_a\xi^i+g_{ai}\partial_b\xi^i$ on monomial vectors through degree four. The second unequal-spin sample gives the same ranks. The program `check_curvature_closure.py` verifies both minor inverses and checks that the parameter and gauge columns are killed by the measured jets.

The first nonzero minor makes $\operatorname{rank}G_3\ge630$ on a dense open set of the **joint** parameter and chart domain. There $\operatorname{im}G_3=\ker\mathcal L$, because their dimensions are bounded on opposite sides by $840-210=630$. The vanishing of the $(210+1)$-minors of $\mathcal L$ extends by continuity, in regular local frames, through exceptional parameter values and axes. The independent bound from (36) persists there, giving constant rank. Every extremal exterior point with $r>r_+$ is a limit of ordinary nonextremal exterior points. This argument does not assume a coordinate minor is nonzero at a rotation axis. The script `check_cartesian_axis.py` independently computes the metric, Papapetrou form, Weyl-square tangent, gauge and parameter jets in regular Cartesian Kerr–Schild coordinates on each of the two axes of the first black hole. On both axes it finds ranks 627, 630 and 210 and expresses all 25 wave rows in the 410 old fourth-jet rows modulo 1009. The analytic constant-rank argument covers the full axes and parameter domain.

*[Omitted from this document: solution.md lines 3546–3705: the wave coefficients (37) of Theorem 8, the rank-21 system, the binary-quartic obstruction and the first-jet compression (not claimed).]*

*[solution.md, lines 3706–3765: the subsection "Local rigidity of the five-dimensional doubled curvature" (Theorem 8.4), complete]*

### Local rigidity of the five-dimensional doubled curvature

**Theorem 8.4.** On a five-dimensional Myers–Perry exterior with distinct nonzero spin magnitudes, let $h$ be *any smooth vacuum perturbation*. The rank-25 curvature $T[h]$ of Theorem 8 vanishes identically if and only if
$$
             h=\mathcal L_\xi g+\alpha_1\partial_\mu g
                         +\alpha_2\partial_{a}g+\alpha_3\partial_{b}g
$$
for a global smooth $\xi$ and three real **constants**. The conclusion also holds for the rank-21 and the equivariant rank-23 master fields. There is no asymptotic or horizon boundary condition. Locally the same classification holds on any simply connected coordinate ball on which $T[h]=0$. On a general domain the assertion about gauge generators is local. This theorem classifies the kernel of the *joint* 25 curvature classes. The null-end condition in Theorem 4 [not included] concerns one extreme by itself.

**Recognizing the three parameters at a point.** In the Carter coframe of §5 write $\Sigma=r^2+y^2$, $S=a^2+b^2$, $c=ab$, $m=\sqrt\mu$. With the square convention used for (36), the background is
$$
 C=-6\mathcal W(\widehat F),\qquad
 \widehat F=\frac{\sqrt\mu}{\Sigma^{3/2}}
               (r\,dr\wedge A+y\,dy\wedge B).
$$
The square and its spinor factors are given in (3.11) of Chawla and Keeler. To fix its normalization in these tensor conventions, one can divide the coordinate component $R_{rQrQ}$ by the same component of the projected square of $F=r\,dr\wedge A+y\,dy\wedge B$. It gives $-6\mu/\Sigma^3$, identically in all five parameters and coordinates. The symbolic component calculation is in `check_local_rigidity.py`. Since $\Phi_{\widehat F}$ is injective, the two-form square root is locally a smooth function of the squared tensor on the image, up to sign. Uniqueness up to sign also follows by squaring the corresponding quadratic polynomials in the spinor representation. The following scalar constructions only have to be differentiated along actual families of doubled metrics, including pullbacks. [Chawla and Keeler, (3.11)](https://arxiv.org/pdf/2209.09275)

Let $u,v$ be the squared magnitudes of the Lorentzian and Euclidean two-plane blocks of $\widehat F$. Thus $u=m^2r^2/\Sigma^3$, $v=m^2y^2/\Sigma^3$. Scalar functions of curvature give the positive quantities
$$
 R^2=\frac{u}{(u+v)^{3/2}}=\frac{r^2}{m},\qquad
 Y_0^2=\frac{v}{(u+v)^{3/2}}=\frac{y^2}{m}.
$$
The unit one-form $\chi$ dual to the spacelike kernel line of $\widehat F$ is determined up to sign. In the Carter chart it equals
$$
 \chi=ry\,dQ-\frac{c}{ry}[d\tau+(y^2-r^2)dP].
$$
The squared coefficient of $d\chi$ on the unit area form of the Lorentzian block is independent of orientations. Its value is $[2c/(r^2 y)]^2$. For example evaluate $d\chi(e_1,e_0)$ using the frame in §5 and $\chi(e_0)=\chi(e_1)=0$. Consequently the following are intrinsic scalar functions of the metric three-jet on this family.
$$
 q_r=|dR|^2=\frac{X}{m\Sigma},\qquad q_y=|dY_0|^2=\frac{Y}{m\Sigma},
 \qquad d=\frac{R^4Y_0^2}{4}[d\chi(e_1,e_0)]^2=\frac{c^2}{m^3}.
$$
Here $Y=S-y^2-c^2/y^2$ and $X=r^2+S+c^2/r^2-\mu$. Put $s=R^2+Y_0^2$. The inverse formulas are
$$
 m=\frac{s}{(q_r-q_y)s-d(R^{-2}+Y_0^{-2})+1},\qquad
 c^2=m^3d,\qquad S=m^2(q_y s+Y_0^2/m+d/Y_0^2).
$$
The denominator of the first fraction is $s/m>0$. In particular these three parameter scalar fields are constant on the spacetime. Their differentials in the space of parameters are independent because $a,b\ne0$ and $a^2\ne b^2$. The Jacobian of $(R^2,Y_0^2,q_r,q_y,d)$ in $(r,y,S,c,m)$ is $-8cry/[m^8(r^2+y^2)]$. This also proves directly that a metric three-jet distinguishes the three parameter variations from gauge.

**Third and fourth jets.** Write $D_j$ for the map from vector jets $J^{j+1}TM$ to metric jets $J^j$ given by $\xi\mapsto\mathcal L_\xi g$. Work first on the ordinary interior chart. If $D_3z=0$, the associated formal Killing jet preserves the curvature scalars $R,Y_0$ and their first derivatives. Its vector part is therefore cyclic. Subtract a constant combination of the three cyclic Killing fields to make that part zero. The remaining first derivative is a skew map stabilizing $\widehat F$, so it belongs to the boost of the $01$ plane and the rotation of the $23$ plane. Both must vanish since it fixes $dR,dY_0$, which are nonzero respectively in those planes. The higher derivatives of a Killing jet are determined by its value and skew derivative because differentiating the Killing equation and commuting two derivatives gives $\nabla\nabla\xi$ in terms of curvature times $\xi$ and the first derivative of $\mathcal L_\xi g$. Differentiating twice more gives the assertion through order four. Thus $\ker D_3$ consists exactly of the three actual Killing jets. If $D_3z$ plus a combination of the parameter jets vanishes, the three intrinsic parameter formulas force the coefficients of that combination to vanish. It follows for **every** allowed black hole that the gauge-plus-parameter image in $J^3$ has rank $630-3+3=630$ on the interior. By Theorem 8 it equals the entire invisible third-jet space.

For a homogeneous fourth-order metric jet (all lower jets zero), let the Ricci and $T$ variations vanish through order two. Then the two-derivative Weyl variations have the form $\Phi_F(B_{ij})$ with symmetric derivative indices $i,j$ and $B_{ij}$ two-forms. Differentiate (36) once at principal order. If its original $100\times50$ matrix is partitioned into five ten-column blocks $A_i$, the new equations are $\sum_i A_i B_{ij}=0$ for every $j$. On the 150 unknown entries $B_{ij}=B_{ji}$ they have a $150$-row minor invertible modulo 1009 at $y/r=3/8$. The program constructs the $500\times150$ matrix and checks its selected inverse. As its entries are linear in $y/r$ up to common scale, the full-column rank holds outside the finitely many roots of a fixed nonzero polynomial. Every open exterior patch contains ordinary points with such a ratio, for **each** fixed black hole.

At these points all $B_{ij}$ vanish. The entire homogeneous two-derivative curvature is zero. A quartic homogeneous metric polynomial with zero linearized flat curvature is a homogeneous quintic symmetrized gradient. For detail, the curl of its linearized flat connection vanishes, making that connection the gradient of a matrix, and symmetry of its two lower connection slots makes it the Hessian of a vector. Both polynomial primitives can be chosen homogeneous by radial integration. After subtracting the vector's Lie derivative the linearized connection is zero, hence the metric polynomial has all first derivatives zero and vanishes. The 630 homogeneous quintic vector polynomials are independent under this map. Thus in the 1,050 homogeneous fourth metric coordinates the invisible space has precisely dimension 630. Together with the third-jet bound, the invisible full four-jets have dimension at most $630+630=1260$. Gauge and constant parameter jets realize this number because all 630 invisible third jets lift and the 630 homogeneous gauge jets are independent. This proves equality without assuming formal metric solutions extend to exact solutions. Actual $h$ automatically satisfies these finite-jet conditions.

**Why the parameters are constant and the gauge jet integrates.** On a small contractible ordinary patch with the full-column minor just used, choose smooth $Z(x)\in J^4TM$ and $\alpha(x)\in\mathbb R^3$ solving
$$
       j^3 h=D_3 Z+\sum_l\alpha_l j^3 h_l,\qquad
       h_l=\partial_{p_l}g
$$
by a constant-rank right inverse on the image. At each point choose a fifth vector jet matching $j^4 h$ with constant parameters there. Its coefficients $\alpha$ are the same by third-jet uniqueness. Its truncated vector jet can be made exactly $Z$ by subtracting jets of cyclic Killing fields. Differentiate the displayed third-jet identity in coordinate direction $i$ and subtract the corresponding derivative given by this fifth jet. Derivatives of the background coefficients cancel, leaving $D_3$ of the difference of vector jets plus $\sum_l(\partial_i\alpha_l)j^3h_l=0$. Third-jet uniqueness gives $\partial_i\alpha_l=0$. The vector-jet discrepancy is a combination of the three Killing jets. In particular, writing $Z_\beta$ for the vector derivative coordinates and $K_l$ for the cyclic Killing fields, there are smooth coefficients $b_i^l$ with
$$
               \partial_i Z_\beta=Z_{\beta+i}
                      +\sum_l b_i^l\partial^\beta K_l,qquad |\beta|\le3 .
$$
Smoothness follows already at $\beta=0$ from independence of the $K_l$. Commuting $\partial_i,\partial_j$ on $Z_0$ and using the equation at $|\beta|=1$ gives $\sum_l(\partial_i b_j^l-\partial_j b_i^l)K_l=0$. Each one-form is closed. Take local primitives and subtract their multiples of the Killing jets from $Z$. The resulting zero-jet is an actual gauge generator with the prescribed first jet. The metric equation at order zero now gives $h=\mathcal L_\xi g+\sum_l\alpha_l h_l$ on a nonempty open set.

Choose the parameter variations globally in regular Cartesian coordinates. Changing this identification on an interior chart changes them by Lie derivatives. Subtract the three constants found on the open set from the given solution throughout the exterior. Its extreme curvature vanishes everywhere, since $T$ and each parameter variation have zero extreme, and it is pure gauge on that open set. Theorem 1.8 extends the gauge to the whole exterior. Its proof uses only local propagation to extend local gauge on a connected domain and simple connectivity for a single global generator, so it also applies on a coordinate ball. Conversely the square identity makes each of the listed variations invisible. This completes the proof of Theorem 8.4.

In addition to the all-parameter intrinsic scalar calculation and the prolonged Bianchi minor, `check_local_rigidity.py` constructs the **full** four-jet matrix at both ordinary sample metrics, including all lower-order curvature terms. In 1,890 coordinates its rank is 630, including homogeneous fourth-jet rank 420. Every one of its 840 rows annihilates all three independently differentiated parameter jets. These modular tests are checks of the local calculation. The continuation through exceptional ratios and axes is the uniqueness argument above.


*[Omitted from this document: solution.md lines 3766–3991: the rest of §8 (rank-20 waves and order-two obstructions, not claimed).]*


## II.5 The separated products of §9 and Theorem 9.2

*[solution.md, line 3992 (heading of §9), lines 3998–4011 (notation, (54), (55)) and lines 4051–4059 ((60))]*

## 9. A differential inverse for the separated scalar potential

*[Omitted from this document: solution.md lines 3993–3997: the statement of Theorem 9 (a differential inverse for the scalar potential, not used).]*

### Inverting each curvature factor

Use the notation $x=x_u$, $X=X_u(x)$, $K=K(x)$, $P=P(x^2)$ of the source. Explicitly, $T(x)=\prod_{i=1}^p(x^2-a_i^2)$, $X=T-\delta_{un}(-1)^p\mu(ix)^{1+\delta}$ and $K=T[\omega+\sum_i a_i m_i/(x^2-a_i^2)]$. Put $\alpha=s+\sigma$, $\beta=s\sigma$, $v=x^2-\alpha x+\beta$ and $\chi=v(x)v(-x)$. In these coordinates $P(x^2)$ has leading term $\lambda_1x^{2p-2}$. The exact scalar equation is
$$
 X\Psi''+\left[X'-X(\delta/x+\chi'/\chi)\right]\Psi'
 +\left[P-K^2/X+\frac{4(x^2+\beta)X-2\alpha(x^2-\beta)K}{\chi}\right]\Psi=0.
 \tag{54}
$$
Regular means $\alpha\beta(\alpha^2-4\beta)\ne0$, $X\chi\ne0$ on the patch, and the polarization conditions hold. The following single-coordinate identity actually needs only (54). Define $D_x=\partial_x+K/X$ and $\mathcal T_x=(vD_x^2-v'D_x+2)/v^2$. For a radial coordinate $x=-ir$ and a latitude $z$, the source obtains
$$
 F[h[Z]]:=-2\,\delta C(N_x,N_z,N_x,N_z)/(x-z)^2
                =\mathcal T_x\mathcal T_z Z . \tag{55}
$$
The $D$ operators in this formula act on Fourier amplitudes with the common phase suppressed. The component on the left kills every pure gauge because contraction of the background curvature with either three of these alternating null legs and any fourth vector vanishes, as does the derivative of the identically zero background component. This remains true when the perturbation has arbitrary Fourier content.

*[Omitted from this document: solution.md lines 4012–4050: the proof of Theorem 9, (56)–(59) (not used).]*

### A single metric operator in five dimensions

Set $a=a_1$, $b=a_2$, $k_P=am_1+bm_2-(a^2+b^2)\omega$ and $k_w=bm_1+am_2-ab\omega$. The first two rows of the source's polarization matrix give
$$
 \alpha=\frac{\lambda_1+3+\nu^2/4}{3\omega},\qquad
 \beta=\frac{2k_P-\nu k_w+(\lambda_1+\nu^2)\alpha/3}{2\omega},
 \qquad P(x^2)=\lambda_1x^2+k_w^2+2ab\nu . \tag{60}
$$
These formulas also hold at a repeated regular root and at $\nu=0$. They use only $\omega\ne0$. In particular, the coefficients in (59) [not included] are polynomials in the labels after multiplication by $\omega^7$. Here is the bound before making any reduction by the spectral quintic.

*[Omitted from this document: solution.md lines 4060–4106: the rest of the five-dimensional operator of Theorem 9, and Theorem 9.1 with (61)–(63) (not used).]*

*[solution.md, lines 4107–4158: the subsection "The five-dimensional separated products span vacuum jets of every finite order" (Theorem 9.2), complete]*

### The five-dimensional separated products span vacuum jets of every finite order

**Theorem 9.2.** Fix a point off the axes on any five-dimensional exterior in the problem. For every finite $j$, the complex $j$-jets of the regular, nonzero-frequency separated scalar reconstructions, together with pure-gauge jets, linearly span the $j$-jets of **all** local linearized vacuum solutions. One may use locally defined radial and latitude factors, real frequencies and integral azimuthal labels. Real and imaginary parts give the real assertion. In particular, any finite-order gauge-invariant differential identity on all these products holds on every smooth vacuum perturbation. If its coefficients extend smoothly to the axes, the identity extends there by continuity. This finite-jet conclusion imposes no angular or horizon boundary conditions on the testing products. It does not assert an expansion of a single perturbation on an open set.

**A common eikonal on the five sheets.** Write $t=1/\tau$ for the inverse large parameter in this proof only. Scale the Fourier labels by $\tau$, and put $\lambda_1=\tau^2\ell$. Denote the unscaled cyclic combinations by $\omega_0,k_{P0},k_{w0}$ and the corresponding polynomial by $K_0$. The quintic for the metric symmetry eigenvalue in (60) is
$$
 H=\nu(\nu^2+4\lambda_1+12)(\nu^2+\lambda_1)
       -6\omega k_w(7\nu^2+4\lambda_1+12)+72\omega(k_P\nu+2ab\omega).
$$
At $\nu=\tau z$, its leading polynomial $\tau^{-5}H$ is
$z(z^2+\ell)(z^2+4\ell)$. For generic labels its five roots $z_*$ are simple and give analytic branches $z(t)$. The next coefficient of the polynomial in $t$ is $-6\omega_0 k_{w0}(7z^2+4\ell)$. At $z_*=0$, $\nu\to6\omega_0 k_{w0}/\ell$. At $z_*^2=-4\ell$, $z'(0)=-6\omega_0 k_{w0}/\ell$. Formula (60) and $\beta\nu=\alpha k_w-2ab$ now give, for each single-coordinate argument $b_0$, the following limits of the kernel polynomial. Here $d$ records its growth order.
$$
 \begin{array}{c|c|c}
 z_* &d&\displaystyle\lim_{\tau\to\infty}\tau^{-d}v(b_0)\\ \hline
 0 & 2&\ell^2/(18\omega_0^2)\\
 z_*^2=-\ell &1&[\ell/(4\omega_0)](k_{w0}/z_*-b_0)\\
 z_*^2=-4\ell &0&(b_0-2k_{w0}/z_*)^2
 \end{array}                                                        \tag{64}
$$
Use generic labels with $\ell\omega_0k_{w0}\ne0$. Regularity of the finite-$\tau$ branches is an open algebraic condition. For each fixed pair of nonzero unequal spins this locus is proper. Indeed the three relations (60) and $\alpha k_w-\beta\nu=2ab$ solve for $\lambda_1,k_P,k_w$ with free parameters $\alpha,\beta,\nu,\omega$ wherever $\alpha\ne0$. Either $\beta=0$ or $\alpha^2=4\beta$ leaves at most three free parameters. At $\alpha=0$ one has $\beta\nu=-2ab$, and only $\omega,\nu,k_w$ are free. These families cannot dominate the four-dimensional spectral base. The scaled family with free unscaled labels meets its complement, and a nonidentically zero polynomial in $\tau$ excludes at most finitely many values on any such generic scaling line.

Use the ingoing choice $x=ir$ and $y$ the positive latitude. The radial $X$ is even in five dimensions. Both separated momenta $p_b$ for $b=x,y$ satisfy
$$
          p_b^2=\frac{(\ell b^2+k_{w0}^2)X_b-K_0(b)^2}{X_b^2}.
          \tag{65}
$$
Indeed $P/\tau^2\to\ell b^2+k_{w0}^2$ on every sheet, and (64) shows that the $\chi$-dependent part of the potential is $O(\tau)$ on an ordinary patch with both limits $v(\pm b)/\tau^d$ nonzero. The leading scalar ODE gives (65). Conversely, substituting a real null covector into the Carter inverse metric gives exactly the same value
$[X_b p_b^2+K_0(b)^2/X_b-k_{w0}^2]/b^2$ at $x$ and $y$. This follows also by summing the two separated principal terms with their inverse-metric weights $C_b=-1/[b^2(b^2-b_{\rm other}^2)]$, including the unpaired contribution. Thus (65) with the two independent signs locally parametrizes generic real null covectors. The radial covector component in the complex coordinate $x=ir$ is $p_x=-ip_r$. Nonzero transverse momenta, $\ell b^2+k_{w0}^2\ne0$, and nonalignment with the principal null direction exclude only proper algebraic subsets. The map from the null cone to the three cyclic labels and $\ell$ is dominant, as is immediate over the complex numbers by solving (65). The real null patch is Zariski dense.

Take the local separated phase $\Phi$ with these momenta and the scaled Fourier labels. On each sheet the scalar factors have a formal single-phase solution with leading amplitude nonzero at the chosen point. For explicit construction insert $\Psi'/\Psi=i\tau p_b+\sum_{j\ge0}a_j(b)\tau^{-j}$ in (54). At each subsequent order the new coefficient has multiplier $2i p_b\ne0$. This determines it algebraically from the earlier coefficients and their derivatives; normalizing at the base point gives the amplitude with leading value one. The coefficients are smooth locally, and all quantities in the reconstruction have expansions bounded above in powers of $\tau$. One may use half powers when choosing $s,\sigma$ individually. If only finitely many orders are wanted, use the truncated logarithmic slope as initial derivative for the **exact** separated ODE. Repeated differentiation of that ODE gives the prescribed asymptotic jets to any requested finite accuracy order, by starting with sufficiently many terms. The coefficients and finitely many of their coordinate derivatives have bounded polynomial growth in $\tau$. No asymptotic estimate over an unbounded radial interval is needed.

The ingoing component is $\Omega_{++}=Y\mathcal T_x\mathcal T_y Z/4$, where $Y=-X_0(y)/y^2>0$. By (64) its leading coefficient has order $\tau^{4-2d}$ and is nonzero. Each transformed factor has leading value $(ip_b+K_0(b)/X_b)^2/\lim(\tau^{-d}v(b))$ relative to $\tau^{2-d}\Psi$. The excluded zero of its numerator would give $\ell b^2+k_{w0}^2=0$ by (65). [Weyl component and quintic, Supplemental Material §V](https://arxiv.org/pdf/2612.37609)

**The other four components.** The first-order angular operator on the extreme curvature obeys $F\Omega=\nu\Omega$ on these metrics. In the component order $(++,+3,33,-3,--)$ its leading action on $e^{i\tau\Phi}$, after division by $\tau$, is
$$
 M=\begin{pmatrix}
 2e&2b_+&0&0&0\\-b_-&e&3b_+/2&0&0\\
 0&-2b_-&0&-2b_+&0\\0&0&3b_-/2&-e&-b_+\\
 0&0&0&2b_-&-2e
 \end{pmatrix},
 \quad e=k_{w0}/y,\quad
 b_\pm=\sqrt{Y/2}\,[ip_y\pm W_y/Y],\quad W_y=-K_0(y)/y^2 .
 \tag{66}
$$
Its characteristic polynomial is $z(z^2-h)(z^2-4h)$ with $h=e^2-2b_+b_-=-\ell$ by (65). For the first coordinate row $c$, stack $c,cM,\ldots,cM^4$. Its determinant is $-216b_+^{10}$ by the successive upper diagonals. In particular every eigenvector has a nonzero first coordinate at a generic real covector. If any term of the full $\Omega$ had order higher than the stated $++$ order on this patch, its leading column would be an eigenvector with zero first coordinate. Starting at the finite upper bound on the series and descending rules this out everywhere on the patch. At order $\tau^{4-2d}$ the five sheets therefore give nonzero eigenvectors of (66) with five different eigenvalues. They span the full extreme-curvature fiber. [Angular matrices, Supplemental Material §II](https://arxiv.org/pdf/2611.21591)

**Passing to the metric jets.** In the formal metric expansion impose a temporal gauge order by order using a fixed timelike vector $n$. The leading gauge action on $n^a h_{ab}$ is invertible on gauge vector amplitudes because $k(n)\ne0$, where $k=d\Phi$. Thus any finite number of terms can be gauged to have zero contraction with $n$. A top metric coefficient in this gauge solving the Einstein symbol is determined by its physical class, since no nonzero pure-gauge symbol has zero contraction with $n$. The extreme-curvature symbol on that class is invertible whenever $k$ is not aligned, by (1). Gauge invariance then shows, descending from the finite top order as above, that the metric on each sheet has its first physical coefficient at order $\tau^{2-2d}$. Its extreme symbol is exactly the eigenvector obtained in (66). This reasoning only uses finitely many gauge jets for any prescribed test.

Let a linear functional on metric $j$-jets at the point vanish on the separated products and all gauges. Evaluate it on the five normalized expansions and divide by $\tau^{j+2-2d}$ on the corresponding sheets. Its principal row vanishes on all five physical amplitudes at $k$. To retain integral azimuthal numbers, restrict the unscaled azimuthal labels to rationals, and take $\tau$ along positive integer multiples of their denominators. These tests remain dense in the real null patch by (65) and the genericity just established. Polynomial continuation gives the physical null-symbol test on the full cone. The polynomial Einstein-symbol division in Lemma 1.4 now subtracts a linear combination of differentiated linearized Einstein equations to lower the order by one. The remainder still vanishes on the same products and gauges. Induction and finite-dimensional duality prove the asserted jet spanning. The same argument works at extremality by the continuity in the mass of the local symmetry and curvature formulas. No projection on global angular eigenfunctions has entered.

The verification checks the two independent derivations of the five leading eigenvalues, the cyclic determinant of (66), the shifted root coefficients in (64) and the actual leading terms of both original separated ODEs with $a=2,b=1,\mu=12$, $\omega_0=k_{w0}=1$, $k_{P0}=-4/3$, $\ell=-1$, $r=4$, $y=3/2$. The unscaled azimuthal labels there are $13/9,7/9$. [Verification program](verify/solution/check_separated_helicities.py) · [Recorded output](verify/solution/separated-helicities-check.txt)


*[Omitted from this document: solution.md lines 4159–4370: the rest of §9 (not used).]*


## II.6 The axis-regular angular frame of §10

*[solution.md, line 4371 (heading of §10) and lines 4377–4381]*

## 10. Global angular completeness in arbitrary dimension

*[Omitted from this document: solution.md lines 4372–4376: Theorem 10 and Corollary 10.1 (angular completeness, not claimed).]*

### The angular operators in a smooth sphere frame

Use the radiation formula for $J_j$ in the November source. It evaluates the zero-mass Cartesian operator $\mathcal S_j^{(0)}$ on $\varrho^{-d/2}\iota A(u,\Theta)$, multiplies by $\varrho^{d/2}$, takes the limit at fixed $u=t-\varrho$, and projects to the transverse trace-free tensor. Here $X=\varrho\Theta$ in spatial $\mathbb R^{d+1}$, $\iota$ embeds a sphere tensor with zero time and normal entries, and the projection $\Pi$ is its adjoint for the ambient Lorentz tensor pairing and the positive round pairing. All formulas below use the November Carter normalization $c_j=-1/(D-2j-1)!$. Sign or scalar normalizations of the commuting generators only relabel the joint spaces. [Zhao–Lyu, Supplemental Material §VI, flat metric lift and radiation formula](https://arxiv.org/pdf/2611.21591)

This frame also identifies smoothness on a finite radial sphere. In the affine Kerr–Schild coordinates of §4 [not included], $X=rN+A_0N$ with $A_0$ the constant spatial spin matrix. On each fixed radial sphere the ray label $N$ is a smooth spherical coordinate in the intrinsic sense, including at an axis. Along the ray it is constant. A representative $(0,w)$, $w\perp N$, in the real screen modulo $L$ has its Euclidean inner product, since the Kerr–Schild correction vanishes on $L^\perp$. For constant $w$ along the ray this representative is parallel: every term in the connection difference contracted with $L$ and $(0,w)$ vanishes by $L^2=L\cdot w=0$, flat affine geodesy, and $L^a\partial_b L_a=0$. The transverse components of the paired frame in the source are parallel along $L$ as well. Consequently the change of transverse frame from the limiting direction sphere to a finite sphere is the same change on the screen quotient. The finite-radius azimuth shifts of the Cartesian direction preserve the collapsing circles. This gives a smooth identification with $\mathrm{Sym}^2_0 T^*S^d$ throughout. One can equivalently pull the resulting angular operators back in this frame. [Cartesian Myers–Perry metric and principal tensor, App. E, especially (E.29)–(E.32)](https://arxiv.org/pdf/1705.05482)

*[Omitted from this document: solution.md lines 4382–8803: the rest of §10 and §§11–71.]*


## II.7 Curvature gauge orbits: §72

*[solution.md, lines 8804–8809, 8811–8847 and 8852–8855: §72 without its part 3 (cyclic gauge corrections)]*

## 72. Curvature gauge orbits and the order of a cyclic gauge correction in every dimension

Write $D=2n+\epsilon$ with $\epsilon=0,1$. On a dense open subset of **each** exterior in the question the following statements hold, for all spin parameters including extremality.

1. Of the $w=(D+2)(D+1)D(D-3)/12$ independent vacuum Weyl components, exactly $\binom D2$ are tangent to changes of point and orthonormal frame. Consequently there are exactly $w-\binom D2$ independent scalar linear gauge-invariant values on vacuum metric two-jets. They can be taken as the components of a single corrected curvature quotient. In dimensions five, six and seven the counts are 25, 69 and 147.
2. The kernel of the prolonged gauge map $j^{l+1}v\mapsto j^l(\mathcal L_vg)$ has dimension $D$ for $l=2$. At $l=3$ it consists exactly of the jets of the $D-n$ cyclic Killing fields. These dimensions count jets of the generators, including their values.

*[Omitted from this document: solution.md line 8810: part 3 of the statement of §72 (the order of a cyclic gauge correction, not used).]*


### Recovering the ordinary coordinates from curvature

Use the complex orthonormal canonical frame with two-plane indices $i=1,\ldots,n$, ordinary coordinates $x_i$, and the additional line $0$ in odd dimension. Use $z=x_n$ for the continued radial coordinate. On the physical slice this coordinate is imaginary. Up to a fixed nonzero mass normalization, the part of the curvature-generating function that contributes to the Riemann tensor is
$$
 V=\frac{z^{1-\epsilon}}{\prod_{i<n}(x_i^2-z^2)}.
 \tag{344}
$$
Indeed the sum $Q_T$ of the canonical metric coefficients, with the odd-dimensional shift of (3.3) in the source, is a constant plus (344) for the zero cosmological constant and vanishing NUT charges of this problem. Formula (344) gives the **exact** curvature at finite radius. The rotation parameters restrict the real coordinate ranges. Denote partial derivatives by $V_i,V_{ii}$. In the notation of the curvature two-forms, put
$$
 D_i=-V_{ii}/2,\qquad
 A_{ij}=-\frac{x_iV_i-x_jV_j}{2(x_i^2-x_j^2)},\qquad
 B_{ij}=-\frac{x_jV_i-x_iV_j}{2(x_i^2-x_j^2)}.                     \tag{345}
$$
The sectional curvature of plane $i$ is $D_i$. In a mixed pair of planes the same real-index sectional coefficient is $A_{ij}$, and their oriented area bivectors pair to $2B_{ij}$. In odd dimension the sectional curvature with the extra line is $T_i=-V_i/(2x_i)$. These are the curvature formulas of Hamamoto, Houri, Oota and Yasui, Eqs. (2.6), (2.18)–(2.21), (3.3)–(3.5) and (3.10)–(3.12). [Curvature two-forms](https://arxiv.org/pdf/hep-th/0611285) · [Canonical geometry and real section](https://arxiv.org/pdf/1705.05482)

The connected frame stabilizer of $W$ is the torus of independent plane rotations after complexification. To prove the upper bound, form $H_a{}^b=W_{acde}W^{bcde}$. The explicit curvature is invariant under the plane rotations, so $H$ is scalar on each plane and on the extra line. Its eigenvalues distinguish those blocks at generic coordinates. For a direct proof use real values of the complex canonical variables with the auxiliary Euclidean frame and take $x_i\to z\ne0$ for one angular index with all other squares distinct. Writing $s=x_i-z$, $V$ has a simple pole with nonzero residue and $V_{ii},V_{nn}$ have third-order poles. The contributions of $D_i^2,D_n^2$ to the corresponding entries of $H$ are sums of real squares with positive coefficients after fixing the mass normalization real. Each curvature entry with any spectator index is at most $O(s^{-2})$ by (345) and the formula for $T_i$. Each active eigenvalue therefore has a pole of order six, while a spectator eigenvalue has pole order at most four. With at least two angular indices, varying the active one distinguishes every pair, including the extra line. In $D=5$ the only pair this argument does not distinguish is the angular and radial pair. With $x=x_1$ and the normalization in (344) its eigenvalue difference is $2(D_1^2-D_2^2)+2(T_1^2-T_2^2)=16(x^2+z^2)/(x^2-z^2)^5$. Distinct eigenvalues hold on a dense open subset of each physical ordinary patch since the independent real coordinates, including $z/i$, give a totally real slice of full dimension. Any infinitesimal stabilizer of $W$ has to preserve these nondegenerate planes and the extra line. This proves the stated stabilizer, of real Lie dimension $n$.

On the distinct-block locus the sectional coefficients and the squared oriented area pairings in (345) are local frame invariants. For instance each two-plane is the spectral subspace of $H$ enclosed by a small contour about its isolated eigenvalue. Its projector extends smoothly as a two-dimensional cluster even under a variation splitting that eigenvalue. The trace of sectional curvature on two projected planes gives their mixed coefficient up to a fixed factor. Local orientations can also be used for the signed pairings. Put $u_i=x_i/z$ for $i<n$. For two angular indices direct differentiation gives
$$
 A_{ij}=-\frac{Vz^2}{(x_i^2-z^2)(x_j^2-z^2)},\qquad
 \frac{B_{ij}}{A_{ij}}=u_i u_j,\qquad
 D_i=-\frac{V(3x_i^2+z^2)}{(x_i^2-z^2)^2}.                               \tag{346}
$$
With at least three angular indices all $u_i^2$ follow locally from the pair products. With exactly two angular indices use their product and $D_1/D_2$. At fixed generic product $u_1u_2=c$ the latter is
$$
 \frac{(3u_1^2+1)(u_2^2-1)^2}{(u_1^2-1)^2(3u_2^2+1)} .
$$
It has a pole at $u_1=1$ and hence has nonzero derivative generically on this curve. For $D=5$ use $D_1/T_1=-(3u_1^2+1)/(u_1^2-1)$. Thus there are $n-1$ independent shape derivatives. Every nonzero sectional coefficient scales with degree $1-D$ under simultaneous scaling of the $x_i$. Its scale derivative gives one more independent coordinate. This establishes full transverse rank $n$ of the Weyl orbit map using algebraic scalar functions of the curvature alone. Orientation choices and local choices of the scale root do not affect this rank.

### The prolonged Killing maps

In a local orthonormal frame a gauge variation of the corrected Weyl tensor is $\nabla_v W+F\cdot W$ with $F=\nabla_{[a}v_{b]}$ up to the choice of sign for the frame action. Its image is the sum of the frame orbit and the ordinary $n$ coordinate derivatives of the frame components of $W$. Changing how the frame is transported changes the second summand by the first. Time and the cyclic azimuths supply no further directions. The frame orbit has dimension $\binom D2-n$ and the transverse derivatives have rank $n$ modulo that orbit by (346). This proves the claimed dimension $\binom D2$.

At a point one can first set $h,\nabla h$ to zero by a gauge, leaving $v,F$ free. Indeed the symmetric part of the first derivative fixes $h$, and the second derivatives of $v$ fix the first derivatives of $h$ by the first prolongation of the Killing equation. At the next order the only obstruction to removing a quadratic metric jet is its linearized Riemann tensor. One way to see this is to differentiate the flat Christoffel formula at the origin in normal coordinates. Vanishing of the linearized curvature makes the Christoffel variation the Hessian of a homogeneous cubic vector by two applications of the polynomial Poincaré lemma, and subtracting that gauge removes the quadratic term. Higher homogeneous Killing terms are zero. On vacuum jets curvature is Weyl; all Weyl values occur by the normal-coordinate quadratic realization and the jet argument of §1. It follows that taking the corrected Weyl tensor modulo the computed orbit gives all the independent order-two rows and gives actual locally smooth invariants by constant rank. The residual Killing two-jet condition on the initial data $v,F$ is exactly that their displayed curvature variation vanish. Its $D$-dimensional kernel is spanned by the $D-n$ genuine cyclic Killing jets and the $n$ vertical plane rotations with $v=0$. The third derivatives of $v$ in this statement are uniquely fixed by those initial data.

At the next prolongation, subtract genuine Killing jets so that $v=0$. The remaining $F$ must preserve both $W$ and $\nabla W$ since the metric variation has zero three-jet. It therefore fixes the differentials of all the curvature scalars just used. These span the $dx_i$. Each $dx_i$ is nonzero in its respective two-plane on the ordinary patch. An infinitesimal plane rotation that fixes it is zero, also in the radial Lorentzian plane. Hence $F=0$. Higher derivatives of a Killing jet with zero initial value and skew derivative are uniquely zero by Killing transport. The actual Killing jets realize the other inclusion. [Killing transport and the compatibility complex](https://arxiv.org/pdf/1805.03751)

*[Omitted from this document: solution.md lines 8848–8851: the proof of part 3 of §72 (not used).]*



The five-dimensional Cartan calculation of McNutt, Coley and Forget already gives the two functionally independent curvature scalars and the two-dimensional zeroth-order isotropy for their rotating examples. The calculation here evaluates the orbit and the prolonged linear gauge maps in every dimension and determines the sharp order of the cyclic corrections. The targeted December 25 Cartan/gauge arXiv search returned that paper. [Five-dimensional Cartan calculation](https://arxiv.org/pdf/1704.03061) · Search record [not included: ../sources/cartan-gauge-order-search.xml] · [Symbolic ratios and orbit checks](verify/solution/check_curvature_gauge_orbits.py) · [Output](verify/solution/curvature-gauge-orbits-check.txt)


*[Omitted from this document: solution.md lines 8856–10470: §§73–101 and the remaining supplements, including §82, which the last paragraph of §104 cites; in five dimensions the package uses Theorem 8.4 for that step (see Part I, §I.4).]*

