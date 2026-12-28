**PASSED AFTER MINOR FIXES**: m1 (justify $s_1,s_2,\tau_1>0$ on the axes by (S1)), m2 (restrict Remark 1 to $\mathbb T^3$- and reversal-invariant perturbations), m3 (justify (2.7) for general vacuum perturbations, not only for the CHT family). I found no gap in the proof of Theorem 2.1.

# Review of Part 2, `solution/part2_j0.md`, round 1

Version reviewed: md5 `b64b969fc821080e369422d0c86a257e`, modified 2026-12-27 02:39:15, unchanged when this report was written. Part 1 was read in its version of 03:07:10.

How a step was checked:

* **H**: re-derived by hand from the text.
* **E**: my own computation in exact arithmetic. When it is done at sample points it is strong evidence, not proof. Of these checks only `det_field.py` proves an identity.
* **N**: my own computation in floating point or multiprecision. This is evidence, not proof.
* **A**: the author's script, run unmodified.
* **R**: only read.

My scripts are in `/workspace/scratch/review_j0/`. Letters (a)-(k) are the points of attention in the task.

## 1. Table of steps

| Step | Checked how | Result |
|---|---|---|
| Extension of Theorems 1.3, 1.6, 1.7 to $\ell=0$, $0<t<1$ | H | Correct. At a free point the timelike vector $cT+b_\phi\partial_\phi+b_\psi\partial_\psi$ has $c\ne0$ because $f>0$. The frame change $J_p$ is still smooth. Parts (a), (c) of the proof do not use $t<t_*$. See c1. |
| (a) Lemma 2.2 | H | Correct. First pass: $F'$ integrable, $u=O(r^{-2})$. Second pass: $F=O(r^{-6})$ has a finite first moment. |
| (b) §2.2, covectors | H | Correct. Boundary terms are $O(R^{-4})$ in the first integration and $O(R^{-2})$ in the second. On the edges the fluxes carry the factors $PR_0^2a_1$ and $QR_0^2a_2$, which vanish there. The density is real and positive because $\det\widehat g_t=-\det G\,\det\gamma$. |
| (c) Class $\mathcal C$, Lemma 2.3 | H | Correct, including smoothness at the corners, the horizon condition with $\dot K\neq0$, the cone constants and the decay. |
| (d) 2.4(a), (b), (2.1) | H, N (`weyl_check.py`, `offdiag.py`) | Correct, also with $E\ne0$. |
| (d) 2.4(c), (2.2), global coordinates $(\rho,z)$ | H, E (trace identity in `sigma_general.py`), N (`weyl_check.py`) | Correct, including the sign of $z$ and the monotonicity. See c2. |
| (d) 2.4(d), (2.3), (2.4) | H, E (`sigma_general.py`), N (`weyl_check.py`, `positivity.py`) | Statements correct. The reason given for $s_1,s_2,\tau_1>0$ is incomplete: **m1**. |
| (e) 2.4(e), (2.5) | H, N (`asym.py`, all four CHT directions, $r$ up to 3000) | Correct. |
| (f) Step 1, gauge field $V$ | H, N (`offdiag.py` for (2.6), `S_corners.py`) | Correct at the corners, open edges and infinity. |
| Step 2, (2.7), (2.8) | H, E (`sigma_general.py`, `phi_identity.py`, at random jets) | Correct. The support given for (2.7) is too narrow: **m3**. |
| (g) Step 3, subharmonicity | H, E (`subharm_exact.py`, 5 points on a true Ricci-flat tangent; the control fails as it should) | Correct. |
| (g) Step 4, bounds on $S$ | H; N at the corners $(1,1)$, $(1,0)$ and on the edges $x=1$, $j=0$, $j=1$ (`S_corners.py`) | Correct. The inequality $\min(1-s,s^2)\le2s\sqrt{1-s}$ holds even with constant 1. |
| (h) Step 5, maximum principle | H | Correct. |
| Step 6, $\mathsf M(h)=0$ | H | Correct. |
| (c) Lemma 2.5, comparison tangents lie in $\mathcal C$ | H, E (`ricci_Q.py`: $\mathrm{Ric}=0$ over $\mathbb Q$ at 10 points; `hpos.py`), A | Correct. See c3, c4. |
| (k) (2.9) and the AM-GM argument | E (`det_field.py`: identity in $\mathbb Q(u,t)$), N (`det_metric.py`: from the metric alone, 4 points, 14 digits), A | Correct. |
| (i) Linear algebra at the end | H | Correct. $\mathsf A$ is onto $\mathbb R^4$ from a space of dimension at most 4, so it is injective. Hence $\mathsf M(h)=0$ gives $\mathsf L(h)=0$. |
| (j) Corner singularities of $V$ | H | Correct. $v$ is Lipschitz and the set has codimension 4. See c5. |
| Remarks | H, R | Remark 1 claims too much: **m2**. Its description of the theorem in [HY] is accurate. |
| The conclusion itself | N (§4) | No zero eigenvalue of $\mathcal W_2$ found for 14 values of $t$ from 0.02 to 0.999. |

## 2. Findings

### Fatal or major

None.

### Minor: the text must be changed

**m1. Positivity of $s_1,s_2,\tau_1$ on the axes (2.4(d)). Repairable by one citation.**

> "For the background $s_1,s_2,\tau_1>0$ on $\mathcal R$: $f$ is positive definite at free points and on the open horizon edge, and on the axes and at the corners the cone constants are not zero."

A cone constant controls only the *collapsing* field. It gives $s_2>0$ on $x=\pm1$ and $s_1>0$ on $j=0$. It does not give:

* $s_1>0$ on $x=\pm1$, including the corners $(\pm1,1)$;
* $s_2>0$ on $j=0$.

So $\tau_1=s_1s_2>0$ on these edges is not shown. Continuity from the free points gives only $\ge0$. The missing statement is that the circle that does not collapse is spacelike on the axis.

It is used for the smoothness of $a^B$ (division by $\tau_1$), for (2.4), and for $f^{\phi\phi}=O(1/j)$, $f^{\psi\psi}=O(1/P)$ in Step 4. From the written text I could not follow this step, so by the rule of the review it counts as a gap in the text. It does not affect the verdict, because the statement is true and already available:

* The present (S1) in Part 1 states it: $s_1=p_1$, $s_2=p_2$, $\tau_1=p_3$ are positive on all of $\mathcal R$. I ran its certificate `verify_seed_positivity.py`; it passes.
* [CS] prove $g^{tt}<0$ including the axes for all nonextreme parameters, and $g^{tt}=-\tau_1/((1-j)R_0^2)$.

*Fix:* replace the reason by "by (S1), where $s_1,s_2,\tau_1$ are called $p_1,p_2,p_3$".

**m2. Remark 1 claims too much. Repairable by wording; not used in the proof.**

> "The proof gives a linearized uniqueness statement for every nonextremal balanced PS ring, at fixed $\kappa$, $\Omega_\phi$, $\Omega_\psi$ and fixed periods."

* The proof covers only $\mathbb T^3$- and reversal-invariant perturbations. Without this restriction the sentence contradicts the project's own result: the zero modes of character $\pm N$ (end of §1.5, and §3.5) are Ricci-flat perturbations at the same $\kappa$, $\Omega$ and periods.
* For balanced rings with $\Omega_\psi\ne2\Omega_\phi$ the encoding of Part 0 does not apply as written. One has to replace $\Omega_tZ$ by $\Omega_\phi\partial_\phi+\Omega_\psi\partial_\psi$.

*Fix:* "... uniqueness modulo gauge among $\mathbb T^3$- and reversal-invariant perturbations in $\mathcal C$ ... (if $\Omega_\psi\neq2\Omega_\phi$, use $\Omega_\phi\partial_\phi+\Omega_\psi\partial_\psi$ in place of $\Omega_tZ$ in the encoding)".

**m3. Equation (2.7) is supported only for the CHT family. Repairable; derivation below.**

> "the equation holding to first order in $\varepsilon$ for $\Phi'_\varepsilon$. (With the normalization (2.3), checked exactly in `verify_sigma_model.py`.)"

The proof needs (2.7), to first order, for *every* $h\in\mathcal C$. The script tests only members of the CHT family. [HY] states the identity without derivation, and the author did not open [Mais]. The statement is correct: I derived it by hand (below) and tested it in exact arithmetic at 6 random vacuum 2-jets (`sigma_general.py`), where a doubled normalization of $\chi$ fails as it should.

*Fix:* add a derivation such as this one. In coordinates with $\gamma=e^{2\nu}(d\rho^2+dz^2)$, $R_{IJ}=0$ reads $\partial_a(\rho\,G^{-1}\partial_aG)=0$.

1. Its $(t,A)$ entry is $-\partial_a\big(\frac{\tau_f}\rho f_{AB}\partial_aa^B\big)=0$. So (2.3) is closed, and $da^B=-\frac\rho{\tau_f}f^{BA}*d\chi_A$.
2. With item 1, its $(A,B)$ entry is $E^A{}_B:=\partial_a(\rho f^{AC}\partial_af_{CB})+\frac\rho{\tau_f}f^{AC}\partial_a\chi_C\,\partial_a\chi_B=0$.
3. $d(da^B)=0$ gives $e^B:=-\partial_a\big(\frac\rho{\tau_f}f^{BA}\partial_a\chi_A\big)=0$.
4. With $\mathsf N=\begin{pmatrix}1&-\chi^T\\0&1\end{pmatrix}$ one has
$$\mathsf N\,\partial_a(\rho\,\Phi^{-1}\partial_a\Phi)\,\mathsf N^{-1}=\begin{pmatrix}-\mathrm{tr}E&\tau_f\,e^Tf\\e&E\end{pmatrix}=0 .$$

These are algebraic identities, so they hold over $\mathbb R[\varepsilon]/\varepsilon^2$, which is what Step 2 needs. I also tested item 4 and the two entries in items 1 and 2 in exact arithmetic at 6 random jets of $f,\chi,a$ (`phi_identity.py`).

### Cosmetic

* **c1.** First paragraph of Part 2. Theorem 1.6 lists subspaces by sets of characters. The subspace "$\ell=0$ and $\widehat{\mathcal J}$-invariant" of Theorem 2.1 is not among them. The proof is the same, because $\mathcal W_s$, $V$ and the pairing commute with $\widehat{\mathcal J}^*$. One sentence is enough.
* **c2.** 2.4(c), "$w=z+i\rho$ is holomorphic". With $dz=*d\rho$ and the stated convention for $*$, $w$ is antiholomorphic for the orientation $dx\wedge dj$ and holomorphic for the opposite one. Harmless.
* **c3.** Lemma 2.5, last bullet. For the CHT family the script checks the end only through $G_{\phi\phi}$, $G_{\psi\psi}$ and $G_{tt}$. The meridional part follows from the cone constants on $x=-1$ and $y=-1$. Say so.
* **c4.** Lemma 2.5. Lemma 0.2 is for a one-parameter family. Here there are four parameters. Apply it along each parameter line through $\mathsf p_0$, since only first derivatives are used.
* **c5.** End of the proof. Say which weak form is used. With one derivative on $v$, the bound $|\widehat\nabla v|\le C$ and $\int|\widehat\nabla\chi_\epsilon|=O(\epsilon^3)$ suffice.
* **c6.** Lemma 2.5, "verified by exact algebra, as identities in $(x,y,\mu,\nu,\lambda)$". This is not accurate for the first two bullets; see §3.
* **c7.** Several letters have two meanings: $\nu$, $\mu$, $\tau$, $\chi$, $C$, $X$.

## 3. Scripts against the text (point (k))

All the scripts named in Part 2 pass.

| Script | What it does | Difference from the text |
|---|---|---|
| `verify_cht_exact.py` | Exact, all five variables: cancellation of poles, axis and horizon conditions, cone constants, $\kappa$ | End: only $G_{\phi\phi}$, $G_{\psi\psi}$, $G_{tt}$ (c3). It does not check $H(x,y)>0$, which the text takes from [CHT, App. A]. My `hpos.py` finds no violation at 20000 exact points. |
| `verify_cht_is_ps.py` | Exact on the balanced subfamily | The three off-diagonal components are compared through squares, with signs at one point. This is enough, since $a^2=b^2$ in a field gives $a=\pm b$. |
| `verify_cht_ricci_modp.py` | 25 random points over a finite field | None. |
| `verify_cht_rank.py` | (2.9), exact in $\mathbb Q(u,t)$ | The factor lists are compared with the closed forms at two rational points only. My `det_field.py` and `det_metric.py` confirm (2.9) independently. |
| `verify_sigma_model.py` | (2.3), (2.7) at 12 points of the CHT family, (2.8) symbolically | Too narrow for its use in Step 2 (m3). |

## 4. Attempts to break the proof

None of these succeeded.

1. **A zero of $\mathsf D$.** Excluded by (2.9), which I confirmed in two independent ways.
2. **A comparison tangent with $\mathsf L(h)=0$ but $\mathsf M(h)\ne0$.** It would contradict Lemma 2.4. The determinant of $\mathsf L$ on the four CHT tangents has one sign on an exact $59\times59$ grid in $(u,t)$, with minimum absolute value 697.6 in logarithmic variables (`detL.py`, `detL_field.py`).
3. **Unbounded $S$ at a corner.** For the two CHT directions that preserve the rod lengths, $S,\alpha,\beta$ stay bounded down to squared distance $10^{-6}$ from $(1,1)$ and $(1,0)$. At $x=-1$, where $\dot\chi\ne0$ for these directions, $S$ blows up. So the hypothesis $\mathsf L(h)=0$ is really needed there.
4. **Off-diagonal meridional terms, $E\ne0$.** (2.2), (2.3) and (2.6) hold to relative error $2\cdot10^{-17}$ or better.
5. **Logarithms at the end.** $\dot z$ may grow like $\log r$ according to the estimate; this is covered by the hypothesis of Lemma 2.2. For the four CHT directions $\dot z$ stays bounded.
6. **Sources of $W_1v$ on the corner circles.** Excluded: $v\in W^{1,\infty}$ and the circles have codimension 4.
7. **A zero mode found directly.** I discretized $\mathcal W_2$ on $\mathbb T^3$- and reversal-invariant fields with spectral elements, without using any result of Part 2, and looked for a zero eigenvalue.

Results of attempt 7. "Index" is the number of negative eigenvalues beyond those forced by the Lorentzian fibre pairing. The size of the eigenvalues depends on my choice of weight; only their sign and vanishing have a meaning.

| $t$ | Eigenvalue nearest 0 | Polynomial degree | Index |
|---|---|---|---|
| 0.02 | $-3.876$ | 7 | 2 |
| 0.05, 0.1, 0.2, 0.35 | $-4.047,\,-4.151,\,-4.174,\,-3.893$ | 6 | 2 |
| 0.5, 0.65 | $-3.255,\,-2.629$ | 6 | 2 |
| 0.8, 0.9 | $+1.845,\,+1.132$ | 6 | 2 |
| $t_*=0.94585\ldots$ | $+0.790$ | 13 | 2 |
| 0.97 | $+0.600$ | 6, graded mesh | 2 |
| 0.985 | $+0.450$ | 8, graded mesh | 2 |
| 0.995 | $+0.319$ | 8, graded mesh | 2 |
| 0.999 | $+0.200$ (0.240 at degree 6, not converged) | 7, graded mesh | 2 |

* The change of sign between $t=0.65$ and $0.8$ is not a crossing. Two branches exchange the role of nearest eigenvalue: $-2.63,+3.07$ at 0.65 and $+1.84,-2.16$ at 0.8.
* From $t=0.985$ on, the index was computed at lower degree (5 to 7) than the eigenvalue shown. At $t_*$ it was computed at degrees 5 and 7 on the graded mesh.
* The bilinear form reproduces pure-gauge identities to $4\cdot10^{-6}$ or better at $t_*$.
* The method can detect a zero mode: at $t=0.5$, multiplying the curvature term by a factor between 0.5 and 0.75 moves an eigenvalue through zero, and the index changes from 1 to 2.
* This is floating-point evidence at 14 values of $t$. It is not a proof and says nothing about values in between.

## 5. Not checked

* The proofs in Part 1. I checked the statements quoted by Part 2 and the extension to $\ell=0$, $0<t<1$.
* (S1)-(S4), beyond numerical cross-checks and running the positivity script.
* The derivation in [HY] and the paper [Mais], which I did not open.
* Parts 3 to 5, except the two places in Part 3 that invoke Theorem 2.1 (Lemma 3.3 and Proposition 3.5). Both apply it to the $\ell=0$ component of a field in $\mathcal X_{(N)}$, which is within its scope.
* The reversal-odd sector. Theorem 2.1 does not claim it.
* The covector statement numerically; I checked §2.2 by hand only.
* The eigenvalue test for $t<0.02$ and $t>0.999$.
* Whether the determinant of $\mathsf L$ on the CHT tangents is nonzero beyond the grid. The proof does not need this.
* $S$ numerically near $x=-1$ and the corner $(-1,1)$ under the hypothesis $\mathsf L(h)=0$; by hand only.
* Novelty relative to the literature.

## 6. Disclosures

* I read `log.md`, `plan.md` and `status.json`. From the log I knew that the review of Part 1 ended "passed after minor fixes". I did not open that review.
* Several runs of the eigenvalue test exceeded the guideline of about a minute, the longest 244 s. Some used 2 to 4 threads per process.
* Discarded results of my own:
  * the interpolation output of `detL.py` (its own test point failed);
  * the index counts of `graded.py` (4, 7, 8 at $t=0.985$), which I attribute to cancellation near the horizon; `graded_K.py`, in the co-rotating frame, gives 2 each time;
  * the control in `gal_check.py`, which cannot fail and therefore shows nothing; `cone_repr.py` replaces it;
  * the claim in the output of `det_exact.py` that a grid proves (2.9); `det_field.py` replaces it.
