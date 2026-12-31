# Referee report 6: slices through the bifurcation sphere or the past horizon (Section 7.6 and end of 7.1)
Thu Dec 31 18:16:23 UTC 2026

Version reviewed: `reviews/versions/solution_v8draft_1752Z.md`
sha256 `7d53ff25a5aed19c0c8047b88fb519092cd5d3da049a023471a71dbd74abd848` (unchanged at the end of the review)

"DR" is gr-qc/0411075, "l. n" is line n of the reviewed file. Theorem C was taken as given.

## Verdicts

| point | verdict |
|---|---|
| 1. Lemma 7.5 | **correct as written** |
| 2. "Small perturbations" in 7.6 | **correct after a small repair** (one false remark on $t_1$, not used) |
| 3. End of 7.1, italic claim | **correct after a small repair** (the definition of "small" fails at a minimal sphere; "smooth perturbations" must be reworded) |
| 4. Citation of Rendall | **correct after a small repair** (the paper does not state the fact in the form used; it can be derived, or replaced by a short direct proof, see the end) |
| 5. Small changes elsewhere | **correct as written**, except that l. 458 is now out of date and l. 169 omits a case |

**Overall.** Given Theorem C and Cauchy stability, the italic claim at the end of 7.1 holds for every spherically symmetric, asymptotically flat Cauchy surface of the extended shell spacetime and all smooth data close to those of the shell, once the integral in the definition of "small" is restricted to $r\ge r_b$; I found no gap in the geometric reduction itself.

## Point 1. Lemma 7.5

I checked every sentence and could not construct a counterexample.

* *Signs.* (7.1) says that $\Omega^{-2}\partial_ur$ is nonincreasing in $u$ and $\Omega^{-2}\partial_vr$ nonincreasing in $v$. So $\partial_ur<0$ is carried up the ingoing rays from $S$, and $\partial_vr\le0$ up the outgoing ray from $p_1$. I rederived both equations, and the one for $\partial_u\partial_vr$, from the Einstein tensor.
* *Choice of $u_1,v_1$.* The sets $\{u\le u_1,\ v\le v_1$, on or above $\Sigma\}$ are compact and decrease to $\mathcal T$, so they lie in the open set $\mathcal Q$ for $u_1,v_1$ close enough.
* *Degenerate positions.* $p_0\ne p_1$, because $\partial_vr(p_0)>0$; as $\Sigma$ is spacelike, $u(p_1)>u(p_0)$ and $v(p_1)<v(p_0)$.
* *Inner boundary.* $p_1\in\mathcal T\subset\mathcal Q$ forces $p_1$ to be an interior sphere, so $\Sigma$ continues inside $p_1$ and the third piece can meet it.
* *One end.* On the centre $\partial_ur<0<\partial_vr$, so $p_1$ is not on it. The centre starts at a larger $u$ and runs to the future, so it stays away from $\mathcal T$.
* *Second piece.* It stays above $\Sigma$ if its slope is smaller than the minimum of $|dv/du|$ on $\Sigma$ between $p_2$ and $p_0$.
* *Corners.* The corner at $p_2$ is convex, so rounding moves the curve up. The strict inequality $r(p_2)<r(p_0)+\sigma$ leaves room for it. After rounding the corner at $u(p_1)$ the curve still crosses $u=u(p_1)$ with $v>v(p_0)$, where $\partial_vr\le0$.
* *Cauchy surface.* $\Sigma'$ is an acausal curve that differs from $\Sigma$ in a compact set. A causal curve that enters the compact region between them must leave it, and does so through $\Sigma'$.
* *Last claim.* If $u(p_0')\ge u(p_0)$, compare with $(u(p_0'),v(p_0))$; otherwise compare with $p_0$.

The proof uses no vacuum assumption. Numerically the construction, carried out literally, worked in exact Kruskal and in computed Einstein–Vlasov spacetimes with matter on the horizons (see "What I checked").

## Point 2. "Small perturbations"

* *Formulas and zeros.* Correct. With matter, the derivative of $\partial_vr$ along $\Sigma$ at a zero is $\frac{b\Omega^2}{4r}-4\pi r(aT_{vv}+bT_{uv})$, and that of $\partial_ur$ is $-\frac{a\Omega^2}{4r}+4\pi r(aT_{uv}+bT_{uu})$. So the zeros stay simple, and unique near the old ones, when $T$ is small. Uniqueness is not needed: taking the first zero of each function going inwards suffices.
* *Case distinction.* Complete; equality of the two zeros belongs to the (H1) case.
* *Domain of dependence.* The compact piece is chosen correctly, although the text does not say why: $\mathcal T$ is exactly the future domain of dependence of the part of $\Sigma$ between $p_1$ and $p_0$. So the old $\mathcal T$ lies in the interior of the domain of dependence of any compact piece with $p_1,p_0$ in its interior. This sentence should be added.
* *New slice.* $M_0'$ is close to $M$. $M_b,M_{ADM},N_g,\mathfrak D,t_1$ agree for $\Sigma$ and $\Sigma'$, because all particles counted as good cross at $r>a_L>r_b>r(p_2)$. $\omega_0'\le M_b-M_0'$ is small. All hypotheses of Theorem C hold.
* **Repair.** "They are close to their values for the shell as in 7.1" is false for $t_1$, and 7.1 does not claim it. $t_1$ depends on $R_f$. Example: on the asymptotically flat slice $t=b\ln(r/r_b)$, a blob of arbitrarily small mass at radius $R$ gives $t_1\approx b\ln(R/r_b)$. Nothing uses this. Say that the first four quantities are close, and that $t_1$ is finite but depends on the support of the perturbed $f$.

## Point 3. The claim at the end of 7.1

*No type of Cauchy surface is left out.* In global null coordinates $U,V$ that agree with Kruskal coordinates near the horizons, a spherically symmetric Cauchy surface is a graph $V=V_S(U)$, strictly decreasing from $+\infty$ to $-\infty$, since it meets every line $U=const$ and $V=const$ exactly once. It crosses $U=0$ at some $V_0$. $V_0>0$ is the case treated in 7.1; $V_0=0$ and $V_0<0$ are the two cases of 7.6.

*$t\ge t_1$ makes sense.* $Y_0$, the chart and $S\cap\{r\ge r_b\}$ are common to both slices, and $t_1$ is the maximum over a compact set.

**Repair A (definition of "small").** "The meaning given above" includes that $\iint E_S|f-f_0|\,dr\,dq_S\,dL$ over the part of $\Sigma$ outside $p_0$ is small. With proper length $s$ on $\Sigma$, $q_S=p_s/(dr/ds)$. If $p_0$ is a minimal sphere, then $dr/ds=0$ there and $E_S$ grows like $1/|s-s_*|$, so the integral **diverges logarithmically whenever there is matter at $p_0$, however small $f$ is**. This happens for every time-symmetric perturbation of the completed slice $t=0$ with matter on its outermost minimal sphere. I confirmed it numerically for amplitudes $10^{-4},10^{-6},10^{-8}$. Read literally, the claim is true but excludes these perturbations, although 7.6 is meant to cover them.
The repair costs nothing: the integral is needed only over $\Sigma\cap\{r\ge r_b\}$. Inside, only the masses enter, and they are controlled by the metric.

**Repair B ("smooth perturbations").** Theorem C needs smooth data, but no shell of the family is $C^\infty$, because of the factor $(L-L_0)_+^l$. So $f^\delta+h$ with smooth $h$ is never smooth, and a reader who takes "smooth perturbation" to mean smooth $h$ gets a statement that is not proved. Write "all smooth data that are sufficiently close to those of the shell", as in l. 478.

Suggested text: *"on every spherically symmetric, asymptotically flat Cauchy surface of the maximally extended spacetime of the shell, all smooth data that are sufficiently close to those of the shell lead to …"*, and *"Here 'close' has the meaning given above, with the integral of $E_S|f-f_0|$ taken over $\Sigma\cap\{r\ge r_b\}$ only. In addition, on a compact piece of the slice that contains the part between the two horizons (or the bifurcation sphere) in its interior, and on which the shell is vacuum, …"*. It would be clearer as a numbered corollary in 7.6 with its own definition of "small".

## Point 4. The citation

What gr-qc/9604001 says:

* *After Theorem 1.1:* "The local existence theorem can be supplemented by a statement that the solution depends continuously on the data. **This is not stated in full generality here; only some statements for asymptotically flat data are given.**" Those statements are a common existence time $[0,T)$ and uniform bounds for families of data bounded in a weighted Sobolev space ($s$ "sufficiently large"), on $\mathbb R^3$. They are bounds, not continuity.
* *Section 4 (a sketch):* it needs $s\ge7$ and bounded momenta. It says that $\|u-u'\|_{H^{s-1}}$ is bounded by the same norm of the difference of the data if both solutions are bounded in $H^s$, that "a similar estimate can be obtained" for the reduced Einstein–Vlasov system, and that the domain of dependence can be used to localise.
* *Theorem 1.1* itself is for smooth data with $f$ of compact support on the tangent bundle.

So the principle is there for this system, and the text's conditions (high Sobolev norm, momenta in a fixed compact set) are consistent with it. The form used, on a compact region that is not close to $\Sigma$, is not stated there. For slices through the bifurcation sphere the local version is enough, since $\mathcal T$ shrinks to one sphere. For slices through the white hole region one needs finitely many local steps.

**Repair.** Either
(a) say this: "Rendall states the local version for asymptotically flat data after Theorem 1.1 and sketches the proof in Section 4; by finite speed of propagation and finitely many steps it gives the statement for $\mathcal T$"; a more precise reference seems to be Corollary 24.10 of Ringström's book *On the Topology and Future Stability of the Universe*, which arXiv:1402.7085 (already in `sources/`) cites for Cauchy stability of the system with a cosmological constant (I have not opened the book); or
(b) use the direct proof at the end of this report. It needs only DR, which is already cited, and no Sobolev norm.

## Point 5. Small changes elsewhere

* *GRS (1.10) almost everywhere (l. 169):* correct. The equation is $e^{-2\lambda}(\mu''+(\mu'-\lambda')(\mu'+\frac1r))-e^{-2\mu}(\ddot\lambda+\dot\lambda(\dot\lambda-\dot\mu))=8\pi q_f$, which is linear in $\mu'',\ddot\lambda,\dot\mu$. By Lemma 2.3 $\mu_n'$, $\dot\lambda_n$, $\mu_n$ are uniformly Lipschitz ($\dot\mu_n$ is bounded because $\partial_t\mu_n'$ is bounded and vanishes outside the support of the matter). The derivatives converge weakly-*, the coefficients uniformly.
* *"The shell itself is one of the solutions considered" (l. 110):* correct, since ($\Phi$4) is assumed there.
* *Header, item 4 of Section 10, Appendix B row:* correct, up to items 7, 8 and 14 below.
* *Section 8:* a copy of the current `check_identities.py` gives 37 passes, not 36. The script was changed after this version was frozen (I13 was added).

## Smaller points

1. l. 480: "every asymptotically flat Cauchy surface": add "spherically symmetric".
2. l. 480: "near the horizons" suggests two separate small pieces. The piece must contain the whole part of the slice between the two horizons.
3. l. 480: "what lies beyond the second exterior horizon plays no role": add "apart from a neighbourhood of that horizon", since the compact piece must reach beyond $p_1$.
4. l. 480: for slices without (H1), $\mathfrak d$ in (B) must be formed with $\omega_0'$. Say so, and say that $M_0'$ and $\omega_0'$ depend on the choice of $\Sigma'$.
5. l. 458: "The only cited result is the extension principle" is no longer true. Write "Apart from Cauchy stability, used only in 7.6, …". The title of Section 7 and "slices that cross the future horizon" are also too narrow now.
6. l. 558: "as in 7.1" should be "as in the first paragraph of 7.1; (H1) is not assumed".
7. l. 558 and l. 679: in Lemma 7.5 $p_0$ is a sphere with $\partial_ur=0<\partial_vr$, not a marginally trapped one, and $S$ is the part outside it. Say that $p_0$ and $S$ have a new meaning in 7.6, also in Appendix B.
8. l. 558: say that $\mathcal T$ is defined as a subset of the $(u,v)$ plane.
9. l. 558, 562: $\sigma$ is the size of the perturbation in 7.1 and a length in Lemma 7.5, and both occur in "Small perturbations". Rename one.
10. l. 562: the formula for $\partial_u\partial_vr$ does not follow from (7.1) alone. Write "and the remaining Einstein equation gives".
11. l. 562: "outside these" should be "outside both of them".
12. l. 562: "the argument of 7.1 applies" is only true with Repair A, because $p_0$ may be a minimal sphere with matter on it.
13. l. 169: "If $\Phi$ is locally Lipschitz": add "or if ($\Phi$4) holds", as in (d) of 1.2; Corollary 1.3 needs this case.
14. l. 632: "for a shell that is not smooth" applies to all shells (Repair B). Write "since the shells are not $C^\infty$, this means smooth data close to them".
15. l. 570: update the number of checks if the new version of the script is kept.

## What I checked, and how

By hand: every sentence of Lemma 7.5 and of the two paragraphs, the classification of Cauchy surfaces, the hypotheses of Theorem C for $\Sigma'$, the limit argument for GRS (1.10), and the direct proof below. I read the cited passages in the TeX sources of gr-qc/9604001, gr-qc/0411075, 2204.10620 and 1402.7085, and confirmed that the supplied diff is accurate.

Scripts and outputs in `scratch/review_I/`:

* `formulas.py`: (7.1), the $\partial_u\partial_vr$ equation and the derivatives along $\Sigma$ at the zeros, derived from the Einstein tensor of $-\Omega^2du\,dv+r^2d\Omega^2$.
* `kruskal_lemma75.py`: the construction of the proof in exact Kruskal, for four slices through the past horizon and four at or near the bifurcation sphere. All claims of the lemma hold where it applies; otherwise (H1) holds on $\Sigma$.
* `ev_doublenull.py`, `ev_strong.py`: Einstein–Vlasov evolution with massive particles in double-null gauge above a slice, with matter on the horizons, then the construction of $\Sigma'$.
  - White hole slices: $M_0'-1=-0.00025,-0.00050,-0.00090$ for amplitudes in the ratio $1:2:4$, stable to about $10^{-5}$ between two resolutions.
  - Bifurcation sphere: with outgoing matter $\partial_ur$ vanishes first and the lemma applies; with ingoing matter (H1) holds on $\Sigma$; with time-symmetric matter both zeros coincide.
  - The lemma also held in three runs where the Hawking mass on the slice varied by 6 to 10 per cent.
  - Limits: (7.1) holds in the evolved region only up to small positive values (particle noise): below $5\cdot10^{-6}$ in the white hole runs with small amplitude, and at most $1.3\cdot10^{-3}$, or 8 per cent of the largest negative value of the same quantity, in the other runs. In some runs with still larger amplitudes a zero left the computed patch, so the lemma was not tested there.
* `small_norm.py`: the divergence in Repair A.
* `supnorm_test.py`: $f$ multiplied by white noise in phase space, with the same sup norm. $M_0'$ and $r$ on $v=v(p_0)$ still change in proportion to the amplitude, which supports the direct proof below.
* `t1_example.py`: the example for $t_1$.

Not checked: Theorem C and Sections 7.1–7.5 beyond what 7.6 uses, Section 2 apart from l. 169, the proofs in Rendall's paper, Ringström's book, and the other scripts of Section 8. The full chain from perturbed data on such a slice to late times was not simulated.

## A direct proof of the stability statement (option (b) of point 4)

*Claim.* Let $N$ be a compact piece of $\Sigma$ with the old $p_1,p_0$ in its interior and with the shell vacuum near it. Near $N$ let $|\mathsf g-\mathsf g_0|_{C^1}+|\mathsf k-\mathsf k_0|_{C^0}\le\varsigma$ and $f\le\varsigma$, with $f=0$ for momenta larger than a fixed $P$. For small $\varsigma$ the perturbed development contains the future domain of dependence of $N$, and there $r,\ln\Omega$ and their first derivatives differ from those of the shell by at most $C\varsigma$.

*Proof.* Let $s$ be a coordinate on $\Sigma$ near $N$, increasing outwards, $N=\{s_-\le s\le s_+\}$. In both solutions take the null coordinates with $u=-s$, $v=s$ on $\Sigma$, and let $\Delta=\{u+v\ge0,\ u\le-s_-,\ v\le s_+\}$, $\Delta_\tau=\Delta\cap\{u+v<\tau\}$. On $N$, $\Omega^2=\mathsf g(\partial_s,\partial_s)$, and the derivatives of $r$ and $\ln\Omega$ normal to $\Sigma$ are components of $\mathsf k$. So $\psi=(r,\ln\Omega,\partial r,\partial\ln\Omega)$ is $C\varsigma$-close to $\psi_0$ on $N$.
Suppose $\Delta_\tau\subset\mathcal Q$ and $|\psi-\psi_0|$ is at most a fixed small constant there. By the geodesic equation and the mass shell relation, $|\frac{d}{d(u+v)}(p^u+p^v)|\le C(p^u+p^v)$, so the momenta stay below $CP$ and $T_{ab}\le C\varsigma$. Integrate the wave equations for $r$ and $\ln\Omega$ (DR, Section 5) along the null rays from $N$. Gronwall's inequality gives $|\psi-\psi_0|\le C\varsigma$ on $\Delta_\tau$ with $C$ independent of $\tau$.
Given these bounds, (7.1) bounds $\partial_u^2r,\partial_v^2r$. The argument of DR, Section 10, then bounds the first derivatives of $f$ and the second derivatives of $\Omega$. (DR bound $\partial_u^2r$ by dividing by $\partial_ur$, but (7.1) gives it without a sign condition; the rest of the argument uses none.) DR's Proposition 2 gives a solution in characteristic rectangles whose size depends only on these bounds. So $\mathcal Q$ contains a neighbourhood of every point of the upper boundary of $\Delta_\tau$ (start with a slightly larger $N$ to include the edges), and $\tau$ can be increased until $\Delta$ is exhausted. $\square$

By the formulas in point 2 the derivatives of $\partial_ur,\partial_vr$ along $N$ are then $C\varsigma$-close as well, so the zeros stay simple and close to the old ones. Moreover $\mathcal T\subset\Delta\subset\mathcal Q$ and $|r-2M|\le C\varsigma$ on $\mathcal T\cap\{v=v(p_0)\}$. This is all that 7.6 needs. "Sobolev norm of high order" can then be replaced by "$f$ is small in the sup norm", and the citation of Cauchy stability can be dropped.
