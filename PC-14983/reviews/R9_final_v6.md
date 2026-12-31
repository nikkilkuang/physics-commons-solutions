# Referee report R9 on version 6 (complete final text)

Text: `reviews/v6/solution_v6.md` (620 lines; line numbers below refer to it). Referee: an AI agent that had not seen the text before; this is not a report by a human expert.
Read: only the files allowed in `BRIEF_R9_final.md` (a directory listing showed me the names of other review files; I did not open them). Sections 0–6 were read completely twice. Own scripts: `reviews/scratch_I/`.

## 1. Result in numbers

| severity | number |
|---|---|
| FATAL | 0 |
| GAP | 0 |
| MINOR | 5 |

| claim | verdict |
|---|---|
| Theorem (i) (openness, 𝔉 not empty) | correct, proof complete |
| Theorem (ii) (m not constant, takes all values in [0,∞)) | correct, proof complete |
| Theorem (iii) (m is invariant) | correct, proof complete |
| Does the Theorem answer the question in `task.md`? | yes, affirmatively, with k=12 |

I searched for an error on purpose (own derivations before reading, line-by-line check, attempts to build an equivalence changing m, own numerics up to fields in Σ) and found none. The five issues are missing one-line reasons and wording; no statement changes.

## 2. Issues

**MINOR 1 — §3.2, l. 269: "The index inside Γ_f is +1" has no reason.**
From the definition of 𝐓' alone (exactly one singular point in Φ_f) that point could be a saddle. It is excluded only by the index formula, which comes later (3.3) and is not mentioned here (in 2.5 it is). No circularity: the formula uses nothing from 3.2.
*Repair:* add "(index formula of 3.3: the vertices are hyperbolic saddles and no orbit in Φ_f tends to a vertex, so h_v=1)".

**MINOR 2 — §4.3 (F2), l. 470: ℛ_0(α)⊂int 𝒦 is asserted without reason.**
It is used: only because of this inclusion does "I is the only saddle in int 𝒦" imply that w_2 has no connection to another saddle.
*Repair:* add "At α_0 every orbit crossing 𝒦 tends to γ, but ω(w_2)≠γ; so w_2 and Ω, resp. ζ, lie in int 𝒦, hence also ℛ_0(α) for α near α_0."

**MINOR 3 — Lemma 2, l. 104: false for α=0 at the point O.**
For α=0 we have ρ=0, so O satisfies C_0ρ≤N≤N_0 but does not leave U_0. Without consequences.
*Repair:* write "a point ≠O with C_0ρ(α)≤N≤N_0" (or N>0).

**MINOR 4 — §0 "Idea", l. 41: "each with a separatrix winding onto it from inside".**
For the repelling polycycle γ' this is true only in negative time.
*Repair:* add "(for γ' in negative time)".

**MINOR 5 — notation with two meanings.**
E_1,E_2,E_3 are numbers in section 2 and connections in section 4 and in Figures 1, 3. A_1,A_2 are the logarithms (0.2), but saddles in Lemmas 8, 9; formula (3.4), "…≈A_1>0", comes shortly after these lemmas. 𝔅 is a box (2.1), 𝔅_p a space of 1-jets (3.5, not in the index of notation).
*Repair:* rename the contact numbers, the saddles of Lemmas 8, 9 (e.g. V_1,V_2,V_3) and 𝔅_p.

## 3. Verdict for every numbered statement

"Hand" = every step checked by hand. Numerical checks are not rigorous and only support this.

| statement | line | verdict | how checked |
|---|---|---|---|
| (E3) from the problem statement; H_0(O)=Õ | 14 | correct | hand |
| 1.1: (1.1), independence of coordinates, mirror symmetry | 65 | correct | hand, sympy |
| Lemma 1, dim W=3 | 80 | correct | hand; (B) for the example recomputed: det = −2774 |
| Theorem (i) | 90 | correct | hand; needs derivatives of order ≤5, so C^6 is enough |
| Theorem (ii) | 92 | correct | hand; 2.0643/0.7248 and 2.3395/0.8500 recomputed |
| 1.3 rescaling | 96 | correct | hand |
| Lemma 2 | 104 | correct up to MINOR 3 | hand |
| Lemma 3 | 114 | correct | hand (multiplicity 5+5=10; preparation theorem and Nakayama used correctly) |
| index is topological; no elliptic sectors | 118, 120 | correct | hand (semi-hyperbolic, nilpotent with m=2 and m=3) |
| Proposition 1 | 133 | correct | hand; double eye recomputed numerically |
| (2.2)–(2.5), scaling argument for (2.4) | 146–163 | correct | hand, sympy |
| 2.2: (2.6)–(2.8), sides, cyclic orders | 160 | correct | hand; Fig. 2 agrees |
| Lemma 4, (2.9) | 194 | correct | hand; own enumeration: 0 of 216 combinations survive (108 per sign of E_i) |
| (2.10), Lemma 5, (2.11) | 214–229 | correct | hand, sympy |
| Lemma 6 | 231 | correct | hand; numerical Jacobian diagonal: −0.24299, 0.89024, −0.25253 |
| 2.5 (Jordan curve argument, Δ=0 ⇔ α∈𝐓) | 235 | correct | hand |
| Lemma 7 | 252 | correct | hand |
| 3.2 (four antisaddles, five faces) | 260 | correct up to MINOR 1 | hand |
| index formula | 272 | correct | hand |
| Lemma 8 | 275 | correct | hand |
| Lemma 9, steps (1)–(5) | 291 | correct | hand; the cases (α),(β),(γ) are complete |
| Proposition 2, (3.2), (3.4) | 306 | correct | own proof; hand; numerically in a non-integrable family |
| free separatrices, (Sk1)–(Sk3) for Sk(α) | 327 | correct | hand |
| Proposition 3, steps (1)–(5) | 332 | correct | hand; nine gaps independent numerically |
| Lemma 10 | 346 | correct | hand; rank 3 for nine choices of l |
| Lemma 11 | 352 | correct | hand |
| corners; (4.1) with its proof | 369–380 | correct | hand |
| Proposition 4 | 391 | correct | hand |
| Proposition 5, (4.4), (S2), (S3) | 412 | correct | own proof; hand; level model and two kinds of actual fields |
| Proposition 6 (i)–(iii), (4.5)–(4.7) | 461 | correct up to MINOR 2 | own proof; hand; model and one field |
| (5.1) | 507 | correct | hand |
| Lemma 12 | 509 | correct | hand |
| end of the proof | 513 | correct | hand |
| 6.1–6.6 | 515 | consistent with the proof | tables compared; 6.3 and table 6.4.3 recomputed |

## 4. Independent derivations (point 1) and comparison

Propositions 2, 5, 6 were derived from the statements and definitions before I read their proofs. **Restriction for Lemma 12:** when I displayed its statement, its proof appeared with it, so that derivation was not blind.

**Proposition 2.** Index −2 and multiplicity ≤4 at each of p, q force 3 saddles + 1 antisaddle near each. A triangle whose antisaddle is near p cannot use a strip κ_i, since it would surround Ω_12 or Ω_23; so it stays near p. f_1, f_2 are the only disjoint triangles. In 𝒢 two arrows lead from {M,S_1,I} to {I',S_2,M'} and one leads back; as κ_1,κ_3 go from p to q and κ_2 back, f_1 is near p. A limit triangle has straight sides, and its exponents are l(arrival line)/l(departure line):
λ(I)=l_2/l_3, λ(S_1)=l_3/l_1, λ(M)=l_1/l_2, λ(I')=l_1/l_2, λ(S_2)=l_3/l_1, λ(M')=l_2/l_3.
Hence λ(γ)→l_3²/(l_1l_2), λ(γ')→l_2l_3/l_1², φ→A_1/A_2 (type X) or A_2/A_1 (type X*). *Comparison:* identical to (3.2), (3.4).

**Proposition 5.** I left the four passing distances free, with levels X_1,X_2 (E at I', at I), Y (E_2 at I), Z (E_3 at I'). Y<X_2 lets w pass between E_2 and I and traps w_2; Z<X_1 does the same for w', w'_2. The first turn of w, w' needs in addition l_3>l_2, l_1>l_2 and X_1,X_2 not too different; all later turns need λ(γ)>1>λ(γ'). All this is compatible for l∈Λ. *Comparison:* the choice X_1=X_2=η, Y=Z=η/2 of the text is a special case; I get the same (4.4).

**Proposition 6.** Both return maps have the form x↦D(x−ε) with the same sign of ε. So w reaches the incoming separatrix of S_1, and w' the outgoing one of S_2, for infinitely many ε>0 and for no ε≤0. ln ln(1/ε)=ν ln λ(γ)+O(1)=ν'|ln λ(γ')|+O(1), hence ν'/ν→φ. *Comparison:* same signs, same limit.

**Lemma 12.** Count the intersections of a path in {ε>0} with 𝐁; h preserves this number, so ν̃∘h−ν is bounded, and likewise for 𝐁'. *Comparison:* same argument.

**Codimensions** (consistency check): 𝐓: 8+3=11 (a curve); 𝐓': 9; 𝐃: 4; Σ: 5. 𝒢 has no nontrivial automorphism, so the labels are determined by the topology; it has one anti-automorphism, the one used in Proposition 5 (4).

## 5. The argument from a distance (point 3)

| step for α_0→h(α_0) | what is used of h, H_α | preserved? |
|---|---|---|
| 𝐓,𝐓',Σ,𝐃,𝐁,𝐁',𝐂 go to the corresponding sets | number and type of sectors, index, oriented connections, α- and ω-limit sets, interiors of Jordan curves | yes; U_0 is not preserved, but it is replaced by 𝔻 and K_α in section 5 |
| h(α_T(d))=α̃_T(d̃) | continuity of h at 0 and Prop. 1 for Ṽ | yes; no regularity of d̃(d) is needed |
| α_j→h(α_j) | continuity; Prop. 2 is applied to Ṽ itself | the type may change (X↔X*), which is allowed for |
| α_{jk}→h(α_{jk}) | continuity; Prop. 4 for Ṽ | exponents are never compared directly |
| box at α_0→box at h(α_0) | h(𝐃), h(𝐂), h(𝐁), h(𝐁') and continuity | only numbers of intersections are used, not (β,ε) |
| limits α_{jk}→α_j→α_T(d)→0 | continuity of h | iterated limits, no uniformity needed |

No smoothness, transversality, exponent, order of tangency or orientation of the plane is transported by h.

**Attempts to change m.**
(a) A power-like change of scale, ln(1/ε̃)=(ln(1/ε))^s, changes ln λ(γ) and |ln λ(γ')| by the same factor s; their ratio stays.
(b) Exchanging 𝐁 and 𝐁' (φ→1/φ) is impossible: 𝐁 consists of connections *into* s_1, 𝐁' of connections *out of* s_2, and orbits are oriented.
(c) Exchanging X and X* is possible: the reflection y→−y maps a family with l=(3,1,4) to one with l=(4,1,3) and inverts A_1/A_2. So the absolute value in the definition of m is necessary, and m is well chosen.
Conclusion: m is forced.

## 6. Statement against question (point 4)

- **Finite k, open, nonempty:** k=12. (i) says that the families on B×B' having a germ in 𝔉 at some interior point form a C^6-open set. The base point has to move with the family, because a degeneracy of codimension 12 is not fixed at α=0 by perturbations. An expert will accept this; the open sets of families in [IKS] are of the same kind. I recommend adding this sentence literally after the Theorem.
- **Modulus:** m is continuous, not constant on any open subset of 𝔉, and equal on equivalent families.
- **Equivalence:** (E1)–(E3) follow from items 2–4 of the definition in [GI] and also from the wording in `task.md`; I checked the derivation. A neighbourhood U independent of α is the right reading: otherwise joint continuity at (0,O) has no meaning.
- "One infinitely degenerate example is not enough": satisfied; the singular point has multiplicity 10 and the class has codimension 12.

## 7. Changes from version 5 to 6 (point 5)

Every change in `diff_v5_v6.txt` was checked; all are correct and consistent with the rest:
H_0(O)=Õ now via Lemma 2; "nonconstant orbit"; the Nakayama remark in Lemma 3; caption of Figure 2; smoothness in (2.11); coordinates in 2.5; D→𝒴 and O→σ in Lemma 7 and 3.4; "finitely many sectors"; "by (3)" in Lemma 9 (4); the comma in Lemma 11; the quantifier in Proposition 5; the reason for (S1); (F2) with ℛ_0(α) (correct, but see MINOR 2); signs of G(c_i) in 6.1; position of δ_0 in the order of choices; R_1 of degree 4 and R_2 of degree 5; the explicit field in 6.4.4; 6.5 and 6.6.
Not checkable offline: the bibliographic data and contents of [DI], [GI2].

## 8. Readability: ten places where a reader gets stuck longest (point 6)

1. **§2.1, (2.4), l. 154.** The purpose is not visible. Add before "The coefficients of the monomials": "A priori d could be much smaller than ρ(α). We therefore estimate all of (α,g) by the Taylor coefficients of ũ, which are controlled by d and S; with Lemma 4 this gives ρ(α)≤Cd."
2. **§2.2, l. 167 and 177.** The sign of c changes between p and q. Add: "c always stands for y/z; as z≈−dx near p and z≈dx' near q, this is −y/(dx) at p and y/(dx') at q. So Π_i has the direction c=c_i at both points."
3. **§2.3, Lemma 4.** Add this table (a = above, b = below Π_i) and "a connection starting in (a) ends in (a)":

   | | R_1 | R_2 | R_3 | L_1 | L_2 | L_3 | R_1^q | R_2^q | R_3^q | L_1^q | L_2^q | L_3^q |
   |---|---|---|---|---|---|---|---|---|---|---|---|---|
   | direction | out | in | out | in | out | in | out | in | out | in | out | in |
   | E_1>0 | a | b | b | b | a | a | a | a | a | b | b | b |
   | E_2>0 | a | b | b | b | a | a | b | b | a | a | a | b |

4. **§1.5, "No elliptic sectors", l. 120.** Add at the beginning: "Used only in Lemma 9 (3)–(5), where two or three of the four singular points could have the same limit."
5. **Lemma 9 (4)–(5), l. 296.** Add a plan: "The curves C_k converge to a closed path of connections of q̂. It contains a polycycle, inside which the total index is ≥1; this excludes (β) and (γ). In case (α) every polycycle surrounds Ω, so there is only one, and C_k follows it exactly once."
6. **§3.5 (2), l. 336.** Add the count: "12 = 1 (d) + 2 (sizes ε_p,ε_q) + 3+3 (shapes ŵ^p,ŵ^q) + 3 (e). 𝐓' has the parameters (d,ε_p,ε_q); ŵ^p and ŵ^q control the sides of the triangles, e the three long connections."
7. **Lemma 10, l. 346.** Add: "K_k is the cofactor of the invariant line ℒ_k=0 and ηω_kj_k the first order (Melnikov) integral. Because ℒ_k^η=0 passes through the perturbed saddles, the integrand vanishes at both ends and has constant sign."
8. **§4.2 (3)–(4), l. 443.** Add the levels for one example, l=(3,1,4), up to 𝓔. For w: η (I→S_1, S_1→M, M→I; >η/2), 5η/2 (I→S_2, S_2→I'), 3η/2 (I'→I; >η). For w_2: η/2 everywhere (<η on I'→I). In reversed time for w': η (S_2→I', M'→S_2, I'→M'; >η/2), 2η (S_1→I', I→S_1), 5η/4 (I'→I; >η). For w'_2: η/2 everywhere.
9. **§4.3 (2), l. 484.** Add the meaning of the sign: "ε>0 means that the incoming separatrix of S_1 lies on the int γ side of the outgoing one of S_2. So orbits near γ pass to γ' in positive time and orbits near γ' pass to γ in negative time; therefore both sequences occur for ε>0."
10. **§5, end of the proof, l. 513.** Add the order of choices: "Fix d and neighbourhoods 𝒱 of α_T(d) and 𝒱̃ of α̃_T(d̃) in which Propositions 2–5 apply. For j≥j(d), α_j∈𝒱 and h(α_j)∈𝒱̃; for fixed j and k≥k(j), Propositions 4 and 6 apply at α_{jk} and at h(α_{jk})."

## 9. Own numerical checks (support only)

`r1`–`r3` are exact or combinatorial; the orbits in `r7`, `r11`, `r12`, `r13` were computed by a Taylor method in double-double arithmetic; all others use ordinary or multiple precision floating point numbers, `r9` and `r14` for models with power laws. No interval arithmetic. In the code J=I', N=M'.

| script | result |
|---|---|
| `r1_algebra.py`, `r2_B_T.py` | identities (1.1), (2.5), (2.10), (2.11); det (B)=−2774; closed form of 𝐓 and its singular points in 6.3: all exact |
| `r3_lemma4.py` | Lemma 4: 216 combinations, 0 survive, also without the cyclic order condition |
| `r4_parabolas.py`, `r5_base.py` | three-parabola field, l=(3,1,4): graph 𝒢, free separatrices, exponents equal to (3.2) up to 10^{−15}; nine gaps vanish (<10^{−13}) and are independent |
| `r8_lemma10.py` | rank of (ω_1,ω_2,ω_3) is 3 for nine choices of l |
| `r9_levels.py` | power-law model of Prop. 5: 60 random l∈Λ, no failure; outside Λ 18 of 20 fail, so the condition on l matters |
| `r7_sigma.py` | Prop. 5 in actual fields, l=(3,1,4) and (3,1,3), η=30: w and w' wind, w_2 and w'_2 are trapped; λ(γ), λ(γ') = 5.345, 0.442 and 3.003, 0.333 |
| `r11_sparkling.py` | Prop. 6, l=(1.5,1,1.7): both w and w' cross after finitely many turns for ε>0, neither for ε<0 |
| `r14_ratio.py` | model of Prop. 6 up to ln ln(1/ε)≈700: ν'/ν = 2.063, 1.000, 2.337, 0.484 for φ = 2.0643, 1, 2.3396, 0.4844 |
| `r10_double_eye.py` | table 6.4.3 reproduced (residues and limits 1.8732, 1.9541, 2.0162) |
| `r12_local.py` | 𝐓' in the non-integrable family of 6.4.3, d=0.1, ε=0.1, 0.05, 0.025: λ(M)=3.2751, 3.2798, 3.2819→3.2838 as in (3.2); ratio 1.8731, 1.8733, 1.8733 against 1.8732 |
| `r13_local_sigma.py` | point of Σ in that family, d=0.1, η=28: λ(γ)=5.818, λ(γ')=0.392, φ=1.8785; w, w' pass all gates as predicted for the first turns, then rounding noise dominates; w_2, w'_2 are trapped |

With η=20 in the last case w' just misses its gate (level 34.5, needed 34.56). This is no contradiction: the proof needs η large in terms of C_{α'}.
`hp2.py` (double precision) and `r6_ddtest.py` are superseded attempts.

## 10. Not verified

- NOT VERIFIED: bibliographic data and contents of [I], [DI], [GI2] and of the other papers listed as opened; the citation lists and arXiv searches; hence also "new here, as far as I know". (The definition in [GI], the quotation of the problem in [IKS] and its Lemma "lem:corr-map" were compared with the sources and agree.)
- NOT VERIFIED: the quotation in 6.5 from the remark after the definition in [GI]; it is outside the lines I was allowed to read.
- NOT VERIFIED: the programs in `code/` and their logs (not allowed to read). Of 6.4 I reproduced only the residues and limits of table 6.4.3, the Jacobian of Lemma 6 (for the double eye of `r10_double_eye.py`) and the qualitative behaviour in 6.4.4.
- Used without proof, as in the text: preparation theorem, Poincaré–Bendixson theorem, centre manifold, smooth dependence of separatrices, sector decomposition, rotation of the tangent.
- My numerics are not rigorous; Proposition 6 was not tested in a field with higher order terms, and the limit d→0 of φ was tested only through the exponents at 𝐓'.
