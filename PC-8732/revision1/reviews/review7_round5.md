FINAL

# Review 7 (round 5): the stationarity step of Step 4 / Theorem 9

Reviewed: `/workspace/revision/step4_stationarity.md` (540 lines, complete), `/workspace/revision/changes.md`, the verdict and tables of `/workspace/README.md`. Read before: the parts of `/workspace/prior/package/proof.md` named in the brief, and its Section 5 and Appendix A, which the text cites. Not read: log.md, plan.md, status.json, other reviews, other folders in scratch/.
Own scripts: `/workspace/scratch/review7/*.py`, their output in `/workspace/scratch/review7/out/`. The author's scripts were not run.

**In short.** No fatal objection. The stationarity step proper (sections 2 to 8: ideal hole, packets c, average over all offsets, limits) held against everything I tried, and κ = 0.04255 is unchanged. The bookkeeping that places the hole (sections 1, 9, 10) has three gaps. As written, the claim is not yet proved. For all three I see a short repair that does not touch the constant.

| no. | place | what fails | seriousness |
|---|---|---|---|
| 1 | sections 1, 10 (frame x); changes.md 19, 24 | the hole does not stay near the origin of the frame x: its distance grows like S₀^{+1/10}r₀, not S₀^{−1/10}r₀ | GAP, repair seen |
| 2 | section 10 (definition of 𝐗, 𝐏 for N_ν) | "what is left" contains the waves that straddled earlier cuts; they pull its centre away from the hole by ~10² to 10³ S₀^{1/5}r₀ | GAP, same repair |
| 3 | (3d), section 9 (E_few), (11.2) | N_few ≤ S₀^{1/4} is false in Hawking's own state; with κ′ = S₀^{−1/4} the bound for E_few is not o(S₀) | GAP, repair seen |
| 4 | (3b), (1.1), section 9 | "(3b) is (3a), if it holds for all waves"; "its part of 𝒬" | MINOR |
| 5 | section 1 (5), README, changes.md | "(5) follows from R7", "weaker form": shown only for a label that is not used | WORDING |
| 6 | README, changes.md | "needs only assumptions 1, 2, 3 and 5" contradicts the Proposition; "proved" | WORDING |

Objections 1 and 3 have one root. The cuts are at fixed retarded times of the original frame, but the hole is |𝐗| ~ 100 √S₀ r₀ away from the origin. Seen from the hole, every cut is tilted.

---

## Objection 1 (GAP, must be repaired; repair seen): the hole does not stay near the origin of the frame x

**Place.** Section 10, "The hole in the frame x"; section 1, "The frame of the hole" and "How large δ₅ should be"; the last row of the table "All errors"; changes.md, items 19 and 24 (and through them 4, 7, 8).

**Statement that fails.** "𝐗 − (𝐏/M)(u_ν−t) − ∫_t^{u_ν}dt′ 𝐏_rad(t′)/M, where 𝐏_rad(t′) is the momentum of the quanta emitted between t′ and u_ν. … It is a random walk in the momentum. … its root is at most 7 S₀^{−1/10}r₀ … So during the slot the hole is as near to the origin of the frame x as section 1 says."

**Why it fails.** 𝐗 and 𝐏 belong to what is left when all radiation before the *fixed* cut u_ν has gone out. By the text's own formula ("The frame x") a quantum emitted at t_e in the direction 𝐧 arrives at u = t_e − 𝐧·𝐗. So the radiation before the cut consists of the quanta with t_e < u_ν + 𝐧·𝐗, not of those *emitted* before u_ν. On the side towards which the hole is displaced more quanta have gone out before the cut. With the energy flux F = a/M² (isotropic in the frame of the hole)

𝐏 = 𝐏_hole(u_ν) − F𝐗/3 on average, so 𝐗_hole(t) = 𝐗 − (𝐏/M)(u_ν−t) − F𝐗(u_ν−t)/(3M) + (random part of the text).

The third term is systematic. For L = 2S₀^{3/5}r₀ it is at the beginning of the slot D = (8πa/3)(X/√S₀r₀)(L/S₀^{3/5}r₀)(M₀/M)³ S₀^{+1/10}r₀. With the rms displacement of the hole along one axis:

| S_BH/S₀ | 0.5975 | 0.4 | 0.2 | 0.1 | 0.02 |
|---|---|---|---|---|---|
| D in S₀^{+1/10}r₀ | 0.076 | 0.25 | 1.03 | 3.36 | 40.7 |
| text (random part only) in S₀^{−1/10}r₀ | 0.10 | 0.17 | 0.39 | 0.93 | 7.0 |
| systematic part still left at the end of the slot | 3.7 r₀ | 21 r₀ | 131 r₀ | 492 r₀ | 6.5·10³ r₀ |

For S₀ = 10⁷⁷, D is 3.8·10⁶ r₀ at the Page time. Another slot length does not help: D ≪ r₀ needs L ≪ 26 √S₀r₀ (Page time), and fixed cuts need L ≫ |𝐗| ~ 97 √S₀r₀.

**Simulation** (`tilt.py`, M = L = 1, F = 10⁻³, 20000 quanta per slot, 300 runs; position and momentum of what is left from the conservation laws):

| | mean offset at the beginning of the slot | predicted −F\|𝐗\|L/3M |
|---|---|---|
| \|𝐗\| = 0.05, fixed cut | −1.658(13)·10⁻⁵ | −1.667·10⁻⁵ |
| \|𝐗\| = 0.10, fixed cut | −3.352(14)·10⁻⁵ | −3.333·10⁻⁵ |
| \|𝐗\| = 0.05, cut that follows the hole | −0.02(1)·10⁻⁵ | 0 |

The random part agrees with the text's formula (2.4·10⁻⁶).

**Consequence.** In this frame (3a) to (3d) are statements about waves around the wrong point. If the hole is off the origin by D, a quantum with ℓ = 1 around the hole keeps in the frame x only the share 0.29, 0.015, 0.0001 in ℓ = 1 for ωD = 2, 10, 100 (`offset_effect.py`). The rest is spread over ℓ up to about ωD, in channels where N_H is exponentially small and the weight h_α is large.
- *(3b) fails.* Its left side, divided by the main term σL/r_h (that is, as an addition to κ_par), is 0.0009 for D = 0, but 0.008, 0.19, 3.4 and 15 for D = 1, 3, 10 and 30 r_h (`offset_3b.py`: photons, packets of the second line of the table in section 12 with sharp edges, own barrier data, scalar harmonics for the change of the origin). It grows like D ln D. So with the D of the table above the bound says nothing about κ. For still larger S₀ (3d) fails, too.
- *(3a)* fails in the channel ℓ = 2 for D between about 0.1 and 100 r_h (N_slot/N_H = 33, 190, 106 and 11 at ω = 0.5/r_h for D = 1, 3, 10 and 30 r_h). For larger D it holds trivially in every fixed channel, because few quanta are left there.
- *(5)*: the reason that the text gives for δ₅ → 0, a displacement of about S₀^{−1/10}r₀, is gone. (I do not claim that (5) is false: it is a statement about the state only.)

For the claim this means:
- (0.1) stays formally right as a statement conditional on these forms.
- "(3a) to (3d) are not stronger than assumption 3" fails: a hole that obeys assumption 3 and A2 violates (3b) in this frame.
- (0.2) does not follow from the hypotheses of Theorem 9.

Statement 3 of A2 does not help. It is about quanta *emitted* before a time t, not about those that arrive before a fixed u. Reading the label off from the earlier radiation (literal R7) is no way out either: section 10 itself shows that this label misses the hole by at least 31 r₀.

**Repair (also for Objection 2).** Read the label off after a cut that follows the hole and lies later than u_ν in every direction, in two steps:
1. Let 𝐗₀ be the position of what is left after the fixed cut u_ν, for a *single-cut* algebra that contains N_ν (Objection 2). Take a smooth resolution E_c with ∫E_c*E_c = 1 and a width of about S₀^{1/5}r₀. It notes 𝐗₀ ≈ c. Labels with |c| > ξ go into 𝒳.
2. For given c take the cut u = u_ν + 2ξ − 𝐧·c. It is later than u_ν in every direction. Build its algebra N_c from the functions of N_ν and all functions that fit before this cut, so N_c ⊃ N_ν. Let K_x^{(c)} be the coherent-state operators of the text for position and momentum of what is left after N_c.

Then K_{c,x} := K_x^{(c)}E_c commutes with N_ν, ∫∫K_{c,x}*K_{c,x} = 1, and the whole is pure for given (c,x). So (10.3) holds as before and the label still costs nothing. Now the quanta before the cut are those with t_e < u_ν + 2ξ + 𝐧·(𝐗−c). The systematic part becomes F|𝐗−c|(L+4ξ)/(3M) ~ S₀^{−1/5}r₀ → 0 (up to √(ln S₀)), and the random part stays at 7 S₀^{−1/10}r₀ (L is replaced by L+4ξ). A2 of the package names such cuts ("following the hole as in Section 4").
Simulation (`repair.py`): mean −1.1(1.0)·10⁻⁷, rms 3.0·10⁻⁶ (formula 2.9·10⁻⁶). With an error of c of 0.005 L and 0.01 L the rms is 3.5·10⁻⁶ and 5.7·10⁻⁶, as the formula for the remaining systematic part says.
A mere correction of the line (𝐩 → 𝐩 + F𝐲/3) is not enough with the assumptions listed: it needs the flux near the cut with a relative error ≪ S₀^{−1/10}.

**What would settle it.** The new label in sections 1 and 10, the corrected formula for the position of the hole, the corrected paragraph on δ₅, and items 19 and 24 of changes.md ("from what is left after a cut that follows the hole, a little later than the slot").

---

## Objection 2 (GAP, same repair): "what is left" is used with two meanings

**Place.** Section 10, "The label x costs nothing": "(They are defined there on the second factor of 𝓗 = F(u_ν) ⊗ 𝓗_rest(u_ν). The definition is the same for the splitting that belongs to N_ν. Then they commute exactly with N_ν.)" Against section 1: "what is left after the slot, when all radiation before the cut u_ν has gone out".

**Why it fails.** The waves that straddle the earlier cuts u_P, u_1, …, u_{ν−1} are in no 𝓕_ν (section 1, (1)). For the splitting that belongs to N_ν they are part of "what is left", although they went out long ago. Position means centre of energy, and their lever arm is up to 163 S₀r₀. One quantum of energy 0.5/r_h that straddled the cut at u_P shifts the centre by 780 r₀ at S_BH = 0.3 S₀. If only the quanta within ±20 r_h of a cut are counted (`frame_sizes.py`):

| S_BH/S₀ | 0.5 | 0.3 | 0.1 | 0.02 |
|---|---|---|---|---|
| number of such quanta | 0.35 S₀^{2/5} | 0.96 S₀^{2/5} | 1.4 S₀^{2/5} | 1.5 S₀^{2/5} |
| rms shift of the centre | 44 S₀^{1/5}r₀ | 270 S₀^{1/5}r₀ | 851 S₀^{1/5}r₀ | 2126 S₀^{1/5}r₀ |

The text's own bound allows more of them (50 S₀^{7/10}). So the frame x is again not the frame of the hole, with the same consequences as in Objection 1.

**What would settle it.** Define 𝐗 and 𝐏 with a single-cut algebra that *contains* N_ν and the straddling waves (step 1 of the repair above), and say so. This algebra should begin well before the hole forms. Otherwise the quanta near its beginning are part of "what is left", too.

---

## Objection 3 (GAP, repair seen): (3d) is false for the radiation of a slot, and the bound for E_few fails

**Place.** (3d), last part ("the same holds, for all slots together and on average over x, for the quanta with such frequencies in the frames x or with ℓ > ln⁴S₀ there"); section 9 ("In all slots together N_few is at most S₀^{1/4}, by (3d). So … the sum of E_few over all slots is at most 3 S₀^{1/2} ln S₀"); (11.2); the row "waves with ω < 2ω₀, ω > ω₃/2 or ℓ > ln⁴S₀" of the table.

**Why it fails.** N_few is the trace of (1−𝖵)𝐆_x(1−𝖵), and 𝐆_x is restricted to the functions *of the slot*. In the frame x the cut is at ũ = u_ν + 𝐧·𝐲, |𝐲| ~ 100 √S₀r₀. A wave with ℓ = 1, 2, 3 that goes out within |𝐲| of a cut is cut along a circle on the sphere. Its part in the slot has a sharp edge in the angle and therefore the weight 1/(8ℓ₀) in ℓ > ℓ₀, averaged over the time of emission and over m (numerically 0.00597, 0.00305, 0.00154 for ℓ₀ = 20, 40, 80; 1/(8ℓ₀) = 0.00625, 0.00313, 0.00156). So

N_few ≈ (rate)·|𝐲|/(2 ln⁴S₀) = 0.018 (Page time) to 0.33 (S₀/50) times √S₀/ln⁴S₀ per slot, and about 6.7 S₀^{9/10}/ln⁴S₀ in all slots, not ≤ S₀^{1/4}.

With κ′ = S₀^{−1/4} the sum of N′ is about 6.7 S₀^{23/20}/ln⁴S₀. This is larger than S₀ for ln S₀ above about 115 (ln S₀ = 400: ln ΣN′ = 438). So "all error terms are bounded and together o(S₀)" is not shown.

If (3d) is read as a statement about whole quanta, it is true, but it does not bound N_few. If it is read as an assumption about 𝐆_x, Hawking's own state violates it, so it is stronger than assumption 3. This does not depend on Objections 1 and 2, and it also hits the route with literal R7.

*A smaller effect of the same kind (harmless).* The high frequencies fail, too, even for a hole at rest at the origin. In Hawking's stationary state, restricted to the functions of a slot as in Section 3.1, the ends of the slot produce about 10⁻³/(Ω r_h) quanta with ω > Ω (`edge_hf.py`, `edge_hf2.py`: about 7·10⁻⁵ to 10⁻⁴ for Ω = 10/r_h, against 10⁻⁵³ without ends; almost independent of the upper limit of the frequencies). At ω₃/2 this is little for one slot, but in all slots ~S₀^{2/5}/ln²S₀, more than S₀^{1/4} already for ln S₀ ≈ 50. It adds only about S₀^{13/20} to ΣN′.

**Repair.** State (3d) for whole quanta. Bound the number of quanta near the cuts with the average over Δ, exactly as for N_cut, but with the distance 4ξ in the place of ϱ. This gives at most 4.2·10⁴ S₀^{9/10}(ln S₀)^{1/2} in all slots. Choose Δ so that both averages are good up to a factor. Waves farther from the cuts are not changed by the restriction to the slot. So N_few is at most 2S₀^{1/4} plus twice this number, summed over all slots, and this covers the high frequencies, too. With κ′ = S₀^{−1/20} (instead of S₀^{−1/4}) the sum of E_few is then O(S₀^{19/20}(ln S₀)^{3/2}) = o(S₀).
Another way is to take the cut in ℓ out of 𝖵. The waves with large ℓ are then in the second term of (9.3), where they add to (3b) a relative error S₀^{−1/10} times a power of ln S₀, and Lemma D works channel by channel. Only the high frequencies stay in E_few. For them the N_cut of section 10 (distance ϱ, at most about 40 S₀^{7/10}) is enough, also with κ′ = S₀^{−1/4}.
The constant is not affected in either case.

---

## Objection 4 (MINOR): (3a) for all waves, short and long slots, "its part of 𝒬"

- Section 1, (3b): "This is (3a), if it holds for all waves, as the package assumes." For 𝐆_x, restricted to a slot, (3a) cannot hold with one relative error for all waves. Where N_H is exponentially small (large ℓ, large ω), the parts of cut waves (Objection 3) are larger than N_H. The weighted sum in (3b) is still right up to a relative error S₀^{−1/10} times a power of ln S₀, because h grows only like ℓ ln ℓ and like ω. This needs a sentence. For the finitely many channels and the fixed band of the packets (3a) is not affected.
- Section 1, after (1.1): "if this holds in short slots, it holds in long ones, too". This is right only if the frames of the short slots agree with the frame x to much better than r_h, that is, after the repair of Objection 1.
- Section 9, after Lemma D: "let 𝒱 be its part of 𝒬". Because the cut is tilted, 𝒬 is not a direct sum over the channels of the frame x. Use the projections 𝒬_α of 𝒬 on the channels: Tr_𝒬N_H ≤ Σ_α Tr_{𝒬_α}N_H, and the functions in 𝒬_α have the same limits in time. The bound does not change.

## Objection 5 (WORDING): the status of (5)

Section 1 ("(5) follows from R7 and from the causality in assumption 1, as they are worded and used in the package"), section 0 ("a weaker form than in the package"), README ("slightly weaker form"), changes.md l. 5 and l. 192. The derivation given is for a label that is read off from the *earlier* radiation. The proof uses another label, because, as section 10 says, the earlier radiation shows the position only up to at least 31 r₀. For the label that is used, (5) is R7 with another reference point. That δ₅ → 0 there is an estimate, as the text says, not a consequence of R7. So the clause "the form of assumption 5 is not stronger than R7 together with assumption 1" is not shown for the label in use. I consider (5) the physically right form.
*What would settle it:* say in the text, README and changes.md that the result rests on assumption 5 *in the form (5)*, for packets placed relative to the actual position of the hole, and that it follows from literal R7 only for the other label.

## Objection 6 (WORDING): README and changes.md claim more than the text

- README ("The step itself (the bound for one slot) needs assumptions 1, 2, 3 and 5"), changes.md l. 5 ("proved from assumptions 1, 2, 3 and 5") and l. 192 ("needs only assumptions 1, 2, 3 and 5"). The Proposition lists statements 2 and 3 of A2 as well, and they are needed: without them the frame x is not the frame of the hole, and the labels in 𝒳 are not rare.
- "proved" / "closed" in changes.md items 4, 7, 8 and in the new texts for README and issue.md of the package, "bounds every error term … together they are o(S₀)" (items 8, 17, 24), and "only by about S₀^{−1/10}r₀" (items 19, 24) may be used only after the repairs of Objections 1 to 3.
- The README's own verdict (preliminary, "not proved" until round 5 is done) is correct and should stay until then.

---

## Tried to break, and held

- (2.2)–(2.7): derived again; orthonormality also numerically (10⁻¹⁴).
- (3.1): chain rule and purity; the left side does not depend on s, also not with x-dependent frames.
- (3.2): [Wi] opened; ε = δ₅, ε′ = 2δ₅ inserted. All constants are right, also the case δ₅ > ½. The entropies are finite. Direction of the continuity bound checked.
- (3.3): strong subadditivity with parts of R°_p and uncorrelated vacuum oscillators, subadditivity over channels. Right.
- Section 4: commutators of d and c, C ≤ 1+ε′ with (4.5), completeness of the five errors in (4.6), use of (1.3) for all rows in 𝓘∖𝓘₀. Derived again; in an exactly solvable toy hole the c commute with everything that has gone out (10⁻¹⁰).
- Lemma A and (8.2): derived again, with zero eigenvalues that mix f and c; 20000 random cases, no violation (`lemmaA.py`).
- Lemma B, (6.1): factor 2π, both inequalities point the right way, positivity for every t. (6.4): eigenvalue n and cc-element (1−Γ)n.
- (7.1)–(7.4): B dependent on x, p, s; mixed channels; joint concavity in (δ₅, N̄_p).
- Lemma C, (8.3), (8.4): derived again; numerically 0.03146 ≤ 0.0433.
- Toy hole as a whole (`toy.py`, `toy_b.py`; photon ℓ = 1, own barrier data, emission modulated with the periods T, 2.5T, 5T, 10T, random errors of B up to ε₅ = 6·10⁻³): exact fall ≤ bound in all 192 periods. Without modulation the exact fall is 0.996 of the stationary integral, so the constant cannot be improved this way.
- (9.1)–(9.5), Lemma D, except E_few: derived again; discrete model (`sec9.py`): Lemma D 0.03616 ≤ 0.03800.
- (10.3): the concavity is used in the right direction. Any label that commutes with N_ν is free, and incompatible labels of different slots do no harm.
- Section 10, rest: number of slots, weight of 𝒳, (10.4), average over Δ (20 S₀^{7/10}), (10.5), first and last cut, beginning of N(u), short times, 31 r₀ from the uncertainty relation. Right.
- Section 11: (11.1), (11.2) without E_few, order of the limits (parameters fixed, S₀ → ∞, then the parameters), later times, (11.3) (I get 0.442 δS₀, text 0.45). Right.
- Numbers, with an own Regge–Wheeler solver: κ = 0.042545 (photons 0.0441, gravitons 0.0288), σ = 1.8837·10⁻³, S_BH(u_P) = 0.59754 S₀, 163.47 S₀r₀, 0.169 S₀ quanta, 56.0 / 183.4 / 185.2, random recoil 0.100 and 6.97, 44.4; 1.0427 / 1.0438 / 1.0495; κ_par 0.0593, 0.0161, 0.0047, 0.0004; κ_per for P = 10⁵, 10⁶, 10⁷: 0.142, 0.0186, 0.0024 (first line), 0.40, 0.052, 0.0065 (second line, below the text's upper bounds). The README's "less than 0.1 at 10⁶ r_h" holds.
- Sources opened: [Wi] arXiv:1507.07775, [Ru] arXiv:quant-ph/0205064, [HP] arXiv:math/0204049, [WGC] arXiv:quant-ph/0509154, [KGE] arXiv:1505.05586. All say what they are cited for.
- changes.md: all 43 "Old" quotes for proof.md (one of them with an ellipsis, in parts) and those for README and issue.md occur in the package files. I found no other place there that mentions the gap.

Not checked: the author's scripts; the numbers "ε₅ about 10⁻⁵q, δ₅ about 1.5·10⁻⁹q to 4·10⁻⁹q"; the third line and the lines "section 11" of the κ_per table; the README's example 0.97 to 1.03 (compared only with the stored output).

---

## Verdict

The idea and the core of the proof are right. The average over all offsets closes the gap of the first version, assumption 3 fixes exactly the terms that remain, the errors of sections 7 and 8 go to zero in the stated order of limits, and κ = 0.04255 does not change. The claim as written is nevertheless not proved. The frame in which the packets are placed is not the frame of the hole, because the label is read off after a cut at a fixed retarded time (Objection 1) and from a remainder that still contains the waves of earlier cuts (Objection 2). So (3a) to (3d) in that frame are not assumption 3 of the package, (3b) is even false there for a hole that obeys A2, and (0.2) does not follow from the hypotheses of Theorem 9. In addition, one error term, E_few, is not shown to be o(S₀) (Objection 3). None of this is fatal. A label that is read off after a cut that follows the hole, and a count of the quanta near the cuts by the average over Δ that the text already uses, repair all three without any change of the constant. I have checked the first repair by a calculation and a simulation and the second by a calculation, but they are sketches, not a written proof.

Yes, something is left: Objections 1, 2 and 3 have to be repaired in the text (and items 4, 7, 8, 17, 19 and 24 of changes.md and the wording of Objections 5 and 6 adapted) before the claim may be recorded as proved.
