# PC-1680 · Asymptotically flat five-dimensional vacuum black holes whose continuous isometry group is exactly ℝ×U(1)

# Part I. Statement, status of each step, scope, related work and checks

This document belongs to a Physics Commons submission on PC-1680 (Reall's conjecture). It builds on our accepted submission #8655, whose materials are in `../PC-1680/`.
- **Part I** was written for this submission.
- **Part II** is the write-up `solution.md` of a follow-up run, verbatim except for nine editorial edits that are listed at its head. It keeps the run's own numbering: Sections A–G, Parts 0–6, and the run's theorem, lemma and equation numbers.

In Part I, "§", "Theorem", "Lemma" and equation numbers refer to Part II.

**Claim type: full solution.** The problem asks to prove or refute the existence of such black holes, and the Main Theorem proves existence in D = 5. It restricts continuous isometries only, as the problem statement does.

**Range of N.** #8655 claimed linear zero modes for every N ≥ 4096, conditionally. This submission proves the nonlinear result for N = 4096 and for every N ≥ N₀, where N₀ is not effective; nothing is claimed for 4096 < N < N₀.

## I.1 The result

The statement is the one of Part II, Section A, repeated here without change.

**Setting.** For $0<t<1$ let $u=u(t)\in(0,1)$ be the root of $\sqrt t(1+u^2)=2u(1+t)$ and let $g_t$ be the balanced Pomeransky–Sen'kov black ring with $\lambda=u(1+t)$,
$\nu=u^2t$, scaled to surface gravity $1$. Its horizon angular velocities satisfy $\Omega_\psi=2\Omega_\phi$ ($\phi$ is the angle along the ring, $\psi$ the azimuth of the $S^2$).
Let $T$ be the stationary Killing field, $Z=\partial_\phi+2\partial_\psi$, $\theta=2\phi-\psi$, and $K_t=T+\Omega_tZ$ the horizon generator, $\Omega_t=\Omega_\phi$. The exterior regions of all $g_t$ are identified with one
manifold $\mathcal E$. Let $t_*=0.945850540797048463206\ldots$ be the parameter of the *null contact* ((S5)(a) in Part 0, proved in §5.8): for $t_*-\frac{0.57}{4096}\le t<t_*$ some combination $T+bZ$ ($b\in\mathbb R$ may depend on the point) is timelike at every point outside the horizon; for $t=t_*$ this fails, over exactly one point $(x_*,j_*)$ of the $(x,j)$-rectangle, that is, on one orbit of $T,\partial_\phi,\partial_\psi$. (By Result A of the prior package $t_*$ is the first such parameter in $(0,1)$. The theorem and its proof do not use this.)

**Main Theorem.** Let $N=4096$, or let $N\ge N_0$ with a certain constant $N_0$ (not effective). There are a compact interval $I\subset[t_*-\frac{0.57}{4096},t_*)$, a number $s_2>0$ and, for every real $s$ with $0<|s|\le s_2$, a
parameter $t(s)\in I$ and a smooth Lorentzian metric $g_{(s)}$ on $\mathcal E$ such that:

1. $\mathrm{Ric}(g_{(s)})=0$, and $T$ and $Z$ are Killing fields of $g_{(s)}$.
2. $g_{(s)}$ is asymptotically flat with one end: in Cartesian coordinates $g_{(s)}-\eta=O(r^{-2})$, $g_{ti}=O(r^{-3})$ and $g_{tt}=-1+\mu r^{-2}+O(r^{-3})$ with a constant $\mu>0$ (positive mass), with corresponding bounds for all derivatives; $T$ is the time translation of the end.
3. $(\mathcal E,g_{(s)})$ is globally hyperbolic, and it is the domain of outer communications of a smooth vacuum spacetime $(M,g_{(s)})$ in which $K=T+\Omega_{t(s)}Z$ generates a bifurcate Killing horizon with surface gravity $1$ (so the horizon is non-degenerate) and with bifurcation surface $S^1\times S^2$. The metric is real-analytic near the horizon.
4. Every Killing field of $(\mathcal E,g_{(s)})$ is a linear combination of $T$ and $Z$. So the identity component of the isometry group is exactly $\mathbb R\times U(1)$.
5. Every sequence $s_n\to0$ has a subsequence with $t(s_n)\to t_b\in I$, $g_{(s_n)}\to g_{t_b}$ and $(g_{(s_n)}-g_{t(s_n)})/s_n\to h_*\neq0$, where $h_*$ is a stationary zero mode of the ring $g_{t_b}$ that contains only the characters $e^{\pm iN\theta}$. For $N=4096$, $0.54<N(t_*-t_b)<0.57$; for $N\to\infty$, $N(t_*-t_b)\to\sigma_*=0.55276674\ldots$

**Corollary.** There are stationary, asymptotically flat, five-dimensional vacuum black holes with a regular non-degenerate event horizon that admit exactly two linearly independent Killing vector fields; these commute. This is the existence statement conjectured by Reall (arXiv:hep-th/0211290, §2.1) in the case D = 5.

**Discrete isometries.** The Main Theorem is about continuous isometries. By construction the metrics also have the discrete isometries $\psi\mapsto\psi+2\pi/N$ and $(x^0,\phi,\psi)\mapsto-(x^0,\phi,\psi)$ (Section A, "On 'exactly'").

For N = 4096 the interval is I = [t_* − 0.57/N, t_* − 0.54/N] (proof of the Main Theorem in Section A, and Part 5).

## I.2 Status of each step

Status labels:
- **proved**: a written proof in Part II;
- **computer-assisted proof**: inequalities decided in ball arithmetic (Arb through python-flint 0.9.0); "two independent programs" means `verify/arb/` and `verify/second_code/` (§5.8);
- **exact algebra**: identities and positivity statements decided by exact integer or rational computation (SymPy, FLINT), with the script named;
- **not used**: in Part II, but not used by the proof of the Main Theorem.

The proof of the Main Theorem (end of Section A) reduces everything to hypothesis (H_N) of §3.1, a statement about the linear operators at one fixed N.

| # | Step | Where in Part II | Status |
|---|---|---|---|
| 0 | Seeds: smooth filled horizon, axes, flat end, positivity, (S1)–(S4) | Part 0: §0.1, §0.2 (Lemmas 0.1, 0.2) | proved; exact algebra (`verify/verify/verify_seed_*.py`) |
| 0′ | Null contact (S5)(a): t_* exists, the contact is unique and non-degenerate, P_t > 0 for t_* − 0.57/4096 ≤ t < t_*, ∂_tP < 0 at the contact | §5.8 | computer-assisted proof, two proofs in `verify/arb/` by different methods (`contact.py` inside `certify_4096.py`; `contact_separated.py`, functions of one variable). #8655 (Result A) proves it by exact algebra |
| 1 | Elliptic extension when only T and Z are Killing: filled manifold, complex metric with positive real part on the horizon collar, operator on all sections | §0.2; §1.1 (Lemmas 1.1, 1.2, Theorem 1.3) | proved |
| 2 | Weighted spaces, Gårding inequality with complex lower-order terms, index 0, regularity and decay | §0.3; §1.3 (Proposition 1.5, Theorems 1.6, 1.7) | proved |
| 3 | Null packets make the problem non-elliptic for t ≥ t_* | §1.2 (Proposition 1.4) | proved; not used (it explains why the branch points have t < t_*) |
| 4 | Large N: coercivity in the harmonics jN, j ≠ 0; lifted inverse; sign change of d_N; (H_N) | §1.4, §1.5 (Lemma 1.7a, Theorem 1.8, Corollary 1.9); Proposition 3.1 | proved for N ≥ N₀; N₀ not effective |
| 5 | N = 4096: (H_4096) from the inequalities (C1)–(C8) | Part 5 (Theorem 5.1, Lemma 5.2, Proposition 5.3, §§5.2–5.7) | computer-assisted proof (ball arithmetic, two independent programs: `verify/arb/certify_4096.py` and `verify/second_code/`) |
| 6 | Harmonic j = 0: no biaxial kernel, for every 0 < t < 1 | Part 2 (Theorem 2.1, Lemmas 2.2–2.5, determinant (2.9)) | proved; exact algebra for the sigma-model identity, the Chen–Hong–Teo family and (2.9) (`verify/verify/verify_sigma_*.py`, `verify/verify/verify_cht_*.py`) |
| 7 | Nonlinear step: augmented Einstein–DeTurck equation, implicit function theorem uniform on I, intermediate value theorem in t, regularity, removal of the DeTurck vector, limit s → 0 | Part 3 ((3.2)–(3.4), Lemmas 3.2–3.4, Proposition 3.5, §3.5) | proved, under (H_N) |
| 8 | Asymptotic flatness and μ > 0 | §4.1 (Proposition 4.1); part (a) of the proof of Lemma 4.6 | proved; exact algebra for the seed charges (`verify/verify/verify_seed_charges.py`) |
| 9 | Analyticity near the horizon, bifurcate Killing horizon, domain of outer communications, global hyperbolicity | §4.2 (Lemma 4.2, Propositions 4.3, 4.4) | proved |
| 10 | Killing fields exactly span(T, Z); identity component ℝ×U(1) | §4.3 (Lemmas 4.5, 4.6, Theorem 4.7, Corollary 4.8) | proved |
| – | Statement (S5)(b): the sign of P_t for the other t in (0,1) | quoted from #8655 (Result A) | not used: only to state the linear theorems of Part 1 for all 0 < t < t_* and to call t_* the *first* contact (Section D) |
| – | Comparison of the contact orbit with Durkee's analysis of zero-energy null geodesics | Part 6 | not used |

**Points for expert checking.** We found no error in these places; the arguments there are the shortest compared with what they carry.
- (a) The boundary flux at the horizon in Lemma 5.2: §5.1, proof of Lemma 5.2, paragraph "Integration by parts" (the flux through j = 1 − ε tends to 0).
- (b) The corner circles in Part 2: the bounds on the gauge field V at the corner circles (Lemma 2.4, Step 1), the boundedness of S there (Step 4), and the removal of the corner circles in the weak form of the covector equation (§2.6, "End of the proof of Theorem 2.1").
- (c) The horizon regularity of the limit covector ŵ in the proof of Theorem 4.7 (§4.3, paragraph "Regularity at the horizon").
- (d) N₀ is not effective (Theorem 1.8, Corollary 1.9(4), Proposition 3.1). For explicit N only N = 4096 is covered, by Part 5.

The run's README (not included here) named five places where an expert should look first: Theorem 1.3, "one page", after which "the rest of the Fredholm theory (Proposition 1.5, Theorems 1.6 and 1.7) is standard"; Theorem 2.1 (Lemma 2.4, Steps 1 and 4, and the determinant (2.9)); the sign change of d_N (Theorem 1.8 and Corollary 1.9; Proposition 5.3 and §5.7); §3.3; and Theorem 4.7. Section B of Part II is the run's proof map.

## I.3 What is not claimed

- **Intermediate N.** Nothing is claimed for 4096 < N < N₀, neither nonlinear solutions nor the linear zero modes of #8655 for these N. (C2)–(C8) are certified for N = 4096 only.
- **Amplitude.** s₂ exists but is not quantified. Nothing is claimed about continuity of s ↦ t(s), continuation to large amplitude, or stability.
- **Seeds.** The solutions are small deformations of Pomeransky–Sen'kov rings close to extremality (t_b ≈ .9457; surface gravity times the length scale k_PS about .014; Section F). Only the curve Ω_ψ = 2Ω_φ is treated; other rational ratios are not.
- **Isometries.** Only continuous isometries are restricted. The discrete isometries of I.1 are present.
- **Other questions.** No uniqueness or classification. No relation to the helical black rings of arXiv:0912.2352 is established (Section G). Nothing for D > 5.
- **Not part of the proof:** Part 6; the numerical controls of the reviewers quoted in Section B (values of d_N, discretizations); statement (S5)(b) of #8655.

## I.4 Prior and related work

**#8655 (ours; accepted as a partial result).** It gave the exact null orbit at t_* (Result A, exact algebra) and stationary linear zero modes for every N ≥ 4096 (Result B). Result B was computer-assisted with the solver's own long-double and binary64 interval code, and conditional on a Fredholm framework on the Wick-filled exterior and on the identity (A1), both argued in condensed form. The site checker verified 1 of 4 claims and named three points: the custom interval arithmetic, the condensed Fredholm argument, and Durkee's §3.3.

New here:
- the Fredholm framework, written out: filled manifold, elliptic extension, weighted spaces, Gårding inequality, index 0 (Part 1), and the location of the null-packet obstruction at t ≥ t_* (Proposition 1.4);
- the identity (A1) with a full proof (Lemma 5.2);
- the certificates at N = 4096, proved again in Arb and by a second program written from the text (Part 5, §5.8);
- the j = 0 inverse (Part 2);
- the nonlinear continuation with removal of the gauge vector (Part 3);
- the horizon, asymptotic flatness and the count of Killing fields (Part 4);
- the family for N ≥ N₀ (Theorem 1.8, Proposition 3.1);
- the comparison with Durkee's §3.3 (Part 6).

Reused from #8655: only the certificate *data* (the centre, size and frame of the rectangle D, the weights w_i, the parameters α_i, γ, η, the range [.54, .57] of N(t_* − t), a constant 15×15 matrix and two trial packets), and (S5)(b) in remarks. Every inequality about these data is proved again (Section D). The range of N is narrower than in #8655: see the Range of N clause at the top of Part I.

**Other Physics Commons issues.**
- **#6733** (an upheld challenge on PC-1680) corrected the stored title of a source. It does not affect the mathematics.
- **#6244** (PC-12994, accepted) constructs smooth supersymmetric black holes in five-dimensional minimal supergravity with a single non-triholomorphic axial symmetry, an L(3,1) horizon and a static AdS₂×L(3,1) near-horizon geometry. They carry a Maxwell field and are extremal, so they are a different class. We opened #6244 read-only for this submission.
- **#2502** (PC-3475, accepted) proves a rotational Killing field for rotating vacuum black holes whose horizon has zero area-averaged surface gravity. Our horizons have surface gravity 1, so there is no conflict.

**Literature.** "Opened" says who read which part. "Run" is the follow-up run, "deep review" is our separate review of the run, both on 2026-12-27.

| Work | What it does | Relation to this result | Opened |
|---|---|---|---|
| Reall, arXiv:hep-th/0211290, §2.1 | states the conjecture; names a stationary zero mode that breaks one rotation as evidence | this is the route followed here (Section G) | run (§2.1) |
| Emparan, Harmark, Niarchos, Obers, arXiv:0912.2352, §3.3 | helical black rings with one spatial U(1), any D ≥ 5, to leading order of the blackfold expansion; stationarity with back-reaction is stated as an expectation | ours are exact, and a different family (Section G) | run (§1, §3.3) |
| Andrade, Emparan, Licht, arXiv:1807.01131 | "black bar" solutions, stationary when D → ∞ and long-lived at finite large D | ours are stationary at D = 5 | deep review (abstract) |
| Dias, Figueras, Monteiro, Reall, Santos, arXiv:1001.4527, §1, §3.5 | numerical stationary zero mode of equal-spin Myers–Perry black holes in D = 9; conjectured branch with a single rotational symmetry; no evidence of an instability in D = 5, 7 | the same mechanism, on doubly spinning rings in D = 5 | run (§1, §3.5) |
| Dias, Horowitz, Santos, arXiv:1105.4167 | AdS₅ black holes with scalar hair and a single Killing field | anti-de Sitter, with matter | run (abstract, introduction, onset of the instability) |
| Dias, Santos, Way, arXiv:1505.04793 | AdS₄ vacuum black holes with a single Killing field, found numerically | anti-de Sitter; the same zero-mode mechanism | run (abstract, introduction, onset of the instability) |
| Dias, Ishii, Murata, Santos, Way, arXiv:2302.09085 | helical black strings in six-dimensional Einstein gravity, isometry group ℝ_T×U(1)_Z×SU(2) | not asymptotically flat, not D = 5 | run and deep review (abstract) |
| Katona, Lucietti, arXiv:2206.11782 (Commun. Math. Phys. 399 (2023) 1151–1201) | supersymmetric black holes of five-dimensional minimal supergravity with ℝ×U(1); numerical evidence for three centres | Maxwell field and a degenerate horizon: a different class | run (§1, §4.1, §4.3, App. D) |
| Chruściel, Lopes Costa, Heusler, arXiv:1205.6112, §4.1 | survey; quotes the conjecture for D = 5 | – | run (§4.1) |

*Search for newer work.* The run searched INSPIRE-HEP and arXiv on 2026-12-27 (Section G): the titles of 343 papers that cite the conjecture or the two progress sources, and the abstracts of those whose titles suggested a relation. The deep review made its own arXiv and INSPIRE searches the same day (helical rings, resonators, black bars, zero modes of rings, recent citations of the conjecture and of arXiv:1001.4527). Neither found an exact asymptotically flat vacuum black hole in D = 5 with a single axial Killing field. The problem page gives 2026-11-30 as the date of its own last literature search.

## I.5 How this was checked

**The run.** Claude Opus 5.6 in Claude Code 2.1.358, effort max, worked alone in a container from 2026-12-27T01:51:36Z to 10:38:04Z (8.8 h of a 72 h budget). It started from the #8655 package, the site checker's report and our review of #8655. The coordinator stopped it when the work was finished, so the run has no final answer turn.

**The run's reviews** (`reviews/`, listed in `reviews/README.md`). The run launched fresh-context subagents of the same model. Eleven reviewed single parts, the whole text (reviews A, B and F) or the passages changed after earlier reviews (C, D, G, H). All verdicts are "passed" (F) or "passed after minor fixes"; the gaps and errors they list were repaired. A twelfth agent, E, wrote the second program for (C1)–(C8) from the text of Part 5, the metric, a list of constants and two data files, without opening the first program. These reviewers are not independent of the run: they are the same model, and the run wrote their briefs. The run's corrections after review H concern text outside the proofs and two added references inside them; no reviewer of the run read them.

**Our deep review** (Claude Opus 5.5 in Claude Code, fresh context) read all of Part II and found no mathematical error.
- *Verified with own code or by re-running:*
  - the determinant (2.9), recomputed from the closed forms of Chen–Hong–Teo with own code, in agreement with (2.9);
  - the seed algebra, by re-running the run's programs; t_*, ω₁² + ω₂² = 2a² and σ_* had been recomputed in our earlier review of #8655;
  - both interval programs, re-run from a clean copy, with output identical to the run's apart from timings;
  - the certified bounds against the constants used in Part 5; each lies on the right side.
- *Checked by reading and re-derivation, without own code:* the framework of Part 1, the localization of Theorem 1.8, Part 2 apart from (2.9), and Parts 3 and 4 (the critical-path table of the review gives what was re-derived). It also read the final text of the passages that the run corrected after review H, and found nothing wrong. Its points for expert checking are (a)–(d) of I.2.
- *The Arb code:* `arbring.py`, `tm.py`, `exterior.py`, `run_exterior.py` and `certify_4096.py` were read for rigor, and the t-ranges of the other drivers. It found no non-rigorous floating-point step on a proof path.

**Limits of the computer-assisted step.**
- Both programs use FLINT/Arb through python-flint, so an error in these libraries could affect both.
- The second program takes the enclosure of t_* as given.
- Both programs were written by agents of the same model.
- For N ≥ N₀ the proof uses no interval arithmetic except for (S5)(a), which #8655 also proves by exact algebra.

**This package.** Claude Code agents (Claude Opus 5.5), supervised by the human, prepared it. They:
- built `proof.md` by script and checked by script that Part II is the run's text with exactly the nine listed edits;
- ran `verify/run.sh` from an empty copy on 8 cores, once in a pinned Python 3.12.16 environment (374 s) and once in a fresh virtual environment built from `verify/requirements.txt` (370 s). Both ended as expected: 23 of 23 programs passed, and the 37 runs of the second program ended as expected, the negative controls with failure. The logs agree with the run's own logs apart from timings, the random sample points of `arb/check_residual_point.py`, and messages about cache files that an empty copy builds first. The output of the first run is `check_output.txt`;
- built `trace/` from the redacted session record.

**The audit.** A separate agent (Claude Opus 5.5 in Claude Code, fresh context, with no part in the run, the deep review or the packaging) then audited the package. It wrote its own findings before it read the deep review. It:
- ran `verify/run.sh` from empty copies on 8 cores, in the pinned environment (387 s) and in a fresh virtual environment built from `verify/requirements.txt` (394 s). Both ended as expected, with the same counts as above, and the logs agree with the run's own logs apart from timings, the random sample points of `arb/check_residual_point.py` and the cache messages;
- compared every certified bound with the constant used in Part 5, and read for rigor `arbring.py`, `tm.py`, `exterior.py`, `run_exterior.py`, `run_interior.py`, `residual.py`, `certify_4096.py`, `contact.py` and `contact_separated.py` (not `interior.py`, `slots.py`, `run_overlap.py` or the second program line by line);
- checked by its own script that Part II is the run's text with exactly the nine listed edits;
- checked the key steps of Parts 1–5 by reading and re-derivation, without own code, including the points (a)–(d) of I.2;
- checked the citations against the opened sources and made its own INSPIRE search, and checked the checksums, counts and redaction of `trace/`.

It found no mathematical error.

## I.6 Sources

Opened by the run, the deep review or this packaging (see the table in I.4 for the parts that were read):
- Pomeransky, Sen'kov, arXiv:hep-th/0612005 (the metric);
- Chruściel, Cortier, García-Parrado Gómez-Lobo, arXiv:0911.0802, and Chruściel, Szybka, arXiv:1010.0213 (global structure and stable causality of the seeds);
- Adam, Kitchen, Wiseman, arXiv:1105.6347 (ellipticity of the harmonic Einstein equation for stationary metrics);
- Headrick, Kitchen, Wiseman, arXiv:0905.1822 (static black holes on the filled manifold);
- Witten, arXiv:2111.06514, §1 and §4.5 (complex metrics of rotating black holes on the filled manifold);
- Hollands, Yazadjiev, arXiv:0707.2775 (the sigma-model matrix and its divergence identity);
- Chen, Hong, Teo, arXiv:1108.1849 (the unbalanced family);
- Santos, Way, arXiv:1503.00721 (conventions of the Lichnerowicz operator);
- Durkee, arXiv:0812.0235 (zero-energy null geodesics; Part 6);
- Blatt, arXiv:2009.08762 (analyticity; compared with Lemma 4.2, not used);
- Reall, arXiv:hep-th/0211290, Phys. Rev. D 68, 024024 (2003), erratum Phys. Rev. D 70, 089902 (2004) (journal data from the arXiv record);
- the works in the table of I.4;
- from the run's search for newer work (Section G): Igata, Ishihara, Takamori, arXiv:1302.0291 (abstract and introduction); Katona, arXiv:2306.09933, Alexakis, arXiv:2612.32747, and arXiv:2612.14969 and 2612.21390 (abstracts only);
- Physics Commons #8655, #6733, #6244 and #2502.

Quoted as standard, without opening a source (Section D): Lax–Milgram, Rellich, Hardy and Sobolev inequalities, interior regularity for linear elliptic systems, the smooth and analytic implicit function theorems, the spectrum of the harmonic oscillator, Weyl's inequality, Gronwall's inequality and Whitney's theorem on even functions. Maison's form of the sigma model is credited through Hollands–Yazadjiev, and the work of Gibbons–Hawking and Kontsevich–Segal through Witten.

---

# Part II. The run's write-up, verbatim except for nine editorial edits

*This part is the file `solution/solution.md` of the follow-up run (214,102 bytes), with its own section, theorem, lemma and equation numbers. The run assembled it from its part files. The text below differs from that file only by nine editorial edits. Each replaces one passage that occurs exactly once in the original:*
- *(1) the path of the prior package in the third line, `/workspace/prior/` (the run's container), becomes `../PC-1680/`;*
- *(2)–(4) three sentences on who has read the proof, in the status paragraph, in Section B and in Section F, are reduced to the neutral fact that the reviews were made by language models;*
- *(5) in §0.3, "in Bartnik's notation" (a work that was not opened) becomes "the usual weighted Sobolev spaces";*
- *(6), (7) the bibliography entry [Mais] (not opened) is removed from the references of Part 2, and its citation in §2.5 becomes [HY], through which it was quoted;*
- *(8) in the references of Part 4, Lemma 4.2 is credited to classical work through Blatt (arXiv:2009.08762) and the references there, instead of naming Morrey (not opened);*
- *(9) in Section G, the clause saying that Physics Commons #6244 was not opened is removed, since it was opened for this submission.*

*A script checks that this part equals the original with exactly these edits.*

*Paths and names.* Paths in this part are relative to the run's folder `solution/`. In this package, the programs of `solution/verify/`, `solution/arb/`, `solution/second_code/` and `solution/run_all.py` are in `verify/verify/`, `verify/arb/`, `verify/second_code/` and `verify/run_all.py`, and `../reviews/` is `reviews/`. The output files named below (`solution/logs/`, `arb/out/certify_4096.txt`, `second_code/out/`) are written by `verify/run.sh`, and their contents are printed in `check_output.txt`. "Prior", "the prior package" and "the prior log" mean the materials of #8655 in `../PC-1680/`; the prior log is `../PC-1680/log.md`. The part files (`front.md`, `status_line.md`, `part*.md`) and `make_solution.py` are not included; this text is their assembly.

# Five-dimensional vacuum black rings with exactly one axial Killing field

*Physics Commons problem PC-001680 (Reall's conjecture in five dimensions). Follow-up to the prior package `../PC-1680/` (issue #8655), called "prior" below.*

**Status of this file.** All steps of the target are proved in writing. Agents with a fresh context reviewed Parts 0–5 one by one (round 1) and the whole document three times (A, B, F); four more reviewers (C, D, G, H) read the passages that were changed afterwards. All verdicts are *passed* or *passed after minor fixes*, and the errors and gaps that the reports list are repaired. The corrections after the last review, H, concern text outside the proofs and two added references inside them (where $\mu>0$ and $H(x,y)>0$ are proved); no further reviewer has read them. The inequalities behind the case $N=4096$ were proved a second time by an independently written program. The claim of this run is a *full solution* of the target (existence in $D=5$, for $N=4096$ and for all large $N$). The reviewers are language models.

This file is self-contained except for the inputs from prior and from the literature that are listed in Section D. Sections A–F are the
statement, the proof map, a one-page version of the argument, the inputs, the computer-assisted steps and the limits. Parts 0–6 are the full derivation.

## A. The theorem

**Setting.** For $0<t<1$ let $u=u(t)\in(0,1)$ be the root of $\sqrt t(1+u^2)=2u(1+t)$ and let $g_t$ be the balanced Pomeransky–Sen'kov black ring with $\lambda=u(1+t)$,
$\nu=u^2t$, scaled to surface gravity $1$. Its horizon angular velocities satisfy $\Omega_\psi=2\Omega_\phi$ ($\phi$ is the angle along the ring, $\psi$ the azimuth of the $S^2$).
Let $T$ be the stationary Killing field, $Z=\partial_\phi+2\partial_\psi$, $\theta=2\phi-\psi$, and $K_t=T+\Omega_tZ$ the horizon generator, $\Omega_t=\Omega_\phi$. The exterior regions of all $g_t$ are identified with one
manifold $\mathcal E$. Let $t_*=0.945850540797048463206\ldots$ be the parameter of the *null contact* ((S5)(a) in Part 0, proved in §5.8): for $t_*-\frac{0.57}{4096}\le t<t_*$ some combination $T+bZ$ ($b\in\mathbb R$ may depend on the point) is timelike at every point outside the horizon; for $t=t_*$ this fails, over exactly one point $(x_*,j_*)$ of the $(x,j)$-rectangle, that is, on one orbit of $T,\partial_\phi,\partial_\psi$. (By Result A of the prior package $t_*$ is the first such parameter in $(0,1)$. The theorem and its proof do not use this.)

**Main Theorem.** Let $N=4096$, or let $N\ge N_0$ with a certain constant $N_0$ (not effective). There are a compact interval $I\subset[t_*-\frac{0.57}{4096},t_*)$, a number $s_2>0$ and, for every real $s$ with $0<|s|\le s_2$, a
parameter $t(s)\in I$ and a smooth Lorentzian metric $g_{(s)}$ on $\mathcal E$ such that:

1. $\mathrm{Ric}(g_{(s)})=0$, and $T$ and $Z$ are Killing fields of $g_{(s)}$.
2. $g_{(s)}$ is asymptotically flat with one end: in Cartesian coordinates $g_{(s)}-\eta=O(r^{-2})$, $g_{ti}=O(r^{-3})$ and $g_{tt}=-1+\mu r^{-2}+O(r^{-3})$ with a constant $\mu>0$ (positive mass), with corresponding bounds for all derivatives; $T$ is the time translation of the end.
3. $(\mathcal E,g_{(s)})$ is globally hyperbolic, and it is the domain of outer communications of a smooth vacuum spacetime $(M,g_{(s)})$ in which $K=T+\Omega_{t(s)}Z$ generates a bifurcate Killing horizon with surface gravity $1$ (so the horizon is non-degenerate) and with bifurcation surface $S^1\times S^2$. The metric is real-analytic near the horizon.
4. Every Killing field of $(\mathcal E,g_{(s)})$ is a linear combination of $T$ and $Z$. So the identity component of the isometry group is exactly $\mathbb R\times U(1)$.
5. Every sequence $s_n\to0$ has a subsequence with $t(s_n)\to t_b\in I$, $g_{(s_n)}\to g_{t_b}$ and $(g_{(s_n)}-g_{t(s_n)})/s_n\to h_*\neq0$, where $h_*$ is a stationary zero mode of the ring $g_{t_b}$ that contains only the characters $e^{\pm iN\theta}$. For $N=4096$, $0.54<N(t_*-t_b)<0.57$; for $N\to\infty$, $N(t_*-t_b)\to\sigma_*=0.55276674\ldots$

**Corollary.** There are stationary, asymptotically flat, five-dimensional vacuum black holes with a regular non-degenerate event horizon that admit exactly two linearly independent Killing vector fields; these commute. This is the existence
statement conjectured by Reall [arXiv:hep-th/0211290, §2.1: "There exist stationary, asymptotically flat black hole solutions of the $D>4$ dimensional vacuum Einstein equations that admit exactly two commuting Killing vector fields."] in the case $D=5$.

*Proof of the Main Theorem.* Hypothesis $(\mathrm H_N)$ of §3.1 holds for large $N$ by Proposition 3.1 and for $N=4096$ by Theorem 5.1. Under $(\mathrm H_N)$: items 1 and 5 are (3.3), Lemma 3.4, Proposition 3.5 and §3.5 (for $N=4096$, $I=[t_*-.57/N,\,t_*-.54/N]$ and $d_N\ne0$ at both end points); item 2 is Proposition 4.1 and, for $\mu>0$, part (a) of the proof of Lemma 4.6; item 3 is
Propositions 4.3 and 4.4; item 4 is Theorem 4.7 and Corollary 4.8. $\square$

*On "exactly".* The theorem is about continuous isometries, as in the problem statement ("full continuous isometry group") and in Reall's wording. By construction the metrics also have discrete isometries: $\psi\mapsto\psi+2\pi/N$ and $(x^0,\phi,\psi)\mapsto-(x^0,\phi,\psi)$. The metrics for $s$ and $-s$ are related by the rotation $\psi\mapsto\psi+\pi/N$ if one chooses $t(-s)=t(s)$ (§3.3).

*On "axial".* In this file an axial Killing field is a Killing field with closed spacelike orbits, i.e. one that generates an action of $U(1)$. In $\Sigma^\circ$ the field $Z=\partial_\phi+2\partial_\psi$ vanishes only at the centre of the ring, $(x,j)=(1,0)$, where both rotations have a fixed point. So $Z$ has no axis of codimension 2. Its other orbits on $j=0$ have the isotropy group $\mathbb Z_2$, and the action is free off $j=0$.

## B. Proof map

| Step | Statement | Where | Independent check |
|---|---|---|---|
| Seeds: smooth filled horizon, axes, end, positivity | (S1)–(S4), Lemmas 0.1, 0.2 | Part 0 | exact computer algebra, `verify/verify_seed_*.py`; review A |
| Seeds: the null contact at $t_*$ | (S5)(a) | §5.8, two proofs | ball arithmetic: `arb/contact.py` with (C1), and `arb/contact_separated.py` (functions of one variable, less than 1 s); own proofs by the reviewers C (given item (i) of §5.8), D, F and G |
| **B4**: elliptic problem with only $T,Z$ Killing; the null-packet obstruction located at $t\ge t_*$ | Theorem 1.3, Proposition 1.4 | §1.1–1.2 | review round 1 of B4 |
| **B4**: spaces, Gårding inequality with the complex lower-order terms, index $0$, regularity | Proposition 1.5, Theorems 1.6, 1.7 | §0.3, §1.3 | review round 1 of B4 |
| Coercivity in all harmonics $jN$, $j\ne0$, large $N$; lifted inverse | Theorem 1.8, Corollary 1.9 | §1.4–1.5 | review round 1 of B4 |
| **$j=0$**: no kernel on biaxial fields, for every $0<t<1$ | Theorem 2.1 | Part 2 | exact algebra `verify/verify_cht_*.py`, `verify_sigma_identity.py`, `verify_sigma_model.py`; review round 1 of $j=0$ (the last two sentences of Lemma 2.2: review A) |
| The same as Theorem 1.8 at $N=4096$ | Theorem 5.1 | Part 5 | Arb certificates `arb/certify_4096.py`; a second rigorous program for (C1)–(C8), written by another agent from the text, the metric, a list of constants and two data files (`second_code/`, report E); brute-force point checks; review round 1 of Part 5 (text and code, with an own floating-point implementation of all quantities) |
| **Lyapunov–Schmidt/IFT step**, gauge removal | (3.2)–(3.3), Proposition 3.5 | Part 3 | review round 1 of Parts 3–4 (Lemma 3.4: reviews A and B; the present definition of $\mathfrak L_u$: review D) |
| Asymptotic flatness, horizon, event horizon, global hyperbolicity | Propositions 4.1, 4.3, 4.4 | §4.1–4.2 | review round 1 of Parts 3–4 (Lemma 4.2, global hyperbolicity and the present form of (4.1): review A) |
| **Killing algebra exactly $\mathrm{span}(T,Z)$** | Theorem 4.7 | §4.3 | review round 1 of Parts 3–4; `verify/verify_seed_charges.py` |
| Durkee §3.3 | The contact orbit compared with Durkee's analysis of zero-energy null geodesics; not part of the proof | Part 6 | `verify/check_durkee_orbit.py`; review A |

The review reports are in `../reviews/`. They were written by agents with a fresh context (language models). In the order of their work:

* *Round 1* (`review_B4_round1.md`, `review_j0_round1.md`, `review_part34_round1.md`, `review_part5_round1.md`): one reviewer each for Parts 0–1, Part 2, Parts 3–4 and Part 5. All four verdicts are *passed after minor fixes*. The main gaps that they found, all repaired: the first proof of Lemma 3.4 did not give the claim; the reasons for two positivity statements were incomplete (the angular block at the horizon in Lemma 0.1; $s_1,s_2,\tau_1$ on the axes in §2.4(d)); a wrong helper in the first version of `arb/exterior.py` meant that (C1) was not rigorous in that version; and it was not shown that the $t_*$ of Part 5 is the one of (S5).
* *Reviews A and B* read the whole document. A (`review_full_A_round1.md`): every step, every interface between the parts, all passages changed after round 1, all code. B (`review_full_B_round1.md`): a hostile reading of B4, of the implicit-function step and of the isometry count. Both found no error that breaks the theorem; both verdicts are *passed after minor fixes*. B lists four gaps: the missing credit to [AKW] (G1), the import of (S5) from the prior package (G2), the interval of Lemma 0.2 for $N=4096$ (G3) and the incomplete definition of $\mathfrak L_u$ in Lemma 3.4 (G4). They are closed in Section G, §5.8, §0.2 and §§3.2–3.3.
* *Review C* (`review_changes_C_round2.md`) read the passages that were changed for review A and the new proof of (S5)(a), and confirmed (S5) for all $0<t<1$ with own programs in ball arithmetic (given the contact from item (i) of §5.8). C also found that the text called $t_*$ the *first* parameter with a null contact without a proof; the Setting now says what is proved here and what is quoted. Verdict: *passed after minor fixes*.
* *Review D* (`review_changes_D_round3.md`) read the passages changed after reviews B and C, re-derived Lemma 3.4 with the present definition of $\mathfrak L_u$, and proved (S5)(a) again with own programs in ball arithmetic. Verdict: *passed after minor fixes*.
* *Agent E* (`second_code_E.md`) wrote a second rigorous program for (C1)–(C8) from the text of Part 5 and §0.1, the metric, a list of the constants (`second_code/DATA.md`) and two data files, without opening the programs in `arb/`. It proves all eight inequalities. The report also says that the text alone was not sufficient, and lists the definitions that a reader without the code could not have guessed; they are now in §§5.2–5.8.
* *Review F* (`review_full_F_final.md`) read the whole document as it was then. F re-derived the analytic statements of Parts 0–4 and the reduction of $(\mathrm H_N)$ to (C1)–(C8) by hand or with own computer algebra; the exceptions are (S2), (S3) and the positivity in (S1), which F tested numerically and with the programs in `verify/`. F compared (C1)–(C8) with own floating-point values and ran the programs in `arb/`, but did not check them line by line; and F proved (S5)(a) with an own program in ball arithmetic. F found no error and no gap, two unclear places and five cosmetic points. Verdict: *passed*.
* *Review G* (`review_changes_G_round4.md`) read what was added or changed after F: the definitions listed by E; one or two sentences at each of the two unclear places (the size of the horizon collar in the proof of Theorem 1.3, the normalization of the volume in §5.5); the second proof of (S5)(a) with its program; and the description of the second program. G proved (S5)(a) by the same separation with an own interval program that does not use FLINT, computed the quantities in (C1)–(C8) once more from the text and the two data files, without the code (floating point; of $\|E\|$ the main part only), read the second program line by line, and ran all programs again. G found no error and no gap in the mathematics, eight wrong statements outside the proofs (for example old log files with a false enclosure of $t_*$), five unclear places and six cosmetic points. Verdict: *passed after minor fixes*.
* *Review H* (`review_final_H.md`) read what was changed after G: the exact convention for the norms in (5.5), the symbol sym in §5.4, the complete list of monotone quantities in the proof of Proposition 5.3, the remark in §5.8 that both proofs give the same $t_*$, the start of `arb/contact_separated.py` from the metric itself, the statements about the reviews, Section G, which had been rewritten from the papers named in the problem, and the README files. H checked the changed mathematics with own programs, ran both sets of programs, compared the statements about papers and reviews with the sources, and checked that the statements quoted in the proof of the Main Theorem fit together. H did not derive the unchanged Parts 1–4 again and did not check the certificate programs line by line. H found no error and no gap in the mathematics, three wrong statements outside the proofs (a journal reference, the last digit of a number in `status.json`, a sentence in the README about G and F), eight places that were unclear or left something out, and thirteen cosmetic points. Verdict: *passed after minor fixes*.

The corrections after H have not been read by a further reviewer. No formula, no step of a proof and no program statement was changed: the corrections concern this section, Sections D, F and G, the README files and `status.json`, one reference in the proof of the Main Theorem (for $\mu>0$), one sentence in §5.8 and one in the comments of `arb/contact_separated.py` (the positivity of $H(x,y)$ is part of (S1)).

*Numerical control by the reviewers* (floating point, own programs, not part of the proof). Reviewer F computed the scalar $d_N$ of $(\mathrm H_N)$ for $N=4096$ with an own discretization of the linear operator: it is $-0.069$, $0.000$, $+0.078$ at $N(t_*-t)=0.54$, $0.553$, $0.57$; and a finite-element test of Theorem 2.1 for tensors on the whole exterior shows no kernel at eleven values of $t$ between $0.05$ and $0.98$. (Different meshes were compared at five of these values. At $t=0.9457155$ the unrefined meshes gave one additional small eigenvalue, which disappeared on all refined meshes.) Reviewer A finds for $N=4096$ exactly one soft mode near the contact orbit, with a change of sign at $N(t_*-t)\approx0.553$. Reviewer B discretized the linear problem on the whole exterior, with the filled horizon, the axes and the end, for $N=8,16,32$. The determinant of the first tensor harmonic changes sign at $N(t_*-t_b)=0.650$, $0.604$, $0.579$, which is consistent with the limit $\sigma_*=0.5528$ for $N\to\infty$; for $N=8$ the next eigenvalue is far from zero. For tensors with $j=0$ reviewer B finds no kernel at ten values of $t$ between $0.005$ and the bifurcation seed for $N=4096$ (for $t\le0.7$ with a single resolution).

## C. The argument in one page

*The obstacle.* If only $T$ and $Z$ are Killing, the stationary equations live on the three-dimensional orbit space of $T$ and $Z$. Their principal symbol is $g^{-1}(\xi,\xi)$ on covectors $\xi$ that annihilate $T$ and $Z$. It is positive exactly where some combination $T+bZ$ is timelike. For rings with
$t>t_*$ this fails, there are null packets at high angular momentum, and no elliptic estimate can hold: this is the obstruction recorded in the prior log (2026-12-24T12:24:45Z). For $t<t_*$ it does not occur, and the new solutions branch off at $t_b=t_*-\sigma/N$, $\sigma\approx.55$: on the elliptic side, at a distance where the smallest value of $P=g^{-1}(d\theta,d\theta)$ is about $\gamma_*/N$, $\gamma_*=5.34$ (in the scale $k_{PS}=1$). All
estimates are made at one fixed $N$, so the weak ellipticity constant does no harm (Proposition 1.4).

*Linear theory (Part 1).* On $T,Z$-invariant fields one may replace $\partial_t$ by $-b\,\mathcal L_Z$ with any function $b$. Choosing $b$ so that $T+bZ$ is timelike gives a second-order operator on *all* sections that is elliptic and agrees with the Einstein–DeTurck operator on invariant sections. At the horizon $b=\Omega_t$, and a constant complex change of the time coordinate turns
the metric into a smooth complex metric on a disk times $S^1\times S^2$ with positive real part. With weighted $L^2$ spaces at the flat end this gives a Gårding inequality (the complex lower-order terms are harmless because they are of lower order), index $0$, and regularity up to the filled horizon. The kernel splits into the harmonics $e^{ijN\theta}$.

*Harmonics $j\neq0$ (Parts 1 and 5).* Near the null contact, $N^{-1}$ times the tensor operator looks like a harmonic oscillator with ground-state energy $\omega_1+\omega_2$ plus $N P_{\min}$ plus the spin term, whose lowest eigenvalue is $-4a$, where $\omega_1^2+\omega_2^2=2a^2$. So the first tensor harmonic becomes soft when $NP_{\min}=4a-(\omega_1+\omega_2)=\gamma_*>0$, before ellipticity is lost, and nothing else is soft: covectors
see only $-2a$, and higher harmonics see $jNP_{\min}$. For large $N$ this is a localization argument; for $N=4096$ it is a certificate in ball arithmetic.

*Harmonic $j=0$ (Part 2).* A biaxial zero mode in de Donder gauge would have fixed surface gravity, angular velocities and periods. A linearized Mazur identity shows that it is pure gauge once the variations of four numbers (the lengths of the two finite rods and the two angular momenta) vanish. An explicit $4\times4$ determinant on the unbalanced (Chen–Hong–Teo) family, which by scaling reduces to the $3\times3$ determinant (2.9) and is nonzero for every $0<t<1$, shows that these four variations are determined by those of the conical deficit, the surface gravity and the two angular velocities, and the latter are zero for a zero mode. So a zero mode is pure gauge, $h=-\mathcal L_Vg$. By the gauge condition $V^\flat$ is a zero mode of the covector operator, and there are none. So $h=0$, and the inverse exists for all seeds.

*Nonlinear step (Part 3).* Solve $F_t(u)+\beta_0N(\ell_N(u)-s)\tilde r_N=0$ by the implicit function theorem, uniformly for $t\in I$. The scalar $1-\ell_N(u(t,s))/s$ is continuous in $(t,s)$ and has opposite signs at the ends of $I$ for $s=0$. By the intermediate value theorem it vanishes at some $t(s)$, for every small $s\neq0$. This gives nontrivial solutions of the Einstein–DeTurck equation; the Bianchi identity and the covector inverse
show that the DeTurck vector vanishes.

*Geometry (Part 4).* The horizon collar has coefficients analytic in $\varrho^2$ with the right reality properties, so the metric continues to a Lorentzian Kruskal-type extension. A direct estimate shows that the exterior is globally hyperbolic. A third Killing field would converge, after subtracting $T$, $Z$ and rescaling, to a vector field $\mathsf W$ with $\mathcal L_{\mathsf W}g_{t_b}=-\mathcal L_{\partial_\phi}h_*$, which would make $h_*$ pure gauge; the covector inverse excludes this.

## D. What is taken from elsewhere

*From prior.* The Main Theorem does not depend on a result of the prior package. Of the statements about the contact it uses (S5)(a) only: existence, uniqueness and non-degeneracy of the contact $(t_*,x_*,j_*)$, positivity of $P_t$ for $t_*-\frac{0.57}{4096}\le t<t_*$, and $\partial_tP_t(z_*)|_{t_*}<0$. This is proved twice in §5.8 from the metric alone, by ball arithmetic (`arb/contact.py` with `arb/run_exterior.py`; `arb/contact_separated.py`). Result A of the prior package gives another proof of it, by exact algebra. It also gives (S5)(b), the sign of $P_t$ for all other $t\in(0,1)$. We quote (S5)(b) only in order to state Theorems 1.3, 1.6, 1.7 and Propositions 1.4, 1.5 for the full range of $t$, and to call $t_*$ the *first* parameter with a null contact. The identity (A6) of the prior package, $\omega_1^2+\omega_2^2=2a^2$, is proved again in Lemma 1.7a. From the prior certificates we reuse *data* only: the centre, the size and the constant frame of the rectangle $D$, the weights $w_i$, the parameters $\alpha_i,\gamma,\eta$ and the range $[.54,.57]$ of $N(t_*-t)$ (typed in `arb/interior.py`, `arb/run_interior.py`, `arb/run_exterior.py`, `arb/certify_4096.py`), a constant $15\times15$ matrix and the coefficients of two trial packets (`arb/ring_finite_basis.txt`, `arb/ring_packets_4096.txt`). All inequalities about them are proved by new code. The numbers of Result A were also recomputed from the raw metric (`verify/check_contact_spin.py`, 50 digits).

*From the literature, opened during this run:* Pomeransky–Sen'kov (metric), arXiv:hep-th/0612005; Chruściel–Cortier–García-Parrado Gómez-Lobo, arXiv:0911.0802, and Chruściel–Szybka, arXiv:1010.0213 (global structure and stable causality of these rings); Hollands–Yazadjiev, arXiv:0707.2775 (sigma-model matrix and its divergence identity); Chen–Hong–Teo, arXiv:1108.1849 (unbalanced family); Santos–Way, arXiv:1503.00721 (conventions
of the Lichnerowicz operator); Adam–Kitchen–Wiseman [AKW], arXiv:1105.6347 (ellipticity of the harmonic Einstein equation for stationary metrics; see Section G); Headrick–Kitchen–Wiseman [HKW], arXiv:0905.1822 (static black holes on the filled manifold; see Section G); Witten [W], arXiv:2111.06514 (complex metrics of rotating black holes on the filled manifold; see Section G); Reall, arXiv:hep-th/0211290 (conjecture); Durkee, arXiv:0812.0235 (Part 6; the polynomials of the separation also in §5.8); Blatt, arXiv:2009.08762 (analyticity for scalar equations; compared with, not used).

*Quoted as standard, sources not opened:* Lax–Milgram, Rellich, Hardy and Sobolev inequalities, interior regularity for linear elliptic systems, the (smooth and analytic) implicit function theorem, the spectrum of the harmonic oscillator, Weyl's inequality for eigenvalues, Gronwall's inequality, and Whitney's theorem on even functions. (Analyticity of the solutions near the horizon is proved in Lemma 4.2.) Maison's form of the sigma model is quoted through Hollands–Yazadjiev.

## E. Computer-assisted steps

`python3 solution/run_all.py` runs everything listed below and reports pass or fail (about 2 min; logs in `solution/logs/`). There are two kinds of steps. (i) *Exact algebra* on the seeds and on the comparison family (integer polynomials; SymPy and FLINT). (ii) *Ball arithmetic* for Theorem 5.1 and for (S5)(a): Arb through `python-flint` 0.9.0, with 128 bits or more in `arb/` and 80 to 120 bits in `second_code/`. Floating-point numbers are used only to propose centres, weights and splittings; every inequality that is claimed is decided by Arb balls or by exact integers.

```
cd solution/verify    # exact algebra on the seeds (Part 0), about 1 min in total; the first script builds seed_gram.pkl, which others read; keep verify/ and arb/ side by side, verify_seed_positivity.py uses arb/ringadm.py
python3 verify_seed_algebra.py; python3 verify_seed_axes.py; python3 verify_seed_horizon.py
python3 verify_seed_flat_end.py; python3 verify_seed_positivity.py; python3 verify_seed_charges.py
python3 check_contact_spin.py ricci; python3 check_contact_spin.py contact
# comparison family and sigma model (Part 2)
python3 verify_cht_exact.py alg; python3 verify_cht_exact.py hor; python3 verify_cht_exact.py kappa
python3 verify_cht_ricci_modp.py; python3 verify_sigma_identity.py; python3 verify_sigma_model.py; python3 verify_cht_is_ps.py
python3 verify_cht_rank.py; python3 check_cht_numeric.py
python3 check_durkee_orbit.py                       # Part 6
cd ../arb             # Theorem 5.1 and (S5)(a)
python3 ringpoly.py; python3 ringadm.py             # exact polynomials, 0.1 s each
python3 contact_separated.py                        # (S5)(a) again, with functions of one variable, less than 1 s
python3 certify_4096.py                             # the contact (S5)(a) and all certificates (C1)-(C8), less than 1 min on 16 processes
python3 check_exterior_point.py; python3 check_interior_point.py; python3 check_residual_point.py   # comparison with brute force on the raw metric
```

The second program for (C1)–(C8) is separate: `bash solution/second_code/run_all.sh certificates` (4 min on 8 processes; without the argument it also runs its tests, negative controls and other precisions, 8 min; logs in `second_code/out/`).

Results, with the prior values, are in the table of §5.8, in `arb/out/certify_4096.txt` and in `second_code/out/`.

## F. Limits

* The reviews were made by language models. They were adversarial and used their own code.
* Theorem 5.1 ($N=4096$) is computer-assisted. Its inequalities (C1)–(C8) are proved by two programs that were written independently of each other: about 1100 lines in `arb/` and about 2500 lines in `second_code/`. Both use the libraries FLINT/Arb and `python-flint`, so an error in these libraries could affect both. For $N\ge N_0$ only exact computer algebra is used, and (S5)(a). The shortest proof of (S5)(a) is the second one in §5.8 (interval arithmetic for functions of one variable, about 100 lines); the prior package proves it by exact algebra.
* $N_0$ is not effective. For $N$ between $4096$ and $N_0$ nothing nonlinear is claimed.
* The amplitude range $s_2$ is not quantified. The metrics are small deformations of Pomeransky–Sen'kov rings that are close to extremality ($t_b\approx.9457$; surface gravity times the length scale $k_{PS}$ is about $.014$). Nothing is said about the continuation of the family to large amplitude, about continuity of $s\mapsto t(s)$, or about stability.
* The proof gives existence near one curve of seeds ($\Omega_\psi=2\Omega_\phi$). Other rational ratios are not treated.

## G. Relation to earlier work

The problem asks whether there are regular, stationary, asymptotically flat vacuum black holes in $D=5$ whose continuous isometry group is exactly $\mathbb R\times U(1)$. The Main Theorem answers this with yes. The first four items below are the sources named in the problem statement.

* *Conjecture:* Reall, arXiv:hep-th/0211290 (Phys. Rev. D 68, 024024), §2.1. Reall also says what would be evidence for it: a parameter value at which a Myers–Perry black hole or a black ring "admits a stationary zero-mode that breaks the symmetry in the $\psi$ direction". This is the way followed here, on the doubly spinning ring. The zero mode is due to the prior package, where it was obtained conditionally on an analytic framework; new are the complete proof that it exists and the proof that a branch of exact solutions starts there.
* *Vacuum, approximate:* Emparan, Harmark, Niarchos and Obers, arXiv:0912.2352, §3.3, construct *helical black rings*: thin boosted black strings along closed helices $z_i=R_ie^{in_i\sigma}$ with integers $n_i\ge0$. If all $n_i$ are non-zero and different from each other, $\sum_an_a\partial_{\phi_a}$ is the only spatial Killing field. They write: "we have found stationary black holes that have exactly one spatial $U(1)$ in any $D\geq 5$. This provides constructive proof of the conjecture made in [Reall] that posited precisely this possibility." The construction is made to leading order of the blackfold expansion ("probe approximation"); that the solutions "will remain stationary also after backreaction effects are included" is stated there as an expectation, with a physical argument. The Main Theorem gives exact solutions, with a proof. They are not the helical rings. For $(n_1,n_2)=(1,2)$ the axial Killing field has the same weights as our $Z$, but such a helix is not invariant under $\psi\mapsto\psi+2\pi/N$, which is an isometry of our metrics. Helical rings are thin and, as the paper argues, have no internal spin and no regular extremal limit. Our solutions are small deformations of doubly spinning rings close to extremality; there the $S^2$ rotates with $\Omega_\psi=2\Omega_\phi$, and the deformation is compatible with this because $\theta=2\phi-\psi$ is constant along the generators of the horizon. We do not know whether the two families are connected.
* *Exact, with matter:* Katona and Lucietti, arXiv:2206.11782 (Commun. Math. Phys. 399 (2023) 1151–1201; the source list of the problem gives 405, 34), §1, §4.3 and Appendix D, classify the asymptotically flat supersymmetric black holes and solitons of five-dimensional minimal supergravity that have an axial symmetry preserving the Killing spinor. If the centres are not collinear, the Killing fields that commute with the supersymmetric one generate $\mathbb R\times U(1)$ and nothing more (other Killing fields are not considered there). For three centres they "present numerical evidence that solutions do exist": the parameter conditions are satisfied by examples, the inequality for smoothness outside the horizon is proved for the horizon topology $L(3,1)$ and tested numerically for $S^3$, and stable causality is tested numerically. To the authors' knowledge this is "the first explicit construction of higher-dimensional black holes with $\mathbb{R}\times U(1)$ symmetry (that are smooth on and outside the horizon)", and it "confirms Reall's conjecture for supersymmetric black holes". These solutions carry a Maxwell field, and their stationary Killing field is null on the horizon, so that the rigidity theorem, which motivated the conjecture, does not apply to them (this is noted in the paper). The solutions of the Main Theorem are vacuum solutions with a rotating, non-degenerate horizon. The Physics Commons submission #6244 (problem PC-12994, accepted) gives smooth supersymmetric black holes in the same theory with a single axial symmetry that is not triholomorphic and with an $L(3,1)$ horizon.
* *Survey:* Chruściel, Lopes Costa and Heusler, arXiv:1205.6112, §4.1, quote the conjecture for $D=5$ and the group "exactly" $\mathbb R\times U(1)$, cite arXiv:0912.2352 as support, and add that "it is conceivable that the rigidity results are sharp when providing only one" axial Killing vector. The solutions of the Main Theorem have only one.
* *Vacuum, linear:* Dias, Figueras, Monteiro, Reall and Santos, arXiv:1001.4527, §1 and §3.5, find numerically, for Myers–Perry black holes with equal angular momenta in $D=9$, a stationary zero mode that generically leaves only one rotational symmetry. They conjecture a family of black holes with a single rotational symmetry "that bifurcates from the cohomogeneity-1 MP black hole solution" there. In $D=5$ and $D=7$ they find no evidence of an instability. The mechanism is the one used here.
* *Method:* Adam, Kitchen and Wiseman [AKW], arXiv:1105.6347, showed that the harmonic Einstein (Einstein–DeTurck) equation is elliptic for stationary metrics, also where $T$ is spacelike, if the Killing fields that generate the motion of the horizon are kept and the metric on the orbit space is Riemannian; the horizon and the axes are treated as boundaries. Theorem 1.3 and §3.2 start from this observation. For static black holes the filled manifold, which has no boundary at the horizon, is standard: Headrick, Kitchen and Wiseman [HKW], arXiv:0905.1822, solve the Einstein–DeTurck equation on it numerically. For rotating black holes the same construction gives a smooth, non-degenerate, but complex metric on the filled manifold. It has been used in black hole thermodynamics since Gibbons and Hawking; Witten [W], arXiv:2111.06514, §4.5, describes it and shows that it is *allowable* (in the sense of Kontsevich and Segal) if and only if the Killing field that generates the horizon is timelike everywhere outside. (We know the work of Gibbons–Hawking and Kontsevich–Segal through [W] only; it was not opened.) In our case no single Killing field is timelike on the whole exterior, so the coefficient $b$ of $T+bZ$ has to depend on the point. New here, as far as we know, are: the use of the complex metric on the filled manifold for an elliptic problem, with one smooth complex operator on all sections, also where the horizon generator is not timelike; weighted spaces, the Gårding inequality and index 0; and the proof that on this curve the method works exactly up to $t_*$ when only one axial Killing field is kept (Proposition 1.4; the number $t_*$ itself is Result A of the prior package).
* *Other settings:* Black holes with a single Killing field, the generator of the horizon, are known in anti-de Sitter space: Dias, Horowitz and Santos, arXiv:1105.4167 (five dimensions, with scalar hair), and Dias, Santos and Way, arXiv:1505.04793 (four dimensions, without matter). They branch off from more symmetric rotating black holes at a stationary zero mode, the onset of a superradiant instability (of the scalar field in the first paper, of the metric in the second). This is also the mechanism used here. The nonlinear solutions are found numerically there (in the first paper for small black holes also by perturbation theory), and the second paper calls its solutions the black holes predicted by Reall. With Kaluza–Klein asymptotics, Katona, arXiv:2306.09933, extends the supersymmetric classification, and Dias, Ishii, Murata, Santos and Way, arXiv:2302.09085, construct helical black strings in six-dimensional Einstein gravity that branch off at the onset of a superradiant instability. Igata, Ishihara and Takamori, arXiv:1302.0291, found stable bound orbits of massless particles around singly spinning rings; the null orbit used here has zero energy and lives on doubly spinning rings (Part 6).
* *Search for newer results* (2026-12-27, INSPIRE-HEP and arXiv). By title only: papers citing the conjecture since January 2026 and papers with "black ring" in the title after June 2026; then the complete INSPIRE lists of the papers that cite the conjecture, arXiv:0912.2352 or arXiv:2206.11782 (343 different papers). By abstract: the two arXiv submissions with "black ring" from 25 November 2026 on (arXiv:2612.14969 and 2612.21390), and eleven papers of these lists whose titles suggested a relation. We found no exact asymptotically flat vacuum black hole in $D=5$ with a single axial Killing field. A recent preprint of Alexakis, arXiv:2612.32747, proves a uniqueness theorem in $3+1$ dimensions by extending a rotational Killing field from the horizon to the exterior; it does not concern $D=5$.

The passages named in this section were read in the arXiv sources. Of arXiv:1302.0291 we read the abstract and the introduction, of arXiv:1105.4167 and 1505.04793 also the passages about the onset of the instability, of arXiv:2306.09933, 2302.09085 and 2612.32747 the abstract only.

---

<!-- source: part1_B4.md -->

# Part 0. Seeds, filled manifold, function spaces

*Notation.* Some letters have more than one meaning. The table lists the cases that are most likely to confuse; the type of the object and the section decide.

| Letter | Usual meaning | Second meaning, and where |
|---|---|---|
| $j$ | coordinate on the orbit space (§0.1) | number of a harmonic, $\ell=jN$; matrix index |
| $u$ | PS parameter (§0.1, §5.2) | section of $S_s$, the unknown of the equations |
| $t$ | PS parameter | index of $g_{tt},g_{ti}$: the time $x^0$ |
| $s$ | rank of a tensor field, $s=1,2$ | amplitude of the nonlinear solution (Parts 3, 4); $\sin\alpha$ (§5.2) |
| $P$ | $P_t=g_t^{-1}(k,k)$ (§0.1); $\mathsf P$ its numerator (§5.2) | $1-x^2$ (§§2.3–2.5) |
| $K$ | the horizon generator $K_t=T+\Omega_tZ$ | second fundamental form (§5.1) |
| $\psi$ | polar angle (§0.1) | cutoff ((A3), §5.5) |
| $R$ | the reflection $(\tau,p)\mapsto(-\tau,p)$ (§0.2) | $R_0$, $R_\varepsilon$ with $\rho^2=PQR^2$ (§2.4); $x-y$ (Part 5); Durkee's length scale (Part 6); with indices, curvature |
| $D$ | $Dv=\mathcal L_{v^\sharp}g$ (1.1) | the scalar $D(t,s)$ (§3.3); the rectangle $D$ (Part 5); a connection (§5.1); $D_1,D_2$: norms of derivatives (§5.2) |
| $\beta$ | $(\beta h)_b=\nabla^ah_{ab}-\frac12\nabla_b\mathrm{tr}\,h$ (1.1) | component of the gauge field (§2.5); $\beta_0$: size of the lift (Part 3), coordinate of the base point $q_0$ (§5.2); 1-form in (4.2); curve parameter (Prop. 4.4); $j=\sin^2\beta$ (§5.2); coefficient in $g=\beta r+g_\perp$ (§5.4); the weight $1.1$ (§5.5); Durkee's polynomials $\alpha,\beta,\gamma$ (§§5.8, 6.1) |
| $\alpha$ | coefficient or component in a decomposition (§1.4, Lemma 4.6) | multi-index; component of the gauge field (§2.5); 1-form in (4.2); $x=\cos\alpha$ (§5.2); the numbers $\alpha_i$ (§5.4); Durkee's polynomial (§§5.8, 6.1) |
| $a$, $b$ | radii of the two planes at the end (S4) | $a$: contact constant (§1.4), sesquilinear form (§1.3), eigenvalue (§5.5); $b$: coefficient in $T+bZ$, label of a fibre metric (§1.3) |
| $\xi$ | a covector | $x+1$ in (S4); the DeTurck vector (Part 3) |
| $\Phi$, $\Psi$ | $\Psi_t$: diffeomorphisms (Lemma 0.2) | $\Phi$: sigma-model matrix (2.7), scaling map (Part 5); $\Phi,\Psi$: maps in Lemma 4.2, Durkee's momenta (Part 6) |
| $\sigma$ | the involution $u\mapsto R^*\overline{\widehat{\mathcal J}^*u}$ | parameter of a flow (§1.1, §3.2, §4.2); $\dot\rho/\rho$ (Part 2); the number $N(t_*-t)$ (§§5.7–5.8, $\sigma_*$) |
| $\mu,\nu,\lambda$ | $\mu$: volume of $\widehat e$ (§0.3); $\nu=u^2t$, $\lambda=u(1+t)$ | parameters of the comparison family (§2.6); $\mu$: mass coefficient (4.1), density $\sqrt{-\det g}$ (§5.3); $\nu$: conformal exponent (§2.5); $\lambda$: trial eigenvalue (§5.7) |
| $\eta$ | Minkowski metric | size of the finite-rank lift (§1.4, Part 5) |
| $\kappa$ | surface gravity | $\kappa^I$ (§1.4), $\kappa_c,\kappa_i$ (Part 5): auxiliary functions |
| $\gamma$ | $\gamma_*$: contact constant (§1.4) | meridional or spatial metric (Part 2, §5.2); a number (§5.4); a curve (§4.2) |
| $V,W$ | $W_s$: wave operators | $V$: compact perturbation (Theorem 1.6), gauge field (§2.5), quadratic form (§5.4); $V,W$: Kruskal coordinates (§4.2) |
| $p$ | a point | $p_1,p_2,p_3$: functions in (S1); squared radius (Part 2); slope $p=4(2s_D-1)$ (§5.5); trial polynomial $p(y)$ (§5.7); $\mathsf p=0.3700$ (§5.4) |
| $z$ | a point $z=(x,j)$ of the orbit space, meridional coordinates (§1.4, §5.8) | $z_1,z_2$: coordinates of the rectangle $D$ (Part 5), but frozen scaled coordinates in (5.3)–(5.5) |
| $e_0$ | unit normal $n$ of the slices (§5.1) | constant frame vector (§5.3); first basis vector of $\mathbb R^{15}$ (§§5.4–5.7) |
| $\zeta$, $\chi$ | cutoffs | $\zeta$: displacement $z-z(t)$ (§1.4); $\chi_A$: twist potentials (Part 2) |

$\mathcal X^m_N$ is the space of a single character $e^{iN\theta}$, $\mathcal X^m_{(N)}$ the real symmetry class of §0.3.

Conventions. Metrics are mostly plus. "T,Z-invariant" means invariant under the flows of $T$ and $Z$. $C$ denotes constants that may change from line to line; the parameters they depend on are stated. $O_\infty(r^{-p})$ means $|\partial^\alpha f|\le C_\alpha r^{-p-|\alpha|}$ for every multi-index, in Cartesian coordinates.

## 0.1 The seeds

For $0<t<1$ let $u=u(t)\in(0,1)$ be the root of $\sqrt t(1+u^2)=2u(1+t)$, and put $\lambda=u(1+t)$, $\nu=u^2t$, $G(z)=(1-z^2)(1+uz)(1+utz)$. Let $g_t$ be the Pomeransky–Sen'kov (PS) metric [PS, Eqs. (1)–(3)] with these parameters, with the sign flipped to mostly plus:
$$g_t=G_{IJ}(x,y)\,dX^IdX^J+\Lambda\Big(\frac{dx^2}{G(x)}-\frac{dy^2}{G(y)}\Big),\qquad \Lambda=\frac{2k_t^2H(x,y)}{(x-y)^2(1-\nu)^2},\qquad (X^I)=(x^0,\phi,\psi).$$
Here $x^0$ is the stationary time, $\phi$ the ring angle, $\psi$ the polar angle (both of period $2\pi$), $-1\le x\le1$, $-1/u\le y\le-1$, $(x,y)\neq(-1,-1)$. The scale $k_t>0$ is chosen so that the surface gravity is $\kappa=1$. Put $T=\partial_{x^0}$, $Z=\partial_\phi+2\partial_\psi$, $\theta=2\phi-\psi$, $k=d\theta$ and, at points where $\partial_\phi,\partial_\psi\ne0$ ("free points"), $P_t=g_t^{-1}(k,k)$. Note $k(T)=k(Z)=0$.

We use the coordinate $j=-u(1+y)/(1-u)\in[0,1]$ instead of $y$. The orbit space is then the fixed set
$$\mathcal R=[-1,1]_x\times[0,1]_j\setminus\{(-1,0)\}.$$
Its edges are: $x=\pm1$, where $\partial_\psi=0$; $j=0$ ($y=-1$), where $\partial_\phi=0$; and $j=1$ ($y=-1/u$), the horizon. The removed corner $(-1,0)$ is spatial infinity.

**Seed facts.** All are verified with $u$ and $w=\sqrt t$ symbolic, for the whole two-parameter balanced family, by the exact-algebra scripts named in brackets.

* **(S1)** $H(x,y)>0$ on the closed range of $(x,y)$ above [`verify_seed_positivity.py`; compare [CCG]]. The coefficients $G_{IJ}$ are smooth on $\mathcal R$: the apparent poles at $H(y,x)=0$ cancel. $G(\partial_\psi,\cdot)=0$ on $x=\pm1$ and $G(\partial_\phi,\cdot)=0$ on $j=0$. Moreover $-\det(G_{IJ})=\rho^2$ with $\rho^2=-4k_t^4G(x)G(y)/((x-y)^4(1-\nu)^2)$, which is positive off the edges. [`verify_seed_algebra.py`] Finally
$$G_{\phi\phi}=j\,p_1,\qquad G_{\psi\psi}=(1-x^2)\,p_2,\qquad G_{\phi\phi}G_{\psi\psi}-G_{\phi\psi}^2=j(1-x^2)\,p_3$$
with $p_1,p_2,p_3$ smooth and *positive on all of* $\mathcal R$, including the edges and the horizon $j=1$. [`verify_seed_positivity.py`: with $x=\frac{1-a}{1+a}$, $j=\frac1{1+b}$, $u=\frac1{1+c}$, $\sqrt t=\frac1{1+d}$ the numerators of $H,p_1,p_2,p_3$ are polynomials in $a,b,c,d$ without negative coefficients.]
* **(S2)** The metric has no conical singularity on the three axis edges when $\phi,\psi$ have period $2\pi$. [`verify_seed_axes.py`]
* **(S3)** There are constants $\Omega_\phi,\Omega_\psi$ with $\Omega_\psi=2\Omega_\phi$ such that $K_t=T+\Omega_tZ$, $\Omega_t=\Omega_\phi$, satisfies $G(K_t,\cdot)=0$ on $j=1$ for every $x$. The surface gravity, defined by $\kappa^2=\lim_{j\to1}(-G(K_t,K_t))/\mathrm{dist}^2$, is independent of $x$; for $k_t=1$ it is $\kappa=(1-u)(1-t)(1-u^2t)/[4u(1+t)(1+ut)]$. [`verify_seed_horizon.py`]
* **(S4)** (Flat end.) Put $L^2=2k_t^2(1-\lambda+\nu)/(1-\nu)$, $a^2=L^2(y^2-1)/(x-y)^2$, $b^2=L^2(1-x^2)/(x-y)^2$, $r^2=a^2+b^2$, and let $(a,\phi)$, $(b,\psi)$ be polar coordinates of two planes, with Cartesian coordinates $\mathbf x\in\mathbb R^4$. Then $g_t-\eta=O_\infty(r^{-2})$, the mixed components satisfy $g_t(T,\partial_i)=O_\infty(r^{-3})$, and the bounds are uniform for $t$ in compact subsets of $(0,1)$. *Proof.* With $\xi=x+1$, $\varsigma=-1-y$ one has $r^2=L^2(2+\varsigma-\xi)/(\xi+\varsigma)$. For the inverted coordinates $\mathbf x'=\mathbf x/r^2$ this gives $a'^2=\varsigma(2+\varsigma)/(L^2(2+\varsigma-\xi)^2)$ and $b'^2=\xi(2-\xi)/(L^2(2+\varsigma-\xi)^2)$. So $(\varsigma,\xi)\mapsto(a'^2,b'^2)$ is an analytic diffeomorphism near $0$ that maps axes to axes. Hence torus-invariant functions that are smooth in $(\xi,\varsigma)$ are smooth in $\mathbf x'$ near $\mathbf x'=0$. By (S1), (S2) and the factor $(x-y)^{-2}=(\xi+\varsigma)^{-2}$, the tensor $|\mathbf x'|^4\,g_t|_{dx^0=0}$ is a smooth torus-invariant symmetric tensor $s'$ near $\mathbf x'=0$. The leading-order check of `verify_seed_flat_end.py` shows that $s'(0)$ is the Euclidean metric. Since $-1$ belongs to the torus, $s'$ has no odd Taylor terms, so $s'-s'(0)=O(|\mathbf x'|^2)$ with the corresponding derivative bounds, and inverting back gives $g_{ij}-\delta_{ij}=O_\infty(r^{-2})$. The function $G_{00}+1$ is smooth in $\mathbf x'$ and vanishes at $0$. $G_{0\phi}$ and $G_{0\psi}$ are smooth and divisible by $\varsigma$ and $\xi$ respectively, so $G_{0\phi}d\phi$ is a smooth function times $a'^2d\phi=r^{-4}a^2d\phi$, whose Cartesian components are $O_\infty(r^{-3})$; the same holds for $\psi$. $\square$
* **(S5)** (The null contact.) There is a number $t_*\in(0.9458505407970484632,0.9458505407970484633)$ with the following properties.
  (a) $P_t>0$ at every free point if $t_*-\frac{0.57}{4096}\le t<t_*$. For $t=t_*$ there is exactly one point $z_*$ of the open rectangle with $P_{t_*}(z_*)=0$; the Hessian of $P_{t_*}$ there is positive definite, and $P_{t_*}>0$ at all other free points. Moreover $\partial_tP_t(z_*)|_{t=t_*}<0$.
  (b) $P_t>0$ at every free point also for $0<t<t_*-\frac{0.57}{4096}$, and for $t_*<t<1$ one has $P_t<0$ at some free point.
  Statement (a) is proved in §5.8 from the metric alone, by ball arithmetic, in two ways; the second proof needs only functions of one variable. The Main Theorem uses only (a). Statement (b) is quoted from the prior package (Result A, exact algebra, `proof.md` §I.1, II.1, II.3; it contains another proof of (a)). We use (b) only for the parameters $t$ outside $[t_*-\frac{0.57}{4096},t_*]$ in the statements of Theorems 1.3, 1.6, 1.7 and of Propositions 1.4, 1.5, and in remarks that call $t_*$ the first such parameter (Sections A and C, Part 6); these are not part of the proof.

## 0.2 The filled manifold and the encoding

Let $\widehat M$ be $\mathcal R\times(\mathbb R/2\pi\mathbb Z)^3_{(\tau,\phi,\psi)}$ with the circle of $\tau$ collapsed on $j=1$, that of $\phi$ on $j=0$ and that of $\psi$ on $x=\pm1$. The smooth structure is the one in which $\sqrt{1-j}\,e^{i\tau}$, $\sqrt j\,e^{i\phi}$, $\sqrt{1\mp x}\,e^{i\psi}$ are smooth near the respective edges. $\widehat M$ is a smooth 5-manifold without boundary with a smooth action of $\mathbb T^3$, and it does not depend on $t$. The slice $\Sigma=\{\tau=0\}\cup\{\tau=\pi\}$ is not needed; we write $\Sigma^\circ=\{j<1\}/S^1_\tau$ for the open spatial slice $\{x^0=0\}$ of the exterior $\mathcal E=\mathbb R_{x^0}\times\Sigma^\circ$, which includes the axes. On the end, $\widehat M\cong S^1_\tau\times\{|\mathbf x|>R_0\}$. The locus $\mathcal H=\{j=1\}\cong S^1_\phi\times S^2_{(x,\psi)}$ has codimension 2.

**Smooth invariant tensors.** A $\mathbb T^3$-invariant function on $\widehat M$ is smooth iff it is a smooth function on $\mathcal R$ up to the edges (Whitney's theorem on even functions, in each radial variable). Let $e\in\{1-j,\,j,\,1\mp x\}$ be the squared radius of an edge with angle $\vartheta$, and put $X=\sqrt e(\cos\vartheta,\sin\vartheta)$. From $de=2X\cdot dX$, $e\,d\vartheta=X_1dX_2-X_2dX_1$ and $e\,d\vartheta^2+de^2/(4e)=|dX|^2$ one gets
$$eA_1\,d\vartheta^2+\frac{B_1}{4e}\,de^2=A_1|dX|^2+\frac{B_1-A_1}{4e}\,de^2 .$$
So an invariant tensor $\mathfrak h_{IJ}d\theta^Id\theta^J+\mathfrak h_{xx}dx^2+2\mathfrak h_{xj}dx\,dj+\mathfrak h_{jj}dj^2$ is smooth on $\widehat M$ if the $\mathfrak h_{IJ}$ are smooth on $\mathcal R$ and vanish on the edges where $\partial_I$ or $\partial_J$ vanishes; $(1-x^2)\mathfrak h_{xx}$, $j(1-j)\mathfrak h_{jj}$ and $\mathfrak h_{xj}$ are smooth on $\mathcal R$; and on each edge the *cone condition* $A_1=B_1$ holds. $\hfill(0.1)$

**Encoding.** Fix a cutoff $\zeta(j)$, $\zeta=1$ for $j\ge9/10$, $\zeta=0$ for $j\le7/10$, and put $Y_t=T+\zeta\,\Omega_tZ$. (The contact orbit has $j(z_*)=0.6350$, so $Y_t=T$ near it.) For a $T$-invariant covariant tensor field $h$ on $\mathcal E$ of rank $s$ (complex values allowed) let $E_th$ be the $S^1_\tau$-invariant tensor field on $\widehat M\setminus\mathcal H$ whose components at $(\tau,p)$ are those of $h$ at $(0,p)$, with $i\,Y_t$ in place of $\partial_\tau$ in each slot, and with vectors tangent to $\Sigma^\circ$ unchanged:
$$(E_th)(\partial_\tau,\dots,V,\dots)=h(iY_t,\dots,V,\dots),\qquad V\in T\Sigma^\circ .$$
$E_t$ is a bijection from $T,Z$-invariant tensor fields on $\mathcal E$ onto $S^1_\tau\times U(1)_Z$-invariant tensor fields on $\widehat M\setminus\mathcal H$. We call $h$ **regular** if $E_th$ extends to a $C^\infty$ field on $\widehat M$. (In Part 4 we show that a metric $g$ with $E_tg$ regular and close to $E_tg_t$ extends to a smooth, indeed analytic, Lorentzian metric across a bifurcate Killing horizon.) Let $R(\tau,p)=(-\tau,p)$. Then $h$ is real iff $R^*\overline{E_th}=E_th$. The simultaneous reversal $\mathcal J:(x^0,\phi,\psi)\mapsto-(x^0,\phi,\psi)$ is an isometry of $g_t$ with $\mathcal J_*Y_t=-Y_t$. With $\widehat{\mathcal J}(\tau,\phi,\psi)=-(\tau,\phi,\psi)$ we have $E_t\mathcal J^*=\widehat{\mathcal J}^*E_t$.

**Lemma 0.1.** $\widehat g_t:=E_tg_t$ extends to a smooth complex symmetric 2-tensor on $\widehat M$, depending smoothly on $(t,p)$. It satisfies $R^*\overline{\widehat g_t}=\widehat g_t$. Near $\mathcal H$ and for large $r$ its real part is positive definite.

*Proof.* Off $j=1$ smoothness follows from (S1), (S2) and (0.1). For $j\ge9/10$ we have $Y_t=K_t$, and
$$\widehat g_t=-G(K_t,K_t)d\tau^2+2i\,G(K_t,\partial_A)d\tau\,d\phi^A+G_{AB}d\phi^Ad\phi^B+\Lambda(\cdots),\qquad \phi^A\in\{\phi,\psi\}.$$
By (S3), $G(K_t,\cdot)$ is smooth and vanishes on $j=1$, so the coefficients are $(1-j)$ times smooth functions. The cone condition at $j=1$ is $\kappa=1$. So (0.1) applies, also at the corners. Reality is clear from the definition. The real part near $\mathcal H$ is $-G(K_t,K_t)d\tau^2$ plus the metric induced on the slice. Here $-G(K_t,K_t)=(1-j)\cdot(\text{positive})$ because $\kappa=1$. By (S1) the restriction of $G$ to $\mathrm{span}(\partial_\phi,\partial_\psi)$ is positive definite at $j=1$, $|x|<1$. At the corners $j=1$, $x=\pm1$ its kernel is spanned by the collapsing field $\partial_\psi$, with $G_{\psi\psi}/(1-x^2)=p_2>0$ and $G_{\phi\phi}=p_1>0$. Together with the cone conditions this gives positivity at and near $\mathcal H$. For large $r$, use (S4). $\square$

**Lemma 0.2 (one end for all $t$).** Let $I\subset(0,1)$ be a compact interval and $t_0\in I$. There is a smooth family of diffeomorphisms $\Psi_t$ of $\widehat M$, $t\in I$, $\Psi_{t_0}=\mathrm{id}$, commuting with $\mathbb T^3$, $\widehat{\mathcal J}$ and $R$ and equal to the identity outside a small neighbourhood of infinity, such that the Cartesian coordinates $\mathbf x_t$ of (S4) satisfy $\mathbf x_t\circ\Psi_t=\mathbf x_{t_0}$ for $|\mathbf x_{t_0}|$ large, uniformly in $t\in I$.

*Proof.* By (S4) the inverted coordinates satisfy $a_t'=f_1a'_{t_0}$, $b'_t=f_2b'_{t_0}$, where $f_1,f_2>0$ are smooth functions of $t$ and of $(\xi,(1-u)j/u)$, hence of $(a'^2_{t_0},b'^2_{t_0})$. So $F_t=\mathbf x'_t\circ(\mathbf x'_{t_0})^{-1}$ is a smooth family of torus-equivariant diffeomorphisms near $0\in\mathbb R^4$ with $F_t(0)=0$, $F_{t_0}=\mathrm{id}$, commuting with the reflection of both angles. The family $F_t^{-1}$ is generated by the time-dependent vector field $V_t=-(DF_t)^{-1}\partial_tF_t$, which is smooth near $0$, equivariant, and vanishes at $0$. Multiply $V_t$ by an invariant cutoff equal to 1 near $0$ and let $\Psi_t$ be the flow from time $t_0$. The flow fixes $0$, so it agrees with $F_t^{-1}$ on a smaller neighbourhood of $0$, uniformly for $t\in I$. $\square$

$\Psi_t$ also acts on $\mathcal E=\mathbb R\times\Sigma^\circ$ (trivially on $x^0$) and commutes with $T,\partial_\phi,\partial_\psi$ and with $E_t$. **From now on $g_t$ denotes $\Psi_t^*g_t$ for $t\in I$**, where $I$ is a compact interval that contains all parameters in use: $I=[t_0,t_*]$ with the $t_0$ of §1.4 for the statements about large $N$, and $I=[t_*-\frac{0.57}{4096},t_*]$, with base point $t_0:=t_*$ in Lemma 0.2, for $N=4096$. (The intervals called $I$ in Parts 3 and 5 are contained in it. For statements about a single $t\in(0,1)$, such as Theorems 1.3, 1.6 and 1.7, take $I=\{t\}$, $\Psi_t=\mathrm{id}$.) All the statements (S1)–(S5) and Lemma 0.1 are unchanged (the coordinates $x,j$ being pulled back), nothing changes away from the end, and on the end $g_t-\eta=O_\infty(r^{-2})$ in the *fixed* Cartesian coordinates $\mathbf x=\mathbf x_{t_0}$, uniformly and smoothly in $t\in I$. So all operators below act between fixed spaces and depend continuously on $t$ in operator norm.

## 0.3 Function spaces

Fix a Riemannian metric $\widehat e$ on $\widehat M$, invariant under $\mathbb T^3$, $\widehat{\mathcal J}$ and $R$, equal to $d\tau^2+|d\mathbf x|^2$ for large $r$, with volume $\mu$ and Levi-Civita connection $\widehat\nabla$. Let $\langle r\rangle\ge1$ be a smooth invariant function equal to $r$ for large $r$. Let $S_1=T^*_{\mathbb C}\widehat M$ and $S_2=\mathrm{Sym}^2T^*_{\mathbb C}\widehat M$. For $m\ge0$ define, on $S^1_\tau\times U(1)_Z$-invariant sections of $S_s$,
$$\|u\|^2_{\mathcal X^m}=\sum_{i\le m}\int_{\widehat M}\langle r\rangle^{2i-2}|\widehat\nabla^iu|^2d\mu,\qquad \|f\|^2_{\mathcal Y^m}=\sum_{i\le m}\int_{\widehat M}\langle r\rangle^{2i+2}|\widehat\nabla^if|^2d\mu ,$$
and let $\mathcal X^m,\mathcal Y^m$ be the completions of the smooth compactly supported invariant sections. On the end these are the usual weighted Sobolev spaces $W^{m,2}_{-1}$, $W^{m,2}_{-3}$ of $\mathbb R^4$. $\mathcal X^1$ is the energy space: by Hardy's inequality in $\mathbb R^4$, $\int r^{-2}|u|^2\le\int|\partial u|^2$ for compactly supported $u$, so
$$\|u\|^2_{\mathcal X^1}\le C\Big(\int|\widehat\nabla u|^2d\mu+\int\langle r\rangle^{-4}|u|^2d\mu\Big).\tag{0.2}$$
We write $\|u\|_w^2=\int\langle r\rangle^{-2}|u|^2d\mu$. The fibre metrics used below agree with the one induced by $\widehat e$ on the end, so all fibre norms are uniformly equivalent; constants $C,c$ absorb the equivalence factors. The $L^2(\mu)$ pairing gives a continuous dense inclusion $\mathcal Y^m\subset(\mathcal X^1)^*$.

*Scaling on the end.* With $A_\varrho=\{\varrho<r<4\varrho\}$ and $u_\varrho(\mathbf x)=u(\varrho\mathbf x)$, the $\mathcal X^m$-norm over $A_\varrho$ is uniformly equivalent to $\varrho\|u_\varrho\|_{W^{m,2}(A_1)}$ and the $\mathcal Y^m$-norm to $\varrho^3\|f_\varrho\|_{W^{m,2}(A_1)}$. $\hfill(0.3)$

**The symmetry classes.** For $N\ge1$ let $\mathcal X^m_{(N)}\subset\mathcal X^m$ be the real subspace of $u$ that are invariant under $S^1_\tau\times U(1)_Z$, under the rotation $\psi\mapsto\psi-2\pi/N$ (so $\theta\mapsto\theta+2\pi/N$) and under $\widehat{\mathcal J}^*$, and that satisfy $R^*\bar u=u$; similarly $\mathcal Y^m_{(N)}$. By Fourier decomposition in the torus $\mathbb T^2_{(\phi,\psi)}$ every $U(1)_Z$-invariant $u$ is a sum $u=\sum_{\ell\in\mathbb Z}u_\ell$ with
$$\mathcal L_{\partial_\phi}u_\ell=2i\ell\,u_\ell,\qquad \mathcal L_{\partial_\psi}u_\ell=-i\ell\,u_\ell\qquad(\text{"character }e^{i\ell\theta}\text{"}),\tag{0.4}$$
because the characters of $\mathbb T^2$ that are trivial on the subgroup generated by $Z$ are exactly the powers of $e^{i\theta}$. For $u\in\mathcal X^m_{(N)}$ only $\ell\in N\mathbb Z$ occur, and $\widehat{\mathcal J}^*u_\ell=u_{-\ell}=R^*\overline{u_\ell}$. The projections $u\mapsto u_\ell$ are averages over the compact group $\mathbb T^2$; they are bounded on all the spaces above and commute with every operator that commutes with $\mathbb T^2$.

---

# Part 1. Step B4: Fredholm theory when only $T$ and $Z$ are Killing

On a Ricci-flat background $g$ let $W_1v=-\Box v$ on covectors and $(W_2h)_{ab}=-\Box h_{ab}-2R_{acbd}h^{cd}$ on symmetric 2-tensors. (Sign of the curvature: $R_{abab}>0$ for orthonormal $e_a,e_b$ on a round sphere. We also write $(\mathrm{Riem}\,h)_{ab}=R_{acbd}h^{cd}$.) With $(\beta h)_b=\nabla^ah_{ab}-\frac12\nabla_b\mathrm{tr}\,h$ and $Dv=\mathcal L_{v^\sharp}g$ one has [SW, Eq. (7); prior `proof.md` (21)]
$$2\,\mathrm{Ric}'(h)=W_2h+D\beta h,\qquad \beta D=-W_1,\qquad \beta W_2=W_1\beta .\tag{1.1}$$
$W_2$ is the linearization at $g$ of the Einstein–DeTurck operator $2\mathrm{Ric}(g')-\mathcal L_{\xi}g'$ with reference metric $g$ (Part 3). For $T,Z$-invariant regular fields put $\mathcal W_{s}(E_th):=E_t(W_{s,g_t}h)$; this defines the encoded operator $\mathcal W_s=\mathcal W_{s,t}$ on invariant fields.

## 1.1 The elliptic extension

**Lemma 1.1 (timelike combinations).** Let $0<t<1$ and $p\in\Sigma^\circ$. If $p$ is a free point, some $T+bZ$ ($b\in\mathbb R$) is timelike at $p$ iff $P_t(p)>0$. If $p$ lies on an axis, some $T+bZ$ is timelike at $p$.

*Proof.* At a free point the span $V$ of $T,\partial_\phi,\partial_\psi$ is a 3-dimensional Lorentzian space (its orthogonal complement is meridional and positive definite). The covector $k$ annihilates $\mathrm{span}(T,Z)$, so $k^\sharp\in V$ spans the orthogonal complement of $\mathrm{span}(T,Z)$ in $V$. Hence $\mathrm{span}(T,Z)$ is Lorentzian iff $k^\sharp$ is spacelike, i.e. $P_t(p)>0$. If the plane is Lorentzian, it contains timelike vectors $cT+b'Z$, and $c\ne0$ because $Z\neq0$ is spacelike: the $\mathbb T^2$ orbits are spacelike since $G$ restricted to $\mathrm{span}(\partial_\phi,\partial_\psi)$ is positive definite at free points by (S1) (compare the stable causality result of [CS]). On an axis, let $\partial_A$ be a collapsing field. The tangent space splits orthogonally into the plane rotated by $\partial_A$ (positive definite), the meridional direction along the axis, and $\mathrm{span}(T,\partial_B)$, where $\partial_B$ is the other field; at the centre $x=1,j=0$, where both collapse, it splits into two rotation planes and $\mathbb RT$. So $\mathrm{span}(T,\partial_B)$ is Lorentzian and equals $\mathrm{span}(T,Z)$, respectively $T$ is timelike. $\square$

**Lemma 1.2 (constant complex change of the time coordinate).** Let $\mathcal D(g,h)$ be a differential expression whose components in any coordinates are universal polynomials in $g_{\mu\nu}$, $(\det g)^{-1}$, $h$ and their partial derivatives, and which is natural under linear coordinate changes. Let the components of $g,h$ in coordinates $(x^0,x^i)$ be independent of $x^0$. For $c\in\mathbb C\setminus\{0\}$ let $A_c$ multiply every component by $c^{\#\{\text{indices }0\}}$. Then, with $\partial_0=0$ throughout, $\mathcal D(A_cg,A_ch)=A_c\mathcal D(g,h)$.

*Proof.* For real $c\neq0$ this is naturality under $x^0=c\,x'^0$. Both sides are Laurent polynomials in $c$, so the identity holds for all complex $c\ne0$. $\square$

**Theorem 1.3 (elliptic extension).** Let $0<t<t_*$ and $s\in\{1,2\}$. There is a linear differential operator $\widehat W_s$ of order 2 with smooth coefficients on all sections of $S_s\to\widehat M$ such that:
1. $\widehat W_su=\mathcal W_su$ for every smooth $S^1_\tau\times U(1)_Z$-invariant $u$.
2. $\widehat W_s$ commutes with $\mathbb T^3$, with $\widehat{\mathcal J}^*$ and with $u\mapsto R^*\bar u$.
3. Its principal symbol is $q(\xi,\xi)\,\mathrm{Id}$ with a smooth complex symmetric $q$, and there is $c>0$ with $\mathrm{Re}\,q(\xi,\xi)\ge c|\xi|^2_{\widehat e}$ for all real covectors $\xi$ on $\widehat M$.
4. For large $r$, in Cartesian components, $\widehat W_s=-\partial_\tau^2-\Delta_{\mathbb R^4}+a^{ij}\partial_i\partial_j+a^i\partial_i+a^0$ with $a^{ij}=O_\infty(r^{-2})$, $a^i=O_\infty(r^{-3})$, $a^0=O_\infty(r^{-4})$.

The starting point is known: Adam, Kitchen and Wiseman [AKW] observed that the harmonic Einstein equation for stationary metrics is elliptic, also inside ergoregions, if Killing fields are kept whose span contains the horizon generators and if the metric on the orbit space is Riemannian; the horizon and the axes are then boundaries of the orbit space. What is needed here in addition is an operator on *all* sections over a manifold without boundary, up to and including the filled horizon, that agrees with $\mathcal W_s$ on invariant sections; and the exact range of $t$ in which this is possible when only $T$ and $Z$ are kept.

*Proof.* We construct such operators on the members of an open cover of $\widehat M$ by $\mathbb T^3$- and $\widehat{\mathcal J}$-invariant sets and glue. *Gluing:* if $\widehat W^{(\alpha)}$ on $O_\alpha$ have properties 1–3 with symbols $q_\alpha$, and $(\chi_\alpha)$ is an invariant partition of unity, then $\sum\chi_\alpha\widehat W^{(\alpha)}$ has them with $q=\sum\chi_\alpha q_\alpha$, since each $\widehat W^{(\alpha)}$ acts on invariant fields as $\mathcal W_s$ and since a convex combination of symbols with positive real part has positive real part. Finitely many sets suffice, because the part of $\widehat M$ outside the two regions (a), (c) below is compact.

(a) *Horizon collar.* By Lemma 0.1 there is $\delta_0\in(0,1/10)$ such that $\mathrm{Re}\,\widehat g_t>0$ on the compact set $\{j\ge1-\delta_0\}$. Take $O_{\mathcal H}=\{j>1-\delta_0\}$. (Near $t_*$ this $\delta_0$ must be small: at $t=0.9457158$ the generator $K_t$ is spacelike at some points with $j\approx0.974$. The points with $9/10\le j\le1-\delta_0$, where also $\zeta=1$, are covered by (b); there the change of frame $J_p$ contains $\zeta\Omega_t$.) The coordinates $x^0$, $\phi-\Omega_\phi x^0$, $\psi-\Omega_\psi x^0$ satisfy $\partial_{x^0}=K_t$, and $T,Z$-invariant tensors have components independent of $x^0$ in them. By Lemma 1.2 with $c=i$, $\mathcal W_s$ acts on invariant tensors as the operator $W_{s}$ built from the complex metric $\widehat g_t$. This operator is defined on all tensors over $O_{\mathcal H}$ and has smooth coefficients by Lemma 0.1 ($\mathrm{Re}\,\widehat g_t>0$, so $\widehat g_t$ is invertible). Its principal symbol is $\widehat g_t^{-1}(\xi,\xi)$. For a complex symmetric matrix $A+iB$ with $A>0$ one has $(A+iB)^{-1}=A^{-1/2}(1+iC)^{-1}A^{-1/2}$, $C=A^{-1/2}BA^{-1/2}$ real symmetric, and $\mathrm{Re}(1+iC)^{-1}=(1+C^2)^{-1}>0$. By compactness of $\{j\ge1-\delta_0\}$, Property 3 holds on $O_{\mathcal H}$. Property 2 follows from naturality and Lemma 0.1.

(b) *Interior points.* Let $p\in\Sigma^\circ$. By (S5) and Lemma 1.1 there is $b_p$ with $Y_p=T+b_pZ$ timelike at $p$, hence on a $\mathbb T^2$- and $\mathcal J$-invariant neighbourhood $O_p\subset\Sigma^\circ$ of the orbit of $p$ (note $\mathcal J_*Y_p=-Y_p$). The map $\mathbb R\times O_p\to\mathcal E$, $(\sigma,q)\mapsto \mathrm{Fl}^{Y_p}_\sigma(0,q)$, is a diffeomorphism onto its image, and the pull-back of $g_t$ does not depend on $\sigma$. A $T,Z$-invariant tensor pulls back to a tensor with $\sigma$-independent components, namely its components at $\sigma=0$ with $\partial_\sigma\leftrightarrow Y_p$. Dropping $\partial_\sigma$ in $W_{s,g_t}$ gives a real differential operator $W^{(p)}$ over $O_p$ with smooth coefficients. Its principal symbol is $g_t^{-1}(\hat\xi,\hat\xi)$, where $\hat\xi$ is the extension of $\xi\in T^*O_p$ with $\hat\xi(Y_p)=0$. This is positive for $\xi\ne0$ because $\hat\xi$ annihilates a timelike vector. The components with respect to $(iY_t,T\Sigma^\circ)$ used by $E_t$ and those with respect to $(Y_p,T\Sigma^\circ)$ are related by a smooth invertible bundle map $J_p$ over $O_p$ (since $Y_t=Y_p+(\zeta\Omega_t-b_p)Z$ and $Z$ is a smooth vector field tangent to $\Sigma^\circ$). Put $\widehat W^{(p)}=J_pW^{(p)}J_p^{-1}-\mathcal L_{\partial_\tau}^2$ on $S^1_\tau\times O_p$. The last term vanishes on invariant fields, and the symbol is now positive on all covectors. Property 2 holds because $W^{(p)}$ is real, $\mathcal J$ is an isometry preserving the line field of $Y_p$, and $R^*\bar u=u$ expresses reality.

(c) *End.* For $r>R_0$ take $b=0$: $T$ is timelike by (S4), $Y_t=T$ there, and the construction of (b) applies on the whole end. Property 4 follows from (S4), because the coefficients of $W_{s,g_t}$ in Cartesian coordinates are $-g^{ij}$, terms linear in $\partial g$, and terms linear in $\partial^2g$ or quadratic in $\partial g$. $\square$

*Remark.* In (b) the operator $W^{(p)}$ is real and is built with a *constant* co-rotation speed $b_p$. The change of frame $J_p$ contains the factor $i$ and the function $\zeta(j)\Omega_t$. So the encoded operator $\widehat W^{(p)}$ has complex lower-order coefficients in general; they are smooth, and Proposition 1.5 allows them. In the collar the operator is the one of a smooth complex metric with $\mathrm{Re}\,\widehat g_t^{-1}>0$. No co-rotating coordinates with a variable speed are used; this replaces formula (C1) of the prior notes.

## 1.2 Where the null-packet obstruction sits

The log of the prior package (its file `log.md`, entry 2026-12-24T12:24:45Z) states that "high-character null packets obstruct the ordinary elliptic implicit-function estimate". The following proposition says exactly when this happens.

**Proposition 1.4.** Let $0<t<1$.
1. If $t<t_*$ there is no obstruction: by Theorems 1.3, 1.6 and 1.7 $\mathcal W_{s,t}:\mathcal X^{m+2}\to\mathcal Y^m$ is elliptic and Fredholm of index 0, without loss of derivatives.
2. If $t\ge t_*$ then for every $N\ge1$ the operator $\mathcal W_{s,t}$ is not Fredholm from the closed subspace of $\mathcal X^2$ with characters in $N\mathbb Z$ to $\mathcal Y^0$. In particular the linearized Einstein–DeTurck operator at $g_t$ is not Fredholm on the class of $T,Z$-invariant tensors, and the implicit function theorem cannot be applied to it in these spaces.

*Proof of 2.* First, $\mathcal W_{s,t}:\mathcal X^2\to\mathcal Y^0$ is defined and bounded for every $t\in(0,1)$: parts (a) and (c) of the proof of Theorem 1.3 do not use $t<t_*$, and elsewhere construction (b) with $b_p=0$ gives an operator with smooth coefficients that agrees with $\mathcal W_{s,t}$ on invariant fields. (Only the positivity of the symbol is lost.) For $t\ge t_*$ the function $P_t$ vanishes at some free point $p$: for $t=t_*$ this is (S5)(a); for $t>t_*$, $P_t$ is negative somewhere by (S5)(b) and tends to $+\infty$ at the axes, since $k$ does not vanish on the collapsing fields. Let $z$ be meridional coordinates centred at $p$ and consider $u_\ell=\ell^{-3/2}e^{i\ell\theta}\chi(\ell^{1/2}z)v$, with $v$ a fixed torus-invariant frame tensor, $\chi$ a bump function and $\ell\in N\mathbb N$, $\ell\to\infty$. Then $\|u_\ell\|_{H^2}$ is bounded above and below, and $u_\ell\rightharpoonup0$ in $H^2$. Since $k^\sharp$ is tangent to the orbits, $\mathrm{div}\,k^\sharp=0$, and
$$\mathcal W_su_\ell=e^{i\ell\theta}\big[\ell^2P_t+\ell\,O(1)+O(1)\partial_z^2+O(1)\partial_z+O(1)\big]\,\ell^{-3/2}\chi(\ell^{1/2}z)v .$$
On the support, $|P_t|\le C\ell^{-1/2}$. So the bracket is $O(\ell^{3/2})$ and $\|\mathcal W_su_\ell\|_{L^2}\le C\ell^{3/2}\ell^{-3/2}\ell^{-1/2}\to0$. A bounded sequence that tends weakly but not strongly to zero and is mapped to a null sequence excludes a finite-dimensional kernel together with closed range. $\square$

The zero modes used in this work occur at $N(t_*-t)\in(0.54,0.57)$, respectively $N(t_*-t)\to\sigma_*=0.5527\ldots$ for large $N$. So $t<t_*$ and case 1 applies. The price is that the ellipticity constant $c$ in Theorem 1.3 degenerates like the local minimum $\underline P(t)$ of $P_t$ near $z_*$, and $\underline P(t)\sim\gamma_*/N$ (see §1.4). At a fixed $N$ this is harmless. The estimates that must be uniform over all harmonics $jN$, $j\ge1$, at that fixed $N$ are those of Theorem 1.8 below; there the high-character packets have energy at least $jN\,\underline P(t)\ge j(\gamma_*-\eta)$ near the contact orbit and are therefore *more* positive, not less.

## 1.3 Gårding inequality and index

Let $\langle\cdot,\cdot\rangle_b$ be any smooth Hermitian metric on $S_s$, invariant under $\mathbb T^3$, $\widehat{\mathcal J}$ and compatible with $R^*\bar{\ }$, equal to the one induced by $\widehat e$ for large $r$. For smooth invariant compactly supported $u,v$ put $a(u,v)=\int_{\widehat M}\langle\widehat W_su,v\rangle_b\,d\mu$.

**Proposition 1.5 (Gårding inequality).** Let $t<t_*$. Then $a$ extends to a bounded sesquilinear form on $\mathcal X^1$, and there are $c,C>0$ (depending on $t,s,b$) with
$$\mathrm{Re}\,a(u,u)\ \ge\ c\|u\|^2_{\mathcal X^1}-C\int_{\widehat M}\langle r\rangle^{-4}|u|^2d\mu\qquad(u\in\mathcal X^1).\tag{1.2}$$

*Proof.* Integrating the second-order part by parts gives
$$a(u,v)=\int\big[q^{ij}\langle\widehat\nabla_iu,\widehat\nabla_jv\rangle_b+\langle B^i\widehat\nabla_iu,v\rangle_b+\langle B^0u,v\rangle_b\big]d\mu .$$
The coefficients $B^i,B^0$ are smooth and in general complex: they contain the first- and zeroth-order parts of $\widehat W_s$, derivatives of $q$, and the derivative of $b$. On compact sets they are bounded, and on the end $|B^i|\le Cr^{-3}$, $|B^0|\le Cr^{-4}$ by Theorem 1.3(4). There is no boundary term: $\widehat M$ has no boundary and $u,v$ have compact support. Boundedness on $\mathcal X^1$ is clear. For the principal part, $q=q_R+iq_I$ with $q_R,q_I$ real symmetric. For complex vectors $\mathsf v_i$ and symmetric $q_I$ the number $q_I^{ij}\langle\mathsf v_i,\mathsf v_j\rangle$ is real, so $\mathrm{Re}\,q^{ij}\langle\widehat\nabla_iu,\widehat\nabla_ju\rangle_b=q_R^{ij}\langle\widehat\nabla_iu,\widehat\nabla_ju\rangle_b\ge c_0|\widehat\nabla u|^2$ by Theorem 1.3(3). The complex lower-order terms satisfy
$$|\langle B^i\widehat\nabla_iu,u\rangle_b|+|\langle B^0u,u\rangle_b|\le C\langle r\rangle^{-3}|\widehat\nabla u||u|+C\langle r\rangle^{-4}|u|^2\le\tfrac{c_0}2|\widehat\nabla u|^2+C'\langle r\rangle^{-4}|u|^2 .$$
Now use (0.2). $\square$

**Theorem 1.6 (index zero).** Let $t<t_*$. The operator $\mathcal W_s:\mathcal X^1\to(\mathcal X^1)^*$ defined by $a$ is Fredholm of index 0. The same holds for its restriction to the closed subspace of all $u$ whose characters $e^{i\ell\theta}$ have $\ell$ in a given set $\mathfrak L\subset\mathbb Z$ (for example a single $\ell$; $N\mathbb Z$; $\{jN:j\ne0\}$; $\{jN:|j|\ge2\}$), and (over $\mathbb R$) to $\mathcal X^1_{(N)}$.

*Proof.* Let $V$ be multiplication by $C_V\langle r\rangle^{-4}$ with a constant $C_V$ so large that $C_V|u|_b^2\ge C|u|^2$, $C$ from (1.2). By (1.2), $\mathrm{Re}(a(u,u)+\langle Vu,u\rangle)\ge c\|u\|^2_{\mathcal X^1}$, so $\mathcal W_s+V$ is an isomorphism $\mathcal X^1\to(\mathcal X^1)^*$ by the Lax–Milgram theorem for bounded coercive sesquilinear forms. $V:\mathcal X^1\to(\mathcal X^1)^*$ is compact: the embedding $\mathcal X^1\to L^2(\langle r\rangle^{-4}\mu)$ is compact by Rellich's theorem on $\{r\le R\}$ and $\int_{r>R}r^{-4}|u|^2\le R^{-2}\|u\|^2_{\mathcal X^1}$. So $\mathcal W_s$ is an isomorphism plus a compact operator. All of this restricts to the subspaces listed, because $\mathcal W_s$, $V$ and the pairing commute with the group averages, and with $u\mapsto R^*\bar u$. $\square$

*Second proof of index 0 (used as a check).* On invariant regular fields $\int g_t(W_sh,h')\,d\mathrm{vol}_{g_t}$ (per unit $x^0$) is a symmetric bilinear form, because $W_s$ is formally self-adjoint for the nondegenerate Lorentzian pairing. In the encoded picture this is the bilinear form of the smooth complex nondegenerate pairing $\widehat g_t$ on $S_s$. So under the bundle isomorphism that relates this pairing to $\langle\cdot,\bar\cdot\rangle_b$ the transpose of $\mathcal W_s$ is $\mathcal W_s$ itself, and $\dim\mathrm{coker}=\dim\ker$ once the range is closed, which follows from (1.2) and Rellich's theorem. (This transposition maps the character $\ell$ to $-\ell$. On a single character combine it with $u\mapsto R^*\bar u$, which exchanges $\ell$ and $-\ell$ and commutes with $\mathcal W_s$.)

**Theorem 1.7 (regularity and decay).** Let $t<t_*$, $m\ge0$. If $u\in\mathcal X^1$ and $\mathcal W_su\in\mathcal Y^m$, then $u\in\mathcal X^{m+2}$ and $\|u\|_{\mathcal X^{m+2}}\le C(\|\mathcal W_su\|_{\mathcal Y^m}+\|u\|_w)$. Consequently $\mathcal W_s:\mathcal X^{m+2}\to\mathcal Y^m$ is Fredholm of index 0, with the same kernel as on $\mathcal X^1$, on each of the subspaces of Theorem 1.6. If $\mathcal W_su=0$ then $u$ is smooth on $\widehat M$ and $u\in\mathcal X^m$ for all $m$; in particular $|\partial^\alpha u|\le C_\alpha r^{-1-|\alpha|}$ on the end.

*Proof.* Let $f=\mathcal W_su$. Testing first with invariant $v$ and then averaging, using that $\widehat W_s$ commutes with $S^1_\tau\times U(1)_Z$, we see that $\widehat W_su=f$ as distributions on $\widehat M$. $\widehat W_s$ is elliptic (its symbol is $q(\xi,\xi)\mathrm{Id}$ with $\mathrm{Re}\,q>0$) with smooth coefficients, so $u\in H^{m+2}_{loc}$ with the usual local estimates. On the end put $u_\varrho,f_\varrho$ as in (0.3). By Theorem 1.3(4), $\varrho^2f_\varrho=\widehat W_\varrho u_\varrho$ on $A_1$, where $\widehat W_\varrho$ has uniformly bounded coefficients in $C^k(A_1)$ for each $k$ and is uniformly elliptic (on $\tau$-independent fields it is an operator on $\mathbb R^4$). The interior estimate on slightly smaller annuli, multiplied by $\varrho$, gives
$$\varrho\|u_\varrho\|_{W^{m+2,2}(A_1')}\le C\big(\varrho^3\|f_\varrho\|_{W^{m,2}(A_1)}+\varrho\|u_\varrho\|_{L^2(A_1)}\big).$$
Summing squares over dyadic $\varrho$ gives the estimate. An element with finite $\mathcal X^{m+2}$-norm belongs to the completion, by cutting off at $r\le R$ and mollifying (followed by averaging over the group). The kernels therefore agree. The range of $\mathcal W_s$ on $\mathcal X^{m+2}$ is the set of $f\in\mathcal Y^m$ in the range on $\mathcal X^1$, that is, the common zero set in $\mathcal Y^m$ of the finitely many continuous functionals that define the energy range. These remain linearly independent on the dense subspace $\mathcal Y^m\subset(\mathcal X^1)^*$. So the range is closed with the same codimension. The last statement is Sobolev embedding on $A_1$. $\square$

## 1.4 Uniform coercivity in all nonzero harmonics (large $N$)

**Contact data.** Let $z=(z_1,z_2)$ be meridional coordinates near $z_*$, centred at $z_*$, orthonormal at $z_*$ for $g_{t_*}$, with $\mathrm{Hess}P_{t_*}(z_*)=\mathrm{diag}(2\omega_1^2,2\omega_2^2)$, $\omega_i>0$. Fix $t_0\in[t_*-\frac{0.57}{4096},t_*)$ so close to $t_*$ that for $t\in[t_0,t_*]$ the function $P_t$ has a unique critical point $z(t)$ near $z_*$ (implicit function theorem); let $\underline P(t)=P_t(z(t))$. So $\underline P$ is continuous, $\underline P(t_*)=0$, and $\underline P(t)>0$ for $t<t_*$ by (S5)(a).

For a $\mathbb T^2$-invariant, stationary tensor $U$ the derivative $\nabla_{k^\sharp}U$ is a pointwise endomorphism $C(t,z)U$: $k^\sharp=\kappa^I(z)X_I$ is a combination of the orbit Killing fields and $\nabla_{X_I}U=\mathcal L_{X_I}U-(\nabla X_I)\cdot U=-(\nabla X_I)\cdot U$. Hence, with $\mathrm{div}\,k^\sharp=0$,
$$W_s(e^{i\ell\theta}U)=e^{i\ell\theta}\big[W_sU+\ell M(t,z)U+\ell^2P_tU\big],\qquad M=-2iC .\tag{1.3}$$
$C$ exchanges tensors with an even and with an odd number of orbit indices (each $\nabla X_I$ is a 2-form with one orbit and one meridional index). So on $U=U_e+iU_o$ with $U_e,U_o$ real of even/odd type, $M$ acts as a *real* matrix. This real structure is the one fixed by the antilinear involution $\sigma u=R^*\overline{\widehat{\mathcal J}^*u}$, which preserves the character $e^{i\ell\theta}$ and commutes with $\mathcal W_s$.

**Lemma 1.7a (spin matrix at the contact; prior (A6)).** Let $a>0$ be defined by $a^2=\sum_iA_i^2$, $A_i=\frac12\partial_iG(L,S)$ at $(t_*,z_*)$, where $L$ is the constant combination of $T,\partial_\phi,\partial_\psi$ equal to $k^\sharp$ at $z_*$ and $S=Z/|Z|$. Then $\omega_1^2+\omega_2^2=2a^2$. $M_0:=M(t_*,z_*)$ has on covectors the spectrum $\{0,0,0,2a,-2a\}$, and on symmetric 2-tensors the spectrum $\{\pm4a\ (\text{simple}),\ \pm2a\ (\text{multiplicity }3),\ 0\ (\text{multiplicity }7)\}$. In particular, with $e:=\omega_1+\omega_2\le2a$, $\gamma_*:=4a-e\ge2a>0$.

*Proof.* (Re-derived.) $L$ is null at $z_*$, and $0=\partial_iP_{t_*}=-\partial_iG(L,L)$, so the covectors $\partial_iG(L,\cdot)$ on the orbit space annihilate $L$. Their mutual inner products therefore equal the products of their $S$-components, because $\{L\}^{\perp}$ in the dual orbit space is spanned by $L^\flat$ (null) and $S^\flat$ (unit). Twice differentiating $P=k^TG^{-1}k$ gives $\partial_{ij}P=-\partial_{ij}G(L,L)+8A_iA_j$. For the Killing field $L$ in a vacuum metric $\Box g(L,L)=2\nabla_\mu L_\nu\nabla^\mu L^\nu$. The nonzero components are $\nabla_iL_I=\frac12\partial_iG(L,X_I)=-\nabla_IL_i$, so the right side is $2\cdot2\sum_iA_i^2=4a^2$. The left side is $\sum_i\partial_{ii}G(L,L)$, since the gradient of $G(L,L)$ vanishes at $z_*$. So $\sum_i\partial_{ii}P=-4a^2+8a^2=4a^2$, i.e. $\omega_1^2+\omega_2^2=2a^2$, and $a>0$. The endomorphism $C=\nabla_{L}$ of the tangent space (acting on invariant fields) is Lorentz-skew and $CL=\nabla_LL=-\frac12\mathrm{grad}\,g(L,L)=0$. So $C$ preserves the flag $\mathbb RL\subset L^\perp$, acts by $0$ on $\mathbb RL$ and on the quotient by $L^\perp$, and acts on $L^\perp/L\cong\mathrm{span}(S,\partial_1,\partial_2)$ by a skew matrix with entries $g(\nabla_L\partial_i,S)=A_i$, $g(\nabla_L\partial_1,\partial_2)=0$, i.e. with eigenvalues $0,\pm ia$. So $C$ has eigenvalues $0,0,0,\pm ia$ on vectors and covectors and the sums of pairs on $\mathrm{Sym}^2$. Multiply by $-2i$. Finally $e^2\le2(\omega_1^2+\omega_2^2)=4a^2$. $\square$

(Numerical check from the raw metric, 50 digits, `check_contact_spin.py`, scale $k_t=1$: $\omega=(1.16491878969,\,3.24601234676)$, $a=2.43860943387$, $|(\omega_1^2+\omega_2^2)/2a^2-1|<10^{-24}$, both spectra as stated, $\gamma_*=5.34350659902$, $\sigma_*=\gamma_*/(-\partial_tP)=0.552766742686$.)

*Adapted fibre metric.* Put
$$\eta=\tfrac1{16}\min(\gamma_*,2a,2\omega_1,2\omega_2).$$
Scaling the vectors of a real Jordan basis of the real matrix $M_0$ gives a real inner product $b_0$ in which the generalized eigenspaces are orthogonal and the nilpotent parts have norm $\le\eta$. Let $\Pi(U_e+iU_o)=U_e-iU_o$. Since $C$ changes parity, $\Pi M_0\Pi=-M_0$; so $\Pi$ maps the generalized eigenspace of $\lambda$ to that of $-\lambda$ and the nilpotent part there to minus the nilpotent part. Hence the average $\frac12(b_0+\Pi^*b_0)$ has the same two properties, and we may assume that $b_0$ is $\Pi$-invariant. Then its Hermitian extension is invariant under $\widehat{\mathcal J}^*$ and compatible with $u\mapsto R^*\bar u$, which act on $U$ as $\Pi$ composed with $\ell\mapsto-\ell$ and as $U_e+iU_o\mapsto\overline{U_e}-i\overline{U_o}$. So on covectors $\mathrm{Re}\langle M_0v,v\rangle\ge(-2a-\eta)|v|^2$. On symmetric tensors, with $v_0$ a unit real eigenvector for the simple eigenvalue $-4a$ and $v=\alpha v_0+v_\perp$, $v_\perp\perp v_0$,
$$\mathrm{Re}\langle M_0v,v\rangle\ge-4a|\alpha|^2-(2a+\eta)|v_\perp|^2 .\tag{1.4}$$
Choose the fibre metric $\langle\cdot,\cdot\rangle_b$ of §1.3 so that on a tube $\{|z-z_*|<3\delta_1\}$ around the contact orbit $\langle E_th,E_th'\rangle_b=b_0(h,h')$, where $b_0$ is applied to the components of $h,h'$ in the frame $(\partial_{x^0},\partial_\phi,\partial_\psi,\partial_{z_1},\partial_{z_2})$, i.e. with coefficients constant in that frame. We take $\delta_1$ so small that this tube lies in $\{j<7/10\}$. There $Y_t=T$ for all $t$, so $E_t$ only multiplies components by powers of $i$, and the fibre metric $\langle\cdot,\cdot\rangle_b$ can be, and is, chosen independent of $t$.

**The packet.** Let $\varphi_\ell(\zeta)=(\ell\sqrt{\omega_1\omega_2}/\pi)^{1/2}\exp(-\frac\ell2\sum\omega_i\zeta_i^2)$, let $\mu=\mu_0(z)\,dz\,d\tau\,d\phi\,d\psi$ in the tube, and let $\chi_0$ be a cutoff with $\chi_0=1$ for $|z-z_*|\le\delta/2$, $\chi_0=0$ for $|z-z_*|\ge\delta$. For $t$ near $t_*$ put
$$r_N=c_N\,e^{iN\theta}\chi_0(z)\,\mu_0(z)^{-1/2}\varphi_N(z-z(t))\,v_0,\qquad \|r_N\|_{L^2(b,\mu)}=1,\qquad \ell_N(u)=\int\langle u,r_N\rangle_b\,d\mu .$$
Here $\delta<\delta_1$ is fixed in the proof below. For $N$ large let
$$I_N=[t_1,t_2]\subset(t_0,t_*),\qquad N\underline P(t_1)=\gamma_*+\eta,\quad N\underline P(t_2)=\gamma_*-\eta,\quad |N\underline P(t)-\gamma_*|\le\eta\ \text{on }I_N .$$
Such an interval exists by continuity of $\underline P$: let $t_2$ be the first $t>t_0$ with $N\underline P=\gamma_*-\eta$ and $t_1$ the last $t<t_2$ with $N\underline P=\gamma_*+\eta$. As $N\to\infty$, $I_N\to\{t_*\}$, because $\underline P$ is bounded below on $[t_0,t_*-\epsilon]$ for each $\epsilon>0$.

**Theorem 1.8 (uniform coercivity).** There are $N_0$ and $c_1>0$ such that for all $N\ge N_0$, $t\in I_N$, $\ell=jN$, $j\ge1$ and all $u\in\mathcal X^1$ of character $e^{i\ell\theta}$, with $\mathcal Q_s(u)=\mathrm{Re}\,a(u,u)$ for the operator $\mathcal W_{s,t}$:
* (a) $\mathcal Q_1(u)\ge c_1\ell\|u\|_w^2$;
* (b) if $j\ge2$: $\mathcal Q_2(u)\ge c_1\ell\|u\|_w^2$;
* (c) if $j=1$: $\mathcal Q_2(u)+4\eta N|\ell_N(u)|^2\ge c_1N\|u\|_w^2$.

*Proof.* By density $u$ may be taken smooth with compact support. *Step 1 (outside the tube).* Let $\mathcal U_\delta=\{|z-z_*|<\delta/2\}$. By (S5)(a) and Lemma 1.1, for every $t\in[t_0,t_*]$, *including $t=t_*$*, and every $p\in\Sigma^\circ\setminus\mathcal U_\delta$ some $T+bZ$ is timelike at $p$ for $g_t$, and this persists for nearby $(t,p)$. So the construction of Theorem 1.3 works over $\widehat M\setminus\mathcal U_\delta$ with constants uniform in $t\in[t_0,t_*]$ (use a finite cover and a partition of unity in $(t,p)$ over the compact part of $[t_0,t_*]\times(\widehat M\setminus\mathcal U_\delta)$ between the collar and the end), and the proof of Proposition 1.5 gives, for $u$ supported off $\mathcal U_\delta$,
$$\mathcal Q_s(u)\ge c_\delta\int|\widehat\nabla u|^2d\mu-C_\delta\|u\|_w^2 .$$
For $u$ of character $e^{i\ell\theta}$, (0.4) gives $2i\ell u=\mathcal L_{\partial_\phi}u=\widehat\nabla_{\partial_\phi}u+(\widehat\nabla\partial_\phi)\cdot u$ *at every point of* $\widehat M$. Since $|\partial_\phi|\le C\langle r\rangle$ and $|\widehat\nabla\partial_\phi|\le C$, we get $2\ell|u|\le C\langle r\rangle|\widehat\nabla u|+C|u|$ and hence $\ell^2\|u\|_w^2\le C(\int|\widehat\nabla u|^2+\|u\|_w^2)$. So there are $c'_\delta>0$ and $\ell_\delta$ with
$$\mathcal Q_s(u)\ge c'_\delta\ell^2\|u\|_w^2\qquad(\ell\ge\ell_\delta,\ \mathrm{supp}\,u\cap\mathcal U_\delta=\emptyset,\ t\in[t_0,t_*]).\tag{1.5}$$
No separate discussion of the axes, the horizon or the flat end is needed here.

*Step 2 (inside the tube).* Let $u=e^{i\ell\theta}U(z)$ be supported in $|z-z_*|<3\delta/2$, $U$ valued in the fixed fibre with inner product $b_0$. By (1.3), with $H^{ij}=g_t^{-1}(dz^i,dz^j)$,
$$\frac{\mathcal Q_s(u)}{(2\pi)^3\ell}=\mathrm{Re}\int\Big[\tfrac1\ell H^{ij}\langle\partial_iU,\partial_jU\rangle+\ell P_t|U|^2+\langle MU,U\rangle+\tfrac1\ell\langle\widetilde B^i\partial_iU,U\rangle+\tfrac1\ell\langle\widetilde B^0U,U\rangle\Big]\mu_0dz$$
with $\widetilde B^i,\widetilde B^0$ bounded uniformly for $t\in[t_0,t_*]$. Let $\varepsilon\in(0,1/4)$. By Taylor's formula and continuity there are $\delta=\delta(\varepsilon)$ and $t_\varepsilon<t_*$ such that for $t\in[t_\varepsilon,t_*]$ and $|z-z_*|<3\delta/2$, with $\zeta=z-z(t)$, $|z(t)-z_*|\le\delta/4$:
$$H^{ij}\xi_i\xi_j\ge(1-\varepsilon)|\xi|^2,\qquad P_t(z)\ge\underline P(t)+(1-\varepsilon)\sum\omega_i^2\zeta_i^2,\qquad \|M(t,z)-M_0\|_{b_0}\le\varepsilon .$$
(For the second bound use $P_t(z)=\underline P(t)+\int_0^1(1-\varsigma)\mathrm{Hess}P_t(z(t)+\varsigma\zeta)[\zeta,\zeta]d\varsigma$ and continuity of the Hessian.) Put $\widetilde U=\mu_0^{1/2}U$, extended by zero to $\mathbb R^2$. Since $|\partial U|^2\mu_0\ge(1-\varepsilon)|\partial\widetilde U|^2-C_\varepsilon|\widetilde U|^2$ and $\frac1\ell|\langle\widetilde B^i\partial_iU,U\rangle|\mu_0\le\frac\varepsilon\ell|\partial\widetilde U|^2+\frac{C_\varepsilon}\ell|\widetilde U|^2$,
$$\frac{\mathcal Q_s(u)}{(2\pi)^3\ell}\ \ge\ (1-3\varepsilon)\,\mathfrak h_\ell(\widetilde U)+\ell\underline P(t)\|\widetilde U\|^2+\mathrm{Re}\langle M_0\widetilde U,\widetilde U\rangle-\Big(\varepsilon+\frac{C_\varepsilon}\ell\Big)\|\widetilde U\|^2,\tag{1.6}$$
$$\mathfrak h_\ell(f)=\int_{\mathbb R^2}\Big(\tfrac1\ell|\partial f|^2+\ell\sum\omega_i^2\zeta_i^2|f|^2\Big)d\zeta .$$
$\mathfrak h_\ell$ is the form of a harmonic oscillator with ground energy $e=\omega_1+\omega_2$, ground state $\varphi_\ell$, and next eigenvalue $e+2\min\omega_i$. Put $\varepsilon'=3\varepsilon(e+2\min\omega_i)+\varepsilon+C_\varepsilon/\ell$ and choose first $\varepsilon$ and then $\ell_0$ so that $\varepsilon'\le\eta$ for $\ell\ge\ell_0$. Note $\ell\underline P(t)=jN\underline P(t)\ge j(\gamma_*-\eta)$ for $t\in I_N$, and $\gamma_*=4a-e$, $16\eta\le\min(\gamma_*,2a,2\omega_i)$.

(a) Covectors: the right side of (1.6) is at least $[e+(\gamma_*-\eta)-2a-\eta-\varepsilon']\|\widetilde U\|^2\ge(2a-3\eta)\|\widetilde U\|^2\ge\eta\|\widetilde U\|^2$, and it grows with $j$: it is at least $(2a-3\eta+(j-1)(\gamma_*-\eta))\|\widetilde U\|^2\ge\eta j\|\widetilde U\|^2$.

(b) Tensors, $j\ge2$: by (1.4), $\mathrm{Re}\langle M_0\cdot,\cdot\rangle\ge-4a$ (as $2a+\eta\le4a$). The right side is at least $[e+j(\gamma_*-\eta)-4a-\varepsilon']\|\widetilde U\|^2=[(j-1)\gamma_*-j\eta-\varepsilon']\|\widetilde U\|^2\ge\eta j\|\widetilde U\|^2$, since $(j-1)\gamma_*\ge16(j-1)\eta\ge8j\eta$.

(c) Tensors, $j=1$: write $\widetilde U=fv_0+V$ with $V\perp v_0$ pointwise and $f=\alpha\varphi_N+f_\perp$, $f_\perp\perp\varphi_N$ in $L^2$. $M_0$ preserves the orthogonal splitting $\mathbb Rv_0\oplus v_0^\perp$ and $\mathfrak h$ acts diagonally on the fibre, so
$$(1-3\varepsilon)\mathfrak h_N(\widetilde U)+\mathrm{Re}\langle M_0\widetilde U,\widetilde U\rangle\ge(e-4a)\|\widetilde U\|^2+2\min\omega_i\|f_\perp\|^2+(2a-\eta)\|V\|^2-3\varepsilon(e+2\min\omega_i)\|\widetilde U\|^2 ,$$
and $2\min\omega_i,\ 2a-\eta\ge15\eta$. With $N\underline P\ge\gamma_*-\eta$ the right side of (1.6) is at least $-2\eta\|\widetilde U\|^2+15\eta(\|\widetilde U\|^2-|\alpha|^2)$. On the other hand
$$(2\pi)^{-3}|\ell_N(u)|^2\ge|\alpha|^2-Ce^{-c_\delta N}\|\widetilde U\|^2 ,$$
because $\ell_N(u)=(2\pi)^{3}c_N\int\langle\widetilde U,\chi_0\varphi_N v_0\rangle dz$ with $(2\pi)^3c_N^2=1+O(e^{-c_\delta N})$, and the Gaussian tail outside $|\zeta|<\delta/4$ is exponentially small. So
$$\frac{\mathcal Q_2(u)+4\eta N|\ell_N(u)|^2}{(2\pi)^3N}\ge\big[-2\eta+4\eta-Ce^{-c_\delta N}\big]\|\widetilde U\|^2\ge\eta\|\widetilde U\|^2\qquad(N\text{ large}).$$

*Step 3 (gluing).* Take invariant $\chi_1,\chi_2\in C^\infty$ with $\chi_1^2+\chi_2^2=1$, $\chi_1=1$ for $|z-z_*|\le\delta$, $\mathrm{supp}\,\chi_1\subset\{|z-z_*|<3\delta/2\}$. For the form $a$ in the expression used in Proposition 1.5 the terms linear in $d\chi_\alpha$ cancel in the sum, because $\sum\chi_\alpha d\chi_\alpha=0$, and
$$\mathcal Q_s(u)=\mathcal Q_s(\chi_1u)+\mathcal Q_s(\chi_2u)-\int\sum_\alpha\mathrm{Re}\,q(d\chi_\alpha,d\chi_\alpha)|u|_b^2\,d\mu ,$$
where the last integral is at most $C_\delta\|u\|_w^2$, uniformly in $t,\ell$. Since $r_N$ is supported where $\chi_1=1$, $\ell_N(u)=\ell_N(\chi_1u)$. With $\|\widetilde U\|^2=(2\pi)^{-3}\|\chi_1u\|^2_{L^2}$, Step 1 and Step 2 give, for the left sides in (a)–(c),
$$\ge\ \eta\,\ell\,\|\chi_1u\|^2_{L^2}+c'_\delta\ell^2\|\chi_2u\|_w^2-C_\delta\|u\|_w^2\ \ge\ c_1\ell\|u\|_w^2\qquad(\ell\ge N\ge N_0).\ \square$$

## 1.5 The lifted inverse and the scalar characteristic

Fix $N\ge N_0$ and $t\in I_N$. Let $\mathcal X^m_N$ denote the character-$e^{iN\theta}$ subspace of $\mathcal X^m$ for $s=2$, and $\mathcal A=\mathcal W_2/N$ on it.

**Corollary 1.9.**
1. $\mathcal W_1$ restricted to the characters $\ell=jN$, $j\ne0$, and $\mathcal W_2$ restricted to $\ell=jN$, $|j|\ge2$, are isomorphisms $\mathcal X^{m+2}\to\mathcal Y^m$ for every $m\ge0$.
2. $\mathcal A+4\eta\,r_N\ell_N:\mathcal X^{m+2}_N\to\mathcal Y^m_N$ is an isomorphism. Its inverse $G_N$ satisfies $\|G_NF\|_w\le Cc_1^{-1}\|\langle r\rangle F\|_{L^2}$, with $C$ independent of $N$ and $t$.
3. Put $d_N(t)=1-4\eta\,\ell_N(G_Nr_N)$. Then $d_N$ is real and continuous on $I_N$; $\ker\mathcal A\ne0$ iff $d_N(t)=0$, and in that case $\ker\mathcal A=\mathbb C\,G_Nr_N$ with $\ell_N(G_Nr_N)=1/(4\eta)\ne0$.
4. For $N$ large, $d_N(t_1)>0>d_N(t_2)$.

*Proof.* 1. Theorem 1.8(a),(b) excludes kernels for each single $\ell=jN$, $j\geq 1$; for $j\le-1$ use the involution $u\mapsto R^*\bar u$, which commutes with $\mathcal W_s$ and maps the character $\ell$ to $-\ell$. A kernel element with several characters has its components in the kernel. Theorems 1.6 and 1.7 give index 0 on the subspace of all these characters together, so injectivity gives an isomorphism of the whole subspace. 2. A finite-rank perturbation with smooth compactly supported range and continuous functional keeps index 0, on $\mathcal X^1_N$ and on $\mathcal X^{m+2}_N$; injectivity is Theorem 1.8(c), since $\mathrm{Re}\langle(\mathcal A+4\eta r_N\ell_N)u,u\rangle=N^{-1}\mathcal Q_2(u)+4\eta|\ell_N(u)|^2$. The bound follows by testing with $u=G_NF$. 3. If $\mathcal Au=0$, then $u=4\eta\ell_N(u)G_Nr_N$, so $\ell_N(u)\neq0$ unless $u=0$, and $\ell_N(u)d_N=0$. Conversely, if $d_N=0$ and $u=G_Nr_N$, then $\mathcal Au=r_N(1-4\eta\ell_N(u))=0$ and $\ell_N(u)=1/(4\eta)$. Reality: $\sigma r_N=r_N$ and $\int\langle\sigma u,\sigma v\rangle_bd\mu=\overline{\int\langle u,v\rangle_bd\mu}$, so $\ell_N(\sigma u)=\overline{\ell_N(u)}$, $G_N$ commutes with $\sigma$, and $\ell_N(G_Nr_N)\in\mathbb R$. Continuity in $t$: by Lemma 0.2 the operators $\mathcal A(t)$ are norm-continuous in $t$ between fixed spaces, and so are $r_N,\ell_N$. 4. Put $\lambda_0=N\underline P(t)-\gamma_*$ and $E_N=\mathcal Ar_N-\lambda_0r_N$. By (1.3), the Taylor expansions of $P_t$ (to third order), $H^{ij}$ and $M$ (to first order) at $z(t)$, the eigenvalue equation $(-\frac1N\Delta_\zeta+N\sum\omega_i^2\zeta_i^2+M_0)\varphi_Nv_0=(e-4a)\varphi_Nv_0$, continuity of $\omega_i(t)$, $H^{ij}(z(t))$ and $M(t,z(t))$ at $t_*$, and the Gaussian moments $\||\zeta|^i\varphi_N\|=O(N^{-i/2})$,
$$\|E_N\|_{L^2}\le C\big(N^{-1/2}+\varpi(t)\big),\qquad \varpi(t)\to0\ (t\to t_*).$$
Here the terms with a derivative on $\chi_0$ are exponentially small. From $(\mathcal A+4\eta r_N\ell_N)r_N=(\lambda_0+4\eta)r_N+E_N$ we get $1=\ell_N(r_N)=(\lambda_0+4\eta)\ell_N(G_Nr_N)+\ell_N(G_NE_N)$, hence
$$d_N=\frac{\lambda_0+4\eta\,\ell_N(G_NE_N)}{\lambda_0+4\eta}.\tag{1.7}$$
By part 2, $|\ell_N(G_NE_N)|\le C\|E_N\|_{L^2}\to0$ uniformly on $I_N$ as $N\to\infty$, while $\lambda_0=\pm\eta$ at the endpoints. $\square$

So for every sufficiently large $N$ there is $t_b\in I_N$ with $d_N(t_b)=0$, and $\ker\mathcal W_{2,t_b}$ in the characters $\pm N$ is exactly one-dimensional over $\mathbb R$ after imposing $R^*\bar u=u$ and $\widehat{\mathcal J}^*u=u$. The remaining harmonic $j=0$ is the subject of Part 2.

## 1.6 What Part 1 uses and does not use

It uses the exact algebra of (S1)–(S4), statement (S5) and standard facts: Lax–Milgram, Rellich, interior elliptic regularity for systems with scalar principal symbol, Hardy's inequality, and the spectrum of the harmonic oscillator. Apart from (S5)(a), which is proved by ball arithmetic in §5.8 (and by exact algebra in the prior package), it uses no floating-point or interval certificate. The threshold $N_0$ is not effective. The explicit value $N=4096$ needs the certificates of Part 5, which replace Theorem 1.8 and Corollary 1.9(4); Theorems 1.3–1.7 apply unchanged at $N=4096$, because they only need $t<t_*$.

## References for Parts 0 and 1

* [PS] A. A. Pomeransky, R. A. Sen'kov, *Black ring with two angular momenta*, arXiv:hep-th/0612005.
* [CCG] P. T. Chruściel, J. Cortier, A. García-Parrado Gómez-Lobo, *On the global structure of the Pomeransky–Senkov black holes*, arXiv:0911.0802.
* [CS] P. T. Chruściel, S. J. Szybka, *Stable causality of the Pomeransky–Senkov black holes*, arXiv:1010.0213.
* [AKW] A. Adam, S. Kitchen, T. Wiseman, *A numerical approach to finding general stationary vacuum black holes*, arXiv:1105.6347, §5 (ellipticity of the harmonic Einstein equation with horizons and ergoregions).
* [HKW] M. Headrick, S. Kitchen, T. Wiseman, *A new approach to static numerical relativity, and its application to Kaluza–Klein black holes*, arXiv:0905.1822 (static black holes on the filled Euclidean manifold; quoted in Section G).
* [W] E. Witten, *A Note On Complex Spacetime Metrics*, arXiv:2111.06514, §1 and §4.5 (complex metrics of rotating black holes on the filled manifold; quoted in Section G).
* [SW] J. E. Santos, B. Way, *The Black Ring is Unstable*, arXiv:1503.00721 (Phys. Rev. Lett. 114, 221101), Eq. (7) (Lichnerowicz operator conventions).

---

<!-- source: part2_j0.md -->

# Part 2. The zero harmonic: inverse of $\mathcal W_1,\mathcal W_2$ on $\mathbb T^3$-invariant fields

Notation as in Parts 0 and 1. In this part all fields are $\mathbb T^3$-invariant (character $\ell=0$) and invariant under the reversal $\widehat{\mathcal J}$. We work with every $t\in(0,1)$, not only $t<t_*$: on $\mathbb T^3$-invariant fields the operators $\mathcal W_s$ are elliptic for all $t\in(0,1)$. Indeed, the proof of Theorem 1.3 applies with $T+bZ$ replaced by $T+b_\phi\partial_\phi+b_\psi\partial_\psi$, and some such combination is timelike at every point of $\Sigma^\circ$, because $\mathrm{span}(T,\partial_\phi,\partial_\psi)$ is Lorentzian at free points and the argument of Lemma 1.1 covers the axes. So Theorem 1.3 (with "$\mathbb T^3$-invariant" in its item 1) and Theorems 1.6, 1.7 hold on $\ell=0$ for $0<t<1$. They also hold on the subspace of $\widehat{\mathcal J}$-invariant fields, with the same proofs, because $\mathcal W_s$, the potential $V$ in the proof of Theorem 1.6 and the pairing commute with $\widehat{\mathcal J}^*$.

*Notation.* Some letters have a local meaning in this part: $\mu,\nu,\lambda,\varkappa$ are the parameters of [CHT] in §2.6, $\nu$ is also the conformal exponent in §2.5; $\tau_f$ is a determinant; $\chi_A$ are twist potentials and $\chi_\epsilon$ cutoffs; $X,Y$ are plane coordinates at an edge or corner, $\mathsf X,\mathsf Y$ the functions in (2.6).

**Theorem 2.1.** Let $0<t<1$. The kernels of $\mathcal W_1$ and of $\mathcal W_2$ in the subspace of $\mathcal X^1$ of $\mathbb T^3$- and $\widehat{\mathcal J}$-invariant fields are zero. Hence $\mathcal W_s:\mathcal X^{m+2}\to\mathcal Y^m$ restricted to this subspace is an isomorphism for all $m\ge0$.

The second sentence follows from the first by Theorems 1.6 and 1.7. The proof of the first occupies this part. The covector case is a Hodge argument (§2.2). The tensor case is a linearized uniqueness statement (§§2.3–2.6). It uses the four-parameter Chen–Hong–Teo family of unbalanced rings as comparison solutions, and an exact determinant.

## 2.1 Decay of kernel elements

**Lemma 2.2.** Let $u$ be a smooth solution of $\mathcal W_su=0$ for large $r$ with $|\partial^\alpha u|\le C_\alpha r^{-1-|\alpha|}(1+\log r)$. Then $u=Ar^{-2}+O_\infty(r^{-3})$ in Cartesian components, with a constant $A$. If $u$ is $\mathbb T^2$-invariant, $A$ is a $\mathbb T^2$-invariant constant tensor; in particular $A_{ti}=0$ for tensors and $A_i=0$ for covectors ($i$ spatial). For $t<t_*$ the first statement holds for all $S^1_\tau\times U(1)_Z$-invariant solutions, with any characters $e^{i\ell\theta}$: its proof uses only Theorem 1.3(4). (This is needed in Theorem 4.7.)

*Proof.* By Theorem 1.3(4), $\Delta_{\mathbb R^4}u=F$ with $F=O_\infty(r^{-5}(1+\log r))$ (all components in the Cartesian frame; $u$ does not depend on $\tau$). Let $\chi$ be a cutoff, $\chi=1$ for large $r$, and $\Delta(\chi u)=F'$ on $\mathbb R^4$, $F'=F$ for large $r$. $F'$ is integrable, and its Newton potential $\mathcal N(x)=-\frac1{4\pi^2}\int F'(y)|x-y|^{-2}dy$ is $O(r^{-2})$. $\chi u-\mathcal N$ is harmonic on $\mathbb R^4$ and tends to zero, so it vanishes. So $u=O(r^{-2})$, with derivative bounds by interior estimates on scaled annuli. Hence $F=O_\infty(r^{-6})$ and $\int|y||F'|dy<\infty$, so $\mathcal N=Ar^{-2}+O(r^{-3})$. The torus acts linearly on $\mathbf x$, so invariance of $u$ gives invariance of $A$. $\mathbb R^4$ contains no nonzero $\mathbb T^2$-invariant vector. $\square$

## 2.2 Covectors

Let $v$ be in the kernel of $\mathcal W_1$, $\mathbb T^3$- and $\widehat{\mathcal J}$-invariant. $\widehat{\mathcal J}^*$ changes the sign of the orbit components, so $v=v_xdx+v_jdj$. We may take $v_x,v_j$ real, since the meridional block of $\mathcal W_1$ is real on such fields. By Theorem 1.7 and Lemma 2.2 (with $A=0$) $v$ is smooth on $\widehat M$ and $v=O_\infty(r^{-3})$. By the Weitzenböck formula and $\mathrm{Ric}(g_t)=0$, $W_1=d\delta+\delta d$. For meridional $\mathbb T^3$-invariant forms $\langle\cdot,\cdot\rangle_{\widehat g_t}$ is the real positive inner product given by the meridional block of $g_t$, and the density of $\widehat g_t$ is $\sqrt{\det\widehat g_t}=\rho\sqrt{\det\gamma}>0$, with $\gamma$ the meridional block. Integrating by parts on $\widehat M$ (no boundary; the end contributes $\lim_R\int_{r=R}O(r^{-3}r^{-4})=0$),
$$0=\int\langle W_1v,v\rangle=\int\big(|dv|^2+|\delta v|^2\big).$$
So $dv=0$, $\delta v=0$. The rectangle $\mathcal R$ is simply connected, so $v=df$ with $f$ smooth, $\mathbb T^3$-invariant on $\widehat M$, $f=c+O(r^{-2})$; we take $c=0$. Then $\int|df|^2=\int f\,\delta df+\lim_R\int_{r=R}f\partial_rf=0$, and $v=0$. $\square$

## 2.3 The class $\mathcal C$

Fix $t\in(0,1)$, $g=g_t$. Let $P=1-x^2$, $Q=j(1-j)$. In the coordinates $(x,j)$ write $g=G_{IJ}dX^IdX^J+\gamma$. Let $K=T+\Omega_\phi\partial_\phi+\Omega_\psi\partial_\psi$ be the horizon generator. For an edge with collapsing Killing field $m$ and $N=|g(m,m)|$ the *cone constant* is $c=\lim g^{-1}(dN,dN)/(4N)$ at the edge. For $g_t$ it is $1$ on the axis edges and $\kappa^2=1$ on $j=1$.

**Definition.** $\mathcal C$ is the vector space of real, $\mathbb T^3$-invariant tensors $h=h_{IJ}dX^IdX^J+h_{ab}dz^adz^b$ (block diagonal) on the exterior with $\mathrm{Ric}'_g(h)=0$ and:
1. $h_{IJ},\ P\,h_{xx},\ Q\,h_{jj},\ h_{xj}\in C^\infty(\mathcal R)$ (up to all edges and the three finite corners).
2. $h(\partial_\phi,\cdot)=0$ on $j=0$ and $h(\partial_\psi,\cdot)=0$ on $x=\pm1$ (orbit components). There are constants $\dot\Omega_\phi,\dot\Omega_\psi$ with $h(K,\cdot)+G(\dot K,\cdot)=0$ on $j=1$, $\dot K=\dot\Omega_\phi\partial_\phi+\dot\Omega_\psi\partial_\psi$.
3. The first variations of the cone constants along $h$ (at $j=1$ for the field $K+\varepsilon\dot K$) are: $0$ on $j=0$ and on $x=-1$, a constant $\dot C$ on $x=1$, and a constant $2\dot\kappa$ on $j=1$.
4. On the end $h=O_\infty(r^{-2})$ and $h(T,\partial_i)=O_\infty(r^{-3})$ in Cartesian components, $h$ being smooth across the axes there.

Put $\mathsf M(h)=(\dot C,\dot\kappa,\dot\Omega_\phi,\dot\Omega_\psi)\in\mathbb R^4$; $\mathsf M:\mathcal C\to\mathbb R^4$ is linear.

**Lemma 2.3.** If $h$ is a real tensor in the kernel of Theorem 2.1 ($s=2$), then $\beta h=0$, $h\in\mathcal C$ and $\mathsf M(h)=0$.

*Proof.* The kernel is invariant under $u\mapsto R^*\bar u$, so it is spanned by elements $E_th$ with $h$ real. By (1.1), $\beta h$ is in the kernel of $\mathcal W_1$. It is $\mathbb T^3$- and $\widehat{\mathcal J}$-invariant and $O_\infty(r^{-3})$ by Lemma 2.2, hence in $\mathcal X^1$. By §2.2, $\beta h=0$, and (1.1) gives $\mathrm{Ric}'(h)=0$. $\widehat{\mathcal J}$-invariance makes $h$ block diagonal. Smoothness of $E_th$ on $\widehat M$ gives 1: near an edge with squared radius $e=|X|^2$, $X\in\mathbb R^2$, the invariant function $h(X\cdot\partial_X,X\cdot\partial_X)=4e^2h_{ee}$ vanishes to second order at $X=0$, so $4e\,h_{ee}$ is smooth in $e$; at a corner with $e_1=|X|^2$, $e_2=|Y|^2$ the invariant function $h(X\cdot\partial_X,Y\cdot\partial_Y)=4e_1e_2h_{e_1e_2}$ vanishes on $e_1=0$ and on $e_2=0$, so $h_{e_1e_2}$ is smooth; $1\mp x$, $j$, $1-j$ are these squared radii. It gives 2 with $\dot K=0$, because $\partial_\tau$ vanishes on $\mathcal H$. The tensors $\widehat g_t+\varepsilon E_th$ are smooth on $\widehat M$, where $\tau,\phi,\psi$ have period $2\pi$; so all cone constants stay equal to 1 to first order, which is 3 with $\dot C=\dot\kappa=0$. Finally 4 is Lemma 2.2. $\square$

## 2.4 First-order Weyl data of $h\in\mathcal C$

For $h\in\mathcal C$ let $g_\varepsilon=g+\varepsilon h$. All statements below about $g_\varepsilon$ are statements to first order in $\varepsilon$ (coefficients in $\mathbb R[\varepsilon]/\varepsilon^2$), and a dot denotes $d/d\varepsilon$ at $0$. In particular $\mathrm{Ric}(g_\varepsilon)=0$ to first order.

**(a) $\rho$.** Condition 2 implies that $\det(G_\varepsilon)$ vanishes on all four edges to first order (at $j=1$ use the basis $K+\varepsilon\dot K,\partial_\phi,\partial_\psi$). So $-\det G_\varepsilon=:\rho_\varepsilon^2=PQR_\varepsilon^2$ with $R_\varepsilon\in C^\infty(\mathcal R)$, and $R_0>0$ by (S1). Therefore
$$\sigma:=\dot\rho/\rho=\dot R/R_0\in C^\infty(\mathcal R).$$

**(b) Conformal structure.** Write $\gamma_\varepsilon=\frac AP dx^2+\frac BQdj^2+2E\,dx\,dj$ with $A,B,E\in C^\infty(\mathcal R)$, $A,B>0$, $E=O(\varepsilon)$. Then $\det\gamma_\varepsilon=D_0/(PQ)$, $D_0=AB-PQE^2$, and
$$\rho^{-1}\sqrt\gamma\,\gamma^{xx}=\frac{a_1}Q,\quad \rho^{-1}\sqrt\gamma\,\gamma^{jj}=\frac{a_2}P,\quad \rho^{-1}\sqrt\gamma\,\gamma^{xj}=a_3,\qquad a_1=\tfrac B{R\sqrt{D_0}},\ a_2=\tfrac A{R\sqrt{D_0}},\ a_3=-\tfrac E{R\sqrt{D_0}},\tag{2.1}$$
all in $C^\infty(\mathcal R)$, $a_1,a_2>0$. We use $(*\omega)_j=\sqrt\gamma\gamma^{xb}\omega_b$, $(*\omega)_x=-\sqrt\gamma\gamma^{jb}\omega_b$.

**(c) $z$.** The equation $G^{IJ}R_{IJ}=0$ is $\Delta_\gamma\rho=0$. So $dz_\varepsilon=*d\rho_\varepsilon$ defines $z_\varepsilon$ up to a constant, and by (2.1)
$$\partial_jz=R^2\big[a_1(\tfrac12P'+P\,\partial_x\log R)+a_3P(\tfrac12Q'+Q\,\partial_j\log R)\big],\quad \partial_xz=-R^2\big[a_2(\tfrac12Q'+Q\,\partial_j\log R)+a_3Q(\tfrac12P'+P\,\partial_x\log R)\big].\tag{2.2}$$
Hence $z,\dot z\in C^\infty(\mathcal R)$. For the background ($a_3=0$) the signs of $P'$ at $x=\pm1$ and of $Q'$ at $j=0,1$ show that $z$ increases strictly along the boundary path $x=-1$ (from infinity to the horizon), $j=1$, $x=1$, $j=0$ (to infinity), from $-\infty$ to $+\infty$.

*$(\rho,z)$ is a global coordinate system for $g$.* $w=z+i\rho$ is holomorphic from the open rectangle (with the conformal structure of $\gamma$ and one of its two orientations) to the upper half plane, continuous up to the boundary, $|w|\to\infty$ at the infinite corner (see (e)), and it maps the boundary strictly monotonically onto $\mathbb R$. So it is proper, and of degree one near the boundary, hence biholomorphic. In particular $d\rho\ne0$ in the open rectangle.

**(d) Shifts and twists.** Let $f_{AB}=G(\partial_A,\partial_B)$, $A,B\in\{\phi,\psi\}$, $\tau_f=\det f$, $a^B=f^{BA}G_{tA}$, so that
$$G_{IJ}dX^IdX^J=f_{AB}(d\phi^A+a^Adt)(d\phi^B+a^Bdt)-\tfrac{\rho^2}{\tau_f}dt^2 .$$
By 1 and 2, $f_{\phi\phi}=j\,s_1$, $f_{\psi\psi}=P\,s_2$, $f_{\phi\psi}=jP\,s_3$, $G_{t\phi}=j\,s_4$, $G_{t\psi}=P\,s_5$ with $s_i\in C^\infty(\mathcal R)$, and $\tau_f=jP\tau_1$, $\tau_1=s_1s_2-jPs_3^2$. For the background, $s_1,s_2,\tau_1>0$ on all of $\mathcal R$ by (S1), where these functions are called $p_1,p_2,p_3$. So
$$a^\phi=\frac{s_2s_4-Ps_3s_5}{\tau_1},\qquad a^\psi=\frac{s_1s_5-js_3s_4}{\tau_1}\qquad\text{are in }C^\infty(\mathcal R),$$
and $a^B=-(\Omega_B+\varepsilon\dot\Omega_B)$ on $j=1$. The $(t,A)$ components of the vacuum equations say that
$$d\chi_A=\frac{\tau_f}\rho f_{AB}*da^B\tag{2.3}$$
is closed. By (2.1), $\partial_j\chi_A=\tau_ff_{AB}[\frac{a_1}Q\partial_xa^B+a_3\partial_ja^B]$ and $\partial_x\chi_A=-\tau_ff_{AB}[\frac{a_2}P\partial_ja^B+a_3\partial_xa^B]$. Here $\tau_f\,\partial_xa^B/Q$ is smooth and divisible by $P$, because $\tau_f$ is divisible by $jP$ and $\partial_xa^B$ by $1-j$. Similarly $\partial_x\chi_A$ is divisible by $j$. So
$$\chi_A\in C^\infty(\mathcal R),\qquad \partial_j\chi_A=O(P),\qquad\partial_x\chi_A=O(j),\tag{2.4}$$
the same for $\dot\chi_A$, and $\chi_A$ is constant on the edge $x=-1$ and on the connected set $\{x=1\}\cup\{j=0\}$. We normalize $\chi_A=0$ on the latter set, for every $\varepsilon$.

**(e) The end.** Let $p=a^2$, $q=b^2$, $p+q=r^2$ (squared radii of the $\phi$- and $\psi$-planes). By 4 and (S4), and since invariant smooth tensors on the scaled annuli have the divisibility properties used above, for the background *and* for the first-order terms:
$4p\gamma_{pp}=1+O$, $4q\gamma_{qq}=1+O$, $\gamma_{pq}=O_\infty(r^{-4})$, $f_{\phi\phi}=p(1+O)$, $f_{\psi\psi}=q(1+O)$, $f_{\phi\psi}=pq\,O_\infty(r^{-4})$, $\rho^2=pq(1+O)$, $a^B=O_\infty(r^{-4})$,
where $O$ stands for $O_\infty(r^{-2})$ and $\partial_p,\partial_q$ gain $r^{-2}$ each. It follows that $\sigma=O_\infty(r^{-2})$, that $\partial_qz=\frac12+O$ and $\partial_pz=-\frac12+O$, that $\partial_p\dot z,\partial_q\dot z=O_\infty(r^{-2})$ and so $|\dot z|\le C(1+\log r)$, and
$$\partial_q\chi_\phi,\ \partial_q\dot\chi_\phi=O(p^2r^{-6}),\quad \partial_p\chi_\phi,\ \partial_p\dot\chi_\phi=O(pq\,r^{-6}),\quad\text{and the same for }\psi\text{ with }p\leftrightarrow q.\tag{2.5}$$

**Definition.** $\mathsf L(h)=\big(\dot z(1,1)-\dot z(-1,1),\ \dot z(1,0)-\dot z(1,1),\ \dot\chi_\phi|_{x=-1},\ \dot\chi_\psi|_{x=-1}\big)\in\mathbb R^4$, where the arguments of $\dot z$ are $(x,j)$. These are the variations of the lengths of the two finite rods and (up to factors) of the two angular momenta.

## 2.5 The key lemma

**Lemma 2.4.** Let $h\in\mathcal C$ with $\mathsf L(h)=0$. Then $h=-\mathcal L_Vg$ on the exterior, where $V$ is a $\mathbb T^3$-invariant meridional vector field, smooth on $\widehat M$ minus the three corner circles (the orbits over $(x,j)=(\pm1,1)$ and $(1,0)$), with $|V|\le Cr_c$, $|\widehat\nabla V|\le C$ near each corner circle ($r_c$ = distance to it) and $|\partial^\alpha V|\le C_\alpha r^{-1-|\alpha|}(1+\log r)$ on the end. Moreover $\mathsf M(h)=0$.

*Proof. Step 1: the gauge field.* Normalize $\dot z(1,1)=0$; then $\dot z=0$ at the three finite corners. In the open rectangle let $V$ be the unique vector field with $V(\rho)=-\dot\rho$, $V(z)=-\dot z$. Write $V=P\alpha\,\partial_x+Q\beta\,\partial_j$ and
$$\mathsf X=\tfrac12P'+P\,\partial_x\log R_0,\qquad \mathsf Y=\tfrac12Q'+Q\,\partial_j\log R_0 .$$
By (2.2) with $E=0$ the two equations are $\alpha\mathsf X+\beta\mathsf Y=-\sigma$ and $-Pa_2R_0^2\mathsf Y\alpha+Qa_1R_0^2\mathsf X\beta=-\dot z$. So
$$\alpha=\frac{-\sigma Qa_1R_0^2\mathsf X+\dot z\,\mathsf Y}{\mathscr D},\qquad\beta=\frac{-\dot z\,\mathsf X-\sigma Pa_2R_0^2\mathsf Y}{\mathscr D},\qquad \mathscr D=R_0^2\big(Qa_1\mathsf X^2+Pa_2\mathsf Y^2\big).\tag{2.6}$$
$\mathscr D>0$ in the open rectangle because $d\rho\neq0$ there. On the open edges $x=\pm1$ we have $Q>0$, $\mathsf X=\frac12P'\ne0$; on the open edges $j=0,1$, $P>0$, $\mathsf Y=\frac12Q'\neq0$. So $\alpha,\beta$ are smooth up to the open edges. Near a finite corner $\mathsf X,\mathsf Y\ne0$, so $\mathscr D\ge c(P+Q)$, while $\dot z=O(P+Q)$ since $\dot z$ is smooth and vanishes at the corner. Hence $|\alpha|+|\beta|\le C$ and $(P+Q)(|\partial\alpha|+|\partial\beta|)\le C$ there. In terms of the plane coordinates $X,Y$ at a corner ($e_1=|X|^2$, $e_2=|Y|^2$), $e_1\partial_{e_1}=\frac12X\cdot\partial_X$, $e_2\partial_{e_2}=\frac12Y\cdot\partial_Y$, so $V$ is a combination of $X\cdot\partial_X$ and $Y\cdot\partial_Y$ with bounded coefficients whose $X,Y$-derivatives are $O(1/r_c)$. This gives the bounds at the corners and smoothness of $V$ on $\widehat M$ elsewhere.

On the end write $V=p\tilde\alpha\,\partial_p+q\tilde\beta\,\partial_q$. By (e), $\tilde\alpha(\frac12+O)+\tilde\beta(\frac12+O)=-\sigma$ and $-\tilde\alpha p(\frac12+O)+\tilde\beta q(\frac12+O)=-\dot z$, with determinant $\frac14(p+q)(1+O)$. So $\tilde\alpha,\tilde\beta=O(|\sigma|+r^{-2}|\dot z|)=O(r^{-2}(1+\log r))$, with a gain of $r^{-2}$ per $p,q$-derivative. This is the claimed bound for $V$.

*Step 2: the reduced variation.* Let $h'=h+\mathcal L_Vg$. To first order $g_\varepsilon'=g+\varepsilon h'$ is the pull-back of $g_\varepsilon$ by the flow of $V$, so $\mathrm{Ric}'(h')=0$ and the scalars $\rho,z,f_{AB},a^B,\chi_A$ change by $\dot\rho'=\dot\rho+V(\rho)=0$, $\dot z'=0$, $\dot f'=\dot f+V(f)$, $\dot\chi'_A=\dot\chi_A+V(\chi_A)$, etc. Since $*d\rho=dz$ holds to first order with unchanged $\rho,z$, the conformal structure is unchanged: $\gamma'_\varepsilon=e^{2\nu_\varepsilon}(d\rho^2+dz^2)$. Let $\Phi_\varepsilon$ be the symmetric positive definite unimodular matrix [HY]
$$\Phi=\begin{pmatrix}\tau_f^{-1}&-\tau_f^{-1}\chi_B\\-\tau_f^{-1}\chi_A&f_{AB}+\tau_f^{-1}\chi_A\chi_B\end{pmatrix},\qquad \partial_a(\rho\,\Phi^{-1}\partial_a\Phi)=0\quad(a\in\{\rho,z\}),\tag{2.7}$$
the equation holding to first order in $\varepsilon$ for $\Phi'_\varepsilon$.

*Derivation of (2.7) for an arbitrary vacuum metric of this block-diagonal form.* One has $(G^{-1}\mathrm{Ric})^I{}_J=-\frac1{2\rho}\nabla_a(\rho\,G^{IK}\partial^aG_{KJ})$. In coordinates $(\rho,z)$ with $\gamma=e^{2\nu}(d\rho^2+dz^2)$ the equation $R_{IJ}=0$ is therefore $\partial_a(\rho\,G^{-1}\partial_aG)=0$. Its $(t,A)$ entry is $-\partial_a\big(\frac{\tau_f}\rho f_{AB}\partial_aa^B\big)=0$, which is the closedness used in (2.3), and (2.3) gives $da^B=-\frac\rho{\tau_f}f^{BA}*d\chi_A$. With these two facts the $(A,B)$ entry becomes
$$\mathsf E:=\partial_a(\rho f^{-1}\partial_af)+\frac\rho{\tau_f}f^{-1}\partial_a\chi\,\partial_a\chi^T=0,\qquad\text{and } d(da^B)=0\text{ is}\quad \mathsf e:=-\partial_a\Big(\frac\rho{\tau_f}f^{-1}\partial_a\chi\Big)=0 .$$
Finally, with $\mathsf N=\begin{pmatrix}1&-\chi^T\\0&1\end{pmatrix}$, for arbitrary functions $f,\chi$,
$$\mathsf N\,\partial_a(\rho\,\Phi^{-1}\partial_a\Phi)\,\mathsf N^{-1}=\begin{pmatrix}-\mathrm{tr}\,\mathsf E&\tau_f\,\mathsf e^Tf\\ \mathsf e&\mathsf E\end{pmatrix}=0 .$$
All three steps are algebraic identities in the jets of $f,a,\chi$ [`verify_sigma_identity.py`: symbolic for arbitrary functions; the formula for $\mathrm{Ric}$ on random 2-jets], so they hold over $\mathbb R[\varepsilon]/\varepsilon^2$. (`verify_sigma_model.py` checks the signs and normalizations of (2.3), (2.7) and (2.8) once more on the family of §2.6.)

Put $U=\Phi^{-1}\dot\Phi'$ and $S=\mathrm{tr}\,U^2$. Then
$$S=\Big(\frac{\dot\tau_f'}{\tau_f}\Big)^2+\frac2{\tau_f}f^{AB}\dot\chi'_A\dot\chi'_B+\mathrm{tr}\big(f^{-1}\dot f'\big)^2\ \ge0,\tag{2.8}$$
and $S=0$ at a point iff $\dot f'=0$ and $\dot\chi'=0$ there. (Shifting $\chi$ by constants acts on $\Phi$ by a constant congruence, which does not change $\mathrm{tr}\,U^2$; so (2.8) may be computed at $\chi=0$.)

*Step 3: $S$ is subharmonic.* Let $J_a=\Phi^{-1}\partial_a\Phi$ and $D_aU=\partial_aU+[J_a,U]=\dot J_a$. The first-order part of (2.7) is $\partial_a(\rho D_aU)=0$. Since $\mathrm{tr}(U[J_a,U])=0$, $\frac12\partial_aS=\mathrm{tr}(UD_aU)$ and
$$\tfrac1{2\rho}\partial_a(\rho\,\partial_aS)=\mathrm{tr}(\partial_aU\,D_aU).$$
For a matrix $A$ let $A^\star=\Phi^{-1}A^T\Phi$, the adjoint for the inner product $\Phi$. $U^\star=U$, $J_a^\star=J_a$, and differentiating $U^\star=U$ gives $(\partial_aU)^\star=\partial_aU+[J_a,U]=D_aU$. So $\Delta_{\mathbb R^3}S=2\sum_a\mathrm{tr}(\partial_aU(\partial_aU)^\star)\ge0$, where $S$ is regarded as an axisymmetric function of $(\rho,z)$ on $\mathbb R^3\setminus\{\rho=0\}$.

*Step 4: $S$ is bounded and tends to $0$ at infinity.* On the compact part of $\mathcal R$: since $V=P\alpha\partial_x+Q\beta\partial_j$ with bounded $\alpha,\beta$, the forms $f_{\phi\phi}=js_1$, $f_{\psi\psi}=Ps_2$, $f_{\phi\psi}=jPs_3$ give $V(f_{\phi\phi})=O(j)$, $V(f_{\psi\psi})=O(P)$, $V(f_{\phi\psi})=O(jP)$, and the same orders hold for $\dot f$. With $f^{\phi\phi}=O(1/j)$, $f^{\psi\psi}=O(1/P)$, $f^{\phi\psi}=O(1)$ the entries of $f^{-1}\dot f'$ are bounded. By (2.4) and the normalization, $\dot\chi_A$ is smooth and vanishes on $x=1$ and $j=0$; because $\mathsf L(h)=0$ it also vanishes on $x=-1$; so $\dot\chi_A=O(jP)$. By (2.4), $V(\chi_A)=P\alpha\,O(j)+Q\beta\,O(P)=O(jP)$. Hence $\tau_f^{-1}f^{AB}\dot\chi'_A\dot\chi'_B=O\big((jP)^{-1}(j^{-1}+P^{-1})(jP)^2\big)=O(1)$. On the end the entries of $f^{-1}\dot f'$ (in the frame $\partial_\phi/a,\partial_\psi/b$) are $O(r^{-2}(1+\log r))$. From (2.5) and $\dot\chi_\phi=0$ on $p=0$ and on $q=0$, integration along $p+q=r^2$ gives $|\dot\chi_\phi|\le C\min(q\,r^{-2},p^2r^{-4})\le C'p\sqrt q\,r^{-3}$ (with $s=p/r^2$: $\min(1-s,s^2)\le2s\sqrt{1-s}$ on $[0,1]$), and $|V(\chi_\phi)|\le Cr^{-2}(1+\log r)\,p^2q\,r^{-6}\le C p\sqrt q\,r^{-3}$. Likewise $|\dot\chi'_\psi|\le Cq\sqrt p\,r^{-3}$. So the twist term in (2.8) is $O(r^{-6})$, and $S\to0$.

*Step 5: conclusion.* $S$ is bounded and subharmonic on $\mathbb R^3\setminus\{\rho=0\}$ and tends to $0$ at infinity. For $\delta>0$ and $R$ large compare $S$ with $\sup_{\{\sqrt{\rho^2+z^2}=R\}}S+\delta\log(2R/\rho)$ on $\{\rho>0,\ \rho^2+z^2<R^2\}$: the second function is harmonic, dominates $S$ on the sphere and near the axis, so it dominates $S$ inside. Let $\delta\to0$, then $R\to\infty$: $S\le0$. So $S=0$, $\dot f'=0$, $\dot\chi_A'=0$. By (2.3), $*d\dot a'^B=0$, so $\dot a'^B$ is constant. It tends to $0$ at infinity, so it is $0$, and $\dot G'_{IJ}=0$. The vacuum equations express $\partial_\rho\nu,\partial_z\nu$ through $\rho,G,\partial G$; so $\dot\nu'$ is constant, and it is $0$ because $h'\to0$ at infinity. Hence $h'=0$.

*Step 6: $\mathsf M(h)=0$.* On $j=1$, $h(K,\cdot)=-V(G(K,\cdot))=0$, because $V$ is tangent to the edge and $G(K,\cdot)=0$ on it. By condition 2, $G(\dot K,\cdot)=0$ on $j=1$, and $f$ is positive definite on the open edge, so $\dot K=0$. The cone constants are scalars that are constant along each edge, and $V$ is smooth near the open edges and tangent to them, so their variations $-V(c)$ vanish. $\square$

## 2.6 Comparison family and end of the proof

**Lemma 2.5.** $\mathsf M(\mathcal C)=\mathbb R^4$.

*Proof.* Let $g^{\mathrm{CHT}}_{\mathsf p}$, $\mathsf p=(\mu,\nu,\lambda,\varkappa)$, $0<\nu<\mu<\lambda<1$, be the unbalanced doubly spinning ring of Chen, Hong and Teo [CHT, Eqs. (3.1)–(3.4)], with their $\psi,\phi$ renamed $\phi,\psi$ and $-1\le x\le1$, $-1/\mu\le y\le-1$. Ricci-flatness is the result of [CHT]; it is confirmed by exact evaluation at random points over the field with $2^{61}-1$ elements [`verify_cht_ricci_modp.py`]. The following facts are verified by exact algebra, the first on the balanced subfamily [`verify_cht_is_ps.py`], the others as identities in $(x,y,\mu,\nu,\lambda)$ [`verify_cht_exact.py`]:
* for $\mathsf p_0=(u,ut,\frac{2u}{1+u^2},k_t)$ it is the seed $g_t$;
* the poles of $G_{IJ}$ at $H(y,x)=0$ cancel; so the metric components are smooth where $H(x,y)>0$, and this holds on the closed rectangle for $\mathsf p$ near $\mathsf p_0$ by (S1) and compactness (see [CHT, App. A] for the whole parameter range);
* $G(\partial_\phi,\cdot)=0$ on $y=-1$ and $G(\partial_\psi,\cdot)=0$ on $x=\pm1$, with cone constants $1$ on $y=-1$ and on $x=-1$, and $\kappa_E^2$ on $x=1$;
* on $y=-1/\mu$, $G(K,\cdot)=0$ for $K=T+\Omega_\phi\partial_\phi+\Omega_\psi\partial_\psi$, with constant $\Omega_\phi,\Omega_\psi$ and constant cone constant $\kappa^2$, where $\kappa_E,\kappa,\Omega_\phi,\Omega_\psi$ are the closed forms (3.6)–(3.7) of [CHT];
* at the corner $x=y=-1$ the orbit and the meridional components have the leading coefficients of the flat metric with $L^2=2\varkappa^2(1-\mu)(1-\nu)/(1-\mu\nu)$, and $G_{t\phi}$, $G_{t\psi}$ are divisible by $1+y$ and $1-x^2$. So the end is asymptotically flat by the argument of (S4).

Use the coordinate $j=-\mu(1+y)/(1-\mu)$ for each $\mathsf p$, so that all metrics live on the same $\mathcal R$, and pull back by equivariant diffeomorphisms $\Psi_{\mathsf p}$ supported near infinity, given by Lemma 0.2 along each of the four parameter lines through $\mathsf p_0$ (only first derivatives at $\mathsf p_0$ are used), so that the Cartesian end coordinates do not depend on $\mathsf p$. Then $h_i=\partial_{\mathsf p_i}(\Psi_{\mathsf p}^*g^{\mathrm{CHT}}_{\mathsf p})|_{\mathsf p_0}$, $i=1,\dots,4$, belong to $\mathcal C$, and $\mathsf M(h_i)=\partial_{\mathsf p_i}(\kappa_E^2,\kappa,\Omega_\phi,\Omega_\psi)$. Since $\kappa,\Omega_\phi,\Omega_\psi$ are homogeneous of degree $-1$ in $\varkappa$ and $\kappa_E$ of degree $0$, the $4\times4$ matrix is invertible iff
$$\mathsf D=\det\frac{\partial(\log\kappa_E,\ \log\Omega_\phi/\kappa,\ \log\Omega_\psi/\kappa)}{\partial(\mu,\nu,\lambda)}\Big|_{\mathsf p_0}\neq0 .$$
Exact algebra [`verify_cht_rank.py`] gives, for every balanced ring,
$$\mathsf D=\frac{(1+t)(1+u^2)(1-tu^2)^2\,\big(1+t+u^2+t^2u^2+tu^4+t^2u^4-6tu^2\big)}{2tu^2(1-t)(u-1)^3(u+1)^3(1-t^2u^2)^2}.\tag{2.9}$$
The product of the six positive terms $1,t,u^2,t^2u^2,tu^4,t^2u^4$ is $(tu^2)^6$. By the inequality of arithmetic and geometric means their sum is $\ge6tu^2$, with equality only if all are equal, i.e. $t=u=1$. So $\mathsf D\neq0$ for $0<t<1$, $0<u<1$. $\square$

**End of the proof of Theorem 2.1.** By Lemma 2.4, $\ker\mathsf L\subset\ker\mathsf M$ on $\mathcal C$, so $\mathsf M=\mathsf A\circ\mathsf L$ for a linear map $\mathsf A:\mathsf L(\mathcal C)\to\mathbb R^4$. By Lemma 2.5, $\mathsf A$ is onto. As $\dim\mathsf L(\mathcal C)\le4$, $\mathsf A$ is bijective. Let $h$ be a real element of the kernel of $\mathcal W_2$. By Lemma 2.3, $h\in\mathcal C$, $\mathsf M(h)=0$ and $\beta h=0$. So $\mathsf L(h)=0$ and, by Lemma 2.4, $h=-\mathcal L_Vg$. Let $v=V^\flat$ (a meridional covector). From $\beta h=0$ and $\beta D=-W_1$ we get $W_1v=0$ off the corner orbits. By Lemma 2.4 $v$ is locally Lipschitz on $\widehat M$. The corner orbits have codimension 4, so cutoffs $\chi_\epsilon$ that vanish for $r_c<\epsilon$ and equal 1 for $r_c>2\epsilon$ satisfy $\int|\widehat\nabla\chi_\epsilon|=O(\epsilon^3)$. In the weak form of $\widehat W_1v=0$ with one derivative on $v$ and one on the test function, tested with $\chi_\epsilon\varphi$, the terms with $\widehat\nabla\chi_\epsilon$ are at most $C\int|\widehat\nabla\chi_\epsilon|\to0$. So $v$ is a weak solution on $\widehat M$. By elliptic regularity it is smooth. By Lemma 2.2 (its hypothesis is the bound on $V$ at the end) $v=O_\infty(r^{-3})$, so $v\in\mathcal X^1$, and $v=0$ by §2.2. Hence $h=0$. $\blacksquare$

*Remarks.* 1. The proof gives linearized uniqueness, modulo gauge, among the $\mathbb T^3$- and reversal-invariant perturbations in the class $\mathcal C$ of a nonextremal balanced PS ring at fixed $\kappa$, $\Omega_\phi$, $\Omega_\psi$ and fixed periods. (Perturbations that break the torus symmetry are not covered, and Part 5 shows that they can exist. For balanced rings with $\Omega_\psi\ne2\Omega_\phi$ the encoding of §0.2 has to be used with $\Omega_\phi\partial_\phi+\Omega_\psi\partial_\psi$ in place of $\Omega_tZ$.) It is not covered by the nonlinear uniqueness theorems (which fix masses, spins and rod lengths instead), and the link between the two sets of data is the determinant (2.9). 2. No interval arithmetic is used in this part; it is valid at $N=4096$ as well as for large $N$. 3. *Numerical control, not part of the proof:* the reviewer of this part discretized $\mathcal W_2$ on these fields with spectral elements, without using anything from this part, and found no zero eigenvalue at 14 values of $t$ between $0.02$ and $0.999$ (`../reviews/review_j0_round1.md`, §4).

## References for Part 2

* [HY] S. Hollands, S. Yazadjiev, *Uniqueness theorem for 5-dimensional black holes with two axial Killing fields*, arXiv:0707.2775 (matrix $\Phi$ and its divergence identity; Mazur identity).
* [CHT] Y. Chen, K. Hong, E. Teo, *Unbalanced Pomeransky–Sen'kov black ring*, arXiv:1108.1849.

---

<!-- source: part3_nonlinear.md -->

# Part 3. The nonlinear continuation

Notation as in Parts 0–2. $m\ge3$ is a fixed integer.

## 3.1 Hypothesis $(\mathrm H_N)$

The nonlinear argument uses only the following statement about linear operators at one fixed $N$.

> **$(\mathrm H_N)$** There are a compact interval $I=[t_1,t_2]\subset(0,t_*)$ and, for each $t\in I$, a section $r_N=r_N(t)$ of $S_2$, smooth, compactly supported, of character $e^{iN\theta}$, with $\sigma r_N=r_N$ (where $\sigma u=R^*\overline{\widehat{\mathcal J}^*u}$); a continuous linear functional $\ell_N=\ell_N(t)$ on $\mathcal X^1_N$ with $\ell_N(\sigma u)=\overline{\ell_N(u)}$; and a constant $\beta_0>0$, such that $r_N,\ell_N$ depend continuously on $t$ (in every $\mathcal Y^m$, respectively in $(\mathcal X^1)^*$) and for all $t\in I$:
> 1. $\mathcal W_{1,t}$ has no kernel in the characters $e^{ijN\theta}$, $j\ge1$, and $\mathcal W_{2,t}$ has none for $j\ge2$ (kernels in $\mathcal X^1$);
> 2. $\mathcal W_{2,t}+\beta_0N\,r_N\ell_N$ has no kernel in the character $e^{iN\theta}$;
> 3. $d_N(t)=1-\beta_0\,\ell_N(G_Nr_N)$, with $G_N=(N^{-1}\mathcal W_{2,t}+\beta_0r_N\ell_N)^{-1}$, has opposite nonzero signs at $t_1$ and $t_2$.

**Proposition 3.1.** $(\mathrm H_N)$ holds for all sufficiently large $N$, with $I=I_N$, $\beta_0=4\eta$ and $r_N,\ell_N$ as in §1.4.

*Proof.* Theorem 1.8 and Corollary 1.9. (Continuity in $t$ of $r_N,\ell_N$ is clear from their definition; $\ell_N(u)=\int\langle u,r_N\rangle_bd\mu$.) $\square$

For $N=4096$, $(\mathrm H_N)$ is the subject of Part 5.

As in Corollary 1.9, under $(\mathrm H_N)$: $d_N$ is real and continuous, and $\ker\mathcal W_{2,t}$ in the character $e^{iN\theta}$ is $\mathbb C\,G_Nr_N$ if $d_N(t)=0$ and $0$ otherwise.

## 3.2 The Einstein–DeTurck map

(This is the harmonic Einstein equation with a reference metric in the sense of DeTurck; for stationary black holes see [AKW].) For metrics $g,g_0$ let $\xi(g,g_0)^c=g^{ab}(\Gamma^c_{ab}(g)-\Gamma^c_{ab}(g_0))$ and $\mathbb E(g;g_0)=2\mathrm{Ric}(g)-\mathcal L_{\xi(g,g_0)}g$. In any coordinates the components of $\mathbb E$ are universal polynomials in $g,g_0,(\det g)^{-1},(\det g_0)^{-1}$ and derivatives of $g,g_0$ up to order 2, affine in $\partial^2g$, and natural under coordinate changes. So Lemma 1.2 holds for $\mathbb E$, with $A_c$ acting on both metrics (the proof is the same). For $T,Z$-invariant $h$ with $u=E_th$ small in $C^0$ put
$$F_t(u)=E_t\,\mathbb E(g_t+h;\,g_t).$$
As in the proof of Theorem 1.3, on the horizon collar $F_t(u)=\mathbb E(\widehat g_t+u;\widehat g_t)$, an expression with smooth coefficients on $\widehat M$. Over a set $O_p$, and on the end (with $b=0$), it is the expression $\mathbb E$ in the chart $(\sigma,q)$ with $\partial_\sigma=0$, conjugated with $J_p$. Each of these expressions is defined for all sections of $S_2$ over its set that are small in $C^0$. On invariant sections they all equal $F_t$; on other sections they differ. So we make a choice: let $(O_\alpha)$ be the finite cover and $(\chi_\alpha)$ the partition of unity in the proof of Theorem 1.3, let $\mathfrak F_t^{(\alpha)}$ be the expression over $O_\alpha$, and put $\mathfrak F_t=\sum_\alpha\chi_\alpha\mathfrak F_t^{(\alpha)}$. (A cover, with its constants $b_p$, that works for one $t\in I$ works for all nearby $t$. So finitely many covers suffice for $t\in I$, and the constants below are uniform in $t\in I$.) For invariant $u$
$$F_t(u)(p)=\mathfrak F_t\big(p;u,\widehat\nabla u,\widehat\nabla^2u\big),$$
and the $\mathfrak F_t^{(\alpha)}$ and $\mathfrak F_t$ are smooth in $(t,p)$, analytic in $u$ for $|u|<c_0$, quadratic in $\widehat\nabla u$, affine in $\widehat\nabla^2u$. $F_t(0)=0$ and $D_uF_t(0)=\mathcal W_{2,t}$ by (1.1), because the linearization of $\xi(g,g_t)^\flat$ is $\beta h$. On the end, in Cartesian components, by (S4),
$$F_t(u)=\widehat W_2u+A_1(\mathbf x,u)[u,\partial^2u]+A_2(\mathbf x,u)[\partial u,\partial u]+A_3(\mathbf x,u)[u,\partial u]+A_4(\mathbf x,u)[u,u],\tag{3.1}$$
where $A_1,\dots,A_4$ are analytic in $u$ for $|u|<c_0$ and $A_1,A_2=O_\infty(1)$, $A_3=O_\infty(r^{-3})$, $A_4=O_\infty(r^{-4})$ in $\mathbf x$.

**Lemma 3.2.** There is $\delta_1>0$ such that $(t,u)\mapsto F_t(u)$ is continuous from $I\times B_{\delta_1}(\mathcal X^{m+2}_{(N)})$ to $\mathcal Y^m_{(N)}$ and infinitely differentiable in $u$, with derivatives continuous in $(t,u)$.

*Proof.* $\widehat M$ has dimension 5 and $m\ge3>5/2$, so $W^{m,2}$ and $W^{m+2,2}$ on compact subsets and on the unit annulus $A_1$ are algebras, $W^{m,2}$ is a module over $W^{m+2,2}$, and $\|u\|_{C^0}\le C\|u\|_{\mathcal X^{m+2}}$ by (0.3). On compact sets the claim is the standard statement about composition with smooth functions. On $A_\varrho$ use (0.3). With $\|u\|_\varrho$ the $\mathcal X^{m+2}$-norm over $A_\varrho$, $\|u_\varrho\|_{W^{m+2,2}(A_1)}\le C\varrho^{-1}\|u\|_\varrho$. A product such as $u\,\partial^2u$ rescales to $\varrho^{-2}u_\varrho\partial^2u_\varrho$, so its $\mathcal Y^m$-norm over $A_\varrho$ is at most $C\varrho^3\varrho^{-2}\varrho^{-2}\|u\|^2_\varrho=C\varrho^{-1}\|u\|_\varrho^2$. The other terms of (3.1) are not larger. Sum over dyadic $\varrho$. Differences and derivatives are treated in the same way. $\mathbb E$ is natural and has real coefficients. Hence $F_t$ commutes with $\mathbb T^2$, $\widehat{\mathcal J}^*$ and $u\mapsto R^*\bar u$ and preserves the class $(N)$. $\square$

## 3.3 Solutions of the DeTurck equation

Assume $(\mathrm H_N)$. For $u\in\mathcal X^1_{(N)}$ let $u_N$ be its component of character $e^{iN\theta}$. Then $\sigma u_N=u_N$ and $u_{-N}=\widehat{\mathcal J}^*u_N$. So $\ell_N(u):=\ell_N(u_N)$ is real. Put $\tilde r_N=r_N+\widehat{\mathcal J}^*r_N\in\mathcal Y^m_{(N)}$.

**Lemma 3.3.** For $t\in I$ the operator $\mathbb L_t=\mathcal W_{2,t}+\beta_0N\,\tilde r_N\,\ell_N(\cdot):\mathcal X^{m+2}_{(N)}\to\mathcal Y^m_{(N)}$ is an isomorphism, and $\sup_{t\in I}\|\mathbb L_t^{-1}\|<\infty$.

*Proof.* $\mathcal W_{2,t}$ is Fredholm of index 0 on $\mathcal X^{m+2}_{(N)}$ (Theorems 1.6 and 1.7: this is a statement about the whole space, all characters $jN$ together), and $\mathbb L_t$ is a finite-rank perturbation. If $\mathbb L_tu=0$, then every character component vanishes: $j=0$ by Theorem 2.1, $|j|\ge2$ by $(\mathrm H_N)$1 (for $j<0$ apply $\widehat{\mathcal J}^*$), and $j=\pm1$ by $(\mathrm H_N)$2. So $\mathbb L_t$ is an isomorphism. It is norm-continuous in $t$ (Lemma 0.2) and $I$ is compact. $\square$

For $s\in\mathbb R$ consider the augmented equation
$$\mathbb G(t,s,u):=F_t(u)+\beta_0N\big(\ell_N(u)-s\big)\tilde r_N=0 .\tag{3.2}$$
$\mathbb G(t,0,0)=0$ and $D_u\mathbb G(t,0,0)=\mathbb L_t$. By the implicit function theorem with parameters, with the uniform bounds of Lemmas 3.2 and 3.3 and compactness of $I$, there are $s_0,\delta_0>0$ such that for all $t\in I$, $|s|\le s_0$ equation (3.2) has exactly one solution $u=u(t,s)$ with $\|u\|_{\mathcal X^{m+2}}<\delta_0$. The map $u$ is continuous on $I\times[-s_0,s_0]$, $C^2$ in $s$ with bounds uniform in $t$, and
$$u(t,s)=s\,u_1(t)+O(s^2),\qquad \mathbb L_tu_1=\beta_0N\tilde r_N,\qquad\text{i.e.}\quad (u_1)_N=\beta_0\,G_Nr_N .$$
Define $D(t,s)=1-\ell_N(u(t,s))/s$ for $s\ne0$ and $D(t,0)=1-\ell_N(u_1(t))=d_N(t)$. $D$ is real and continuous on $I\times[-s_0,s_0]$. By $(\mathrm H_N)$3 there is $s_1\in(0,s_0]$ such that $D(t_1,s)$ and $D(t_2,s)$ have opposite nonzero signs for $|s|\le s_1$. By the intermediate value theorem, for each $s$ with $0<|s|\le s_1$ there is $t(s)\in(t_1,t_2)$ with $D(t(s),s)=0$. Put $u(s)=u(t(s),s)$. Then
$$F_{t(s)}(u(s))=0,\qquad \ell_N(u(s))=s\ne0,\qquad\|u(s)\|_{\mathcal X^{m+2}}\le C|s| .\tag{3.3}$$

*Remarks.* 1. No simplicity of the crossing, no transversality and no continuity of $s\mapsto t(s)$ is used. 2. Negative $s$ gives nothing new. The rotation $\mathsf R:\psi\mapsto\psi+\pi/N$ acts on the class $(N)$, where $\mathsf R^*=(\mathsf R^{-1})^*$ (so it preserves invariance under $\widehat{\mathcal J}^*$). It commutes with $F_t$ and changes the sign of $u_N$ and of $\tilde r_N$. Hence $\mathbb G(t,-s,\mathsf R^*u)=\mathsf R^*\mathbb G(t,s,u)$. By uniqueness $u(t,-s)=\mathsf R^*u(t,s)$ and $D(t,-s)=D(t,s)$. If one chooses $t(-s)=t(s)$, the metrics belonging to $s$ and $-s$ are isometric.

**Lemma 3.4 (regularity).** After decreasing $s_1$ once, $u(s)$ is smooth on $\widehat M$, and for every $m'$ there is $C_{m'}$ with $\|u(s)\|_{\mathcal X^{m'}}\le C_{m'}|s|$ for $0<|s|\le s_1$.

*Proof.* Let $u=u(s)$, $t=t(s)$. *A linear equation for $u$.* Let $O_\alpha$, $\chi_\alpha$, $\mathfrak F_t^{(\alpha)}$ be as in §3.2. $\mathfrak F_t^{(\alpha)}$ is affine in $\widehat\nabla^2u$, so
$$\mathfrak F_t^{(\alpha)}(p;u,\widehat\nabla u,\widehat\nabla^2u)=\mathfrak a^{(\alpha)}(p,u)[\widehat\nabla^2u]+\mathfrak b^{(\alpha)}(p,u,\widehat\nabla u),\qquad \mathfrak b^{(\alpha)}(p,0,0)=0 .$$
With $\partial_2,\partial_3$ the derivatives in the second and third argument put, for *all* sections $v$ of $S_2$ over $O_\alpha$,
$$\mathfrak L^{(\alpha)}_uv=\mathfrak a^{(\alpha)}(p,u)[\widehat\nabla^2v]+\Big(\int_0^1\partial_3\mathfrak b^{(\alpha)}(p,\vartheta u,\vartheta\widehat\nabla u)\,d\vartheta\Big)[\widehat\nabla v]+\Big(\int_0^1\partial_2\mathfrak b^{(\alpha)}(p,\vartheta u,\vartheta\widehat\nabla u)\,d\vartheta\Big)[v],$$
and $\mathfrak L_u=\sum_\alpha\chi_\alpha\mathfrak L^{(\alpha)}_u-(1-\chi_{\mathcal H})\mathcal L_{\partial_\tau}^2$, where $\chi_{\mathcal H}$ is the function $\chi_\alpha$ that belongs to the collar. Since $u$ is invariant, $\mathcal L_{\partial_\tau}u=0$ and $\mathfrak L^{(\alpha)}_uu=F_t(u)=0$ on $O_\alpha$ for every $\alpha$. So $\mathfrak L_uu=0$ on $\widehat M$. The coefficients of order 2 of $\mathfrak L_u$ are smooth functions of $(p,u)$, those of order 1 and 0 are smooth functions of $(p,u,\widehat\nabla u)$; no coefficient contains $\widehat\nabla^2u$. The principal symbol of $\mathfrak L^{(\alpha)}_u$ is scalar. On the collar it is $(\widehat g_t+u)^{-1}(\xi,\xi)$. On the other sets it is $g^{-1}(\hat\xi,\hat\xi)$, where $g=g_t+h$ and $\hat\xi$ is the extension of $\xi|_{T\Sigma^\circ}$ with $\hat\xi(T+b_pZ)=0$. If $\|u\|_{C^0}$ is small, then $\mathrm{Re}(\widehat g_t+u)>0$ on the collar, and the finitely many fields $T+b_pZ$ are timelike for $g$ on the supports of their $\chi_\alpha$. So, exactly as in the proof of Theorem 1.3, $\mathfrak L_u$ has the principal symbol $q_u(\xi,\xi)\mathrm{Id}$ with $\mathrm{Re}\,q_u(\xi,\xi)\ge\frac c2|\xi|^2$ for all real covectors $\xi$ on $\widehat M$. This fixes $s_1$.

*One more derivative.* Let $u\in\mathcal X^{m'}$ with $m'\ge m+2\ge5$. In a coordinate ball $B$ the equation is $q^{ij}\partial_i\partial_ju=f$, where $q^{ij}\in W^{m',2}(B)\subset C^1$ and $f\in W^{m'-1,2}(B)$, because $W^{m'-1,2}(B)$ is an algebra ($m'-1\ge4>5/2$). Apply $\partial^\gamma$, $|\gamma|=m'-1$. The commutator $[\partial^\gamma,q^{ij}]\partial_i\partial_ju$ is a sum of products $\partial^{\alpha}q\;\partial^{\alpha'}u$ with $|\alpha|\ge1$, $|\alpha|+|\alpha'|=m'+1$, that is, of products of functions in $W^{m'-|\alpha|,2}$ and $W^{|\alpha|-1,2}$. They are in $L^2$, since $(m'-|\alpha|)+(|\alpha|-1)=m'-1>5/2$. So $v=\partial^\gamma u\in W^{1,2}(B)$ satisfies $\partial_i(q^{ij}\partial_jv)\in L^2(B)$, and the interior $W^{2,2}$ estimate for this strongly elliptic equation with $C^1$ leading coefficients gives $v\in W^{2,2}$ on smaller balls. Hence $u\in W^{m'+1,2}_{loc}$ and $\|u\|_{W^{m'+1,2}(B')}\le C\|u\|_{W^{m',2}(B)}$, where $C$ depends only on $\|u\|_{\mathcal X^{m'}}$. On the end consider $u_\varrho$ on $A_1$ as in (0.3). By (3.1) and Theorem 1.3(4) the equation for $u_\varrho$, multiplied by $\varrho^2$, has the same structure, and its coefficients are bounded in the norms just used in terms of $\|u_\varrho\|_{W^{m',2}(A_1)}\le C\varrho^{-1}\|u\|_{\mathcal X^{m'}}$, uniformly in $\varrho$. Multiply by $\varrho$ and sum the squares over dyadic $\varrho$:
$$\|u\|_{\mathcal X^{m'+1}}\le C\big(\|u\|_{\mathcal X^{m'}}\big)\,\|u\|_{\mathcal X^{m'}} .$$
Start from $\|u\|_{\mathcal X^{m+2}}\le C|s|$ in (3.3) and use induction on $m'$. $\square$

## 3.4 Removal of the gauge vector: the solutions are Ricci-flat

**Proposition 3.5.** After decreasing $s_1$, $g_{(s)}:=g_{t(s)}+E_{t(s)}^{-1}u(s)$ satisfies $\mathrm{Ric}(g_{(s)})=0$ on $\mathcal E$ for $0<|s|\le s_1$.

*Proof.* Let $g=g_{(s)}$, $t=t(s)$ and $\xi=\xi(g,g_t)$. (3.3) says $2\mathrm{Ric}(g)=\mathcal L_\xi g$. The contracted Bianchi identity is $\beta_g\mathrm{Ric}(g)=0$, and $\beta_g(\mathcal L_\xi g)_b=\Box_g\xi_b+R_{bc}\xi^c$. Hence
$$W_1^g\xi^\flat:=-\Box_g\xi^\flat-\mathrm{Ric}_g\xi^\flat=0 .$$
$\xi^\flat$ is linear in the first derivatives of $h$, with coefficients depending on $g,g_t$ and their first derivatives. As in Lemma 3.2, $E_t\xi^\flat\in\mathcal X^{m+1}$. (On the end $\xi\sim\partial u$, and $\int r^{2i-2}|\partial^{i+1}u|^2\le C\int r^{2(i+1)-2}|\partial^{i+1}u|^2$.) By naturality $E_t\xi^\flat\in\mathcal X^{m+1}_{(N)}$. The operator $\mathcal W_1^{(u)}=E_tW_1^{g_t+E_t^{-1}u}E_t^{-1}:\mathcal X^{m+1}_{(N)}\to\mathcal Y^{m-1}_{(N)}$ depends continuously, in operator norm and uniformly in $t\in I$, on $u\in\mathcal X^{m+2}_{(N)}$ near $0$: its coefficients differ from those at $u=0$ by terms of the types $u\,\partial^2v$, $\partial u\,\partial v$, $(\partial^2u+\partial u\,\partial u)\,v$ and lower ones, which are estimated as in Lemma 3.2 using $W^{m+2}\cdot W^{m-1}$, $W^{m+1}\cdot W^m$, $W^m\cdot W^{m+1}\subset W^{m-1}$. At $u=0$ it is the operator $\mathcal W_{1,t}$, which is an isomorphism for every $t\in I$: it has index 0 (Theorems 1.6, 1.7), its kernel has no component $j=0$ (Theorem 2.1) and none with $j\ne0$ ($(\mathrm H_N)$1). By compactness of $I$ there is $\delta_2>0$ such that $\mathcal W_1^{(u)}$ is an isomorphism for $\|u\|<\delta_2$, $t\in I$. So $\xi=0$ for small $|s|$, and $\mathrm{Ric}(g)=0$. $\square$

## 3.5 The limit $s\to0$

Let $s_n\to0$. After passing to a subsequence $t(s_n)\to t_b\in I$. Then $d_N(t_b)=\lim D(t(s_n),s_n)=0$, and in every $\mathcal X^{m'}$
$$s_n^{-1}u(s_n)\to E_{t_b}h_*:=u_1(t_b),\qquad (u_1)_N=\beta_0G_Nr_N,\qquad \ell_N(h_*)=1.\tag{3.4}$$
(The implicit function theorem gives convergence in $\mathcal X^{m+2}$. By Lemma 3.4 the sequence is bounded in every $\mathcal X^{m'+1}$, and interpolation on compact sets and on the scaled annuli gives convergence in every $\mathcal X^{m'}$.) $E_{t_b}h_*$ is a nonzero element of $\ker\mathcal W_{2,t_b}$ with characters $\pm N$ only: $\mathcal W_{2,t_b}u_1=\beta_0N(1-\ell_N(u_1))\tilde r_N=0$. By (1.1), $\beta h_*\in\ker\mathcal W_{1,t_b}$, so $\beta h_*=0$ by $(\mathrm H_N)$1, and $\mathrm{Ric}'_{g_{t_b}}(h_*)=0$: $h_*$ is a stationary zero mode of the ring $g_{t_b}$. This is the sense in which the solutions bifurcate from the zero-mode ring.

For large $N$ and $I=I_N$, (1.7) gives $|N\underline P(t_b)-\gamma_*|\le4\eta|\ell_N(G_NE_N)|\to0$. The function $\underline P$ of §1.4 is differentiable at $t_*$ with $\underline P'(t_*)=\partial_tP_t(z_*)|_{t_*}<0$ ((S5)(a); numerically $-9.66683808265$ for $k_t=1$). So $N(t_*-t_b)\to\gamma_*/|\underline P'(t_*)|=\sigma_*=0.5527667\ldots$

---

<!-- source: part4_geometry.md -->

# Part 4. Geometry of the solutions

Notation as in Parts 0–3. Fix $N\ge1$ with $(\mathrm H_N)$. For $0<|s|\le s_1$ let $g=g_{(s)}=g_t+h$, $t=t(s)$, $u=u(s)=E_th$, $\widehat g=\widehat g_t+u$. $C$ denotes constants independent of $s$. We decrease $s_1$ finitely many times.

## 4.1 Asymptotic flatness

**Proposition 4.1.** In the Cartesian coordinates of the end
$$g_{tt}=-1+\mu\,r^{-2}+O_\infty(r^{-3}),\qquad g_{ij}=\delta_{ij}+\mathcal A_{ij}(\mathbf x/r)\,r^{-2}+O_\infty(r^{-3}),\qquad g_{ti}=\mathcal B_{ij}x^jr^{-4}+O_\infty(r^{-4}),\tag{4.1}$$
with constants $\mu$, $\mathcal B_{ij}$ and functions $\mathcal A_{ij}\in C^\infty(S^3)$. Moreover $|\partial^\alpha u|\le C_\alpha|s|r^{-2-|\alpha|}$, and $\mu,\mathcal A_{ij},\mathcal B_{ij}$ differ from the values for $g_t$ by constants that are $O(|s|)$.

*Proof.* *The seeds.* By the proof of (S4), $|\mathbf x'|^4g_t|_{dx^0=0}=s'$ is smooth in the inverted coordinates $\mathbf x'=\mathbf x/r^2$ and $s'-s'(0)=O(|\mathbf x'|^2)$ is even. Inversion gives $g_{ij}=I(n)\,s'(\mathbf x')\,I(n)$ with $n=\mathbf x/r$, $I(n)=1-2nn^T$. This is the second formula; the coefficient $\mathcal A_{ij}$ of $g_t$ does depend on the direction. $G_{0\phi}d\phi$ is a smooth function of $\mathbf x'$ times $r^{-4}a^2d\phi$, and the same holds for $\psi$; this is the third formula. Finally $1+G_{00}=2\lambda(1-\nu)(1-\nu xy)(x-y)/H(x,y)$ [`verify_seed_charges.py`] and $x-y=2L^2r^{-2}(1+O_\infty(r^{-2}))$, which is the first one.

*The perturbation.* Lemma 3.4 and Sobolev embedding on scaled annuli give $|\partial^\alpha u|\le C_\alpha|s|r^{-1-|\alpha|}$. By (3.1) and Theorem 1.3(4), $\Delta_{\mathbb R^4}u=f$ with $f=O_\infty(|s|r^{-4})$. As in Lemma 2.2, up to a compactly supported change of the source $u$ is the Newton potential of $f$, since the difference is harmonic on $\mathbb R^4$ and tends to $0$. So $u=O_\infty(|s|r^{-2}(1+\log r))$. Then $f=O_\infty(|s|r^{-6}(1+\log r)^2)$, whose Newton potential is $\mathcal A'r^{-2}+O_\infty(|s|r^{-3})$ with a *constant* tensor $\mathcal A'$, $|\mathcal A'|\le C|s|$. $\mathcal A'$ is invariant under the flow of $Z$, which acts on $\mathbb R^4=\mathbb C\oplus\mathbb C$ with weights $1,2$ and fixes no nonzero vector; so $\mathcal A'_{ti}=0$ and $u_{ti}=O_\infty(|s|r^{-3})$. $\mathbb E$ is natural under $x^0\mapsto-x^0$. So every term of $f_{ti}$ contains an odd number of factors that are $ti$-components of $u$ or of $g_t$ (or derivatives of them), and all these are $O_\infty(r^{-3})$. Hence $f_{ti}=O_\infty(|s|r^{-7})$, and since $\int|y|^2|f_{ti}|dy<\infty$ and the monopole moment vanishes, $u_{ti}=\mathcal B'_{ij}x^jr^{-4}+O_\infty(|s|r^{-4})$. $\square$

So $g$ is asymptotically flat at the standard rate, $T$ is timelike for large $r$, and the ADM quantities are defined.

## 4.2 The horizon

*Analyticity.* On the horizon collar we need that $u$ is real-analytic. This is a classical theorem for analytic elliptic systems. Since our system has a scalar principal part there is a short proof, which uses translations as parameters in the implicit function theorem.

**Lemma 4.2 (analyticity).** Let $\mathcal U\subset\mathbb R^n$ be open and let $u\in C^\infty(\mathcal U;\mathbb C^M)$ solve
$$-a^{ij}(p,u)\,\partial_i\partial_ju+f(p,u,\partial u)=0,$$
where the scalar functions $a^{ij}=a^{ji}$ and the $\mathbb C^M$-valued function $f$ are real-analytic in $p$ and holomorphic in the other variables near the graph of $(u,\partial u)$, and $\mathrm{Re}\,a^{ij}(p,u(p))\xi_i\xi_j>0$ for real $\xi\ne0$. Then $u$ is real-analytic.

*Proof.* Fix $p_0\in\mathcal U$ and an integer $k>n/2$. Let $B$ be the unit ball, $U(y)=u(p_0+\delta y)$ for $y\in\overline B$ and small $\delta>0$, and $H=W^{k+2,2}(B;\mathbb C^M)\cap W^{1,2}_0(B;\mathbb C^M)$. $U$ solves
$$\Phi(y,U,\partial U,\partial^2U):=-a^{ij}(p_0+\delta y,U)\,\partial_i\partial_jU+\delta^2f(p_0+\delta y,U,\delta^{-1}\partial U)=0 .$$
As $\partial^\alpha U=O(\delta^{|\alpha|})$, the linearization of $\Phi$ at $U$ is $L_\delta=-a^{ij}(p_0,u(p_0))\partial_i\partial_j+O(\delta)$ in the norm of operators $H\to W^{k,2}(B)$. The leading operator has constant scalar coefficients with positive real part, so it is an isomorphism $H\to W^{k,2}(B)$ by the Lax–Milgram theorem and regularity up to the boundary. Fix $\delta$ so small that $L_\delta$ is an isomorphism.

Let $\chi\in C_c^\infty(B)$, $\chi=1$ near $0$. For small $\varpi\in\mathbb R^n$ the map $\Theta_\varpi(y)=y+\varpi\chi(y)$ is a diffeomorphism of $\overline B$ that is the identity near $\partial B$. $U_\varpi=U\circ\Theta_\varpi$ solves $\Phi_\varpi(y,U_\varpi,\partial U_\varpi,\partial^2U_\varpi)=0$, where $\Phi_\varpi$ arises from $\Phi$ by the chain rule: $\Phi$ is evaluated at the point $\Theta_\varpi(y)$, and the derivatives are transformed with coefficients that are rational in $\varpi$ and in the derivatives of $\chi$. So $\Phi_\varpi(y,\cdot)$ is analytic in $\varpi$ and in its other arguments, uniformly in $y\in\overline B$, and smooth in $y$. $W^{k,2}(B)$ is a Banach algebra. Hence
$$\Psi(\varpi,w)=\Phi_\varpi\big(y,U+w,\partial(U+w),\partial^2(U+w)\big)$$
is an analytic map from a neighbourhood of $(0,0)$ in $\mathbb R^n\times H$ to $W^{k,2}(B)$, with $\Psi(0,0)=0$ and $D_w\Psi(0,0)=L_\delta$. By the analytic implicit function theorem the zeros of $\Psi$ near $(0,0)$ form the graph of an analytic map $\varpi\mapsto w(\varpi)\in H$. As $U$ is smooth, $U_\varpi-U\in H$ tends to $0$ in $H$ as $\varpi\to0$. So $U_\varpi=U+w(\varpi)$ for small $\varpi$, and $\varpi\mapsto U_\varpi(0)=U(\varpi)$ is analytic near $\varpi=0$. $\square$

**Proposition 4.3.** There is a smooth Ricci-flat Lorentzian manifold $(M,g)$ containing $(\mathcal E,g)$ to which $T$ and $Z$ extend as complete Killing fields and in which $K=T+\Omega_tZ$ generates a bifurcate Killing horizon with surface gravity $1$ and compact bifurcation surface $\mathcal H\cong S^1\times S^2$. $g$ is real-analytic on a neighbourhood $\mathcal N$ of this horizon.

*Proof.* *Normal form.* In this part "the collar" is a neighbourhood $\mathbb D\times\mathcal H$ of $\mathcal H$ in $\widehat M$ of the form $\{j>1-\delta_0\}$, with $\delta_0$ so small that $\mathrm{Re}\,\widehat g>0$ on its closure (part (a) of the proof of Theorem 1.3; $u$ is small). On it let $X=\varrho(\cos\tau,\sin\tau)\in\mathbb D$, $q\in\mathcal H$, $\varrho^2$ a constant multiple of $1-j$, $\omega_1=X\cdot dX=\varrho\,d\varrho$, $\omega_2=X_1dX_2-X_2dX_1=\varrho^2d\tau$. A smooth $S^1_\tau$-invariant symmetric 2-tensor on $\mathbb D\times\mathcal H$ has the form
$$\widehat g=\mathsf a|dX|^2+\mathsf b\,\omega_1^2+\mathsf c\,\omega_1\omega_2+\omega_1\,\alpha+\omega_2\,\beta+\mathfrak q,\tag{4.2}$$
with functions $\mathsf a,\mathsf b,\mathsf c$, 1-forms $\alpha,\beta$ and a symmetric tensor $\mathfrak q$ on $\mathcal H$ depending smoothly on $(\varrho^2,q)$. (Smooth invariant 1-forms and symmetric 2-tensors on $\mathbb D$ are generated over the smooth functions of $\varrho^2$ by $\omega_1,\omega_2$ and by $|dX|^2,\omega_1^2,\omega_1\omega_2$; note $\omega_2^2=\varrho^2|dX|^2-\omega_1^2$. The same is true with "analytic" instead of "smooth".) $R^*\overline{\widehat g}=\widehat g$ means that $\mathsf a,\mathsf b,\alpha,\mathfrak q$ are real and $\mathsf c=i\mathsf c'$, $\beta=i\beta'$ imaginary, because $R^*\omega_2=-\omega_2$. By the definition of $E_t$ (with $Y_t=K$ on the collar), $g$ is obtained from $\widehat g$ by the substitution $d\tau\to-i\,dx^0$, in coordinates $(x^0,\varrho,q)$ with $\partial_{x^0}=K$:
$$g=\mathsf a(d\varrho^2-\varrho^2(dx^0)^2)+\mathsf b\,\varrho^2d\varrho^2+\mathsf c'\varrho^3d\varrho\,dx^0+\varrho\,d\varrho\,\alpha+\varrho^2dx^0\,\beta'+\mathfrak q .\tag{4.3}$$
Put $V=\varrho e^{x^0}$, $W=\varrho e^{-x^0}$. Then $\varrho^2=VW$, $\varrho\,d\varrho=\frac12d(VW)$, $\varrho^2dx^0=\frac12(W\,dV-V\,dW)$, $d\varrho^2-\varrho^2(dx^0)^2=dV\,dW$ and
$$g=\mathsf a\,dV\,dW+\tfrac{\mathsf b}4d(VW)^2+\tfrac{\mathsf c'}4d(VW)(W\,dV-V\,dW)+\tfrac12d(VW)\,\alpha+\tfrac12(W\,dV-V\,dW)\,\beta'+\mathfrak q,\tag{4.4}$$
with real coefficients that are smooth functions of $(VW,q)$ for $VW\ge0$.

*Extension.* On the collar, $u$ solves $\mathbb E(\widehat g_t+u;\widehat g_t)=0$. In the coordinates $X$, $\sqrt{1\mp x}\,e^{i\psi}$, $\phi$ the tensor $\widehat g_t$ is real-analytic: the $G_{IJ}$ are rational in $(x,j)$ without poles on the closed collar, and the formula above (0.1) is analytic when $A_1,B_1$ are. So the system has the form of Lemma 4.2 for the components of $u$, with $a^{ij}=((\widehat g_t+u)^{-1})^{ij}$, because $\mathbb E(g;g_0)_{ab}=-g^{cd}\partial_c\partial_dg_{ab}+(\text{terms without second derivatives of }g)$. $\mathrm{Re}\,a^{ij}\xi_i\xi_j>0$ was shown in part (a) of the proof of Theorem 1.3. By Lemma 4.2 $u$ is analytic on the collar. So the coefficients in (4.2) are analytic in $(\varrho^2,q)$ up to $\varrho^2=0$. By compactness of $\mathcal H$ they extend analytically to $|\varrho^2|<\epsilon_0$, and (4.4) defines an analytic symmetric tensor on $\mathcal N=\{(V,W,q):|VW|<\epsilon_0\}$. On $VW=0$ it is a Lorentzian metric, because $\mathsf a>0$, $\mathfrak q>0$ there ($\mathrm{Re}\,\widehat g>0$) and its determinant is $-(\mathsf a/2)^2\det\mathfrak q$. It is invariant under the flow $(V,W)\mapsto(e^\sigma V,e^{-\sigma}W)$, which moves every point with $VW\neq0$ to one with $|V|=|W|$. So it is Lorentzian on all of $\mathcal N$ if $\epsilon_0$ is small. $\mathrm{Ric}=0$ on $\mathcal N$ by analytic continuation. Let $M=\mathcal E\cup\mathcal N$, glued along $\{V,W>0\}$. $M$ is Hausdorff, because $\varrho^2=VW$ is continuous on both sides of the gluing region $0<\varrho^2<\epsilon_0$ and tends to different ends of this interval at the two boundaries.

*Horizon.* $K=V\partial_V-W\partial_W$ is a Killing field on $\mathcal N$ and vanishes exactly on $\{V=W=0\}\cong\mathcal H$. By (4.4), $g(K,K)=-\mathsf aVW$. On $W=0$, (4.4) gives $g(\partial_V,\cdot)=\frac12\mathsf a\,dW$ and $g(K,\cdot)=\frac12\mathsf aV\,dW$. So $\{W=0,V\neq0\}$ is a null hypersurface with null generator $K$. For a Killing field, $\nabla_KK=-\frac12\mathrm{grad}\,g(K,K)$, and the differential of $g(K,K)$ at $W=0$ is $-\mathsf aV\,dW=-2g(K,\cdot)$. So $\nabla_KK=K$ on $W=0$: the surface gravity is $1$.

*The fields $T$ and $Z$.* In the coordinates of (4.3) $Z$ is tangent to the factor $\mathcal H$, and the coefficients in (4.2)–(4.4) are invariant under the circle action that it generates on $\mathcal H$. So $Z$, acting on the factor $\mathcal H$ of $\mathcal N$, is a Killing field of $\mathcal N$ that agrees with the given one on $\mathcal N\cap\mathcal E$, and $T=K-\Omega_tZ$ extends as well. The flows of $Z$ and of $K$, $(V,W,q)\mapsto(e^aV,e^{-a}W,q)$, are defined for all times and preserve $\mathcal N$ and $\mathcal E$. So $T$ and $Z$ are complete on $M$. $\square$

*Remark.* Without Lemma 4.2, smooth non-unique extensions of the coefficients in (4.4) still give a smooth Lorentzian extension with the same bifurcate horizon, Ricci-flat on the closed exterior.

**Proposition 4.4.**
1. $\mathcal E$ is the domain of outer communications of $(M,g)$. $\{W=0,V>0\}$ is contained in the future event horizon, and $\{V=0,W>0\}$ in the past event horizon.
2. The slices $x^0=\mathrm{const}$ of $\mathcal E$ are spacelike, up to and including $\mathcal H$.
3. $(\mathcal E,g)$ is globally hyperbolic: every slice $x^0=\mathrm{const}$ is a Cauchy surface.

*Proof.* *A timelike field.* For $p\in\Sigma^\circ$ let $B_p=\{b\in\mathbb R: T+bZ\text{ is timelike at }p\}$. This set is open and convex, since $b\mapsto g(T+bZ,T+bZ)$ is a polynomial of degree 2 with leading coefficient $g(Z,Z)>0$, or, where $Z=0$, a constant. For $g_t$ it is not empty (Lemma 1.1, $t<t_*$). This persists for $g$: on compact subsets of $\Sigma^\circ$ and on the end because $u$ is small, and on the collar with $b=\Omega_t$, because $-g(K,K)=\mathsf a\varrho^2$ and $\mathsf a$ is bounded below there by a positive constant ($\mathrm{Re}\,\widehat g>0$ on the closure of the collar). A partition of unity gives a smooth $Z$-invariant function $b$ on $\Sigma^\circ$ with $b(p)\in B_p$ and $b=0$ for large $r$. So $Y=T+bZ$ is a timelike vector field on $\mathcal E$; it defines the time orientation.

*1.* Let $M_{ext}=\{r>R_2\}\subset\mathcal E$ with a large constant $R_2$. The domain of outer communications is $I^+(M_{ext})\cap I^-(M_{ext})$, and the future (past) event horizon is the boundary of $I^-(M_{ext})$ (of $I^+(M_{ext})$). Let $c(\lambda)$ be a path in $\Sigma^\circ$ from any point to infinity, radial for large parameter. For a constant $C_1$ let $\gamma$ be the curve in $\mathcal E=\mathbb R\times\Sigma^\circ$ that arises by applying the flow of $Z$ for the time $\beta(\lambda)$ to $(x^0(\lambda),c(\lambda))$, where $\dot x^0=\pm C_1$ and $\dot\beta=\pm C_1\,b(c(\lambda))$. Its tangent is $\pm C_1Y$ plus the image of $\dot c$ under an isometry. So $\gamma$ is timelike if $C_1$ is large, depending on the path. These curves connect the given point to $M_{ext}$, to the future and to the past. So $\mathcal E\subset I^+(M_{ext})\cap I^-(M_{ext})$.
 Conversely, on $\mathcal E$ near the horizon $V$ increases and $W$ decreases along $K$. So the null vectors $\partial_V$ on $\{W=0\}$ and $-\partial_W$ on $\{V=0\}$ are future directed. At a point with $W=0$ and for a future directed timelike $X$ this gives $\frac12\mathsf a\,dW(X)=g(\partial_V,X)<0$. So a future directed timelike curve that starts in $\{W\le0\}\subset\mathcal N$ stays in $\{W\le0\}$: it can leave $\mathcal N$ only through $\mathcal N\cap\mathcal E\subset\{W>0\}$. Hence $\{W\le0\}\cap I^-(M_{ext})=\emptyset$. Similarly $\{V\le0\}\cap I^+(M_{ext})=\emptyset$. As $M=\mathcal E\cup\{W\le0\}\cup\{V\le0\}$, the first claim follows, and $\{W=0,V>0\}\subset\partial I^-(M_{ext})$.

*2.* For $g_t$ the induced metric is $G|_{\mathrm{span}(\partial_\phi,\partial_\psi)}+\Lambda(dx^2/G(x)-dy^2/G(y))$. By (S1), $G_{\phi\phi}=jp_1$ and $G_{\phi\phi}G_{\psi\psi}-G_{\phi\psi}^2=j(1-x^2)p_3$ are positive at free points, $\Lambda>0$, and $G(x)>0>G(y)$ for $|x|<1$, $-1/u<y<-1$. So it is positive definite at free points. On the axes it is positive definite by the cone conditions (S2) and the formula above (0.1), since $p_1,p_2>0$ there; near $\mathcal H$ this is in the proof of Lemma 0.1, and for large $r$ it is (S4). Hence it is bounded below by a positive multiple of $\widehat e$, uniformly on $\Sigma^\circ$ and for $t\in I$. Since $u$ is small in $C^0$, the same is true for $g$.

*3.* By 2, $dx^0$ is timelike. So $x^0$ is strictly monotone along every causal curve, and an inextendible causal curve can be written as $\gamma(x^0)=(x^0,c(x^0))$ on an interval $(\alpha_-,\alpha_+)$, with $\dot\gamma=T+\dot c$. We show $\alpha_\pm=\pm\infty$. Let $|\cdot|$ be the norm of $\widehat e$ restricted to $\Sigma^\circ$. Away from the collar $g(T,T)$ and $g(T,\cdot)|_{T\Sigma^\circ}$ are bounded, so $g(\dot\gamma,\dot\gamma)\le0$ and 2 give $|\dot c|\le C$. On the collar write $\dot\gamma=K+v'$ with $v'=\dot c-\Omega_tZ$ tangent to the slice. By (4.3), $g(K,K)=-\mathsf a\varrho^2$ and $|g(K,v')|\le C\varrho^2|v'|$. So $c_0|v'|^2\le C\varrho^2(1+|v'|)$, hence $|v'|\le C\varrho$, and $|\dot\varrho|=|d\varrho(v')|\le C\varrho$. If $\alpha_+<\infty$, these bounds show that $c(x^0)$ stays in a compact subset of $\Sigma^\circ$ and has bounded speed for $x^0\to\alpha_+$. So it converges, and $\gamma$ is extendible, a contradiction. The same holds for $\alpha_-$. So every inextendible causal curve meets every slice exactly once. $\square$

So $(M,g)$ is a stationary, asymptotically flat vacuum black hole with a nondegenerate horizon of cross-section $S^1\times S^2$ and a globally hyperbolic exterior.

## 4.3 The Killing algebra is $\mathrm{span}(T,Z)$

Let $\mathfrak k(s)$ be the Lie algebra of all Killing fields of $(\mathcal E,g_{(s)})$.

**Lemma 4.5.** Let $Y\in\mathfrak k(s)\otimes\mathbb C$, $v=Y^\flat$. For $|x^0|\le1$ and large $r$, $v=\mathsf Bx+\mathsf b+O_\infty(r^{-1})$, $x=(x^0,\mathbf x)$, with a constant antisymmetric matrix $\mathsf B$ and a constant covector $\mathsf b$. If $\mathsf B=0$ and $\mathsf b=0$ then $Y=0$.

*Proof.* Let $e_{\mu\nu}=\partial_\mu v_\nu+\partial_\nu v_\mu=2\Gamma^\lambda_{\mu\nu}v_\lambda$. Then
$$\partial_\mu\partial_\nu v_\lambda=\tfrac12(\partial_\mu e_{\nu\lambda}+\partial_\nu e_{\mu\lambda}-\partial_\lambda e_{\mu\nu}).\tag{4.5}$$
$\Gamma=O_\infty(r^{-3})$, so $|\partial^2v|\le C(r^{-3}|\partial v|+r^{-4}|v|)$. By Gronwall's inequality along rays $|\partial v|+r^{-1}|v|$ is bounded. So $\partial^2v=O(r^{-3})$, $\partial v=\mathsf B+O(r^{-2})$, $v=\mathsf Bx+\mathsf b+O(r^{-1})$. Higher derivatives follow by differentiating (4.5). $\mathsf B$ is antisymmetric because $e\to0$. If $\mathsf B=\mathsf b=0$, integrate from infinity: $\mathsf m(r)=\sup_{|\mathbf x|\ge r}(|\partial v|+|v|/|\mathbf x|)$ satisfies $\mathsf m(r)\le C\int_r^\infty\varsigma^{-3}\mathsf m(\varsigma)d\varsigma\le Cr^{-2}\mathsf m(r)$, so $v=0$ for large $r$. A Killing field that vanishes on an open subset of a connected manifold vanishes. $\square$

**Lemma 4.6.** For small $|s|$ every $Y\in\mathfrak k(s)$ commutes with $T$ and $Z$, and $Y=\alpha_0T+\alpha_1\partial_\phi+\alpha_2\partial_\psi+O_\infty(r^{-1})$ with constants $\alpha_i$.

*Proof.* *(a) Charges.* Write $\mathcal B=\mathcal B^s+\mathcal B^a$ (symmetric and antisymmetric part) in (4.1). For the seeds, exact algebra [`verify_seed_charges.py`] gives in the scale $k_t=1$
$$\mu=\frac{8u(1+t)}{(1-u)(1-ut)}>0,\qquad g_{t\phi}\sim c_\phi\frac{a^2}{r^4},\quad g_{t\psi}\sim c_\psi\frac{b^2}{r^4},\qquad\frac{c_\phi}{c_\psi}=\frac{1-6v+v^2+\lambda(1+v)}{2\sqrt v\,(1-\lambda+v)},$$
$v=u^2t$, $\lambda=u(1+t)$. Since $\lambda\ge2\sqrt v$, numerator minus denominator is at least $1-6v+v^2+2\sqrt v(1+v)-2\sqrt v(1+v)+4v=(1-v)^2>0$, so $c_\phi/c_\psi>1$. By Proposition 4.1, for $g_{(s)}$ still $\mu>0$, and $\mathcal B^a$ is close to that of $g_t$. $\mathcal B^a\in\Lambda^2\mathbb R^4$ is invariant under $Z$. The weights $(w_\phi,w_\psi)$ of $\mathbb T^2$ on $\Lambda^2\mathbb R^4$ are $(0,0)$ twice, $\pm(1,1)$, $\pm(1,-1)$, on which $Z=\partial_\phi+2\partial_\psi$ has weights $0,\pm3,\mp1$. So $\mathcal B^a$ lies in the maximal torus $\mathfrak t=\mathrm{span}(\partial_\phi,\partial_\psi)$ of $so(4)$, with coefficients satisfying $c_\phi\ne\pm c_\psi$. The roots of $so(4)$ are $\pm1\pm1$, so $\mathcal B^a$ is regular and its centralizer in $so(4)_{\mathbb C}$ is $\mathfrak t_{\mathbb C}$.

*(b) Common eigenvectors.* $\mathfrak k(s)_{\mathbb C}$ is finite-dimensional and invariant under the commuting maps $\mathrm{ad}_T,\mathrm{ad}_Z$; $\mathrm{ad}_Z$ is diagonalizable with eigenvalues in $i\mathbb Z$, because $Z$ generates a circle action. Let $Y\ne0$, $[T,Y]=cY$, $[Z,Y]=iwY$. With Lemma 4.5, $\partial_{x^0}(\mathsf Bx+\mathsf b)=c(\mathsf Bx+\mathsf b)$. The left side is constant. If $c\ne0$ this gives $\mathsf B=0$, then $\mathsf b=0$ and $Y=0$. So $c=0$; $Y$ is $T$-invariant, there is no boost part, and
$$Y=(\mathsf A\mathbf x+\mathsf b)\cdot\partial_{\mathbf x}+\mathsf b_0T+O_\infty(r^{-1}),\qquad\mathsf A\in so(4)_{\mathbb C}.$$
$Y$ commutes with $T$ and preserves $g$, so $\mathcal L_Y\mathcal F=0$ for $\mathcal F=d(g(T,\cdot))$, and $Y(g_{tt})=0$. By (4.1), $\mathcal F_{ij}=O_\infty(r^{-4})$, with leading part $\mathcal F^0=d(\mathcal B_{ij}x^jr^{-4}dx^i)$ up to $O_\infty(r^{-5})$, and $\mathcal F_{ti}=O_\infty(r^{-3})$. In the $ij$ components of $\mathcal L_Y\mathcal F=0$, the contributions of $\mathsf b$, of the $O_\infty(r^{-1})$ remainder of $Y$, and the terms $\mathcal F_{tj}\partial_iY^t$ are $O(r^{-5})$. So $\mathcal L_{\mathsf A\mathbf x}\mathcal F^0=0$, i.e. the 1-form $\omega r^{-4}$, $\omega=\mathcal B'_{ij}x^jdx^i$, $\mathcal B'=\pm[\mathsf A,\mathcal B]$, is closed. Contract $d(r^{-4}\omega)=r^{-6}(r^2d\omega-4(\mathbf x\cdot d\mathbf x)\wedge\omega)=0$ with $\mathbf x$. With $\mathcal B'=S+S^a$ (symmetric and antisymmetric part) this gives $S^a\mathbf x=-2S\mathbf x+2|\mathbf x|^{-2}(\mathbf x\cdot S\mathbf x)\mathbf x$ for all $\mathbf x$. So $|\mathbf x|^{-2}(\mathbf x\cdot S\mathbf x)\mathbf x$ is linear in $\mathbf x$, hence $S$ is a multiple of the identity and $S^a=0$. As $\mathsf A$ is antisymmetric, $S^a=\pm[\mathsf A,\mathcal B^a]$. So $\mathsf A\in\mathfrak t_{\mathbb C}$, which has $Z$-weight $0$.
 If $w\ne0$: then $\mathsf A=0$ and $\mathsf b_0=0$, and $0=Y(g_{tt})=-2\mu\,(\mathsf b\cdot\mathbf x)r^{-4}+O(r^{-4})$. Since $\mu\neq0$, $\mathsf b=0$ and $Y=0$ by Lemma 4.5, a contradiction. So $w=0$, and then $\mathsf b=0$, since $Z$ has only the weights $\pm1,\pm2$ on $\mathbb C^4$.

*(c) Conclusion.* By (b), $\mathrm{ad}_Z=0$ on $\mathfrak k(s)$ and $\mathrm{ad}_T$ is nilpotent. If $\mathrm{ad}_T\neq0$ there are $Y,k\in\mathfrak k(s)_{\mathbb C}$ with $[T,Y]=k\ne0$, $[T,k]=0$. By Lemma 4.5 applied to $Y$, the asymptotic part of $k=\partial_{x^0}Y$ is a constant vector $\mathsf B_{\cdot0}$, which is spatial since $\mathsf B_{00}=0$. By (b) the asymptotic part of $k$ lies in $\mathrm{span}(T,\mathfrak t)_{\mathbb C}$. So it vanishes and $k=0$, a contradiction. So all of $\mathfrak k(s)$ commutes with $T$ and $Z$, and (b) applies to every element. $\square$

**Theorem 4.7.** There is $s_2>0$ such that $\mathfrak k(s)=\mathrm{span}(T,Z)$ for $0<|s|\le s_2$.

*Proof.* Otherwise there are $s_n\to0$, $s_n\ne0$, and $Y_n\in\mathfrak k(s_n)\setminus\mathrm{span}(T,Z)$. By Lemma 4.6 and since $Z=\partial_\phi+2\partial_\psi$, after subtracting a combination of $T$ and $Z$ we have $Y_n=\alpha\partial_\phi+O_\infty(r^{-1})$; $\alpha\ne0$ by Lemma 4.5, and we normalize $\alpha=1$. Let $V_n=Y_n-\partial_\phi=O_\infty(r^{-1})$. It commutes with $T$ and $Z$. We pass to a subsequence with $t_n=t(s_n)\to t_b$ and (3.4). Let $h_n=g_{(s_n)}-g_{t_n}$. As $\partial_\phi$ is a Killing field of $g_{t_n}$,
$$\mathcal L_{V_n}g_{t_n}=\mathcal L_{Y_n}g_{t_n}=-\mathcal L_{Y_n}h_n=-\mathcal L_{\partial_\phi}h_n-\mathcal L_{V_n}h_n=:S_n .\tag{4.6}$$
*Estimate $V_n=O(s_n)$.* Let $v_n=V_n^\flat$ (index lowered with $g_{t_n}$). As in (4.5), $\partial^2v_n$ is a combination of $\partial S_n$, $\Gamma\,\partial v_n$, $\partial\Gamma\,v_n$. On the end $|\partial^\alpha\mathcal L_{\partial_\phi}h_n|\le C|s_n|r^{-2-|\alpha|}$ by Proposition 4.1, and $\partial\mathcal L_{V_n}h_n$ is bounded by $C|s_n|(r^{-2}|\partial^2v_n|+r^{-3}|\partial v_n|+r^{-4}|v_n|)$. So for small $|s_n|$
$$|\partial^2v_n|\le C\big(|s_n|r^{-3}+r^{-3}|\partial v_n|+r^{-4}|v_n|\big),$$
and since $v_n,\partial v_n\to0$ at infinity, integration from infinity gives $|\partial v_n|\le C|s_n|r^{-2}$, $|v_n|\le C|s_n|r^{-1}$ for $r\ge R_1$, with $C,R_1$ independent of $n$. On a compact connected subset of $\mathcal E$ the same identity is a linear ordinary differential inequality for $(v_n,\partial v_n)$ along paths, with source $O(|s_n|)$, so $|v_n|+|\partial v_n|\le C|s_n|$ there; higher derivatives follow by differentiating.

*Limit.* After passing to a subsequence $V_n/s_n\to\mathsf W$ in $C^\infty_{loc}(\mathcal E)$, $\mathsf W=O_\infty(r^{-1})$, $[T,\mathsf W]=[Z,\mathsf W]=0$, and
$$\mathcal L_{\mathsf W}g_{t_b}=-\mathcal L_{\partial_\phi}h_* .$$
Let $\mathsf W^{(N)}$ and $h_{*,N}$ be the components of character $e^{iN\theta}$ (averages over $\mathbb T^2$). By (0.4), $\mathcal L_{\mathsf W^{(N)}}g_{t_b}=-2iN\,h_{*,N}$. So $h_{*,N}=Dw$ with $w=\frac i{2N}(\mathsf W^{(N)})^\flat$, a smooth $T,Z$-invariant covector field on $\mathcal E$ (axes included), of character $e^{iN\theta}$, $w=O_\infty(r^{-1})$. By §3.5, $\beta h_*=0$, so $W_1w=-\beta Dw=0$ on $\mathcal E$.

*Regularity at the horizon.* $\widehat w=E_{t_b}w$ is smooth on $\widehat M\setminus\mathcal H$. By Lemma 1.2 applied to $(g,w)\mapsto\mathcal L_{w^\sharp}g$, on the collar $\mathcal L_{\widehat w^\sharp}\widehat g_{t_b}=E_{t_b}h_{*,N}$, whose right side is smooth on $\widehat M$. The identity (4.5), with $\widehat g_{t_b}$ in place of $g$, expresses all second derivatives of $\widehat w$ linearly through $(\widehat w,\partial\widehat w)$ and $(E h_{*,N},\partial Eh_{*,N})$ with coefficients that are smooth across $\mathcal H$. Along paths of bounded length in the collar minus $\mathcal H$ this gives bounds for $\widehat w,\partial\widehat w$, hence for $\partial^2\widehat w$. $\mathcal H$ has codimension 2; so $\widehat w$ extends to a Lipschitz section, and with cutoffs $\chi_\epsilon$ vanishing for $\varrho<\epsilon$, $\int|\widehat\nabla\chi_\epsilon|=O(\epsilon)$, it is a weak solution of $\widehat W_1\widehat w=0$ on $\widehat M$. By elliptic regularity it is smooth. By Lemma 2.2, $\widehat w=O_\infty(r^{-2})$, so $\widehat w\in\mathcal X^1$. By $(\mathrm H_N)$1, $\widehat w=0$. So $h_{*,N}=0$, which contradicts $\ell_N(h_*)=1$. $\square$

*Remark.* The proof uses only that $D(t(s),s)=0$. So one constant $s_2$ works for all zeros $(t,s)$ of $D$ in $I\times[-s_2,s_2]$, $s\ne0$, not only for one selection $t(s)$.

**Corollary 4.8.** For $0<|s|\le s_2$ the identity component of the isometry group of $(\mathcal E,g_{(s)})$ (and of $(M,g_{(s)})$) is $\mathbb R\times U(1)$, generated by $T$ and $Z$. In particular $g_{(s)}$ is not isometric to any black ring with two commuting axial Killing fields.

*Proof.* The Lie algebra of the isometry group consists of the complete Killing fields, so it is contained in $\mathfrak k(s)=\mathrm{span}(T,Z)$; a Killing field of $M$ restricts to $\mathcal E$ and is determined by the restriction, because $M$ is connected. Both $T$ and $Z$ are complete, on $\mathcal E$ and on $M$ (Proposition 4.3). The flow of $\alpha T+\beta Z$ is trivial at parameter $1$ iff $\alpha=0$, $\beta\in2\pi\mathbb Z$. $\square$

*On the wording "exactly $\mathbb R\times U(1)$".* This is the statement about continuous isometries in Reall's conjecture ("admit exactly two commuting Killing vector fields" [Reall, §2.1]). By construction $g_{(s)}$ also has discrete isometries: the rotation $\psi\mapsto\psi+2\pi/N$ and the simultaneous reversal $(x^0,\phi,\psi)\mapsto-(x^0,\phi,\psi)$.

## References for Part 4

* [Reall] H. S. Reall, *Higher dimensional black holes and supersymmetry*, arXiv:hep-th/0211290, §2.1.
* Lemma 4.2 is classical in much greater generality; see S. Blatt, *On the analyticity of solutions to non-linear elliptic partial differential equations*, arXiv:2009.08762 (opened), and the references there. For scalar equations that paper gives a short proof by a different method. The proof above does not depend on it.

---

<!-- source: part5_N4096.md -->

# Part 5. The harmonic $N=4096$

Notation as in Parts 0–3. In this part $N=4096$ and
$$I=[t_1,t_2],\qquad t_1=t_*-\frac{0.57}N,\qquad t_2=t_*-\frac{0.54}N .$$
We write $\sigma=N(t_*-t)$; so $I$ is the interval $0.54\le\sigma\le0.57$. Here $t_*$ is the number of (S5); it is constructed and enclosed in §5.8. Terminating decimals denote rational numbers. $c=(1-u)/u$, $y=-1-cj$, $R=x-y=1+x+cj$, $\nu=u^2t$.

**Theorem 5.1.** Hypothesis $(\mathrm H_N)$ of Part 3 holds for $N=4096$, with the interval $I$, $\beta_0=\eta=0.14$, and $r_N$, $\ell_N$ defined in (5.10).

*Scale.* In this part the scale of the PS metric is $k_t=1/u$ instead of the one with $\kappa=1$. The two metrics are related by $g_t=\mathsf s^2\,\Phi^*g_t^{(1/u)}$, where $\mathsf s=\mathsf s(t)>0$ is a constant and $\Phi$ multiplies $x^0$ by a constant. $\Phi^*$ preserves $T,Z$-invariance, characters, regularity and the involution $\sigma$, and $W_s$ is multiplied by $\mathsf s^{-2}$. The encoding $E_t$, regularity, the spaces and $(\mathrm H_N)$ were defined for the metric with $\kappa=1$; for $g_t^{(1/u)}$ they are defined by transport with $\Phi$. So if $(\mathrm H_N)$ holds for $g_t^{(1/u)}$ with $r_N,\ell_N$, it holds for $g_t$ with $\mathsf s^{-1}\Phi^*r_N$ and $\mathsf s^{-1}\ell_N\circ(\Phi^{-1})^*$, with the same $\beta_0$ and the same function $d_N$. Below, $r_N$ and $\ell_N$ do not depend on $t$; after the rescaling they depend on $t$ through $\mathsf s(t)$ and $\Phi$, which are smooth in $t$, so the continuity required in $(\mathrm H_N)$ holds.

The proof is computer-assisted. It uses the inequalities (C1)–(C8) below. They are proved in ball arithmetic (Arb, through python-flint 0.9.0) by `arb/certify_4096.py`, and a second time by the programs in `second_code/`, which were written independently (§5.8). The programs are new; they start from the raw PS metric. From the prior package only *data* are taken: the centre, the size and the constant frame of $D$, the weights $w_i$, the parameters $\alpha_i,\gamma,\eta$, the range $[.54,.57]$ of $N(t_*-t)$, a constant $15\times15$ matrix $\mathsf L$ and two trial polynomials. No property of these data is assumed.

Plan: §5.1 gives a lower bound of the wave operators in a positive Lorentzian pairing, good away from the contact orbit. §5.2 evaluates it outside a small rectangle $D$. §5.3–5.4 treat $D$ with a constant pairing and an oscillator comparison. §5.5 joins the two. §5.6 proves items 1, 2 and §5.7 item 3 of $(\mathrm H_N)$. §5.8 describes the arithmetic.

## 5.1 The Lorentzian form

Let $0<t<1$. The slice $\Sigma^\circ$ is spacelike by (S1). Let $n=L^{-1}(T+\omega^Am_A)$ be its unit normal, $m_1=\partial_\phi$, $m_2=\partial_\psi$, $L>0$ the lapse, and $d\mu_g=\sqrt{-g}\,dx\,dj\,d\phi\,d\psi$ the spacetime volume per unit $x^0$. At a free point take an orthonormal frame $e_0=n$, $e_A$ ($A=1,2$) in the span of $m_1,m_2$, $e_i$ ($i=3,4$) meridional, invariant under $T,\partial_\phi,\partial_\psi$. Let $(\cdot,\cdot)_+$ be the positive Hermitian product on covariant tensors induced by $g^{-1}+2n\otimes n$ on covectors, $|\cdot|_+$ its norm, and $\mathsf J$ the reflection $n\mapsto-n$ on every slot. Then $(u,v)_+=[\mathsf Ju,v]$, where $[\cdot,\cdot]$ is the Hermitian extension of the contraction with $g$.

*Second fundamental form.* $n$ is a combination $\nu^IX_I$ of commuting Killing fields with coefficients depending only on $(x,j)$. So $\mathcal L_ng=d\nu^I\otimes X_I^\flat+X_I^\flat\otimes d\nu^I$, and the only nonzero components of $K(X,Y)=g(\nabla_Xn,Y)$ on $\Sigma^\circ$ are $K_{iA}=K(e_i,e_A)=K(e_A,e_i)$. Put
$$K_0^2=\sum_{i,A}K_{iA}^2,\qquad \mathsf r^2=\sum_{i,A}g(\nabla_{k^\sharp}e_A,e_i)^2 .$$
$k^\sharp$ is tangent to the orbits, so $\mathsf r$ does not depend on the choice of the invariant frame.

**Lemma 5.2.** Let $v$ be a covariant tensor field ($s=1$, or $s=2$ and symmetric) of character $e^{i\ell\theta}$, $\ell>s$, such that $E_tv$ is smooth with compact support in $\widehat M$. Then
$$\mathrm{Re}\int_{\Sigma^\circ}(v,W_sv)_+\,d\mu_g\ \ge\ \int_{\Sigma^\circ}\big[\ell^2P_t-2s\ell\,\mathsf r-3s^2K_0^2-2\cdot1_{s=2}|\mathrm{Riem}|_+\big]|v|_+^2\,d\mu_g .\tag{A1}$$
If $\psi$ is a real Lipschitz function of $(x,j)$, constant near the horizon, then
$$\mathrm{Re}\int(\psi^2v,W_sv)_+d\mu_g\ \ge\ \int\Big(\psi^2\big[\ell^2P_t-2s\ell\,\mathsf r-3s^2K_0^2-2\cdot1_{s=2}|\mathrm{Riem}|_+\big]-|d\psi|^2-2sK_0|\psi||d\psi|\Big)|v|_+^2\,d\mu_g .\tag{A3}$$

*Proof.* *The connection $D$.* For a vector $X$ let $a_X=\nabla_Xn$ (it is orthogonal to $n$) and $b_X=-a_X\otimes n^\flat+n\otimes a_X^\flat$, so $b_Xn=a_X$ and $b_Xw=g(a_X,w)n$ for $w\perp n$. $b_X$ is $g$-skew, anticommutes with $\mathsf J$, is symmetric for $(\cdot,\cdot)_+$ and has norm $|a_X|_+$. Let $B_X$ be its action on tensors as a derivation; $\|B_X\|\le s|a_X|_+$. Put $D_X=\nabla_X-B_X$. Then $Dg=0$ and $Dn=0$, so $D\mathsf J=0$ and $D$ is compatible with $(\cdot,\cdot)_+$.

*Integration by parts.* For $u$ with the same character and support properties,
$$\int(u,W_sv)_+d\mu_g=\mathsf F(u,v):=\int\Big\{g^{ab}\big((D_a-B_a)u,(D_b+B_b)v\big)_+-2\cdot1_{s=2}(u,\mathrm{Riem}\,v)_+\Big\}d\mu_g ,\tag{5.1}$$
since $\nabla_a\mathsf Ju=\mathsf J(D_a-B_a)u$. There is no boundary term: the vector field $X^b=[\mathsf Ju,\nabla^bv]$ is $T$-invariant and smooth on $\Sigma^\circ$ (the axes are interior points of $\Sigma^\circ$), and its flux through $\{j=1-\epsilon\}$ is $\int L\,g(X,e)\,dA$ with $e$ the unit meridional normal. $L=O(\epsilon^{1/2})$. Along the ray $\tau=0$ the frame $(e_0,e_A,e_i)$ corresponds under $E_t$ to a frame of $\widehat M$ that is bounded with bounded inverse and bounded first derivatives up to $\mathcal H$: $\partial_\tau/\varrho$ at $\tau=0$ is a constant vector of the Cartesian plane, and $(\omega^A-\zeta\Omega^A)m_A/L=O(\epsilon^{1/2})$ by (S3). So $|v|_+$, $|u|_+$ and $|D_ev|_+$ are bounded, and $B_e$ is bounded because $K$ is. Hence the flux tends to $0$ as $\epsilon\to0$. (Near the axes use a smooth frame of $\Sigma^\circ$ in place of $e_A,e_i$.)

*Pointwise algebra at a free point.* Take $u=v$ in (5.1). With $\varepsilon_0=-1$ and $\varepsilon_a=1$ otherwise,
$$\mathrm{Re}\,g^{ab}((D_a-B_a)v,(D_b+B_b)v)_+=\sum_a\varepsilon_a\big(|D_av|_+^2-|B_av|_+^2\big),$$
because the cross terms $(D_av,B_av)_+-(B_av,D_av)_+$ are imaginary. We drop $\sum_i|D_iv|_+^2\ge0$ and $+|B_0v|_+^2\ge0$. Next, $\sum_{a\ne0}|B_av|_+^2\le s^2\sum_{a\neq0}|a_{e_a}|^2|v|_+^2=2s^2K_0^2|v|_+^2$. For the orbit directions $a=0,A$, the components of $v$ in the invariant frame have derivative $i\ell k(e_a)$ times themselves. So $D_av=i\ell k(e_a)v+C_av$, where $C_a$ is the connection matrix of $D$ in an orthonormal frame adapted to $n$: a $(\cdot,\cdot)_+$-skew endomorphism. By Koszul's formula $g(\nabla_{e_a}e_B,e_C)=0$ and $g(\nabla_{e_a}e_i,e_{i'})=0$ for orbit vectors $e_a$. So on one slot $C_a$ exchanges the angular and the meridional plane, with off-diagonal block $g(\nabla_{e_a}e_B,e_i)$. Therefore
$$\sum_A|D_Av|_+^2-|D_0v|_+^2=\ell^2P_t|v|_+^2+2\ell\,\mathrm{Re}(iv,C_{k^\sharp}v)_++\sum_A|C_Av|_+^2-|C_0v|_+^2 ,$$
with $k^\sharp=\sum_Ak(e_A)e_A-k(n)n$. A skew map with off-diagonal block $\mathsf M$ has norm $\sigma_{\max}(\mathsf M)\le|\mathsf M|$. So the second term is at least $-2s\ell\mathsf r|v|_+^2$. For the last one, $g(\nabla_ne_A,e_i)=g(\nabla_{e_A}n,e_i)=K_{iA}$, because $n$ and $e_A$ are combinations of commuting fields with coefficients constant along the orbits, hence $[n,e_A]=0$. So $|C_0v|_+^2\le s^2K_0^2|v|_+^2$. The curvature term is at least $-2|\mathrm{Riem}|_+|v|_+^2$ by Cauchy–Schwarz. This proves (A1): the integrand of $\mathsf F(v,v)$ is bounded, and the lower bound is integrable since $v$ vanishes to order $\geq 1$ on each axis.

*(A3).* The same pointwise bound holds almost everywhere for $\mathsf F(\psi v,\psi v)$, and (5.1) holds with $u=\psi^2v$. Expanding,
$$\mathsf F(\psi v,\psi v)-\mathrm{Re}\,\mathsf F(\psi^2v,v)=\int\big[|d\psi|^2|v|_+^2-2\psi\,\mathrm{Re}(v,B_{\nabla\psi}v)_+\big]d\mu_g ,$$
and $|a_X|\le K_0|X|$ for meridional $X$, so $\|B_{\nabla\psi}\|\le sK_0|d\psi|$. $\square$

**Coordinate formulas.** Let $f_{AB}=g(m_A,m_B)$, $\omega^A=-f^{AB}g(T,m_B)$. From $\nu^I=L^{-1}(1,\omega^A)$ and $g(\nabla_XY,\partial_i)=-\frac12\partial_iG(X,Y)$ for orbit vectors with constant coefficients,
$$K(\partial_i,m_A)=\tfrac1{2L}f_{AB}\,\partial_i\omega^B,\qquad k(n)=\tfrac1Lk_A\omega^A,\qquad V^A=f^{AB}k_B,\qquad P_t=k_AV^A-k(n)^2,$$
$$g(\nabla_{k^\sharp}m_A,\partial_i)=-\tfrac12\big[V^B\partial_if_{AB}+2k(n)K(\partial_i,m_A)\big],\qquad (k_1,k_2)=(2,-1).\tag{5.2}$$

## 5.2 Outside the rectangle $D$

**The rectangle.** Let
$$x_c=-0.26627094068047524,\quad j_c=0.6349773266624049,\quad F_{33}=0.42534474919988874,\quad F_{44}=0.1265107874437668,$$
where these four decimals, and those of the matrix $(F_{ba})$ in §5.3, stand for the nearest binary64 numbers (the programs use these exact rational numbers), and
$$x=x_c+F_{33}z_1,\qquad j=j_c+F_{44}z_2,\qquad (l_1,l_2)=(0.18,0.30),\qquad s_D=\max_i|z_i|/l_i,\qquad D=\{s_D<1\}.$$
$\overline D$ lies in $-0.343<x<-0.189$, $0.596<j<0.674$. So it consists of free points and $\zeta=0$ there (§0.2).

**Exact data.** `arb/ringadm.py` derives, by exact polynomial division from the PS metric,
$$f_{\phi\phi}=\frac{jF_1}{R^2},\quad f_{\phi\psi}=\frac{j(1-x^2)F_{12}}{R^2},\quad f_{\psi\psi}=\frac{(1-x^2)F_2}{R^2},\qquad (F_1,F_{12},F_2)=\frac1{u^2(1-\nu)^2H}\Big(\frac{A_1}{d^2},\frac{A_3}d,A_2\Big),\quad d=(1-u)(1-ut),$$
$$\omega^\phi=-R^2C_0\frac{W_3}{E_5},\quad \omega^\psi=-R^2C_0\frac{\sqrt t(2+cj)W_2}{E_5},\quad \omega^A=\Omega^A+(1-j)Y^A,\quad L^2=(1-j)\,\ell_b,\quad \ell_b=\frac{u(1-u)^2(1-ut)s_0(2+cj)(1+uty)H}{E_5},$$
$$P_t=\frac{R^2}{j(1-x^2)}F_p,\qquad F_p=\frac{u^3\,\mathsf P}{4(1-u)^2s_0(2+cj)(1-j)(1+uty)H},\qquad s_0=(1+ux)(1+utx).$$
Here $H,A_1,A_2,A_3,E_5,W_2,W_3,\mathsf P$ and the numerators of $Y^A$ are polynomials in $(x,j)$ with coefficients in $\mathbb Z[u^{\pm1},\sqrt t]$. They are not printed here: the displayed formulas and the metric of [PS] determine them, and the program writes their coefficient tables to `arb/ringadm.pkl`. ($\mathsf P$ has the closed form (5.13) below.) Further, $C_0=\lambda u^2\sqrt{(1-u^2)(1-u^2t^2)}$, and $H,A_1,A_2,E_5>0$ on the closed rectangle (`verify_seed_positivity.py`). At the horizon $k_A\Omega^A=0$ gives $k(n)=(1-j)k_AY^A/L$. With $x=\cos\alpha$, $j=\sin^2\beta$ the spatial metric is
$$\gamma=R^{-2}\big[A\,d\alpha^2+B\,d\beta^2+jF_1d\phi^2+2j(1-x^2)F_{12}d\phi d\psi+(1-x^2)F_2d\psi^2\big],\qquad A=\frac{2H}{u^2(1-\nu)^2s_0},\quad B=\frac{8H}{u^3(1-\nu)^2(2+cj)(1+uty)} .$$

**Frozen scaled coordinates.** Let $q_0=(\alpha_0,\beta_0)$ be a free point, $s_0'=\sin\alpha_0$, $v_0=\sin\beta_0$, $d_0=\min(s_0',v_0)$, $R_0=R(q_0)$. Use coordinates $\alpha=\alpha_0+d_0z_1$, $\beta=\beta_0+d_0z_2$, $\phi=d_0z_3/v_0$, $\psi=d_0z_4/s_0'$ and the metric $\hat g=(R_0/d_0)^2g$. Then, with hats for $\hat g$,
$$\hat P=\tfrac{d_0^2}{R_0^2}P_t,\quad \hat{\mathsf r}=\tfrac{d_0^2}{R_0^2}\mathsf r,\quad \hat K_0^2=\tfrac{d_0^2}{R_0^2}K_0^2,\quad |\widehat{\mathrm{Riem}}|_+=\tfrac{d_0^2}{R_0^2}|\mathrm{Riem}|_+ ,\tag{5.3}$$
$$\hat\gamma=\tfrac{R_0^2}{R^2}\Big[A\,dz_1^2+B\,dz_2^2+\tfrac{v^2}{v_0^2}F_1dz_3^2+2v_0s_0'\tfrac{v^2}{v_0^2}\tfrac{s^2}{s_0'^2}F_{12}dz_3dz_4+\tfrac{s^2}{s_0'^2}F_2dz_4^2\Big],\qquad \hat k=\tfrac{2d_0}{v_0}dz_3-\tfrac{d_0}{s_0'}dz_4,$$
$$\hat k(\hat n)=\frac{d_0k_A\omega^A}{R_0L},\qquad \hat K(\partial_{z_i},\partial_{z_A})=\frac12\sum_B\hat f_{AB}\,\rho_B\frac{\partial_{z_i}\omega^B}{R_0L},\qquad \rho=(v_0,s_0'),$$
where $s=\sin\alpha$, $v=\sin\beta$. At $z=0$ all these quantities and the first and second $z_1,z_2$-derivatives of $\hat\gamma$ are polynomial expressions in the 2-jets of the regular coefficients and in the numbers $x,s_0',v_0,\cos\beta_0$ and
$$\frac{d_0}{s_0'},\ \frac{d_0}{v_0}\in[0,1],\qquad \frac{d_0s_0'}{R_0}\le\frac1{\sqrt{2c}},\qquad \frac{d_0v_0}{R_0}\le\frac1c,\qquad \frac{d_0^2}{R_0}\le\frac1c .\tag{5.4}$$
(Since $1+x\ge\frac12(1-x^2)$, $R\ge\frac12s^2+cv^2$; use $d_0\le s_0',v_0$ and $\frac12p^2+cq^2\geq\sqrt{2c}\,pq$.) For example $\partial_{z_1}(R/R_0)=-d_0s_0'/R_0$, $\partial_{z_2}(R/R_0)=2c\cos\beta_0\,d_0v_0/R_0$. In $\partial_{z_i}\omega^B/L$ the factor $\sqrt{1-j}=\cos\beta$ of $L$ is cancelled exactly for $j\ge\frac12$ by using $\omega^B=\Omega^B+\cos^2\!\beta\,Y^B$. For $j<\frac12$ the factor $R^2$ of $\omega^B$ is used to cancel $1/R_0$. So all enclosures stay bounded up to the axes, the horizon, the corners and infinity.

*Lower bound of $\hat P$.* We use the largest of $|\hat k_{ang}|^2_{\hat f}-\hat k(\hat n)^2$, of $1/\mathrm{tr}\hat f-\hat k(\hat n)^2$ (one of $d_0/v_0$, $d_0/s_0'$ is $1$), and of $\hat P=F_p/\max(1-x^2,j)$.

*Upper bound of $|\widehat{\mathrm{Riem}}|_+$.* Let $D_1,D_2,\mathsf K,\mathsf K_1$ be the Frobenius norms at $z=0$, in a constant frame orthonormal for $\hat\gamma(0)$, of the first and of the second derivatives of $\hat\gamma$, of $\hat K$ (so $\mathsf K^2=2\hat K_0^2$) and of the first derivatives of $\hat K$. *All* indices, also those of the derivatives, refer to this frame, and the sums run over all values of all indices: $D_1^2=\sum_{a,b,c}(\partial_a\hat\gamma_{bc})^2$, $D_2^2=\sum_{a,b,c,d}(\partial_a\partial_b\hat\gamma_{cd})^2$, $\mathsf K_1^2=\sum_{a,b,c}(\partial_a\hat K_{bc})^2$. The Christoffel symbols of the first kind have norm $\le\mathsf G=\frac32D_1$. The formula $R_{abcd}=\frac12(\partial_b\partial_c\gamma_{ad}+\partial_a\partial_d\gamma_{bc}-\partial_a\partial_c\gamma_{bd}-\partial_b\partial_d\gamma_{ac})+\Gamma\Gamma-\Gamma\Gamma$ and the Gauss equation bound the purely spatial components of the spacetime curvature by $\mathsf S=2D_2+2\mathsf G^2+2\mathsf K^2$. By Codazzi, the components with one index $n$ in a fixed position have norm $\le\mathsf B=2(\mathsf K_1+2\mathsf G\mathsf K)$. In vacuum $R_{nanb}=\sum_lR_{lalb}$ (sum over the four spatial directions), of norm $\le2\mathsf S$. There are four positions in each of the two last cases, so
$$|\widehat{\mathrm{Riem}}|_+^2\le\mathsf S^2+4\mathsf B^2+4(2\mathsf S)^2=17\mathsf S^2+4\mathsf B^2 .\tag{5.5}$$

> **(C1)** For all $t\in[t_*-\frac{0.57}{4096},t_*]$ and all free points with $s_D\ge0.999999$: $\ 4\hat{\mathsf r}+\frac1{4096}\big(12\hat K_0^2+2\sqrt{17\mathsf S^2+4\mathsf B^2}\big)<\frac12\cdot4096\,\hat P$. [`exterior.py`, `run_exterior.py`]

The closed rectangle $[-1,1]\times[0,1]$ is bisected adaptively. Each of the 7284 accepted boxes (16 parameter pieces) satisfies the inequality for all its points, and the 482 rejected ones lie in $\{s_D<0.999999\}$. Divided by $\ell^2P_t$, the loss in (A1) decreases with $\ell$, and for $s=1$ it is smaller than for $s=2$. So for *every* $\ell\ge4096$ and $s=1,2$ the bracket in (A1) is at least $\frac12\ell^2P_t$ at all free points with $s_D\ge1$. This is the port of the prior certificate B2. (Prior bounds for the same region: $\hat P>4.26\cdot10^{-5}$ and relative loss $<0.966$. With acceptance tolerance $0.97$ the new code gives $\hat P>4.148\cdot10^{-5}$ and $<0.96976$; these two numbers depend on the subdivision. With tolerance $\frac12$ it gives $\hat P>5.630\cdot10^{-5}$ and $<0.49989$, which is better in both.)

## 5.3 The reduced operator on $D$

**Frame and amplitudes.** Let $e_0,e_1,e_2$ be the constant combinations $e_a=\sum_bF_{ba}\,\partial_b$ of $\partial_{x^0},\partial_\phi,\partial_\psi$ and $e_3=F_{33}\partial_x$, $e_4=F_{44}\partial_j$, with these constants $F_{ba}$ (nearest binary64 numbers):

| $F_{ba}$ | $a=0$ | $a=1$ | $a=2$ |
|---|---|---|---|
| $b=0$ | 11.811457005279674 | 0 | 0 |
| $b=1$ | 0.9121157217379463 | 0.06111707187357978 | 0.05528857776210039 |
| $b=2$ | 1.346989735828403 | -0.35500756390032795 | 0.11057715552420078 |

The first row shows that $e_1,e_2$ are spatial. (The entries have nothing to do with the functions $F_1,F_{12},F_2$ of §5.2.) The fields $e_a$ commute and $e_3=\partial_{z_1}$, $e_4=\partial_{z_2}$. In this frame $g=G_{ab}(z)\oplus\mathrm{diag}(1/H_1,1/H_2)$. For $h=e^{i\ell\theta}U(z)$ write $U_{ab}=\mathsf i_{ab}(\mathsf Lf)_{ab}$, where $\mathsf i_{ab}=i$ if exactly one of $a,b$ is meridional and $\mathsf i_{ab}=1$ otherwise, the 15 independent slots $(a,b)$, $a\le b$, are ordered row by row, $(0,0),(0,1),\dots,(0,4),(1,1),\dots,(4,4)$, and $\mathsf L$ is the constant rational matrix of `ring_finite_basis.txt` (15 lines of 15 integers; line = slot, column = component of $f$, entry = integer$/10^9$). For covectors $U_a=\mathsf i_af_a$, with $\mathsf i_a=i$ for meridional $a$. With $\Gamma$ in this frame put
$$(\mathcal D_ch)_{ab}=-\Gamma^p_{ca}h_{pb}-\Gamma^p_{cb}h_{ap},\qquad V^c=g^{ab}\Gamma^c_{ab},\qquad H_i=g^{-1}(dz_i,dz_i).$$
Then $\nabla_c=\partial_c+\mathcal D_c$, $\partial_c=i\ell k_c$ on orbit indices, $V^c=0$ for orbit indices $c$, and $-\Box\,dz^p=dV^p$ in vacuum. This gives
$$\ell^{-1}W_s\big(e^{i\ell\theta}U\big)=e^{i\ell\theta}\Big[-\tfrac1\ell\sum_iH_i\partial_i^2+\tfrac1\ell\sum_iB_i\partial_i+\ell P_t+M+\tfrac1\ell Z_0\Big]U,\tag{5.6}$$
$$B_i=V^i-2H_i\mathcal D_i,\qquad M=-2ik^{\sharp c}\mathcal D_c,\qquad (Z_0h)_{ij}=\partial_iV^ph_{pj}+\partial_jV^ph_{ip}-2g^{ab}\Gamma^p_{ai}\Gamma^q_{bj}h_{pq}-2R_i{}^p{}_j{}^qh_{pq}$$
for $s=2$, and the same with one slot, $(Z_0v)_i=\partial_iV^pv_p$, for $s=1$. *Indices.* In $H_i,B_i,C_i,V^i,\Gamma^i_{ca},\Gamma^a_{ib},w_{ia}$ and in the sums $\sum_i$ the index $i=1,2$ stands for the meridional directions $e_3,e_4$, and $\partial_i=\partial_{z_i}$. In the formula for $Z_0$ all indices are slot indices and run from $0$ to $4$; there $V^3,V^4$ are the functions called $V^1,V^2$ elsewhere, and $\partial_i=0$ for the orbit indices $i\le2$. The sign of the curvature is that of Part 1: $(\mathrm{Riem}\,h)_{ij}=R_i{}^p{}_j{}^qh_{pq}$, and $R_{abab}>0$ on a round sphere. $M$ exchanges the slots with $\mathsf i=i$ and those with $\mathsf i=1$; $B_i$ and $Z_0$ preserve them. So on the amplitudes $f$ all coefficients are *real* matrix functions of $z$. The antilinear involution $\sigma$ of Part 1 acts on tensor amplitudes as $f\mapsto\bar f$. Explicitly, with $w_{ia}=\partial_iG_{ac}k^{\sharp c}$,
$$-k^{\sharp c}\Gamma^{i}_{ca}=\tfrac12H_iw_{ia},\quad -k^{\sharp c}\Gamma^a_{ci}=-\tfrac12G^{ab}w_{ib},\quad \Gamma^a_{ib}=\tfrac12G^{ac}\partial_iG_{cb},\quad V^i=-\partial_iH_i-H_i\partial_i\log\mu,\quad \mu:=\sqrt{-\det(g(e_a,e_b))}=\frac{4(1-u)\det(F_{ba})F_{33}F_{44}}{u^5(1-\nu)^3}\,HR^{-4}.\tag{5.7}$$
So $\mu$ is the volume density in the frame $e_0,\dots,e_4$, not in the coordinates; $\det(F_{ba})=0.31165\ldots$ is the determinant of the $3\times3$ matrix in the table.

*Check.* `check_interior_point.py` compares (5.6), including $M$, $B_i$ and $Z_0$, with a direct evaluation of $-\Box h-2\mathrm{Riem}\,h$ and $-\Box v$ from the raw metric (50 digits, finite differences) for random polynomial amplitudes at three points and $\ell=4096,8192,3$. The relative discrepancy is below $4\cdot10^{-26}$.

**The form with the constant pairing.** Let $\mathcal A_\ell=\ell^{-1}W_s$ on amplitudes and $\langle f,g\rangle=\int_D\bar f^Tg\,dz$. For $f,g\in H^1(D)$, $g$ vanishing on $\partial D$, integration by parts gives
$$\langle g,\mathcal A_\ell f\rangle=\int_D\Big[\tfrac1\ell H_i\partial_i\bar g^T\partial_if+\tfrac1\ell\bar g^TC_i\partial_if+\bar g^T(\ell P_t+M+\tfrac1\ell Z_0)f\Big]dz,\qquad C_i=B_i+\partial_iH_i=-H_i\partial_i\log\mu-2H_i\mathcal D_i .\tag{5.8}$$

## 5.4 Interior comparison with an oscillator

Parameters of the comparison (nothing is assumed about them):
$$w=(0.23284483,\,0.08356263),\quad\alpha=(0.78,\,0.90),\quad\gamma=0.17,\quad\eta=0.14,\quad\delta=0.03 .$$
Put $V=\sum_iw_i^2z_i^2$, $V_\alpha=\sum_i\alpha_iw_i^2z_i^2$, $S_0=I-e_0e_0^T$ ($e_0$ the first basis vector of $\mathbb R^{15}$), $\mathrm{sym}\,A=\frac12(A+A^T)$ for a matrix $A$ acting on the amplitudes, and
$$\Xi_\ell(z)=\ell(P_t-V_\alpha)I+\mathrm{sym}\,M+\tfrac1\ell\mathrm{sym}\,Z_0-\sum_i\frac{C_iC_i^T}{4\ell(H_i-\alpha_i)} .$$

> **(C2)** For all $t\in I$, $z\in\overline D$: $0.829<H_1<1.175$, $\;0.968<H_2<1.0045$, and $N(P_t-V_\alpha)>0.3700=:\mathsf p$.
> **(C3)** For all $t\in I$, $z\in\overline D$: $\Xi_N-\gamma S_0\ge\mathsf c_T:=-0.3285$ for tensors, and $\Xi_N\ge\mathsf c_V:=-0.0570$ for covectors. Both also hold with $Z_0$ replaced by $0$. [`run_interior.py`]

*Consequence.* Let $g\in H^1_0(D)$ be an amplitude, $\ell=jN$. By Young's inequality $\frac1\ell|\bar g^TC_i\partial_ig|\le\frac1\ell(H_i-\alpha_i)|\partial_ig|^2+\frac{|C_i^Tg|^2}{4\ell(H_i-\alpha_i)}$, so
$$\mathrm{Re}\langle g,\mathcal A_\ell g\rangle\ge\sum_i\alpha_i\int\Big(\tfrac1\ell|\partial_ig|^2+\ell w_i^2z_i^2|g|^2\Big)dz+\int\bar g^T\Xi_\ell\,g\,dz .$$
Extend $g$ by zero to $\mathbb R^2$. The oscillator $\sum_i(\alpha_i-\delta)(-\ell^{-1}\partial_i^2+\ell w_i^2z_i^2)$ has ground energy $\mathsf o=\sum_i(\alpha_i-\delta)w_i$, ground state $\varphi_\ell$ with $\varphi_\ell^2=\ell\sqrt{w_1w_2}\,\pi^{-1}e^{-\ell\sum w_iz_i^2}$, and first gap $2\min_i(\alpha_i-\delta)w_i>\eta$. The remaining part $\delta\sum_i(\dots)$ is at least $\delta\ell\int V|g|^2$.

* *First tensor harmonic* ($\ell=N$). With $r=\varphi_Ne_0$ and $g=\beta r+g_\perp$, $g_\perp\perp r$ in $L^2(\mathbb R^2)$, the form of the oscillator plus $\gamma S_0$ is at least $\mathsf o\|g\|^2+\eta\|g_\perp\|^2$ (a component of $g_\perp$ along $e_0$ is excited, the others cost $\gamma\geq\eta$). Hence with $r_c=\kappa_cr$, $0\le\kappa_c\le1$, $\|r-r_c\|\le\epsilon$, using $|(r_c,g)|^2\ge|(r,g)|^2-2\epsilon\|g\|^2$,
$$\mathrm{Re}\langle g,\mathcal A_Ng\rangle+\eta|\langle r_c,g\rangle|^2\ \ge\ \int(\mathsf m_1+\delta NV)|g|^2dz,\qquad \mathsf m_1=\mathsf c_T+\mathsf o+\eta-2\eta\epsilon .$$
* *Higher tensor harmonics* ($\ell=jN$, $j\ge2$). $\Xi_\ell\ge\Xi'_N+(j-1)N(P_t-V_\alpha)$, where $\Xi'_N$ is $\Xi_N$ with $Z_0$ replaced by $Z_0/j$, a convex combination of the two cases of (C3) (and $C_iC_i^T/\ell\le C_iC_i^T/N$). So $\Xi_\ell\ge\mathsf c_T+\mathsf p$ and the form is at least $\int(\mathsf m_2+\delta\ell V)|g|^2$ with $\mathsf m_2=\mathsf c_T+\mathsf p+\mathsf o$.
* *Covectors* ($\ell=jN$, $j\ge1$): likewise with $\mathsf m_3=\mathsf c_V+\mathsf o$.

The cutoff: $\kappa_c$ is a fixed smooth function of the form $\kappa(|z_1|/l_1)\kappa(|z_2|/l_2)$, $\kappa=1$ on $[0,0.48]$, $\kappa=0$ on $[\frac12,\infty)$. So
$$\epsilon^2=\|(1-\kappa_c)\varphi_N\|^2\le\sum_i\mathrm{erfc}\big(0.48\,l_i\sqrt{Nw_i}\big),\qquad\textbf{(C4)}\quad\epsilon<0.0181 .$$
The numbers are $\mathsf o=0.24733\ldots$, $\mathsf m_1>0.0537$, $\mathsf m_2>0.288$, $\mathsf m_3>0.190$. Put $\mathsf m=0.0537<\min\mathsf m_i$.

## 5.5 Joining the two forms

*Normalization of the volume.* On $D$, integration over $\phi,\psi$ turns $d\mu_g$ into $(2\pi)^2\det(F_{ba})^{-1}\mu\,dz$, because $\mu$ is the density in the frame $e_a$ and $e_3,e_4$ are $\partial_{z_1},\partial_{z_2}$. From here on the constant $(2\pi)^2\det(F_{ba})^{-1}$ is divided out of $d\mu_g$, the same one on $D$ and on the complement $D^c$. So $d\mu_g=\mu\,dz$ on $D$. Let $\mathsf J_s$ be the real symmetric positive matrix with $|v|_+^2\,d\mu_g=\bar f^T\mathsf J_sf\,dz$ on $D$. With $\mathsf Q=g^{-1}+2n\otimes n$ in the frame of §5.3 one has $\mathsf J_1=\mu\mathsf Q$ and $\mathsf J_2=\mu\,\mathsf L^T\mathcal G(\mathsf Q)\mathsf L$, where $\mathcal G(\mathsf Q)$ is the Gram matrix of $\mathsf Q\otimes\mathsf Q$ on the 15 slots. (The phases $\mathsf i$ drop out, since $\mathsf Q$ does not mix orbit and meridional indices.)

> **(C5)** For $t\in I$ and $\frac12\le s_D\le1$: $0.7020<\mathsf J_1<1.460$, $\;0.0456<\mathsf J_2<8.900$ (eigenvalues), $\;\|C_1\|<2.330$, $\|C_2\|<4.830$ (operator norms, both ranks), $\;K_0<0.4220$, and $\;4\mathsf r+\frac1N(12K_0^2+2|\mathrm{Riem}|_+)<0.9750=:\mathsf e$. [`run_overlap.py`, `run_interior.py`]

Let $\psi=0$ for $s_D\le\frac12$, $\psi=(2s_D-1)^2$ for $\frac12\le s_D\le1$, $\psi=1$ for $s_D\ge1$ and outside $D$, and $\chi=1-\psi$. With $\beta=1.1$ let
$$\mathsf M=\chi^2I+\beta\psi^2\mathsf J_s\quad\text{on }D .$$
For $u=e^{i\ell\theta}U\in\mathcal X^2$ of character $\ell=jN$, with amplitude $f$ on $D$ and $v=E_t^{-1}u$, define
$$\mathsf B(u)=\mathrm{Re}\int_D\overline{(\chi^2f)}^T\mathcal A_\ell f\,dz+\beta\,\mathrm{Re}\int(\psi^2v,\ell^{-1}W_sv)_+\,d\mu_g=\mathrm{Re}\langle\mathsf Mf,\mathcal A_\ell f\rangle+\beta\,\mathrm{Re}\int_{D^c}(v,\ell^{-1}W_sv)_+d\mu_g .$$

**Proposition 5.3.** Let $t\in I$, $\mathsf c_M=0.05$. For $s=2$, $\ell=N$:
$$\mathsf B(u)+\eta|\langle r_c,f\rangle|^2\ \ge\ \mathsf c_M\|\mathsf Mf\|^2_{L^2(D)}+\frac\beta2\int_{D^c}\ell P_t|v|_+^2d\mu_g .\tag{5.9}$$
For $s=2$, $\ell=jN$, $j\ge2$, and for $s=1$, $\ell=jN$, $j\ge1$, the same holds without the term $\eta|\langle r_c,f\rangle|^2$.

*Proof.* Both sides of (5.9) are defined on $\mathcal X^2$. The left side is continuous there, since $|\mathsf B(u)|\le C\|\langle r\rangle^{-1}u\|_{L^2}\|\langle r\rangle\mathcal W_su\|_{L^2}$ (the norms $|v|_+$ and $|u|$ and the measures $d\mu_g$, $d\mu$ are uniformly equivalent, see the proof of Lemma 5.2). The right side is a continuous term plus an integral with nonnegative integrand. So by Fatou's lemma it is enough to take $u$ smooth with compact support. On $D^c$ the function $\psi$ is $1$; use (A3) and (C1) there. On $D$ the gradient of $s_D$ points almost everywhere along one direction $i$ (the active one), $|\partial_i\psi|=|\partial_i\chi|=p/l_i$ with $p=4(2s_D-1)$, and $V\ge w_i^2l_i^2s_D^2$. In the constant pairing (5.8) gives
$$\mathrm{Re}\langle\chi^2f,\mathcal A_\ell f\rangle=\mathrm{Re}\langle\chi f,\mathcal A_\ell\chi f\rangle-\frac1\ell\int\big[H_i(\partial_i\chi)^2|f|^2+\chi\,\partial_i\chi\,\mathrm{Re}\,\bar f^TC_if\big]dz ,$$
and $\langle r_c,f\rangle=\langle r_c,\chi f\rangle$. Apply §5.4 to $g=\chi f$, and (A3) with $|d\psi|^2=H_ip^2/l_i^2$ to the second part. So on $D$ the integrand of the left side of (5.9) is at least $\mathsf I_i|f|^2+\beta\,\mathsf O_i\,\bar f^T\mathsf J_sf$ with
$$\mathsf I_i=\chi^2(\mathsf m+\delta\mathsf v_i)-\kappa_i-\frac{\|C_i\|p\chi}{\ell l_i},\qquad \mathsf O_i=\psi^2(\mathsf p+\alpha_i\mathsf v_i-\mathsf e)-\kappa_i-\frac{4K_0\sqrt{H_i}\,p\psi}{\ell l_i},\qquad \mathsf v_i=\ell w_i^2l_i^2s_D^2,\quad \kappa_i=\frac{H_ip^2}{\ell l_i^2} .$$
($\ell P_t\ge\mathsf p+\alpha_i\mathsf v_i$ by (C2).) For $s_D\le\frac12$ this is $\ge\mathsf m|f|^2\ge\mathsf c_M|\mathsf Mf|^2$. For $s_D\ge\frac12$ decompose $f$ into eigenvectors of $\mathsf J_s$; if $a$ is an eigenvalue of $\beta\mathsf J_s$ we need
$$\mathsf T_i(a)=\mathsf I_i+a\,\mathsf O_i-\mathsf c_M(\chi^2+a\psi^2)^2\ \ge0 .$$
$\mathsf T_i$ is concave in $a$. It increases when $\ell$, $\mathsf m$ or $\mathsf p$ increases, and when $H_i$, $\|C_i\|$, $K_0$ or $\mathsf e$ decreases. So all cases follow from

> **(C6)** $\mathsf T_i(a)>0$ for $i=1,2$, $a\in\{1.1\cdot0.0456,\;1.1\cdot8.9\}$, $\ell=N$, all $s_D\in[\frac12,1]$, with the bounds of (C2), (C5) inserted. (The minimum is $>0.0051$.) $\square$

## 5.6 Items 1 and 2 of $(\mathrm H_N)$

Take
$$r_N=\text{the tensor of character }e^{iN\theta}\text{ with amplitude }r_c=\kappa_c\varphi_Ne_0,\qquad \ell_N(u)=\langle r_c,f\rangle=\int_D\overline{r_c}^Tf\,dz .\tag{5.10}$$
They are independent of $t$, $r_N$ is smooth with support in $\{s_D\le\frac12\}$, $\ell_N$ is continuous on $\mathcal X^1$, and since $r_c$ is real, $\sigma r_N=r_N$ and $\ell_N(\sigma u)=\overline{\ell_N(u)}$. $I\subset(0,t_*)$.

*Item 1.* If $\mathcal W_su=0$, $u\in\mathcal X^1$ of character $\ell=jN$ with $j\ge1$ ($s=1$) or $j\ge2$ ($s=2$), then $u\in\mathcal X^2$ by Theorem 1.7, $\mathsf B(u)=0$, and (5.9) gives $\mathsf Mf=0$ on $D$ and $v=0$ at the free points of $D^c$. $\mathsf M$ is positive definite, so $u=0$. *Item 2.* If $(\mathcal W_2+\eta N\,r_N\ell_N)u=0$ with character $N$, then $\mathcal W_2u\in\mathcal Y^m$ for all $m$, $u\in\mathcal X^2$, and $\mathcal A_Nf=-\eta\,r_c\langle r_c,f\rangle$ on $D$, $W_2v=0$ on $D^c$. As $\mathsf Mr_c=r_c$, $\mathsf B(u)=-\eta|\langle r_c,f\rangle|^2$, and (5.9) gives $u=0$. $\square$

By Theorems 1.6 and 1.7, $G_N=(N^{-1}\mathcal W_2+\eta r_N\ell_N)^{-1}$ exists on the character $e^{iN\theta}$. If $E\in L^2$ is supported in $\overline D$ and $u=G_NE$ has amplitude $f$, then (5.9) gives $\mathsf c_M\|\mathsf Mf\|^2\le\mathrm{Re}\langle\mathsf Mf,E\rangle$, so
$$|\ell_N(G_NE)|=|\langle\mathsf Mr_c,f\rangle|=|\langle r_c,\mathsf Mf\rangle|\le\|\mathsf Mf\|\le\|E\|_{L^2(D)}/\mathsf c_M .\tag{5.11}$$

## 5.7 Item 3: signs at the end points

At each end point let $p(y)$, $y_i=\sqrt{Nw_i}\,z_i$, be the polynomial of degree 3 with values in $\mathbb R^{15}$ (the space of the amplitudes $f$) and $\lambda$ the number given in `ring_packets_4096.txt`. In this file a line `side s m` opens the data for $t_2$ ($s=-1$) or for $t_1$ ($s=1$) and gives $\lambda=m\,2^{-40}$. Each following line `i j c_0 ... c_14` gives the coefficient $2^{-44}(c_0,\dots,c_{14})$ of $y_1^iy_2^j$ in $p$. The numbers $\lambda$ are
$$\lambda=-9820563710\cdot2^{-40}=-0.0089317\ldots\ (t=t_2,\ \sigma=0.54),\qquad\lambda=0.0118604\ldots\ (t=t_1,\ \sigma=0.57).$$
Let $\chi_D=S(|z_1|/l_1)S(|z_2|/l_2)$ with $S=1$ on $[0,0.85]$, $S=0$ on $[1,\infty)$ and the quintic $C^2$ smoothstep in between. The trial is $u=\chi_D\varphi_Np$, extended by zero; $u\in\mathcal X^2$. Put
$$E=\mathcal A_Nu-\lambda r_c .$$

> **(C7)** $\|E\|_{L^2(D)}<0.00125$ and $\ell_N(u)>0.98$ at both end points. [`residual.py`]
> **(C8)** $|\lambda|>\eta\cdot0.00125/\mathsf c_M=0.0035$ at both end points.

From $(\mathcal A_N+\eta r_N\ell_N)u=(\lambda+\eta\ell_N(u))r_N+E$ we get $u=(\lambda+\eta\ell_N(u))G_Nr_N+G_NE$. Apply $\ell_N$. With $d_N=1-\eta\ell_N(G_Nr_N)$,
$$(\lambda+\eta\,\ell_N(u))\,d_N=\lambda+\eta\,\ell_N(G_NE).\tag{5.12}$$
The first factor is $>-0.009+0.137>0$. By (5.11) the right side has the sign of $\lambda$. So $d_N(t_2)<0<d_N(t_1)$. This is item 3, and Theorem 5.1 is proved. $\square$

*How (C7) is obtained.* With $\mathbf d_i=\partial_{y_i}-y_i$ one has $\partial_{z_i}(\varphi_Np)=\sqrt{Nw_i}\,\varphi_N\mathbf d_ip$, so $\mathcal A_N(\varphi_Np)-\lambda\varphi_Ne_0=\varphi_N\mathbf e$ with
$$\mathbf e=-\sum_iw_iH_i\mathbf d_i^2p+\sum_i\sqrt{w_i/N}\,B_i\mathbf d_ip+NP_tp+Mp+\tfrac1NZ_0p-\lambda e_0 .$$
$\int\varphi_N^2|\mathbf e|^2$ is bounded by the sum over boxes of $\sup|\mathbf e|^2$ times the Gaussian mass (error functions). The commutator $[\mathcal A_N,\chi_D]\varphi_Np$ is bounded in the same way on the boxes meeting $|z_i|>0.85\,l_i$, with $|S'|\le\frac{1.875}{0.15}$, $|S''|\le\frac{5.7736}{0.15^2}$. Finally $\|\lambda(\chi_D-\kappa_c)\varphi_N\|\le|\lambda|\epsilon$. The certified values are $\|E\|<0.001134$ ($\sigma=0.54$) and $<0.001170$ ($\sigma=0.57$) on a $48^2$ grid. `check_residual_point.py` compares $\mathbf e$ at two points with the operator $W_2$ applied to the actual trial tensor field by finite differences of the raw metric; the components agree to $4\cdot10^{-30}$. The same script checks $\mu$, $\mathsf J_2$ and $\mathsf J_2^{-1}$.

## 5.8 How the inequalities are proved

*The contact (`contact.py`).* At free points $P_t$ is a positive multiple of the polynomial $\mathsf P(x,j,t)$ of §5.2. Put $\underline t=0.9458505407970484632$. Ball arithmetic proves:

(i) The system $\mathsf P=\partial_x\mathsf P=\partial_j\mathsf P=0$ has exactly one zero $(x',j',t')$ in a box $\mathcal B_0\times\mathcal T$, where $\mathcal B_0$ is a rectangle in the $(x,j)$-plane with radii $10^{-4}$ and $\mathcal T$ is an interval of radius $10^{-5}$ (Krawczyk test). Moreover $t'=0.945850540797048463206139247$, $x'=-0.266270940680475234471623757$ and $j'=0.634977326662404954176291670$, each with an error of at most $10^{-26}$, and the box is centred at $(x',j',t')$ up to $10^{-26}$.
(ii) $\mathsf P>0$ on $(D\setminus\mathcal B_0)\times[\underline t,t']$ (178 boxes).
(iii) $\partial_t\mathsf P<0$ on $D\times T_0$ with $T_0=[t'-\frac{0.57}{4096},t']$; and $\partial_x^2\mathsf P>0$, $\det\mathrm{Hess}_{(x,j)}\mathsf P>0$ on $\mathcal B_0\times\mathcal T$.
(iv) $P_t>0$ at all free points outside $D$, for $t\in T_0$. This is contained in (C1). There is no circle: the program certifies (C1) for all $t$ in the explicit interval $\big[0.945850540797048463205-\frac{0.57}{4096},\ 0.9458505407970484632075\big]$, which contains $T_0$ by (i).

By (iii), $\mathsf P(\cdot,t')$ is strictly convex on $\mathcal B_0$, so its critical point $(x',j')$ is its only minimum point there, with value $0$. Together with (ii) and (iv): $P_{t'}\ge0$ at all free points, with equality only at $(x',j')$; and there the Hessian of $P_{t'}$ is positive definite and $\partial_tP_t|_{t'}<0$, because $P$ is a positive multiple of $\mathsf P$ and $\mathsf P$, $\partial_x\mathsf P$, $\partial_j\mathsf P$ vanish. For $t\in T_0$, $t<t'$, (iii) gives $\mathsf P(\cdot,t)>\mathsf P(\cdot,t')\ge0$ on $D$; with (iv), $P_t>0$ at all free points. *So (S5)(a) holds with $t_*:=t'$, $z_*:=(x',j')$, and this is proved here from the metric alone.* This is the definition of $t_*$ in this document.

*A second proof of (S5)(a), with functions of one variable (`contact_separated.py`, less than 1 s).* Let $G(z)=(1-z^2)(1+uz)(1+utz)$, and let $\alpha,\beta,\gamma$ be the polynomials of Durkee's separation of the geodesic equation (§6.1):
$$\alpha(z)=\nu(1-z^2)\big[-(1+\lambda^2)-\nu(1-\nu)+\lambda(2-3\nu)z-(1-\lambda^2)z^2\big],\qquad\gamma(z)=\lambda\sqrt\nu\,(1-z^2)\big[\lambda-(1-\nu^2)z-\lambda\nu z^2\big],$$
$$\beta(z)=1+\lambda^2+\lambda\big(1+(1-\nu)^2\big)z-\nu\big(2\lambda^2+\nu(1-\nu)\big)z^2-\lambda\nu^2(3-2\nu)z^3-\nu^2\big(1-\lambda^2+\nu(1-\nu)\big)z^4 .$$
Put $U_0=\beta-4\gamma-4\alpha$ and $V_0=-\alpha-4\gamma+4\beta$. By exact algebra, with $u$ and $\sqrt t$ independent,
$$\mathsf P=2\big[U_0(x)\,|G(y)|+V_0(y)\,G(x)\big],\qquad V_0(-1/u)=-\frac{(1-u^2)(1-u^2t^2)}{u^2}\big[2u(1+t)-\sqrt t\,(1+u^2)\big]^2.\tag{5.13}$$
On the curve of the seeds the last bracket is $0$, so $V_0(y)=(1+uy)V_1(y)$ with a cubic polynomial $V_1$. Hence for $|x|<1$, $0<j\le1$
$$P_t=\frac{u^2R^2}{2H}\big[\mathsf f_t(x)+\mathsf g_t(j)\big],\qquad\mathsf f_t(x)=\frac{U_0(x)}{G(x)},\qquad\mathsf g_t(j)=\frac{V_1(y)}{cj(2+cj)(1+uty)} .\tag{5.14}$$
Here $H=H(x,y)>0$ by (S1). So $P_t$ is a positive function times the sum of a function of $x$ and a function of $j$. Put $\hat t=0.945850540797048463206139246798$ and let $\hat x,\hat\jmath$ be the decimals printed for $x',j'$ in (i). Ball arithmetic proves for all $t$ in $\hat T=[\hat t-\frac{0.57}{4096}-10^{-29},\ \hat t+10^{-29}]$:

(a) $\mathsf f_t(x)>\mathsf f_t(\hat x)$ if $|x-\hat x|\ge0.02$, and $\mathsf g_t(j)>\mathsf g_t(\hat\jmath)$ if $|j-\hat\jmath|\ge0.03$;
(b) $\mathsf f_t''>0$ if $|x-\hat x|\le0.02$, and $\mathsf g_t''>0$ if $|j-\hat\jmath|\le0.03$;
(c) $\partial_t\mathsf f_t(x)+\partial_t\mathsf g_t(j)<0$ for all $x,j$ as in (b);
(d) $m(t):=\min\mathsf f_t+\min\mathsf g_t$ is positive at $t=\hat t-10^{-29}$ and negative at $t=\hat t+10^{-29}$.

By (a) and (b) each of the two functions has exactly one minimum point; it lies in the interval of (b), and the second derivative there is positive. By (c) $m$ is strictly decreasing on $\hat T$. So $m$ has exactly one zero $t_*$ there, $|t_*-\hat t|<10^{-29}$, and $P_t>0$ at all free points for $t\in\hat T$, $t<t_*$. The function $P_{t_*}$ vanishes exactly where $x$ and $j$ are the two minimum points; there its Hessian is a positive multiple of $\mathrm{diag}(\mathsf f_{t_*}'',\mathsf g_{t_*}'')$, and $\partial_tP_t|_{t_*}<0$. This is (S5)(a) again. The number $t_*$ found here is the number $t'$ of (i). Indeed, each proof shows $P_t>0$ at all free points for all smaller parameters of its interval, and a zero of $P_t$ at the number itself; the two numbers differ by less than $2\cdot10^{-26}$, so neither can be smaller than the other. The program derives (5.13) from the metric functions of [PS] and uses no other file. The prior package also uses the separation (item A1 there), but proves (S5) in another way, by elimination and exact polynomial certificates. The short proof given here was proposed by reviewer F (`../reviews/review_full_F_final.md`, K5); reviewer C had used the separation before for all of (S5) except the contact itself (`../reviews/review_changes_C_round2.md`, Section 2). *So for $N\ge N_0$ the only inequality that is proved by interval arithmetic is a statement about functions of one variable.*

*Comparison with the prior package.* Let $t_{\mathrm A}$ be the first parameter in $(0,1)$ for which $P_t$ has a zero at a free point. Result A of the prior package gives $\underline t<t_{\mathrm A}<\underline t+10^{-19}$. Then $t_{\mathrm A}=t'$: $P_{t'}$ has a zero, so $t_{\mathrm A}\le t'$; and $t_{\mathrm A}<t'$ is impossible, because then $t_{\mathrm A}\in T_0$ and $P_{t_{\mathrm A}}>0$ at all free points.

*Parameter.* The coefficients of all polynomials in $(x,j)$ are functions of $t$. On a parameter interval $t=t_m+\rho S$, $|S|\le1$, they are enclosed as $c_0+c_1S$, with $c_0,c_1$ from the exact Taylor coefficients at $t_m$ and the second derivative on the whole interval added to $c_0$ (`arbring.py`).

*Exterior (C1).* On a box the ranges of the polynomials and of their derivatives up to order two are enclosed by the coefficients of the polynomial re-expanded at the centre of the box (constant term, half-range for even monomials, absolute values for the others). All further operations are Arb ball operations. A box is accepted only if every comparison is certainly true; an indeterminate result (for example a division by an interval containing $0$) leads to subdivision.

*Interior (C2), (C3), (C5), (C7).* $D$ is divided into $n^2$ equal boxes $z=z_b+(h_1X,h_2Y)$. Functions of $(X,Y,S)$ are Taylor models: a polynomial with ball coefficients (total degree $\le3$, degree $\le1$ in $S$) and a bound for the sum of the absolute values of all other power series coefficients. Sums, products and the Neumann series for reciprocals are exact operations in the Banach algebra of absolutely convergent power series on the unit polydisc (`tm.py`). The argument is applied for each fixed value of $S\in[-1,1]$: the coefficient balls contain the terms of second order in $S$, which depend on $S$ but not on $X,Y$. Exact polynomials enter through their re-expanded coefficients, so no derivative of a remainder is ever taken: $\partial_iG_{ab}$, $\partial_i\partial_kG_{ab}$ etc. come from the derivatives of numerators and denominators.

*Eigenvalues.* $\lambda_{\min}$ is concave and $\lambda_{\max}$ convex on symmetric matrices. So for a matrix function $A_0+XA_1+YA_2+\mathsf{Rem}$ on the box, $\lambda_{\min}\ge\min_{\pm,\pm}\lambda_{\min}(A_0\pm A_1\pm A_2)-\sup\|\mathsf{Rem}\|$. The nonaffine part of the scalar $N(P_t-V_\alpha)$ is bounded below separately (its quadratic part is nonnegative when it is positive definite). A lower bound $c$ for the smallest eigenvalue of a point matrix is proposed in floating point and *proved* by the positivity of all pivots of the ball-arithmetic $LDL^T$ decomposition of the matrix minus $c$; the radii of the entries are charged with their Frobenius norm. The norm $\|C_i\|$ is bounded by the smaller of two numbers: the Frobenius norm, and the square root of the largest absolute row sum of $C_i^TC_i$. For $\mathsf J_s$ the smallest eigenvalue is obtained from the largest one of $\mathsf J_s^{-1}$. $K_0^2$ and $\mathsf e$ in (C5) come from the program of §5.2, multiplied by $(R_0/d_0)^2$. Maxima and minima over boxes are formed with ball operations and stop the program if an enclosure is not finite.

*(C6)* is evaluated in ball arithmetic on 256 subintervals.

*Exact input.* The first stage of `certify_4096.py` rebuilds all exact polynomials from the metric of [PS] (0.1 s) and compares them with the cached files.

*Tests by the reviewer.* The reviewer of this part sampled every quantity in the table below with an own implementation that starts from the metric in [PS] (about 700 000 points for (C1), and every accepted box). No bound was violated. The review found an error in the helper that encloses $z^2$ when $z$ contains $0$; it was corrected, and all numbers below are from the corrected code (`../reviews/review_part5_round1.md`). These tests are not part of the proof.

*A second program.* The inequalities (C1)–(C8) were proved once more by a program that another agent wrote from the text of this part and §0.1, the metric in [PS], a list of the constants (`second_code/DATA.md`) and the two data files with $\mathsf L$ and the trial polynomials, without opening the programs in `arb/` (`second_code/`: about 2500 lines for the proofs and 1100 lines of tests; report `../reviews/second_code_E.md`). It works differently. On $D$ all functions are evaluated directly from the metric functions, in truncated Taylor arithmetic with ball coefficients and Lagrange remainders on each box. For (C1) the apparent pole at the zeros of $H(y,x)$ and the trivial factors are first removed by exact polynomial division; then the quantities are enclosed on boxes that cover the closed rectangle. A matrix inequality is proved by positive pivots of $LDL^T$ for the ball matrix of the whole box, after a change of basis that is proposed in floating point. (C6) is proved with Sturm sequences in exact rational arithmetic, and (C7) with exact Gaussian moments of the affine part of $\mathbf e$ on each box. (C1) is proved in two forms: as printed, and with $|\mathrm{Riem}|_+$ itself in place of the bound (5.5). All eight statements are confirmed; the bounds are in the table. The two programs have the libraries FLINT/Arb and python-flint in common, and the second one takes the enclosure of $t_*$ as given.

**Results** (`arb/out/certify_4096.txt`; less than 1 min on 16 processes; all printed bounds are rounded outward):

| Quantity | certified | constant used above | second program | prior certificate (custom arithmetic, $N\ge4096$) |
|---|---|---|---|---|
| exterior loss relative to $\ell P$, $s_D\ge1$ | $<0.49989$ | $1/2$ | $<0.49563$; sharper run $<0.37001$ | $<0.966$ |
| $\lambda_{\min}$, tensors (C3) | $>-0.32799$ | $-0.3285$ | $>-0.3268$ | – |
| mass of the lifted first tensor harmonic before reserve and crop, $\mathsf c_T+\sum\alpha_iw_i+\eta$ | $>0.0688$ | $0.0683$ | $>0.0700$ | $>0.04726$ |
| $\lambda_{\min}$, covectors (C3); with $\sum\alpha_iw_i$ | $>-0.05645$; $>0.2003$ | $-0.0570$ | $>-0.0557$; $>0.2011$ | –; $>0.19637$ |
| $N(P_t-V_\alpha)$ | $>0.37062$ | $0.3700$ | $>0.37133$ | $>0.36118$ |
| eigenvalues of $\mathsf J_1$; $\mathsf J_2$ | $(0.70308,1.45833)$; $(0.045703,8.8685)$ | $(0.702,1.46)$; $(0.0456,8.9)$ | $(0.7030,1.4585)$; $(0.04569,8.870)$ | $(0.37234,1.879)$; $(0.04027,16.355)$ |
| $\lVert C_1\rVert$, $\lVert C_2\rVert$ (tensors) | $<2.3124$, $<4.8144$ | $2.33$, $4.83$ | $<1.900$, $<3.640$ | $<2.61$, $<5.06$ |
| $K_0$; loss $\mathsf e$ on the overlap | $<0.41490$; $<0.96754$ | $0.422$; $0.975$ | $<0.41199$; $<0.94493$ | $<0.431$; $<0.976$ |
| joined constant $\mathsf c_M$ | – | $0.05$ | – | $0.025$ |
| $\lVert E\rVert$ at $\sigma=0.54$; $0.57$ | $<0.001134$; $<0.001170$ | $0.00125$ | $<0.000744$; $<0.000782$ | $<0.001214$; $<0.001257$ |
| $\eta\lVert E\rVert/\mathsf c_M$ against $\lvert\lambda\rvert=0.00893$; $0.01186$ | $<0.0033$ | $0.0035$ | $<0.0022$ | $<0.0068$; $<0.0071$ |

All margins of the prior certificates are confirmed, and the two that were narrow (the exterior loss and the sign test) are now comfortable. The certificates (C2)–(C8) are stated for $N=4096$ only. (C1) holds for all $\ell\ge4096$ and all $t\in[t_*-0.57/4096,t_*]$.

---

<!-- source: part6_durkee.md -->

# Part 6. The null orbit and Durkee's analysis of zero-energy geodesics

The checker of the prior package asked for an explicit comparison with M. Durkee, *Geodesics and symmetries of doubly-spinning black
rings*, arXiv:0812.0235, §3.3 ("Analysis of Paths of Ergoregion Geodesics", in particular §3.3.2 "Doubly spinning"). The
text below was written with the arXiv source of that paper open; the functions were typed in from it and every formula and
number is reproduced by `verify/check_durkee_orbit.py` (10 s).

**Summary.** For $\Phi=0$ Durkee states that there are no closed zero-energy null orbits; the derivation is indicated, not printed. For
general momenta the paper reports that "numerical investigations suggest that no new behaviour occurs", and its introduction says without
restriction that the null geodesics of zero energy "correspond to lightlike particles coming out of the white hole horizon in the past, and
falling into the black hole horizon in finite parameter time in the future". Our orbit has both momenta different from zero,
$\Phi/\Psi=-\tfrac12$. It does not contradict the statement about $\Phi=0$, but it is a counterexample to the other two.

The paper itself contains one closed zero-energy null orbit: for $\Psi=0$ and the critical value $\lambda=1-\nu$ there is a stable circular orbit
on the axis $y=-1$ at $x=0$ (paragraph "Critical Case" of its section on geodesics on the $\psi$ axis). On our curve of seeds
$\lambda$ and $\nu$ increase with $t$, and $\lambda+\nu\to11-6\sqrt3=0.6077\ldots$ for $t\to1$. So $\lambda+\nu<0.61$, and that case does not occur here.

## 6.1 Dictionary

Durkee uses the same balanced two-parameter family with $\nu=u^2t$, $\lambda=u(1+t)$, the mostly-plus signature and $R^2=2k_{PS}^2$, and
exchanges the two angles of Pomeransky and Sen'kov. To avoid confusion, in this Part $\varphi$ denotes the ring angle that is called $\phi$ in Parts 0–5. Durkee's $\psi$ is the angle along the ring (axis $y=-1$, our $\varphi$) and
Durkee's $\phi$ is the angle of the $S^2$ (axes $x=\pm1$, our $\psi$). In this Part, $\Phi,\Psi$ are Durkee's conserved momenta for
$E=0$. For our covector $k=2\,d\varphi-d\psi$ (our angles),

$$E=0,\qquad \Psi=2,\qquad \Phi=-1. \tag{6.1}$$

Durkee's separated equations for $\mu=E=0$ are

$$\frac{R^4H(x,y)^2}{(x-y)^4(1-\nu)^2}\,\dot x^2+U(x)=0,\qquad \frac{R^4H(x,y)^2}{(x-y)^4(1-\nu)^2}\,\dot y^2+V(y)=0,$$
$$U(x)=\beta(x)\Phi^2+2\gamma(x)\Phi\Psi-\alpha(x)\Psi^2-cG(x),\qquad V(y)=-\alpha(y)\Phi^2+2\gamma(y)\Phi\Psi+\beta(y)\Psi^2-cG(y),$$

with the polynomials $\alpha,\beta,\gamma$ of §2.1 there and a separation constant $c$. Write $U=U_0-cG$, $V=V_0-cG$. Since $G(x)>0$ for $|x|<1$ and
$G(y)<0$ for $y_h<y<-1$, the identities $A(x,y)=G(x)\alpha(y)+G(y)\beta(x)$, $L(x,y)=G(x)\gamma(y)-G(y)\gamma(x)$ and
$A(x,y)A(y,x)+L(x,y)^2=G(x)G(y)H(x,y)H(y,x)(1-\nu)^2$ (all three checked as polynomial identities) give, for every $c$,

$$P=g^{-1}(k,k)=\frac{(x-y)^2}{R^2H(x,y)}\Big[\frac{U(x)}{G(x)}+\frac{V(y)}{|G(y)|}\Big]
 =\frac{(x-y)^2}{R^2H(x,y)}\Big[\frac{U_0(x)}{G(x)}+\frac{V_0(y)}{|G(y)|}\Big]. \tag{6.2}$$

So the function $P$ of Parts 0–5 is, up to a positive factor, the sum of Durkee's two effective potentials.

## 6.2 The case $\Phi=0$

For $\Phi=0$ one has $V_0/|G|=\Psi^2V_{\rm eff}$ with $V_{\rm eff}(y)=-\beta(y)/G(y)$. Durkee writes that "it can be shown (by differentiating and
using the bounds on allowed values of $\lambda$, $\nu$ in various ways)" that $V_{\rm eff}'(y)>0$ outside the horizon for all $\lambda,\nu$, "and hence there are no
fixed points of the potential. Therefore there can be no closed orbits." We agree with this statement: a test on a $19\times19$ grid of parameters with 199 values of $y$ each shows no exception. This is a numerical
control only, and nothing in our proof depends on it, because (6.1) has $\Phi\ne0$.

## 6.3 General momenta

The paper says about general $\Phi$: "The $y$ motion here is more complicated still, however numerical investigations suggest that no new
behaviour occurs; that is all geodesics come out of the white hole and fall back into the black hole in finite proper time.  We do not present a
detailed analysis of this case here." The following facts show that new behaviour does occur.

**(a) Co-rotating momenta see no pit at the horizon.** On the balanced family, with $y_h=-1/u$,

$$V(y_h)=-\frac{(1-u^2)(1-u^2t^2)}{u^2}\Big[\sqrt t\,(1+u^2)\,\Phi+u(1+t)\,\Psi\Big]^2 . \tag{6.3}$$

For $\Phi=0$ this is Durkee's observation that $V(y_h)<0$, "and there is nothing (locally) to block a geodesic from crossing it".
But the square vanishes, exactly, when $\Psi\Omega_{\rm ring}+\Phi\Omega_{\rm polar}=0$, i.e. when the momentum satisfies $p(K)=0$ for the horizon generator $K$
(recall $\Omega_{\rm polar}/\Omega_{\rm ring}=\sqrt t(1+u^2)/(u(1+t))$). For these momenta $V_0/|G|$ is finite at $y_h$, and the fall into the hole
is no longer forced. On our curve of seeds $\Omega_{\rm polar}=2\Omega_{\rm ring}$, so (6.1) is of this kind.

**(b) The potential has a strict minimum outside the horizon.** At $t=t_*$, i.e.

$$\lambda_*=0.52115594267704\ldots,\quad \nu_*=0.06784829622854\ldots,\quad x_*=-0.26627094068047\ldots,\quad y_*=-2.73585043006064\ldots,$$

($y_h=-3.7337\ldots$), the momenta (6.1) and the *single* separation constant $c_*=1.27578260884847\ldots$ give

$$U(x_*)=U'(x_*)=0,\ U''(x_*)=1.8637,\qquad V(y_*)=V'(y_*)=0,\ V''(y_*)=0.24003 . \tag{6.4}$$

Both equations of motion have a stable equilibrium at the same value of $c$. The curve $x=x_*$, $y=y_*$ is a null geodesic with $E=0$; its projection
along $T$ is the closed curve $(\varphi,\psi)=(s,2s)$. The existence of the solution of (6.4) is not a floating-point statement: by (6.2) it is
equivalent to $P=0$, $\partial P=0$, and this contact was proved by an interval Newton test (`arb/contact.py`: existence and uniqueness in a
box, with $x_*,j_*,t_*$ to $\pm10^{-26}$; prior package, Result A, for the derivation). The function $V_0/|G|$ has exactly one interior turning point on a
400-point grid at $t_*$, a minimum at $y_*$ (for $\Phi=0$ the control of 6.2 found none on any seed of the grid).

**(c) An open set of trapped geodesics.** The minima in (6.4) are non-degenerate, so $U_0/G$ and $V_0/|G|$ keep strict interior local minima $m_x$, $m_y$ for all
$(t,\Phi/\Psi)$ near $(t_*,-\tfrac12)$ (with $u=u(t)$ on our curve). At $(t_*,-\tfrac12)$ one has $m_x+m_y=0$. By (6.2) and $\partial_tP<0$ at the contact ((S5)
in Part 0), $m_x+m_y<0$ for $t>t_*$ close to $t_*$ and $\Phi/\Psi=-\tfrac12$, hence on an open set of $(t,\Phi/\Psi)$. Motion requires $U_0/G\le c$ and $V_0/|G|\le-c$. For $c$ in the
open interval $(m_x,-m_y)$, taken close enough to its end points by choosing $t$ close to $t_*$, the components of these two sets around the minima are compact intervals
inside $(-1,1)$ and $(y_h,-1)$. A geodesic that starts there stays in the compact rectangle for ever, is complete in both directions, and never meets the
horizon. So the trapped zero-energy null geodesics fill an open set of parameters and momenta; they do not "fall back into the black hole".

**(d) Where the effect begins.** Durkee's family has $2\sqrt\nu\le\lambda<1+\nu$, with equality on the left in the extremal case. For the co-rotating momenta (6.1)
on our curve the effect starts at $t=t_*$, where

$$\frac{\lambda_*}{2\sqrt{\nu_*}}-1=\frac{1+t_*}{2\sqrt{t_*}}-1=3.874\times10^{-4}. \tag{6.5}$$

For slightly different ratios $\Phi/\Psi$ the pit (6.3) at the horizon is present, but it can be separated from a local minimum of $V_0/|G|$ by a barrier, and
trapped geodesics exist already for smaller $t$. An example: $t=0.90$, $\Psi=1$, $\Phi=-0.48775$, $c=0.3075$. Here $U_0/G-c$ is negative at $x=-0.25$ and positive at $x=-0.40$ and
$x=-0.11$, and $V_0/|G|+c$ is negative at $y=-3.00$ and positive at $y=-3.50$ and $y=-2.55$, while $y_h=-3.738\ldots$. So a geodesic with these constants that starts at $(x,y)=(-0.25,-3.00)$ stays in
the rectangle for ever. (The signs are certified in ball arithmetic by `check_durkee_orbit.py`, together with two more examples, $t=0.86$ and $t=0.9457155$.) A numerical scan in the same script, which is
not a proof, finds trapped geodesics from $t\approx0.843$ on along our curve ($\lambda/(2\sqrt\nu)-1\approx3.6\times10^{-3}$) and from $t\approx0.823$ on for $u=0.03$
($4.7\times10^{-3}$), at ratios $\Phi/\Psi$ that differ from the co-rotating one by less than 6%.
So a survey that does not look at nearly co-rotating momenta of nearly extremal rings can miss the effect. The paper does not list
the parameters of its numerical investigations for general $\Phi$, so we cannot say whether they came close to this corner.

## 6.4 What the comparison means for this work

* The seeds used in Parts 1–5 have $t<t_*$. There $P>0$ everywhere, so by (6.2) there is **no** zero-energy null geodesic with the momenta (6.1) outside the horizon. The
  closed orbit at $t_*$ is the limit in which the linear zero modes localize as $N\to\infty$; it is not present in the black holes that we continue from.
* Seeds with $0.843\lesssim t<t_*$ do have trapped zero-energy null geodesics with other momenta (6.3(d)). These have $p(Z)=\Psi+2\Phi\ne0$. They play no role for
  $T,Z$-invariant fields, whose equations only see covectors with $p(T)=p(Z)=0$.
* The orbit is used through $t_*$, $x_*$, $j_*$ and the Hessian of $P$ only, and each of these is certified directly from the metric of Pomeransky and Sen'kov
  (`arb/contact.py`, first proof in §5.8), without Durkee's separation of variables. The second proof in §5.8 uses the separation; there it is proved from the metric, as the identity (5.13).
