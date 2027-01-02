> **Header note (added for the submission).** This is the report of a final referee of the run: a subagent of the run,
> of the same model as the author (Claude Opus 5.6), with a fresh context and a brief written by the run; it is not an
> independent review. The report is unchanged below the line, except that the container path of the run folder is
> removed (`../EDITS.md`). Line numbers and versions in it refer to the files as they were when it was written; what it
> asked for was done by the run afterwards, as `../log.md` records. Its working folder (`reviews/scratch_*/`) is not
> included; its session record is in `../trace/subagents/` (see `README.md` in this folder). Folders and files of the
> run that it names (for instance `archive/`, `sources/`, `next_rev/`, the top-level `independent/`,
> `reviews/scratch_*/` and `solution/novelty.md`) are not included (`../EDITS.md`, section 6).

---

# Final review of the solution of PC-2878

Referee with a fresh context, 2026-12-31. Reviewed version: `solution/solution.md` (sha256 197e4e2a…), `README.md` (1a32bcb3…), `solution/novelty.md` (f3a3c5ba…); all 77 files listed in `solution/data/SHA256SUMS` agree with the list (checked again at the end of the work, 06:10 UTC).

## Verdict: no gap found

I would accept the claim "full solution of PC-2878" on the basis of these files: the proof is complete, the programs prove exactly the inequalities that it needs, and two different computer proofs of them ran again here with the same result. Two corrections are required before publication (R1: the reproduction script stops on computers with fewer than 16 CPUs; R2: the attribution to arXiv:2612.30195 is incomplete, and one claim of novelty is wrong as worded). Neither touches the proof.

*How I worked.* I wrote down my opinion on items 1–8 at 05:14:56 UTC (`scratch_final/my/opinion_1_8.txt`), before I opened `reviews/*.md`, `log.md`, `plan.md`, `archive/`, the top-level `independent/` or `README.md`. I read the README before items 9–11 were finished. A process listing also showed me the first lines of the main agent's prompt; they do not say whether the result is right. "Own" below means my own programs in `reviews/scratch_final/my/` (with their logs). They start from (1.1), or for very small $p$ from (7.1), both of which I had checked against the barycentric Hamiltonian, and they call the submitted code only where that code is what is tested. Line numbers "l." without a file name refer to `solution/solution.md`.

## The 12 items

**1. Does Theorem 1 answer the question? CORRECT.**
$\mu\in(0,1)$ is the mass of the chosen primary (l. 8–9), so both components are covered, and $C>C_{L_1}$ is $E<L_1(\mu)$. Part (a) speaks about every closed orbit; its proof (§2) uses no property of $\gamma$ except $\gamma\neq B$, so non-symmetric, multiply covered and collision orbits are included. $\theta$ decreases by $2\pi$ along $B$ and the image $R(s)e^{-2is}$ goes once around the primary for $s\in[0,\pi]$ (l. 133), so $B$ is the closed lift that covers the physical orbit twice; it is symmetric, free of collisions and retrograde in the rotating and in the sidereal sense (l. 134). The scaling of §1.1 multiplies $\lambda$ by the constant $\kappa^2$ and nothing else. The frame of §9 is global on $S^3$, hence extends over every spanning disk, and $B$ is non-degenerate (l. 269), so the semicontinuous extension of the index is not needed. That 3 is also the *smallest* index (l. 26) rests on the cited Theorem 6.1 of arXiv:2612.30195 and is marked as cited; the question excludes it.

**2. Proposition 2. CORRECT.**
$H_1(\mathcal L\setminus B)\cong\mathbb Z$; $\arg W_*$ has degree $\pm1$ on a meridian because $W_*$ has rank two on the normal bundle; $S$ is a function on $\mathcal L$, so $\oint XS\,dt=0$. Then $G>0$ gives $n\ge1$ and $F>0$ gives $\omega\mathcal A(\gamma)>2\pi n\ge n\,\omega\mathcal A(B)$, for multiple covers too. $\omega\mathcal A(B)\le2\pi(1-\delta^2)$ follows from (T). At collision $W_*=\hat w\ne0$, $F=8p^2(\frac12-\frac34P)>0$, $\frac4kG=1-16P>0$. The sign $\epsilon=+1$ is right.

**3. Lemma 1 and the domain (1.5). CORRECT.**
(1.1)–(1.6) and Lemma 1 rederived by hand. The one step that is not obvious, $cR_L^3/(1-d_1)=(1-R_L^3)(1-d_1)/(2-d_1)\le\frac12(1-R_L^3)$, holds and gives $x^2\le12+16R/k<16$. $k>4$ follows from $b(R)\ge\frac32(1+2c)^{1/3}$. So every $(\mu,C)$ is a point of $[0,1]\times[0,\frac14]$, the limits are edges of this box, and the bounds (1.6) are uniform on it.

**4. Reduction to (E), (T), (O), (I), (A). CORRECT.**
(4.1) is exact, and $1.05/\ln2=1.51483<1.5149$; $\min(F_W,F_g)-m$ bounds $F$ from below because $0\le\sigma\le1$. $W_*$ is smooth because the annulus lies in $\operatorname{Im}u<k$, where $(\theta,u)$ are coordinates. The reflection leaves $\Lambda,XS,X\arg(Zu),X\arg W_g$ invariant, so $\varphi\in[0,\pi]$, $s\in[0,\frac\pi2]$ suffice. The second half of (I) is what §9 and $\Lambda>0$ on $B$ need, and the programs give it because their boxes contain $t=0$. Own check of (1.1), (1.4), (1.5), (3.1)–(3.5), (4.1), (5.1)–(5.9), (6.1), (6.2), (7.1)–(7.3) from the raw Hamiltonian at random points with 57–60 digits: largest error $4\cdot10^{-57}$ ((5.8) against numerical differentiation: $6\cdot10^{-46}$).

**5. Lemma 5 and the neck criterion. CORRECT.**
The two integral estimates need $q\ge0$ on $[R,R_L]$, which Lemma 1(a) gives for every $\varphi$; the inequality is strict because $b_\varphi(R_L)<\frac\Gamma2$, and $y=0$ is covered by $q>0$. The criterion follows from (6.1), (6.2) with $|v_1|=y|\cos\psi|$, $|v_2|=y|\sin\psi|$. The bound $-0.35g$ for $Q_2$ (l. 171) is right: $\max\tau^{3/2}(2.75-3.75\tau)=0.32105$ at $\tau=0.44$.

**6. Section 7. CORRECT.**
Reversibility holds because $h$ is even in $\varphi$. $\operatorname{Re}u(0)=\operatorname{Re}u(\frac\pi2)=0$ gives period $\pi$, and (7.2) is this condition. The intermediate value argument is complete: the signs of $f(\alpha_\pm)$ hold for the whole parameter box (`orbit.hpp` 165), and the third run with $\alpha\in[\alpha_-,\alpha_+]$ (166) proves existence, hence continuity of $f$, on the whole interval. The Picard step (94–108) is a valid inclusion. (7.3) is right.

**7. Section 9 (index 3). CORRECT.**
(I) on $B$ gives $\Delta\arg\zeta\in(2\pi,4\pi)$ for every transverse vector in the $u$-plane. $\delta u=-2k(1+i\hat u_B-\frac12\hat u_B')$ is right and has winding number 0; $\partial R/\partial u_2>0$ gives the orientation. The transfer of the open interval $(2\pi,4\pi)$ between the frames is correct as written (l. 268). Rotation in $(1,2)$ means index 3 in the convention used. Own integration of the linearised flow at 16 parameter points: between 1.6627 and 1.99999 turns.

**8. The programs in `solution/code`. CORRECT.**
I read all 730 lines twice against the text.
* Rounding is outward in every operation (`iv.hpp` 19–20 with 33–68; sine and cosine 78–113; results that are not numbers become $\pm\infty$ on the safe side).
* The boxes are those of the text: `outer.cpp` 76–104 ($x\in[0,4]$, upper ends of $\varphi,\psi$ just above $\pi,2\pi$), `inner.cpp` 96–210 ($t\in[0,0.7]$, $\chi\in[0,2\pi]$, 64 cells of $s$).
* Boxes are discarded only for the reasons of l. 177, for $\Gamma\le\Gamma_L$ (`model.hpp` 26–28) and for $|\hat u|>t_2$ (`inner.cpp` 28). PROVED is printed only when every job is finished (`inner.cpp` 206, and the end of `outer.cpp`).
* All numbers of the table in §8 are the sums and maxima over the logs (own parser). The slabs join exactly as doubles, and the finished boxes of the outer run (all three kinds) are exactly jobs + bisections (52,962,636), so no box is lost.
* Own inclusion tests of the unchanged box functions, at 470,000 outer and 443,000 inner boxes and 5.8 million enclosures for $B$, with $p$ from 0 and $10^{-9}$ to $\frac14$: no violation, and no box with an admissible point was discarded. My values are in double precision (for $p<0.01$: $F,G$ in 90 digits); every lower bound for $F$ and $G$ lay below them without any allowance for rounding.

**9. Reproduction. All results reproduced; one defect in the script (R1).**
* `reproduce.sh full 12` in a clean copy, 04:57:27–05:22:24 UTC: status 0, 58 identities OK, 0 violations, 40/40 and 100/100 slabs, ALL PROVED. `outer.log` and `inner.log` are bit-identical to those in `solution/data` (sha256 8dc6d7e4…, f346b952…).
* The three README commands of the second proof: 512 cells and 640 cells with 0 NOT proved; 2830 parameter boxes proved, 370 without admissible parameters, NOT proved 0.
* `independent/run_all.sh` and `controls.sh`: status 0. The output agrees with the stored one except for times and two lines of an audit that picks random boxes (0 violations in both versions). In particular the builds with `-O0` and `-O1` give the same logs as `-O3`, and the controls that must fail do fail (rounding to nearest, factor 0.6 in Lemma 5, no neck criterion, margins above the true minima).
* Mutation tests: 23 of 23 and 11 of 11 planted errors detected.
* `reproduce.sh tables`: all seven tables bit-identical, but only after the repair R1.

**10. Numerical attack. No counterexample.**
Own code from the raw regularised field. The third column is the range of $X\phi/(\omega\lambda(X))$ on $\mathcal L\setminus B$ for exactly the $\phi$ and $\omega$ of (2.2), §4 (with one admissible $\sigma$), with local refinement ($X\phi$ also compared with differences of $\phi$ along the flow, to $1.1\cdot10^{-6}k$ or better); the proof needs $(0,1)$. The fourth is the minimum over the page $\phi=\frac\pi2$ (24,200 starts, then local minimisation) of the action of one return: if it exceeds $T_B$, every closed orbit satisfies the theorem, symmetric or not. The last is the smallest value over the closed orbits found with $\operatorname{lk}\le4$.

| $\mu$ | $k/k_c-1$ | $X\phi/(\omega\lambda(X))$ | one return$/T_B$ | $\mathcal A(\gamma)/(\operatorname{lk}T_B)$ |
|---|---|---|---|---|
| 0 (Hill) | $10^{-4}$ | 0.529–0.916 | 1.1512 | 1.2403 |
| $10^{-9}$ | $10^{-9}$ | 0.516–0.916 | 1.1512 | 1.2403 |
| $10^{-6}$ | $10^{-6}$ | 0.518–0.916 | 1.1510 | 1.2402 |
| $10^{-4}$ | $10^{-4}$ | 0.529–0.916 | 1.1499 | 1.2395 |
| 0.01 | $10^{-5}$ | 0.522–0.917 | 1.1458 | 1.2364 |
| 0.05 | 0.01 | 0.612–0.917 | 1.1399 | 1.2294 |
| 0.2 | 3 | 0.9969–0.9982 | 1.00246 | 1.00248 |
| 0.3 | $10^{-8}$ | 0.538–0.904 | 1.1526 | 1.2326 |
| 0.5 | 0.02 | 0.676–0.896 | 1.1561 | 1.2284 |
| 0.7 | 0.3 | 0.887–0.939 | 1.0823 | 1.0986 |
| 0.9 | $10^{-4}$ | 0.617–0.850 | 1.2243 | 1.2490 |
| 0.95 | 1 | 0.966–0.980 | 1.0275 | 1.0288 |
| 0.99 | $10^{-6}$ | 0.589–0.826 | 1.2679 | 1.3259 |
| 0.9999 | $10^{-4}$ | 0.506–0.817 | 1.2838 | 1.3295 |
| 0.999999 | $10^{-7}$ | 0.482–0.816 | 1.2848 | 1.3296 |

* The chart of the page fails for up to 52 of the 24,200 starts, all next to $B$, when $\mu$ is small. Separate runs at each of the 15 points, with 6,000 starts at distance $10^{-6}k$ to $0.1k$ from $B$ and about 6,000 anywhere on $\mathcal L$: $\phi$ always completes a turn, and the action of one turn always exceeds $T_B$.
* Closed orbits that are not symmetric, confirmed with the unregularised barycentric equations: $\mu=10^{-6}$, $\operatorname{lk}=3$, $\mathcal A/(3T_B)=1.2946$; $\mu=10^{-4}$, $\operatorname{lk}=4$, $1.2833$; $\mu=0.99$, $\operatorname{lk}=4$, $1.5155$. They obey the theorem.
* $B$ itself from the barycentric equations at 10 points ($\mu=10^{-6}$ to $0.999$, $C-C_{L_1}$ down to $1.1\cdot10^{-9}$): exactly one perpendicular retrograde root each, winding $-1$, $2\oint\mathbf P\cdot dq=\kappa^2T_B$ to a relative error of $3.3\cdot10^{-11}$ or better.
* My minima over all parameters agree with l. 254–255 (0.49, 0.47, 0.26, 0.75, 0.19, 0.62).

**11. Citations. The numbers and definitions cited are right; the attribution is incomplete (R2).**
Theorems C, 4.1, 6.1, Lemmas 2.2, 3.2 and the radii $0.1k,0.2k$ of arXiv:2612.30195; Definition 2.1, Proposition 2.4, Theorem 3.6 and the posing sentence of arXiv:2407.19159; §2.1 of arXiv:2612.41346; the content of arXiv:2612.32098: all as stated. It is true that the proof uses no theorem of arXiv:2612.30195. None of the seven sources claims to prove that the retrograde orbit has least action among all closed orbits; arXiv:2407.19159 says that numerical experiments suggest it. But one item listed as new is in arXiv:2612.30195, and §11 does not say how much of the argument is there; see R2.

**12. README and solution.md. No over-claim about the result.**
The claim, the limits of the proof and the statements about the three earlier reviews and the second programs are true as far as the files show it (compared with the review files and by a `diff` with the archived version). The figures of §§8 and 10 are reproduced by the files. Small inaccuracies are in the optional list. The text can be followed line by line.

## Required changes

**R1. The reproduction stops on computers with fewer than 16 CPUs.**
`solution/code/num/scan1.py` line 7, `nb.set_num_threads(16)`, raises a `ValueError` there (on 8 CPUs: "The number of threads must be between 1 and 8"). `inclusion.py` imports this file, so `reproduce.sh quick` and `full` end with status 1 before a single slab of the proof is run (`reproduce.sh` 21–22). `reproduce.sh tables` writes empty tables, calls them "not bit-identical" and ends with status 0 (line 17). I saw this with 8 and with 12 CPUs; it stays hidden on this machine, which has 96. `nb.set_num_threads(min(16, nb.config.NUMBA_NUM_THREADS))` repairs it: `quick` then ends with status 0 in 58 s on 8 CPUs, and all seven tables are bit-identical on 12. `tables` should also end with an error if a table is missing or different. The proof programs and their logs are not affected.

**R2. Attribution to arXiv:2612.30195.**
(a) L. 34 ("the second term is new") and l. 307 ("New here: the correction $-\beta\operatorname{Re}(\bar Z\hat w)$ of the angle") are not true as worded. §6.3 of that paper (first display; `main.tex` line 1513) adds $g=-a_0\operatorname{Re}(\bar Z\hat w)$, $a_0=0.32-0.2\,\bar d$, to $\arg W_*$, as a term whose mean along closed orbits is zero, in an inequality for the rotation of the linearised flow. New here are the coefficient $2/k^2$, the comparison with $\lambda(X)$, i.e. with the action, and the conclusion.
(b) §11 (l. 302) names the coordinates, (3.4), $W_*$ and the increasing angle. The following are in that paper too and are not credited:
* the first two bounds of (1.2), (1.3), (1.4), Lemma 1(a), (b) and $k>4$: Lemmas 3.2–3.4 and the text between them, with the same proofs; the formula for $R_L$ in (1.5): §3.4;
* the derivation of (3.5), and (4.1) with the constant $1.05/\ln2$: §3.5 (proof of Lemma 3.9, and the display after the definition of $W_*$);
* the argument of Lemma 5: Lemma 3.5 ("the Lagrange point"), there for $\varphi=\pi$, with $Q=2q-y^2/4$ and the constant $\sqrt3$, here for all $\varphi$ with the weight $m_g$;
* the second half of §9 (the maps $\mathsf I,\mathsf J$, the orientation of $\{\theta=\mathrm{const}\}$, the loop of linear maps with winding number 0): §6.2, mainly the proof of Proposition 6.5. The heading "independent of arXiv:2612.30195" is right only in the sense that no theorem is used.

After R1 and R2 the file `data/SHA256SUMS` has to be renewed, and `reproduce.sh quick` and `tables` should be run once more. The complete proof runs need not be repeated, as long as no file of the proof is changed. README l. 3 and `status.json` still give the claim as "none yet" and this review as open; they have to be brought up to date after these changes.

## Optional changes

1. L. 289 (`data/margins.txt`): `num/lp1.py` uses $2\pi/T_B$ instead of $\omega$, and another gluing ($Z(u-\psi u_B)$ with a cut-off $\psi$ whose slope in $\ln|u|$ reaches 2.31), so this is not exactly the $\phi,\omega$ of the proof. The effect is small: at $(\mu,k/k_c)=(0.01,1.1)$ I get the distance 0.0720 to 1 with the exact $\phi,\omega$, against 0.0728.
2. `novelty.md` l. 42–43: the repeat lasted until 04:52 UTC, not 04:46 (t3a–t3c), and eight new queries are listed, not five. The entry on arXiv:2612.30195 (l. 31–32) should mention the correction term of its §6.3.
3. `data/SHA256SUMS` does not contain `solution.md`.
4. README: `independent/run_all.sh` and `controls.sh` need `python-flint` (`test_arith.py` 3, `test_funs.py` 2), which is not listed.
5. Some letters have two meanings: $\rho$ ($k^2R$, and the mean rotation number in §9), $q$ (position, and $-Rb_\varphi'$ in §6), $f$ ((4.1) and (7.2)), $t$ (time, and $|\hat u-\hat u_B|$). One sentence in §5 or a new letter in §9 would help.

## What I did not check

* The compiler and the hardware. Both computer proofs were built with the same clang 22.1.8 and ran on the same type of processor; no other compiler is available here. (Different optimisation levels gave the same logs, see item 9.)
* The literature beyond the files in `sources/`. I made no new search; the statement that nobody has published the result rests on the stored searches of 2026-12-31.
* The paper of Albers, Frauenfelder, van Koert and Paternain cited for star-shapedness (not needed: l. 303–305 contain a proof), and the characterisation of the Conley–Zehnder index by the rotation interval, which I take as known.
* The proofs in arXiv:2612.30195, in particular dynamical convexity, on which the remark about the minimal index rests.
* Whether the author of the second programs had really seen only the text; the files say so, and nothing contradicts it.
* Item 10 is a finite sample: 15 parameter points for closed orbits, $\operatorname{lk}\le4$.
* `next_rev/`, which another process started to write at 06:06 UTC, while I was finishing. This review is about the files in `solution/` and `README.md` with the checksums above, not about later versions.
