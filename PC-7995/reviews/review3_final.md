# Final referee report (reviewer F)

Reviewed: `scratch/review3_input/solution.md` ("frozen version": 615 lines, sha256 22a20454fce88ac52caa490d142292865ed16ff27fc8a7755472a033e1ffb994), the scripts in `solution/code` and the outputs in `solution/data` in their state before 16:50 UTC on 31 December 2026, the sources in `sources`. I did not look at other reviews, the plan or the log. Verdict, quotations and line numbers in Sections 0–3 refer to the frozen version. While I was working, `solution/solution.md` was revised; Section 4 says what this means for the list of problems.

---

## 0. Overall verdict

**Yes. The claim "full solution, alternative (A)" is justified for the question as posed in `task.md`** (spherical symmetry, a GRS shell of small mass, all small perturbations that satisfy the constraints). I tried to break the argument and found no error in a theorem, a lemma or a proof. The problems in Section 1 concern scope statements in the header, one misleading sentence on the numerics, credit, and small details. None of them changes a theorem. Items 1, 2, 3 and 6 have to be corrected before publication; each needs one or two sentences. (The revised text that appeared while I was working already does this, see Section 4.)

**The exact statement that is justified.** Fix M, L_0, E^0, l and Phi with (Phi1), (Phi3). There are explicit constants eta_0, zeta_0 > 0 and an interval I_* = [11M/4, R_*], all depending only on (M, L_0, E^0), with the following property. For every shell f^delta with M^delta <= eta_0/2, every M' > 0 and every f(0) in A(M') with

    |M'-M| <= eta_0/4,   integral of <v> |f(0)-f^delta| dx dv <= (g/16) M^delta,

the solution exists for all t >= 0, and the matter mass in I_* is at least 0.8 zeta_0 M^delta at every t >= 0. A set of particles with an explicit positive lower bound for its measure never reaches r <= 5M/2 and is in I_* at arbitrarily late times (Theorem A, Corollary 1.2). If in addition (Phi4) holds and delta is below a threshold that is not computed, the shell is Lyapunov stable in the energy-weighted L^1 norm, and at least half of its mass stays in the original interval (Theorem B, Corollary 1.3). The same holds from a time t_1 on for smooth data on slices that enter the black hole through the future horizon and satisfy (H1) (Theorem C).

**Comparison with the question**

| Question | Manuscript | Judgement |
|---|---|---|
| "stationary shell in the linearly stable Günther–Rein–Straub family", "small mass compared with the black hole" | all GRS shells with M^delta <= eta_0/2 (Theorem A) or delta <= delta_1 (Theorem B); linear stability is not used | Same kind of regime as in the source: delta small at fixed other parameters. The threshold is the manuscript's own, not GRS's delta_0 (problem 1). |
| "all sufficiently small spherical perturbations of the matter and metric satisfying the Einstein constraints" | all (M', f(0)) in the data class A(M') of GRS that are small in the weighted L^1 norm; other slices in Theorem C | Correct class. In spherical symmetry M', f(0) and the slice are the only freedom. The norm is weaker than the usual C^k norms on data with fixed support, so the theorem is stronger than needed. |
| "bound" | particles that are never captured and are in I_* at arbitrarily late times; at each t at least zeta_0 N_g particles in I_* | Strong enough. |
| "at arbitrarily late times" | all t >= 0 (all t >= t_1 in Theorem C). The time t is normalised at infinity, and t -> infinity exhausts the curve r = 5M/2 up to future timelike infinity (Lemma 7.4). | Strong enough. |
| "tend to vacuum Schwarzschild on bounded radial intervals away from the horizon" | excluded by a positive lower bound for the mass in I_*, uniform over the perturbations | Decides the alternative. |

**Caveats that an expert would attach**

1. *Size of the shell.* The shell must be below the manuscript's threshold: M^delta <= 4*10^-5 M in the example. Because g < 1 - (8/9)^(1/2) = 0.0572, Corollary 1.2 never covers more than M^delta = 5.1*10^-4 M, whatever the parameters are. The example value is in Section 10; the header does not say how small "small" is (problem 1).
2. *Data class.* C^1 data, compactly supported in r > 2M' (vacuum next to the horizon), on a slice t = 0 of the polar gauge. This is GRS's class. It is stated in 1.1 and Section 10, but the header says that nothing except smallness is required (problem 2).
3. *Bifurcation sphere.* Slices through the bifurcation sphere with matter there are covered only if (H1) holds; slices that enter through the past horizon are not covered. Stated in 7.1 and Section 10. This is marginal for the question, since the setting of GRS does not contain such data.
4. *Cited results.* Global existence is taken from Rein–Rendall–Schaeffer; Theorem C uses an extension principle from the proof of Theorem 1 of Dafermos–Rendall. Stated.
5. *What is not claimed.* No convergence, no mixing, nothing outside spherical symmetry. Stated.

---

## 1. Problems, in order of severity

Class A: error in a theorem or proof (none found). Class B: the text says more than is proved. Class C: missing or imprecise statement. Class D: small.

### 1. (B) The header claims nonlinear stability for all shells for which GRS prove linear stability

*Location.* Line 6 ("Answer"); line 571 (Section 10, item 1).

*Quote.* "For the shells that GRS prove to be linearly stable there is more: they are nonlinearly stable in the sense of Lyapunov in this norm, and the mass in the original shell interval stays above one half of the shell mass (Theorem B, Corollary 1.3)."

*What is wrong.* GRS prove linear stability for 0 < delta <= delta_0. Corollary 1.3 is proved for 0 < delta <= delta_1, and delta_1 is neither computed nor compared with delta_0. Section 10 says this, the header does not. Section 10 adds: "shells with delta between my bounds and delta_0, if there are any, are not covered". The manuscript's own numbers indicate that there are such shells.

*Evidence.* `check_coercivity.txt`: for the example, the ratio of the gravitational to the kinetic part of the second variation is below 1 up to delta = 3.08*10^-3 (M^delta = 0.07 M). A ratio below 1 makes the Antonov form of GRS positive, i.e. the shell is linearly stable in their sense. Corollary 1.2 covers delta <= 1.18*10^-6. I repeated the computation with an independent quadrature (`scratch/review_F/ratio_k.py`); it reproduces 0.0436, 0.392 and 2.23 of the table. For Phi = alpha_+^2, which is in GRS's class C^1(R), I get the ratio 0.036 at M^delta = 2.2*10^-3 M and 0.34 at M^delta = 0.020 M, with a single potential well in both cases. So, as far as numerics can tell, linear stability reaches further than the explicit range of Corollary 1.2 (M^delta <= 4.0*10^-5 M) by a factor of about 500 or more in the mass.

*Smallest fix.* Header: "If (Phi4) holds, which includes the family for which GRS prove linear stability, there is more *for small delta (the bound may be smaller than the delta_0 of GRS)*: the shells are nonlinearly stable ...". Add the size: "for the example of Section 8, M^delta <= 4*10^-5 M". Section 10: replace "if there are any" by "the numbers in Section 8 indicate that there are such shells".

### 2. (B) The header says that nothing except smallness is required

*Location.* Line 6.

*Quote.* "'Small' refers to the change of the black hole mass and to the $L^1$ norm of the change of $f$, weighted with the particle energy; nothing else is required."

*What is wrong.* Theorem A and Corollary 1.2 also require f(0) in A(M'): C^1, compact support in position and momentum, support in r > 2M', 2m(r) < r, on a slice t = 0 of the polar-areal gauge. Theorem C requires smooth data and (H1), and its conclusions start at t_1. Line 83 has the correct version ("Apart from f(0) in A(M') nothing is assumed").

*Smallest fix.* "Apart from the conditions of GRS on the data (C^1, compact support in r > 2M', no trapped sphere there) nothing else is required. Data with matter at or behind the future horizon are treated in Theorem C."

*Proposed text for items 1 and 2 together.* "The first alternative holds for small shells. Let f^delta be a shell of GRS whose mass is below an explicit bound (4*10^-5 M in the example of Section 8). Then every spherically symmetric perturbation in the data class of GRS (C^1, compactly supported in r > 2M', no trapped sphere there) that is small in the energy-weighted L^1 norm, together with a small change of the black hole mass, keeps a bound exterior matter component for all t >= 0 [...]. If (Phi4) holds, which includes the family for which GRS prove linear stability, and delta is small enough (possibly smaller than their delta_0), the shell is nonlinearly stable [...]. Data on slices that enter the black hole through the future horizon are treated in Theorem C."

### 3. (B) Section 8 suggests that most runs lie in the range of the theorems; none of them lies in the proved explicit range

*Location.* Line 543 (end of Section 8); line 529 (transit lemma).

*Quote.* "The two strong kicks move the state far outside the range of the theorems; they were included because weak kicks cause no losses at all."

*What is wrong.* The sentence implies that the other five runs are inside. All seven violate the first condition in (1.8) already because of the mass of the shell: delta = 10^-4 gives M^delta = 3.35*10^-3 M, 41 times eta_0 = 8.1*10^-5 M. For four runs (beam, infall, bigkick, heavy) the second condition in (1.8) fails too: the lower bound (5.2) printed in the stored summaries is negative (-12.1, -12.2, -0.31, -0.30). For Theorem B no range is known, since its constants were not computed. In the same way, all four runs of `check_exchange.py` (eta = 3.3*10^-3 to 9.3*10^-3 M) violate the hypothesis of Lemma 4.4 (eta <= b_* M/8 = 9.8*10^-4 M), while the text compares them with the bound 12 eta/M of that lemma.

*Evidence.* `check_constants.txt`; `summary_*.txt` (eta_energy, "bound (5.2)"); `exchange_*.txt`.

*Smallest fix.* "None of these runs satisfies the smallness conditions of Theorem A (eta_0 = 8.1*10^-5 M) or of Lemma 4.4 (b_* M/8 = 9.8*10^-4 M). They test the mechanism for shells and perturbations much larger than those for which it is proved."

### 4. (C) Credit for the exterior momentum balance and the corrected momentum variable

*Location.* Line 558 (Section 9, "Tools").

*Quote.* "Replacing matter terms along a characteristic by integrals over the region outside it is an idea of Andréasson [...]; the idea is also used in #2442". Then: "Lemma 4.3 carries it out for the rapidity and for the local energy at the same time."

*What is missing.* (i) Physics Commons #2362 (17 December 2026, `sources/pc/issue_2362.html`) uses the device in the form closest to Lemma 4.3. It "converts pointwise pressure–current evaluation along trajectories into exterior spatial moment integrals via the subtracted spherical radial momentum balance d/dt int_{r_traj(t)}^infty j ds = ... and one time integration by parts". This is the first formula in (4.8) and the step from (4.6) to (4.7), there for perturbations of regular stars. The manuscript lists #2362 only as an instability result. (ii) The proof of #2442 already works with boosted variables, W = w cosh A + gamma sinh A and gamma cosh A + w sinh A, where A is the integrated connection term; this is the analogue of the corrected rapidity.

*What remains new.* The second identity in (4.6) for ln(epsilon), the function beta that removes both derivatives, the bound with a factor eta for arbitrary momenta and all times, and its use in the counting. I found none of this in the sources.

*Smallest fix.* One sentence: "The radial momentum balance outside a trajectory is also used in #2362, and boosted momentum variables in #2442, both for regular stars; new here is the identity for the local energy and the bound that follows from it."

### 5. (C) Two imprecise points in Theorem C

*(a) Constants.* Line 427: "(B) If (Phi4) holds, delta <= delta_B and |M_0-M|+eta <= c_0, ...". The numbers delta_B, c_0 were fixed in 6.5 with the rough bound for D(0). In 7.5 the rough bound is derived again from |𝔇| <= C(|M_0-M|+eta+delta), possibly with a larger C. *Fix:* "after decreasing delta_B and c_0 if necessary".

*(b) Norm.* Line 429: metric and second fundamental form are close "in C^1 and C^0 (with the usual weights at infinity)". The weights are not given, although the continuity of M_ADM and the sign of the expansions for large r depend on them. *Fix:* for example |g-g_0| <= epsilon/r and |dg-dg_0| + |K-K_0| <= epsilon/r^2. With these weights the Hawking masses on S change by O(epsilon) uniformly in r, which is what the text uses.

### 6. (D, but visible) Undefined LaTeX command in the statement of Lemma 7.4 and in 7.5

*Location.* Lines 489 and 495.

*Quote.* `$\mathcal O=\{r\ger_{\mathcal O}(t)\}$` (twice).

*What is wrong.* The command `\ger` does not exist, so the formula that describes the region O is broken in the rendered text. *Fix:* `\{r\ge r_{\mathcal O}(t)\}`. (Dollar signs, braces, equation tags and all other control sequences passed a small lint script.)

### 7. (C) The example of Section 8 is not in the family of GRS Theorem 7.1

*Location.* Line 511: "The example shell is $M=1$, $L_0=15$, $E^0=0.98$, $l=1$, $\Phi(\alpha)=\alpha_+$."

*What is missing.* GRS Theorem 7.1 requires Phi in C^1(R) (lines 41, 591), and alpha_+ is not differentiable at 0. Theorems A and B do apply, because (Phi1), (Phi3), (Phi4) hold. The reader should be told that all runs concern a shell to which the linear theorem does not literally apply. The constants g, e_min, b_*, eta_0, zeta_0 do not depend on Phi; the value delta <= 1.18*10^-6 does.

*Smallest fix.* One sentence. It would also help to state the size of the allowed perturbation for the example: 2.8*10^-4 M^delta in the integral (1.9), and |M'-M| <= 2.0*10^-5 M.

### 8. (D) References that a reader cannot follow, and the citation rules of `task.md`

* Line 558 refers to `reviews/review1_theoremA.md` and to "a separate instance of the same AI system"; line 560 to `log.md` and to "the instructions for this work". The two files are not in `solution/`, the instructions are not available to a reader, and the text does not say before this point that an AI system wrote it. *Fix:* ship the files or drop the references; say once how the text was produced; delete or rephrase the clause on the instructions.
* `task.md` asks for sources "with URL, arXiv id or DOI, and only sources you actually opened". The Physics Commons entries (#2442, #11133, ...) have no URL. Line 558 cites an article of 2007 "which I did not open". This is declared openly, but it is safer to write "see the references in arXiv:1006.2248".

### 9. (D) Literature

* arXiv:2609.14755 (Pradhan, Ghaderi, Zeyauddin, 13 September 2026; self-consistent spherical Einstein–Vlasov matter around a black hole, equilibria only) cites GRS and is in the downloaded citation list (`novelty3/insp_2204.10620.json`), but is not mentioned. It does not affect the novelty. One line is enough.
* Optional. GRS remark after Theorem 7.1 that for small delta a coercivity estimate can also be derived with the methods of Hadžić–Rein, which "simplify in the case of a Schwarzschild-singularity". This is the linear counterpart of Lemma 6.3.
* Optional. Lemma 4.1(a) is the self-consistent form of the capture of ingoing matter inside r = 3M. Data for which "the matter keeps on going inwards for all times" were already used for this system (introduction of arXiv:1006.2248). The sentence "New here are the black hole, the flux term, and the barrier" is correct relative to #2442, but the barrier idea has such predecessors.
* Optional. arXiv:1006.2248 also admits data without compact support outside the centre. This may allow one to drop the compact support in A(M').

### 10. (D) What `check_pointwise.py` tests

Line 517 says that the integrand bound (6.7) holds at random phase-space points. The script draws only r > a_L and only good matter (f^b = 0). The range r_b < r <= a_L in Lemma 6.3 depends on Lemma 4.4 and cannot be tested pointwise. *Fix:* add "for r > a_L".

### 11. (D) Two numbers

Line 529: "$2.229$". The script gives 2.2284, i.e. 2.228; the sum 11.50 is right. Line 529: "$\le0.43\,\eta/M$". The stored maximum is 0.431, so an upper bound with two digits is 0.44.

### 12. (D) Notation

* S is the smooth force in (3.6) and the outer part of the slice in 7.1; u is the radial velocity (1.1) and a null coordinate (7.1). In the proof of Lemma 7.3 u is the radial velocity again.
* Not defined: the coordinate r_* (7.1), and the ring on epsilon and lambda (initial values).
* Line 173, "It depends continuously on $\tau$": "it" is the total matter energy, but the last quantity named before is 1-2m/R.
* Missing in Appendix B: t_1, R_f, (u_f, v_f), u_b(v), E_S, q_S, the function varkappa of Lemma 7.1(d), the region P, D_Y.
* (6.6a) and (6.6b) appear before (6.6).
* A comment in `check_identities.py` ("the bounds (4.9)") should say (4.11).

### 13. (D) Reproducibility

No software versions are given, and the text does not say that `evolve.py` needs `numba`. Everything ran with Python 3.12.16, numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, numba 0.61.2.

---

## 2. What I checked and how

### 2.1 Logic of Sections 1–6

I read every line and recomputed every formula and constant by hand: 1.2 (a)–(c), (1.6), the factorisation of (ln Psi_L)', Proposition 2.1 (against the text of Rein–Rendall–Schaeffer), (3.1)–(3.7), (4.1)–(4.11), (5.1)–(5.3), (6.1)–(6.10), Lemmas 3.1, 4.1–4.4, 6.1–6.5, both corollaries. I found no error. As a cross-check I verified (3.5), (3.6), (4.5), (4.3), (6.2) and (7.5) with my own symbolic script (`scratch/review_F/own_sym.py`), written without using the scripts of the manuscript.

*Order of constants.* c_1 depends on (M, L_0, E^0); then b_*, then eta_0. In Section 6 all C and C_3 are fixed before delta_B and c_0, and do not depend on delta, t, the data or the particle. There is no circular choice. Each smallness condition is available where it is used:

| Condition | Used for | Provided by |
|---|---|---|
| eta+\|M'-M\| <= M/100 | (4.1), 2M_ADM < r_b <= 3M' | eta_0; c_0 |
| M-M' <= b_*M/8 | Lemma 4.1(b), (4.2) | eta_0; c_0 |
| eta <= b_*M/8 | monotonicity of theta-hat in Lemma 4.4 | eta_0; c_0 |
| eta+\|M'-M\| <= gM/56 (gM/112) | (4.10), needed in Section 5 (Lemma 6.3) | eta_0 (c_0) |
| eta <= (E^0+g/4) N_g | counting (5.2) | (1.8); follows from (1.9) by (5.3) |
| C\|Delta\| <= g/(8(E^0+g)), absorption in (6.5'), C_3(delta+D) <= 1/2 | Section 6 | delta_B, c_0; the bound for D(t) uses only conserved quantities, so no continuity argument is needed |

*Attempts to construct a loss that the counting misses.*

| Scenario | Why it fails |
|---|---|
| Good particles are slowed down by a dense, ultrarelativistic foreign beam while they fall from a_L to r_b, and arrive with small energy | The exchange is a time derivative up to O(eta) (Lemma 4.3). The density at the particle does not enter. Numerically at most 0.431 eta/M in the four stored runs, and 3.5 eta/M in a less favourable geometry (Section 4); the proved bound is 12 eta/M. |
| Slow leakage over the barrier during a very long time, driven by a time-dependent metric | At a_L the local energy is at least (1-2m/a_L)^(1/2)(1+L/a_L^2)^(1/2), whatever happened before. Each lost particle costs at least E^0+g/2. |
| Foreign matter lifts many good particles out of the well | It can give away at most its own energy, which is counted in eta; the second condition in (1.8) limits it. |
| Matter from close to the horizon extracts energy from the hole, so that m(t, r_b)-M' stays small while particles fall in | Lemma 4.2: outgoing matter inside r = 3M' only loses energy to the other matter there, and carries out at most its initial energy. |
| Particles leave to infinity instead of falling in | They cost at least (1-2.02M/R_*)^(1/2) >= E^0+g/2 each. |
| The mass of the hole grows, so that the well becomes deeper and local energies drop | m <= M_ADM; the effect is at most 1.37(eta+\|M'-M\|)/M in ln(epsilon) and is included. |
| Particles turn around between r_b and the horizon and come back with little energy | Excluded by Lemma 4.1(a) for all L >= 0. |
| A particle stays "in transit" or approaches r_b only as t -> infinity | It has its own state in the partition, with energy at least E^0+g/2. |
| Different particles are in the well at different times, so that no particle is bound | The limsup argument at the end of Section 5 gives a fixed set of positive measure. |

### 2.2 Section 7

* *(H1) and "Small perturbations".* For a slice of the shell spacetime that crosses the future horizon away from the bifurcation sphere, d_v r has a simple zero at p_0 and d_u r < 0 there. So the existence of a first zero of d_v r close to p_0, and the sign of d_u r, are stable under C^0-small changes of the two expansions, i.e. under C^1-small changes of the metric and C^0-small changes of K. The function r is a regular coordinate on S up to p_0, so E_S is comparable to the physical particle energy. The claims for N_g, omega_0 and 𝔇 follow from the L^1 bound and (6.6a). The statement on the bifurcation sphere is correct.
* *Extension principle.* I compared it with Theorem 1 and Sections 5 and 7–11 of gr-qc/0411075. Their proof takes place in the rectangle and uses what the manuscript lists. The time-reversed version is legitimate because the strict signs are required there.
* *Lemma 7.1.* Checked step by step: Step 2 of (a), the open-closed argument for the region below S in (c), where the sign of d_u r is not monotone and the bound 1-2m/r > 0 is really needed, and (7.3).
* *Lemmas 7.2–7.4.* (7.4) and (7.5) recomputed; the exchange argument in Lemma 7.3 is local in spacetime and does not need a global time function; T_max = infinity in Lemma 7.4 is correct.
* *7.5.* (7.6) recomputed from (6.4), (6.6a) and Lemma 7.3. The bound |𝔇| <= C(|M_0-M|+eta+delta) is correct. The reduction to Theorem B on a slice t = 0 is correct.

### 2.3 Sources and novelty

Compared with the source files: GRS (all equation numbers in Section 1 and Appendix A, Lemmas 2.1, 2.2, Proposition 2.3, Theorems 1.2 and 7.1, (S3), the misprint 8 pi/r, the word "suggests"), 2609.13394 (Theorem 1.4, T_f, the initial slice), 2305.02098 (the quotation from Section 8, eq. (5.3)), 0803.1775 (Theorem 6.1), 2612.29428 (both quotations, date), 2612.26846 (quotation), 2411.05124, 1006.2248 (Section 4 and its attribution), gr-qc/9306020, gr-qc/0411075, gr-qc/0403032, the issue texts of Physics Commons, and `PROOF.md` of #2442. All statements and quotations are correct and the comparisons are fair, apart from items 4 and 9. I found no source that contains the result, or a nonlinear statement for all times about shells around a black hole.

### 2.4 Numbers and scripts

* Every number in Section 8, including both tables and D(0) -> D(3000), was compared with `solution/data`. The only deviation is item 11. I recomputed R_min, R_max, s, r, g, e_min, the thresholds and zeta_0 independently.
* Re-run in a private copy: `check_identities`, `check_exchange_identity`, `check_transit_constants`, `check_constants`, `check_pointwise`, `check_budget`, `check_coercivity`, `check_energy_identity`, `check_period`, and all four runs of `check_exchange`. All outputs are identical to the stored ones.
* All seven evolution runs of the table repeated to T = 3000: the CSV files are byte-identical to the stored ones, the summaries are identical up to the wall time. The table in Section 8 was recomputed from my own CSV files and is correct.
* Resolution test (not in the manuscript): `bigkick` with 27648 instead of 12960 particles, cell size 0.07 instead of 0.1, time step 0.35 instead of 0.5. N_lost/N_g = 0.0251 (table 0.0254), min N_well/N_g = 0.449 (0.450), min m_J/M^delta = 0.320 (0.320), D(3000) = 1.76*10^-5 (1.76*10^-5). So these entries are reliable to about one per cent. The minimum of epsilon at r_b depends on the sample (0.98623 instead of 0.98698), so its last digits have no meaning; it stays above the thresholds.
* I read all scripts. They test what the text says, with the exceptions in items 3 and 10. The evolution code uses only (1.2) and Hamilton's equations, so it is independent of the analysis. `check_exchange_identity.py` really computes the derivatives of Pi and of the exterior energy from the full force, without antisymmetry.

### 2.5 Presentation

Lint for dollar signs, braces, tags and control sequences; all internal references to equations, lemmas and sections resolve correctly.

---

## 3. What I did not check

* The proofs inside the cited papers beyond the parts named above (GRS spectral theory, the local existence proofs of Rein–Rendall–Schaeffer and of Dafermos–Rendall). I relied on their statements.
* Convergence of the particle code, except for the one resolution test in 2.4. The text makes no claim about it, and the proofs do not use the code.
* The novelty search itself. I had no internet access and used only the downloaded search results. The remark on OpenAlex and Zenodo cannot be verified from the files.
* The 2007 article cited through arXiv:1006.2248, `log.md`, and the earlier review mentioned in line 558.
* The numerical statement in item 1 (linear stability of larger shells) is numerical evidence, not a proof.

---

## 4. Note on the revised version in `solution`

At 16:56 UTC `solution/solution.md` was replaced by a revised text (625 lines, sha256 0844961865e49f649ab0d8d954856d126d99174993c5972dcfcb772fa5ccba10), and six scripts were changed. I compared the two versions with `diff`. This is not a second complete review.

* *Status of my list.* Items 1–8 and 10–13 and the first three points of item 9 are corrected there in the way proposed above or in an equivalent way. Only the last, optional point of item 9 (data without compact support) is not taken up; nothing is wrong without it.
* *New or changed mathematical statements.* I read these and found them correct: Corollary 1.3 over the whole region r > 2M' (the added part of the integral is m(t,r_b)-M', and m lies between M' and m(t,r_b) there); the moment forms of the exchange law after (3.6) and of (4.8); the remark in 3.4 that the Hawking mass does not decrease along the event horizon; the list of smallness conditions (i)–(iv) in 6.5; the weights at infinity in 7.1; the bound M^delta < 5.2*10^-4 M in Section 10; the statement in Section 8 that one crossing by null matter changes ln(epsilon) of a fast infalling particle by 2 eta/(r-2m), which follows from (4.6). The new remark at the end of 7.1 (moving a slice through the bifurcation sphere to the future) is marked as not proved; it is plausible, and nothing depends on it.
* *New numbers.* I re-ran the five changed `check_*` scripts without arguments and the two new runs `check_exchange.py null 3e-4` and `null 9e-4`: all outputs are identical to the stored ones. My own code gives the same ratios for Phi = alpha_+^2 (0.00559, 0.05449, 0.49693; ratio 1 at M^delta = 0.0559 M).
* *Lint.* No undefined control sequence, no missing or doubled equation tag.

The verdict of Section 0 therefore also holds for the revised text, as far as this comparison can show. If the text is changed again, only the changed passages need a new check.
