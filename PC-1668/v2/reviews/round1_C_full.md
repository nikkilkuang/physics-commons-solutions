# Referee report C (round 1): the whole document

Document reviewed: `/workspace/reviews/solution_as_reviewed_round1.md` (782 lines, read completely). Line numbers "L…" refer to this file.
Own scripts: `/workspace/reviews/scratch_c/c1_…` to `c11_…` (finite differences or computer algebra, written from scratch; they do not import the author's modules).
During the review the author changed the live copy `solution/solution.md` and added a script `check_weyl.py` (check 11). I judged the snapshot (02:40) only. *Versions of the scripts:* I read them at 02:41 and ran the suite at 02:48. At both times every script named in the table of §11 was older than the snapshot, so it is the version the snapshot describes. The author edited the scripts again later: at 03:08 only header comments (four files, compared line by line), and from 03:12 on also the tests themselves. I did not review or run the versions from 03:12 on.

## Verdict in short

**PASS AFTER MINOR FIXES.** I found no mathematical error beyond one harmless constant (F6), and nothing that breaks Theorem A. I found three real omissions, all MINOR. Two concern item 3 of Theorem A: "outermost" and "enclosure" are never defined, and the proofs in 7.2 and 7.3 do not cover all competitors that the usual definitions allow. The third is that the list of textbook facts (A.6) is incomplete, although L760 presents it as the whole basis of the proof. Each has a repair of a few lines without a new idea. A fourth MINOR item is an imprecise statement in Section 9, a fifth concerns what "ALL CHECKS PASSED" means. The rest is at the level of typos.

## 1. Table of what was checked

| Location | What I did | Verdict |
|---|---|---|
| §1 Theorem A, statement | Matched each item with its proof: 1, 2 → 6.3; 3 → 7; 4 → 8; 5 → 6.3 and A.5. Same data, same $r_a$, $r_b=22$, $r_b+2=24$, same $\varepsilon_0$ everywhere | CORRECT, except that "outermost" and "enclosure" are undefined (F1, F2) |
| §1 Corollary | See §9 | CORRECT |
| Logical order of the choices | Order is: annulus, $\chi$, weights, $\mathcal C$ → tube width → $b_i$ → $n$ → $V_i$, $c$, $Q$ → constants of Prop. 4.2 → $\varepsilon_0$ → $\varepsilon$ → $\xi(\varepsilon)$ → $\eta$. No circularity. All $O(\cdot)$ in §6 are uniform in $\xi\in Q$, which is all that is needed. $\eta$ in §8 may depend on $\varepsilon$; $\eta_0$ in §10 does not | CORRECT |
| §2.1 constraint maps, (2.1)–(2.3) | Re-derived by hand | CORRECT |
| §2.2 Kerr slice (2.4)–(2.6) | Symbolic comparison with the 4-metric (c1); vacuum by finite differences (c4) | CORRECT (regularity on the axis is asserted, not shown; F12) |
| §2.2 across $S$ | By hand: $s$-coordinate, sign of $N$ on $M_-$, parity of $g$ and $K$, so $S$ is totally geodesic with $\operatorname{tr}_SK=0$ | CORRECT |
| §2.3 Green identity (2.7)–(2.9) | Tested for a *general non-vacuum* background, *general* $(N,Y)$ and random variations with the explicit $E^{ij}$ (c2): difference $4\cdot10^{-34}$ | CORRECT |
| §2.3 KIDs, "$\partial_tg=-\mathcal D$, $\partial_tP=\mathcal A$" | Tested on Kerr data for random $(N,Y)$ and for $k_1,k_2$ (c9): agreement to $10^{-35}$ | CORRECT (textbook fact, not listed; F3) |
| §2.3 charges, $p=-ma$, sign convention | Symbolic (c1); the sign remark is right | CORRECT |
| §2.4 Lemma 2.2 | All steps re-derived. (2.12) is quoted; I confirmed it at 4 random points with random $(m,a)$ to $10^{-36}$ (c3) | CORRECT |
| App. B | Every step re-derived (choice of $\nabla_n\xi$, trace identity, tangential part through the flow, remaining components). Key step $\mathcal A=0\Rightarrow\mathcal E=0$ also tested numerically (c9) | CORRECT (uses unlisted facts; F3) |
| §3 annulus, cut-off, tubes, weights | Margins: tube 1 starts at $1.80264>1.8015$, tube 2 ends at $20.2093<21$; $r_+(\varepsilon)$ decreases; $a_\varepsilon<m_\varepsilon$ for $\varepsilon<0.225$ | CORRECT |
| §4.1 quotations | Compared the quoted theorem, corollary, proposition and definitions, with their page and equation numbers, against the source text (pages read: 4–6, 10–14, 18–22, 25–27, 37, 57–67, 77–78). The reading $\psi=e^{-s/x}$ is right | CORRECT |
| §4.2 table H1–H16, Lemma 4.1 | Checked row by row | CORRECT |
| §4.3 | Compared with pp. 19, 26, 37, 57 | CORRECT up to one wording (F11) |
| §4.4, first proof | Re-derived. One harmless constant missing in (4.2) (F6), one loose sentence in L278 (F10) | CORRECT |
| §4.5 Lemma 4.3 | Re-derived; exact positivity with the measure of the corrected metric, as claimed | CORRECT |
| App. A.1, A.2 | (A.1)–(A.3), Lemma A.1 (a)–(c) with these weights, absorption, compactness: all re-derived | CORRECT |
| App. A.3 | Scaling (A.5)–(A.7), weak solution, regularity count $|\gamma|\le4$, summation: re-derived | CORRECT |
| App. A.4 | Powers of $\psi(p),\varphi(p)$ in (A.11) recomputed; algebra properties; $\ell^2\subset\ell^\infty$; contraction; Lipschitz bound; (A.12) | CORRECT |
| App. A.5 | Orders of the system, Hölder count of the bootstrap, uniformity in $p$, flatness at $\partial\Omega$; $\varepsilon_0$ does not depend on $k$ | CORRECT |
| App. A.6 | Compared with what is actually used | GAP (F3) |
| §5.1 R1, R2 | By hand, and numerically on the exact Kerr slice for $n=8,\dots,512$, $s=\pm1$ (c4): (5.4), (5.5) hold, the remainder of $\mathcal H_2$ is $O(n^{-2})$, $\mathcal M_{\phi,2}$ is exact | CORRECT |
| §5.2 Lemma 5.2 | Prolongation orders, (5.9), transposition and signs by hand; injectivity of $\mathbf M_\infty$ for 300 random frozen metrics (c5) | CORRECT |
| §5.3–5.6, formula (1) | By hand. Direct quadrature of the second-order charge of the raw wave in a tube inside the ergoregion (c10): ratio to (1) is $1.00035$ at $n=64$ and $1.00002$ at $n=256$, energy negative for $s=+1$. The flat limit is the usual energy density of a gravitational wave | CORRECT |
| §5.7 two rings | Exact arithmetic (c1); with $\delta=10^{-3}$ the variation of $N/X+s\beta$ is $0.0031<0.01$ (c11); $e_1+e_2<-\frac1{11}+0.024<0$ | CORRECT (symbols $E_1,E_2$ undefined; F7) |
| §6.1 Lemma 6.1 | By hand, and own flux integration at $r=1.801,\ 2.2,\ 7,\ 60$ (c6): $-1$ and $0$ in units of $16\pi$ | CORRECT |
| §6.2 expansion (2) | By hand: orders in $\varepsilon$, support, uniformity, continuity in $\xi$ | CORRECT |
| §6.3 Brouwer/degree, gluing, item 5 | By hand. Signs, degree $=1$, interpolation exponent, completeness of $M_K$ | CORRECT |
| §6.4 implicit function theorem | By hand, including (6.7), (6.8) and the block structure. It is a second complete proof of the final step | CORRECT (two loose sentences; F10) |
| §7.1 $H(S_r)>0$, $\theta_+(S_r)>0$ | (7.1) symbolic. The bound is right; the exact difference is $\partial_r\mathsf D-(4r^3+2a^2r)=2a^2(m(1-z^2)+rz^2)>0$. On the closed shell the Kerr value of $H$ is at least $0.021$ (c11), so the $O(\sqrt\varepsilon)$ argument works. $\operatorname{tr}_{S_r}K$ is correctly kept in the shell | CORRECT |
| §7.2 outermost | Argument by contact with the largest $S_r$ re-derived: orientation, several components, holes, surfaces touching $S$ are all covered. Surfaces that *cross* $S$ are not | GAP (F1) |
| §7.3 area | Orientation of $n_E$, calibration across $S$, compact support of $\mathsf V$ (so the other end does not contribute), sets of finite perimeter: correct for $E\supset M_-$ bounded towards the end | CORRECT for bounded enclosures; GAP for unbounded ones (F2) |
| §7 against the hypotheses of the Penrose inequality in the problem | "$S$ minimizes area among its enclosures toward that end" and "no other weakly outer trapped surface encloses $S$" are proved. Sets that do not contain $M_-$ are not enclosures and are not needed | CORRECT |
| §8 graph and data | $f$ is smooth on the axis, since $(1-z^2)\cos2\phi$ is a quadratic polynomial restricted to the sphere. Spacelike for small $\eta$, vacuum, unchanged for $r\le23$ and $r\ge24$; (7.3) is stable | CORRECT |
| §8 Lemma 8.1 | $(0,X)$ is a KID; Lemma 2.2 on the connected graph piece; $c_1=0$ from $r>24$; sign and value of $2\eta c_2\kappa(1-z^2)\sin2\phi$; unique continuation of Killing fields | CORRECT, complete |
| §9 arithmetic, branch condition | $\frac9{10}+\frac1{10}=1$, slack $\frac{12}5$; exact (c1) | CORRECT |
| §9 exterior conditions | Convergence holds: $g_\varepsilon-g_*=O(\varepsilon/r)$, and $K_\varepsilon-K_*=O(\varepsilon/r^4)$ because $ma$ is fixed. No condition is needed at the other end | UNCLEAR wording (F4), statement true |
| §10 strictly future cut | See section 3 below. Direct computation in a Kruskal-type chart confirms area, $\theta_+=0$, $\theta_-<0$ and $H=\eta\,\mathsf h+\dots$ (c7), and the foliation step in an explicit example (c8) | CORRECT (one word on smoothness; F9) |
| §11 checks | Ran `run.sh` (11 s, exit 0). Read all scripts against the table | One wrong entry (F5), one weakness (F13) |
| §11, last paragraph | "using … the textbook facts listed in A.6" | GAP (F3) |
| §12, §13 | The descriptions of Chruściel–Delay, Corvino–Schoen, Beig–Chruściel, Abdelqader–Lake agree with the files. Limitations are honest | CORRECT as far as checkable offline |

## 2. Findings

### F1. Outermost: competitors that cross $S$ are missing. MINOR (gap)
*Where.* §7.2, L530–534, against item 3 of Theorem A, L43–44.

*What is missing.* "Outermost" is not defined in §1 or §7. The proof treats surfaces contained in $\overline{M_+}$, which enclose $S$ or bound a region of $M_+$. That is enough for the definition "no other weakly outer trapped surface encloses $S$". It is not enough for the other common definition, where $S$ is the boundary of the trapped region, that is, of the union of *all* weakly outer trapped domains. Such a domain may contain part of $M_-$ and reach across $S$ into $M_+$. This case is not discussed. In the proof, the sentence "Near $x_0$ the set $E$ lies in $\{r\le\bar r\}$" (L533) also needs its reason: $E$ is bounded and $\{r>\bar r\}$ is connected and does not meet $\partial E$.

*Does it break the theorem?* No.

*Repair (covers all cases at once).* Define: an open set $E\subset M_K$ with compact smooth boundary is bounded towards the designated end if $E\cap\{r>R\}=\emptyset$ for some $R$; $S$ is outermost if every such $E$ with $\theta_+(\partial E)\le0$ (normal out of $E$) lies in $M_-\cup S$. Lemma: if $E\cap M_+\ne\emptyset$, then $\theta_+(\partial E)>0$ at some point. Proof: $\rho=\sup_{E\cap M_+}r$ lies in $(r_+,\infty)$ and is attained at some $x_0\in\partial E\cap M_+$. Since $E\cap\{r>\rho\}=\emptyset$, $\partial E$ touches $S_\rho$ at $x_0$ from inside with the same outward normal. Continue as in L533–534.

### F2. Area: "every other enclosure" is proved only for bounded sets. MINOR (gap)
*Where.* §7.3, L536–537, against L44 ("every other enclosure towards that end, including enclosures of finite perimeter").

*What is missing.* "Enclosure" is not defined. The proof assumes $E\subset M_-\cup S\cup\{r\le R\}$. A set of finite perimeter with $E\supset M_-$ and $E\setminus M_-$ of finite volume can be unbounded, and is then not covered.

*Does it break the theorem?* No. With the usual definition (bounded towards the end) the proof is complete.

*Repair.* Either define enclosures as bounded, or add: put $E_R=E\cap(M_-\cup S\cup\{r<R\})$. Since $\int^\infty\mathcal H^2(E\cap S_R)\,dR\le C|E\setminus M_-|<\infty$, there are $R_j\to\infty$ with $\mathcal H^2(E\cap S_{R_j})\to0$. The $R_j$ can be chosen so that, by 7.3, $\operatorname{Per}(E)+\mathcal H^2(E\cap S_{R_j})\ge\operatorname{Per}(E_{R_j})\ge\operatorname{Area}(S)+\int_{E_{R_j}\setminus M_-}H$. Let $j\to\infty$.

### F3. The list of textbook facts is incomplete. MINOR (gap in the bookkeeping)
*Where.* A.6, L719–722; L760 ("using the quoted formula (2.12) and the textbook facts listed in A.6").

*What is missing.* The proof also uses:
1. existence, uniqueness and smoothness for linear wave equations with smooth data on globally hyperbolic neighbourhoods, and that the interior of the domain of dependence of an acausal hypersurface is one (Appendix B, L730–741);
2. the vacuum evolution equations with arbitrary lapse and shift, $\partial_tg=-\mathcal D$, $\partial_tP=\mathcal A$ (L103–104 and L737–738);
3. the Gauss–Green formula for sets of finite perimeter (L538–540);
4. the interpolation inequality between $C^2$, $C^k$ and $C^{2k-2}$ (L497–498), and the one between $L^2$ and $H^2$ (L639);
5. comparison of mean curvatures at a point of contact (L533–534);
6. for §10 only: Killing horizons have vanishing expansion, and the first variation of $H$ is linear in the speed;
7. for the optional second formulation: homotopy invariance of the degree;
8. a Killing field is determined by its value and first derivative at one point (L556, L741).

*Does it break the theorem?* No. All are standard. But L760 states what the proof rests on, so the list must be complete.

*Repair.* Extend A.6. For item 2 one line is enough: the Hamiltonian is $-\int(N\mathcal H+2Y^j\mathcal M_j)$ with $P^{ij}$ conjugate to $g_{ij}$.

### F4. Exterior conditions: three imprecise points. MINOR (unclear)
*Where.* §9, L565–567.

1. The norm uses $\partial^j$ on the end without coordinates. With $(r,z,\phi)$ the weights $r^{1+j}$, $r^{2+j}$ do not have the intended meaning. Say: Cartesian coordinates built from $(r,\theta,\phi)$.
2. "The data of Theorem A converge" is true for the data of §6. For the data of item 4 it needs $\eta=\eta(\varepsilon)\to0$, which is allowed but not said.
3. For general non-axisymmetric data with these decay rates the limit of $\frac1{8\pi}\oint P^r{}_\phi$ need not exist. Say that the class consists of the data for which it exists and equals $-3/5$.

The statement itself is true and only negative, as the text says. The Corollary does not depend on it.

### F5. Wrong precision for check 7. TYPO
L755 says "40 digits". The script `check_flux.py` (the version the snapshot describes, and still so at 03:12) sets `mp.mp.dps = 30`, and its own header says 30 digits. The result is right; I reproduced it (c6).

### F6. Constant in (4.2). TYPO
L270–273: $f_b=\pi_bF_b$, and $\pi_b$ is orthogonal in $L^2_\psi$ but does not have norm $\le1$ in $H^3\times H^2$. Replace $C_2$ by $C_2\sup_b\|\pi_b\|$. The second proof (Appendix A) is not concerned.

### F7. Undefined symbols $E_1$, $E_2$. TYPO
L438. Meant are the first entries of $q(V_n^{(1)})$, $q(V_n^{(2)})$ before normalization.

### F8. Overloaded or slightly wrong notation. TYPO
* $\delta$ is the tube width (L157, L434) and also the closeness radius (L219, L255). $b$, $s$, $n$, $p$, $\theta$, $\kappa$, $x_0$ and $S$ also have two or more meanings. No conclusion depends on it, but it slows down checking.
* L538: $\nabla r/|\nabla r|=\partial_s/|\partial_s|$ is true near $S$ and in the Kerr regions, not in the shell, where the corrected metric is not diagonal. Only $\nu=\nabla r/|\nabla r|$ is used.

### F9. Smoothness of the foliation at $s=s_c$. TYPO
§10, L588–592. The proof of 7.3 uses a *smooth* field $\mathsf V$. Here the normal of the leaves is only known to be continuous and piecewise smooth where the $S_{\eta,s}$ meet the spheres $S_r$. That is enough for the Gauss–Green formula, but it should be said. Or choose $S_{\eta,s}=S_{r_++s^2}$ for $s$ near $s_c$, which is possible because $f$ has compact support in $|s|<s_c$.

### F10. Three loose sentences. TYPO
L502: "uses only Lemma A.3, Lemma A.4 and Section A.5". It also uses Lemma 6.1, (5.18) and the pairing of Lemma 4.3. L511: "$\Phi$ and $D\Phi$ vanish at first order along the path" should read "$\Phi(U_*)=0$ and $D\Phi_*$ annihilates the first-order term". L278: "(A.14), whose proof applies word for word". Section A.5 is written for the fixed operator $T_0$ and for $g_*$. In the first proof of 4.4 the operator is $\Phi P_b^*$, whose coefficients contain $\mathrm{Ric}(g)$ and $\nabla K$ of the base data. The proof goes through with this replacement, because item 4 allows $m+6$ derivatives of $b$, but this should be said.

### F11. Description of the source. TYPO
L246: the applications "do not discuss their continuity". On p. 57 the source does invoke it ("continuity shows existence of an $a$ …") without proof. Better: "use it without proof".

### F12. Two formulas an expert has to supply. TYPO (exposition)
* L82, smoothness on the axis: for $g$ add $\mathsf D-\Sigma^2=a^2(1-z^2)(r^2+2mr+a^2z^2)$; for $K$ note that $dz$ and $(1-z^2)d\phi$ are smooth forms on the sphere.
* L96: $E^{ij}$ is only described. The formula I verified is
  $E^{ij}=-\sqrt g\,(R^{ij}-\tfrac12Rg^{ij})+\frac{\operatorname{tr}P\,P^{ij}-2P^{ik}P_k{}^j}{\sqrt g}-\frac{g^{ij}}{2\sqrt g}\big(\tfrac12(\operatorname{tr}P)^2-|P|^2\big)$.
  The proof only uses that it is algebraic and smooth.
* L5: the status line ("should be read as in the earlier package") has no meaning for a reader of a self-contained text. Remove it.

### F13. What "ALL CHECKS PASSED" means. MINOR (verification only)
*Where.* L745 and `verify/run.sh`. The runner reports failure only if a script crashes or prints the word "False". Checks 5 and 7, part (b) of check 9, the central lines of check 4 (R1 difference, $\mathcal M_\phi$ difference) and the first half of check 8 print numbers or expressions without any test. The last one matters most: it is the only check of the quoted identity (2.12) in the snapshot, and the script asserts only the final kernel dimension. A wrong result in any of these places still ends with "ALL CHECKS PASSED". I tested this with a copy in my scratch directory (`scratch_c/mut/`, run with the fast checks only): with a wrong coefficient in R1 (check 4) and a wrong lapse in the flux (check 7, which then prints $-2$ instead of $-1$) the runner reported success with exit status 0. With 47 instead of 48 in the target of (2.12), check 8 (`mut/check_kid_broken.py`, run alone) prints a non-zero difference but no "False" and ends with exit status 0, which the runner counts as passed. The copy was taken at 03:09; its computations are those I read at 02:41. In the original output I read the printed values, and they are right. Part (b) of check 9 tests one cut only ($v=\text{const}$ in ingoing coordinates). *Repair:* add assertions. The proof is not affected. (From 03:12 on the author has been adding such tests to the live scripts. I saw the new lines but did not review or run them.)

## 3. Section 10 in detail (optional corollary)

I found the proof complete.

* **First-order formula.** The normal speed of $S_{r_++s^2}$ at $s=0$ is $2v/\sqrt{r_+-r_-}$, a constant times $v$, so linearity gives $\mathsf h$ as stated.
* **Parity argument.** The isometry $(t,\phi)\mapsto(-t,-\phi)$ preserves $\Sigma_0$, $S$ and $\nu$ and reverses $n$. $\mathcal Bv$ is axisymmetric because $v$ and $f$ are. A possible contribution of the normal derivative of $f$ is absent, since $f=v$ near $S$ (and it would be multiplied by $\operatorname{tr}_SK=0$).
* **Direct test.** I wrote the Kerr metric in a chart $(U,V,\theta,\phi_+)$ that is regular at $S$ (Ricci $<10^{-30}$ there). For $\eta=10^{-2},10^{-4},10^{-6}$ and three latitudes: $H(S_\eta)/\eta$ converges to $\mathsf h$ (for example $0.4292661374$ at $\theta=0.9$), $\theta_+(S_\eta)=0$, the area element is that of $S$, and $\theta_-<0$.
* **Two-parameter argument near $(0,0)$.** $H=\eta\,\mathsf h+s\,\partial_sH+O((\eta+s)^2)$ with both coefficients positive; $\theta_+=\int_0^s\partial_s\theta_+$ with a positive integrand; compactness for $s\ge s_1$. In an explicit example with cut-off inside $r<r_a$ all sampled leaves have $H>0$ and $\theta_+>0$ (c8).
* **Independence of $\varepsilon$.** The change is made in $\{r<r_a\}$, so $\eta_0$ and $\varepsilon_0$ are independent, as claimed.

## 4. External results on which the proof really depends

* **Not needed:** the theorem of Chruściel and Delay (Appendix A replaces it completely) and Corvino–Schoen.
* **Quoted identity:** the quadratic Weyl invariants of Kerr (2.12). In the snapshot its general validity rests on the citation; check 8 evaluates it at one point and prints the result (F13). I confirmed it at four more points with random parameters. It can be checked by computer algebra; the later script `check_weyl.py`, which I ran but did not review, reports exactly that.
* **Textbook facts:** those of A.6 (Rellich; Riesz; difference quotients; interior Schauder theory for Douglis–Nirenberg systems, which is the heaviest one; Sobolev embedding and algebra property; contraction principle; implicit function theorem; Brouwer), and those of F3.
* **Background:** the maximal Kerr extension and its slice $t_{\rm BL}=0$ (re-derived in §2.2).

## 5. What I did not check

* The theorems in Morrey's book that are cited through the source. I only checked that their hypotheses hold here.
* The papers named as related work in L774–775 (arXiv:1512.02644, 2510.10306, 2210.09663, 2512.06918), and the statements about the earlier package (L764–766). I did not read that package.
* Any numerical value of $\varepsilon_0$ or $n$. The document gives none.
* The corrected wave $V_n$ (Lemma 5.2) with code of my own. I checked the algebra by hand, and the author's check 5 for its printed output.
* I did not write a program that solves the projected problem of Proposition 4.2.

## 6. Final verdict

**PASS AFTER MINOR FIXES.** Theorem A is proved in this document, unconditionally except for the quoted identity (2.12) and textbook facts. An expert can check it from the document alone, because Appendix A makes the quoted gluing theorem dispensable and Section 6.4 gives a second proof of the final step.

Fixes needed before publication:
1. F1: define "outermost" and extend 7.2 to domains that cross $S$.
2. F2: define "enclosure", or extend 7.3 to unbounded sets of finite perimeter.
3. F3: complete the list in A.6 and correct L760.
4. F4: state coordinates, $\eta(\varepsilon)\to0$ and the class of data in Section 9.
5. F13: add assertions to the check scripts, or say that their output must be read.
6. F5–F12: typos and exposition.

None of these needs a new idea, and none changes the statement of Theorem A or the Corollary.
