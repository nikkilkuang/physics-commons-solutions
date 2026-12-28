**Verdict: PASSED AFTER MINOR FIXES.** I found no fatal gap in Parts 0 and 1. Three small holes need one to three added sentences each (M1–M3). The rest are wording points (C1–C11).

* **M1**: Lemma 0.1, positivity of the angular block at the horizon. The stated reason does not imply the claim. The claim is true; a repair and an exact certificate are given below.
* **M2**: the adapted fibre metric $b$ depends on $t$ through $E_t$. The text does not say so.
* **M3**: Prop. 1.4(2), why $\mathcal W_{s,t}$ maps $\mathcal X^2$ to $\mathcal Y^0$ for $t\ge t_*$ is not said.

# Review of `solution/part1_B4.md` (Parts 0 and 1), round 1

**What I read.** `task.md`, the file under review, §I.1, II.1, II.3 of the prior `proof.md`, the scripts in `solution/verify/`, and, for the cited inputs only, the local sources of [PS], [CCG] and [CS]. I did not open `plan.md`, `log.md`, earlier reviews, or Parts 2–4 (these files appeared in `solution/` while I was working).

**How I worked.** I re-derived each step by hand. For formulas I wrote my own code: PS metric typed from the PS paper, truncated Taylor jets for Christoffels, Riemann, $W_1$, $W_2$, and no import from the author's modules. It is in `/workspace/scratch/review_B4/`; script names are given in brackets. The author's scripts all pass on copies.

## 1. Table

| Item | How checked | Result |
|---|---|---|
| (S1) | Author's script run. $H>0$ and positivity of the angular block re-proved exactly with my own substitution [`t07`, `t12`, `t12b`] | OK (C5) |
| (S2) | Cone formula re-derived, script run | OK |
| (S3) | Formula for $\kappa$ re-derived and matched to the script output by hand; cone condition with $\kappa=1$ tested [`t04`] | OK |
| (S4) | Inversion argument re-derived line by line; decay measured in Cartesian components, 2 values of $t$, 4 directions, $r=10^3$ and $10^4$ [`t06`] | OK |
| (S5) | Compared with the prior text: quoted correctly. Tested numerically only (18 values of $t$, 1200×1200 grid; Newton for $t_*,z_*$) [`t05`, `t02`] | Accepted as quoted |
| Smoothness criterion (0.1), corners | Re-derived (Hadamard division on the quadrant, cone condition up to the corner) | OK |
| Encoding $E_t$, $R$, $\mathcal J$ | Re-derived by counting $\tau$-slots | OK |
| Lemma 0.1 | Re-derived; $\mathrm{Re}\,\widehat g_t>0$ near $\mathcal H$ tested | Claim true, **reason incomplete (M1)** |
| Lemma 0.2 | Re-derived (flow of $V_t$, $F_t\circ F_t^{-1}$) | OK |
| §0.3: (0.2)–(0.4), scaling, duality, density | Re-derived; Hardy constant $((n-2)/2)^{-2}=1$ for $n=4$ | OK |
| (1.1) | Re-derived; checked numerically for $\ell=7$ at one point, rel. error below $10^{-14}$ [`t01`] | OK |
| Lemma 1.1 | Re-derived; the [CS] input re-proved exactly [`t12`] | OK |
| Lemma 1.2 | Re-derived; tested for $W_1,W_2$, $c=i$ and $c=0.3-1.7i$, random metric and PS metric, rel. error below $2\cdot10^{-15}$ [`t03`] | OK |
| Theorem 1.3 (a), (b), (c), gluing | Re-derived. (a): direct test that the encoded operator maps Cartesian-smooth fields at $\mathcal H$ to Cartesian-smooth fields, with a control [`t10`]. (b): symbol scanned over the exterior [`t13`]. (c): coefficients measured to $r=10^4$ [`t14`] | OK (C1) |
| Prop. 1.4 | Re-derived, all exponents | OK after **M3** |
| Prop. 1.5 | Re-derived | OK |
| Theorem 1.6 and second proof | Re-derived; formal symmetry of $W_2$ checked, $4\cdot10^{-15}$ [`t13`] | OK (C2, C3) |
| Theorem 1.7 | Re-derived, including the range claim | OK (C4) |
| (1.3), parity and reality of $M$ | Re-derived; compared with brute force at 3 points, $\ell=1,11$, rel. error below $3\cdot10^{-13}$ [`t02`] | OK |
| Lemma 1.7a | Re-derived line by line; recomputed with own code | OK (C6) |
| Adapted metric, (1.4) | Re-derived; $b_0$ constructed numerically, Hermitian part of $M_0$ has eigenvalues $-4a$ (vector $v_0$) and otherwise $\ge-2.0197a$, bound $-(2a+\eta)=-2.0597a$ [`t08`] | OK after **M2** |
| $I_N$ | Re-derived | OK |
| Theorem 1.8, Step 1 | Re-derived; attempt to break it at the edges and at infinity failed [`t11`] | OK (M2, C4) |
| Theorem 1.8, Step 2, cases (a), (b), (c) | All constants re-derived; tested on the true metric with a Galerkin code, $N=2^{12}..2^{28}$ [`t09`] | OK |
| Theorem 1.8, Step 3 | Re-derived with complex $q$ and first-order terms | OK |
| Cor. 1.9 (1)–(4) | Re-derived; $\|E_N\|\sim N^{-1/2}$ and the sign change tested [`t08`, `t09`] | OK (C2, C3) |
| §1.6 | Read against the proofs | OK |

## 2. Findings, by severity

### Fatal
None.

### Minor, repairable, should be fixed

**M1. Lemma 0.1, positivity at the horizon.** Quote: "The restriction of $G$ to $\mathrm{span}(\partial_\phi,\partial_\psi)$ is nonnegative at $j=1$ with kernel only along a collapsing direction: $G$ is Lorentzian of rank 3 off the edges, and at $j=1$ its null direction is $K_t\notin\mathrm{span}(\partial_\phi,\partial_\psi)$."

*What is missing.* A limit of Lorentzian forms that annihilates $K_t$ can have signature $(-,0,+)$, or rank 1. Nothing in the quoted reason excludes this. The step is needed: Theorem 1.3(a) uses $\mathrm{Re}\,\widehat g_t>0$ near $\mathcal H$. By the rule "a step that cannot be followed is not done" I count it as a gap in the text.

*Not fatal. Repair.*
1. By the cone condition $-G(K_t,K_t)=(1-j)A$ with $A>0$ near $j=1$, and $G(K_t,\cdot)=O(1-j)$. For $j<1$ near 1, $K_t$ is timelike, so $G+2G(K_t,\cdot)^2/(-G(K_t,K_t))$ is positive definite. It differs from $G$ by $O(1-j)$. Hence $G\ge0$ at $j=1$.
2. By (S1), $\det G$ vanishes exactly to first order in $1-j$ and in $1\mp x$. So $\ker G=\mathbb RK_t$ at $j=1$, $|x|<1$, and $\ker G=\mathrm{span}(K_t,\partial_\psi)$ at the corners.
3. A vector $v\in\mathrm{span}(\partial_\phi,\partial_\psi)$ with $G(v,v)=0$ lies in $\ker G$ because $G\ge0$. So $v=0$ for $|x|<1$ and $v\parallel\partial_\psi$ at the corners. At a corner, $\det G/((1-j)(1\mp x))\to-A\cdot\frac{G_{\psi\psi}}{1\mp x}\cdot G_{\phi\phi}\neq0$, so both factors are positive.

*Independent exact certificate* [`t12_angblock.py`]. Put $x=\frac{1-a}{1+a}$, $j=\frac1{1+b}$, $u=\frac1{1+c}$, $\sqrt t=\frac1{1+d}$. After clearing positive denominators, $G_{\phi\phi}/(-(1+y))$, $G_{\psi\psi}/(1-x^2)$ and the reduced angular determinant are polynomials in $a,b,c,d$ with only positive coefficients (3916, 1534 and 9444 of them). They are strictly positive on the closed rectangle, including $j=1$, for all $0<u,t<1$. This proves the claim of M1 and also the [CS] input of Lemma 1.1.

**M2. The fibre metric $b$ depends on $t$.** Quote: "Choose the fibre metric $\langle\cdot,\cdot\rangle_b$ of §1.3 so that on a tube ... $\langle E_th,E_th'\rangle_b=b_0(h,h')$." $E_t$ contains $\zeta(j)\Omega_t$, and the contact orbit sits at $j(z_*)=0.635$, inside the transition zone $1/2<j<3/4$ of $\zeta$. So $b=b_t$.
*Consequence.* The uniform constants in Step 1 and the continuity of $\ell_N(t)$ in Cor. 1.9(3) need: $b_t$ is smooth in $t\in[t_0,t_*]$. This is true.
*Repair.* Say so in one sentence. Or choose $\zeta=0$ for $j\le0.7$. Then $Y_t=T$ on the tube and $b$ is independent of $t$.

**M3. Prop. 1.4(2), mapping property for $t\ge t_*$.** Theorem 1.3 is stated for $t<t_*$ only, so the text has not said why $\mathcal W_{s,t}:\mathcal X^2\to\mathcal Y^0$ is defined and bounded for $t\ge t_*$.
*Repair.* Parts (a) and (c) of the proof of Theorem 1.3 hold for all $t\in(0,1)$. Elsewhere use construction (b) with $b=0$. It gives smooth coefficients on invariant fields; only positivity of the symbol is lost.

### Cosmetic

* **C1. The Remark after Theorem 1.3 is not true as written.** "The operator outside the collar is real" and "No variable co-rotation speed is differentiated anywhere": $\widehat W^{(p)}=J_pW^{(p)}J_p^{-1}-\mathcal L_{\partial_\tau}^2$, and $J_p$ contains the factor $i$ and the function $\zeta(j)\Omega_t$. So in the encoded frame the coefficients are complex, and $\zeta'\Omega_t$ occurs in lower-order terms for $1/2<j<3/4$. Harmless: $J_p$ is smooth and Prop. 1.5 allows complex lower-order terms. Correct wording: $W^{(p)}$ is real and is built with a constant speed; $\widehat W^{(p)}$ commutes with $u\mapsto R^*\bar u$.
* **C2. Norms.** $|\cdot|$ (from $\widehat e$) and $|\cdot|_b$ are mixed. The choice $\Lambda=C+1$ in Theorem 1.6 and the constant $c_1^{-1}$ in Cor. 1.9(2) are right up to the equivalence constant of the two norms.
* **C3. List of subspaces.** Cor. 1.9(1) uses the subspace of all characters $jN$, $j\ne0$ (or $|j|\ge2$) together. It is not in the list of Theorem 1.6; the proof is the same. In the second proof of index 0, the transpose maps character $\ell$ to $-\ell$, so on a fixed character one must add the symmetry $u\mapsto R^*\bar u$.
* **C4. Two one-line omissions.** Theorem 1.7 proves that the $\mathcal X^{m+2}$ norm is finite; membership in the completion needs the usual cutoff and mollification. In Theorem 1.8, Step 1, uniformity in $t$ needs a finite cover and partition of unity in $(t,p)$.
* **C5. (S1).** The text says that all seed facts are verified by the named scripts. $H>0$ is not; it is only cited. The substitution of M1 also gives $H$ with only positive coefficients [`t07`, 203 coefficients]. I suggest adding both certificates to `verify_seed_algebra.py`. Then [CCG] and [CS] are no longer needed as inputs.
* **C6. A number.** The text gives $(\omega_1^2+\omega_2^2)/2a^2-1=5\cdot10^{-26}$; the script prints `4.82e-25`.
* **C7. The limit $N(t_*-t)\to\sigma_*$** in §1.2 uses $\partial_tP_{t_*}(z_*)\neq0$. This is in prior §II.3 but not in (S5). It is not used in the proofs of Part 1.
* **C8. Range of $t$.** From §0.2 on, $g_t$ means $\Psi_t^*g_t$ for $t\in I=[t_0,t_*]$, but Theorems 1.3–1.7 and Prop. 1.4 are stated for other $t$. Say that for a single $t$ no pull-back is needed.
* **C9. "$\min P_t$"** in §1.2 is a local minimum near $z_*$; $P_t\to0$ at infinity. The ellipticity constant is $\min P_t/|k|^2_{\widehat e}$.
* **C10. Reference [SW].** The paper is not in `/workspace/sources`. From memory, the title of arXiv:1503.00721 is "Neutral Black Rings in Five Dimensions are Unstable", not the one given. Please check title and equation number.
* **C11. Notation.** $j$ (coordinate, harmonic), $\zeta$ (cutoff, $-1-y$, $z-z(t)$, vectors in Prop. 1.5), $\Lambda$, $u$, $k$, $\lambda$ each have several meanings; $\mathcal X^m_N$ and $\mathcal X^m_{(N)}$ are different spaces.

## 3. The points singled out in the request

**(a) Encoding, Lemma 1.2, horizon.** Correct. In coordinates with $\partial_{x^0}=K_t$ the encoding is $A_i$, both sides of Lemma 1.2 are Laurent polynomials in $c$, and $\widehat g_t$ is smooth and invertible, so $W_{s,\widehat g_t}$ is smooth across $\mathcal H$. Direct test at $t=0.9457$, $\ell=3$: random Cartesian-smooth invariant fields are mapped to fields whose Cartesian-smooth coefficients converge linearly as $1-j=10^{-2}..10^{-5}$. With the $\tau$-period wrong by 5% they blow up like $1/(1-j)$, so the test can fail.

**(b) Gluing.** Legitimate. Each local operator equals $E_tW_{s,g_t}E_t^{-1}$ on invariant fields, so $\sum\chi_\alpha\widehat W^{(\alpha)}$ does too. The symbols are scalar with positive real part, a property kept by convex combinations.

**(c) Gårding and compactness.** Correct. The key fact is that $q_I^{ij}\langle\zeta_i,\zeta_j\rangle$ is real for symmetric $q_I$, so the imaginary part of the symbol drops out for any fibre metric. On the end the measured coefficients satisfy $|a^{ij}|r^2$, $|a^i|r^3$, $|a^0|r^4\to$ const.

**(d) Index.** Correct on every listed subspace. Coercive plus compact restricts to any closed subspace; commutation with the averages identifies the restricted operator with the true one.

**(e) Theorem 1.7.** Correct. The functionals defining the energy range are elements of $\mathcal X^1$; they are continuous on $\mathcal Y^m$ and stay independent there because $\mathcal Y^m$ is dense in $(\mathcal X^1)^*$. The weight $-1$ lies in the non-exceptional interval $(-2,0)$.

**(f) Theorem 1.8.** All constants are right.
* (1.6): $(1-\varepsilon)^2-\varepsilon\ge1-3\varepsilon$.
* (a) $j=1$: $2a-2\eta-\varepsilon'\ge13\eta$; each further $j$ adds at least $15\eta$.
* (b): $(j-1)\gamma_*-j\eta-\varepsilon'\ge(15j-17)\eta\ge j\eta$ exactly for $j\ge2$.
* (c): $-2\eta+4\eta-Ce^{-cN}\ge\eta$; the unused part is $11\eta(\|\widetilde U\|^2-|\alpha|^2)$.
* Uniformity: the order of choices $\varepsilon\to\delta\to C_\delta,C_\varepsilon\to N_0$ has no circle. All constants come from the contact data and from compactness over $t\in[t_0,t_*]$, including $t=t_*$; $N$ and $j$ enter only through $\ell=jN\ge N_0$ and $\ell m(t)\ge j(\gamma_*-\eta)$. So $c_1$ is uniform in $t\in I_N$, $N$ and $j$.
* Test on the true metric (scale $k_t=1$, $\eta=0.1456$, $Nm=\gamma_*-\eta$): smallest eigenvalue of the Hermitian part, tensors $j=1$: $-0.158\to-\eta$ without the lift, $0.424\to0.437=3\eta$ with it; tensors $j=2$: $5.05$; covectors $j=1$: $4.73$. These are the values the proof predicts.

**(g) Corollary 1.9.** The logic is correct: reality from $\sigma r_N=r_N$, continuity from Lemma 0.2 (with M2), kernel iff $d_N=0$, sign change from (1.7). Test: $\|E_N\|=43.8\,N^{-1/2}$ for $N=2^8..2^{18}$. The real eigenvalue of $\mathcal W_2/N$ nearest 0 in the inner problem is $\lambda_0+O(1/N)$ and changes sign at $N(t_*-t)\approx0.5530$ for $N=4096$. The constant 43.8 (in the metric $b_0$ I built) is large. With it, the bound of part 4 needs at least $N\approx1.6\cdot10^5$ even with the best inner constant $3\eta$. This agrees with §1.6: as written, Theorem 1.8 and Cor. 1.9(4) say nothing about $N=4096$. (A better $b_0$ could lower the constant; I did not try.)

**(h) Proposition 1.4.** The statement is right. For $t\ge t_*$ the packets are a singular sequence. For fixed $t<t_*$ the same packets centred at $z(t)$ have $\|\mathcal W_su_\ell\|_{L^2}\approx m(t)\cdot$const, not $\to0$, and Theorems 1.6–1.7 give Fredholm index 0 between the same spaces $\mathcal X^{m+2}\to\mathcal Y^m$, without loss of derivatives. So the obstruction is absent. I suggest citing Theorems 1.6–1.7 in item 1, not only Theorem 1.3.

## 4. What I tried in order to break the steps, without success

* Spin term against potential at $t=t_*$ near both kinds of axis, the horizon, the corners and infinity: $\sup|\ell M|/(\ell^2P)\le4.001/\ell$ there ($|M|$ is the spectral radius on tensors). Off a disc of radius $0.1$ around $z_*$ (scale $k_t=1$) the supremum of $|M|/P$ is about 505, so (1.5) is consistent at symbol level [`t11`].
* Existence of a timelike $T+bZ$ at $t=t_*-0.5528/4096$: holds on the whole grid; degenerates only at the contact for $t=t_*$; fails for $t=t_*+10^{-3}$ [`t13`].
* Searching for an $O(1)$ term missing from the model operator: none; see (g).
* Wrong period at the horizon as a control: detected.
* Jordan blocks of $M_0$: present on tensors (for the eigenvalues $0$ and $\pm2a$), and controlled by the scaling as claimed.

## 5. What I did not check

* (S5) is taken from the prior package. I tested it numerically but did not re-prove it. The same holds for transversality at $t_*$.
* The global two-dimensional problem was not solved numerically. My numerical tests of Theorem 1.8 and Cor. 1.9 concern the inner region; for Step 1 I only have the derivation and the symbol-level scan.
* Parts 2–5, and statements in Part 1 that refer to them (extension across the horizon, the DeTurck formulation, the mode $j=0$, the certificates for $N=4096$).
* [SW], and the numbering of equations in the prior package ((21), (A6), (C1)). I checked the content of (1.1) and Lemma 1.7a, not the citations.
* The log entry of 2026-12-24 quoted in §1.2.
* The proofs in [CCG] and [CS]. My own certificates replace the two facts used from them.
