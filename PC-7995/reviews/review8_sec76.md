# Referee report 8: Lemma 7.6, Corollary 7.7 and the other changes of version 10
Thu Dec 31 18:50:16 UTC 2026

Version reviewed: `reviews/versions/solution_v10_1826Z.md`
sha256 `00d59ff7285fa6b4b90446cff9520456d0d6d3d428f64a69d936eda94695c6e0` (unchanged at the end of the review)

"L n" is line n of the reviewed file. "DR" is gr-qc/0411075. Theorem C, Lemma 7.5 and Sections 2 to 6 were taken as given. I had read the README and the status file and had written down my opinion on points 1 to 3 before I opened report 6; the line by line comparison for point 4 was finished afterwards.

## Verdicts

| point | verdict |
|---|---|
| 1. Lemma 7.6 | **correct after a small repair** (L566: measure the arclength $s$ from a sphere *in $\Sigma_c$*; without this the lemma, read on its own, is not true) |
| 2. Corollary 7.7 and the two paragraphs of 7.1 | **correct as written**, up to wording (items 3 to 5 and 9; the point just mentioned does not affect it: in its proof the fixed sphere can be chosen where the data are close) |
| 3. Other changes | **correct after a small repair** (L670 omits Corollary 7.7 from the list of what is proved; $P$ has two meanings) |
| 4. README and status file | **correct as written** in what they say about Theorem C, Section 7 and the class of data; three wordings could be more exact (items 13 to 15) |
| 5. Report 6 | all its points were **dealt with correctly** |

**Overall.** I found no gap: given Theorem C and Lemma 7.5, Lemma 7.6 (with this small repair) and Corollary 7.7 are proved, and the definition of "close" contains every condition that the proof uses.

## Point 1. Lemma 7.6

**The repair.** L566 measures $s$ "from a fixed sphere", and $\Sigma_c$, $u$, $v$ are defined through $s$. The hypotheses of the lemma restrict the data only on $\Sigma_c$. If the fixed sphere lies outside $\Sigma_c$ and the metric between the two is not close to $\mathsf g_0$, then $s$ is shifted on $\Sigma_c$ by an amount that $\sigma$ does not control. In that case $r-r_0$ at equal $(u,v)$ is not $O(\sigma)$, and "Hence $\varpi$ and its first derivatives are at most $C\sigma$ on $\Sigma_c$" (L575) is false. Example: bend $\Sigma$ inside the vacuum region between the fixed sphere and a neighbourhood of $\Sigma_c$ and leave it unchanged near $\Sigma_c$. The data induced on the bent slice satisfy the hypotheses with every $\sigma>0$, but $r(u,v)=r_0(u+a,v-a)$ with a shift $a\ne0$. With a fixed sphere in $\Sigma_c$ the shift is $O(\sigma)$ and everything below holds.

**Step by step.**

* *Data (L575).* With $u=-s$, $v=s$ and $\Omega=1$: $\partial_v-\partial_u$ is the unit tangent, $\partial_u+\partial_v$ the unit normal, $\partial_nr/r$ is the angular component of $\mathsf k$, and $(\partial_u+\partial_v)\ln\Omega=\mathsf k(\partial_s,\partial_s)$. So $C^1$ closeness of $\mathsf g$ and $C^0$ closeness of $\mathsf k$ suffice.
* *(7.7), (7.8), weights (L573 to L580).* Correct. I derived them again by other routes than the project's script (see the end).
* *Causal curves (L581).* Correct: $u\le-s_-$ and $v\le s_+$ are kept to the past.
* *Bootstrap (L583).* The order of the constants is right: $c$ depends on the shell and $\mathcal V$; then $C$, $C_1$ on $P$ as well; then $\sigma_0<c/C_1$. $|\partial_u\ln\nu|\le|\partial_ur|/r$ for all $L$, so $|d\vartheta/d\tau|\le C$ needs no bound on $L$. On $\Sigma$ the momentum is $(\nu\sinh\vartheta,\sqrt L/r)$, so $P$ bounds $\vartheta$ and $L$. The past null rays and the past characteristics stay in $\mathcal V_{\tau'}$, so Gronwall applies. $\Gamma$ is continuous and $\Gamma(0)<c$, so the continuity argument is complete.
* *(i).* (7.1) gives $\partial_u^2r=2\partial_u\ln\Omega\,\partial_ur-4\pi rT_{uu}$ without any sign condition.
* *(ii).* (7.9) is correct, and so is its mirror image. There is no boundary term at $L=0$, because the Vlasov equation contains no $L$-derivative. The bracket contains only first derivatives. So $\partial_v\big(\partial_u^2\ln\Omega-\iint We^{2\vartheta}f\big)$ is bounded, and with it $\partial_u^2\ln\Omega$, without a bound on derivatives of $f$. No circularity: (ii) uses only (i) and the first derivative bounds, (iii) uses (i) and (ii).
* *(iii) and $L=0$.* $f$ is a smooth function of $L$ up to $L=0$ (a smooth rotation invariant function of the tangential momentum). $\sqrt L$ is the right variable: $|\partial_{p^A}f|_\gamma=r^2|\partial_{\sqrt L}f|$ at fixed $(u,v,p^u)$, and this is the quantity in DR's norm. $\partial_{p^u}f=-\partial_\vartheta f/p^u$ is bounded because $p^u$ is bounded below on the support.
* *DR, Proposition 2.* Used correctly. DR give a solution on $[0,\delta^*]^2$, $\delta^*=\min\{d,\delta(N)\}$; here both segments have the same length $d'+d''<2d'<d_*$, so $\delta^*$ is the whole length. DR's norm is a part of the one described in L595. One question a reader will ask is not answered in the text: DR assume in their paper that there are no antitrapped spheres, but $\mathcal V$ contains spheres with $\partial_ur\ge0$. I checked that neither the proposition nor its proof in their appendix uses a sign of $\partial_ur$; see item 6. (In the sketch there, the bound $2N$ for the mixed derivative of $\Omega$ in the definition of $B$ cannot be reached by making $\delta$ small, since the equation fixes this derivative pointwise. A larger constant depending on $N$ repairs this, and nothing else changes.)
* *Contradiction.* $\tau_*-2d'>0$, so the segments start above $\Sigma$; for $d''=0$ they are compact subsets of $\mathcal V_*$, also when $(u_*,v_*)$ lies on an edge of $\mathcal V$. For $z$ in the square and in $\mathcal Q$ the part of the square in the past of $z$ is in $\mathcal Q$ by global hyperbolicity, so uniqueness applies and the two solutions fit together. The union is a development with Cauchy surface $\Sigma$. The contradiction with maximality is complete.

## Point 2. Corollary 7.7 and Section 7.1

*Classification.* A Cauchy surface of the extended spacetime meets the line $U=0$ (Kruskal) exactly once, at $V_0>0$, $=0$ or $<0$. These are the case of 7.1 and the two cases of 7.6. Nothing is left out.

*What the proof uses, and where it is in the definition of "close".*

| used | contained in |
|---|---|
| Hawking masses, $M_0$, $M_b$, $M_{ADM}$ within $O(\sigma)$; signs of $\partial_ur,\partial_vr$ out to infinity | (1), weights $\sigma/r$, $\sigma/r^2$: $\partial_sr$ and $\partial_nr$ change by $O(\sigma/r)$, so $m$ changes by $O(\sigma)$ uniformly in $r$ |
| $N_g$, Casimir part of $\mathfrak D$ | (1), integral over $r\ge r_b$. Enough, because good particles start at $r>a_L>r_b$, the shell lies in $r>4M$, and (6.6a) holds. No energy weight is needed |
| $\omega_0$ | $\omega_0\le M_b-M_0$, so only $\mathsf g,\mathsf k$ |
| Lemma 7.6 on $\Sigma_c$ | (1) and (2): $C^1$, $C^0$, $f\le\sigma$, momenta $\le P$ |
| smoothness, compact support of $f$, constraints | "smooth data as in the first paragraph of 7.1" (L560) |

In the limit $\sigma\to0$ the hypotheses of (A) hold with room to spare: $\eta+|M_0-M|\to M^\delta\le\frac12\eta_0$ and $(E^0+\frac g4)N_g-\eta\to(E^0+\frac g4)N^\delta-M^\delta\ge\frac g4N^\delta$.

*The proof (L601 to L607).* The derivatives of $\partial_vr$ and $\partial_ur$ along $\Sigma$ at their zeros are right, so for the shell each has one zero. For other data only the first zeros are used, so extra zeros caused by matter do no harm. Equality of the two zeros belongs to the (H1) case, which allows a minimal sphere. The new $\mathcal T$ lies in $\mathcal V$, since $u(p_1)$ and $v(p_0)$ are close to the old values. On $\{v=v(p_0)\}$, $r$ is close to $2M$. $\Sigma$ and $\Sigma'$ agree in $r\ge r_b$.

*Attempts to break it.* None succeeded.

* Matter on both horizons, between them, or on the bifurcation sphere, with a perturbed metric: computed (see the end). $2M_0'-2M$ was of order $\sigma$ in every case.
* A time-symmetric perturbation with matter on its minimal sphere: harmless now, because the integral is over $r\ge r_b$ only.
* Matter with large energy just inside $r_b$: excluded by $M_b-M_0=O(\sigma)$.
* Matter far out: its energy is part of $M_{ADM}$, its number is at most $\sigma$; it changes only $t_1$, as L480 says.
* Rapidly oscillating $f$: harmless by (7.9).
* Momenta without the common bound $P$: then $T$ is not controlled near the horizons and the proof fails, but such data are not "close" by (2).
* Arbitrary data in the other exterior region: no influence.

## Point 3. The other changes

I compared the two frozen versions myself; the supplied diff is complete. Each changed place is correct: L87 and L171 (the case ($\Phi$4) agrees with (d) in 1.2), L458, L460, L482, L560 to L568, L615 (the script gives 50 passes and no failure, and I12 and I14 to I16 test what is said), L664, L677, L724 to L727. All cross references and equation numbers in the new text point to the right place, and no equation number occurs twice. The only omissions are items 10 to 12 below. I cannot check the statement on the repeated arXiv search in L664.

## Point 4. README and status file

I compared every sentence on Theorem C, Section 7 and the class of data with the text. They agree, and nothing is claimed that is not proved. In particular the README says that the bounds of Theorem C hold only from $t_1$ on and that $t_1$ depends on how far out the matter reaches, and the last item of `open_issues` in the status file states Corollary 7.7 correctly. `status.json` is valid JSON. I did not read the other reports that the two files cite, except report 6, so I cannot confirm what is said about them.

## Point 5. Report 6

* *$t_1$ is not close to its value for the shell:* corrected (L480, L607).
* *Repair A (integral diverges at a minimal sphere):* corrected. The new integral is over $r\ge r_b$ and counts particles; this is all that is needed.
* *Repair B ("smooth perturbations"):* corrected (L482, L597, L677).
* *Citation of Cauchy stability:* removed and replaced by Lemma 7.6, which follows option (b) of that report, with (7.9) in place of DR, Section 10. Correct, see point 1.
* *Smaller points 1 to 15:* all done. The suggested remark that $\mathcal T$ is the domain of dependence of the part of $\Sigma$ between $p_1$ and $p_0$ was not added, but it is no longer needed, because L607 shows $\mathcal T\subset\mathcal V$ directly.

## Smaller points

In the solution:

1. L566: "measured from a fixed sphere": write "measured from a fixed sphere in $\Sigma_c$". (This is the repair for point 1.)
2. L568, L570: $\Sigma_c$ depends slightly on the data, because $s$ does. Say that $\Sigma_c$ is the piece that belongs to the data in question, and that $\mathsf g-\mathsf g_0$, $\mathsf k-\mathsf k_0$ are taken at the same point of $\Sigma$. Also "that lies in the vacuum region" can be read as a statement about the piece; it is needed for the triangle. Write "$s_\pm$ are chosen such that $\mathcal V$ lies in the vacuum region …".
3. L480: "And $\iint|f-f_0|\dots$ is at most $\sigma$" is a hypothesis, but it follows a conclusion ("Then the Hawking masses …") and reads like one. Write "Moreover, let $\iint\dots$ be at most $\sigma$", and move the sentence on the Hawking masses behind it.
4. L480 (and so L599 (1)): "the part of $\Sigma$ with $r\ge r_b$": write "the part of $S$ with $r\ge r_b$". A complete slice also has $r\ge r_b$ in the other exterior region, which by L599 plays no role.
5. L480: "(respectively, if $\delta$ is small)": write "(respectively, if ($\Phi$4) holds and $\delta$ is small)", as in L482 and L597.
6. L595: add "(DR's Proposition 2 and its proof contain no condition on the sign of $\partial_ur$.)"
7. L593: add the reason for $\sqrt L$: $|\partial_{p^A}f|_\gamma=r^2|\partial_{\sqrt L}f|$.
8. L595: "length" means the length in the coordinate $u$ or $v$. DR's statement is for two segments of equal length; that is the case here and should be said.
9. L599: "$M_0$, $\omega_0$ and $\mathfrak d$ are those of a slice $\Sigma'$": add $\eta$. In (2) the double negation is hard to read: "If $\Sigma$ contains the bifurcation sphere or leaves the exterior through the past horizon, then moreover …".
10. L670: "Theorems A, B, C and Corollaries 1.2, 1.3": add Corollary 7.7.
11. L112: the overview of the proofs does not mention 7.6. Add "Section 7.6 reduces the remaining slices to Theorem C (Corollary 7.7)".
12. L728 (Appendix B): $P$ is listed only as the region below $S$; in 7.6 it is the bound for the momenta. Rename one of them or list both. $\sigma$, $\mathsf g$, $\mathsf k$, $\varrho$, $\mathcal V_\tau$, $\mathcal V_*$, $\tau_*$, $\mathsf N$, $d_*$ are not listed.

In the README:

13. Line 3: "the reviews … of all later changes found no gap". Report 6 found no gap in the reduction, but it asked for repairs of the definition of "small" and of a citation that did not state the fact used. More exact: "… found no gap; report 6 asked for repairs in Section 7.6, which led to Lemma 7.6 and Corollary 7.7".
14. Lines 9 and 54: "through the future horizon": add "away from the bifurcation sphere". The second half of the sentence in line 54 shows what is meant, but the first half taken alone is not true for slices through the bifurcation sphere.
15. Line 48: "used only for Theorem C": write "used only for Theorem C and Corollary 7.7".

## What I checked, and how

By hand: every sentence of L480, L482, L560 to L607; Theorem C, Lemma 7.5 and Lemmas 7.1 to 7.4 only as far as needed to see that their hypotheses are met; DR Sections 5, 7, 11 and the appendix with the proof of Proposition 2, in the TeX source, and Sections 8 to 10 more quickly; the slice of arXiv:2609.13394 (source, "The object we perturb").

Scripts, all in `scratch/review_K/`:

* `copy_check_identities.py`: the project's script, 50 passes, 0 failures.
* `k1_symbolic.py`: own derivation of (7.1), (7.2), (7.7) from the curvature of a warped product, of (7.8) from the Hamiltonian $\frac12g^{ab}p_ap_b$, of the weights, of (7.9) and its mirror image, and of $\mathsf k(\partial_s,\partial_s)=\partial_n\ln\Omega$. All pass.
* `k5_norm_and_masses.py`: the relation between DR's norm and $\sqrt L$, the derivatives at the zeros (with matter), the uniform $O(\sigma)$ bound for the Hawking mass.
* `k2_nonlinear.py`, `k2b_conv.py`, `k2c_conv.py`: a numerical solution of (7.7), (7.8) on $\mathcal V$ over a slice through the white hole region, with data that satisfy the constraints and with matter on and between the horizons.
  - The constraints (7.1), which the code does not impose, hold with residuals that fall by a factor of 2.7 to 3.7 when the grid is refined once (17 to 33 points). With a deliberately wrong weight $W$ they do not fall.
  - The largest $|r-r_0|/\sigma$ is 364, 367, 394 for $\sigma=10^{-5},10^{-4},10^{-3}$ (momenta up to 1), so the deviation is linear in $\sigma$.
* `k4_oscillation.py`: $f$ with wave number $k=4,8,16$ and fixed sup norm. $\partial_u\iint Wf$ grows like $k$ (36, 76, 150 in units of $\sigma$), while $\partial_u^2(\ln\Omega-\ln\Omega_0)$ stays at 76, 72, 63. This is the content of step (ii).
* `k3_corollary.py`, `k3b.py`: zeros of $\partial_ur$, $\partial_vr$ and values of $r$ on $\{v=v(p_0)\}$ for slices through the white hole, through the bifurcation sphere and just outside it. $|r-2M|/\sigma$ on $\{v=v(p_0)\}$, and so $|2M_0'-2M|/\sigma$, stays bounded (between 3 and 15 for slices near the bifurcation sphere, about 60 for a slice further inside; the interpolation error in $r$, about $2\cdot10^{-5}M$, hides the effect in one run with $\sigma=10^{-6}$), and the case distinction of the proof is seen as described.

The numerical runs are illustrations on coarse grids, not proofs. For the largest amplitudes ($\sigma=10^{-3}$ for the slice further inside, $\sigma=10^{-2}$ in the scaling test) the computation broke down, because a zero left the computed piece or the data reached $r=0$; these say nothing about the lemma. One set of runs was stopped after about three minutes, before the finest grid (65 points) was finished; only the two coarser grids are quoted.

Not checked: the proofs of Theorem C, Lemma 7.5 and Sections 2 to 6 beyond what is said above; Section 8 apart from the algebra script; the novelty statements; reports 1 to 5; that smooth data satisfying the constraints exist arbitrarily close to those of the shell on every such $\Sigma$ (the text does not claim it, and the corollary does not need it).
