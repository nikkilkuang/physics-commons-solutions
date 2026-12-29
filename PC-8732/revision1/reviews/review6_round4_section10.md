FINAL

# Review 6, round 4: section 10 and the Consequence (0.2) with section 11

Reviewer with a fresh context. Read: the brief, `revision/step4_stationarity.md` (all), and of `prior/package/proof.md` the short proof (II.1), Sections 2, 3.1, 3.2, 4 and 5 (A1–A3, Theorems 1 and 2, "Labels", kinematics), parts of Section 7.4 with Theorem 9, Section 11, Appendix A, the references and about 2 KB of Part I. No other text was opened. In the other folders I saw only file names. The Proposition (0.1) for one slot was taken as given. Own scripts and outputs: `/workspace/scratch/review6/`.

**Result.** One GAP (Objection 1): the labels of different slots do not commute, and the bound for the weight of the exceptional labels is false. As written, the chain does not prove (0.2). I see a short repair. The other objections are MINOR or WORDING. All other steps held.

## The chain, written out

X_ν = (x₀, …, x_ν). R(u₀), …, R(u_ν) stand here for R_X(u₀), …, R_X(u_ν). Averages over the x-labels are not written.

1. S(R(u_P)) ≤ S_{x₀}(R(u_P)) + ln K, because x₀ ∈ N(u_P) and S(Σpρ) ≤ ΣpS(ρ) + H(p).
2. S_{x₀}(R(u_P)) ≤ S_{x₀}(Q₀) + S_{x₀}(R(u₀)) (subadditivity).
3. For ν = 1, …, n_s:
   - S_{X_{ν−1}}(R(u_{ν−1})) ≤ S_{X_ν}(R(u_{ν−1})) + ln K, because x_ν ∈ N_X(u_{ν−1}).
   - S_{X_ν}(R(u_{ν−1})) − S_{X_ν}(Q_ν ⊗ R(u_ν)) = −S_{X_ν}(F_ν|N_X(u_{ν−1})) ≤ Σ_z p_z(−S_{X_ν,z}(F_ν|N_X(u_{ν−1}))), which (0.1) bounds.
   - S_{X_ν}(Q_ν ⊗ R(u_ν)) ≤ S_{X_ν}(Q_ν) + S_{X_ν}(R(u_ν)).
4. S_X(R_X(u_{n_s})) ≤ S_X(Q_{n_s+1}) + S_X(R(u)), and Σ_X p_X S_X(R(u)) ≤ S(R(u)).

The signs and the order of these steps are right. Together they give S(R(u_P)) − S(R(u)) ≤ Σ_ν(0.1) + (n_s+1) ln K + S(𝓛), *plus the contribution of the exceptional labels*. That last part is not o(1).

## Objection 1 (GAP; it must be repaired before (0.2) can be called proved)

**Place.** Section 10, "The first part of the label" and "Exceptional labels". Used again in "The rest Q″" ("never farther than r₀ ln²S₀", "Exceptions have at most the probability S₀^{−3}") and in section 1, "Labels".

**Statement that fails.** "By statements 2 and 3 of A2 their total weight in all slots is at most S₀^{−3} for large S₀."

**Why.**

*(a) The first parts do not commute with each other.* Let 𝒳(t) = −∫^t 𝐏/M dt″, with 𝐏 the momentum of the quanta emitted before t. This is the energy flux at null infinity, smeared with n_a ∫_u^t dt″/M. The free commutators of assumption 1 give, for t < t′,

[𝒳_a(t), 𝒳_b(t′)] = ± i δ_ab · ⅓ ln(M₀/M(t)) · ∫_t^{t′} dt″/M (mean value).

- This is the commutator that the text quotes for the hole itself, times a factor that is 0.086 at the Page time and 0.65 at S₀/50.
- Between u_P and S₀/50 it is 165 r₀², and the largest value for later t is 194 r₀². So ΔΔ′ ≥ 97 r₀², and no state has all x_ν sharp to r₀.
- I checked the formula with one-particle matrices (`commutator_check.py`).
- The text checks only that x_ν commutes with R_X(u_{ν−1}).

*(b) The labels disturb each other, and the disturbance adds up.*
- The text projects on x_ν in every slot and keeps all of them in X. So x_{ν+1} is read in a state that the projections on x₀, …, x_ν have changed. A2 is a statement about Ψ and says nothing about that state.
- z commutes with all x_ν, so the place of the hole is not touched. But the later record 𝒳(t′) is shifted at random by every label.
- For Gaussian instruments of the rms accuracy r₀/√12 (a cell of the size r₀) this is exactly solvable. Every label adds the variance 3(⅓ ln(M₀/M) ∫dt/M)²/r₀² to 𝒳(t′).
- At S₀/50 the rms distance between x_ν and the hole is then about 2400 S₀^{3/8} r₀ per axis, already with the factor frozen at 0.086 (3800 with the true factor). Allowed is ½ r₀ ln S₀. The distance is even larger than the slot length S₀^{1/4} r₀.
- The rms distance reaches ½ r₀ ln S₀ after the fraction 0.005 (ln S₀)^{2/3} S₀^{−1/4} of the slots. This goes to zero for S₀ → ∞. (The text calls z exceptional from r₀ ln S₀ on. That is reached about 1.6 times later.)

*(c) Sharp cells are worse, because a sharp edge gives shifts with a 1/θ² tail.*
- A single label x₀ at u_P already makes the labels near S₀/50 wrong by more than ½ r₀ ln S₀ with a probability of about 210/ln S₀ (for large S₀).
- The expected number of slots in which x_ν and x_{ν−1} differ by at least 3 cells is about 60 to 120 per axis for the whole time, for every S₀. (Per slot I estimate 5β/6π = 0.27β with β = ⅓ ln(M₀/M) ∫_slot dt/M / r₀². The simulation gave 0.14β to 0.26β, `tail_rate.py`.) The text claims a total weight of S₀^{−3}.

*(d) Simulation* (one axis, factor frozen at its smallest value 0.086; `labels_first.py`). Median of the first slot with |x_ν − hole| > ½ r₀ ln S₀:

| S₀ | sharp cells | smooth cells | slots until S₀/50 |
|---|---|---|---|
| 10⁴ | 113 | 521 | 1.6·10⁵ |
| 10⁵ | 293 | 1750 | 9.1·10⁵ |
| 10⁶ | 417 | 8313 | 5.1·10⁶ |
| 10⁷ | 2141 | not run | 2.9·10⁷ |

These are 5 to 9 runs each. The script leaves out jumps of two or more cells; in four runs that keep them (`labels_tail.py`, S₀ = 10⁴, sharp) the first slots are the same. For S₀ = 10⁴ the grid spacing does not matter (varied by a factor of 8 for sharp cells and 4 for smooth ones). For smooth cells a random walk of the kicks alone, without a wave function, gives similar medians: 502, 1848 and 6374 (`first_passage_check.py`).

After that the distance grows fast. In four runs for S₀ = 10⁴ with sharp cells it is between 1.4·10³ and 10⁴ r₀ after 4000 slots (2.5 % of all), where 4.6 r₀ is allowed (`labels_tail.py`).

**What this does to the chain.** If x_ν is exceptional the text takes nothing more from the hole. If z is exceptional it uses only S(F_ν). Both give at best Hawking's rate (factor 1.4847 instead of 1.0425). So the written chain gives the rate 1 + κ only for a fraction of the time that vanishes for S₀ → ∞.

**The other reading of 𝐏, in which the labels commute, does not help.** One could mean by 𝐏 the sum of the momenta of the modes added in each step. These commute. But then the cross terms between modes before and after each cut are missing. I find about 0.012/r_h per cut and axis (`block_momentum.py`), hence an error of the place of about 165 S₀^{3/8} r₀ at the end. (The commutator does not forbid a different definition with commuting labels and an error of a constant times r₀, for example from the numbers of quanta in a fixed set of long smooth packets. That would be enough, too, but I have not worked it out.)

**Origin.** In the package (Theorem 9, "Labels") the label of a slot is forgotten at the end of the slot, so nothing adds up. The problem came in with the cuts that follow the hole, because N_X(u_ν) depends on all earlier labels.

**Repair that I see.**
1. Divide the time from u_P to u into pieces of the length S₀^{0.6} r₀, with cuts v_j at fixed u that do not depend on labels. Apply section 10 to every piece, with v_{j−1} and v_j in the place of u_P and u. At the end of a piece Σp_XS_X(R(v_j)) ≤ S(R(v_j)), so all labels are forgotten and the next piece starts again from Ψ.
2. Note x_ν with smooth cells (operators √χ_c(𝒳) with a smooth partition Σχ_c = 1), not with sharp ones. The state for a given label stays pure and the cost stays ln K.
3. Within a piece the labels then shift 𝒳 by an rms of at most 29 S₀^{−0.225} r₀, which goes to 0. In simulations for S₀ = 10⁵ to 10⁸, at S₀/50 with the full factor 0.65, x_ν never left the allowed distance (172 pieces, `labels_restart2.py`). With sharp cells it did in more than half of the pieces (S₀ = 10⁵ and 10⁶), so point 2 is needed.
4. In the count, 𝒰 has to begin at ũ = v_{j−1} − 3ξ. Otherwise the term (3ω₀/2π)|I| is counted once per piece. The additional radiation between the pieces gives at most 3.5·10⁴ S₀^{0.9} ln^{10.5}S₀ modes, so S(𝓛) stays o(S₀).

**What would settle it.** These changes in the text, with a short proof that the labels of one piece shift 𝒳(t′) by less than r₀ up to a small probability.

## Other objections

**2 (MINOR). Inclusions that are only approximate are used as exact ones.** Places: "N_X(u_ν) is a part of N(u)", and "D ≤ dim 𝒰 − dim(𝒰 ∩ 𝒳)".
- The last subadditivity step needs N(u) = N_X ⊗ B(Q) exactly, with an N(u) that does not depend on X. But the functions in ũ lie in the function space of N(u) only up to negligible errors.
- For the same reason 𝒰 ∩ 𝒳 is in general much too small, because the packets lie in 𝒳 only up to negligible errors. In a small test D is 50 for exact spaces. With errors of 10⁻⁹ it is 175 if all directions are kept, and 50 again if directions with a tiny norm are left out (`count_check.py`). With all directions kept, D is of the order of dim 𝒰 and (10.3) fails.
- Repair: replace the functions by their projections on the function space of N(u), orthonormalise, and leave out the directions of negligible norm, as section 9 does for 𝒬. They go to Q″, where orthogonality to 𝒰 up to negligible errors is enough.

**3 (MINOR). "ũ := u + 𝐧·Y(u)" has the wrong argument.** The slot ν arrives at u = u_ν − 𝐧·Y_ν. For two opposite directions these times differ by 2|Y|, about 10² S₀^{1/4} slot lengths. So no function of u alone goes from Y_{ν−1} to Y_ν "during the slot ν" for all 𝐧. For some directions it would need labels that are not yet noted. Repair: define ũ by u = ũ − 𝐧·Y(ũ). Everything that is said about ũ later is then right.

**4 (MINOR). Statement 3 of A2 is used in a stronger form than it has.** It speaks of the displacement −∫𝐏/M dt. Section 10 needs the place itself to within ½ r₀ ln S₀.
- This is an additional condition on the wave packet of the initial hole. It is false for a packet that is much too narrow or too wide. The text says so in "Why the label has two parts", but not in the Consequence, in section 1 or in the list of assumptions. S₀(δ) depends on this packet, too.
- M in −∫𝐏/M dt must be the mass that the energy of the radiation shows. With Hawking's mean mass the place is wrong by about 56 r₀ (Page time) to 3000 r₀ (S₀/50), rms per axis (`label_integrals.py`). Since this is a constant times r₀, the limit does not change.

**5 (WORDING). x₀.** N(u_P) ends at a fixed u. For emission times within |Y| of u_P it holds only part of the directions. If 𝐏 is the momentum of everything in N(u_P), the place at the cut 0 is wrong by about 40 √(ln S₀) r₀ per axis, and x₁ − x₀ is almost always above 2r₀. Say that 𝐏(t) is used only up to t = u_P − ξ and extrapolated from there.

**6 (WORDING). S(𝓛).** S_X(Q_ν) in its definition must be taken for X = (x₀, …, x_ν), not for all labels. The later labels are read from an algebra that contains Q_ν.

**7 (WORDING). Two numbers are too large; both are harmless upper bounds.**
- 1500 S₀^{−1/10} r₀: this holds if the waves with ω < ω_∗ of the whole evaporation are counted (I get 1489 per axis). Only those after u_P are left out, which gives 411 per axis.
- 3·10⁴ √(ln S₀) r₀: I get 1.6·10³ at the Page time and 1.36·10⁴ at S₀/50.

## Steps that I tried to break and that held

- **Label x_ν, cost.** Right direction. ln K ≤ 2 ln S₀ holds from ln S₀ ≈ 54 on.
- **Label z.** −S(F|N) is convex in the state, so the direction is right and the cost is zero. N_X(u_{ν−1}) and F_ν both end before the surface u + 𝐧·Y_ν = u_ν (margins L − 2r₀ and λ/4 − 2r₀), so z commutes with them. z is not kept, so Objection 1 does not touch it.
- **Order.** Q_ν is split off in the state for X, not for (X, z), as the next step needs.
- **End.** Σp_XS_X(R(u)) ≤ S(R(u)) holds also for labels that do not commute with each other; it is enough that they lie in N(u).
- **N_X(u_ν) inside N(u).** Cut, frequencies and ℓ ≲ ω₃ξ are inside the limits (up to Objection 2).
- **Frame ũ.** The commutators do not change (reparametrisation for each direction). For a step of 2r₀ in one slot and ω_∗L from 10 to 300, the part with negative frequency is below 10⁻⁸ (`frame_check.py`). In a slot the change of the frame shifts packets by less than λ/4, and sections 1 to 9 use only that the packets lie in F_ν.
- **Which waves are counted where.** Q₀, …, Q_{n_s}, Q′, Q″ and the F_ν cover N(u) without N(u_P), each wave once. D ≤ dim 𝒰 − dim(𝒰 ∩ 𝒳) follows by linear algebra for exact spaces.
- **Lemma E.** Derived again. In four numerical cases the number of functions stays below the bound (for example 465 to 477 against 484).
- **Count before (10.3).** The time not covered by packets is 6ξ + L + 2λ(n_s+1); the text allows 8ξ + L + 2λ(n_s+2). The first term is 172 S₀^{15/16}, and the others are smaller from ln S₀ ≈ 82 on.
- **Q″.** The argument with 𝖳 and 𝖳* is right, and the bound 5 S₀^{1/4} ln S₀ follows from (3d), once the labels follow the hole.
- **(3d) against assumption 3.** Not stronger if assumption 3 is read, as in R7, for every frequency and every ℓ. For parts of modes that overlap in time with N(u_P) it is a statement about radiation that the labels have disturbed. That concerns at most about √(S₀ ln S₀) quanta and does no harm.
- **Edges.** u < u_P + 3ξ, the last piece before u, S_BH ≥ S₀/50 and later times are all covered.
- **(11.1), (11.2), E_end.** Derived again; the constants are right.

**Numbers recalculated** (`r6_constants.py`, from the coefficients of Appendix A):

| Text | Own value |
|---|---|
| 185.2 √S₀ r₀ (in ξ) | 185.2 |
| 163.5 S₀r₀; 354 S₀r₀ (bound 360) | 163.5; 353.9 |
| 170 S₀^{3/4} slots | 163.5, enough for ε₃ < 0.038 |
| 0.17 S₀ quanta | 0.169 |
| 24 S₀^{1/5} | 23.9 |
| 13 Planck masses; 26 ln S₀/√S₀ | 12.8; 25.1 |
| 31 r₀; 58 r₀ | 31.6; 57.8 |
| 2000 S₀^{15/16} ln⁹S₀ | right for large S₀ (the count gives at most 1376 S₀^{15/16} ln⁸S₀ modes) |
| ln S₀ ≈ 1220 for 0.01 S₀ | right |
| 1100 \|𝒜\| … | 1020 plus small terms |
| 350 S₀^{3/4} ln S₀ | 340 plus small terms |
| 0.602 | 0.6021; margin 0.0046 S₀ |

## Verdict on (0.2)

As written, (0.2) is not proved. The chain is right in structure, and every inequality for the entropy has the right direction and the right cost. But it needs labels that stay close to the hole in all slots, with exceptions of total weight S₀^{−3}. The first parts of the labels do not commute, noting them slot after slot drives them away from the hole, and for large S₀ practically every sequence of labels is exceptional after a vanishing fraction of the time. I do not call this FATAL. If the labels are forgotten after pieces of the length S₀^{0.6} r₀ and noted with smooth cells, the same chain should give (0.2) with the same κ and an error that is still o(S₀), provided that (0.1) holds. I have estimated and simulated this repair, not proved it.

**Left to repair:** Objection 1 needs a changed construction and a short proof; Objections 2 to 7 need a sentence or two each.
