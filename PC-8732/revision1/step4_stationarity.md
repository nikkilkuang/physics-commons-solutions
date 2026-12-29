# The stationarity step of Step 4 and of Theorem 9, written out

This text replaces, in `proof.md`,
- in Part II.1, Step 4: the paragraphs "One packet" and "The right side is largest for the Gaussian state τ with these mean values" (with the paragraph in brackets after it), and the last paragraph, in brackets, on the mass and the position of the hole;
- in Part II.2, §7.4.4, proof of Theorem 9: the paragraphs "One packet" and "The largest value" (with the paragraph in brackets after it), and the paragraph "Labels".

The comparison of D with the fall of S_BH and the constants stay. The paragraphs on c stay as an explanation; the proof uses the packets c of section 4, with a cut where Γ is small instead of the factor (1 − B*B)^{−1/2}. The changes in `proof.md` that follow from this text are listed, with the old wording, in `revision/changes.md`, and those in Part II also at the head of Part II. *The package*, *Step 4* and *the proof of Theorem 9* mean here the first version of `proof.md`, before these changes. The scripts `checks/…` are in the folder `revision/checks/`.

Units G = ħ = c = k_B = 1. Notation as in the package: r_h = 2M, T_H = 1/(8πM), n = 1/(e^{ω/T_H} − 1), g(x) = (x+1) ln(x+1) − x ln x, r′ = [f, a*] with |r′|² = 1 − Γ, S₀ = 4πM₀², r₀ = 2M₀, u_P the Page time, R(u) the hole at the time u, N(u) the algebra of the radiation before u. New: N_H = Γn (Hawking's mean number of quanta in an outgoing wave). "Section" and "§", Theorems 1, 2 and 9 and Appendix A refer to `proof.md`; "section" with a small letter refers to this text. A list of symbols is at the end.

## 0. What was missing, and what is proved here

Step 4 bounds the fall of the entropy of the hole, when a packet goes out, by S(fX) − S(X). This is a concave function of the state, so its mean over the packets of a slot is at most its value in the mean state. Step 4 then says that in this mean state ⟨f_i*f_j⟩ depends only on the difference of the times, and that assumption 3 therefore fixes it. With packets on *one* lattice in time (spacing T, or periods of length P) this is not true. The mean over the lattice positions makes the second moments invariant only under shifts by multiples of T (or P). In frequency space ⟨f(ω)*f(ω′)⟩ can then still be different from zero for ω − ω′ = 2πk/T, k ≠ 0, and assumption 3 says nothing about these terms. (Only for packets with sharp band edges, one for every time T in a band of the width 2π/T, no such pair of frequencies lies in the band. The text does not say that this is its basis, and such packets decrease only like 1/t, so that they cannot be separated cleanly in time.)

The repair: the fall of the entropy during a slot does not depend on where the lattice begins. So the bound may be averaged over all offsets s of the lattice. The sum over the lattice positions and the average over the offsets are together an integral over *all* translations in time within the slot (up to its ends), not only over those by multiples of T or P. The second moments are positive matrices, and the bound does not decrease when they increase. So this integral may be extended to all times, beyond the ends of the slot. This leaves only the terms with ω = ω′. These are the mean numbers of quanta at every frequency, which assumption 3 gives (section 6).

The order of the argument: sections 1 and 2 state the assumptions and the packets. Section 3 writes the fall of the entropy in one slot as a sum over periods, for every offset, and bounds each term by strong subadditivity with the reflected packets c, which are constructed in section 4. For given second moments this bound is largest for a Gaussian state, and the largest value is concave and monotone in them (section 5). So the average over the periods and offsets can be taken inside, and it fixes the second moments (section 6, the stationarity step). Sections 7 and 8 bound the errors and evaluate the result for long periods, section 9 bounds the waves that are in no period. Section 10 joins the slots, and section 11 takes the limits and finds the constant.

> **Proposition (one slot).** Let [u_{ν−1}, u_ν] be a slot after the Page time, of the length L (section 1), and let assumptions 1, 2, 3 and 5 and statements 2 and 3 of assumption A2 (mass and recoil of the hole) hold in the form of section 1. Then, for every choice of the parameters in section 2 and of the numbers κ₁ > 0, ε > 0 and b = 0, 1, 2, … in the error terms, for every S₀ above a limit that depends only on these parameters and on how fast the errors in the assumptions vanish, and up to terms that are negligible in the sense of section 1,
>
> S(R(u_{ν−1})) − S(R(u_ν)) ≤ (1+ε₃)(1+κ₁) (L/2π) Σ_α∫dω [g(n) − g((1−Γ_α)n)] + (1+ε₃)(L/2π)[(1+κ₁)Ξ₁ + Ξ₂] + (L/T) Σ_{α∈𝒜} err_α + E_end,  (0.1)
>
> with the explicit error terms (7.4), (8.4), (9.4), (9.5) and (10.4), which are collected in section 11. (κ₁, ε and b may be different for every channel. In front of the sums κ₁ is then the largest of its values.)
>
> **Consequence (lower bound of Theorem 9, constant unchanged).** Under the same assumptions, at every time u after the Page time
>
> S(R(u)) ≥ S(R(u_P)) − (1+κ)[S_BH(u_P) − S_BH(u)] − o(S₀),  κ = 0.04255.  (0.2)

The o(S₀) in (0.2) means: for every δ > 0 there is an S₀(δ) such that the error is at most δS₀ for S₀ > S₀(δ). S₀(δ) depends only on δ, on the rates at which the errors in assumptions 3 and 5 vanish, on the numbers θ_d in (1.3), and on the constants in statements 2 and 3 of A2. *Status:* (0.1) and (0.2) are proved here from the assumptions in the form of section 1; the number κ is a numerical quadrature, as before. (A2 is a hypothesis of Theorem 9 already. Step 4 of II.1 used its statement 3 without naming it, when it said that the position is fixed anew only once in every slot. Its statement 2 is needed here for the mass of the hole, on which Hawking's numbers depend, and its statement 3 to place the packets relative to the hole. Assumptions 3 and 5 are used in the form (3a) to (3d) and (5) of section 1, for packets that are placed relative to the hole. (5) says that the radiation has, up to a small error, the state and the second moments that it would have for commutators that are exactly numbers. If the place and the velocity of the hole are read off from the earlier radiation (the package does this with the place), this form is R7 together with causality, with R7 applied during a whole slot, as the package does. The labels that I prefer are read off after the slot. For them (3a), (3b) and (5) are what assumptions 3 and 5 mean for a hole that moves and whose place is known, and they are assumed in this form. The bound is proved for both kinds of labels, see "The labels of the package" in section 10.)

## 1. The assumptions, in the form in which they are used

A *slot* is a piece [u_{ν−1}, u_ν] of retarded time, in the frame in which the hole was formed at rest at the origin. Its length L lies between S₀^{3/5}r₀ and 2S₀^{3/5}r₀ and is the same for all slots (section 10). The cuts u_ν are fixed; they do not follow the hole. (The recoil moves the hole in the course of time by up to ξ := 524 √(ln S₀) √S₀ r₀, section 10. So the slots have to be much longer than ξ. In the package they are shorter.) M is the mass of the hole at the beginning of the slot in Hawking's calculation, r_h = 2M and T_H = 1/(4πr_h). Only times with S_BH(u) ≥ S₀/50 are considered, because (0.2) is trivial at later times (section 11). S₀ is always so large that ln S₀ ≥ 50. So r_h ≥ r₀/√(ln S₀) in all slots, which is used in some of the bounds.

*Labels.* x stands for the position y and the momentum 𝐩 of *the hole after the slot*. They are read off from what is left when all radiation of the slot has gone out, at a time t_ν between u_ν and u_ν + ξ (section 10; there x has one more, rough component, which is needed only for the exact definition). They are noted together, as accurately as the uncertainty relation allows: the position with the spread S₀^{−1/5}r₀ and the momentum with the spread ½S₀^{1/5}/r₀. p_x is the probability of x (a density; sums over x are integrals). The operators with which x is read off act only on what is left after the slot. So they commute with N(u_ν). For given x the whole is again in a pure state Ψ_x. ⟨…⟩_x and S_x are mean values and entropies in this state. This label costs no entropy, and the next slot starts again from the state without labels (section 10).

*The frame of the hole.* Until the time t_ν the hole moves on the line y + (𝐩/M)(t − t_ν), up to the recoil of the quanta that it still emits. The retarded and the advanced time, the partial waves and the packets of the slot are taken in the inertial frame in which this line is at rest at the origin. I call it the frame x. (Its retarded time differs from the original one in this slot by less than 2ξ, section 10. This is much less than the distance λ := S₀^{11/20}r₀ that the packets keep from the cuts. The vacuum is the same in all inertial frames.)

During the slot the hole leaves the origin of the frame x only by a small distance: by at most 8 S₀^{−1/10}r₀ (rms, along one axis) because of the recoil (statement 3 of assumption A2), and by at most 50 S₀^{−1/5}r₀ because of the uncertainty relation and all smaller effects (section 10). Its mass differs from M by at most ln S₀ Planck masses (statement 2 of assumption A2), a fraction of at most 26 ln S₀/√S₀ of M, and during the slot M falls by less than the fraction S₀^{−2/5}. These small differences are counted to the errors ε₃, ε₅ and δ₅ below. ε₃, ε₅ and δ₅ are the largest values of these errors in all slots, and ε₅ also for all x, all offsets and all periods. For δ₅ the mean value over x, offsets and periods is enough. (Labels with |y| > ξ or |𝐩|/M > 15 √(ln S₀/S₀) have a very small total probability. They are left out, section 10.)

*One-particle functions.* α = (spin, ℓ, m, parity) numbers the partial waves ("channels"). f_α(ω) and a_α(ω), ω > 0, are the annihilation operators of the outgoing and of the incoming waves. For a function ψ of the frequency let

f_α(ψ) = ∫dω ψ(ω)* f_α(ω), so that [f_α(ψ), f_α(χ)*] = ⟨ψ, χ⟩ = ∫dω ψ*χ,  and ψ_t(ω) = e^{iωt}ψ(ω).

ψ_t is the packet ψ, shifted to later times by t. The same for a. I leave out α where it is clear.

*Second moments.* For given x the radiation of the slot has the matrix 𝐆_x of second moments, a positive operator on the one-particle functions:

⟨f(ψ)* f(χ)⟩_x = ⟨χ, 𝐆_x ψ⟩ = ∫∫ dω′dω χ(ω′)* 𝐆_x(ω′, ω) ψ(ω).

It is zero on the functions that do not belong to the slot. *Nothing is assumed about 𝐆_x(ω′, ω) for ω′ ≠ ω:* the emission may be modulated in time, and correlated between different frequencies, in any way.

**(1)** *Free fields, causality.* The commutators of the f among themselves and of the a among themselves are the free ones. The slot adds the modes of a Fock space 𝓕_ν: N(u_ν) = N(u_{ν−1}) ⊗ B(𝓕_ν). (Theorem 1 of the package, for several cuts. 𝓕_ν belongs to the interval between the two cuts. I call the one-particle functions of its modes the functions of the slot. They lie in the slot up to negligible errors, and up to such errors every packet that fits into the slot is among them. The few waves that straddle a cut are in none of the 𝓕_ν. They are taken from the hole at the end, section 10. So in sections 0 to 9 N(u_ν) stands for N(u_P) ⊗ B(𝓕_1) ⊗ … ⊗ B(𝓕_ν), and R(u_ν) for what is left when these modes have gone out.) Waves that come in much later than other waves have gone out commute with them. This is used in (5).

**(2)** *Unitarity.* The whole is in a pure state Ψ, and nothing falls in after the hole has formed: a_α(ψ)Ψ = 0 for all waves that come in later. (For the states Ψ_x this is used only in the form (5).)

**(3)** *Hawking's numbers.* The mean number of quanta per mode at the frequency ω, averaged over the slot and over x, is

N_slot(ω) := (2π/L) Σ_x p_x 𝐆_x(ω, ω).  (1.1)

(𝐆_x(ω,ω)dω is the mean number of quanta in the slot with a frequency in dω, and the slot has (L/2π)dω modes with such a frequency, up to a fraction O(λ/L) at its ends. For every packet ψ of the channel, the mean over all its translates is Σ_x p_x (1/L)∫dt ⟨f(ψ_t)*f(ψ_t)⟩_x = ∫dω |ψ|² N_slot, because ∫dt e^{i(ω−ω′)t} = 2πδ(ω−ω′). Translates that stick out of the slot count here with the part that is inside. So N_slot is a mean number of quanta as in R7: "The outgoing waves have Hawking's mean numbers of quanta at every frequency, on average over the packets of the same kind (partial wave, polarisation) in a slot." The slots of the package are shorter. But if this holds in short slots, it holds in long ones, too, because the hole stays near the origin of the frame x during the whole slot.) Assumption 3 is used in the form (3a) to (3d) below, with ε₃ → 0 for S₀ → ∞. It refers to packets that are placed relative to the hole. R7 does not say how the place of the hole is known. In the package the proof of Theorem 9 takes the place that the earlier radiation shows, and here the place is read off after the slot. The two places are not exactly the same, because the hole recoils during the slot, and Hawking's numbers cannot hold exactly relative to both. So for the labels that are used here (3a) and (3b) are not R7 as the package uses it. They are what assumption 3 ("The hole emits on average the numbers of quanta that Hawking found") means for a hole that moves and whose place is known: with the operators K_x of section 10, which read off x, the average over x of ⟨f(ψ)*f(ψ)⟩_x is the mean value of ∫dx K_x*K_x f(ψ)*f(ψ) in the state Ψ, with ψ taken in the frame x, and this is the number of quanta in a packet that is placed relative to the hole. The form is:
- (3a) N_slot(ω) ≤ (1+ε₃) N_H(ω) in the channels and frequencies of the packets (section 2);
- (3b) Σ_α∫dω h̃_α N_slot ≤ (1+ε₃) Σ_α∫dω h̃_α N_H for the waves that the packets leave out, with the weight h̃_α of section 9, 0 ≤ h̃_α ≤ 3 ln S₀ + 1. (This is (3a), if it holds for all waves. The sum on the right is finite, section 11.)
- (3c) S_BH(u_{ν−1}) − S_BH(u_ν) ≥ (1−ε₃) σ L/r_h with σ := (r_h/2π) Σ_α∫dω Γ_α n ω/T_H = 1.884·10⁻³ (the fall of S_BH by the energy of these quanta).
- (3d) (only for what happens near the cuts, and for the labels that are left out, section 10) The radiation holds fewer than S₀ quanta (in Hawking's calculation 0.17 S₀ in the whole evaporation). As long as S_BH ≥ S₀/50, fewer than √S₀ of them go out in any interval of the length √S₀ r₀ (in Hawking's calculation at most 0.0023 √S₀). (This follows if assumption 3 holds in the short slots of the package.) At most S₀^{1/4} quanta have ω < 2ω₀, ω₀ := S₀^{−1/4}/r₀, or ω > ω₃/2, ω₃ := ln²S₀/(4πr₀). (In Hawking's calculation about 24 quanta have ω < 2ω₀, because N_H falls at least like ω³. Much less than one has ω > ω₃/2: N_H falls like e^{−ω/T_H}, and the rest comes only from the two ends of N(u), where its functions are cut off.) The numbers of quanta are meant in the original frame.

(3a) is needed only for the smeared numbers ∫|ψ|²N_slot of packets ψ that are at most about 2P long, where P is the period of section 2.

*The ends of a slot in the frame x.* The cuts are at fixed times of the original frame. In the frame x their time depends on the direction, by up to 2ξ. So a wave with a small ℓ that is cut there has parts in other channels, also with a large ℓ. And because the functions of a slot are cut off at its ends, it has parts at other frequencies, also at high ones. (For Hawking's radiation these are only about 2·10⁻⁴ quanta with ω > 2/r_h in each slot, but their number decreases only slowly with ω and not like e^{−ω/T_H}.) For such parts N_H is practically zero, and (3a) cannot hold for them alone. But all this concerns only the quanta of the slot that go out less than 4ξ from one of its two ends. By (3d) these are fewer than 5000 √(ln S₀) √S₀ (in Hawking's calculation a fraction of at most 8ξ/L of all quanta). The weight in (3b) is at most 3 ln S₀ + 1, and all quanta of the slot together are of the order S₀^{3/5}. So this adds to ε₃, in (3a) and in (3b), only a constant, which depends on the parameters of section 2, times S₀^{−1/10}(ln S₀)^{3/2}. It vanishes for S₀ → ∞. (The small distance of the hole from the origin of the frame x mixes the channels, too. For Hawking's radiation this concerns only a fraction of the order S₀^{−1/5} of the quanta, and if waves of neighbouring ℓ are correlated, a fraction of the order S₀^{−1/10}. This is a part of ε₃, too.)

**(5)** *Reflection (R7).* Take one x, one offset and one period (section 2). Let f_i, i ∈ 𝓘, be all outgoing packets, in all channels of 𝒜, that go out in the slot later than u_{ν−1} + λ/2 and not later than the last packet of the period, "however early" (R7), and φ_i their one-particle functions. Let a_j, j ∈ J, be the incoming packets that are used for this period in section 4, m successive ones in each channel of 𝒜. (All a_j and the last f_i lie within a time P + k₁T, shorter than r_h ln S₀. λ is defined above, the other letters in section 2.)

R7 says that [f_i, a_j] = 0 and that the [f_i, a_j*] are numbers, "up to errors that are o(1) as a matrix" those of the linear wave equation. As an exact statement this can be true only for a hole that stays at one place. A hole at another place reflects the wave a_j into slightly different waves. So the commutators depend on the position of the hole, and this is an operator. No label can turn it into a number for a whole slot: for a hole of the mass M the positions at two times obey [X̂(t), X̂(t+τ)] = iτ/M. The spin of the hole and the gravitational force between the waves have similar effects. So I assume (5) in a form that allows small operators, as a statement about the state of the radiation:

> An *ideal hole* is a Hilbert space 𝓡° with oscillators f_i (i ∈ 𝓘) and a_j (j ∈ J) for which [f_i, a_j] = 0 and [f_i, a_j*] = B_ij are exactly numbers, with
>
> ‖B − B^lin‖ ≤ ε₅ (norm of the matrix, for the a_j of one channel α),  B^lin_ij = ⟨φ_i, r′_α φ_j⟩ for f_i in the same channel, and 0 for f_i in other channels,  (1.2)
>
> |B_ij| ≤ θ_d, if a_j comes in later than f_i goes out by dT ≥ D₀ := ¼ r_h ln S₀.  (1.3)
>
> (5) For every x, s and period there are an ideal hole and a pure state Ψ° ∈ 𝓗₀ ⊗ 𝓡° with a_jΨ° = 0 that describes the radiation up to a small error δ₅ (𝓗₀ is the Hilbert space of N(u_{ν−1}), and Ψ° has a finite mean number of quanta there, so that all entropies below are finite):
> - (5a) the states ρ° and ρ_x that Ψ° and Ψ_x give to N(u_{ν−1}) together with the f_i, i ∈ 𝓘, have at most the trace distance ½‖ρ° − ρ_x‖₁ ≤ δ₅;
> - (5b) |⟨f(χ)*f(χ)⟩° − ⟨f(χ)*f(χ)⟩_x| ≤ δ₅‖χ‖² for all combinations χ of the φ_i, i ∈ 𝓘.
>
> ε₅ → 0 and δ₅ → 0 for S₀ → ∞. (The error δ₅ may be different for every x, s and period. All bounds below are concave functions of it. So in the results δ₅ stands for its mean value. For a single x one can always reach δ₅ ≤ 1. To see this, take independent oscillators a (in the vacuum state) and b, and let f = B^lin a + (1 − B^linB^lin*)^{1/2} b. This is an ideal hole with the numbers B^lin, and with a suitable Gaussian state of the b the f_i have exactly the second moments that they have in Ψ_x. (1 − B^linB^lin* has an inverse, because the packets are finitely many and |r̂| < 1 at almost every frequency.) So labels x for which the hole is not where it should be add at most their probability to this mean value.)

T is the spacing of the packets. The θ_d are numbers that depend only on the parameters of section 2 and decrease faster than every power of d. (For the explicit bounds let ε₅ ≤ 1/5, which is true for large S₀.)

*Comparison with R7.* R7 says that the commutators are numbers. In the proof of Theorem 9 the packets are placed relative to the hole at the beginning of a slot, "as the earlier radiation" shows it, and R7 is applied during the whole slot, also in slots that last "much longer than in Section 6", "because the hole moves in this time only by about S₀^{−1/4}r_h". In the slots of this text the hole leaves the line that the earlier radiation shows (place and velocity) only by about S₀^{−1/10}r₀. If R7 is applied to them in the same way, (5) follows from it and from the causality in assumption 1, with a negligible δ₅. (If one trusts R7 only in shorter slots, with the place read off anew in each, δ₅ is not negligible but still small, see section 10.) With labels of this kind the proof below gives (0.2), too, with an additional error of only O(S₀^{2/5} ln S₀) (section 10, "The labels of the package"). The labels that I use are read off after the slot, from what is left. They cost no entropy, and A2 shows how accurate they are (section 10). But the operators that read them off commute with the a_j only approximately, and R7 says nothing about this. So for these labels (5) does not follow from R7. It is what R7 means for a hole that moves and whose place is known well enough, and δ₅ stands for what cannot be exact then (it is estimated below). (1.2) is the wording of R7. ε₅ need *not* be small compared with Γ. (1.3) is causality: "Waves that come in much later than the radiation has gone out commute with it" (assumption 1), and "If f_j goes out long before a_k comes in, the amplitude is practically zero, by causality" (R7). R7 alone bounds the errors only as a matrix, which is not enough for the many packets that went out earlier (section 11). (1.3) is a bound and not an exact zero, because packets have tails, and because waves of very low frequency are reflected far outside. For the linear wave equation around a fixed hole it holds with θ_d = |r̂_{−d}|, see (2.4). So τ₁ := Σ_{dT≥D₀}θ_d is smaller than every power of 1/ln S₀, but it need not be smaller than a power of 1/S₀. For this reason the numbers B_ij for *all* earlier packets of the slot are kept in (4.1).

*How large δ₅ should be* (an estimate, which the proof does not use). During the slot the hole is away from the origin of the frame x by a distance ŷ of about S₀^{−1/10}r₀. There it emits and reflects waves that are displaced by ŷ. This changes the state of a quantum with ω ~ 1/r₀ by about |ŷ|/r₀. Only the few quanta (about ln S₀ or less) that go out in the period p or less than D₀ before it matter here: the earlier ones have left before the a_j come in, and in Ψ° they may be as they are in Ψ_x. The operators with which x is read off commute with the a_j only approximately: a quantum that is absorbed changes the momentum of what is left by about 1/r₀ and its position at the time t_ν by about S₀^{−2/5}r₀. Both are about the fraction S₀^{−1/5} of the spread with which x is noted, so this changes the state on average over x by about S₀^{−1/5}. The spin and the gravitational force between the waves change the commutators by about S₀^{−1/2} (§7.4.4 of the package). So δ₅ should vanish like S₀^{−1/10}, up to powers of ln S₀. What the proof needs is only δ₅ → 0.

**(A2)** *Mass and recoil of the hole.* To know the mass and the place of the hole, one needs statements 2 and 3 of assumption A2, statement 3 also for short times. A2 says that "energy, momentum and κ̂ of the radiation are distributed in Ψ as in ρ_H", Hawking's state, also between two cuts. Three things that follow from this are used:
- The mass that is left differs from its mean value by at most ln S₀ Planck masses (statement 2: "up to O(√ln S₀) Planck masses").
- The momentum of the quanta that have gone out until a given time is distributed as in Hawking's calculation, as a random walk with one small step for each quantum, and the displacement of the hole follows from it (statement 3). So its variance in a given time is the one that the package computes in Section 5 and Appendix A.
- In every time of S₀^{1/10}r₀ or more the hole sends out less than twice the energy that it sends out on average in Hawking's calculation. (This is statement 3 for short times, because the energy of a quantum is the size of its step. It is said here explicitly, because the list in Section 2 of the package speaks only of a random walk of ~S₀ steps.)

As in the package, the probability of exceptions may be any fixed power of 1/S₀ (S₀^{−4} for all times together is enough here). The hole begins at rest at the origin. The first of the three things is needed because Hawking's numbers and the reflection amplitudes are taken for the mass M of his calculation (the difference is counted to ε₃, ε₅ and δ₅, see above). The other two are needed only for the label x and for the errors that come from the motion of the hole (section 10).

*Negligible errors.* I call a quantity negligible if, for fixed parameters, it is smaller than every power S₀^{−b} when S₀ is large, or if it can be made smaller than any given power by the choice of the number δ in Section 3.1. The packets below are smooth functions of the frequency with a bounded support, so they decrease faster than every power of the time. At the distance λ/4 they are negligible. So a packet of the frame x that lies at least λ/2 away from the ends of the slot is a function of the slot up to a negligible error (section 10). It is replaced by its projection on the functions of the slot, and the packets are orthonormalised with respect to their commutators, which are numbers by (1). So the f_i are exact oscillators, they commute exactly with N(u_{ν−1}), and all entropies refer to exact modes. Negligible errors remain only in the second moments. The number of modes is at most a power of S₀, so by Lemma A(iii) below these errors change the bounds only negligibly, and I do not write them.

## 2. The packets: band, lattice, periods, offsets

*Parameters.* A finite set 𝒜 of channels; a band ω₁ < ω₂; a roll-off η with 0 < η < min(ω₁, W/4), where W := ω₂ − ω₁; a number q with 0 < q < ½ (reflected packets are used only where 1 − |r′|² is above q). They are fixed numbers in units of 1/r_h, the same for all slots, and do not depend on S₀. Until the end of section 11 they do not change.

*Packets.* Let ϑ(x) be a smooth step that does not decrease, 0 for x ≤ 0 and 1 for x ≥ 1, and

w(ω) = sin[(π/2) ϑ((ω−ω₁+η)/2η)] · cos[(π/2) ϑ((ω−ω₂+η)/2η)],  φ(ω) = W^{−1/2} w(ω),  T := 2π/W.  (2.1)

w is smooth, vanishes outside [ω₁−η, ω₂+η], is 1 on [ω₁+η, ω₂−η], and

Σ_k w²(ω+kW) = 1 for every ω (k runs over the integers; at most two terms are different from 0).  (2.2)

The packets of a channel α ∈ 𝒜 are the functions φ_t(ω) = e^{iωt}φ(ω) at the times t = s + iT with integers i: **one packet for every time T = 2π/W, with all frequencies of the band** (for ω₁ = 0.06/r_h, ω₂ = 2.3/r_h this is T = 2.8 r_h). For every offset s they are exactly orthonormal: because e^{ikWT} = 1,

⟨φ_{s+iT}, φ_{s+jT}⟩ = (1/W)∫dω w² e^{iω(j−i)T} = (1/W)∫_{ω₁}^{ω₂}dω Σ_k w²(ω+kW) e^{iω(j−i)T} = δ_ij.  (2.3)

They decrease faster than every power of time. (Packets with sharp band edges would also be orthonormal, but they decrease only like 1/t.) The price is that at the two edges of the band the packets are not complete (section 9).

*Folding.* For a function 𝔪(ω) let 𝔪̂(ω) := Σ_k w²(ω+kW) 𝔪(ω+kW). It has the period W, so 𝔪̂(ω) = Σ_d 𝔪̂_d e^{iωdT}, and as in (2.3)

⟨φ_{s+iT}, 𝔪 φ_{s+jT}⟩ = 𝔪̂_{i−j}, for every s.  (2.4)

I need r̂ (from r′) and N̂ (from N_H). On [ω₁+η, ω₂−η] they are r′ and Γn themselves. Everywhere |r̂| ≤ 1. The matrix of the linear wave equation is B^lin_ij = r̂_{i−j}. r̂ is smooth, so r̂_d decreases faster than every power of d. The projection on all packets with the offset s is

(Π_s ψ)(ω) = w(ω) Σ_k w(ω+kW) e^{−ikWs} ψ(ω+kW).  (2.5)

*Periods and offsets.* Let m := ⌊r_h ln S₀/(4T)⌋ and P := mT ≤ ¼ r_h ln S₀. A *period* consists of m successive packets of every channel in 𝒜. Let t₀ := u_{ν−1} + λ and n_P := ⌊(L−2λ)/P⌋ − 1. For an **offset** 0 ≤ s < P the period p = 1, …, n_P begins at

t_{p,s} := t₀ + (p−1)P + s,  and its packets are φ_i := φ_{t_{p,s}+iT}, i = 1, …, m.  (2.6)

For every s all these packets are orthonormal and lie between u_{ν−1} + λ and u_ν − λ. The ends of the slot that they do not reach are together at most 2λ + 2P long:

L − 2λ − 2P ≤ n_P P ≤ L − 2λ.  (2.7)

The incoming packets a_j := a(φ_j) have the same functions φ_j = φ_{t_{p,s}+jT}, now as functions of the advanced time.

Two whole numbers k₁ and k₂ = 2k₁ ≤ m/4 grow slowly with S₀, for example k₁ = ⌊√m⌋ (for m ≥ 64). The last k₂ packets of a period are treated more simply than the others, and m′ := m − k₂.

## 3. One slot, one offset

Let x and s be given. Let F_p be the system of the packets f_α(φ_i), α ∈ 𝒜, i = 1…m, of the period p, and R_p what is left when the periods 1…p have gone out: R_p is the commutant of N(u_{ν−1}) and F_1, …, F_p. Then R_0 = R(u_{ν−1}) and R_{p−1} = F_p ⊗ R_p. Let G_s consist of the modes of 𝓕_ν that are in none of the periods. They stay in R_p until the end: R_{n_P} = G_s ⊗ R(u_ν). Since everything is reversible, with S(A|B) := S(AB) − S(B),

S_x(R(u_{ν−1})) − S_x(R(u_ν)) = Σ_p S_x(F_p|R_p) + S_x(G_s|R(u_ν)) ≤ Σ_p S_x(F_p|R_p) + S_x(G_s).  (3.1)

**The left side does not depend on s.** (This is the point of the deep review: the sum telescopes for every offset.)

*From the true hole to the ideal hole.* Let 𝓔_p := N(u_{ν−1}) ⊗ B(F_1) ⊗ … ⊗ B(F_{p−1}) be the radiation that has gone out before the period p. Ψ_x is a pure state. So S_x(F_pR_p) = S_x(𝓔_p) and S_x(R_p) = S_x(𝓔_pF_p), and S_x(F_p|R_p) = −S_x(F_p|𝓔_p). In the same way S°(F_p|R°_p) = −S°(F_p|𝓔_p) in the state Ψ° of (5), where R°_p is the commutant of 𝓔_p and F_p on 𝓗₀ ⊗ 𝓡°. By (5a) the two states of 𝓔_pF_p have at most the trace distance δ₅. The conditional entropy S(F_p|𝓔_p) is continuous, with a bound that does not depend on the size of 𝓔_p [Wi, Meta-Lemma 17]. For the m|𝒜| oscillators of F_p, and with the number of quanta in the place of the energy, it gives

S_x(F_p|R_p) ≤ S°(F_p|R°_p) + 8δ₅ m|𝒜| g(2N̄_p/δ₅) + 4g(δ₅),  N̄_p := δ₅ + (m|𝒜|)^{−1} Σ_{f_i∈F_p} ⟨f_i*f_i⟩_x.  (3.2)

(m|𝒜|N̄_p bounds the mean number of quanta of F_p in both states, by (5b). In the notation of [Wi] take ε = δ₅ and ε′ = 2δ₅. Then δ = δ₅/(1+2δ₅) lies between δ₅/2 and δ₅, and 2ε′ + 4δ ≤ 8δ₅. The largest entropy of m|𝒜| oscillators with at most m|𝒜|N̄_p/δ quanta is m|𝒜| g(N̄_p/δ) ≤ m|𝒜| g(2N̄_p/δ₅). With h₂(y) := −y ln y − (1−y) ln(1−y) ≤ g(y) the two other terms are (1+ε′)h₂(ε′/(1+ε′)) = g(2δ₅) ≤ 2g(δ₅) and 2h₂(δ) ≤ 2g(δ₅). For δ₅ = 0 there is no error. For δ₅ > ½ (3.2) is trivial, because in both states |S(F_p|𝓔_p)| ≤ S(F_p) ≤ m|𝒜| g(N̄_p).)

*Strong subadditivity.* S°(F_p|R°_p) can only become larger if R°_p is replaced by a part of it, or by a part of R°_p and of some oscillators in the vacuum state that are correlated with nothing. It also is at most the sum of the same quantities for the parts of F_p. So for any systems C_{pα} of this kind

S°(F_p|R°_p) ≤ Σ_{α∈𝒜} [ S°(F′_{pα}|C_{pα}) + Σ_{i=m′+1}^{m} S°(f_α(φ_i)) ],  (3.3)

where F′_{pα} consists of the packets i = 1…m′ of the channel α. The C_{pα} are now constructed. (The original text does this for each packet with its neighbours X_j. A whole period at once is the same by the chain rule, and it is simpler, because no packet of the period is in the middle.)

## 4. The reflected packets c of the ideal hole

Take one x, s, p, α, and the ideal hole of (5). Its packets a_j, j = 1−k₁, …, m′+k₁, of the channel α act on 𝓡°, so they commute with N(u_{ν−1}). The set 𝓘 of (5) consists of all packets (β, i) of the lattice, β ∈ 𝒜, i ≤ m (counted from the beginning of the period p; i ≤ 0 are earlier packets), that go out later than u_{ν−1} + λ/2. It contains F_1, …, F_p. (The packets before the period p = 1 are in no period; this does not matter.) The *near* ones, with i > −k₁ − ⌈D₀/T⌉, are called 𝓘₀. Let

d_j := a_j − Σ_{i∈𝓘} B_ij* f_i.  (4.1)

Then [d_j, f_i*] = [a_j, f_i*] − B_ij* = 0 and [d_j, f_i] = 0 for i ∈ 𝓘. So **the d_j commute with N(u_{ν−1}) and F_1, …, F_p: they are operators of R°_p**. Moreover [d_j, d_{j′}] = 0 and [d_j, d_{j′}*] = (1 − B*B)_{jj′}, with (B*B)_{jj′} = Σ_i B_ij* B_ij′.

*Cut in Γ.* The original text multiplies by (1 − B*B)^{−1/2}, which is large where Γ is small. Instead let, for ω₁ ≤ ω ≤ ω₂,

y(ω) := ζ(ω) Γ(ω)^{−1/2},  ζ(ω) := ϑ(Γ(ω)/q − 1) ϑ((ω−ω₁)/η − 1) ϑ((ω₂−ω)/η − 1),  (4.2)

and let y be continued with the period W. ζ is 0 where Γ ≤ q, and at a distance ≤ η from the band edges, where the folded functions mix two frequencies. It is 1 where Γ ≥ 2q and ω₁+2η ≤ ω ≤ ω₂−2η. So wherever y is not zero, r̂ = r′ and 1 − |r̂|² = Γ, and everywhere 0 ≤ (1−|r̂|²)^{1/2} y = ζ ≤ 1 and 0 ≤ y ≤ q^{−1/2}. y is smooth and real: y(ω) = Σ_l y_l e^{−iωlT}, and y_l decreases faster than every power of l. Let

e_k := Σ_{|l|≤k₁} y_l d_{k+l}, k = 1…m′;  c_k := (1+ε′)^{−1/2} e_k + Σ_{k′} D_{kk′} v_{k′}.  (4.3)

Here v_1, …, v_{m′} are auxiliary oscillators in the vacuum state, DD* := 1 − C/(1+ε′) with C_{kk′} := [e_k, e_{k′}*], and ε′ is the number in (4.5). This is possible if C ≤ 1 + ε′. Then [c_k, c_{k′}*] = δ_{kk′} and [c_k, c_{k′}] = 0 hold exactly, whatever B is, and the system C_{pα} of these oscillators is of the kind allowed in (3.3).

*Proof of C ≤ 1 + ε′.* For numbers z_1…z_{m′} let z(ω) := Σ_k z_k* e^{iωkT} and γ_j := Σ_k z_k* y_{j−k}* (sum over |j−k| ≤ k₁), so that Σ_j γ_j e^{iωjT} = y_{(k₁)}(ω) z(ω) with y_{(k₁)} = Σ_{|l|≤k₁} y_l* e^{iωlT} (this is y up to the terms with |l| > k₁). Then

Σ_{kk′} z_k C_{kk′} z_{k′}* = ‖γ‖² − ‖Bγ‖².

If B were r̂_{i−j} with *all* rows i, this would be (1/W)∫(1−|r̂|²)|y_{(k₁)}|²|z|²dω ≤ (1+τ_y)² ‖z‖², because (1−|r̂|²)^{1/2} y = ζ ≤ 1 and (1−|r̂|²)^{1/2} ≤ 1. With the tails

τ_y := Σ_{|l|>k₁} |y_l|,  τ_r := Σ_{|d|>k₀} |r̂_d|,  k₀ := min(k₂ − k₁, ⌈D₀/T⌉),  ‖y‖₁ := Σ_l |y_l|,  (4.4)

the rows that are not in 𝓘₀ (i > m, or i ≤ −k₁−⌈D₀/T⌉) contribute at most τ_r²‖γ‖², since for them |i−j| > k₀. The difference between B and B^lin changes ‖Bγ‖² by at most 2ε₅‖γ‖² downwards, and the rows of B in 𝓘 that are not near only increase it. And ‖γ‖ ≤ (q^{−1/2}+τ_y)‖z‖. So C ≤ 1 + ε′ with

ε′ := (1+τ_y)² − 1 + (q^{−1/2}+τ_y)² (τ_r² + 2ε₅). ∎  (4.5)

*Second moments with c.* The a_j and the v_k give zero on Ψ°. Hence each c_k acts on Ψ° like a combination of the f_i. If B were r̂_{i−j} with all rows, and without the cut |l| ≤ k₁, (4.1) and (4.3) would give Σ_l y_l* Σ_i r̂_{i−k−l} φ_i = r̂ y φ_k for this combination. So exactly

c_k Ψ° = −f(r̂ y φ_k + δ_k) Ψ°,  k = 1…m′,  (4.6)

where δ_k is the sum of five errors:
- δ_k¹ = ((1+ε′)^{−1/2} − 1) r̂ y φ_k (normalisation);
- δ_k² = (1+ε′)^{−1/2} r̂ (y_{(k₁)} − y) φ_k (tail of y);
- δ_k³ = −(1+ε′)^{−1/2} Σ_{|l|≤k₁} y_l* Σ_{i∉𝓘₀} r̂_{i−k−l} φ_i (rows that are not near);
- δ_k⁴ = (1+ε′)^{−1/2} Σ_{|l|≤k₁} y_l* Σ_{(β,i)∈𝓘₀} (B − B^lin)_{(β,i),k+l} φ_{β,i} (accuracy of assumption 5);
- δ_k⁵ = (1+ε′)^{−1/2} Σ_{|l|≤k₁} y_l* Σ_{(β,i)∈𝓘∖𝓘₀} B_{(β,i),k+l} φ_{β,i} (commutators with the packets that went out more than D₀ before).

## 5. Three facts about second moments and entropies

Let F and C be systems of finitely many oscillators z_μ, and N the positive matrix N_{μ′μ} = ⟨z_μ* z_{μ′}⟩, with the part N_CC that belongs to C. Let

𝒮(N) := Tr g(N) − Tr g(N_CC).

**Lemma A.**
- (i) For every state with these second moments S(F|C) = S(FC) − S(C) ≤ 𝒮(N).
- (ii) 𝒮 is a concave function of N, it does not decrease when N increases (N ≤ N′ as matrices), and 𝒮(λN) ≤ λ𝒮(N) for λ ≥ 1.
- (iii) 𝒮(N+N′) ≤ 𝒮(N) + Tr g(N′) for positive N′, and Tr g(N′) ≤ d g(Tr N′/d) if N′ acts on d dimensions.

*Proof.* (i) This is the argument of the original text. (That Gaussian states have the largest conditional entropy for given second moments is known; see [WGC] and the paper of Eisert and Wolf quoted there.) Let τ be the Gaussian state with −ln τ = Σ_{μμ′} [ln(1+N^{−1})]_{μμ′} z_μ* z_{μ′} + const. It has the second moments N and the entropy Tr g(N). For every ρ with the same second moments S(τ) − S(ρ) = D(ρ‖τ), and the same holds for C alone with N_CC. The relative entropy of a part is not larger, so S(F|C)_τ − S(F|C)_ρ = D(ρ‖τ) − D(ρ_C‖τ_C) ≥ 0. (Oscillators for which N has the eigenvalue 0 are in the vacuum state in ρ and in τ and can be left out.)
(ii) g(x) = ∫₀¹dϱ ln(1+x/ϱ). So 𝒮(N) = ∫₀¹dϱ [ln det(1+N/ϱ) − ln det(1+N_CC/ϱ)] = ∫₀¹dϱ ln det Σ_ϱ(N), where Σ_ϱ(N) is the Schur complement of the C-part in 1 + N/ϱ. For a vector v of F, ⟨v, Σ_ϱ(N)v⟩ is the minimum over the vectors u of C of ⟨v+u, (1+N/ϱ)(v+u)⟩. This is a minimum of functions that are linear in N and do not decrease with N. So Σ_ϱ(N) is concave and does not decrease, as a matrix, and ln det has the same two properties. The last statement follows from concavity and 𝒮(0) = 0.
(iii) det(1+N+N′) ≤ det(1+N) det(1+N′), because det(1+N+N′)/det(1+N) = det(1+N′^{1/2}(1+N)^{−1}N′^{1/2}) ≤ det(1+N′). And det(1+N_CC+N′_CC) ≥ det(1+N_CC). Insert N/ϱ and N′/ϱ and integrate. The second statement is the concavity of g. ∎

For C = ∅ this says that the entropy of oscillators with the second moments N is at most Tr g(N), and Tr g(N) ≤ Σ_μ g(N_μμ).

## 6. The stationarity step: the average over all offsets

I write ⟨⟨…⟩⟩ for the average over x (with p_x), over the periods p = 1…n_P and over the offsets 0 ≤ s < P (uniformly).

**Lemma B.** Let Z_1, Z_2, … be finitely many fixed one-particle functions with frequencies in the band of the packets, and let N_{μ′μ}(x,t) := ⟨(Z_{μ′})_t, 𝐆_x (Z_μ)_t⟩ be the second moments of these functions, all shifted by the same time t. Then, as matrices,

⟨⟨N(x, t_{p,s})⟩⟩ ≤ (L/n_PP) ∫dω Z_{μ′}(ω)* Z_μ(ω) N_slot(ω) ≤ (1+ε₃)(L/n_PP) ∫dω Z_{μ′}* Z_μ N_H.  (6.1)

*Proof.* When p runs through 1…n_P and s through [0, P), the time t_{p,s} = t₀ + (p−1)P + s runs exactly once through the interval from t₀ to t₀ + n_PP. So

⟨⟨N(x, t_{p,s})⟩⟩ = Σ_x p_x (1/n_PP) ∫_{t₀}^{t₀+n_PP} dt N(x,t).  (6.2)

For every t, N(x,t) is a positive matrix (𝐆_x is positive). So the right side can only become larger if t runs from −∞ to ∞. Then

∫_{−∞}^{∞}dt N_{μ′μ}(x,t) = ∫∫dω′dω Z_{μ′}(ω′)* 𝐆_x(ω′,ω) Z_μ(ω) ∫dt e^{i(ω−ω′)t} = 2π ∫dω Z_{μ′}* Z_μ 𝐆_x(ω,ω).  (6.3)

With (1.1) this is the first inequality. The matrix Z_{μ′}(ω)*Z_μ(ω) is positive for every ω, so (3a) gives the second one. ∎

*What the assumptions fix, and what they need not fix.* In (6.3) all terms 𝐆_x(ω′,ω) with ω′ ≠ ω have dropped out. Assumption 3 is exactly the statement about the terms that remain. Nothing has been assumed about the others. Without the average over s one would have, instead of the integral over t, a sum over t = s + kP. Then Σ_k e^{i(ω−ω′)kP} = (2π/P) Σ_k δ(ω−ω′−2πk/P) leaves also the terms with ω − ω′ = 2πk/P, and these are not fixed by assumption 3. (Example, `checks/check_lattice.py`: if the emission is modulated with the period T of the packets, the bound from one lattice is between 0.97 and 1.03 times the stationary value, depending on s, with the same N_slot. The average over s is below the stationary value.) The inequality in (6.1) goes in the right direction because 𝒮 increases with N. So the ends of the slot, which are missing in (6.2), and the error ε₃ need no two-sided estimate.

*The reference matrix.* Take the 2m′ functions Z_i = e^{iωiT}φ (for the f_i) and Z_{m′+k} = −r̂ y e^{iωkT}φ (for the c_k), i, k = 1…m′, of one channel. By (2.4) the matrix on the right of (6.1) is

N^ref := ∫dω Z_{μ′}* Z_μ N_H = block Toeplitz matrix of m′ × m′ blocks (1/W)∫_{ω₁}^{ω₂}dω e^{iω(j−i)T} 𝖭(ω),
𝖭(ω) = N̂(ω) |v⟩⟨v|,  v = (1, −r̂* y).  (6.4)

It is stationary: it depends only on the difference j − i. Where ζ = 1, N̂ = Γn, r̂ = r′ and y² = 1/Γ. So the only eigenvalue of 𝖭(ω) that is not zero is Γn(1 + (1−Γ)/Γ) = n, and its cc-element is (1−Γ)n. These are the mean values of the original text: a thermal wave b with n quanta, divided by the barrier into f and c.

## 7. The bound for one period, with all errors

For given x, p, s let N° be the matrix of second moments of f_1…f_{m′} and c_1…c_{m′} (one channel) in the state Ψ°. By (4.6) N°_{μ′μ} = ⟨f(Z̃_μ)* f(Z̃_{μ′})⟩° with the functions Z̃_i = (Z_i)_t and Z̃_{m′+k} = (Z_{m′+k})_t − δ_k, where t = t_{p,s}. They are combinations of the φ_i, i ∈ 𝓘. So by (5b), as matrices,

N° ≤ N_{x,p,s} + δ₅ 𝖬,  N_{x,p,s} := ⟨Z̃_{μ′}, 𝐆_x Z̃_μ⟩,  𝖬 := ⟨Z̃_{μ′}, Z̃_μ⟩.

N_{x,p,s} contains the true second moments. And Tr 𝖬 ≤ 2m′/q: the functions Z̃_i have the norm 1, and by (4.1) and (4.3) ‖Z̃_{m′+k}‖² ≤ ‖B‖² Σ_l|y_l|² ≤ (1+ε₅)²/q, because Σ_l|y_l|² = (1/W)∫y²dω ≤ 1/q. (1 + (1+ε₅)²/q ≤ 2/q for q ≤ ½ and ε₅ ≤ 1/5.)

Because of |u+v|² ≤ (1+κ₁)|u|² + (1+1/κ₁)|v|²,

N_{x,p,s} ≤ (1+κ₁) N^Z + (1+1/κ₁) N^δ for every κ₁ > 0,  (7.1)

where N^Z belongs to the functions (Z_μ)_t and N^δ to the δ_k alone. From Lemma A(i), monotonicity (A(ii)) and A(iii), S°(F′_{pα}|C_{pα}) ≤ 𝒮(N°) ≤ 𝒮(N_{x,p,s}) + 2m′ g(δ₅/q). So by concavity, (7.1), A(ii), A(iii) and (6.1)

⟨⟨S°(F′_{pα}|C_{pα})⟩⟩ ≤ (1+κ₁)(1+ε₃)(L/n_PP) 𝒮(N^ref_α) + m′ g((1+1/κ₁) a_α) + 2m′ g(δ₅/q),  (7.2)

with a_α := (1/m′) Σ_k ⟨⟨⟨δ_k, 𝐆_x δ_k⟩⟩⟩, the mean number of quanta in the errors of one c.

*Bound for a_α.* Let N̄_α := (1/W)∫dω w² N_H (mean number of quanta in a packet), N̄_𝒜 := Σ_{α∈𝒜} N̄_α, and c̄_α := (1/W)∫_{ω₁}^{ω₂}dω N̂|r̂|²y² (the same for c). Then

a_α ≤ 5(1+ε₃)(L/n_PP) { (ε′/2)² c̄_α + (τ_y² + ‖y‖₁²τ_r²) N̄_α + [ε₅² (q^{−1/2}+τ_y)² (m+k₁+⌈D₀/T⌉)/m′ + |𝒜|‖y‖₁²τ₁²] N̄_𝒜 }.  (7.3)

*Proof.* |δ¹+…+δ⁵|² ≤ 5Σ|δ^j|². The functions δ_k¹, δ_k², δ_k³ are fixed functions, shifted by t_{p,s}. So (6.1) applies to each of them, and it is enough to bound them at every frequency: |δ_k¹| ≤ (ε′/2)|r̂yφ|, |δ_k²| ≤ τ_y|φ|, |δ_k³| ≤ ‖y‖₁τ_r|φ|. δ_k⁴ and δ_k⁵ contain B, which may be different for every x, p and s. δ_k⁴ = Σ_{i∈𝓘₀} Θ_ik φ_i, where Θ is (1+ε′)^{−1/2}(B − B^lin) times the matrix with the elements y*_{j−k}, |j−k| ≤ k₁. The norm of the latter is at most q^{−1/2}+τ_y, so ‖Θ‖ ≤ ε₅(q^{−1/2}+τ_y). Hence Σ_k⟨δ_k⁴, 𝐆_xδ_k⁴⟩ ≤ ‖Θ‖² Σ_{i∈𝓘₀}⟨φ_i, 𝐆_xφ_i⟩, and (6.1) for the single packets φ_i gives the term with ε₅². In δ_k⁵ the coefficient of φ_{β,i} is at most Σ_l|y_l|θ_{k+l−i}, by (1.3). The sum of these numbers over β and i is at most |𝒜|‖y‖₁τ₁. So by the Schwarz inequality ⟨δ_k⁵, 𝐆_xδ_k⁵⟩ ≤ |𝒜|‖y‖₁τ₁ Σ_{β,i}Σ_l|y_l|θ_{k+l−i}⟨φ_{β,i}, 𝐆_xφ_{β,i}⟩. These coefficients do not depend on x, p and s, and (6.1) for every single φ_{β,i} gives the last term. ∎

The packets i > m′ hold on average at most (1+ε₃)(L/n_PP)N̄_α quanta, by (6.1). In the state Ψ° it may be more by δ₅. So S°(f_α(φ_i)) is on average at most (1+ε₃)(L/n_PP) g(N̄_α) + g(δ₅). In (3.2) the average of N̄_p is at most (1+ε₃)(L/n_PP)N̄_𝒜/|𝒜| + δ₅, and δ₅ g(2N̄_p/δ₅) is a concave function of the pair (δ₅, N̄_p). Insert this and (7.2) into (3.3) and (3.2), and multiply by the number of periods n_P. The result for the sum in (3.1), averaged over x and s, is

avg Σ_p S_x(F_p|R_p) ≤ Σ_{α∈𝒜} { (1+ε₃)(L/P) [ (1+κ₁) 𝒮(N^ref_α) + k₂ g(N̄_α) ] + n_P m′ g((1+1/κ₁)a_α) + (L/T) err₅ },

err₅ := 2g(δ₅/q) + (1+ε₃)[8δ₅ g(2 + 2N̄_𝒜/(|𝒜|δ₅)) + (4/m) g(δ₅)]  (err₅ := 0 for δ₅ = 0).  (7.4)

(Here n_Pm ≤ L/T, 2m′ + k₂ ≤ 2m, and g(λx) ≤ λg(x) for λ ≥ 1.) err₅ → 0 for δ₅ → 0 and fixed parameters.

## 8. From one period to the integral over the frequencies

**Lemma C.** Let n̄_α := (1/W)∫_{ω₁}^{ω₂}dω N̂(1+|r̂|²y²), let 𝖭_d := (1/W)∫_{ω₁}^{ω₂}dω 𝖭(ω)e^{−iωdT} be the Fourier coefficients of 𝖭, and H_b := 2Σ_{d>b}(d−b)‖𝖭_d‖² (sum of the squares of the matrix elements). For every ε > 0 and every whole number b ≥ 0

𝒮(N^ref) ≤ m′ s_∞ + 2m′ g(ε) + 2b n̄_α + H_b/ε,  s_∞ := (1/W)∫_{ω₁}^{ω₂}dω [ g(N̂(1+|r̂|²y²)) − g(N̂|r̂|²y²) ].  (8.1)

*Proof.* Let 𝖠 be the operator on the sequences (over all integers i, the sites) with values in ℂ² that has the matrix elements of (6.4) for all i, j. In frequency space it is the multiplication by 𝖭(ω). Let Π be the projection on the sites 1…m′. Then N^ref = Π𝖠Π. Let e_j be the eigenvectors of N^ref with the eigenvalues μ_j. For x, μ ≥ 0, with g′(μ) = ln(1+1/μ) and ln z ≤ z − 1,

0 ≤ g(μ) + g′(μ)(x−μ) − g(x) = x ln(x/μ) − (1+x) ln((1+x)/(1+μ)) ≤ (x−μ)²/μ.  (8.2)

Take the mean value of (8.2) with the spectral distribution of 𝖠 in the vector e_j. Its mean is ⟨e_j, 𝖠e_j⟩ = μ_j. So g(μ_j) ≤ ⟨e_j, g(𝖠)e_j⟩ + ‖(𝖠−μ_j)e_j‖²/μ_j, and (𝖠−μ_j)e_j = (1−Π)𝖠e_j. Use this for μ_j ≥ ε, and g(μ_j) ≤ g(ε) for the others (at most 2m′):

Tr g(N^ref) ≤ Tr Πg(𝖠)Π + 2m′g(ε) + Σ_{μ_j≥ε} ‖(1−Π)𝖠e_j‖²/μ_j.

The first term is m′(1/W)∫Tr g(𝖭)dω = m′(1/W)∫g(N̂(1+|r̂|²y²))dω. In the last term consider first the 2b sites with a distance ≤ b from the period. The vectors 𝖠^{1/2}e_j/√μ_j are orthonormal, since ⟨e_i, 𝖠e_j⟩ = μ_jδ_ij. So for every vector β, by Bessel's inequality, Σ_j|⟨β, 𝖠e_j⟩|²/μ_j ≤ ⟨β, 𝖠β⟩, and these sites contribute at most 2b n̄_α. The sites farther away contribute at most (1/ε) times the sum of the squares of all matrix elements of 𝖠 between them and the period. A distance d > b occurs at most d − b times on each side. This is H_b/ε. For the c alone the left part of (8.2) gives in the same way Tr g(N^ref_cc) ≥ m′(1/W)∫g(N̂|r̂|²y²)dω. ∎

*The integral.* Let 𝔹_α be the frequencies with |ω−ω₁| < 2η or |ω−ω₂| < 2η, and those between ω₁ and ω₂ with Γ_α < 2q. In the rest of the band ζ = 1, N̂ = Γn, and the integrand of s_∞ is g(n) − g((1−Γ)n). In general g(a+b) − g(b) ≤ g(a), so the integrand is at most g(N̂). At a distance < η from the edges N̂ is a mean of N_H(ω) and N_H(ω±W), so there g(N̂) ≤ g(N_H(ω)) + g(N_H(ω±W)), and otherwise N̂ = N_H. Hence

W s_∞ ≤ ∫dω [g(n) − g((1−Γ_α)n)] + ∫_{𝔹_α}dω g(N_H).  (8.3)

(8.1) and (8.3) in (7.4), with m′ ≤ m, n_PP ≤ L, P = mT and W = 2π/T, give

avg Σ_p S_x(F_p|R_p) ≤ (1+ε₃)(1+κ₁)(L/2π) { Σ_α∫dω [g(n) − g((1−Γ_α)n)] + Ξ₁ } + (L/T) Σ_{α∈𝒜} err_α,  Ξ₁ := Σ_{α∈𝒜}∫_{𝔹_α}dω g(N_H),

err_α := (1+ε₃)(1+κ₁)[2g(ε) + (2b n̄_α + H_b/ε)/m] + g((1+1/κ₁)a_α) + (1+ε₃)(k₂/m) g(N̄_α) + err₅.  (8.4)

ε, b and κ₁ may be chosen for every channel so that err_α is small. In front of the sum κ₁ is then the largest of its values.

## 9. The waves that are in no period

G_s contains all waves of the slot that are in no period: the frequencies and the channels outside the packets, the part of the waves at the two band edges that the packets do not contain, and all waves at the two ends of the slot.

*Division.* By Lemma A(i) with C = ∅, S_x(G_s) ≤ Tr g(𝐆_x restricted to G_s). 𝐆_x is zero on all functions that are orthogonal to the functions of the slot. So one may as well restrict it to *all* functions that are orthogonal to the packets of the periods (on a larger space the ordered eigenvalues are not smaller). These are the other packets of the lattice (projection Π_un) and the functions that are orthogonal to the whole lattice (projection Π_s^⊥ := 1 − Π_s; for channels that are not in 𝒜 Π_s^⊥ = 1).

By subadditivity

S_x(G_s) ≤ Tr g(Π_un 𝐆_x Π_un) + Tr g(Π_s^⊥ 𝐆_x Π_s^⊥).  (9.1)

*The packets at the ends.* Only packets at times between u_{ν−1} − λ and u_ν + λ matter, the others do not overlap with the slot. By (2.7) at most D_un := |𝒜|[(4λ+2P)/T + 1] of them are in no period. Together they hold on average not more than all packets of the slot, (1+ε₃)(L/T)N̄_𝒜 quanta. D oscillators with N quanta have at most the entropy D g(N/D) ≤ D[1 + ln(1+N/D)], and this is concave in N. So this part is on average at most

E_un := D_un [1 + ln(1 + (1+ε₃)L N̄_𝒜/(T D_un))].  (9.2)

(For this part nothing has to be assumed about how many quanta come out just at the ends of a slot.)

*The functions orthogonal to the lattice.* Let N_H⁺ := N_H + S₀^{−3} and h_α(ω) := ln(1 + 1/N_H⁺). (The small number S₀^{−3} is there because of the waves in which Hawking's state has practically no quanta. It makes h_α ≤ ln(1+S₀³) ≤ 3 ln S₀ + 1.) For positive matrices 𝖷 and 𝖧, Tr g(𝖷) ≤ Tr ln(1+𝖧) + Tr 𝖷 ln(1+𝖧^{−1}): this says that the relative entropy of the two Gaussian states is not negative. Take 𝖷 = Π_s^⊥𝐆_xΠ_s^⊥, and for 𝖧 the restriction of N_H⁺ to the space 𝒬 of all functions Π_s^⊥ψ, where ψ is a function of the slot (all channels together). The functions in 𝒬 are orthogonal to all packets of the lattice, their frequencies are at least ω_min := ½S₀^{−1/2}/r₀ (section 10), and in the time of the frame x they lie between u_{ν−1} − λ/4 and u_ν + λ/4, up to negligible errors. (ψ lies between the cuts. The times of the two frames differ by less than λ/16, section 10. Π_s spreads a function in time only by a few T, up to negligible tails.) 𝒬 has fewer than S₀^{5/2} dimensions (section 10). So Tr ln(1+𝖧) ≤ Tr 𝖧 ≤ Tr_𝒬 N_H + S₀^{−1/2}. And ln(1+1/𝖧) ≤ (restriction of h to 𝒬). This is Jensen's inequality for the operator convex function ln(1+1/z) = ∫₀¹dϱ/(z+ϱ) [HP, Theorem 2.1]. (Directly: ⟨ψ, (𝖧+ϱ)^{−1}ψ⟩ is the largest value of 2Re⟨ψ, χ⟩ − ⟨χ, (N_H⁺+ϱ)χ⟩ for χ in 𝒬. It can only become larger if χ may be any function, and then it is ⟨ψ, (N_H⁺+ϱ)^{−1}ψ⟩.) So

Tr g(Π_s^⊥𝐆_xΠ_s^⊥) ≤ Tr_𝒬 N_H + S₀^{−1/2} + Tr 𝐆_x Π_s^⊥ h Π_s^⊥.  (9.3)

For the second term use again the average over the offsets. By (2.5), for every function ψ, at every frequency

(Π_s^⊥ψ)(ω) = (1−w²(ω))ψ(ω) − w(ω)Σ_{k=±1} w(ω+kW)e^{−ikWs}ψ(ω+kW),

and at most one of the last two terms is different from zero. In ∫h|Π_s^⊥ψ|²dω the products of different terms vanish in the average over s. So the average over s of Π_s^⊥hΠ_s^⊥ is the multiplication by

h̃(ω) := (1−w²)² h(ω) + w² Σ_{k=±1} w²(ω+kW) h(ω+kW).  (9.4)

h̃ = h outside the band and in the channels that are not in 𝒜, h̃ = 0 for ω₁+η ≤ ω ≤ ω₂−η, and h̃ ≤ h(ω) + h(ω±W) at the edges. By (2.2) h̃ is nowhere larger than the largest value of h. With (1.1) and (3b), the second term of (9.3) is on average ∫dω h̃ Σ_xp_x𝐆_x(ω,ω) = (L/2π)∫dω h̃N_slot, summed over α at most (1+ε₃)(L/2π)Σ_α∫dω h̃_αN_H.

For the first term I need

**Lemma D.** Let Π_𝒱 be the projection on a space 𝒱 of one-particle functions (of all channels) with frequencies ≥ ω_min that lie, up to negligible errors, in a time interval I with λ ≤ |I| ≤ S₀r₀. Let N ≥ 0 be a bounded function with ∫N dω < ∞, and let N_{(α)} be the operator that multiplies the functions of the channel α by N(ω) and those of all other channels by zero. Then, up to a negligible error and for large S₀, Tr Π_𝒱N_{(α)} ≤ ((|I|+λ)/2π) ∫dω N(ω).

*Proof.* (N has to be bounded so that negligible errors in ψ stay negligible.) "ψ lies in I" means, as in Section 3.1, that the field function F_ψ(u) = (2π)^{−1/2}∫dω ω^{−1/2}ψ(ω)e^{−iωu} is zero outside I, in every channel. Let χ(u) be smooth, 1 on I, and 0 at a distance > λ/4 from I. F_ψ = χF_ψ says that ψ = C_χψ, where C_χ acts in every channel by (C_χψ)(ω) := (2π)^{−1/2}∫dω′ χ̌(ω−ω′)(ω/ω′)^{1/2}ψ(ω′), with the unitary Fourier transform χ̌ of χ. So Π_𝒱 = C_χΠ_𝒱C_χ*, and Π_𝒱 is at most the projection on all functions with frequencies ≥ ω_min. Therefore Tr Π_𝒱N_{(α)} = Tr Π_𝒱C_χ*N_{(α)}C_χ ≤ (1/2π)∫dω N(ω)∫_{ω_min}^∞dω′ |χ̌(ω−ω′)|² ω/ω′. Here ω/ω′ ≤ 1 + |ω−ω′|/ω_min and ∫|χ̌|² = ∫χ²du ≤ |I| + λ/2. For the second term: |χ̌(k)| is at most (|I|+λ/2)/(2π)^{1/2} and at most (2/π)^{1/2}/|k|, and it is negligible for |k| ≥ k_max := S₀^{0.01}/λ. So ∫dk|k||χ̌(k)|² ≤ 2/π + (4/π) ln(k_max(|I|+λ/2)/2), up to a negligible error. This is less than 2 ln S₀ for large S₀, and 2 ln S₀/ω_min = 4 √S₀ ln S₀ r₀ is then smaller than λ/2 = S₀^{11/20}r₀/2. ∎

Let 𝒱 be spanned by all functions in 𝒬 and all packets of the lattice between u_{ν−1}−λ and u_ν+λ. (In every channel of 𝒜 these are at least (L+2λ)/T − 1 packets. They are orthogonal to 𝒬.) All these functions lie between u_{ν−1}−2λ and u_ν+2λ. So the part of Tr_𝒬N_H that belongs to the channel α is at most ((L+5λ)/2π)∫N_H dω − [(L+2λ)/T − 1]N̄_α, where the last term is there only for α in 𝒜, and N̄_α/T = (1/2π)∫w²N_H dω. (If a combination Π_s^⊥ψ, with ψ normalised, has a negligible norm, it is left out of 𝒬. It holds only a negligible number of quanta.)

*Result.* With Ξ₂ := Σ_α∫dω [(1−w_α²) + h̃_α] N_H (w_α = 0 for α not in 𝒜) the average over x and s is

avg S_x(G_s) ≤ (1+ε₃)(L/2π) Ξ₂ + (5λ/2π)Σ_α∫dω N_H + N̄_𝒜 + E_un + S₀^{−1/2}.  (9.5)

(h_α grows with S₀ to the limit ln(1+1/N_H). In Ξ₂ the limit is meant. It is an upper bound that does not depend on S₀.)

## 10. The cuts, the label, and the frame of the hole

*Slots.* Let u be the time in (0.2), with S_BH(u) ≥ S₀/50 and u − u_P ≥ S₀^{3/5}r₀. (For smaller u − u_P see the end of this section.) Let n_s be the largest whole number that is not larger than (u−u_P)/(S₀^{3/5}r₀), L := (u−u_P)/n_s, and u_ν := u_P + νL for ν = 0, …, n_s. So S₀^{3/5}r₀ ≤ L < 2S₀^{3/5}r₀. By (3c) S_BH falls by at least (1−ε₃)σL/r_h in each of them. With S_BH = πr_h² and S_BH(u_P) = 0.5975 S₀ the whole time is at most (1−ε₃)^{−1}(2/3)(0.5975)^{3/2}S₀r₀/σ = 163.5 S₀r₀/(1−ε₃), up to a factor 1 + S₀^{−2/5}, because (3c) contains r_h at the beginning of each slot. So there are

n_s ≤ 170 S₀^{2/5} slots (for large S₀).  (10.1)

*The algebras.* N(u_P) and N(u) are the algebras of Section 3.1, with the limits S₀^{−1/2}/r₀ ≤ ω ≤ 2ω₃ and ℓ ≤ ℓ_max = S₀^{1/2+ε} (ε < 1/5). (With other limits, for example S₀^{−b}/r₀ with b > ½, their entropies change only by O(S₀^{1/4} ln S₀): by (3d) the additional waves hold at most S₀^{1/4} quanta, and their number is a power of S₀.) "For several cuts, the algebras of the intervals between them are constructed in the same way and joined. They commute exactly, because field strengths at different u commute." (Section 3.1) 𝓕_ν is the Fock space for the interval from u_{ν−1} to u_ν, constructed with the same limits, and N_ν := N(u_P) ⊗ B(𝓕_1) ⊗ … ⊗ B(𝓕_ν) is what was called N(u_ν) in sections 0 to 9. All these algebras together have fewer than S₀^{5/2} modes. The frequencies in the frames x are at least ω_min = ½S₀^{−1/2}/r₀, because the frames move slowly. A function that lies in the slot, at a distance of at least λ/8 from its ends, and has frequencies between ω₀ and ω₃ and ℓ ≤ ℓ_max, is a function of the slot up to a negligible error: "a packet of frequency ω fits if its distance from both edges exceeds τ and 1/ω by a factor O(ln S₀)" (Section 3.1; τ ~ 20 r_h).

*An algebra for a single cut around N_ν.* Several times below, the algebra of Section 3.1 for a single cut has to contain N_ν exactly. It is then built as follows. Let δ in Section 3.1 be smaller for N(u_P) and for the slots than for the single cut, by a high power of 1/S₀. (If the single cut is not centred at the origin, its limit for ℓ is taken a little larger.) Then the functions of N_ν lie in the space 𝓚 of the functions for the single cut, up to negligible errors. Take the functions in 𝓚 that are orthogonal to the projections of the functions of N_ν on 𝓚. They commute with N_ν up to negligible numbers, and a negligible change makes this exact. Together with N_ν they generate an algebra that differs only negligibly from the one of Section 3.1. Its entropies, too, differ only negligibly, because they are continuous [Wi].

*The label x.* It has to show where the hole is during the slot, much more accurately than to r₀, and it must not disturb the radiation in N_ν. The position and the momentum of everything that is left after the cut u_ν do not show this accurately enough. The cut is centred at the origin, but the hole may be up to ξ away from it. So some of the quanta that the hole has emitted in the last time 2ξ have not yet crossed the cut, and they belong to what is left. They change its momentum and its centre of energy.

How much energy they have, follows from A2 (section 1, (A2)): "energy, momentum and κ̂ of the radiation are distributed in Ψ as in ρ_H", also between two cuts that follow the hole. (The package uses only three statements that follow from this. Here its statement 3 is used for short times, too: the momentum of all quanta that have been emitted until a given time is a random walk with small steps, one for each quantum, and the energy of a quantum is the size of its step.) In a time t ≥ S₀^{1/10}r₀ the hole emits many quanta in many independent waves, if S₀ is large. So it loses less than twice the mean energy in this time, up to a probability that is smaller than every power of 1/S₀. (In Hawking's calculation this probability is at most e^{−t/(10⁴ r_h)}.) This is then true for all such times together, because it is enough to look at a number of them that is a power of S₀. Let t_r be the time that the hole still lives. In a short time t its mass falls on average by the fraction t/(3t_r).

If the hole is at the place X, seen from the centre of a cut at the time u_ν, the last radiation before the cut has gone out at the time u_ν + |X|. The quanta that are then still under way have been emitted within a time 2|X|. So they are less than 2|X| away from the hole, and, if 2|X| ≥ S₀^{1/10}r₀, they have together less than the energy 4|X|·M/(3t_r). Hence the centre of energy of what is left is less than 8|X|²/(3t_r) away from the hole, and its velocity differs by less than 4|X|/(3t_r) from that of the hole. (If one goes back with this velocity to the time u_ν, the distance is there less than 4|X|²/(3t_r).) For |X| = ξ at S_BH = S₀/50, where t_r = 1.0 S₀r₀, the first number is 8·10⁵ ln S₀ r₀. (With isotropic emission the mean shift of the place is zero at the time u_ν, because ∫dΩ/4π 𝐧(𝐧·X)² = 0. But the velocity differs on average by |X|/(9t_r), towards the centre of the cut, because ∫dΩ/4π 𝐧(𝐧·X) = X/3. So during a slot the line of the centre of energy leaves the hole by |X|L/(9t_r). For the rms value of |X| this is at least 0.06 S₀^{1/10}r₀ already at the Page time, much more than r₀ if S₀ is large.) So one cut is not enough, and x is read off in two steps. The algebras N(u_ν) and 𝓝 that are used for this begin before the hole forms, so early that nothing goes out near their beginning. (In Section 3.1 N(u) begins when the hole forms. A quantum that goes out just then may be left. It would shift the centre of energy by up to about 7·10³ r₀ at late times, because it is so far away.)
1. Let 𝐗₀ be the position (in the sense of Newton and Wigner), at the time u_ν, of what is left when all radiation before the cut u_ν has gone out (Section 3.2 of the package, "Labels"). It is noted roughly. Let h(z) ≥ 0 be a smooth function of three variables with ∫d³z h² = 1 that is zero for |z| > S₀^{1/10}r₀. Then ∫d³y₀ h(𝐗₀−y₀)² = 1.
2. For given y₀ let 𝓝 be the algebra of all radiation that arrives before the time t_ν := u_ν + |y₀| in the frame with the origin y₀, that is, with u + 𝐧·y₀ < u_ν + |y₀|, where 𝐧 is the direction. This is Section 3.1 for the shifted origin. It includes all radiation with u < u_ν. When it has gone out, the hole is left. For large S₀ it is then less than 2S₀^{1/10}r₀ away from y₀, up to a probability smaller than S₀^{−3}. (𝐗₀ is at most S₀^{1/10}r₀ away from y₀ and less than 8·10⁵ ln S₀ r₀ away from the hole, and between the two cuts the hole moves by less than 10⁴ ln S₀ r₀.) So besides the hole only the few quanta are left that it has emitted in the last time 4S₀^{1/10}r₀. (Long waves that straddle the second cut are left, too. But a quantum with the frequency ω is then at most about ln S₀/ω away from the hole and shifts 𝐗 only by about ln S₀/M, less than 50 ln S₀ r₀/S₀. Of the quanta with frequencies below the limit of Section 3.1 Hawking's state has on average only about 1.5/S₀.) Let 𝐗 and 𝐏 be position and momentum of what is left now, at the time t_ν (Sections 3.2 and 5 of the package). I take them as an exact canonical pair, [X_a, P_b] = iδ_ab and [X_a, X_b] = [P_a, P_b] = 0, and the components of 𝐗₀ as commuting, too. (The package defines such operators by mean values in the vacuum of the radiation that has gone out. For them this holds up to corrections of about 1/S₀, which do not matter here.) Let |y,𝐩⟩ be the coherent states of these three degrees of freedom, with the mean values y and 𝐩 and with the spread S₀^{−1/5}r₀ of every component of 𝐗.

The complete label is x = (y₀, y, 𝐩), and it is read off with the operators

K_x := (2π)^{−3/2} |y,𝐩⟩⟨y,𝐩| h(𝐗₀−y₀),  ∫d³y₀d³y d³𝐩 K_x*K_x = 1.

*They commute with N_ν.* N(u_ν) and 𝓝 are built around N_ν, as described above. So N_ν is exactly a part of both algebras. 𝐗₀ commutes with N(u_ν), and 𝐗 and 𝐏 commute with 𝓝.

*The label costs nothing.* Let p_x := ‖K_xΨ‖² and Ψ_x := K_xΨ/p_x^{1/2}. K_x commutes with N_ν. So the state of N_ν is the mixture of its states for given x, with the weights p_x, and for given x the whole is in a pure state. Let R(u_ν) be what is left when the modes of N_ν have gone out. As in (3.2), S(R(u_{ν−1})) − S(R(u_ν)) = −S(𝓕_ν|N_{ν−1}), in the state Ψ and in every state Ψ_x. The conditional entropy is a concave function of the state (this is equivalent to strong subadditivity [Wi]). Therefore

S(R(u_{ν−1})) − S(R(u_ν)) ≤ Σ_x p_x [S_x(R(u_{ν−1})) − S_x(R(u_ν))].  (10.2)

The label is used only in this slot. In the next slot one starts again from Ψ. So it does not matter that the labels of different slots do not commute.

*The frame x.* A quantum that leaves a body on the line y + 𝐯(t−t_ν), 𝐯 = 𝐩/M, at the time t_e in the direction 𝐧 arrives at u = t_e − 𝐧·(y + 𝐯(t_e−t_ν)). So the retarded time ũ of the frame x obeys |ũ − u| ≤ |y| + |𝐯|(L+2ξ) + O(𝐯²L) ≤ 2ξ in the slot, if |y| ≤ ξ and |𝐯| ≤ 15 √(ln S₀/S₀). For large S₀ this is smaller than λ/16. The frequencies in the two frames differ by a fraction of about |𝐯| at most. A packet of the frame x has a fixed ℓ and frequencies below ω₂+η. So it has in the original frame only ℓ smaller than about 2(ω₂+η)ξ, that is √S₀ times a power of ln S₀, up to negligible errors, and it lies within the limits of the algebras. Hence the packets of the frame x that are at least λ/2 away from the ends are functions of the slot, up to negligible errors.

*The hole in the frame x.* Between two quanta the momentum of the hole does not change. At a time t < t_ν it was 𝐏 + 𝐏_rad(t), where 𝐏_rad(t) is the momentum of the quanta emitted between t and t_ν. So at the time t the hole was at

𝐗 − (𝐏/M)(t_ν−t) − ∫_t^{t_ν}dt′ 𝐏_rad(t′)/M.

(By statement 3 of assumption A2 the displacement of the hole comes only from the momentum of the quanta it has emitted. Here this is used backwards from t_ν. Section 5 of the package goes back in the same way: the position at an earlier time "is obtained from the position at the cut by going back with the velocity P/M".) The first two terms are the line of the frame x, up to the spread of x in the coherent state. The spread of 𝐏 is ½S₀^{1/5}/r₀, and this gives at most 50 S₀^{−1/5}r₀. The third term commutes with 𝐗 and 𝐏. It is a random walk in the momentum. In the notation of the package (Section 5 and Appendix A) its variance along one axis is at most (d_P/3)(L+2ξ)³/M⁵, and its root is at most 8 S₀^{−1/10}r₀ for S_BH ≥ S₀/50 (0.10 S₀^{−1/10}r₀ at the Page time) if S₀ is large. (These are mean values over x. K_x commutes with N_ν, so on average over x the radiation of the slot has the same state as in Ψ, to which A2 refers. The quanta that go out between the two cuts are not in N_ν. Step 1 changes their momenta together by much less than S₀^{−1/10}/r₀, which does not matter.) There are also parts of the motion that are not random. The quanta of a hole that moves with the velocity 𝐯 carry on average 𝐯 times their energy away. The mass of the hole is not exactly M, but falls during the slot by up to the fraction 0.67 S₀^{−2/5}. And for given 𝐩 the recoil in the slot has a mean value along 𝐩, because 𝐩 contains it. For all labels that are kept these three effects together shift the place during the slot by less than 60 √(ln S₀) S₀^{−3/10}r₀. The quanta that are still under way at the second cut change 𝐗 by less than 11 S₀^{−4/5}r₀ (the bound above with 2S₀^{1/10}r₀ in the place of |X|). They change the velocity by less than 3 S₀^{−9/10}, and this shifts the place during the slot by less than 6 S₀^{−3/10}r₀. Step 1 changes the momentum by about S₀^{−1/10}/r₀, which is much less than the spread of 𝐏. So during the slot the hole is as near to the origin of the frame x as section 1 says.

*Why x is read off from what is left.* The packets have to be placed relative to the hole much more accurately than to r_h, because assumptions 3 and 5 are used relative to it. The earlier radiation shows the place of the hole, too. Every quantum leaves from the place where the hole is, so the centre of its wave shows this place. One quantum shows a component of this place only up to about 2.6 r_h. But the centres of the waves of different quanta commute with each other and with everything that is left, so many quanta can be used together. An estimate, which the proof does not use: the quanta that go out in a time of about 50 √S₀ r₀ show the place up to about 30 S₀^{−1/4}r₀. (In a longer time the random recoil of the hole matters more than the number of quanta.) The error of the velocity then shifts the place during a slot by less than 15 S₀^{−3/20}r₀, and the random part of the recoil of the quanta that have not yet crossed the cut shifts it by less than 300 (ln S₀)^{1/4} S₀^{−3/20}r₀. For large S₀ this is less than the recoil during the slot. (The recoil of the earlier radiation alone would not be enough. It gives the position only as −∫𝐏_rad/M dt. The difference between this and the position is x̂₀ + p̂₀∫dt/M with the initial position x̂₀ and the total momentum p̂₀, and because of the uncertainty relation its spread along each axis is at least 31 r₀ at the Page time or at the end, for every initial state.) So labels from the earlier radiation are possible, and the next paragraph describes them. I prefer to read off x from what is left, because this costs no entropy, and because A2 alone shows how accurate it is.

*The labels of the package.* The proof of Theorem 9 places the packets relative to the hole as the earlier radiation shows it at the beginning of a slot, and applies R7 during the whole slot. One may take assumptions 3 and 5 literally in this form, for the slots of this text. Then x is the place and the velocity of the hole, read off from all radiation before the cut u_{ν−1}, as just described. (The package reads off the mass and the place. It does not need the velocity, because its slots are shorter. Here the mass is known well enough from statement 2 of A2. This radiation does not contain the quanta that are still under way at the cut. So the reading has to include the recoil that they cause on average.) Let 𝓝′ be the algebra N(u_{ν−1}) of Section 3.1 for this single cut, built around N_{ν−1} as described above. It contains also the waves that straddled earlier cuts. x is read off with operators P_x in 𝓝′, Σ_xP_x*P_x = 1, that have at most K results, where K is a power of S₀. Two things change.
- The P_x belong to the earlier radiation and not to what is left. Let R′ be what is left when 𝓝′ and 𝓕_ν have gone out. It is a part of R(u_ν). So S(R(u_{ν−1})) − S(R(u_ν)) = S(𝓕_ν|R(u_ν)) ≤ S(𝓕_ν|R′) by strong subadditivity. The state of 𝓕_ν and R′ is the mixture of its states for given x, and the entropy of a mixture lies between the mean entropy and the mean entropy plus ln K. So in the place of (10.2)

  S(R(u_{ν−1})) − S(R(u_ν)) ≤ Σ_x p_x [S_x(𝓕_νR′) − S_x(R′)] + ln K.  (10.3)

  For given x the bracket is bounded as in sections 3 to 9, with 𝓝′ in the place of N(u_{ν−1}). This label, too, is used only in one slot, and for the next slot one starts again from Ψ. So all labels together cost at most n_s ln K = O(S₀^{2/5} ln S₀).
- The P_x commute with the packets of the slot, and up to negligible operators with the a_j, which come in at least λ/2 later than the cut u_{ν−1} (causality). So a_jΨ_x = 0. R7 is taken literally here, for given x, for a slot of this length and for packets that are placed relative to this line: the commutators are numbers on the smallest space that contains Ψ_x and that 𝓝′, the f_i, the a_j and their adjoints map into itself. (On the whole Hilbert space they cannot be numbers for all x at once, because a hole at another place reflects a wave differently.) This space is the ideal hole of (5), with Ψ° = Ψ_x, and δ₅ is negligible. (The package uses R7 in the same way: "From now on x is given, and the packets are defined relative to this position.") (If they are numbers only up to the recoil during the slot, δ₅ is not negligible, but it still goes to zero, about like S₀^{−1/10}, as estimated in section 1. This is enough for (0.2).)

Everything else stays as it is. So (0.2) follows also from assumptions 1, 2 and R7 (the form of assumptions 3 and 5 in Theorem 9), applied in this way, together with A2, which bounds the set 𝒳 (below).

*Labels that are left out.* Let 𝒳 be the set of the x with |y₀| > ξ, |y| > ξ or |𝐯| > 15 √(ln S₀/S₀). The hole begins at rest at the origin (its initial position and velocity need not be sharp: it is enough that they have no larger values than √S₀ r₀ and 1/√S₀, up to a probability that is much smaller than S₀^{−3}), and its later displacement is a random walk with an rms value of at most 185.2 √S₀ r₀ along one axis. The rms value of the velocity is at most 5.2/√S₀ along one axis. Both limits, ξ and 15 √(ln S₀/S₀), are more than √(8 ln S₀) times as large, and a random walk goes beyond such a limit only with a probability of about S₀^{−4}. The label x belongs to what is left, that is, to the hole together with the quanta that are still under way at the two cuts. These quanta, the size of the cells h and the spread of the coherent states change y₀ by less than S₀^{1/10}r₀ + 8·10⁵ ln S₀ r₀, y by less than r₀ and 𝐯 by less than S₀^{−3/4}, again up to a probability of at most S₀^{−4}. For large S₀ this is much less than the rms values. So, as in the proof of Theorem 2, the set 𝒳 has at most the probability S₀^{−3}. For x in 𝒳 the bracket in (10.2) is at most S_x(𝓕_ν) (Araki–Lieb). With D < S₀^{5/2} modes, fewer than S₀ quanta on average, and the total weight S₀^{−3} this contributes at most S₀^{−1/2}[1 + ln(1+S₀^{3/2})] < S₀^{−9/20} for each slot. In all averages over x in sections 1 to 9 the set 𝒳 is left out. (All bounds increase with the second moments, so this does no harm.)

*Proof of the Proposition.* For given x (3.1) holds for every offset s, and its left side does not depend on s. Average it over s and over x, insert (8.4) and (9.5), and use (10.2). This is (0.1) with

E_end := (5λ/2π)Σ_α∫dω N_H + N̄_𝒜 + E_un + 2S₀^{−9/20}.  ∎  (10.4)

*The waves that straddle a cut.* N(u) is built around N_{n_s}, as described above: N(u) = N_{n_s} ⊗ B(Q), where the Fock space Q belongs to the functions in 𝓚 that are orthogonal to those of N_{n_s}. (If one wants the same δ for N(u_P) and for N(u), S(N(u_P)) changes at most by the entropy of a few waves at the two ends of N(u_P), which is bounded in the same way as S(Q).) The whole is in a pure state. So by the Araki–Lieb inequality

S(R(u_P)) − S(R(u)) = S(N(u_P)) − S(N(u)) ≤ Σ_ν [S(R(u_{ν−1})) − S(R(u_ν))] + S(Q).  (10.5)

(In the sum R(u_ν) is, as everywhere in this text, what is left when N_ν has gone out, also for ν = n_s. This is not R(u), although u_{n_s} = u, because the waves of Q are still left.)

Let ψ be a normalised function of Q. Let w_∗(ω) be smooth, 0 ≤ w_∗ ≤ 1, with w_∗ = 1 for 2ω₀ ≤ ω ≤ ω₃/2 and w_∗ = 0 for ω ≤ ω₀ and ω ≥ ω₃. Let ϱ := ½√S₀ r₀, and let χ(u) be a smooth function, 0 ≤ χ ≤ 1, that is 0 at a distance ≤ ϱ/2 from every cut and from the beginning of N(u), and 1 at a distance ≥ ϱ. As in the proof of Lemma D, C_χ is the multiplication of the field function F_ψ(u) by χ. Since ω₀ϱ = ½S₀^{1/4} is large, C_χw_∗ψ and w_∗C_χ*C_χw_∗ψ are sums of functions that fit between two neighbouring cuts, or before u_P. So up to negligible errors they are functions of N_{n_s}, and ψ is orthogonal to them. Hence ‖C_χw_∗ψ‖² = ⟨w_∗C_χ*C_χw_∗ψ, ψ⟩ is negligible, and ψ = (1−w_∗)ψ + C_{1−χ}w_∗ψ up to a negligible error. Take the sum over an orthonormal basis of Q. With |u+v|² ≤ 2|u|² + 2|v|², all modes of Q together hold on average at most N_Q ≤ 2N_ω + 2N_cut quanta, up to a negligible number. Here N_ω ≤ S₀^{1/4} is the number of quanta with ω < 2ω₀ or ω > ω₃/2, and N_cut := Tr 𝐆_ΨC_{1−χ}w_∗²C_{1−χ}* counts the quanta that go out at a distance less than ϱ from one of the cuts u_0, …, u_{n_s} or from the beginning of N(u) (𝐆_Ψ are the second moments of N(u) in the state Ψ). These are n_s + 2 intervals of the length √S₀ r₀. By (3d) N_cut ≤ 2(n_s+2)√S₀, where the factor 2 is a margin for the smooth edges of the function 1−χ. Altogether N_Q ≤ 2S₀^{1/4} + 4(n_s+2)√S₀ ≤ 700 S₀^{9/10} for large S₀, and with fewer than S₀^{5/2} modes

S(Q) ≤ N_Q[1 + ln(1+S₀^{5/2}/N_Q)] ≤ 1200 S₀^{9/10} ln S₀.  (10.6)

(D oscillators with N quanta have at most the entropy D g(N/D) ≤ N[1 + ln(1+D/N)].)

*Short times.* If u − u_P < S₀^{3/5}r₀, no slots are needed. As above N(u) = N(u_P) ⊗ B(Q), and by (3d) the modes of Q hold fewer than 10 S₀^{3/5} quanta (those that go out between u_P − ϱ and u, those near the beginning, and those with very small or large frequencies). So S(R(u_P)) − S(R(u)) ≤ S(Q) ≤ 1200 S₀^{9/10} ln S₀ holds, too.

## 11. The sum over all slots, the order of the limits, and the constant

By the definition of κ, (L/2π)Σ_α∫dω [g(n) − g((1−Γ_α)n)] = (1+κ)σL/r_h, and by (3c) σL/r_h ≤ (1−ε₃)^{−1}[S_BH(u_{ν−1}) − S_BH(u_ν)]. So by (10.5) the sum of (0.1) over all slots until the time u is

S(R(u_P)) − S(R(u)) ≤ ((1+ε₃)/(1−ε₃)) [(1+κ)(1+κ₁) + κ_par + κ_per] [S_BH(u_P) − S_BH(u)] + E_tot,  (11.1)

κ_par := ((1+κ₁)Ξ₁ + Ξ₂) r_h/(2πσ),  κ_per := (r_h/σT) Σ_{α∈𝒜} err_α,  E_tot := S(Q) + (sum of E_end over all slots).

κ₁ is here, too, the largest of the values chosen for the channels. κ_par depends only on the parameters 𝒜, ω₁, ω₂, η, q (and κ₁), and κ_per also on P, k₁, ε₅ and δ₅, but not on the slot, because everything is measured in units of r_h.

*First S₀ → ∞ with fixed parameters.*
- E_tot = o(S₀): since 4λ+2P+T ≤ 6λ for large S₀, E_un ≤ 6|𝒜|(λ/T) ln S₀, with λ/r_h ≤ S₀^{11/20}(ln S₀)^{1/2}. (5λ/2π)Σ_α∫dω N_H and N̄_𝒜 are smaller. So with (10.1) and (10.6), for large S₀,

  E_tot ≤ 1100 |𝒜|(r_h/T) S₀^{19/20}(ln S₀)^{3/2} + 1200 S₀^{9/10} ln S₀ + 1.  (11.2)

- κ_per → 0: m = ⌊r_h ln S₀/(4T)⌋ → ∞. Take k₁ = ⌊√m⌋, k₂ = 2k₁, b = ⌊√m⌋, ε = 1/m. r̂, y and 𝖭 are smooth and periodic. So τ_y, τ_r, τ₁ and H_b are smaller than every power of 1/m, and ε′ → 0 because ε₅ → 0 and q is fixed. Hence a_α → 0 by (7.3). With κ₁ = a_α^{1/2} the term g((1+1/κ₁)a_α) = g(a_α + a_α^{1/2}) → 0, and κ₁ → 0. The other terms of err_α, 2g(1/m), 2bn̄_α/m, H_b, (k₂/m)g(N̄_α) and err₅, go to zero, too (err₅ because δ₅ → 0 and q is fixed).
- ε₃ → 0.

So for fixed parameters the entropy of the hole falls at most by (1 + κ + κ_par)[S_BH(u_P) − S_BH(u)] + o(S₀), now with κ₁ = 0 in κ_par.

*Then the parameters.* κ_par can be made as small as one likes: g(N) ≤ N[1 + ln(1+1/N)], and Σ_α∫dω N_H(1+h_α) is finite. So one can choose first 𝒜 and [ω₁, ω₂] so large that the contribution of everything outside to Ξ₂ is small. Then let η → 0 and q → 0. The sets 𝔹_α and the edges, on which h̃ is bounded, shrink to sets of measure zero, because Γ_α > 0 for every ω > 0. ∎

This proves (0.2) as long as S_BH(u) ≥ S₀/50. *Later times.* For S_BH(u) < S₀/50 (0.2) is trivial, because the left side is not negative and the right side is: S(R(u_P)) = S(N(u_P)) ≤ S_rad(u_P) + o(S₀) = 0.5975 S₀ + o(S₀), "because independent thermal modes have the largest entropy for given mean numbers of quanta" (assumption 3; step 2 of the short proof), and (1+κ)[S_BH(u_P) − S_BH(u)] ≥ 1.0425 · (0.5975 − 0.02) S₀ = 0.602 S₀. **The constant is unchanged, κ = 0.04255.**

*Other pairs of times.* That the first time is the Page time was used only in the last paragraph. For any two times u′ < u after the Page time with S_BH(u) ≥ δS₀, where δ > 0 is fixed, the same proof gives

S(R(u)) ≥ S(R(u′)) − (1+κ)[S_BH(u′) − S_BH(u)] − o(S₀).  (11.3)

(S₀/50 is the case δ = 1/50. Another δ changes only numbers such as the 8, 50 and 26 in section 1.) The package uses this in Step 5 ("A check on step 3") and in §7.4.4 ("An upper bound without warm surroundings"), where it goes from a time u after the Page time to the end of the evaporation. For this let the second time be the one with S_BH = δS₀. If no remnant is left, the entropy of the hole is then at most that of the radiation that still comes out, 1.4847 δS₀ + o(S₀). So S(R(u)) ≤ 1.0425 S_BH(u) + 0.45 δS₀ + o(S₀) for every δ > 0, and this is the bound of the package.

*Accuracy of assumption 5.* The numbers B_ij may differ from those of the linear wave equation by ε₅, and the radiation may differ from that of an ideal hole by δ₅. ε₅ enters only in the combination ε₅/q (and smaller ones), δ₅ only in err₅, which depends on δ₅/q. q is fixed before S₀ → ∞. So for (0.2) it is enough that both are o(1), together with causality (1.3) for the packets that went out long before. For ε₅ this is what R7 says ("up to errors that are o(1) as a matrix"). (ε₅ alone would not be enough for them: a slot has about S₀^{3/5} packets, and small commutators with very many of them could add up. (1.3) excludes this.) The errors need not be small compared with Γ at all frequencies: where Γ < 2q the packets c are not used, and this costs only κ_par, which goes to zero with q. For a hole of given size ε₅ and δ₅ have to be small compared with the smallest Γ at which one wants to use the packets c. If one stops at a fixed limit, the result is weaker: 1 + κ becomes 1.0427, 1.0438 and 1.0495 without the c at Γ < 10⁻⁶, 10⁻⁵ and 10⁻⁴ (recomputed here; the same numbers as in the package). Here the limit is 2q, and in (8.3) the first integrand is left out where Γ < 2q. The proof of (8.3) allows this, because the integrand of s_∞ is there at most g(N̂). This, too, uses (5) for packets a_j that contain all frequencies of the band. If one wants to assume (5) only for waves with Γ above the limit, the a_j have to be replaced by packets without the other frequencies. I have not worked this out. For this variant the three numbers are numerical values and not proved bounds.

*All errors.*

| Source | where | bound | in the sum over all slots |
|---|---|---|---|
| ends of the slot in the average over the positions | (6.2) → (6.1) | none needed, 𝒮 increases with N | 0 |
| waves at the ends of a slot, in no period | (9.2), (9.5), (10.4) | E_un ≤ 6\|𝒜\|(λ/T) ln S₀; (5λ/2π)Σ_α∫dω N_H + N̄_𝒜 is smaller | 1100 \|𝒜\|(r_h/T) S₀^{19/20}(ln S₀)^{3/2} |
| waves that straddle a cut between two slots | (10.5), (10.6) | few quanta, (3d) | 1200 S₀^{9/10} ln S₀ |
| cuts that are not at a fixed time in the frame x | (3a), (3b), section 1 | few quanta, (3d), and the weight h̃ is at most 3 ln S₀ + 1 | in ε₃ |
| finite width of the packets in time | sections 1, 2, 10 | smaller than every power of 1/S₀ | negligible |
| assumption 3 | (6.1), (9.5), (3c) | factor (1+ε₃)/(1−ε₃) | O(ε₃S₀) |
| accuracy of assumption 5: the numbers B_ij | (4.5), (7.3) | ε₅/q, (ε₅²/q)N̄_𝒜 in a_α | κ_per·S₀ |
| accuracy of assumption 5: commutators that are not exactly numbers (recoil during a slot, spin, gravitational force) | (3.2), (7.2), (7.4) | err₅ | κ_per·S₀ |
| cut-off tails of r̂ and y | (4.4), (7.3) | τ_y, τ_r | κ_per·S₀ |
| commutators with packets that went out more than D₀ before | (1.3), (7.3) | τ₁ | κ_per·S₀ |
| last k₂ packets of a period | (7.4) | (k₂/m) g(N̄_α) | κ_per·S₀ |
| finite length of a period | (8.1) | 2g(ε) + (2bn̄_α + H_b/ε)/m | κ_per·S₀ |
| band edges, other frequencies and channels, Γ < 2q | (8.4), (9.5) | Ξ₁, Ξ₂ | κ_par·S₀ |
| label x: position and momentum of the hole after the slot, read off from what is left | (10.2) | no cost (concavity) | 0 |
| (label x as in the package, read off from the earlier radiation) | (10.3) | ln K for each slot | O(S₀^{2/5} ln S₀) |
| labels that are left out | section 10 | S₀^{−9/20} | less than 1 |
| motion of the hole relative to the frame x | sections 1, 10 | 8 S₀^{−1/10}r₀ (rms) | in ε₃, ε₅ and δ₅ |
| mass of the hole: difference from M, and fall of M during the slot | section 1 | the fractions 26 ln S₀/√S₀ and S₀^{−2/5} of M | in ε₃, ε₅ and δ₅ |

*Which assumption is used where.*

| Assumption | form | where | what it fixes |
|---|---|---|---|
| 1, free fields | (1) | sections 3, 4 | the hole splits exactly into F_p ⊗ R_p, and the packets are exact oscillators |
| 1, causality | (1.3) | (4.6), (7.3) | commutators with the packets that went out long before are small |
| 2, unitarity | pure state, incoming waves empty | (3.1), (3.2), (4.6) | the hole and the radiation have the same entropy; the second moments with c follow from those of f |
| 3, numbers of quanta | (3a) | Lemma B, (6.1) | the diagonal of the second moments, the only part that is left when the average over the offsets is extended to all times, (6.3) |
| 3, the same for the waves in no packet | (3b) | (9.5) | their entropy |
| 3, number of quanta in all, in an interval of the length √S₀r₀, and in very long and very short waves | (3d) | section 10; (3b) at the ends of a slot | the entropy of the waves that straddle a cut |
| 3, energy | (3c) | (10.1), (11.1) | the fall of S_BH in a slot, and the number of slots |
| 5, reflection | (5), (1.2) | (3.2), section 4, (7.2), (7.3) | the c exist and belong to the hole; which combination of the f they are |
| A2, statements 2 and 3 | (A2): mass and recoil of the hole, which begins at rest at the origin; statement 3 also for short times | sections 1, 10 | the mass of the hole, up to a small fraction; that the hole stays near the origin of the frame x, where the packets are placed; how little is still under way when the label is read off |

## 12. Numbers

For photons and gravitons, with the greybody factors and the reflection amplitudes computed by an own solver (`checks/barrier.py`, `checks/check_constants.py`; units of r_h), and with the step ϑ(x) = 1/(1 + e^{1/x−1/(1−x)}) for 0 < x < 1:

κ = 0.04255, σ = 1.884·10⁻³. κ_par (with κ₁ = 0) for four choices of the parameters:

| ℓ (photons; gravitons) | ω₁, ω₂ | η | q | T | κ_par |
|---|---|---|---|---|---|
| 1–2; 2–3 | 0.1, 2.0 | 0.05 | 10⁻⁴ | 3.31 | 0.059 |
| 1–2; 2–3 | 0.06, 2.3 | 0.04 | 10⁻⁶ | 2.80 | 0.016 |
| 1–3; 2–4 | 0.04, 2.6 | 0.03 | 10⁻⁸ | 2.45 | 0.0047 |
| 1–3; 2–4 | 0.02, 2.8 | 0.015 | 10⁻¹⁰ | 2.26 | 0.0004 |

κ_per from the explicit bounds, with ε₅ = δ₅ = τ₁ = 0 (P in units of r_h, so ln S₀ = 4P/r_h). In the lines "best" k₁, b, ε and κ₁ are chosen for every P from a grid so that the bound is small (upper bounds, not exact minima); the other lines are for the simple choices of section 11 (k₁ = b = ⌊√m⌋, ε = 1/m, κ₁ = a_α^{1/2}). The cost of κ₁ is included.

| q | choice | P = 10⁵ | 10⁶ | 10⁷ | 10⁸ | 10⁹ |
|---|---|---|---|---|---|---|
| 10⁻⁴ (first line above) | best | 0.14 | 0.019 | 0.0024 | 0.0003 | 0.00004 |
| | section 11 | 720 | 13 | 0.096 | 0.010 | 0.0017 |
| 10⁻⁶ (second line) | best | 0.51 | 0.066 | 0.0083 | 0.0010 | 0.00013 |
| | section 11 | 3·10⁴ | 1400 | 8.8 | 0.016 | 0.0031 |
| 10⁻⁸ (third line) | best | 2.9 | 0.28 | 0.036 | 0.0045 | 0.0006 |
| | section 11 | 8·10⁵ | 6·10⁴ | 2600 | 5.0 | 0.0074 |

With the best choice κ_per falls a little more slowly than 1/P. In these examples (P = 10⁶) ε₅ may be about 10⁻⁵ q and δ₅ about 1.5·10⁻⁹ q to 4·10⁻⁹ q if each of them is to add not more than about 0.001. (For gravitons of even parity r′ has, compared with odd parity, the additional phase (c+6iω)/(c−6iω) with c = (ℓ−1)ℓ(ℓ+1)(ℓ+2). It is included and changes none of the digits.)

**These bounds are made for the limit S₀ → ∞ and not for real holes.** P is at most ¼ r_h ln S₀, and for a solar mass this is 44 r_h. There the explicit bounds say nothing. (The bound (11.2), too, is below 0.01 S₀ only for very large S₀: in the second line of the first table for ln S₀ above about 470.) The values of the package for holes of finite size (κ = 0.0432 for a period of 163 r_h, and so on) are numerical values of S(F|C) in the stationary state for one packet basis, without these error terms. They stay numerical, and nothing here proves them.

## 13. Remarks

- *Single packets.* The original text uses S(f_jX_j) − S(X_j) for single packets with their neighbours. The average over the offsets (then 0 ≤ s < T) works there in the same way. I use whole periods, because then no packet needs neighbours on both sides.
- *The constant cannot become smaller by this argument.* In an exactly solvable hole with the real barrier (one channel; n is multiplied by ω²/(ω²+0.15²), so that few quanta have long waves) and stationary emission the fall of the entropy is 0.993 of the bound (L/2π)∫dω[g(n) − g((1−Γ)n)] (`checks/check_toy.py 0 0`). With an emission that is modulated with the period T it is 0.504 of it (`checks/check_toy.py 0 0.6`). (This is the statement of the package that the bound is reached by thermal, uncorrelated waves b.)
- *Known.* That a random shift with a uniform distribution makes the second moments of a periodically modulated process stationary is textbook knowledge of signal theory (an example is eq. (1) of [KGE] and the text after it). It can be used here because the fall of the entropy of the hole does not depend on this shift, as the deep review noted.
- *Commutators that are not numbers.* The package has a remark on commutators that are operators close to numbers (paragraph in brackets in the proof of Theorem 9): it would be enough that a unitary swap of the c's with auxiliary oscillators changes the state of the radiation only by o(1) in the trace norm, because the conditional entropy S(f_j|f_1…f_{j−1}) is continuous. The form (5) of assumption 5 takes the place of this remark, and (3.2) and err₅ work it out, with the same continuity.
- *What is used but not shown here.* Assumptions 1, 2, 3 and 5, and statements 2 and 3 of assumption A2; Theorem 1 of the package (tensor product), from its Sections 3.2 and 5 that the position and the momentum of what is left are observables that commute with the radiation; that these two have the usual commutator, up to negligible corrections (this is implied there, but not said); strong subadditivity and the monotonicity of the relative entropy [Ru, eq. (3) and Theorem 6]; the continuity of the conditional entropy [Wi, Meta-Lemma 17].

*References* (opened for this text)
- [HP] Hansen, Pedersen, *Jensen's Operator Inequality*, arXiv:math/0204049
- [KGE] Kipnis, Goldsmith, Eldar, *The Distortion Rate Function of Cyclostationary Gaussian Processes*, arXiv:1505.05586
- [Ru] Ruskai, *Inequalities for Quantum Entropy: A Review with Conditions for Equality*, arXiv:quant-ph/0205064 (proofs for finite matrices)
- [WGC] Wolf, Giedke, Cirac, *Extremality of Gaussian quantum states*, arXiv:quant-ph/0509154
- [Wi] Winter, *Tight uniform continuity bounds for quantum entropies: conditional entropy, relative entropy distance and energy constraints*, arXiv:1507.07775

Used without checking a source: that strong subadditivity and the monotonicity of the relative entropy hold also for finitely many oscillators with a finite mean number of quanta (infinite matrices), and the Stone–von Neumann theorem (as in the package).

## 14. Symbols

The scales in time, from short to long, and the limits for the frequency:

| symbol | size | meaning |
|---|---|---|
| T, 1/W, 1/η | fixed multiples of r_h; r₀/√(ln S₀) ≤ r_h ≤ r₀ | distance of the packets, inverse width of the band and of the roll-off |
| P, D₀ | P ≤ D₀ = ¼ r_h ln S₀ | period of the packets; time after which (1.3) is used |
| ϱ | ½√S₀ r₀ | distance from a cut within which a wave may straddle it |
| ξ | 524 √(ln S₀) √S₀ r₀ | largest distance of the hole from its original place |
| λ | S₀^{11/20}r₀ | distance of the packets from the ends of a slot |
| L | between S₀^{3/5}r₀ and 2S₀^{3/5}r₀ | length of a slot |
| u − u_P | at most 164 S₀r₀ | time after the Page time, at most 170 S₀^{2/5} slots |
| ω₀, ω₃ | S₀^{−1/4}/r₀, ln²S₀/(4πr₀) | waves outside these limits hold almost no quanta |
| ω_min | ½S₀^{−1/2}/r₀ | smallest frequency of the functions of a slot in the frames x |

The other symbols, in the order of their first use:

| symbol | meaning | where |
|---|---|---|
| ν, u_ν; N(u_ν), R(u_ν) | number of the slot, its end; radiation in the slots until then together with N(u_P), and what is left | 0, 1, 10 |
| x = (y₀, y, 𝐩), p_x, Ψ_x, ⟨…⟩_x, S_x; t_ν | label (rough position, position and momentum of the hole after the slot), its probability, state, mean values and entropies for given x; time at which x is read off | 1, 10 |
| α; f_α(ψ), a_α(ψ); ψ_t | channel; outgoing and incoming wave with the function ψ; ψ shifted in time by t | 1 |
| 𝐆_x(ω′, ω) | second moments of the radiation of the slot | 1 |
| N_H = Γn, N_slot(ω) | mean number of quanta per mode: Hawking's, and the one in the slot | (1.1) |
| ε₃; ε₅, δ₅ | errors in assumption 3; errors in assumption 5 (numbers B_ij; state) | 1 |
| Ψ°, ρ°, ⟨…⟩°, S°, 𝓡° | ideal hole: state, mean values, entropies, Hilbert space | (5) in 1 |
| B_ij, B^lin_ij, θ_d, τ₁ | commutators [f_i, a_j*], those of the linear wave equation, bound for late a_j, sum of these bounds | (1.2), (1.3) |
| 𝓘, 𝓘₀, J | outgoing packets until the end of the period; those of them that are near; incoming packets of the period | 1, 4 |
| 𝒜, ω₁, ω₂, η, q, W, T | parameters: channels, band, roll-off, cut in Γ, width of the band, distance of the packets in time | 2 |
| w, φ, φ_t; r̂, N̂, r̂_d | window, packet; folded functions and their Fourier coefficients | (2.1), (2.4) |
| s, m, P, n_P, t_{p,s} | offset, packets in a period, its length, number of periods, beginning of the period p | (2.6) |
| k₁, k₂, m′, k₀ | ranges of the packets c, m′ = m − k₂ | 2, (4.4) |
| Π_s, Π_un, Π_s^⊥ | projections: on all packets with the offset s, on those in no period, on the functions orthogonal to all packets | (2.5), 9 |
| F_p, R_p, G_s, 𝓔_p, C_{pα} | packets of a period, what is left after them, waves of the slot in no period, radiation before the period, packets c | 3 |
| d_j, e_k, c_k, v_k; y(ω), ζ, ε′ | steps from a_j to the c_k; auxiliary oscillators; cut in Γ; normalisation error | 4 |
| τ_y, τ_r, ‖y‖₁; δ_k | tails and size of the cut-off; error of c_k as a combination of the f | (4.4), (4.6) |
| 𝒮(N) | Tr g(N) − Tr g(N_CC), the largest S(F\|C) for the second moments N | 5 |
| ⟨⟨…⟩⟩, N^ref, 𝖭(ω) | average over x, periods and offsets; stationary second moments; their value at one frequency | 6 |
| Z_μ, Z̃_μ; N°, N_{x,p,s}, 𝖬; N^Z, N^δ | functions that belong to the f_i and the c_k, without and with the errors δ_k; second moments of the f_i and c_k in the state Ψ°, the same with 𝐆_x, scalar products of the functions Z̃_μ; the two parts of N_{x,p,s}, without errors and of the errors alone | 6, 7 |
| κ₁, a_α, N̄_α, N̄_𝒜, c̄_α, n̄_α | split of the errors, quanta in the errors of a c, mean numbers of quanta in a packet | 7, 8 |
| ε, b, H_b, s_∞, 𝔹_α | parameters and quantities of Lemma C; frequencies without c | 8 |
| N_H⁺, h_α, h̃_α; 𝒬; 𝒱, Π_𝒱, N_{(α)} | N_H + S₀^{−3}, ln(1 + 1/N_H⁺), its average; space of the functions of the slot without the packets; space of functions in Lemma D, the projection on it, N as an operator in the channel α alone | 9 |
| err_α, err₅, Ξ₁, Ξ₂, E_un, E_end, E_tot, κ_par, κ_per | error terms | (7.4), (8.4), (9.2), (9.5), (10.4), (11.1) |
| n_s; 𝓕_ν, N_ν; 𝓚, Q, N_Q, N_ω, N_cut; w_∗ | number of slots; Fock space of a slot, algebra of the radiation in the slots; functions of the algebra for a single cut, waves of N(u) in no slot, the number of quanta in them and its two parts; cut-off at ω₀ and ω₃ | 10 |
| K_x, 𝐗₀, h, 𝓝, 𝐗, 𝐏; ũ, 𝐧; 𝒳 | operators with which x is read off; position of what is left after the cut u_ν, cells for it, radiation before the cut centred at y₀, position and momentum of what is left then; retarded time of the frame x, direction; labels that are left out | 10 |
| P_x, K; 𝓝′, R′ | the same for labels that are read off from the earlier radiation: operators, number of their results; all radiation before the slot, what is left when it and the slot have gone out | 10 |
