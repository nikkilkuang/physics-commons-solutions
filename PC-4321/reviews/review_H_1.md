# Referee report on part H (Theorem H: zero dipole charge)

Started Wed Dec 30 21:03 UTC 2026 (times from `date -u`; end time at the bottom). Fresh reader.

**Reviewed** (unchanged during the review; line numbers refer to these versions): `scratch/draft_H/H_zero_dipole.md` (md5 bcd5bbdd…, "the draft"), `scratch/n15/thmH_zero_dipole.py` (md5 70aa8d01…), `scratch/n15/thmH_numerics.py` (md5 e93cbf61…). From `solution/solution.md` (md5 4d331e99…) I read what H uses: D.1, B.1–B.3, F.1, F.3, F.5, Corollary F8, G.1, G.2.
**Own scripts and all outputs:** `scratch/referee_H/` (list at the end). They import nothing of the authors, except `poles_check.py` and `lam_check.py`. No existing file was changed.

## Verdict: correct after minor fixes

I found no error in a formula, a coefficient, a sign or an estimate, and no missing mode or gauge direction. Two things must be fixed: one missing half-step at n=1 in H.2 (the argument is already in the text, a few lines too late), and two sentences that claim more than is proved. The most important optional item: the exceptional values of ε, of which the draft says "we do not know whether they exist", do exist, and for λ=0 they are dense.

## (a) Must fix

1. **H.2, Step 3, line 41: "By (H1) 0∉𝒮_n" does not follow for n=1.** (H1) gives only m_1^{gen}≤1. If m_1^{gen} were 0, then m_1^−(N_{ε,0})=1>m_1^{gen} for all small ε≠0 (the tilt), i.e. 0∈𝒮₁, contrary to the theorem. One needs m_1^{gen}=1.
   *Correction:* after "m_1^{gen}≤1" insert: "Moreover m_1^{gen}=1: for every λ∈(−1,1) the class of the tilt 𝖦(φ²) is not zero for small |ε| (see below; the geometry at ε=0 does not depend on λ). So m_1^−≥1 on a non-empty open subset of U, while E₁ has no interior points." The argument in lines 42–43 for the class of the tilt does not use λ∉𝒮, so it can be quoted there.
2. **Title (line 1) and line 17 claim more than is proved.** For the λ in the countable set 𝒮 nothing is shown: there the whole curve ε↦N_{ε,λ} may be exceptional. And "up to countably many" geometries is not literally right: each exceptional ε stands for a continuum of geometries (scaling; period and twist of φ²).
   *Correction, title:* "Zero dipole charge: for λ=0 and for all but countably many |λ|<1, all but countably many of the horizons of Theorem B belong to no smooth ring in global AdS5". *Line 17:* "… for each fixed Λ<0 … are, for all but countably many values of the parameter ε (and any period and twist of φ²), not realised by …". Theorem H itself (lines 14–15) is stated correctly.

## (b) Optional, most important first

1. **"Not covered" (a), line 19: exceptional values exist; for λ=0 they are dense in (0,ε₀(0)), and ε_n→0.**
   *Proof.* In the sector (+,−) write 𝖡_ε=J𝖬_ε−𝖪_ε with 𝖬_ε[X,X]=∫{(Γ/(FQ))W²+(ΓF²/Q)u²+(4/F)a²}dx>0. This is a self-adjoint problem with discrete eigenvalues J_k(ε), continuous in ε. Each component has the form (cf')'+J(c/Q)f plus terms of relative form bound 0; so by Weyl's law (parity halves the number) #{k: J_k(ε)≤J}=(3√J/2π)(L(ε)+o(1)), L(ε)=∫Q^{−1/2}dx=π(1+5ε⁴/24+…). L is analytic and not constant. If L(ε₁)≠L(ε₂), then for every large n some J_k takes the value n(n+1) between ε₁ and ε₂, and by (H7), (H8) N_{ε,0} has there an 𝓡-odd mode of order n≥2, which is not a gauge mode. ∎
   *Numbers* (`exceptional*.txt`): L/π=1.00033, 1.00520, 1.02614 at ε=0.2, 0.4, 0.6. An exponent of (+,−) is exactly 3 at ε=0.99409154. For ε∈[0.60,0.64] 141 of the orders n<200 are crossed (first n=29), for ε∈[0.50,0.54] 93 (first n=57).
   *Second reflection.* For λ=0 also P_x is a reflection in the sense of F.1, and Theorem F, 1 (b), holds for each reflection. So a mode in (+,−) alone does not yet admit a ring; one needs a P_x-odd one, too. But the sector (−,+), odd under both, also has integer exponents (numerical, full 5D equations): n=1 at ε=0.745252226 (the same for N=36, 48, 60), n=4 at 0.939835, n=5 at 0.942024, n=6 at 0.958649, and orders 28–35 for ε∈[0.60,0.64]. So exceptional values remain even if both reflections are used; that they are dense I can prove only for 𝓡.
   For λ=0.3 an 𝓡-odd exponent passes n=4 between ε=0.20 (4.00021) and 0.26 (3.99986) (authors' code).
2. **The last statement of Theorem H holds for every λ∈(−1,1)∖𝒮**, with the same proof: {ε:(ε,λ)∈E_n} is closed and discrete in (−ε₀(λ),ε₀(λ)), and the class of the tilt vanishes only on a discrete set that does not contain 0. So there is ε_n(λ)>0.
3. H.5, n=1: G.2 uses 𝒱¹₀ (no rr-component) for n=1. This space is not invariant under τ̂, so X^e, X^o need not lie in it. Harmless, because the exclusion is carried out in the larger 𝒱¹ and all fields V that occur are in 𝒱⁰. One sentence would help.
4. Line 128, "with coefficients that do not vanish": true for |x|<1 only; 𝗉 and Q/Γ vanish at the poles. The conclusion follows by continuity.
5. Line 19 (b): "there is no limit" → "we know of no limit". Line 17, analytic continuation: add "as long as Λ<0" (Theorem F needs it).
6. H.6, lines 225–226: say why certificates with symbolic n are valid at integer n. I extracted all J-dependent denominators of 𝒴, y_H, y_Z from your program: only 4J−3 and J (`poles_check.txt`). (The J comes from 𝗐_{T1}: the product of the two terms −(2/m)R in η₀ gives −(16/3)(G/J)R² in the integrand, so "polynomial in J" in line 225 is not exact there.)
7. H.8, line 280: for ε=0.06…0.12 your program also reports the pair M1, T1 (even n) as "not resolved", because values closer than 2·10⁻⁵ are merged. Mention it. (My program resolves all pairs there, see point 7.)
8. H.2, Step 3: half a sentence why λ∉𝒮_n gives a discrete set: on the line λ=const m_n^− is constant up to a discrete set; if this constant were >m_n^{gen}, then, E_n being closed, λ∈𝒮_n.
9. Line 236: the minimum of 11+3t−4t² on [½,1] is 10, so the bound can be 10J²−7J−15 (7J²−7J−15 is valid).
10. `thmH_numerics.py`, line 10, contains the absolute path of `solution/code` in the run folder; remove it when the script moves to `code/`.
11. Passages of `solution.md` that become outdated when H is added: lines 18, 19 (table), 39–43 (list of theorems; "What is not settled": "those of Theorems B, B2 with zero dipole charge … only numerically"), 46 (status), 1040, 1060–1062 (F.5), 1166 (F.7 (c)), 1189 (remark in G.1), 1409 (G.5 (a), "no such member is known"), and the command list in "Reproduction".

## (c) The eight points

**1. H.2 — correct, except (a) 1.** By hand: gluing of the implicit-function curves on one open U, analyticity in C^m on the same U, the formulas for γ, h, 𝖥 and the field strength; generic rank, E_n closed without interior points, U connected; the accumulation argument for 𝒮_n; S₁[𝖦(f)]=−∇^a(Γ∇_af₀)+c k^{φ²}, and with k^{φ²}=0 the conclusion f₀=const; tilt component (ln(F/Γ))'=−2x/(1+x²) at ε=0; the curve c(ε) and its parity under P_F. The hypotheses of the older parts are met: 𝓡 is an involution that exchanges the poles, 𝗌=+1 (ω, a₂ odd, Φ even), k=v∥∂₁, the tilt is odd, Λ=−l<0 for ε≠0; G.2, Steps 1–3 and 5, never use k∦v or a fixed Λ, λ.

**2. H.4, H.5 — correct and complete.** Own exact linearisation of the 5D equations (`lin5d.py`: rational dual numbers, random background jets that satisfy (B1)–(B4), random rational n), compared with the formulas typed from the text: 27 of 27 lines exact for two seeds (`check_reduction.txt`): (H7), (H8), E_{2t}=rE_{2φ}, E_{2x}; X^o at Φ=0; (H15) for nine arbitrary fields; compatibility ⇔ 𝖤_y=0, 𝖤_β=0; all of (H18) including 𝖤_{τ₁}, 𝖤_{τ₂}; the gauge formulas for ψ, τ₁, τ₂. Components: (+,−) g_{2i}, g_{2A}, A₂ (5); (−,+) g_ij, g₂₂, g_AB, A_i (9) and g_iA, A_A (6): these are all 20, and V^t, V^φ, V^r, V^x, V², χ are all used. (H19): boundary terms confirmed by hand and numerically (the discrepancy goes to zero linearly with the distance h from the pole; `check_pairing.py` prints FAIL only because its fixed threshold is too strict for this). Away from perturbation theory: at ε=1.0 the eigenvalues of (H9) and the exponents of my full 5D linearisation agree (1.3263, 1.6697, 2.4235, 2.9788, 3.2879, …).

**3. Regular solutions at ε=0 — the lists are complete.** Explicit P_n, 𝖰_n for n=1..7: 𝖳₁, 𝖳₂, 𝖴 solve the equations; y of 𝖳₂[𝖰] is −4 at x=1, p of 𝖳₁[𝖰] diverges, w𝖰'→1; extra solution at n=1 with y(1)=4; independence ∝J(J−2). Independently, kernels of the full 5D equations at ε=0 (`kernel0.txt`, N=40, n=1..10): (+,−) dimension 1 (n odd), 2 (n even); (−,+), τ̂-even, gauge ψ=τ₁=0: 2 (n=1), 2 (n even), 3 (n≥3 odd); τ̂-odd: 0 for n≥2, only pure gauge for n=1; no kernel at n=1.5 and 2.37. For integer n the zeros are ≤3·10⁻¹² and the next singular value is ≥2·10⁻³; for n=1.5 and 2.37 the smallest one is 8·10⁻⁴.

**4. Approximate solutions and exclusion — correct.** Residuals with my own background (n=1,2,3,4,5,8,11; m=n and −1−n): order 3 for K1, Ki and all fields (H22), order 2 for AX, 𝖤_η order ≥4 (`approx_check.txt`); symbolically in J for all n: all lines ok (`sym_alln.txt`, `sym_D_Mi.txt`). The arguments were checked term by term: only X₀, X₁ (and d_j) contribute at the orders used; ψ, τ₁, τ₂=O(ε²) give O(ε⁵); the boundary term is O(ε⁵), because (n+1)Q'(η̃−p̃)=𝖤_{τ₂}=O(ε³) at the poles; η enters only through 𝖤_η=O(ε⁴); the parities; (H12), (H24), (H25) in every case, n=1 included. (H5), (H6): residual 2·10⁻²² (`h5h6.txt`).

**5. (H26) — correct.** (i) Own quadrature with the printed (H9), (H16), (H10), (H22) and my numerical background (η₄, ζ₄ not used), n=1..40: largest relative deviation 1.9·10⁻¹⁵; the four vanishing 𝗐₃ vanish. (ii) Own exact certificates at 7 different rational n for each coefficient: all ok (`cert_*.txt`). Values:

| n | odd: 𝗐_K, 𝗐_D, 𝗐_{T2} | n | even: 𝗐_AA, 𝗐_AK, 𝗐_KK, 𝗐_{T1}, 𝗐_M |
|---|---|---|---|
| 1 | 0, −1.266469, – | 2 | 1.132982, −1.321491, 0.418907, 3.047619, 6.341593 |
| 3 | 0.961363, −3.232917, 609.5238 | 4 | 1.588592, −2.194447, 2.369738, 6.926407, 37.90188 |
| 5 | 4.149883, −5.152278, 7310.023 | 8 | 0.889390, −4.031542, 15.98692, 13.86997, 255.7947 |

**6. Signs, H.7 — correct for all n.** (H27), both J-identities and (H28) are identities. Ranges on [½,1]: A₁∈[−170.67, 81.53], B₁∈[−1.2123, 1.2041], max C₁=1/24, max C₀=0.0230. 23t+26t²−56t³≥−7; −11t+2t²+16t³≥−3, increasing; 7t−56t²+56t³≥−3.87; 3J²(15J−13)/(4J−3)−11J²=J²(J−6)/(4J−3). Jensen bound; lower bound for 𝗐_AA/I₀ at J=42: 3.03; the function of i₁ is convex (second derivative 8J²/9) and it and its derivative are positive at the left end for J≥420. The table n=2..18 agrees with my quadrature; together with n≥20 no even n is missing.

**7. H.8 — correct.** Own background, own 5D linearisation, own eigenvalue routine; ε=0.06, 0.08, 0.10, 0.12, 0.14; extrapolated / predicted:

| n | D, Mi | T2 | K1 | n | T1 | M1 | AX+Ki | AX·Ki |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.258517 / same | – | 0 | 2 | −0.380952 / same | −0.528466 / same | −0.035406 / same | −0.052989 / same |
| 3 | 0.269410 / same | −0.634920 / −0.634921 | −0.640909 / same | 4 | −0.865800 / −0.865801 | −0.947548 / −0.947547 | −0.049643 / same | −0.013138 / same |
| 5 | 0.271549 / same | −1.087804 / −1.087801 | −1.106635 / same | 6 | −1.305336 / −1.305361 | −1.361414 / −1.361412 | −0.036278 / same | −0.007778 / same |
| 7 | 0.271866 / same | −1.520426 / −1.520362 | −1.535620 / same | 8 | −1.733595 / −1.733746 | −1.776359 / −1.776352 | −0.027793 / same | −0.007065 / same |

   The number of exponents next to each n is the one of point 3 for every ε. The authors' programs: `red`, `cas`, `sign` ALL OK; `thmH_numerics.py 40 8.6 0.20 0.23 0.26` reproduces the table of H.8.

**8. Does the text say exactly what is proved?** Theorem H: yes; its last sentence could even be stronger ((b) 2). Not the title and line 17 ((a) 2). "Not covered": honest, but (a) can now be answered ((b) 1). (c) agrees with F.5.

   *Remark:* the coefficients (H26) do not depend on the parity in x. With the roles of even and odd n exchanged they apply to the sector (−,−): 𝗐_K>0 for even n≤30; 𝗐_AA≠0 and 𝗐_AA𝗐_KK≠𝗐_AK² for odd n≤30 (n=1: 0.0321, n=3: 0.2147, negative from n=5 on; `mm_sector.txt`). So for λ=0 the analogous theorem for P_x is within reach: only the table in H.7 would have to be extended to odd n≤19 and the bound for 𝗐_K to n=2.

## (d) Not checked

* The proofs of parts B, D, F, G themselves (only that H uses their statements correctly).
* The remark after (H17) that L₂ is the second variation of the 2D action: only through the authors' `red`. The proof does not need it.
* λ≠0: only the analyticity argument (by hand) and a few exponents with the authors' code.
* The numbers of F.5 that are quoted in "Not covered" (c).
* That the branch of Theorem B, continued in ε, reaches ε≈1 is numerical (residual of the 5D equations ≤2·10⁻¹²).

## Files in `scratch/referee_H/`

`lin5d.py`, `lin5d_mp.py`, `check_reduction.py`, `check_reduction_mp.py`, `check_pairing.py` (point 2); `modes0.py`, `eps0_checks.py`, `kernel0.py` (3); `bgmp.py`, `h5h6.py`, `approx_check.py`, `sym_alln.py`, `sym_alln_part.py` (4); `coeffs.py`, `certify.py`, `poles_check.py` (5); `signs_ref.py`, `mm_sector.py` (6, 8); `exponents5d.py`, `shifts_ref.py`, `lam_check.py` (7); `exceptional.py`, `exceptional2.py`, `exceptional3.py`, `exceptional4.py` ((b) 1); outputs in the `.txt` files of the same names, `cert_a/b/c.txt`, `coeffs40.txt`, `authors_*.txt`. `run_all.sh` repeats most of the checks in about 2 minutes. (`sym_alln.py` was stopped by its time limit after 57 ok lines; the missing two are in `sym_D_Mi.txt`.)

Finished Wed Dec 30 21:55:12 UTC 2026.
