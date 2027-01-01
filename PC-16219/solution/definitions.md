# Definitions, theorem numbers, and what had to be proved

This page lists the definitions that the problem refers to, with their numbers in the sources, and says where each point is settled in `solution.md`. The theorem numbers of Luk–Oh (LO, arXiv:1402.2984) were recovered from the LaTeX source of the arXiv version (`code/number_theorems.py` in the main directory; it needs this source). KU is Kehle–Unger, arXiv:2402.10190.

## Equations and notation

Metric -Ω²du dv+r²dS², centre Γ={r=0}={u=v}. LO and `solution.md` use the same λ=∂\_v r, ν=∂\_u r, μ=2m/r. In `solution.md` also f=1-μ=-4λν/Ω², α=∂\_v(rφ)/λ, β=∂\_u(rφ)/ν, γ=-ν/f.

- ∂\_uλ=∂\_vν=μλν/(fr)
- 2ν∂\_u m=f r²(∂\_uφ)², 2λ∂\_v m=f r²(∂\_vφ)²
- ∂\_u∂\_v(rφ)=μλνφ/(fr)

## The problem

| Term | Source | Content |
|---|---|---|
| Interpolating family, critical parameter, critical solution | KU, Definition 1.2 | A continuous family with Ψ_0 future complete and Ψ_1 forming a black hole. λ_∗=sup{λ: Ψ_λ has a future causally geodesically complete development}. The critical solution is the development of the data at λ_∗. |
| Topology | KU, Remark 1.1 | Left open. C^∞ convergence on compact sets is called "inadequate for addressing asymptotic stability questions". |
| The open problem | KU, Remark 1.4 | The critical solution is no black hole (Christodoulou) and does not scatter in BV (LO). There remain a first singularity along the centre that is not hidden behind an event horizon, or a complete solution that "blows up at infinity". "Ruling out this latter case is an interesting open problem." |
| Alternatives (a), (b) | problem statement | (a) is the first of these two cases, (b) the second. |

## Definitions of Luk–Oh

- **Definitions 2.1, 2.2.** BV solutions and C¹ solutions. The conditions of Definition 2.1, to which supplement_bv.md refers by number, are in short, on every compact domain of dependence: (1) -ν and λ^{-1} are bounded above; (2) λ on cones and ν on ingoing rays have uniformly bounded variation; (3) λ+ν→0 at Γ along cones; (4) φ is absolutely continuous on cones and on ingoing rays, with uniformly bounded variation (supplement_bv.md reads this without the end points on Γ); (5) near a point (a,a) of Γ the variation of φ tends to 0 on short cones and rays in {v<a}, and on short cones and rays in {u>a} (four limits; nothing is said about u<a<v); (6) ∂\_v(rφ) on cones and ∂\_u(rφ) on ingoing rays have uniformly bounded variation; (7) ∂\_v(rφ)+∂\_u(rφ)→0 at Γ along cones. C¹ data give C¹ solutions (Remark 2.3).
- **Definition 2.4 (local BV scattering).**
  1. Every ingoing radial null geodesic ends on Γ, every outgoing one is future complete, and the domain is {u∈[1,∞), v∈[u,∞)}. This is **hypothesis (i)** of `solution.md`.
  2. The final Bondi mass is zero.
  3. For some R>0, ∫|∂\_v²(rφ)|dv→0 and ∫|∂\_v log λ|dv→0 over C_u∩{r≤R}, as u→∞.
- **Remark 2.6.** For regular asymptotically flat solutions, (1) and (2) together are equivalent to future causal geodesic completeness.
- **Definition 2.9 (asymptotic flatness of order ω'>1).** In C¹: (1+r)^{ω'}|∂\_v(rφ)| and (1+r)^{ω'+1}|∂\_v²(rφ)| are bounded on C_1. `solution.md` needs only ω'>½.
- **Definition 3.12 (blow-up at infinity).** A BV solution with (1) of Definition 2.4 blows up at infinity if at least one of the following holds:
  1. sup 1/λ_Γ=∞;
  2. ∬|∂\_vλ∂\_uφ-∂\_uλ∂\_vφ|dv du=∞;
  3. ∬|∂\_uφ∂\_v(ν^{-1}∂\_u(rφ))-∂\_vφ∂\_u(ν^{-1}∂\_u(rφ))|dv du=∞.
- **Remark 3.13.** LO "do not prove in the paper the existence or non-existence of solutions that blow up at infinity".
- **Theorem 3.14 (dichotomy).** Let a BV solution satisfy (1) of Definition 2.4, let φ(1,v)→0, and let ∫|∂\_v²(rφ)|dv+sup|∂\_v(rφ)|<∞ on C_1. Then it either blows up at infinity or is globally BV scattering: (2) and (3) of Definition 2.4 hold with R=∞.

## Terms introduced in `solution.md` (section 0)

- **(G_g)**: 1-2m/r≥g>0 on the maximal development. By Lemma 1 it follows from (i) with a universal constant g_∗, and it passes to limits of solutions.
- **Bondi time** 𝒯(u)=∫\_u^{u_+}γ_∞du', where γ_∞ is the limit of γ at infinity along a cone. 𝓘⁺ is complete if 𝒯(1)=∞.
- **Type (S)**: complete, 𝓘⁺ complete, globally BV scattering, and none of LO Definition 3.12 (1)–(3).
- **Type (N)**: naked singularity. The centre ends after finite proper time in a first singularity with curvature blow-up, there is no black hole region, and 𝓘⁺ is incomplete.

## Where each point is settled

| Question | Answer | Place in `solution.md` |
|---|---|---|
| Do future complete, asymptotically flat solutions that blow up at infinity exist? | No. | Theorem A (a) for data on a cone; Corollary D for Cauchy data on R³ |
| Do they exist for C¹ data of finite total variation with φ→0, without a decay rate (the C¹ data in the class of Theorem 3.14)? | No. | `supplement_finite_variation.md`, Theorem E |
| Do they exist for solutions of bounded variation, with jumps, if the data have finite total variation (the class of Theorem 3.14)? | No. | `supplement_bv.md`, Theorem G |
| Do such solutions exist for data of infinite total variation? | Yes: with infinite mass (pulse trains of Luk–Oh–Yang), and also with finite mass. | Proposition 11; Proposition 17 in the supplement |
| Can a critical solution be of type (b)? | No. | Follows from the first row, for every topology on the space of data |
| What is the critical solution then? | A naked singularity, type (N), if the family is continuous and uniformly asymptotically flat. | Theorem B; proof in sections 7 and 8 |
| Do such families exist? | Yes, for example all rays of data aΦ. | Corollary C |
| Is the uniform bound needed? | Yes. Without it the critical solution can be Minkowski space. | Section 0, "On the topology" |
