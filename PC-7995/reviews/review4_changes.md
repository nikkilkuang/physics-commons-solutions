# Review 4: the changes from version 3 to version 4, and the summary files

Text judged: `scratch/review4_input/solution_v4.md` (identical to `solution/solution.md`), with `README.md` and `status.json` from the same folder. Line numbers refer to these files. All 46 hunks of the diff were read, with the surrounding text.

## 1. Verdict

**No change introduces a mathematical error, and no proof has a gap because of a change.** In particular:

* **Corollary 1.3 is proved as now stated**, on the whole region r > 2M'.
* **The list of smallness conditions in 6.5 is complete, consistent with Sections 4 and 6, and not circular.** One trivial condition, δ_B ≤ 1, is used but not listed (problem 9).
* **All new numbers in Section 8 agree with the stored outputs.** I reran the scripts and got the same outputs.
* **The new statements on the literature are accurate**, except for an incomplete author list.

There are 11 small problems. None affects a theorem. The two that should be corrected before submission are:

1. The headline of `status.json` claims Lyapunov stability without the restriction to small shells. Version 4 does not prove that.
2. An author of arXiv:2609.14755 is missing (line 556).

I would also rename the new symbol `h_0` in line 431, because it already means something else.

## 2. Table of changes

| v4 line | Change | Verdict | Comment |
|---|---|---|---|
| 6 | Answer: data class, (Φ4), meaning of "small δ" | correct | agrees with 𝒜(M'), Corollary 1.2, Section 10 |
| 30 | ring notation | correct | |
| 101–106 | Corollary 1.3 on r > 2M', new name 𝔭, "in the norm in which the initial perturbation is measured" | correct | proved, see 3.1. The norms are equivalent: r → 2M' gives \|M'−M\| ≤ sup\|m−m_0\| |
| 108 | shortest route to the answer | imprecise | problem 4 |
| 157, 215, 216, 225, 246, 515, 616 | S renamed F | correct | no survivor in the text; survivors in two scripts and one output (problem 11) |
| 163 | Lemma 3.1 in moments | correct | the sums are j(ρ+p)−(ρ+p)j and ρp−pρ |
| 169 | phase-space volume of the crossing particles | correct | |
| 169 | Hawking mass on the event horizon | correct statement, incomplete reason | problem 6 |
| 173 | "The total matter energy" | correct | |
| 227 | Lemma 4.3 in moments | correct | follows from (4.8); also gives (4.5) → (4.6) |
| 311 | Lemma 6.1: G continuous in y | correct | l+½ > 0 and Φ ∈ L^∞_loc; dominated convergence with G(r,y^δ) ≤ G(r,y^0) |
| 337 | inf instead of min in E_m(L) | correct | |
| 348, 350, 367 | (6.6) renamed (6.6c) | correct | no reference to (6.6) left; tags are unique |
| 361 | Lemma 6.3: canonical coordinates, exp(−C\|Δ\|_∞) | correct | |
| 363, 367 | κ_b ≥ 1−g/2; "for small δ" | correct | (1−¾g)/(1−½g) < 1, so r is bounded; κ_b e_min ≥ ½ follows as well |
| 384 | smallness conditions | correct | see 3.2; problem 9 |
| 403–405 | proof of Corollary 1.3 | correct | see 3.1 |
| 419 | definition of r_* | correct | |
| 429 | Theorem C(B): choice of constants | correct | needed, because the rough bound with 𝔇 may need smaller δ_B, c_0 |
| 431 | weights at infinity, Hawking masses change by O(σ) | correct, notation imprecise | see 3.3; problem 3 |
| 433 | remark marked as not proved | correct | plausible and clearly marked; Section 10 item 4 agrees |
| 487 | w/⟨v⟩ = ṙ/ε in Lemma 7.3 | correct | |
| 491, 497 | typographical repair | correct | |
| 513 | software versions; second profile | correct, one phrase imprecise | problem 7 |
| 517 | ranges for both profiles, (1.9) in numbers | correct | 4.04e-5, 1.187e-6, 1.820e-4, 2.02e-5, 2.83e-4; also with my own shell solver |
| 519 | what `check_pointwise.py` tests | correct | the script has r ≥ a_L, f^b = 0, five shells, −0.4 ≤ l ≤ 2 |
| 527 | ratios for α_+² | correct | my own finite-element code gives 0.0056, 0.054, 0.497; 0.0011, 0.0105, 0.0905; ratio 1 at 0.0559 |
| 531 | 2.228; 0.44; range of the older runs; run with η = 9.0e-4 | correct | stored: 2.2284; 0.431; 8.957e-4 < 9.755e-4; 3.531 |
| 531 | 2η/(r−2m) from (4.6), factor 3 | correct, one word missing | see 3.4; problem 5 |
| 545 | the runs are outside the range of Theorem A | correct | 3.3e-3 > 8.1e-5 |
| 545 | "weak kicks cause no losses at all" | imprecise | problem 8 |
| 551 | GRS on coercivity | correct | quotation exact; it stands directly after the proof of their Theorem 7.1 |
| 556 | arXiv:2609.14755 | content correct, authors incorrect | problem 2; the quotation is in the paper (end of its Section 3) |
| 558 | issue links, repository of #2442 | correct | |
| 561 | 1006.2248, #2442, #2362, claim of novelty | correct | see 3.5 |
| 563 | novelty search | correct | times agree with the stored query files; the OpenAlex sentence was not checkable |
| 573 | limits: 5.2e-4 M, 0.07 M | correct | (1−√(8/9))/112 = 5.11e-4; stored 0.0708 |
| 579 | how the text was produced | consistent | not checkable by me in detail |
| 616–625 | Appendix B | correct, one entry missing | problem 11 |
| README.md | | agrees, two phrases imprecise | problems 4, 10 |
| status.json | | one claim too strong, three phrases imprecise | problems 1, 10 |

## 3. Details of the main checks

**3.1 Corollary 1.3.** On 2M' < r ≤ r_b the shell has no matter and m_0 = M. So the integral there is 4π∫s²ρ ds = m(t,r_b) − M' = Δ(t,r_b) + (M − M'). Since m is nondecreasing in r, m(t,r) − M lies in [M'−M, Δ(t,r_b)]. Part 3 of Theorem B includes r = r_b, and |M'−M| ≤ 𝔭 by definition. With |Δ_∞| ≤ 𝔭, m̊(r_b) − M' ≤ 𝔭, 𝒩(0) ≤ C𝔭 and hence 𝔡 ≤ C𝔭, every term is at most C(√(δ𝔭) + 𝔭). The case M' < M, where r ≤ 2M is part of the region, is covered by the convention stated in the corollary.

**3.2 Smallness conditions.** I collected every use of "small" in Section 6: x ≥ 0.18; κ ≥ ½; the absorption before (6.5'); C|Δ|_∞ ≤ g/(8(E^0+g)); κ_b ≥ 1−g/2; κ_b e_min ≥ ½; the second bound in (4.10); C_3δ + C_3D ≤ ½. All of them are in (i)–(iv) or follow from them. (i) agrees with Lemmas 4.1(b), 4.2, 4.4. There is no circle: (iii) uses only m ∈ [M', M'+η], m_0 ∈ [M, M+M^δ] and (3.3), and (iv) follows from (6.9), which needs only (i)–(iii).

**3.3 Hawking masses in 7.1.** With 1 − 2m/r = (dr/ds)² − (r k_T)² (s: proper length along Σ; k_T: tangential component of k), the assumed weights change r by O(σ), dr/ds by O(σ/r) and r k_T by O(σ/r). So 1 − 2m/r changes by O(σ/r) and m by O(σ), uniformly in r. A numerical test up to r = 10⁷ with random perturbations gave sup|δm|/σ < 2 for σ = 10⁻², 10⁻³, 10⁻⁴. The bound of (7.4) by C·E_S, and the claims for N_g, ω_0, 𝔇, are also right.

**3.4 The value 2η/(r−2m).** For outgoing null matter (ũ = 1), dΠ − ℱdt = e^{2λ}dℰ. So (4.6) gives d ln ε = (1−u) dℰ/(r−2m), and for u → −1 the total change is 2η/(r−2m). I confirmed this with geodesics in an outgoing Vaidya metric with η = 9·10⁻⁴: 4.00 η at r = 2.50 and 3.51 η at r = 2.57 for a fast particle. The conclusion "at most a factor of about 3" is 12/4.

**3.5 Literature.** Checked against the stored sources:

* GRS: the remark after the proof of Theorem 7.1, and the bound C_0δ for K^δ.
* 1006.2248: the introduction mentions data whose matter "keeps on going inwards for all times", and attributes the method to the earlier article; Green's formula is used in Section 4.
* #2442: one-form and curl identity of 1006.2248, and hyperbolically rotated variables W, γ̂.
* #2362: radial momentum balance outside the trajectory and "one time integration by parts", in the issue text.

## 4. Problems, in order of severity

**1. `status.json`, line 4 (claims more than is proved).** "for shells with strictly increasing Lipschitz profile the shell is nonlinearly (Lyapunov) stable in the energy norm (Theorem B, Corollary 1.3)". The word "small" is missing. Theorem B and Corollary 1.3 hold for δ ≤ δ_B, δ_1 only, and these bounds may be smaller than the one for Theorem A. Line 6 of version 4 and the README say this correctly.
*Fix:* "for sufficiently small shells with strictly increasing Lipschitz profile ...".

**2. Line 556 (incorrect attribution).** "(Pradhan, Ghaderi, Zeyauddin, September 2026)". The paper and its arXiv page have four authors; Ajit Kumar is missing.
*Fix:* "(Pradhan, Ghaderi, Zeyauddin, Kumar, September 2026)".

**3. Line 431 (new collision of symbols).** "|h-h_0|≤σ/r and |∂(h-h_0)|+|k-k_0|≤σ/r² ..., where h is the induced metric". `h_0` is already the particle energy in the metric of the shell (lines 91 and 305, Appendix B), and it enters D and 𝔇 in the same section. Also, σ is fixed only for large r, while the conclusion "change by O(σ)" is stated on all of Σ.
*Fix:* write 𝗀, 𝗀_0 for the induced metrics ("index 0: shell"), and "close in C¹ and C⁰, by at most σ on bounded sets and with weights at infinity: ...".

**4. Line 108 and README line 22 (imprecise).** "Section 6 (stability) and Section 7 (other slices) are not needed for it." Corollary 1.2 says that M^δ ≤ ½η_0 "holds for all sufficiently small δ". This rests on M^δ ≤ Cδ, which is proved in Lemma 6.1 (line 64 refers to it).
*Fix:* add "(except the first estimate of Lemma 6.1, M^δ ≤ Cδ, which shows that small δ means small shell mass)"; same addition in the README.

**5. Line 531 (one word missing).** "one crossing by null matter at the radius r changes ln ε of a fast infalling particle by 2η/(r−2m)". This holds for outgoing null matter. For ingoing null matter the change is −(1+u)η/(r−2m), which tends to 0 for a fast infalling particle.
*Fix:* "one crossing by outgoing null matter of energy η". Same in the docstring of `check_exchange.py`.

**6. Line 169 (reason incomplete).** "∂_ur<0≤∂_vr there, because an outgoing ray on which ∂_vr≤0 somewhere does not reach infinity". The horizon ray itself does not reach infinity, so this sentence alone does not exclude ∂_vr < 0 on it. The statement is true; the limit from outside is missing.
*Fix:* "because the outgoing rays just outside the horizon reach infinity, so ∂_vr > 0 on them by (7.1), and ∂_vr ≥ 0 on the horizon by continuity".

**7. Line 513 (imprecise).** "the other constants do not depend on Φ". True for the barrier constants, b_*, η_0, R_*, ζ_0. Not true for two numbers in line 517: the mean local energies, and the "about 37%" of the particles. For α_+² at δ = 1.82·10⁻⁴ they are 0.9713 and 47%.
*Fix:* "the barrier constants and η_0, R_*, ζ_0 do not depend on Φ", and "for Φ = α_+" at the 37% and the mean energies.

**8. Line 545 (imprecise).** "The two strong kicks were included because weak kicks cause no losses at all." The table has N_lost/N_g = 0.0002 for the run "kick" (q → q−0.08). Only the still weaker kick q → q−0.03 (run "infall") has no losses. The sentence is older, but it was edited.
*Fix:* "because weaker kicks cause almost no losses (0.02% for q → q−0.08, none for q → q−0.03)".

**9. Line 384 (trivial omission).** Line 392 uses δ√𝔡 ≤ √(δ𝔡), i.e. δ ≤ 1 (with M = 1). This does not follow from (i)–(iv), but it can be absorbed into C.
*Fix:* add "δ_B ≤ 1" to (ii).

**10. Summary files (imprecise).**

* `status.json`, line 5: "Two fresh-context reviews of the complete text (version 3): reviews/review3_core.md (Sections 1-6: ...". By its own description the first one covers Sections 1–6 only. *Fix:* "Two fresh-context reviews of version 3".
* `status.json`, line 18: "review3_core.md (present version of these steps)". That review saw version 3; the list in 6.5 and small parts of Lemma 6.3 are newer. *Fix:* "(version 3; the later changes are checked in review4_changes.md)".
* `status.json`, line 5: "coercivity bound (6.7) at 2e6 random points". Version 4 now says that this is for r > a_L and f^b = 0. *Fix:* add this.
* README, line 9: "Theorem C. The same holds ...". Theorem C holds for t ≥ t_1, not for all t ≥ 0. *Fix:* "The same holds, for all t ≥ t_1 (a time given by the slice), for ...".

**11. Leftovers of the renaming.**

* `check_identities.py` lines 62 and 64, and `data/check_identities.txt` line 12, still say "q-dot = matter part + S".
* `check_exchange_identity.py` line 2 still has "S~", and its docstring uses F both for the total force and, in the line on (4.11), for the force on one particle.
* 𝔭 of (1.10) is not in the table of notation (Appendix B).

*Fix:* replace S by F in these places, write calF for the total force, and add a row for 𝔭.

Everything else in README.md and status.json agrees with version 4, including the counts (29 symbolic checks, 6 transit experiments with 2 inside the range of Lemma 4.4, 7 runs, 2·10⁶ points, 7/1 and 6/0 citing papers).

## 5. What was rerun, and what was not checked

**Rerun in a private copy, with outputs identical to the stored ones** (apart from appended timing lines): `check_identities`, `check_exchange_identity`, `check_transit_constants`, `check_constants`, `check_pointwise`, `check_coercivity`, `check_energy_identity`, `check_budget`, `check_period`, and all six cases of `check_exchange`. In the two "null" runs, 390 of the 400 particles finish the transit. For the run with η = 9.0·10⁻⁴ I checked that the other ten do not change the maximum 3.531.

**Own code** (`scratch/review_G/`): shell solver and finite-element eigenvalue problem for the coercivity ratios; Vaidya geodesics; test of the Hawking mass estimate; check of labels and cross references.

**Not checked:**

* parts of the text that did not change, except where a change uses them;
* the seven evolution runs (`run_tests.py`) were not rerun; I only compared the table in Section 8 with the stored files (it agrees);
* the unproved remark in line 433, beyond plausibility;
* the contents of the other review reports, and so the descriptions of them in README.md and status.json;
* the sentence on OpenAlex and the Zenodo records, and the completeness of the literature search;
* the proofs in the cited papers.
